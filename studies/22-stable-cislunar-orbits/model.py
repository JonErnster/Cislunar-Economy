"""Which Earth-Moon orbits stay put? Sources: NASA/JPL Three-Body Periodic Orbits catalog and JPL Horizons (Artemis I and CAPSTONE)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
S = Study(__file__); J = os.path.join(RAW, "jpl"); F = {"L1 Lyapunov": "lyapunov_libr1", "L2 Lyapunov": "lyapunov_libr2", "L1 halo": "halo_libr1_branchS", "L2 halo": "halo_libr2_branchS", "L1 vertical": "vertical_libr1", "L2 vertical": "vertical_libr2", "Butterfly": "butterfly_branchS", "L4 short period": "short_libr4", "Distant retrograde": "dro"}
C = {}; tot = 0
for k, f in F.items():
    d = json.load(open(os.path.join(J, f + ".json"))); s = d["system"]; mu, LU, TU = float(s["mass_ratio"]), float(s["lunit"]), float(s["tunit"]) / 86400; C[k] = np.array([[float(x) for x in r] for r in d["data"]]); tot += len(C[k])
S.put("tot", tot, ",d"); S.put("fam", len(F)); T = lambda A: A[:, 7] * TU; nu = lambda A: np.maximum(A[:, 8], 1)


def dbl(A):
    """Days for an error along the unstable direction to double."""
    n = nu(A); l = n + np.sqrt(n * n - 1); return np.where(n > 1.0005, T(A) * np.log(2) / np.log(np.maximum(l, 1 + 1e-9)), np.inf)


R = [(k, len(A), T(A).min(), T(A).max(), nu(A).min(), np.median(nu(A)), nu(A).max(), 100 * (nu(A) < 1.01).mean(), dbl(A).min()) for k, A in C.items()]; key = dict(zip(F, ("l1", "l2", "h1", "h2", "v1", "v2", "bf", "l4", "dro")))
for r in R: k = key[r[0]]; S.put(k + "_st", r[7], ".0f"); S.put(k + "_med", r[5], ",.0f" if r[5] > 10 else ",.1f"); S.put(k + "_min", r[4], ",.0f" if r[4] > 10 else ",.2f"); S.put(k + "_max", r[6], ",.0f" if r[6] > 10 else ",.4f"); S.put(k + "_tmin", r[2], ".1f"); S.put(k + "_tmax", r[3], ".1f"); S.put(k + "_dbl", r[8], ".1f") if np.isfinite(r[8]) else None
S.put("rowsT", " \\\\ ".join(f"{r[0]} & {r[1]:,d} & {r[2]:.1f} to {r[3]:.1f} & {r[5]:,.1f} & {r[6]:,.1f} & {r[7]:.0f}" for r in R))
# The 9:2 orbit in the catalog: the L2 halo whose period is 2/9 of a lunar month, on the branch that passes close to the Moon
H = C["L2 halo"]; m = 29.530589; rp = np.linalg.norm(H[:, :3] - [1 - mu, 0, 0], axis=1) * LU; near = np.minimum(rp, 1e9); i = np.argmin(abs(T(H) - m * 2 / 9)); S.put("n_T", T(H)[i], ".2f"); S.put("n_nu", nu(H)[i], ".2f"); S.put("n_dbl", dbl(H)[i], ".0f"); S.put("n_r", rp[i], ",.0f"); print([(round(T(H)[q], 3), round(rp[q]), round(nu(H)[q], 2)) for q in np.where(abs(T(H) - m * 2 / 9) < .02)[0][:6]])


def eph(f):
    s = open(os.path.join(J, f), encoding="utf-8").read(); s = s[s.index("$$SOE") + 5:s.index("$$EOE")].strip().splitlines(); return np.array([[float(x[0])] + [float(z) for z in x[2:8]] for x in (l.split(",") for l in s)])


def rot(c, m):
    """Spacecraft seen from the Moon in the frame that turns with the Earth-Moon line, in km."""
    r = m[:, 1:4]; h = np.cross(r, m[:, 4:7]); X = r / np.linalg.norm(r, axis=1)[:, None]; Z = h / np.linalg.norm(h, axis=1)[:, None]; Y = np.cross(Z, X); d = c[:, 1:4] - r; return np.column_stack([(d * X).sum(1), (d * Y).sum(1), (d * Z).sum(1)])


c, mo = eph("capstone.txt"), eph("moon_capstone.txt"); P = rot(c, mo); r = np.linalg.norm(P, axis=1); t = c[:, 0] - c[0, 0]; k = np.where((r[1:-1] < r[:-2]) & (r[1:-1] < r[2:]) & (r[1:-1] < 15000))[0] + 1; tp = []
for q in k: a, b, d = r[q - 1:q + 2]; tp.append(t[q] + .5 * (a - d) / (a - 2 * b + d) * (t[1] - t[0]))
g = np.diff(tp); S.put("c_n", len(k)); S.put("c_T", g.mean(), ".2f"); S.put("c_sd", g.std(), ".2f"); S.put("c_rmin", r[k].min(), ",.0f"); S.put("c_rmax", r[(t > tp[0]) & (t < tp[-1])].max(), ",.0f"); S.put("c_days", t[-1] - t[0], ".0f"); S.put("c_gap", 100 * (g.mean() / T(H)[i] - 1), "+.1f"); ins = t >= tp[0]
a, ma = eph("artemis1.txt"), eph("moon_artemis1.txt"); Pa = rot(a, ma); ra = np.linalg.norm(Pa, axis=1); ta = a[:, 0]; w = (ta >= 2459909.45) & (ta <= 2459915.35)         # from the insertion burn of November 25 to the departure burn of December 1
S.put("a_min", ra[w].min(), ",.0f"); S.put("a_max", ra[w].max(), ",.0f"); S.put("a_days", ta[w][-1] - ta[w][0], ".1f"); S.put("a_far", np.linalg.norm(a[:, 1:4], axis=1).max(), ",.0f"); ang = np.unwrap(np.arctan2(Pa[w, 1], Pa[w, 0])); S.put("a_ang", abs(ang[-1] - ang[0]) * 180 / np.pi, ".0f"); S.put("a_dir", "retrograde" if ang[-1] < ang[0] else "prograde")
D = C["Distant retrograde"]; rd = abs(D[:, 0] - (1 - mu)) * LU; j = np.argmin(abs(rd - ra[w].mean())); S.put("d_r", rd[j], ",.0f"); S.put("d_T", T(D)[j], ".1f"); S.put("d_nu", nu(D)[j], ".4f"); S.data(["family", "orbits", "period_min_days", "period_max_days", "index_min", "index_median", "index_max", "stable_percent", "fastest_doubling_days"], R)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 3.1)); col = {"L1 Lyapunov": AQUA, "Butterfly": ORANGE, "L2 halo": "#4a3aa7", "Distant retrograde": BLUE}
ax[0].plot(P[ins, 1] / 1e3, P[ins, 2] / 1e3, color="#4a3aa7", lw=.7, label="CAPSTONE"); ax[0].plot(Pa[w, 1] / 1e3, Pa[w, 2] / 1e3, color=BLUE, lw=2, label="Artemis I"); ax[0].plot(0, 0, "o", color=GRAY, ms=5); ax[0].set(xlabel="Across the Earth-Moon line (thousand km)", ylabel="North (thousand km)", title="Flown paths around the Moon", aspect="equal"); ax[0].legend(fontsize=7.5, loc="lower right")
for k, q in col.items(): ax[1].semilogy(T(C[k])[::6], nu(C[k])[::6], ".", ms=3, color=q, label=k)
ax[1].axhline(1, color=GRAY, lw=1, ls=":"); ax[1].set(xlabel="Period (days)", ylabel="Stability index", title="Catalog orbits: 1 is stable"); ax[1].set_ylim(.7, 3e4); ax[1].legend(fontsize=7, markerscale=3, ncol=2, loc="upper left"); fig.tight_layout(); S.save(fig)
