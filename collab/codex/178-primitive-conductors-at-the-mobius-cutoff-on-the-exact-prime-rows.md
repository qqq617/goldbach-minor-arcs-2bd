# 精确素数行只需临近 Möbius 截断的本原特征

固定每个充分大的偶数 \(A\)、任意 \(K>0\)，保留 052 的 Dirichlet GRH 和 [177](177-the-exact-prime-ratios-and-a-double-zero-height-window.md) 的 \(L,U,B,C,f,T,Q_0=\sqrt A/L^E\)。取 \(\ell=\log L,\ Y=\exp(c_K\ell^2/\log\ell)\)，其中 \(c_K\) 足够大。设
\[
 {\cal B}=\{b:\ b\text{ 为素数},\ B<b\le C,\ b>Q_0/U,\ b\nmid A\},\qquad
 M_\varphi(z;t)=\sum_{\substack{h\le z\\(h,t)=1}}\frac{\mu(h)}{\varphi(h)} .
\]
对每个 \(n\) 和与 \(A\) 互素的平方自由正整数 \(q\)，定义
\[
 {\cal K}_q(n)=\frac1{\varphi(q)}
             \sum_{\chi\bmod q}^{\rm primitive}\overline{\chi(A)}\chi(n),
 \qquad {\cal K}_1(n)=1 .
\]
有如下逐偶数规约，符号对应 176 中的 \(S_V\)：
\[
\begin{split}
 S_V={}&
 \sum_{b\in{\cal B}}\log b\sum_{0<n<A} f(n)
 \sum_{\substack{g\mid(A,n),\ g\le Y\\d\ge1,\ (d,A)=1\\U/Y<gd\le U\\
                   g,d\ {\rm squarefree}}}
   \mu(g)\mu(d)\,
   M_\varphi\!\left(\frac{U}{gd};A n d\right)\,{\cal K}_{bd}(n)
       +O_K(AL^{-K}).                                                \tag{1}
\end{split}
\]
这里 \(b>U\)，故 \(bd\) 平方自由。每个留下的短导子和合成导子分别满足
\[
 U/Y^2<d\le U,\qquad Q_0/Y^2<bd\le CU\le A^{9/16}.
\]
特别地，所有 \(d\le U\exp(-2c_K\ell^2/\log\ell)\) 的方向都可消去。\(h\) 的实际上限小于 \(Y\)。本规约在大素数 \(b\) 的整个剩余窗口上使用 Möbius 符号，包含原来的高模数行。

## 先在每个保留的素数上补全短除数

从 177 的精确素数行出发，按该文 (2) 删去 \(b\le Q_0/U\) 的整组。余下每个 \(b\) 使用完整的 \(e\le U\)，使其 Möbius 和只有一个上端点。若 \(b\mid A,\ b\mid A-n\)，则 \(b\mid n\)。这些 \(b\) 的个数为 \(O(1)\)，代价至多 \(A^{1+o(1)}/B\)。恢复 \(0<n<A\) 及硬素数窗的误差已由 177 控制。

对 \(p\nmid A\) 置
\[
 k_p(n)=\mathbf1_{p\mid A-n}-\frac{\mathbf1_{p\nmid n}}{p-1}.
\]
由模素数的特征正交性，对于平方自由 \((q,A)=1\) 有 \(\prod_{p\mid q}k_p(n)={\cal K}_q(n)\)。在 \(q\) 的每个素因子上选择非主特征，恰好给出所有模 \(q\) 的本原特征。此式也覆盖 \((n,q)>1\) 的零值。

可将保留的 \(\mathbf1_{b\mid A-n}\) 换为 \(k_b(n)\)。事实上完整的 \(\sum_{0<n<A}f(n)T(A-n)\) 由展开 \(e\le U\) 和 052 (2) 任意对数小。乘上 \(\sum_b(\log b)/(b-1)\ll L^2\) 仍符合精度。删去 \(b\mid n\) 时总代价至多
\(\sum_{b>B}(\log b)/(b-1)\,(A/b)\, A^{o(1)}\ll A^{1+o(1)}/B\)，其中只取 \(b\le C\)。这一步的误差允许对每个素数分别取绝对值。以下还用到逐整数上界 \(\sum_{b\in\mathcal B}(\log b)|k_b(n)|\ll L^2\)。

## 短除数的精确分解

写 \(m=A-n>0\)。\(e\) 平方自由时，\(g=(e,A)\) 必须整除 \(n\)。对 \(e/g\) 的每个素因子使用
\(\mathbf1_{p\mid m}=k_p(n)+\mathbf1_{p\nmid n}/(p-1)\)。令 \(d\) 收集选了第一项的素因子，\(h\) 收集选了第二项的素因子。合计 \(e=gdh\) 给出逐整数恒等式
\[
 -T(m)=\sum_{\substack{g\mid(A,n)\\g\le U}}\mu(g)
     \sum_{\substack{d\le U/g\\(d,A)=1\\d\ {\rm squarefree}}}
       \mu(d){\cal K}_d(n) M_\varphi(U/(gd);A n d).                 \tag{2}
\]
禁用的素因子包括 \(A,n,d\) 的全部素因子。\(g\mid A\) 已保证 \((h,g)=1\)。对绝对质量，逐素数取 \(|k_p(n)|\le\mathbf1_{p\mid m}+1/(p-1)\)，展开即得
\[
 \sum_{\substack{d\le U\\(d,A)=1\\d\ {\rm squarefree}}}|{\cal K}_d(n)|
 \le\sum_{v\mid m}\sum_{w\le U}\frac1{\varphi(w)}
 \ll \tau(m)L .                                                      \tag{3}
\]
最后的调和估计可由 \(w/\varphi(w)=\sum_{a\mid w}\mu^2(a)/\varphi(a)\) 求和得到。这样在 \(d\) 上取绝对值只损失一个除数权。

## 带互素条件的倒数和

对 \(1\le t\le A^3\)、\(1\le z\le A\)，普通 RH 给
\[
 |M_\varphi(z;t)|\ll L^{o(1)}
              \left(z^{-1/8}+z^{-(\log\ell)/(4\ell)}\right).                 \tag{4}
\]
为证此式，将 \(\mu(h)\mathbf1_{(h,t)=1}/\varphi(h)\) 写作序列 \(\mu(k)/k\) 与乘法系数 \(c_t(v)\) 的 Dirichlet 卷积。将各个 Euler 因子除以 \(1-p^{-1-s}\) 得，对 \(a\ge1\) 有
\[
 c_t(p^a)=
 \begin{cases}p^{-a},&p\mid t,\\
             -1/((p-1)p^a),&p\nmid t .
 \end{cases}
\]
置 \(\sigma=(\log\ell)/(2\ell)\)。对 \(p\nmid t\) 的绝对值 Euler 积在此一致有界。对 \(p\mid t\) 的因子，
\[
 \prod_{p\mid t}(1-p^{-1+\sigma})^{-1}\le \exp(O(\sqrt\ell\log\ell))=L^{o(1)}.
\]
对 \(p\le L\) 使用 \(p^\sigma\le\sqrt\ell\) 及 \(\sum_{p\le L}1/p=O(\log\ell)\)，对个别小素数直接估计。更大的素因子至多 \(O(L/\ell)\) 个，每个 \(p^{-1+\sigma}\le\sqrt\ell/L\)。因此 \(\sum_v |c_t(v)|v^\sigma\le L^{o(1)}\)。[046 的互素 Euler 积估计](046-cancellation-of-the-prime-centres.md)

普通 RH 下 \(\sum_{k\le x}\mu(k)\ll x^{3/4}\)，分部求和及 \(1/\zeta(1+s)\) 在 \(s=0\) 的零点给 \(\sum_{k\le x}\mu(k)/k\ll x^{-1/4}\)。在卷积中对 \(v\le\sqrt z\) 使用此界，对 \(v>\sqrt z\) 使用内和的一致有界性和 \(\sum|c_t(v)|v^\sigma\) 的上界，即得 (4)。当 \(z\ge Y\) 时，取 \(c_K\) 足够大，可使 (4) 小于任何预先指定的 \(L^{-H_0}\)。[Soundararajan 关于 Möbius 部分和的式 (1)](https://arxiv.org/pdf/0705.0723#page=1)

## 删除低导子并控制公因子

在 (2) 中凡 \(gd\le U/Y\)，应用 (4) 及 (3)。删掉这些 \((g,d)\) 的绝对误差，在固定 \(n\) 下至多 \(L^{1-H_0}\tau(n)\tau(m)\) 乘常数。再乘 \(|f(n)|\le L\tau(n)\) 和各 \(b\) 的绝对权之和，通过固定阶除数矩及 Cauchy，合计为 \(O_K(AL^{-K})\)。这里对 \(g,d,n,b\) 均可在这一误差估计中取绝对值，\(h\) 和每个 \(d\) 的本原特征先保留符号合计。

若 \(g>Y\)，则 \(n\) 含有 \(A\) 的一个 \(>Y\) 的因子。这样的 \(n<A\) 的数量至多
\[
 A\sum_{\substack{g\mid A\\g>Y}}\frac1g
 \le A Y^{-\sigma}\prod_{p\mid A}(1-p^{-1+\sigma})^{-1}
 \ll A L^{-c_K/2+o(1)} .
\]
具体行上用 \(|M_\varphi|\ll L\)、(3)、\(\sum_{g\mid(A,n)}1\le\tau(n)\)。包括 \(f\) 和右素数权后的包络为 \(O(L^5\tau(n)^2\tau(m))\)，其平方和是 \(A L^{O(1)}\)。Cauchy 在上述稀疏集合上求和，增大 \(c_K\) 即可支付误差。剩下的 \(g\le Y,\ gd>U/Y\) 给出 (1)，其中 \({\cal K}_b{\cal K}_d={\cal K}_{bd}\)。由 176、177 的符号，\(S_V\) 对应的是 \(-T(m)\)，同一结论适用于 \(S_\Phi\)。

(1) 要求同一个 \(A\) 下这些大导子的本原特征与 \(f(n)\) 的带符号总相关为 \(o(A)\)。现有推导只在 \(U/(gd)\ge Y\) 时从 (4) 得到任意对数节省。在 \(U/2<gd\le U\) 的整段中 \(M_\varphi(U/(gd);A n d)=1\)，因此还需要使用 \(f(n)\) 与 \({\cal K}_{bd}(n)\) 或不同导子之间的抵消。

[复算脚本](check_176_178.py) 对 2,260 组 \(A,n,U\) 用有理数核对了 (2)，另核对了 2,616 个 \(k_b{\cal K}_d\) 与本原特征正交公式的乘积，以及 780 个 (4) 所用的精确卷积系数。
