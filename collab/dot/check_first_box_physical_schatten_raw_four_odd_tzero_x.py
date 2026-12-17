from itertools import product
from fractions import Fraction as F

cnt=0
u=5
for D2,D4,h1,h3,d1,d3 in product((17,22),(19,23),(-1,0,1),(-1,0,1),(-2,1),(-1,2)):
    R=7
    H1,H3=u*h1,u*h3
    Z1=(H1,H1+u*d1)
    Z3=(H3,H3+u*d3)
    assert Z1[0]!=Z1[1] and Z3[0]!=Z3[1]
    pairs=[(n,x) for n in range(-2*u,2*u+1) for x in range(-u,u+1)
           if (D4*x-D2*n-R*H1)%u==0]
    for idx,mask in product((0,1),range(1,16)):
        pure1=[Z1[j] for j in range(2) if mask&(1<<j)]
        pure3=[Z3[j] for j in range(2) if mask&(4<<j)]
        if (idx==0 and 0 in pure1) or (idx==1 and 0 in pure3):
            filtered=[(n,x) for n,x in pairs if (D2*n if idx==0 else D4*x)==0]
            assert len(filtered)<=5
        cnt+=1
corners=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(F('.00010')+2*(z+s+q-1)-z for z,s,q in corners)==F('.01552')
assert max(F('.00010')+(z+s+q-1)-s for z,s,q in corners)==F('-.14735')
assert max(F('.00010')+2*(z+s+q-1)-2*s for z,s,q in corners)==F('-.2948')
print(f'{cnt} exact zero-lock linked-class checks and exponent corners')

for t,h1,h3,d1,d3 in product((1,2,-1,-2),range(-2,3),range(-2,3),(-1,1),(-1,1)):
    H1,H3=u*h1-t,u*h3+t
    assert all(z!=0 for z in (H1,H1+u*d1,H3,H3+u*d3))
    assert max((int(H1==0)+int(H1+u*d1==0)),(int(H3==0)+int(H3+u*d3==0)))==0
assert F('.0001')+F('.0155')==F('.0156')
print('short nonzero t has no zero Z-lock; final exponent .01560')
