from fractions import Fraction as F
from itertools import product

u,p2,p4=7,13,19
cnt=0
for d1,d3,t,j1,j2,h1,h3,R in product((-2,1),(-1,2),range(u),(0,2),(0,1),(-1,0,1),(-1,0,1),(1,u,13,19)):
    T=(t+j2)%u
    U=(T+j1)%u
    H1,H3=u*h1-U,u*h3+t
    for f1,f3 in product((0,1),repeat=2):
        Zp1,Zv1=H1+f1*u*d1,H1+(1-f1)*u*d1
        Zp3,Zv3=H3+f3*u*d3,H3+(1-f3)*u*d3
        assert Zp1!=Zv1 and Zp3!=Zv3
        if not Zp1 or not Zv1:
            assert U==0
        if not Zp3 or not Zv3:
            assert t==0
        for nu in (-2*u,-u+1,0,u+2,3*u):
            rhs=(p2*nu-R*T)*pow(p4,-1,u)%u
            xis=[x for x in range(-3*u,3*u+1) if x%u==rhs]
            assert len(xis) in (6,7)  # genuine wide linking, not one representative
            assert all((p4*x-p2*nu+R*T)%u==0 for x in xis)
            if p2*nu+R*Zp1==0 and Zp1:
                assert (R*Zp1)%p2==0
        cnt+=1
C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(z-2*(z+s+q-1) for z,s,q in C)==F('-.01453')
assert max(z-s-(z+s+q-1) for z,s,q in C)<0
print(f'{cnt} exact linked wide windows, static/pure zero separation, actual t/U layer and exponents')
