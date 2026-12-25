"""Recover acceleration from the speed that a launch webcast shows on screen. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(707)
S = Study(__file__)
# A smooth made-up ascent: acceleration rises, a throttle dip, engine cutoff, a coast, then a second burn
t = np.arange(0, 420.0, .5); G = 9.81
a = np.where(t < 150, 4 + 24 * (t / 150) ** 1.7, 0) - 5 * np.exp(-((t - 65) / 9) ** 2) * (t < 150)
a = np.where((t >= 150) & (t < 160), -3.0, a); a = np.where(t >= 160, 6 + 9 * (np.maximum(t - 160, 0) / 260) ** 1.5, a)
v = np.cumsum(a) * .5
FPS, ERR = 2, .03


def read(unit, err):
    """Round to the display unit, then misread one digit in a share of the frames."""
    x = np.round(v * 3.6 / unit) * unit; bad = np.flatnonzero(rng.random(len(x)) < err)
    for i in bad:
        s = list(str(int(x[i]))); j = rng.integers(len(s)); s[j] = str((int(s[j]) + rng.integers(1, 10)) % 10); x[i] = int("".join(s))
    return x / 3.6


def clean(x):
    """Drop a reading if it is far from the median of the 9 readings around it, then fill from the median."""
    p = np.pad(x, 4, mode="edge"); w = np.lib.stride_tricks.sliding_window_view(p, 9); m = np.median(w, 1)
    return np.where(np.abs(x - m) > 60, m, x)


def slope(x, win):
    n = int(win * FPS / 2); k = np.arange(-n, n + 1) / FPS; out = np.full(len(x), np.nan)
    for i in range(n, len(x) - n): out[i] = (k * x[i - n:i + n + 1]).sum() / (k ** 2).sum()
    return out


wins = [2, 4, 6, 8, 12, 16, 24, 32, 48]; R = 30


def rms(unit, err, fix, win):
    e = []
    for _ in range(R):
        x = read(unit, err); d = slope(clean(x) if fix else x, win) - a; e.append(np.sqrt(np.nanmean(d ** 2)))
    return np.mean(e)


cv = {k: [rms(*k[:2], k[2], w) for w in wins] for k in ((1, 0, False), (1, ERR, False), (1, ERR, True), (100, ERR, True))}
S.put("err", 100 * ERR, ".0f")
for name, k in (("ideal", (1, 0, False)), ("raw", (1, ERR, False)), ("fix", (1, ERR, True)), ("coarse", (100, ERR, True))):
    i = int(np.argmin(cv[k])); S.put(name + "_w", wins[i]); S.put(name + "_e", cv[k][i], ".2f"); S.put(name + "_16", cv[k][5], ".2f"); S.put(name + "_4", cv[k][1], ".2f")
# Theory: rounding noise of a slope over a window of w seconds
u = 1 / 3.6 / np.sqrt(12); n = 16 * FPS + 1; S.put("theory16", u / np.sqrt((((np.arange(n) - n // 2) / FPS) ** 2).sum()), ".4f")
x = read(1, ERR); S.put("nread", len(x)); c = clean(x); S.put("maxraw", np.abs(x - v).max(), ",.0f"); S.put("maxfix", np.abs(c - v).max(), ".1f")
est = slope(c, 8); peak = np.nanmax(est[t < 150]); S.put("peak", a[t < 150].max(), ".1f"); S.put("peak16", np.nanmax(slope(c, 16)[t < 160]), ".1f"); S.put("peak48", np.nanmax(slope(c, 48)[t < 160]), ".1f")
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6))
ax[0].plot(t, a, color=GRAY, lw=3, label="True"); ax[0].plot(t, slope(c, 8), color=BLUE, lw=1.3, label="8 s window"); ax[0].plot(t, slope(c, 48), color=ORANGE, lw=1.3, label="48 s window"); ax[0].set(xlabel="Seconds", ylabel="Acceleration (m/s$^2$)", title="Slope of the displayed speed"); ax[0].legend(fontsize=7.5)
for k, l, col in (((1, ERR, False), "Raw reader output", GRAY), ((1, ERR, True), "Cleaned, 1 km/h display", BLUE), ((100, ERR, True), "Cleaned, 100 km/h display", ORANGE)): ax[1].loglog(wins, cv[k], color=col, marker="o", ms=4, label=l)
ax[1].set(xlabel="Window (s)", ylabel="RMS error (m/s$^2$)", title="Choice of window"); ax[1].set_xticks([2, 4, 8, 16, 32], ["2", "4", "8", "16", "32"]); ax[1].minorticks_off(); ax[1].legend(fontsize=7.5)
fig.tight_layout(); S.save(fig)
