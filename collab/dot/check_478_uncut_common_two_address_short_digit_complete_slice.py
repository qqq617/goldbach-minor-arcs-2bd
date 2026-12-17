from fractions import Fraction as F
from itertools import product

boxes=((146161,147033,147325,499179,60769,147650))
def zero_arm(H):
    out=[-10**9]*3
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in boxes]):
        f=a+b+c-p-e+s
        for g,bb in product((f-1000,f),(0,2000)):
            assert H+bb<s
            # omega = (1 - b + g + s)/2 in original log coordinates.
            omega2=1000000-bb+g+s
            v=[24*(g+H)-omega2,
               32*(g+H)-2*omega2+1000000+g+H,
               2*g+3*H+bb-s]
            out=[max(x,y) for x,y in zip(out,v)]
    return tuple(out)

assert zero_arm(6000)==(-351882,-217529,-71153)
assert zero_arm(9500)==(-267882,-102029,-60653)
assert zero_arm(15000)==(-135882,79471,-44153)
rel=tuple(F(k,d*10**6) for k,d in zip(zero_arm(9500),(24,32,2)))
native=tuple(F(1492,10**6)+n/2 for n in rel)
assert max(native)==-F(6541,64*10**6)
assert F(1492,10**6)-F(3100,2*10**6)==-F(58,10**6)

# A linear containment, independent of all original scale corners.
# At fixed h choose d before neutral Poisson. The open small side
# cannot miss either cap or the new correlated wedge.
for H in (0,6000,9500,15000):
    edge=H+3100
    assert H<=24000
    assert edge<43000
    assert 2*H+edge<=48100<48500
# The two endpoints suffice by the displayed affine inequalities.
print(zero_arm(9500),native,zero_arm(15000),-58)
