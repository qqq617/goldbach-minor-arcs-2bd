import sys
sys.path.insert(0,'.')
from lich import feasible
NS=[0.02*i for i in range(1,17)]+[1/3]
def covered(t,eta,pieces,step=0.01):
    flex=max(0.0,t-sum(pieces))
    for n in NS:
        if feasible(n,[eta]+pieces,flex,step=step): continue
        ok=False
        for i in range(len(pieces)):
            pc=pieces[:i]+[1-eta-t]+pieces[i+1:]
            if feasible(n,[eta]+pc,flex,step=step): ok=True;break
        if not ok: return False,n
    return True,None
if __name__=="__main__":
   for t,eta in [(0.44,0.0625),(0.47,0.0625),(0.5,0.0625),(0.5,0.03),(0.49,0.02)]:
      lo,hi=0.0,t
      for _ in range(8):
          s=(lo+hi)/2
          c,_=covered(t,eta,[s])
          lo,hi=(s,hi) if c else (lo,s)
      c2,n2=covered(t,eta,[lo,lo]) if 2*lo<=t else (None,None)
      print(f't={t} eta={eta}: sigma*(one piece)~{lo:.3f}; two pieces of that size covered={c2}',flush=True)
