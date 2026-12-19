// Checks the literal ordinary reciprocal-k four-active cleanup; no spectral masks.
const insist=(z,m)=>{if(!z)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;for(let x=1;x<m;x++)if(mod(a*x,m)===1)return x;throw Error("nonunit");}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
const stats={arithmetic:0,prim:0,x0:0,xUnits:0,jUnits:0,zUnits:0,uT:0,
    Dcross:0,DaCross:0,withP2:0,withT22:0,negativeK:0,epsMinus:0,
    rowClasses:0,uClasses:0,corners:0};
for(const [r,p,t1,t2] of [[2,5,3,7],[3,5,7,11],[11,7,5,3],[5,3,11,7]]) {
  const Q=r*p,T=t1*t2,N=Q*T;
  for(const a of [1,19])for(const delta of [1,23])for(const A of [1,13,17])
  for(const k of [-17,-13,-1,1,13,17])for(const eps of [-1,1])
  for(let j=1;j<=54;j++)for(let x=-9;x<=9;x++)if(gcd(x,j)===1) {
    ++stats.prim;
    const Z=k*x+eps*j,Y0=mod(A*inv(x,j),j), D0=(x*Y0-A)/j;
    const y20=eps*Y0+k*D0;
    insist(Number.isInteger(D0),"primitive Y progression");
    if(mod(j,r)===0 || mod(j,t1)===0 || mod(Z,p)===0 || mod(Z,t2)===0) continue;
    // Complete two actual neutral v classes first using their unit slopes.
    const v0=crt(mod(-Y0*inv(j,t1),t1),t1,mod(-y20*inv(Z,t2),t2),t2);
    for(let lift=-2;lift<=2;lift++){
      const v=v0+T*lift,Y=Y0+j*v,D=D0+x*v,Yp=eps*Y+k*D;
      const ur=mod(a*Y*inv(delta*j,r),r),up=mod(a*Yp*inv(delta*Z,p),p);
      if(!ur||!up)continue;
      const u0=crt(ur,r,up,p);
      for(let ul=-1;ul<=1;ul++){
        const u=u0+Q*ul,U=a*Y-delta*j*u,Up=a*Yp-delta*Z*u,Da=a*D-delta*x*u;
        ++stats.arithmetic;
        insist(mod(Y,t1)===0 && mod(Yp,t2)===0 && mod(U,r)===0 && mod(Up,p)===0 && gcd(u,Q)===1,"full four flags");
        insist(x*Y-j*D===A && Z*Y-j*Yp===k*A && Z*U-j*Up===a*k*A,"exact signed determinant");
        insist(x*U-j*Da===a*A && Up===eps*U+k*Da,"shifted D determinant");
        insist(Y&&Yp&&U&&Up&&D&&Da&&j&&Z&&u,"actual nonzero carriers");
        if(x===0){insist(j===1,"only x=0 raw j=1");++stats.x0;}
        if(k<0) ++stats.negativeK;
        if(eps<0) ++stats.epsMinus;
        if(j%(p*p)===0)++stats.withP2;
        if(j%(t2*t2)===0)++stats.withT22;
        const rows=[[t1,Y,j],[t2,Yp,Z],[r,U,a*j],[p,Up,a*Z]];
        for(const [q,car,slope] of rows) {
          assertUnitSlope();
          function assertUnitSlope(){
            const xm=!!x&&mod(x,q)===0, jm=mod(j,q)===0,zm=mod(Z,q)===0;
            if(xm)++stats.xUnits;
            if(jm)++stats.jUnits;
            if(zm)++stats.zUnits;
            if(xm||jm||zm){
              insist(gcd(slope,q)===1,"true clean one-class shift");
              for(let shift=-2;shift<=2;shift++){
                insist((mod(car+shift*slope,q)===0)===(shift%q===0),"one marked v class");
                ++stats.rowClasses;
              }
            }
          }
        }
        for(const [q,car,slope] of [[t1,Y,j],[t2,Yp,Z]])if(mod(u,q)===0 && gcd(x*j*Z,N)===1){
          ++stats.uT;insist(gcd(slope,q)===1 && mod(car+slope,q)!==0,"u T mark v class");
        }
        insist(mod(D,t1)!==0 && mod(D,t2)!==0 && mod(Da,r)!==0 && mod(Da,p)!==0,"own D axes impossible");
        if(gcd(x*j*Z,N)===1){
          for(const [q,C,slope] of [[r,U,-delta*j],[p,Up,-delta*Z]])if(mod(D,q)===0){
            ++stats.Dcross;insist(gcd(slope,q)===1,"D cross restricts u");
            for(let shift=-2;shift<=2;shift++){insist((mod(C+shift*slope,q)===0)===(shift%q===0),"D u class");++stats.uClasses;}
          }
          for(const [q,Yn] of [[t1,Y],[t2,Yp]])if(mod(Da,q)===0){
            ++stats.DaCross;insist(Yn!==0 && mod(Yn,q)===0 && gcd(delta*x,q)===1,"shifted-D read q from neutral before u");
            for(let shift=-2;shift<=2;shift++){insist((mod(Da-delta*x*shift,q)===0)===(shift%q===0),"shifted D u class");++stats.uClasses;}
          }
        }
      }
    }
  }
}
for(const key of ["x0","xUnits","jUnits","zUnits","uT","Dcross","DaCross","withP2","withT22","negativeK","epsMinus"])
  insist(stats[key]>0,"nonvacuity "+key);
let worst=-Infinity;
// Millionth units; Y's lower envelope uses actual V_D/Q, aδ and y_v.
for(const sigma of [145000,147655])for(const vd of [-275,275])
for(const aMinusDelta of [-1000,1000])for(const yv of [-1000,1000]){
  const radius=sigma+vd-aMinusDelta-yv;
  const e=750-Math.min(sigma,radius);
  worst=Math.max(worst,e);++stats.corners;
}
insist(worst===-141975,"actual interval endpoint corner");
console.log({...stats,worst});