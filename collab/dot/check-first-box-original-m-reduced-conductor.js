"use strict";
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),mod=(a,b)=>(a%b+b)%b;
const unit=(q,i)=>gcd(q,i)===1;
const phi=q=>Array.from({length:q},(_,i)=>i).filter(i=>unit(q,i)).length;
function mu(n){let ans=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;ans=-ans;if(n%p===0)return 0}return n>1?-ans:ans;}
function ram(c,n){let s=0;for(let d=1;d<=c;d++)if(c%d===0&&n%d===0)s+=d*mu(c/d);return s;}
const inv=(x,q)=>{for(let i=0;i<q;i++)if(mod(x*i,q)===1%q)return i;throw Error("unit");};
const phase=x=>[Math.cos(2*Math.PI*x),Math.sin(2*Math.PI*x)];
let center=0,unitFibers=0,energy=0,small=0;
for(let c=1;c<=125;c++)for(let v=-48;v<=48;v++){
  const g=gcd(c,v),r=c/g,n=v/g;
  if(ram(c,v)*phi(r)!==mu(r)*phi(c))throw Error("center divisor ratio");
  center++;
  if(r<=2){if(ram(c,v)*r!==phi(c)*(r===1?1:-2))throw Error("single unit phase");small++;}
  if(r>1){
    const M=Array(r).fill(0);for(let x=0;x<c;x++)if(unit(c,x))M[x%r]++;
    if(M.some((y,i)=>unit(r,i)?y*phi(r)!==phi(c):y!==0))throw Error("unit fibers");unitFibers++;
  }
}
for(let r=3;r<=62;r++)for(let A=1;A<=17;A++)if(unit(r,A)){
 const u=Array.from({length:r},(_,i)=>i).filter(i=>unit(r,i));
 const w=u.map((v,i)=>(i%2?-1:1)*(1+(3*v+i*i)%13));
 const mean=w.reduce((a,b)=>a+b,0)/u.length;
 const want=r*w.reduce((a,x)=>a+(x-mean)**2,0);
 let got=0;
 for(let j=0;j<r;j++){
  let s=[0,0];for(let i=0;i<u.length;i++){const p=phase(-A*j*inv(u[i],r)/r);s[0]+=(w[i]-mean)*p[0];s[1]+=(w[i]-mean)*p[1];}
  got+=s[0]**2+s[1]**2;
 }
 if(Math.abs(want-got)>1e-6)throw Error("centered unit frame");
 energy++;
}
const ret={center,unitFibers,small,energy,twiceCutoffMinusOne:-1000,exponentDenominator:1000000};
if(typeof text==="function")text(ret);else console.log(ret);