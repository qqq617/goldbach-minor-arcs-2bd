"use strict";
const assert=(a,b)=>{if(!a)throw Error(b)};
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
function inv(a,m){let [r,s,v,t]=[m,mod(a,m),0,1];while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[v,t]=[t,v-q*t];}assert(r===1,"expected true unit");return mod(v,m);}
let crt=0, lines=0,mob=0, left=0;
for(const m of [3*5*7,5*7*11,7*11*13])for(const w of [4,8,9,10,12,14,16,18])if(gcd(m,w)===1) {
 for(let v=-15;v<=15;v++)for(let k=0;k<w;k++)for(let u=-9;u<=9;u++){
   const Delta=w*v-m*k;
   assert(mod(-Delta*inv(m,w),w)===k,"unique integer k alias");
   const a0=mod(u,m),b0=mod(v,m);
   assert(mod(w*b0,m)===mod(Delta,m)&&mod(-a0,m)===mod(-u,m),"projective output after scaling w");
   if(!Delta)assert(gcd(Delta,m)!==1,"global dual zero excluded");
   crt++;
 }
 for(let Delta=-2*m;Delta<=2*m;Delta++)if(Delta!==0) {
  let sum=0;
  let pp=[3,5,7,11,13].filter(p=>m%p===0);
  for(let mask=0;mask<8;mask++){let d=1,mu=1;for(let i=0;i<3;i++)if(mask>>i&1){d*=pp[i];mu=-mu;}
       if(Delta%d===0)sum+=mu;}
  assert(sum===Number(gcd(Delta,m)===1),"signed exact Mobius on nonzero Delta");
  mob++;
  for(const l of [-3,-1,0,1,3])if(gcd(Delta,m)===1){
    assert(mod((-l*Delta)*inv(Delta,m),m)===mod(-l,m),"exact line independent of true Delta");
    lines++;
  }
 }
 for(const d of [3,5,7,11,13].filter(p=>m%p===0)) for(let x=1;x<w;x++)if(gcd(x,w)===1)
 for(const be of [1,2,5,7])if(gcd(be,w)===1) {
   const A=101+2*m;
   const y=mod(A*inv(be*x,w),w),z=mod(x*inv(m/d,w),w);
   assert(mod(be*z*y*(m/d)-A,w)===0&&be*z*y*(m/d)-A!==0,"true left divisor recovery");
   left++;
 }
}
console.log({crt,lines,mob,left});