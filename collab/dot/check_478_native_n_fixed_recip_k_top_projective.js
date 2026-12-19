// Ordinary top reciprocal-k proper projective degrees: exact algebra and scale checks.
const assert = (v,m) => { if (!v) throw Error(m); };
const mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const apply=([a,b,c,d],[x,y])=>[a*x+b*y,c*x+d*y];
const det=([a,b,c,d])=>a*d-b*c;
const cross=([x,y],[z,w])=>x*w-y*z;
const mod=(n,p)=>(n%p+p)%p;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const inv=(a,p)=>{ if(p===1)return 0;for(let n=1;n<p;++n)if(mod(a*n,p)===1)return n; throw Error("no inverse"); };
const J2=[0,-1,1,0];
let algebra=0,local=0,active=0,activeXzero=0,nonprimitive=0,kmultiple=0,negativeK=0;
for(const [r,p,t1,t2] of [[2,3,5,7],[7,5,3,2],[3,5,11,7],[7,11,3,5]]) {
  const Q=r*p,Pp=p*t2,Rp=r*t1,N=Q*t1*t2;
  for(const d of [1,13,17]) for(const a of [1,19]) for(const delta of [1,23])
  for(const Abar of [1,13,17,169,221]) for(const jbar of [1,2,3,4,5,6,7,8,10,13])
  for(let xbar=-7;xbar<=7;xbar++) if(gcd(xbar,jbar)===1)
  for(let v=-3;v<=3;v++) {
    const j=d*jbar,x=d*xbar,A=d*Abar;
    const Y=mod(Abar*inv(xbar,jbar),jbar)+v*jbar,D=(x*Y-A)/j;
    const M=[x,j,D,Y],B=mul(mul(J2,M),J2),Bd=[-Y,D,jbar,-xbar];
    assert(Number.isInteger(D) && det(M)===A && det(Bd)===Abar,"determinants");
    assert(mul([1,0,0,d],Bd).every((v,i)=>v===B[i]),"literal row division");
    for(const k of [-17,-13,-1,1,13,17]) for(const eps of [-1,1]){
      const u=Q+1,Z=k*x+eps*j,Yp=eps*Y+k*D,
            U=a*Y-delta*j*u,Up=a*Yp-delta*Z*u;
      const f=gcd(Math.abs(k),j),k0=k/f,j0=j/f,alpha=k0*x+eps*j0;
      const zSign=-alpha*k, exactShift=(x*k+eps*j)*(-k0);
      assert(zSign===exactShift,"signed shift");
      assert(Z*Y-j*Yp===k*A && Z*U-j*Up===a*k*A,"carrier identities");
      const checks=[
        [t1,[1,0],[0,1],Y],
        [r,[1,0],[-d*delta*u,a],U],
        [t2,[eps,-k],[0,1],Yp],
        [p,[eps,-k],[-d*delta*u,a],Up]
      ];
      const flags=checks.map(([prime,src,dst,car])=>{
        const mapped=apply(Bd,src);
        assert(mapped.some(n=>mod(n,prime)!==0),"line not zero at good prime");
        const old=mod(car,prime)===0;
        assert(old===(mod(cross(mapped,dst),prime)===0),"line translate");
        ++local;
        return old;
      });
      ++algebra;if(f>1) ++kmultiple;if(k<0) ++negativeK;
      if(flags.every(Boolean)) {
        ++active;if(!x)++activeXzero;
        if(gcd(x,j)>1)++nonprimitive;
        assert(gcd(j,Rp)===1 && gcd(Z,Pp)===1,"forced units");
        assert(Y&&Yp&&U&&Up,"all four carriers genuinely nonzero");
        // Removing primitive selector leaves one Y progression mod j/g.
        const g=gcd(x,j),n=j/g;
        for(let w=-3;w<=3;w++)
          assert((mod(x*(Y+w)-A,j)===0)===(mod(w,n)===0),"Y class");
      }
    }
  }
}
assert(active>0&&activeXzero>0&&nonprimitive>0&&kmultiple>0&&negativeK>0,"nonvacuous flags");
let overlap=0,bothMoving=0,oneMoving=0,unique=0; 
for(const [r,p,t1,t2] of [[11,13,17,19],[19,17,11,13]]) {
  const roles=[[t1,-1],[r,1],[t2,-1],[p,1]];
  for(let skip=0;skip<4;skip++) for(const a of [1,3]) for(const dd of [1,2,3])
   for(let u=-12;u<=12;u++) for(let up=-12;up<=12;up++){
    const I=roles.filter((_,i)=>i!==skip),countMoving=I.filter(v=>v[1]===1).length;
    const poss=[];
    for(let b=-20;b<=20;b++){
      const good=I.every(([q,m])=>
        mod(cross(apply([1,b,0,1],m===1?[-dd*up,a]:[0,1]),m===1?[-dd*u,a]:[0,1]),q)===0);
      const formula=I.every(([q,m])=>mod(m===1?a*b-dd*(up-u):b,q)===0);
      assert(good===formula,"lift overlap row sign");
      if(good)poss.push(b);++overlap;
    }
    assert(poss.length<=1,"unique overlap");
    for(const b of poss){
      ++unique;
      if(countMoving===2){
        assert(a*b===dd*(up-u),"nonsplit integer equality");
        const q=I.find(v=>v[1]===-1)[0];
        assert(mod(up-u,q)===0,"static forces residual u step");++bothMoving;
      } else {
        const q=I.find(v=>v[1]===1)[0];
        assert(b===0&&mod(up-u,q)===0,"two static primes and one moving");++oneMoving;
      }
    }
   }
}
assert(bothMoving&&oneMoving,"both true overlap types");
let exactScale=0;
for(const [r,p,t1,t2] of [[2n,3n,5n,7n],[13n,11n,5n,7n],[17n,19n,23n,3n]])
for(const A of [121n,169n])for(const k of [-11n,13n])for(const a of [1n,31n])
for(const delta of [1n,37n])for(const d of [1n,41n])for(const yb of [1n,2n])
for(const yv of [1n,3n]){
  const Q=r*p,T=t1*t2,N=Q*T,P=p*t1,Pp=p*t2,Rp=r*t1,W=51n,VD=33n,
        Bb=59n,H=67n,G=71n;
  const csNum=A*W*VD, csDen=Q**2n*T;
  const bn=k**2n*N*yb,bd=Bb,vn=a*Q**2n*T*yv,vd=delta*VD;
  const rawNum=csNum*P*Bb**2n*VD**2n*bn*vn*H**2n,
        rawDen=csDen*(A*G*t1*VD)**2n*k**2n*N*(a*Q)**2n*T*bd*vd*d*Q**2n;
  const wantNum=W*Bb*H**2n*yb*yv,wantDen=Rp**2n*Pp*G**2n*Q**2n*A*a*delta*d;
  assert(rawNum*wantDen===wantNum*rawDen,"exact physical normalization squared");++exactScale;
}
// Degree is at most two per one of the four Bruhat vector fields.
// Monomial powers a (x) and b (z) first spend b-r on the signed constant shift.
// Units are 1/(4,000,000) in the fixed exponent computations.
let derivative=-1,derivativeRows=0; 
for(let a=0;a<=8;a++)for(let b=0;a+b<=8;b++)for(let r=0;r<=b;r++){
  derivative=Math.max(derivative,9200*(b-r)+2000*(a+r+2));++derivativeRows;
}
assert(derivative===77600,"shifted joint derivative .019400");
let endpoint=0;const worst=[];
for(let i=0;i<=3;i++){
  let max=-Infinity;
  for(const sigma of [580000,590620])for(const g of [108800,160000]){
    const primeContribution=i===0?sigma/2:i===3?2.5*sigma:i*sigma;
    const leftExtra=i<2?12550:0,rightExtra=i===0?g/2+4600:0;
    const e=-2000000+437500+primeContribution+84000+leftExtra+rightExtra;
    max=Math.max(max,e);++endpoint;
  }
  worst.push(max);
}
assert(worst[3]===-1950&&worst.slice(0,3).every(v=>v<worst[3]),"strict degrees 0..3");
assert(3000+9200-16000+200<=-3600,"artificial d-tail reserve");
console.log({algebra,local,active,activeXzero,nonprimitive,kmultiple,negativeK,overlap,unique,bothMoving,oneMoving,exactScale,derivativeRows,derivative,endpoint,worst});