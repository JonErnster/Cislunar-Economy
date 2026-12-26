"""How long must the smoothing window be? Speed readings from public launch webcasts. Source: github.com/shahar603/Telemetry-Data."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
S = Study(__file__); base = os.path.join(RAW, "webcast"); L = []; J = lambda *p: json.load(open(os.path.join(base, *p)))
for d in sorted(os.listdir(base)):
    m = J(d, "events.json")["meco"]
    for f in ("stage1 raw.json", "stage2 raw.json"):
        if not m or not os.path.exists(os.path.join(base, d, f)): continue
        x = J(d, f); t, v = np.array(x["time"], float), np.array(x["velocity"], float); q = (t >= 0) & (t <= m - 2) & ~np.isnan(v)
        if q.sum() > 25 * (m - 2) and t[q][0] < 1 and np.diff(t[q]).max() < 1.5: L.append((t[q], v[q], m)); break
S.put("dirs", len(os.listdir(base))); S.put("n", len(L)); S.put("frames", sum(len(t) for t, *_ in L), ",d"); W = (.5, 1, 2, 4, 8, 16, 32, 48)
u = [np.diff(np.unique(np.round(v, 3))) for _, v, _ in L]; S.put("step", 3.6 * np.median([x[x > 1e-3].min() for x in u]), ".0f")
ju = sum((np.abs(np.diff(v)) > 5).sum() for _, v, _ in L); S.put("jumps", int(ju))


def slope(t, v, c, w):
    """Least squares slope and level at the times c from the readings in a window of w seconds."""
    out = np.full((len(c), 2), np.nan); lo, hi = np.searchsorted(t, c - w / 2), np.searchsorted(t, c + w / 2)
    for i, (a, b) in enumerate(zip(lo, hi)):
        x, y = t[a:b] - c[i], v[a:b]
        if len(x) < 4 or np.ptp(x) < w * .6: continue
        mx, my = x.mean(), y.mean(); s = ((x - mx) * (y - my)).sum() / ((x - mx) ** 2).sum(); out[i] = s, my - s * mx
    return out


jit, pk = {w: [] for w in W}, {w: [] for w in W}
for t, v, m in L:
    c = np.arange(26, m - 26, .5); ce = np.arange(1, m - 2, .5)
    for w in W:
        a = slope(t, v, c, w)[:, 0]; jit[w].append(np.nanmedian(np.abs(np.diff(a, 2))) / .6745 / 6 ** .5)
        p = slope(t, v, ce, w)[:, 0]; pk[w].append(np.nanquantile(p, .995))
Q = {k: np.array([np.median(x[w]) for w in W]) for k, x in (("jit", jit), ("pk", pk))}; ref = np.array([np.array(pk[w]) for w in W])
for w, a, b in zip(W, Q["jit"], Q["pk"]): k = str(w).replace(".", ""); S.put("j" + k, a, ".2f"); S.put("p" + k, b, ".1f")
i4 = W.index(4); loss = 100 * (1 - np.median(ref / ref[i4], 1)); [S.put(f"l{w}", x, ".0f") for w, x in zip(W, loss) if w >= 4]
S.put("jr", Q["jit"][0] / Q["jit"][i4], ".0f")
S.data(["window_s", "jitter_m_s2", "peak_m_s2", "peak_loss_vs_4s_percent"], zip(W, Q["jit"], Q["pk"], loss))
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); t, v, m = max(L, key=lambda x: len(x[0]) / x[2]); c = np.arange(1, m - 2, .25)
for w, col, lw in ((.5, "#c9c8c2", .8), (4, BLUE, 1.8), (32, ORANGE, 1.8)): ax[0].plot(c, slope(t, v, c, w)[:, 0], color=col, lw=lw, label=f"{w} s window")
ax[0].legend(fontsize=7.5, loc="upper left"); ax[0].set(xlabel="Seconds after liftoff", ylabel="Change of speed (m/s²)", title="One launch, three windows", ylim=(-10, 45)); ax[1].plot(range(len(W)), Q["jit"], "o-", color=BLUE)
ax[1].plot(range(i4, len(W)), Q["pk"][i4] * loss[i4:] / 100, "o-", color=ORANGE); ax[1].legend(["Jitter that remains", "Peak that is lost"], fontsize=7.5); ax[1].set_xticks(range(len(W)), W); ax[1].set(xlabel="Window (s)", ylabel="m/s²", title=f"The trade, median of {len(L)} launches"); fig.tight_layout(); S.save(fig)
