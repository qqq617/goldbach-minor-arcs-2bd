# 当前余式的全部长因子可取自由整数

## 1. 先定格子和一个共同截点

从 [478 式 (4)](478-the-long-left-factor-in-a-single-interval.md) 开始，用 $\mathcal H_{<}$ 和 $\mathcal H_5'$ 两个和。前者是该文的四枚真素数短段，后者是最大的左素数拆成两枚后的五枚修正。保留 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md)、[477](477-two-against-three-before-cutting-the-mobius-sum.md)、478 的整数端点、原指定位置、比较及互素要求。右素数这里记成 $b$，$\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。$A$ 逐个取充分大的偶数，$L=\log(2A)$。

在四枚和中用原来的 $x\le y\le z\le w$，置 $(s,v_*)=(y,w)$。在五枚和中将有序的指数写成 $a\le b_1\le c_1\le d_1\le k$，置
$$
          (s,v_*)=(d_1,\max(b_1+c_1,k)),\qquad
                   \nu=s+v_* .
$$
四枚也用 $\nu=s+v_*$。总是取 $s$ 为标记，短积是对应的两枚或三枚左素数。保留
$$
 \boxed{\displaystyle
       \pi+.0211\le\nu\le q+.00015,\qquad
             \kappa=q-\nu+.0002,\qquad D=\lfloor A^\kappa\rfloor .
       }                                                             \tag{1}
$$
不满足 (1) 的整格在第 3 节删去。所有截点由格代表固定，$q,\nu$ 允许一致 $o(1)$ 的实际扰动，不对新整数逐项重新计算截点。

## 2. 整数和

在两族保留格内，将每格改成下列有符号和。所有 $n=av$、$\log v$ 中的原位置均按所换乘积复原，五枚分支中的 $a$ 作指数时与此处整数的记号分开。始终保留
$$
      (\log v)(\log b)D_{be}(n),\qquad
       D_{be}(n)=\mathbf1_{be\mid A-n}
                          -\mathbf1_{(n,be)=1}/\varphi(be),\qquad
                       (be,A)=1 .
$$
写 $G=\lfloor A^{1/48}\rfloor,\ z_0=\exp(L/\log^2(2L)),\ K=\lceil C_*\log(2L)\rceil$，$C_*$ 依所需精度取足。使用 [479 式 (5)](479-one-truncation-for-the-prime-and-the-mobius-weight.md) 的 $C_i$，以及
$$
           h(\delta)=\mu(\delta)
             \mathbf1_{P^+(\delta)\le z_0,\ \omega(\delta)<K},
           \qquad h(1)=1 .
$$
这里 $\omega(\delta)$ 为不同素因子个数。下列槽均有位置。

* **右边**取 $2\le r\le23,\ 1\le t_0\le2$，右系数与整数条件为
$$
 \begin{gathered}
 \frac{(-1)^{r-1+t_0}}{r}\,
      C_r(d)\mathbf1_{P^-(d)>z_0}\,C_{t_0+1}(c)
                           \prod_{i=1}^r h(\delta_i),\\
 b=d B_1\cdots B_r,\quad e=c E_1\cdots E_{t_0},\qquad
             cd\le D,\qquad B_i=\delta_i m_i>G,\quad E_j>G,\qquad
                         b/B_i>A^{.1403}\quad(1\le i\le r).
 \end{gathered}                                                       \tag{2}
$$
取 $P^-(1)=+\infty$。$m_i,E_j$ 是自由正整数。只有 $d$ 保留对小素因子的明确限制，$c$ 沿用 (5) 的系数。
* **左边**在每个原素数槽 $W$ 独立选择一行。记 $Y=\lfloor A^{.1336}\rfloor$，每一行的新因子都取正整数。
$$
 \begin{array}{c|c|c}
     &\text{原槽}&\text{系数}\\ \hline
    1&W=\lambda_1 u_1,\quad W>Y& h(\lambda_1)\\
    2&W=\lambda_1 u_1\lambda_2 u_2,\quad
                \lambda_i u_i>Y\ (i=1,2)&-h(\lambda_1)h(\lambda_2)/2 .
 \end{array}                                                         \tag{3}
$$
这里 $\lambda_i,u_i$ 在不同的槽独立取值。$u_i$ 是自由整数，$(n,A)=1$ 此时可略去。一个原槽指四枚中的一枚或修正后的五枚中的一枚。五枚时仍要合回原最大槽的乘积窗口。新开的同一槽内的两因子不加大小次序。

记两个所得和为 $\mathcal U_4,\mathcal U_5$。在下述和上游书面输入下，本篇结论为
$$
       \boxed{\displaystyle
            I(A)=2\mathcal U_4(A)-2\mathcal U_5(A)
                                      +O(A L^{-1/2}).}               \tag{4}
$$
除 478 已付的总误差，换权可按需做到任意对数精度。左边自由整数有四至七列或五至七列，因为每个 $\lambda_i u_i>A^{.1336}$，八列的乘积超过 $A$。每个 $u_i>A^{.1336-o(1)}$。右边有
$$
  A^{1/48-o(1)}\le m_i\le A^{.3597},\quad E_j>A^{1/48},
  \qquad \prod_i m_i\prod_j E_j\ \ge A^{\nu-.0002-o(1)} .
$$
末式用 $q-\kappa=\nu-.0002$。端点上 $A^{o(1)}$ 还包括有限容斥的全部短标签。待证的是 $\mathcal U_4-\mathcal U_5=o(A)$，本篇未估计这两个整数和的差。

## 3. 一个统一的右除数区间

先看 $\nu\ge q+.00015$。四枚时，[391](391-two-product-intervals-in-the-four-prime-remainder.md) 和 [397](397-a-wider-free-slot-and-the-two-product-condition.md) 给
$$
    x\ge.14284,\quad w\le.3546,\qquad
                   w\le.3442\quad\text{或}\quad z\ge.27475 .
$$
$y\ge.245$ 用 [418 式 (4)](418-direct-choices-and-divisor-windows-for-four-primes.md)。$y\le.245$ 时取 $l=be$，标记 $y$，$f=\nu-q$。[417 式 (2)](417-a-marked-prime-in-any-short-product.md) 的对角为
$$
           3f+2q-y=2\nu+w-q .
$$
$w\le.3442$ 时右端至多 $2(.245)+3(.3442)-.529$。另一种情形用 $\nu=1-x-z\le.58241$ 及 $w\le.3546$。两者均小于 $.9998$。其余两行用 $\nu\le.60,\ y\le.245$。五枚时由 478 式 (3)、477 式 (3) 有
$$
 .2538\le s\le.2711,\quad .29\le v_*\le.31,\qquad
      \nu=\max(b_1+c_1+d_1,d_1+k)\le q+.0002 .
$$
故 $.00015\le f\le.0002$，同样通过 417。这里用了 $s\le.279$ 时 417 末行正部由其余各行和无正部的分支覆盖。

再取 $be=lt$，$t$ 是任意已分离的右内列，$\rho=\log_A t$。令 $f=\nu+\rho-q$。以下范围在本节都有任意对数精度，
$$
                 0\le\rho\le.0625,\qquad
                         .00015\le f\le.0211 .                     \tag{5}
$$
确实 $s\ge.189$ 时仍取 417。$s\le.2774$，有
$$
    3f+2q-s\le.9993,\quad
    q+5f/4+s/2\le.727575,\quad q+f+3s/2\le.9997 .
$$
$s\le.189$ 时只在四枚上发生。将第一份右内列同标记一起放进第二个平方，令 $\tau=s+\rho$，取 418 式 (2) 的第二个谱分支。此时
$$
 \begin{gathered}
      1.5(q+f)\le.8754,\quad
           3f+2q-\tau=q+w+2f\le.9593,\quad \tau\le.2515,\\
     q+f+1.5\tau+7/192+2(.25-\tau)_+/3
                         \le.5836+1.5(.2515)+7/192<.9974 .
 \end{gathered}
$$

这里 $l$ 可为合数且未必有原来的大素因子，故说明 418 式 (2) 在本处的使用。取 [moments/009 式 (3)](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 的方差和 $\iota=1$，其中 $e$ 由这里的 $t$ 代替，$l$ 遍历放宽后的整数。用 [moments/011 第 3 节](moments/011-smooth-indices-at-arbitrary-levels.md) 的平均及 [moments/012 第 3 节](moments/012-splitting-the-centered-mobius-weight.md) 对 $P$ 的放宽。具体地，先按 417 第 2 节截掉过大权，外权 $(m,l)$ 的平方和只多对数幂，$t$ 上的有界权按共同模式使用。$P$ 为 $l$ 的尺度，$N,M$ 为短积及补积的尺度，$T$ 为合并的内列尺度。这里
$$
  q-\rho\ge.4665,\quad q-\rho\le.5625,\quad
  \log_A(N/P)=f+o(1),\qquad \log_A T=\tau+o(1).
$$
$t$ 小于所有左素数，$l,t$ 间未加互素条件。完整周期在模 $l(t_1,t_2)$ 的单位类上，用 $P/N$ 的幂节省。混合项只需 $P<N$ 的余量和 $1.5(q+f)<1$。大公因子以及相等或共有一枚左素数用 009 第 2 节的除数计数。放宽 $l$ 以后没有将选择 $l$ 的系数带回平方。第二次平方时仍只限制标记素数自己的余类，$T$ 计入第一份约去公共因子后的右标签。009 式 (5)–(8) 的 $F,H$ 指数为 $f,2q+f-1$，011 的相同标记部分仍有 $s\ge.14284,\ \rho\le1/16$。上述步骤未使用 $l=bj$ 的唯一表示，实际表示数在第一次平方前由固定除数幂包络支付。这给出 (5)。

四枚有 $\nu\ge\max(x+w,y+z)\ge.512$，五枚有 $\nu\ge.5438$。若 $\nu\le\pi+.0211$，在真素数和上取 $t=e,\ l=b$，此时 (5) 成立。删去后即得 (1)。于是
$$
     .00005\le\kappa\le.0416,\qquad
         \kappa+1/48\le\eta-.000066,\qquad
                 \kappa+.000066\le2/48 .
$$
对 479 式 (1) 的每个越界前缀，$\kappa\le\rho\le\kappa+1/48$ 至一致 $o(1)$。所以 $.0002\le f\le.021034$ 至同样误差，落在 (5) 内。格内取位移及区间的扰动小于已有余量即可。用 479 式 (2)，选 $R(b)=\mathbf1_{P^-(b)>z_0}$。到此**左边一直是真素数**。

## 4. 删掉补积过小的自由列

若某个 $B_i$ 满足 $b/B_i\le A^{.1403}$，它唯一，因为 $2(.1403)<\pi$。固定这个位置。除该列以外的 $b$ 因子可合成 $b_0=b/B_i$，保留 $b_0$ 上的截点。$cd\le D$ 及其他跨 $b,e$ 的乘积比较用 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 分离，合并 $b_0,e$ 各自的标签仍有固定次除数包络。$B_i>G$ 自动成立。保留 $R(b_0)$，对 $R(B_i)$ 用 [390 第 2 节](390-returning-to-the-right-prime-on-a-product-interval.md) 的有限容斥。于是
$$
         b=l_0 k_0,\qquad l_0=b_0\delta_i,\qquad
         u=\log_A l_0\le.1403+o(1) .
$$
$k_0$ 是正整数列，只有中心和原单位限制、由 $b$ 区间得到的帽及对数权。按 390 的顺序先将乘积帽分离，在有效支集上用归一化 $k_0$ 的共同光滑权。帽的端带用移位和调和除数矩支付。不能对这列附加一般的算术权。

令 $x_0$ 为最小左素数的指数，则 $.14284\le x_0\le.25$。$u\le.07$ 用 [408 第 6 节](408-cofactor-switch-at-small-t.md)。在 $.07\le u\le.1403$ 用 [445 式 (3)](445-the-union-of-right-divisor-intervals.md) 的完整权估计。若 $u+\eta+.0002\le x_0$，取 $T_0=x_0$，否则 $T_0=x_0+\eta$。要核对
$$
 \begin{aligned}
     T_0-u-\eta&\ge.0002,\\
    3T_0+\eta+u+(.5-2T_0)_++(T_0+2\pi-2u-1)_+&\le.9998 .
 \end{aligned}
$$
前种选择在第二行四组仿射式上只需
$3x_0+\eta+u,\ .5+x_0+\eta+u,\ 4x_0+\eta-u,\ .5+2x_0+\eta-u\le.9998$，由端点直接得到。后种有 $x_0\le.203,\ x_0-u\ge.00254$。四组上界分别为
$$
  3x_0+4\eta+u\le.9993,\quad .5+x_0+2\eta+u\le.9683,\quad
  4x_0+5\eta-u\le.9842,\quad .5+2x_0+3\eta-u\le.9532 .
$$
最后两式用了 $u\ge x_0-\eta-.0002$。$T_0\le.2655$，故完整周期和零频均有 445 的一致余量。此时右 $e$ 系数是原 $E_j,c$ 合并后的固定除数幂包络，按 390、[447 第 2 节](447-ordered-integer-slots-with-one-joint-cutoff.md) 做截权即可，不使用 $e$ 的素因子选择。于是可在 479 右端只留 (2) 的补积条件。$r=1$ 整行因 $d\le D$ 消失。

## 5. 左边逐槽还原

此时 $b$ 仍带 $R(b)$。把右系数分到 $b,e$ 两列，在每个模式上左因子可以使用 [402 式 (7)](402-the-balanced-point-as-an-integer-sum.md)。其原证明的范围在这里逐项如下。对标记的区间素数 $z_0<p\le A^{.1336}$，$M_1$ 为左补积尺度，$p M_1\asymp_{\log}A$。$p\le A^{.064}$ 时 $pe\le A^{.1265}$，较大时 $e/p\le A^{-.0015}$。$be/M_1\le A^{-.3039+o(1)}$，$\pi\ge.4665>111/256$。截掉 $b,e$ 权的过大值后，小公因子的素因子都来自两份 $e$ 的内侧，因 $P^-(b)>z_0$。对任何两份完整的 $b$ 标签，合并到 $b$ 以后只用其固定次除数幂包络，第二次平方时已放宽到全部整数。其余是 402 第 3 节的 [moments/002](moments/002-reducing-the-left-cofactor-to-one-prime.md)、[003](moments/003-an-integer-expansion-through-six-factors.md)、[008](moments/008-a-longer-short-prime-range.md) 的原尺度。$b/B_i$ 的比较和 $R(d)$ 都只影响右列的包络。

用 $R_Y(W)=\mathbf1_{P^-(W)>Y}$。每槽 $Y<W<Y^3$，因指数上界 $.3546$，故逐个整数有
$$
 \mathbf1_{\mathbb P}(W)=R_Y(W)
    -\frac12\sum_{\substack{uv'=W\\u,v'>Y}}R_Y(u)R_Y(v')
    -\frac12\mathbf1_{W=p^2,\ p>Y\ {\rm prime}} .                   \tag{6}
$$
乘开后含平方的项以 $p^2\mid n$ 的计数及移位、调和除数矩估计，有任意对数精度。逐个把其余 $R_Y$ 换为 $R$，保留每个新槽 $>Y$。同 [448 第 3 节](448-integer-rectangles-on-both-sides-of-the-two-boxes.md)，每次差在本槽标记一枚 $z_0<p\le Y$ 的素数，先删去 $p^2\mid n$，再除以 1 加上本槽余部该区间内的素因子数。余部与其他槽的全部重数、对数权都可并入 $M_1$ 的列。对新乘积穿格的贡献按 [386 第 2 节](386-expanding-the-largest-of-four-primes.md) 付掉，恢复整数区间，独立格用上段的 402 式 (7)。由有限个分支的望远镜相消得到全部 $R$。$p\mid(n,A)$ 时 $p>z_0$，同 448 可删去 $(n,A)=1$ 条件。

最后在各左槽和 $B_i$ 上分别取有限容斥 $\sum_{\delta\mid m} h(\delta)$，$R(d)$ 直接保留在短权。由 402 第 5 节，每个 $\delta\le z_0^K=A^{o(1)}$，任意一列的容斥尾都可用相应的除数矩支付，列数有统一常数上界。先按原有格数和分离预算选尾项精度，再定 $C_*$。即得 (2)–(4)。这个次序使 479 的前缀只需在左真素数上处理，402 的小素因子估计也只用在未撤 $R(b)$ 以前。

## 6. 三处截点和复验

取 $\pi=.5,\ \eta=.0625$，在 [446](446-six-remaining-right-factorizations-in-two-boxes.md) 两盒中心及 478 的一个五枚修正有

| 左枚指数 | $\nu$ | $\kappa$ | 右自由乘积的指数下界，略去 $o(1)$ |
|---|---:|---:|---:|
| $(.15,.26,.29,.30)$ | .56 | .0027 | .5598 |
| $(.156,.267,.287,.290)$ | .557 | .0057 | .5568 |
| $(.15,.15,.15,.26,.29)$ | .56 | .0027 | .5598 |

最后一行取中间三枚。这里 446 的两盒仍有该文更短的右形状表。本篇统一了剩下的格，未声称这些点已有所需的振荡估计。

运行 `python -B -X utf8 collab/codex/check_480.py`。对 (5) 的两种四枚选择及五枚选择在 $\nu\le\pi+.0211$、$\nu\ge\pi+.0211$ 的闭侧依次取 12、17、12、22、0、8 个顶点，另核补积两种选择的 15、9 个顶点和 (6) 的 7,249 个小整数例。478 的 12 个短段未过样本的 $\kappa$ 在 $.0009939$ 至 $.0197682$ 附近，不能据此用 $.02$ 代替统一的 $.0416$。[FreeIntegerRemainder.lean](FreeIntegerRemainder.lean) 已核 15 个局部定理，连同 479 合计 25 个，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。未形式化 (4) 或所引解析估计。
