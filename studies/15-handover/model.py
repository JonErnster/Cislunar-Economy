"""Which properties let a management tool live after its builder leaves? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(1515); S = Study(__file__); R, H = 40000, 24     # months after the builder leaves


def live(own, ops=1, alarm=False, forum=False, shared=6, runs=R):
    """own: parts tied to the builder. shared: normal parts. A break needs a person who sees it and can repair it."""
    t = np.full(runs, H, float); alive = np.ones(runs, bool); n = np.full(runs, ops); keyed = rng.random(runs) < .96 ** own   # each personal part has a chance of 4% to end the tool at once
    alive &= keyed; t[~keyed] = 0
    for m in range(1, H + 1):
        n -= rng.binomial(n, .03); n = np.where((n < ops) & forum & (n > 0), n + (rng.random(runs) < .5), n)   # a forum that reads the output replaces an operator
        brk = rng.random(runs) < 1 - (1 - .01) ** shared * (1 - .02) ** own; see = rng.random(runs) < (.95 if alarm else .75 if forum else .5); fix = (n > 0) & see & (rng.random(runs) < .95 - .05 * min(own, 9))
        die = alive & ((brk & ~fix) | (rng.random(runs) < (.003 if forum else .03))); t[die] = m; alive &= ~die
    return t, alive


D = {"asis": dict(own=6), "doc": dict(own=6, ops=2), "clean": dict(own=0), "clean2": dict(own=0, ops=2, alarm=True), "full": dict(own=0, ops=2, alarm=True, forum=True), "forum9": dict(own=6, ops=2, alarm=True, forum=True)}; cur = {}
for k, a in D.items(): t, al = live(**a); S.put(k, 100 * al.mean(), ".0f"); S.put(k + "_med", np.median(t), ".0f"); S.put(k + "_y1", 100 * (t > 12).mean(), ".0f"); cur[k] = [100 * (t > m).mean() if m < H else 100 * al.mean() for m in range(H + 1)]
full = live(**D["full"])[1].mean()
for k, a in (("no_own", dict(D["full"], own=3)), ("no_ops", dict(D["full"], ops=1)), ("no_alarm", dict(D["full"], alarm=False)), ("no_forum", dict(D["full"], forum=False))): S.put(k, 100 * (live(**a)[1].mean() - full), "+.0f")
for s, k in ((12, "big"), (3, "small")): S.put("size_" + k, 100 * live(**dict(D["full"], shared=s))[1].mean(), ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6))
for k, l, c in (("asis", "As built", GRAY), ("doc", "As built + two operators", ORANGE), ("clean2", "No personal parts, alarm", AQUA), ("full", "+ a meeting that reads it", BLUE)): ax[0].plot(range(H + 1), cur[k], color=c, label=l)
ax[0].set(xlabel="Months after the builder leaves", ylabel="Still in use (%)", title="Survival of the tool", ylim=(0, 105)); ax[0].legend(fontsize=7, loc="upper center", bbox_to_anchor=(.45, -.33), ncol=2, columnspacing=.8)
k = ["no_forum", "no_own", "no_alarm", "no_ops"]; l = ["Lose the meeting", "Keep 3 personal parts", "Lose the alarm", "One operator, not two"]; y = [float(S.v[i]) for i in k]; o = np.argsort(y)[::-1]; b = ax[1].barh([l[i] for i in o], [y[i] for i in o], color=BLUE, height=.5); ax[1].bar_label(b, fmt="%.0f ", fontsize=8); ax[1].set(xlabel="Change in 24-month survival (points)", title="Take one property away"); ax[1].margins(x=.15); ax[1].tick_params(axis="y", labelsize=7.5)
fig.tight_layout(); S.save(fig)
