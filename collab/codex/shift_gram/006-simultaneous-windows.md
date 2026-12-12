# 短除数可逐个取绝对值的共同例外集

本篇在 [005](005-exceptions.md) 的不同目标内积方法上，处理 [067 第 4 节](../067-report-on-the-frozen-remainder-and-uniform-exceptional-sets.md) 的全部可选区间。即使在同一个 \(A\) 上，每个 \(e\) 也可以各选一个 \(b\) 区间。作为另一推论，得到 [269 式 (7)](../269-the-full-prime-windows-and-the-two-divisor-endpoints.md) 的多对数例外数界。以下三项都不需要 GRH，仍依赖 [001](001-weighted-fixed-index.md) 的谱输入。

## 1. 三个结论

置 \(L=\log(2X),\ X\le A\le 2X,\ A\in\mathbb Z\)。下文 \(P_\alpha=\lfloor A^\alpha\rfloor,\ U=P_{1/16},\ D=P_{1/4},\ V=P_{15/128},\ B=P_{111/256},\ C=P_{1/2}\)。设 \(I\subset(U,D]\)，\(\mathcal N\subset(0,A)\)，\(J\subset(B,C]\) 为任意整数区间。素数 \(p,b\) 均为真实素数。定义
\[
 F_I(n)=\sum_{\substack{ap=n,\ a\in I,\ p>V}} M_U(a)\log p,
 \qquad M_U(a)=\sum_{d\le U,\ d\mid a}\mu(d),
\quad
 T_e(I,\mathcal N,J)=
  \sum_{n\in\mathcal N}F_I(n)
           \sum_{\substack{b\in J\\be\mid A-n}}\log b .
\]
可要求 \(b\nmid A\)，也可不要求。以下对选择之一成立，两个约定取并仍成立。各上确界只涉及有限个整数子集，空区间贡献为零。

**带符号的整窗。** 令
\[
 W_A=\sup_{I,\mathcal N,J,E,S}
 \left|\sum_{\substack{e\in E\\1\le e\le U}}\mu(e)
       T_e(I,\mathcal N,J\cap(0,S/e])\right|
\]
其中 \(E\) 是任意整数区间，\(S\) 是任意实数。则每个固定 \(K\ge0\) 有
\[
 \#\{A: W_A>XL^{-K}\}\ll_K L^{2K+4}(\log L)^4.                    \tag{1}
\]
这里 \(p>V>U\) 给 \(M_U(ap)=M_U(a)\)。故 \(\mathcal N=(0,A)\) 时恰含 067 的 \(C_A(I,J,E,S)\)，两个负号互消。(1) 不依赖于 \(S\) 的最大值，覆盖 \(S=(2X)^{9/16}\) 以及所有移动阈值。

**逐个短除数。** 还有
\[
 \begin{split}
 Z_A&=\sup_{I,\mathcal N}\ \sum_{e=1}^U
                   \sup_{J_e\subset(B,C]}|T_e(I,\mathcal N,J_e)|,\\
 \#\{A:Z_A>XL^{-K}\}&\ll_K L^{2K+7}(\log L)^4.                     \tag{2}
 \end{split}
\]
\(J_e\) 各为一个区间。左边的 \(I,\mathcal N\) 对这一组 \(e\) 共用。因取绝对值，(2) 完全不需要 \(e\) 上的 Möbius 符号或平方自由限制。它也不需要先在 \(e\) 之间合并再允许 \(A\) 越过阈值。

**左边改为两枚真素数。** 在 \(F_I\) 中以 \(\mathbf1_{a\ {\rm prime}}\) 替代 \(M_U(a)\)，在 \(W_A\) 中另要求 \(e>X^\rho\)，其中 \(0<\rho<1/16\) 预先固定。记所得为 \(W_A^{\mathbb P,\rho}\)。则
\[
     \#\{A: W_A^{\mathbb P,\rho}>XL^{-K}\}
         \ll_{\rho,K} L^{2K+3}(\log L)^2 .                           \tag{3}
\]
特别地，269 的 \(S(A)\) 及其 [268 式 (7)](../268-the-prime-pair-and-the-short-mobius-divisor.md) 所给端点差满足 (3) 的同一界，限偶数即可。取 \(\rho=.058\)，三个闭窗使用各自的 \(A\)，\(\mathcal N\) 取原 \(I_A\)。该项的 \(v>U\) 在中央区间中自动大于 \(V\)，去掉高次素数幂的费用为 \(O(X^{3/4+o(1)})\)，见 [005 第 2 节](005-exceptions.md)。转回端点差时在 268 的比较误差中取 \(K+2\)，并把阈值留出一半。

## 2. 右列允许的区间和平方范数

统一写成
\[
 H(y)=\sum_{e\le U}\gamma_e
       \sum_{b\in J_e}(\log b)\mathbf1_{be\mid y},\qquad
 H^0(y)=\sum_{e\le U}\gamma_e
       \sum_{b\in J_e}\frac{\log b}{b}\mathbf1_{e\mid y},\qquad
 H^\circ=H-H^0.
\]
这里 \(|\gamma_e|\le1\)，可随 \(A\) 选择。为取得 (2)，每个 \(e\) 先选使绝对值最大的 \(J_e\)，再令 \(\gamma_e\) 等于相应实数的符号。对 (1)、(3) 取相应的 \(\mu(e)\) 及区间条件。

[004 式 (1)](004-progression-and-gram.md) 对 \(H^\circ\) 仍成立。事实上 [003 第 4 节](003-shifted-divisors.md) 的 Perron 分离可在整数前缀 \(b\le T_e'\) 中使用依赖 \(e\) 的截断。因 \(T_e'\le 2X\)，\((T_e'+1/2)^s\) 作为 \(e\) 列系数只花常数，截断误差一致。自由长列的情形先固定 \(e\)，仍只有一个区间。去掉 \(b\mid A\) 的费用与 004 相同，完整周期之差也仍逐 \(b,e,q\) 抵消。于是对不同的 \(A_i,A_j\)，把
\[
 g_i(n)=\mathbf1_{n\in\mathcal N_i}H_i^\circ(A_i-n)
\]
与 \(g_j\) 配对，得到
\[
            |\langle g_i,g_j\rangle|
               \ll_\epsilon X^{1-1/320+\epsilon}.                   \tag{4}
\]
这是因为第二列是模数 \(q=be\) 或 \(e\) 的除数和，合并后每个系数 \(\ll L\)。共同支撑仍为单个整数段。

在 (2) 中，\(|H|+|H^0|\ll L\tau(y)\)，故 \(\|g_i\|_2^2\ll XL^5\)。这里 \(\sum_{y\le 2X}\tau(y)^2\ll XL^3\) 可用 \(\tau^2\le\tau_4\) 及三次调和求和得到。

在 (1)、(3) 中，固定 \(b\) 后 \(e\) 的范围为单个区间 \(E_b\)。置 \(M_{E_b}(y)=\sum_{e\mid y,\ e\in E_b}\mu(e)\)，由 [005 式 (6)](005-exceptions.md) 在两端取差，
\[
 \sum_{y\le 2X}|M_{E_b}(y)|^2\ll X,\qquad
 \sum_{t\le 2X/b}|M_{E_b}(t)|^2\ll X/b .
\]
后一式因 \(U\ll(X/b)^{1/8}\) 可用同一证明。具体地，005 的 (8) 按 \(r\) 求和与母区间长度无关，取整误差 \(O(U^2)\ll X/b\)。不能把原式中 \(X^{1/16}\) 的适用范围直接换成 \((X/b)^{1/16}\)。由于 \(b>U\)，有 \(M_{E_b}(bt)=M_{E_b}(t)\)。每个 \(y\le2X\) 至多有两枚窗内素因子，且 \(\sum_{B<b\le C,\ b\ {\rm prime}}1/b\ll1\) 由 Chebyshev 界分部求和得到。因此
\[
   \sum_{y\le 2X}|H(y)|^2\ll L^2\sum_b X/b\ll XL^2,\quad
   \|H^0\|_2\le \sum_b\frac{\log b}{b}\|M_{E_b}\|_2\ll \sqrt X L .
                                                                    \tag{5}
\]
在 (3) 中还可直接用 \(H\) 作右列。每个 \(E_b\) 有正幂下端，按 [004 式 (4)](004-progression-and-gram.md) 及其后证明，在两端取差后用 \(\sum_b\log b/b\ll L\) 即给 \(H^0\) 对任意非零平移的分布误差 \(O_\rho(X\exp(-c_\rho\sqrt L))\)。故 (4) 可换为这个误差，(5) 仍成立。

## 3. 短除数中心和完整的左系数

只在 (1)、(2) 中需证明，对每个 \(J_0>0\)
\[
        \sum_{n\in\mathcal N} F_I(n)H^0(A-n)
                 \ll_{J_0} X L^{-J_0}.                              \tag{6}
\]
这里 \(H^0(y)=\sum_{e\le U,\ e\mid y}c_e\)，所需的唯一条件是 \(|c_e|\ll L\)。特别允许 \(e=1\)。给出直接证明，以保留任意 \(\mathcal N\) 及奇数 \(A\)。

对 \(e\) 写 \(g=(A,e),\ r=e/g\)。因 \(p>U\)，\(ap\equiv A\bmod e\) 等价于
\[
 g\mid a,\quad (a/g,r)=1,\quad p\equiv(A/g)\overline{(a/g)}\bmod r .
\]
模 \(r=1\) 时理解为无限制。先删 \(g>X^{1/64}\)，因 \(g\mid A,n\) 且 \(n>0\)，总费用 \(O(X^{1-1/64+o(1)})\)。其余固定 \(a\) 和 \(g\mid(a,A)\)，使用 [Vaughan 给出的 Bombieri–Vinogradov 最大端点形式，第 3 页](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3)，取 \(x=2X/a\gg X^{3/4},\ r\le U/g\)。真素数对数和同样适用，首尾两端任取，舍高次幂只多 \(O(U\sqrt x L^2)\)。误差对 \(r\) 的绝对和为 \(O_H(xL^{-H})\)，任意 \(H>0\)。合计 \(a,g,c_e\) 只多 \(O(L\sum_{a\le D}\tau(a)^2/a)=O(L^5)\) 的对数费用。

剩下单位类主项
\[
 \sum_{\substack{e\le U\\g=(e,A)\le X^{1/64}}}
       \frac{c_e}{\varphi(r)}
       \sum_{\substack{a\in I,\ g\mid a\\(a/g,r)=1}}
                    \frac{M_U(a)}a\,w(a),
\qquad
 w(a)=a\cdot {\rm length}\big((V,\infty)\cap(\mathcal N/a)\big).
\]
长度使用 \(\mathcal N\) 的两个整数端点之间的实区间，左端取首个整数减一，右端取最后一个整数。故 \(w\) 单调且 \(0\le w\le2X\)。由 [052 式 (3)](../052-two-prime-divisor-weights.md) 的调和抵消和分部求和，内和为 \(O_H(X\tau(g)L^{-H}/g)\)。为明确其无条件性，记
\(Q(z,h)=\sum_{v\le z,(v,h)=1}\mu(v)/v\)。对于 \(Z>U\)，有精确式
\[
 \sum_{\substack{U<a\le Z,\ g\mid a\\(a/g,r)=1}}\frac{M_U(a)}a
 =-\mathbf1_{g=1}+
  \frac1g\sum_{s\mid{\rm rad}(g)}\mu(s)
   \sum_{\substack{j\le Z/g\\(j,r)=1}}\frac1j
      Q(\min(U/s,Z/(gj)),gr).
\]
这是先补回 \(a\le U\)，再把非零除数写为 \(sv,\ s\mid{\rm rad}(g),\ (v,g)=1\)。可去掉 \(U/s\)，因为只在 \(Z/(gj)>U/s\gg X^{3/64}\) 时有差，两个和都由 [004 第 2 节](004-progression-and-gram.md) 的一致 Mertens 界控制。去掉后 \(g>1\) 时 \(s\) 和为零，\(g=1\) 时 Möbius 反演恰给 1。最后用
\(\sum_{g\le U}\tau(g)/g\ll L^2,\ \sum_{r\le U}1/\varphi(r)\ll L^2\) 即得 (6)。

## 4. 只用样本本身的端点切分

令 \(m\le L^H\)，\(H>0\) 任取固定值，从 \([X,2X]\) 选取 \(m\) 个不同整数，各自作任意允许的选择。先舍 \(n\le X^{.96}\)，每个 \(A\) 的绝对费用 \(O(X^{.96+o(1)})\)。在余下的 \(n=ap\) 上 \(p>X^{.70}\)，若有这样的素因子则唯一。把这个限制放入右列的 \(\mathcal N_i\)。定义 \(a(n)=n/p\)，无此素数时下列左列置零。按 \(A_i\) 递增排序，在 (1)、(2) 中用
\[
 f_i(n)=(\log p)M_{U_i}(n),\qquad
        \mathbf1_{a(n)\in I_i} f_i(n)
                  \quad\text{为实际左列}.
\]
先不附加 \(I_i\)。在每个 \(i\) 的二进前缀层上，所有不交段 \(D'\) 对应的左列差向量 \(h_{D'}=f_{\max D'}-f_{\min D'-1}\) 满足
\(\sum_{D'}\|h_{D'}\|_2^2\ll XL^2\)。这里 \(f_0=0\)，超过 \(m\) 的下标用 \(f_m\)。对首个前缀用 [005 式 (6)](005-exceptions.md)，其余差用该文式 (7)，因 \(U_i\) 单调且全在 \([\lfloor X^{1/16}\rfloor,2\lfloor X^{1/16}\rfloor]\)。

另将 \(a\) 轴按这 \(m\) 个 \(I_i\) 的左右端点分成至多 \(2m+1\) 个连续单元。每个 \(I_i\) 为两个单元前缀之差，各个前缀在每个二进层至多用一段。记同一层的这些对齐段为 \(C'\)。同时固定 \(i\) 轴和 \(a\) 轴的各一层时，有
\[
    \sum_{D',C'}\|\mathbf1_{a(n)\in C'}h_{D'}\|_2^2\ll XL^2 .       \tag{7}
\]
因为同一层的 \(C'\) 两两不交，可先对它求和。这避免了为每个 \(a\) 窗口付一次完整的变化量。两个前缀的正负号分别处理。

由 (4)、(5) 及对角估计，右列的 Gram 绝对行和在 (1) 中为 \(O(XL^2)\)，在 (2) 中为 \(O(XL^5)\)。对 (7) 中每个固定向量，用 [005 式 (11)](005-exceptions.md) 在所有样本上求右列内积的平方和。由于每个样本在每对层及每个前缀符号至多选用一个 \((D',C')\)，一对层的费用在 (1)、(2) 中分别为 \(O(X^2L^4), O(X^2L^7)\)。在 \(O(\log^2(2m))\) 对层上用二范数三角不等式。计入 (6) 时取 \(J_0>H+2\)，各次先选样本上的最大值，得到
\[
   \sum_i W_{A_i}^2\ll_H X^2L^4\log^4(2m),\qquad
   \sum_i Z_{A_i}^2\ll_H X^2L^7\log^4(2m).
\]

在 (3) 中，无需 (6)，用整列 \(H\)。无需 \(i\) 轴上的分解，只在 \(a\) 轴取层，因为在窗口以外可以统一使用固定的
\(f(n)=(\log p)\mathbf1_{a(n)\ {\rm prime}}\mathbf1_{X^{1/16}<a(n)\le(2X)^{1/4}}\)。
由 Chebyshev 界，
\[
 \|f\|_2^2\ll L^2\sum_{X^{1/16}<a\le(2X)^{1/4},\ a\ {\rm prime}} X/(aL)
     \ll XL .
\]
于是 \(\sum_i (W_{A_i}^{\mathbb P,\rho})^2\ll_{\rho,H}X^2L^3\log^2(2m)\)。

最后在三种情形分别取 \(H=2K+9\)。若例外多于 \(\lfloor L^H\rfloor\) 个，取其中这么多样本便与上述平方和矛盾。代入所有例外给 (1)–(3)。所有阈值也可乘任意固定正常数。结果仍允许每个尺度存在个别例外，且 (2) 不允许左区间 \(I\) 随 \(e\) 同时改变。
