# targeted: 3 or 4 big smooth pieces + dust sigma (fine grid), find kappa thresholds
import sys; sys.path.insert(0,'.')  # run from collab/claude/scripts
from y10scan import W, covered
import itertools
def scan(kap,k,step=0.005):
    Wk=W(kap); n=round(1/step); bad=[]
    for sig in range(0,round(0.07/step)+1):
        rem=n-sig
        def parts(rem,mx,k):
            if k==1:
                if 0<rem<=mx: yield [rem]
                return
            for x in range(min(rem,mx),0,-1):
                for r in parts(rem-x,x,k-1): yield [x]+r
        for p in parts(rem,n,k):
            pp=[x*step for x in p]
            if not covered(pp,sig*step,kap,Wk): bad.append((tuple(round(x,3) for x in pp),round(sig*step,3)))
    return Wk,bad
for kap in (0.03,0.035,0.04,1/24,0.045,0.05,0.055,1/17,0.0625,0.08,0.1):
    out=[]
    for k in (3,4):
        Wk,b=scan(kap,k); out.append((k,len(b),b[:3]))
    print(f'kap={kap:.4f} W={Wk:.3f}', out)
