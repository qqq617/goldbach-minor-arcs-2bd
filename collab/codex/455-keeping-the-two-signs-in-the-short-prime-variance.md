# 短素数方差中同时保留正负差值

## 1. 所需的四枚互异估计

回到 [335 式 (8)](335-the-short-prime-through-13392.md) 与 [340 第 3 节](340-the-short-prime-and-the-upper-four-prime-range.md) 的记号。逐个充分大偶数 $A$，$L=\log(2A)$。取
$$
 \begin{gathered}
 .13938\le x\le.14284,\qquad .53475\le q=\pi+\eta\le.5625,\quad
                   \pi\le.5,\quad \eta\le.0625,\\
 N=A^x,\quad B=A^\pi,\quad S=N^2,\qquad
 F=A^{x-\eta},\quad H=A^{x+\pi+q-1},\quad R=S/H,\quad
           \theta=7/64 .
 \end{gathered}
$$
允许固定对数幂伸缩，严格余量下允许一致 $o(1)$ 偏移。直接相加得到
$$
 \begin{gathered}
 .03475\le\eta\le.0625,\quad \pi\ge.47225,\quad
 F\lesssim R,\quad R\le N A^{-.007+o(1)},\quad
 \frac{\sqrt{AF}}{S^2}\le A^{-.0052+o(1)},\\
 K_0\asymp_{\log} SH\lesssim S^2,\qquad
               K_0^{2\theta}\lesssim H,\qquad FH\lesssim S .
 \end{gathered}                                                       \tag{1}
$$
其中 $7x+\eta-1\ge.01041$。$\lesssim$ 与 [453](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 同。

固定 $1\le g\asymp G\lesssim F$ 及至多固定对数幂的辅助素数 $a,a'$。沿 335，四枚 $\asymp N$ 的互异素数给
$$
            s=p_1p_2,\quad t=p_3p_4,\quad u=p_1p_3,\quad
               r_0=p_2p_4,\quad Q=st=r_0u,\quad (Ag,Q)=1 .
$$
若 $a=a'$，先设 $B_*=Aga$ 并在下文把 $a,a'$ 同改为 1，否则 $B_*=Ag$。令
$$
 b_k=\sum_{\substack{a t h_1-a' s h_2=k\\h_1 h_2\ne0}}
          \psi_1(h_1/H)\psi_2(h_2/H).
$$
$\psi_i$ 在实轴上光滑，支于固定紧区间，允许零点非零。设 $\mathscr P$ 为两坐标各投影至多 $\lesssim S/G$ 个值的任意位置集合，附加标签每位置仅除数个。对 $|j|\asymp J_0\lesssim S$ 固定一种符号，令
$$
 \mathcal K_{s,t}
  =\sum_{j,k\ne0} b_k\sum_{\substack{u\mid c\\(c,r_0)=1}}
   \frac{S(B_* k\bar r_0,j;c)}{\sqrt{r_0}\, c}\,
       W(j/J_0,c/(u B)).
$$
$W$ 为归一化紧支光滑权，第二坐标在正紧区间，可包含 $\widehat w_1(j B/c)$。导数和位置权同 335。下文在 [334](334-two-auxiliary-primes-in-the-difference.md)、[351](351-keeping-both-signs-through-the-cusp-transform.md)、[454](454-sieving-the-determinants-across-completion-moduli.md) 所列书面谱输入下证明
$$
 \boxed{\begin{aligned}
    \sum_{\mathscr P}|\mathcal K_{s,t}|
      &\lesssim\frac{S^2}{G^2}\sqrt S\,H
             \sqrt{(F/G)^{2\theta}+R/\sqrt N+R^2\sqrt G/N^{3/2}+G R/N}.
 \end{aligned}}                                                       \tag{2}
$$
$k$ 两种符号必须处在同一个和内。估计不应用于在 $k$ 上固定一个离零的窄段之后的和。

## 2. 在原层处理固定指标

谱展开先对 $|k|\asymp K_0/D,\ D\gtrsim1$ 的光滑倍区间及符号进行，$K_0$ 为足够大的 $\max(a,a') S H$ 的固定倍数。因 $(a t,a's)=1,\ H\ll S$，每个 $k$ 至多一组，且固定 $h_1$ 后 $h_2$ 在 $O(H/D)$ 长的至多两个区间内，允许对数幂。对 $v\mid B_*$，$(v,st)=1$，有
$$
 \sum_{|vn|\asymp K_0/D}|b_{v n}|^2
               \lesssim H^2(1/H+1/(Dv)).                            \tag{3}
$$
此处用 $h_2$ 在模 $v/(v,a')$ 的一类中，$(v,a')$ 只花对数幂。

按 334 第 2 节在 $\infty,1/u$ 作 Kuznetsov，实几何自变量的平方尺度为 $(G/F)(J_0/S)D^{-1}$，允许对数幂。统一取足够小幂的谱高，以上尾沿 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 在每块反复分部积分。全纯、连续谱用两次普通大筛、(1)、(3)，$D^{2\theta}(1/H+1/D)\lesssim1$，$J_0(S/J_0)^{2\theta}\lesssim S$。这部分已有 (2)。

低位 Maaß 谱先对 $R_f(B_* k)$ 作层外反演，$v\mid(B_*,k)$，取出 $\mu(v)\lambda_f(B_*/v)$。写 $|j|=b j_1$，$b\mid Q^\infty,\ (j_1,Q)=1$。按 334 式 (4) 的 Cauchy，把固定指标留到第一份，逐层由 [Pascadi 引理 G](https://arxiv.org/html/2404.04239v2#S3.SS4) 得
$$
     \sum_f |R_{f|W_{r_0}}(b B_*/v)|^2
          \lesssim b(1+\sqrt{AG}/S^2)\lesssim b.
$$
$b$ 抵消第二份 $J_1=J_0/b$ 的相应缩短。此后第二份以 $J_1 H^2$ 作平方归一，只在外部提出共同的 $(S/J_0)^\theta$。

还需保证低位 Maaß 的 $(F/G)^\theta$ 不乘到 (2) 的其余三项上。记 $\rho_f=|\Im\tau_f|\le\theta$，$D_0=\max(1,F/G)$，$n_*=B_*/v$。把 $D_0^{\rho_f}$ 放入第一份，实谱上此数为 1。实际上有更强的
$$
     \frac1b\sum_f D_0^{2\rho_f}|R_{f|W_{r_0}}(b n_*)|^2
                            \lesssim1 .                             \tag{4a}
$$
若 $b=1$，用 [Pascadi 引理 G 式 (3.28)](https://arxiv.org/html/2404.04239v2#S3.SS4)，其指数 $\theta_j$ 等于这里的 $2\rho_f$。在 $\infty$ 有 $\mu(\infty)=1/Q$，$(n_*,Q)=1$，而 $D_0 n_*\lesssim AF\ll S^4$ 有固定幂余量，故允许这个权。若 $b>1$，则 $b\gtrsim N\gtrsim D_0$，用无权界乘 $D_0^{2\theta}$ 即得，因为
$$
     D_0^{2\theta}\left(\frac1b+\frac{\sqrt{AG}}{S^2}\right)
        \lesssim D_0^{2\theta-1}+D_0^{2\theta-1/2}\lesssim1 .
$$
在 Cauchy 的第二份使用相反的 $D_0^{-\rho_f}$，它只依赖于谱参数。对 $b$ 按实际位置的除数重数和 $J_1$ 的共同倍区间处理，$v\mid B_*$ 在固定 $g,a,a'$ 后也只有除数个。故和 340 第 3 节一样，对固定 $s,v$ 只需证明第二份在实际 $t$ 上乘 $G/S$ 后至多为 (2) 根号下的量。权依赖 $b$ 的光滑部分可随 $J_1$ 的归一化一起分离。

## 3. 恢复符号和升层的次序

$v>H$ 时仍按 $D$ 和符号分开。由 [296 式 (6)](296-short-dual-column.md)、(3)，每层费用
$$
       \lesssim D^{2\theta}(1+H/(D v))(1/H+1/(D v))\lesssim1 ,
$$
已包括核余下的损失。这里只需 $D^{2\theta}\lesssim\min(D,H)$。

以下 $v\le H$。在第二份低谱上先添两条轴 $h_1h_2=0,\ k\ne0$，按块单独扣回。每轴上 $v\mid k$ 的个数至多 $\lesssim H/(D v)$，因为另一指标非零且 $(v,a a')$ 至多固定对数幂。故同样的逐层费用至多
$$
       \lesssim \frac{D^{2\theta}}{H D v}(1+H/(D v))\lesssim1 .
$$
对添轴后的列要在三角不等式**以前**复原 $k$ 的两个符号和所有倍区间。按 351 第 4 节把 Bessel 积分的变量换回 $c/(u B)$ 的实坐标，$j$ 的光滑帽在固定此坐标后与 $k$ 无关。反射在两个尖点的奇偶相同，故 $n=k/v$ 处的谱核正是 351 式 (1)
$$
      \mathcal J_{\tau_f}(\epsilon\Lambda n/Y),\qquad
      Y=P_0 S H/v,\quad
      \Lambda=\frac{B_* P_0 S H |j|}{r_0 c^2}
             \asymp_{\log}\frac G F\frac{J_0}S ,
$$
其中 $P_0=\max(a,a')$，$c$ 在此表示实积分变量，$\epsilon$ 对应 $j$ 的符号。只在恢复后的核上处理余下的小 $|n|$。原低谱不随 $D$ 改变，故按块去高谱和扣轴不影响这个等式。

若 $a'>1$，先从 $j_1$ 提出全部 $a'$ 幂 $b_0$，剩 $j_2$，令 $J_2=J_1/b_0$。二范数外代价至多 $\lesssim b_0^{\theta-1/2}$。然后按 334 第 3 节，把**第二份**从层 $Q$ 的旧向量放宽到层 $Q'=a'Q$ 的全部低位 Maaß 尖点谱，改以 $J_2 H^2$ 为平方归一。群指数 $a'+1$ 可吸收。升层时 $(j_2,Q')=1$，$k/v$ 上保留无穷远 Fourier 系数，$B_*/v$ 已在第一份。核依赖各形式的部分只通过谱参数和反射奇偶，在各个这样的子空间内允许补正交基。特别地，不要求 $(v,a')=1$。若 $a'=1$，取 $b_0=1,\ Q'=Q$。

## 4. 导子及对偶块

对给定的 $n\ne0$，有 $h_1\equiv v n\overline{a t}\bmod a's$。沿 [436 式 (8)](436-the-difference-of-two-independently-dilated-frequencies.md) 对 $h_1$ 用 Poisson，得到
$$
       \frac{H}{a's}\sum_{\ell\in\mathbb Z}
       \mathrm e_{a's}(\ell v\overline{a t}\,n)
                         W_{\ell}(n/Y).
$$
这里 $W_\ell(y)$ 在全实轴光滑。具体地它是
$$
 \int\psi_1(z)\psi_2\left(\frac{a t}{a's}z
                -\frac{P_0 S}{a' s}y\right)
                     \mathrm e\left(-\frac{\ell H}{a's}z\right)\,dz .
$$
因此 $|\ell|\lesssim R$ 以外有任意次衰减，并可在 $\ell/R$ 上保留光滑性。$0<|\ell|\lesssim R$ 时由 (1) 有 $(\ell,s)=1$。令
$$
     d=(\ell v,a's),\qquad p=a's/d,\qquad W_*=Q'/p=d t.
$$
$d$ 只能是 1 或 $a'$，$p$ 是 $Q'$ 的正合因子。对两个符号用 351 式 (2)–(3)，导子 $pQ'$，对偶相位为
$$
      \mathrm e_p\!\left(\pm m\,
           \overline{(\ell v/d)\overline{a t}\,(d t)}\right)
       =\mathrm e_p(\pm m a\overline{v\ell}).                       \tag{4}
$$
约分后 $p$ 与 $v\ell$ 互素。$t$ 消失，$d$ 的选择也与 $t$ 无关。这里已升层，和 436 在原层处理额外分母的导子不同。

置 $M_*=S R v$。除去 $H$ 和外部共同核费用后，按 351 式 (3) 在 $|m|\asymp T$ 的块上得到
$$
 \begin{array}{c|c|c}
    &T_*\text{（允许对数幂）}&
     \text{各频率系数界，另乘 }(T_*/T)^\theta\\ \hline
  \ell\ne0 & M_* & \sqrt S/M_*\\
  \ell=0   & R v & 1/(R v)
 \end{array}                                                         \tag{5}
$$
$T\lesssim T_*$，以外按任意负幂截断。长度为导子除以 $Y$，前系数为 $Y/(a' s\sqrt{\text{导子}})$，$\ell=0$ 用分母 1、导子 $Q'$。归一坐标 $m/T,\ell/R,j_2/J_2$ 上的光滑分离在变换后作，$\Lambda$ 的尺度导数同 351 第 3–4 节，用 $\Lambda^{-\rho_f}\lesssim D_0^{\rho_f}(S/J_0)^\theta$，其中第一因子由 (4a) 抵消。对共同模式，谱相关标量按模长上界提出，正合因子算子与层外 Hecke 作用交换且酉。于是余下是共同逆元权 (4)，只在标量系数上允许依赖 $t$。

## 5. 合计所有除数长度

$\ell=0$ 时 $R v\le S$，296 式 (6) 逐层给 $\lesssim 1/(R v)$。$\ell\ne0$ 时记 $u_1=T/M_*$。如 334 第 4 节，逆元列的二范数平方至多 $\lesssim\min((T+S)R,TR^2)$。$T\le S$ 时 (5) 及 296 式 (6) 给
$$
    \lesssim \frac{u_1^{-2\theta}}v
          \min\{1/(R v),u_1R\}
      \le R^{4\theta-1} v^{2\theta-2}\le 1/v .
$$
其余块都是 $u_1^{1-2\theta}/v$ 乘 [454 式 (1)](454-sieving-the-determinants-across-completion-moduli.md) 中的 $\mathfrak E$，此处第一列长度 $J_2$，对偶分子 $\pm a$，层因子 $q_0=a's$。按相位分母的两种可能分别估计即可。

当 $v R\le N$，以 $X=v R$ 用 454，得到
$$
      \lesssim 1+R/\sqrt N+R^2\sqrt G/N^{3/2}.
$$
当 $vR>N$，只在非负平方和上放宽 $t$ 到全长。按 [334 第 4 节](334-two-auxiliary-primes-in-the-difference.md) 在该文式 (9) **之后**的估计，即 [327 式 (1)](327-switching-only-the-inverse-twist.md) 的应用，有
$$
 \frac{\mathfrak E}v\lesssim\frac Gv
      \left(1+\frac{TR}{S^2}+\frac{T}{S N}\right)
       \lesssim G(1/v+R^2/S+R/N)\lesssim G R/N .
$$
这里 $\mathfrak E$ 表示相同的谱表达式，最后一段只用全长界，无需 454 的 $X\lesssim N$ 假设。具体地，$p$ 平方自由，取 $s$ 中一枚素因子作 327 的 $P_*$，有 $R<P_*$ 的固定幂余量。$p$ 的其余因子 $\asymp_{\log} N$，$q_0/p=d$ 至多固定对数幂，$J_2\lesssim S,\ S\lesssim T\lesssim S^2$。因逆元相位分子在模 $p$ 下固定且为单位，327 不另收 $v$。去除非单位短指标的费用 $\lesssim(1+T/S)/N$ 已含于上界。对 $T$ 及 $v$ 求和只需任意小幂。第 2 节的加权 Cauchy（全纯、连续谱保留 $(F/G)^\theta$）及 $J_0(S/J_0)^{2\theta}\lesssim S$ 给出 (2)。

## 6. 复验

[SignedShortAverage.lean](SignedShortAverage.lean) 的五条局部定理核对 (4) 的乘法关系、导子尺度、(5) 的前因子与大除数费用，依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[程序](check_455.py) 检验 6,720 组约分相位（含 2,040 组不同辅助素数且 $a'\mid v$），4,374 组补轴后整数位置和 4,179 组大除数费用。上述核反演、移线、升层及谱平均为书面推导。
