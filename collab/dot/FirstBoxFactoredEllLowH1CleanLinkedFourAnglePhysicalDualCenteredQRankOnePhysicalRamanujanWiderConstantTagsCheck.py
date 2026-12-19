#!/usr/bin/env python3
"""Independent centered-coordinate grids with an optionally shared prime."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def e(x):return x%1
def pts(z,L):return (z+L).__floor__()-(z-L).__ceil__()+1

joint=held=0
for q,p,a,b,U,V,Y,K,dx,dy in product((5,7),(5,11),(1,2),(1,3),(2,3),(1,2),
                                     (F(-2,7),F(5,9)),(F(1,8),F(5,7)),
                                     (F(1,3),F(5,2)),(F(1,4),F(3,2))):
    if gcd(U,q)>1 or gcd(V,p)>1:continue
    wy=[pts(Y+F(U*j,q),dx/a) for j in range(q)]
    wk=[pts(K-F(V*i,p),dy/b) for i in range(p)]
    for i,j in product(range(p),range(q)):
        assert wy[j]*wk[i]==pts(Y+F(U*j,q),dx/a)*pts(K-F(V*i,p),dy/b)
        joint+=1
    assert sum(wy)==pts(Y*q,dx*q/a) and sum(wk)==pts(K*p,dy*p/b)
    assert F(sum(wy),q)<=2*dx/a+F(1,q) and F(sum(wk),p)<=2*dy/b+F(1,p)
    # Physical joint gauge with potentially nonhorizontal CRT center movement.
    for j,i in product(range(q),range(p)):
        base_y=(Y,F(-3,2));base_k=(K,F(5,3));cy0=(F(11,5),0)
        u=(F(j),F(j-2));shift_y=(base_y[0]+u[0]+j,base_y[1]+u[1]);shift_k=(base_k[0]-u[0],base_k[1]-u[1])
        cy=(cy0[0]+u[0],u[1]);ck=(i-cy[0],-cy[1])
        assert shift_y[1]-cy[1]==base_y[1] and shift_k[1]-ck[1]==base_k[1]
        assert shift_y[0]-cy[0]==base_y[0]-cy0[0]+j
        assert shift_k[0]-ck[0]==base_k[0]+cy0[0]-i
        held+=1
S=F('.299890')
assert F('1.3577')-F('1.3480625')==F('.0096375')
assert F('.468605')-F('.0096375')<S+F('.1700')
for c,v,x,y in (('.6700','-.0055125','-.0409375','-.0062975'),
                 ('.670110','-.0054850','-.0409100','-.0062700')):
    C=F(c)
    assert F('.0873425')+(C+F('1.3577')-8*S)/4==F(v)
    assert F('.1543425')-3*F('.134')/4+(C+F('1.350')-8*S)/4==F(x)
    assert F('.1208425')+(C+F('.021')-4*S)/4==F(y)
print(joint,held)
