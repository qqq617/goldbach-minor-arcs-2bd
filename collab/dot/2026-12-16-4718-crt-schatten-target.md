# CRT 素因子矩阵：一个尚未证明的 Schatten 充分条件

本篇与 [47.18 真实行完成](2026-12-16-4718-row-completion-target.md) 是不同的充分条件。只考虑外 \(r=P'V'\) 的真二素因子行（47.18，或 31.16 的 444）。45 的 \(r\) 是单素数，无此拆法。**以下没有证明 Schatten 不等式，不关闭任何物理格。**

## 1. 样本是部分置换，不只是稀疏矩阵

取 \(c=u r\)、\(x_u=-A/l\)，对固定 \(c,x_u\) 把共同右表 \(B_c(x)\) 写成矩阵 \(\mathsf B_c(x_u)\)，两轴为 \(x_{P'}\) 和 \(x_{V'}\)。单位条件外补零，计数测度，不按矩阵大小归一范数。可直接用没有频带掩码的共同平方表 \(B_c(x)=|T(c,x)|^2\)。也可用已经另付共享项、仍有 Frobenius 界的共用带符号 \(B\)。这里不能用任何随 \(l\) 或 \((c,k)\) 任意改变的系数，并据此声称共有四次矩。

固定 \(u,r,l\)，\(x_{p}=A g/(u-lg)\bmod p\) 对 \(p=P',V'\) 的每个轴均单射：只要两份分母可逆，交叉相乘后是 \(A u (g-g')=0\bmod p\)，而 \(0<|g-g'|\ll F<p\)。因此行权外的 \(g\) 样本矩阵 \(\mathsf E_{c,l}\) 是一个带有界系数的部分置换，每行每列至多一项，
\[
 \|\mathsf E_{c,l}\|_{\rm op}\le1,\qquad
 \|\mathsf E_{c,l}\|_{\rm F}\lesssim\sqrt F,\qquad
 {\rm rank}(\mathsf E_{c,l})\lesssim F.
\]
若行权为固定的非负 Schwartz 帽 \(w(l/L)\)，由于 \(L\ll N\) 有固定幂余量，可将 \(|l|\ge u/2\) 尾降到任意幂，再由 \(x_u=-A/l\) 的单射将对实际 \(l\) 的平方和放宽到完整单位 \(x_u\)。实际行数（带权或平方帽） \(\ll C L\)。原正平方配对的目标仍为 \(N^2S^3\)，即要求
\(\sum_{c,l}w(l/L)\langle\mathsf B_c(-A/l),\mathsf E_{c,l}\rangle\)
有固定节省。

[573(1)](../codex/573-even-moments-for-integer-denominators.md) 及已付共享项给
\(\sum_{c,x_u}^{*}\|\mathsf B_c(x_u)\|_{\rm F}^2\lesssim C^2(SH)^2\)。故只用 Frobenius 的比较为
\[
 \frac{\sqrt{F C L}\; C S H}{N^2 S^3}
       =\frac H{\sqrt S}, \qquad  F L=N,\ C=NS .                \tag{1}
\]
47.18 真收紧框 \(2h-\sigma\le.003908+\delta-2c_j\)，忽略固定可任选小的 \(\delta\) 时最大正差为 \(.001954\)，并非一个已知的负余量。

## 2. 已经能减的低秩项

任取 \(\mathsf U_c(x_u)\)，所用 Frobenius 总平方 \(\lesssim C^2(SH)^2\)，且在实际行上的总秩 \(\lesssim C L K_0\)（只用一个统一上界也可）。由 \(\mathsf E\) 的算子范数至多 1，
\[
 |\langle\mathsf U,\mathsf E\rangle|
    \le \|\mathsf U\|_{S_1}
    \le \sqrt{{\rm rank}(\mathsf U)}\|\mathsf U\|_{\rm F}.
\]
对外变量 Cauchy，故归一上界为
\[
          \frac H{\sqrt S}\sqrt{\frac{K_0}{F}}.                 \tag{2}
\]
例如原 \(\mathsf B\) 在每份矩阵的最大 \(K_0\) 个奇异分量具有所需 Frobenius 界。行均值、列均值或同时作双边中心化所去的项固定秩且 Frobenius 能量受控。对 47.18 若 \(K_0\le F A^{-.004}\)、\(\delta\le.000010\)，(2) 固定节省至少 .000041（再预留小幂）。一般所需 \(K_0/F\) 比 \(A^{-.003908-\delta}\) 小一个固定幂。

(2) 是对所减部分的**绝对值**界，所以原配对可写成 bulk 加已付误差，不把减去分量视为正质量或无条件减小原有符号和。此前的非单位差、局部 \(\omega\) 稀带及逆坐标 Fourier 带也都是在原配对上分别给的有符号小量；这些操作不与 CRT 矩阵物理单位投影或逐矩阵 SVD 一般交换。求以下充分条件时可以从共同表开始，对所付项在原配对上作差，不能将同一个 Frobenius 定理不加证明用于任意被掩后的矩阵。

## 3. 尚开着的 bulk 条件

在前节绝对值许可的低秩 \(\mathsf U\) 后，令 \(\mathsf B^{\rm bulk}=\mathsf B-\mathsf U\)。若能证明，对某固定 \(p_0\ge2\)，
\[
 \boxed{\quad
    \sum_{c,x_u}^{*}\|\mathsf B_c^{\rm bulk}(x_u)\|_{S_{p_0}}^2
         \lesssim R^{\,2/p_0-1}\,C^2(SH)^2 ,
       \qquad R=\min(P',V')\ \text{的尺度},
 \quad}                                                        \tag{3}
\]
其中 \(\lesssim\) 仅容许任意预定小幂，便可对实际行用
\(|\langle\mathsf B^{\rm bulk},\mathsf E\rangle|\le F^{1-1/p_0}
\|\mathsf B^{\rm bulk}\|_{S_{p_0}}\)，再用 Cauchy。相对于 (1) 改进因子是 \((F/R)^{1/2-1/p_0}\)。

47.18 取 \(p_0=6\)，而 \(\rho-f=\eta+d-y\ge.005971\)，所以 \(\delta\le.000010\) 时指数
\[
 \tfrac12(.003908+\delta)-\tfrac13(.005971)
       \le -.000031333\ldots .
\]
这说明为什么 (3) 在近临界处的第六 Schatten 范数正好够用；第四 Schatten 范数的同形条件仅得 \((F/R)^{1/4}\)，在保守闭包并不够。31.16 的 444 用 \(p_0=4\) 即有大余量，因 \(\rho-f\ge.165837-.047957=.117880\)，而 \(2h-\sigma\le.007584\)。这不证明 (3) 在任一构型成立。

## 4. 已检查的非闭合理由

* Frobenius (1) 不推出 (3)：任意秩一矩阵可在 Frobenius 与任何 Schatten \(p_0\) 范数取相同大小。减去一或两侧平均本身也不推出更高有效秩。
* 若在逆行 Fourier 里改作 \(k=k_r+r\tau\)，\(G_r(k)\) 与 r-局部 Kloosterman 因子在 \(\tau\) 上不变；u-局部完整自相关给对每个定参数的表面 \(\sqrt F\) 增益。但用共同参数表再取 Frobenius 后，估计仍是 \(r^2(\sum_{k_r}|G_r|^2)u^2F\asymp u^2r^3F^2\)，与整体 \(c^2\sum_{k\ll SF}|G_r(k)|^2\) 同尺度，不能抵充 (3)。
* (3) 的矩阵第四矩展开已涉及四个有理差标签以及 p、V 两轴的配对同余；第六矩更多。仅按非零差分列、取 Weil 绝对值再合计全部标签，遗漏完整单位平均的负背景且没有所需幂节省。既有 [行完成的远既约行列式](2026-12-16-4718-row-completion-target.md) 和此处 Schatten bulk 仍是两种尚待解决的途径。

