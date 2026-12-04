# Y26: dump and summarise the NONE shapes (missed by transferred estimates AND by every old tool).
import sys, pickle, collections
sys.path.insert(0,'.')
import y26strict as S, y22, y15
from y13d import comps
old=y22._old
def collect(t,eta,om,step=0.02):
    l=t+eta; out=[]
    for ai in range(round(1/16/step)+1,round(0.25/step)+1):
        al=ai*step; ga=om-al
        if ga<0.06-1e-9: continue
        for cs,cd in comps(ga,step):
            for bs,bd in comps(t,step):
                for r in y15.RS:
                    if r>al: continue
                    a=(om,l,eta,al,r,cs,cd,bs,bd)
                    if S.strict(*a) or old(*a): continue
                    out.append(a); break
    return out
def feat(a):
    om,l,eta,al,r,cs,cd,bs,bd=a
    ap=round(al-r,6)
    W=sorted(cs+[1-om]+([ap] if ap>1e-9 else []),reverse=True)
    V=sorted(bs+[1-l],reverse=True)
    return W,V
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    om=float(sys.argv[2])
    sh=collect(t,eta,om)
    pickle.dump(sh,open(sys.argv[3],'wb'))
    print('NONE',len(sh))
    c=collections.Counter()
    for a in sh:
        W,V=feat(a)
        c[(len(W),len(V))]+=1
    print('(#Wsmooth,#Vsmooth):',c.most_common(12))
    for a in sh[:: max(1,len(sh)//25)]:
        W,V=feat(a); om,l,eta,al,r,cs,cd,bs,bd=a
        print(f'al={al:.2f} r={r:.4f} cd={cd:.2f} bd={bd:.2f} | W={[round(x,3) for x in W]} V={[round(x,3) for x in V]}')
