from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as F
from math import gcd, prod, tau
from cmath import exp

u,r = 5,7
C=u*r
Ps=(11,13,17,19)

def casemod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p

def ker(x,y,p):
    return p*((p-1)*(x==y)-1)/(p-1) if x and y else 0

def cfloor(y):
    return y.numerator//y.denominator

catalog = {}
for p,q in combinations(Ps,2):
    for a,b in product((-1,1),repeat=2):
        xi=F(a,p)+F(b,q)
        assert xi.denominator==p*q
        if casemod(xi,u) and casemod(xi,r):
            catalog[xi]=(p,q,a,b)
X=list(catalog)[::2]
assert len(X)>=8
X=X[:12]
B={z:complex((j*7)%9-4,(j*5+1)%7-3) for j,z in enumerate(X)}
L={p:{z:casemod(z,p) for z in X} for p in (u,r)}
Q=[[sum(B[z]*exp(tau*1j*(L[u][z]*x/u+L[r][z]*y/r)) for z in X)
    for y in range(1,r)] for x in range(1,u)]
Centr=lambda T,i,j:T[i][j]-sum(T[i])/(r-1)-sum(row[j] for row in T)/(u-1)+sum(map(sum,T))/((u-1)*(r-1))
U=[[Centr(Q,i,j) for j in range(r-1)] for i in range(u-1)]
T_direct=sum(abs(sum(U[i][j]*U[ii][j].conjugate() for j in range(r-1)))**2
             for i,ii in product(range(u-1),repeat=2))
M=[[sum(B[z] for z in X if L[u][z]==i+1 and L[r][z]==j+1)
    for j in range(r-1)] for i in range(u-1)]
P=[[Centr(M,i,j) for j in range(r-1)] for i in range(u-1)]
assert abs(sum(abs(x)**2 for row in U for x in row)
           -C*sum(abs(x)**2 for row in P for x in row))<1e-8
test={"all":0j,"u_edge":0j,"r_edge":0j,"adjacent":0j,"opposite":0j,"both_opp":0j}
d0=0
for x1,x2,x3,x4 in product(X,repeat=4):
    term=B[x1]*B[x2].conjugate()*B[x3]*B[x4].conjugate()*ker(L[u][x1],L[u][x4],u)*ker(L[u][x3],L[u][x2],u)*ker(L[r][x1],L[r][x2],r)*ker(L[r][x3],L[r][x4],r)
    test["all"]+=term
    if x1==x4:test["u_edge"]+=term
    if x1==x2:test["r_edge"]+=term
    if x1==x2==x4:test["adjacent"]+=term
    if x1==x3:test["opposite"]+=term
    if x1==x3 and x2==x4:test["both_opp"]+=term
    if x1-x2+x3-x4==0:
        d0+=1
        cts={p:sum(p in catalog[x][:2] for x in (x1,x2,x3,x4)) for p in Ps}
        assert all(k!=1 for k in cts.values())
        assert (L[u][x1]==L[u][x4])==(L[u][x3]==L[u][x2])
        assert (L[r][x1]==L[r][x2])==(L[r][x3]==L[r][x4])
assert abs(test["all"]-T_direct)<1e-7
assert abs(test["u_edge"]-u*r*r*sum(abs(B[z])**2*ker(L[u][z],L[u][z],u)*sum(abs(row[L[r][z]-1])**2 for row in P) for z in X))<1e-7
assert abs(test["r_edge"]-r*u*u*sum(abs(B[z])**2*ker(L[r][z],L[r][z],r)*sum(abs(v)**2 for v in P[L[u][z]-1]) for z in X))<1e-7
assert abs(test["adjacent"]-C*sum(abs(B[z])**2*B[z].conjugate()*ker(L[u][z],L[u][z],u)*ker(L[r][z],L[r][z],r)*P[L[u][z]-1][L[r][z]-1] for z in X))<1e-7
assert abs(test["opposite"]-C*C*sum(B[z]**2*P[L[u][z]-1][L[r][z]-1].conjugate()**2 for z in X))<1e-7
assert abs(test["both_opp"]-sum(B[z]**2*B[w].conjugate()**2*ker(L[u][z],L[u][w],u)**2*ker(L[r][z],L[r][w],r)**2 for z,w in product(X,repeat=2)))<1e-7

eps=(1,-1,1,-1)
fu=(1,0,0,1)
fr=(1,1,0,0)
E=list(combinations(range(4),2))
graphs=[]
for es in combinations_with_replacement(E,4):
    if [sum(v in e for e in es) for v in range(4)]==[2]*4:
        graphs.append(es)
assert len(graphs)==6
for es in graphs:
    for bases,diffs in product([(-3,1,2,4),(1,5,-4,2)],[(-2,0,7,3),(0,0,5,-3)]):
        xs=[F(0)]*4
        for (i,j),p,a,b in zip(es,Ps,bases,diffs):
            xs[i]+=F(eps[i]*a,p)
            xs[j]+=F(eps[j]*(-a+b),p)
        assert sum(eps[i]*xs[i] for i in range(4))==sum(F(b,p) for b,p in zip(diffs,Ps))
        assert xs[0]-xs[3]==sum(F((fu[i]-fu[j])*a+fu[j]*b,p) for (i,j),p,a,b in zip(es,Ps,bases,diffs))
        assert xs[0]-xs[1]==sum(F((fr[i]-fr[j])*a+fr[j]*b,p) for (i,j),p,a,b in zip(es,Ps,bases,diffs))
    if len(set(es))==4:
        supports=(sum(fu[i]!=fu[j] for i,j in es),sum(fr[i]!=fr[j] for i,j in es))
        assert sorted(supports) in [[2,2],[2,4]]

qA,qB=Ps[0]*Ps[1],Ps[2]*Ps[3]
codes_1=[a*Ps[1]+b*Ps[0] for a,b in product((-1,1),repeat=2)]
codes_2=[a*Ps[3]+b*Ps[2] for a,b in product((-1,1),repeat=2)]
for k1,k3,k2,k4 in product(codes_1,codes_1,codes_2,codes_2):
    gA,gB=k1-k3,k2-k4
    if gA and gB:
        assert gA*qB+gB*qA and gA*qB-gB*qA
    if (k1*qB-k4*qA)%u==0 and (k3*qB-k2*qA)%u==0:
        assert (gA*qB+gB*qA)%u==0
    if (k1*qB-k2*qA)%r==0 and (k3*qB-k4*qA)%r==0:
        assert (gA*qB-gB*qA)%r==0

vs=[v for v in product(range(-2,3),repeat=4) if any(v)
    and sum(a*pow(p,-1,C) for a,p in zip(v,Ps))%C==0]
elim=0
for v,w in combinations(vs,2):
    if all(v[i]*w[j]==v[j]*w[i] for i,j in combinations(range(4),2)):
        continue
    j=next(i for i in range(4) if v[i] or w[i])
    t=[w[j]*a-v[j]*b for a,b in zip(v,w)]
    assert t[j]==0 and any(t)
    if max(map(abs,t))>=min(Ps):continue
    rho=sum(F(a,p) for a,p in zip(t,Ps))
    assert rho and rho.numerator%C==0
    a,b=(v[j],v) if v[j] else (w[j],w)
    oth=sum(F(x,p) for i,(x,p) in enumerate(zip(b,Ps)) if i!=j)
    othm=casemod(oth,C)
    if gcd(a,C)!=1 or gcd(othm,C)!=1:continue
    assert (-a*pow(othm,-1,C))%C==Ps[j]%C
    elim+=1
assert d0 and elim
print(len(X)**4,"exact centered rectangle evaluations;",d0,"rational Δ=0;",
      len(graphs),"incidence graphs;",elim,"short-basis elimination/recovery tests")
