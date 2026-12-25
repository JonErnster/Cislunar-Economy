"""A small job shop simulator: six work centers, random routes, one dispatch rule."""
import heapq
import numpy as np

M = 6


def jobs(seed, n=1500, rate=1.0, late_entry=.25, load=.85):
    """Synthetic jobs. Times are in days. A share of the jobs enters with the need date already past."""
    g = np.random.default_rng(seed)
    t = np.cumsum(g.gamma(.5, 2 / rate, n)); k = g.integers(2, 6, n)
    route = [list(g.permutation(M)[:i]) for i in k]
    mean = load * M / (rate * k.mean())
    p = [g.gamma(1.2, mean / 1.2, i) for i in k]
    slack = np.where(g.random(n) < late_entry, -g.exponential(12, n), g.gamma(2.0, 14, n) + 1.5 * np.array([x.sum() for x in p]))
    return dict(t=t, route=route, p=p, due=t + slack)


def run(J, rule="fifo", speed=1.0, cap=None, early=None, infinite=False, est=None):
    """Return the finish time of each job. cap: release limit on open jobs. early: enter this many days before the due date."""
    n = len(J["t"]); t = J["t"].copy(); q = est if est is not None else J["p"]
    if early is not None: t = np.minimum(t, J["due"] - early)
    if infinite: return t + np.array([x.sum() for x in J["p"]]) / speed
    ev = [(t[i], 0, i, 0) for i in range(n)]; heapq.heapify(ev)
    wait = [[] for _ in range(M)]; busy = [False] * M; done = np.full(n, np.nan); door = []; wip = 0; arr = {}

    def key(m, now):
        w = wait[m]
        if rule == "fifo": return min(w, key=lambda j: arr[j])
        if rule == "spt": return min(w, key=lambda j: q[j[0]][j[1]])
        if rule == "edd": return min(w, key=lambda j: J["due"][j[0]])
        # Moore-Hodgson on this queue. The due date of the step leaves room for the work that is left.
        dd = {j: J["due"][j[0]] - q[j[0]][j[1] + 1:].sum() for j in w}
        s, c = [], 0.0
        for j in sorted(w, key=dd.get):
            s.append(j); c += q[j[0]][j[1]] / speed
            if now + c > dd[j]:
                b = max(s, key=lambda x: q[x[0]][x[1]]); s.remove(b); c -= q[b[0]][b[1]] / speed
        return s[0] if s else min(w, key=lambda j: q[j[0]][j[1]])

    def start(m, now):
        if not busy[m] and wait[m]:
            j = key(m, now); wait[m].remove(j); busy[m] = True
            heapq.heappush(ev, (now + J["p"][j[0]][j[1]] / speed, 1, j[0], j[1]))

    def enter(i, s, now):
        m = J["route"][i][s]; arr[(i, s)] = now; wait[m].append((i, s)); start(m, now)

    while ev:
        now, kind, i, s = heapq.heappop(ev)
        if kind == 0:
            if cap is not None and wip >= cap: door.append(i)
            else: wip += 1; enter(i, 0, now)
        else:
            m = J["route"][i][s]; busy[m] = False; start(m, now)
            if s + 1 < len(J["p"][i]): enter(i, s + 1, now)
            else:
                done[i] = now; wip -= 1
                if door: wip += 1; enter(door.pop(0), 0, now)
    return done
