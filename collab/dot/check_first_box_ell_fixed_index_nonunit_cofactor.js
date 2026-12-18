// Exact local-divisor and full-input Gauss tests; corner arithmetic stays integer.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
function phi(n){let k=0; for(let i=1;i<=n;i++)if(gcd(i,n)===1)k++;return k}
function mu(n){let m=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;m=-m;if(n%p===0)return 0}return n>1?-m:m}
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const conj=a=>[a[0],-a[1]], exp=(t,n)=>[Math.cos(2*Math.PI*t/n),Math.sin(2*Math.PI*t/n)];
function table(p){
  for(let g=2;g<p;g++){
    const s=Array(p).fill(-1);let a=1,i=0;
    while(s[a]<0){s[a]=i++;a=a*g%p}
    if(i===p-1)return s
  }
}
let gauss=0,divs=0,corners=0;
for(const ps of [[5],[7],[5,7]])for(const expn of [1,2,3]){
  const M=ps.reduce((a,b)=>a*b,1), Ts=ps.map(table);
  function ch(x){
    let v=[1,0];for(let i=0;i<ps.length;i++){
      const p=ps[i], j=Ts[i][(x%p+p)%p];
      if(j<0)return [0,0]; v=mul(v,exp(expn*j,p-1))
    }
    return v
  }
  function G(c,a){
    let z=[0,0];for(let x=1;x<=c;x++)if(gcd(x,c)===1){
      const v=mul(ch(x),exp(a*x,c));z[0]+=v[0];z[1]+=v[1]
    }return z
  }
  const tau=G(M,1);
  for(let s=1;s<=35;s++)for(let a=-12;a<=13;a++){
    const u=G(M*s,a),v=[0,0];
    for(let j=1;j<=s;j++)if(s%j===0&&a%j===0){
      const z=mul(mul(tau,ch(s/j)),conj(ch(a/j))),w=j*mu(s/j);
      v[0]+=w*z[0];v[1]+=w*z[1]
    }
    if(Math.hypot(u[0]-v[0],u[1]-v[1])>1e-7)throw Error('full Gauss');
    gauss++;
  }
}
for(let s=1;s<=180;s++)for(let g0=1;g0<=s;g0++)if(s%g0===0){
  for(let g1=1;g1<=s;g1++)if(s%g1===0){
    const g=gcd(g0,g1),a=g0/g,b=g1/g,D=g0*g1/g;
    for(const p0 of [1,2,3,5,6,7,10,15,21])if(s%(D*p0)===0 && gcd(p0,D)===1 && gcd(p0,s/p0)===1){
      const h=s/(D*p0);let d=gcd(D,h);
      if(g0*g1*a*b*p0*phi(p0)*phi(D)*h*phi(h)*d
         !==s*phi(s)*D*phi(d))throw Error('weights');
      const valid=gcd(h,p0*a*b)===1;
      const rhs=valid?mu(D/g0)*mu(D/g1)*mu(p0)**2*mu(h)**2:0;
      if(mu(s/g0)*mu(s/g1)!==rhs)throw Error('mu');
      divs++;
    }
  }
}
let principal=[-1e10,-1e10,-1e10],cof=[-1e10,-1e10],quad=-1e10;
for(const z of [289950,290050])for(const sigma of [299890,300185])for(const q of [562400,562500]){
  const hK=z+sigma+q-1000000;corners++;
  for(let j=1;j<=3;j++)
    principal[j-1]=Math.max(principal[j-1],(1-4*j)*sigma,
                     -2*z+(2-3*j)*sigma+hK);
  cof[0]=Math.max(cof[0],q-z-5*56800);
  cof[1]=Math.max(cof[1],2*(q-z+sigma-500000)-3*56800);
  quad=Math.max(quad,-2*z-sigma+hK);
}
if(principal.join()!=="-727450,-1627120,-2526790"||
    cof.join()!=="-11450,-24930"||quad!==-727450)
  throw Error(JSON.stringify({principal,cof,quad}));
console.log(gauss,divs,corners,principal,cof,quad);