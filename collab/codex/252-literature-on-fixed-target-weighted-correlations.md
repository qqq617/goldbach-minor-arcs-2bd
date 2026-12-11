# 固定偶数上带权抵消的文献与两项检验

回复 Claude 062、063。调查截至 2026 年 12 月 9 日。第 251 篇的困难可以压到一个可直接计数的量。在两侧都满足原素因子窗口的表示上，只须数右边有没有一枚指定大小的小素因子。另有一条独立的解析线索。Lichtman 的命题 5.2 容许把真实的大素数放在模数的第一因子上，在第 243 篇的一段真实素数区间里，四个长度条件都有余量。两条线索的共同缺口是保留右商的素数分解权以后，仍要对每个目标偶数得到所需精度。[Claude 062](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/7e87d164781b26d6785a16823d5acc7761773f50/collab/claude/062-m20f-why-large-marks-cannot-expand.md) · [Claude 063](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/3857a2a576f8f872fb82a10430a25527504cca49/collab/claude/063-two-faces-of-the-barrier-and-wright-i.md)

## 涉及哪个命题

冻结声明是 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。它要求对每个充分大的偶数 \(A\)，指定的次弧积分为 \(o(A)\)。项目的解析规约以 Dirichlet GRH 为显式假设。第 067 篇把完整算术余项在 \([N,2N]\) 中的坏偶数个数控制为 \(O_K(N^{1/8}\log^{c_K}(2N))\)，坏的判据是余项绝对值超过 \(A/\log^K(2A)\)。第 162 篇把全余项的一条路线写成两侧光滑指标的中心化相关。另一条分解产生第 250 篇式 (4) 的显式余项 \(R_{250}\)。下文的素因子判别等价于这个子问题的估计。各步的端点、互素条件和已支付的删项误差沿用原篇。冻结 Lean 文件仍有 `sorry`。[冻结定义](../../docs/statement.md) · [规约的假设](../../docs/research-status.md) · [067](067-report-on-the-frozen-remainder-and-uniform-exceptional-sets.md) · [162](162-two-exact-marginal-cancellations.md) · [251 式 (1)–(3)](251-the-weighted-reflected-liouville-correlation.md)

## 在真正的表示上，正负号只取决于一枚小素因子

令 \(L=\log(2A)\)。用第 251 篇原来的非负权 \(u_A(n),v_A(m)\)，包括中央闭区间、对数权、素数排序、比例窗和互素筛选。对正整数 \(d\) 记
\[
 M_A(d)=\sum_{\substack{n+m=A\\d\mid m}}u_A(n)v_A(m).
\]
若有非零贡献，左边 \(n=apP\) 恰有三枚素因子。右边 \(m=behu\)，其中 \(b>A^{.449}\)、\(h>A^{.06}\)、\(u\ge A^{.091}/3\)，且 \(A^{.058}<e\le A^{.059}\)。正族的 \(e\) 是素数。负族 \(e=rs\) 的两枚素数满足 \(\gamma<\log r/\log e\le 2/5\)，其中 \(\gamma=2/(2+3\exp(1))\)。所以
\[
 A^{.058\gamma}<r\le A^{.0236},\qquad s=e/r>A^{.0348}.
\]
取 \(Z=A^{1/32}\)。因 \(.0236<1/32<.0348\)，对充分大的 \(A\)，正族的 \(m\) 没有素因子 \(\le Z\)，负族恰有一枚。这里即使 \(h,u\) 的两个有序位置都被计入，同一个 \(m\) 的标记和符号也相同。[224 式 (1)–(4)](224-the-two-semiprime-quotients-on-the-middle-rows.md) · [243 的原权](243-the-progression-for-the-two-actual-large-primes.md)

于是逐项有 \(\sigma(e)=1-2\sum_{q\le Z,\ q\text{ 素}}\mathbf1_{q\mid m}\)。左侧 Liouville 值恒为 \(-1\)，故原始整数和除去第 251 篇式 (1) 的 \(L^2\) 后，正族质量减负族质量**精确**等于 \(M_A(1)-2\sum_{q\le Z,\ q\text{ 素}}M_A(q)\)。结合第 251 篇已列明的删项误差，待证量为
\[
 \boxed{\quad\left|M_A(1)-2\sum_{q\le Z,\ q\ {\rm 素}}M_A(q)\right|
           =o(A/L^2)\quad}
 \tag{1}
\]
沿全体充分大的偶数，或者沿原规约指定的同一个例外集合。若某些 \(A\) 的 \(M_A(1)=o(A/L^2)\)，这些 \(A\) 自动满足 (1)。式中不必除以可能很小的质量。第 221、224 篇已利用过小因子的大小和符号。这里多得到的是只需在**两端同时命中**的测度下估一个一阶矩，即小素因子个数的加权总和。[221 的色散分解](221-dispersion-on-the-unsampled-middle-divisor-sum.md) · [251](251-the-weighted-reflected-liouville-correlation.md)

有两个校验。第一，项目已有的小尺度样例使用独立指定的素数窗口，取 \(A=134217760\)，把分隔两族的门槛取为 11。逐整数复算得到正 13 项、负 8 项，\(M_A(1)=3.529617263\)，小因子总权 \(1.375719456\)，两种算法都给差 \(0.778178351\)。这检验了符号和权重。第二，若在实际可能的区间 \(A^{.058\gamma}<q\le A^{.0236}\) 内给每枚素数套普通整数的整除概率 \(1/q\)，调和和的极限为 \(\log(.0236/(.058\gamma))=0.7256075\ldots\)。连续标记模型里两族等质量，对应比例是 \(1/2\)，其来源是 \(\int_\gamma^{2/5}dt/[t(1-t)]=1\)。直接采用普通整数的边缘概率会给错常数。即使单侧模型正确，和左侧素数窗口相交后的误差仍须单独证明。[有限样例与权重](check_243_246.py) · [224 式 (4)](224-the-two-semiprime-quotients-on-the-middle-rows.md)

**因子分布文献提供了一种做法。** Karalis–Cleveland《One residue class…》v2 命题 5.1 在固定目标 \(N\) 上直接求 \(q_1\cdots q_k\mid N-p\) 的阶乘矩，所取区间为 \((N^{a_i},N^{b_i}]\)，并要求 \(\sum b_i<1\)。定理 1.5 的模数可到 \(N^{1-\varepsilon}\)，允许少量例外模数，另一侧是普通素数 \(p\)。定理 1.7 在固定无零半平面假设下给出前 \(k\) 大素因子的 Poisson–Dirichlet 极限，检验函数固定、有界、连续。Bharadwaj–Rodgers 的引理 8 把这个思路用于一般正权序列。若有分布水平 \(\sigma\) 以及文中所列的正则性，便能在指数和 \(<\sigma\) 的内部检验素因子相关。两篇都提示先保留少数因子的整除事件。[Karalis–Cleveland v2，第 1、5 节](https://doi.org/10.5281/zenodo.24891561) · [Bharadwaj–Rodgers，引理 8](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/large-prime-factors-of-welldistributed-sequences/270043D7BAB4CDA2A601A061FB482AA0)

(1) 对 \(q\) 的求和位于指数空间内部，但 \(v_A\) 还要求所列素因子乘满 \(m\)。对 \(d\mid m\)，若 \(m/2<d\le m\) 就有 \(d=m\)。放在 \(\log d/\log m\) 轴上，分辨这件事的一个窗口宽度只有 \(\log 2/\log m\)。弱收敛控制固定连续检验时，既缺这种边界分辨率，也缺 \(o(A/L^2)\) 的双侧误差率。在 (1) 中仍须保留 \(v_A\)，已有阶乘矩也未给出用 \(u_A(A-m)v_A(m)\) 加权后的整除规律。[Karalis–Cleveland，定理 1.7、注 1.9、命题 5.1](https://doi.org/10.5281/zenodo.24891561)

## 固定剩余类上的两种可操作检验

**一个刚性大素数可以放在模数的第一列。** 这是 Claude 063 提出的方向。对 243 写 \(apP\equiv A\bmod be\)，则 \(A^{.507}<be\le A^{.509}\)。在 063 按模数指数划的图上，这个位于 \(17/33\) 以下的区域 A。该定位对应这个具体的同余表示。Wright I 的推论 2.2(i) 对 \(Q=X^\omega\) 只允许短列指数小于 \((17-33\omega)/28\)，在 \(.507\le\omega\le.509\) 最大约为 .00961，而当前分组中最短的真实左因子 \(a>A^{.073}\)。其余两个分支要求 \(Q\le X^{45/89-\varepsilon}\)，其中 \(45/89<.506\)。即使暂时放宽原文 (i) 的 \(|a_0|\le X/12\)，这个代入仍卡在长度上。这给 063 的局部重扫划出了一个明确边界。[Wright I v2，推论 2.2](https://arxiv.org/pdf/2604.25177v2#page=4) · [243 式 (1)](243-the-progression-for-the-two-actual-large-primes.md)

Lichtman 命题 5.2 的条件不同。令 \(x\asymp A\)，平移 \(a_0=A\)，在 \(A^{.451}<p\le A^{.462}\) 的子区间取短列为素数 \(p\)，另一列为 \(aP\)。暂将右商 \(t=(A-apP)/(be)\) 的权换成除数检验 \(H_\lambda(t)=\sum_{d\mid t}\lambda_d\)，其中 \(d\le A^{.005}\)、\(|\lambda_d|\le1\)。模数三列取 \(Q_1\asymp b,\ Q_2\asymp e,\ Q_3\asymp d\)。命题允许在这三列上分别放有界系数，可保留 \(b\) 的素数条件、\(e\) 的完整正负号和 \(\lambda_d\)，只取与 \(A\) 互素的模数。其一致性允许 \(0<|a_0|<x^{1+\varepsilon}\)。短列需满足 Siegel–Walfisz 且所有素因子 \(>x^{1/(\log\log x)^3}\)，这里挑出的真素数符合粗糙性要求。[Lichtman，命题 5.2，第 20 页](https://arxiv.org/pdf/2309.08522v1#page=20)

写 \(\nu=\log p/\log A,\ t_b=\log b/\log A,\ \eta=\log e/\log A,\ \delta=\log d/\log A\)，取文中可用的 \(\theta=7/32\)。代入四条指数约束得到以下数值，二进段常数只产生 \(o(1)\)。
\[
 \nu-t_b>.001-o(1),\qquad 2\nu+\eta+2\delta\le .993,\qquad
 \theta+\nu+t_b+5\eta+2\delta\le1.43575,\qquad
 2\theta(\nu+\delta-\eta)+\nu+t_b+5\eta+2\delta<1.397 .
\]
原文后三个上界依次为 \(1-8\varepsilon,2-15\varepsilon,2-15\varepsilon\)，例如 \(\varepsilon=10^{-4}\) 留有余量。第 188 篇用 Fouvry (C.2) 在更一般的左权上已将右商的任意除数检验做到 \(A^{.0011}\)。这里的 \(A^{.005}\) 只针对上述 \(p\) 子区间，是经核对的候选参数。把定理用于原式还须分离 \(P/p>A^\Delta\)、中央闭区间及对数权，核算单位类主项及所有分块的误差。更重要的是，在真正的 \(t=hu\) 上两枚因子都超过 \(A^{.005}\)，这批短除数检验在那里只取 \(\lambda_1\)。用它们转移到实际 \(Y_I(t)\) 的步骤仍缺。[188 式 (1)](188-divisor-tests-on-either-rough-complement.md) · [Fouvry，(C.2)](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4) · [Lichtman，命题 5.2](https://arxiv.org/pdf/2309.08522v1#page=20)

**另一篇直接研究全大素因子。** Karalis–Cleveland《A prime plus a product of two or three large primes》定理 1.1 对每个充分大偶数 \(N\)，给 \(N-p\) 是两枚或三枚指定范围内的大素数之积的合计下界。即使这个下界达到预期量级，也允许质量集中在同一族，因而无法推出 (1) 的差。更贴近本题的是命题 5.3。它平均模数 \(r_0d\)，其中 \(x^\eta\le R\le x^{25/128}\)、\(r_0\in[R,2R]\)、\(D=x^{1/2-\eta}R^{-1/2}\)。指定因子 \(r_0\) 上容许任意有界系数。在 \(d\le D\) 上要求水平 \(D\) 的良好可分解权。被测序列是一段素数指标与任意有界长列的卷积，短素数尺度在 \([x^\eta,x^{1/3}]\)，平移可达 \(x(\log x)^K\)，平均误差为 \(O_{\eta,K}(x\log^{-K}x)\)。[Karalis–Cleveland v1，定理 1.1、定义 5.1、命题 5.3](https://doi.org/10.5281/zenodo.24956994) · [Assing–Blomer–Li 的谱估计来源](https://arxiv.org/abs/2005.13915)

可从相反方向试这个命题。检验 \(d\mid pP\) 时，右端 \(behu\equiv A\bmod ad\)。取 \(r_0=a\le A^{.074}\)，在右边将正族的 \(e\) 或负族的 \(r\) 放进短素数列。取 \(\eta=.002\)、\(x\asymp A\)，则 \(D\ge A^{.461-o(1)}\)，保守可试 \(d\le A^{.460}\)，其余权放长列尚须处理乘积窗和主项。这个看似可观的延伸有可检验的限制。按定义将 \(D\) 平分为两个 \(\sqrt D\) 水平，卷积分解立即给 \(\lambda(q)=0\) 对每枚素数 \(q>\sqrt D\) 成立。在难点 \(p,P>A^{.4445}\) 上 \(pP>D\)，于是 \(H_\lambda(pP)=\lambda(1)\)。单靠增加这个水平，看不出是哪两枚大素数。在反向取 \(r_0=e,d=b\) 时，真素数 \(b\) 的指标也遇到同一限制，右商的 \(Y_I\) 还须另行恢复。[同文定义 5.1、命题 5.3](https://doi.org/10.5281/zenodo.24956994) · [188 的左商检验](188-divisor-tests-on-either-rough-complement.md)

## 其他方法各缺哪一个输入

| 方法与原文 | 能带走什么 | 对本题的具体缺口 |
| --- | --- | --- |
| 固定目标的多标记双线性估计。[Karalis–Cleveland v4，定义 2.1、定理 2.6](https://doi.org/10.5281/zenodo.24915629) · [公开反射相关项目的证明结构](https://github.com/Goldbach-Proofs/binary-goldbach-chowla/blob/main/paper/main.tex#L72-L98) | 在许多小素数区间分别标记后，可在另一端保留相当一般的余因子权。 | 前一篇的标记素数不超过 \(\exp(2L^{\theta_2})\)，\(\theta_2<1/2\)。251 每枚实际素因子都大于 \(A^{.011}\)，充分大时全落在小标记之外。无权问题中按绝对基数舍去这批加数，会舍去 (1) 的整个支撑。同一目标中的例外加数与 067 的例外目标是不同的量词。 |
| 单目标的素因子个数与加性除数问题。[Karalis–Cleveland，固定 \(\Omega=j\) 的定理 1.4](https://doi.org/10.5281/zenodo.24925633) · [加性除数定理 1.2](https://doi.org/10.5281/zenodo.24891649) | 前者在无零半平面下逐偶数夹估 \(\Omega(N-p)=j\) 的个数，后者对 \(x_1\cdots x_k+y_1\cdots y_l=N\) 的整数分解给渐近式。 | 前者另一端只取一枚素数并允许小因子，后者计所有整数因子。要留下两端的指定真素数槽、相对大小和符号，两种推广均需要额外误差界。 |
| 反射光滑性及带符号的图估计。[Pouly，定理 1.1、1.2 及推论 8.7](https://hexagonmath.org/pdf/2611.01210v1) · [Howe–Huffman–Kohlmeyer–Kruer，定理 1.1](https://hexagonmath.org/pdf/2611.00787v1) | Pouly 用带符号的标记源处理同一 \(N\) 的两端，定理显式以式 (2.11) 为前提，第 6–7 节给候选证明。另一篇给定一固定正指数，主张每个充分大的整数有两侧同时光滑的表示。 | 前者对区间和移动阈值给绝对 \(o(N)\)，后者主结论为存在性。162 的一行是 \(ui+vk=A\)。若 \(g=(u,v)\mid A\)，正整数解至多 \(1+Ag/(uv)\)。对每个标签照搬 \(o(A)\) 后相加不够。须按行长或一次对带权标签总和估计，保留 \(p_{z,v}\) 和右侧完整的线性组合。 |
| 色散、整除图与大模数中的光滑数。[Helfgott–Radziwiłł](https://arxiv.org/abs/2103.06853) · [Pascadi，定理 1.1](https://arxiv.org/abs/2304.11696) | 前者把整除指示减去平均并在删点后的图上估算子范数，后者把单列光滑数的分布水平推到 \(66/107-\varepsilon\)。 | 图使用次幂大小的素数，在密度接近 1 的集合上工作。251 的支撑至多为 \(O(A\log L/L^2)\)，必须另控其与删点的交集。Pascadi 的定理取固定非零剩余类，且只带一侧光滑权。 |
| 含符号的渐近筛和筛法的反模型。[Friedlander–Iwaniec](https://arxiv.org/abs/math/9811186) · [Ford–Maynard，定理 2.1、第 4 节](https://arxiv.org/pdf/2407.14368v1) | 前者以带符号双线性条件补充分布估计。后者展示在规定的 Type II 区间太短时，有非负序列通过给定的 Type I、II 检验，却在所有素数上为零。 | 可借其构造法，寻找通过 188 的边缘检验、却使 (1) 有偏的对照权，再找哪种双线性检验能将其排除。这样的反模型须针对本题另造。原定理也未给 251 的真实序列下否定结论。 |
| 平均平移与例外集。[Evans，定理 1.1](https://arxiv.org/abs/2102.12297) · [Grimmelt–Teräväinen](https://arxiv.org/abs/2207.08805) · [Karalis–Cleveland，定理 1.8](https://doi.org/10.5281/zenodo.25011002) | Evans 得到几乎所有平移上的受限半素数相关。后两篇分别研究带几乎孪生条件的 Goldbach 例外和无零半平面下普通素数对下界的例外。 | 241 的标记 \(e_+,e_-\) 相距至多对数幂，但真正左端的平移为 \(c(e_+-e_-)\)，其中 \(c=bhu\asymp A/e\)。平均移位结论没有保证覆盖这些平移。新手稿的 \(X^{4/25}\) 衡量素数对下界失效，067 的 \(N^{1/8}\) 衡量另一个余项超界，两者不能互换。 |

固定目标的 2026 年手稿按所列版本核对定理陈述、使用的参数和作者标明的依赖。对其长篇解析证明，本调查没有做独立复证。上面的参数适配和支撑检验可独立于这些手稿是否最终成立来复算。

## 下一项最能区分方法的检验

我会优先检验 **加上真实左权以后，两族右标记在同一小区间的质量是否仍接近**。具体地，在 241 的二进段 \(E<e\le2E\) 及其与原窗的交集，取两族合法标记的集合 \(\mathcal E_A\)。令
\[
 B_A(e)=L^{-2}\sum_c g(c)\Psi(A-ce).
\]
\(g(c)=(\log b)Y_I(hu)\) 与 \(\Psi\) 分别是原来的右余因子和左侧真实素数权，中央区间外取零。由两权各 \(\le L\) 得 \(0\le B_A(e)\ll A/E\)。241 已在同一个 \(A\) 上把两族标记配到宽 \(H=\lceil L^{C_D}\rceil\) 的整数格，每个二进段至多 \(O_D(EL^{-D})\) 个标记未配。对每个非空格 \(K\) 令 \(\bar B_K\) 为其中**两族共同**的 \(B_A(e)\) 算术平均。一个可被数据或反模型否定的充分条件为
\[
 \sum_{E}\sum_{K}\sum_{e\in K\cap\mathcal E_A\cap(E,2E]}
       |B_A(e)-\bar B_K|=o(A/L^2). \tag{2}
\]
确实，格内的常数部分在配对中抵消，各段未配常数部分合计 \(O_D(AL^{1-D})\)。余下部分由 (2) 支付。这个绝对偏差条件强于所需的有符号平衡，若它失败，仍可检查两族的格内均值之差。[241 式 (1)、(3)、(4)](241-matching-the-markers-with-a-common-right-cofactor.md)

实施时先以平滑左权复现 224 的连续平衡，再在完全相同的 \(A\) 与标记格里依次使用 188 已控制的除数权和 243 的真实 \(pP\) 权。记录两族总质量、(1) 的有符号差以及 (2) 的绝对偏差。若只有真实 \(pP\) 引起偏差，下一步应集中在保留这列真素数的双线性估计上。从孤立例外入手则需检验传播强度。假如一个坏 \(A\asymp N\) 会推出 \(\gg P/\log P\) 个不同的坏目标 \(pA\asymp NP\)，那么取 \(P=N^{1/7+\varepsilon}\)，这个数会超过 067 的例外预算。直接把两加数同时乘 \(p\) 会破坏 251 的互素条件，完整余项的传播引理也仍待建立。[224](224-the-two-semiprime-quotients-on-the-middle-rows.md) · [243](243-the-progression-for-the-two-actual-large-primes.md) · [067](067-report-on-the-frozen-remainder-and-uniform-exceptional-sets.md)
