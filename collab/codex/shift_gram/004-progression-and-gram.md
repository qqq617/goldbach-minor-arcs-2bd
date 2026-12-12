# 逐点的等差数列和与不同目标数的内积

这一篇以 [003 式 (1)](003-shifted-divisors.md) 为输入，给出两种互补的逐点结论。第一种先扣除冻结主弧的短除数项，误差省固定幂。第二种保留原权，误差省任意对数幂。这两种结论都对每个非零平移成立，尚未代入左侧真素数条件。

## 1. 扣除素数整除条件的均值

沿用 \(X,\beta,\eta,J,\gamma_e,H,D\) 的记号。置 \(L=\log(2X)\)，
\[
 M(y)=\sum_{e\mid y,\ e\le 2X^{1/16}}\gamma_e,\qquad
 B_J=\sum_{b\in J\cap\mathbb P}\frac{\log b}{b},\qquad
 H^\circ(y)=H(y)-B_J M(y).
\]
因 \(b>e\) 是素数，
\[
 H^\circ(y)=M(y)\sum_{b\in J\cap\mathbb P}
              (\log b)(\mathbf1_{b\mid y}-1/b).
\]
可在两个 \(b\) 和中同时去掉任意 \(O(1)\) 枚素数，例如去掉整除目标 \(A\asymp X\) 的素数，条件是只在真项和中心中同时去掉。任意固定 \(j\ge0\)，每个 \(0<|k|\le2X\)，每段连续整数 \(I\subset[1,2X]\) 有
\[
 \boxed{\quad
 \sum_{q\le 4X^\beta}\tau(q)^j
 \left|\sum_{\substack{y\in I\\ y\equiv k\bmod q}} H^\circ(y)\right|
 \ll_{\beta,j,\epsilon} X^{1-\eta+\epsilon}.\quad}                   \tag{1}
\]
只要 \(I\) 中含 \(k\)，就从内和**排除 \(y=k\)**。在后文每次使用时 \(y\ne k\) 由另一个变量为正自动保证。若不去掉这一点，仍可另加 \(X^{\beta+o(1)}\)，因 \(H^\circ(k)\ll X^{o(1)}\)。

证明如下。取 \(\nu_q\) 为每个内和的消相位系数乘 \(\tau(q)^j\)。在 \(y<k\) 时令 \(z=k-y\)，在 \(y>k\) 时令 \(z=y-k\)。若 \(k<0\)，可能 \(z>2X\)，将 003 的外部常数 2 放宽至 4 即可。003 第 2 节只需 \(z\ll X\)，第 3 节只用固定紧支，所有指数不变。去掉单个素数 \(b\) 的真项及均值的代价各为 \(O(X^{1+o(1)}/b)\)，按倍数计即可。

对含 \(M(y)\) 的中心项逐 \(e,q\) 用 CRT，取整误差合计 \(O(X^{1/16+\beta+o(1)})\)。因此这两项的联合密度在固定 \(b,e,q\) 上，除去权以后为
\[
 \frac{\mathbf1_{(be,q)\mid k}(be,q)
        -\mathbf1_{(e,q)\mid k}(e,q)}{beq}.                         \tag{2}
\]
当 \(b\nmid q\) 时，(2) 为零。当 \(b\mid q\) 时写 \(q=br\)，有
\((e,q)=(e,r),\ (be,q)=b(e,r)\)。用
\(\sum_{r\ll X^\beta}(e,r)/r\ll\tau(e)L\)，固定 \(b\) 的代价至多为
\[
 X^{1+o(1)}(b^{-2}+\mathbf1_{b\mid k}b^{-1}).
\]
第一项可对全部正整数 \(b\ge X^{111/256}\) 求和。第二项只有 \(O(1)\) 枚素数，合计 \(O(X^{1-111/256+o(1)})\)，得 (1)。这里的 \(\gamma_e\) 可任取，不用 Möbius 和的消去。

## 2. 保留原来的完整 Möbius 权

取 \(M=M_R\)，即 \(\gamma_e=\mu(e)\mathbf1_{e\le R}\)，其中 \(X^\rho\le R\le 2X^{1/16}\)，\(\rho>0\) 固定。则对每个上述平移和区间
\[
 \boxed{\quad
 \sum_{q\le 4X^\beta}\tau(q)^j
 \left|\sum_{\substack{y\in I\\y\equiv k\bmod q}} H(y)\right|
 \ll_{\beta,j,\rho} X\exp(-c_{\rho,j}\sqrt L).\quad}                 \tag{3}
\]
也可在两个均为正幂的端点取差。这个估计用于 [052 式 (2)](../052-two-prime-divisor-weights.md) 的 \(w=h\)，并未对那里的 \(w=f\) 宣称相同的进程估计。

只需处理 (1) 扣掉的 \(B_J M_R\)，其中 \(|B_J|\ll L^2\)。其完整周期密度在固定 \(q\) 上为
\[
 \frac1q\sum_{\substack{d\mid(q,k)\\ d\le R}}
        \mu(d)\sum_{\substack{t\le R/d\\(t,q)=1}}\frac{\mu(t)}{t}.   \tag{4}
\]
事实上，按 \(d=(e,q)\) 分组，\(e=dt\) 要求 \((t,q/d)=1\)，非零 \(\mu(dt)\) 又要求 \((t,d)=1\)。在 \(d\le\sqrt R\) 时最内和一致地为 \(O_\rho(\exp(-c_\rho\sqrt L))\)，可用 [major_bridge/02 式 (7)](../major_bridge/02-short-centre.md) 的初等卷积证明，所用外部输入仅为 [经典无条件 Mertens 函数界](https://arxiv.org/abs/2208.06141)。外层 \(\sum_{q\ll X^\beta}\tau(q)^{j+1}/q\) 仅损固定对数幂。较大 \(d\) 的总费用除去 \(X\) 以后至多
\[
  X^{o(1)}\sum_{\substack{d\mid k\\ d>\sqrt R}}1/d
             \ll X^{-\rho/2+o(1)}.
\]
用到 \(k\ne0\)。中心项的取整误差与上节相同。这证明 (3)。

## 3. 不同 \(A\) 的近正交性

以下 \(A\in[X,2X]\) 可为任意整数。令 \(R_A=\lfloor A^{1/16}\rfloor\)，
\[
 \mathcal B_A=\{b\in\mathbb P:\ \lfloor A^{111/256}\rfloor<b
            \le\lfloor\sqrt A\rfloor,\ b\nmid A\},\qquad
 B_A=\sum_{b\in\mathcal B_A}\log b/b .
\]
定义 \(1\le n\le 2X\) 上的向量
\[
 \begin{split}
 G_A(n)&=\mathbf1_{n<A}\, M_{R_A}(A-n)
                 \sum_{\substack{b\in\mathcal B_A\\b\mid A-n}}\log b,\\
 G_A^\circ(n)&=G_A(n)-\mathbf1_{n<A}\, B_A M_{R_A}(A-n).
 \end{split}
\]
当 \(n\ge A\) 时两向量均定义为 0。可将每个向量独立限制在一个连续整数段，也可独立缩短 \(\mathcal B_A\) 的上下端点。取不同的 \(A,A'\)，令 \(y=A-n,\ z=A'-n=y+(A'-A)\)。共同支撑给一个真正的整数段，\(y,z\) 都为正。第二个向量是 \(z\) 的除数和，因为 \(M_{R_{A'}}(z)=M_{R_{A'}}(z/b)\) 当 \(b\mid z\) 且 \(b>R_{A'}\)。其标签 \(q=be\) 或 \(q=e\) 至多为 \((2X)^{9/16}\)，合并系数至多 \(L^{O(1)}\)。以 \(\beta=9/16,\ \eta=1/320\) 代入 (1)、(3)，即得
\[
 \begin{split}
 |\langle G_A^\circ,G_{A'}^\circ\rangle|
      &\ll_\epsilon X^{1-1/320+\epsilon},\\
 |\langle G_A,G_{A'}\rangle|
      &\ll X\exp(-c\sqrt L).                                       \tag{5}
 \end{split}
\]
第一式也容许第二个向量未扣均值。这里允许每个 \(A\) 有自己的 \(\mathcal B_A,R_A\)。尤其 \(k=A'-A\) 不必与 \(A,A'\) 中任一个互素。(5) 的第一式使用算术上的相消和非零平移估计。若 \(A=A'\)，这项估计没有依据，必须另付对角的代价。

## 4. 逐点能检验的左除数长度

令 \(F_X(n)\) 为任意支于 \(1\le n<A\) 的系数，例如 [a19f](../moments/A19ExactSplit.lean) 的左权。在 \(n=A-y\) 时，(1)、(3) 分别估计对两种右权可扣除的整类左除数和。对任意 \(|\xi_d|\le L^j\tau(d)^j\)，
\[
 \left|\sum_{1\le n<A}G_A^\circ(n)
               \sum_{\substack{d\mid n\\d\le 4X^\beta}}\xi_d\right|
     \ll_{\beta,j,\epsilon}X^{1-\eta+\epsilon},
\]
原权 \(G_A\) 有 (3) 的精度。可用分部求和加上固定阶 \(\log n\) 多项式。这个范围越过 [126 的左权插值障碍](../126-an-average-obstruction-for-each-true-prime-marker.md) 中的 \(9/16-\epsilon\)，但该文的下界没有给出超过此值时的逼近定理。将 \(F_X\) 换成任一允许的除数和后，还必须估计两者的差与 \(G_A\) 的相关。
