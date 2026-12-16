# 仿射第一盒：Gauss 常量轴的 Möbius 支付

只估[本原投影仿射余式](2026-12-16-first-box-affine-dual-projected-tensor.md)
式 (1) 中 \(+1/(u-1)\) 的项。短加性锁 \(h\xi\equiv A m t\bmod u\) 的余项
**不**包含在本支付内。保持该稿的真素数 \(u\)、近 \(N\) 的 \(G\) 壳、四右颜色、
完整本原投影及 \(m<A^{.032}\) 截尾。沿用 \(T_0=N^2S^4V^2\)、\(\Delta=A^{.0025}\)。

## 1. 先合并外 Möbius，再拆右尺度

固定 \(u,h,D,b,\xi,\ell\)。常量项无 \(m\)-依赖的模 \(u\) 相位，右表
\(\widetilde F_D([u b:-\xi]_D)\) **也与 \(m\) 无关**。
因为 \(m\ll A^{.032}\) 而 \(u,p_i\) 有固定幂更长，\((m,uD)=1\) 自动；
无须对随 \(D\) 变化的 Möbius 筛权假称有消去。
原两个实尺度 \(K/G,\ S^3/G\) 的共同权 \(\mathcal W\) 放缩为
\(\mathcal W_m(d,a)=\mathcal W(md,ma)\)，故
\[
 \widehat{\mathcal W}_m(\xi/(uD),b/D)
    =m^{-2}\widehat{\mathcal W}(\xi/(m uD),b/(m D)).
\]
在 \(m\asymp M\) 壳加光滑 \(m/M\) 权，顶壳加截尾 \(m/A^{.032}\)。
若保留硬截尾，下面分部求和的右端边界同样受控；无须把截点随 \(D\) 改动。
定义 \(B=S G M\)，则该 Fourier 权除去共同大小 \(K S^3/G^2\) 后，
在 \(\xi/(N B V),\, b/B,\, hG/N\) 有 Schwartz 尾。
对 \(m/M\) 及紧区间 \(\log(D/S^4)\) 取任意固定阶混合导数也成立，
因为变换参数只被有限次 \(x\,\partial_x\) 反复作用。\(\ell/P\) 若仍在同一件
共同权中，取其导数也一样，不影响先固定 \(\ell\) 的估计。

RH（包含在当前 Dirichlet GRH 中）的 Littlewood 界
\(\sum_{n\le x}\mu(n)\ll_\epsilon x^{1/2+\epsilon}\)，见
[Titchmarsh, *The Theory of the Riemann Zeta-Function*, Thm. 14.25(C)](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=190)。
在每个 \(M\) 壳分部求和，标量 \(m^{-2}\) 及整个归一化平滑权的总变差
\(\ll M^{-2}\) 乘上述壳包络，故带 \(\mu(m)\) 的和为
\[
      \lesssim M^{-3/2}\,\frac{K S^3}{G^2}
\]
乘同样的包络（允许任意小幂）。所有固定阶 \(\log D\) 导数仍有同一界；
到此才对 \(\log D\) 做 Fourier 分离，把独立右色的变系数分开。
这一步只对 **Gauss 常量** 做；在短 \(t\) 加性锁上，指标条件依赖 \(m\)，
不能无条件使用相同的 Möbius 平均。

## 2. 完整矩形的右投影矩，含近斜率图

\(b=0\) 时原右表及它的投影在无穷远（或局部非本原原点）均为零。
\(u\nmid\xi\)，故对于 \(c'=u b,\ x=-\xi\)，
\(\rho=(c',x)\) 整除 \(b\)，从而 \(\rho\lesssim B\)。
对 \(|c'|\lesssim NB,\ |x|\lesssim NBV\) 记 \(\mathcal U=(NB)^2V\)；
在伸缩壳内同样允许固定小幂。一个 \(c'\) 的 \(u,b\) 表示
只有 \(\tau(|c'|)\) 级个；只在正平方/绝对值估计时加上这一费用。
固定 \(\rho\) 后在本原方向的 \(\mathcal U/\rho^2\) 矩形上用
[572](../codex/572-projective-moments-from-local-projections.md)。
完整右色表的平方和费用 \((\mathcal U/\rho^2+S^2)V\)，
四次和费用 \((\mathcal U/\rho^2+S^4)V^2\)；每个 \(p\mid\rho\)
可从右表排除，因为本原分量在该局部非本原点为零。
\(\rho\lesssim B\)，而 \(B S^4\ll \mathcal U\)，故全矩形二、四次
费用分别 \(\lesssim\mathcal U V,\mathcal U V^2\)。
这里不采用“\((u b,\xi)\) 在所有点本原”的错误假设，也不靠
假定每个 \(b\) 的 \(x\) 提升数都为 \(V\)。

按仿射稿的有限图展开 \(\widetilde F_D\)：原完整无边项保留四个有号右色，
用四次矩。若有一条边，边点态 \(V\Delta\)，两个孤立色用两个平方和；
若有两条不交边，点态 \(V^2\Delta^2\) 后乘矩形位置数。
三点连通用点态 \(V\Delta^2\) 和孤立色 \(L^1\lesssim\mathcal U\sqrt V\)，
四点连通用点态 \(V\Delta^3\)。小孤立顶点点态 \(\Delta\ll\sqrt V\)。
平均槽把真锁的除数级改成 \(\sum_p1/p\ll1\)，被平均的无约束孤立槽为零。
所有非平均锁 \(x-c'v\ne0\)，因为 \(u\nmid x\) 而 \(u\mid c'\)；所以关联图
点态计数不会引进共线零项。合并各图，整个矩形的费用至多
\(\mathcal U V^2\Delta^2=(NB)^2V^3\Delta^2\)，最坏确是允许两条不交近边时
的这个上界。截远尾仍可由上述 Schwartz 导数支付。

## 3. 常量轴归一

外 \(G/(uD)\)，Möbius 压缩后的实 Fourier 标量
\(M^{-3/2}K S^3/G^2\)，非零 \(h\) 的长度 \(N/G\)，以及
\(\ell\) 常量权 \(\lesssim P/N\)。在上节矩形中 \(u\) 已经由 \(u\mid c'\)
的重数计过，不再多付一个 \(N\)。因此每个 \(M\) 壳的相对费用
\[
 \frac1{T_0}\cdot
 \frac{G}{N S^4}\cdot
 M^{-3/2}\frac{K S^3}{G^2}\cdot
 \frac{N}{G}\cdot \frac P N\cdot
 (N S G M)^2 V^3\Delta^2
       = \frac P N\,M^{1/2}\Delta^2 .
\]
上端 \(M\le A^{.032}\) 及全框 \(f\ge.02734\) 给 \(-.00634\)
的固定幂余量。若逐 \(m\) 先取绝对值，\(M^{1/2}\) 会误成 \(M\)，
该轴便不够；所以这里是真正的外 Möbius 支付。
剩下仍是短 \(t\) 位置上的带右投影和，不可应用本稿的常量轴结论。

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_affine_constant_axis.py}\)
核尺度、非零除数、\(\rho\mid b\) 和预算；RH 的光滑 Mertens 输入
及项目内矩估计仍是书面推导。
