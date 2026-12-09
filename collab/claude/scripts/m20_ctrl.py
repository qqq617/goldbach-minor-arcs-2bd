import numpy as np, math, sys
from sympy import factorint, primerange
def sieve(N):
    isp=np.ones(N,bool); isp[:2]=False
    for p in range(2,int(N**.5)+1):
        if isp[p]: isp[p*p::p]=False
    return isp
def kinds(e,A):
    f=factorint(e)
    if math.gcd(e,A)>1: return None
    if list(f.values())==[1]: return ('P',e)
    if sorted(f.values())==[1,1] and len(f)==2:
        q=min(f)
        if math.log(q)/math.log(e)>0.2689: return ('S',q)
    return None
def R_T(A,E,Q,rule):
    es=np.arange(E+1,2*E+1); al=np.zeros(len(es))
    for i,e in enumerate(es):
        k=kinds(int(e),A)
        if k: al[i]=rule(int(e),k)
    P=al[al>0].sum(); N=-al[al<0].sum(); al[al<0]*=P/N
    beta=sieve(A//E+2).astype(float)
    for p in factorint(A): beta[::p]=0
    f=np.zeros(A+1)
    for e,a_ in zip(es,al):
        if a_: n=np.arange(1,A//e+1); f[e*n]+=a_*beta[n]
    ps=np.array(list(primerange(Q+1,2*Q+1))); lo,hi=A//3,2*A//3; R=T=0.0
    for a in ps:
        for b in ps:
            if a==b: continue
            h=np.arange(max(-(-(A-hi)//a),-(-(A-hi)//b),1),min((A-lo)//a,(A-lo)//b)+1)
            x=f[A-a*h]; y=f[A-b*h]; R+=x@y; T+=np.abs(x)@np.abs(y)
    return R/T
E=5000
rules={
 'P mod4 split':lambda e,k: (1 if e%4==1 else -1) if k[0]=='P' else 0,
 'P half split':lambda e,k: (1 if e<=1.5*E else -1) if k[0]=='P' else 0,
 'S q-mod4 split':lambda e,k: (1 if k[1]%4==1 else -1) if k[0]=='S' else 0,
 'P vs S (060)':lambda e,k: 1 if k[0]=='P' else -1,
}
for name,r in rules.items():
    print(name, ' '.join('%+.4f'%R_T(A,E,300,r) for A in [60001994,60003988,60005982]),flush=True)
