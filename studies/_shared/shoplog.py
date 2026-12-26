"""The 4TU machine shop log: 225 real work orders, January to March 2012. Hours count from the first record."""
import collections, csv, io, os, re, zipfile
from datetime import datetime
import numpy as np

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_data", "production.zip")


def rows():
    """Clean rows: exact copies and rows with no duration are out."""
    z = zipfile.ZipFile(PATH); n = [x for x in z.namelist() if x.lower().endswith(".csv")][0]
    raw = list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig")))); seen, out = set(), []
    t = lambda s: datetime.strptime(s[:19], "%Y/%m/%d %H:%M:%S").timestamp() / 3600
    for r in raw:
        k = tuple(r.values())
        if k in seen: continue
        seen.add(k); s, e = t(r["Start Timestamp"]), t(r["Complete Timestamp"])
        if e > s: out.append({"case": r["Case ID"], "m": re.sub(r"\s+", " ", r["Resource"]).strip(), "act": r["Activity"], "s": s, "e": e, "qty": int(r["Work Order  Qty"]), "part": r["Part Desc."], "bad": int(r["Qty Rejected"] or 0), "good": int(r["Qty Completed"] or 0)})
    t0 = min(r["s"] for r in out)
    for r in out: r["s"] -= t0; r["e"] -= t0
    return raw, out


def union(iv):
    o = []
    for s, e in sorted(iv):
        if o and s <= o[-1][1]: o[-1][1] = max(o[-1][1], e)
        else: o.append([s, e])
    return o


def overlap(iv, a, b):
    return sum(max(0, min(e, b) - max(s, a)) for s, e in iv)


def total(iv):
    return sum(e - s for s, e in iv)


def cases(rs):
    c = collections.defaultdict(list)
    for r in sorted(rs, key=lambda r: (r["s"], r["e"])): c[r["case"]].append(r)
    return c
