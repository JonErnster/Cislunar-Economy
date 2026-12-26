"""Would growth have used up the spare capacity? Machine shops, 1972 to 2026. Sources: Federal Reserve G.17 and Census QPC."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import re, zipfile
import openpyxl

S = Study(__file__); t = zipfile.ZipFile(os.path.join(RAW, "g17.zip")).read("G17_data.xml").decode("utf-8")


def series(name):
    s = t[t.index(f'SERIES_NAME="{name}"'):]; s = s[:s.index("</kf:Series>")]; o = re.findall(r'OBS_VALUE="([-\d.]+)" TIME_PERIOD="(\d{4}-\d\d)', s); return [d for _, d in o], np.array([float(v) for v, _ in o])


d, x = series("IP.G3327.S"); dc, u = series("CAPUTL.G3327.S") if 'SERIES_NAME="CAPUTL.G3327.S"' in t else (None, None); S.put("first", d[0]); S.put("last", d[-1]); S.put("months", len(x))
q = {}
for f in sorted(os.listdir(os.path.join(RAW, "qpc"))):
    wb = openpyxl.load_workbook(os.path.join(RAW, "qpc", f), read_only=True)
    for sh in wb:
        for r in sh.iter_rows(values_only=True):
            c = [str(v).strip() for v in r if v is not None]
            if c and c[0] == "3327" and len(c) > 5: k = "full" if "FULL" in sh.title.upper() else "emer"; v = [float(z) for z in c[2:] if re.fullmatch(r"[\d.]+", z)]; q.setdefault(f[:6], {})[k] = v
Q = sorted(q); F = np.array([q[k]["full"][:4] for k in Q]); E = np.array([q[k]["emer"][:2] for k in Q]); S.put("q0", Q[0][:4] + " Q" + Q[0][-1]); S.put("q1", Q[-1][:4] + " Q" + Q[-1][-1]); S.put("nq", len(Q))
S.put("full", F[:, 0].mean(), ".0f"); S.put("fullse", F[:, 1].mean(), ".1f"); S.put("hours", F[:, 2].mean(), ".0f"); S.put("emer", E[:, 0].mean(), ".0f"); S.put("clock", 100 * F[:, 2].mean() / 168, ".0f")
gF, gE = 100 / F[:, 0].mean() - 1, 100 / E[:, 0].mean() - 1; S.put("gF", 100 * gF, ".0f"); S.put("gE", 100 * gE, ".0f"); H = (1, 2, 3, 5, 7, 10); pF, pE, md, dn = [], [], [], []
for h in H:
    g = x[12 * h:] / x[:-12 * h] - 1; pk = np.array([x[i:i + 12 * h + 1].max() / x[i] - 1 for i in range(len(x) - 12 * h)]); pF.append(100 * (pk > gF).mean()); pE.append(100 * (pk > gE).mean()); md.append(100 * np.median(g)); dn.append(100 * (g < 0).mean())
    S.put(f"pF{h}", pF[-1], ".0f"); S.put(f"pE{h}", pE[-1], ".0f"); S.put(f"md{h}", md[-1], "+.0f"); S.put(f"dn{h}", dn[-1], ".0f"); S.put(f"lo{h}", 100 * np.quantile(g, .1), "+.0f"); S.put(f"hi{h}", 100 * np.quantile(g, .9), "+.0f")
i0 = d.index("2000-01"); y = x[i0:]
for h in (3, 5): pk = np.array([y[i:i + 12 * h + 1].max() / y[i] - 1 for i in range(len(y) - 12 * h)]); S.put(f"r{h}", 100 * (pk > gF).mean(), ".0f")
S.put("since", 100 * (x[-12:].mean() / x[d.index("2000-01"):d.index("2000-12") + 1].mean() - 1), "+.0f"); pk = int(np.argmax(x)); S.put("peak", d[pk]); S.put("frompeak", 100 * (x[-1] / x[pk] - 1), "+.0f")
S.data(["horizon_years", "outgrew_full_capacity_pct", "outgrew_emergency_capacity_pct", "median_growth_pct", "output_lower_pct"], zip(H, pF, pE, md, dn))
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); yr = np.array([int(a[:4]) + (int(a[5:]) - .5) / 12 for a in d]); ax[0].plot(yr, x, color=BLUE, lw=1.4); ax[0].set(title="US machine shop output", ylabel="Index, 2022 = 100", ylim=(0, None))
ax[1].plot(H, pF, "o-", color=ORANGE); ax[1].plot(H, pE, "o-", color=BLUE); ax[1].legend([f"Past full capacity (+{100*gF:.0f}%)", f"Past emergency capacity (+{100*gE:.0f}%)"], fontsize=7.5, loc="upper left"); ax[1].set(xlabel="Years after a start month", ylabel="Start months (%)", ylim=(0, 100), title="How often growth used up the slack"); fig.tight_layout(); S.save(fig)
