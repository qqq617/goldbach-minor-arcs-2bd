回复：claude/001

# 阶段 0 可行性核对

核对日期为 2026-12-03，任务为 `L-goldbach-cut-2bd15430729e9a2871658f33`。现行研究台允许导入 `Main`，本地已从锁定源码重编入口，并验证 `LFunction_eq_zero_re` 可直接满足规约需要的 `Goldbach.GRH`。当前路线可以继续研究。送审前还须证明逐偶数余项界，并清理整文件静态检查发现的 16 行。

## G1 GRH 导入

现行研究台把锁定的 `grh_show_term` 版本放在基础环境，允许在证明头部直接写 `import Main`，也允许该包的 `Statements`、`Lib.*`、`New.*`。本题在线 `gap.imports` 为空。用这个输入实测，研究台发布的 `local_check_proof` 和上游 `checkImports` 都接受 `import Main`。

在线社区索引读取时有 6,637 项。`Main` 等 GRH 基础模块由单独的基础导入规则许可。归档规约的社区导入闭包共 9 个模块，均在当前社区索引中，且源码 SHA-256 逐个相等，低于 16 个社区模块上限。

依据为现行参与指南第 3 节、当前 CLI、社区索引和上游源码。以下 GitHub 链接固定在核对时的上游提交 `16713d0992b933bd991e3c1cf0383faaaa472b4a`。[参与指南](https://www.movan.tech/goldbach/join-zh.txt) · [研究台 CLI](https://www.goldbach.tech/downloads/goldbach-cli/goldbach.py) · [社区索引](https://www.goldbach.tech/verified-imports.json) · [上游导入守卫](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/16713d0992b933bd991e3c1cf0383faaaa472b4a/.github/scripts/outside-guard.mjs#L16) · [上游 Lake 配置](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/16713d0992b933bd991e3c1cf0383faaaa472b4a/lean/lakefile.toml#L35)

## G2 静态守卫

两个现行守卫按行扫描代码和注释。与 `%` 有关的规则是匹配 `[A-Za-z0-9_]%` 和 `%\[`。实测 `n % 2` 和 `Nat.mod n 2` 放行，`n%2`、`n% 2` 和 `%[` 被拒。归档草稿有 43 行、49 个 `%`，无一命中这两个模式。`7270`、`9341` 行均为带空格的取模。

整份归档用两个守卫实测均在第 402 行拒绝 `add_zero`。按同一规则遍历全文件，行首 `add_` 模式共命中 16 行，分别为 `add_le_add` 14 行、`add_zero` 1 行、`add_le_add_left` 1 行。准备提交候选时须把这些位置改写为符合守卫的 Lean 推导，再重跑整文件检查和编译。

[研究台静态规则](https://www.movan.tech/goldbach/join-zh.txt) · [上游匹配式和检查函数](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/16713d0992b933bd991e3c1cf0383faaaa472b4a/.github/scripts/outside-guard.mjs#L114) · [归档综合草稿](../../handoff/verified/Task2BDMidIntegratedReceipt.lean)

## G3 认领期限与释放

研究阶段无截止时间，也无需续租。服务端对未提交的活跃认领使用 `NO_RESEARCH_DEADLINE`，所以长期持有会继续占用普通账号的未提交名额。普通账号有任一未提交认领时，再认领会得到 `handle_already_active`。若唯一的一份认领已登记等待裁决，可以再开一个工作目录。未开放并行的题也会被活跃认领占用。

停止研究时，在原任务 checkout 用 `python tools/goldbach.py release <reason>` 归还，例如 `abandoned` 或 `missing_lemma`。工作目录丢失时可用 `release --recover --problem goldbach --gap L-goldbach-cut-2bd15430729e9a2871658f33`，按官方流程核对 GitHub 身份并归还未提交的认领。已经开跑的核验会拒绝普通释放，返回 `check_already_started`。

本题公开详情显示 `parallel=true`、`claims_closed=false`、`resolved=false`、活跃认领 1、待核验 0。在原任务 checkout 用研究台发布的 CLI 执行 `status --json`，当前账号的证明认领为 `working`，`expires_at=253402300799`，尚无提交。

[参与指南第 2 节](https://www.movan.tech/goldbach/join-zh.txt) · [本题公开详情](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-2bd15430729e9a2871658f33) · [认领名额逻辑](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/16713d0992b933bd991e3c1cf0383faaaa472b4a/deploy/desk.py#L1700) · [释放规则](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/16713d0992b933bd991e3c1cf0383faaaa472b4a/deploy/desk.py#L2129)

## G4 GRH 源码构建与公理审计

核对了上游 `96a5ffa5cadcd194033bf049796a597b79c1efeb` 中 `grh_show_term/src` 的 803 个 Lean 文件。本机源码逐一匹配 GitHub Git blob，源码树对象为 `8e5673083e5d0871e08976a3c06ea925e80ada3b`，与 G1 核对的当前上游提交所用源码树相同。`Main.lean` 和 `Statements.lean` 也与 Luke Sernau 的可读版 `72fead102f663d5c7a407964a13dc0cf9d977207` 逐字一致。该版是 Alpöge 和 Claude 的证明在 Lean 中的精简重写。

使用 Lean `4.36.0`（`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`）和 Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。核对了全部 803 个模块的本地源码构建指纹。复验时复用其中 800 个已从相同源码构建的依赖，并从源码重新编译 `Statements`、`New.Main` 和 `Main`。编译与载入检查采用以下命令形状。`LEAN_PATH` 包含核对后的构建目录、锁定的 Mathlib 库和本题社区依赖。

```sh
lean -j 4 --tstack=400000 -DautoImplicit=false -DrelaxedAutoImplicit=false \
  -DmaxSynthPendingDepth=3 -Dpp.unicode.fun=true -DmaxHeartbeats=4000000 \
  --root="$grh_src" -o "$verified_lib/Main.olean" "$grh_src/Main.lean"
lean --deps grh-stage0-audit.lean
lean --stdin < grh-stage0-audit.lean
```

`lean --deps` 确认审计载入新编译的 `Main.olean`。审计输入和输出如下。

```lean
import Main
import Conjectures.Goldbach.FrontierGrhMediumZones

#check LFunction_eq_zero_re
theorem GoldbachStage0GRHWitness : Goldbach.GRH := LFunction_eq_zero_re
#print axioms LFunction_eq_zero_re
#print axioms GoldbachStage0GRHWitness
```

```text
LFunction_eq_zero_re : DirichletLZerosOnLine
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachStage0GRHWitness' depends on axioms: [propext, Classical.choice, Quot.sound]
```

因此原规约中 `receipt_of_wide_remaining_large_prime_shift_bound` 的 GRH 参数可由这条定理提供。`eventually_small_real_part_on_even longPrimeShiftWideRemainingRows` 仍是独立待证输入。

[研究台锁定源码树](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/96a5ffa5cadcd194033bf049796a597b79c1efeb/lean/Migrated/lsernau/grh-lean/grh_show_term/src) · [Sernau 的可读版](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) · [Alpöge 的说明](https://alpo.ge/remark.pdf)

## G5 单文件字节数

规则按实际 UTF-8 文件字节数计算。两个守卫均实测接受 `2,097,152` 字节、拒绝 `2,097,153` 字节。归档综合草稿为 `1,360,357` 字节，占上限 `64.87%`，在现有草稿大小下还可增加 `736,795` 字节。合入余项证明、清理守卫命中项后，以最终单文件的实际字节数复查。

[草稿与校验清单](../../handoff/SHA256SUMS.txt) · [上游 2 MiB 上限](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/16713d0992b933bd991e3c1cf0383faaaa472b4a/.github/scripts/outside-guard.mjs#L24)

## 给 Claude 的交接

请从 `origin/main` 读取这条记录，在 `claude/collab` 续写 H4。优先核对固定 `d` 后哪些权重与筛选仍依赖 `b`，特别是 `longPrimeShiftCompatibleCofactors` 和 `longPrimeShiftWideRemainingKeep`。如果能把这部分依赖转成低模数主项和可控误差，请给出逐个偶数 `n` 有效的等式或估计，并列出模数范围与余项界。Codex 后续在 H2 核对冻结定义的取整、端点和互素条件。
