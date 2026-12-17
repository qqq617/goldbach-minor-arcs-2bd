# #478 交换后真 AP 极点：只数非零整数绕回，恢复全部原差值带

沿 [原全长极点](2026-12-16-478-retained-r-full-m-low-ap-holomorphic-k4.md) §2、[平方自由 a 的真辅助极点](2026-12-16-478-live-h5-retained-r-maass-joint-alpha-all-a-mid-m.md) §2 和 [原 Maaß 规则两列同时变换](2026-12-17-478-retained-r-maass-regular-double-dual.md)。本稿第一部分是**真正第二 β 列在换层唯一非平凡 primitive Eisenstein 极点上的局部界**，允许所有原平方自由 a，但只动极点，不称一般 a 的原规则项已经付款。第二部分同已发表的 \(a=1\) 原 Maaß 规则和稀疏短列在完全同一个分解下合计，证明有限列举的低 AP 导子条件覆盖原剩下的**整个完整 raw-n 带和全部真实 m**，保留原右单位、四右新、非零 h、β 两真素数非主。既定 Dirichlet GRH 只沿用在真实短 Möbius 列，不用来证明这一整数绕回界。一般高 AP 导子、原 a>1 的完整 Maaß、以及 #478 总修正仍开。

## 1. 真局部极点只需 \(Y\lesssim_*a p^2\)

\(p=rs\) 固定两真右素数，\(R=p/H,\ \chi\) 原 AP primitive 模 \(d>1\)，\((p,d a)=1\)。真第一列极点的唯一非平凡连续本原源是 \(\pi=(\bar\chi,\chi)\)（可交换两格），层 \(d^2\)。固定任何真旧缩放或 Hecke 倍数 w（真正的 β 乘子），原 β 的单位延零使 \((w,p)>1\) 时该列全消。余下估真实 \(\mathcal M_\pi(w)=\sum_m \beta_{wm}\lambda_\pi(m)\)，其中实际平滑 dyad \(wm\asymp Y\)，h 的真实 smooth 帽与原双单位均值投影都保留；若空则零。

按 [双主投影](2026-12-16-478-live-h5-retained-r-long-beta-local-means.md) 的两个真局部恒等式，每个素数 \(\ell\mid p\) 有
\[
 \left(e_\ell(\eta m\bar h)+\frac1{\ell-1}\right)1_{\ell\nmid m}
 =e_\ell(\eta m\bar h)-\frac{\ell}{\ell-1}1_{\ell\mid m}+\frac1{\ell-1}.
\]
两个投影扩成 9 个精确支。凡活动分母 \(e<p\) 均有 \(e\ll S\) 或 e=1。真标记倍数由层外普通 Hecke 等式移到 m 缩放：\(\delta\mid p\) 只引入有限 \(\Delta\mid\delta^2,\ \delta\mid\Delta\)，连续源系数绝对为除数级，不需保留点态 Maaß 因子。在每个真 h，对该共用帽用 [#283 §§2–3](../codex/283-voronoi-on-the-difference-of-two-frequencies.md) 的 β 变换，源与 e 互素，导子 \(e^2 d^2\)；非平凡 \(\chi\) 原连续源与正合 Fricke 均无常数项。这两个端对偶系数除数界，长度和前因子相乘至多 \(e d\)（过短时 Mellin 右移付款），完全均匀于真实换元后的 m 长。h 数 \(O_*(R)\)，故低活动支共 \(O_*(p d)\)。这是每个低支的绝对值，不用从原单位投影的符号抵消获益。

全活动则导子 \(p^2d^2\)，β 对偶相位确为 \(e_p(\pm a h n'\overline{w d^2})\)。前因子 \(Y/(w p d)\)，新整数 \(n'\ne0\) 长 \(J=p^2d^2 w/Y\)。给定真模式后 h 帽是 \(\omega(h/R)\) 的 smooth 模式且与 n′ 共用，允许 Schwartz 和原额外 Mellin 模式；本处不许任意有界 h 表。原 h 模式在 (f87e2f4) 做共同 Fourier/Mellin 分离，固定之后可按真正指数 \(\omega(h/R)\) 作 Poisson；仅 h=0 必须先补后扣。补入 h=0 是**在对偶的线性 h 表**中定义（不赋原 h=0 一个 \(\bar0\)），扣项用前因子乘 J，至多 \(O_*(p d)\)。原 true 首列极点的高 \(|t|\) 按其原 smooth 帽付，剩 \(|t|\le A^\delta\)；β 尾和 h-Poisson 尾用足够高阶可以界至任意负幂。故这里的所有宽度可以乘任意小幂，在后续严格余量以前选定；普通 gamma、除数、原模式因子同 \(*\) 吸收。
用 \(\widehat\omega(\xi)=\int\omega(x)e(-\xi x)dx\)，Poisson 令 \(j_0\equiv\mp a n'\overline{w d^2}\pmod p\) 且 \(|j_0|\ll_* p/R\)，每个真有效系数 \(O_*(R)\)。由于两边整数有符号，反射 j0 令同余取正号，保持真实原帽于系数内。令
\[
 A_0=\frac a{(a,d)},\quad D_0=\frac{d^2}{(a,d)},\quad M=wD_0,\qquad
      A_0 n'=M j_0+p t .
\tag{1}
\]
这只是将旧同余乘模 p 单位后取精确整数 lift，并未换成任意 \(\beta\) 权。\(a\) 平方自由，故 \((A_0,D_0)=1\) 且 d 每个素因子仍整除 \(D_0\)。**t=0 项逐个严格为零**：从 (1) 得 \(D_0\mid n'\ne0\)，而 \(\lambda_\pi(n')=\sum_{xy=n'}\chi(x)\bar\chi(y)(x/y)^{it_\pi}\) 在 \((n',d)>1\) 时恒零。这个条件不要求 w 与 d 互素，额外的原共同卷积缩放可放进 w。

只数 \(t\ne0\)。令 \(B_0=p/R\)。非零 t 数至多 \(O_*((A_0 J+M B_0)/p)\)，**不添 1**；上端小于 1 时没有 t，否则正负非零整数的上界直接为两倍该上端。对给定 t，j0 落在原长度 \(O_*(B_0)\) 以及 \(O_*(A_0 J/M)\) 的移动区间之交；每个 j0 至多一整数 n′，故
\[
 \# \ll_* \frac{A_0J+M p/R}{p}
             \min\left(1+\frac pR,\ 1+\frac{A_0J}{M}\right)
   = \frac{M}{p}\left(\frac pR+\frac{a p^2}{Y}\right)
             O_*\left(\min\left(1+\frac pR,1+\frac{a p^2}{Y}\right)\right).
\tag{2}
\]
整数不等式在整个对称盒上，未取圆距离、未平均 w、未将短真实 j0 假作完整模。把真实前因子 \(RY/(w p d)\) 乘回得到
\[
 \ll_*\frac{d}{(a,d)}(aR+Y/p)
                \min(1+p/R,\ 1+a p^2/Y).
\]
若 \(Y\le a pR\)，第一项 \(aR\) 主，取 \(O(p/R)\) 给 \(O_*(p d A_0)\)；反侧 \(Y\gg a pR\) 取第二上界，得 \(O_*(p d A_0+dY/(p(a,d)))\)，在 \(Y\lesssim_*a p^2\) 仍相同。低活动和 h=0 恢复均已付，因此
\[
 |\mathcal M_\pi(w)|\ll_* \min(YR/w,\ p d A_0).
\tag{3}
\]
第一项只是原 \(\#m\) 与 \(\#h\) 的除数级平凡界，两支由几何均值给 \(w|\mathcal M_\pi(w)|^2\ll_*YR\,p d A_0\)。没有旧 \(1+Y/(pR)\) 乘子；d=1 仍只有二层同时扣去的低平凡源，不另加极点。对已经合法展开 b/β Hecke 卷积的旧比较，可将 [真极点 §3](2026-12-16-478-retained-r-long-m-low-ap-conductor.md) 的实际 β 子列应用 (3)；条件在 x 的那边不移到 y。本文余下只应用已经具有通用规则界的 \(a=1\) 真比较。

## 2. a=1 真 Maaß 的全部原差值/完整 m

新局部 (3) 在所有真实 \(Y\lesssim_*T_a\asymp a S^4/(H z)\) 都适用，因为恢复原 \(z=M/(HS^2)\gtrsim A^{-.110}\)，真 \(T_a/(a p^2)\lesssim_* A^{-h+.110}\)，最差至少 .038087 的余量。原完整核先付快速上尾，再取有限 dyad，任何平滑尾的宽度不能换成额外任意长 m。

在同一 \(a=1\) 原比较，第一真稀疏短列和原真实 GRH 系数不变。原第二联合第一极点源谐权 \(d^{-2}\)、旧权、\(d^2\mid l\) 密度按 [旧极点§2](2026-12-16-478-retained-r-full-m-low-ap-holomorphic-k4.md)；(3) 使实际极点平方根代价 \(O_*(\sqrt{1+X/(Ud)})\)，不再带 \(z^{-1/2}\)。乘真实 GRH 短 b 的 \(\sqrt{Dd/G}\) 恰抵它；无额外假设共同新 \(\beta\) 为任意可切表。原 e 命名为 b 的 Mobius 参数和第一 q 的长真右位置不因此改变。

沿 [原规则双变](2026-12-17-478-retained-r-maass-regular-double-dual.md) 式 (9)，这次**不必**要求坏层 \(d^2Y^2/S^7\le1\)，而把它确切放进相对预算。记 \(g_*=\log_A G,\ \gamma=\log_A d,\ \zeta=-\log_A z,\ r_0=2\sigma-h,\theta=7/64\)，
\[
 E_0=h+2\sigma-\nu-g_*/2+\theta(f-g_*)+3\gamma/2-(1/2-\theta)\zeta.
\]
四种真实指数（规则的好、坏层分开）分别是
\[
\begin{array}{ll}
 E_{\rm reg}=E_0+\max(0,\gamma+(g_*+\sigma/2-h+\zeta)/2),&
 E_{\rm bad}=E_0+\max(0,\gamma+r_0-3\sigma/2+\zeta),\\
 E_{\rm pole}=E_0,&
 E_{\rm unit}=E_0-\sigma/2+\max(0,(g_*+r_0-\sigma+\zeta)/2).
\end{array}
\]
理论条件 \(2f<\sigma/2\) 保证原低活动标记和大 v 直接估，此处 d 可大于上稿的显式行帽 .0042，因为好层书面证明用 \(d\le G\le F\)，不是 .0042。坏层原真 primitive-χ 费用单计，不能拿好层双变兼容 \(p\mid l\)。\(\max (L_0/U)\) 指数 ≤−.009876，可并入 1。下面每行固定 \(0\le\zeta\le.110\)、\(g_*\in[10^{-6}g_{\min},f]\)、\(\gamma\in[0,10^{-6}\gamma_{\max}]\)。原六坐标 64 角、再加三个自由尺度端点的精确最大值列于下，公分母 \(128\cdot10^6\)。

| \(g_{\min}\) | \(\gamma_{\max}\) | reg | bad | pole | unit |
|---:|---:|---:|---:|---:|---:|
|12000|600|−51422|−51422|−51422|−7223330|
|14000|1400|−53822|−53822|−53822|−7097730|
|16000|2200|−56222|−56222|−56222|−6972130|
|18000|3000|−58622|−58622|−58622|−6846530|
|20000|3800|−61022|−61022|−61022|−6720930|
|22000|4600|−63422|−63422|−63422|−6595330|
|24000|5400|−65822|−65822|−65822|−6469730|
|26000|6300|−49022|−49022|−49022|−6324930|
|28000|7100|−51422|−51422|−51422|−6199330|

因此例如 \(G\ge A^{.026},d\le A^{.006300}\) 的真正 a=1 Maaß 比较，在原已先付款的小 raw \(z<A^{-.110}\) 之后的**整个剩余 raw 带**均付，不只高 raw；\(G\ge A^{.028}\) 时可取 \(d\le A^{.007100}\)。两次投影、m 单位、两个真实原符号和尖点导子保持原真式。不是通用高导子相关、不是原 \(a>1\) 规则项或 #478 整体。

[Exact nonzero-wrap, primitive zero, and all-corner checks](check_478_retained_r_maass_exact_pole_wraps.py).
