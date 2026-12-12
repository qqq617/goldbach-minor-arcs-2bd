# 光滑 Hecke 短和的六阶矩和八阶矩

目标是处理 [004 式 (3)](004-the-long-integer-factor.md) 中两长变量均在 \(A^{.375}\) 左右时的余项。此时第二次 Poisson 后的短列系数在各层可以共用。以下给出所需的平均估计及证明。结果使用 [005b 第 3 节](005b-the-switched-spectral-sum.md) 明示的外部次凸性定理。本篇是待同行检查的解析推导。另有 [010](010-a-second-level-switch-without-subconvexity.md) 的二次换层证法，不用逐形式次凸性，也给出更强的指数。

## 1. 估计

\(A\) 为大参数，\(Q\ge1,\ M\ge1/2\)，两者至多为 \(A\) 的固定幂。取 \(k=3,4\)，\(b_3=29/20,\ b_4=19/10\)。设 \(F\) 支于固定正紧区间，光滑，\(V_0\ge1\)。在层 \(q\) 平凡特征的 Maaß 尖点谱取层外 Hecke 同时本征基，归一化 \(R_f\) 同 [001](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)。\(\mathcal Q\) 为 \([Q,4Q]\) 内整数的任意集合，要求对每个 \(q\in\mathcal Q\)，\(F(m/M)\ne0\) 的全部整数 \(m\) 都与 \(q\) 互素。允许对每个 \(q\) 选 \(\infty\) 或 Atkin–Lehner 尖点 \(\mathfrak b_q\)。则
\[
 \boxed{\displaystyle
 \sum_{q\in\mathcal Q}\sum_{\substack{f\ {\rm Maa\ss\ cusp}\\|t_f|\le V_0}}
 |R_{f,\mathfrak b_q}(1)|^2
 \left|\frac1{\sqrt M}\sum_{m\ge1}F(m/M)\lambda_f(m)\right|^{2k}
 \ll_\epsilon A^\epsilon
       \left[Q+\left(\frac{M^k}{Q}\right)^{b_k}\right].}                \tag{1}
\]
这里 \(V_0\) 与 \(F\) 的固定阶导数至多为固定对数幂。更一般地，对每个 \(\epsilon>0\) 可以先取 \(\delta>0\) 足够小，允许 \(V_0\le A^\delta\) 以及 \(\|F^{(j)}\|_\infty\ll_j A^{(1+j)\delta}\)。下文的 \(A^{o(1)}\) 均作这种任意小幂损失理解。各固定阶截断与导数的需要可在选最后的 \(\delta\) 之前决定。

证明不要求本征形式是新形式。若只用凸性，则 (1) 中可取 \(b_3=3/2,\ b_4=2\)。只对层平均前的一个 \(q\) 用一般大筛会给 \(1+M^k/q\)。这里的改进依赖 \(F\) 的光滑性，并不主张是任意系数的层平均大筛。方法是交换 Kloosterman 模数的两因子。相关背景见 [Pascadi 2026 年预印本第 4.1 节](https://arxiv.org/html/2611.34917v1#S4.SS1)，以下不把该文的例外谱结论外推到整个谱。

## 2. 生成与层无关的系数

按 [005b 第 1 节](005b-the-switched-spectral-sum.md) 定义 \(c_n\)。当 \(q\in\mathcal Q\) 时所有输入均在层外，故
\[
 R_{f,\mathfrak b_q}(1)
 \left(M^{-1/2}\sum_m F(m/M)\lambda_f(m)\right)^k
               =\sum_n c_n R_{f,\mathfrak b_q}(n).
\]
此处的缩放选 001 第 2 节的 \(W_r\)，因而没有额外的平移相位。取平方模后，对相同谱参量的完整本征空间求和，\(|W_r\) 是酉变换，故可把 \(\mathfrak b_q\) 统一换成 \(\infty\)。用光滑二进分割和 Cauchy 后，只需考虑
\(a_n=c_n U(n/N)\)，\(1/2\le N\ll M^k\)，\(|a_n|\le A^{o(1)}N^{-1/2}\)，\(\|a\|_2^2\ll A^{o(1)}\)。取 \(W\ge0\) 光滑紧支于正半轴，在 \([1,4]\) 上至少为 1。对于这个非负的谱平方和，把 \(q\) 扩大至 \(W(q/Q)\) 上的全体正整数。对新增的层，保留 \(\sum_n a_n R_f(n)\) 这个线性式，绝不在这些层反用未分离坏因子的 Hecke 乘法。

## 3. 按 \(c=ql\) 交换层

取 [005c](005c-a-test-function-for-switching.md) 中 \(\Phi_Z\) 的有限截断，分谱高截断常数 \(P\) 可任取充分大的固定幂。对每个 \(Z\) 记
\[
 \mathcal G_Z=\sum_q W(q/Q)
 \sum_{m,n}\overline{a_m}a_n
 \sum_{q\mid c}\frac{S(m,n;c)}c
                   \Phi_Z(4\pi\sqrt{mn}/c).
\]
在原层应用 [同号 Kuznetsov 公式](https://arxiv.org/html/2404.04239#S3.SS3)，记 \(\mathcal P_Z\) 为其中平凡来源且 \(|t|\le A^{\delta_1}\) 的连续谱贡献。选 \(\delta_1\) 充分小，再按 005b 的规定将辅助尺度取得更小。由 005c 式 (2) 及第 3 节，所有 \(Z\) 合起来，原 Maaß 和其余连续谱都是同一个非负 \(h(t)\) 加权的平方和，至多相差同一个整体常数及 \(O(Q A^{o(1)})\) 截断误差。全纯端在完整变换中为零。故目标至多为
\[
       O\!\left(Q A^{o(1)}
            +\sum_{P^{-1}\le Z\le P}\left|\mathcal G_Z-\mathcal P_Z\right|\right).
                                                                         \tag{2}
\]
先在原层合回变换再用正性，这里没有假定各个 \(Z\) 块的谱变换同号。

另一方面，将 \(c=q l\) 后交换 \(q,l\)。这只是有限和的重排，没有互素限制。此时层为 \(l\asymp L_Z=N/(QZ)\)，几何测试函数为
\[
             \Phi_Z(x)W\!\left(\frac{4\pi\sqrt{mn}}{xQl}\right).
                                                                         \tag{3}
\]
\(L_Z\) 小于某个正的固定常数时可没有任何 \(l\)。再次应用同一个几何公式，记对应的平凡低谱为 \(\mathcal P'_Z\)。

**低谱主项精确抵消。** 固定 \(m,n,t\)。原层的 [005a 式 (1)](005a-principal-eisenstein-mean.md) 中取 \(W\) 乘 \(\mathcal B_t(\Phi_Z)\)。新层取
\[
 W_*(u)=\mathcal B_t\!\left(\Phi_Z(x)
              W\!\left(\frac{4\pi\sqrt{mn}}{x Q L_Z u}\right)\right).
\]
按 \(u\) 求一次导数仍满足 005c 式 (3)，因为 \(u\) 在固定正紧区间。通过 \(u\mapsto 4\pi\sqrt{mn}/(x Q L_Zu)\) 的代换，
\[
         \int W_*(u)\frac{du}u
                =\mathcal B_t(\Phi_Z)\int W(u)\frac{du}u .
\]
005a 的系数 \(P(m,n;t)\) 与层尺度无关，所以首项完全相等。令 \(H_Z=Z^{-1}\) 当 \(Z\ge1\)，否则取 \(H_Z=Z^{10}\)。用 005a 式 (4) 合计余项，\(t\) 积分长 \(O(A^{\delta_1})\)，得到
\[
 |\mathcal P_Z-\mathcal P'_Z|
    \ll A^{\delta_1+o(1)} H_Z N(1/Q+1/L_Z).
                                                                         \tag{4}
\]
右边第二项至多 \(Q A^{\delta_1+o(1)}\)。第一项是 \(O(A^{\delta_1+o(1)}(1+(N/Q)^{b_k}))\)。即使 \(L_Z<1\) 也适用，不需要将不存在的整数层插入。

## 4. 新层的其余谱

固定 \(l\)，对 (3) 中 \(W\) 作实部零的 Mellin 反演。\(l\) 按 (3) 的原支撑留在 \(l\asymp L_Z\)，之后再做反演。设 Mellin 频率为 \(v\)，则 \(m,n\) 各带一份 \(m^{iv/2},\,n^{iv/2}\)（或同时取负），\(x\) 上只多 \(x^{-iv}\)，其余因子模长为 1。可截在 \(|v|\le A^{\delta_1/10}\)，取足够多次分部积分即可将尾用一般谱大筛支付；也可在原几何和上先对 \(x\) 支撑所允许的 \(c\) 用平凡界支付尾。两列的幂同号，不可直接认定乘积为平方模。对这两列用 Cauchy，分别用 [005b 式 (2)](005b-the-switched-spectral-sum.md)，符号 \(\pm v/2\) 均可。由 005c 式 (3)，对 \(Z\ge1\) 以 \(V\asymp\sqrt Z\) 为界，低区用 \(1/Z\)，高区用 \((V^2/Z)^{-D}/Z\) 二进求和。故
\[
 \begin{split}
 |\mathcal G_Z-\mathcal P'_Z|
  &\ll A^{O(\delta_1)+o(1)}\, L_Z\,Z^{-1}\, Z\,(L_Z Z)^{a_k}\\
  &= A^{O(\delta_1)+o(1)}\,Z^{-1}(N/Q)^{1+a_k}.
 \end{split}                                                          \tag{5}
\]
此处仅当 \(l\) 区间非空时需估计，此时 \(L_Z\gg1\)。谱高超过 \(A\) 的某个充分大固定幂可先由 (3) 的高阶衰减及一般谱大筛略去。对 \(Z<1\)，同理得
\[
        |\mathcal G_Z-\mathcal P'_Z|
                \ll A^{O(\delta_1)+o(1)} Z^{10} L_Z^{1+a_k}.          \tag{6}
\]
若先在几何侧截去 Mellin 尾，应在处理 \(\mathcal P'_Z\) 时也扣回对应的尾。这个尾由 005c 式 (3) 对 \(|v|\) 的多项式依赖以及原层任意线性式的普通谱大筛立即可控，故 (5)、(6) 也可直接按完整的 Mellin 反演理解。

合计 (2)、(4)–(6)，\(1+a_k=b_k\)，选择 \(\delta_1\) 充分小得 (1)。这里用了 \(O(\log A)\) 个有限几何块。整条估计适用于所有选定层的完整 Maaß 尖点谱，包括旧形式；对新增层并未估计其一般连续谱的原始八阶矩。

## 核查路径

* [005a](005a-principal-eisenstein-mean.md) 从平凡来源的 Gram 矩阵证明层平均，允许 \(m,n\) 含任意层内因子。
* [005b](005b-the-switched-spectral-sum.md) 只在新层估计筛去低位平凡来源后的平方和，说明为何可以取 \(a_3=9/20,\ a_4=9/10\)。
* [005c](005c-a-test-function-for-switching.md) 给出两次几何 Kuznetsov 中共用的测试函数及截断误差。
* [006](006-eliminating-two-long-factors.md) 计算在 004 的实际支撑中 \(M\) 和 \(Q\) 的相对位置。
