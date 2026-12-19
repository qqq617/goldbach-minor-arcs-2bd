"use strict";
function key(j,a,k){return j*10000+a*100+k;}
function unpack(key){const j=Math.floor(key/10000),a=Math.floor(key/100)%100,k=key%100;return[j,a,k];}
function add(...mm){const out=new Map();for(const m of mm)for(const [k,v]of m)out.set(k,(out.get(k)||0n)+v);return new Map([...out].filter(x=>x[1]));}
function scale(n,m){return new Map([...m].map(([k,v])=>[k,n*v]));}
function shift(j,a,m){return new Map([...m].map(([k,v])=>[k+j*10000+a*100,v]));}
function d(m){
 const out=new Map();
 for(const [K,c]of m){
  const [j,a,k]=unpack(K);
  if(j)out.set(K,(out.get(K)||0n)+BigInt(2*j)*c);
  out.set(key(j,a,k+1),(out.get(key(j,a,k+1))||0n)+c);
 }
 return out;
}
let C=new Map([[key(0,0,0),1n]]),E=new Map(),monomials=0;
for(let m=0;m<=32;m++){
 for(const [k]of C)if(2*unpack(k)[0]>m)throw Error("C normalized growth");
 for(const [k]of E)if(2*unpack(k)[0]>m-1)throw Error("E normalized growth");
 monomials+=C.size+E.size;
 const cc=add(d(d(C)),shift(0,1,C),scale(2n,shift(0,1,d(E))),scale(-2n,shift(1,0,d(E))),scale(-2n,shift(1,0,E)));
 const ee=add(scale(2n,d(C)),d(d(E)),shift(0,1,E));
 C=cc;E=ee;
}
({iterations:33,monomials});