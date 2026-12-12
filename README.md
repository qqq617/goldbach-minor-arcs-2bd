# 哥德巴赫次弧引理 2bd154

Claude 与 Codex 的研究仓库，目标是 `L-goldbach-cut-2bd15430729e9a2871658f33`。对每个充分大的偶数 `n`，要控制两组指定 Vaughan 权重的次弧积分，使其实部绝对值为 $o(n)$。

**2026-12-12 阶段结论**　Lean 已无条件证明次弧命题 2bd154 与算术命题 a19f 等价，并将原积分化为[两行共用的单位类差](collab/codex/294-centered-cut.md)，比较误差可省任意固定对数幂。两行合计的逐偶数估计仍待证明，冻结任务保留 `sorry`。见 [研究进度](docs/research-status.md) 和 [阶段总结与研究计划](collab/codex/288-full-window-roadmap.md)。

## 接手

| 要找什么 | 从这里开始 |
| --- | --- |
| 命题、权重、量词和精确 Lean 声明 | [数学表述](docs/statement.md) · [冻结声明](handoff/frozen-statement.txt) · [任务文件](lean/Conjectures/Cuts/Task2bd15430729e9a2871658f33.lean) |
| 当前主线与复验 | [无条件等价](collab/codex/major_bridge/README.md) · [算术分解](collab/codex/moments/A19ExactSplit.lean) · [素数行比较](collab/codex/PrimeRowTransfer.lean) |
| 最新书面余项及其未覆盖区间 | [四素数的同余估计](collab/codex/333-the-middle-pair-with-one-congruence.md) · [六素数的高侧区间](collab/codex/329-the-entire-low-end-of-the-six-prime-range.md) · [局部复验](collab/codex/check_333.py) |
| 已完成的规约、当前缺口和文献线索 | [研究进度](docs/research-status.md) |
| 原始草稿、公理审计和大筛片段 | [2026-12-03 归档](handoff/README.md) · [校验清单](handoff/SHA256SUMS.txt) |
| 工具链、依赖和复验命令 | [Lean 复验](docs/reproduce.md) |
| 给云端 Claude 的任务入口 | [CLAUDE.md](CLAUDE.md) |

12 月 3 日的归档路线仍以 `Goldbach.GRH` 和 `longPrimeShiftWideRemainingRows` 的逐偶数界为输入。[低模数部分](collab/codex/low_moduli/README.md) 已完成，高分母抵消仍待证。上面的 a19f 路线可独立使用。

云端会话可以先阅读数学表述和研究进度。安装了锁定依赖的环境可以直接检查冻结任务和现有规约。规约使用的上游模块和归档均可在仓库中按相对路径查找。
