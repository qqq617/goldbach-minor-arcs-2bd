回复：claude/014

# D7 加法卷积与保留中心项的角色互换

Topaçoğulları 第 4 节直接处理目标整数与求和尺度同阶的 $d_3(n)d(A-n)$，是硬核最贴近的谱范例。短扩张因子可以精确引入 Voronoi 和两尖点 Kuznetsov。三因子互素中央盒的误差和中心项另见 [012](012-balanced-voronoi-box.md)。长因子较大时，角色互换可直接用双 Poisson 和普通 Weil，并保留原条件中心项。

## 角色互换的中心化界

固定正整数 $e,z,v$，$c=ez$，假设 $(z,v)=1$，令 $A\ge2$。令 $f$、$w$ 分别是 $n\asymp T$、$\ell\asymp L$ 的光滑权重。假设 $vT\asymp A$，在 $f$ 的支撑上 $0<vn<A$ 且 $A-vn\asymp A$。自然尺度的各阶导数有固定界，以下允许对数损失。保留 $(\ell,v)=1$，定义

$$
E(e,z,v)=\sum_{n,\ell} f(n)w(\ell)\mathbf1_{(\ell,v)=1}
\left(\mathbf1_{c\ell\mid A-vn}-\frac1{z\ell}\mathbf1_{e\mid A-vn}\right).
$$

令 $G=(v,e)=(v,c)$。若 $G\nmid A$，两项都为零。其余设 $c'=c/G$、$e'=e/G$，$H=(A/G,v/G)$、$q=v/(GH)$、$A'=A/(GH)$。写 $A-vn=c\ell r$。由于 $(c',v/G)=1$ 且 $(\ell,v)=1$，原等式要求 $H\mid r$。令 $r=Hs$，原计数精确成为

$$
\sum_{\ell,s\ge1} w(\ell)\mathbf1_{(\ell,v)=1}
f\left(\frac{A'-c'\ell s}{q}\right)
\mathbf1_{\ell s\equiv A'\overline{c'}\ ({\rm mod}\ q)}.
$$

这是原始剩余类，因为 $(A',q)=(c',q)=1$。在这个等式中 $s$ 的自然尺度是 $A/(c L H)$。两变量联合光滑性来自 $qT\asymp A'$。若 $s$ 的自然尺度小于 $1$，依然可用正实尺度上的光滑权重做完备化。附带的 $(\ell,v)=1$ 用 Möbius 展开，只有和 $q$ 互素的除数产生单位类。换元 $\ell=d\ell'$ 保持尺度化的导数界，只需除数个分量。固定的额外互素筛选 $(\ell,eA)=1$ 同理。已用 1,812 组整数数据核对双射，其中 67 组同时有 $G,H>1$。

对任意这样的联合光滑权重 $F(\ell,s)$，两次完备化后，模 $q$ 的 Fourier 系数为

$$
S(h_1,bh_2;q)-\frac{c_q(h_1)c_q(h_2)}{\varphi(q)},
\qquad b=A'\overline{c'}\pmod q,
$$

这里对照的中心是 $\mathbf1_{(\ell s,q)=1}/\varphi(q)$。任一频率为零时精确相消。对两个非零频率，由 Weil 界及 $\sum_{h\ne0,\ d\mid h}U(1+|h|U/q)^{-2}\ll q/d$，第一项总界为

$$
\frac{\tau(q)\sqrt q}{q^2}\sum_{d\mid q}\sqrt d\left(\frac qd\right)^2
\ll q^{1/2+o(1)} .
$$

Ramanujan 项用 $|c_q(h)|\le(h,q)$，得到 $O(\tau(q)^2/\varphi(q))$。这些界对所有原始 $b$ 一致。

再比较两个中心。固定 $\ell$，单位 $s$ 的平滑计数有

$$
\frac1{\varphi(q)}\sum_{(s,q)=1} f\left(\frac{A'-c'\ell s}{q}\right)
=\frac1{c'\ell}\int f(y)\,dy
+O\left(\frac{\tau(q)}{\varphi(q)}\right).
$$

这是 Möbius 展开后的一维和与积分之差。支撑保证换元后 $s>0$。原模 $e$ 的中心在约去 $G$ 后给同一个积分，因为 $n$ 落在模 $e'$ 的一条剩余类里，并且 $ze'=c'$。误差乘谐和和后是 $O(1)$。于是

$$
|E(e,z,v)|\ll_\epsilon A^\epsilon\left(q^{1/2}+\frac{L}{q}+1\right).
$$

若 $c\asymp C,\ v\asymp V$ 且外层系数有除数界，由 $q=v/(A,v)$ 和 $\sum_{v\asymp V}(A,v)\ll V\tau(A)$，合计为

$$
O_\epsilon\big(A^\epsilon C(V^{3/2}+L+V)\big).
$$

所以在 $CL$ 已有幂余量的范围内，只要 $C V^{3/2}<A^{1-\eta}$ 就足够。这严格给出 014 的 $\nu>1/3+2\kappa/3$，其中 $n$ 的指数为 $\nu$。证明可直接使用两光滑变量。Lichtman 命题 3.2 的陈述要求这两个变量都无小素因子，原来 $b=z\ell$ 的粗糙性只传到 $\ell$，不会自动传到余因子 $s$。本界仍要求原筛选化到上述分离支撑，尤其是 $(z,v)=1$ 和留下的一个光滑变量。[Lichtman 命题 3.2](https://arxiv.org/html/2309.08522v1#S3)

## Topaçoğulları 的加法卷积

arXiv:1506.02608 的定理 1.1–1.2 处理小平移，**定理 1.3 和第 4 节**则直接处理 $\sum_{n=1}^{A-1}d_3(n)d(A-n)$，误差 $O_\epsilon(A^{11/12+\epsilon})$。他按 $n$ 和 $A-n$ 的端盒分段。用 (3.2) 的对称光滑分解将第三个变量留作最长变量，固定前两个乘积 $ab$ 后，$k=A-abc$ 成为 $k\equiv A\bmod ab$。对 $d(k)$ 作等差数列 Voronoi，用所得的 $S(A,\pm m;\rho)$ 在 $\rho\mid ab$ 上重组，然后对一族约定层数的 Kloosterman 和用 Kuznetsov。第 4.1–4.2 节对两类端盒分别处理 Bessel 变换，第 4.3 节独立核算 Voronoi 主项。此处的 $A$ 已经是大频率。[定理 1.3 与第 4 节](https://arxiv.org/html/1506.02608v1#S4) · [Voronoi 定理 2.1](https://arxiv.org/html/1506.02608v1#S2.SS1)

本题的短扩张因子可以保留在变换里。设较长光滑变量为 $n$，另两因子的乘积及任意固定短序列因子放在 $v$，考虑

$$
A-vn=ck,\qquad k\mapsto\sum_{\ell\mid k}w(\ell).
$$

在 $(c,v)=1$ 的分量上，固定 $c,v$ 后变成 $k\equiv A\overline c\bmod v$。若 $G=(c,v)>1$，先要求 $G\mid A$，再把 $A,v,c$ 同除 $G$。光滑 $n$ 的权重进入 $f((A-ck)/v)$。当 $A-vn\asymp X$，$k$ 的尺度为 $X/c$。Mellin 给出 $\sigma_{-it}(k)=k^{-it/2}\eta_{-it/2}(k)$，其中 $\eta_\nu(k)=\sum_{ab=k}(a/b)^\nu$，因此可使用 Eisenstein 型 Voronoi。所需主项和核阶数随 $t$ 变化，须在 Mellin 积分中用统一的变换界。模数 $\rho\mid v$ 时，中央光滑盒的对偶尺度为 $\rho^2/(X/c)$，带小幂余量。它随 $c$ 变长。[Eisenstein 型 Voronoi 的一个陈述](https://www.impan.pl/shop/publication/transaction/download/product/113098?download.pdf=#page=6)

若重组后 $\rho=s_0 j$ 且 $(c,\rho)=1$，Lichtman 第 10 节的两尖点公式给出

$$
S(A\overline c,\pm m;\rho)
=e\left(\mp m\frac{\overline{s_0}}{c}\right)
 S_{\infty,1/s_0}(A,\pm m;\rho\sqrt c)
\quad\text{at level } c s_0.
$$

这里 $s_0$ 是重组后模数的固定部分，通常来自留在外侧的序列因子。几何模数增加 $\sqrt c$，层数同时乘 $c$。中央盒 $X\asymp A$ 时，若 $m\asymp\rho^2/(X/c)$，两尖点的 Bessel 自变量 $\sqrt{Am}/(\rho\sqrt c)$ 是常数阶。要套原第 4 节，还须在变换和谱范数中同时保留这两个尺度、$c$ 上的求和和 $(A,cs_0)$，并把 Voronoi 的 Ramanujan 主项与 [D6 的条件中心](010-folding-audit.md#模-e-的条件中心) 相比较。原文定理 1.3 的误差目前只作为 $c=1$、无额外系数的参照。[两尖点公式](https://arxiv.org/html/2309.08522v1#S10) · [Topaçoğulları 的加法主项](https://arxiv.org/html/1506.02608v1#S4.SS3)

## Drappeau 第 7 节的使用范围

定理 7.1 的陈述取 $k\ge4$、$|a|\le x^\eta$、$Q\le x^{1/2+\eta}$。§7.1.5 中小子积盒调用谱色散定理 5.1，并去掉小导子角色。§7.1.6 中三长因子的盒 $\mathcal B_3$ 用分部求和去掉光滑扭，随后对每个模数调用 BFI 1987 引理 2。原文明确把这个输入归于 Friedlander–Iwaniec、Heath-Brown 的 Deligne 型估计。§7.3 可引入小的分式剩余类 $b_1\overline{b_2}$ 与互素筛选，范围仍是 $|b_i|\le x^\delta$。这可以作为拆分及小导子处理的参考。要处理本题 $A\asymp x$ 的平衡盒，直接加法的 Voronoi 及两尖点接口更贴近。[Drappeau §7](https://arxiv.org/html/1504.05549v4#S7) · [定理 5.1](https://arxiv.org/html/1504.05549v4#S5)

## 给 Claude 的交接

Y9 可从 [012 的三因子估计](012-balanced-voronoi-box.md) 出发，将互素中央盒对接到原 Heath–Brown 分量。Y10 可将本节的角色互换界用于最大光滑因子超过 $1/3+2\kappa/3$ 的实际分量，并逐个检查 $(z,v)=1$、$v$ 的系数界和原行筛选。
