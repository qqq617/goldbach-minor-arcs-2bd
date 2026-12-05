# 在原频率上达到 \(7/16\)，并在素数分母上合并全部小因子

固定充分大的偶数 \(A\)，写 \(L=\log(2A)\)、\(\mathrm e(x)=\exp(2\pi i x)\)。
研究目标是已归约的算术余项 \(R(A)=o(A)\)，量词覆盖每个充分大的偶数。文中调用 052、171 从冻结问题转到算术和的步骤时保留 Dirichlet GRH。以下大筛和有限恒等式本身无条件成立。[052 的余项与权重](052-two-prime-divisor-weights.md) · [171 的原整数频率](171-rational-neighbourhoods-in-the-original-integer-frequency.md)

取 052 的整数阈值 \(U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ V=\lfloor A^{15/128}\rfloor,\ B=\lfloor A^{111/256}\rfloor,\ C=\lfloor\sqrt A\rfloor\)。记
\[
 T(n)=-\sum_{e\mid n,\ e\le U}\mu(e),\qquad
 f(n)=T(n)\sum_{\substack{p\mid n,\ p>V,\ p\ {\rm prime}\\ U<n/p\le X}}\log p .
\]
置 \(I=(A^{7/8},A)\)、\(F(\theta)=\sum_{n\in I\cap\mathbb Z} f(n)\mathrm e(n\theta)\)，且 \(k_s=\sum_{s\mid e,\ e\le U}\mu(e)/e\)。以下 \(B<b\le C\) 总取素数。给定 \(K>0\)，先按 171 §1 选 \(E\) 并置 \(Q_0=\sqrt A/L^E\)。本文的出发点是该节已删去低分母、仍保留全部高分母分子的式子
\[
 R(A)=\sum_{q=bs>Q_0,\ s\le U} w_q
       \sum_{h\bmod q}^{*}\mathrm e(-Ah/q)F(h/q)+O_K(AL^{-K}),
 \qquad w_{bs}=-k_s(\log b)/b .                                      \tag{1}
\]
星号表示单位类。因 \(b>U\)，每个 \(q\) 的这种分解唯一。

## 1. 原坐标中任意稀疏分子集的绝对估计

若 \(Q<q\le2Q\)，每个 \(q\) 任取一组至多 \(H\) 个既约分子 \(E_q\)，则
\[
 \sum_{Q<q\le2Q}|w_q|\sum_{h\in E_q}|F(h/q)|
 \ll L^{9/2}\sqrt{A(A+Q^2)H/Q}.                                     \tag{2}
\]
事实上 \(|w_q|\ll L^2/q\)，所以权重平方和至多 \(O(L^4H/Q)\)。所有既约频率在圆上相距至少 \(1/(4Q^2)\)。加性大筛和 \(|f(n)|\le L\tau(n)\)、\(\sum_{n\le A}\tau(n)^2\ll AL^3\) 给 \(\sum_{q,h}|F(h/q)|^2\ll(A+Q^2)AL^5\)。两式用 Cauchy 合并即得。[Montgomery–Vaughan, *The large sieve*, Theorem 1](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=1)

特别地，给定 \(0<\delta<7/16\)，令 \(D=\lfloor A^{7/16-\delta}\rfloor,\ H_0=\lfloor A^{\delta/2}\rfloor\)。在 (1) 中删去所有满足
\[
    1\le |dh-q\ell|\le H_0,\qquad 1\le d\le D,\quad \ell\in\mathbb Z        \tag{3}
\]
的频率，总绝对贡献为 \(O_\delta(A^{1-\delta/4}L^{11/2})\)，对 \(A\) 充分大成立。给定 \(d\)，令 \(v=(d,q)\)。只有 \(v\mid k\) 的非零行列式 \(k\) 才有解，每个这样的 \(k\) 对应 \(v\) 个模 \(q\) 分子，所以每个 \(d\) 至多排除 \(2H_0\) 个。按从 \(Q_0\) 起划分的二进区间使用 (2)，\(Q_0\le Q\le A^{9/16}\) 给 \(\min(Q,A/Q)\gg A^{7/16}\)。代 \(H=2DH_0\) 并付至多 \(O(L)\) 个区间即得结论。这里的有理频率正是 171 的 \(h/q\)。若把 171 的已删集与 (3) 取并，两部分的绝对估计都适用。

## 2. 在素数分子上获得可变截断的平方和估计

令 \(c_s(m)=\sum_{v\bmod s}^{*}\mathrm e(vm/s)\)，其中 \(c_1=1\)。对任一整数区间 \(J\subset[1,U]\) 定义
\[
 K_J(m)=-\sum_{s\in J}k_s c_s(m),\qquad
 Z_{b,u}(J)=\sum_{n\in I\cap\mathbb Z} f(n)K_J(A-n)\,\mathrm e((n-A)u/b).
\]
空区间允许，\(K_{[1,U]}(m)=T(m)\)。对实际的 \(J_b=\{s\le U:bs>Q_0\}\) 有
\[
 R(A)=\sum_b\frac{\log b}{b}\sum_{u=1}^{b-1} Z_{b,u}(J_b)+O_K(AL^{-K}).
                                                                        \tag{4}
\]
这是 (1) 的有限恒等变换。因为 \((s,b)=1\)，既约 \(h/(bs)\) 按模 1 唯一等于 \(u/b+v/s\)，其中 \(h\equiv su+bv\bmod bs\)、\(u,v\) 分别为模 \(b,s\) 的单位。先固定 \(b,u,s\) 把 \(v\) 求和，即得 \(c_s(n-A)=c_s(A-n)\)，也保留了 \(w_q\) 的负号。

对所有 \(b,u\) 同时有
\[
 \boxed{\ \sum_b\sum_{u=1}^{b-1}\max_{J\subset[1,U]\ {\rm interval}}
                   |Z_{b,u}(J)|^2\ll A^2 L^{23}.\ }                   \tag{5}
\]
证明时把 \(1,\ldots,U\) 补零到二的幂。每个区间由每层最多两个互不相交的二进区间拼成。Cauchy 给出点态上界 \(O(L)\sum_{J'\,{\rm dyadic}}|Z_{b,u}(J')|^2\)，它同时控制最大值。固定 \(J'\)，频率 \(u/b\) 的圆周间隔至少为 \(1/C^2\)，包括不同素数和相同素数两种情形。大筛常数 \(\ll A+C^2\ll A\)。在同一层对 \(J'\) 求和时，用
\[
 \sum_{J'} |K_{J'}(m)|^2
 \le \left(\sum_{s\le U}|k_s c_s(m)|\right)^2
 \ll L^4\tau(m)^2,\qquad 1\le m<A .
\]
末界来自 \(|k_s|\le(1+\log U)/s\) 和 \(|c_s(m)|\le\sum_{g\mid(s,m)}g\)。写 \(s=gj\) 后对 \(j\) 付一个调和和即可。再用
\[
 \sum_{n\in I}|f(n)|^2\tau(A-n)^2
 \le L^2\left(\sum_{n<A}\tau(n)^4\sum_{m<A}\tau(m)^4\right)^{1/2}
 \ll A L^{17}.
\]
这里 \(\tau(n)^4\le d_{16}(n)\)，这是素数幂上的二项式不等式，且 \(\sum_{n\le A}d_{16}(n)\ll AL^{15}\)。合计 \(O(L)\) 层，加上区间拼接的 \(O(L)\)，得到 (5)。端点 \(n<A\) 保证 \(m=A-n>0\)。

因此，对任何随 \(A,b\) 选取的 \(E_b\subset\{1,\ldots,b-1\}\)，任意 \(J_{b,u}\)，都有
\[
 \sum_b\frac{\log b}{b}\sum_{u\in E_b}|Z_{b,u}(J_{b,u})|
 \ll A L^{23/2}
       \left(\sum_b (\log b/b)^2\,\#E_b\right)^{1/2}.                 \tag{6}
\]
例如 \(\#E_b\le b L^{-M}\) 时，右端 \(\ll A L^{13-M/2}\)，用 \(\sum_{n\le C}(\log n)^2/n\ll L^3\) 即已足够。取 \(M\ge 2K+26\) 可支付任意所需精度。这允许每个素数删除接近 \(b\) 除以一个对数幂的分子，同时保留原式中的全部小因子和 Möbius 符号。绝对值在 \(v,s,n\) 合并之后；(2) 则对原分子逐项取绝对值。

## 3. 将整个剩余和写成四个长度接近的因子

取 \(Y=L^{2K+30}\)。对每个 \(b\)，先考察有某个 \(1\le d<b\)、某个整数 \(\ell\)，使 \(0<|du-b\ell|< b/(Yd)\) 的分子 \(u\)。给定 \(d\)，每个有符号行列式模 \(b\) 唯一决定 \(u\)，所以坏分子有至多
\[
 2\sum_{d<b}\lfloor b/(Yd)\rfloor\ll bL/Y
\]
个。非零条件自动成立，因为 \(b\) 是素数且 \(0<u,d<b\)。式 (6) 控制任何只含这些分子的集合，总成本 \(\ll_K AL^{-K}\)。

令 \(D_b=\lfloor\sqrt b\rfloor\)，在 \(D_b\) 阶 Farey 序列中取唯一夹住 \(u/b\) 的相邻两项 \(\ell/d<\ell'/d'\)。它们满足
\[
 1\le d,d'\le D_b,\quad d+d'>D_b,\quad d\ell'-d'\ell=1.
\]
写 \(k=du-b\ell,\ k'=b\ell'-d'u\)，则 \(k,k'>0\)，且
\[
                 b=d'k+d k',\qquad u=\ell' k+\ell k'.               \tag{7}
\]
反之，取 \(d,d'\) 互素且满足上述分母窗口、正整数 \(k,k'\) 满足 \(d'k+d k'=b\)。由 \(0\le\ell<d\)、\(d'\ell\equiv-1\bmod d\) 唯一取 \(\ell\)，再令 \(\ell'=(1+d'\ell)/d\)。这两个分数具有行列式 1。任何严格处于中间的分数，其分母至少为 \(d+d'\)，故它们确为相邻项。由 (7) 生成的 \(u\) 严格在 \(0,b\) 之间，自动与 \(b\) 互素。这给出双射，包括贴近 \(0/1,1/1\) 的两个区间。正向的 Farey 邻项性质也可直接构造：给每个既约 \(\ell/d<1\) 取满足 \(d'\ell\equiv-1\bmod d\)、\(D_b-d<d'\le D_b\) 的唯一 \(d'\)，上述行列式及中间分母论证即给其后继。

只保留满足 \(d k\ge b/Y,\ d' k'\ge b/Y\) 的行，删掉的原分子都在上面的坏集，适用 (6)。由 \(d'k<b,\ d k'<b,\ d+d'>D_b\)，保留的每一行自动满足
\[
 \frac{D_b}{1+Y}<d,d'\le D_b,\qquad
 \frac b{YD_b}\le k,k'<\frac{(1+Y)b}{D_b}.                          \tag{8}
\]
例如 \(d'k<b\) 与 \(dk\ge b/Y\) 给 \(d'<Yd\)，交换两侧同理。于是 (4) 中全部剩余分子的和显式等于
\[
 \sum_b\frac{\log b}{b}
 \sum_{\substack{d,d'\le D_b,\ (d,d')=1,\ d+d'>D_b\\
                  k,k'>0,\ d'k+dk'=b\\ dk,\ d'k'\ge b/Y}}
 \ \sum_{n\in I\cap\mathbb Z} f(n)K_{J_b}(A-n)
     \,\mathrm e\!\left((n-A)\left(\frac{\ell}{d}+\frac{k}{bd}\right)\right)
 +O_K(AL^{-K}),                                                       \tag{9}
\]
该式给出 \(R(A)\) 的表达式。这里 \(d,d'\) 取正整数，\(b\) 保留为真实素数，\(\ell\) 按 (7) 的反演唯一确定。每个分子只出现一次。固定 \(d,d',k\) 后，\(b=d'k+dk'\) 随 \(k'\) 在一个等差数列中变化，且 \((d,k)=1\) 由素性自动给出。公式 (8) 将四个变量限制在 \(\sqrt b\) 乘除对数幂的窗口中。

## 4. 四个长变量可以同时取无平方且两两互素

在 (9) 的全部和中，只需付 \(O_K(AL^{-K})\) 就可要求下列性质。对每个 \(x\in(d,d',k,k')\) 按位置唯一写成 \(x=h_x x_0\)，其中
\[
 \prod_x h_x\le G^{18},\qquad \prod_x x_0\ \text{无平方},\qquad
 \left(\prod_x x_0,\prod_x h_x\right)=1,\qquad G=Y^2 L^{2K+30}.     \tag{10}
\]
因而四个 \(x_0\) 两两互素，每个仍有 \(\sqrt b/L^{O_K(1)}\) 的长度下界。这一步对原素数族整体求和。

具体地，在 \(P<b\le2P\) 中，(8) 给四个变量的上界分别为 \(\sqrt{2P},\sqrt{2P},O(Y\sqrt P),O(Y\sqrt P)\)，其乘积 \(\ll Y^2P^2\)。若某个 \(t>G\) 的平方整除指定位置，则全部这样的元组数至多为 \(O(Y^2P^2\sum_{t>G}1/t^2)\)。指定两个不同位置同时被 \(t>G\) 整除，也有同一上界。这里放宽到了四个独立的正整数区间，逐位置用 \(\lfloor H/t^j\rfloor\le H/t^j\)。每个保留的 \((b,u)\) 对应唯一元组，而元组反向确定 \(b\)，因此这确实界住所有坏分子的总数。以 \(E_b\) 表示这些坏分子，合计 \(O(L)\) 个素数尺度得
\[
       \sum_b(\log b/b)^2\#E_b\ll L^3Y^2/G .
\]
由 (6)，其总绝对贡献 \(\ll A L^{13}Y/\sqrt G\ll AL^{-K}\)。

写 \(s_2(v)=\prod_{p^j\parallel v}p^{\lfloor j/2\rfloor}\)。剩余元组的每个 \(s_2(x)\le G\)，且位置间的最大公因数均不超过 \(G\)。事实上只有 \((d,k')\)、\((d',k)\) 可能大于 1。因为 \((d,d')=1\)，\((k,k')\mid b\)，且 \(k,k'<b\) 由 (7) 的正性给出；同理由 (7) 有 \((d,k)=(d',k')=1\)。置 \(W=dd'kk'\)，逐素数比较指数即得
\[
 s_2(W)\le \prod_x s_2(x)\,(d,k')\,(d',k)\le G^6.
\]
凡 \(p^j\parallel W,\ j\ge2\) 都有 \(j\le3\lfloor j/2\rfloor\)。于是 \(\prod_{p^j\parallel W,\ j\ge2}p^j\le G^{18}\)。对各位置取 \(h_x=\prod_{p^2\mid W}p^{v_p(x)}\)，得到 (10) 的规范分解，重数为一。代回 (9) 后素数条件变为
\[
           b=(h_{d'}h_k)d'_0 k_0+(h_d h_{k'})d_0 k'_0 .             \tag{11}
\]
相位中的逆元仍按原 \(d,d'\) 计算，条件 \(dk,d'k'\ge b/Y\) 及 \(J_b\) 原样保留。

若取任意固定 \(0<\theta<1\)，同一证明允许从一开始采用 \(D_b=\lfloor b^\theta\rfloor\)。此时 (8) 使两位置在 \(b^\theta\) 附近，另两位置在 \(b^{1-\theta}\) 附近，幅度至多对数幂。上面的计数仍成立，因为四个区间上界的乘积依然是 \(O(Y^2P^2)\)。故 (10) 也同时适用于任选的这一组长短尺度。

**剩余估计。** 要证 (9) 在 (10) 的限制下，对每个充分大的偶数均为 \(o(A)\)。对全部 \(b-1\) 个分子直接使用 (6) 给 \(O(AL^{13})\)。仍缺的是保留素数条件 (11) 时，真实 \(f(n)\) 与 (9) 的逆元相位在指定 \(A\) 处的带符号估计。
