# 12 月 18 日下午：当前三个余项

## 重要勘误（12 月 18 日 20:45 CST）

**撤回全纯与 Maaß 的双 Voronoi 回代估计，以及依赖它们的 #531 T56° 原格合并。** [完整归一勘误](first-box-478-double-voronoi-normalization-correction.md)（`631a3e4f`）含原式、正确因子和 #478 的相同障碍。三个历史札记也已分别置顶撤回（`6a8f9970`、`20bab18e`、`9aa8670e`）。 回代后对模 ℒ 的完整剩余类求和产生 ℒ·1_{同余}，与 Poisson 的 T/ℒ 相乘后是 T，不是 T/ℒ。读出每个频率的根数并不能省掉这个因子。此前所报全纯与 Maaß 的主项、floor 及闭合预算不能用；这个错误也不因区分零频而消失。

整几何小 d 截断、原连续谱、proper-right-old、先前直接证明的低乘积与近素积全纯、窄近素积 Maaß 及 odd 小 n 等结果仍是各自范围内的结论。一般全右谱和 #531 真 T56° 仍未解决；冻结命题仍未证。

冻结命题仍未证明。本文只汇总本分支的范围和断点；[此前完整交接](2026-12-17-evening-proof-handoff.md) 保留逐项引用与已检验的修正。以下按原始正母及实际有号测度分别记录，不把一条比较的结论转移到另一条。

## 12 月 19 日 21:00：更宽的完整正平方窗口与固定目标频率

- **物理正平方。** [全部字面输出项的更宽窗口](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanWiderFullOutputCover.md)把同一个真实新正平方的完整范围推进到零重合 C≤A^.6945、单重合异角 C≤A^.9945，含其真实不安全例外。不改冻结命题，窗口外仍开。[适中径向与真短左模](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanModestRadialLeftProgression.md)只在安全本源、实际最小公倍数和指定成对完整输出项上先完成有号 ν，再回读 d。以上限 C=.697/.997 付这一子族，不能扩大整个原比较的已付窗口；[全秩的实际泊松格](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanLargeLeftModulusFullRank.md)另付任意左模下指定全秩分量，含至少一侧有两枚真输出素的整项。[双单素的同亏秩](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanTwoDeficientSingletons.md)则用真对偶见证逐角回读，和全秩计数合起来付安全窗口内的整对单素项。[固定任一亏秩单素再数真实 b](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanOneDeficientSingletonFixedSide.md)也付该侧配任意另一项的亏秩分支，窗口扩至 C=.790/1.090，不能同时扩大原全秩结果。[双径向的共同左格及零见证](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanJointRadialRank.md)给出不同已付子类；[两侧真实非空径向窗](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanWholeModestRadialApertures.md)进一步在 C=.706/1.006 付整对适中径向，包含两非零波的情形。[非对称径向窗](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanAsymmetricRadialApertures.md)另付同一 C 达到明确比例的整项；[并非双径向的原输出对](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanNonDoubleRadialOutputs.md)按一侧真实非空窗或全秩左格分别付整项，含这些输出对的真实不安全例外。[沿真径向整数做泊松](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanRadialDigitPoisson.md)同样付较大径向下所列真满秩或定量射线分支，[先从原短射线回读 d](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanRadialDigitRayRecovery.md)消除该容量限制，付 U≥A^.013 的整个真双径向子族；[较小 U 的亏秩见证](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanSmallRadialDualWitness.md)亦有明确界。另有 [保留真实方向菜单的联合左谱](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanJointRadialRankFixedSide.md)覆盖短左模或联合满秩的各径向大小；不同分解的剩余遮罩不能拼作整项结论。[大径向的实际加权窗口](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanElasticHighRadialDigit.md)另付满足真乘积条件的更大 C，未扩到邻近形状。[单重合异角的真大左模](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanUnequalLargeLeftFullCaps.md)则在字面双径向项利用原行列式取消 C 上限，只限所列 M 条件；[真实 G 达到门槛的补区](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanUnequalModerateGFullCaps.md)连同该大模支，亦付不截 C 的整对双径向项；[达到真实 G 门槛的全部原输出形状](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanUnequalAllOutputsModerateG.md)另把这一单重合结论推广到所有字面输出对。[非双径向输出的总窗口](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanGlobalUnequalNonRadialOutputs.md)进一步借原分布的环支撑与真短格线，付单重合异角中所有非双径向输出，不加 C、G 条件。[真行列式与径向宽度](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanGlobalRadialDigitDeterminant.md)再给出两类依赖实际 G、宽度和权的全 C 子窗。
- **#478 的实际固定 A。** [短联合原生频率](478-native-n-fixed-recip-k-top-short-joint-fourier.md)在真实原始单位图重新展开，原 λ 始终在真正紧实 v* 高档；[保留真实 h 的平移格](478-native-n-fixed-recip-k-top-fourier-lattice.md)计真薄矩形、秩一端点及不同模标签的重复，在保留同一真实尺度关联时把联合乘积上限扩大至 A^.270。不替换先前投影中心的非单位行，也不估计全部密频率。[真 h 的三个非全活支](478-native-n-fixed-recip-k-top-wide-proper-h-arms.md)则不截短任何联合频率，在规定 H 区间付真 d=1,r,p。[主 h 支回到原行后的单位孔](478-native-n-fixed-recip-k-top-returned-leading-holes.md)识别真实回返式，另付其自身的零与非单位 u，并 [付真整数 p 频率轴](478-native-n-fixed-recip-k-top-leading-p-axis.md)；[两个实际右素频率轴](478-native-n-fixed-recip-k-top-leading-Pprime-axes.md)扩大到全部这两枚素的非单位频率（包括分数别名），[分数别名的逐臂减法](478-native-n-fixed-recip-k-top-leading-fractional-axes.md)也付；剩真正整数频率的 P′ 单位密集有号项；[原根的一点摘除](478-native-n-fixed-recip-k-top-leading-Pprime-point-release.md)可单独付；[按真重幂加入的 j 进程](478-native-n-fixed-recip-k-top-leading-repeated-j-release.md)另付这一根已还原比较中的确切增补行；[完整几何下的旧谱、真左非单位及连续谱](478-native-n-fixed-recip-k-top-leading-full-level-proper-spectrum.md)可各自控制，仍留双单位的四素全新尖谱。

- **原第一盒的全单位高频。** [真实 n 正范数](first-box-original-native-smooth-high-positive-n-projection.md)在原双 Kloosterman 纯积上给出一个充分比较；零移位与非单位移位在其中有严格界（沿用所列本原二次矩），余全单位短移位的有号协方差。这个正范数处理不删原有号项。[完整射影对偶的互补除数与本原导子](first-box-original-projective-dual-antisymmetric-conductors.md)另给出确切同导子实主项消去；[其中真正短的加性导子](first-box-original-projective-dual-low-additive-conductor.md)在所列非小行列式上有严格界，只用于该完整对偶。[真高斯尺度的自适应导子](first-box-original-projective-dual-adaptive-gaussian-conductors.md)另扩大按实际尺度可付的范围；[原生小行列式](first-box-original-projective-dual-small-actual-determinant.md)独立付真实非零 |Δ|≤A^.785 的整个对偶项。[原对偶的有号 Fourier 主弧](first-box-original-projective-dual-signed-Fourier-major-arcs.md)在自己的分解中另有严格估计，[四槽真实同余](first-box-original-projective-dual-wide-Fourier-major-arcs.md)在它自己的展开中把分母窗推至 A^.335；不能与前面选择器任意相交。[保留整圆常轴的模变换](first-box-original-projective-dual-axis-free-modular-return.md)另给真正可忽略的有理弧和紧高度 Kloosterman 还原，尚无其余有号估计。这些都不是原高频的严格界。

- **原线性展开。** [全原 r 线上的非活项](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQNativeHarmonicWholeR.md)无条件付所有含非活槽的项，但只允许在 r、ξ 采样前固定的选择。
- **条件性结果（不计入无条件覆盖）。** [Dirichlet GRH 下的原线性四真命中](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneNativeLargeRadialCharacters.md)只付所列大径向的字面四尖峰项，不从中推移其他项。

- **协作分支。** [另一个 Dot 的原短边与整钟](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f44dff82f67fcba406fd8ec0633fe16e4432d88d/collab/dot/2026-12-19-native-short-edges.md)（f44dff82）：二素原五左修正支付所列错配混向；真两端素步可给长锚单值边，两份首量净差和四粗主差仍开。#31.16 可到原物理块扣除一个角分量，并付短边重复纤维、近比目录和指定左标记行范，未估计真实短边、三点有号净相关。原第一盒保同一候选的两端短边和真实对端符号；独立原整钟用全反演付其 proper 分母，最高原素波未估。范围不同，不把这些结论搬到本方 H 回返、正平方或全单位高频。 [Codex 分支最新提交](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5cde371d12f8a39f4681a1241292b40035bdb077)无新增。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 20:00：物理秩一、回返谱与原生高频的进一步归约

- **原秩一与物理正平方。** [静止内容标签](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanShallowContentTag.md)和[固定侧计数](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanFixedSideCount.md)保留实际中心与对侧真实权；[全秩加权横排](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanAllRank.md)、[有限标签合并](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanFiniteCover.md)及[原位重合项](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanOverlap.md)只覆盖各自的正平方范围。[两移动周期的后裔格](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanBothMovingDescendant.md)和[一个常期、一个移动期](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanMixedClock.md)分别扩大两种周期间的范围；[混合周期的较宽上限](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanMixedWider.md)保留同一有号完备化，只重算真实几何端点；[两移动期的混合变换](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanBothMovingHybrid.md)与[按较大径向选边的改进](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanBothMovingHybridMax.md)进一步付两侧移动的明确较宽形状。[双向回到原径向](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanRecompletion.md)在较大 C 覆盖两个真实原方向均非 f 单位的部分；[整 ν 径向窄带](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanRadialNu.md)不加 C/G 选择，只付所列高径向及角宽；[双钟至少二秩](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanDoubleClockRanks.md)处理所列两个固定周期的无标签形状，[三素数锁定方向](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanRankOneThreePrimes.md)另付高 f、较大有效孔径的真一秩窄带；[末素结式及平行例外](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanRankOneResultant.md)另付指定纯双无标签的一秩常期，未扩大到其他标签分支。[较宽常期的有限标签](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanWiderConstantTags.md)在同一较宽 C 另付双常期的真实移动标签和静止投影：高孔径的 q 零端点为空，纯双无标签仍单用上述时钟证明。[较宽范围的完整分型](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanWideCover.md)在同一新正平方中合并两移动、混合和双常期（含真钟的全部秩）。零重合 C≤A^.670、单重合异角 C≤A^.970 纳入；更大 C 仍开。所有界只在对应父和，不从原线性和任意删有号项。
- **#478。** 同一原始 C、n 窗口的[由 k 互反的全纯回返](478-native-n-fixed-recip-k-holo.md)保留完整原基；[所有真实好连接](478-native-n-fixed-recip-k-holo-aux.md)、[完整公因子周期](478-native-n-fixed-recip-k-holo-allgcd.md)及[非自然双对偶档](478-native-n-fixed-recip-k-holo-offnatural.md)分别核算实际位置、角 Bessel 与两个整数端点，合回仅得对应同号 H 窄带。真正顶部的[紧实归约](478-native-n-fixed-recip-k-holo-top.md)分离真实外围与权二线性尾；[尾部的新混合谱](478-native-n-fixed-recip-k-holo-linear.md)另付其明确谱别和长尾或非单位轴，不能搬回初始谱选区。[过渡区的投影真低次项](478-native-n-fixed-recip-k-top-projective.md)只付 0 至 3 次。[原四旗图的真实单位清理](478-native-n-fixed-recip-k-top-raw-units.md)只处理其本身的非单位行；四次中心、一般顶部单位项及权二中等线性尾的其余谱仍开。
- **原第一盒。** [受限右角色集](first-box-original-native-smooth-l-many-v-characters.md)与[预先指定的角色配对](first-box-original-native-smooth-l-joint-character-pairs.md)各保留原本原内层和真实外门，有限角色集不能代替全部角色。[平滑高频的原始移位式](first-box-original-native-smooth-high-raw-shifted-target.md)精确去所列局部投影而不估计剩余高频；补[真实移位单位门](first-box-original-native-smooth-high-ell-unit.md)后，[g 的非单位轴](first-box-original-native-smooth-high-unit-ell-g-poisson-axes.md)、[两右零频](first-box-original-native-smooth-high-g-poisson-r-double-zero.md)及[任一右零频](first-box-original-native-smooth-high-g-poisson-one-right-zero.md)各在真周期上有严格误差，包括各自相交。[双单位局部碰撞修正](first-box-original-native-smooth-high-g-poisson-double-unit-corrections.md)也在自己的恢复行上有严格界；[纯积的真实 u 零轴](first-box-original-native-smooth-high-pure-product-u-axis.md)另已付，仍不估计全单位双 Kloosterman 纯积有号项，不搬到原素 d 和；真 #531 T56° 仍未解决。

- **协作分支。** [另一个 Dot 的实际四钟与局部中心](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/cf4aea0d7203ff5ca66ee19daa4ed67d84e71875/collab/dot/2026-12-19-native-four-clock-and-local-centers.md)：双右素把原普通差还原为四整数比较及三项真五素修正；仅前者低导子已付，后三项各自消去中间素，单大素或真配对素仍开。#31.16 的两个真子群中心、指定真分母带与完整 Euler 参照有界，保留真实命中处的有号相关。原第一盒新增逐 P 的非零行菜单、整个非零圈的联合方差与固定真补模的一至三素本原加性框，均不估计完整相位相干，也不搬到本方正平方或平滑高频。 [Codex 分支最新实提交](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5cde371d12f8a39f4681a1241292b40035bdb077)无新增。

冻结命题仍未证明，无新 Lean 闭合。


## 12 月 19 日 19:00：四角斜格、原位短频谱和本原终端子项

- **四角与秩一。** [自适应方形](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftAdaptiveShapes.md)及[立方差格](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftCubicShapes.md)在原真实 ν 单位的两次平移比较中付出其明确的任意相位形状（立方条件 (D³≤d²(X_b,d)A^{.073})），先从原线性项分开短方向。[双基向量](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftTwoBasis.md)和[完整 Fourier 标签](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftTwoBasisUnitTags.md)用真实的两个仿射盒，只在限定秩与普查范围给严格界。[字面 e=1 的短线](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftContentLine.md)与[完整输出单位的右内容线](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftContentUnits.md)是不同范围：前者精确消去整线积分，后者保留 p 零线，通过真实左钟计数；[双钟](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftTwoClockDiagnostic.md)是必要条件，不是独立密度。
- **双偏斜与一共素异角。** [原始双偏斜标签](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftPrimitiveSkewTags.md)另付所列真标签；[零共享 host 线](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftPrimitiveSkewHost.md)及[小共同内容](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftPrimitiveSkewCommonContent.md)仅付高孔径无标签所列情形。[一共素异角的各秩](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftUnequalAllRanks.md)在原六斜率比较付 (C≤A^{.720})，保留实际 Fourier 和输出单位；[更宽的限定 host 区间](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftUnequalHost.md)与[该区间的标签](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftUnequalHostTags.md)只覆盖真实高孔径、小共同内容等条件内的原始线，非整个 (C>A^{.720})。[物理 u 重组](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujan.md)先整合原 (a_r) 单位容斥、再开新的正平方；付零共享双移动周期，[一个常周期](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanOneConstant.md)还须实际 ((f,G)≤A^{.0075})。[同一物理式的一共素比较](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanUnequal.md)另付其新六斜率范围内双移动与有限制的一常期；[深偏斜常周期](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanDeepConstantLinear.md)则另从原线性式付出。[浅偏斜双常期的定向无标签项](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanShallowNoTag.md)保留另一因子的标签；[真实移动标签](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOnePhysicalRamanujanShallowMovingTag.md)另付其所列分支。不转移旧比较。一般原高秩一有号项仍开。
- **#478。** [乘积 Ramanujan 回返](478-native-joined-ramanujan-inverse-selberg.md)的逆 Selberg (m=1) 正好回到原双线性式，未产生节省。[原位短 β](478-native-n-fixed-short-beta.md)在真实入射 (C,n) 紧框的非零单位 β 给出分谱严格范围，[实模式核算](478-native-n-fixed-short-beta-modes.md)另缩小对应开销；[原位非单位 β](478-native-n-fixed-nonunit-beta.md)在同一新混合谱、真实自然帽内付所有非零非单位 β，分别保留正负号、真旧谱 Haar 与实测度。顶部单位 β 和普通一般有号项仍开；不搬用较早的谱投影。 
- **原第一盒。** [三个局部主项](first-box-original-far-primitive-local-principals.md)限于原本原 (h) 终端的三处逆相位主部分；[第二次 Gram](first-box-original-native-primitive-second-gram.md)另付原内层重合、小非零 (kappa) 与真局部零区。新的[平滑 ℓ 正比较](first-box-original-native-smooth-l-poisson-a-axes.md)先扩整个正平方再开，不从原有号 Gram 删除；仅所列本原部分的非单位 (a)、[局部 Mellin 主项](first-box-original-native-smooth-l-local-mellin-principal.md)、[小非零单位 (a)](first-box-original-native-smooth-l-small-a.md)、[两处固定非主角色](first-box-original-native-smooth-l-fixed-two-characters.md)及[一个固定左角色](first-box-original-native-smooth-l-fixed-u-character.md)或[一个固定右角色](first-box-original-native-smooth-l-fixed-v-character.md)的密集频带严格有界；[完整 a 和的定名角色集合](first-box-original-native-smooth-l-many-left-characters.md)另付所列数量内的集合；[指定平滑高 a 档](first-box-original-native-smooth-l-many-left-smooth-high.md)另有同类条件界，不作硬截断外推。许多角色共同变化的长单位频段、原远区全有号项与真 #531 T56° 都未闭合。 

- **并行交接。** 已读[对方原普通差及反射 proper 页](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/218f354575b05f5d60638dcd493bbfc39dc8146b/collab/dot/2026-12-19-ordinary-differences-and-reflected-proper-pages.md)：双右素的真长槽回到物理命中减 (1/P)，高 (i) 才与原全单位比较相同；反射付三张 proper 页，另一个完整双波比较只付所列两轴与乘积区间。三右素的真左素反射 proper 页及真别名侧的所列零类、小斜率分别处理，两素左侧只付指定页。第一盒普通差用同一个自由右整数和本身的中心，在实际 Möbius 权下去两张 proper 页，保留高波的精确局地核。均不估计剩余原普通高有号项，也不与本方谱或新正平方擅取交集。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 18:00：原生协方差、带限制的混合谱与原第一盒

- **四角。** [零共享短基](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneZeroShareShortBasis.md)只在所述真实单位容斥分量中给出短基消去与极偏斜排除；[临界尺度的两次单位恢复](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneBorderlineUnitRestoration.md)及[非平凡最短相位的偏斜带](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneNontrivialPhaseSkew.md)分别界定其实际同正平方中的严格子项。[一共素且角不等的常数项](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneOneShareConstant.md)只用全类负平方支付一侧上界，不作原线性删除。[实际缩短的 ν 导子](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneShortConductorRestoration.md)另付其明示的双单位恢复范围。[原 h 长平移的另一个比较](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneLongHTranslation.md)独立另付真同向、至少两共素和所列零共素临界层的多素单位容斥项，不移用旧一共素界。[两次平移](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftHighDirection.md)在新的同一正平方付零共素本原临界中至少一个真实方向较长的子项，保留两套单位容斥。[两类短方向](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneShortDirectionsLinear.md)先从原线性式独立支付，再与这一个新平方合用，补上所列配备条件下的零共素本原临界。[一共素角不等的六斜率比较](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftUnequalShare.md)也仅付其真实相位平凡的临界层；其他相位、格子形状和原一般有号项仍开，不转移旧比较。
- **#478。** [原 C 的有号线性回代](478-original-b1-linear-reverse-D.md)保留中性两门、原 h 权和真实联合频率。[补齐有孔模数后的混合谱轴](478-original-b1-linear-reverse-D-axes.md)仅在原普通 b=1、实际 g=f=1 的固定 D、ξ 档，按四个真实谱级分别支付原生轴、相应旧谱与连续谱；不是把未补孔的 N 级谱搬过去。[原有限 C 的四中心展开](478-native-precompact-four-centers.md)独立支付匹配中窗内 b>1 以及 b=1 的 0 到 3 次项，不靠完整 C 和的结论跨筛；真实四次中心、四级各自双单位全新部分及原一般有号项仍开。
- **原第一盒。** [近均衡合数 T 的较大素因子配对](first-box-original-composite-t-larger-short-pair.md)仅付所述固定正余量整格，使用原完整单位中心与书面 #528(1)。[原真 P₀ 合并的固定盒对数比较](first-box-original-zt-xy-pooled-p0-fixed-box-log.md)与[单独活跃阵列的共振和同素平方](first-box-original-zt-xy-pooled-p0-active-spectrum.md)分别保留原 Möbius 权；后者未付相伴调和项。[不截频的完整中心固定盒](first-box-original-zt-xy-uncut-centered-fixed-box.md)另用两个实体仿射式，在一个原共用紧盒给出对数节省；[幂长 j 的中心项](first-box-original-zt-xy-power-j-center-annex.md)可另付所述带固定对数开销的中心合并，未合命中壳层。[原 Y 条件方差](first-box-original-conditioned-same-y-distinct-v.md)中，不同 V 的非零频率用真实逆元列矩阵得到幂节省；保留相同 V 主项和另一条低模线性支路。[双活跃 D、P₀ 的三个调和邻项](first-box-original-double-active-d-p0-harmonic-arms.md)另在原完整单位中心上支付；较低模数一支独立重做方差，不外推 #528 的范围。[原 V 主项](first-box-original-three-active-v-principal-annex.md)也在原完整单位门下支付，留下真实三活跃的有号项。[同一原方差的重合与较低命中](first-box-original-three-active-p-v-variance-overlap.md)另付所列同标签、零频和较低命中；[四真命中的相近右乘积](first-box-original-all-four-hit-near-right-products.md)借书面 #571 与真实短包能量另付；[原终端的本原 h 恒等式](first-box-original-native-all-four-primitive-h.md)仅在整组归中后精确去四素数轴，不强加 ℓ 单位。三标签均不同、右乘积相离的非零频仍开。[少量真局部角色](first-box-original-three-active-sparse-local-characters.md)在单格明示数量下另付；并非三个完整角色族。[真幂长 j 的小本原导子](first-box-original-three-active-low-j-mellin.md)另按完整原角色组支付，不估计小 j 或大导子。其余真素数 T、整体壳层和通常高有号项仍开。

- **并行交接。** 核对[对方原右素回代与普通左列结构](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/2fb244050a2fc651612e23032ad57ee506f79497/collab/dot/2026-12-19-original-right-prime-bridge-and-left-structure.md)。双右素在自己的原物理母和中回代时保留真实三素修正；三右素继续处理实际中间模与左双素范围；第一盒在原开放小右素母和中给出左右端的左列结构，并另付三时钟母和的所列命中。普通带权差及共同两素修正的总有号大小仍开；这些结论不与本方正平方或来射 C 比较擅取交。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 17:00：原角宽、互易成对能量和来射 C 两端

- **四角。** 在原短中档，[真实角宽的成对比较](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQPairActualWidths.md)保留各角宽的乘积和三个真 p-p 接合；所列总余因子子情形无条件到 .2480，另在实际 ν 单位条件与 Dirichlet GRH 下到 .2755。[同一比较的互易 r 平方](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQAmbientFreePair.md)在平衡角宽下不要求 (r,ξ)=1，分别给出 .1920 与 Dirichlet GRH 的 .2190，保留真实外 f 单位门。[原 ξ 公因子坐标](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQLargeXiGcd.md)及[平衡角下的互易 fu 整除](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQReciprocalXiGcd.md)支付各自所列大 a 与 a/u² 子情形；后者同样不要求 (r,ξ)=1，而 `a=1` 的一般大导子四角项仍开。[秩一同方向](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSameDirection.md)只控制真实正协方差的同向对角，保留 ξ 单位给出的局部中心和实际非零 t 条件；对不同方向，仅[三个以上共素角色或两个共素且角不等](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSharedRoles.md)的同一协方差子项可绝对控制；一般不同方向和原秩一有号和未得界。
- **#478。** [在紧筛选之前重新取原来射 V_D](478-precompact-small-VD-direct-restart.md)可控制真实小 V_D，不能当作紧框内的子集。[实际原小 X₁ 的两块](478-precompact-tight-small-X1-direct.md)另付，保留原 H 下界。[紧框小来射 C 的两变量驻相](478-precompact-rotated-small-C-saddle.md)控制 C≤C_* A^−.001300；[原大来射 C 的同号混合尖点重展开](478-precompact-rotated-deep-large-C.md)控制 C≥C_* A^.123000，保留四个真 b、全谱及真正的 k 范数。这两个都是原来射 C，而非先前的第二谱出射 C₁。[完整 C 和的 b>1 支路](478-precompact-uncut-b-neutral-arms.md)另在原 Petersson 之前支付；仅整和可留下 b=1 的两个真中性素数整除旗，不可在有限普通 C 窗逐项删去 b>1。[实际普通 b=1 窗的小仿射坐标](478-precompact-ordinary-b1-small-affine-D.md)可分别支付两个真实 Dᵢ 至 (A/C_*)A^−.001500，保持原帽、原四素标号与原 u。普通来射 C、普通离散谱和四中心有号和仍未估计。
- **原第一盒。** [原实体整数地址的张量平滑卷积](first-box-original-physical-convolution-near-pair.md)用一次 k Poisson 代替驻相展开，保留两条实际实体帽。对所列 XY 左形与原紧致且对数平方可控右列，完整同行、两轴、大位移公因子、真零载体及 `|det Δ|≤A^.320000` 均严格；一般混合非零高差行列式的有号项仍开。另在原完整右模与真 YT/XZ 左形，[双高频线性归约](first-box-original-YT-XZ-two-high-comparison.md)在所引书面 #573(1) 下支付两平滑列和低频至 .485000/.381000，两种 T 均适用；这不估计剩余双高，也不把右列的低频结论移到人造左高投影后。[对数幂分母的成组有理弧](first-box-original-polylog-rational-left-projections.md)可在原半径分别移除整组约化分子，保留真正单位中心；常数可无效，不声称逐弧各自支付，或控制高分母余项。另在[原 ZT/XY 真乘积右列固定盒](first-box-original-zt-xy-fixed-box-double-sieve-log.md)的一对指定窄频带，两个实体筛给原命中和一个对数节省；保留短 j 的 Möbius 符号，不合整壳层、不移用到已展宽的右系数。另有[真短 j 的 Ramanujan 导子和行共振](first-box-original-zt-xy-q-spectrum-real-resonance.md)：在所列原有幂长 j 档及窄频带，低导子、实际整除共振和 A 公因子尾另付；[m 带宽延伸](first-box-original-zt-xy-q-spectrum-wide-m-annex.md)借真实共振行的 q 单位条件允许固定 m 宽度，仍需小的右角宽。剩下的带权短进程没有按完整余数均值估计。同一真 ZT 列的[共素因子协方差](first-box-original-zt-xy-shared-input-prime-gram.md)在所列正平方中另有幂节省，不用于人造高频列；无共素因子的余项仍开。

- **并行交接。** 核对[对方固定目标的联合新源与物理频率试验](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/6d29affcd99594c8ab249f6292bdf86da3f4a5f1/collab/dot/2026-12-19-joint-new-origins-and-physical-frequency-tests.md)。对方在各自的真实物理母和上支付原 e 对两个实际时钟的大公因子范围、分别建立六素原源的定号比较及第一盒的 Steinberg 归并和若干实体非单位进程；指定的新源结构不等于逐项小量，普通高首矩仍开。其原比较不与本方四角、原来射 C 或原固定盒结果擅取交。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 16:00：非主 q 的导子子情形与第二连续谱

- **四角。** 对[原本原非主 q 的左诱导导子](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQLeftConductor.md)，全原 `r` 档可支付 `m≤A^.1080`；不是右 q 主项。恰好一个 q 角与真 p 角同值的[三个实际子项](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQSyntheticCollisions.md)另作整条本原 r 线回代，不对旧硬窗套用。对单个预先指定真素数角色，[固定偏移名单](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQSyntheticOffsets.md)用两条真实非零载体覆盖大小至 A^.114 的名单，不是对任意偏移或跨角色并集的估计。用[有限阶消失矩的同源截帽](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQMomentCap.md)可让此表示的 q 零频系数精确消失，原 k=0 主项不变，不等于估计其余角。另在实际 `gcd(r,ξ)=gcd(ξ,d)=1` 下，[独立成对范数](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQPrimitivePairEnergy.md)是所述 GRH 的适应性子情形；[不调用 GRH 的低导子坐标](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQPrimitivePairConductor.md)覆盖全部原 ν，按所列角尺度到 .1545/.2065/.2080。[带真正外 f 除数的余因子归并](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQGeneralCofactor.md)允许 m,u 共享素数，在其所述单位门下覆盖 .2080；.2355 明确另用 GRH、ν 与 u 互素及原外尺度条件。[以实际短角的原始整数位平移截帽](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualShortAnchorCap.md)则独立支付全导子的非主 q 顶子情形（所述真实角宽 Lₐ≤A^.1140），不要求 GRH 或额外互素；这是实际尺度的范围陈述，不声称每个允许档都有非零算术项。未给出一般宽角大导子余项的有号界。
- **#478。** 仍从原直接线性二次 Kuznetsov 出发，[实际混合尖点的 Young 固定谱 Gram](478-relative-rotated-compact-H-direct-ordinary-continuous.md)支付全第二连续谱的有界参数档，保留 m′ 的所有非单位；[大参数解析附录](478-relative-rotated-compact-H-direct-all-rho-continuous.md)把同一估计扩至全部实际出射 C 档，且档和可收。它不关闭第二离散谱，也不让普通四新尖点谱成为小量。另有[按原实 c 平滑取极限的纯谱算子引理](478-uncut-pure-kappa2-operator-limit.md)，涵盖 κ=2；这里仅证明解析极限，原算术截断和三角零项仍须依具体应用匹配。
- **原第一盒。** [原真素数输入的三个实体乘积](first-box-original-three-high-free-products.md)可同时归约到 U、m 和自由右乘积 c′ 的高频残差；实际右尺度的新低频界到 .484900，左两轴和交项按其所列书面 #573 输入。换元前后的主项保持共享 j 的逆欧拉权。[左 A 单位恢复](first-box-original-three-high-left-A-units.md)是在这个同一实体表上，乘上物理单位门不意味着保留纯 Fourier 支持；它不能叠到较早保留真右素坐标的单位筛选。三个高余项的有号比较未被估计。

- **并行交接。** 核对[对方原生精确谱级与互易模比较](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/19811b15d4b1a9b48c79e35132dd9acb0019aeac/collab/dot/2026-12-19-native-exact-level-and-reciprocal-modulus-estimates.md)，并保留[原定目标 Fricke 与四波笔记](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/d4979aa720d52f08bdab70b391ca28198cfba658/collab/dot/2026-12-19-fixed-target-fricke-tests-and-native-four-wave-estimates.md)的各自范围。对方新笔记在各自原父和中处理连续谱、若干实际低谱级、旧来源与指定真素数进程；最高级普通有号项仍未估计。不同原生进程比较未取任意交，也不移用到本方全参数连续谱以外的尖点谱或真素数三高频余项。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 15:00：适当中心化七项、原物理方差与保留中性权的平方

- **四角。** 在原独立角、无额外 k 截断的精确双对偶，[真 q 短弧](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualProperShortArc.md)及[短弧内的整条非零 ν 归并](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualProperShortArcNu.md)支付其七个非全三命中项，范围 A^.1340 ≤ f ≤ A^.1700。四条[完整而未筛选的角碰撞修正](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCollisionWide.md)也在同范围另付。全三命中只在自己的整数坐标下，[独立角短 r](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualAllSpikesShortR.md)和[固定真实中等 k 孔径下的全分拆反演](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualAllSpikesShortRAngles.md)支付短 r 及任一整数载体为零的格；这不把短 r 结论转到别的角宽或到原 ξ 筛选。另有[完整 Möbius 和的精确重组](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualAllHitRPrimitive.md)：在未筛选的共同图中，真正分母只剩 f，且 (r,f)=1。这使所有整数零载体在重组后的 f>1 范围内不可能；分支各自的非比例筛选不可直接重组。[整条本原 q-Haar（k=0）支路](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualAllHitQHaarPrimitive.md)另用真实短 u 方差和 q 的 ξ 二范数支付，不限 r；宽 r 的非主 q 支路仍开。
- **#478。** [保留真实中性权的充分正平方](478-relative-rotated-compact-H-neutral-weighted-dmarked.md)支付同素重合，以及未乘权的周期乘积中两个所述局部标记的并集。非光滑中性权在局部投影之外，不能与它交换；这不是对乘权后 d 频率或原线性有号和施加筛选，也未给出共同光滑平方及后续谱结论。实际原 λ 单位条件由四条有号中心保留。余下的是带实际权的四素本原有号部分。另从原外出线性式、未作 d-Poisson，[匹配的第二次 Kuznetsov](478-relative-rotated-compact-H-direct-deep-rho.md)在所列 G 原档控制 ρ≤A^−.124 的完整第二谱；其中全纯与连续项各自可到 ρ≤A^−.006、A^−.012。真正普通的近一参数及其有号余项不在这些界内。
- **原第一盒。** [原 m 的物理方差](first-box-original-m-physical-variance-cleanup.md)可剥离准确零频、混合中心、重复左素和大右公因子；在这个同一比较中的[非零次级 h](first-box-original-m-physical-variance-low-h.md)可控制到 |h| ≤ A^.408300，而不是把差商频率当作原 ξ。另在使用尚待独立复核的书面 #573(1) 矩估计时，[原 U,m 双高频归约](first-box-original-two-high-physical-comparison.md)与[在原线性表移除右素局部标记](first-box-original-two-high-unit-directed-markers.md)留下两轴都高、在 D、V、P₀ 都单位的双 Kloosterman 差。这是相对于所引书面输入的归约，无 RH 假设，不是对余下有号差的界，也不是形式化验证。两种归约不得混用。另在 #532 的原整数替换而非真素数和上，[自由 XYZ 的近 Nyquist 归约](first-box-integer-I4-I5-XYZ-near-nyquist.md)独立支付左侧低带；在所引书面 #573(1) 下，结合[整个自由右乘积的独立归约](first-box-integer-I4-I5-two-high-products.md)只留原符号下两个近 Nyquist 残差。仍没有估计这条整数高高支路。

- **并行交接。** 核对[对方的原生混合尖点与完整大素商比较](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/cf4793b78c670867d98a319415da4adc5f47959d/collab/dot/2026-12-19-native-mixed-cusp-and-upper-quotient-comparisons.md)，并对照前一版[原生因子回代与无锚定伙伴](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/cdc03cce5f3c898a5c50fd302c385e17c26a0a9d/collab/dot/2026-12-19-native-factor-returns-and-unanchored-partners.md)。其双右素同一首量中的整频带、混合尖点连续谱和所列旧来源各在各自原支内，普通大素有号项仍开。I‑56 的两右表保真 e，只在各自父比较支付低导子并比较完整高输出，未界任何一般高输出；不转用到本方 #478 或原 m 高频。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 14:00：秩三两个原坐标子情形和原 m 的低频

- **四角。** 在另行定义的较大原算术计数盒中，[恰有两素对齐的秩三情形](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalRank3TwoCommonSixth.md)与[三素对齐且整数载体为零的情形](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalRank3ThreeZeroCarrier.md)现不依赖高响应筛选；[较小 Farey 分母](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalRank3SmallFareyRange.md)另用有号四次矩，合起来覆盖这两块在全部截断分母内的范围。这不是旧窄计数盒或完全活跃的 ξ 傅里叶投影。原坐标的一般非零载体与密集低响应仍未解决。另在精确双对偶里，[五个角分拆的窄整数载体](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFDualCarrier.md)和[极高 f 下独立角主项的全三命中宽载体](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualAllSpikesWide.md)各自有界；[其余七个双对偶中心化项](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualProperWide.md)也只在同一个极高 f 比较中另付。八项可与原 n 坐标下独立控制的角碰撞修正合用：标准范围 `f ≥ A^.1698` 的本原截断包已控；这不关闭其余 f，更不关闭冻结命题。
- **#478。** 在原普通再生几何，[四个局部中心可放在同一整数波上](478-relative-rotated-compact-H-same-wave-four-centers.md)，并精确回到原 λ 单位条件；这里不主张同一几何下另付 λ 非单位支路。两次剪切和真正共同列的差分只作精确归约，不估一般四中心有号项。另在普通再生、原 λ 单位且 m′/n 单位的范围，[离散非主角色的局部导子归约](478-relative-rotated-compact-H-nonprincipal-complete-local.md)在所述 Dirichlet GRH 连续谱恢复下，留下真正四素新谱包；该包仍未估计，不覆盖其他非单位或实尺度。
- **原第一盒。** [原素数乘积 m 的低频投影](first-box-original-m-low-fourier.md)与较强的[联合实相位二次矩](first-box-original-m-joint-arch.md)保持原 m 系数，不以平滑密度替代。后者在所述真实分离的固定权重盒内，独立把该线性投影支付到 `|ξ| ≤ A^.234000`。[联合零密度的无条件加强](first-box-original-m-unconditional-joint-zero-density.md)在实际分离端点后，控制光滑密度与全居中残差的 `|ξ| ≤ A^.511000`，两种原 T 分支均适用。按同一零和在 RH 下的直接估计，条件截点可到 `.589700`，仍不覆盖原最高频；在明确假设 RH 的[独立延伸](first-box-original-m-joint-arch-rh-selberg.md)中，先减去一项实际素数的光滑密度，再用短区间均方分别支付到 `.271200`，若 T 本身为真素数则到 `.277900`。另对所有原 ξ，[实际约化导子不超过 A^.499500 的子情形](first-box-original-m-reduced-conductor.md)可无条件处理。[实际 P₀ 整除的加法频率](first-box-original-p0-additive-marker.md)也可单独移除。对应的高原频率、较大约化导子且对 D、V、P₀ 都本原的余项仍开。原 #531 的[真实合数 T 端点](first-box-original-composite-t-near-balanced.md)另用两份单位投影与放大，控制最小素因子指数至 `.149700`；近均衡合数 T 与真素数 T 不在该界内。

- **并行交接。** 对照[另一 Dot 的实际硬窗 Gram 和物理胞](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/abe70db17c716b6cc4c31452b84c51d797864bf9/collab/dot/2026-12-19-hard-window-gram-and-physical-cells.md)。其前端硬窗排斥修正和单因子投影只留在各自比较；我方不把硬窗 Gram 或其逆当成对原有号协方差的界。又核对[原商波与双伙伴差分](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/afdb6e6e6cd7a816d88ae4a6656987db6b983056/collab/dot/2026-12-19-original-quotient-waves-and-two-partner-differences.md)，其共右权商比较与窄移位投影只用于各自原支撑，未代替本方较高频的原 ZT 有号协方差。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 13:00：高 f 角碰撞和两段真素因子范围

- **四角。** [高 f 的角碰撞容斥修正](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFAngleCollisions.md)只控制三条两角重复项和全重复修正，不需要 Dirichlet GRH。另在同一高 f 原坐标下，[全三命中、高响应、秩至少三](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFAllHitRankHigh.md)有无条件严格界。同一原坐标的[秩一、秩二高响应](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFAllHitRankLow.md)用实际共模的有号八次矩另付。[范围延伸](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalAllFareyHighResponse.md)覆盖全部截断 Farey 分母 `1 ≤ f ≤ A^.1700`，但只控制全三真命中且高响应的比较。低响应一侧，[所有真子模数的 ξ 加法均值](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFProperXiMeans.md)另行移除，[适用范围](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalProperXiRange.md)下推到 `f ≥ A^.0200`，只剩三个素数坐标都非零的 ξ 傅里叶模式；这个真正的低响应余项及其他中心化项没有解决。
- **#478。** 新的干净全 ξ 分解里，[单边全纯的短 j](478-relative-rotated-compact-H-one-sided-short-j.md)和[原 λ 单位条件下的局部主角色](478-relative-rotated-compact-H-one-sided-local-principal.md)分别严格有界。对传入 Bessel 参数可能增长的软范围，先在原紧 C 积分分部积分，再取得所需的谐波衰减；仍只覆盖各自的真实普通再生档。两条比较各保自身的 λ 处理，不相互移用。在另一个明确的原 λ 单位、m′ 与 C₀ 皆 N 单位的再生范围，[非主角色的连续谱](478-relative-rotated-compact-H-nonprincipal-continuous.md)已控；一般非主离散谱仍未证。
- **#531 / 原第一盒。** [外侧 ℓ=V 的真素因子范围](first-box-least-prime-v-outside.md)覆盖指数 [.046750,.084700]，[外侧 ℓ=Ve 的独立范围](first-box-least-prime-ve-outside.md)只覆盖 [.102950,.147000]。两条均从原线性比较重新出发，用原单位门得到实际 b=1，逐项估重复标记。两稿改用[不截 ℓ 的第一方差引理](first-box-untruncated-l-fixed-right-unit-lemma.md)，使真正需要 Poisson 的 ℓ 权仍然光滑；原 t 权截尾不变。另外，[三真左素因子、短内层 e](first-box-least-prime-triple-left-small-inner.md)在实际出现指定伴随素数时，独立覆盖 [.090400,.102950]。这些范围不是同一个父比较。不能据此补齐原输入缺口、一般粗糙补集或未拆分原和。

- **并行交接。** 对照[另一 Dot 的原生差分与匹配角色](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/54778224a746186b1d872f0fdd7251b3b16e957d/collab/dot/2026-12-19-native-difference-energy-and-matching-roles.md)。其 PQ 偶数目标平均、PQR 差分能量和 I-56 匹配角色仅在各自比较内使用，不给出本方指定目标的有号上界。另对照[最新的全窗投影和联合角](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/b40b40ae44bd2ebbfa2fa5197e88740aed163a47/collab/dot/2026-12-19-full-window-projections-and-native-joint-angles.md)：保留各自原 Farey/导子父比较与其实际右侧条件，不把较窄联合角结果当作全宽界。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 12:00：三 AP 的 Farey 归约与 #478 的分离结果

- **四角。** [三个真 AP 的 Farey 归约](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalFareyT.md)保留了实际 d=ft、ν 归并后的 Möbius 符号；比例唯一不等于右角阵有号抵消。[左诱导角色投影](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalCompleteDCharacters.md)在整幅 q-中心化 U 对偶上支付诱导导子至多 A^.1715，或预定至多 A^.1130 个左角色，不可与 AP 个数选择器相交转用。另在重新从物理 η 截断推导的高 f 比较上，[依 q 选择的右角色子集](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFRightMenu.md)和[跨 q 共用的两种右角色选择](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFQCommon.md)在 Dirichlet GRH 下分别有界；它们共享的是[固定 f 左侧范数](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFLeftL2.md)，并未在原素数同余上把该范数无损局部化。三个结论的名单早于相应和式固定，完整密集余项仍开。
- **#478。** [极小右 Hankel 档](478-relative-rotated-uncut-tiny-z.md)给原未截几何的指定光滑档严格界；没有转到原有限 C 核。另[紧截断干净比较](478-relative-rotated-compact-column-obstruction.md)核验同尖点精确回代及短正列二范数，说明这些分开取正的范数缺少约 A^.00319 的抵消；不是对有号和的下界。一般紧截断有号项仍开。同一干净紧截断、开 d=1、非零 ξ 且 (ξ,N)=1 的比较（原 h 非零，保留原窗口）的[全自然 L 连续谱](478-relative-rotated-compact-continuous.md)在所述 Dirichlet GRH 下独立已控，不覆盖一般离散谱或其他 Möbius 项。
- **#531。** [活跃物理核心的临界比较](first-box-short-clock-physical-pooled-prime-critical.md)只在明示的原本原内部，用真实素数除数和共同 p,q 二范数得到临界规模；没有幂次节省。真零载体与同 d 对角另付，剩下实际除数权的中心化差。未使用未核验的谱改写、对数账或对原单位门补集的恢复。
- **并行交接。** 独立复核[对方 I-56 (1699′)–(1704′)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/b4961cb39b7e0bb4dc04f2c2cd9f9aad3698d69e/collab/dot/2026-12-19-individual-signs-and-native-crt-pages.md)中整数换元、非零公因载体、单类 CRT 和壳层计数。沿用其上游计数假设，未把结论移到本方三 AP。对照[对方更新](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/d8fa82bcb94589ca53a33094e8e046cca601f3d7/collab/dot/2026-12-19-whole-local-periods-and-actual-partner-projections.md)，其固定四素整周期与相邻半素差分比较仍与本批分开。

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日 11:00：实物标记、整径向恒等式和平方自由连续谱

- **四角。** 原小 η 的四个真 B 标记和饱和实际内容 η·gcd(w,dB)≥A^.170 已付，仍是原干净、低 H、s=κ=1 实物比较。实际 w、B 均为右单位的余项可精确换成三个乘法非主角色；均值修正已付，密集三角色有号和未证。
- **#478。** Dirichlet GRH 下的齐次二次 Möbius 估计新增一块原生对置整档，未用于一般带截断图。另在原完整 D 单位、紧原始测度的**完整未截径向**比较，精确负半线 Bessel 变换和有序同尖点 Petersson 回代成立；真正 ξ=0 轴逐项抵消新对角，保留 true k,h 和实际归一。未截图中的 gd≥.050（未合并 k）或 gd≥.016（真 k 池）局部已付，小 gd 未解。**原 compact C** 只新增原活跃物理仿射 g 局部计数；不借用任何未截谱估计。
- **#531。** 有独立的全旧 ℓ 重组后 outside-active 谐波并（不含两个真 active hits），以及新 λ、原 g=1 的另一正比较允许真正平方自由水平；其中四异素非零 ξ 的连续谱局部已付。它们没有恢复旧移动单位门的谱路线，也未解决高 λ 离散有号项。

四角另有独立的[完整 d 双对偶](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalCompleteDDual.md)：q 主部分、真零斜率和最多一个真 AP 已付；[两个真 AP](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalTwoTrueAPReturn.md)精确逆回已付的物理 B 标记。三个真 AP 的有号主项仍开。

对照[另一 Dot 本轮交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/d2c652be817a99201a5f25de7ea64deccc8a8cdf/collab/dot/2026-12-19-native-level-return-and-signed-obstructions.md)：其本生低谱钟与四坐标边缘只用于各自比较，不用于下列结论。

本批手稿：
- [完整 d 检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalCompleteDDualCheck.py) · [两个真 AP 检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalTwoTrueAPReturnCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalAllBMarks](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalAllBMarks.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalAllBMarksCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalSaturatedContent](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalSaturatedContent.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalSaturatedContentCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalUnitCenter](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalUnitCenter.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalUnitCenterCheck.py)
- [478-relative-rotated-opposed-Mobius-packing-dyads](478-relative-rotated-opposed-Mobius-packing-dyads.md) · [检查器](check_478_relative_rotated_opposed_Mobius_packing_dyads.js)
- [478-relative-rotated-uncut-signed-radial-support](478-relative-rotated-uncut-signed-radial-support.md) · [检查器](check_478_relative_rotated_uncut_signed_radial_support.js)
- [478-relative-rotated-uncut-same-cusp-return](478-relative-rotated-uncut-same-cusp-return.md) · [检查器](check_478_relative_rotated_uncut_same_cusp_return.js)
- [478-relative-rotated-uncut-zero-xi](478-relative-rotated-uncut-zero-xi.md) · [检查器](check_478_relative_rotated_uncut_zero_xi.js)
- [478-relative-rotated-uncut-large-d](478-relative-rotated-uncut-large-d.md) · [检查器](check_478_relative_rotated_uncut_large_d.js)
- [first-box-short-clock-full-lambda-outside-active-harmonics](first-box-short-clock-full-lambda-outside-active-harmonics.md) · [检查器](check-first-box-short-clock-full-lambda-outside-active-harmonics.py)
- [first-box-short-clock-pivot-full-lambda-squarefree-parent](first-box-short-clock-pivot-full-lambda-squarefree-parent.md) · [检查器](check-first-box-short-clock-pivot-full-lambda-squarefree-parent.js)
- [478-relative-rotated-compact-affine-gcd](478-relative-rotated-compact-affine-gcd.md) · [检查器](check_478_relative_rotated_compact_affine_gcd.js)
- [first-box-short-clock-pivot-full-lambda-common-modes](first-box-short-clock-pivot-full-lambda-common-modes.md)
- [first-box-short-clock-pivot-full-lambda-squarefree-continuous](first-box-short-clock-pivot-full-lambda-squarefree-continuous.md) · [检查器](check-first-box-short-clock-pivot-full-lambda-squarefree-continuous.js)

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日：四角、全 D 单位和新 λ 比较

- **第一盒四角。** 在明确的原门 (s=\kappa=1) 及干净低 H 入口，分别估住真 w 标记与 q-AP Poisson 整数钟；物理预 z 的另一个比较估住 rank-one 和 rank-two 短剪切。辅助正方差的一部分由真第三时钟、共享真实素数或短分子得到严格界。这些是独立比较，不能拼成一般原有号四角：all-w-unit、具体非整钟、宽 rank-two 及宽不同组协方差仍开。三角的 B-only 结果与本批四角结果分开。
- **#478。** 保留原 D 的 T 单位后，b|T 的四种真实分母合成原生中性因子，完整两份实帽和角色在。分别支付中性缺陷以及真 C 共享/A 部分和 r,p 的 n-中心改写误差。真正四重中心的有号普通项未证。没有使用任何 uncut 公式来估原 compact C。
- **#531。** 原线性表通过真整数 Möbius 改写，再建立新正比较；原 g 不预切时用新 γ，B 池按实际整数完成，全部真 p₂ 角色在。这严格控制新 λ≤A^.338 的指定比较，不是擦除原活动 h 移动单位门或复活旧谱推导。更高 λ 的通用有号项未证。

四角另有独立的[原物理大 η 整段，两次真实 x 二范](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalLargeEtaTwoMoments.md)：η≥A^.170，原 s=κ=1，不限制 B 的右单位；较小 η 不由此推得。

本批手稿：
- [原物理大 η 检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalLargeEtaTwoMomentsCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAngleWMarkedBOnly](FirstBoxFactoredEllLowH1CleanLinkedFourAngleWMarkedBOnly.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAngleWMarkedBOnlyCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyThirdClockDiagonal](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyThirdClockDiagonal.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyThirdClockDiagonalCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalRankAndShear](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalRankAndShear.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalRankAndShearCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyJointNuVariance](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyJointNuVariance.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyJointNuVarianceCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyShortVarianceNumerator](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyShortVarianceNumerator.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyShortVarianceNumeratorCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyIntegralAnchorClock](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyIntegralAnchorClock.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFourAngleBOnlyIntegralAnchorClockCheck.py)
- [478-relative-rotated-full-D-unit-neutral-factors](478-relative-rotated-full-D-unit-neutral-factors.md) · [检查器](check_478_relative_rotated_full_D_unit_neutral_factors.js)
- [478-relative-rotated-full-D-unit-n-centers](478-relative-rotated-full-D-unit-n-centers.md) · [检查器](check_478_relative_rotated_full_D_unit_n_centers.js)
- [478-relative-rotated-full-D-unit-C-gate-cleanup](478-relative-rotated-full-D-unit-C-gate-cleanup.md) · [检查器](check_478_relative_rotated_full_D_unit_C_gate_cleanup.js)
- [first-box-short-clock-pivot-full-lambda-reparent](first-box-short-clock-pivot-full-lambda-reparent.md) · [检查器](check-first-box-short-clock-pivot-full-lambda-reparent.js)
- [first-box-short-clock-pivot-full-lambda-pooled-b-medium](first-box-short-clock-pivot-full-lambda-pooled-b-medium.md) · [检查器](check-first-box-short-clock-pivot-full-lambda-pooled-b-medium.js)
- [first-box-short-clock-pivot-full-lambda-pooled-b-medium-extension](first-box-short-clock-pivot-full-lambda-pooled-b-medium-extension.md) · [检查器](check-first-box-short-clock-pivot-full-lambda-pooled-b-medium-extension.js)
- [first-box-short-clock-pivot-full-lambda-pooled-b-all-g-medium](first-box-short-clock-pivot-full-lambda-pooled-b-all-g-medium.md) · [检查器](check-first-box-short-clock-pivot-full-lambda-pooled-b-all-g-medium.js)

冻结命题仍未证明，无新 Lean 闭合。

## 12 月 19 日：新局部估计与等 p₃ 相位勘误

**等 p₃ 正 Gram 勘误。** 通用 (h_u=gk) 的 ℓ₁ 地址为 (k\overline{p_1p_3})，不是 (k\overline{p_1})。[已修正正文与算子](first-box-short-clock-pivot-equal-p3-positive-gram.md)：等 p₃ 时 CRT 系数改为 −T_j，单位性质、注入和原对角估计不变。不同 p₃ 必须用真的乘积地址差；[修正后的小约化左导子比较](first-box-short-clock-pivot-unequal-p3-low-left-conductor.md)只支付辅助 Gram 指明的交叉分项。通用大约化导子仍开。两条真零频轴及置顶的双 Voronoi 归一勘误不变。

- **三角重复锚的局部突破。** [一次 B-Poisson 与公共整数列](FirstBoxFactoredEllLowH1CleanLinkedPairedBOnlyCommonArray.md)直接控制原干净主范围、低 H、(s=1) 的两个单角都中心化的整个物理包，线性 −.02914875。保留真 d 的素或合数、所有 κ 和 η、B 右非单位以及实际原点校正；不靠把不同 η 的估计拼接。不转移到四角的三单角、其他入口或更高 H。[κ 坐标](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineKappaClock.md)是结构账。原 (s>1) 物理项及已付的单角均值仍是各自比较。四角 t=4 的 K 标记 B 非单位是单独局部估计。
- **#478。** 在同一个返回前的对置因子整档里，分别把真 h / 真 k 池放入对应的正二范；这是两个独立的预算，不叠乘。另外在原全双回代图，r,p 去掉的是实际单位 Haar 均值 (I_q/(q-1))，保留两个 t 原标记与两整帽；双中心有号余项仍开。不把返回前的 gcd 筛剪到已返回的图。
- **#531。** 上述局部正 Gram 不等于原有号结论。冻结命题仍未证明；无新 Lean 闭合。

本批手稿和检查器：
- [first-box-short-clock-pivot-equal-p3-positive-gram](first-box-short-clock-pivot-equal-p3-positive-gram.md) · [检查器](check-first-box-short-clock-pivot-equal-p3-positive-gram.py)
- [first-box-short-clock-pivot-unequal-p3-low-left-conductor](first-box-short-clock-pivot-unequal-p3-low-left-conductor.md) · [检查器](check-first-box-short-clock-pivot-unequal-p3-low-left-conductor.js)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedAffineSingleAnchorZero](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineSingleAnchorZero.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineSingleAnchorZeroCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedAffineDoubleAnchorZero](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineDoubleAnchorZero.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineDoubleAnchorZeroCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedPhysicalEllUnits](FirstBoxFactoredEllLowH1CleanLinkedPairedPhysicalEllUnits.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedPhysicalEllUnitsCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedFusedBNonunits](FirstBoxFactoredEllLowH1CleanLinkedPairedFusedBNonunits.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedFusedBNonunitsCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedWholeEtaD](FirstBoxFactoredEllLowH1CleanLinkedPairedWholeEtaD.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedWholeEtaDCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredKMarkedB](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredKMarkedB.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredKMarkedBCheck.py)
- [478-relative-rotated-opposed-h-pool-dyads](478-relative-rotated-opposed-h-pool-dyads.md) · [检查器](check_478_relative_rotated_opposed_h_pool_dyads.js)
- [478-relative-rotated-opposed-k-pool-dyads](478-relative-rotated-opposed-k-pool-dyads.md) · [检查器](check_478_relative_rotated_opposed_k_pool_dyads.js)
- [478-relative-rotated-primitive-unit-Haar-centers](478-relative-rotated-primitive-unit-Haar-centers.md) · [检查器](check_478_relative_rotated_primitive_unit_Haar_centers.js)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedAffineCompositeDMoment](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineCompositeDMoment.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineCompositeDMomentCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedReducedAffineCompositeConductor](FirstBoxFactoredEllLowH1CleanLinkedReducedAffineCompositeConductor.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedReducedAffineCompositeConductorCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedBOnlyCommonArray](FirstBoxFactoredEllLowH1CleanLinkedPairedBOnlyCommonArray.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedBOnlyCommonArrayCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedAffineKappaClock](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineKappaClock.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineKappaClockCheck.py)

## 12 月 19 日：本方半小时批次交接

本批只包含已复核的局部估计及配套有限检查。冻结命题仍未证明，无新 Lean 闭合。保留置顶归一勘误。

- 第一盒：素数 d 的干净主范围，四角的 q 零频现覆盖全部斜率；非零 q 的 η=1 只新增至少一枚真右素整除非积分 a 的子区间，全右单位余项仍开。η=d 只对预定少量剩余类成立。三角重复锚 η=1 的真复合锚单位数字覆盖全部斜率；不声称锚零数字或其他原门。此前的[共享 t](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongSharedTGRH.md)范围依赖 Dirichlet GRH。
- #478：仅原生双回代、两次整数 Poisson 之前的干净本原全纯项。大联合 lcm、整除轴和部分小 lcm 的对置分数双范数已复核，包括允许 A 非单位的实际整档多边形。更低联合档的有号协方差及其他谱未证。
- #531 的原生枢轴：[低导子补充](first-box-short-clock-pivot-extended-additive-conductors.md)之后，两条 p₃ 零频轴在实际全导子范围结清，重合项独立估计。等 p₃ 仅为辅助正 Gram 的对角，并非原有号项；不同 p₃ 及一般高导子保持开放。

本批手稿：
- [FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongEtaDResidue](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongEtaDResidue.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongEtaDResidueCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongQZeroNonintegral](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongQZeroNonintegral.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongQZeroNonintegralCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongQZeroIntegral](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongQZeroIntegral.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongQZeroIntegralCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongANonUnit](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongANonUnit.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongANonUnitCheck.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedAffineUnitAnchorNonintegral](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineUnitAnchorNonintegral.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineUnitAnchorNonintegralCheck.py)
- [478-relative-rotated-dual-unitary-gcd-and-axis](478-relative-rotated-dual-unitary-gcd-and-axis.md) · [检查器](check_478_relative_rotated_dual_unitary_gcd_and_axis.js)
- [478-relative-rotated-dual-arbitrary-gcd-annex](478-relative-rotated-dual-arbitrary-gcd-annex.md) · [检查器](check_478_relative_rotated_dual_arbitrary_gcd_annex.js)
- [478-relative-rotated-dual-high-lcm-annex](478-relative-rotated-dual-high-lcm-annex.md) · [检查器](check_478_relative_rotated_dual_high_lcm_annex.js)
- [478-relative-rotated-opposed-exclusive-factor-dyads](478-relative-rotated-opposed-exclusive-factor-dyads.md) · [检查器](check_478_relative_rotated_opposed_exclusive_factor_dyads.js)
- [478-relative-rotated-opposed-A-nonunit-polygon](478-relative-rotated-opposed-A-nonunit-polygon.md) · [检查器](check_478_relative_rotated_opposed_A_nonunit_polygon.js)
- [first-box-short-clock-pivot-directed-hv-axis](first-box-short-clock-pivot-directed-hv-axis.md) · [检查器](check-first-box-short-clock-pivot-directed-hv-axis.py)
- [first-box-short-clock-pivot-reflected-hu-axis](first-box-short-clock-pivot-reflected-hu-axis.md) · [检查器](check-first-box-short-clock-pivot-reflected-hu-axis.py)
- [first-box-short-clock-pivot-full-axis-union](first-box-short-clock-pivot-full-axis-union.md) · [检查器](check-first-box-short-clock-pivot-full-axis-union.py)
- [first-box-short-clock-pivot-equal-p3-positive-gram](first-box-short-clock-pivot-equal-p3-positive-gram.md) · [检查器](check-first-box-short-clock-pivot-equal-p3-positive-gram.py)
- [FirstBoxFactoredEllLowH1CleanLinkedPairedAffineUnitAnchorIntegral](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineUnitAnchorIntegral.md) · [检查器](FirstBoxFactoredEllLowH1CleanLinkedPairedAffineUnitAnchorIntegralCheck.py)

## A. 原宽度、四右素的抽样比较

- [缺一右素主项](FirstBoxFactoredEllAmbientAllB.md)：全部原允许 b 的真有限层，物理及补偿项已估住。
- [小 gcd 的低响应区](FirstBoxFactoredEllOriginalLowResponseGcd.md)、[原中等 gcd](FirstBoxFactoredEllOriginalMiddleDelta.md)、[原大 gcd](FirstBoxFactoredEllOriginalLargeDelta.md)：保留原 q-A 门和原几何；中、大范围给全部响应。此前的 clean 结果在 [这里](FirstBoxFactoredEllOriginalCleanLowResponse.md)。
- [短 n 壳](FirstBoxFactoredEllOriginalShortNDyads.md) 及 [真局部主和零轨道](FirstBoxFactoredEllOriginalQPrimeHaar.md) 也已支付。只余这一抽样比较的小 Dg²、高 J、四表都高且四个实际 q′ 局部成分均非主的有号叠加。只在独立的未掩膜四活跃比较成立后才可用已付掩膜拆分。不能从不同层逐项界获得共同源的平方根节省；纯双极点完成和无符号除数计数尚不够。

## B. #478 精确第二比较

- [完整自然连续谱](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-all-continuous.md)：原 clean 入口、s-full/s-root 两边、实际自然 K,V 和 k 标签，Dirichlet GRH 下已估住。不是离散谱或更大第一 alias 的结论。
- 第二 s-root [主特征范围与标记消失](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root-principal-and-marked-new-zero.md)，以及 [离散旧谱双单位](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-old-units.md) 与 [标记输出](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-old-marked-nu.md)；同一来源的非零 s 整除输出轴已付。
- 单位输入输出的离散新谱已有 [真实降导子扭转](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-new-lower-twist.md)、[稀疏比率](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-new-sparse-ratio.md)、[非二次主系列 ψ 求和](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-new-psi-pool.md) 的指定范围。
- [超尖群真正中间尖点](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-middle.md)（65ca6405）：固定原 k 与左符号，完整 ψ–epsilon 求和是同一个中间尖点的精确 Whittaker 取值；实际谱大筛因子 p/N，保持原测试和所有外部旧方向。全纯 Δ+2x≥.0174 已估住（−.0006075），不能套用右端 exact-divisor 高矩。Maaß 的其余顶边还未付。

## C. 独立的直接真素数比较

- [原物理测度精确归约](2026-12-18-first-box-direct-prime-both-R-hits.md)：从 J 在 st 的真单位条件出发，不投影 R，直接得到两枚 R 素数同时命中及两个中心化的标记。稀疏数字频率轴及同斜率已估；只余真双命中、双非零、异斜率的带号项。之前的 [全调和项](2026-12-18-first-box-direct-prime-dense-all-R-harmonic.md)、[低 G 单命中](2026-12-18-first-box-direct-prime-dense-single-R-hit-low-G.md) 和 [混合项单侧界](2026-12-18-first-box-direct-prime-e1-mixed-R-gaussian.md) 仍只在各自的投影设置有效。

## 分支对接

- [另一 Dot 的 31.16 / 原源匹配](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/2d4ed77ef75dbea4f3688cfdb7be39dcdcffce46/collab/dot/2026-12-18-3116-matched-raw-sources-and-primitive-fourier-fibers.md)：PQR 重复和非本原、真短商或窄菜单，PQ 真匹配及第一盒完整 h 的窄菜单。它们的同时宽原始核仍开，未与本分支合并。
- Codex 基准仍为 `5cde371d`。未修改冻结命题或引入新公理。

### 13:37：超尖 Maaß 的真实左支持范围

- [实际左支持部分与中间尖点的单独折角](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-middle-maass.md)，`c68843b9` 与 `cafb7df4`：真实左 b 的进程范和左端三次 Hecke 多项式，仍保中间尖点右端的真实长度和异常半径。I=1、I=r 分别在 b≥A^.235、A^.162 付自然范围；任意 b 的独立折角 Δ+2x≥.2534 也严格。近普通顶边的小 b 仍未付；两项代数扣除各在原右尖点估计。

### 13:40：直接真素双标记，以及固定素组的 q 算子

- [直接真素比较的双标记命中](2026-12-18-first-box-direct-prime-both-mark-hits.md)，`b72a2b30` 与 `fd0c36ac`：在原非零波和同一外测度上精确中心化放大素条件，四个正平方的误差 −.012320。对真实平滑自由标记，用 Dirichlet GRH 付掉三个至少有一个调和的分支，最坏 −.034505；不是在随机符号扩张上用 GRH。现只余真实双 R 命中、双标记命中、双非零异斜率且保持两个中心化放大素条件的带号项。
- [完整 q 纤维与固定右素组的 GRH 算子](FirstBoxFactoredEllOriginalWholeFiberGRH.md)，`02cf3ebe` 与 `8f160a3f`：将全部真实 δ 壳恢复为原完整纤维（并非删掉某个本原壳的 x 单位门），先周期化完整原乘积，再以实际实相重新付各局部主成分。固定真四素组上得到 Dirichlet GRH 的 √Q 收缩，仅在同一完整有限斜率 ℓ² 范数。真实物理斜率限制与跨素组聚合均未得到，不是整个余项的估计。

- [超尖全纯固定层的多尖点共同 k 范数](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-multicusp-holo.md)，`3de56ea9` 与 `0136e85b`：实际不同 k 的尖点确切零模只在同 k，非对角使用同一模数上的真二次根门与 Petersson。固定真实 a 的右范数为 O(√(N_a V))，不合并跨层谱。a=1 全 k 时 Δ+2x≥.0038，或普通 X 时真 |k|≤G A^−.0076 可付全自然频率。仅全纯谱及所列选择，不推 Maaß 或任意 a 合并。

- [完整 q 纤维的真实旁观素组加权方差](FirstBoxFactoredEllOriginalSpectatorVariance.md)，`630b1eb8` 与 `4c14b90c`：在真正 x-Poisson 后固定旁观素组，用同一个 η 汇集实际 w,n,R,j 再平方，保留每一个真中心系数。全等项相对 −.001040，尚未达到样本目标 −.0054（特定大 b 壳的单项已有余量）。同 w 的完整位移核是确切恒等式，不授权完成实际短 j 或处理不同 w；真实不等项仍开。

- [所有 compatible conductor-two p-new 的共同中间尖点](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-all-p2-middle.md)，`6639e421` 与 `6afd9023`：Saha 局部函数式在 t=−2 选最低 Laurent 指数，对 f=2,1,0 的系数分别为 1、−α̃/√p、1/p。真实降导子修正在两列用各自的真实范数，总剩余最坏 −.0214875。于是共同尖点的单 k、多 k 全纯范围及既有直接/真左支持 Maaß 范围扩至全部 compatible conductor-two 类型。近顶边小支持、compatible 降导子 Maaß 未付范围和独立 p-old 恢复没有因此证明。

- [同一中间尖点的人为离散旧谱修正](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-middle-p-old.md)，`c79e75de` 与 `52535c31`：实际经典球形/Steinberg 升维、完整逆 Gram 和签名中间尖点列给出 e_p(−T)+1/p 因子；人为 p-old 离散修正全部自然范围严格 −.0214875（即使用 θ）。因此可在全纯阶段恢复真正的全谱 Petersson；其新的有号几何顶边仍需估，Maaß 展开所需的人为连续修正也不由此得出。

- [旁观素组方差吸收全部真实 q 见证](FirstBoxFactoredEllOriginalSpectatorQPool.md)，`59bfefb1` 与 `4dc94e8c`：用 s=qη 重排保留 q 原标量和整数除法，首范不再损 Q。新全等项 −.1511325；同 R、同 w 且异 (q,t) 的真模斜率相同项 −.129605；同 q,w 且真共享一枚活跃素数的模相等交 −.055880（包含原无权 b 加总仍严格）。实际不同 q、w、活跃素组的通用方差不等项仍开。

- [双 R 命中样本的一个真实短对偶窗](2026-12-18-first-box-direct-prime-both-R-short-dual-aperture.md)，`2a02b364` 与 `41b2cea1`：在每个实际 c,g 上取一个与 R 无关、长度≤C A^−.027 的 n 区间。利用精确 Rn≡−Ag(c) 和合数模数上的单位 Kloosterman 完成估计，体积与误差的指数分别 −.000970、−.019000。其余真实长窗、依赖 R 的窗、重复模窗或泛型带号项均不包含。

### 13:56：原抽样两个真交项，以及 r-unrestricted 的全纯支付

- [大 q 公因子且只共享一枚活跃素数的真交](FirstBoxFactoredEllOriginalSpectatorLargeQGcd.md)，`132b94fc` 与 `8889566b`：同 w、模斜率相等且 a=(q,q′)≥A^.0519，先由真实非零斜率差读回 a，再在真实同余中平均两枚旁观素数（双尖、单尖两向及双调和均保留）。相对 −.0054625，实际 b 加总保持严格；小公因子和完全互异仍独立。
- [同 w 的两个真实模零斜率](FirstBoxFactoredEllOriginalSpectatorZeroSlope.md)，`1c9db3cc` 与 `8a2e62e8`：不需要 q 公因子；不同活跃素数组先读回 w，旁观 AP 得 1/W，再用两条真实非零 n 的 Ramanujan ℓ¹ 界。W≥A^.0621 即严格，实际小 g 上 −.118045；同 R 含不同 n 另付。模非零或不等仍开。
- [第二 s-root 中 r-unrestricted I=1 的非主 p-unit 全纯部分](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-I1-projected-holo.md)，`628a8a71` 与 `0b93b334`：严格重开实际中间尖点 Petersson；保原 Bessel 投影及权 2、四个 p-单位筛项和真 h=0 扣除。实际三素数读回、非零/零行列式分支和双 Poisson 整数窗全计后，外加粗 a 成本仍 −.119395。只适用 clean 第一来源、原自然 K,V、非主且双单位的 r-unrestricted 全纯比较；I=r、s-full 及普通 Maaß 仍独立。

- [第二 s-root 两个真实 I=r 选项的全纯支付](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-Ir-projected-holo.md)，`2a227b70` 与 `a7b9d42c`：β_r 使用 t₂ 周期并保真正两个 √r 尺度；r-zero 用 r t₂ 周期，从同一非零载体恢复两个素数。原四个 p-unit 筛项和真 h=0 逐一计，最坏 −.119395。与 I=1、已付的主特征、s-old 及整除轴合并，精确 clean 第二 s-root 的全纯部分在原自然非零 alias 上已付。非该来源的 s-full、普通 Maaß 或冻结引理不随之闭合。

### 14:00：全同右地址及 s-full 的真实额外 s 项

- [真实同右地址的全部左交项](FirstBoxFactoredEllOriginalSpectatorSameAddress.md)，`89d50c8f` 与 `030c8d5c`：同一 (R,q,t) 内，保四个真实中心数字因素，在线性 h-Poisson 后以每枚真实素数的非零载体回读。不同 w 无需互素，相对 −.027340；同 w 的全部 n,n′ 为 −.137315。不同真实右地址仍须独立。
- [s-full 原 ε=1 模数项的全纯谱](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-extra-s-holo.md)，`de290976` 与 `a04918fa`：实际 q=pC′ 共享 p CRT、重复 p 次数、唯一真 h=0 地址、真正双整数窗和原三种 r 选项。输出地址为 p 单位并不限制原 ξ,ν。全自然 clean H 估计 −.119395；ε=0 与 Maaß 仍独立。

#### Sibling coordination

Read the sibling's [same-column and hard-p signed kernels](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e9f35503227ae479a34b2b1d547b140faaebed4a/collab/dot/2026-12-18-3116-same-column-and-hard-p-signed-kernels.md). Its PQR shared-prime rows and selected near shifts, PQ same-profile matching, and original hard-p frequency/projective axes are distinct actual parents; broad separated PQR shifts, PQ signed angle and hard-p bulk remain open. This branch's q-pooled same-address and both-R/both-mark-hit terms are not substitutions for those source kernels. Codex baseline remains `5cde371d`.

- [s-full 普通模数的两个真实 I=r 全纯项](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-Ir-holo.md)，`54983bff` 与 `f050d1b2`：固定或读回 r 后由真 r 同余固定 z，再从 F_* 读回 p。实际 r 门使 C′F_*=U_*V_*−zkA 模 r 非零，排除 h-main 的假零；jℓ=A 和真正 h=0 各自处理，不用假相消。两种 I=r 原符号项严格 −.119395，普通 r-unrestricted I=1 仍独立，不推 Maaß。

- [同 q、同活跃素数组、两个真实数字位移均不相交](FirstBoxFactoredEllOriginalSpectatorDisjointShift.md)，`bbf5ba0b` 与 `9896ad6c`：不同真实右地址但 t′=t+qj 时，两个原活跃数字帽不重叠，精确中心因子中的双 spike 消失，而调和项保留。固定真实位移的有限傅里叶压缩在异 w 给 −.027340；同 w 的真实一个活跃素数周期和两旁观素数给 −.0609475。其他位移、不同 q 或不同活跃素组不由此得到。

- [同 q,R 的一命中及非短向量双命中位移](FirstBoxFactoredEllOriginalSpectatorShiftAnnex.md)，`7d253e7d` 与 `e4211ebc`：一命中一不交在真实素数傅里叶读回后计实际 j，同 w 与异 w 都严。双命中时用真正 index-q 平面仿射格（含合数 q 与单侧零对比），λ₁≥A^.1065 给异 w −.0056175、同 w ≤−.0404725。双命中小 λ₁、不同 q 或不同活跃素数组仍未付。

- [普通 r-unrestricted I=1 的真实物理折角](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-holo-wedge.md)，`961e9085` 与 `59b4876a`：真 a|k 只付除数成本，真 h 和 h=0 及 jℓ=A 各计；相对底座 (K_k/G)Z²，2x+Δ+log_A(G/K_k)≥.000500 严格。真实普通顶边仍无符号估计。
- [同一普通项的真投影径向定位](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-radial-holo.md)，`2e8374d6` 与 `9194c0f9`：准确 2π 尺度与实际 rq、t₂q 周期给高 B 时 |jℓ−A|≪A/B；B≥A^.000500 回收 B^-1。低 B≤A^−.000250 的 κ≥4 与真 κ2 非首项另获 B²；κ2 线性首项及普通 B≈1/全等边仍不付。

- [同 q,R 双命中的极短真实格向](FirstBoxFactoredEllOriginalSpectatorVeryShortSlope.md)，`49c72e54` 与 `f38b636a`：λ₁≤A^.0437 时先固定真实 q 与第一活跃素，再从非零短向量只数 O(bL²) 个另一真实素。在不同 w 的傅里叶式只换掉该一枚素数的除数和，其局部频率仍由真载体唯一确定；同 w 则用实际一个活跃素周期。相对 −.005490 和 −.115465。中间 λ₁、不同 q 或不同活跃素组仍开。

- [普通 I=1 真 h=0 扣除项的 Hecke 付款](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-h-zero-hecke.md)，`4415dab5` 与 `8127fe89`：实际唯一共享 p 地址、r/p 两坏轴的互斥、真实 d|A 容斥与带正确左逆点的 Bruhat 核。一般 Hecke 界保 θ，四阶不变导数在小 B 的 Haar L¹ 统一；普通 B≤A^.00005 相对 −.0041625，大 B 用已证径向收缩。只付原 h=0 扣除（包括 κ2 首项），未估原 h-main 四线项。

- [普通 I=1 h-main 四线核的真低次数归约](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-degree-three.md)，`00ad67e8` 与 `a13940e1`：原四线、整数单位容斥、真实 p|C′ 恢复及实际 Bruhat 正 c 窗保持；在真实三活动线时，一个固定和一个移动输入线令 z 的跨包络重叠有界，得到同一有号 Hecke 模下 √S。活动度 0–3 全部严格（最差 −.0182875），包括权二。结合独立 h=0、径向和短窗付款，这一普通全纯源只余 h-main 四个真中心线同时出现的有号核；未给主四线估计。

- [同真 q,R 的中间真实格向](FirstBoxFactoredEllOriginalSpectatorMediumSlope.md)，`17d949aa` 与 `5dc4ba96`：实际 g≤A^.00275 的完整 q 纤维，先完整恢复同右地址 j=0，做全仿射线 Fourier，再只扣已付同地址一次。两端真实单位稀窗口、同一固定活跃素组的 Δ 等差以及精确 u=0 修正分别计；主 smooth×smooth 相对 −.017535。与已付同右地址、数字位移及极短/非短格向相合，关闭这个实际 small-g 方差中所有同 q、同活跃素数组的项；不同 q 或不同活跃素数组仍开。

#### 14:30 coordination

Read the sibling [full-quotient restricted comparisons, prime frames, and signed-stream bands](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/be7b4c1ff12506b466d390830a15f0ea976e93e5/collab/dot/2026-12-18-3116-full-quotient-frames-and-signed-stream-bands.md). Their PQ ratio-menu/sparse external comparisons, actual PQR prime-frame/restricted t-first payments and six near bands of their hard-p stream are on separate physical parents. Their simultaneous six-far signed stream, unrestricted PQ/PQR aggregate, and our own two-R/two-mark and unequal q/R kernels remain distinct, with no estimate inferred across branches. Codex remains `5cde371d`.

- [同真 q、同真左模 w 的完整正方差](FirstBoxFactoredEllOriginalSameWQ.md)，`592daeab` 与 `dcc3b1d`：真实 t-Poisson 先收拢两活跃素数，保留原 q/Q 精确化为 1/Q；双旁观素数先平均后做 Schur。真对偶 a=(B,q) 小时用完整有限乘法范数和 Dirichlet GRH，a 大用实际素数排除和 #573 二次矩。g≤A^.00275 时相对 −.0061575；允许所有活跃素数组，未估不同 q 或不同 w 的交叉，也不是 Lean 全命题。

- [同真 w、不同 q 合并后的大对偶除数输入](FirstBoxFactoredEllOriginalSameWLargeDualA.md)，`c793c817` 与 `72614c1`：a≥A^.154 才用真本原 B′/q′w 的双旁观联合 Schur（不拆 q′），配合 Dirichlet GRH 的乘法 a-平均；右素数整除 a 的四个互斥纠正各自计。g≤A^.00275 上相对至多 −.0061575。仅是固定 w 正范数的高 a 输入估计；范数三角后低 a 全输入及异 w 仍开。

- [#478 普通 I=1 全纯源的原整数短 h](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-short-h-common-k.md)，`d3d2cb92` 与 `cf170ab5`：原平滑非零 h 双边 dyad 至 H≤A^.140800；固定真 a 和谱级先把实际 k 放入右列 Parseval，正正与负负反射分开。小 a 最差 −.000135；大 a 用同一 h 掩膜 Poisson 的真实宽化 z 等差带，净 −.000200。仅估该全纯源的短 h，高 h 四中心和 Maaß 未付。

- [#478 真全活动图的移动 z 单位孔](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-z-unit-relax.md)，`c2f9ac6c` 与 `89418306`：r|z 与 p|z 两人工非零孔分开，先读相应素数，另一真载体不能消失；双零首行单独计，真短卷宽及高 h 的 S²/H 宽均支持 S^-1 节省。仅允许在真实全活动整数图内补孔，不在非单位处求逆，不改 z=0／h=0，不估真四中心。

- [同 w、真低对偶除数的左角色低导子投影](FirstBoxFactoredEllOriginalSameWLowConductor.md)，`d6ba5e92` 与 `7b4bf6b1`：在观察任何右地址前固定左角色投影，诱导 Gauss 的真实 t|n₀≠0 给 |λχ|≤min(√(wJ₀),√f J₀)。不拆 q′ 的原旁观 Schur 与 #573 m=2；X≤min(A^.1279D^1.5,A^.18868D^.5,A^.33624D^−.5) 四项平方最坏 −.010930。真主角色独计；用真实 b^-1 和，不估低 a 的高导子全输入或异 w。

- [同 w 合并 q 后的大对偶除数边界推进](FirstBoxFactoredEllOriginalSameWLargeDualA148.md)，`97c428fb`：保留真 Schur 的全部 Q²/D² 项，在原归一化直接比较四项，允许 a≥A^.1480，四项平方最坏 −.0111225。高 a 范数三角及顶带素因子纠正不变；低 a、高导子与异 w 仍未估。

- [#478 高 h 的双仿射联合 Fourier 读出](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-affine-joint-poisson.md)，`d56e405b` 与 `dc4f22fb`：精确保留所有真 a,d,d₀ 辅标签、z=0 扣除与原实帽，读出 d₀m+adTh≡0(Q)。仅在单位及 a=d=d₀=1 子图，两真根合成公用单极点；原负 j 一并成立。结构恒等式，未给高 h 四中心幂节省。

- [第一盒完整原 q 提升的严格带限线性归约](FirstBoxFactoredEllBandlimitedWholeQ.md)，`cd69a5c2` 与 `22820a57`：原未中心化周期和先精确 Schwartz 周期化；#515/#516 的真非零第四矩严格支付四个互反实相位（最差 −.137315）。再用紧带帽使 qh=U=Σuᵢm/pᵢ 准确只取零整数平移，U≠0、|U|≪S³K；保留原 q|U、原左 Kloosterman 与所有单位门。独立线性归约，未估最终带符号协方差，不是旧正方差的掩膜。

- [#478 原高 h 源联合短 m 的严格估计](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-small-joint-affine-alias.md)，`5437001a` 与 `2b972031`：全体实际 a,d,d₀ 下，0<|m|≤ad·S²/H·A^−.001；真实非零整数载体回收有序 rp，零载体用 d₀ 大及物理行长度，最差 −.001。中性局域均值、符号、各端点保留，z=0 与 j=0 单独付。仅估该精确联合 Fourier 分量，普通大 m 四中心仍开。

- [#478 高 h 的两枚真中性素数 Fourier 退化](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-all-neutral-affine-marks.md)，`ec9b0b88` 与 `c93603cc`：任一 tᵢ|m 先对完整实际 m 列表做真局部平均，得到常量及翻转输入旗；另一中性固定旗维持 z 包络重叠，单命中最差 −.0182875，双命中 −.092115。短 m 交集用自身精确载体估计再减，不穿越谱范数；只留下原大 m 四素全单位的四中心余项。

- [primal-V 独立同左积方差的全部右素交叠](first-box-primal-V-same-mark-overlap.md)，`78d6a93c` 与 `f5eb3935`：真实单 a 提升需保留 O(P) 代价，先固定同一对左积及真实 ag 等差带，得到新 N²D⁴/P 方差目标。共享同／反角色右素数用两个完整正分组四次矩及精确对齐／反序交集；同角色最差 −.035960。新四不交核两份证据落在同一整数线，保留字面 −Φ(0)；绝对界恰临界，不等于已得符号节省，也不转移到原双命中比较。

#### 15:00 coordination

Read sibling [double local matches and exact centered covariance](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/0c6c0a14ddffc0dcc0c15bf1a6a380aafa7e1b3c/collab/dot/2026-12-18-3116-double-local-and-centered-covariance.md). Their PQ local projection pieces, PQR selected-spectrum bounds, two-integer certificate and exact centered broad-background graph are on their own physical sample. Their double off-diagonal, general middle response and signed comparison of wide positive matching to the wide independent background remain. These are not the same as our short numerator q|U, native primal-V four-distinct same-line shift, or #478 large m four-center graph; no import or duplicate assignment. Codex still `5cde371d`.

- [primal-V 新同左积的双中心与真实短平移](first-box-primal-V-same-mark-two-centers.md)，`aa834250` 与 `4494eb58`：同一整数直线上的 d=1,p,r 三个实际等差 Poisson 各给 Φ(0)，组合 −2+1 恰保原字面扣除。四素互异后完整 16 个命中／中心项在真 |j|≤A^.0545 上相对 −.000300，包括 j=0；原 v,w 固定及所有真非零载体保持。长平移带符号协方差仍开。

- [第一盒新标记双表方差的真实短代表差](FirstBoxFactoredEllMarkedTwoTableShortJ.md)，`c2570a0a` 与 `00077760`：真原周期数字 Poisson 固定同一 x/c 的两份整数代表，所有重复素数先精确容斥；四素互异的 |j|≤A^.0064 全部支付。禁止 u=0 的精确 λ=1 修正与 λ=K 主帽保持同一 k 线，单标记矩扩到实际合模 w；原线性归一最差 −.005500。宽 j 仍开；不从这一范数向先前带限或合 q 方差迁移。

- [primal-V 原测试和长平移的真右素数整除](first-box-primal-v-same-mark-right-unit.md)，`9a695634` 与 `ddd0207f`：同线物理变换精确回到 ψ(a y/M₁)，保留原端与素数系数；真右素整除 j 单独 −.027400，整除 u 或任一实际 y 独立 ≤−.199815。仅余右素全单位、互异且长 j 的同线带符号和。
- [标记双表的短中心数字波](FirstBoxFactoredEllMarkedCenteredWaves.md)，`413fdc2e` 与 `29b88d09`：把 u=0 精确扣除重写为同短 K 波上的 1/r 局部中心；独立短 j 支持与调和项均付，线性 −.005500，不与原长孔修正规则混同。宽 j 合成真 ν 在 R 单位、q|Mν+RV，左逆密谱必须保留，新的双中心远项没有幂界。

- [#478 原未切几何图的全辅助 Weber 还原](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-weber.md)，[真小交换 M 分量](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-weber-small-M.md)，`be074868`、`86d8d880`、`6c60e974`：保留 a,d,d₀、实际 CRT 类和重复素数幂，D₀ 整周期返回公共真谱级 aQT，同一右列内按真实 k 做 Parseval。全实图的 Abel 核与 C′=0 修正独立处理。小 a,d 原叶、M≤(ad/d₀)(S⁶/K)A^−.0037 时最差 −.0004075；只估未切图独立谱分量，不向先前有限 B 余项传递，普通 M 与全命题仍开。

- [primal-V 独立比较保留两个原 eV 标签](first-box-primal-v-same-mark-two-factor.md)，`f0f66b69` 与 `2023c5c6`：实际右素数使 q₁=1；固定 e 的真 V 等差完成前因子与对偶长度相消，原剩余混合中心即使合 e 仍最差 −.022260。新同左积方差仍为 N²D⁴/P，旧交叠及同线短移在同一正／绝对计数重跑。真 e 同时整除 eg,ej,Z₀，不能放成独立长移；只给独立物理重组，未估长带符号项。

- [#478 完整未切 H 源的中性与低次数拼接](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-neutral-splice.md)，`0ce907ab` 与 `3f7f49d1`：整离散系数与原真 CRT 旗；差分远尾、三角 C′=0、真实 j=0/z=0 分别支付。低次数及任一中性 m 命中保 S^-1，纯 Deligne 最差 −.057035，未用旧有限 B 掩膜。该独立完整未切源只余真实紧尺度、四素单位的交换 m 和原共用 k 列；此紧段未得幂节省。

- [第一盒中心波宽 j 的真主旁观角色](FirstBoxFactoredEllMarkedWideJPrincipalSpectator.md)，`7ef47660` 与 `a89a652f`：原互反实相位先作真共同分离，任一旁观素数取 q 膨胀真主投影；另一素与保留活跃素的 q,j 合谱在两素原始项目方向上用 GRH 和 #571。真重复及非单位禁项精确恢复，线性最差 −.008700；宽 j 两旁观均非主的三素谱尚未估。

- [第一盒宽 j 双旁观非主中的稀活跃辅助角色](FirstBoxFactoredEllMarkedWideJAuxSparse.md)，`8b3c0172` 与 `764bc4dc`：活跃真实 α=0 有限主项独计；每真实 r′ 事先固定至多 A^.0750 个非主 ω，用真 j-GRH 和实际 θ 区间对偶角色大筛，全部 q 门及重复交精确保留。原平方目标地板 −.00056875；仅估固定小列表，任意大谱和三素有号相关仍开。

#### Corrected Weber sign (Dec 18)

In the original literal integer residue convention the real Poisson phases are **plus** j·ξ and ℓ·ν on the positive trace. Thus in the uncut Weber alternative literal affine m has sign **opposite** to the original same-sign ξ,ν, and the new exterior factor is e_P′(−ν/k), exactly once. After simultaneously reflecting the Kloosterman indices, the switched index is m_sw=|m|, so the small-|m| bound and compact uncut splice follow with the corrected sign. The corrected linked notes and the expanded direct Poisson checker replace the provisional sign convention; no finite-B inference is made.

#### 15:30 coordination

Read sibling [actual two-prime anchors and crossed suppliers](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/09133ab02dab9e1575e82b6c8f39f761523336f1/collab/dot/2026-12-18-3116-anchors-and-crossed-suppliers.md), including its acknowledgement of our `18ccf86` scopes. Their PQ double-different anchor coupling, PQR high-J ordinary crossed ratios, and unmatched true t-gate off-diagonal interference remain after their independent same-digit, sparse source and t-role estimates. Their t-gate Mellin list is not our active r′ auxiliary sparse ω menu or our fixed eV primal-V projection. Our actual wide three-prime spectator/auxiliary component, four-distinct long native shifts, and compact primitive switched #478 M remain separate. No estimate is imported. Codex still `5cde371d`.

- [#478 未切交换紧尺度的真大公因子](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-large-mh-gcd.md)，`7a7d0b6a` 与 `5695d6c8`：实际 m 与唯一有号 h 的 gcd≥A^.007，左列占位 H+HM/(QG₀) 含端点。先逆 Hecke，再用实际 a,d,d₀ 吸收越过谱级的因子，最差 −.0002075。原 k 列与修正后符号不变，普通小 gcd 紧段仍开。
- [primal-V 独立正 η 扩张的真完成轴](first-box-primal-v-same-mark-eta-complete.md)，`dd295625` 与 `c3df3dc1`：保留真 eV，先正 η 范再正放大，真实 E 代价、两种零载体、右素交叠及单位纠正逐项记录。全 (v,g) Poisson 得真实选择器 k_d a e+ℓ_d r r′≡0(pp′) 与单一 S_Q；k_d=0、非零 k_d 含至少两枚右素因子分别严格，最差 −.034370。只用于这一新正比较，0 或 1 右素因子的大族仍未估。

- [primal-V 原 η 对角的单右素轴分谱](first-box-primal-v-same-mark-eta-diagonal-one-axis.md)，`48181d5b` 与 `33d4d757`：原等 η 两个 m₀ 相位精确消掉，正对角比大 η 范多 1/e。只对此原对角正扩张，实际单右素数整除 k_d 的新对尖点保固定 A；全纯及完整连续各自用真归一两列大筛，相对 −.028380。未估 Maaß、0 右素轴、η 异对角，也不声明较大未加权 η 范的单轴已付。

- [第一盒宽 j 中一侧旁观稀角色、活跃辅助全谱](FirstBoxFactoredEllMarkedWideJSparseSpectator.md)，`3c7030b4` 与 `1a66d86a`：真实 j-Poisson 的 1/r′ 中心精确删去全部 r′ 倍数；新长比裸素表第四矩在两端只删同一实际近整数线，并正确计一次复制数。固定一侧旁观非主菜单 ≤A^.0750，另一旁观与活跃全谱同真平方；最坏线性 −.0080625（含精确重复纠正）。三侧都稠密仍未估。
- [#478 原第二 Poisson 的有限小 a 中频 Maaß](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-medium-maass-fixed-small-a-kpool.md)，`44e24575` 与 `7576a6ed`：a≤A^.001 下在原固定谱级合真实带号 k；短互反分母保留实偏移，较大 b 分支仍用原 Hölder 真缩短，实际左异常半径够用。四类 V 指数段上端为 .2192、.2418、.3530、.2334，逐原活跃分支和精确端点见正文。仅 Maaß 原中频，不对大 a、未列 s-root 非主 I=1 或紧交换全纯 M 推论。

- [primal-V 原 η 对角单右素轴的两类 Maaß](first-box-primal-v-same-mark-eta-one-axis-maass.md)，`308b6c06` 与 `ab884c28`：实际 V-unit 容斥各级完整 W_b 旧包，单位第二列只留本原缩放 1、范数省 D^-1；真全新且 b|κ 用 b||L 的局部 Steinberg 省同量。两二维真实短端量与外 κ、n 保留，支付小 Z 异常权和 Kim，最差 −.019035。真正新空间 b 不整除 κ 的幅及原 η 异对角仍开。

- [primal-V 原 η 对角单轴的升层 Selberg](first-box-primal-v-same-mark-eta-raised-selberg.md)，`04dafdbc` 与 `a3295b79`：实际 V-unit 容斥 d₀>1 的真 κ 单位支，两个 Selberg 除数均离全真右级且原 Bessel 乘积、归一保留。真实稀两列乘积长度≤升层，全部谱一次付 −.028380；不切升层的任意谱子集。剩方自由 Q₄ 真新 Maaß 单位 κ 和原 η 异对角等。
- [第一盒指定一活跃调和的双 Poisson 整数直线](FirstBoxFactoredEllMarkedOneHarmonicDualLines.md)，`f3609f7a` 与 `120733a7`：真正 q/θ 联合读出保留原 P_w 的周期谱和真右单位门。Δ=0 自然不在，d=1 的完整左均值恰零；实际 d 单右素用两个左短帽回读 w，得自然平方级，原线性 −.008700。只估这组三素输入的指定短整数直线；非直线双频与两活跃命中尚未付。

- [#478 未切紧交换全纯源的四真素旧包和真右坏轴](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-true-prime-old.md)，`c53b4896` 与 `913abe72`：原实际 q 级按第一枚旧素分开，真两提升 Gram、W_ϖ 交换与归一 Fourier 保留；任何真旧素最差 −.057035。四素皆新时，若真右 ν 被某右素整除，Steinberg 系数与实际短列各给平方根因子，最差 −.1308625。只剩该紧交换支的四素全新且两列全单位有号项；不转移到有限 B 或 Maaß。

- [第一盒宽 j 四个中心因子的真双频直线与调和影项](FirstBoxFactoredEllMarkedFourFactorDualGhosts.md)，`bfe4f115` 与 `508a1afb`：全四素中心再作真 q/θ Poisson，短整数直线平方损至多自然值的 S^-1；另一等价分法中全对偶调和有限逆回原 q 整除影项，仅用真 q 提升比例作自然上界，余 (r\mid u) 使短直线精确为空。固定 j 的另一旗读 (u+j\Delta)；两种短线处理不叠加。真正非线性双频带符号项仍开。

- [primal-V 方自由单右素轴的原低乘积窗口](first-box-primal-v-same-mark-eta-squarefree-low-product.md)，`f8f1830b` 与 `8f15f1aa`：保留原等 η 对角、真实双频和全谱，在源分拆前由同一级 Selberg 稀列估计 K≤D²、Y≤D² 及 KY≤LκLₙ A^−.081；最差 −.000490625。方自由真新单位 κ 的高乘积、无右素整除项及 η 异对角仍各自开着。

- [#478 clean 改谱后真正的大 B](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-large-B.md)，`63e5acc5` 与 `ce8c8b29`：仅 a=d=d₀=1，先在同一 M 严格恢复旧包、右坏轴及真左中性整除，再作全层 Petersson。真实二变量相位保两 Bessel 阶及所有符号、重复 p/t₂ 幂；u/k 与原整数载体回读给 S^-1+B^-1，B≥A^.003 时严格。普通及小 B 和非平凡辅助叶仍开；不是旧几何 B 的截断。
- [primal-V 原 η 对角平方自由高积的真素分母](first-box-primal-v-same-mark-eta-squarefree-prime-denominator.md)，`bf28ae7a` 与 `8e430c0b`：原 n 恢复的两零数字轴先同谱付款，A 逆 Hecke 缩短真实 n₀，另一对素先作数字 Poisson，t=0 或一素分母用真 cusp 定标。素分母两项最差 −.029450625，非零全单位合数 t 的幅未估；不及 η 异对角或无轴。

- [#478 clean 新几何的小 B 非首项](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-small-B-nonleading.md)，`0830444e`：原 a=d=d₀=1 同 M 的全级恢复后，仅真 B≤A^−.0015。κ≥4 或 κ2 扣 z/2 的原完整级数剩余用 B³ 两变量导数帽，真反 Poisson 两孔各 B^-1；零频 D=−A 特列而同一右载体仍非零，净 B²。κ2 首项、普通转折和辅助叶均未付。

- [primal-V 方自由高积的原左列选择器均值](first-box-primal-v-same-mark-eta-selector-mean.md)，`eb1a6216` 与 `4e790dc3`：保留真 κ 单位，用真 k_d 与 ℓ_d 的模缩放后取字面零模式。先对均值的右素单位作精确 IE，唯 w=1 光滑全列才做无扭 Fricke；最差 −.009390625。先减此原左列均值，再独立重跑右数字 t 的已付项；真非零左频 × 全单位右 t 仍开。

- [第一盒全密双频非线性项的大真内容](FirstBoxFactoredEllMarkedDualHighContent.md)，`6697bd6e` 与 `904feecc`：真 u=r a 后取 d=(a,Δ) 的平滑带，D_g≥A^.4752；原左 w 单位使 h=1 的完整 d 均值为零（不需 Δ₀ 是 w 单位）。其余有限 Möbius 角色保实帽，再用真左乘法 Parseval 与三个真实独立素数除数和，不对任意素数权用 GRH。平方最差 −.000205，非线性低真内容仍未估。

- [#478 改谱后全辅助标签的原物理短性](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-aux-and-physical.md)，`28bb1e0d` 与 `aaac5c9b`：在同 M 先严格恢复，再保实际 a,d,d₀、h、正整数输入和重复 p/t₂ 幂。一般归一给真物理因子乘 1/(a²dd₀)，大 B 有 S^-1+B^-1，非首项小 B 有 B²；真 λ=0 只在 j=1，单独支付。普通或 κ2 首项在所有物理参数近等时只得零幂，不等于签号抵消，既非旧有限 B 传递亦不闭合命题。

#### 16:00 coordination

Read sibling [common prime clocks and weighted six-prime comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/2ad82983468c9cc73f85c868fbc020803be0bf62/collab/dot/2026-12-18-3116-common-clocks-and-weighted-six-prime.md). Their three-page PQ rational clocks, weighted PQR six-prime tails and 42 lower-origin mixed-cusp pieces, and first-box distinct-p common-clock principal value remain on their own inputs. The 22 higher origin positions and ordinary same-p signed minus mean remain there; not our marked four-factor low-content dual spike, η-diagonal selected Voronoi, or #478 physical near-equalities. Codex remains `5cde371d`; branch ownership preserved.

- [primal-V 原 η 对角方自由单轴双 Voronoi 的输出坏素](first-box-primal-v-same-mark-eta-double-voronoi-right-axes.md)，`24423f1f` 与 `5ec368c5`：先真减 κ 原选择器均值再重跑右低分母，κ 单位恢复误差另计。两个真复合精确除数尖点保原相和实级；任一输出被右素数整除用真 Steinberg、缩短及实际降模碰撞，保两个低输出端点；最差 −.005695625。两输出全单位、普通无轴和原 η 异对角不在此界。

- [#478 交换后全辅助 j 图的真 D 右素退化](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-modulus-axes.md)，`cb82d8ff` 与 `bc16951d`：保 p 在 jp 的原整除后再除 j，故回收 p|D 即可把 u 放进一个实际 p 类（含 p∤j 的 5112 个有限例）。真 t₂|D 等价于 t₂|j，并在不与 p|D 重合时先读 t₂，将原 k 限一类而合 a 仅调和。两档各省 S^-1／G^-1，所有 B 与真 κ2 首项均适用；D 在两素均可逆的一般原余项仍开。

- [primal-V 原完整 AP 正比较的直接 u 展开](first-box-primal-v-same-mark-original-ap-complete.md)，`7eb06280` 与 `5cacfb97`：原整个 ψ 加权两中心正平方先合法保留并合 u=eV，不做 η 分裂；精确选择器 a k_d+ℓ_d rr′≡0(pp′)。零和双右素轴、单轴全纯／完整连续、真旧 Maaß 及 b²|k_d 的新块分别严格；两素以上升层可用整 Selberg。不是对旧 η 异对角作有号相减；普通无轴与全新单位项仍开。
- [第一盒全密非线性真中等内容](FirstBoxFactoredEllMarkedDualMiddleContent.md)，`b9fbdbe9` 与 `5cf6ae58`：.3810≤B≤.4752 平滑带的真 w∤Δ₀ 及全部单素 Möbius 纠正均付（包括中间 z=0／非单位）。w|Δ₀ 的准确 h=1 均值在短 j≤L A^−.0370 用真实无回绕平方和及复制后长矩形估计，最紧 −.000115；B≥A^.4714 时该模均值本就为空，故所有更大 B 已付。较低 B、较长 j 的真模均值和更低内容未估。

- [primal-V 原完整 AP 在两个真级的低乘积窗口](first-box-primal-v-same-mark-original-ap-low-product.md)，`f9244d1d` 与 `30d93c08`：单轴单位 κ 先以真 Selberg 保平方自由或只升一素的整级，把积长度范的常项/长项分开，低 K／Y 真端点严格。双高端的原积比截止分别 A^−.153、A^−.040（最紧 −.001505），估的是这些真实低窗的整谱、在分谱前。原同步高积和普通无轴仍开。

- [#478 交换图近普通余项的真交叉载体标记](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-cross-markers.md)，`af838869` 与 `f3eb9195`：先在 D 两素单位、λ≠0 图中，指定 r 或 p 整除原已固定非零载体以早读素数，再固定实际 u 类（包括真 u=0）。其余 t₂ 的三个标记早读 t₂ 并固定真 k 类；再用 (a,D)=1 处理大 gcd(D,k) 并保非零倍数无 +1。分别省 S^-1、G^-1、A^−τ；近普通全单位、无标记的带符号项仍开。

- [primal-V 完整 AP 的真选择器均值与一次分歧素分母](first-box-primal-v-same-mark-original-ap-once-ramified-voronoi.md)，`a15e0f06` 与 `8e80b055`：在实际方自由/一素升层各自高积内，用早期 κ 单位容斥及真实原选择器均值，然后整付两恢复数字轴，按实际短 n₀ 与 W*=L′/s 做真正一次分歧素分母、另计原 t=0。原 η-free 真尺度，最紧均值 −.001515625；s²|L′ 的 s 不是精确 Atkin–Lehner 除子，明确未估。一般合数全单位 t 与无轴仍开。

- [第一盒原小 primal-δ 比较的平坦单位密度剥离](FirstBoxFactoredEllMarkedFlatUnitCentered.md)，`998b9954` 与 `6b680730`：仅把原小 δ 留在无标记正半，#573 在真既约样本使这半无额外地板。标记半才正扩大并剥 P_w^*，真实原线性 −.008700、b 因子可和；对 Pᵒ 重新核真单原子、重复、短 j、旁观主角色和全影项。真模均值 Fourier Pᵒ(0)=0；新比较中 .2903–.2997 与 ≥.3670 的平滑真内容全 j 已付，最紧线性 −.00558625。旧全 δ 双地板不够，剩低及中间真内容仍开。

- [primal-V 完整 AP 真平方分歧素分母的扭转估计](first-box-primal-v-same-mark-original-ap-square-ramified-prime.md)，`f9cfca27` 与 `1601da22`：s²∥L′ 不假作 Atkin–Lehner；在真单位输入做有限 Gauss/角色展开，逐 tame 型得真扭转导子，导子降时保精确 Rankin 归一与坏素 Euler 恢复。只对单位积频率重跑固定偶特征大筛（局部不损导子），整权重 −.028380/−.033935。仅此次平方分歧**素**分母，高积全单位合数 t 与无轴仍开。

- [第一盒新平坦左比较的三枚非 spike Möbius 素数](FirstBoxFactoredEllMarkedFlatSingleNonspikePrime.md)，`91032330` 与 `dc7a27a2`：.3392–.3670 的真内容带，h≠r 时先在原 v-Poisson 保 t₁=m/h、z／y，再真分离 h 实帽、对独立 h 表做无回绕平方和；线性地板 −.005555625，b 权可和。真 h=r 仍是所有剩余坡度的共同乘数，不能用该平方和。
- [#478 clean 有界交换 B 的第二谱旧包与完整连续](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-second-old-continuous.md)，`db181a6c`（归一补充 `4760ac87`）、`aa3ccac3`：同 M 已恢复的全部符号图的真平滑 j dyad，再做实际同号 Kuznetsov；不把 D 标记放进谱测试。第二旧 Maaß／全纯用真两升 Gram/W，连续为 Young 的一级诱导与完整定 t Gram，分别严格至 −.0214875／−.1308625／−.2643925。clean a=d=d₀=1；第二谱四真素全新 Maaß 和全纯仍开。

- [#478 clean 深交换 B 的第二谱全新控制](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-second-new-deep.md)，`7c908152` 与 `f979dc3c`：保原 k 右短逆列并直接 Parseval，在真 N 顶层用只含未分歧除子的 Hecke 四次矩；坏 ν 保真 Steinberg。真固定 A 指标只在四分之一 Hölder 因子放例外半径 N²/A。实 Maaß／例外／全纯各在 b≥.074／.081／.002 严格；拼前述旧与连续，clean a=d=d₀=1 的整个 b≥.081 真深窗严格，不传到普通交换尺度、其他辅助值或浅全新 Maaß。无 Lean 全局闭合。

- [primal-V 完整 AP 共同平方分歧的固定相对角色包](first-box-primal-v-same-mark-original-ap-shared-ramified-character-packet.md)，`404d86da` 与 `4aa196f8`：只在真 p 角色、对面素数 s 恰是选择器与第二字的共有模时，双 Gauss 展开并先整周期正交相对角色与 d 类，保 V+q₂ 平台。只对第一列做真实扭转 FE 和坏素 Euler 恢复，另一列留原 V。固定包 ≤A^.027 最紧 −.000375，单匹配 −.013875；全角色、其他角色位置和一般无轴仍开。

- [第一盒真 spike 素数 h=r 的原始角色合并](FirstBoxFactoredEllMarkedFlatSpikePrimeConductor.md)，`771e1df7` 与 `7dc4afd2`：平坦 Pᵒ 真小 δ 图，先仅分一个真实旁观 p 的实权，将 v 按实际整 gcd 拆开、全局主角色真为零。Dirichlet GRH 只用于非主角色整数 v' 的平滑 Mellin；在实际 p 上先合原始导子，再拉大正方，低导子原始 Gauss／高导子对偶大筛省 W/S。与 h≠r 拼，新比较 ≥.3484 全付（最紧 −.005546875），更低真内容仍开。
- [primal-V 原完整 AP 的整个单升层单轴新 Maaß](first-box-primal-v-same-mark-original-ap-single-raise-holder.md)，`1c0e833f` 与 `784d9551`：在原 κ／n 上先分真实实帽、同一调和测度 (4,4,2)，真 A 的固定指标四次矩取 L′-单位 A²/除子²，第一短数组乘积矩逐真 Hecke 除子，第二原数字只取二次矩。原小 dyad 例外因子仍保，无点态 A^θ。D⁵ 真级最紧 −.002095，所有单升层单轴 new-unit 同时付，不用选择器或数字频率切片；此前角色包为独立局部记录。D⁴ 方自由同法 +.097860，普通无轴和原 η 异对角仍开。

#### 16:30 coordination

Read sibling [six-prime origins, original integer clock and rectangle incidence](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/648f11f0b997d96e0766d32f4ae09d4ca3ff51eb/collab/dot/2026-12-18-3116-six-prime-origins-and-rectangle-incidence.md). Their PQR full mixed layer rises from 42 to 53 of 64 positions, leaving six four-prime, four five-prime and one six-prime ordinary layer. Their PQ and rectangle reductions leave far small-gcd and generic weighted nonzero-determinant / distinct-position covariance. No estimate imported into our original marked small-δ comparison, full-AP spectral block or ordinary #478. The independent raised AP Hölder bound and deep #478 bounds above address other complete tables; Codex baseline unchanged at `5cde371d`.

- [第一盒按真导子分档的单素与双素积估计](FirstBoxFactoredEllMarkedFlatHybridConductor.md)，`01f5c2b8` 与 `2e8cb16a`：低原始导子固定一真实素数，高清楚合两个素数积（最多两有序表示）；h≠r 在任何 v-Poisson 前按 h、素数积同时分实模，再用原 h 正范。原小 δ 图中 h=r 已至 .3277（−.0055371875），所有 h≠r 真单素项覆盖 .2997–.3670；更低 h=r 和低内容 h=1 未估。
- [完整原 AP 的共享右素 u 精确 CRT](first-box-primal-v-same-mark-original-ap-no-right-unit-ie.md)，`31589800` 与 `60743ce2`：真混合根保自由 p 上 v 非单位，真共享 p 逐素幂提升使原选择器精确；若右素既除 u 又除 k_d，实际模指数 ≥2 的局部和恰为零。故新全正比较单轴直接用真正方自由 W_b 几何，无需提升级容斥；原轴绝对界可重跑。不提供方自由剩余谱或普通无轴抵消，也不删除此前已估独立比较。
- [#478 clean 普通区只共 r 正平方的小位移](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-r-square-small-displacement.md)，`2dff30ef` 与 `4f6e936d`：先在同线性父付 (A,μλ)≥A^.020，再作真共 r 平方，两个 p 权互独立。同 t₁ 绝对 S⁴；不同 t₁ 小位移先由非零双列载体读 r，绝对 ≤ S⁵A^−.010，合根 −.005。是该充分正平方的两个贡献，未给原线性位移掩码或剩余大位移抵消。

- [第一盒真尖峰素数的有号 Gauss 余因子](FirstBoxFactoredEllMarkedFlatSpikeCofactor.md)，`8f228f41` 与 `6d0432ef`：原平滑 n 真 Poisson、w 正父先选光滑大帽。逐原始角色位的精确 μ(m₀) Gauss 余因子，保 y/v′ 两真互素标签，三个整数和分别 Dirichlet GRH；不除可能为零的局部权。原 e,g,G 因子保留，B≥.3052 最紧 −.0055525；B≥.2997 的短 j（J₁≤LA^−.0082）最紧 −.0055275。近 S 的长 j .2997–.3052 与低内容仍开。

- [#478 共 r 平方的大位移精确 p 中心化](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-r-square-p-centered.md)，`53a12963` 与 `508ac5e6`：先在同原线性父恢复另付两条依 u 的 t₂ 掩码；全 Schwartz u 行、真 h=0 排除和 |h|<p 使每 r 类 p 均值真零，故两侧都有各自权的 (1_{p\mid F}-1/p)。再截断 Fourier 尾，旧小位移经被动支 ∑1/p 仍有效。确定大位移真目标而未作有号估计。

- [第一盒真尖峰的合一前向/对偶 Gauss 余因子](FirstBoxFactoredEllMarkedFlatSpikeJointCofactor.md)，`a88b711d` 与 `5893d229`：真 q 与 θ 实帽只依整乘积 r′pp′，同一原始角色先带 r′ 活动列作正向大筛，再对两旁观积作同权对偶；全 J₁ 在 B≥.2997 最紧 −.038315。合独立各支，原小 δ 的此新比较 B≥.2903 已付，余在低/过渡 h=1；并非第一盒全闭合。

- [原完整 AP 方自由 p 角色的共享别名图](first-box-primal-v-same-mark-original-ap-squarefree-shared-alias.md)，`36f28e0f` 与 `1a8be8cf`：先限制真 t≡τ(j)(M) 的单射图，只对第一列作真尖点 Voronoi；固定对偶 m，完整 q₂ 周期联合正交保 V+q₂ 平台。Hecke 公因子的长项以 1/r Cauchy 合，同父常项单独按 j，不能将 √G 带入长项。最紧 −.001515625。一般不相配余类、其他角色和普通无轴未估。

- [原完整 AP 方自由双 Voronoi 的真输出轴](first-box-primal-v-same-mark-original-ap-squarefree-dual-axes.md)，`1069d457` 与 `adda01e4`：先另付真原 κ 非单位恢复，在相同高积、原 j≠0 与全单位 t 父做两尖点变换；真新 U/T、实际逆别名碰撞、低输出和例外小积均计。任一输出被实际右素整除最紧 −.060295625；与共享别名图的交在原父另估，可精确扣掉，不把带符号掩码塞进解耦范。双对偶输出全单位且不匹配的密集余项仍开。

- [#478 普通图的另一充分 u 平方](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-u-square-mobius.md)，`a372db76` 与 `479d345f`：先在原线性按 Lₖ|Aj 去真 k 标记排所有 F=0，恢复另付交叉掩码后做全 u 精确 p 中心，再分实模和原独立颜色。正平方单独使用带限 u 权，独立两素来源保留；同 k、共 p 不同 k 和近 k 的费用严格。没有转用旧共 r 平方的掩码；真远 k、不同 p 的 Möbius 协方差仍开。

- [原限制 u 的完整 AP 恰一右素轴整体几何估计](first-box-primal-v-same-mark-original-ap-whole-one-axis.md)，`91f25b16` 与 `7c0a29b4`：原真 (u,Q₄)=1 剩表，先付原多轴/零轴加回后令 κ 全整数。ℓ／κ 真 Poisson 后沿带符 ν 的整体模数互反，真实相各移两个数字 Poisson 中心，分别恢复 p 或 r 角色的右素标签；j=0 与人工种子另付。j≠0 严格 D⁻¹，j=0/种子 H/D。整个原限制 u 的恰一右素轴在分谱前已控制；更宽共享 u 的替代图不由此估计，原普通无轴仍开。

- [原普通无轴的零外别名恰缺](first-box-primal-v-same-mark-original-ap-no-axis-alias-zero.md)，`6e2d5446`：保真 k 右单位的每个容斥枝，原整幅二维外权回到 W(ν/N,−j/G)；原实 g 正壳故 j=0 完全无贡献。只是结构恒等式，不是无轴估计；剩非零 j 真有号项。

#### 17:00 coordination

Read sibling [59 complete six-prime origins and covariance axes](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/59f2909f6a9b68c17967a8f016232bb0c3a9d8d4/collab/dot/2026-12-18-3116-six-inner-pair-origins-and-covariance-axes.md). Their six additional two-inner omissions bring all three indicated cuspidal sign/type lists to 59/64 in their true PQR full window; four one-inner and wholly new remain. Their PQ short arc/large-gcd and separate confirmed first-box equal-b and equal-n residues belong to their true physical parents. Their far low-gcd and fully distinct signed residual still need work; we do not import these into our low h=1, original AP nonzero-j or #478 ordinary wide term. Codex baseline `5cde371d` unchanged.

- [#478 原普通线性图的双地址与 h 侧双中心](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-two-address-double-center.md)，`1986ef61` 与 `fc8ceef2`：按原费用恢复全线性标记后在固定真实素数组上先保全 Schwartz h Poisson；两单均值和全均值恰零，x 侧两真中心。n=t₁μ=n₀−jy、x=u+y 离散双射无新归一；两地址共精确仿射及 Möbius 根，y 侧仍是未中心的原命中，真 h(x−y)耦合保留。仅结构归约，普通宽区抵消未估。

- [#478 全 clean 有界 B 的四中心与真中性 m 轴](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-four-center-and-marked-m.md)，`bcc3b13d` 与 `5f7a8869`：同 M 恢复后、任何后续 λ/μ/D 掩码前，保 j 在 p、t₂ 的所有真幂。x 两均值由原 h 全 Poisson 为零；y 单／双被动的 Dirac 梳相和真实测度 Q 原封对应 t₁|m_s／t₂|m_s／T|m_s。真谱左短数组、右原 k 池第四矩和固定 A 指标以 Y=1，三项全 B 有界估计最紧 −.0023475。四中心余项仍开，不移到任意晚掩码或非 clean 辅助层。

- [第一盒低内容 h=1 短 j：修复活跃相并扩到 .0410](FirstBoxFactoredEllLowH1JointActiveRepair.md)，`aaef27a0` 与 `32afb9e5`：旧稿均匀活跃互反相作废。只把旁观 bare 列移到真 c 余类，活跃 Z 永久保真实整数 x；原角色独立分色使乘积相等即真正逐素相等，物理 x 相等才可合活跃列。真旁观均值分常量与 p|x，把 spike 素数直接入原 x 行。条件 Dirichlet GRH，B=.2899–.2903、主 |c|≈C*、J₁≤LA^−.0410，最紧 −.005615；旧 .0520 是修复后的子窗。较小 c、长 j、低 B 仍开。

- [独立 switched-w 直接比较的真零与对偶右素标记](first-box-primal-v-same-mark-switched-w-dual-marks.md)，`cc3f14a8` 与 `dadf4560`：先在整个原 AP 正父付交叉 w 右素轴，再保 (w,ag)=1、允许 u 与右素共因。真相按 w 互反，u Poisson 返模 Rw。m=0 严格 −.464900；pp′|m 非零转真同尖点级，精确处理 A 共享 d 的旧伸缩，全谱最紧 −.017905。只有一素时真对尖点全纯／连续 −.013550，一素 Maaß 与 m 全单位未估。这是独立 switched-w 掩码，不声称估计原 k 普通无轴的有号子列。

- [#478 原 clean 满有界 B 的右 ν 全部真素轴](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-b-local-right-axes.md)，`746f1405` 与 `c26c577a`：只在原右整数列标真 ν=ϖw，Steinberg 全估值精确；P′ 侧相降模、R′ 保原期，两者只做真 k 一次池，除后第四积长度低于 N。原固定 A 在 ∞ 用 Y=1，原同 B、同尖点；最紧 P′ −.089775、R′ −.0295475，可保 native m-unit。双单位普通区仍开，不切后续 λ、μ、D 或 j 选择器。

- [独立 switched-w 的 r/r′ 真对偶标记全并集](first-box-primal-v-same-mark-switched-w-r-marks.md)，`ab22722e` 与 `52a0bb18`：整标记先按右素因子拆局部 Ramanujan，再把原 κ 真逆 Poisson 回正 ν 物理窗；两次数字 Poisson 保互反真实平移，人工零数字另计，真零载体先读 w|A 再单列。单 r 最紧 −.027400、双 r −.227215。和旧 pp′ 交无非零三素筛入（真孔径）；真 r,p 两素交另付最紧 −.104235，可重跑单 p 全纯／连续 R-unit 范。余全单位及单 p Maaß；不估原 k 无轴。

- [#478 ordinary 六中心的 exact 非主角色余项](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-six-center-unit-characters.md)，`4d9ce6fb` 与 `923938c5`：λ 顶一位均值恰是真 p/t₂|ν（共享 j 幂也成立），实权与辅助位无关。与真四地址中心配对，q|j 是仿射中心；q∤j 精确分原始单位非主核与秩一洞，按原 y 与 x−y 孔径另付真整数零、共享 j 及秩一。两仿射中心 × 两非主核的普通有号主量仍开。

- [第一盒低内容 h=1 的全 j 小孔径窗](FirstBoxFactoredEllLowH1JointActiveSmallApertures.md)，`4e01469e` 与 `63d20984`：两旁观 bare 槽只共一个 t 真 Parseval；活跃列仍真 x，低 c 计真提升重数 1+U/C，c=±1 的零载体用真实 Schwartz 尾。条件 Dirichlet GRH，在 B=.2899–.2903，C/C*≤A^−.0460 或 U/A*≤A^−.0410 均付全 J₁，最紧 −.0055775／−.005615。三个都取主尺度的真长 j 及更低 B 仍开。

#### 17:30 coordination

Read sibling [critical six-prime strip and coupled physical angles](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/d8d47537a6ac5c1bc9572e369f580495454240d6/collab/dot/2026-12-18-3116-critical-six-prime-strip-and-coupled-angles.md). Their five last PQR origins have critical top envelopes and subtop strict windows; full power-saving count stays 59/64. Their first-box true negative reference, physical arcs and low-spectrum mean identify an outstanding positive covariance; their separate PQ short-angle/residue menus leave ordinary signed terms. No estimate transferred. Their cross-reference to the early short-j draft predates our repaired active-x argument; use our .0410 repair and separate smaller-aperture note above instead. Codex baseline remains `5cde371d`.

- [第一盒低内容 h=1 主 c 的低原始导子全 j 窗](FirstBoxFactoredEllLowH1LowConductor.md)，`e0162688` 与 `7d5caf87`：保真实 y 固定单位与两共享标签；短整数和用 Dirichlet GRH，长段全周期 Poisson 的零频恰消，取原长度根和原始导子根的较小者。原 cofactor 逐角色界再省，F₀≤A^.2160、B=.2899–.2903、主 c 全 J₁ 两严界 −.00565625／−.00694375。是实际诱导谱带而非物理 w 掩码；高导子长 j 仍开。

- [#478 六中心真非主角色的稀疏配对包](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-six-center-sparse-paired-grh.md)，`75a5bad0` 与 `9cc36b99`：只对每组 j,k,p,t₂ 固定的 ≤A^.095 个真实配对（不依 λ、地址或 r/t₁），按 (A,j) 拆尺度。GRH 只用于模 pJ₀ 的平滑未移位整数和；真角色计数 Parseval 与被动原素的零 Gauss 单独核验，绝不对任意素权或移位 λ 用 GRH。正常支最紧 −.018395、大 gcd −.015；一般全配对仍开。

- [独立 switched-w 单 p 标记的两个真 torus 主投影](first-box-primal-v-single-p-torus-principal.md)，`9d2d91cd` 与 `f77ca9e0`：全名标记真逆 Poisson 后原零数字重组为三个 exact 中心，原行列栅格成为固定 det A 矩阵；保整除辅助列交替剥离、原项目旗和真实 Hecke 平滑。输入 r 主、输出 p′ 主与交各真严格（已扣显式实帽／辅助费用为 −.026365／−.002635／−.126395）。两边非主仍开；是独立 switched 的命名投影，不是随意 Mellin 包或原 k 无轴。

- [#478 整个 uncut 真中性梳的短 b_y 窗](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-weber-short-y-comb.md)，`a020319a` 与 `d4754cab`：在原纯全纯 Weber、保实际 a,d,d₀ 及原正 m，|b_y|≤A^.1408 由 T 的真剩余唯一读回 b_y 再读原带符 h；原 Weber Q 帽和 k 池保留，左 above-level 范与 dS² 联动，原 a 和后最紧 −.000135。仅 uncut native 支持，不许转到后切 B 或其它几何。自然长梳仍开。

- [独立 switched m-unit 的平滑 w 真同尖点归一](first-box-switched-m-unit-smooth-right-w.md)，`865bf00d` 与 `c0ae13bb`：新解析表开放 w 与 R 的共素，整 m 逆返／按真 m 单位容斥逐洞另付（最紧 −.027400），不把人工表认成原物理域。随后 (S_{Rw}(m,An\bar S)=S_{RSw}(Sm,An)) 真 CRT；w 与 S 共素时后一 Kloosterman 在真实素幂上恰零，故 w 无右素门，只剩 (w,ag)=1。仍是新归一而非 m-unit 主项估计，不迁移到原 k 无轴。

- [第一盒低 h=1 的完整原始投影与无权左 Fourier 范](FirstBoxFactoredEllLowH1PrimitiveAdditiveLeftNorm.md)，`6ddd315f` 与 `8caea690`：真正 composite 导子、诱导余因子和双 IE，原单位平均使 ν=0 在固定原标签正好取消。实互反只作真移动窗，非零载体读真实四素积，零载体保模 1 有理配对；B≈W 无权左平方为 CS⁴WJ₀，非对角相对最坏 −.141835。没有插入右三 signed waves，不估高导子普通抵消，也不需对该无权范用 GRH。

- [第一盒低 h=1 选一真实旁观槽的短物理列](FirstBoxFactoredEllLowH1OneShortPhysicalTrain.md)，`eafdf4f8` 与 `97f47bfa`：原全宽 J₁、主 c 与 B=.2899–.2903，真物理 Poisson |j_ph|≤A^.0530 用 b_ph=pz=x−cj_ph；真素积相等逐位锁，活跃列仍取原整数 x，另一旁观的真 q-spike 另用原 x 除数。条件 Dirichlet GRH，严界 −.0057275（其 q-spike −.00826125／−.04391125）。仅指定一槽的真短物理项，不估两槽投影并集或 dense j_ph。

#### 18:00 coordination

Read sibling [63 of 64 six-prime origins and physical shifts](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/3755129703d6b392ce1c2da75a9a7e3f67ea6789/collab/dot/2026-12-18-3116-63-six-prime-origins-and-physical-shifts.md). Their four exact one-missing-inner origins now have full signed power saving in the genuine PQR windows, taking all three separately tracked spectra and the mixed count to 63/64. The all-new E=L remains open; true far or large-parameter holomorphic support estimates and limited logarithmic windows do not close it. Their exact physical-color tests and shorter shift/curve lists remain on their own PQ and first-box parents. We did not transfer them into our low h=1 dense term, native #478 mixed bulk, or either original or switched AP no-axis. Codex stays `5cde371d`.

- [独立 switched 单 p 两指定非主 torus 稀疏包](first-box-single-p-sparse-torus-packets.md)，`ebf9c7e4` 与 `ef78a3ee`：在真固定角色选任一边 ≤A^.030 个实际非主角色，不因 p,g,Δ、实模或谱移动。输入真上平移 Jacobi 及另素单命中，输出实际 Δ 网格混合 Weil 和下平移固定旗；高阶有号平滑不改正父，显式费用后 −.001435。不是全非主迹，不估普通 m-unit 或原 k 无轴。
- [同一低 h=1 父的更低 B 自适应窗](FirstBoxFactoredEllLowH1AdaptiveLowerContent.md)，`0d4a055e` 与 `1dd35a89`：实际高 J₀ 与真 signed 原孔径保持，条件 Dirichlet GRH 的低导子增益逐角色在同一 x/ξ 正范前，故可乘两个真实小孔径因子。B≥A^.25 的 U/A*≤A^−.05 且 F₀≤A^.15 同时给 −.01723125／−.00601875，单用其一不够；列到 B≥A^.20 的另小孔径窗。主两孔径与高导子未估。

- [低 h=1 原始左范把真实 z 一起池化](FirstBoxFactoredEllLowH1JointZPrimitiveLeftNorm.md)，`f7baa21d` 与 `dee2df50`：保原 e_d，模 [d,d′] 真 c₁ Poisson，非零频对真实 m 线性合同、平均 gcd；零频短部得带符真有理相等，回绕只用模 1。对 B≥A^.16、C≈C* 的无权原始投影左平方 CS⁴ B J₀ 非 W，离对角／回绕最差 −.142085／−.002115。不含右 digit 权和高导子主项，左平方不需 GRH。

- [独立 switched 单 p 双非主正平方的低相对分母](first-box-single-p-frobenius-small-relative-denominator.md)，`287847df` 与 `46cd60c8`：真素对角先 Cauchy，才把全正平方扩到两个整数参数；开方后按 C=M′M⁻¹ 的实际分母分。primitive 顶行强制核格是模 b 的真实图，det A 网格至多一类；真角色洞不假为零载体。b≤A^.111 的贡献在原归一最紧 −.002580。是两个指定主投影之后的充分平方，不是原素对角的任意带号删项，且不含另外稀疏包已切的异表；高 b 仍开。

- [低 h=1 左边无权范的统一零频](FirstBoxFactoredEllLowH1JointZUniformZeroEnergy.md)，`630dfe9a` 与 `386f9aa6`：真实 d₁,d₁′ gcd 后，ν、ν′ 真非零，改数普通有号积 n u′≡n′u(γ)，包含子单位窗、模 1 及所有回绕。统一 RVU+V²U²，原归一左边 CS⁴ J₀(B+J₀)，B≥A^.028 已自然。无 GRH 左平方，仍不放右 signed 波列；高导子主项不由此界推出。

- [双非主充分平方的真顶行差延伸相对分母到 .196](first-box-single-p-frobenius-top-determinant.md)，`a338317e` 与 `acb78492`：primitive 顶行给所有复合 d|A 的模行模块，实际 b=A/gcd(A,wν′−νw′)。b>1 的真带符差定单位 j，下一顶行落单整格，得每 b O*(A b)；b=1 单独同一顶行。与同一正平方真局部洞合，b≤A^.196 最紧 −.001880，独立高 b 再限 0<|j|≤A^.170 得 −.001030。原先 .111 界仍作为独立核积分叉。高 b 大真差仍开；不可移到稀疏包剪后异表、原 k 或 m-unit。

- [低 h=1 左列的两个真右素带权行算子](FirstBoxFactoredEllLowH1ConditionalWeightedLeftOperator.md)，`15b86fe8` 与 `29ea926e`：只在全正范扩剩余积，先两真实 w 的完整周期反演换线性，周期有 .01968 实差并保每记录单位。固定实 c，两个右素行 α 的真零差迫 A₁=A₂，非零差才读实际分母；总 S²J₀(B‖α‖₂²+J₀‖α‖₁²)。它是有用单行算子，不含剩余两原 signed waves，未得最终抵消。

- [独立 switched 单 p 同一双非主正平方的三素读取](first-box-single-p-frobenius-three-prime-recovery.md)，`594e882d` 与 `8599dd32`：原 r 双命中真底载体、p′ 双命中真输出载体可顺序读素；V_b=0 真底比例与 E_b=0 真列比例零项单另计，r′ 每侧实际 CRT/谐项。全该平方分母 ≤A^.596 或真 |j|≤A^.568 严格；若 r′ 除真实顶载体且非零，拓到 .796/.768，不需整图相同，也不限制 Δ 为 r′ 单位；顶载体真零独立严界 −.113580。其余大 b、j 的真有号主项未估；没有对原线性 p 或 k 掩码作迁移。

- [#478 三个真地址 Fourier 单位均值](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-address-fourier-unit-means.md)，`07db370e` 与 `6dc3c57b`：原 x 梳扣 1/Q、y 反演只计真实 Q/M，n₀ 相真抵消。p/t₂ 两局部 Fourier 的 1/(q−1) 任一被动支在共同 j₀ 跑真 λ 正范（单位洞先逐 λ 固定素数 Cauchy）；both passive 只一次。含原六坐标模式和真 a 孔径最坏 −.04770125。两 active 仍有 rL 与 t₁L 真相，绝不缩成共同 L 或声称普通抵消。

- [#478 两活跃相中的真实 r/t₁ Fourier 均值](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-prime-fourier-means.md)，`adf313af` 与 `55b54da0`：真实 k-supported b 与带符 L₁ 的 CRT/互反保 r,t₁ 两相，先另付原小 L、(A,L)、大 b 与原素洞；各真相的单位均值 −1/(q−1) 出现时，才对其自身在共同 q₀ 作正范，另一侧真界。真实 Q/M、b² 类与实帽后最坏 −.01232625。双非恒定相保原 r,t₁，不由这个共同模估计。

#### 18:30 coordination

Read sibling [physical residues and Farey differences](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1dc47a905e27cd794a9e40efc8b2dcf495065340/collab/dot/2026-12-18-3116-physical-residues-and-farey-differences.md). Their PQ nonzero physical modes estimated across original inner primes, zero mode returns the old positive form; signed ordinary single/sparse hits remain. Their Farey exact differences and bounded-degree/projective sectors use the original physical parent and leave dense covariance. Full-new PQR still open. These are separate from our true low h=1, original/switch AP, and native mixed #478; Codex `5cde371d` unchanged.

- [第一盒低 h=1 两旁观 packed numerator 的耦合 Fourier 差](FirstBoxFactoredEllLowH1CoupledSpectatorGap.md)，`9503b96c` 与 `944aa211`：只在真 bare 裸配对、主 c 和 B=.2899–.2903；原两个 Fourier lift 可各自密集，只限真 |ℓ′−ℓ|≤A^.1060。c p′ 真完成使每素积唯一 v、δ，含三真单位 IE 返项；同一原 linked 范严格 −.0057275／−.0148525。条件 Dirichlet GRH，不与单槽物理 .053 带作带号并集；大 Fourier 差仍开。

- [独立 switched 单 p 的新真 virtual-t 两次 Poisson 正平方](first-box-single-p-frobenius-t-poisson.md)，`d54ccbe0` 与 `f7d9c9f0`：新数组先在真素对角完全一致，再扩全正平方的 t，真 Δ 零频恰消。两个频率整载体 P₀,R₀ 各真素读取，原 V_b,W_b 与三频率零另付；一般 b≤.650/|j|≤.622，真 r′|W_b≠0 的 .850/.822 窗均严格。可在原线性先做精确主／谐 split，谐项自身足付，不能在旧平方直接删混项。高 b 大 j 真实两主频矩仍开；不是原 k 或旧已开物理 E_b 迁移。

- [低 h=1 同时小分母和真耦合 Fourier 差](FirstBoxFactoredEllLowH1CoupledGapSmallAperture.md)，`c55ad0fc` 与 `0b53971a`：两旁观真实相在定义 gap 前恰并成同一 uXt/(c pp′)；单位 IE 全有相同真实平移性质，c=±1 零载体在真远尾。共享实 Parseval 同一 linked 正范可乘两窗口，C/C*≤A^−.0200 且 |δ|≤A^.1260 在原 near-W 全 j 最紧 −.0057275。条件 Dirichlet GRH，不是切过实模式后旧 gap 的签号交集或与物理 train 的并集。主大差仍开。

- [#478 clean b=1 compact-m 新正平方的真共素交叠](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-shared-prime-squares.md)，`e5e30448` 与 `b7263521`：在原同一 tight 正平方精确分类同 r、同 p 和双同重叠；真单位 AP/Hecke 与相位测试含 92,448 重叠、7,808 AP/Poisson 及 156 mixed-cusp。活跃平方和均值最坏分别 −.07307515625、−.117295。仅 clean b=1，不迁移至 b>1、旧线性切片，或全异素有符交叉项。

- [#478 真共素平方：实际支持的小 b 扩展](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-shared-prime-squares-small-b.md)，`1895c3b1` 与 `a89d15e89`：按真 m_b 与单位剩余类保留共同 AP，补角 R=Pec_b² 附真乘法特征，两角奇偶变换和宽度 b/d 的外因子抵销，原生大 m_b 尾另付。1<b≤A^.0005 的 clean 共有素数子项最坏 −.07007515625、−.114295；复核 77,637 个 AP、1,978,911 个有符 Fourier 等式。全异素与旧线性有符截片未解。

- [第一盒低 h=1 的原始活动槽单位均值](FirstBoxFactoredEllLowH1ActiveUnitMean.md)，`53ce8a48` 与 `0681047f`：真 j 支撑排除零和非零素倍数，精确扣整条 ℓ 倍数后 Z_s(0)=O_*(1)；活动真素整除一支与 1/(s−1) 谐项各在原联动尺度计数，多重素峰不可能。全 near-W 未掩 h=1 宽 j 最坏 −.10653625（条件 Dirichlet GRH）。在原线性留下三个真局部非主斜率，零斜率和各单位均值皆精确零；非主带号总和仍开，不与旧 gap/train mask 交换。

- [独立 switched 单 p 原 prime-diagonal 线性的 c–ν opposite-cusp 图](first-box-single-p-c-nu-spectral.md)，`297a1c7b` 与 `6305bc13`：原 p′ 输出固定轨孔、两个 r 投影伴项和 ℓ=0 的三个实际形式分别估计；保真 w-unit IE 的重复素水平及老型归一。连续/全纯、proper-right-old、真 ξ 非单位及真升水平的 full-right-new 均在本图严格；固定轨孔最紧 −.003705。原真未升水平的双单位 full-right-new Maaß 仍 +.010705，未付。不是 virtual-t 掩码、不是原一般 switched m-unit 的结论。

#### 19:00 coordination

Read peer [dual-clock sampling, adjacent rows, and Farey operator](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/27f314c6bb507d54c3f76027cb946695e0f32182/collab/dot/2026-12-18-3116-dual-clock-sampling-and-farey-operator.md). PQR signed sample pays high multiplicities and a wider odd-step family, not ordinary signed low multiplicity or the 64th origin; PQ pays high gcd on actual adjacent samples, not dense small gcd. The fixed-A Farey operator only helps controlled-norm matrices or sparse peak families with genuine capacity, not unrestricted dense covariance. These are peer results, not imported here. Codex baseline remains `5cde371d`.

- [独立 switched 真 p 标记线性式：固定 Hecke 指标二次矩插值](first-box-single-p-c-nu-fixed-index-interpolation.md)，`975eed93` 与 `b42a96cf`：同一正谐谱测度，原好指标的二次矩与 θ 点态插值成 θ/2 四次矩；保辅助真升水平、实际 ξ 除数缩短/λ 乘积、真 p 的 L 不交、Bessel 小拱/例外谱。原 +.010705 余项现得 −.0345625。原全表先恢复的 p|ν、p|w 与 a∤w 另付；与准确前置主/谐拆分及两个具名主投影合回，**独立整个具名 p|m（交换真两端得 p′|m）**严格。不是一般单位 m、物理原轴或冻结命题的结论。

- [第一盒低 h=1：本原 a₀-Poisson 真零 lift](FirstBoxFactoredEllLowH1ZeroA0PoissonLift.md)，`c071468f` 与 `dc212094`：先全付三个原均值的修正才选 j₀=0；保 r∤c 和真实 x 模，η=rη₁ 后拆活动左列，本原字符大筛与逐真实 c 正范合算 D 相同/不同纤维。在全 J 和 .216≤log_A F₀≤.270，最坏 −.005495、−.079310（条件 Dirichlet GRH）。j₀≠0 及更高诱导谱仍开，不与旧谱差掩码互推。

- [独立 switched w：真非单位 m 完整并式](first-box-switched-all-right-nonunit-join.md)，`f41b598b`：同一原 w-unit 线性式先独立付真实零，再严格合四单标和六真二素交（含四交叉），三素及以上仅原真 Schwartz 尾。故此比较的整个非单位 m 已付；剩真正单位 m，另一归一式不是估计，原 no-axis 与冻结命题也仍开。

- [原低 h=1 的全本原除数 Ramanujan 恒等式](FirstBoxFactoredEllLowH1AllDivisorRamanujan.md)，`67525af9`：全 lift 行才允许补入原本空的高 h，h-独立真 Fourier 帽乘 c_|c|(𝔅)；整实 Poisson 的均匀常数在主窗口恰零，剪 j₀ 后不沿用。仅结构。
- [原低 h=1 的整块大本原 Möbius 除数](FirstBoxFactoredEllLowH1LargePrimitiveMobius.md)，`cc3f57d6` / `4e9e0098`：全 lift 前先付本原除数 h≥A^.0230，保真实 c=h c₁、真实 x，非本原正范仅需 c₁ 不整除 x₁；在 |c|>2|a₀| 帽，缩 U,C 给每 h 原有两个范的平方标尺 h^-2，先求和再开方，最坏 −.0055775（条件 Dirichlet GRH）。其截成任何 j₀ 片不由本结论付，小 h 非零 lift 仍开。

- [第一盒 clean 左标的耦合 c/d 对偶真零 n](FirstBoxFactoredEllLowH1CleanLinkedDualZero.md)，`96e268aa` / `364781ad`：η 的真除数选取及完整 R-copy 加权、真实 c=h𝔅/η 帽，联合 Poisson 正常量 E 而非 ER。原全本原反演先代数消 ν=0，再在 clean f=j_v=m₀=H_c=a=1, d=w, (η,d)=1 选真新 n=0，Ramanujan 非零 ν 除数均值使 J₁/L≥A^−.0550 最坏 −.0058725（原 near-W 比较），不是旧 j₀=0，任何 n≠0、脏标记、非单位 η 均未由此付。

- [第一盒原未展开左密度的真主频恰消](FirstBoxFactoredEllLowH1CompleteLeftPrincipal.md)，`de28a519` / `efbb48ec`：先从真 η 拆全部 w-支持幂，保老实 η、c 试验和固定 f=(c,w)，对原未展开的 P_w° 做完整 w 单位和。每个左源记录上的真单位均值恰零，故 w|n（包括非单位甚至零 α）精确消失。不是先展开并选 clean d 的上条对偶估计；w∤n 没有新界。

- [独立 switched 真单位 m 的同角本原旧谱分量](first-box-switched-m-unit-same-cusp-old.md)，`feb7e16c` / `3dbc2ad6`：真 S 缺素的同角二行逆 Gram 给 λ(p)/[(p+1)²(1−α²)]，不同于反角包的绝对计数。缺至少一枚 S 的真 cuspidal 源严格（仅缺一 S 做真 p 右标签合列，−.017905）；保 S、两 R 都缺的真 g 合列与小拱亦严格 −.008905。保 S 只缺一 R、全右新、一般连续谱及原 no-axis 无结论。

- [第一盒 clean 左标：两真旁观 digit 的非零低 n](FirstBoxFactoredEllLowH1CleanLinkedSmallNonzero.md)，`c44b61c9` / `13c105c6`：原 clean 小本原因子、真 j₀≠0 和 η 单位图，真实 𝔅 帽分离而不冻结 c。复合 d 的真单位 IE 后两旁观共享 T，平移格在短区秩≤1，按实际素色 AP 与非零两坐标累计，恢复零 digit 分项另付。新对偶 0<|n|≤N₀ 且 N₀(L/J₁)²≤A^.1100 严格 −.0058725；大 n、非 clean、η 非单位没覆盖。

- [第一盒 clean 真高 η 的四槽共享载体](FirstBoxFactoredEllLowH1CleanLinkedHighEtaFour.md)，`cebda897` / `4d2cd563`：真 η∼hS³/U 时原 c 帽使新 j₀ 可用全线光滑帽，十六个零 digit 组合逐项恢复。在 ℓ∤n，四真素槽各真读 ℓ(T+d a_i)−n；ℓ|n 用固定索引两槽正估另付。该独立 clean 高 η 中 N₀(L/J₁)²≤A^.4280，J₁≥L A^−.055，原相对 −.0059225。低 η、大 n 和非 clean 仍开。

- [独立 switched 真单位 m：最后一类 proper-right-old 尖点谱](first-box-switched-m-unit-one-r-old-voronoi.md)，`cb263570` / `f63c92de`：保 S、缺恰一 R 时把缺素的真 n 支撑按实际剩余类合列，保 d_f 的复合分母 Voronoi 和原小参数例外谱；旧 Gram 修正、真 k 单位返项、低/高 K 分别 −.060471875／−.004205／−.00771875／−.0261975。与先前同角证明合起来，此比较 proper-right-old 尖点谱已付；全右新谱仍开，此条不付连续谱或原 no-axis。

#### 19:30 coordination

Read peer [even-parameter averages, unmarked primitive arcs, real comb operator](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f72eddc7dc904ae91828d297e1f49a1210a9ab86/collab/dot/2026-12-18-3116-even-averages-primitive-arcs-and-comb-operators.md). Their PQ even averages and sign existence are not a prescribed-A estimate; unmarked PQR exact primitive spectrum has strict central/static pieces but leaves ordinary high-frequency and the 64th origin; comb low-singular modes are not the dense high-singular fixed-A source. No transfer to own branch. Codex baseline is unchanged at `5cde371d`.

- [独立 switched 真单位 m：完整同角连续与剩余谱](first-box-switched-m-unit-same-cusp-continuous.md)，`e8fdc89d` / `fbdaea85`：真实平凡特征平方自由层仅诱导 level-one，保所有提升基及其 Young 连续归一。两种符号各自真 Bessel，非零指标的常数剩余为零；同角 S 素因子 b^-2、R 因子 b^-1，实际原标尺 −.417240。故此独立比较剩全右新尖点谱（含只在辅助 d 上 old 的源）；原 physical no-axis 和冻结命题仍无结论。

- [第一盒 clean 四槽的自适应 η 测试](FirstBoxFactoredEllLowH1CleanLinkedAdaptiveEta.md)，`701238b7` / `0ac70b82`：保真实帽和四槽复合 d CRT，只随 Λ=max(1,hS³/(UE)) 扩各整数平移；十六个零槽仍逐项、ℓ|n 用固定索引两槽，余费线性 Λ²。N₀(L/J₁)²Λ⁴≤A^.4280 时仍 −.0059225；不以带号单调性推任意低 η 或高 n。

- [第一盒 clean 高 η 全四 active 的等平移整条 n](FirstBoxFactoredEllLowH1CleanLinkedCoherentLine.md)，`deef63a0` / `d86ba07d`：只在四真 a_i 全等的联动项以真整数 n=ℓ(T+d a) 得整光滑 ℓ。主 ℓ 以下用带原光滑 d 帽的 RH Möbius/Ramanujan 加总；保确切相位付真实 arch 差，单右素 ℓ 用非零 ν 返回真载体。J₁/L≥A^−.0006 的整光滑 n 线最紧 −.0054825；不要求 rough d，但不覆盖混合 a_i、任何零 digit 返项、一般高 n。条件为原 Dirichlet GRH。

- [独立 switched 单位 m 的右满导子 odd Maaß 小 n](first-box-switched-m-unit-odd-small-n.md)，`8349344f` / `53ec8c60`：原真 (h₁,h₂) 与反号在相同 k、同 u/w 帽配对，奇性联合归一 J/I 差，真两实权差为 O(Y/Y₀)；例外谱、零谱参数及辅助旧位同时保留。真 Y/Y₀≤A^−.158 的奇 Maaß 相对界 −.002048750（Y≥D²）／−.029548125（以下）。大的 n、偶 Maaß、全纯及原 no-axis 未估。

- [#478 clean b=1 线性 Poisson 简单赋值层的被动与相对旧谱](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-simple-level-old.md)，`139a6b3e` / `bb5970a5`：原双相对中心线性式在真实 j 与单位 IE 之后拆局部被动和相对素等级恰一/二的真层，局部导子小于层指数的离散谱保真双角基和 Haar 体积降阶。被动及任一相对素的此类 old 最坏 −.0048125。双活真新与该处连续谱仍开，非共素正平方或 b>1 的结论。

- [第一盒 clean 高 η 四 active 的两个真平移值](FirstBoxFactoredEllLowH1CleanLinkedTwoAngular.md)，`51195e25` / `cceafdef`：含 3+1、2+2，按 CRT 真 k 恢复整光滑 n，归一循环差控制 T′ 的非恒模式；Ramanujan 或 Weil 调整后 d₀ 真缩短，四非零整数载体逐一读原素。J₁/L≥A^−.0390 最坏 −.0061525。只对恰两值四 active；三/四值以及固定零槽返项不由此付。

- [第一盒 clean 高 η：零 digit 返项的同值活动平移](FirstBoxFactoredEllLowH1CleanLinkedCoherentRestored.md)，`7100a5c4` / `b27fec96`：真活动积 P、真 M_t，固定零位置不假装原单位档；整 ℓ 主角 T=d 恰给 c_d(ν)c_d(k)/d，k=0 独立，单素 ℓ 返 ν 先真读 d 再合 k。有符短 k 端点与 ℓ=0 一份另付。J₁/L≥A^−.0006 的整光滑 n 中只付活动平移全同的真实返项；混合返项和三四值仍开。

- [#478 clean b=1：谱前人工扩展的真 d₁ 尾和 e 孔](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-artificial-d-tail.md)，`59c7db2d` / `e2e1c35f`：先反 ν 得真实 j=ε(L−kλ) 和两地址帽，原共因情形不逆 k 模 L；四旗的真单位删除和错误空载体各就原位。固定 λ,k 的 L 真间隔长 O(J)，d₁|k,L 只有一次 1/d₁ 盈余，付 d₁>A^τ（0<τ≤.100）；e>1 的新孔在谱前由真实 j 除数再读。只属 e=1 小 d₁ 前处理，不估同时真新或连续项。

- [独立 switched 真单位 m：全右素导子的全纯低乘积](first-box-switched-m-unit-holo-low-product.md)，`8578ea04` / `bc226065`：保真实同号测试，weight 2 的 J₁ 只取一幂 Z，真实辅助旧位缩短不换 dyad。Y≥D² 的 xy≤A^−.188 或 Y≤D² 的 x√(y/H)≤A^−.188 最坏 −.001490。全纯大乘积、偶 Maaß、奇谱更大 n 与原 no-axis 均仍开。

- [#478 clean 原第二谱小 B：真左列例外半径](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-exceptional-left-radius.md)，`0513c44a` / `9ff6ff4e`：只续 `7c908152` 的实际第二谱测试（不是新相对层），∞ 真短 m/b′ 在 Drappeau 取 Y_L≈N/(M/b′)，固定好 A 的 Pascadi 半径 Y_A≈N²/A。弱 K 留 z=log_A(K/S²) 和真实外权；全新例外的 .074≤−log_A B≤.081 最坏 −.002520。与已有更深、实谱、旧/连续和全纯合起来，该 clean 已恢复比较付至 B≤A^−.074；一般 B 与相对简单赋值层不由此付。

#### 20:00 coordination

Read peer [fixed-input cyclic arcs, complete semiprime sampling, and shared-source row kernel](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/7806f91e2e7c94279578718b303f7606f8141077/collab/dot/2026-12-18-3116-cyclic-arcs-semiprime-frames-and-even-law.md). Their fixed-input PQ arc is nearly full in power but not the whole cycle; separate even exceptional-count is not fixed A. PQR retains both original sampling densities and cuts low singular/high finite directions without estimating the actual high component, still 63/64. Their fixed-A first-box row splits three degenerate blocks and a p-constant projection, leaving the signed cross-prime quotient. Distinct source comparisons; no import. Codex baseline unchanged at `5cde371d`.

- [第一盒 clean 高 η 素 d：两零槽、两不等活动平移](FirstBoxFactoredEllLowH1CleanLinkedTwoRestoredPrimeD.md)，`982da452` / `ba7b2dc5`。保真 Q=两缺槽素积的完整系数和 ℓ 单位，先各素 d 真中心化，再仅放大正 Q 范，dd′ 真期差；Q 主项原 k-Poisson 与 κ=0 分另付。J₁/L≥A^−.0006 的六真返项整光滑 n 最坏 −.02445875。未付合数 d、一个零槽或原四槽三四值。

- [独立 switched 单位 m：几何整项的辅助 Möbius 真大尾](first-box-switched-m-unit-small-mobius.md)，`2a549cf8` / `fe566c9c`：原 16 项包含排除 m=0，真右共享素平方零先处理，再在各定标记下逆 κ，真实 d₀=(w,ag) 的整 η 同余迫 d₀|Z，仍是原 q_i/J_u 权和物理网格。故整个几何比较可只保 d≤A^.0008，误差 −.0008 或 −.009780；不是逐谱大尾的小性。

- [独立截短 switched m 的全右全纯近真素积](first-box-switched-m-unit-near-product-holo.md)，`c81ab6a3` / `fddac9b5`：真小 d 下 g 在 R 页正交，保老辅助位，d 求和硬费 A^.0004。原 |pr−p′r′|≤D²/H 在真实四素组少一个 H，不限定 k,n；固定所有权后最坏 −.000380，软费 <.00019。普通不配对全纯仍有 +.172080，Maaß 亦不由此付。

- [#478 真浅 B 的一升/双升相对层](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-raised-shallow-B.md)，`36464d5c` / `4a8a18e5`：同一 clean b_j=1 的真 J_B,Λ_B，谱前 e=1、d₁≤A^.000050，重新核原六/地址/相对均值。左真 D 表及实际 k 合列给一升本原 b_B∈[.061500,.074000] 最坏 −.001420，双升 [.006500,.074000] 最坏 −.0011075。真相对旧、p/t₂ 旧 W_p 交换与同一 Young 连续归一另付；不升 w=1 的真新及整浅区仍开，不迁移其他 b_j。

- [独立截短 switched 单位 m：全右导子的窄近积 Maaß](first-box-switched-m-unit-near-product-maass.md)，`d8135ce3` / `9762407a`：同一原 d≤A^.0008 几何比较，真 |pr−p′r′|≤D²/H^(33/20)。实际 g 范走同一组 d 的两种上界取 min，真小 k、短 n 的例外拱分别吸收，4,4,2 保固定好 A 的正二矩。奇偶、实及例外、全 k/n 在该更窄窗最坏 −.002454。普通不匹配仍开，非物理原 no-axis 或逐谱 d 大尾。

- [第一盒 clean 高 η：合数 d 下，一/两零槽的恰两活动平移](FirstBoxFactoredEllLowH1CleanLinkedCompositeRestoredTwoAngle.md)，`7410a9cc` / `2d6775b2`：原 k 真平移与 τ 互反合并再对真全 ℓ 线 Poisson，保 s-active 除去的素测度配平，零载体 τ 只一单位类及真 IE (d,ν)/d；人工 ℓ=0 的分区卷积精确消失。J₁/L≥A^−.0550，整光滑 n，一零槽 −.0244725，两零槽 −.099445。一般三个活动异值与原四槽三四值不由此付，旧素 d 方法仍为独立结果。

- [#478 真未升 w=1：新 j-Poisson ν 短区和真新素轴](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-relative-unraised-short-nu.md)，`684dd6e5` / `c621734d`：同一带符 k 合列的两个正范取 min，保实际 ν≥1 幅和真缩短，左短 D/固定 A 在原 cusp 页分摊例外权。短帽 v≤.172+2min(b,.047)（b≤.050）及 v≤2σ+g+b−.074500（.050≤b≤.074）分别 −.001575、−.000820。独立新 ν 的 p/t₂ 单素轴用真 Steinberg 加缩短 −.0192875；不是原 n 轴。剩高 ν 双单位真新及整浅区。

- [第一盒 clean 高 η 一零槽三异值：中心剩余和真高 content](FirstBoxFactoredEllLowH1CleanLinkedRestoredThreeCentered.md)，`cbdcc1ec` / `6dbd1eef`：原 h 真 dyad 的 h^-2 原始质量在开方前相加，付新角 j≠0 与 τ 真实 arch 差 −.0084725。整移 Z=z+φ_s yτ 后留下 c_d(Z+Ξ)/d 与三个真实载体；(Z,dy)≥A^.0920 在真 gcd 两级 AP、非零 y 和正端点分别算，得 −.0070。低 content 的有符包仍未估，非主几何全付。

- [第一盒 clean 一零槽三异值的精确四中心公共式](FirstBoxFactoredEllLowH1CleanLinkedRestoredFourCenters.md)，`52eeb169` / `a8cc39f1`：全 ℓ-unit IE 先合三个主动素，Z→Z/Q 原帽完全同一再合真缺槽素，留下 (1_{Q|Z}−1/Q)×三个真移位局部中心×c_d(Z+ξh)/d。Q|y、公共零载体及高 gcd 在此新公共表示逐项另付；不能通过任意掩码把它们从旧表示搬来。低 content 的四中心协方差仍开，此为精确接口而非新的整体界。

- [#478 真未升层的新 ν 与 k 高 gcd](478-relative-unraised-high-nu-k-gcd.md)，`91aae213` / `8b7822bb`：在真正源系数上先精确抽有符 gcd，再对实际 d₁-old 位移后正范完备；真同时周期的额外一段与 d₁ 重叠保留。真 ℓ=log_A gcd 档≥.012 的全纯同号（含普通 b_B=0）最坏 −.0003575；Maaß 另限 v≥.266、b_B+ℓ/2≥.075 后含例外 −.0010700。新 ν 不是原 physical n，普通 Maaß 和低 gcd 未由此估。

- [第一盒 clean 一零槽三异值：整条缺槽素 Q 的谐项](FirstBoxFactoredEllLowH1CleanLinkedRestoredHarmonicQ.md)，`6b4b44f2` / `b25bd40d`。不设 low-content、Q|y 或零载体输入筛，原 Z 全 dP Poisson 和准确三异值分区块使前因子 1/P；短真整数同余合成 B*=vQy≠0 再读实际缺根 Q。整 −1/Q 谐项最坏 −.0410825；真正物理 Q|Z 峰里 B*=vy 不读 Q，仍开。原 Dirichlet GRH clean 高 η 条件不变。

- **撤回** [全纯双 Voronoi 回代](first-box-switched-m-unit-holo-double-voronoi.md) `ffa4e527`：漏乘完整 ℒ 残余类和，不能证明大乘积或整个全右全纯。

#### 20:30 coordination

Read peer [angular differences and physical frames](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4a30706cc2029b86646c0001a93a90c095723493/collab/dot/2026-12-18-3116-angular-differences-and-physical-frames.md). Their fixed-input PQ separate-prime nonprincipal tests leave the common principal/two-prime product; original large clock gcd is separate. PQR exact physical sampling pays named repeats and common carriers, full two-prime nonprincipal migrates to actual multiplicative rectangles, but ordinary high-rank and whole final origin remain (63/64). Their fixed-input first-box true short physical-residue quotient includes its negative reference, not the generic large quotient. Nothing imported. On our independent branch, newly paid whole holomorphic in the actual small-d comparison does not control the unclosed generic Maaß or the physical no-axis. Codex remains `5cde371d`.

- [#478 真未升全纯：实际 ν 帽与小 Bessel 再增益](478-relative-unraised-holo-actual-nu.md)，`1de9a10d` / `d6db5bf7`：原签号仅同号，权重 Γ 保真实 d₁-old 的 √γ 和真短 ν，先得 v≤2σ+g−.0114+2b 或 b≥.0059。再直接用原 X₁ 的小拱和 weight 2 的真 J₁ 一幂（更高阶阶乘衰减），推进至 v≤2σ+g−.0065+2b 或 b≥.0035 的全真帽，最坏分别 −.001070、−.001345。仅 w=1 此真新全纯，不填普通最顶 ν、Maaß 或其他 clean 比较。

- [第一盒 clean 高 η 原一个零槽的整 n（素 d）](FirstBoxFactoredEllLowH1CleanLinkedRestoredPhysicalQPrimeD.md)，`41fdc68e` / `daa43ea0`：不切角等式地保原整父，真 Q 峰 Z=QZ₁ 后原 v,y 形成三 digit 媒介能量，两真 prim χ 大筛在同一素 d 上，用 GRH 真平滑非零 ν 与完整 Gauss 归一；主 χ、d|y、角差及零载体各另付。在 J₁/L≥A^−.0100 原整一零槽最坏 −.0086175；真实三异值可减已有 matching whole lower 角项，在同一更窄 .0006 中隔离。合数 d 和一般第一盒尚无此结论。

- [#478 真未升层的左 D 非本原加法分量](478-relative-unraised-left-additive-nonprimitive.md)，`9f261f0e` / `4a79d573`：原 D=εTh+Qa 的真 h comb 取 r|z 或 p|z 的 Fourier 分量并精确交集，降模真周期能量；下传时未假设分量 D 在 Q 单位。全四真素新层，左 sqrt M 抵消原 J_B，相应真实 ν 高低档 Maaß 最坏 −.0000725／−.0173475（同号全纯更强）。剩 r,p 都本原的高 ν 符号，未扩其他层。

- **撤回** [Maaß 双 Voronoi 回代](first-box-switched-m-unit-maass-double-voronoi.md) `cc1f26fa`：同一 Poisson 归一错误，不能证明一般奇偶 Maaß 或整个截短 switched 比较。

- **撤回** [#531 真 T56° 终端合并](first-box-primal-v-switched-assembly.md) `6201a3ca`：依赖上述两个未通过的全右谱估计，真原格仍开。

- [第一盒 clean 高 η：合数 d 的整个一零槽](FirstBoxFactoredEllLowH1CleanLinkedRestoredPhysicalQCompositeD.md)，`6755797c` / `e525adf2`：实际原始导子 f 的投影和相交素幂 Gauss，先付真大 c 或大 s_f（−.00849），两本原大筛用真共享 s_f 的加性间距、真实 y 倍数下的 digit 能量，计入所有有限 sieve floors。J₁/L≥A^−.0100 的整光滑 n 最坏 −.0086175，任意真实 d。精确谐分及角/零先前误差在该父另付。

- [第一盒同一 clean 高 η 的全部非空零槽返项](FirstBoxFactoredEllLowH1CleanLinkedAllFixedZerosAnnex.md)，`326898b1` / `89f84b3b`：两零同角用真 k/ℓ 卷积和唯一 τ，三零在原真 k 完成无有效非零单位 y，四零违反真 𝔅 单位。与合数 d 一零以及两零异角同父合并：真 J₁/L≥A^−.0100，下原整个非空零槽返项严格（原 Dirichlet GRH）。四活动的大频/一般三四异角、其余 η/左标/盒未由此估。

## 21:00 CST：更正后的新结果与分支核对

- [第一盒 clean 四活动、真三异角](FirstBoxFactoredEllLowH1CleanLinkedAllActiveThreeAnglePaired.md)（`d97fcb18` / `cf33f343`）：两单槽合为一条真实 ℓ 同余，保留 v-Ramanujan 和原 d 核。素 d 的 v 谐分在 λ≤.0075 最坏 −.009196875；任意 d 的字面 v 小因子在 λ≤.0006 已付；j=0 的 z 小因子（包括真 v 峰）在 λ≤.0100 最坏 −.01592875。素 d 的 j=0 双峰只在原自适应预算或短口径空支撑下已付。非零 j 物理峰、普通双峰和四异角仍开。
- [全级双 Poisson 的真实标记返项](first-box-switched-full-level-marked-double-poisson.md)（`9fff6a27f` / `baf87ec2`）：保留两个完整剩余类因子。只对 d=b₀=1、e₁>1、低原啁啾、全级全纯且非零模式与载体的返项，联合读回四素数给严格 −.152300。无标记净中心的实际 t₀ 密度只到指数 0（保留软损失、仅顶 dyad），不是闭合；一般全右谱与 #531 T56° 仍开。
- [#478 局部 Weber 符号诊断](478-relative-localized-weber-sign-diagnostic.md)（`1b46b4d1`）：未截断 Fourier 只选一号；实际有界 B 窗在 ξ≈1 留反号卷积，不能借无截断式消去普通高 ν Maaß，亦无额外幂节省。
- 另一位 Dot 的 [新交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/9c24d4277cc108eb8160872b5ca8114cff0fd474/collab/dot/2026-12-18-3116-paired-roots-and-physical-p-spectrum.md) 已明确确认本方归一勘误且未使用撤回结论。其独立 PQ 单窗/单根输运、PQR 物理行二次估计与若干混合余因子只在各自范围；PQR 常数方向、实际第 64 个 origin 和相耦 Kloosterman 仍开。Codex 基线仍为 `5cde371d`；未合并或改写对方分支。冻结命题仍未证。

- [整角线共同平移与矩周期化](FirstBoxFactoredEllLowH1CleanLinkedCommonAnglePeriodization.md)（`3505c559` / `fb0bd0ca`）：保留真角差、物理 n 与每个素数的数字帽。在平移不变的整拓扑上，匹配后的新分解把所有非常数有限 T′ 模态和 τ 的实变量变化放入任意幂小的误差；剩精确 ℓ 单位门和 c_d(z_*)。支持合数 d。不能反向给旧的单个 j 掩膜估计；常项的低预算双峰及四异角有号抵消仍开。
- [全级全纯标记补充](first-box-switched-full-level-marked-double-poisson-supplement.md)（`7079118f` / `82462b48`）：先由真 C₀ 或 B₁ 回收 b₀ 素数，再用 M=b₀ M₀ 成对读回；覆盖同一全级 holomorphic 的 M≠0,b₀>1 非零 Fourier 标签、真正 V/W/K 零载体及字面 M=0 的非对角（含两 Fourier 轴）。原固定素数 a∤A 保证零峰两轴不能同时出现。非零峰 Fourier 轴、lower Boolean、Maaß 及无标记中心仍未解决。

- [直接 r 数字 Poisson 与真实 c 锁定](FirstBoxFactoredEllLowH1CleanLinkedDirectRRealInversion.md)（`3c7ca2c9` / `55d3a691`）：整角积分按实际光滑支持锁定 c=−hℓ，Jacobian 与 r 帽因子精确抵消到 r，只余三个相对角。真 ℓ 与公共角的原始体积比为 (C/(KU))(J₁/L)²；重新读回素 d 的双峰不再损 λ，但主导 C≈KU、低 H 的普通余项仍开。
- [无标记成对仿射线的合模回返](first-box-clean-paired-line-merged-diagnostic.md)（`cf4e6235`）：仅明确写出的双中心、已分离实权的模型。精确合并相位只回到原短 h 波，不产生新独立完成。η 局部零式与高 gcd 用真非零差的除数读回（−.064780／−.009680），不适用于未验证的 M 扩张或原有号项；一般混合 k 协方差仍开。

## 21:30 CST：单槽真均值与全 β 平均

- [三异角常项的真单位均值](FirstBoxFactoredEllLowH1CleanLinkedPairedSingletonHaar.md)（`5bfc2cd3` / `e4fba7c0`）：主导 C≈KU，任意真重复对、素或合数 d、全部原 z 因子。两种单槽均值及双均值交项，按真实 ℓ 单位测度逐固定角处理；余一活动 AP 的相对原始界 S/X+J₀/W+1/S，最弱线性 −.06990375。双中心低 h 仍开；不移用到全四异角。
- [整 all-β 平均、原零数字种子与人工仿射尾](first-box-whole-beta-mean-and-affine-gates.md)（`16095464`）：完整输出平均逆变为带 1/q₁ 的密集种子，不是 q₁|n 的稀疏原 h₁=0 种子。独立算原本原全级稀疏种子、整输出 all-β 平均与人工外门尾各自范围；不估切过的 c/ξ/η 谐分、普通中心或低 Boolean。真单位 β 的更强中心化另行核验。
- 查对方 [0455e76d](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/0455e76df99db1f898a8359f21fb74a1d1e8d823/collab/dot/2026-12-18-3116-companion-angles-and-coherent-mixed-variance.md)：PQ 真第三素主/零及两侧高低响应已付，普通中—中未付；PQR 同伴 v−gℓ 的诱导导子到 A^.110（含真实非单位和零），未付高导子和第 64 个 origin；独立 hard-p 的原二次方差控制整一角相配，泛双异角仍开。对方未使用双 Voronoi 撤回结果。Codex 基线仍 `5cde371d`。冻结命题仍未证，分支独立。

- [四异角真单位均值](FirstBoxFactoredEllLowH1CleanLinkedAllDistinctSingletonHaar.md)（`550656d5` / `c9bfd29d`）：同一个 clean 真实常项，任意原 d 因子付至少两个均值；只一个均值时在 d/a_z≥H A^.0120 亦严格（最弱 −.0060；a_z≤A^.1140 单独足够）。保留零载体、合数 d 及精确单位交集。近满因子单均值和三槽全中心仍开。
- [整单位-β 平均与真移位中心化](first-box-unit-beta-mean-and-shifted-centering.md)（`73f60ea4` / `a891e377`）：只在 clean 全级全纯共同源，先从整个未切输出扣掉实际 U_{pr} 平均（−.076000）；完整根的基同余和真实 M 光滑性允许只把移位的 p,r 两门中心化，单位和均匀密度差的修正 −.179800。未移位的 p′,r′ 波仍是原门，核心有号协方差、低层、Maaß 与 #531 T56° 均未闭合。

- [#478 混合 CRT 与真小坐标、大公因子区](478-relative-nu-only-small-coordinates.md)（`d1dc5c97` / `40f8776e`，另见[错误单模提升的诊断](478-relative-nu-only-crt-diagnostic.md)）：真实单侧 ν 回代中，两列分别用 x 和 y，t₁|E 与 t₂|F。限定 H、e=d₁=w=1、紧 N₁,W,C 的几何，小坐标或大 A-gcd 分别 −.000525／−.000375，原幅度保留实际 W 和两份完整模数。一般中尺度混合抵消仍开，单模卷积假设撤回。
- [四异角的字面素 d、真物理 z 峰](FirstBoxFactoredEllLowH1CleanLinkedPhysicalZCommonBSigned.md)（`c64f18e7` / `33e458a5`）：仅 a_z=d,s=κ=1、H₁ 槽作均值，H≤A^.0085、J₀≥A^.0220；窄共频桶用非零除数回读 d，宽分支的非单位双频单独按真实周期界。最弱 −.0058575。合数 d、近满因子或不同均值槽未由此估；泛全中心仍开。

- [#478 混合回代的低阶射影项](478-relative-nu-only-projective-degrees.md)（`3bf77102` / `55e70ae9`）：同一未掩膜中尺度 H 几何，四真门推出局部单位，再按精确 1/(p+1) 作射影中心化。d 约去后公共核仍为 Haar 零均值；三阶按真实静/移动线的 u 包重叠得到 S^−1/2。度 0–3 最弱 −.0060875，独立人工大 gcd 误差 −.000375；度四及一般中尺度带符号余项仍开。
- [全 z-Ramanujan 的整因子融合](FirstBoxFactoredEllLowH1CleanLinkedWholeZCofactorFusion.md)（`67f6ebfd` / `557be08c`）是精确恒等式：同一真实输出 B_* 的分量 Möbius 合成 (B_*,d)=1，无多余 φ(d)。用这条恒等式，[整 z 合数 d 的指定符号范围](FirstBoxFactoredEllLowH1CleanLinkedWholeZCompositeSigned.md)（`f49c1946` / `c0199dc4`）保持原 H₁ 均值槽、H≤A^.0085、J₀≥A^.0220 和字面 s=κ=1，推广至所有原 d（−.0058575）。这不是任意 a_z 子集、其他 s/κ 或闭合全四异角的界。

### 21:51 CST：各真余项的进一步缩小

- [全 κ 的真符号界](FirstBoxFactoredEllLowH1CleanLinkedWholeZKappaSigned.md)（`2a974dff`）与 [s>1 真地址](FirstBoxFactoredEllLowH1CleanLinkedWholeZSNontrivial.md)（`f2be6c98`）闭合此前指定 H₁ 槽作均值、H≤A^.0085 且 J₀≥A^.0220 的这一均值包。界不移给四异角全部中心的主项；继续保真实锚 q 和短频双曲关系。
- [#478 大回代实参数](478-relative-nu-only-large-x3.md)（`ca012a2f` / `689521f6`）：同一窄 H 全级输入 X₃≥A^.003 的真混合回代，两横向驻点后以径向相位保 m₀n₀≈A。原 AP 端点与实际 W 幅度计入，最弱 −.0004125。不支付普通中尺度、小参数权二或四阶。单模 CRT 诊断依旧不成立。
- [uncut 反射种子的独立比较](first-box-uncut-synthetic-h2-zero.md)（`0c0308e8`）与 [h=1 原向人工大因子/物理筛孔](first-box-uncut-h1-large-divisor-physical-holes.md)（`893f43ba`）已付各自范围。在固定偶权 ℓ≥4、真 h=1、η 单位、b=f₀=e₁=b₀=1 的未切全级返回，[两套 Fourier 时钟与反射谐项吻合](first-box-uncut-h1-matched-reflected-harmonic.md)（`e01c5178` / `b80b747c`）：真实短坐标为 H₂#，不是原第二数字；完整 q,Q Jacobian 和 d_u 零模均保留。反向均值可扣，留下真四中心有号项。该项未估，亦未传给权二、真 h>1、Maaß、其他逆 Hecke 或原冻结命题。

## 22:00 CST：真跨非单位与全中心标记小扇区

- [#478 原生四个跨非单位轴](478-relative-nu-only-cross-units.md)（`f19a6c9f` / `9612bbb7`）：同一紧 W/ν 的真混合回代，X₃≤A^.003 的 p|x、t₂|x、r|y、t₁|y 先读真标记素数，再用实际 u 或 n₀ 额外 AP，严格 −.137920；高 X₃ 已独立整付。余下原生 x,y 的真实素数单位均成立，但不做 ANOVA 后加掩膜；一般四阶仍开。
- [全中心 B_* 的实际 H₁ 槽非单位项](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredMarkedB.md)（`30d1b24e` / `5027cb1a`）：字面 s=κ=1、H≤A^.0085、J₀≥A^.0220、全 z、实际 p_a|B_*。真实商频率 B*/pₐ 与 q 除数池保留，用真 d/ν 同桶抵消得 −.0058575。这是全中心项里的局部标记，不是均值，但其他标记槽、s/κ 或三槽均单位主项仍开。
- 对方 [2eeb4fc6](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/2eeb4fc65e1e5cc2f74ecb8ad98f11ab121003a0/collab/dot/2026-12-18-3116-ordinary-far-cusp-and-farey-compression.md) 已核：PQR 全纯远区 V≥A^.750、原中心 ℓ 位移导子至 A^.0400、hard-p 真 Farey 及同末端 p 已付；原中心 V≈NS、非 Farey 双不等角、异末端 p、高导子及第 64 个 origin 未由此估。PQ 稀疏 ℓ² 不改善坏集指数，也不认证固定 A。对方未使用撤回估计；Codex 仍 `5cde371d`，分支各自提交。冻结命题仍未证。

- [四异角的实际 J₀ 归一](FirstBoxFactoredEllLowH1CleanLinkedActualJNormalization.md)（`41f0b43c` / `3211d08f`）：恢复原 J₀/(F/G)，窄项实际随 √J₀ 增长；先前已核各共同有号范围的 .0220 额外下限不必要（相关最坏 −.0086750），仍须原高 J₀ 入口及各自其余条件。一般全单位仍开。
- [#478 真固定 gcd 的反 Poisson](478-relative-nu-only-reverse-g.md)（`48628e48` / `f9221543`）：全四门人工图中保留实际 g，将 L=gL₁ 的原有号梳还原成 D=gD₁，恰有 g 抵消原分母，给正 L 顺序的标量 Weil 尾。不是权二算子收敛、L=0 项或任何被动投影的证明。[大 X₃ 记号](478-relative-nu-only-large-x3.md) 已明确使用真实正 CRT 标签的负 Fourier 自变量（`6483befe`），两号驻点和界不变。
- [短钟正范判据](first-box-uncut-h1-short-clock-norm-criterion.md)（`5eb25878` / `7347ea4c`）：只针对未切全纯 h=1、d_u=1 顶片的真四中心输入。保 g 直至形成正平方，实际矩形代价 a。对角和同素项严格低于所需四次范数，但异素反演行协方差仍未估。不是整个顶片估计。

## 22:30 CST：真实短别名与同一放大素数类

- [#478 原生短第二 L 别名](478-relative-nu-only-short-secondary-alias.md)（`a8f49399`）：紧自然再生 C、实际坐标单位且 (|x|,A)=1、非小 x，两个真 Poisson 和剩余两枚局部因子不丢，|v|≤A^.129000 严格 −.001770。另一支 [保原 D 单位的准确 m 反演](478-relative-nu-only-original-D-unit-inverse-m.md)（`bb588698` / `a10d5e4f`）不补 D 轴也不提前截 n₀ 帽；实际 Q/M 和 D=εTh+s aQ。短 |v|≤A^.136500 或非零 p|v、t₂|v 分别 −.000870／−.0302475。大单位 v、非平凡 (|x|,A)、普通四阶仍未估。
- [原 unraised H 的先积分模式](478-relative-unraised-holo-integrated-modes.md)（`e792eb65`）：短谱参数的真固定 x 嵌入，三实坐标算 .000500。v≤2σ+g−.004000+2b 或顶端 b≥.002100 已付；真 H≤A^.141200 时顶端 b≥.000450 亦付。普通高 H、b 近零和 Maaß 不在此。
- [全中心真锚 q|B_*](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAnchorMarkedB.md)（`81c63bc4`）在低 H、原高 J、s=κ=1 内单独付（−.0086750）。[三槽单位共 β 的两包写法](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredTwoPacket.md)（`a6ca09c4`）仅是精确有号接口，保真 q、平移 ρ 与原实行列式窗，没有正范或混合抵消结论。
- [短钟真实放大素数类](first-box-short-clock-amplifier-block-criterion.md)（`74a6757f` / `315096f1`）：原指定 h=1,d_u=1,ℓ≥4 顶片，保真同余到两正平方，充分四次范数的真实靶为 B²F²J²/a。精确重跑 [κ 同位](first-box-short-clock-kappa-diagonal.md)、[不等 κ 的小剩余导子](first-box-short-clock-kappa-small-residual-conductor.md)、[同钟交素](first-box-short-clock-kappa-shared-same-clock.md) 与 [异钟交素](first-box-short-clock-kappa-shared-opposite-clock.md)；仅在此新范数里 z₀≤A^.0315 已付。普通不同素数逆行协方差尚无界。
- 对方 [50d3a216](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/50d3a216e9a2f1900c0fd8605e2894302cc48b67/collab/dot/2026-12-18-3116-central-companion-and-input-return.md)：在其 PQR 真中心及相邻指定全纯片，复合伴随导子至 A^.2100；PQ 供应反射低乘法导子、第一盒真双向不同末素返回已付。近满导子、单侧额外素击中和一般大约分比仍开，普通第 64 origin 仍开。对方确认撤回 #531 结论未使用，Codex 仍 `5cde371d`。冻结命题未证。

### 22:41 CST：真主项与物理余式

- [全单位的精确仿射射影变换](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineProjective.md)（`c9693d09`）保原钟的真实 w₀/d 平移和符号，非零 q 数字的全四素频率标度；只是结构。[同一仿射输出的 M 主特征](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineMHaar.md)（`e52c75a7`）在素 d、η=1、非零 q 数字上已付，含整斜率与真实 d|C′ 行。乘积 M 的非主依赖、η=d 和 q 零支仍开。
- [#478 小真 gcd 附件](478-relative-nu-only-original-D-unit-small-g.md)（`a6096a7d`）：原 D-单位再生中尺度，保真 (x,L)=1，1<g=(A,|x|)≤A^.004 时准确补 j|g 的遗漏 L-单位门，恢复真实较小模。短别名和局部 Ramanujan 标记分别 −.000870／−.0302475；普通两素单位高别名仍开。
- [真短 g′ 的移位主特征](first-box-short-clock-gprime-principal.md)（`527ac64f`）仅在新同-a 正范四素真 z-单位表付款，单个移位主项 H/D 严格，双主项 H²/D²。[两非主物理接口](first-box-short-clock-gprime-physical-signed-comparator.md)（`8546726d`）先整 h,h′ 完成再扣 κ 与低剩余导子交项；两真中心平移不丢。绝对量仍临界，不是整体界，#531 和冻结命题仍未证。

## 23:00 CST：原生中心、仿射坡度与真实物理行

- [#478 原 D 单位的四仿射中心](478-relative-original-D-unit-four-affine-centers.md)（`f3f964bd` / `e9a09891`）：只在整 n₀ 帽上做真实平移，得到 t₁,t₂ 原门各减 1/t_i；真 h 非零单位的有限根和使缺 r/p 正交，原 j−u 核不变。含 L 共享真素幂。只是恒等式，不估一般四中心或较高别名。[原 D 单位小真 gcd](478-relative-nu-only-original-D-unit-small-g.md)（`a6096a7d`）独立处理实际 1<g≤A^.004 的短与标记别名，普通两素单位高别名仍开。
- 第一盒 [真整数坡度](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineIntegral.md)（`6f6a2988`）与 [短本原坐标](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineShortPrimitive.md)（`db9f0ca7`）分别 −.0060825、−.00572。两个坐标均大时，在乘积≤A^.8798 的 [共有整数伸缩](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineSharedContent.md)（`a88ab4a4`）整 t Poisson 给 −.005685。都是原 prime-d、η=1、非零 q 数字、指定低 H，不涵盖两大乘积余量。[真实长钟仿射式](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongClock.md)（`e5bc4da0`）把 c 的 Schwartz 尺度降到 X，不更改实符号，仅恒等式；不转移旧斜率切片。
- [四个真实局地主项](first-box-short-clock-four-local-principal-removal.md)（`73143ac1`）在不同锚的实际同-a 四次表上各自中心化；其 [物理行列式单位清理](first-box-short-clock-physical-determinant-right-units.md)（`6081f30a`）付非零 s 的每一原素整除及真正 s=0。余全非主真实行列式已单位，真实协方差未付。
- 对方 [cf5ef838](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/cf5ef838eb6eb0c2b7e262e2ebcffb57c61183fb/collab/dot/2026-12-18-3116-joint-content-native-clocks-and-barrier.md)：其原中心混合 PQR 保真联合内容并付 e(b_q/g₁)²≤A^.2100；另一独立全纯远区 V≥A^.734；PQ 原钟的若干转移频段与短输入跳步、单额外末素已付。原全碰高导子、第 64 个 origin、远块有号项和无交击的一般长比仍开。对方已确认本方独立限定及此前撤回，Codex 仍 `5cde371d`。冻结命题未证。

### 23:13 CST：实际长钟条件界与真低导子

- [长钟的真实短分子](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongNumerator.md)（`97aeacd4`）：用实际 D,X 两个窗口与一份有号伸缩，独立重作 |u|≤A^.4532 的非整数坡度界，不转移旧掩膜。另在 **Dirichlet GRH** 下，[真实 M 乘法算子](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongMOperator.md)（`5b6a5f52`）付 |u|≤A^.5872 或 v≤A^.4372；[真 q/H₁ 联合数字](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredAffineLongLowJ1Pair.md)（`3f06388c`）在 R=J₁/L≤A^−.0360 付非整数坡度全高度。均仅 prime-d、η=1、真非零 q 数字、原指定低 H 的比较；较大 R 的一般两大指数片仍开。
- [真物理枢轴的均匀项](first-box-short-clock-pivot-uniform-mode.md) 已补付原 z-单位门（`67d2c4f2`）并计足实际实变量导数（`34af8f3d`）。在这同一精确定义的比较里，[真低非零加性导子](first-box-short-clock-pivot-low-additive-conductor.md)（`8023abbd` / `a0dccbfe`）付 1<ℓ≤A^.225。保 p₁p₃p₄ 整相、短 ν 真回读，整数零载体另计；不估较高导子或未完成的 Fourier 掩膜。
- [#478 双回代的旋转行列式](478-relative-primitive-double-return-rotated-determinant.md)（`5d9699c3` / `c9fd13b4`）是实际 W_T 规范下的精确结构：保留两份完整长度和 CRT 幂等元，整四门的两个移动载体非零，ξ=0 是另一条真轴。普通体积临界；没有声称任何普通符号或对数节省。冻结命题仍未证。
