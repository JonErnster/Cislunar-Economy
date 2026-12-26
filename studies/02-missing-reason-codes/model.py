"""The blank reason code in real crash records. Source: NYC Open Data h9gi-nx95 (New York City Police Department)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); R = list(csv.DictReader(open(os.path.join(RAW, "nyc_crash_months.csv"), encoding="utf-8"))); D = list(csv.DictReader(open(os.path.join(RAW, "nyc_crashes.csv"), encoding="utf-8")))
kind = lambda f: "blank" if f in ("Unspecified", "") else "na" if f == "Does Not Apply" else "dist" if f == "Driver Inattention/Distraction" else "other"
M = collections.defaultdict(collections.Counter); both = collections.defaultdict(lambda: [0, 0]); inj = collections.defaultdict(lambda: [0, 0])
for r in R:
    m, n, k = r["m"][:7], int(r["n"]), kind(r["f1"]); M[m][k] += n; b = both[m]; b[1] += n; b[0] += n * (k in ("blank", "na") and kind(r["f2"]) in ("blank", "na"))
ms = sorted(M); P = lambda k: np.array([100 * M[m][k] / sum(M[m].values()) for m in ms])
S.put("n", sum(sum(c.values()) for c in M.values()), ",d"); old = [i for i, m in enumerate(ms) if "2024-04" <= m <= "2025-03"]; new = [i for i, m in enumerate(ms) if "2025-05" <= m <= "2026-04"]


def share(idx, *ks): return 100 * sum(M[ms[i]][k] for i in idx for k in ks) / sum(sum(M[ms[i]].values()) for i in idx)


for t, idx in (("old", old), ("new", new)):
    for k in ("blank", "na", "dist", "other"): S.put(f"{k}_{t}", share(idx, k), ".0f")
    S.put(f"none_{t}", share(idx, "blank", "na"), ".0f"); S.put(f"both_{t}", 100 * sum(both[ms[i]][0] for i in idx) / sum(both[ms[i]][1] for i in idx), ".0f"); S.put(f"n_{t}", sum(sum(M[ms[i]].values()) for i in idx), ",d")
    b, d = share(idx, "blank", "na"), share(idx, "dist"); S.put(f"drop_{t}", 100 * d / (100 - b), ".0f"); S.put(f"lo_{t}", d, ".0f"); S.put(f"hi_{t}", d + b, ".0f")
ei = collections.defaultdict(lambda: [0, 0])               # inattention for vehicle 1 or vehicle 2
for r in R: v = ei[r["m"][:7]]; n = int(r["n"]); v[1] += n; v[0] += n * ("dist" in (kind(r["f1"]), kind(r["f2"])))
for t_, idx in (("old", old), ("new", new)): S.put(f"ei_{t_}", 100 * sum(ei[ms[i]][0] for i in idx) / sum(ei[ms[i]][1] for i in idx), ".0f")
# Missing is not random: before the change of the form
t = {k: collections.defaultdict(lambda: [0, 0]) for k in ("injured", "borough", "veh")}
for r in D:
    if r["y"] == "2025": continue
    n, b = int(r["n"]), kind(r["f1"]) == "blank"
    for k, v in (("injured", r["injured"]), ("borough", r["borough"]), ("veh", "one" if not r["f2"] else "two")): t[k][v][0] += n * b; t[k][v][1] += n
f = lambda k, v: 100 * t[k][v][0] / t[k][v][1]
S.put("inj", f("injured", "true"), ".0f"); S.put("noinj", f("injured", "false"), ".0f"); S.put("one", f("veh", "one"), ".0f"); S.put("two", f("veh", "two"), ".0f"); bo = {b: f("borough", b) for b in t["borough"] if b}; S.put("bmax", max(bo.values()), ".0f"); S.put("bmin", min(bo.values()), ".0f"); S.put("bmaxn", max(bo, key=bo.get).title()); S.put("bminn", min(bo, key=bo.get).title())
top = collections.Counter()
for r in R: top[r["f1"]] += int(r["n"]) if r["m"] < "2025-04" else 0
S.put("rank", [k for k, _ in top.most_common()].index("Unspecified") + 1); S.put("top2", top.most_common(3)[2][0]); S.put("top2p", 100 * top.most_common(3)[2][1] / sum(top.values()), ".0f")
S.data(["month", "crashes", "unspecified_pct", "does_not_apply_pct", "driver_inattention_pct"], [[m, sum(M[m].values()), a, b, c] for m, a, b, c in zip(ms, P("blank"), P("na"), P("dist"))])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8), gridspec_kw={"width_ratios": [1.35, 1]}); x = np.arange(len(ms)); ax[0].plot(x, P("blank"), color=ORANGE); ax[0].plot(x, P("na"), color=BLUE); ax[0].plot(x, P("dist"), color=GRAY)
ax[0].text(2, P("blank")[2] + 3, "Unspecified", fontsize=8); ax[0].text(len(ms) - 1, P("na")[-1] + 3, "Does Not Apply", fontsize=8, ha="right"); ax[0].text(len(ms) - 1, P("dist")[-1] + 3, "Inattention", fontsize=8, ha="right"); ax[0].set_xticks(range(0, len(ms), 12), [m[:4] for m in ms[::12]]); ax[0].set(ylabel="Crashes (%)", title="April 2025: the blank changed its name", ylim=(0, 75))
for t_ in ("old", "new"): S.put(f"eh_{t_}", float(S.v[f"ei_{t_}"]) + float(S.v[f"both_{t_}"]), ".0f")
for y, t_ in ((1, "old"), (0, "new")): lo, hi, f1 = (float(S.v[f"{k}_{t_}"]) for k in ("ei", "eh", "lo")); ax[1].plot([lo, hi], [y, y], color=BLUE, lw=6, solid_capstyle="butt", label="Both columns, with the blanks" if y else None); ax[1].plot(f1, y - .16, "o", color=ORANGE, ms=7, ls="none", label="First column only" if y else None); ax[1].text((lo + hi) / 2, y + .1, f"{lo:.0f} to {hi:.0f}", ha="center", fontsize=8)
ax[1].legend(fontsize=7.5, loc="upper left"); ax[1].set_yticks([1, 0], ["Year before", "Year after"]); ax[1].set(xlim=(0, 100), ylim=(-.5, 2), xlabel="Crashes with driver inattention (%)", title="What the records can prove"); ax[1].grid(axis="y", visible=False); fig.tight_layout(); S.save(fig)
