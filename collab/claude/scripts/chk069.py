"""复核 069 的两行分槽（单位 1/48，theta=7/32=10.5/48，左短 n=12）与 5.1/5.3 矛盾、D28 数值。"""
from fractions import Fraction as F
th=F(21,2)
def ok(n,q,b0,b1,b2):
    U0=n+q+8*b0+5*b1+2*b2
    return dict(q=q<n, diag=2*n+b1+2*b2<48, spec1=th+U0<96,
                spec2=U0+F(7,16)*(n-3*b0-b1+b2)<96, total=q+b0+b1+b2==27)
for name,f in [('row1',lambda v:(11,0,8+v,8-v)),('row2',lambda v:(11,8-v,0,8+v))]:
    good=[F(k,120) for k in range(1,481) if all(ok(12,*f(F(k,120))).values())]
    print(name,'v in [%.4f, %.4f] count %d'%(min(good),max(good),len(good)))
print('13/6=%.4f 35/12=%.4f'%(13/6,35/12))
l=F(9,16)
print('5.3: (12l-4)/5=%s vs 1-l=%s'%((12*l-4)/5,1-l),' 5.1: 4l-8/5=%s vs 3-5l=%s'%(4*l-F(8,5),3-5*l))
print('D28 best four:',float(F(1,4)*3+F(7,16)),'< 1.5')
print('070 alt (0,0,8,19)/48 nu->0: diag 2nu+8+38 =',8+38,'<48; spec1',th+8*0+5*8+2*19,'<96')
