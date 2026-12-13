"""Check the common-prime completion and the short-prime exponents in 461."""
from math import gcd
from fractions import Fraction as Q
from check_450 import remainder, cyclo
from check_460 import vertices


def costs(pt):
    x,p,e,g=pt
    q=p+e
    theta=Q(7,64)
    f=x-e
    a=3*x+q-1
    h=x+p+q-1
    base=a+theta+theta*(f-g)-x/2
    return (base-x+(h-x)/2,base+g-2*x+h/2,q+x-1,h-2*x,e-x)


def finite():
    pts=vertices()
    tops=[max(row) for row in zip(*(costs(v) for v in pts))]
    print('vertices',len(pts),'maxima',*[float(z) for z in tops])
    assert len(pts)==16
    assert all(a<=Q(b) for a,b in zip(tops,('-.069','-.0677','-.291','-.0803','-.0803')))
    tests=rec=shifts=live=0
    for p in (2,3,5,7):
        for b in range(1,11):
            c=p*p*b
            delta=p*b
            for x in range(1,c):
                if gcd(x,c)>1: continue
                y=pow(x,-1,c)
                z=(x*y-1)//c
                assert (x+delta)*(y-delta*y*y)==1+c*(z-delta*y*z-b*y*y)
                assert pow(x+delta,-1,c)==(y-delta*y*y)%c
                shifts+=1
            for a in (0,p,-p,p*p,2*p*b):
                for j in (1,-1,2,3,4,p,-p,p+1,2*p,5*p+1):
                    values=[0]*c
                    for x in range(1,c):
                        if gcd(x,c)==1:
                            values[(a*pow(x,-1,c)+j*x)%c]+=1
                    nz=any(remainder(values,cyclo(c))[1])
                    assert not nz or j%p==0
                    live+=int(nz)
                    tests+=1
            for d in range(1,146):
                if gcd(d,c)==1:
                    assert (d*pow(d,-1,c)+c*pow(c,-1,d)-1)%(d*c)==0
                    rec+=1
    assert 0<live<tests
    print('inverse shifts',shifts,'reciprocity',rec,'complete sums',tests,'nonzero',live)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(461,'CommonPrimeCompletion')
