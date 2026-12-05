# Claude 055: checks for codex 150-156
import math, cmath, random
from fractions import Fraction as Fr
random.seed(4)
# 150: harmonic masses equal
h0=math.log(.035/.033)*math.log(.039/.037); u=.12; v=u*math.exp(h0)
print('150 h0=%.5f  v=%.5f  log(v/u)=%.5f'%(h0,v,math.log(v/u)))
# 151 exponent of (2)
delta=1-(1+math.log(math.log(2)))/math.log(2)
print('151 (2) exponent: 1/100+t0+eps0*log(2/t0)-delta/2 = %.5f (<-0.01)'%(0.01+1/200+0.001*math.log(400)-delta/2))
# 152
print('152 cost 3w/2+eta+gamma:',Fr(3,2)*Fr(3,5)+Fr(60,1000)+Fr(41,1000),' second example',Fr(900,1000)+Fr(60,1000)+Fr(30,1000)+Fr(20,1000))
# 153: sum of products of four Kloosterman sums at c1x,c2x,c1(x+t),c2(x+t), normalized by sqrt(P)
def kl(m,P):
    return sum(math.cos(2*math.pi*(x+m*pow(x,-1,P))/P) for x in range(1,P))/math.sqrt(P)
worst=0
for P in [101,131,157,199,251]:
    K=[kl(m,P) for m in range(P)]
    for _ in range(6):
        c1,c2=random.sample(range(1,P),2); t=random.randint(1,P-1); hh=random.randint(0,P-1)
        s=sum(K[c1*x%P]*K[c2*x%P]*K[c1*(x+t)%P]*K[c2*(x+t)%P]*cmath.exp(2j*math.pi*hh*x/P) for x in range(P))
        worst=max(worst,abs(s)/math.sqrt(P))
print('153 max |sum of 4 Kloosterman products|/sqrt(P) over tests: %.2f (bounded => square-root cancellation)'%worst)
# 154 exponents
w=Fr(91,144); r=Fr(1,16)
x=Fr(3,2)*w+r-1
print('154 x at omega=91/144, r=1/16:',x,'=1/96?',x==Fr(1,96))
for t in [Fr(1,16),Fr(1,8),Fr(1,4)]:
    print('   t=%s: r/2-x=%s, (w/2-t)-3x=%s, t/2-3x=%s, (w-t)/8-x=%s'%(t,r/2-x,w/2-t-3*x,t/2-3*x,(w-t)/8-x))
# 154: 152 box rescue
w2=Fr(6,10); t2=Fr(125,1000); r2=Fr(111,1000); x2=Fr(3,2)*w2+r2-1
print('154 152-box: x=',x2,' savings',[float(r2/2),float((w2/2+x2-t2)/4),float((x2+t2/2)/4),float((w2-t2)/8)],' min-x=',float(min(r2/2,(w2/2+x2-t2)/4,(x2+t2/2)/4,(w2-t2)/8)-x2))
# 155
def E(t,z,h): return -0.5+1.5*z+max(h/2,7*z/64)+max(0.25-z,0)+max(t-0.5,0)
print('155 cost alpha^{3/2}eH exponent: %.4f'%(1.5*0.570+0.125))
print('155 worst E_t(.252) with t=.5525,h=.1225: %.5f ; h-chi=%.4f ; 2*chi=%.3f<Z1=.252'%(E(.5525,.252,.1225),.1225-.124,2*.124))
grid=max(E(t,z,0.570+t-1) for t in [0.4336+i*0.001 for i in range(119)] for z in [0.124+j*0.001 for j in range(129)] if 0.570+t-1>=0)
print('   max E over t<=.5525, z in [.124,.252] at omega=.570: %.5f'%grid)
print('155 balanced counterexample: t=%.3f h=%.3f E_t(.2494)=%.5f; forward E_w(.47)=%.4f, a=.1<h; alpha*P\'=%.4f<1'%(0.062+0.499,0.570+0.561-1,E(0.561,0.2494,0.131),E(0.570,0.47,0.131),0.570+0.2496))
# 055: feasible region of the 155 method (single cutoff + canonical split), exponent-level
# constraints: chi<1/8, Z1>1/4, 2chi<Z1, h<chi, E_t(z)<0 on [chi,Z1], cost 3w/2+chi<1 (taking H=A^chi/e)
def feasible(w,t):
    h=w+t-1
    for chi in [i/2000 for i in range(1,250)]:
        if not (h<chi<0.125 and 1.5*w+chi<1): continue
        Z1=max(0.2501,2*chi+1e-4)
        zs=[chi+(Z1-chi)*k/50 for k in range(51)]
        if all(E(t,z,h)<0 for z in zs): return True
    return False
print('055 frontier of 155-type method (max t feasible for each omega):')
for w in [0.5625,0.57,0.58,0.59,0.60,0.61,0.62]:
    ts=[0.4336+i*0.001 for i in range(130)]
    ok=[t for t in ts if feasible(w,t)]
    print('   omega=%.4f: t up to %s'%(w,('%.4f'%max(ok)) if ok else 'none'))
