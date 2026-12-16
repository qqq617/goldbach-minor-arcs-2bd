# 四个独立短伸缩的有理差能量

在[逐对伸缩笔记 §2、§6](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1692168e1c259c51e340d9c6a27648069bfa438b/collab/dot/2026-12-16-first-box-pair-dilates.md)的基础上，独立选择两项各自的正伸缩量，即考虑 `k₁ x_p−k₂ x_q`，而不是 `k(x_p−x_q)`。下面是辅助结论，不是第一盒主剩余项的证明。

## 已核的有限接口

[IndependentDilateEnergy.lean](IndependentDilateEnergy.lean) 的 `independent_scales`：对任意有限表 `f` 及四个**固定非零**有理数 `k₁,k₂,k₃,k₄`，满足

```text
k₁ f(a) − k₂ f(b) = k₃ f(c) − k₄ f(d)
```

的有序四元组数不超过原表自身的有序差能量。证明：先对两个混合差表的重数作 Cauchy；混合表自身的差能量可通过交换中间两个位置，改写为两个单列差能量的配对，再作 Cauchy。非零缩放保持单列差能量。取 `f(l)=1/l` 后可直接使用 [ReciprocalEnergyLCM.lean](ReciprocalEnergyLCM.lean) 的 `energy_card`，给出对四个独立固定系数一致的 `∑_{j≤(BP)²} (2τ(j))⁴` 上界，不需对系数另付除数权。

## 对干净伸缩表的书面推论

固定有序层对，并事先删除原两标签分母相同的对（每个模数共除数级 `N` 个）。在旧符号下，比较两组 `(k₁,k₂)` 的像时，新的 `D` 与 `E` 分别用四个独立系数作带符号分子。若 `D=0`，且四个系数正、总分子规模小于每个素数分母，`SignedPrimeMatching.match_signed` 强迫两个素数分母依次相同，因固定层对还可恢复各自的 `g`，各自消去即知两个系数分别相同。这一步要求删除同分母对，否则不同系数可给同一个数。

若 `D≠0,E≠0`，仍可先按 `u∣N_E`、再按 `r∣N_D(u)` 计数；若 `D≠0,E=0`，则可用上面的四独立缩放能量界。按原尺度结合约数函数界、每个伸缩最多有 `L` 个选择，删除参与任何非平凡碰撞的有序对，总费用仍至多 `L⁴(N⁴+N³F²)A^{o(1)}`。取 `L≤A^.0011`，和原共同伸缩 `L≤A^.0022` 的最大删选费用指数相同。清洁差表在同一有序层的所有 `(p,q,k₁,k₂)` 上单射，层间无需像不交。

**关键限度。** 实际交叉频率 `ν=a/s, μ=b/t` 若 `s≠t`，不能直接落入这个短比例表：`k₂ν=k₁μ (mod c)` 会给 `c∣k₂at−k₁bs`。按第一盒尺度和上面的短系数范围，右侧整数严格小于 `c`，于是等于零，进而 `s∣k₂a`，矛盾。这条扩展最多可用于有余频的进一步坐标变换，或者单模素数投影；**它没有消去主要交叉项**。

## 复验

Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。从 `lean/` 运行（文件路径按实际位置替换）：

```sh
lake exe cache get Mathlib.Algebra.Order.BigOperators.Ring.Finset Mathlib.Algebra.BigOperators.Group.Finset.Sigma Mathlib.Data.Finset.Sigma Mathlib.Tactic.Ring
lake env lean -DwarningAsError=true ../collab/dot/IndependentDilateEnergy.lean
```

无警告通过，6 项公理检查均为标准三个公理。代码 SHA-256：`20ac72e21b9d7bc94278698065d6049121e6b5ed332f86f9b7e19b9513e8e838`。
