from fractions import Fraction as F
from math import gcd
import random
random.seed(1)
def inv(x,m): return pow(x,-1,m) if m>1 else 0
ok=bad=0
for _ in range(200000):
    C=random.randint(1,9); l1=random.randint(1,15); l2=random.randint(1,15)
    n1=random.randint(1,25); n2=random.randint(1,25); a=random.choice([-7,-3,-1,1,2,5,11,97])
    D=gcd(l1,l2); r1=l1//D; r2=l2//D; G=C*D; Q=G*r1*r2
    if gcd(a,Q)!=1 or gcd(n1,G*r1)!=1 or gcd(n2,G*r2)!=1: continue
    if (n1-n2)%G!=0 or n1==n2: continue
    if gcd(G,r2)!=1 or gcd(n1,n2)!=1: continue
    # find B mod Q with B*n1=a (G r1), B*n2=a (G r2)
    sols=[B for B in range(Q) if (B*n1-a)%(G*r1)==0 and (B*n2-a)%(G*r2)==0]
    if len(sols)!=1: bad+=1; continue
    B=sols[0]; k=(n1-n2)//G
    lhs=F(B,Q)%1
    rhs=(F(a,Q*n1)+F(a*k*inv(n2*r1,n1*r2),n1*r2))%1
    if lhs==rhs: ok+=1
    else: bad+=1
print('ok',ok,'bad',bad)
