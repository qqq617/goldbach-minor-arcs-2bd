# 把整窗的短素因子界推到 \(167/1250\)

沿用 [002 式 (1)](002-reducing-the-left-cofactor-to-one-prime.md) 的原行及 \(S\)，以及 [003](003-an-integer-expansion-through-six-factors.md) 的 \(L,z,R\)。置
\[
        \kappa=167/1250=.1336,\qquad R_1=\lfloor A^\kappa\rfloor .
\]
以下证明，对每个充分大的偶数 \(A\) 和每个固定 \(J>0\)，
\[
                 |S(R<P^-(a)\le R_1)|\ll_J AL^{-J}.                 \tag{1}
\]
而且 003 第 3 节的短素数标记上端可以统一提高到 \(R_1\)。可在 003–007 整体改用 \(R_1\) 作粗糙阈值，\(j\le6\) 仍成立。本篇本身只用 [005 的六阶矩凸性版本](005-level-average-of-a-smooth-hecke-polynomial.md)，即 \(b_3=3/2\)，不需 005b 的次凸性预印本。若沿 006 处理 \(a>A^{.231}\)，那一步可在 005b 的次凸性与 [010](010-a-second-level-switch-without-subconvexity.md) 的二次换层中任选其一。

## 1. 在哪里改变 002

只需处理 \(R<p\le R_1\)，\(p\) 为标记素数，\(p\asymp N\)。在 (1) 上 \(a=p\) 为素数，\(M_U(a)=1\)。在 003 的应用中仍按同一规则选取 \(p\)，长列权只需平方平均的固定阶除数界。右边 \(b\) 为原窗真素数。照 002 取 \(P=F,\ J_0=1,\ T=N\)，即完整的 \(e\) 为两个模数共用的因子。下文用 \(M\) 表示第二轮 Poisson 后的对偶指标尺度，对应 002 的 \(D\)，不再表示原长列长度。

从第 3 节到 002 式 (12) 均适用。特别是 \(P/N\ll A^{1/16-.127}\)，小公因子段的完整周期仍用短素数大筛。第二次平方后
\[
  r,s\asymp N^2,\quad q=rs,\quad (r,s)=(q,A)=1,\qquad
  M\ll_{\log}N^2,\quad K\ll_{\log} E N^4,\quad
  E=B^2/A\le1.
\]
\(r,s\) 各为两枚 \(\asymp N\) 的素数之积。两边的素数不交，每个 \(q\) 只有常数种分配。对角沿用 002 式 (9)。Ramanujan 和的相对指数至多 \(2(\kappa+1/16)-111/256<-.04\)。按 [006 第 2 节](006-eliminating-two-long-factors.md) 对 \(m/M,|y|/K,r/N^2,s/N^2\) 作光滑分离。此处 \(m B/(st)\) 的 \(s\) 依赖亦在归一化紧区间内。于是每个模式都可取跨层共用的光滑权 \(F_0(m/M)\)。其余系数满足 002 式 (10)。小谱高截断以及 Fourier 模式的取法同 006 第 3 节。

## 2. 要用的混合矩

设 \(\mathcal Q\) 为上述实际 \(q\) 的集合，\(a_0\mid A\)。在 Maaß 尖点谱 \(|t_f|\le V_0\) 上，\(V_0\) 和 \(F_0\) 的导数尺度按 005 式 (1) 选取。令
\[
 \mathcal I=\frac1{N^4 M}\sum_{q\in\mathcal Q}\sum_f
 |\lambda_f(a_0)|^2
 \left|\sum_m F_0(m/M)R_{f,\mathfrak b_q}(m)\right|^2 .
\]
如有多个 \(r,s\) 分配，可分别取任意一个再相加。令 \(\vartheta=7/64\)。所需估计为
\[
 \mathcal I\ll A^{o(1)}
   \left(A^{2\vartheta/3}+A^{2\vartheta/3+1/3}N^{-5/2}\right).        \tag{2}
\]
对非平凡尖点，先观察 \(|W_r\) 酉且与所有层外算子交换，所以在完整的同时本征空间上求和时可把 \(\mathfrak b_q\) 换成 \(\infty\)，包括权 \(|\lambda_f(a_0)|^2\)。全纯及连续谱另外由 Ramanujan 界和普通大筛控制。

**重复素因子。** 若 \(q\) 非平方自由，共有 \(O(N^3)\) 个，逐层用 001 式 (4)。因 \(q\asymp N^4\gg\sqrt A,\ M^2\ll_{\log}q\)，相对于 \(\mathcal I\) 只费 \(A^{\vartheta+o(1)}/N\)。

**含层内因子的 \(m\)。** 在所有其他层把 \(m=h t,\ h\mid q^\infty,\ (t,q)=1\)。对 \(h>1\) 有 \(h\gg N\)。逐层用 001 式 (5)–(6)，保留 \(Y\sqrt h=M/\sqrt h\) 的增益，合计费用
\[
                 \ll A^{\vartheta+o(1)} N^{-1/2}.
\]
这已经小于第一项。下面只需 \(q\) 平方自由和 \(h=1\)。

## 3. 在本原层处理三次方

固定 \(j=3,4\)，\(Q_j=N^j\)，\(l\asymp Q_j\) 为 \(j\) 枚 \(\asymp N\) 的不同素数之积，\((l,A)=1\)。对本原层为 \(l\) 的新形式 \(g\)，令
\[
 w_g=|R_{g,\infty}^{(l)}(1)|^2,\qquad
 P_g(l)=M^{-1/2}\sum_{(m,l)=1} F_0(m/M)\lambda_g(m).
\]
括号上的 \(l\) 指用本原层而非较大层的范数。以下均取 \(|t_g|\le V_0\)。有
\[
 \frac1{Q_j}\sum_{l}\sum_{g\ {\rm new}} w_g|P_g(l)|^6
 \ll A^{o(1)}
      \left(1+\frac{(M^3/Q_j)^{3/2}}{Q_j}\right).                     \tag{3}
\]
证明不能直接使用 005 式 (1)，因为 \(m\) 的区间会遇到层内素数。先用同一篇第 2–4 节已证的线性式平方均值，取 [005b 的形式系数](005b-the-switched-spectral-sum.md) \(c_n\) 和 \(k=3\)。这个估计对任意层成立，因只在把原 Hecke 多项式换成线性式时才需互素性。于是用
\(\sum_n c_n R_{g,\infty}^{(l)}(n)\) 替代 \(R_{g,\infty}^{(l)}(1)P_g(l)^3\) 后，(3) 成立。

两者的差来自至少一个 \(m_i\) 不与 \(l\) 互素的**原三元组**。只排除最终的 \(n\) 含层内素因子会漏掉经 Hecke 乘法约掉的因子。把三个 \(m_i=h_i t_i,\ h_i\mid l^\infty,\ (t_i,l)=1\)，固定 \(H_1=h_1 h_2 h_3>1\)。在层内部分形式相乘后，指标为 \(h'=H_1/d^2\) 的项数为除数幂。平方自由平凡特征新形式满足
\[
      R_g(h'n')=\lambda_g(h')R_g(n'),\qquad
       |\lambda_g(h')|=(h')^{-1/2}\quad ((n',l)=1).
\]
这是 Atkin–Lehner 理论的坏素数公式及 \(U_p\) 递推，见 [Rigorous computation of Maass cusp forms of squarefree level](https://link.springer.com/content/pdf/10.1007/s40993-022-00393-y.pdf#page=5)。层外三元组 \(t_i\) 的乘积 \(\ll M^3/H_1\)，所以 (005b 式 (1) 的同一计数) 对每个 \(n'\) 的归一化系数至多 \(A^{o(1)}(H_1 n')^{-1/2}\)。逐层大筛后平方和
\[
           \ll \frac{A^{o(1)}}{H_1 h'}\left(1+\frac{M^3}{H_1 Q_j}\right)
           \ll A^{o(1)}.
\]
最后一步若 \(H_1\) 为一枚素数，则 \(H_1=h'\asymp N\)，其余情形 \(H_1\gg N^2\)。使用 \(M\ll_{\log} N^2,\ Q_j\ge N^3\)。各个 \(h_i,h',d\) 的种数至多 \(A^{o(1)}\)，故 (3) 得证。

按 006 式 (7) 的 Hölder 步骤，由 (3) 得
\[
 \frac1{Q_j}\sum_l\sum_g w_g|\lambda_g(a_0)|^2|P_g(l)|^2
 \ll A^{2\vartheta/3+o(1)}
 (1+\sqrt A/Q_j)^{2/3}
       \left(1+\frac{(M^3/Q_j)^{3/2}}{Q_j}\right)^{1/3}.              \tag{4}
\]
当 \(j=4\) 时两括号有界（允许对数幂）。这就是 (2) 的新形式部分。

## 4. 旧形式及返回色散估计

设 \(q=l e_0\)，\(g\) 为层 \(l\) 的新形式。它在层 \(q\) 上的旧空间有正交归一基，使
\[
 \sum_{f\ {\rm from}\ g}|R_{f,\infty}^{(q)}(1)|^2
           \ll A^{o(1)} w_g/e_0 .                                     \tag{5}
\]
直接用 [Assing–Blomer–Li 式 (3.3)](https://arxiv.org/html/2005.13915#S3)：每个基向量由 \(g(dz),\,d\mid e_0\) 线性组合而成，系数 \(\ll A^{o(1)}\)，只有 \(d=1\) 贡献第一系数。该文在较大层归一化，范数平方倍率是 \([\Gamma_0(l):\Gamma_0(q)]=\prod_{p\mid e_0}(p+1)\ge e_0\)。对 \((m,q)=1\) 的列和 \(a_0\) 处本征值，整个旧空间都使用同一 \(\lambda_g\)。

若 \(e_0\) 含至少两枚素数，逐个 \(q,l\) 用 (5)、\(|\lambda_g(a_0)|^2\ll A^{2\vartheta+o(1)}\) 及 \(l\) 层的一般谱大筛，归一化后费用至多
\[
        A^{2\vartheta+o(1)}e_0^{-1}(1+M/l)
                          \ll A^{2\vartheta+o(1)}N^{-2}.
\]
只剩 \(e_0=p\asymp N,\ l\asymp N^3\)。先把短列从 \((m,q)=1\) 改为 \((m,l)=1\)。差列归一化后是
\[
 \frac1{\sqrt M}\left[
 \lambda_g(p)\sum_{(t,l)=1} F_0(pt/M)\lambda_g(t)
      -\sum_{(t,l)=1} F_0(p^2 t/M)\lambda_g(t)\right].
\]
逐层大筛并乘上 \(p^{-1} A^{2\vartheta+o(1)}\)，相对 \(\mathcal I\) 的费用
\(\ll A^{2\vartheta+o(1)}N^{-2+2\vartheta}\)，这里 \(p\) 已经在 \(l\) 层以外。主列对每个 \(l\) 合计 \(O(N)\) 种 \(p\)，(5) 的 \(1/p\) 抵消了此数目。归一化时 \(Q_3/N^4=N^{-1}\)。故用 (4) 得
\[
   A^{2\vartheta/3+o(1)}N^{-1}
            (\sqrt A/N^3)^{2/3}(N^{3/2})^{1/3}
        =A^{2\vartheta/3+1/3+o(1)}N^{-5/2}.
\]
所有其余费用在 (2) 中可吸收。这就证明 (2)。

现在按 006 第 3 节在全部层上对两列用 Cauchy，用 (2) 代替 002 式 (13) 中的 \(\mathcal L_*^2\)。同样的差值计数、\(K_0^{2\vartheta}/H\) 代价和 \(E\) 因子不变。于是 002 式 (14) 的相对平方指数变为（\(n_0=\log_A N\)）
\[
 \begin{split}
 -1+6n_0+2/16+\max\{7/96,\,13/32-(5/2)n_0\}
 &\le\max\{-29/60000,-23/20000\}\\
 &=-29/60000 .
 \end{split}
\]
允许一致 \(o(1)\) 扰动。故 (1) 及 003 中标记上端的提高成立。与 002 合并，\(A^{1/32}<P^-(a)\le A^{167/1250}\) 整段的原权有任意负对数幂节省。将 007 式 (1) 换为 \(R_1\) 时，\(v<A^{1-\kappa}\)，七个 \(>R_1\) 的整数仍乘不进来。保留 007 式 (2) 的确切权重和原窗口，三、五素因子项现在均可要求最小素因子 \(>R_1\)。
