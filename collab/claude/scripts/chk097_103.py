# Claude 047: numeric checks for codex 097-103
import math, itertools
from functools import lru_cache
eps=1/16
def margins(n,q,b0,b1,b2):
    S=n+q+8*b0+5*b1+2*b2
    return dict(first=n-q, diag=128-2*n-b1-2*b2, spec1=228-S,
                spec2=256-S-7/16*(n-3*b0-b1+b2), freq=128-b0-b1-b2-1.5*n)
def worst(rowfun, ranges, tgrid, keys):
    best={k:1e9 for k in keys}
    for vals in itertools.product(*ranges):
        for t in tgrid(*vals):
            m=margins(*rowfun(t,*vals))
            for k in keys: best[k]=min(best[k],m[k])
    return best
lin=lambda a,b,k=9:[a+(b-a)*i/(k-1) for i in range(k)]
print('== 098 (units 1/128), perturb 1/16; Q,E,J,N,a0 =56,8,2,54,17')
P=lambda c:(c-eps,c+eps)
R=[P(56),P(8),P(2),P(54),P(17)]
r1=lambda t,Q,E,J,N,a:(N,Q-t,t,J,E)
r2=lambda t,Q,E,J,N,a:(N,Q-t+E,J,t,0)
r3=lambda t,Q,E,J,N,a:(a,E+J,0,t,Q-t)
allk=['first','diag','spec1','spec2','freq']
print(' row1 t in [2+,12]:',{k:round(v,3) for k,v in worst(r1,R,lambda Q,E,J,N,a:lin(Q-N+.01,12),allk[1:]).items()})
print(' row2 t in [12,19]:',{k:round(v,3) for k,v in worst(r2,R,lambda Q,E,J,N,a:lin(12,19),allk).items()})
print(' row3 t in [19,Q/2]:',{k:round(v,3) for k,v in worst(r3,R,lambda Q,E,J,N,a:lin(19,Q/2),allk).items()})
print('== 099: z,e +-1/16, u in [0,1/2]+1/16, a in [19.25,20], x in [36,36.5], n in [55.5,56] (each +-1/16)')
R=[(56-eps,56+eps),(8-eps,8+eps),(0,.5+eps),(19.25-eps,20+eps),(36-eps,36.5+eps),(55.5-eps,56+eps)]
q1=lambda t,z,e,u,a,x,n:(n,z-t,e+u,t,0)
q2=lambda t,z,e,u,a,x,n:(n,z-t+e,t+u,0,0)
q3=lambda t,z,e,u,a,x,n:(a,t,e+u,0,z-t)
q4=lambda t,z,e,u,a,x,n:(x,z-t,0,t,e+u)
print(' row1 (z-n,11]:',{k:round(v,3) for k,v in worst(q1,R,lambda z,e,u,a,x,n:lin(max(z-n,0)+.01,11),allk[1:]).items()})
print(' row2 (11,13.5]:',{k:round(v,3) for k,v in worst(q2,R,lambda z,e,u,a,x,n:lin(11,13.5),allk).items()})
print(' row3 (13.5,a):',{k:round(v,3) for k,v in worst(q3,R,lambda z,e,u,a,x,n:lin(13.5,a-.01),allk[1:]).items()})
print(' row4 (z-x,z/2]:',{k:round(v,3) for k,v in worst(q4,R,lambda z,e,u,a,x,n:lin(z-x+.01,z/2),allk[1:]).items()})
gap=min(a for a in [19.25-eps])-max([56+eps-(36-eps)]) 
print(' uncovered middle [a, z-x] nonempty up to width', round((56+eps)-(36-eps)-(19.25-eps),3),'units (= the (1) second window)')
print(' three large primes: 3(19.25-1/16)=%.4f > 56+1/16'%(3*(19.25-eps)))
l=56+eps+8+eps+.5+eps
print(' two-prime slot: ell=%.4f  diag LHS=%.3f(<128)  spec1 S+28=%.3f(<256)  spec2 extra (7/16)*(8-ell+2*37.1)=%.3f(<28)'%(l,16+l+37.1,28+8+5*l-3*35.9,7/16*(8-(l-37.1)+37.1)))
print('== 100: sum c_i =',[sum((-1)**(i-1)*math.comb(K,i) for i in range(1,K+1)) for K in (2,5,64)],
      ' sum (i-1)c_i =',[sum((i-1)*(-1)**(i-1)*math.comb(K,i) for i in range(1,K+1)) for K in (2,5,64)])
# check (mu*Lambda)(J) = -mu(J)log J on small J
def fac(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def mu(n):
    f=fac(n); return 0 if any(v>1 for v in f.values()) else (-1)**len(f)
def Lam(n):
    f=fac(n); return math.log(list(f)[0]) if len(f)==1 else 0.0
bad=[J for J in range(1,400) if abs(sum(mu(J//d)*Lam(d) for d in range(1,J+1) if J%d==0)+mu(J)*math.log(J))>1e-9]
print(' (mu*Lambda)(J)=-mu(J)logJ fails for J<400:',bad)
print('== 101 exponents')
al,t=1.5,.75
print(' large-omega saving a log a - a + 1 = %.5f'%(al*math.log(al)-al+1))
print(' third branch 1/32+2(t-1)-al*log t = %.5f'%(1/32+2*(t-1)-al*math.log(t)))
print(' min with 1/32 ->', round(min(1/32, al*math.log(al)-al+1, -(1/32+2*(t-1)-al*math.log(t))),5),'>= 1/40')
# optimise over alpha,t to see best available exponent
best=max((min(1/32, a*math.log(a)-a+1, -(1/32+2*(tt-1)-a*math.log(tt))),a,tt) for a in [1+i/100 for i in range(1,200)] for tt in [i/100 for i in range(30,100)])
print(' best over (alpha,t) grid: %.5f at alpha=%.2f t=%.2f (cap 1/32 from y-branch)'%best)
print('== 103: seven primes H < L^(5/6+1/480): k=6 =>', 1-1/80-6, '+6x;  x <',(5+1/80)/6, ' vs', 5/6+1/480)
print('   three-prime k=2 x <',(1+1/80)/2,' vs',1/2+1/160)
print('== 103 grid (units 1/48), parts>=2, windows; all parts <= right end')
@lru_cache(None)
def parts(n,kmin,maxp):
    if n==0: return [()]
    out=[]
    for p in range(min(n,maxp),kmin-1,-1):
        for r in parts(n-p,kmin,p): out.append((p,)+r)
    return out
def avoids(P,lo,hi):
    s={0}
    for p in P: s|={x+p for x in s}
    return not any(lo<=x<=hi for x in s)
allp=parts(48,2,48); print(' total partitions',len(allp))
for lo,hi in ((20,28),(21,27),(22,26)):
    A=[P for P in allp if avoids(P,lo,hi) and max(P)<=hi]
    w=hi-lo
    from collections import Counter
    print(' window [%d,%d]: avoid & max<=right end: %d  by k(parts>w):'%(lo,hi,len(A)),dict(sorted(Counter(sum(1 for p in P if p>w) for P in A).items())))
    # criterion of 102 (1)
    def crit(P):
        big=[p for p in P if p>w]; S=48-sum(big)
        for r in range(len(big)+1):
            for c in itertools.combinations(big,r):
                u=sum(c)
                if not (u+S<lo or u>hi): return False
        return True
    print('   102(1) criterion agrees:', all(crit(P)==avoids(P,lo,hi) for P in allp if max(P)<=hi))
