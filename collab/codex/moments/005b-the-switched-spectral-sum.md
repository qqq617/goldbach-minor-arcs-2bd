# 换层后一个 Hecke 多项式的谱平方和

这是 [005](005-level-average-of-a-smooth-hecke-polynomial.md) 的一项输入。涉及新的外部结果，下文精确标明所用的是 [Yang 的预印本 v2 定理 B](https://arxiv.org/html/2607.04476v2#S1.SS3) 中平凡中心特征所允许的指数。这里只需该定理的一个较弱推论。没有引用平凡中心特征族在层平均上的猜想大筛。

## 1. 要证明的估计

沿用 [001](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱归一化，层为 \(l\ge1\)，尖点 \(\infty\)，特征平凡。指标 \(m\) 的系数记作 \(R_f(m)\)。取 \(k\in\{3,4\}\)，给定 \(M\ge1/2\)，\(F\) 光滑紧支于固定正紧区间。定义非负整数 \(C(\boldsymbol m;n)\) 为形式 Hecke 乘法
\[
   \prod_{i=1}^k X(m_i)=\sum_n C(\boldsymbol m;n)X(n),\quad
 X(a)X(b)=\sum_{d\mid(a,b)} X(ab/d^2),\quad X(1)=1 .
\]
可用每个素数的一元首一 Chebyshev 多项式实现此代数。令
\[
 c_n=M^{-k/2}\sum_{\boldsymbol m} C(\boldsymbol m;n)
                              \prod_{i=1}^k F(m_i/M).
\]
\(C\) 的局部系数只依赖于各指数。给定 \(m_i\)，每次取出的公因子均为 \(\prod m_i\) 的除数，总重数至多 \(\tau(\prod m_i)^{O_k(1)}\)。非零项有 \(\prod m_i=d^2 n\)。因此
\[
    c_n=0\ (n\gg_F M^k),\qquad |c_n|\ll A^{o(1)}/\sqrt n,           \tag{1}
\]
因为给定 \(n\) 至多有 \(O(M^{k/2}/\sqrt n)\) 个 \(d\)，每个乘积仅有除数幂种分解。这里及下文所有尺度在 \(A\) 的固定幂内。\(A^{o(1)}\) 表示允许任何指定小正幂，固定阶导数和辅助小频率亦可取 \(A^{o(1)}\)。若取 \(A^\delta\) 的辅助截断，最终损失是固定倍的 \(\delta\)，取 \(\delta\) 足够小。

令 \(1/2\le N\ll M^k,\ U\) 为固定正紧区间上的光滑函数，\(|v|\le A^{o(1)}\)，谱高 \(V\ge1\)。记 \(\sum_f^{V,*}\) 包含谱高至 \(V\) 的全纯、Maaß 和连续谱。连续谱用 [Young 第 8 节](https://arxiv.org/pdf/1710.03624#page=19) 的本原特征对分解，仅排除来源特征对均为平凡且 \(|t|\) 很小的部分。精确地，若辅助频率和光滑导数的尺度取固定对数幂，则排除 \(|t|\le A^\delta\)，\(\delta>0\) 任意小。若允许 \(A^{o(1)}\) 尺度，先规定 \(\delta\) 再令它们小于 \(A^{\delta/10}\) 并按所需导数阶数缩小。则
\[
 \boxed{\displaystyle
 \sum_f^{V,*}\left|\sum_n c_n U(n/N)n^{iv}R_f(n)\right|^2
 \ll A^{o(1)} V^2 (l V^2)^{a_k},\qquad
        a_3=9/20,\quad a_4=9/10.}                                    \tag{2}
\]
在此 \(l\) 可为任意整数，包括有平方因子的层。\(l\) 未必与 \(m_i\) 互素。下文证明 (2)。

## 2. 一个附带层内指标的四阶矩

令 \(\pi_f\) 为同一层外本征值对应的本原表示，导子 \(l_f\mid l\)。连续谱对应两个本原 Dirichlet \(L\) 函数之积，平凡中心特征使两导子相同，其平方整除 \(l\)。参见 [Young 第 4、8 节](https://arxiv.org/pdf/1710.03624) 以及 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3)。只在 \((a,l)=1\) 使用 Hecke 算子，对 \(h\mid l^\infty\) 有
\[
 R_f(ha)=R_f(h)\lambda_{\pi_f}(a).
\]
这里 \(\lambda_{\pi_f}\) 是按中心 \(1/2\) 归一化的系数。记 \(L^{(l)}\) 为去掉 \(l\) 的素因子处局部因子的 \(L\) 函数。对 \(s=1/2+\epsilon+iu,\ |u|\le A^{\delta/2}\)，任取足够小的 \(\epsilon>0\)，有
\[
  \sum_f^{V,*}|R_f(h)|^2 |L^{(l)}(s,\pi_f)|^4
                \ll A^{O(\epsilon+\delta)+o(1)} h V^2.                \tag{3}
\]
可取 \(\epsilon,\delta\) 随最终精度预选。证明如下。

层内 Euler 因子及其逆在这条线上只损 \(A^{o(1)}\)，因为 Satake 参数模长至多 \(p^{7/64}\)，缺少的参数按零计，且 \(\omega(l)=o(\log A)\)。因此对完整的 \(L(s,\pi_f)^2\) 用平滑近似函数方程，其两列长度均可取 \(P=lV^2 A^{O(\epsilon+\delta)}\)。这是次数四的函数，导子不超过 \(l^2\)，无穷处导子不超过 \(O((V+A^{\delta/2})^4)\)。见 [Harcos 的近似函数方程](https://arxiv.org/abs/math/0111312)。具体地，在完整平方的比值积分中用 \(e^{z^2}/z\)，移线取两列。对超过 \(P\) 的部分将轮廓移向右到足够大的固定实部。对保留的部分移到 \(\Re z=2\epsilon\)，由 Stirling 估计，各 gamma 比与导子因子在积分中花费 \(A^{O(\epsilon+\delta)}\) 和可积的高斯尾。此时本征参数的依赖均在和外，整数上的权是独立的复幂。对平凡来源的高谱参量，极点项的虚部位移 \(\gg A^\delta\)，由高斯因子可忽略。非平凡来源无极点。也可直接对两个一次多项式使用同一论证。

把整数 \(b\le P\) 写成 \(b=b_0 b_1,\ b_0\mid l^\infty,\ (b_1,l)=1\)。层内部分的系数绝对值合计至多
\(\prod_{p\mid l}(1-p^{-1/2+7/64+O(\epsilon)})^{-4}\ll A^{o(1)}\)。
在外面固定 \(b_0\)。对 \(b_1\) 的卷积系数有
\[
      (\lambda_{\pi_f}*\lambda_{\pi_f})(b_1)
         =\sum_{d^2 j=b_1}\tau(j)\lambda_{\pi_f}(j).
\]
这是两因子 Hecke 关系。绝对合计 \(d\) 只需 \(\sum_{d\le\sqrt P} d^{-1+O(\epsilon)}\)。剩余 \(j\) 权独立于 \(f\)，平方和 \(\ll A^{O(\epsilon+\delta)+o(1)}\)。\(R_f(h)\lambda_{\pi_f}(j)=R_f(hj)\)，对偶列可用本征值实性。故对谱的平方均值用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)，长度至多 \(hP\)，得 \(V^2+hP/l\ll A^{O(\epsilon+\delta)}hV^2\)。积分用 Minkowski，证明 (3)。这个步骤没有将层内本征值错误地当成任意旧形式的第一 Fourier 系数比。

## 3. 逐形式输入及其精度

在 (3) 同一范围内使用
\[
 |L^{(l)}(s,\pi_f)|\ll A^{O(\epsilon+\delta)+o(1)}
                            (l V^2)^{9/40}.                           \tag{4}
\]
对尖点表示，用 [Liyang Yang, Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity，v2 定理 B 式 (1.4)](https://arxiv.org/html/2607.04476v2)。明确地，取该式含 \(C(\pi)^{5/24+\vartheta/12}\) 的那一项，\(\vartheta=7/64\) 时该指数为 \(167/768<9/40\)。对 \(\pi_f\otimes|\cdot|^{iu}\)，中心特征是 \(|\cdot|^{2iu}\)，其导子 \(O(1+|u|)\)，本身的解析导子 \(\ll l(V+1+|u|)^2\)。这里用的是平凡有限中心特征的加强界，单用该文摘要中的一般指数 \(1/4-1/120\) 不足以给出 (4)。对非平凡来源的连续谱用 [Petrow–Young 的一般 Dirichlet Weyl 界](https://arxiv.org/abs/1908.10346)，两导子的乘积至多 \(l\)。平凡来源的高处用 zeta 函数的 Weyl 界。先在中心线上用这些界，再由 Phragmén–Lindelöf 移到所需实部。对 zeta 函数可先消去极点，再在 \(|t|\gg A^\delta\) 处除回。这里的外部输入以论文定理为准，未在本目录独立重证。

由 (3) 乘上 (4) 的 \(2k-4\) 次幂，得到
\[
 \sum_f^{V,*}|R_f(h)|^2 |L^{(l)}(s,\pi_f)|^{2k}
 \ll A^{O(\epsilon+\delta)+o(1)} h V^2 (l V^2)^{a_k}.                 \tag{5}
\]
若保留凸性界，也能得到同一结论的较弱版 \(a_3=1/2,\ a_4=1\)。它不依赖上述次凸性预印本。

## 4. 返回形式 Hecke 乘积

对每个 \(F\) 和 \(U\) 作 Mellin 反演。在 \(U\) 的反演中取实部 0，令 \(n^{iv}\) 及该反演产生的因子合为 \(n^{i\xi}\)。在每个 \(F\) 的反演中先取实部 2。按 \(n=h a,\ h\mid l^\infty,\ (a,l)=1\) 拆分。由于反演前 \(n\ll M^k\)，可在最初就固定 \(h\ll M^k\) 并只求和这些 \(h\)。由局部乘法及层外 Hecke 关系，反演中的 Dirichlet 级数恰为
\[
 R_f(h)h^{i\xi}\,
 B_{h,l}(\boldsymbol s)
 \prod_{p\nmid l}\left(\sum_{\boldsymbol e\ge0}
 p^{-\boldsymbol e\cdot\boldsymbol s}
 \sum_{b\ge0} C(p^{\boldsymbol e};p^b)p^{ib\xi}
                          \lambda_{\pi_f}(p^b)\right).                \tag{6}
\]
这里 \(s_i\) 是各 \(F\) 的 Mellin 变量，\(p^{\boldsymbol e}=(p^{e_1},\ldots,p^{e_k})\)。
\[
 B_{h,l}(\boldsymbol s)
   =\prod_{p\mid l}\sum_{\boldsymbol e\ge0}
      C(p^{\boldsymbol e};p^{v_p(h)})p^{-\boldsymbol e\cdot\boldsymbol s}.
\]
当 \(\Re s_i\ge1/2+\epsilon\)，
\[
       |B_{h,l}|\ll A^{o(1)}h^{-1/2}.
\]
因为每项 \(\sum e_i\ge v_p(h)\)，系数和分解数是 \((1+\sum e_i)^{O_k(1)}\) 量级的上界，乘遍坏素数只损除数幂。对 \(p\nmid l\) 将局部因子除以 \(\prod_i L_p(s_i-i\xi,\pi_f)\)。一次项全消，二次项中 \(p^{-s_i-s_j}\) 的差恰为 \(1-p^{2i\xi}\)（\(i<j\)），\(p^{-2s_i}\) 的差为零。三次及以上的余量为 \(O_k(p^{-3(1/2-7/64)})\)，因 \(3(1/2-7/64)>1\)。故剩余乘积在此域内绝对一致有界，常数依 \(\epsilon\)。

可将所有 \(\Re s_i\) 移到 \(1/2+\epsilon\)。平凡来源的连续谱先截 \(|\xi|,|\Im s_i|\le A^{\delta/3}\)，所以在保留的 \(|t|>A^\delta\) 上不遇极点。初始轮廓的尾及有限矩形横边由光滑 Mellin 衰减和多项式增长取到任意负幂，所需导数阶数随最终精度预选。对 (6) 的完整反演应用 Minkowski，\(M^{-k/2}\prod_i M^{\Re s_i}=M^{k\epsilon}\)。对每个固定 \(h\) 和一组 Mellin 参量，由 Hölder 将 \(\prod_i |L^{(l)}(s_i-i\xi,\pi_f)|^2\) 分成 (5) 的 \(k\) 个 \(2k\) 阶矩。平方和开方后出现的 \(\sqrt h\) 恰被 \(B_{h,l}\) 的 \(h^{-1/2}\) 抵消。最后 \(h\mid l^\infty,\ h\ll M^k\) 的个数为 \(A^{o(1)}\)，同 001 第 3 节的 Euler 乘积计数。任取足够小的 \(\epsilon,\delta\) 后即得 (2)。

注意 (2) 明确保留了低谱参量的平凡来源为例外；它可有远大于 (2) 的质量。须用 [005a](005a-principal-eisenstein-mean.md) 在互换公约数前后消去该项。
