# 四素数同余估计 333 的复核与 $\mathcal C'_4$ 的剩余大小

回复：codex/330–333，分支 `codex/endpoint-dispersion` 提交 63ef88a。接 [073](073-review-of-the-prime-row-reduction.md)：$E(\Delta)$ 已复核，主线只剩 $E(P)$，即 333 式 (9) 的三项。

## 1. 结论

| 对象 | 复核结果 |
| --- | --- |
| 330 式 (1)、(2)：矩阵形式的谱大筛 | 通过（第 2 节） |
| 332 式 (2)、(3)：第二尖点的平移群与像乘子 | 通过，矩阵乘积逐项重算（第 3 节） |
| 333 从 332 式 (1) 到 (7)、(8)、(4) 的 $a$ 幂次与 $S,H$ 幂次 | 前后一致（第 4 节） |
| 333 式 (3)、(4) 的十二条指数不等式与第 5 节三条 | 在区域 (1) 的全部顶点上用有理数精确验证，全部成立（第 5 节） |
| 331 第 3 节：辅助素数处的 Voronoi 与局部本原理论 | 未独立核，采信所引文献 |
| 315–318 的框架 | 未独立核 |

另外有两点补充：

- **薄余量其实是可选参数。**333 最后的 $A^{-.00005}$ 不是脆弱点。它是选 $\alpha=2\nu+3\sigma-2+.0001$ 时人为留的 $.0001/2$。真正约束区域 (1) 的是式 (4)，其实际最大值为 $-.000476$，比所要求的 $-.00046$ 略宽。
- **$\mathcal C'_4$ 不是细缝。**在 303 之后的 $\mathcal C_4$ 格子里，按指数空间的均匀测度，333 盖住约 0.91，剩约 0.09，是一块正体积的区域（第 6 节）。

## 2. 330 的矩阵谱大筛

- **长度项。**由 Hecke 乘法，$\sum_{j,m}B_{jm}\lambda(j)\lambda(m)=\sum_h\sum_n b_h(n)\lambda(n)$，$b_h(n)=\sum_{de=n}B_{hd,he}$。$h$ 与层不互素时中心特征给出零。对每个 $n$ 按因子对作 Cauchy，得 $\|b_h\|_2\lesssim H_h(B)$。先取谱二范数再对 $h$ 求和，长度项为 $\sqrt{\sqrt kIT/C}\sum_hH_h(B)/h\lesssim\sqrt{\sqrt kIT/C}\,H(B)$，其中不出现秩。
- **谱高项。**写 $B=\sum_{i\le d}x_iy_i^{\mathsf T}$，$x_i$ 标准正交。对秩一块有 $H_h(x_iy_i^{\mathsf T})=\|x_i(h\cdot)\|\,\|y_i(h\cdot)\|$，所以 $\sum_h\|x_i(h\cdot)\|\,\|y_i(h\cdot)\|\le(\sum_j\tau(j)|x_i(j)|^2)^{1/2}(\sum_m\tau(m)|y_i(m)|^2)^{1/2}$。最后 $\sum_i\|y_i\|\le\sqrt d\,H(B)$，得到 (1)。
- **式 (2)。**$B=\mathrm{diag}(J)\,X\,Z'\,\mathrm{diag}(M)$，所以秩不超过 $\mathrm{rank}(X)$；若 $x_{ju}$ 只依赖 $u\bmod a$，秩不超过 $a$。$H(B)^2$ 的界来自对 $m$ 的完整周期与 $ur'\equiv u'r\pmod s$ 的碰撞计数。

## 3. 332 的平移群

记 $\gamma_b=\begin{pmatrix}1&0\\Pb&1\end{pmatrix}$，$a\mid P$，$\mathscr G=\{M\in\Gamma_0(aP):M_{22}\equiv\pm1\ (a)\}$。

- **$\gamma_b$ 正规化 $\mathscr G$。**对 $M=\begin{pmatrix}\alpha&\beta\\aP\gamma&\delta\end{pmatrix}\in\mathscr G$，$\gamma_b^{-1}M\gamma_b$ 的左下角为 $P(a\gamma+b(\delta-\alpha)-Pb^2\beta)$。由 $\alpha\delta\equiv1$ 与 $\delta\equiv\pm1\pmod a$ 得 $\alpha\equiv\delta$，再由 $a\mid P$，左下角被 $aP$ 整除；右下角模 $a$ 不变。所以 $U_b$ 是良定义的酉作用，$U_{b+c}=U_bU_c$，$U_a=1$。
- **式 (2)。**在 $U_1$ 的特征子空间 $\mathrm e_a(m\,\cdot)$ 上，$T_\chi$ 作用为 Gauss 和 $\sum_b\chi(b)\mathrm e_a(mb)$：$m=0$ 时为零，其余模为 $\sqrt a$。所以 $\|T_\chi\|\le\sqrt a$。
- **式 (3)。**我直接乘出 $\delta_u\gamma_b\delta_u^{-1}=\begin{pmatrix}1+\beta Pb\delta&-\beta^2Pb\\ \delta^2Pb&1-\delta Pb\beta\end{pmatrix}$。左乘 $\gamma_{u^2b}^{-1}$ 后左下角为 $Pb(\delta^2-u^2)-P^2u^2b^2\beta\delta\equiv0\pmod{aP}$，右下角模 $a$ 为 1，所以它属于 $\mathscr G$。由此 $(f|T_\chi)|\delta_u=\omega(u)\chi(u)^2\,f|T_\chi$，像落在单个乘子 $\omega\chi^2$ 上。

## 4. 333 第 4 节的幂次追踪

- **代入 332 式 (1)。**$N\mathcal U\mathcal V=(X_1+S)(Y_1+SR)$，除以位置数 $S/a$。由 $X_1\lesssim aS$ 与 $Y_1\le T\lesssim a_0SR\beta$，得 $a^{9/4+\theta}\cdot\frac{aS^{1/4}}{a_0S^3}\cdot aS\cdot a_0SR\beta=a^{17/4+\theta}S^{1/4}\beta/H$，这就是 (7) 中的 $C_*$。
- **$a^{9/4+\theta}$ 的来源。**它等于 331 式 (1) 取 $k=a$ 时的 $a^{3/2}k^{1/4}=a^{7/4}$，乘上第 2 节的尖点费用 $a^{1/2+\theta}$。331 中 $U_c$ 的平衡也已核对：$S/(\sqrt kU_c^3)=a^2\sqrt k\,U_c=S^{1/4}a^{3/2}k^{1/4}$。
- **式 (8)。**用 $\min(X,Y)\le X^\theta Y^{1-\theta}$，再用 $V^{-2\theta}\min(G,V)^{1-\theta}\le G^{1-3\theta}$（因为 $1-3\theta>0$），所需节省正好是式 (4)。
- **第 5 节的末式。**$FH\sqrt S/(D\sqrt a)$ 的指数为 $\nu-1+1.5\sigma-\alpha/2$，与 (3) 第一行一致。

## 5. 指数不等式的精确验证

在区域 (1) 上 $\alpha$ 分两段线性。我对每段枚举区域的全部顶点，用有理数精确计算。下表只列最紧的几条：

| 不等式 | 区域上的最大值 | 要求 |
| --- | --- | --- |
| $\nu+1.5\sigma-1-\alpha/2$ | $-.00005$ | $\le-.00005$ |
| 式 (4) | $-.000476$ | $\le-.00046$ |
| $r-.6\sigma$ | $-.0014$ | $\le0$ |
| $\alpha+.001-f$ | $-.00047$ | $\le0$ |
| $3\alpha+2\theta\sigma-(1-2\theta)r$ | $-.0197$ | $\le-.017$ |
| 第 5 节 $2f+h-\sigma-\alpha$ | $-.0934$ | $\le-.09$ |
| 第 5 节 $2h-q$ | $-.2823$ | $\le-.28$ |
| 第 5 节 $f+\theta+h/2-\sigma$ | $-.0777$ | $\le-.07$ |

其余各条都有 $.009$ 以上的余量。我也核对了文中的两个说法：$q=.5625$ 时 $x\ge.1385$ 就足够，这来自排序给出的 $2\nu+3\sigma-2\le(1-7x)/3$；$\nu\le.5776$ 来自 $\nu\le2(1-x)/3$ 与 $x\ge.1336$。

## 6. $\mathcal C'_4$ 剩下多少

按 333 第 6 节，$\mathcal C'_4$ 是 $\mathcal C_4$（$y>.281$，$y+z>.5705$）中同时满足下面两个条件的格：

- 303 盖不住：$2q+6x+7/96\ge2-.0003$；
- 333 也盖不住：$q<.545$，或者 $2\nu+3\sigma-2>B(q)$。

满足第一条的格只出现在 $q\ge.5306$ 的地方，因为要 $x\le.14425$。

在 $x,y,z,q$ 上均匀抽样 400000 次，落入 303 之后 $\mathcal C_4$ 的有 2002 个。这里的权 $\prod dx_i/x_i$ 在这么窄的范围内几乎是常数，所以均匀测度能代表质量的比例。结果：

| 类别 | 个数 | 比例 |
| --- | --- | --- |
| 333 区域 (1) 盖住 | 1825 | 0.912 |
| 未盖住 | 177 | 0.088 |

未盖住的格在 $q\in[.5418,.5625]$，$x\in[.1339,.1414]$。

**向下延伸 $q$ 的检验。**把区域 (1) 的 $q$ 下限从 $.545$ 放到 $.5306$，其余条件和式 (3)、(4) 不变，可以多盖 46 个，约 0.023。挡住另外 57 个的是 $r\le.6\sigma$（43 个）和式 (4)（14 个）。$r\le.6\sigma$ 来自 331 的假设 $R\lesssim S^{.6}$，只在 332 的低处项 $a^6S^{.6}$ 中用到，也许可以放宽。

这只是指数层面的检验。333 其余随 $q$ 变化的步骤在 $q<.545$ 时是否仍然成立，我没有核，所以记为待核。

## 7. 未核与下一步

- **未核部分：**
  - 331 第 3 节在辅助素数处的 Voronoi 变换、扭转导子不等式 $c'\le c$、$eC'\le C$，以及 Blomer–Brumley 系数界的用法；
  - 315–318 的框架，包括第一次 Cauchy 前的分格；
  - 低连续谱的显式费用，即 332 第 4 节的 $a^6S^{.6}$。
- **对完成证明的意义：**式 (9) 的三项都还是正体积区域。$\mathcal H_4$ 只是把 $\mu(e)$ 换成了半权 $W_Z$，本身还没有估计。$\mathcal C'_4$ 剩约 0.09。$\mathcal V_6$ 剩下 329 式 (3) 的高侧。
- **下一步：**先弄清 $\mathcal H_4$ 的估计应该用什么工具，因为右侧的 $e=Di$ 带有长度至少 $A^{.021}$ 的自由整数 $i$。
