# Lean 复验

协作检出的 `lean/` 带有 Lean `4.36.0` 的版本文件、Mathlib 及其传递依赖的锁文件，以及综合规约直接用到的九个上游 Lean 模块。Mathlib 锁定在 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。九个模块来自上游固定提交 `c352f8c25f14d49dd54fbc718ddd5100f18e44b9`，许可证随源码保存。[上游提交](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/c352f8c25f14d49dd54fbc718ddd5100f18e44b9) · [上游许可证](../lean/UPSTREAM-LICENSE.txt)

## 核对归档与声明

Linux 或 WSL 在仓库根目录运行 `(cd handoff && sha256sum -c SHA256SUMS.txt)`。Windows PowerShell 可用 `Get-FileHash -Algorithm SHA256 -LiteralPath handoff/frozen-statement.txt` 对照以下数值。

| 校验对象 | SHA-256 |
| --- | --- |
| 冻结类型文件，UTF-8，无末尾换行 | `3ec14b8982fffac262e2a4881fb61eafe37b483f5cbd72d8da82f6041e637ade` |
| 任务文件第 3 行完整声明，UTF-8，不含行末换行 | `e4e6e9256ddc160875760bb0ffdf16662b835f2fdcd2711bffb2d9d10d2b9e5d` |

任务 ID 的末段取 `"goldbach\n"` 与冻结类型原字节拼接后 SHA-256 的前 24 位。

## 检查冻结任务和规约

使用安装了 Elan、Git 和 Python 3 的环境。从仓库根目录执行以下命令，首次获取 Lean 和 Mathlib 缓存需要网络。提交变更时沿用锁文件。

```sh
cd lean
lake env lean --version
lake exe cache get
lake build
lake env lean Conjectures/Cuts/Task2bd15430729e9a2871658f33.lean
cd ..
python scripts/check_reduction.py
```

冻结任务预期给出 declaration uses `sorry` 警告。复验脚本通过标准输入检查归档的规约，将历史版本里由 `Main` 提供的 GRH 证明改为显式参数，归档原件保留原样。脚本输出规约末端引理的 `#print axioms` 结果。Python 可执行文件名为 `python3` 的环境可使用 `python3`。

## 历史 GRH 构建与研究台复核

归档里的 `import Main` 指向从 `96a5ffa5cadcd194033bf049796a597b79c1efeb` 构建的 `LFunction_eq_zero_re`。归档公理审计列出 `propext`、`Classical.choice`、`Quot.sound`。协作检出复验的是显式接受 `Goldbach.GRH` 参数的规约。原始版本的完整复编还需同一工具链下单独构建该 GRH 源码及其传递依赖。[GRH 来源提交](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/96a5ffa5cadcd194033bf049796a597b79c1efeb) · [原始公理审计](../handoff/verified/receipt-audit.log)

冻结任务得到完整证明后，使用研究台向当前认领者发放的任务文件和私密提交流程。以同一提交的 Jenkins 裁决和任务台记录为准。这里锁定的上游贡献说明标明生产核验暂不支持 GRH 导入，正式送审时以届时的研究台规则为准。[研究台参与指南](https://www.movan.tech/goldbach/join-zh.txt) · [上游贡献说明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/c352f8c25f14d49dd54fbc718ddd5100f18e44b9/CONTRIBUTING.md)
