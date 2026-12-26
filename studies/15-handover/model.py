"""What keeps a package alive? The full release history of CRAN. Source: crandb.r-pkg.org (METACRAN)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections

S = Study(__file__); C = json.load(open(os.path.join(RAW, "cran_history.json"))); T0, T1 = "2021-01-01", "2026-01-01"; S.put("all", len(C), ",d"); D = lambda s: np.datetime64(s[:10])
A = []; nodate = sum(bool(a) and not t for _, a, t, _ in C)
for name, ar, t, V in C:
    if ar and not t: continue                          # archived with no date in the source
    v = [x for x in V if x[1] and x[1][:10] < T0]
    if v and not (ar and t[:10] < T0): v.sort(key=lambda x: x[1]); A.append((name, t[:10] if ar else None, v))
S.put("nodate", nodate); alive = {a[0] for a in A}; rev = collections.Counter(d for a in A for d in set(a[2][-1][7]) if d in alive); M = collections.Counter(a[2][-1][2] for a in A); S.put("n", len(A), ",d")
y = np.array([a[1] is None or a[1] >= T1 for a in A]); S.put("surv", 100 * y.mean(), ".0f"); S.put("lost", int((~y).sum()), ",d")
last = [a[2][-1] for a in A]; age = np.array([(D(T0) - D(x[1])).astype(int) / 365.25 for x in last]); F = {
    "Other packages use it": np.array([rev[a[0]] > 0 for a in A]), "Release in the last year": age < 1, "Has automatic tests": np.array([bool(x[6]) for x in last]), "Has an address for bugs": np.array([bool(x[4]) for x in last]),
    "Two or more authors": np.array([x[3] >= 2 for x in last]), "Had a new maintainer before": np.array([len({x[2] for x in a[2]}) > 1 for a in A])}
Z = np.array(list(F.values()), float).T; f = logit_fit(Z, y.astype(float)); p = f(Z); R = []
for i, (k, x) in enumerate(F.items()):
    a, b = Z.copy(), Z.copy(); a[:, i] = 1; b[:, i] = 0; ad = 100 * (f(a) - f(b)).mean(); g = np.random.default_rng(i); bt = []
    for _ in range(200): j = g.integers(0, len(y), len(y)); h = logit_fit(Z[j], y[j].astype(float), it=8); bt.append(100 * (h(a) - h(b)).mean())
    R.append((k, 100 * x.mean(), 100 * y[x].mean(), 100 * y[~x].mean(), ad, *np.quantile(bt, [.025, .975]))); kk = "abcdef"[i]; S.put(kk + "_n", R[-1][1], ".0f"); S.put(kk + "_y", R[-1][2], ".0f"); S.put(kk + "_o", R[-1][3], ".0f"); S.put(kk + "_d", ad, "+.0f"); S.put(kk + "_lo", R[-1][5], "+.0f"); S.put(kk + "_hi", R[-1][6], "+.0f")
S.put("auc", auc(p, y.astype(float)), ".2f"); r = np.array([rev[a[0]] for a in A]); bins = [(0, 0), (1, 1), (2, 5), (6, 20), (21, 10 ** 6)]; B = [(100 * y[(r >= a) & (r <= b)].mean(), ((r >= a) & (r <= b)).sum()) for a, b in bins]
for i, (v, n) in enumerate(B): S.put(f"r{i}", v, ".0f"); S.put(f"rn{i}", int(n), ",d")
two = F["Other packages use it"] & F["Release in the last year"]; non = ~F["Other packages use it"] & ~F["Release in the last year"]; S.put("both", 100 * y[two].mean(), ".0f"); S.put("none", 100 * y[non].mean(), ".0f"); S.put("maint", len(M), ",d")
S.data(["property", "share_with_pct", "alive_with_pct", "alive_without_pct", "adjusted_difference_points", "lo95", "hi95"], R)
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8), gridspec_kw={"width_ratios": [1, 1.1]}); b = ax[0].bar(range(5), [v for v, _ in B], color=BLUE, width=.62); ax[0].bar_label(b, fmt="%.0f", fontsize=8); ax[0].set_xticks(range(5), ["0", "1", "2-5", "6-20", "21+"]); ax[0].grid(axis="x", visible=False); ax[0].set(xlabel="Other packages that use it, January 2021", ylabel="Still there five years later (%)", ylim=(0, 110), title="A user keeps a tool alive")
o = np.argsort([r_[4] for r_ in R]); ax[1].axvline(0, color=GRAY, lw=1)
for i, j in enumerate(o): ax[1].plot([R[j][5], R[j][6]], [i, i], color=BLUE, lw=3, alpha=.35); ax[1].plot(R[j][4], i, "o", color=BLUE)
ax[1].set_yticks(range(6), [R[j][0] for j in o], fontsize=8); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Difference in survival, others equal (points)", title="Six properties"); fig.tight_layout(); S.save(fig)
