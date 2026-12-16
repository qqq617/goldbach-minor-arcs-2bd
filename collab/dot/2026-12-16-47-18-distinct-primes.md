# 47.18：中间频带只需处理四枚互异素数

接 [47.18 的倒数行缩减](2026-12-16-47-18-row-band.md)。沿用 \(U=Y,\ l=Dj,\ t=VP_1\asymp S,\ r=V'P_1',\ C=NS,\ K=SF\)，把内列记成 \(t=vp\)，两列尺度为 \(V\)（长）、\(R\)（短），\(S=VR\)。本节不另估 \(W(J_*)\) 的带符号抵消，只删去右列共享素数的项。频率帽须按原分离保持光滑，各固定阶导数有统一对数幂界。

在上篇同一端点检验中，\(\log_A V\ge.283029,\ \log_A R\ge.059685\)，\(h-\log_A R\ge.110584,\ \log_A V-h\ge.110594,\ \log_A(C/V^2)\ge.040253,\ \sigma-h\ge.172445\)。短素数不可能等于长素数。为复算这些界，在上篇 32 个角点的 \(d\) 两端代入 \(\log_A V=\pi-d,\ \log_A R=\eta-c_j\)。

写 \(T=\sum_{v,p}T_{vp}\)，\(T_p=\sum_vT_{vp},\ T_v=\sum_pT_{vp}\)。原行 \(B_c(z)=\mathbf1_{(z,c)=1}|T(c,A\bar z)|^2\)，用
\[
 B'_c(z)=B_c(z)-\sum_p|T_p|^2-\sum_v|T_v|^2+\sum_{v,p}|T_{vp}|^2
\]
替换；后三项也只在单位点取值，省略了相同自变量。恰好只保留两份内列的四枚素数互异的项。

## 1. 共享短素数 \(p\)

固定 \(p\) 后，单位自变量 \(x\) 换成 \(x\bar p\bmod c\)，只剩长度 \(V\) 的分母列。由 [逐点除数界](2026-12-16-pointwise-quotient-trim.md)，因 \(H<V\)，逐点 \(|T_p|\lesssim V\)，所以 \(\sum_p|T_p|^2\lesssim R V^2\)。另一方面，[573(1)](../codex/573-even-moments-for-integer-denominators.md) 的 \(m=2\) 给
\[
  \big\||T_p|^2\big\|_{L^2(c,x)} \lesssim
  (C^2+V^3H)^{1/2} V H\lesssim C V H.
\]
允许仅在 \(p\) 与 \(c\) 互素处求和。按 \(p\) 作三角不等式，\(\|\sum_p|T_p|^2\|_2\lesssim CSH\)。

## 2. 共享长素数 \(v\) 或两枚都共享

固定单位代表 \(0<x<c\) 后，取 \(x_v=x\bar v\bmod c\) 在 \((0,c)\)。一列频率在 \(a=0\) 补一项、用互反和 Poisson，有
\[
 T_{vp}(c,x)=-\psi_{vp}(0)+H\!\!\sum_{\substack{b\in\mathbf Z\\p\mid x_v-bc}}
 \widehat\psi_{vp}\left((b-x_v/c)H/p\right).
\]
约分和取倒数只在相应单位条件下用。因为 \(H/R\) 有固定幂余量，除总计任意负幂的尾，只留 \(b=0,1\) 且 \(|x_v-bc|\ll c R A^\epsilon/H\)。每一这样的 \(v,b\) 至多有除数级个 \(p\mid x_v-bc\)，分子不为零。又 \(v(x_v-bc)=x+k c\) 给 \(|k|\lesssim 1+S A^\epsilon/H\)，且 \(v\mid x+k c\ne0\)。先数这些整数、再用除数界，活跃的 \(v\) 只有 \(\lesssim S/H\) 个（把 \(A^\epsilon\) 计入小幂）。每个活跃 \(v\) 的共振列在求和后至多 \(\lesssim H\)，其余零频补项的总绝对值 \(\lesssim R\)。所以
\[
  \sum_v|T_v|^2\lesssim VR^2+SH\lesssim SH,\qquad
  \sum_{v,p}|T_{vp}|^2\lesssim S+SH\lesssim SH .
\]
全体 \((c,x)\) 计数 \(\lesssim C^2\)；于是两者的 \(L^2(c,x)\) 范数均 \(\lesssim CSH\)。

## 3. 接回正确的频带

在原非负行放大的全频表达式里，行标签总权至多 \(\lesssim C F L_o=C N=N^2S\)。因此上述三种要减、加的正量，除以 \(N^2S^3\) 后，逐点界分别给 \(\lesssim V/S=1/R\)、\(H/S\)、\(H/S\)，都有固定幂节省。不能把四素数余式 \(B'\) 本身当作非负量。将它的 \(L^2(c,x)\) 范数用原四次矩和上述三部分估计，仍有 \(\|B'\|_2\lesssim CSH\)。所以 [上篇](2026-12-16-47-18-row-band.md) 的 Parseval 和稀疏频带删选原样适用，且 \(\mathcal G,G_r(k),J_*\) 不变。待证的带符号中间频带里，\(B'\) 只含四枚互异的右素数，无共享素数例外；仍未给出总体节省。
