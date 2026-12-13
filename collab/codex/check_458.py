"""Rank-one progressions and the cost of a longer dual column (note 458)."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def finite():
    choices=changed=0
    for K,H in product((2,4,8,16,32,64),repeat=2):
        for h,e,g,d in product(range(1,8),range(1,8),range(1,6),range(1,6)):
            m=h*e//gcd(h,e)
            l=g*d
            if m>K or l>H:continue
            if K*l>=H*m:
                L,J,u,v=K,H,m,l
            else:
                L,J,u,v=H,K,l,m
            choices+=1
            changed+=int((K>=H)!=(K*l>=H*m))
            assert L*v>=J*u
            assert (L*v)**2>=K*H*m*l
            assert m*l>=g*h
            for a,p in [(2,17),(5,16),(1,24)]:
                assert gcd(p,a*u*v)<=a*u*v
    assert changed>0
    print('progressions',choices,'switches',changed)

    hits=zero=0
    for p,k,v,R in ((29,1,5,5),(37,-2,8,6),(35,5,8,5),(48,6,5,7)):
        X=v*R
        for m,l,L,J in product(range(1,8),range(1,5),(7,12,21,36),(5,9,16)):
            if m*J>l*L:continue
            for j in range(l,J+1,l):
                zlabels=set()
                for r in range(-R,R+1):
                    if gcd(v*r,p)>1:continue
                    a=k*m*j*pow(v*r,-1,p)%p
                    if 2*a>p:a-=p
                    if abs(a)*L>p*m:continue
                    z,rem=divmod(a*v*r-k*m*j,p)
                    assert rem==0 and abs((z*p+k*m*j)*L)<=X*m*p
                    if not (z*p+k*m*j):
                        zero+=1
                        assert (k*m*j)%p==0
                    else:
                        assert (z*p+k*m*j)%(v*r)==0
                    hits+=1
                    zlabels.add(z)
                assert len(zlabels)<=1+2*X*m//L
    assert hits>zero>0
    print('rounded hits',hits,'zeros',zero)

    checked=0
    for g,h,R,X,T in product(range(1,12),range(1,20),range(1,6),range(1,7),(16,125,256)):
        assert Q(1,g*R*h*h)+Q(X*X*g*h,g*R*h*h*T)==Q(1,g*R*h*h)+Q(X*X,R*h*T)
        checked+=1
    print('rank-one weights',checked)
    cnt=large=0
    for N in (6,10,18,28):
        S=N*N
        for R in range(1,N+1):
            for v in range(1,N*N//R+1):
                X=R*v
                for G in (1,R):
                    for Y in (1,X):
                        P=Q(S,G)
                        T=S*Y
                        assert Q(Y,v*R)*(1+Q(X**2,T))<=2
                        assert Q(Y**2*X**2*R**2,v*v*T)/P==Q(R**4*Y*G,S**2)
                        assert Q(Y**2*X**2,v*v*S)/P<=Q(R**2*X**2*G,S**2)
                        assert Q(Y,v*N)<=1
                        cnt+=1
                        large+=int(X>N)
    print('lengths',cnt,'above square root',large)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(458,'LongProgression')
