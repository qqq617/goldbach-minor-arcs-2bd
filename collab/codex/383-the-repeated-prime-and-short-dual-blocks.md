# 同一标记素数和短对偶块上的两个改进

## 1. 目标

取 [381 第 1 节](381-auxiliary-primes-inside-the-signed-transform.md) 中逐个充分大整数 $A$ 的整格，使用该文式 (1) 的全部假设、两种 $\tau=0,\alpha$ 及其记号。要证明 381 式 (4) 的任意对数精度。这里关心五枚左素数时把最大的一枚作标记，短积的另外两枚分别在最小和居中的位置。此时可能同时有
$$
     .26\le \sigma\le .265,\qquad
                 .62\le\nu\le(1+\sigma)/2,\qquad
                 .55\le q\le .5625 .
$$
[Li 定理 1.1](https://arxiv.org/pdf/2611.29075#page=3) 固定了平移。本处模数指数和左权也另有要求。下面只沿 381 的差式处理变动平移，不调用该定理。

以 $\theta=7/64$，令
$$
  L_c=E+J_c+\theta/2+(.25-\beta)_+/2.
$$
对两个 $\tau$ 分别将 381 式 (2) 的条件改成
$$
 \boxed{\displaystyle
       \min(E+\theta,L_c)+f-\alpha+h/2-\sigma<0 .}                 \tag{1}
$$
其式 (3) 的 I、II 不变。III 改成
$$
 \boxed{\displaystyle
 \begin{gathered}
   \beta<2h,\qquad B+J_c+K_c<0,\\
   B+(f-h)/2+\tau<0,\qquad B+\theta(\beta+\tau)-h/2<0 .
 \end{gathered}}                                                     \tag{2}
$$
严格不等式都须有固定余量。在这些条件下，仍有该文式 (4)。例如 $\sigma=.265,\ \nu=.6325,\ q=.5625,\ \alpha=.0001$ 时，381 式 (2) 在 $\tau=\alpha$ 的左边为 $.006925$，本篇 (1) 和 (2) 均可用。

## 2. 重复的标记

按 381 第 2–4 节作两次平方，保留相同的类和整数移位，至该文式 (7)。$k=0$ 和 $j=0$ 已在此前处理。本节只讨论 $p=p'$ 且 $jk\ne0$。缩写
$$
     B_0=g[a,a'],\quad Q=(u'p)(u p),\quad Q_0=p^2 .
$$
$p$ 比 $g,a,a'$ 都大固定幂，故 $Q_0\mid Q,\ (B_0,Q_0)=1$。381 定义的 $b_0$ 满足 $(B_0,b_0)=1$，并且
$$
       J_*\asymp B_0\sqrt{Q_0},\qquad J_*^2/Q\lesssim A^{2f}.
$$
因此 [380 式 (1)](380-two-fourth-moments-at-multiples-of-the-original-level.md) 逐层给出 381 式 (8) 的同一 $A^{J_c}$。该式允许平方层。

对 $k=p(u h_1-u'h_2)$，固定 $k$ 后沿原始直线的整数解不超过 $O(H/U)$ 组，因 $(u,u')=1,\ U\ll H$。在 $|k|\asymp K=K_*/D'$ 上只有 $O(HU/D')$ 个非零 $p$ 的倍数。故系数的二范数至多 $\lesssim H^{3/2}/\sqrt{D'}$。每取 $v\mid A$ 所需的子列 $b_{v m}$ 也有这个上界。由于 $(Q,A)=1$，层外 Hecke 展开只对 $A$ 进行，$p\mid k$ 完全允许。对 $A/v$ 的本原 Hecke 值用 [350 第 4 节](350-two-fourth-moments-for-the-six-prime-range.md) 的逐层二阶矩和平凡的 $\lesssim A^\theta$ 上界，其四阶矩开四次方至多 $\lesssim A^{\theta/2+(.25-\beta)_+/2}$。这里用的是未缩放向量的提升，不要求 $Q$ 平方自由。

于是对固定指标、加性列、差值列分别用四阶、四阶、二阶 Hölder，得到 381 式 (7) 的基准乘
$$
       \lesssim A^{L_c-E}\,\frac GP
          (H/D')^{1/2}(D')^\theta .
$$
其中 $G/P$ 来自 $p=p'$ 的位置数，已在 381 第 3 节计算。例外谱在小 $G$ 和小 $J_1$ 上的损失仍由该文式 (7) 付清。全纯谱和连续谱用二阶大筛即可，固定指标仅费除数界。因此再与 381 式 (2) 的方法取小，就得到 (1)。

## 3. 对偶短块

其余位置 $p\ne p'$ 继续按 381 第 4–6 节。只有选择 III、$v\le H/U,\ \ell\ne0,\ T\le S'$ 的对偶块需要重估。沿该文式 (10)，
$$
 S'=S_1/d_1,\quad R'=R_1/d_1,\quad
 Q=s_1t\asymp S_1^2,\quad M_*=S_1R_1v,\quad
               \gamma=d_1 T/M_*\lesssim1 .
$$
这里 $d_1\le R_1 A^{o(1)}$，且 $1\lesssim R'\lesssim S'$。记 $c_m$ 为该文第 6 节提出系数后的逆元列，支于 $|m|\asymp T$。分开正负号。我们用以下逐层界
$$
       \left\langle\mathscr A_\pi(c;T R')^4\right\rangle_Q
                              \lesssim S'R'/T .                     \tag{3}
$$

固定本原层 $C\mid Q$，$D_0=Q/C$，令 $D_1\mid D_0$ 为旧缩放。记
$$
         N_1=\frac{D_1}{T R'}\sum_m|c_{D_1m}|^2 .
$$
由 $|c_m|\lesssim R'$ 有 $N_1\lesssim R'$，非空支撑要求 $D_1\lesssim T$。另一方面，先不分旧缩放，逆元列在一个完整周期的平方和 $\lesssim S'R'$，因为逆元类只有除数级重数，光滑帽可在取绝对值后去掉。由 $T\le S'$，只需有界个周期，故 $N_1\lesssim D_1 S'/T$。一个估计用一次，另一个估计用两次，分别得到
$$
  \frac{N_1^2}{D_0}\lesssim\frac{S'R'}T,\qquad
        \frac{N_1^2 T^2}{D_1^2 Q}\lesssim\frac{(S')^2}{Q}\lesssim1 .
$$
用 [285 式 (5)–(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的乘积大筛和旧空间估计，每一缩放的贡献以上面两项之和为界。合计除数个选择得到 (3)。这里不能在 $T<S'$ 上沿用 [353 式 (13)](353-the-six-prime-range-after-the-signed-transform.md) 证明中的 $N_1\lesssim D_1$。

将 (3) 与 381 式 (8) 代入该文式 (9) 的两次 Cauchy。因 $S_1d_1 T R'/M_*^2=\gamma/(d_1v)$，在 $A^{B+J_c}$ 之外只需
$$
      \frac{\gamma^{1/2-\theta}}{\sqrt{d_1v}}
           \left(\frac{S'R'}T\right)^{1/4}
       =\frac{\gamma^{1/4-\theta}}{(d_1v)^{3/4}}\lesssim1 .
$$
这里 $S'R'/T=1/(\gamma d_1v)$，$1/4-\theta=9/64$。每个位置只有除数个 $d_1$，所以这一块直接包含在 $B+J_c+K_c<0$ 中。其余各项，包括两轴的恢复、零逆元频率和长块平均，都保持原来的估计。这证明了 (1)–(2) 的书面判据。
