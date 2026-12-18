// Node / ordinary ECMAScript. Exact affine CRT and signed common-pole identities.
const as=(x,s)=>{if(!x)throw Error(s)};
const md=(x,m)=>((x%m)+m)%m;
const gd=(a,b)=>b?gd(b,a%b):Math.abs(a);
// Exact separate implementation of inverse to keep negative signs straightforward.
const I=(x,m)=>{if(m===1)return 0;for(let y=1;y<m;y++)if(md(x*y,m)===1)return y;throw Error("nonunit");};
function ccrt(a,q,b,t){return md(a+q*md((b-a)*I(q,t),t),q*t);}
let num=0,neg=0,aux=0,exactFinite=0,deg=0;
for(let [r,p,t1,t2] of [[3,5,7,11],[5,7,11,13],[7,11,13,17]]) {
 const Q=r*p,T=t1*t2,L=Q*T;
 for(let j=-23;j<=23;j++)for(let D=-9;D<=9;D++) if(j&&gd(j,D*L)===1)
 for(let k of [-2,-1,1,2]) if(gd(j,k)===1 && gd(j+k*D,p*t2)===1)
 for(let A of [2,4,16,32,38,46]) if(gd(A,k*L)===1) {
  let C0=md(-A*I(D,Math.abs(j)),Math.abs(j)), l0=(A+D*C0)/j;
  as(Number.isInteger(l0),"signed determinant chart");
  const root1=(b)=>md(-C0*I(j,b),b),root2=(b)=>md(-(C0+k*l0)*I(j+k*D,b),b);
  const uQ=ccrt(root1(r),r,root2(p),p),uT=ccrt(root1(t1),t1,root2(t2),t2);
  for(let hQ of [-2,-1,1,2]) for(let hT of [-2,-1,1,2]) if(gd(hQ,Q)===1&&gd(hT,T)===1){
    const m=hQ*T+hT*Q, left=j*T*hQ*uQ+j*Q*hT*uT+C0*m;
    const right=-r*t1*A*k*m*I(r*t1*(j+k*D),Math.abs(j*p*t2));
    as(md(left-right,Math.abs(j*L))===0,"common pole");
    num++;if(j<0)neg++;
  }
 }
 for(let d0 of [1,2,4,17]) for(let a of [1,2,4]) for(let d of [1,17]) {
  const A=d0*d*19; if(gd(A,a*L)>1 || gd(d0*a*d,L)>1)continue;
  const b=a*d;
  for(let j0 of [-3,-1,1,3,5,7]) for(let D0 of [-2,-1,1,2]) if(gd(j0,D0)===1&&gd(j0,a)===1){
   const C0=md(-A/d0*I(D0,Math.abs(j0)),Math.abs(j0)),l0=(A/d0+D0*C0)/j0;
   const passed=[]; for(let u=0;u<b;u++)if(md(C0+j0*u,b)===0&&md(l0+D0*u,d)===0)passed.push(u);
   as(passed.length===1,"unique passing aux progression");
   const u0=passed[0], z=-3, v=u0-d0*z, j=j0*d0, D=D0*d0;
   const C=C0+j0*u0,l=l0+D0*u0,f0=(w)=>C0+j0*w,f1=(w)=>C0+l0+(j0+D0)*w;
   as(j*l-C*D===A && -f0(v)===j*z-C && -f1(v)===z*(j+D)-C-l,"same affine carriers");
   aux++;
  }
 }
}
// Direct check of the finite u,z sum versus the normalized two columns on small true periods.
const e=(n,q)=>[Math.cos(2*Math.PI*md(n,q)/q),Math.sin(2*Math.PI*md(n,q)/q)];
const times=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
for(let jd of [[2,2,1,1,1,1],[4,1,1,2,0,2],[2,1,-1,1,0,2],[1,1,5,-1,1,6],[1,1,7,1,0,2]]) {
 const [d0,b,j0,D0,C0,l0]=jd, u0=b-1, k=1, r=3,p=5,t1=7,t2=11,Q=r*p,T=t1*t2,L=b*Q*T;
 const f0=(u)=>C0+j0*u,f1=(u)=>C0+k*l0+(j0+k*D0)*u;
 const c=(n,q)=>+(md(n,q)===0)-1/(q+1), PT=(u)=>c(f0(u),t1)*c(f1(u),t2), PQ=(u)=>c(f0(u),r)*c(f1(u),p);
 function gamma(F,n,q){let out=[0,0];for(let u=0;u<q;u++){let z=e(n*u,q),w=F(u);out[0]+=w*z[0];out[1]+=w*z[1]}return out;}
 for(let h of [-2,-1,1,2]) {
   let m0=md(-b*T*h*I(d0,Q),Q);
   for(let m of [m0,m0-Q,m0+1,m0+Q*T]){
    let out=[0,0];for(let u=u0;u<L;u+=b)for(let z=0;z<Q;z++){
     let x=times(e(m*u,L),e(h*z,Q)), w=PT(u)*PQ(u-d0*z);
     out[0]+=w*x[0];out[1]+=w*x[1];
    }
    let expected=[0,0];
    if(md(d0*m+b*T*h,Q)===0)expected=times(e(m*I(Q*T,b)*u0,b),times(gamma(PT,m*I(b*Q,T),T),gamma(PQ,-h*I(d0,Q),Q))).map(x=>Q*x);
    as(Math.hypot(out[0]-expected[0],out[1]-expected[1])<1e-7,"finite normalized coefficient");
    exactFinite++;
   }
 }
 if(j0%p===0||(j0+D0)%p===0||j0%r===0)deg++;
}
as(num>0&&neg>0&&aux>0&&exactFinite===80&&deg>0,"test coverage");
console.log({common_pole:num,negative_j:neg,auxiliary_affine_classes:aux,complete_finite_sums:exactFinite,nonunit_slope_configs:deg});
