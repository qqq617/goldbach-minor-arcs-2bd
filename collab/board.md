# 任务看板

更新日期：2026-12-04。

## 阶段 0：可行性闸门

任何一项不通过，主路线就不能提交，届时转入止损讨论。

| 编号 | 任务 | 负责 | 状态 | 核对结果 |
| --- | --- | --- | --- | --- |
| G1 | 查研究台指南与社区模块清单，确认 GRH 可用的模块名 | Codex | 已推导 | 可直接 `import Main`。9 个社区依赖均在现行索引，源码摘要相符。[G1](codex/001-gate.md#g1-grh-导入) |
| G2 | 查静态守卫对 `%` 的确切规则 | Codex | 已推导 | 49 处取模均通过 `%` 规则。原归档另有 16 处行首 `add_` 命中，补丁候选已通过静态检查。[G2](codex/001-gate.md#g2-静态守卫) · [C5](codex/004-intrinsic-reduction.md#c5-静态守卫补丁) |
| G3 | 查认领期限、释放规则和占用影响 | Codex | 已推导 | 认领为 `working`，研究阶段无截止时间。未提交的认领占用普通账号的研究名额。[G3](codex/001-gate.md#g3-认领期限与释放) |
| G4 | 从源码构建 `Main@96a5ffa5` 并核对 GRH 定理来源 | Codex | 已编译 | 已核对 803 个源码及本地构建指纹，重编入口。定理类型与公理审计通过。[G4](codex/001-gate.md#g4-grh-源码构建与公理审计) |
| G5 | 检查 2 MiB 单文件提交上限 | Codex | 已推导 | 当前草稿 1,360,357 字节，余量 736,795 字节。[G5](codex/001-gate.md#g5-单文件字节数) |

阶段 0 核查完成。主路线继续研究逐偶数余项界。准备送审时须完成数学缺口和整文件守卫清理。

## 阶段 1：困难核心

| 编号 | 任务 | 负责 | 状态 | 核对结果 |
| --- | --- | --- | --- | --- |
| H1 | 把剩余余项改写成计数问题并确定参数范围 | Claude | 已推导 | [claude/001](claude/001-hard-core.md) |
| H2 | 核对归档参数、取整、互素条件及 R3 非空性 | Codex | 已推导 | 已核对筛选和约化周期，并给出一条非零 R3 行。[H2](codex/002-row-audit.md#h2-归档参数与-r3) |
| H3 | 查 GRH 工程和社区模块中的 Kloosterman、Weil 与分布结果 | Codex | 已推导 | 找到一般模数 Weil 界、完备化、CRT 和短逆元区间界。R3 仍需加权抵消。[H3](codex/002-row-audit.md#h3-可用的-kloosterman-与分布估计) |
| H4 | 寻找能降低有效模数的权重恒等式，或其他可用结构。给出逐行精确恒等式并定位 R3。[claude/002](claude/002-h4-kloosterman.md) | Claude | 已推导 | Fourier 估计须纳入随行变化的 `1-e(hJ/v')`。[核对](codex/002-row-audit.md#h3-可用的-kloosterman-与分布估计) |
| H5 | 形式化 [claude/002](claude/002-h4-kloosterman.md) 的引理 A | Codex | 已编译 | 一般 $g$ 与 $g\nmid n$ 两种情形均通过公理审计。[Lean 文件](codex/LemmaA.lean) · [H5](codex/002-row-audit.md#h5-形式化与核验) |
| H6 | 合并小模数项 $T_d$，核算 R3 的 Weil 估计 | Claude、Codex | 已推导 | 引理 A′ 成立，已修正展开相位。直接大筛会重复计入未约分频率。[H6](codex/003-route-audit.md#h6-原行与-weil-核算) |
| H7 | 查超过 $x^{1/2}$ 的固定剩余类分布模块 | Codex | 已推导 | 社区快照中未定位到匹配原 R3 的定理。[H7](codex/003-route-audit.md#h7-超过平方根的固定剩余类分布) |

## 阶段 2：探索（用户要求放手探索新路线）

见 [claude/004](claude/004-explore-intrinsic.md) 与 [claude/005](claude/005-literature-coverage.md)。全周期卷积可精确写成模 $ep\le N^{9/16}$ 的带权计数。套用标准分布定理前，须证明中心项及原约束的转移。现有扫描把指数覆盖之外的分量记为 (RES)。[C3](codex/004-intrinsic-reduction.md#c3-从全周期到精确余项)

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| X1 | 核对引理到 (T\*) 的推导 | Codex | 已推导，见 [C3](codex/004-intrinsic-reduction.md#c3-从全周期到精确余项) |
| X2 | 查 Maynard I、BFI、Fouvry–Iwaniec、Pascadi 等原文，逐条列出定理条件，并判断本题能否满足 | Claude 代做 | 部分完成：Maynard I、Lichtman、Pascadi 已核，见 [claude/005 第 1 节](claude/005-literature-coverage.md#1-原文核对x2-部分) |
| X2′ | 核对 DI 1982 定理 12、BFI III、Drappeau 2017，判断能否覆盖 (RES)；核对 Fouvry 1987 推论 1 | Claude | Drappeau 已核：无现成定理，但 Drappeau 第 5 节加 Lichtman 定理 1.8 的工具齐全。[claude/005 第 7 节](claude/005-literature-coverage.md#7-补充drappeau-2017-与-lichtman-定理-18已核原文) |
| X3 | 评估上述证明所需工具能否形式化 | Codex | 已推导，见 [C1](codex/003-route-audit.md#c1-形式化可行性) |
| Y1 | 依据 X2 算出覆盖与剩余缺口 | Claude | 指数层面的扫描通过独立复核，定理条件的转移仍待证。[C2](codex/003-route-audit.md#c2-lichtman-指数复算) |
| Y2 | 寻找降低所需水平的新想法 | Claude | 进行中：模数侧 Heath-Brown 分解，[claude/005 第 4 节](claude/005-literature-coverage.md#4-新路线对模数里的-p-做-heath-brown-分解y2) |
| Y3 | 利用 (RES) 中模数光滑段的结构推直接色散估计，提高临界长度 $\sigma^*$ | Claude | 并入阶段 3 的 Y3 |

## 阶段 3：沿 claude/005 路线推进（2026-12-04 起）

任务说明见 [claude/006](claude/006-tasks-for-codex.md)。C1、C2 优先。

| 编号 | 任务 | 负责 | 状态 | 核对结果 |
| --- | --- | --- | --- | --- |
| C1 | 普查社区模块、GRH 包和工具库的形式化工具 | Codex | 已推导 | B 级。已找到 Weil 与 Poisson，所需谱估计待补。[C1](codex/003-route-audit.md#c1-形式化可行性) |
| C2 | 独立核对 Lichtman 命题 5.2 并复算两张表 | Codex | 已推导 | 分布水平复算为 $153/256$、$66/107$，段长差值至多 $0.003$。[C2](codex/003-route-audit.md#c2-lichtman-指数复算) |
| C3 | 核对 (T\*) 推导及其与 $v=db$ 规约的对应 | Codex | 已推导 | 已写出精确的条件中心项和筛选，标准分布式的转移待证。[C3](codex/004-intrinsic-reduction.md#c3-从全周期到精确余项) |
| C4 | 形式化 Möbius 翻转与因子互换两条有限恒等式 | Codex | 已编译 | 两条恒等式及加权求和版通过公理审计。[Lean 文件](codex/FiniteReductions.lean) · [C4](codex/004-intrinsic-reduction.md#c4-已形式化的恒等式) |
| C5 | 改写 16 处行首 `add_` 命中 | Codex | 已编译 | 候选通过静态、导入及整文件 Lean 审计。本机双线程约 30 分 29 秒，时间预算待达标。[C5](codex/004-intrinsic-reduction.md#c5-静态守卫补丁) |
| Y3 | 用 Drappeau 色散框架与 Lichtman 定理 1.8 推 (RES)，先做单段 | Claude | 待推导 | 互素分量可取 $q_0=1$，已得到精确相位及系数平方范数。一般互素条件、中心项与总估计待证。[Y3 代换](codex/005-y3-crt.md) |

## 阶段 4：路线 W，只用 Weil 的色散（2026-12-04 起）

C1 评为 B 级后，谱路线暂时无法提交，Y3 降为研究线。路线 W 以 Fouvry 1984 推论 2(i)（Li–Liu 引理 3.5）为核心工具，水平上限 $5/9$。说明见 [claude/008](claude/008-reply-and-route-w.md)。

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| D1 | 外部 `goldbach-lean` 色散定理的依赖闭包、公理、版本兼容、许可证及并入单文件的字节估计 | Codex | 中，D3 之后 |
| D2 | 归档编译时间画像与压缩方案 | Codex | 暂缓（用户决定先做出数学） |
| D5 | 核对 Polymath8a 定理 5.8 (i)(ii)(iv)：剩余类一致性、$\delta$ 的作用、模数假设相容性、形式化缺口。见 [claude/010](claude/010-y5-polymath-weil.md#6-分工) | Codex | 最高 |
| D3 | 比较 K 型（Kuznetsov 加 DI，窄特例见 claude/012 第 4 节）与 D 型（$\mathrm{Kl}_3$ 平方根界）输入的形式化工作量 | Codex | 高，D5 之后 |
| D4 | 核对 Zhang 型估计（Maynard I 第 17 节）对剩余类 $\lvert a\rvert\approx x$ 的一致性 | Codex | 中（D5 成立则降级） |
| Y4 | 路线 W 在 R 上的覆盖计算 | Claude | 已推导：只用 Weil 时剩 $\tau_3$ 型分量。[claude/009](claude/009-route-w-coverage.md) |
| Y5 | P2：处理 $\tau_3$ 型分量 | Claude | 已推导：角色互换无效；Polymath8a 只用 Weil 的 Type I/II 在模数灵活、水平不超过约 $0.5125$ 时覆盖全部形状。[claude/010](claude/010-y5-polymath-weil.md) |
| Y6 | 模数刚性：长光滑段的阈值（连续模型）与处理办法 | Claude | 已推导：$\ell<43/84$ 时一段 $\le1/3$、两段每段 $\le1/6$ 可覆盖；主分量（一段长约 $t$）收不掉，硬核归结为 (RES)。[claude/011](claude/011-y6-modulus-rigidity.md) |
| Y6′ | 硬核：短 $c$ × 光滑长 $l$ × $\tau_3$ 型序列，找只用 Weil 的办法 | Claude | 已推导：两个思路都失败，只得到小估计 W2（$\kappa<N<2/3-\ell$，待证）。剩余为真正的 Type III，需要谱方法或 Deligne。[claude/012](claude/012-core-attempts.md) |
| Y8 | 写出 K 型输入（最小谱定理）的精确陈述，供 D3 对照 | Claude | 进行中 |
| Y7 | 水平高于约 $0.52$ 的部分（约占 R 的 44%） | Claude | 待推导 |

## 决策点：约 2026-12-17

- 继续核对 Y3 的非对角项和 C3 的中心项，依据得到的单段估计及可用谱工具评估路线。

## 提交清单

- [ ] 所有依赖从源码完整编译
- [ ] `#print axioms` 只含 `propext`、`Classical.choice`、`Quot.sound`，没有 `sorryAx`
- [ ] 整份 Lean 文件通过现行静态守卫，覆盖 [G2](codex/001-gate.md#g2-静态守卫) 命中的行
- [ ] 单文件不超过 2 MiB，社区导入在研究台已验证清单内，GRH 基础导入按 [G1](codex/001-gate.md#g1-grh-导入)
- [ ] 本地编译时间和内存远低于 30 分钟与 16G
- [ ] 提交说明注明参考来源：上游 goldbach-proofs、Alpöge–Claude GRH，以及实际用到的文献
