# 六枚左素数的互补三元组，覆盖到 $be\le A^{1099/2000}$

## 1. 结论与先后次序

沿用 [298 第 1 节](298-the-lower-half-products.md) 的全部整数条件，包括 $U=\lfloor A^{1/16}\rfloor,\ \mathcal B,\ \mathscr A_5,\ l(v),\ L=\log(2A)$ 和 $n=av$。在本文指明的色散和谱估计下，对每个充分大的偶数 $A$ 有以下书面结论
$$
 \boxed{\displaystyle
 \left|\sum_{\substack{\mathscr A_5,\ b\in\mathcal B,\ 1\le e\le U,\ (e,A)=1\\
                     be\le A^{1099/2000}}}
 (l(v)-3)(\log v)\, W^\circ(av;b,e)\right|\ll A L^{-1/2}.}          \tag{1}
$$
这里 $W^\circ(n;b,e)=(\log b)\mu(e)(\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be))$。本篇只改动 [308 式 (8)](308-four-slots-through-529.md) 中 $\gamma_5$ 的值。

由 [307 式 (1)](307-triples-through-17-over-32.md)，只须处理
$$
  17/32<q=\pi+\eta\le .5495,\qquad
   (\pi,\eta)=\log_A(b,e),\qquad .46875<\pi\le.5,\quad
                  .03125<\eta\le.0625 .
$$
将六枚左素数的指数从小到大记作 $x,y,z,t,u,w$。先去掉重复素数、$\min(n,A-n)< A/L^{C_0}$ 及左端点穿格的费用，如 298、[306 第 2 节](306-three-right-groups-in-the-high-range.md)。故 $.99999\le x+y+z+t+u+w\le 1$。所有选择以有实际整数标签的格内代表点为准，可容许一致 $o(1)$ 的尺度扰动。

以下只需在三组互补三元组中用到靠近平分的情形。先在左格和 $b$ 倍区间上，对每组以两积中较大的为 $a_+$。凡不能保证 $a_+/b\ge L^{B_*}$ 的整个块，均有 $a_+,b$ 在 $\sqrt A$ 两侧的固定对数幂内，因为 $a_+\ge\sqrt n$。这种块的并按 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md) 取两个前缀之差，$E_b=\min(U,\lfloor A^\gamma/b\rfloor)$，$\gamma=17/32,1099/2000$，总费用 $O(A L^{-1/2})$。这是还没对 $e$ 按其他条件选行时的操作。其余块按 306 去掉 $be$ 两端穿格误差。取各格所需的任意对数精度后才取 $B_*$，它不决定物理格总数。$l(v)$ 的比较和 $\log v$ 的分离同 298。

用 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md) 去掉 $x\le.1379$ 的格，因 $-2+7/96+2q+6x\le-.00068$。余下各格均有 $x\ge.1379$。

## 2. 允许 $D>M$ 的整模判据

在 [013 第 3 节](moments/013-the-smallest-left-product-above-the-midpoint.md) 的整模方差中，取三枚互相独立的左素数的乘积 $ds$，其中最小的一枚为 $s$。余下乘积为 $m$，尺度为 $N=DS,\ M$，$MN\asymp_{\log}A$。仍假设所有左素数均大于 $A^{.1336}$，与 $A$ 互素。令 $\nu,\sigma$ 为 $ds,s$ 的指数。可用以下条件
$$
 \begin{gathered}
 17/32\le q\le 9/16,\quad q+.0002\le\nu\le .6,\qquad
       .1336\le\sigma\le\nu/3,\qquad \nu-\sigma+q\le.9998 .
 \end{gathered}                                                       \tag{2}
$$
证明用 [278 式 (4)–(8)](278-the-whole-large-third-prime-range.md)。给定块后固定辅助素数尺度
$$
 R=A^{r_0},\qquad r_0=(2\nu-\sigma-1)_+ + .0001 .
$$
设 $Q\asymp be,\ F=N/Q,\ H=L^4 Q/M$，记 $f_*=\nu-q,\ h_*=\nu+q-1$。由 (2)
$$
 \begin{gathered}
 .0001\le r_0\le.0666,\quad f_*\le.06875,\quad
 f_*-r_0\ge.0001,\quad \sigma+r_0\le.2001,\quad
 f_*+r_0\le\nu-\sigma-.2,\\
 h_*-\sigma\le-.0002,\quad
 f_*-r_0+h_*/2-\sigma\le-.03 .
 \end{gathered}                                                       \tag{3}
$$
最后一式用 $f_*+h_*-\sigma=2\nu-1-\sigma\le r_0-.0001$ 和 $h_*\ge.0625$。

逐步核对这项改动。

* 在第一次 Cauchy 前按模辅助素数的单位类分组。$QR/N$ 有幂节省，故完整周期的大筛、相同短变量、撤去辅助素数与模数互素的误差照 278 第 2 节。混合项仍用 $\sqrt N/M$。所有差商绝对值 $\ll F$，小于每一枚左素数，故互素性及过大平移公因子的去除同 013。取其中的 $\xi=10^{-6}$。
* 写非零差商为 $\pm\delta g r$，$r$ 为辅助素数，$g\asymp G\ll F/(\delta R)$。第二次 Cauchy 后，令 $\ell=(r,r'),\ v_1=r/\ell,\ v_2=r'/\ell,\ v_i\asymp T$，$T$ 取 $1$ 或 $R$。指定余类的模数 $g[r,r']\ll F R\ll D$，故 (3) 足以原样计算对角。由于 $H\ll S$，差值 $v_1 h s'-v_2 h' s=0$ 时 $s=s'$。由 278 式 (6)，该项相对费用至多
$$
       A^{o(1)}\frac{D}{M R T}\le A^{-.0001+o(1)} .
$$
  这里直接利用 $R$ 抵消 $D/M$，没有假定 $D\le M$。
* 差值非零而补全频率为零时，用 $H^2/(DS)$，指数至多 $-.275$。非零补全频率长度 $\ll_{\log} G R T S$，差值长度 $\ll K_0=16H T S$。层为 $v_1v_2ss't_*$，$t_*\mid g[r,r']$，与 $A$ 互素。两列长度除以层分别由 $F/(TS),\ \delta H/(TS)$ 控制。相同 $s$ 的非零差值用 $G\sqrt H\ll S$，这是 (3) 末式。其余同 278，使用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的二阶输入。含小频率修正的相对费用为
$$
   \ll A^{7/64+o(1)}\frac{H R^{3/2}\sqrt{FS}}D
                         (1+K_0^{7/64}/\sqrt H).
$$
  两项指数分别至多
$$
    7/64-1+(\nu+q)/2+1.5(\sigma+r_0)\le-.0092,\qquad
    7/64-1/2+1.5(\sigma+r_0)+(7/64)(h_*+\sigma+r_0)\le-.05 .
$$
  开平方后仍可付 $A^{2\xi}$ 的余类代价。故 (2) 给任意对数精度。原 $be$ 的联合标签及中心按 013 处理。此处的 $r_0$ 只在固定格与倍区间上选一次。

现在取 $\nu=t+u+w,\ \sigma=t$。有 $\nu\le.5863,\ \nu-t+q\le.9979$。故只余
$$
                      t+u+w\le q+.0002\le.5497 .                      \tag{4}
$$

## 3. 从三组互补积选出两对

依次检查
$$
 (y+t+w,\ x+z+u),\quad (x+t+w,\ y+z+u),\quad
                          (x+z+w,\ y+t+u).
$$
令 $\nu$ 为任一组较大者，$\lambda$ 为较小者。若 $\nu\le.5185$，先在 $\lambda\ge\pi+.00001$ 时用 [298 式 (2)](298-the-lower-half-products.md)，因 $\lambda\le.5$。否则 $\pi\ge 1-\nu-.00002$。在 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 取 $j=1,\ \rho=\eta,\ \tau=\sigma+\eta$，$\sigma$ 为较大一组中最小的指数。由 $\sigma\in[.1379,\nu/3]$，有 $\tau\le.23534$，三项依次满足
$$
 \begin{gathered}
  1.5(\nu+\eta)-1\le-.128,\qquad
  3\nu-\pi+\eta-1-\sigma\le-.0013,\\
  \nu+\eta+1.5\tau-1+7/192+2(1/4-\tau)/3\le-.019 .
 \end{gathered}
$$
差商的对数比分离由第 1 节保证。

因此三组中每个和都在 $[0,.4815]$ 或 $[.5185,1]$ 里。由 (4) 和排序
$$
  y-x\le.03452,\qquad t-z\le.0332,\quad
      .15009\le z\le t\le.18324,\qquad y+t+w\ge.49999 .
$$
第二式用 $3(t-z)\le(t+u+w)-(x+y+z)$。所以 $y+t+w$ 在大的一边。先把 $y$ 换成 $x$，再把 $t$ 换成 $z$，两步都不足以越过 $.037$ 的空档，于是 $x+z+w\ge.5185$。置
$$
             B=z+w,\qquad C=x+y.
$$
有
$$
 \begin{gathered}
   .358\le B\le .39961,\qquad B-.09941\le C\le(1-B)/2,\\
           2B-.5497\le w\le .24952.                                  \tag{5}
 \end{gathered}
$$
确实 $y+t+u\le.4815$ 给 $x\le.1605$，$z\le.5497-B$ 给 $C\ge.99999-.5497-z$ 以及 $w$ 的下界。这样得到的两对互不交叠。

## 4. 换掉右侧素数

指定一枚左素数，指数 $a_*$，并置 $F_0=\lfloor A^{f_0}\rfloor$。在 (5) 上按以下规则选取
$$
 (a_*,f_0)=
 \begin{cases}
 (t,.148),& B\le .3876,\\
 (w,\max\{.148,q-B+.0002\}),& B>.3876 .
 \end{cases}                                                         \tag{6}
$$
第一行 $a_*\ge.15009$，第二行 $a_*\ge.2255,\ f_0\le.1621,\ f_0+\eta\le a_*-.0009$。两行均有 $3f_0\le\pi-.0007$。对第二行的可变选择，这是 $2q+\eta-3B+.0006\le-.0007$。

按 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 作粗糙截断与容斥，处理 $\mathbf1_{P^-(b)>z_0}M_{F_0}(b)$，$z_0=\exp(L/(\log(2L))^2)$。记 $b=l_0 k,\ j_0=\log_A l_0\le f_0+o(1)$，$k$ 取光滑逼近。$j_0\le.07$ 时，两行均取公共模数 $l_0 e$。它小于短列固定幂。[279 式 (9)](279-removing-the-shift-primes-before-completion.md) 的平方比值指数
$$
            -1+7/64+1/4+2a_*+j_0+\eta\le-.008 .
$$

$j_0\ge.07$ 时按 [295 式 (6)](295-two-cusp-product.md)。
* (6) 第一行取公共模数 $l_0$，$e$ 留在里面，按 [292 式 (3)](292-inner-divisor.md) 约出公因子。平方比值指数
$$
    3a_*+4\eta+j_0-1+(.5-2a_*-2\eta)_+
                   +(a_*+\eta+2\pi-2j_0-1)_+\le-.04 .
$$
* 第二行仍用公共模数 $l_0e$，平方比值指数
$$
    3a_*+\eta+j_0-1+(.5-2a_*)_+ +(a_*+2\pi-2j_0-1)_+\le-.02 .
$$

逐个展开正部即得。$K$ 为 $k$ 的长度尺度，指数至少 $.30665$。公共模数含 $e$ 时，$H_0$ 的指数为 $a_*+q+\pi-j_0-1$，在两行均至少 $.0634$。第一行的早段还可用 $a_*\ge.15009$ 和 $j_0\le.07$。若 $e$ 在内，$H_0$ 的指数为 $a_*+2q-j_0-1\ge.06459$。$H_0/K$ 在两种情形分别有指数 $a_*+q-1$ 和 $a_*+q+\eta-1$，均小于 $-.2$。完整周期、混合项及平移素因子的去除同 306–307。故可换成 295 式 (7) 的 $-C_{F_0}(b)$，保留同一 $D_{be}$。

## 5. 三种分配

按 307 第 4 节的除数选择与标签分离，写 $b=dV,\ f_0\le\delta=\log_A d\le\pi/2$。这是在每个原格内选择，包括所有右侧修正项。用 [307 式 (3)](307-triples-through-17-over-32.md)，其中该文的 $u$ 是本节选出的两枚左素数之积，$N$ 为其尺度，$be=l r_0 s_0$。以下 $r_0$ 表示右除数。记 $\beta=\log_A(N r_0),\ \sigma'=\log_A s_0$。依次使用

|条件|$\log_A N$|$(l,r_0,s_0)$|$(\beta,\sigma')$|
|---|---|---|---|
|$\delta\le q-B+.0001$|$B$|$(V,1,de)$|$(B,\delta+\eta)$|
|其余且 $2B+\delta\le.9998$|$B$|$(Ve,1,d)$|$(B,\delta)$|
|其余|$C$|$(V,e,d)$|$(C+\eta,\delta)$|

首行由 (6) 必有 $B\le.3876$。末行有 $B\ge.3749$。以 $\Delta=7/96+4(1/4-\sigma')_+/3$，由 (5) 得
$$
 \begin{array}{c|c|c|c|c}
  &\beta+\sigma'-q\ \text{下界}&\sigma'\ \text{上界}
   &2\beta+\sigma'\ \text{上界}
   &\beta+q+4\sigma'+\Delta\ \text{上界}\\ \hline
  1&.006&.2541&.9997&1.997\\
  2&.0001&.25&.9998&1.9974\\
  3&.00078&.25&.9936&1.9845
 \end{array}
$$
首行用 $\sigma'\le q-B+.0001+\eta$，在谱项代入后取 $B$ 的下端。第二行先用 $B\le.4999-\delta/2$，再取 $\delta\le.25$。末行的差商下界用
$$
 C+\delta-\pi\ge B-.09941+.9998-2B-\pi\ge.00078.
$$
其对角用 $2(C+\eta)+\delta\le 1-B+2q-1.5\pi$，谱项用 $C\le.31255$。三行都有 $\log_A N+q<.95,\ 2\beta+q+2\sigma'\le1.8034$。两枚左素数的完整周期、$de$ 合并和 $l=Ve$ 的权均按 307 第 4 节，差值的平方和用该文式 (2)，不要求 $d$ 为素数。因此三行在独立格上都给任意对数精度，合计即得 (1)。

## 6. 复核和剩余范围

运行 `python -B -X utf8 collab/codex/check_309.py`。[复算](check_309.py) 用十万分之一为单位，检查 83,236 组尺度，含 1,051 组 $r_0>.0001$，三行右侧分配分别核对 5,080、5,694、1,626 次。[SixComplementary.lean](SixComplementary.lean) 的 15 条局部引理和 307 的 15 条一并在锁定的 Lean 4.36.0 与 Mathlib 下编译通过，无警告，仅用标准公理的子集。复算和编译均未验证无穷估计。

在 308 式 (8) 中现在可取 $\gamma_5=1099/2000$，仍保留 $be>A^{\gamma_5}$ 的严格下端和原 $\mu(e)$ 权，$\gamma_3=.529$ 不变。第 2 节对更高的 $q$ 仍可在符合 (2) 的格上使用。第 294 篇的余因子行另计。
