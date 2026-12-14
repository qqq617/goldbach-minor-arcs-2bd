"""Exact checks for 486. Exponents are in millionths."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
from collections import Counter
from check_478 import M, Form, dot, vertices_of
from check_479 import arith, factor, small_part


def points(reg):
    dim=len(reg[0])-1
    vs,_=vertices_of(reg,dim)
    assert vs
    for v in vs:
        assert all(dot(f,v)>=0 for f in reg)
        yield [Q(t,v[-1]) for t in v[:-1]]


def mark(s,f,q):
    h=2*q+f-M
    assert f>=150 and 3*f+2*q-s<=999800
    assert 4*q+5*f+2*s<=2999200
    assert 2*q+2*f+3*s+max(0,10*s-27*h,20*s-67*h)/Q(67)<=1999600


def gate(a,n,q):
    return min(62500,(1999800-q-n-3*a)/Q(7),(275800-a)/Q(2))


def four():
    y,w,p,e=[Form(int(j==i) for j in range(5)) for i in range(4)]
    n=y+w
    q=p+e
    data=[y-142840,277400-y,w-y,354600-w,500000-p,62500-e,
          q-529000,562500-q,n-512000,n-p-21100,562900-n]
    stat=Counter()
    for Y,W,P,E in points(data+[n-q-150]):
        mark(Y,Y+W-P-E,P+E)
        stat['large']+=1
    for i,(lo,hi) in enumerate(((142840,189000),(189000,219600),
                                  (219600,270400),(270400,277400))):
        for Y,W,P,E in points(data+[q+150-n,y-lo,hi-y]):
            f0=Y+W-P-E
            g=Q(M,32 if i==2 else 48)
            d=200-f0
            assert 50<=d<=41600 and d+20900<=E and d<2*g
            if i!=2:assert d+g<=E-66
            for r in (d,d+g):
                f=f0+r
                if i==0:
                    t=Y+r
                    assert 0<=r<=62500 and f>=150
                    assert 3*(P+E+f)<=1999600 and 3*f+2*(P+E)-t<=999800
                    assert P+E+f+3*t/2+Q(7*M,192)+Q(2,3)*max(0,250000-t)<=999800
                else:mark(Y,f,P+E)
            stat[i]+=1
    print('four-slot vertices',dict(stat))


def five():
    a,b,c,d,p,e=[Form(int(j==i) for j in range(7)) for i in range(6)]
    k=M-a-b-c-d
    q=p+e
    data=[a-143900,b-a,c-b,156100-c,d-252900,272100-d,k-285900,302100-k,
          500000-p,62500-e,q-529000,562500-q]
    stat=Counter()
    min_g=62500
    for i,v in enumerate((k,b+c)):
        base=data+[2*v-k-b-c]
        for high in (True,False):
            reg=base+[(1 if high else -1)*(d+v-q-150)]
            for X,Y,Z,W,P,E in points(reg):
                V=max(Y+Z,M-X-Y-Z-W)
                n=X+Y+W
                U=V+W
                T=P+E
                assert 551740<=U<=584300
                stat[i,high]+=1
                if high:
                    mark(W,U-T,T)
                    continue
                D=T-n+200
                assert T>=551500 and 2*X+252900<=n<=min(714100-X,T+150)
                assert 50<=D<=22000 and E-D>=40500
                G=gate(X,n,T)
                min_g=min(min_g,G)
                assert G>=59300
                assert 200<=n+2*D-T<=22200
                for f in (Q(200),Q(29000)):mark(W,f,T)
                assert T+n+3*X+7*G<=1999800 and X+2*G<=275800
                assert 9*G>500000 and 2*G>62500 and 62500-G<=3200
    print('five-slot vertices, minimum gate',dict(stat),min_g)
    g=gate(150000,560000,562500)
    assert g==Q(427300,7) and 62500-g==Q(10200,7)
    print('five-slot example, gate and small exponent',g,62500-g)


def split_test():
    # Reconstruct the unique crossing by the two cut endpoints, including ties.
    count=Counter()
    factors=[[]]+[factor(j) for j in range(1,121)]
    for D,G in ((1,3),(4,9),(6,7),(12,13)):
        sp=[small_part(f,G) for f in factors]
        for a,x,y in product(range(1,D+1),range(1,121),range(1,121)):
            if a*sp[x]*sp[y]<=D:continue
            choices=[]
            for i,Z in enumerate((x,y)):
                base=a*(sp[x] if i else 1)
                pre=base
                for p in factors[Z]:
                    if p>G:break
                    if pre<=D<pre*p:
                        choices.append((i,p,pre))
                    pre*=p
            assert len(choices)==1
            i,p,pre=choices[0]
            t=p if p>D else pre*p
            assert D<t<=(G if p>D else D*D)
            assert (a*x*y)%t==0
            count['single' if p>D else 'prefix']+=1
            if (a*x*y//t)%p==0:count['common prime']+=1
    print('prefix reconstruction',dict(count))


def coefficient_test(N=800):
    div,one,mul,inv=arith(N)
    mu=inv([0]+N*[1])
    m=[one]
    for _ in range(8):m.append(mul(m[-1],mu))
    fac=[[]]+[factor(n) for n in range(1,N+1)]
    l=lcm(*range(1,9))
    count=Counter()
    for D,G in ((1,4),(2,5),(5,7),(8,10)):
        z=[one]
        J=[int(i>G) for i in range(N+1)]
        for _ in range(8):z.append(mul(z[-1],J))
        a=[small_part(f,G) for f in fac]
        for B in range(G+1,N+1):
            if a[B]>D:continue
            u=[(d,sum((-1)**r*(l//r)*m[r][d]*z[r][B//d] for r in range(1,9)))
               for d in div[B] if d<=D]
            for e in range(D+1,G**2+1):
                if a[B]*a[e]>D:continue
                value=sum(v*m[2][c] for d,v in u for c in div[e]
                          if c*d<=D and e//c>G)
                base=l//len(fac[B]) if len(set(fac[B]))==1 else 0
                assert value==base*mu[e]
                assert fac[e][-1]>G and e==a[e]*fac[e][-1]
                assert mu[e]==-mu[a[e]]
                count['joint weights']+=1
                if a[e]>1:count['nontrivial e prefix']+=1
    print(dict(count))


def finite():
    four()
    five()
    split_test()
    coefficient_test()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(486,'LastPrimeOfThePrefix')
