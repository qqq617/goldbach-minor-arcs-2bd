# Which untransferred tools cover the shapes that the transferred set (y26strict) misses?
import sys
sys.path.insert(0,'.')
import y26strict as S, y22, y15
from y13d import comps
old=y22._old
def run(t,eta,om,step=0.02):
    l=t+eta; who={}; bad=tot=0
    for ai in range(round(1/16/step)+1,round(0.25/step)+1):
        al=ai*step; ga=om-al
        if ga<0.06-1e-9: continue
        for cs,cd in comps(ga,step):
            for bs,bd in comps(t,step):
                tot+=1
                for r in y15.RS:
                    if r>al: continue
                    a=(om,l,eta,al,r,cs,cd,bs,bd)
                    if S.strict(*a): continue
                    k=old(*a) or 'NONE'
                    who[k]=who.get(k,0)+1
                    if k=='NONE': bad+=1
                    break
    print(f'l={l:.4f} omega={om:.2f} tot={tot} strict-missed by tool:',dict(sorted(who.items(),key=lambda x:-x[1])),flush=True)
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    for om in sys.argv[2].split(','): run(t,eta,float(om))
