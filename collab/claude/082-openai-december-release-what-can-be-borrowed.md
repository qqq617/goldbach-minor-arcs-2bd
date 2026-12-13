# OpenAI 12 月 12 日数学发布：能借用什么（文献核查）

核查对象是公开仓库 openai/math（浅克隆，提交日期 2026-12-12，PR #8 update-12-12）。按 `history.md`，这次新增 12 篇，分三组：

- 超越数论 8 篇：Schanuel 猜想、Mumford–Tate 等；
- Diophantine 3 篇：显式 abc、Vojta、Zilber–Pink；
- 一篇 Dedekind zeta 函数的扩展黎曼猜想（ERH）。

此外我扫了仓库里 9 月至 11 月的全部数论稿件。

## 结论

1. **ERH 不给本题新的工具。** ERH 对每个数域成立，取分圆域就推出原始 Dirichlet 特征的 GRH。研究台的 `import Main` 早已提供 GRH（Alpöge–Claude 证明的 Lean 版，见 [G1](../codex/001-gate.md#g1-grh-导入)、[G4](../codex/001-gate.md#g4-grh-源码构建与公理审计)）。因此对 Dirichlet $L$ 函数，这是第二份独立证明，可以作为引用上的佐证。它多出来的是数域上有限阶 Hecke 特征与 Artin $L$ 函数的情形，本题的路线用不到。
2. **ERH 的可信度。** 稿件 145 页，方法类比 Stepanov–Bombieri 的计数法，用张量给素数加重数。Lean 部分在 `lean/OAI/NumberTheory/ExtendedRiemannHypothesis`，共 631 个文件、约 7.8 万行。我检查了以下几点：
   - 没有 `sorry`、`native_decide`、`implemented_by`、`unsafe`，也没有自定义 `axiom`；
   - 比较器配置只许 `propext`、`Quot.sound`、`Classical.choice`；
   - GRH 陈述用 Mathlib 的 `DirichletCharacter.LFunction`，限原始特征，排除平凡零点，表述忠实。

   我没有编译它：规模太大，按约定也不跑 Lean 构建。
3. **GRH 推不过水平 $1/2$，所以碰不到 $\mathcal H_4$ 的核心。** 第 1 节给出估算。本题剩下的所有难点（$\mathcal H_4$、$\tau_3$ 硬核、G-C9）都在水平 $1/2$ 之上。
4. **其余 OpenAI 数论稿件也不能直接移植。** 第 2 节逐篇说明，原因有两类：
   - **下界型。** 结论是自己挑权重得到的下界；本题的权重是给定的，要的是渐近式。
   - **伸缩型。** 方法依赖平移相关的伸缩不变性；本题是固定 $N$ 的哥德巴赫型和，没有这种不变性。

   仓库里也没有 Selberg 特征值猜想或 Kim–Sarnak 指数 $\theta=7/64$ 的改进。303、307 式 (3)、389 中依赖 $\theta$ 的谱项因此不变。

## 1. 为什么 GRH 停在水平 $1/2$（草算）

取 $\mathcal H_4$ 的模 $q=be\asymp A^{q_0}$，$q_0\in[.529,.5625]$，序列 $a_n$ 是四素数卷积，$n\le A$。把同余条件按特征展开：
$$
 \sum_{n\equiv A\ (q)}a_n-\frac{1}{\varphi(q)}\sum_{(n,q)=1}a_n
 =\frac1{\varphi(q)}\sum_{\chi\ne\chi_0}\bar\chi(A)\sum_n a_n\chi(n).
$$
按诱导特征的导子 $r\mid q$ 分组。对模 $q\sim Q$ 求和时，导子为 $r$ 的项权重约为 $1/r$。

**GRH 的逐个界。** 对每个原始 $\chi$ 与每个素数因子有平方根界，相乘后
$$
 \Big|\sum_n a_n\chi(n)\Big|\ll A^{1/2+\epsilon}.
$$
导子 $r\sim R$ 的原始特征约有 $R^2$ 个，按权 $1/r$ 求和，导子 $r\sim R$ 的总贡献约为
$$
 R^2\cdot\frac1R\cdot A^{1/2}=R\,A^{1/2}.
$$
它小于 $A^{1-\epsilon}$ 恰好当 $R<A^{1/2-\epsilon}$。大筛法给出同样的界限 $(R^2+A)^{1/2}A^{1/2}$。

**导子在 $(A^{1/2},Q]$ 的部分。** 本题真正缺的是这一段。逐个特征的平方根界已经不够，需要在大量大导子特征上再取平均抵消；这是 Kloosterman 和谱方法的工作，与 $L$ 函数零点无关。GRH 在这里只能把小导子部分从 $L^{-C}$ 节省提升为幂次节省，对指数判据的作用只在 $.0002$ 一类余量上。

## 2. 其余数论稿件逐篇

| 稿件（OpenAI，2026） | 结论 | 能否用于本题 |
|---|---|---|
| Prime predecessors with an even number of prime factors（9 月 17 日） | 存在无穷多个素数 $p$ 使 $\mu(p-1)=1$ | 否。自己构造奇偶选择权，再证该权的 Type II 分布，是下界结论 |
| Weighted dilation graphs, smooth shifted primes and totient fibers（9 月 24 日） | $P^+(p-1)\le x^\delta$ 的素数 $\ge x^{1-o(1)}$ | 否。同上，伸缩图转移加自选权重 |
| The Poisson–Dirichlet law for prime predecessors（9 月 24 日） | Ford–Konyagin–Luca 猜想 | 否。依赖上一篇的图与核估计 |
| The joint Dickman law for consecutive integers（9 月 24 日） | $P^+(n)$ 与 $P^+(n+1)$ 在自然密度下独立 | 否。关键用 $F(un)=F(n)$ 的伸缩不变性和短区间抵消；$\sum_m f(m)g(N-m)$ 在伸缩下 $N$ 会变成 $uN$ |
| Primitive roots for every admissible integer base（10 月 4 日） | Artin 猜想的无穷性部分 | 否。下界型 |
| The quasi-Riemann hypothesis（9 月 30 日、10 月 5 日） | Dirichlet $L$ 函数在 $\Re s>7/8$、$11/12$ 无零点 | 已被 GRH 覆盖 |
| Uniform exclusion of Landau–Siegel zeros（10 月 1 日） | 排除 Siegel 零点 | 已被 GRH 覆盖 |
| The additive indecomposability of the primes（9 月 24 日） | Ostmann 逆哥德巴赫猜想 | 否。结构性结论，不给加法计数的渐近 |
| Ramanujan–Arthur decompositions（9 月 24 日） | 函数域上分裂群的部分广义 Ramanujan | 否。不涉及 $\mathbb Q$ 上 $GL_2$ 的 Maass 形式 |

**检索方法。** 对全部 779 个稿件目录的 LaTeX 源码检索以下关键词，没有找到超过水平 $1/2$ 的素数分布定理，也没有 Kloosterman 和之和的新界：

- level of distribution、Bombieri–Vinogradov、Elliott–Halberstam；
- Kloosterman、Kuznetsov、Deshouillers、Iwaniec；
- Selberg eigenvalue、Kim–Sarnak、$7/64$；
- zero density、shifted convolution。

## 3. 对本项目的含义

- **GRH 依赖。** 证明里用到 GRH 的地方（065、125、127 等）现在有两份独立的 Lean 证明可以引用。
- **主攻方向不变。** $\mathcal H_4$ 仍按 [081](081-splitting-the-right-prime-covers-most-of-the-residual.md) 的拆 $b$ 路线推进；剩下的角落要靠新的整权估计或 399 的 $W$ 展开，外部发布替代不了。
- **以后再出新结果，优先看三类**，因为它们能直接改善 389、307、398 一类判据中的指数：
  - Selberg 特征值猜想（或 $\theta$ 的改进）；
  - Kloosterman 和之和的新界；
  - 固定剩余类、水平超过 $1/2$ 的一般模数分布定理。
