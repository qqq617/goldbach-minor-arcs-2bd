# a19f 的固定平移与谱矩估计

本目录与上一级的窄窗计算分开编号。研究对象是 [a19f 的原行](../258-summing-rough-cofactor-and-prime-windows.md)。每个估计均针对单个充分大的偶数 \(A\)。解析部分为待独立复核的研究草稿。**尚未推出 a19f、冻结命题 2bd 或哥德巴赫猜想。**

## 当前结论和余项

取 \(L=\log(2A),\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ R_1=\lfloor A^{167/1250}\rfloor,\ M_U(c)=\sum_{e\mid c,e\le U}\mu(e)\)。原和 \(S\) 是 [002 式 (1)](002-reducing-the-left-cofactor-to-one-prime.md) 在约束 \(av+bc=A\) 上的 \(M_U(a)M_U(c)\Lambda(v)\log b\) 加权和。用到上层的 [259 式 (2)](../259-sparse-prime-factors-at-the-square-root-endpoint.md)、[266 式 (12)](../266-both-marked-primes-in-the-endpoint-dispersion.md) 以及本目录 001–011 的书面推导，可得到
\[
 S=2\sum_{\mathscr C_3}(\log v)(\log b) M_U(c)
   +2\sum_{\mathscr C_5}(l(v)-3)(\log v)(\log b) M_U(c)
   +O(A L^{-1/64}).
\]
\(\mathscr C_k\) 保留原始 \(av\) 的两个严格端点及 \(b\) 的整个素数窗 \(\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor\)。另有
\[
 \begin{gathered}
 R_1<a\le X,\quad R_1<p_1<\cdots<p_k,\quad
       a,p_i \text{ 均为素数},\quad v=\prod_i p_i>U,\quad p_k^2<v,\quad (av,A)=1,\\
 U_+>A^{.514},\qquad U_-< b L^{B_*}.
 \end{gathered}
\]
\(U_+\) 与 \(U_-\) 分别是将 \(a,p_1,\dots,p_k\) 一起排序后较大和较小的一半的乘积，\(B_*\) 为充分大的固定常数。\(l(v)\) 是满足 \((p_i p_j)^2>v\) 的 \(i<j\) 的对数。五枚时符号可变。**还要证明以上两个有符号和之和为 \(o(A)\)**。例如指数为 \(a\) 约 \(.20\)、三枚 \(p_i\) 约 \(4/15\)、\(b\) 约 \(.48\) 的行仍可能出现。

## 证明路线

1. [001](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的 Hecke 混合矩用于 [002](002-reducing-the-left-cofactor-to-one-prime.md)，在全部 \(b\) 窗消去 \(A^{1/32}<P^-(a)\le A^{.127}\)。[008](008-a-longer-short-prime-range.md) 把同一估计推到 \(.1336\)，相对平方指数至多 \(-29/60000\)。也可按 [011 第 2 节](011-smooth-indices-at-arbitrary-levels.md) 直接处理全部层。
2. [003](003-an-integer-expansion-through-six-factors.md) 给出六项有序卷积和短素因子标记。[004](004-the-long-integer-factor.md) 与 [006](006-eliminating-two-long-factors.md) 消去一、二长变量项。[007](007-odd-numbers-of-prime-factors-over-the-full-window.md) 用平方根截断改写成三、五素因子项。
3. [005](005-level-average-of-a-smooth-hecke-polynomial.md) 及其 [主项](005a-principal-eisenstein-mean.md)、[新层](005b-the-switched-spectral-sum.md)、[反演](005c-a-test-function-for-switching.md) 三个子引理为 006 提供高阶矩。原论证引用 [Yang 预印本 v2 定理 B](https://arxiv.org/html/2607.04476v2) 的次凸性。[010](010-a-second-level-switch-without-subconvexity.md) 给出另一套依赖，只用凸性并再次换层，可取 \(b_3=51/38,\ b_4=35/19\)。两条分析路线均未形式化。
4. [009](009-including-the-mobius-divisor-in-the-inner-sum.md) 在 [281](../281-a-left-prime-in-a-single-residue-class.md) 的第二次平方保留右除数。[011 式 (6)](011-smooth-indices-at-arbitrary-levels.md) 用任意层的六阶矩扩大可消去的范围，得到上面的排序条件。整条路线不使用 283–284。

## 局部核验

在仓库根运行 <code>python -B collab/codex/moments/verify.py</code>。当前覆盖 8 个 Lean 文件、111 条定理及 5 个整数或数值检查程序。Lean 公理检查只接受 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。这些检查覆盖单独的代数、有限求和和指数界，不验证无穷谱估计。

- [OddDivisors.lean](OddDivisors.lean) 的 15 条引理包括 <code>row_identity</code>。证明对 \(v>1\) 平方自由且 \(\Omega(v)\le6\) 的每一行，平方根截断给出 007 的准确有符号系数。[RangeBounds.lean](RangeBounds.lean) 的 10 条定理检验 008–009 的各处指数。[check_odd.py](check_odd.py) 核验 31,179 个截断、436 个层内三次乘法输出、10,110 个 CRT 相位、227,000 个平方展开相位和参数端点。
- [SwitchBounds.lean](SwitchBounds.lean) 的 17 条定理验证 010 的 Euler 分子、两轮指数与 011 的排序条件及余量。[check_switch.py](check_switch.py) 用有理数核验 1,176 个 Euler 系数与逆系数、4,528 组换层指数、3,998 组排序选择和 4,366 个重复素数指数。
- [MixedMoment.lean](MixedMoment.lean) 有 10 条引理，包括对任意线性有序域和有限谱的加权 Cauchy 不等式、坏素因子补偿、指数余量与剩余素数判别。均通过 Lean 4.36.0。
- [SixFactors.lean](SixFactors.lean) 的 20 条定理包括 <code>six_exact</code> 与 <code>a19_six</code>。以算术函数的 Dirichlet 卷积证明 003 的六项系数，并在原取整下消去第七项，允许 \(v\) 有平方因子。
- [LevelPower.lean](LevelPower.lean) 的 7 条定理证明 006 的任意阶有限矩不等式、短指标范围与两段指数余量。[check_level.py](check_level.py) 以有理数核对 8,520 个尖点内积、2,430 个正交化矩阵元、1,080 组局部差分、3,000 个高阶 Hecke 乘法、300 个 Euler 二次修正和 96 组参数，另有 18 次浮点积分检查。
- [LongFactor.lean](LongFactor.lean) 的 11 条定理核对了 004 的整数直线重数、两种补全方向及参数余量。[check_long.py](check_long.py) 独立复算 10,000 个有序卷积、50,000 个容斥、9,918 个双向相位、2,916 组频率线和 864 组有理数参数。
- [A19ExactSplit.lean](A19ExactSplit.lean) 的 <code>target_def</code> 展开[研究台 a19f 声明](https://www.movan.tech/goldbach/api/task?lemma=L-goldbach-cut-a19faddad0588bddb9af2f0e)。<code>exact_split</code> 在每个 \(A\ge1\) 给出四项恒等式。<code>exceptional_finite</code> 无条件证明在 \(P^-(a)>A^{.127}\) 上，\(v\) 非素或 \((av,A)>1\) 的行总和的模至多 \(2A^{15/16}\lfloor\log_2 A\rfloor^3(\log A)^2\)。<code>exceptional_small</code> 得到 \(o(A)\)。<code>reduce_to_primes</code> 仅以 \(P^-(a)\le A^{1/32}\) 以及上式中间段的两个 \(o(A)\) 估计为前提，给出原命题与剩余素数行估计的等价。21 条引理均已编译。上述文件的公理输出只有 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。谱公式与色散渐近估计仍是书面推导。
- [check_moments.py](check_moments.py) 核对了 5,736 次共轭、36,036 个 Hecke 乘法及反演例子（合成测试系数）、117 个含层内因子的平方展开、6,936 个 CRT 相位、333 次有限 Fourier 反演、3,000 组重数、15,000 个低频计数、1,800 条缩放整数行和 48 组有理数参数。没有用缩放行外推无穷范围。

统一脚本同时核对题面 SHA-256、任务编号、整数检验、Lean 版本、Mathlib 提交以及每条定理的公理输出。题面已与研究台返回的 <code>statement</code> 去掉首尾空白后逐字符核对。只跑整数检验可执行 <code>python -B collab/codex/moments/check_moments.py</code>。可按[锁定环境](../../../docs/reproduce.md)准备依赖。本机直接用同一版本的 lean.exe 和已有的本地依赖路径，Mathlib 提交为 <code>fc4f59e577feb1a4956671bc04ac18aaaf8cd842</code>。
