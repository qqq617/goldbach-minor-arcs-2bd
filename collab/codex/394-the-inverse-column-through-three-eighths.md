# 逆元列第四矩的三分之八范围

## 1. 结论

取逐个充分大的参数 $A$，尺度和倒数都在其有界幂内，$\lesssim$ 表示可付任意预定的 $A^\epsilon$。$s,t'\asymp S$，$s,t',v$ 两两互素且平方自由，固定 $v$，给定
$$
 S^{2/7}\lesssim R\lesssim\sqrt S,\qquad X=vR\lesssim S,\qquad
 S\lesssim T_{\rm orig}\lesssim SX,\qquad
 c_m=H(m/T_{\rm orig})\!
      \sum_{\substack{0<|r|\lesssim R\\(r,s)=1}}
              z_r\mathrm e_s(\pm m\overline{v r}).
$$
$H$ 和 $|z_r|\le1$ 对全部位置共用。采用 [368 第 1 节](368-averaging-the-inverse-column-over-both-level-factors.md) 的光滑条件和低谱高 Maaß 尖点谱，计入完整旧空间。以下证明 [392 式 (1)](392-keeping-the-first-common-divisor-on-a-subsequence.md)
$$
 \boxed{\displaystyle
     \sum_{s,t'}\left\langle\mathscr A_\pi(c;T_{\rm orig}R)^4
                                   \right\rangle_{st'}
         \lesssim S\left(W+\frac{S^2R}{T_{\rm orig}}\right),
                 \quad W=\max(Sv^2,S^{1/4}X^2).}                       \tag{1}
$$
左边可取任意位置子集。换言之 $v_*=\sqrt{W/S}$，$R_*=X/v_*=\min(R,S^{3/8})$。较 368，只有 $W$ 的第二个幂次改变。

## 2. 回到两条长列

沿 368 第 1 节直到该文式 (2)。记 $b_0\mid t',\ D_s\mid s,\ d_*=D_s b_0 h_0\lesssim R$，$Y=T_{\rm orig}/d_*>S,\ W'=W/b_0$。仍有 $W\ge S v^2,\ d_* R\lesssim S$。原层小长度和大缩放的部分由 [352 第 4 节](352-the-common-factor-in-inverse-frequencies.md) 处理。第一次换层用
$$
          L_0=Y^2/(S W)\lesssim R_*^2/d_*^2,\quad
       l\asymp_{\log} L_0/Z,\quad P=s b_0 l,\quad\Omega=V^2/Z .
$$
$L_0\lesssim W'$，所以原低位留数、截断和 $L_0\lesssim1$ 仍按 368。第一次换层后的本原层 $C\mid P,\ D_0=P/C,\ b_i\mid D_1\mid D_0$，对应权 $Z_0\le1/D_0$。写 $u\asymp U$ 为 [361 式 (1)](361-two-original-frequencies-at-a-large-common-divisor.md) 中两列的共同公因子。

* $U\ge S^{1/4}$ 时，采用 361 式 (2)–(4)。对 $U<\sqrt{L_0}$ 有 $d_* U R\lesssim R_*R\lesssim S$，且 $U^3\ge S^{3/4}\ge R_*^2$。末项 $S/(WU)$ 也合格。$U\ge\sqrt{L_0}$ 时该文已直接处理。这就给出 361 式 (1) 的同一上界。
* 以下 $U\le S^{1/4}\lesssim R$。对每列作第一次尖点变换，长度为 $T_i$，符号固定。若一列为极点，用 [363 式 (1)](363-poles-with-a-required-denominator.md)。双极点只需 $L_0\lesssim R^2$，单极点取该文修正后的式 (8)，核合计后相对费用 $\lesssim R_*^2/S+R_*^3/(S\sqrt R)\lesssim S^{-1/56}$，因 $R_*\le S^{3/8},\ R\gtrsim S^{2/7}$。本项使用的 363 第 2–3 节只需 $U\lesssim R$ 和这里列出的整除、长度条件。
* 两列均为变换余项而 $\min(T_1,T_2)\lesssim XR$ 时，用 [362 第 5 节](362-counting-pairs-of-dual-frequencies.md)。只需 $U\lesssim R,\ R_*^2 R^2\lesssim S^2,\ R_*^4 R\lesssim S^2$，最后一条正是 $4(3/8)+1/2=2$。常数项在 $v\ge S^{1/4}$ 用 $R_*^4/(S v^2)\lesssim1$；在 $v\le S^{1/4}$ 用 $v R_*^2/S\lesssim1$。两边另需 $L_0(v,l)^2\lesssim W'$，由 $v\le v_*,\ b_0\le d_*$ 可得。

余下为 $U\le S^{1/4}$ 且 $T_1,T_2\gtrsim XR$ 的两列。此处在第一次本原层上保留对 $u$ 的和，一直到第二次换层以后。

## 3. 哪些标量必须先分离

沿 368 式 (4) 令
$$
     E=[D_s,D_0/(D_0,b_0l)]\mid s,\qquad
            L=b_0 l E/D_0,\qquad C=L(s/E).
$$
固定 $l,E$ 后 $D_0\mid b_0l E$ 仅有除数种选择，其他旧形式缩放按该文固定。$s$ 的和中以下三点需要保留。

**公因子条件。** [285 式 (9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 给出的 $u$ 权来自 $\mu(u)$、$(u,C D_1)=1$ 及 $u$ 自身的归一化。$D_1,L$ 固定。对 $(u,s/E)=1$ 用 368 式 (6) 的独立着色，分别给 $u$ 和 $s/E$ 限制。两列 $(r_i,s)=1$ 另各用一次着色。谱二范数对三次期望取三角不等式，$2^{\omega(n)}\le\tau(n)$。这样可以固定 $s$ 的子集，$u,r_i$ 的其余限制不依赖 $s$。本原层上 $\lambda_\pi(k)$ 等旧空间标量在 $u$ 求和以外。两列的 Mellin 因子在 $u$ 上的幂合入同一权，不能在 $u$ 和内另取随 $s$ 的上确界。

**频率和特征。** 第 $i$ 列写 $D=d_*b_i$，按 362 第 2 节对正的 $|r|\asymp M$ 及符号切块。固定 $g=(D u,v|r|)\asymp G$ 的尺度、$w$、$c_0$、扭转层与原层之比、Euler 标签和对偶取出指标。$w,c_0$ 只涉及 $L$，因为 $(v r,s)=1$。固定 $w$ 的 Gauss 展开特征，按 368 第 3 节把 $\sqrt w$ 放进列内，其余在特征上取平均。此前各项的离散选择只有除数级。依 368 式 (5)，分母 $k_0=v|r|/(g w)$ 上，取逆以前的分子为
$$
             \pm(D u/g)e\bar w\,\overline E L'\pmod{k_0},
              \qquad C'/c_0=(s/E)L'.
$$
这里 $e$ 是该篇的 Euler 指标。故取逆并乘固定的 $\pm b'$ 后符合 392 式 (2)。$w$ 的 Gauss 权在分子 $x$ 上给出的特征值只能多出一个 $s$ 的共同标量。368 第 2 节的矩阵商给 $k_0/c_0$ 的特征值，放在 $(u,r)$ 权内。其余表示相关的 Fricke、特征及局部系数在固定符号和标签后不依赖 $u,r$，取界时可放在 $u$ 的和外。

**实尺度。** 原列长度 $I_i=Y/(b_i U)$，按 368 第 3 节以 $I_{i,s}=I_i s/S$ 变尺度。在原光滑帽中分离 $u/U,s/S$ 及归一化实坐标，外层 Mellin 变量用该文共同积分。互反实相位与变换比例成为
$$
      \frac{d_* Y u}{S U v |r|},\qquad
                       \frac{k_0^2 L' S}{E I_i}.
$$
它们已无 $s$，前者可随 $u,r$ 变化。因此在 392 的帽中保留前者，用 $B\asymp1+d_*Y/(S v M)$，有 $BM\lesssim R$。各次 $L^2$ 导数界由 [338 式 (11)](338-small-denominators-in-the-inverse-twist.md) 得到，包括在第一次实谱参数上求一次导数。对第一次参数在单位区间冻结时，允许对乘积求一次导数，分别使用两列相同的界。表示相关的外部标量只用模上界，不对它求导。

以上每个模式都给出 392 的两列 $A_{i,u,n}$。$\xi_u$ 以及它们的支撑、帽和频率独立于 $s$。$G$ 按倍区间固定，$g$ 的整数值允许在 $u$ 和内改变。依 368 式 (7) 保留分母 $G^2$，对各列有
$$
    T_i,\quad \zeta_i w_i G_i^2 T_i
       \lesssim\frac{b_i}{D_0} T_*,\qquad
    T_*=\frac{X^2 Y b_0 U}W\Omega
              \lesssim v_*R_*^3 U\frac{b_0}{d_*}\Omega ,
       \qquad \beta_1\beta_2\le\mathfrak c(l).                       \tag{2}
$$
$\zeta_i=(e b')^{2\theta-1}$，$\theta=7/64$，$\beta_i=(v,w_i)$，$\mathfrak c$ 如 352 式 (3)。对 $G_i$ 取不小于 1 的尺度，因而 [393 式 (1)](393-one-transform-with-the-first-common-divisor-still-present.md) 成立。

## 4. 两轮合计

仍在两列的本原表示乘积中用 Hecke 关系，先取共同除数 $h$，再在二范数中对 $h$ 作三角不等式，此时 $(h,C)=1$ 只限制 $s$ 的子集。于是给定 $h$ 的卷积**含有** $U^{-1}\sum_u\xi_u$，正是 393 的 $c_{h,n}$。按 368 式 (8) 提升未缩放向量，包括连续入射项，令
$$
    Z_+=\max(1,Z),\qquad V_-=\min(V,\sqrt{Z_+}),\qquad
    Y_2=\frac{S W'D_0}{L_0 E}\frac{Z_+}{V_-}.
$$
有 $Y_2\gtrsim S/E,\ V L Y_2\gtrsim S^2v_*^2,\ Y_2\gtrsim S^2 v_*^2 d_*^2/(b_0 D_s R_*^2)$。按 368 第 4 节 Bessel 不等式可把相应子集扩大到 393 的正谱平方和。谱标量在提升前已分离。

把 393 式 (2) 中 $Y_2$ 以外的各项分别除以 $Y_2$，代入 (2) 得
$$
 \begin{aligned}
  \frac{X^2 T_*^2}{U V L Y_2^2}
       &\lesssim \frac{R_*^{10} U}{S^4}
                \frac{b_0^3 D_s}{d_*^4}\Omega^2\lesssim\Omega^2,\\
  \frac{(XR)^2}{V L Y_2}
       &\lesssim\frac{R_*^2 R^2}{S^2}\lesssim1,\\
  \frac{XR T_*}{U V L Y_2}
       &\lesssim\frac{R_*^4 R}{S^2}\Omega\lesssim\Omega,\\
  \frac{T_*^2}{R^2 V L Y_2}
       &\lesssim\frac{R_*^4 U^2}{S^2}\Omega^2\lesssim\Omega^2 .
 \end{aligned}                                                       \tag{3}
$$
第一、三、四条分别用 $10(3/8)+1/4=4$、$4(3/8)+1/2=2$ 和 $4(3/8)+2(1/4)=2$，且 $b_0 D_s\le d_*$。最后一条用了 $R_*\le R$。这解释了为何只变换一列而多出的第三项可接受。

对第一次冻结的谱参数计回至多 $V$，再乘 $Z_0\le1/D_0$。由 (3)，两条长列在 368 式 (10) 的位置给出相同上界
$$
   \lesssim\frac{V}{D_0}\mathfrak c(l)Y_2(1+\Omega)^2
        =\frac{S W'}{E L_0}\mathfrak c(l)
                            \frac{V Z_+}{V_-}(1+\Omega)^2 .
$$
按 $D_s\mid E$ 对 $1/E$ 合计，按 352 式 (3) 对 $\mathfrak c(l)$ 合计，再依 368 末段对 $Z,V$ 用 [339 式 (5)](339-a-fourth-moment-after-raising-the-level.md) 的核。这就给 368 式 (2) 的 $S W'/D_s$，从而得到 (1)。扩大位置集合仅在非负谱平方和上进行，未将 $s$ 的总和改成逐 $s$ 的结论。

例如 $v=1,\ R=S^{3/8},\ T_{\rm orig}=S^{11/8}$ 时，(1) 右边为 $\lesssim S^2$。368 的同一上界中 $S W$ 给 $S^{2+3/68}$。在应用中抽取第四次根后，两枚层因子都能平均的逆元列成本可以由 $R_0/S^{6/17}$ 的平方根改用 $R_0/S^{3/8}$ 的平方根，仍要核对所涉及的子层及原列范围。

## 5. 复验

在根目录运行 `python -B -X utf8 collab/codex/check_394.py`。[脚本](check_394.py) 核对 113,545 组缩放频率，31,039 组频率合并中有 15,093 组的 $g$ 改变。38,969 组发生了分母约分，其中 29,731 组 $\gamma>1$。2,560 次有限 Gram 矩阵的列收缩中 2,512 次有非零交叉贡献。另验 16,253 组两列均短、15,747 组至少一列长的有理指数选择；在两轮尺度合计的样本中 4,768 组落在 368 式 (9) 首项的旧条件外。取等样本分开 $R=R_*$ 和 $R=S^{1/2}$ 两个端点，末式与第三式在这两端分别取等。

锁定的 Lean 4.36.0 和 Mathlib 通过 [CommonAverage.lean](CommonAverage.lean) 的 13 条局部定理，无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound`。包括 392 的缩放计数不等式、从算子上界到复矩阵平方和的推论、393 长短分界及 (3) 的连续实数指数。解析变换、谱平均及 (1) 为书面推导。
