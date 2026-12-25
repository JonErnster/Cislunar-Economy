"""How much lateness can release rules, capacity and earlier entry remove? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

from shop import jobs, run
S = Study(__file__); R = 16; W = slice(150, 1350)
J = [jobs(s, load=.75) for s in range(1100, 1100 + R)]
late = lambda j, f: 100 * (f > j["due"])[W].mean()
case = {"base": {}, "none": dict(infinite=True), "cap20": dict(speed=1.2), "wip": dict(cap=30), "early10": dict(early=10), "early30": dict(early=30)}
out = {k: np.array([late(j, run(j, **a)) for j in J]) for k, a in case.items()}
S.put("n", R * 1200, ","); S.put("entry", np.mean([100 * (j["due"] < j["t"])[W].mean() for j in J]), ".1f")
for k, v in out.items():
    d = v - out["base"]; S.put(k, v.mean(), ".1f"); h = 2.13 * d.std(ddof=1) / np.sqrt(R)
    if k != "base": S.put(k + "_d", d.mean(), "+.1f"); S.put(k + "_lo", d.mean() - h, "+.1f"); S.put(k + "_hi", d.mean() + h, "+.1f")
b = [run(j) for j in J]; S.put("frac", 100 * np.mean([((j["due"] < j["t"]) & (f > j["due"]))[W].sum() / (f > j["due"])[W].sum() for j, f in zip(J, b)]), ".0f")
S.put("flow", np.mean([(f - j["t"])[W].mean() for j, f in zip(J, b)]), ".1f"); S.put("work", np.mean([np.mean([p.sum() for p in j["p"][W]]) for j in J]), ".1f")
# Jobs that enter on time and do not move in the early-entry case: does the crowd hurt them?
q = []
for j, f in zip(J, b):
    e = run(j, early=10); s = (j["due"] - j["t"] >= 10); s[:150] = False; s[1350:] = False; q.append((100 * (f > j["due"])[s].mean(), 100 * (e > j["due"])[s].mean()))
q = np.mean(q, 0); S.put("stay0", q[0], ".1f"); S.put("stay1", q[1], ".1f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); lab = {"base": "As it is", "wip": "Limit of 30 open jobs", "cap20": "20% more speed", "early10": "Enter 10 days before due", "none": "No queue at all", "early30": "Enter 30 days before due"}
k = list(lab); y = [out[i].mean() for i in k]; b1 = ax[0].barh([lab[i] for i in k][::-1], y[::-1], color=[BLUE, GRAY, BLUE, BLUE, BLUE, INK2], height=.55); ax[0].bar_label(b1, fmt=" %.0f%%", fontsize=8); ax[0].set(xlabel="Jobs that finish late (%)", title="What each lever does", xlim=(0, 65))
sl = np.concatenate([(j["due"] - j["t"])[W] for j in J]); fl = np.concatenate([(f > j["due"])[W] for j, f in zip(J, b)]); e = np.arange(-30, 90, 10); m = [100 * fl[(sl >= a) & (sl < a + 10)].mean() for a in e]
ax[1].bar(e + 5, m, 8.5, color=[ORANGE if a < 0 else BLUE for a in e]); ax[1].set(xlabel="Slack at entry (days)", ylabel="Finish late (%)", title="Late before the queue (orange)")
fig.tight_layout(); S.save(fig)
