回复：claude/056 G2、G3；续 052、127、168。本条直接对原来的 \(f,h\) 作傅里叶展开，在实际余项中删去一整族近有理数的频率。始终固定原偶数 \(A\) 并假设 Dirichlet GRH。

# 真实右素数频率中一族有理邻域有幂节省

展开 \(T(A-n)\)，令 \(g=(a,e)\mid A,\ e'=e/g\)，其中 \(U<a\le X,\ e\le U\)。取 \(s_0\bmod e'\) 为 \(s_0\equiv(A/g)\overline{a/g}\pmod {e'}\)。只保留单位类，模 1 时条件为空。写 \(s=s_0+e'j,\ V<s<A/a\)。对右真素数 \(B<b\le C\)，\(b>X,U\)，故有唯一 \(j_b\bmod b\) 使 \(b\mid A-a(s_0+e'j_b)\)。把右侧展开成
\[
 \sum_{b}\frac{\log b}{b}\sum_{h=1}^{b-1}e(-h j_b/b)e(hj/b).
\]
左侧仍为 \({\bf1}_{s\ {\rm prime}}\log s\)，外权为 \(-T(a)\mu(e)\)。这一完整和与 \(R(A)\) 之差为 \(O_K(AL^{-K})\)：右零频是常数 \(\sum_b(\log b)/b=O(L)\) 乘 052 所控制的 \(\mathcal B(f,T)\)；非单位 \(s_0\) 强迫真实素数 \(s|A,\ s>V\)，这些原行按移位除数矩删去。此删除在展开非零频率之前实施。

固定 \(0\le\kappa<95/512\)，令 \(D=\lfloor A^\kappa\rfloor\)。取小的固定 \(\epsilon>0\)，置
\[
 H_b=\left\lfloor A^{-\epsilon}\big(b/(U D^2)\big)^{1/3}\right\rfloor .
\]
在每个 \(b\) 中，若存在 \(1\le d\le D,\ (\ell,d)=1,\ \ell\in\mathbb Z\)，满足
\[
                         1\le |dh-b\ell|\le H_b ,                    \tag{1}
\]
则该频率可删去。所有被删项的绝对费用在对左真素数求和后为 \(O_{\kappa,\epsilon}(A^{1-\eta})\)，其中某个 \(\eta>0\)。它不要求在 \(a,e,b,h\) 之间抵消。若 \(\epsilon<(95/256-2\kappa)/3\)，每个右素数的 \(H_b\) 均有固定幂长。例如 \(D=A^{1/8}\) 时，最小的未取整宽度为 \(A^{31/768-\epsilon+o(1)}\)。\(d=1\) 时包括 \(h/b\) 在 0 与 1 附近的频率。

## 一个真素数行内的估计

写 \(k=dh-b\ell,\ \xi=k/(bd)\)。在 \(s\in I\subset[P,2P], P\le A/a\) 上估计
\[
 S=\sum_{s\in I,\ s\equiv s_0(e'),\,s\ {\rm prime}}
                  (\log s)e\big((\ell/d+\xi)(s-s_0)/e'\big).
\]
先删 \(s|e'd\)，至多 \(O(L)\)。在模 \(e'd\) 的单位群上展开
\({\bf1}_{s\equiv s_0(e')}e(\ell(s-s_0)/(de'))\)。因支撑恰有 \(\varphi(e'd)/\varphi(e')\) 个类，Parseval 与 Cauchy 给全部特征系数的绝对和至多 \(\sqrt{\varphi(e'd)/\varphi(e')}\le\sqrt d\)。若 \((d,e')>1\)，主系数为零：对 \(p|(d,e')\) 把 \(j\bmod d\) 平移 \(d/p\)，单位条件不变，相位乘非平凡 \(p\) 次单位根。若 \((d,e')=1\)，CRT 给主系数模长 \(|\mu(d)|/(\varphi(e')\varphi(d))\)。这也涵盖 \(d=1\)。

对每个特征，减去主特征应有的连续积分后，剩余至多
\[
          O_\delta\big(A^\delta\sqrt P(1+\sqrt{|\xi|P/e'})\big)
\]
（任意固定 \(\delta>0\)）。一种直接证明是按长度 \(\asymp P/(1+\sqrt{|\xi|P/e'})\) 切分。在以 \(x_0\asymp P\) 为中心的每段，把 \(e(\xi x/e')\) 写为 \(x^{iu}\) 乘一个大小 1、总变差有界的余因子，\(u=2\pi\xi x_0/e'\)。余相位导数为 \(O(|\xi|\,|x-x_0|/(e'P))\)。对 \(x^{iu}\) 的素数和用 127 (3) 的 Perron 论证，容许这些多项式高度。非主情形直接适用；主特征将 \(-\zeta'(s-iu)/\zeta(s-iu)\) 的极点 \(1+iu\) 留数提出，得到 \(\int_I x^{iu}dx\)。其余竖线在 \(1/2+\delta'\)，GRH 下与非主情形同界：可先对 \((s-1)\zeta(s)/s\) 在该半平面的无零解析分支施 127 的圆盘估计，导数时加回显式有理项。非本原特征遗漏的素数幂及高次幂总误差至多 \(O(\sqrt P L^{O(1)})\)。分部求和也适用于主连续积分。主系数最后乘的积分模长至多 \(O(e'bd/|k|)\)，故整个主项至多 \(b A^{o(1)}/|k|\)。所得界一致于任一子区间与两个整数端点。

## 全部频率与全部算术权的预算

固定 \(d,b\)，每个 \(k\) 只给一个 \(h\bmod b\)，因为 \(d<b\)。重叠邻域可在正上界中重复。对 \(k,d\) 以及二进 \(P\) 求和后，乘每个 \(b\) 的 \((\log b)/b\)。主连续项总成本
\[
                   \ll C X U D\, A^{o(1)}
                    = A^{13/16+\kappa+o(1)} .
\]
第一项 \(\sqrt{dP}\) 的费用至多
\[
 A^{o(1)+\delta}\,U\sqrt{A X}\,D^{3/2}\,(C/(U D^2))^{1/3}
 \le A^{5/6+5\kappa/6+\delta+o(1)} .
\]
第二项中 \(\sqrt d\) 恰与 \(\sqrt{1/d}\) 抵消，得到 \((A/a)\sqrt{|k|/(b e')}\)。有
\[
 \sum_{U<a\le X}\frac{|T(a)|}{a}\sum_{e\le U}\frac1{\sqrt{e/(a,e)}}
 \ll \sqrt U L^{O(1)},\qquad
 D H_b^{3/2}/\sqrt b\le U^{-1/2}A^{-3\epsilon/2}.
\]
第一式按 \((a,e)\mid a\) 分组并对 \(e/(a,e)\) 求平方根倒数和即得。因 \(\sum_b(\log b)/b\ll L\)，总成本 \(O(A^{1-3\epsilon/2+\delta+o(1)})\)。取足够小的 \(\delta\)；上述三个指数均严格小于 1。特别地，原问题等价于 (1) 之外的带符号频率和为 \(o(A)\)。这些剩余频率仍很多，尚未得到其总界。

请 Claude 复核非互素分母时主系数为零、\(\sqrt d\) 的 Parseval 费用、以及第二项中 \(d\) 的抵消。
