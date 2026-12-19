
'use strict';
function ck(a,s){if(!a)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}ck(a===1,'nonunit');return mod(x,m);}
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const scl=(a,s)=>[a[0]*s,a[1]*s];
const tab=new Map();
function kl(a,b,m){
 if(!tab.has(m)){
  let t=[];for(let j=0;j<m;j++)if(gcd(j,m)===1)t.push([j,inv(j,m)]);
  const trig=Array.from({length:m},(_,j)=>[Math.cos(2*Math.PI*j/m),Math.sin(2*Math.PI*j/m)]);
  tab.set(m,[t,trig]);
 }
 let real=0,im=0;const [u,trig]=tab.get(m);
 for(const [j,r] of u){const [x,y]=trig[mod(a*j+b*r,m)];real+=x;im+=y;}
 return [real,im];
}
function eq(a,b){ck(Math.hypot(a[0]-b[0],a[1]-b[1])<1e-8,'CRT Kloosterman');}
let unitary=0,axis=0,vanish=0,deg=0,both=0;
const Q=15,T=77;
for(const d of [1,2,4,8,13,17])for(const c0 of [1,2,3,4,5,9,15])
 if(gcd(d,c0*Q)===1&&gcd(d*c0,T)===1) {
 const C=d*c0,c=C*Q;
 for(const t of [1,2,3,5,7])if(gcd(t,c0)===1)
 for(const v of [1,2,7,15,19])for(const A of [2,13,17]){
  const m=d*t,B=mod(A*v*inv(T,c),c),z=kl(m,B,c),k1=Q*c0;
  const w=mul(kl(0,A*v,d),kl(m*inv(d,k1),B*inv(d,k1),k1));
  eq(z,w);unitary++;
 }
}
for(const A of [2,4,13,17])for(const e3 of [0,1,2])for(const e5 of [0,1])
 for(const c0 of [1,2,4]){
 const C3=3**e3, C5=5**e5, C1=C3*C5,C=C1*c0,c=C*Q;
 for(const t of [1,2,4,7])for(const v of [1,2,3,4,5,9,15,25,30,45,225]){
  const m=C*t,B=mod(A*v*inv(T,c),c);
  const z=kl(m,B,c);axis++;
  if(e3&&e5)both++;
  if(v%C1!==0){eq(z,[0,0]);vanish++;continue;}
  let w=kl(0,A*v,c0);
  for(const [p,pow] of [[3,C3],[5,C5]]){
   const local=p*pow, scale=inv(c/local,local);
   const ap=mod(m*scale,local), bp=mod(B*scale,local);
   ck(ap%pow===0&&bp%pow===0&&gcd(ap/pow,p)===1,'p-adic factors and true unit');
   w=mul(w,scl(kl(ap/pow,bp/pow,p),pow));
  }
  eq(z,w);deg++;
 }
}
// Exact exponents in units of 1/(4*10^7).
let mxD=-Infinity,mxAxis=-Infinity,mxShort=-Infinity,corners=0;
for(const s of [1476450,1476550])for(const g of [272000,282500])
for(const b of [0,35000])for(const w of [-2500,2500])for(const z of [-2500,2500])
for(const n of [-5250,2500])for(const m of [-250,250])for(const v of [-250,250]){
 const ED=23*s-10000000-3*g-4*b+5*(w+z)-n-3*m-2*v-6*3880000+40000;
 const EY=20*s-40000000-4*b+2*(w+z+n-v)+40000;
 const short=14*s-20000000-2*g+2*(w-z-n+m);
 mxD=Math.max(mxD,ED);mxAxis=Math.max(mxAxis,EY);mxShort=Math.max(mxShort,short);corners++;
}
ck(mxD===-63850&&mxAxis===-10413500&&mxShort===148700,'exact exponent corners');
ck(vanish>0&&deg>0&&both>0,'local prime-power branches nonempty');
console.log({unitary,axis,vanish,deg,both,corners,mxD,mxAxis,mxShort,denom:40000000});
