# 第一盒短伸缩：有理匹配、样本单射与同时删碰撞

与 [逐对伸缩笔记 §2、§3、§6](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1692168e1c259c51e340d9c6a27648069bfa438b/collab/dot/2026-12-16-first-box-pair-dilates.md) 配套。这里证明有限恒等式和删选接口，不改冻结任务，不假设 GRH。

- **有理匹配（`match_signed`、`same_dilate`）。** 把
  $kg_1/d_1-kg_2/d_2=k'g_3/d_3-k'g_4/d_4$
  按互异的素数分母合并。清分母后模该素数，组内带符号分子被该素数整除；其绝对值严格小于分母，所以每组分子为零。异分母时按符号强制两对分母分别相等；同分母且第一对不重合时，四分母全等，保留带符号的分子差条件。固定有序层对后，相同分母给出各自相同的 $g$，于是两种情况均能消去非零差而得到 $k=k'$。
- **单样本坐标恢复（`recover_from_sample`）。** 对 $x=g/d\bmod ur$，模 $u$ 得 $x=-1/l$。恢复带符号的 $l$ 后，模 $r$ 交叉相乘、代入 $d=u-lg$，得 $u(g-g')=0$，恢复 $g$ 并进而恢复 $d$。精确条件为两侧分母可逆、模 $u$ 两个 $l$ 非零、模 $r$ 的 $u$ 非零、$|l-l'|<u$、$g,g'<r$。无需在模 $r$ 预先对 $g$ 求逆。
- **同时删选（`badPairs_card`、`goodPairs_weighted`）。** 把坏对定义为有序非平凡碰撞第一端的对标签之投影（碰撞关系是对称的）。删去的对数不超过有序碰撞数；在剩余对与**全部**伸缩参数的乘积上求任意非负测试权，至多是全像上的一次求和，不出现乘数 $L$。该结论逐有序层对适用，不声称不同层的像不交。
- **两频率剪切（`shear_phase`）。** 残余频率 $k\nu-\mu$ 保留在第二相位，频率映射是对合。这说明清洁差抽样的界本身不会消去第二相位。

本文件未核 $D\ne0$ 的算术计数、整体指数界、解析矩或两频率色散，也不证明原第一盒目标。给定这些输入，可把有限删选与线性配对直接接上。

在 `5cde371d12f8a39f4681a1241292b40035bdb077` 对应的工作副本中，使用 Lean 4.36.0（`611c117bf`）、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。假定文件放至 `collab/dot/`，从 `lean/` 运行（如另有存放位置，替换最后路径）：

```sh
lake exe cache get Mathlib.Algebra.Field.ZMod Mathlib.Data.Nat.Totient Mathlib.Data.ZMod.Units Mathlib.Tactic.FieldSimp Mathlib.Tactic.Ring Mathlib.Tactic.LinearCombination Mathlib.Algebra.Order.BigOperators.Ring.Finset
lake env lean -DwarningAsError=true ../collab/dot/SignedPrimeMatching.lean
```

无警告通过；17 个公理检查均只含 `propext`、`Classical.choice`、`Quot.sound` 的子集。SHA-256：`eaacc57c3c714576ff5a45fe1bc619cc8603b25a3efe8cf8d436db701f3d07ba`。
total 24K
-rw-r--r-- 1 agent agent 5.5K Dec 16 02:41 FirstBoxPairDilates.md
-rw-r--r-- 1 agent agent 6.9K Dec 16 03:02 FirstBoxTwoFrequencyStrips.md
-rw-r--r-- 1 agent agent 4.3K Dec 16 02:42 check_first_box_pair_dilates.py
