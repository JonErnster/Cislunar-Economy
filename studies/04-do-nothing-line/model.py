"""Price the do-nothing option against staffing idle hours and buying a machine. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(404)
S = Study(__file__)
H, N = 72, 20000                       # months, simulated demand paths
PHYS, STAFFED = 24.0, 15.0             # units a year if every hour is staffed, and as staffed today
MARGIN, CAPEX, FLOWCOST, OPER = 0.45, 5.4, 0.9, 0.4   # $M: margin a unit, one machine, crew a year for idle hours, crew for the new machine
LEAD_FLOW, LEAD_BUY, NEW, DISC = 3, 14, 8.0, .10
g = np.maximum(-.2, rng.normal(.28, .15, N))
D = 11 * (1 + g)[:, None] ** (np.arange(H) / 12) * np.exp(.10 * rng.normal(size=(N, H)) - .005)
df = (1 + DISC) ** (-np.arange(H) / 12)


def option(flow, buy, margin=MARGIN):
    m = np.arange(H); cap = STAFFED + flow * (PHYS - STAFFED) * (m >= LEAD_FLOW) + buy * NEW * (m >= LEAD_BUY)
    out = np.minimum(D, cap) / 12
    cost = flow * FLOWCOST / 12 * (m >= 1) + buy * OPER / 12 * (m >= LEAD_BUY)
    npv = ((out * margin - cost) * df).sum(1) - buy * CAPEX
    return npv, (np.maximum(0, D - cap) / 12), cap


base, lost, _ = option(0, 0)
yr = lost.reshape(N, 6, 12).sum(2)
for y in range(6):
    S.put(f"lost{y+1}", yr[:, y].mean(), ".1f")
S.put("exp6", yr.sum(1).mean() * MARGIN, ".1f"); S.put("exp6lo", np.quantile(yr.sum(1) * MARGIN, .1), ".1f"); S.put("exp6hi", np.quantile(yr.sum(1) * MARGIN, .9), ".1f")
cross = np.where((D > STAFFED).any(1), (D > STAFFED).argmax(1), H); S.put("cross", np.median(cross), ".0f")
opts = {"flow": (1, 0), "buy": (0, 1), "both": (1, 1)}; val = {}
for k, o in opts.items():
    v = option(*o)[0] - base; val[k] = v
    S.put(k, v.mean(), "+.1f"); S.put(k + "lo", np.quantile(v, .1), "+.1f"); S.put(k + "hi", np.quantile(v, .9), "+.1f"); S.put(k + "neg", 100 * (v < 0).mean(), ".0f")
S.put("addbuy", (val["both"] - val["flow"]).mean(), "+.1f"); S.put("idle", 100 * (1 - STAFFED / PHYS), ".0f")
ms = np.linspace(.05, 3, 119); curve = {k: np.array([(option(*o, m)[0] - option(0, 0, m)[0]).mean() for m in ms]) for k, o in opts.items()}
for k in ("flow", "buy"):
    S.put("be_" + k, ms[(curve[k] > 0).argmax()], ".2f")
S.put("be_add", ms[((curve["both"] - curve["flow"]) > 0).argmax()], ".2f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.7)); t = np.arange(H) / 12
lo, md, hi = np.quantile(D, [.1, .5, .9], axis=0); ax[0].fill_between(t, lo, hi, color="#cde2fb"); ax[0].plot(t, md, color=BLUE)
ax[0].axhline(STAFFED, color=ORANGE); ax[0].axhline(PHYS, color=GRAY, ls="--"); ax[0].text(.05, 4, "Orange: staffed today", fontsize=8, color=INK2); ax[0].text(.05, PHYS + 1.4, "All hours staffed", fontsize=8, color=INK2)
ax[0].set(xlabel="Year", ylabel="Units a year", title="Demand and two ceilings", ylim=(0, 60))
for k, c, l in (("flow", BLUE, "Staff idle hours"), ("buy", ORANGE, "Buy a machine"), ("both", AQUA, "Both")): ax[1].plot(ms, curve[k], color=c, label=l)
ax[1].axhline(0, color=INK2, lw=.8); ax[1].set(xlabel="Margin a unit ($ million)", ylabel="NPV above do nothing ($ million)", title="What the margin decides", xlim=(0, 1.5), ylim=(-12, 40)); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
