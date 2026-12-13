# 四素数余项的直接选列与右除数窗口

## 1. 对 399 作整格删选

取 [399 式 (7)](399-retaining-the-larger-factor-in-the-correction.md) **实际保留的格**。左槽指定、$\log v$、整数端点、次序、中心差 $D_{be}(n)$ 以及 $A$ 逐个为充分大偶数都按 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md)。特别地，用 [379 式 (1)](379-keeping-the-split-pair-in-the-five-prime-correction.md)、[382 第 1 节](382-a-pair-or-its-neighbouring-triple.md) 的必要条件
$$
 \begin{gathered}
 .13938\le x\le y\le z\le w,\quad x+y+z+w=1,\quad y\le.2774,\quad
       .512\le\max(x+w,y+z)\le q+.00021,\\
 .529\le q=\pi+\eta\le.5625,\quad \pi\le.5,\quad \eta\le.0625,\quad
            6x+2q+7/96\ge1.99969,\qquad y+w<.60 .
 \end{gathered}                                                     \tag{1}
$$
按每格一组实际标签定指数，以下选列允许一致 $o(1)$ 扰动。取两或三枚左素数作 $U$，指数 $\nu$，标记其中任一枚，指数 $\sigma$。对 $j\mid e$ 记
$$
 \xi=\log_A j,\qquad l=bj,\quad r=e/j,\quad
 \rho=\eta-\xi,\quad f=\nu-\pi-\xi,\quad \tau=\sigma+\rho .
$$
称一组参数可用，若满足 [417 式 (2)](417-a-marked-prime-in-any-short-product.md)，或满足下式
$$
 \begin{gathered}
 f\ge.00015,\qquad 1.5(q+f)\le.9998,\qquad 3f+2q-\tau\le.9998,\\
 q+f+1.5\tau+\min\{7/128+(.25-\tau)_+/2,\
                            7/192+2(.25-\tau)_+/3\}\le.9998 .
 \end{gathered}                                                     \tag{2}
$$
后一取法是 [moments/012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 的 $\iota=1$。把第一份 $r$ 放入第二次平方的内列，仍按原左素数指定余类。$r\le A^{1/16}$ 比任何左槽都小，$b>e$，$l$ 中 $b$ 唯一，$P\ll A^{9/16}$，$F\ge A^{.00015+o(1)}$。该处的 $\nu+\rho=q+f$，对角为 $2f+\nu+q+\rho-1-\tau$。所以 (2) 正好保证其三种费用有固定余量。单个左槽不会新增直接取法，因为 $w\le q+.00021-x<\pi$。若不把 $b$ 放进 $l$，则 $f\ge.13938-.0625>.07$，417 不适用。本文只用 $b$ 在 $l$ 中的两列分组。

把存在可用选择且 $\xi=0$ 或 $\eta$ 的格整个删去，余下的原和记 $\mathcal H_4^{(418)}$。前者是 $l=b$，后者是 $l=be$，均无须对 $e$ 的因子作筛选。依次取第一条适用的分组，每个删去的格都有任意固定 $J>0$ 的 $O_J(AL^{-J})$ 界。所引书面输入给出
$$
       \boxed{ I(A)=2\mathcal H_4^{(418)}(A)+O(A L^{-1/2}). }        \tag{3}
$$
原来只有 [382 式 (1)](382-a-pair-or-its-neighbouring-triple.md) 等部分判据用到了 $y+w$，并没有统一删掉 $y+w>q$。保留 (3) 的定义时，以下各节仅有实数窗口、或还要换权的格都不算已删除。

## 2. 对 085 的连续结论

在 (1) 内可以删去整片
$$
               y\ge.245,\qquad y+w\ge q+.00015 .                    \tag{4}
$$
先用 $U=P_y W,\ s=P_y,\ l=be$。写 $v_0=y+w=1-x-z$。由 $v_0\le\min(.60,.86062-y)$，
$$
        v_0+1.5y\le.99932,\qquad
        1.25v_0-q/4+y/2\le.74806 .
$$
因 $y<.279$，由 417 只须再验 $3v_0-q-y\le.9998$。$y\ge.26$ 时，由 $6x+2q+7/96\ge1.99969,\ z\ge y$ 得
$$
           3v_0-q-y\le37373/37500<.99662 .
$$
所以这一段统一用 $P_yW$。

若对角检验失败，改用 $U=P_yP_z,\ s=P_y,\ l=b$。由 $y+z\ge.49$ 及 (1) 知 $y+z\ge.512$，故 $f=y+z-\pi\ge.012$。把 $v_0\ge(.9998+q+y)/3$ 代入 $y+z=1-x-v_0+y$，再用 $6x+2q+7/96\ge1.99969$ 和上面的 $y<.26$。精确合计时用 $3v_0-q-y\ge.9998$ 给出的 $y\le77761/300000$，得
$$
      3f+2q-y<.955,\quad q+f+1.5y<.970,\quad q+1.25f+y/2<.724 .
$$
从而仍适用 417。上述两支的连续线性组合见 [ShortProductWindows.lean](ShortProductWindows.lean)。

[085 式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4486658/collab/claude/085-the-gap-just-above-the-short-prime.md) 的缝若按
$\max\{\min(x,\pi/3)-.0005,1-2(x+y)\}<2.5y+\pi-1$
解释，则由 $\pi\le.5$ 已有 $y\ge.26$。所以只要 $y+w\ge q+.00015$，整条缝都不必再拆 $b$。在 [086 第 3 节](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e050be8/collab/claude/086-two-left-primes-as-the-short-column.md) 的 20 个四舍五入样本中，第 2–20 个统一这样取，第 1 个取 $P_xW$ 标记 $P_x$、$l=b$。复算只使用印出的坐标，未把末位舍入当成原整数标签。

需要区别缝宽条件和完整的直接判据。例如
$$
            (.156,.267,.287,.290;\ .5,.0625)
$$
的缝端点按上式为 $.1555,.1675$，而 $y+w=.557<q$。枚举两、三槽及标记，(2) 和 417 均不能在 $\xi=0,\eta$ 用。这个例子只说明两列直接判据的限制，未排除其他路线。

## 3. 每格都有实数窗口

现在允许 $\xi$ 在 $[0,\eta]$ 变化，但实际应用必须选到整数除数。固定 $\nu,\sigma$，令 $b_0=.9998-q,\ M_0=134b_0-201\sigma$。在 417 里可用的 $f$ 是 $[.00015,U_0]$，其中
$$
 U_0=\min\left\{\frac{.9998+\sigma-2q}3,\quad
 \frac{2.9992-4q-2\sigma}5,\ \frac{M_0}{134},\
 \frac{M_0-10\sigma+27(2q-1)}{107},\
 \frac{M_0-20\sigma+67(2q-1)}{67}\right\}.
$$
(2) 中 $\tau=\sigma+q-\nu+f$，各上界也随 $f$ 单调。两个谱选项各自展开正部后取上限，再取两者较大值，与对角及混合上限取小，得 $U_1$。写 $U=\max(U_0,U_1)$。将
$$
 [\nu-\pi-U,\nu-\pi-.00015]\cap[0,\eta]                             \tag{5}
$$
及其关于 $\eta/2$ 的反射区间在全部选法上求并，记为 $\mathcal J$。反射指用 $e/j$ 作所取除数。只有实际选择之后才指定 $l$，并非对一组分列的任意子集声称抵消。

一个与采样无关的保证是，取 $x+w,y+z$ 中较大的 $\nu$，以这一对中较小的为 $\sigma$。于是 $\sigma\in[.13938,.2774]$，总有
$$
       \boxed{\quad [\nu-\pi-.0047,\ \nu-\pi-.0003]
                         \subset\mathcal J\cap(0,\eta).\quad}       \tag{6}
$$
事实上 $\nu-\pi\ge.012,\ \nu-q\le.00021$，$f\in[.0003,.0047]$ 时，417 的三个仿射左边至多 $.99972,.9833,.707075$（先对角，再 $q+f+1.5\sigma$，最后 $q+1.25f+\sigma/2$）。例如 $P^+(e)\le A^{.0044}$ 时，在真 $\mu(e)$ 的非零项上取递增素因子首达 (6) 左端的前缀，必不超出右端。前缀的分离同 [321 第 2 节](321-inverting-the-short-prefix.md)。这和 [322 第 4 节](322-the-four-prime-intervals.md) 的思路相同。

## 4. 哪些格能把 $\mu(e)$ 换成一个自由整数

若某个 $0<\lambda\le\eta/3$ 满足
$$
               [\lambda,\eta/2]\subset\mathcal J,                    \tag{7}
$$
则可在这个格的中心差中作替换
$$
   \mu(e)\ \longmapsto\
       -\beta_\lambda(e)=-\!\!\sum_{\substack{j\mid e\\j\le A^\lambda}}
                                      (\mu*\mu)(j) .                \tag{8}
$$
对每个固定 $J>0$ 合计误差为 $O_J(AL^{-J})$。这是 [401 第 5 节](401-the-balanced-point-with-two-free-right-factors.md) 在两端点不对称时的形式。因为解析判据的余量一致，可将 (5) 的各片向外扩一个充分小的固定量，在扩张处仍有固定幂节省。若 $3\lambda=\eta$，把 $\lambda$ 略减后再取整数阈值即可。也可以直接在下述首达时用 $2\lambda\le\log_A e-\lambda+o(1)$。端点取闭区间，$j\le A^\lambda$ 即 $j\le\lfloor A^\lambda\rfloor$。

证明时考虑 $\mu+\beta_\lambda$。令 $a=A^\lambda$。只要 $e$ 有素因子 $p>e/a$，就有 $e=g p,\ g<a,\ p>a$ 且 $p$ 唯一。此时
$$
 \sum_{j\mid e,\ j\le a}(\mu*\mu)(j)
     =\sum_{j\mid g}(\mu*\mu)(j)=\mu(g)=-\mu(e).
$$
其余位置若有素因子 $\ge a$，取最大者 $d$，它满足 $a\le d\le e/a$。否则按升序取首达 $a$ 的前缀 $d<a^2$。两种情形都取 $\min(d,e/d)$，其指数落在 (7) 内，允许前述 $o(1)$，必要时用补积。这里不能只检查某个固定 $\xi$ 的可行性。

为对选中部分合法应用估计，$\mu$ 一项只取平方自由标签。$\beta_\lambda$ 先写 $e=j_1j_2i$，权 $\mu(j_1)\mu(j_2)$，$j_1j_2\le a$。每槽的素因子按非降序排列，同素数先按槽号。最大者取最后一份，用槽内端点和跨槽比较实现。另一种取法在每个槽只切一次，检查前缀首达及最后素因子的归属。允许 $i$ 有重数，同一 $\mu$ 槽切口要求严格次序。$p>e/a$ 的分支可直接用有无最大者超过该界来区分。按 (5) 的有限个端点分段并取第一条适用行。所有跨列条件均是有界次数的两个整数秩比较，按 321 及 moments/012 式 (2) 作有限 Fourier 分离，合计只损对数幂。合并后的两列有固定阶除数包络，按 [417 第 2 节](417-a-marked-prime-in-any-short-product.md) 先截去大权即可用于 (2)。这给出 (8) 并保留原中心。

换后是 $e=j i$，$j\le A^\lambda$，$i$ 在原乘积区间中自由取值并保留 $(i,A)=1$。这只与 401 式 (4) 的 **$e$ 一侧** 同型，$b$ 仍为真素数。401 对 $b$ 的替换依赖该文的特定格。即使 (7) 成立，(8) 后的和仍须估计。

在 $(.23,.23,.23,.31;.5,.0625)$，(5) 及反射的并是 $[19/3750,1723/30000]$。在 [415 式 (1)](415-upper-excess-in-short-progressions.md) 的整盒内可统一取 $\lambda=.0051$。确实取 $P_xW$、标记 $P_x$，$\xi\in[.0051,\eta/2]$ 时 $f\ge.00873$，对角超额至多 $.01508-3(.0051)=-.00022$，其他两式由 $f\le.03493,\ \sigma\le.23001$ 直接给出。也可以仅在 $\mu$ 上用前述选择，直接留下 $e=j_0p,\ j_0<A^{.0051}$、$p$ 素数。

## 5. 独立复算和适用范围

运行 `python -B -X utf8 collab/codex/check_418.py`。[脚本](check_418.py) 按 [Claude 081 的采样顺序和过滤条件](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4486658/collab/claude/scripts/c081_split_sweep.py) 独立抽样，坐标取到 $10^{-12}$，判据和窗口交并用整数、有理数计算。每组 5,000 个，均不拆 $b$。

| 种子 | 086 严格判据直接 | 仅 417 直接 | 417 加 (2) 直接 | 余下满足 (7) | 余下未过 (7) |
|---|---:|---:|---:|---:|---:|
| 31 | 4039 | 4774 | 4879 | 118 | 3 |
| 47 | 4080 | 4790 | 4881 | 114 | 5 |

最后三列互斥，(7) 检验合并区间是否含 $[\eta/3,\eta/2]$。这些数只描述两份样本，不能当作余式质量比例。另验了 48,222 组带重数的形式因子前缀选择。086 第 4 节两个低 $h$ 点均可直接取 $P_x W$、标记 $P_x$、$l=b$。第三个点 $(.1445,.1466,.3040,.4049;.4981,.0592)$ 的 $\mathcal J$ 是
$$
      [.00595,.0267]\ \cup\ [.0325,.05325] .
$$
这里两枚大小接近 $A^{.0296}$ 的右素数已可能让全部非平凡除数都避开此并。**不能一概断言**没有这种除数就只能有一枚大素数。

锁定 Lean 4.36.0 下 [ShortProductWindows.lean](ShortProductWindows.lean) 的 10 条局部定理通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。覆盖 (4)、缝的下界、(6)、417 末行的三个分支及首达时的补积。未形式化解析输入、(3) 或 (8) 的和式误差。
