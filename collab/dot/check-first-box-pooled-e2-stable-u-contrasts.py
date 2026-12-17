from collections import defaultdict
from fractions import Fraction
from itertools import product

ps = [11, 13, 17, 19]
digits = [-2,-1,1,2]
records = [(p,q,a,b,a*q-b*p,p*q) for p,q,a,b in
           product(ps,ps,digits,digits) if p!=q]
assert all(Fraction(n,d).denominator == d for p,q,a,b,n,d in records)
rational = defaultdict(list)
for row in records:
    p,q,a,b,n,d=row
    rational[Fraction(n,d)].append(row)
assert all(len(rows)<=2 for rows in rational.values())
collisions = 0
diagonal = 0
for u in (6,7,8,9):
    groups = defaultdict(list)
    for r in (23,29,31,37):
        for row in records:
            p,q,a,b,n,d=row
            groups[r,n*pow(d,-1,u)%u,n*pow(d,-1,r)%r].append(row)
    for (r,t,nu),rows in groups.items():
        for row,row2 in product(rows,repeat=2):
            n,d=row[-2:]
            n2,d2=row2[-2:]
            Delta=n*d2-n2*d
            assert Delta%u==Delta%r==0
            if Delta==0:
                assert Fraction(n,d)==Fraction(n2,d2)
                assert set(row[:2])==set(row2[:2])
                diagonal+=1
            else:
                assert Fraction(n,d)!=Fraction(n2,d2)
            collisions+=1

F=Fraction
exps=[(2*z+2*s+2*q-2-z-(q-s)/2,z+s+q-1-(z+q)/2)
      for z,s,q in product((F(".28995"), F(".29005")),
                           (F(".29989"), F(".300185")),
                           (F(".5624"), F(".5625")))]
assert tuple(map(max,zip(*exps))) == (F("-.1157375"), F("-.273540"))
assert max(x for x,y in exps)+F(".1155") == F("-.0002375")
print("records",len(records),"rational labels",len(rational),"collisions",
      collisions,"rational equality",diagonal)
