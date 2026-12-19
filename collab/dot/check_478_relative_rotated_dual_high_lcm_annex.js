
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

const Q=15,T=77,ps=[2,3,5,13,17,19];
const Cs=[2,8,16,27,25,2*13,8*13,2*9,4*25,9*5,8*3,4*9*5,2*13*17];
function inspect(m,A,v,C){
 const c=Q*C,dm=gcd(m,C),dv=gcd(A*v,C),g=gcd(dm,dv),em=dm/g,ev=dv/g,e=em*ev,du=dm*ev;
 const raw=kl(m,A*v*inv(T,c),c);
 let ok=true,sgn=1,hasPartial=false,hasQboth=false,fac=1;
 for(const p of ps){
  const ex=(n)=>{let i=0;while(n%p===0){n/=p;i++;}return i;};
  const cm=ex(C),im=ex(dm),ivv=ex(dv);
  if(im===ivv) { if(cm&&im===cm){if(Q%p===0)hasQboth=true;else fac*=1-1/p;}continue;}
  if(Q%p===0||Math.max(im,ivv)!==cm||Math.min(im,ivv)!==cm-1)ok=false;
  else{sgn=-sgn;if(cm>1)hasPartial=true;}
 }
 if(!ok){eq(raw,[0,0]);return [0,0,0,0,0];}
 const c0=c/du;
 ck(Number.isInteger(c0)&&gcd(e,c0)===1,'residual CRT');
 ck(gcd(m/dm,C/du)===1,'m residual unit away Q');
 const rr=scl(kl(m/dm*inv(ev,c0),A*v/dv*inv(T*em,c0),c0),sgn*g*fac);
 eq(raw,rr);
 return [1,hasPartial?1:0,hasQboth?1:0,(em>1&&ev>1)?1:0,(dv>1&&gcd(A,dv)>1&&v%dv!==0)?1:0];
}
let cases=0,zero=0,partial=0,qshared=0,both=0,aShorter=0,endpoints=0;
for(const C of Cs)for(const m of [1,2,3,4,5,6,8,9,10,12,13,18,25,26,27,30,39,45,52,90,C,2*C])
for(const A of [1,2,4,13,17])for(const v of [1,2,3,4,5,9,10,13,15,27,39,65]){
 const [good,a,b,c,d]=inspect(m,A,v,C);
 cases++;zero+=1-good;partial+=a;qshared+=b;both+=c;aShorter+=d;
}
for(const dv of [1,2,3,4,6,8,9,13,27,36])for(const A of [1,2,4,13]){
 const d=dv/gcd(A,dv);
 for(const lim of [.25,.7,1,1.35,2.1,8.7,31.9]) {
  let n=0;for(let v=1;v<=lim;v++)if((A*v)%dv===0)n++;
  ck(n===Math.floor(lim/d)&&n<=lim/d,'true positive v progression');
  endpoints++;
 }
}
ck(partial>0&&qshared>0&&aShorter>0&&both>0&&zero>0,'all nontrivial subcases');
console.log({cases,zero,partial,qshared,both,aShorter,endpoints});
