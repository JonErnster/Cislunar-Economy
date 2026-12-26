"""Rank delayed projects by money or by age: real public projects. Source: NYC Open Data fb86-vt7u (Capital Projects Dashboard)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
from datetime import date

S = Study(__file__); Q = [r for r in csv.DictReader(open(os.path.join(RAW, "nyc_capital.csv"), encoding="utf-8")) if r["pid"]]; P = lambda s: date.fromisoformat(s[:10])
key = lambda r: (r["managing_agency"], r["pid"]); at = lambda p: {key(r): r for r in Q if r["reporting_period"] == p}; live = ("Design", "Construction Procurement", "Construction", "Construction procurement")


def pair(p0, p1):
    A, B = at(p0), at(p1); o = []
    for k, a in A.items():
        b = B.get(k)
        if b is None or a["current_phase"] not in live or not (a["forecast_completion"] and b["forecast_completion"] and a["total_budget"]): continue
        st = a["actual_design_start"] or a["actual_construction_start"]; m = float(a["total_budget"])
        if not st or m <= 0 or P(st) > date(int(p0[:4]), int(p0[4:]), 28): continue
        o.append((m / 1e6, (date(int(p0[:4]), int(p0[4:]), 28) - P(st)).days / 365.25, max(0, (P(b["forecast_completion"]) - P(a["forecast_completion"])).days)))
    return np.array(o)


X = pair("202409", "202509"); m, age, slip = X.T; cost = m * slip; n = len(X); S.put("n", n); S.put("bud", m.sum() / 1e3, ".1f"); S.put("med", np.median(m), ".1f"); S.put("age", np.median(age), ".1f")
S.put("slip_any", 100 * (slip > 0).mean(), ".0f"); S.put("slip_med", np.median(slip), ".0f"); S.put("slip_mean", slip.mean(), ".0f"); S.put("dd", cost.sum() / 1e6, ".1f")
fr = np.linspace(0, 1, 101); cur = lambda s, c: np.r_[0, np.cumsum(c[np.argsort(-s, kind="stable")])][np.round(fr * len(c)).astype(int)] / c.sum() * 100
C = {"money": cur(m, cost), "age": cur(age, cost), "slip": cur(slip, cost), "best": cur(cost, cost)}
for k in C:
    for q in (10, 20): S.put(f"{k}{q}", C[k][q], ".0f")
g = lambda s, q: lambda x: 100 * x[np.argsort(-x[:, s], kind="stable")][:int(q * len(x))][:, [0, 2]].prod(1).sum() / x[:, [0, 2]].prod(1).sum()
for k, s in (("money", 0), ("age", 1)): lo, hi = boot(X, g(s, .1)); S.put(k + "_lo", lo, ".0f"); S.put(k + "_hi", hi, ".0f")
r = lambda a: np.argsort(np.argsort(a)); S.put("cor_age", np.corrcoef(r(age), r(slip))[0, 1], ".2f"); S.put("cor_m", np.corrcoef(r(m), r(slip))[0, 1], ".2f"); S.put("cor_am", np.corrcoef(r(age), r(m))[0, 1], ".2f")
old = age >= np.quantile(age, .9); S.put("old_slip", slip[old].mean(), ".0f"); S.put("rest_slip", slip[~old].mean(), ".0f"); S.put("m10", 100 * np.sort(m)[::-1][:n // 10].sum() / m.sum(), ".0f")
Y = pair("202309", "202409"); c2 = Y[:, 0] * Y[:, 2]; S.put("n2", len(Y)); S.put("money2", cur(Y[:, 0], c2)[10], ".0f"); S.put("age2", cur(Y[:, 1], c2)[10], ".0f")
S.data(["share_of_projects"] + list(C), [[f] + [C[k][i] for k in C] for i, f in enumerate(fr)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); 
for k, c, l in (("best", GRAY, "Known after the year"), ("money", BLUE, "Largest budget first"), ("age", ORANGE, "Oldest first")): ax[0].plot(100 * fr, C[k], color=c, label=l)
ax[0].plot([0, 100], [0, 100], color="#c9c8c2", lw=1); ax[0].legend(fontsize=7.5, loc="lower right"); ax[0].set(xlabel="Projects on the list (%)", ylabel="Dollar-days of delay (%)", title="Where the cost of delay is")
b = ax[1].barh(["Oldest first", "Largest budget first", "Known after the year"], [C["age"][10], C["money"][10], C["best"][10]], color=[ORANGE, BLUE, GRAY], height=.55); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Dollar-days on the first 10% of the list", title="If you can only look at 10%", xlim=(0, 110)); fig.tight_layout(); S.save(fig)
