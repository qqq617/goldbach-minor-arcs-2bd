#!/usr/bin/env node
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,b){if(b===1)return 0;let x=mod(a,b),y=b,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1)throw Error("nonunit");return mod(u,b)}
const chk=(a,m)=>{if(!a)throw Error(m)};
let solutions=0,forced=0,nontriv=0,restored=0;
for(const [p,pp,q,qp]of[[5,5,11,13],[5,7,11,13],[13,17,5,7]]){
 const P=p*pp,R=p*q,Rp=pp*qp,M=R*Rp;
 for(const d of[-24,-9,-3,1,2,12,13])for(const sf of[-30,-11,-9,-3,-1,1,2,6,19])if(gcd(d*sf,M)===1)
 for(let xi=-140;xi<=140;xi+=2)if(xi!==0&&xi%(Math.abs(sf)/gcd(sf,d))===0)
 for(const hp of[-11,-4,-2,1,2,9])if(gcd(hp,Rp)===1){
  const K=d*P*xi/sf,ad=Math.abs(d),r=mod((K+hp*R)*inv(Rp,ad),ad);
  chk(Number.isInteger(K),"actual divided carrier");
  for(let h=-80;h<=80;h++)if(gcd(h,R)===1){
   const D=h*Rp-hp*R,nu=(D-K)/d;
   chk((mod(h,ad)===r)===Number.isInteger(nu),"true full d congruence");
   if(Number.isInteger(nu)){
    chk(nu*d*sf===sf*D-d*P*xi,"unique signed ν");solutions++;
    if(gcd(sf,d)>1)nontriv++;
   }
   forced++;
  }
 }
 for(const l of[1,2,3,4,9,13,17,20])if(gcd(l,p*q)===1)
 for(const b of[-7*q,-p,-q,p,q,p*q])for(const sf of[-23,-3,1,2,7])if(gcd(sf,p*q)===1)
 for(let a=-15;a<=15;a++)if(gcd(a,l*q)===1){
  const y=a-l*b*inv(sf,q);
  if(b%q===0)chk(mod(y-a,l*q)===0&&inv(y,l*q)===inv(a,l*q),"true fully degenerate q direction");
  restored++;
 }
}
const den=4000000,v=x=>Math.round(den*x),rows=[];
for(const x of[.14995,.15005])for(const y of[.25995,.26005])for(const dd of[.199815,.20006])
for(const p of[.49995,.5])for(const e of[.06245,.0625])for(const ff of[0,.005])for(const LL of[.235,.338]){
 const N=v(x)+v(y),D=v(dd),B=v(p)+v(e)-D,J=den-N-B,U=B+J,F=N-B,L=v(LL),f=v(ff),V=N-f;
 const H=v(.004)+L+2*D-U,X=v(.004)+L+2*D-V,BB=N+J-v(.001)-L;
 rows.push([v(.0035)+H+D/2+L/4-(V+J+F)/2-f,v(.0035)+H+L/4-(V+J)/2-f,
            v(.0015)+H-D-L/2-f,v(.004)-BB+F+J+f,J+f+H-2*D,F+X-2*D,
            H-F,v(.006)+L-den/2,v(.006)+(V+L)/2-den/2,V-L-D]);
}
const hi=rows[0].map((_,i)=>Math.max(...rows.map(r=>r[i])));
hi[6]=Math.min(...rows.map(r=>r[6]));
const want=[-.00236,-.07856,-.21534,-.01434,-.01534,-.01534,.001215,-.156,-.11995,-.024715];
chk(hi.every((z,i)=>z===v(want[i])),JSON.stringify(hi.map(x=>x/den)));
console.log({solutions,forced,nontriv,restored,corners:rows.length,exact:hi.map(x=>x/den)});
