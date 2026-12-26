"""How much lateness was there before the start? 7 million US flights in 2024. Source: Bureau of Transportation Statistics."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
from flights import flights

S = Study(__file__); F = flights(); ok = (F["Cancelled"] == 0) & (F["Diverted"] == 0) & ~np.isnan(F["ArrDelay"]); S.put("all", len(ok), ",d"); S.put("n", int(ok.sum()), ",d")
a = F["ArrDelay"]; late = ok & (a >= 15); la = np.nan_to_num(F["LateAircraftDelay"]); S.put("late", 100 * late.sum() / ok.sum(), ".1f"); S.put("nlate", int(late.sum()), ",d")
S.put("touch", 100 * (la[late] > 0).mean(), ".0f"); gone = late & (a - la < 15); S.put("gone", 100 * gone.sum() / late.sum(), ".0f"); S.put("left", 100 * (late.sum() - gone.sum()) / ok.sum(), ".1f")
for k, c in (("la", "LateAircraftDelay"), ("ca", "CarrierDelay"), ("na", "NASDelay"), ("we", "WeatherDelay"), ("se", "SecurityDelay")): S.put("m_" + k, 100 * np.nansum(F[c]) / sum(np.nansum(F[z]) for z in ("LateAircraftDelay", "CarrierDelay", "NASDelay", "WeatherDelay", "SecurityDelay")), ".0f")
# Chains: the flight before with the same aircraft on the same day
hm = lambda x: (x // 100) * 60 + x % 100; o = np.lexsort((F["CRSDepTime"], F["day"], F["Tail_Number"])); o = o[ok[o] & (F["Tail_Number"][o] != "")]
T, D, O, De, dep, arr, ad = F["Tail_Number"][o], F["day"][o], F["Origin"][o], F["Dest"][o], hm(F["CRSDepTime"][o]), hm(F["CRSArrTime"][o]), a[o]
j = np.arange(1, len(o)); con = (T[1:] == T[:-1]) & (D[1:] == D[:-1]) & (O[1:] == De[:-1]) & (dep[1:] >= arr[:-1]); gap = dep[1:] - arr[:-1]; inb, out = ad[:-1], ad[1:]; S.put("pairs", int(con.sum()), ",d")
same = (T[1:] == T[:-1]) & (D[1:] == D[:-1]); leg = np.ones(len(o), int)
for i in range(1, 12): leg[1:] = np.where(same, np.minimum(leg[:-1] + 1, 12), 1)
L = [100 * (ad[leg == k] >= 15).mean() for k in range(1, 7)]
for k, v in enumerate(L, 1): S.put(f"leg{k}", v, ".0f")
G = [(30, 45), (45, 60), (60, 75), (75, 90), (90, 120), (120, 180)]; lt = con & (inb >= 30) & (inb < 60); ot = con & (inb <= 0); Yl, Yo = [], []
for g0, g1 in G: q = (gap >= g0) & (gap < g1); Yl.append(100 * (out[lt & q] >= 15).mean()); Yo.append(100 * (out[ot & q] >= 15).mean()); S.put(f"l{g0}", Yl[-1], ".0f"); S.put(f"o{g0}", Yo[-1], ".0f")
S.put("nlt", int(lt.sum()), ",d"); S.data(["turnaround_min_from", "to", "next_late_if_inbound_late_30_60", "next_late_if_inbound_on_time"], [[*g, a_, b_] for g, a_, b_ in zip(G, Yl, Yo)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); v = [100 - float(S.v["touch"]), float(S.v["touch"]) - float(S.v["gone"]), float(S.v["gone"])]; b = ax[0].barh(["Late aircraft alone\nmade it late", "Late aircraft was\npart of it", "Not from a\nlate aircraft"], v[::-1], color=[ORANGE, "#f4b094", GRAY], height=.6); ax[0].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[0].grid(axis="y", visible=False); ax[0].set(xlabel="Late flights (%)", title="A third were late before they started", xlim=(0, 60))
x = np.arange(len(G)); ax[1].plot(x, Yl, "o-", color=ORANGE); ax[1].plot(x, Yo, "o-", color=BLUE); ax[1].set_xticks(x, [f"{p}-{q}" for p, q in G], fontsize=7.5); ax[1].legend(["Aircraft 30 to 60 min late", "Aircraft on time"], fontsize=7.5); ax[1].set(xlabel="Planned time between flights (min)", ylabel="Next flight late (%)", ylim=(0, 100), title="Slack stops the chain"); fig.tight_layout(); S.save(fig)
