"""Shared helpers for the study scripts. numpy and matplotlib only."""
import csv, json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_data")
BLUE, ORANGE, AQUA, GRAY = "#2a78d6", "#eb6834", "#1baf7a", "#8a8984"
INK, INK2 = "#0b0b0b", "#52514e"
plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": "#b9b8b2", "axes.labelcolor": INK2, "axes.titlesize": 9.5,
    "axes.titlelocation": "left", "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e8e7e2", "grid.linewidth": 0.6,
    "axes.axisbelow": True, "legend.frameon": False, "lines.linewidth": 2, "figure.dpi": 150,
    "savefig.bbox": "tight", "pdf.fonttype": 42})


class Study:
    """Collects the values that the paper and the blog post quote."""

    def __init__(self, file):
        self.dir = os.path.dirname(os.path.abspath(file))
        self.v = {}

    def put(self, key, value, fmt=None):
        self.v[key] = format(value, fmt) if fmt else str(value)

    def data(self, header, rows):
        """Save the small table behind the figure, so a reader can use it without the raw files."""
        with open(os.path.join(self.dir, "figure_data.csv"), "w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([header] + [[f"{x:.6g}" if isinstance(x, (float, np.floating)) else x for x in r] for r in rows])

    def save(self, fig=None):
        with open(os.path.join(self.dir, "values.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(self.v, f, indent=1)
            f.write("\n")
        with open(os.path.join(self.dir, "values.tex"), "w", encoding="utf-8", newline="\n") as f:
            for k, x in self.v.items():
                x = x.replace("%", r"\%")
                f.write("\\expandafter\\def\\csname v@%s\\endcsname{%s}\n" % (k, x))
        if fig is not None:
            fig.savefig(os.path.join(self.dir, "figure.pdf"), metadata={"CreationDate": None})
            fig.savefig(os.path.join(self.dir, "figure.png"), dpi=170)
        for k, x in self.v.items():
            print(f"{k:22s} {x}")


def wilson(k, n, z=1.96):
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def logit_fit(X, y, l2=1.0, it=30):
    """L2 logistic regression with standardized inputs, Newton steps. Returns a scoring function."""
    m, s = X.mean(0), X.std(0) + 1e-12
    A = np.c_[np.ones(len(X)), (X - m) / s]
    b = np.zeros(A.shape[1])
    R = l2 * np.eye(A.shape[1]); R[0, 0] = 0
    for _ in range(it):
        p = 1 / (1 + np.exp(-A @ b))
        b += np.linalg.solve(A.T @ (A * (p * (1 - p))[:, None]) + R, A.T @ (y - p) - R @ b)
    return lambda Z: 1 / (1 + np.exp(-np.c_[np.ones(len(Z)), (Z - m) / s] @ b))


def auc(score, y):
    r = np.empty(len(score)); o = np.argsort(score, kind="stable"); s = score[o]
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]:
            j += 1
        r[o[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
    n1 = y.sum(); n0 = len(y) - n1
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def boot(x, f, n=2000, seed=1):
    """95% interval of f from resamples of the real records in x (rows)."""
    g = np.random.default_rng(seed); x = np.asarray(x)
    return np.quantile([f(x[g.integers(0, len(x), len(x))]) for _ in range(n)], [.025, .975])
