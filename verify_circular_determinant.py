"""Direct permutation checks for Section 9. No coefficient DP."""

import sys
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
from random import Random


def sign(order):
    return (-1) ** sum(a > b for a, b in combinations(order, 2))


def delta(x, p):
    z = 1
    for a, b in combinations(x, 2):
        z = z * (b - a) % p
    return z


def determinant(rows, p):
    a = [list(row) for row in rows]
    det = 1
    for k in range(len(a)):
        for i in range(k, len(a)):
            if a[i][k]:
                break
        else:
            return 0
        if i != k:
            a[i], a[k] = a[k], a[i]
            det = -det
        det = det * a[k][k] % p
        inv = pow(a[k][k], -1, p)
        for i in range(k + 1, len(a)):
            c = a[i][k] * inv % p
            if c:
                for j in range(k + 1, len(a)):
                    a[i][j] = (a[i][j] - c * a[k][j]) % p
    return det


def kernels(n):
    p, m = 2 * n + 1, n - 1
    w = [pow(factorial(2 * k + 1), -1, p) for k in range(n)]
    assert all(w[i] * w[m - i] % p == 1 for i in range(n))
    krows = {}
    for i, j in combinations(range(1, n + 1), 2):
        x, y = i * i % p, j * j % p
        d, s = j - i, min(i + j, p - i - j)
        row = []
        for k in range(m + 1):
            value = (
                sum(
                    w[a] * w[k - a] * pow(x, a, p) * pow(y, k - a, p)
                    for a in range(k + 1)
                )
                % p
            )
            if k == m:
                assert value == 0
                break
            u = pow(s, 2 * k + 2, p) - pow(d, 2 * k + 2, p)
            assert u * pow(2 * i * j * factorial(2 * k + 2), -1, p) % p == value
            row.append(value)
        krows[i, j] = krows[j, i] = tuple(row)
    return krows


def connected(pa, ranks):
    n = len(pa)
    comp = list(range(n + 1))
    for j in range(1, n):
        x, y = ranks[pa[j]], ranks[j]
        a, b = comp[abs(x - y)], comp[min(x + y, 2 * n + 1 - x - y)]
        if a == b:
            return False
        comp = [a if c == b else c for c in comp]
    return True


def correction(pa, root):
    # Sign from moving root last in the variables and ordering the rows
    # by the child vertex with the new rooting.
    children = [None] * (len(pa) - 1)
    seen = [root]
    for v in seen:
        for i in range(1, len(pa)):
            if v not in (pa[i], i):
                continue
            u = pa[i] + i - v
            if u not in seen:
                seen.append(u)
                children[i - 1] = u
    return sign(children) * (-1) ** (len(pa) - 1 - root)


def direct(pa, krows, stats):
    n = len(pa)
    p, m = 2 * n + 1, n - 1
    answer = [0] * n
    values = range(1, n + 1)
    normal = pow(delta([i * i for i in values], p), -1, p)
    for ranks in permutations(values):
        raw = determinant([krows[ranks[pa[j]], ranks[j]] for j in range(1, n)], p)
        hit = connected(pa, ranks)
        assert bool(raw) == hit
        stats[0] += 1
        stats[1] += hit
        if raw:
            length = [abs(ranks[pa[j]] - ranks[j]) for j in range(1, n)]
            assert sum(length) <= n * m // 2
            assert (sum(length) == n * m // 2) == (len(set(length)) == m)
            stats[2] += len(set(length)) == m
            a = raw * sign(ranks)
            for i, z in enumerate(ranks):
                answer[i] += a * pow(z, 2 * m, p)
    return [x * normal * correction(pa, r) % p for r, x in enumerate(answer)]


def main():
    stats = [0, 0, 0]
    kernels_by_size = {
        n: kernels(n)
        for n in range(2, 31)
        if all((2 * n + 1) % d for d in range(2, 2 * n + 1))
    }
    rows = roots = 0
    for line in Path(sys.argv[1]).read_text(encoding="utf-8-sig").splitlines():
        data = list(map(int, line.split()))
        n = len(data) // 2
        pa, want = data[:n], data[n:]
        assert direct(pa, kernels_by_size[n], stats) == want
        rows += 1
        roots += n
    assert (rows, roots) == (12, 64)
    print("sample trees, roots, orders, connected, graceful", rows, roots, *stats)
    rnd = Random(23571)
    good = total = 0
    for n in [8, 9, 11, 14, 15, 18, 20, 21, 23, 26]:
        for _ in range(180):
            pa = [0] + [rnd.randrange(i) for i in range(1, n)]
            ranks = rnd.sample(range(1, n + 1), n)
            krows = kernels_by_size[n]
            r = determinant(
                [krows[ranks[pa[j]], ranks[j]] for j in range(1, n)], 2 * n + 1
            )
            assert bool(r) == connected(pa, ranks)
            good += bool(r)
            total += 1
    print("larger random checks, connected", total, good)


if __name__ == "__main__":
    main()
