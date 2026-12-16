# 第一盒：三重碰撞的二次结式

这是 [逐对伸缩笔记 §2、§6](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1692168e1c259c51e340d9c6a27648069bfa438b/collab/dot/2026-12-16-first-box-pair-dilates.md) 的后续局部计数。沿用 `N,S,P,F,C`，其中 `PF=N, C=NS`。固定有序层对，先去掉层对里分母相同的两标签。允许每个有序对的两个短正伸缩独立选择，均不超过 `L`，并取 `4LBF < min(d_i,r)`。下面也适用于原共同伸缩，届时三次选择的总费用由 `L⁶` 改为 `L³`。

## 结论

计三个**互不相同**的伸缩标签给同一个模 `c=ur` 的值。记每对标签在两个坐标上的有理量
```text
F_i(U)= k_{2i−1}g_{2i−1}/(U−l_{2i−1}g_{2i−1}) − k_{2i}g_{2i}/(U−l_{2i}g_{2i}),
e_i   = k_{2i−1}/l_{2i−1} − k_{2i}/l_{2i},   i=1,2,3.
```
模 `u` 的样本为 `−e_i`，模 `r` 为 `F_i(u)`，分母分别可逆。三重碰撞意味着 `e_1=e_2=e_3 (mod u)` 且 `F_1(u)=F_2(u)=F_3(u) (mod r)`。下表中的等号分支指有理数的严格相等，而非模意义。

| 分支 | 三重碰撞数上界，容许任意小固定幂 |
| --- | --- |
| `e_1=e_2=e_3` | `L⁶ P³(F⁶+NF⁵)` |
| 并非三者有理相等 | `L⁶ P⁵ F⁶` |

这些是对固定六列之后的结式纤维界，不是最佳三重碰撞总量。用模 `u` 确定另一枚 `l`，再由固定差与第一枚 `g` 确定另一枚 `g`，单像至多 `L²N A^{o(1)}` 个标签（共同伸缩时为 `LN A^{o(1)}`）。把此最大值乘两重碰撞上界，三重总数至多 `L⁶ N⁵`，优于上表非相等分支的 `L⁶ N⁵F`；对全相等分支给出同阶的 `L⁶ N⁴F²`。此外 [短双曲线纤维](HyperbolaFibre.md) 去掉奇异行后又把单像上界降为 `L²P A^{o(1)}`，给出更好的三重总量。此文的新增内容是非零结式对固定六列的算术局部化和严格的退化格计数，不是最佳总量，也不能排除恰好两重的碰撞或证明两频率中心余项。

## 1. 三个有理值相等

固定六个 `k`。由 [IndependentDilateEnergy.lean](IndependentDilateEnergy.lean) 与 [ReciprocalEnergyLCM.lean](ReciprocalEnergyLCM.lean)，前两对有同一 `e` 的 `l` 标签数为 `P^{2+o(1)}`。第三对在给定 `e` 后，自由选一枚 `l` 就确定另一枚，花 `O(P)`。固定这六枚 `l` 后，设
```text
t_j = l_j g_j,    α_i = k_{2i−1}/l_{2i−1},    β_i = k_{2i}/l_{2i},
G_i(U) = α_i/(U−t_{2i−1}) − β_i/(U−t_{2i}).
```
则 `F_i(U)=U G_i(U)-e_i`。共同 `e` 时，在模 `r` 下可除去 `u`（原来 `u,r` 不同）。用四个一次分母清掉 `G_1−G_2`、`G_1−G_3` 的分母得到两枚不超过二次的多项式 `Q_12, Q_13`；因为两对的系数和都等于同一个 `e`，三次项抵掉。这两枚多项式也可写成前稿模 `r` 余式 `N_{D,1j}(U)/U` 的整数多项式，具体公式见 `cubic_identity` 和 `eval_scaled_actual`。

记 `R` 为两枚二次式的结式，在固定 `l,k` 后是六个 `g` 的总次数不超过 8 的整数多项式。它不是零多项式：允许在有理域内取一次代入
```text
(t₁,t₂,t₃,t₄,t₅,t₆) = (0,1,0,0,1,1).
```
此时 `Q_12=−β₁ U²`，`Q_13=−α₁(U−1)²`，故结式为 `(α₁β₁)²≠0`。该代入仅用于证明多项式非零，不要求它是实际的正整数样本。Lean 的 `zero_scaled_card` 直接由 Schwartz–Zippel 给出：若每枚 `g` 从同一大小 `T` 的有限表选取，则 `R=0` 至多有 `8(6T)^5` 个六元组。常数 6 来自把六个 `l_j` 缩放后的表并起来。

- **`R ≠ 0` 且 `Q_12` 首项系数非零。** `r∣R`，故 `r` 只有除数级取值；首项系数是四项 `±k_jg_j` 的和，其绝对值至多 `4LBF<r`，故模 `r` 非零。模 `r` 至多两个 `u`，且第一盒实际 `u<r`，不重复提升。六个 `g` 先付 `F^6`。
- **`R=0` 或该首项系数为零。** 后一种也是一道非零线性方程，固定五枚 `g` 就确定第六枚。两种例外均至多 `O(F^5)`。先给 `u` 至多 `O(N)` 种；固定后 `D_{12}(u)` 为非零（若有理相等，素数分母匹配与有序层条件会迫使两个伸缩标签相同），所以仍只有除数级多个 `r`。

乘回 `L⁶P³`，得到第一行。

## 2. 至少一对有理 e 不相等

将这一对称为第 1、2 对。固定其四枚 `l` 及其伸缩量，清分母后的 `e₁−e₂` 非零且被 `u` 整除，故只付除数级多个 `u`。第 3 对只需自由取第一枚 `l`：另一枚由
```text
k₅/l₅ − k₆/l₆ = e₁ (mod u)
```
唯一确定；`k₆` 和 `l₅,l₆` 均模 `u` 可逆，且 `l₆` 所在的带符号整数区间总宽小于 `u`。这是 `P^5` 而不是 `P^6`。六枚 `g` 先放宽为至多 `O(F^6)` 种。实际 `D_{12}(u)` 同样非零，最后按其整数分子数 `r`。若有多个可选非零的 e 差，只付常数。

## 3. 核验范围

[CollisionResultant.lean](CollisionResultant.lean) 已完整核验二次化、结式整除、非退化模根纤维 `≤2τ(|R|)`、有理特化、次数上界、六维例外格的 Schwartz–Zippel 上界和实际整数结式的代换。整段三重碰撞的尺度合计、标准除数函数渐近界、对谱方法有何帮助仍属于上面的书面推导。冻结声明未变。

锁定 Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`；从项目的 `lean/` 运行（路径按实际位置替换）：

```sh
lake exe cache get Mathlib.Algebra.MvPolynomial.SchwartzZippel Mathlib.Algebra.MvPolynomial.CommRing Mathlib.NumberTheory.Divisors Mathlib.Data.Finset.Sigma Mathlib.Algebra.Field.ZMod Mathlib.Data.Finset.Card Mathlib.Tactic.Ring Mathlib.Tactic.LinearCombination
lake env lean -DwarningAsError=true ../collab/dot/CollisionResultant.lean
```

13 项公理检查均只含 `propext`、`Classical.choice`、`Quot.sound` 的子集，复验无警告。SHA-256：`b92df564ccd4fd07dd659b4846d2cbae8e0c84691f9f77ef65ee31c61d3c1b79`。
