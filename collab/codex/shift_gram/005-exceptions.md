# 冻结次弧积分与 a19f 原和的例外数

本篇把 [004 的非零平移估计](004-progression-and-gram.md) 用在不同目标的内积上。取 \(X\) 充分大，\(L=\log(2X)\)，\(A\) 遍历 \([X,2X]\) 的整数，所有幂次截断均按本身的 \(A\) 取整。定义
\[
 \begin{gathered}
 R_A=\lfloor A^{1/16}\rfloor,\quad D_A=\lfloor A^{1/4}\rfloor,\quad
 I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\cap\mathbb Z,\\
 M_R(m)=\sum_{e\mid m,\ e\le R}\mu(e),\qquad
 \mathcal B_A=\{b\in\mathbb P:\lfloor A^{111/256}\rfloor<b\le
    \lfloor\sqrt A\rfloor,\ b\nmid A\}.
 \end{gathered}
\]
令 \(\mathcal I_A\) 为 [2bd154](../../../docs/statement.md) 的原复次弧积分，\(\mathcal T_A\) 为下列 [a19f](../moments/A19ExactSplit.lean) 的原和
\[
 \mathcal T_A=
 \sum_{\substack{av+bc=A,\ av\in I_A\\ R_A<a\le D_A,\ v>R_A\\
                     b\in\mathcal B_A,\ c\ge1}}
      M_{R_A}(a)\Lambda(v)(\log b) M_{R_A}(c).
\]

## 1. 结论

对每个固定 \(K\ge0\)，有
\[
 \boxed{\quad
 \#\{A\in[X,2X]:\max(|\mathcal I_A|,|\mathcal T_A|)>X L^{-K}\}
      \ll_K L^{2K+4}(\log L)^2 .\quad}                              \tag{1}
\]
特别适用于原偶数及实部的绝对值。结论不需要 GRH。若用 [052 式 (1)](../052-two-prime-divisor-weights.md) 转回归档余项 \(\Re\,{\rm longPrimeShiftWideRemainingRows}(A)\)，则另保留那条规约的 Dirichlet GRH。这种转回只宣称 (1) 的对数阈值结论。

在任意含 \(m\ge1\) 个不同整数的集合 \(\mathcal E\subset[X,2X]\) 上有
\[
 \begin{array}{ll}
 \displaystyle\sum_{A\in\mathcal E}|\mathcal I_A|^2
        \ll X^2 L^4\log^2(2m),&m\le X^{\Delta},\\[3pt]
 \displaystyle\sum_{A\in\mathcal E}|\mathcal T_A|^2
        \ll X^2 L^4\log^2(2m),&m\le\exp(c_1\sqrt L)
 \end{array}                                                       \tag{2}
\]
对每个固定 \(0<\Delta<1/320\) 及某绝对 \(c_1>0\) 成立，第一式的隐常数可依赖 \(\Delta\)。第一式还给
\[
 \#\{A\in[X,2X]:|\mathcal I_A|>X^{1-\lambda}\}
     \ll_\lambda X^{2\lambda}L^6
        \qquad(0<\lambda<1/640).                                 \tag{3}
\]
这里 (3) 直接估计冻结积分，未将任意负对数幂的比较误差当成幂次误差。

## 2. 同一段内的右向量

用 [004 §3](004-progression-and-gram.md) 的 \(G_A,G_A^\circ\)，两者都乘 \(\mathbf1_{n\in I_A}\)。令
\[
 F_A^{\rm full}(n)=\sum_{\substack{a\mid n,\ R_A<a\le D_A\\ n/a>R_A}}
                        M_{R_A}(a)\Lambda(n/a).
\]
有
\[
 \mathcal T_A=\langle F_A^{\rm full},G_A\rangle,\qquad
 \mathcal I_A=\langle F_A^{\rm full},G_A^\circ\rangle
                      +O(X^{9/10}).                                 \tag{4}
\]
第一个等号来自 \(M_{R_A}(bc)=M_{R_A}(c)\) 对 \(b>R_A\) 的素数成立。第二个使用 [major_bridge/01 式 (4)](../major_bridge/01-major-arcs.md) 的主弧比较，它对每个 \(A\) 的无条件误差为 \(O(X^{43/48}L^{12})\)。简要地说，在宽度 \(W/(qA)\)、\(W=256\lfloor A^{1/3}\rfloor\lfloor\log_2(A+2)\rfloor^2\) 的主弧上，用 \(D_t(\alpha)=\sum_{n\in I_A,t\mid n}{\rm e}(n\alpha)\)。若 \(q\mid e\)，则 \(D_{be}-b^{-1}D_e=O(1)\)。其他 \(be\) 互不相同，按 \(q\) 的剩余类求几何和，因 \(beW/A=o(1)\) 且 \(q<b\)，费用合计 \(O(A^{9/16}L^2)\)，对 \(b^{-1}D_e\) 直接用 \(O(q)\)。主弧测度 \(O(A^{-1/3}L^2)\)。次弧上 \(\|e\alpha\|>W/A\) 对所有 \(e\le R_A\) 成立，故 \(D_e\) 在此的平方积分 \(O(A/W)\)。由此右侧主弧多项式与全周期中心之差的二范数 \(\ll A^{19/48}L^3\)。乘左侧二范数再用 Parseval，得到 (4)。这一步不需要把短除数中心估成小量。

在 \(I_A\) 上去掉 \(v=n/a\) 为高次素数幂的项。这样的 \(a,v\) 至多 \(O(X^{3/4} L)\) 对，逐 \(A\) 的总误差为 \(O(X^{3/4+o(1)})\)。真素数 \(v\) 在原窗口内大于 \(X^{.70}\)，因为 \(63/64-1/4>.70\)。在整个 \(1\le n\le 2X\) 上若有 \(p>X^{.70}\) 的素因子，必唯一。写 \(n=a p\)。于是可将两式中的左向量换为
\[
 F_A(n)=(\log p)\mathbf1_{R_A<a\le D_A}M_{R_A}(n),                  \tag{5}
\]
无此 \(p\) 时取 0。唯一性对不同 \(A\) 同时有效。取 \(n\) 的开区间已放在右向量中。

## 3. 一族不交短区间的 Möbius 平方和

下面用到
\[
 \sum_{n\le 2X} |M_T(n)|^2\ll X\quad(1\le T\le 2X^{1/16}).          \tag{6}
\]
若 \(J_i\) 为 \([T,2T]\) 内两两不交的整数区间，则还有
\[
 \sum_i\sum_{n\le 2X}
      \left|\sum_{\substack{d\mid n\\d\in J_i}}\mu(d)\right|^2
       \ll X\quad(1\le T\le 2X^{1/16}).                             \tag{7}
\]
常数与区间数无关。为证二式，展开平方以 \(2X/[d_1,d_2]\) 代替倍数个数，全部误差 \(O(T^2)\)。用 \((d_1,d_2)=\sum_{r\mid d_1,d_2}\varphi(r)\)，主项除以 \(2X\) 后为
\[
 \sum_{r\le 2T}\frac{\mu(r)^2\varphi(r)}{r^2}
  \sum_i\left|\sum_{\substack{m:\ rm\in J_i\\(m,r)=1}}
                                 \mu(m)/m\right|^2 .                \tag{8}
\]
(6) 时只有一个区间 \([1,T]\)。由 [Mertens 函数界](https://arxiv.org/abs/2208.06141) 分部求和，
\(\sum_{m\le z}\mu(m)/m\ll (1+\log z)^{-2}\) 对 \(z\ge1\) 成立。将互素限制写成卷积
\(\mu(m)\mathbf1_{(m,r)=1}=(\mu*\mathbf1_{\{h\mid r^\infty\}})(m)\)，并用
\(1+\log z\le(1+\log h)(1+\log(z/h))\)，得到
\[
 \left|\sum_{m\le z,\,(m,r)=1}\mu(m)/m\right|
 \ll \frac{P(r)}{(1+\log z)^2},\qquad
 P(r)=\prod_{p\mid r}(1-p^{-1/2})^{-1}.
\]
确实 \((1+\log h)^2\ll\sqrt h\)。另外 \(\sum_{r\le R}P(r)^2\ll R\)，因为在素数上展开 \(P^2\) 后，平均值的上界为收敛乘积
\(\prod_p(1+((1-p^{-1/2})^{-2}-1)/p)\)。

在 (7) 中内和的绝对值之和至多 \(\sum_{T/r\le m\le 2T/r}1/m=O(1)\)。每个区间取两个前缀之差，最大值至多 \(O(P(r)/(1+\log(2T/r))^2)\)。下端小于 1 时用平凡界。故平方和由这两个界的乘积控制。在 (6) 中直接平方前缀界。对 \(r\) 从 \(2T\) 向下按倍区间求和，用 \(\sum_{j\ge0}(1+j)^{-2}<\infty\)，即得 (6)、(7)。

由 \(B_A\ll L\)（Chebyshev 界分部求和）及 \(\sum_{b\mid y,\,b\ {\rm prime}}\log b\le\log y\)，(6) 还给出
\[
            \|G_A\|_2^2+\|G_A^\circ\|_2^2\ll XL^2.                  \tag{9}
\]

## 4. 移动左权的平方变化量

任意严格递增的有限样本 \(A_1<\cdots<A_r\) 都满足
\[
 \|F_{A_1}\|_2^2+
 \sum_{i=2}^r\|F_{A_i}-F_{A_{i-1}}\|_2^2\ll X L^2.                 \tag{10}
\]
第一项用 (6)。在 (5) 的两个指标均为 1 的地方，差只来自 \(R_{A_i}\) 的增加，对应两两不交的区间
\((R_{A_{i-1}},R_{A_i}]\subset [T,2T]\)，\(T=\lfloor X^{1/16}\rfloor\)。由 (7) 可得上界。若二者均为 0 则无差。

余下是进出窗口的变化。固定 \(n=ap\)，因两个端点都单调，指标最多发生两次改变。改变时 \(a\) 落在 \(a\asymp X^{1/16}\) 或 \(a\asymp X^{1/4}\) 的两段内。对应的 \(|M_{R_{A_i}}(n)|\) 及前一项至多
\[
          |M_T(n)|+V(a),\qquad V(a)=\sum_{T<d\le 2T,\ d\mid a}1.
\]
这里 \(p>2T\)。第一部分的平方合计用 (6)。对每个相关的 \(a\) 尺度 \(Z\)，
\[
 \sum_{a\asymp Z}\frac{V(a)^2}{a}
    \ll \sum_{d_1,d_2\asymp T}\frac{1}{[d_1,d_2]}\ll L .
\]
第一个不等式用 \(a\le C Z\) 的倍数总数，第二个再展开公因子。给定 \(a\)，可能的 \(p\) 至多 \(O(X/(aL))\)，因为 \(a\ll X^{1/4}\)。所以 \(V(a)^2\) 对所有这些 \(n\) 的和为 \(O(X)\)。乘回 \((\log p)^2\)，证明 (10)。这里没有冻结 \(R_A\)，也不需为每个 \(A\) 支付一次短区间误差。

## 5. 对稀疏样本求和

把 \(G_A^\circ\) 或 \(G_A\) 统记为 \(g_A\)，\(m\) 各自取 (2) 允许的上限。[004 式 (5)](004-progression-and-gram.md) 与 (9) 给出其 Gram 矩阵绝对行和 \(\ll X L^2\)，因为 \(\Delta<1/320\) 且 \(c_1\) 可取充分小。对每个固定向量 \(f\) 及样本子集 \(\mathcal J\) 有
\[
 \sum_{A\in\mathcal J}|\langle f,g_A\rangle|^2
    \ll X L^2\|f\|_2^2.                                            \tag{11}
\]
这由对偶性直接得到。展开 \(\|\sum_A z_A g_A\|_2^2\)，以
\(2|z_A z_{A'}|\le |z_A|^2+|z_{A'}|^2\) 估计交叉项即可。

将样本递增排序，并用最后一个 \(F_{A_m}\) 重复填充到二次幂。写 \(f_i=F_{A_i},\ f_0=0,\ h_i=f_i-f_{i-1}\)。每个前缀 \([1,i]\) 拆成对齐的二进段，每层至多一个。令 \(h_J=\sum_{j\in J}h_j\)。固定一层，所有用到的段 \(J\) 两两不交，且
\[
                  \sum_J\|h_J\|_2^2\ll XL^2 .
\]
这是因为每个 \(h_J\) 是段尾与段首之前两个 \(f\) 的差，把这些端点按次序合并为一个子样本即可用 (10)，重复的点差为 0。对段 \(J\) 使用 (11)，仅选那些前缀分解包含 \(J\) 的真实目标 \(A_i\)。合并本层得平方和 \(O(X^2L^4)\)。最后对 \(O(\log(2m))\) 层用二范数的三角不等式，得到 (2) 的右端。恢复 (4) 及素数幂误差只需 \(O(m X^{9/5})\) 的附加平方费用。

## 6. 计数与限制

若有 \(m\) 个越过 \(XL^{-K}\) 的不同目标，则在允许的样本大小内，(2) 给 \(m\ll L^{2K+4}\log^2(2m)\)。先取一个大小为 \(\lceil L^{2K+5}\rceil\) 的子集便矛盾。故可以代入全部例外，且 \(\log(2m)\ll_K\log L\)。两类例外取并得 (1)。以同一方法在第一式中取 \(2\lambda<\Delta<1/320\)，先试 \(m=\lfloor X^{\Delta}\rfloor\)，得到 (3)。特别地，对任意趋于无穷的 \(H\le X\) 且 \(H/(L^4(\log L)^2)\to\infty\)，任意 \(H\) 个不同偶数上的 \(|\mathcal I_A/A|^2\)、\(|\mathcal T_A/A|^2\) 平均值均为 \(o(1)\)。当 \(H\) 超过 (2) 的适用范围时可按大小相近的子集分组。

(1)–(3) 均允许孤立的、随 \(X\) 移动的例外。取 \(m=1\) 时 (2) 只给 \(O(XL^2)\)。若仅把右向量的两两内积作为信息，左向量可以选成某一个右向量，自己与自己的内积不会由 (5) 的非零平移估计控制。要给 `Conjectures.Cuts.Task2bd15430729e9a2871658f33` 逐偶数证明，还需对指定的 \(F_A\) 与同一个 \(A\) 的 \(G_A^\circ\) 证明 \(|\langle F_A,G_A^\circ\rangle|=o(A)\)。

## 7. 可变阈值的统一形式与有限计数定理

还有如下包含 (1)、(3) 的统一估计。固定 \(0<\epsilon<1/640\)，取 \(Z_A\) 为 \(|\mathcal I_A|\) 或 \(|\mathcal T_A|\)。则
\[
 \#\{A\in[X,2X]: Z_A>X/T\}
   \ll_\epsilon T^2L^4\log^2(2TL),\qquad
 \begin{cases}
  1\le T\le X^{1/640-\epsilon}&(Z_A=|\mathcal I_A|),\\
  1\le T\le\exp(c_2\sqrt L)&(Z_A=|\mathcal T_A|),
 \end{cases}                                                       \tag{12}
\]
其中 \(c_2>0\) 为充分小的绝对常数。特别是第二行的 \(T\) 可以超过任意固定的对数幂。

给出精确的有限版本。设 \(B\) 为例外整数的有限集合，对每个 \(A\in B\) 有
\[
   t+\mathfrak e\le Z_A\le|\langle F_A,g_A\rangle|+\mathfrak e,
   \qquad \|g_A\|^2\le P,\qquad
      |\langle g_A,g_{A'}\rangle|\le Q\quad(A'\in B,\ A'\ne A),
\]
其中 \(t,P,Q\ge0\)。令整数 \(k\) 固定。假定对所有 \(m<2^k\) 个例外数的递增子样本，补零于下标 0 并在下标 \(m\) 后作常值延拓时，每个二进层的不交段差平方和都不超过 \(V\)。如果
\[
             2 k^2 QV\le t^2,\qquad 2 k^2 PV<(2^k-1)t^2,            \tag{13}
\]
则
\[
                 |B|<2^k,\qquad |B|t^2\le2 k^2 PV.                  \tag{14}
\]
理由是每当 \(m\le |B|,\ m<2^k\)，第 5 节不预先舍掉非对角项时给 \(m t^2\le k^2(P+mQ)V\)。(13) 的第一式吸收含 \(mQ\) 的项，第二式排除 \(m=2^k-1\) 这一候选大小。再取 \(m=|B|\) 即得 (14)。从有限集合中取出有序样本到 (14) 的过程见 [MovingGram.lean](MovingGram.lean) 的 `GoldbachCollab.ShiftGram.exceptional_count`。它以平方变化量、不同目标内积、对角和比较误差为明确假设。

在 (12) 中取 \(t=X/(2T),\ \mathfrak e=O(X^{9/10})\) 为统一比较误差，\(P,V\ll XL^2\)，
\(k=\lceil\log_2(2T^2L^7)\rceil\)。于是 \(k\ll\log(2TL)\ll L\)，(13) 的第二式由 \(L^7\) 相对于 \(k^2L^4\) 的余量给出。第一式分别用 \(Q\ll_\epsilon X^{1-1/320+\epsilon}\) 和 \(Q\ll X\exp(-c\sqrt L)\)，其中第二行取 \(2c_2<c\)。代入 (14) 即得 (12)。注意第二行全程用原 \(G_A\) 的不同目标内积，不靠把 (4) 中的短中心估成任意负对数幂。
