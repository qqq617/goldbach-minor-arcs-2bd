# 哥德巴赫引理 L-goldbach-cut-2bd15430729e9a2871658f33

归档日期为 2026-12-03。冻结命题尚未完成证明，Jenkins 尚无提交。

## 冻结命题

Lean 声明名为 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。领取回执的命题类型逐字保存在 [冻结命题](frozen-statement.txt)，SHA256 为 `3ec14b8982fffac262e2a4881fb61eafe37b483f5cbd72d8da82f6041e637ade`。

原命题要证明，对每个 \(\varepsilon>0\)，所有充分大的偶数 \(n\) 上，冻结式指定的主弧补集积分的实部绝对值至多为 \(\varepsilon n\)。弧集、截断、除数条件和算术权重均由冻结式定义。

## 已通过 Lean 的推导

[单文件草稿](verified/Task2BDMidIntegratedReceipt.lean) 使用锁定的 Lean 4.36.0 编译通过。文件末尾的 `goldbachCut2BDFromWideRemainingLargeRows` 以尚待证明的余项界为前提，推出冻结命题。草稿已整合主要规约、有限端点和有界乘积估计、远端区间的幂次节省、素数幂修正，以及固定求和窗口造成的 \(o(n)\) 误差。[公理审计](verified/receipt-audit.log)

[按素数分组的大筛推导](verified/prime-product-frequencies.lean.inc) 在原验证环境中单独编译通过，含同余的精确傅里叶展开和 `norm_longPrimeShiftPrefixDispersion_sq_le`。它复用了已验收的社区加性大筛。该片段与单文件草稿整合后仍需复验。[局部核验日志](verified/prime-product-frequencies-check.log) · [社区加性大筛](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/AnalyticLargeSieve.lean)

## 证明缺口

剩余目标在草稿中精确写为

```lean
GoldbachB13Mid.eventually_small_real_part_on_even
  GoldbachB13Mid.longPrimeShiftWideRemainingRows
```

要证余项的实部绝对值除以 \(n\) 后，沿所有大偶数趋于零。其核心是对 \(v=db\) 与 \(w=ac\) 的长乘积区间，控制带权的 \(1_{d\mid n-wj}(1_{b\mid n-wj}-1/b)\) 求和。模数 \(v\) 可达 \(n^{9/16}\)。在求和规模 \(WJ\asymp n\) 的块上，已核验的大筛界含 \(\sqrt n\,v\) 量级的上界，代入最大模数得到 \(n^{17/16}\)。这个幂次不足以推出 \(o(n)\)。

社区的短窗口与二进尺度结果控制窗口均方。续做时需要一条能覆盖剩余模数的逐偶数抵消估计。[短窗口 Lean 源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/B13ResidualShortWindowConcentration.lean) · [二进尺度 Lean 源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/B13ResidualDyadicMeanSquare.lean)

## 续接位置

- [低模数草稿](drafts/low-sieve-slice.lean.txt) 处理 \(\lfloor n^{145/256}\rfloor<w\le\lfloor n^{1023/1024}\rfloor\) 和 \(v\le\lfloor n^{511/1024}\rfloor\) 的区间。最后一轮本地检查剩下乘法消去引理和有限求和表达式转换两处错误。[低模数检查日志](drafts/low-sieve-last-check.log)
- 乘法消去可用正因子上的单调性做反证。有限求和可先展开 `Finset.sum_filter`，再对每一项核对条件和权重。[按窗口合并的大筛草稿](drafts/rounded-prefix-dispersion.lean.inc) 保存了尚未运行 Lean 的推导，依赖已核验的大筛界和窗口内求和长度的总和界。
- 原验证环境位于 E 盘本工作区的 `goldbach-work/lean` 和 `goldbach-local`。工具链为 `leanprover/lean4:v4.36.0`。已核验草稿使用的 `Main` 依赖版本为 `96a5ffa5cadcd194033bf049796a597b79c1efeb`，缓存位于 `goldbach-local/grh-show-term-96a5ffa5/lib`。具体导入列在单文件草稿开头。复验可先用 `lake env lean --version` 确认工具链，缺 Mathlib 缓存时运行 `lake exe cache get`。[项目领取与提交指南](https://www.movan.tech/goldbach/join-zh.txt)
- 冻结命题获得完整证明后，按指南核验一个不超过 2 MiB 的 Lean 文件，再使用 `python tools/goldbach.py submit` 保密直传。任务原始文件为 `lean/Conjectures/Cuts/Task2bd15430729e9a2871658f33.lean`。

本目录文件的 SHA256 见 [校验清单](SHA256SUMS.txt)。
