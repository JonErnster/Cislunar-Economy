"""Which quiet requests stay quiet? Real requests to the parks department. Source: NYC Open Data erm2-nwe9 (311 Service Requests)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections
from datetime import datetime

S = Study(__file__); P = lambda s: datetime.fromisoformat(s[:19]).timestamp() / 86400; CUT = P("2025-07-01T00:00:00")


def load(y):
    R = list(csv.DictReader(open(os.path.join(RAW, f"nyc_311_parks_{y}.csv"), encoding="utf-8"))); c = np.array([P(r["created_date"]) for r in R]); e = np.array([P(r["closed_date"]) if r["closed_date"] else np.inf for r in R]); return R, e - c


A, da = load(2023); B, db = load(2024); S.put("n23", len(A), ",d"); S.put("n24", len(B), ",d"); S.put("n", len(A) + len(B), ",d"); d = db
for k in (1, 4, 7, 30, 90, 180): S.put(f"s{k}", 100 * (d > k).mean(), ".0f")
S.put("open365", 100 * (d > 365).mean(), ".0f"); L = 90; q = d > 4; S.put("q4", int(q.sum()), ",d"); S.put("base", 100 * (d[q] > L).mean(), ".0f"); S.put("base0", 100 * (d > L).mean(), ".0f")
# Score known at the start: the share of last year's requests of the same kind that were still open after 90 days, given four quiet days
known = np.array([r["created_date"] < "2023-10-03" for r in A]); qa = (da > 4) & known; K = [lambda r: (r["complaint_type"], r["descriptor"], r["borough"]), lambda r: (r["complaint_type"], r["descriptor"]), lambda r: r["complaint_type"]]; T = []
for k in K:
    t = collections.defaultdict(lambda: [0, 0])
    for r, o, l in zip(A, qa, da > L):
        if o: v = t[k(r)]; v[0] += l; v[1] += 1
    T.append(t)
g = (da[qa] > L).mean()


def score(r, lev):
    p = g
    for k, t in list(zip(K, T))[::-1][:lev]: v = t.get(k(r), (0, 0)); p = (v[0] + 20 * p) / (v[1] + 20)
    return p


y = (d[q] > L).astype(float); s = {n: np.array([score(r, l) for r, o in zip(B, q) if o]) for n, l in (("type", 1), ("full", 3))}; S.put("auc1", auc(s["type"], y), ".2f"); S.put("auc", auc(s["full"], y), ".2f")
ex = np.minimum(d[q], 365) - L; ex = np.maximum(ex, 0); o = np.argsort(-s["full"], kind="stable"); fr = np.linspace(0, 1, 101); cum = np.r_[0, np.cumsum(ex[o])] / ex.sum() * 100; S.put("cap10", cum[int(.1 * len(o))], ".0f"); S.put("cap30", cum[int(.3 * len(o))], ".0f"); S.put("p10", 100 * y[o[:len(o) // 10]].mean(), ".0f")
# How does the answer change with the waiting time before the look?
for k in (0, 1, 4, 7, 14, 30): w = d > k; S.put(f"c{k}", 100 * (d[w] > L).mean(), ".0f")
f = s["full"]; b = np.quantile(f, np.linspace(0, 1, 11)); i = np.clip(np.searchsorted(b, f, "right") - 1, 0, 9); cal = [(f[i == j].mean(), y[i == j].mean()) for j in range(10) if (i == j).any()]; S.put("cal_err", 100 * np.mean([abs(a_ - b_) for a_, b_ in cal]), ".0f"); S.put("pred", 100 * f.mean(), ".0f")
nm = {"Damaged Tree": "Damaged tree", "Maintenance or Facility": "Maintenance", "New Tree Request": "New tree request", "Violation of Park Rules": "Rule violation"}; X = np.r_[np.linspace(0, 10, 101), np.arange(11, 366)]; cv = {k: [100 * (d[[r["complaint_type"] == k for r in B]] > x).mean() for x in X] for k in nm}
for j, k in enumerate(nm): S.put(f"k{j}", cv[k][int(np.argmin(abs(X - 90)))], ".0f")
S.data(["days"] + list(nm), [[x] + [cv[k][i] for k in nm] for i, x in enumerate(X)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9))
for k, c in zip(nm, (BLUE, ORANGE, AQUA, GRAY)): ax[0].plot(X, cv[k], color=c, label=nm[k])
ax[0].legend(fontsize=7.5, loc=(.14, .4)); ax[0].set(xlabel="Days since the request", ylabel="Still open (%)", ylim=(0, 112), xlim=(0, 365), title="Same agency, very different waits")
ax[1].plot(100 * fr, cum[np.round(fr * len(o)).astype(int)], color=BLUE); ax[1].plot([0, 100], [0, 100], color=GRAY, lw=1); ax[1].set(xlabel="Requests on the list (%)", ylabel="Days past day 90 (%)", title="Ranked on day four, from last year"); fig.tight_layout(); S.save(fig)
