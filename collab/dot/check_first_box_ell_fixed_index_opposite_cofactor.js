// Both actual opposite-cusp convex old restorations and long-cofactor corners.
const old=[-1e10,-1e10,-1e10],cof=[-1e10,-1e10];let checks=0;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
  const U=2*z+4*s-1000000,base=32*(q-3*z+s);
  for(let j=1;j<=3;j++)for(const u of [0,U]){
    const v=base-89*j*s+32*Math.max(0,500000-(3-j)*s)
       +32*Math.max(0,u-(2-j)*s)+7*Math.max(0,U-u);
    old[j-1]=Math.max(old[j-1],v);checks++;
  }
  cof[0]=Math.max(cof[0],32*(q-z)-160*56800);
  cof[1]=Math.max(cof[1],64*(q-z+s-500000)-96*56800);
}
if(old.join()!=="-11571185,-22272900,-29770150"||
   cof.join()!=="-366400,-797760")throw Error('opposite cusp corners');
function mod(x,p){return (x%p+p)%p}
function inv(x,p){
  for(let a=0;a<p;a++)if(mod(a*x,p)===1)return a;
  throw Error('inverse');
}
function gcd(x,y){while(y){[x,y]=[y,x%y]}return Math.abs(x)}
const ex=(a,p)=>[Math.cos(2*Math.PI*a/p),Math.sin(2*Math.PI*a/p)];
let crt=0;
for(const L of [15,35,105,385])for(let v=2;v<=23;v++)if(gcd(v,L)===1){
  let Linv=inv(L,v);
  for(let A=1;A<=7;A++)for(const y of [-9,-4,-1,0,2,5,8]){
    let x=[0,0],z=[0,0];
    for(let b=1;b<v;b++)if(gcd(b,v)===1){
      const c=mod(-inv(L*b,v),v);
      const a=(1+L*b*c)/v;
      if(v*a-L*b*c!==1)throw Error('integer');
      const U=ex(A*b-y*c,v),G=ex(A*Linv*b+y*inv(b,v),v);
      x[0]+=U[0];x[1]+=U[1];z[0]+=G[0];z[1]+=G[1];
    }
    if(Math.hypot(x[0]-z[0],x[1]-z[1])>1e-8)throw Error('Fricke bar');
    crt++;
  }
}
console.log(checks,crt,old,cof);