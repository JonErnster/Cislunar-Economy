"""Size a small machine cell with a queue formula, then test the formula with a simulation. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

import heapq
rng = np.random.default_rng(909)
S = Study(__file__)
HOURS = 110.0; LAM = 6.0 / HOURS                              # staffed hours a week, jobs an hour
TE = np.array([14.0, 9.0, 22.0]); CS2 = np.array([.6, .8, .5])  # mean hours and squared CV: turn, mill, inspect and finish


def wait(lam, te, m, ca2, cs2):
    u = lam * te / m
    return np.inf if u >= 1 else (ca2 + cs2) / 2 * u ** (np.sqrt(2 * (m + 1)) - 1) / (m * (1 - u)) * te


def formula(m, ca2):
    tot = 0; c = ca2
    for te, cs2, k in zip(TE, CS2, m):
        u = LAM * te / k; tot += wait(LAM, te, k, c, cs2) + te
        c = 1 + (1 - u ** 2) * (c - 1) + u ** 2 / np.sqrt(k) * (cs2 - 1)     # departures feed the next station
    return tot


def sim(m, ca2, n=20000, warm=2000):
    k = 1 / ca2; at = np.cumsum(rng.gamma(k, ca2 / LAM, n)); t = at.copy()
    for te, cs2, c in zip(TE, CS2, m):
        s = rng.gamma(1 / cs2, te * cs2, n); free = [0.0] * c; out = np.empty(n)
        for i in np.argsort(t, kind="stable"):
            b = max(t[i], heapq.heappop(free)); out[i] = b + s[i]; heapq.heappush(free, out[i])
        t = out
    f = (t - at)[warm:]; return f.mean(), np.quantile(f, .9)


def size(ca2, cap=None, goal=2.0):
    """Add one machine at a time where it removes the most time, until the mean is at most goal x work content."""
    m = [int(np.floor(LAM * te)) + 1 for te in TE]
    while formula(m, ca2) > goal * TE.sum():
        m = min(([m[j] + (i == j) for j in range(3)] for i in range(3)), key=lambda x: formula(x, ca2))
    return m


W = lambda h: h / HOURS
S.put("work", TE.sum(), ".0f"); S.put("workw", W(TE.sum()), ".2f"); S.put("load", " / ".join(f"{LAM*te:.2f}" for te in TE))
lo, hi = size(.25), size(4.0); S.put("m_lo", "+".join(map(str, lo))); S.put("m_hi", "+".join(map(str, hi))); S.put("n_lo", sum(lo)); S.put("n_hi", sum(hi))
rows = []
for name, ca2 in (("lo", .25), ("mid", 1.0), ("hi", 4.0)):
    f = formula(lo, ca2); r = np.array([sim(lo, ca2) for _ in range(5)]); rows.append((ca2, f, *r.mean(0)))
    S.put(f"f_{name}", W(f), ".2f"); S.put(f"s_{name}", W(r[:, 0].mean()), ".2f"); S.put(f"p_{name}", W(r[:, 1].mean()), ".2f"); S.put(f"gap_{name}", 100 * (f / r[:, 0].mean() - 1), "+.0f")
S.put("p90x", 100 * (rows[2][3] / rows[0][3] - 1), ".0f"); S.put("wip_lo", LAM * rows[0][2], ".1f"); S.put("wip_hi", LAM * rows[2][2], ".1f")
a = sim(hi, 4.0); S.put("s_buy", W(a[0]), ".2f"); S.put("util", " / ".join(f"{100*LAM*te/k:.0f}%" for te, k in zip(TE, lo)))
base = sum(int(np.floor(LAM * te)) + 1 for te in TE); S.put("n_min", base); S.put("f_min", W(formula([int(np.floor(LAM * te)) + 1 for te in TE], .25)), ".2f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); c = np.linspace(.25, 4, 30)
ax[0].plot(c, [W(formula(lo, x)) for x in c], color=BLUE, label="Formula, mean"); r = np.array(rows); ax[0].plot(r[:, 0], W(r[:, 2]), "o", color=BLUE, ms=6, label="Simulation, mean"); ax[0].plot(r[:, 0], W(r[:, 3]), "s", color=ORANGE, ms=6, label="Simulation, 90th percentile")
ax[0].axhline(W(TE.sum()), color=GRAY, lw=1, ls="--"); ax[0].text(1.9, W(TE.sum()) - .27, "work content", fontsize=7.5, color=INK2); ax[0].set(xlabel="Release variability $c_a^2$", ylabel="Lead time (weeks)", title="Same cell, rougher release", ylim=(0, None)); ax[0].legend(fontsize=7.5)
g = np.linspace(1.3, 4, 28); ax[1].step(g, [sum(size(.25, goal=x)) for x in g], color=BLUE, where="mid", label="Level release"); ax[1].step(g, [sum(size(4.0, goal=x)) for x in g], color=ORANGE, where="mid", label="Lumpy release"); ax[1].set(xlabel="Lead time goal / work content", ylabel="Machines", title="Machines for a goal", ylim=(0, None)); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
