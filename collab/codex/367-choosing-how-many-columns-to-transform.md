# 根据缩放后的长度决定变换几列

## 1. 一个带公因子的层平均

取 [365 式 (1)](365-additive-frequencies-with-a-character.md) 的两列 $a_{1,n},a_{2,n}$，共用 $v,R,X=vR$。其余数据可不同，加下标 $i=1,2$。特别记长度 $T_i$，特征模 $w_i$，$\beta_i=(v,w_i)$，$0<\zeta_i\le1$。假设
$$
            X R\lesssim T_i\lesssim T_*,\qquad
                      T_i w_i\zeta_i\lesssim T_* .                  \tag{1}
$$
$L$ 为正整数，$Y_2,V\gtrsim1$。对 $h\ge1$ 记
$$
 c_{h,n}=\sum_{jm=n}a_{1,h j}a_{2,h m},\qquad
             A_{i,h}^2=\sum_m|a_{i,h m}|^2 .
$$
同一列 $c_{h,n}$ 对各层共用。用 [364](364-a-level-switch-between-two-spectral-bands.md) 的谱平方和。则
$$
 \boxed{\begin{aligned}
 &\left(\sum_{h\ge1}
   \left[V^{-2}\sum_{y\asymp Y_2}\mathcal S_V(Ly,c_h)\right]^{1/2}
       \right)^2\\
 &\qquad\lesssim \beta_1\beta_2
       \left[Y_2+\frac{X^2 T_*^2}{V L Y_2}
          +\frac{(X R)^2+X T_*+T_*^2/R^2}{V L}\right].
 \end{aligned}}                                                       \tag{2}
$$
在应用中需要的是整个括号为 $O(Y_2)$ 乘允许的损失。特别是第二项只含两份 $T_*$。只变换一列会在 $I_2\gg v C_2 V_2^2$ 时多付一次长度，下面在这一范围把两列都变换。

由 365 式 (2) 及除数界，
$$
 \sum_h A_{i,h}^2\lesssim\beta_i,\qquad
                       \|c_h\|_2\lesssim A_{1,h} A_{2,h} .
$$
所以 364 式 (2) 的第一项对 $h$ 作范数和即给此处 $Y_2$ 项。其余各项需要估计
$$
  \mathcal S_{V_2}(P_2,c_{h,n}n^{i\xi}),\qquad
   P_2=L k_2,\qquad k_2\asymp\frac{T_1 T_2}{h^2 L Y_2 Z_2}.           \tag{3}
$$
$|\xi|$ 可控制在任意预定的小幂内，模式 $n^{i\xi}$ 分给两列，$h$ 的相应相位为标量。

## 2. 旧形式的系数和两个长度

在 (3) 用 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)。记
$$
        C_2\mid P_2,\quad D=P_2/C_2,\quad d_i\mid D,\quad
                    Z_0\le 1/D .
$$
$d_i$ 对应该文的 $b_i$，$Z_0$ 已含旧形式的局部 Hecke 费用。$a$ 是该文的 Möbius 公因子。写
$$
 H_i=h d_i a,\quad I_i=T_i/H_i,\qquad
 \mathcal J_{i,\pi}=\sqrt{H_i}\sum_m a_{i,H_i m}\lambda_\pi(m)
                 =\mathcal P_{i,\pi}+\mathcal V_{i,\pi}.
$$
只取非空时 $I_i\gtrsim1$。将 285 式 (6) 中的 $D_1/D$、局部标量的 $k^{2\theta}$ 及两列的 $1/H_i$ 合在一起，每个 $a$ 的本原谱平方和以
$$
      \frac{Z_0}{h^2 a^2}\sum_{\pi\ {\rm prim.}\ C_2}^{V_2}
                             w_\pi|\mathcal J_{1,\pi}\mathcal J_{2,\pi}|^2
                                                                    \tag{4}
$$
控制。固定层的离散选择只费除数幂，$a$ 要在二范数上合计，后面保留相应因子。

两列变换余项的谱参数依赖按 [342 第 4 节](342-one-original-column-and-one-transformed-column.md) 冻结。为明确费用，把实谱参数分成 $O(V_2)$ 个单位区间，对各区间用微积分基本定理及 Cauchy 将取值改成固定参数和一次导数的积分。例外谱参数在一个固定紧段，全纯谱逐权合计。对固定参数的系数用 285 式 (5) 的本原乘积大筛。该筛对两条长 $M_1',M_2'$ 的列给出 $V_2^2+M_1'M_2'/C_2$ 乘两列平方范数之积。按 365 的变换次序，表示相关的标量已按界提出，保留的 $\lambda_\pi$ 是原本原系数。两列共用谱参数，所以只多乘**一个** $V_2$。

## 3. 不含极点的两种用法

**两个 $I_i$ 均大于 $v C_2 V_2^2$。** 展开 (4) 中两列。对 $\mathcal V_1\mathcal V_2$，365 式 (3) 给出
$$
      E_{i,T_i'}\lesssim\beta_i X,\qquad
                      T_i'E_{i,T_i'}\lesssim\beta_i X R .
$$
这是利用 $X^2/v=XR$ 的位置。由第 2 节及 $Z_0/C_2\le1/P_2$，本项至多
$$
 \lesssim\frac{V_2^3\beta_1\beta_2}{h^2 a^2}
                   \left(X^2+\frac{(X R)^2}{P_2 V_2^2}\right).       \tag{5}
$$

**有一个 $I_i$ 不超过 $v C_2 V_2^2$。** 重新编号使 $I_2\le I_1$。用
$$
 \mathcal J_1\mathcal J_2=\mathcal V_1\mathcal J_2+
             \mathcal P_1\mathcal V_2+\mathcal P_1\mathcal P_2 .
$$
第一项只需对 $I_1$ 列作变换，第二列保留任意系数。记 $B_a^2=\sum_m|a_{2,h d_2 a m}|^2$。把 $\sqrt{H_2}$ 留在外面，按 365 式 (3)，本项的平方费用至多
$$
 \begin{aligned}
 &\lesssim V_2^3\beta_1\frac{Z_0 d_2}{h a}B_a^2
      \left[X+\frac{X R I_2}{C_2 V_2^2}+X^2\frac{I_2}{I_1}\right]\\
 &\lesssim\frac{V_2^3\beta_1 X^2}{h a}B_a^2 .                        \tag{6}
 \end{aligned}
$$
最后一步同时用了 $I_2\le v C_2 V_2^2$ 和 $I_2\le I_1$。固定 $h,d_2$，有
$$
       \sum_a B_a/\sqrt a\lesssim(\sum_a B_a^2)^{1/2}
                       \lesssim A_{2,h}.
$$
第一步 Cauchy 另付调和和，第二步数除数。若第二条原始列较长而缩放后较短，同一估计仍成立，比较顺序必须放在取出 $d_i$ 之后。

## 4. 极点项

沿用第 3 节的两种展开。凡有 $\mathcal P_i$，必有 $C_2=d^2$。先取 $\mathcal P_1\mathcal V_2$。对第一列按 [366 式 (2)](366-normalizing-a-pole-before-summing-characters.md) 连同谱权在固定参数下合计特征，第二列只用 365 式 (8) 的逐表示界。连续参数的积分长度为 $O(V_2)$，此处不再冻结参数。因为 $Z_0/d^2\le1/P_2$，本项至多
$$
 \begin{aligned}
   &\lesssim\frac{V_2\zeta_1 w_1 I_1\beta_2}{P_2 R h^2 a^2}
                 \left(XR+\frac{X^2 d^2 V_2^2}{I_2}\right)\\
   &\lesssim\beta_2\left(\frac{V_2 X T_*}{P_2 h^3 a^3}
                +\frac{V_2^3 X^2 T_*}{R T_2 h^2 a^2}\right).
 \end{aligned}                                                       \tag{7}
$$
使用 (1) 和 $d^2 d_2\le P_2$。需要 $\mathcal V_1\mathcal P_2$ 时将两列互换。若同时取两份极点，直接用 366 式 (2) 第二行，得到
$$
              \lesssim\frac{V_2 T_*^2}{P_2 R^2 h^4 a^4}.           \tag{8}
$$
这两式含 $d=1$ 的双平凡来源。无论 $V_2$ 多低，都可直接合计。

## 5. 转回原谱带

(5)、(7)、(8) 在二范数上合计 $a$ 只多调和和，(6) 已在第 3 节给出合计方式。各层的本原除数选择可以不同，因为以上估计在合计 $a$ 后不含这些除数。现用
$$
 \sum_{k_2}1\lesssim\frac{T_1T_2}{h^2 L Y_2 Z_2},\qquad
              \sum_{k_2} P_2^{-1}\lesssim 1/L
$$
在 (3) 上计数。$k_2$ 区间无正整数时该块为零。由 364 式 (7)，带 $V_2^3$ 而不含 $1/P_2$ 的项用第一条核合计，带 $V_2/P_2$ 的项用第二条。

* (5) 在固定 $h$ 下，合计后给
  $$
       \lesssim\frac{\beta_1\beta_2}{V L}
       \left(\frac{X^2 T_*^2}{h^4 Y_2}+\frac{(X R)^2}{h^2}\right).
  $$
* (6) 及其交换式给
  $$
       \lesssim\frac{X^2 T_*^2}{V L Y_2 h^3}
                    (\beta_1 A_{2,h}^2+\beta_2 A_{1,h}^2) .
  $$
* (7) 第二项中的 $1/T_2$ 由层数中的 $T_2$ 消除，(7)、(8) 及交换式合计至多
  $$
        \lesssim\frac{\beta_1\beta_2}{V L}
        \left(\frac{X T_*}{h^3}+
              \frac{X^2 T_*^2}{R h^4 Y_2}+
              \frac{T_*^2}{R^2 h^4}\right).
  $$

逐式取平方根对 $h$ 合计。各 $h$ 均在固定幂内，最坏只需调和和。恢复第 1 节的截断项即证 (2)。本篇的结论允许在 $h$ 的范数和中删去任意部分，亦允许在每个 $h$ 对各个旧层先删去一部分非负谱权。尚需证明的是 362 的两条长列确实能在共用的层族上使用此式。
