"""Two completions. Use the exactly periodized, bandlimited weights."""
from itertools import product
from math import gcd, pi, ceil, floor
from cmath import exp


def e(x):
    return exp(2j*pi*x)


def band(x):
    return max(0.,1-abs(x))**2


def S(a,b,q):
    return sum(e(((a*t+b*pow(t,-1,q))%q)/q) for t in range(q) if gcd(t,q)==1)


def finite():
    count=zero=nonunit=0
    worst=0.
    for A,l,r,s,t in ((42,2,5,11,13),(96,3,5,7,11),(14,2,9,5,11),(65,3,7,5,13)):
        Q=s*t
        p=l*r
        D=p*.63
        B=4.5*p
        y=pow(p,-1,Q)
        z=pow(Q,-1,p)
        for i,k in product((0,1,-3,s,-t,Q//3),(-3,2,1)):
            # k here is a general integer, independent of the prime-column hats.
            if 4*abs(k)>Q:
                continue
            J=list(range(ceil(-p/D-i*r/Q),floor(p/D-i*r/Q)+1))
            before=0j
            for d in range(p):
                if gcd(d,p)>1:
                    continue
                b=(A*pow(d,-1,p))%p
                U=D/p*sum(band(D*(j+i*r/Q)/p)*e((j*d%p)/p) for j in J)
                T=B/p*sum(band(B*(h+k/Q)/p)*e((h*b%p)/p) for h in range(-3,4))
                before+=e((((i*r*d+k*b)*z)%p)/p)*U*T
            before*=S(i*r*y,A*k*y,Q)
            after=sum(band(D*(i*r+j*Q)/(p*Q))*S(i*r+j*Q,A*k,p*Q) for j in J)
            after*=D*B/(p*p)*band(B*k/(p*Q))
            worst=max(worst,abs(before-after))
            for j in J:
                a=i*r+j*Q
                K=S(i*r*y,A*k*y,Q)*S(a*z,A*k*z,p)
                assert abs(K-S(a,A*k,p*Q))<1.e-9
                count+=1
                zero+=a==0
                nonunit+=gcd(a,p*Q)>1
    assert worst<1.e-8 and nonunit>zero>0
    print('CRT tests, zero, nonunits and completion error',count,zero,nonunit,worst)
    distinct=0
    for Q,r,F in ((143,5,7),(77,5,4),(55,9,5)):
        seen=set()
        for i,j in product(range(-(Q//F),Q//F+1),range(-r,r+1)):
            assert i*r+j*Q not in seen
            seen.add(i*r+j*Q)
            distinct+=1
    print('distinct frequency labels',distinct)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(546,'CompletingBothDeterminantVariables')
