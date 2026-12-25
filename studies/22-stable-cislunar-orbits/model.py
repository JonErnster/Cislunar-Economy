"""Which Earth-Moon orbits stay put? Periodic orbits and their stability in the circular restricted three-body problem. Public constants only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

S = Study(__file__); MU = 0.0121505856; LU, TU = 389703.0, 382981.0 / 86400     # km and days, public Earth-Moon values


def rhs(y):
    x, Y, z, u, v, w = y[:6]; r1 = np.sqrt((x + MU) ** 2 + Y * Y + z * z); r2 = np.sqrt((x - 1 + MU) ** 2 + Y * Y + z * z); a, b = (1 - MU) / r1 ** 3, MU / r2 ** 3; c, d = 3 * (1 - MU) / r1 ** 5, 3 * MU / r2 ** 5; X1, X2 = x + MU, x - 1 + MU
    P = y[6:].reshape(6, 6); U = np.array([[1 - a - b + c * X1 ** 2 + d * X2 ** 2, (c * X1 + d * X2) * Y, (c * X1 + d * X2) * z], [(c * X1 + d * X2) * Y, 1 - a - b + (c + d) * Y * Y, (c + d) * Y * z], [(c * X1 + d * X2) * z, (c + d) * Y * z, -a - b + (c + d) * z * z]])
    A = np.zeros((6, 6)); A[:3, 3:] = np.eye(3); A[3:, :3] = U; A[3, 4], A[4, 3] = 2, -2
    return np.r_[u, v, w, 2 * v + x - a * X1 - b * X2, -2 * u + Y - (a + b) * Y, -(a + b) * z, (A @ P).ravel()]


# Dormand-Prince 5(4) with step control
A = [[], [1/5], [3/40, 9/40], [44/45, -56/15, 32/9], [19372/6561, -25360/2187, 64448/6561, -212/729], [9017/3168, -355/33, 46732/5247, 49/176, -5103/18656], [35/384, 0, 500/1113, 125/192, -2187/6784, 11/84]]
E = np.array([71/57600, 0, -71/16695, 71/1920, -17253/339200, 22/525, -1/40])


def step(y, h):
    k = [rhs(y)]
    for r in A[1:]: k.append(rhs(y + h * sum(c * q for c, q in zip(r, k))))
    return y + h * sum(c * q for c, q in zip(A[6], k)), h * (E @ np.array(k))


def fly(s, T=None, tol=1e-11, keep=False):
    """Fly for time T, or to the next crossing of the x-z plane."""
    y = np.r_[s, np.eye(6).ravel()]; t, h, tr = 0.0, 1e-3, [s[:3]]
    while T is None or t < T - 1e-14:
        if T is not None: h = min(h, T - t)
        n, e = step(y, h); r = np.sqrt(np.mean((e[:6] / (tol + tol * np.abs(n[:6]))) ** 2))
        if r <= 1:
            if T is None and t > 1e-2 and y[1] * n[1] < 0:
                for _ in range(12): h -= n[1] / n[4]; n, _ = step(y, h)
                return t + h, n
            t += h; y = n; tr.append(y[:3])
        h *= min(4, max(.2, .9 * (r + 1e-30) ** -.2))
        if t > 40: raise RuntimeError("no crossing")
    return (y, np.array(tr)) if keep else y


def planar(x, v):
    """Correct vy so that the orbit crosses the x axis at a right angle."""
    for _ in range(40):
        T, y = fly(np.array([x, 0, 0, 0, v, 0])); P = y[6:].reshape(6, 6); a = rhs(y)[3]
        if abs(y[3]) < 1e-10: break
        v -= np.clip(y[3] / (P[3, 4] - a / y[4] * P[1, 4]), -.05, .05)
    return v, 2 * T


def halo(x, z, v):
    """Fix z and correct x and vy."""
    for _ in range(40):
        T, y = fly(np.array([x, 0, z, 0, v, 0])); P = y[6:].reshape(6, 6); d = rhs(y)
        if max(abs(y[3]), abs(y[5])) < 1e-10: break
        J = np.array([[P[3, 0], P[3, 4]], [P[5, 0], P[5, 4]]]) - np.outer([d[3], d[5]], [P[1, 0], P[1, 4]]) / y[4]; dx = np.linalg.solve(J, -y[[3, 5]]); dx *= min(1, .02 / np.abs(dx).max()); x += dx[0]; v += dx[1]
    return x, v, 2 * T


def index(s, T):
    """Stability index: the largest of |l + 1/l| / 2 over the eigenvalues of one full turn. One or less is stable."""
    y, tr = fly(s, T, keep=True); l = np.linalg.eigvals(y[6:].reshape(6, 6)); L = np.abs(l).max(); return max(abs(q + 1 / q) / 2 for q in l), L, np.linalg.norm(y[:6] - s), tr


def lpoint(g):
    f = lambda x: x - (1 - MU) * (x + MU) / abs(x + MU) ** 3 - MU * (x - 1 + MU) / abs(x - 1 + MU) ** 3
    for _ in range(50): g -= f(g) / ((f(g + 1e-7) - f(g - 1e-7)) / 2e-7)
    return g


L1, L2 = lpoint(.84), lpoint(1.15); S.put("L1", L1, ".4f"); S.put("L2", L2, ".4f"); fam = {}; worst = 0; pic = {}
for name, L, amps in (("L1 Lyapunov", L1, np.linspace(.005, .06, 9)), ("L2 Lyapunov", L2, np.linspace(.005, .06, 9))):
    c2 = MU / abs(L - 1 + MU) ** 3 + (1 - MU) / abs(L + MU) ** 3; wp = np.sqrt((2 - c2 + np.sqrt(9 * c2 ** 2 - 8 * c2)) / 2); kap = (wp ** 2 + 1 + 2 * c2) / (2 * wp); v, rows, pre = None, [], []
    for a in amps:
        g = kap * wp * a if len(pre) < 2 else 2 * pre[-1] - pre[-2]; v, T = planar(L - a, g); pre.append(v); nu, l, e, tr = index(np.array([L - a, 0, 0, 0, v, 0]), T); rows.append((a, T * TU, nu, l)); worst = max(worst, e); pic[name] = tr
    fam[name] = np.array(rows)
rows, v = [], None
for r in np.linspace(.05, .28, 11):          # distant retrograde orbits: start on the Earth side of the Moon
    x = 1 - MU - r; g = np.sqrt(MU / r) + r if v is None else v + (r - pr) * dv; pv = v; v, T = planar(x, g); dv = (v - pv) / (r - pr) if pv else 0; pr = r
    nu, l, e, tr = index(np.array([x, 0, 0, 0, v, 0]), T); rows.append((r, T * TU, nu, l)); worst = max(worst, e); pic["Distant retrograde"] = tr
fam["Distant retrograde"] = np.array(rows)
rows = []; x, z, v = 1.0220, -.1821, -.1033
for z in np.r_[-.1821, np.linspace(-.185, -.200, 4)]:
    x, v, T = halo(x, z, v); nu, l, e, tr = index(np.array([x, 0, z, 0, v, 0]), T); rows.append((np.linalg.norm(tr - [1 - MU, 0, 0], axis=1).min(), T * TU, nu, l)); worst = max(worst, e)
    if len(rows) == 1: pic["Near-rectilinear halo"] = tr
fam["Near-rectilinear halo"] = np.array(rows)
S.put("closure", worst * LU, ".2g"); dbl = lambda r: r[1] * np.log(2) / np.log(r[3])
for k, n in (("L1 Lyapunov", "l1"), ("L2 Lyapunov", "l2"), ("Distant retrograde", "dro"), ("Near-rectilinear halo", "nrho")):
    f = fam[k]; S.put(n + "_nmin", f[:, 2].min(), ",.2f" if n in ("dro", "nrho") else ",.0f"); S.put(n + "_nmax", f[:, 2].max(), ",.2f" if n in ("dro", "nrho") else ",.0f"); S.put(n + "_tmin", f[:, 1].min(), ".1f"); S.put(n + "_tmax", f[:, 1].max(), ".1f")
    if n != "dro": d = [dbl(r) for r in f if r[3] > 1.02]; S.put(n + "_dbl", min(d), ".1f"); S.put(n + "_dblmax", max(d), ".1f")
f = fam["Distant retrograde"]; S.put("dro_rmin", f[0, 0] * LU, ",.0f"); S.put("dro_rmax", f[-1, 0] * LU, ",.0f"); f = fam["Near-rectilinear halo"][0]; S.put("nrho_T", f[1], ".2f"); S.put("nrho_rp", f[0] * LU, ",.0f"); S.put("nrho_nu", f[2], ".2f"); S.put("res", 29.530589 / f[1], ".2f")
# A 10 km error after 30 days (near-rectilinear halo) or 10 days (L1), if it grows at the rate of the unstable direction
r = fam["Near-rectilinear halo"][0]; S.put("grow_nrho", 10 * r[3] ** (30 / r[1]), ",.0f"); r = fam["L1 Lyapunov"][0]; S.put("grow_l1", 10 * r[3] ** (10 / r[1]), ",.0f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 3)); col = {"L1 Lyapunov": AQUA, "L2 Lyapunov": ORANGE, "Distant retrograde": BLUE, "Near-rectilinear halo": "#4a3aa7"}
for k, tr in pic.items(): ax[0].plot(tr[:, 0] * LU / 1000, tr[:, 1] * LU / 1000, color=col[k], lw=1.5, label=k)
ax[0].plot((1 - MU) * LU / 1000, 0, "o", color=GRAY, ms=5); ax[0].set(xlabel="x (thousand km from the barycenter)", ylabel="y (thousand km)", title="Rotating frame, from above", aspect="equal")
for k, f in fam.items(): ax[1].semilogy(f[:, 1], np.maximum(f[:, 2], 1), "o-", ms=4, lw=1.2, color=col[k], label=k)
ax[1].axhline(1, color=GRAY, lw=1, ls=":"); ax[1].set(xlabel="Period (days)", ylabel="Stability index", title="1 is stable"); fig.legend(*ax[1].get_legend_handles_labels(), fontsize=7.5, ncol=4, loc="lower center", bbox_to_anchor=(.5, -.06)); fig.tight_layout(); S.save(fig)
