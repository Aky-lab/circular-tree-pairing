"""Direct coefficient tests for the two degree lists theorem."""

from functools import lru_cache
from itertools import combinations
from math import comb, factorial
from random import Random

from verify_circular_determinant import determinant


def compositions(m, n):
    if n == 1:
        yield (m,)
    else:
        for i in range(m + 1):
            for rest in compositions(m - i, n - 1):
                yield (i,) + rest


@lru_cache(None)
def trees(a, b):
    # Return the two excess-degree indices, the reduced incidence
    # determinant and the list of edge indices.
    s = a + b
    m = s - 1
    alpha = {d: i for i, d in enumerate(compositions(b - 1, a))}
    beta = {d: i for i, d in enumerate(compositions(a - 1, b))}
    E = [(i, j + a) for i in range(a) for j in range(b)]
    inc = [[int(k == i or k == j) for k in range(s - 1)] for i, j in E]
    result = []
    for T in combinations(range(a * b), m):
        # Leaf removal or cycles can be read from the determinant mod 3.
        tau = determinant([inc[e] for e in T], 3)
        if not tau:
            continue
        d = [-1] * s
        for e in T:
            i, j = E[e]
            d[i] += 1
            d[j] += 1
        result.append(
            (alpha[tuple(d[:a])], beta[tuple(d[a:])], 1 if tau == 1 else -1, T)
        )
    assert len(result) == a ** (b - 1) * b ** (a - 1)
    return result


def multiply(x, y, p):
    return [sum(x[i] * y[k - i] for i in range(k + 1)) % p for k in range(len(x))]


def matrix(U, V, p):
    a, b = len(U), len(V)
    m = a + b - 1
    h = comb(m - 1, a - 1)
    M = [[0] * h for _ in range(h)]
    products = [multiply(x, y, p) for x in U for y in V]
    for i, j, tau, T in trees(a, b):
        M[i][j] = (M[i][j] + tau * determinant([products[e] for e in T], p)) % p
    return M


def verify(U, V, p, unit):
    a, b = len(U), len(V)
    m = a + b - 1
    c = determinant(matrix(U, V, p), p)

    def jets(W):
        return determinant([row[: len(W)] for row in W], p)

    x, y = jets(U), jets(V)
    assert c == unit * pow(x, comb(m, a), p) * pow(y, comb(m, b), p) % p
    assert bool(c) == bool(x * y)
    return int(bool(c))


def root_sets(n, rnd):
    S = list(range(1, n + 1))
    for a in range(1, n // 2 + 1):
        for _ in range(3):
            rnd.shuffle(S)
            for s in {n, max(n - 1, 2 * a)}:
                yield S[:a], S[a:s]


def main():
    rnd = Random(9725)
    prime = 101
    count, full, terms = 0, 0, 0
    units = {}
    for n in range(2, 9):
        for a in range(1, n):
            b = n - a
            m = n - 1
            iden = [[int(i == j) for j in range(m)] for i in range(m)]
            unit = determinant(matrix(iden[:a], iden[:b], prime), prime)
            assert unit in {1, prime - 1}
            unit = units[a, b] = 1 if unit == 1 else -1
            for p in (2, 3, 101):
                for _ in range(2):
                    J = [[rnd.randrange(p) for _ in range(m)] for _ in range(n)]
                    count += 1
                    full += verify(J[:a], J[a:], p, unit)
                    terms += len(trees(a, b))
            # The two lists of the separate intervals, unshifted
            # sums 0,...,n-2, represented by (1+t)^i and (1+t)^j.
            L = [[comb(i, j) for j in range(m)] for i in range(m)]
            assert verify(L[:a], L[:b], prime, unit) == 1
            terms += len(trees(a, b))
    print(
        "random instances, nonsingular, ordinary examples, tree terms",
        count,
        full,
        len(units),
        terms,
    )
    count = terms = 0
    for n in (3, 5, 6, 8):
        p = 2 * n + 1
        for A, B in root_sets(n, rnd):
            m = len(A) + len(B) - 1

            def elements(S, p=p, m=m):
                return [
                    [
                        pow(x, 2 * i, p) * pow(factorial(2 * i + 1), -1, p) % p
                        for i in range(m)
                    ]
                    for x in S
                ]

            assert verify(elements(A), elements(B), p, units[len(A), len(B)]) == 1
            count += 1
            terms += len(trees(len(A), len(B)))
    print("circular instances, tree terms", count, terms)


if __name__ == "__main__":
    main()
