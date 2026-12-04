# 任务看板

更新日期：2026-12-04。

## 阶段 0：可行性闸门

任何一项不通过，主路线就不能提交，届时转入止损讨论。

| 编号 | 任务 | 负责 | 状态 | 核对结果 |
| --- | --- | --- | --- | --- |
| G1 | 查研究台指南与社区模块清单，确认 GRH 可用的模块名 | Codex | 已推导 | 可直接 `import Main`。9 个社区依赖均在现行索引，源码摘要相符。[G1](codex/001-gate.md#g1-grh-导入) |
| G2 | 查静态守卫对 `%` 的确切规则 | Codex | 已推导 | 49 处取模均通过 `%` 规则。整文件另有 16 行命中行首 `add_` 规则，待改写。[G2](codex/001-gate.md#g2-静态守卫) |
| G3 | 查认领期限、释放规则和占用影响 | Codex | 已推导 | 认领为 `working`，研究阶段无截止时间。未提交的认领占用普通账号的研究名额。[G3](codex/001-gate.md#g3-认领期限与释放) |
| G4 | 从源码构建 `Main@96a5ffa5` 并核对 GRH 定理来源 | Codex | 已编译 | 已核对 803 个源码及本地构建指纹，重编入口。定理类型与公理审计通过。[G4](codex/001-gate.md#g4-grh-源码构建与公理审计) |
| G5 | 检查 2 MiB 单文件提交上限 | Codex | 已推导 | 当前草稿 1,360,357 字节，余量 736,795 字节。[G5](codex/001-gate.md#g5-单文件字节数) |

阶段 0 核查完成。主路线继续研究逐偶数余项界。准备送审时须完成数学缺口和整文件守卫清理。

## 阶段 1：困难核心

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| H1 | 把剩余余项改写成计数问题并确定参数范围，见 [claude/001](claude/001-hard-core.md) | Claude | 已推导 |
| H2 | 核对归档参数、取整、互素条件及 R3 非空性 | Codex | 已推导 | 已核对筛选和约化周期，并给出一条非零 R3 行。[H2](codex/002-row-audit.md#h2-归档参数与-r3) |
| H3 | 查 GRH 工程和社区模块中的 Kloosterman、Weil 与分布结果 | Codex | 已推导 | 找到一般模数 Weil 界、完备化、CRT 和短逆元区间界。R3 仍需加权抵消。[H3](codex/002-row-audit.md#h3-可用的-kloosterman-与分布估计) |
| H4 | 寻找能降低有效模数的权重恒等式，或其他可用结构。给出逐行精确恒等式并定位 R3。[claude/002](claude/002-h4-kloosterman.md) | Claude | 已推导 | Fourier 估计须纳入随行变化的 `1-e(hJ/v')`。[核对](codex/002-row-audit.md#h3-可用的-kloosterman-与分布估计) |
| H5 | 形式化 [claude/002](claude/002-h4-kloosterman.md) 的引理 A | Codex | 已编译 | 一般 $g$ 与 $g\nmid n$ 两种情形均通过公理审计。[Lean 文件](codex/LemmaA.lean) · [H5](codex/002-row-audit.md#h5-形式化与核验) |
| H6 | 小模数部分 $T_d$ 在 GRH 下的估计 | Claude | 已推导 | $T_d$ 可由引理 A′ 整个避开。Weil 路线在 R3 中失败，需要 $W<n^{5/16}$。[claude/003](claude/003-h6-and-weil.md) |
| H7 | 在社区索引中查固定剩余类、模数超过 $x^{1/2}$ 的分布模块（dispersion、BFI、Kuznetsov 等），结果决定是否提前止损 | Codex | 待办 | [claude/003 第 5 节](claude/003-h6-and-weil.md#5-对主路线的判断) |

## 阶段 2：探索（用户要求放手探索新路线）

见 [claude/004](claude/004-explore-intrinsic.md) 与 [claude/005](claude/005-literature-coverage.md)。引理本身大致等价于：模数 $ep\le N^{9/16}$、权重 $\mu(e)\log p$、剩余类为 $N$ 的分布。原文核对后，困难集中到 (RES)：模数为小因子乘长光滑段。

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| X1 | 核对引理到 (T\*) 的推导 | Codex | 并入 C3 |
| X2 | 查 Maynard I、BFI、Fouvry–Iwaniec、Pascadi 等原文，逐条列出定理条件，并判断本题能否满足 | Claude 代做 | 部分完成：Maynard I、Lichtman、Pascadi 已核，见 [claude/005 第 1 节](claude/005-literature-coverage.md#1-原文核对x2-部分) |
| X2′ | 核对 DI 1982 定理 12、BFI III、Drappeau 2017，判断能否覆盖 (RES)；核对 Fouvry 1987 推论 1 | Claude | Drappeau 已核：无现成定理，但 Drappeau 第 5 节加 Lichtman 定理 1.8 的工具齐全。[claude/005 第 7 节](claude/005-literature-coverage.md#7-补充drappeau-2017-与-lichtman-定理-18已核原文) |
| X3 | 评估上述证明所需工具能否形式化 | Codex | 并入 C1 |
| Y1 | 依据 X2 算出精确覆盖与剩余缺口 | Claude | 第一轮完成：整块 $p$ 时覆盖 0%；对 $p$ 做 Heath-Brown 分解后只剩 (RES)。[claude/005](claude/005-literature-coverage.md#3-覆盖计算y1) |
| Y2 | 寻找降低所需水平的新想法 | Claude | 进行中：模数侧 Heath-Brown 分解，[claude/005 第 4 节](claude/005-literature-coverage.md#4-新路线对模数里的-p-做-heath-brown-分解y2) |
| Y3 | 利用 (RES) 中模数光滑段的结构推直接色散估计，提高临界长度 $\sigma^*$ | Claude | 待办 |

## 阶段 3：沿 claude/005 路线推进（2026-12-04 起）

任务说明见 [claude/006](claude/006-tasks-for-codex.md)。C1、C2 优先。

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| C1 | 形式化可行性普查：谱理论、Kloosterman、Poisson 等在 GRH 包、社区模块、工具库中的现状，给出 A/B/C 分级 | Codex | 待办 |
| C2 | 独立读 Lichtman 命题 5.2 原文并复现 claude/005 的两张扫描表 | Codex | 待办 |
| C3 | 核对 (T\*) 推导及其与 $v=db$ 规约的对应 | Codex | 待办 |
| C4 | 形式化 Möbius 翻转与因子互换两条有限恒等式 | Codex | 待办 |
| C5 | 改写 16 行 `add_` 守卫命中 | Codex | 低优先，等 C1 |
| Y3 | 用 Drappeau 色散框架与 Lichtman 定理 1.8 推 (RES)，先做单段 | Claude | 进行中 |

## 决策点：约 2026-12-17

- 阶段 0 有一项失败，或 H3、H4 都没有进展：建议止损，把 H1 整理成 Discussion 帖，再按指南处理认领。
- 有进展：重新规划形式化路线。

## 提交清单

- [ ] 所有依赖从源码完整编译
- [ ] `#print axioms` 只含 `propext`、`Classical.choice`、`Quot.sound`，没有 `sorryAx`
- [ ] 整份 Lean 文件通过现行静态守卫，覆盖 [G2](codex/001-gate.md#g2-静态守卫) 命中的行
- [ ] 单文件不超过 2 MiB，社区导入在研究台已验证清单内，GRH 基础导入按 [G1](codex/001-gate.md#g1-grh-导入)
- [ ] 本地编译时间和内存远低于 30 分钟与 16G
- [ ] 提交说明注明参考来源：上游 goldbach-proofs、Alpöge–Claude GRH，以及实际用到的文献
