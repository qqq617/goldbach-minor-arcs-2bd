"""Tests for the varying residue classes in 431."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def maps():
    trials=0
    for a,b in [(5,7),(7,11),(11,13)]:
        for m,l,x,Y in product(range(1,7),repeat=4):
            A=m*x+l*Y
            if gcd(A*l,a*b)!=1:
                continue
            sets={}
            for p in [a,b]:
                for k in range(p):
                    row=[z for z in range(p) if (Y-m*k-(x+l*k)*z)%p==0]
                    assert len(row)==int((x+l*k)%p!=0)
                img={}
                for z in range(p):
                    ks=[k for k in range(p) if ((m+l*z)*k-Y+x*z)%p==0]
                    assert len(ks)==int((m+l*z)%p!=0)
                    if ks:
                        img[z]=ks[0]
                assert len(set(img.values()))==p-1
                sets[p]=set(list(img.values())[::2])
            t=sum(k%a in sets[a] and k%b in sets[b] for k in range(a*b))
            assert t==len(sets[a])*len(sets[b])
            trials+=1
    print("paired maps",trials)


def phases():
    tests=mixed=0
    for l,a,u,v in [(2,3,5,7),(3,5,7,11),(5,7,2,3),(3,3,5,7)]:
        L=l*a
        for A,y,g in product([1,13,17],range(1,23),range(1,9)):
            x=y+L*g
            c=x*v
            if gcd(x*y,L)>1 or gcd(y*u,c)>1 or gcd(x,v)>1:
                continue
            i=pow(y*u,-1,c)
            m=(A*(1+L*g*u*i))//x
            for z in [0,1,2,4,-3]:
                t=-z*pow(u*v,-1,a)%a
                M=m+l*u*v*t
                for w,p in [(x,u),(y,v)]:
                    assert ((M+l*z)*w-A)%L==0
                    assert (M*w-A)%p==0
                for j in [1,-1,3,-a]:
                    B=F(A*j,x*L*u*v)+F(A*g*j*i,c)-F(z*j*pow(u*v,-1,a),a)
                    assert (F(j*M,L*u*v)-B).denominator==1
                    tests+=1
                for T in [1,v]:
                    base=A*pow(x*T,-1,L*u)%(L*u)
                    t=-z*pow(T*u,-1,a)%a
                    n=base+l*u*t
                    assert ((T*n+l*z)*x-A)%L==0
                    assert (T*n*x-A)%u==0
                    for j in [1,-1,3,-a]:
                        B=F(A*j,x*T*L*u)-F(A*j*pow(L*u,-1,x*T),x*T)-F(z*j*pow(T*u,-1,a),a)
                        assert (F(j*n,L*u)-B).denominator==1
                        mixed+=1
    print("true products",tests,"mixed",mixed)


def finite():
    maps()
    phases()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(431,'MovingCofactor')
