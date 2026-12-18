from fractions import Fraction as F
from itertools import product
from math import gcd

aps=0
for P, a, cap in product((15,35,77,143), range(-30,31), (0,1,2,8,22,45,99,200,360)):
    got=sum(n%P==a%P for n in range(-cap,cap+1))
    assert got<=(2*cap)//P+1
    if 2*cap<P: assert got<=1
    aps+=1
harm=0
for d,f,J in product(range(-27,28),range(1,13),(1,2,3,7,16,28)):
    if d==0:continue
    LHS=sum(F(gcd(k*f,d),abs(k*f)) for k in range(-J,J+1) if k)
    MID=sum(F(gcd(k,d),abs(k)) for k in range(-J,J+1) if k)
    RHS=sum(F(2,j) for r in range(1,abs(d)+1) if d%r==0 for j in range(1,J//r+1))
    assert LHS<=MID<=RHS
    harm+=1
print(f'{aps} signed AP caps and {harm} zero-carrier harmonic sums')
ext=[('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),('.49995','.50000'),('.06245','.06250')]

for name,L,exp_c in [('active',F('.288'),1),('harmonic_or_inside',F('.322'),0)]:
    vals=[]
    for X,Y,D,p,e in product(*[tuple(map(F,a)) for a in ext]):
        N=X+Y; B=p+e-D; J=1-N-B; FF=N-B; U=B+J
        nu=D+L+exp_c*D-(N+J-F('.001'))+F('.004')
        main=F('.008')+F('2.5')*D+F('1.5')*L-1
        zero=main+D-J
        fake=L+U-1
        jL=main
        fake_2=L+D+U-(N+J-F('.001'))-1
        fake_3=L+D+N-(N+J-F('.001'))-1
        vals.append((nu,main,max(nu,0)+main,zero,fake,fake_2,fake_3))
    expected={'active':('.055560','-.059850','-.004290','-.087250','-.121900','-.558400','-.738400'),
              'harmonic_or_inside':('-.110500','-.008850','-.008850','-.036250','-.087900','-.524400','-.704400')}[name]
    got=tuple(map(max,zip(*vals)))
    assert got==tuple(map(F,expected))
    print(name, len(vals), list(map(float,got)))
