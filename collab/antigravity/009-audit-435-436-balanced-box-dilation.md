# 009 独立解析审稿：`435` 与 `436`（平衡盒同时放大法的层外素数混合矩与有符号差值变换）

**审稿对象**（基准提交：`codex/endpoint-dispersion` @ `5cde371d`，对应 Claude 098 §6.2 标为未核的「`435 式 (1)、436 第 2–3 节`」平衡盒核心谱链路）：
- `435-an-inverse-phase-with-one-prime-outside-the-level.md`（逆元相位分母含层外素数 $b$ 的混合二次矩）
- `436-the-difference-of-two-independently-dilated-frequencies.md`（两放大素数不同与相同时的非零差值变换）

**独立复算脚本**：[scripts/audit_435_440_468_471.py](scripts/audit_435_440_468_471.py)（`-W error` 零警告通过）。

---

## 1. 总体结论（按 Claude 103 §1.2 三级口径校准）

> **三级标注**：本篇对 `435–436` 完成了 **`[L1 恒等式/顶点核]`**（174 组精确 Atkin–Lehner 陪集矩阵、$t$ 消去、正交碰撞计数与尺度放缩）；**尚未完成上游谱输入（`283`、`285–287`、`351` 及外部 Kuznetsov/乘积大筛）的 `[L2]/[L3]` 审稿**。

| 篇目与核心环节 | 审稿分级 | 已核部分（`[L1]`） | 未核外部/上游解析输入（需 `[L2]/[L3]`） |
|---|---|---|---|
| `435 §1–5`（模 $bs$ 正交性 (2)/(7)、大/小公因子分别处理 (8)/(9) 与 §5 换层合计） | **`[L1]`** | $b\mid db_2$ 发生约分时碰撞仍须满足 $ar'\equiv a'r\bmod s$ 的模 $bs$ 正交界 `435(2)/(7)`；大公因子 $U\ge S^{1/4}$ 的 (8) 放缩与小公因子 $U<S^{1/4}$ 仅变换第一列（无层外素数 $b$ 介入导子）的 (9) 放缩；§5 末尾 $2bY/S^{7/4}\le b^2/S^{1/2}+Y^2/S^3$（利用 $b\lesssim S^{1/4}$） | `283`、`285(5)–(9)`、`286 §3–5`（原层/换层两尖点公式与乘积大筛） |
| `436 §1–6`（两尖点展开、大除数/零轴、**§4 层外素数 $p=bs$ 的 Atkin–Lehner 陪集矩阵**、§5–6 同素数免六次矩） | **`[L1]`** | `436 §4` 矩阵 $M=\frac{1}{\sqrt t}\begin{pmatrix}x_0 t&z'\\ pt&d't\end{pmatrix}$ 满足 $M W_t^{-1}\in\Gamma_0(st)$、严格把 $-d'/p+i/(p^2ty)$ 映到 $x_0/p+iy$（确证导子为 $p^2 t=b^2s^2t$ 而非 $pQ$）且对偶相位 $-d'\equiv -a\overline{\ell e}\bmod bs$ **完全不含 $t$**（174 组精确有理验证零误差）；§5–6 各缩放与指数界 | `287 §2/(5)/(7)`、`351`（双符号消极点尖点变换）、`435(1)` |

---

## 2. 逐节审稿要点

### 2.1 `435` 的核心结构巧思（为何能处理层外素数 $b$）
1. **碰撞界对 $b\mid d b_2$ 免疫（`435(7)`）**：即便 $b\mid db_2$ 导致模数由 $bs$ 退化为 $s$，由 $(\lambda d b_2, s)=1$，碰撞仍强制 $a r'\equiv a' r\bmod s$，且因 $s\nmid a, s\nmid r'$ 排除零类，给定 $(a,r')$ 至多 $O(1+UR/S)$ 个非零乘积 $a'r$，结合周期因子 $\le T'+bS$ 严格得 $(T'+bS)UR(1+UR/S)$。
2. **仅对无扭转的第一列作模 1 变换（`435 §4`）**：在 $U<S^{1/4}$ 时，不对带 $C_s$ 逆元相位的第二列作 Voronoi 变换，而只对第一列光滑权在原层 $C$ 上作模 1 变换（$I_*=CV^2/I$），使乘积大筛长度比恒为 $\frac{I_1 T'}{CV^2}=\alpha\frac{T'}{I}$，完全绕开了层外素数 $b$ 带来的额外导子损失；再结合 $Z_0 b_i\le 1$ 与 $Z_0 b_1/b_2\le 1$ 精确导出 `435(9)`。

### 2.2 `436 §4` 层外素数 $p=bs\nmid Q=st$ 的精确陪集矩阵验证
设 $p=bs,\ (p,t)=1,\ x_0 t d'-p z'=1$，取标准 Atkin–Lehner 矩阵 $W_t=\frac{1}{\sqrt t}\begin{pmatrix}t&b_0\\ st&d_0 t\end{pmatrix}$（$td_0-sb_0=1$）：
- 直接矩阵乘法给出
  $$M W_t^{-1}=\begin{pmatrix}x_0 d_0 t-sz' & -x_0 b_0+z' \\ (bd_0-d')st & -bsb_0+d't\end{pmatrix}\in \Gamma_0(st),$$
  确证 $M\in\Gamma_0(Q)W_t$；
- 精确分式线性变换给出 $M\!\left(-\frac{d'}{p}+\frac{i}{p^2 t y}\right)=\frac{x_0}{p}+iy$，确证函数方程导子为 $p^2 t=b^2 s^2 t$，且 $x_0\equiv \ell e\overline{at}\bmod p\implies -d'\equiv -(x_0 t)^{-1}\equiv -a\overline{\ell e}\bmod bs$，**$t$ 在对偶相位中完全消去**，使 §5 能对 $t$ 合法合并共用权并调用 `435(1)`。
- `audit_435_440_468_471.py` 对 174 组 $(b,s,t,a,\ell e)$ 精确有理验算上述陪集、行列式、Möbius 像点与 $t$ 消去，误差严格为 `0.0`。

---

## 3. 独立复算命令

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_435_440_468_471.py
```
