import numpy as np, math, sys, time
from sympy import factorint, primerange
ROUGH=2
MATCH=True
GAM=float(sys.argv[1])
BAL=True
def sieve_om(N):
    om=np.zeros(N,np.int8); sqf=np.ones(N,bool); small=np.zeros(N,bool); isp=np.ones(N,bool); isp[:2]=False
    for p in range(2,N):
        if isp[p]:
            if p*p<N: isp[p*p::p]=False; sqf[p*p::p*p]=False
            om[p::p]+=1
            if p<ROUGH: small[p::p]=True
    return om,sqf,small
def alpha(E,kind,rng,block,A):
    es=np.arange(E+1,2*E+1); al=np.zeros(len(es))
    for i,e in enumerate(es):
        f=factorint(int(e))
        if min(f)<ROUGH or math.gcd(int(e),A)>1: continue
        om=sum(f.values())
        if om==1: al[i]=1.0
        elif om==2 and len(f)==2:
            r=min(f)
            if MATCH:
                if math.log(r)/math.log(e)>GAM: al[i]=-1.0
            else: al[i]=-1.0
    for s in (range(0,len(es),block) if not MATCH else []):          # local balance in blocks
        seg=al[s:s+block]; P=(seg>0).sum(); Nn=(seg<0).sum()
        if Nn==0 or P==0: seg[:]=0
        else: seg[seg<0]*=P/Nn
    if BAL:
        P=al[al>0].sum(); Nn=-al[al<0].sum()
        if P>0 and Nn>0: al[al<0]*=P/Nn
    if kind=='random':
        m=al!=0; al[m]=rng.choice([-1.0,1.0],m.sum())
    elif kind=='abs': al=np.abs(al)
    return es,al
def run(A,E,Q,bk,ak,seed,block,cache):
    rng=np.random.default_rng(seed)
    es,al=alpha(E,ak,rng,block,A)
    Nb=A//E+2
    if (bk,Nb) not in cache:
        om,sqf,small=sieve_om(Nb)
        cache[(bk,Nb)]=((om==1)&~small).astype(float) if bk=='prime' else ((om==2)&sqf&~small).astype(float)
    beta=cache[(bk,Nb)].copy()
    for p,_ in factorint(A).items():
        beta[::p]=0
    f=np.zeros(A+1)
    for e,a_ in zip(es,al):
        if a_: n=np.arange(1,A//e+1); f[e*n]+=a_*beta[n]
    ps=np.array(list(primerange(Q+1,2*Q+1))); lo,hi=A//3,2*A//3
    R=T=0.0
    for a in ps:
        for b in ps:
            if a==b: continue
            h=np.arange(max(-(-(A-hi)//a),-(-(A-hi)//b),1),min((A-lo)//a,(A-lo)//b)+1)
            x=f[A-a*h]; y=f[A-b*h]; R+=x@y; T+=np.abs(x)@np.abs(y)
    return R/T if T else float('nan')

def decomp(A,E,Q,bk):
    rng=np.random.default_rng(0)
    es,al=alpha(E,'struct',rng,E//10,A)
    Nb=A//E+2
    om,sqf,small=sieve_om(Nb)
    beta=((om==1)&~small).astype(float) if bk=='prime' else ((om==2)&sqf&~small).astype(float)
    for p,_ in factorint(A).items(): beta[::p]=0
    fP=np.zeros(A+1); fS=np.zeros(A+1)
    for e,a_ in zip(es,al):
        if a_:
            n=np.arange(1,A//e+1)
            (fP if a_>0 else fS)[e*n]+=abs(a_)*beta[n]
    ps=np.array(list(primerange(Q+1,2*Q+1))); lo,hi=A//3,2*A//3
    PP=PS=SP=SS=0.0
    for a in ps:
        for b in ps:
            if a==b: continue
            h=np.arange(max(-(-(A-hi)//a),-(-(A-hi)//b),1),min((A-lo)//a,(A-lo)//b)+1)
            xp,xs,yp,ys=fP[A-a*h],fS[A-a*h],fP[A-b*h],fS[A-b*h]
            PP+=xp@yp; SS+=xs@ys; PS+=xp@ys; SP+=xs@yp
    mP=fP[lo:hi].sum(); mS=fS[lo:hi].sum()
    return PP,SS,PS,SP,mP,mS
for A in [60001994,60003988,60005982]:
    PP,SS,PS,SP,mP,mS=decomp(A,5000,300,'prime')
    print(A,'mass ratio S/P %.4f'%(mS/mP),' PP %.4g SS %.4g PS %.4g SP %.4g'%(PP,SS,PS,SP),' PS/sqrt(PP*SS) %.4f SP/sqrt %.4f SS/PP %.4f'%(PS/(PP*SS)**.5,SP/(PP*SS)**.5,SS/PP),flush=True)
