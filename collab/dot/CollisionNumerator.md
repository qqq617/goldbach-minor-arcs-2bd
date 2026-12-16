# 第一盒碰撞：两坐标的整数分子与约数纤维

配套 [短伸缩笔记 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1692168e1c259c51e340d9c6a27648069bfa438b/collab/dot/2026-12-16-first-box-pair-dilates.md)，代码 [CollisionNumerator.lean](CollisionNumerator.lean)。

取模数 `c=ur`，假设 `u,r` 为素数。设样本 `x_i d_i = g_i (mod c)`，各行有 `d_i+l_i g_i=u`。当一对短伸缩发生碰撞，原记号满足：

- **`r_dvd_Dnum`：** 先限制到模 `r`。由可逆的 `d_i` 恢复 `x_i=g_i/d_i`，所以 `r∣N_D`，其中 `N_D` 是有理差 `D` 乘四个 `d_i` 的整数分子。
- **`u_dvd_Enum`：** 限制到模 `u` 后，依 `d_i+l_i g_i=u` 将样本写成 `x_i=−1/l_i`。所以 `u∣N_E`，其中 `N_E` 是原有理差 `E` 乘四个 `l_i` 的整数分子。接受带符号的 `l_i`。
- **`Quad.nonzero_num_rat`：** 若有理差非零且各分母非零，未约分的整数分子也非零。无需把各分母假设成互异。
- **`double_divisor_fibres` / `one_divisor_fibre`：** 若两分子非零，先按 `u|N_E` 计 `u`，再按 `r|N_D(u)` 计 `r`。后一分子可依赖刚选的 `u`。若 `E=0`，可把 `u` 放进初始标签，只使用第二层约数；配套的 [ReciprocalEnergyLCM.lean](ReciprocalEnergyLCM.lean) 已核该分支的有理差能量。

本文件保留整数分子和有限求和的精确结论；把它代入各坐标的尺度、约数函数估计，以及随固定幂趋于零的渐近界，仍是单独一步。未引入 GRH 或更改冻结声明。

在锁定的 Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 上，从项目 `lean/` 运行（按实际位置替换文件路径）：

```sh
lake exe cache get Mathlib.Algebra.Field.ZMod Mathlib.Data.ZMod.Units Mathlib.NumberTheory.Divisors Mathlib.Data.Finset.Sigma Mathlib.Tactic.FieldSimp Mathlib.Tactic.Ring Mathlib.Tactic.LinearCombination
lake env lean -DwarningAsError=true ../collab/dot/CollisionNumerator.lean
```

9 项公理检查均只依赖 `propext`、`Classical.choice`、`Quot.sound`，无警告。SHA-256：`aed9613b97523f368544d53a1e244b7a6883e776595b82ce9d054f22c3b0bf59`。
