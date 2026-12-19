#!/usr/bin/env python3
"""Exact mixed wider geometry caps and unchanged signed-clock corners."""
from fractions import Fraction as F
S=F('.299890');T=F('1.311965');W=F('.289950');front=F('.1543425')
assert F('.599280')+F('.6700')/2<4*S
assert F('.599280')+F('.9700')/2-S<3*S
assert F('.0210')+(F('.9700')+F('.290050'))/2==F('.651025')
for c,expect in (('.6700',('-.0264800','-.0262425','-.0624650','-.025598125')),
                 ('.670110',('-.0264525','-.0262150','-.0624375','-.025570625'))):
    C=F(c)
    vals=(front+(C+F('.0210')+F('.6750')-W-6*S)/4,
          front-F('.1340')/2+(C+F('.6750')-6*S)/4,
          front-F('.1340')/4+(C+F('.0210')+F('.6750')-7*S)/4,
          front-F('.1340')/4+(C-2*S-T/2)/4)
    assert vals==tuple(F(x) for x in expect)
print("two geometry caps and eight exact corners")
