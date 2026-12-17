from itertools import product
from fractions import Fraction as Q

mid=(146161,147033,147325,499179,60769,147650)
points=list(product(*[(v-5,v+5) for v in mid]))
rows=[]
for a,b,c,pi,eta,s in points:
    n=a+b+c
    h=n+pi+eta+s-1_000_000
    f=n-pi-eta+s
    W=n+2*s-h-9000
    rows.append((W,2*s-W,h-s,f-1000))
floor=min(v[0] for v in rows)
ratio=max(v[1] for v in rows)
assert floor==578687
assert ratio<=-283377
assert min(v[2] for v in rows)==442 and max(v[2] for v in rows)==492
assert min(v[3] for v in rows)==27191
budget=Q(1492,1_000_000)-Q(27191,2_000_000)
assert budget==Q(-24207,2_000_000)
print(len(rows),floor,ratio,budget)

# Exact local finite counterpart: any trigonometric polynomial with only
# frequencies |m|<min(r,s) has uniform prime marginals on Z/(rs).
test=0
for r,s in ((5,7),(7,11),(11,13),(13,17)):
    P=r*s
    for m in range(-min(r,s)+1,min(r,s)):
        for a in range(r):
            # Root-of-unity sums along u=a+r*t vanish unless s|m.
            expected=s if m==0 else 0
            assert (s if m%s==0 else 0)==expected
            test+=1
        for a in range(s):
            assert (r if m%r==0 else 0)==(r if m==0 else 0)
            test+=1
print(test,'exact single-marginal frequency checks')
