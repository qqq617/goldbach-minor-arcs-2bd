# 第一盒：从清洁差到有掩码的两频率配对

[CleanFourierMask.lean](CleanFourierMask.lean) 为两频率删带笔记 §2 的有限部分提供 Lean 核验。允许合数模 `c>0`、任意有限复系数、任意单位 `A mod c`。使用未归一的 Fourier 变换和标准加性字符 `e_c`，原始帽可作为零延拓的系数表。

- **`two_frequency`。** 令 `δ=x−y`，以 `η=ν−μ` 重排两重频率。逐项相位恰为 `e_c(Aνδ)e_c(Aηy)`，第二个相位没有消失。`joint` 是固定 `η` 后在 `ν` 上的 Fourier 行。
- **`joint_parseval`。** `Σ(δ,η)|joint(η,δ)|² = c·Σ|β|²·Σ|γ|²`。证明使用复字符正交，与 `c` 是否素数无关；`A` 取单位确保缩放不合并频率。
- **`masked_L1_sq`。** 在任意有限的有序对上，若 `δ` 单射，则带掩码的两频率配对满足 `(Σ_pairs|配对|)² ≤ (Σ_pairs,η |M|²)·c·Σ|β|²·Σ|γ|²`。掩码可逐对选择；保留精确总预算而不必须换成“对数 × 统一预算”。
- **`projected_mask_L1_sq`。** 若各对共用一个允许的 `η` 集，且它在加法投影下只占固定 `J` 个类，设第二列每一纤维的平方质量不超过 `K`。Parseval 总量可改成 `c·Σ|β|²·J·K`。必须保留共用支集条件，不能代入逐对筛选的不同类。
- **`unique_prime_frequency`。** 若两个 `a/s`、`b/t` 在模 `c` 取值一样，分母为素数和模 `c` 的单位，`0<|a|<s`，且 `|at−bs|<c`，则 `s=t,a=b`。这说明在精确尺度条件下，将频率标签扩成模 `c` 的系数表不会合并原标签。

以上不含实际支持中每个模类的解析估计、规模代入或剩余两频率区的抵消。不修改冻结任务，没有引入 GRH。

锁定工具链为 Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。从 `lean/` 复验（路径按实际位置替换）：

```sh
lake exe cache get Mathlib.Algebra.Field.ZMod Mathlib.Data.ZMod.Units Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar Mathlib.Algebra.Order.BigOperators.Ring.Finset Mathlib.Analysis.MeanInequalities Mathlib.Tactic.Ring
lake env lean -DwarningAsError=true ../collab/dot/CleanFourierMask.lean
```

11 个公理检查均只含 `propext`、`Classical.choice`、`Quot.sound`，复验无警告。SHA-256：`c0ba74eac28449a8c55113409a132e8b6825caf1962806192a92405c38965e89`。
