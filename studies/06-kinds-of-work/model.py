"""Ask the data how many kinds of work a shop has. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(606)
S = Study(__file__)
# Four route types in the synthetic truth: repeat, long route, vendor route, rare job
N = 2000; TYPE = rng.choice(4, N, p=[.35, .15, .20, .30])
C = np.array([[2.0, .60, .20, .02, 3.2], [3.6, .45, .25, .05, 1.2], [2.6, .35, .25, .22, 1.5], [1.9, .50, .25, .02, .4]])
SD = np.array([.35, .13, .08, .05, .6]); X = C[TYPE] + SD * rng.normal(size=(N, 5)); X[:, 1:4] = np.clip(X[:, 1:4], 0, 1)
lead = np.array([2.6, 4.6, 4.0, 3.2])[TYPE] + .62 * rng.normal(size=N)       # log days
label = rng.random(N) < .5 + .06 * (TYPE == 0)                               # the planned or unplanned label
Z = (X - X.mean(0)) / X.std(0)


def kmeans(A, k, g, starts=6, it=60):
    best = (np.inf, None)
    for _ in range(starts):
        c = A[[g.integers(len(A))]]
        while len(c) < k:
            d = ((A[:, None] - c) ** 2).sum(2).min(1); c = np.r_[c, A[[g.choice(len(A), p=d / d.sum())]]]
        for _ in range(it):
            l = ((A[:, None] - c) ** 2).sum(2).argmin(1); n = np.array([A[l == j].mean(0) if (l == j).any() else c[j] for j in range(k)])
            if np.allclose(n, c): break
            c = n
        w = ((A - c[l]) ** 2).sum()
        if w < best[0]: best = (w, c)
    return best[1]


assign = lambda A, c: ((A[:, None] - c) ** 2).sum(2).argmin(1)


def ari(a, b):
    t = np.zeros((a.max() + 1, b.max() + 1)); np.add.at(t, (a, b), 1); f = lambda x: (x * (x - 1) / 2).sum()
    s, r, c, n = f(t), f(t.sum(1)), f(t.sum(0)), len(a) * (len(a) - 1) / 2
    return (s - r * c / n) / ((r + c) / 2 - r * c / n)


def eta(y, g):
    m = y.mean(); return sum((g == k).sum() * (y[g == k].mean() - m) ** 2 for k in np.unique(g)) / ((y - m) ** 2).sum()


full, stab, ks = {}, [], range(2, 9)
for k in ks:
    full[k] = assign(Z, kmeans(Z, k, rng)); a = []
    for _ in range(12):
        i = rng.choice(N, int(.8 * N), replace=False); a.append(ari(full[k], assign(Z, kmeans(Z[i], k, rng, 4))))
    stab.append(np.mean(a)); S.put(f"stab{k}", stab[-1], ".2f"); S.put(f"eta{k}", 100 * eta(lead, full[k]), ".0f")
best = list(ks)[int(np.argmax(stab))]; S.put("best", best); S.put("ari_truth", ari(full[4], TYPE), ".2f")
S.put("eta_label", 100 * eta(lead, label.astype(int)), ".1f"); S.put("ari_label", ari(full[2], label.astype(int)), ".2f")
rule = np.where(X[:, 3] > .12, 2, np.where(X[:, 0] > 2.95, 1, np.where(X[:, 4] > 1.8, 0, 3)))
S.put("eta_rule", 100 * eta(lead, rule), ".0f"); S.put("ari_rule", ari(rule, TYPE), ".2f"); S.put("eta_truth", 100 * eta(lead, TYPE), ".0f")
# Control: a label that does drive lead time must score high in the same test
ctl = (TYPE == 1) | (TYPE == 2); S.put("eta_ctl", 100 * eta(lead, ctl.astype(int)), ".0f")
# Null: one cloud with no groups
Q = rng.normal(size=(N, 5)); a = []
for k in ks:
    c = assign(Q, kmeans(Q, k, rng, 4)); a.append(np.mean([ari(c, assign(Q, kmeans(Q[rng.choice(N, int(.8 * N), replace=False)], k, rng, 4))) for _ in range(6)]))
S.put("null4", a[2], ".2f"); S.put("nullmax", max(a), ".2f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6))
ax[0].plot(list(ks), stab, color=BLUE, marker="o", ms=5, label="Shop data"); ax[0].plot(list(ks), a, color=GRAY, marker="o", ms=5, label="No groups (null)")
ax[0].set(xlabel="Number of groups k", ylabel="Bootstrap agreement (ARI)", title="Which k is stable?", ylim=(0, 1.08)); ax[0].legend(fontsize=7.5)
lab = ["Planned label", "2 groups", "4 groups", "Hand rule"]; y = [float(S.v[k]) for k in ("eta_label", "eta2", "eta4", "eta_rule")]
b = ax[1].barh(lab[::-1], y[::-1], color=[BLUE, BLUE, BLUE, ORANGE], height=.55); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[1].set(xlabel="Variance of log lead time explained (%)", title="Does the split predict flow?", xlim=(0, 75))
fig.tight_layout(); S.save(fig)
