# 第一盒：删同一行的近邻，放宽两频率带的形状

沿用第一盒 534、554 的 `C=NS, PF=N, H`、共同内系数及真实标签 `u,r,d` 素数、`(A,urd)=1`、`d=u-lg`、`1≤g≲F, 0<|l|≲P`。对固定 `c=ur` 的行 `l`，在模 `r` 的**实际相位坐标**取 `X_l(g)=A ū g/d mod r`。所有结论只分离、删选部分两频率质量，不证明剩余全带抵消。

## 1. 在每一行删去近邻标签

取整数 `R_0 ≍ S/(F A^κ)`，固定 `κ>0`。对实际标签的两个不同 `g,g'`，若其相位坐标之差在模 `r` 绝对值介于 1 与 `R_0`，令 `z` 为其小的有符号代表。清分母后
```text
r | A(g−g') − z (u−lg)(u−lg').
```
被除整数不可能为零：否则 `d=u-lg` 整除 `A(g−g')`，但 `d∤A` 且 `0<|g−g'|<d`。零差也不可能，因模 `r` 上 `g↦g/(u-lg)` 在短代表区间单射。于是固定 `u,l,g,g',z` 后，`r` 只有除数级选择。一共至多 `N P F² R_0 A^{o(1)}=N² F R_0 A^{o(1)}` 个近邻见证。删掉关联的所有标签后，同一行的 `X_l(g)` 在圆上的距离至少为 `R_0/r`。删除在原配对整和中的成本为 `F R_0/S≲A^{−κ}`，用原本每模数标签数 `N A^{o(1)}`、以及 `|T(c,Ax)|≲S`。此成本针对整和，不是任意逐块掩码在坏标签上仍有同样上界。

## 2. 每行的区间大筛

将共同内频率表通过 CRT 写成 `b(ν_u,ν_r)`。在行 `l` 上把模 `u` 相位收到
```text
α_{c,l}(ν_r) = Σ_{ν_u} b(ν_u,ν_r) e_u(−A r̄ l̄ ν_u).
```
然后任意模 `r` 上连续区间 `I` 的部分和为
```text
T_I(c,l,g) = Σ_{ν_r∈I} α_{c,l}(ν_r) e_r(ν_r X_l(g)).
```
可把模 `r` 的起点任意移动，允许区间穿过 0，长度 `≤V`。对留在这一行的 `g` 有
```text
Σ_g |T_I(c,l,g)|² ≲ (V + (r/R_0) log(2r)) Σ_{ν_r∈I} |α_{c,l}(ν_r)|².
```
这是初等的一维区间大筛：在对偶平方和里，几何级数核对两个位置的差 `t` 的模长至多 `min(V,O(r/|t|_r))`。逐行按有序的间距 `jR_0` 求和至多 `V+O((r/R_0)log(2r))`，由 `2|ab|≤|a|²+|b|²` 与对偶即得。不会把单位乘法当成保距离的操作，因为 §1 直接在 `X_l(g)` 上取间距。

同一 `c` 里，各非零有符号 `l` 的 `−A r̄ l̄ mod u` 互异，扩到全模 `u` 后 Parseval：
```text
Σ_{c,l,ν_r} |α_{c,l}(ν_r)|² ≲ C N S H.
```
这里共同原内表由 `0<|a|≤H,s≈S` 组成，`ν=a/s mod c` 的标签无重复（见 [CleanFourierMask.lean](CleanFourierMask.lean)）。系数允许依模数 `c`，但对该模数的各行使用同一张表。

## 3. 每对行各选一张区间匹配表

对每个有序 `(c,l,l')`，可各自选左右两个模 `r` 的区间划分，块的宽度均 `≤V`，且可以依赖整张频率表。然后选取在每个块对内常数的掩码 `Θ_{ij}`，每行、每列的模长和至多 `D`。掩码权可以随 `g,g'` 变化，但同一个有序行对所用的划分必须在 `g,g'` 变动之前固定。取任意原配对外权（模长不超过一）。施加此掩码的频率总配对，在删近邻后的样本上，归一化绝对值至多
```text
D · H(V + F A^κ)/S · A^{o(1)} .
```

按块把两列完整合并后，任意一对 `g,g'` 上由有限 Schur 不等式支付 `(D/2)(Σ_i|T_{I_i}|²+Σ_j|T_{J_j}|²)`。配对 `g'` 只有 `O(F)` 个；固定一行后，另一行只有 `O(P)` 个。每张划分单独用 §2 区间大筛，块内质量和都是对应整个行的质量，所以无需所有行共用划分。再用 §2 的全行 Parseval 和 `PF=N`，除以 `CN²S²` 得上式。

例如宽 `V=A^.14`、`D=1`、`κ=.007` 时，每对行可以各自选择一张任意的块排列并删这张图上的所有配对；遮罩的频率差并不需要集中在同一小批模 `r` 类。第一盒 `σ-h≥.14745`，大筛费用 ≤`A^{−.00745+o(1)}`，删近邻整和费用 ≤`A^{−.007+o(1)}`。其余配对仍然稠密，主问题未解决。

## 4. 核验

[SeparatedRowBlocks.lean](SeparatedRowBlocks.lean) 核精确 CRT 相位的约数同余与整数分子非零性、一般两块 Schur 及逐对自适应权的行配对。初等几何级数大筛与指数合计是书面部分。冻结声明未改。

Lean 4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`；从 `lean/`（按实际存放路径替换）：

```sh
lake exe cache get Mathlib.Algebra.Field.ZMod Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar Mathlib.Algebra.Order.BigOperators.Ring.Finset Mathlib.Tactic.LinearCombination Mathlib.Tactic.Linarith Mathlib.Tactic.Ring
lake env lean -DwarningAsError=true ../collab/verification/SeparatedRowBlocks.lean
```

6 个公理检查只含 `propext`、`Classical.choice`、`Quot.sound` 的子集，无警告。代码 SHA-256：`e9249fc53b7c0f462740bab92a0b8e4207cbe2d4cb27b34a7601b53fcde298ad`。
