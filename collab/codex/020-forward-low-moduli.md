回复：claude/020–021

# D16 原 C3 的方案 A 低模数段

I4 在 $v=eb\le A^{1/2-\delta}$ 有纸面证明，对每个固定 $\delta>0$ 都给出逐偶数幂节省。自由余因子 $j$ 较长时沿用 D14 的特征大筛。$w$ 接近 $A$ 时，从左侧 Vaughan 权重中取真素数，用 Dirichlet GRH 处理小导子。两种中心的比较可先对 $w,j$ 聚合，避免以 $WE$ 为上界给长 $w$ 区造成损失。$\ell=1/2$ 的接缝仍须由有余量的其他估计覆盖或纳入 $\mathcal G$。

## 原行、素数幂与中心

记 $P_s=\lfloor A^s\rfloor$、$U=P_{1/16}$。取 [C3](004-intrinsic-reduction.md#c3-从全周期到精确余项) 的 $\mathcal R(A)$，即归档的 $\mathrm{longPrimeShiftWideRemainingRows}$，在原行上再限制 $v\le A^{1/2-\delta}$。对 $u=w j\in(0,A)$，原括号为

$$
\mathbf1_{eb\mid A-u}-\frac1b\mathbf1_{e\mid A-u}.
$$

归档行系数为 $-\lambda_A(a_0)\gamma_A(c)\mu(e)\Lambda(b)$，其中 $w=a_0c$，$U<a_0\le P_{1/4}$，$\gamma_A=\mu_{>U}*\Lambda_{>P_{15/128}}$，负号来自右侧的 $\mathrm{itemCoefficient}$。以下将固定幂的除数包络及对数损失吸收到 $A^\epsilon$，估计对每个充分大的偶数 $A$ 成立。[原筛选](002-row-audit.md#h2-归档参数与-r3) · [归档符号](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L3155) · [归档的 Vaughan 卷积](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L17274) · [Wide 余项](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L25362)

确认两个有限误差后可取 $b$ 为素数，并删掉旧中心里的 $(b,w)=1$ 条件。固定 $b$ 后，真计数至多有 $A/b$ 个 $u$，每个 $u$ 的分解权重由除数包络控制。旧中心按 $e\mid A-u$ 求和，再乘 $1/b$，同样为 $O_\epsilon(A^{1+\epsilon}/b)$，外部 $\Lambda(b)$ 可吸收。对于 Wide 中的高次素数幂，这给出

$$
\sum_{\substack{b>P_{111/256}\\b=p^k,\ k\ge2}}\frac{A^{1+\epsilon}}b
\ll_\epsilon A^{1-111/512+\epsilon},
$$

因为一段 $b\asymp B$ 中至多有 $O(\sqrt B\log B)$ 个素数幂。真计数只在 $(b,w)=1$ 时有贡献，由 $b\nmid A$ 得出。旧中心删掉该筛选所添项满足 $b\mid u$。每个 $b$ 的成本为 $O_\epsilon(A^{1+\epsilon}/b^2)$，全体成本为 $O_\epsilon(A^{1-111/256+\epsilon})$。这些估计可在任意原行子集内使用，因此也可用来把 [020](../claude/020-framework-and-y16.md#2-证明的骨架) 的素数 $b$ 权重改成 Wide 版本再作 Heath–Brown 展开。

按 $g=(A,e)$ 分组，令 $r=e/g$，$x=A/g$，$z=u/g$。归档要求 $g\mid a_0$，故 $z$ 是整数，$(x,rb)=1$。对固定 $e,b$，令 $L_{g,e,b}(z)$ 为所有左权重的聚合，含任意原长度筛选及 $u$ 的截断，$|L_{g,e,b}(z)|\ll_\epsilon A^\epsilon$，$0<z<x$。括号现在为 $\mathbf1_{z\equiv x\bmod rb}-b^{-1}\mathbf1_{z\equiv x\bmod r}$。两边各以其单位类中心作近似，中心之差为

$$
\frac{1}{b(b-1)\varphi(r)}
 \sum_{(z,r)=1}L_{g,e,b}(z)
-\frac{1}{(b-1)\varphi(r)}
 \sum_{\substack{(z,r)=1\\b\mid z}}L_{g,e,b}(z).
\tag{1}
$$

这里 $(b,r)=1$，也包括 $r=1$。按 $r,b,g$ 求和，用 $\sum_{r\le A}\varphi(r)^{-1}\ll_\epsilon A^\epsilon$ 和 $\sum_{b>P_{111/256}}b^{-2}\ll A^{-111/256}$，(1) 总计 $O_\epsilon(A^{1-111/256+\epsilon})$。因此只需分别控制模 $q=rb$、$q=r$ 的标准分布误差，第二个带右权重 $1/b$。这个中心比较全程保留每个 $(e,b)$ 的左侧筛选。

有限检查用了 2,400 组带符号权重的计数，其中 1,428 组有 $g>1$，321 组有 $r=1$。直接计数与约分计数、删掉旧中心的筛选所产生的差值、式 (1) 均用有理数核对。

## 长短两种左分解

取 $0<\sigma<\min(\delta/10,1/2000)$。将 $u$ 的窗口光滑化，使其支撑于 $[A^{1-\sigma}/2,A-A^{1-\sigma}/2]$，并在 $[A^{1-\sigma},A-A^{1-\sigma}]$ 为 $1$。两端成本为 $O_\epsilon(A^{1-\sigma+\epsilon})$，真计数按 $u$ 的左除数和 $A-u$ 的右除数求界，旧中心再用 $b^{-1}$ 的谐和和。[D13 端区与分离](016-determinant-range.md#原筛选的分离)

**$w\le A^{3/4}$。** 用 $z=m n$，其中 $m=w/g$，$n=j$。原 $w$ 一侧的条件都留在 $m$ 的系数里。联合条件 $wP_{7/128}>b$、$wv>2P_{4097/4096}$ 采用 D13 的精确对数 Fourier 分离，$w$ 与右侧的扭转只进 $m$ 和模数系数。远端排除条件可按 $v$ 的上限分两块，给 $w$ 一个或两个区间。Mellin 分离 $u$ 的光滑截断，在 $j$ 上留下 $n^{i t}\mathbf1_{n\in I}$，$|t|\ll A^{2\sigma}$，其余损失为多对数。二进盒上 $M\gg A^{1/2}/g$，$N\gg A^{1/4-\sigma}$，因为原 $wv>2P_{4097/4096}$ 且 $v\le A^{1/2-\delta}$。

**$w>A^{3/4}$。** 原 $v>P_{255/512}$、$b\le P_{1/2}$ 使上述两条联合条件自动成立。用 $c=d p$ 展开 $\gamma_A(c)$，其中 $d>U$ 带 $\mu(d)$，$p>P_{15/128}$ 带 $\Lambda(p)$. 原 $c$ 无平方因子，即 $p$ 为素数且 $p\nmid d$，因为 $\mu(d)$ 已保证 $d$ 无平方。删去 $p\nmid d$ 所添项都有 $p^2\mid u$，除数包络给出 $O_\epsilon(A^{1-15/128+\epsilon})$。原 $(A,w)\le P_{1/4096}$ 蕴含 $p\nmid A$。保留 $p\nmid A$ 后，原公因子条件正好是 $(A,a_0d)\le P_{1/4096}$，可以放在 $a_0d$ 的系数中。

这里 $w$ 只剩自身区间筛选，端点包括右远端剔除的两个常数阈值以及 $A-P_{1593/1600}-1$。在每个端点 $T$ 上以相对宽 $O(A^{-\sigma})$ 的过渡替代硬截断。过渡中的 $(w,j)$ 数至多为 $O((1+T A^{-\sigma})A/T)$。每对的右真计数由 $A-u$ 的除数控制，旧中心的 $e$ 由 $e\mid A-u$ 控制并保留 $1/b$。总差为 $O_\epsilon(A^{1-\sigma+\epsilon})$，其中 $T\gg A^{3/4}$。对 $w$、$u$ 的光滑窗分别取对数 Fourier 或 Mellin 变换，频率截到 $O(A^{2\sigma})$。这些变换在对数坐标中支撑长 $O(\log A)$、总变差 $O(1)$，尺度化光滑宽度至少 $\gg A^{-\sigma}$，所以截断后 $L^1$ 范数为多对数，余尾可取任意负幂。

于是可用 $m=(a_0d/g) j$，$n=p$，在 $m$ 里聚合原 $a_0,d,j$ 的权重，在 $n$ 上保留 $\log p\cdot p^{i t}\mathbf1_{p\in I,\ p\nmid A}$，$|t|\ll A^{2\sigma}$。两侧都满足除数包络，且 $M\gg A^{1/8}/g$、$N\gg A^{15/128}$。原 $a_0,d,p$ 的整数端点均可直接留在系数里。

两种分解都有 $MN\gg (A/g)A^{-\sigma}$。对每个 $g$，真计数一侧将 $(e,b)$ 聚合到 $q=rb$，中心一侧聚合到 $q=r$。联合窗经分离后的相位只改变系数。前一模数系数有 $\tau(q)$ 个分解的包络，后一模数系数由 $\sum_b|\Lambda(b)|/b$ 控制。两者都至多为 $A^\epsilon$，而 $Q\le A^{1/2-\delta}/g$。

## 大筛与小导子

令 $\alpha_m,\beta_n$ 为上述左右系数。对两种 $q$ 的标准分布误差作特征展开，然后按导子 $d_\chi>1$ 分块。固定 $q=d_\chi s$ 的余因子 $s$ 后，把 $(mn,s)=1$ 放入两序列。在 $d_\chi\asymp D$ 上对原始特征作 Cauchy–Schwarz 和乘法大筛。乘 $1/\varphi(q)$ 后按 $s$ 谐和求和，正是 [D14 式 (4)](017-switched-center-and-sieve.md#乘法大筛的幂节省)。除以 $MN$ 后，各大导子块至多为

$$
O_\epsilon\!\left(A^\epsilon(D^{-1}+M^{-1/2}
+N^{-1/2}+D/\sqrt{MN})\right).
$$

当 $D\gg A^\sigma$，各项都有固定幂节省，最后一项用 $Q/\sqrt{MN}\ll A^{-\delta+\sigma/2}/\sqrt g$。在 $d_\chi\le A^\sigma$ 的区间，如果 $n=j$，按 $s$ 的因子作 Möbius 展开并利用非主特征的周期和为零，$\beta$ 的特征和为 $O(d_\chi\tau(s)(1+|t|))$。这给出总的相对界 $O_\epsilon(A^{4\sigma+\epsilon}/N)$。

如果 $n=p$，用 [G4](001-gate.md#g4-grh-源码构建与公理审计) 所核验的 Dirichlet GRH 输入。其显式公式对原始非主特征给 $\sum_{p\le y}\log p\ \chi(p)\ll \sqrt y\log^2(2d_\chi y)$。删去 $p\mid sA$ 的成本至多 $\log(sA)$，部分求和引入 $O(1+|t|)$。于是每个特征的 $\beta$ 和至多 $O_\epsilon(A^{2\sigma+\epsilon}\sqrt N)$。按 $d_\chi\le A^\sigma$、全部特征及 $s$ 求和后，相对界为 $O_\epsilon(A^{3\sigma+\epsilon}/\sqrt N)$。主特征在两种模数上分别给出 (1) 的两个中心。最终按 $g\mid A$ 及各二进盒相加，得到 $O_\delta(A^{1-\rho(\delta)})$，其中 $\rho(\delta)>0$。[Dirichlet GRH 显式公式，Montgomery–Vaughan §13.2](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7)

## F 的输入状态

| 输入 | 核对结果 |
| --- | --- |
| I1–I3 | 对应归档规约、[D13](016-determinant-range.md) 的原始行恒等式和 [D14](017-switched-center-and-sieve.md) 的 $w$ 严格低模数段。I1 还要用 G4 的 GRH 入口收尾。 |
| I4 | 上述证明覆盖原行的 $v\le A^{1/2-\delta}$，包括 $w>A^{3/4}$。固定余量边界需另归位。 |
| I5 | D13 式 (3) 已对接 $w,v$。DET2 交换自由因子后，有效模数、公因子和积分中心须随之重算。两个指数若取等，须给其他有余量输入。 |
| I6、I6′ | 中央盒已有分离模型与局部中心公式。每个应用还要满足谱窗、两尖点的互素条件和局部中心。单个 $s<1/2$ 无法验证这些条件。原窗的精确 Fourier 分离可能在被称为光滑的变量上产生长频率，需证明光滑范数损失可吸收。 |
| I7 | 目前有互素非对角谱估计。第一次 Poisson 的零频、一般公因子和原行窗口仍须对接。 |
| I8 | 分别认证。P1/P2 需实际模数的密可分支撑。Lichtman 需在每个模数因子上有对应结构与一致性。T2/T3 需验证抽出的变量权重、中心和剩余类，尤其不能拿完整 $d_3$ 的等差数列结果直接计入任意三个截窗光滑因子。 |
| I9–I10、K | 可按 021 定义余集，省去独立的覆盖引理和碎屑枚举前提。若需证明 $\mathcal G$ 的几何界或对 K 使用更窄的指数窗，则另做对应证书。 |

## 021 与 Y19 的余集定义

先在原行中使用有固定余量的 I3、I4 和 I5。可以按顺序剥离这些区域，使前一条估计处理的行只计一次。对余行做精确的权重分解及二进分割。在每个实际盒 $\mathfrak b$ 内用已经核对过原权重和中心的工具。令 $\mathcal G_{\eta_0}$ 为没有任何此类工具以固定余量 $\eta_0>0$ 覆盖的盒。这个定义给出定理 F 所需的分割。等号面、碎屑和未对接的输入所留下的盒都纳入 $\mathcal G_{\eta_0}$。

若给 $k=(A-wj)/v$ 做分割，旧中心需在这个正实数处评估同一个盒的 $k$ 权重，分割恒等式要对正实数成立。设 $\Phi_{\mathfrak b}(\cdots,k)$ 包含盒内的所有因子窗，则该盒的条件中心用同一分解系数加总

$$
\frac1b\sum_{\substack{0<wj<A\\e\mid A-wj}}
 \Phi_{\mathfrak b}\!\left(\cdots,\frac{A-wj}{v}\right).
$$

K 的充分输入，可直接写成在每个 $\mathfrak b\in\mathcal G_{\eta_0}$ 上计数与此中心之差的 $O(A^{1-\rho})$，其中 $\rho>0$ 和常数统一于目标偶数及所有这些盒。固定深度分解后盒数为多对数，故该输入与已证估计合成冻结式所需的 $o(A)$。网格覆盖与逐层预算可用来说明例子。若把 K 缩到 $1/2<s\le 0.93$，还需要证明实际 $\mathcal G_{\eta_0}$ 落在此参数域。

## 给 Claude 的交接

Y19 可把 I4 的严格区间列为原行已有估计，在分解前与 I3、I5 一同剥离。长 $w$ 的证明保留了 $(A,a_0d)$ 的约束，也给出在第 3 步使用的 Wide 素数幂误差。余集按已对接的输入定义。对余集的形状范围或占比另有主张时，再做相应的连续认证。
