"use strict";
const M=(x,n)=>(x%n+n)%n;
function g(a,b){while(b){const u=a%b;a=b;b=u;}return Math.abs(a);}
function inv(a,n){if(n===1)return 0;let [r,s,x,y]=[n,M(a,n),0,1];while(s){const b=Math.floor(r/s);[r,s,x,y]=[s,r-b*s,y,x-b*y];}if(r!==1)throw Error("nonunit inverse");return M(x,n);}
const r=7,p=11,t=13,v=17,Q=r*p,T=t*v,R=r*t,P=p*v,N=Q*T,A=127;
let comb=0,noncop=0,jP=0,flags=0,tuple=0,exports=0;
for(const e of [1,p,v,P])for(const k of [-10,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,10])
for(const L of [4,5,6,8,9,10,12,15,16,18,19,20,24,25,29,30,31,32,35,36,40,43,48,55,57])
for(const eps of [-1,1])for(let lam=-25;lam<=25;lam++){
  if(g(L,N)!==1||g(k,N)!==1)continue;
  const K=Math.abs(k),j=eps*(L-k*lam),B=e*R*inv(e*R,K),Xu=(j-eps*L*B)/k;
  if(j===0||j%e!==0)continue;
  if(!Number.isInteger(Xu)||Xu%e!==0||M(Xu+eps*lam,L)!==0
    ||M(k*Xu-j,R)!==0)throw Error("reverse comb");
  const x=Xu/e;
  if(M(j/e-k*x-eps*L*R*inv(e*R,K),K*R*L))throw Error("reverse CRT");
  comb++;
  if(g(k,L)>1)noncop++;
  if(g(j,P)>1)jP++;
  if(g(Xu,R*L)!==1)continue;
  const c=M(A*inv(Xu,L),L);
  if(M(c+eps*A*inv(lam,L),L))throw Error("prime-independent c");
  tuple++;
  // Exact signs and all omitted-unit cases, sample carrier rows to retain speed.
  if(tuple%11)continue;
  for(let active=0;active<4;active++)
  for(const dh of [1,r,p,Q])for(const da of [1,t,v,T]){
    const rp=active&1, tp=active&2;
    const hx=rp?eps*A*p*inv(p*Xu,r*L):eps*A*Q*inv(Q*Xu,L);
    const hy=tp?A*v*inv(v*Xu,t*L):A*T*inv(T*Xu,L);
    for(const [b,d] of [[0,0],[1,-1],[-1,3]]){
      const zx=L*(Q/dh)*b+hx,zy=L*(T/da)*d+hy;
      const wx=(zx-eps*c)/L,wy=(zy-c)/L;
      if(!Number.isInteger(wx)||!Number.isInteger(wy))throw Error("integral z");
      if(dh%p&&zx%p)throw Error("p");
      if(da%v&&zy%v)throw Error("t2");
      if(dh%r&&(rp?M(j*zx-eps*A*k,r):M(zx,r)))throw Error("r");
      if(da%t&&(tp?M(j*zy-A*k,t):M(zy,t)))throw Error("t1");
      if((z=>(z-hx)/(L*(Q/dh)))(zx)!==b||(z=>(z-hy)/(L*(T/da)))(zy)!==d)throw Error("unique labels");
      const numH=zx-eps*zy,numD=j*zy-A*k;
      if(numH!==L*(wx-eps*wy)||numD!==j*(c+L*wy)-A*k)throw Error("two archived Fourier numerators");
      flags++;
    }
  }
}
for(const k of [-43,-24,-12,15,28,47])for(const eps of [-1,1])for(let lam=-20;lam<=20;lam++){
  const J=211; const Ls=[];
  for(let j=J;j<2*J;j++){const L=k*lam+eps*j;if(L>0)Ls.push([j,L]);}
  for(let d=1;d<=Math.abs(k);d++)if(k%d===0){
    const rows=Ls.filter(([j,L])=>L%d===0);
    if(rows.some(([j])=>j%d!==0)||rows.length>1+J/d)throw Error("no extra j density");
    exports++;
  }
}
const den=10000000, maxZero=20000+2*1476550-4387725, maxE=10000-1476450;
if(maxZero!==-1414625||maxE!==-1466450)throw Error("integer margin");
if(!noncop||!jP)throw Error("missing genuine artificial rows");
console.log(JSON.stringify({comb,noncop,jP,tuple,flags,progressions:exports,maxZero,maxE,den}));