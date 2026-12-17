from fractions import Fraction as F
from itertools import product

u,p2,p4,l1,l3=7,19,23,11,17
short=range(-3,4)
cnt=0
cases=set()
for e1,e2 in product(range(2),repeat=2):
    jrange1=range(u) if e1 else (0,)
    jrange2=range(u) if e2 else (0,)
    for R,z1,z3,n,x,j1,j2 in product((1,2,7,11,17,19,23,77),short,short,short,short,jrange1,jrange2):
        t=l3*z3%u
        U=-l1*z1%u
        T=(t+j2)%u
        if (U-T-j1)%u or (l3*p4*x-l1*p2*n+R*T)%u:
            continue
        if R%u:
            assert T==(l1*p2*n-l3*p4*x)*pow(R,-1,u)%u
            if not e1 and not e2:
                assert (l1*z1+l3*z3)%u==0
                assert bool(z1)==bool(z3)
                if z1 and z3:
                    assert R%u==(-p4*x*pow(z3%u,-1,u)-p2*n*pow(z1%u,-1,u))%u
                elif n and x:
                    assert l3%u==l1*p2*n*pow(p4*x%u,-1,u)%u
                else:
                    assert n==x==0
            elif e1 and not e2:
                C=(p4*x+R*z3)%u
                if C==0:
                    assert n==0
                    if z3:
                        assert R%u==-p4*x*pow(z3%u,-1,u)%u
                    else:
                        assert x==0
                else:
                    assert l3%u==l1*p2*n*pow(C,-1,u)%u
                cases.add(('left',bool(C),bool(z3)))
            elif e2 and not e1:
                C=(p2*n+R*z1)%u
                if C==0:
                    assert x==0
                    if z1:
                        assert R%u==-p2*n*pow(z1%u,-1,u)%u
                    else:
                        assert n==0
                else:
                    assert l1%u==l3*p4*x*pow(C,-1,u)%u
                cases.add(('right',bool(C),bool(z1)))
            else:
                assert j2==(T-t)%u and j1==(U-T)%u
        else:
            assert bool(n)==bool(x)
            if n:
                assert l3%u==l1*p2*n*pow(p4*x%u,-1,u)%u
        cnt+=1
assert ('left',False,True) in cases and ('left',False,False) in cases
assert ('right',False,True) in cases and ('right',False,False) in cases

# Nonempty pure-match zero obeying the proof's assumptions, with R having
# just one S-sized static prime, and neither pure nor static Z zero.
u,p2,l1,d=7,13,11,1
zs=11*(-3)
zp=zs+u*d
R=l1
n=-R*zp//(p2*l1)
assert p2*l1*n+R*zp==0 and zp%p2==0
assert zs and zp and zp%l1 and R%u
assert abs(n)<u
# A static zero plus exact pure zero would instead require
# p2|R*d; it fails in the one-static-prime R class.
assert (R*d)%p2

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(z-2*(z+s+q-1)+F('.0054') for z,s,q in C)==F('-.00913')
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
assert max(z-s-(z+s+q-1)+F('.0027') for z,s,q in C)<0
print(f'{cnt} exact dependent static/AP, rank-mask, bracket-zero and nonunit cases; nonempty exact pure-match swap and exponents pass')
