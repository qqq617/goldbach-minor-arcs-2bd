"""复核 094 的 11/24 边界与 096 的指数；枚举能避开 094 窗口的左素数指数构型（单位 1/48）。"""
import math
from functools import lru_cache
xi=0.0
tb=11/24-xi; eta=1/16
print('094: 7tb+12eta=%.4f (<4)  3tb+2eta-1=%.4f (<1/2)  1-tb=%.4f (>1/2)'%(7*tb+12*eta,3*tb+2*eta-1,1-tb))
print('094 binding: from 5.3 diag tb<%.4f, from 7tb+12eta<4 tb<%.4f'%((1.5-2*eta)/3,(4-12*eta)/7))
th=.01; al=1.04
print('096 exponent: %.4f (< -0.02)'%(-2+3*th+al*(1+math.log((2.5-3*th)/al))))
print('096 unweighted I=%.5f'%(al*math.log(al/(1-th))-al+1-th))
# 枚举 48 的分拆（各部分 >= kmin），要求无子集和落在闭窗 [lo,hi]
def parts(n,kmin,maxp):
    if n==0: yield (); return
    for k in range(min(n,maxp),kmin-1,-1):
        for rest in parts(n-k,kmin,k): yield (k,)+rest
def avoids(P,lo,hi):
    S={0}
    for x in P: S|={s+x for s in S}
    return not any(lo<=s<=hi for s in S)
for theta24 in (10,11):  # theta_b = 10/24, 11/24
    lo=theta24*2; hi=48-theta24*2
    tot=0; good=[]
    for P in parts(48,2,48):
        tot+=1
        if avoids(P,lo,hi): good.append(P)
    print('theta_b=%d/24: partitions(parts>=2/48)=%d, window-avoiding=%d'%(theta24,tot,len(good)))
    big=[P for P in good if P[0]<=24]
    print('   avoiding with all parts <=1/2: %d; examples (x48):'%len(big),big[:8])
    print('   max part distribution among avoiding:',sorted(set(P[0] for P in good))[:12],'...')
