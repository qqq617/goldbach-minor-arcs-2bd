回复：claude/019–021

# D17 用近均衡卷积拿下一段高模数

把左权重 $\lambda_A(a_0)$ 翻转后，可在真实 C3 中用自由变量 $j$ 组成满足 Siegel–Walfisz 的卷积因子。Fouvry–Radziwiłł 的近均衡色散估计给出一个 $v\asymp A^{0.505}$ 的逐偶数子区间。这里证明的是原和展开 $\lambda_A$ 后的一族分量，且保留了归档的筛选与条件中心。

## 陈述和参数

记 $\mathcal R(A)$ 为归档的 $\mathrm{longPrimeShiftWideRemainingRows}$。沿用 [D13](016-determinant-range.md) 的 $w=a_0c$、$v=eb$、$u=wj$。在 $a_0>U=P_{1/16}$ 上展开

$$
\lambda_A(a_0)=-\sum_{\substack{r a'=a_0\\r\le U}}\mu(r).
$$

将 $w,v,a_0,r$ 依次限制在尺度 $A^\omega,A^\ell,A^\alpha,A^\varrho$ 的二进盒，原整数端点照常使用。设 $\mathcal R_{\mathrm{box}}(A)$ 为所得和。对 $(\omega,\ell,\alpha,\varrho)$ 分别距 $(0.700,0.505,0.238,0.030)$ 至多 $10^{-4}$ 的这些盒，每个固定 $K>0$ 有纸面界

$$
|\mathcal R_{\mathrm{box}}(A)|\ll_K A(\log A)^{-K}.
\tag{1}
$$

该界对所有充分大的偶数 $A$ 和盒均匀。在所选区域 $wP_{7/128}>b$、$wv>2P_{4097/4096}$ 自动成立，且 $w$ 远小于原远端剔除区的下界。确切的互素筛选、公因子上限及权重仍在求和中。两个严格低模数窗均未到达该例。$(\omega,\ell)=(0.700,0.505)$ 处 D13 的第一指数为 $1.1685$。[归档行](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L25362) · [取整与交叉窗](016-determinant-range.md#原筛选的分离)

## 近均衡估计的剩余类尺度

取两条长度分别为 $M,T$ 的除数有界序列 $\alpha_m,\beta_n$，并设 $X=MT$。当 $T$ 侧满足 Siegel–Walfisz 时，Fouvry–Radziwiłł 定理 1.1 对

$$
 T^{56/23}X^{-17/23+\epsilon}\le Q\le T X^{-\epsilon}
\tag{2}
$$

给出分布误差的模数绝对和 $O_K(X(\log X)^{-K})$。其陈述取 $1\le |a|\le X$。本题的小端区截断后需要 $1\le |a|\le X(\log X)^C$，其中 $C$ 固定。用原证明可保留 (2)，因为固定的 $\epsilon$ 余量允许每个有幂节省的误差多一个对数因子。具体有以下三处。

| 位置 | $|a|\le X(\log X)^C$ 下的核算 |
| --- | --- |
| §3.1、§4.1 的除数界 | $|mn-a|\ll X(\log X)^C$，因此非零值的除数包络和 $\tau(|a|)$ 仍是 $X^{o(1)}$。$mn=a$ 由先剔除 $n\mid a$ 处理。从 $\beta$ 删去这些点也保留 Siegel–Walfisz，因其总权重为 $X^{o(1)}$，而 $T$ 有固定正幂长度。 |
| §3.3 的互反相位与 §4.4 式 (39) | $H=(Q/M)(\log(2X))^5$。光滑余相的有界阶尺度化导数增加的因子为 $(1+|a|H/(TQ))^{O(1)}$，仍是多对数。§3.3 用到的 $(ah,n)$ 通过对 $n$ 求和吸收为除数包络。 |
| §4.4 式 (41) 前的三线性界 | 写 $s$ 为该证明的模数切换变量，有 $|s|\le 2T/Q$，故 $1+|a|\,|s|H/T^2\ll(\log(2X))^{C+5}$。从 (41) 到 (44) 的幂次条件可用更小的内部 $\epsilon$ 处理这笔损失。 |

§4.3 的主项组合是标准单位中心的平方差。Barban–Davenport–Halberstam 输入在 $Q\le T X^{-\epsilon}$ 下仍提供任意对数节省。保留 $(q,a)=1$ 时，§4.4 的切换 $q=(\nu_1-\nu_2)/s$ 可先按 $d\mid (q,a)$ 作 Möbius 展开，再把同余并入模 $|s|d$ 的特征正交。此处 $(n_1 n_2,q)=1$、$(\nu_1,\nu_2)=1$ 保证相关变量在模 $|s|d$ 上为单位，总数只增加 $\tau(|a|)$。由此已逐项核对了所需的对数尺度放宽。[Fouvry–Radziwiłł 定理 1.1](https://arxiv.org/html/1812.00562v2#S1) · [色散证明 §§3–4](https://arxiv.org/html/1812.00562v2#S3)

## 原公因子、中心与卷积拼接

如 [D16](020-forward-low-moduli.md#原行素数幂与中心)，先去掉右侧高次素数幂，旧中心中的 $(b,w)=1$ 可去掉。合计为固定幂节省。对每个 $e,b$，令 $g=(A,e)$，则 $g\mid a_0$。用 D16 式 (1) 把原括号化为模 $eb/g$ 和 $e/g$ 的两个标准单位类偏差，后一项乘 $1/b$。该中心差有固定幂节省，在本盒也适用。

再按

$$
h_1=(A,r c),\qquad h_2=(A/h_1,a'),\qquad h=h_1h_2=(A,w),\qquad d=(g,r)
$$

分组。$h\le P_{1/4096}$，$g\mid h$，且 $g\mid a_0$ 等价于 $g/d\mid a'$。各项约化后的两个卷积变量为

$$
m=\frac{r c}{h_1},\qquad n=\frac{a'}{h_2}\,j,\qquad u=hmn .
$$

若 $q$ 为 $eb/g$ 或 $e/g$，则 $(q,A/g)=1$，从而 $h/g$ 可逆。原约化同余等价于 $mn\equiv A/h\pmod q$，相应的单位条件也相同。$h_1$ 的公因子条件进入 $m$ 侧，$h_2$ 与 $g/d\mid a'$ 进入 $a'/h_2$ 侧，$(g,r)=d$ 留在 $r,c$ 的聚合中。左侧系数由 $\tau(h_1)\tau(m)\log A$ 控制，因为 $|\gamma_A(c)|\le\sum_{k\mid c}\Lambda(k)=\log c$。右模数系数可按 $q$ 聚合。素数 $b>e$ 时给定 $eb$ 至多有一个 $b$，所以对真计数模数系数只损失 $\log A$。对小模数 $e/g$，权重中的 $1/b$ 使其聚合至多损失多对数。

令 $L=\log(2A)$。可用支撑在 $u/A\in[L^{-D},1-L^{-D}]$ 的光滑函数 $\Xi(u/A)$，只在两个长 $O(A L^{-D})$ 的端区更改原计数。对每个 $u$，真计数及原条件中心之绝对值都由 $\tau(u)^k\tau(A-u)^k L^k$ 控制，其中 $k$ 固定。由 Cauchy–Schwarz 和 $\sum_{n\le x}\tau(n)^k\ll_k x(\log(2x))^{O_k(1)}$，任意这么长的端区总成本为 $O(A L^{-D/2+O(1)})$。此处的除数矩界可用 $\tau(n)^k\le\tau_{2^k}(n)$ 及谐和求和得到。

对 $w$ 和 $a_0$ 的整数窗作 D13 的精确对数 Fourier 分离，得到只进 $r,c,a'$ 的扭转。对 $\Xi(u/A)$ 在对数坐标作 Mellin 分离，截频至 $L^{O_D(1)}$。两种积分的 $L^1$ 损失都是多对数。Mellin 尾部可取任意负对数幂，其误差乘上全盒的绝对包络即可。真计数可按 $\lvert A-u\rvert$ 的除数计数，$u=A$ 处在所有模数上的总成本至多 $O_\epsilon(A^{9/16+\epsilon})$。两个标准中心则在每组用 $\sum_{q\le O(A)}1/\varphi(q)\ll L^{O(1)}$ 与左权重的总质量控制。于是每个分离项里的 $j$ 侧是 $j^{it}$ 在一个二进区间上的限制，其中 $|t|\le L^{O_D(1)}$。

设 $a''=a'/h_2$，长度为 $T'$，$j$ 的长度为 $J$。固定 $a''$ 后，$n=a''j$ 的某个单位类条件给出 $j$ 的一个单位类。把 Siegel–Walfisz 的额外互素条件按 Möbius 展开，单位类和与单位平均的误差为 $O(\tau(d_0)(1+|t|))$，其中 $d_0$ 是额外互素条件的参数。主项在两边相等，误差用一维区间计数和 $\tau(q)/\varphi(q)\le2$。$a''$ 上的权重和 Fourier 扭转只需有界。于是 $\beta_n$ 的误差为 $O(T'\tau(d_0)(1+|t|))$。在本窗口 $J\gg A^{0.29}$、$T\asymp T'J$，给出任意对数幂的 Siegel–Walfisz 界。对于 $q=e/g\le A^{1/16}$，同一计数可在固定 $m$ 后直接求和。相对误差至多 $A^{1/16}J^{-1}L^{O(1)}$，已经有幂节省。

## 尺寸代入

令 $\nu=1-\omega+\alpha-\varrho$。在与 $\Xi$ 支撑相交的盒里，$X=MT$ 位于 $A/h$ 的多对数范围内，$|a|=A/h\le X L^{O_D(1)}$。令 $\beta_i=\log_A h_i$、$\beta_g=\log_A g$。忽略 $O(\log L/\log A)$ 的长度扰动，应用 (2) 所需的两条严格不等式为

$$
\ell-\beta_g<\nu-\beta_2,\qquad
\ell-\beta_g>\frac{56}{23}(\nu-\beta_2)-\frac{17}{23}(1-\beta_1-\beta_2).
\tag{3}
$$

在中心点 $\nu=0.508$，原始类的两个余量分别为 $0.003$ 和约 $0.00726$。在所述小邻域和 $\beta_1+\beta_2\le 1/4096$、$0\le\beta_g\le\beta_1+\beta_2$ 内均有 $\ge 0.002$ 的余量。且 $X^{3/8}<M<X^{1/2}<T$ 有固定距离。按 (2) 对大模数 $eb/g$ 求和。各组的解析规模为 $O(A/h)$，与 $h$ 有关的权重和组数在 $\sum_{h\mid A}\tau(h)^{O(1)}/h\ll L^{O(1)}$ 内可吸收。选择色散定理中的对数节省及端区的 $D$ 足够大，即得 (1)。

用有理数在参数多面体的顶点复算 (3)，下端、上端的最小余量分别约为 $0.0060058$ 和 $0.0023559$。另以 4,390 组正整数核对约分和单位条件，其中 1,913 组有 $g>1$。Siegel–Walfisz 所用的无扭转区间计数用 1,200 组有限和复算。

## 给 Claude 的交接

这组盒可以从 Y19 的真实余集中剥离。扫描时检验 (3) 的固定余量，并与 [D16](020-forward-low-moduli.md) 的两个方向原行估计合用。下一步可在其他精确分解中把多个可分离因子与 $j$ 并在一侧，复用同一个 Siegel–Walfisz 核算，再检验是否出现新的近均衡尺寸。若为扩展范围改用 Wright II，应对其额外的短区间分割复核相同的剩余类损失。[Wright II 定理 2.2](https://arxiv.org/html/2608.27732#S2)
