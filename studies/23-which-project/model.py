"""Which project does a work session belong to? Compare link rules on sessions with a known answer. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(2323); S = Study(__file__); N, P = 20000, 12; w = 1 / np.arange(1, P + 1); w /= w.sum()
true = rng.choice(P, N, p=w)
def noisy(p, q=None):
    x = np.where(rng.random(N) < p, true, rng.choice(P, N, p=w)); return x
folder = np.where(rng.random(N) < .28, noisy(.80), -1)              # most sessions start in a general folder
title = np.where(rng.random(N) < .18, noisy(.85), -1)
reads = rng.poisson(3.0, N); votes = np.zeros((N, P), int)          # paths that the session reads before it writes
for i in range(N):
    if reads[i]: np.add.at(votes[i], np.where(rng.random(reads[i]) < .60, true[i], rng.choice(P, reads[i], p=w)), 1)
top = votes.max(1); lead = top - np.sort(votes, 1)[:, -2]; act = np.where(top > 0, votes.argmax(1), -1)
rules = {"map": np.where(folder >= 0, folder, title), "act": act, "act2": np.where(lead >= 2, act, -1), "both": np.where(lead >= 2, act, np.where(folder >= 0, folder, title))}
rules["agree"] = np.where((act >= 0) & ((act == folder) | (act == title) | (lead >= 3)), act, -1)
for k, r in rules.items(): on = r >= 0; S.put(k + "_cov", 100 * on.mean(), ".0f"); S.put(k + "_right", 100 * (r == true).mean(), ".0f"); S.put(k + "_prec", 100 * (r[on] == true[on]).mean(), ".0f")
S.put("n", N, ","); 
for n in (30, 100, 400): lo, hi = wilson(round(.40 * n), n); S.put(f"w{n}", f"{100*lo:.0f} to {100*hi:.0f}")
# A leak: if the test counts evidence that comes after the first write, the rule looks better than it is
leak = votes.copy(); leak[np.arange(N), true] += rng.poisson(1.5, N); S.put("leak", 100 * (np.where(leak.max(1) > 0, leak.argmax(1), -1) == true).mean(), ".0f")
cur = []
for t in range(0, 6): on = (lead >= t) & (top > 0); cur.append((100 * on.mean(), 100 * (act[on] == true[on]).mean()))
cur = np.array(cur); S.put("t95", int(np.argmax(cur[:, 1] >= 95)) if (cur[:, 1] >= 95).any() else "none"); S.put("t95cov", cur[int(np.argmax(cur[:, 1] >= 95)), 0], ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); k = ["map", "act", "act2", "both"]; l = ["Folder or title", "Most-read project", "Most-read, lead of 2", "Lead of 2, then folder"]; y = np.arange(4)[::-1]
a = np.array([float(S.v[i + "_right"]) for i in k]); b = np.array([float(S.v[i + "_cov"]) for i in k]) - a; ax[0].barh(y, a, .55, color=BLUE, label="Right"); ax[0].barh(y, b, .55, left=a, color=ORANGE, label="Wrong", edgecolor="white"); ax[0].barh(y, 100 - a - b, .55, left=a + b, color="#e8e7e2", label="No link")
for i in range(4): ax[0].text(a[i] / 2, y[i], f"{a[i]:.0f}", ha="center", va="center", color="white", fontsize=8)
ax[0].set_yticks(y, l, fontsize=8); ax[0].set(xlabel="Sessions (%)", title="What each rule does"); ax[0].legend(fontsize=7.5, ncol=3, loc="upper center", bbox_to_anchor=(.4, -.3)); ax[0].grid(False)
ax[1].plot(cur[:, 0], cur[:, 1], color=BLUE, marker="o", ms=5)
for i, (x, yy) in enumerate(cur): ax[1].annotate(f"{i}", (x, yy), textcoords="offset points", xytext=(5, 5), fontsize=8, color=INK2)
ax[1].set(xlabel="Sessions with a link (%)", ylabel="Links that are right (%)", title="Label: votes the winner must lead by", ylim=(60, 108)); fig.tight_layout(); S.save(fig)
