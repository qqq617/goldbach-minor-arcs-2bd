"""Signed residue transfer. Small complete sums and exact scale inequalities."""
from fractions import Fraction as Q
from math import gcd,lcm
from itertools import product

theta=Q(7,64)


def finite():
    count=cancel=lift=0
    for a,s,c in product([3,5,7],[11,13,17],range(2,58)):
        if gcd(c,a*s)!=1:continue
        u=pow(s,-1,a)
        for d in range(1,256):
            if (d*s-c)%a:continue
            y=(d-c*u)//a
            assert d==c*u+a*y
            assert gcd(d,c)==gcd(y,c)
            count+=1
            if gcd(d,c)!=1:continue
            assert (a*pow(d*s,-1,c)-pow(y*s,-1,c))%c==0
            cancel+=1
    # Add the new positions first. Compare the exact residue multisets
    # on a complete period in y to the ones on the Kloosterman side.
    from collections import Counter
    for a,s,t,c in product([3,5,7],[11,13],[17,19],range(2,60)):
        if (s-t)%a or gcd(c,s*t)!=1:continue
        u=pow(s,-1,a)
        for j in range(-3,4):
            B=31*(2*t-3*s)
            lc=lcm(a*c,c)
            geom=Counter((j*(c*u+a*y)+a*B*pow(y*s*t,-1,c))%lc
                         for y in range(c) if gcd(y,c)==1)
            freq=Counter((j*u*c+a*(j*y+B*pow(s*t,-1,c)*pow(y,-1,c)))%lc
                         for y in range(c) if gcd(y,c)==1)
            assert geom==freq
            lift+=int(c%a==0)
    print('residue classes',count,'cancellations',cancel,'extra positions',lift)
    cases=0
    for s,f,j in product((Q('.27'),Q('.31')),(Q(0),Q('.045')),(2,3)):
        h=j*s/5
        r=s-h
        a=2*s/35
        assert a<Q('.06')*s and a+(1+f)/2-2*s<=Q('-.002')
        assert a+2*theta*(s+h)-h<Q('-.009')
        assert f+theta+h/2-s<=Q('-.034') and 2*f+h-s<=Q('-.018')
        assert 2*h<Q('.38') and f+h<s
        assert 2*theta*s-(1-2*theta)*r<Q('-.025')
        assert 3*a-(1-2*theta)*r<Q('-.038')
        for z in range(11):
            v=h*z/10
            for k in range(11):
                T=(s+a)*k/10
                b=max(0,T-s)+max(0,a+T-s)
                cost=-r-2*v+2*theta*(s+r+v-T)+b
                assert cost<Q('-.025')
                cases+=1
    print('short dual costs',cases)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(473,'SignedResidueTransfer')
