# 在大模数内删除低分母

沿用 [可动截点](Uniform.md) 的 $P_s,L,T,F,V=V_*$，再令
$$
 Q=\lfloor V/F\rfloor,\quad Z=\lfloor n/V\rfloor,\quad R=P_{11/12},\quad G=\lfloor F\rfloor .
$$
[LowFrequency.lean](LowFrequency.lean) 定义的 `Low.highZone` 只取 `retainedLongPrimeShiftItems` 中 $v=bd>V$、$(n,v)\le G$ 的行。对 $v>V$ 的原宽集合，先按归档比较定理除去非素数行，再用 [公因子估计](Sparse.md) 除去公因子过大的行。

## 三个变量选择

对列变量 $x$ 和行 $i=(b,d)$，若 $rx\equiv n\bmod v$ 无解或 $b\mid x$ 则波取零。否则记 $m=v/(v,x)$，取一个解 $r$，用 $e(t)=\exp(2\pi\mathrm i t)$，定义
$$
 H_D(x,i;y)=\frac1m\sum_{\substack{q\mid m,\ b\mid q\\D<q}}
 \sum_{\substack{0\le a'<q\\(a',q)=1}}e((y-r)a'/q).
$$
解模 $m$ 唯一，故此式与 $r$ 的选择无关。此处高低仅按约分后的分母 $q$ 判断，不按 $a'/q$ 到最近整数的距离判断。令 $w=ac$，在 $1\le wj<n$ 上作以下分拆。三段都使用 [实数和说明](Ramanujan.md) 中的权重与整除筛选。

| 范围 | 固定列 $x$ | 指数变量 $y$ | 截点 $D$ | 删除部分和修正的上界，已对分组求和 |
|---|---|---|---|---|
| $w\le R,\ w\le Z$ | $w$ | $j$ | $Q$ | $ZQ T^5L^4$ |
| $w\le R,\ w>Z$ | $j$ | $w$ | $V$ | $51\sqrt n\,V T^6L^6$ |
| $w>R$ | $aj$ | $c$ | $V$ | $41\sqrt n\,V T^6L^6$ |

* 首段的 $j$ 可以很长。对每个 $q>1$，[LowFree.lean](LowFree.lean) 的 `free_l1` 把 $\sum_{a'}^*|\sum_{1\le j\le J}e(ja'/q)|$ 控制在 $qL$ 以内，与 $J$ 无关。固定 $w,q$ 时再用 [列系数界](ShortProducts.md)，其 $1/q$ 恰好消去前面的 $q$。
* 中段由 $w>Z$ 得 $\lfloor(n-1)/w\rfloor\le V$，可用 [加权大筛](ShortProducts.md)。末段改用 [短列大筛](TailProducts.md)。大筛只限制所删频率的分母，无须假设原模数 $v\le V$。
* 首段原来的 $b\nmid w$ 与列规则吻合。中、末段要比较原来的 $b\nmid y$ 与波中的 $b\nmid x$。此差对**完整**同余核作估计，代价已计入 $51,41$。单独的截断波无需满足 $b\nmid y$。重新加上这个条件会改变所定义的余项。

[LowSpectral.lean](LowSpectral.lean) 的 `highWave_eq` 给出完整波减低分母波的精确恒等式。上述三项见 `early_error`、`middle_error` 及 [LowProjection.lean](LowProjection.lean) 的 `late_error`。

## 误差及有效分母

当 $n\ge2,\ n^{1/1024}\ge2,\ F\le n^{1/1024}$ 时，$ZQ\le n/F$ 且 $\sqrt n\,V\le n/F$。`Low.projection_bound` 给出三段总误差至多 $93n/L$。加上非素数及大公因子行，`movingHighRows_sub_frequency_le` 得到
$$
 |\mathrm{movingHighRows}(n)-\mathrm{highFrequencyRows}(n)|\le 105n/L .
$$
`wideRemainingRows_small_iff_highFrequency` 把归档中的实部估计等价化为高分母和的同一估计。它保留了每个充分大偶数这一要求。

[LowSupport.lean](LowSupport.lean) 的 `Low.effective_support` 进一步给出，对每个固定 $\delta>0$，存在一个 $N$ 同时适用于所有 $n\ge N$、保留行和三段中的所有保留分母，
$$
 b>P_{7/16-\delta},\qquad \frac q{(q,n)}>P_{1/2-\delta}.
$$
因为 $q\mid v$，所以 $(q,n)\le G$。用 $\delta/2$ 分别估计 $Q$ 和 $F$，便得到第二个严格下界。若两列在同一个 $q$ 上的解相同，则 $q/(q,n)$ 整除列变量之差。这说明该下界也控制碰撞计数中真正出现的模数。
