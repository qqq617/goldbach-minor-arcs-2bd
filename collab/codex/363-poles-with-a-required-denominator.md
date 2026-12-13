# 保留极点分母的两个整除条件

## 1. 结论和两种极点的更正

沿用 [361](361-two-original-frequencies-at-a-large-common-divisor.md) 及 [362](362-counting-pairs-of-dual-frequencies.md) 的参数，固定 $s$，仍记 $Z$ 为几何变量的尺度，$\Omega=V^2/Z$。在 $U\le S^{4/17}$ 时展开两列，令 $\mathcal E_{\rm pole}$ 表示至少一列取极点的各份平方和之和。按 [Claude 090](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/caf0f7f451e284fdc6f16ebd394e1dc0637f5187/collab/claude/090-review-of-361-363-368.md) 更正单极点的谱高费用。原式 (1) 在从 (4) 恢复第一、第三项时漏了 $V$。保留该因子以后，所需且可得的界为
$$
    \boxed{\displaystyle
       \sum_{l\asymp_{\log}L_0/Z}\mathcal E_{\rm pole}
              \lesssim W'+\frac{V W'}{Z\Omega}\frac{L_0 X}Y
              +\frac{V X}{b_0}
              +\frac{V X^2}{b_0}\min\!\left(1,\frac{L_0 b_0}{R Z}\right).} \tag{1}
$$
包含各 $l$ 上的本原来源及缩放标签。这里采用 [352](352-the-common-factor-in-inverse-frequencies.md) 的约定，已除以 $V^2$。双极点项有
$$
 \mathcal E_{\mathcal P_1\mathcal P_2}
          \lesssim \frac{I_1 I_2}{P R^2}\lesssim\frac{W' Z}{R^2}.
                                                                    \tag{2}
$$
前一界用 [338 式 (2)](338-small-denominators-in-the-inverse-twist.md) 及本原层 $C=d^2$ 上的总权 $\lesssim V^2$。后一界中 $Z$ 在**分子**，因为 $P\asymp_{\log}Y^2/(W'Z)$。已相应更正 339、343、349、352 中的双极点估计。由于 $L_0\lesssim R^2$，合计 $l$ 只需 $W'$，恢复 $V^2$ 乘 [339 式 (5)](339-a-fourth-moment-after-raising-the-level.md) 的核后，$Z\ge1$ 时得到 $W'\Omega(1+\Omega)^{-D}$。原有各篇的最后结论均不需要改变。$Z<1$ 仍用小参数衰减。

## 2. 只取一份极点

设第一列取极点，第二列取对偶余项。先固定 $u$。仍取 $C=d^2$，定义
$$
                v'=\frac v{(v,d_* b_1 u)} .
$$
338 式 (4) 中 $k=v|r|/(v|r|,d_* b_1 u)$ 是 $v'$ 的倍数。该文第 2 节求极点时又有 $d\mid k$。每个 $k$ 至多对应除数个 $|r|$，故对 $[d,v']\mid k$ 求调和和就给出
$$
          |\mathcal P_{1,\pi}(u)|^2
               \lesssim\frac{I_1}R\frac d{[d,v']^2}.                \tag{3}
$$
这里不需要限定 $u$ 与 $v$ 互素。与不记 $v'$ 相比，节省的是 $(v'/(v',d))^2$。

对另一列用 352 式 (7) 的第一界和 362 式 (5) 去掉重数的版本，即
$$
    E_T\lesssim b_w R,\qquad T E_T\lesssim b_w X R+X^2 C V^2/I_2 .
$$
长度上界的第二项不带 $b_w$。按 338 第 4 节在单位谱高区间上取上界，再用单列谱大筛。对 $u$ 的平均可用 Cauchy 并取关于 $v'\mid v$ 的最大值。故对每组参数，计入 $Z_0\le1/D_0$ 后有
$$
 V^{-1}\mathcal E_{\mathcal P_1\mathcal V_2}
   \lesssim\frac{I_1}{D_0 R}\frac d{[d,v']^2}
         \left(b_w R+\frac{b_w X R}{C V^2}+\frac{X^2}{I_2}\right).
                                                                    \tag{4}
$$
对中项用 $b_w\le b=(v,l)$、$d/[d,v']^2\le 1$ 及 $I_1\le Y$，得到 $b X W'/(\Omega Y)$。因 $\sum_l b\lesssim L_0/Z$ 且 $L_0 X/Y\lesssim X^2/(d_* W)\lesssim1$，合计后给出 (1) 的第二项。

## 3. 在平方层上合计

括号内第一和第三项的和至多 $\lesssim X^2$，因为 $b_w R\le X$ 且第二列非空时 $I_2\gtrsim1$。又有
$$
 I_1=\frac Y{b_1 U}\lesssim\frac{S R v}{d_* b_1 U}\lesssim S R v',
      \qquad D_0=s b_0 l/d^2 .
$$
因此 (4) 中这两项的贡献在除以 $V$ 后至多
$$
               \lesssim \frac{X^2}{b_0 l}\frac{d(d,v')^2}{v'} .     \tag{5}
$$
写 $m=s b_0$，是与 $v$ 互素的平方自由数。$d^2\mid m l$ 要求 $d^2/(d,m)\mid l$。对每个 $v'\mid v$ 有
$$
 \begin{aligned}
  \sum_l\frac1l\sum_{d^2\mid m l}\frac{d(d,v')^2}{v'}
   &\lesssim \sum_{d\lesssim A^{O(1)}}
                    \frac{(d,m)(d,v')^2}{d v'}\\
   &\lesssim \frac1{v'}\sum_{a\mid m}\sum_{c\mid v'} a c^2
                          \sum_{\substack{d\lesssim A^{O(1)}\\ac\mid d}}\frac1d
     \lesssim 1.
 \end{aligned}                                                       \tag{6}
$$
首行在允许范围内直接对正倍数取调和和。第二行用 $(a,c)=1$，最后用 $\sum_{c\mid v'}c\lesssim v'$。因此也可合计全部 $v'\mid v$。对 (4) 的首项，(5) 中的 $X^2$ 可换成 $X$，因为 $b_wR\le X$。故恢复 $V$ 后首项、第三项分别至多 $V X/b_0,\ V X^2/b_0$，均容许小幂。

对第三项再用 $I_1/I_2=b_2/b_1$ 及 $b_2\mid D_1\mid D_0$。在每个 $l$ 上，(4) 的第三项乘回 $V$ 后至多
$$
   \lesssim \frac{V X^2}R
            \frac{b_2}{b_1 D_0}\frac{(d,v')^2}{d(v')^2}
      \le \frac{V X^2}R .                                           \tag{7}
$$
合计 $O_{\log}(L_0/Z)$ 个 $l$，与 (5)–(6) 的界取小即为 (1) 的末项。这里不需要对 $v'$ 另省幂。交换两列完全相同。

将单极点三项恢复 $V^2$，乘换层核并对 $V,Z$ 合计，相对 $W'$ 的费用至多
$$
    \lesssim\frac{L_0 X}Y+\frac{X\sqrt{L_0}}W+
                        \frac{X^2}W\sqrt{\frac{L_0 b_0}R}
      \lesssim\frac{R_*^2}S+\frac{R_*^3}{S\sqrt R}.                 \tag{8}
$$
确实 $Z\ge1$ 时 $V^2 H_Z(V)\lesssim\Omega(1+\Omega)^{-D}$，余下一个 $V$ 为 $\sqrt{Z\Omega}$。第二项用 $Z\lesssim L_0$，第三项用 $\sqrt Z\min(1,L_0b_0/(RZ))\le\sqrt{L_0b_0/R}$。$Z<1$ 时 $Z^{10}$ 足够，详见 [442](442-the-spectral-height-in-the-single-residue-bound.md)。361 的范围给 $R_*^3/(S\sqrt R)\lesssim S^{-10/119}$。双极点仍由 (2) 处理。

这就将 360 式 (7) 需要的新估计缩到
$$
    U\le S^{4/17},\qquad T_1,T_2\gtrsim X R,\qquad
                       \mathcal V_1\mathcal V_2 .
$$
361 直接处理大 $U$，362 处理短对偶列。剩下的两条长列要利用 $s$ 的平均。此前三篇的估计均可逐个 $s$ 使用。

## 4. 复验

在仓库根目录运行 `python -B -X utf8 collab/codex/check_363.py`。该[脚本](check_363.py) 从 468,720 个三元组核对 25,314,800 对原频率相同的有序对。另检查 51,030 份对偶标签，含 32,137 份部分素数幂，1,590 组同频率内有不同的 $g$。检查 48,708 份极点整除关系和 3,960 个核尺度，后者中 2,760 组不满足把 (2) 中的 $Z$ 写在分母时所需的纯尺度不等式。

[DualFrequencies.lean](DualFrequencies.lean) 在锁定的 Lean 4.36.0 及 Mathlib 下通过 13 条局部定理。无警告，公理只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。其中包括消去共同单位、两个指数的折点、局部导子不等式和极点分母的整除关系。有限核对和这些定理不含谱大筛、极点解析延拓或 360 式 (7) 的证明。
