# 大公因子行的范数和

[LowSparse.lean](LowSparse.lean) 证明了下列上界。对任意 $n\ge1$，$S\subseteq\mathrm{largeStepItems}(n)$，$T\ge1,\ T\ge\tau(m)$ 对 $m\le n$ 成立，令 $L=1+\log(n+2)$。每行 $r_n(i)$ 保留原系数和 $1\le acj<n$ 的窗口，允许任意额外筛选 $\mathrm{keep}(i,a,c)$。

$$
 \sum_{i\in S}(n,v_i)|r_n(i)|\le 2nT^5L^3,\qquad v_i=bd .
$$

* `Low.kernel_mass` 使用 $b$ 是素数及 $d<b$。原核等于 $\mathbf1_{bd\mid n-m}-b^{-1}\mathbf1_{d\mid n-m}$。在 $1\le m<n$ 上两部分的绝对值和各至多 $n/(bd)$。
* `Low.single_row` 使用归档的 `longPrimeShiftReciprocalWindowRows_eq_points`，按 $m=acj$ 聚合。固定 $m$ 后，左侧两个约数求和与系数给出 $T^4L$，外系数至多 $L$。故 $|r_n(i)|\le 2nT^4L^2/v_i$。
* `weighted_gcd_rows` 使用 $i\mapsto bd$ 的单射和 [LowEnergy.lean](LowEnergy.lean) 中的 $\sum_{v\le n}(n,v)/v\le \tau(n)L$。这些估计均在逐行取绝对值以后求和。

取 $T=\max(1,\max_{m\le n}\tau(m))$，$G=\lfloor T^6L^7\rfloor$。`large_gcd_mass` 给出公因子 $(n,v_i)>G$ 的所有行范数和至多 $2n/L$。[LowFrequency.lean](LowFrequency.lean) 在素数行上先扣除这批例外，再展开高分母部分。宽集合中额外的素数幂行仍用归档的统一比较估计。
