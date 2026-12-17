# #478 低 D 行顶频：中心化后二参数的稀疏删段

沿[真素数 Fejér 低频与右零条带](2026-12-16-478-live-h5-low-j-unit-fejer.md)的同一真实小框、实模式及光滑共同表。保留 \(h\ne0,\ |h|<J_0\ll u\) 顶频，\(u,r\) 仍是真素数且 \(u\nmid A\)。这里在此前合法的**正四次行上界**内再次精确改写，并不直接截原线性余式的相位。

## 1. 只删真正的均匀分量

沿前注绝对付清的右零条带，取不减常数的 \(r\mathbf1_{r\mid k}\) 核。令 \(A_{u,r}(b)\) 为右四异项在 \(r\mid k,\ (k/r)\bar Q=b\bmod u\) 的原权和；定义中没有因子 r。由 \(c=ur,\ e_u(-b X_u)=e_c(-rbX)\)，且
\[
 c\mid k\bar Q-rb
 \quad\Longleftrightarrow\quad r\mid k,\quad(k/r)\bar Q=b\bmod u,
\]
有精确反演
\[
 A_{u,r}(b)=\frac1{ur}\sum_{X\bmod ur}E_4(ur,X)e_u(-bX_u).
\]
每个频率的系数是 \(\sum_{u,r,b} r A_{u,r}(b)\mathrm{Kl}_u(Ah,b)\)。对每个真 \(x_u\ne0\)，\(b\mapsto b x_u+Ah/x_u\) 遍历模 u；故 \(\sum_b\mathrm{Kl}_u(Ah,b)=0\)。可从所有 b 的系数减掉同一个 \(E_4(ur,0)/(ur)\)，不改任何有号频率。本稿只对这样定义的 \(A^\circ\) 删段，有
\[
 r A^\circ_{u,r}(b)=\frac1u\sum_{X\ne0\bmod ur}E_4(ur,X)e_u(-bX_u).
\]
不能对未中心化的原 \(b=0\) 作下面的单独估计。

## 2. 中心化 b=0 与任意逐态小集合

真 u 上 \(Ah\ne0\)，所以 \(\mathrm{Kl}_u(Ah,0)=-1\)。由 [#585 式 (1)](../codex/585-mixed-moments-off-the-zero-class.md) 在去掉**完整零类**后估同一光滑表四次量，允许 X 在 u 或 r 上非单位。真 c 的 \(u,r\) 标签由分离尺度唯一；对 \(|E_4|\ll T^4+B_2^2\) 的 \(B_2^2\)，仍由非零整数 \(X+\kappa c\) 的 Poisson 除数界 \(B_2\ll_*SH\) 合计。于是
\[
 \sum_{u,r,X\ne0}|E_4|\ll_* (1+S/N)D_4.
\]
把 \(b=0\) 项取绝对值并以 \(\sum_h\lambda_h\le1\) 合计，费用为 \(O_*(D_4(1/N+S/N^2))\)，最坏指数 \(-.177937\)。

更一般，每个 \((u,r,h)\) 可另指定 a priori 或依实际指数标签而变的集合 \(\mathcal B_{u,r,h}\subset\mathbb F_u^\times\)，只要求 \(\#\mathcal B_{u,r,h}\ll A^{.044500}\) 一致。用 Weil 的 \(|\mathrm{Kl}_u(Ah,b)|\le2\sqrt u\)，以及上式 \(1/u\) 的归一和对 \(b\) 一致的绝对值界，费用至多
\[
 O_*\left(D_4 A^{.044500}(N^{-1/2}+S N^{-3/2})\right).
\]
同一 \(\pm5\cdot10^{-6}\) 指数框中该最坏指数 \(-.001068\)，重乘 \(H^2/S\le A^{.000951+o(1)}\) 后仍有 .000117 的余量。可同时删有符号小 b 和小逆 \(\bar b\) 两条带（单位代表按绝对值），因为两者的并集仍满足数量界。可依 \((u,r,h)\) 变，但**不能**删大集合，不能应用到未中心化系数。只剩顶 h、中心化的普通单位 b 的密集有号相关，未得到目标逐点界。

[精确复验](check_478_live_h5_centered_fejer_top.py) 核对整数正交、整周期零均值、第二参数零时的完整指数排列和尺度端点；未形式化。
