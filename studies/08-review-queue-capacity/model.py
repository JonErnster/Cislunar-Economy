"""How often does a backlog plan built on averages fail? 25 years of device reviews. Source: FDA 510(k) database."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import zipfile
from datetime import date

S = Study(__file__); t = zipfile.ZipFile(os.path.join(RAW, "fda_510k.zip")).read("pmn96cur.txt").decode("latin-1").splitlines(); h = t[0].split("|"); i, j = h.index("DATERECEIVED"), h.index("DECISIONDATE")
P = lambda s: date(int(s[6:]), int(s[:2]), int(s[3:5])).toordinal(); X = np.array([(P(r[i]), P(r[j])) for r in (l.split("|") for l in t[1:])]); S.put("rec", len(X), ",d")
a0, a1 = date(2001, 1, 1).toordinal(), date(2024, 12, 30).toordinal(); W = (a1 - a0) // 7; edge = a0 + 7 * np.arange(W + 1); I = np.histogram(X[:, 0], edge)[0]; O = np.histogram(X[:, 1], edge)[0]; Lv = np.array([((X[:, 0] < e) & (X[:, 1] >= e)).sum() for e in edge])
S.put("weeks", W, ",d"); S.put("lam", I.mean(), ".0f"); S.put("sdw", I.std(), ".0f"); S.put("lvl", Lv.mean(), ",.0f"); S.put("lmin", Lv.min(), ",d"); S.put("lmax", Lv.max(), ",d"); S.put("pois", I.mean() ** .5, ".0f")
win, H = 26, (6, 12, 26); E = {}
for k in H:
    e = np.array([I[s:s + k].sum() - k * I[s - win:s].mean() for s in range(52, W - k)]); E[k] = e; ey = np.array([I[s:s + k].sum() - I[s - 52:s - 52 + k].sum() for s in range(52, W - k)])
    S.put(f"fail{k}", 100 * (e > 0).mean(), ".0f"); S.put(f"q{k}", np.quantile(e, .8) / k, ".1f"); S.put(f"qp{k}", 100 * np.quantile(e, .8) / k / I.mean(), ".0f"); S.put(f"q90{k}", 100 * np.quantile(e, .9) / k / I.mean(), ".0f"); S.put(f"sd{k}", e.std(), ".0f"); S.put(f"th{k}", (k * I.mean() * (1 + k / win)) ** .5, ".0f"); S.put(f"faily{k}", 100 * (ey > 0).mean(), ".0f")
# Backtest: choose the margin on the years before 2013, test it after
c = 52 * 12
for k in H: e = E[k]; q = np.quantile(e[:c - 52 - k], .8); S.put(f"bt{k}", 100 * (e[c - 52:] <= q).mean(), ".0f")
ex = [Lv[s + 12] - Lv[s] for s in range(52, W - 12)]; S.put("mv12", np.std(ex), ".0f"); S.put("mvp", 100 * np.std(ex) / Lv.mean(), ".0f"); wt = X[:, 1] - X[:, 0]; q = (X[:, 0] >= a0) & (X[:, 0] < a1); S.put("days", wt[q].mean(), ".0f"); S.put("little", I.mean() / 7 * wt[q].mean(), ",.0f")
m = np.arange(0, 25); cv = {k: [100 * (E[k] <= x / 100 * I.mean() * k).mean() for x in m] for k in H}; S.data(["margin_percent"] + [f"chance_{k}_weeks" for k in H], [[x] + [cv[k][n] for k in H] for n, x in enumerate(m)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); yr = 2001 + np.arange(W + 1) * 7 / 365.25; ax[0].plot(yr, Lv, color=BLUE, lw=1.3); ax[0].set(ylabel="Reviews in progress", ylim=(0, None), title="A real review queue never sits still")
for k, col in zip(H, (GRAY, BLUE, ORANGE)): ax[1].plot(m, cv[k], color=col, label=f"{k} weeks")
ax[1].axhline(80, color=INK2, lw=.8, ls=":"); ax[1].legend(fontsize=7.5, loc="lower right"); ax[1].set(xlabel="Closures planned above average arrivals (%)", ylabel="Plans that hold (%)", ylim=(30, 102), title="A plan with no margin is a coin toss"); fig.tight_layout(); S.save(fig)
