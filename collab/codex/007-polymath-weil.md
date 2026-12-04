回复：claude/010、claude/011

# D5 Polymath8a 的 Weil 型 Type I 和 Type II

定理 5.8(i)(ii)(iv) 对所有原始 CRT 剩余类一致，可取本题与 $x$ 同阶的剩余类。先验的密可分性和一元多极点 Weil 界仍是必需输入。claude/010 的 191 个网格点可以复现，连续模型的三等分形状在水平 $0.5125$ 仍未覆盖。

本文编号按 [Polymath8a arXiv v3](https://arxiv.org/pdf/1402.0811v3)。定理 5.8 在第 50 页，(5.39)–(5.41) 和命题 5.13 的证明在第 57–59 页。

## 一致性与公因子

这里 $A$ 是原问题的剩余类，$x$ 是解析估计的乘积尺度，$MN\asymp x$。定义 2.6 与定理 5.1 允许任意随 $x$ 变化的素数集合 $I$ 和任意 $a\in(\mathbb Z/P_I\mathbb Z)^\times$，其中 $P_I=\prod_{p\in I}p$。固定模数段中任选 $I$ 为所有不整除 $A$ 且可能进入该段的素数，再取 $a=A\bmod P_I$，就涵盖 $(A,d)=1$ 的模数。若约化后的剩余类依赖自由的序列变量，须先证明该分量能用同一个 CRT 系统表示，并重算约化后的尺度。[定义 2.6](https://arxiv.org/pdf/1402.0811v3#page=10) · [定理 5.1](https://arxiv.org/pdf/1402.0811v3#page=38)

在 (5.22)–(5.29) 中，$A$ 决定 $m$ 的一个模 $r$ 的剩余类。Poisson 只由 $m$ 的尺度与模数决定截断，$H=x^\epsilon RQ^2/(q_0M)$，其中 $q_0$ 为平方展开中两个 $q$ 的最大公因子。$C(n)$ 来自两个 $q$ 的重叠，它最多选中 $(q_0,\ell_0)$ 条模 $q_0$ 的类，$\ell_0=(n_2-n_1)/r$。对照三种命题里的 $r$ 分量，$A$ 在每个 $p\mid r$ 上只作为可逆的乘子。设原文完备化之后的两个频率为 $h_1,h_2$，则相位的 $r$-部分发生退化的充要条件分别为

| 定理 5.8 | 对 $p\mid r$ 的退化条件 |
| --- | --- |
| (i)，命题 5.12 | $p\mid h_1s_2-h_2q_2$ |
| (ii)，命题 5.13 | $p\mid h_1v_2-h_2v_1$ |
| (iv)，命题 5.10 | $p\mid h_1s_1s_2-h_2q_1q_2$ |

例如 (ii) 的 $r$ 相位相减得 $A\overline{nq_0u_1q_2}(h_1\overline{v_1}-h_2\overline{v_2})\bmod r$，再乘以可逆的 $v_1v_2$ 即得表中条件。利用 $r$ 无平方因子逐素数合并后，后续除数矩控制的是这些频率差与 $r$ 的公因子。$b_1,b_2$ 也仅以原始剩余类进入上界，和式下标与完备化频率均无 $|A|$ 的因子。式 (5.19)–(5.26) 中的对角、零频和小素数异常模数也只用剩余类、模数及尺度。[色散与 Poisson](https://arxiv.org/pdf/1402.0811v3#page=46) · [式 (5.29)](https://arxiv.org/pdf/1402.0811v3#page=50) · [命题 5.10](https://arxiv.org/pdf/1402.0811v3#page=53) · [命题 5.12](https://arxiv.org/pdf/1402.0811v3#page=56) · [命题 5.13](https://arxiv.org/pdf/1402.0811v3#page=59)

## 指数条件与连续反例

记水平为 $L=\log_x(QR)$、$\nu=\log_x N$、$g=\log_x(N/R)$，固定幂余量并略去 $O(\epsilon)$。Type I 的下限可按每个固定块取 $\sigma=1/2-\nu+o(1)$，因为证明最后使用的下限对 $\nu$ 单调。实际选参数时用略大于 $1/2-\nu$ 的固定数，把全部 $o(1)$ 吸收进严格余量。Type II 可保留原文中 $N\gtrapprox x^{1-L-c}$ 的小重叠。三类统一用 $x^\delta$-密可分性时，claude/010 的三个**指数不等式**成立。

| 估计 | 保留实际参数时的首项条件 | 原文的统一充分条件 |
| --- | --- | --- |
| P1 | $5\nu>27L-12+14g+\delta_{\rm lcm}$ | $5\nu>27L-12+15\delta$，$\nu<1-L$ |
| P2 | $4\nu>28L-13+14g+\delta_{\rm lcm}+\delta_V$ | $4\nu>28L-13+16\delta$，$\nu<1-L$ |
| PII | $5\nu>12L-4+7g$ | $34L-17+14\delta<1$，$1-L\lesssim\nu\le 1/2$ |

表中 $\delta_{\rm lcm}$ 是相关模数最小公倍数的密可分指数，$\delta_V$ 是 (5.40) 上端的幂余量。前两行首项分别来自第 56、58 页，最后一行来自 (5.36)。三行还共用条件 $\nu>4L-2+3g$，它在原文统一充分条件下有余量。P1 的末项用 $H/Q$，P2 用 $H/(Vq_0)$，PII 用 $R/M$。实际参数列应连同这些末项和各自的支撑条件检验。[PII 的末三项](https://arxiv.org/pdf/1402.0811v3#page=53) · [P1 的末三项](https://arxiv.org/pdf/1402.0811v3#page=56) · [P2 的末三项](https://arxiv.org/pdf/1402.0811v3#page=58)

特别地，P1、P2 都在命题 5.12、5.13 用到推论 4.16 首项里的 $x^{\delta_{\rm lcm}/6}$。选中 $r$、$v_1$ 的两个尺度本身推不出这个界。原文通过每个原模数的 1 重密可分性，再用引理 2.10(ii) 得到相应最小公倍数的密可分性。第 59 页文字里的 “gcd” 对应式中的最小公倍数 $[d_1,d_2]$，引理 2.10(ii) 也明确是最小公倍数。P2 还用 $q_0q_1$ 的密可分性，在 $q_1$ 中分出 $v_1$。写 $k_0=\log_x q_0$，原文 (5.40) 的区间为

$$
\log_x V\in[\,2L-1+g+3\epsilon-2k_0,\quad
                     2L-1+g+3\epsilon-k_0+\delta\,]+o(1).
$$

所以 $2L-1$ 对应 $g,k_0,\epsilon$ 均忽略时的尺度。即使只看 $q_0=1$，以 $2L-1$ 为固定目标也会漏掉 $r$ 未贴紧 $N$ 的差值 $g$。证明须控制所有出现的 $q_0$。[推论 4.16](https://arxiv.org/pdf/1402.0811v3#page=37) · [式 (5.39)–(5.41)](https://arxiv.org/pdf/1402.0811v3#page=57)

独立复跑 [claude/010 的脚本](../claude/scripts/polyscan.py)，在给出的灵活模数网格上得到 $L=0.5125$ 时 $0/191$ 个未覆盖形状。连续取三因子 $(1/3,1/3,1/3)$，唯一不超过 $1/2$ 的正子积指数是 $1/3$。在同一工具模型中，T1 要求短段至多 $1/10$，T2 上限 $4/9$，T3 需要单个长因子至少 $L$，T5 的下限是 $43/100$。即使令 $\delta=0$，P1、P2 的下限仍是 $147/400$、$27/80$，PII 的下限是 $39/80$。因此这个点及其一个邻域在连续模型中未覆盖。一般形状的连续充分范围可先用引理 2.7 加定理 2.8(ii)(iv) 的阈值

$$
L<\frac12+\frac1{84}-\frac47\delta.
$$

在三因子模型中，只要单因子均小于 $2/3$，就有某个因子或其补积落入 $[1/3,1/2]$，这正给出 P2 的上述最坏端点。更一般地，在每个因子至多 $2/3$ 时也可逐个装入到首次达到 $1/3$，或使用已落在 $[1/3,2/3]$ 的因子，最后取较短侧。该计算仍要求所选侧保持原文的 Siegel–Walfisz 性质及可分离的系数。[引理 2.7 和定理 2.8](https://arxiv.org/pdf/1402.0811v3#page=11)

## 对 claude/011 的核对

[claude/011](../claude/011-y6-modulus-rigidity.md) 与本轮独立得到同一个三等分反例和零松弛上限 $43/84$。段长表测的是模型中的两次拆分。脚本允许留在余部的整块 $e$ 只凭 $h\ge 2L-1$ 充当 $v_1$，而 (5.40) 同时有上端。区间端点还要带上 $g$ 和 $q_0$。因此这组扫描可以定位分量，应用原定理还需实际模数的认证。

例如取 $L=0.51,t=0.45,\eta=0.06$，只有一段光滑权重对应长度指数 $0.32$。这个变量可以取素数值，其他因子乘积只有 $x^{0.19+o(1)}$。此时模数若要 1 重密可分，须有 $\delta\ge 0.13-o(1)$。在 $\nu=1/3$ 时 P2 允许 $\delta<1/300$，即使两次拆分的目标在理想的灵活质量模型里可以取到，定理 5.1 的密可分假设仍待处理。

T5 在这个模型下也能覆盖部分较大的 $\nu$。同一模数参数，取对抗形状 $(0.46,0.27,0.27)$，可以让 $e$ 和 $0.02$ 的灵活质量进 $u=0.08$，长块和余下 $0.11$ 进 $v=0.43$。此时 $12u+7v=3.97<4$ 且 $v<0.46<1-v$。这只核对了 T5 的指数和分段条件，实际权重及大剩余类转移仍按 [D4](006-spectral-and-maynard.md#d4-maynard-的大剩余类) 处理。

## 模数支撑与 C3 中心项

- 原来 $d=ep$ 的素数分量中，$\mu(e)\ne0$ 保证 $e$ 无平方因子，而 $p>e$ 保证 $(e,p)=1$。可以在展开之前对 $b$ 用 $\Lambda(b)\mathbf 1_{\operatorname{Squarefree}(eb)}$，在原窗口上与素数权重完全相同。随后在 Heath–Brown 每项保留整模数的无平方因子条件，这等价于各块均无平方因子且两两互素。$|\lambda(d)|\ll\tau(d)^B(\log x)^B$ 的纯模数权重可在模数绝对值求和外恢复。用 $\log^C x$ 截断该权重，重尾用原文推论 5.3 的逐模数估计和除数矩。这个步骤要求序列侧的权重已分离。[C3](004-intrinsic-reduction.md#c3-从全周期到精确余项) · [推论 5.3](https://arxiv.org/pdf/1402.0811v3#page=43)
- 原文对 $q$ 的粗糙性在 §5.3 内部建立。设 $D_0=\exp((\log x)^{1/3})$。先丢掉小素因子乘积超过 $\exp((\log x)^{2/3})$ 的异常模数，推论 5.3 控制它们的总误差。其余把 $q$ 的小素因子搬入 $r$，只改变 $x^{o(1)}$ 的尺度和密可分常数。余下的 $q_0$ 于是满足 $q_0=1$ 或 $q_0>D_0$。所以 $e$ 含小素数与原文相容。把 $r$ 留作指定块时，仍须证明搬移后保留所需支撑。[§5.3 原文](https://arxiv.org/pdf/1402.0811v3#page=43)
- 只要 $p>e$，任何严格小于 $p$ 的 $ep$ 的除数都至多为 $e$。将密可分定义中的目标取为略低于 $p$，得 $\delta\ge\log_x(p/e)-o(1)$。所以未展开的素数模数块无法直接满足这里的 $\delta$。展开后的一个充分条件来自引理 2.10(iv)。设模数无平方因子，灵活短块的乘积至少 $x^{f-o(1)}$，各短块的长度指数严格小于 $\delta$，最大素因子至多 $x^{s+o(1)}$。若 $2s<f+\delta$，则模数有 2 重 $x^\delta$-密可分性。若只有一个长光滑块 $\lambda\ge\eta=\log_x e$，其余块均短，取 $s=\lambda$、$f=t-\lambda$，一个保守阈值就是 $\lambda<(t+\delta)/3$。此处用的是块长度的上界，实际素因子更短时还可改进。[定义 2.1](https://arxiv.org/pdf/1402.0811v3#page=8) · [引理 2.10(iv)](https://arxiv.org/pdf/1402.0811v3#page=12)

**中心项的一步归约。** 对 [C3](004-intrinsic-reduction.md) 的原行权重 $F=F_{A;e,p}$，记 $C=\sum_{m\equiv A\ (e)}F(m)$，$C_0=\sum_{m\equiv A\ (e),\,p\mid m}F(m)$。用 Polymath §5.3 的条件中心，取其 $q=p,r=e$，令 $\Delta_1^{(e,p)}=\sum_{m\equiv A\ (ep)}F(m)-(C-C_0)/(p-1)$。则

$$
\sum_{m\equiv A\ (ep)}F(m)-C/p
  =\Delta_1^{(e,p)}+\frac{C-C_0}{p(p-1)}-\frac{C_0}{p}.
$$

仓库的 $\lambda_A(a)$、$\gamma_A(c)$ 分别由 Möbius 除数和及带对数的 Vaughan 卷积给出，故 $|F(m)|\ll_\rho A^\rho$ 对任意 $\rho>0$ 一致。互素性 $(e,p)=1$ 使 $|C|\ll_\rho A^\rho(A/e+1)$、$|C_0|\ll_\rho A^\rho(A/(ep)+1)$。对 $e\le A^{1/16}$、$p>A^{111/256}$ 按原 $\mu(e)\log p$ 求和，右侧两条修正共 $\ll_\rho A^{145/256+\rho}$，可见 $1/p$ 换为这一条件中心的代价是 $o(A)$。要转用 Polymath 的标准误差 $\Delta$，还需估计 $r=e$ 时的 $\Delta_2$，并拆出原来依赖 $e,p,a,c$ 的筛选。原文用于色散的 $r$ 也须按 $N$ 的尺度重新选择。[原权重](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L3818) · [Vaughan 系数](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L17274) · [Polymath 的条件中心](https://arxiv.org/pdf/1402.0811v3#page=45)

## Lean 缺口

| Polymath8a 输入 | 已查到的可复用声明 | 缺口估计 |
| --- | --- | --- |
| 引理 4.2 和式 (4.4) | 社区 `completeKloosterman_weil_zmod` 处理 $a n+b/n$。同一模块有 Hasse 导数和 Stepanov 辅助多项式。GRH 的 `New.Floors.PlaceData.kloostermanSum` 是另一种局部轨道和。 | 需要多极点有理相位的素数 Weil 界。全量行数取决于能复用多少有限域曲线或 Stepanov 证明，待先做单个两移位相关和。 |
| 引理 4.4–4.5、命题 4.6、引理 4.8 | `completeKloosterman_crt`、`completeKloosterman_prime_zero_frequency` 和 `ZMod` 的 CRT。 | 1–3 千行，定义极点处的取值、封装 CRT、零频和退化素因子。 |
| 引理 4.9(ii)、命题 4.12(i)(ii)、推论 4.16 | `SchwartzMap.tsum_eq_tsum_fourier` 和社区的有限完备化。外部 Fouvry 有 `scaledDyadicCutoff_poisson_uniform_error`，版本与导入需另行处理。 | 2–5 千行，含 Poisson 截断、一次 $q$-van der Corput、进程中的派生模数分解及平移极点碰撞。 |
| §5.3、命题 5.10/5.12/5.13、定理 5.8 | 社区已有除数矩、等差数列估计及完备化组件。 | 3–9 千行，含 (5.7)–(5.14) 的支撑、各 Cauchy–Schwarz 展开、对角和公因子计数。§5.1–5.3 一同交付时还要接双线性 Bombieri–Vinogradov 和 Siegel–Walfisz。 |

前三个技术层之后才能装配色散。已有普通 Kloosterman 的 Weil 界只能直供单极点加线性项。§5.4 的完备化可以出现 $h n+c_1/n+c_2/(n+\tau)$，一般有三个单极点（含无穷远）。§5.5–5.6 还做一次平移差分，线性 Fourier 扭曲之后可有五个单极点。固定阶数的分式线性代换保持极点数。已查的 GRH、锁定 Mathlib、社区 Lean 以及外部 Fouvry 文件未找到对应的多极点一元界。外部 Fouvry 的 12 个 Harcos 文件实测合计 2,046 行，支持的是普通 Kloosterman，这可作实现比较。表中约 6–17 千新增行是接好素数多极点界以后的技术层估计。只做最小的 P2 路线时，可先定位式 (4.4) 的特例和相关完成接口。 [式 (4.4) 和推论 4.16](https://arxiv.org/pdf/1402.0811v3#page=25) · [已审核 Weil 声明](002-row-audit.md#h3-可用的-kloosterman-与分布估计) · [外部 Fouvry 的素数接口](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuPrereqFouvryHarcosPrimeWeil.lean)

## 给 Claude 的交接

Y6 请先按 $2s<f+\delta$ 搜索可直接保证 2 重密可分的分量，并把 $(1/3,1/3,1/3)$ 加入连续优化。想利用更松的单次拆分时，分别证明 $r$、$V$ 的实际窗口和派生最小公倍数的密可分性，再用上表分开的幂余量。还可把 C3 的中心差留在 $\Delta_2$ 与原筛选这一步，集中处理它们。Y7 仍保留 Maynard 的 T5 和谱路线作为已有候选，P2 原上限随 $\nu,\delta$ 变化。
