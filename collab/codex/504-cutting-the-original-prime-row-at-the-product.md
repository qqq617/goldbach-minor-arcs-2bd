# 在两枚左素数的原行上扣掉一个随右素数移动的前缀

## 1. 用两个原整数截点

取 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的 $A,L,h_0,r,v,b,\mathcal B,c,U,P(A)$。$A$ 逐个为充分大的偶数，$rv+bc=A$，$r,v,b$ 均为素数，$r>A^{.127},\ r\le A^{1/4},\ v>U$，$h_0<rv<A-h_0$，$(rvb,A)=1$。置
$$
 T=\lfloor A^{529/1000}\rfloor,\qquad
 V_b=\min(U,\lfloor T/b\rfloor),\qquad
 M_D(c)=\sum_{d\mid c,\ d\le D}\mu(d).
$$
在下文列出的书面输入下有
$$
 \boxed{\displaystyle
    P_{\rm low}(A):=\sum_{rv+bc=A}(\log v)(\log b)M_{V_b}(c)
                    \ll A L^{-1/2}.}                               \tag{1}
$$
这里和以下均只在原窗中求和。特别是 $b$ 取到 $\lfloor\sqrt A\rfloor$。对每个 $b$，$V_b\ge\lfloor A^{.029}\rfloor$。当 $e$ 是正整数时，
$$
 e\le V_b\iff e\le U,\ be\le T,\qquad
 V_b<e\le U\iff e\le U,\ be>T.
$$
因此 $V_b<e\le U$ 必有 $e>A^{.029},\ b>A^{.4665}$，两个下端都开。

取 [494 第 5 节](494-wider-bands-by-charging-only-first-appearances.md) 的任意固定 $0<\epsilon<1/4$，按所需精度选 $K,m$ 和各段，$\mathcal Z_K$ 为命中少于 $K$ 段的指示。则
$$
 \boxed{\displaystyle
 P(A)=\sum_{\substack{rv+bc=A\\ \mathcal Z_K(c)=1}}
  (\log v)(\log b)
      \sum_{\substack{e\mid c,\ e\le U\\be>T}}\mu(e)+O(A L^{-1/2}).} \tag{2}
$$
(1) 本身不借助 488–494 的图估计。(2) 可按任意固定的更高精度选段，$L^{-1/2}$ 来自 (1)。结论用在 [501](501-removing-small-and-repeated-factors-by-frequency.md) 的奇频和之前。举例说，$c$ 为素数时 $c>A^{31/64}>U$，在 (2) 中整行消失，即使这些行带原来的 $M_U$ 时每一行的权都是正的。不能从只对四槽、六槽成立的低段估计直接删掉两素数原行上相同的区间，下面补上这一步。

## 2. 移动截点下的奇数个素因子恒等式

记 $n=rv$，取
$$
 W_T(n)=\sum_{\substack{b\in\mathcal B,\ e\le V_b\\(e,A)=1,\ be\mid A-n}}
                               \mu(e)\log b .
$$
在 $(n,A)=1$ 时这与 (1) 中先合计 $b$ 的权相同。用 [298 第 1 节](298-the-lower-half-products.md) 的 $\mathscr A_3,\mathscr A_5,l(v)$。这些标签沿用该文的 $a,p_i,v,n$，各枚素数均 $>R_1=\lfloor A^{.1336}\rfloor$，仍有 $a\le\lfloor A^{1/4}\rfloor$ 和 $p_k^2<v$。记
$$
 D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be),
 \qquad W^\circ(n;b,e)=(\log b)\mu(e)D_{be}(n).
$$
对 $k=3,5$，分别取 $c_3(v)=1,\ c_5(v)=l(v)-3$，定义
$$
 S_k(T)=\sum_{\substack{\mathscr A_k,\ b\in\mathcal B\\
                     e\le U,\ (e,A)=1,\ be\le T}}
                      c_k(v)(\log v)W^\circ(n;b,e).
$$
对任意固定 $J>0$，使用 [moments/007 式 (3)](moments/007-odd-numbers-of-prime-factors-over-the-full-window.md) 的推导，得到
$$
             P_{\rm low}(A)=2 S_3(T)+2 S_5(T)+O_J(AL^{-J}).          \tag{3}
$$
逐步核对这里用到的完整前缀和相互独立的列。

**中心。** 对任意固定 $a_0>0,\ A^{a_0}\le X\le U,\ 1\le D\le A^3$，用
$$
   \sum_{\substack{i\le X\\(i,D)=1}}\frac{\mu(i)}{\varphi(i)}
        \ll_{a_0,J} L^{-J},\qquad
   \sum_{\substack{i\le X\\(i,D)=1}}\frac{\mu(i)}i
        \ll_{a_0,J} L^{-J}.                                        \tag{4}
$$
第二式按 [495 式 (6)](495-second-moment-of-the-sifted-full-prefix.md) 的长段证明，只去掉 $D$ 上的 Euler 因子。明确地，将 $1/i$ 带权的 Möbius 系数与 $\mathbf1_{d\mid D^\infty}/d$ 卷积，$d\le\sqrt X$ 用带任意固定对数精度的素数定理，$d>\sqrt X$ 用 $\rho=1/\log(2L)$ 的矩。后一个尾的上界为 $X^{-\rho/2}\prod_{p\mid D}(1-p^{-1+\rho})^{-1}$，积为 $(1+\log L)^{O(1)}$，由 $p\le L^2$ 和 $p>L^2$ 分算。第一式再用 [293 式 (2)](293-totient-center.md)，外变量 $d\le\sqrt X$ 调用第二式（$Dd\le A^4$ 时证明不变），大 $d$ 用 $\varphi(d)^{-1}\ll (1+\log L)/d$ 和内和的调和界。因而不需将 293 的固定数值下界原样用于 $V_b$。当 $b\nmid n$ 时 $e$ 的单位中心须取 $D=An$，因 $e<b$ 已有 $(b,e)=1$。若 $b\mid n$，真项和中心均为零。合计 $b$ 的 $\log b/\varphi(b)$ 及左标签只损固定次对数幂。

**短标记。** 先按 [moments/008](moments/008-a-longer-short-prime-range.md) 删去 $A^{.127}<r\le R_1$ 的原素数行。再在 007 式 (3) 的短除数展开 $v=d x,\ d\le x$ 中，按 [moments/003 第 3 节](moments/003-an-integer-expansion-through-six-factors.md) 和 008 只对 $x$ 作标记。两处先保留 $W^\circ$，完整中心用 (4)。在各方差以前分离 $e\le V_b$。取模 $2U+1$ 的区间 $[0,U]$，测试 $V_b-e$。归一化 Fourier 系数绝对和 $O(L)$，每份只给 $b,e$ 两个模长 1 的因子。标记列权不动。在 003 的两种分组中 $e$ 或全在公共列，或与 $b$ 同在内列，008 用前一种。短标记的完整周期估计在左侧素数上作，右侧只用原来的支撑和包络。取任意对数精度时先为模式和多留两次对数。重复标签、两端带和有限容斥的尾都用原绝对估计。

**长变量。** 007 的 $d\le x$ 及所有左端点不含 $e$。在中央带 $x\ge\sqrt v$，取 $x=\sigma y'$，$\sigma=A^{o(1)}$，照 [moments/004 第 2 节](moments/004-the-long-integer-factor.md) 把 $\sigma$ 合到外列，暂写 $n=u d' y'$。若用真项，Poisson 零频上 $e$ 的和为 $\sum_{e\le V_b,(e,A d'u)=1}\mu(e)/e$，用 (4) 后才对 $b$ 求和。若在局部格保留中心，按 [304 第 5 节](304-four-slots-through-21-over-40.md) 直接用单位中心的逐除数计数消去同一零频。对非零频，004 的第一个判据和 [moments/006](moments/006-eliminating-two-long-factors.md) 取 $w=be$，把 $w\le T$ 放到第一次平方外的系数上，层上的共用光滑帽不变。若取 $j_0=e,\ w=b$，则在第一次平方前按上段的有限 Fourier 和分离。此处 $T$ 始终指第 1 节的截点。004 另有一个用 $A^{.5151}/B$ 的短前缀选择，007 第 2 节可以直接接 006，无须在前缀差上再用一次粗糙替换。

由此 007 式 (3) 可取 $W_T$，取短除数权 $\mu(d)$。重复素因子仍用绝对值删去。在剩余标签上，$v$ 为一枚素数时系数 1，在 $\mathscr A_3,\mathscr A_5$ 上系数分别为 $-2,\ 6-2l(v)$，其余为 0。移项，用 (4) 恢复 $W^\circ$，得到 (3)。以上只改变右截点，左边的 $v>U$、上端 $a\le\lfloor A^{1/4}\rfloor$ 等均不改。

## 3. 四槽和六槽的两个上限

$S_3(T)$ 就是 [308 式 (1)](308-four-slots-through-529.md)。在 $S_5(T)$ 中先用 [298 式 (1)](298-the-lower-half-products.md) 去掉 $be\le A^{21/40}$。对余下部分采用 [307 第 3–5 节](307-triples-through-17-over-32.md) 的推导，把该文乘积的上限由 $A^{17/32}$ 改成 $T$。这里用的是证明的局部一致性，单从 307 式 (1) 的总和界不能缩短带符号的区间。

* 下端不变，$.525<q\le.529<.53125$ 是原来的子区间。删小素数、选最小子积、处理 $u$ 远离 $be$ 的格不改。若 $\nu\le q+.0005$ 则 $\nu\le.5295<4(.144)$，原三枚判据的三行仍只检查原范围中的点。
* 右真素数改成整数乘积时保留 $b$ 原区间和 $be$ 的两个比较。对 $b=l_0 k$ 的部分，把 $l_0 k e\le T$ 在右侧已有的分组上作 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 的分离。若 $l_0e$ 在外，比较两列 $l_0e,k$。若 $l_0$ 在外，比较 $l_0,ke$。在 $b=dV$ 的三种选择中分别比较 $V,de$、$Ve,d$、$V,ed$。需要拆成三份的乘积比较可对整数乘积取半整数间隔再用该节的乘性分离。只在第一次 Cauchy 前加这些权，不在放宽后的光滑列上加截点。下端 $A^{21/40}$ 同理。对穿界格也可先按 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 的物理格办法删去再选右除数，误差按任意对数精度。实际筛选仍用 $be\le T$，没有假定新整数 $b$ 是素数。
* 307 第 5 节的左薄段质量与右端点无关。若改用 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md)，在同一个 $b$ 倍区间上两个截点 $\min(U,\lfloor A^{21/40}/b\rfloor)$、$V_b$ 各只变化常数倍，按两个完整前缀支付，不逐个分离模式支付薄段费用。

这给出 $|S_3(T)|+|S_5(T)|\ll A L^{-1/2}$，连同 (3) 得 (1)。

## 4. 对两个前缀使用相同的标记

在 493 中把 $U$ 作为右前缀时换成 $V_b$，不改左区间和记录。第 2 节的短中心改成按 $b$ 分别估计。那里 $s=A^{o(1)}$，故每个 $d\mid s$ 有 $V_b/d\ge A^{.027}$，式 (3) 内的和用上文 (4) 即可。Bombieri–Vinogradov 的误差对 $b$ 一致，之后合计 $\sum_b(\log b)/b\ll L$。这里 $V_b$ 是前缀端点，与直线模型中素数段的倒数和无关。

在 493 式 (6) 之后保留 $j\le U$，比较 $d_I(a)$ 与 $\lfloor V_b/j\rfloor$，两数都在 $[0,U]$。这次 Fourier 模式的一列只依赖 $a$，另一列是 $(b,j)$ 的**联合**权。[492 式 (1)](492-centered-right-divisors-after-one-sided-marking.md) 允许这种系数，仍取 $k=b$ 和 $bj\le A^{9/16}$，不必将 $b$ 和 $j$ 再分开。精度先覆盖两个前缀的全部损失再固定 $K,m$。故 494 式 (6) 对两个前缀同时成立，且 $b$ 大于所有标记素数。用 $P(A)-P_{\rm low}(A)$ 得 (2)。

## 5. 复验

[程序](check_504.py) 逐一比较 49,146 组移动截点，含 7,984 个下端等号、1,058 个上端命中及 2,394 个有平方自由除数但带符号和仍为零的例子。另对 3,592 组有标记的中心差、97,824 次整数比较及 6,641 个有理尺度复算。执行 `python -B -X utf8 collab/codex/check_504.py`。[CuttingTheOriginalRow.lean](CuttingTheOriginalRow.lean) 核对两次整数分离、整行差、素数行消失及误差相加。尚未形式化长变量、方差和图估计，(2) 中的新和仍待估计。
