"""Does the part name explain the lead time? 225 real work orders. Source: 4TU.ResearchData, 10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
from shoplog import rows, cases, union, total

S = Study(__file__); raw, R = rows(); C = cases(R); rng = np.random.default_rng(6)
grind = lambda r: "rind" in r["m"] or "Lapping" in r["m"]; turn = lambda r: "Turn" in r["m"] or "Milling" in r["m"]; qc = lambda r: "Quality" in r["m"]
X, y, part, qty = [], [], [], []
for v in C.values():
    seq = [v[0]] + [b for a, b in zip(v, v[1:]) if b["m"] != a["m"]]          # visits: a new visit starts when the machine changes
    k = len(seq); X.append([np.log(k), sum(map(turn, seq)) / k, sum(map(grind, seq)) / k, sum(map(qc, seq)) / k, np.log(v[0]["qty"] + 1)])
    y.append(np.log(max(r["e"] for r in v) - v[0]["s"])); part.append(v[0]["part"]); qty.append(v[0]["qty"])
X, y, part = np.array(X), np.array(y), np.array(part); Z = (X - X.mean(0)) / X.std(0); n = len(y)
S.put("n", n); S.put("rows", len(R), ",d"); S.put("parts", len(set(part))); S.put("single", sum((part == p).sum() == 1 for p in set(part)))


def eta(g):
    """Share of variance between groups, and the same with a correction for the number of groups (omega squared)."""
    u, i = np.unique(g, return_inverse=True); m = np.bincount(i, y) / np.bincount(i); ssb = (np.bincount(i) * (m - y.mean()) ** 2).sum(); sst = ((y - y.mean()) ** 2).sum()
    msw = (sst - ssb) / (n - len(u)); return 100 * ssb / sst, 100 * max(0, (ssb - (len(u) - 1) * msw) / (sst + msw))


def km(A, k, g, tries=20):
    best = None
    for _ in range(tries):
        c = A[g.choice(len(A), k, False)]
        for _ in range(60):
            l = ((A[:, None] - c) ** 2).sum(2).argmin(1); c2 = np.array([A[l == j].mean(0) if (l == j).any() else c[j] for j in range(k)])
            if np.allclose(c, c2): break
            c = c2
        s = ((A - c[l]) ** 2).sum()
        if best is None or s < best[0]: best = (s, c)
    return best[1]


near = lambda A, c: ((A[:, None] - c) ** 2).sum(2).argmin(1)


def ari(a, b):
    t = np.zeros((a.max() + 1, b.max() + 1)); np.add.at(t, (a, b), 1); q = lambda x: (x * (x - 1) / 2).sum(); e = q(t.sum(0)) * q(t.sum(1)) / (n * (n - 1) / 2); return (q(t) - e) / ((q(t.sum(0)) + q(t.sum(1))) / 2 - e)


# Null: the real columns, each one in a new random order. It keeps each distribution and removes the groups.
ks, st, nl, om = range(2, 8), [], [], []
for k in ks:
    l = near(Z, km(Z, k, rng)); a = []
    for _ in range(30): i = rng.choice(n, int(.8 * n), False); a.append(ari(l, near(Z, km(Z[i], k, rng, 8))))
    st.append(np.mean(a)); b = []
    for _ in range(10):
        N = np.column_stack([rng.permutation(c) for c in Z.T]); l0 = near(N, km(N, k, rng, 8)); i = rng.choice(n, int(.8 * n), False); b.append(ari(l0, near(N, km(N[i], k, rng, 8))))
    nl.append(np.mean(b)); e, w = eta(l); om.append(w); S.put(f"stab{k}", st[-1], ".2f"); S.put(f"null{k}", nl[-1], ".2f"); S.put(f"eta{k}", w, ".0f")
    if k == 3: L3 = l
S.put("lab_raw", eta(part)[0], ".0f"); S.put("lab", eta(part)[1], ".0f")
sh = [eta(rng.permutation(part))[0] for _ in range(500)]; S.put("lab_sh", np.mean(sh), ".0f")
steps = np.exp(X[:, 0]); q = np.quantile(steps, [1 / 3, 2 / 3]); L = np.digitize(steps, q); S.put("q1", q[0], ".0f"); S.put("q2", q[1], ".0f"); S.put("rule", eta(L)[1], ".0f")
d = np.exp(y) / 24
for j, k in enumerate(("s", "m", "l")): S.put("med_" + k, np.median(d[L == j]), ".1f"); S.put("n_" + k, int((L == j).sum()))
S.put("cor", np.corrcoef(X[:, 0], y)[0, 1], ".2f"); S.put("corq", np.corrcoef(X[:, 4], y)[0, 1], ".2f")
qg = np.digitize(np.array(qty), np.quantile(qty, [1 / 3, 2 / 3])); S.put("qtyr", eta(qg)[1], ".0f")
S.data(["groups", "agreement", "agreement_shuffled_columns", "variance_explained_corrected"], [[k, a, b, c] for k, a, b, c in zip(ks, st, nl, om)] + [["part name", "", "", eta(part)[1]], ["steps in three bands", "", "", eta(L)[1]], ["order quantity in three bands", "", "", eta(qg)[1]]])
fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.8)); ax[0].plot(ks, st, "o-", color=BLUE); ax[0].plot(ks, nl, "o-", color=GRAY); ax[0].legend(["Real orders", "Columns shuffled"], fontsize=7.5, loc="lower left")
ax[0].set(xlabel="Number of groups", ylabel="Agreement between samples", ylim=(0, 1.05), title="Are the groups stable?")
v = [eta(part)[1], eta(qg)[1], om[1], eta(L)[1]]; b = ax[1].barh([f"Part name ({len(set(part))})", "Order quantity (3)", "Route clusters (3)", "Number of steps (3)"], v, color=[GRAY, GRAY, BLUE, BLUE], height=.55); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=8); ax[1].grid(axis="y", visible=False); ax[1].set(xlabel="Variance of log lead time explained (%)", title="What explains the lead time", xlim=(0, max(v) * 1.2))
fig.tight_layout(); S.save(fig)
