# 固定偶数时，平移右侧素数窗口只有对数多个大相关

沿用 172 的 \(A,L,f,I,B,C,Z_{b,u}\)。取 \(J_b=\{s\le U:bs>Q_0\}\) 或 \(J_b=[1,U]\)，固定以后记 \(Z_{b,u}=Z_{b,u}(J_b)\)，\(a_b=(\log b)/b\)。令
\[
 D_A(j)=\sum_b a_b\sum_{u=1}^{b-1}Z_{b,u}\mathrm e(-ju/b).
\]
在两种选择下，\(D_A(0)=R(A)+O_K(AL^{-K})\)，沿用原规约的 Dirichlet GRH 和按 \(K\) 选取的阈值。取完整区间时有逐项恒等式
\[
 D_A(j)=\sum_{n\in I}f(n)T(A-n)
   \sum_b(\log b)\big(\mathbf1_{b\mid A+j-n}-1/b\big).              \tag{1}
\]
所有整数按通常整除关系计，包括 \(b\mid 0\)。这里仅平移最右边的真素数条件，所有截断、左权及 \(T(A-n)\) 都使用同一个 \(A\)。[172 的公式 (4)–(5)](172-prime-grid-large-sieve-and-farey-coordinates.md)

## 在任意固定幂长的整数范围同时估计

对任意固定 \(c,K>0\) 和每个充分大的 \(A\)，
\[
 \#\{|j|\le A^c:\ |D_A(j)|>A L^{-K}\}\ll_c L^{2K+26}.              \tag{2}
\]
证明只使用 (5) 和模素数的正交性。相位向量的 Gram 核为
\[
 G(t)=\sum_b a_b^2 c_b(t)
     =\sum_{b\mid t} b a_b^2-\sum_b a_b^2 ,
\]
其中右式两个求和都限制在原素数窗内。\(G(0)\le\sum_{n\le C}(\log n)^2/n\ll L^3\)。若 \(0<|t|\le 2A^c\)，它在 \((B,C]\) 中只有 \(O_c(1)\) 个相异素因子，故 \(|G(t)|\ll_c L^2/B\)。最后一项用 \(\sum_{n>B}(\log C)^2/n^2\ll L^2/B\)。

在任意 \(M\) 个不同整数构成的集合 \(\mathcal J\subset[-A^c,A^c]\) 上，Gram 矩阵的最大特征值以最大绝对行和控制。乘上 \(\sum_{b,u}|Z_{b,u}|^2\ll A^2L^{23}\)，得到
\[
 \sum_{j\in\mathcal J}|D_A(j)|^2
 \ll_c A^2 L^{23}\left(L^3+\frac{M L^2}{B}\right).                \tag{3}
\]
取所有越过阈值的 \(j\)，将右侧含 \(M\) 的项移至左侧，便得 (2)。同一式对幂次阈值也有内容。若 \(0<\eta<111/512\)，则 \(|D_A(j)|>A^{1-\eta}\) 的整数至多 \(O_c(A^{2\eta}L^{26})\) 个，因为 \(A^{2\eta}L^{25}/B=o(1)\)。

## 减去真实素数窗口的局部平均

令 \(W(m)=\sum_{B<b\le C,\ b\ {\rm prime},\ b\mid m}\log b\)。对任意连续 \(H\) 个整数构成的区间 \(\mathcal H\)，只要 \(L^{2K+28}\le H\le B\)，有
\[
 R(A)=\sum_{n\in I}f(n)T(m)
   \left(W(m)-\frac1H\sum_{j\in\mathcal H}W(m+j)\right)
   +O_K(AL^{-K}),\qquad m=A-n.                                     \tag{4}
\]
这里可直接对 (1) 取平均。由于 \(H<b\)，这些整数模 \(b\) 互异；有限 Parseval 给
\[
 \sum_{u=1}^{b-1}\left|\frac1H\sum_{j\in\mathcal H}\mathrm e(-ju/b)\right|^2
     = b/H-1.
\]
用 (5) 和 Cauchy，\(\left|H^{-1}\sum_{j\in\mathcal H}D_A(j)\right|
\ll A L^{13}/\sqrt H\)。从 \(D_A(0)\) 减去该平均，常数 \(\sum_b(\log b)/b\) 精确消去。这证明 (4)，隐常数与区间起点无关。可取正向、负向或贴近零的平均区间。

## 为什么 (2) 没有排除指定平移零

可在相同的素数频率上检验单独使用 (3) 的限度。记 \(g_0=G(0)>0\)，取测试数组 \(Z^*_{b,u}=A a_b/g_0\)，则 \(\sum|Z^*|^2=A^2/g_0\)，其投影为 \(D^*(j)=A G(j)/g_0\)。原素数窗包含 \((C/2,C]\)，用素数定理即有 \(g_0\gg 1\)。因此此数组满足 (5) 的平方预算，且 \(D^*(0)=A\)，对其他 \(|j|\le A^c\) 却一致有 \(|D^*(j)|\ll_c A L^2/B\)。这是对估计所用信息的例子。原式中的数组由 \(f(n)K_{J_b}(A-n)\) 唯一给定。要得到 \(R(A)=o(A)\)，仍须利用这个算术来源估计 \(D_A(0)\) 或等价的 (4)。
