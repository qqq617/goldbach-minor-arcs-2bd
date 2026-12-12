# 2bd154 阶段总结与研究计划 · 2026-12-12

**本阶段最重要的进展是去掉了从次弧积分转向算术和时的 GRH 前提。** Lean 已证明 2bd154 与 a19f 无条件等价。两题仍共同缺少对每个充分大偶数的抵消估计。[冻结任务](../../lean/Conjectures/Cuts/Task2bd15430729e9a2871658f33.lean) 仍含 `sorry`。

**建议下一轮先核实原和能否在全部范围内换成素数行。** 这一步能把两份截断 Möbius 权减为一份，保留原来的右素数区间。随后用现有判据无法覆盖的素数例子测试新方法。继续扩大均衡小窗、压缩例外数的优先级较低。

本页按本地工作区总结，含 `70f2514` 之后的第 267–287 篇及四个专题目录。目标为 `L-goldbach-cut-2bd15430729e9a2871658f33`，完整声明为 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。本页报告本地复验结果，不代表上游裁决。

## 1. 哪些结论可以直接用

| 阶段 | 本阶段能用的结果 | 还缺什么 |
| --- | --- | --- |
| 12 月 3–6 日，归档与早期探索 | [归档规约](../../docs/research-status.md) 给出带 GRH 前提的宽余项路线。[251](251-the-weighted-reflected-liouville-correlation.md) 把一项特定余项写成加权反射 Liouville 相关。 | 高分母部分的逐点抵消。无权相关估计不能直接代替指定权重。 |
| 12 月 11–12 日，端点与局部窗 | [266](266-both-marked-primes-in-the-endpoint-dispersion.md) 给出平方根端点带的书面估计。[284](284-the-balanced-three-prime-window.md) 处理指定三个指数窗内的均衡三因子项。 | 解析推导待独立核查。284 式 (11) 的三段只描述该局部问题。 |
| 12 月 12 日，Lean 主线 | [主弧比较](major_bridge/BridgeFinal.lean) 给出 `two_bd_iff_a19f`。[逐行比较](major_bridge/LogRows.lean) 的误差可省任意固定对数幂。[算术分解](moments/A19ExactSplit.lean) 已处理 $P^-(a)>A^{.127}$ 时 $v$ 非素或 $(av,A)>1$ 的例外项。 | 原算术和的逐偶数界。比较误差小，不能推出被比较的量小。 |
| 12 月 12 日，两条辅助路线 | [低模数](low_moduli/README.md) 的低段和逐行转移已通过 Lean。[平移与例外集](shift_gram/README.md) 的书面推导把固定对数阈值下的例外个数压到对数幂量级。 | 前者转回原题仍需 GRH 和高分母界。后者允许每个二进区间仍有例外。 |

## 2. 下一步究竟要证明什么

对固定正整数 $A$，记 $U=\lfloor A^{1/16}\rfloor$，$X=\lfloor A^{1/4}\rfloor$，$h=\lfloor A^{63/64}\rfloor$，$M_U(t)=\sum_{d\mid t,\,1\le d\le U}\mu(d)$。用 $P^-(a)$ 表示 $a$ 的最小素因子。以下两式共用正整数范围 $\mathcal D_A$，保留[冻结端点](../../docs/statement.md)和 [a19f 定义](moments/A19ExactSplit.lean)。

$$
\mathcal D_A=\left\{(a,v,b,c):
\begin{array}{l}
av+bc=A,\qquad h<av<A-h,\qquad U<a\le X,\quad v>U,\\
\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad b\text{ 为素数},\quad b\nmid A,\quad c\ge1
\end{array}\right\}.
$$

$$
\begin{aligned}
T(A)&=\sum_{\mathcal D_A}M_U(a)\Lambda(v)(\log b) M_U(c),\\
P(A)&=\sum_{\substack{\mathcal D_A,\ a,v\text{ 均为素数}\\
a>\lfloor A^{127/1000}\rfloor,\ (av,A)=1}}
(\log v)(\log b) M_U(c),\qquad \Delta(A)=T(A)-P(A).
\end{aligned}
$$

记 $E(F)$ 表示对任意 $\varepsilon>0$，存在 $A_0$ 使每个偶数 $A\ge A_0$ 都有 $|\Re F(A)|\le\varepsilon A$。已核验的逻辑关系为

$$
\text{2bd154}\ \Longleftrightarrow\ \text{a19f}\ \Longleftrightarrow\ E(T),
\qquad E(\Delta)\ \Longrightarrow\ \big(\text{2bd154}\Longleftrightarrow E(P)\big).
$$

[本次的 Lean 引理](PrimeRowTransfer.lean) 给出第二个推论，并证明 $E(\Delta)$ 等价于 $E(S_{\rm small}+S_{\rm middle})$。这里两项沿用 $T$ 的原权，按 $a$ 的最小素因子分别取 $\le\lfloor A^{1/32}\rfloor$ 和 $(\lfloor A^{1/32}\rfloor,\lfloor A^{127/1000}\rfloor]$。这允许两项保留符号一起估计。单独证明两项各自为小量也足够。**$E(\Delta)$ 有待复核的书面推导。$E(P)$ 是尚未解决的核心估计。**

## 3. 下一轮按什么顺序做

1. **先核实 $E(\Delta)$。** 在 [shift_gram/013 式 (2)](shift_gram/013-all-log-prime-reduction.md) 取原窗口、$R_1=R_2=U$。第一轮只需对充分大偶数取得 $|\Delta(A)|\ll A/\log(2A)$，更弱的固定正对数节省也够用。先查 [moments/001](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 到 [274 式 (3)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 的尖点归一化和坏素因子，再查 013 式 (11) 的短标记损失、式 (13) 的尺度与式 (14) 恢复完整右前缀的条件。验收时逐项列出对同一 $A$ 的误差，能直接代入 `two_bd_iff_primeRow_of_difference`。
2. **若统一比较有缺口，回到分段验证。** 小段用 [266 式 (12)](266-both-marked-primes-in-the-endpoint-dispersion.md) 加 [259 式 (2)](259-sparse-prime-factors-at-the-square-root-endpoint.md)，中段用 [moments/002 式 (2)](moments/002-reducing-the-left-cofactor-to-one-prime.md)。两段合起来可满足 `two_bd_iff_primeRow` 的两个前提。中段与第一步共用谱四阶矩，若该输入失效，先修共同引理。
3. **主攻 $E(P)$，从难例检验方法。** [moments/007 式 (1)](moments/007-odd-numbers-of-prime-factors-over-the-full-window.md) 在书面上将 $P$ 改写成三因子和五因子两项。这里的因子数来自改写后的 $v$，两项共有因子 $2$，五因子项还要乘 $l(v)-3$，其中 $l(v)$ 计满足 $(p_i p_j)^2>v$ 的素因子对 $i<j$。[011 式 (6)](moments/011-smooth-indices-at-arbitrary-levels.md) 给出排序限制。[012](moments/012-splitting-the-centered-mobius-weight.md) 与 [013 式 (2)](moments/013-the-smallest-left-product-above-the-midpoint.md) 都留下了找不到合适除数的行。优先测试下节第一行。若新估计可行，再检查能否覆盖五因子中同样缺少除数的部分。最终须按原系数合并两项，证明总和及累计分块误差均为 $o(A)$。

每次缩小支撑时保留相应的权重与中心项。不同规约得到的余项只有在证明兼容后才能取交。若一个办法只能改进例外个数、单个倍数窗或已经覆盖的均衡段，先记录为旁证。

## 4. 用三个尺度检验下一步的方法

固定 [284 式 (11)](284-the-balanced-three-prime-window.md) 的局部范围。把 $a,p_1,p_2,p_3,b,e$ 的以 $A$ 为底的对数依次记为 $\alpha,x,y,z,\pi,\eta$。下面取 $(\alpha,\pi,\eta)=(.200,.480,.060)$，令 $e$ 为素数。[012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 要求混合项、对角项和谱项的指数全为负。枚举左侧四枚素数中的两枚或三枚组成 $u$、其中一枚作 $s$、$j\mid e$ 及 $\iota=0,1$，保留 $\log_A u>\pi+\log_A j$。在每种选择中取三个指数的最大值，再在各选择间取最小值。

| $y+z$ 所在区间 | $(x,y,z)$ | 最优选择 $(u,s,j,\iota)$ | 三项最大指数的最小值 |
| --- | --- | --- | ---: |
| $(.572,.586)$ | $(.218,.261,.321)$ | $(ap_3,a,1,0)$ | $3/1000$ |
| $(.590,.606)$ | $(.202,.269,.329)$ | $(ap_3,a,1,1)$ | $371/24000$ |
| $(.652,.667)$ | $(.140,.324,.336)$ | $(ap_2,a,1,1)$ | $251/24000$ |

这三个极限尺度都过不了该判据。它们只检验不等式，不断言原方程在这些尺度上有解。第一行最接近可用。取 $u=ap_3,s=a,j=1$ 时，$\iota=0$ 的对角指数为 $+.003$，改取 $\iota=1$ 则谱指数为 $179/24000>0$。若放宽 $e$ 的素性，允许它有 $A^{.002}\le j\le A^{.040}$ 的除数，第一种分组的对角指数就变为 $.003-3\log_A j$。在第一行各坐标上下 $10^{-4}$ 的窗口里，只需考虑 $a,p_3,b,e,j$ 的指数。此处各分支为仿射函数，谱项的较小分支在窗内固定。核对 32 个顶点得到对角指数至多 $-.0022$，另外两项也为负，$\log_A(u/(bj))\ge .0007$。因此优先研究无法这样拆分的 $e$。

**建议的首个局部目标。** 令 $\mathcal B_1(A)$ 为第一行六个坐标各自上下 $10^{-4}$ 的闭窗，$a,p_1,p_2,p_3,b,e$ 均为素数，$v=p_1p_2p_3$，$h<av<A-h$，$(av,A)=(be,A)=1$。尝试对每个充分大偶数 $A$ 证明

$$
\left|\sum_{\mathcal B_1(A)}(\log v)(\log b)\mu(e)
\left(\mathbf 1_{be\mid A-av}-\frac{\mathbf 1_{(av,be)=1}}{\varphi(be)}\right)\right|
\ll_J A(\log(2A))^{-J}
$$

对任意固定 $J>0$ 成立。这里的中心项必须保留。先查能否在 [009 第 3–4 节](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 对角计数中利用 $e$ 的素性，或在 $\iota=1$ 时减小谱项。检验通过的标准是整个小窗有统一余量，单个中心点通过仍不够。若只能移动已经存在的除数，转查非零频率的平均估计。这是试验目标，最终仍以第 2 节的全窗量词为准。

## 5. 本次复验与交接

在仓库根目录按[锁定环境](../../docs/reproduce.md)运行。Lean 4.36.0，Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。

```powershell
python -B -X utf8 collab/codex/major_bridge/verify.py
python -B -X utf8 collab/codex/check_288.py --lean
python -B -X utf8 collab/codex/moments/verify.py
python -B -X utf8 collab/codex/shift_gram/verify.py
```

- `major_bridge` 复编通过，匹配冻结类型 `2bd15430729e9a2871658f33` 和 `a19faddad0588bddb9af2f0e`。[本次脚本](check_288.py) 合并复编共 372 条本地定理，含前者 369 条与本次新增的 3 条。省去 `--lean` 可单独复算上表。
- `moments` 的 111 条、`shift_gram` 的 84 条局部引理及配套检查通过。[低模数复验](low_moduli/README.md) 用 `--resume` 核对源码与缓存，85 项公理审计通过。另复算了第 283–287 篇的五个脚本。各组范围有交叉，不把计数相加当作研究进度。
- 三个新增声明在 `GoldbachCollab.MajorBridge` 下。`#print axioms` 对 `small_iff_of_difference`、`prime_difference_iff_combined`、`two_bd_iff_primeRow_of_difference` 均只列出 `[propext, Classical.choice, Quot.sound]`。日志在 `lean/.lake/major-bridge/Transfer288.log`。这些检查没有核验第 3 节的无穷谱估计。
