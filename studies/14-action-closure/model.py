"""Did the action work, and did it last? Bus lane cameras and bus speed. Sources: data.ny.gov cudb-vcni and ki2b-sg5y (MTA)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); m = collections.defaultdict(lambda: [0, 0]); boro = {}
for r in csv.DictReader(open(os.path.join(RAW, "mta_speeds.csv"), encoding="utf-8")):
    if r["day_type"] == "1" and r["trip_type"] != "EXP": k = (r["route_id"], r["month"][:7]); m[k][0] += float(r["total_mileage"]); m[k][1] += float(r["total_operating_time"]); boro[r["route_id"]] = r["borough"]
ms = sorted({k[1] for k in m}); ix = {a: i for i, a in enumerate(ms)}; V = {}
for (r, a), (d, h) in m.items(): V.setdefault(r, np.full(len(ms), np.nan))[ix[a]] = d / h if h > 0 else np.nan
cam = {}
for r in csv.DictReader(open(os.path.join(RAW, "mta_cameras.csv"), encoding="utf-8")):
    k = r["route"]; k = k if k in V else k + "+" if k + "+" in V else k.rstrip("+") if k.rstrip("+") in V else None
    if k: cam[k] = min(cam.get(k, "9999"), r["implementation_date"][:7])
S.put("routes", len(V)); S.put("cams", len(cam)); S.put("last", ms[-1]); ctl = [r for r in V if r not in cam]; S.put("ctl", len(ctl)); K = np.arange(-12, 19); E = []; info = []
for r, a in cam.items():
    i = ix.get(a)
    if a < "2022-06" or i is None or i + 12 >= len(ms) or i < 24: continue
    c = [x for x in ctl if boro[x] == boro[r]]; g = lambda x, j: 100 * (x[j] / x[j - 12 * (1 + max(0, (j - i)) // 12)] - 1) if j < len(x) else np.nan      # change against the same month in the last year before the cameras
    e = [g(V[r], i + k) - np.nanmedian([g(V[x], i + k) for x in c]) for k in K]; E.append(e); info.append((r, a, boro[r]))
E = np.array(E); S.put("n", len(E)); z = list(K); w = lambda a, b: np.nanmean(E[:, z.index(a):z.index(b) + 1], 1); pre, e1, e2, e3 = w(-6, -1), w(1, 3), w(4, 9), w(10, 12)
for k, x in (("pre", pre), ("e1", e1), ("e2", e2), ("e3", e3)): lo, hi = boot(x, np.nanmean); S.put(k, np.nanmean(x), "+.1f"); S.put(k + "_lo", lo, "+.1f"); S.put(k + "_hi", hi, "+.1f")
S.put("up3", 100 * (e1 > 0).mean(), ".0f"); S.put("up12", 100 * (e3 > 0).mean(), ".0f"); won = e1 > 2; S.put("won", int(won.sum())); S.put("kept", int((won & (e3 > 2)).sum())); lost = won & (e3 <= 0); S.put("gone", int(lost.sum()))
# The view a board has: the route against itself, one month later, and the noise of routes with no camera
raw1 = np.array([100 * (V[r][ix[a] + 1] / V[r][ix[a] - 1] - 1) for r, a, _ in info]); S.put("raw", np.nanmean(raw1), "+.1f"); nb = np.array([np.nanstd([100 * (V[x][j] / V[x][j - 2] - 1) for j in range(ix["2022-06"], len(ms))]) for x in ctl]); S.put("noise", np.nanmedian(nb), ".1f")
S.data(["month_after_start", "mean_gap_points", "routes"], [[k, np.nanmean(E[:, i]), int((~np.isnan(E[:, i])).sum())] for i, k in enumerate(K)])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); mu = np.nanmean(E, 0); bt = np.array([boot(E[~np.isnan(E[:, i]), i], np.mean, 500) for i in range(len(K))]); ax[0].fill_between(K, bt[:, 0], bt[:, 1], color=BLUE, alpha=.15, lw=0); ax[0].plot(K, mu, color=BLUE); ax[0].axvline(0, color=GRAY, lw=1); ax[0].axhline(0, color=GRAY, lw=.8); ax[0].set(xlabel="Months after cameras start", ylabel="Speed against other routes (points)", title=f"{len(E)} routes with cameras")
ax[1].scatter(e1, e3, s=22, color=BLUE, alpha=.8, linewidths=0); l = max(abs(np.r_[e1, e3])) * 1.1; ax[1].plot([-l, l], [-l, l], color=GRAY, lw=1); ax[1].axhline(0, color=GRAY, lw=.8); ax[1].axvline(0, color=GRAY, lw=.8); ax[1].set(xlabel="Gain in months 1 to 3 (points)", ylabel="Gain in months 10 to 12 (points)", title="An early gain is a weak promise"); fig.tight_layout(); S.save(fig)
