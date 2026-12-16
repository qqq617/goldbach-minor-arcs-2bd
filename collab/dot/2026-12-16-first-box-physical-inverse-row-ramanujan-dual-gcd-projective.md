# 对偶大公因子改进：.442 壳与原始方向矩

这是 [已核 .516 对偶公因子](2026-12-16-first-box-physical-inverse-row-ramanujan-dual-gcd.md)
在**同一个**真行 Ramanujan 换长 (2) 上的改进。
原 \(K,g,b\) 平滑窗、原物理 \(x=0\) 的同壳
补偿、近零 \(\beta\) 和整数锁差的顺序均不改变。
本文只改**对偶** \(k=(|\alpha|,|\beta|)\)，不改
原 \(g=(|K|,|X|)\)，也不涉及 D8。

## 1. 保留自然本原方向后用 #572

沿前注 \(k\sim J,\ \alpha=k\alpha_0,\ \beta=k\beta_0\)。
原定义 \((|\alpha_0|,|\beta_0|)=1\)；
只在 \(u\nmid\alpha_0gn\) 上保留真正左权。
因此
\[
       c=u|\beta_0|>0,\qquad (c,\alpha_0)=1 .
\]
负 \(\beta_0\) 整体变更右斜率符号，分开估。
**这里绝不能复用前注为 m=1 显式 Poisson
所作的非本原扩大。**
当前样本已是本原整数方向；给定 \((c,\alpha_0)\)，
\((u,|\beta_0|)\) 的重数至多 \(\tau(c)\)。
在原共同实模式中，右 p 不依赖 u 的系数为
\[
     f_p(y)=\sum_{\substack{0<|a|\ll H}}
                   b_{p,a} e_p(\epsilon a y)
\]
于有限斜率，且无穷点为零。\(p\mid n\) 等
原同表删项仍将整列置零。实际混合帽在 \(a=0\)
为零，非零短频率在模 p 相异；固定真实实 Fourier
和对数比例模式只添模长有界的权。
所以完整 \(\mathbb P^1(\mathbb F_p)\) 的平均**恰零**，
平方均值
\((p/(p+1))\sum_a|b_{p,a}|^2\lesssim H\)。
这正是 [#572(1)](../codex/572-projective-moments-from-local-projections.md)
所需的本原层；无需将原右系数换成随 p 平滑的表。

记 \(B_0=S^4/(DJ),\ X_0=N B_0\)。
在原 \((u,\alpha_0,\beta_0)\) 盒，
\((c,\alpha_0)\) 大小 \(O(X_0)\)，原体积
\(N X_0 B_0=X_0^2\)。用 #572 的正罩覆盖该盒
（含实际 Fourier 模的 Schwartz 尾按倍壳加权），
一色的二、四次总和各有上界
\[
       (X_0^2+S^2)SH,\qquad (X_0^2+S^4)(SH)^2               \tag{1}
\]
乘允许小幂。若把 \(|\beta_0|\) 再限
\(\mathcal B\) 的一 dyadic 壳，
\(C_{\mathcal B}=N\mathcal B\)，矩形两边
\(C_{\mathcal B},X_0\)；用 #572 的行列式 1
实形变把两边送成 \(\sqrt{C_{\mathcal B}X_0}\)，
式 (1) 中 \(X_0^2\) 可换成 \(C_{\mathcal B}X_0\)。
仍只扩大**正**偶次矩，且扩大到的方向保持本原。
\(B_0<1\) 的尺度和尾按前注用 \(1+B_0\) 与
非零 \(\beta_0\) 的衰减处理，付允许的小幂。

## 2. 大 k：.516 改进为 .442

前注恰同 \(k\)-族展开
\(1_{(k,Q)=1}\)，先固定本原表再引人工 \(\delta\mid Q\)。
若无针 \(\delta=1\)，\(J\gtrsim A^{.291}\gg u\)
下原中心的光滑 k-Poisson 仍任意小。
两针以上 \(\delta\) 仍按前注计 \(J\gtrsim S^2\)
及真 p|k，成本 \(\lesssim H^2/(FD)\)；
在这里 \(D\ge A^{.442}\) 的指数
\(z+\sigma+3q-2-.442\le-.164265\)。
可能的精确整数锁差按前注仅作为分支价格记录；
为了不假设原 high-D 整数等号结论可外推到新区，
在新区若估两针项可直接用下面的原始等号计数：
固定 \(g,n\)，\(\ell\mid A\eta gn\ne0\)，
\(\alpha=k\alpha_0\) 随 \(\ell\) 唯一且 \(k\mid\alpha\)，
故 \((\ell,\alpha,k)\) 只有除数级个。
随后的 u 数 \(\ll N\)，\(\beta=k\beta_0\) 选择
至多 \(\lesssim1+S^4/(D k)\le O(S^4/D)\)，
右使用非整数斜率点态 \(\lesssim S^4\)；
原外因归一后仍 \(\lesssim N^{-1}\)。
这是当前两针正估计中的一项边界核算，不是其余
整个壳的消解。

单针 \(\delta=v\)、\(k=v s\) 的真中心、\(\ell,s\)
双短 GRH 及标记色的逐 u Parseval
**完全沿用前注**：\(\sqrt{PJ/S}\) 乘
\(S\sqrt{H/N}\)。其余三色不随左 \(\chi\) 变动。
这次用 (1) 将它们按 \(L^2,L^4,L^4\) Hölder，
原样本的平均乘积至多
\[
      (SH)^{3/2}
      (1+S^2/X_0^2)^{1/2}(1+S^4/X_0^2)^{1/2}.
\]
于是原归一成本
\[
 \frac{S^2H^2\sqrt{P/N}}{D J^{3/2}}
               (1+S/X_0)(1+S^2/X_0).                        \tag{2}
\]
因 \(S\ge1\)，括号可压成
\(O(1+S^2/X_0+S^3/X_0^2)\)。
用 \(J\gtrsim S,\ J\lesssim S^4/D,\ D\lesssim L
\lesssim HS^2\)（各尾仅任意小幂），三项分别
\[
 \frac{S^{1/2} H^2\sqrt{P/N}}{D},\qquad
 \frac{H^2\sqrt P}{N^{3/2}\sqrt S},\qquad
 \frac{H^{5/2}\sqrt P}{N^{5/2}} .
\]
端点最大指数为
\(.441695-\log_A D,\ -.14854,\ -.21213\)。
所以 \(J\gtrsim A^{.291}\) 的新下界是
\(D\ge A^{.442}\)，留 \(-.000305\)。
不把这个大 k 削去解释成该 D 壳的全支付。

## 3. 无针的次 N range 与最大 D 处 β0 分带

只在 \(k\) 壳严格低于全部右素数时用本节。
取 \(J\lesssim A^{.291}\) 便足够；前注
真中心 k-Poisson、原 \(\ell\) 平滑逆元 Weil 给
统一 \(\sqrt N\) 左成本。若 \(J>u\) 仍有
原文所证任意阶 \((u/J)^C\) 尾。
与上节重合的过渡只需用一条，不重复扣除。

直接四个 \(L^4\) 用 (1)，整个次 N 壳归一
\[
     \frac{S^2H^2\sqrt N}{D J^2}
                        +\frac{D H^2}{N^{3/2}S^2}.             \tag{3}
\]
第一项 \(2\sigma+2h+\tfrac12z\le1.050865\)，
故 \(DJ^2\ge A^{1.052}\) 有 \(-.001135\)；
第二项在 \(D\le A^{.728}\) 有 \(-.001975\)。
例如 \(D\in[A^{.516},A^{.728}],J\ge A^{.268}\)
与上式的对应斜条件均可。上端的壳若需更大 D，
可直接用前注 .224 例，或用下述分带再改进。

**无针壳的混合分带。** 保留 \(J\ge A^{.161}\) 且严格低于全部右素数（\(J\lesssim A^{.291}\) 足够），并令 \(D J^2\ge A^{1.052}\)。将 \(|\beta_0|\) 以层长 \(\mathcal B\) 分带。
在 \(\mathcal B\le A^{.163}\) 的侧，四表中两色用
(1) 的矩形 \(L^2\)，另两色仍用真正非整斜率点态 \(S\)。
归一为
\[
      \frac{\mathcal B H\sqrt N}{S J}
                       +\frac{D H}{S^3N^{3/2}} .
\]
第一项最大 \(-.000425\)，第二项即使
\(D\lesssim HS^2\) 也有 \(-.42979\)。

在 \(\mathcal B\ge A^{.163}\) 的侧，保留
\(c=u|\beta_0|\asymp C_{\mathcal B}\)，
写 \(\alpha_0=x+m c\)（整除算法，负号方向分开），
\(x\bmod c\) 真单位，\(m\) 的选择
\(O(1+X_0/C_{\mathcal B})\)。
将右表由互反改为
\[
     e_p(-a\alpha_0\bar c)
           =e_c(a x\bar p)\,e(-a m/p)\,e(-a(x/c)/p)
\]
（右角整体符号亦可反向）。
固定 m 后，原实 Fourier 的 \(e(\theta a/p)\)
与这里的 \(e(-a m/p)\) 都只是任意有界
\((p,a)\) 系数；[#573(1)](../codex/573-even-moments-for-integer-denominators.md)
**允许这种系数**。只对最后 \(x/c\in[0,1]\)
因子取共同实 Fourier 模，利用 \(|a|/p\ll H/S\)
有统一可积包络，与 m 和 \(\theta\) 无关。
正扩大到 \(c\asymp C_{\mathcal B}\) 的全部整数模，
适用 #573 \(m=2,\ V\asymp S/H\)。
乘实际 m 数（以及 \(c\) 标签除数级重数），
除盒体积 \(C_{\mathcal B} X_0\)，在主要
\(\mathcal B\lesssim B_0\) 的带上有
\[
        (SH)^2\left(1+\frac{S^4}{V(N\mathcal B)^2}\right)
\]
作为每色四次平均。
极远 \(\mathcal B\) 或 \(\alpha_0\) 尾用原 Schwartz
先截 \(A^\epsilon\) 倍；其中 \(1+X_0/C_{\mathcal B}\)
保留 \(1+\) 只造成允许的任意小幂。
四个 L4 合 \(\mathcal B/B_0\) 的体积比，
归一为
\[
      \frac{S^2H^2\sqrt N}{D J^2}
                  +\frac{S H^3}{N^{3/2}J\mathcal B}.
\]
第一项在联合下界 \(D J^2\ge A^{1.052}\) 给 \(-.001135\)，第二项只需 \(J\ge A^{.161}\) 与 \(\mathcal B\ge A^{.163}\)，给 \(-.000685\)。例如 \(D\ge A^{.752},J\ge A^{.161}\) 时第一项更有 \(-.023135\)；指数对 \((.70,.176)\)、\((.60,.226)\) 也满足联合下界；
所有比率仍是原已同权中心和同壳物理零条补偿后的
真对偶估计。没有给其它 D 段、其它 b 窗推断全闭合。


[配套复验](check_first_box_inverse_row_ramanujan_dual_gcd_projective.py)核对原始方向与相关角点；分析估计为书面推导。
