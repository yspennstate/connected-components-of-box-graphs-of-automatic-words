"""Build the graphs G_N of several automatic words from long prefixes and check the values stated in the paper.

G_N has the factors of length m = N + 1 as vertices; two factors differing in exactly one position are joined when some
occurrences of them in the prefix are followed by the same word of length 12m + 12 (and the graph is rebuilt with
continuations of length 6m + 6 to check that the cut-off does not matter). Python 3, standard library only.
"""
from itertools import combinations


def fixed_point(rules, start, n):
    w = start
    while len(w) < n:
        w = "".join(rules[c] for c in w)
    return w[:n]


def word(name, n):
    if name == "S4":       # ones at 4^j, 2*4^j, 2*4^j + 2
        ones, k = set(), 1
        while k < n:
            ones |= {k, 2 * k, 2 * k + 2}
            k *= 4
        return "".join("1" if i in ones else "0" for i in range(n))
    if name == "pow2":     # ones at the powers of 2
        return "".join("1" if i and i & (i - 1) == 0 else "0" for i in range(n))
    if name == "ternary":
        return fixed_point({"0": "012", "1": "120", "2": "201"}, "0", n)
    if name == "tribonacci":
        return fixed_point({"0": "01", "1": "02", "2": "0"}, "0", n)
    if name == "thue-morse":
        return fixed_point({"0": "01", "1": "10"}, "0", n)
    if name == "period-doubling":
        return fixed_point({"0": "01", "1": "00"}, "0", n)
    raise ValueError(name)


def graph(w, m, cont):
    span = len(w) - m - cont
    facs = {w[i:i + m] for i in range(span)}
    groups = {}
    for i in range(span):
        groups.setdefault(w[i + m:i + m + cont], set()).add(w[i:i + m])
    edges = set()
    for g in groups.values():
        for u, v in combinations(sorted(g), 2):
            if sum(a != b for a, b in zip(u, v)) == 1:
                edges.add((u, v))
    parent = {v: v for v in facs}

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    kappa = len(facs)
    for u, v in edges:
        a, b = root(u), root(v)
        if a != b:
            parent[a] = b
            kappa -= 1
    return len(facs), kappa, len(edges), edges


def squares(edges):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    count = 0
    for x, y in combinations(sorted(adj), 2):
        common = len(adj[x] & adj[y])
        count += common * (common - 1) // 2
    return count // 2


EXPECTED = {   # name: (E(N), beta_1(G_N)) as functions of N
    "thue-morse": lambda N: (2, 0),
    "period-doubling": lambda N: (N + 1, 0),
    "ternary": lambda N: (9, 3),
    "tribonacci": lambda N: (4, 1),
    "S4": lambda N: (3 * N - 1, N - 1),
    "pow2": lambda N: (N + 1, 0),
}
LENGTH = {"S4": 65536, "pow2": 65536}
BELL_P = {8: 14, 12: 22, 16: 26}   # p(2^r) = 3*2^(r-1)+2, p(3*2^(r-1)) = 5*2^(r-1)+2

for name, expect in EXPECTED.items():
    w = word(name, LENGTH.get(name, 120000))
    for N in range(1, 22):
        m = N + 1
        p, kappa, E, edges = graph(w, m, 12 * m + 12)
        assert graph(w, m, 6 * m + 6)[:3] == (p, kappa, E), (name, N)
        beta1 = E - p + kappa
        assert (E, beta1) == expect(N), (name, N, E, beta1)
        line = f"{name:16s} N={N:2d} p={p:4d} kappa={kappa:4d} E={E:3d} beta1={beta1:3d} p-kappa={p - kappa:3d}"
        if name == "S4":
            sq = squares(edges)
            assert sq == N - 1, (N, sq)
            line += f" four-cycles={sq}"
        if name == "pow2":
            assert p - kappa == N + 1
            if m in BELL_P:
                assert p == BELL_P[m], (m, p)
                line += f" (Bell: p({m})={BELL_P[m]})"
        print(line, flush=True)
print("All stated values agree for N <= 21.")
