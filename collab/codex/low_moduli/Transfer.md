# 任意选行与逐行误差

将 [实数和](Ramanujan.md) 中的第 $i$ 行记作 $a_n(i)=$ `arithmeticItem n i`，不在保留集合内的行取零。原宽集合上的复数行记作 $r_n(i)=$ `remainingOn n {i}`。令 $\mathcal W_n=$ `longPrimeShiftWideItems n`。这里的 $L=1+\log(n+2),\ T=\max(1,\max_{m\le n}\tau(m)),\ F=T^6L^7$。

[LowItem.lean](LowItem.lean) 的 `arithmeticOn_singletons`、`arithmeticRows_eq_sum`、`arithmeticItem_zero` 在有限和中逐项核对外层行选择。对任意 $S\subseteq\mathcal W_n$，有
$$
 \sum_{i\in S} a_n(i)=\mathrm{arithmeticOn}(n,S),
 \qquad \sum_{i\in\mathcal W_n}a_n(i)=\mathrm{arithmeticRows}(n).
$$

[LowTransfer.lean](LowTransfer.lean) 在 $n\ge2,\ 2\le n^{1/1024},\ F\le n^{1/1024}$ 下给出
$$
 \forall S\subseteq\mathcal W_n,\qquad
 \left|\sum_{i\in S}\bigl(r_n(i)-a_n(i)\bigr)\right|\le279n/L .
$$
这是 `GoldbachB13Mid.remainingOn_sub_arithmetic_le`。全体行的特例是 `wideRemainingRows_sub_arithmetic_le`。各项的常数可以单独追溯。

| 步骤 | 以 $n/L$ 为单位的界 | 直接调用的引理 |
|---|---:|---|
| 宽集合到素数行，比较一次 | 10 | `Low.chosen_wide` |
| $bd\le V$ 的素数行 | 174 | `remainingOn_retained_le` |
| $bd>V,\ (n,bd)>G$ | 2 | `Low.chosen_exceptional` |
| 其余行换用三个高分母和 | 93 | `Low.chosen_projection` |

[LowAbsolute.lean](LowAbsolute.lean) 的 `Low.complex_l1` 分别选实部与虚部的正、负集合。对每一集合应用同一估计，再用 $|z|\le|\Re z|+|\Im z|$。于是 `row_replacement_le` 给出
$$
 \sum_{i\in\mathcal W_n}|r_n(i)-a_n(i)|\le1116n/L .
$$
`row_replacement_saving` 消去三个最终都成立的尺度条件。`weighted_replacement_saving` 再给出
$$
 \forall\varepsilon>0\ \exists N\ \forall n\ge N\ \forall z:\mathbb N^2\to\mathbb C,\quad
 \max_{i\in\mathcal W_n}|z_i|\le1\ \Longrightarrow\
 \left|\sum_{i\in\mathcal W_n}z_i\bigl(r_n(i)-a_n(i)\bigr)\right|
 \le\varepsilon n .
$$
空集合上的权重条件按全称命题理解。权重可随 $n$ 和 $i$ 变化。这里对误差逐行取范数，每一行内部的 $a,c,j$ 和仍须完整保留。以上结论均不需要偶数条件或 GRH，也没有推出 $\sum_i|a_n(i)|=o(n)$。
