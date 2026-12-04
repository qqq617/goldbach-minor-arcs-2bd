# Required saving beyond the central box for each uncovered shape: the box gives error A^{1/2+s}, so a shape with
# s = 2 - (best four smooth lengths) needs an extra saving A^{s-1/2}.
import sys, collections
sys.path.insert(0,'.')
from y14stats import gaps
for p in sys.argv[1:]:
    t,eta=map(float,p.split(','))
    g=gaps(t,eta,[0.56,0.6,0.64,0.7,0.8])
    need=sorted(round(2-x[6]-0.5,3) for x in g)
    n=len(need)
    q=lambda f: need[min(n-1,int(f*n))]
    print(f'level {t+eta:.4f}: n={n} need: min {need[0]} median {q(0.5)} p90 {q(0.9)} max {need[-1]}')
    for thr in (0.008,0.03,0.05,0.1):
        print(f'   share closable by an extra saving A^{thr}: {sum(1 for x in need if x<thr)/n:.1%}')
