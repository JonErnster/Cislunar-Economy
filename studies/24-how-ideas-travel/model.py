"""Installs do not show reuse. The Homebrew package library, 90 days. Source: formulae.brew.sh."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); L = lambda f: json.load(open(os.path.join(RAW, f), encoding="utf-8")); F = [f for f in L("brew_formulae.json") if not f.get("disabled") and not f.get("deprecated")]; N = {f["name"] for f in F}; I, Q = L("brew_installs.json"), L("brew_requests.json"); S.put("d0", I["start_date"]); S.put("d1", I["end_date"])


def add(X):
    """Installs for each package. Options such as --HEAD add to the package."""
    c = collections.Counter()
    for r in X["items"]: c[r["formula"].split()[0]] += int(str(r["count"]).replace(",", ""))
    return c


inst, req = add(I), add(Q); dep = collections.Counter(d for f in F for d in set(f["dependencies"]) if d in N); n = sorted(N); a = np.array([inst[k] for k in n], float); b = np.minimum(np.array([req[k] for k in n], float), a); d = np.array([dep[k] for k in n], float)
S.put("n", len(n), ",d"); S.put("inst", a.sum() / 1e6, ".0f"); S.put("req", b.sum() / 1e6, ".0f"); S.put("reqp", 100 * b.sum() / a.sum(), ".0f"); S.put("zero", 100 * (d == 0).mean(), ".0f"); q = a > 0
rk = lambda x: np.array([np.searchsorted(np.sort(x), v, "left") + np.searchsorted(np.sort(x), v, "right") for v in x]) / 2; S.put("c_id", np.corrcoef(rk(a[q]), rk(d[q]))[0, 1], ".2f"); S.put("c_rd", np.corrcoef(rk(b[q]), rk(d[q]))[0, 1], ".2f")
t = np.argsort(-a)[:100]; S.put("t_z", int((d[t] == 0).sum())); S.put("t_low", int((b[t] / a[t] < .1).sum())); S.put("t_hi", int((b[t] / a[t] > .9).sum())); od = np.argsort(-d); S.put("over", len(set(t) & set(od[:100]))); S.put("overb", len(set(np.argsort(-b)[:100]) & set(od[:100]))); S.put("d1pct", 100 * np.sort(d)[::-1][:len(d) // 100].sum() / d.sum(), ".0f"); S.put("i1pct", 100 * np.sort(a)[::-1][:len(a) // 100].sum() / a.sum(), ".0f")
ex = [i for i in t if d[i] == 0][0]; m = [i for i in range(len(n)) if .7 * a[ex] < a[i] < 1.4 * a[ex] and d[i] > 0]; j = max(m, key=lambda i: d[i]); k = od[0]
for z, i in (("A", ex), ("B", j), ("C", k)): S.put(f"ex{z}", n[i]); S.put(f"ex{z}i", a[i], ",.0f"); S.put(f"ex{z}d", d[i], ",.0f"); S.put(f"ex{z}r", 100 * b[i] / a[i], ".0f")
g = []; e = [0, 100, 1000, 10000, 100000, 1e9]
for i, (lo, hi) in enumerate(zip(e, e[1:])): z = (a >= lo) & (a < hi); g.append((lo, hi, int(z.sum()), 100 * (d[z] > 0).mean(), 100 * b[z].sum() / max(a[z].sum(), 1))); S.put(f"b{i}", g[-1][3], ".0f"); S.put(f"bn{i}", g[-1][2], ",d")
S.data(["installs_from", "installs_to", "packages", "used_by_another_package_percent", "installs_on_request_percent"], g)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9)); ax[0].scatter(a[q], np.where(d[q] == 0, .5, d[q]), s=5, color=BLUE, alpha=.35, linewidths=0); ax[0].set(xscale="log", yscale="log", xlabel="Installs in 90 days", ylabel="Other packages that use it", title="Installs against reuse"); ax[0].set_yticks([.5, 1, 10, 100, 1000], ["0", "1", "10", "100", "1,000"])
for i, dy in ((ex, 5), (j, 5)): ax[0].plot(a[i], max(d[i], .5), "o", color=ORANGE, ms=6); ax[0].annotate(n[i], (a[i], max(d[i], .5)), xytext=(-4, dy), textcoords="offset points", fontsize=8, ha="right")
ax[1].hist(b[t] / a[t] * 100, np.arange(0, 101, 10), color=BLUE, edgecolor="white"); ax[1].set(xlabel="Installs that a person asked for (%)", ylabel="Packages", title="The 100 most installed packages"); ax[1].grid(axis="x", visible=False); fig.tight_layout(); S.save(fig)
