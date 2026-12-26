"""Why work waits: 225 real work orders of one machine shop. Source: 4TU.ResearchData, 10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
from shoplog import rows, cases, union, overlap, total

S = Study(__file__); raw, R = rows(); C = cases(R)
F = union([(r["s"], r["e"]) for r in R]); B = {m: union([(r["s"], r["e"]) for r in R if r["m"] == m]) for m in {r["m"] for r in R}}
S.put("raw", len(raw), ",d"); S.put("rows", len(R), ",d"); S.put("cases", len(C)); S.put("machines", len(B)); S.put("days", F[-1][1] / 24, ".0f")
G, K = [], []            # gaps and cases
for i, v in enumerate(C.values()):
    u = union([(r["s"], r["e"]) for r in v]); lead = u[-1][1] - u[0][0]; K.append((lead, total(u)))
    for a, b in zip(u, u[1:]):
        p = max((r for r in v if r["e"] <= a[1] + 1e-9), key=lambda r: r["e"]); n = min((r for r in v if r["s"] >= b[0] - 1e-9), key=lambda r: r["s"])
        g = b[0] - a[1]; act = overlap(F, a[1], b[0]); busy = overlap(B[n["m"]], a[1], b[0]); same = p["m"] == n["m"]
        G.append((i, g, busy * (not same), (act - busy) * (not same), act * same, g - act, n["m"], same))
K = np.array(K); g = np.array([x[:6] for x in G], float); T = g[:, 1].sum(); n = len(K)
S.put("lead_med", np.median(K[:, 0]) / 24, ".1f"); S.put("lead90", np.quantile(K[:, 0], .9) / 24, ".0f"); S.put("touch", 100 * K[:, 1].sum() / K[:, 0].sum(), ".0f"); S.put("idle", 100 - 100 * K[:, 1].sum() / K[:, 0].sum(), ".0f")
S.put("gaps", len(g), ",d"); per = np.array([[g[g[:, 0] == i, c].sum() for c in range(1, 6)] for i in range(n)])
for c, k in enumerate(("busy", "free", "same", "closed"), 1):
    S.put(k, 100 * per[:, c].sum() / T, ".0f"); lo, hi = boot(per, lambda x: 100 * x[:, c].sum() / x[:, 0].sum()); S.put(k + "_lo", lo, ".0f"); S.put(k + "_hi", hi, ".0f")
o = np.sort(g[:, 1])[::-1]; S.put("top10", 100 * o[:len(o) // 10].sum() / T, ".0f"); S.put("over24", int((o > 24).sum())); S.put("over24_t", 100 * o[o > 24].sum() / T, ".0f"); S.put("gap_med", 60 * np.median(o), ".0f")
W = {}
for x in G:
    if not x[7]: w = W.setdefault(x[6], [0, 0, 0]); w[0] += x[1]; w[1] += x[2]; w[2] += x[3]
top = sorted(W, key=lambda m: -W[m][0])[:8]; short = lambda m: m.replace("Machine 1 - ", "").replace("Machine 7- ", "").replace("Machine ", "M").replace("Quality Check 1", "Quality check").replace(" & Milling", "")
S.put("lap", 100 * W["Machine 1 - Lapping"][0] / T, ".0f"); S.put("qc", 100 * W["Quality Check 1"][0] / T, ".0f"); S.put("four", 100 * sum(W[m][0] for m in top[:4]) / T, ".0f")
use = {m: total(B[m]) / total(F) for m in B}; m1 = max(use, key=use.get); S.put("busiest", 100 * use[m1], ".0f"); S.put("busiest_w", 100 * W[m1][0] / T, ".1f"); S.put("lap_u", 100 * use["Machine 1 - Lapping"], ".0f"); S.put("qc_u", 100 * use["Quality Check 1"], ".0f")
f = K[:, 1].sum() / K[:, 0].sum(); S.put("cut_touch", 30 * f, ".0f"); S.put("cut_free", 30 * per[:, 2].sum() / K[:, 0].sum(), ".0f")
S.data(["next_station", "wait_hours", "wait_while_station_busy", "wait_while_station_free_and_shop_active", "station_use_share_of_active_hours"], [[m] + W[m] + [use[m]] for m in sorted(W, key=lambda m: -W[m][0])])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), gridspec_kw={"width_ratios": [1, 1.15]})
v = [per[:, c].sum() / T * 100 for c in (2, 1, 3, 4)]; b = ax[0].barh(["Next station free", "Next station busy", "Between two runs\non one machine", "Shop closed"][::-1], v[::-1], color=[GRAY, GRAY, BLUE, ORANGE], height=.6)
ax[0].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[0].set(xlabel="Share of all waiting time (%)", title="Mostly, the next station was free", xlim=(0, 65)); ax[0].grid(axis="y", visible=False)
y = [short(m) for m in top][::-1]; bz = np.array([W[m][1] for m in top])[::-1] / T * 100; fr = np.array([W[m][2] for m in top])[::-1] / T * 100
ax[1].barh(y, fr, color=ORANGE, height=.6, label="Free", edgecolor="white"); ax[1].barh(y, bz, left=fr, color=BLUE, height=.6, label="Busy", edgecolor="white"); ax[1].legend(fontsize=8, loc="lower right"); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Share of all waiting time (%)", title="Where the wait is")
fig.tight_layout(); S.save(fig)
