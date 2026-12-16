# 008 独立解析审稿：`440` 与 `468–471`（全模数投影与放大窗口链），兼证 Component #6 中 $2\alpha<f$ 障碍的刚性

**审稿对象**（基准提交：`codex/endpoint-dispersion` @ `5cde371d`）：
- `440-projecting-at-the-entire-right-modulus-before-dilation.md`（先在整个右模数上投影再同时放大，支撑 `470` 的第一轮投影与大筛）
- `468-summing-the-hecke-divisors-after-two-transforms.md`（两列变换后合计变化 Hecke 除数，$\xi$ 抵消）
- `469-keeping-the-equal-dilation-prime-out-of-the-large-index.md`（相同放大素数在原层提出 Hecke 本征值）
- `470-the-refined-dilation-window-for-four-prime-cells.md`（全域 5D 覆盖中独揽 1,799 盒的精化放大窗口）
- `471-two-restricted-projections-for-a-long-right-column.md`（右内列超过左素数时的两份受限投影）

**独立复算脚本**：[scripts/audit_435_440_468_471.py](scripts/audit_435_440_468_471.py)（`-W error` 零警告通过）。

---

## 1. 总体结论与刚性定理（诚实分级）

| 篇目与核心环节 | 审稿结论 | 无条件通过部分 | 仍条件依赖的上游输入 |
|---|---|---|---|
| `440 §2–5` & `471 §2–3`（正交投影提升、完整周期拼接、混合互反 (10) 与 (13) 归一） | **逐行通过** | 非互素 $j\mid j'$ 的特征投影提升 `440(5)` / `471(3)`（112 组复特征强测误差 $\le 1.83\times 10^{-15}$）；含 $(k,aA)>1, (t_1,t_2)>1$ 的完整周期拼接 `440(7)` / `471(4)`（含精确系数 $2\|B\|_2^2+\|E_u\|_2^2+\|E_v\|_2^2$，误差 $\le 5.16\times 10^{-16}$）；1,350 组混合互反 `440(10)`（含 $(t',U)>1$）与 `440(11)/(13)` 缩放 | `434 §5–6` 的双中心误差与频率分离；`417 §3–4`（我方 `004` 已审） |
| `468` & `469` & `470`（两列 Hecke 除数合计、相同放大素数本征值提取、$\xi$ 抵消与窗口 (1)/(3)） | **逐行通过** | `468(3)` 两行归一与短块插值 $P^2 R_0^{-\omega} e^{-d_*}$、`468` 第 74 行 $\xi$ 与 $f$ 同步抵消为 $1.5\alpha+.25\sigma-(2q-1)$；`469(3)` 形式 Hecke 乘性恒等式与三行层外 Möbius 反演（162 组含 $a\mid g, a\mid k_0$ 精确有理零误差）；`470 §2` 全部指数归约 | **`467`**（两可变素数长逆元列谱界）、`439`、`351`、`287(5)`、`295(3)`（Claude 在审）、Dunn–Zaharescu 一致 Rankin–Selberg 界 |

---

## 2. 结构性推论：为何 `440`/`470` 的 $2\alpha<f$ 无法放宽以闭合 Component #6

在 [007](007-comp6-algebraic-obstacle-analysis.md) 中，我们发现 Component #6 在 $m_0\to 0$ 时逃过 `470(1)`（$U=yz, s=y, l=b$）的唯一瓶颈是下界 $2f+h-y$ 仅以 $+.000018$ 至 $+.000063$ 越过上界 $\alpha < f/2$。本轮对 `440` 的逐行审稿给出明确的结构性否定回答——**$2\alpha < f$ 是 `440` 框架下的刚性下限，不能通过调小 $\delta$ 截断来放宽**：

1. **同短积对角线（`440 §5` 第 186 行）**：将 $m\mapsto m'=am$（$M_1=PM$）并对 $\#\mathcal A\asymp P$ 个放大素数求和后，$U_1=U_2$ 的实际对角计数为 $P M_1 N = P^2 M N$。除以方差目标 $\mathcal D_0=MN^2/B$ 得相对费用
   $$\frac{P^2 M N}{MN^2/B} = \frac{P^2 B}{N} = \frac{P^2}{F} = A^{2\alpha - f},$$
   即使在 $\delta=1$（不涉任何公因子截断）时即严格要求 **$2\alpha < f$**。
2. **完整周期乘性大筛（`440 §3` 第 119 行）**：`440(8)` 中模数体积项 $N B_1 D$ 乘以 $\frac{P M_1}{B_1 D \mathcal D_0}$ 同样给出完全相同的 $\frac{P^2}{F} = A^{2\alpha-f}$；同时 $P/(DZ)$ 与 $\delta>Z$ 尾部 $P/Z$ 强制 $Z>P$（即 $Z=A^{\alpha+\varepsilon_0}$），进而也锁死 $F_*=F/(PZ)=A^{f-2\alpha-\varepsilon_0}>1$。

**结论**：Component #6 虽然 5D 体积仅 $4.55\times 10^{-16}$，但不仅免疫于小数安全余量压缩（`007`），而且在结构上被 `440` 的同短积对角与大筛体积项锁死在 `470` 窗口之外。它是当前 Codex 全部闭判据框架下第 6 个真正的刚性未覆盖口袋。

---

## 3. 独立复算命令

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_435_440_468_471.py
```
