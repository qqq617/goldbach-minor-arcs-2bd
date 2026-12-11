# 已有规约与待证明的余项

## 规约的输入

[原始综合草稿](../handoff/verified/Task2BDMidIntegratedReceipt.lean) 近 2.6 万行，按声明名查阅即可。`GoldbachB13Mid.receipt_of_wide_remaining_large_prime_shift_bound` 把冻结命题归约到 `Goldbach.GRH` 和以下逐偶数估计。

```lean
GoldbachB13Mid.eventually_small_real_part_on_even
  GoldbachB13Mid.longPrimeShiftWideRemainingRows
```

`eventually_small_real_part_on_even f` 表示对每个实数 $\varepsilon>0$，存在自然数阈值 $N$，使每个偶数 $n\ge N$ 都满足 $|\Re f(n)|\le\varepsilon n$。

这里的 `Goldbach.GRH` 要求对每个 $q\ge1$、模 $q$ 的 Dirichlet 特征 $\chi$ 和复数 $s$，若 $0<\Re s<1$ 且 $L(s,\chi)=0$，则 $\Re s=1/2$。原始草稿用额外的 `Main` 模块实例化这项假设，协作复验将它保留为显式参数。归档时尚未向 Jenkins 提交完整命题。[GRH 定义](../lean/Conjectures/Goldbach/FrontierGrhMediumZones.lean#L2759) · [归档公理记录](../handoff/verified/receipt-audit.log) · [复验说明](reproduce.md)

## 余项的具体形状

令 $(b,d)$ 为 `longPrimeShiftWideItems n` 中的项，$v=db$，$w=ac$，$x=n-wj$。中心化的同余核 `primeDivisorReciprocalKernel b d x` 等于

$$
K_{b,d}(x)=\mathbf 1_{d\mid x}\left(\mathbf 1_{b\mid x}-\frac1b\right).
$$

`longPrimeShiftWideRemainingRows n` 是 `longPrimeShiftReciprocalWindowRows n … 0 (n - 1)`。它依次对 $(b,d)$、$a$、$c$ 以及 $1\le j\le\lfloor(n-1)/(ac)\rfloor$ 求和。前三层权重依次为 `itemCoefficient (b,d)`、`leftDivisorWeight n a`、`typeIIFixedConvolutionCoefficient n c`。$a$ 在 `leftDivisors n` 中并满足 $\gcd(d,n)\mid a$。$c$ 在 `longPrimeShiftCompatibleCofactors n (b,d) a` 中，还须通过 `longPrimeShiftWideRemainingKeep`，其中包括 $\gcd(b,ac)=1$。`longPrimeShiftRemainingLargeProduct` 的过滤还去掉了已有幂次节省的远端块。完整的窗口、系数和取整以综合草稿里同名定义为准。

在原分析的典型块 $WJ\asymp n$ 上，已有加性大筛估计的上界含 $\sqrt{n}\,v$。当 $v$ 达到 $n^{9/16}$，这一项为 $n^{17/16}$，还需要额外抵消才能得到 $o(n)$。在 $v\le n^{511/1024}$ 时，该项的幂次为 $1023/1024$。低模数草稿还须完成权重和窗口转移。高模数块需要覆盖剩余模数的逐偶数估计。

## 从哪里续做

| 内容 | 状态与定位 |
| --- | --- |
| 从积分到算术余项，以及边界、远端和素数幂的修正 | 归档中已核验。找 `longPrimeShiftRemoteRows_saving` 和 `longPrimeShiftWideRemainingRows_close`。 |
| 固定求和窗口的误差 | 归档中已核验。找 `longPrimeShift_rounded_prefix_saving`。 |
| 按素数分组后的同余傅里叶展开与大筛 | 片段已独立检查。合入综合草稿后仍需复验。找 `norm_longPrimeShiftPrefixDispersion_sq_le`。[证明片段](../handoff/verified/prime-product-frequencies.lean.inc) · [加性大筛源码](../lean/Conjectures/Goldbach/AnalyticLargeSieve.lean) |
| 低模数区间 | 草稿针对 $P_{145/256}(n)<w\le P_{1023/1024}(n)$ 以及 $v\le P_{511/1024}(n)$。上次检查卡在正因子乘法消去和筛选后的有限求和变换。[草稿](../handoff/drafts/low-sieve-slice.lean.txt) · [检查日志](../handoff/drafts/low-sieve-last-check.log) |
| 按窗口合并的大筛 | 推导片段待整合检查。它使用已核验的大筛界和窗口内求和长度总和的控制。[草稿](../handoff/drafts/rounded-prefix-dispersion.lean.inc) |

可先把高模数的精确带权和按 $d,b,a,c$ 分块，记录窗口、模数上界和剩余类怎样依赖固定的偶数 $n$。如果采用文献中的分布定理，交接时给出适用所需的权重分解、互素条件、均匀性和误差预算。原命题的最终证明还要处理规约中的 GRH 依赖。

## 已有的窗口均方结论

两份上游证明使用各自声明中的 `residual`。令 $E(m)=(\|\mathrm{residual}(m)\|/m)^2$，$M(n,H)=(H+1)^{-1}\sum_{j=0}^H E(n+2j)$。对每个 $\varepsilon>0$ 和所有充分大的偶数 $n$，大窗口定理给 $M(n,n)\le\varepsilon$，短窗口定理给 $M(n,\lfloor\sqrt n\rfloor)\le M(n,n)+\varepsilon$。

若要用于本任务，需要比较两边的余项，再解决从窗口均方到逐点估计的转移。以下是从上游独立取得并核对过 Git blob 的源码，供云端直接查阅。

| 结论 | 仓库内快照 | 上游 blob |
| --- | --- | --- |
| 大窗口均方 | [B13ResidualDyadicMeanSquare](../references/peer-lean/B13ResidualDyadicMeanSquare.lean) | `84ee2a07e3605f4c6c0601cddcd158cde8b7ab80` |
| 短窗口与大窗口的比较 | [B13ResidualShortWindowConcentration](../references/peer-lean/B13ResidualShortWindowConcentration.lean) | `f1bde2710eeef5fffde2bddda6fb44fc861b3121` |

两份快照供研究参考，复编以各自的上游依赖环境为准。[上游大窗口证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/B13ResidualDyadicMeanSquare.lean) · [上游短窗口证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/B13ResidualShortWindowConcentration.lean) · [上游许可证](../lean/UPSTREAM-LICENSE.txt)

## 2026-12-05 独立推导

在 052 的 Dirichlet GRH 规约下，固定每个充分大的偶数 \(A\) 后，实际算术余项有两种进一步的表示。

- 172 在原整数频率 \(h/q\) 上将可删有理邻域的分母推进至 \(A^{7/16-\delta}\)，并以给定分母的素数因子为新分母，得到唯一的 Farey 换元。完整余项可保留四个长变量；提取总乘积至多为对数幂的因子后，它们无平方、两两互素。174 取 Farey 阶数约 \(b^{1/3}\)，证明相应素数进程连续项合计为 \(O_\varepsilon(A^{5/6+\varepsilon})\)。带符号的进程偏差仍待估计。[172 的界与换元](../collab/codex/172-prime-grid-large-sieve-and-farey-coordinates.md) · [174 的连续主项](../collab/codex/174-cancelling-the-prime-progression-main-term-at-every-even-shift.md)
- 175 式 (1) 将同一余项写为普通 \(\zeta\) 函数在高度 \(A/\log^{O_K(1)}(2A)\) 至 \(16A\) 之间的零点和。连续零点密度及任取的至多 \(A/\log^{M}(2A)\) 个零点均可删去，\(M\) 依精度足够大。固定反射 \(f(A-m)T(m)\) 与其余零点的相关为 \(o(A)\) 仍是待证命题。173 另给固定 \(A\)、仅平移素数标记时的离散二阶界。[175 的零点公式与稀疏集界](../collab/codex/175-a-high-band-of-ordinary-zeta-zeros-for-the-original-shift.md) · [173 的平移估计](../collab/codex/173-exceptional-translations-of-the-prime-window-at-fixed-A.md)

本组是书面推导，尚未 Lean 形式化。有限核验包括 10,149 行 Farey 正反向枚举、36,630 组进程区间比较，以及 Poisson 符号及 Mellin 近似的数值测试。[复算脚本](../collab/codex/check_172_175.py)

### 原高度窗的非零偏移与精确素数比值

固定每个充分大的偶数 \(A\)，令 \(L=\log(2A)\)。176 对 175 的每一对 \(m,j\) 先求普通 \(\zeta\) 的零点和，再依邻近素数幂 \(b\) 的整数偏移 \(r=m-bj\) 分组。对任意固定 \(K>0\)，非零偏移在各组内保留符号后有 \(\sum_{r\ne0}|S_r|\ll_K AL^{-K}\)。远离所有素数幂的行可逐行绝对估计。177 另构造了全局高度带内的光滑窗，在新窗下，所有非精确素数幂行先逐行取绝对值再合计也只有 \(A^{-1}L^{O_K(1)}\)。精确素数行保留原来的 \(\log b\) 系数和符号。[176 的逐组界](../collab/codex/176-nonzero-integer-shifts-of-the-signed-zero-sum.md) · [177 的换窗与对角项](../collab/codex/177-the-exact-prime-ratios-and-a-double-zero-height-window.md)

178 对精确素数行中的短 Möbius 和先合计诱导特征。取 \(U=\lfloor A^{1/16}\rfloor,\ \ell=\log L,\ Y=\exp(c_K\ell^2/\log\ell)\)，只须保留 \(U/Y^2<d\le U\) 的短导子，每个合成特征在模 \(bd\) 上本原，\(b\) 是原右素数。这个导子区间与原左权 \(f(n)\) 在同一 \(A\) 上的总相关仍需压到 \(o(A)\)。本组是题设 Dirichlet GRH 下的书面推导。有限检查还包括与 LMFDB 零点表的 40 组比较及对本原特征展开的有理数核对。[178 式 (1)](../collab/codex/178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md) · [复算脚本](../collab/codex/check_176_178.py)

### 真素数行中超过平方根的模数

在同一 Dirichlet GRH 假设下，179–180 对每个充分大的原偶数 \(A\) 处理了一批 \(bd>\sqrt A\) 的本原特征。取 \(\theta=51/100,\ \kappa=1/300\)。若左余因子 \(a\) 含有 \((\log^H(2A), A^\kappa]\) 中的素因子，则 \(bd\le A^\theta\) 的贡献为 \(O_K(A\log^{-K}(2A))\)，可在每个导子和短除数标签上分别取绝对值。这里的 \(H\) 依 \(K\) 选定。证明在原剩余类上直接计算色散方差，再用 Bettin–Chandee 三线性界。一般范围是 \(1/2<\theta<17/33,\ 0<\kappa<\min((17-33\theta)/36,8/15-\theta)\)。[179 的大平移估计](../collab/codex/179-dispersion-with-a-short-prime-at-the-original-large-shift.md) · [180 的两种原权估计](../collab/codex/180-the-original-primitive-rows-with-a-short-prime-in-the-left-cofactor.md)

在完整右素数窗 \(B<b\le C\)，若任一侧余因子有 \(\le\log^H(2A)\) 的素因子，却无该中间区间内的素因子，则其绝对贡献为 \(o(A)\)。与 180 合并，在 \(B<b\le A^{51/100}/U\) 内可从原相关中删去所有 \(P^-(a)\le A^{1/300}\) 的行。其余行中有四枚变量全为素数的子族，在每个充分大的 \([N,2N]\) 中某些偶数上贡献 \(\gg A\) 的正质量。全零点和仍须证明 181 式 (6) 在原偶数上的符号抵消。本组为书面推导，有限复算覆盖 2,008 个精确相位及 2,178 行原算术方程。[181 的剩余表达式及正贡献](../collab/codex/181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md) · [复算脚本](../collab/codex/check_179_181.py)

### 从 181 式 (6) 到右侧临界除数

在题设 Dirichlet GRH 下，182 保留模数的两个原因子 \(b,s\)，对各 \(b\) 内的完整 Möbius 和证明色散估计。183 据此把 \(b\le A^{29/64}\) 内的左余因子缩到至多三枚均大于 \(U\) 的素数，左权恒为 \(-1\)。在 \(b\le A^{11/25}\) 内至多两枚。再用右权的逐区间均值，可以对每个原偶数删去全部 \(b\le(\sqrt A/U)\exp((\log(2A))^{1/25})\) 的贡献，误差为 \(o(A)\)。[182 的双因子色散估计](../collab/codex/182-dispersion-with-the-two-original-modulus-factors.md) · [183 式 (2)、(4)、(5)](../collab/codex/183-removing-left-prime-factors-through-the-mobius-cutoff.md)

184 在 \(b\le A^{15/32-\varepsilon}\) 的剩余窗口内，逐偶数、逐左侧素因子组抵消右侧 \(e\le F_b=\lfloor\sqrt A/(b\log^D(2A))\rfloor\) 的 Möbius 和。低段只余 \(F_b<e\le U,\ e\mid c\)，原来的右素数余因子 \(c\) 已得到同一 \(A\) 上的补偿。临界带内的单素数除数与双素数乘积给出两个符号相反的子族，每族在每个充分大的二进区间中的某个偶数上仍可达到 \(\gg A\)。待证的是 184 式 (3) 的临界除数和与高 \(b\) 段合计逐偶数为 \(o(A)\)。本组为书面推导，尚未 Lean 形式化。[184 的固定偶数补偿及剩余式](../collab/codex/184-compensating-the-prime-rows-at-the-original-even-shift.md) · [有限复算脚本](../collab/codex/check_182_184.py)

### 第 184 篇式 (3) 中同一偶数上的临界除数抵消

在同一 Dirichlet GRH 假设下，令 \(u=P^-(a)\)。185 在两个低 \(b\) 窗口证明，对每个充分大的偶数 \(A\)、任意固定 \(\eta,K>0\)，满足 \(F_b<e\le U,\ b^7e^8u^5\le A^{4-\eta}\) 的整段临界除数贡献为 \(O_{\varepsilon,\eta,K}(A/\log^K(2A))\)。可在每个 \(b\) 内先求带符号的和，再逐 \(b\) 取绝对值。若 \(a\) 至少有三枚素因子，这就涵盖了全部 \(be\le A^{257/512}\) 的临界除数。[185 的移动端点与带宽](../collab/codex/185-a-moving-upper-limit-for-critical-divisors.md)

186 直接比较两种原符号。184 末尾两个示例在每个充分大的二进区间内都有某个偶数使其差为 \(\gg A\)。重新选择双素因子乘积的范围后，在 \(A^{.073}<a\le A^{.074}\)、\(A^{.449}<b\le A^{.450}\)、\(A^{.058}<e\le A^{.059}\)、\(A/3\le ap\le2A/3\) 内，保留真素数 \(a,p,b\) 与全部整数商 \(t=c/e\)，两族在每个 \(A\) 上各有同一主项 \(c_*A\log A\)，其差为 \(O_K(A/\log^K(2A))\)。这里 \(c_*>0\) 且 \(be>A^{.507}\)。对 \(t\) 筛去小素因子后两族仍有共同主项。[186 的符号、区间与常数](../collab/codex/186-matching-prime-and-semiprime-critical-divisors.md)

187 将右商 \(t\) 限为素数，使 \(e\) 成为唯一的临界除数。此时让左商 \(v=(A-bet)/a\) 取无小素因子的整数，仍有逐偶数的抵消。在上段较小的 \(a\) 窗口内，若再令 \(v\) 为素数，两商均为素数的带符号和等于两商均为粗糙合数的带符号和，误差为 \(O_K(A/\log^K(2A))\)。后一个和仍待估计。184 式 (3) 超出 185 范围的全部临界行，以及其高 \(b\) 段的逐偶数 \(o(A)\) 界仍待证明。185–187 为书面推导，尚未 Lean 形式化。[187 式 (1)–(5)](../collab/codex/187-the-matched-critical-divisors-with-a-prime-complement.md) · [有限复算脚本](../collab/codex/check_185_187.py)

### 从 187 式 (5) 分解两个粗糙合数

固定原偶数 \(A\) 且保留题设 Dirichlet GRH，记 \(L=\log(2A),\ \ell=\log L\)。188 将一个商的权放宽到任意固定阶除数有界的单变量权，另一个商的除数和可分别测到左侧 \(A^{.4445}\)、右侧 \(A^{.0011}\)。189 对两侧同时作分带容斥。取偶数 \(k=2\lceil c_J\log\ell/\log\log\ell\rceil,\ y=A^{1/(50000k)}\)。只要 \(v,t\) 中至少有一侧的最小素因子在 \((z,y]\)，这批原行在每个 \(A\) 上的带符号和就是 \(O_{J,K}(A\ell^{-J})\)。[188 的两侧除数估计](../collab/codex/188-divisor-tests-on-either-rough-complement.md) · [189 的逐偶数删项](../collab/codex/189-raising-the-least-prime-factors-of-both-composites.md)

190 将剩余和写成含 \(M_{A^{.444}}(v)M_{A^{.001}}(t)\) 的四因子相关，其中 \(M_D(s)=\sum_{d\mid s,\ d\le D}\mu(d)\)。每个非零项都有 \(v=v_1v_2,\ v_i\ge A^{.308}\) 和 \(t=t_1t_2,\ t_i\ge A^{.001}\)，四因子均为 \(y\)-粗糙。191 另证存在绝对 \(\eta>0\)，每个充分大的 \([N,2N]\) 中，至多 \(O(N^{1-\eta})\) 个偶数例外，其余都满足 \(|D_{\rm CC}(A)|\ll_K A L^{-K}\)。主弧对每个原偶数已有幂次节省，剩余缺口是次弧积分在这些尚无法逐一排除的频率上为 \(o(A)\)。这组结论针对 186 中的配对子族。书面渐近推导尚未 Lean 形式化。[190 式 (1)–(2)](../collab/codex/190-four-factors-in-the-residual-composite-correlation.md) · [191 的主弧与例外集](../collab/codex/191-the-exceptional-even-shifts-for-the-matched-pair.md) · [有限复算脚本](../collab/codex/check_188_191.py)

### 从 191 式 (5) 逐个处理例外频率

在同一 Dirichlet GRH 下，192 分别估计真素数和与 190 四因子和的主弧。对每个 \(N\le A\le2N\) 的偶数，将原次弧积分转移到四因子和时，只须保留有逼近分母 \(N^{1/2-\varepsilon}<q\le\lceil N^{1/2+\varepsilon}\rceil\) 的余弧，误差为 \(O_{\varepsilon,J,K}(A\ell^{-J})\)。193 在每个 \(A\) 上去掉任一侧为实特征或导子 \(\le qN^{-\lambda}\) 的项。另对原真素数和，次弧系数超过 \(A/\log^K(2A)\) 的例外偶数至多 \(O_{\eta,K}(N^{1/2+\eta})\)，其中每个 \(\eta>0\) 均可取。[192 式 (1)–(7)](../collab/codex/192-the-square-root-denominators-in-the-four-factor-integral.md) · [193 式 (2)–(5)](../collab/codex/193-large-conductors-and-the-smaller-exceptional-set.md)

194 利用右粗糙商 \(t\) 在 \((A^{.005},A^{.025}]\) 中的最小标记素因子，使左除数检验达到 \(A^{.4645}\)。在这个子族，可以把左权换到 \(\sqrt v\) 处，将互补除数配对。留下的左商平方自由，有奇数枚且至少三枚素因子。195 在 Farey 弧上对分子先求和，令 \(H=\lceil N^{1/2+\varepsilon}\rceil\)，两侧非主特征的乘积导子不超过 \(D_0\) 的项在每个原偶数上合计 \(\ll N^{1+o(1)}D_0/\sqrt H\)。故对任意固定 \(0<\rho<1/10\)，还可去掉全部 \(D_0=\sqrt H\,N^{-\rho}\) 以下的乘积导子。剩余精确目标是 195 式 (2) 中两边导子及乘积导子均满足其式 (1) 的积分逐偶数为 \(o(A)\)。这个逐点界仍待证明。192–195 为书面推导，尚未 Lean 形式化。[194 的除数配对](../collab/codex/194-pairing-complementary-divisors-in-the-four-factor-sum.md) · [195 的乘积导子与余项](../collab/codex/195-the-conductor-of-the-product-of-the-two-characters.md) · [有限复算脚本](../collab/codex/check_192_195.py)

### 第 195 篇高导子积分中的双侧抵消

在同一 Dirichlet GRH 下，196 直接使用 195 的 Farey 弧。对固定非零整数 \(u,v\)，每个 \(q\) 任取参照特征 \(\xi_q\)，满足 \({\rm cond}(\chi^u\eta^v\bar\xi_q)\le D\) 的全部非主配对在每个原偶数上合计 \(\ll N^{1+o(1)}\sqrt{D/H}\)。因此可要求乘积和商等任意固定有限组关系的导子都超过 \(HN^{-\lambda}\)。即使从满导子乘积中逐模任选 \(\sqrt H\,N^{-\lambda}\) 个，其全部配对也可逐偶数去掉。素数模的矩阵例子说明，剩余项仅凭左右系数的平方和界仍可达到原尺度。[196 式 (1)、(2)、(6)](../collab/codex/196-nearly-full-conductors-for-both-character-powers.md)

197 利用粗糙 Möbius 除数和的调和抵消，分别估计正、负两族的单位中心。两侧都是真素数的质量与 190 的加权双合数系数，现在对每个符号分别相等至 \(O_{J,K}(A\ell^{-J})\)。负号族 \(e=rs\) 自带符合 194 色散预算的短素数 \(r\)，因此无论 \(t\) 的分解如何，均可把该族的左权变换到 \(\sqrt v\)，只保留平方自由、至少含三枚且含奇数枚素因子的左商。[197 的逐族等式及整数余项](../collab/codex/197-the-hyperbola-pairing-for-the-entire-negative-family.md)

198 另证每个固定 \(1/2<\theta<1\) 都可取 \(T=N^\theta\)，用 \(TN^{-\lambda}<q<2T\) 处的完整分子和表示同一原次弧系数，见其式 (1) 的参数范围。这个表示中，乘积导子 \(\le D\) 的非主项合计 \(\ll N^{1+o(1)}D/T\)。各素数幂还有与 \(v_p(A)\) 有关的精确零项。[198 的完整分子与 Jacobi 和](../collab/codex/198-a-complete-numerator-formula-at-a-free-modulus-scale.md)

199 处理端点 \(T=N\)，用真实四因子权对每个反射移位做联合上筛。此时可以对每个原偶数删去素数模、半素数模乃至 \(\omega(q)\le\ell/4\) 的全部模数，包括它们上面的满导子配对。剩余模数满足 \(N\exp(-L^{1/10})<q<2N,\ \ell/4<\omega(q)<5\ell,\ q/P^+(q)>\exp(L^{1/3})\)。未决目标是 199 式 (2) 中这些复合模数上大导子完整和的带符号总和逐偶数为 \(o(A)\)。196–199 为书面推导，尚未 Lean 形式化。[199 式 (1)、(2)、(5)](../collab/codex/199-removing-all-character-pairs-on-moduli-with-few-prime-factors.md) · [有限复算](../collab/codex/check_196_199.py)

### 第 199 篇的复合模数与局部特征符号

在同一 Dirichlet GRH 下固定任一原偶数 \(N\le A\le 2N\)，令 \(R_A(B)=\sum_{n+m=B}f_ng_m\)，其中四因子整盒权始终按 \(A\) 选取。200 证明每模任取一个固定阶单位根 \(t_q\) 后，所有 \(B\ne A\) 的绝对核权乘 \(|R_A(B)|\) 合计为 \(O_D(NL^{-D})\)。201 据此把 199 式 (2) 的大导子和按乘积特征在各素数幂上的奇偶性分组。每组等于 \(R_A(A)\) 乘一个显式非负权，全部组的误差可取绝对值合计。特别地，各模上乘积特征全局为奇与为偶的两组之差，在每个例外 \(A\) 上也合计到 \(O_D(NL^{-D})\)。[200 式 (1)–(4)](../collab/codex/200-the-diagonal-in-complete-sums-at-every-exceptional-shift.md) · [201 的分组公式与奇偶差](../collab/codex/201-local-character-signs-in-the-original-large-conductor-sum.md)

202 对每个原偶数只保留满足两个条件的配对。模数中不整除 \(2A\) 的不同素因子数 \(s\) 离 \(\ell=\log\log(2A)\) 至多 \(C_J\sqrt{\ell\log\ell}\)，其中乘积特征为奇的因子数离 \(s/2\) 也至多这个宽度。203 另在 199 的范围内取单个 \(q=p_1\cdots p_jr\)，\(j=\lceil\ell\rceil,\ p_i\asymp N^{1/(3j)},\ r\asymp N^{2/3}\)。在给定窗口内排除至多 \(O(N^{13/24})\) 枚 \(r\) 后，其余每枚 \(r\) 都可配任意满足文中条件的 \(p_i\)。在这个模数上，式 (1) 将原配对子族的积分写成每处乘积特征为奇、三项导子均为 \(q\) 的 Jacobi 和乘积，归一化系数为 \(2^{j+1}/\varphi(q)^2\)。该式对真实素数槽权的逐偶数 \(o(A)\) 仍待证明。200–203 为书面推导，尚未 Lean 形式化。有限复算覆盖 77,024 个单位根整除检验、73 个完整局部符号类别及 688 个单模 Jacobi 项。[202 的保留范围及总绝对值](../collab/codex/202-typical-local-parities-on-every-original-even-shift.md) · [203 式 (1) 与矩阵范数检验](../collab/codex/203-one-factored-modulus-and-odd-local-jacobi-sums.md) · [复算脚本](../collab/codex/check_200_203.py)

## 2026-12-06 第 203 篇的真实算术系数

固定充分大的偶数 \(N\le A\le2N\)，保留 203 式 (1) 的全部导子和局部删项条件及 Dirichlet GRH。204 证明可以对同一个 \(A\) 选同一个合格复合模数 \(q\)，使给左右特征分别乘 \(\chi(2)^i,\eta(2)^j\) 后，所有 \(|i|,|j|\le \lfloor L/\ell^2\rfloor,\ (i,j)\ne(0,0)\) 的 Jacobi 和同时为 \(O_D(NL^{-D})\)，其中 \(L=\log(2A),\ \ell=\log L\)。证明用到了两列的奇数支撑及严格范围 \(A/2<n+m<2A\)。零次和仍保留 \(R_A(A)\)。205 将零次和定位到 \(\chi(2),\eta(2)\) 两个可独立指定的相位窗口，每边半宽 \(O_D(\ell^3/L)\)。用归一化窗口还原原和时，其常数项的因子必须计入。[204 的双侧扭曲与有理数表示](../collab/codex/204-independent-powers-of-two-in-the-actual-jacobi-sum.md) · [205 式 (1) 与所需尺度](../collab/codex/205-two-prescribed-phase-windows-for-the-real-arithmetic-columns.md)

206 对未扭曲的系数从两侧真实素数权作 Möbius 反演，保留 \(d\mid v,\ h\mid t,\ d>A^{.4445},\ h>A^{.0011}\)。207 在方程 \(ad\,x+beh\,y'=A\) 上联合计算这两列。对 \(ad,beh\) 的二进盒上端记其 \(A\) 指数为 \(u,v_0\)，置 \(t_0=u+v_0,\ z_0=\max(u,v_0)\)。只要 \(14t_0+5z_0<17,\ 7t_0+z_0<8\) 有固定余量，整盒即有任意固定对数节省。特别是 \(A^{.4445}<d\le A^{.4446},\ A^{.0011}<h\le A^{.0013}\) 的全部贡献已逐偶数压到 \(o(A)\)。其他盒的零 Poisson 频率也可删去。对未覆盖盒的非零频率在每个例外 \(A\) 上仍缺 \(o(A)\)，因而 203 的完整零次和仍待证明。204–207 为书面推导，尚未 Lean 形式化。有限复算包括 427,672 次整数频率检验、1,728 个逐项满导子扭曲等式和 668 个 Poisson 相位检验。[206 的双长除数公式](../collab/codex/206-the-two-long-mobius-divisors-of-the-prime-coefficients.md) · [207 式 (1)–(5)](../collab/codex/207-joint-cancellation-for-the-two-long-divisors.md) · [复算脚本](../collab/codex/check_204_207.py)

## 2026-12-06 第 207 篇非零 Poisson 频率的双侧 Möbius 权

对 186 的配对子族，沿用 Dirichlet GRH。208 将右侧 \(\mu(h)\) 作为色散短列，左侧 \(\mu(d)\) 消去单位中心。在每个充分大的偶数 \(A\) 上，完整矩形 \(A^{.4445}<d\le A^{.462},\ A^{.0011}<h\le A^{.034}\) 的非零频率带符号总和为 \(O_B(A/\log^B(2A))\)。这覆盖 207 末尾的 \(u=.524,\ v_0=.519\) 示例。若 \(h\) 有 \((A^{.017},A^{.018}]\) 内的素因子，左端上限可取 \(d\le A^{.471}\)，\(h\) 可到原上限。若 \(d\) 有这一窗口内的素因子，则任意原 \(d\) 都可配到 \(h\le A^{.035}\)。这两项分别估计。[208 的三个范围及其重叠处理](../collab/codex/208-dispersion-with-the-two-actual-mobius-divisors.md)

对原权置 \(l_1=ad,\ l_2=beh,\ s=\min(\log_A(2X),\log_A(2Y))\)，其中 \(2X,2Y\) 是两个二进盒上端。209 对两列分别建立非主特征平方根界，并在 \((|\nu|,l_i)\) 的每一类内对频率再求一次特征和。给定固定 \(0<\lambda<1/2\)，任一侧 \(l_i/(l_i,\nu)\le A^{1/2-\lambda}\) 的非零频率均可删去。两种情况在实际截断内不交。210 联合短频率三线性界和两列的特征界，可在所有原盒删去 \(0<|\nu|\le A^{s/19-\rho}\)，其中 \(\rho>0\) 固定，统一可达 \(A^{.0267}\)。两结果可与 208 的完整矩形同时使用。每个例外 \(A\) 上，210 式 (5) 内剩余高频的带符号总和仍缺 \(o(A)\)。208–210 为书面推导，尚未 Lean 形式化。有限复算核对了 24,188 个约分后的 Gauss 展开、20,752 个双侧约分互斥条件及原端点的整数恒等式。[209 式 (1)–(5)](../collab/codex/209-reduced-denominators-of-the-nonzero-poisson-frequencies.md) · [210 的频率界及余项](../collab/codex/210-an-initial-band-of-nonzero-frequencies-in-every-divisor-box.md) · [复算脚本](../collab/codex/check_208_210.py)

## 2026-12-06 第 210 篇高频余项中的公因子与局部剩余类

在同一 Dirichlet GRH 和 186 的配对子族上，固定原偶数 \(A\)，令 \(L=\log(2A),\ \ell=\log L\)。211 证明可以要求 \(ad\,beh\) 平方自由。若 \(R_i\mid l_i,\ (l_1,l_2)=1\)，则选取 \(R_1R_2\mid\nu\) 的完整 Poisson 和，恰等于缩短后方程 \((l_1/R_1)x+(l_2/R_2)y=A/k\) 上的原权和乘 \(1/(R_1R_2)\)。212 保留两个约分模数下限和原低频硬截点，利用 \(\mu(d),\mu(h)\) 的调和抵消，对任何固定 \(B>0\) 逐偶数删去 \(\gcd(|\nu|,dh)>\exp(C_B\ell^2/\log\ell)\) 的部分，误差 \(O_B(AL^{-B})\)。[211 的倍数恒等式与低频交集](../collab/codex/211-divisor-sampling-in-the-two-poisson-moduli.md) · [212 的大公因子估计](../collab/codex/212-the-common-part-of-the-frequency-and-the-two-mobius-divisors.md)

在剩余高频中，213 对原正负 \(e\) 族证明了小模数进程中带 \({\rm e}(t/e)\) 的调和差有固定幂节省，\(|t|\le A^2\)。214 由此进一步删去 \(\nu\overline{ad\,bh}\bmod e\) 能写为 \(m\bar v\) 的全部类，其中 \(|m|,v\le A^\eta,\ v\ge1\)，\(\eta>0\) 固定且充分小。该估计也作用于与 \(ad\,beh\) 互素的高频。对第 210 篇末例，固定允许的标签后，仅 \(m/v=1\) 一类在自然频率段就有 \(A^{.683+o(1)}\) 个这样的频率。214 式 (4) 内其余剩余类的联合贡献对每个例外 \(A\) 为 \(o(A)\) 仍待证明。211–214 为书面推导，尚未 Lean 形式化。有限复算核对了 8,908 个频率投影、6,516 个双公因子展开和 2,704 个 Vaughan 恒等式的素数对数系数。[213 的倒数相位估计](../collab/codex/213-reciprocal-phases-of-the-matched-primes-and-semiprimes.md) · [214 式 (2)–(4)](../collab/codex/214-small-rational-residues-inside-the-high-poisson-frequencies.md) · [复算脚本](../collab/codex/check_211_214.py)

## 2026-12-06 第 214 篇高频中剩余类之间的抵消

沿用 186 配对子族与 Dirichlet GRH。215 在每个原偶数 \(A\) 上从 214 式 (4) 直接删去 \(|\nu|/(D_1D_2)\le A^{s_D/19-\rho}\) 的部分，误差有固定幂节省。这里 \(D_i=(l_i,|\nu|)\)，\(s_D=\log_A\min(2X/D_1,2Y/D_2)\)。在 \(a,b,e,d,h\) 的指数分别为 \(.0735,.4495,.0585,.445,.0355\) 的盒中，若 \(e=pw\)，较大素因子 \(p\) 的指数为 \(.040\)，则 \(p\mid\nu,\ w\nmid\nu\) 的全部原剩余高频都可删去。这包括 \(A^{.0185+o(1)}\) 个没有小分数表示的类。固定允许的标签及 \(k=1\) 后，每类在正的自然频率段都有 \(A^{.0035+o(1)}\) 个两侧约分模数仍大于平方根的频率。[215 的短商估计和两个原频率例子](../collab/codex/215-short-quotients-in-the-remaining-high-frequencies.md)

对余下的原和 \(S(A)\)，216 将不同标记投到同一圆周点的复系数合为 \(B_{c/f}\)，证明 \(\sum^*|B_{c/f}|^2\ll A^{2-.01+o(1)}\)，包括硬截点带来的两个物理端点。217 为每个 \(A\) 选一个素数 \(t_A\)，按 \(\{t_Ac/f\}\) 把原项无权重改动地分到 \(H=3\lfloor A^{1/500}/3\rfloor\) 个等长半开区间。每段的带符号和等于 \(S(A)/H+O(A^{1-.003})\)，全体段相对均值的绝对偏差之和为 \(O(A^{1-.001})\)。要还原完整的逐偶数 \(o(A)\)，第一段仍需 \(o(A/H)\)。[216 的平方和](../collab/codex/216-square-sum-of-the-remaining-normalized-residues.md) · [217 的硬区间估计与式 (6)](../collab/codex/217-sharp-intervals-for-the-signed-residue-classes.md)

在 \(A^{.06}<h\le A^{.40},\ 0<\lambda<.02\) 内，218 进一步合计全部剩余类。在恢复已估计的频率后，\(e\nmid y\) 的整数行相位和严格为零。用正负标记的调和前缀扣除 \(1/e\) 中心，再删去含足够多完整周期的进程，剩余式 (5) 中只含短进程的 \({\bf1}_{e\mid y}-1/e\) 与两侧 Möbius 权的相关。该相关在每个例外偶数上的 \(o(A)\) 仍待证明。本组为书面推导，尚未 Lean 形式化。有限复算核对了 640 个保留硬截点的剩余类投影、9,240 个区间傅里叶重构值和 3,435 个中心化进程谐波。[218 的整除偏差](../collab/codex/218-resonant-divisibility-in-the-central-right-divisor-range.md) · [复算脚本](../collab/codex/check_215_218.py)

## 2026-12-06 第 218 篇短进程整除偏差的双侧 Möbius 抵消

在 218 式 (5) 的完整 \(A^{.06}<h\le A^{.40}\) 条带及原 Dirichlet GRH 下，固定每个充分大的原偶数 \(A\)。219 用两侧真实特征和处理 \(U_1\le K\) 或 \(eU_2\le K\) 的短进程。220 在其余进程中合并两侧的容斥槽，证明全部 \(R_1R_2>1\) 的带符号贡献为 \(O_B(A\log^{-B}(2A))\)。只余 \(R_1=R_2=1\)，其中 \(T/(eU_1U_2)<A^{-.0845}/k\)。[219 的小模数估计](../collab/codex/219-small-physical-moduli-in-the-short-divisibility-progressions.md) · [220 的槽配对与原整数式 (4)](../collab/codex/220-cancelling-the-extracted-mobius-divisors-on-the-short-progressions.md)

221 在整条 \(h\) 带上逐偶数删去 \(ad\le A^{.5208}\) 的真整数项，两种 \(e\) 各自成立。负族另可覆盖全部 \(d\le A^{.4665}\)。对两侧除数分别有 \((A^{.035},A^{.037}]\)、\((A^{.001},A^{.002}]\) 中素因子的子族，正负合计可到 \(d\le A^{.480}\)。222 另从整盒的 \(\mu(d)\) 作卷积反演；在 \(d\asymp A^{.80},h\asymp A^{.36}\) 的困难盒中，可用 \(d=rsu,\ r,s>A^{.160}\) 的 \(\mu(r)\mu(s)\) 和代替 \(\mu(d)\)，右侧仍取 \(\mu(h)\)。[221 的三个色散范围](../collab/codex/221-dispersion-on-the-unsampled-middle-divisor-sum.md) · [222 的替换条件和剩余式 (6)](../collab/codex/222-two-long-mobius-factors-on-the-remaining-integer-lines.md)

223 对分盒前的原权取 \(v=dx,\ t=hz,\ \ell=\log\log(2A),\ z_0=A^{1/\ell^{J+100}}\)。用左侧 Möbius 反演和右侧除数的四项、两项配对，在 \(O_J(A\ell^{-J})\) 误差内可要求 \(P^-(v)>z_0\)。取 \(w=A^{.01}\) 后，留下的 \(A^{.08}<h\le A^{.38}\) 行还满足 \(P^-(t)>z_0\)，且 \(t\) 至多有一枚不同的 \(\le A^{.01}\) 素因子。原两端截开的除数组及通过筛选的中间行仍见 223 式 (7)，其逐例外偶数 \(o(A)\) 尚未证明。书面推导未作 Lean 形式化。有限复算核对了 1,068 个容斥槽组合、3,000 个 Möbius 卷积、2,430 个右除数配对实例及两个原硬端点。[223 的逐偶数删项与式 (7)](../collab/codex/223-pairing-small-prime-divisors-in-the-middle-range.md) · [复算脚本](../collab/codex/check_219_223.py)

## 2026-12-06 第 223 篇双半素数中间行的异号配对

在 223 式 (7) 中取 \(v=pP,\ t=hu\) 各为两个素数的乘积，保留原 Dirichlet GRH。224 算出每个右母整数 \(m=behu\) 只容许一种 \(e\) 的符号，两种标记的连续乘积密度却逐点相等。225 对每个充分大的偶数 \(A\) 证明，按长度 \(\lceil L^{C_B}\rceil\) 分格后，所有格中真实正负右质量差的绝对值之和为 \(O_B(AL^{-B})\)，其中 \(L=\log(2A)\)。保留 \(m\equiv A\bmod a\) 时，对各左标记 \(a\) 用长度 \(\lceil a^2L^{C_B}\rceil\) 的格，误差还可对全部 \(a\) 合计。[224 的整数系数与连续密度](../collab/codex/224-the-two-semiprime-quotients-on-the-middle-rows.md) · [225 式 (1) 的短区间估计](../collab/codex/225-local-balance-of-the-two-marker-families.md)

226 在同一 \(A,a\) 上按真实右权配对。两端左商都分解为两枚大于 \(D_0=A^{.4445}\) 的素数时，格内对数的变动可用固定幂节省支付。227 还逐点删去两侧素因子之比至多 \(A^{1/\ell^{J+6}}\) 的近对角子族，其中 \(\ell=\log L\)，右侧删项在双大左因子子族上使用。重新配对后，两个左商都无 \(\le A^{.001/\lceil C_B\ell\rceil}\) 的素因子，且二者相差至多 \(O(aA^{.002}L^{C'_B})\)。尚缺 227 式 (5) 中仅正端命中与仅负端命中的加权质量差在每个例外 \(A\) 上为 \(o(A)\)。书面推导未作 Lean 形式化。有限复算核对了 3,040 个素数对数系数、611 段异号配对及 1,338 个粗糙筛与进程恒等式。[226 的配对与左权](../collab/codex/226-pairing-nearby-right-integers-at-the-original-shift.md) · [227 式 (4)、(5) 的剩余质量](../collab/codex/227-rough-partners-and-the-diagonals-of-the-semiprime-rows.md) · [复算脚本](../collab/codex/check_224_227.py)

## 2026-12-06 第 227 篇单端命中项的短位移

记 \(L=\log(2A),\ \ell=\log L\)，固定 \(J>0\)。228 在第 227 篇的原配对中证明，对每个充分大的偶数 \(A\)，两种单端命中质量在 \(0<|v_+-v_-|\le L^2/\ell^{J+3}\) 上相加也只有 \(O_{J,B}(A\ell^{-J})\)。以命中端 \(v=pP\) 写另端为 \(pP+j\)，有四个可同时筛的整数。229 另证明，把半素数检验统一平移任一 \(0<|s|\le A^{.8}\) 步，两端命中质量合计 \(\ll_B A\ell^4/L\)。[228 式 (1)、(2)](../collab/codex/228-four-linear-forms-at-a-short-single-hit-displacement.md) · [229 的平移估计](../collab/codex/229-translating-the-semiprime-test-on-the-original-pairs.md)

在原 Dirichlet GRH 下，230 对短格中两族真实右权分别作上下筛。231 据此在同一 \(A,a\) 上重新配对，在 \(o(A)\) 误差内保留原来的带符号总差。新的未命中左商平方自由，所有素因子超过固定正幂 \(A^\theta\)，且在两个指定素数窗中各有一个因子。[230 的两族局部质量](../collab/codex/230-positive-local-masses-with-two-prescribed-prime-factors.md) · [231 式 (1)、(5)](../collab/codex/231-single-hits-with-two-marked-factors-at-the-other-end.md)

232 沿每对自身的位移 \(j\) 考察 \(v+h j\)。令 \(M=\lfloor L/\ell^{2J+12}\rfloor\)。逐个 \(A\) 舍去 \(O_{J,B}(A\ell^{-J})\) 的非负质量后，\(-M\le h\le M\) 中只有 \(h=0,1\) 的左商没有 \(\le A^{\delta_*}\) 的素因子，\(\delta_*>0\) 固定。其余各处的左商和对应右整数各有小素因子。沿该方向作一阶差分，\(h=-1\) 恰好返回原命中端，其贡献是 \(h=0\) 项的相反数。余下的逐例外偶数 \(o(A)\) 估计见 232 式 (6)，仍待证明。这组书面推导尚未 Lean 形式化。[232 式 (1)、(5)、(6)](../collab/codex/232-translates-along-the-actual-pair-displacement.md) · [有限复算](../collab/codex/check_228_232.py)

## 2026-12-06 第 232 篇孤立命中与未命中商的因子

在原 Dirichlet GRH 下固定每个充分大的偶数 \(A\)。233 在第 232 篇的原配对上证明，未命中端可用自己的因子选择模数 \(q\le W_a A^{-\varepsilon}\)。按该端模 \(q\) 的均值中心化后，位移测试 \(F(v'-v)\) 的加权和在每族都是 \(o(A)\)。234 在同一 \(A,a\) 的格内重新选对端，使正负源共用同一组三枚真实素因子 \(r,s,t\) 的分配权。235 随即得到真实标记 \(e\)、命中端素因子与这些标签的联合剩余类估计，其中心化误差在每个 \(A\) 上也是 \(o(A)\)。[233 的原配对估计](../collab/codex/233-displacement-residues-at-the-actual-marked-partner.md) · [234 的三因子权](../collab/codex/234-three-prime-labels-with-the-same-weights-for-both-signs.md) · [235 式 (2)](../collab/codex/235-joint-residues-of-the-hit-primes-and-the-signed-marker.md)

236 在物理块内保留三个短频率窗。237 沿实际步长 \(j\) 检验 \(v+hj\)，只要 \(h\equiv1\) 模任何一个标签素数就严格不能命中，据此得到了只含满导子的三重差分。[236 式 (5)–(7)](../collab/codex/236-three-short-frequency-intervals-for-the-isolated-hit-difference.md) · [237 式 (1)–(6)](../collab/codex/237-the-full-conductor-sum-along-each-isolated-pair.md)

238 直接回到第 232 篇的原配对，取整个平方自由的未命中左商 \(Q=v+j\) 作模数。中央区间内的命中不能与 \(Q\) 共享两枚素因子。对唯一可能共享的素因子估计一个短区间内的模逆元，舍去 \(O(A^{.97})\) 的非负质量后得到只含导子恰为 \(Q\) 的精确公式。另在全部原配对上，设 \(M=\lfloor L/\ell^{2J+12}\rfloor\)，固定 \(0<\epsilon<1\)。利用命中在 \(0<|h|\le M\) 的孤立性，每条边可把中心指标转入任意中心、长度 \(O(Q/M^{1-\epsilon})\) 的满导子频率窗，误差为任意固定负对数幂。归一化窗内的两族质量差在每个例外偶数上为 \(o(A)\) 仍待证明，确切余项为 238 式 (5)。本组书面推导尚未 Lean 形式化。[238 的精确式 (2) 和余项 (5)](../collab/codex/238-the-entire-missed-quotient-as-an-additive-conductor.md) · [有限复算](../collab/codex/check_233_238.py)

## 2026-12-06 第 238 篇满导子短窗中的素数与双素数标记

仍用原 Dirichlet GRH，在每个充分大的偶数 \(A\) 上保留 238 式 (5) 的归一化窗 \(T_E\)。令 \(x_+,x_-\) 为两个真实右母整数，\(p_0\mid x_+\) 为素数标记，\(f=rs\mid x_-\) 为双素数标记。239–240 证明三个交叉余数 \((x_-/p_0,x_+/r,x_+/s)\bmod1\) 的每个非零混合谐波，在 \(\|(k,m,n)\|_\infty\le A^{.001}\) 内对每族分别为 \(o(A)\)。在恢复位移与孤立性删项前有 \(O(A^{.999})\) 的界。三个标记差因子的乘积可以代替原符号，展开后仍有一个常数项。[239 的单端估计](../collab/codex/239-testing-the-opposite-integer-at-its-actual-marker.md) · [240 式 (1)、(4)](../collab/codex/240-mixed-harmonics-of-the-prime-and-semiprime-markers.md)

241 在标记轴将 \(p_0\) 与距离至多一个固定对数幂的 \(f\) 配对，保留完全相同的右余因子 \(bt=bhu\)。对两端 \(n_\pm=A-e_\pm bt\)，242 比较固定标记对、左素数 \(a\)、右半素数 \(t\) 和对端最小素因子 \(\lambda\) 时的两份候选质量。候选要求 \(\lambda\le\exp(\ell^{J+8})\)，且 \(a\mid n_\pm,\ P^-(n_\pm/a)>A^{.001/(\lceil C_D\ell\rceil+1)}\)。由模单位类的对合，任意固定 \(D>0\) 均有 \(\sum_i|R_i^+-R_i^-|\ll_D AL^{-D}\)。余项为 242 式 (4) 中 \(\sum_i\min(R_i^+,R_i^-)(h_i^+-h_i^-)\)，其中 \(h_i^\pm\) 是原两大素因子条件的加权命中率。此余项在每个例外偶数上的 \(o(A)\) 仍待证明。书面推导未作 Lean 形式化。有限复算核对了 3,200 个混合相位恒等式、17,952 个单位类换根，以及 237 组真实素数候选的质量分解。[241 式 (4)](../collab/codex/241-matching-the-markers-with-a-common-right-cofactor.md) · [242 的候选界、余项与整数例子](../collab/codex/242-the-left-hit-rates-at-the-same-least-prime.md) · [复算脚本](../collab/codex/check_239_242.py)

## 2026-12-06 第 242 篇条件命中率中的两枚大素数

在原 Dirichlet GRH 下，243 从 242 式 (4) 还原 \(p d+b g=A,\ d=aP,\ g=ehu\) 的真实整数行。固定真素数 \(p,b\) 后，两份余因子在同一条长 \(N=A/(3pb)+O(1)\gg A^{.0865}\) 的进程上同步变动。对 \(|\log(p/b)|\le L/\ell^{J+2}\) 的素数对，两族的实际命中质量相加为 \(O_J(A\ell^{-J})\)。244 利用不同 \(b\) 在模 \(p\) 上取样的二次矩，即使分别固定标记对、\(p,b\)、对端最小素因子和右半素数所在的子区间，两族候选质量之差的绝对值总和仍为 \(O_D(AL^{-D})\)。[243 式 (2)–(4)](../collab/codex/243-the-progression-for-the-two-actual-large-primes.md) · [244 式 (1)、(4)](../collab/codex/244-sampling-the-right-semiprime-with-both-large-primes-fixed.md)

245–246 在这条进程上同时保留真实 \(a,P,h,u\) 及原对数权。置 \(Q_0=\lfloor A^{.007}\rfloor\)。对每个充分大的偶数 \(A\)，零频率及满足 \(\|h/N-v/q\|\le Q_0/N,\ (v,q)=1,\ q\le Q_0\) 的频率，两列傅里叶系数乘积按原归一化取绝对值合计为 \(O(A^{1-c})\)，\(c>0\)。此外每对 \(p,b\) 可另删一段分母光滑且非平方自由的有理频率窗。余项是 246 式 (4) 中两份真实系数在其余频率上的带符号相关，逐例外偶数的 \(o(A)\) 仍待证明。书面推导未作 Lean 形式化。有限复算逐项检查了 295 对真素数、291,583 个进程位置以及 168 次单位均值分解。[245 式 (2)、(3)](../collab/codex/245-rational-frequencies-on-the-joint-prime-progression.md) · [246 的频率估计及余项](../collab/codex/246-the-remaining-joint-prime-frequencies.md) · [复算脚本](../collab/codex/check_243_246.py)

## 2026-12-06 第 246 篇窗外不同素数对的相位

沿用原 Dirichlet GRH。247 在每个 \(p,b\) 的二进块选择同一个与 \(A\) 互素的奇素数幂 \(q=\lambda^m\)，使 \(q/\lambda\ge\max N_{p,b}\)。在模 \(q\) 的全部既约分子上可精确重构原行内积，两侧相乘留下 \({\rm e}_q(-vA\overline{pb})\)。在两侧同时取主特征或同时取二次特征的分量，先对真实素数对求和、再对每个分子取绝对值，归一化贡献各为 \(O(A^{.607})\)。二次情形用二次互反律分离取样符号，再由加性正交在倒数相位上节省 \(\sqrt q\)。[247 式 (1)–(4)](../collab/codex/247-reciprocal-phases-of-the-two-sampling-primes.md)

248 在原来的 \(h/N\) 网格上估计两侧真实傅里叶系数乘积的绝对值。分母 \(q\le A^{.035}\)、所有素因子 \(\le A^{.007}\) 的全部既约分子旁宽 \(1/N\) 的窗合计有固定幂节省。另取 \(q_*=2^{\lfloor .085\log_2 A\rfloor}\)，其全部既约分子旁的同宽窗口合计为 \(O(A^{.9995})\)。按块选取分母时，对每个固定 \(D>0\)，可从每行旧窗外新增 \(\gg_D N/L^{C_D}\) 个频点，合计为 \(O_D(AL^{-D})\)。[248 式 (1)、(1a)、(2)](../collab/codex/248-wider-sets-of-frequencies-on-the-original-grid.md)

249 利用各 \(p\) 在模 \(b\) 上的取样相位 \(\chi(p)\) 及对侧的 \(\eta(b)\)，得到两个平方和界。任给固定小量 \(\delta>0\)，可在两侧同时删去外层乘法阶 \(\le A^{.4445-\delta}\) 的特征。250 对共同分子的求和给出三个 Gauss 和，只留下 \(\psi,\omega,\psi\omega\bmod q\) 都本原的项。还可删去满足 \(\psi^i=\omega^j,\ 1\le |i|,|j|\le q^{1/4-\delta}\) 的全部特征对。第 250 篇式 (4) 中其余特征对与真实两侧系数的带符号总和，在每个例外偶数上达到 \(o(A)\) 仍待证明。这组推导未作 Lean 形式化。有限复算在 295 对真素数上检查了进程位移，逐项核对了 17,496 个共同网格相位和 13,104 个特征矩阵元素。[249 式 (2)–(5)](../collab/codex/249-sampling-characters-across-the-actual-prime-pairs.md) · [250 式 (1)–(4)](../collab/codex/250-the-dense-primitive-character-correlation.md) · [有限复算](../collab/codex/check_247_250.py)

## 2026-12-06 第 250 篇余项与公开的二元相关问题

251 把第 250 篇式 (4) 的显式余项在同一偶数集合上的 \(o(A)\)，双向化为 \(\sum_n u_A(n)v_A(A-n)\lambda(n)\lambda(A-n)=o(A/\log^2(2A))\)。其中 \(\lambda\) 为 Liouville 函数，两个非负权保留原素因子窗口和对数权。其共同支撑只有 \(O(A\log\log(2A)/\log^2(2A))\) 项，全部删去也不改变无权 Corrádi–Kátai 猜想的 \(o(A)\) 断言。另一方面，250 的局部核确为素数幂剩余环上的 Jacobi 和，对分离的单位相位测试系数可以精确取值 1，删去低度数的特征对后仍为 \(1+O(q^{-\epsilon})\)。因此可以报告与上述加权算术命题的严格等价，尚未建立与标准 Corrádi–Kátai、固定移位二点 Chowla 或某个公开的二元特征猜想的双向归约。有限复算核对了 21 次真实命中的符号、33 个整数切片及 6,728 个 Gauss–Jacobi 核恒等式。该书面归约未作 Lean 形式化。[251 式 (1)–(5)](../collab/codex/251-the-weighted-reflected-liouville-correlation.md) · [有限复算](../collab/codex/check_251.py) · [Corrádi–Kátai 猜想的陈述](https://arxiv.org/pdf/2404.12117#page=1)

## 2026-12-11 逐偶数合计一个因子尺度的全范围

第 258 篇在研究台子引理 a19f 的原权重上证明，对每个充分大的偶数 \(A\)，取 \(A^{.46}<b\le 2A^{.46}\) 时，原范围内全部左余因子、左素数幂及右短除数合计为 \(O(A/(\log A)^{1/25})\)。也可固定左余因子的一个二进区间，并合计右素数至 \(A^{15/32-\eta}\)。若该左余因子的最小素因子大于 \(A^\sigma\)，右素数可合计到 \(\sqrt A\)。这里 \(\eta,\sigma>0\) 固定。这些局部界无条件。两个尺度同时遍历完整范围时的逐偶数 \(o(A)\) 总界仍待证明。[258 的原和与加总定理](../collab/codex/258-summing-rough-cofactor-and-prime-windows.md) · [局部 Lean 引理](../collab/codex/RoughCofactorWindows.lean) · [有限复算](../collab/codex/check_258.py)

## 2026-12-11 平方根端点的完整短窗与全原和的 Mellin 截断

第 259 篇对研究台子引理 a19f 取 \(L=\log(2A),\ C_A=\lfloor\sqrt A\rfloor\)。在 \(C_A(1-L^{-15/16})<b\le C_A\) 上，把全部 \(a,v,c\) 和两份短 Möbius 权合计后，绝对质量为 \(O(A L^{-1/50})\)。在更宽的 \(C_Ae^{-L^{1/60}}<b\le C_A\) 上，除去 \(O(A L^{-1/60})\) 后，左右余因子各有至少 \(\lfloor\log(2L)/2000\rfloor+1\) 枚不同素因子落在 \((\exp(L^{1/2000}),\exp(L^{1-1/2000})]\)。式 (2) 还给出在整个右素数范围内可去掉的一族。[259 式 (1)–(3)](../collab/codex/259-sparse-prime-factors-at-the-square-root-endpoint.md)

对所有原尺度，可同时把两份锐截断换为高度 \(L^2\) 的 Mellin 积分，逐偶数总绝对误差为 \(O(A L^{-1/25})\)。因此原引理等价于这两个有限高度权的带符号相关为 \(o(A)\)，该相关仍待证明。上述较宽端点带的两个频率还可同时限于 \(L^{-1+1/4000}<|t|\le L\)。推导使用无条件的均值与双素数上界筛。[259 式 (10)–(14)](../collab/codex/259-sparse-prime-factors-at-the-square-root-endpoint.md) · [局部 Lean 引理](../collab/codex/CofactorCutoffDifferences.lean) · [有限复算](../collab/codex/check_259.py)

## 2026-12-11 平方根端点带内两侧均有许多素因子的行

第 260 篇累计 259 的整个端点带。记 \(k=\omega_{\mathcal P}(a)+\omega_{\mathcal P}(c)\)，\(L=\log(2A),\ \ell=\log(2L)\)。对每个充分大的偶数 \(A\)，\(k\le\ell/4\) 或 \(k\ge11\ell/2\) 的全部原行，即使逐项取绝对值也仅有 \(O(A L^{-1/100})\)。原素数和里两种低频区域还可整体删去，逐偶数误差为 \(O(A L^{-1/200})\)。[260 式 (A)、(8)](../collab/codex/260-two-prime-residuals-in-the-square-root-band.md)

对两侧均有标记且 \(\ell/4<k<11\ell/2\) 的部分，取 \(Q=A^{.51}\)。两枚素数权可同时换成合数上的 \((\log v)M_{Q/a}(v)\) 和 \((\log b)M_{Q/c}(b)\)，乘积取正号，误差为 \(O_J(A L^{-J})\)。两母整数 \(av,bc=A-av\) 的素因子均不超过 \(A^{.49}\)。四份短 Möbius 权在这批合数上的逐偶数带符号 \(o(A)\) 仍待证明。六条局部代数与参数引理已经 Lean 核验，解析估计为书面证明。[260 式 (1)–(7)](../collab/codex/260-two-prime-residuals-in-the-square-root-band.md) · [有限复算](../collab/codex/check_260.py) · [Lean 引理](../collab/codex/EndpointPrimeResiduals.lean)

## 2026-12-11 中间标记数上四份短 Möbius 权的逐偶数抵消

第 261 篇直接估计 260 式 (1) 的合数和，保留 \(\ell/4<k<11\ell/2\)、整个平方根端点带及全部 \(a,c\) 尺度。对每个充分大的偶数 \(A\) 及任意固定 \(J>0\)，若 \(P^+(b)\le A^\delta\)（固定 \(\delta<9/320,\ \delta>0\)），该子和为 \(O_J(A(\log A)^{-J})\)，常数也可依 \(\delta\)。还可令 \(b\) 中所有 \(>A^{1/100}\) 的素因子连同重数之积至多为 \(A^{1/5}\)，得到同样的界，两条都容许左商 \(v\) 的素因子达到原来的 \(A^{.49}\)。证明从 \(a\) 中取粗糙因子作短列，把 \(b\) 切成三组，并在单位中心合回 \(M_U(c)\) 的完整截止。[261 式 (2)、(2a)、(2b)](../collab/codex/261-three-modulus-factors-on-the-smooth-composite-rows.md)

在另一族中，右商含 \(A^{.378}<R\le A^{.386}\) 的素因子，左商含 \(A^{.394}<p\le A^{.402}\) 的素因子，也有任意负对数幂节省；可移动的指数区间见 261 式 (2c)。整体的逐偶数 \(o(A)\) 仍待证明。示例中右商的两个素因子指数为 \(.02,.48\)，两个商上的短权都可取 1，临界模数中的大素数超出当前三列判据。九条局部引理通过 Lean 核验，解析部分为书面证明。[剩余尺度与补除数式](../collab/codex/261-three-modulus-factors-on-the-smooth-composite-rows.md) · [有限复算](../collab/codex/check_261.py) · [Lean 引理](../collab/codex/FactoredCompositeRows.lean)

## 2026-12-11 从平方根端点半素数项移出最大的右素数

第 262 篇研究 \(a p q+c r w=A\)，其中 \(a,p,q,r,w\) 的指数分别约为 \(.20,.40,.40,.02,.48\)，保留原两侧标记及两枚对数。若 \(a,r,w\) 都限于相应中心尺度的固定倍数，原真素数项的绝对质量对每个充分大的偶数为 \(O(A(\log A)^{-13/12})\)。仅限制 \(a\) 或 \(r\) 中一个的自然对数宽度为 \(O((\log A)^{1/16})\)，另一个可取完整的正宽指数窗，整个平方根端点带给 \(O(A(\log A)^{-1/200})\)。[262 式 (1)](../collab/codex/262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

若五个指数都独立取中心上下 \(1/1000\)，令 \(0<\varepsilon\le1/1000\) 固定，\(D_r=\lfloor A^{7/128-\varepsilon}/r\rfloor\)。原真素数项等于将 \(w\) 换成粗糙合数、加上 \(M_{D_r}(w)\) 后的和的负值，逐偶数误差为 \(O_{\varepsilon,J}(A(\log A)^{-J})\)。该合数的最大素因子严格小于 \(A^{57/128+\varepsilon}\)。证明把 \(w\) 换出模数，用右余因子的粗糙部分提供一个约 \(A^{7/16}\) 的模数因子，用左余因子中的标记素数作色散短列。对整个正宽窗口，所余合数和的逐偶数 \(o(A)\) 仍待证明。八条局部引理已通过 Lean 编译，解析估计见书面推导。[262 式 (2a)、(6)、(7)](../collab/codex/262-switching-out-the-large-prime-at-the-square-root-endpoint.md) · [有限复算](../collab/codex/check_262.py) · [Lean 引理](../collab/codex/SwitchedEndpointSemiprime.lean)

## 2026-12-11 正宽指数窗的 \(7/16\) 临界带和双素数余项

第 263 篇对 262 的整个指数窗应用 Lichtman 定理 1.8，在两次 Cauchy 后同时对两个光滑整数变量求和。这样能把短除数截止提高至 \(\lfloor A^{1/16-\varepsilon}/r\rfloor\)，剩余合数 \(w\) 的最大素因子严格小于 \(A^{7/16+\varepsilon}\)，其中 \(0<\varepsilon\le1/1000\) 任意固定。在直接模数里，再按 \(b\) 的因子大小决定哪一列承担整段 Möbius 截止。对每个充分大的偶数，原真素数和等于三类合数余项之和的负值，误差为 \(O_{\varepsilon,J}(A(\log A)^{-J})\)。包括一枚大素数在 \(7/16\) 附近、两枚大素数都在 \(7/32\) 附近，以及 \(w\) 本身恰为两枚素数之积的情形。[263 式 (1) 及剩余范围表](../collab/codex/263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md) · [Lichtman，定理 1.8](https://arxiv.org/html/2309.08522v1#S1.SS2)

记 \(B_0=b_{\le A^{1/8}},\ L=\log(2A)\)。当 \(|\log(B_0/A^{1/16})|\le L^{1/16}\)，或两枚大素数满足 \(T_1<T_2\le T_1\exp(L^{1/16})\)，这些剩余行的并集绝对质量为 \(O(A L^{-1/200})\)。其余过渡区与分开的双素数项之和仍缺逐偶数 \(o(A)\)。例如双素数指数 \(.23,.25\) 时，临界模数不满足当前两列或三列的必要条件。十条局部引理已通过 Lean 编译。[263 式 (2) 及其证明](../collab/codex/263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md) · [整数复算](../collab/codex/check_263.py) · [Lean 引理](../collab/codex/SpectralEndpointRemainder.lean)

## 2026-12-11 平方根端点带内两枚大右素数

第 264 篇在 \(w=T_1T_2\)、\(T_1\in[A^{.229},A^{.231}]\)、\(T_2\in[A^{.249},A^{.251}]\) 的整个窗口内，得到每个充分大偶数 \(A\) 上 \(O_J(A(\log A)^{-J})\) 的带符号上界，任意固定 \(J>0\)。保留 \(M_U(a)M_U(c)\)、两枚对数、平方根端点带和两侧标记条件。证明在色散平方中固定两枚模数素数，对另一变量作 Poisson，把大平移转到 Kuznetsov 公式的固定指标。两枚模数素数不同时，其差值系数的稀疏性控制低频。最紧的谱项在窗口上端仍有 \(19/2000\) 的指数余量。[264 式 (1)、(7)–(10)](../collab/codex/264-fixed-index-dispersion-for-two-endpoint-primes.md) · [固定指标谱矩，引理 2.9](https://arxiv.org/html/1506.02608v1#S2)

同一估计覆盖 263 表中含两枚大素数的两类。在该表内，还需估计 \(b=B_0T\)、\(B_0\) 的指数约为 \(1/16\)、唯一大素数 \(T\) 的指数约为 \(7/16\) 的带符号和。八条局部引理已通过 Lean 编译，解析估计有书面推导。[264 的适用范围](../collab/codex/264-fixed-index-dispersion-for-two-endpoint-primes.md) · [整数复算](../collab/codex/check_264.py) · [Lean 引理](../collab/codex/FixedIndexEndpointPrimes.lean)

## 2026-12-11 单大素数余项与右侧两个四次方根尺度的素数

第 265 篇在同余方差的第一份模数中保留 \(\sigma l\) 的短除数，在第二份中保留余下的小因子。按素因子红蓝分配分离它们的互素条件，使四份因子的逆元可以合并。对角的指数门槛降为 \(\rho<1/2\)，Lichtman 定理 1.8 控制的非对角要求 \(\rho>13/32\)，其中 \(A^\rho\) 是第二份模数中独立大因子的尺度。于是 263 表的单大素数余项、以及 262 原来的 \(r,w\) 指数分别在 \(.02,.48\) 上下 \(.001\) 的真素数项，均为逐偶数的 \(O_J(A(\log A)^{-J})\)（前者的常数可另依赖固定的 \(\varepsilon\)）。这完成了 263 表的三类局部估计。[265 式 (1)、(9)–(11)](../collab/codex/265-two-short-divisors-in-the-endpoint-dispersion.md) · [Lichtman，定理 1.8](https://arxiv.org/html/2309.08522v1#S1.SS2)

对 261 的整个平方根端点带、中间标记数和全部原左商，这一方法与 263、264 的区间合用后，任取固定 \(0<\gamma\le .001\)，只需继续证明 \(b=T_1T_2,\ A^{1/4-\gamma}<T_1<T_2<A^{1/4+\gamma}\) 的带符号和为逐偶数 \(o(A)\)。若两个大素数还带一个 \(1<D_s<A^\gamma\) 的小因子，原 \(M_{A^{.51}/c}(b)\) 恰等于零。删去其余行的带符号误差为 \(O_{\gamma,J}(A(\log A)^{-J})\)。九条局部引理已由 Lean 编译，渐近界有书面证明。[265 式 (12)、(13)](../collab/codex/265-two-short-divisors-in-the-endpoint-dispersion.md) · [精确复算](../collab/codex/check_265.py) · [Lean 引理](../collab/codex/TwoShortDivisors.lean)

## 2026-12-11 平方根端点整带及 a19f 的粗糙左余因子

第 266 篇把左标记的两份素数都保留到第二次 Cauchy。将差商约分时，两枚不同的素数都整除剩下的分母，使对角相对量取得短标记长度的节省。非对角用 Lichtman 定理 1.8。于是 265 留下的 \(b=T_1T_2\) 四次方根窗口以及 261 整个中间标记数的四权和，对每个充分大的偶数均为 \(O_J(A(\log A)^{-J})\)，对所有固定 \(J>0\) 成立。合入 259、260 中已经估计的标记数范围，a19f 原素数和在 \(\lfloor\sqrt A\rfloor e^{-L^{1/60}}<b\le\lfloor\sqrt A\rfloor\) 的全部贡献为 \(O(A L^{-1/100})\)，其中 \(L=\log(2A)\)。[266 式 (1)、(8)、(11)](../collab/codex/266-both-marked-primes-in-the-endpoint-dispersion.md)

在 a19f 的整个原右素数区间，如 \(a\) 含一枚介于 \(\exp(L^{1/2000})\)（开）与 \(A^{1/32}\)（闭）之间的素数，原和亦有任意负对数幂节省。结合 259 的全窗绝对界，待估计的原和可限于端点带以下且 \(P^-(a)>A^{1/32}\)，规约误差为 \(O(A L^{-1/100})\)。此时 \(a\) 至多有七枚素因子（计重），且 \(M_U(a)=1-\#\{p\mid a:p\text{ 为素数},\,p\le U\}\)。这个剩余和的逐偶数 \(o(A)\) 仍待证明。八条局部 Lean 引理已编译通过，渐近色散界为书面证明。[266 式 (12)–(15)](../collab/codex/266-both-marked-primes-in-the-endpoint-dispersion.md) · [整数复算](../collab/codex/check_266.py) · [Lean 引理](../collab/codex/BothMarkedPrimes.lean)

## 文献线索

- Maynard 的三重可分解权估计处理固定剩余类中、模数按权重求和的素数分布，模数范围可达 $x^{3/5-\varepsilon}$。试用时需要核对本题的带符号权重可否分解，以及剩余类随 $n,w,j$ 变化时能否取得所需一致性。[Maynard，定理 1.1 与命题 5.1](https://arxiv.org/abs/2006.07088)
- Helfgott 的 Type I、Type II 指数和与大筛用于三元 Goldbach 的次弧。可借其估计方式比较本题的不同权重、硬截断与双权重积分。本题所缺的是上面明确写出的逐点余项界。[Helfgott，第 3–4 节](https://arxiv.org/abs/1205.5252)
