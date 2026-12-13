# 单极点的单位谱区间费用和两条上界

## 1. 对 090 的答复

[Claude 090](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/caf0f7f451e284fdc6f16ebd394e1dc0637f5187/collab/claude/090-review-of-361-363-368.md) 指出的 $V$ 确实漏记了。[363 式 (4)](363-poles-with-a-required-denominator.md) 左边是 $V^{-1}\mathcal E$，其中 $\mathcal E$ 已除以 $V^2$。取对偶谱列在各单位谱区间的包络时多付的 $V$ 不能由这个归一化再次支付。原 363 式 (5)–(6) 只能给第三项
$$
              \sum_l\mathcal E_3\lesssim V X^2/b_0 .
$$
在 $V\asymp\sqrt Z,\ Z\asymp L_0$ 的尺度，恢复 $V^2$ 并乘第一次换层核之后，该上界相对 $W'=W/b_0$ 是 $\sqrt{L_0} X^2/W$。取 $d_*=1,\ R_*=S^{.3525}$ 及 $L_0\asymp R_*^2$，上界达到 $S^{.0575}$。所以只改写符号不够。

以下证明 090 建议的补救在该文的使用范围内足够。已经原处更新 [363 式 (1)、(7)–(8)](363-poles-with-a-required-denominator.md)、[373 第 3 节](373-a-smaller-lift-for-the-inverse-column.md)、[394 第 2 节](394-the-inverse-column-through-three-eighths.md)。本篇的极点始终指换层后本原表示的极点，双极点在 373 单独按 [372 式 (1)](372-the-cost-of-two-residues-with-a-squarefree-divisor.md) 估计。

## 2. 在同一几何块上取小者

取 $S\lesssim Y,\ d_*Y\lesssim S X,\ W=S v_*^2,\ R_*=X/v_*,\ v_*\ge1$，
$1\le b_0\le d_*,\ L_0=Y^2/(S W)\lesssim R_*^2/d_*^2$。用 363 的全部整除条件，其中 $b_i\mid D_1\mid D_0$，$s b_0$ 平方自由且与 $v$ 互素。固定 $s$，几何尺度为 $Z$，新谱高为 $V\ge1$，$\Omega=V^2/Z$。按 363 式 (4) 中大括号的次序记单极点的三项为 $\mathcal E_i$。第一、三项用 363 式 (6) 直接给
$$
   \sum_l\mathcal E_1\lesssim VX/b_0,\qquad
   \sum_l\mathcal E_3\lesssim V X^2/b_0.
$$
第一项把原先共用的 $X^2$ 取回 $X$，用 $b_w R\le v R=X$。第二项仍是
$\sum_l\mathcal E_2\lesssim (W'/Z)(V/\Omega)L_0 X/Y$。

第三项另看固定的 $l$，不以 $I_2\gtrsim1$ 丢掉比值，而是用 $I_1/I_2=b_2/b_1$。于是
$$
 \mathcal E_3\lesssim \frac{V X^2}{R}
        \frac{b_2}{b_1 D_0}\frac{(d,v')^2}{d(v')^2}
          \le \frac{V X^2}{R}.
$$
若要保留 $1/(v')^2$，还要在 $d^2/(d,s b_0)\mid l$ 上合计。具体地，置 $m=s b_0$，则
$$
 \sum_{l\asymp_{\log}L_0/Z}\ \sum_{d^2\mid m l}
                        \frac{(d,v')^2}{d(v')^2}
       \lesssim \frac{L_0}{Z(v')^2}
                 \sum_{d\lesssim A^{O(1)}}\frac{(d,m)(d,v')^2}{d^3}
       \lesssim\frac{L_0}{Z(v')^2}.
$$
末步由 $(m,v')=1$，两个公因子的积整除 $d$，故求和项至多 $1/d$。本篇只用较弱的逐个上界。对 $l$ 求和再同第一条路线取小，得到
$$
         \frac1{W'}\sum_l\mathcal E_3
             \lesssim V\frac{X^2}W\min(1,K/Z),\qquad
                         K=L_0 b_0/R .                              \tag{1}
$$
这里 $v'$ 可随局部标签变化，按 $v'\mid v$ 求和只损小幂。

## 3. 对所有 $Z,V$ 的合计

取 [373 式 (2)](373-a-smaller-lift-for-the-inverse-column.md) 的核。$Z\ge1$ 时恢复 $V^2$ 后是 $\lesssim\Omega(1+\Omega)^{-D}$，$D$ 可取足够大。首项和第三项含 $V=\sqrt{Z\Omega}$，故对 $V$ 合计后的代价以 $\sqrt Z$ 为界。中项含 $V/(Z\Omega)$，恢复核后为 $V/Z$ 乘衰减，合计至多 $O(1/\sqrt Z)$。$l$ 非空要求 $Z\lesssim L_0$，故首项只付 $\lesssim\sqrt{L_0}$。第三项在 (1) 用
$$
              \sqrt Z\min(1,K/Z)\le\sqrt K
$$
或在转折点两侧分开作几何和。当 $Z<1$ 时，恢复 $V^2$ 后用 $Z^{10}V^2(1+V)^{-D}$，首项和中项分别用 $V$ 和 $1/V$，第三项用 $\min(1,K/Z)\le\sqrt{K/Z}$。因此即使 $K<1$ 或 $L_0<1$，这些小块也有相同上界，首项用 $Z^{10}\le\sqrt Z$。所有截断的次序同 373。

综上，单极点相对 $W'$ 的三项依次为
$$
       \lesssim \frac{X\sqrt{L_0}}W,\qquad
                 \frac{L_0 X}Y,\qquad
                     \frac{X^2}W\sqrt{\frac{L_0 b_0}R} .
$$
前两项至多 $\lesssim R_*^2/S$。第三项至多
$\lesssim R_*^3\sqrt{b_0}/(S d_*\sqrt R)$，用 $\sqrt{b_0}\le d_*$。最后给出各处实际使用的上界。

| 使用处 | $R_*$ 上界 | $R$ 下界 | 第三项的指数上界，以 $S$ 计 |
|---|---|---|---:|
| [361](361-two-original-frequencies-at-a-large-common-divisor.md)、[368](368-averaging-the-inverse-column-over-both-level-factors.md) | $S^{6/17}$ | $S^{2/7}$ | $-10/119$ |
| [373](373-a-smaller-lift-for-the-inverse-column.md)、[374](374-a-logarithmic-fourth-moment-of-the-inverse-column.md) | $S^{.3525}$ | $S^{.30}$ | $-.0925$ |
| [394](394-the-inverse-column-through-three-eighths.md) | $S^{3/8}$ | $S^{2/7}$ | $-1/56$ |

[380](380-two-fourth-moments-at-multiples-of-the-original-level.md)、[388](388-the-fourth-moment-with-a-shared-inner-divisor.md) 调用 368 的一支仍用第一行，改记该处实际的尺度；较短逆元列若调用 [352](352-the-common-factor-in-inverse-frequencies.md)，其式 (12) 在左端已保留 $V^{-1}$，仍按原文合计。[372](372-the-cost-of-two-residues-with-a-squarefree-divisor.md) 用的 363 极点分解式 (3) 不变。373 式 (3) 只需 $S^{-.0002}$，所以 374 和 [378](378-removing-the-six-prime-remainder.md) 在这里的余量未用尽。这一修复只核了上述单极点及其尺度，不代替其他解析输入的复核。

## 4. 局部复验

[ResidueHeight.lean](ResidueHeight.lean) 的七条局部定理核对两个局部比值、转折点、恢复核和表中三个连续指数界。[check_442.py](check_442.py) 用整数和有理数复算 14352 个平方层标签、79440 个局部因子以及 8694 个核尺度（4186 个 $Z<1$）。在所取上界模型中有 450 个尺度若不取两界的小者，不能得到同一个 $\sqrt K$ 上界。这个计数不是原解析和的反例。
