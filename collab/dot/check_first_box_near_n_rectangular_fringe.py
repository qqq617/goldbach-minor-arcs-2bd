"""Check exact exponents of the smooth reduced rectangular fringe."""
from fractions import Fraction as F
from itertools import product
shrink=F(".032")
G0,G1=F(".2895"),F(".29010")
maxima=[F(-99)]*4
margin=F(99)
for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    h=z+s+q-1
    margin=min(margin,h+3*s-2*G1)
    axis=s-2*z+q-G0-shrink
    principal=s-z+q-2*G0-shrink
    connected=s+2*q-1+F(".005")-2*G0-shrink
    nonprincipal=F(3,2)*q+F(7,2)*s-z-1-2*G0-shrink
    vals=(axis,principal,connected,nonprincipal)
    maxima=[max(x,y) for x,y in zip(maxima,vals)]
assert maxima==[F("-.038715"),F("-.038265"),F("-.180815"),F("-.0065525")]
assert margin==F(".47171")>shrink
print("Worst h=0 / principal / connected / nonprincipal: "
      +", ".join(str(float(x)) for x in maxima))
print(f"Full rectangle over q margin: {float(margin)}")
