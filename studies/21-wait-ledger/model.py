"""Two timestamps make a ledger of waiting. All 2024 service requests of New York City. Source: NYC Open Data erm2-nwe9."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); rd = lambda f: list(csv.DictReader(open(os.path.join(RAW, f), encoding="utf-8"))); D0 = np.datetime64("2024-01-01"); I, O = collections.defaultdict(lambda: np.zeros(366)), collections.defaultdict(lambda: np.zeros(366))
for f, X in (("nyc_311_in.csv", I), ("nyc_311_out.csv", O)):
    for r in rd(f): X[r["agency"]][(np.datetime64(r["d"][:10]) - D0).astype(int)] += int(r["n"])
S0 = {r["agency"]: int(r["n"]) for r in rd("nyc_311_stock.csv")}; T = [(r["agency"], r["complaint_type"], int(r["n"]), int(r["closed"]), float(r["days"] or 0) + float(r["minutes"] or 0) / 1440, int(r["bad"])) for r in rd("nyc_311_types_2024.csv")]; N = sum(t[2] for t in T); S.put("n", N / 1e6, ".2f"); S.put("noclose", 100 * (1 - sum(t[3] for t in T) / N), ".1f"); S.put("bad", 100 * sum(t[5] for t in T) / N, ".2f")
G = [t for t in T if t[3] >= 100 and t[4] > 0]; tot = sum(t[4] for t in G); nn = sum(t[3] for t in G); S.put("mean", tot / nn, ".1f"); G.sort(key=lambda t: -t[4]); c = np.cumsum([t[4] for t in G]) / tot * 100; m = np.cumsum([t[3] for t in G]) / nn * 100
for k in (3, 5, 10): S.put(f"d{k}", c[k - 1], ".0f"); S.put(f"r{k}", m[k - 1], ".0f")
byn = sorted(G, key=lambda t: -t[3])[:5]; S.put("vol_r", 100 * sum(t[3] for t in byn) / nn, ".0f"); S.put("vol_d", 100 * sum(t[4] for t in byn) / tot, ".1f"); S.put("top1", G[0][1]); S.put("top1d", 100 * G[0][4] / tot, ".0f"); S.put("top1w", G[0][4] / G[0][3], ".0f"); S.put("ntypes", len(G)); R = []; print(byn, G[:5])
for a in sorted(I, key=lambda a: -I[a].sum()):
    n = I[a].sum(); dd = sum(t[4] for t in T if t[0] == a); k = sum(t[3] - t[5] for t in T if t[0] == a)
    if n < 5000 or a not in S0 or not k: continue
    L = S0[a] + np.cumsum(I[a] - O[a]); Lm = (np.r_[S0[a], L[:-1]] + L).mean() / 2; W = dd / k; R.append((a, int(n), S0[a], L[-1], Lm, n / 366, W, n / 366 * W, 100 * (n / 366 * W / Lm - 1)))
S.put("ag", len(R)); S.put("okn", sum(abs(r[8]) <= 15 for r in R)); [print([x if isinstance(x, str) else round(float(x), 1) for x in r]) for r in R]; p = [r for r in R if r[0] == "DPR"][0]; S.put("pL", p[4], ",.0f"); S.put("pE", p[7], ",.0f"); S.put("pP", p[8], "+.0f"); S.put("p0", p[2], ",d"); S.put("p1", p[3], ",.0f")
nm = {"NYPD": "Police", "HPD": "Housing", "DSNY": "Sanitation", "DOT": "Transportation", "DPR": "Parks", "DEP": "Environment", "DOB": "Buildings", "DOHMH": "Health", "DHS": "Homeless services", "EDC": "Development corp.", "TLC": "Taxi", "DCWP": "Consumer"}
S.put("rowsT", " \\\\ ".join(f"{nm.get(r[0], r[0])} & {r[1]:,d} & {r[6]:.1f} & {r[2]:,d} & {r[3]:,.0f} & {r[4]:,.0f} & {r[7]:,.0f}" for r in R)); S.data(["agency", "requests", "open_at_start", "open_at_end", "mean_open_counted", "arrivals_per_day", "mean_days", "open_from_littles_law", "gap_percent"], R)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), gridspec_kw={"width_ratios": [1.1, 1]}); g = G[:8][::-1]; b = ax[0].barh([f"{(t[1].capitalize() if t[1].isupper() else t[1]).split(chr(47) + chr(80))[0][:26]} ({nm.get(t[0], t[0])})" for t in g], [100 * t[4] / tot for t in g], color=BLUE, height=.62); ax[0].bar_label(b, fmt=" %.0f%%", fontsize=7.5); ax[0].tick_params(axis="y", labelsize=7); ax[0].grid(axis="y", visible=False); ax[0].set(xlabel="Share of all waiting days (%)", title="Where the waiting days are", xlim=(0, 100 * G[0][4] / tot * 1.2))
x = np.array([r[4] for r in R]); y = np.array([r[7] for r in R]); ax[1].plot([20, 2e5], [20, 2e5], color=GRAY, lw=1); ax[1].scatter(x, y, color=BLUE, s=30, zorder=3)
for r in R:
    if abs(r[8]) > 40: ax[1].annotate(nm.get(r[0], r[0]), (r[4], r[7]), xytext=(6, -3), textcoords="offset points", fontsize=7.5)
ax[1].set(xlim=(50, 5e6), xscale="log", yscale="log", xlabel="Open requests, counted", ylabel="Open requests, Little's Law", title="The ledger checks itself"); fig.tight_layout(); S.save(fig)
