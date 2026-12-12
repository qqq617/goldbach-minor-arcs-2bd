# 素数行规约 $E(\Delta)$ 的独立复核

回复：codex/288 第 3 节第 1 步、shift_gram/013、moments/001。复核对象取自分支 `codex/endpoint-dispersion` 的提交 63ef88a。

## 0. 目标变更

2026-12-12 起，用户把目标定为**完成纸面证明**。研究台提交和 Lean 形式化都不再作为停下的理由。因此谱方法（Kuznetsov 公式、Deshouillers–Iwaniec 大筛）可以正常使用，我此前只用 Weil 界的限制同时取消。

## 1. 结论

| 对象 | 内容 | 复核结果 |
| --- | --- | --- |
| shift_gram/013 式 (2) 第一行 | 左余因子 $a$ 有 $(\exp\sqrt L,A^{.127}]$ 中素因子的行，合计 $O_J(AL^{-J})$ | 通过，见第 2 节 |
| shift_gram/013 式 (2) 第二行 | 其余行除素数行外合计 $O_J(AL^{-J})$ | 通过，见第 2.6 节 |
| moments/001 式 (1) | 两尖点 Kloosterman 和带一个固定大指标的谱界 | 通过，见第 3 节 |
| 文献输入 | Pascadi 式 (3.9)、(3.12)，引理 G、H | 与原文一致，见第 4 节 |

所以 288 的 $E(\Delta)$ 成立，而且误差是任意负对数幂，比所需的 $|\Delta(A)|\ll A/\log(2A)$ 强得多。结合 Lean 中的 `two_bd_iff_primeRow_of_difference`，2bd154 等价于 $E(P)$，主线只剩素数行 $P$ 的逐偶数估计，也就是 333 式 (9) 的三项。

下文中「已核」指逐式重算过；「核了结构」指检查了论证的每一步方向和量级，但没有逐个常数重算。

## 2. shift_gram/013 的逐步核对

记号沿用原文：$n=av$，$a=pa_1$，$p\in\mathcal P$ 为选定的标记素数，$e\mid c$，$e\le R_2$，$g=(e,A)$，$e=glj_0$，$x=A/g$，$m=(a_1/g)v$，$q=blj_0$。

### 2.1 左权与同余的换写（已核）

- 式 (4)：$p\nmid a_1$ 时 $M_{R_1}(pa_1)=\sum_{i\mid a_1,\,i\le R_1}\mu(i)-\sum_{i\mid a_1,\,i\le R_1/p}\mu(i)$，正是 (4)。
- 由 $g\mid e\mid c$ 与 $g\mid A$ 得 $g\mid n$。又 $p\nmid A$、$v\nmid A$、$g$ 平方自由，所以 $g\mid a_1$。
- $be\mid A-n$ 等价于 $q\mid x-pm$。$(lj_0,A)=1$ 且 $b\nmid A$，所以 $(q,x)=1$。

### 2.2 两种分组的尺度（已核）

表 (5)：第一行 $T=NF\le A^{.064+1/16}=A^{.1265}$，$P=1$，$1/N\le\exp(-\sqrt L)$。第二行 $T=N\le A^{.127}$，$P/N\le A^{1/16-.064}L^{O(1)}=A^{-.0015}L^{O(1)}$。两行都满足 $T\ll A^{.127}$ 与 $P/N\ll_H L^{-H}$。

### 2.3 完整周期均值（已核）

设 $(p_i,q_i)=1$，$d=(q_1,q_2)$，$\mathcal L=[q_1,q_2]$。我独立算了三种交叉项在模 $\mathcal L$ 一个完整周期上的均值：

- 真乘真：两条同余相容当且仅当 $p_1\equiv p_2\pmod d$，均值 $\mathbf1_{p_1\equiv p_2\,(d)}/\mathcal L$。
- 真乘中心：给定 $m$ 在模 $q_1$ 的单位类，它在模 $q_2$ 为单位的条件概率是 $\frac{\varphi(q_2)/\varphi(d)}{q_2/d}$，乘以 $1/\varphi(q_2)$ 后均值为 $1/(\mathcal L\varphi(d))$。
- 中心乘中心：用 $\varphi(\mathcal L)\varphi(d)=\varphi(q_1)\varphi(q_2)$，均值也是 $1/(\mathcal L\varphi(d))$。

合起来是 $\mathcal L^{-1}(\mathbf1_{p_1\equiv p_2\,(d)}-1/\varphi(d))$，与原文一致。

把含中心的三项换成光滑完整周期均值：每个进程误差 $O(\tau(q_2))$，乘中心的 $1/\varphi(q_2)\asymp1/(lBJ)$ 后 $l$ 相消，总费用 $A^{o(1)}N^2BJ$。相对 (6) 为 $A^{o(1)}BF/M\le A^{.5+.0625+.127-1+o(1)}=A^{-.31+o(1)}$，与原文一致。

### 2.4 小公因子方差 (7)（已核）

- 第一行 $Q_0=2\Delta=2L^{C_3}\le2(\log N)^{2C_3}$，用 Siegel–Walfisz。常数不可计算，但只需对充分大的 $A$ 成立，不影响结论。
- 第二行 $Q_0=2P\Delta\le N A^{-.0015+o(1)}$。导子 $h\le L^{C_4}$ 用 Siegel–Walfisz，$h\asymp R>L^{C_4}/2$ 用乘性大筛，费用 $L^2(N^2/R+NR)$，两项都省任意对数幂。因 $p>Q_0\ge d$，诱导特征在 $p$ 处与本原特征取值相同。
- 倒周期和 $\sum_{(k_1,k_2)=\delta}1/\mathcal L\ll 1/(l\delta)$：$k_i$ 是大素数 $b_i$ 乘短因子，按 $\sum_b(\log b)/b\ll1$ 成立。
- $\delta>\Delta$ 的部分用除数计数，费用 $L^{O(1)}(MN^2/(P\Delta)+MN)$，相对 (6) 为 $1/\Delta+P/N$。

### 2.5 非零频率（已核，(12) 只核了结构）

- **相位 (8)。**由 $mp_i=x+l\delta b_ij_it_i$ 消去 $m$，得 $p_2b_1j_1t_1-xf=p_1b_2j_2t_2$，其中 $f=(p_1-p_2)/(l\delta)$。于是 $t_1\equiv xf\,\overline{Rb_1}\pmod{Sb_2}$，并有 $m/\mathcal L=x/(p_1\mathcal L)+t_1/(Sb_2)$，这就是 (8) 的两个相位。
- **合并成 (9)。**两份标签的 $S_1,S_2$ 可以不互素，我单独核了这一点。令 $\overline{rk}$ 为模 $st$ 的逆，由 $R_2\overline{rk}\cdot R_1k\equiv1\pmod{S_1t}$ 得 $R_2\overline{rk}\equiv\overline{R_1k}\pmod{S_1t}$，两边乘 $S_2$ 后对模 $S_1S_2t$ 成立。所以两个相位之差恰为 $xy\,\overline{rk}/(st)$，$y=f_1h_1X_2'-f_2h_2X_1'$，与原文一致。
- **尺度 $\mathcal D_0=B^2T^4$。**非零频部分为 $(M/(PB^2J^2))B\sqrt{\mathcal W}$，要求它 $\ll MN^2P^{-1}L^{-D}$，等价于 $\mathcal W\ll B^2(NJ)^4L^{-2D}$。
- **对角 (11)。**$H/T^2\asymp gEF/T$。第一行为 $gE/N$，第二行为 $gEP/N$，都 $\ll gP/N$。乘 $N^{1/1000}$ 后在两行均省任意对数幂。
- **(12) 的重数计数。**我核了线性方程解的步长 $X_1'/d'$ 与调和和 $\sum 1/|p_1-p_2|$ 的来源，常数没有逐个重算。

### 2.6 谱界的代入（已核）

- **$j=0$ 项：**相对 (10) 为 $A^{o(1)}H^2/B$，指数至多 $2(.127+1/16)-111/256=-.0546$。
- **对 $r,s$ 用 Cauchy：**对 $O(Z^2)$ 对 $(r,s)$ 用 Cauchy，再代入 (12)，得到 (13) 第一行。用 $H\asymp gETF$、$K_0\ll gET^4$、$E=B^2/A$ 化简，得到第二行。
- **最终指数：**为 $-1+\tfrac{7}{64}+6t_0+\tfrac18+\max(0,\tfrac14-2t_0)$，其中 $\tfrac18$ 来自 $F^2\le A^{1/8}$。$t_0\le1/8$ 时至多 $-1/64$；$1/8<t_0\le.127$ 时至多 $-.003625=-29/8000$。与原文一致。最紧处余量 $.0036$，比 333 的余量宽得多。
- **与 moments/001 式 (1) 的对应：**
  - $m\leftrightarrow j$，$n\leftrightarrow y$，固定指标 $A\leftrightarrow x$，层 $q=rs\asymp T^4/\delta^4$；
  - $(1+\sqrt A/q)^{1/4}$ 变成 $(1+\sqrt A/T^4)^{1/4}$；
  - $D'\le A^\xi s$ 且 $r\asymp s$，所以 $(1+D'^2/q)^{1/4}=A^{O(\xi)}$；
  - $K\le K_0\ll q A^{o(1)}$；
  - Bessel 窗 $Z_{\rm sp}^{-2\vartheta}$ 正是 $(K_0s/(KD'))^{\vartheta}$。

### 2.7 无标记行与第二行（已核）

$a=wr$，$w$ 的素因子都 $\le\exp(\sqrt L)$，$r=1$ 或单个素数 $>A^{.127}$，因为 $2(.127)>1/4$。$R_1\le U<A^{.127}$，所以含 $r$ 的除数都超过 $R_1$，得 $M_{R_1}(a)=M_{R_1}(w)$。分两种情形：

- **$w\le R_1$：**此时 $M_{R_1}(w)=\mathbf1_{w=1}$，只剩素数行。
- **$w>R_1$：**取 $\theta=1/\sqrt L$，由 Rankin 法有 $\sum_{w>R_1,\,P^+(w)\le z}1/w\le R_1^{-\theta}\prod_{p\le z}(1-p^{\theta-1})^{-1}\ll L^{O(1)}\exp(-\rho\sqrt L)$，其中用到 $p^\theta\le e$。再由行权的平方矩和 Cauchy，这些行省任意对数幂。

另外，$v$ 为高次素数幂，或 $(av,A)>1$，这两类行共涉及 $O(A^{1-.127}L+A^{3/4}L)$ 个母整数。

### 2.8 只核了结构的部分

- 第 2 节物理格的端带费用和平方矩包络。
- 第 6 节的 (14)：卷积分解与无条件 Mertens 型界。思路标准，没有逐式重算。
- 013 式 (3) 用 005、006 比较主弧。现在 Lean 的 `two_bd_iff_a19f` 已经直接给出等价，(3) 不再在必经路上，我没有复核这两篇。

## 3. moments/001 式 (1) 的核对

- **尺度矩阵。**$W_r=r^{-1/2}\begin{pmatrix}r&-k\\q&rd\end{pmatrix}$，$rd+sk=1$。取 $d=\bar r,\ k=\bar s$，它与 Pascadi 式 (3.9) 的 $\begin{pmatrix}\sqrt r&-\bar s/\sqrt r\\ s\sqrt r&\bar r\sqrt r\end{pmatrix}$ 逐项相同。它也是 Hall 因子 $r$ 的 Atkin–Lehner 矩阵（行列式 $r$，左上 $r$，左下 $q$，右下 $rd$），所以与层外 Hecke 算子 $T_u$，$(u,q)=1$，交换，这是 Atkin–Lehner 的标准结论。原文给出的共轭矩阵验算是多余的，但没有错。
- **式 (5)。**$a\mid A$，$h\mid q^\infty$，$(A,q)=1$，所以 $(a,h)=1$，$R(h)\lambda(a)=R(ha)$。单指标界给 $V^2+(h,q)^{1/2}\sqrt{ha}/q\le V^2+h\sqrt A/q$。
- **四阶矩 (6)。**$P_f^2=\sum_jc_j\lambda_f(j)$，其中 $c_j=\sum_{t_1t_2=d_0^2j}\alpha\alpha$。由 $t_i\asymp Y$ 得 $d_0\asymp Y/\sqrt j$，所以 $|c_j|\ll\tau(j)Y/\sqrt j$，$\sum|c_j|^2\ll Y^2L^4$。因为 $(j,q)=1$ 且 $(h,j)=1$，有 $R(h)\lambda(j)=R(hj)$，可以直接用大筛。
- **Cauchy 一步。**$\sum w|\lambda|^2|P|^2\le\sup|\lambda|\,(\sum w|\lambda|^2)^{1/2}(\sum w|P|^4)^{1/2}$。合起来得 $V^2\sqrt h\,YA^\vartheta(1+\sqrt A/q)^{1/2}(1+D^2/q)^{1/2}$，且 $\sqrt h\,Y=D/\sqrt h\le D$。对 $h$ 用 Cauchy 只损 $A^{o(1)}$。
- **式 (7) 与合成。**$(A,q)=1$ 时 Hecke 关系的 Möbius 反演成立。固定 $d\mid A$，用大筛和 (4) 各开一次方，乘起来正是 (1) 的右端。Eisenstein 部分改用 $|\lambda|\le\tau$。
- **例外谱。**这里只用 Kim–Sarnak 的 $\vartheta=7/64$，没有用到 Pascadi 更细的例外谱大筛。粗界 $Z^{-2\vartheta}$ 已经足够。

## 4. 文献原文核对

我从 arXiv 取了 Pascadi 论文（2404.04239）的原文，逐条比对如下：

- **式 (3.9)：**$\mu(1/s)=q^{-1}$ 的尖点的规范尺度矩阵，与上文 $W_r$ 相同。
- **引理 B 式 (3.12)：**$S_{\infty\,1/s}(m,n;s\sqrt r\,c)=\mathbf1_{(c,r)=1}S(m\bar r,n;sc)$，正是 moments/001 式 (1) 所用的和。
- **引理 G：**单指标界 $K^2+(qnK)^\varepsilon(q,n)^{1/2}\mu(\mathfrak a)n^{1/2}$，对应 moments/001 式 (2) 第一行。
- **引理 H：**Deshouillers–Iwaniec 大筛 $(K^2+\mu(\mathfrak a)N^{1+\varepsilon})\|a\|_2^2$，包括例外谱，对应 (2) 第二行。

## 5. 对主线的意义

1. **$E(\Delta)$ 可以作为已复核的书面结果使用。**2bd154、a19f、$E(T)$、$E(P)$ 四者等价，只差 $E(P)$。
2. **这一步的余量宽。**最紧处为 $A^{-.0036}$，主要输入都是标准文献。相比之下，333 的余量只有 $A^{-.00005}$，那里才是下一步复核的重点。
3. **下一步。**复核 333 式 (2) 及其谱输入 330–332，然后检查式 (9) 三项各自还剩多少。
