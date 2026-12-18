"use strict";
const assert=(x,s)=>{if(!x)throw Error(s)};
const mod=(a,p)=>((a%p)+p)%p;
function char(p,a,k){
 const g={5:2,7:3,11:2,13:2}[p];
 if(mod(a,p)===0)return [0,0];
 let b=1;for(let i=0;i<p-1;i++){if(b===mod(a,p)){const x=2*Math.PI*i*k/(p-1);return [Math.cos(x),Math.sin(x)];}b=mod(b*g,p);}
 throw Error("generator");
}
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], add=([a,b],[c,d])=>[a+c,b+d], conj=([a,b])=>[a,-b], kMul=(a,s)=>[a[0]*s,a[1]*s];
const norm=([a,b])=>Math.hypot(a,b);
let modal=0,principalCusp=0,ghost=0;
for(const p of [5,7,11,13])for(const r of [5,7,11,13])if(r!==p) {
 const qs=Array.from({length:28},(_,i)=>i+1).filter(x=>x%p&&x%r),js=[-3,-2,-1,1,2,3].filter(x=>x%r);
 for(let t=1;t<p-1;t++) {
   const A=[], B=[];
   for(let k=0;k<r-1;k++){
     A[k]=qs.reduce((a,q)=>add(a,mul(conj(char(p,q,t)),char(r,q,k))),[0,0]);
     B[k]=js.reduce((a,j)=>add(a,char(r,j,k)),[0,0]);
   }
   let centered=[0,0];
   for(let alpha=0;alpha<r;alpha++) {
     let direct=[0,0];
     for(const q of qs)for(const j of js) direct=add(direct,kMul(conj(char(p,q,t)),Number(mod(q*j,r)===alpha)-1/r));
     let fourier=kMul(mul(A[0],B[0]),-1/r);
     if(alpha)for(let k=0;k<r-1;k++)fourier=add(fourier,kMul(mul(mul(A[k],B[k]),conj(char(r,alpha,k))),1/(r-1)));
     assert(norm(add(direct,kMul(fourier,-1)))<1e-10,"full signed q-j multiplier");
     centered=add(centered,direct);modal++;
     const main=alpha?1/(r-1)-1/r:-1/r;
     assert(Math.abs(main+(Number(!alpha)-1/r)/(r-1))<1e-14,"auxiliary principal finite center");
     principalCusp++;
   }
   assert(norm(centered)<1e-10,"primitive at true r prime");
 }
}
for(const p of [5,7,11,13])for(const w of [4,6,8,9,10,12])if(w%p)for(let q=p;q<=3*p;q+=p)
for(let x=0;x<w;x++){
 let count=0;for(let t=0;t<q;t++)if((x+w*t)%p===0)count++;
 assert(count===q/p,"exact ghost share");ghost++;
}
let ms=-Infinity,final=-Infinity;
for(const s of [299890,300185])for(const z of [289950,290050])for(const q of [562400,562500]){
 ms=Math.max(ms,1.5*s-500000+5400+2750);
 final=Math.max(final,(q-2*z)/2);
}
assert(ms===-41572.5&&final===-8700,"principal-spectator true power corners");
console.log({modal,principalCusp,ghost,ms,final});