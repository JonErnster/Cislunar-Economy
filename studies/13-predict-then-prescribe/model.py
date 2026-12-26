"""Who should get the letter: the person at risk or the person who will react? A real field experiment. Source: Gerber, Green and Larimer (2008)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
S = Study(__file__); R = list(csv.DictReader(open(os.path.join(RAW, "social.csv")))); T = np.array([{"Control": 0, "Neighbors": 1}.get(r["messages"], -1) for r in R]); S.put("all", len(R), ",d")
Y = np.array([float(r["primary2006"]) for r in R]); X = np.array([[r["sex"] == "female", 2006 - int(r["yearofbirth"]), (2006 - int(r["yearofbirth"])) ** 2 / 100, int(r["primary2004"]), min(int(r["hhsize"]), 5)] for r in R], float)
q = T >= 0; X, Y, T = X[q], Y[q], T[q]; S.put("n", len(Y), ",d"); S.put("nt", int(T.sum()), ",d"); S.put("nc", int((T == 0).sum()), ",d")
S.put("yc", 100 * Y[T == 0].mean(), ".1f"); S.put("yt", 100 * Y[T == 1].mean(), ".1f"); S.put("ate", 100 * (Y[T == 1].mean() - Y[T == 0].mean()), ".1f"); fr = np.arange(.05, 1.01, .05); G = {k: [] for k in ("risk", "uplift", "sure")}; A = []; dec = []
Z = np.c_[X, X[:, 1] * X[:, 3], X[:, 0] * X[:, 3]]


def eff(o, T, Y): t = T[o] == 1; return 100 * (Y[o][t].mean() - Y[o][~t].mean())


for s in range(20):
    g = np.random.default_rng(s); b = np.arange(len(Y)) // 200; tr = g.random(b.max() + 1)[b] < .5; te = ~tr      # blocks of 200 rows keep each household together
    f0 = logit_fit(Z[tr & (T == 0)], Y[tr & (T == 0)]); f1 = logit_fit(Z[tr & (T == 1)], Y[tr & (T == 1)]); p0, p1 = f0(Z[te]), f1(Z[te]); y, t = Y[te], T[te]; A.append(auc(p0[t == 0], y[t == 0])); j = g.random(te.sum()) * 1e-9
    for k, sc in (("risk", -p0), ("uplift", p1 - p0), ("sure", p0)): o = np.argsort(-(sc + j)); G[k].append([eff(o[:int(f * len(o))], t, y) for f in fr])
    d = np.clip((np.argsort(np.argsort(p0 + j)) * 5) // len(p0), 0, 4); dec.append([eff(np.where(d == z)[0], t, y) for z in range(5)])
M = {k: np.mean(v, 0) for k, v in G.items()}; sd = {k: np.std(v, 0) for k, v in G.items()}; S.put("auc", np.mean(A), ".2f"); i = 3; ate = float(S.v["ate"])
for k in G: S.put(k + "20", M[k][i], ".1f"); S.put(k + "s", sd[k][i], ".1f"); S.put(k + "w", 10 * M[k][i], ".0f")
S.put("rnd", 10 * ate, ".0f"); S.put("rat", M["uplift"][i] / M["risk"][i], ".1f"); S.put("win", sum(a[i] > b[i] for a, b in zip(G["uplift"], G["risk"]))); dm = np.mean(dec, 0); ds = np.std(dec, 0)
for z in range(5): S.put(f"d{z+1}", dm[z], ".1f")
S.data(["share_contacted", "effect_risk_first", "effect_uplift_first", "effect_surest_first"], [[f, M["risk"][z], M["uplift"][z], M["sure"][z]] for z, f in enumerate(fr)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); ax[0].bar(range(1, 6), dm, color=[ORANGE] + [GRAY] * 4, width=.62); ax[0].axhline(ate, color=INK2, lw=.8, ls=":"); ax[0].set(xlabel="Fifth of people, least likely to vote first", ylabel="Effect of the letter (points)", title="The highest risk reacts least" if dm[0] == dm.min() else "Effect of the letter by risk"); ax[0].grid(axis="x", visible=False)
for k, c, l in (("uplift", BLUE, "Largest expected effect"), ("risk", ORANGE, "Highest risk")): ax[1].plot(100 * fr, fr * M[k] * 10, color=c, label=l)
ax[1].plot(100 * fr, fr * ate * 10, color=GRAY, lw=1.2, label="Random"); ax[1].legend(fontsize=7.5); ax[1].set(xlabel="People who get the letter (%)", ylabel="Extra voters per 1,000 people", title="Same letters, other lists"); fig.tight_layout(); S.save(fig)
