# 顶部真单位行：短 u 谱的正 Fourier Gram 强化

沿 [旧有号 u-谱](2026-12-16-first-box-inverse-row-short-u-spectrum.md)、
[联合谱交项](2026-12-16-first-box-inverse-row-joint-short-spectrum.md)。
这里是同一原真单位积中**实际未补偿的物理投影**的更宽范围：
u 谱基数 \(M_u\le A^{.1342}\)（直接不拆 v 输入也可到 .124）；
共同取 β 窄谱 \(M_\beta\le A^{.115}\) 仍付。
不自动放宽旧射影本原补偿，不放宽另一个与短内除数相交的 .011 办法，
不估完整宽谱或 D8。

## 1. 在正 Cauchy 内使用归一 Fourier Gram

沿用原 \(c=u\beta,\ u\asymp N,\beta\asymp S,(u,\beta)=1\)、
真 \(v\ne0,y\) 单位，\(\mathcal N=C^2(SH)^2\)。
左同权 \(f_u(v)=R_u(v)-\rho_u1_{v\ne0}\)，
\(\rho_u=P_\nu/(u-1)\ll\rho=P/N\)。原实模式和精确 \(V\)
周期化照前注；若需要保留四异右素数，用同一互斥四色的期望
而不在有号积里另加模数相依标签门。

取原 CRT 投影 \(P_u\) 到 \(\Gamma_c\subset\mathbb F_u\)，
\(|\Gamma_c|\le M_u\)，任意依赖 \(u,\beta\)，不依赖物理位置。
对原有号 \(\sum f_u(v)(P_u Z)\overline{Z'}\) 先在真单位做 Cauchy，
两个正平方用 \(|f_u|\le R_u+\rho_u1_{v\ne0}\)。
**此后**只在被投影正平方将原 \(R_u\) 用正光滑包含 \(R_u^+\) 控制；
不改原 \(f_u\)、不把光滑替换当作有号恒等式。
取固定非负 \(\nu^+\in C_c^\infty\) 在原短 \(\ell/P\) 支集上
支配原有界权，
\(R_u^+(v)=\sum_{\ell\ne0}\nu^+(\ell/P)1_{\ell v=A_0\ (u)}\)。
这里 \(A_0\) 真单位，\(\ell\) 支持在 \(o(u)\) 内；
如有小幂包络则统一先提出。

标准归一基 \(u^{-1/2}e_u(v\bar\beta t)\) 下，
\(R_u^+\) 的精确 Gram 元是
\[
       G(t,t')=\frac1u\sum_v R_u^+(v)e_u(v\bar\beta(t-t')).
\]
对角是 \(O(P/u)\)。任意非零 \(s\bmod u\)，
\[
 \sum_v R_u^+(v)e_u(sv)
   =\sum_{\ell\bmod u}^*
       \Bigl(\sum_{j\in\mathbb Z}\nu^+((\ell+j u)/P)\Bigr)
                                  e_u(s A_0\bar\ell).
\]
周期帽的 Fourier 系数为
\((P/u)\sum_{n\equiv m(u)}\widehat{\nu^+}(Pn/u)\)；
全 \(\ell^1\ll1\) 由一致 Schwartz 衰减。
完整 Kloosterman 和，首指标 \(m=0\) 时为 \(-1\)，否则 Weil
给 \(2\sqrt u\)，故非对角 \(O(u^{-1/2})\)，对 \(A_0,s\) 一致。
在 \(\Gamma_c\) 上 Schur，并把 \(\rho_u\) 的正均值用 Parseval，
得到对于任何在该谱的 \(Y\)，
\[
 \sum_v(R_u(v)+\rho_u1_{v\ne0})|Y(v)|^2
          \lesssim \left(\rho+\frac{M_u}{\sqrt N}\right)
                         \sum_v |Y(v)|^2.                     \tag{1}
\]
如只取真 v 单位，正放到全部 \(v\) 合法。
这不是用任意 \(\ell\)-相依权作 Weil，而是原正平方的同一光滑包含。

## 2. 真单位 y 的 u-投影实际范围

只投影 u 时，未经投影的相对 \(Z'\) 范数
\(\lesssim\mathcal N\)，由 #573 真单位二表矩及 \(R_u\ll1\)。
在第一平方，保持真实 \(y\) 单位，按 \(v\) 取 (1)。
若不拆输入，完整 \(v\) 的任何 \(x\) 已因 y 真单位而非零，
投影正收缩与 #585 给 \(O(1+S/N)\mathcal N\)。
于是直接有
\[
          \text{投影平方}/\mathcal N
            \lesssim PS/N^2+M_u S/N^{3/2}.
\]
\(M_u=A^{.124}\) 时后项指数 \(-.01074\)，开根后
\(-.00537\) 比原缺口 \(+.005285\) 前留严格 \(.000085\)；
联合角落余量 \(.00016\)。

还可更尖：在投影输入先拆 \(v\ne0\) 和 \(v=0\)。
第一支连 y 都真单位，用 #573 自然尺度 \(\mathcal N\)，
再投影收缩及 (1)。第二支固定 \(y\) 只有输入 \(\delta_0(v)\)，
\(\|P_u\delta_0\|_2^2=M_u^{\rm act}/u\)，**先**取此项再用 (1)；
实际输入 \(y\) 单位，不会有 \(x=0\)，可用 #585。
故额外比率 \((M_u/N)(1+S/N)\ll1\)。
总投影平方 \(\lesssim(\rho+M_u/\sqrt N)\mathcal N\)。
取 \(.1342\) 时 \(\rho\le A^{-.02734}\) 且
\(M_u/\sqrt N\le A^{-.010775}\)，开根 \(-.0053875\)；
同角落与 \(2h-\sigma\) 合计至多 \(-.0001275\)。
统一小幂比余量小。两对仍只投影同一边。

## 3. 与 \(\beta\) 窄谱的同侧交项

取旧联合谱的精确交换 \(P_uP_\beta\) 及
\(M_\beta\le A^{.115}\)。保持真单位最终评价；第一非负平方才可放到
全 y。按旧联合谱 §2，**输入 \(v\ne0\)** 的 \(P_\beta\) 自然范数
\(\lesssim\mathcal N\)，其 \(d\le A^{.126}\)、大 \(d\) 希尔伯特–施密特
条款和右表不变。再投影 u 收缩并用 (1)，结果相对
\(\rho+M_u/\sqrt N\)。

输入 \(v=0,y\ne0\)：
先 \(\|P_u\delta_0\|_2^2=M_u^{\rm act}/u\)，再 (1)；
独立 \(P_\beta\) 收缩和 #585 给归一
\((\rho+M_u/\sqrt N)(M_u/N)(1+S/N)\)。
仅双零输入额外 \(P_\beta\delta_0\) 完整平方范数
\(M_\beta^{\rm act}/\beta\)；旧注的实际全水平合计
\(N M_\beta(SH)^4/\mathcal N=M_\beta H^2/N\)（至多常数）
必须先乘入，星号不掩码这人工投影的零输入。
因此这项相对
\[
   (\rho+M_u/\sqrt N)\frac{M_u}{N}\frac{M_\beta H^2}{N}.
\]
在 \(.1342,.115\) 时，单零及双零各分两种因子的最坏
指数分别至多 \(-.17315,-.15629\) 及 \(-.053065,-.036205\)。
(1) 已含中心 pedestal，而相对右对 \(Z'\) 仍为真单位的完整原范数，
没有投影二次。于是交项也按 \(-.0053875\) 开根支付，
在同一对按旧四项恒等式可同时留 \(I-P_u,I-P_\beta\) 补集。
这只用于**同一个完整单位积**，与短 d 展开的全部相交
不能未经证明沿用 .1342（现有短 d 一体化只用 .011）。

本注只证明直接物理投影；不主张把精确 projective u-均值补偿
也提高到同一阈值。补偿仍按旧有号射影注的范围使用。
宽 u 谱、宽 β 谱在真实残余中的共同有号协方差未证。

[有限复验](check_first_box_inverse_row_u_spectrum_gram.py)核 200 个归一 Gram、零输入及精确端点；解析 Weil 估计不由有限检验推出。
