"use strict";
const assert=(a,b)=>{if(!a)throw Error(b)};
const mod=(a,p)=>((a%p)+p)%p;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
const inv=(a,p)=>{for(let k=1;k<p;k++)if(mod(a*k,p)===1)return k;throw Error("expected actual unit");};
let transforms=0, ghosts=0, gates=0, aliases=0;
for(const r of [3,5,7,11])for(let w=1;w<=2*r;w++)if(gcd(w,r)===1)
for(const j of [-4,-1,0,1,4])for(let u=0;u<r;u++)for(let v=0;v<r;v++){
 let a=0,b=0,c=0,d=0;
 for(let q=0;q<r;q++)for(let t=0;t<r;t++){
   const original=Number(q!==0)*(Number(mod(t-q*w*j,r)===0)-1/r);
   const ghost=Number(q===0)*(1/r-Number(t===0));
   const phase=2*Math.PI*mod(u*q+v*t,r)/r;
   a+=original*Math.cos(phase);b+=original*Math.sin(phase);
   c+=ghost*Math.cos(phase);d+=ghost*Math.sin(phase);
 }
 const centered=Number(v!==0)*(r*Number(mod(u+v*w*j,r)===0)-1);
 assert(Math.hypot(a-centered,b)<1e-12,"actual signed positive shear");
 assert(Math.hypot(c+Number(v!==0),d)<1e-12,"whole harmonic exact q ghost");
 transforms++;ghosts++;
}
const ps=[11,13,17,19],m=ps.reduce((x,y)=>x*y,1);
for(const w of [4,6,8,9,10,12,15])for(let v=-16;v<=16;v++)for(let k=0;k<w;k++){
 const delta=w*v-m*k;
 assert(mod(-delta*inv(mod(m,w),w),w)===k,"true w alias even if q shares w");
 aliases++;
 for(const l of [-3,-1,0,1,3]){
  const u=l*delta;
  if(gcd(delta,m)===1&&mod(u,ps[0])===0)assert(l===0,"only zero short line remaining on r spike");
 }
}
for(let q=1;q<11*13;q++)for(let w=2;w<11;w++){
 assert(!(q%11===0&&q%13===0),"two ghosts cannot coexist");
 if(q%11===0){for(let x=0;x<w;x++){
   let h=0;for(let t=0;t<q;t++)if((x+w*t)%11===0)h++;
   assert(h===q/11,"exact w-unit lift share");
   gates++;
 }}
}
let line=-Infinity,small=false;
for(const sigma of [299890,300185])for(const z of [289950,290050])for(const qp of [562400,562500]){
 const H=z+qp+sigma-1000000,D=2*sigma+5400+H;
 assert(D<3*sigma,"three prime d only Schwartz tail");
 assert(sigma+sigma/2-z>0,"D divided by one prime still much longer than W");
 line=Math.max(line,-sigma+(qp-2*z)/2*2);
}
assert(line===-317290,"strict full four-factor squared line after linear normalization");
console.log({transforms,ghosts,gates,aliases,line});