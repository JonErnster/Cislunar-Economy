"""Pre-approve a repeat acceptance, or force a decision on the third one? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(1616); S = Study(__file__); F, WK = 4000, 156
# A feature drifts. Each week it can produce a nonconformance. "bad" is the chance that the nonconformance is not acceptable.
kind = rng.choice(3, F, p=[.80, .14, .06])       # 0: rare, 1: the tolerance is tighter than the need, 2: the process drifts
rate = np.array([.004, .045, .045])[kind]; bad0 = np.array([.12, .02, .06])[kind]; grow = np.array([0, 0, .004])[kind]
ev = rng.random((F, WK)) < rate[:, None]; age = np.arange(WK) / 1.0; bad = rng.random((F, WK)) < np.minimum(.8, bad0[:, None] + grow[:, None] * age)
acc = ev & ~bad; n = ev.sum(); S.put("n", n, ","); S.put("feat", F, ","); S.put("acc", 100 * acc.sum() / n, ".0f")
c = np.cumsum(acc, 1) - acc; win = np.stack([c[:, t] - (c[:, t - 52] if t >= 52 else 0) for t in range(WK)], 1); hist = (np.cumsum(ev & bad, 1) - (ev & bad)) == 0
S.put("rep", 100 * (acc & (win >= 2)).sum() / acc.sum(), ".0f"); top = np.sort(acc.sum(1))[::-1]; S.put("top10", 100 * top[:F // 10].sum() / acc.sum(), ".0f")
for k in (2, 3, 5):
    cat = ev & (win >= k) & hist; fut = np.zeros_like(cat)
    for f, t in zip(*np.nonzero(cat)): fut[f, t] = (ev & bad)[f, t:t + 27].any()
    S.put(f"use{k}", 100 * cat.sum() / n, ".0f"); S.put(f"wrong{k}", 100 * (cat & bad).sum() / cat.sum(), ".1f"); S.put(f"risk{k}", 100 * fut.sum() / cat.sum(), ".0f")
drift = np.zeros_like(ev); drift[kind == 2] = True; cat = ev & (win >= 3) & hist; S.put("wr_d", 100 * (cat & bad & drift).sum() / (cat & drift).sum(), ".0f"); S.put("wr_t", 100 * (cat & bad & ~drift).sum() / (cat & ~drift).sum(), ".1f")
# Third strike: on the third acceptance in 52 weeks, change the drawing (kind 1) or the process (kind 2). The change takes LAG weeks.


def strike(lag, works=.85, K=2):
    e = ev.copy(); g = np.random.default_rng(5)
    for f in range(F):
        h = np.flatnonzero(acc[f] & (win[f] >= K))
        if len(h):
            t = h[0] + lag
            if g.random() < works: e[f, t:] = False
    return e


for lag in (8, 26): e = strike(lag); S.put(f"cut{lag}", 100 * (1 - e.sum() / n), ".0f"); S.put(f"badcut{lag}", 100 * (1 - (e & bad).sum() / (ev & bad).sum()), ".0f")
t3 = (acc & (win >= 2)).any(1); S.put("dec", t3.sum(), ","); S.put("decp", 100 * t3.mean(), ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); K = range(1, 6); u, r = [], []
for k in K: cat = ev & (win >= k) & hist; u.append(100 * cat.sum() / n); r.append(100 * (cat & bad & drift).sum() / max(1, (cat & drift).sum()))
ax[0].plot(list(K), u, color=BLUE, marker="o", ms=4, label="Events the catalog covers"); ax[0].plot(list(K), r, color=ORANGE, marker="o", ms=4, label="Wrong accepts, drifting features"); ax[0].set(xlabel="Past acceptances to enter the catalog", ylabel="Percent", title="The catalog rule", ylim=(0, None)); ax[0].legend(fontsize=7.5)
q = lambda e: np.convolve(e.sum(0), np.ones(13) / 13, "valid"); ax[1].plot(q(ev), color=GRAY, label="No rule"); ax[1].plot(q(strike(26)), color=AQUA, label="Third strike, 26 weeks to fix"); ax[1].plot(q(strike(8)), color=BLUE, label="Third strike, 8 weeks to fix"); ax[1].set(xlabel="Week", ylabel="Nonconformances a week", title="The forced decision", ylim=(0, None)); ax[1].legend(fontsize=7.5, loc="lower left")
fig.tight_layout(); S.save(fig)
