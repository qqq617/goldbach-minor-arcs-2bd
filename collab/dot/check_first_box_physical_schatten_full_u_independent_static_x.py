from fractions import Fraction as F
from itertools import product

# Odd slots may be scalar light, R static, Z static, pure, V or V+Z.
# At the even slot Z-only outside tiny true d tail is void.
independent={'L','R'}
dynamic={'P','V','VZ'}
modes=[]
for odd1,odd2,even in product(('L','R','Z','P','V','VZ'),('L','R','Z','P','V','VZ'),('L','R','P','V')):
    slots=(odd1,odd2,even)
    indep=[i for i,x in enumerate(slots) if x in independent]
    if not indep:
        continue
    a=sum(x in dynamic for x in slots)
    assert a<=2
    if a==2:
        # Exactly one static factor, known without the H/t-dependent gate.
        assert len(indep)==1
        assert 'Z' not in slots
    if 'Z' in slots:
        assert a<=1
    if even=='P':
        i=indep[0]
        assert i<2
        # Reorient that slot as q. The only odd Z read, if used,
        # is the other slot's H instead of H+ud.
        assert slots[i] in independent
    else:
        assert even in ('L','R','V')
    for i in indep:
        # Payment at a raw zero may use only one OTHER Z gate.
        raw_Z=[j for j,x in enumerate(slots) if x in ('Z','VZ')]
        assert i not in raw_Z
    modes.append(slots)

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(z-2*(z+s+q-1)+F('.0054') for z,s,q in C)==F('-.00913')
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
assert max(z-s-(z+s+q-1)+F('.0027') for z,s,q in C)<0
assert max(z-2*s for z,s,q in C)<0
print(f'{len(modes)} independent-static atomic layouts: t-free saturated P, late Z narrow, distinct raw-zero payments; exact corners pass')
