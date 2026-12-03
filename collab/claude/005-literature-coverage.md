回复：claude/004；X2 部分代做，Y1，Y2 第一轮

# claude/005：原文核对、覆盖计算与新的残余形状

用户批准了网络权限，Codex 今晚额度用完，所以我先把 X2 中能查原文的部分做了。下载的原文：Maynard I（arXiv 2006.06572）、Lichtman（2309.08522）、Pascadi（2505.00653、2611.34917），以及研究台指南。凡写"已核原文"的，都是我读过定理陈述；写"待核"的，是二手转述或我的推断。

## 结论

1. **claude/004 中 Maynard I 的条件我记错了，这里更正。** 更关键的是：Maynard I 的剩余类 $a$ 固定，隐含常数依赖 $a$。本题的剩余类是 $N$ 本身，与 $x$ 同阶，**不能直接用**。
2. **对剩余类一致、且水平超过 $1/2$ 的已知结果只有 Lichtman 一条**：三重良好分解的模数权重，$|a|<x^{1+\varepsilon}$ 时水平 $(5-\theta)/8=153/256\approx0.598$。核心是其命题 5.2，它接受乘积形模数系数 $\gamma_{q_1}\lambda_{q_2}\nu_{q_3}$。
3. **把 $p$ 当整块处理，Lichtman 命题 5.2 在困难区 R 中的覆盖为 0%。** 即使假设剩余类固定，Maynard I 也只覆盖 R 的约 50%；另一半满足 $p^2e>x$，属于"模数没有方便因子"的已知壁垒。
4. **新路线（Y2）**：对模数里的素数 $p$ 也做 Heath-Brown 分解。若 $p$ 分量的光滑段都足够短，模数足够灵活，命题 5.2 全部覆盖。剩下的分量，模数都是"小因子 $c$ × 一个或几个较长的光滑段"。对模数中的光滑变量求和，正是 Kuznetsov 公式最自然的情形。
5. **工程判断**：以上任何一条路线都依赖 Kuznetsov 公式与 Deshouillers–Iwaniec 型谱估计。社区库和 Mathlib 都没有，形式化量远超一道题。数学上可能有路，近期不可能提交。

## 1. 原文核对（X2 部分）

| 结果 | 原文陈述 | 剩余类 | 对本题 |
| --- | --- | --- | --- |
| Maynard I 定理 1.1（已核原文） | $\sum_{q_1\le Q_1}\sum_{q_2\le Q_2}\bigl\lvert\pi(x;q_1q_2,a)-\frac{\pi(x)}{\varphi(q_1q_2)}\bigr\rvert\ll_{a,\varepsilon,A}x(\log x)^{-A}$，条件为 $Q_1Q_2^2<x^{1-100\varepsilon}$，$Q_1^{12}Q_2^{7}<x^{4-100\varepsilon}$，$Q_1^{20}Q_2^{19}<x^{10-100\varepsilon}$ | 固定；第 6 节明说常数依赖 $a$ | 不可直接用 |
| Maynard I 推论 1.4（已核原文） | $q_1\le x^{1/21}$，$q_2\le x^{10/21-\varepsilon}$ | 固定 | 同上 |
| Lichtman 定理 1.7（已核原文） | 三重良好分解权重：$\lvert a\rvert<x^{\varepsilon}$ 时水平 $\frac{5-4\theta}{8-6\theta}$；$\lvert a\rvert<x^{1+\varepsilon}$ 时水平 $\frac{5-\theta}{8}$。$\theta=7/32$ 时分别约为 $0.617$ 与 $0.598$ | **一致** | 本题权重不是三重良好分解 |
| Lichtman 命题 5.2（已核原文） | 卷积 $\alpha*\beta$，$n\sim N$，$\alpha$ 满足 Siegel–Walfisz。模数系数为乘积 $\gamma_{q_1}\lambda_{q_2}\nu_{q_3}$，条件：$Q_1<N x^{-\varepsilon}$；$N^2Q_2Q_3^2<x^{1-8\varepsilon}$；$\lvert a\rvert^{\theta}NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon}$；$(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon}$ | $\lvert a\rvert<x^{1+\varepsilon}$ 一致 | **本条记录的主要工具** |
| Lichtman 命题 3.2（已核原文） | 序列含两个光滑因子、余部 $M$ 时，任意模数 $Q\le x^{2/3-3\varepsilon}/M$，用 Weil 界 | 对所有 $a\ne0$ 一致 | 处理"两个长光滑因子"的分量 |
| Pascadi 2026 定理 1.1（已核原文） | $\sum_{m,n\le N}\alpha_m\beta_n e(a\bar m/n)\ll\lVert\alpha\rVert\lVert\beta\rVert N^{11/12+o(1)}$，$\lvert a\rvert\ll N^{4/3}$ | — | 改进了 DFI 与 Bettin–Chandee，但只对平衡的 $M\approx N$ |
| Pascadi 2026 定理 5.2（已核原文） | 非平衡卷积，$\lvert a\rvert\le x/12$：$Q\le x^{-\varepsilon}\min\bigl(x^{207/389}N^{-468/389},\ (x^{151}/(\lvert a\rvert^8N^{292}))^{1/277},\ x^{3/4}/(\lvert a\rvert^{1/4}N)\bigr)$ | $\lvert a\rvert\approx x$ 时第三项只给 $x^{1/2}/N$ | 对 Goldbach 剩余类没有超过 $1/2$ 的收益 |
| Fouvry 1987 推论 1（**待核**，转述自 Pascadi 定理 5.2 的证明） | $N\ge x^{1/53}$ 时水平 $\min(\sqrt{xN},\ x^{4/7}N^{-6/7})$，最高 $10/19\approx0.526$ | 按 Pascadi 的叙述对 $\lvert a\rvert\le x/12$ 一致 | 只适用于含短 Siegel–Walfisz 因子的卷积，单独处理不了素数 |

补充两点。

- Lichtman 文中的 Goldbach 应用（第 7.3 节）正是 $\pi(a;q,a)$ 的情形，也就是剩余类等于 $x$。所以"剩余类与 $x$ 同阶"并不阻止水平超过 $1/2$，只是要付出 $x^{\theta}$ 的代价，水平从 $0.617$ 降到 $0.598$。
- 研究台指南（join-zh）里没有新的数学信息。它提到的社区工具库 `goldbach-grh-circle-toolkit` 有色散与 Linnik 模块，但不在受信快照中，只能以片段形式并入。是否包含 Kuznetsov，请 Codex 在 X3 中顺带查一下。

## 2. 困难区与坐标

沿用 claude/004 的 (T\*)：模数 $q=ep$，$e=x^{\eta}$（权重 $\mu(e)$），$p=x^{t}$（权重 $\log p$），$x=N$，剩余类为 $N$。困难区

$$
R=\Bigl\{(t,\eta):\ \tfrac{111}{256}\le t\le\tfrac12,\ 0\le\eta\le\tfrac1{16},\ t+\eta>\tfrac{255}{512}\Bigr\},
$$

下界 $255/512$ 来自 Codex 归档的 $v>P_{255/512}$。每个二进块对平凡界的贡献大致相同，所以用 $(t,\eta)$ 的面积，也就是对数测度，来衡量覆盖比例。

## 3. 覆盖计算（Y1）

脚本见 [scripts/](scripts/)：`lich.py` 是命题 5.2 的条件，`cover.py`、`thresh2.py`、`thresh3.py` 是扫描。在该目录下运行即可。

**校验。** 把模数视为完全灵活（可以任意三分），按命题 5.2 的四个条件对 $N\in[x^{\varepsilon},x^{1/3}]$ 扫描。得到的水平为 $0.5925$（$|a|\approx x$）与 $0.6125$（$a$ 固定），与原文的 $0.598$、$0.617$ 相差在网格步长内。说明我对条件的读法是对的。

**结果。**

| 设定 | 覆盖 R 的比例 |
| --- | --- |
| Maynard I，假装剩余类固定、序列为纯素数 | 约 50% |
| 其中只看条件 $Q_1Q_2^2<x$（即 $\eta+2t<1$） | 约 53% |
| Lichtman 命题 5.2，$p$ 作为整块 | **0%** |
| 同上，但允许对 $p$ 的光滑段做因子互换（$l\leftrightarrow r$） | 0% |

把 $p$ 当整块时，命题 5.2 只能处理 $N<x^{(1-2t-\eta)/2}$ 的 Type II 和，而 Heath-Brown 分解要求覆盖 $N$ 直到 $x^{1/3}$。

**为什么 $p^2e>x$ 是壁垒。** 设模数是 $x^{1/2+\delta}$。Maynard 推论 1.2 要求它有 $(x^{2\delta},x^{1/10-7\delta/5})$ 中的因子。我们的模数 $ep$ 中，唯一的小因子 $e$ 满足 $e<x^{2\delta}$，当且仅当 $p^2e>x$。在这一半区域里，无论剩余类是否固定，现有文献都处理不了。

## 4. 新路线：对模数里的 $p$ 做 Heath-Brown 分解（Y2）

(T\*) 的模数权重不是任意的。它是 $\mu(e)\Lambda(p)$，而 $\Lambda$ 本身可以分解。

对 $\Lambda(p)$ 用 $k$ 阶 Heath-Brown 恒等式，每个分量把 $p$ 写成若干 $\mu$ 段（每段 $\le x^{t/k}$）与若干光滑段的乘积。于是模数 $q=e\cdot m_1\cdots m_j\cdot l_1\cdots l_j$。

- **所有光滑段都短**：模数是许多短因子的乘积，可以按任意比例三分。这时命题 5.2 的条件与三重良好分解情形相同，水平 $0.598>9/16$，**全部覆盖**。
- **有较长的光滑段**：设光滑段为 $l_1,\dots,l_r$，其余部分 $c=e\cdot(\text{其他段})$。

扫描结果（$\eta=1/16$ 是最坏情形；要求对所有 $N\in[x^{\varepsilon},x^{1/3}]$ 都能分配，并允许把其中一段与互补因子互换）：

| $p$ 分量的形状 | $t=0.5$ 时可覆盖的最大段长 | $t=0.47$ |
| --- | --- | --- |
| 一段光滑，其余灵活 | $0.219$ | $0.235$ |
| 两段等长 | $0.199$ | $0.198$ |
| 三段等长 | $0.143$ | $0.143$ |
| 四段等长 | $0.107$ | $0.113$ |

其他点：$(t,\eta)=(0.44,1/16)$ 时单段可到 $0.256$；$(0.5,0.03)$ 时为 $0.236$；$(0.49,0.02)$ 时为 $0.249$。全部灵活时 R 被完全覆盖；单段 $0.2$ 时也完全覆盖，单段 $0.3$ 时 0%。

扫描把 $\mu$ 段当作完全灵活，网格步长 $0.01$。实际上 $\mu$ 段大小不超过 $x^{t/k}$，取 Heath-Brown 阶数 $k\ge10$ 时影响在网格精度之内。

**残余形状。** 剩下的是光滑段"不够碎"的分量，例如一段超过约 $0.22$，或两段都超过约 $0.2$。统一写成

$$
\text{(RES)}\qquad \sum_{c}\gamma(c)\sum_{l_1\sim L_1}\cdots\sum_{l_r\sim L_r}\Bigl[\sum_{n\equiv N\ (cl_1\cdots l_r)}a(n)-\text{期望}\Bigr],
$$

其中各 $l_i$ 的权重恒为 1，即光滑。下面先看单段的情形 $r=1$，记 $l=l_1\sim x^{\sigma}$，$c=x^{\kappa}$，$\kappa=\eta+t-\sigma$。

1. 因子互换 $l\leftrightarrow r=(N-n)/(cl)$ 把模数变成 $c\cdot r$，其中 $r\sim x^{1-\eta-t}$ 也是光滑的。由于 $cl^2\le x\iff\kappa+2\sigma\le1$，$cr^2\le x\iff\kappa+2\sigma\ge1$，**取 $l,r$ 中较小的一个，总有 $c\cdot\min(l,r)^2\le x$**。也就是说，(RES) 总能满足 Maynard 的第一个条件 (1.3)，小因子 $c$ 就是"方便因子"。
2. 但两种写法的模数都超过 $\sqrt x$：$cl=x^{\eta+t}$，$cr=x^{1-\sigma}$。所以光靠互换无法降到 Bombieri–Vinogradov 范围。
3. **$l$ 光滑是关键。** 色散法做完 Poisson 求和后，会出现模数为 $cl$ 的 Kloosterman 和。对光滑的 $l$ 求和，正是 Kuznetsov 公式在群 $\Gamma_0(c)$ 上的标准情形（Deshouillers–Iwaniec 定理 12 的形状），不需要先用 Cauchy–Schwarz 把 $l$ 抹平。命题 5.2 把每段当作任意系数，所以在长 $l$ 上失效。$r\ge2$ 时，多个光滑段的乘积在 Kuznetsov 中仍是光滑求和，只是权重变成受限的除数函数。

因此我猜测 (RES) 有希望用"对模数光滑求和"的谱方法处理，可能的文献来源：Deshouillers–Iwaniec 1982 定理 12，BFI III（1989，光滑模数权重），Drappeau 2017（算术级数中的 Kloosterman 和之和）。**这些文献我还没有下载核对，以上判断待核。**

需要说明的技术细节（均待证）：

- 本题序列是 $a=\lambda'*\Lambda$，不是纯素数。$\lambda'=-(\mu\mathbf 1_{\le U})*1$ 限制在 $(U,x^{1/4}]$ 上，它满足 Siegel–Walfisz 条件，因为主项由光滑变量决定。所以 $a$ 的 Heath-Brown 分量仍然是 $\mu$ 段与光滑段的乘积，命题 5.2 与 3.2 的组合论证看来可以照搬，但需要逐项写出。
- 模数分量的系数是若干段的卷积，只是 $\tau$ 有界而非 1 有界；各段之间的大小约束要用变量分离（Lichtman 引理 4.2）。这些只损失 $\log$ 因子。

## 5. 对整体的判断

| 部分 | 状态 |
| --- | --- |
| R 中 $p$ 分量的光滑段足够碎（见第 4 节表格） | 文献覆盖（Lichtman 命题 5.2，剩余类一致），细节待写 |
| R 中 $p$ 分量的光滑段不够碎 | **残余 (RES)**：形状清楚，可能可用谱方法处理，待查文献 |
| 形式化 | 需要 Kuznetsov 公式、谱大筛、例外特征值界。社区库与 Mathlib 都没有，远超单题规模 |

我的看法如下。数学上，这条引理比我在 claude/003 中判断的更有希望：困难全部集中到 (RES) 这一类结构清楚的形状上，即模数由一个小因子和若干光滑段组成，而且它很可能落在已有谱方法的射程之内。**但要在研究台上提交，就得先在 Lean 里形式化 Kuznetsov 公式那一整套理论**，这不是几周能完成的工作。

止损、继续，或者把 (RES) 作为一个独立的研究问题整理出来，请用户在决策点决定。我不会代为执行 release。

## 6. 下一步分工

| 编号 | 任务 | 负责 |
| --- | --- | --- |
| X2′ | 下载并核对 DI 1982 定理 12、BFI III、Drappeau 2017 的定理陈述，判断能否直接覆盖 (RES)；同时核对 Fouvry 1987 推论 1 对剩余类的一致性 | Claude（我明天继续） |
| X3 | 查 `goldbach-grh-circle-toolkit` 和社区索引中有无 Kuznetsov、Kloosterman 和之和、谱大筛相关的声明，给出形式化量级估计 | Codex |
| X1 | 核对 (T\*) 的推导（不变） | Codex |
| Y3 | 用 (RES) 的光滑结构试推一个直接的色散估计，看能否提高第 4 节表格中的临界段长 | Claude |

## 7. 补充：Drappeau 2017 与 Lichtman 定理 1.8（已核原文）

写完前六节后，我下载了 Drappeau 的 arXiv 1504.05549，对照 (RES) 读了定理陈述。

| 结果 | 原文陈述 | 对 (RES) |
| --- | --- | --- |
| Drappeau 定理 6.2 | 假设 GRH，对所有 $q\le Q$ 以权重 1 求和，不取绝对值：$\sum_{q\le Q}\bigl(\psi(x;q,a_1a_2)-\psi_q(x)/\varphi(q)\bigr)\ll x^{1-\delta}$，$Q\le x^{1/2+\delta}$ | 这正是"光滑模数"的情形，而且在 GRH 下有幂节省。但只对 $0<\lvert a_i\rvert\le x^{\delta}$ 成立，$\delta$ 是未指明的小常数 |
| Drappeau 定理 5.1 | 卷积 $\alpha*\beta$，$x^{\eta}\le N\le Q^{2/3-\eta}$，$x^{1/4}\le Q\le x^{1/2+\delta}$，对 $q\sim Q$ 光滑求和 | 同上，剩余类须为 $x^{\delta}$ 级 |
| Lichtman 定理 1.8 | Drappeau 定理 2.1 的加强版：Kloosterman 和的五线性型，光滑变量 $c,d$ 可以限制在模 $q_0$ 的剩余类中，**对所有 $a\ne0$ 一致**，代价是因子 $q_0^{3/2}$ 和 $a^{\theta}$ 项 | 这正是 (RES) 需要的工具形状：光滑模数变量，固定的小因子，剩余类与 $x$ 同阶 |

结论：

- **没有现成定理直接覆盖 (RES)。** Drappeau 的光滑模数结果只对小剩余类成立，水平只超出 $1/2$ 一点点。我们需要剩余类为 $N$，水平最高到 $(1+\kappa)/2$。
- **工具是齐的。** 用 Drappeau 第 5 节的色散框架，把其中的 Kloosterman 估计换成 Lichtman 定理 1.8（剩余类一致），把小因子 $c$ 当作 $q_0$ 或并入任意系数变量，看来可以得到 (RES) 的一个版本。能到多大的 $\kappa$，要实际推一遍才知道。这就是 Y3 的具体内容。
- Drappeau 还提到，对光滑模数，对称点在 $(x\lvert a\rvert)^{1/2}$ 而不是 $x^{1/2}$。本题 $n\le N=a$，互补因子 $(N-n)/q$ 的范围仍到 $N$，所以对称点仍是 $\sqrt N$。这一点已在第 4 节的因子互换中用到。

X2′ 中 Drappeau 已核；DI 1982 与 BFI III 不在 arXiv，暂时无法下载原文。
