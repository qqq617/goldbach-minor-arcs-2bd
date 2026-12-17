# #478 a=1 Maaß 的真实完整 m 低 AP 导子、高 G/raw n 片：短 b 的 42 阶矩

承 [高权完整带](2026-12-16-478-retained-r-full-m-low-ap-holomorphic-k4.md)、[全纯权二完整带](2026-12-16-478-retained-r-full-m-low-ap-holomorphic-all-weights.md) 已证的真实 #478 六坐标高左低 D 框，使用同一真四右 \(L=rr'st\) 新谱、\(a=1\)、非零 h、右单位 k/m、双本原 β、项目 Dirichlet GRH。本注是**原 Maaß 谱**的一个独立付款：只取 \(1\le d\le A^{.001500},\ G\ge A^{.026000},\ z=M/(HS^2)\gtrsim A^{-.001000}\)，证明直到真实 Voronoi 顶 \(T\asymp S^4/(Hz)\) 的**全部** m（包括原快速尾）。不是所有 Maaß 或原 #478；同一个 d 以真实诱导贡献从原 AP 相位精确取出，包含 d=1 和原非单位 k 模 g。

## 1. 短 b 的 42 阶矩与固定 A 同边，不用 Deligne

真 AP 表 [237c75c7 式 (1)、4ea12016 §1] 给在 \(b\asymp D\ll G/d\) 的 \(|A_{\chi,b}|\ll_* \sqrt D/G^{3/2}\)。短 b 与另一列 j 的真实 Hecke 除数 v 及先处理固定 A 的除数按原式提出，\(X\le K/D\)，余 b 列可为原压缩的任意子序列。所有 b 都比真四右素数短，故短 b 的各乘积都在真层外。下文谱 measure 是 \(w_f=|R_f(1)|^2\) 的真原 Maaß L-new、真实 \(p'=r't\) 标签族，固定 \(p=rs\)，\(\#p'\ll U_0\asymp S^2\)（除数级重数）。固定模式上原 \(|\chi(P_o)|=1\) 放在谱外。

对任意 \(b\sim D\) 上系数 \(\alpha_b\) 且点态 \(\le M_b\)，写 \(B_f=\sum_b\alpha_b\lambda_f(b)\)。用真层外 Hecke 关系，\(B_f^{21}=\sum_n c_n\lambda_f(n)\)。每个 n 的非零表示满足 \(b_1\cdots b_{21}=r^2 n\)，\(r\ll D^{21/2}/\sqrt n\)；每个 r 的有序因子组数与有限步每个 Hecke 除数选择数均为除数级（21 是固定数）。故
\[
 |c_n|\ll_* M_b^{21}D^{21/2}/\sqrt n,\qquad
 \sum_n|c_n|^2\ll_* M_b^{42}D^{21}.
\]
对 \(R_f(1)\lambda_f(n)=R_f(n)\) 用原层谱大筛 H，合计真 \(p'\) 得
\[
 \sum_{p',f}w_f |B_f|^{42}\ll_* U_0(M_b\sqrt D)^{42}(1+D^{21}/L).
\]
压缩 \(b\mapsto v b'\) 后 sqrt length \(D^{1/2}\) 换为 \((D/v)^{1/2}\)，模上界仍同一原 D；\(1+(D/v)^{21}/L\) 只更小。实际 \((A_0,L)=1,\ A_0\le A\)，在真源上固定项用 Pascadi G 得 \(\sum w_f|\lambda_f(A_0)|^2\ll_* U_0\)。以 Kim–Sarnak \(|\lambda_f(A_0)|\ll_* A^\theta,\ \theta=7/64\)，在此平方上抬高到 \(2\cdot21/20\) 阶，再与上式作 \(21/20,21\) Hölder，得到
\[
 \left(\sum_{p',f}w_f |\lambda_f(A_0) B_f|^2\right)^{1/2}
 \ll_* \sqrt{U_0}\,M_b\sqrt D\,
                    A^{\theta/21}(1+D^{21}/L)^{1/42}.       \tag{1}
\]
这比直接使用一半逐点大 A 很关键；确实允许 \(D^{21}\) 稍大于 L，并在预算保留其真成本。固定 A 及 b 的范数始终在原真谱，不对扩大后的层用固定 A 门。共同 v 缩 b 和 j，两边付 \(1/v\) 调和；\(A_0\) 的有限 Hecke 分割仍在各共用帽之前。

## 2. 第二 Cauchy 真联合列、极点与全部 m

用 (1) 作原 Cauchy 第一边后，第二边是原 **j 与 β**，不是 \(b\beta\)。保留实际平滑 \(\chi_d(j)\) 帽、真实 \(\beta(h,m)\) 已投影双本原并与 \(p'\) 共用，原真移动门按 [高权完整带](2026-12-16-478-retained-r-full-m-low-ap-holomorphic-k4.md) 的绝对单标记先付，再在正二范数扩大 \(p'\)。Maaß #345 乘法交换的规则平方税为 \(1+L_0/U_0+d^2Y^2/(\mathcal Q U_0)\)，\(\mathcal Q=pU_0,\ L_0=XY/\mathcal Q\)；Maaß 逆测试可取原真正高阶零，因此这里无全纯 tiny-Z 的损失。用 \(Y\lesssim_* T\asymp S^4/(Hz)\) 保留该实际整个长列。真正 d>1 pole 仍用 [4ea12016 §2] 的大 Y β 双不绕回条件以及 \(1+Y/(pR)\) 净代价；相对平方根 \(\sqrt{1+(X/(U_0d))(1+z^{-1})}\)。第一边的真系数平方根 \(\sqrt{Dd/G}\)（来自 GRH 的 Möbius e 短和）因 \(X\le K/D\) 刚好抵消该 pole 的 \(\sqrt{G/(Dd)}\)，不是用任意乘积列假装有相同极点消失。正 \(p'\) 所用的 \(g,a\) 横截面没有改动。

原 β 的 \(H\sqrt z(Y/T)^{1/2-\theta}\)、原 Bessel \( (FS^2/K)^\theta z^{-\theta}\)、\(K\ll G S^2\) 与 (1) 合并，对 d dyad 用最多 \(O(A^{2\gamma})\) 个 \((d,\chi)\)，净导子指数 \(\frac32\gamma\)。真右门标记另有 \(S^{-1/2}(1+K Y/(L S))^{1/2}\)，在真原层用 G/H，不需要强行在标记组复用新共用列；为统一预算也可多付 (1) 中已保留的正成本。

设 \(g_{\rm sc}=\log_A G,\ \gamma=\log_A d,\ \zeta=-\log_A z,\ r_0=2\sigma-h\)。取 \(g_{\rm sc}\in[.026,f],\ \gamma\in[0,.0015],\ \zeta\in[0,.001]\)（固定倍数不改幂）。相对底指数
\[
 E_0=h+2\sigma-\nu-\tfrac12g_{\rm sc}
     +\theta(f-g_{\rm sc})+\theta/21
     +\frac1{42}\max(0,21g_{\rm sc}-4\sigma)
     +\tfrac32\gamma-(1/2-\theta)\zeta .
\]
规则加 \(\max(0,\gamma+r_0-\sigma+\zeta)\)，极点加 \(\zeta/2\)，移动标记加 \(-\sigma/2+\max(0,(g_{\rm sc}+r_0-\sigma+\zeta)/2)\)。其中 \(L_0/U_0\ll_*\! A^{-.118876}\) 在本范围。真 64 角及三额外闭区间端点给公分母 \(2688\cdot10^6\) 的最坏规则分子 \(-1957858\)、pole 分子 \(-6089062\)、移动标记 \(-170223130\)。所以这是同一原有号谱分解中真实高 G/raw n 且低导子 Maaß 的**完整**对偶 m 支撑付款，不借用权二/全纯的 tiny-Z 或 Deligne。不触及所列限制外的余项。


[Exact short Hecke products and the restricted full-range corner checker](check_478_retained_r_full_m_low_ap_maass_high_G_z.py).
