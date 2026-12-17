from fractions import Fraction as F
from itertools import product
from math import gcd

def mat(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))

def det(A):
    return A[0][0]*A[1][1]-A[1][0]*A[0][1]

def inv(A):
    d=det(A)
    return ((F(A[1][1],d),-F(A[0][1],d)),(-F(A[1][0],d),F(A[0][0],d)))

checks=0
D=5*11
for c,dk in product((2,3,4,8,9,12,16,18,25,32),(1,2,3,17)):
    B=7*13*dk
    if gcd(c,D*B)>1:
        continue
    R=D*c*c
    q=R*B
    Ri=pow(R,-1,B)
    Bi=(1-R*Ri)//B
    W=((R,-Bi),(q,R*Ri))
    Wi=inv(W)
    assert det(W)==R
    # Matrices in the unramified determinant-l double coset, with
    # upper-left unit and lower-left a multiple of q.
    for l,E,G,a in product((1,2,3,4,5,6,7,11,19,23),(-4,0,3),(-3,0,2),
                            (-11,-7,-2,1,2,3,5,7,11)):
        if gcd(l*a,q)>1:
            continue
        # Build by translating diag(a,d) where a | l and by left/right
        # parabolics. Include signed odd powers and both true modulus fronts.
        if l%a:
            continue
        d=l//a
        gamma=mat(mat(((1,0),(q*G,1)),((a,0),(0,d))),((1,E),(0,1)))
        X=mat(mat(W,gamma),Wi)
        assert det(X)==l
        assert all(F(x).denominator==1 for row in X for x in row)
        assert X[1][0]%q==0
        assert (X[0][0]-gamma[1][1])%c==0 and (X[1][1]-gamma[0][0])%c==0
        assert (gamma[0][0]*X[0][0]-l)%c==0
        checks+=1

corners=[]
for V,T,H in ((0,326700,-1),(0,393000,6000),(205000,443100,-1),(270000,443100,6000)):
    mx=-10**9
    for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in
                                    (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-pi-eta+s
        h=s if H<0 else H
        assert 0<h<T
        for g in (f-1000,f):
            for v,z,t,ch in product((0,V or g+2*s),(0,g),(0,h,T),(0,2000)):
                u=T-t
                beta=v-g-2*s
                C=min(t,h+max(0,t-2*s))
                K=(128*z+64*(5*s-1000000+ch+beta+C)
                   +32*max(0,2*v+2*t-8*s-3*z)
                   +32*max(0,1000000-ch+u-8*s-z)
                   +14*max(0,1000000-ch-beta-t-5*s-z))
                mx=max(mx,K)
    corners.append(mx)
assert corners==[-442464,-1021984,-683872,-1429152]
assert [x+381952 for x in corners]==[-60512,-640032,-301920,-1047200]
assert checks
print(checks,corners)
