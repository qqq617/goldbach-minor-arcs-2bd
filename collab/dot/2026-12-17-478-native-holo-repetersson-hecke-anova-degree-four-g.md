# #478 真四中心：左右实际小包络与精确剩余指数

续 [实际 ≤2 度](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/61a5b5e3) 和 [h 包络严格度 3](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8a8fbd46)。本注只是同一四度 signed 项的右侧正交与剩余指数，不宣称付款。保留同一强左 #478 全纯顶带比较、真实原 h/g 模式、同一小/过渡几何（\(\mathcal X\le A^{\omega},\ \omega=.000100\)）以及已独立付掉的真实 unit-IE/轴/旧源。一般 Hecke operator 包括 Maaß；**不能**从真 \(\kappa=2\) 几何 Bessel 外观把它换成纯全纯。

## 1. 真 g 的正交，不将依赖 g 的窗偷插进另一谱边

固定真四 prime、h-independent 或已分离的 Fourier/Mellin modes、原 \(D\mid A,\ D\le A^{.001000}\)、真实 \(K,Y\) dyad、几何 C 的物理窗口。原 g 的整数共轭 \(V_g\) 已精确进入右投影线；在上一个证明的标准化实核中，唯一原 g 的定向平移 \(z_0=\epsilon/g\) 已明确放进右点，而不在共用卷积 F 中。原实 \(\widehat w_2(kN/(g c_{\rm old}))\) 等归一真光滑帽照原 \((k/K,g/G)\) 模式分离，所有 \(*\) 小幂来自同一个有限 Schwartz 权；不隔离真 g 的某个 residue 后冒称全列共用。h 同上一个证明按真实帽放进左标量。于是原右 g 系数带 \(1/g\)，固定共同模式向量平方和 \(\ll_*G^{-1}\)，左 h 权平方和 \(\ll_*R\)，没有把任何 signed unit mask 放进新 F。

对三或四个真正主动 prime 集 \(I\)，固定真实 \(\Delta=K/(D P_o)\)，实际右点的实代表为
\[
 g_R(g)=n(-\epsilon D/g)\,a(\Delta^{-1/2}),\qquad
 y_g=a_{\rm in}(g)^{-1}g_R(g)
\]
在 \(\Gamma_0(N_I)\backslash G\)，此处 \(a_{\rm in}\in {\rm SL}_2(\mathbb Z)\) 将 e1 送到同一实际输入线：r,r′ 上 \((D,-\epsilon g)\)，s,t 上 e1。若两个右局部 Sobolev 包络有交，得到整数矩阵 \(\gamma=\begin{psmallmatrix}a&b\\c&d\end{psmallmatrix}\) 搬运 \(v_D(g_2)\mapsto v_D(g_1)\)，且
\[
 a(\sqrt\Delta)n(q_1)\gamma n(-q_2)a(\Delta^{-1/2})
\]
在固定紧集，\(q_i=\epsilon D/g_i\)。中间四项 \(a+q_1 c,\ b+q_1 d-q_2 a-q_1q_2 c,\ c,\ d-q_2 c\)。故 \(|c|\ll\Delta,\ a,d=O_*(1)\)（因 \(D\Delta/G=K/(P_oG)\lesssim_*1\)），而
\[
 |b|\ll_*\Delta^{-1}+ D/G.
\]
真实 near top \(g_*\ge.028000,\ D\le A^{.001000}\)，\(K/(G S^2)\ge A^{-.0032-o(1)}\)，两项 \(o(1)\)；整数 b=0，det 1 使 \(a=d=\pm1\)。即 \(\gamma=\pm n_-(c)\) 重标 c，仍 \(|c|\ll_*G/D\ll S\)。

由于 \(|I|\ge3\)，同时有真 s/t 之一和真 r/r′ 之一。前者要求 e1 保持，故 c 是该 prime 的倍数，因此 c=0；后者在 \((D,-\epsilon g_2)\mapsto (D,-\epsilon g_1)\) 给 \(g_2=g_1\) 模真相应 prime，实际 g 区间远短于它，故相等。这里右点不同的两实平移 \(q_i\) 均实际算入，不拿同一点自重数推交集。局部模板按同一个固定 Sobolev 坐标，故 \(\sum_g\alpha_g U_{y_g}\) 的 L² 范数至多 \(\ll_*G^{-1/2}\)；相对于逐 g 的绝对和 \(O_*(1)\) 有真正 \(\sqrt G\) 因子。左 h 包络与此是同一个 common-mode Hecke bilinear 的另一边，可以同时使用其 \(\sqrt R\) 增益；不是两不相干 estimates 的乘法。

## 2. 实际全四中心仍缺什么

对中心次数 4，展开后的低主动 I 已分别付；只剩 \(|I|=4\) 的真四射影线项。原 Bruhat–Sobolev 同一通用 Hecke norm \(A^\theta\)，几何导数 \(A^{64\omega}\)，常数投影严格为零（k,m 正 annuli），两侧包络如上述合计。相比仅逐 h,g 的前式，**真实**比例多 \(1/\sqrt{GR}\)。保留原真实
\[
 \frac{HS^2}{N}\,z\,\sqrt{G/F}\frac{K}{G S^2}
         (Y/T)^{1/2-\varepsilon}
\]
及完全归一 \(R=S^2/H,\ AFH=N^2S^2\)，可以写成
\[
 \ll_* A^{\theta+64\omega}\frac{HS^2}{N}\,
       z\,\frac K{GS^2}(Y/T)^{1/2-\varepsilon}
\]
乘原 \(N^2S^4\)（可在真 \(Y/T\le1\) hat 上保守去掉末因子）。这是
\(A^{-1/2}S^4\sqrt{G/F}/\sqrt{GR}= HS^2/N\) 的精确尺度归一，不重复付 \(\sqrt G\) 或给高导子另一个税。全顶 \(z,K/(GS^2),Y/T\) 达常量时，真独立 64 角
\[
 \max(h_0+2\sigma-\nu)=.002923,\qquad
 \theta+64\omega+.002923=.118698>0.
\]
三中心 h-only 付款不依赖本稿 g 部分。在四中心，本稿不能宣称任何普通 signed 子域已因这条 bound 整体付款。若**另证**全 C 真离散级数投影，可望去掉 \(\theta\) 和该实截断 Sobolev 的 \(64\omega\)，但即便如此同一标尺还留下 **+.002923**，则仍需真实有号平均，不住在形式 \(\kappa=2\) 核或真假宽度里。四右水平相互变化时的 \(\Gamma_0(L)\) 空间仍不同，不能把对每个 level 的 h/g 包络正交误乘成对 t 的附加均方根。

[Exact overlap and exponents](check_478_native_holo_repetersson_hecke_anova_degree_four_g.py).
