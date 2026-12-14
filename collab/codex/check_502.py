"""Moving hyperbola, record costs and unfixed smaller prime in note 502."""
from cmath import exp
from fractions import Fraction as Q
from math import gcd, prod, pi
from random import Random
from check_493 import phi,ds
from check_500 import primes


def characters(p):
    a=next(x for x in range(2,p) if len({pow(x,i,p) for i in range(p-1)})==p-1)
    for j in range(1,p-1):
        chi=[0]*p
        for i in range(p-1):chi[pow(a,i,p)]=exp(2j*pi*((j*i)%(p-1))/(p-1))
        yield chi


def moving():
    rng=Random(3554)
    rows=pairs=boundary=0
    for p in (5,7,11,13,17,19):
        for ch in characters(p):
            for _ in range(8):
                P=rng.randint(7,40)
                R=rng.randrange(10*P,60*P)
                m=rng.randint(1,P)
                xi=rng.uniform(-5,5)
                z={k:rng.choice((1,-1,0,1j,-1j)) for k in range(P+1,2*P+1)}
                def term(k,t):
                    return z[k]*ch[k%p]*ch[t%p]*exp(2j*pi*xi*k*t/R)
                full=sum(term(k,t) for k in z for t in range(1,R//k+1))
                acc=0
                count=0
                for i in range(m):
                    u=Q((m+i)*P,m)
                    w=u+Q(P,m)
                    cell=[k for k in z if u<k<=w]
                    assert R//u-R//w<=1+Q(R,P*m)
                    top=R//w
                    acc+=sum(term(k,t) for k in cell for t in range(1,top+1))
                    count+=len(cell)*top
                    for t in range(top+1,R//u+1):
                        use=[k for k in cell if k*t<=R]
                        assert use==cell[:len(use)]
                        acc+=sum(term(k,t) for k in use)
                        count+=len(use)
                        boundary+=len(use)
                assert count==sum(R//k for k in z) and abs(acc-full)<1e-8
                rows+=1
                pairs+=count
    print('character cuts, hyperbola pairs, boundary pairs',rows,pairs,boundary)


def record_cost():
    rng=Random(129)
    rows=shared=0
    for _ in range(6000):
        s=prod(p for p in (2,3,5,7,11,13) if rng.getrandbits(1))
        j=rng.randint(1,5000)
        g=rng.randint(1,200)
        u,v=s//gcd(s,g),j//gcd(j,g)
        l=u*v//gcd(u,v)
        a=s*j//gcd(s,j)
        assert a==l*gcd(a,g)
        assert sum(phi(d) for d in ds(gcd(s,j)))==gcd(s,j)
        assert Q(1,l)<=Q(g*gcd(s,j),s*j)
        assert sum(len(ds(d))**2 for d in ds(s))==5**len(primes(s))
        rows+=1
        shared+=gcd(s,j)>1
    print('lcm costs and overlaps',rows,shared)


def sieve():
    tested=actual=long=0
    for A in (600,722,1050,2240,7000):
        small=[p for p in (2,3,5,7) if A%p]
        large=[p for p in range(8,A//9+1) if len(ds(p))==2 and A%p]
        rows={r*v:(r,v) for r in large for v in large if r<v and r*v<A}
        for x,(r,v) in rows.items():
            assert sorted(primes(x))==[r,v] and x==r*v
        for q in range(1,A):
            if gcd(q,A)!=1:continue
            allow=[p for p in small if q%p]
            miss=allow[::2]
            for z in range(1,(A-1)//q+1):
                x=A-q*z
                cnt=int(x in rows and gcd(prod(miss),A-x)==1)
                up=int(all(z%p!=A*pow(q,-1,p)%p for p in allow)
                       and all(z%p for p in miss))
                assert cnt<=up
                tested+=1
                actual+=cnt
                long+=cnt and q>rows[x][1]
    assert long
    print('sifted candidates, true pairs, true with q>v',tested,actual,long)


def finite():
    moving()
    record_cost()
    sieve()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(502,'LongModulusBessel')
