# 换层后同时变换两列，保留可变的层外素数

## 1. 新层上的目标

取 [464 第 1 节](464-spacing-with-the-common-divisor-and-both-dilation-primes.md) 的 $C_s,K=P B R,S,P,B$ 及所有假设。再取 $1\lesssim X\lesssim S,\ P^2S\lesssim Y\lesssim S^2,\ d\ge1,\ (d,s)=1$，记
$$
 \begin{gathered}
 N=XY,\qquad L_0=XY/S^2>1,\qquad
 c_n=\frac1{\sqrt{XYK}}\sum_{jm=n}F(j/X)G(m/Y)C_s(d m),\\
              \Delta=P^{3/2}S^{1/4},\qquad
                     U_0=S^{1/4}/\sqrt P .
 \end{gathered}
$$
允许两个正紧支撑光滑帽带 [462 第 4 节](462-the-order-of-cutoffs-in-the-balanced-box.md) 的 Mellin 模式。按 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md)，新层为 $Q'=s l$，$s\nmid l$，$l\asymp L_0/Z$，谱高块 $V\ge1$，写 $\Omega=V^2/Z$。则
$$
        Q' V^2\asymp XY\Omega/S .
$$
以下取星号谱，即扣去低位双平凡来源的连续谱。先按 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 展开。本文在该文和 [283](283-voronoi-on-the-difference-of-two-frequencies.md) 的书面输入下，对除第 2 节标出的例外以外的部分证明
$$
 \boxed{\quad
 E\lesssim (1+\Omega+\Omega^{-1})
                 \left(\Delta S/X+S^2/Y\right).\quad}              \tag{1}
$$
$E$ 是 $V^{-2}\sum_f^{V,*}|\sum_n c_n R_f^{(Q')}(n)|^2$ 展开以后的一组上界。固定 $C\mid Q',\ D_0=Q'/C,\ D\mid D_0$，$C$ 表示本原层，不是相位和。令
$$
 b_1,b_2\mid D,\quad B_0=b_1 b_2=D k k_2^2,\quad k\mid(b_1,b_2),
 \quad \theta=7/64,\qquad Z_0=\frac{D k^{2\theta}}{D_0 B_0}\le D_0^{-1}.
$$
对 $u\asymp U,\ (u,CD)=1$，记 $I=X/(b_1 U),\ T'=Y/(b_2 U)$。非空时 $I,T'\gtrsim1$，所以 $1\lesssim U\lesssim S$。具体地，对每个这样的块，
$$
 E=\frac{Z_0 B_0}{V^2XYK}\sum_{\pi}^{V,*}w_\pi
   \left|\sum_u\mu(u)\sum_{j,m}
      F(b_1 u j/X)G(b_2 u m/Y)
      \lambda_\pi(j)\lambda_\pi(m)C_s(d b_2 u m)\right|^2 .          \tag{2}
$$
$\pi$ 为层 $C$ 本原表示，$w_\pi$ 为其归一化第一系数平方权。总上界允许按原层的局部展开选项、来源和倍段合计，数量为 $A^{o(1)}$。重要的是 $u$ 仍在平方内。本文用 285 式 (5) 的本原乘积大筛，包括连续谱和全纯谱。其长度参数在变换前满足
$$
          I T'/(C V^2)\asymp S D_0/(\Omega B_0 U^2).
$$

## 2. 大的公因子

若 $U\ge U_0$，对 (2) 不作变换，本节没有例外。将 $u/U$ 的光滑依赖用 Fourier 展开分离，$\mu(u)$ 和支集仍留在第二列，模式依赖在两列上只损任意小幂。若 $s\nmid b_2u$，用 [464 式 (4)–(6)](464-spacing-with-the-common-divisor-and-both-dilation-primes.md)，$d_0=d b_2$。第二列范数平方至多
$$
                 \lesssim(T'+P^2 S)K U(1+P U R/S).
$$
这也包括 $B=1$，以及 $b\mid d b_2u$ 已经约分的部分。第一列范数平方 $\lesssim I$。因 $B_0 U^2 I T'=XY$，由乘积大筛
$$
    E\lesssim\frac{Z_0}U
       \left(1+\frac{S D_0}{\Omega B_0 U^2}\right)
       \left(1+\frac{P^2 S b_2 U}Y\right)(1+P U R/S).
$$
不带 $\Omega^{-1}$ 的四项依次由
$$
         1+P^2 S/Y+P R/S+P^3 R U/Y
$$
控制。其余四项乘 $\Omega$ 后由
$$
      S/U^3+P^2 S^2/(Y U^2)+P R/U^2+P^3 S R/(Y U)
$$
控制。$S/U_0^3=\Delta$，$P^3 R\lesssim S$，$P R/U_0^2\lesssim\Delta$，$U_0\gtrsim P$，故有 (1)。

若 $s\mid b_2 u$，有 $s\mid D_0$，因为 $b_2\mid D_0$ 且 $(C,u)=1$。逐 $u$ 按平凡的 $|C_s|^2/K\lesssim P^2R$ 和乘积大筛，再在范数中合计 $U$ 个，得到
$$
        E\lesssim P^2R\big(D_0^{-1}+S/(\Omega B_0 U^2)\big).
$$
$s\mid b_2$ 时 $B_0\ge s$，$s\mid u$ 时 $U\gg S$，故后项除去 $\Omega^{-1}$ 至多 $\lesssim P^2 R/U_0^2\lesssim\Delta$。

以下 $U\le U_0$，只将
$$
                   b>1,\quad b^2\mid C,\quad b\nmid d b_2u          \tag{3}
$$
留待另估。各类按三角不等式分开，分类可依赖 $u$，但不在 $j,m$ 的光滑帽上附加非光滑条件。

## 3. 小的公因子，两列都变换

先设 $s\nmid b_2$，因 $u<s$ 也有 $s\nmid u$。令
$$
       \kappa=s/(s,C),\qquad D_*=D_0/\kappa,\qquad W_C=C/(C,s).
$$
$s\nmid l$ 保证 $\kappa\mid D_0$，$k\mid b_2$ 保证 $k\mid D_*$。第一列总用无扭转变换，导子 $C$。第二列的三种情况如下，$p$ 为相位既约分母，$D_b$ 是第二列导子除以 $s\kappa C$ 的倍率。

| 情况 | $p$ | $D_b$ | 频率间距下界的量级 |
|---|---|---|---|
| $b=1$ 或 $b>1$ 且 $b\mid d b_2u$ | $s$ | $1$ | $1/S$ |
| $b>1,\ b\nmid C d b_2u$ | $bs$ | $b^2$ | $1/(P^2 S)$ |
| $b>1,\ b\parallel C,\ b\nmid d b_2u$ | $bs$ | $b$ | $1/(P S)$，先固定 $b$ |

对最后一行只能有 $O(1)$ 个 $b$，因 $P$ 是固定正幂。固定 $b$ 后可在范数中按三角不等式合计 $a$，其平方费用 $O(P^2)$ 正好由 $K=P^2 R$ 中的 $P^2$ 支付。此行也可直接用 464 固定 $b$ 的碰撞界。

具体核对变换。每个 $p$ 平方自由且 $(p,C)$ 中的素数在 $C$ 内只出现一次，故 $W=C/(C,p)$ 是正合因子，$(W,p)=1$。按 283 式 (2)–(6) 以及 [436 第 4 节](436-the-difference-of-two-independently-dilated-frequencies.md) 的矩阵，第二导子是 $p^2 W$。本原层的中心特征平凡，正合因子的作用只给依赖表示和该因子的单位常数。非平凡连续谱在这里也有相同的本原系数，因 $C$ 为两个互逆来源导子的积，$(C,p)=1$。高位双平凡的极点按 462 第 4 节去尾。第二行所有 $b$ 上 $W=W_C$ 一致。其加性相位变为
$$
         \mathrm e_{bs}(\pm v r m'\overline{a u d b_2 W_C}).
$$
第一行 $b>1$ 时就是 464 式 (6)，$w=\pm v\overline{W_C}$。第三行把 $W_C$ 换成 $W_C/b$。因此可以按 464 在变换后对 $u,a,b,r$ 一起计算。$b\mid d b_2u$ 的第一行不需要 $b$ 与 $C$ 互素。

取 $D_b\asymp D'$，三行中 $D'=1,P^2,P$。两对偶长度及其乘积为
$$
 I_*=\frac{CV^2}I,\qquad M_*\asymp\frac{D's\kappa CV^2}{T'}
      \asymp \frac{D'X b_2 U\Omega}{D_*},\qquad
              \frac{I_* M_*}{CV^2}\asymp
                      \frac{D'\Omega B_0 U^2}{D_*}.                \tag{4}
$$
在 $j'\asymp\alpha I_*,m'\asymp\beta M_*$ 的块上提取 $\sqrt{I T'/(I_*M_*)}$，按 283 式 (6) 费用至多 $\lesssim(\alpha\beta)^{-\theta}$，$\alpha,\beta\lesssim1$，更高处按任意次衰减。用 $u/U,b/P,j'/(\alpha I_*),m'/(\beta M_*)$ 作光滑 Fourier 分离。若 $b$ 固定则省去该坐标。导子因子的 $b/P$ 倍率在紧区间内，等价于在原始积分权上伸缩。每个模式上表示与谱高的其他依赖只留在外部标量内，$a,b,r,u$ 的整数条件与原权留在第二列。

由 $P U R\lesssim S$，对偶第二列的范数平方 $\lesssim(\beta M_*+D'S)K U$，按三角处理的最后一行用已计 $a$ 费用的同一界。第一列范数平方 $\lesssim\alpha I_*$。由 (2)、(4) 和 285 式 (5) 得
$$
 E\lesssim\frac{Z_0}U
    \left(1+\frac{D'\Omega B_0 U^2}{D_*}\alpha\beta\right)
      \alpha^{1-2\theta}\beta^{-2\theta}
                           \left(\beta+\frac{D'S}{M_*}\right).       \tag{5}
$$
此处的 $1/U$ 来自变换后一起计算 $u$ 的相位碰撞。

## 4. 短块和消去 $s$ 的情形

(5) 中有 $\alpha\beta$ 的大筛长度项，用 $\alpha,\beta\lesssim1$ 直接给
$$
 \lesssim D'\Omega U\frac{D k^{2\theta}}{D_0D_*}
                    +\frac{D'S}X\frac{D k^{2\theta}}{D_0 b_2}
       \lesssim P^2(\Omega U_0+S/X).
$$
这里 $k^{2\theta}\le\min(D_*,b_2)$ 且 $P^2 U_0=\Delta$。另一项因 $\beta M_*\gg1$ 得
$$
   \beta^{-2\theta}\frac{D'S}{M_*}
       \lesssim (D'S)^{2\theta}
                         \left(1+\frac{D'S}{M_*}\right).
$$
由 $D'S/M_*\asymp D_*S/(X b_2 U\Omega)$，$Z_0 D_*\le1$，$(P^2 S)^{2\theta}\lesssim\Delta$，该项亦在 (1) 内。

最后设 $U\le U_0,\ s\mid b_2$。此时 $D_0\ge s$，$s\nmid C$，相位既约分母只剩 $1$ 或 $b$。排除 (3) 后，两列变换的导子分别为 $C$ 和至多 $\lesssim P^2 C$。逐个 $a,b,r,u$ 在范数中合计，第二列不再作加性正交，两列的短块由 $(\alpha\beta)^{1-2\theta}$ 支付。乘回 $Z_0$ 有
$$
 E\lesssim P^2 R\,Z_0
       \left(1+\frac{P^2\Omega B_0 U^2}{S D_0}\right)
     \lesssim\frac{P^2R}S+
             \frac{P^4 R\Omega U_0^2}{S\,S^{1-2\theta}} .
$$
最后一步用了 $Z_0 B_0\le D_0^{2\theta}$。代入 $P^8\lesssim S$、$P^{3/2}R\lesssim S^{3/4}$ 即得 (1)。上述各步均适用于 464 的 $P=B=1$ 特例，此时 (3) 不出现。

## 5. 局部复验

[复算程序](check_465.py) 逐项约分并核对 188,616 组分母和导子，含 64,848 个层外素数、10,608 个一次整除及 113,160 个仅有 $s$ 的位置。另检查 480 组公因子尺度和 768 组变换长度。[SwitchedDilationBounds.lean](SwitchedDilationBounds.lean) 核对大、小公因子各项、归一化、短块比值和局部因子的五条代数与不等式。未验证谱展开本身。
