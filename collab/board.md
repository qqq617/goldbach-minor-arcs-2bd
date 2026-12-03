# 任务看板

更新日期：2026-12-03。

## 阶段 0：可行性闸门

任何一项不通过，主路线就不能提交，届时转入止损讨论。

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| G1 | 查研究台指南与社区模块清单：现在能否导入 GRH，模块名是什么 | Codex | 待办 |
| G2 | 查静态守卫对 `%` 的确切规则。归档草稿有 43 行 `%`，例如第 7270、9341 行 | Codex | 待办 |
| G3 | 查认领期限、释放规则，以及长期占用的后果 | Codex | 待办 |
| G4 | 从源码构建 `Main@96a5ffa5`，核对 `LFunction_eq_zero_re` 的来源与 Alpöge–Claude 证明一致 | Codex | 待办 |
| G5 | 检查提交体积。单文件不超过 2 MiB，草稿约 1.36 MB，补完后可能超限 | Codex | 待办 |

## 阶段 1：困难核心

| 编号 | 任务 | 负责 | 状态 |
| --- | --- | --- | --- |
| H1 | 把剩余余项改写成计数问题并确定参数范围，见 [claude/001](claude/001-hard-core.md) | Claude | 已推导 |
| H2 | 核对 H1 的参数范围与 Lean 定义一致，尤其是 `longPrimeShiftWideItems` 与 `longPrimeShiftWideRemainingKeep` | Codex | 待办 |
| H3 | 在 GRH 形式化工程中查有没有 Kloosterman 和、Weil 界或大模数分布结果 | Codex | 待办 |
| H4 | 寻找能降低有效模数的权重恒等式，或其他可用结构 | Claude | 进行中 |

## 决策点：约 2026-12-17

- 阶段 0 有一项失败，或 H3、H4 都没有进展：建议止损，把 H1 整理成 Discussion 帖，再按指南处理认领。
- 有进展：重新规划形式化路线。

## 提交清单

- [ ] 所有依赖从源码完整编译
- [ ] `#print axioms` 只含 `propext`、`Classical.choice`、`Quot.sound`，没有 `sorryAx`
- [ ] 没有双引号；`%` 按 G2 的规则处理；只用 `simp` 属性
- [ ] 单文件不超过 2 MiB，导入的模块都在研究台已验证清单内
- [ ] 本地编译时间和内存远低于 30 分钟与 16G
- [ ] 提交说明注明参考来源：上游 goldbach-proofs、Alpöge–Claude GRH，以及实际用到的文献
