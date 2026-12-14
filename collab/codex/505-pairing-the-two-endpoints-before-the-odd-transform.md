# 两个截点共用的平方自由积和奇频率

## 1. 先在各行内部配对

沿用 [504](504-cutting-the-original-prime-row-at-the-product.md) 的原窗、$T,U,V_b$ 和缺段指示 $\mathcal Z_K$。记 $z=A^{1/1000}$。每行定义
$$
 \mathcal D_b(c)=\{e\mid c: \mu(e)\ne0,\ V_b<e\le U\},\qquad
 d_b(c)=\sum_{e\in\mathcal D_b(c)}\mu(e).
$$
可任选平方自由 $m=m(b,c)\mid c$，要求
$$
           e\in\mathcal D_b(c)\Longrightarrow e\mid m,\qquad
           p\mid c,\ p\le z\Longrightarrow p\mid m
                      \quad(p\text{ 为素数}).                        \tag{1}
$$
例如取这些整数的最小公倍数（空集取 1），或者直接取 $\prod_{p\mid c,\ p\le U}p$。同一行的选择在全部频率上固定。后一个条件只用于第 4 节的估计。令 $V=V_b$。对每个 $p\mid m$，$p$ 为素数，有
$$
 \begin{aligned}
 d_b(c)&=\sum_{\substack{d\mid m\\ V<d\le U}}\mu(d)\\
 &=\sum_{\substack{d\mid m/p\\U/p<d\le U}}\mu(d)
        -\sum_{\substack{d\mid m/p\\V/p<d\le V}}\mu(d)\\
 &=\mu(m)\sum_{\substack{d\mid m\\ m/U\le d<m/V}}\mu(d).
 \end{aligned}                                                       \tag{2}
$$
第一行是 (1)，第二行将每份 $d\mid m/p$ 与 $pd$ 配对，用 $\mu(pd)=-\mu(d)$。第三行用 $d\mapsto m/d$。这在 $p^2\mid c$ 时仍成立。特别地，若 $m=UV$ 且 $\mu(m)=-1$，两端互换开闭，得到 $2d_b(c)=\mu(U)-\mu(V)$，即 $d_b(c)=\mu(U)$。不能把反射后的区间仍写成左开右闭。

若 $d_b(c)\ne0$，对每个 $p\mid m$ 都须至少有一个 $d\mid m/p$ 出现在第二行的两条带之一。取 $p=P^-(c)$ 也成立，因为只要 $\mathcal D_b(c)$ 非空就可以取 $m=\prod_{p\mid c,\ p\le U}p$。后面若只用这个必要条件，可改用该选择。特别是 $P^-(c)\le\exp(L^\xi)$ 时，正贡献和负贡献都限于对数宽度至多 $L^\xi$ 的两条带。

## 2. 原行的新频率式

固定 $0<\delta<1/10,\ 0<\sigma<1$，按 $\epsilon=\min(\delta,\sigma)/1000$ 和足够大的固定精度选 504 的 $K,m_0$ 段参数（这里用 $m_0$ 以区别于平方自由积）。使用 [499](499-an-odd-fourier-sum-of-finite-euler-products.md) 的 $M=\lceil L^{1+\sigma}\rceil,\ t_n=\pi n/L,\lambda_M(n)$，[501](501-removing-small-and-repeated-factors-by-frequency.md) 的
$$
 a=4/\pi,\quad N_n=\min(1+n,\sqrt L),\quad
 T_n=L^\delta N_n^a,\qquad X_n=\exp(L/(n T_n)).
$$
对每个正奇数 $n\le2M-2$，令 $\mathcal R_n$ 为原窗内同时满足以下各式的行，
$$
 \begin{gathered}
  b>A^{.4665},\quad \mathcal Z_K(c)=1,\qquad d_b(c)\ne0,\\
  P^-(c)>X_n,\qquad c/\operatorname{rad}(c)\le T_n,\qquad
     \omega(c)\le a\exp(1)\log N_n+\delta\log L.
 \end{gathered}                                                       \tag{3}
$$
保留 $d_b(c)\ne0$ 只是一次布尔筛选，也可放宽为 $\mathcal D_b(c)\ne\varnothing$ 或第 1 节的必要条件加上 $\mathcal D_b(c)\ne\varnothing$。不把 $d_b(c)$ 乘在频率权上。记
$$
 \Phi_n(m,U,V)=
    2\sin\left(\frac{t_n}2\log\frac UV\right)
     \cos\left(\frac{t_n}2\log\frac{UV}{m}+\frac{\pi\omega(m)}2\right)
              \prod_{p\mid m}2\sin\left(\frac{t_n}2\log p\right).
$$
在 504 和 501 的书面输入下，逐个充分大偶数 $A$ 有
$$
 \boxed{\displaystyle
 P(A)=\frac2\pi
   \sum_{\substack{1\le n\le2M-2\\ n\ {\rm 奇}}}
     \frac{\lambda_M(n)}n
      \sum_{\mathcal R_n}(\log v)(\log b)\Phi_n(m,U,V_b)
      +O_{\delta,\sigma}(A L^{-\min(\delta,\sigma)/2}).}             \tag{4}
$$
例如在 $n\le L^{.19},\ \delta=1/20$ 时仍有 501 的无小素因子和平方自由结论，还须有一枚或多枚至多 $U$ 的素因子组成超过 $A^{.029}$ 的子积。在所有频率上，$c$ 为素数、完全由大于 $U$ 的素数构成、或所有不超过 $U$ 的不同素因子之积至多 $V_b$ 的行全部删去。式 (4) 还保留 $c=p q$、$V_b<p\le U<q$ 的可能性，此时 $d_b(c)=-1$。

## 3. 先筛行，后平滑两端

从 504 式 (2) 出发，先作 (3) 第一行的选择，再按 (2) 第一行只留 $m$ 的除数。此时没有任何随 $n$ 变化的筛选。对两个 $D=U,V_b$，在 $\log(D/e)/L$ 用 499 式 (2) 的核 $K_M$ 卷积周期 2 的阶跃函数。$|w|\le1/40$ 时只改动截点 $D$ 与 $D\exp(-Lw)$ 之间的除数。由于 $V_b\ge\lfloor A^{.029}\rfloor$，两个新端点均在 $[\exp(\sqrt L),A^{1/10}]$ 中，原对数坐标不会跨周期。此处对改动取绝对值，用 $m\mid c$ 再放到 $c$ 的全部除数。按 [498 第 3 节](498-sifting-both-factors-at-a-moving-divisor-cutoff.md) 同时筛 $e$ 和 $c/e$，取 $n'=be$ 那一项，合计两条带的费用
$$
      \ll A L^{1+2\epsilon}(1+\log L)^{O(1)}|w|+O_J(AL^{-J}).
$$
只用该节的缺段估计，故即使上述布尔选择依赖整行也不损失。边界上的等号可按扩大带后取极限处理，498 式 (4) 的舍入尾对任意端点一致。大 $|w|$ 部分用 499 的 $A L^3$ 乘核尾 $O(M^{-3})$。合计改动 $\ll_\sigma A L^{-\sigma/2}$。

两个阶跃函数的常数项直接相减。在每行对 $m$ 的**全部**除数作 Fourier 展开，利用
$$
    \sum_{d\mid m}\mu(d)d^{-it}=\prod_{p\mid m}(1-p^{-it})=f_t(m),
 \qquad
 \Im\big((U^{it_n}-V^{it_n})f_{t_n}(m)\big)=\Phi_n(m,U,V).
$$
第二式由 $U^{it}-V^{it}=2i(UV)^{it/2}\sin((t/2)\log(U/V))$ 得到。这证明暂不施加 (3) 第二行的 (4)。直接对 501 已截过频率的每一项删行，并不能援用本节的零贡献。

## 4. 随行改变 $m$ 以后的绝对值

$\Phi_n$ 的模至多 $2|f_{t_n}(m)|$。一般不能用 $|f_{t_n}(c)|$ 控制这个值。在 501 第 3–4 节确定的每个避开素数的集合 $\mathscr P$ 上，改用
$$
  G_n(p)=
   \begin{cases}
      0 & p\in\mathscr P,\\
      |1-p^{-it_n}| & p\le z,\ p\notin\mathscr P,\\
      2 & p>z .
   \end{cases}
$$
在受限行上 $|f_{t_n}(m)|\le\prod_{p\mid c}G_n(p)$，因为 (1) 保留所有 $p\le z$。[500 式 (1)](500-positive-products-on-the-prime-row.md) 的指数只用 $p\le z$，故 501 式 (2) 及该文式 (3) 的推导仍给，对 $u=1,\exp(1)$ 和 $w\le A^{1/10}$，
$$
   \sum_{\substack{rv+bc=A\\w\mid c}}
        (\log v)(\log b)\prod_{p\mid c}\big(uG_n(p)\big)
      \ll A L^{\delta/20}N_n^{a u}
                 \frac{D(w)}w\prod_{p\mid w}(uG_n(p)).
$$
这里 $D(w)$ 如 500。$X_n\le\exp(L^{1-\delta})<z$ 最终成立，故 $w=p\le X_n$ 时仍能用 $G_n(p)\le t_n\log p$。删 $\omega(c)$ 大的行取 $w=1,u=\exp(1)$。重复部分用 501 的 $w=j\operatorname{rad}(j)$，其中只需 $G_n(p)\le2$，较大的平方因子由原母整数计数。三者合计每频至多 $O(A L^{-4\delta/5})$。乘调和和后够用，得到 (4)。这一步没有给 $p>z$ 的变动附加光滑性或独立性要求。

## 5. 复验

执行 `python -B -X utf8 collab/codex/check_505.py`。[脚本](check_505.py) 在 29,998 行上核 45,841 次最小素因子或其他素因子的配对、89,994 次复数与实数公式比较，以及 6,903 个反射正好交换两端的例子。复指数用浮点复算。7,741 个非零行中，2,275 个有多个除数，395 个可按 (1) 进一步减少 Euler 积的因子。[PairedEndpoints.lean](PairedEndpoints.lean) 的 7 条局部引理核对配对、带的必要条件、反射不等式及绝对值。连同 504 的 10 条定理，已用锁定的 Lean 4.36.0 与 Mathlib 通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。未形式化 (4) 的解析估计。
