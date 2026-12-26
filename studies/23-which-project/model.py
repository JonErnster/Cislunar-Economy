"""Which project was that change for? 15 years of Apache Hadoop. Source: public Git history, github.com/apache/hadoop."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *
import collections, re

S = Study(__file__); X = open(os.path.join(RAW, "hadoop_log.txt"), encoding="utf-8", errors="replace").read().split("\x01")[1:]; S.put("all", len(X), ",d"); D = []; PR = ("HDFS", "YARN", "MAPREDUCE", "HADOOP")
for x in X:
    h, t, b = x.split("\x02", 2); L = b.split("\n"); m = re.match(r"\s*(HDFS|YARN|MAPREDUCE|HADOOP)-\d+", L[0], re.I); f = [l for l in L[1:] if l]
    if m and f: D.append((int(t), m[1].upper(), f))
D.sort(key=lambda d: d[0]); S.put("n", len(D), ",d"); cut = int(.6 * len(D)); tr, te = D[:cut], D[cut:]; S.put("ntr", len(tr), ",d"); S.put("nte", len(te), ",d"); Y = lambda t: str(np.datetime64(t, "s"))[:7]; S.put("t0", Y(D[0][0])); S.put("tc", Y(te[0][0])); S.put("t1", Y(D[-1][0]))
leak = lambda f: f.endswith("CHANGES.txt"); seg = lambda f, k: "/".join(f.split("/")[:-1][:k]) or "(root)"; W = collections.defaultdict(collections.Counter)
for t, p, f in tr:
    for x in {seg(z, k) for z in f if not leak(z) for k in (1, 3)}: W[x][p] += 1
main = {k: c.most_common(1)[0][0] for k, c in W.items() if sum(c.values()) >= 5}


def vote(f, w=False):
    """One vote for each changed file. With w, a folder votes with its past shares."""
    v = collections.Counter()
    for z in f:
        k = None if leak(z) else next((q for q in (seg(z, 3), seg(z, 1)) if q in main), None)
        if k is None: continue
        if w:
            s = sum(W[k].values())
            for p, n in W[k].items(): v[p] += n / s
        else: v[main[k]] += 1
    return v


def first(f): return main.get(next((seg(z, 1) for z in f if not leak(z)), None))
def major(f): v = vote(f).most_common(2); return v[0][0] if v and (len(v) < 2 or v[0][1] > v[1][1]) else None
def weigh(f): v = vote(f, True).most_common(1); return v[0][0] if v else None
def sure(f, c=.9): v = vote(f, True); s = sum(v.values()); return v.most_common(1)[0][0] if s and v.most_common(1)[0][1] / s >= c else None


y = np.array([p for _, p, _ in te])


def run(rule): g = [rule(f) for _, _, f in te]; k = np.array([a is not None for a in g]); r = np.array([a == b for a, b in zip(g, y)]); return 100 * k.mean(), 100 * r.sum() / max(1, k.sum()), r, k


base = collections.Counter(p for _, p, _ in tr).most_common(1)[0][0]; R = {"Always the same project": run(lambda f: base), "Folder of the first file": run(first), "Vote of the files": run(major), "Vote with past shares": run(weigh), "Same, only if 90% sure": run(sure)}; S.put("base", base)
for k, (c, a, r, q) in zip("abcde", R.values()): S.put(k + "_c", c, ".0f"); S.put(k + "_a", a, ".0f"); lo, hi = wilson(r.sum(), q.sum()); S.put(k + "_lo", 100 * lo, ".1f"); S.put(k + "_hi", 100 * hi, ".1f")
cur = [run(lambda f, c=c: sure(f, c))[:2] for c in np.arange(.3, 1.0, .05)]; r = R["Vote with past shares"][2]
for p in PR: S.put("p_" + p, 100 * r[y == p].mean(), ".0f"); S.put("n_" + p, 100 * (y == p).mean(), ".0f")
# The leak: for some years each change also wrote one line in the CHANGES.txt file of its own project
nm = lambda z: "HDFS" if "hdfs" in z.lower() else "YARN" if "yarn" in z.lower() else "MAPREDUCE" if "mapred" in z.lower() else "HADOOP"; q = [(p, f) for _, p, f in D if sum(map(leak, f)) == 1 and len(f) > 1]; S.put("lk_n", len(q), ",d"); S.put("lk_a", 100 * np.mean([nm(next(z for z in f if leak(z))) == p for p, f in q]), ".0f"); S.put("lk_o", 100 * np.mean([weigh(f) == p for p, f in q]), ".0f")
S.data(["rule", "coverage_percent", "correct_percent_of_links"], [[k, c, a] for k, (c, a, *_) in R.items()]); fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), gridspec_kw={"width_ratios": [1.25, 1]}); n = list(R)[::-1]; good = [R[k][0] * R[k][1] / 100 for k in n]; bad = [R[k][0] - g for k, g in zip(n, good)]
ax[0].barh(n, good, color=BLUE, height=.6, edgecolor="white"); ax[0].barh(n, bad, left=good, color=ORANGE, height=.6, edgecolor="white"); ax[0].barh(n, [100 - R[k][0] for k in n], left=[R[k][0] for k in n], color="#dddcd6", height=.6, edgecolor="white"); ax[0].tick_params(axis="y", labelsize=8); ax[0].legend(["Correct", "Wrong", "No answer"], fontsize=7.5, ncol=3, loc="upper center", bbox_to_anchor=(.35, -.12)); ax[0].grid(axis="y", visible=False); ax[0].set(xlim=(0, 100), title="Later changes, by rule (%)")
ax[1].plot([c for c, _ in cur], [a for _, a in cur], "o-", ms=4, color=BLUE); ax[1].set(xlabel="Changes with an answer (%)", ylabel="Answers that are correct (%)", title="Say nothing when unsure"); fig.tight_layout(); S.save(fig)
