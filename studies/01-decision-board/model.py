"""Alarm rules for a weekly metric: false alarms, delay and regret. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(101)
S = Study(__file__)
RHO, BASE, WEEKS, RUNS = 0.30, 26, 52, 6000


def noise(runs, n):
    e = rng.normal(size=(runs, n)) * np.sqrt(1 - RHO ** 2)
    x = np.empty((runs, n)); x[:, 0] = rng.normal(size=runs)
    for t in range(1, n):
        x[:, t] = RHO * x[:, t - 1] + e[:, t]
    return x


def alarms(x):
    """Each rule sees 26 baseline weeks, then the live weeks. Returns a boolean array per rule."""
    b, y = x[:, :BASE], x[:, BASE:]
    c = b.mean(1, keepdims=True)
    sig = np.abs(np.diff(b, axis=1)).mean(1, keepdims=True) / 1.128
    sd = b.std(1, ddof=1, keepdims=True)
    hi3, hi2 = y > c + 3 * sig, y > c + 2 * sig
    z = np.zeros_like(hi3[:, :1])
    two = hi2 & np.c_[z, hi2[:, :-1]]
    # AR(1) variance of a 4-week mean
    f = 1 + 2 * sum((1 - j / 4) * RHO ** j for j in range(1, 4))
    k = np.cumsum(np.c_[np.zeros((len(y), 1)), y], axis=1)
    m4 = np.full(y.shape, -np.inf); m4[:, 3:] = (k[:, 4:] - k[:, :-4]) / 4
    mean4 = m4 > c + 2 * sd * np.sqrt(f / 4)
    up = y > c
    run8 = np.zeros_like(up); n = np.zeros(len(y), int)
    for t in range(y.shape[1]):
        n = np.where(up[:, t], n + 1, 0); run8[:, t] = n >= 8
    return {"limit": hi3, "two": two, "mean4": mean4, "run8": hi3 | run8}


def fresh(a):
    """A false alarm is a new alarm after a week with no alarm."""
    return (a & ~np.c_[np.zeros((len(a), 1), bool), a[:, :-1]]).sum(1)


quiet = noise(RUNS, BASE + WEEKS)
fa = {k: fresh(a).mean() for k, a in alarms(quiet).items()}
delay = {}
for step in (1.0, 2.0):
    x = noise(RUNS, BASE + WEEKS); x[:, BASE:] += step
    for k, a in alarms(x).items():
        d = np.where(a.any(1), a.argmax(1) + 1, WEEKS)
        delay[k, step] = (np.median(d), d.mean())
for k in fa:
    S.put(k + "_fa", fa[k], ".1f")
    S.put(k + "_d1", delay[k, 1.0][0], ".0f"); S.put(k + "_d2", delay[k, 2.0][0], ".0f")
    S.put(k + "_m2", delay[k, 2.0][1], ".1f"); S.put(k + "_m1", delay[k, 1.0][1], ".1f")
# Cost ratio at which the mean rule and the limit rule have the same regret, one step a year
num = delay["limit", 1.0][1] - delay["mean4", 1.0][1]
S.put("ratio1", num / (fa["mean4"] - fa["limit"]), ".1f")
num = delay["limit", 2.0][1] - delay["mean4", 2.0][1]
S.put("ratio2", num / (fa["mean4"] - fa["limit"]), ".1f")
# Many metrics on one page
p = alarms(quiet)["limit"].mean()
for n in (4, 30):
    S.put(f"any{n}", 100 * (1 - (1 - p) ** n), ".0f")
S.put("pweek", 100 * p, ".1f")
# A pair of metrics that cancel: the total is stable, the split moves
R = 4000
tot = 100 + 6 * noise(R, BASE + 12)
share = 0.55 + 0.03 * noise(R, BASE + 12); share[:, BASE:] += 0.12
rest = tot * (1 - share)
S.put("pair_part", 100 * alarms(tot * share)["mean4"][:, :12].any(1).mean(), ".0f")
S.put("pair_sum", 100 * alarms(tot)["mean4"][:, :12].any(1).mean(), ".0f")
S.put("pair_drop", 100 * (1 - rest[:, BASE:].mean() / rest[:, :BASE].mean()), ".0f")
S.put("pair_tot", 100 * (tot[:, BASE:].mean() / tot[:, :BASE].mean() - 1), ".1f")

fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.7))
r = np.linspace(0, 8, 100)
for k, lab, c in (("limit", "3-sigma limit", GRAY), ("two", "2 of 2 above 2 sigma", AQUA), ("mean4", "4-week mean", BLUE)):
    ax[0].plot(r, fa[k] + r * delay[k, 1.0][1], color=c, label=lab)
ax[0].set(xlabel="Cost of one late week / cost of one false alarm", ylabel="Regret (false alarm units)",
          title="One 1-sigma step a year"); ax[0].legend(fontsize=7.5)
i = 7
ax[1].plot(rest[i], color=ORANGE, label="Hours with a code"); ax[1].plot((tot * share)[i], color=AQUA, label="Hours with no code")
ax[1].plot(tot[i], color=BLUE, label="Total"); ax[1].axvline(BASE - .5, color=GRAY, lw=1, ls=":")
ax[1].set(xlabel="Week", ylabel="Hours", title="The pair cancels", ylim=(0, 150)); ax[1].legend(fontsize=7.5, ncol=2, loc="upper left")
fig.tight_layout(); S.save(fig)
