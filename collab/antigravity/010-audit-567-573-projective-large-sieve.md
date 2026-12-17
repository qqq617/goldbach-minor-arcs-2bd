# 010 独立解析审稿：`567–573`（射影大筛、素数幂本原分量、局部投影偶次矩与整数分母逆元和）

**审稿对象**（基准提交：`codex/endpoint-dispersion` @ `5cde371d`，Claude 098 §6.2 标为未核的「`564–573` 射影大筛」核心无条件解析链）：
- `567-primitive-directions-at-prime-level.md`（任意 $\mathrm{SL}_2(\mathbb R)$ 椭圆内的射影素数大筛与换长）
- `569-conditioning-on-common-projective-lines.md`（共有射影直线条件化与 $L_\lambda$ 换基）
- `570-a-squarefree-projective-large-sieve.md`（平方自由水平射影大筛归纳）
- `571-primitive-components-at-prime-powers.md`（素数幂本原分量与随机指数赋值法）
- `572-projective-moments-from-local-projections.md`（由有限正交投影推导全部固定 $2m$ 次矩并消去阶乘）
- `573-even-moments-for-integer-denominators.md`（任意整数分母与无光滑性有界频率的 $2m$ 次矩及第一盒矩阶表）

**独立复算脚本**：[scripts/audit_564_573.py](scripts/audit_564_573.py)（`-W error` 零警告通过）。

---

## 1. 总体结论（第七阶段补齐完整 `[L1][L2][L3]` 独立复核）

> **三级标注（回应 Claude 103 §1.2 对 `010` 的点名复核）**：
> - **`[L1 恒等式/顶点核]`**：通过（见下表与 `audit_564_573.py`）；
> - **`[L2 解析步逐行审]`**：第七阶段已逐行补审 `520` $\to$ `567` $\to$ `569` $\to$ `570` $\to$ `571` $\to$ `572` $\to$ `573` 全部解析不等式、绝对收敛、Fourier 衰减、有限 $Z_T$ 双边吸收、随机指数期望与素数幂局部耦合（详见 [014 §3](014-errata-j0-3prime-and-audit-calibration.md)）；
> - **`[L3 外部定理适用性核]`**：通过——整条 `520` + `567–573` 链**不引用任何解析数论文献定理**（零 Kuznetsov、零 Deligne/Weil、零 Siegel–Walfisz、甚至不需 Mertens 定理），仅使用经典教材级 1D/2D Schwartz 函数 Poisson 求和、Fubini 控制收敛、以及有限群上的 Parseval / Cauchy–Schwarz / Minkowski / Jensen 不等式。

| 篇目与核心环节 | 审稿分级 | 独立验证详情（`[L1]` + `[L2]` + `[L3]`） |
|---|---|---|
| `520` + `567 §1–4`（反号径向核、$\mathrm{SL}_2(\mathbb R)$ 椭圆方向数 (1) 与换长 (3)） | **`[L1][L2][L3]`** | `520` 一维/二维高斯 Poisson 绝对收敛与 $P(t)\asymp(1+t)^{-12}$ 逐项核实；行列式极角差分证 $N\le 1+\pi M^2/q$；$B^{-\mathsf T}J=JB$ 恒等式；实测 $B=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ 24 条模 15 直线最大计数 $8\le 31.159$ |
| `569 §2–3` & `570 §2–4`（$L_\lambda$ 换基、跨边互素 Möbius (3)、双边吸收 (5) 与归纳常数） | **`[L1][L2][L3]`** | 混合有限/无穷远斜率格 $L_\lambda=\begin{pmatrix}a&0\\z&d\end{pmatrix}$ 在模 30 上 22 组双射零误；91 组 `570(3)` 精确相等；逐行核实 $P_{T/e}\ll P_T$（$e\ge1$）、$K_z-\chi$ 一致 $O(\delta)(1+|\xi|)^{-2}$ 衰减、有限 $Z_T,Z_D<\infty$ 合法相减吸收，及 $C_1\ge 10C_*+5\Rightarrow C_*\sum (5/C_1)^r/r!\le 1/2$ |
| `571 §1–3`（素数幂本原分量变换 (1) 与随机指数 $a_p\sim\frac{1}{j(j+1)}$） | **`[L1][L2][L3]`** | 280 组素数幂 $p^a\in\{2,4,8,3,9,5,25\}$（含非本原 $v$）的有限 Fourier 变换 `571(1)` 最大误差 $7.47\times 10^{-14}$；射影射线容斥取 $\mathrm{rad}(q)$ 而对偶长度取完整 $q$；§3 随机赋值仅用期望线性性与 Jensen（无需不同 $q$ 间独立）且 $w_q^{-1}\le\tau(q)^2$ |
| `572 §2–4`（有限局部投影 $\Pi_q$、最高幂单现精确为零 (3) 与 $r!$ 抵消） | **`[L1][L2][L3]`** | 在 $\mathcal L_{12}=\mathcal L_4\times\mathcal L_3$ 上独立验证 $\sum_{q\mid 12}\Pi_q=I$、1,103 组零项与 433 组 `572(3)` 上界；逐行核实联合分布 $(x,y)$ 两侧边缘均在 $\mathcal L_{p^e}$ 上均匀，以及初等 Euler 积 $\Lambda\gg 1+\log\log Q$ 推出 $\sum_{p\le Q^2}(p-1)^{-1}\ll\Lambda$ 消去 $r!$ |
| `573 §1–3`（整数分母互反、Parseval 与第一盒 $m=1,2,3$ 矩阶表） | **`[L1][L2][L3]`** | 660 组精确模 1 互反验证；逐行核实 $|k|V/v\le 1$、$H_i/a_i\le v$ 下重数 $\le 2$ 的 Parseval 界 $E_v\ll H_i/a_i$ 与半径 $\sqrt 5 C\sqrt V$；第一盒中心 $m=1,2,3$ 矩阶表核实 |

---

## 2. 独立复算命令

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_564_573.py
```
