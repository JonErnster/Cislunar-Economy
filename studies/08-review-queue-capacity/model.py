"""How many closures a week clear a review backlog in time? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(808)
S = Study(__file__)
LAM, L0, TARGET, CV, RUNS = 10.0, 80, 40, .45, 40000


def clear(c, T, cv=CV, lam=LAM, runs=RUNS):
    """Share of runs with the open count at or below the target after T weeks."""
    L = np.full(runs, float(L0)); k = 1 / cv ** 2
    for _ in range(T):
        L += rng.poisson(lam, runs); L -= np.minimum(L, c * rng.gamma(k, 1 / k, runs))
    return (L <= TARGET).mean()


S.put("lam", LAM, ".0f"); S.put("L0", L0); S.put("target", TARGET); S.put("W0", 7 * L0 / LAM, ".0f"); S.put("W1", 7 * TARGET / LAM, ".0f")
grid = np.arange(9, 30, .5); cur = {}
for T in (6, 12):
    cur[T] = np.array([clear(c, T) for c in grid]); det = LAM + (L0 - TARGET) / T; S.put(f"det{T}", det, ".1f"); S.put(f"pdet{T}", 100 * clear(det, T), ".0f")
    for p in (80, 95): S.put(f"c{p}_{T}", np.interp(p / 100, cur[T], grid), ".1f")
S.put("drift", 100 * clear(LAM, 12), ".0f")
S.put("c80low", np.interp(.8, [clear(c, 6, .15) for c in grid], grid), ".1f")


# Three stages in line: draft, approve, close. A stage works on its own queue only.
def line(cap, weeks=12, runs=4000, wip=None, q0=(15, 20, 45)):
    q = np.tile(np.array(q0, float), (runs, 1)); k = 1 / CV ** 2; hist = []
    for _ in range(weeks):
        q[:, 0] += rng.poisson(LAM, runs)
        for s in range(3):
            d = np.minimum(q[:, s], cap[s] * rng.gamma(k, 1 / k, runs)); q[:, s] -= d
            if s < 2: q[:, s + 1] += d
        hist.append(q.sum(1).mean())
    return q, hist


a, ha = line((15, 15, 10)); b, hb = line((15, 20, 10)); c, hc = line((15, 15, 15))
for n, q in (("base", a), ("appr", b), ("close", c)): S.put(n + "_end", q.sum(1).mean(), ".0f"); S.put(n + "_p", 100 * (q.sum(1) <= TARGET).mean(), ".0f")
W = np.array([6, 7, 10.]); K = LAM / 7 * W
for i in range(3): S.put(f"K{i+1}", K[i], ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6))
for T, col in ((6, ORANGE), (12, BLUE)): ax[0].plot(grid, 100 * cur[T], color=col, label=f"{T} weeks"); ax[0].plot(LAM + (L0 - TARGET) / T, 100 * np.interp(LAM + (L0 - TARGET) / T, grid, cur[T]), "o", color=col, ms=7, mec="white")
ax[0].axhline(80, color=GRAY, lw=1, ls=":"); ax[0].set(xlabel="Mean closures a week", ylabel="Chance to reach the target (%)", title="Dots: the average-based plan"); ax[0].legend(fontsize=7.5)
for h, l, col in ((ha, "No change", GRAY), (hb, "+5 a week in approval", ORANGE), (hc, "+5 a week in closure", BLUE)): ax[1].plot(range(13), [L0] + h, color=col, label=l, lw=5 if col == GRAY else 2)
ax[1].axhline(TARGET, color=INK2, lw=1, ls=":"); ax[1].text(.2, TARGET + 2.5, "Target", fontsize=7.5, color=INK2); ax[1].set(xlabel="Week", ylabel="Mean open items", title="Where the capacity goes", ylim=(0, 100)); ax[1].legend(fontsize=7.5, loc="lower left", bbox_to_anchor=(0, .02))
fig.tight_layout(); S.save(fig)
