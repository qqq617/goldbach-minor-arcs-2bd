"use strict";
const P="/agent_notes/publish/check_478_s_full_plain_I1_relative_simple_level_old.js";
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){const u=a%b;a=b;b=u;}return a;};
const mod=(a,m)=>((a%m)+m)%m;
const inv=(a,m)=>{
  if(m===1)return 0;
  let [r,s,x,y]=[m,mod(a,m),0,1];
  while(s){const q=Math.floor(r/s);[r,s,x,y]=[s,r-q*s,y,x-q*y];}
  if(r!==1)throw Error("nonunit inv");
  return mod(x,m);
};
const plus=([a,b],[c,d])=>[a+c,b+d];
const times=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const E=(a,m)=>{const t=2*Math.PI*mod(a,m)/m;return [Math.cos(t),Math.sin(t)];};
const close=(a,b,n)=>{if(Math.hypot(a[0]-b[0],a[1]-b[1])>1e-8*(1+Math.sqrt(n)))throw Error(JSON.stringify({a,b,n}));};
const ranges=[[3,5,7,11,13,17,19],[5,7,11,13,17,19,23],[7,11,13,17,19,23,29]];
let exact=0,zeros=0,runit=0,cusps=0;
for(const [r,p,t,v,...Ls] of ranges){
  const Pp=p*v,R=r*t,N=Pp*R,Q=r*p,T=t*v;
  for(const L of Ls)for(const k of [-2,-1,1,2])for(const eps of [-1,1])for(const e of [1,p,v,Pp]){
    const K=Math.abs(k),q=R*L;
    if(gcd(K,q*Pp)>1)continue;
    for(const [h,a,A] of [[1,1,101],[-1,2,103],[2,-1,107]]){
      if(gcd(h,Q)>1||gcd(a,T)>1||gcd(A,N*K)>1)continue;
      const D=eps*T*h+Q*a;
      if(D<=0)continue;
      for(const nu of [1,-1,2,-2,r,t,0]){
        let s=[[0,0],[0,0],[0,0],[0,0]],full=[0,0];
        for(let u=1;u<q;u++)if(gcd(u,q)===1){
          const z=times(E(nu*inv(K,q)*u,q),E(-A*D*k*inv(N*e*u,L),L));
          const er=E(-eps*A*k*h*inv(p*e*L*u,r),r);
          const et=E(-A*k*a*inv(v*e*L*u,t),t);
          full=plus(full,times(z,times(plus(er,[1/(r-1),0]),plus(et,[1/(t-1),0]))));
          s[0]=plus(s[0],z);
          s[1]=plus(s[1],times(z,er));
          s[2]=plus(s[2],times(z,et));
          s[3]=plus(s[3],times(z,times(er,et)));
        }
        if(gcd(nu,R)!==1){
          close(full,[0,0],q); zeros++; continue;
        }
        runit++;
        for(let i=0;i<4;i++){
          const Ri=(i&1?r:1)*(i&2?t:1),R0=R/Ri,q1=Ri*L,a1=e*Pp*R0*R0,
              jn=Math.sign(k)*nu,js=-A*D*inv(a1,q1),msign=i===1||i===2?-1:1;
          let out=[0,0];
          for(let x=1;x<q1;x++)if(gcd(x,q1)===1)out=plus(out,E(jn*x+js*inv(x,q1),q1));
          close(s[i],[msign*out[0],msign*out[1]],q);
          exact++;
        }
      }
    }
  }
}
for(const a of [5,8,13,25])for(const s of [1,3,4,7,9,12,21])if(gcd(a,s)===1){
  const z=inv(a,s),y=(a*z-1)/s;
  for(const ell of [1,2,3,7,11,13,17])if(gcd(a,ell)===1){
    const L=s*ell;
    for(let u=1;u<=L;u++)if(gcd(u,L)===1){
      const v=inv(a*u,L), C=ell*z-v,D=ell-a*C,
        B=(a*u*v-1)/L-u*y,A=u-s*B;
      if(!Number.isInteger(B)||A*D-s*a*B*C!==1
          ||A+s*B!==u||a*C+D!==ell||s*C*y+D*z!==v
          ||mod(a*u*v-1,L)!==0)throw Error("canonical cusp");
      cusps++;
    }
  }
}
// Denominator 10^7. Independent safe extrema, not claimed simultaneous configurations.
const theta=1093750,ledger=151500,oldMargin=40000;
let mx=-Infinity, corn=0;
for(const sig of [1476450,1476550])
for(const g of [272000,282500])
for(const J of [4387725,4420000]){
  if(g%2!==0)throw Error("bad exact scale");
  const val=theta+ledger+g/2+2*sig-J;
  if(val>=-oldMargin)throw Error("old corner");
  mx=Math.max(mx,val);corn++;
}
if(mx!==-48125)throw Error("expected worst old scaling");
console.log(JSON.stringify({exact,zeros,runit,cusps,corn,oldNumerator:mx,denominator:10000000}));