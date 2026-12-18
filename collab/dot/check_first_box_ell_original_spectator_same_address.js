"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,m){let r=m,s=mod(a,m),u=0,v=1;while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v];}assert.equal(r,1);return mod(u,m);}
let carriers=0,crt=0,n=0;
const ps=[11,13,17,19],m=ps.reduce((a,b)=>a*b,1);
for(let w=2;w<=10;w++)for(let z=2;z<=10;z++)if(w!==z)for(let y=1;y<w;y++)if(gcd(y,w)===1)for(let yp=1;yp<z;yp++)if(gcd(yp,z)===1)
for(let q=1;q<=7;q++)for(let k=-11;k<=12;k++){
 const C=23,M=1;
 if(gcd(C*M,w*z)!==1)continue;
 const l=mod(C*inv(M*m*y,w),w),l1=mod(C*inv(M*m*yp,z),z);
 const d=q*k*w*z+m*(l*z-l1*w);
 assert.equal(mod(d,w),mod(C*z*inv(M*y,w),w));
 assert.equal(mod(d,z),mod(-C*w*inv(M*yp,z),z));
 assert(mod(d,w)!==0||mod(d,z)!==0);
 for(const p of ps){const kp=mod(k,p);assert.equal(mod(d-q*w*z*kp,p),0);assert(d-q*w*z*kp!==0);carriers++;}
 for(let h=-2;h<=3;h++){
  const a=ps.reduce((S,p)=>S+mod(q*h*mod(k,p)*inv(m/p,p),p)/p,0);
  const b=mod(q*h*k,m)/m;
  assert(Math.abs(a-b-Math.round(a-b))<1e-10);crt++;
 }
}
let maxDistinct=-Infinity,maxSame=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 maxDistinct=Math.max(maxDistinct,q-z-s);
 maxSame=Math.max(maxSame,s+q-1000000);n++;
}
assert.equal(maxDistinct,-27340);assert.equal(maxSame,-137315);
console.log({carriers,crt,corners:n,maxDistinct,maxSame});
