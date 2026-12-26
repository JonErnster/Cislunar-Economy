"""Does the same finding come back? Real food safety inspections. Source: NYC Open Data 43nn-pn8j (Department of Health and Mental Hygiene)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); I = collections.defaultdict(dict); name = {}; nr = 0
for r in csv.DictReader(open(os.path.join(RAW, "nyc_restaurants.csv"), encoding="utf-8")):
    nr += 1
    if r["inspection_type"] == "Cycle Inspection / Initial Inspection":
        s = I[r["camis"]].setdefault(r["inspection_date"][:10], set())
        if r["violation_code"]: s.add(r["violation_code"]); name[r["violation_code"]] = r["violation_description"]
S.put("rows", nr, ",d"); Q = {k: [v[d] for d in sorted(v)] for k, v in I.items()}; N = sum(map(len, Q.values())); S.put("sites", len(Q), ",d"); S.put("insp", N, ",d"); tf = sum(len(s) for q in Q.values() for s in q); S.put("find", tf, ",d"); S.put("per", tf / N, ".1f")
base = collections.Counter(c for q in Q.values() for s in q for c in s); base = {c: v / N for c, v in base.items()}
K, C, site = collections.defaultdict(list), collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0])), []
for q in Q.values():
    st, x = collections.Counter(), [0, 0, 0.0]
    for a, b in zip(q, q[1:]):
        st = collections.Counter({c: st[c] + 1 for c in a})             # times in a row
        for c in a: K[min(st[c], 3)].append((c in b, base[c])); v = C[c][min(st[c], 2)]; v[0] += c in b; v[1] += 1; x[0] += c in b; x[1] += 1; x[2] += base[c]
    if x[1]: site.append(x)
site = np.array(site); w = site.sum(0); S.put("pairs", int(w[1]), ",d"); S.put("rep", 100 * w[0] / w[1], ".0f"); S.put("exp", 100 * w[2] / w[1], ".0f"); lo, hi = boot(site, lambda x: 100 * x[:, 0].sum() / x[:, 1].sum(), 500); S.put("rep_lo", lo, ".1f"); S.put("rep_hi", hi, ".1f"); P = []
for k in (1, 2, 3): v = np.array(K[k], float); P.append((k, 100 * v[:, 0].mean(), 100 * v[:, 1].mean(), len(v))); S.put(f"k{k}", P[-1][1], ".0f"); S.put(f"b{k}", P[-1][2], ".0f"); S.put(f"n{k}", len(v), ",d")
top = [c for c in sorted(base, key=lambda c: -base[c]) if C[c][2][1] >= 50][:8]; rate = lambda c, k: 100 * C[c][k][0] / C[c][k][1]          # compare each kind of finding with itself
for k in (1, 2): S.put(f"w{k}", np.mean([rate(c, k) for c in top]), ".0f")
S.put("ntop", len(top)); S.put("rise", sum(rate(c, 2) > rate(c, 1) for c in top)); od = sorted(base, key=lambda c: -base[c]); S.put("top5", 100 * sum(base[c] for c in od[:5]) * N / tf, ".0f"); S.put("codes", len(base)); short = {"10F": "Unclean non-food surface", "08A": "Conditions for pests", "06D": "Unwashed food surface", "02G": "Cold food too warm", "06C": "Food not protected", "10B": "Plumbing", "02B": "Hot food too cool", "04L": "Mice"}
J = [(c, short.get(c, c), 100 * base[c], rate(c, 1), rate(c, 2)) for c in top]; [print(j[0], name[j[0]][:150]) for j in J if j[0] not in short]
gaps = [(np.datetime64(b) - np.datetime64(a)).astype(int) for v in I.values() for a, b in zip(sorted(v), sorted(v)[1:])]; S.put("gap", np.median(gaps) / 30.4, ".0f"); sp = max(J, key=lambda j: j[3] / j[2]); S.put("spn", sp[1].lower()); S.put("spb", sp[2], ".0f"); S.put("spr", sp[3], ".0f")
S.put("rowsT", " \\\\ ".join(f"{j[1]} & {j[2]:.0f} & {j[3]:.0f} & {j[4]:.0f}" for j in J)); S.data(["code", "short_name", "share_of_all_inspections", "back_after_1", "back_after_2_or_more"], J)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), gridspec_kw={"width_ratios": [1, 1.15]}); x = np.arange(3); b = ax[0].bar(x - .19, [p[1] for p in P], width=.36, color=BLUE); ax[0].bar_label(b, fmt="%.0f", fontsize=8); ax[0].bar(x + .19, [p[2] for p in P], width=.36, color=GRAY); ax[0].legend(["Came back", "Rate at all sites"], fontsize=7.5, loc="upper left"); ax[0].set_xticks(x, ["1st", "2nd", "3rd or more"]); ax[0].grid(axis="x", visible=False); ax[0].set(xlabel="Times in a row with this finding", ylabel="Found again next time (%)", ylim=(0, max(p[1] for p in P) * 1.35), title="Each repeat makes the next more likely")
J2 = sorted(J, key=lambda j: j[3]); yy = np.arange(len(J2)); ax[1].hlines(yy, [j[2] for j in J2], [j[3] for j in J2], color="#c9c8c2", lw=2); ax[1].plot([j[2] for j in J2], yy, "o", color=GRAY); ax[1].plot([j[3] for j in J2], yy, "o", color=BLUE); ax[1].set_yticks(yy, [j[1] for j in J2], fontsize=7.5); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="All sites (gray), after one finding (blue), %", title="By kind of finding"); fig.tight_layout(); S.save(fig)
