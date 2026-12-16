# 第 575 篇 §2：有理差能量的精确计数

这是[短伸缩笔记 §2 的 E=0 部分](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1692168e1c259c51e340d9c6a27648069bfa438b/collab/dot/2026-12-16-first-box-pair-dilates.md)的有限算术接口。分母是任意非零整数，可负、可重复、可含素数幂。文件为 [ReciprocalEnergyLCM.lean](ReciprocalEnergyLCM.lean)。

1. **`lcm_square_dvd`。** 若 `1/a − 1/b = 1/c − 1/d`，令 `J = lcm(|a|,|b|,|c|,|d|)`，则 `J² ∣ |a b c d|`。证明先把分母改为正数、分子改为符号，乘其他三个分母的最小公倍数，故每个分母都整除其余的最小公倍数。在任意素数的赋值上，正的最大阶至少重复一次，得到平方整除。若所有绝对值不超过 `B`，则 `J ≤ B²`。
2. **`energy_card`。** 将每个有序四元组连同其 `J` 放入四个带符号除数的直积。相等差值的四元组数至多 `∑(1≤j≤B²) (2τ(j))⁴`；没有先把相同分母的标签合并。
3. **`dilated_energy_card`。** 对任意非零有理数 `λ`，同一上界适用于 `1/c − 1/d = λ(1/a − 1/b)`。按差值统计重数 `n(t)`，用逐点 `2xy ≤ x²+y²` 与有理乘法伸缩的单射性，得到 `∑ n(t)n(λt) ≤ ∑ n(t)²`。因此不另付分子、分母或伸缩的大小。令 `λ=k/k'` 就是两固定伸缩量的 E=0 计数。

这里核到显式的有限除数和。原稿 `B^{2+o(1)}` 再使用标准的除数函数次幂界；未在本文件形式化该渐近界、E≠0 的局部化或其它解析估计。

在 `codex/endpoint-dispersion` 的 `5cde371d12f8a39f4681a1241292b40035bdb077`，使用 Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`，从仓库的 `lean/` 复验（路径按实际存放位置替换）：

```sh
lake exe cache get Mathlib.NumberTheory.Divisors Mathlib.Data.Int.Interval Mathlib.Data.Finset.Sigma Mathlib.Order.Interval.Finset.Nat Mathlib.Data.Nat.Factorization.LCM Mathlib.Tactic.FieldSimp Mathlib.Tactic.LinearCombination Mathlib.Tactic.Ring Mathlib.Tactic.Linarith
lake env lean -DwarningAsError=true ../collab/dot/ReciprocalEnergyLCM.lean
```

无警告通过，9 条公理检查均为 `propext`、`Classical.choice`、`Quot.sound`。文件 SHA-256：`f1a28cd4a2697b30f34b1054b9dbc87d9a581fd2550c7bad734fd7fa625d6c6d`。
