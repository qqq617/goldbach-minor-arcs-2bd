#!/usr/bin/env python3
"""Finite rational native scale arithmetic for the true second-Maaß wedge."""
from itertools import product
M=1_000_000
corners=list(product((147645,147655),(27200,28250)))
# root,i,epsilon,chi,K cap,X inverse floor,V cap (None means whole natural)
rows=[[0,0,0,0,310000,0,303000],[0,0,1,0,310000,0,311000],[1,0,0,0,310000,0,311000],[1,0,0,1,310000,0,164000],[0,1,0,0,310000,0,414000],[0,1,1,0,310000,0,451000],[1,1,0,0,310000,0,451000],[1,1,0,1,310000,0,311000],[0,0,0,0,325000,28000,None],[0,0,1,0,325000,13000,None],[1,0,0,0,325000,13000,None],[1,0,0,1,310000,80000,None],[0,1,0,0,325000,65000,None],[0,1,1,0,325000,29000,None],[1,1,0,0,325000,29000,None]]
expected=[-116800,-96960,-96960,-55040,-82720,-71360,-71360,-96960,-176320,-64320,-64320,-150400,-187360,-304320,-304320]
for (root,i,ep,chi,k,x,v0), want in zip(rows,expected,strict=True):
    E=[]
    for s,g in corners:
        v=g+(2+i)*s if v0 is None else v0
        q=(4+i+root+ep)*s
        d=(5+i)*s+g-k-v
        assert q>k
        # Four times required exceptional extra exponent before 2*theta:
        # drop Y_B completely and replace (2q-chi*s-M)_+ by its raw input.
        debt=4*x+2*d-2*(q-k)-(2*q-chi*s-M)
        assert debt<0
        # H/C sufficient thresholds, stronger of the two
        assert d+2*x>(182000 if chi else 34600)
        E.append(64*((7+chi)*s-M-d)-128*x+7*M
                 +16*max(0,4*v+chi*s-2*q))
    assert max(E)==want and max(E)<0,(root,i,ep,chi,max(E),want)
    print(root,i,ep,chi,k,x,v0,max(E))
assert 7/64<1/4   # exceptional b exponent strictly absorbed
