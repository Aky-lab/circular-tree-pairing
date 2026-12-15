"""Compare connected prescriptions against direct common-tree enumeration."""
from itertools import combinations, product
from verify_circular_rectangles import rectangles, rank, image


def subsets(T):
    T = sorted(T)
    for k in range(len(T)+1):
        yield from combinations(T, k)


def run(n):
    tested = bad = exact = extra = 0
    for A, B in rectangles(n, 1):
        E = set(product(A, B))
        s = len(A)+len(B)
        transformed = {e:image(*e, n) for e in E}
        def ir(X):
            return rank(n, [transformed[e] for e in X])
        feasible = set()
        for H in combinations(sorted(E), s-1):
            if rank(n,H) == ir(H) == s-1:
                feasible.update(map(frozenset, subsets(H)))
        for k in range(1, s):
            for F in combinations(sorted(E), k):
                U, V = map(set, zip(*F))
                if len(U)+len(V)!=k+1 or rank(n,F)!=k or ir(F)!=k:
                    continue
                actual = frozenset(F) in feasible
                predicted = all(ir(set(F) | set(product(U,Y)) | set(product(X,V)) |
                                   set(product(X,Y))) >= k+len(X)+len(Y)
                                for X in subsets(set(A)-U) for Y in subsets(set(B)-V))
                assert not predicted or actual, (n,A,B,F)
                if U == set(A) or V == set(B):
                    assert actual == predicted
                    exact += 1
                if len(B)>=2 and V==set(B) and len(U)==2:
                    for u in U:
                        if all((u,j) in F for j in B):
                            edge = next(e for e in F if e[0]!=u)
                            assert actual == star_test(n,set(A),set(B),u,transformed[edge],edge[0])
                extra += actual and not predicted
                if n == 6 and F == ((1,4),(1,6),(2,6)) and A == (1,2,3) and s == 6:
                    print('strict', A, B, F, next(H for H in feasible if len(H)==5 and set(F)<=H))
                tested += 1
                bad += not actual
    print(n, tested, bad, exact, extra)


def star_test(n,A,B,u,ends,v):
    from helpers import folded
    for d in range(1,n+1):
        order=[folded(d*i,n) for i in range(1,n+1)]
        for path in (order,order[::-1]):
            if set(path[:len(B)]) != B:
                continue
            for h in range(2,len(A)):
                C=set(path[-h:])
                if u in C and C <= A-{v} and set(ends)<=set(order[-(h+len(B)):]):
                    return False
    return True


if __name__ == '__main__':
    for n in (3,5,6):
        run(n)
