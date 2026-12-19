// Rational exponent and actual pre-compact scale checks.
const assert=(x,m)=>{if(!x)throw Error(m)};
const E2=({b,u,w,z})=>-2*b+u+w+2*z+1800;
let corners=0,max=-Infinity;
for(const b of [0,3500])for(const u of [-500,225])for(const w of [-250,250])
for(const z of [-400000,-1400]){max=Math.max(max,E2({b,u,w,z}));corners++}
assert(max===-525,"true fixed costs");
const scale={s:147650,g:27250,physV:0,N1:-460,w:190,z:-1500,M:0,b:0};
const {s,g,physV,N1,w,z,M}=scale;
const W=4*s-g-N1+w,VD=3*s+z-M;
const Cstar2=1000000+W+VD-6*s, Xi2=4*s+Cstar2-2*VD, Nstar2=8*s+Cstar2-2*W;
assert(N1>=-500&&N1<=225,"high original N1 allowed");
assert(W>0&&VD>0&&Cstar2>0&&Xi2>0&&Nstar2>0,"actual integer apertures");
const V=g+2*s+physV,N1real=g+2*s+N1,Mreal=3*s+M;
const JB2=1000000+Mreal+V-6*s+2*scale.b;
const norm2=2*N1real+2*Mreal+Cstar2-JB2-12*s;
assert(norm2===-2*scale.b+(N1real-V)+w+z,"true old physical volume");
const ex2=E2({b:scale.b,u:N1real-V,w,z});
assert(ex2<0,"actual low regenerated v witness");
const res={corners,worst_num:max,denominator:2000000,witness:{W,VD,Cstar2,Xi2,Nstar2,ex2}};
if(typeof text==="function")text(res);else console.log(JSON.stringify(res));
