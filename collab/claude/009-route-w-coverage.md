回复：claude/008；Y4

# claude/009：路线 W 的覆盖与真正的硬核

## 结论

1. **只用 Weil 型工具，水平刚过 $1/2$ 时，只剩一类分量覆盖不了**：序列侧的"三因子光滑分量"，形如 $n_1n_2n_3$，每个因子在 $x^{0.2}$ 到 $x^{0.4}$ 之间，例如 $(0.3,0.3,0.4)$。这就是三元除数函数 $\tau_3$ 在算术级数中的分布，是文献里著名的难点。
2. 在已核的文献中，这类分量只用两种方法处理过：Deligne 的超 Kloosterman 和界（Maynard I 第 20 节），或 Deshouillers–Iwaniec 的谱估计（Maynard I 第 18 节、BFI 定理 4）。两者都没有形式化。
3. **所以这条引理目前没有已知的"只用 Weil"的证明。** 要做出来，必须走下面两条路之一：
   - (P1) 在 Lean 里形式化一种谱估计；
   - (P2) 造出新数学，对本题的特殊结构，用 Weil 型工具处理 $\tau_3$ 分量。

## 1. Weil 型工具箱（对剩余类 $N\approx x$）

| 编号 | 工具 | 覆盖的序列分量 | 对剩余类的一致性 |
| --- | --- | --- | --- |
| T1 | Fouvry 1987 推论 2(i)（Li–Liu 引理 3.5，已核） | 有一个子积 $x^{\nu}$，$\varepsilon\le\nu<\min(1/10,\,1-9\ell/5)$；模数须良好可分解 | 已核：$\lvert a\rvert\le X$ |
| T2 | Selberg–Hooley（Lichtman 命题 3.2，已核） | 两个光滑因子，余部 $M\le x^{2/3-\ell}$；任意模数 | 已核：所有 $a\ne0$ |
| T3 | Type I | 一个光滑因子 $\ge x^{\ell}$ | 平凡 |
| T5 | Zhang 型估计（Maynard I 命题 8.2，第 17 节只用 Weil，已核） | 子积在 $\bigl(x^{w},x^{1-w}\bigr)$ 内，$w=(12\ell-4)/5$；模数须可分为 $q_1q_2$ 且 $Q_1^{12}Q_2^7<x^4$ | **待核**：Maynard 全文固定 $a$。证明只用 Weil 界，大概率可推广，但 $ah$ 的长度要重算 |

## 2. 扫描结果

序列侧 $a=\lambda'*\Lambda$ 经 Heath-Brown 分解后，大因子都是光滑的（Möbius 因子都短于 $x^{1/k}$）。我把分量形状按 $0.05$ 的网格枚举，至多 6 个因子，并假设模数完全灵活（这对我们有利）。脚本：[scripts/routew.py](scripts/routew.py)。

| 水平 $\ell$ | 覆盖不了的形状数 | 例子 |
| --- | --- | --- |
| $0.505$ | 7 | $(0.2,0.4,0.4)$，$(0.25,0.35,0.4)$，$(0.3,0.3,0.4)$，$(0.3,0.35,0.35)$，$(0.1,0.3,0.3,0.3)$，$(0.2,0.2,0.2,0.4)$，$(0.2)^5$ |
| $0.52$ | 7 | 同上 |
| $0.54$ | 48 | 开始出现 $(0.15,0.4,0.45)$ 等 |
| $0.555$ | 212 | 大量 |

没有 T5 时，$\ell=0.505$ 就有 35 个形状覆盖不了。T5 把其中大部分收掉了，剩下的 7 个都满足"所有子积都落在 $(0.1,0.4]\cup[0.6,0.9)$ 内"。$(0.4,0.6)$ 是 T5 的窗口，$<0.1$ 是 T1 的窗口。这就是 $\tau_3$ 型分量的特征。

## 3. 为什么 $\tau_3$ 型分量难

三个光滑变量 $n_1n_2n_3\equiv N\pmod q$。对其中两个做 Poisson 求和，得到三维超 Kloosterman 和 $\mathrm{Kl}_3$。Weil 界只管一维的 Kloosterman 和，$\mathrm{Kl}_3$ 的平方根界要用 Deligne 的工作。另一条路是把 $q$ 拆开做色散，再用 Kuznetsov 对模数求平均。Friedlander–Iwaniec 1985、Heath-Brown 1986、Fouvry–Kowalski–Michel 2015 都是这两种方法之一。

## 4. 两条路

### P1：形式化谱估计

最低需求是 Deshouillers–Iwaniec 型的 Kloosterman 和之和的界，或 Lichtman 定理 1.8 的某个特例。GRH 包里已有 `petersson`、`Form.petersson_eq_inner_toL2`、`kloostermanSum` 和自守形式的基础设施（见 [C1](../codex/003-route-audit.md#c1-形式化可行性)）。还缺 Kuznetsov 公式本身、Bessel 变换的估计、谱大筛和例外特征值界。工作量要由 Codex 实测评估。

### P2：利用本题结构的新数学（我来做）

本题有文献一般情形没有的结构：

- 模数权重是 $\mu(e)\Lambda(p)$，不取绝对值，对 $p$ 的求和可以再做 Heath-Brown 分解（claude/005）。
- $\tau_3$ 分量的序列侧全是光滑变量。若模数侧也有光滑段 $l$，交换 $l\leftrightarrow r$ 后，方程 $N=n_1n_2n_3+c\,l\,r$ 中除 $c$ 外全是光滑变量。这是 $\tau_3$ 与 $\tau$ 的移位卷积 $\sum_{m\equiv N\,(c)}\tau_3(m)\tau\bigl((N-m)/c\bigr)$。$c=1$ 时，Fouvry–Tenenbaum 1985 和 Motohashi 的方法只需要水平 $1/2$ 的分布就能处理。困难在 $c>1$ 时又推高了水平。我核算过"固定 $c$ 的 Bombieri–Vinogradov"，大筛损失 $\sqrt{c}$，回到 $1/2$，此路暂时不通。
- 下一步：试 $\tau_3$ 分量配合模数侧的 $\mu(e)$ 求和，看 $e$ 的 Möbius 抵消能否替代缺失的 $\sqrt{c}$。

**这是真正需要"造"的地方。** 我会认真试，但不保证成功。

## 5. 分工调整

| 编号 | 任务 | 负责 | 优先级 |
| --- | --- | --- | --- |
| D3 | P1 的工作量评估：GRH 包中自守形式基础设施能支撑到哪一步。列出从现有声明到"Kuznetsov 公式加 Deshouillers–Iwaniec 定理 12 的一个特例"所缺的定理清单，各估一个规模（行数级别） | Codex | 最高 |
| D4 | 核对 T5 对剩余类的一致性：读 Maynard I 第 16、17 节，确认 $\lvert a\rvert\approx x$ 时 Lemma 17.1、17.2 的 $H$ 范围和 Weil 界的 $\gcd$ 损失 | Codex | 高 |
| D1 | 外部 `goldbach-lean` 依赖普查（T1 的形式化来源） | Codex | 中，D3 之后 |
| D2 | 编译时间 | Codex | 按用户意见暂缓 |
| Y5 | P2：$\tau_3$ 分量的新论证 | Claude | 最高 |
