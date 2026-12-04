import sys, y13d
from y15 import run
mode=sys.argv[2] if len(sys.argv)>2 else 'fr'
y13d.NB = None if mode=='none' else mode
t,eta=map(float,sys.argv[1].split(','))
r=run(t,eta)
b=sum(v[0] for v in r.values()); T=sum(v[1] for v in r.values())
print(f'{t},{eta} level {t+eta:.4f} NB={mode}: uncovered {b}/{T} = {100*b/max(T,1):.3f}%',flush=True)
