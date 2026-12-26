"""How fast does a copied rule go stale? Every version of eight parts of US federal rules. Source: Electronic Code of Federal Regulations."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); N = {"14_21": "14 CFR 21 Certification", "14_23": "14 CFR 23 Small airplanes", "14_25": "14 CFR 25 Large airplanes", "14_43": "14 CFR 43 Maintenance", "14_91": "14 CFR 91 Operations", "14_121": "14 CFR 121 Airlines", "29_1910": "29 CFR 1910 Worker safety", "21_820": "21 CFR 820 Device quality"}
T0 = np.datetime64("2018-01-01"); allv = 0; sec = []
for k in N:
    d = json.load(open(os.path.join(RAW, "ecfr", k + ".json"))); v = collections.defaultdict(list)
    for x in d["content_versions"]:
        if x["type"] == "section": v[x["identifier"]].append((np.datetime64(x["date"]), x["substantive"], x["removed"])); allv += 1
    for i, h in v.items():
        h.sort()
        if h[0][0] > T0 or any(r and a <= T0 for a, s, r in h): continue          # only sections in force on the day of the copy
        sec.append((k, i, [a for a, s, r in h[1:] if (s or r) and a > T0], [a for a, s, r in h if r and a > T0]))
S.put("sec", len(sec), ",d"); S.put("ver", allv, ",d"); S.put("parts", len(N)); Y = np.arange(1, 9); yr = [T0 + np.timedelta64(int(365.25 * y), "D") for y in Y]
st = np.array([[any(c <= y for c in s[2]) for y in yr] for s in sec]); rm = np.array([[any(c <= y for c in s[3]) for y in yr] for s in sec])
for y, v, r in zip(Y, 100 * st.mean(0), 100 * rm.mean(0)): S.put(f"s{y}", v, ".0f"); S.put(f"r{y}", r, ".1f")
rng = np.random.default_rng(3); byp = collections.defaultdict(list)
for s, x in zip(sec, st): byp[s[0]].append(x)
# A document that quotes k sections of one part: draw real sections and look if any changed. Sections of one part often change on one day.
w = np.array([len(byp[k]) for k in N], float); w /= w.sum(); ks = (1, 3, 5, 10); D = {}; nm = list(N)
for k in ks:
    D[k] = 100 * np.mean([np.array(byp[nm[i]])[rng.choice(len(byp[nm[i]]), k, False)].any(0) for i in rng.choice(len(N), 6000, p=w) if len(byp[nm[i]]) >= k], 0)
    for y in (1, 3, 5): S.put(f"d{k}_{y}", D[k][y - 1], ".0f")
bp = sorted(((N[k], 100 * np.mean([x[4] for x in byp[k]]), len(byp[k])) for k in byp), key=lambda r: r[1]); S.put("pmax", bp[-1][1], ".0f"); S.put("pmaxn", bp[-1][0]); S.put("pmin", bp[0][1], ".0f"); S.put("pminn", bp[0][0])
for n_, v, c in bp: print(n_, round(v), c)
days = collections.Counter((s[0], c) for s in sec for c in s[2]); n = sum(days.values()); S.put("chg", n, ",d"); S.put("days", len(days)); S.put("top10d", 100 * sum(v for _, v in days.most_common(len(days) // 10)) / n, ".0f"); S.put("never", 100 - 100 * st.mean(0)[-1], ".0f")
late = [x for x in json.load(open(os.path.join(RAW, "ecfr", "21_820.json")))["content_versions"] if x["date"] == "2026-02-04"]; S.put("q_rm", sum(x["removed"] for x in late)); S.put("q_n", len(byp["21_820"]))        # the exception, five weeks after the eight years
S.data(["years_after_copy"] + [f"stale_pct_{k}_sections" for k in ks] + ["section_removed_pct"], [[y] + [D[k][i] for k in ks] + [100 * rm[:, i].mean()] for i, y in enumerate(Y)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), gridspec_kw={"width_ratios": [1, 1.1]})
for k, c in zip((10, 5, 3, 1), (ORANGE, AQUA, BLUE, GRAY)): ax[0].plot(np.r_[0, Y], np.r_[0, D[k]], color=c, label=f"{k} section" + "s" * (k > 1))
ax[0].plot(np.r_[0, Y], np.r_[0, 100 * rm.mean(0)], color=INK2, lw=1.2, ls=":", label="Section removed"); ax[0].legend(fontsize=7.5, ncol=2, loc="upper left", columnspacing=1); ax[0].set(xlabel="Years after the copy", ylabel="Documents with a stale rule (%)", ylim=(0, 138), yticks=range(0, 101, 20), title="Copies made on January 1, 2018"); b = ax[1].barh([r[0] for r in bp], [r[1] for r in bp], color=BLUE, height=.62); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=7.5); ax[1].tick_params(axis="y", labelsize=7.5); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Sections changed within five years (%)", xlim=(0, 118), title="The speed depends on the rule"); fig.tight_layout(); S.save(fig)
