from fractions import Fraction as F
from itertools import product
from math import gcd

r,s,t1,t2=5,7,11,13
D=r*t1
checks=0
for c,k0,J in product((1,2,3,4,8,9,16,18,32),(-4,-3,-1,1,3,4),
                     (-13,-12,-9,-8,-4,-3,-2,-1,1,2,3,4,8,9,12,13)):
    k=c*k0
    Q=s*t2*abs(J)
    if gcd(k,Q)>1 or gcd(D,Q)>1 or gcd(c,r*s*t1*t2)>1:
        continue
    K=pow(k,-1,Q)
    sg=1 if J>0 else -1
    for al in [a for a in range(c) if gcd(a,c)==1][::max(1,c//8)]:
        ga=pow(al*t1*t2,-1,c) if c>1 else 0
        La=(1-ga*al*t1*t2)//c
        a=J+k0*al
        Ae,d,e,delta,b,h=3,2,3,2,3,-4
        Lb=(1-r*s*pow(r*s,-1,delta*e*c))//(delta*e*c)
        for ell,nu in product((-17,-2,1,8,13),(-9,-3,1,4,9)):
            K0=k0*Ae
            th=d*h*b*Lb*t1*t2+ell*La*r*s
            Ts=c*d*h*b*Lb*t1*t2+ell*r*s
            assert gcd(Ts,r*s)==1
            beta=pow(r*s,-1,delta*e*c)
            assert F(Ts,r*s)==ell-F(d*t1*t2*h*b,delta*e)*(beta-F(1,r*s))
            A0=-sg*K0*th*pow(D,-1,Q)
            B0=sg*s*t2*ell*ga*K0
            assert ((A0-B0*K*a)*K+sg*Ae*Ts*pow(D*c*c,-1,Q))%Q==0
            old=(F(K*(B0-nu*a),Q)-F(ell*ga*Ae,c*J)+F(nu*al,c*Q))
            new=F(-sg*nu*pow(k,-1,s*t2),s*t2)
            if c>1:
                new+=F((sg*nu*al*pow(s*t2,-1,c)-ell*ga*Ae)*pow(J,-1,c),c)
            assert (old-new).denominator==1
            checks+=1

groups=0
for c in range(1,41):
    U=[a for a in range(c) if gcd(a,c)==1]
    sq={x*x%c for x in U}
    cosets=[]
    for x in U:
        coset=frozenset(x*y%c for y in sq)
        if coset not in cosets:
            cosets.append(coset)
    ids={x:i for i,t in enumerate(cosets) for x in t}
    chars=[]
    for vals in product((-1,1),repeat=len(cosets)):
        if vals[ids[1%c]]==1 and all(vals[ids[x*y%c]]==vals[ids[x]]*vals[ids[y]]
                                     for x,y in product(U,U)):
            chars.append(vals)
    tally={}
    for al,t in product(U,U):
        u,v=al*t%c,t*pow(al,-1,c)%c
        tally[u,v]=tally.get((u,v),0)+1
    for u,v in product(U,U):
        assert tally.get((u,v),0)==sum(ch[ids[u*v%c]] for ch in chars)
        groups+=1

cusps=0
for c,dk in product((2,3,4,8,9,18,25),(1,2,3,17)):
    if gcd(c,dk*s*t2*D)>1:
        continue
    dp=D*c*c
    b=s*t2*dk
    q=dp*b
    DB=pow(dp,-1,b)
    BB=(1-dp*DB)//b
    for j in range(1,8):
        Q=b*j
        if gcd(Q,dp)>1:
            continue
        for ep in (1,2,3,4,11):
            if gcd(ep,Q)>1: continue
            x=pow(dp*ep,-1,Q)
            y=(dp*x*ep-1)//Q
            a1,b1=dp*DB*x-b*y,BB*x+y
            c1,d1=dp*(DB*Q-b*ep),BB*Q+dp*ep
            assert a1*d1-b1*c1==1 and c1%q==0
            assert a1+b*b1==x and c1+b*d1==Q
            assert (d1-j)%c==0
            assert gcd(b,q//b)==1
            cusps+=1
assert checks and groups and cusps
print(checks,groups,cusps)
