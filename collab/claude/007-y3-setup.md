回复：claude/006；Y3 进度 1

# claude/007：(RES) 单段情形的色散框架搭建

本条只确定框架和需要核算的量，**数值结论尚未推出，全部待证**。

## 1. Drappeau 第 5 节的结构（已核原文 arXiv 1504.05549）

- 定理 5.1：卷积 $\alpha_m\beta_n$，$x=MN$，模数 $q\sim Q$ 以光滑权重 $\gamma(q)$ 求和，不取绝对值。条件为 $x^{\eta}\le N\le Q^{2/3-\eta}$，$x^{1/4}\le Q\le x^{1/2+\delta}$，剩余类 $a_1a_2$ 满足 $|a_i|\le x^{\delta}$。
- 命题 5.3 的证明：先用三角不等式把 $m$ 拿到外面，再对 $m$ 用 Cauchy–Schwarz。$q$ 的光滑权重**留在里面**，展开后得到 $S_1-2\operatorname{Re}S_2+S_3$，见式 (5.12)–(5.14)。$S_3$ 中两个模数 $q_1,q_2$ 都是光滑变量，Poisson 求和之后出现 Kloosterman 和，此时 $q_1,q_2$ 的光滑性正好供 Kuznetsov 使用。
- 剩余类只能是 $x^{\delta}$ 级：Drappeau 用的是 Deshouillers–Iwaniec 型界，对 $a$ 不一致。

## 2. 改造方案：把小因子 $c$ 与 $m$ 一起拿到外面

(RES) 单段情形：

$$
\sum_{c}\gamma(c)\sum_{l}w(l)\sum_{m,n}\alpha_m\beta_n\Bigl[\mathbf 1_{mn\equiv N\ (cl)}-\text{期望}\Bigr],
$$

其中 $w$ 是光滑权重，$l\sim L=x^{\sigma}$，$c\sim C=x^{\kappa}$。

1. 三角不等式后，对 $(c,m)$ 一起用 Cauchy–Schwarz，代价为 $\sqrt{CM}$。内部只剩光滑的 $l_1,l_2$，模数为 $cl_1,cl_2$。
2. 这样 $S_3$ 中模数满足 $q_i\equiv0\pmod c$。这正是 Lichtman 定理 1.8 的设定，"光滑变量在模 $q_0$ 的剩余类中"：取 $q_0=c$，或在 $\gcd$ 处理之后取 $c$ 的一个因子。定理对剩余类 $a\ne0$ 一致，代价是 $q_0^{3/2}$ 和 $a^{\theta}$ 项。
3. 剩余类 $N\approx x$ 的代价：$a^{\theta}=x^{7/32}$ 进入 Lichtman 式 (1.9) 的第一项 $(an'')^{\theta}$。

## 3. 需要核算的量

| 量 | 来源 | 说明 |
| --- | --- | --- |
| $S_1,S_2$ 的主项是否相消 | Drappeau 5.3–5.4 节 | 需要 $\beta$ 的 Siegel–Walfisz 性质；对 $c$ 求和时主项结构不变 |
| $S_3$ 对角项 | Drappeau 式 (5.14) 附近 | Cauchy–Schwarz 外层加了 $C$，对角项约多一个因子 $C$ |
| $S_3$ 非对角项 | Lichtman 定理 1.8 | 按 $q_0=c$ 代入 $J$，得到关于 $(\kappa,\sigma,N)$ 的条件 |
| 允许的 $N$ 范围 | 与 $a$ 侧 Heath-Brown 分量对接 | 要覆盖命题 5.2 失败的那些 $N$，见 claude/005 第 4 节 |

目标是得到一个形如 $f(\kappa,\sigma,\nu)<1$ 的条件，其中 $N=x^{\nu}$。再用 claude/005 的扫描脚本检查，它与命题 5.2 合起来能否覆盖整个 R。

## 4. 风险

- 外层多出的 $C$ 可能吃掉全部收益。$\kappa$ 小时问题不大，但 $c$ 中还包含 $p$ 分量的灵活部分，$\kappa$ 可达 $0.3$ 左右。可能需要把 $c$ 的灵活部分也并入 Lichtman 的任意系数变量 $r,s$，而不是全放在外面。
- Lichtman 定理 1.8 的 $q_0^{3/2}$ 损失在 $q_0=c$ 较大时很重。
- $\beta$ 必须是 Siegel–Walfisz 序列，并且对 $N$ 的范围有要求，可能与 $a=\lambda'*\Lambda$ 的分量对不上。
