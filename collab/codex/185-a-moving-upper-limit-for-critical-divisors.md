# 在同一个偶数上删去一段随最小左素因子移动的临界除数

固定 [184 式 (3)](184-compensating-the-prime-rows-at-the-original-even-shift.md) 的充分大偶数 \(A\) 和 \(0<\varepsilon<1/64\)，保留题设 Dirichlet GRH。写 \(L=\log(2A)\)，\(U=\lfloor A^{1/16}\rfloor\)，\(X=\lfloor A^{1/4}\rfloor\)，\(V=\lfloor A^{15/128}\rfloor\)。在该篇两段 \(\mathcal L_i\) 中，\(ap+bc=A,\ p,b\) 为素数，\(b\nmid A,\ U<a\le X,\ p>V,\ (ap,A)=1,\ a\) 平方自由，且 \(bc\ge A/L^{T_0}\)。两段的 \(b\) 区间分别为 \((B_*,A^{29/64}]\)、\((A^{29/64},A^{15/32-\varepsilon}]\)，其中 \(B_*=(\sqrt A/U)\exp(L^{1/25})\)。相应的最小左素因子 \(u=P^-(a)\) 分别大于 \(U\)、\(A^{1/24}\)。记 \(j=\omega(a)\)，\(k=\#\{r\mid a:r\le U,\ r\ {\rm prime}\}\)。左权是 \(k-1\)。

**定理。** 固定 \(\eta>0\)，定义
\[
 W_b(u)=\min\!\left(U,\left\lfloor
            (A^{4-\eta}/(b^7u^5))^{1/8}\right\rfloor\right),
 \qquad F_b=\left\lfloor\sqrt A/(bL^D)\right\rfloor .
\]
对任一段和每个固定 \((j,k)\)，逐个原偶数有
\[
 \sum_b(\log b)\left|
   \sum_{\mathcal L_i(b),\,\omega(a)=j,\,k(a)=k}
     (\log p)\sum_{\substack{e\mid c\\F_b<e\le W_b(P^-(a))}}\mu(e)
          \right|\ll_{\varepsilon,\eta,K} A L^{-K}.                 \tag{1}
\]
空区间取零。\(K>0\) 任意，184 中的 \(D,T_0\) 可固定。故在 184 (3) 中，可把两个临界内和的下限分别提高到 \(\max(F_b,W_b(P^-(a)))\)，总差为 \(O_{\varepsilon,\eta,K}(AL^{-K})\)。这给每个 \(b\) 保留完整的除数符号。

## 同余偏差和两个移动端点

写 \(a=uv,\ m=vp,\ n=um\)。\(v=1\) 对应 \(j=1\)，其余情形用 \(u<P^-(v)\) 唯一选出 \(u\)，\(v\) 的素因子两两不同。在 \(u\le U\) 和 \(u>U\) 两段内，对 \(v\) 的 \(j,k\) 计数限制各自独立。暂舍 \(n<A/L^{T_1}\)，按 \(K\) 取足够大的 \(T_1\)。总费用用稀疏整数集合上的 \(\tau(n)^{O(1)}\tau(A-n)^{O(1)}L^{O(1)}\) 和 Cauchy 支付。将 \(e\mid c\) 写为 \(um\equiv A\bmod be\)。所有实际出现的 \(e\) 均平方自由且 \((e,A)=1\)，因为 \((n,A)=1\)。求进程偏差时减去 \({\bf1}_{(um,be)=1}/\varphi(be)\)。

在 \(b,e,u,m\) 的每个非空二进盒上分别记尺度为 \(R,S,N,M\)，\(x=MN\gg A/L^{T_1}\)，\(x\ll A\)。对取绝对值的各 \(b\) 选各自的相位。实际范围内
\[
 b^2 e\le A^{1-2\varepsilon},\qquad
 (u^{5/4}b^{7/4}e^2)^4\le A^{4-\eta}.
\]
盒长的固定倍数和 \(A/x\) 的对数幂可由严格余量吸收。另有 \(R>2\max(S,N)\)，\(RS,N\) 均比 \(M\) 小一个固定幂。于是 [182 的两因子色散引理](182-dispersion-with-the-two-original-modulus-factors.md) 适用。这里短素数 \(u>A^{1/24}\) 始终有固定幂长，只用该引理证明中的 Fouvry (C.2) 部分。

为保留移动边界，具体可用截断 Perron。对整数乘积的限制 \(uv\le X,\ um\le A-A/L^{T_0},\ be>\sqrt A/L^D,\ b^7e^8u^5\le A^{4-\eta}\) 等，在阈值上取相应的半整数。对 \(v>1\)，用长列上的阈值 \(P^-(v)-1/2\) 实现 \(u<P^-(v)\)，另行处理 \(v=1\)。各变量的盒可先按原不等式是否有解筛选。所有乘积至多是 \(A\) 的固定幂，阈值与被比较的整数至少相差 \(1/2\)。例如取高度 \(A^{100}\) 和实部 \(1/L\)，截断误差即使逐项求和也为负幂小。每个积分花固定对数幂，实部的单变量权经分部求和有界。长列重新按 \(vp=m\) 合并后绝对值 \(\ll L\tau(m)^{O(1)}\)。短列仅多出 \(u^{it}\)，\(|t|\le A^{O(1)}\)。Dirichlet GRH 对非主特征给素数段的扭和 \(O(\sqrt N L^{O(1)})\)，可再去掉整除辅助整数 \(d\) 的 \(O(\tau(d))\) 枚素数。因此 Fouvry 所需的 Siegel–Walfisz 误差仍一致成立。两个模数因子各自的权仍是单变量权。[184 对有虚移的素数和的估计](184-compensating-the-prime-rows-at-the-original-even-shift.md) · [Fouvry，条件 (1.3) 与 (C.2)](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4)

回到原边界，对每个 \(a,p,b\) 先合计单位中心。若 \(W_b(u)>F_b\)，所得恰为
\[
 \frac{{\bf1}_{b\nmid n}}{b-1}
   \left(M_\varphi(W_b(u);An)-M_\varphi(F_b;An)\right),\qquad
 M_\varphi(y;s)=\sum_{\substack{e\le y\\(e,s)=1}}\frac{\mu(e)}{\varphi(e)} .
\]
两端均 \(\ge A^{1/32}\) 对充分大的 \(A\) 成立，故 [178 (4)](178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md) 付任意负对数幂。乘 \(\sum_b(\log b)/(b-1)\ll L\)，再合计原 \(a,p\) 即得 (1)。此论证先在指定的每个 \((a,p,b)\) 上消去了进程中心。

## 一个对两个 \(b\) 窗口同时有效的带宽

取 \(\eta=1/400\)。若 \(j\ge3\)，有 \(u\le A^{1/12}\)。当 \(be\le A^{1/2+1/512}\) 时，
\[
   b^7e^8u^5=(be)^8u^5/b
       \le A^{4+1/64+5/12-7/16}=A^{4-1/192}.
\]
所以在 **整个** \(F_b<e\le U,\ be\le A^{257/512}\) 带内，三枚及以上素因子的左余因子贡献为 \(O_K(AL^{-K})\)。这条带越过 \(\sqrt A\) 一个固定幂。若 \(j\ge4\)，必在第二窗，\(u\le A^{1/16},\ b>A^{29/64}\)，相同计算可取 \(be\le A^{1/2+1/64}\)。若 \(j=5\)，用 \(u\le A^{1/20}\) 可取 \(be\le A^{1/2+3/128}\)。三个结论都可直接把相应的乘积上限加入 (1)，单位中心仍是两个端点的差。

单素数 \(a\asymp A^{.15}\)、\(b\asymp A^{.449}\)、\(e\asymp A^{.059}\) 就超出了 (1) 的色散范围。下一篇在 (1) 可用的区域分别计算两种真实除数符号在每个偶数上的质量。[186 的两种符号](186-matching-prime-and-semiprime-critical-divisors.md)
