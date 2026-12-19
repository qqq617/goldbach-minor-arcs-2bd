// Exact CRT/census checks and formal exponent. V8 or node.
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=(x,q)=>((x%q)+q)%q;
const gcd=(x,y)=>y?gcd(y,mod(x,y)):Math.abs(x);
const inver=(x,p)=>{for(let a=1;a<p;a++)if(mod(a*x,p)===1)return a;throw Error("unit");};
const p=3,r=5,t1=7,t2=11,Q=p*r;
let cases=0, cShared=0, d0Small=0,d1Small=0,xiZero=0,near0=0,near1=0,signs=new Set();
for(const A of [26,34,38,46,52,58,62,68])
for(let C=1;C<=55;C++) if(gcd(C,t1*t2)===1)
for(let n=-220;n<=220;n+=t2) if(gcd(n,C)===1)
for(const eps of [-1,1])for(const k of [-19,-17,-13,-1,1,13,17,19]) if(gcd(k,A)===1){
 const n1=n+eps*k*C;
 if(mod(n1,t1))continue;
 for(let xi=-75;xi<=75;xi++){
  if(mod(n*xi-A,C))continue;
  const D0=(n*xi-A)/C,D1=D0+eps*k*xi;
  if(mod(D0,p)===0||mod(D1,r)===0)continue;
  const u0=mod(-n*inver(D0,p),p),u1=mod(-n1*inver(D1,r),r);
  if(!u0||!u1)continue;
  let u=0;while(mod(u-u0,p)||mod(u-u1,r))u++;
  assert(u<Q&&gcd(u,Q)===1,"actual unit class");
  for(const ul of [u-Q,u,u+Q]){
   const F0=n+ul*D0,F1=n1+ul*D1,J=C+ul*xi;
   assert(n&&n1&&D0&&D1&&F0&&F1,"no divisor of zero");
   assert(mod(F0,p)===0&&mod(F1,r)===0&&gcd(J,Q)===1,"exact active gates");
   assert(F1-F0===eps*k*J,"genuine symmetry");
   for(const i of [0,1]) {
    const ni=i?n1:n, mi=ni*xi;
    assert(mi-A!==0&&mod(mi-A,C)===0,"nonzero product difference");
    const Di=(mi-A)/C;
    assert(Di===(i?D1:D0),"literal product read");
    const nr=ni-i*eps*k*C,Dr=Di-i*eps*k*xi,nr1=nr+eps*k*C;
    assert(nr===n&&Dr===D0&&nr1===n1,"recover common profile");
    assert(mod(nr,t2)===0&&mod(nr1,t1)===0,"never swaps neutral labels");
    assert(nr+ul*Dr===F0&&nr1+ul*(Dr+eps*k*xi)===F1,"never swaps moving labels");
    if(Math.abs(mi-A)<=A/4){assert(mi>0&&xi!==0,"thin product excludes zero");if(i)near1++;else near0++;}
   }
   cases++; if(gcd(C,Q)>1)cShared++;
   if(Math.abs(D0)<=5)d0Small++;
   if(Math.abs(D1)<=5)d1Small++;
   if(xi===0)xiZero++;
   signs.add([eps,Math.sign(k),Math.sign(xi)].join(","));
  }
 }
}
assert(cases>10000&&cShared>1000&&d0Small>0&&d1Small>0&&near0>0&&near1>0,"nonvacuity finite cases");
assert(225+250+250+2*(200+200+40+450-1500)===-495,"exact cap exponent");
const out={cases,cShared,d0Small,d1Small,near0,near1,xiZero,signConfigurations:signs.size,marginNum:-495,denominator:2000000};
if(typeof text==="function")text(out);else console.log(JSON.stringify(out));
