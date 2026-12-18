"use strict";
const assert=(x,s)=>{if(!x)throw Error(s)};
const mod=(x,p)=>((x%p)+p)%p;
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],add=([a,b],[c,d])=>[a+c,b+d],conj=([a,b])=>[a,-b],scale=(c,[a,b])=>[c*a,c*b],norm=([a,b])=>Math.hypot(a,b);
function char(p,a,k) {
 if(mod(a,p)===0)return [0,0];
 const g={5:2,7:3,11:2,13:2}[p];
 let b=1;
 for(let t=0;t<p-1;t++){if(b===mod(a,p)){const v=2*Math.PI*k*t/(p-1);return [Math.cos(v),Math.sin(v)];}b=mod(b*g,p);}
 throw Error("generator");
}
let finite=0,signs=0,gate=0;
for(const p of [5,7,11,13])for(let q=1;q<=2*p;q++)if(q%p)for(const j of [-2,-1,1,2]){
 for(let alpha=0;alpha<p;alpha++){
  let h=[-(Number(!alpha)-1/p)/(p-1),0];
  for(let k=1;k<p-1;k++)h=add(h,scale(1/(p-1),mul(mul(char(p,q,k),char(p,j,k)),conj(char(p,alpha,k)))));
  assert(norm(add(h,[-Number(mod(q*j,p)===alpha)+1/p,0]))<1e-12,"exact alpha zero and full principal center");
  finite++;
 }
}
for(const p of [5,7,11,13])for(let k=1;k<p-1;k++)for(let w=1;w<p;w++){
 let inv=1;while((w*inv)%p!==1)inv++;
 for(let x=-2*p;x<=2*p;x++){
  const lhs=conj(char(p,x*inv,k)),rhs=mul(char(p,w,k),conj(char(p,x,k)));
  assert(norm(add(lhs,scale(-1,rhs)))<1e-12,"primitive actual theta and w");
  if(x%p===0){assert(norm(lhs)===0,"equal-active zero");gate++;}
  signs++;
 }
}
let vol=-Infinity,floor=-Infinity,troom=Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500])for(const b of [0,5400])for(const g of [0,2750]){
 const F=z-q+s,H=z+q+s-1000000;
 vol=Math.max(vol,F+37500-s/4);
 floor=Math.max(floor,F+37500-s/4+Math.max(0,(b+g+s-z)/2));
 troom=Math.min(troom,z-b-g-H);
}
assert(vol===-9711.25&&floor===-568.75&&troom>129000,"exact new menu normalization");
console.log({finite,signs,gate,vol,floor,troom});