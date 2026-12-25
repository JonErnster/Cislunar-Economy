"""What can a record of each queue entry show that a residual cannot? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

import heapq
S = Study(__file__); TE = np.array([.8, 1.0, 1.3, .7]); M = np.array([1, 1, 2, 1]); LAM = .85; NAMES = ["Saw", "Mill", "Inspect", "Finish"]


def line(seed, n=12000, cap=None, down=.0):
    """Four stations in line. Return enqueue and start times for each job and station. cap: open jobs allowed in the line."""
    g = np.random.default_rng(seed); arr = np.cumsum(g.exponential(1 / LAM, n)); s = np.stack([g.gamma(1 / cs, t * cs, n) for t, cs in zip(TE, (.5, 1.2, 1.0, .5))], 1); mv = g.exponential(.3, (n, 4)); enq = np.zeros((n, 4)); st = np.zeros((n, 4)); free = [[0.0] * m for m in M]; fin = np.zeros(n); open_ = []
    for i in range(n):
        t = arr[i]
        if cap:
            while open_ and open_[0] <= t: heapq.heappop(open_)
            if len(open_) >= cap: t = max(t, heapq.heappop(open_))
        for k in range(4):
            enq[i, k] = t; f = heapq.heappop(free[k]); st[i, k] = max(t, f); heapq.heappush(free[k], st[i, k] + s[i, k]); t = st[i, k] + s[i, k] + mv[i, k]
        fin[i] = t
        if cap: heapq.heappush(open_, fin[i])
    return arr, enq, st, s, mv, fin


arr, enq, st, s, mv, fin = line(2101); w = slice(1500, None); q = (st - enq)[w]; lead = (fin - arr)[w]; idle = lead - s[w].sum(1)
S.put("lead", lead.mean(), ".1f"); S.put("idle", 100 * idle.sum() / lead.sum(), ".0f"); S.put("move", 100 * mv[w].sum() / idle.sum(), ".0f")
for k in range(4): S.put(f"q{k+1}", 100 * q[:, k].sum() / idle.sum(), ".0f"); S.put(f"d{k+1}", q[:, k].mean(), ".1f"); S.put(f"u{k+1}", 100 * LAM * TE[k] / M[k], ".0f")
S.put("close", 100 * abs(q.sum() + mv[w].sum() - idle.sum()) / idle.sum(), ".1f")
# Little's Law check at the mill: mean queue length by time average against rate x wait
a, b = enq[w][:, 1], st[w][:, 1]; T = np.linspace(np.quantile(a, .05), np.quantile(a, .95), 4000); L = (np.searchsorted(np.sort(a), T, "right") - np.searchsorted(np.sort(b), T, "right")).mean(); S.put("L", L, ".1f"); S.put("lw", len(a) / (a.max() - a.min()) * q[:, 1].mean(), ".1f")
# How many jobs find the longest queue? Resample
g = np.random.default_rng(5)
for n in (10, 30, 100): S.put(f"find{n}", 100 * np.mean([q[g.integers(len(q), size=n)].mean(0).argmax() == q.mean(0).argmax() for _ in range(4000)]), ".0f")
for miss, k in ((.1, "10"), (.3, "30")): S.put("miss" + k, 100 * (1 - miss) ** 4, ".0f")
rows = []
for c in (10, 12, 16, 24, 40):
    x = [line(2110 + r, cap=c) for r in range(4)]; fl = np.mean([(e[5] - e[1][:, 0])[w].mean() for e in x]); tot = np.mean([(e[5] - e[0])[w].mean() for e in x]); rows.append((c, fl, tot))
un = np.mean([(e[5] - e[0])[w].mean() for e in (line(2110 + r) for r in range(4))]); S.put("un", un, ".1f")
for c, fl, tot in rows: S.put(f"in{c}", fl, ".1f"); S.put(f"tot{c}", tot, ".1f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); d = [q[:, k].mean() for k in range(4)] + [mv[w].sum(1).mean()]; b = ax[0].barh((NAMES + ["Moves"])[::-1], d[::-1], color=[GRAY] + [BLUE] * 4, height=.55); ax[0].bar_label(b, fmt=" %.1f", fontsize=8); ax[0].set(xlabel="Mean wait (days a job)", title="The ledger shows each queue"); ax[0].margins(x=.15)
r = np.array(rows); ax[1].plot(r[:, 0], r[:, 2], color=ORANGE, marker="o", ms=5, label="Order to finish"); ax[1].plot(r[:, 0], r[:, 1], color=BLUE, marker="o", ms=5, label="Release to finish"); ax[1].axhline(un, color=GRAY, lw=1, ls="--"); ax[1].set(xlabel="Open jobs allowed", ylabel="Days", title="A cap moves the wait to the door", ylim=(0, None)); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
