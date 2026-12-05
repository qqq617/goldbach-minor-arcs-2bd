# 每个原偶数上只须保留局部奇特征数接近一半的配对

用 [201 式 (1)、(3)](201-local-character-signs-in-the-original-large-conductor-sum.md) 的全部假设和归一化。写
\[
 s(q)=\#\mathcal P(q,A),\qquad
 h(q,\boldsymbol\epsilon)=\#\{p\in\mathcal P(q,A):\epsilon_p=-1\}.
\]
对任意固定 \(J>0\)，存在常数 \(C_J\)，使得在 199 式 (2) 的大导子和中只须保留
\[
 \boxed{\displaystyle
 |s(q)-\ell|\le C_J\sqrt{\ell\log\ell},\qquad
 |h(q,\boldsymbol\epsilon)-s(q)/2|\le C_J\sqrt{\ell\log\ell}.}     \tag{1}
\]
对每个原偶数 \(A\)，被删类别在各自求和后再取绝对值，合计 \(\ll_J N\ell^{-J}\)。另有一个容许逐模任选类别的版本。任取 \(0\le\gamma<\log 2\)，每模填入至多 \(L^\gamma\) 个局部符号模式组成名单 \(\mathcal L_q\)，则存在 \(\delta_\gamma>0\) 使
\[
 \sum_{q\in\mathcal G}\sum_{\boldsymbol\epsilon\in\mathcal L_q}
        |S_{q,\boldsymbol\epsilon}|\ll_{\gamma,J,K,W,\lambda}
                                    NL^{-\delta_\gamma}.            \tag{2}
\]
名单可依赖真实系数，包含每一模式下所有满足 199 导子条件的配对。

## 模数的权重与素数幂的数量

由 201，只须估计非负测度 \(b_q\varphi(q)\pi_{q,A}\) 下的相应质量，再乘以 \(|R_A(A)|\ll N\ell^{C_0}\)。模数的质量 \(b_q\varphi(q)\ll 1/N\)。对 \(1/2\le z\le2\)，有一致的估计
\[
 \frac1N\sum_{q<2N} z^{s(q)}
                  \ll \ell^{C_1}\exp((z-1)\ell).                  \tag{3}
\]
为证此式，置 \(f(q)=z^{s(q)}\)。在 \(p\mid2A\) 处 \(f(p^a)=1\)，其余处 \(f(p^a)=z\)（\(a\ge1\)）。对 \(x=2N\)，正项 Euler 积给
\[
 \sum_{n\le x}f(n)/n
    \ll (\log x)^z\exp\!\left(O\!\left(\sum_{p\mid2A}1/p\right)\right)
    \ll L^z\ell^{O(1)} .
\]
这里对 \(p\le L^2\) 用素数倒数和，对 \(p>L^2,\ p\mid2A\) 用素因子数 \(\ll L\)。展开 \(\log n=\sum_{p^a\parallel n}a\log p\)，再用 \(\sum_{p^a\le t}af(p^a)\log p\ll t\)，得 \(\sum_{n\le x} f(n)\log n\ll x\sum_{m\le x} f(m)/m\)。在 \(n>\sqrt x\) 除以 \((\log x)/2\)。较小的 \(n\) 用 \(f(n)\le\tau(n)\) 合计。这证明 (3)，常数对 \(A,z\) 一致。

在 (3) 取 \(z=e^u\)，对 \(|u|\le1/2\) 使用 \(e^u-1-u\le u^2\)。对 \(v=C_J\sqrt{\ell\log\ell}\)，分别取 \(u=\pm v/(2\ell)\)，可见 \(|s(q)-\ell|>v\) 的模数质量至多 \(O(\ell^{C_1}e^{-v^2/(4\ell)})\)。增大 \(C_J\) 即可支付第一项删减。

## 局部符号的分布

由 201 式 (3)，单个模式的概率满足
\[
 \pi_{q,A}(\boldsymbol\epsilon)\le
 2^{-s(q)}\prod_{p\in\mathcal P(q,A)}(1+1/(p-1))
                   \ll 2^{-s(q)}\ell^{C_2}.                        \tag{4}
\]
最后一个乘积对 \(q<2N\) 一致有界于固定的 \(\ell\) 幂，证明同上段对 \(2A\) 的素数倒数估计。均匀的 \(s\) 枚符号中，奇符号数离 \(s/2\) 超过 \(v\) 的比例至多 \(2e^{-2v^2/s}\)。这是由 \((\cosh(u/2))^s\le e^{su^2/8}\) 得到的指数矩界。在第一项保留的 \(s\le 2\ell\) 上，乘回 (4) 及 \(N\ell^{C_0}\)，再用 \(\sum b_q\varphi(q)=1\)，即得 (1)。

为证 (2)，在 \(\gamma/\log 2<c<1\) 内选 \(c\)。对 \(s(q)<c\ell\)，在 (3) 取 \(z=c\)（若 \(c<1/2\) 则预先选 \(c>1/2\)），其模数质量为
\[
 \ll \ell^{O(1)}L^{-(1-c+c\log c)}.
\]
对其余模数，由 (4) 整张名单质量至多 \(\ell^{C_2}L^{\gamma-c\log2}\)。两项均有固定负对数幂，乘回 \(R_A(A)\) 的上界并略减节省指数，即证 (2)。

这些估计也给出局部符号能够带来的抵消上限。由 201 式 (1) 及 \(\pi_{q,A}\ge0\)，对每个固定 \(D\)，
\[
 \sum_{q\in\mathcal G}\sum_{\boldsymbol\epsilon}|S_{q,\boldsymbol\epsilon}|
   = |R_A(A)|\sum_{q\in\mathcal G} b_q\varphi(q)+O_D(NL^{-D}).
                                                                    \tag{5}
\]
同一式右边也等于 \(\big|\sum_{q,\boldsymbol\epsilon}S_{q,\boldsymbol\epsilon}\big|+O_D(NL^{-D})\)。因此即使允许所有模数及局部模式之间保留符号，在这个分组层次上也只能改变 \(O_D(NL^{-D})\)。199 给出 (5) 中的总权重趋于 1。每个例外 \(A\) 上仍需估计 \(R_A(A)\) 本身。
