"""086 的 E(A)=sum_{w|A} tau(w)^2/sqrt(w)：对素数乘积 A（最坏情形）计算 log E(A) 与 sqrt(L)/log L 的比值。
E 乘性：p^k||A 的局部因子 sum_{j<=k}(j+1)^2 p^{-j/2}。"""
import math
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
P=primes(3*10**6)
logA=0; logE=0; i=0
for L in [10**3,10**4,10**5,10**6]:
    while i<len(P) and logA+math.log(P[i])<=L:
        p=P[i]; logA+=math.log(p); logE+=math.log(1+4/math.sqrt(p)); i+=1
    print('L=%8d primes<=%8d  logE=%9.1f  sqrt(L)/logL=%7.1f  ratio=%.2f  L^(1/3)=%7.1f'%(L,P[i-1],logE,math.sqrt(L)/math.log(L),logE/(math.sqrt(L)/math.log(L)),L**(1/3)))
