# 47.18 原真行的样本特征四次矩：可去大振幅，留下常规带的有符号和

承接 [#476 §2](../codex/476-a-short-right-factor-beyond-the-old-diagonal.md) 的原 \(N^2S^3\) 方差预算和 [#578 §1](../codex/578-rational-differences-in-primitive-characters.md) 的有理数大筛。先在原物理正平方里支付内因子共享，再在未作整数峰掩码的表上作**精确**乘法展开；原真样本的乘法能量使大 \(|\widehat E|\) 谱段绝对付清。进一步可精确删去低振幅与高 \(|D|\) 段。这里只估**本原角色**谱段；没有支付全部非本原谱或剩余常规谱，也不与直接整数峰稿的带符号掩码交换。

## 1. 实际真样本、原帽及互素内对

留原真 \(u,d\asymp N,\ u-d=lg>0,\ l\asymp L,\ r=v_0p_0,\ c=ur\), \((d,c)=(A,c)=1,\ g\ll F=N/L\ll R\)。有 \(\gcd(g,c)=1\)。真实样本
\[
  X_{l,g}=Ag\bar d\bmod c,\qquad X_{l,g}\bmod u=-A/l .
\]
仍取实际真 d，**不用** #476 允许的整数 d 放大；保留真 d 是对原正平方的一条合法充分路径。外原权、可提出的帽模式及任何仅依赖外位置的单位/AP/区间过滤合写作 \(\omega(l,g;u,r)\)，以 \(A^\epsilon\) 为统一包络。先在原线性外 g 和中作 dyadic \(g\asymp G\le O(F)\)：原 W 对这类互斥外子集线性、只付对数个块。

如原 W 推导，第一次实帽用 #476 的同一个频长 H，先按实际未取整比较/光滑模式分离再开平方；两份 real cap 模式可以不同。精确混合式为 \(T_i\overline{T_j}\)，外模式系数合入 \(\omega\)，各内系数 \(\beta_i(s,a)\) 与 \(\overline{\beta_j(t,b)}\) 仅依赖内标签（模数的原真互素筛仍保留），且 \(|\beta_i|,|\beta_j|\ll A^\epsilon,\ 0<|a|,|b|\ll H A^\epsilon\)。原先验证的统一可和/对数总包络照常，系数和频率尾在多项式规模展开前选任意负幂精度；不把随 \(l,g,r\) 动态变化的系数插进 #578。也可在原正平方前按模式 Cauchy，只留下合法共同单模式的正量；本文证明允许精确混合，不需要把混合项说成正量。这里不对 p 的系数施加新的 GRH；本证明只用 #578 所许任意有界共同标签系数。

先减两内分母共享任一长或短因子的原二槽（没有乘法特征掩码）。点态包络 \(\sum_v|T_v|^2\ll SH A^\epsilon,\ \sum_p|T_p|^2\ll S V A^\epsilon=S^2 R^{-1}A^\epsilon\) 来自[原共享标签稿 §1](2026-12-16-4718-original-adaptive-weighted-overlaps.md)及固定 p 的 \(|T_p|\ll V\)、\(\sum_p |T_p|\ll S\)。两个不同帽用组标签 Cauchy，同短长交集用 \(\sum_s|Z_s|^2\ll SH A^\epsilon\)，故外量 \(O(N^2 S A^\epsilon)\) 乘这些包络，归一相对 \(H/S,\ R^{-1}\) 均有固定节省。然后恰只留 \((s,t)=1\)；没有把已付共享项偷放在后来选的谱段内。保险的实际顺序是先固定原共同模式及 g 子块，再去共享，再对所剩未作整数峰掩码的原实项作第 2 节完整 Fourier。

取 \(Q=st\), \(\kappa=a t-b s\)（若每槽相位已有 A，按原式只算一次 A）。各内频自身本原及 \((s,t)=1\) 保证 \((\kappa,Q)=1\)、\(\kappa\ne0\)。\(Q\asymp S^2,\,|\kappa|\lesssim SH A^\epsilon\)；给定 \((Q,\kappa)\) 有 \(O(1)\) 有序半素数分法，一旦划分，\(a,b\) 各由自己模数下的类唯一恢复（原短频窗小于各分母）。合并为与 c 无关的 \(b_{Q,\kappa}\)，\(\sum |b|^2\ll (SH)^2 A^\epsilon\)。#578 的有理帽长参数 \(S/H\) 容许前述小幂（Dyadic 加细），只用其 §1 一般形式，不把该文两整素分母的例子硬套到本半素数。

## 2. 真样本乘法能量及两边的确切正规化

记 \(E_c(X)=\sum_{l,g:X_{l,g}=X}\omega(l,g;u,r)\)，
\(\widehat E_c(\chi)=\sum_{X\in U_c} E_c(X)\overline{\chi(X)}\)。
同 \(X\) 首先由模 u 恢复 l（原 L 远小于 u，帽尾已去）；再固定 l 时由
\((g_1-g_2)u\equiv0\pmod r\)，且 g 远小于 r，恢复 g。逐 c 的样本数 \(\ll LG A^\epsilon\)，故 Parseval 给
\[
 \sum_{\chi\bmod c}|\widehat E_c(\chi)|^2\ll c L G A^\epsilon .
 \tag{1}
\]
本文用更强结论
\[
 \boxed{\ \sum_{\chi\bmod c}|\widehat E_c(\chi)|^4
  \ll c(LG)^2\bigl(1+G^2N/S\bigr)A^\epsilon.\ }                  \tag{2}
\]
正交后四份权均可取绝对，真单位样本乘积等号变成
\[
        G_1D_2-G_2D_1=cj,\quad
        G_1=g_1g_2,\ G_2=g_3g_4,\quad
        D_1=d_1d_2,\ D_2=d_3d_4 .
\]
其中 \(G_i\asymp G^2,\ |j|\ll G^2N/S\)（尺度对数项照前）。先定前两个合法 \((d,g,l)\)，共 \(\ll(LG)^2 A^\epsilon\)，再定 j（含 j=0）。**这里使用真 \(d_1,d_2\) 为 \(N\)-尺度素数，因而 \((D_1,G_1)=1\)**，\(G_2D_1\equiv-cj\bmod G_1\) 给 \(G_2\) 一个类及 \(O(1)\) 候选。继而 \(D_2\) 唯一，分解 \(G_2,D_2\) 及 \(l=(u-d)/g\) 只付除数级；不需要把原单位/AP 过滤改成完整类，且剩余本可空。因 χ 正交的系数是 \(\varphi(c)\asymp c\)，得到 (2)。其对所有角色成立，而非只对本原者。

给去共享后的表写 \(U_c(X)=\sum b_{Q,\kappa} e_c(A\kappa X\overline Q)\)，仍逐项要求 \((Q,c)=1\)。定义 \(D_c(\chi)=\sum b_{Q,\kappa}\chi(\kappa)\overline{\chi(Q)}\)。为避免符号错，设 \(\widehat U_c(\chi)=\sum_X U_c(X)\overline{\chi(X)}\)，则本原 \(\chi\bmod c\) 有精确
\[
   \widehat U_c(\chi)=\tau_c(\bar\chi)\chi(A)D_c(\chi),\qquad |\tau_c(\bar\chi)|=\sqrt c.
 \tag{3}
\]
其在非单位 \(\kappa\) 上的 Gauss 和真为零；不必任意删去 \(\kappa\) 的非单位子表。原求和若写成 \(\sum_X \overline{E_c(X)}U_c(X)\)，便是 \(\varphi(c)^{-1}\sum_\chi \widehat U_c(\chi)\overline{\widehat E_c(\chi)}\)。若原外权在式 (1) 中不取共轭，先将定义中的 \(\omega\) 共轭即可；(1),(2) 不受影响。原实部只需单侧上界，本文对删段 **各自绝对估计**。

明确其余诱导成分：若 \(c=q d_*\), \(\chi=\chi_q \times 1_{U_{d_*}}\) 且 \(\chi_q\) 本原（可 q=1），完整局部因子一般为
\[
 \sum_{X\in U_c}\overline{\chi(X)}e_c(A\kappa X\bar Q)
   =\tau_q(\overline{\chi_q})\chi_q(A\kappa\,\overline{Qd_*})\,
            c_{d_*}(\kappa).
\]
这是 CRT 下的全 Gauss 因子，\((Q A,c)=1\)；绝非一律等于 (3) 或零。本文不凭 (2) 单独付这些系数；它们原先若有兼容的付款即可并用，否则都原样留在不足项中。即便只保留已验证的本原枝，这仍不控制其常规振幅区。

## 3. 本原大、弱振幅段的绝对付款

令 \(C=NS\)。真 \(u,v_0,p_0\) 在三处分离尺度上，整数 c 的标签重数有界。按 #578 §1，
\[
 \sum_{c}\sum_{\chi\bmod c}^{\rm prim}|D_c(\chi)|^2
    \ll (C^2+S^3 H)(SH)^2 A^\epsilon
    \ll C^2(SH)^2 A^\epsilon.
 \tag{4}
\]
在独立放宽角点 \(\sigma+h-2y\le-.008839\)。结合 (1) 与最多 \(O(C)\) 个 c，\(\sum_{c,\chi}|\widehat E_c(\chi)|^2\ll C^2 N A^\epsilon\)。任意已先给定的（c,χ）子集可限制这两个非负平方和，但若为求 (4) 改了在同一 \(D_c\) 内逐标签的支持，不可自动套用。其 Gauss 正规化因子 \(\sqrt c/\varphi(c)\asymp C^{-1/2}\)，故基本 Cauchy 是 \(C^{3/2}\sqrt N SH\)，除以真正 \(N^2S^3\) 恰为 \(H/\sqrt S=A^{m/2},m=2h-\sigma\)。

* 高样本段 \(|\widehat E_c|>\sqrt N A^{.018}\)。由 (2) 和 \(G\ll F,\ LG\ll N\)，该段总样本平方 \(\ll C^2N A^{\max(0,2f+y-\sigma)-.036+\epsilon}\)。与 (4) Cauchy，最坏归一指数 \(m/2+\max(0,2f+y-\sigma)/2-.018\le-.0011785\)。
* 在上段已去的剩余，若 \(|D_c|>SH A^{.022}\)，用 \(\sum |D_c|\le (SH A^{.022})^{-1}\sum |D_c|^2\)、样本逐点 \(\le\sqrt N A^{.018}\)，带同一 Gauss 因子。归一 \(m/2+.018-.022\le-.0020055\)。
* 若 \(|D_c|\le SH A^{-.004}\) 或 \(|\widehat E_c|\le\sqrt N A^{-.004}\)，用弱的一侧幅度和总计 \(O(C^2)\) 个 (c,χ)（另一侧的 (1) 或 (4)），或两边 Cauchy；归一 \(m/2-.004\le-.0020055\)。重叠选为先删前段后的余集，无混合漏项。
* 可选联合尾（与上一三条取并集）：在 \(|D_c\widehat E_c|>SH\sqrt N A^{.037}\) 上，以计数测度正规化 \(C^{-2}\)，(2),(4) 对 \(D_c/(SH),\widehat E_c/\sqrt N\) 用 \(L^2,L^4\) 控乘积 \(L^{4/3}\)。尾 L¹ 由门限的 −1/3 次方乘其 \(4/3\) 次矩，归一指数 \(m/2+(\max(0,2f+y-\sigma)-.037)/3\le-.00045416\)。可以直接不选此更窄裕量以保留方便。

所以本原谱只需保留
\[
  A^{-.004}<|D_c|/(SH)\le A^{.022},\qquad
  A^{-.004}<|\widehat E_c|/\sqrt N\le A^{.018}
\]
中的原有符号 Gauss 配对。阈值允许固定微小损耗，角点已经独立放宽。不是以经筛样本平方低于原 (1) 的结论；也不作经验“低高频随机独立”的推断。共享内因子与实帽合法模式的交叉已在 §1 逐份付款；**不**叠加另一 Poisson 整数掩码后仍声称 (3),(4) 有效。见[有限乘积碰撞、Gauss 因子、角点复算](check_4718_native_sample_chi_amplitudes.py)。
