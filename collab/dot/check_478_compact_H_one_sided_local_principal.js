"use strict";
const mod=(x,m)=>(x%m+m)%m;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,m){if(m===1)return 0;let x=mod(a,m),y=m,s=1,t=0;while(y){const k=Math.floor(x/y);[x,y]=[y,x-k*y];[s,t]=[t,s-k*t];}if(x!==1)throw Error("nonunit");return mod(s,m);}
function cis(x,m){let y=2*Math.PI*mod(x,m)/m;return [Math.cos(y),Math.sin(y)];}
function add(x,y,t=1){x[0]+=y[0]*t;x[1]+=y[1]*t;}
function close(x,y){return Math.abs(x[0]-y[0])+Math.abs(x[1]-y[1])<1e-7;}
function K(a,b,c){const v=[0,0];for(let z=0;z<c;z++)if(gcd(z,c)===1)add(v,cis(a*z+b*inv(z,c),c));return v;}
function factorPart(c,ps){let b=1;for(const p of ps)while(c%p===0){c/=p;b*=p;}return b;}
function divis(ps){return Array.from({length:1<<ps.length},(_,m)=>{let b=1,mu=1;for(let j=0;j<ps.length;j++)if(m>>j&1){b*=ps[j];mu=-mu;}return {b,mu};});}
let fullRows=0,high=0,rescaled=0,shortK=0,zeroK=0,diags=0;
for(const ps of [[3,5,7,11],[3,7,5,11]]){
 const [r,p,t1,t2]=ps,R=r*t1,P=p*t2;
 for(const B0 of [[r],[t1],[r,t1]]){
  const B=B0.reduce((a,b)=>a*b),muB=(-1)**B0.length,phi=B0.reduce((a,b)=>a*(b-1),1);
  const dd=divis(B0);
  for(const C0 of [1,2,3,4,5,6,9,10,12,15,21,25,27,35,36]){
   if(gcd(C0,P)!==1)continue;
   const c=R*C0,J=factorPart(c,B0),c1=c/J;
   for(const m of [-R,-2*r,-17,-1,1,r,t1,2*t1,R,2*R]){
    if(!m)throw Error("zero index");
    for(const n of [-17,-7,-4,-1,1,4,7,17]){
     if(gcd(n,B)!==1)continue;
     const np=n*inv(P,c);
     let shift=[0,0];
     for(let x=0;x<J;x++)if(gcd(x,J)===1)add(shift,cis(np*inv(c1,J)*inv(x,J),J));
     let u=[0,0],units=0;
     for(let x=0;x<J;x++)if(gcd(x,J)===1){add(u,cis(m*inv(c1,J)*x,J));units++;}
     const rest=K(m*inv(J,c1),np*inv(J,c1),c1),fact=[(u[0]*shift[0]-u[1]*shift[1])/units,(u[0]*shift[1]+u[1]*shift[0])/units];
     const direct=[fact[0]*rest[0]-fact[1]*rest[1],fact[0]*rest[1]+fact[1]*rest[0]];
     if(J!==B){if(!close(direct,[0,0]))throw Error("prime-power principal");high++;continue;}
     fullRows++;
     const total=[0,0];
     for(const {b,mu} of dd){if(m%b!==0)continue;
       const D=P*B*B/b,level=(R/B)*D,m0=m/b;
       if(gcd(D,R/B)!==1||gcd(D,c1)!==1||c1%(R/B)!==0)throw Error("actual exact divisor");
       if(D*b!==P*B*B||b*m0!==m)throw Error("Bessel invariant");
       add(total,K(m0,n*inv(D,c1),c1),muB*b*(muB*mu)/phi);
       for(const k of [-2,-1,1,2])if(gcd(k,R)===1) {
        const x=cis(m*inv(k,R),R),y=cis(m0*inv(k,R/b),R/b);if(!close(x,y))throw Error("short k");
        shortK++;if(R/b===1)zeroK++;
       }
       const scalar1=(b/phi)/(c*Math.sqrt(P)),scalar2=(Math.sqrt(b)/phi)/(c1*Math.sqrt(D));
       if(Math.abs(scalar1-scalar2)>1e-12)throw Error("geometric factor");
       rescaled++;
     }
     if(!close(direct,total))throw Error("principal identity");
    }
   }
  }
 }
}
const denom=4000000, raw=12770+2550, theta=437500, losses=14800;
const one=raw+theta+losses-4*147645;
const both=raw+theta+losses+80000-8*147645;
if(one!==-122960||both!==-633540)throw Error("strict exponents "+one+" "+both);
const result={fullRows,high,rescaled,shortK,zeroK,denom,raw,one,both};
if(typeof text==="function")text(result);else console.log(result);
