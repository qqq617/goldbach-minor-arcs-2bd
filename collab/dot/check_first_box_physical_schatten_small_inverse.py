from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def slots_test():
    col=0
    bydirs=0
    maxM=0
    for S,B,D,u,r in [(31,2,5,23,37),(59,4,6,47,61),(101,7,6,79,103),
                       (131,8,7,109,137),(151,9,7,127,157)]:
        c=u*r
        ps=[p for p in range(S,2*S) if prime(p) and p not in (u,r)]
        slots=defaultdict(list)
        dirs=defaultdict(set)
        assert 2*B*D<S
        for p,q in product(ps,repeat=2):
            if p==q: continue
            for b in range(-B,B+1):
                d=b*p%q
                if d>q//2: d-=q
                if 0<abs(d)<=D and b:
                    slots[(p,q)].append((b,d))
        for (p,q),vs in slots.items():
            vv=vs[0]
            g=gcd(*vv)
            b0,d0=vv[0]//g,vv[1]//g
            M=len(vs)
            maxM=max(M,max(1,M))
            for b,d in vs:
                assert (b*d0-b0*d)%q==0 and b*d0-b0*d==0
                gg=gcd(b,d)
                assert gg<q and unit(gg,q)
                assert (b0*p-d0)%q==0
                a=(b0*p-d0)//q
                assert gcd(a,b0)==1
                assert abs(b0)<=2*B/M and abs(d0)<=2*D/M
                col+=1
            dirs[(b0,d0)].add((p,q))
        for d,T in dirs.items():
            assert len(T)<=8*S
            bydirs+=1
        # Cauchy in each additive residue bucket and then in its slots.
        vals=defaultdict(list)
        for (p,q),vs in slots.items():
            for b,d in vs:
                vals[(p*q)%c].append((p*q, b,d))
        for vv in vals.values():
            z=defaultdict(list)
            for pq,b,d in vv:
                z[pq].append(b+d)
            exact=sum(sum(weight) for weight in z.values())**2
            coarse=len(z)*max(map(len,z.values()))*sum(t*t for w in z.values() for t in w)
            assert exact<=coarse
    return col,bydirs,maxM

def unit(n,q): return gcd(n,q)==1

if __name__=='__main__':
    print(slots_test(),'slots, primitive directions, max multiplicity')
    worst=max(2*(z+s+q-1)-z for z,s,q in
        product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                (F('.5624'),F('.5625'))))
    assert worst==F('.01542')<F('.016')
    print('exact H²/N exponent',float(worst))

