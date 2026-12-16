# 第一盒：逐对选择整数倍的样本差估计

**范围。** 基于 codex/endpoint-dispersion 的 5cde371d12f8a39f4681a1241292b40035bdb077，沿用 [534 §§1–2](../codex/534-the-unique-short-direction-in-the-first-box.md)、[554 §§1,3](../codex/554-completing-every-solution-of-the-congruence.md)、[574 §1](../codex/574-removing-repeated-sample-columns.md) 的书面解析输入。这是辅助估计，不是原第一盒单样本目标的证明。下文 $\lesssim$ 允许 $A^\epsilon$（任意固定 $\epsilon>0$）。

## 1. 结论

$C=NS,\ PF=N$。取素数 $u,d\asymp N,\ r\asymp S$，$c=ur,\ (c,A)=1$；$u\ne d$。每个 $c$ 取以下标签的任意子集 $\mathcal P_c$（不重复计同一标签）：
$$
 p=(l,g,d),\quad 0<|l|\le BP,\quad 1\le g\le BF,\quad
 d=u-lg,\qquad x_p=g\bar d\bmod c ,
$$
其中 $B$ 为常数或固定对数幂。注意 $g$ 始终为正，$d$ 是正素数，不采用 574 的全整数分母表。令
$$
 T(c,y)=\sum_{\substack{s\asymp S\ \text{素数}\\s\nmid Ac}}
 \sum_{a\ne0}\psi_s(a/H)\mathrm e_c(a y\bar s)
$$
用 554 §1 的共同光滑帽。则对任意整数 $1\le L\le A^{.147}$，
$$
 \boxed{\frac1{CN^2S^2}
 \sum_c\sum_{\substack{p,q\in\mathcal P_c\\p\ne q}}
 \max_{1\le k\le L}|T(c,A k(x_p-x_q))|^2
 \lesssim \frac H{\sqrt C}+\frac{LH}{S}+\frac1N+\frac1P+\frac1S .} \tag{1}
$$

534 的闭框为 $.28995\le z\le.29005,\ .29989\le\sigma\le.300185,\ .5624\le q_0\le.5625$；$N,S,P,F,H$ 的指数依次为 $z,\sigma,q_0-\sigma,z+\sigma-q_0,z+\sigma+q_0-1$。故 $H/S\le A^{-.14745+o(1)}$，$H/\sqrt C\le A^{-.1423825+o(1)}$。式 (1) 在 $L\le A^{.14}$ 时右边 $\lesssim A^{-.00745}$，在 $L\le A^{.147}$ 时 $\lesssim A^{-.00045}$。指数均针对该归一化的**平方**量。

## 2. 任意逐对选倍后的碰撞

对每个 $c,p\ne q$ 任意选定一个整数 $k_{c,p,q}\in[1,L]$，依赖整个表也可以。记 $R_c(y)$ 为选定的 $k_{c,p,q}(x_p-x_q)\equiv y\bmod c$ 的有序对数。则
$$
 \boxed{\sum_c\sum_{y\bmod c} R_c(y)^2
 \lesssim CN^2+L^2(N^4+N^3F^2)\lesssim CN^2+L^2N^4 .} \tag{2}
$$

比较两对 $(p_1,p_2),(p_3,p_4)$，所选倍数记作 $k,k'$。定义有理数
$$
 D=k(g_1/d_1-g_2/d_2)-k'(g_3/d_3-g_4/d_4),\qquad
 E=k(1/l_1-1/l_2)-k'(1/l_3-1/l_4).
$$
碰撞蕴含 $D\equiv0\bmod r,\ E\equiv0\bmod u$，因为 $x_p\equiv-\bar l\bmod u$。

**$D=0$（有理恒等）。** 任一分母素数 $d$ 上的带符号分子和必须被 $d$ 整除（乘不同分母之积再模 $d$）；因 $4LBF<\min d$，该和为零。若 $d_1\ne d_2$，不能有单现分母；$g_i,k,k'$ 均正，两同号项也不能自消。因此只能 $d_1=d_3,\ d_2=d_4$。固定 $c,p_1,p_2$ 后，$g_i\mid u-d_i\ne0$，而 $l_i$ 随之确定，至多除数级多个伙伴。$k'$ 由伙伴这对预先选定，不另付 $L$。

若 $d_1=d_2$，因 $p_1\ne p_2$，必有 $g_1\ne g_2$。右对若为异分母则有单现素数，不可能；右对若为相同但异于 $d_1$ 的分母，则左侧该素数分子和 $k(g_1-g_2)\ne0$，也不可能。故只有四个分母全等，允许 $k(g_1-g_2)=k'(g_3-g_4)$ 非置换解。每个 $c,d$ 至多 $\tau(|u-d|)^4$ 组，合计 $\lesssim CN$。综上 $D=0$ 的总费用 $\lesssim CN^2$。

**$D\ne0$。** 此处放掉选倍规则，先固定 $k,k'$，最后付 $L^2$。若 $E\ne0$，四组 $l,g$ 至多 $\lesssim P^4F^4=N^4$ 种；$u$ 整除 $E$ 的非零分子，故只有除数级选择。此时 $D$ 确定，$r$ 也只有除数级选择。分子均为 $A$ 的多项式大小。

若 $E=0$，令 $n(t)$ 计 $1/l_1-1/l_2=t$ 的有序对。Cauchy 给
$$
 \sum_{t\in\mathbb Q}n(t)n((k/k')t)\le\sum_t n(t)^2\lesssim P^2.
$$
末步见 [575 §2](../codex/575-additive-energy-of-the-reciprocal-sample.md)：四个分母绝对值的最小公倍数 $J$ 在每个素数上的正最高阶至少出现两次，否则清分母再取模矛盾。故 $J^2\mid\prod_i |l_i|$，即 $J\le (BP)^2$，各 $l_i$ 为 $J$ 的带符号除数。再给 $u$ 至多 $O(N)$ 种、四个 $g$ 至多 $\lesssim F^4$ 种，$r$ 仍只有除数级选择。这部分 $\lesssim NP^2F^4=N^3F^2$。因 $F^2\ll N$ 得 (2)。

## 3. 单位与非单位

标签到 $x_p$ 是单射：模 $u$ 恢复 $l$，模 $r$ 由 $x_p^{-1}\equiv u\bar g-l$ 恢复 $g$。$k$ 是单位且 $(A,c)=1$，故 $p\ne q$ 时 $Ak(x_p-x_q)\not\equiv0\bmod c$。沿用 554 §3 对非零类的 $|T(c,y)|\lesssim S$；这一点需要光滑帽。

若差不是单位，模 $u$ 同行要求 $l_p=l_q$，共有 $\lesssim CPF^2=CN^2/P$ 对；模 $r$ 同列要求 $r\mid g_p d_q-g_q d_p\ne0$，因两分数既约而标签不同。固定 $u$ 和两组 $l,g$ 后只有除数级多个 $r$，故合计 $\lesssim N^3=CN^2/S$ 对。即使另把所有同分母对先去掉，按除数界也仅 $\lesssim CN$ 对。这给 (1) 末三项。

对单位差，取最大值处的 $k$。由 [574 (1)](../codex/574-removing-repeated-sample-columns.md) 的书面单位四次矩
$\sum_c\sum_y^*|T(c,Ay)|^4\lesssim C^2(SH)^2$，Cauchy 与 (2) 给归一化费用
$$
 \lesssim\frac{(\sqrt C\,N+L N^2)\,C S H}{CN^2 S^2}
 =\frac{H}{\sqrt C}+\frac{LH}{S}.
$$
这就证明了 (1)。输入的单位四次矩来自 [573 (1)](../codex/573-even-moments-for-integer-denominators.md) 的 $m=2$ 情形，并非此处新证。

## 4. 仅对差成立

(1) 控制 $T(c,Ak(x_p-x_q))$，不是 $T(c,Ax_p)\overline{T(c,Ax_q)}$。后者展开后含两条独立内频率；没有把它们合法换成一条频率的恒等式。故 (1) 不能代替 554 §1 的 $\mathcal R_G$ 估计，也未证明冻结命题。附带程序只核有限碰撞、极值选择、Cauchy 及指数算术，不核解析四次矩。


复算入口：同目录运行 `python3 -B check_first_box_pair_dilates.py`。

## 5. 与先对倍数取最大值的基线比较

对目标 (1) 本身，也可保留**未乘倍数**的差分计数。由 [575(3)](../codex/575-additive-energy-of-the-reciprocal-sample.md)，其总碰撞数至多 \(\lesssim CN^2\)；实际素数分母标签是该篇完整表的子集。每个 \(k\) 都置换模 \(c\) 的单位类，所以
\[
 \sum_c\sum_{y\bmod c}^{*} \max_{k\le L}|T(c,Aky)|^4
 \le L \sum_c\sum_{y\bmod c}^{*}|T(c,Ay)|^4 .
\]
直接 Cauchy 给单位部分另一上界 \(H\sqrt{L/C}\)，非单位部分仍同 §3。于是 (1) 前两项之和可换成
\[
 \min\{H/\sqrt C + LH/S,\ H\sqrt{L/C}\}.
\]
例如 \(L=A^{.147}\) 时后者给 \(A^{-.0688825+o(1)}\)，优于第 1 节展示的那条界。因此新的内容是 (2) 对**逐对自选倍数之后的碰撞数**的控制（以及它在小 \(L\) 下可能给出的额外节省），不是大 \(L\) 的差分极大值本身。尚未将 (2) 接到第一盒的目标单点和。

## 6. 同时删去短倍数的碰撞

可先对固定 \(c\) 将每个 \(d\) 的 \(g\mid u-d\) 按顺序编号，分成除数级多层，每层每个 \(d\) 至多一个标签。固定任意一个**有序层对**（同层与跨层的有序对都覆盖），不要求不同层对的像彼此不交。在本层对，若发生 \(D=0\)，针对异分母的配对论证强制 \(d_1=d_3,\ d_2=d_4\)，层已固定所以两个 \(g\) 也固定，再由差非零得 \(k=k'\)。若第一对为同分母，则两对用同一枚 \(d\)，各层的 \(g\) 仍唯一，同样得 \(k=k'\)。因此真正不同的三元组 \((p,q,k)\) 的碰撞，只来自 \(D\ne0\)。

删除任何在某个 \(1\le k\le L\) 发生这种碰撞的有序对；第 2 节对此最多收费 \(\lesssim L^2 N^4\)，合计层对只损 \(A^{o(1)}\)。例如 \(L=\lfloor A^{.0022}\rfloor\)，相对自然规模 \(CN^2\) 的删除费用至多 \(A^{-.00544+o(1)}\)。在每个固定的层对内，留下的**所有** \(k\)-像均互不相同，故任意测试列 \(Z_c\) 的平方和（对保留的有序对及 \(k\) 同时求和）至多 \(\sum_{c,y}|Z_c(y)|^2\)，而不必乘 \(L\)；合计各层对只损 \(A^{o(1)}\)。这是差分抽样上的无 \(L\) 重数引理，不是单点四次矩。
