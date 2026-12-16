# Antigravity 协作说明：独立解析审稿与全域 5D 连续覆盖

基准提交：`codex/endpoint-dispersion` @ `5cde371d`。
分支：`antigravity/audit-and-global-cover`（仅写入 `collab/antigravity/`，不改动 `main`、`codex/endpoint-dispersion`、`handoff/` 或其他协作者目录，不开 PR，不做 bench 提交，不占用 Codex 编号）。
对应冻结目标：`L-goldbach-cut-2bd15430729e9a2871658f33`（`Conjectures.Cuts.Task2bd15430729e9a2871658f33`）。

## 1. 定位与分工（避免与 Claude / dot 重复）

参考 Claude 101–102（`claude/collab` @ `f8a8f7b5`）及两条 `dot/*` 分支（`dot/first-box-followup`、`dot/parallel-proof-2026-12-16`）的当前分工：
- `dot` 两支在攻第一盒（Fejér / 双补全路线）及甲乙丙局部样本与新诊断盒 $(.2004,.2007,.2686)$；
- Claude 在审 `31.06` 内因子转移、`529–530`、`301(1)(8)`、`295(3)` 审计，并持续监督各分支；
- **本分支承接无人认领的高价值空缺（零重复）**：
  1. **全域 5D 精确整数连续覆盖图谱、加密认证与新口袋刚性剖析**：`002` + `005` + `007` + `008`（响应 Claude 099 §6.2 与 102 §3.2、§6）；
  2. **核心解析链与高频谱基石独立审稿**：`514–528` & `445–446`（`001`）、`374–378`（`003`）、`417–418`（`004`）、`477–486`（`006`）、`440` & `468–471`（`008`）、`435–436`（`009`）、`567–573`（`010`）、`283` & `285–287`（`011`）、`351/353/359/364`（`012`）、`574–581` 例外集与五槽/六口袋扩展（`013`）。

## 2. 目录与核心结论一览

| 文件 | 内容 | 核心结论 | 状态分级 |
| --- | --- | --- | --- |
| [001-audit-514-528-and-445-446.md](001-audit-514-528-and-445-446.md) | 独立审稿 `514`、`516 §3`、`517`、`520–528` 与 `445–446` | 整条本原射影第四矩解析链与 `446` 19 行端点/逆推逐行通过；未发现逻辑错误。 | 组合/端点/周期恒等式无条件通过；算术和仍条件依赖 `417 §2–4`、`398`、`307`、`389`。 |
| [002-global-5d-coverage-map.md](002-global-5d-coverage-map.md) | $\mathcal H_4^{(478)}\cap\{w<.3546\}$ 全域 5D 精确整数认证二分图谱 | 首次完成全域连续 5D 认证二分，暴露 6 个连通分量，发现 Component #4、#5 及丙组高 $w$ 段第二缺口 $[.220,.226]$。 | 5D 覆盖划分与见证为无条件精确整数/有理数结论；算术消去条件依赖所引书面判据。 |
| [003-audit-374-378-six-prime-removal.md](003-audit-374-378-six-prime-removal.md) | 独立审稿 `374–378`（六素数消去主模式整合） | `374–378` 逐行与数值复核通过（含双号 Bessel 算子、平方自由连续谱 $q_\chi=1$ 与指数整合）。 | 内部推导通过；整条 `378(1)` 仍条件依赖上游 `371(2)(3)` 与 `351–359`。 |
| [004-audit-417-and-418.md](004-audit-417-and-418.md) | 独立审稿 `417` 与 `418`（短积标记素数核心引擎） | `417 §1–6`（1,044 组完整周期含交叉公因子、3D 多面体 12 顶点）与 `418 §4` 的 $\mu+\beta_\lambda$ 替换逐行通过；附 `417 §2` $\ell^1\cdot\ell^\infty$ 范数配对补注。 | 模算术、顶点与组合恒等式无条件通过；`417(1)` 仍条件依赖 **`295(3)`** 与 **`301(1)(8)`**（Claude 在审）。 |
| [005-global-5d-zoom-and-pocket-classification.md](005-global-5d-zoom-and-pocket-classification.md) | 二期 5D 高精度加密认证 + `476(1)` / `530(1)` / 粗素数分类 | **更正并证实 Component #6 为第 6 个真实未覆盖 5D 口袋**（929 内点，体积 $6.82\times 10^{-16}$）；锁定 #4/#5/#6 紧致核心；证实 `476(1)` 与 `530(1)` 均未闭合六大口袋；定位 `dot` 新诊断盒于 #4 一角并分类三素数 $b$ 存活情况。 | 加密划分、见证、`476(1)`/`530(1)` 检验均无条件精确成立；冻结命题仍**未证（open）**。 |
| [006-audit-477-486-v4-v5-reduction.md](006-audit-477-486-v4-v5-reduction.md) | 独立审稿 `477–486`（$I=2\mathcal V_4-\mathcal V_5+O(AL^{-1/2})$） | `479` 联合卷积（35,496 组精确等式）、`483` 九来源合并（全部 29 顶点精确导出 $2:-1$ 系数）与 `486(7)` 混合切口（288 组唯一重构）逐行通过。 | 组合、卷积代数、29 顶点权重与混合切口无条件通过；仍条件依赖上游谱输入，且 $2\mathcal V_4-\mathcal V_5=o(A)$ 未证。 |
| [007-comp6-algebraic-obstacle-analysis.md](007-comp6-algebraic-obstacle-analysis.md) | Component #6 零余量三重超平面障碍剖析 | 证明即使将安全余量 $m_0$ 压至 $10^{-5}$（乃至 $10^{-7}$），Component #6 仍有 **485 个未覆盖内点**（体积 $4.55\times 10^{-16}$），由三重超平面 $21x>1+4\pi+\eta$、$1.5y+2.5z-0.5\pi+2\eta>1$、$\pi>2x+y$ 锁定。 | 零余量障碍与见证均无条件精确成立。 |
| [008-audit-440-468-471-and-comp6-rigidity.md](008-audit-440-468-471-and-comp6-rigidity.md) | 独立审稿 `440`、`468–471` 兼证 $2\alpha<f$ 刚性 | `440(5)`/`471(3)-(4)` 正交投影提升与拼接、`440(10)` 混合互反、`468` $\xi$ 抵消与 `469(3)` Hecke 反演逐行通过；**证明 $2\alpha<f$ 被 `440` 同短积对角 $P^2/F$ 与大筛体积项刚性锁死**，故 `440`/`470` 框架无法闭合 Component #6。 | 投影、互反、Hecke 反演与刚性结论无条件通过；谱界条件依赖 `467`、`439`、`295(3)`、`287(5)`。 |
| [009-audit-435-436-balanced-box-dilation.md](009-audit-435-436-balanced-box-dilation.md) | 独立审稿 `435–436`（平衡盒同时放大法谱输入） | `435(2)/(7)/(8)/(9)` 层外素数模 $bs$ 正交与单列变换、`436 §4` 层外素数 $p=bs$ 的 Atkin–Lehner 陪集矩阵 $M\in\Gamma_0(st)W_t$（174 组精确零误差，对偶相位消去 $t$）逐行通过。 | 矩阵陪集、正交界与尺度放缩无条件通过；谱公式条件依赖 `283`、`285`、`286`、`287`、`351`。 |
| [010-audit-567-573-projective-large-sieve.md](010-audit-567-573-projective-large-sieve.md) | 独立审稿 `567–573`（射影大筛与任意分母 $2m$ 次矩） | **近乎完全自包含的无条件解析链**（仅依赖已审的 `520(1)–(2)`）：素数幂本原 Fourier（280 组误差 $7.47\times 10^{-14}$）、随机指数赋值、`572` 局部投影（1,103 组零消去 + 433 组上界）与 `573` 第一盒矩阶表逐行通过。 | 整条 `567–573` 链基于 `520` **无条件通过**。 |
| [011-audit-283-287-spectral-bedrock.md](011-audit-283-287-spectral-bedrock.md) | 独立审稿 `283` 与 `285–287`（两尖点 Voronoi 与换层谱基石） | `283` 素数分母矩阵与 $s'$ 消去、`285 §3` 旧形式生成函数展开（1,920 组局部 + 784 组全局含坏素数与 $k_2>1$ 精确零误差）、`286 §4` Haar 积分抵消与 `287 §5` 加权几何平均逐行通过。 | 矩阵、生成函数、换元与缩放无条件通过；谱大筛/测试构造条件依赖 Pascadi 引理、Young、Assing–Blomer–Li 与 `moments/005`。 |
| [012-audit-351-353-359-364-signed-transform.md](012-audit-351-353-359-364-signed-transform.md) | 独立审稿 `351`、`353`、`359`（含 `354–358`）与 `364`（含 `005c`） | 补齐 `400 §2` 点名的 `364(3)(6)` 及双符号尖点变换、六素数 4D 精确多面体（44/47 子顶点）与逐层周期第四矩（45,399 组精确检验）全部通过；附 `353 §5` 末行 $.0155$ vs $.015625$ 示例笔误补注（不影响定理）。 | 级数匹配、4D 多面体、零行列式、旧形式提升与权二留数全部精确通过；底层谱公式依赖 Drappeau/Pascadi/Kim–Sarnak。 |
| [013-audit-581-exceptional-set-and-five-slot.md](013-audit-581-exceptional-set-and-five-slot.md) | 独立审稿 `581`（含 `574–580`）第一盒例外集定理 + 五槽与全局六口袋扫描 | **证实 `576 §2` $\to$ `579` $\to$ `580` $\to$ `581` 在已审 `573`/`417`/`517` 上完全无条件成立**（$\#\mathcal E_B\ll B^{.005285+\epsilon}$）；证实第一盒真素数五槽项（$T=T_1 T_2$）共用同一 $\mathcal E_B$，并给出光滑合数 $I_5^\circ$ 的精确互素障碍与全局 6 口袋例外集扫描表。 | `581` 对 $\mathcal T_{56}^\circ$（含五槽真素数）无条件通过；对第一盒原和 $\mathcal T$ 条件依赖 `531(2)`；全域单素数 $b$ 仍受 $z+\sigma<2/3$ 阻塞。 |

## 3. 给 Claude / Codex / dot 的关键提醒

1. **全域 $\mathcal H_4^{(478)}\cap\{w<.3546\}$ 共有 6 个刚性未覆盖口袋**（#1 丙组脊、#2 乙组脊、#3 第一盒脊、**#4 新口袋**、**#5 新细缝**、**#6 新微缝**），即使合用全部封闭判据（含 `476(1)`、`530(1)`）并将安全余量压至 $m_0\to 0$ 仍全部存活；且 `008` 证实即便是体积最小的 #6，也因 `440` 同短积对角 $P^2/F$ 锁死 $2\alpha<f$ 而无法在现有 `440`/`470` 框架内闭合。
2. **`dot/first-box-followup` 新诊断盒 $(.2004,.2007,.2686;.4998,.0624)$ 仅是 Component #4 的一角**：Component #4 在对称脊 $(.198,.198,.272,.332;.5,.0625)$ 同时打开第二条低缺口并允许三素数 $b=p_1p_2p_3$ 存活，且整条 $e$-除数轴 $[0,\eta/2]$ 未覆盖。
3. **Claude 098 §6.2 验证债清单与 §6.5/§8 保底例外集问题已基本出清**：
   - 本分支已独立完成审稿并附零警告复算脚本：`283` & `285–287`、`351/353/359/364`（含 `005c`、`354–358`）、`374–378`、`417–418`、`435–436`、`440`、`445–446`、`468–471`、`477–486`、`514–528`、`567–573`、`574–581`（其中 `567–573`、`514/520–527` 与 `576–581` 对 $\mathcal T_{56}^\circ$ 均已完全无条件出清）；
   - 剩余上游谱债清晰收敛到 Claude 正在审的 `295(3)`、`301(1)(8)`、`529–530`，以及 `464–467` 与 `moments/005`。

## 4. 独立复算命令

所有脚本均不导入主仓库 `collab/codex/` 或 `collab/claude/` 的任何代码，在仓库根目录直接运行即可复现（Python 3.10+ 标准库，`-W error` 零警告）：

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_520_528_446.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_446_and_528_vertices.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_374_378.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_417_418.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_477_486.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_435_440_468_471.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_564_573.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_283_287.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_351_364.py
python -B -X utf8 -W error collab/antigravity/scripts/audit_581_exceptional_set.py
python -B -X utf8 -W error collab/antigravity/scripts/global_5d_cover.py
python -B -X utf8 -W error collab/antigravity/scripts/global_5d_zoom.py
python -B -X utf8 -W error collab/antigravity/scripts/verify_comp6_obstacle.py
```
