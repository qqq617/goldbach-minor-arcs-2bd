
'use strict';
function ck(t,s){if(!t)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}ck(a===1,'nonunit');return mod(x,m);}
const Q=15,T=77;
const ps=[2,3,5,11,13,17,19,23,29];
function sqf(x){return !ps.some(p=>x%(p*p)===0);}
function valuation(n,p){let a=0;while(n%p===0){a++;n/=p;}return a;}
let trueProfiles=0,roots=0,qShared=0,nonunitA=0,shortA=0,af=0,axes=0,invalidAstar=0,invalidE=0,falseGcd=0,trueGen=0,cross=0;
for(const C of [8,16,9,27,25,4*13,8*13,8*17,2*9,4*25,9*5,8*3,4*9*5,2*13*17])
for(const m of [1,2,3,4,5,6,8,9,10,12,13,18,25,26,27,30,C,2*C])
for(const A of [1,2,4,8,13,17,26,52,104,34])
for(const v of [1,2,3,4,5,8,9,10,13,15,17,27,39,65]){
 const dm=gcd(m,C),dv=gcd(A*v,C),g=gcd(dm,dv),em=dm/g,ev=dv/g,C0=C/(g*em*ev);
 if(!ps.every(p=>{const im=valuation(dm,p),iv=valuation(dv,p),e=valuation(C,p);return im===iv||(Q%p!==0&&Math.max(im,iv)===e&&Math.min(im,iv)===e-1);} ))continue;
 const ag=gcd(A,g),f=gcd(A/ag,ev),ev0=ev/f,ast=A/(ag*f),q=Q*C0,m0=m/dm,v0=A*v/dv/ast;
 ck(gcd(A,dv)===ag*f,'true (A,dv) decomposition');
 ck(Number.isInteger(v0)&&v===g/ag*ev0*v0,'actual positive index');
 ck(gcd(ast,q)===1&&gcd(f,q)===1&&gcd(ast,em)===1,'exact A* and f units');
 ck(gcd(ast*v0,em*C0)===1&&gcd(m0,ev*C0)===1,'actual residual gcd gates');
 ck(gcd(ev0,A/ag)===1&&gcd(em,f)===1,'fixed-f overlaps');
 if(ag>1)shortA++;
 if(f>1)af++;
 if(gcd(A,C)>1)nonunitA++;
 if(gcd(C0,Q)>1)qShared++;
 for(const x of [1,2,4,13,17])if(gcd(x,q)===1){
  const y=mod(x*em*inv(ev,q),q);
  const pre=m0*x*inv(ev,q)+ast*v0*inv(T*em*x,q);
  const post=m0*y*inv(em,q)+ast*v0*inv(T*f*ev0*y,q);
  ck(mod(pre-post,q)===0,'root rescaling with A*/f');
  roots++;
 }
 trueProfiles++;
}
for(const g of [1,2,3,8,13,26])for(const C0 of [1,2,4,5,13])
for(const em of [1,2,4,13,17,26])for(const f of [1,2,13])
for(const tv of [1,2,13,17])for(const A of [1,2,4,8,13,26,34,52]){
 const ev=f*tv,C=g*em*ev*C0;
 if(!sqf(em)||!sqf(ev)||gcd(em*ev,C0*Q*T)!==1||gcd(em,ev)!==1||gcd(C,T)!==1)continue;
 const ag=gcd(A,g);
 if(f!==gcd(A/ag,ev))continue;
 const ast=A/(ag*f);
 for(const m0 of [1,2,13,17])for(const v0 of [1,2,13,17]){
  const m=g*em*m0,v=g/ag*tv*v0;
  const raw=gcd(m,C)===g*em&&gcd(A*v,C)===g*ev;
  const pack=gcd(m0,ev*C0)===1&&gcd(ast*v0,em*C0)===1;
  ck(raw===pack,'converse arbitrary fixed-f profiles');
  if(gcd(ast,C0)>1){ck(!raw,'nonunit A* impossible');invalidAstar++;}
  if(gcd(ast,em)>1){ck(!raw,'bad em A* impossible');invalidE++;}
  if(!raw)falseGcd++;else trueGen++;
 }
}
function lcm(a,b){return a*b/gcd(a,b);}
for(const t of [1,2,3,5,6,13,26])for(const a of [1,2,4,13,26])for(const f of [1,2,13,26])
for(const tv of [1,2,3,13,17,26]){
 const d=lcm(t,a),q=d/gcd(d,f);
 ck((f*tv%d===0)===(tv%q===0),'exact e_v progression after f factor');cross++;
}
const P=[[2660000,1220000],[0,2550000],[0,3880000],[0,2915925],[964075,2915925]];
let max=-Infinity;
for(const [g,e] of P)if(g+e<=3880000&&g+2*e>=5100000){
 const val=20148700+14500+120000-4*g-8*e+2*Math.max(0,e-2915925);
 max=Math.max(max,val);
}
ck(max===-116800,'exact polygon endpoint');
ck(qShared>0&&nonunitA>0&&shortA>0&&af>0&&invalidAstar>0&&invalidE>0&&falseGcd>0&&trueGen>0,'all true examples');
console.log({trueProfiles,roots,qShared,nonunitA,shortA,af,invalidAstar,invalidE,falseGcd,trueGen,cross,max,denom:40000000});
