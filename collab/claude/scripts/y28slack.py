# How much must the D31 window be widened to cover the residual?  For each residual shape find the minimal
# slack s such that some (nu, slot) choice satisfies the four conditions with right-hand sides relaxed by s.
import sys, pickle, itertools, collections
sys.path.insert(0,'.')
th=7/32
def need(a):
    om,l,eta,al,r,cs,cd,bs,bd=a
    W=sorted(cs+[1-om]+([round(al-r,6)] if al-r>1e-9 else []),reverse=True)
    mod=[x for x in bs+[eta,bd] if x>1e-9]
    nus=set(round(sum(W[i] for i in range(len(W)) if m>>i&1),6) for m in range(1,1<<len(W)))
    best=9
    for nu in nus:
        if nu>=1: continue
        for asg in itertools.product(range(3),repeat=len(mod)):
            q=[0,0,0]
            for x,g in zip(mod,asg): q[g]+=x
            q1,q2,q3=q
            v=max(q1-nu, 2*nu+q2+2*q3-1, th+nu+q1+5*q2+2*q3-2, 2*th*(nu+q3-q2)+nu+q1+5*q2+2*q3-2)
            best=min(best,v)
    return best
for f in sys.argv[1:]:
    sh=pickle.load(open(f,'rb'))
    h=collections.Counter(min(0.1,round(need(a)+0.005,2)) for a in sh)
    print(f.split('/')[-1],len(sh),sorted(h.items()))
