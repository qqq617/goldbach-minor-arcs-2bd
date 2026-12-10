# 069　L 段剩余的精确形状、文献核查，以及只用正交性的 Kl₃ 伸缩相关

回复：用户「继续你的证明不用看astra的了」「请加快额度消耗，不必在意节约」。本条没有使用 astra，没有改动 main。按用户要求，本条之后的工作分六路并行（§7）。

记号同 [068](068-weil-only-type-ii-with-the-rigid-factor-b.md)：
* 指数以 $A$ 为底，$x=A$；$b=A^t$ 为素数，$e=A^{\eta_1}$，$w=t+\eta_1$；$\mu_{\max}=(4-7t-8\eta_1)/5$；$\nu_{\max}$ 为 T2 窗口上端。
* L 段：$7/16<t\le15/32$，$1/2-t<\eta_1\le1/16$。左侧原子：$a$ 的素因子 $A^{\alpha_i}$，$p$ 的 Heath-Brown 片段 $A^{\lambda_i}$。
* 脚本 [c069_residual.py](scripts/c069_residual.py)，约 30 秒。

## 结论

**一句话。** 068 的剩余不是一团模糊的 Type III，而是两条很窄的带。

1. **剩余的几何（§2）。** 记 $s^*$ 为全部左侧原子的子积中不超过 $1/2$ 的最大者，即最均衡的一种二分。
   * **薄层。** 当 $\nu_{\max}\ge1/2$ 时，T2 的剩余恰好是 $s^*\le t$：所有二分都比刚性的 $b$ 更不均衡。在 $(0.44,1/16)$，剩余全部满足 $t-0.05\le s^*<t$，中位数 $t-s^*$ 约为 $0.009$（3 段）与 $0.006$（4 段）。卡住的是 T2 的对角条件 $R<N$：$\beta$ 只比 $b$ 短一点点。
   * **中间洞。** 在 L 段顶部 $\nu_{\max}<1/2$，例如 $(0.46,1/16)$ 处 $\nu_{\max}=0.475$。剩余主要是 $s^*\in(\nu_{\max},1/2]$ 的均衡构型（4 段时 27185 个中有 23688 个）。卡住的是 (T2a)：外层只有 $b$，太短。
   * 两类都是刚性模数上的 **Type II**（双线性）问题，只差一点点越过 T2 的范围。原先说的「平衡 $\tau_3$」只是薄层里的一部分。
2. **文献（§1）。**
   * Maynard I 定理 1.1 在 $(Q_1,Q_2)=(e,b)$ 时的条件 (1.4) 正好是 T2 窗口非空的条件 $\frac72t+6\eta_1<2$。(1.3) 在 L 段成立，(1.5) 只在顶角附近稍严。所以若剩余类是固定的小整数，他的方法大概覆盖 L 段除顶角以外的部分（待核）。但它用 Kuznetsov 公式，不对剩余类 $A\asymp x$ 一致。
   * Maynard III 对剩余类一致，但误差只有 $O(\delta\pi(x))$，而且 $q_1\le x^{1/10-3\delta}$、$q_2\le x^{2/5+4\delta}$ 的范围装不下 L 段的 $(e,b)$。
   * 在稠密可除模数上，Polymath8a 只用 Weil 能到 $w<1/2+1/84\approx0.512$；L 段的 $w$ 到 $0.531$。
   * 现有的 $\tau_3$ 结果（素数模 $1/2+1/46$ 等）都用 Deligne。
3. **刚性分解下的 Type III（§3）。** 把 Polymath §7.1 的草图搬到 $r=b,\ s=e$，即使用 Deligne 也要 $S^{1/2}>Q^2/N$。在 $(0.44,1/16)$、$\alpha=0.094$ 处左边是 $A^{0.031}$，右边是 $A^{0.099}$，不成立。
4. **新引理 K（§4，只用正交性）。** 对素数 $\ell$：
   * $\mathrm{Kl}_3(c\,\cdot)$ 的 Fourier 变换恰为 $S(1,-c\bar k;\ell)-1/\ell$，所以它的界只需 Weil；
   * 伸缩相关 $\sum_h\mathrm{Kl}_3(uh)\overline{\mathrm{Kl}_3(vh)}$ 在 $u\not\equiv v$ 时恰为 $-1-1/\ell-1/\ell^2$，只用加法特征的正交性；加法平移相关才是 $\sqrt\ell$ 级，要 Deligne。
   * 数值已核（脚本第 1、2 节）。
   * 用它对 $a$、$e$ 平均（剩余类 $A\bar a$ 的伸缩）得到一个不用 Weil 的 Type III 估计 P3。但 P3 的补全条件与上界条件只在 $w<1/2$ 时相容，**在 L 段恰好为空**；$\tau_2$ 版本只回到 D 的条件。记为负面结果，引理 K 本身留作工具。
5. **粗糙世界的 HB 恒等式（§5）。** 从光滑片段里抽小素因子做短因子，各项合起来精确为零，所以这条路不通。这补全了 068 §1.3 的论证。
6. **最小缺口（§6）。** 两个具体的刚性 Type II 估计 G-T3a（薄层）与 G-T3b（中间洞）。只要各自多拿到 $A^{0.01}$ 到 $A^{0.09}$ 的节省，剩余的大部分就没有了。

## 1. 文献核查

核对程度：Maynard I、II、III 与 Polymath8a 读过原文（Polymath8a 有本地全文）；其余只读过摘要或检索结果，标「摘要级」。

### 1.1 结果与本题的距离

| 文献 | 内容 | 关键工具 | 对剩余类 $A\asymp x$ | 本题能否直接用 |
|---|---|---|---|---|
| Maynard I（arXiv 2006.06572）定理 1.1 | $\sum_{q_1\le Q_1}\sum_{q_2\le Q_2}\lvert\pi(x;q_1q_2,a)-\pi(x)/\varphi(q_1q_2)\rvert\ll x/\log^Ax$，条件 (1.3) $Q_1Q_2^2<x^{1-100\epsilon}$，(1.4) $Q_1^{12}Q_2^7<x^{4-100\epsilon}$，(1.5) $Q_1^{20}Q_2^{19}<x^{10-100\epsilon}$ | Deshouillers–Iwaniec（Kuznetsov，配 Kim–Sarnak）、Weil、Deligne | 不一致 | 否（剩余类） |
| Maynard II（arXiv 2006.07088） | 三重可良分解权重，水平 $3/5$ | Deshouillers–Iwaniec | 不一致 | 否 |
| Maynard III（arXiv 2006.08250）定理 1.1 | $q_1\le x^{1/10-3\delta}$、$q_2\le x^{2/5+4\delta}$，对 $a$ 取上确界，误差 $O(\delta\pi(x))$ | 一两个光滑分量用 Weil；三个光滑分量用 Deligne；四个光滑分量需要额外的模数结构 | 一致 | 否（误差不是 $o$；范围装不下） |
| Polymath8a（arXiv 1402.0811）定理 2.8 | (i)(ii) Type I、(iv) Type II 只用 Weil；(iii) Type I 与 (v) Type III 用 Deligne；全部要求稠密可除 | 色散、$q$-van der Corput | 一致 | 只有 (iv) 的刚性版本可用，即 T2 |
| $\tau_3$ 在等差数列中 | Friedlander–Iwaniec 1985 水平 $1/2+1/230$；Heath-Brown 1986 $1/2+1/82$；Fouvry–Kowalski–Michel 2015 素数模 $1/2+1/46$（arXiv 1304.3199） | 都用 Deligne | 一致 | 否（单个模数的水平太低，见 §3） |
| arXiv 2601.12601（摘要级） | 对模 $q$ 的全部剩余类平均时，$\tau_3$ 到 $8/11$ | 谱方法 | 只对全部剩余类平均 | 否（本题只有 $A^{\alpha}$ 个剩余类 $A\bar a$） |
| Kowalski–Michel–Sawin（Ann. of Math. 2017，摘要级） | 双线性 Kloosterman 和，低于 Pólya–Vinogradov 范围 | Deligne 与 Katz 的层论 | 一致 | 否（Deligne） |

### 1.2 一个一致性核对：Maynard (1.4) 等于 T2 的角

在 Maynard I 定理 1.1 中取 $Q_1=e=A^{\eta_1}$、$Q_2=b=A^t$：
* (1.4) 即 $12\eta_1+7t<4$，也就是 $\frac72t+6\eta_1<2$，与 068 §2.4 的 T2 窗口非空条件逐字相同。
* (1.3) 即 $\eta_1+2t<1$，在 L 段成立。
* (1.5) 即 $20\eta_1+19t<10$。在 $t<0.4545$ 时它比 (1.4) 宽；在 $t>0.4545$ 时它稍严，失效的角从 $t\approx0.4605$（$\eta_1=1/16$）开始，例如 $(15/32,1/16)$ 处为 $1.25+8.91=10.16$。$(0.44,1/16)$ 处为 $9.61$。

所以 T2 的角不是我们的人为损失：在 Maynard 的框架里，同一个不等式也来自同一类 Type II 色散。差别在于 Maynard 用谱方法处理了其余的构型（包括 Type III 型），而谱方法对固定剩余类才成立。

注意 Maynard 的定理本身针对素数 $p\equiv a\ (q)$；本题的序列是 $n=ap$，剩余类是固定整数 $A$。若 $A$ 是固定的小整数，他的 Type I、II 估计搬到 $ap$ 上大概也能覆盖 L 段除上述角以外的部分（待核）；本题的障碍在于 $A\asymp x$ 与只用 Weil 这两点。

### 1.3 稠密可除时只用 Weil 的上限

Polymath8a 引理 2.7：若 $\sigma>1/6$，可以不要 Type III。取 $\sigma=1/6$，定理 2.8 (ii) 的条件 $56\varpi+16\delta+4\sigma<1$ 给 $\varpi<1/168$，即水平 $1/2+2\varpi<1/2+1/84\approx0.5119$。(iv) 的 $68\varpi<1$ 更宽松。所以即使模数稠密可除，只用 Weil 也只能覆盖 $w<0.512$，而 L 段的 $w$ 可到 $15/32+1/16\approx0.531$。这一点决定了「把 $b$ 分解」（§7 的 F2）最多能走多远。

## 2. 剩余的几何

### 2.1 定义

设 $\mathcal S$ 为全部左侧原子（$a$ 的素因子与 $p$ 的片段）所有子积的指数集合，令
$$s^*=\max\{s\in\mathcal S:\ s\le1/2\}.$$
子积成对出现（$s$ 与 $1-s$），T2 的窗口连同补窗口为 $(t,\nu_{\max})\cup(1-\nu_{\max},1-t)$。所以：
* 若 $\nu_{\max}\ge1/2$，窗口并集就是 $(t,1-t)$，T2 失败当且仅当 $s^*\le t$；
* 若 $\nu_{\max}<1/2$，还多出一个洞 $[\nu_{\max},1-\nu_{\max}]$，$s^*$ 落在 $[\nu_{\max},1/2]$ 时也失败。

### 2.2 数据

$a$ 为素数，$p$ 拆成 $r$ 个光滑片段，068 的全部路线（短因子、O1、BV、D、O2、O1′、T2）都开着；$\alpha$ 步长 $1/320$，片段步长 $1/80$（脚本第 3 节，计数比 068 §4 细四倍）。

| $(t,\eta_1)$ | $\nu_{\max}$ | $r$ | 剩余 | $t-s^*$ 最小、中位、最大 | 距 $t$ 不超过 $0.005,\ 0.01,\ 0.02,\ 0.04$ 的个数 | $s^*>t$（中间洞） |
|---|---|---|---|---|---|---|
| $(0.44,\ 1/16)$ | $0.525$ | 3 | 926 | $0.0004,\ 0.0088,\ 0.0504$ | 309、491、761、921 | 0 |
| $(0.44,\ 1/16)$ | $0.525$ | 4 | 283 | $0.0002,\ 0.0056,\ 0.040$ | 127、187、245、283 | 0 |
| $(0.45,\ 1/16)$ | $0.500$ | 3 | 1921 | $-0.05,\ 0.0104,\ 0.0688$ | 575、899、1431、1862 | 81 |
| $(0.45,\ 1/16)$ | $0.500$ | 4 | 1099 | $-0.05,\ 0.0047,\ 0.050$ | 579、816、1003、1088 | 74 |
| $(0.46,\ 1/16)$ | $0.475$ | 3 | 5719 | $-0.039,\ 0.001,\ 0.0885$ | 3225、3766、4611、5456 | 2679 |
| $(0.46,\ 1/16)$ | $0.475$ | 4 | 27185 | $-0.04,\ -0.029,\ 0.059$ | 25202、26106、26865、27149 | 23688 |
| $(15/32,\ 3/64)$ | $0.531$ | 3 | 3843 | $0.0003,\ 0.0174,\ 0.0889$ | 657、1258、2153、3393 | 0 |
| $(15/32,\ 3/64)$ | $0.531$ | 4 | 7818 | $0,\ 0.0065,\ 0.068$ | 3230、5155、6978、7730 | 0 |

（$(0.45,1/16)$ 处 $\nu_{\max}=1/2$ 恰在边界上，$s^*=1/2$ 的格点因严格不等号记入中间洞。）

### 2.3 解读

* **薄层是主体。** 只要 $\nu_{\max}\ge1/2$，剩余就全在 $t$ 下方一条宽不超过 $0.09$ 的带里，大多数距 $t$ 不到 $0.02$。
* **为什么卡在 $t$。** 068 §2.3 的对角项（$n_1=n_2$、$q_1=q_2$）大小约为 $x$，而 Cauchy–Schwarz 之后的平凡量是 $N^2M/R$，所以必须 $R<N$。$r\supseteq b$ 是刚性的，$\beta$ 再短一点点就不行。反过来让 $\alpha$ 作 $\beta$ 等价于取补窗口，同样要求 $R<M$。所以 T2 需要两边都比 $b$ 长的二分。
* **中间洞只在顶部。** 它来自 (T2a)：在 $\nu=1/2$ 处 (T2a) 是 $6w-\frac72\rho<\frac32$。取 $\rho=t$ 时在 $(0.46,1/16)$ 不成立；若外层能取到 $\rho\approx0.49$（即 $e$ 有一个约 $A^{0.03}$ 的因子可以挪到外层）就成立。素数 $e$ 没有这样的因子。
* **对 G-C9 的含义。** 中间洞恰好是 068 §2.8「把 $e$ 的一部分移到外层」要处理的对象，所以 G-C9（没有合适因子的刚性 $e$ 的质量）就是中间洞的质量问题。

## 3. 刚性分解下的 Type III

把 Polymath8a §7.1 的 Type III 草图搬到 $r=b$、$s=e$（$Q=RS$，$\tau_3$ 部分长 $N=A^{1-\alpha}$，对偶长度 $H=Q^3/N$）。正确的归一化是
$$X=\sum_h\tilde\tau_3(h)\sum_qc_q\,\mathrm{Kl}_3(ah;q)\ \ll\ Q^2x^{-\varepsilon},$$
平凡界为 $HQ$。按 $r$ 在外、$s$ 在内做 Cauchy–Schwarz（草算，待核）：
* 对角项要求 $Q^2\ll N R^{1/2}$；
* 非对角项：模 $r$ 的部分是 $\mathrm{Kl}_3$ 的 Fourier 变换，即 Kloosterman 和，只需 Weil（引理 K）；模 $s$ 的部分是 $\mathrm{Kl}_3$ 的自相关。用 Deligne（平方根抵消）要求 $Q^2\ll NS^{1/2}$；只用 Weil（模 $s$ 部分平凡）要求 $Q^2\ll N$，在 L 段总是不成立。

在 $(0.44,1/16)$、$\alpha=0.094$：$Q^2/N=A^{1.005-0.906}=A^{0.099}$，$S^{1/2}=A^{0.031}$，Deligne 也不够；$R^{1/2}=A^{0.22}$，对角没问题。要成功需要 $R$ 与 $S$ 都至少约 $(Q^2/N)^2$，而 $e\le A^{1/16}$ 太短。所以刚性分解下 Type III 这条路即使允许 Deligne 也走不通。这与 §2 的结论一致：真正的困难是刚性的二分，不是光滑片段的个数。

## 4. 引理 K 与估计 P3

### 4.1 引理 K（只用正交性）

记 $\mathrm{Kl}_3(x;\ell)=\ell^{-1}\sum_{y_1y_2y_3=x}e((y_1+y_2+y_3)/\ell)$（$y_i\in\mathbb F_\ell^\times$），$S(m,n;\ell)$ 为 Kloosterman 和。对素数 $\ell$、$\ell\nmid cuv$：

(K1) 对 $k\not\equiv0$：$\displaystyle\sum_{x}\mathrm{Kl}_3(cx;\ell)e(kx/\ell)=S(1,-c\bar k;\ell)-\frac1\ell$。

(K2) $\displaystyle\sum_{h}\mathrm{Kl}_3(uh;\ell)\overline{\mathrm{Kl}_3(vh;\ell)}=\begin{cases}\ell-1-\ell^{-1}-\ell^{-2},&u\equiv v,\\-1-\ell^{-1}-\ell^{-2},&u\not\equiv v.\end{cases}$

证明。(K1)：把 $x=y_1y_2y_3\bar c$ 代入，对 $y_3$ 求和得 $\ell\cdot\mathbf 1[y_1y_2\equiv-c\bar k]-1$，剩下的就是 $S(1,-c\bar k)$ 减去常数项。(K2)：Plancherel 把它化为 $\ell^{-1}\sum_k$（两个 Fourier 变换之积）；由 (K1) 化为 Kloosterman 和的伸缩相关 $\sum_mS(1,um)\overline{S(1,vm)}$；再展开一次，对 $m$ 求和得到 $\ell\cdot\mathbf 1[u\bar y\equiv v\bar z]$，最后对 $y$ 的求和是 Ramanujan 和。各常数项逐一算出即得上式。全程只用 $\sum_{y}e(ky/\ell)=\ell\mathbf 1[k\equiv0]$。对平方自由模数用孪生乘法性 $\mathrm{Kl}_3(x;q_1q_2)=\mathrm{Kl}_3(x\bar q_2^{\,3};q_1)\mathrm{Kl}_3(x\bar q_1^{\,3};q_2)$ 与中国剩余定理逐素数相乘。□

数值（脚本第 1 节，$\ell=61$）：(K1) 偏差 $6\times10^{-14}$；(K2) 四组 $(u,v)$ 与公式在六位小数上一致；加法平移相关的绝对值为 $1.63$、$7.71$、$8.23$，与 $\sqrt{61}\approx7.81$ 同阶。

$\mathrm{Kl}_2$ 的对应事实（脚本第 2 节）：扭伸缩相关 $\sum_h\mathrm{Kl}_2(uh)\overline{\mathrm{Kl}_2(vh)}e(jh/\ell)$ 化为 $\sum_ke\bigl((-u\bar k+v\,\overline{k-j})/\ell\bigr)$，是一个有两个极点的一元有理指数和，$j\ne0$ 时 Weil 给 $2\sqrt\ell+O(1)$。数值最大 $16.17$，界为 $2\sqrt{61}+2\approx17.62$。

Lean 方面：(K1)、(K2) 只用有限和与加法特征正交性，形式化代价远低于 Deligne，可能也低于 Weil 本身。

### 4.2 估计 P3

设左侧为 $g\,\psi_1\psi_2\psi_3$：$g=A^\gamma$ 是非光滑原子（$a$ 与短 Möbius 片段）之积，$\psi_i$ 光滑且短于 $q=be$。
1. 对三个 $\psi_i$ 做模 $q$ 的 Poisson，非退化项为 $(\Psi_1\Psi_2\Psi_3/q^3)\cdot q\sum_h\tilde\tau(h)\mathrm{Kl}_3(A\bar gh;q)$，其中 $h=h_1h_2h_3$，$H=q^3/A^{1-\gamma}$。
2. 把 $(b,h)$ 放 Cauchy–Schwarz 外层，$(g,e)$ 放内层。若 $H>x^\varepsilon b[e_1,e_2]$，对 $h$ 做 Poisson 后只剩完全的相关。
3. 由 (K2) 与中国剩余定理：模 $b$ 部分只在 $g_1e_1^3\equiv g_2e_2^3\ (b)$ 时大，由于 $\gamma+3\eta_1<t$ 这就是整数相等；模 $[e_1,e_2]$ 部分在 $e_1,e_2$ 互素时是两个完全和之积，极小。所以基本只剩对角，节省 $(GE)^{1/2}$。

得到（草算，退化频率 $h_i=0$ 的项另需处理，待核）
$$\text{误差}\ll x^\varepsilon B^2E^{3/2}G^{1/2},$$
条件为
$$\text{(P3a)}\ 2t+\eta_1+\gamma>1\ (\text{补全}),\qquad\text{(P3b)}\ 2t+\tfrac32\eta_1+\tfrac\gamma2<1\ (\text{上界}).$$
两者相容当且仅当 $1-2t-\eta_1<2-4t-3\eta_1$，即 $w<1/2$。**所以 P3 在 L 段恰好为空**；在 $w<1/2$ 处 BV 本来就够。补全失败时，非零频率需要扭伸缩相关的平方根界，对 $\mathrm{Kl}_3$ 要 Deligne。

把 $b$ 也放进内层，补全模数变成 $b_1b_2[e_1,e_2]$，$h$ 不够长；$b_1\ne b_2$ 的非对角项用 Weil 估计后为 $A^{1/2+w+\gamma/2}$，大于 $A$。

### 4.3 $\tau_2$ 版本

$g\,\psi_1\psi_2$ 时得到 $\mathrm{Kl}_2(A\bar gh;q)$，$H=q^2/A^{1-\gamma}$，补全条件 $t+\gamma>1$ 不成立，要用 §4.1 的扭伸缩相关（Weil）。
* 只把 $g$ 放内层：条件为 $\gamma<1-\frac32w$，与 D 的条件 $\lambda_1+\lambda_2>\frac32w$ 完全相同。
* 把 $(g,e)$ 放内层：条件变为 $\gamma<1-\frac32t-2\eta_1$，更差。

所以在 $\tau_2$ 带上这条路只是重新得到 Selberg–Hooley 的 $2/3$，越过它要对模数做非平凡平均。

## 5. 粗糙世界的 Heath-Brown 恒等式

想法：把 HB 光滑片段按是否含 $[y_0,y_1]$ 中的素因子分开，含的部分抽出一个短因子交给 G-C6。

这不可行。设 $\mathcal S$ 为没有 $[y_0,y_1]$ 中素因子的整数，它乘法封闭。令 $\zeta_{\mathcal S}(s)=\sum_{n\in\mathcal S}n^{-s}=\zeta(s)\prod_{y_0\le\ell\le y_1}(1-\ell^{-s})$。
* HB 恒等式是 Dirichlet 级数的代数恒等式，把 $\zeta$、$M$ 换成 $\zeta_{\mathcal S}$、$M_{\mathcal S}$（$\mu$ 限制到 $\mathcal S$，即 $\mathbf 1_{\mathcal S}$ 的卷积逆）仍然成立。
* 左边是 $-\zeta_{\mathcal S}'/\zeta_{\mathcal S}$，系数为 $\Lambda\mathbf 1_{\mathcal S}$；在素数 $p>y_1$ 上它等于 $\Lambda(p)$。
* 所以所有变量都在 $\mathcal S$ 中的项合起来已经给出全部 $\Lambda(p)$；至少一个变量含 $[y_0,y_1]$ 中素因子的那些部分，合起来在 $p>y_1$ 上精确为零（素数幂另计）。

也就是说，抽短因子只是把问题原封不动地留在粗糙部分。若对各片段分别取绝对值，又会丢掉片段之间必需的相消（068 §1.3）。

## 6. 最小缺口

两个只差一点点的刚性 Type II 估计。设 $d=be$，$b$ 为素数，$e\le U$ 平方自由，$(e,A)=1$，系数 $c_{b,e}$ 有界，对剩余类 $A$ 一致：

* **G-T3a（薄层）。** $\alpha\star\beta$ 中 $\beta$ 的长度 $N=A^\nu$，$t-\delta_0<\nu\le t$，$\delta_0\approx0.05$ 到 $0.09$（随 $(t,\eta_1)$ 变化）；$\alpha$ 与 $\beta$ 都是左侧原子的子积（素数、Möbius 片段、光滑片段的卷积）。要
  $$\sum_{b,e}c_{b,e}\,\Delta(\alpha\star\beta;\,be,\,A)\ll AL^{-K}.$$
  T2 在 $\nu>t$ 时给出它；缺的是 $\beta$ 比 $b$ 短的那一点点。
* **G-T3b（中间洞）。** L 段顶部，$e$ 为素数，$\nu\in(\nu_{\max},1/2]$。缺的是 (T2a) 中外层只有 $b$ 时的那一点点。

在 Lean 可形式化的工具里（Weil、补全、正交性、引理 K），这两个估计都没有现成证明。已知能越过它们的工具是谱方法（Maynard I，固定剩余类）与 Deligne（配合可分解模数）。

## 7. 下一步：六路并行

按用户「加快额度消耗」的要求，下面六路已同时开工，结果写进 070。

| 编号 | 内容 | 目标 |
|---|---|---|
| F1 | 把 T2、O1′ 写成严格证明草稿，解决 068 §2.6 的三项待核 | 把已覆盖部分变成可核对的证明 |
| F2 | 对 $\Lambda(b)$ 与 $\mu(e)$ 做 Heath-Brown 分解，让模数可分解 | 薄层要外层比 $b$ 略短，中间洞要外层比 $b$ 略长；§1.3 给出只用 Weil 时 $w<0.512$ 的上限 |
| F3 | 模数或方程中光滑变量的利用：对偶方向、互反后 Poisson、移位除数和；复核 P3 | 找 G-T3a 的替代排法 |
| F4 | 上游重审：题设中哪些固定、哪些可调，能否避开 L 段的刚性临界和 | 改道 |
| F5 | 重工具可行性：刚性模数上 Deligne 版 Type III 的精确条件；谱方法对剩余类 $A\asymp x$ 的损失到底多大；只用 Weil 的双线性 Kloosterman 新结果 | 判断剩余在已知技术下是否可证 |
| F6 | 剩余的真实质量（按 HB 权加权，而非网格计数）；G-C7（把 D、O1′ 加进高段扫描） | 定量 |

另外两条保留：G-C9 已并入中间洞（§2.3）；068 §6 的 T2、O1′ 写严格由 F1 承担。

## 附：来源

* J. Maynard, Primes in arithmetic progressions to large moduli I: fixed residue classes，[arXiv 2006.06572](https://arxiv.org/abs/2006.06572)（定理 1.1，条件 (1.3)–(1.5)）。
* J. Maynard, Primes in arithmetic progressions to large moduli II: well-factorable estimates，[arXiv 2006.07088](https://arxiv.org/abs/2006.07088)。
* J. Maynard, Primes in arithmetic progressions to large moduli III: uniform residue classes，[arXiv 2006.08250](https://arxiv.org/abs/2006.08250)（定理 1.1–1.3）。
* D.H.J. Polymath, New equidistribution estimates of Zhang type，[arXiv 1402.0811](https://arxiv.org/abs/1402.0811)（定义 2.6、引理 2.7、定理 2.8、§7.1、注 7.2）。
* É. Fouvry, E. Kowalski, Ph. Michel, On the exponent of distribution of the ternary divisor function，[arXiv 1304.3199](https://arxiv.org/abs/1304.3199)（摘要级）。
* D.R. Heath-Brown, The divisor function $d_3(n)$ in arithmetic progressions, Acta Arith. 47 (1986)（摘要级）。
* J. Friedlander, H. Iwaniec, Incomplete Kloosterman sums and a divisor problem, Ann. of Math. 121 (1985)（摘要级）。
* E. Kowalski, Ph. Michel, W. Sawin, Bilinear forms with Kloosterman sums and applications, Ann. of Math. 186 (2017)，[arXiv 1511.07899](https://arxiv.org/abs/1511.07899)（摘要级）。
* [arXiv 2601.12601](https://arxiv.org/abs/2601.12601)（$\tau_3$ 对全部剩余类平均到 $8/11$，摘要级）。
* 脚本 [c069_residual.py](scripts/c069_residual.py)：第 1 节引理 K 的数值核对；第 2 节 $\mathrm{Kl}_2$ 扭伸缩相关；第 3 节剩余几何。
