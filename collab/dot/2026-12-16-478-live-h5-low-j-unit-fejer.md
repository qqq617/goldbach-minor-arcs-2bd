# #478 高左标记、低 D：真素数 Fejér 行的低频与右零条带

在 [#478 式 (4)](../codex/478-the-long-left-factor-in-a-single-interval.md) 已恢复的 \(\mathcal H'_5\) 余域，考察前述高左标记、低 D 的素数因子图。只在真实源处取 \(U=P_{d_L},l=De,t=V\)，右长列 \(V\) 为真素数。下列尺度在源内取与
\[
(\nu,\pi,\eta,j)=(.264743,.499179,.060769,.147650)
\]
分别相差不超过 \(.000005\) 的小格，\(\nu=d_L,\ j=\log_A D\)。不以这个矩形取代原左有序、右筛权或真实父格。置 \(q=\pi+\eta,\ N=A^\nu,\ S=A^\sigma,\ F=A^f,\ H=A^\gamma\)（允许固定对数幂），\(\sigma=\pi-j,\ f=\nu-j-\eta,\ \gamma=2q+f-1,\ C=NS,\ D_4=C^2(SH)^2\)。结论只对这一格的**一个正四次行上界**：其中任意 \(O(A^{.055300})\) 个带符号 Fejér 频率（包括正、负或零频）可作为有幂余量的误差；也可加入右零条带，变为下述不减常数的整除核。剩余顶频没有给逐点界。

## 1. 真样本及正比较

用 [#417](../codex/417-a-marked-prime-in-any-short-product.md) 第一次方差的 \(u>d_0\) 两真标记素数；固定一个实模式，保持 \(u-d_0=lg,\ g\ll F\)（原小公因子固定时只改对数尺度）。沿 [#476](../codex/476-a-short-right-factor-beyond-the-old-diagonal.md) 与 [#574](../codex/574-removing-repeated-sample-columns.md) 的逆元行写 \(c=ur,\ X=Ag\bar d_0\bmod c\)，\(r\asymp S\) 为真内列素数。\(A,g,d_0\) 在 \(u,r\) 上是单位，\(r>u,d_0,g\)，故 \(X\) 在两坐标都是单位。给定 \(c\) 时 \(u,r\) 由尺度区分。相同 X 迫使 \(c\mid g_1d_2-g_2d_1\)，该整数绝对值 \(O(FN)\ll c\) 且 \((g_i,d_i)=1\)，故标签相同。原位置数不超过 \(O_*(N^2S)\)：给定 \(u,d_0,r\) 后 \(g\mid u-d_0\)。Hölder 于是给原行 \(\mathcal R\) 的充分界
\[
 |\mathcal R/C^2|^4\ll_* (H^2/S)\,M_4/D_4.
\]
\(O_*\) 允许任意小幂；实模式和原区间的分离先做，使用 [#515](../codex/515-a-fourth-moment-for-projective-prime-sums.md) 的共同光滑帽，不把以后任意不光滑联合权说成有同一光滑性。

沿 [#584](../codex/584-fourth-moment-on-inverse-rows.md)、[#586](../codex/586-fejer-rows-with-composite-moduli.md)，令 \(J_0\asymp F/\log^{O(1)} A\)，使实际 \(l\) 满足 \(J_0|l|/u\le1/8\)。定义
\[
 \Omega_u(y)=\left|J_0^{-1}\sum_{0\le m<J_0}e_u(my)\right|^2
 =\sum_{|\tau|<J_0}\lambda_\tau e_u(\tau y),\quad
 0\le\lambda_\tau\le J_0^{-1},\quad\sum\lambda_\tau=1.
\]
因 \(A\bar X\equiv-l\pmod u\)，真点上 \(\Omega_u(A\bar X)\gg1\)。只在正的 \(T^4\) 上放宽到固定真 \(u,r\) 的全部单位 \(X\bmod c\)，并不把 \(u,r\) 放到整数。取实、虚部各自的实表，写 \(T=\sum_s z_s,\ B_2=\sum_s|z_s|^2\)，\(z_s=\mathbf1_{s\nmid c}\sum_{a\ne0}\beta_s\psi_s(a/H)e_c(aX\bar s)\)，平截帽一致光滑紧支。Poisson 平滑尾之后，给定 \(X\) 的近零相位见证为 \(s b=X+\kappa c\)，\(|b|\lesssim_* c/H,\ |\kappa|\lesssim_* S/H\)。每个右整数非零且只有除数级选择；加回删除的 \(a=0\) 常数不超过 \(O_*(S)\) 个平方项。用权衰减或 dyadic 尾得 \(B_2\ll_* SH\)。而 \(\sum_{x_u}^*\Omega_u(A\bar x_u)\le u/J_0\)，加右坐标并合计约 \(C^2/F\) 行。由 #584 的 Newton 恒等式，重复项付 \(O_*(D_4/F)\)，吸收一半 \(T^4\)，只需不同 \(s_i\) 的 \(E_4\) 带号和。

## 2. 正、负低频的绝对误差

令 \(Q=\prod_{i=1}^4s_i,\ k=\sum_i a_i Q/s_i\)；各 \(s_i\) 真素数互异，\(0<|a_i|<s_i\)，故 \((k,Q)=1,\ k\ne0\)。**不**要求 k 在 u 或 r 上是单位。只对右单位坐标作加性正交，\(\tau\) 的该元系数精确为
\[
 \bigl(r\mathbf1_{r\mid k}-1\bigr)\mathrm{Kl}_u(A\tau,k\overline{rQ}) .
\]
命中 \(r\mid k\) 时第二参数可写 \((k/r)\bar Q\)。那个 \(-1\) 是每个 \(k\) 项的真右零扣除，不只在 \(r\nmid k\) 时出现。

估 \(|\mathcal K_\tau|\) 时先回到 X 上的和，\(|E_4|\ll T^4+B_2^2\)。[#573 式 (1)](../codex/573-even-moments-for-integer-denominators.md) 的 \(m=2\) 在完整单位上给 \((C^2+S^3H)(SH)^2\ll D_4\)，因 \(\sigma+\gamma-2\nu\le-.001702\)；每个 c 的真实双素数位置唯一。\(B_2^2\) 由上述一致界也付 \(O_*(D_4)\)。故任何带符号的频率子集 \(\#I\ll A^{.055300}\) 满足
\[
 \left|\sum_{\tau\in I}\lambda_\tau\mathcal K_\tau\right|
 \ll_*D_4 A^{-.001009},\qquad
 H^2/S\le A^{.000951+o(1)}.
\]
相乘在原四次归一中节省 .000058，尚可扣小幂。这是在已合法正比较中的有号系数删除，**不是**原 \(\mathcal R\) 的逐项新相消。

## 3. 另一种等价目标：加入右零条带

固定 \(X\bmod r=0\), \(X\bmod u=x\ne0\)。此时真表是 \(T_u(z)\) 删去 \(s=r\) 的一项，\(z=x\bar r\pmod u\)，\(T_u(z)=\sum_s\sum_{a\ne0}\beta_s\psi_s(a/H)e_u(az\bar s)\)，全部 \(s>u\)。删项的模 u 表示良好，大小 \(O_*(H)\)。Poisson 对每个 s 有统一的大小 \(O_*(1+H(1+H\|z\bar s/u\|)^{-K})\)；倒数剩余类各有 \(O(S/u)\) 个 s。因此 \(\max|T_u|\ll_*S,\ B_{2,u}\ll_*SH\)（\(H<u<S\)）；删 s 后平方表仍至多 \(B_{2,u}\)。

为估 \(\sum_{u,z\ne0}|T_u(z)|^2\)，将每个 \(\psi_s(x)\) 用固定大周期的 Fourier 级数乘共同紧窗表示，系数关于模式任意多项衰减，允许它随 s 任变。每个模式的光滑 a 权总变差 \(O(1+|m|)\)。对乘法单位群 Parseval，非主特征的 Gauss 绝对值平方为 u，a 和由 Pólya–Vinogradov 及分部求和界为 \(O(\sqrt u(1+|m|)\log u)\)。对真素数 u 上的所有非主特征，s 和由本原乘法大筛估 \(\ll_*(N^2+S)S\)；方均值的 \(u/(u-1)\) 有界。主特征 Gauss 平方为 1，直接付 \((SH)^2/u\) 每个 u。逐光滑模式用 Minkowski 得
\[
 \sum_{u,z\ne0}|T_u(z)|^2\ll_* N^3 S+S^2 H^2 .
\]
乘 \(S^2\) 的最大值平方和 \(O(S)\) 枚真 r，另付删 \(s=r\) 的 \(O_*(N^2SH^4)\) 四次项。加上 \(B_{2,u}^2\)，条带上 \(\sum|E_4|\) 至多
\[
 D_4\,O_*(N/H^2+S/N^2+H^2/S^3+1/S),
\]
最小指数节省 .087652。故带任意一部分 Fejér 权加入这条带都已绝对付清（\(\sum\lambda_\tau\le1\)），可改用**不减常数**的 \(r\mathbf1_{r\mid k}\) 核。仍不扩大真 \(u,r\)。现在剩下的是保留原真素数与联合频率的顶带有号估计，不能由上述绝对值界或本注推出逐点修正闭合。

[有限复验](check_478_live_h5_low_j_unit_fejer.py)：原行注入、CRT 的两类整除、真 k 非单位和负频率，以及 16 个有理尺度角点。本注没有 Lean 形式化。
