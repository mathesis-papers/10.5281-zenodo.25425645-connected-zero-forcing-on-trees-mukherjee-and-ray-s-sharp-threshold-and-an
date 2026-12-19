from itertools import product
from math import prod
from functools import lru_cache

def mul(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return tuple(v)
@lru_cache(None)
def legfactor(t,r,m):
    v=(1,)
    w=(0,)
    for length in [t]*(r-m)+[t+1]*m:
        z=mul(w,(0,)+(1,)*length)
        w=tuple(a+b for a,b in zip(z,v+(0,)*length))
        v=mul(v,(0,)+(1,)*length)
    return (0,)+tuple(a+b for a,b in zip(v,w))
def groups(p,k,m,lo=(1,0)):
    if not k:
        if p==m==0: yield ()
        return
    for r in range(lo[0],p-k+2):
        for h in range(max(0,m-p+r),min(m,r)+1):
            if (r,h)>=lo:
                for g in groups(p-r,k-1,m-h,(r,h)):
                    yield ((r,h),)+g
for p in range(5,13):
    K=(p+1)//3
    counts=[]
    for n in range(2*p-1,3*p+K):
        vals={}
        for k in range(1,p-1):
            t,m=divmod(n-k,p)
            for g in groups(p,k,m):
                if k>1 and sum(r>=2 for r,h in g)<2: continue
                f=(1,)
                for r,h in g: f=mul(f,legfactor(t,r,h))
                assert len(f)==n+1 and f[p]==prod(r for r,h in g)
                vals.setdefault(f,set()).add(k)
        winners=[f for f in vals if not any(f!=b and all(x>=y for x,y in zip(b,f)) for b in vals)]
        for k in range(1,K+1):
            assert any(vals[f]=={k} and f[p]==max(b[p] for b in vals if k in vals[b]) for f in winners)
        counts.append(len(winners))
    print(p,K,counts)
