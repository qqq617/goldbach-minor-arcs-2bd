from itertools import product
from fractions import Fraction as Q
data = {
 "31.12":((159956,162637,283249,394159,499639,62334),(162287,168164),"ABCD",(73779,133239,146587)),
 "31.13":((145610,149377,305942,399070,496559,62413),(149028,160252),"EACD",(84464,102229,123909)),
 "31.15":((157480,167104,280719,394697,499983,62436),(166754,168071),"FBCD",(52716,132377,144918)),
 "31.17":((151864,164044,301612,382480,496292,61539),(173101,175701),"AEBCD",(73593,88974,115990,133917)),
 "31.19":((147242,152154,301403,399201,499206,54453),(151805,154808),"EAGCD",(92310,114775,129666,138444)),
 "31.20":((150773,159118,309114,380995,497484,61751),(175859,178589),"AEBCD",(72344,84847,113890,132321)),
 "47.10":((157492,165358,288773,388377,497759,61335),(165009,171067),"ABCD",(74223,127085,142278)),
 "47.11":((159337,167646,286913,386105,499189,61103),(167296,172556),"FBGCD",(50202,129649,142023,150670)),
 "47.19":((149861,150906,298968,400264,498808,61251),(150557,160145),"AEHGCD",(83781,101316,120059,130325,140083)),
}

tol=11
M=10**6

def gates(w,p,e,s):
    q=p+e
    f=w+s-q
    h=w+s+q-M
    return (f,M-w-q,M-2*w-s,2*M-2*w-q-2*s,s-3*f,2*h-s,
            2*M-w-q-4*s-2*max(0,Q(M,4)-s)-max(0,Q(11,17)*s-h),s)

for tag,(coords,ds,chars,cuts) in data.items():
    rows=list(product(*[(n-tol,n+tol) for n in coords]))
    wmin=coords[3]-tol
    acap=coords[1]-32
    if tag in ("31.13","31.19","47.19","31.20"):
        z=[]
        for (*_,w,p,e),d in product(rows,ds):
            for a in (acap,Q(p-d,2)):
                s=p-d-a+(e if tag=="31.20" else 0)
                z.append(gates(w,p,e,s))
        mins=tuple(map(min,zip(*z)))
        assert min(mins)>2000
        print("triple",tag,mins[:7])
    for trip in ((False,True) if tag in ("31.12","47.10") else (False,)):
        z=[]; gamma=[]; tops=[]
        for (*_,w,p,e),d in product(rows,ds):
            for a in ((acap,Q(p-d,2)) if trip else (d,)):
                sbase=a+e
                for b in (22000,e):
                    z.append(gates(w,p,e,sbase-b)[1:])
                t=p-a
                tops.append(wmin-t-20)
                gamma.append(t+e-wmin+20)
        mins=tuple(map(min,zip(*z)))
        assert min(mins)>=43 and min(tops)>50000
        print("e-cut",tag,trip,mins,min(tops),min(gamma),max(gamma))
    qmax=coords[4]+coords[5]+2*tol
    assert (qmax-ds[1]-wmin+20<0)==(tag!="47.11")
