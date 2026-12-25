"""Can a review see that an action worked, and that it stopped working? All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(1414); S = Study(__file__); N0, RHO, R = 30, .3, 6000


def series(n, r=R):
    x = np.empty((r, n)); x[:, 0] = rng.normal(size=r)
    for t in range(1, n): x[:, t] = RHO * x[:, t - 1] + np.sqrt(1 - RHO ** 2) * rng.normal(size=r)
    return x


f = lambda k: 1 + 2 * sum((1 - j / k) * RHO ** j for j in range(1, k)); se = lambda n: np.sqrt(f(N0) / N0 + f(n) / n)
for n in (4, 8, 12): S.put(f"mde{n}", 2.8016 * se(n), ".2f")


def power(eff, n): x = series(N0 + n); x[:, N0:] += eff; return ((x[:, N0:].mean(1) - x[:, :N0].mean(1)) > 1.96 * se(n)).mean()


# One machine out of eight gets the action. Its effect is 1.5 sigma on its own series, but the shop series dilutes it.
eff, m = 1.5, 8; dil = eff / np.sqrt(m)
for n in (4, 12): S.put(f"pw_own{n}", 100 * power(eff, n), ".0f"); S.put(f"pw_shop{n}", 100 * power(dil, n), ".0f")
S.put("dil", dil, ".2f"); S.put("false", 100 * power(0, 8), ".1f")
# A gain that decays after closure: linear loss of the full effect between week 8 and week 20 after the action
H = 40; g = np.r_[np.ones(8), np.linspace(1, 0, 12), np.zeros(H - 20)]


def reopen(x):
    """The first 8 weeks are the closure window. Reopen if a 4-week mean falls below the midpoint of old and new, twice in a row."""
    b, y = x[:, :N0].mean(1), x[:, N0:]; mid = (b + y[:, :8].mean(1)) / 2; k = np.cumsum(np.c_[np.zeros(len(y)), y], 1); m4 = (k[:, 4:] - k[:, :-4]) / 4
    lo = m4[:, 8:] < mid[:, None]; two = lo[:, 1:] & lo[:, :-1]; return np.where(two.any(1), two.argmax(1) + 13, 99)


for e, k in ((1.5, "a"), (2.5, "b")):
    x = series(N0 + H); x[:, N0:] += e * g; r = reopen(x); z = series(N0 + H); z[:, N0:] += e; q = reopen(z)
    S.put("found_" + k, 100 * (r < 99).mean(), ".0f"); S.put("wk_" + k, np.median(r), ".0f"); S.put("fr_" + k, 100 * (q < 99).mean(), ".0f")
    if k == "b": keep = r
# A closed action with no decay check: the average value over 40 weeks against the claim at week 8
S.put("claim", 100 * g.mean(), ".0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); n = np.arange(2, 17); ax[0].plot(n, [100 * power(eff, i) for i in n], color=BLUE, label="Series of the one machine"); ax[0].plot(n, [100 * power(dil, i) for i in n], color=ORANGE, label="Series of the whole shop"); ax[0].axhline(80, color=GRAY, lw=1, ls=":")
ax[0].set(xlabel="Weeks after the action", ylabel="Chance to see the gain (%)", title="Measure where you acted", ylim=(0, 105)); ax[0].legend(fontsize=7.5, loc="center right")
i = np.flatnonzero(keep < 25)[3]; t = np.arange(-N0, H); x = series(N0 + H, 1)[0]; x[N0:] += 2.5 * g; ax[1].plot(t, x, color=BLUE, lw=1.2); ax[1].plot(t, np.r_[np.zeros(N0), 2.5 * g], color=GRAY, ls="--", lw=1.5); ax[1].axvline(8, color=ORANGE, lw=1.2); ax[1].text(8.5, 4.2, "closed", fontsize=8, color=INK2); ax[1].set(xlabel="Weeks from the action", ylabel="Metric (sigma)", title="A gain that fades after closure", ylim=(-3, 5))
fig.tight_layout(); S.save(fig)
