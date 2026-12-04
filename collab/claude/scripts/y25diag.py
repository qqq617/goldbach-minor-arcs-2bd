# Y25 diagnostic: record the gap shapes of y22 and classify why DM3 fails on them.
#  H1: DM3 without the (omega'-1/2)_+ term (what Y25 would buy)
#  H2: DM3 with the group length z free in (D, omega') (what finer factors would buy)
import sys, pickle
sys.path.insert(0,'.')
import y22, y15
GAPS=[]
_cov=y15.covered
def rec(*a):
    ok=_cov(*a)
    if not ok: GAPS.append(a)
    return ok
y15.covered=rec
TH=7/64
def E(z,D,om,drop):
    return -0.5+1.5*z+max(D/2,TH*z)+max(0.25-z,0)+(0 if drop else max(om-0.5,0))
def sides(a):
    om,l,eta,al,r,cs,cd,bs,bd=a
    ap=round(al-r,6)
    Wsm=sorted(cs+[1-om]+([ap] if ap>1e-9 else []),reverse=True)
    Vsm=sorted(bs+[1-l],reverse=True)
    return (Wsm,[r,cd],Vsm),(Vsm,[eta,bd],Wsm)
def test(a,drop,free):
    for Psm,Prig,Osm in sides(a):
        for i,P in enumerate(Psm):
            rest=Psm[:i]+Psm[i+1:]+[x for x in Prig if x>1e-9]
            for K in set(Osm):
                Q=1-K; D=Q-P; om=sum(rest)
                if free:
                    zs=[D+0.001+k*0.001 for k in range(int(max(0,(om-D)/0.001)))]
                else:
                    n=len(rest); zs=[sum(rest[j] for j in range(n) if m>>j&1) for m in range(1,(1<<n)-1)]
                for z in zs:
                    if z>D+1e-6 and E(z,D,om,drop)<-1e-6: return True
    return False
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(',')); oms=set(float(x) for x in sys.argv[2].split(','))
    y15.run(t,eta,oms=oms)
    c={(h1,h2):0 for h1 in (0,1) for h2 in (0,1)}
    Ds=[]
    for a in GAPS:
        c[(test(a,True,False),test(a,False,True))]+=1
    print('gaps',len(GAPS)); print('(dropTerm fixes, finerFactors fix):',c)
    pickle.dump(GAPS,open(sys.argv[3],'wb'))
