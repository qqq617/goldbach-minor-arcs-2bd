{
// Node or ordinary ECMAScript. All auxiliary and repeated-prime CRT + D-comb.
const as=(x,s)=>{if(!x)throw Error(s)};
const md=(a,b)=>((a%b)+b)%b;
const gd=(a,b)=>b?gd(b,a%b):Math.abs(a);
const I=(a,m)=>{if(m===1)return 0;let s=0,t=1,b=m;a=md(a,m);while(a){let q=Math.floor(b/a);[b,a]=[a,b-q*a];[s,t]=[t,s-q*t];}as(b===1,"inverse gate");return md(s,m);};
const crt=(a,q,b,s)=>q*md((b-a)*I(q,s),s)+a;
let ct={signed_phases:0,negative_j:0,p_dividing_j:0,t2_dividing_j:0,p_squared:0,t2_squared:0,j_shares_k:0,shared_k_and_P:0,mixed_aux_D0:0,d_shares_j:0,full_complete_bijections:0};
const examples=[
 [5,7,11,13,3,[1,3],[1,2,4,17],[1,2,4,17],[1,-1,2,-2,3,-9,7,-49,13,169,-91,3*91,-3*49,3*169,4*7]],
 [17,19,23,29,15,[1,3,5,15],[1,2,4],[1,2,4],[1,-3,5,15,19,-(19**2),29,-(29**2),19*29,-15*19,3*29,-5*19,4*29]]
];
for(let [r,p,t1,t2,kabs,as0,ds,D0s,js] of examples){
 const Q=r*p,T=t1*t2,N=Q*T,R0=r*t1,P=p*t2;
 for(let k of [kabs,-kabs])for(let a of as0)for(let d of ds)for(let d0 of D0s)for(let j of js){
  const AA=86,A1=d*AA,A=d0*A1,b0=a*d,q=Math.abs(j)*P,sg=Math.sign(j);
  if(gd(A,k*N)!==1||gd(a,j)!==1||gd(j,R0)!==1||md(k,a)!==0)continue;
  let jk=1,jc=j;
  for(let g=gd(jc,k);g>1;g=gd(jc,k)){jk*=g;jc/=g;}
  as(j===jk*jc&&gd(jc,k)===1&&gd(jk,Math.abs(jc)*P)===1,"coprime full period split");
  for(let D of [-17,-9,-7,-3,-2,-1,0,1,2,3,5,7,11,13,23]){
   const L=j+k*D;if(gd(j,D)!==1||gd(L,P)!==1)continue;
   let c0=md(-A1*I(D,Math.abs(j)),Math.abs(j)),l0=(A1+D*c0)/j, aux=[];
   as(Number.isInteger(l0),"signed determinant");
   for(let u=0;u<b0;u++)if(md(c0+j*u,b0)===0&&md(l0+D*u,d)===0)aux.push(u);
   as(aux.length===1,"literal auxiliary");
   let alpha=aux[0],per=b0;
   for(let [s,jj,cc] of [[r,j,c0],[t1,j,c0],[p,L,c0+k*l0],[t2,L,c0+k*l0]]){
    alpha=crt(alpha,per,md(-cc*I(jj,s),s),s);per*=s;
   }
   const Cs=c0+j*alpha, ls=l0+D*alpha;
   as(md(Cs,b0*R0)===0&&md(ls,d)===0,"exact divided aux coordinate");
   const X=Cs/(b0*R0), alphaT=md(alpha,T), alphaQ=md(alpha,Q);
   as(md(R0*L*X+(k/a)*AA,q)===0,"full shared prime-powers first congruence");
   as(md(a*R0*D*X+AA,Math.abs(j))===0,"true k-supported congruence");
   for(let h of [-2,-1,1,2]){
    let m0=md(-b0*T*h*I(d0,Q),Q);
    for(let m of [m0-Q,m0,m0+Q])if(gd(m,N)===1)
    for(let nu of [-3,-1,1,3]){
     const phaseB0=m*N*I(N,b0)*aux[0], phaseT=m*b0*Q*I(b0*Q,T)*alphaT, phaseQ=-h*b0*T*I(d0,Q)*alphaQ;
     as(md(phaseB0+phaseT+phaseQ-m*alpha,b0*N)===0,"actual u* and both primitive CRT phases");
     as(md(j*(phaseB0+phaseT+phaseQ)+m*c0-m*Cs,Math.abs(j)*b0*N)===0,"exact real translation cancels");
     const ys=md(-sg*D,jk),modc=Math.abs(jc)*P;
     const yc=md(-sg*(D+j*I(k,modc)),modc);
     const y=crt(ys,jk,yc,modc);
     as(gd(y,q)===1,"true D lift to unit y");
     const lhs=sg*(m*X-nu*D);
     const rhs=nu*y+AA*m*I(a*R0*y,q)+Math.abs(j)*nu*I(k,P);
     as(md(lhs-rhs,q)===0,"complete normalized D phase");
     ct.signed_phases++;if(j<0)ct.negative_j++;
     if(j%p===0)ct.p_dividing_j++;if(j%t2===0)ct.t2_dividing_j++;
     if(j%(p*p)===0)ct.p_squared++;if(j%(t2*t2)===0)ct.t2_squared++;
     if(gd(j,k)>1)ct.j_shares_k++;
     if(gd(j,k)>1&&gd(j,P)>1)ct.shared_k_and_P++;
     if(a>1&&d>1&&d0>1)ct.mixed_aux_D0++;
     if(gd(d,j)>1)ct.d_shares_j++;
    }
   }
  }
 }
 // Exact complete occupancy for selected noncoprime signed j, without evaluating the test arch.
 for(let j of [7,-7,3*7,-3*13,7*13,7*7,-13*13])if(gd(j,R0)===1){
  let k=kabs,jk=1,jc=j, q=Math.abs(j)*P,sg=Math.sign(j);
  for(let g=gd(jc,k);g>1;g=gd(jc,k)){jk*=g;jc/=g;}
  let got=new Set(),size=0,modc=Math.abs(jc)*P,ik=I(k,modc);
  for(let D=0;D<q;D++)if(gd(D,j)===1&&gd(j+k*D,P)===1){
   let y=crt(md(-sg*D,jk),jk,md(-sg*(D+j*ik),modc),modc);
   as(gd(y,q)===1,"unit image");got.add(y);size++;
  }
  let phi=0;for(let y=0;y<q;y++)if(gd(y,q)===1)phi++;
  as(got.size===size&&size===phi,"complete D0 unit bijection");ct.full_complete_bijections++;
 }
}
for(let v of Object.values(ct))as(v>0,"every claimed full aux branch sampled");
let corner=-Infinity,endpt=-Infinity;
for(let sig of [147645,147655])for(let g of [27200,28250]){
 corner=Math.max(corner,7*sig-1000000-g-2*3700+200);
 endpt=Math.max(endpt,6*sig-1000000-g-3700+200);
}
as(corner===-815&&endpt<0,"combined pooled small-M exponents");
console.log({...ct,small_M_over_2e6:corner,shorter_M_endpoint_over_2e6:endpt});

}
{
// Node / ECMAScript. Exact signed D-comb and numerical Abel identity sanity checks.
const as=(x,s)=>{if(!x)throw Error(s)};
const mod=(x,p)=>((x%p)+p)%p;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const inv=(x,m)=>{if(m===1)return 0;let a=mod(x,m),b=m,u=1,v=0;while(a){let q=Math.floor(b/a);[b,a]=[a,b-q*a];[v,u]=[u,v-q*u];}as(b===1,"unit");return mod(v,m);};
let count=0,neg=0,flags=0,cusps=0;
for(let [r,p,t1,t2] of [[3,5,7,11],[5,7,11,13],[7,11,13,17]]){
 const P=p*t2,R=r*t2,R1=r*t1,T=t1*t2;
 as(P*P*R1===p*p*R*T,"exact new cusp relative sqrt T");cusps++;
 for(let j=-23;j<=23;j++)for(let k of [-2,-1,1,2])if(j&&gcd(j,k*r*p*t1*t2)===1&&gcd(k,P)===1){
  const q=Math.abs(j)*P,sgn=Math.sign(j),ik=inv(k,q);
  const out=new Set();
  for(let D=0;D<q;D++){
    const x=j+k*D,pass=(gcd(j,D)===1&&gcd(x,P)===1);
    as(pass===(gcd(x,q)===1),"no lost D unit restrictions");flags++;
    if(!pass)continue;
    const y=mod(-sgn*x*ik,q);out.add(y);as(gcd(y,q)===1,"D chart unit");
    if(D%13!==0)continue;
    for(let m of [-9,-1,1,9])for(let nu of [-8,-1,1,8]){
      let L=sgn*(-nu*D-17*k*m*inv(r*t1*x,q));
      let R=nu*y+17*m*inv(r*t1*y,q)+Math.abs(j)*nu*ik;
      as(mod(L-R,q)===0,"D finite phase, signed j and nu");count++;if(j<0)neg++;
    }
  }
  let phi=0;for(let u=0;u<q;u++)if(gcd(u,q)===1)phi++;
  as(out.size===phi,"period covers all units once");
 }
}
const m=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const scale=(a,x)=>a.map(t=>t*x);
const cinv=a=>scale([a[0],-a[1]],1/(a[0]**2+a[1]**2));
const exp=a=>scale([Math.cos(a[1]),Math.sin(a[1])],Math.exp(a[0]));
function Bessel(n,z,sgn) {
 let term=[1,0],out=[0,0],zz=scale(m(z,z),sgn/4);
 for(let k=1;k<=n;k++)term=scale(m(term,z),.5/k);
 for(let k=0;k<75;k++){
   out=add(out,term);term=scale(m(term,zz),1/((k+1)*(n+k+1)));
 }
 return out;
}
let abel=0;
for(let u of [.012,.039])for(let v of [.017,.031])for(let x of [-.31,.24])for(let n of [1,3,5]){
 const eps=2.5,z=[eps,-2*Math.PI*x],zi=cinv(z),a0=4*Math.PI*Math.sqrt(u),b0=4*Math.PI*Math.sqrt(v);
 const rhs=m(m(zi,exp(scale(zi,-4*Math.PI**2*(u+v)))),Bessel(n,scale(zi,8*Math.PI**2*Math.sqrt(u*v)),1));
 let L=[0,0];const intervals=12000, max=9,step=max/intervals;
 for(let k=0;k<=intervals;k++){
   const t=k*step,x0=Math.sqrt(t),w=k===0||k===intervals?1:k%2?4:2;
   const b=Bessel(n,[a0*x0,0],-1)[0]*Bessel(n,[b0*x0,0],-1)[0];
   L=add(L,scale(exp([-eps*t,2*Math.PI*x*t]),w*b*step/3));
 }
 as(Math.hypot(L[0]-rhs[0],L[1]-rhs[1])<2e-8,"DLMF normalized Abel identity");
 abel++;
}
let ed=-Infinity,diag1=-Infinity,diag2=-Infinity;
for(let sigma of [147645,147655])for(let g of [27200,28250]){
 ed=Math.max(ed,7*sigma-1000000-36000); // doubled fixed-k M-small exponent.
 diag1=Math.max(diag1,2*sigma-1000000);
 diag2=Math.max(diag2,sigma-g-1000000);
}
as(ed===-2415&&diag1===-704690&&diag2===-879545,"exact envelope corners");
console.log({signed_D_phases:count,negative_j:neg,full_D_unit_gates:flags,cusp_ratios:cusps,
  abel_normalization_tests:abel,previous_unpooled_benchmark_over_2e6:ed,
  two_boundary_numerators_over_2e6:[2*diag1,diag2]});


let pool=0;
for(let P of [35,77,143,323]) for(let a of [1,2,3,4,5]) {
 const ks=[];for(let k=-5;k<=5;k++)if(k&&k%a===0&&gcd(k,P)===1)ks.push(k);
 let l=0;
 for(let v=0;v<P;v++){
   let z=[0,0];for(let k of ks){let e=2*Math.PI*mod(v*inv(k,P),P)/P;z[0]+=Math.cos(e);z[1]+=Math.sin(e);}
   l+=z[0]**2+z[1]**2;
 }
 as(Math.abs(l-P*ks.length)<1e-8,"actual fixed-a right inverse period");
 pool++;
}
console.log({fixed_a_right_periods:pool});

}

{
 // Link the actual raw congruence signs, Fourier convention and positive switched Kl.
 const as=(x,s)=>{if(!x)throw Error(s)};
 const md=(a,b)=>((a%b)+b)%b;
 const gd=(a,b)=>b?gd(b,a%b):Math.abs(a);
 const I=(a,m)=>{if(m===1)return 0;let s=0,t=1,b=m;a=md(a,m);while(a){let q=Math.floor(b/a);[b,a]=[a,b-q*a];[s,t]=[t,s-q*t];}as(b===1,"unit");return md(s,m);};
 const crt=(a,q,b,s)=>q*md((b-a)*I(q,s),s)+a;
 function gauss(b,q,H,theta) {
   let direct=[0,0],good=0,bad=0;
   for(let n=-30;n<=30;n++){
    const weight=Math.exp(-Math.PI*(n/H)**2), angle=2*Math.PI*n*(theta/H+b/q);
    direct[0]+=weight*Math.cos(angle);direct[1]+=weight*Math.sin(angle);
   }
   for(let v=-30;v<=30;v++) {
     let j=md(b,q)+q*v;
     good+=H*Math.exp(-Math.PI*(theta+H*j/q)**2);
     bad+=H*Math.exp(-Math.PI*(theta-H*j/q)**2);
   }
   as(Math.abs(direct[0]-good)<1e-10&&Math.abs(direct[1])<1e-10,"positive raw congruence has positive real Fourier phase");
   return Math.abs(good-bad)>1e-5;
 }
 let raw=0,sensitive=0,sw=0,both=new Set(),epses=new Set();
 for(let [r,p,t1,t2] of [[5,7,11,13],[7,5,13,11]])for(let a0 of [1,p,2])for(let k of [-3,-2,-1,1,2,3]) {
   const A=38,Q=r*p,T=t1*t2,N=Q*T,R=r*t2,R0=r*t1,P=p*t2,C1=a0*t1,q=p*C1;
   if(gd(q,R)!==1||gd(k,A*Q*T)!==1)continue;
   for(let x of [1,3,q-1])if(gd(x,q)===1)for(let z of [-2,-1,1,3])if(gd(z,Q)===1) {
     const jr=md(C1*I(z,Q)+r*md(A*I(R,q)*I(x,q),q),r*q);
     const lr=md(t2*x-C1*I(k,P),t2*q);
     as(md(jr-C1*I(z,Q)-r*A*I(R,q)*I(x,q),r*q)===0,"literal combined xi phase");
     as(md(lr-t2*x+C1*I(k,P),t2*q)===0,"literal consumed nu/k phase");
     if(gauss(jr,r*q,1.71,.291))sensitive++;
     if(gauss(lr,t2*q,2.31,.432))sensitive++;
     raw++;
     for(let u of [-1,0,1])for(let v of [-1,0,1]){
      const j=jr+u*r*q,l=lr+v*t2*q,D=(j*l-A)/C1;
      as(Number.isInteger(D),"original determinant");
      if(!j)continue;
      let d0=gd(j,D),J=j/d0,D0=D/d0,A1=A/d0,L=J+k*D0;
      if(gd(J,R0)!==1||gd(L,P)!==1)continue;
      const C0=md(-A1*I(D0,Math.abs(J)),Math.abs(J)), l0=(A1+D0*C0)/J;
      let alpha=0,b=1;
      for(let [prime,slope,offset] of [[r,J,C0],[t1,J,C0],[p,L,C0+k*l0],[t2,L,C0+k*l0]]){
       alpha=crt(alpha,b,md(-offset*I(slope,prime),prime),prime);b*=prime;
      }
      const Cs=C0+J*alpha;as(md(Cs,R0)===0,"both exact neutral gates");
      const res=Cs/R0,si=Math.sign(J),modg=Math.abs(J)*P;
      let js=1,jc=J;for(let g=gd(jc,k);g>1;g=gd(jc,k)){js*=g;jc/=g;}
      for(let eps of [-1,1])for(let hh of [-2,-1,1,2]){
       const m0=md(-T*hh*I(d0,Q),Q);
       for(let m of [m0-Q,m0,m0+Q])if(gd(m,N)===1&&-eps*m>0){
        // Same-sign raw real phases contribute +epsilon nu+ D0 at the D0 comb.
        const vm=3, mSw=-eps*m, modc=Math.abs(jc)*P;
        const ysw=crt(md(eps*si*D0,js),js,md(eps*si*(D0+J*I(k,modc)),modc),modc);
        const rawPhase=si*(m*res+eps*vm*D0);
        const switchPhase=vm*ysw+A1*mSw*I(R0*ysw,modg)-Math.abs(J)*eps*vm*I(k,P);
        as(md(rawPhase-switchPhase,modg)===0,"raw plus sign -> switched positive pair and negative epsilon right k");
        sw++;epses.add(eps);both.add(si);
       }
      }
     }
   }
 }
 as(sensitive>0&&epses.size===2&&both.size===2&&sw>0,"tests distinguish sign and cover both orientations");
 console.log({literal_raw_phase_pairs:raw,gaussian_wrong_sign_detected:sensitive,raw_to_positive_switched:sw});
}
