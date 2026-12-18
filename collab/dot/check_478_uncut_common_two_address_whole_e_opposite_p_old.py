#!/usr/bin/env python3
"""Check literal old gauges, inverse Gram slots and native #478 corners."""
from fractions import Fraction as F
from itertools import permutations, product


def matmul(x, y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)


def adj(x):
    a,b,c,d=x
    return (d,-b,-c,a)


def det(x):
    a,b,c,d=x
    return a*d-b*c


def numer_W(Q,D,a,c):
    C=Q//D
    d=pow(D*a,-1,C*c) if C*c>1 else 1
    b=(D*a*d-1)//(C*c)
    assert D*a*d-C*b*c==1
    z=(D*a,b,Q*c,D*d)
    assert det(z)==D
    return z


def in_G(z,Q,den=1):
    assert det(z)==den*den
    return all(t%den==0 for t in z) and z[2]%(den*Q)==0


def equivalent(x,y,Q,D):
    return in_G(matmul(x,adj(y)),Q,D)


gauge_cases=0
for p,H,s,t in permutations([5,7,11,13,17],4):
    q0=H*s*t
    L=p*q0
    D=p*H
    for a,c in product([1,-1,2,-2],[1,2,3,4,6]):
        if __import__('math').gcd(p*a,q0*c)>1:
            continue
        z=numer_W(L,p,a,c)
        pa,b,Lc,pd=z
        assert in_G((pa//p,b,Lc//p,pd),q0) # W_p A_p^{-1}
        assert in_G((pa,b,Lc//p,pd//p),q0) # A_p W_p
        for A,C in product([1,-1,2],[1,3,4]):
            if __import__('math').gcd(H*A,(L//H)*C)>1:
                continue
            u=numer_W(L,H,A,C)
            base=numer_W(q0,H,1,1)
            a1,b1,c1,d1=u
            u2=(a1,p*b1,c1//p,d1)
            assert equivalent(u,base,q0,H)
            assert equivalent(u2,base,q0,H)
            assert equivalent(matmul(z,u),numer_W(L,D,1,1),L,D)
            gauge_cases+=1

gram_cases=0
for p in [5,7,13,101]:
    for x in [F(-3,2), F(-1,3), F(0), F(1,3), F(5,2)]:
        # x is the entire raw off-diagonal sqrt(p) * lambda_f(p).
        G=(p+1,x,x,p+1)
        Ginv=tuple(F(g,det(G)) for g in adj(G))
        assert matmul(G,Ginv)==(1,0,0,1)
        for u,v in product([F(-4,3),F(0),F(2,5)],repeat=2):
            assert matmul(matmul((u,0,0,0),Ginv),(0,0,v,0))[0] == -u*v*x/det(G)
            assert matmul(matmul((u,0,0,0),Ginv),(v,0,0,0))[0] == u*v*(p+1)/det(G)
            gram_cases+=1

# Both spectral weights stay unchanged; only normalized Fourier index changes.
for p,n,k in product([5,7,13],[1,2,10],[2,4,12]):
    maass_square=F(abs(p*n),abs(n))
    holo_square=F(p**k*n**(k-1),(p*n)**(k-1))
    assert maass_square==holo_square==p

corners=[]
for sigma,g,chi,d in product([147645,147655],[27200,28250],[0,2000],[0,3100]):
    assert 500000-3*sigma>0 and g+2*sigma>0
    J=F(1000000-chi+g-sigma,2)
    rel=3*sigma-J-d-F(89,64)*sigma+F(500000-3*sigma,2)+F(g+2*sigma,2)
    assert rel==F(103,64)*sigma-250000+F(chi,2)-d
    native=F(rel,2)+1492
    assert native<0 and (128*native).denominator==1
    corners.append((chi,128*native))
assert max(val for _,val in corners)==-536559
assert max(val for chi,val in corners if not chi)==-600559
print(gauge_cases, "exact old-gauge checks;",gram_cases,"inverse-Gram slot checks")
print(len(corners),"corners;",max(val for _,val in corners),"-600559 over 128000000")
