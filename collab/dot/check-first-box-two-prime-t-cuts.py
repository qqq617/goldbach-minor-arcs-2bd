#!/usr/bin/env python3
"""Exact corners for two original linear first-box T=T1*T2 cuts."""
from fractions import Fraction as F
from itertools import product


def grid(*raw):
    return product(*(list(map(F,p.split())) for p in raw))


frow=[]
for x,t2,q,d,eta in grid('.14995 .15005','.149975 .16067',
                         '.5624 .5625','.199815 .20006','.06245 .0625'):
    n=x+t2
    beta=n+eta
    assert d<F(1,4)
    frow.append([n+q,2*beta+d,2*beta+q+2*d,
        beta+q+4*d+F(7,96)+4*(F(1,4)-d)/3])
mx=list(map(max,zip(*frow)))
print(len(frow),"large-pair corner maxima",mx)
assert mx[:3]==list(map(F,['.873220','.946500','1.709060']))
assert mx[3]==F(562639,300000)
assert all(k<b for k,b in zip(mx,[1,1,2,2]))


a=F('.018')
lam=F('.13930')
row=[]
for t1,y,q,d in grid('.13938 .14970','.25995 .26005','.5624 .5625',
                      '.199815 .20006'):
    f=y+t1+d-q
    h=2*q+f-1
    assert t1>lam and y>lam
    assert F('.529')<=q<=F('.5625')
    assert q+f+3*y/2-1==t1+5*y/2+d-1
    row.append([f,2*a-f,f-lam,3*a-lam,q+f+a-F(2,3),
        8*a-y,4*a-h,F(7,25)*y+a-h,23*a-9*(y-h),
        3*a/2+y/4-(2*q-1),2*f+h-y-a,2*h+a-q,
        5*f/4+2*h-q+F(1,4)-y/2-a/4,q+f+3*y/2-1,
        4*q+5*f+2*y-3-a])
mm=list(map(max,zip(*row)))
print(len(row),"small-prime corner maxima",mm)
assert min(x[0] for x in row)==F('.036645')
assert all(z<0 for z in mm[1:])
assert (mm[1],mm[10],mm[13])==tuple(map(F,['-.000645','-.011020','-.000115']))
