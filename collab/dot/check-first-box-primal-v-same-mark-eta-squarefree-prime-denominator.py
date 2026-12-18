from itertools import product, permutations
from fractions import Fraction as F
from math import gcd

frame = tuple(tuple(map(F, s.split())) for s in (
    ".14995 .15005", ".25995 .26005", ".199815 .20006",
    ".49995 .50000", ".06245 .06250"))
a, th, tau = F(".018"), F(7,64), F(".081")
rows = {}
for x,y,d,pi,e0 in product(*frame):
    N=x+y; c=N+d; v=pi-d; h=c+pi+e0-1; f=c-pi-e0
    Ln=h+2*d-e0; Lk=v+3*d-N
    B=a/2+e0/2+h+d+(v+f)/2-3*N/2
    vals = {
        "plateau-A": F(1,2)-4*d, "digit-cap": h-d,
        "axis-one-zero": B+th-h/2,
        "prime-low-m-v-large-m": d-(1-2*th)*(5*d-Ln),
        "prime-inverse-length": B-d/2,
        "prime-product-length": B+(d-f-h)/2+tau*th,
        "zero-inverse-length": B+(h-2*d)/2,
        "zero-product-length": B-(f+d)/2+tau*th,
    }
    assert abs((e0+2*d-h)-(5*d-Ln)+d)==0
    assert e0+2*d-h+Lk-4*d==d-f-h
    assert e0-(4*d-Ln)==h-2*d
    assert e0+Lk-4*d==-f-d
    for label, number in vals.items():
        rows[label] = max(rows.get(label,number),number)
assert all(n<0 for n in rows.values())
for label,n in rows.items():
    print(f"{label}: {float(n):.12f} [{n}]")

def act(mat,z):
    a,b,c,d=mat
    return (a*z+b)/(c*z+d)
# exact complex arithmetic for the vertical line
def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def div(z,w):
    return tuple(v/(w[0]**2+w[1]**2) for v in mul(z,(w[0],-w[1])))
digit_pairs=zero_axes=phase_cells=vert=0
for b,r,d,s in permutations((5,7,11,13)):
    q1,q2=b*r,d*s
    L=q1*q2
    for e in (2,3,4,6):
        for h1,h2 in product(range(-4,5),repeat=2):
            j=h1*q2-h2*q1
            if j%e or j==0:
                continue
            n=j//e
            assert gcd(n,L)==1 if h1*h2 else gcd(n,L)>1
            if not h1*h2:
                zero_axes+=1
                if not h1:
                    assert h2%e==0 and n==-q1*(h2//e)
                else:
                    assert h1%e==0 and n==q2*(h1//e)
            for D_A in (1,2,3,4):
                if n%D_A == 0:
                    n0=n//D_A
                    assert h2%q2==(-e*D_A*n0*pow(q1,-1,q2))%q2
            digit_pairs+=1
        for D_A in (1,2,3,4):
            for t0 in range(-4,5):
                if not t0:
                    continue
                x=(-t0*e*D_A*pow(q1,-1,s))%s
                W=q1*d
                delta=pow(x*W,-1,s)
                assert (delta+pow(t0*e*D_A*d,-1,s))%s==0
                k=(x*delta*W-1)//s
                m=(x*W,k,s*W,delta*W)
                assert m[0]*m[3]-m[1]*m[2]==W
                C=s*s*W
                assert C==s*L
                for Y in (F(1,2),F(1),F(3,2)):
                    w=(-F(delta,s),1/(C*Y))
                    image=div((m[0]*w[0]+m[1],m[0]*w[1]),(m[2]*w[0]+m[3],m[2]*w[1]))
                    assert image==(F(x,s),Y)
                    vert+=1
                phase_cells+=1
print(f"32 corners; {digit_pairs} signed digit pairs, {zero_axes} zero inputs, "
      f"{phase_cells} prime labels, {vert} vertical-line scalings")
