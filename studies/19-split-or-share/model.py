"""Two kinds of work in one shop: share the machines, split them, or share with a rule? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

import heapq
S = Study(__file__); M = 6


def sim(policy, seed, util=.85, mixr=.65, cs_u=3.0, te_u=1.0, n=30000, warm=3000, bigm=4):
    """Class 0 is repeat work with steady times. Class 1 is urgent, rare work with variable times. Times are in days."""
    g = np.random.default_rng(seed); lam = util * M / (mixr + (1 - mixr) * te_u); t = np.cumsum(g.exponential(1 / lam, n)); c = (g.random(n) > mixr).astype(int)
    s = np.where(c == 0, g.gamma(4, 1 / 4, n), g.gamma(1 / cs_u, te_u * cs_u, n)); out = np.empty(n)
    pool = [list(range(M))] * 2 if policy != "split" else [list(range(bigm)), list(range(bigm, M))]
    idle = set(range(M)); q = [[], []]; ev = []; i = 0

    def take(m, now):
        order = [1, 0] if policy == "prio" else None
        for k in (order or sorted((0, 1), key=lambda k: q[k][0][0] if q[k] else np.inf)):
            if q[k] and m in pool[k]:
                a, j = heapq.heappop(q[k]); out[j] = now - a; idle.discard(m); heapq.heappush(ev, (now + s[j], m)); return
        idle.add(m)

    while i < n or ev:
        if i < n and (not ev or t[i] <= ev[0][0]):
            heapq.heappush(q[c[i]], (t[i], i)); now = t[i]; i += 1
            for m in list(idle):
                if m in pool[c[i - 1]]: take(m, now); break
        else: now, m = heapq.heappop(ev); take(m, now)
    w = out[warm:]; k = c[warm:]; return w[k == 0].mean(), w[k == 1].mean(), np.quantile(w[k == 0], .9), np.quantile(w[k == 1], .9), w.mean()


R = 5; pol = ("share", "split", "prio"); A = {p: np.mean([sim(p, 1900 + r) for r in range(R)], 0) for p in pol}
for p in pol:
    for k, v in zip(("rep", "urg", "rep90", "urg90", "all"), A[p]): S.put(f"{p}_{k}", v, ".1f")
B = {p: np.mean([sim(p, 1950 + r, te_u=.5, mixr=.727, cs_u=3.0, bigm=5) for r in range(R)], 0) for p in pol}      # short urgent jobs
for p in pol: S.put("sh_" + p, B[p][4], ".2f"); S.put("shu_" + p, B[p][1], ".2f")
E = np.mean([sim("split", 1970 + r, te_u=3.0, mixr=.75, cs_u=3.0, bigm=3) for r in range(R)], 0); G = np.mean([sim("share", 1970 + r, te_u=3.0, mixr=.75, cs_u=3.0) for r in range(R)], 0); P3 = np.mean([sim("prio", 1970 + r, te_u=3.0, mixr=.75, cs_u=3.0) for r in range(R)], 0)
for k, x in (("split", E), ("share", G), ("prio", P3)): S.put("lg_" + k + "_rep", x[0], ".1f"); S.put("lg_" + k + "_urg", x[1], ".1f"); S.put("lg_" + k + "_all", x[4], ".1f")
u = np.array([.6, .7, .8, .85, .9]); cur = {p: np.array([np.mean([sim(p, 1990 + r, util=x) for r in range(3)], 0) for x in u]) for p in pol}
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6), sharey=True); L = {"share": ("One queue", GRAY), "split": ("Split 4 + 2", ORANGE), "prio": ("One queue, urgent first", BLUE)}
for j, title in ((0, "Repeat work"), (1, "Urgent work")):
    for p in pol: ax[j].plot(100 * u, cur[p][:, j], color=L[p][1], marker="o", ms=4, label=L[p][0])
    ax[j].set(xlabel="Machine utilization (%)", title=title)
ax[0].set(ylabel="Mean wait (days)", ylim=(0, None)); ax[0].legend(fontsize=7.5); fig.tight_layout(); S.save(fig)
