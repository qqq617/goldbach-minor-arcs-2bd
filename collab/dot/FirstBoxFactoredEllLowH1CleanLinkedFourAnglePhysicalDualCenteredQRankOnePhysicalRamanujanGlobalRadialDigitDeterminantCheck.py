#!/usr/bin/env python3
from fractions import Fraction as F
for s,t,main in [(0,'.3600','-.005788125'),(1,'.0600','-.005834375')]:
    b=-F('.289900')/2+(F(7,8)-F(s,4))*F('.300185')
    assert b-F('.1340')/4-F(t)/4==F(main)<F('-.0054')
    Gmin=F('.2050') if s==0 else F(0)
    assert b-(F('.289950')+Gmin)/4==F('-.006025625' if s==0 else '-.029821875')
b=-F('.289900')/2-F('.299890')/8
assert b+(F('.5447575')-F('.119950'))/4==F('-.076234375')
assert b+(F('.5447575')+F('.171815')-F('.289950'))/4==F('-.075780625')
assert F('.0750')+F('.1340')+4*F('.299890')-F('1.3480625')>F('.0600')
print("exact C-unselected radial-digit main and endpoint powers")
