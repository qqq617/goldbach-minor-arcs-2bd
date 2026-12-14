"""Joint cutoff in 479.  All convolutions are over positive integers."""
from collections import Counter
from math import lcm


def factor(n):
    out=[]
    i=2
    while i*i<=n:
        while n%i==0:
            out.append(i)
            n//=i
        i+=1
    if n>1:out.append(n)
    return out


def arith(n):
    div=[[] for _ in range(n+1)]
    for d in range(1,n+1):
        for k in range(d,n+1,d):div[k].append(d)
    unit=[0,1]+[0]*(n-1)
    def conv(f,h):
        return [sum(f[d]*h[m//d] for d in div[m]) for m in range(n+1)]
    def inv(f):
        assert f[1]==1
        h=[0,1]
        for m in range(2,n+1):
            h.append(-sum(h[m//d]*f[d] for d in div[m] if d>1))
        return h
    return div,unit,conv,inv


def small_part(ff,G):
    y=1
    for p in ff:
        if p<=G:y*=p
    return y


def joint_test(N=1000):
    # Take the two coordinates independently, then impose the joint cutoff.
    div,unit,conv,inv=arith(N)
    ff=[[]]+[factor(n) for n in range(1,N+1)]
    ones=[0]+[1]*N
    mu=inv(ones)
    assert mu[1:]==[(-1)**len(z) if len(z)==len(set(z)) else 0 for z in ff[1:]]
    count=Counter()
    for G in (3,4,6,9):
        short=[int(1<=n<=G) for n in range(N+1)]
        C=inv(short)
        J=[int(n>G) for n in range(N+1)]
        a=[small_part(f,G) for f in ff]
        assert all(not C[n] or a[n]==n for n in range(1,N+1))
        c=[unit]
        z=[unit]
        m=[unit]
        for k in range(1,6):
            c.append(conv(c[-1],C))
            z.append(conv(z[-1],J))
            m.append(conv(m[-1],mu))
        assert not any(z[5])  # (G+1)^5 > N
        for k in range(1,5):
            extra=conv(m[k+1],J)
            for n in range(1,min(G*G,N+1)):
                assert c[k][n]==m[k][n]+k*extra[n]
                count['short inverse coefficients']+=1
        base=lcm(1,2,3,4)
        # Keep the d and c positions of note 479 separate in the test.
        bparts=[]
        eparts=[]
        for n in range(N+1):
            bparts.append([(d,v) for d in div[n] if
                    (v:=sum(((-1)**(r-1))*(base//r)*c[r][d]*z[r][n//d]
                            for r in range(1,5)))])
            eparts.append([(d,v) for d in div[n] if
                    (v:=sum(((-1)**t)*c[t+1][d]*z[t][n//d]
                            for t in (1,2)))])
        for D in sorted({1,2,G-1,G,G+1,G*G-1}):
            for b in range(max(D,G)+1,N+1):
                expected=base if len(ff[b])==1 else 0
                if len(set(ff[b]))==1:
                    if a[b]<=D:assert len(ff[b])<=4
                    if len(ff[b])<=4:expected=base//len(ff[b])
                for e in range(max(D,G)+1,min(G**3,150)+1):
                    if a[b]*a[e]>D:
                        v=1
                        # A fixed order of columns, not a sort across both.
                        for p in ff[b]+ff[e]:
                            if p>G:continue
                            v*=p
                            if v>D:break
                        assert D<v<=G*D and (b*e)%v==0
                        count['crossing']+=1
                        if max(a[b],a[e])<=D:count['joint only']+=1
                        continue
                    value=sum(v*w for d,v in bparts[b] for j,w in eparts[e] if d*j<=D)
                    assert value==expected*mu[e],(G,D,b,e,value,expected*mu[e])
                    count['joint identity']+=1
                    if (len(set(ff[b]))==1 and len(ff[b])>1):
                        count['prime powers']+=1
                    big=[p for p in ff[e] if p>G]
                    if len(big)==2:
                        count['equal' if big[0]==big[1] else 'distinct']+=1
    assert all(count[t] for t in ('joint identity','joint only','equal','distinct','prime powers'))
    print('joint coefficient tests',dict(count))


def finite():
    joint_test()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(479,'JointRightInverse')
