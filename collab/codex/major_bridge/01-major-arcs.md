# 从冻结主弧直接得到短除数相关

固定 [2bd154 的原表述](../../../docs/statement.md)。记 \(N\ge2\)，
\[
 P_s=\lfloor N^s\rfloor,\quad U=P_{1/16},\quad X=P_{1/4},
 \quad C=P_{1/2},\quad Q=P_{1/3},\quad
 W=256Q\lfloor\log_2(N+2)\rfloor^2,\quad L=\log(2N).
\]
区间 \(I=(P_{63/64},N-P_{63/64})\cap\mathbb N\) 两端均不取。\(e(t)=\exp(2\pi it)\)。
以下所有主弧 \(\mathfrak M\) 都与 \([0,1]\) 取交，半宽为 \(W/(qN)\)，包含边界，\(q=1\) 时包含 0 和 1 两个中心。记 \(\mathfrak m=[0,1]\setminus\mathfrak M\)。

令 \(\mathcal B=\{P_{111/256}<b\le C:b\text{ 是素数},\,b\nmid N\}\)，
\[
 M_U(x)=\sum_{\substack{d\le U\\d\mid x}}\mu(d),\quad
 H=\sum_{b\in\mathcal B}\frac{\log b}b,\qquad
 R(\alpha)=\sum_{m\in I} M_U(m)e(m\alpha).
\]
\(d\) 总是正整数。\(S_A,S_B\) 用冻结权重。以下是对每个充分大的整数 \(N\) 的书面估计，未使用 GRH。

## 1. 右侧一个 \(L^2\) 估计

在 \([0,1]\) 上有
\[
 \boxed{\quad\|\mathbf1_{\mathfrak M}S_B+H R\|_2
        \ll N^{19/48} L^3. \quad}                                      \tag{1}
\]
因而可用任一系数列 \(f:I\to\mathbb C\) 测试，得到
\[
 \left|\int_{\mathfrak M} S_f S_B e(-N\alpha)\,d\alpha
       +H\sum_{m\in I} f(m)M_U(N-m)\right|
 \ll N^{19/48}L^3\left(\sum_{m\in I}|f(m)|^2\right)^{1/2}.              \tag{2}
\]
这里 \(S_f=\sum_{m\in I} f(m)e(m\alpha)\)。证明 (2) 只用 Cauchy、Parseval 及 \(N-I=I\)。在 (1) 左边，\(H R\) 取整个周期。两式都允许把每个 \(\log b\) 同时改成任意模长不超过 \(L\) 的复数，包括取零。

**右侧展开。** 若 \(m\in I,\ b\in\mathcal B,\ b\mid m\)，则
\[
 N^{31/64}<m/b<N^{145/256}.
\]
因此 \(P_{1/3}<m/b\le P_{2/3}\)，\(m/b>1\)。素数的其余两条截断也自动满足。对每个这样的 \(m/b\) 用完整的 Möbius 除数和为零，令
\[
 D_u(\alpha)=\sum_{\substack{m\in I\\u\mid m}}e(m\alpha).
\]
则严格有
\[
 S_B=-\sum_{b\in\mathcal B}\log b\sum_{d\le U}\mu(d) D_{bd},
 \qquad R=\sum_{d\le U}\mu(d)D_d .                                    \tag{3}
\]
这一步与[归档的 windowWave_middle_eq](../../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L2335)一致。

**主弧内。** 写 \(\alpha=a/q+\beta,\ (a,q)=1,\ 1\le q\le Q,\ 0\le a\le q,\ |\beta|\le W/(qN)\)。对于 \(u\le CU\)，充分大时
\[
 |u\beta|\le \frac{CUW}{qN}\le \frac1{2q},
\]
因为 \(9/16+1/3=43/48<1\)。\(b>Q\) 为素数，故 \(q\mid bd\) 等价于 \(q\mid d\)。

若 \(q\mid d\)，两个 \(D\) 可同时移去 \(a/q\)。对任一 \(u\ge1\) 及 \(|u\beta|\le1/2\)，有
\[
 D_u(\beta)=u^{-1}D_1(\beta)+O(1).
\]
一个直接证法是把每个 \(uj\in I\) 替换为 \(uj+1,\ldots,uj+u\) 的平均。新、旧两端与 \(I\) 相差共至多 \(2u\) 项，除以 \(u\) 后为 \(O(1)\)。新和等于 \(D_u(\beta)\) 乘 \(u^{-1}\sum_{k=1}^u e(k\beta)=1+O(u|\beta|)\)。若 \(\beta\ne0\)，几何级数给 \(|D_u(\beta)|\ll1/(u|\beta|)\)，若 \(\beta=0\) 则平均因子等于 1。空窗口也适用。于是 \(|D_{bd}(\alpha)-b^{-1}D_d(\alpha)|\ll1\)。这部分合计 \(\ll CU L\)。

若 \(q\nmid d\)，记 \(\|x\|_{\mathbb R/\mathbb Z}=\min_{j\in\mathbb Z}|x-j|\)，对 \(u=d,bd\) 都有
\[
 |D_u(\alpha)|\ll\|u\alpha\|_{\mathbb R/\mathbb Z}^{-1}
 \le 2\|ua/q\|_{\mathbb R/\mathbb Z}^{-1}.
\]
不同的 \((b,d)\) 给出互异的 \(bd\)，因为 \(b\) 是这个数唯一超过 \(U\) 的素因子。放宽至全部 \(u\le CU,\ q\nmid u\)。每个连续 \(q\) 项的余数 \(ua\bmod q\) 是排列，非零余数的倒距离之和 \(\ll q\log(2q)\)。故
\[
 \sum_{b,d:\ q\nmid d}\log b\,|D_{bd}(\alpha)|
     \ll (CU+q)L^2,\qquad
 H\sum_{d\le U:\ q\nmid d}|D_d(\alpha)|\ll U q L^2
\]
（后一式对复权用 \(|H|\ll L^2\)）。\(q=1\) 时这两个和为空。由于 \(q\le C\)，可得一致上界
\[
 \sup_{\alpha\in\mathfrak M}|S_B(\alpha)+H R(\alpha)|\ll CU L^2 .
\]
按分母求区间长度的和得 \(|\mathfrak M|\le 4QW/N\)，无需弧互不相交。主弧内的 \(L^2\) 范数因而为 \(O(N^{9/16-1/6}L^3)\)。

**主弧外。** 对 \(1\le d\le U\)，若 \(\|d\alpha\|_{\mathbb R/\mathbb Z}\le W/N\)，取最近整数 \(j\in[0,d]\)，将 \(j/d\) 约分为 \(a/q\)。\(q\le d\le Q\)，且 \(|\alpha-a/q|\le W/(dN)\le W/(qN)\)，包括 \(j=0,d\)。故在 \(\mathfrak m\) 上必有严格反向不等式。利用整数倍映射保持圆上的测度，
\[
 \int_{\mathfrak m}|D_d|^2\ll
 \int_0^1\mathbf1_{\|x\|_{\mathbb R/\mathbb Z}> W/N}
          \|x\|_{\mathbb R/\mathbb Z}^{-2}\,dx\ll N/W.
\]
所以 \(\|\mathbf1_{\mathfrak m} HR\|_2\ll L^2 U\sqrt{N/W}
 \ll N^{1/16+1/3} L^2\)。两部分指数均为 \(19/48\)，得到 (1)。

## 2. 精确的全周期与主弧扣除

冻结左权在 \(I\) 内为
\[
 A_N(m)=-\sum_{\substack{a\mid m\\ U<a\le X,\ v=m/a>U}}M_U(a)\Lambda(v)
\]
（\(v\le N\) 由 \(m<N\) 保证）。有 \(|A_N(m)|\le L\tau(m)^2\)，故 \(\|S_A\|_2\ll\sqrt N L^{17/2}\)。这里用 \(\tau(m)^4\le d_{16}(m)\) 及 \(\sum_{m\le N}d_{16}(m)\ll NL^{15}\)。结合同一 \(I\) 上的 (3) 和正交性，令
\[
 \begin{split}
 \mathcal T_N&=\sum_{\substack{av+bc=N,\ av\in I\\U<a\le X,\ v>U,\ b\in\mathcal B,\ c\ge1}}
             M_U(a)\Lambda(v)(\log b)M_U(c),\\
 \mathcal C_N&=\sum_{\substack{av\in I\\ U<a\le X,\ v>U}}
             M_U(a)\Lambda(v) M_U(N-av).
 \end{split}
\]
两处翻号相消。全周期积分严格等于 \(\mathcal T_N\)，这是 [a19f 的 aggregate original](../moments/A19ExactSplit.lean)。由 (2) 得
\[
 \boxed{\quad \int_{\mathfrak m}S_A S_B e(-N\alpha)\,d\alpha
 =\mathcal T_N-H\mathcal C_N+O(N^{43/48}L^{12}).\quad}                 \tag{4}
\]
\(43/48<9/10\)，故右端误差亦为 \(O(N^{9/10})\)。这一整段只用有限傅里叶和、整除关系和初等估计，没有用素数分布或 Möbius 和的消去。

[下一篇](02-short-centre.md)逐点消去 \(\mathcal C_N\)。剩下的 \(\mathcal T_N=o(N)\) 对每个充分大的偶数仍需证明。
