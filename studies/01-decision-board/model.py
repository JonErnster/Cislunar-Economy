"""Alarm rules on real weekly metrics: on-time rates of 15 US airlines in 2024. Source: Bureau of Transportation Statistics."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
from flights import flights

S = Study(__file__); F = flights(); air = F["Reporting_Airline"]; names = np.unique(air); wk = ((F["day"] - np.datetime64("2024-01-01")).astype(int) // 7); W = 52; use = wk < W
bad = np.where((F["Cancelled"] == 1) | (F["Diverted"] == 1), 1.0, (F["ArrDelay"] >= 15).astype(float))      # late 15 minutes or more, canceled or diverted
i = np.searchsorted(names, air); N = np.zeros((len(names), W)); B = N.copy(); np.add.at(N, (i[use], wk[use]), 1); np.add.at(B, (i[use], wk[use]), bad[use]); X = 100 * B / N; T = 100 * B.sum(0) / N.sum(0)
S.put("n", int(use.sum()), ",d"); S.put("air", len(names)); S.put("tot", T.mean(), ".0f"); S.put("tmin", T.min(), ".0f"); S.put("tmax", T.max(), ".0f")
M = 12                                                     # limits come from the 12 weeks before


def alarms(x, rule):
    """Weeks in which the rule fires. mr = natural limits from the mean moving range; mean4 = mean of four weeks; chg = moved more than 3 points."""
    out = np.zeros(W, bool)
    for t in range(M + 4, W):
        if rule == "chg": out[t] = abs(x[t] - x[t - 1]) > 3; continue
        h = x[t - M:t] if rule == "mr" else x[t - M - 4:t - 4]; s = np.abs(np.diff(h)).mean() / 1.128; m = h.mean()
        out[t] = abs(x[t] - m) > 3 * s if rule == "mr" else abs(x[t - 3:t + 1].mean() - m) > 3 * s / 2
    return out


K = W - M - 4; R = {r: np.array([alarms(x, r) for x in X])[:, M + 4:] for r in ("mr", "mean4", "chg")}; S.put("weeks", K)
for r in R: S.put(r, 100 * R[r].mean(), ".0f"); S.put(r + "_yr", 52 * R[r].mean(), ".0f")
g_ = np.random.default_rng(5); S.put("mix", 100 * np.mean([alarms(g_.permutation(x), "mr")[M + 4:].mean() for x in X for _ in range(200)]), ".0f")        # the same real weeks in a random order: only the short history can cause extra alarms
S.put("theory", .27, ".2f"); S.put("xth", R["mr"].mean() / .0027, ".0f")
rng = np.random.default_rng(1); ks = (1, 2, 4, 8, 15); any_ = {}
for r in R:
    any_[r] = []
    for k in ks: any_[r].append(100 * np.mean([R[r][rng.choice(15, k, False)].any(0).mean() for _ in range(400)]))
for k, v in zip(ks, any_["mr"]): S.put(f"any{k}", v, ".0f"); S.put(f"ind{k}", 100 * (1 - (1 - .0027) ** k), ".1f")
for k, v in zip(ks, any_["chg"]): S.put(f"chg{k}", v, ".0f")
ac = [np.corrcoef(x[:-1], x[1:])[0, 1] for x in X]; S.put("ac", np.mean(ac), ".2f")
# Weeks when the total hardly moves and the parts do
d, dT = np.diff(X, axis=1), np.diff(T); q = np.abs(dT) < 1; S.put("flat", int(q.sum())); big = (np.abs(d) > 5).sum(0); S.put("flat_big", int((big[q] > 0).sum())); S.put("flat_n", big[q].mean(), ".1f"); both = ((d > 3).any(0) & (d < -3).any(0)); S.put("both", int(both[q].sum()))
t = int(np.argmax(np.where(q, d.max(0) - d.min(0), 0))); S.put("exT", dT[t], "+.1f"); S.put("exU", d[:, t].max(), "+.0f"); S.put("exD", d[:, t].min(), "+.0f"); S.put("exW", str(np.datetime64("2024-01-01") + np.timedelta64(7 * (t + 1), "D")))
j = int(np.argmax(T)); S.put("worst", str(np.datetime64("2024-01-01") + np.timedelta64(7 * j, "D")))
S.data(["week_start", "all"] + list(names), [[str(np.datetime64("2024-01-01") + np.timedelta64(7 * w, "D")), T[w]] + list(X[:, w]) for w in range(W)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); ax[0].plot(ks, any_["chg"], "o-", color=ORANGE); ax[0].plot(ks, any_["mr"], "o-", color=BLUE); ax[0].plot(ks, [100 * (1 - (1 - .0027) ** k) for k in ks], "o-", color=GRAY)
ax[0].legend(["Moved 3 points in a week", "Outside 3-sigma limits", "3-sigma in theory"], fontsize=7.5, loc="upper left"); ax[0].set(xlabel="Metrics on the page", ylabel="Weeks with an alarm (%)", ylim=(0, 140), yticks=(0, 25, 50, 75, 100), title="More metrics, more alarm weeks")
o = np.argsort(d[:, t]); ax[1].barh(range(15), d[o, t], color=[ORANGE if v > 0 else BLUE for v in d[o, t]], height=.7); ax[1].axvline(dT[t], color=INK, lw=1.2); ax[1].set_yticks([]); ax[1].grid(axis="y", visible=False); ax[1].text(dT[t] - .6, 13, f"total {dT[t]:+.1f}", fontsize=8, va="center", ha="right"); ax[1].set(xlabel="Change in one week (points)", ylabel="15 airlines", title="The total hides both directions"); fig.tight_layout(); S.save(fig)
