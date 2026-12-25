"""The Moore-Hodgson rule: one queue, then a full shop. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

from itertools import permutations
from shop import jobs, run
S = Study(__file__); rng = np.random.default_rng(1212)


def mh(p, d):
    """Moore-Hodgson: return the on-time set, in due date order."""
    s, c = [], 0.0
    for j in np.argsort(d, kind="stable"):
        s.append(j); c += p[j]
        if c > d[j]: b = max(s, key=lambda x: p[x]); s.remove(b); c -= p[b]
    return s


def late(order, p, d): return int((np.cumsum(p[order]) > d[order]).sum())


ok = 0
for _ in range(200):
    p, d = rng.integers(1, 10, 7).astype(float), rng.integers(3, 35, 7).astype(float)
    ok += min(late(np.array(o), p, d) for o in permutations(range(7))) == 7 - len(mh(p, d))
S.put("opt", ok); r = []
for _ in range(3000):
    p = rng.gamma(1.2, 5, 25); d = rng.uniform(0, 1.3 * p.sum(), 25); s = mh(p, d); o = np.r_[s, [j for j in range(25) if j not in s]].astype(int)
    r.append([late(np.arange(25), p, d), late(np.argsort(p), p, d), late(np.argsort(d), p, d), late(o, p, d)])
r = np.mean(r, 0)
for k, v in zip(("fifo", "spt", "edd", "mh"), r): S.put("one_" + k, v, ".1f")
S.put("one_gain", 100 * (1 - r[3] / r[0]), ".0f")
R, W = 16, slice(150, 1350); J = [jobs(s, load=.83) for s in range(1200, 1200 + R)]; F = {k: [run(j, k) for j in J] for k in ("fifo", "spt", "edd", "mh")}
L = {k: np.array([100 * (f > j["due"])[W].mean() for j, f in zip(J, v)]) for k, v in F.items()}
for k in L: S.put(k, L[k].mean(), ".1f")
for k in ("fifo", "spt", "edd"):
    d = L[k] - L["mh"]; h = 2.13 * d.std(ddof=1) / np.sqrt(R); S.put("d_" + k, d.mean(), ".1f"); S.put("lo_" + k, d.mean() - h, ".1f"); S.put("hi_" + k, d.mean() + h, ".1f")
S.put("gain", 100 * (1 - L["mh"].mean() / L["fifo"].mean()), ".0f"); S.put("entry", np.mean([100 * (j["due"] < j["t"])[W].mean() for j in J]), ".0f")
T = {k: np.mean([np.maximum(0, f - j["due"])[W][(f > j["due"])[W]].mean() for j, f in zip(J, v)]) for k, v in F.items()}
P = {k: np.mean([np.quantile((f - j["due"])[W], .98) for j, f in zip(J, v)]) for k, v in F.items()}
for k in T: S.put("tard_" + k, T[k], ".0f"); S.put("p98_" + k, P[k], ".0f")
e = []
for i, j in enumerate(J): g = np.random.default_rng(i); e.append(100 * (run(j, "mh", est=[p * np.exp(.8 * g.normal(size=len(p))) for p in j["p"]]) > j["due"])[W].mean())
S.put("mh_err", np.mean(e), ".1f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); k = ["fifo", "edd", "spt", "mh"]; lab = ["First in,\nfirst out", "Earliest\ndue date", "Shortest\nstep", "Moore-\nHodgson"]; c = [GRAY, GRAY, GRAY, BLUE]
b = ax[0].bar(lab, [L[i].mean() for i in k], .55, color=c); ax[0].bar_label(b, fmt="%.0f%%", fontsize=8); ax[0].set(ylabel="Jobs that finish late (%)", title="Full shop: late jobs"); ax[0].margins(y=.12)
b = ax[1].bar(lab, [T[i] for i in k], .55, color=c); ax[1].bar_label(b, fmt="%.0f", fontsize=8); ax[1].set(ylabel="Mean days late, late jobs", title="Full shop: how late"); ax[1].margins(y=.12)
for x in ax: x.tick_params(axis="x", labelsize=7.5)
fig.tight_layout(); S.save(fig)
