from itertools import combinations, permutations, product
from verify_circular_rectangles import rectangles, rank, image
def matching(n):
    seen = 0
    for A,B in rectangles(n,3):
        E = list(product(A,B))
        I = {e:image(*e,n) for e in E}
        s = len(A)+len(B)
        for X in combinations(A,3):
            for Y in permutations(B,3):
                F = list(zip(X,Y))
                if rank(n,[I[e] for e in F]) < 3:
                    continue
                seen += 1
                def extend(T,start):
                    if len(T)==s-1:
                        return True
                    for j in range(start,len(E)):
                        W=T+[E[j]]
                        if rank(n,W)==len(W)==rank(n,[I[e] for e in W]):
                            if extend(W,j+1):
                                return True
                    return False
                assert extend(F,0), (n,A,B,F)
    print(n,seen,flush=True)

if __name__ == "__main__":
    for n in (6,8): matching(n)
