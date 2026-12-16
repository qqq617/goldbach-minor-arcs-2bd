# 第一盒：固定行与差值的短双曲线纤维

承接[逐对伸缩笔记 §2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1692168e1c259c51e340d9c6a27648069bfa438b/collab/dot/2026-12-16-first-box-pair-dilates.md)。仍取 `c=ur` 为两素数乘积、不同的真实分母 `d,d'` 及样本 `x=g/d, x'=g'/d'`，其中 `d=u-lg, d'=u-l'g'`。所有 l 允许为负数。设 `|g|,|g'|≤F₀`、`2048 F₀⁴<r`、 `2BP<u`，所有短伸缩是两个素数模的单位。这里 `F₀≈BF`；第一盒的最坏指数足以满足 `F₀⁴≪r`。

## 1. 双曲线结构与去奇异

固定 `c,k,k',y=kx−k'x'` 及一个 `l`。模 `u` 由 `x=−1/l, x'=−1/l'` 得到另一个 `l'` 的唯一剩余类（若不存在单位解则该行为空）；上述签名区间宽度小于 `u`，故唯一确定原有符号整数 `l'`。

在模 `r` 内，把同一个 `y` 乘掉分母，可写为 `a₀gg'+a₁g+a₂g'=a₃`，其中

```text
a₀ = yll' + kl' − k'l,
a₁ = −u(yl+k),  a₂ = u(k'−yl'),  a₃ = −yu²,
a₁a₂ + a₀a₃ = −u²kk' ≠ 0.
```

若 `a₀ ≠ 0`，除以它，写作短双曲线 `gg'+Ag+Bg'=C`，且 `AB+C≠0`。若 `a₀=0`，用同一方程得到
`r | k' l d − k l' d'`。这是**非零整数**：若为零，不同的素数 `d,d'` 之一会整除非零的短系数 `k l'`，与 `|k l'|<d` 矛盾。对固定的两个 `l,g` 与 `k,k',u`，再按非零整数的约数数 `r`，所以奇异标签总数至多 `L² N³ A^{o(1)}`。当 `k=k'` 时奇异性不依赖共同伸缩；只删 `N³ A^{o(1)}` 个原有序对即可。不同层可重用相同像；总合计的层数只损除数级。这里先排除同分母的对（其标签数已为 `CN A^{o(1)}`）；不对它们直接使用奇异分子的非零性。

## 2. 短双曲线的初等计数

设 `A,B,C∈Z/rZ`，`AB+C≠0`。取整数 `Q=16F₀`，把 `[0,r)²` 等分成 `Q²` 个半开格。把 `j(A,B) mod r` 的标准代表放进格子，`0≤j≤Q²`；两点落在同格。相减得到整数 `0<|t|≤Q²<r`、`a≡tA,b≡tB (mod r)`，且 `|a|Q<r, |b|Q<r`。

在 `|g|,|g'|≤F₀` 上，整数 `tgg'+ag+bg'` 的绝对值至多
`Q² F₀²+2(r/Q)F₀<r/2`。它固定同余于 `tC`，故只可能等于一个整数 `M`。此时
`(tg+b)(tg'+a)=tM+ab≡t²(C+AB)≠0 (mod r)`。因此 `n=|tM+ab|` 非零且 `n≤2r²`，每个有符号约数确定至多一个 `(g,g')`。显式点数上界为 `2τ(n)`，进而是 `r^{o(1)}`。没有假设两个坐标区间居中，也不使用分布定理。

结合 §1–2，在固定实际有序层对，去掉奇异部分后，同一个像值至多有 `L²P A^{o(1)}` 个独立伸缩样本（共同系数时 `LP A^{o(1)}` 个）；旧的直接界是 `L²N` 或 `LN`。这一节省来自固定一条模 `u` 行后，每个像只剩除数级多个 `g,g'`，而非要求每个像只有一个标签。

## 3. 可用于配对权重的位置

对固定像 `δ`、固定伸缩及固定剩余频率的 `r` 坐标 `η_r`，在模 `u` 的 `η_u` 上取 Parseval。把 `x'_u=−1/l'` 相同的项先合在一起，每一组只有 `r^{o(1)}` 个对，所以平方和至多 `u r^{o(1)} Σ |w|²`。权重可依样本对和 `η_r`，但在该求和里须独立于 `η_u`。这可把原来需要按差值整体单射的部分删带改为只删奇异行，或用于带重复差值的配对。不证明剩余的全频率和有抵消；两频率重排中的 `e_c(Aηx')` 仍必须保留。

## 4. 复验

[HyperbolaFibre.lean](HyperbolaFibre.lean) 已核交叉清分母、非零行列式、奇异比例、短格鸽笼、唯一整数提升、因子分解及带常数的双曲线点数界。第一盒指数代入、总奇异项计数和上文的配对尺度推论是书面部分。冻结声明未改。

Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`，从 `lean/` 运行（路径按实际位置替换）：

```sh
lake exe cache get Mathlib.Tactic.FieldSimp Mathlib.Algebra.Field.ZMod Mathlib.Data.Int.ModEq Mathlib.Data.ZMod.Units Mathlib.NumberTheory.Divisors Mathlib.Data.Int.Interval Mathlib.Tactic.Ring Mathlib.Tactic.LinearCombination
lake env lean -DwarningAsError=true ../collab/dot/HyperbolaFibre.lean
```

13 项公理审计只含 `propext`、`Classical.choice`、`Quot.sound` 的子集，无警告。代码 SHA-256：`6cd3d1f7554bffa4f1bc3cd1253bf4ca70daa840c9b8652f04d25b75c83d9b75`。
