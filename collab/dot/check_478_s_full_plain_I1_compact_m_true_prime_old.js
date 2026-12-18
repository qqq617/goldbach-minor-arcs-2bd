// Exact integer normalizer tests; small numerical checks for a real Gram;
// exact integer twentieth-million box arithmetic (reported at 2e6).
const assert = (c, s) => { if (!c) throw Error(s); };
const det = ([a,b,c,d]) => a*d-b*c;
const adj = ([a,b,c,d]) => [d,-b,-c,a];
const mul = ([a,b,c,d],[e,f,g,h]) => [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const divide = (M,d) => M.map(v => {assert(v%d===0n,"nonintegral matrix");return v/d;});
const inG = (M,q) => det(M)===1n && M[2]%q===0n;
const gcd = (a,b) => b===0n ? a : gcd(b,a%b);
function wl(q,B,n) {
  assert(q%B===0n && gcd(B,q/B)===1n,"not exact divisor");
  const c=q/B;
  let d=1n;
  while ((B*d-1n)%c!==0n) ++d;
  d+=BigInt(n)*c;
  const b=(B*d-1n)/c;
  const M=[B,b,q,B*d];
  assert(det(M)===B,"wrong W determinant");
  return M;
}
const rows = [[7,11,13,17],[11,19,5,23],[13,17,19,23],[29,31,37,41]];
let matrices=0;
for(const [r,p,t1,t2] of rows.map(row=>row.map(BigInt))) for(const a of [1n,4n,6n,9n,16n,27n,36n,49n,125n,121n]) {
  const N=r*p*t1*t2,q=a*N,R=a*r*t1;
  if(gcd(a,N)>1n)continue;
  for(const ell of [r,p,t1,t2]) for(const n of [-3,-1,0,1,2,4]) {
    const q0=q/ell;
    const wp=wl(q,ell,n);
    const swap=[wp[0]/ell,wp[1],wp[2]/ell,wp[3]];
    assert(inG(swap,q0),"W_p a(1/sqrt p) outside lower group");
    const Wsquare=divide(mul(wp,wp),ell);
    assert(inG(Wsquare,q),"W_p squared outside full group");
    const B=R%ell===0n?R/ell:R;
    const w=wl(q,B,n);
    const old0=wl(q0,B,-n);
    const diagConj=[w[0],ell*w[1],w[2]/ell,w[3]];
    assert(inG(divide(mul(w,adj(old0)),B),q0),"lift 0 wrong exact cusp");
    assert(inG(divide(mul(diagConj,adj(old0)),B),q0),"lift 1 wrong exact cusp");
    if(R%ell===0n){
      const W=wl(q,R,1-n);
      assert(inG(divide(mul(mul(wp,w),adj(W)),R),q),"wrong coprime product order");
      assert(inG(divide(mul(mul(w,wp),adj(W)),R),q),"wrong reversed coprime product");
    }
    for(const primitive of [ell,ell * (B%ell===0n?1n:B),q0*ell]){
      const j=q/primitive;
      assert(gcd(j,ell)===1n,"bad away dilation");
      const newW=[wp[0],j*wp[1],wp[2]/j,wp[3]];
      const ref=wl(primitive,ell,-n);
      assert(inG(divide(mul(newW,adj(ref)),ell),primitive),"new cusp changes primitive W_p");
    }
    ++matrices;
  }
}
let gramCases=0;
for(const ell of [5,7,11,13,23,29,41,67,97,149,997]) for(const lam of [-2,-1.5,-.1,0,.6,1.8,2]){
  const root=Math.sqrt(ell), g=ell+1, eta=root*lam/g,d=1/(g*(1-eta**2)),c=-eta*d;
  assert(Math.abs(g*d+root*lam*c-1)<2e-14 && Math.abs(g*c+root*lam*d)<2e-14,"inverse Gram");
  // Orthonormalize explicitly in Gram measure, first f0 then f1 - eta f0.
  for(const opp of [0,1]) for(const v of [0,1,2]) {
    const coef=[1,lam,lam*lam-1], col0=coef[v],col1=v===0?0:root*coef[v-1];
    const [right0,right1]=opp?[col1,col0]:[col0,col1];
    const projected=right0/g-eta*(right1-eta*right0)/(g*(1-eta**2));
    assert(Math.abs(projected-d*right0-c*right1)<5e-13,"right scalar differs from orthonormal projection");
    const bound=opp?(v===0?ell**(-1.5):ell**(-.5)):1/ell;
    assert(Math.abs(projected)<=10*bound,"old power error");
    ++gramCases;
  }
}
const sigmas=[147645,147655];
const old=Math.max(...sigmas.map(s=>6*s-1e6));
const newAxis=Math.max(...sigmas.map(s=>5*s-1e6));
assert(old===-114070 && newAxis===-261725,"wrong exact box maxima");
console.log({matrices,gramCases,old,newAxis,denominator:2e6});
