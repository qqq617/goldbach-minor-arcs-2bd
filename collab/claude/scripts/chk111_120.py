# Claude 049: checks for codex 111-120 + atlas of the 106-representation (x=log a, p=log P, t=log eb)
import math
th=7/64
def E113(u,t):
    h=u+t-1; z=max(u,t)
    return max(.5+.35*(1+2*h)+.25*z, .5+.375*(1+2*h)+(h+z)/8)
def c116(x,p,t): return 2*x+t<1 and (1+p+t)/2<1 and 5*p/4+1.5*x+t/2<1 and p/2+x+t<1
def spec117(x,p,t):
    w=x+p; h=w+t-1
    return -.5+1.5*x+max(h/2,th*x)+max(.25-x,0)+max(w-.5,0)
def c117(x,p,t): return p+t<1 and spec117(x,p,t)<0
print('113: u=t=1/2+th: ',[round(E113(.5+q,.5+q),6) for q in (0,1/66)], ' 3-prime', [round(v,7) for v in (E113(9/16,41/80),)])
print('    115 box', round(E113(.5115,.5145),6))
x,p,t=1/8,7/16,41/80
print('116 at 3-prime: diag %.6f weil %.6f ram %.6f; weil bound t<%.5f'%((1+p+t)/2,5*p/4+1.5*x+t/2,p/2+x+t,2*(1-5*p/4-1.5*x)))
print('117 spectral at x=1/8,p=7/16,t=9/16:', spec117(1/8,7/16,9/16))
print('120 term1 spec<=p+2x-3/4:',39/80+2/8-.75,'  term2 with x=5/32-rho: -2rho;  sqrt-err 1/8+27/32=',1/8+27/32)
print('119 log exponent 3/100+2(1-.999)-delta/2 =',round(.03+.002-(1-(1+math.log(math.log(2)))/math.log(2))/2,5),' sqrt err',1/8+1/2+1/16+9/32)
print('112 net savings', round(.0287*.24-.005-.00025,5), round(.02-.005-.00025,5))
# atlas: grid over x in (1/16,1/4], p in (1/2-x, 1-x), t in (1/2, 9/16]
N=120; tot=cov=0; unc=[]
for i in range(1,N+1):
  x=1/16+(3/16)*i/N
  for j in range(1,N):
    p=(.5-x)+(.5)*j/N
    if x+p>=1: continue
    for k in range(1,N+1):
      t=.5+(1/16)*k/N
      tot+=1
      ok = (x+p+t-1<0) or c116(x,p,t) or c117(x,p,t) or E113(x+p,t)<1
      if ok: cov+=1
      else: unc.append((x,p,t))
print('atlas: covered fraction %.3f of %d grid points'%(cov/tot,tot))
if unc:
  print(' uncovered: p+t-1 min %.4f ; x range [%.3f,%.3f]; p range [%.3f,%.3f]'%(min(p+t-1 for x,p,t in unc),min(u[0] for u in unc),max(u[0] for u in unc),min(u[1] for u in unc),max(u[1] for u in unc)))
  print(' all uncovered have p+t>=1 ?', all(p+t>=1 for x,p,t in unc))
below=[u for u in unc if u[1]+u[2]<1]
print(' uncovered below diagonal (p+t<1): %d ; x min %.4f ; min spec117 there %.4f'%(len(below),min(u[0] for u in below) if below else -1, min(spec117(*u) for u in below) if below else 0))
