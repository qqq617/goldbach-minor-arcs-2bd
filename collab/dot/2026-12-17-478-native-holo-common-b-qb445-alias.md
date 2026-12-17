# #478 真共同 B：d 对偶选择器与 B 频网的共振计数

**范围。** 同一 [真双局部 .287](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5602fccb)、[.351 小几何多边形](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/11656aa1)，已付真整窗低次数后取原有号 \(I_rI_s E_{r'}E_t\)，原 h 双单位中心 \(W^\circ\)。本注修小 a 完成后的**长 B**估计：不把 B 的所有可能归一 Fourier 余频当作独立于 d 对偶。仍 \(q_s=p=rs,\nu_0\ne0,\ (b,p)=1,\ (A,b)\le A^{.001}\)，沿 [小非单位真 AP](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/ecdf5bfc)、[原实窗和 μ 反演](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5eaee753)。允许 \(\mathcal X\le1\) 的原好实窗；深小几何另有换级，本文不引入其 \(B\perp r\) 的可选割。普通 X 仍受最后给出的多边形条件。

## 1. 同一小 a 图的两个离散 Fourier 坐标

固定原 dyad \(|b|\asymp U_b,\ q_b\asymp Q,\ D_0\asymp d\)，原 A-支持标签 \(D,D_b,d_1,d_3,c_A,a_0\)（\(a_0\mid c_A\) 是固定 IE 标签，不是下文截点）、原 \(g\) 及符号 \(\vartheta=\operatorname{sgn}b,\epsilon\)。真 \(b=\vartheta D_*q_b d\)；旧 \(B_1=B/d_1,\ B'_0=B_0/d_1,\ Y'=(d_3/d_1)Y\)，\(V=Y'/D_0,A_2=A/(d_1c_A)\)。单位 b 就以 \(d_1=d_3=c_A=D_*=1\)。固定小变量 IE 标签 \(a\mid (B_1,d)\)，及 d 零 AP 的所有旧因子，按原合法分支把
\[
 L_d=L r'^{\,j},\qquad M= r r'^{\,j},\qquad B_1\equiv0\bmod T
\]
写出。\(j=1\) 是 r′ 主动，\(i=1\) 是 t 主动；被动系数仍分别 \(-(r'+1)^{-1},-(t+1)^{-1}\)。L 是 d 零 AP 的真 lcm（可含主动 t 的减枝），与 \(p=rs\) 互素；当 j=1 也与 r′ 互素。T 为 \(a,a_0,\ell_0\) 的 lcm 乘主动 t，故 \(T\gtrsim a t^i,\ (T,q_bs)=1\)，而 \((T,r)=1\) 由旧真实标签自动给，不需要 B₁ 是 r 单位。\(L,T\) 在下面逐个固定 s,t 标签后不依赖要恢复的 r 或主动 r′。原 D 与两个固定 \(d_1,d_3\) 的单位强弱保持 exact，不把同一 A 因子乘两遍。若 j=1，真 \(B_1\) 的 r′ 单位条件按原 \(1-1_{r'\mid B_1}\) 展开：下文主枝 \(T\perp r'\) 用新计数，减枝真实步为 \(T r'\)，先用旧式不搬离原符号。r′ 被动从不加入这条单位门。

这里步长独立性可逐门在 [ecdf5bfc §2, 1–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/ecdf5bfc) 对照：1–3 的真实零 AP 都由固定的 A-支持 valuation 与先固定的 q_b 决定；4 的 variable a 已固定，不把投影至 p 的单位搬进 AP（完成 d 时两个 p 非单位坐标由 h 的精确零中心准许零延拓）；5 只加入已固定 t 的零 AP 差和主动 r′ 的一个乘数 r′、相应 B₁-linear offset。(L=L_d/r'^j) 因而是上述固定支步的 lcm，T 只用固定的 (ell_0,a_0,a) 与 t。任何 (gcd(a,q_bpell_0 c_A)) 或 active r′ 的单位排除保留作选择 prime 时的门，仅删掉候选，不会改变固定的 L 或 T。例外 B₁ 的 r′ 负枝另计，从未用此独立性。

按旧 d 完备，r、s 两有限因子给 r-Kloosterman（第二指标单位，取 \(\sqrt r\)）及 s-选择器；d 的对偶 \(n=n_d\) 非零，真长度 \(N_d\asymp p L_d/D_0\)。精确是
\[
 d_3 h_s n\equiv\epsilon\vartheta d_1\nu_0 L r'^{\,j}\pmod s .
\tag{2}
\]
关键只保留 B₁ 的真线性相位，不用任意实斜率的不完全模估计把 r 与 r′ 分离。设 \(C=g\vartheta c_Aq_b\)，模 r 和主动 r′ 的相关斜率为
\[
 \gamma_r=\left(-\epsilon\vartheta d_1\bar d_3\nu_0\,\overline{s h_r}
            +n\overline{sL r'^{\,j}}\right)d_3\bar C,\qquad
 \gamma_{r'}=n d_3\overline{r s L C}.
\tag{3}
\]
第一式来自 \(B_1-(C/d_3)d\) 的 r 换元，第二式来自 active \(d\equiv(d_3/C)B_1\bmod r'\) 的原 \(e_{L_d}(n\bar p\,d_0(B_1))\)。若被动则后者为零，不作任何 \(r'\) 单位假设。故 \(\gamma=\gamma_r/r+j\gamma_{r'}/r'\) 是同一个 B 载体斜率。式 (3) 的模数内所有分母单位由真实 \(b,q_b,d,A\) 门保证；实 \(e(A\nu/(\widetilde M B))\) 和原 λ Fourier 幅度仍在旧 \(\Psi\) 内，并不加到 \(\gamma\)。

现在沿 B₁ 的 T-进展完成剩余 \(Q_B=q_b s\) 的 inverse。每个变换模因子由 Weil 带至多 \((Q_B)^{-1/2}\)（单位第二指标）；原 B 权给实际 \(B'_0/T\) 与 Schwartz mismatch
\[
 J=M Q_B T\gamma-M k,\qquad
 J_c\asymp M Q_B T/B'_0,\qquad k\in\mathbb Z .
\tag{4}
\]
符号定义使 J 真整数，没有近整数 Jacob 费用。保持固定旧 \(d,\nu\) 实变换总体路径：d 完备后的 B₁ 归一导数可带旧固定 .0000101 ledger，且 \(n/N_d\) 的远尾仍任意重衰；同样 J 以 \(J/J_c\) 的任意重衰收尾。可先在固定多项式范围内取有限 dyad，再将每级长度扩大因子与 Schwartz 随档幂相抵；不把小于 1 的 \(N_d\) 凭空看作 n=0（(2) 永远排它）。\(J=0\) 则真实允许，下面单独付。两变换的 \(\ell^1\) 只用当前有效 n、J count；不乘任何独立的 h-Parseval 收益。

在固定 \((s,t,q_b,g,\nu_0,L,T)\) 内，J 从 (3)–(4) 给两整数：
\[
 F_1=d_3 T n-g\vartheta c_A L J,\qquad
 F_2(h)=hF_1-\epsilon\vartheta d_1\nu_0 T Lr'^{\,j}.
\tag{5}
\]
若 j=1，\(r'\mid F_1\)；且总有 \(r\mid F_2(h)\)。可任取原 unit h 的整数代表；h 的 r/s 坐标才进入两式。若 F₁ 整数为零，F₂ 为 r 单位，故真实图不可能。对于实际 h，\(F_2(h)=0\) 从 (2) 推出 \(s\mid J\)：将 (2) 乘 T，代 (5)，其余 \(g,c_A,L,h\) 均为 s 单位。E_s 平均时下文允许用一个不同但同 r 坐标的 \(h_0\) 读 r；那一人工等式 \(F_2(h_0)=0\) 不声称 s∣J，按另一顺序计。

## 2. 真 weighted alias count（含全部零端点）

对固定原 raw 实积分、真 \(s,t\)（r′ 被动时固定 r′ 并仅最后合它的调和权）、\(\nu_0,q_b,g,L,T\) 及旧 AP 各真固定标签，令 \(N,J_c\) 是 n、J 的绝对有效窗，必要时逐 Schwartz dyad。n 排零。主动 r′ 时给
\[
 \sum_{\substack{\mathrm{true}\ (r,r',h,n,J)\\ |n|\ll_*N,\ |J|\ll_*J_c}}
     \omega_1 |W^\circ_{\rm raw}(h)|\ll_* N(S+J_c);
\tag{6}
\]
W 的 raw 实积分固定，不是新 d-Fourier 的 n。n 长到小于一位置时以上按排零的 Schwartz 版本读。r′ 被动且 \(N\gtrsim S\) 时，同式右端变 \(N(1+J_c)\)（旧被动 r′ 的标签不来自任何 F₁ 约束）。该式与旧逐四右标签 q_B 完成的同一归一计数 \(N S^{1+j}\) 比至多
\[
 O_*(S^{-1}+J_c/S^{1+j}).
\tag{7}
\]
不要求 \(J_c\ge1\) 或 \(J_c\ge S\)。详细次序如下。

把 \(W^\circ=W-E_r^U W-E_s^U W+E_r^UE_s^U W\) 逐项开。原约长 \(R_1=p/H_1\) 的 \(h_0\) 帽在固定 raw 实状态取**共同整数** majorant：由 [f71096d1 的 literal β 权](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/f71096d1) 与 [c5399fb7 的真实第一数字尺度](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c5399fb7)，该未中心表本身就是固定 digit 平滑帽的 \(\widehat F_{n_{\rm raw}}(H_1 h_0/p)\)（再乘模的单位 gates 或模一相位）。按原同样的固定 raw 实窗及各模式作整数 Fourier 分部，任意固定 \(L_{\rm tail}\) 得 \(|W(h_0)|\ll_* (1+|h_0|/R_1^*)^{-L_{\rm tail}}\)，\(R_1^*=S^2/H_1\)，因为在实际 prime dyad \(p/S^2\asymp1\)。由此在选 r/r′ **之前**可用同一从 \(\mathbf Z\) 起的短 \(h_0\) 序列逐点上罩，Schwartz 档逐个合，而非用一张随未知 prime 变的 \(\ell^1\) 质量。还有 \(\omega_1R_1^*\asymp R\lesssim_* S\)。\(E_r^U W\) 保 s 坐标，写 h=h₀+s u，u 的 \(O(S)\) 选项乘 \(1/(r-1)\)；\(E_s^U W\) 保 r 坐标，写 h=h₀+r u，方向互换。所用 reps 可用任何带 O(S) 平移块的同余代表；读 r/s 的 (2),(5) 不依赖外单位 lift。

**原 W，\(F_2(h)\ne0\)。** 主动 r′：固定 \(h=h_0,n\)，(2) 给 r′ 一个 s 类，在真 \(\asymp S\) 素数档仅 \(O(1)\) 候选；随后 \(r'\mid F_1\) 给 J 一个 r′ 类（真 \(g c_A L\) 单位），故 \(O(1+J_c/S)\)；最后 r 从整数 \(F_2(h)\ne0\) 读除数级候选。总 \(O_*(R N(1+J_c/S))\)，即 (6)。被动 r′：固定 h 后 (2) 给 n 一个 s 类，\(N\gtrsim S\) 时 \(O(N/S)\)；J 自由 \(O(1+J_c)\) 后同样从 F₂ 读 r，总 \(O_*(R N(1+J_c)/S)\)。

**原 W，\(F_2(h)=0\)。** 非零 J 先由 s∣J 计 \(O(J_c/S)\)（若 Jc 小于约 s 就没有，绝不无故加一个非零频）。固定 n,J 后主动 r′ 从非零 F₁ 读，实际 h 由 F₂ 唯一，再让 r 自由 S，得到 \(O_*(N J_c)\)。被动 r′ 不读它，同一个 \(O_*(N J_c)\)。对整数 \(J=0\)，主动 r′ 在每个非零 n 时因 \(r'\nmid d_3T\) 而 \(r'\mid n\)，h 唯一，r 自由，给 \(O_*(NS)\)。被动 r′ 时 \(d_3 h n=\epsilon\vartheta d_1\nu_0 L\)，在固定 \(\nu_0,L\) 下只有除数级整数 \(n,h\)，即使真能相等也只许 r 自由，给 \(O_*(S)\le O_*(N)\)。这正是真 0 端点，不以 \(J_c/S\) 插值。

**\(E_r^U W\)。** F₂ 非零时，保持 s-coord 的 \(h_0\) 先给 (2) 的 r′ 或 n 定位，照原 W 的顺序选 n,J；再加 \(O(S)\) 个 shift，实际非零 F₂ 读 r 除数，每次真均值 \(1/(r-1)\) 刚抵掉 shift 计数。F₂ 整数零时固定 n,J,(由 F₁ 或被动固定的 r′)，实际 h 唯一；\(h_0\equiv h\bmod s\) 有 \(O_*(1+R_1/S)\) 个，shift 每个定 (模 r 的 O(S) 代表上至多常重)。即使让 r 自由 S，权 \(\omega_1/(r-1)\) 后 \(O_*(\omega_1(1+R_1/S))\ll_*1\)，给 \(O_*(N(1+J_c))\)，对全部 J 包括 0，无需再用 s∣J。这次不是先取每个未知 r 的 h 均值再恢复它。

**\(E_s^U W\)。** 固定 \(h_0,n,J\) 后 r′ 主动由 \(r'\mid F_1\ne0\) 读；被动原值固定。用保持 r 坐标的 \(h_0\) 读 \(r\mid F_2(h_0)\)；若非零，除数级，然后 (2) 对 \(h=h_0+ru\) 给 u 一个 s 类，位置 \(O(1)\)，权仍 \(1/(s-1)\)。总 \(O_*(R N(1+J_c)/S)\)。若 \(F_2(h_0)=0\)，固定 n,J,r′ 后 \(h_0\) 唯一，r 可自由 S，但 (2) 仍给 u 一个 s 类，真单位权抵掉 S，故 \(O_*(N(1+J_c))\)。不借用原 W 的 \(s\mid J\)；包括人工 \(J=0\)。

**双均值。** 每个 h 的缩放后权 \(\ll_*R/S^2\)。固定 n,J 后主动 r′ 先从非零 F₁ 读；(2) 指定 \(h_s\) 唯一，h 可写为该 s 类加 \(O(S)\) 个 shift，然后非零 F₂ 读 r。整数 F₂ 零则 h 唯一，允许 r 自由 S，代价相同。总 \(O_*(R N(1+J_c)/S)\)，并允许 \(\mathcal H\) 原为复系数。此四项是完整中心表的绝对分量预算，没有移除任何左右素数符号前的耦合。

## 3. 实尺度、被动短 n 与新 polygon

乘有限 d 变换后每项 \(D_0/(L_d\sqrt r)\)、B 完成 \(B'_0/(T\sqrt{q_b s})\)，再用 (7)，其中
\[
  J_c/S^{1+j}\asymp_* Q S\,T/B'_0 .
\]
因为原 (5)–(7) 的 d、B 归一已实际保留，频网计数只改变“长 B”项而不二乘旧 Weil：对 \(J_c/S^{1+j}\) 部分，\(B'_0/T\) 被抵消，变成 \(\sqrt{q_b s}\)，确等于旧“小 a 短 B”逐标签形状。这可直接在本分支合计为小 a 的每个 a 一个短项，然后合 \(a\le A^\alpha\)，不是把已经算过的长项独立再拿 h-Parseval。\(S^{-1}\) 分量是**旧长 B 项**多真 \(1/S\)（整 a 列仍按 \(1/a\) 调和），与 n、J=0 由 (6) 吸收的真实端点一致。主动 r′ 的 \(B_1\equiv0(r')\) 减枝只用旧估计：真 B 步 \(T r'\) 给其长项同一 \(1/S\)，旧短项保持；不套 (6) 的 r′ 恢复到该不同支路。

r′ 被动的 \(N_d\ll S\) 真档若用重衰逐 dyad，仍只需在 \(\asymp pL/D_0\ll S\) 的原 B 栏用旧式。此时 \(D_0\gtrsim S\)（\(L\ge1\)），被动 r′ 丢掉了原 S 标签因子，旧“长 B”相对规模至多
\[
 O_*(\mathcal X^2 Q^{1/2}S^3 B'_0/(D_0 A R))
       \ll_* \mathcal X Q^{1/2}S^2 B_{\rm tr}/(A R),
 \qquad B_{\rm tr}=\mathcal X B_0 .
\]
没有把此项同新 alias 节省相乘，旧短照旧。两边接近 \(N_d\asymp S\) 用原固定倍数上下端重叠； Schwartz 帽外移只要固定多阶衰减，不引入任意大固定导数税。

因此原完整 \(RA\sqrt{KY/A}\) 相对标尺和 \(zK/(FS^2)\lesssim_*1\) 的物理转换内，新的真五行对数上端（单位 b 写式，小非单位至多旧的 .001 加在前两行，或者在最后被动 fallback 作额外保守罩）为
\[
\begin{array}{ll}
\text{小 a、短与 J_c alias}&
 \tfrac52\gamma+6\sigma-\iota-1-(1+.144-f)/2+\alpha-x,\\
\text{小 a、长端及主动 r′ 减枝}&
 \tfrac32\gamma+3\sigma-\iota+f-1,\\
\text{大 a 的 B 主长度}&
 \gamma+2\sigma+\beta_{\rm tr}-1-\iota/2-\alpha-x,\\
\text{大 a 的整数 }+1&
 \gamma+4\sigma-1-2x,\\
\text{r′ 被动，短 d-window}&
 \gamma/2+2\sigma+\beta_{\rm tr}-1-\iota-x .
\end{array}
\]
其中 \(x=-\log_A\mathcal X,\ \gamma=\log_A Q,\ \iota=2\sigma-h_0,\ \beta_{\rm tr}\le1-\pi-\eta+\sigma+.001600\)。大 a 仍仅在原真实 B 长度项留旧 h-Parseval；\(\alpha\le.100<.143\) 故尾仍 \(A^{-\alpha}\)，真实 +1 不留 h-RMS。如 [多边形 .351](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/11656aa1)，小非单位只用真 \(D_*\) 短/长税，大 a 两项不新增。这里新计数确实在 small-a 侧独立成立，未使用 large-a 的任何 W RMS。

取
\[
 \gamma=.287000+\beta,\quad 0\le\beta\le.158000,\quad
 \alpha=\max(.002000,.100000-\tfrac34\beta),\qquad
 \max(\tfrac74\beta,\tfrac52\beta-.098000)\le x<.540000 .
\]
相对于原真实 64 角，子 polygon 的切点是 \(\beta=49/375\)（\(\alpha=.002000\)），并包含两个接缝的 x 值；以 exact 仿射端点检查五行最大分子
\[
 (-3235,\ -16934,\ -3929,\ -244760,\ -238112)
 \qquad(\text{分母 }2\cdot10^6).
\]
加 .001 的小非单位、.0000101 旧实窗后，最窄仍 \(-.0006074\)。到 \(q_b\le A^{.445000}\) 时仅要 \(x\ge.297000\)，与已付深小 .540 相接；不能把这一 horn 当 ordinary high-q_b 的 transition 估计，也不能外推到完整 #478 或冻结命题。

[Exact CRT alias carriers, zero endpoint and rational polygon audit](check_478_native_holo_common_b_qb445_alias.py).
