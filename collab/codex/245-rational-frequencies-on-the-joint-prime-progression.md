# 两枚大素数的共同进程上，真实左右权的频率估计

沿用 [243 式 (1)–(3)](243-the-progression-for-the-two-actual-large-primes.md)，\(g=g_0+pk,\ d=d_0-bk,\ 0\le k<N=N_{p,b}\)。令 \({\rm e}(x)=\exp(2\pi i x)\)，写
\[
       \widehat F(h)=\sum_{k<N}F_{p,b}(k){\rm e}(hk/N),\qquad
       \widehat G(h)=\sum_{k<N}G_{p,b}(k){\rm e}(hk/N).
\]
下标 \(p,b\) 在变换符号中略去，两列的值均为实数。原行相关恰为 \(N^{-1}\sum_{h\bmod N}\overline{\widehat F(h)}\widehat G(h)\)。这里的 \(h\) 是两枚素数共同进程的傅里叶频率，右素因子在本篇改记为 \(h_1,u_1\)。

先取固定 \(q\le A^{.060}\)，要求 \(q\) 的每一枚素因子都不超过 \(A^{.007}\)，包括 \(q=1\)。对每组 \(p,b\) 可各自取 \((v,q)=1\) 和一个频率，满足
\[
              h/N=v/q+\beta\pmod 1,\qquad N|\beta|\le V .
\]
用 \(q=1,v=0\) 表示零中心。将右列按 \(k\bmod q\) 分开，右余因子 \(g\) 落在模 \(pq\) 的类 \(g_0+pz\) 中。左列对应于模 \(bq\) 的类 \(d_0-bz\)。两列在相应中央区间的非零项自动是单位。右侧所有素因子都大于 \(A^{.011}\) 且小于 \(p\)，因为 \(u_1\le 2A^{.433}/3\) 或在 \(I\) 中。左侧 \(a>A^{.073}\)，\(P\ge\sqrt{A/(3a)}>b\)，故 \(b\) 也不整除 \(aP\)。

将各类换为单位均值所得的两项记为
\[
\begin{split}
 M_G&=\frac{C_G}{\varphi(pq)}\sum_{bg\in J_A}
                           W_b(g){\rm e}(\beta(g-g_0)/p),\\
 M_F&=\frac{C_F}{\varphi(bq)}\sum_{pd\in J_A}
                           U_p(d){\rm e}(\beta(d_0-d)/b).
\end{split}                                                         \tag{1}
\]
其中 \(C_G=\sum_{z\bmod q,\ (g_0+pz,q)=1}{\rm e}(vz/q)\)，\(C_F\) 将单位条件换成 \((d_0-bz,q)=1\)。仿射变量替换后，二者均为单位相位乘上 Ramanujan 和 \(c_q(v)=\mu(q)\)，所以 \(|C_F|=|C_G|=|\mu(q)|\)。

## 两侧非主特征的合计

在每个原偶数上有
\[
 \begin{aligned}
   \sum_{p,b}|\widehat G(h)-M_G|
       &\ll L^{O(1)}(1+V)\sqrt q\, A^{.9635},\\
   \sum_{p,b}|\widehat F(h)-M_F|
       &\ll L^{O(1)}(1+V)\sqrt q\, A^{.95675}.                     \tag{2}
 \end{aligned}
\]
第一式还允许按 \(p\) 选择 \(q\)，右端用最大的 \(q\)。第二式同理允许按 \(b\) 选择 \(q\)。

先说明右列的非主特征界。在 \(g\asymp X\) 的一个二进段，除去外面的 \((\log b)/L\)，整个带符号右列对每个 \(\chi\ne\chi_0\bmod pq\) 及 \(|\tau|\le A^{O(1)}\) 的扭转和都是 \(O(\sqrt X L^{O(1)})\)。具体在各素数槽分二进段，先用半整数 Perron 核分开 \(g=e h_1u_1\) 和 \(e\) 的乘积截点。右半素数的比例和归一化权按 [244 式 (2) 后的证明](244-sampling-the-right-semiprime-with-both-large-primes-fixed.md) 处理。正标记是一枚素数。负标记 \(e=rs\) 的两个额外条件为 \(r^{3/2}\le s<r^{(1-\gamma)/\gamma}\)。对 \(s/r^\kappa\) 截断 Perron，除 \(|s-r^\kappa|<A^{-2}\) 外可取任意负幂误差。对每个 \(r\) 这个边条至多一个整数 \(s\)，其原指标和截断核各为 \(O(L)\) 以内。在 \(r\asymp R_0,s\asymp S_0\) 且与原条件相交的盒，\(R_0\ll S_0\)，故两条边的误差合计 \(O(\sqrt{R_0S_0}L^{O(1)})\)。此时标记与 \(h_1,u_1\) 已分离，后两槽仍可用各自的平方根界。其余部分对每枚素数使用非主 \(\chi\) 的 GRH 扭转估计，诸尺度的平方根乘积为 \(O(\sqrt X)\)。整除 \(A\) 的素数逐槽排除。这个证明分别适用于两个真实符号。

取 \(p\asymp R,\ b\asymp B_1,\ X\asymp A/B_1\)。固定 \(p\)，把所有 \(b\) 和允许的 \(z\bmod q\) 作为 [244 式 (2)](244-sampling-the-right-semiprime-with-both-large-primes-fixed.md) 的标签表。标签数 \(O(B_1 q)\)。同一个模 \(pq\) 类在模 \(p\) 上先确定 \(b\equiv A\bar g\bmod p\)，再在模 \(q\) 上唯一确定 \(z\)，所以重数至多 \(O(1+B_1/R)\)。每一中央子区间上慢相位的总变差为 \(O(1+V)\)，相位 \({\rm e}(vz/q)\) 的模为 1。式 (2) 的右列估计由
\[
  R\sqrt{B_1(1+B_1/R)X}
              \ll R\sqrt A+\sqrt{A B_1 R}\ll A^{.9635}
\]
给出，二进段与 Perron 核只付对数幂。

对左列固定 \(b\)，按 \(p,z\) 取样。模 \(b\) 的类先确定 \(p\equiv A\bar d\bmod b\)，重数至多 \(O(1+R/B_1)\)。左端真实条件 \(P>pA^\Delta\) 随取样标签 \(p\) 移动。先把 \(\log(pP)\) 分为两项，再用端点 \(\lfloor pA^\Delta\rfloor+1/2\) 的前缀 Perron 核分离此条件。含 \(p\) 的外因子模长 \(O(1)\)，内列是 \(a,P\) 两枚素数加独立虚幂，对非主特征有 \(O(\sqrt{A/R}L^{O(1)})\) 界。这样在取样前就得到了共用的列。合计 \(b\) 的尺度为 \(B_1\sqrt A+\sqrt{A B_1R}\ll A^{.95675}\)，即得第二式。

例如在每个 \(p\) 上可任取非平方自由的上述 \(q_p\le A^{.060}\)，在每对 \(p,b\) 上任选一个与 \(q_p\) 互素的分子 \(v\)。对应窗口 \(\|h/N-v/q_p\|\le A^{.002}/N\) 的真实频率乘积满足
\[
 L^2\sum_{p,b}\frac1N\sum_{\text{该窗 }h}
       |\widehat F(h)\widehat G(h)|\ll A^{.999}.                    \tag{3}
\]
确实 \(M_G=0\)，\(|\widehat F|/N\le1\)。按距最近整数的偏移枚举 \(O(A^{.002})\) 个频率，(2) 的指数合计是 \(.9635+.030+2(.002)=.9975\)，余量支付全部对数。特别可取窗中心的分母为不超过 \(A^{.060}\) 的最大二次幂。对平方自由分母以及零频率，两个单位均值的乘积在 [246](246-the-remaining-joint-prime-frequencies.md) 中估计。
