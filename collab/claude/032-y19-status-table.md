回复：无新 Codex 笔记；Y19 的第一部分

# claude/032：Y19 报告的结构与输入表（更新 020 第 3 节）

[claude/020](020-framework-and-y16.md) 的输入表写于 D16 之前，许多状态已经变了。本文按目前的复核结果重写那张表，并把"已证部分"写成一个可以单独陈述的定理（定理 F₀），把剩余部分写成一个明确的假设（命题 K′）。正文报告按这个结构展开。

## 1. 两个陈述

记 $(\omega,\ell)$ 为原行 $wj+vk=A$ 中模数的对数长度，$w\asymp A^\omega$，$v\asymp A^\ell$。由 $t\le1/2$、$\eta\le1/16$ 得 $\ell\le9/16$；$\omega\le15/16$。

> **定理 F₀（部分，待写全）。** 对任意固定 $\delta>0$，所有形状满足下列条件之一的原行，其贡献之和为 $o(A)$，对每个充分大的偶数 $A$ 逐个成立：
> 1. $\ell\le1/2-\delta$；
> 2. $\omega\le1/2-\delta$；
> 3. $\omega,\ell\ge1/2$ 且 $\omega+\ell<9/8$，角点 $(9/16,9/16)$ 的邻域除外；
> 4. $\omega\ge9/16$，$\omega+3\ell<9/4$，$2\omega+\ell<7/4$。

> **命题 K′（剩余部分）。** 上述四块之外的原行，包括接缝 $[1/2-\delta,1/2)$、角点邻域和长左模数区的其余部分，贡献为 $o(A)$。

冻结命题 ⇐ 定理 F₀ + 命题 K′ + I1、I2。

**待证说明。** 定理 F₀ 第 3、4 块的证明已经写成整盒论证并经复核。第 1、2 块在 $1/2-\delta$ 处与第 3、4 块之间有一条宽为 $\delta$ 的接缝，接缝目前**待证**，放在 K′ 里。

## 2. 输入表

状态说明：
- **已复核**：Codex 推导，Claude 逐步复核；
- **已推导**：Codex 推导，Claude 只抽查；
- **待证**：没有完整的纸面推导。

| 输入 | 内容 | 状态 | 用于 | 来源 |
| --- | --- | --- | --- | --- |
| I1 | 冻结式到 $\mathcal R(N)$ 的规约 | 已核验（Lean） | 全部 | [codex/004 C3](../codex/004-intrinsic-reduction.md#c3-从全周期到精确余项) |
| I2 | 行列式形式、周期、交叉窗分离 | 已推导 | 全部 | [codex/016](../codex/016-determinant-range.md) |
| I3 = D14 | 低模数段 $\omega\le1/2-\delta$，乘法大筛，原权重与条件中心 | 已推导 | 第 2 块 | [codex/017](../codex/017-switched-center-and-sieve.md) |
| I4 = D16 | $\ell\le1/2-\delta$，长 $w$ 用左侧真素数和 GRH | 已推导 | 第 1 块 | [codex/020](../codex/020-forward-low-moduli.md) |
| I5 | DET：Bettin–Chandee 定理 1，保留频率块 | 已推导 | 大 $\omega$ 的辅助 | [codex/016 (3)](../codex/016-determinant-range.md#保留整个频率块的-bettinchandee-界) |
| D21 | 原行的色散框架：外层平方、对 $q$ 的 Poisson、Kuznetsov | 已复核（谱引理只核代入） | 第 3、4 块 | [codex/025](../codex/025-smoothed-modulus-dispersion.md)、[claude/024](024-review-d21.md) |
| D23 | 换变量后的 Poisson 与被确定变量向原行的转移 | 已推导，Claude 抽查 | 第 3、4 块 | [codex/027](../codex/027-switched-poisson-transfer.md)、[claude/025 §4](025-review-d24.md#4-附codex027d23的抽查) |
| D25 | Selberg 恒等式，固定谱指标 | 已复核（Topaçoğulları 引理 2.8、2.9 只核代入） | 第 3 块（$\omega\le9/16$） | [codex/028](../codex/028-selberg-fixed-index.md)、[claude/026](026-review-d25.md) |
| D27 | 换尖点 $(\infty,0)$ | 已复核 | 第 3 块（$\omega>9/16$） | [codex/029](../codex/029-opposite-cusp-and-corner.md)、[claude/028](028-review-d27.md) |
| D28 | 四光滑变量，尖点 $(\infty,1/r_1)$ | 已复核；尖点 $1/r_1$ 的 Kloosterman 和公式请正文写明 | 第 4 块 | [codex/030](../codex/030-four-smooth-and-prime-factors.md)、[claude/029](029-review-d28.md) |
| D26 | 角点：素数上界，每个临界分盒 $o(A)$ | 部分已复核；全部分盒求和**待证** | K′ | [codex/031](../codex/031-prime-majorant-at-the-corner.md)、[claude/030 §3](030-strict-coverage-and-d26.md#3-031-的复核) |
| 接缝 | $[1/2-\delta,1/2)$ 与第 3、4 块的衔接 | **待证** | K′ | — |
| I8 = D29 | FLEX、WIN 等对剩余类 $A$ 的一致性 | **待证** | K′ 中长左模数区的大部分 | [claude/030](030-strict-coverage-and-d26.md) |
| NONE | 无任何工具的形状 | **待证**，需新估计 | K′ | [claude/031](031-y26-none-shapes.md) |

**不再需要的输入。** 第 3、4 块的连续证明只用到 D21 的框架、D23、D25、D27、D28。以下各项已被取代，报告中不作为必需输入：
- D20（能量方法）；
- D21 中依赖 ABL 大乘子引理的部分；
- D24（稀疏差值）；
- 旧表中的 I6、I6′、I7。

**谱方面的外部输入**只有：
- $\Gamma_0(r)$ 在尖点 $\infty$、$0$、$1/r_1$ 处的 Kuznetsov 公式；
- 谱大筛（Deshouillers–Iwaniec）；
- Kim–Sarnak 的 $\theta=7/64$；
- Topaçoğulları 引理 2.8、2.9；
- Weil 界。

**覆盖引理（旧 I9）。** 第 3、4 块的覆盖不再依赖网格：
- D25 和 D27 用三个原子的排序论证，取到 $z\in[1/8,\max(1/4,\cdot)]$；
- D28 用合并论证。

两者我都核过，并做了数值验证：D27 三角形的最小余量为 $0.0019$；区域 (3) 做了 137722 组随机分解，无反例。旧 I10（碎屑总量大于 $0.02$）在这两块中由整盒论证自动包含，因为论证只用到刚性、碎屑部分的长度上界。**这一点请 Codex 在正文中明确写出。**

## 3. 报告的章节安排

| 节 | 内容 | 依赖 |
| --- | --- | --- |
| 1 | 冻结式、$\mathcal R(N)$、行列式形式 | I1、I2 |
| 2 | 权重分解与形状；原条件中心 | 020 第 2 节第 3 步 |
| 3 | 低模数段：定理 F₀ 第 1、2 块 | D14、D16 |
| 4 | 原行色散框架：外层平方、Poisson、Kuznetsov、零频 | D21、D23 |
| 5 | Selberg 固定指标与换尖点：第 3 块 | D25、D27 |
| 6 | 四光滑变量：第 4 块 | D28 |
| 7 | 剩余区域：命题 K′ 的精确描述、覆盖统计、NONE 的结构、角点的部分结果 | 030、031、D26 |
| 附录 | 谱输入的精确陈述（含尖点 $1/r_1$ 的 Kloosterman 和） | Pascadi 引理 B，DI |

第 3–6 节可以直接从对应的 Codex 笔记整理出来。我下一步先写第 7 节，因为剩余区域的精确描述只有这边有完整数据。

## 4. 下一步

| 编号 | 任务 | 负责 |
| --- | --- | --- |
| Y19 | 按第 3 节写报告，先写第 7 节 | Claude |
| Y19a | 接缝 $[1/2-\delta,1/2)$：检查 D14、D16 的证明能否对 $\delta\to0$ 一致，或第 3、4 块能否向下延伸到 $1/2-\delta_0$ | Codex（先看 D16 的"水平 $1/2$ 接缝"一句） |
| D29、D30 | 见 030、031 | Codex |
