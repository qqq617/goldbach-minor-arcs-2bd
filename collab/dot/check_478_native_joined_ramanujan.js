(() => {
const mod=(a,n)=>((a%n)+n)%n;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const inv=(a,n)=>{if(n===1)return 0;let x=1,y=0,b=n;a=mod(a,n);while(b){const q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}if(a!==1)throw Error("inverse "+a+" mod "+n);return mod(x,n);};
const div=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
const mu=n=>{let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return n===1?s:-s;};
const ram=(n,j)=>div(gcd(n,j)).reduce((v,d)=>v+d*mu(n/d),0);
const unit=n=>Array.from({length:n},(_,x)=>x).filter(x=>gcd(x,n)===1);
const check=(cond,s)=>{if(!cond)throw Error(s);};
const ex=(a,c)=>{const t=2*Math.PI*mod(a,c)/c;return [Math.cos(t),Math.sin(t)];};
const klo=(c,a,b)=>unit(c).reduce(([r,i],w)=>{const [R,I]=ex(a*w+b*inv(w,c),c);return [r+R,i+I];},[0,0]);
const equal=(x,y)=>Math.abs(x-y)<1e-7*Math.max(1,Math.abs(x),Math.abs(y));
let records=0, unitPass=0, squarefree=0, repeated=0, firstHoles=0, vHoles=0, inverseCases=0, hecke=0, angle=0;
const r=3,t2=5,p=7,t1=11,Q=r*p,R=r*t1,P=p*t1;
for(const c of [15,30,45,60,75,90,120]){
 for(const A of [2,4,8,16,26,34]){
  const g=gcd(A,c), c1=c/g, A1=A/g, n=c/r;
  for(const [k,u,ep] of [[-2,4,1],[4,-2,1],[2,-4,-1],[-1,1,-1]]){
   const sa=ep*n*inv(k,R), sb=-n*inv(u,Q);
   for(const [deltaA,deltaB] of [[0,0],[1,0],[0,1],[t1,0],[0,p],[t1*g,p*g],[-2*t1*g,3*p*g],[7*t1*g,-5*p*g]]){
    const a=sa+deltaA,b=sb+deltaB,a0=a-sa,b0=b-sb;
    let real=0,imag=0,nPass=0;
    for(const w of unit(c)){
     const invPw=inv(P*w,c);
     for(let v=0;v<p*c;v++){
      if(mod(t1*A*v*invPw-a0,t1*c)!==0)continue;
      const [re,im]=ex(w*p-b0*v,p*c);real+=re;imag+=im;nPass++;
     }
    }
    const first=a0%(t1*g)===0, second=b0%(p*g)===0, full=first&&second;
    check(nPass===(first?p*g*unit(c).length:0),"actual v lifts after beta lock");
    if(!first)firstHoles++;else if(!second)vHoles++;
    let exact=0;
    if(full){
     const a1=a0/(t1*g), b1=b0/(p*g);
     exact=p*g*ram(c,1-g*P*a1*b1*inv(A1,c1));
     if(g===1){check(exact===p*ram(c,A-a0*b0),"unit fixed A Ramanujan argument and sign");unitPass++;}
     else if(gcd(g,c1)===1&&mu(g)!==0){check(exact===p*g*mu(g)*ram(c1,(A-a0*b0)/g),"unitary squarefree common factor");squarefree++;}
     else{check(exact===0,"repeated common modulus prime zero");repeated++;}
    }
    check(equal(real,exact)&&Math.abs(imag)<1e-7,"full finite complete sum");
    records++;
   }
  }
  for(const beta of [1,2,3,5,6,10,15,30,60,-6])for(const v of [1,2,3,5,10,30,60,-15]){
   const expect=klo(c,1,mod(A*beta*v*inv(P,c),c));
   let x=0,y=0;
   if(gcd(g,c1)===1&&mu(g)!==0){
    for(const m of div(gcd(gcd(beta,v),c1))){
     const d=c1/m,[re,im]=klo(d,beta/m,mod(A1*(v/m)*inv(P*g,d),d));
     x+=mu(g)*mu(m)*m*re;y+=mu(g)*mu(m)*m*im;
    }
   }
   check(equal(x,expect[0])&&equal(y,expect[1]),"inverse Selberg");
   inverseCases++;
  }
 }
}
const lambda=(n,x)=>{let a=1,b=x;if(n===0)return a;for(let j=1;j<n;j++){let c=x*b-a;a=b;b=c;}return b;};
for(const X of [-3,-2,-1,0,1,2,3])for(let a=0;a<=7;a++)for(let b=0;b<=7;b++)for(let v=0;v<=7;v++){
 let acc=0;
 for(let u=0;u<=Math.min(a,v);u++)for(let d=0;d<=Math.min(b,a+v-2*u);d++){
  const d0=Math.min(d,a-u),d1=d-d0;
  check(d1<=v-u,"exact apportioned Hecke divisor");
  acc+=lambda(a-u-d0+(b-d)+(v-u-d1),X);
 }
 check(acc===lambda(a,X)*lambda(b,X)*lambda(v,X),"two exact Hecke joins");
 hecke++;
}
check(records*inverseCases*hecke&&unitPass&&squarefree&&repeated&&firstHoles&&vHoles,"coverage");
const out={records,unitPass,squarefree,repeated,firstHoles,vHoles,inverseCases,hecke};if(typeof text==="function")text(out);else console.log(out);
})();