"""One line with urgent first, or two lines? Sources: NYC Open Data 76xm-jjuj (EMS dispatch) and CBP Airport Wait Times."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); h = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0]))
for r in csv.DictReader(open(os.path.join(RAW, "nyc_ems_2024.csv"), encoding="utf-8")):
    if r["disp"] and r["sev"] in "1234567": v = h[r["d"][:10], int(r["h"])][int(r["sev"])]; v[0] += int(r["n"]); v[1] += int(r["n"]) * float(r["disp"])
ks = sorted(h); N = np.array([[h[k][s][0] for s in range(1, 8)] for k in ks], float); T = np.array([[h[k][s][1] for s in range(1, 8)] for k in ks]); tot = N.sum(1); S.put("calls", tot.sum() / 1e6, ".2f"); S.put("hours", len(ks), ",d")
G = {"urgent": [0, 1, 2], "middle": [3, 4], "low": [5, 6]}; b = np.quantile(tot, np.linspace(0, 1, 11)); d = np.clip(np.searchsorted(b, tot, "right") - 1, 0, 9); C = {g: [T[d == z][:, c].sum() / N[d == z][:, c].sum() for z in range(10)] for g, c in G.items()}; x = [tot[d == z].mean() for z in range(10)]
for g in G: S.put(g + "_q", C[g][0], ".0f"); S.put(g + "_b", C[g][-1], ".0f"); S.put(g + "_x", C[g][-1] / C[g][0], ".1f"); S.put(g + "_n", 100 * N[:, G[g]].sum() / N.sum(), ".0f"); S.put(g + "_m", T[:, G[g]].sum() / N[:, G[g]].sum(), ".0f")
S.put("x0", x[0], ".0f"); S.put("x9", x[-1], ".0f"); S.put("fcfs", T.sum() / N.sum(), ".0f")
SITE = ("A471", "A273", "A392", "A520", "A286", "A557"); D = []
for k, s in enumerate(SITE):
    for r in json.load(open(os.path.join(RAW, "cbp", f"{s}_2024.json"))):
        if r["UsaPassengerCount"] >= 30 and r["NonUsaPassengerCount"] >= 30: D.append((k, r["UsaPassengerAverageWait"], r["NonUsaPassengerAverageWait"], r["UsaPassengerCount"], r["NonUsaPassengerCount"], r["BoothsUsed"]))
D = np.array(D, float); u, v, nu, nv = D[:, 1], D[:, 2], D[:, 3], D[:, 4]; S.put("bh", len(D), ",d"); S.put("wu", (u * nu).sum() / nu.sum(), ".0f"); S.put("wv", (v * nv).sum() / nv.sum(), ".0f"); mean = (u * nu + v * nv) / (nu + nv); S.put("wm", (mean * (nu + nv)).sum() / (nu + nv).sum(), ".0f")
S.put("gap15", 100 * (abs(v - u) >= 15).mean(), ".0f"); S.put("gapv", 100 * (v - u >= 15).sum() / (abs(v - u) >= 15).sum(), ".0f"); S.put("gap30", 100 * (abs(v - u) >= 30).mean(), ".0f"); S.put("idle", 100 * ((np.minimum(u, v) <= 10) & (np.maximum(u, v) >= 30)).mean(), ".0f"); S.put("vis", 100 * (v > u).mean(), ".0f"); S.put("p30v", 100 * nv[v > 30].sum() / nv.sum(), ".0f"); S.put("p30m", 100 * nv[mean > 30].sum() / nv.sum(), ".0f")
S.data(["calls_per_hour"] + [f"{g}_dispatch_seconds" for g in G], [[x[z]] + [C[g][z] for g in G] for z in range(10)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8))
for g, c, l in (("low", GRAY, "Low priority"), ("middle", BLUE, "Middle"), ("urgent", ORANGE, "Urgent")): ax[0].plot(x, np.array(C[g]) / 60, "o-", ms=4, color=c, label=l)
ax[0].legend(fontsize=7.5); ax[0].set(xlabel="Calls in the hour", ylabel="Minutes to send an ambulance", ylim=(0, None), title="One pool, urgent first"); g = v - u; e = np.arange(-30, 91, 5); ax[1].hist(np.clip(g, -30, 89), e, weights=np.full(len(g), 100 / len(g)), color=[BLUE], edgecolor="white", lw=.6); ax[1].axvline(0, color=INK2, lw=1); ax[1].set(xlabel="Visitors' wait minus citizens' wait (min)", ylabel="Hours (%)", title="Two lines in one hall drift apart"); fig.tight_layout(); S.save(fig)
