# claude 078: independent exponent and region checks for codex notes 337, 340, 344, 386, 399.
# usage: python3 c078_review.py NAME [SEED]   with NAME in 337 340 344 386 399 all
import random, sys

def run_337(seed):
    th=7/64
    rng=random.Random(seed)
    W={}
    def upd(k,v,pt=()):
        if k not in W or v>W[k][0]: W[k]=(v,pt)
    cnt=0
    for _ in range(3000000):
        nu=rng.uniform(.5705,.5776); sig=rng.uniform(.281,nu/2); q=rng.uniform(.529,.5625)
        x=rng.uniform(.13392,min(sig,1-2*nu+sig))
        if 2*q+6*x+7/96<1.9997: continue
        z=nu-sig; w=1-x-nu
        if not (x<=sig<=z<=w): continue
        f=nu-q; h=nu+q-1
        al=max(.0001,2*nu+3*sig-2+.00005)
        c1= q<=.5347
        c2= al<=.016 and al+.00005<=f and (17/4+th)*al+sig/4-h<=-.0001
        if c1:
            upd('lowq 1/4+f/4-s',.25+f/4-sig); upd('lowq s/4-h',sig/4-h)
            upd('lowq main',nu+1.5*sig-1+max(0,10*sig-27*h)/134)
            continue
        if c2:
            upd('2f+h-s-a',2*f+h-sig-al); upd('2h-q',2*h-q); upd('th+f+h/2-s',th+f+h/2-sig)
            upd('main',nu+1.5*sig-1-al/2)
            upd('QA^a/N', q+al-nu)   # QA^alpha/N <= A^-.00005 ?
            continue
        cnt+=1
        upd('-q (want <-.5505)',-q,(x,sig,nu,q)); upd('x (want<.13763)',x,(x,sig,nu,q))
        upd('-nu (want<-.5749)',-nu,(x,sig,nu,q)); upd('-y (want<-.2869)',-sig,(x,sig,nu,q))
        upd('7x+eta/2 worst(eta=q-.5)',7*x+(q-.5)/2,(x,q))
    print('remaining',cnt)
    for k in sorted(W): print(k, round(W[k][0],6), [round(t,5) for t in W[k][1]])

def run_340(seed):
    th=7/64
    rng=random.Random(seed)
    worst={}
    def upd(k,v,pt):
        if k not in worst or v>worst[k][0]: worst[k]=(v,pt)
    N=400000
    for _ in range(N):
        eta=rng.uniform(0,.0625); pi=rng.uniform(111/256,.5); q=pi+eta
        if not (.547<=q<=.5625): continue
        xmax=(.9997-eta/2)/7
        if xmax<.13392: continue
        x=rng.uniform(.13392,xmax)
        if rng.random()<.2: x=xmax
        f=x-eta; h=x+pi+q-1; r=2*x-h; z0=2*pi+eta/2-1
        D=2-2*q-6*x; ys=7*x+eta-1; c=max(0,-ys)/2
        upd('z0min',-z0,(x,pi,eta)); upd('z0max',z0,(x,pi,eta)); upd('z0-x/2',z0-x/2,(x,pi,eta))
        upd('hmax',h,(x,pi,eta)); upd('-hmin',-h,(x,pi,eta)); upd('f max',f,()); upd('-fmin',-f,())
        upd('r-x+.0315',r-x+.0315,()); upd('x/2-r',x/2-r,())
        upd('Y<=S',f+2*th*(h+2*x)-h+c-D,(x,pi,eta))
        for g in (0,f/2,f):
            upd('shared1',3*x+q-1+th-x+(h-x)/2+th*(f-g),(x,pi,eta,g))
            upd('shared2',3*x+q-1+th+g-2*x+h/2+th*(f-g),(x,pi,eta,g))
        upd('fixed idx',3*x+q-1+th*f,())
        upd('zeroK compl',2*h-pi,())  # H^2/B
        zs=[0,z0,h,h-x/2,max(ys,0),rng.uniform(0,h)]+[k*h/40 for k in range(41)]
        for z in zs:
            if z<0 or z>h: continue
            d=2*th*max(0,z-max(ys,0))
            upd('row1',c+d+f-max(z,z0)-D,(x,pi,eta,z))
            if z>=z0:
                upd('row2',c+d+f+min(r-x,h-2*z)-D,(x,pi,eta,z))
            # direct: the full bound from (8)
            if z<=z0: v=f-z0
            else: v=max(f-z, f+min(r-x,h-2*z))
            upd('full',c+d+v-D,(x,pi,eta,z))
    for k in sorted(worst): print(k, round(worst[k][0],6), [round(t,5) for t in worst[k][1]])

def run_344(seed):
    th=7/64; rng=random.Random(seed); W={}
    def upd(k,v,pt=()):
        if k not in W or v>W[k][0]: W[k]=(v,pt)
    n=0
    for _ in range(3000000):
        x=rng.uniform(.13835,.14); pi=rng.uniform(.47,.5); eta=rng.uniform(.03,.0625); q=pi+eta
        if not (.545<=q<=.5625 and 6.5*x+2*pi+1.5*eta<=1.99972 and 97/14*x+eta/2<=.99972): continue
        n+=1; pt=(x,pi,eta)
        f=x-eta; h=x+pi+q-1; r=2*x-h; D=2-2*q-6*x; ys=7*x+eta-1; zs=f/2-max(0,r-4*x/7)
        for k,v in [('.045-eta',.045-eta),('.4825-pi',.4825-pi),('f-.095',f-.095),('.07585-f',.07585-f),
                    ('h-.2025',h-.2025),('.16585-h',.16585-h),('x/2-r',x/2-r),('r-x+.0275',r-x+.0275),('f-r',f-r),
                    ('2h-pi+.095',2*h-pi+.095),('2th(h+2x)-h+.069',2*th*(h+2*x)-h+.069),('.01345-ys',.01345-ys),
                    ('.0061-zs',.0061-zs),('zs-x/2',zs-x/2),('r+zs-x+.012',r+zs-x+.012),
                    ('Y<=S +.054',f+2*th*(h+2*x)-h-D+.054),('fixed idx+.009',3*x+q-1+th*f+.009),
                    ('f-zs-D+.00028',f-zs-D+.00028)]:
            upd(k,v,pt)
        for g in (0,f):
            upd('sh1+.0083',3*x+q-1+th-x+(h-x)/2+th*(f-g)+.0083,pt); upd('sh2+.0093',3*x+q-1+th+g-2*x+h/2+th*(f-g)+.0093,pt)
        for z in [zs,h-x/2,max(ys,0),h]+[k*h/50 for k in range(51)]:
            if z<0 or z>h: continue
            d=2*th*max(0,z-ys)
            upd('row1+.00021875',d+f-max(z,zs)-D+.00021875,pt+(z,))
            if z>=zs: upd('row2+.0003125',d+f+min(r-x,h-2*z)-D+.0003125,pt+(z,))
    print('n',n)
    for k in sorted(W): print(k, round(W[k][0],7), [round(t,5) for t in W[k][1]])

def run_386(seed):
    rng=random.Random(seed)
    W={};rows={}
    def upd(k,v,pt=()):
        if k not in W or v>W[k][0]: W[k]=(v,pt)
    n=0
    for _ in range(4000000):
        pi=rng.uniform(.4,.5); eta=rng.uniform(0,.0625); q=pi+eta
        if not .529<=q<=.5625: continue
        w=rng.uniform(.3442,.40); z=rng.uniform(.13938,.265); x=rng.uniform(.13938,z)
        y=1-x-z-w
        if not (x<=y<=z<=w): continue
        if x+w>q+.00021 or y+z>q+.00021 or y+w>.60: continue
        if not (w<=.365 or y+w<=q+.0005): continue
        n+=1
        h=q-w
        if w<=.365 and 3*z+h<=.9997: row,beta=1,z
        elif w<=.365 and 3*z+h>=.9997 and y+w>=q+.0005: row,beta=2,y
        else: row,beta=3,x+eta
        rows[row]=rows.get(row,0)+1
        pt=(row,x,y,z,w,pi,eta)
        upd('.10-h',.10-h,pt); upd('h+.0002-beta',h+.0002-beta,pt); upd('beta-.30',beta-.30,pt)
        upd('q+w-1',q+w-1,pt)
        upd('3b+q-w-.9998',3*beta+q-w-.9998,pt); upd('4b+q+w-1.9998',4*beta+q+w-1.9998,pt)
        upd('2b+q+w-1.4998',2*beta+q+w-1.4998,pt)
        upd('comb+.0001',(3*beta+h-1)/2+max(0,.25-beta)+max(0,beta+2*w-1)/2+.0001,pt)
        upd('w-.391',w-.391,pt)
    print('samples',n,'rows',rows)
    for k in sorted(W): print(k, round(W[k][0],6), [round(t,5) for t in W[k][1]])

def run_399(seed):
    rng=random.Random(seed)
    W={};cnt={'in':0,'box':0,'boxfail':0}
    def upd(k,v,pt=()):
        if k not in W or v>W[k][0]: W[k]=(v,pt)
    def cond2(x,y,z,w,pi,eta):
        q=pi+eta; B,C=sorted((x+y,z))
        D0=min(y,pi/3)-.0005; D1=min(q-w,pi-C)+.00015; V0=w-.13938
        return [2*w-C+pi-.9995, 2*(C+eta)-B+pi-.9995, 2*(B+eta)+pi/2-.99965,
                pi+.00015-(y+w/2+D0), 2*x+3*(D1+eta)-.99945,
                2*V0+2*pi-3*D0-eta-.9998, pi+2.5*V0-D0-.9998, pi+1.75*V0-1.25*D0-.25*eta-.7498]
    def base(x,y,z,w,pi,eta):
        q=pi+eta
        return (x<=y<=z<=w and .3746<=w<=.418 and x>=.13938 and y+w<=q+.0005 and .529<=q<=.5625
                and max(x+y,z)<=.3546 and x+w<=q+.00021 and y+z<=q+.00021)
    for it in range(6000000):
        pi=rng.uniform(.466,.5); eta=rng.uniform(.029,.0625)
        if rng.random()<.5:
            x=rng.uniform(.148,.152); y=rng.uniform(.158,.162); w=rng.uniform(.395,.402); box=True
        else:
            w=rng.uniform(.3746,.418); x=rng.uniform(.13938,.2); y=rng.uniform(x,.2); box=False
        z=1-x-y-w
        if not base(x,y,z,w,pi,eta): continue
        c=cond2(x,y,z,w,pi,eta); ok=max(c)<=0
        if box:
            cnt['box']+=1
            if not ok: cnt['boxfail']+=1; upd('boxfail',max(c),(x,y,z,w,pi,eta))
        if not ok: continue
        cnt['in']+=1
        q=pi+eta; B,C=sorted((x+y,z)); pt=(x,y,z,w,pi,eta)
        D0=min(y,pi/3)-.0005; D1=min(q-w,pi-C)+.00015; V0=w-.13938
        upd('.10-(q-w)',.10-(q-w),pt); upd('.01398-(x+w-pi)',.01398-(x+w-pi),pt)
        upd('x+eta-.2509',x+eta-.2509,pt); upd('q+w-.9805',q+w-.9805,pt)
        be=x+eta
        upd('3b+q-w',3*be+q-w-.9998,pt); upd('4b+q+w',4*be+q+w-1.9998,pt); upd('2b+q+w',2*be+q+w-1.4998,pt)
        upd('y-.1884',y-.1884,pt)
        # sec 3
        for d in [D1,pi/2,rng.uniform(D1,pi/2)] + [pi+.00015-B, pi+.00015-C]:
            if not (D1<=d<=pi/2): continue
            if B+d>=pi+.00015: beta=B+eta; tag='r1'
            elif C+d>=pi+.00015: beta=C+eta; tag='r2'
            else:
                beta=w; tag='r3'; upd('r3 w+d-q-.00015 (want>=0)',-(w+d-q-.00015),pt+(d,))
            upd('s3 2b+d '+tag,2*beta+d-.99965,pt+(d,)); upd('s3 b+q '+tag,beta+q-.9805,pt+(d,))
            upd('s3 d-.25',d-.25,pt+(d,))
        # sec 4
        if D0<=D1:
            for d in [D0,D1,rng.uniform(D0,D1)]:
                for s in [w/2,V0,rng.uniform(w/2,V0),d+eta+.00015]:
                    if not (w/2<=s<=V0 and .13938<=w-s): continue
                    if s>=d+eta+.00015:
                        upd('s4 single a',2*s+2*pi-3*d-eta-.9998,pt+(d,s)); upd('s4 single b',pi+2.5*s-d-.9998,pt+(d,s))
                        upd('s4 single c',pi+1.75*s-1.25*d-.25*eta-.7498,pt+(d,s))
                    else:
                        sig=d+eta; upd('s4 sig-.24023',sig-.24023,pt+(d,s))
                        if x+s+d>=pi+.00015: beta=x+s; tag='xs'
                        else: beta=y+s; tag='ys'
                        upd('s4 b+d>=pi '+tag, pi+.00015-(beta+d),pt+(d,s))
                        upd('s4 2b+sig '+tag,2*beta+sig-.9998,pt+(d,s)); upd('s4 b+q '+tag,beta+q-.995,pt+(d,s))
    print(cnt)
    for k in sorted(W): print(k, round(W[k][0],6), [round(t,5) for t in W[k][1]])

if __name__ == '__main__':
    name=sys.argv[1] if len(sys.argv)>1 else 'all'
    seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
    for p in ('337','340','344','386','399'):
        if name in (p,'all'):
            print('== check',p); globals()['run_'+p](seed)
