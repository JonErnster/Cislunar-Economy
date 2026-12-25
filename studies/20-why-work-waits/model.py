"""Same idle share, four different causes: can a short diagnostic tell them apart? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(2020); S = Study(__file__); CAUSE = ["Interference", "Early release", "Hand-off", "Inside queue"]


def shop(cause, n, g):
    """Return five card measures for a sample of n completed jobs. The dominant cause holds 50% to 70% of the wait."""
    share = g.dirichlet(np.ones(4) * 2) * (1 - (d := g.uniform(.5, .7))); share[cause] += d
    touch = g.gamma(2, 1.5, n); w = g.gamma(1.2, 1, (n, 4)); w = w / w.mean(0) * share * g.uniform(2.5, 5) * touch.mean()
    out = g.random(n) < np.clip(.25 + .9 * share[2], 0, .97); w[:, 2] = np.where(out, w[:, 2] / max(out.mean(), .05), 0)
    tot = w.sum(1); mixed = np.clip(share[0] + .10 * g.normal(), 0, 1)
    lead = tot + touch; o, i = lead[out], lead[~out]
    return np.array([tot.sum() / lead.sum(), mixed, np.median(w[:, 1]) / np.median(lead), 1 - i.mean() / o.mean() if len(i) > 2 and len(o) > 2 else 0, (tot[~out]).sum() / lead[~out].sum() if len(i) else 0])


def read(c):
    """The card: compare the mixed share, the wait before the first step, and the gap between jobs with and without a hand-off."""
    s = np.array([c[1], c[2] * 1.15, c[3] * 1.05, 0]); s[3] = max(0, 1 - s[:3].sum()); return int(np.argmax(s))


R = 2000; conf = {}
for n in (20, 50, 200):
    t = np.zeros((4, 4)); idle = []
    for r in range(R): k = r % 4; c = shop(k, n, rng); t[k, read(c)] += 1; idle.append(c[0])
    conf[n] = t / t.sum(1, keepdims=True); S.put(f"acc{n}", 100 * np.trace(t) / R, ".0f")
    if n == 200:
        i = np.array(idle).reshape(-1, 4)
        for k in range(4): S.put(f"idle{k+1}", 100 * i[:, k].mean(), ".0f"); S.put(f"rec{k+1}", 100 * conf[n][k, k], ".0f")
        S.put("idmin", 100 * np.quantile(i, .05), ".0f"); S.put("idmax", 100 * np.quantile(i, .95), ".0f")
# Faster machines or shorter waits: the value of a 30% cut of touch time against a 30% cut of wait
f = np.array(idle).mean(); S.put("idle", 100 * f, ".0f"); S.put("cut_touch", 30 * (1 - f), ".1f"); S.put("cut_wait", 30 * f, ".0f"); S.put("ratio", f / (1 - f), ".0f")
# The wrong remedy: it removes 60% of the wait of one cause. Mean lead time cut if we treat the right cause, or a random one
right, rand = [], []
for _ in range(4000): s = rng.dirichlet(np.ones(4) * 2) * (1 - (d := rng.uniform(.5, .7))); k = rng.integers(4); s[k] += d; right.append(.6 * s[k] * f); rand.append(.6 * s[rng.integers(4)] * f)
S.put("right", 100 * np.mean(right), ".0f"); S.put("rand", 100 * np.mean(rand), ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); b = ax[0].barh(CAUSE[::-1], [100 * i[:, k].mean() for k in range(4)][::-1], color=GRAY, height=.55); ax[0].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[0].set(xlabel="Idle share of lead time (%)", title="The headline is the same", xlim=(0, 105))
from matplotlib.colors import LinearSegmentedColormap
m = conf[200] * 100; ax[1].imshow(m, cmap=LinearSegmentedColormap.from_list("b", ["#fcfcfb", "#86b6ef", BLUE]), vmin=0, vmax=100); ax[1].grid(False)
for a in range(4):
    for c in range(4): ax[1].text(c, a, f"{m[a, c]:.0f}", ha="center", va="center", fontsize=8, color="white" if m[a, c] > 60 else INK)
s = ["Interf.", "Release", "Hand-off", "Inside"]; ax[1].set_xticks(range(4), s, fontsize=7.5); ax[1].set_yticks(range(4), s, fontsize=7.5); ax[1].set(xlabel="The card says", ylabel="True cause", title="200 jobs: the card separates them (%)")
fig.tight_layout(); S.save(fig)
