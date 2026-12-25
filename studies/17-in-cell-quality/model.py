"""How much data makes it safe to move an inspection into the cell? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(1717); S = Study(__file__); C = 40000; NEED = 1.33
true = np.clip(rng.gamma(9, .17, C), .3, 3.2); S.put("cap", 100 * (true >= NEED).mean(), ".0f"); S.put("poor", 100 * (true < 1).mean(), ".0f")


def est(cpk, n):
    """Estimated Cpk from n parts, one-sided. Spread is 1, so the limit is 3 cpk above the mean."""
    m = rng.normal(size=len(cpk)) / np.sqrt(n); s = np.sqrt(rng.chisquare(n - 1, len(cpk)) / (n - 1)); return (3 * cpk - m) / (3 * s)


low = lambda c, n: c - 1.645 * np.sqrt(1 / (9 * n) + c ** 2 / (2 * (n - 1)))     # Bissell lower 95% bound
tab = {}
for n in (5, 10, 25, 50, 100):
    c = est(true, n); a, b = c >= NEED, low(c, n) >= NEED
    tab[n] = (100 * (true[a] < NEED).mean(), 100 * a.mean(), 100 * (true[b] < NEED).mean() if b.any() else 0, 100 * b.mean(), 100 * (true[a] < 1).mean())
    for k, v in zip(("pw", "pm", "bw", "bm", "pp"), tab[n]): S.put(f"{k}{n}", v, ".0f" if k in ("pm", "bm") else ".1f")
S.put("need50", 1.33 / (1 - 1.645 * np.sqrt(1 / (9 * 50 * 1.33 ** 2) + 1 / 98)), ".2f")
# Real shops have few parts for each feature: draw n from a skewed distribution
n = np.maximum(2, np.round(np.exp(rng.normal(np.log(9), 1.0, C)))).astype(int); m = rng.normal(size=C) / np.sqrt(n); s = np.sqrt(rng.chisquare(n - 1) / (n - 1)); c = (3 * true - m) / (3 * s); lo = low(c, n)
cls = np.where(n < 10, 0, np.where(lo >= NEED, 1, np.where(c < 1, 3, 2)))
for i, k in enumerate(("few", "self", "second", "full")): S.put("cl_" + k, 100 * (cls == i).mean(), ".0f")
S.put("selfbad", 100 * (true[cls == 1] < NEED).mean(), ".1f"); S.put("naive", 100 * (true[c >= NEED] < NEED).mean(), ".0f"); S.put("naivep", 100 * (true[c >= NEED] < 1).mean(), ".0f")
# Lead time: an inspection queue between steps. Work is 2 h, the queue is 3 days. Move the self-check share into the cell
mv = (cls == 1).mean(); k = 6; g = rng.random((20000, k * 4)) < mv; allin = g.reshape(20000, k, 4).all(2).mean(); S.put("visit", 100 * allin, ".1f"); S.put("visit80", 100 * .8 ** 4, ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); x = np.array([5, 7, 10, 15, 25, 35, 50, 75, 100]); P, B, M = [], [], []
for i in x: c = est(true, i); b = low(c, i) >= NEED; P.append(100 * (true[c >= NEED] < NEED).mean()); B.append(100 * (true[b] < NEED).mean() if b.sum() > 20 else np.nan); M.append(100 * b.mean())
ax[0].plot(x, P, color=ORANGE, marker="o", ms=4, label="Point estimate"); ax[0].plot(x, B, color=BLUE, marker="o", ms=4, label="Lower 95% bound"); ax[0].set(xlabel="Parts measured", ylabel="Passed, but not capable (%)", title="How often the rule is wrong", ylim=(0, None)); ax[0].legend(fontsize=7.5)
l = ["Too few parts", "Self-check", "Second check", "Full inspection"]; y = [100 * (cls == i).mean() for i in range(4)]; b = ax[1].barh(l[::-1], y[::-1], color=[BLUE, BLUE, BLUE, GRAY], height=.55); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[1].set(xlabel="Share of features (%)", title="Four classes, thin data"); ax[1].margins(x=.15)
fig.tight_layout(); S.save(fig)
