# 第二次换层时只变换一列，保持第一次的公因子

## 1. 保留平均的两列

沿用 [392 第 2 节](392-keeping-the-first-common-divisor-on-a-subsequence.md) 的两列 $A_{i,u,n}$，$i=1,2$。共用 $v,R,X=vR,U$，$1\lesssim U\lesssim R$，其余参数分别加下标 $i$，特别是 $T_i$、$w_i$、$G_i$、$\beta_i=(v,w_i)$ 和 $\zeta_i$。要求
$$
      XR\lesssim T_i\lesssim T_*,
       \qquad \zeta_i w_i G_i T_i\lesssim T_* .                       \tag{1}
$$
取 $|\xi_u|\lesssim1$，对整数 $h\ge1$ 记
$$
      c_{h,n}=\frac1U\sum_{u\asymp U}\xi_u
                    \sum_{jm=n} A_{1,u,h j} A_{2,u,h m}.
$$
在 [364 式 (2)](364-a-level-switch-between-two-spectral-bands.md) 的记号下，令 $L$ 为正整数，$Y_2,V\gtrsim1$，所有层共用 $c_h$。以下证明
$$
 \boxed{\begin{aligned}
 &\left(\sum_h
     \left[V^{-2}\sum_{y\asymp Y_2}\mathcal S_V(Ly,c_h)\right]^{1/2}
              \right)^2\\
 &\qquad\lesssim\beta_1\beta_2
       \left[Y_2+\frac{X^2 T_*^2}{U V L Y_2}
         +\frac{(XR)^2+XR T_*/U+T_*^2/R^2}{V L}\right].
 \end{aligned}}                                                       \tag{2}
$$
同 [367 式 (2)](367-choosing-how-many-columns-to-transform.md) 相比，第二项省了 $U$，末项中的 $X T_*$ 变为 $X R T_*/U$。必须同时计回两处变化。

对每个 $u$ 先用 392 式 (4) 和除数界得到
$$
            \sum_h\sum_m|A_{i,u,hm}|^2\lesssim\beta_i .
$$
因而逐乘积按除数界，随后对 $h$ 用 Cauchy，最后在 $u$ 上取平均，得 $\sum_h\|c_h\|_2\lesssim\sqrt{\beta_1\beta_2}$。这处理了 364 式 (2) 的 $Y_2$ 项。其余部分固定 $h$，相对于 $c_h$ 取
$$
   N\asymp T_1 T_2/h^2,\qquad
   k_2\asymp\frac{T_1 T_2}{h^2 L Y_2 Z_2},\qquad P_2=L k_2.           \tag{3}
$$
$N$ 可差固定倍数。若分成固定个乘积尺度，采用光滑帽和 Mellin 分离。364 中的 $n^{i\xi}$ 也分给两列，导数损失在允许的任意小幂内，不影响 (2)。

## 2. 第二次展开后的长短

在 $\mathcal S_{V_2}(P_2,\cdot)$ 上照 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 固定本原层 $C_2$、$D_2=P_2/C_2$ 和 $d_i\mid D_2$。$a$ 为这一次 Möbius 反演的公因子。$a$ 与第一次的 $u$ 区分。记
$$
 H_i=h d_i a,\quad I_i=T_i/H_i,\qquad
 \mathcal J_{i,u,\pi}=\sqrt{H_i}\sum_m A_{i,u,H_i m}\lambda_\pi(m).
$$
仅取两列都有支撑的情形。固定 $a$，所需上界为
$$
    \frac{Z_0}{h^2 a^2}
       \sum_{\pi\ {\rm prim.}\ C_2}^{V_2}w_\pi
            \left|\frac1U\sum_{u\asymp U}
                 \xi_u\mathcal J_{1,u,\pi}\mathcal J_{2,u,\pi}\right|^2,
             \qquad Z_0\le1/D_2 .                                    \tag{4}
$$
这是 367 式 (4) 在使用三角不等式以前的形式。旧空间系数及 $\lambda_\pi(k)$ 在 $Z_0$ 中，来自层与旧缩放，均不依赖 $u$。$a$ 的系数及 $(a,C_2 D)=1$ 等限制均与 $u$ 无关，可在谱二范数上合计 $a$。其余固定层的离散选择只费除数幂。依 $I_1\ge I_2$ 重排两列，$h,a$ 在两个长度中是共同除数。

* 若 $I_1<XR$，两列都不变换。
* 若 $I_1\ge XR$，只变换第一列，写为 $\mathcal P_{1,u,\pi}+\mathcal V_{1,u,\pi}$，第二列仍保留。极点项另在第 5 节处理。

对长列按 [365 式 (3)](365-additive-frequencies-with-a-character.md) 使用对偶块 $T'$，有
$$
       E_{1,T'}\lesssim\beta_1 X,\qquad
       T'E_{1,T'}\lesssim\beta_1(XR+X^2 C_2 V_2^2/I_1).              \tag{5}
$$
此处 $E_{1,T'}$ 是对每个 $u$ 成立的平方和界，包含特征合计及一次谱参数导数。关于共同矩阵的用法如下。

1. 固定 $u$ 时，$g\mid D_1 u$ 只有除数种可能，$D_1$ 在这里是 392 式 (2) 的第一列乘子。在各 $u$ 内分别将这些 $g$ 按序编号，缺项补零，固定序号再作 365 的变换。$g$ 的值可以随 $u$ 变化。365 由不同 $r$ 给出不同分母的步骤只在各个 $u$ 内使用。
2. 先固定 365 第 2–3 节的 $t\mid w_1,\ \delta\mid H_1$，部分素数幂的乘积 $q\mid C_2$、正合因子 $c_0\mid C_2$，以及扭转层、删 Euler 指标、取出指标。这些标签只有除数级选择。扭转所用的特征模 $q$ 已固定，沿 365 式 (5) 先做有限正交。每个特征下的 Fricke 及本原局部标量对固定表示和上述标签共用，分母变化产生的单位乘子放入各个 $u$ 的权。故可在 $u$ 和以外提出表示相关的标量。保留原本原系数 $\lambda_\pi(n')$，没有按 $u$ 改变所取的谱基。
3. 在谱二范数上对特征用三角不等式和 Cauchy，平方费用为至多 $q$ 乘各特征的平方和，已计入 (5)。在此之前逐特征对 $u$ 用 392 式 (8)，它只要求第一列对 $u$ 取平方和。于是 (5) 的归一化及特征费用各用一次。一次导数的处理同理。

按 367 第 2 节对参数分成 $O(V_2)$ 个单位区间，再用基本定理和 Cauchy；实谱冻结值和一次导数分别估计，全纯谱逐权估计。只多一次 $V_2$。两列都不变换时也可多给同一因子。接下来对 [330 式 (1)](330-a-matrix-form-of-the-spectral-sieve.md) 的常数项和长度项分别核算。

## 3. 常数项和两条短列

令
$$
    B_{u,a}^2=\sum_m |A_{2,u,h d_2 a m}|^2,\qquad
                       B_a^2=U^{-1}\sum_{u\asymp U} B_{u,a}^2.
$$
固定 $d_2,h$，$\sum_a B_a^2\lesssim\beta_2$，由第 1 节的除数计数。330 中 $L(\mathcal M)$ 是各公共倍数子矩阵的平方范数开方之和。对秩一张量该量至多为两个向量的二范数之积乘除数级损失，故常数项可以对 $u$ 作三角不等式。第一列若已变换，用 (5) 首式，未变换时用 392 式 (4) 的 $\beta_1 R\le\beta_1 X$。第二列的平方范数为 $H_2 B_{u,a}^2$。在 (4) 中合计后，常数项至多
$$
           \lesssim\frac{V_2^3 Z_0 d_2\beta_1 X}{h a} B_a^2.
$$
$Z_0 d_2\le1$。在二范数上用 $\sum_a B_a/\sqrt a\lesssim\sqrt{\beta_2}$，得到常数项合计 $a$ 后的平方上界
$$
                      \lesssim V_2^3 \beta_1\beta_2 X/h.             \tag{6}
$$

若 $I_2\le I_1<XR$，用 392 式 (4) 中 $1+XR/I_i$ 估计两个向量，按 $u$ 作三角不等式。长度项乘两列平方范数时，$I_i(1+XR/I_i)\le 2XR$，故 (4) 中此项至多
$$
          \lesssim\frac{V_2\beta_1\beta_2(XR)^2}{P_2 h^2 a^2},        \tag{7}
$$
其中 $Z_0/C_2\le1/P_2$。这里保留了两个原始 $I_i$，未以 $T_i$ 替换。

## 4. 较长的一列

现在 $I_1\ge\max(XR,I_2)$。置
$$
                 \Delta_2=\min(1,\zeta_2 G_2 w_2/U).
$$
在 330 的长度项中，对第一列变换后的二进块和第二列原来取的 $H_2$ 倍数，用 392 式 (8)。长度为 $T',I_2$，矩阵的平方范数由 (5) 控制第一列。连同 (4) 及冻结费用，所得长度项至多
$$
 \frac{V_2 Z_0\beta_1\beta_2}{h^2 a^2 C_2}
          \Delta_2 (XR+X^2 C_2 V_2^2/I_1)(I_2+XR)                    \tag{8}
$$
乘允许损失。$I_2$ 可以比 $XR$ 小。用
$$
        I_2+XR\le2 I_1,\qquad
        \Delta_2 I_2\le\frac{T_*}{h a d_2 U},\qquad
        \Delta_2\le\frac{T_*}{U T_2},
$$
及 $\Delta_2\le1$，把 (8) 分成两项
$$
 \boxed{\displaystyle
 \lesssim\frac{\beta_1\beta_2}{h^2 a^2}
  \left[\frac{V_2}{P_2}\left((XR)^2+\frac{XR T_*}{U}\right)
           +\frac{V_2^3 X^2 T_*}{U T_2}\right].}                      \tag{9}
$$
第一项有 $1/P_2$，第二项在计层数时会消去 $T_2$。全程只在第一列较长时使用其变换。若对 $u$ 先逐项取模，第二项里的 $U$ 分母就会丢失。

## 5. 极点及合计

只变换一列时，极点部分为 $\mathcal P_1\mathcal J_2$。这部分可以在 $u$ 上用三角不等式，再按 [366 式 (2)](366-normalizing-a-pole-before-summing-characters.md) 及 367 式 (7)–(8) 将第二列分为余项和极点。条件 (1) 保证 $\zeta_i w_i T_i\lesssim T_*$；每个 $u$ 的不同 $g$ 可在该 $u$ 内分开。加权极点的上界，包括平方本原层和双平凡来源，为
$$
 \lesssim \beta_1\beta_2\left(
 \frac{V_2 X T_*}{P_2 h^3 a^3}
   +\frac{V_2^3 X^2 T_*}{R T_2 h^2 a^2}
   +\frac{V_2 T_*^2}{P_2 R^2 h^4 a^4}\right).                       \tag{10}
$$
(10) 只在极点项中使用两次变换。中项已在 (9) 内，因 $U\lesssim R$。

对 (7)、(9)、(10) 在二范数中合计 $a$，至多损失调和和。不同层的 $d_i$ 可以导致两列重排方向不同，先取两个方向的上界之和。用 (3) 数 $k_2$，有
$$
     \sum_{k_2}1\lesssim\frac{T_1 T_2}{h^2 L Y_2 Z_2},\qquad
                        \sum_{k_2}\frac1{P_2}\lesssim 1/L .
$$
对 $V_2^3$ 和 $V_2/P_2$ 分别按 364 式 (7) 第一条和第二条核合计。固定 $h$，除去 $\beta_1\beta_2/(V L)$ 后得到
$$
  \lesssim
    \frac{X T_*^2}{h^3 Y_2}
     +\frac{X^2 T_*^2}{U h^4 Y_2}
     +\frac{(XR)^2+XR T_*/U}{h^2}
     +\frac{X T_*}{h^3}+\frac{T_*^2}{R^2 h^4}.
$$
第一项来自 (6)。其余各项按 (7)–(10) 代入，特别用了 $T_1T_2/T_2\lesssim T_*$。取平方根后对 $h$ 合计，$U\lesssim R\le X$，再加上第 1 节的 $Y_2$ 项，即得 (2)。这里 $h$ 可限制于任意子集，也可在每个 $h$ 先删去任意部分非负谱权。
