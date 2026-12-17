#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
ME=10**6
P0=(146161,147033,147325,499179,60769,147650)
groups=[[],[]]
for ds in product((-5,5),repeat=6):
    a,b,c,p,e,s=(F(x+y,ME) for x,y in zip(P0,ds))
    n=a+b+c;q=p+e;h=n+q+s-1;f=n-q+s;r=2*s-h;bt=1-q+s+F(1600,ME)
    def ex(g,x,passive):
        return (
          F(5,2)*g+6*s-r-1-(1+F(144000,ME)-f)/2+F(500,ME)-x-passive*s,
          F(3,2)*g+3*s-r+f-1,
          g/2+2*s+bt-1-r-x,
          g+2*s-1-2*x,
          -F(500,ME),
          bt-1-F(500,ME),
        )
    for g,x in ((F(326800,ME),0),(F(326800,ME),F(540000,ME)),
                (F(449500,ME),F(306750,ME)),(F(449500,ME),F(540000,ME))):
        groups[0].append(ex(g,x,0))
    for g,x in ((F(326800,ME),0),(F(385000,ME),0),
                (F(326800,ME),F(540000,ME)),(F(385000,ME),F(540000,ME))):
        groups[1].append(ex(g,x,1))
nums=[tuple(max(row[i] for row in yy)*2*ME for i in range(6)) for yy in groups]
assert nums==[(-3235,-3434,-198312,-755780,-1000,-822366),
              (-7545,-196934,-140112,-639380,-1000,-822366)],nums
print(nums)
