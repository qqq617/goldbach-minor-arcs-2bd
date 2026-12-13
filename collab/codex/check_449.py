"""Exact inverse-frequency tests, including nonunits, resonances and small divisors."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def divisors(n):
    return sorted(set(j for d in range(1,isqrt(n)+1) if n%d==0 for j in (d,n//d)))


def labels(p,v,R,k,u,d):
    L=u//d
    assert u==d*L and gcd(v,p)==1 and k
    for r in range(-R,R+1):
        if gcd(v*r,p)!=1 or not r:
            continue
        t=(k*pow(v*r,-1,p))%p
        assert (v*r*t-k)%p==0
        b=(v*r*t-k)//p
        y=u*t//(p*d)
        for a in range(y-1,y+3):
            if abs(p*d*a-u*t)>p:
                continue
            z=v*r*a-L*b
            assert p*z-k*L==v*r*(p*a-L*t)
            assert (k*L)%gcd(z,r)==0
            assert abs(z)*p*d<=v*R*p+u*abs(k)
            if not z:
                assert (k*L)%(v*r)==0 and abs(k)*u<=p*v*abs(r)
            yield r,a,z


def check(p,v,R,K,u,d,stats):
    L=u//d
    left,right=(list(labels(p,v,R,k,u,d)) for k in K)
    X=v*R
    for k,ls in zip(K,[left,right]):
        if k*L%p==0 and ls:
            stats['exception']+=1
        rat=Counter(Fraction(z,r) for r,a,z in ls if z)
        assert max(rat.values(),default=0)<=2*len(divisors(abs(k*L)))
        stats['repetition']+=sum(t-1 for t in rat.values())
        stats['zero']+=sum(z==0 for r,a,z in ls)
    buckets=defaultdict(Counter)
    sizes=Counter()
    if d>2*X:
        assert all(z==0 for r,a,z in left+right)
        stats['large-d']+=bool(left and right)
    for (r,a,z),(s,b,w) in product(left,right):
        c=a*b%L
        sizes[c]+=1
        if z and w:
            buckets[c][z*w,r*s]+=1
    stats['pairs']+=sum(sizes.values())
    stats['energy']+=sum(m*m for m in sizes.values())
    for c,weights in buckets.items():
        eq=Counter()
        full=sum(weights.values())
        for (num,den),count in weights.items():
            eq[Fraction(num,den)]+=count
            for (x,y) in weights:
                assert (num*y-x*den)%L==0
        stats['rational-equality']+=sum(a*a for a in eq.values())
        stats['different-ratio']+=full**2-sum(a*a for a in eq.values())
        assert full**2<=len(eq)*sum(a*a for a in eq.values())
        assert (len(eq)-1)*L*d*d<=14*X*X*R*R
    stats['groups']+=1


def finite():
    stats=Counter()
    for p,v,R in ((35,2,5),(8,3,4),(15,7,4),(22,1,5),(12,5,3),(11,2,7)):
        for K in ((1,-1),(2,3),(p,-p),(5,-4)):
            for u in range(1,min(240,v*R*p//max(map(abs,K)))+1):
                for d in divisors(u):
                    check(p,v,R,K,u,d,stats)
    for key,val in sorted(stats.items()):
        print(key,val)
    assert all(stats[k] for k in ('repetition','zero','large-d','exception','different-ratio'))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(449,'RationalProductFrequencies')
