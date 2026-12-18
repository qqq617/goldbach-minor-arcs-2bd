from fractions import Fraction as F
from itertools import product

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
a,th,cut=F(".018"),F(7,64),F(".153")
rows={}
def put(k,v):
    rows[k]=max(rows.get(k,v),v)
for x,y,d,pi,e in product(*frame):
    N=x+y;B=pi+e-d;f=N-B;h=N+d+pi+e-1
    G=f-a;K=B+3*d-N;Y=h+2*d
    E=a/2+h+d+(B+f)/2-3*N/2
    T=6*d-Y
    put("restore first constant",E+G/2-d)
    put("restore first product",E+G/2-d+(K+d-Y)/2+cut*th)
    put("full t low floor",2*d-(1-2*th)*T)
    for nM,i,local in product((1,2),(1,2),(False,True)):
        nm=f"M{nM} slot{i} local{int(local)}"
        M=nM*d
        W1=d if i==1 else 0
        W2=d if i==2 else 0
        U0=M+4*d-K-W1
        T0=T-W2
        m1=M-(W1 if local else 0)
        q2=2*d-(W2 if local else 0)
        F1=max(0,m1-(1-2*th)*U0) if m1 else 0
        F2=max(0,q2-(1-2*th)*T0)
        Ct=max(0,2*d-h-q2)
        Cj=G if m1==0 else 0
        put(nm+" wrap",max(m1-U0,q2-T0))
        put(nm+" norm constant",E-d+(Cj+Ct+F1+F2)/2)
        put(nm+" norm length",E-d+(Cj+Ct+M+5*d-K-Y)/2+cut*th)
        put(nm+" graph-comparison exponent",(G-M)/2)
for k,v in rows.items():
    assert v<0
    print(k,f"{float(v):.12f}",v)
assert max(v for k,v in rows.items() if k.endswith("norm length"))==F("-.060295625")
