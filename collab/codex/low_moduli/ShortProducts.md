# 短积和中段的有限大筛

写 $P_s=\lfloor n^s\rfloor,\ K=2P_{4097/4096},\ R=P_{11/12},\ B=P_{111/256}+1$。以下 $L=1+\log(n+2)$，$T\ge1$ 满足 $\tau(m)\le T$ 对每个 $m\le n$ 成立。沿用 [归档规约](../../../handoff/verified/Task2BDMidIntegratedReceipt.lean) 的外层项 $i=(b,d)$、$v=bd$、$w=ac$。先在 $b$ 为素数的集合上工作。令 $s$ 是 `largeStepItems n` 的任意子集。

## 先固定列，再约分

把列变量记为 $x$，求和变量记为 $y$。在中段 $x=j,y=w$。解 $rx\equiv n\bmod v$，无解或 $b\mid x$ 时令整列为零。有解时令 $m=v/(v,x)$，取任一代表元 $r$。对于 $b\nmid x$，模 $v$ 和模 $d$ 的同余都可约分，约分后的模数相差素因子 $b$。相减恰好消去分母中没有 $b$ 的频率。记

$$
 W_D(x,i;y)=
 \frac1m\sum_{\substack{q\mid m,\ b\mid q\\q\le D}}
 \sum_{\substack{0\le a<q\\(a,q)=1}}e((y-r)a/q).
$$

若 $xy\le n,\ D\ge v$，则 $W_D$ 在 $b\nmid x$ 时等于
$\mathbf 1_{d\mid n-xy}(\mathbf 1_{b\mid n-xy}-1/b)$。
这是 [LowModes.lean](LowModes.lean) 的 `wave_exact`。在中段和长积段，原和筛去的是 $b\mid y$。两种取零规则的差只可能出现在 $b\mid xy,\ d\mid n-xy$，且此时 $b\nmid n-xy$。每个 $0<xy<n$ 只有至多 $T^2$ 对这样的 $(b,d)$，每对损失至多 $1/b$ 乘权重。见 [LowShortBound.lean](LowShortBound.lean) 的 `weighted_point_error`、`sum_point_error`。

## 保留分母的两项估计

设 $1\le J\le V\le n$，允许 $\beta_{xi}$ 任意依赖于 $x,i$ 且 $|\beta_{xi}|\le A$。固定 $q$，在 $1\le x\le J$ 和 $i\in s$ 中只取上述有效的列和分母，记
$C(q,a)=\sum_{x,i}^{*}\beta_{xi}e(-ra/q)/m$。

1. 固定 $q,x$，由 $i\mapsto bd$ 在 `largeStepItems` 上单射，按 $(v,x)\mid x$ 分组可得 $\sum_i^{*}|\beta_{xi}|/m\le ATL/q$。此处原模数可到 $n$。
2. 若两列的解在模 $q$ 下相同，便有 $q\mid n(x-x')$。一个剩余类至多涉及 $1+J(n,q)/q$ 个列变量。把互素分子补齐后做有限 Parseval，得到
   $$ q\sum_a^*|C(q,a)|^2\le(1+J(n,q)/q)J(ATL)^2. $$
3. 用 $\sum_{q\le V}(n,q)/q\le TL$ 和 $J\le V$，得到
   $$ \sum_{q\le V}q\sum_a^*|C(q,a)|^2\le2JVA^2T^3L^3. $$

见 [LowCollision.lean](LowCollision.lean) 的 `collision_energy` 和 [LowEnergy.lean](LowEnergy.lean) 的 `coeff_energy_q`、`coeff_energy`。这允许 $J\ge b$，也允许 $J\ge q$。

另一方面，若 $R\le BV$，并写 $\widehat z(a/q)=\sum_{y=1}^R z_y e(ya/q)$，则

$$
 \sum_{B\le q\le V}\frac1q\sum_a^*|\widehat z(a/q)|^2
 \le 10VL\sum_{y=1}^R|z_y|^2 .
$$

[LowDual.lean](LowDual.lean) 的 `repeats` 用 $\lfloor V/q\rfloor$ 次重复支配 $V/(2q)$，再在第 $r$ 次使用分母至多 $\lfloor V/r\rfloor$ 的加性大筛。$q\ge B$ 使非空的重复次数至多为 $\lfloor V/B\rfloor$。这样长区间项也受控。两项用 Cauchy 不等式配对即 [LowEnergy.lean](LowEnergy.lean) 的 `wave_sieve`。

## 回到精确权重

对 $g=(d,n)$ 分组，原 $a,c$ 权重按 $w=ac$ 聚合为 `longPrimeShiftRemoteWeight n g w`，范数至多 $T^3 L$。每组保留 $wv>K$ 和 $w>\mathrm{fixedTypeIIProductCutoff}(n,i)$。若 $v\le V\le P_{1/2}$，或 $w>\lfloor n/V\rfloor$，后一个条件已由其余条件推出，见 [LowShortRows.lean](LowShortRows.lean) 的 `short_cut`。

对 $2^k\le w<2^{k+1}$ 的块取 $J=\min(V,\lfloor(n-1)/2^k\rfloor)$，则 $J$ 乘块内整数的个数不超过 $n$。同时处理
$$ \lfloor K/v\rfloor<w\le\lfloor(n-1)/j\rfloor . $$
[LowInterval.lean](LowInterval.lean) 在模 $n+1$ 上精确展开这个区间，上下界相交或反序时也成立。频率系数有总和至多 $2L$ 的共同逐点上界。每个频率的区间系数并入 $\beta_{ji}$。应用上述大筛，得到每组的截断波界 $50\sqrt n\,V T^5L^6$，加上中心误差后为 $51\sqrt n\,V T^5L^6$。$g\mid n$ 再损失至多 $T$。参见 [LowCompletion.lean](LowCompletion.lean)、[LowShortBound.lean](LowShortBound.lean)、[LowCombined.lean](LowCombined.lean)。

几何条件由 $V\ge P_{511/1024}$ 和 $2\le n^{1/1024}$ 保证。用 $11/12+1/1024<111/256+511/1024$ 吸收向下取整，得到 $R\le BV$。
