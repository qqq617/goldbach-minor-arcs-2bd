# 在换层前后都合计第一枚素数

## 1. 目标

用 [286](286-averaging-over-one-prime-of-the-level.md) 的归一化与光滑性，设 $A^{c_0}\le S$，诸尺度在 $A$ 的固定幂内，$1\lesssim R\lesssim S,\ 1\lesssim J\lesssim S,\ S\lesssim T\lesssim S^2$。$\lesssim$ 允许任意预定的 $A^\epsilon$。置
$$
 \Pi_R=1+R/S^{3/4},\quad
 C_s(m)=\sum_{0<|r|\lesssim R} u_{s,r}\,\mathrm e_s(w_s m\bar r),\quad
       s\nmid r,\quad |u_{s,r}|\le1,\quad (w_s,s)=1.
$$
$s,t\sim S$ 是不同素数，$C_s$ 对 $t$ 共用。$F,G$ 在固定正紧区间光滑，导数至多固定对数幂，谱高 $V_0$ 可取充分小的固定幂。沿用 286 的层外本征基和 Maaß 谱。证明
$$
 \boxed{\displaystyle
 \sum_{s,t}\sum_g^{V_0}\frac{1}{J T R}
    \left|\sum_{(j,st)=1} F(j/J)\lambda_g(j)
          \sum_m G(m/T) C_s(m) R_g^{(st)}(m)\right|^2
     \lesssim S^2\Pi_R\big(1+T^{9/8}/S^2\big).}                      \tag{1}
$$
允许按层将 $R_g$ 换成 $R_{g|W}$，$W$ 为 Atkin–Lehner 算子。允许任意删去 $(s,t)$ 对。允许 $F,G$ 随 $s$ 变化，先在共同尺度上做 Fourier 分离。式 (1) 需要对 $s$ 求和。和 286 的 $S^{1/4} T$ 相比，$T<S^2$ 时这里用 $T^{1/8} T$，且 $R$ 取值更宽。新增输入为 [299 式 (7)](299-sixth-moment-including-weight-two.md)；其余依赖 [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 与 286。这是书面估计。

## 2. 从原层到 $s l$

按 286 第 2 节先展开层外 Hecke 乘积，再形式地补入 $(j,st)>1$ 的项。完整加性正交仍给 $\sum_{m\sim T}|C_s(m)|^2\lesssim TR$，即使 $R$ 为 $S$ 乘一个允许的小幂，任一逆元的重数也只花该小幂。补入项及 $d\ge\sqrt{JT}/S$ 的 Hecke 公除数部分共花 $\lesssim S^2$。对每个较小的 $d$，置
$$
        X=J/d,\quad Y=T/d,\quad N=XY,\quad Q_0=N/S^2>1;
 \qquad 1\lesssim X\lesssim S,\quad S\lesssim Y\lesssim S^2.
$$
线性式外有 $1/d$。取 285 式 (2) 的 $c_n$，把单位改为 $w_s d$，$F,G$ 仍为原来的权。定义
$$
       \mathcal B(Y)=S^2/Y+Y^{1/8},\qquad
       \mathcal B_0(Y)=S^2/Y+S^{1/4},\qquad
       \mathcal X=1+S/X .
$$
证明
$$
 \sum_{s,t}\sum_g^{V_0}
          \left|\sum_n c_n R_g^{(s t)}(n)\right|^2
       \lesssim S^2+ S Q_0\mathcal X\Pi_R\mathcal B(Y)               \tag{2}
$$
即可。的确 $Q_0\mathcal X/S\lesssim Y/S^2$，在二范数中用三角不等式合计 $1/d$ 即得 (1)。

按 286 第 3–4 节，固定 $s$，将 $t$ 扩大到整数，交换 $c=s t l$ 中的 $t,l$。用 [Pascadi 命题 E 及引理 H](https://arxiv.org/html/2404.04239#S3.SS3) 与 005c 有限块。截断和两边平凡低位相减的费用为每个 $s$ 至多 $\lesssim S$，只用 $\|c\|_2^2\lesssim1$ 及 $Q_0\lesssim S$。$s\mid l$ 仍按 286 第 5 节每个 $s$ 付 $\lesssim Q_0$。对其余几何块记
$$
 l\asymp L_Z=\frac{N}{s S Z}\asymp Q_0/Z,\quad
 P=s l\asymp P_0=\frac{X Y}{S Z},\quad
           V\ge1,\qquad \Omega=V^2/Z .                              \tag{3}
$$
$V$ 是新层的谱高块。若非空则 $P_0\gg S$。取 Mellin 模式后同 286 第 5 节，$n^{i\xi}$ 分给两个原始槽位。$Z$ 与 285 的 $XY/(S^2 l)$ 在常数倍内。以下以 $V^2 P_0$ 除新层上合计 $s,l$ 及谱后的平方和，把结果称为 $E$。不含 286 式 (3) 的外部 Bessel 权；仍只扣掉低位平凡来源。

## 3. 可逐层使用的估计

采用 285 第 3 节的本原层 $C\mid P,\ D_0=P/C,\ D\mid D_0$，局部展开的 $b_1,b_2,k,k_2,\ B=b_1 b_2=Dk k_2^2$，取出 $a\sim U$。于是
$$
 I=\frac X{b_1 U},\quad T_1=\frac Y{b_2 U},\quad
 Z_1=\frac{D k^{2\theta}}{D_0 B}\le\frac1{D_0},\qquad
 \theta=\frac7{64},\quad U\lesssim S .
$$
空列略去。先在任一 $P$ 上除以 $V^2$。断言对全部块有上界
$$
       \lesssim (1+\Omega+\Omega^{-1})\mathcal X\Pi_R\mathcal B_0(Y). \tag{4}
$$
而在 $Y\ge S^{7/4}$ 时，除去
$$
 Y^{1/8}< U < S^{3/8},\qquad s\nmid b_2 a                            \tag{5}
$$
后，(4) 可用 $\mathcal B(Y)$。核对如下。

* 对 $U\le S^{1/4}$，285 式 (13) 只需多一个 $1+UR/S\lesssim\Pi_R$。这是 285 式 (4) 的分数碰撞因子。$s\nmid b_2$ 时，其余各项总计 $\lesssim \Omega U+S/X+S^{7/32}(1+S/(X\Omega))$。$s\mid b_2$ 时按 285 第 5 节最后一式，$D_0\ge s$，费用 $\lesssim R/D_0+R\Omega U^2/(S D_0^{1-2\theta})\lesssim1+\Omega$。当 $Y\ge S^{7/4}$，$S^{7/32}\le Y^{1/8}$，故 $U\le Y^{1/8}$ 的块可改用 $\mathcal B(Y)$。
* 对 $U\ge S^{1/4}$ 且 $s\nmid b_2a$，285 式 (10) 中不含 $\Omega^{-1}$ 的部分 $\lesssim 1+S^2/Y$。式 (11) 为
$$
         S/U^3+ S^2/(Y U^2)+ R/U^2+ SR/(Y U).
$$
  第一、三项分别至多 $S^{1/4},\,S^{1/4}\Pi_R$，当 $U\ge S^{3/8}$ 时分别至多 $1,\Pi_R$。第二、四项 $\lesssim S^2/Y$。若 $s\mid b_2a$，用 285 第 4 节末尾的 $R(1/D_0+S/(\Omega B U^2))$。$s\mid a$ 时 $U\gg S$。$s\mid b_2$ 时 $B\gg S$，若 $U<S^{3/8}$ 则改用 285 第 5 节的无扭转估计，其证明对 $s\nmid a$ 的这一范围不变。此时 $U^2\le S^{3/4}$ 且 $1-2\theta=25/32$，所以仍然 $\lesssim1+\Omega$。

在 $Y\le S^{7/4}$ 时 $\mathcal B_0(Y)\ll\mathcal B(Y)$。这些核查也说明 (4) 中的 $R$ 没有 285 原来两端的限制。

## 4. 新层上合计短列的六阶矩

仅看 (5) 与 $Y\ge S^{7/4}$。固定 $D_0$ 后才固定 $D,b_1,b_2,k,k_2$，后三者等选择只有 $A^{o(1)}$ 个。**此处 $D_0$ 的总个数不能用一层的除数界**。写 $C_0=P_0/D_0$，取 $C\asymp C_0$。每个 $C$ 由 $s l=C D_0$ 至多产生 $A^{o(1)}$ 个 $(s,l)$。原始表示的权是 $w_\pi$，约定在 $C_0$ 的下端有整数时可将尺度用 1 代替。

在 285 式 (9) 中对 $j/I,m/T_1,a/U$ 作 Fourier 分离。把 $a$ 与 $r$ 同时并入第二列，第一列为共同的 $\sqrt I\,P_\pi(I)$。若 $s$ 或层帽改变，先作相同尺度的 Fourier 分离，取共同模式，绝对总和由光滑性支付。第二列记为 $\sum_m d_m\lambda_\pi(m)$，在每个 $(s,l)$ 和固定模式上由 285 式 (4) 有
$$
        \|d\|_2^2\lesssim (T_1+S)U R(1+UR/S)=:M^2.
$$
此处可保留依赖 $C$ 的 $(a,CD)=1$，因为它仅影响第二列。现在对合计本原层、表示和重数后的测度 $w_\pi/(C_0 V^2)$ 用 Hölder，三个因子依次为
$$
 \left(\int |P_\pi(I)|^6\right)^{1/3},\quad
 \left(\int |M^{-1}\sum_m d_m\lambda_\pi(m)|^2\right)^{1/3},\quad
 \left(\int |M^{-1}\sum_m d_m\lambda_\pi(m)|^4\right)^{1/3}.
$$
第一份用 299 式 (7)，第二、三份用逐层大筛与 285 式 (5)。合回 $C_0/P_0=1/D_0$，利用
$$
             \mathcal R(V,P_0)=(V^2+P_0^{-1/4}V^9)^{1/3},
        \qquad (V^2+C_0^{-1/4}V^9)^{1/3}
              \le D_0^{1/12}\mathcal R(V,P_0),
$$
可得该固定 $D_0$ 在 $E$ 中的费用
$$
 \lesssim D_0^{-11/12}\mathcal R(V,P_0)
 \frac{Z_1}U \left(1+\frac{S b_2 U}{Y}\right)\left(1+\frac{UR}S\right)
 \left(1+\frac{S D_0}{X b_2 U\Omega}\right)^{1/3}
 \left(1+\frac{S D_0 Y}{X b_2^2 U^2\Omega}\right)^{1/3}.               \tag{6}
$$
其中 $I M^2/(XYR)=(1+S/T_1)(1+UR/S)/(B U)$，$C V^2\asymp XY\Omega/(S D_0)$，故 (6) 含了完整第二、四阶长度。

**保留足够的 $D_0$ 衰减。** 由于 $S U/Y\le S^{-3/8}$，用 $Z_1\le1/D_0$。最后两括号的乘积至多
$$
 \lesssim (D_0/b_2)^{2/3}\mathcal X(1+\Omega^{-1})
                 \big(1+(Y/U^2)^{1/3}\big).
$$
乘 $1+S b_2 U/Y$ 并计 $1/D_0$，剩下
$$
        D_0^{-1/3}+S^{-3/8}(b_2/D_0)^{1/3}
            \le D_0^{-1/3}+S^{-3/8}.
$$
只有 $P_0\lesssim S^2/Z$。对 $Z\ge1$，$S^{-3/8}\lesssim D_0^{-3/16}$；对 $Z\le1$，$S^{-3/8}\lesssim D_0^{-3/16}Z^{-3/16}$。故连同 $D_0^{-11/12}$，指数为 $-5/4$ 及 $-53/48$，绝对可和，额外至多 $\max(1,Z^{-3/16})$。令 $B_*=Y^{1/8}$，因 $B_*\le S^{1/4}$ 且 $U\ge B_*$，
$$
 \left(\frac1U+\frac R S\right)(1+(Y/U^2)^{1/3})
    \lesssim\frac{\Pi_R}{B_*}(1+B_*^2)
    \lesssim \Pi_R B_* .
$$
合计 (6) 得
$$
 E_{(5)}\lesssim \max(1,Z^{-3/16})\,
       \mathcal R(V,P_0)(1+\Omega^{-1})\mathcal X\Pi_R\,Y^{1/8}.       \tag{7}
$$

## 5. 还原两层的尺度

外面须乘 $V^2 P_0$ 和 286 式 (3)。当 $Z\le1$，有 $P_0\asymp S Q_0/Z$，$V\ge1$，$\mathcal R\lesssim V^3$。$Z^{10}(1+V)^{-D_1}$ 足以支付 (4) 的改进版及 (7)，低端总计达到 (2)。

当 $Z\ge S^{1/32}$ 时可完全用 (4)。确实 $V^2 Z^{-1}(1+V^2/Z)^{-D_1}(1+\Omega+\Omega^{-1})$ 只花允许的小幂，而 $\mathcal B_0(Y)\lesssim S^{1/32}\mathcal B(Y)$，来自 $\mathcal B(Y)\ge S^{7/32}$。这里层数所带的 $1/Z$ 足够。

最后 $1\le Z\le S^{1/32}$，每个非空块 $P_0\gg S$。有
$$
 P_0^{-1/4}Z^{9/2}\ll S^{-7/64},\qquad
 \mathcal R(V,P_0)\lesssim Z^{1/3}(1+\Omega^{3/2}) .
$$
故 $Z^{-1}$ 再次足够，$\Omega\gg1$ 时按 286 式 (3) 取充分大的 $D_1$。所有块合计给 (2)，并由第 2 节得 (1)。按 286、299 的顺序选取 Mellin、谱高和各 Fourier 频率的截断，分离中要求的导数幂次均固定。此证明没有把任意改变的 $m$ 列放进共同的六阶矩，也没有用原层 $t$ 的同余类密度。

## 6. 复验

[复算](check_300.py) 用整数和有理数核对了 10,942 个旧层分解（其中 232 个 $(D_0,C)$ 有不同来源）及 12,960 组 (6) 的参数，包含 $s\mid D_0$ 的层。[TwoLevelAverages.lean](TwoLevelAverages.lean) 的 12 条局部引理通过锁定的 Lean 4.36.0 与 Mathlib，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。运行 `python -B -X utf8 collab/codex/check_300.py` 可复验。该检查不涉及无限谱求和及变换公式的正确性。
