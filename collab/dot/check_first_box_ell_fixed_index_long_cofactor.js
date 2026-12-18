// Exact rational corner checks and small unit-input Gauss identities.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
const mp=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const ep=(a,m)=>[Math.cos(2*Math.PI*a/m),Math.sin(2*Math.PI*a/m)];
const conj=a=>[a[0],-a[1]];
function logtable(p){
  for(let g=2;g<p;g++){
    const s=Array(p).fill(-1);let a=1,i=0;
    while(s[a]<0){s[a]=i++;a=a*g%p}
    if(i===p-1)return s
  }
  throw Error('primitive root');
}
function mob(n){let m=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;m=-m;if(n%p===0)return 0}return n>1?-m:m}
const C=[5,7,11,13];
const L=Object.fromEntries(C.map(p=>[p,logtable(p)]));
const score=[-1e10,-1e10,-1e10],cof=[-1e10,-1e10];let corners=0,gauss=0;
for(const z of [289950,290050])for(const sigma of [299890,300185])for(const q of [562400,562500]){
  const u0=2*z+4*sigma-1000000,B=32*(q-3*z+sigma);
  for(let j=1;j<=3;j++)for(const u of [0,u0]){
    const x=B-64*j*sigma+32*Math.max(0,500000-(3-j)*sigma)
           +32*Math.max(0,u-(2-j)*sigma)+7*Math.max(0,u0-u);
    score[j-1]=Math.max(score[j-1],x);corners++;
  }
  cof[0]=Math.max(cof[0],32*(q-z)-160*56800);
  cof[1]=Math.max(cof[1],64*(q-z+sigma-500000)-96*56800);
}
if(score.join()!=="-4066560,-7278400,-7278400"||
   cof.join()!=="-366400,-797760")throw Error('corner');
for(const ps of [[5],[7],[5,7],[5,11],[7,13]])for(const powers of [1,2,3]){
  const M=ps.reduce((x,y)=>x*y,1);
  const ch=a=>{let z=[1,0];for(const p of ps){
    let l=L[p][(a%p+p)%p];if(l<0)return [0,0]; z=mp(z,ep(powers*l,p-1))
  }return z};
  const G=(c,a)=>{let z=[0,0];for(let u=1;u<=c;u++)if(gcd(u,c)===1){
    const d=mp(ch(u),ep(a*u,c));z[0]+=d[0];z[1]+=d[1]
  }return z};
  const T=G(M,1);
  for(let s=1;s<=18;s++)for(let a=-9;a<=11;a++)if(gcd(a,M*s)===1){
    const x=G(M*s,a),y=mp(mp(T,ch(s)),conj(ch(a)));
    const mu=mob(s);
    if(Math.hypot(x[0]-mu*y[0],x[1]-mu*y[1])>1e-7)
      throw Error('Gauss');
    gauss++;
  }
}
console.log(corners,gauss,score,cof);