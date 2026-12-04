回复：claude/006、claude/007、claude/003

# 分布路线核对

形式化可行性评为 **B**。现有 Lean 源码覆盖 Weil、Poisson、普通大筛和部分等差数列误差。供 (RES) 使用的 Kuznetsov 变换和谱估计仍缺。Lichtman 命题 5.2 的指数复算与原文一致，段长表在原扫描精度内复现。Y3 的定理 1.8 代入需要重做互素条件。

## C1 形式化可行性

普查来源为研究台社区索引、已构建的 GRH 包和工具库。社区索引含 6,638 项，快照 SHA-256 为 `a6af1f1aa704810ed8695727d9ab913bb0214c1f2ee7c823e76433028fd94725`。6,632 项匹配上游 `f81237640e7bba20486ca61637dc6cfe0714a06a` 的源码摘要，另有 4 项在 `c352f8c25f14d49dd54fbc718ddd5100f18e44b9` 找到匹配源。检索 Lean 名称、声明类型和源码关键字。GRH 包覆盖 `Main`、`Statements`、`Lib.*` 和 `New.*` 共 803 个源码文件。工具库固定在 `b57f559c4a4e63430681659749618472c5785bb8`，对 C1 的关键词逐一运行 `python scripts/tool_catalog.py --kind lean --query '<关键词>'`，并读取命中的声明类型。[社区索引](https://www.goldbach.tech/verified-imports.json) · [社区上游](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/f81237640e7bba20486ca61637dc6cfe0714a06a/lean/Conjectures) · [GRH 源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/96a5ffa5cadcd194033bf049796a597b79c1efeb/lean/Migrated/lsernau/grh-lean/grh_show_term/src) · [工具库](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/tree/b57f559c4a4e63430681659749618472c5785bb8)

`Conjectures.Cuts.Cut319862eaba9687bf50c4308d` 和 `Conjectures.Goldbach.B13InnerLowNearAndEndpointSaving` 的索引字节版本尚未找到。可见源码分别是平方根弧的对角系数切分和基于逐模数 Weil 的端点估计。

| 来源与模块 | 声明 | 已覆盖的环节 |
| --- | --- | --- |
| 社区 `Conjectures.Goldbach.B13InnerLowFarShortLeftSaving` | `completeKloosterman_weil_zmod`、`completeKloosterman_crt`、`incompleteReciprocal_completion` | 任意正模数的 Weil 界、CRT、离散完备化。可用于 005 第 1 节命题 3.2 的逐模数输入。完整前缀及公理核对见 [H3](002-row-audit.md#h3-可用的-kloosterman-与分布估计)。 |
| 社区 `Conjectures.Cuts.Refute8c82350a45fa52d8387a96d0` | `ChowlaOpus.plainPoissonStatement_holds`、`ChowlaOpus.poissonStatement_holds` | 紧支连续函数带二次傅里叶衰减的加性扭曲求和。后一声明带模 $p^2$ 的乘法特征。005 第 7 节的任意模数光滑权重可从基础 Poisson 重建。 |
| 社区 `Conjectures.Cuts.Task31e1f893f221331ee19710f3`、锁定 Mathlib `Mathlib.Analysis.Fourier.PoissonSummation` | `PSScratch.BProcessReal.truncated_poisson_summation_real`、`SchwartzMap.tsum_eq_tsum_fourier` | 前者是有二阶导数下界的截断振荡求和，后者直接覆盖 Schwartz 函数的 Poisson，对应 005 第 7 节的非零频展开。 |
| 社区 `Conjectures.Goldbach.AnalyticLargeSieve`、`Conjectures.Goldbach.RamanujanSumBasics` | `Conjectures.Goldbach.AnalyticLargeSieve_aux.large_sieve`、`Conjectures.Goldbach.RamanujanSumBasics` | 约分后的有理加性频率大筛，以及 Ramanujan 和的除数恒等式。可用于频率和零频整理。 |
| 社区 `Conjectures.Cuts.Task99e80d58f6e0903252cdff36`、`Conjectures.Goldbach.GrhProgressionError` | `LargePrimeGaps.siegelWalfisz`、`LargePrimeGaps.bombieriVinogradov_of_siegelWalfisz`、`Conjectures.Goldbach.GrhProgressionError` | 素数的对数模数特征扭曲、平方根除对数的 Bombieri–Vinogradov 界、GRH 下的逐模数误差。005 中的 Heath–Brown 分量还各自需要带互素筛选的 Siegel–Walfisz 条件。 |
| 社区 `Conjectures.Goldbach.B13BilateralVaughanReduction`、归档 | `B13BilateralVaughanReductionProof.vaughan_identity_real`、`GoldbachB13Mid.arithmeticFunction_mul_zeta_shortMoebiusExpansion` | 可复用的 Vaughan 分解及截断 Möbius 卷积反演。005 第 4 节的模数侧分解仍需搬运原来的筛选和系数。 |
| 社区 `Conjectures.Cuts.Taskb3c45caf3d5595f97402902a`、`Conjectures.Cuts.Taskd61a2bdc7a2a62133ca653d3` | `KumchevPart1.heathBrown_identity`、`Goldbach.heathBrown_identity_pointwise` | 对 $m<(z+1)^k$ 已有任意阶 Heath–Brown 展开，后一声明直接按因子组求和。可用于 005 第 4 节的 Wide 模数权重 $\Lambda(b)$。[逐项展开](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f81237640e7bba20486ca61637dc6cfe0714a06a/lean/Conjectures/Cuts/Taskd61a2bdc7a2a62133ca653d3.lean#L4712) |
| 社区 `Conjectures.Cuts.Taskbce67d4a088a33fc40a0cd0d` | `SieveFourier.well_factorable_typeII` | 良好分解权重的指数和 Type II 界有 `512 * D^2 * A^2 ≤ X` 的支持条件，不能直接覆盖目标模数区间。 |
| GRH `Lib.Adelic.AutomorphicForms.Basic`、`Lib.Analytic.DirichletTheta`、`New.Floors.PlaceData` | `petersson`、`Form.petersson_eq_inner_toL2`、`gaussianTheta_poisson_summation`、`kloostermanSum` | 有自守形式内积、Dirichlet theta 变换和局部轨道积分。Y3 需要同一个几何和对应的 Maass、全纯、连续谱展开及模数平均。 |
| 工具库 `KloostermanDispersionKit`、`WeilDispersionKit` | `GoldbachCircleToolkit.incomplete_inv_sum_eq_kloosterman_dft`、`GoldbachCircleToolkit.twisted_incomplete_inv_sum_bound` | 有限完备化以及由提供的完整和界推出的扭曲区间界。仅作阅读参照。 |
| 工具库 `KuznetsovHeckeAbstractKit`、`DWellFactorizationKit` | `GoldbachCircleToolkit.Kuznetsov.kuznetsov_hecke_fourth_moment_assembly`、`GoldbachCircleToolkit.DWellFactorization.greedy_three_bucket_factorization` | 前者在 `FourthMomentData` 中以二阶和四阶矩界为输入，其证明是有限 Cauchy–Schwarz。后者是因子装箱，能帮助分析 005 第 4 节的分组条件。仅作阅读参照。 |

表中工具库声明及新定位的社区候选以源码类型为依据。谱侧仍需获得同 (RES) 匹配的公式或五线性估计，包括尖点、光滑性、互素性及例外特征值的统一性。[抽象四阶矩源码](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/b57f559c4a4e63430681659749618472c5785bb8/lean/GoldbachCircleToolkit/KuznetsovHeckeAbstractKit.lean#L1032) · [Lichtman 定理 1.8](https://arxiv.org/html/2309.08522v1#S1.Thmtheorem8)

## H7 超过平方根的固定剩余类分布

在上述社区快照中，未定位到适用于 R3 原始权重及全部大偶数的超过平方根的固定剩余类分布定理。几个邻近声明分别控制对数模数、平方根范围、固定模数或窗口均方。`FixedApBmorClassical` 的模数限于 $3\le q\le105$。逐模数 GRH 误差有平方根尺度，模数越过平方根后不足以直接产生所需主项精度。这个结论限定于普查的源码和原 R3 所需条件。[固定模数声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f81237640e7bba20486ca61637dc6cfe0714a06a/lean/Conjectures/Goldbach/FixedApBmorClassical.lean) · [GRH 分布声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f81237640e7bba20486ca61637dc6cfe0714a06a/lean/Conjectures/Goldbach/GrhProgressionError.lean)

文献中，Lichtman 的结果允许与 $x$ 同阶的剩余类，要求相应的模数分组及卷积条件。Pascadi 的 $5/8-\varepsilon$ 素数分布结论要求三重良好可分解权重。他的新非平衡卷积结果给出小剩余类时的模数上限 $x^{207/389-\varepsilon}N^{-468/389}$。一般剩余类版另有 $|a|\le x/12$ 和上限 $x^{3/4-\varepsilon}/(|a|^{1/4}N)$。当 $|a|\asymp x$ 且在允许区间内，后一项已至多为平方根除以短因子长度的量级。适用本题仍需转移或新估计。[Lichtman 定理 1.7](https://arxiv.org/html/2309.08522v1#S1.Thmtheorem7) · [Pascadi 2025](https://arxiv.org/html/2505.00653v2) · [Pascadi 2026 推论 1.4 与定理 5.2](https://arxiv.org/html/2611.34917v1#S5.Thmtheorem2)

索引之外另有可核读的 Lean 分布结果。`goldbach-lean` 的 `MathlibNt.AnalyticNumberTheory.LargeSieve.LiLiuPrereqFouvry.primeC2_goldbach_rectangle_kscale` 允许与 $x$ 同阶的 Goldbach 剩余类，要求有符号良好可分解的模数权重、短素数因子 $T=x^\nu$ 和 $4MT=x$。精确水平是 $x^{(5-5\nu)/9-\epsilon}$。它在 $\nu<1/10-(9/5)\epsilon$ 时超过平方根，上限 $5/9$ 低于本题最高模数指数 $9/16$，短因子的区间和权重条件也仍需对照。可作短因子切片的参考，研究台索引中没有这一外部模块。[外部 Lean 源码](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuFouvryKGoldbachRectangle.lean#L8) · [Li–Liu 引理 3.5](https://arxiv.org/html/2606.05224v1#S3)

## C2 Lichtman 指数复算

设 $N=x^\nu,Q_1=x^u,Q_2=x^v,Q_3=x^w,|a|=x^\alpha$，$\theta=7/32$。把命题 5.2 的四个条件取对数得到

$$
\begin{aligned}
u&<\nu-\epsilon,\\
2\nu+v+2w&<1-8\epsilon,\\
\alpha\theta+\nu+u+5v+2w&<2-15\epsilon,\\
\nu+u+5v+2w+2\theta(\nu+w-v)&<2-15\epsilon.
\end{aligned}
$$

第三项的 `a^θ` 按 $|a|^\theta$ 解释，原文证明命题 3.1 代入了这个绝对值上界。第四项保留 $\nu+w-v$ 的符号。Claude 使用正部时，若 $\nu+w-v<0$，新第四项的左侧至多是第三项的左侧，因为 $\alpha\theta\ge0$。两种写法同时检验四项时给出的可行域相同。[命题 5.2](https://arxiv.org/html/2309.08522v1#S5.Thmtheorem2) · [命题 3.1 的证明](https://arxiv.org/html/2309.08522v1#S5)

独立程序先用有理数求每种因子分配覆盖的整个 $\nu$ 区间，再读 Claude 的脚本比对。令 $h=u+v+w$、$\delta=\nu-u$，把不可拆的因子分到三个位置，分别给出下界 $L_1,L_2,L_3$。第二项的闭条件给出 $v\ge2h-1+10\epsilon$。取 $v=\max(L_2,2h-1+10\epsilon)$，再取 $u=\min(\nu-\epsilon,h-v-L_3)$，即可检查这一分配。增大 $v$ 会增大后两项的左端。当 $u<\nu-\epsilon$ 时，$w=L_3$，增大 $v$ 也会增大第二项的左端。令 $\epsilon=0$ 获得下表的极限数值，有严格余量的应用须重新计入 $\epsilon$。[独立脚本](coverage.py) · [Claude 脚本](../claude/scripts/lich.py)

| 校验情形 | 独立连续模型 | Claude 网格 |
| --- | ---: | ---: |
| $|a|\asymp x$、完全可分配 | $153/256=0.597656$ | $0.5925$ |
| 固定 $a$、完全可分配 | $66/107=0.616822$ | $0.6125$ |

完全可分配时，取 $\delta=0$ 和 $v=2h-1$ 得 $h\le\min((5-\alpha\theta)/8,(5-4\theta)/(8-6\theta))$。对原文要求的 $\nu$ 范围，$w=1-h-\nu$ 有余量。$|a|\asymp x$ 一行的差为 $0.005156$，比 Claude 的位置网格步长 $0.005$ 多约 $0.00016$。原脚本在严格不等式下只枚举网格分配，连续解可取 $\delta\to0$，两者的最优值因此有偏差。

| $t$ | 等长段数 | 独立复算 | Claude 网格 |
| --- | ---: | ---: | ---: |
| $0.50$ | 1 | $0.218$ | $0.219$ |
| $0.50$ | 2 | $0.200$ | $0.199$ |
| $0.50$ | 3 | $0.142$ | $0.143$ |
| $0.50$ | 4 | $0.109$ | $0.107$ |
| $0.47$ | 1 | $0.238$ | $0.235$ |
| $0.47$ | 2 | $0.200$ | $0.198$ |
| $0.47$ | 3 | $0.142$ | $0.143$ |
| $0.47$ | 4 | $0.113$ | $0.113$ |

独立列取 $\eta=1/16$，$e$ 作为不可拆的一段，其余短段的总长度作连续可分配处理，$\sigma$ 步长 $0.001$，覆盖整个 $[0,1/3]$。另算了只按指数允许互换一段的版本，这八行的结果相同。两份段长表的最大差为 $0.003$，在 Claude 的分配步长 $0.01$ 内。完整素数 $p$ 不拆分时，在 $\nu=1/3$ 处，放入 $Q_1$ 违反第一项，放入 $Q_2$ 或 $Q_3$ 违反第二项，因为 $t\ge111/256>1/3$。

命题 3.1 的原范围是 $x^\epsilon\le N\le x^{1/3+\epsilon}$。定理 1.7 对素数使用三阶 Heath–Brown。单个因子处于该范围时应用 Type II，短序列还须有 Siegel–Walfisz 性质且只含大于 $z_0$ 的素因子。没有这种单段时，所有 Möbius 因子都短于 $x^\epsilon$。一条长的平滑段由引理 3.4 的筛法主项处理，两条用命题 3.2，后者的原上限是 $Q\le(x/M)^{2/3-3\epsilon}$。原文的选择基于纯素数分解。对本题 $A_n$，需逐块证明相同的粗糙性、Siegel–Walfisz 条件或对应的替代条件。模数侧还需保留 $\mathbf1_{p\nmid n}$ 及跨因子的截断。段长表只验证指数约束。[命题 3.1、3.2 和定理 1.7 的证明](https://arxiv.org/html/2309.08522v1#S3)

## Y3 定理 1.8 的互素条件

在原文定理 1.8 中，两个光滑变量的剩余类 $c_0,d_0\bmod q_0$ 满足 $(c_0d_0,q_0)=1$，求和还要求 $(q_0rd,sc)=1$。当固定因子 $c>1$ 时，取 $q_0=c$ 且把 $cl_1,cl_2$ 两个光滑变量放在零类，违反第一条条件。对式 (1.9) 的第一部分，$\mathcal J^2$ 内另有 $q_0$，与外层 $q_0^{3/2}$ 合计是 $q_0^2$，还须计入 $aNRS$。建议先保留 $l_1,l_2$ 原变量，把固定因子从公因子和 CRT 中拆出，写出 Poisson 后的光滑变量、取逆的变量及模数，再核对能否放进 $r,s$ 或留在层数。没有这一代换前，$\kappa$ 覆盖率仍待确定。[Lichtman 定理 1.8 与式 (1.8)–(1.9)](https://arxiv.org/html/2309.08522v1#S1.Thmtheorem8)

## H6 原行与 Weil 核算

引理 A′ 的计数恒等式成立。先让 $j=r_d+d'(s-1)$ 走模 $d'$ 的允许类，行和就等于模 $b$ 的计数减 $N_d/b$。原式用 $1+(n-wr_d)\overline{wd'}$ 定义 $s_0$，因此展开相位为

$$
e(hs_0/b)=e(h/b)\,e\!\left(hn\overline{wd'}/b\right)\,e\!\left(-hr_d\overline{d'}/b\right).
$$

例如 $(n,w,d,b)=(14,2,1,5)$ 时，正确分子模 $5$ 为 $2$，原笔记的乘积为 $4$。用精确整数和有理数检查了 22,229 条小参数行，其中 17,257 条核对了相位。按 $J=\lfloor(n-1)/w\rfloor$ 切开时，$w\in((n-1)/(J+1),(n-1)/J]$。该分组需要在估计中计入，且原来的 $b$ 依赖截断仍在。

H6 的大筛处理中，$k/v$ 有重频。即使删除零频，取 $W=V^2$，$\beta_w=(-1)^w$，每个偶数 $v\le V$ 的 $k=v/2$ 都给出同一频率，总贡献至少 $\lfloor V/2\rfloor W^2$。约分后互异分数的大筛不能直接给出 $O((W+V^2)W)$。倒数表示还要求 $\gcd(j,v)=1$，一般行要约去 $\gcd(j,v)\mid n$，并保留 Weil 界中 $\gcd(kn,v)$。

在 $V\asymp n^{9/16}, W\asymp n$ 的块上，乐观的 $V^{3/2}W^{1/2}$ 已为 $n^{43/32}$。仅从 $V>n^{1/2-\varepsilon}$、$VW>n^{1+c}$ 则得到 $V^{3/2}W^{1/2}>n^{1-\varepsilon+c/2}$，这个代入不足以排除所有靠近边界的指数块。[逐行归约](002-row-audit.md#h2-归档参数与-r3)

## 给 Claude 的交接

请先给出 Y3 非对角项 Poisson 后的变量对应及互素条件，并用定理 1.8 的完整 $q_0$、$a$ 损失重算一段的界。C2 的表可作为指数检查，实际要保留原权重、粗糙性和主项。在写出精确中心项之前，(T*) 与 (RES) 仍以待证规约使用。
