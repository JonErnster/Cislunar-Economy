"""Moore-Hodgson on real tasks with real due dates. Source: public issue records of the Apache Software Foundation."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections, heapq
from datetime import date

S = Study(__file__); D = lambda s: date.fromisoformat(s[:10]).toordinal(); R = [r for r in csv.DictReader(open(os.path.join(RAW, "jira_due.csv"), encoding="utf-8")) if r["resolved"]]; S.put("raw", len(R))
J = [(r["project"], D(r["created"]), D(r["due"]), float(r["spent_s"]) / 3600, D(r["resolved"])) for r in R]; J = [j for j in J if j[2] >= j[1]]; S.put("n", len(J)); S.put("real_late", 100 * np.mean([j[4] > j[2] for j in J]), ".0f"); S.put("projects", len({j[0] for j in J}))
h = np.array([j[3] for j in J]); S.put("h_med", np.median(h), ".1f"); S.put("h_mean", h.mean(), ".1f"); S.put("h10", 100 * np.sort(h)[::-1][:len(h) // 10].sum() / h.sum(), ".0f"); S.put("slack", np.median([j[2] - j[1] for j in J]), ".0f")
B = collections.defaultdict(list)
for p, c, d, w, _ in J: B[p, d // 91].append((c, d, w))                     # one queue: tasks of one project that are due in the same 13 weeks
B = [v for v in B.values() if len(v) >= 5]; S.put("queues", len(B)); S.put("inq", sum(map(len, B))); S.put("biggest", max(map(len, B)))


def mh(q, t, cap):
    """Moore-Hodgson for the tasks in q from day t. Returns the first task of the plan."""
    h_, s = [], 0
    for j in sorted(q, key=lambda j: j[1]):
        heapq.heappush(h_, (-j[2], j)); s += j[2]
        if s / cap > j[1] + 1 - t: s += heapq.heappop(h_)[0]
    k = [j for _, j in h_]; return min(k, key=lambda j: (j[1], j[2])) if k else min(q, key=lambda j: j[2])


RULE = {"fifo": lambda q, t, c: min(q, key=lambda j: j[0]), "edd": lambda q, t, c: min(q, key=lambda j: j[1]), "spt": lambda q, t, c: min(q, key=lambda j: j[2]), "mh": mh}


def play(tasks, rule, cap):
    """Replay the real tasks through one worker that does cap hours of logged work in one calendar day."""
    a = sorted(tasks); t, i, q, out = float(a[0][0]), 0, [], []
    while i < len(a) or q:
        while i < len(a) and a[i][0] <= t: q.append(a[i]); i += 1
        if not q: t = float(a[i][0]); continue
        j = RULE[rule](q, t, cap); q.remove(j); t += j[2] / cap; out.append(max(0, t - (j[1] + 1)))
    return out


caps = (.25, .5, 1, 2, 4, 8); Y = {r: [] for r in RULE}; Z = {r: [] for r in RULE}; per = {}
for c in caps:
    for r in RULE:
        o = [play(b, r, c) for b in B]; v = np.concatenate(o); Y[r].append(100 * (v > 0).mean()); Z[r].append(v[v > 0].mean() if (v > 0).any() else 0); per[r, c] = np.array([[sum(x > 0 for x in w), len(w)] for w in o])
k = caps.index(1)
for r in RULE: S.put(r, Y[r][k], ".0f"); S.put("d_" + r, Z[r][k], ".0f"); S.put(r + "4", Y[r][caps.index(4)], ".0f"); S.put(r + "25", Y[r][0], ".0f"); S.put("x_" + r, max(max(play(b, r, 1)) for b in B), ".0f")
P = np.c_[per["fifo", 1][:, 0], per["mh", 1][:, 0], per["edd", 1][:, 0], per["fifo", 1][:, 1], per["spt", 1][:, 0]]; S.put("cut", 100 * (1 - Y["mh"][k] / Y["fifo"][k]), ".0f")
for nme, c in (("fifo", 0), ("edd", 2), ("spt", 4)): lo, hi = boot(P, lambda x: 100 * (x[:, c] - x[:, 1]).sum() / x[:, 3].sum()); S.put("g_" + nme, Y[nme][k] - Y["mh"][k], ".0f"); S.put("gl_" + nme, lo, ".0f"); S.put("gh_" + nme, hi, ".0f")
S.data(["hours_per_day"] + [f"late_pct_{r}" for r in RULE] + [f"mean_days_late_{r}" for r in RULE], [[c] + [Y[r][i] for r in RULE] + [Z[r][i] for r in RULE] for i, c in enumerate(caps)])
N = {"fifo": ("First come", GRAY), "edd": ("Earliest due date", AQUA), "spt": ("Shortest first", BLUE), "mh": ("Moore-Hodgson", ORANGE)}; fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8))
for r in RULE: ax[0].plot(range(6), Y[r], "o-", color=N[r][1], label=N[r][0], ms=4)
ax[0].set_xticks(range(6), ["¼", "½", "1", "2", "4", "8"]); ax[0].legend(fontsize=7.5); ax[0].set(xlabel="Logged hours the worker does each day", ylabel="Late tasks (%)", ylim=(0, None), title="Fewer late tasks at each pace")
b = ax[1].barh([N[r][0] for r in RULE][::-1], [Z[r][k] for r in RULE][::-1], color=[N[r][1] for r in RULE][::-1], height=.55); ax[1].bar_label(b, fmt=" %.0f", fontsize=8); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Mean days late, late tasks only", title="The price, at one hour a day", xlim=(0, max(Z[r][k] for r in RULE) * 1.2)); fig.tight_layout(); S.save(fig)
