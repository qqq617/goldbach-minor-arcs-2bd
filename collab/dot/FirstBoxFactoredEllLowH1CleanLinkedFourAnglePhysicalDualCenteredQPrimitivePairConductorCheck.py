from fractions import Fraction as F
from collections import Counter
from math import gcd

def divs(n):
    return [a for a in range(1,n+1) if n%a==0]
def units(n):
    return [x for x in range(n) if gcd(x,n)==1]

fib=red=0
for D in range(2,37):
    for bnu in range(1,9):
        d=D*bnu
        for m in divs(d):
            k=gcd(m,D)
            domains={}
            for x in units(d):
                domains.setdefault(x%m,Counter())[x%D]+=1
            for a,actual in domains.items():
                expect=[z for z in units(D) if z%k==a%k]
                assert sorted(actual)==expect and len(set(actual.values()))==1
                fib+=1
                red+=len(expect)

S,N,B,F1,H=map(F,("0.300185","0.289950","0.289900","0.1340","0.0085"))
base=(F(5,4)*S-B-N/2,
      H/2+S/2-F1/2-N/2,
      S-B-N/4,
      F(5,8)*S-B/2-F1/4-N/4)
assert base==tuple(map(F,("-.05964375","-.0576325","-.0622025","-.063321875")))
assert F(".29005")-2*F(".14745")==F("-.00485")
threshold=F("-.0054")
rows=[]
for bs,ds,ws in [
    (".0720",".1545","-.0055775"),
    (".0200",".2065","-.0055775"),
    ("0",".2080","-.0056325"),
]:
    beta,D0=F(bs),F(ds)
    row=tuple(x+D0/4+(beta/4 if i>=2 else 0) for i,x in enumerate(base))
    assert max(row)==F(ws) and max(row)<threshold
    rows.append(row)
print(fib,red,base,rows)
