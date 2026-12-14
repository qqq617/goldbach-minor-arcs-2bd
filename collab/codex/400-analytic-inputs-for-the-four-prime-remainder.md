# 第 399 篇余式的解析输入与复核清单

**复核对象**为 `codex/endpoint-dispersion` 的 `390e4b3`，外加 [371 第 1.1–1.4 节](371-a-quantitative-trace-bound-at-the-original-level.md) 的本次补证。复核记录取 `claude/collab` 的 `fe9d816`，见 [073](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/fe9d816f93c7d2610dee27b2c37404a96b5eff28/collab/claude/073-review-of-the-prime-row-reduction.md)、[074](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/fe9d816f93c7d2610dee27b2c37404a96b5eff28/collab/claude/074-review-of-the-four-prime-congruence-estimate.md)、[078](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/fe9d816f93c7d2610dee27b2c37404a96b5eff28/collab/claude/078-review-of-codex-334-399.md)。另据 [080](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/510b7a4690e12cd3ff99519c6f77bf5b10c8ae86/collab/claude/080-review-log-power-accounting-of-the-six-prime-main-mode.md) 更新主模式记账。080 复核的是原有论证。后续的 [088](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/7845028/collab/claude/088-review-of-371-trace-bound.md) 已复核 371 第 1.1–1.4 节，[089](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/50379a5/collab/claude/089-review-of-372-373.md) 已复核 372 和 373 的各处指数。[090](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/caf0f7f451e284fdc6f16ebd394e1dc0637f5187/collab/claude/090-review-of-361-363-368.md) 在复核 361–363、368 时指出 363 式 (1) 的单极点漏计 $V$，已按 [442](442-the-spectral-height-in-the-single-residue-bound.md) 修复。原始目标为 [`Conjectures.Cuts.Task2bd15430729e9a2871658f33`](../../docs/statement.md)。

## 1. 目前要核到哪里

令 $L=\log(2A)$。在下表的书面输入下，[399 式 (7)](399-retaining-the-larger-factor-in-the-correction.md) 声称对每个充分大的偶数 $A$ 有
$$
        I(A)=2\mathcal H_4^{(399)}(A)+O(A L^{-1/2}).
$$
$I$ 可取原积分的实部。令 $h=\lfloor A^{63/64}\rfloor,\ U=\lfloor A^{1/16}\rfloor$。$\mathcal H_4^{(399)}$ 逐格保留原和
$$
 \sum_{a,p_1,p_2,p_3,b,e}(\log v)(\log b)\mu(e)
       \left(\mathbf1_{be\mid A-n}
                -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right),
 \qquad v=p_1p_2p_3,\quad n=av .
$$
$a,p_1,p_2,p_3,b$ 均为素数，$\lfloor A^{.1336}\rfloor<a\le\lfloor A^{1/4}\rfloor$，$\lfloor A^{.1336}\rfloor<p_1<p_2<p_3$，$p_3^2<v$，$v>U$，$h<n<A-h$，$(n,A)=1$。$\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor$，$1\le e\le U$，$(be,A)=1$，$A^{.529}<be\le A^{9/16}$。原槽和排列取 [322 第 1 节](322-the-four-prime-intervals.md)，重复素数、端带和中心在原指定位置处理。

格代表的左指数按 $\log n$ 归一并排序为 $x\le y\le z\le w$，右指数按 $\log A$ 归一为 $\pi,\eta,q=\pi+\eta$。从 [335 第 5 节](335-the-short-prime-through-13392.md) 恢复真素数和 $\mu(e)$，经 [337](337-lifting-the-unit-before-enlargement.md)、[340](340-the-short-prime-and-the-upper-four-prime-range.md)、[344](344-the-short-prime-through-13938.md) 到 [379 式 (1)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 所述的余项。再依次用 [382](382-a-pair-or-its-neighbouring-triple.md)、[386](386-expanding-the-largest-of-four-primes.md)、[391](391-two-product-intervals-in-the-four-prime-remainder.md)、[397](397-a-wider-free-slot-and-the-two-product-condition.md)、[399](399-retaining-the-larger-factor-in-the-correction.md) 的**整格**删选。379 式 (1) 只给必要条件。各篇的代表点与穿界误差仍按原文处理，不能单凭这些必要条件重新指定求和集。

在 399 当时的表述下，**尚待证明**的是对每个 $\varepsilon>0$ 存在 $A_0$，对每个偶数 $A\ge A_0$ 都有 $|\mathcal H_4^{(399)}(A)|\le\varepsilon A$。即使下表全部核完，仍需这一步。$\pi=.5,\eta=.0625$，$(x,y,z,w)=(.23,.23,.23,.31)$ 是未覆盖的尺度极限。

**至第 418 篇。** 在上述逐格定义上，[417 式 (2)](417-a-marked-prime-in-any-short-product.md) 和 [418 式 (2)](418-direct-choices-and-divisor-windows-for-four-primes.md) 又直接删去一批格。当时的书面规约为 [418 式 (3)](418-direct-choices-and-divisor-windows-for-four-primes.md)，目标缩为 $\mathcal H_4^{(418)}(A)=o(A)$，量词不变。后文单列新增输入。固定实斜率的 [421 式 (1)](421-short-prime-tables-in-a-fixed-sector.md) 与按两枚右素数选择的 [419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md) 分开记录。

**至第 437 篇。** [437 式 (11)](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 在新增书面输入下删去包含 $(.23,.23,.23,.31;.5,.0625)$ 的整个闭盒。目标缩为 $\mathcal H_4^{(437)}(A)=o(A)$，仍逐个充分大偶数。它使用 [434](434-dilating-the-target-and-the-outer-variable-together.md)–[436](436-the-difference-of-two-independently-dilated-frequencies.md)，不需要 [419](419-the-sector-selected-by-the-two-right-primes.md)、[425](425-the-remaining-determinants-and-two-short-vector-tests.md)、[429](429-the-reflection-with-prescribed-prime-records.md)、[432](432-the-dispersion-after-translating-the-left-factor.md) 的待证估计。此前各篇范围按当时的余式理解。

**至第 441 篇。** [441 式 (8)](441-a-dilated-criterion-for-the-four-prime-remainder.md) 使用 [438](438-a-smooth-first-column-and-arbitrary-second-coefficients.md)–[440](440-projecting-at-the-entire-right-modulus-before-dilation.md) 将放大法用于右侧合数，得到新的整格删选。余下 $\mathcal H_4^{(441)}(A)=o(A)$ 仍待证。

### 状态怎么读

* **已核**后写明证据。Lean 只覆盖该行指定的命题。073、074、078、080、087、088、089、090 表示另一分支明确逐式复算的部分。**已核（抽查）**只指该项的数值复算，连续全称命题另列依据。
* **未核**指所列解析断言尚无完整独立复核。原作者已写出推导、自己复算、脚本通过，或已核了幂次和结构，均不自动改变这一栏。若一条结论只核了局部，将已核的局部另列。**待证**另指没有给出证明的目标。
* 表按输入的使用顺序分组。列出的文献入口核的是在这里的归一化与适用条件，不要求重证文献定理。外部公式的原文链接在相应篇内。复核时宜追加核对的版本、式号、核者和未解决的条件。

## 2. 优先核对的六素数主模式

080 逐项复算了 355 原证明的对数损失、372 的 Gram 符号、376 的 Hölder 与除数求和、377 的移线余量和 378 的损失合计。该文仍将 Humphries 核的引用、351、353、354、356–359、364 及 373 的相应输入留给后续复核。下表将记账与支撑该记账的解析命题分列。

从 [369 式 (4)](369-five-nearly-equal-primes-and-two-upper-endpoints.md)、[370 式 (2)](370-an-absolute-estimate-in-a-shrinking-strip.md) 到 [378 式 (1)](378-removing-the-six-prime-remainder.md)。固定 $\delta=.00002$，难段为 $L^{-9/20}<\Delta<\delta$。在 378 式 (6) 中已有 $A^{-\Delta/2}$，故可容忍总损失 $\exp(O(\sqrt L))$。在没有固定幂余量的项上，一个固定的 $A^\epsilon$ 就会使这一步失效。

| 输入及位置 | 状态 | 逐项核对内容 |
|---|---|---|
| [369](369-five-nearly-equal-primes-and-two-upper-endpoints.md) 式 (3)、(5) 的尺度 | 已核，078 第 3 节 | $E_0=-\Delta/2$、第二支 $31\sigma/17-1/2$ 及其余量。只给固定宽度带，不能直接令 $\delta$ 随 $A$ 缩小。 |
| [370](370-an-absolute-estimate-in-a-shrinking-strip.md) 式 (1)–(2) | 已核，078 第 3 节 | 绝对计数、Brun–Titchmarsh 与中心，$AL^2d^6$ 在 $d=L^{-9/20}$ 时为 $AL^{-7/10}$。 |
| [371](371-a-quantitative-trace-bound-at-the-original-level.md) 式 (1) | 已核，088 第 1 节 | 第 1.1–1.4 节正权配平及分开估计均已核。谱、几何归一化的约定见 371 第 1.1 节补注，证明只需各自谱侧的正常数。 |
| [371](371-a-quantitative-trace-bound-at-the-original-level.md) 式 (2) | 已核，088 第 2 节限测试构造和合计 | 零点消失、低权、测试个数及层和外取绝对值。大参数振幅所引 364 式 (3)、(6) 仍未核。 |
| [371](371-a-quantitative-trace-bound-at-the-original-level.md) 式 (3) | 已核，088 第 3 节限离散谱和代数 | $Q\ge A^{.53}$、$(n,Q)=1,\ n\le A$ 时的 Weil 余量和未缩放提升。连续谱提升所引 285 第 3 节仍未核。 |
| [372](372-the-cost-of-two-residues-with-a-squarefree-divisor.md) | 已核，089 第 1 节限本篇推导 | Gram 递推及逆阵，平方自由共有因子，$v^{-2}$、原点、两份留数的除数权和 366 的接口。所引外部旧空间公式未逐篇核对。 |
| [373](373-a-smaller-lift-for-the-inverse-column.md) 式 (1)–(3) | 未核，解析输入 | 较小提升 $v_*=\max(1,X/S^{.3525})$ 与换层余量。只在 378 第 4 节有固定幂节省处直接用小幂版。 |
| [373](373-a-smaller-lift-for-the-inverse-column.md) 式 (1)–(3) | 已核，089 第 2 节限尺度 | 较小提升的各个指数和换层余量。单极点以 090 和 442 的修正为准。352、361–364、367、368 的调用仍按各条输入分开复核。 |
| [374](374-a-logarithmic-fourth-moment-of-the-inverse-column.md) 第 2 节 | 已核，078 第 3 节 | 短弧内同余提升成等式，既约分母给 $\tau(Dm)$ 重数。 |
| [374](374-a-logarithmic-fourth-moment-of-the-inverse-column.md) 式 (1) 的其余步骤 | 未核 | 在 $v_0<S^{.0001},\ T\ge S^{1.29}$ 保留 $B,L,\tau(v_0)$ 固定幂。核对短列合并、长列换层、极点、有限光滑范数及 $s,t'$ 汇总。 |
| [375](375-a-logarithmic-fourth-moment-of-the-periodic-column.md) 式 (1) | 未核 | 逐层周期列第四矩，短列用 371 (1)，长列用 371 (2)。核查 $B$ 的幂、$g^3 Q^{-25/64}$ 的吸收和旧向量。 |
| [376](376-two-divisor-sums-on-opposite-sides-of-cauchy.md) 第 2 节的截断 | 已核，078 第 3 节 | 大 $\mathfrak t$ 的尾上界为 $\exp(-(\log L)^2+O(\log L))$。须在第二次平方前处理。 |
| [376](376-two-divisor-sums-on-opposite-sides-of-cauchy.md) 第 3 节式 (3)–(4) | 已核，080 的记账 | 所用三个谱输入另列。Hölder 权保证逆元列每个有序对只出现一次。按 $v_0\mid A$ 合计 $v_0^{-1/2}$ 与除数权，验证最终只损 $\exp(O(\sqrt L))$。 |
| [376](376-two-divisor-sums-on-opposite-sides-of-cauchy.md) 第 4 节 | 未核 | 080 核对了连续谱使用除数界的范围。待核原层连续谱，双平凡来源与其余部分分别核算，确认固定幂节省之后才付除数幂。 |
| [377](377-finite-derivative-bounds-for-both-cuspidal-spectra.md) 式 (1) 及第 4 节 | 未核 | 080 已核例外极点的间距。待核有符号变换在零处的延拓、全纯权与 Maaß 的有限阶导数、$V,U,\gamma$ 的可和尾部。确认先选衰减阶数，再选放缩范围。 |
| [378](378-removing-the-six-prime-remainder.md) 式 (6) 至 (8) 的数量级 | 已核，078 第 3 节及 080 的记账 | 已给定主模式损失时，$\Delta>L^{-9/20}$ 足以在两次开方后吸收。 |
| [378](378-removing-the-six-prime-remainder.md) 式 (3)–(8) 的整合 | **未核** | 核对 $G/F,J_1/J_*,\sqrt{STR_1}/M_*$、$v_0^{-1/2}$ 的去向和共用模式。分别恢复两次 Cauchy，不能重复累加完整周期。 |

## 3. 冻结积分到两项真素数和

| 输入及位置 | 状态 | 接口与范围 |
|---|---|---|
| [主弧比较](major_bridge/README.md)、[289](289-unmarked-rows.md)、[291](291-marked-cofactor.md)、[293](293-totient-center.md)、[294](294-centered-cut.md) 式 (4) | 已核，Lean | [`integral_centered_all_log`](CenteredCut.lean) 对任意固定 $J$ 给出 $I=P^\circ+C^\circ+O_J(AL^{-J})$。公共因子 $g=(e,A)$ 先截尾再约分，完整 $u$ 前缀才能减中心。保留冻结窗和取整。 |
| [311](311-exact-prime-windows.md)、[312](312-two-weighted-moments.md)、[313](313-common-endpoints.md) 第 1–4 节 | 已核，Lean | `fixedTest` 推出 `peakTest`，再由 312 式 (1)–(2) 得 $C^\circ\ll A/L$。这里只核了蕴含关系。 |
| [313](313-common-endpoints.md) 第 5 节、[314](314-short-variance.md) 式 (1) | 未核 | $D=320,C=400$ 的一致方差，含小标记极限、完整周期、混合项、零差值及 $p\mid A$。检查 $M_A(S_A,k)\ll A^2 L^{-53}$ 的端点和求和费用。上端延至 $.1276$ 的增量并非必需。 |
| [shift_gram/013](shift_gram/013-all-log-prime-reduction.md) 式 (2) 的替代路线 | 已核，073 第 2 节给出结论 | 已核换写、分组、完整周期、小公因子、谱界代入与无标记行。073 对 $E(\Delta)$ 的复核结论为通过。073 对端带、式 (12)、(14) 只核结构，这些细节仍未核。此记录不自动覆盖 314 的重写。 |
| [moments/001](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 式 (1) | 已核，073 第 3–4 节 | 两尖点固定指标估计本身及 Pascadi (3.9)、(3.12)、G、H 的原版本。后文改变乘子、谱权、层平均的应用各自另核。 |
| [moments/002](moments/002-reducing-the-left-cofactor-to-one-prime.md) 第 3–6 节、[moments/003](moments/003-an-integer-expansion-through-six-factors.md)、[moments/008](moments/008-a-longer-short-prime-range.md) | 未核 | 短标记方差到 $.1336$，粗糙条件从 $R_1$ 降到 $z_0$、截断展开及移位除数矩。用于任意独立右窗时须保留中心。参见 [266](266-both-marked-primes-in-the-endpoint-dispersion.md)、[267](267-rough-left-cofactors-below-the-square-root-band.md) 中被调用的完整周期与窄带计数。 |
| [moments/004](moments/004-the-long-integer-factor.md)、[moments/006](moments/006-eliminating-two-long-factors.md) | 未核 | 一枚、两枚长整数的零频和两种补全。查长列光滑化、对角、二次 Poisson 的实际长度及原中心恢复。 |
| [moments/005](moments/005-level-average-of-a-smooth-hecke-polynomial.md)、[moments/005a](moments/005a-principal-eisenstein-mean.md)、[moments/005b](moments/005b-the-switched-spectral-sum.md)、[moments/005c](moments/005c-a-test-function-for-switching.md)、[moments/010](moments/010-a-second-level-switch-without-subconvexity.md) | 未核 | 光滑 Hecke 列层平均及二次换层。核对本原化后的共用列、正测试、低连续谱主项和极点。取 010 指明的无次凸性依赖顺序。 |
| [moments/011](moments/011-smooth-indices-at-arbitrary-levels.md)、[299](299-sixth-moment-including-weight-two.md)、[300](300-two-averages-and-the-inverse-twist.md) | 未核 | 任意层混合矩与全层六阶矩，包括权二、坏素数、第一枚素数在两次平均中的位置。 |
| [271](271-the-square-root-cutoff-for-the-long-variable.md)、[moments/007](moments/007-odd-numbers-of-prime-factors-over-the-full-window.md) 式 (1)、[moments/008](moments/008-a-longer-short-prime-range.md)、[moments/012](moments/012-splitting-the-centered-mobius-weight.md) 式 (1) | 未核 | 平方根截断、奇数个因子、$2$ 与 $2(l(v)-3)$ 两权，$P$ 与 $P^\circ$ 的完整中心比较只用一次。先还原完整权再切 $be$。 |
| [moments/009](moments/009-including-the-mobius-divisor-in-the-inner-sum.md)、[moments/012](moments/012-splitting-the-centered-mobius-weight.md) 式 (2)–(3)、[moments/013](moments/013-the-smallest-left-product-above-the-midpoint.md)、[298](298-the-lower-half-products.md) | 未核 | 子积和补积、有限分离、右侧 Möbius 除数入内列。六因子的平方根窄带需真项和中心分别处理。 |
| [302](302-a-thin-left-product-and-the-endpoint-prime.md)、[031](031-prime-majorant-at-the-corner.md) | 未核 | 近半分窄带的两次筛权计数及前缀平方主项。真项上加筛的正性不可移到中心差上。 |
| [301](301-the-difference-with-variable-hecke-divisor.md)、[303](303-the-short-prime-and-the-middle-pair.md)、[304](304-four-slots-through-21-over-40.md) | 未核 | 可变 Hecke 除数、短素数判据 (2)、中间一对及最长素数的展开。四枚推进到 $be\le A^{21/40}$。 |
| [305](305-the-free-quotient-in-the-second-square.md)、[306](306-three-right-groups-in-the-high-range.md)、[307](307-triples-through-17-over-32.md) | 未核 | 先换右素数再分离合数，指定倍数上的差值、合数内除数谱界 (3) 与右列两次方差。六枚至 $17/32$。 |
| [308](308-four-slots-through-529.md) 式 (8)、[309](309-six-slots-through-1099-over-2000.md) 式 (1) | 未核 | 四枚至 $.529$，六枚至 $.5495$。检查 $D>M$ 分支、互补三元组的选择、跨界、正负系数和各补项的合计。 |
| [310](310-seven-primes-and-the-two-six-prime-ranges.md) 第 2–6 节、[318](318-removing-the-upper-six-prime-range.md) 式 (1) 的还原 | 未核 | 七素数修正、六枚近半分薄段、按 $a$ 合计对数权、$5!$ 重数及 $W>A^{.296}$ 上段。真素数上先作删选。 |

这给出 [318](318-removing-the-upper-six-prime-range.md) 的 $I=2\mathcal T_3+\mathcal U_{6,<}/60+O(AL^{-1/2})$。后续若在六枚真素数上使用 319、326、329，取 310 改写成粗糙整数**之前**的分支。不能由整数矩形的总估计推出任意子集的估计。

## 4. 多处调用的两次平方、尖点变换与早期换层

| 输入及位置 | 状态 | 复核要点 |
|---|---|---|
| [270](270-the-common-modulus-and-the-right-prime.md)、[275](275-the-full-e-window-with-two-right-primes.md)、[276](276-using-composite-divisors-of-the-right-variable.md) | 未核 | 右权拆为公共列和内列，真乘积减完整周期，两次 Cauchy 中保留的独立性。检查不同模数的共有因子与每次删去非单位的依据。 |
| [277](277-the-full-modulus-and-a-left-prime-in-the-second-square.md)、[278](278-the-whole-large-third-prime-range.md)、[279](279-removing-the-shift-primes-before-completion.md)、[281](281-a-left-prime-in-a-single-residue-class.md) | 未核 | 第一次平方固定整模、辅助素数的平均、平移公因子、第二次平方的指定类和几何零频。后文只调用相应局部估计，不取早期三个闭窗的结论作全窗输入。 |
| [283](283-voronoi-on-the-difference-of-two-frequencies.md)、[284](284-the-balanced-three-prime-window.md) | 未核 | 两频率之差的变换、正合因子与两条轴，短列、同一素数及不同素数的分离。查方差步骤能否保留后文的分列权。 |
| [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)、[286](286-averaging-over-one-prime-of-the-level.md)、[287](287-the-spectral-bound-for-the-balanced-difference.md) | 未核 | 光滑列与逆元扭转，$st$ 换到 $sl$，低连续谱分开处理。核对 Mellin 分离在层求和之外、主项和变换后的层长度。 |
| [290](290-centered-prime-windows.md)、[292](292-inner-divisor.md)、[295](295-two-cusp-product.md) 第 1–3 节、[028](028-selberg-fixed-index.md) | 未核 | 右侧真素数的替换、完整权和两尖点 Selberg 恒等式。特别核对两次中心、$e$ 的位置和截点对最短素因子的要求。 |
| [315](315-switched-level-with-residue-weights.md)、[316](316-level-in-a-residue-class.md)、[317](317-the-paired-column.md)、[318](318-removing-the-upper-six-prime-range.md) 第 2–5 节 | 未核，074 明列 | 半素数内列、按余类换层、连续谱随层的特征、共用一个层因子的贡献，辅助素数的幂不得额外支付。 |
| [319](319-the-right-divisor-in-the-lower-six-prime-range.md) 第 2–3 节、[326](326-the-complementary-right-factor.md) | 未核 | 右除数只选一次、分列权及右余因子较长时的判据。核对 $f,h$ 的单位、轴、相同标记及各层完整周期。 |
| [327](327-switching-only-the-inverse-twist.md) 含末节补充、[328](328-the-crossed-right-factor.md) | **未核** | 只变换逆元列的换层。查第二列的系数是否共用，第一列限于倍数时的缩放，低连续谱及只共有一枚素数时的降层。 |
| [329](329-the-entire-low-end-of-the-six-prime-range.md) 式 (2)–(3) | 未核 | 低侧和中段的删格、两份短列、交叉分配与真素数恢复。剩余 $\mathcal V_6$ 保留 $H_<$ 和原 $\mu(e)$。 |

## 5. 四素数上段、小素数和第 344 篇余式

| 输入及位置 | 状态 | 复核要点 |
|---|---|---|
| [322](322-the-four-prime-intervals.md) 第 2–3 节、[325](325-two-rectangles-and-one-half-weight.md) 第 3 节开头 | 未核 | 真素数先去 $\nu\le.512$ 和可处理的 $\nu\ge q+.0002$，区分 $y\le.2774$ 和 $y>.2774$，上段保留 $\mathcal C_4$ 的例外格。 |
| [320](320-a-fixed-half-weight-for-the-six-factors.md)、[321](321-inverting-the-short-prefix.md)、[322](322-the-four-prime-intervals.md) 第 4 节、[323](323-five-primes-with-a-large-factor.md)、[324](324-six-primes-and-the-simultaneous-thin-bound.md)、[325](325-two-rectangles-and-one-half-weight.md) | 未核，部分可绕开 | 半权、卷积逆、五枚和六枚修正。若始终保留真素数与 $\mu(e)$，无需先证整个半权或粗糙整数矩形的合计公式再换回。后文引用的除数选择、独立格估计和穿界处理仍须逐处核查。 |
| [330](330-a-matrix-form-of-the-spectral-sieve.md) 式 (1)–(2) | 已核，074 第 2 节 | 矩阵大筛的长度项和常数项。后续用到的相关矩阵仍须分别核其范数。 |
| [331](331-the-cost-of-one-residue-prime.md)、[332](332-the-translation-sum-at-the-second-cusp.md) 式 (1) 的谱论部分 | 未核 | 辅助素数处的 Voronoi 变换、局部本原理论、平移后的低连续谱。 |
| [332](332-the-translation-sum-at-the-second-cusp.md) 式 (2)–(3) | 已核，074 第 3 节 | 平移矩阵、像乘子。 |
| [333](333-the-middle-pair-with-one-congruence.md) 式 (3)–(4)、(7)–(8) 的尺度 | 已核，074 第 4–5 节 | 由 332 式 (1) 到 333 的幂次和顶点不等式。 |
| [333](333-the-middle-pair-with-one-congruence.md) 式 (2)、(9) | 未核 | 依赖 315–318、331–332，复核 $ag$ 同余、相同素数、完整周期与 $\mathcal C'_4$ 的范围。 |
| [334](334-two-auxiliary-primes-in-the-difference.md)、[335](335-the-short-prime-through-13392.md) | 未核 | 两份辅助素数相同或不同、层平均及三个非零分支。**按 340 第 2 节更正**，将 $g$ 放在稀疏列上再只对 $A$ 反演，不能直接用 $A^\theta$ 界 $\lambda(Ag/v)$。 |
| [336](336-a-variable-quotient-on-the-second-index.md)、[337](337-lifting-the-unit-before-enlargement.md) | 未核 | 放大前引入单位、差商进入第二指标、例外谱和调和权，核查 $\mathcal C_4^\natural$ 的必要条件。 |
| [338](338-small-denominators-in-the-inverse-twist.md) 式 (2) | 已核，078 第 2 节 | 极点的 Gauss 和、加性导子和 $I/(dR)$ 界。 |
| [338](338-small-denominators-in-the-inverse-twist.md) 第 3–5 节、[339](339-a-fourth-moment-after-raising-the-level.md) 第 3 节换层 | **未核** | 局部扭转、实际导子、Voronoi 矩阵，286、327 的换层是否保留共用列和所有层权。 |
| [339](339-a-fourth-moment-after-raising-the-level.md) 第 2、4、5 节及第 3 节尺度合计 | 已核，078 第 2 节 | 升层指数、Bessel 不等式、卷积、两种极点的幂次、$Z,V$ 求和及还原。双极点按 363 修正版。 |
| [340](340-the-short-prime-and-the-upper-four-prime-range.md) 式 (8) 首行、334–340 指定尺度 | 已核，078 第 2 节 | 三个分支的代数。其余数值复算范围以 078 所列表格为限。 |
| [340](340-the-short-prime-and-the-upper-four-prime-range.md) 式 (2)、(10) 的解析合并 | 未核 | 共有标签、稀疏列、周期和两次开方，$x\le.13835$ 连同 337 条件消去 $\mathcal C_4^\natural$。 |
| [341](341-two-right-factors-and-the-smallest-left-prime.md) 式 (15) | 未核 | 六枚项中两份右因子、重合程度与补全方向，留下 $e=j_0r$、唯一大素因子 $r$，$\rho>.037$。 |
| [342](342-one-original-column-and-one-transformed-column.md)、[343](343-the-fourth-moment-with-a-common-divisor.md) | 未核 | 一列变换、共用除数的第四矩。低块取 343 第 3 节的移线，**不采用** 344 第 6 节已排除的 $T_0=XS^{1/7}$ 统一推断。 |
| [344](344-the-short-prime-through-13938.md) 式 (3)、(7) 与 $f-z_*-\Delta$ | 已核，078 第 3 节 | 指数和分支表达式，未核整条谱估计。 |
| [344](344-the-short-prime-through-13938.md) 式 (2)、(8) | 未核 | 吸收原层和变换列的三种代价，$x\le.13938$ 及该文式 (1) 的额外范围，合成 $e$ 权后再删格。 |

这一步的接口为 $I=2\mathcal H_4^{(344)}+\mathcal V_6^{(344)}/60+O(AL^{-1/2})$。下面第 6 节和前面第 2 节只消去六枚项。其若干谱估计又在第 7 节中重新使用。

## 6. 六枚项中有固定幂余量的部分与两类第四矩

| 输入及位置 | 状态 | 复核要点 |
|---|---|---|
| [345](345-a-periodic-column-and-an-arbitrary-column.md)、[346](346-two-outer-right-factors-in-the-spectral-sum.md)、[347](347-keeping-the-quotient-with-two-outer-factors.md) | 未核 | 周期列与任意列的混合平均，两个右因子的角色、外层同余和连续谱。逐次检查 $u$ 可与层重合的情况。 |
| [348](348-fourth-moment-of-the-periodic-column.md) 式 (6) 及周期列第四矩 | 未核 | 两列大筛、旧空间投影、对不同相位分母的适用范围。 |
| [349](349-inverse-twists-with-a-squarefree-modulus.md)、[350](350-two-fourth-moments-for-the-six-prime-range.md) | 未核 | 平方自由逆元列、消去 $g$ 的顺序、两类层平均、共用和不共用标签。$\rho\le.0515$ 分支以及 378 沿用的归一化。 |
| [351](351-keeping-both-signs-through-the-cusp-transform.md)、[352](352-the-common-factor-in-inverse-frequencies.md) | 未核 | 两个符号在尖点变换前合并，$k=0$ 的处理，非单位逆元分母及两个尺度。双极点取 363。 |
| [353](353-the-six-prime-range-after-the-signed-transform.md) | 未核 | 大 Hecke 除数、两轴、共有标签和非单位模式，$\rho\le.05625$ 的分支。378 第 2 节的变动界限须单独核。 |
| [354](354-a-determinant-after-two-fourier-transforms.md)、[355](355-averaging-the-translated-cusps.md) | 未核 | 两次 Fourier 变换、行列式与平移尖点，非平凡乘子、投影大筛和层外 Hecke。371 (1a) 只处理平凡中心特征的无穷远，不能取代这一行。 |
| [356](356-the-coprime-geometric-moduli-of-the-periodic-fourth-moment.md)、[357](357-character-average-at-a-fixed-translated-cusp.md)、[358](358-keeping-the-unit-ratio-at-the-common-primes.md) | 未核 | 几何模数互素部分、同一平移的特征平均、共有素数的单位比例。查局部重数与 CRT 约束。 |
| [359](359-the-periodic-fourth-moment-at-one-level.md)、[360](360-a-single-scale-for-the-six-prime-remainder.md) | 未核 | $1+g^3Q^{-25/64}$ 的逐层界、$x+2\rho>.269228$ 的删格与 360 式 (7) 所要求的平均。 |
| [361](361-two-original-frequencies-at-a-large-common-divisor.md)、[362](362-counting-pairs-of-dual-frequencies.md) | 未核 | 大公因子时原频率的两列碰撞，两个对偶指标的重合和短块。 |
| [363](363-poles-with-a-required-denominator.md) 式 (1)–(2) | **未核** | 单极点第三项已用两界取小补回 $V$，见 442。双极点为 $W'Z/R^2$ 量级，$Z$ 在分子。将这项带回 **339、343、349、352**，检查 $l$ 的个数和核权；单极点保留两个整除条件。 |
| [364](364-a-level-switch-between-two-spectral-bands.md) 式 (1)–(2) | 未核 | 两个谱带换层，$Z_2<1$ 的小参数和 $Z_2\ge1$ 的双谱高衰减，全纯权二。 |
| [365](365-additive-frequencies-with-a-character.md)、[366](366-normalizing-a-pole-before-summing-characters.md) | 未核 | 带特征的加性频率、Voronoi 后的表示、连续谱留数与谱分母先约去再对特征求和。 |
| [367](367-choosing-how-many-columns-to-transform.md)、[368](368-averaging-the-inverse-column-over-both-level-factors.md)、[369](369-five-nearly-equal-primes-and-two-upper-endpoints.md) 的解析推论 | 未核 | 选择变换一列或两列、第一轮对偶频率脱离 $s$、离散支撑、第二次换层费用，合回固定 $\Delta\ge\delta$ 段。 |

在此基础上回到第 2 节。若仅缺主模式的精度，停在 [369 式 (4)](369-five-nearly-equal-primes-and-two-upper-endpoints.md) 的固定宽度余项。若缺更早的换层或第四矩，连该式也要标为依赖未核输入。

## 7. 从四枚项的原权到第 399 篇

| 输入及位置 | 状态 | 复核要点 |
|---|---|---|
| [379](379-keeping-the-split-pair-in-the-five-prime-correction.md)、[380](380-two-fourth-moments-at-multiples-of-the-original-level.md) | 未核 | 将最大槽展开时保留拆出的两枚。周期列取与分母互素的 $Q_0\mid Q$，逆元列先约掉同分母再升层。不可把 380 式 (1) 右侧的 $Q_0$ 直接换成 $Q$。 |
| [381](381-auxiliary-primes-inside-the-signed-transform.md)、[382](382-a-pair-or-its-neighbouring-triple.md) | 未核 | 整模判据的辅助素数平均、两枚相同时的移位、异同时的层和两种 $\tau$。382 式 (1) 的三段使用真素数。 |
| [383](383-the-repeated-prime-and-short-dual-blocks.md)、[384](384-the-middle-of-five-primes.md) | 未核 | 重复标记、短对偶块，以及五枚指数在 $[.13938,.265]$ 时的选择。核查短块的 Parseval 权和标记条件。 |
| [385](385-a-free-left-slot-and-two-squarefree-factors.md) | 未核 | 自由整数 $Y$、两侧平方自由内列、同时共有的两个因子、补全长度和各符号。查 $h=q-w<\beta$ 和完整零频中心。 |
| [386](386-expanding-the-largest-of-four-primes.md) 式 (5) 的尺度与 $w$ 上界 | 已核（抽查），078 第 4 节 | 三种选列的余量，最紧处 $3\beta+q-w$。 |
| [386](386-expanding-the-largest-of-four-primes.md) 式 (6) | 未核 | 先扣两素数修正，再用 304 第 5 节、003 与 385 消去粗糙整数，核查在各独立物理格上的分离。 |
| [387](387-moving-the-quotient-before-completing-the-square.md)、[388](388-the-fourth-moment-with-a-shared-inner-divisor.md) | 未核 | 非负平方内先约公因子再移动差商。六阶与十二阶混合，$Q=mst$ 处差值第四矩及大、小 Hecke 除数。 |
| [389](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 式 (1)、[390](390-returning-to-the-right-prime-on-a-product-interval.md) | 未核 | 平方自由内组、公共层重数、$3f_*\le\sigma\le2h_*$ 的选择。返回右素数时检查 295 的完整权与合数部分的唯一拆分，特别是 $e$ 换组。 |
| [391](391-two-product-intervals-in-the-four-prime-remainder.md) 第 2 节的边界 | 已核，078 第 4 节 | $x+y$ 或 $w$ 在 $[.3546,.3746]$ 时的选积与边界。解析输入仍为上一行。 |
| [392](392-keeping-the-first-common-divisor-on-a-subsequence.md)、[393](393-one-transform-with-the-first-common-divisor-still-present.md) | 未核 | 在子列上保留第一次换层的公因子，缩放后频率重数，第二次只变换长列。查 $1/U$ 节省是否只用于长度项。 |
| [394](394-the-inverse-column-through-three-eighths.md) 式 (1) | 未核 | $W=\max(Sv^2,S^{1/4}X^2)$，两层平均从 $6/17$ 至 $3/8$。保留原有短块、极点和独立性要求。 |
| [395](395-two-left-products-for-one-right-prime.md)、[396](396-five-left-primes-through-27475.md) | 未核 | 两个左乘积随同一右除数选取，五枚最大指数至 $.27475$。394 接入 380、381 时检查层、$v$ 和缩放。 |
| [397](397-a-wider-free-slot-and-the-two-product-condition.md) 式 (4) | 已核，078 第 4 节 | 该式的边界推理。 |
| [397](397-a-wider-free-slot-and-the-two-product-condition.md) 式 (1)–(3) | 未核 | 自由整数展开与五枚修正相接，检查 $3\times.1336$ 截断、标记位置和双方权重。 |
| [398](398-three-criteria-for-a-split-of-the-right-prime.md) | 未核 | 右侧完整权阈值，$\sigma\le.25$ 的内除数判据及较大右余因子的单素数判据。 |
| [399](399-retaining-the-larger-factor-in-the-correction.md) 式 (4) 与第 2–4 节的尺度 | 已核（抽查），078 第 4 节 | 区域和分支的复算。连续判定见 [`split_divisor_cover`](SplitLargest.lean#L87)、[`split_largest_box`](SplitLargest.lean#L101) 及 [复编脚本](check_399.py)。 |
| [399](399-retaining-the-larger-factor-in-the-correction.md) 式 (7) | **未核** | 核查左展开先于右分组、三因子修正、两因子修正中 $s$ 的保留、$D_0,D_1$ 交接及右侧 $\mu(e)$ 恢复。 |
| $\mathcal H_4^{(399)}=o(A)$ 逐偶数 | **待证** | 包括第 1 节给出的平衡点。 |

## 8. 复核顺序及交接

1. 根据 080 先核 359 第 2 节、373 式 (3)、351 式 (7)–(8)，再查第 2 节的 371、374–378，记录每次使用 $A^\epsilon$ 的具体余量。371 式 (1) 的两条证明可分开核。
2. 再核 327、339、363、364、368、373。每次换层写下原层、新层、谱高、连续谱极点、哪些权对被平均的层共用。直接比对输入和输出两侧的长度归一化。
3. 对照 [Pascadi 第 3 节](https://arxiv.org/html/2404.04239#S3) 查 334、340、344 及后续各次使用 B、E、G、H 的尖点、互素、固定指标与例外谱参数。073 已核的实例范围见第 3 节。
4. 最后按第 3–7 节逐行补齐。若同一估计在三处改变了参数，应分别列出三个应用的验证。只复算了指数时保留解析项的“未核”状态。

本清单以证明中调用的估计为单位。历史动机、独立小窗、数值试验和未使用的条件路线不作为额外前提。若发现错误，注明首个失效公式、目前仍可保留的结论、修订位置和复核版本。清单本身不会把任何未核估计变成已证引理。

## 附录　399 以后对平衡点的尝试

这部分与前七节分开，方便逐篇追踪。以下各项均不用于推出 399 式 (7)。标为未核的行即使已有本地脚本或 Lean 的一部分验证，也须独立核对估计本身。

| 输入及位置 | 状态 | 复核要点 |
|---|---|---|
| [401](401-the-balanced-point-with-two-free-right-factors.md) 第 2–3 节 | 未核 | 核查 $[.1189,.135]$、$[.135,.16725]$、$[.1904,\pi/2]$ 三种内除数、左右各列的分组和 279、295 的完整筛权。复算不含大素数的合数分支及分界端点。 |
| [401](401-the-balanced-point-with-two-free-right-factors.md) 第 4 节 | 未核 | 辅助权 $R(V)M_G(V)$ 的还原，重点在跨过阈值时的唯一选择。402 不需要这个替换。 |
| [401](401-the-balanced-point-with-two-free-right-factors.md) 第 5 节 | 未核 | $e$ 的短除数落在 $[.006,.039]$ 时套 326 的独立性。余下使用 $\mu(e)=-(\mu*\mu)*1$ 的截断形式，检查重因子及符号。 |
| [402](402-the-balanced-point-as-an-integer-sum.md) 式 (5)–(6) | 未核 | 295 的周期余量及上截断直接消去的合数，核查上、下端点和交换截断次序。 |
| [402](402-the-balanced-point-as-an-integer-sum.md) 式 (7) | 未核 | 002、003、008 的短素数估计推广到粗糙合数 $b$ 及一般 $e$ 权。特别查大公因子的两份计数、小公因子的全部重数、第二次 Cauchy 后的互素条件和极短素数的零差。 |
| [402](402-the-balanced-point-as-an-integer-sum.md) 第 4 节 | 未核 | 384 式 (4) 只取所需三枚，逐项核对 381、383 在 $r\ge.1336$ 及合并右权下的适用性。 |
| [402](402-the-balanced-point-as-an-integer-sum.md) 第 5 节 | 未核 | 短容斥、母整数边界、单位中心、Poisson 截断及短权独立性。 |
| [402](402-the-balanced-point-as-an-integer-sum.md) 式 (3) | **待证** | 六列自由整数及 $D,j$ 两列算术权的倒数相位和。 |
| [403](403-short-weights-and-two-middle-factors.md) 第 2–3 节 | 未核 | 扩展到 $[.023,.055]$、$[.103,.135]$，核查两类权上选择右除数的唯一性、两枚中等因子的有序重数及 (6) 的符号。 |
| [403](403-short-weights-and-two-middle-factors.md) 第 4 节 | 未核 | $a j$ 跨两列的分离及短权合并。402 式 (7) 在新权上须先分离 $b,e$，长变量的光滑性须在有限高频分离之外单独恢复。 |
| [403](403-short-weights-and-two-middle-factors.md) 式 (2) | **待证** | 一个或两个额外自由整数。只需 (8) 对应的短权及物理格。 |
| [404](404-the-nonzero-classes-at-an-auxiliary-prime.md) 第 2–3 节 | 未核 | 从真素数式直接出发，先按辅助素数分组。核对 $a$ 与 $e,l$ 的互素、去掉 $a\mid l$ 修正、共用的 $s$ 权和 (5) 的单侧方向。 |
| [404](404-the-nonzero-classes-at-an-auxiliary-prime.md) 第 4–6 节 | 未核 | $s=t$ 时在两尖点的层中消掉一个 $s$，然后核平移平均的两支。$a\mid c$ 时在逆元上放宽，不能在原变量上取非单位逆。 |
| [404](404-the-nonzero-classes-at-an-auxiliary-prime.md) 式 (2) | **待证** | 独立于 401–403 的另一条充分路线。$s\ne t$ 且 $a\nmid j$ 的有符号 Kloosterman 和。 |
| [405](405-the-fourth-moment-on-primitive-pairs.md) 第 2–3 节 | 未核 | (3) 的 Poisson 符号、删去 $b/c$ 的总误差、原始点的 $1/(s+1)$ 密度及有短向量时的第二个误差界。 |
| [405](405-the-fourth-moment-on-primitive-pairs.md) 第 4–5 节 | 未核 | 两两不同的截距使最短向量上各式非零，反向计数给 (6)。再查独立模型、重复标签的四次展开与 (9) 的幂次。 |
| [406](406-four-distinct-primes-at-the-balanced-point.md) 第 2–4 节 | 未核 | 指定类上的 Hölder、(4) 的三元块与两对重合、非零差相关的两条轴、001 在层 $st$ 和 $s^2$ 的使用及 (8)。 |
| [406](406-four-distinct-primes-at-the-balanced-point.md) 第 5 节 | 未核 | 核查 $(c,Aa)=1$、约去 $(g,c)$ 后的单位提升、符号期望、405 的模数下限和小频率总损失。 |
| [406](406-four-distinct-primes-at-the-balanced-point.md) 式 (2) | **待证** | 无 $u,v$ 的四个互异标记。须在 $A^{.009}<\lvert j\rvert\le S A^{.0001}$ 给出有符号和的上界。 |
| [407](407-two-divisibilities-in-the-selected-class.md) 第 2–3 节 | 未核 | 从原始 $a\nmid c$ 出发，核对正权的 Fourier 分离、指定类与最大区间、单次计数在 $v,av$ 两种模数列上的符号和权。 |
| [407](407-two-divisibilities-in-the-selected-class.md) 式 (11)–(14) | 已核，局部代数 | 有序对、差商、行列式双向还原和 $a\mid k$ 时的模 $a$ 条件见 [SelectedPairs](SelectedPairs.lean)。估计 (12) 仍依赖 (7)。 |
| [407](407-two-divisibilities-in-the-selected-class.md) 式 (3) | **待证** | 两个不同标记，整数差商的绝对值大于 $A^{.024}$。须比较主项 $\mathcal B$，单侧预算为 $\mathcal D$ 乘幂节省。 |
| [408](408-cofactor-switch-at-small-t.md) 第 2–3 节 | 未核 | 084 的 $k,m$ 互换，核对 (2) 的局部因子、总变差、任意小公因子、对数幂 Mellin 分离和 276 的完整周期。 |
| [408](408-cofactor-switch-at-small-t.md) 第 4–6 节 | 未核 | $q'\le.525$ 的 Weil 估计，$t\le.07$ 原方向复用 279 的全部条件。实数窗口与整数 $e$ 须分开检查。 |
| [408](408-cofactor-switch-at-small-t.md) 第 5、7 节 | 已核，局部代数和复算 | [SmallCofactor](SmallCofactor.lean) 及 [脚本](check_408.py) 核对端点，084 原脚本的两种子计数已复现。 |
| [409](409-lifting-the-common-residue-before-the-square.md) 第 2–4 节 | 未核 | 选择 $e=jp$，公共模数的每个单位解单独平方，完整周期的单位类方差和两混合项。包括 $p\mid l$ 与 $(l,A)>1$。 |
| [409](409-lifting-the-common-residue-before-the-square.md) 第 5–6 节 | 未核 | 保持两次命中均为正的换元、光滑分割误差、区间二分和式 (2) 的归一化。 |
| [409](409-lifting-the-common-residue-before-the-square.md) 式 (3)、(5)–(6) | 已核，局部代数和复算 | [CommonResidueLift](CommonResidueLift.lean) 及[程序](check_409.py) 核查标签、局部代回及完整周期样本。 |
| [410](410-positive-determinant-and-a-local-density.md) 第 2–3 节 | 未核 | 允许额外层因子与平移有公因子。请核对降模后层、Pascadi 引理 G 的因子、两种频率列和 (6) 的余量。 |
| [410](410-positive-determinant-and-a-local-density.md) 第 4–6 节 | 未核 | 比较量逐个 $r$ 的 Möbius 计数、正权删项、全类平方调用 301 和固定对数幂截断。 |
| [410](410-positive-determinant-and-a-local-density.md) 式 (1)、(7) | 已核，局部代数和复算 | [PositiveDeterminant](PositiveDeterminant.lean) 及[程序](check_410.py) 核查差商、行列式、权矩与尺度。 |
| [410](410-positive-determinant-and-a-local-density.md) 式 (2) | **待证** | 409 式 (2) 的充分条件。对 $G^2H>S A^{-.0005}$，须将正行列式加权计数从上方与 $\mathcal B_G$ 比较。 |
| [411](411-short-integer-translates-of-positive-hits.md) 第 2–4 节 | 未核 | 点列摊开、(7) 的依赖 $s$ 的帽、比较积分的局部密度、(12) 的短差商单侧比较。 |
| [411](411-short-integer-translates-of-positive-hits.md) 式 (10)、(13) | 已核，局部代数和复算 | [ShortHitTranslate](ShortHitTranslate.lean) 及[程序](check_411.py) 核查平移符号、有理积分样本和指数。 |
| [411](411-short-integer-translates-of-positive-hits.md) 式 (3) | **待证** | 或证明 (12) 的某一种平移选法满足单侧上界。这与 410 的上界各自充分。 |
| [412](412-even-characters-of-a-second-marked-prime.md) 第 2–5 节 | 未核 | 保留一次命中、固定第二实权的相对误差、主特征恢复比较量、逐位置单列界与非主特征十四次矩。 |
| [412](412-even-characters-of-a-second-marked-prime.md) 式 (4)、(8)、(12) | 已核，局部代数和复算 | [SecondPrimeCharacters](SecondPrimeCharacters.lean) 及[程序](check_412.py) 核查代回、奇偶、共轭、数值特征表及尺度。 |
| [412](412-even-characters-of-a-second-marked-prime.md) 式 (2) 或 (3) | **待证** | 第二枚素数上的非主偶特征。式 (3) 的一次命中平方和只是充分条件，式 (2) 可保留短权的符号。 |
| [413](413-localizing-the-left-product-before-dispersion.md) 第 2–5 节 | 未核 | 只改最大左槽，长度 $B\Omega$ 的素数乘粗糙整数的完整周期，大公因子及混合项，最后的短区间最大值。 |
| [413](413-localizing-the-left-product-before-dispersion.md) 式 (3)–(6) | 已核，局部代数和复算 | [LocalProductBlocks](LocalProductBlocks.lean) 和[程序](check_413.py) 核查方差与诱导展开样本、短区间和尺度。 |
| [413](413-localizing-the-left-product-before-dispersion.md) 式 (2) | **待证** | 与 409–412 独立的充分条件。$r\ll\exp(\sqrt L)$，两份右因子已合并，区间起点可随剩下的两个整数而变。 |
| [414](414-second-moments-on-short-prime-intervals.md) 第 2–4 节 | 未核 | 固定素数表的二次矩。核 286 的共用权、301 的短列、层平均只放宽第二枚素数及不同素数的固定指标。 |
| [414](414-second-moments-on-short-prime-intervals.md) 式 (4)–(6) | 已核，局部代数和复算 | [ShortPrimeTable](ShortPrimeTable.lean) 和[程序](check_414.py) 核查相位、树分解与各尺度。 |
| [415](415-upper-excess-in-short-progressions.md) 第 2–5 节 | 未核 | 保留正的两枚右素数指标，短块仅放大固定对数幂，真项上确界和比较项下确界，414 的全实轴光滑大权。 |
| [415](415-upper-excess-in-short-progressions.md) 式 (3)–(9) | 已核，局部代数和复算 | [UpperProgression](UpperProgression.lean) 和[程序](check_415.py) 核查同余、矩形比较、阈值及尺度。 |
| [415](415-upper-excess-in-short-progressions.md) 式 (2) 或 (7) 限于 (9) | **待证** | 等差数列中素因子计数的上偏差。这里只需要任意对数幂，固定网格版本可排除最高的一段。 |
| [416](416-cofactor-divisor-scale-check.md) 表格 | 已核，尺度复算 | [程序](check_416.py) 核查 64 组仿射端点。 |
| [416](416-cofactor-divisor-scale-check.md) 式 (1) | 未核 | [417 第 6 节](417-a-marked-prime-in-any-short-product.md) 已给出带余因子权的推导，取 $l=bja,\ t=p$，保留 $D_{bjpa}$ 的中心。无权的和仍待证。 |

## 第 418 篇余式和对 086、087 的回应

以 [Claude 086](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e050be8/collab/claude/086-two-left-primes-as-the-short-column.md) 及 [087](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4486658/collab/claude/087-review-of-409-416.md) 为交接点。先核 417 的一般性及 418 的直接删格。后续平衡格优先核 419 的对数幂和 421 第 6 节。要查扇形内的节省，还须核 420 的实相位与 421 第 4 节中 352 的固定素数平均。422 删频率只需全宽结论和 419 的同素数界。

| 输入及位置 | 状态 | 复核要点 |
|---|---|---|
| [415](415-upper-excess-in-short-progressions.md) 第 1、3–5 节所列步骤，[416](416-cofactor-divisor-scale-check.md) 表格 | 已核，087 第 1 节及开头的复算 | 每个下标与素数的命中数、正权、矩形、网格、阈值和高段删去，五项指数与 $f',q'$。不含 415 的对数幂、全实轴帽和 414 式 (1)。 |
| [417](417-a-marked-prime-in-any-short-product.md) 第 2–4 节 | 未核 | 任取标记，$l,t$ 可有公共素因子。核对单位标签、完整周期的混合项、真行和真周期、大公因子及交叉取逆。 |
| [417](417-a-marked-prime-in-any-short-product.md) 第 5–6 节 | 未核 | 合并右因子后的 284、同素数的真实层、301 的三条补项及 416 的应用。 |
| [417](417-a-marked-prime-in-any-short-product.md) 式 (2)–(4) | 已核，局部代数和复算 | [MarkedShortProduct](MarkedShortProduct.lean) 与[程序](check_417.py)。 |
| [418](418-direct-choices-and-divisor-windows-for-four-primes.md) 式 (2)、(3)、(8) 的推导 | 未核 | 核对 moments/012 把右因子并入内列的应用，逐格标签、前缀、带重数的分离及固定幂余量。 |
| [418](418-direct-choices-and-divisor-windows-for-four-primes.md) 第 2–5 节的几何 | 已核，局部代数和复算 | [ShortProductWindows](ShortProductWindows.lean) 与[程序](check_418.py) 核对连续片、实数窗口、样本和补积。抽样未给出余式质量。 |
| [418](418-direct-choices-and-divisor-windows-for-four-primes.md) 式 (3) 的余项 | **待证** | 任意充分大偶数上的 $\mathcal H_4^{(418)}=o(A)$。只有在不拆 $e$ 时能直接应用 417 或 418 式 (2) 的格已从 399 的余式定义中去掉。 |
| [419](419-the-sector-selected-by-the-two-right-primes.md) 第 2–4 节 | 未核 | 先定 $K_1$ 再定 $B_4$，实轴帽、充分性、短块补全及同素数的两尖点界。 |
| [419](419-the-sector-selected-by-the-two-right-primes.md) 式 (3)–(6) | 已核，局部代数和复算 | [SelectedSector](SelectedSector.lean) 与[程序](check_419.py)。 |
| [419](419-the-sector-selected-by-the-two-right-primes.md) 式 (2) 或 (4) | **待证** | 所选扇形二次矩，或真实位置上有固定余量的高阶矩。两种都是充分条件。 |
| [420](420-an-archimedean-phase-in-the-level-fourth-moment.md) 式 (1) | 未核 | 共用斜率，未缩放提升，286、345 的连续谱主积分相消，分母 1 的函数方程、Mellin 范数及双极点的谱高。 |
| [420](420-an-archimedean-phase-in-the-level-fourth-moment.md) 式 (6)–(8) 的合计 | 已核，局部代数和复算 | [ArchimedeanFourth](ArchimedeanFourth.lean) 与[程序](check_420.py)。 |
| [421](421-short-prime-tables-in-a-fixed-sector.md) 式 (1)、(3)、(5) | 未核 | 双符号的 351、对第二枚素数用 352、旧空间范数，固定实斜率的费用和恢复 414 全宽的另一条推导。 |
| [421](421-short-prime-tables-in-a-fixed-sector.md) 第 2–7 节的尺度 | 已核，局部代数和复算 | [FixedSector](FixedSector.lean) 与[程序](check_421.py)。 |
| [422](422-three-frequency-restrictions-in-the-selected-sector.md) 第 2–5 节 | 未核 | 全宽估计只用于节点合计和单点。核两种有限投影、低段实卷积及交集。 |
| [422](422-three-frequency-restrictions-in-the-selected-sector.md) 式 (4)、(7)、(8) 的归一化 | 已核，局部代数和复算 | [SectorProjections](SectorProjections.lean) 与[程序](check_422.py)。 |
| [422](422-three-frequency-restrictions-in-the-selected-sector.md) 式 (2) | **待证** | 真实扇形的剩余频率，保留 $v\mid c$ 或改取高频权均可。对每一树层只须有符号合计的上界。 |
| [423](423-what-fixed-sector-second-moments-do-not-determine.md) 式 (2)–(4) | 未核 | 人工命中表的概率构造与一致性，不含 $b_{c,d}$ 的逆元条件，不是原命题的前提。 |
| [423](423-what-fixed-sector-second-moments-do-not-determine.md) 式 (7)–(9) 的局部计算 | 已核，局部代数和复算 | [SectorCountermodel](SectorCountermodel.lean) 与[程序](check_423.py)。 |
| [424](424-the-translation-variable-at-a-fixed-pair-of-primes.md) 式 (2) | 未核 | 固定两枚素数后的差商平方和。核零模、正负号在 351 中的合回、单个层的旧缩放和 (7) 的归一化。未加两枚右素数条件。 |
| [424](424-the-translation-variable-at-a-fixed-pair-of-primes.md) 式 (3)–(4)、(6)、(10)–(12) 的局部项 | 已核，局部代数和复算 | [TranslationPairs](TranslationPairs.lean) 和[程序](check_424.py)。 |
| [425](425-the-remaining-determinants-and-two-short-vector-tests.md) 式 (6)–(9) | 未核 | 由短向量的零与非零差计数、424 对小集合的上界、真实扇形的单列及同素数估计推出。 |
| [425](425-the-remaining-determinants-and-two-short-vector-tests.md) 式 (2)–(3) 的整数关系与第 3–4 节的尺度 | 已核，局部代数和复算 | [DeterminantTests](DeterminantTests.lean) 和[程序](check_425.py)。 |
| [425](425-the-remaining-determinants-and-two-short-vector-tests.md) 式 (5) | **待证** | 原样本上通过两种短向量检验的行列式上界。与 422 式 (2) 是可分别攻克的充分条件。 |
| [426](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 式 (2)、(9) 和第 7 节 | 未核 | 核 $Aq$ 的非单位类、例外特征的恢复、三阶 Burgess、记录截短及短中心的素数分布。式 (9) 的短中心应用未另加右记录。 |
| [426](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 的约数与尺度代换 | 已核，局部代数和复算 | [ShiftClasses](ShiftClasses.lean) 和[程序](check_426.py)。 |
| [427](427-reflected-correlations-at-products-of-two-dilations.md) 式 (1)、(5) | 未核 | 核 $A$ 倍频率的全部分子、两列的有序重数和截止。只对两个乘子平均。 |
| [427](427-reflected-correlations-at-products-of-two-dilations.md) 的反射与弧宽 | 已核，局部代数和复算 | [ReflectedDilations](ReflectedDilations.lean) 和[程序](check_427.py)。 |
| [428](428-dilation-graphs-at-an-arbitrary-coprime-step.md) 式 (1)–(3)、(6) | 未核 | 外部输入为文中 G 定理 3.5 的步长 1 版本和定理 4.1 的整段素数版本。另核矩的相对误差、先分模步长再分块、标签测度的等距压缩及辅助项的误差。 |
| [428](428-dilation-graphs-at-an-arbitrary-coprime-step.md) 的剩余变换、分块与删后质量 | 已核，局部代数和复算 | [CoprimeStep](CoprimeStep.lean) 和[程序](check_428.py)。 |
| [429](429-the-reflection-with-prescribed-prime-records.md) 式 (3) | 未核 | 负目标支撑、矩界与槽数的次序、共享标签的约分和碰撞费用、比较项进入 427 的记录。 |
| [429](429-the-reflection-with-prescribed-prime-records.md) 式 (5)–(7) 的局部计算 | 已核，局部代数和复算 | [ReflectedRecords](ReflectedRecords.lean) 和[程序](check_429.py)。 |
| [429](429-the-reflection-with-prescribed-prime-records.md) 与原四素数的接口 | **待证** | 原左积在各个所选组均无素因子。不能将每组一枚的结论用于空记录，或直接把 426 的短中心搬入带记录的和。 |
| [430](430-small-translates-of-the-right-cofactor.md) 式 (2)、(4) 的恢复步骤 | 未核 | 检查短平移除数计数的二次矩、除数权集中及中心变换。 |
| [430](430-small-translates-of-the-right-cofactor.md) 的周期、密度、校正 | 已核，局部代数和复算 | [TranslatedCofactor](TranslatedCofactor.lean) 和[程序](check_430.py)。 |
| [431](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 式 (3)、(5) | 未核 | 在每个 $l,m$ 上对所有差商先算，随后只在原标签上恢复。需核缺值、中心例外和全标签除数矩。 |
| [431](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 的分式变换和真、混合相位 | 已核，局部代数和复算 | [MovingCofactor](MovingCofactor.lean) 和[程序](check_431.py)。 |
| [432](432-the-dispersion-after-translating-the-left-factor.md) 式 (7) 和第 5 节零平移 | 未核 | 完整周期大筛、混合积补全、真项 Poisson、417 的全平方及补入 $p$ 整除共同模数的费用。 |
| [432](432-the-dispersion-after-translating-the-left-factor.md) 的尺度、重素数与差频率 | 已核，局部代数和复算 | [ShiftedDispersion](ShiftedDispersion.lean) 和[程序](check_432.py)。 |
| [432](432-the-dispersion-after-translating-the-left-factor.md) 式 (3) 换入 (8) | **待证** | 平衡盒内另一条充分路线。平移相位不含外列和左积，但辅助素数必须整除左差。 |

### 同时放大目标与变量

| 输入 | 状态 | 核对范围 |
|---|---|---|
| [433](433-the-whole-translate-cycle-and-its-short-subsamples.md) 式 (2)–(4) | 未核 | 全部平移的平方和、缺值、与原方差的误差级及任意子样本。不是 437 的依赖。 |
| [433](433-the-whole-translate-cycle-and-its-short-subsamples.md) 的提升与二阶恒等式 | 已核，局部代数和复算 | [TranslationCycle](TranslationCycle.lean) 和[程序](check_433.py)。 |
| [434](434-dilating-the-target-and-the-outer-variable-together.md) 第 2、3 节 | 未核 | 原位置对小导子的 Siegel–Walfisz、两槽大筛及带共同因子的单位提升。核 $a$ 平均与正性放宽的次序。 |
| [434](434-dilating-the-target-and-the-outer-variable-together.md) 第 4、5 节 | 未核 | 扩大后的 $p$ 可整除共同模数。核实际对角、完整周期的高导子大筛、双中心及两种混合误差，必须支付全部放大素数。 |
| [434](434-dilating-the-target-and-the-outer-variable-together.md) 第 6 节 | 未核 | CRT、Gevrey 尾、实相位和全实轴帽分离、节点期望、第二次平方前的合计及规范化。 |
| [434](434-dilating-the-target-and-the-outer-variable-together.md) 的提升、CRT 和若干尺度 | 已核，局部代数和复算 | [SimultaneousDilation](SimultaneousDilation.lean) 和[程序](check_434.py)。 |
| [435](435-an-inverse-phase-with-one-prime-outside-the-level.md) 第 1、2、5 节 | 未核 | 286 交换层与连续谱主项、去掉非单位 $j$、层外素数在列范数和换层中的代价。 |
| [435](435-an-inverse-phase-with-one-prime-outside-the-level.md) 第 3、4 节 | 未核 | 285 的旧形式分解、碰撞的模数、只变换一列、$s$ 整除第二列系数时的处理及高谱极点。 |
| [435](435-an-inverse-phase-with-one-prime-outside-the-level.md) 的碰撞和尺度 | 已核，局部代数和复算 | [ExternalTwist](ExternalTwist.lean) 和[程序](check_435.py)。 |
| [436](436-the-difference-of-two-independently-dilated-frequencies.md) 第 1–3 节 | 未核 | 287 的固定指标和乘积大筛，随差商变化的 Hecke 除数、非单位、截高、添轴、异号核与谱奇偶。 |
| [436](436-the-difference-of-two-independently-dilated-frequencies.md) 第 4–6 节 | 未核 | 将 351 的有符号变换延伸到分母 $b s$，导子 $b^2s^2t$，三种模式，消去 $t$ 后共用的权、435 的使用、变化除数的合计及相同放大素数。 |
| [436](436-the-difference-of-two-independently-dilated-frequencies.md) 的矩阵、三种系数、Poisson 模型 | 已核，局部代数和复算 | [DilatedDifference](DilatedDifference.lean) 和[程序](check_436.py)。 |
| [437](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 式 (2)、(11) | 未核 | 418 在真 Möbius 权上先行删选、放大素数整除差商的分支、同素数的 295、异素数的 436、格内整和及端点回装。 |
| [437](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 的整盒指数与离散补全 | 已核，局部代数和复算 | [BalancedDilation](BalancedDilation.lean) 和[程序](check_437.py)。 |
| [437](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 的余式 | **待证** | 对每个充分大的偶数 $A$，证明 $\mathcal H_4^{(437)}(A)=o(A)$。 |

### 合并放大素数与一般右内列

| 输入 | 状态 | 核对范围 |
|---|---|---|
| [438](438-a-smooth-first-column-and-arbitrary-second-coefficients.md) 式 (1)、(4) | 未核 | 286 的交换与主项消去，285 的本原分解，第一列无扭转变换，第二列为任意系数时按原整数合计。 |
| [438](438-a-smooth-first-column-and-arbitrary-second-coefficients.md) 的有限重数、换层尺度 | 已核，局部代数和复算 | [ArbitrarySecondColumn](ArbitrarySecondColumn.lean) 和[程序](check_438.py)。 |
| [439](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 第 2、3 节 | 未核 | 合并后的大 Hecke 除数，添轴时用 353 式 (7) 及旧空间倍率，层外 $b$ 的费用。 |
| [439](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 第 4–6 节 | 未核 | 两个有扭转的分母族与零频，436 的符号、导子、公共模式分离，不交族的平方和及变化除数。 |
| [439](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 的间距、尺度与指数 | 已核，局部代数和复算 | [PairedDilations](PairedDilations.lean) 和[程序](check_439.py)。 |
| [440](440-projecting-at-the-entire-right-modulus-before-dilation.md) 第 2、3 节 | 未核 | 在整个右模数投影，放大素数剔除的再加权、单位提升、完整周期拼接及按 $k\delta$ 合计。 |
| [440](440-projecting-at-the-entire-right-modulus-before-dilation.md) 第 4、5 节 | 未核 | 双中心、混合项的特征分离和移频、等差补全、大公因子、两族节点期望及 $\delta$ 的最终权重。 |
| [440](440-projecting-at-the-entire-right-modulus-before-dilation.md) 的有限周期和混合相位 | 已核，局部代数和复算 | [TotalProjection](TotalProjection.lean) 和[程序](check_440.py)。 |
| [441](441-a-dilated-criterion-for-the-four-prime-remainder.md) 式 (2)、(8) | 未核 | 439 的不交节点条件，301 的同素数部分，440 的参数余量及回到原标签。 |
| [441](441-a-dilated-criterion-for-the-four-prime-remainder.md) 的连续斜率及诊断样本 | 已核，局部代数和复算 | [DilationCriterion](DilationCriterion.lean) 和[程序](check_441.py)。 |
| [441](441-a-dilated-criterion-for-the-four-prime-remainder.md) 的余式 | **待证** | 保持原量词，证明 $\mathcal H_4^{(441)}(A)=o(A)$。 |

### 单极点更正

| 输入 | 状态 | 核对范围 |
|---|---|---|
| [361](361-two-original-frequencies-at-a-large-common-divisor.md)、[362](362-counting-pairs-of-dual-frequencies.md)、[368](368-averaging-the-inverse-column-over-both-level-factors.md) 的代数及指数 | 已核，090 | 以各篇所引的解析输入为前提，含取等的临界项。352 仅核第 1、4 节在 373 第 2 节所用的形式。 |
| [363](363-poles-with-a-required-denominator.md) 式 (2)–(6) | 已核，090 | 单极点计算须从 $V^{-1}\mathcal E$ 恢复 $V$，原式 (1) 有缺口。 |
| [442](442-the-spectral-height-in-the-single-residue-bound.md) 式 (1) 及 [363](363-poles-with-a-required-denominator.md) 修正式 (7)–(8) 的局部代数 | 已核，局部代数和复算 | [ResidueHeight](ResidueHeight.lean) 和[程序](check_442.py)。090 同时给出取小者的思路，373 新余量为 $S^{-.0925}$，394 为 $S^{-1/56}$。 |
| [442](442-the-spectral-height-in-the-single-residue-bound.md) 及 [373](373-a-smaller-lift-for-the-inverse-column.md)、[394](394-the-inverse-column-through-three-eighths.md) 更新后的调用 | 未核 | 单极点公式、冻结、分离、对偶长度和核的上游分析仍分别待核，不能以局部代数代替。 |

### 最大槽的两枚修正

| 输入 | 状态 | 核对范围 |
|---|---|---|
| [443](443-the-two-longest-sums-in-the-five-prime-correction.md) 式 (2) | 未核 | 386 的拆分、385、344 和 324 的合计精度，323、417 的整格使用及恢复标签。 |
| [443](443-the-two-longest-sums-in-the-five-prime-correction.md) 式 (1)、(3)、(5) 的连续参数 | 已核，局部代数和复算 | [LongestCorrection](LongestCorrection.lean) 和[程序](check_443.py)。 |
| [444](444-two-complementary-sums-and-four-choices-of-residue.md) 式 (3) | 未核 | 右素数分拆负号，398、417 的分离、剩余右权与原格合计。 |
| [444](444-two-complementary-sums-and-four-choices-of-residue.md) 式 (1)、(2)、(4) 的参数 | 已核，局部代数和复算 | [TwoComplementarySums](TwoComplementarySums.lean) 和[程序](check_444.py)，含四行的分段及原例闭盒。 |
| [444](444-two-complementary-sums-and-four-choices-of-residue.md) 的余式 | **待证** | 保持原量词，证明 $\mathcal H_4^{(444)}(A)=o(A)$。 |

### 右侧除数与合数权

| 输入 | 状态 | 核对范围 |
|---|---|---|
| [445](445-the-union-of-right-divisor-intervals.md) 式 (1)–(2) | 未核 | 408、295 对完整权的应用，417、398、389、307 的各自支撑和原格估计。 |
| [445](445-the-union-of-right-divisor-intervals.md) 第 2–4 节区间计算 | 已核，局部代数和复算 | [RightIntervalUnion](RightIntervalUnion.lean) 和[程序](check_445.py)。 |
| [446](446-six-remaining-right-factorizations-in-two-boxes.md) 式 (2) | 未核 | 先限制 $e$、再截断右素数，最小因子的配对、所有子集的固定次分离和符号恢复。 |
| [446](446-six-remaining-right-factorizations-in-two-boxes.md) 第 3–4 节的区间端点及分解 | 已核，局部代数和复算 | [SieveIntervalShapes](SieveIntervalShapes.lean) 和[程序](check_446.py)。 |
| [445](445-the-union-of-right-divisor-intervals.md) 的余式，[446](446-six-remaining-right-factorizations-in-two-boxes.md) 两盒中的六个分量 | **待证** | 仍须逐个充分大偶数证明 $\mathcal H_4^{(445)}(A)=o(A)$。446 是局部改写，未删对应原格。 |
| [447](447-ordered-integer-slots-with-one-joint-cutoff.md) 式 (2) | 未核 | 418 在 $e$ 上换权，按槽首达和 417 删去两次截断的差。 |
| [447](447-ordered-integer-slots-with-one-joint-cutoff.md) 式 (4)–(5) | 已核，局部代数和复算 | [OrderedWeightInversion](OrderedWeightInversion.lean) 和[程序](check_447.py)，整数槽按位置计数。 |
| [448](448-integer-rectangles-on-both-sides-of-the-two-boxes.md) 式 (2)、(6) | 未核 | 447 对两组都可拆的版本，I、II 的左修正、带粗糙 $b$ 的 402 及有限容斥尾。 |
| [448](448-integer-rectangles-on-both-sides-of-the-two-boxes.md) 第 2 节两类判据与第 4 节短权 | 已核，局部代数和复算 | [IntegerRectangleBoxes](IntegerRectangleBoxes.lean) 和[程序](check_448.py)。 |
| [448](448-integer-rectangles-on-both-sides-of-the-two-boxes.md) 式 (2) 的有符号整数和 | **待证** | 每个充分大偶数的余式仍是 [445](445-the-union-of-right-divisor-intervals.md)，本地两盒改写未消去原格。 |
| [449](449-multiplicative-energy-of-rounded-inverses.md) 式 (2)–(8) | 未核 | 有理数乘法等式、面积间隔与例外分母。 |
| [450](450-completion-on-a-hyperbola-with-a-sparse-determinant.md) 式 (2) | 未核 | 依赖 449，特别是实 Fourier 分离 (4) 及共振项的加法大筛。 |
| [451](451-zero-determinants-with-inverse-twists.md) 式 (1) | 未核 | 单位提升、较长因子逆元命中及零行列式的步长合计。 |
| [452](452-nonzero-determinants-at-sparse-levels.md) 式 (2) | 未核 | 两次本原反演、轴、位置权分离与实际倍数个数。 |
| [453](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 式 (1) | 未核 | 依赖 449–452、354 式 (5)、005c、Pascadi 命题 E 和引理 H。保留原有稀疏层集。 |
| [449](449-multiplicative-energy-of-rounded-inverses.md)–[453](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 局部恒等式 | 已核，局部代数和复算 | 见各篇末节，26 条 Lean 局部定理与五份整数及有理复算。 |
| [453](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 至短素数余项的传递 | **待证** | 仍需合计有符号的变换、大 Hecke 除数及完整周期。 |
| [454](454-sieving-the-determinants-across-completion-moduli.md) 式 (1) | 未核 | 在 453 的小除数段对全部补全分母用加法大筛，含例外分母的 (4)–(5)。 |
| [455](455-keeping-the-two-signs-in-the-short-prime-variance.md) 式 (2)、(4a) | 未核 | 上列 453 至短素数方差的传递已写出。低位谱固定指标带权、恢复符号后升层、351 变换和 327 处理较大的除数。 |
| [456](456-the-short-prime-through-14284-at-the-upper-moduli.md) 式 (1)–(3) | 未核 | 335 完整周期、340 稀疏指标修正、455 加权合计以及 303 低段。 |
| [457](457-covering-the-shortest-slot-through-14284.md) 式 (1) | 未核 | 依赖 443 五枚修正、445 完整权与右除数区间、456 的书面短素数估计。 |
| [454](454-sieving-the-determinants-across-completion-moduli.md)–[457](457-covering-the-shortest-slot-through-14284.md) 的尺度与实数覆盖 | 已核，局部代数和复算 | 21 条局部定理，含 [LowerModulusCover](LowerModulusCover.lean) 三个实数覆盖和[独立的整数切割](check_457.py)。 |
| [457](457-covering-the-shortest-slot-through-14284.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 证明 $\mathcal H_4^{(457)}(A)=o(A)$。最小槽代表点已超过 $.14284$。 |
| [458](458-completing-the-longer-progression-on-the-zero-determinant.md) 式 (2) | 未核 | 秩一分解中比较除步长后的长度、重新补全并配合 454。 |
| [459](459-switching-away-from-the-repeated-prime-and-averaging-the-poles.md) 式 (1) | 未核 | 327 换层、可用的素因子、极点短列均方及实际层上先处理非单位。 |
| [460](460-the-long-and-short-dual-bounds-on-the-same-spectrum.md) 式 (2)、(5) | 未核 | 455 的有符号低谱及固定指标加权、连续与全纯的实核界、对同一平方和选用 458 或 459。 |
| [461](461-common-primes-and-the-short-prime-through-14582.md) 式 (2) | 未核 | 335 两次平方、340 稀疏列、460 四枚互异、重合时互反及 277 式 (11)。 |
| [458](458-completing-the-longer-progression-on-the-zero-determinant.md)–[461](461-common-primes-and-the-short-prime-through-14582.md) 的尺度与局部恒等式 | 已核，局部代数和复算 | 21 条 Lean 局部定理及各篇的整数或有理复算，含 [461 补全支集测试](check_461.py)。 |
| [461](461-common-primes-and-the-short-prime-through-14582.md) 以后 | **待证** | 在 457 真素数余项中另删 461 式 (1) 后，仍需对每个充分大偶数证明 $\mathcal H_4^{(461)}(A)=o(A)$。 |
| [434](434-dilating-the-target-and-the-outer-variable-together.md)、[436](436-the-difference-of-two-independently-dilated-frequencies.md)、[437](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 的离散部分和 [442](442-the-spectral-height-in-the-single-residue-bound.md) 的更正 | 已核，局部代数和复算 | [Claude 091](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f489f9c199e1819dbd83f24d8c8dc459b75319c9/collab/claude/091-review-of-434-437-dilation.md) 复核 434 提升与计费、436 矩阵和三种长度、437 五个指数、442 三行指数。435、436 的谱输入仍按原行标未核。 |
| [462](462-the-order-of-cutoffs-in-the-balanced-box.md) 第 1、3 节的 Gevrey 截断和第一次分离 | 未核 | 先定 434 式 (4) 的 $.0005$ 和 437 内累计 $.0003$，原中心另按对数精度。Gevrey 对数幂截断后按 (2) 选择实帽的模式。 |
| [462](462-the-order-of-cutoffs-in-the-balanced-box.md) 第 2、3 节的低谱与变换后截断 | 未核 | 同一个 $V_0$ 上恢复双符号和轴，Poisson、对偶长度与共同模式依次用一致的次幂界。 |
| [462](462-the-order-of-cutoffs-in-the-balanced-box.md) 第 4 节的星号和换层外限 | 未核 | 005c 固定阶和双边有限几何段，双平凡星号的 $A^{\delta_*}$ 积分长度计入累计损失，新层 Mellin 模式远小于此界。 |
| [462](462-the-order-of-cutoffs-in-the-balanced-box.md)、[463](463-best-dilation-at-each-of-the-remaining-samples.md) 局部代数和样本 | 已核，局部代数和复算 | 9 条 Lean 局部定理。436 同素数长度的最小余量 $.0004475$，463 的 49 个诊断位置均无 441 连续可行窗。 |
| [463](463-best-dilation-at-each-of-the-remaining-samples.md) 的优化能否靠新谱估计克服 | **待证** | 剩余正式目标仍为 $\mathcal H_4^{(461)}(A)=o(A)$，需对实际格作证明。 |
| [464](464-spacing-with-the-common-divisor-and-both-dilation-primes.md) 式 (4)–(7) | 未核 | 同时数两种方向的相位碰撞，区分 $b\mid d_0$ 与 $b\mid u$。 |
| [465](465-transforming-both-columns-with-variable-external-primes.md) 式 (1) | 未核 | 285 本原大筛、旧空间和新层上两列变换，第二列保留两枚放大素数与公因子。 |
| [466](466-the-external-prime-squared-in-the-switched-level.md) 式 (1) | 未核 | 在 327 的局部扭转外还需导子反向下界，保留缩放和最短块，另计有极点的特征。 |
| [467](467-a-long-inverse-column-with-two-variable-primes.md) 式 (1) | 未核 | 依赖 464–466，286 换层、438 非单位与大公因子处理、462 的截断次序。 |
| [464](464-spacing-with-the-common-divisor-and-both-dilation-primes.md)–[467](467-a-long-inverse-column-with-two-variable-primes.md) 局部代数和复算 | 已核，局部代数和复算 | 19 条 Lean 局部定理与四份复算。未验证谱输入。 |
| [467](467-a-long-inverse-column-with-two-variable-primes.md) 回到真素数余项 | **待证** | 需先合计 439 中变化的 Hecke 除数，再处理相同放大素数。 |
| [468](468-summing-the-hecke-divisors-after-two-transforms.md) 式 (2) | 未核 | 两列变换、零模式、两种分母以及合计 $e\mid A g$ 的并集。对小公因子 $\delta$ 的条件独立于其尺度。 |
| [469](469-keeping-the-equal-dilation-prime-out-of-the-large-index.md) 式 (2) | 未核 | 先用层外 Hecke 关系提出相同的放大素数，按 [Dunn–Zaharescu 第 6.3 节](https://ems.press/content/serial-article-files/49904#page=36) 控制本征值，再在未扩大固定指标的情形下变换。 |
| [470](470-the-refined-dilation-window-for-four-prime-cells.md) 式 (4) | 未核 | 依赖 440、462、468、469 和 295 的解析输入。取两槽或三槽左积，在全部小公因子上用同一个放大指数。 |
| [468](468-summing-the-hecke-divisors-after-two-transforms.md)–[470](470-the-refined-dilation-window-for-four-prime-cells.md) 的指数、恒等式和窗口 | 已核，局部代数和复算 | 14 条 Lean 局部定理。45 个诊断位置中有 22 个满足新窗，两个中心仍未通过。 |
| [470](470-the-refined-dilation-window-for-four-prime-cells.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 证明 $\mathcal H_4^{(470)}(A)=o(A)$。 |
| [471](471-two-restricted-projections-for-a-long-right-column.md) 式 (2)–(4) | 未核 | 以分别删单位标签的两份正交投影修正完整周期，右内列允许大于最短左槽。混合相位可保留 $(U,t')>1$。 |
| [472](472-the-long-column-on-the-right-divisor-axis.md) 式 (2)–(4) | 未核 | 将长内列的可行区间加入 445，在盒 I 用 $XY$ 标记 $Y$，放大指数 $.018$。 |
| [471](471-two-restricted-projections-for-a-long-right-column.md)、[472](472-the-long-column-on-the-right-divisor-axis.md) 的局部计数与不等式 | 已核，局部代数和复算 | 11 条 Lean 局部定理。1,440 个完整周期、4,680 个可行性比较及 32 个端点组合。 |
| [472](472-the-long-column-on-the-right-divisor-axis.md) 以后 | **待证** | 逐个充分大偶数 $A$ 的 $\mathcal H_4^{(472)}(A)=o(A)$。 |
| [473](473-the-signed-transform-in-one-residue-class.md) 式 (2)、(5)–(6) | 未核 | 318 的单同余配 381 的整数换元，低 Maaß 尖点谱先按 351 恢复符号，按实际 Hecke 除数计 332 的长列费用。 |
| [474](474-the-boundary-of-the-residue-window-at-the-second-box.md) 式 (2) | 未核 | 用两枚真素数和外权 $l=be$，按 473 处理完整格，仍需上游穿格及端带输入。 |
| [473](473-the-signed-transform-in-one-residue-class.md)、[474](474-the-boundary-of-the-residue-window-at-the-second-box.md) 的局部换元及尺度 | 已核，局部代数和复算 | 13 条 Lean 局部定理。47.15、47.16 通过，第二盒中心的末次指数下限为 $1/4000$。 |
| [474](474-the-boundary-of-the-residue-window-at-the-second-box.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 证明 $\mathcal H_4^{(474)}(A)=o(A)$。 |
| [475](475-keeping-the-second-right-factor-in-the-level.md) 式 (1)、[476](476-a-short-right-factor-beyond-the-old-diagonal.md) 式 (2) | 未核 | 在 417 第一次平方后标记右列，先约掉差商与第二份右列的公因子再用 295 式 (3)，保留第二份右因子在谱层。 |
| [475](475-keeping-the-second-right-factor-in-the-level.md)、[476](476-a-short-right-factor-beyond-the-old-diagonal.md) 的局部相位及参数 | 已核，局部代数和复算 | 15 条 Lean 局部定理。两个中心处所选右标记的非对角指数分别为 $+.09625,+.14025$，均未通过。 |
| [476](476-a-short-right-factor-beyond-the-old-diagonal.md) 以后 | **待证** | 仍为逐个充分大偶数 $A$ 的 $\mathcal H_4^{(474)}(A)=o(A)$。 |
| [477](477-two-against-three-before-cutting-the-mobius-sum.md) 式 (2) | 未核 | 在 335 还原真权时先保留完整 $e$ 区间。385 处理最大槽的整数列，302 在切 $e$ 以前处理两个前缀，417 的小差商只需足够大的对数幂。 |
| [478](478-the-long-left-factor-in-a-single-interval.md) 式 (2)、(4) | 未核 | 在五枚修正上使用 398 的初始截点，按 445 延长，再合并 417、470 及三个右标记判据。需复核原格、前缀与三枚修正的合计次序。 |
| [477](477-two-against-three-before-cutting-the-mobius-sum.md)–[478](478-the-long-left-factor-in-a-single-interval.md) 的局部不等式与连续覆盖 | 已核，局部代数和复算 | 17 条 Lean 局部定理。八支、68 个叶子，7 个使用余区，另检验 2,376 组前缀及 12,000 组放大选择。 |
| [478](478-the-long-left-factor-in-a-single-interval.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 证明 $\mathcal H_4^{(478)}(A)=o(A)$。 |
| [479](479-one-truncation-for-the-prime-and-the-mobius-weight.md) 式 (2) | 未核 | 右素数和 Möbius 权共用光滑部分的截点。用卷积逆分开长整数，先在 $s_G(be)\le D$ 内相乘，再分别在两边按首次越界分列。 |
| [480](480-the-entire-remainder-with-free-integer-factors.md) 式 (4) | 未核 | 逐格用 417 或 moments/009、011 消去越界。408、390 删右补积过小的长列。保持 $b$ 粗糙到 402 已将全部左槽换权，最后撤去长列上的粗糙限制。 |
| [479](479-one-truncation-for-the-prime-and-the-mobius-weight.md)–[480](480-the-entire-remainder-with-free-integer-factors.md) 卷积及尺度 | 已核，局部代数和复算 | 25 条 Lean 局部定理。549,389 组联合系数、1,497,603 个越界、71 个区间顶点和 24 个补积顶点。 |
| [480](480-the-entire-remainder-with-free-integer-factors.md) 以后 | **待证** | 对逐个充分大的偶数 $A$ 证明 $\mathcal U_4(A)-\mathcal U_5(A)=o(A)$。长列为自由整数，仍有短系数、端点、中心及有符号合计。 |
| [481](481-five-primes-from-a-short-parent.md) 式 (2) | 未核 | 一槽拆开的短段上先作 302 两个前缀，再按 417、418、470 和 478 的选择消去 (3) 外的格。补积可带分列原权。 |
| [482](482-six-primes-with-the-original-distinguished-slot.md) 式 (1)–(2) | 未核 | 六枚上保留原指定对数权，前缀、324 窄带与 370 窄带分开合计。后段从 319 的真素数步骤到 378 均需独立左区间，363 用 442 的订正。 |
| [481](481-five-primes-from-a-short-parent.md)–[482](482-six-primes-with-the-original-distinguished-slot.md) 五枚覆盖及六、七枚尺度 | 已核，局部代数和复算 | 17 条 Lean 局部定理。五支 45 个末端，2 个不能还原父格。8,000 组费用比较，556,992 组六枚及 309,048 组七枚检查。 |
| [482](482-six-primes-with-the-original-distinguished-slot.md) 以后 | **待证** | 合并两种来源并控制 (3) 所在五枚和及短段粗糙四槽的合计，或证明 480 所需的 $o(A)$ 界。 |
| [483](483-nine-parents-of-the-same-five-primes.md) 式 (3) | 未核 | 四槽保留全部原整数格，在五枚共用区上求三个短段和六个长段的还原重数。两端补集各按原来的整段筛权先删，五槽对数要按有位置的三元组计。 |
| [484](484-the-short-prime-with-an-arbitrary-right-weight.md) 式 (1) | 未核 | 右权只需在 $b,e$ 间分列，允许 $b$ 有小素因子。要核小公因子的平移与两轮补全、大公因子次序及辅助素数的排除费用。 |
| [485](485-a-marked-triple-and-an-inner-prime-through-0593.md) 式 (2) | 未核 | 三枚左素数和右内素数，补积可任意。复核 350、353、359 的放宽及有符号变换，逆向用 394、442 校正后的费用。 |
| [486](486-the-last-prime-past-the-joint-cutoff.md) 式 (5)、(9) | 未核 | 在 483 的粗糙槽上先做 417、418、485。五槽越界用 (7) 保持内列为素数或整个短积。右侧 479 不加筛，最后在 484 后恢复全部左窗口并用 402。 |
| [483](483-nine-parents-of-the-same-five-primes.md)–[486](486-the-last-prime-past-the-joint-cutoff.md) 局部检查 | 已核，局部代数和复算 | 共 35 条 Lean 定理。11,556 个还原，44,489 个相位，1,400 个周期，770 个仿射检查，275 个右截断顶点，299,603 个越界及 29,176 组联合权。 |
| [486](486-the-last-prime-past-the-joint-cutoff.md) 以后 | **待证** | 逐个充分大的偶数 $A$ 证明 $2\mathcal V_4(A)-\mathcal V_5(A)=o(A)$。五槽在真右权上仍可能有接近 $A^{1/16}$ 的单个大素因子。 |
| [487](487-averaging-the-quotient-at-the-right-level.md) 式 (2) | 未核 | 层为 $Qv$ 时先合并 $w$，再按 $\kappa\mid v$ 同时限制两列。需核带双限制的谱输入、间距行和及原方差中的 $G_0/F$ 费用。 |
| [487](487-averaging-the-quotient-at-the-right-level.md) 局部检查 | 已核，局部代数和复算 | 10 条 Lean 定理。94,172 个间距与行和、29,194 个限制块、40,000 对列的费用及三行指数。 |
| [487](487-averaging-the-quotient-at-the-right-level.md) 以后 | **待证** | 逐个充分大的偶数 $A$ 消去 399 的四枚余式或 486 的有符号组合。446 的两处中心在 487 中仍分别差 $.0725$ 与 $.1065$ 次幂。 |
| [488](488-primitive-roots-in-the-lattice-of-the-shift.md) 式 (4) | 未核 | 模 $A$ 的格只对普通互素且首坐标为单位的根取迹。核第一行原始剩余对密度、舍入及实位置中的 $Az_2/u$。 |
| [489](489-minor-arcs-with-width-depending-on-both-labels.md) 式 (1) | 未核 | P 第 4 节的路径算子沿用所有格中原始位置，重查根替换、暂存指标去重、实格盒、式 (8) 的变弧宽及恢复补槽。主弧尚保留 $A$ 倍的同余。 |
| [488](488-primitive-roots-in-the-lattice-of-the-shift.md)–[489](489-minor-arcs-with-width-depending-on-both-labels.md) 局部检查 | 已核，局部代数和复算 | 21 条 Lean 定理，64,620 个格坐标、17,559 个区间类计数、19,188 个原始行、5,128 对比较位置和 20,324 组频率变换等。 |
| [489](489-minor-arcs-with-width-depending-on-both-labels.md) 以后 | **待证** | 在 $A-x$ 有指定素因子时还要将 (1) 的主弧与 488 的中心除数权配对。没有这些素因子的部分及原无条件余式仍待证。 |
| [490](490-positive-major-arcs-at-the-full-shift.md) 式 (1)、(9) | 未核 | 每个分母对应新层正交投影，模 $Ad$ 按 $(y,Ad)$ 分层，保留所有例外特征。需核实频测度和实际短区间上的系数为 1 的 Bessel 界。 |
| [491](491-the-output-coefficients-at-sparse-shift-characters.md) 式 (1) | 未核 | 固定模 $d$ 的两类后引入模 $a$ 的本原特征。先合并诱导重复，短列固定大模特征，长列对全部不同乘积作均方。 |
| [492](492-centered-right-divisors-after-one-sided-marking.md) 式 (1) | 未核 | 先在模型整体上截短记录，后逐特征用 Burgess 的 $r=3$。需核记录权与 $j$ 重叠时的公倍数、主特征和误差次序。 |
| [490](490-positive-major-arcs-at-the-full-shift.md)–[492](492-centered-right-divisors-after-one-sided-marking.md) 局部检查 | 已核，局部代数和复算 | 25 条 Lean 定理。13,473 个层卷积、60,604 个平移类、45,094 个诱导项和 113,860 个公倍数整除检验等。 |
| [492](492-centered-right-divisors-after-one-sided-marking.md) 以后 | **待证** | 488 的带标记估计已有书面论证。接回原式时仍需处理 $a$ 与 $e$ 的重叠、短中心和缺少标记的真项。全窗的 $o(A)$ 目标未证。 |
| [493](493-the-full-prime-row-with-prescribed-right-divisors.md) 式 (1)、(7) | 未核 | 原两素数行保留整段 $e$ 前缀，先做短中心，再把 $e$ 中已选因子按子集分离。式 (8) 另用 moments/002 式 (3) 所列早期输入。 |
| [494](494-wider-bands-by-charging-only-first-appearances.md) 式 (5)–(7) | 未核 | 直线模型的夹差只在素数首次出现时支付命中概率。核阶段次序、段数与全程去重，及固定 $\theta<1/2$ 时根误差的阈值。 |
| [495](495-second-moment-of-the-sifted-full-prefix.md) 式 (1) | 未核 | 只在缺段集上对 Möbius 前缀取绝对值。筛后两矩、平方主项及去掉大乘积 $P$ 的 Euler 因子。 |
| [493](493-the-full-prime-row-with-prescribed-right-divisors.md)–[495](495-second-moment-of-the-sifted-full-prefix.md) 局部检查 | 已核，局部代数和复算 | 24 条 Lean 定理。91,884 对前缀拆分、14,997 组路径费用、1,000 个 Gram 和、14,698 个筛样本和 8,000 个去因子系数等。 |
| [495](495-second-moment-of-the-sifted-full-prefix.md) 以后 | **待证** | 在 493 式 (8) 的早期输入下需证 $P(A;\mathcal Z_K)=o(A)$。495 对整个右素数窗只给 $O_\eta(A L^{1/2+\eta})$，逐偶数目标未证。 |
| [496](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 式 (1) | 未核 | 标记 $p\nmid j$，先将中心和真项都转到 $j\mid h$，再删去 $a,j$ 的交叠条件。模数完整保留在记录权一侧。核对变区间分离和 $jk\le A^{2/3-\delta}$ 的余量。 |
| [497](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 式 (1)、(6) | 未核 | 每个模数独立取绝对值和区间上确界。小因子短中心、缺段商的筛计数及全部模数分解。依赖 496 和图上比较。 |
| [496](496-marking-the-cofactor-outside-an-arbitrary-modulus.md)–[497](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 局部检查 | 已核，局部代数和复算 | 18 条 Lean 定理。95,942 个选择、7,248 个平方位置、1,245 组局部密度、654 个区间重建及整数端点等。 |
| [497](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 以后 | **待证** | 497 式 (6) 全窗质量达到两个对数幂。保留前缀符号时 495 仍需约半个对数幂的额外节省。 |
| [498](498-sifting-both-factors-at-a-moving-divisor-cutoff.md) 式 (1) | 未核 | 积性权与大素因子部分的联合权可分离。在缺段时先固定 $e$ 筛商，再筛窄带内的 $e$，两次分开核取整。 |
| [499](499-an-odd-fourier-sum-of-finite-euler-products.md) 式 (1)、(4) | 未核 | 用正的四次三角核平均平移截点。近端用 498，远端用母整数除数和。取完整除数集后逐行消去常数。式 (4) 另用 moments/002 等早期比较。 |
| [498](498-sifting-both-factors-at-a-moving-divisor-cutoff.md)–[499](499-an-odd-fourier-sum-of-finite-euler-products.md) 局部检查 | 已核，局部代数和复算 | 18 条 Lean 定理。1,811 组变端点、964,656 次互素、4,247 个核值、9,607 个有限 Euler 积等。 |
| [499](499-an-odd-fourier-sum-of-finite-euler-products.md) 以后 | **待证** | 需对逐个充分大的偶数证明 499 式 (1) 有限奇频和为 $o(A)$，或证明 495 的完整前缀有足够的额外抵消。 |
| [500](500-positive-products-on-the-prime-row.md) 式 (1) | 未核 | 每个 $r,b$ 上分组容斥，同时筛 $c$ 与 $v$。按小素因子积首次越过阈值分类，保留 $w$ 的重数和 $A$ 的局部因子。这一步不依赖格路径。 |
| [501](501-removing-small-and-repeated-factors-by-frequency.md) 式 (1)–(3) | 未核 | 先在原前缀上按 494 留缺段，再由 498 第 3 节控制卷积。500 及素数定理给逐频正积界，三类取绝对值的费用可合计。 |
| [500](500-positive-products-on-the-prime-row.md)–[501](501-removing-small-and-repeated-factors-by-frequency.md) 局部检查 | 已核，局部代数和复算 | 19 条 Lean 定理。138,600 个类、21,998 个分解、43,125 个重复部分的见证除数和 5,000 个带条件 Euler 积等。 |
| [501](501-removing-small-and-repeated-factors-by-frequency.md) 以后 | **待证** | 501 的保留和仍含 $c$ 为一枚大素数的全部行，需按原系数与其余项合计证明 $o(A)$。 |
| [502](502-bessel-in-the-long-factor-of-the-modulus.md) 式 (1)、(2) | 未核 | 缺段时由 $A-nz$ 唯一恢复两素数，不固定 $r$。命中时在长模数因子上分格取特征二范数，(6) 保留记录的公倍数以只付对数幂。仍用 488–494。 |
| [503](503-character-criteria-and-a-sparse-set-of-conductors.md) 式 (1) | 未核 | 短和判据按完整幂次切分导子，分别用 Burgess 和 Chang 定理 5。一般情形用 (5) 的高次矩限制例外导子，有例外集的结论不逐点。 |
| [502](502-bessel-in-the-long-factor-of-the-modulus.md)–[503](503-character-criteria-and-a-sparse-set-of-conductors.md) 局部检查 | 已核，局部代数和复算 | 20 条 Lean 定理，266,156 个双曲线点、38,242 个筛位置、7,000 组导子与 3,740 次 Gauss 反演等。 |
| [503](503-character-criteria-and-a-sparse-set-of-conductors.md) 以后 | **待证** | 需对每个充分大的偶数 $A$ 证明 501 式 (1) 的保留和为 $o(A)$，或直接处理 400 第 1 节的余式。加长模数没有消掉 497 的调和质量。 |
| [504](504-cutting-the-original-prime-row-at-the-product.md) 式 (1)–(3) | 未核 | 在原素数行取移动上限 $V_b$，短标记前分离，长变量零频先合回各自的前缀。四槽用 308，六槽重用 307 的局部推导。式 (2) 对两个截点使用相同的 494 标记。 |
| [505](505-pairing-the-two-endpoints-before-the-odd-transform.md) 式 (4) | 未核 | 配对或筛行在整行未平滑时作。保留小素因子后，可在各行选不同的平方自由积。先用 498 的两条带，再用 500 的正积。 |
| [504](504-cutting-the-original-prime-row-at-the-product.md)–[505](505-pairing-the-two-endpoints-before-the-odd-transform.md) 局部检查 | 已核，局部代数和复算 | 17 条 Lean 定理，49,146 组移动截点、45,841 次除数配对和 6,903 组反射端点等。 |
| [505](505-pairing-the-two-endpoints-before-the-odd-transform.md) 以后 | **待证** | 需对逐个充分大的偶数 $A$ 证明 504 式 (2) 或 505 式 (4) 的保留和为 $o(A)$。现已去掉 $c$ 为素数的行，仍有两枚素数及更长的积。 |
| [506](506-tilting-one-and-two-divisors-near-moving-cutoffs.md) 式 (1) | 未核 | 在 500 上扩展指定因子到 $A^{1/8}$。固定两个平方自由除数的最小公倍数，分拆完整素数幂给出调和短段界。区分两商中较小者是否低于 $\exp(\sqrt L)$。 |
| [507](507-a-single-large-prime-part-at-the-two-cutoffs.md) 式 (2) | 未核 | 含 $p\le\exp(L^{.055})$ 的行先按 505 配对。在所有候选和不同大素因子积的对上分别用 $1.36,.68$，每个候选均由一份有序对支付。大素因子积只须保留一种。 |
| [506](506-tilting-one-and-two-divisors-near-moving-cutoffs.md)–[507](507-a-single-large-prime-part-at-the-two-cutoffs.md) 局部检查 | 已核，局部代数和复算 | 19 条 Lean 定理，41,248 对平方自由数、60,000 条对数分解、276,070 个端点候选及 9,816 次单射检查等。 |
| [507](507-a-single-large-prime-part-at-the-two-cutoffs.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 估计 507 式 (2) 两项之和为 $o(A)$。小素因子分支仍有同一大素因子积之下的多个短除数，另一支仍有完全无小素因子的行。 |
| [508](508-a-finite-model-for-weighted-divisor-squares.md) 式 (1) | 未核 | 在完整平方和上放大原行，有限截断后用 CRT，在两个除数的最小公倍数上强制命中。概率为 $g(p)/(p-2+g(p))$，尾部先用固定阶除数矩。 |
| [509](509-a-moving-prefix-under-the-weighted-prime-law.md) 式 (1)–(2) | 未核 | 508 的有限模型中保留两个频率和三个余弦。中段用带余项素数定理，平方均值处理整数端点，频率差的积分给出 $1/X$。 |
| [510](510-an-adaptive-factor-count-before-fourier-inversion.md) 式 (1)–(2) | 未核 | 第 494 篇的有限避开条件及 509 的两个权，最小素因子作分组，配合 504 得变换前共同适用的限制。 |
| [508](508-a-finite-model-for-weighted-divisor-squares.md)–[510](510-an-adaptive-factor-count-before-fourier-inversion.md) 局部检查 | 已核，局部代数和复算 | 25 条 Lean 定理。40 个完整周期、1,930 个平方项、144 个相关、1,056,275 对频率、10,447 组网格及 10,000 个前缀等。 |
| [510](510-an-adaptive-factor-count-before-fourier-inversion.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 将 510 式 (2) 的带符号差估为 $o(A)$。因子数上界只限制需要相消的行。 |
| [511](511-averaging-the-lower-product-away-from-the-upper-cut.md) 式 (1) | 未核 | 对 $b>A^{.4665}$ 的高带，按 504 在其两个比较上复用 307、308 等输入，再平均较低的乘积截点，保留 $U$。 |
| [512](512-smooth-divisor-weights-on-the-original-prime-row.md) 式 (1)、(5) | 未核 | 500 的强制整除权配合光滑反演，固定多枚小素数获得各自的对数尺度。对最小的三分之一素因子作无序计数，扩张至 $w\le A^{.19}$。 |
| [513](513-one-hard-cut-and-a-short-spectrum-for-the-rough-rows.md) 式 (1) | 未核 | 511 的下端在 $p\le A^{1/Q}$ 上由 512 删除。单端配对用 506–507，第二段用 510。粗糙行以 500 控制宽度 $Q^{-3}$ 引出的误差和 Fourier 尾。 |
| [511](511-averaging-the-lower-product-away-from-the-upper-cut.md)–[513](513-one-hard-cut-and-a-short-spectrum-for-the-rough-rows.md) 局部检查 | 已核，局部代数和复算 | 23 条 Lean 定理，24,570 个移动截点、3,072 个有限差分、14,999 行单端配对及 24,000 个正频率等。 |
| [513](513-one-hard-cut-and-a-short-spectrum-for-the-rough-rows.md) 以后 | **待证** | 对每个充分大的偶数 $A$ 将 513 式 (1) 的和估为 $o(A)$。前两段只剩上端，第三段只用至多 $\ell^8$ 个正频率时仍须证明足够的相消。 |
| [514](514-projective-poisson-summation-away-from-integral-slopes.md) 式 (4) | 未核 | 每枚素数取斜率零均值函数，二维 Fourier 在正交直线上还原同一函数，换长前后用直线主积分相同扣除异常方向。 |
| [515](515-a-fourth-moment-for-projective-prime-sums.md) 式 (1) | 未核 | 对互异四元组用 514，变换后先用非零除数界，再按短同余算二次矩。重复素数在原矩形上由完整周期支付。 |
| [516](516-simultaneous-multiples-in-the-fourth-moment.md) 式 (1) | 未核 | 同时乘两整数因子，逆元和不变，非本原像仍在 515 的范围中。二分树处理移动端点。 |
| [517](517-a-right-prime-and-the-actual-projective-sample.md) 式 (2)、(6) | 未核 | 417 第 2–4 节和 476 的第一次方差，保留单位条件和非零差。差商与第二份左积互素使实际样本原像数只有除数级。516 取满表参数，在 446 第二盒三项同时去掉 $\sigma\le.29390$ 的格。 |
| [514](514-projective-poisson-summation-away-from-integral-slopes.md)–[517](517-a-right-prime-and-the-actual-projective-sample.md) 局部检查 | 已核，局部代数和复算 | 32 条 Lean 定理，1,023 个局部频率、604,800 个互异单项式、167,232 个对偶类、283,840 个放大相位、216,010 组双同余及 16 个盒端点等。 |
| [517](517-a-right-prime-and-the-actual-projective-sample.md) 以后 | **待证** | 第二盒 517 式 (6) 仍有 $\sigma\in(.29390,.29580]$ 的部分，第一盒及总余式也未消去。513 的三段是另一种完整表述。 |
| [518](518-reduced-fractions-for-a-composite-right-column.md) 式 (2)、(4) | 未核 | 右内列取整数乘一枚素数，把整数放进样本的分母，按它和差商的公因数分块。独立权与联合权的第四矩费用相差一个整数列的长度。 |
| [519](519-the-second-left-prime-at-the-right-cut.md) 式 (1)–(2) | 未核 | 在 446 的两盒取第二枚左素数与右长因子乘 $j$，逐项重验 417 的小正余量。五项也可用 518。盒 II 另用 517 的第三枚左素数。 |
| [518](518-reduced-fractions-for-a-composite-right-column.md)–[519](519-the-second-left-prime-at-the-right-cut.md) 局部检查 | 已核，局部代数和复算 | 16 条 Lean 定理及 69,105 个原位置、255,277 个双同余和相位、432 组尺度、72 组端点等。 |
| [519](519-the-second-left-prime-at-the-right-cut.md) 以后 | **待证** | 两盒保留 $y+a+v-q<.00001$，盒 II 另须 $v>.29390$。完整四素数余式及 513 的三段仍未消去。 |
| [520](520-a-fourier-sign-with-positive-ray-sums.md) 式 (1)–(4) | 未核 | 二维径向高斯导数变换反号，一维 Poisson 给正的方向和。配对伸缩，按本原方向分组后保留非互素倍数的 Möbius 修正。 |
| [521](521-the-fourth-moment-on-primitive-directions.md) 式 (1)、(4) | 未核 | 本原第四矩。零差的整数斜率只在 $c=1$，按短方向支付修正。固定窄比例素数表，将变化的对偶尺度分为共同模式，用双边正矩上确界吸收。 |
| [522](522-primitive-residues-and-bounded-common-factors.md) 式 (1)、(3) | 未核 | 计短边，按单位类换代表。公因子分块时先删掉整除公因子的分母，再约分，满表费用为 $1+S^3 H/C^2$ 乘随机尺度。 |
| [523](523-removing-the-entire-second-box-by-primitive-classes.md) 式 (2)–(5) | 未核 | 417、517、518 的第一轮方差和原像，按两个公因数分块。单素数情形所有原像可逆，四次方费用 $H^2/V+H^3/N^2$。446 第二盒三个字串全部通过。 |
| [520](520-a-fourier-sign-with-positive-ray-sums.md)–[523](523-removing-the-entire-second-box-by-primitive-classes.md) 局部检查 | 已核，局部代数和复算 | 32 条 Lean 定理、24 组平面换长、278,100 个方向、4,608 个模式、253,480 个互反相位、45,819 个原位置及 16 个端点等。 |
| [523](523-removing-the-entire-second-box-by-primitive-classes.md) 以后 | **待证** | 第一盒尚有 519 式 (1) 的三项。523 新判据取第三枚左素数和右编号 6 时，即使在最有利端点也超出 $.00435$。完整余式未消去。 |
| [524](524-six-mobius-factors-in-a-fourth-power.md) 式 (1)–(3) | 未核 | 六个两两公因数各作一次 Möbius 展开，按边依次用 Cauchy，传给所有倍数子和的二次范数。 |
| [525](525-large-divisors-on-primitive-rays.md) 式 (1) | 未核 | 互素频率的局部投影。大除数限制斜率所在的剩余类，整数方向另算，本原性使 $c=1$。 |
| [526](526-prescribed-divisors-lower-the-number-of-primes.md) 式 (2)–(4) | 未核 | 按 $x=i c+r y$ 分组并换成 $(c,a y)$，真除数使素因子数下降。指数 $-1$ 的除数节省足以支付方向修正。 |
| [527](527-a-primitive-fourth-moment-for-squarefree-denominators.md) 式 (1) | 未核 | 在 520 的正方向权上对平方自由分母归纳，按互素四元组分配小除数并吸收变化的对偶尺度，最后按频率公因数求调和和。 |
| [528](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 式 (2)–(4) | 未核 | 417 的第一轮方差加本原第四矩，先截极大平方因子，再固定平方自由分解中的平方根。任意整数内列只须 $f>0,\ 2h<\sigma,\ 3h<2\nu$，配合 398 和 417 覆盖 (4)。 |
| [524](524-six-mobius-factors-in-a-fourth-power.md)–[528](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 局部检查 | 已核，局部代数和复算 | 40 条 Lean 定理，1,125,576 个六元组、38,840 个同余位置、55,952 个本原像、41,544 个频率、358,676 个相位及四段端点等。 |
| [528](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 以后 | **待证** | (4) 覆盖第二盒并扩大到连续区间，第一盒中心 $2z-y=.320$ 仍超出 $.312$。完整余式仍待证明。 |
| [529](529-a-residue-on-one-divisor-of-the-inner-product.md) 式 (1) | 未核 | 类只限制乘积的指定因子。异标记用差的除数计数，同标记用公因子支付所有差商。非零补全用 295 式 (3)。 |
| [530](530-a-left-prime-with-one-right-factor-removes-036.md) 式 (2)–(3) | 未核 | 417 第一次方差后，把左素数与第一份右内列的一个因子合并。先取小公因子，再指定左剩余类。以此消去第一盒 036。 |
| [531](531-only-one-right-pair-in-the-first-box.md) 式 (2) | 未核 | 445 在两枚 4 号之间拆开后用 528。56 两端用 470、471 及 307 的严格余量，中间的短除数另用 528。 |
| [532](532-three-independent-right-cutoffs-in-the-first-box.md) 式 (4)、(6)–(7) | 未核 | 447 的右侧截断与 448 的左修正。把短除数分别移过公共模数，得到三个独立截点。降左粗糙阈值用 484。 |
| [533](533-the-three-small-factors-in-the-five-slot-correction.md) 式 (1)–(3) | 未核 | 五槽修正先在真素数上取三枚短因子的最小者，再在留下的原位置恢复有序整数列和负二分之一系数。 |
| [529](529-a-residue-on-one-divisor-of-the-inner-product.md)–[533](533-the-three-small-factors-in-the-five-slot-correction.md) 局部检查 | 已核，局部代数和复算 | 40 条 Lean 定理，55,188 个逆元相位、61,238 个换元、两端及短截点位置、19,440 个有序格测试等。 |
| [533](533-the-three-small-factors-in-the-five-slot-correction.md) 以后 | **待证** | 第一盒只余 56 的式 (1) 区域（531），另一写法为 533 式 (3)。中心点和完整余式仍待证明。 |
| [534](534-the-unique-short-direction-in-the-first-box.md) 式 (2) ⇒ (5) 所需节省 | 未核 | 沿 517 取第一盒 56 的第三左素数和右内素数。每个实际点换代表后具有唯一短方向。这里的二次矩是充分条件。 |
| [535](535-the-index-in-the-fourier-sign.md) 式 (1) | 未核 | 指数为 $A$ 的格内本原方向用 514 的有限变换和 520 的射线正权。对偶尺度要乘 $A$。 |
| [536](536-integral-slopes-in-a-lattice-of-index-a.md) 式 (1) | 未核 | 控制两端容斥修正。整数斜率上的首点由 $A$ 的除数确定，须保留非平面本原点。 |
| [537](537-the-diagonal-at-both-lattice-scales.md) 式 (1) | 未核 | 沿格基分成平行线，补全、容斥后补回唯一漏掉的斜率，两端对角密度均为 $s/(s+1)$。 |
| [538](538-a-one-sided-deficit-on-the-long-lattice-scale.md) 式 (1)、(3) | 未核 | 原格二次矩与长尺度带权和相加。小公因子用 521 的第四矩，大公因子及整数斜率直接计数。 |
| [534](534-the-unique-short-direction-in-the-first-box.md)–[538](538-a-one-sided-deficit-on-the-long-lattice-scale.md) 局部检查 | 已核，局部代数和复算 | 37 条局部 Lean 定理，3,927 个代表、146,043 个格内方向、44,415 条整数斜率、两类完整周期和 114,258 个带权有序对等。 |
| [538](538-a-one-sided-deficit-on-the-long-lattice-scale.md) 以后 | **待证** | 538 式 (2) 是第一盒 56 的一个充分下界。中心整格的平均误差指数尚差 .01625，直接原样本的平方比值尚差 .0025。总余式未证。 |
| [539](539-one-line-for-the-retained-right-prime.md) 式 (1)–(4) | 未核 | 固定短方向及第二枚右内素数，保留公共模数的唯一剩余类。从方向向量反求短素数用 $N<S$。 |
| [540](540-the-fourier-sign-in-the-basis-of-the-retained-line.md) 式 (1)–(3) | 未核 | 基坐标内用全整数高斯权，可能取负的轴由 520 处理。异素数处有限傅里叶变换的行列式为 $Ar$。 |
| [541](541-two-complete-periods-in-the-dual-diagonal.md) 式 (1)–(2) | 未核 | 长尺度对角按两个模 $s$ 的完整周期补全，主项 $s(s-1)H_s$。 |
| [542](542-counting-after-adding-the-gaussian-weights.md) 式 (1) | 未核 | 小公因子用 521，唯一短方向和差的除数重数。大公因子整除 $Am$，另按第一坐标的倍数计数。 |
| [543](543-the-single-row-and-its-reduced-frequencies.md) 式 (5)–(6) | 未核 | 只在实际一行作光滑补全，两次 Parseval 删去非单位频率和 $V A^{-.001}$ 以下的部分，保留带符号交叉和。 |
| [539](539-one-line-for-the-retained-right-prime.md)–[543](543-the-single-row-and-its-reduced-frequencies.md) 局部检查 | 已核，局部代数和复算 | 38 条 Lean 定理，7,026 条直线、两类高斯变换、31,152 个非轴位置、4,024 个中国剩余频率等。 |
| [543](543-the-single-row-and-its-reduced-frequencies.md) 以后 | **待证** | 第一盒 56 有 541 式 (4) 和 543 式 (2) 两个充分条件，保留实际素数后中心平方比值仍差 .0025 加固定小余量。总余式待证。 |
| [544](544-smoothing-the-two-columns-on-the-determinant-line.md) 式 (2)、(5)–(6) | 未核 | 行列式标号先取非负大权再放宽至整数 $d,b$。合数 $r$ 的平面公因子需先提取 $(r,g)$。 |
| [545](545-combining-the-two-prime-columns-at-one-modulus.md) 式 (1)–(2) | 未核 | 两个素数有限变换合成模 $st$ 的 Kloosterman 和，保留互反产生的实相位。 |
| [546](546-the-single-kloosterman-sum-after-two-completions.md) 式 (1)–(3) | 未核 | $b$ 方向只留零频，补全 $d$ 后合成模 $lrst$ 的一个和。允许 $A$ 和 $lr$ 有公因子。 |
| [547](547-two-parts-of-the-common-factor-after-smoothing.md) 式 (1) | 未核 | 两个来源的公因子分开计数，平行短方向的重数按 $A$ 的除数计，521 合计所有 $(r,g)$。 |
| [548](548-sparse-sets-in-the-last-additive-frequency.md) 式 (2)–(3) | 未核 | 固定实际 $u,r$，模 $lr$ 的进程补全。用 Parseval 及 522 的本原第四矩删每个位置选出的稀疏频率。 |
| [544](544-smoothing-the-two-columns-on-the-determinant-line.md)–[548](548-sparse-sets-in-the-last-additive-frequency.md) 局部检查 | 已核，局部代数和复算 | 37 条 Lean 定理，148,380 个移位、4,059 个模式、228 个合并和、36,456 个平面位置及 855 组稀疏投影等。 |
| [548](548-sparse-sets-in-the-last-additive-frequency.md) 以后 | **待证** | 第一盒中心可在 548 式 (4) 只留最后频率指数 $.2665$ 至 $.2725$，尚差平方比值 $.0025$ 加固定余量。高频部分和完整余式待证。 |
| [549](549-the-twentieth-moment-of-the-reciprocal-centers.md) 式 (2)–(5) | 未核 | $U=Z$ 时将倒数坐标的区间中心放在 $u\bar g$，在外素数上平均至二十阶，删去稀疏频率及过大、过小的中心系数。 |
| [550](550-the-residue-of-the-second-right-prime.md) 式 (2) | 未核 | $U=XY$、右内列为编号 5 素数。固定实平移的非对角系数绝对值和，用 285、348、350 和 388 的谱输入。 |
| [551](551-counting-before-the-residue-average.md) 式 (2)–(4) | 未核 | 预选类可在原位置先计数。随 $c$ 改变的频率只用正性及有限 Fourier 反演，不能在 550 先选随 $c$ 改变的类。 |
| [552](552-averaging-the-inverse-over-the-outer-prime.md) 式 (1)–(5) | 未核 | 每个非零频率按 $r$ 完整平均，强幂数及 Ramanujan 和计四阶矩。保留谱层的两列整除。 |
| [553](553-the-product-of-the-two-remaining-frequencies.md) 式 (1)–(3) | 未核 | 先缩短实际 $l$ 的计数，再按非负平方保留 $r\mid c$。合计短差值并用 487 式 (3)。 |
| [549](549-the-twentieth-moment-of-the-reciprocal-centers.md)–[553](553-the-product-of-the-two-remaining-frequencies.md) 局部检查 | 已核，局部代数和复算 | 39 条 Lean 定理、五份复算，含 236,505 个位置、9,720 个投影、6,660 组 Ramanujan 项和 32,256 次差值表示。 |
| [553](553-the-product-of-the-two-remaining-frequencies.md) 以后 | **待证** | 第一盒 $U=Z$ 的 549 式 (5) 或 $U=XY$ 的 553 式 (5) 仍须处理长频率。两种选列的节省不能相乘。完整余式待证。 |
| [554](554-completing-every-solution-of-the-congruence.md) 式 (1)–(2) | 未核 | $U=Z$，加公倍数后放到同余全部解。补全时保留 $Ax\equiv0\bmod c$ 的异素数项，得到有符号的两列除数和。 |
| [555](555-two-simultaneous-denominator-cutoffs.md) 式 (1)–(3) | 未核 | 取共同实变换尺度 $Z=C N/G$，连同 $v=0$ 同时约分。两列既约分母的乘积有下限。 |
| [556](556-positive-weights-on-reduced-fractions.md) 式 (1)–(2) | 未核 | 先排除和 $st$ 不互素的分母，再还原到同一平方。正性要求在既约分母列，反演后的除数权允许为负。 |
| [557](557-a-second-moment-on-products-of-frequencies.md) 式 (1)–(4) | 未核 | 用 522 的第四矩和大筛一起处理分母。公因子部分先固定除数再约分。中心乘积频率下端为 $.8185$。 |
| [558](558-two-local-fourier-variables-at-the-sample.md) 式 (1)–(4) | 未核 | 保留 $g\mid u-d$。在两个整数坐标上取 Fourier 投影，由单射、522 和分母间距删去小分母及第二变量的例外集。 |
| [554](554-completing-every-solution-of-the-congruence.md)–[558](558-two-local-fourier-variables-at-the-sample.md) 局部检查 | 已核，局部代数和复算 | 41 条 Lean 定理、五份复算，含 269,996 个同余解、1,608 个非零约分项、756 个邻近分数对和 4,674 对 Fourier 变量。 |
| [558](558-two-local-fourier-variables-at-the-sample.md) 以后 | **待证** | 第一盒可用 558 式 (5) 的平方积分上界或 557 式 (4) 的单侧估计。两种删频使用不同的权。完整余式未证。 |
| [559](559-removing-the-partial-zero-classes.md) 式 (1)–(2) | 未核 | 补入只在一枚素数上为零的类。降到另一枚素数后按特征展开，两个长度各用一次大筛，整零类单独扣除。 |
| [560](560-short-translations-of-the-centered-square.md) 式 (1)–(3) | 未核 | 先扩大倒数坐标上的区间并，取非负平移平均，再减均值。只须估不同平移的单侧相关。 |
| [561](561-deleting-additive-classes-at-both-primes.md) 式 (1)–(3) | 未核 | 两处各可去掉 $A^{.108}$ 个指定加性频率类。单侧投影使用原平方的非负性。补点在轴上按投影收缩另计。 |
| [562](562-tensor-blocks-of-the-translation-average.md) 式 (1)–(5) | 未核 | 压缩平移到两个素模矩阵。在一侧先用正交和 Weil 界，再控制另一侧整个矩阵块。 |
| [563](563-sparse-deletions-after-one-local-transform.md) 式 (1)–(3) | 未核 | 每列可自选 $A^{.2567}$ 个坐标删除，采用有权二范数处理交叉项。零频及常数列在选坐标前处理。 |
| [559](559-removing-the-partial-zero-classes.md)–[563](563-sparse-deletions-after-one-local-transform.md) 局部检查 | 已核，局部代数和复算 | 41 条 Lean 定理及五份复算，含 410 个特征、68,376 个单位平移、8,909 个局部和和 612 个谱位置。 |
| [563](563-sparse-deletions-after-one-local-transform.md) 以后 | **待证** | 563 式 (3) 的短窗仍须在中心节省超过 $.005$ 的指数。局部删项未给出整体相关上界。总余式未证。 |
| [564](564-weighted-rows-on-primitive-directions.md) 第 1–3 节 | 未核 | 在本原方向上逐个系数估单项与双项，并用有限加性频率的间距控制长周期。 |
| [565](565-a-repeated-prime-at-the-triple-scale.md) 式 (1) | 未核 | 共有素数上的绝对平方先减去有限斜率均值，再将三个不同素数的乘积换到短长，整数斜率单列。 |
| [566](566-a-projective-sieve-for-prime-pairs.md) 式 (1) | 未核 | 任意复矩阵系数按素数对乘积切块。反号换长后的相对变动用保范数的两种扭转吸收。 |
| [567](567-primitive-directions-at-prime-level.md) 式 (1)–(5) | 未核 | 行列式间距，计入无穷远，对任意面积不变形变给出素数水平大筛和互素部分的充分条件。 |
| [568](568-a-projective-sieve-on-product-spaces.md) 式 (1)–(4) | 未核 | 任意逐坐标零均值联合函数，固定共用素数上的直线后换到指数为该素数的子格。对偶为减去行列均值的投影。 |
| [564](564-weighted-rows-on-primitive-directions.md)–[568](568-a-projective-sieve-on-product-spaces.md) 局部检查 | 已核，局部代数和复算 | 41 条 Lean 定理及五份复算，含 18 次三因子换长、152,456 个四因子方向、5,405 个模直线类与 90 个直线置换。 |
| [568](568-a-projective-sieve-on-product-spaces.md) 以后 | **待证** | 568 式 (4) 放宽了系数和区域，但还须对 534 的实际特殊样本取得额外节省。总余式未证。 |
| [569](569-conditioning-on-common-projective-lines.md) 式 (2)–(3) | 未核 | 固定整个共有因子的射影直线，以子格上的本原方向放大。按实际删去的不同素数个数合计能量。 |
| [570](570-a-squarefree-projective-large-sieve.md) 式 (1)–(5) | 未核 | 两边指定除数后先排除交叉整除。原侧与对偶侧同时吸收未知量，平方自由表的常数为 $C_0 k!(C_1\Lambda)^k$。 |
| [571](571-primitive-components-at-prime-powers.md) 式 (1)–(2) | 未核 | 素数幂上在每个末级纤维减均值，换长用全模数，射线容斥用根基。随机指定各个素数的正指数。 |
| [572](572-projective-moments-from-local-projections.md) 式 (1)–(3) | 未核 | 正交投影乘积，按每枚素数的最高出现次数控制局部二范数。最小公倍数的调和和抵消阶乘。 |
| [573](573-even-moments-for-integer-denominators.md) 式 (1)–(2) | 未核 | 任意整数分母和联合有界频率系数的混合偶次矩，给出第一盒取任意固定矩阶时的两项费用。 |
| [569](569-conditioning-on-common-projective-lines.md)–[573](573-even-moments-for-integer-denominators.md) 局部检查 | 已核，局部代数和复算 | 43 条 Lean 定理及五份复算，含 1,550 个容斥等式、5,209 个素数幂频率、46,185 个投影配对和 79,776 个互反相位。 |
| [573](573-even-moments-for-integer-denominators.md) 以后 | **待证** | 长差商段仅按实际位置数做 Hölder，中心在四次方仍差 $.005$，六次方第二项为 $.33$。须另用同余或系数结构。总余式未证。 |
| [574](574-removing-repeated-sample-columns.md) 式 (1)–(3) 与第 3 节 | 未核 | 扩大到两坐标确定的全部样本。按整除见证删重复列，剩余矩阵的算子范数允许删低秩部分。 |
| [575](575-additive-energy-of-the-reciprocal-sample.md) 的样本四次矩 | 未核 | 两个有理等式各自按整数恒等或非零整数的素因子分开计数。 |
| [576](576-mixed-coordinates-on-the-sample.md) 式 (1) | 未核 | 加法、乘法及第二坐标取逆后的六种组合，乘法能量由分母的最小公倍数控制。 |
| [577](577-joint-frequency-masks-on-the-sample.md) 式 (2)–(3) | 未核 | 允许频率集合依赖两张表，联合删去大值、小值和稀疏频率。 |
| [578](578-rational-differences-in-primitive-characters.md) 式 (1)–(2) 与第 3 节变换 | 未核 | 本原乘法特征上的有理数大筛。两素数差允许任意联合系数，样本变换保留两侧相位。 |
| [574](574-removing-repeated-sample-columns.md)–[578](578-rational-differences-in-primitive-characters.md) 局部检查 | 已核，局部代数和复算 | 41 条 Lean 定理及五份复算，含 3,780 个样本位置、六种坐标、52,432 个联合频率和 261 个本原特征。 |
| [578](578-rational-differences-in-primitive-characters.md) 式 (3) | **待证** | 中间尺度的有符号配对只需单侧上界，绝对值 Cauchy 在中心尚差 $.0025$。总余式未证。 |
| [579](579-two-coordinate-rational-dilations.md) 式 (1)–(3) | 未核 | 两坐标上分别作有理数伸缩。第二个有理等式成立时，再在模第一枚素数下读出两个伸缩参数的比值。 |
| [580](580-large-values-on-dilated-samples.md) 式 (1)–(3) | 未核 | 固定共同表，先逐点选两指标矩形，再与伸缩样本对偶。允许任意多有界高度的候选。 |
| [581](581-first-box-with-exceptional-targets.md) 式 (1)–(2) | 未核 | 第一盒所有整格共用至多 $B^{.005285+\epsilon}$ 个例外整数。乘积窗在第一次平方前拆节点，混合项补全后再按素数对合计。 |
| [582](582-short-ratios-on-prime-differences.md) 式 (1)–(3) | 未核 | 短分子分母的长度乘积至多 $A^{.127}$ 时，两素数差的联合大筛，重数按两个频率和短分母的最大公因子支付。 |
| [583](583-variable-weights-on-short-dilations.md) 式 (1) | 未核 | 短伸缩之间独立选择素数表，对不同素数直接用加性平方和，同一素数另计零差和非零差。 |
| [579](579-two-coordinate-rational-dilations.md)–[583](583-variable-weights-on-short-dilations.md) 局部检查 | 已核，局部代数和复算 | 46 条 Lean 定理及五份复算，含 65,046 个碰撞、3,186 个最大值位置、3,696 组同余、54,720 个伸缩标签和 3,024 项配对。 |
| [583](583-variable-weights-on-short-dilations.md) 以后 | **待证** | 尚不能排除指定 $A$ 或乘数 $1$ 为例外。直接复制两个频率时，相位相同的重数消去潜在增益。第一盒的逐点条件和总余式仍待证。 |
| [584](584-fourth-moment-on-inverse-rows.md) 式 (1)–(3) | 未核 | 放宽第二坐标，第一坐标只限倒数。重复分母由逐行正交和非零整数的除数计数支付。 |
| [585](585-mixed-moments-off-the-zero-class.md) 式 (1)–(4) | 未核 | 不同表的非零类混合偶次矩，按约分长度改变大筛所用表数。相同两张表的第四矩费用为 $(C^2+C S^2)(S H)^2$。 |
| [586](586-fejer-rows-with-composite-moduli.md) 式 (1)–(3) | 未核 | 用三角权放宽两列为整数。对第二列因子正交后只含一个 Kloosterman 和，允许两列模数有公因子。 |
| [587](587-divisor-averages-in-inverse-rows.md) 式 (1)–(2) | 未核 | 在固定既约点上，按被约去的公因子和短区间代表的乘积计数。大公因子贡献可删。 |
| [588](588-arithmetic-progressions-in-the-row-transform.md) 式 (1)–(2) | 未核 | 公差并入移位，倒数窗口控制等差数列。可删总长至多 $A^{.0219}$、段数至多 $A^{.0119}$ 的不交数列。 |
| [584](584-fourth-moment-on-inverse-rows.md)–[588](588-arithmetic-progressions-in-the-row-transform.md) 局部检查 | 已核，局部代数和复算 | 45 条 Lean 定理及五份复算，含 27,488 个频率命中、75,357 个约分相位、11,286 个三角权位置、16,920 个乘积窗口及 94,080 个等差和。 |
| [586](586-fejer-rows-with-composite-moduli.md) 式 (4) 及 [588](588-arithmetic-progressions-in-the-row-transform.md) 第 3 节 | **待证** | 只留较长频率时仍需四枚不同素数的有符号单侧估计。指定 $A$ 的第一盒及总余式未证。 |
