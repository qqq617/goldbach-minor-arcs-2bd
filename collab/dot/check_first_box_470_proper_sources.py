from fractions import Fraction as F
from itertools import product

a,theta=F('.018'),F(7,64)
C=list(product((F('.14995'),F('.15005')),(F('.25995'),F('.26005')),
  (F('.49995'),F('.5')),(F('.06245'),F('.0625')),
  (F('.199815'),F('.20006')),(F(0),F('.01801'))))
m={}
for x,y,pi,u,d,xi in C:
    q=pi+u
    f=x+y+d-q
    b=x+F(5,2)*y+d-1-xi
    h1=2*q+f-1-xi+a
    high=(1+f-a-xi)/2-2*y
    costs={
      'unweighted baseline':b,
      'proper old fixed-index square':max(-y,high),
      'proper old Maaß relative':b+max(-y,high)/2,
      'proper old holomorphic / all continuous relative':b-y/2,
      'Maaß j nonunit relative':b+theta*(1+f-a-xi)-y/2,
      'newspace s-axis W':b-y/2,
      'newspace t-axis W':b-y,
      'T over S^2':F('.0025')-(2*q-1),
      'difference dyad bound':2*theta*(y+h1)-h1,
    }
    for k,v in costs.items():m[k]=max(m.get(k,v),v)
expected={'unweighted baseline':F('.000235'),
          'proper old fixed-index square':F('-.005070'),
          'proper old Maaß relative':F('-.002375'),
          'proper old holomorphic / all continuous relative':F('-.12979'),
          'newspace s-axis W':F('-.12979'),
          'newspace t-axis W':F('-.259815')}
for k,v in expected.items(): assert m[k]==v,(k,m[k],v)
assert all(v<0 for k,v in m.items() if k!='unweighted baseline')

# Old source C0=s, t or 1: for n coprime to Q only D=1 survives.
from math import gcd
units=0
for s,t in product((17,19,23,29,31),repeat=2):
    if s==t: continue
    Q=s*t
    for C0 in (1,s,t):
        U=Q//C0
        ds=[d for d in range(1,U+1) if U%d==0]
        for n in range(1,2*Q+1):
            if gcd(n,Q)!=1:continue
            w=sum(F(d,U) for d in ds if n%d==0)
            assert w==F(C0,Q)
            units+=1
print(f'{len(C)} exact exponent corners; {units} unit old-source multiplier checks')
for k,v in m.items():print(f'{k:47s} {float(v):+.10f}')
