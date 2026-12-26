"""What do the first ten measured units prove? Real semiconductor process data. Source: UCI SECOM, 10.24432/C54305, and the 4TU shop log."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import zipfile
from shoplog import rows, cases, union

S = Study(__file__); z = zipfile.ZipFile(os.path.join(RAW, "secom.zip")); D = np.array([[float(x) for x in l.split()] for l in z.read("secom.data").decode().splitlines()])
from datetime import datetime
t = np.array([datetime.strptime(l.split('"')[1], "%d/%m/%Y %H:%M:%S").timestamp() for l in z.read("secom_labels.data").decode().splitlines()]); D = D[np.argsort(t, kind="stable")]; N = len(D)
S.put("units", N, ",d"); S.put("sens", D.shape[1])
miss = np.isnan(D).mean(0); uniq = np.array([len(np.unique(c[~np.isnan(c)])) for c in D.T]); ok = (miss < .05) & (uniq >= 100); X = D[:, ok]; S.put("used", X.shape[1])
# Leave out measurements with extreme tails: the limits below assume a shape near the normal one
sk = np.array([abs(np.mean(((c := x[~np.isnan(x)]) - c.mean()) ** 3) / c.std() ** 3) for x in X.T]); X = X[:, sk < 1]; S.put("norm", X.shape[1])
from math import sqrt, log


def nq(p):                                              # normal quantile (Acklam's central fit is not necessary: bisection)
    from math import erf
    a, b = -9., 9.
    for _ in range(80): m = (a + b) / 2; a, b = (m, b) if .5 * (1 + erf(m / sqrt(2))) < p else (a, m)
    return a


chi = lambda p, k: k * (1 - 2 / (9 * k) + nq(p) * sqrt(2 / (9 * k))) ** 3        # Wilson-Hilferty
howe = lambda n, P=.9973, g=.95: nq((1 + P) / 2) * sqrt((n - 1) * (1 + 1 / n) / chi(1 - g, n - 1))
ns = (5, 10, 20, 30, 50, 100); nxt = 100; res = []
for n in ns:
    out3, outk, any3 = [], [], []; k = howe(n)
    for s in range(0, N - n - nxt + 1, n + nxt):
        for c in X.T:
            a, b = c[s:s + n], c[s + n:s + n + nxt]; a, b = a[~np.isnan(a)], b[~np.isnan(b)]
            if len(a) < n * .8 or a.std() == 0 or len(b) < 80: continue
            m, sd = a.mean(), a.std(ddof=1); e = abs(b - m); out3.append((e > 3 * sd).mean()); outk.append((e > k * sd).mean())
    o3, ok_ = 100 * np.array(out3), 100 * np.array(outk); res.append((n, k, o3.mean(), ok_.mean(), 100 * (o3 > 1).mean(), 100 * (ok_ > 1).mean(), len(o3))); r = res[-1]
    S.put(f"o{n}", r[2], ".1f"); S.put(f"k{n}", r[1], ".1f"); S.put(f"t{n}", r[3], ".1f"); S.put(f"b{n}", r[4], ".0f"); S.put(f"c{n}", r[5], ".0f")
S.put("tests10", res[1][6], ",d"); S.put("x10", res[1][2] / .27, ".0f"); S.put("x100", res[-1][2] / .27, ".0f")
# What one trip to inspection costs in the machine shop log
raw, R = rows(); w, ins, al = [], [], 0
for v in cases(R).values():
    u = 0; q = [r for r in v if "Quality" in r["m"]]
    for a, b in zip(v, v[1:]):
        if "Quality" in b["m"] and "Quality" not in a["m"]: w.append(max(0, b["s"] - max(r["e"] for r in v if r["s"] <= a["s"]))); ins.append(b["e"] - b["s"])
    al += bool(q)
S.put("trips", len(w), ",d"); S.put("trip_mean", np.mean(w), ".0f"); S.put("trip_med", np.median(w), ".1f"); S.put("trip_ins", 60 * np.median(ins), ".0f"); lo, hi = boot(np.array(w), np.mean); S.put("trip_lo", lo, ".0f"); S.put("trip_hi", hi, ".0f")
A = np.array(res); S.data(["units_in_sample", "tolerance_factor", "outside_3s_percent", "outside_tolerance_percent", "features_over_1pct_3s", "features_over_1pct_tol", "tests"], res)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); ax[0].plot(ns, A[:, 2], "o-", color=ORANGE); ax[0].plot(ns, A[:, 3], "o-", color=BLUE); ax[0].axhline(.27, color=GRAY, lw=1)
ax[0].legend(["Mean ± 3s", "Limits with 95% confidence", "Theory, 0.27%"], fontsize=8); ax[0].set(xlabel="Units in the first sample", ylabel="Next 100 units outside (%)", title="Small samples promise too much", ylim=(0, None))
h = np.sort(np.array(w)); ax[1].plot(np.maximum(h, 1 / 60), 100 * np.arange(1, len(h) + 1) / len(h), color=BLUE); ax[1].set(xscale="log", xlabel="Wait before inspection (hours, log scale)", ylabel="Trips (%)", title="The wait for one inspection, real shop"); fig.tight_layout(); S.save(fig)
