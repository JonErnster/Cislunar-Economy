"""Allocate one crew budget to four shifts with a saturating service curve. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

import itertools
rng = np.random.default_rng(1010)
S = Study(__file__)
NAME = ["Day", "Evening", "Night", "Weekend"]
D = np.array([230.0, 190.0, 130.0, 90.0]); DSD = .25 * D; PHI = np.array([.35, .25, .20, .20]); THETA = 1.4; LOG = 7.0; NOW = np.array([27, 14, 8, 7])


def unmet(c, s, th=THETA, z=np.linspace(-2.2, 2.2, 45)):
    d = np.maximum(10, D[s] + DSD[s] * z); w = np.exp(-z ** 2 / 2); w /= w.sum()
    return ((1 - PHI[s]) * d * np.exp(-th * LOG * np.asarray(c)[..., None] / d) * w).sum(-1)


def greedy(total, th=THETA, lo=2):
    c = np.full(4, lo)
    while c.sum() < total:
        c[np.argmax([unmet(c[s], s, th) - unmet(c[s] + 1, s, th) for s in range(4)])] += 1
    return c


tot = NOW.sum(); u0 = [float(unmet(NOW[s], s)) for s in range(4)]; best = greedy(tot); u1 = [float(unmet(best[s], s)) for s in range(4)]
ex = min((sum(float(unmet(c, s)) for s, c in enumerate((a, b, d, tot - a - b - d))), (a, b, d, tot - a - b - d)) for a in range(2, tot) for b in range(2, tot - a) for d in range(2, tot - a - b - 1))
S.put("exact", "yes" if tuple(best) == ex[1] else "no"); S.put("tot", tot); S.put("now", " / ".join(map(str, NOW))); S.put("best", " / ".join(map(str, best)))
S.put("u0", sum(u0), ".0f"); S.put("u1", sum(u1), ".0f"); S.put("cut", 100 * (1 - sum(u1) / sum(u0)), ".0f")
for i, n in enumerate(("day", "eve", "nig", "wkd")): S.put("mv_" + n, unmet(NOW[i], i) - unmet(NOW[i] + 1, i), ".1f")
eq = sum(D[s] * 0 + float(unmet(c, s)) for s, c in enumerate(np.round(tot * D / D.sum()).astype(int))); S.put("prop", " / ".join(map(str, np.round(tot * D / D.sum()).astype(int)))); S.put("uprop", eq, ".0f")


# Learn theta from records of a crew that hardly moves, then plan with the estimate
def study(n, spread, reps=300):
    est, loss = [], []
    grid = np.arange(.2, 6, .05)
    for _ in range(reps):
        s = np.repeat(np.arange(4), n); c = np.maximum(1, np.round(NOW[s] * (1 + spread * rng.normal(size=4 * n)))); d = np.maximum(10, D[s] + DSD[s] * rng.normal(size=4 * n))
        y = np.clip(1 - (1 - PHI[s]) * np.exp(-THETA * LOG * c / d) + .15 * rng.normal(size=4 * n), 0, 1)
        sse = []
        for th in grid:
            e = np.exp(-th * LOG * c / d); r = 0
            for k in range(4):
                q = s == k; b = (e[q] * (1 - y[q])).sum() / (e[q] ** 2).sum(); r += (((1 - y[q]) - b * e[q]) ** 2).sum()
            sse.append(r)
        th = grid[int(np.argmin(sse))]; est.append(th); p = greedy(tot, th); loss.append(sum(float(unmet(p[k], k)) for k in range(4)))
    return np.quantile(est, [.05, .95]), np.mean(loss)


for n, k in ((25, "s"), (100, "l")):
    q, l = study(n, .10); S.put("lo_" + k, q[0], ".1f"); S.put("hi_" + k, q[1], ".1f"); S.put("ul_" + k, l, ".0f")
q, l = study(25, .35); S.put("lo_x", q[0], ".1f"); S.put("hi_x", q[1], ".1f"); S.put("ul_x", l, ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); col = [GRAY, AQUA, BLUE, ORANGE]
for s in range(4): c = np.arange(1, 41); ax[0].plot(c, unmet(c, s), color=col[s], label=NAME[s]); ax[0].plot(NOW[s], u0[s], "o", color=col[s], ms=7, mec="white")
ax[0].set(xlabel="Crew on the shift", ylabel="Unmet machine-hours", title="Dots: the crew today", ylim=(0, None)); ax[0].legend(fontsize=7.5)
x = np.arange(4); b1 = ax[1].bar(x - .19, NOW, .36, color=GRAY, label="Today"); b2 = ax[1].bar(x + .19, best, .36, color=BLUE, label="Best split")
for b in (b1, b2): ax[1].bar_label(b, fontsize=7.5)
ax[1].margins(y=.14); ax[1].set_xticks(x, NAME); ax[1].set(ylabel="Crew", title="Same crew, better split"); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
