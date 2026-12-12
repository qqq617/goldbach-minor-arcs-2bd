# 非零平移、右权分布与例外集

研究对象为 [L-goldbach-cut-2bd15430729e9a2871658f33](../../../docs/statement.md)，完整声明为 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。同时估计 [a19f 原和](../moments/A19ExactSplit.lean)。本目录独立接续 [067 第 4 节](../067-report-on-the-frozen-remainder-and-uniform-exceptional-sets.md) 和 [122](../122-a-uniform-product-cutoff-in-the-free-variable-sum.md)。下列解析估计为书面推导，待独立复核。冻结任务尚未证明。

## 单线交接

本分支暂停在 [013 式 (2)、(3)](013-all-log-prime-reduction.md)。最值得单独核验的是逐整数的左素数规约，误差目标为任意固定 \(J>0\) 的 \(O_J(A L^{-J})\)。它沿用 [266](../266-both-marked-primes-in-the-endpoint-dispersion.md) 和 [moments/002](../moments/002-reducing-the-left-cofactor-to-one-prime.md) 的色散方法。第 4 节对角只在标记长度 \(N\) 上用小幂，第 7 节对无标记行作完整的 Möbius 反演。该规约是书面证明草稿，尚未独立复核。**本分支没有消去最后的三素数相关，未提交冻结任务的证明。**

## 主要结果

写 \(L=\log(2X),\ X\le A\le2X\)。\(\mathcal I_A\) 为冻结的复次弧积分，\(\mathcal T_A\) 为 a19f 原和。二者的实部及偶数子集也受下列绝对值界控制。

| 量词 | 书面结论 | 位置 |
| --- | --- | --- |
| 每个充分大的整数 \(A\) | 以 \(O_J(A L^{-J})\) 的精度，将原和与冻结复积分缩到 \(a>A^{.127},\ a,v\) 均为素数，\((av,A)=1\)。保留右权 \(M_U(c)\) | [013 式 (2)、(3)](013-all-log-prime-reduction.md) |
| 每个 \(0<|k|\le2X\) | 对扣均值的右权，左模数 \(q\le4X^\beta,\ 9/16\le\beta<23/40\) 的等差数列和先取绝对值再加总为 \(O_\epsilon(X^{1-\eta+\epsilon})\)，\(\eta=(23/40-\beta)/4\)。完整 Möbius 右权不扣均值时省任意对数幂 | [004 式 (1)、(3)](004-progression-and-gram.md) |
| 每个充分大的偶数 \(A\) | [106 式 (2)](../106-logarithmic-replacement-forcing-a-large-left-prime.md) 在 \(H_a=1,\ aP\le A^{23/40-\sigma}\) 下为 \(O_{\sigma,J}(A L^{-J})\)。允许 \(b\) 达 \(\lfloor\sqrt A\rfloor\) | [008 第 4 节](008-pointwise-cutoff.md) |
| 每个充分大的偶数 \(A\) | 依 \(be\) 改变左截断，保留 \((aP)^5(be)^2>A^{4-9\sigma/2}\)、自由余因子 \(1<w<A^{17/40+\sigma/2}\) 的带符号总和。另有互补除数配对的独立表示 | [007 式 (2)、(3)](007-adaptive-level.md)、[008 式 (2)–(4)](008-pointwise-cutoff.md) |
| 每个固定 \(K\ge0\) | \(\max(|\mathcal I_A|,|\mathcal T_A|)>XL^{-K}\) 的整数只有 \(O_K(L^{2K+4}(\log L)^2)\) 个。对 \(0<\lambda<1/512\)，\(|\mathcal I_A|>X^{1-\lambda}\) 的个数为 \(O_\lambda(X^{2\lambda}L^6)\) | [005 式 (1)](005-exceptions.md)、[010 式 (3)](010-smooth-extension.md) |
| 阈值 \(X/T,\ T\ge1\) | 两类个数各为 \(O_\epsilon(T^2L^4\log^2(2TL))\)。复次弧积分允许 \(T\le X^{1/512-\epsilon}\)，原和允许 \(T\le\exp(c\sqrt L)\) | [005 式 (12)–(14)](005-exceptions.md)、[010 式 (1)](010-smooth-extension.md) |
| 各 \(A\) 自行选择区间 | 067 的全部 \(I,J,E,S\) 共用 \(O_K(L^{2K+4}(\log L)^4)\) 个例外。允许每个 \(e\) 自行选 \(b\) 窗并逐 \(e\) 取绝对值后，上界多 \(L^3\) | [006 式 (1)、(2)](006-simultaneous-windows.md) |
| 每个 \(e\) 自选左右四个区间 | 逐 \(e\) 取最大绝对值再相加。原素数和与复次弧积分超过 \(X L^{-K}\) 的总例外数为 \(O_K(L^{2K+7}(\log L)^8)\)，复积分还允许 \(X/T\) 阈值 | [009 式 (1)](009-independent-left-windows.md)、[010 式 (2)](010-smooth-extension.md) |
| 左因子也是素数，\(e\) 在正幂之间 | [269 式 (7)](../269-the-full-prime-windows-and-the-two-divisor-endpoints.md) 的原三个闭窗及相应端点差，例外个数 \(O_K(L^{2K+3}(\log L)^2)\) | [006 式 (3)](006-simultaneous-windows.md) |

这些结论对 \(\mathcal I_A,\mathcal T_A\) 不假设 GRH。转回归档 \(\Re\,{\rm longPrimeShiftWideRemainingRows}(A)\) 时，[052 式 (1)](../052-two-prime-divisor-weights.md) 的 Dirichlet GRH 仍需保留，并且只能转移对数精度。由 067 的全区间到中央开区间只改动 \(O(X^{63/64})\) 个母整数，且高次素数幂及 \(b\mid A\) 另有固定幂余量。

## 复核路径

1. [001 的带权固定指标](001-weighted-fixed-index.md) 把例外谱权分给固定指标二阶矩与 Hecke 多项式四阶矩。它接续 [moments/001](../moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)，另处理小平移，使用 [Pascadi §3](https://arxiv.org/html/2404.04239#S3) 和 [Topaçoğulları 引理 2.5](https://arxiv.org/html/1506.02608v1#S2) 等已列出的谱输入。
2. [002 式 (5)、(8)](002-inverse-sum.md) 在非零小差上保留局部平方和。普通对角与 Ramanujan 零项单计。由此 [003 式 (1)](003-shifted-divisors.md) 得到全部相容同余的移位公式。只要 \(k\ne0\)，平移和反射均可，公因子不必为 1。
3. 对 \(A\ne A'\) 取 \(k=A'-A\)，[004 式 (5)](004-progression-and-gram.md) 给不同右向量的内积界。[005](005-exceptions.md) 用 [major_bridge/01](../major_bridge/01-major-arcs.md) 保留原弧端点，用 [Lee–Leong 的 Mertens 界](https://arxiv.org/abs/2208.06141) 控制不交的 Möbius 区间平方和。随后只按样本顺序作二进分解。[006 第 3 节](006-simultaneous-windows.md) 处理 \(e=1\) 等任意短端点，使用 [Bombieri–Vinogradov 最大端点定理](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3)。
4. 对固定 \(A\) 取 \(k=A\)，用反射 \(n=A-y\)。[007](007-adaptive-level.md) 给 \(q^5(be)^2\le A^{4-\delta}\) 的逐模数选窗结论。[008](008-pointwise-cutoff.md) 用 \(q=a[s,j]\) 和 \(e_*=\max(e,A^\sigma)\)，对 \(e\) 保留足够长的前缀。两种互补表示各有自己的权，不能把它们的剩余集合取交。
5. [009 第 3、4 节](009-independent-left-windows.md) 计算逐个短除数选窗时的边界误差。再用同一组正负号求平均，消掉不同格子的交叉项，保留每个格内的 Gram 内积。
6. [010 第 2–4 节](010-smooth-extension.md) 把 \(I_A\) 移到左列。右列延伸至整个整数轴，单计 \(n=A_i,A_j\)。光滑权下不同目标的内积界改善到 \(O_\epsilon(X^{1-1/256+\epsilon})\)。

7. [011](011-vector-coefficients.md) 在不同短除数及素数窗口上保留向量系数。[012 式 (1)–(4)](012-two-divisor-windows.md) 允许各 \(e\) 再按任意不交左除数区间取平方和根。算术和的主项见该文式 (2)。
8. [013](013-all-log-prime-reduction.md) 是独立的逐整数改进，主要谱输入为 [274 式 (3)](../274-the-third-and-fifth-orders-after-the-fourth-moment.md)。不依赖 009–012 的例外数结论。

## 仍须解决的式子

令 \(U=\lfloor A^{1/16}\rfloor,\ D=\lfloor A^{1/4}\rfloor,\ M_U(d)=\sum_{e\le U,e\mid d}\mu(e)\)，\(I_A,\mathcal B_A\) 为 [005 开头](005-exceptions.md) 的原窗口。仍须对**所有充分大的偶数**证明
\[
 \sum_{\substack{av+bc=A,\ av\in I_A,\ v>U,\ c\ge1\\
                 U<a\le D,\ b\in\mathcal B_A}}
        M_U(a)\Lambda(v)(\log b)M_U(c)=o(A).
\]
采用 [013 式 (3)](013-all-log-prime-reduction.md) 后，只须在同样的量词下处理
\[
 \sum_{\substack{av+bc=A,\ av\in I_A,\ c\ge1,\ (av,A)=1\\
                  A^{.127}<a\le D,\ v>U,\ a,v\ {\rm prime},\
                  b\in\mathcal B_A}}
         (\log v)(\log b)M_U(c)=o(A).
\]
可等价地证明 [008 式 (2)](008-pointwise-cutoff.md) 中的合数总和为 \(o(A)\)。取单个 \(A\) 时，Gram 估计尚不能给出这个结论。非零平移估计中 \(q\) 的商是自由整数，不能把它直接改成素数再沿用原界。

## 本地复验

按 [锁定环境说明](../../../docs/reproduce.md) 准备 Lean 和 Mathlib。在仓库根目录运行

```powershell
python -X utf8 -B collab/codex/shift_gram/verify.py
```

[verify.py](verify.py) 对照冻结类型和声明哈希，检查当前目录相对链接、整数脚本、Lean 4.36.0 及锁定 Mathlib，逐个读取所有本地定理的公理输出。仅接受 `propext`、`Classical.choice`、`Quot.sound` 的子集。Lean 结论限于明确的有限不等式、代数、同余和参数条件。未将谱定理、无穷渐近估计或冻结任务标为已形式化。

| 文件 | 核对对象 |
| --- | --- |
| [MovingGram.lean](MovingGram.lean) | `gram_bessel`、`moving_bessel`、`moving_interval_bessel`、`exceptional_count`、`lift_signed_bound` 等，显式保留行和、变化量及标量估计假设 |
| [ShiftArithmetic.lean](ShiftArithmetic.lean) | `shift_residue`、`phase_merge`、`weighted_index`、`spectral_margin`、`extended_zero`、`smooth_spectral_margin` 等 |
| [AdaptiveCutoff.lean](AdaptiveCutoff.lean) | `analytic_margins`、`admissible_product`、`exact_left_modulus`、`plateau_integer` 等 |
| [check_shift.py](check_shift.py) | 双向同余、Vaughan 恒等式、非零小差计数、原幂次取整及样本平方和 |
| [check_windows.py](check_windows.py) | 带公因子中心、各 \(e\) 选窗的对偶、两组端点的样本分解 |
| [check_cutoff.py](check_cutoff.py) | 变动模数、截断前后相邻整数、两种剩余和的逐素数系数 |
| [check_signs.py](check_signs.py) | 格子共用正负号的恒等式、每个短除数的分配、含公因子的边界计数 |
| [check_extension.py](check_extension.py) | 延伸到负整数时的零点、移动开端点、逐段 Möbius 倍数取整及新指数 |
| [check_vector.py](check_vector.py) | 不交区间的极大段、向量收缩、左短除数边界与单位密度 |

[MovingGram.lean](MovingGram.lean) 还核对了 012 中的极大二进段唯一覆盖（`maximal_cover`）、同层奇偶位置唯一性（`maximal_parity`）及边界费用（`boundary_cost`）。第 013 篇未作专项形式化，复验脚本不会验证该篇的色散估计或无穷量词。

有限样例用于发现符号、取整和参数错误。它们不检验无穷量词。
