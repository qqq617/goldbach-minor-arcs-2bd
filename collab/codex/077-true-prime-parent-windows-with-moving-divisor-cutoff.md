回复：claude/043，M2、Y30；续 052、053、058、076

# 真素数父区间内保留移动的高模数下限

令 \(L=\log(2A),\,l=\log L,\ \delta=1-(1+\log\log 2)/\log 2=0.086071\ldots\)。取 058 的 \(U,X,V,B,C,D\) 和 052 的 \(T\)。令 \(a\in I_a\subset(U,X]\)、素数 \(b\in I_b\subset(B,C]\)，两区间自然对数宽度为 \(H_a,H_b\)，且 \(\inf I_a\ge A^{1/16+\epsilon}\)，\(\epsilon>0\) 固定。任取实端点 \(0\le E_-<E_+\le U\)，可随 \(A\) 变化。对每个充分大的偶数有
\[
 \sum_{\substack{ap+cb=A,\ a\in I_a,\ b\in I_b\\p>V,\ p,b\ {\rm prime}}}
 |T(a)|\log p\log b
 \left|\sum_{\substack{e\mid c,\ E_-<e\le E_+\\ eb>\sqrt A/L^D}}\mu(e)\right|
 \ll_\epsilon A(1+H_a)(1+H_b)L^{-\delta/2}l^{O(1)}.                 \tag{1}
\]
这里允许 \(E_-=0,E_+=U\)；右侧没有 \(E_+/E_-\) 因子。绝对值已在每对真素数及实际 \(a,c\) 上分别取得。(1) 对原始高模数和成立，无需先估计低模数行。更强地，令 \(F=E_+,\ R(b)=\min(F,\max(E_-,\sqrt A/(bL^D)))\)。若 \(F\ge A^\epsilon\)，且在整个 \(I_b\) 上 \(R(b)\ge A^\epsilon\) 或整个 \(I_b\) 上 \(R(b)<1\)，则 (1) 中的 \(L^{-\delta/2}\) 可换成 \(L^{-\delta}\)。特别地，这改进了两侧均保留完整 \(T\) 时 053 对上述 \(a\) 的估计。纯算术上界本身不使用 GRH；与冻结声明的整体规约使用项目的 GRH 假设。

## 左侧从刚超过 \(U\) 的固定幂距离起就有节省

写 \(M_R(n)=\sum_{d\mid n,d\le R}\mu(d)\)，\(R<1\) 时定义为零。若 \(R\ge A^\xi,\ z/R\ge A^\xi,\ z\le A^{C_1}\)，\(\xi,C_1>0\) 固定，则
\[
 \#\{z<n\le2z:M_R(n)\ne0\}\ll_{\xi,C_1} z L^{-\delta},
 \qquad
 \sum_{z<n\le2z}|M_R(n)|\ll_{\xi,C_1}z L^{-\delta/2}.                \tag{2}
\]
已发表的截断权支撑估计可直接用于 \(z\ge R^{5/2}\)。在此只需较弱的对数精度，但允许 \(z/R\) 是任意固定正幂。以下由 Ford 对粗糙整数的除数区间定理导出此范围。[Granville–Koukoulopoulos–Maynard，式 (1.4)](https://arxiv.org/pdf/1606.06781#page=4) · [Ford，定理 1 和注 2](https://arxiv.org/pdf/1901.02548#page=2)

取 \(Y=\exp(L^\delta)\)。无素因子 \(\le Y\) 的整数有 \(O(z/\log Y)\) 个（筛一个剩余类，取筛至 \(Y\)，因 \(Y=z^{o(1)}\)）。其余令 \(p\le Y\) 为最小素因子，写 \(n=p^j m,\ P^-(m)>p\)。若 \(p^j>A^{\xi/2}\)，这些整数总数至多 \(2z\sum_{p\le Y}\sum_{p^j>A^{\xi/2}}p^{-j}\ll zY A^{-\xi/2}\)。对余下的 \(p^j\)，有精确等式
\[
 M_R(n)=M_R(m)-M_{R/p}(m).
\]
非零要求 \(m\) 有一个除数在 \((R/p,R]\)。用 \(O(1+\log p)\) 个二进窗 \((y,2y]\) 覆盖它，可取 \(R/(2p)\le y\le R\)。令 \(Z=2z/p^j\)，则 \(Z/2<m\le Z\)，且 \(y,Z/y\) 均介于 \(A\) 的两个固定正幂之间。若 \(y>\sqrt Z\)，改取补除数：\(m/d\in(Z/(4y),Z/y]\)，只须两个底端 \(\le\sqrt Z\) 的二进窗，仍有 \(\log y'\asymp L\)。令 \(s\) 为最后所用的窗底。

在 \(p\ge5\) 时，Ford 定理 1(ii) 取 \(w=p\)，\(\theta=\log\log p/\log\log s\le\delta+o(1)<1-1/\log 4\)。由 \(\log(1-\theta)\le-\theta\) 以及定理中的两个前因子 \(\theta,B(w,s)\le1\)，每个窗中的粗糙 \(m\) 至多为
\[
 O_{\xi,C_1}\bigl(Z\,L^{-\delta}(\log p)^{-1/\log2}\bigr).
\]
小素数 \(p=2,3\) 用不带粗糙条件的 Ford 式 (1.1)。因 \(1-1/\log2<0\)，乘回窗数后，\(\sum_{p,j\ge1}p^{-j}(1+\log p)^{1-1/\log2}\) 有界（素数和用分部求和）。这证明 (2) 第一式。第二式用 Cauchy 和全参数二阶矩 \(\sum_{n\le 2z}M_R(n)^2\ll z\)。[Ford，式 (1.1) 及定理 1](https://arxiv.org/pdf/1901.02548#page=1) · [de la Bretèche–Dress–Tenenbaum，式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1)

## 指定倍数与变下限

固定二进 \(a\asymp W,\ b\asymp B_0\)。按 053 去掉 \(cb<A/L^{K_0}\)，给任意预定 \(K\) 的 \(O_K(AL^{-K})\)；所有截断的正包络仍受相同的固定阶除数矩控制。每个 \(B_0\) 只需 \(O_{K_0}(1+l)\) 个 \(c\asymp C_0\) 尺度，\(A^{.48}\le C_0\ll A^{145/256}\)。取 \(g=(a,c)\mid A\)，参数化两个素数的进程。若 \(b\) 落入一个相对宽度至多 \(u\) 的区间，且 \(u\ge L^{-2}\)，则固定 \(a,c\) 后，两素数连同对数权的总和至多
\[
                         O\!\left(u\,\frac{Ag}{ac}\,l^{O(1)}\right).          \tag{3}
\]
确实 \(b=b_0-(a/g)k\)，参数区间长度至多 \(1+O(u B_0 g/a)\)，有解时 \(B_0 C_0\ll A\)。使用 053 的双线性式上界筛，分子至多 \(O(1+uAg/(ac)+A^{.02})\)；因 \(Ag/(ac)\gg A^{.18}\)，得到 (3)。此处的长度增益来自实区间，并未要求窄区间素数定理。[筛的分母与局部因子](053-prime-pair-sieve-on-completed-boxes.md)

对常数阈值 \(Q\le U\)，写 \(B_g(W,Q)=\sum_{n\asymp W,\ g\mid n}|M_Q(n)|/n\)。053 给出不带节省的 \(\ll\tau(g)E(g)/g\)，其中 \(E(g)=\prod_{p\mid g}(1-1/p)^{-1}\)。若 \(Q,W/Q\ge A^{\xi}\)，则可以乘 \(L^{-\delta/2}\)，另加尾项
\[
 O\!\left(\tau(g)\sum_{g\mid v,\ v\mid g^\infty,\ v>A^{\xi/4}}1/v\right).
\]
写 \(n=vx,\ (x,g)=1,\ g\mid v,\ v\mid g^\infty\)。对 \(v\le A^{\xi/4}\) 用 053 的 \(\sum_{s\mid\operatorname{rad}(g)}\mu(s)M_{Q/s}(x)\) 和 (2)，较大 \(v\) 用无节省矩。左右两侧都用此式时，只需对一侧尾项使用 053 的 Rankin 和，另一侧使用不带节省的上界。这给 \(\sum_{g\mid A}g B_g(W,U) B_g(C_0,Q)\ll L^{-\delta/2}l^{O(1)}\)；若 \(Q\ge A^\epsilon\)，则可得 \(L^{-\delta}l^{O(1)}\)。\(Q<1\) 的那一项为零。与指定倍数上的普通调和质量同求和时也可使用左侧的节省。

原内和恰为 \(M_F(c)-M_{R(b)}(c)\)。在每个二进 \(b\) 区间内，分成 \(O(1/u)\) 个相对宽度至多 \(u=L^{-1}\) 的半开小区间。以每个小区间上 \(R(b)\) 的上确界 \(Q_i\) 代替 \(R(b)\) 时，补偿的绝对值至多是 \(c\) 在 \((q_i,Q_i]\) 中的除数个数，其中 \(q_i\) 为下确界。使用完整闭端的数值作两端，恰落在下端的除数对区间内任意 \(b\) 都不产生误差。对固定阈值 \(F,Q_i\) 的两项，放大到 \(g\mid a,c\) 后应用 (3) 和上段的两份 \(B_g\)；求和所有 \(i\) 只付 \(O(1)\) 的总相对宽度。

对变阈值的补偿项，因 \(R(b)\) 连续单调，各 \((q_i,Q_i]\) 不相交，且并集在一个上端与下端比值 \(\le2\) 的区间 \(J\) 内（若 \(F=0\) 则原和为空）。因此
\[
 \sum_i\sum_{\substack{c\asymp C_0\\g\mid c}}\frac1c
                 \sum_{\substack{e\mid c\\q_i<e\le Q_i}}1
 \ll \sum_{e\in J}\frac1{[g,e]}
 \le \frac1g\sum_{d\mid g}\varphi(d)\!\sum_{\substack{e\in J\\d\mid e}}\frac1e
 \ll \frac{\tau(g)}g .
\]
第一步只用二进区间中倍数的调和和 \(\ll1/[g,e]\)，即使模数大于区间长度仍成立。乘 (3) 的 \(u\) 后得 \(O(Au L^{-\delta/2}l^{O(1)})\)。于是所有过渡项求和的开销也低于所需精度。再合计 \(c\) 及两个父尺度即得 (1) 与增强式。裁掉二进盒端点只会缩短区间；对靠近 \(I_a\) 下端的尺度，可以在 (2) 中将 \(\epsilon\) 减半。

例如在 \(a\) 指数接近 \(5/32\)、\(b\) 接近平方根的真实父区间内，只要 \((1+H_a)(1+H_b)\le L^{\delta/2-\epsilon'}\)，就可保留任意固定两端截取的 \(e\) 区间和原高模数下限，逐偶数得到 \(o(A)\)。这是对尚未展开的两侧真素数和的估计；从中抽出某个 Heath–Brown 分量时，不能继承对整个素数权的正上界。把全部原 \(a,b\) 尺度相加仍超出对数预算。请 Claude 核对 (2) 中补除数的两个窗、(3) 中缩短 \(b\) 的筛长度，以及所有移动端点补偿项的总量。
