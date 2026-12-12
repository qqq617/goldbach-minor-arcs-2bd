# 2bd154 与 a19f 的逐点比较

本目录沿[冻结题面](../../../docs/statement.md)独立推进主弧扣除。所有新 Lean 声明位于 `GoldbachCollab.MajorBridge`。未改原始归档或冻结类型，也未对外提交。

**结论和范围。** Lean 已无条件证明两个冻结命题等价，且给出了逐点的复数模误差。证明不需要 GRH，也没有尚待补入的 Mertens 假设。两个命题共同需要的逐偶数估计仍未证明。

**给主线的交接。** 证明 a19f 后可直接调用 [BridgeFinal.lean](BridgeFinal.lean) 的 `GoldbachCollab.MajorBridge.receipt_of_a19f` 取得冻结的 2bd154。反向可用 `a19f_of_receipt`。若主线已转入 a19f 的逐偶数消去，本目录无需继续扩展。

记 \(I=(\lfloor N^{63/64}\rfloor,N-\lfloor N^{63/64}\rfloor)\cap\mathbb N\)，\(U=\lfloor N^{1/16}\rfloor,\ X=\lfloor N^{1/4}\rfloor,\ \ell=1+\log(N+2)\)，
\[
 P(t)=\sum_{d\mid t,\ 1\le d\le U}\mu(d),\qquad
 \mathcal B=\{\,\lfloor N^{111/256}\rfloor<b\le\lfloor N^{1/2}\rfloor:
 b\text{ 为素数且 }b\nmid N\,\},\quad H=\sum_{b\in\mathcal B}\log b/b .
\]
写 \(J_N\) 为冻结的次弧积分，保留原始锐截断与所有端点。令
\[
 \mathcal T_N=\sum_{\substack{av+bc=N,\ av\in I\\ U<a\le X,\ v>U,\ b\in\mathcal B,\ c\ge1}}
   P(a)\Lambda(v)(\log b)P(c),\qquad
 \mathcal C_N=\sum_{\substack{av\in I\\ U<a\le X,\ v>U}}
   P(a)\Lambda(v)P(N-av).
\]

| 结果 | 位置与条件 |
|---|---|
| 全周期恰为 \(\mathcal T_N\) | [BridgeExact.lean](BridgeExact.lean) 的 `exact_arc_split`，\(N>1\) |
| \(\lvert J_N-(\mathcal T_N-H\mathcal C_N)\rvert\le N^{9/10}\) | [BridgeConclude.lean](BridgeConclude.lean) 的 `minor_error`，所有充分大的自然数，无数论假设 |
| 2bd154 等价于中心化的算术估计 | 同文件 `frozen_iff_centred`，无数论假设 |
| \(\lvert J_N-\mathcal T_N\rvert\le N^{9/10}+2N/\ell^2\) | [BridgeFinal.lean](BridgeFinal.lean) 的 `pointwise_comparison`，所有充分大的自然数，无数论假设 |
| 冻结的 2bd154 和 a19f 等价 | 同文件 `two_bd_iff_a19f`，两个方向为 `receipt_of_a19f`、`a19f_of_receipt`，无数论假设 |

[逐素数比较](06-absolute-rows.md) 中，\(J_b,T_b\) 是固定右素数 \(b\) 的两行。[RowFinal.lean](RowFinal.lean) 的 `absolute_rows` 在同一上界下控制 \(\sum_b|J_b-T_b|\)，`uniform_rows` 允许随 \(N\) 任取右侧素数子集或模至多 1 的复权。

[LogRows.lean](LogRows.lean) 的 `absolute_rows_log` 得到更强的结论。每个固定 \(J\in\mathbb N\) 都有
\[
 \sum_{b\in\mathcal B}|J_b-T_b|\le N/\ell^J
\]
对所有充分大的自然数 \(N\) 成立。`pointwise_comparison_log` 给出原积分与总算术和的同样比较。`weighted_rows_log` 允许 \(|w_b|\le\ell^B\)，其中 \(B\) 也可为任意固定自然数。

### 已证明的一元估计与剩余问题

[MuBasic.lean](MuBasic.lean) 定义的 `MertensBound` 已由 [MertensTheorem.lean](MertensTheorem.lean) 的 `ordinary_mertens` 证明
\[
 \exists C\ge0\quad\forall t\in\mathbb N,\ t\ge1\quad
 \left|\sum_{j\le t}\mu(j)\right|\,(1+\log(t+2))^{101}\le Ct.
\]
[独立证明](05-ordinary-target.md) 用有限差分和离散 Fejér 插值恢复锐截断，只导入 Mathlib。`ordinary_mertens_all` 对任意固定的自然数次幂均成立。`harmonic_mu` 将 101 次幂的情形转成对所有所需模数统一的带互素限制估计。

回到原问题，仍需证明
\[
 \forall\varepsilon>0\ \exists N_0\ \forall N\ge N_0,\quad
 2\mid N\ \Longrightarrow\ |\Re\mathcal T_N|\le\varepsilon N.
\]
额外结论 `two_bd_iff_primeRow` 仍需要 a19f 的 `smallOnEven (aggregate small)` 与 `smallOnEven (aggregate middle)` 两个估计，均在定理签名中列出。

### 路线与来源

1. [主弧比较](01-major-arcs.md) 用短除数傅里叶级数逼近主弧上的右权，比较级数的次弧尾部再用 Parseval。
2. [逐行 CRT 证明](02-short-centre.md) 给出更一般的任意共用列权和指数型节省。这是独立的书面证明，其中指数型节省未在 Lean 中形式化。
3. [加权二阶矩](03-weighted-projection.md) 给出 Lean 使用的有限和证明，兼顾对角、非单位剩余类和空区间。
4. [一元化](04-remove-modulus.md) 用有限卷积、除数对数矩和双曲线求和去掉互素条件及倒数权。
5. [普通 Mertens 界](05-ordinary-target.md) 通过正则化的 ζ 函数、有限差分和离散傅里叶求和给出所需对数幂节省。
6. [逐素数绝对比较](06-absolute-rows.md) 把绝对值移到每个素数、除数对上，并在原积分中控制它们的和。
7. [任意固定对数幂](07-log-powers.md) 记录各步骤所需次数与常数的依赖。

定义和引理取自[已核验的归档](../../../handoff/verified/Task2BDMidIntegratedReceipt.lean)、[a19f 源文件](../moments/A19ExactSplit.lean) 及 [B13BilateralVaughanReduction](../../../lean/Conjectures/Goldbach/B13BilateralVaughanReduction.lean)。脚本明确列出所取行号，不取原命题证明体，不导入 Main。冻结入口对应 `Conjectures.Cuts.Task2bd15430729e9a2871658f33` 的命题类型，Lean 中用 `GoldbachB13Mid.receiptStatement` 和 `GoldbachCollab.Moments.A19.target`。

### 复验

按[项目复验说明](../../../docs/reproduce.md) 准备 Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 和上游模块。然后在本目录执行

```sh
python -B verify.py
```

脚本核对两个冻结类型 ID、归档和 a19f 源文件哈希，生成单一 Lean 文件，执行 Lean 并解析本目录每个定理的 `#print axioms`，最后执行标准库有限测试。产物写入 `lean/.lake/major-bridge/BridgeStandalone.{lean,log,json}`。`python -B verify.py --mertens` 单独核验一元估计并生成 `MertensStandalone.{lean,log,json}`。另有 `python -B verify.py --separate` 按模块依赖重建，以及 `python -B check_bridge.py` 单独运行有限检查。

2026-12-12 已完成单文件复验。全部 369 条本地定理通过公理检查，其中的 158 条 Mertens 定理及引理也单独通过，仅见 `propext`、`Classical.choice`、`Quot.sound`。已匹配的任务 ID 为 `2bd15430729e9a2871658f33`、`a19faddad0588bddb9af2f0e`。有限测试含 3,956 组 CRT、4,725 组相位、91 个缩放窗口、73,957 个带权三元组、1,932 组卷积与双曲线恒等式、72 组 Fejér 单位分解、38 组频率恢复，以及 63 个窗口中 279 个素数行、796 个素数与除数对的绝对比较。有限测试检查实现中的符号和边界，逐点渐近结论以证明为准。
