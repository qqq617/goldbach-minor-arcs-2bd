#!/usr/bin/env node
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,b){if(b===1)return 0;let x=mod(a,b),y=b,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1)throw Error("nonunit");return mod(u,b)}
const chk=(a,m)=>{if(!a)throw Error(m)};
let joins=0,repeat=0,extra=0,zero=0,strict=0,weights=0;
for(const [p,pp,q,qp]of[[5,5,11,13],[5,7,11,13],[13,17,5,7]]){
 const Q=q*qp,P=p*pp,M=P*Q;
 for(const h of[-7,-3,-2,0,1,2,7])for(const hp of[-7,-3,-2,0,1,2,7])if(gcd(h,p*q)===1&&gcd(hp,pp*qp)===1)
 for(const d of[-9,-3,2,4,13])for(const sf of[-27,-12,-9,-3,1,2,17])if(gcd(d*sf,M)===1)
 for(const xi of[-q,-qp,-7,-2,0,1,3,9,qp]){
  let D=h*pp*qp-hp*p*q;
  chk(D!==0,"primitive product error");
  const a=mod(D*inv(d,M)-xi*P*inv(sf,M),M);
  for(const B of[-q*qp,-qp,-2,1,q,p*qp,q*qp]){
   const dir1=B*h*inv(d,p*q)*pp*qp-B*hp*inv(d,pp*qp)*p*q;
   const dir2=-xi*P*B*inv(sf,Q);
   chk(mod(dir1+dir2-B*a,M)===0,"signed B phase CRT even at shared p and nonunit B");
   joins++;if(p===pp)repeat++;if(gcd(B,M)>1)extra++;
  }
  let nu=(sf*D-d*P*xi)/(d*sf);
  if(Number.isInteger(nu)){
   chk(mod(nu-a,M)===0,"B completion sign");
   chk(xi%(Math.abs(sf)/gcd(sf,d))===0,"exact signed ξ divisor");
   if(xi)strict++;else zero++;
  }
 }
}
for(let lam=1;lam<88;lam++)for(const f of[1,2,3,9,11])for(const s of[-19,-7,-3,-1,1,2,3,12])for(const d of[-19,-12,-3,1,2,9]){
 const u=Math.abs(s*f)/gcd(s*f,d);
 chk(gcd(u,lam)*(gcd(s*f,d)**2)<=(gcd(f,d)*gcd(s,d))**2*gcd(f,lam)*gcd(s,lam),"genuine f/s gcd weights");
 weights++;
}
const den=4000000,v=x=>Math.round(den*x),rows=[];
for(const x of[.14995,.15005])for(const y of[.25995,.26005])for(const dd of[.199815,.20006])
for(const p of[.49995,.5])for(const e of[.06245,.0625])for(const ff of[0,.005])for(const LL of[0,.320]){
 const N=v(x)+v(y),D=v(dd),B=v(p)+v(e)-D,J=den-N-B,U=B+J,F=N-B,L=v(LL),f=v(ff),V=N-f;
 const H=v(.004)+L+2*D-U,X=v(.004)+L+2*D-V,BB=N+J-v(.001)-L;
 rows.push([v(.0035)+H+D/2+L/4-(V+J)/2-f,v(.0015)+H-D-L/2-f,
            v(.004)-BB+F+J+f,J+f+H-2*D,F+X-2*D,J-1.5*D,J-D-v(.0035),
            v(.006)+L-den/2,v(.006)+(V+L)/2-den/2]);
}
const hi=rows[0].map((_,i)=>Math.max(...rows.map(r=>r[i])));
hi[6]=Math.min(...rows.map(r=>r[6]));
const want=[-.00103,-.22434,-.03234,-.03334,-.03334,-.0722075,.02390,-.174,-.12895];
chk(hi.every((z,i)=>z===v(want[i])),JSON.stringify(hi.map(x=>x/den)));
console.log({joins,repeat,extra,zero,strict,weights,corners:rows.length,exact:hi.map(x=>x/den)});
