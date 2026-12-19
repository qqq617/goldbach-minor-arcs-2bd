// Exact finite checks for the native linked h/lambda translated lattices.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,p){if(p===1)return 0;for(let q=1;q<p;q++)if(mod(a*q,p)===1)return q;throw Error("nonunit");}
const cache=new Map();
function shortest2(K,b) {
 const key=mod(K,b)+":"+b;
 if(cache.has(key)) return cache.get(key);
 let ans=b*b;
 for(let z=1;z<=Math.ceil(Math.sqrt(2*b))+2;z++){
  const w=mod(-K*z,b),v=Math.min(w,b-w);
  ans=Math.min(ans,z*z+v*v);
 }
 assert(ans<=8*b,"pigeonhole shortest bound");
 cache.set(key,ans);return ans;
}
let residues=0,unit=0,cosets=0,cosetPoints=0,reversePoints=0,nested=0,
    ramanujan=0,multiplicity=0,repetitions=0,shortSlope=0,modeSum=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13],[5,13,11,7]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const [Mr,Mp] of [[2,3],[5,7],[2*t1,3*t2],[t1,1],[1,3*t2]])for(const eps of [-1,1]){
  const hist=new Map();let sum=0,M=0;
  const D=(1+Mr/t1)*(1+Mp/t2);
  for(let m=-Mr;m<=Mr;m++)if(m&&gcd(m,R)===1)
  for(let n=-Mp;n<=Mp;n++)if(n&&gcd(n,P)===1){
    const K=P*m+eps*R*n;
    assert(gcd(K,N)===1,"wholly active K is N-unit");++unit;
    const Kt=mod(K,T),prev=hist.get(Kt)||0;
    if(prev)++repetitions;
    hist.set(Kt,prev+1);++M;
    sum+=1/Math.sqrt(shortest2(K,T));
  }
  for(const ct of hist.values()){assert(ct<=4*D,"signed rectangle multiplicity");++multiplicity;}
  for(let L=1;L<Math.min(t1,t2);L++){
    const possible=new Set();
    for(let z=-L;z<=L;z++)if(z&&z*z<=L*L){
      assert(gcd(z,T)===1,"small first coordinate truly a unit");
      for(let w=-L;w<=L;w++)if(z*z+w*w<=L*L)possible.add(mod(-w*inv(z,T),T));
    }
    for(const Kt of hist.keys())if(shortest2(Kt,T)<=L*L){
      assert(possible.has(Kt),"short vector fixes exact T address");++shortSlope;
    }
  }
  assert(sum<=20*Math.sqrt(D*M),"multiplicity layer aggregate");++modeSum;
 }
 for(const a of [1,17])for(const delta of [1,19])
 for(const eps of [-1,1])for(const k of [-3,-1,1,3])if(gcd(k,N)===1)
 for(const x of [-13,1,7])for(const m of [-4,-1,1,4])if(gcd(m,R)===1)
 for(const n of [-3,-1,1,3])if(gcd(n,P)===1){
  const K=P*m+eps*R*n,shift=k*R*n*x,ell2=shortest2(K,T);
  const jLo=(x<0?-31:17),lenJ=53,lamLo=37,lenV=79;
  for(const h of [-4,-1,1,3])for(const d of [1,r,p,Q]){
    const b=N/d,c_h=mod(eps*a*T*h*inv(delta,d),d);
    const j_h=mod((-c_h-shift)*inv(K,d),d);
    assert((c_h+K*j_h+shift)%d===0,"integral coset anchor");
    const C=-(c_h+K*j_h+shift)/d;
    assert(b%T===0&&shortest2(K,b)>=ell2,"all actual congruence lattices nested");++nested;
    let ct=0,rv=0;
    for(let j=jLo;j<jLo+lenJ;j++){
      const lambda=lamLo+mod(-K*j-shift-lamLo,N);
      if(lambda>=lamLo+lenV)continue;
      const active=mod(delta*lambda-eps*a*T*h,d)===0;
      if(active){
        assert(mod(j-j_h,d)===0&&mod(lambda-c_h,d)===0,"unique actual classes");
        const z=(j-j_h)/d,w=(lambda-c_h)/d;
        assert(mod(w+K*z-C,b)===0,"fixed h exact signed coset");
        ++ct;++cosetPoints;
      }
      const B=delta*lambda-eps*a*T*h;
      const cQ=(B%r===0?r-1:-1)*(B%p===0?p-1:-1);
      let Rsum=0;
      for(const [D,mu] of [[1,1],[r,-1],[p,-1],[Q,1]])if(B%D===0)Rsum+=mu*D;
      assert(cQ===Rsum,"all four true d arms");++ramanujan;
      ++residues;
    }
    for(let z=Math.ceil((jLo-j_h)/d);z<Math.ceil((jLo+lenJ-j_h)/d);z++){
      const wLo=Math.ceil((lamLo-c_h)/d);
      const w=wLo+mod(C-K*z-wLo,b);
      const j=j_h+d*z,lambda=c_h+d*w;
      if(lambda>=lamLo+lenV)continue;
      assert(mod(lambda+K*j+shift,N)===0&&mod(delta*lambda-eps*a*T*h,d)===0,"coset converse");
      ++rv;++reversePoints;
    }
    assert(rv===ct,"exact coset with genuine integer endpoints");
    const upper=12*(1+Math.max(lenJ,lenV)/(d*Math.sqrt(ell2))+lenJ*lenV/(d*N));
    assert(ct<=upper,"uniform translated lattice numerator bound");++cosets;
  }
 }
}
assert(repetitions&&shortSlope&&cosetPoints&&reversePoints===cosetPoints,"nonvacuity stats");
let area=-Infinity,boundary=-Infinity,corners=0; // outputs 1/4M
for(const sigma of [145000,147655])for(const g of [27200,40000])for(const et of [0,1300])
for(const yb of [-1000,1000])for(const yv of [-1000,1000])for(const vd of [-275,275])for(const del of [0,1000]){
 const JminusS3=2000000+2*g-14*sigma+2*et+2*yb+2*yv-2*vd-4*del;
 const base=3000+9200;
 area=Math.max(area,base+1040000-8*sigma+Math.max(-JminusS3,9100));
 boundary=Math.max(boundary,base+520000-4*sigma+Math.max(0,9100-JminusS3));
 ++corners;
}
const conservativeArea=3000+9200+1040000-8*145000+21320;
const conservativeBoundary=3000+9200+520000-4*145000+21320+9100;
assert(area===-98700&&boundary===-28000&&conservativeArea===-86480&&conservativeBoundary===-17380,"correlated and conservative fixed exponent budgets");
console.log({residues,unit,cosets,cosetPoints,reversePoints,nested,ramanujan,multiplicity,repetitions,shortSlope,modeSum,corners,area,boundary,conservativeArea,conservativeBoundary});
const correlated270Area=area+4*10000;
const correlated270Boundary=boundary+2*10000;
assert(correlated270Area===-58700&&correlated270Boundary===-8000,"correlated .270 extension");
