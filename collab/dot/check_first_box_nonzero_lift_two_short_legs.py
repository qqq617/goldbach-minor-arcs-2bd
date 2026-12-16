from fractions import Fraction as F
from itertools import product
from cmath import exp, pi

# Arbitrary translations and complex coefficients are allowed on each short gate.
for p,shift,k in product((7,11,17),(0,2,16,-19,109),range(1,7)):
    if k%p==0: continue
    b=(1+2j,-3j,-2-1j)
    out=[sum(z*(((x+k*(shift+j))%p==0)-1/p) for j,z in enumerate(b)) for x in range(p)]
    assert abs(sum(out))<1e-12
    assert abs(sum(abs(z)**2 for z in out)/p-sum(abs(z)**2 for z in b)/p+abs(sum(b))**2/p**2)<1e-12
cols=[]
for z,s,Q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+Q-1; d=F(".121"); a=F(".0027")
    cols.append((d+h-s+(h-s/2)/2,d+2*h-2*s,d+2*h-z-s,3*h+d-2*z,
                 3*h+d+a-2*s,3*h+2*d-3*s,a+d-s,a+z+h+d-2*s,
                 d+h-s))
out=tuple(map(max,zip(*cols)))
assert out==tuple(map(F,("-.02512875","-.1739","-.163765","-.000895","-.018465","-.20035",
                         "-.17619","-.03359","-.02645"))),out
print("two signed short legs and all corners:",*[float(x) for x in out])
