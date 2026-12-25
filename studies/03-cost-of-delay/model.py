"""Rank waiting jobs by age, by carrying cost, or by constraint first. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(303)
S = Study(__file__)
RATE, T, ARR, SLOTS, WEEKS, BURN = .20, 150_000., 40, 12, 104, 26   # rate a year, value of a constraint day, jobs a week


def world(seed):
    g = np.random.default_rng(seed); n = ARR * (WEEKS + BURN)
    feeds = g.random(n) < .35
    return dict(week=np.repeat(np.arange(WEEKS + BURN), ARR), value=np.exp(np.log(6000) + 1.2 * g.normal(size=n)),
                p=np.where(feeds, np.exp(np.log(.00004) + 1.6 * g.normal(size=n)), 0), wait=g.geometric(.22, n), feeds=feeds)


def run(w, policy, slots=SLOTS):
    left = w["wait"].astype(float).copy(); carry = w["value"] * RATE / 365; stop = T * w["p"]
    done = np.zeros(len(left), bool); cost = np.zeros(2); wip = []
    for t in range(WEEKS + BURN):
        on = (w["week"] <= t) & ~done; i = np.flatnonzero(on)
        key = {"age": -w["week"][i].astype(float), "carry": carry[i], "tier": w["feeds"][i] * 1e6 + carry[i],
               "full": carry[i] + stop[i], "random": rng.random(len(i))}[policy]
        pick = i[np.argsort(-key, kind="stable")[:slots]]
        rest = np.setdiff1d(i, pick); left[rest] -= 1
        done[pick] = True; done[rest[left[rest] <= 0]] = True
        if t >= BURN:
            cost += [carry[rest].sum() * 7, stop[rest].sum() * 7]; wip.append((len(i), w["value"][i].sum()))
    return cost / WEEKS, np.mean(wip, axis=0)


res = {}
for pol in ("random", "age", "carry", "tier", "full"):
    c = np.array([run(world(s), pol)[0] for s in range(12)]); res[pol] = c.mean(0)
    S.put(pol + "_carry", c.mean(0)[0] / 1000, ".1f"); S.put(pol + "_stop", c.mean(0)[1] / 1000, ".1f"); S.put(pol + "_tot", c.mean(0).sum() / 1000, ".1f")
    res[pol + "_all"] = c.sum(1)
d = 1 - res["full_all"] / res["age_all"]; S.put("gain", 100 * d.mean(), ".0f"); S.put("gmin", 100 * d.min(), ".0f"); S.put("gmax", 100 * d.max(), ".0f")
d = 1 - res["carry_all"] / res["age_all"]; S.put("gaincarry", 100 * d.mean(), ".0f")
S.put("tierkeep", 100 * (res["age"].sum() - res["tier"].sum()) / (res["age"].sum() - res["full"].sum()), ".0f")
w = world(1); _, (n, v) = run(w, "age"); S.put("wip", n, ".0f"); S.put("wipv", v / 1e6, ".1f"); S.put("wipday", v * RATE / 365, ",.0f")
# Break-even probability: a feeder job outranks a job of value V when p > V r / (365 T)
for V, k in ((6000, "med"), (100_000, "big")):
    S.put("be_" + k, 365 * T / (V * RATE), ",.0f")
x = np.sort(w["value"])[::-1]; S.put("top20", 100 * x[:len(x) // 5].sum() / x.sum(), ".0f")
# Error in the guessed p: multiply by a random factor of 3 up or down
err = []
for s in range(12):
    q = world(s); r = dict(q); r["p"] = q["p"] * np.exp(np.log(3) * rng.normal(size=len(q["p"])))
    # The rank uses the wrong p. The cost uses the true p.
    left = q["wait"].astype(float).copy(); done = np.zeros(len(left), bool); tot = 0
    ca, st, bad = q["value"] * RATE / 365, T * q["p"], T * r["p"]
    for t in range(WEEKS + BURN):
        i = np.flatnonzero((q["week"] <= t) & ~done); pick = i[np.argsort(-(ca[i] + bad[i]), kind="stable")[:SLOTS]]
        rest = np.setdiff1d(i, pick); left[rest] -= 1; done[pick] = True; done[rest[left[rest] <= 0]] = True
        if t >= BURN: tot += (ca[rest] + st[rest]).sum() * 7
    err.append(1 - tot / WEEKS / res["age_all"][s])
S.put("gainerr", 100 * np.mean(err), ".0f")

fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6)); pol = ["age", "random", "carry", "tier", "full"]; lab = ["Oldest first", "Random", "Carrying cost", "Constraint\nfirst", "Full cost\nof delay"]
a = np.array([res[p] for p in pol]) / 1000; y = np.arange(5)[::-1]
ax[0].barh(y, a[:, 0], .55, color=BLUE, label="Carrying"); ax[0].barh(y, a[:, 1], .55, left=a[:, 0], color=ORANGE, label="Constraint", edgecolor="white")
for i in range(5): ax[0].text(a[i].sum(), y[i], f" {a[i].sum():.0f}", va="center", fontsize=8)
ax[0].set_yticks(y, lab); ax[0].set(xlabel="Delay cost ($ thousand a week)", title="Same slots, different order", xlim=(0, a.sum(1).max() * 1.2)); ax[0].legend(fontsize=7.5, loc="lower right")
V = np.logspace(3, 6, 50); ax[1].loglog(V, V * RATE / 365 / T, color=BLUE); ax[1].set(xlabel="Value of the other job ($)", ylabel="Daily stop probability", title="Break-even line")
ax[1].text(2e3, 3e-4, "Feeder job goes first", fontsize=8, color=INK2); ax[1].text(4e4, 2e-5, "Costly job\ngoes first", fontsize=8, color=INK2)
fig.tight_layout(); S.save(fig)
