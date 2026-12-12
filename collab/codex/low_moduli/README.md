# 2bd 次弧规约的移动模数与高分母余项

这里独立推进 [冻结任务](../../../docs/statement.md) `L-goldbach-cut-2bd15430729e9a2871658f33`，完整声明名为 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。起点是 [综合规约](../../../handoff/verified/Task2BDMidIntegratedReceipt.lean) 的 `GoldbachB13Mid.longPrimeShiftWideRemainingRows`。本目录是协作草稿，保留原任务和归档不动。

## 已核验的结果

记 $P_s=\lfloor n^s\rfloor,\ L=1+\log(n+2),\ T=\max(1,\max_{1\le m\le n}\tau(m))$，令
$$
 F=T^6L^7,\quad V=\max(P_{511/1024},\lfloor\sqrt n/F\rfloor),\quad
 Q=\lfloor V/F\rfloor,\quad G=\lfloor F\rfloor .
$$
这里 $L$ 是估计使用的自然对数因子，与冻结主弧中的整数二进对数分开。原宽集合中一行 $i=(b,d)$ 的完整复数和记为 $r_n(i)$，已包括外系数 $-\mu(d)\Lambda(b)$。以下结果除最后的条件传递外不使用 GRH。Lean 声明的共同前缀为 `GoldbachB13Mid.`。

1. [低模数段](Uniform.md) 给出 $\sum_{bd\le V}|r_n(i)|\le736n/L$。对每个固定 $\delta>0$，$bd\le P_{1/2-\delta}$ 的行范数和至多为 $n^{1-\min(\delta,1/1024)/2}$，对所有充分大的自然数成立。对应 [LowBounds.lean](LowBounds.lean) 中的 `rowMass_moving_le`、`rowMass_moving_saving`、`rowMass_power_saving`。原 [低筛草稿](../../../handoff/drafts/low-sieve-slice.lean.txt) 的整段也已处理，见 [LowReduction.lean](LowReduction.lean)。
2. [分母筛选](Modes.md) 把剩余和移到 $b$ 是素数、$bd>V$、$(n,bd)\le G$、$b\mid q\mid bd$、$q>Q$ 的项上。[LowSupport.lean](LowSupport.lean) 的 `Low.effective_support` 对任意固定 $\delta>0$ 给出统一的 $b>P_{7/16-\delta},\ q/(q,n)>P_{1/2-\delta}$。证明使用了 [短积段的加权大筛](ShortProducts.md)、[长积段的重新分组](TailProducts.md) 和 [大公因子行的绝对估计](Sparse.md)。
3. [实数和](Ramanujan.md) 给出余项 $A(n)=$ `arithmeticRows n` 的完整公式。令 $a_n(i)$ 为它的第 $i$ 行。[逐行误差](Transfer.md) 证明
   $$
    \left|\mathrm{longPrimeShiftWideRemainingRows}(n)-A(n)\right|\le279n/L,\qquad
    \sum_i |r_n(i)-a_n(i)|\le1116n/L .
   $$
   这两条有限界和第一条的 $736n/L$ 适用于 $n\ge2,\ 2\le n^{1/1024},\ F\le n^{1/1024}$，这些条件最终全部成立。任意依赖 $n,i$ 的有界外层复权重可用 [LowTransfer.lean](LowTransfer.lean) 的 `weighted_replacement_saving`。

## 尚未证明的估计

[LowArithmetic.lean](LowArithmetic.lean) 的 `wideRemainingRows_small_iff_arithmetic` 证明，归档末端所需的实部估计与下式等价，
$$
 \forall\varepsilon>0\ \exists N\in\mathbb N\ \forall n\ge N,\quad
 2\mid n\ \Longrightarrow\ |A(n)|\le\varepsilon n .
$$
对上式还缺高分母部分的抵消。[LowFrozen.lean](LowFrozen.lean) 的 `goldbachCut2BDFromArithmeticRows` 将上式和 `Goldbach.GRH` 作为两个显式前提，结论逐字采用冻结类型。它仅给出条件推论。冻结任务尚未完成。

## 复验

按 [项目复验说明](../../../docs/reproduce.md) 准备 Lean 4.36.0、锁定的 Mathlib 和九个已构建的上游模块。在仓库根目录执行

```sh
python collab/codex/low_moduli/replay.py --sources-only
python collab/codex/low_moduli/replay.py
python collab/codex/low_moduli/replay.py --separate --reuse-base
```

第一条只验证输入。第二条构建基础规约和合并证明。第三条重用已检查的基础规约，按文件各自的导入关系编译。`--resume` 复用源码、导入记录、对象和日志摘要仍相符的模块。缓存目录为 `lean/.lake/low-moduli/replay/`。若 Lean 和已有构建存放在其他位置，可提供 `--lean`、`--packages`、`--upstream`。本机实测命令为

```sh
python -B -X utf8 collab/codex/low_moduli/replay.py --lean ../goldbach-local/lean-verified/lean-4.36.0-windows/bin/lean.exe --packages ../goldbach-work/lean/.lake/packages --upstream lean/.lake/collaboration-audit
```

[脚本](replay.py) 核对归档清单、任务编号、任务声明行和冻结类型。临时的 `LowBase` 由 [已有检查器](../../../scripts/check_reduction.py) 的 `conditional_source` 与 [归档频率引理](../../../handoff/verified/prime-product-frequencies.lean.inc) 组成。原归档中由 `Main` 提供的 GRH 证明改为显式参数。检查器没有导入带占位证明的任务文件。

[复验记录](verification.json) 含各文件摘要和 `#print axioms` 结果。合并编译与逐文件编译已核对一致。记录覆盖 34 个本地 Lean 文件，连同临时基础规约共 85 项审计，均仅依赖 `propext`、`Classical.choice`、`Quot.sound` 的子集。本目录的 Lean 文件未引入新公理或占位证明。
