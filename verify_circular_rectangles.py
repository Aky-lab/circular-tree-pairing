"""Direct graph tests of the rank, bridge and common-tree results."""

from collections import Counter
from itertools import combinations
from random import Random

from helpers import folded, image


def rank(n, edges):
    lab = list(range(n + 1))
    r = 0
    for i, j in edges:
        a, b = lab[i], lab[j]
        if a != b:
            r += 1
            lab = [a if c == b else c for c in lab]
    return r


def bridge_indices(n, edges):
    adj = [[] for _ in range(n + 1)]
    for i, (x, y) in enumerate(edges):
        adj[x].append((y, i))
        adj[y].append((x, i))
    num = [0] * (n + 1)
    bridges = []
    order = 0

    def visit(x, parent):
        nonlocal order
        order += 1
        num[x] = low = order
        for y, i in adj[x]:
            if i == parent:
                continue
            if num[y]:
                low = min(low, num[y])
            else:
                z = visit(y, i)
                if z > num[x]:
                    bridges.append(i)
                low = min(low, z)
        return low

    for x in range(1, n + 1):
        if not num[x]:
            visit(x, -1)
    return bridges


def segments(n):
    V = range(1, n + 1)
    result = {}
    for d in V:
        P = [folded(d * i, n) for i in V]
        assert sorted(P) == list(V)
        for a in range(2, n - 1):
            for b in range(2, n + 1 - a):
                A = tuple(sorted(P[:a]))
                B = tuple(sorted(P[-b:]))
                e = (P[a - 1], P[-b])
                assert (A, B) not in result and (B, A) not in result
                result[A, B] = e
                result[B, A] = e[::-1]
    return result


def rectangles(n, minpart=2):
    # The least used vertex is in A. The other orientation gives the same edges.
    for s in range(2 * minpart, n + 1):
        for S in combinations(range(1, n + 1), s):
            for k in range(minpart, s + 1 - minpart):
                for rest in combinations(S[1:], k - 1):
                    A = (S[0],) + rest
                    yield A, tuple(i for i in S if i not in A)


def check(A, B, n, marked, counts):
    s = len(A) + len(B)
    E = [(i, j) for i in A for j in B]
    edges = [image(i, j, n) for i, j in E]
    r = rank(n, edges)
    assert r >= s - 1
    key = (A, B)
    tight = r == s - 1
    assert tight == (s == n or key in marked)
    counts["rectangles"] += 1
    if tight:
        counts["tight"] += 1
        bridges = bridge_indices(n, edges)
        if key in marked:
            assert len(bridges) == 1
            (k,) = bridges
            assert E[k] == marked[key]
            degrees = Counter(i for e in edges for i in e)
            assert len(degrees) == s and min(degrees[i] for i in edges[k]) == 1
            counts["tight with bridge"] += 1
        else:
            assert not bridges
        if n <= 8:
            for i, j in combinations(range(len(E)), 2):
                assert (
                    rank(n, [e for k, e in enumerate(edges) if k not in (i, j)])
                    >= s - 2
                )
                counts["two deletions"] += 1


def check_extensions(n, counts):
    for A, B in rectangles(n, 1):
        s = len(A) + len(B)
        E = [(i, j) for i in A for j in B]
        R = {e: image(*e, n) for e in E}
        required = set(combinations(E, 2))
        counts["pairs"] += len(required)
        for H in combinations(E, s - 1):
            if rank(n, H) != s - 1:
                continue
            if rank(n, (R[e] for e in H)) != s - 1:
                continue
            required.difference_update(combinations(H, 2))
            if not required:
                break
        assert not required


def prime(n):
    return all((2 * n + 1) % k for k in range(2, 2 * n + 1))


def main():
    c = Counter()
    for n in range(2, 12):
        if not prime(n):
            continue
        M = segments(n)
        for A, B in rectangles(n):
            check(A, B, n, M, c)
        if n <= 8:
            check_extensions(n, c)
        print(n, dict(sorted(c.items())), flush=True)
    rnd = Random(27539)
    tests = Counter()
    for n in range(12, 45):
        if not prime(n):
            continue
        M = segments(n)
        for A, B in rnd.sample(list(M), min(len(M), 120)):
            check(A, B, n, M, tests)
        for _ in range(300):
            a = rnd.randint(2, n - 2)
            b = rnd.randint(2, n - a)
            S = rnd.sample(range(1, n + 1), a + b)
            A, B = tuple(sorted(S[:a])), tuple(sorted(S[a:]))
            check(A, B, n, M, tests)
    print("sampled", dict(sorted(tests.items())))
    for n in range(5, 100):
        if not prime(n):
            continue
        E = [(i, j) for i in [1, 2] for j in range(3, n + 1)]
        F = [(1, 3), (1, 4), (2, 4)]
        assert rank(n, F) == rank(n, (image(*e, n) for e in F)) == 3
        assert rank(n, F + [(2, 3)]) == 3
        assert [e for e in E if 1 in image(*e, n)] == [(2, 3)]


if __name__ == "__main__":
    main()
