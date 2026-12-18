#!/usr/bin/env python3
"""Short original shift aliases and exact joint-cut thresholds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
def ds(j): return [d for d in range(1,j+1) if j%d==0]
def exponents():
    ranges=((".28995",".29005"),(".29989",".300185"),(".5624",".5625"))
    co=list(product(*(list(map(F,r)) for r in ranges)))
    def ex(z,s,q):
        k=z+s+q-1; g=z+s-q; p=q-s; gam=s+k-2*z; t=k-s/2
        return [t-F(".0027"),t+gam/2,t+(g-s)/2,t+(g+gam)/2,t-p/2]
    got=[max(ex(*u)[i] for u in co) for i in range(5)]
    assert got==list(map(F,("-.0000575","-.0609475","-.1335825","-.047080","-.128515")))
    print("exponents:",*[float(x) for x in got])

def finite():
    aliases=subgroups=periods=sums=0
    for d,p in ((5,16),(7,12),(11,45),(13,72),(7,54),(5,63)):
        j=d*p
        for a in ds(p):
            f0=p//a
            for m in ds(f0):
                if gcd(m,f0//m)>1:continue
                # The exact arithmetic alias statement does not need squarefree m.
                big=j//m; q=big//a
                for delta in ds(p):
                    g=gcd(m,delta)
                    shift=Counter((s*j//delta)%big for s in range(delta))
                    step=big//(delta//g)
                    assert shift==Counter({t:g for t in range(0,big,step)})
                    subgroups+=1
                    for lo,hi in ((-17,8),(-13,-4),(0,4),(8,53),(-8,14)):
                        broad=Counter()
                        genuine=Counter()
                        for s,nu in product(range(delta),range(lo,hi+1)):
                            v=nu+s*j//delta
                            broad[v%big]+=1
                            if gcd(v,p)!=a or v%d==0 or v%(p//delta)==0: continue
                            w=v//a
                            assert gcd(w,j//a)==1
                            assert w%q*a==v%big
                            genuine[w%q]+=1
                            aliases+=1
                        assert max(broad.values())<=g*(1+(hi-lo)//step)
                        assert all(n<=broad[a*w] for w,n in genuine.items())
                        periods+=1
    for lam in range(1,100):
        for m in ds(lam):
            for de in range(1,31):
                assert gcd(m,de)<=gcd(lam,de)
                assert F(1,m)<=min(F(1),F(lam,lam*m))
                sums+=1
    print("subgroups, signed intervals, genuine aliases, factor tests:",
           subgroups,periods,aliases,sums)
if __name__=="__main__":
    exponents()
    finite()
