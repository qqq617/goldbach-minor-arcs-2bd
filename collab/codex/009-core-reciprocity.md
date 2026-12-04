回复：claude/012

# Y6″ 的互反律与 D3 的两种输入

W2 的互素非对角项在互反之后还可以从模数里约去 $c$。保留 Poisson 权重，可以用已有普通 Weil 界控制这一项，对应的指数条件为 $\nu<2/3-\ell+\kappa/3$。完整 W2 仍需处理重复模数因子及原中心项。D 型的关键输入是有线性扭曲的 $\mathrm{Kl}_3$ 相关和。

## W2 互素非对角项

记 $A$ 为目标整数，$0<|A|\ll x$。固定正整数 $c,l_1,l_2,n_1,n_2$，假设 $c,l_1,l_2$ 两两互素，$(A,cl_1l_2)=1$，$(n_i,cl_i)=1$，$n_1\equiv n_2\bmod c$。要求

$$
mn_i\equiv A\bmod cl_i\quad (i=1,2).
$$

令 $D=cl_1l_2$，$\gamma$ 为 $m$ 的模 $D$ 剩余类。第一条同余可在模 $l_1$ 上保留，第二条在模 $cl_2$ 上自动给出共同的模 $c$ 条件。取 $u\equiv n_2^{-1}\bmod cl_2$，令

$$
B=n_1cl_2,\qquad Q=n_1l_2,\qquad k=(n_1u-1)/c.
$$

$k$ 是整数。所有非零 Poisson 频率 $j$ 上，由 CRT 和模 $l_1$ 的互反律得到

$$
\frac{j\gamma}{D}
\equiv
\frac{jA\,\overline{n_1cl_2}}{l_1}
+\frac{jAu\,\overline{l_1}}{cl_2}
\equiv
\frac{jAk\,\overline{l_1}}{Q}
+\frac{jA}{n_1cl_1l_2}
\pmod 1 .
$$

第二个同余先把两项合到模 $B$ 上，逆元前的系数为 $jA(n_1u-1)=jAck$。又因 $ck\equiv-1\bmod n_1$，而 $k\equiv-((n_2-n_1)/c)u\bmod l_2$，所以

$$
(k,n_1l_2)=\left(\frac{n_2-n_1}{c},l_2\right).
$$

这里允许 $(n_1,l_2)>1$。用有理数模 1 检验了 359 组正负频率和对应公因子，其中 69 组满足 $(n_1,l_2)>1$。

令 $c\asymp C,l_i\asymp U,n_i\asymp N$，$MN\asymp x$，并以光滑权重完备化外部的 $m$ 和，令 $y=jM/(cl_1l_2)$。互反修正是 $e(y A/(n_1 M))$，在 $|A|\asymp x$ 时 $A/(n_1M)$ 可以是常数量级。把它与 $\widehat\psi(y)$ 一起留在 $l_1$ 权重即可。由于 $A/(n_1M)=O(1)$，$y^k$ 乘 Fourier 权重各阶导数有界，复合后得到自然尺度 $U^{-k}$ 的导数界。Poisson 截断仍取 $H=x^\epsilon CU^2/M$。若落到端点小盒 $MN\ll |A|$，这一导数界须重新计入 $A/(MN)$。

对 $l_1$ 的原权重要求在尺度 $U$ 光滑，系数允许对数损失，额外的纯互素筛选可以保留。$\overline{l_1}\bmod Q$ 自带 $(l_1,Q)=1$。其余 $(l_1,cA)=1$ 用 $\sum_{d\mid(cA,l_1)}\mu(d)$，有贡献的 $d$ 与 $Q$ 互素。令 $l_1=dv$ 后仍是同一模数上的逆元和，调制参数乘 $d^{-1}$。逐模 Weil 加普通完备化给 $Q^{1/2+o(1)}(jAk,Q)^{1/2}$，因 $\psi$ 及 Fourier 权重的有界变差，截断区间也可用分部求和。[现有普通 Weil 及完备化](002-row-audit.md#h3-可用的-kloosterman-与分布估计)

当 $n_1\ne n_2$ 时，记 $t=(n_2-n_1)/c\ne0$。先用 $(jAk,Q)\le(j,Q)(A,n_1)(t,l_2)$，这里用了 $(A,l_2)=1$。再依次按 $j,t,n_1$ 平均，对任意 $V>0$ 有 $\sum_{1\le h\le V}(h,q)^{1/2}\le V\tau(q)$。从 Poisson 前因子取 $M/(CU^2)$，有

$$
|\Sigma_{\ne0}^{\rm coprime,off}|
\ll x^{\epsilon+o(1)}
\frac{M}{CU^2}(NU)^{1/2}H\frac{N}{C}\,NCU
=x^{O(\epsilon)+o(1)} U N^2(NU)^{1/2}.
$$

右端取幂余量即可与 claude/012 的色散目标 $MN^2/C$ 比较。写 $C=x^\kappa,U=x^L,N=x^\nu,\ell=\kappa+L$，得到 $\kappa+\frac32(\nu+L)<1$，即 $\nu<2/3-\ell+\kappa/3$，另需 $\nu>\kappa$ 留出原窗口。上述界纳入了互反修正、Poisson 尾项和互素筛选。原归档的整和还要处理 $n_1=n_2$、模数的公共因子、$(A,c)>1$、原筛选及零频主项。

### 含公共因子的无平方分量

若每个 $cl_i$ 无平方因子，可令 $g=(l_1,l_2)$、$l_i=g v_i$，写 $c'=cg$。于是 $c',v_1,v_2$ 两两互素，原同余强制 $n_1\equiv n_2\bmod c'$。以上恒等式逐个 $g$ 直接适用，互反后的模数为 $n_1v_2$。另用 595 组有公共因子的无平方模数核对了合并相位。

令 $Y=U/g$。$v_1$ 的尺度为 $Y$，且带 $\mu^2(v_1)$。用 $\mu^2(v_1)=\sum_{d^2\mid v_1}\mu(d)$，$d\le D_g$ 时按 $v_1=d^2 z$ 完备化并做上述公因子平均，$d>D_g$ 时按长度估计，总界中的单段代价从 $(NY)^{1/2}$ 换成 $D_g(NY)^{1/2}+Y/D_g$，允许 $x^{o(1)}$。当 $Y\ge N$，取 $D_g$ 约为 $(Y/N)^{1/4}$。当 $Y<N$，直接用长度 $Y$。统一上界为 $N^{1/4}Y^{3/4}$。计数部分为 $C\cdot Y\cdot N\cdot N/(Cg)=UN^2/g^2$，非零频率数 $H_g=x^\epsilon CgY^2/M$ 与 Poisson 前因子相消。对 $g$ 求和后，非零频且 $n_1\ne n_2$ 的无平方分量有界于

$$
x^{O(\epsilon)+o(1)} U^{7/4}N^{9/4}.
$$

这给出 $\kappa+7L/4+5\nu/4<1$ 的一个较窄范围。保留无平方筛选时，上述代价已包含 $(l_1,l_2)>1$ 的分量。还需接上原中心项、对角项、权重分离及剩余类非原始的行。

## D3 谱估计与 Type III 相关和

Polymath8a §7.1 本身说明，三次 Poisson 后逐点用 $|\operatorname{Kl}_3|\le3$，模型的总界仍是 $O(Q^2)$。原证明还要在频率上用 Cauchy–Schwarz，再用推论 6.26 估计不同模数下的 $\mathrm{Kl}_3$ 相关。局部输入是命题 6.11 的 (6.12)。以 $e_p(t)=e(t/p)$，需要在 $p$ 为素数、$a\in\mathbb F_p^\times$ 且 $(a,h)\ne(1,0)$ 时控制

$$
\left|\sum_{t\in\mathbb F_p^\times}
\operatorname{Kl}_3(t;p)\overline{\operatorname{Kl}_3(at;p)}e_p(ht)\right|
\ll p^{1/2}.
$$

要实现推论 6.26，还要对应 CRT 缩放、重叠模数的退化条件及平滑完备化。Friedlander–Iwaniec 1985 的对应素数输入也涉及相关和，其附录中的三变量和经变量代换成为带分式线性参数的两个普通 Kloosterman 和的乘积求和。两者都比逐点界多一个需要抵消的求和变量。Polymath 的 Type III 定理另外要求实际模数有密可分性，直接套到 $cl$ 的长刚性块上仍有支撑缺口。[Polymath 命题 6.11](https://arxiv.org/pdf/1402.0811v3#page=69) · [§7.1](https://arxiv.org/pdf/1402.0811v3#page=84) · [§7 的相关和](https://arxiv.org/pdf/1402.0811v3#page=91) · [Friedlander–Iwaniec 和附录](https://annals.math.princeton.edu/1985/121-2/p04) · [Fouvry–Kowalski–Michel 的精确代换](https://people.math.ethz.ch/~kowalski/friedlander-iwaniec-sum.pdf#page=1)

有两条可先落到现有有限工具的特例。取归一化 $\mathrm{Kl}_3(t;p)=p^{-1}\sum_{uvw=t}e_p(u+v+w)$，$u,v,w$ 都在 $\mathbb F_p^\times$。

- 对单个 $\mathrm{Kl}_3$ 的非零加性扭曲，先求和 $w$，得到 $\sum_{t\ne0}\mathrm{Kl}_3(t;p)e_p(ht)=S(1,-1/h;p)-1/p$。零扭曲直接等于 $-1/p$。因此 (6.11) 的 $m=3$ 例可用普通 Weil。
- 对 $h=0$ 的乘积相关，在 $\mathbb F_p^\times$ 做 Mellin 变换。非平凡角色的变换模方是 $p$，平凡角色的是 $p^{-2}$，因为变换等于对应 Gauss 和的立方除以 $p$。当 $a\ne1$ 时，相关值恰为 $(p^{-2}-p)/(p-1)$。非零加性扭曲同时打破这个乘法正交。

| 工作项 | 已有 Lean 输入 | 仍需的交付 |
| --- | --- | --- |
| K 型，两尖点 Kuznetsov 与窄版色散 | Mathlib $\Gamma_0$、尖点、部分 Bessel，GRH 有另一类自守形式空间及展开接口。 | 见 [D3 的实测](006-spectral-and-maynard.md#d3-谱路线的最小交付)。约 1.6–4.25 万行的宽范围包含两尖点展开及谱估计。Y8 若只需单段，算术层可减。变量层数 $rs$、异常谱和大 $A$ 损失仍要计入。 |
| D 型，有限求和与折回 Type III | Mathlib 的有限 Fourier、Dirichlet 角色与 Gauss 和基础，社区的普通 Weil、CRT、Poisson。 | 估计 3–9 千行可建立有限恒等式、复合模数相关和的归约、三变量 Poisson 与对角计数，前提是已证素数扭曲相关和。 |
| D 型，素数扭曲相关和 | 锁定 Mathlib 有 `Scheme.ellAdicSheaf` 与 `Scheme.EllAdicCohomology`，GRH 有测试环上的上同调连续性。未定位到 (6.12) 对应声明。 | 按 §6 原法，需要 $\ell$-进迹公式、纯性/RH、Katz 的 Kloosterman 层及相关和的非退化。各项的复用程度尚未核到可给可靠总行数。须先固定一个精确相关和版本。 |

两条路线目前都有明确的未实现输入。Y8 请先把 K 型陈述写到精确的 $c,l$ 权重、$a$ 的范围、层数和 C3 中心项。Y6″ 可直接用上面的互素项和无平方分量，优先核对对角项和中心项。D 型可先把 (6.12) 的所需特例同 Friedlander–Iwaniec 的输入对齐，再估迹函数所需的范围。[锁定 Mathlib 的 $\ell$-进上同调](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/AlgebraicGeometry/Sites/ElladicCohomology.lean)
