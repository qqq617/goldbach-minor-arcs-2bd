# 固定非零频率，把平均移到外面的素数

## 1. 一个短列也能用的矩界

取 [550 式 (1)](550-the-residue-of-the-second-right-prime.md) 的盒子，$1\le G\ll F$，$g\asymp G$ 为正整数，$r\asymp S$ 为素数。$j$ 是给定的非零整数，$|j|$ 至多为 $A$ 的固定幂。给定 $|a_{g,j}|\le1$，允许随 $g,j$ 共同变化，不依赖 $r$。记
$$
       U_j(r)=\sum_{g\asymp G}\frac{a_{g,j}}{g}
                              \mathrm e_g(j\bar r).
$$
$g=1$ 时相位取 1。对 $m=1,2$ 有
$$
      \boxed{\displaystyle
                \sum_{r\asymp S}|U_j(r)|^{2m}\lesssim S/G^m .}       \tag{1}
$$
因此对 $J\ge1/2$，
$$
       \sum_{r\asymp S}
           \left(\sum_{|j|\asymp J}|U_j(r)|^2\right)^m
                     \lesssim S (J/G)^m.                           \tag{2}
$$
若 $r$ 限为任意 $R$ 枚，二范数开根后合计得到
$$
       \sum_{r\text{ 所选}}
                \left(\sum_{|j|\asymp J}|U_j(r)|^2\right)^{1/2}
                      \lesssim R^{3/4} S^{1/4}(J/G)^{1/2}.          \tag{3}
$$
(1) 中没有 $j$ 相对 $G$ 的下界，允许 $a_{g,j}$ 中含 [551 式 (4)](551-counting-before-the-residue-average.md) 的 $g/(g,j)>A^{.027}$。[487 式 (5)](487-averaging-the-quotient-at-the-right-level.md) 在固定 $r$ 时给 $J/G+G$，这里在 $r$ 上平均去掉后项。

## 2. 补一个短周期

对所有整数 $r$ 定义 $U_j(r)$ 时补上 $(r,g)=1$ 的限制。原位置自动满足。用非负 Schwartz 大权 $w(r/S)$ 覆盖素数区间，$\widehat w$ 支在 $[-1,1]$。先展 $2m$ 次幂。固定 $g_1,\ldots,g_{2m}$，写
$$
  L_0=[g_1,\ldots,g_{2m}],\qquad
        D=\prod_{i=1}^{2m}g_i,\qquad
  V=j\sum_i \epsilon_i L_0/g_i,\qquad
       \epsilon_i=\begin{cases}1&i\le m,\\-1&i>m.\end{cases}
$$
由于 $\sigma-4f\ge.008775$，有 $L_0\le D\ll G^{2m}< S$。按模 $L_0$ 的类作 Poisson，仅余零频，倒数又置换单位类，所以
$$
     \sum_{(r,L_0)=1}w(r/S)\mathrm e_{L_0}(V\bar r)
           =\frac S{L_0}\widehat w(0)\,c_{L_0}(V),                 \tag{4}
$$
$c_d$ 为 Ramanujan 和。用带限大权是为了在取各组绝对值前消去不完整尾段。

把 $D$ 分成三部分 $D=u v w_0$。$u$ 为其中只出现一次且不整除 $j$ 的素数之积，$v$ 为只出现一次且整除 $j$ 的素数之积，$w_0$ 为余下的强幂数。对 $p\mid u$，仅一个 $L_0/g_i$ 不被 $p$ 整除，故 $p\nmid V$。于是
$$
              |c_{L_0}(V)|/L_0\le (L_0,V)/L_0\le 1/u.
$$
这一步也包括 $V=0$，此时 $u=1$。以 $X\ll G^{2m}$ 为 $D$ 的统一上界，任一 $D$ 的有序分解数至多除数级。$v\mid |j|$，由 [549 第 2 节](549-the-twentieth-moment-of-the-reciprocal-centers.md) 的强幂数计数，
$$
     \sum_{g_1,\ldots,g_{2m}}\frac1u
        \lesssim \sum_{v\mid |j|}\sum_{u\le X/v}
                       \frac1u\sqrt{\frac{X}{u v}}
        \lesssim G^m.
$$
乘回 $S G^{-2m}$ 即为 (1)。若 $j=0$，$v$ 的选择不能以除数界支付，这正是非零频率的作用。(2) 用有限和 Hölder，(3) 用 (2) 的 $m=2$。

## 3. 与另一列合用

设 $\mathcal L$ 是一张有限标签表，$\ell\in\mathcal L$ 上有复数列 $\beta_\ell(k)$，$0<|k|\le A^{O(1)}$。令 $B_2=\sum_{\ell,k}|\beta_\ell(k)|^2$。对 $\kappa\mid r$，下标 $\kappa\bullet$ 只保留该整数的倍数，$U(r)$ 限在 $|j|\asymp J$。则
$$
 \boxed{\displaystyle
 \sum_{r,\ell}\max_{\kappa\mid r}
       \sqrt\kappa\,\|U_{\kappa\bullet}(r)\|_2\,
                              \|\beta_{\ell,\kappa\bullet}\|_2
             \lesssim S\sqrt{J/G}\sqrt{\#\mathcal L\cdot B_2}.}       \tag{5}
$$
只需 $m=1$。$\kappa=1$ 由 (2) 和 Cauchy。$\kappa=r$ 时平凡界给
$\sqrt r\|U_{r\bullet}(r)\|_2\ll\sqrt J$，因为非空时 $J\gg r$。非零的 $k$ 只被除数级个 $r$ 整除，故此部分至多 $\lesssim\sqrt{J S\,\#\mathcal L\cdot B_2}$，比右端少 $\sqrt{S/G}$。若只取 $R$ 枚外素数，(5) 右边首因子 $S$ 可换成 $R^{3/4}S^{1/4}+\sqrt{G R}$，空集另计为零。

(5) 允许求和后只取 $(r,\ell)$ 的任意子集。若每个 $\ell$ 用自己的 $a_{g,j}$，第一部分逐 $\ell$ 用 (2) 后合计，第二部分只用了逐项上界，故仍成立。若该系数还依赖 $r$，平均中的 (4) 无法直接使用。

[复验](check_552.py) 比较 10 个完整平均与 6,660 组 Ramanujan 项，其中 3,136 组 $u>1$。[AveragingTheInverseOverTheOuterPrime.lean](AveragingTheInverseOverTheOuterPrime.lean) 核 8 条局部算术和归一化。运行 `python -B -X utf8 collab/codex/check_552.py`。带限放大、除数计数和谱应用未形式化。
