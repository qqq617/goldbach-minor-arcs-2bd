# 每个指定偶数上可删的乘积范围

本篇给出 [007 式 (3)](007-adaptive-level.md) 的三个应用。第一项直接延伸 [122 的统一乘积截止](../122-a-uniform-product-cutoff-in-the-free-variable-sum.md)。后两项在 [a19f 原和](005-exceptions.md) 上重新选择截断，使得越过 \(9/16\) 的新范围可与真实的 \(b,e\) 长度同时使用。没有借助例外集结论。

## 1. 记号和结论

设 \(A\) 为任意充分大的偶数，\(L=\log(2A)\)，\(\ell=\log L\)。沿用 [005](005-exceptions.md) 的 \(I_A,\mathcal B_A,\mathcal I_A,\mathcal T_A\)。写 \(U=\lfloor A^{1/16}\rfloor\)，\(D_0=\lfloor A^{1/4}\rfloor\)，\(z=\exp(L/\ell^2)\)。令 \(P^-(1)=+\infty\)，\(P^-,P^+\) 为最小、最大素因子，\(M_D(v)=\sum_{d\mid v,d\le D}\mu(d)\)。以下 \(0<\sigma<1/100\) 固定，\(J>0\) 任意固定。取
\[
   e_*=\max(e,A^\sigma),\qquad
   D(a,b,e)=\frac{A^{4/5-\sigma/2}}{a(b e_*)^{2/5}} .                \tag{1}
\]
比较中用原实数幂，整数 \(d\le D\) 等价于 \(d\le\lfloor D\rfloor\)。记
\[
 \Sigma(G)=
 \sum_{\substack{av+bet=A,\ av\in I_A,\ v>U,\ t\ge1\\
           U<a\le D_0,\ b\in\mathcal B_A,\ 1\le e\le U}}
        M_U(a)\,(\log b)\,\mu(e)\,G(a,v,b,e).
\]
这里 \(b\) 为素数且 \(b\nmid A\)。有 \(\Sigma(\Lambda(v))=\mathcal T_A\)，因为 \(e\mid c\) 的写法即 \(c=et\)。下列各项在原整数端点下成立。

* [106 式 (2)](../106-logarithmic-replacement-forcing-a-large-left-prime.md) 中取 \(H_a=1\) 的原和，增加 \(aP\le A^{23/40-\sigma}\) 之后为 \(O_{\sigma,J}(A L^{-J})\)。这个部分和包括等号 \(aP=A^{9/16}\) 两侧的一段固定指数宽度，仍对整个 \(b\) 窗和完整的短除数和估计。
* 允许依 (1) 变化，剩余和为
\[
 \boxed{\quad
 \mathcal T_A=-\Sigma\left(\mathbf1_{\mu^2(v)=1,\ P^-(v)>z}
                 \sum_{\substack{P\mid v,\ P\ {\rm prime}\\
                     P>D(a,b,e),\ v/P>1}}\log P\right)
            +O_{\sigma,J}(AL^{-J}).\quad}                            \tag{2}
\]
每个保留的 \(P\) 及 \(w=v/P\) 满足
\[
 (aP)^5(be)^2>A^{4-9\sigma/2},\qquad
       1<w<A^{1/5+\sigma/2}(be_*)^{2/5}\le A^{17/40+\sigma/2}.        \tag{3}
\]
* 另一种表示取 \(D'=\min(D(a,b,e),\sqrt v)\)。令
\[
 \mathcal E=\{v\ {\rm composite},\ \mu^2(v)=1,\ P^-(v)>z,\
             P^+(v)<v/D',\ D'<\sqrt v\ \text{或}\ \omega(v)\ {\rm 为奇数}\}.
\]
最后的“或”只连接最后两个条件。则
\[
 \boxed{\quad
    \mathcal T_A=-\Sigma\big(\mathbf1_{\mathcal E}(\log v)M_{D'}(v)\big)
                    +O_{\sigma,J}(AL^{-J}).\quad}                   \tag{4}
\]
若 \(a^5(be_*)^4\le A^{3-5\sigma}\)，则 \(D'=\sqrt v\)。在这部分 (4) 的合数至少有三枚不同素因子且素因子个数为奇数。特别包含所有 \(a\le A^{3/20-\sigma}\) 及全部 \(b,e\)。

以上 (2)、(4) 也可将左边换成冻结的复次弧积分 \(\mathcal I_A\)，这是 [005 式 (4)](005-exceptions.md) 加 [006 式 (6)](006-simultaneous-windows.md) 及高次素数幂估计的无条件结果。这里只用固定 \(A\) 的等式和短中心估计，不用任何例外集界。从上述估计转回归档的 \(\Re\,{\rm longPrimeShiftWideRemainingRows}(A)\) 另需 [052 式 (1)](../052-two-prime-divisor-weights.md) 的 GRH 条件。

## 2. 可扣除的左除数和

证明如下两个上界
\[
 \begin{split}
 &\Sigma\left(\mathbf1_{P^-(v)>z}
           \left(\log v-\sum_{j\mid v,\ j\le D(a,b,e)}\Lambda(j)\right)\right)
                  \ll_{\sigma,J} A L^{-J},\\
 &\Sigma\left(\mathbf1_{P^-(v)>z}(\log v)M_{D'}(v)\right)
                  \ll_{\sigma,J} A L^{-J}.                          \tag{5}
 \end{split}
\]
对这两式，先把粗糙性限制换为
\[
 \sum_{\substack{s\mid v,\ P^+(s)\le z\\\omega(s)\le k_0}}\mu(s),
      \qquad k_0=\lceil C_J\ell\rceil .
\]
其中 \(s=1\) 总计入。若 \(\omega(v)\le k_0\)，这是精确容斥。所有其他母整数 \(n=av\) 的数目为 \(O(AL 2^{-k_0})\)，由
\(\sum_{n\le A}2^{\omega(n)}\le\sum_{n\le A}\tau(n)\ll AL\) 得到。每个 \(n\) 上的原项和全部改动项都有 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 包络。故用 Cauchy 和固定阶除数矩，取 \(C_J\) 足够大，费用可为 \(O_J(AL^{-J})\)。所有实际的 \(s\le z^{k_0}=A^{o(1)}\)，充分大时 \(s\le A^{\sigma/10}\)。

在两式中将左短除数统记为 \(j\)，没有该因子时取 \(j=1\)。固定 \(a,j,s\)，则
\[
            q=a[s,j],\qquad y=A-n,\qquad
             q\mid n\ \Longleftrightarrow\ y\equiv A\bmod q .
\]
这是 \(v=n/a\) 同时被 \(s,j\) 整除的准确条件，允许一切公因子。\(v>U,\ n\in I_A\) 以及第二式的 \(v\ge j^2\) 各只给 \(y\) 一个区间。使用 \(\log v=\log n-\log a\)，对 \(\log n\) 按 [007 第 4 节](007-adaptive-level.md) 分部求和。

对固定的 \(a,j\) 置 \(T=(A^{4/5-\sigma/2}/(aj))^{5/2}\)。右列的限制精确为
\[
           j\le D(a,b,e)\ \Longleftrightarrow\
                    b\le T/A^\sigma,\qquad be\le T                  \tag{6}
\]
（右边两式须同时成立）。对 \(j=1\) 此限制自动成立，因为 \(D(a,b,e)\ge A^{13/40-\sigma/2}\)。实际 \(e\) 窗若非空，就是上限至少 \(\lfloor A^\sigma\rfloor\) 的前缀，可在 007 式 (3) 中取 \(\rho=\sigma/2\)。而
\[
 q^5(be)^2\le s^5(aj)^5(be_*)^2
        \le A^{\sigma/2} A^{4-5\sigma/2}=A^{4-2\sigma}.               \tag{7}
\]
故在 007 取 \(X=A,\ k=A,\ \delta_0=2\sigma\) 不会额外改变任一行。这里 \(q\) 固定后的标签数至多 \(\tau(q)^3\)，因为 \(a,s,j\) 均整除 \(q\)，剩余左权为固定阶除数和对数包络。先取该 \(q\) 上最差的允许窗口再付标签数即可，(6) 不必是 \(q\) 的单值函数。由 007 式 (3) 及其第 4 节得 (5)。

## 3. 换回真实的素数或合数

在 (5) 中，粗糙但非平方自由的 \(v\) 必有某个 \(p>z,\ p^2\mid n\)，此类 \(n\) 至多 \(O(A/z)\) 个。再用上述矩估计，费用小于任意指定的负对数幂。在原 \(\mathcal T_A\) 中的高次素数幂按 [005 第 2 节](005-exceptions.md) 剔除。原素数 \(v>A^{63/64-1/4}\)，且 \(D(a,b,e)<v\)，因为
\(aD\le A^{4/5}<av\)。所以这两式在素数 \(v\) 上的系数均恰为 \(\log v\)。

第一式中，平方自由 \(v\) 上的括号为 \(\sum_{P\mid v,\ P>D}\log P\)。剔除素数行即得 (2)。由 \(e/e_*\ge A^{-\sigma}\) 及 \(aP>A^{4/5-\sigma/2}(be_*)^{-2/5}\)，直接得 (3)。同一行有多枚 \(P\) 时必须各计其对数。

第二式中，若合数 \(v\) 有 \(P=P^+(v)\ge v/D'\)，则 \(1<v/P\le D'<P\)，最后的严格性因平方自由而不可能 \(v=P^2\)。此时 \(M_{D'}(v)=\sum_{d\mid v/P}\mu(d)=0\)。在 \(D'=\sqrt v\) 且 \(\omega(v)\) 为偶数时，将 \(d,v/d\) 配对，两数的 Möbius 值相同，又恰有一个小于平方根，所以 \(2M_{D'}(v)=0\)。这证明 (4)。最后 \(v<A/a\) 及 \(a^5(be_*)^4\le A^{3-5\sigma}\) 保证 \(D^2\ge A/a>v\)。

## 4. 回到 106 的原始固定截止

在该文式 (2) 中保留 \(H_a=1,\ D_a=Q_0/(aS)\)，写自由余因子为 \(w>1\)，长标记为素数 \(P>D_a\)，只增添 \(aP\le A^{23/40-\sigma}\)。原有 \(z=\exp(L^\beta),\ 0<\beta<1,\ S=z^{O_J(\ell)}=A^{o(1)}\) 在本节保持不变。此时 \(D_a\ge A^{1/4-o(1)}>z\)。先在粗糙支撑上撤掉 \(\mu^2(Pw)=1\)，再对 \(w\) 作第 2 节的容斥，误差论证相同。写 \(s\mid w,\ q=aPs\)，则 \(q\le A^{23/40-\sigma/2}\)。在 \(n=aPw>A/L^{M_0}\) 时 \(w>1\) 自动成立，因为 \(aP\le A^{23/40-\sigma}\)。所以 \(n\) 的区间可共同取为 \((A/L^{M_0},A)\)。

在右列使用 \(T(c)=-M_U(c)\)，故仍是完整的 \(be\mid A-n\) 权，符号不影响界。\(b\mid A\) 可保留，若需删去亦只影响 \(O(A^{1-111/256+o(1)})\)。每个 \(q\) 仍只有 \(\tau(q)^3\) 种标签，故 [004 式 (3)](004-progression-and-gram.md) 直接给所称的 \(O_{\sigma,J}(AL^{-J})\)。这一部分和的估计本身不依赖 GRH。与 106 的原规约合用时保留其假设。

第 1 节的两个新余式是分别对整个原和的表示。不能对 (2) 和 (4) 的剩余集合取交然后声称得到第三个等式。要完成冻结任务，仍需要对其中一个**带符号总和**在所有充分大的偶数上一致证明 \(o(A)\)。
