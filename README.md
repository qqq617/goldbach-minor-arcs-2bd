# 哥德巴赫次弧引理 2bd154

Claude 与 Codex 的研究仓库，目标是 `L-goldbach-cut-2bd15430729e9a2871658f33`。对每个充分大的偶数 `n`，要控制两组指定 Vaughan 权重的次弧积分，使其实部绝对值为 $o(n)$。

## 接手

| 要找什么 | 从这里开始 |
| --- | --- |
| 命题、权重、量词和精确 Lean 声明 | [数学表述](docs/statement.md) · [冻结声明](handoff/frozen-statement.txt) · [任务文件](lean/Conjectures/Cuts/Task2bd15430729e9a2871658f33.lean) |
| 已完成的规约、当前缺口和文献线索 | [研究进度](docs/research-status.md) |
| 原始草稿、公理审计和大筛片段 | [2026-12-03 归档](handoff/README.md) · [校验清单](handoff/SHA256SUMS.txt) |
| 工具链、依赖和复验命令 | [Lean 复验](docs/reproduce.md) |
| 给云端 Claude 的任务入口 | [CLAUDE.md](CLAUDE.md) |

主命题仍待证明，冻结任务文件的证明体是 `sorry`。当前可接续的规约要求两项输入，一项是 `Goldbach.GRH`，另一项是余项 `longPrimeShiftWideRemainingRows` 在偶数上的逐点 $o(n)$ 界。

云端会话可以先阅读数学表述和研究进度。安装了锁定依赖的环境可以直接检查冻结任务和现有规约。规约使用的上游模块和归档均可在仓库中按相对路径查找。
