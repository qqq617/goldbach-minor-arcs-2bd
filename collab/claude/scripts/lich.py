# Lichtman Prop 5.2 feasibility, exponents relative to x. theta=7/32, residue |a|~x.
import itertools
TH=7/32; EPS=1e-9
def ok(n,q1,q2,q3,alpha=1.0):
    if not (q1 < n-EPS): return False
    if not (2*n+q2+2*q3 < 1-EPS): return False
    if not (alpha*TH+n+q1+5*q2+2*q3 < 2-EPS): return False
    if not ((2*TH)*max(0.0,n+q3-q2)+n+q1+5*q2+2*q3 < 2-EPS): return False
    return True
def feasible(n,rigid,flex,alpha=1.0,step=0.0025):
    # rigid: list of piece sizes each placed whole in one bin; flex: mass split arbitrarily
    for assign in itertools.product(range(3),repeat=len(rigid)):
        b=[0.0,0.0,0.0]
        for s,i in zip(rigid,assign): b[i]+=s
        k=int(round(flex/step)) if flex>0 else 0
        for i in range(k+1):
            for j in range(k+1-i):
                f=[i*step,j*step,flex-(i+j)*step]
                if f[2]<-1e-12: continue
                if ok(n,b[0]+f[0],b[1]+f[1],b[2]+f[2],alpha): return True
    return False
def ns(): return [0.01*i for i in range(1,34)]+[1/3]
if __name__=='__main__':
    # sanity: fully flexible level
    for alpha in (0.0,1.0):
        lo,hi=0.5,0.7
        for _ in range(30):
            mid=(lo+hi)/2
            if all(feasible(n,[],mid,alpha,step=0.005) for n in ns()): lo=mid
            else: hi=mid
        print('alpha',alpha,'flexible level ~',round(lo,4),'expected',min((5-4*TH)/(8-6*TH),(5-alpha*TH)/8))
