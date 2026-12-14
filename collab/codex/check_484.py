"""Independent checks at composite right moduli with no roughness condition."""
from collections import Counter
from math import gcd,lcm
from functools import lru_cache
from random import Random


@lru_cache(None)
def phi(n):
    ans=n
    for p in range(2,n+1):
        if p*p>n:break
        if n%p==0:
            ans-=ans//p
            while n%p==0:n//=p
    return ans-ans//n if n>1 else ans


def check():
    rng=Random(484)
    counts=Counter()
    primes=[p for p in range(11,200) if phi(p)==p-1]
    bs=[n for n in range(9,141,2) if phi(n)<n-1]
    for _ in range(85000):
        A=rng.choice([202,206,210,214])
        own=rng.randrange(2)
        if own:
            ell=rng.choice([1,3,5,7,9])
            j1=j2=1
        else:
            ell=1
            j1,j2=[rng.randrange(1,16,2) for _ in range(2)]
        b1,b2=rng.choices(bs,k=2)
        k1,k2=b1*j1,b2*j2
        delta=gcd(k1,k2)
        if gcd(ell*k1*k2,A)>1:continue
        d=ell*delta
        if d>15:continue
        u1,u2=k1//delta,k2//delta
        for bi,ji,ui in [(b1,j1,u1),(b2,j2,u2)]:
            g=gcd(ji,delta)
            c=delta//g
            r=ji//g
            assert gcd(r,c)==1 and bi%c==0 and (bi//c)*r==ui
        pool=[p for p in primes if p>d]
        p1=rng.choice(pool)
        targets=[p for p in pool if p!=p1 and (p1-p)%d==0]
        if not targets:continue
        p2=rng.choice(targets)
        crossed=(gcd(p1,u2)*gcd(p2,u1)>1)
        valid=(gcd(p1,ell*k1)*gcd(p2,ell*k2)==1)
        assert valid==(gcd(p2*u1,p1*u2)==1)
        if not valid:continue
        q1,q2=ell*k1,ell*k2
        f=(p1-p2)//d
        period=lcm(q1,q2)
        assert period==d*u1*u2
        z=A*f*pow(p2*u1,-1,p1*u2)%(p1*u2)
        assert (A+q1*z)%p1==0
        m=(A+q1*z)//p1
        assert (m*p1-A)%q1==(m*p2-A)%q2==0
        z2=(p2*m-A)//q2
        assert p2*u1*z-p1*u2*z2==A*f
        counts['phase']+=1
        counts['cross']+=int(crossed)
        counts['delta > 1']+=int(delta>1)
        counts['mixed delta']+=int(j1%delta!=0 or j2%delta!=0)
        counts['gcd of b and e']+=int(gcd(b1,ell*j1)>1 or gcd(b2,ell*j2)>1)
        for a in (3,5,7,11,13):
            if (p1-p2)%a or ell%a==0:continue
            if delta<a:
                assert f%a==0
                counts['small divisor']+=1
            elif delta%a==0:
                counts['auxiliary divides gcd']+=1
        if period<3000 and counts['cycles']<1400:
            pair=[p2]
            alt=next((p for p in pool if (p-p1)%d and k2%p),None)
            if alt is not None:pair.append(alt)
            for r in pair:
                f1,f2=phi(q1),phi(q2)
                got=sum((f1*int((p1*t-A)%q1==0)-int(gcd(t,q1)==1))*
                        (f2*int((r*t-A)%q2==0)-int(gcd(t,q2)==1)) for t in range(period))
                assert phi(d)*got==(phi(d)*int((p1-r)%d==0)-1)*f1*f2
                counts['cycles']+=1
                counts['incompatible']+=int(r!=p2)
    return counts


def finite():
    counts=check()
    assert all(counts[n] for n in ['cross','mixed delta','gcd of b and e',
        'small divisor','auxiliary divides gcd','incompatible'])
    print('independent composite tests',dict(counts))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(484,'UnrestrictedRightWeight')
