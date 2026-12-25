"""Install counts and reuse tell different stories. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(2424); S = Study(__file__); A, K, R = 8, 60, 2000      # authors, tools in a library, simulated libraries


def library(conc, cross, refs=100):
    """conc: how much one author dominates. cross: the chance that a reference goes to another author."""
    p = np.arange(1, A + 1) ** -float(conc); p /= p.sum(); own = rng.choice(A, K, p=p); src = rng.choice(K, refs); dst = np.empty(refs, int)
    for i, s in enumerate(src):
        other = rng.random() < cross; c = np.flatnonzero((own != own[s]) if other else (own == own[s])); c = c if len(c) else np.arange(K); dst[i] = rng.choice(c)
    x = own[src] != own[dst]; return own, src[x], dst[x]


def reuse(own, s, d): return len(np.unique(d)) / K
def hhi(v): c = np.bincount(v, minlength=A) / max(1, len(v)); return (c ** 2).sum()


def drop(own, s, d): return min(reuse(own, s[own[s] != a], d[own[s] != a]) for a in range(A))


T = {}
for k, c, x in (("wide", .0, .45), ("star", 2.0, .45), ("silo", .0, .05)):
    v = []
    for _ in range(R): L = library(c, x); v.append((reuse(*L), hhi(L[0][L[1]]), drop(*L)))
    v = np.array(v); T[k] = v
    for n, j, m in (("r", 0, 100), ("h", 1, 1), ("d", 2, 100)): S.put(f"{k}_{n}", m * v[:, j].mean(), ".0f" if m > 1 else ".2f")
# Installs are pushed by default. They do not depend on reuse at all in this model
inst = lambda: np.minimum(50, np.cumsum(rng.poisson(1.1, 60))); S.put("inst", np.mean([inst()[-1] for _ in range(500)]), ".0f"); S.put("instp", 2 * np.mean([inst()[-1] for _ in range(500)]), ".0f")
# Forecast trap: fit a logistic curve to an early part of an S curve and extrapolate
t = np.arange(40); true = 50 / (1 + np.exp(-(t - 20) / 4)); err = []
for _ in range(400):
    y = true[:15] + rng.normal(size=15) * .8; best = (np.inf, 0)
    for m in (10, 20, 30, 50, 80, 120, 200):
        for b in (2, 3, 4, 5, 6, 8):
            z = 1 / (1 + np.exp(-(t[:15, None] - np.arange(8, 45)) / b)); e = ((y[:, None] - m * z) ** 2).sum(0); j = e.argmin()
            if e[j] < best[0]: best = (e[j], m / (1 + np.exp(-(39 - (8 + j)) / b)))
    err.append(100 * (best[1] / true[39] - 1))
S.put("f10", np.quantile(err, .1), "+.0f"); S.put("f90", np.quantile(err, .9), "+.0f"); S.put("f20", 100 * np.mean(np.abs(err) <= 20), ".0f")
def arm(a, b): m = (a + b) / 2; return np.ceil((1.96 * np.sqrt(2 * m * (1 - m)) + .8416 * np.sqrt(a * (1 - a) + b * (1 - b))) ** 2 / (a - b) ** 2)
S.put("n5080", arm(.5, .8), ".0f"); S.put("n5060", arm(.5, .6), ".0f"); S.put("wk", 2 * arm(.5, .8) / 10, ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); x = np.arange(3); k = ["wide", "star", "silo"]; a = [100 * T[i][:, 0].mean() for i in k]; b = [100 * T[i][:, 2].mean() for i in k]
p = ax[0].bar(x - .19, a, .36, color=BLUE, label="All authors"); q = ax[0].bar(x + .19, b, .36, color=ORANGE, label="Without the top referrer")
for z in (p, q): ax[0].bar_label(z, fmt="%.0f", fontsize=8)
ax[0].set_xticks(x, ["Many authors\nshare", "One author\ndominates", "Everyone\nalone"]); ax[0].set(ylabel="Tools reused by others (%)", title="Same installs, three stories"); ax[0].set_ylim(0, 75); ax[0].legend(fontsize=7.5)
e = np.linspace(.55, .95, 60); ax[1].semilogy(100 * e, [arm(.5, i) for i in e], color=BLUE); ax[1].axhline(10, color=GRAY, lw=1, ls=":"); ax[1].text(56, 11, "10 handoffs", fontsize=8, color=INK2); ax[1].set(xlabel="Reuse rate after the change (%), from 50%", ylabel="Handoffs in each arm", title="Size of an honest pilot"); fig.tight_layout(); S.save(fig)
