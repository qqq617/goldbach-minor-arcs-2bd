import sys
sys.path.insert(0,'.')
from thresh2 import covered
for t,eta in [(0.5,0.0625),(0.47,0.0625)]:
    for k in (2,3,4):
        lo,hi=0.0,t/k
        for _ in range(7):
            s=(lo+hi)/2
            c,_=covered(t,eta,[s]*k)
            lo,hi=(s,hi) if c else (lo,s)
        print(f't={t} eta={eta}: {k} equal pieces, max size covered ~{lo:.3f}',flush=True)
