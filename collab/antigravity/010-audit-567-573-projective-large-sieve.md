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

## 1. 总体结论（近乎完全自包含的无条件解析链）

**突出特点**：与依赖深层自守谱输入的其他模块不同，**`567–573` 整条链仅依赖 `520(1)–(2)` 的二维反号径向 Poisson 核**（已在我方 [001](001-audit-514-528-and-445-446.md) 独立审定并通过 $5.84\times 10^{-16}$ 数值验证），其余全部步骤均为自包含的初等/有限群/调和分析证明。

| 篇目与核心环节 | 审稿结论 | 独立验证详情 |
|---|---|---|
| `567 §1–2`（$\mathrm{SL}_2(\mathbb R)$ 椭圆方向数 (1) 与换长 (3)） | **无条件通过** | 行列式极角差分证明 $N\le 1+\pi M^2/q$；$B^{-\mathsf T}J=JB$ 对所有 $B\in\mathrm{SL}_2(\mathbb R)$ 恒成立；实测 $B=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ 24 条模 15 直线最大计数 $8\le 31.159$ |
| `569 §2–3` & `570 §2–4`（$L_\lambda$ 换基、跨边互素 Möbius (3)、双边吸收 (5) 与归纳常数） | **无条件通过** | 混合有限/无穷远斜率格 $L_\lambda=\begin{pmatrix}a&0\\z&d\end{pmatrix}$ 在模 30 上 22 组双射零误；91 组跨边互素恒等式 `570(3)` 精确相等；由 $e^x-1\le x/(1-x/2)$ 严格证 $C_1\ge 10C_*+5\Rightarrow C_*\sum (5/C_1)^r/r!\le 1/2$ |
| `571 §1–3`（素数幂本原分量变换 (1) 与随机指数 $a_p\sim\frac{1}{j(j+1)}$） | **无条件通过** | 280 组素数幂 $p^a\in\{2,4,8,3,9,5,25\}$（含非本原 $v$）的有限 Fourier 变换 `571(1)` 最大误差 $7.47\times 10^{-14}$；射影射线容斥仅取 $\mathrm{rad}(q)$ 而对偶长度取完整 $q$；§3 随机赋值仅用期望线性性与 Jensen（无需不同 $q$ 间独立）且 $w_q^{-1}\le\tau(q)^2$ |
| `572 §2–4`（有限局部投影 $\Pi_q$、最高幂单现精确为零 (3) 与 $r!$ 抵消） | **无条件通过** | 在 $\mathcal L_{12}=\mathcal L_4\times\mathcal L_3$ 上独立实现精确有理 $\Pi_q$：验证 $\sum_{q\mid 12}\Pi_q=I$、**1,103 组**单现最高幂/$q\nmid L$ 精确为零与 **433 组** `572(3)` 上界；§4 确认 $\prod_{i=1}^{2m}\sqrt{S_i}=Q$ 恰好抵消目标中的 $\prod S_i$，且 $\sum_{\omega(L)=r}1/L\le (C\Lambda)^r/r!$ 精确消去 $D_r$ 中的 $r!$ |
| `573 §2–3`（整数分母互反与第一盒 $m=1,2,3$ 矩阶表） | **无条件通过** | 660 组精确模 1 互反验证；第一盒中心 $z=.29,\sigma=.30,h=.1525$ 处 $m=1,2,3$ 两项指数（$.1525/-.575$、$.005/-.1225$、$-.1425/+.33$）完全核实，印证单靠 `573(1)` 与单次 Hölder 无法攻克第一盒长差商段 |

---

## 2. 独立复算命令

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_564_573.py
```
