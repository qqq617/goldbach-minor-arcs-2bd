# 平方根端点的完整短窗与两侧余因子的素因子数

研究台子引理 a19f 对每个 \(n=av\) 取真实整除条件 \(b\mid A-n\)，即第 258 篇的原方程 \(av+bc=A\)。在最靠近 \(\sqrt A\) 的一个短窗内可以同时合计全部 \(a,c\)。放宽右素数窗以后，仍可用两侧余因子的素因子数辨认出总贡献为 \(o(A)\) 的部分。对整个子引理，式 (11) 又把两份锐截断同时换成高度 \((\log(2A))^2\) 的 Mellin 积分，总绝对误差为 \(O(A/(\log(2A))^{1/25})\)。以下各界无条件，对每个充分大的偶数 \(A\) 成立。[研究台 a19f 正式声明](https://www.movan.tech/goldbach/api/task?lemma=L-goldbach-cut-a19faddad0588bddb9af2f0e) · [258 的原权重和端点](258-summing-rough-cofactor-and-prime-windows.md) · [冻结命题](../../docs/statement.md)

设 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ C_A=\lfloor\sqrt A\rfloor\)。保留 \(U<a\le X,\ v>U,\ av\in I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\) 及真素数 \(b\nmid A,\ \lfloor A^{111/256}\rfloor<b\le C_A\)。取 \(c=(A-av)/b\) 为正整数。写 \(M_U(m)=\sum_{d\mid m,\,d\le U}\mu(d)\)。用 \(\mathcal M(E)\) 表示满足 \(E\) 的原行的以下非负质量
\[
 \sum_{av+bc=A}^{E}|M_U(a)M_U(c)|\,\Lambda(v)\log b .
\]
两边均先合计同一整数的短除数。设
\[
 d_0=\tfrac12\left(1-\frac{1+\log\log2}{\log2}\right),\quad
 \kappa=\rho=z=1/2000,\quad K=\lfloor\rho\ell\rfloor,\quad
 \mathcal P=(\exp(L^\kappa),\exp(L^{1-\kappa})]\cap\mathbb P .
\]
记 \(\omega_{\mathcal P}(m)=\#\{p\in\mathcal P:p\mid m\}\)，只计不同素数。约定 \(P^-(1)=+\infty\)。

## 三个逐偶数估计

1. 对与原窗口相交的 \(B<b\le B(1+\Delta)\)，若 \(L^{-2}\le\Delta\le1\)，则
   \[
   \mathcal M(B<b\le B(1+\Delta))
      \ll A\Delta L^{1-2d_0}\ell^{O(1)} .                         \tag{1}
   \]
   特别地，\(C_A(1-L^{-15/16})<b\le C_A\) 的**全部原行**合计为 \(O(A L^{-1/50})\)。

2. 令 \(\mathcal E=\{m:\omega_{\mathcal P}(m)\le K,\ P^-(m)\le\exp(L^{1/64})\}\)。在 \(a,b\) 的**整个原范围**上有
   \[
          \mathcal M(a\in\mathcal E\ \text{或}\ c\in\mathcal E)
                       \ll A L^{-1/64}.                             \tag{2}
   \]
   第 181 篇使用了一个不得含任何素因子的区间。这里容许其中有增长到 \(K\) 的不同素因子，并保留 \(\exp(L^{1-\kappa})\) 以上的全部素因子。[181 式 (1)](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md)

3. 对任意右素数二进窗口，保留全部 \(a\)，有
   \[
     \mathcal M\big(B<b\le2B,\ 
        \min(\omega_{\mathcal P}(a),\omega_{\mathcal P}(c))\le K\big)
                   \ll A L^{-1/30}.                                 \tag{3}
   \]
   因此 \(C_A\exp(-L^{1/60})<b\le C_A\) 内同一集合的总质量为 \(O(A L^{-1/60})\)。这段内的剩余行在 \(a,c\) 上各有至少 \(K+1\) 枚区间 \(\mathcal P\) 内的不同素因子。下文式 (10) 保留这些行真实的符号。

## 两枚素数的上界与未加限制的一侧

高次素数幂 \(v\) 对整个原和的绝对贡献为 \(O(A^{3/4+o(1)})\)。\(a\le A^{1/4}\)，可能的高次幂至多 \(O(\sqrt A L)\) 个，每个 \(av\) 的其余除数标签为 \(A^{o(1)}\)。以下可取 \(v\) 为真素数。固定 \(a,c\)，置 \(h=(a,c)\mid A\)。正整数解中 \(b\) 的步长为 \(a/h\)，\(v\) 的步长的绝对值为 \(c/h\)。对不整除 \(2Aac\) 的筛素数，两线性式各禁一个不同的类。区间 \(B<b\le B(1+\Delta)\) 的参数长度至多 \(1+B\Delta h/a\)，其尺度 \(B\Delta h/a\gg A^{.17}\)。在全范围可用长度 \(1+Ah/(ac)\)，其尺度亦大于 \(A^{.17}\)。两真素数都超过 \(A^{.1}\)。双素数上界筛给
\[
 \sum_{v,b}\log v\log b\ll \ell^{O(1)}
 \begin{cases}
 B\Delta h/a & (B<b\le B(1+\Delta)),\\
 Ah/(ac)&(\text{整个原窗}).
 \end{cases}                                                        \tag{4}
\]
例如在第 053 篇的剩余类大筛中取筛水平 \(A^{.02}\)，分子中的水平平方小于上述长度，分母 \(\gg L^2\ell^{-O(1)}\)。坏素数的 Euler 因子由 \(2Aac\le 2A^3\) 统一控制。[053 的双素数筛](053-prime-pair-sieve-on-completed-boxes.md)

可只留 \(h\le W=\exp(C_J\ell^2)\)。确实 \(h\mid(A,av)\)，而 \(\sum_{h\mid A,\,h>W}1/h\ll W^{-1/\ell}\ell^{O(1)}\)。原权在 \(n=av\) 处有 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 的包络，其平方和 \(\ll A L^{O(1)}\)。由 Cauchy，选 \(C_J\) 足够大即得全窗 \(O_J(A L^{-J})\) 尾项。以下使用三条已有的一阶矩，\(j\) 任意固定且非负，\(C=A/B\)。对于相交的窗口，\(A^{1/2}\le C\ll A^{1-111/256}\)，有
\[
\begin{aligned}
 \sum_{h\mid A}\tau(h)^j\sum_{\substack{U<a\le X\\h\mid a}}\frac{|M_U(a)|}{a}
     &\ll_j L^{1-d_0}\ell^{O_j(1)},\\
 \sum_{\substack{c\le C\\h\mid c}} |M_U(c)|
     &\ll (C/h)\tau(h)L^{-d_0}\ell^{O(1)}\qquad(h\le W,\ h\mid A),\\
 \sum_{\substack{A^{.48}\le c\le A\\h\mid c}}\frac{|M_U(c)|}{c}
     &\ll h^{-1}\tau(h)L^{1-d_0}\ell^{O(1)}\qquad(h\le W,\ h\mid A).
\end{aligned}                                                       \tag{5}
\]
第一式适用于 \(a/U\) 接近 1 的部分。第三式由指定倍数的逐二进界求和，原中央开区间给 \(c>A^{.48}\)。这些估计使用截断 Möbius 和的二阶矩及其非零支撑。[083 式 (4)](083-original-corner-with-a-rough-free-quotient.md) · [258 式 (6)](258-summing-rough-cofactor-and-prime-windows.md) · [181 式 (5)](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md) · [de la Bretèche、Dress、Tenenbaum 式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1) · [Granville、Koukoulopoulos、Maynard 式 (1.4)](https://dms.umontreal.ca/~koukoulo/documents/publications/sieveweights.pdf#page=4) · [Ford 定理 1](https://arxiv.org/abs/1901.02548)

按精确的 \(h\) 使用 (4)，随后在非负和内放宽为 \(h\mid a,c\)。代入 (5) 的第二、第一式，\(B C=A\)，得到 (1)。例中 \(2d_0-1/16>1/50\)，可吸收 \(\ell^{O(1)}\)。

## 带素因子计数的初等均值

令 \(f(m)=z^{\omega_{\mathcal P}(m)}\)，\(F(m)=\tau(m)f(m)\)，\(E_0=2\kappa+z\)。对 \(H=f,F\)，分别令 \(j=1,2\)。对 \(x\le 2A\) 及 \(A^{.04}\le x\le 2A\) 分别有
\[
 \sum_{m\le x}\frac{H(m)}m\ll L^{jE_0},\qquad
 \sum_{m\le x} H(m)\ll x L^{-1+jE_0}.                             \tag{6}
\]
第一式用 Euler 乘积。Mertens 公式给 \(\sum_{p\le2A}f(p)/p\le E_0\log L+O(1)\)，因为区间外的两段各占至多 \(\kappa\log L+O(1)\)。高次幂总误差有界。对第二式，按 \(p^\nu\parallel n\) 展开 \(\log n\)，以非负性放宽互素条件。由 Chebyshev 估计及 \(H(p^\nu)\le\nu+1\) 得
\[
 \sum_{n\le x} H(n)\log n
 \le\sum_{m\le x}H(m)
       \sum_{p^\nu\le x/m}(\nu+1)\nu\log p
 \ll x\sum_{m\le x}H(m)/m .
\]
\(n>\sqrt x\) 时 \(\log n\gg L\)，其余用 \(\sum_{n\le\sqrt x}\tau(n)\ll\sqrt x\log(2x)\)。这也给出任意上述幂长尺度上的二进调和界。乘以一个整数不会增大 \(f\)，且 \(F(hm)\le\tau(h)F(m)\)。

在 \(\omega_{\mathcal P}(m)\le K\) 时，\(|M_U(m)|\le z^{-K}F(m)\)。令 \(\gamma=2E_0+\rho\log(1/z)\)。式 (6) 给
\[
\begin{aligned}
 \sum_{\substack{m\le A,\ h\mid m\\\omega_{\mathcal P}(m)\le K}}
             \frac{|M_U(m)|}m &\ll \frac{\tau(h)}h L^\gamma,\\
 \sum_{\substack{m\le C,\ h\mid m\\\omega_{\mathcal P}(m)\le K}}
             |M_U(m)| &\ll \frac{C\tau(h)}h L^{-1+\gamma}
                          \qquad(h\le W).
\end{aligned}                                                       \tag{7}
\]
当 \(a\) 的素因子数受限时，对 (4) 第一行取 \(\Delta=1\)，再用 (7) 第一式和 (5) 第二式。\(h\) 求和只损 \(\sum_{h\mid A}\tau(h)^2/h\ll\ell^{O(1)}\)。当 \(c\) 的素因子数受限时，用 (7) 第二式及 (5) 第一式。两种情形各得 \(A L^{-d_0+\gamma}\ell^{O(1)}\)。\(\gamma=0.00680045\ldots\)，\(d_0-\gamma>1/30\)，即得 (3)。端点带可用 \(O(L^{1/60})\) 个二进窗覆盖。

## 有一个较小素因子时合计完整区间

对 \(m\in\mathcal E\)，选择一枚 \(q\mid m,\ q\le P_0=\exp(L^{1/64})\)，写 \(m=q^\nu t,\ q\nmid t\)。即使 \(\nu>1\)，也严格有
\[
 M_U(m)=\sum_{\substack{d\mid t\\ d\le U<q d}}\mu(d).             \tag{8}
\]
这是 \(\mu(qd)=-\mu(d)\) 与 \(\mu(q^2d)=0\) 的直接配对。故只有 \(U/P_0<d\le U\)。写 \(t=dw\)，则每个 \(d,w\) 至多有 \(K\) 个区间内的不同素因子，\(1\le z^{-2K} f(d)f(w)\)。这个不等式容许 \(d,w\) 有公共素因子。

给定 \(h\mid m,\ h\mid A,\ h\le W\)，可分 \(h=h_1h_2h_3\)，其中 \(h_1\mid q^\nu,\ h_2\mid d,\ h_3\mid w\)。依次取 \(h_1=(h,q^\nu)\)、\(h_2=(h/h_1,d)\) 即可。放宽至所有分法，共有 \(\tau_3(h)\) 种。对每种分法有
\[
\begin{aligned}
 \sum_{\substack{q\le P_0,\ \nu\ge1\\q\ {\rm prime},\ h_1\mid q^\nu}}q^{-\nu}
        &\ll \ell/h_1,\\
 \sum_{\substack{U/P_0<d\le U\\h_2\mid d}}\frac{f(d)}{d}
        &\ll h_2^{-1} L^{-1+E_0+1/64},\\
 \sum_{\substack{w\le A\\h_3\mid w}}\frac{f(w)}w
        &\ll h_3^{-1} L^{E_0}.
\end{aligned}
\]
第一式在 \(h_1>1\) 时至多出现一个素数，\(h_1=1\) 时用 Mertens。第二式写 \(d=h_2d'\)，所需区间有 \(O(1+\log P_0)\) 个二进尺度，且 \(U/(h_2P_0)>A^{.05}\)。应用 (6)。第三式用 (6) 的调和界。把 \(q\) 放宽为所有可选素数只增加非负上界。置 \(\gamma_* = 1/64+2E_0+2\rho\log(1/z)\)，得到
\[
 \sum_{\substack{m\le A,\ m\in\mathcal E\\h\mid m}}
                   \frac{|M_U(m)|}m
       \ll \frac{\tau_3(h)}h\,\ell\,L^{-1+\gamma_*}.                 \tag{9}
\]
这一次 \(1/L\) 的节省已在完整的余因子区间上取得。在 (4) 第二行，将 (9) 用于 \(a\)，再用 (5) 第三式及 \(\sum_{h\mid A}\tau_3(h)\tau(h)/h\ll\ell^{O(1)}\)。将 (9) 用于 \(c\) 时，另一边用 (5) 第一式和 \(\tau_3(h)\le\tau(h)^2\)。合并得到 \(A L^{-d_0+\gamma_*}\ell^{O(1)}\)。\(\gamma_*=0.02622590\ldots\)，故 \(d_0-\gamma_*>1/64\)，证明 (2)。

常数也可按窗口选择。给定 \(0<\theta,\beta<d_0\)，在 (2) 中取 \(P_0=\exp(L^\theta)\)，在 (3) 中合计 \(O(L^\beta)\) 个右窗口。取固定正数 \(\kappa,\rho,z\) 足够小，使 \(2(2\kappa+z)+2\rho\log(1/z)<d_0-\max(\theta,\beta)\)。例如可先取 \(\kappa=z\)，再取 \(\rho=z\) 并令 \(z\) 足够小。上面的同一证明给这两个结论各自 \(O(A L^{-\epsilon})\)，其中 \(\epsilon>0\) 依所选常数而定。

## 剩余行的两个真实截断

在 (3) 的平方根端点带中，除去已估计的部分，给每个 \(m=a,c\) 取其中最小的 \(k=K+1\) 个 \(\mathcal P\) 内素因子组成 \(S_m\)。令 \(Q_m=\prod_{p\in S_m}p\)，令 \(m'\) 为 \(m\) 除去这批素数的**全部幂**所余的整数。则
\[
 M_U(m)=\sum_{\substack{d\mid m'\\U/Q_m<d\le U}}\mu(d)
         \sum_{\substack{J\subseteq S_m\\d\prod_{p\in J}p\le U}}(-1)^{|J|},
 \qquad \log Q_m\le k L^{1-\kappa}=o(L).                            \tag{10}
\]
每个平方自由除数有唯一的这项分解。若 \(dQ_m\le U\)，内和是 \((1-1)^k=0\)。故两边都只余 \(A^{1/16-o(1)}<d\le U\) 意义下的近截止除数，精确下端为上式严格不等号。这里始终保留两份子集和的系数。

还可同时删除这两份 Möbius 权的低 Mellin 频率。取 \(s=1/L+it,\ T_0=L^{-1+\kappa/2}\)。在任意上述多素因子行上有
\[
 D_m(s)=\sum_{d\mid m}\mu(d)d^{-s}=\prod_{p\mid m}(1-p^{-s}),\qquad
 \sup_{|t|\le T_0}|D_m(s)|\le \tau(m)\exp(-c_1\ell^2)
\]
其中 \(c_1>0\) 固定。每枚选中的素数满足
\(|1-p^{-s}|\le |s|\log p\le 2L^{-\kappa/2}\)，其余因子至多为 2。以 \(U+1/2\) 为底、高度 \(A^4\) 的截断 Perron 公式逐整数还原 \(M_U(m)\)，误差 \(\ll \tau(m)(U+1)/A^4\)。整个积分的 \(dt/|s|\) 质量 \(O(L)\)，低段为 \(O(\ell)\)。两份积分中只要一份在低段，合计实际原行即为 \(O_J(A L^{-J})\)，用的仍是前述固定阶移位除数矩。因而端点带的剩余估计是同一 \(A\) 上式 (10) 两份权的带符号相关，也可在两个 \(|t|>T_0\) 的频率上写出。[156 的单侧低频估计](156-conditional-small-prime-profiles-and-vanishing-low-mellin-modes-at-the-fixed-shift.md)

## 全部原行只需两个不超过 \(L^2\) 的频率

置 \(x_0=U+1/2,\ s(t)=1/L+it\)，定义
\[
 P_H(m)=\frac1{2\pi}\int_{-H}^H
             \frac{x_0^{s(t)}D_m(s(t))}{s(t)}\,dt .
\]
它取实值。两份权的同时替换满足
\[
\begin{aligned}
 &\sum_{av+bc=A}^{\rm 原窗}\Lambda(v)\log b\,
     |M_U(a)M_U(c)-P_{L^2}(a)P_{L^2}(c)|
      \ll A L^{-d_0}\ell^{O(1)}\ll A L^{-1/25},\\
 &\sum_{\substack{av+bc=A\ {\rm 原窗}\\ B<b\le 2B}}\Lambda(v)\log b\,
     |M_U(a)M_U(c)-P_L(a)P_L(c)|
      \ll A L^{-d_0}\ell^{O(1)} .                                    \tag{11}
\end{aligned}
\]
两式允许再取任意原行子集。第一式把正式子引理双向化为同一组原行上 \(\sum\Lambda(v)\log b\,P_{L^2}(a)P_{L^2}(c)=o(A)\)。第二式与 (3)、(10) 合用，在 \(C_Ae^{-L^{1/60}}<b\le C_A\) 上可只留两侧均有 \(K+1\) 枚标记的行，并把两个积分都限于
\[
                   L^{-1+\kappa/2}<|t|\le L.                         \tag{12}
\]
这一整段的合计误差为 \(O(A L^{-1/60})\)。

为证 (11)，对 \(H=L,L^2\) 记
\[
 w_H(d)=\min\{1,(H|\log(x_0/d)|)^{-1}\},\qquad
 E_H(m)=\sum_{d\mid m}w_H(d).
\]
逐除数的截断 Perron 公式给 \(|M_U(m)-P_H(m)|\ll E_H(m)\)，因 \(d\ge1\) 有 \((x_0/d)^{1/L}\ll1\)，且 \(x_0\) 是半整数。[Harper，截断 Perron 核及引理 11.2](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/probntnotes2.pdf#page=17)

对 \(r\le W\) 一致有
\[
                  \sum_{\substack{d\le A\\r\mid d}}\frac{w_H(d)}d
                     \ll \frac{\ell}{rH}.                             \tag{13}
\]
在 \(d<\sqrt{x_0}\) 或 \(d>x_0^2\) 时 \(w_H(d)\ll1/(HL)\)，其调和和至多 \(O(1/(rH))\)。中间先取 \(|\log(d/x_0)|\le1/H\)，然后分 \(2^j/H<|\log(d/x_0)|\le2^{j+1}/H\)。在 \(d\ge\sqrt{x_0}\) 内，任一自然对数宽度为 \(u\) 的区间，其 \(r\) 倍数的调和和至多 \(O(u/r+1/\sqrt{x_0})\)，由整数调和和与对应积分比较即得。乘相应的 \(1\) 或 \(2^{-j}\)。共有 \(O(\log(HL))=O(\ell)\) 层，离散余项的总和为 \(O(1/\sqrt{x_0})\)。因 \(rH\le W L^2=o(\sqrt{x_0})\)，这给出 (13)。

若 \(h\mid m=dk\)，可放宽为 \(h=r t,\ r\mid d,\ t\mid k\) 的全部分法。式 (13) 及 \(k\) 的调和和、计数分别给出
\[
 \sum_{\substack{m\le A\\h\mid m}}E_H(m)/m
      \ll \frac{\tau(h)}h\frac{L\ell}H,\qquad
 \sum_{\substack{m\le C\\h\mid m}}E_H(m)
      \ll \frac{C\tau(h)}h\frac{\ell}H .                             \tag{14}
\]
第二式用 \(\lfloor C/(dt)\rfloor\le C/(dt)\)，两式均适用于 \(h\le W\)。

乘积误差由常数倍的
\(E_H(a)|M_U(c)|+|M_U(a)|E_H(c)+E_H(a)E_H(c)\) 控制。对于全窗，将 (4) 第二行与 (14)、(5) 的调和界相乘，得
\[
       \ll A\ell^{O(1)}
                (L^{2-d_0}/H+L^2/H^2).
\]
对单个 \(b\) 二进窗，用 (4) 第一行，\(a\) 仍取调和界，\(c\) 取 (5)、(14) 的计数界，得到 \(A\ell^{O(1)}(L^{1-d_0}/H+L/H^2)\)。公因子求和与 (1) 相同。\(E_H(m)\le\tau(m)\)，故删去的高次素数幂与 \(h>W\) 仍由同一包络支付。分别代入 \(L^2,L\)，证明 (11)。在端点带内合计 \(O(L^{1/60})\) 个窗口，再用选中素因子对低频的 \(\exp(-c_1\ell^2)\) 界，即得 (12)。

## 固定幂宽高段中的正贡献

如果把 (3) 的绝对质量合计到一个固定幂宽的高段，确有主尺度的正贡献。例如取 \(N^{.12}<a\le N^{.18},\ N^{.480}<b\le N^{.490}\)，四个 \(a,v,b,c\) 均为素数，\(av,bc\in[.55N,.65N]\)。则 \(A\in[1.1N,1.3N]\) 为偶数，\(b\nmid A\)，所有原端点满足，\(M_U(a)=M_U(c)=1\)，且 \(\omega_{\mathcal P}(a)=\omega_{\mathcal P}(c)=0\)。随 \(A\) 求和后，由素数定理和分部求和，这族的质量为
\[
 \big(0.1^2\log(.18/.12)\log(.520/.510)+o(1)\big)N^2 .
\]
具体地，固定 \(a\) 的左加权素数和为 \((.1+o(1))N/a\)，固定 \(b\) 的右侧 \(c\) 计数为 \((.1+o(1))N/(b\log(N/b))\)，误差在上述幂范围一致。这给出无穷多个偶数，其高段稀少素因子行的绝对质量 \(\gg A\)。因此固定幂宽的高段仍需要原和中不同符号之间的抵消。端点带内两侧多素因子行的带符号 \(o(A)\) 也仍待证明。[181 的中段四素数计数](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md)

## 复核

在仓库根目录运行 `python -B collab/codex/check_259.py`。有限模型逐项核对 5,796 条带两个素数标签的原方程行，含 1,257 条左高次素数幂和 4,368 条两个余因子有公共因子的行。另核对 20,482 次单标记、18,525 次多标记、27,676 次公因子分配、798 个有限 Euler 乘积及 (14) 的 243 组计数与调和权重分配。三个数值指数的不等式使用有理数界复算。[有限复算](check_259.py)

在锁定的 Lean 4.36.0 环境中，从 lean 目录运行 `lake env lean ../collab/codex/CofactorCutoffDifferences.lean`。七条局部引理均已编译。它们涉及多次差分的截止支撑、真实 Möbius 素数幂系数、乘法测试以及两份近似的交叉误差。公理输出只涉及 propext、Classical.choice、Quot.sound。双素数筛、均值和渐近误差在本文中给出书面推导。[Lean 引理](CofactorCutoffDifferences.lean) · [复验环境](../../docs/reproduce.md)
