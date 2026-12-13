# 右侧各整数列共用一个短除数截点

## 1. 整数列及其系数

取 [446 第 1 节](446-six-remaining-right-factorizations-in-two-boxes.md) 的两盒、左右区间、对数权、互素于 $A$ 的要求以及
$D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(be,n)=1}/\varphi(be)$。
$A$ 仍逐个取充分大偶数，$L=\log(2A)$。也可将 $Z,T$ **各自**取成一枚或两枚左素数的积，拆成两枚时每枚 $>A^{.1336}$，用独立的区间标签，组指数仍属于相应闭盒。$X,Y$ 是原来的单素数。

保留 446 的区间编号。对字串 $w=(i_1,\ldots,i_r)$ 定义 $\mathcal R_w$。将 $\mathcal T$ 的整个右素数与 $\mu(e)$ 换成下列**带位置的整数列**及其权
$$
 \begin{gathered}
 b=B_1\cdots B_r,\quad B_a=d_a k_a,\qquad e=j i,\qquad
       10^5\log_A B_a\in I_{i_a},\\
 j d_1\cdots d_r\le A^\omega,\qquad
             (\mu*\mu)(j)\prod_{a=1}^r\mu(d_a).                     \tag{1}
 \end{gathered}
$$
$\omega=.003,.006$ 分别对应 I 和 II。$I_{i_a}$ 是 446 表中的闭区间。均取正整数，$b,e$ 的原整数区间、$(be,A)=1$、$\log b$ 和中心差保留。同号槽不排序，可相等。$k_a,i$ 没有素数、粗糙、平方自由或彼此互素要求。

在 [446](446-six-remaining-right-factorizations-in-two-boxes.md) 的书面解析输入下，对每个固定 $J>0$ 有
$$
 \boxed{\begin{aligned}
 {\rm I}:\quad \mathcal T
      &=\mathcal R_{56}-2\mathcal R_{036}-\mathcal R_{445}
                      +O_J(A L^{-J}),\\
 {\rm II}:\quad \mathcal T
      &=\mathcal R_{45}-2\mathcal R_{135}+\mathcal R_{1115}
                      +O_J(A L^{-J}).
 \end{aligned}}                                                     \tag{2}
$$
因截点是共用的，全部自由整数的乘积 $i\prod k_a$ 的指数至少为 $.5594$ 或 $.5564$，不随列数再减小。要得到两盒的估计，仍须控制 (2) 的有符号组合。

## 2. 先在 $e$ 上换权

使用 446 第 2 节的 $YT$、标记 $Y$，所需的右内列为任意
$d\mid e$，$\omega\le\log_A d\le\eta/2$。这是该节已核过的区间的子区间。按 [418 式 (7)–(8)](418-direct-choices-and-divisor-windows-for-four-primes.md) 的证明，先将 $\mu(e)$ 换成
$$
        -\beta_\omega(e)=-\sum_{j\mid e,\ j\le A^\omega}(\mu*\mu)(j).
$$
这里右端仍为真素数 $b$。若 $T$ 有两枚，短积 $YT$ 共有三枚，[417](417-a-marked-prime-in-any-short-product.md) 允许，未选的左列只需除数包络。后面所用的所有估计都保持此处的负号到最后合并。

接着重复 446 第 2–4 节中对 $b$ 的推导，略过对 $e$ 的限制 (1)，用独立权 $\beta_\omega(e)$。完整权只选 $X,Y$，[408 第 6 节](408-cofactor-switch-at-small-t.md) 与 [295](295-two-cusp-product.md) 的其余左权为固定除数包络。446 第 3 节表中每个标记仍取 $X$ 或 $Y$，任何一个短积至多三枚，末行取 $T$ 的一枚或两枚。该行用 [398 式 (3)](398-three-criteria-for-a-split-of-the-right-prime.md) 时 $s_0=D$ 的平方自由性来自 $b$，$r_0=e$ 的小公因子由 [389 第 2 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 按重数取出，无需 $e$ 平方自由。右权截断在首次平方前按除数矩完成。这样 $Z,T$ 同时拆开时也不需要对任意六枚素数另作推断。

令 $P_w$ 为 446 中按严格升序的真素数形状和，$e$ 上改用 **正号定义的** $\beta_\omega$，没有该文 (1)。于是
$$
              {\rm I}:\ P_{56}-P_{036}-P_{445},\qquad
              {\rm II}:\ P_{45}-P_{135}+P_{1115}                    \tag{3}
$$
分别等于原和至任意对数精度。两处的首项都带正号。

## 3. 不加粗糙条件的联合截断

先将 (1) 中的截断拆成 $j\le A^\omega$ 和 $\prod d_a\le A^\omega$，称得到的和为 $R_w^*$。给定 $B_1,\ldots,B_r$，令 $u$ 为这些槽中所有不超过 $A^\omega$ 的素因子之积，带重数。

若 $u\le A^\omega$，合格的每个 $d_a$ 只取本槽小素因子，反过来任意选择各槽这些素因子的平方自由子积都会通过联合截断。因此
$$
 \sum_{\substack{d_a\mid B_a\\\prod d_a\le A^\omega}}
                \prod_a\mu(d_a)=\mathbf1_{u=1}.                     \tag{4}
$$
同一小素数在两个槽中分别出现时按两个位置计算。

若 $u>A^\omega$，在原有 $d_1,k_1,\ldots,d_r,k_r$ 槽的固定次序内各将小素因子升序排列，选首个超过 $A^\omega$ 的前缀 $D$，则
$A^\omega<D\le A^{2\omega}$。用 446 第 3 节表的首行，取 $l=be/D$，右内列 $D$。这条 417 估计允许两列有公因子。具体地，只需指定首达所在的槽。在其前的槽取出全部小素因子，在其后的槽均不取，切开的槽中比较前段最大与后段最小素因子。$k_a$ 槽可以相等，$d_a$ 槽要求严格，$\mu(d_a)$ 分别取两段的乘积。首达前后的两个乘积比较、所有 $B_a$ 区间、$b$ 区间及 $\prod d_a$ 截断都由 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 在两个右列间精确分离。切开处同一素数的相同副本没有选择重数。每个右列仅有固定数量的整数因子，故权的包络符合 417。首达行的总费用为 $O_J(A L^{-J})$。这里无需先证明小素数平方的密度可忽略。

由 (4)，现在每枚素因子都超过 $A^\omega$，可按 389 第 1 节去掉 $p^2\mid b$，按 446 第 3 节排除任意子积或其补积命中表的行。给每枚素数标上所属的 $B_a$ 槽号后，跨列比较仍为固定个。每槽指数至多 $.30280$，故任一单素因子的指数 $<\pi-\kappa$，并且 $b$ 至少有两枚素因子。446 第 4 节的合并推导完全适用。该处的截断符号只用于 (3)，没有施加到 $R_w^*$。

## 4. 从有序槽计数再并入 $j$

以下向量以 I 的 $(56,036,445)$ 和 II 的 $(45,135,1115)$ 为序。就未命中表的每组互异素数，数将它们放入各个带位置的整数槽的办法，得到
$$
  R_{\rm I}^*=
  \begin{pmatrix}1&1&1\\0&1&0\\0&0&2\end{pmatrix}P_{\rm I},
      \qquad
  R_{\rm II}^*=
  \begin{pmatrix}1&1&1\\0&1&3\\0&0&6\end{pmatrix}P_{\rm II}.          \tag{5}
$$
在这些等式里也可把已估去的子集条件分别还原，两端各有任意对数精度的误差。

确实，I 中只能把 0 和 3 合成 5、两枚 4 合成 6。前者的和在 $[19290,20210]$，且不能命中表，后者为总和减去 5。II 中 1 和 3 合成 4，三枚 1 的总和也只能是 4。两枚 1 之和在 $[13420,15460]$ 内，避开表后在 3 内。因此 $1115$ 放入 $135$ 有三种单枚的选择，放入 $1115$ 有六个排列。I 的 $445$ 放入 $445$ 也须计两个排列。其他可能由组数及不交的编号区间直接排除，例如 I 的 $036$ 中 6 不能与别的素数合出 5 或 6。将 (5) 分别左乘 $(1,-2,-1)$ 和 $(1,-2,1)$，正好得到 (3) 的系数。

最后 $R_w^*-\mathcal R_w$ 只在
$$
             A^\omega<j\prod d_a\le A^{2\omega}
$$
上有项。把 $j\prod d_a$ 整个选为 417 的右内列，$l=i\prod k_a$，左取 $YT$、标记 $Y$。这次前缀可跨越 $b,e$，但 $f=y+t-q+\log_A(j\prod d_a)$ 落在 446 第 2 节已核对的范围内。按 306 第 4 节将 $ji$、$d_a k_a$ 等所有比较分离。权 $(\mu*\mu)(j)$ 有固定除数包络，$l$ 与内列不必互素。由此得到 (2)。

## 5. 核查范围

[OrderedWeightInversion.lean](OrderedWeightInversion.lean) 的六条局部定理中，`ow_joint_cancel` 将带位置的 (4) 在非空情形归为有限集乘积，另核对前缀、两条线性恒等式及两个区间比较。[程序](check_447.py) 枚举各形状的有序放法，复得 (5) 和 (2) 的系数，另作 44,310 次截断消去与 87,507 次首达核对。锁定 Lean 4.36.0 的公理依赖仅含 `propext`、`Quot.sound`、`Classical.choice`。这些检查不包含解析误差。
