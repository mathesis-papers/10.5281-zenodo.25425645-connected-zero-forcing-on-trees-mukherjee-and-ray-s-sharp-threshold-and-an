"""Exact polynomial comparisons. Coefficients run from constant term upwards."""
from math import comb
from functools import lru_cache

def product(*args):
    f = (1,)
    for g in args:
        h = [0]*(len(f)+len(g)-1)
        for i,a in enumerate(f):
            for j,b in enumerate(g):
                h[i+j] += a*b
        f = tuple(h)
    return f

def dominates(f,g):
    return len(f)==len(g) and all(a>=b for a,b in zip(f,g))

@lru_cache(None)
def F(u,m):
    # (x+u)(1+x)^m + m(1+x)^(m-1)
    return tuple(u*comb(m,i)+(comb(m,i-1) if i else 0)+
                 (m*comb(m-1,i) if m else 0) for i in range(m+2))

P,R,Q,D = F(2,0),F(3,0),F(2,1),F(2,2)
def target(p,d):
    h = 3*d-p
    if h<=0:
        a,r = divmod(p,d)
        return product(*([F(a,0)]*(d-r)+[F(a+1,0)]*r))
    core = [(),(P,),(P,P),(Q,),(Q,P),(D,),(Q,Q)][h]
    k = d-sum(len(f)-1 for f in core)
    assert k>=0
    return product(*core,*([R]*k))

def lists(p,d,types,i=0):
    if d==0:
        if p==0:
            yield ()
        return
    for j in range(i,len(types)):
        u,m = types[j]
        if m<d and u+m<=p:
            for tail in lists(p-u-m,d-1-m,types,j):
                yield ((u,m),)+tail

def poly(L):
    return product(*(F(u,m) for u,m in L))

def check():
    count = 0
    types = [(u,0) for u in range(4)]+[(u,m) for u in range(3) for m in (1,2)]
    for d in range(1,7):
        for p in range(max(5,3*d-6),3*d+1):
            for L in lists(p,d,types):
                assert dominates(target(p,d),poly(L)),(p,d,L)
                count += 1
    print('Reduced products:',count)
    for m in range(1,7):
        for u in range(3):
            if (u,m)==(0,5):
                assert dominates(poly([(0,4),(2,0),(4,0)]),poly([(0,5),(5,0)]))
                assert dominates(poly([(1,3),(2,0),(2,0),(2,0),(3,0)]),poly([(0,5),(4,0),(4,0)]))
                continue
            i = int(m < [5,3,1][u])
            assert dominates(poly([(u+i,m-1),(2,0),(3-i,0)]),poly([(u,m),(4,0)]))
    print('Local replacements through m = 6 verified')
    count = 0
    for p in range(6,13):
        types = [(u,m) for m in range(p) for u in range(p+1-m) if m+u>=2]
        for d in range(1,p+1):
            polys = set()
            for L in lists(p,d,types):
                polys.add(poly(L))
                count += 1
            maximum = tuple(map(max,zip(*polys)))
            assert (maximum in polys)==(d<=p//3+2),(p,d)
            if maximum in polys:
                assert maximum==target(p,d)
    print('Uniform path constructions with at least two legs per vertex:',count)
    print('Threshold verified in this family for 6 <= p <= 12 and 1 <= n-p <= p')

if __name__=='__main__':
    check()
