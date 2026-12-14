"""Missing slope, average of a diagonal and the two volume factors."""
from cmath import exp
from fractions import Fraction as Q
from math import gcd, pi
from itertools import product


def finite():
    dense=poles=0
    for A,d,n in product((28,45,60,97),(3,5,11),(-4,-1,1,7)):
        if gcd(d,n*A)>1:
            continue
        a=-A*pow(n,-1,d)%d
        b=(A+a*n)//d
        for s in (7,11,13,17,19):
            if gcd(s,A*d)>1:
                continue
            a0=n*pow(d,-1,s)%s
            w={-2:2-1j,-1:1+2j,1:3-1j,2:2j}
            B=[]
            for t in range(s):
                B.append(abs(sum(y*exp(-2j*pi*t*h/s) for h,y in w.items()))**2)
            H=sum(abs(y)**2 for y in w.values())
            for g in range(-21,22):
                if not g:
                    continue
                row=[]
                for m in range(s):
                    c,x=m*d+g*a,m*n+g*b
                    if c%s:
                        row.append(x*pow(c,-1,s)%s)
                if g%s==0:
                    assert row==[a0]*(s-1)
                    poles+=1
                else:
                    assert sorted(row)==[i for i in range(s) if i!=a0]
                    assert abs(sum(B[t] for t in row)/s-H+B[a0]/s)<1e-10
                    dense+=1
            assert (1-Q(1,s))/(1-Q(1,s*s))==Q(s,s+1)
            assert abs((s*(H-B[a0]/s)+B[a0])/(s+1)-s*H/(s+1))<1e-10
    print('complete slopes, singular rows',dense,poles)
    count=0
    for N,s,F,V,T in product((7,10,21),(11,17,31),(2,5),(5,6),(14,35,100)):
        C=N*s
        A=Q(N**2*s*V,F)
        D=A*s**2/(C*V)
        assert C/D*(D**2*V/A)==s**2
        assert Q(C,T)*(T*N*V/A*s**2+Q(T,N)*s)==(1+F)*s**2
        count+=1
    print('volume identities',count)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(537,'DiagonalOnTheTwoLatticeScales')
