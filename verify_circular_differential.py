"""Direct arithmetic for the operator and the gauge identity of the paper."""

from math import factorial
from random import Random


def trials(n, rnd):
    p = 2 * n + 1

    def add(*terms):
        return [sum(col) % p for col in zip(*terms, strict=True)]

    def scale(a, X):
        return [x * a % p for x in X]

    def mul(X, Y, *rest):
        z = [0] * n
        for i, x in enumerate(X):
            for j in range(n - i):
                z[i + j] += x * Y[j]
        z = scale(1, z)
        return mul(z, *rest) if rest else z

    def inv(X):
        a = pow(X[0], -1, p)
        Y = [a]
        for j in range(1, n):
            Y.append(-a * sum(X[i] * Y[j - i] for i in range(1, j + 1)) % p)
        return Y

    def diff(X):
        return [(i * X[i]) % p for i in range(1, n)] + [0]

    def op0(X):
        return [(2 * i * (2 * i + 1) * X[i]) % p for i in range(1, n)] + [0]

    def op(X):
        y = op0(X)
        y[-1] = X[0]
        return y

    def u(d):
        return [
            pow(d, 2 * i, p) * pow(factorial(2 * i + 1), -1, p) % p for i in range(n)
        ]

    one = [1] + [0] * (n - 1)
    t = [0, 1] + [0] * (n - 2)
    for i in range(1, n + 1):
        assert op(u(i)) == scale(i * i, u(i))
    for j in range(36):
        d = rnd.randrange(1, p)
        if j < 24:
            h = [rnd.randrange(1, p)] + [rnd.randrange(p) for _ in range(n - 1)]
            z = [0, rnd.randrange(1, p)] + [rnd.randrange(p) for _ in range(n - 2)]
        else:
            h = u(d if j % 2 else d * pow(2, -1, p))
            z = [0] + [
                pow(d, 2 * i, p) * pow(factorial(2 * i), -1, p) % p for i in range(1, n)
            ]
        a = diff(z)
        inv_a = inv(a)
        inv_h = inv(h)

        def dz(X, inv_a=inv_a):
            return mul(diff(X), inv_a)

        Q = scale(4, mul(t, a, a))
        P = add(op0(z), scale(8, mul(t, diff(h), a, inv_h)))
        R = mul(op(h), inv_h)
        if j >= 24:
            assert Q == scale(d * d, mul(z, add(z, scale(2, one))))
            assert P == scale(d * d, add(scale(3, one), scale(2 + j % 2, z)))
            assert R == scale(d * d if j % 2 else d * d * pow(4, -1, p), one)
        lhs = scale(16, mul(Q, R))
        rhs = add(
            scale(8, mul(Q, dz(P))),
            scale(-4, mul(Q, dz(dz(Q)))),
            scale(4, mul(P, P)),
            scale(-8, mul(P, dz(Q))),
            scale(3, mul(dz(Q), dz(Q))),
        )
        assert lhs[:-1] == rhs[:-1]
    return n, 36


if __name__ == "__main__":
    rnd = Random(27)
    checks = [
        trials(n, rnd)
        for n in range(3, 47)
        if all((2 * n + 1) % j for j in range(2, 2 * n + 1))
    ]
    print("ranks, differential checks", *map(sum, zip(*checks)))
