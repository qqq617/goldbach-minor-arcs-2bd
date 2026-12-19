"use strict";
const mod=(a,m)=>(a%m+m)%m;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,m){if(m===1)return 0;let x=mod(a,m),y=m,s=1,t=0;while(y){const q=Math.floor(x/y);[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}if(x!==1)throw Error("nonunit");return mod(s,m);}
function width(n,res,M){return Math.floor((n-res)/M)-Math.ceil((-n-res)/M)+1-Number(res===0);}
let roots=0,signRows=0,shared=0,gcdRows=0,nonzero=0,boxRows=0,wrapRows=0,bad=0;
for(const tuple of [[3,5,7,11],[5,7,3,13],[7,11,5,13]]){
 const [r,p,t1,t2]=tuple,Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T,i=r*inv(r,t1);
 for(const C0 of [2,3,4,6,8,9,12,16,18,21,25,36,42,45,49,56,63,81,84]){
  if(gcd(C0,P)>1)continue;
  const c=R*C0,c1=r*C0,c2=t1*C0,ib1=inv(p,c1),ib2=inv(t2,c2),iP=inv(P,c);
  for(const k of [-2,1,2])if(gcd(k,N)===1)
  for(const A of [2,4,8,16,26,36,42,128,292])if(gcd(A,N)===1)
  for(const eps of [-1,1]){
   const shift=eps*C0*inv(k,R),a0=gcd(A,c),cp=c/a0;
   if(C0%a0)throw Error("gcd support");
   for(let z=1;z<c;z++){if(gcd(z,c)!==1)continue;
    const zi=inv(z,c),d=mod(z+shift,c); roots++; if(gcd(R,C0)>1)shared++;
    if(d===0&&C0>1)throw Error("zero m alias");
    const ac=mod(A*zi*ib1,c1),bc=mod(A*zi*ib2,c2),du=inv(d-shift,cp);
    if(!ac||!bc||ac%r===0||bc%t1===0)throw Error("zero side");
    nonzero++;
    const wrong=gcd(d+shift,c)===1?A*inv(d+shift,c):null;
    for(const ja of [-1,0,1])for(const jb of [-1,0,1]){
     const av=ac+ja*c1,bv=bc+jb*c2,U1=p*av,U2=t2*bv;
     const j=(U1-U2)/C0;
     if(!Number.isInteger(j))throw Error("integer j");
     const u=U1-j*C0*i;
     if(mod(u-A*zi,c))throw Error("recombined box");
     if(mod(U1,a0)||mod(U2,a0)||mod(u,a0))throw Error("gcd divides both carriers");
     if(mod(u/a0-(A/a0)*du,cp))throw Error("reduced inverse");
     if(a0>1)gcdRows++;
     if(wrong!==null&&mod(u-wrong,c))bad++;
     for(const [m,h,lambda] of [[1,-1,2],[2,3,-1],[-1,4,2]]){
      const L=lambda*Q-eps*h*T;
      const original=m*(z+shift)-A*L*iP*zi;
      const locked=m*d+eps*h*av*t1-lambda*bv*r;
      if(mod(original-locked,c))throw Error("signed triple lock");
      signRows++;
     }
    }
   }
   // Original and relaxed reduced-period inverse rectangles; include many
   // wraps, arbitrary shifts, signed U, and drop only extra root unit gates.
   for(const j of [-2,0,2])for(const D of [1,Math.floor(cp/2),cp+2]){
     let count=0,sup=0;
     const U=Math.max(1,Math.floor(c/17));
     for(let d=-D;d<=D;d++) {
       if(gcd(d-shift,cp)===1){
        const rez=mod((A/a0)*inv(d-shift,cp)+j*(C0/a0)*i,cp);
        sup+=width(Math.floor(U/a0),rez,cp);
       }
       if(gcd(d-shift,c)===1){
        const rez=mod(A*inv(d-shift,c)+j*C0*i,c);
        count+=width(U,rez,c);
       }
     }
     if(count>sup)throw Error("drop-only reduced-period gates");
     if(cp===c&&count!==sup)throw Error("unit box equality");
     boxRows++;if(D>cp)wrapRows++;
   }
  }
 }
}
if(!shared||!gcdRows||!bad)throw Error("degenerate checker");
const scale=4000000,sig=147655,glate=40000;
const normalizedBase=4000+2550,losses=14800+1200,jlog=100000;
const main=normalizedBase+jlog+losses+4000-4*147645;
const error=normalizedBase+jlog+losses+5*sig+3*glate-1000000+4000;
if(main!==-464030||error!==-15175)throw Error("strict scale "+main+" "+error);
const result={roots,signRows,shared,gcdRows,nonzero,boxRows,wrapRows,wrongSignSensitive:bad,scale,main,error};
if(typeof text==="function")text(result);else console.log(result);
