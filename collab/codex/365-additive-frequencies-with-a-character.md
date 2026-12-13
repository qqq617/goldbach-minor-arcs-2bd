# 同时带加性频率和特征的一列

## 1. 变换前与变换后

[362](362-counting-pairs-of-dual-frequencies.md) 留下的长列还要在 [364](364-a-level-switch-between-two-spectral-bands.md) 的新层上使用。这时原来一次乘性展开留下的特征可能与新层有共同素因子。下面先将特征展开为加性频率，再在新层的部分素数幂处作另一次乘性展开。两次展开之间保留系数的平方和。

用 [361](361-two-original-frequencies-at-a-large-common-divisor.md) 的参数 $X=vR,\ R\ge1$，$v$ 为平方自由正整数。$T\gtrsim X R$。给定
$$
  M\gtrsim1,\quad B\ge1,\quad B M\lesssim R,\quad
  w,g\in\mathbb N_{>0},\quad \beta=(v,w),\quad 0<\zeta_0\le1 .
$$
$\psi\bmod w$ 为任意 Dirichlet 特征，可以非本原。$r$ 取正的 $r\asymp M$ 的任意子集，要求
$$
 k_r=\frac{v r}{g w}\in\mathbb N_{>0},\qquad
       (k_r,w)=1,\qquad (\alpha_r,k_r)=1 .
$$
$\alpha_r$ 为整数。设
$$
 a_n=\left(\frac{w\zeta_0}{R n}\right)^{1/2}\psi(n)
              \sum_r F_r(\log n)\mathrm e_{k_r}(\alpha_r n),
   \qquad
   \|F_r^{(j)}\|_{L^2(\mathbb R)}\lesssim B^j .                      \tag{1}
$$
支撑为 $n\asymp T$，即每个 $F_r(y)$ 支于 $y-\log T$ 的固定紧区间。只需预先确定的足够多阶。允许在 (1) 中给 $a_n$ 乘 $n^{i\xi}$，$|\xi|$ 只引入预定的小幂损失。

首先有
$$
                   \|a\|_2^2\lesssim\beta\zeta_0.                    \tag{2}
$$
因为 $w\mid v r$，标签数 $\lesssim M\beta/w$。$k_r$ 两两不同，且 $[k_r,k_{r'}]\le v[r,r']\ll vM^2$。按 [338 式 (12)](338-small-denominators-in-the-inverse-twist.md)，有 $BvM^2\lesssim XR\lesssim T$，得 (2)。

给定正整数 $H$。本原层为 $C_2$，谱高为 $V_2$，平凡中心特征，三类谱均取。对 $I=T/H\gtrsim1$ 写
$$
        \mathcal J_\pi=\sqrt H\sum_{m\ge1} a_{H m}\lambda_\pi(m)
                   =\mathcal P_\pi+\mathcal V_\pi.
$$
极点留到下一篇。对偶余项中固定正指标长度 $T'$。用 $E_{T'}$ 表示给 $\lambda_\pi(n')$ 的系数平方范数的上界，含一次谱参数导数、局部标量和合计特征的平方费用，意义同 338 式 (13)。要证明
$$
 \boxed{\begin{aligned}
        E_{T'}&\lesssim \beta\zeta_0 X,\\
        T'E_{T'}&\lesssim\beta\zeta_0
                 (XR+X^2 C_2 V_2^2/I).
 \end{aligned}}                                                       \tag{3}
$$
其中第二式的第一项需要 $X R$，直接把两个既约分母相乘一般只能给 $X^2$。

## 2. 把两次有限展开合在一起

非零时 $(H,w)=1$，$\psi(H)$ 只是标量。固定 $\delta=(H,k_r)\mid H$，记 $\kappa_r=k_r/\delta$。于是这组的 $\kappa_r$ 仍互异，$\mathrm e_{k_r}(\alpha_r Hm)$ 的既约分母为 $\kappa_r$。对特征作加性展开
$$
 \psi(m)=\sum_{t\mid w}\sum_{b\bmod t}^{*} c_{t,b}\mathrm e_t(bm),
                 \qquad\sum_{t,b}|c_{t,b}|^2\le1 .
$$
因 $(\kappa_r,t)=1$，先固定 $t$ 后，乘上原频率的分母正是 $\kappa_r t$。将该分母中指数严格介于 0 与相应 $C_2$ 的指数之间的完整素数幂收进 $q$，分解为
$$
       q=q_r q_t,\quad q_r\mid\kappa_r,\quad q_t\mid t,\qquad
               k_0=\kappa_r t/q,\quad (q,k_0)=1 .
$$
固定 $q\mid C_2$，$q_r$ 是 $q$ 中与 $t$ 互素的部分，在组内共用。还固定 $c_0=(C_2,k_0)$，它是正合因子。所有这些分组均只费除数幂。此时
$$
    M'=\#\{r\text{ 在本组}\}\lesssim
               \frac{M\beta\beta_r}{w q_r},\qquad \beta_r=(v,q_r)
                                                                    \tag{4}
$$
因为 $w q_r\mid v r$，且 $(w,q_r)=1$。每个组非空时相应的强制步长 $\ll M$。

按 CRT 把频率写成 $\mathrm e_{k_0}(x m)\mathrm e_q(y m)$。$x,y$ 都是单位，允许模 1。固定 $r$ 后，$x$ 至多有 $t/q_t$ 个值，因 $\kappa_r/q_r$ 上的成分固定。对固定 $(r,x)$ 不同的 $b$ 给出不同的 $y$。将其系数填入向量 $c_y$，未出现的补零。由于 $p\mid q$ 时 $p^2\mid C_2$，在本原列中可限于 $(m,q)=1$。于是
$$
 \sum_y c_y \mathrm e_q(y m)=\sum_{\chi\bmod q} A_{r,x,\chi}\chi(m),
 \qquad
 \sum_\chi |A_{r,x,\chi}|^2
    =\frac1{\varphi(q)}\sum_{z\bmod q}^*
                 \left|\sum_y c_y\mathrm e_q(y z)\right|^2
    \le\frac q{\varphi(q)}\sum_y |c_y|^2 .
$$
这是在单位群上作乘性正交，然后扩大到所有类作加性正交。特别有
$$
                   \sum_{\chi,r,x}|A_{r,x,\chi}|^2\lesssim M'.      \tag{5}
$$
以后在谱二范数上对 $\chi$ 求和，Cauchy 只付至多 $q$ 的平方费用。若先对每个 $y$ 取绝对值，将会重复支付 $q_t$。

## 3. 变换后的间距及长度

对每个 $\chi$ 按 338 第 3 节，先作本原扭转，删 $q$ 处的 Euler 因子，再对模 $k_0$ 作正合因子矩阵的变换。这里 $q,c_0$ 分别对应该文的 $w,c_0$。以 $C_2'$ 表示扭转后的层，$e'\mid q^2$ 为删因子指标，$b'\mid q^\infty$ 为从对偶指标取出的部分。按 [Humphries 引理 2.1](https://arxiv.org/pdf/1502.06885#page=8) 和 362 第 3 节，
$$
       (C_2',k_0)=c_0,\qquad (e')^{2\theta} C_2'/C_2\le q,
                                      \qquad \theta=7/64 .           \tag{6}
$$
这里 $e'$ 在每个素数上的指数至多 2。$C_2'$ 在 $q$ 外与 $C_2$ 一样，所以可能层和局部标签只有小幂个数。按 [Assing–Corbett 第 5–6 节](https://arxiv.org/pdf/1904.02025#page=17) 的尖点变换，具体沿 338 式 (8) 取矩阵，导子及对偶频率为
$$
     k_0^2 C_2'/c_0,\qquad
       \frac{\pm b'\overline{x e'(C_2'/c_0)}}{k_0}\pmod1.
$$
这里原加性分子已经由 CRT 得到，故不再乘一次 $\bar q$。固定 $\chi$、符号及离散标签后，$k_0$ 确定 $r$，同一个 $k_0$ 上 $x$ 到新分子是单射，故全部频率不同。矩阵选择产生的中心特征值可并入 $A_{r,x,\chi}$，不改 (5)。表示相关的共同标量按 338 式 (10) 处理。注意 (5) 是在这些模长为 1 的乘子**以前**完成的，乘子无需在 $\chi$ 上相同。

由 $q k_0=\kappa_r t\mid v r$，有
$$
 q[k_0,\widetilde k_0]\mid v[r,\widetilde r],\qquad
                B/\delta_0\lesssim XR/q
$$
其中 $\delta_0$ 为间距下界。若组内只有一项，取 $\delta_0=1$ 亦可，因为 $B q\lesssim X$。另一方面 $B q k_0\lesssim X$。于是变换后长度满足
$$
 T'\lesssim\frac{e' k_0^2 C_2'(V_2+B)^2}{b' c_0 I},\qquad
      (e'b')^{2\theta-1} T'\lesssim\frac{X^2 C_2 V_2^2}{q I}.        \tag{7}
$$
第一式是 338 式 (9) 第一界，第二式用 (6)。此处 $F_r(\log(Hm))$ 经平移和乘 $(m/I)^{-1/2}$ 后在对数变量的 $j$ 阶导数二范数仍 $\lesssim B^j$。这正是 (7) 的移线和 338 式 (11) 的 Plancherel 所需的输入。具体地，离开 $|\Im z|\le B A^\epsilon$ 用高阶积分分部，紧支使相应一范数也有界。移到中心线后只用零阶、一阶导数的二范数。对实谱参数加一次导数时 Gamma 比只多固定对数幂，允许的纯虚谱在同一紧段上取导数，固定全纯权无需导数。

## 4. 两种平方范数

先固定扭转特征。对不同频率用 338 式 (12)，其中每个 $(r,x)$ 都有一份 $|A_{r,x,\chi}|^2$ 权。对 $\chi$ 用 (5)，计回 $q$ 以及 (1) 的归一化，得
$$
  T'E_{T'}\lesssim
       q\,\frac{w\zeta_0 M'}{R}(e'b')^{2\theta-1}
               \left(T'+\frac{XR}{q}\right).
$$
对各局部标签取合法的最大值即可。由 (7) 及 $w M'\lesssim M\beta\lesssim R\beta$ 得 (3) 第二式。

再用平凡 Cauchy。每个 $\chi$ 的项数至多 $M't/q_t$，在长 $T'$ 区间上按 338 式 (12) 之后的单函数估计，单项除以 $T'$ 后的平方费用为 $O(1+B/T')$ 乘允许损失。于是
$$
 E_{T'}\lesssim q\,\frac{w\zeta_0 M'}R
                      \frac{M't}{q_t} B\lesssim \beta\zeta_0 X .
$$
确实 $M'q_r t\lesssim M\beta\beta_r t/w\le M v$，再用 $w M'\lesssim M\beta$ 和 $MB\lesssim R$。这证明 (3)。以上同样适用于带一次外部谱参数导数的输入，只要求 (1) 中相应导数的二范数界。内外谱参数要在不同轮次分别固定。

对后续的连续谱还可直接使用
$$
             |\mathcal V_\pi|^2
             \lesssim\beta\zeta_0(XR+X^2 C_2 V_2^2/I)              \tag{8}
$$
逐表示成立。因为本原连续谱的 $\lambda_\pi(n')$ 至多为除数函数，Cauchy 后只需 $T'E_{T'}$，再合计二进段。这里没有额外的 $V_2$。
