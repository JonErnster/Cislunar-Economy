"""Same booth hours, other hours of the day. Real passport control records. Source: US Customs and Border Protection, Airport Wait Times."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
S = Study(__file__); SITE = {"A471": "JFK 4", "A273": "LAX B", "A392": "ORD 5", "A520": "MIA N", "A286": "SFO A", "A557": "DFW D"}; D = []
for k, s in enumerate(SITE):
    for r in json.load(open(os.path.join(RAW, "cbp", f"{s}_2024.json"))):
        if r["BoothsUsed"] and r["TotalPassengerCount"]: D.append((k, int(r["HourRange"][:2]), r["BoothsUsed"], r["TotalPassengerCount"], r["AverageWait"], int(r["FlightDate"][5:7]) * 100 + int(r["FlightDate"][8:10])))
D = np.array(D, float); S.put("n", len(D), ",d"); S.put("pax", D[:, 3].sum() / 1e6, ".0f"); S.put("wait", (D[:, 3] * D[:, 4]).sum() / D[:, 3].sum(), ".0f"); pb = D[:, 3] / D[:, 2]


def iso(x, y, w):
    """Wait as a rising step function of passengers for each booth (isotonic regression on 25 equal groups)."""
    q = np.quantile(x, np.linspace(0, 1, 26)); i = np.clip(np.searchsorted(q, x, "right") - 1, 0, 24); b = [[(w[i == j] * y[i == j]).sum() / w[i == j].sum(), w[i == j].sum(), [np.average(x[i == j], weights=w[i == j])]] for j in range(25)]; o = []
    for v in b:
        o.append(v)
        while len(o) > 1 and o[-2][0] > o[-1][0]: c = o.pop(); p = o.pop(); o.append([(p[0] * p[1] + c[0] * c[1]) / (p[1] + c[1]), p[1] + c[1], p[2] + c[2]])
    X = [z for v in o for z in v[2]]; Y = [v[0] for v in o for _ in v[2]]; return lambda z: np.interp(z, X, Y)


rows_, tot, ins = [], np.zeros(4), np.zeros(2)
for k, s in enumerate(SITE):
    d = D[D[:, 0] == k]; day = d[:, 5].astype(int); odd = day % 2 == 1; x = d[:, 3] / d[:, 2]; f = iso(x[odd], d[odd, 4], d[odd, 3]); g = iso(x[~odd], d[~odd, 4], d[~odd, 3]); h = d[:, 1].astype(int)
    n, b = np.array([d[h == z, 3].mean() if (h == z).any() else 0 for z in range(24)]), np.array([d[h == z, 2].mean() if (h == z).any() else 0 for z in range(24)]); cnt = np.array([(h == z).mean() for z in range(24)]) ; cap = np.array([np.quantile(d[h == z, 2], .95) if (h == z).any() else 0 for z in range(24)]).max()
    cost = lambda z, c, F: cnt[z] * n[z] * F(n[z] / np.maximum(c, .5)); B = (cnt * b).sum(); hz = [z for z in range(24) if n[z]]; u = .02; m = int(round(B / u))
    best, pick = np.zeros(m + 1), []                   # exact search: best[k] is the lowest total wait with k units of booth hours
    for z in hz:
        c = np.unique(np.r_[np.arange(1, cap + .01, .5), b[z]]); ku = np.ceil(cnt[z] * c / u - .5).astype(int); w = cost(z, c, f); t = np.full((len(c), m + 1), np.inf)
        for i_, (k_, w_) in enumerate(zip(ku, w)):
            if k_ <= m: t[i_, k_:] = best[:m + 1 - k_] + w_
        pick.append((c, ku, t.argmin(0))); best = t.min(0)
    q, k_ = np.zeros(24), int(np.argmin(best))
    for z, (c, ku, a_) in list(zip(hz, pick))[::-1]: i_ = a_[k_]; q[z] = c[i_]; k_ -= ku[i_]
    now, new = sum(cost(z, b[z], g) for z in range(24) if n[z]), sum(cost(z, q[z], g) for z in range(24) if n[z]); ins += d[:, 3].sum() / (cnt * n).sum() * np.array([sum(cost(z, b[z], f) for z in range(24) if n[z]), sum(cost(z, q[z], f) for z in range(24) if n[z])]); pr = n / max((cnt * n).sum(), 1) * B; pro = sum(cost(z, pr[z], g) for z in range(24) if n[z]); obs = (d[:, 3] * d[:, 4]).sum() / d[:, 3].sum(); p = (cnt * n).sum(); w = d[:, 3].sum(); tot += w * np.array([now / p, new / p, pro / p, obs])
    rows_.append((SITE[s], obs, now / p, new / p, pro / p, np.corrcoef(d[:, 3], d[:, 2])[0, 1], np.corrcoef(x, d[:, 4])[0, 1], (n[n > 0] / b[n > 0]).min(), (n[n > 0] / b[n > 0]).max()))
    if k == 0: ex = (n, b, q)
ins /= D[:, 3].sum(); S.put("in_now", ins[0], ".1f"); S.put("in_new", ins[1], ".1f"); S.put("in_cut", 100 * (1 - ins[1] / ins[0]), ".0f"); tot /= D[:, 3].sum(); S.put("obs", tot[3], ".0f"); S.put("now", tot[0], ".1f"); S.put("new", tot[1], ".1f"); S.put("pro", tot[2], ".1f"); S.put("sec", 60 * (tot[0] - tot[1]), ".0f"); S.put("cut", 100 * (1 - tot[1] / tot[0]), ".0f"); S.put("cutp", 100 * (1 - tot[2] / tot[0]), ".0f")
c = [100 * (1 - r[3] / r[2]) for r in rows_]; S.put("cmin", round(min(c))); S.put("cmax", max(c), ".0f"); n, b, q = ex; S.put("lo", rows_[0][7], ".0f"); S.put("hi", rows_[0][8], ".0f"); S.put("cor", np.mean([r[6] for r in rows_]), ".2f"); S.put("corb", np.mean([r[5] for r in rows_]), ".2f")
S.put("rowsT", " \\\\ ".join(f"{r[0]} & {r[1]:.0f} & {r[7]:.0f} to {r[8]:.0f} & {r[2]:.1f} & {r[3]:.1f} & {round(z):d}" for r, z in zip(rows_, c))); S.data(["site", "observed_wait_min", "model_now", "model_moved", "model_proportional", "corr_passengers_booths", "corr_load_wait", "min_passengers_per_booth", "max_passengers_per_booth"], rows_)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); ax[0].step(range(24), b, where="mid", color=GRAY); ax[0].step(range(24), q, where="mid", color=BLUE); ax[0].legend(["Used in 2024", "Same hours, moved"], fontsize=7.5); ax[0].set(xlabel="Hour of the day", ylabel="Booths open", ylim=(0, None), title="One terminal: booths by hour"); y = np.arange(6); ax[1].barh(y + .19, [r[2] for r in rows_], height=.34, color=GRAY); ax[1].barh(y - .19, [r[3] for r in rows_], height=.34, color=BLUE); ax[1].set_yticks(y, [r[0] for r in rows_]); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Mean wait on days not used to fit (min)", title="Estimated wait, same booth hours"); fig.tight_layout(); S.save(fig)
