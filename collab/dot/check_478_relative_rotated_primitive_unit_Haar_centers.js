"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=(x,p)=>(x%p+p)%p;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,p){for(let j=1;j<p;j++)if(mod(a*j,p)===1)return j;throw Error("inverse");}
const cis=(a,p)=>{const x=2*Math.PI*mod(a,p)/p;return [Math.cos(x),Math.sin(x)]};
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]], times=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const sc=(s,a)=>[s*a[0],s*a[1]];
const close=(a,b,m)=>assert(Math.hypot(a[0]-b[0],a[1]-b[1])<3e-9,m);
let signed=0,none=0,one=0,both=0,shared=0,zxi=0,swap=0,freed=0;
for(const [r,p,t1,t2] of [[5,7,11,13],[7,5,13,11],[7,11,5,13],[11,7,13,5]])
for(const eps of [-1,1])for(const k of [-3,-2,-1,1,2,3])
for(const C of [1,2,3,r,p,r*r,p*p,r*p,2*r*p,23,29,31]){
 if(gcd(C,t1*t2)!==1 || gcd(k,r*p*t1*t2)!==1)continue;
 for(let b=-13;b<=13;b++){
  const n=t2*b;if(gcd(n,C)!==1||mod(n+eps*k*C,t1)!==0)continue;
  const xr=C===1?0:inv(mod(n,C),C);
  const A=19;
  for(const q of [-2,-1,0,1,2]){
   const xi=mod(A*xr,C)+C*q,D=(n*xi-A)/C,D1=D+eps*k*xi,n1=n+eps*k*C;
   assert(Number.isInteger(D)&&D!==0&&D1!==0,"nonzero D");
   assert(n!==0 || C===1,"n axis");
   assert(D1*n-D*n1===eps*k*A,"fixed-shift numerator");
   assert(n1!==0,"neutral carrier");
   const rOK=mod(D1*n1,r)!==0,pOK=mod(D*n,p)!==0;
   const ru=rOK?mod(-n1*inv(mod(D1,r),r),r):0,pu=pOK?mod(-n*inv(mod(D,p),p),p):0;
   const er=rOK?1/(r-1):0,ep=pOK?1/(p-1):0;
   const Q=r*p;
   for(const h of [-3,-2,-1,1,2,3]){
    if(mod(h,r*p)===0||gcd(h,Q)!==1)continue;
    const sums=Array.from({length:4},()=>[0,0]);let nr=0,np=0;
    for(let a=0;a<Q;a++)if(gcd(a,Q)===1){
     const R=+(mod(D1*a+n1,r)===0),P=+(mod(D*a+n,p)===0),E=cis(-eps*h*a,Q);
     if(R)nr++;if(P)np++;
     [R*P,(R-er)*(P-ep),er*(P-ep),ep*(R-er)].forEach((z,i)=>sums[i]=plus(sums[i],sc(z,E)));
    }
    assert(nr===(rOK?p-1:0)&&np===(pOK?r-1:0),"conditional primitive means");
    const ar=rOK?cis(-eps*h*ru*inv(mod(p,r),r),r):[0,0],ap=pOK?cis(-eps*h*pu*inv(mod(r,p),p),p):[0,0];
    close(sums[0],times(ar,ap),"exact primitive CRT");
    close(sums[1],times(plus(ar,[er,0]),plus(ap,[ep,0])),"two centers");
    close(sums[2],sc(-er,plus(ap,[ep,0])),"passive r");
    close(sums[3],sc(-ep,plus(ar,[er,0])),"passive p");
    close(sums[0],plus(plus(sums[1],sums[2]),plus(sums[3],[er*ep,0])),"signed expansion");
    signed++;if(!rOK&&!pOK)none++;else if(rOK&&pOK)both++;else one++;
    if(gcd(C,Q)>1)shared++;if(xi===0)zxi++;if(r>p)swap++;
    }
    if(rOK)for(let f=1;f<r;f++){const j=mod(ru*inv(f,r),r);assert(j&&mod(j*f,r)===ru,"freed-prime permutation");freed++;}
   }
 }
}
assert(none>0&&one>0&&both>0&&shared>0&&zxi>0&&swap>0&&freed>0,"nonvacuity");
const scale=10000000, physical=3625, Fourier=13000, harmonic=10000, endpoint=10000, lowerS=1476450;
const exp=physical+Fourier+harmonic+endpoint-lowerS;
assert(exp===-1439825,"rational endpoint");
console.log(JSON.stringify({signed,none,one,both,shared,zxi,swap,freed,exponentNumerator:exp,denominator:scale}));