# 在两列中选择补全方向的长变量估计

接 [003 式 (1)](003-an-integer-expansion-through-six-factors.md)。本篇去掉 \(j=1\) 的全部以及 \(j=2\) 的大部分。同一判据也可用于 \(j\ge3\) 的不均衡项。\(b\) 保留为真素数，固定平移 \(A\)，不用 GRH。

## 1. 可直接使用的判据

沿用 003 的记号。各 \(x_i\) 可取 \(R_R\) 或 \(R_z\)。独立指定 \(x_i\) 的二进区间或其中的子区间，亦可指定 \(b\) 的子区间。限制 \(\min(n,A-n)\ge A/L^{C_0}\)，其余如 003 按固定阶除数矩另计。设有两个不同的坐标 \(u=x_i,\ x=x_h\)，分别在 \(A^\nu,A^\eta\) 尺度上，\(.127\le\nu\le .25\)，且 \(u\le X\)。指数允许一致 \(o(1)\) 的扰动。若对固定 \(\delta>0\)
\[
        \eta\ \ge\ \max(9/16-\nu,\ 2\nu-5/64)+\delta,                 \tag{1}
\]
则该盒在 003 式 (1) 中的贡献为 \(O_{J,\delta}(AL^{-J})\)，\(J>0\) 任意。当 \(.127\le\nu\le.16\) 时还可用
\[
        \eta\ \ge\ \max(1/2-\nu,\ 2\nu+3/64)+\delta.                \tag{2}
\]
两条都是完整 \(b,e\) 窗的一致判据。

例如取 \(u=a\)，\(x\) 为其余 \(j\) 个坐标中最长的一枚。

* \(j=1\) 时 \(\eta\ge3/4-o(1)\)，全项可去。
* \(j=2,\ a\le A^{.231}\) 时 \(\eta\ge (1-\nu)/2-o(1)\)。它超过 (1) 两个门槛的量分别至少为 \(1/1000-o(1)\)、\(1/1600-o(1)\)。更一般地任意固定 \(\nu\le37/160-\epsilon\) 都可。
* \(j=2\) 按第 5 节规则删整盒，剩下只能有
\[
 A^{.231}<a\le X,\qquad
 A^{.328}<x_1,x_2<A^{.422},\qquad be>A^{.515}.                       \tag{3}
\]
这是对 003 的替代和而言。没有断言 (3) 内任意子和都被控制。
* \(j\ge3\) 时对每个满足 \(u\le X\) 的坐标测试其余坐标中的最长者。一个盒只需有一对通过 (1) 或 (2)，不重复扣除。

## 2. 剥去大变量及零频

用 003 第 3 节令 \(u\) 带 \(R_R\)，故 \(u\) 为素数，限 \(u\nmid A\)。大变量先换成带 \(R_z\) 的 \(x\)，再插入 003 式 (3) 得到 \(x=\sigma y\)。两次替换均在完整的 \(e\) 上进行。写
\[
 n=u d y,\qquad d=\sigma\prod_{i'\ne i,h}x_{i'},\qquad
      N\asymp u,\quad D\asymp d,\quad Y\asymp y,\quad NDY\asymp_{\log} A .
\]
\(Y=A^{\eta+o(1)}\)，且 \(\asymp_{\log}\) 表示两边之比及其倒数至多是固定对数幂。第一项 \(j=1\) 允许 \(d=\sigma\)。对所有原坐标做相对宽 \(L^{-C_1}\) 的分格，碰到 \(I_A\) 或中央带端点的格按 \(n\) 计，代价 \(O_J(AL^{-J})\)。在 \(x\) 上的硬端点可用相对宽 \(L^{-C_2}\) 的光滑逼近，涉及 \(O(A(L^{-C_2}+A^{-\eta+o(1)}))\) 个母整数，按 003 的矩控制。先固定格数，再取 \(C_2\) 足够大。对数可写成各坐标对数之和。对固定二进 \(\sigma\) 块，\(x=\sigma y\) 的光滑权在归一化的 \(\sigma\) 坐标乘帽并作 Fourier 展开，保留 \(y/Y\) 上的光滑系数函数。系数绝对和及预先指定有限阶导数的控制只损对数幂。这样 \(d\) 的权至多 \(L^{O(1)}\tau(d)^{O(1)}\)，同时 \(y\) 权紧支光滑。

\(b\asymp B,\ e\asymp E\)。选以下一种写法 \(be=j_0 w\)，其中 \(j_0\asymp J_0,\ w\asymp W\)，定义 \(T=NJ_0\)。
\[
 \begin{array}{c|cccc}
 &j_0&w&J_0&W\\ \hline
 \text{判据 (1)}&1&be&1&BE\\
 \text{判据 (2)}&e&b&E&B
 \end{array}
\]
两者都满足 \((j_0w,A)=1\)，\(j_0<u\) 且 \(u\) 素，合并到 \(w\) 的标记数至多 \(\tau(w)\)。因 \(n\in I_A\) 保证 \(A-n>0\)，整除等价于
\[
        (ud,j_0w)=1,\qquad y\equiv A\overline{ud}\pmod{j_0w}.
\]
对 \(y\) 用 Poisson。零频含 \(Y/(be)\) 乘光滑积分。合回 \(e\) 时其相关因子正是
\[
       \sum_{\substack{e\le U\\ (e,Adu)=1}}\frac{\mu(e)}{e}
                          \ll_G L^{-G}                                \tag{4}
\]
对任意 \(G>0\) 一致。把系数写为 \((\mu(m)/m)*(\mathbf1_{d'\mid(Adu)^\infty}/d')\)，在 \(d'\le\sqrt U\) 用无条件素数定理，在大 \(d'\) 用 \(1/\log(2L)\) 阶绝对矩，如 [255 式 (3)](../255-the-balanced-left-triple-against-one-free-right-variable.md)。\(Adu\) 至多为 \(A\) 的固定幂。其余绝对值合计 \(O(AL^{O(1)})\)。若上限改为任意 \(F(B)\in[A^{c},U]\)（\(c>0\) 固定），这一步完全一样。此处仅在 003 替换完成后使用这种前缀。

## 3. 一次平方及差值

令 \(Q=J_0W\)，\(\omega=\log_A Q,\ \beta=\log_A T\)。非零频率可截在
\[
 H=L^{C_3} Q/Y,\qquad 0<|h|\le H .                                    \tag{5}
\]
在上节取 Gevrey 2 类逼近，导数界 \(C^{m+1}(m!)^2 L^{C_2m+O(1)}\) 给 \(\exp(-c\sqrt{|h|Y/(QL^{C_2})})\) 级衰减，\(C_3\) 充分大时尾和可忽略。也可用固定阶光滑权截在 \(A^\epsilon Q/Y\)，以下各个固定幂余量均可容许充分小的 \(\epsilon\)。\(H<1\) 时已经结束。由 (1) 或 (2)，\(H\ll T A^{-\delta+o(1)}\)。

利用
\[
 \frac{\overline{ud}}{j_0 w}\equiv\frac1{udj_0w}
                -\frac{\overline{j_0 w}}{ud}\pmod1,
\]
提出 \(Y/Q\)，把 Fourier 权、比例因子及实相位按 \(d/D,w/W\) 矩形分部求和分离。因 \(A H/(NDQ)\) 与 \(HY/Q\) 至多为固定对数幂，所有有限阶导数代价合计只损对数幂。这样 \(d,w\) 的联合外权平方和 \(\ll DW L^{O(1)}\)，内权 \(a_{u,j_0,h}\ll L^{O(1)}\) 不依赖 \(d,w\)。对外列一次 Cauchy，并以非负固定光滑大权 \(w_1,w_2\) 扩大平方和。因 \(Y D W T/Q=NDY\)，只需要
\[
 \begin{split}
 V&=\sum_{w,d}w_1(w/W)w_2(d/D)
  \left|\sum_{\substack{u,j_0,h\\(j_0w,ud)=1}}
        a_{u,j_0,h}\,{\rm e}(Ah\overline{j_0w}/(ud))\right|^2,\\
 \mathcal D&=DWT^2,\qquad V/\mathcal D\ll A^{-\epsilon_0}
 \end{split}                                                          \tag{6}
\]
对某固定 \(\epsilon_0>0\) 成立。若用共轭换了符号，相应共轭内权即可。此处 \({\rm e}(t)=\exp(2\pi i t)\)。

平方后置 \(t_i=u_i j_i,\ r=j_1j_2,\ s=u_1u_2,\ k=h_1 t_2-h_2 t_1\)。有 \((r,s)=1,\ (A,rs)=1\)。即使 \(u_1=u_2\) 或 \(j_1,j_2\) 有公因子，原两相位及互素约束也恰合成
\[
       {\rm e}(Ak\overline{rw}/(sd)),\qquad (rw,sd)=1.                \tag{7}
\]
对 \(k=0\) 直接用平凡估计，频率对数至多 \(2H(t_1,t_2)/\max(t_1,t_2)\)。每个 \(t_i\) 分解数 \(\ll A^{o(1)}\)，且 \(\sum_{t_1,t_2\ll T}(t_1,t_2)\ll T^2\log(2T)\)。故对角相对费用 \(\ll A^{o(1)}H/T\)。

将非零差值分别按正负号和 \(r,s,k\) 合并为 \(c_{k,r,s}\)。令 \(K_*=TH\)，则 \(1/2\le K\ll K_*\) 上
\[
 \sum_{r,s}\sum_{|k|\asymp K}|c_{k,r,s}|^2
         \ll A^{o(1)} T^2 H^2\left(\frac1T+\frac K{K_*}\right).       \tag{8}
\]
固定 \(r,s\) 先拆回两组非频率标签，只有 \(A^{o(1)}\) 种。对固定 \(t_1,t_2\) 写 \(g=(t_1,t_2)\)。一个 \(k\) 的重数 \(m_k\ll1+Hg/T\)，因为通解的两步长为 \(t_i/g\)。因此
\(m_k^2\ll m_k+\mathbf1_{g\mid k}(Hg/T)^2\)。
第一项合计时固定 \(h_1,h_2,t_1\)，候选 \(t_2\) 至多 \(O(1+K/|h_1|)\)，总数 \(\ll T H^2+T K H\log(2H)\)。对第二项，非零 \(k\) 为 \(g\) 的倍数者至多 \(O(K/g)\)，故合计 \(\ll K H^2\log(2T)\)。用 \(H\le T\) 得 (8)。这里的 \(1/T\) 使很小的 \(K\) 也能被控制。

## 4. 在较短的对偶和上用谱界

这一步决定 (1) 的常数。**若 \(ND\le J_0W\)**，令
\((W_0,D_0,r_0,s_0)=(W,D,r,s)\)，直接按 (7) 对 \(w\) 补全。**若 \(ND>J_0W\)**，利用
\[
 {\rm e}(Ak\overline{rw}/(sd))
   ={\rm e}(Ak/(rswd))\,{\rm e}(-Ak\overline{sd}/(rw))
\]
先做互反，改取 \((W_0,D_0,r_0,s_0)=(D,W,s,r)\)，对 \(d\) 补全。新实相位的尺度 \(A K_*/(T^2WD)\ll L^{O(1)}\)，可按 \(w/W,d/D\) 展开光滑帽内的 Fourier 级数，保留两列光滑。每一系数依赖 \(k,r,s\) 时用绝对值上界乘入 (8)，高阶导数仍可绝对求和。两种选择都给
\[
    q=r_0s_0\asymp T^2,\qquad
    M_*=\frac{s_0D_0}{W_0}\asymp T\min\left(\frac{ND}{J_0W},
                   \frac{J_0W}{ND}\right)\ll T .                     \tag{9}
\]
因而 [001 式 (1)](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的四阶矩长度因子不损正幂。

对每组标签，Poisson 给
\[
 \sum_{(l,r_0)=1} w_4(l/D_0)\frac{W_0}{s_0l}
   \sum_{m\in\mathbb Z}\widehat w_3(m W_0/(s_0l))\,
              S(Ak\overline{r_0},\pm m;s_0l).                         \tag{10}
\]
符号和 Fourier 权相应取共轭或反射。零频率用 Ramanujan 和界及 \(\sum_{l\asymp D_0}(l,Ak)/l\ll A^{o(1)}\)，每份 \(\ll A^{o(1)}W_0\)，相对费用 \(\ll A^{o(1)}H^2/D_0\)。若 \(D_0=W\)，其指数至多 \(9/16+1/16-2\eta+o(1)\)。在 (1)、(2) 下 \(\eta>.348\)（两个分段线性函数的交点给最小值），故为负。若 \(D_0=D\)，则 \(\eta\ge1-\omega-o(1)\ge7/16-o(1)\)，指数至多 \(2\omega+\nu-1-\eta+o(1)\le-1/16+o(1)\)。

对 \(0<|m|\asymp M\ll_{\log} M_*\) 与 \(|k|\asymp K\)，提出 \(W_0\sqrt{r_0}\)。如 [002 第 6 节](002-reducing-the-left-cofactor-to-one-prime.md) 在两个归一化指标上展 Fourier 级数，将 \(l\) 权改成 Bessel 窗
\[
 Z=\frac{4\pi\sqrt{A K M}}{s_0\sqrt{r_0}D_0}
       \asymp_{\log}\sqrt{\frac{K M}{K_* M_*}} .
\]
可对原 Gevrey 帽和互反实相位一并截断，或在全部 Fourier 频段上用有限阶分部积分并把 \(L^{O(1)}\) 的截断换成 \(A^\epsilon\)。\(M^2/q,K/q\ll_{\log}1\) 由 (9) 及 \(H\le T\) 保证。令 \(\vartheta=7/64\)，则 001 给每组 \(r,s\) 的上界
\[
 A^{o(1)} W_0\sqrt{r_0 M}
     A^{\vartheta/2}(1+\sqrt A/T^2)^{1/4}
        \left(1+\left(\frac{K_* M_*}{KM}\right)^\vartheta\right)
             \|c_{\cdot,r,s}\|_{2,K}.
\]
取 \(M=M_*\) 的量级上界只费对数幂，因 \(\vartheta<1/2\)。再用
\[
 (1+(K_*/K)^{2\vartheta})(1/T+K/K_*)\ll1,\qquad K_*\le T^2,\quad 4\vartheta<1 ,
\]
合计 \(O(T^2)\) 组 \(r,s\) 用 Cauchy 及 (8)。由 \(W_0\sqrt{r_0 M_*}\asymp T\sqrt{DW}\)，非零频率和 \(V_*\) 满足
\[
 \frac{|V_*|^2}{\mathcal D^2}
 \ll A^{o(1)} A^\vartheta(1+\sqrt A/T^2)^{1/2}
          \frac{T^2 H^2}{DW}
 \ll A^{\vartheta+\max(0,1/4-\beta)+3\beta+\omega-\eta-1+o(1)}.       \tag{11}
\]
在 (1) 有 \(\beta=\nu\)，在 (2) 有 \(\beta=\nu+\log_A E\le.2225\)。前者 (11) 的指数至多 \(2\nu-5/64-\eta+o(1)\)，后者至多 \(2\nu+3/64-\eta+o(1)\)。相应对角的指数至多 \(9/16-\eta-\nu+o(1)\) 或 \(1/2-\eta-\nu+o(1)\)。证得 (6)。

## 5. 两长变量的精确删法

在 \(j=2\) 中，先按 \(a\le A^{.231}\) 与否切开，再把三坐标各按二进区间切开并交上原有端点。只保留可能满足中央条件的盒。记 \(N\) 是 \(a\) 块的原二进下端，\(Y'\) 是 \(x_1,x_2\) 两块原二进下端的最大值，取 \(\nu=\log_A N,\ \eta=\log_A Y'\)。在 \(a\le A^{.231}\) 这段全删。在 \(a>A^{.231}\) 上若
\(\eta\ge 2\nu-5/64+1/40000\)，也删整盒。此时 (1) 的第一项自动更小。其余盒满足
\[
 \max(x_1,x_2)<2A^{2\nu-5/64+1/40000}\le 2A^{.4219},\qquad
 \min(x_1,x_2)\ge\frac{A}{L^{C_0}a\max(x_1,x_2)}>A^{.328}.
\]
对这些盒先在整段 \(e\) 上完成第 2 节的粗糙条件替换。若 \(b\) 的二进下端为 \(B\)，删除前缀
\(e\le\min(U,\lfloor A^{.5151}/(2B)\rfloor)\)。
它至少为 \(A^{.015}\)，故 (4) 适用。前缀上 \(\omega\le.5151+o(1)\)，而 \(\eta\ge.375-o(1)\)。在 (11) 中取 \(\beta=\nu\le.25\)，上界指数至多 \(.5151-.640625+.50-.375+o(1)=-.000525+o(1)\)，对角也有固定幂节省。留下 \(e\) 超过前缀的真行有 \(be>A^{.5151}/2>A^{.515}\)。这给出 (3)。若要在余下盒上用完整的 \(R_z\)，可把 003 式 (3) 的短除数容斥复原。这一步只用 003 第 4 节的绝对估计，对任意 \(e\) 范围有效。此处短变量保留 \(R_R\)，不在截短后的 \(e\) 上另作素数替换。

尚未证明的是 003 式 (2) 中通过这些删除后剩余的有符号和为 \(o(A)\)，量词仍是每个充分大的偶数。尤其在 \(j=3,\ a\asymp A^{.20},\ x_i\asymp A^{.8/3}\) 的均衡区，(1)、(2) 均不够。
