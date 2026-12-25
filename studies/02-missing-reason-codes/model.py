"""Fill missing stop reasons with rules, and compare the apparent and the true accuracy. All data here is synthetic."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_shared"))
from kit import *

rng = np.random.default_rng(202)
S = Study(__file__)
CAUSE = ["no operator", "material", "setup", "repair", "quality", "other"]
# Each stop holds one to three segments. A segment has one true cause and a length in half hours.
P = np.array([.34, .16, .20, .12, .12, .06]); MED = np.array([9, 5, 3, 6, 4, 2.])
stops = []
for m in range(50):
    for _ in range(140):
        night = rng.random() < .45
        n = rng.choice([1, 2, 3], p=[.6, .28, .12]); q = P * np.where(np.arange(6) == 0, 2.2 if night else 1, 1); q = q / q.sum()
        c = rng.choice(6, n, p=q); L = np.maximum(1, np.round(MED[c] * np.exp(.8 * rng.normal(size=n)))).astype(int)
        # Not missing at random: long, night and no-operator segments lose their code more often
        z = -1.5 + .9 * night + .05 * np.minimum(L, 40) + 1.1 * (c == 0)
        coded = rng.random(n) > 1 / (1 + np.exp(-z))
        true = np.repeat(c, L); code = np.where(np.repeat(coded, L), true, -1)
        # A coded segment can also have a hole in the middle, or a late first code
        at = 0
        for l, ok in zip(L, coded):
            if ok and l >= 3 and rng.random() < .55:
                h = rng.integers(1, l - 1); a = rng.integers(0, l - h) if rng.random() < .5 else 0
                code[at + a:at + a + h] = -1
            at += l
        stops.append((true, code, night))


def rules(code):
    """Returns the rule number and the proposed cause for each block with no code."""
    n = len(code); k = np.flatnonzero(code >= 0); rule = np.full(n, -1); prop = np.full(n, -1)
    for t in np.flatnonzero(code < 0):
        a, b = k[k < t], k[k > t]
        l, r = (a[-1] if len(a) else None), (b[0] if len(b) else None)
        if l is not None and r is not None and code[l] == code[r]:
            rule[t], prop[t] = 1, code[l]
        elif l is not None or r is not None:
            near = min([x for x in (l, r) if x is not None], key=lambda x: abs(x - t))
            rule[t], prop[t] = (2 if abs(near - t) <= 2 else 3), code[near]
        else:
            rule[t] = 4
    return rule, prop


def score(pairs):
    hit = {k: [0, 0] for k in (1, 2, 3, 4)}
    for true, code in pairs:
        r, p = rules(code)
        for k in hit:
            w = r == k; hit[k][0] += w.sum(); hit[k][1] += (p[w] == true[w]).sum()
    return hit


real = score([(t, c) for t, c, _ in stops])
# The usual test: hide random runs of blocks that do have a code
mask = []
for t, c, _ in stops:
    if (c >= 0).sum() >= 2:
        d = c.copy(); k = rng.integers(len(c)); d[k:k + rng.integers(1, 5)] = -1
        d = np.where(c < 0, -2, d)            # original gaps are not scored
        true = np.where(d == -1, c, -9)
        mask.append((true, np.where(d == -2, -1, d), d == -1))
app = {k: [0, 0] for k in (1, 2, 3, 4)}
for true, code, w in mask:
    r, p = rules(code)
    for k in app:
        q = w & (r == k); app[k][0] += q.sum(); app[k][1] += (p[q] == true[q]).sum()
tot = sum(v[0] for v in real.values()); blocks = sum(len(t) for t, _, _ in stops)
S.put("stops", len(stops), ","); S.put("missing", 100 * tot / blocks, ".0f")
nb = sum(len(t) for t, _, n in stops if n); nm = sum((c < 0).sum() for _, c, n in stops if n)
S.put("missnight", 100 * nm / nb, ".0f"); S.put("missday", 100 * (tot - nm) / (blocks - nb), ".0f")
for k in (1, 2, 3, 4):
    S.put(f"share{k}", 100 * real[k][0] / tot, ".0f")
    if k < 4:
        S.put(f"true{k}", 100 * real[k][1] / max(1, real[k][0]), ".0f"); S.put(f"app{k}", 100 * app[k][1] / max(1, app[k][0]), ".0f")
# Bias in the no-operator share under three treatments
T = np.concatenate([t for t, _, _ in stops]); C = np.concatenate([c for _, c, _ in stops])
S.put("sh_true", 100 * (T == 0).mean(), ".0f"); S.put("sh_drop", 100 * (C[C >= 0] == 0).mean(), ".0f")
filled = np.concatenate([np.where(rules(c)[0] == 1, rules(c)[1], c) for _, c, _ in stops])
S.put("sh_fill", 100 * (filled[filled >= 0] == 0).mean(), ".0f")
S.put("sh_low", 100 * (C == 0).mean(), ".0f"); S.put("sh_high", 100 * ((C == 0) | (C < 0)).mean(), ".0f")
# The card: five longest open stops in each group of 20 stops (one crew and shift)
gap = np.array([(rules(c)[0] > 1).sum() for _, c, _ in stops]).reshape(-1, 20)
for n in (3, 5):
    S.put(f"card{n}", 100 * np.sort(gap, 1)[:, -n:].sum() / gap.sum(), ".0f")
card = gap.copy(); idx = np.argsort(gap, 1)[:, -5:]
flat = np.zeros(gap.shape, bool); np.put_along_axis(flat, idx, True, 1); flat = flat.ravel()
C2 = np.concatenate([np.where(c < 0, t, c) if f else c for (t, c, _), f in zip(stops, flat)])
S.put("sh_card", 100 * (C2[C2 >= 0] == 0).mean(), ".0f")

fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.6))
x = np.arange(3); g = lambda d: [100 * d[k][1] / d[k][0] for k in (1, 2, 3)]
b1 = ax[0].bar(x - .19, g(app), .36, color=GRAY, label="Test on hidden codes"); b2 = ax[0].bar(x + .19, g(real), .36, color=BLUE, label="True, on real gaps")
for b in (b1, b2): ax[0].bar_label(b, fmt="%.0f", fontsize=7.5)
ax[0].set_xticks(x, ["Same code\nboth sides", "Code within\n1 hour", "Code farther\naway"]); ax[0].set(ylabel="Correct (%)", ylim=(0, 140), yticks=range(0, 101, 25), title="Accuracy of each rule"); ax[0].legend(fontsize=7.5, loc="upper right", ncol=2, columnspacing=.8)
lab = ["Delete gaps", "Safe rule", "Rule + card", "Truth"]; y = [float(S.v[k]) for k in ("sh_drop", "sh_fill", "sh_card", "sh_true")]
b = ax[1].barh(lab[::-1], y[::-1], color=[INK2, BLUE, BLUE, GRAY], height=.55); ax[1].bar_label(b, fmt=" %.0f%%", fontsize=8)
ax[1].set(xlabel="No-operator share of stop time (%)", title="What each method reports", xlim=(0, 70))
fig.tight_layout(); S.save(fig)
