"""Score late risk, then choose which jobs to expedite. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(1313); S = Study(__file__)
SPEED = .55       # an expedited job takes this share of its normal time


def make(n, g):
    work = g.gamma(1.6, 6, n); slack = g.gamma(2.2, 16, n) + 2; ops = g.integers(2, 12, n); new = g.random(n) < .2; busy = g.normal(size=n)
    mu = np.log(work * 1.3 + 1.1 * ops) + .30 * new + .22 * busy; flow = np.exp(mu + .5 * g.normal(size=n))
    return dict(X=np.c_[np.log(work / slack), np.log(slack), np.log(work), ops, new, busy], cr=work / slack, slack=slack, work=work, flow=flow, late=(flow > slack).astype(float), saved=(flow > slack) & (flow * SPEED <= slack))


tr, te = make(1200, rng), make(6000, rng); f = logit_fit(tr["X"], tr["late"]); g1 = logit_fit(tr["X"][:, :1], tr["late"]); p, p1 = f(te["X"]), g1(te["X"][:, :1]); y = te["late"]
S.put("base", 100 * y.mean(), ".0f"); S.put("auc", auc(p, y), ".2f"); S.put("auc1", auc(p1, y), ".2f"); S.put("brier", ((p - y) ** 2).mean(), ".3f"); S.put("brier1", ((p1 - y) ** 2).mean(), ".3f")
q = np.quantile(te["cr"], [.2, .8]); S.put("lowq", 100 * y[te["cr"] <= q[0]].mean(), ".0f"); S.put("highq", 100 * y[te["cr"] >= q[1]].mean(), ".0f")
o = np.argsort(-p); S.put("top20", 100 * y[o[:1200]].sum() / y.sum(), ".0f")
# The chance that an expedite saves the job: fit it on a randomized trial, where we see the result of both choices only once
tl = make(1200, rng); treat = rng.random(1200) < .5; miss = np.where(treat, tl["flow"] * SPEED > tl["slack"], tl["late"]).astype(float)
h1, h0 = logit_fit(tl["X"][treat], miss[treat]), logit_fit(tl["X"][~treat], miss[~treat]); up = np.maximum(h0(te["X"]) - h1(te["X"]), 0)
WK, B = 40, .15; idx = np.arange(6000).reshape(-1, WK); res = {}


def knap(v, w, cap):
    u = np.maximum(1, np.round(w)).astype(int); C = int(cap); t = np.zeros((len(v) + 1, C + 1))
    for i in range(len(v)): t[i + 1] = t[i]; t[i + 1, u[i]:] = np.maximum(t[i, u[i]:], t[i, :C + 1 - u[i]] + v[i]) if u[i] <= C else t[i, u[i]:]
    c, s = C, []
    for i in range(len(v), 0, -1):
        if t[i, c] != t[i - 1, c]: s.append(i - 1); c -= u[i - 1]
    return s


def pick(score, w, cap):
    s, c = [], cap
    for i in np.argsort(-score, kind="stable"):
        if max(1, round(w[i])) <= c: s.append(i); c -= max(1, round(w[i]))
    return s


for name in ("random", "risk", "riskhr", "knap", "uplift", "oracle"):
    n = 0; k = 0
    for w in idx:
        h = te["work"][w]; cap = int(B * h.sum())
        s = {"random": lambda: pick(rng.random(WK), h, cap), "risk": lambda: pick(p[w], h, cap), "riskhr": lambda: pick(p[w] / h, h, cap), "knap": lambda: knap(p[w], h, cap), "uplift": lambda: knap(up[w], h, cap), "oracle": lambda: knap(te["saved"][w] + 0., h, cap)}[name]()
        n += te["saved"][w][s].sum(); k += len(s)
    res[name] = n; S.put(name, 100 * n / y.sum(), ".0f"); S.put(name + "_n", k / len(idx), ".1f")
S.put("auto", 100 * te["saved"].sum() / y.sum(), ".0f")
for e, k in ((.5, "50"), (.3, "30")):
    a, b = .5, .5 * (1 - e); S.put("arm" + k, np.ceil((1.96 + .8416) ** 2 * (a * (1 - a) + b * (1 - b)) / (a - b) ** 2), ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); e = np.quantile(te["cr"], np.linspace(0, 1, 11)); m = [100 * y[(te["cr"] >= a) & (te["cr"] <= b)].mean() for a, b in zip(e[:-1], e[1:])]
ax[0].bar(range(1, 11), m, .7, color=BLUE); ax[0].set(xlabel="Tenth of jobs, by work / slack", ylabel="Finish late (%)", title="One ratio carries most of the signal")
lab = {"random": "Random", "risk": "Highest risk first", "riskhr": "Risk per hour", "knap": "Knapsack on risk", "uplift": "Knapsack on uplift", "oracle": "Perfect foresight"}; k = list(lab); b = ax[1].barh([lab[i] for i in k][::-1], [100 * res[i] / y.sum() for i in k][::-1], color=[GRAY, BLUE, BLUE, BLUE, BLUE, GRAY], height=.55); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[1].set(xlabel="Late jobs that the list saves (%)", title="Same hours, different list"); ax[1].margins(x=.15)
fig.tight_layout(); S.save(fig)
