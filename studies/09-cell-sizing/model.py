"""Does a queue formula predict the waits of a real machine shop? Source: 4TU.ResearchData, 10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
from shoplog import rows, cases, union, overlap, total

S = Study(__file__); raw, R = rows(); C = cases(R); F = union([(r["s"], r["e"]) for r in R]); H = total(F)
edge = np.array([[a, b] for a, b in F]); cum = np.r_[0, np.cumsum(edge[:, 1] - edge[:, 0])]


def work(t):
    """Shop time: the number of active shop hours before clock time t."""
    i = np.searchsorted(edge[:, 0], t, "right") - 1; return cum[i] + min(t, edge[i, 1]) - edge[i, 0]


V, first = {}, {}
for v in C.values():
    vis = []
    for r in v:                                     # one visit = consecutive records on one station
        if vis and vis[-1]["m"] == r["m"]: vis[-1]["iv"].append((r["s"], r["e"]))
        else: vis.append({"m": r["m"], "iv": [(r["s"], r["e"])]})
    end = None
    for x in vis:
        s, e = min(a for a, b in x["iv"]), max(b for a, b in x["iv"])
        if end is None: first[x["m"]] = first.get(x["m"], 0) + 1          # release time is not in the log
        else: V.setdefault(x["m"], []).append((work(max(min(end, s), 0)), work(s), total(union(x["iv"]))))
        end = max(end or 0, e)
B = {m: union([(r["s"], r["e"]) for r in R if r["m"] == m]) for m in V}
rows_, names = [], []
for m, v in V.items():
    if len(v) < 40 or len(v) < .8 * (len(v) + first.get(m, 0)): continue      # 4 of 5 visits must have a known arrival
    a = np.array(v); arr = np.sort(a[:, 0]); d = np.diff(arr); ca = d.var() / d.mean() ** 2; te = a[:, 2].mean(); cs = a[:, 2].var() / te ** 2
    u = total(B[m]) / H; w = (a[:, 1] - a[:, 0]).mean(); f = (ca + cs) / 2 * u / (1 - u) * te; lo, hi = boot(a[:, 1] - a[:, 0], np.mean)
    rows_.append((len(v), u, ca, cs, te, f, w, lo, hi)); names.append(m)
A = np.array(rows_); o = np.argsort(-A[:, 1]); A = A[o]; names = [names[i] for i in o]; ratio = A[:, 6] / A[:, 5]
S.put("st", len(A)); S.put("visits", int(A[:, 0].sum()), ",d"); S.put("hours", H, ",.0f"); S.put("rows", len(R), ",d"); S.put("above", int((A[:, 7] > A[:, 5]).sum())); S.put("ratio_med", np.median(ratio), ".1f"); S.put("ratio_lo", ratio.min(), ".1f"); S.put("ratio_hi", ratio.max(), ".0f")
wt = A[:, 0]; S.put("form_share", 100 * (wt * np.minimum(A[:, 5], A[:, 6])).sum() / (wt * A[:, 6]).sum(), ".0f"); S.put("umax", 100 * A[:, 1].max(), ".0f"); S.put("rho", np.corrcoef(np.argsort(np.argsort(A[:, 1])), np.argsort(np.argsort(A[:, 6])))[0, 1], ".2f"); S.put("rhof", np.corrcoef(np.argsort(np.argsort(A[:, 5])), np.argsort(np.argsort(A[:, 6])))[0, 1], ".2f")
S.put("ca_med", np.median(A[:, 2]), ".1f"); S.put("cs_med", np.median(A[:, 3]), ".1f"); S.put("half_u", 100 * np.median(A[:, 1]), ".0f")
# One more machine at the busiest station: the formula wait with two machines (Sakasegawa)
sak = lambda u, m, te, v: v * u ** (np.sqrt(2 * (m + 1)) - 1) / (m * (1 - u)) * te
i = 0; f2 = sak(A[i, 1] / 2, 2, A[i, 4], (A[i, 2] + A[i, 3]) / 2); S.put("m1_f", A[i, 5], ".1f"); S.put("m1_w", A[i, 6], ".0f"); S.put("m1_f2", f2, ".1f"); S.put("m1_save", 100 * (A[i, 5] - f2) / A[i, 6], ".0f"); S.put("m1_u", 100 * A[i, 1], ".0f"); S.put("m1", names[0].split(" - ")[0])
j = int(np.argmax(A[:, 0] * A[:, 6])); S.put("big", names[j].split(" - ")[-1].strip().lower()); S.put("big_u", 100 * A[j, 1], ".0f"); S.put("big_f", A[j, 5], ".1f"); S.put("big_w", A[j, 6], ".0f")
sh = lambda m: m.replace("Machine ", "M").replace(" - ", " ").replace("- ", " ").replace("Quality Check 1", "Quality check").replace(" & Milling", "")
S.data(["station", "visits", "utilization", "scv_arrivals", "scv_service", "mean_run_hours", "formula_wait_hours", "measured_wait_hours", "lo95", "hi95"], [[n] + list(r) for n, r in zip(names, A)])
tab = " \\\\ ".join(f"{sh(n).replace('M1 Lapping', 'M1 Lapping')} & {int(r[0])} & {100*r[1]:.0f} & {r[5]:.1f} & {r[6]:.0f}" for n, r in zip(names, A)); S.put("rowsT", tab)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 3.0)); ax[0].plot([.01, 200], [.01, 200], color=GRAY, lw=1); ax[0].scatter(A[:, 5], A[:, 6], color=BLUE, s=34, zorder=3); ax[0].set(xscale="log", yscale="log", xlim=(.01, 200), ylim=(1, 200), xlabel="Wait from the formula (hours)", ylabel="Measured wait (hours)", title="Jobs wait longer than the queue explains"); ax[0].text(2.2, 1.3, "formula =\nmeasured", fontsize=7.5, color=INK2)
ax[1].scatter(100 * A[:, 1], A[:, 6], color=BLUE, s=34, zorder=3)
for n, r in zip(names, A):
    if n in (names[0], names[j], "Quality Check 1"): ax[1].annotate(sh(n), (100 * r[1], r[6]), xytext=(-6, -3) if "Quality" in n else (6, -3), textcoords="offset points", fontsize=7.5, ha="right" if "Quality" in n else "left")
ax[1].set(xlabel="Station in use (% of shop hours)", ylabel="Measured wait (hours)", title="Busy stations don't have the long waits", ylim=(0, A[:, 6].max() * 1.15), xlim=(0, 85)); fig.tight_layout(); S.save(fig)
