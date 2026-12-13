"""Cyclotomic tests of both completions, with arbitrary noncoprime coefficients."""
from collections import Counter
from functools import lru_cache
from math import gcd
from check_449 import divisors, labels


def remainder(num,den):
    assert den[-1]==1
    a=list(num)
    q=[]
    while len(a)>=len(den):
        t=a[-1]
        q.append(t)
        for j in range(1,len(den)+1):a[-j]-=t*den[-j]
        assert a.pop()==0
    return q[::-1],a


@lru_cache(None)
def cyclo(n):
    z=[-1]+[0]*(n-1)+[1]
    for d in divisors(n)[:-1]:
        z,r=remainder(z,cyclo(d))
        assert not any(r)
    return z


def check(u,m,a,b):
    c=[0]*u
    for i in range(u):
        for k in range(u):
            if (i*k+m)%u==0:
                c[(a*i+b*k)%u]+=1
    for d in divisors(gcd(gcd(u,a),b)):
        L=u//d
        for h in range(L):
            if gcd(h,L)!=1:continue
            c[(d*(h*m-pow(h,-1,L)*(a//d)*(b//d)))%u]-=d
    assert not any(remainder(c,cyclo(u))[1])


def parseval(u,d):
    L=u//d
    columns=[list(labels(35,2,6,k,u,d)) for k in (2,-3)]
    prod=Counter((a*b)%L for _,a,_ in columns[0] for _,b,_ in columns[1])
    E=sum(n*n for n in prod.values())
    # Sum all frequency-pair products as cyclotomic integers. Entries are real.
    vals=[0]*L
    for j,x in prod.items():
        for k,y in prod.items():
            for h in range(L):
                vals[((j-k)*h)%L]+=x*y
    vals[0]-=L*E
    assert not any(remainder(vals,cyclo(L))[1])
    return E


def finite():
    count=singular=terms=energy=0
    for u in range(1,34):
        for m in range(u):
            for a,b in ((0,0),(1,1),(2,-3),(7,5),(m,2*m),(u//2,u),(-m,u-1)):
                check(u,m,a,b)
                count+=1
                singular+=gcd(m,u)>1
        for d in divisors(u):
            terms+=1
            energy+=parseval(u,d)
    print('hyperbolas',count,'nonunit',singular,'Parseval',terms,'energy',energy)
    for u in range(1,11):
        for a in range(u):
            for b in range(u):
                for m in range(u):check(u,m,a,b)
    print('all small residue tests',sum(i**3 for i in range(1,11)))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(450,'CompletedHyperbolas')
