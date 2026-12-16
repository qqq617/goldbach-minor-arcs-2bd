"""Small finite complete-character orthogonality and exact sparse-cut bounds."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import pi

ps=(5,7,11,13,17,19)
generators=(2,3,2,2,3,2)
Q=(41*43,41*47,43*47,41*53,43*53,47*53,41*59)
coeff=(1+1j,2-3j,1-2j,4+.2j,-3+1j,1-1j,1j)
pairs=0
for u,g in zip(ps,generators):
    log={pow(g,j,u):j for j in range(u-1)}
    assert len(log)==u-1
    lhs=sum(abs(sum(c*exp(2j*pi*k*log[q%u]/(u-1)) for q,c in zip(Q,coeff)))**2
            for k in range(u-1))/(u-1)
    rhs=sum(c*d.conjugate() for (x,c),(y,d) in product(zip(Q,coeff),repeat=2)
            if (x-y)%u==0)
    assert abs(lhs-rhs)<1e-9
    pairs+=sum((x-y)%u==0 and x!=y for x,y in product(Q,repeat=2))
assert pairs
for x,y in product(Q,repeat=2):
    if x!=y:
        divisors=[u for u in ps if (x-y)%u==0]
        assert all((x-y)%u==0 for u in divisors)
        assert len(divisors)<4

w=[F(-2)]*7
for z,s,q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))):
    h,f,v=z+s+q-1,z+s-q,1-z-q
    g=F('.2895')
    pd=(z-f)/2
    dg,fl,od=pd+2*s-2*g-v,pd-2*s,pd+2*s+v-z-2*g
    vals=(dg,fl,od,dg-F('.0162'),od-F('.0162'),od-F('.0108')*F('1.5'),1+s-2*z-2*g-F('.15'))
    w=[max(a,b) for a,b in zip(w,vals)]
print(f'{pairs} nontrivial offdiagonal full-character hits')
print('Worst exponents: '+', '.join(str(float(v)) for v in w))
assert w==list(map(F,('.0050775','-.468475','.0101775','-.0111225','-.0060225','-.0060225','-.008715')))
