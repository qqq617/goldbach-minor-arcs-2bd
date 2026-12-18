"use strict";
const assert=(x,s)=>{if(!x)throw Error(s)};
const mod=(x,n)=>((x%n)+n)%n;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const inv=(a,n)=>{let [r,s,v,t]=[n,mod(a,n),0,1];while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[v,t]=[t,v-q*t];}assert(r===1,"expected unit");return mod(v,n)};
let hats=0, locks=0, overlap=0, mean=0;
for(const [r,rp,p,pp] of [[3,5,7,11],[5,7,11,13]]){
 const R=r*rp,M=p*pp;
 for(const w of [4,6,8,9,14])for(let q=2;q<=26;q++)if(gcd(q*w,R*M)===1){
  const c=q*w;
  for(const j of [-5,-1,0,1,4])for(let a=0;a<R;a++){
   let re=0,im=0;
   for(let x=0;x<R;x++){
    const H=(Number(x%r===0)-1/r)*(Number(mod(x-c*j,rp)===0)-1/rp);
    const phi=-2*Math.PI*mod(a*x,R)/R;
    re+=H*Math.cos(phi);im+=H*Math.sin(phi);
   }
   const phi=-2*Math.PI*mod(a*c*j*inv(r,rp),rp)/rp;
   const expected=Number(gcd(a,R)===1);
   assert(Math.hypot(re-expected*Math.cos(phi),im-expected*Math.sin(phi))<1e-12,"complete normalized centered Fourier");
   hats++;
  }
  for(const V of [p+pp,p-pp,2*p+pp])for(let a=0;a<R;a++)if(gcd(a,R)===1)
  for(let l=0;l<w;l++)for(const h of [-1,0,1]){
   const nu=h*c*R-a*c-(V*inv(M,c)+q*l)*R;
   assert(gcd(nu,R)===1&&(M*nu+R*V)%q===0,"exact outer lock");
   assert(mod((M*nu+R*V)/q*inv(R*M,w)+l,w)===0,"no inverse q at w");
   for(const j of [-2,0,3])assert(mod((a*c+nu)*j*inv(r,rp),rp)===0,"sign on j after Poisson");
   locks++;if(gcd(q,w)>1)overlap++;
  }
  for(let u=1;u<q;u++)for(const sg of [-1,1]){
   let re=0,im=0;
   for(let t=0;t<q;t++){const ph=2*Math.PI*mod(sg*u*inv(r,q)*t,q)/q;re+=Math.cos(ph);im+=Math.sin(ph);}
   assert(Math.hypot(re,im)<1e-12,"conditional q-fiber mean");
   mean++;
  }
 }
}
assert(overlap>0,"genuine composite q/w overlaps");
console.log({hats,locks,overlap,mean});