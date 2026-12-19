"""Exact 32 rectangle corners and one strict compatible original cell witness."""
from fractions import Fraction as F
from itertools import product
def I(a,b): return F(a),F(b)
rows=[]
for x,p2,d,pi,eta in product(I(".149950",".150050"),I(".149700",".150350"),
                             I(".199815",".200060"),I(".499950",".500000"),
                             I(".062450",".062500")):
    v=x+p2; s=d+eta; q=pi+eta; f=v+d-pi; h=2*q+f-1
    rows.append((f,h,s,v))
assert max(r[0] for r in rows)==F(".000510")
assert max(r[1] for r in rows)==F(".125460")
h_upper=2*F(".562500")+max(r[0] for r in rows)-1
assert h_upper==F(".125510")
assert min(r[2] for r in rows)==F(".262265")
assert min(r[3] for r in rows)==F(".299650")
assert 2*h_upper-min(r[2] for r in rows)==F("-.011245")
assert 3*h_upper-2*min(r[3] for r in rows)==F("-.222770")
assert max(2*h-s for f,h,s,v in rows)==F("-.011640")
assert max(3*h-2*v for f,h,s,v in rows)==F("-.224420")
x,y,z,p1,p2,d,pi,eta,a=map(F,(".150035",".260005",".289960",".149995",
                             ".150005",".199995",".499998",".062480",".001000"))
T=p1+p2; v=pi-d; q=pi+eta
assert x+y+z+T==1 and p1<p2 and F(".149700")<p1<p2<F(".150350")
assert F(".149950")<x<F(".150050") and F(".259950")<y<F(".260050")
assert F(".289950")<z<F(".290050") and F(".299950")<T<F(".300050")
assert F(".499950")<pi<F(".500000") and F(".062450")<eta<F(".062500")
assert F(".197200")<d<F(".200300") and F(".299650")<v<F(".302800")
assert a<F(".002620") and eta-a>F(".034")
assert d-(1-x-F(5,2)*y)==F(".0000425")
assert pi-T-d==F(".000003") and q-y-v-a==F(".001470")
assert x+p2+d-pi==F(".000037")
assert F(5,2)*y+p1+d-1==F(".0000025")
print(f"{len(rows)} exact #528 corners and one strict #531 cell")
