"""Products of the two frequencies, signed sparse filters, and rational corners."""
from fractions import Fraction as Q
from math import gcd,pi
from cmath import exp
from itertools import product
from collections import Counter


def e(x):
    return exp(2j*pi*x)


def finite():
    err=0.
    nrow=ndiff=0
    for c,r,g in product((55,65,85),(5,11,13,17),range(2,8)):
        if c%r or gcd(g,c)>1:
            continue
        sset=[s for s in (7,11,13,17,19) if c%s]
        A=24
        b=pow(r,-1,g)
        hh=(-2,-1,1,2)
        wt={(s,h):e((s+3*h)/41) for s in sset for h in hh}
        units=[y for y in range(c) if gcd(y,c)==1]
        z={y:sum(w*e((A*h*pow(y*s,-1,c)%c)/c) for (s,h),w in wt.items())
           for y in units}
        diff={y:abs(z[y])**2-sum(abs(sum(wt[s,h]*e((A*h*pow(y*s,-1,c)%c)/c)
                for h in hh))**2 for s in sset) for y in units}
        M=11
        row=[]
        for i in range(g):
            row.append(sum(diff[y]*abs(sum(e(j*(i/g+y/c)) for j in range(M)))**2/M
                        for y in units))
        v=sum(row[i]*e(j*(b-i)/g)/g for i in range(g)
              for j in range(g) if g//gcd(j,g)>2)
        a0=Counter()
        for (s,h),w in wt.items():
            for (t,m),u in wt.items():
                if s==t:
                    continue
                k=h*t-m*s
                assert k!=0
                a0[A*k*pow(s*t,-1,c)%c]+=w*u.conjugate()
                ndiff+=1
        check=sum((1-abs(j)/M)*e((j*b%g)/g)*
              sum(a*e(((k*pow(y,-1,c)+j*y)%c)/c) for k,a in a0.items() for y in units)
              for j in range(1-M,M) if g//gcd(j,g)>2)
        err=max(err,abs(v-check))
        nrow+=1
    assert err<1.e-8
    print('rows, nonzero differences, error',nrow,ndiff,err)
    numbers=(31,37,41,43,47,53,59,61)
    ds=Counter()
    for s,t in product(numbers,repeat=2):
        if s==t:
            continue
        seen=set()
        for a,b in product([i for i in range(-12,13) if i],repeat=2):
            k=a*t-b*s
            assert k not in seen and k
            seen.add(k)
            ds[k]+=1
    mx=max(ds.values())
    assert mx<=24*len(numbers)
    print('pair representations, different k, maximum',sum(ds.values()),len(ds),mx)
    valid=0
    for n,s,q in product((409900,410100),(199815,200060),(562400,562500)):
        f=n+s-q
        h=n+s+q-1000000
        assert 74000+h-f-s<=-370
        for x in list(range(0,f+1,2500))+[f]:
            for y in (0,1,71000,162000,162000-Q(57*x,25),2*s+h+f-x):
                if y<0 or Q(57*x,25)+y<162000:
                    continue
                assert x+y>=71000 and f+h-s-x-y<0
                E=h+Q(3*s,2)-n-Q(57*x+25*y,64)
                assert E<=-Q(1725,4)
                valid+=1
    print('cutoff tests',valid)
    assert 47500+400000+172500-162000==458000


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(553,'ProductOfTheTwoRemainingFrequencies')
