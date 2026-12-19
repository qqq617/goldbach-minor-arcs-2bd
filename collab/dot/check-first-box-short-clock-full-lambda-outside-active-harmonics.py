from fractions import Fraction as Q
from itertools import product

def f(x):
    return Q(str(x))
a,b,c,d,e= (tuple(map(f,r)) for r in ((.14995,.15005),(.25995,.26005),(.199815,.20006),(.49995,.5),(.06245,.06250)))
m={}
for x,y,D,p,g in product(a,b,c,d,e):
    N=x+y; B=p+g-D; J=1-N-B; U=B+J; L=N+J-D
    v = {
      's-completion gap': D-J,
      'high p2 val >=2 ceiling': N+J-2*D,
      'p4 harmonic nonzero eta':f(.008)+Q(3,2)*(D+L)-1,
      'p4 harmonic eta zero':f(.004)+N+D-1,
      'p3 harmonic nonzero eta':f(.008)+D+Q(3,2)*L-1,
      'joint harmonic zero plateau':f(.004)+D+N+L/2-1,
      'q divides m correction':max(-D,Q(3,2)*L-1,U+L/2-1,N-D-1),
      'q divides m zero carrier':max(N+D-1,U+D-1,2*D-1),
      'smoothly restored fake rows':max(U-1,L-1,L+D-1,N+L-1,N+D-1),
    }
    for key,z in v.items():
      m[key]=max(z,m.get(key,z))
for key,z in m.items():
    print(f'{key}: {float(z):+.9f} ({z})')
    assert z < (f(.338) if key=='high p2 val >=2 ceiling' else -f(.003) if key=='s-completion gap' else 0)

# Exact finite signs: determine all local residues before evaluating e_c.
nrows=0
for lam,p,q in ((5,7,11),(8,11,13),(9,7,5),(20,13,11)):
    U=lam*p*q
    V=lam*q
    B0=17
    for d in (1,2,-3):
      for s in (1,2,-3):
        for gamma in (1,2):
          import math
          if math.gcd(d*s*gamma*B0,p*q)>1:continue
          b=lam*gamma*B0
          T0=2
          if math.gcd(T0,p*q)>1:continue
          shift=lam*B0*pow(s,-1,q)
          for v1 in range(V):
            y=(v1-shift)%V
            if math.gcd(y,V)!=1:continue
            ul=T0*pow(v1,-1,lam)%lam
            up=-b*pow(d,-1,p)%p
            uq=(-b*pow(d,-1,q)+T0*pow(y,-1,q))%q
            u=sum(uu*(U//P)*pow(U//P,-1,P) for P,uu in ((lam,ul),(p,up),(q,uq)))%U
            for h,eta in ((1,0),(3,2),(-7,5),(23,-11)):
              if h%p==0 or h%q==0:continue
              direct=Q(-h*u,U)+Q(-eta*v1,V)
              phase=Q(gamma*B0*h*pow(d,-1,p*q),p*q)+Q(-eta*B0*pow(s,-1,q),q)
              product=Q(-eta*y-T0*h*pow(p,-1,V)*pow(y,-1,V),V)
              assert (direct-phase-product).denominator==1
              nrows+=1
print(f'{nrows} signed finite phase checks')
