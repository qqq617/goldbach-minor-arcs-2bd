# For each NONE shape: smallest DM3/DM4 exponent over all admissible configurations (deficit = how much an
# improvement of the spectral exponent would be needed), under variants.
import pickle,collections,sys
sys.path.insert(0,'.')
from y26none import feat
TH=7/64
def side(Psm,Prig,Osm,var):
    best=9
    for i,P in enumerate(Psm):
        rest=Psm[:i]+Psm[i+1:]+[x for x in Prig if x>1e-9]
        for K in set(Osm):
            Q=1-K; D=Q-P
            if D<0: return -9
            n=len(rest); tot=sum(rest)
            for msk in range(1,(1<<n)-1):
                z=sum(rest[j] for j in range(n) if msk>>j&1)
                if z<=D: continue
                base=-0.5+1.5*z+max(D/2,(0 if var=='th0' else TH)*z)+max(0.25-z,0)
                l3=0 if var=='noloss' else max(tot-0.5,0)
                best=min(best,base+l3)
                if 2*D<Q: best=min(best,base+(0 if var=='noloss' else max(Q-0.5,0)))
    return best
def deficit(a,var):
    om,l,eta,al,r,cs,cd,bs,bd=a
    W,V=feat(a)
    return min(side(W,[r,cd],V,var),side(V,[eta,bd],W,var))
if __name__=='__main__':
    sh=pickle.load(open(sys.argv[1],'rb'))
    for var in ('full','th0','noloss'):
        h=collections.Counter(min(0.2,round(deficit(a,var)+0.005,2)) for a in sh)
        print(var,'closed(<0):',sum(v for k,v in h.items() if k<=0),'/',len(sh),' hist:',sorted(h.items()))
