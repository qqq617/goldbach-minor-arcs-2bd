from fractions import Fraction as F
def ok(n,q,b0,b1,b2):
    U0=n+q+8*b0+5*b1+2*b2
    return q<n and 2*n+b1+2*b2<32 and 7+U0<64 and U0+F(7,16)*(n-3*b0-b1+b2)<64
rows=[(lambda v:(14-v,2,v,0),14),(lambda v:(v,2,0,14-v),5),(lambda v:(14-v,0,v,2),9)]
for i,(f,n) in enumerate(rows):
    good=[F(k,100) for k in range(1,701) if ok(n,*f(F(k,100)))]
    print('row',i+1,'v in',float(min(good)),float(max(good)),'count',len(good))
cov=[F(k,1000) for k in range(1,7001) if not any(ok(n,*f(F(k,1000))) for f,n in rows)]
print('uncovered v in (0,7]:',[float(x) for x in cov][:10])
print('d=2 alt',ok(2,0,0,7,9))
# 062 checks
y=F(7,32); print('062 spec', -F(1,2)+F(3,2)*y+max((y-F(1,16))/2,F(7,64)*y)+(F(1,4)-y))
