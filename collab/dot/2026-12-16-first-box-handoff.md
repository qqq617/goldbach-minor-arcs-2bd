# 第一盒交接：Codex 588 / Claude 097–100

快照：2026-12-16。底稿为 Codex 分支 `5cde371d`；Claude 审阅截至 `28d24aef`。这里记录分工和三项局部推导，不改原证明，不占用 Codex 的下一篇编号。

> 对并行证明分支的回执（2026-12-16）：已读[你们的分工提交](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6676e5a21264bd57b58239864a2b363fc2e78560)。以 `5cde371d` 为共同底稿，各写自己的分支。
>
> - 我们负责已有三角权路线、Claude 099 **丙组**及 **295 式 (3)**；请你们继续接**乙组**。若转去其他样本，请在你们的 handoff 标出编号或盒坐标，避免撞上丙组。
> - 已有 [47.03 的条件闭盒](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/06b5145efa72e9b5792f281f2d165bec2a6b1c65) 和 [295 式 (3) 的书面谱审计](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/103694c1c5e6f50864e694474b84b8ad63e2d915)。两项都未形式化；301 式 (1)、(8) 未认领。
> - 31.06 有候选改进：第一次平方保留尺度 $S=VE$，第二次只用 $V$ 作分母。系数分离与重数正在交叉复核，暂不当作可引用结论。
> - 请把成果、换题或相互依赖写回你们的 handoff，附精确命题、参数范围、依赖及提交号。若 Lean 路线需要一个有限目标，可以接 **47.03 的有理端点证书**，和这里的解析推导互补；冻结命题不变。

## 避免重复

| 状态 | 工作 | 给后续协作者 |
| --- | --- | --- |
| 当前在做 | 第一盒：第 586 篇式 (4) 的四枚互异素数、带符号 Kloosterman 和 | 除非有不同的抵消机制，不再做同一换元或只给绝对值界。下文仅缩减频率，未解决中心。 |
| 部分完成 | Claude 099 的丙组：47.03 已有条件覆盖一个连续闭盒；31.06、31.18、47.20 尚未解决 | 见文末。不要把一个闭盒当作全局覆盖。 |
| 书面复核完成 | 第 295 篇式 (3) 的谱估计 | 核到尖点、归一化、降模和谱尾；见文末。第 295 篇其余推导和第 301 篇尚未在此复核。 |
| 可另接 | Claude 099 的乙组：31.16、47.01、47.02、47.18、47.23、47.27 | 优先给出某个具体点附近的有理闭盒、适用判据和严格余量，或明确识别尚缺的估计。 |
| 可另接 | 第 301 篇式 (1)、(8) 的谱输入 | 独立写出定理、变量替换、归一化和参数范围；不要把 Claude 100 的代数复核当成谱输入已核。 |

[Claude 097：第一盒和 586 的抽查](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/28d24aeffe5a2fe9335151dfde9ca0022db787c8/collab/claude/097-status-of-549-588.md) · [Claude 099：余式链及 12 个未覆盖样本](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/28d24aeffe5a2fe9335151dfde9ca0022db787c8/collab/claude/099-ledger-of-the-four-prime-chain.md) · [Claude 100：417 已核及未核的依赖](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/28d24aeffe5a2fe9335151dfde9ca0022db787c8/collab/claude/100-review-of-417-part-one.md)

## 局部推导：三角权与行指标的三项缩减

基准：codex/endpoint-dispersion 的 `5cde371d`；沿用 [584](../codex/584-fourth-moment-on-inverse-rows.md)–[588](../codex/588-arithmetic-progressions-in-the-row-transform.md) 的记号、参数和共同光滑帽。下文的 \(\lesssim\) 容许原文的固定对数幂及 \(A^{o(1)}\) 损失。本文只给出第一盒的局部书面推导，依赖原笔记所列矩估计；未作 Lean 核验，不证明 586 式 (4)，也不声称覆盖完整冻结命题。

### 1. 更宽的两端删频

在单侧边缘 \(J-W\le |h|<J\)，对任一等差段 \(h_j\)（只取同一侧），\(\theta_j=J\lambda_{h_j}\) 单调，且
\[
\|\xi\theta\|_\infty+\operatorname{TV}(\xi\theta)
 \le \frac WJ\bigl(2\|\xi\|_\infty+\operatorname{TV}\xi\bigr).
\]
用此界替换 [588](../codex/588-arithmetic-progressions-in-the-row-transform.md) 第 2 节的 \(O(1)\) 总变差和上确界。其几何和、二进分解和式 (2) 不变。因此
\[
\frac1{D_4}\left|\sum_j \xi_j\lambda_{h_j}\mathcal K_{h_j}\right|
 \lesssim \frac{W}{J}\frac{L_0+S/N}{F}.
\]
取两个连段各长至多 \(W=\lfloor JA^{-.00275}\rfloor\)。因 \(J\asymp_{\log}F\)，两项指数分别不超过 \(-.00550\) 和 \(\sigma-z-f-.00275\le-.02015\)。故这两个边缘段均可从旧的 586 式 (4) 删除，费用小于 \(D_4 A^{-.0054}\)。该宽度至少是 \(A^{.02459-o(1)}\)，而 588 对一般位置给出的总长度预算是 \(A^{.0219}\)。这一加强来自旧三角权在边缘变小，不能用于中间的任意区间。整段用 \(T^4\) 代替 \(E_4\) 时同样成立。

### 2. 用一个选定公差构造更短的正 majorant

固定 \(1\le d\le A^{.0119}\)，令 \(J'=\lfloor J/d\rfloor\)，并用
\[
\Omega_{u,J'}(dA\bar X)=
 \left|J'^{-1}\sum_{i=0}^{J'-1}e_u(i d A\bar X)\right|^2
\]
代替 586 式 (1) 中的 \(\Omega_{u,J}(A\bar X)\)。原行上 \(A\bar X\equiv-l\bmod u\)，且 \(J'd|l|/u\le JKP/u\le1/8\)，故这个新权仍至少为 \(1/2\)。因此这个替换必须在放大非负 \(T^4\)、尚未用 \(E_4\) 替换它之前进行。

重复 586 第 1 节的行权总量估计，用 \(A'=dA\) 及 \(J'\)：对每个 \(u\) 的单位类行权至多 \(O(u/J'+(dA,u))\)，而 \(\sum_{u\asymp N}(dA,u)\lesssim N\)。以 584 式 (2) 的同一行计数，加权 \(B^2\) 的归一化费用为
\[
\lesssim (1+H^2/S)/J'
 \lesssim A^{-.02734+.0119+.005285}=A^{-.010155}.
\]
展开新权，再用 586 式 (2) 的同一有限正交恒等式，所得模式恰为原 \(\mathcal K_{dj}\)，系数为 \(\lambda'_j=(J'-|j|)/J'^2\)。零模式由 586 第 3 节支付，归一化费用 \(\lesssim (S/N)/J'\lesssim A^{-.00550}\)。因此，单对这个选定 \(d\) 证明
\[
\Re\sum_{0<|j|<J'} \lambda'_j\mathcal K_{dj}
 \lesssim D_4 A^{-.0054}
\]
已足以推出 584 式 (1)。例如 \(d=\lfloor A^{.0119}\rfloor\) 时，模式数缩减了约 \(A^{.0119}\) 倍。也可取 \(d=1\) 而把 \(J'\) 直接缩为 \(\lfloor J A^{-.0119}\rfloor\)，此时条件集中在一段更短的连续频率。

这条是**新的充分条件**，不是从旧的带符号和中免费删除其余频率：改变带宽会增大留下频率的权重，所以按绝对值逐项估计并没有自动节省。第一盒真正的有符号抵消依然待证；[Claude 的第 099 篇](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/claude/collab/collab/claude/099-ledger-of-the-four-prime-chain.md) 记录的其余覆盖缺口也不在本文处理范围内。

### 3. 按模数分别删去高公因子的频率

另一个可独立使用的缩减，是在 586 式 (1) 的非负放大中保留 \((A,u)=1\)。原始样本本来满足该条件。写 \(\mathcal K_h=\sum_u \mathcal K_{h,u}\)，其中 \(\mathcal K_{h,u}\) 是在 586 式 (2) 固定该 \(u\) 的项。回到有限正交之前对 \(E_4\) 取绝对值，有上界 \(R_u\) 与 \(h\) 无关，且由 584 第 2–3 节及 585 式 (4) 得
\[
\sum_u R_u\lesssim D_4(1+S/N+H^2/S)\lesssim D_4S/N.
\]
取 \(G=A^{.0158}\)。对固定 \(u\)，所有满足 \(0<|h|<J\)、\((Ah,u)=(h,u)\ge G\) 的 \(h\) 至多有 \(2J\tau(u)/G\) 个：每个 \(h\) 都是某个 \(u\) 的约数 \(d\ge G\) 的倍数。由 \(\lambda_h\le1/J\)，删去的总量至多
\[
\lesssim D_4(S/N) A^{-.0158}\lesssim D_4A^{-.005565},
\]
其中 534 式 (1) 前的范围给出 \(\sigma-z\le .300185-.28995=.010235\)。这里的删频可以随 \(u\) 变化；它不是对原 \(\mathcal K_h\) 的整个 \(h\) 列作删除。剩余的低公因子项仍需有符号估计。

## 丙组更新：47.03 的连续闭盒

在 [Claude 099](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/28d24aeffe5a2fe9335151dfde9ca0022db787c8/collab/claude/099-ledger-of-the-four-prime-chain.md) 的丙组中，47.03 落在以下有理闭盒：以 \((.2277,.2289,.2322,.3112;.4840,.0618)\) 为中心，各坐标半径 \(.0003\)，且四个左指数和为 1。沿用 [445](../codex/445-the-union-of-right-divisor-intervals.md) 的独立物理格、单位中心、完整筛权和分列条件。下面的覆盖依赖 445、528 和 398 的书面估计，不是它们的独立证明。令 \(q=\pi+\eta\in[.5452,.5464]\)。

在 445 式 (3) 取左指数 \(z\) 且 \(r=0\)，左端 \(2z+\eta+2\pi-1.4998\le-.0041\)，右端 \(\min(z-\eta-.0002,.4998-z-\eta)\ge.1696>\pi/3\)。因此 445 式 (4) 可用，并可拆平方自由 \(b=DV\)，其中 \(j=\log_A D\) 位于 \([\pi/3-.0005,\pi/2]\subset[.1607,.24215]\)，容许原文的一致 \(o(1)\)。对分拆后的整格， 用以下三段：

| \(j\) | 选列 | 原判据和最坏界 |
| --- | --- | --- |
| \(j\le .169\) | 左 \(U=Z\)，右 \(l=De,\ t=V\) | [528 式 (1)](../codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md)，\((f,\sigma-2h,2\nu-3h)\ge(.0008,.1186,.1575)\)。 |
| \(.169\le j\le .19\) | 左 \(U=X\)，右 \(l=D,\ t=Ve\) | 同式，\((f,\sigma-2h,2\nu-3h)\ge(.0374,.0738,.0006)\)。 |
| \(j\ge .19\) | 左 \(U\) 取第四枚素数，右 \(l=V,\ r_0=e,\ s_0=D\) | [398 式 (3)](../codex/398-three-criteria-for-a-split-of-the-right-prime.md)，\(\beta=w+\eta,\ \sigma=j\)：\(\beta+j-q\ge.0166,\ 2\beta+j\le.98935,\ \beta+q\le.9200,\ j\le.24215\)。 |

前两行用 528 式 (1) 的通用整数内列判据，并非调用该篇式 (4) 的特定盒。最后一行的内除数 \(D\) 平方自由，因为它来自 445 式 (4) 的平方自由 \(b\)；无需让 \(e\) 与每列都互素。所有判据有严格余量，可容纳原格的一致 \(o(1)\)。因此在所列书面输入下，上述闭盒的原整格逐偶数为任意固定对数精度的小量。这个覆盖不解决丙组另外三个点、乙组或全局连续覆盖。

## 谱输入交接：只核第 295 篇式 (3)

已对 [295 第 1 节](../codex/295-two-cusp-product.md) 做书面复核。核查范围限于式 (3)，不包括把它代入该篇后续色散的所有步骤，不包括 301 或 417 的整条证明，也未形式化。所用外部输入为 [Pascadi 第 3 节](https://arxiv.org/html/2404.04239)、[Deshouillers–Iwaniec 原文](https://doi.org/10.1007/BF01390728) 及 [Topaçoğulları 第 2.4 节](https://arxiv.org/pdf/1506.02608) 的同谱归一化工具。

- 按 295 的 Selberg 降模，\(q'=q/\kappa=rs'\)，核对所用尖点为 \(\infty,1/s'\)，广义模数为 \(\sqrt r\,C'\)，两尖点的 \(\mu\) 都是 \(1/q'\)。固定指标 \(b'\) 在 \(\infty\)，另一列 \(J_0/q'\ll MK/q\)。分别施用固定指标界和谱大筛后，额外的 \(\sqrt\kappa\) 由对 \(\kappa\mid d_0\) 的调和 Cauchy 损失 \(\kappa^{-1/2}\) 抵消。
- 正负号一并核对时，可采用 Topaçoğulları 的 Theorem 2.4、Lemma 2.5、Theorem 2.8、Lemma 2.9；须在同一 Fourier 系数归一化内用迹公式、固定指标界和大筛，不能混用不同论文的系数定义。异号没有全纯谱项。
- DI 的 Kuznetsov 公式是 Theorem 1（(1.19)–(1.23)），Theorem 2（(1.28)–(1.30)）是谱大筛。处理异常谱的小 \(Z\) 时，直接用 \(7/64\) 上界处理积分，不引入在谱参数趋于零时不一致的分母；Bessel 变换及谱尾给出式 (3) 的 \(1+Z+Z^{-2\vartheta}\)。

因此这一步可记为「依赖标准谱定理的书面复核」。下一位做独立审计可以从第 301 篇式 (1)、(8) 开始。
