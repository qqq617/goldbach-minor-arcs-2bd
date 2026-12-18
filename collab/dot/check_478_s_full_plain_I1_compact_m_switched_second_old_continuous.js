// Exact old/continuous exponent ledger and finite Young dilation Gram sanity.
const assert=(q,s)=>{if(!q)throw Error(s);};
const d=1000000,theta2=218750, vals=[];
for(const s of [147645,147655])for(const g of [27200,28250])
for(const K of [2*s, 3*s, (5*s)/2])for(const mshort of [0,100,3700])for(const vshort of [0,500,8000]) {
  const V=g+2*s-vshort,M=6*s-K-mshort,U2=d-g-s;
  // Counting H<=S, and right V^(1/2); twice the normalized outer base.
  const P2=2*(K-g-2*s)-U2+V;
  const left0=P2+s+Math.max(0,M-2*s)+Math.max(0,M-3*s);
  const left1=P2+2*s+Math.max(0,M-3*s)+Math.max(0,M-4*s);
  assert(left0<=7*s-d&&left1<=7*s-d,"old level endpoint lost");
  const old=Math.max(left0,left1)-2*s+theta2;
  const ho=Math.max(left0,left1)-2*s;
  const cont=2*(K-g-2*s)+2*V-8*s+2*s+2*Math.max(s,M-2*s)-U2;
  assert(cont<=3*s+g-d,"continuous lift endpoint lost");
  vals.push([old,ho,cont]);
}
const mx=[0,1,2].map(i=>Math.max(...vals.map(v=>v[i])));
assert(mx[0]===-42975&&mx[1]===-261725&&mx[2]===-528785,"exact caps");
// The two incoming cusp rows at p, after level-1 norm is divided out,
// are (p^(1/2+it),1) and (1,p^(1/2+it)); check their normalized overlap.
let grams=0,swap=0;
for(const p of [3,7,11,13,23,97,113]) for (const t of [-17,-2,-.2,0,.1,.7,2,18]) {
  const a=Math.sqrt(p)*Math.cos(t*Math.log(p)),b=Math.sqrt(p)*Math.sin(t*Math.log(p));
  const diag=a*a+b*b+1,off=a+a,L=2*Math.sqrt(p)*Math.cos(t*Math.log(p));
  assert(Math.abs(diag-(p+1))<1e-11&&Math.abs(off-L)<1e-11,"Young local cusp Gram");
  for(const sign of [-1,1]){
    assert(diag+sign*off>=p+1-2*Math.sqrt(p)-1e-11,"formal old inverse");
    // W_p swaps the two cusp rows; E0+sign E1 has eigenvalue sign.
    const eig=[a+sign,b,1+sign*a,sign*b], wp=[eig[2],eig[3],eig[0],eig[1]];
    assert(wp.every((v,i)=>v===sign*eig[i]),"true shift direction");
    ++swap;
  }
  ++grams;
}
console.log({corners:vals.length,grams,swap,maxima:mx,denominator:2*d});
