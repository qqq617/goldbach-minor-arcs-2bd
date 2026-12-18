// Exact arithmetic of the r-only square projection, not a test of signed cancellation.
const ok=(p,m)=>{if(!p)throw Error(m);};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const abs=a=>a<0n?-a:a;
const md=(a,b)=>((a%b)+b)%b;
let seed=842531,joint=0,checks=0,zeros=0,crossZeros=0,farZeros=0,shared=0,negative=0;
function rand(n){seed=(((seed^(seed<<13))>>>0));seed=(((seed^(seed>>>17))>>>0));seed=(((seed^(seed<<5))>>>0));return BigInt(seed%Number(n));}
const primes=[5n,7n,11n,13n,17n];
function run(A,t,t2,j,j2,mu,la,v,u) {
 if(A===0n || mu===0n || la===0n || gcd(t,j)!==1n || gcd(t2,j2)!==1n || gcd(A,t*t2)!==1n)return;
 const D=t*mu*la-A,D2=t2*mu*la-A;
 if(D===0n||D2===0n||D%j!==0n||D2%j2!==0n)return;
 const u2=u+v,U=j*u-t*mu,U2=j2*u2-t2*mu;
 const C=j*j2*v-mu*(t2*j-t*j2),g=gcd(j,j2);
 ok(C===j*U2-j2*U,"wrong relative sign");
 const g0=gcd(g,mu*la);
 ok(A%g0===0n && (t2-t)%(g/g0)===0n,"common divisor and A valuation");
 if(C===0n){
  ++zeros;
  ok(mu%(j/g)===0n&&mu%(j2/g)===0n&&g*g*abs(mu)>=j*j2,"zero-carrier square lower bound");
  if(t!==t2){++crossZeros;ok(g<=abs(t2-t)*gcd(A,mu*la),"missed A-supported large gcd");}
 } else if(v<0n)++negative;
 if(t===t2)++shared;
 for(const r of [3n,19n,23n,31n]) {
  if(gcd(r,A*j*j2*mu)!==1n)continue;
  if(U%r===0n&&U2%r===0n){++joint;ok(C%r===0n,"lost true common r");if(v!==0n&&C===0n)++farZeros;}
 }
 ++checks;
}
for(let i=0;i<150000;i++){
 const t=primes[Number(rand(5n))],t2=primes[Number(rand(5n))];
 const j=1n+rand(70n),j2=1n+rand(70n),mu=rand(141n)-70n,la=rand(141n)-70n;
 const A=md(t*mu*la,j)+j*(1n+rand(65n)),v=rand(101n)-50n,u=rand(141n)-70n;
 run(A,t,t2,j,j2,mu,la,v,u);
}
for(const g of [2n,8n,31n,37n,41n])for(const [x,y] of [[1n,1n],[1n,2n],[2n,3n],[3n,5n]]) {
 const t=7n,t2=11n,j=g*x,j2=g*y,mu=g*x*y,la=91n,A=5n*g*x*y;
 const v=t2*x-t*y,u=t*y+23n;
 run(A,t,t2,j,j2,mu,la,v,u);
}
ok(checks>100 && joint>0 && crossZeros>0 && shared>0 && negative>0,"missing exact profiles");
const D=1000000,sMax=147655,gMin=27200;
const Jstar4=(1*D+gMin-sMax-2000);  // 4 log_A(sqrt(J*)) lower
const Jg4=Jstar4-4*(500+3000), ratio4=Jg4-4*20000;
ok(Jg4===863545&&ratio4===783545&&ratio4>4*sMax,"wrong exact zero exclusion");
console.log({checks,joint,zeros,crossZeros,farZeros,shared,negative,Jg4,ratio4,denominator:4*D});
