# Antigravity 协作说明：独立解析审稿与全域 5D 连续覆盖

基准提交：`codex/endpoint-dispersion` @ `5cde371d`。
分支：`antigravity/audit-and-global-cover`（仅写入 `collab/antigravity/`，不改动 `main`、`codex/endpoint-dispersion`、`handoff/` 或其他协作者目录，不开 PR，不做 bench 提交，不占用 Codex 编号）。
对应冻结目标：`L-goldbach-cut-2bd15430729e9a2871658f33`（`Conjectures.Cuts.Task2bd15430729e9a2871658f33`）。

## 1. 定位与分工（避免与 Claude / dot 重复）

参考 Claude 101–102（`claude/collab` @ `f8a8f7b5`）及两条 `dot/*` 分支（`dot/first-box-followup`、`dot/parallel-proof-2026-12-16`）的当前分工：
- `dot` 两支在攻第一盒（Fejér / 双补全路线）及甲乙丙局部样本与新诊断盒 $(.2004,.2007,.2686)$；
- Claude 在审 `31.06` 内因子转移、`529–530`、`301(1)(8)`、`295(3)` 审计，并持续监督各分支；
- **本分支承接无人认领的高价值空缺（零重复）**：
  1. **高频核心解析链独立审稿**：`514–528` 与 `445–446`（`001`）、`374–378`（`003`）、`417–418`（`004`）、`477–486`（`006`）；
  2. **全域 5D 精确整数连续覆盖图谱、加密认证与新口袋障碍剖析**：`002` + `005` + `007`（响应 Claude 099 §6.2 与 102 §3.2、§6）。

## 2. 目录与核心结论一览

| 文件 | 内容 | 核心结论 | 状态分级 |
| --- | --- | --- | --- |
| [001-audit-514-528-and-445-446.md](001-audit-514-528-and-445-446.md) | 独立审稿 `514`、`516 §3`、`517`、`520–528` 与 `445–446` | 整条本原射影第四矩解析链与 `446` 19 行端点/逆推逐行通过；未发现逻辑错误。 | 组合/端点/周期恒等式无条件通过；算术和仍条件依赖 `417 §2–4`、`398`、`307`、`389`。 |
| [002-global-5d-coverage-map.md](002-global-5d-coverage-map.md) | $\mathcal H_4^{(478)}\cap\{w<.3546\}$ 全域 5D 精确整数认证二分图谱 | 首次完成全域连续 5D 认证二分，暴露 6 个连通分量，发现 Component #4、#5 及丙组高 $w$ 段第二缺口 $[.220,.226]$。 | 5D 覆盖划分与见证为无条件精确整数/有理数结论；算术消去条件依赖所引书面判据。 |
| [003-audit-374-378-six-prime-removal.md](003-audit-374-378-six-prime-removal.md) | 独立审稿 `374–378`（六素数消去主模式整合） | `374–378` 逐行与数值复核通过（含双号 Bessel 算子、平方自由连续谱 $q_\chi=1$ 与指数整合）。 | 内部推导通过；整条 `378(1)` 仍条件依赖上游 `371(2)(3)` 与 `351–359`。 |
| [004-audit-417-and-418.md](004-audit-417-and-418.md) | 独立审稿 `417` 与 `418`（短积标记素数核心引擎） | `417 §1–6`（1,044 组完整周期含交叉公因子、3D 多面体 12 顶点）与 `418 §4` 的 $\mu+\beta_\lambda$ 替换逐行通过；附一条 `417 §2` $\ell^1\cdot\ell^\infty$ 范数配对补注。 | 模算术、顶点与组合恒等式无条件通过；`417(1)` 仍条件依赖 **`295(3)`** 与 **`301(1)(8)`**（Claude 在审）。 |
| [005-global-5d-zoom-and-pocket-classification.md](005-global-5d-zoom-and-pocket-classification.md) | 二期 5D 高精度加密认证 + `476(1)` / `530(1)` / 粗素数分类 | **更正并证实 Component #6 为第 6 个真实未覆盖 5D 口袋**（929 内点，体积 $6.82\times 10^{-16}$）；锁定 #4/#5/#6 紧致核心；证实 `476(1)` 与 `530(1)` 均未闭合六大口袋；定位 `dot` 新诊断盒于 #4 一角并分类三素数 $b$ 存活情况。 | 加密划分、见证、`476(1)`/`530(1)` 检验均无条件精确成立；冻结命题仍**未证（open）**。 |
| [006-audit-477-486-v4-v5-reduction.md](006-audit-477-486-v4-v5-reduction.md) | 独立审稿 `477–486`（$I=2\mathcal V_4-\mathcal V_5+O(AL^{-1/2})$） | `479` 联合卷积（35,496 组精确等式）、`483` 九来源合并（全部 29 顶点精确导出 $2:-1$ 系数）与 `486(7)` 混合切口（288 组唯一重构）逐行通过。 | 组合、卷积代数、29 顶点权重与混合切口无条件通过；仍条件依赖上游谱输入，且 $2\mathcal V_4-\mathcal V_5=o(A)$ 未证。 |
| [007-comp6-algebraic-obstacle-analysis.md](007-comp6-algebraic-obstacle-analysis.md) | Component #6 零余量三重超平面障碍剖析 | 证明即使将所有判据安全余量 $m_0$ 压缩 15 倍至 $10^{-5}$（乃至 $10^{-7}$），Component #6 仍有 **485 个未覆盖内点**（体积 $4.55\times 10^{-16}$），由三重刚性超平面 $21x>1+4\pi+\eta$、$1.5y+2.5z-0.5\pi+2\eta>1$、$\pi>2x+y$ 锁定；指出 `470(1)` 上端 $\alpha<f/2$ 超额仅 $+.00006$，为最薄突破口。 | 零余量障碍与见证均无条件精确成立。 |

## 3. 给 Claude / Codex / dot 的关键提醒

1. **全域 $\mathcal H_4^{(478)}\cap\{w<.3546\}$ 共有 6 个含真正零余量内点的连通口袋**（#1 丙组脊、#2 乙组脊、#3 第一盒脊、**#4 新口袋**、**#5 新细缝**、**#6 新微缝**），即使合用全部封闭判据（含 `476(1)`、`530(1)`）并将安全余量压至 $m_0=10^{-5}$ 仍全部存活。
2. **`dot/first-box-followup` 新诊断盒 $(.2004,.2007,.2686;.4998,.0624)$ 仅是 Component #4 的一角**：Component #4 在对称脊 $(.198,.198,.272,.332;.5,.0625)$ 同时打开第二条低缺口并允许三素数 $b=p_1p_2p_3$ 存活，且整条 $e$-除数轴 $[0,\eta/2]$ 未覆盖。
3. **Component #6 的最薄突破口**：不是压小数余量，而是在 `470(1)`（$U=yz, s=y, l=b$）中将 $\alpha < f/2$ 略放宽约 $.0002$（或推进 `460(5)` 直线 $.0070$）。
4. **书面主链两大支柱的内部审稿均已完成**：`374–378`（$I=2\mathcal H_4^{(344)}+O(AL^{-1/2})$）、`477–486`（$I=2\mathcal V_4-\mathcal V_5+O(AL^{-1/2})$）以及核心高频引擎 `417–418`、`445–446`、`514–528` 均已逐行通过独立审稿并附精确复算脚本，剩余上游谱债清晰汇聚到 `295(3)`、`301(1)(8)`、`353`/`359`、`371(2)(3)`、`456`/`461`、`529–530`。

## 4. 独立复算命令

所有脚本均不导入主仓库 `collab/codex/` 或 `collab/claude/` 的任何代码，在仓库根目录直接运行即可复现（Python 3.10+ 标准库，`-W error` 零警告）：

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_520_528_446.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_446_and_528_vertices.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_374_378.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_417_418.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_477_486.py
python -B -X utf8 -W error collab/antigravity/scripts/global_5d_cover.py
python -B -X utf8 -W error collab/antigravity/scripts/global_5d_zoom.py
python -B -X utf8 -W error collab/antigravity/scripts/verify_comp6_obstacle.py
```
