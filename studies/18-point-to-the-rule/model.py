"""How fast do copied rules go stale, and how much review keeps them current? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(1818); S = Study(__file__); LAM = 1 / 14          # a source rule changes every 14 months on average
stale = lambda T, l=LAM: 1 - (1 - np.exp(-l * T)) / (l * T)
for T in (3, 6, 12, 24): S.put(f"st{T}", 100 * stale(T), ".0f")
# Simulation of one library: 40 files, each with rules. A file holds copies or pointers.
def lib(copies, T, months=120, files=40, R=300, link=.004):
    s = np.zeros((R, files), bool); out = np.zeros((R, files), bool); ph = rng.integers(0, max(T, 1), (R, files)); tot = 0
    for m in range(months):
        ch = rng.random((R, files, copies)) < 1 - np.exp(-LAM) if copies else np.zeros((R, files, 1), bool); s |= ch.any(2); rv = (m + ph) % T == 0
        if m >= 24: tot += s.mean()
        s &= ~rv
    return 100 * tot / (months - 24)
for c in (1, 3, 5): S.put(f"file{c}", lib(c, 12), ".0f"); S.put(f"fq{c}", lib(c, 3), ".0f")
# Pointers fail too: a link breaks. The reader sees a broken link; the reader does not see a stale copy.
S.put("broken", 100 * stale(12, .004 * 3), ".0f")
# Review work: files x reviews a year x minutes, plus reviews of changes
def hours(files, T, mins=10, changes=0): return files * 12 / T * mins / 60 + changes * mins / 60
S.put("h12", hours(40, 12), ".0f"); S.put("h3", hours(40, 3), ".0f")
def queue(arr, cap, days=250, R=4000):
    q = np.zeros(R); h = []
    for d in range(days): q = np.maximum(0, q + rng.poisson(arr, R) * 10 - cap); h.append(q.mean() / 10)
    return h
for a, k in ((2.0, "lo"), (2.8, "mid"), (3.5, "hi")): h = queue(a, 30); S.put("q_" + k, h[-1], ".0f"); S.put("u_" + k, 100 * a * 10 / 30, ".0f")
# Months to review for a stale share of 10% or less, for files with n copies
T = np.arange(.25, 36, .05); 
for c in (1, 3, 5): S.put(f"need{c}", T[(stale(T, c * LAM) <= .10)].max(), ".1f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); T = np.linspace(.5, 24, 60)
for c, col in ((5, ORANGE), (3, AQUA), (1, BLUE)): ax[0].plot(T, 100 * stale(T, c * LAM), color=col, label=f"{c} copied rule" + ("s" if c > 1 else ""))
ax[0].axhline(10, color=GRAY, lw=1, ls=":"); ax[0].set(xlabel="Months between reviews", ylabel="Files with a stale rule (%)", title="Copies go stale", ylim=(0, 100)); ax[0].legend(fontsize=7.5)
for a, col, l in ((3.5, ORANGE, "3.5 changes a day"), (2.8, AQUA, "2.8 changes a day"), (2.0, BLUE, "2.0 changes a day")): ax[1].plot(queue(a, 30), color=col, label=l)
ax[1].set(xlabel="Work day", ylabel="Changes that wait", title="One reviewer, 30 minutes a day"); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
