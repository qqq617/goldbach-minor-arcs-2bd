import sys, collections
sys.path.insert(0,'.')
from y13d import tools, comps, det, det2, E
from y14 import side_options
def gaps(t,eta,oms,step=0.02):
    l=t+eta; out=[]
    bcomps=comps(t,step)
    for om in oms:
        for ai in range(round(1/16/step)+1,round(0.25/step)+1):
            al=ai*step; ga=om-al
            if ga<0.06-E: continue
            for cs,cd in comps(ga,step):
                Wsm=cs+[1-om]
                for bs,bd in bcomps:
                    Vsm=bs+[1-l]
                    if det2(max(Wsm),max(Vsm)): continue
                    ok=None
                    for (L,h,Ls,f) in side_options(eta,Vsm,bd):
                        ok=tools(round(L,6),h,Ls,f,Wsm,[al],cd)
                        if ok: break
                    if not ok:
                        for (L,h,Ls,f) in side_options(al,Wsm,cd):
                            ok=tools(round(L,6),h,Ls,f,Vsm,[eta],bd)
                            if ok: break
                    if not ok:
                        b4=sum(sorted(Wsm)[-2:])+sum(sorted(Vsm)[-2:])
                        out.append((om,al,len(cs),cd,len(bs),bd,round(b4,3),tuple(cs),tuple(bs)))
    return out
if __name__!="__main__": pass
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(","))
    g=gaps(t,eta,[0.56,0.6,0.64,0.7,0.8])
    print('n gaps',len(g))
    for name,idx in [('omega',0),('alpha',1),('#c pieces',2),('c dust',3),('#b pieces',4),('b dust',5),('best4',6)]:
        c=collections.Counter(x[idx] for x in g); print(name,sorted(c.items()))
    c=collections.Counter(tuple(sorted(x[8],reverse=True)) for x in g); print('b shapes',c.most_common(12))
