import numpy as np, math, random
from sympy import primerange
random.seed(3)
ok=0; tot=0; gcd_cases=0
for trial in range(40):
    A=random.randrange(200000,400000)*2
    E=random.choice([40,60,80]); Q=random.choice([100,130,160])
    es=list(range(E+1,2*E+1)); al={e:random.choice([-1,0,1]) for e in es}
    Nb=A//E+2; be=[random.choice([-1,0,1,2]) for _ in range(Nb)]
    f=np.zeros(A+1)
    for e in es:
        if al[e]==0: continue
        for n in range(1,A//e+1): f[e*n]+=al[e]*be[n]
    ps=list(primerange(Q+1,2*Q+1)); a,b=random.sample(ps,2)
    lo,hi=A//3,2*A//3
    hs=[h for h in range(1,A//min(a,b)+1) if lo<=A-a*h<=hi and lo<=A-b*h<=hi]
    lhs=sum(f[A-a*h]*f[A-b*h] for h in hs)
    # lattice side: b e n - a r s = (b-a)A, with en, rs in J_A and h=(A-en)/a in hs-range
    rhs=0
    hset=set(hs)
    for e in es:
        if al[e]==0: continue
        for r in es:
            if al[r]==0: continue
            g=math.gcd(b*e,a*r)
            if ((b-a)*A)%g: continue
            if g>1: gcd_cases+=1
            M=a*r//g
            n0=((b-a)*A//g)*pow(b*e//g,-1,M)%M
            n=n0 if n0>0 else M
            while e*n<=hi:
                s,rem=divmod(b*e*n-(b-a)*A,a*r)
                if rem==0 and s>0:
                    h=(A-e*n)//a
                    if (A-e*n)%a==0 and h in hset:
                        rhs+=al[e]*al[r]*be[n]*be[s]
                n+=M
    tot+=1; ok+= abs(lhs-rhs)<1e-9
print('lattice identity checks:',ok,'/',tot,' gcd>1 pairs seen:',gcd_cases)
