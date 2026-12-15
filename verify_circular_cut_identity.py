"""An independent check of the full-cut case of the paper.

For p=2n+1 prime, n>=6, suppose cuts of rank sets A and C meet in a
single edge ab under Phi. Write chi for the indicator of C extended
evenly modulo p, with chi(0)=0. The matrix Q_ij=chi(i-j)-chi(i+j) sends
the column sinh(ix) to itself times 2 sum_{c in C} cosh(cx), by summing
the odd extension over signed ranks. Work through total degree p-1.

The commutator with diag(1_A) has only the two off-diagonal entries
at a,b. Contracting against sinh(ix) and sinh(iy) consequently gives

 2 sum_C (cosh(cx)-cosh(cy)) sum_A sinh(ix)sinh(iy)
       = +/- (sinh(ax)sinh(by)-sinh(bx)sinh(ay)).

Put alpha_j=sum_A i^(2j), gamma_j=sum_C c^(2j). The leading term gives
alpha_1 gamma_1 = +/- ab(a^2-b^2)/6, nonzero. Divide through by this
product times xy(x^2-y^2) and put U=x^2, V=y^2, X=a^2, Y=b^2.
Write A_i=alpha_{i+1}/alpha_1 and G_i=2gamma_{i+1}/((2i+2)! gamma_1).
The left side becomes (sum_i G_i h_i)(sum_i A_i F_i) with h_i the
complete homogeneous polynomial in U,V and F_i as in the determinant
note. The right side in degree i is given below by rhs(i,t), the
coefficient at U^(i-t)V^t for 0<=2t<=i.

Set z=A_1. In degrees i=2,...,n-2 the coefficients t=0,1 determine
A_i,G_i since F(i,1)-F(i,0) is nonzero modulo p. Its numerator after
clearing (2i+1)! and 6 is (2i-2)(2i+3). At i=4 the residual at t=2
forces the quartic checked below. Thus z equals X or Y, or G_1 equals
(a+b)^2/12 or (a-b)^2/12.

All four options are realized by the cuts with one singleton side at
a, b, [a+b] or [a-b], since deleting the specified edge on a star
image or inverse image path supplies the other cut. Hence for each
solution the normalized moments agree through n-1 with those of one
of these examples. The square Vandermonde on the ranks has only the
constants in its kernel after dropping the row of power zero, since
the n squares are exactly the nth roots of unity. Thus an indicator
with these normalized moments is an affine function of the example
indicator. This preserves the cut up to complementation.
"""

from fractions import Fraction
from itertools import product
from math import factorial


def w(i):
    return Fraction(1, factorial(2 * i + 1))


def F(i, t):
    return w(t) * w(i - t) if t <= i else 0


def check(X, Y, z):
    def rhs(i, t):
        return sum(
            6
            * w(i + 1 - b)
            * w(b)
            * (X * Y) ** b
            * sum(X ** (i - 2 * b - j) * Y**j for j in range(i - 2 * b + 1))
            for b in range(t + 1)
        )

    A = [1, z]
    G = [1, rhs(1, 0) - z * w(1)]
    assert 60 * G[1] == 3 * (X + Y) - 10 * z

    def residual(i, t):
        return rhs(i, t) - sum(
            G[k] * A[i - k] * sum(F(i - k, t - j) for j in range(min(t, k) + 1))
            for k in range(1, i)
        )

    for i in range(2, 5):
        a = (residual(i, 1) - residual(i, 0)) / (F(i, 1) - F(i, 0))
        g = residual(i, 0) - F(i, 0) * a
        A.append(a)
        G.append(g)
    assert 661500 * (residual(4, 2) - G[4] - F(4, 2) * A[4]) == (z - X) * (z - Y) * (
        (X + Y + 5 * z) ** 2 - 25 * X * Y
    )


if __name__ == "__main__":
    # Each side has degree at most four separately in X,Y,z by induction.
    # Agreement on this product grid is an identity over the rationals.
    for point in product(range(5), repeat=3):
        check(*point)
    print("quartic residual verified on the full interpolation grid")
