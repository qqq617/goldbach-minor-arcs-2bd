# 逐对固定两枚素数后对命中差商求平方

## 1. 估计及样本

沿用 [419 式 (1)](419-the-sector-selected-by-the-two-right-primes.md) 的平衡格，$A$ 逐个取充分大的偶数，$L=\log(2A)$。具体为
$$
 \begin{gathered}
 .22999\le x\le y\le z\le .23001,\quad w=1-x-y-z,\quad
 .49999\le \pi\le .5,\quad .06249\le\eta\le .0625,\quad
 0\le\gamma\le .0051,\\
 q=\pi+\eta,\quad f=x+w-\pi-\gamma,\quad h=2q+f-1,\quad
 S=A^{x+o(1)},\quad C=A^{q+f+o(1)},\quad X=A^{1-q+o(1)},\\
 D_*=C/S,\quad H=C/X,\quad V=S/H,\quad F=C X/A,\quad T=S/F .
 \end{gathered}
$$
$\lesssim$ 允许损失任意小的固定幂。$a=A r$，$1\le r\le L^{B_1}$。固定**任意**两枚不同的素数 $s,t\asymp S,\ (st,a)=1$。$w_1,w_2$ 是支于正紧区间的光滑帽，$\Phi,\Psi$ 是实轴紧支光滑帽，允许 [419](419-the-sector-selected-by-the-two-right-primes.md) 的对数幂伸缩。下文取二阶 Gevrey 帽以便只用对数幂截断。写
$$
     w_{c,d}=w_1(c/C)w_2(d/D_*),\qquad
     G_k(y,c)=\Phi(y)\Psi\big(sy/t-k c/(tX)\big).
$$
对 $|k|\le V L^{B_3}$，$B_3$ 为任意固定常数，定义
$$
 \begin{aligned}
 P_k&=\sum_{\substack{c,d\ge1\\(c,d)=1,\ (c,st)=1}} w_{c,d}
       \frac{c^2}{X^2}\!
       \sum_{\substack{Y\in\mathbb Z\\d sY\equiv-a\bmod c\\
                        sY\equiv k c\bmod t}}G_k(Y/X,c),\\
 B_k&=\sum_{\substack{c,d\ge1\\(c,d)=1,\ (c,st)=1}} w_{c,d}
                \frac c{tX}\int_{\mathbb R}G_k(y,c)\,dy .
 \end{aligned}                                                       \tag{1}
$$
实际第二次命中为 $Y'=(sY-k c)/t$，故 $k$ 是两次命中的整数差商。此处没有给 $(c,d)$ 加右素数标签，也没有要求 $(a,cd)=1$。在 [351](351-keeping-both-signs-through-the-cusp-transform.md) 的有符号变换及下文所列书面谱输入下，有
$$
 \boxed{\displaystyle
   \left(\sum_{|k|\le V L^{B_3}} |P_k-B_k|^2\right)^{1/2}
        \lesssim \frac{C D_*}{V}\, A^{E},\qquad
   E=\frac14+\frac{3x}2-(q+f)+\frac7{64} f .}                         \tag{2}
$$
中心 $\gamma=0$ 时 $E=-.003125$，因此连单个 $k$ 的误差也小于单点自然尺度一个固定幂。整盒上 $E\le.001462$，但 $E-(x-h)/2\le-.033615$，故总变差 $\sum_k|P_k-B_k|\lesssim C D_* A^{-.033615}$。这里的总变差指离散测度之差的绝对值和。权可只取 $\Phi$，方法是让 $\Psi$ 在所需的对数幂区间内恒为 1。

相比 [421 式 (1)](421-short-prime-tables-in-a-fixed-sector.md)，(2) 中没有对第二枚素数作平均，可以对每对 $s,t$ 另选一组任意的 $k$。代价是 (1) 使用整个 $d$ 槽。后文只用非负性把小集合的上界带回真实样本。

## 2. 一个模 $t$ 的相位

取任意复数 $b_k$，$\sum_k|b_k|^2\le1$，要估 $\sum_k b_k(P_k-B_k)$。令 $\bar s_t$ 为模 $t$ 逆元的一个整数代表。因 $(c,st)=1$，
$$
   Y=k c\bar s_t+t z,\qquad z\equiv-a\overline{d s t}\pmod c.
$$
在 $z$ 上作 Poisson，零频恰为 $B_k$，其余部分是
$$
    \sum_{c,d} w_{c,d}\frac c{t X}
     \sum_{\ell\ne0}
      \widehat G_k\!\left(\frac{\ell X}{t c},c\right)
        \mathrm e_t(k\bar s_t\ell)\,
        \mathrm e_c(-a\ell\overline{d s t}) .                         \tag{3}
$$
这里及后文 $(c,d)=1,\ (c,st)=1$，实 Fourier 变换用负号。$d$ 补全后，(3) 变为
$$
 \sum_{(c,st)=1}w_1(c/C)\frac c{t X}\frac{D_*}c
    \sum_{\ell\ne0,\ j\in\mathbb Z}
      \widehat G_k\!\left(\frac{\ell X}{t c},c\right)
      \mathrm e_t(k\bar s_t\ell)\widehat w_2(jD_*/c)\,
             S(-a\ell\overline{st},j;c),                             \tag{4}
$$
$S(u,j;c)=\sum_d^*\mathrm e_c(u\bar d+jd)$。沿 [410 第 6 节](410-positive-determinant-and-a-local-density.md)，可取 $|\ell|\le K_*=H S L^{B_4},\ |j|\le J_*=S L^{B_4}$，用实轴光滑截断，任意预定负幂以外的误差可略。$B_4$ 在 $B_1,B_3$ 和帽的缩放确定以后取。

按 $k/V$ 分离 $\widehat G_k$。确切地说，在包含此参数的长为固定对数幂的区间内加光滑帽，作 Fourier 展开；对任意预定的有限阶数，系数及其在 $c/C,\ell/K_*$ 上的这些阶导数有任意次模式衰减，允许固定对数幂。于是可把 $b_k$ 乘单位相位，剩下的 $\ell$ 帽对 $k$ 共用且整体跨过零。$b_k$ 本身没有光滑性要求。以下先看 $k\ne0$，末段处理 $k=0$。

用 $C D_*/V$ 作单位。$j=0$ 时 $\sum_{c\asymp C}(a\ell,c)/c\lesssim1$，$\sum|b_k|\lesssim\sqrt V$，故费用 $\lesssim\sqrt V K_*/C$，指数至多 $-.172425$。$j\ne0$ 时取 $|j|\asymp J$ 及一个符号，把 $1/(\sqrt{st}\,c)$ 交给两尖点公式，单位化后的外因子为
$$
              \asymp_{\log}\frac{S}{C}.
$$
层 $Q=st$，尖点取 [295 式 (3)](295-two-cusp-product.md) 的 $r=st,\ s=1$ 对应的两个尖点。这里引用公式的 $r,s$ 仅为层因子。几何参数的平方在 $|\ell|\asymp K$ 块为
$$
    \frac{a|\ell j|}{st\,c^2}
                 \asymp_{\log} \frac1F\frac K{K_*}\frac J{J_*}.
$$
这使用 $C^2=A F H$，不要求 $r$ 为 1。

## 3. 非尖点连续谱和全纯谱

取 $\theta=7/64$。用 [421 第 3 节](421-short-prime-tables-in-a-fixed-sector.md) 的符号约定、[287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 的层外 Hecke 反演与高谱截断。这里 $(a,Q)=1$；对每一 $b\mid a,\ \mu(b)\ne0$，只留 $b\mid\ell$，本原来源上的固定指标是 $a/b$。截断前可按 $J,K$ 和符号将几何权按 [284 式 (9)](284-the-balanced-three-prime-window.md) 分离。所有幂损失 $A^\epsilon$ 均可预先取小，截断对全部块用同一高度。以下各谱估计均在该高度内。

设 $R_\ell=\sum_{k\ne0} b_k\mathrm e_t(k\bar s_t\ell)$。因 $V L^{B_3}=o(S)$，这些相位的频率在模 $t$ 下互异。因此在完整周期有 $\sum_{\ell\bmod t}|R_\ell|^2\le t$，在 $|\ell|\asymp K$ 上有
$$
          \sum |R_\ell|^2\lesssim\min(K+S,K V).
$$
再限 $b\mid\ell$ 仍成立。$\big(K_*/K\big)^{2\theta}$ 可由此平方和与 $K_*$ 的差额支付。$K\ge S$ 时用第一项，$K\le S$ 时用第二项及 $V\lesssim H^{1-2\theta}$。两列长度 $K_*,J_*\lesssim Q$，这两种谱上固定指标只付除数界。由 [350 第 3 节](350-two-fourth-moments-for-the-six-prime-range.md) 的两次普通谱大筛，含外因子的费用至多
$$
       \lesssim\frac S C\sqrt{J_* K_*}\, F^\theta.                   \tag{5}
$$
这里和后文均用 $\sqrt J(J_*/J)^\theta\le\sqrt{J_*}$。不需要对 $\ell$ 的任一符号单独作尖点变换。

## 4. 低位 Maaß 尖点谱的变换

保留 $j$ 块，合回 $\ell$ 的两种符号、全部非零大小。按 [351 式 (11)](351-keeping-both-signs-through-the-cusp-transform.md)、[421 第 3 节](421-short-prime-tables-in-a-fixed-sector.md)，几何变换中先换回积分变量 $c/C$，再冻结它。取 $\ell=b n$ 以后可用
$$
     Y_0=K_*/b,\quad
     \Lambda=\frac{a K_* |j|}{st\,c^2}
           \asymp_{\log} F^{-1}J/J_* .
$$
两种符号的核正好是 [351 式 (1)](351-keeping-both-signs-through-the-cusp-transform.md) 的两支，$j$ 的符号与 (4) 首指标的负号决定其方向。变换前的实轴帽在 $n/Y_0=0$ 光滑，$n=0$ 不在求和中。先用 [351 式 (2)](351-keeping-both-signs-through-the-cusp-transform.md)，再按该文 (3) 对变换后的变量和 $|j|/J$ 分离。反射奇偶及共轭的处理同该文。关键的有限部分为
$$
      p=t,\quad W_*=s,\quad \mathscr C=s t^2,\quad
      x_k\equiv b k\bar s_t\bmod t,\qquad
      (x_k W_*)^{-1}\equiv (b k)^{-1}\bmod t .                      \tag{6}
$$
每个 $x_k$ 是单位。变换后的基向量经过同一个正合因子算子，$k$ 上的相位变成 $\mathrm e_t(\pm n'\overline{b k})$，不再含 $s$。因输入帽在上文已对 $k$ 共用，变换后的实权也共用。

记 $M_*=b S V$，忽略由 $K_*$ 带来的对数幂。变换长度 $\mathscr C/Y_0\asymp_{\log} M_*$。在 $|n'|\asymp U,\ \beta=U/M_*\lesssim1$ 上分符号，提出原列的 $\sqrt{K_*}$ 和外部 $(F J_*/J)^\theta$ 后，按 (3) 的核界，列为
$$
   U^{-1/2} c_m,\qquad
   c_m=G(m/U)\sum_{k\ne0} b_k\,\mathrm e_t(\pm m\overline{b k}),
        \qquad m=|n'| ,
$$
总系数至多
$$
         \lesssim \frac{\beta^{1/2-\theta}}{\sqrt b}.                \tag{7}
$$
事实上 $\sqrt U Y_0/(\sqrt{\mathscr C}\sqrt{K_*})\asymp_{\log}\sqrt{\beta/b}$。$\beta$ 很大时用 351 的任意次衰减，$\beta$ 很小时所付额外 $A^\epsilon$ 可预先取小。若 $b>K_*$ 就没有非零输入。各模式中 $G$ 的固定阶导数和共用相位按 351 处理，谱参数只留在有一致上界的标量和谱系数中。

## 5. 逐层的四阶界

用 [420 第 1 节](420-an-archimedean-phase-in-the-level-fourth-moment.md) 的本原来源 $\pi$、本原层 $C_\pi$、$D_0=Q/C_\pi$、$\langle\cdot\rangle_Q$ 和旧空间范数 $\mathscr A_\pi$。这里的 $\pi$ 作下标时是表示。要用
$$
       \frac{\beta^{2-4\theta}}{b^2}
         \left\langle\mathscr A_\pi(c;U)^4\right\rangle_Q
                                  \lesssim V^2 .                    \tag{8}
$$
先在每个旧空间取范数，(6) 中的正合因子算子不改变它。固定旧缩放 $D\mid D_0$，记
$$
        N_D=\frac D U\sum_{m\ge1}|c_{D m}|^2 .
$$
按 [383 第 3 节](383-the-repeated-prime-and-short-dual-blocks.md)、[285 式 (5)–(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的乘积大筛和旧向量展开，此缩放在未乘 (7) 的第四矩中至多
$$
                 \lesssim N_D^2
                           \left(\frac1{D_0}+\frac{U^2}{D^2 Q}\right). \tag{9}
$$
确实原两列归一化后的系数都是 $\sqrt{D/U}\,c_{Dm}$，各有平方和 $N_D$，在本原层的长度乘积为 $O(U^2/D^2)$，再乘 $1/D_0$。合计本原层和缩放只需除数损失。现在 $N_D\lesssim V$，这是对 $k$ 用 Cauchy。$D=1$ 且 $U\ge S$ 时，由 (6) 的完整周期正交有 $N_1\lesssim 1$。

* $U\le S$ 时，直接用 $N_D\lesssim V$，(9) 给出 (8)。
* $U>S,\ D=1$ 时，乘 (7) 的四次方后至多 $\lesssim b^{-2}(1+U^2/S^2)\lesssim 1+V^2$。
* $U>S,\ D>1$ 时，$D\gg S$，同样至多 $\lesssim V^2 b^{-2}(1+U^2/S^4)\lesssim V^2$。这里允许 $b$ 很大。

对 $j$ 列除以 $\sqrt J$，用 (9) 的同一证明，$N_D\lesssim1,\ J\lesssim S$，故第四矩 $\lesssim1$。按 [350 第 4 节](350-two-fourth-moments-for-the-six-prime-range.md) 及 [Pascadi 引理 G](https://arxiv.org/html/2404.04239#S3.SS4)，固定指标的逐层平方和 $\lesssim1+\sqrt a/Q$。对固定指标及两列依次用 $2,4,4$ 次 Hölder，合计 $b\mid a$、各块、模式和谱高，得到
$$
  \lesssim \frac S C\sqrt{J_* K_*}\,
        F^\theta(1+\sqrt a/S^2)^{1/2}\sqrt V
        \lesssim \frac{A^{1/4} S^{3/2}F^\theta}{C}.                  \tag{10}
$$
最后一步用 $H V=S,\ S<A^{1/4}$ 的固定幂余量及 $r\le L^{B_1}$。(10) 已覆盖 (5) 和 $j=0$。这里没有把 $O(S)$ 个可能的 $t$ 补入层平均，也没有使用 (2) 的待证扇形版本。

对 $k=0$ 单独用 (3)–(5)，在 351 中取 $p=1,\ W_*=Q,\ \mathscr C=Q$。此时的 $M_*$ 为 $b V$，(7) 不变，相位列只有一项，$N_D\lesssim 1$。由 (9)，乘 (7) 的四次方以后至多 $\lesssim b^{-2}(1+b^2 V^2/S^2)\lesssim1$。这给 (10) 去掉 $\sqrt V$ 后的界；$j=0$ 的界也够。于是 $\sum_k b_k(P_k-B_k)$ 已满足 (2) 右端，取对偶即得 (2)。

## 6. 可以怎样使用

令 $\mathcal I$ 为 [419](419-the-sector-selected-by-the-two-right-primes.md) 的不交区间，令 $\mathscr E$ 为任意一批 $(s,t,k)$，其中 $s,t$ 在同一 $I\in\mathcal I$ 中，满足第 1 节条件。可给每个区间再限同一余类或在一层二分树中同属一个节点。若
$$
        \#\mathscr E\ \lesssim\ S T V\,F^{-1} A^{-\epsilon_1}
                       \quad(\epsilon_1>0),                         \tag{11}
$$
则 (1) 的非负帽有
$$
     \sum_{\mathscr E}P_k
        \lesssim C D_* T^2
             \left(A^{-\epsilon_1}
              +A^{E+(f-x+h)/2-\epsilon_1/2}\right).                  \tag{12}
$$
上式左端的 $P_k$ 随 $s,t$ 变化。事实上 $B_k\lesssim CD_*/V$，相异有序对至多 $O(ST)$ 个，对每对的误差用 (2)，再对这些对用 Cauchy，费用为
$$
         \lesssim \frac{C D_*}{V}\,A^E
                            \sqrt{S T\,\#\mathscr E} .
$$
$S=FT$，且 $E+(f-x+h)/2\le-.015616$，故 (12) 有余量。$\mathscr E$ 可以依赖 $A,r,s,t$，要在放大到整个 $c,d$ 槽以前选定。若要删去真实样本的**非负双命中**，用这些帽作大权，再用 $u\mid d,\ v\mid c$ 的常数种分解即可。不允许据此把正常集合的真实计数直接换成 $B_k$。即使全槽的误差没有损失，$B_k$ 对所有 $(s,t,k)$ 相加也会大 $F$ 倍。

## 7. 复验

运行 `python -B -X utf8 collab/codex/check_424.py`。[程序](check_424.py) 检查 430,300 组整除条件、450 组有限 Fourier 双补全（其中 340 组 $(a,c)>1$，90 组 $k=0$）、1,680 个变换后的逆元及 240 次完整周期正交。有限 Fourier 部分用复浮点数对照，整除及 32 个端点的尺度使用精确运算。锁定 Lean 4.36.0 下 [TranslationPairs](TranslationPairs.lean) 的 12 条局部定理通过，公理限于 `propext`、`Classical.choice`、`Quot.sound`。检查的是整数代换、归一化、长度上界及实参数余量，未形式化 351 的变换、大筛或 (2)。
