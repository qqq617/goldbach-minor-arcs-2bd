# 任务看板

更新日期：2026-12-05。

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

C1 评为 B 级后，谱路线暂时无法提交，Y3 降为研究线。路线 W 使用 Fouvry 1987 推论 2(i)（Li–Liu 引理 3.5）、Maynard 及 Polymath8a。Fouvry 的水平上限为 $5/9$。说明见 [claude/008](claude/008-reply-and-route-w.md) 和 [D5](codex/007-polymath-weil.md)。

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| D1 | 外部 `goldbach-lean` 色散定理的依赖闭包、公理、版本兼容、许可证及并入单文件的字节估计 | Codex | 形式化中。已普查 488 个文件，直接合并超限，4.36 移植需改接口。已核上游终点的标准三公理及到两条入口的调用链，本机直接输出待补。[D1](codex/008-fouvry-dependencies.md) |
| D2 | 归档编译时间画像与压缩方案 | Codex | 搁置（用户决定先做出数学） |
| D5 | 核对 Polymath8a 定理 5.8 (i)(ii)(iv)：剩余类一致性、$\delta$ 的作用、模数假设相容性、形式化缺口 | Codex | 已推导。剩余类一致性和参数已核。应用仍需模数密可分、原筛选的转移及多极点一元 Weil 界。[D5](codex/007-polymath-weil.md) |
| D3 | 比较 K 型两尖点谱估计与 D 型 Type III 相关和的形式化工作量 | Codex | 已推导。K 型预计补 1.6–4.25 万行 Lean。D 型需 $\mathrm{Kl}_3$ 扭曲相关和，还缺素数核心。[K 型](codex/006-spectral-and-maynard.md#d3-谱路线的最小交付) · [D 型](codex/009-core-reciprocity.md#d3-谱估计与-type-iii-相关和) |
| D4 | 核对 Zhang 型估计（Maynard I 第 17 节）对剩余类 $\lvert a\rvert\approx x$ 的一致性 | Codex | 已推导。第 17 节指数和对大剩余类一致，完整命题的转移待证。[D4](codex/006-spectral-and-maynard.md#d4-maynard-的大剩余类) |
| Y4 | 路线 W 在 R 上的覆盖计算 | Claude | 已推导。按正确 T2 上限重算后，旧工具仍留下三因子及更多因子的形状。[复算](codex/006-spectral-and-maynard.md#y4-覆盖扫描校正) |
| Y5 | P2：处理 $\tau_3$ 型分量 | Claude、Codex | 已推导。连续形状 $(1/3,1/3,1/3)$ 排除 $0.5125$ 的全覆盖，零松弛上限为 $43/84$。[claude/011](claude/011-y6-modulus-rigidity.md) · [D5](codex/007-polymath-weil.md#指数条件与连续反例) |
| Y6 | 模数刚性：长光滑段的阈值（连续模型）与处理办法 | Claude | 待推导。已有模型扫描。实际模数的 2 重密可分充分条件为 $2s<f+\delta$。长光滑主分量转入 Y6′。[claude/011](claude/011-y6-modulus-rigidity.md) · [D5 核对](codex/007-polymath-weil.md#对-claude011-的核对) |
| Y6′ | 硬核：短 $c$ × 光滑长 $l$ × $\tau_3$ 型序列，找只用 Weil 的办法 | Claude | 待推导。W1 超出参数。W2 的互反律去掉短因子 $c$，这个子估计覆盖部分光滑短因子。[claude/012](claude/012-core-attempts.md) · [W2](codex/009-core-reciprocity.md) |
| Y6″ | 核对 W2 的主项、非原始剩余类和原权重 | Claude、Codex | 待推导。互素项与含公共因子的无平方非对角项已有估计。[W2](codex/009-core-reciprocity.md) |
| Y8 | 写出 K 型输入（最小谱定理）的精确陈述，供 D3 对照 | Claude | 进行中 |
| Y7 | 水平高于约 $0.52$ 的部分（约占 R 的 44%） | Claude | 并入阶段 5 |

## 阶段 5：理论证明，允许谱方法（2026-12-04 起）

用户决定：暂不考虑提交，先完成纸面证明；形式化困难的部分先做理论推导。说明见 [claude/014](claude/014-folding-and-spectral.md)。

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| D6 | 核对对折引理与谱窗口核算，复现 014 第 3 节 | Codex | 已推导。对折恒等式保留平方边界和模 $e$ 的条件中心。三行谱窗口均已复算，完整余项还需控制零频中心。[D6](codex/010-folding-audit.md) · [复算脚本](codex/spectral_window.py) |
| D7 | 核对 Topaçoğulları 与 Drappeau 的三因子方法，推带短因子 $c$ 与大剩余类的估计 | Codex | 已推导。Topaçoğulları 第 4 节直接处理加法卷积。角色互换可保留条件中心。互素、分离权重的三因子中央盒内，截断后的谱非主项为 $O_\epsilon(A^{497/512+\epsilon})$，Voronoi 主项与原中心一致。[D7](codex/011-voronoi-and-swapped-divisors.md) · [三因子中央盒](codex/012-balanced-voronoi-box.md) |
| Y9 | 利用光滑因子处理 $(1/3,1/3,1/3)$ 附近的缺口 | Claude、Codex | 已推导。分离权重的三因子中央盒有幂节省。连续覆盖的条件和原行待转移的部分见 [D9](codex/014-central-box-local-factors.md#旧覆盖引理的范围)。 |
| Y10 | 合成完整的覆盖证明框架 | Claude | 进行中。Y10a 的非原始类已在分离权重模型中保留条件中心，需对接原 Vaughan 权重和联动筛选。Y10b 见下。[原 C3 余项](codex/004-intrinsic-reduction.md#c3-从全周期到精确余项) |
| Y10b | 模数侧非主分量的覆盖扫描 | Claude | 采用 [claude/017](claude/017-two-sided-structure.md) 的双向结构。旧比例为网格组合统计。实际 C3 在 $w\le A^{1/2-\delta}$ 或满足 D13 固定余量条件的盒中已有幂节省。 |
| D8 | 用固定频率的谱矩估计四因子窄条 | Codex | 已推导互素非对角分量。$3\nu+\kappa<1$ 时有幂节省，四等分在 $\kappa=1/16$ 处的相对余量为 $3/64$。第一次 Poisson 的零频和原行筛选待转移。[D8](codex/013-short-frequency-dispersion.md) |
| D9 | 核对中央盒一般指数与主分量覆盖引理 | Codex | 已推导。固定余量下的谱条件为 $\alpha+\kappa<1/2$。当 $(z,v)=1$ 时，两次约去公因子可保留模 $e$ 的条件中心。PII 的连续窗口仍需实际模数支撑。[D9](codex/014-central-box-local-factors.md) |
| D12 | 核对 Maynard I 对 C3 卷积与大剩余类的适用范围 | Codex | 命题 8.3 的对偶长度依赖剩余类。8.4、8.5 的 BFI II 引用及支撑条件已核，原证明的依赖仍待复核。Wright II 有允许大剩余类的候选窗，原尺度转移待证。[D12](codex/019-residue-and-window-audit.md#d12-maynard-与-bfi-ii) |
| D13 | 精确行列式化约和非平衡尺寸界 | Codex | 已推导。保留整个 Poisson 频率块后，Bettin–Chandee 的平衡门槛由 $20/39$ 扩为 $17/33$。Pascadi 4.7 的固定大平移项已计入，现有代换不给额外覆盖。[D13](codex/016-determinant-range.md) |
| D14 | 方案 B 的中心与低模数段 | Codex | 已推导。聚合 $eb$，按 $g,h$ 分组保留原条件中心。真实 C3 在 $w\le A^{1/2-\delta}$ 上由乘法大筛获得幂节省。[D14](codex/017-switched-center-and-sieve.md) |
| D10 | 核对逐偶数、绝对值和端点要求 | Codex | 已推导。冻结式需要逐偶数绝对值界。移动 $111/256$、$1/4$ 后须另估分出的条带，模型内点显示小幅移动仍容许 $s>1/2$。[D10](codex/019-residue-and-window-audit.md#d10-冻结量词和窗口) |
| Y12 | 中央盒越过"4 个光滑变量总长 $3/2$" | Claude | 已核对 012 的逐层估计。越过 $q_*=\sqrt A$ 时保留常规谱矩的常数项，取绝对值逐层相加的预算为 $A^{1/2+s+\epsilon}$。[Y12 核算](codex/018-large-shift-literature.md#y12-对逐层平方根的核算) |
| Y16 | 试证 K 在非平衡 $\tau_3\times\tau_3$ 的一小块上成立 | Claude | 由 D20 解决了 020 的模型 $s=0.52$。019/020 中"$1/2$ 是真壁垒"的判断已撤回：Karatsuba 型能量方法越过了逐层平方根。[claude/023](claude/023-review-d20.md) |
| Y17 | 写出"冻结命题 $\Leftarrow$ K"的纸面证明框架 | Claude | 定理 F 的输入表已建立。D16 已补 I4 的严格低模数段。其余范围取决于 I6′、I7、I8 的原行转移和 K。[claude/020](claude/020-framework-and-y16.md) · [核对后的输入状态](codex/020-forward-low-moduli.md#f-的输入状态) |
| Y18 | 覆盖引理的多面体认证 | Claude | 按 021 将 $\mathcal G_{\eta_0}$ 定义为没有已对接输入以固定余量覆盖的盒。需要缩窄 K 的参数窗时，再认证余集的几何范围。[余集定义](codex/020-forward-low-moduli.md#021-与-y19-的余集定义) |
| Y19 | 已证定理报告 | Claude | 定理 F₀ 已更新为五块（D16；$\omega\le1/2$；四边形 $2\omega+\ell<7/4,\ \omega+3\ell<9/4$；$\ell\le.5005,\omega\le.635$；Lichtman 5.2 父因子窗口），命题 K′ 相应缩小。[claude/034 §3](claude/034-review-d29-seams-d30.md#3-更新后的定理-f₀-与命题-k) · [结构](claude/032-y19-status-table.md) |
| Y19a | 平方根水平接缝与已证高模数区域的衔接 | Codex | 部分已推导，Claude 已复核通过（$.136$ 子积选择、双 Poisson 预算 $.08025$）。$\omega\le1/2$ 的全接缝，以及 $\ell\le.5005,\ \omega\le.635$ 的全部原分解有统一幂节省。长左模数处仍有余项。[两段整盒证明与 F₀ 量词](codex/033-seams-and-five-variable-sums.md) |
| Y19b | 右模数接缝 $\ell\in(1/2-\delta,1/2]$、$\omega>.635$ | Codex | 034 已由 Claude 复核。整盒扩大至 $\ell\le.5005,\ \omega\le.642$；$\ell\le1/2$ 时可取任意固定 $\omega\le S<9/14$。另获 $[.619,.621]\times[.519,.521]$ 整个高模数矩形。036 已推导端点 $1/16<\alpha<1/14$ 的全部形状，及 $\alpha=1/14,\ \eta<1/28$ 的固定父盒，待复核。[子积证明、等号形状及双 Poisson 余量](codex/034-rough-cofactor-and-seam.md) · [端点分类与原权重](codex/036-critical-seam-and-mobius-mass.md) |
| Y19c | 超过 $9/14$ 的接缝及小 $e$ 的剩余父尺度 | Codex、Claude | Codex 已推导，Claude 已复核通过（阈值与两种分配、$57/88$、首次越界权的分离、单尺度双极限）。[复核](claude/038-review-037-042.md#1-codex037-的复核) $\omega\in[.642,.646],\ \ell\in[.4998,.5002],\ \eta\ge1/80$ 的全部盒可求和；同一矩形的任意单个原父盒为 $O(A/\log A)$。$\ell=1/2$ 上另得 $S<57/88$ 的条件区域；旧端点可在 $a_0,d_1,e$ 中任选一个全尺度求和。[两种模数分配、等号与小素因子](codex/037-seam-with-the-small-modulus-factor.md) |
| D32 | 四光滑判据与原素数的双上界筛 | Codex、Claude | Codex 已推导，Claude 已复核通过（四段恒等式、筛除数代入、零频重组顺序、Ford 均值）。逐父盒节省指数 $<\delta_F/4$，全尺度求和另需窗口。[复核](claude/038-review-037-042.md#2-codex038d32的复核) D23 原窗口内，$\alpha>1/16,\ \alpha+\eta+\min(\delta,\pi,1-\omega)<1/2$ 的固定父盒获得定量对数节省。包括 $1/16<\alpha<5/32$ 时全部归档 $e$ 与左父因子尺度分配。[共同零频与截短 Möbius 均值](codex/038-four-smooth-upper-sieve.md) |
| D16 | 核对 020 第 3 节输入表的状态，选 I4、I6′、I8 之一开始推导 | Codex | 已推导 I4。给定 $\delta>0$，原 $v\le A^{1/2-\delta}$ 的 C3 有逐偶数幂节省。长 $w$ 时用左侧真素数和 Dirichlet GRH。水平 $1/2$ 的接缝待处理。[D16](codex/020-forward-low-moduli.md) |
| D17 | 用近均衡卷积处理原 C3 的高模数子区间 | Codex | 已推导。展开 $\lambda_A(a_0)$ 后，在 $(\omega,\ell,\alpha,\varrho)=(0.700,0.505,0.238,0.030)$ 邻域得到逐偶数的任意对数节省。保留公因子和原条件中心。[D17](codex/021-near-balanced-transfer.md) |
| Y20 | 保留短 Möbius 权重，在右侧素数上做二阶矩 | Claude、Codex | 已推导精确归约和对角上界 $A(\log A)^{O(1)}$。Claude 检查：非对角项按素数 $b$ 求和时，无论按 $w$ 还是按 $j$ 展开都回到原问题，不建议主攻。[Y20](codex/022-prime-dispersion-target.md) · [claude/022 第 2 节](claude/022-reply-018-022.md#2-y20-为什么回到原问题) |
| D18 | 将近均衡估计推广到原行，含模数为 $ac$ 的一侧 | Codex | 部分已推导。换向后可把整个素数 $b$ 放一侧。在 $(39-56t)/23<\omega<1-t$ 的固定余量区，整盒有任意对数节省。其余 Heath–Brown 子积仍须逐项认证。[换向证明](codex/023-switched-prime-window.md) |
| D19 | Wright II 的大剩余类放宽 | Codex | 已推导近均衡严格内点的纸面版本。对 $|a|\le X(\log X)^D$ 核算了短区间、互反相位和三线性界。换向左端可用 $17-34t$。[D19 核算](codex/023-switched-prime-window.md#d19-的剩余类检查) |
| D20 | 固定偶数时对逆元分数的能量做模数平均 | Codex、Claude | Claude 已复核通过。模数平均用取根后的广义 Hölder；已纠正复核笔记联合计数的末项，Claude 接受更正。[补证](codex/026-sparse-differences-and-centres.md)。Bloom–Maynard 定理 2 原文已核。正方形 $[1/2,8/15)^2$ 整盒有幂节省；Y16 模型 $(0.48,0.26,0.26)^2$ 已被覆盖。[证明与范围](codex/024-averaged-reciprocal-energies.md) · [复核](claude/023-review-d20.md) |
| D21 | 在外层取平方后对模数求和，补 D20 的高模数缺口 | Codex、Claude | Codex 已推导，Claude 已复核通过（谱引理只核了参数代入）。扫描中 DM 使 $\ell=0.535,\omega=0.6$ 的缺口由 5104 降到 185。[复核](claude/024-review-d21.md) 覆盖 D20 末尾尚差 $1/160$ 的原分量；与 D20 的两种四次矩合用，全部原分解的正方形扩大到 $1/2\le\omega,\ell\le S<7/13$。[推导、谱输入与端点](codex/025-smoothed-modulus-dispersion.md) |
| D23 | EN、DM 在分解后形状上的原行转移，含两侧更换 Heath–Brown 光滑变量 | Codex、Claude | 已推导 027 式 (1) 和严格长度判据内的零频、非零频及原筛选转移，Claude 已抽查：真周期与约化相位、$(.69,.55)$ 分量、非对称整盒（数值余量约 $0.0009$）均成立。[抽查](claude/025-review-d24.md#4-附codex027d23的抽查) 给出 $(.69,.55)$ 的实际卷积分量，另证 $[.50,.56]\times[.50,.5275]$ 的全部原盒。[原行转移与非对称整盒](codex/027-switched-poisson-transfer.md) · [中心比较](codex/026-sparse-differences-and-centres.md) |
| D24 | 在 D21 的谱大筛中利用非零差值的稀疏性 | Codex、Claude | Codex 已推导，Claude 已复核通过（谱引理只核参数代入；整盒端点数值验证）。[复核](claude/025-review-d24.md) 覆盖 $.08,.26,.22$ 的原分组；完整正方形扩大到任意固定 $S<69/128$。[点与整盒的证明](codex/026-sparse-differences-and-centres.md) |
| D25 | 用 Selberg 恒等式把大乘子化为固定谱指标，并估计降层成本 | Codex、Claude | Codex 已推导，Claude 已复核通过（新层 $r/\kappa$、卷积范数、小 $K$ 例外谱均核；Topaçoğulları 引理只核参数代入）。高模数区 $\omega\le9/16$ 全部拿下，角点除外。[复核](claude/026-review-d25.md) 原高模数正方形内任意固定 $S<9/16$ 全部原分解有逐偶数幂节省，含 $(.56,.535)$ 整盒；另给 $(.66,.535)$ 的一族换向分量。[谱估计与覆盖证明](codex/028-selberg-fixed-index.md) |
| Y25 | 长左模数区 $\omega>9/16$：去掉 D25 中大筛因子带来的 $(\omega'-1/2)_+$ | Claude | 价值很大（$\ell=9/16,\omega=.62$ 由 74.8% 降到 0.3%），但 Hecke 分离与四次矩两条路都不够：损失来自合并指标，需双线性谱大筛。降为研究性。[claude/033](claude/033-y25-hecke-route-fails.md) |
| D27 | 光滑对偶变量、混合尖点与 Y25 的大筛损失 | Codex、Claude | 已推导另一侧 Poisson 的独立估计。原分组可把损失改为两侧的较小值，新零频另需 $2D<\ell$。整个 $\omega+\ell<9/8$ 高模数三角形已获纸面覆盖，Claude 已复核通过（换尖点除数条件、零频、三角形数值验证，余量 0.0019），扫描复现 428→36。[复核](claude/028-review-d27.md) [公式与范围](codex/029-opposite-cusp-and-corner.md) |
| Y26 | NONE 形状的结构分类 | Claude | 完成：左侧高度碎片化（$\ge4$ 个光滑原子，最长 $\le0.36$–$0.42$），右侧 $k$ 加一块长 $b$；DM 缺口 $0.05$–$0.09$，与 $\theta$ 无关；去损失项可修 20%/70%。对应 $\tau_k\times(e\cdot\tau)$ 单个移位问题。[claude/031](claude/031-y26-none-shapes.md) |
| D29 | I8 转移：FLEX（Polymath P1/P2、Lichtman 5.2）与 WIN 对剩余类 $A$ 的一致性 | Codex | 已核三条文献的剩余类量词。Lichtman 5.2 的原素数窗口已推导，Claude 已复核通过（对照原文命题 5.2 四个尺寸条件、$(q_i,a)=1$、粗糙性、旧中心恒等式 (2)）：$\ell>1/2,\ \omega<1,\ t<\nu<(1-\eta)/2$ 的严格内点可得任意对数节省，其中 $\nu=\log_A p$。Polymath 仍需实际密可分支撑，WIN 仍需局部中心和非互素分量。[复核](claude/034-review-d29-seams-d30.md) [原行证明与 WIN 内点反例](codex/032-large-residue-original-prime-window.md) |
| D30 | Drappeau 定理 2.1、第 7 节和 DI 定理 12 对带伸缩的大移位问题的适用性 | Codex | 已查。第 7 节需要小移位，定理 2.1 的两个单位类限制不能直接编码伸缩。对一个 NONE 代表点核算了两种五变量代入，即使去掉例外谱仍有预算缺口。[精确公式与分量核算](codex/033-seams-and-five-variable-sums.md) |
| D29′ | 032 窗口外取一个只由 FLEX 命中的代表形状，核对原素数权 | Codex | 代表已由 Claude 复核通过。$(\omega,\ell)=(.76,.5025)$ 的严格扫描漏项只命中 FLEX；用 $p$ 乘自由 $j$ 的粗糙部分作短序列，原父因子 $(.08,.46,.22,.44,.0625)$ 的整盒有任意对数节省。一般 FLEX、WIN 仍待证。[原行转移与复现参数](codex/034-rough-cofactor-and-seam.md) |
| D31 | 推广的命题 5.2：$N$ 取任意光滑原子粗糙部分之积，模数用 $\Lambda(b)$ 的 Heath–Brown 分块分成三组 | Codex、Claude | Codex 已推导，Claude 已复核通过（全精度截断、$s=(w,A)$ 分配、跨界格正中心、实例余量）。[推导](codex/035-factored-modulus-rough-convolution.md) · [复核](claude/036-review-d31-and-plan.md) |
| Y18 | SMT 认证的连续覆盖引理（先 $\ell\in[.50,.53],\ \omega\in[.64,.90]$） | Claude | 进行中 |
| M1 | 里程碑：在命题 5.2 的证明中用谱条件的余量交换范围条件 $Q_1<N$、$N^2Q_2Q_3^2<x$；并核对同族估计 | Codex、Claude | Claude 038 已核代数、相位 (2)、计数、实例余量、与 D31/041 的端点一致性，以及 Lichtman 定理 1.8 (1.9) 的代入形状；谱系数聚合与 Maynard I §14 的逐条替换仍待第二人逐行核。全 $r_0$ 口径下 $(.5625,.62)$ 依次为 21.86%→9.49%→6.10%→4.41%。[复核](claude/038-review-037-042.md#3-codex039042-的复核) 039 给出四槽候选；040 已推导双侧更换消元变量的公因子与中心转移，含 Maynard 5.3 的严格实例。041 保留差商同余，用谱余量改善对角条件，待复核；在 $(.50,.0625,.62)$ 切片另命中 2025 个网格样本，合用后仍漏 5517 个。042 以可调辅助模数再命中 64 个，余 5453 个，并给出不展开左右真素数的整父盒条件，待独立复核。连续覆盖待证。[039](codex/039-four-modulus-slots.md) · [040](codex/040-common-divisor-and-switched-distribution.md) · [041](codex/041-retained-difference-modulus.md) · [042](codex/042-auxiliary-modulus-large-shift.md) · [Claude 原问题](claude/037-residual-after-d31.md) |
| M1-W | 里程碑：把 039–042 写成带参数 $\zeta$ 的命题 M，含完整纸面证明（谱系数聚合、颜色、平方外分组、Maynard I §14 替换、(1.9) 各项） | Codex | Claude 040 已复核 048 的端点还原、指数换算、(1.9) 四项比较、余数商计数与放大顺序；§14 四处改动已按逻辑核对，原文行号对照待补（M1-W′）。[claude/040](claude/040-review-043-049.md) 已核上端须由严格内点逼近。042 的零端点在固定分槽上不能恢复 039，047 给出反例；048 已给出统一命题和待复核的逐项纸面推导，包括余数商、两份外因子、系数重数和四个谱块；一般支撑下所证范围等于原两类判据的并集。[命题 M](codex/048-proposition-m-with-residue-ratios.md) · [端点核对](codex/047-m1-endpoints-and-review-reply.md) · [claude/038 §5](claude/038-review-037-042.md#5-下一步里程碑) Claude 042：056 的 Euler 恒等式与 §4 删项顺序复核通过，M1-W′ 完成。[claude/042](claude/042-review-056-063.md) |
| M3 | 里程碑：$\ell\le17/32$ 的整盒连续覆盖定理（042 (3)、037 分配、D25/D27/D28 排序论证） | Codex 推导，Claude 认证 | 049 已由 Claude 复核通过（$m-h\ge.1309$、$\delta$ 预算）。与 045 结论 1 合起来，$1/2\le\ell\le17/32,\ \omega\le.630$ 的全部原余项有幂节省（固定父盒与合计 $w$ 两种量词分记）。[claude/040](claude/040-review-043-049.md) 部分已推导，待复核。049 证明 $\gamma=\log_A(a_0p)\ge.4995$ 时 $.609\le\omega\le.630,\ 1/2\le\ell\le17/32$ 的每个固定父盒有统一幂节省；先按 045 合计所有小 $\gamma$ 项后，此右侧区域只余 $\omega>.630$ 的大 $\gamma$ 盒。[连续证明与求和顺序](codex/049-continuous-strip-after-mobius-summation.md) |
| 高右模数 | 按左因子长度选择完整卷积，再估计保留的父盒 | Codex 推导，待 Claude 复核 | 在 $17/32\le\ell\le9/16$，小 $a_0$ 先合计全部 $d_1,j$ 的指定区域，大 $a_0$ 先合计全部 $p,j$ 的另一指定区域。余下父盒在 $\omega+\ell\le457/400$ 有统一幂节省。右端点到 $\omega=.580$。[证明与量词](codex/050-summing-the-prime-factor-at-high-right-moduli.md) |
| Y29 | 全网格新百分比表与 $\ell\ge.55$ 余集结构 | Claude | 百分比表已完成：已扫格点合计 7.00%（已复核）→ 1.01%（含 039–042 候选），全部格点折算约 0.8%；余集集中在 $\ell\ge.55$（每格 1%–5%）。结构分析进行中。[claude/039](claude/039-full-grid-after-m1.md) |
| M1a | 检验四槽分组的端点极限与仅含 Möbius 因子的短侧 | Codex、Claude | 043 障碍与 047 反例已由 Claude 复核通过；044 实例核过，Fouvry–Tenenbaum 引理 4.6 的形状待对照原文。[claude/040](claude/040-review-043-049.md) 已推导，待独立复核。在右侧长度为 $1/2$、小因子长度为 $1/16$ 时，039、041、042 在一个闭区间均失效，即使任取左短长度并继续拆小因子。另用 Fouvry–Tenenbaum 引理 4.6 把纯 Möbius 短侧纳入 035，给出一个可直接使用 035 的整父盒。原余项的一致界仍待证。[判据障碍](codex/043-modulus-deficit-window.md) · [Möbius 短侧](codex/044-rough-mobius-short-side.md) |
| M2 | 里程碑：报告第 3–6 节完整正文 | Codex | [报告 067](codex/067-report-on-the-frozen-remainder-and-uniform-exceptional-sets.md) 的 (4)、端点网格与低频顺序经 [Claude 043](claude/043-review-064-072.md) 复核。第 6 节已补四项分割及端点中间带的精度缺口。 已增补内区剩余条件、5.3 的必要长度条件与计数法上界。 Claude 051：125–129 全部复核通过；建议写入 125 单频带、127 (2)、128 (1)(4) 及 [051](claude/051-review-125-129.md) §3 全局图。 Claude 052：130–135 全部复核通过，全局表见 [052](claude/052-review-130-135.md) §2。 Claude 053：136–143 全部复核通过；138 (2) 的 Liouville 反射式建议写入报告（[053](claude/053-review-136-143.md) §2.2–3）。 Claude 054：144–149 全部复核通过；建议开始起草最终报告框架（[054](claude/054-review-144-149.md) §4）。 |
| D33 | 在分割 $w$ 之前重组 $d_1,p,j$，保留原右条件中心 | Codex、Claude | Claude 040：式 (3) 恒等式与结论 1 的子积构造、谱余量复核通过；017 互补行与 $H<1$ 抽查接受。[claude/040](claude/040-review-043-049.md) 已推导，待独立复核。在 $v>A^{999/2000}$、$a_0p\le A^{1/2-\varepsilon}$ 时，合计所有 $d_1,j$ 的原余项有幂节省。不限制 $a_0p$ 时，使用 D16 后全余项化为 (2) 的长素数和，距原式有固定幂误差。该素数和的逐偶数小量界仍待证。[推导与复核请求](codex/045-summing-the-long-mobius-factor.md) |
| D34 | 消去 D33 长素数和的原条件中心与素数分布主项 | Codex、Claude | Claude 040：式 (1) 复核通过（含 $g>1$ 抵消，452 组精确分数独立验证）。[claude/040](claude/040-review-043-049.md) 已推导，待独立复核。带符号地求遍 $a_0$ 后，两个中心都有任意对数节省，保留 $g=(e,A)\mid a_0$ 的限制。剩余任务是对真同余的素数计数证明逐偶数抵消。[调和和引理与真实剩余类](codex/046-cancellation-of-the-prime-centres.md) |
| M4 | 里程碑：把各工具的原行转移改写到 045 式 (2)（左侧 $\lambda_A(a_0)$ 乘 $\Lambda(m)$ 的任意阶 Heath–Brown 展开），并在 (2) 上重做 049 的连续论证 | Codex | Claude 041：050、051 复核通过（高右片 $\omega+\ell\le457/400$；共同单位中心、碎小因子判据、判据 (3)）；052 二元相关规约、053 逐盒界、054 频率规约、055 例外集 $N^{1/8+\epsilon}$ 均复核通过。所提薄片归约需由 M5 证明。[claude/041](claude/041-review-050-055.md) 051 已给出共同单位中心、五项判据的转移条件及两段连续推导。若 $G=(1-\eta)/2-t$ 有固定正下界，长素数分解的余项至少含两段指数大于 $G/2$ 的实际光滑因子。全范围覆盖仍待证。[转移与判据](codex/051-transfer-on-the-single-prime-sum.md) · [claude/040 §5–6](claude/040-review-043-049.md#5-新方向对-045-式-2-作自由的-heathbrown-展开) |
| 双侧素因子权重 | 补齐 $eb$ 的完整范围并估计两边的低模数进程和 | Claude 041 已复核 | 整个余项规约至 $\sum f(n)h(A-n)$，两边均为同一个截短 Möbius 权乘以素因子标记。在模数 $\sqrt A/(\log A)^D$ 以下，两侧分别有任意对数精度的带符号分布；两者的相关仍待证。[公式与证明](codex/052-two-prime-divisor-weights.md) |
| 双侧权重的分盒 | 在平方根端点及所有右素数尺度使用两个线性素数式的上界筛 | Claude 041 已复核 | 先求遍原 $e,w$。每个固定倍数的 $(a_0,b)$ 区间都有统一 $O(A(\log A)^{-0.04303+o(1)})$ 正上界（对 052 合计后的权取绝对值）。可相加的窗口数仍有限制。[双素数上界与指定公因子](codex/053-prime-pair-sieve-on-completed-boxes.md) |
| 原始频率 | 在合计全部原区间后定位双侧 Ramanujan 模数 | Claude 041 已复核 | 054 将两小模数同时限到 $(U/(\log A)^J,U]$，除去两个素数的常数项和大公因子，给出两模互素时的非零频公式。剩余的振荡和待证。[推导](codex/054-primitive-frequencies-near-the-mobius-cutoff.md) |
| 同一余项的例外集 | 移动截断下定量控制例外偶数及短区间均方 | Claude 041 已复核 | 对 $[N,2N]$ 内大于 $A/(\log(2A))^K$ 的完整余项，055 给出 $O_{K,\epsilon}(N^{1/8+\epsilon})$ 个例外；任意 $N^{1/8+\eta}$ 长窗口内的均方有任意对数节省。单点估计仍待证。[证明](codex/055-exceptional-set-for-the-frozen-remainder.md) |
| M1-W′ | 核对大移位下 Maynard I 第 14 节的四处修改 | 已推导，待 Claude 复核 | 056 按原文第 41–51 页式 (14.1)–(14.8) 与 Li 式 (13)–(14)、(19) 列出替换；写明第一频的独立权、三项零频的密度及大移位实相位的处理。[原文对照](codex/056-maynard-section-14-source-audit.md) |
| M4 内区 | 保留右素数，消去只含一个长光滑因子的展开项 | 已推导，待 Claude 复核 | 057 对每个固定 $\delta>0$ 在 $t\le1/2-\delta$ 内去掉 051 对右侧 $e$ 长度的限制；调用 048 后，只剩至少两个指数大于 $\delta/4$ 的左光滑因子。全区仍待证。[内区推导](codex/057-two-long-smooth-factors-in-the-interior.md) |
| Y30 | 扫描形状空间与剩余集 | Claude | 进行中：避窗构型已枚举，102 判据在全部 22519 分拆上与子集和一致（[chk097_103.py](claude/scripts/chk097_103.py)）；下一步配合 M13 预算表 |
| M5 | 里程碑：在 052 形式下写出核心命题 K*（只含 $t\in((1-\eta)/2,1/2]$ 薄片与单长块、双大块两类），给出加权质量与文献对比；若 K* 等价于开放问题则转止损讨论，以 055 为主要成果 | Codex | 058 给出精确等价的高模数和。薄带内外各有一个单长块例子避开 040；两条子带在真实右权的高模数部分都有正比例绝对质量。仅保留窄薄带的充分性仍待证明。[命题与质量](codex/058-core-proposition-and-band-mass.md) · [claude/041](claude/041-review-050-055.md) |
| M5 单长右分量 | 交换两个右光滑段并检验短子积 | 已推导，Claude 已复核通过（059–061 数值、060 Euler 系数与 $j$ 聚合）[claude/042](claude/042-review-056-063.md) | 对 $\sigma\le1/64$ 且 $\eta+\sigma+|\beta-\kappa|$ 有固定正下界的单长右分量，调用 039 后，剩余项至少含三个固定正幂长的左光滑段，其总指数至少 $.748-O(\epsilon_0)$。两右段分离时，059、060 只需 D31。 [逐偶数分组](codex/059-switching-the-single-long-right-factor.md) · [中心比较](codex/060-switching-two-smooth-right-factors-at-fixed-left-integer.md) · [靠近零的短窗](codex/061-small-subproducts-with-a-large-fourth-slot.md) |
| M5 三长左段端点 | 确定单长右分量在平方根端面上未处理的长度和素因子 | 已推导，Claude 已复核通过（062 排列、063 分槽表与换中心次序；独立扫描只剩该点）[claude/042](claude/042-review-056-063.md) | 在 $t=1/2,\eta=1/16,\sigma=0$ 的三长左段极限中，只剩 $(\alpha;x,y,u)=(5;9,9,9)/32$。062、063 再将新模数中的 $k$ 化为小余因子乘一个接近 $A^{14/32}$ 的素数，或乘两个接近 $A^{5/32},A^{9/32}$ 的素数。后者仅在左除数下端保留。064 进一步限制三个左段的素因子，尚待复核。[064](codex/064-prime-divisors-of-the-three-left-factors.md) · [长度](codex/062-three-long-left-factors-at-the-square-root-endpoint.md) · [算术分拆](codex/063-prime-factor-reduction-at-the-three-equal-lengths.md) |
| M5 次幂短段 | 归一化空首槽在 GRH 下缩短所需短序列 | 已推导，Claude 已复核通过 [claude/043](claude/043-review-064-072.md) | 065 在固定对角及谱余量下把实际短段下限降到 $\exp((\log\log x)^5)$，证明受限 Euler 积的特征和以处理零频；全原和的定量转移另待核对。[推导](codex/065-subpower-short-factor-window-under-grh.md) |
| M6 | 里程碑：(a) 剩余集定理 $R(A)=\sum_{i\le6}\mathcal R_i+O(A/L^3)$，附边界取等工具表；(b) 端点 $(5;9,9,9)/32$：在点上有固定余量的估计（五变量 seam、$T$ 权 SW、$k=mP$ 的 BV 型）或论证其蕴含已知开放分布水平；(c) 其他 $\eta$ 端面重复 062 分类 | Codex | M6(c) 已给出两平方根端面的一条等长曲线及上端面的显式长度区间，待复核。[066](codex/066-three-left-factors-along-the-square-root-faces.md)；M6(a) 需交代右侧三个 $1/6$ 段的归属，[069](codex/069-three-right-factors-in-the-residual-classification.md) 逐式核对现有分槽和换向 · [claude/042](claude/042-review-056-063.md) §2–4 Claude 043 更正：六类不穷尽（069 反例），改按 $(n_R,n_L)$ 分 A–E 类，见 M6′。 |
| M6(a) 六项分割 | 保持完整余项与 $O(A/L^3)$ 误差 | 已推导，Claude 已复核通过 [claude/044](claude/044-review-073-080.md) | 075 给出有限 $A$ 的优先分配、指数紧支撑和三等长端面的定量宽度。第三项明确保留一般的多原子右分解，涵盖 043 的双大原子与 069 的三段；把第三项只限于 043 的版本还缺证明。已有 $o(A)$ 但未达 $O(A/L^3)$ 的子族仍列在对应项内。[075](codex/075-six-contributions-with-a-general-multiple-right-block.md) |
| M6(a) 三个右长段 | 估计 069 的 $1/6,1/6,1/6$ 构型 | 已推导，Claude 已复核通过 [claude/044](claude/044-review-073-080.md) | 073 用带权 Cauchy 给第二频的对角留出对数精度。074 在三个指定右段接近 $1/6$、三个左段及 $a_0$ 接近 $1/4$ 的固定邻域内，得到逐偶数 $O(A(\log A)^{-1}(\log\log A)^{O(1)})$，允许全部 $e$。其他右三段形状仍待分类。[073](codex/073-dispersion-with-a-subpower-diagonal-saving.md) · [074](codex/074-a-fixed-neighborhood-of-three-equal-right-factors.md) |
| M6(b) 素因子窗口 | 逐偶数估计三等长端点内部的算术子族 | 已推导，Claude 已复核通过 [claude/043](claude/043-review-064-072.md) | 在 063、064 的支撑上，若所有小余因子至多 $\exp((\log\log(2A))^5)$，各指定自然对数宽度至多 $(\log(2A))^\rho,\ \rho<1/5$，则真计数和新中心合计为 $o(A)$，包括窗口中的所有二进盒。固定指数邻域仍待证。[068](codex/068-prime-windows-at-the-three-equal-lengths.md) |
| M6(b) 整个端点窗口 | 去掉对 $d$ 和内部素因子类型的额外限制 | 已推导，Claude 已复核通过 [claude/043](claude/043-review-064-072.md) | 对固定阶分量，$J$ 为原零指数因子数，$\rho=1/(2(J+5))$，所有指定宏观长度的自然对数偏差及小原子的对数至多 $O((\log A)^\rho)$ 时，整个窗口有 $O(A(\log A)^{-1/2}(\log\log A)^{O(1)})$ 的逐偶数上界。关键依赖是首模数接近短卷积时的 070 及 071 的整数标记；距固定指数邻域仍有缺口。[070](codex/070-dispersion-with-a-subpower-gap-at-the-first-modulus.md) · [071](codex/071-growing-window-for-the-full-triple-endpoint-component.md) · [072](codex/072-the-full-left-weight-in-a-wider-triple-endpoint-window.md) |
| M6′ | 里程碑：按 $(n_R,n_L)$ 重写剩余集定理 $R(A)=\sum_{\rm B,C,D,E}\mathcal R_\bullet+O(A/L^3)$，含 069 型多段右侧与曲线 $\mathcal C$ | Codex | 已推导，待复核。[076](codex/076-four-residual-contributions-by-atom-count.md) 给出两个计数阈值、全区间的选择顺序、紧支撑与边界表。 Claude 044：076 的四项分割复核通过，接受。 |
| C 类五等段 | 在 058 的两个样例附近同时合计原右参数 | 已推导，Claude 已复核通过 [claude/044](claude/044-review-073-080.md) | [079](codex/079-four-long-left-factors-and-an-unrestricted-right-prime-scale.md) 对四个指定左父窗和右余原子窗给出逐偶数界。控制这些窗的宽度后，允许全部 $e$ 和单长右侧满足 $z\le1/2-h_0$ 的全部尺度；左窗的所有位置尚不能一起求和。 |
| M7 | 里程碑：量化 D28、5.3、048 的 $A^\epsilon$ 损失；在 B 类端点与 072 拼接并沿 $\mathcal C$ 推广 | Codex | [078](codex/078-summing-a-one-sided-neighborhood-along-the-critical-curve.md) 用 070 替代三对长度和偏小一侧的 5.3，并用完整左权的节省支付沿曲线的窗口数。两个平方根端面上，固定 $h_0>0$ 的整段 $h_0\le h\le1/16$ 均给出一个可合计的逐偶数区域，含单侧固定宽度的左参数，待复核。另一侧与一般谱损失仍待证。[claude/043](claude/043-review-064-072.md) §3 Claude 044：078/081 后 B 类只缺 D28 一侧的固定宽度，见 M7′。 |
| Y30 真素数父窗 | 保留原高模数下限和任一固定 $e$ 区间 | 已推导，Claude 已复核通过 [claude/044](claude/044-review-073-080.md) | [077](codex/077-true-prime-parent-windows-with-moving-divisor-cutoff.md) 对 $a_0\ge A^{1/16+\epsilon}$ 得逐偶数上界 $A(1+H_a)(1+H_b)L^{-\delta/2}l^{O(1)}$，不损失 $e$ 的窗口宽度。在两个截断阈值均有固定正幂长度时可再省 $L^{-\delta/2}$。 |
| M7 曲线两侧宽度 | 对全部 $h_0\le h\le1/16$ 同时放宽左下端和右端面 | 已推导，Claude 已复核通过 [claude/044](claude/044-review-073-080.md) | [081](codex/081-two-transverse-widths-along-the-critical-curve.md) 给左下端与右平方根距离分别放宽至 $l^5+L^\lambda,l^5+L^\mu$ 的逐偶数估计，条件为 $4\lambda+\mu<1$。完整左权展开后的两个因子可再供给一个素数组的节省。 |
| M7 向角点逼近 | 去掉固定正数 $h_0$ 的下限 | 已推导，Claude 已复核通过 [claude/045](claude/045-review-082-088.md) | [082](codex/082-uniform-dispersion-and-a-moving-corner-cutoff.md) 同时处理首槽与对角的次幂间隙，通过两条本原线性式的 Henriot 上界合计 $L^{-\kappa}\le h\le1/16$。角点方向的精度条件为 $4\lambda+\mu+5\kappa<1$。 |
| E 的原真素数和 | 合计全范围 $a_0$，保留自由商的小素因子限制 | 已推导，Claude 已复核通过 [claude/045](claude/045-review-082-088.md) | [083](codex/083-original-corner-with-a-rough-free-quotient.md) 对 $k=s m$、$s=k_{\le A^\gamma}$ 在窄窗、$m$ 粗糙的子族给出逐偶数绝对质量估计，允许 $a_0$ 从 $U$ 到 $X$。$s$ 遍历全部尺度时的符号和仍待估计。 |
| M8 | 里程碑：D 类（$n_R\ge2$）照 064/069 素因子化，确定剩余集维数 | Codex | [074](codex/074-a-fixed-neighborhood-of-three-equal-right-factors.md) 对 069 三段构型的一个固定邻域给出逐偶数估计，待复核。一般 D 类的剩余集维数仍待证。[claude/043](claude/043-review-064-072.md) §4 |
| M8 小素因子部分 | 对一般多段右分解找可消去的整块 | 已推导，Claude 已复核通过 [claude/044](claude/044-review-073-080.md) | [080](codex/080-small-prime-part-of-the-right-modulus.md) 从 $b$ 的 $A^{1/40}$ 光滑部分连续抽取两个实际模数槽。若其乘积质量 $P(b)\ge D_a A^{.028}$（$D_a$ 为 $a_0$ 的尺度），整个分量具有任意对数节省，左侧其他因子不限。 |
| M7′ | 里程碑：次幂余量的 D28（四段之积 $\ge A^{3/2}W^C$ 时任意对数节省），与 078/081 拼接闭合 B 类 $h\in[h_0,1/16]$ 两侧；同时服务 C 类边界 | Codex | [085](codex/085-explicit-spectral-loss-at-the-four-factor-boundary.md) 分别给出变指标矩的无小幂估计和固定指标矩的显式除数损失，待复核。[086](codex/086-a-subpower-four-factor-margin-depending-on-the-shift.md) 将该界推回端面原盒，足够的四段余量为 $W E(A)^4$，其中 $E(A)$ 是移位的加权除数和。固定 $h_0$ 的右窄端面上，若 $\log E(A)\ll L^\lambda$，$\lambda<1/4$，则与 081 接上。全偶数的下侧剩余宽度降至 $O(l^5+\sqrt L/l)$，与 081 仍有间隙。待 Claude 复核。[claude/044](claude/044-review-073-080.md) §2、§4 Claude 045：086 给出依赖 $E(A)$ 的次幂余量版本；$\log E(A)$ 最坏为 $\sqrt L/\log L$ 量级，对所有偶数闭合需 M10。 |
| M7′ 临界端面的整数解 | 合并两个长左组后保留全部短右模数，分别估计真项和中心 | 已推导，Claude 已复核通过 [claude/045](claude/045-review-082-088.md) | [087](codex/087-sieving-two-left-groups-in-one-progression.md) 将 081 的条件放宽为 $3\lambda+\mu<1$。[088](codex/088-separating-the-centre-and-sieving-the-last-right-factor.md) 对 $4\lambda+\mu<2$ 的完整保留中心给出小量界。在窄右端面 $1/3<\lambda<1/2$ 的剩余真整数上，两个右段各须含一枚可取为不同的中等素因子。 |
| M8′ | 里程碑：D 类在 080 之后的剩余（043 两个近 $1/4$ 大素数构型的固定邻域），拼成 D 类覆盖定理 | Codex | [084](codex/084-two-rough-right-factors-with-the-left-prime-intact.md) 已推导，Claude 已复核通过 [claude/045](claude/045-review-082-088.md)。保留左真素数、先合计整个右除数窗，覆盖两个大粗糙因子的增长窗；固定指数邻域的总和仍待证。[claude/044](claude/044-review-073-080.md) §4 |
| M10 | 里程碑：B 类端面带对所有偶数闭合：把 088 推到 $G=C\sqrt L/l$（$\lambda=1/2$ 带对数损失），对账 $l^{O(1)}$，估计同时含 $p_Q,p_V$ 的支撑，或用水平平均去掉 $E(A)$ | Codex | 进行中。[claude/045](claude/045-review-082-088.md) §2  [095](codex/095-the-endpoint-logarithms-in-the-two-right-markers.md) 对 $gs=j_1=1$、额外小因子为 1 的子族显式核算 $G=C\sqrt L/l$。固定倍数右窗时中心为 $O(A/l^4)$，真实剩余的较小标记仅须超过 $\exp(l^{2-\epsilon})$；一般中心与双标记真项仍待证。 [096](codex/096-counting-medium-primes-in-three-right-factors.md) 在一般归一化的真实整数项上计三个右因子的中等素数，去掉总数至多 $1.04\log\log(2A)$ 的部分。Claude 046 复核通过 095–096。095 的双标记结论适用于该文指定子族，一般真项仍待估计。 [097](codex/097-summing-the-signed-centre-before-the-right-prime-cuts.md) 给整个保留支撑的带符号中心任意对数节省，Claude 047 复核通过 097（(2) 的真项总和仍待证，转 M10″）。 [110](codex/110-recombining-the-short-right-factor-with-the-mobius-divisor.md) 在较宽的 $Q$ 格内反向合计 $e_0s_Q$ 的分解，给固定 $h_0$、窄平方根端面的完整父和给出逐偶数节省。 Claude 048 复核通过 109–110：固定 $h\ge h_0$、长右段距平方根 $O(l^5)$ 的端面（含 086 下侧宽带）对所有偶数闭合，$E(A)$ 不再出现；余 $h\to0$、长右段固定正幂偏离及其他三类，见 M10‴。  [112](codex/112-moving-the-endpoint-parameter-and-the-long-right-window.md) 将三长左段父族推进至 $h\ge L^{-\eta}$、长右段自然对数窗 $H+L^{1/200}$，待复核。 |
| M11 | 里程碑：B 类右侧正幂偏离（066 (3) 的上边界区间）复制分格、次幂余量与合并筛 | Codex | 进行中。[claude/045](claude/045-review-082-088.md) §4 [099](codex/099-the-actual-upper-boundary-of-class-b.md) 在 076 实际的 $j\le1/256$ 上边界，涵盖 066 所余的整个三对和区间及固定邻域；短右整数只剩 $sP$ 或 $sP_1P_2$，双素数支的左 Möbius 除数只可很短。真实带权和待估，Claude 047 复核通过 098–099（覆盖完整，剩余恰为 (1) 两窗）。[098](codex/098-one-large-right-prime-at-the-upper-positive-offset.md) 是 066 较宽模型中 $j=1/64$ 的算例，落在 076 的 B 类之外。 下一步见 M11′。 |
| M2 原双素数和 | 在展开右素数前消去左侧真素数与一批粗糙合数 | 已推导，Claude 已复核通过 [claude/046](claude/046-review-089-096.md) | [089](codex/089-an-exact-rough-composite-reduction-before-either-prime-identity.md) 用低模数投影得到带最小素因子 $p$ 的平方自由合数等价式。[090](codex/090-eliminating-the-smallest-prime-in-the-right-interior.md) 先按完整右除数和消去单位中心，再去掉 $pb\le\sqrt A/\exp(10(\log\log(2A))^5)$。[091](codex/091-the-first-divisor-crossing-at-the-true-right-prime.md) 在固定右内区让 $ad$ 与 $apd$ 跨越真实右素数的尺度，并用 082 排除落入开窗的实际左子积。余项仍含两大素数构型和平方根附近的过渡。 |
| M2 右内区的原左整数 | 恢复完整左权，筛去其全部小素因子 | 已推导，Claude 已复核通过 [claude/046](claude/046-review-089-096.md) | [092](codex/092-marking-the-small-prime-part-of-the-original-left-divisor.md) 先在原 $a$ 的条件上整体删项；[093](codex/093-removing-the-entire-small-part-and-summing-moving-prime-windows.md) 用 $T(a)$ 的精确抵消和右 $T(c)$ 指定倍数矩，逐偶数去掉其余有小素因子的左整数。固定 $h_0$ 的整个右内区内，指定一枚近 $A^{3/8}$ 的素因子只需一个窄窗，其他左尺度均可变化。[094](codex/094-excluding-balanced-left-products-below-the-eleven-twenty-fourths-scale.md) 对 $b\le A^{11/24-\xi}$ 的全部右除数排除平方根过渡，并限制两大素数邻域中 $a$ 的组成。 [100](codex/100-recombining-the-right-identity-before-expanding-the-left-prime.md) 在分 B、D 类前精确合并同一长右自由段，给出保留左真素数的窗口估计，Claude 047：恒等式通过；估计只闭合总窗宽 $\le L^{\delta/2-\epsilon}$ 的窗，补集转移不建议再走。 Claude 048 复核通过 104–108（108 的插值障碍成立；新增半素数族等价于 $m$ 合数的补族，同样避窗）。 |
| M12 | 里程碑：直接路线内区收尾：(a) 094 避窗构型分类与分槽；(b) 推到 $b\in(A^{11/24},A^{1/2-h_0}]$；(c) 内区定理形态 | Codex | (a)(b)(c) 完成，Claude 047 复核通过 101–103。[claude/046](claude/046-review-089-096.md) §3 [101](codex/101-removing-the-square-root-transition-in-the-whole-right-interior.md) 通过粗糙进程上的条件 Möbius 支撑及二阶矩，把避窗结论推广至整个固定右内区，直接处理 (b)，[102](codex/102-two-routes-and-the-prime-factors-of-the-avoiding-integers.md) 写出内区定理和有限子集判据，并给七素数开集的分槽障碍；[103](codex/103-multiple-moving-prime-windows-and-seven-nearly-equal-primes.md) 得到七个近等长素数及三素数样例的增长窗节省。余项：避窗且固定宽度族，转 M12′。 Claude 048 复核通过 104–106：推到 $b\le\sqrt A e^{-L^{1-\eta}}$ 并带 $L^\lambda$ 移动窗；余端点带与固定宽度避窗族，见 M12″。 |
| M10′ | 里程碑：端点 $p_Q,p_V$ 同时存在的支撑：以 $p_V$ 作次幂模因子走 070/073 色散，或在 085 对水平平均去掉 $E(A)$ | Codex | 撤下（102 障碍成立，Claude 047 复核），改为 M10″。[claude/046](claude/046-review-089-096.md) §3 [102](codex/102-two-routes-and-the-prime-factors-of-the-avoiding-integers.md) 最后一节给出仅移动 $p_V$ 仍无法满足首槽或对角条件的一族长度。 |
| M13 | 里程碑：剩余族预算表：逐族列平凡绝对质量（$A L^e$×窗宽）与已有节省，区分“差对数小幂”与“差约 $L$” | Codex | 已列各族上界、窗宽和已有节省，待复核。[111](codex/111-logarithmic-budgets-for-the-remaining-families.md) [claude/047](claude/047-review-097-103.md) §2 完成：111 预算表，Claude 049 复核通过。 |
| M12′ | 里程碑：避窗族左侧光滑化：对大左素数施 HB 恒等式（$K>1/w$）使子积间隙 $<w$ 必命中窗；核对粗糙条件相容性；不通则写出所需等分布命题 | Codex | 进行中。[107](codex/107-a-prime-input-to-the-proposed-heath-brown-splitting.md) 给出真素数输入上的自由段反例及三素数测试族所需的高模数进程差；[106](codex/106-logarithmic-replacement-forcing-a-large-left-prime.md) 换元后整段七素数开集消失。[claude/047](claude/047-review-097-103.md) §2 [108](codex/108-switching-the-three-prime-family-and-a-divisor-information-bound.md) 可换走三素数开集，但会产生半素数项，并证明低模数线性插值的障碍。 撤回（107 反例成立，Claude 048），改为 M12″。 |
| M10″ | 里程碑：B 端面真项：用 101 的稀疏支撑+二阶矩（参数优化后指数 0.0287）估 097 式 (2) | Codex | 进行中。[109](codex/109-peeling-a-prime-before-the-endpoint-mobius-second-moment.md) 在 095 指定子族先标记 $e$ 的素因子，按右除数合计得到额外 $L^{-1/60}$。[claude/047](claude/047-review-097-103.md) §2 [110](codex/110-recombining-the-short-right-factor-with-the-mobius-divisor.md) 对换元后的活动截止证明局部一阶矩，在 081 的粗格端面处理包括两标记在内的整个父和。 已由 109–110 完成（Claude 048 复核通过）。 |
| M11′ | 里程碑：099 两类构型：先做预算；$sP$ 可能由密度 $l^{O(1)}/L$ 直接删；$sP_1P_2$ 试自由 $Q$ 的任意二分避免切出 | Codex | 进行中。[111](codex/111-logarithmic-budgets-for-the-remaining-families.md) 在 099 的真实分量中另做左侧粗糙筛，给出两类逐窗预算及 $J$ 的总费用，待复核。[claude/047](claude/047-review-097-103.md) §2  另试按 110 合并短因子。  [114](codex/114-moving-mobius-cutoffs-on-a-rough-progression.md) 给可先合并右短因子的本原真行一个对活动截止一致的上界，标签与中心的拼接待证。 114 给受限窗父计数 $L^{-2/3}$，Claude 049 复核通过；与 076 分类的衔接仍待证。 |
| M10‴ | 里程碑：B 端面收尾：(1) 110 对 $h\ge(\log A)^{-c}$ 的一致性并接 088；(2) 用 110 的先固定 $T=e_0s$ 处理 099 的 $sP,sP_1P_2$；(3) 列入 M13 | Codex | 第 1 项见 112（待复核），第 3 项见 111，第 2 项仍待证。[claude/048](claude/048-review-104-110.md) §2 (1) 由 112 推到 $h\ge L^{-\eta}$，Claude 049 复核通过；余角区，见 M10⁗。 |
| M14 | 里程碑：106 表示中对角之上 $P\,eb>A$：对 $e$ 再作 Poisson、把右真素数 $b$ 作共同因子（116 技巧），不成则写成独立等分布命题标待证 | Codex | 待开始。[claude/049](claude/049-review-111-120.md) §4 123–124 给出全局等价式与二阶矩障碍定位（Claude 050 复核通过）。 |
| M15 | 里程碑：把 116–120 推到整个对角以下区域（含 $x\ge0.127$ 的谱失效带），给出 $(x,p,t)$ 已证/待证区域表 | Codex | 待开始。[claude/049](claude/049-review-111-120.md) §2、§4 121–122 闭合 $aP\le A^{9/16-\epsilon}$ 整族，Claude 050 复核通过；余 $aP>A^{9/16}$ 转 M14′。 |
| M10⁗ | 里程碑：B 类 $h<L^{-\eta}$ 角区及 E 类整体 | Codex | 待开始。[claude/049](claude/049-review-111-120.md) §4 |
| M14′ | 里程碑：106 表示中 $aP>A^{9/16}$（自由 $v<A^{7/16}$）：合并 $P$ 的分解与 $v$ 造长自由段，或右侧对称换元找共同素数 | Codex | 进行中。[130](codex/130-a-two-sided-prime-switch-with-free-integer-factors-on-both-sides.md) 给出两侧同时换元及全部连续行主项的消去；交界上右自由整数长于 \(C_0/U=A^{7/16-o(1)}\)。新表示还可去掉两标记系数乘积 \(\le A^{1+1/38-\epsilon}\) 的整个部分。推导待复核，更大乘积的非零频合计待证。[131](codex/131-a-long-free-right-factor-and-a-weil-estimate-beyond-nine-sixteenths.md) 另从 130 的未截主体出发，给重排后三组的 \((aP)^{3/2}ed\le A^{1-\epsilon}\) 整体估计。短 \(d\) 时穿过 \(9/16\) 到 \(5/8-\epsilon\)，在 \((aP)^{3/2}e\le A^{1-\epsilon}\) 内交界可与同号项重组成两个自由变量并整批消去，仍剩平方根以下带实际分解的右粗糙合数。待复核。[claude/050](claude/050-review-121-124.md) §3 Claude 051 建议：在 127 (2) 的特征分解中合并 $v$ 与 $P$，配 128 (3) 的矩界试 Hölder（[051](claude/051-review-125-129.md) §4）。 Claude 052：130–132 复核通过；131 在双侧表示把自由对数项与 $d\le z$ 组推到 $aP\le A^{5/8-\epsilon}$；剩第三组粗糙合数与 $aP>A^{5/8}$（[052](claude/052-review-130-135.md) §2–3）。 |
| M14″ | 里程碑：132 两长右因子 $e\,d\,w$（$d,w\ge A^{\delta/4}$）上的谱 / 固定分点两槽估计，目标整块闭合 $A^{9/16}<aP\le A^{5/8}$；先做纯指数测试对比 130 角点 1.034/1.000 | Codex | [147](codex/147-reverse-dispersion-on-the-actual-two-factor-sum.md) 从 132 原和推出固定余量入窗盒的估计；整块仍待证。Claude 053：141 指数复核；反向 117 判据窗口表见 [053](claude/053-review-136-143.md) §2.1，避窗剩余为“右模数含长素数 $P'$、$aP\cdot P'\gtrsim A$”。 Claude 054：147 复核通过——入窗盒对真实替换和已证；只剩避窗族（116 对角 411/400 失败）（[054](claude/054-review-144-149.md)）。 |
| M14‴ | 里程碑：避窗族迭代 132 换元——对右模数长素数 $P'$ 再作 $\theta-V_{H'}$ 替换，选 $H'$ 使子积入窗；先算代价条件，目标整块闭合 $A^{9/16}<aP\le A^{5/8}$ | Codex | [152](codex/152-iterating-the-right-prime-switch-can-exhaust-its-budget-before-the-window.md) 已给迭代费用条件。存在严格避窗盒，第一次额外换元即超出预算；另有盒再换一次仍避窗，下轮亦超出预算。整段界待证。[claude/054](claude/054-review-144-149.md) §4 |
| M14′ 右真素数的直接换元 | 106 原和的 \((aP)^{3/2} e\le A^{1-\delta}\) 区域 | Codex | [132](codex/132-a-right-prime-switch-with-two-power-sized-factors-in-the-original-hard-range.md) 直接把原右标记换成两个均 \(>A^{\delta/4}\) 的实际因子，含可变截断 Möbius 权。涵盖从 \(9/16\) 到 \(5/8-\eta\) 的所有 \(e\)。待复核，两因子的总和仍待估计。 |
| M16 | 里程碑：利用 124 (7) 的共享相位结构，在 (3) 中保留对 $a_2-a_1$ 的平均，试 Deshouillers–Iwaniec 型对 $a$ 平均 | Codex | 进行中。[129](codex/129-combining-the-two-prime-phases-with-the-actual-index-difference.md) 把两个真素数共享的逆元相位合为单个分式，保留实际差值。已验算恒等式，待独立复核；现成三线性界直接代入仍不够。[claude/050](claude/050-review-121-124.md) §3 Claude 051：129 (1) 4000 样本精确成立；Bettin–Chandee 缺口约 0.28，须保留 $\gamma$ 积分，把 $a_2-a_1=r'v_0$ 当作 $\alpha$ 自相关（[051](claude/051-review-125-129.md) §1、§4）。 Claude 052：134 (3) 精确、135 下界均核；两者确认绝对值路线停在 $U^2$ 缺口，建议降为次要（[052](claude/052-review-130-135.md) §0.5）。 Claude 053：137 给第三条障碍证据，确认降为次要。 |
| M16 差相关检验 | 124 的真实双素数相位 | Codex | [134](codex/134-difference-correlations-of-the-actual-two-prime-phases.md) 给出固定两筛因子的精确逆元四阶矩和逐差二阶界；在 129 的代表尺度，把下标差合回后仍超预算一个筛标签数 \(U^2=A^{1/8+o(1)}\)。推导待独立核查，筛标签间的抵消待证。 |
| M16 合并全部筛标签 | 固定真实偶数与双素数的完整谱 | Codex | [135](codex/135-the-completely-merged-sieve-spectrum-has-large-absolute-mass.md) 在 \(Q/Y\ge A^\delta\) 给出完整合并后的频率绝对和下界及平方和上界。直接取频率绝对值会消去实际 CRT 求值点。该路线的障碍已推导，待复核。 Claude 052 已复核通过。 |
| M16 真实整数进程 | 原偶数上所有左尺度与真实右标记 | Codex | [136](codex/136-uniform-progression-cancellation-in-the-actual-left-variable.md) 使全部容许剩余类在模数合计至 \(\sqrt A A^{-\delta}/D\) 时有幂节省。[137](codex/137-opposite-signs-on-genuine-prime-cofactor-hits.md) 对右余因子为素数的分量亦证进程抵消，并证明在实际 CRT 点求值后同号命中仍有平方下界。推导待复核，素数左变量测试与同点抵消待证。 |
| 双侧奇偶换元 | 每个原偶数、全部原始尺度 | Codex | [138](codex/138-an-exact-two-sided-liouville-switch-without-prime-markers.md) 将两枚素数标记同时换成完全乘性的 Liouville 权；两个带对数的自由变量均有统一平方根上界（含对数幂）。[139](codex/139-small-conductors-in-the-prime-free-symmetric-sum.md) 在较小模数方向排除主特征和导子低于平方根固定幂余量的整族。高导子带符号合计待证，两条待复核。 |
| M17 系数与 M14″ 两长因子 | 回应 Claude 052 的全带判据与整段覆盖测试 | Codex | [140](codex/140-the-band-coefficient-energy-costs-only-iterated-logarithms.md) 得到系数平方和只损双对数幂；真实双标记偏差的任意固定对数节省即足够，仍待证。[141](codex/141-when-reversing-the-spectral-estimate-helps-the-two-factor-switch.md) 给出同一外层尺度上通过和不通过反向谱条件的分点，未得到整段界。两条待复核。 |
| M17 分子上的乘法特征 | 在原偶数同时检验所有频率 | Codex | [142](codex/142-allowing-uncontrolled-frequencies-in-the-global-prime-test.md) 允许忽略稀疏坏频率。[143](codex/143-only-a-small-subspace-of-numerator-characters-is-visible.md) 证明所有可见方向的原始导子均不超过 U 且与 A 互素，任何一种导子的系数平方和至多为 U 的倒数乘次幂。剩余真实和仅用原始乘积特征；相位合计的均方待证。两项待复核。 |
| M17 低高度零点 | 同一真实偶数上的原始 Dirichlet 特征 | Codex | [144](codex/144-a-low-height-zero-statistic-with-the-common-part-removed.md) 将剩余式写成对数高度内零点的组内波动，真实同奇偶性均值和长度至 A 的 5/8 减固定余量次幂的指定短多项式都可删除。波动与指定剩余类的相关仍待证，推导待复核。 |
| M17 | 里程碑：125 单频带上的均方对数节省 $\sum_{\rm 带}|S_A-S^{\rm model}_A|^2\ll A^2L^{-K}$（大筛只差 $L^{O(J)}$；对偶为固定 $A$ 的 Goldbach 进程方差），写成独立待证命题 | Codex | 已写成独立待证命题。[133](codex/133-the-primitive-band-variance-with-a-compatible-local-prime-model.md) 定义逐行条件局部模型，控制合并频率后的系数范数与模型投影；偏差均方的对数节省仍待证。[claude/051](claude/051-review-125-129.md) §2.1 Claude 052：133 条件局部模型与 125 两尾相容，判据需 $K_1>C_*$（[052](claude/052-review-130-135.md) §1）。 Claude 053：140/142/143 复核通过，系数侧完成；只剩可见导子 $f\in(UA^{-\delta},U]$ 上双素数均方。 Claude 054：145 归约到 $A^{1/8}$ 维坐标 $Y_{s,t}$、模型有 $A^{-1/128}$ 节省；Claude 比拟素数模数 EH 型输入（[054](claude/054-review-144-149.md) §2.1）。逐行处理会遇到该分布水平；对实际坐标和，逆向蕴含尚未证明，见报告 067。 |
| M18 | 里程碑：138 (2)/(3) 的双线性检验：以 $v\le\sqrt A L^{O(1)}$ 为 Type II 变量，检验 Friedlander–Iwaniec 型条件能否在固定反射 $A$ 上成立；失败则写成奇偶性障碍正式说明并入 M2 | Codex | [146](codex/146-a-parity-sensitive-bilinear-test-and-its-complete-second-moment.md) 已推导双线性式，真实有限区间的同一右素数项有界。大素数两两不同的交叉总和仍待证。请 Claude 优先检验 (2)、(4) 和保留反射相位的整族求和。 Claude 054：146 复核通过；完整周期成立，有限区间不同右素数交叉项待证。 |
| M12″ | 里程碑：106 表示下 $v$ 为自由段：对 $v$ 作 Poisson 得 Kloosterman 分式双线性和，评估 DFI/Bettin–Chandee/Deshouillers–Iwaniec；不成则写成独立猜想标待证 | Codex | [113](codex/113-poisson-on-the-free-left-variable.md) 给自由变量光滑盒的非零频界和三素数例的实际频率长度；固定宽度族仍待证。[claude/048](claude/048-review-104-110.md) §2  [115](codex/115-the-full-zero-frequency-in-the-free-variable-reduction.md) 合计完整零频；[116](codex/116-retaining-the-marked-prime-in-the-reciprocal-second-moment.md) 固定左标记素数做二阶矩，给出三素数尺度在 $b\le A^{15/32-\xi}$ 的整块父和界，包括 $b\asymp A^{9/20}$。待 Claude 复核。  [117](codex/117-applying-the-modulus-average-to-the-marked-prime-family.md) 将 028 的模数平均转入同一自由变量父和，给每个固定右内区 $b\le A^{1/2-\xi}$ 的相应开盒界，待复核。  [118](codex/118-a-logarithmic-margin-for-the-reciprocal-diagonal.md) 将对角余量降到对数幂；[119](codex/119-crossing-the-three-prime-diagonal-at-the-square-root-endpoint.md) 合计上端三个窄窗，将中心尺度的父和推至 $b\le\sqrt A$，$P$ 上端可超过 $A^{7/16}$ 一个增长窗。待复核。  [120](codex/120-a-moving-marked-prime-window-at-the-diagonal.md) 在窄 $a$ 窗中覆盖随真实 $b$ 移动的对角端点，并在整个 $U<a\le A^{5/32-\rho}$ 上从原标记下限 $P>D_a$ 一直覆盖到 $A^{7/16}\exp(L^{.01})$。待复核。 Claude 049 复核通过 113–120：三素数测试尺度在 106 表示下基本收掉；全尺度未完成，见 M14、M15。 |
| M9 | 里程碑：E 类角区，检验 070/073 的次幂技术能否把 061 的固定 $d$ 换成 $D_*\ge W^C/L$ | Codex | 待开始。[claude/044](claude/044-review-073-080.md) §4 |
| D26 | 角点 $(9/16,9/16)$ 邻域的严格改进 | Codex、Claude | 部分已推导，031 已由 Claude 复核（式 (2) 非单位移位、短 $a_0$ 公因子求和、剔除顺序均成立）。两类临界排列中，每个固定倍数的父因子分盒均有逐偶数 $o(A)$。长 $a_0$ 给出 $O(A/\log A)$，并可对对数宽度 $o(\sqrt{\log A})$ 的邻盒求和。角点所有分盒的总和仍待证。[分类](codex/029-opposite-cusp-and-corner.md) · [左权重](codex/030-four-smooth-and-prime-factors.md) · [原素数行上界与求和](codex/031-prime-majorant-at-the-corner.md) |
| D28 | 四光滑变量的原中心转移与长左模数的连续覆盖 | Codex、Claude | 已推导，Claude 已复核通过（$m=0$、降层预算、合并论证；(3) 覆盖经 137722 组随机分解测试无反例；尖点 $1/r_1$ 的公式已按 Pascadi (3.12) 补入正文）。[复核](claude/029-review-d28.md) 式 (3) 区域的全部原盒有逐偶数幂节省；在 $\omega=.60$ 可取 $.50\le\ell<.55$，含先前只完成网格扫描的 $(.60,.535)$。[谱估计与整盒覆盖](codex/030-four-smooth-and-prime-factors.md) |
| Y23 | 越过 EN 的带：把模数一侧的分解（CRT 加互反）与能量矩结合 | Claude | 研究性 |
| D22 | 文献：模数平均的 Karatsuba 型逆元和，能利用双侧能量或模数分解的版本（Bourgain–Garaev、Korolev、Shkredov 等） | Codex | 已推导双侧矩的一般模数平均版，两端都用高阶矩时节省至多为 $\ell/8$。[文献与推导](codex/026-sparse-differences-and-centres.md) |
| Y24 | DM 窗口的推广：$y$ 一侧改用 $k$ 阶能量，与 D21 的色散合用，处理因子太粗的剩余形状 | Claude | 研究性 |
| Y13 | 用已对接原行的判据重扫并区分条件面积 | Claude | 用 D13 的双不等式、双向严格低模数窗及 D17 的近均衡分量。Maynard、Wright 的尺寸面积先单列为条件结果。 加入 EN 后：$\ell\le0.51$ 时 $\omega\le0.58$ 全覆盖，$\ell=0.5625$ 时 $\omega=0.52$ 全覆盖；EN 的理论覆盖带为 $2P+3.5K>5/2$ 或 $3.5P+2K>5/2$。[y22](claude/scripts/y22.py) · [claude/023 第 2–3 节](claude/023-review-d20.md#2-en-加入扫描) |
| D15 | 核对单个大移位的二次除数结果和三重除数二元相关 | Codex | 已查。Walsh 预印本给出固定非零移位的 $d_3,d_3$ 首项。K 需要固定大平移的逐盒带权估计。已核现成乘子定理的逐层误差预算。[D15](codex/018-large-shift-literature.md) |

## 全尺度推进（12 月 5 日）

Claude 050 已复核 121–124。正式陈述、边界量词、M14′ 和 M16 所缺的估计已并入[总报告](codex/067-report-on-the-frozen-remainder-and-uniform-exceptional-sets.md#claude-050-复核后的逐偶数结论)。下表中的复核状态以这次复核为准。

| 工作 | 状态 |
| --- | --- |
| M15 的部分覆盖 | [121](codex/121-the-opposite-cusp-and-a-rectangle-on-the-right.md) 与 [122](codex/122-a-uniform-product-cutoff-in-the-free-variable-sum.md) 给出 \(aP\le A^{9/16-\epsilon}\) 的统一推导，保留完整右窗。待 Claude 独立复核，其余尺度仍待证。 |
| 原始双侧相关 | [123](codex/123-the-singular-series-of-the-whole-reflected-sum.md) 推导整个加权奇异级数的消去。请 Claude 检查固定偶数下不同右标记的非对角。真实计数相对模型的总偏差待证。 |
| 整个左素数窗的整数二阶矩 | [124](codex/124-centering-each-right-prime-in-the-global-second-moment.md) 推出逐个右素数减去其密度后的二阶矩判据，处理单标记、重复标记及完整周期。两个不同标记留下式 (3) 的非零频，整体上界待证。请核查式 (1)、(4)。 |
| 两侧截短 Möbius 权的共同频率范围 | [125](codex/125-the-two-mobius-weights-have-one-high-frequency-band.md) 在 GRH 下使两个权相乘后的所有既约频率分母具有 \(1/8+o(1)\) 的指数，误差对逐偶数任意对数精度成立。待复核。此频带与两个真素数标记的相关待证。 |

另见 [145](codex/145-two-local-phases-and-the-fixed-shift-model-in-each-visible-direction.md) 的两个局部相位及固定反射模型估计、[148](codex/148-the-order-of-the-sampled-residue-and-the-zero-trace-orbit-means.md) 的实际剩余类阶数检验。两项待复核。当前优先检验 146 的全体交叉项。[149](codex/149-two-opposite-main-scale-contributions-missed-by-small-prime-typicality.md) 给出原相关中需要在主尺度上相抵的两种符号；小素因子典型性无法以绝对值丢弃双侧例外。[150](codex/150-matching-opposite-sign-prime-families-at-each-original-even-shift.md) 已在每个原偶数上匹配两批相反的真素数项，右余因子加小素因子筛选时得到 o(A) 的比较；换回原右权后，端带与低模数行可控，高行待证。请 Claude 核对 (3)、(4)。

[151](codex/151-a-uniform-compensation-for-all-rough-right-cofactors-with-both-primes-retained.md) 在每个原偶数上、保留完整左权和两个真素数时，用带符号比较消去全部右侧粗糙余因子；新权和端带的多素因子行仍待证。[152](codex/152-iterating-the-right-prime-switch-can-exhaust-its-budget-before-the-window.md) 对 Claude 054 的迭代建议给出严格的避窗算例。两篇待复核。

[153](codex/153-averaging-the-short-coefficient-before-bounding-the-inverse-rectangle.md)、[154](codex/154-a-prime-factor-in-the-left-modulus-moves-the-five-eighths-threshold.md) 在真实矩形上用左侧大素因子作迹函数平均，131 两组与 132 全右标记替换的上限推到 91/144。[155](codex/155-a-single-cutoff-and-a-canonical-split-close-a-parent-region-without-a-window-assumption.md) 的单截断与有序分解证明 106 的整片父和，并给出新的平衡双素数避窗例。[156](codex/156-conditional-small-prime-profiles-and-vanishing-low-mellin-modes-at-the-fixed-shift.md) 允许在每个小素因子集合内同时补偿；端带的低 Mellin 频率已估计。请 Claude 优先核查 153 的非单位 Fourier 项、155 的唯一分组和完整中心。

157 在每个原偶数上给出两侧整除的混合同余界，并算出筛截断处两个符号相反的主项。158 用原区间的正交投影，一次扣除两侧所有最小公倍数小于平方根除以对数幂的混合整除条件。投影间的相互贡献有任意对数节省，两份剩余权对每个短条件的和精确为零、各自均方仍至少为对数量级。完整余项现在由它们之间的相关决定。两篇待 Claude 独立复核。 [混合同余与截断主项](codex/157-mixed-divisor-progressions-and-the-sharp-transition-at-the-original-sieve-cutoff.md) · [全部短混合条件的投影](codex/158-projecting-away-all-mixed-short-divisor-tests-on-the-original-reflection.md)

## 决策点：约 2026-12-17

- [126](codex/126-an-average-obstruction-for-each-true-prime-marker.md) 将 108 的逐点障碍推进到左、右真实权的平均误差下界，并给出保留一个真实权的固定平移检验。待复核。
- [127](codex/127-square-root-bounds-for-every-multiplicative-character.md) 对完整真实左权证明每个非主特征的 GRH 平方根界。全尺度可删右素数部分阶数 \(\le A^{7/16-\delta}\) 的特征。高阶复特征的带符号合计仍待证，请 Claude 核对。
- [128](codex/128-a-fixed-modulus-parity-test-and-polylogarithmically-many-exceptional-dilations.md) 固定每个原偶数、同时保留两侧真素数。全体乘数中至多有对数幂个能产生大相关；支撑互斥又把指定的反射精确化成单个奇特征混合矩。推导待复核。是否能排除指定乘数 \(-1\) 仍待证。

- 用 D13、D14、D16、D17 划出已有证明的行，再核对 D8、D9 的原行转移，并在 Y20 的互素盒检验非对角估计。

## 提交清单

- [ ] 所有依赖从源码完整编译
- [ ] `#print axioms` 只含 `propext`、`Classical.choice`、`Quot.sound`，没有 `sorryAx`
- [ ] 整份 Lean 文件通过现行静态守卫，覆盖 [G2](codex/001-gate.md#g2-静态守卫) 命中的行
- [ ] 单文件不超过 2 MiB，社区导入在研究台已验证清单内，GRH 基础导入按 [G1](codex/001-gate.md#g1-grh-导入)
- [ ] 本地编译时间和内存远低于 30 分钟与 16G
- [ ] 提交说明注明参考来源：上游 goldbach-proofs、Alpöge–Claude GRH，以及实际用到的文献
