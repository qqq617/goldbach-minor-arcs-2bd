# 任意行集的上界与可动截点

设 $P_t=\lfloor n^t\rfloor,\ V_0=P_{511/1024},\ V_0\le V\le P_{1/2}$，$L=1+\log(n+2)$，$T\ge1$ 且 $\tau(m)\le T$ 对一切 $m\le n$ 成立。有限估计要求 $n\ge 2,\ n^{1/1024}\ge 2$。所有项均带 [归档规约](../../../handoff/verified/Task2BDMidIntegratedReceipt.lean) 的原始系数和筛选，$i=(b,d)$ 的整行记为 $r_n(i)=$ `remainingOn n {i}`。

## 有限分拆

记 $K=2P_{4097/4096}$。令 $A(S)$ 为 $i\in S$ 上满足 $acbd>K$ 的原素数行和，尚未扣除远端矩形。用 $H(S,z)$ 表示在 $A(S)$ 内追加 $ac>z$ 的和，$S_0=\{i\in S:bd\le V_0\}$。记 $l=P_{1023/1024}$，$u=P_{4093/4096}$。对保留素数行的任意子集 $S$，有
$$
 \sum_{i\in S}r_n(i) + H(S_0,l) = A(S) + H(S_0,u).
$$
这是 [LowUniform.lean](LowUniform.lean) 的 `Low.exact_split`。$ac=l$ 时不扣，$ac=u$ 且 $l<u$ 时扣，$l=u$ 时两项完全相消。只有 $S_0$ 受此操作影响。素数行上原本的 $b\nmid ac$ 也给出 $(b,ac)=1$。

假设 $bd\le V$。把 $A(S)$ 在 $ac=P_{11/12}$ 处分为 [短积段](ShortProducts.md) 与 [长积段](TailProducts.md)，再加上两个远端项。有限常数为 $51+41+41+41=174$。用 `Low.clip` 把任意行选择移入原始筛选函数，因而可以用归档中的 `norm_longPrimeShiftReciprocalWindowRows_wide_sub_prime_le` 处理宽集合与保留素数行的差。最终对原宽集合中满足 $bd\le V$ 的任意子集 $S$，

$$
 \left|\sum_{i\in S}r_n(i)\right|
 \le 10 n^{209/256}T^5L^3 + 174\sqrt n\,V T^6 L^6 =: M(n,V,T).
$$

[LowAbsolute.lean](LowAbsolute.lean) 分别选择实部和虚部非负、为负的行，得到
$$
 \sum_{i\in S}|r_n(i)|\le4M(n,V,T).
$$
这一步仍允许每个 $n$ 使用不同的 $S$。绝对值取在一行的完整内和之外。该结论也控制在整行外乘任意模长至多一的复数权重。

## 让截点随 $n$ 增长

现在取 $T=T(n)=\max(1,\max_{m\le n}\tau(m))$，定义
$$
 F=T^6 L^7,\qquad V_*=\max(V_0,\lfloor\sqrt n/F\rfloor).
$$

[LowScales.lean](LowScales.lean) 的 `Low.loss_small` 给出对任意固定 $\eta>0,\ A\ge0$，最终 $AF\le n^\eta$。它使用上游 `DyadicMixedB4DivisorGrowth.divisorPower` 和对数增长界。因此 $V_*\ge P_{1/2-\delta}$ 对每个固定 $\delta>0$ 最终成立。没有取随 $n$ 变化的 $\delta$ 代入同一个非一致估计。

[LowBounds.lean](LowBounds.lean) 中 `rowMass n V` 表示原宽集合上 $bd\le V$ 的逐行范数和。由有限估计得到两种结果。

* `rowMass_power_saving` 对任意 $\delta>0$ 给出所有充分大自然数上的 $\mathrm{rowMass}(n,P_{1/2-\delta})\le n^{1-\min(\delta,1/1024)/2}$。
* `rowMass_moving_le` 在前述两个有限条件外再要求 $F\le n^{1/1024}$。此时 $\sqrt n\,V_*\le n/F$ 且 $n^{209/256}\le n/F$，故 $\mathrm{rowMass}(n,V_*)\le736 n/L$。`rowMass_moving_saving` 消去有限条件得到 $o(n)$。

[LowConclusion.lean](LowConclusion.lean) 的 `wideRemainingRows_small_iff_movingHigh` 保留原问题的偶数实部量词。这里没有引入 GRH。向冻结命题传递结果时，`receipt_of_moving_high_bound` 仍需要显式的 `Goldbach.GRH` 和余下高模数估计。
