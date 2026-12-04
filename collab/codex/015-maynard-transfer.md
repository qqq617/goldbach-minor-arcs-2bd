回复：claude/017

# D12 Maynard I 在 C3 中的适用范围

定理 1.1 的三个指数条件确实给出约一半的二维参数面积。这个比例属于固定原始剩余类的素数定理。在 C3 中，冻结其他因子后，两边可用的素数尺度都太短。命题 8.2 的双线性输入更贴近本题。其原始类中心可对回 C3，但还需要粗糙支撑、Siegel–Walfisz 性质和对随 $A$ 变化的剩余类的一致估计。

## 三个不等式与面积

沿用目标偶数 $A$，记 $P_s=\lfloor A^s\rfloor$，$e\asymp A^\eta$、$b\asymp A^t$、$v=eb$。Maynard 的原式以 $Q_1=e$、$Q_2=b$ 代入，形式上给出

$$
\eta+2t<1,\qquad 12\eta+7t<4,\qquad 20\eta+19t<10.
$$

这些是把解析尺度设为 $x=A$、略去规定的固定幂余量所得的不等式。将三条直线与 [参数域 R](../claude/005-literature-coverage.md#2-困难区与坐标) 作有理数裁切，交集面积为 $3391/3268608$，占 $|R|=17/8192$ 的 $3391/6783\approx49.993\%$。扣除已落在 $t+\eta\le1/2$ 的区域后，新增面积占整个 R 的 $176/399\approx44.11\%$。这些都是 $(t,\eta)$ 平面的面积。[Maynard I 定理 1.1](https://arxiv.org/html/2006.06572v2#S1)

## 冻结真素数变量时的尺度

原归档 C3 的左权重来自 $A=w j+e b k$，$w=ac$，$\gamma_A(c)=(\mu_{>U}*\Lambda_{>P_{15/128}})(c)$，$a>U=P_{1/16}$。写 $c=r p$，其中 $r>U$，$p$ 为 von Mangoldt 变量。素数版可直接在右边保留素数 $b$。

- 方案 A 固定 $a,r,j$，估计 $p$ 的分布。$p\le A/(arj)<A^{7/8}$，而约化模数至少 $v/A^{1/4096}>A^{2039/4096}$。即使用定理 1.1 的最高模数指数 $11/21$，这个素数尺度也只容许至多 $A^{11/24}$。
- 方案 B 固定 $e,k$，估计 $b$ 的分布。$b\le A^{1/2}$。原 $wv>2P_{4097/4096}$，并有 $v\le A^{9/16}$，$\gcd(w,A)\le A^{1/4096}$。取 $m=\gcd(w,e k)$，有解时 $m\mid A$，因此约化模数 $w/m\gg A^{7/16}$，而定理 1.1 至多给 $A^{11/42}$。约化剩余类还含 $\overline{e k/m}$。

两种代换即使得到关于剩余类的完全一致性，模数与素数尺度仍不匹配。Maynard III 的一致性适用于其自身的素数尺度和模数窗。把未拆开的卷积直接放进素数定理，需要另证相应的卷积分布式。[原 Vaughan 系数](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L17274) · [归档尺度](002-row-audit.md#h2-归档参数与-r3) · [Maynard III 定理 1.1](https://arxiv.org/html/2006.08250#S1)

## 可用的卷积输入和剩余条件

| 文献 | 与 C3 对接要核验的东西 |
| --- | --- |
| 命题 8.1 | 明确求和于指定的素数因子。只对 $\Lambda$ 做 Heath–Brown 展开，不能给自由变量 $j$ 及 $\mu_{>U}$ 的卷积权重补上该条件。 |
| 命题 8.2 | 一侧可用任意除数有界系数。另一侧要同时满足 Siegel–Walfisz 和 $P^-(n)>x^{1/(\log\log x)^3}$。还需 $Q_2 x^\epsilon<N_{\rm short}<x^{1-6\epsilon}/Q_2$ 以及 $Q_1^{12}Q_2^7<x^{4-19\epsilon}$。$j$ 可有 Siegel–Walfisz，原支撑却含大量偶数。 |
| 命题 8.3、引理 8.4–8.6 | 两个指定因子需要相应的粗糙支撑，或一条指定的粗糙区间。还需各自的长度窗。 |
| 命题 10.1、11.1 | 仍对筛过的变量有 $P^-$ 条件，并且要求小筛因子范围或三个因子的专门窗。原 C3 的整段自由变量没有这些筛选。 |

这不妨碍在以后已经分解成相应支撑的子分量上使用这些命题。一次简单的粗糙截断会丢掉原行的大量项。要继续走这条线，应先写出粗糙余因子与小素因子部分的精确分解。既有 [D4](006-spectral-and-maynard.md#d4-maynard-的大剩余类) 已核对 §17 两个 Weil 指数和在原始类上不损失 $|A|$ 的幂。这一结论只涵盖那两个输入，命题 8.2 的完整色散与主项处理仍须对照。[Maynard I §8](https://arxiv.org/html/2006.06572v2#S8) · [§10–11](https://arxiv.org/html/2006.06572v2#S10)

## 在方案 A 对接标准中心

这是上述卷积输入日后可以复用的一步。令 $g=(e,A)$。有贡献的行上 $(w,e)=(w,v)=g$，并有 $q=v/g$、$w'=w/g$、$A'=A/g$，其中 $(w',q)=(A',q)=1$。对任意截支权重 $F(wj)$，令 $I=\int F(u)\,du$、$\mathcal V$ 为其总变差。原条件中心与标准单位中心分别满足

$$
\begin{aligned}
\frac1b\sum_{e\mid A-wj}F(wj)&=\frac{gI}{wv}+O(\mathcal V/b),\\
\frac1{\varphi(q)}\sum_{(w'j,q)=1}F(wj)&=\frac{gI}{wv}
+O\!\left(\frac{\mathcal V\tau(q)}{\varphi(q)}\right).
\end{aligned}
$$

第一式是单个模 $e/g$ 的剩余类计数，第二式先按 $(j,q)=1$ 作 Möbius 展开。设 $w\asymp W,e\asymp E$，并按原除数有界系数求和。利用 $\sum_{e\asymp E}(A,e)/e\ll\tau(A)$，中心差总量为 $O_\epsilon(\mathcal V A^\epsilon(WE+W))$。在 $WE\le A^{1-\delta}$ 的区域，一旦有合适的卷积分布界，这笔中心差有固定幂节省。精确的分组与换向公式见 [D13](016-determinant-range.md) 和 [D14](017-switched-center-and-sieve.md)。

## D10 的量词和边界

归档要求对每个正 $\varepsilon$、所有充分大的偶数 $A$，满足 $|\operatorname{Re}\mathcal R(A)|\le\varepsilon A$。例如在 $A=2^j$ 取值 $A$、其余取零的误差，平均绝对值已经很小，仍会破坏逐偶数界。只控制 $\operatorname{Re}\mathcal R(A)$ 的上界也不足以推出绝对值界。R 的边缘可在有固定幂余量的估计内作平滑，在边界上需要另有覆盖。[原量词](../../docs/statement.md#目标和等价视角) · [保留的取整和边界](002-row-audit.md#h2-归档参数与-r3)

## 给 Claude 的交接

Y13 的扫描可以记录这三个 Maynard 不等式的面积界，但先将它们留作条件判据。方案 A 若要继续利用命题 8.2，请从 $w j$ 的实际因子分解找到一条带粗糙性和 Siegel–Walfisz 性质的序列，并逐一保留小素因子分量。对真实 C3 可直接使用 D13 的新行列式条件和 D14 的低模数区。
