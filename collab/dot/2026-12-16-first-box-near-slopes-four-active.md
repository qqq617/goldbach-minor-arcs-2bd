# 第一盒四活跃：两条短对偶斜率相近的部分可支付

沿用[三活跃除数谱](2026-12-16-first-box-integer-r-three-active.md)的整数 \(u,r\) 及四色分离，
并用[单条短逆元射影直线占位界](2026-12-16-first-box-short-inverse-projective-line-occupancy.md) §1。
四槽都活跃。在逐槽 Poisson 峰的有号展开中，有至少一对 \(|v_i-v_j|\le A^{.0025}\) 的部分
可在原短 \(\ell\) 掩码下支付。这里的 \(v_i\) 是右素数单表的**整数 Poisson 提升**，不是外差商
\(\ell\)，也不是除数谱 \(k=n/r\)。所有斜率互相疏离的四右相关仍未估。

## 1. 保留原掩码并先清掉零端常量

设 \(C=NS,\ V=S/H,\ K=HS^2,\ L=CV,\ F=N/P\)。
在换边后的位置 \(u\asymp N,r\asymp S,|Z|\ll C V A^\epsilon\)，始终留
\((u,A)=1,\ \ell Z\equiv-A\bmod u,\ \ell\asymp P\)。故 \(Z\) 在模 \(u\) 为单位，尤其
\(Z-urv\ne0\) 对每个整数 \(v\) 成立。共同帽 \(\widehat\kappa(-KZ/(uD))\) 先按三活跃稿 §3
在 \(\log D\) 分离，外壳保留一个与各右素数无关的可积包络。把 \(r\) 权上确界 \(O(S)\) 提出，
归一之前的公共因子 \(K S(H/S)^4\) 乘 \(C^2 V^3\) 恰为 \(E_4=N^2S^4H^2\)。

为了说清哪些是实际 Poisson 峰，先在**原 \(\mathcal R_G\) 的三角不等式**处使用
[乘性轴稿](2026-12-16-first-box-divisor-character-principal-axes.md) §3 的高频帽：
\[
 H_0=H A^{-.0027},\quad
 \psi^{\rm hi}_p(a)=\psi_p(a/H)-\phi_p(a/H_0),\qquad
 \phi_p(t)=\psi_p((H_0/H)t)\rho(t),\quad \rho(0)=1 .
\]
由 [554 §1](../codex/554-completing-every-solution-of-the-congruence.md) 对低端整张表估计
\((\mathcal R_G^{\rm lo}/N^2 S^2)^2\lesssim (G/F)^{3/2} H_0/\sqrt S\)，全框指数至多
\(-.0000575\)。**不能**在已展开的有号四次矩里直接扔掉低端。此后只估高频帽，按
两套共同光滑帽之差处理；不宣称高频帽在 \(H\) 尺度下有统一导数。

高频帽在零为零。对每个右素数 \(p\nmid ur A\)，置 \(z_p\equiv Z\overline{ur}\bmod p\)；
局部中心归一的精确 Fourier 公式为
\[
 \frac SH \widehat f_p(z_p)
 =\frac S p\sum_{v\equiv z_p\ (p)}
   \left[\widehat\psi_p(Hv/p)-\frac{H_0}{H}\widehat\phi_p(H_0v/p)\right]
 -\frac{S m_p}{H p}(p\mathbf1_{p\mid Z}-1).
\]
其中 \(m_p=\frac1{p-1}\sum_{a\ne0}\psi_p^{\rm hi}(a)\)，每槽可有不同帽及共轭。
对每色汇合后，末项的总改动 \(O(A^\epsilon)\)：非零 \(z_p\) 处逐项 \(O(1/p)\)，而
\(p\mid Z\ne0\) 只有除数级个。展开四表，凡选到至少一张这样的基线，完全用三活跃稿
§3 的 \(L^2,L^4\) 及 \(2,4,4\) Hölder 支付；更少的真表用 Cauchy 和位置数。
这些范数也适用于扣基线后的各套峰表；两套短帽分别用
[585](../codex/585-mixed-moments-off-the-zero-class.md) 并除以 \(H\)。
处理互反实相位时以原 \(V\) 为尺度，因为 \(H_i\le H\)，每个 \(Z\bmod ur\) 的代表
仍 \(O(V A^\epsilon)\)，不是 \(O((S/H_0)A^\epsilon)\)。所以单表二、四次和仍分别
至多为 \(C^2 V^2,(1+S/N) C^2 V^3\)（吸收小幂）。

此后逐槽选 \(H_i\in\{H,H_0\}\)，令 \(V_i=S/H_i,\eta_i=H_i/H=V/V_i\)。
峰值 \(B_{p,i}(v)\) 包含 \(S/p\)、颜色模式及必要符号，
\[
 |B_{p,i}(v)|\ll_B \eta_i(1+|v|/V_i)^{-B}.
\]
任意远尾可截到 \(|v|\ll V_i A^\epsilon\)；以下先按定倍壳估计，乘各峰衰减后合计，
或在此截点只损任意小幂。所有主锁仍为 \(p\mid Z-urv\ne0\)，不要求 \(r\) 素数或 \((u,r)=1\)。

## 2. 一条近斜率边的平方均值

记 \(\Delta\ge1\)，设色槽 \(i,j\) 的配对表为
\[
 B_{ij}(c,Z)=\sum_{|v-w|\le \Delta}\ \sum_{\substack{
        p\ {\rm 色}\ i,\ t\ {\rm 色}\ j;\ (pt,cA)=1\\
        p\mid Z-cv,\ t\mid Z-cw}}
             B_{p,i}(v)B_{t,j}(w),\quad c=ur .
\]
各 \(Z-cv\) 非零且在固定幂高度内，故逐 \((v,w)\) 的两枚素数选择为除数级。
有效 \((v,w)\) 个数为 \(O(\min(V_i,V_j)\Delta A^\epsilon)\)；
乘 \(\eta_i\eta_j\) 不超过 \(V\Delta A^\epsilon\)。这给点态界 \(|B_{ij}|\lesssim V\Delta\)。

反过来固定 \(p,t,v,w\)，两条右锁是模 \(pt\) 的**一条**有限射影直线：
\(Z\equiv ur\,w_{pt}\bmod pt\)，其中 \(w_{pt}\equiv v\bmod p,\ w_{pt}\equiv w\bmod t\)。
固定直线占位界给原短 \(\ell\) 位置至多 \(\lesssim NPV\)；
此处 \(pt\asymp S^2\)，各余类不需同一居中代表。不超过 \(O(S^2)\) 个 \(p,t\)。
因此
\[
 \sum_{\rm mask}|B_{ij}|\lesssim C^2 V^2\Delta/F,\qquad
 \sum_{\rm mask}|B_{ij}|^2\lesssim C^2 V^3\Delta^2/F .
\]
对另两色完整有号峰表 \(U_k,U_l\) 用 [585] 的全位置第四矩后做 Cauchy，
得到一个**带实际短掩码**的四槽签名和，其中共同光滑权 \(b\) 取上界：
\[
 \left|\sum_{\rm mask}b(u,r,Z,\ell)B_{ij}U_kU_l\right|
 \lesssim C^2 V^3\Delta\sqrt{(1+S/N)/F}.                 \tag{1}
\]
**从未**对未限制的右色 \(k,l\) 逐素数取绝对值。本节只给这一条边的结果，不能把 (1)
宣称适用于任意额外切出的子和。

## 3. 对六条边作有限容斥

对四色有序峰元组写 \(E_{ij}=\{|v_i-v_j|\le\Delta\}\)。按六条边作容斥；对于每个
非空边集 \(I\)，只限制 \(I\) 中已经列出的边，未列出的边仍不限制。
逐峰位置上的乘积准确按图的连通分量分成局部汇合表。
一条边由 (1)；两条不交边用上面两个**原掩码**的平方和界，归一是 \(\Delta^2/F\)。

若有三点连通分量，取其中 \(V_i\) 最小的一槽领头，再沿固定生成树选余槽。
选峰幅度前的次数为 \(\lesssim \min(V_i)\Delta^2\)；乘三枚 \(\eta_i\le1\)
后点态至多 \(V\Delta^2\)，依然由非零除数锁给每枚素数除数级选择。
原掩码总位置 \(\lesssim C^2V/F\)（固定 \(u,r,\ell\) 有 \(O(SV)\) 枚 \(Z\)），故此三槽
表的掩码平方和 \(\lesssim C^2 V^3\Delta^4/F\)。用第四槽完整有号峰表的 \(L^2\)，
归一是 \(\Delta^2/\sqrt{VF}\)。四点连通同理点态 \(V\Delta^3\)，乘掩码总位置，
归一 \(\Delta^3/(VF)\)。若三条斜率完全相等，三枚不同右素数的积整除同一个
\(Z-cv\)，而 \(0<|Z-cv|\ll C(S/H_0)A^\epsilon\ll S^3\)，所以连这类短位置也没有；
不需要将这个零结论强加于不等但相近的三条斜率。

取 \(\Delta=A^{.0025}\)。以闭框符号 \(z,\sigma,q\) 及 \(f=z+\sigma-q,\ h=z+\sigma+q-1\)，
(1) 的相对指数至多 \(.0025+(q-2z)/2\le -.0062\)。
其他三类均有更强余量（精确值见角点检查）。
因此选任意足够小的总损失后仍达到短第四矩所需的 \(A^{-.006}\)。
结论只裁掉**至少一对相近**的整数短峰，四枚右素数仍不同；没有估计
\(|v_i-v_j|>\Delta\) 对每个 \(i<j\) 都成立的签名和，也没有证明整个第一盒。

复算：\(\texttt{python -B -X utf8 collab/dot/check_first_box_near_slopes_four_active.py}\)
查 CRT、带任意复峰值的图分解和容斥，以及全部闭框角点；占位和矩估计仍为书面证明。
