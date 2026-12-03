import sys
sys.path.insert(0,'.')
from lich import feasible, ns
def covered(t,eta,pieces,switch=True):
    flex=max(0.0,t-sum(pieces))
    for n in ns():
        good=feasible(n,[eta]+pieces,flex,step=0.005)
        if not good and switch:
            for i in range(len(pieces)):
                pc=pieces[:i]+[1-eta-t]+pieces[i+1:]
                if feasible(n,[eta]+pc,flex,step=0.005): good=True;break
        if not good: return False,n
    return True,None
shapes={'p rigid':lambda t:[t],'two halves':lambda t:[t/2,t/2],'three thirds':lambda t:[t/3]*3,
        'smooth 0.3+flex':lambda t:[0.3],'smooth 0.2+flex':lambda t:[0.2],'all flexible':lambda t:[]}
ts=[111/256+i*(0.5-111/256)/12 for i in range(13)]
es=[i/16/8 for i in range(1,9)]
for name,f in shapes.items():
    tot=cov=0; firstfail=None
    for t in ts:
        for eta in es:
            if t+eta<=255/512: continue
            tot+=1
            c,n=covered(t,eta,f(t))
            if c: cov+=1
            elif firstfail is None: firstfail=(round(t,4),round(eta,4),round(n,3))
    print(f'{name:18s} covered {cov}/{tot}  e.g. fail (t,eta,n)={firstfail}')
