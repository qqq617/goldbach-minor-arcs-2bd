# 短双曲线纤维如何接到两频率配对

[RowPhaseBound.lean](RowPhaseBound.lean) 依赖 [CleanFourierMask.lean](CleanFourierMask.lean)，核验 [HyperbolaFibre.md](HyperbolaFibre.md) §3 的部分 Parseval / 对偶估计。它不要求差坐标整体单射，也不先删除通常的差碰撞。

固定第一盒一个 `c=ur`、一个差值 `δ=x_p−x_q` 和一个剩余频率的模 `r` 类 `η₀`，以 `η=η₀+rj` 让 `j` 遍历模 `u`。令

```text
S(δ,η₀,j) = Σ_{p,q: x_p−x_q=δ} w_{p,q;η₀} e_c(A(η₀+rj)x_q).
```

权重可任意依赖样本对及 `η₀`，只须不依赖该次遍历的 `j`。代码的 `row_parseval` 先把 `x_q mod u` 相同的样本叠加在同一列，此时 Parseval 精确给出模数 `u` 乘各列叠加后平方。去掉奇异双曲线行以后，每一列的样本数 `M≤r^{o(1)}`；由 `fixed_residue_bound` 得

```text
Σ_{j mod u} |S(δ,η₀,j)|² ≤ u M Σ_{p,q: x_p−x_q=δ} |w_{p,q;η₀}|².
```

`dual_residue_pairing` 对任意选中的 `η₀` 集把这个平方界接到两频率系数表，保留左表实际平方质量和右表实际权重平方。证明使用 `e_{ur}(r v)=e_u(v)`，故不需要对素数模分解额外选择代表元；实际第一盒的 `u,r` 互素保证每个固定 `η₀ mod r` 的遍历恰好一次。

**尺度与界限。** 每个 `δ` 允许至多 `J` 个 `η₀`，权模至多 1。对 `c,δ` 合计后，上式与联合 Parseval 给出原归一化费用 `H√(J/S)`。若所选 `η₀` 对同一个 `c` 的所有差值都共用，利用系数列的余类密度界，联合质量可再乘 `J/S`，费用变为 `J H/S`。这样可以在不要求差值单射的前提下得到原固定模 `r` 删带；只为此删带时，无需删掉普通差碰撞。后者仍是书面尺度结论，不把余类限制推广到随 `j` 改变的权重。所有 `η₀` 都留下时该界不提供所需幂节省，第一盒剩余主要频率未消去。

复验需先编成 `CleanFourierMask.olean`，再让 `RowPhaseBound.lean` 看见它。从仓库 `lean/`（如果文件实际不在 `collab/dot/`，替换 `dir`）：

```sh
dir=../collab/verification
out=$(mktemp -d)
lake env lean --root="$dir" -o "$out/CleanFourierMask.olean" "$dir/CleanFourierMask.lean"
base=$(lake env printenv LEAN_PATH)
LEAN_PATH="$out:$base" lake env lean -DwarningAsError=true "$dir/RowPhaseBound.lean"
```

Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`，4 项审计仅有 `propext`、`Classical.choice`、`Quot.sound`；无警告。代码 SHA-256：`5b7fa1c59fc07c73666545b226e8996f540c513a4097f165035baeb10e97b2f7`。
