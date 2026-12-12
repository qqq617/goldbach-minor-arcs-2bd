# 用有限差分证明普通 Mertens 界

本篇证明[第四篇](04-remove-modulus.md)的式 (13)。[MertensTheorem.lean](MertensTheorem.lean) 的 `ordinary_mertens` 给出
\[
 \boxed{\quad\exists C\ge0\quad\forall x\in\mathbb N,\ x\ge1\quad
 \left|\sum_{j\le x}\mu(j)\right|\,(1+\log(x+2))^{101}\le Cx.\quad}
\]
证明只在 \(\Re s>1\) 处理 Dirichlet 级数。下面 \(L=\log x\)，在 Lean 中主尺度写作 \(T\)。先考虑充分大的 \(L\)，证明的常数不要求显式或实用。

## 1. 有限近似和下界

设 \(Z(s)=(1-1/s)\zeta(s)\)。对每个正整数 \(Y\) 和 \(\Re s>1\)，
\[
 \left|Z(s)-(1-1/s)\sum_{n\le Y}n^{-s}-\frac{Y^{1-s}}s\right|
 \le 2|s-1|/Y.                                                     \tag{14}
\]
对 \(r\ge1\) 和 \(r\le a\le r+1\)，先对 \(a^{-s}\) 用中值不等式得
\(\left|a^{-s}-(r+1)^{-s}\right|\le |s|/r^2\)。再对
\(a^{1-s}-a(1-s)(r+1)^{-s}\)
用一次中值不等式，推出 (14) 近似式在 \(Y=r,r+1\) 两点的差至多
\(|s-1|/r^2\le 2|s-1|(1/r-1/(r+1))\)。将差相加并取极限即得 (14)。
[ZetaStep.lean](ZetaStep.lean) · [ZetaEuler.lean](ZetaEuler.lean)

以下固定
\[
 Y=\lfloor L^{2048}\rfloor,\quad R=1+\log Y,\quad\delta=R^{-32},
 \quad s=1+u+it,\quad 0<u\le\delta,\quad |t|\le L^{353}.
\]
有 \(|1/Z(s)|\le R^{27}\)。具体地，若 \(|t|<1/16\)，(14) 在 \(Y=1\) 给
\(|Z(s)-1|\le2|s-1|\le1/4\)。若 \(|t|\ge1/16\)，置 \(s'=1+\delta+it\)。使用 Mathlib [Nonvanishing.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/LSeries/Nonvanishing.lean) 的 `DirichletCharacter.norm_LFunction_product_ge_one` 在模 1 的情形
\[
 1\le|\zeta(1+\delta)|^3|\zeta(s')|^4|\zeta(1+\delta+2it)|.
\]
首项底数至多 \(6/\delta\)，另两点均有 \(|s|/|s-1|\le17\)（分别代入两点）。(14) 的余项至多 \(\delta\)，有限和至多 \(R\)，故 \(|Z(1+\delta+2it)|\le4R\)。合起来
\[
 1\le (6/\delta)^3(17|Z(s')|)^4\,68R
   \le (R^{26}|Z(s')|)^4\qquad(R\ge100).
\]
最后用 \(0\le 1-n^{-d}\le d\log n\) 比较 (14) 的两点有限和，得
\(|Z(s)-Z(s')|\le 2\delta+5\delta R^2\)。乘 \(R^{26}\) 后至多 \(1/2\)，所需下界成立。
[水平增量](ZetaTrunc.lean) · [近似式比较](ZetaMove.lean) · [乘积不等式](ZetaProduct.lean) · [下界](ZetaLower.lean)

## 2. 有限差分

置 \(s_i=1+(i+1)/L+it\)，\(\Delta f_i=L(f_i-f_{i+1})\)。对每个固定 \(k\le512\) 和固定非负整数 \(i\)，一致于上述 \(t\)，
\[
 |\Delta^k(1/\zeta(s_i))| \le R^{O_{i,k}(1)} .
\]
这里 \(R\) 的任何固定次幂最终都小于 \(L\)，同时每个固定 \(i\) 的 \((i+1)/L\le\delta\)。证明要点如下。

* \(\Delta^k n^{-s_i}=n^{-s_i}(L(1-n^{-1/L}))^k\)，且 \(L(1-n^{-1/L})\le\log n\)。因此 (14) 中有限和的差分至多 \(R^{k+1}\)，单项 \(Y^{1-s_i}\) 的差分至多 \(R^k\)。
* 余项差分至多 \((2L)^k O_i(L^{353}/Y)\)，\(k\le512\) 时最终至多 1。
* \(\Delta(fg)_i=(\Delta f_i)g_{i+1}+f_i\Delta g_i\)，
  \(\Delta(f^{-1})_i=-(\Delta f_i)/(f_i f_{i+1})\)。这两式允许对差分阶数归纳。先处理 \(s_i^{-1}\)，因 \(|s_i^{-1}|\le1\) 且 \(\Delta s_i=-1\)。再处理 (14) 右边、\(Z(s_i)\) 和 \(Z(s_i)^{-1}\)，最后乘回 \(1-1/s_i\)。

记 \(K=512,\ \sigma=1+1/L\)。由 \(i=0\) 的结果和绝对收敛的 \(1/\zeta\) 级数，
\[
 \left|\sum_{n\ge1}\frac{\mu(n)}{n^{\sigma+it}}(1-n^{-1/L})^K\right|
       \le L^{1-K}.                                                 \tag{15}
\]
Lean 中 [ZetaTwist.lean](ZetaTwist.lean) 的 `twist_bound` 对每个 \(t\) 给出充分长的截断和界 \(2L^{1-K}\)。下一步固定 \(L\) 后只需有限多个 \(t\)，故可以同时选择截断长度。没有把逐频的收敛擅自变成整段上的一致收敛。
[尺度](ZetaScale.lean) · [差分](ZetaDiff.lean) · [取逆与小误差](ZetaRegular.lean) · [采样点](ZetaNodes.lean) · [有限和](ZetaFinite.lean)

## 3. 用有限傅里叶求和恢复锐截断

置 \(P=L^2,\ M=\lfloor L^{352}\rfloor,\ \rho=L^{-110}\)。定义
\[
 F_M(z)=M^{-2}\left|\sum_{j=0}^{M-1}e^{2\pi i jz}\right|^2,\qquad
 B(y)=
 \begin{cases}
 e^{\sigma(y-L)}(1-e^{-y/L})^{-K},&L/2\le y\le L,\\
 0,&\text{其余情形}.
 \end{cases}
\]
对 \(z=y/P+1/4\)，令
\[
 B_*(y)=\sum_{a=0}^{M-1} B(P(a/M-1/4))F_M(z-a/M).
\]
由离散正交性 \(F_M\) 在这 \(M\) 个平移下的和恒为 1。在闭区间 \([L/2,L]\) 上，\(B\) 的模和 Lipschitz 常数均至多一个仅依赖于 \(K\) 的 \(C\ge1\)，因 \(1-e^{-y/L}\ge1/3\)。所有 \(y\) 上有 \(|B_*|\le C\)。

若 \(0\le y\le P/4\)，且与两个端点的距离均超过 \(\rho\)，距离至多 \(\rho\) 的节点累计误差至多 \(C\rho\)。其余节点的 \(z-a/M\) 距最近整数至少 \(\rho/P\)，因为 \(z\in[1/4,1/2]\)。用几何和界，便有
\[
 |B_*(y)-B(y)|\le C\rho+2C P^2/(M\rho^2)\le5C\rho .
\]
两端各自的窗口 \(|\log n-A|\le\rho\) 上，
\[
 \sum 1/n\le(e^{A+\rho}-e^{A-\rho}+1)e^{\rho-A}
   =e^{2\rho}-1+e^{\rho-A}\le5\rho
\]
最终成立。若 \(\log n>P/4\)，则 \(n^{-\sigma}\le e^{-L/8}n^{-1-1/(2L)}\)。由于
\(\zeta(1+u)\le6/u\)（\(0<u\le1\)），全部插值误差对带权级数贡献至多 \(74CL\rho\)。
[核与几何和](FejerKernel.lean) · [平移求和](FejerPartition.lean) · [插值](FejerInterp.lean) · [网格参数](FejerScale.lean) · [乘子](SharpProfile.lean) · [端点与尾部](SharpMass.lean)

将 (15) 的无扭转权乘以 \(B_*(\log n)\)，每个 \(F_M\) 展开为 \(M^2\) 项，每个系数的模为 \(M^{-2}\)，频率 \(|t|\le2\pi M/P\)。因此所有节点贡献至多 \(2CM L^{1-K}\le 2C\rho\)。合并得到权 \(B(\log n)\) 下的和为 \(O_K(L^{-109})\)。对整数 \(x=e^L\)，该和恰为
\[
 e^{-(L+1)}\sum_{\sqrt{x}\le n\le x}\mu(n).
\]
余下的整数个数至多 \(\sqrt x\)。又 \(1+\log(x+2)\le 2\log x\) 最终成立，得到所需的 101 次对数幂节省。最后扩大常数覆盖所有 \(x\ge1\)。
[频率合计](FejerTwist.lean) · [截断还原](SharpStrip.lean) · [误差合计](SharpError.lean) · [整数窗口](SharpRecover.lean)

在本目录执行 `python -B verify.py --mertens` 可将本篇的 24 个模块组装为独立 Lean 文件，只导入 Mathlib。
