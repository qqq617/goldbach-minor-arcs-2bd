# 频率与两枚 Möbius 除数的大公因子逐偶数抵消

沿用 [211](211-divisor-sampling-in-the-two-poisson-moduli.md) 的平方自由条件及 Dirichlet GRH。令 \(L=\log(2A),\ \ell=\log L\)。对每个 \(B>0\) 可以取常数 \(C_B\)，使 [210 式 (5)](210-an-initial-band-of-nonzero-frequencies-in-every-divisor-box.md) 中
\[
             (|\nu|,dh)>Z_B,\qquad
             Z_B=\exp(C_B\ell^2/\log\ell)                           \tag{1}
\]
的带符号贡献在每个充分大的偶数 \(A\) 上为 \(O_B(AL^{-B})\)。隐常数还可依赖原固定窗口及 \(\lambda,\rho\)。可在各原盒内先合计此部分的频率再取绝对值。这里 \(Z_B=A^{o(1)}\)，保留了原频率两侧约分后的模数下限。

## 对变动互素条件一致的调和估计

设整数 \(V\le A^{C}\)，\(C\) 固定。若 \(H\ge\exp(C_J\ell^2/\log\ell)\)，则对任一子区间 \(I\subset[H,2H]\) 有
\[
             \left|\sum_{\substack{g\in I\\ (g,V)=1}}\frac{\mu(g)}g\right|
                       \ll_{C,J}L^{-J}.                             \tag{2}
\]
为证此式，写 \(M(x)=\sum_{n\le x}\mu(n)\)。RH 给 \(M(x)\ll x^{3/4}\)。用仅支撑在 \(V\) 的素因子所生整数上的常数 1 序列与 \(\mu\) 作 Dirichlet 卷积，恰得 \(\mu(n){\bf1}_{(n,V)=1}\)。因此对 \(0<\eta\le1/4\) 有
\[
 \left|\sum_{\substack{n\le x\\ (n,V)=1}}\mu(n)\right|
 \le \sum_{p\mid r\,\Rightarrow\,p\mid V,\ r\le x}|M(x/r)|
 \ll x^{1-\eta}\prod_{p\mid V}(1-p^{-1+\eta})^{-1}.               \tag{3}
\]
末界的常数对 \(\eta\) 一致。取 \(\eta=(\log\ell)/(2\ell)\)。对 \(p\le L\)，Euler 乘积的对数至多为 \(O(\sqrt\ell\sum_{p\le L}1/p)=O(\sqrt\ell\log\ell)\)。对 \(p>L\)，至多 \(O_C(L/\ell)\) 枚素因子的对数贡献合计 \(O_C(1/\sqrt\ell)\)。故乘积为 \(\exp(o(\ell))\)，而 \(H^{-\eta}\le\exp(-C_J\ell/2)\)。对两个端点相减并对 \(1/g\) 分部求和即得 (2)。[RH 下普通 Mertens 和的界，Halupczok–Suger 导言](https://arxiv.org/pdf/1111.3305#page=2)

## 把共同因子从相位中取出

先只保留 \(l_i/G_i>K,\ G_i=(|\nu|,l_i),\ K=A^{1/2-\lambda}\)，处理全体整数频率。零频率因 \(l_i/G_i=1\) 自动排除。回到无限频率只差 207 的快速衰减尾项，这里所有原指标的模长均不超过 1。记
\[
 g_1=(G_1,d),\quad g_2=(G_2,h),\quad G_i=g_i b_i,\quad
 R_i=g_i b_i t_i,\quad m_i=l_i/R_i .
\]
这里 \(b_i\) 仅记 \(G_i\) 内的标记素因子乘积，原右素数仍记为 \(b\)。由于全部素因子互异，\(g_1g_2=(|\nu|,dh)\)。对 \(G_i\) 的精确指标使用 211 式 (2)，每项系数为 \(\mu(t_1)\mu(t_2)\)。给固定因子指定原槽后，211 式 (1) 把每项写成
\[
 \frac1{g_1g_2 b_1 b_2 t_1 t_2}
               \sum_{m_1x+m_2y=T} W(m_1x/T).                       \tag{4}
\]
外层还有原来的 \(\mu(d)\mu(h)\sigma(e)\log b\)、容斥符号和 \(\mu(k)\)。缩短后的两个硬条件是 \(t_i m_i>K\)，均与 \(g_i\) 无关。

在 \(g_1g_2>Z_B\) 内先取 \(g_1\ge g_2\)。固定另外所有因子及 (4) 的一行。\(g_1\) 属于由 \(d,l_1\) 的原区间、\(g_1g_2>Z_B\)、\(g_1\ge g_2\) 给出的区间。其余关于 \(g_1\) 的约束就是与 \(A\) 及所有其他不同素因子的乘积互素，该辅助整数为 \(A^{O(1)}\)。平方自由性由 \(\mu(g_1)\) 自带。由于 \(\mu(d)=\mu(g_1)\mu(d/g_1)\)，\(g_1\) 的算术权恰为 \(\mu(g_1)/g_1\)。在 \(W\) 中只有 \(-\log l_1\) 依赖 \(g_1\)，其上界和总变差至多为固定对数幂。对 \(g_1\ge\sqrt{Z_B}\) 的每个二进段用 (2)。对 \(g_2>g_1\) 同理，依赖 \(g_2\) 的是 \(-\log l_2\)，分母的 \(be\) 固定。这两次使用的是未加虚移的真实 Möbius 权。

估计其余标签时，\(n'=m_1x\) 与 \(T-n'=m_2y\) 都在正的中央范围内。\(m_1,m_2\) 分别是两整数的除数，剩余原槽的分配总数至多 \(\tau(n')^{C'}\tau(T-n')^{C'}\)。按 \(n'\) 用 Cauchy 及固定阶除数矩，总共 \(O(TL^{O(1)})\)。被取出而未用 (2) 的各因子带 \(1/j\)，包括较小的 \(g_i\)。将标记、分解与端点条件放宽后，每个调和和不超过 \(\sum_{j\le A^{O(1)}}\tau(j)^{C'}/j\ll L^{O(1)}\)。特别是这里无需用 \(A^{o(1)}\) 支付标签。最后 \(\sum_{k\mid A}T\le A\sum_{k\le A}1/k\ll AL\)。在 (2) 预留以上对数精度，即得完整频率的界。

再扣去 \(0<|\nu|\le A^{s/19-\rho}\) 的交集，用 211 末节的低频估计，取所选整数集为 \(g_1g_2>Z_B\)。由此得到 (1) 对 210 实际高频余项的结论。该估计只在同一盒内合计频率后使用 Möbius 抵消。
