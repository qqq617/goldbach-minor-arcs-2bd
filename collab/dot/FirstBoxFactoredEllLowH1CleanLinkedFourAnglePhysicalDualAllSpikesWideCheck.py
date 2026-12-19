"""Signed projector, exact q-B split and margins on the genuine wide dual all-spike."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

q=11
p=(13,17,19)
P=prod(p)
Q=q*P
Z=7
A=31
checks=zero_orth=qunit=qnonunit=0

def same_phase(x,y):
    assert (x-y).denominator==1

def check_proj(d,V,lhs,parts,num,left):
    global checks,zero_orth
    C=d*abs(V)
    # parts is a tuple of signed (numerator,pole) rational pieces.
    res=sum(j*pow(r,-1,C) for j,r in parts)%C
    assert res== lhs*pow(prod(r for j,r in parts),-1,C)%C
    # This condition is exactly the finite orthogonality projector.
    assert (res%abs(V)==0)==(lhs%abs(V)==0)
    if lhs%abs(V)==0:
        for ell in (0,1,abs(V)-1):
            alpha=(1 if V>0 else -1)*num+d*ell
            assert alpha%d!=0
            same_phase(left,F(alpha*res,C))
            checks+=1
    else:
        assert res%abs(V)!=0
        zero_orth+=1

for d,nu,js in product((8,9,25,32),(-3,-2,-1,1,2,3),product((-2,-1,1,2),repeat=3)):
    R=sum((P//r)*j for j,r in zip(js,p))
    for V,k in product((-59,-23,-5,5,23,59),(-3,-1,1,3)):
        D=q*R+k*P
        if gcd(abs(V),Q)!=1:
            continue
        assert (D%q==0)==(k%q==0) and gcd(D,P)==1
        L=F(A*nu*(D//V)*pow(Z*Q,-1,d),d) if D%V==0 else None
        check_proj(d,V,D,((k,q),*zip(js,p)),A*nu*pow(Z,-1,d),L)
        qunit+=1
    for W,k1 in product((-23,-5,-1,1,5,23),(-2,-1,0,1,2)):
        V=q*W
        D1=R+k1*P
        if gcd(abs(V),P)!=1:
            continue
        parts=((k1,1),*zip(js,p))
        assert gcd(D1,P)==1
        keep=int(D1%W==0)-int(D1%V==0)
        assert keep==int(D1%W==0 and (D1//W)%q!=0)
        L=F(A*nu*(D1//W)*pow(Z*q*P,-1,d),d) if D1%W==0 else None
        check_proj(d,W,D1,parts,A*nu*pow(Z*q,-1,d),L)
        L2=F(A*nu*(D1//V)*pow(Z*P,-1,d),d) if D1%V==0 else None
        check_proj(d,V,D1,parts,A*nu*pow(Z,-1,d),L2)
        if L2 is not None:
            same_phase(L,L2)
        qnonunit+=1

mx=(F('.0085')+F('.300185')/2-F('.1698'))/2
assert mx==F('-.00560375') and mx<F('-.0054')
assert qunit>0 and qnonunit>0 and checks>0 and zero_orth>0
print(qunit,qnonunit,checks,zero_orth,mx)
