from itertools import product
from fractions import Fraction
from math import gcd
from collections import Counter

def points(d, G):
    return [(g, u) for g in range(G, 2*G)
            for u in range(d//2, 2*d) if (u-d)%g==0]

rep=0; mod=0
for d,G,s,t in [(19,3,29,31),(29,5,41,43),(43,4,53,59)]:
    B=s*t
    U=points(d,G)
    E=Counter()
    for (g1,u1),(g2,u2) in product(U,repeat=2):
        f=Fraction(g1,u1)+Fraction(g2,u2);a=u1//gcd(u1,u2);b=u2//gcd(u1,u2)
        k,v=f.numerator,f.denominator
        assert v%(a*b)==0
        rho=v//(a*b)
        assert gcd(rho*a*a,g1)==1
        assert (rho*a*a*g2-k*d)%g1==0
        h=(g1*b+g2*a)//k
        assert (g1*b+g2*a)%k==0 and rho*h*a==u1 and rho*h*b==u2
        key=(f,a,b,g1,g2%g1)
        E[key]+=1
        rep+=1
    for x,y,z,w in product(U[:9],repeat=4):
        g1,u1=x;g2,u2=y;g3,u3=z;g4,u4=w
        if gcd(u1*u2*u3*u4,B)>1:continue
        D=g1*u2*u3*u4+g2*u1*u3*u4-g3*u1*u2*u4-g4*u1*u2*u3
        residue=(g1*pow(u1,-1,B)+g2*pow(u2,-1,B)-g3*pow(u3,-1,B)-g4*pow(u4,-1,B))%B
        assert (residue==0)==(D%B==0)
        mod+=1
print('Representation recovery:',rep,'Modular divisor equivalence:',mod)
