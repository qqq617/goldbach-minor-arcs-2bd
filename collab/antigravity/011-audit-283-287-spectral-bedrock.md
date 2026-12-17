# 011 独立解析审稿：`283` 与 `285–287`（两尖点素数分母 Voronoi、旧形式生成函数展开与单素数换层基石）

**审稿对象**（基准提交：`codex/endpoint-dispersion` @ `5cde371d`，为 `338`、`351`、`371(3)`、`435`、`436`、`469` 共同依赖的底层谱基石；`400 §2` 第 48 行亦明列 `285 第 3 节` 待核）：
- `283-voronoi-on-the-difference-of-two-frequencies.md`（两频率差值的尖点 Voronoi 变换，修正长度 $sq/Y$）
- `285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md`（换层后光滑列与逆元扭转列，含 **§3 旧形式精确生成函数展开 (7)–(9)**）
- `286-averaging-over-one-prime-of-the-level.md`（对层中一枚素数作平均与平凡连续谱主项消去）
- `287-the-spectral-bound-for-the-balanced-difference.md`（均衡差值的谱界与加权几何平均吸收）

**独立复算脚本**：[scripts/audit_283_287.py](scripts/audit_283_287.py)（`-W error` 零警告通过）。

---

## 1. 总体结论（按 Claude 103 §1.2 三级口径校准）

> **三级标注**：本篇对 `283`、`285–287` 完成了 **`[L1 恒等式/顶点核]`**（Atkin–Lehner 矩阵陪集、`285 §3` 生成函数 1,920+784 组精确零误差、`286 §4` Haar 积分换元、`287 §5` 加权几何平均）；**尚未完成外部文献定理与谱大筛的 `[L3 外部定理适用性核]`**（Assing–Corbett、Young、Assing–Blomer–Li、Pascadi 引理 B/D/G/H 与命题 E、`moments/005` 等前提未逐项核验）。

| 篇目与核心环节 | 审稿分级 | 已核部分（`[L1]`） | 未核外部/上游解析输入（需 `[L2]/[L3]`） |
|---|---|---|---|
| `283 §2–4`（素数分母 Atkin–Lehner 矩阵 (2)–(3)、$s'$ 消去与短对偶块计数 (9)） | **`[L1]`** | 48 组精确有理验证 $M(x)\in\Gamma_0(C)W_*$、$M(x)(-d/p+i/(\mathscr C y))=x/p+iy$ 与 $d\equiv\iota\overline{rv}\bmod s$（完全消去 $s'$）；穷举验证 $1/r-1/r'\in\mathbb Z\setminus\{0\}$ 恰有 4 组整数解 $\{(1,-1),(-1,1),(2,-2),(-2,2)\}$ | Assing–Corbett 定理 6.2、Young §4/8/9、Pascadi 引理 H（标准文献输入） |
| **`285 §3`（旧形式缩放精确生成函数展开 (7)–(9)，`400 §2` 特标待核）** | **`[L1]`** | 三行代数证明 `285(7)` 及其 $\alpha=0$ 退化式 $1-\epsilon_p X_1 X_2$；严格核实即使存在 $k,k_2$ 仍有 $b_1\mid D,\ b_2\mid D$ 与 $B=Dkk_2^2$；独立复验 **1,920 组**局部幂级数系数（含坏素数 $\epsilon_p=0$）与 **784 组**全局展开（含 $p\mid(C,D)$ 与 $k_2>1$）精确零误差 | Assing–Blomer–Li §3 / Young §8,10 的旧空间正交分解范数倍率与 Pascadi 引理 H |
| `285 §4–5`、`286 §2–5`、`287 §2–5`（大小公因子交接、平凡连续谱主项消去、加权几何平均） | **`[L1]`** | `285(12)` 长度恒等式 $\frac{I_* T_*}{CV^2}\asymp\frac{\Omega BU^2}{D_*}$；`286 §4` Haar 测度换元 $u'=\frac{4\pi\sqrt{mn}}{xsSL_Z u}$ 使两层主项精确抵消（Simpson 数值误差 $1.25\times 10^{-13}$）；`287(11)` 归一化与 `287 §5` 加权几何平均 $D_K^{2\vartheta}\min(G,H/D_K)\le G^{1-2\vartheta}H^{2\vartheta}$ | `moments/005, 005a, 005c` 的同号 Kuznetsov 测试构造与 Pascadi 引理 B/D/G/H、命题 E |

---

## 2. 重点核查记录：`285 §3` 生成函数恒等式 (7)–(9)

对素数 $p^\alpha\parallel D$（$\alpha\ge1$），记 $\epsilon_p=\mathbf 1_{p\nmid C},\ \lambda=\lambda_\pi(p),\ L_p(Z)=(1-\lambda Z+\epsilon_p Z^2)^{-1}=\sum_{k\ge0}\lambda_\pi(p^k)Z^k$。
由 $N_\alpha(X_1,X_2)=\sum_{k\ge0}\lambda_\pi(p^k)\frac{X_1^{k+\alpha+1}-X_2^{k+\alpha+1}}{X_1-X_2}=\frac{X_1^{\alpha+1}L_p(X_1)-X_2^{\alpha+1}L_p(X_2)}{X_1-X_2}$，同乘 $(1-\lambda X_1+\epsilon_p X_1^2)(1-\lambda X_2+\epsilon_p X_2^2)$ 立即得
$$\frac{N_\alpha(X_1,X_2)}{L_p(X_1)L_p(X_2)} = h_\alpha(X_1,X_2)-\lambda X_1 X_2 h_{\alpha-1}(X_1,X_2)+\epsilon_p X_1^2 X_2^2 h_{\alpha-2}(X_1,X_2),$$
且在 $\alpha=0$ 时退化为 $1-\epsilon_p X_1 X_2$。逐项检查三部分单项式 $X_1^a X_2^b$ 的指数范围：
- $h_\alpha$：$0\le a,b\le\alpha$，$a+b=\alpha$；
- $-\lambda X_1 X_2 h_{\alpha-1}$：$1\le a,b\le\alpha$，$a+b=\alpha+1$（$p\parallel k$）；
- $+\epsilon_p X_1^2 X_2^2 h_{\alpha-2}$（$\alpha\ge2, p\nmid C$）：$2\le a,b\le\alpha$，$a+b=\alpha+2$（$p\parallel k_2$）。

三种情形均**严格保持 $a,b\le\alpha$**，故全局乘积必满足 $b_1\mid D,\ b_2\mid D,\ B=b_1b_2=Dkk_2^2,\ k\mid(b_1,b_2),\ (k,k_2)=1$，与 `285(8)` 完全一致。

---

## 3. 独立复算命令

```sh
python -B -X utf8 -W error collab/antigravity/scripts/audit_283_287.py
```
