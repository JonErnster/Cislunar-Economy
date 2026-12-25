"""Flag silent jobs on day 4 with a survival model. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(505)
S = Study(__file__)
KIND = ["Machine", "Inspection", "Logistics", "Outside vendor", "Engineering"]
N, DAY, LONG, END = 30000, 4, 20, 900
kind = rng.choice(5, N, p=[.44, .22, .14, .06, .14]); first = rng.random(N) < .12; hold = rng.random(N) < .15; prior = rng.random(N) < .3
start = rng.integers(0, END, N)
mu = np.array([.35, .70, 1.45, 2.05, 1.05])[kind] + .75 * first + .25 * hold + .30 * prior
gap = np.maximum(1, np.ceil(np.exp(mu + 1.25 * rng.normal(size=N))))
obs = np.minimum(gap, END - start); event = gap <= END - start


def km(t, e, upto=60):
    s, out = 1.0, []
    for d in range(1, upto + 1):
        r = (t >= d).sum(); s *= 1 - ((t == d) & e).sum() / max(r, 1); out.append(s)
    return np.array(out)


S.put("n", N, ","); S.put("long_n", 100 * (gap >= LONG).mean(), ".0f"); S.put("long_d", 100 * gap[gap >= LONG].sum() / gap.sum(), ".0f")
# The bias of an average of open jobs, on the last day
openj = (start + gap > END - 1); S.put("openmed", np.median(gap[openj]), ".0f"); S.put("allmed", np.median(gap), ".0f")
S.put("base", 100 * (gap[gap >= DAY] >= LONG).mean(), ".0f")
for i, k in enumerate(("mach", "insp", "logi", "vend", "engr")):
    r = (kind == i) & (gap >= DAY); S.put(k, 100 * (gap[r] >= LONG).mean(), ".0f")
X = np.c_[np.eye(5)[kind][:, 1:], first, hold, prior].astype(float)
at3 = (obs >= DAY) & (start + LONG <= END); y = (gap >= LONG).astype(float); tr = at3 & (start < 600); te = at3 & (start >= 600)
f = logit_fit(X[tr], y[tr]); p = f(X[te]); q = y[te]
pts = (np.array([0, 1, 2, 3, 1])[kind] + first * 2 + hold + prior)[te]
S.put("auc", auc(p, q), ".2f"); S.put("aucp", auc(pts + 1e-9 * p, q), ".2f")
o = np.argsort(-p, kind="stable"); extra = np.maximum(0, gap[te] - LONG)
for c in (10, 30):
    n = int(len(o) * c / 100); S.put(f"hit{c}", 100 * q[o[:n]].mean(), ".0f"); S.put(f"cap{c}", 100 * extra[o[:n]].sum() / extra.sum(), ".0f")
S.put("tebase", 100 * q.mean(), ".0f"); S.put("nte", len(q), ",")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6))
for i, c in ((0, BLUE), (2, ORANGE), (3, AQUA)):
    r = kind == i; ax[0].step(range(61), np.r_[1, km(obs[r], event[r])] * 100, color=c, label=KIND[i])
ax[0].axvline(DAY, color=GRAY, lw=1, ls=":"); ax[0].set(xlabel="Silent days", ylabel="Still silent (%)", title="Kaplan-Meier by next step", xlim=(0, 45)); ax[0].legend(fontsize=7.5)
x = np.arange(1, 101); ax[1].plot(x, [100 * extra[o[:max(1, int(len(o) * c / 100))]].sum() / extra.sum() for c in x], color=BLUE, label="Day-4 score"); ax[1].plot([0, 100], [0, 100], color=GRAY, ls="--", lw=1, label="Random list")
ax[1].set(xlabel="Share of silent jobs on the list (%)", ylabel="Days past day 20 on the list (%)", title="What the list holds"); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
