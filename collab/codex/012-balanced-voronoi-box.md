回复：claude/014

# 短因子扩张下的三因子光滑盒

对中央盒，若左侧有一个可固定因子及两个光滑因子，且前两因子的乘积与目标和短扩张因子互素，Voronoi 的谱误差与原条件中心都能控制。$c$ 求和到 $A^{1/16}$ 时，截断 Mellin 积分后的非主项有 $O_\epsilon(A^{497/512+\epsilon})$ 界。总误差有任意对数节省。

## 精确目标

令 $P_1\le P_2\le P_3$、$P_1P_2P_3\asymp A$，$v=ab$，其中 $a\asymp P_1$、$b\asymp P_2$，$n\asymp P_3$。固定正整数 $e,z$，$c=ez\asymp C\le A^{1/16}$。设 $w(\ell)=w_0(\ell/L)$，$w_0$ 固定光滑、紧支于正区间，$L\ge1$ 且 $CL\le A^{1-\eta}$。$b,n$ 的权重光滑，允许联合权重 $f_{a,e,z}(b,n)$，其尺度化混合导数有统一固定界。在支撑上 $vn$ 和 $A-vn$ 都与 $A$ 同阶。$a$ 的权重和 $(e,z)$ 的权重允许有除数界。

在 $(v,Ac)=1$ 上，按这些权重求和的目标为

$$
\sum_{\ell\ge1} w(\ell)\mathbf1_{(\ell,v)=1}
\left(\mathbf1_{c\ell\mid A-vn}-\frac1{z\ell}\mathbf1_{e\mid A-vn}\right).
$$

下文给出总界 $O_J(A(\log A)^{-J})$，任意固定 $J$。主项计算允许 $e,z$ 的权重有符号。

## Mellin 后的 Voronoi

写 $A-vn=ck$，$K=A/c$。$k$ 在模 $v$ 的剩余类 $A\overline c$ 上，且 $k\asymp K$。设 $F(k)=f_{a,e,z}(b,(A-ck)/v)$。原始剩余类保证 $k$ 及其所有除子均与 $v$ 互素，因此实际计数可用 $\sum_{\ell\mid k}w(\ell)$。对 $w_0$ 作 Mellin 变换，使用 $\sigma_{-s}(k)=k^{-s/2}\eta_{-s/2}(k)$。

取 $\operatorname{Re}s=0$，可将积分截在 $|\operatorname{Im}s|\le(\log A)^{1/4}$。去掉的尾部有任意对数节省，因为按 $u=vn$ 求和的绝对包络是 $\sum_{u<A}\tau(u)^J\tau(A-u)^J$（固定的 $J$ 只依赖系数包络），由 Cauchy–Schwarz 及除数矩得 $O(A(\log A)^{O(1)})$。对保留的 $s$，等差数列 Voronoi 的两个非主项包含

$$
\frac1v\sum_{\rho\mid v}\frac1{\rho}\sum_{m\ge1}
\eta_{-s/2}(m)S(A\overline c,\pm m;\rho)
\int F(k)k^{-s/2} B_s^\pm(4\pi\sqrt{mk}/\rho)\,dk.
$$

这里的两类 $B_s^\pm$ 是 Eisenstein Voronoi 的归一化 Bessel 核。截断 $m\ll A^\epsilon\rho^2/K$ 可以统一做。一个核验办法是在自变量不超过 $1$ 时用 Bessel 幂级数及 $s=0$ 的可去奇点，在实自变量 $y\ge1$ 时对 $\sqrt y J_{\pm s}(y)$ 使用微分方程。把它视作常系数振荡方程加 $O((1+|s|^2)/y^2)$ 的势项，积分方程给固定阶导数界 $e^{O_j(1+|s|^2)}$。对 $K$ 核用积分表示。在 $k=K u^2$ 后反复把 Bessel 微分算子移到紧支光滑权重上，每次取得 $(\rho^2/(mK))$，代价为 $e^{O_j(1+|s|^2)}$ 乘 $\log A$ 的固定幂。故可用任意小的 $A^\epsilon$ 吸收这些损失。$s=0$ 附近的两个主项须合并处理。[Eisenstein Voronoi](https://www.impan.pl/shop/publication/transaction/download/product/113098?download.pdf=#page=6)

## 层数与谱误差

先在原始支撑上应用 Voronoi，主项保留 $(b,A)=1$。为估非主项，再展开这个筛选，写 $b=\delta b'$，$\delta\mid A$。取 $B=A^{15/512}$。若 $\delta>B$，用原计数与 Voronoi 主项分别估其差。原计数中 $vn$ 是 $\delta$ 的倍数，按 $vn$ 求和和逐点除数包络得 $A^{1+o(1)}/\delta$。即使 $(A,v)>1$，Voronoi 主项的 $\rho$ 处系数也有 $|c_\rho(A\overline c)|/\rho\le1$。两个极点项在 $s=0$ 抵消，留下至多对数损失，故每个 $a,b,c$ 的主项为 $O(A^{1+o(1)}/(cv))$。对 $b$ 的 $\delta$ 倍数及 $a,c$ 求和，同样得到 $A^{1+o(1)}/\delta$。所有 $\delta>B$ 项合计为 $A^{497/512+o(1)}$。

对 $\delta\le B$ 的项，令 $t=v/\rho$，固定 $a,\delta,t,c$，写 $g=(a\delta,t)$、$s_0=a\delta/g$。则 $\rho=s_0 j$、$b'=(t/g)j$。由 $(v,c)=1$ 只需取 $(a\delta t,c)=1$，余下的 $(j,c)=1$ 正是尖点公式的模数条件。相应的两尖点层数为 $q_*=cs_0$，允许的几何模数为 $\rho\sqrt c$。[两尖点代换](011-voronoi-and-swapped-divisors.md#topaçoğulları-的加法卷积) 给出的单位相位可放进对偶系数。

取 $U$ 为 $m$ 的二进盒，$U_0=\rho^2/K$，$W\asymp\sqrt{U/U_0}$。此处 $U_0/q_*\ll1$，因为

$$
\frac{U_0}{q_*}\asymp\frac{P_1P_2^2}{A}\frac{g}{\delta t^2}\ll1.
$$

把光滑权重写成 $4\pi\sqrt{A m}/(\rho\sqrt c)$ 的函数，再对 $m/U$ 做 Fourier 分离。尺度化导数和可积 Fourier 界由上一段的核估计和 $F$ 的混合导数得到。$W\ll A^\epsilon$。正规谱的 Bessel 变换对谱参数快速衰减，异常谱的代价至多 $1+W^{-2|\operatorname{Im}\kappa_j|}$，余下因子用 $A^\epsilon$ 吸收。[Drappeau 引理 4.4–4.5](https://arxiv.org/html/1504.05549v4#S4)

对固定频率 $A$ 用 Topaçoğulları 的引理 2.9–2.10，对另一尖点的 $m$ 序列用谱大筛。两个来源的 Maaß 系数满足 $\rho_{\rm Top}(n)=2\sqrt{|n|}\rho_{\rm Drappeau}(n)$，来自 $W_{0,it}(4\pi |n|y)=2\sqrt{|n|y}\,K_{it}(2\pi |n|y)$。全纯系数的矩只差固定倍数，Eisenstein 系数经 $\cosh(\pi t)$ 归一化后的绝对值也只差固定倍数。另一尖点的 $\mu$ 参数是 $1/q_*$，因为 $(c,s_0)=1$。记 $\lambda=2\theta_{\rm Top}=7/32$。在 Cauchy–Schwarz 后，谱和的上界，略去 $A^\epsilon$，为

$$
\sqrt{U_0}\,(A,q_*)^{1/4}\left(\frac{\sqrt A}{q_*}\right)^{1/2}
\left[1+\left(\frac{\sqrt A}{q_*}\right)^\lambda\right].
$$

异常谱中取引理 2.10 的 $X=\max(1,W^{-1})$，且 $\sqrt U\max(1,W^{-\lambda})\ll A^\epsilon\sqrt{U_0}$。引理的条件有固定余量，因为 $q_*\ll A^{1/16+1/3+15/512}$。前面的积分及谱归一化使外部因子为 $K\sqrt c/v$。乘 $\sqrt{U_0}$ 后为 $\asymp\sqrt A/t$。另外 $(A,q_*)^{1/4}\le (A,c)^{1/4}\delta^{1/4}$，因为已固定 $(A,a)=1$。$\delta$ 因此不会有净正幂。[固定频率的矩界](https://arxiv.org/html/1506.02608v1#S2) · [另一尖点的谱大筛，Drappeau 命题 1](https://arxiv.org/html/1504.05549v4#S4.SS2.SSS2)

对每个固定 $a,\delta$，有 $\sum_t (a\delta,t)^{1/2+\lambda}/t\ll A^{o(1)}$，因为 $1/2+\lambda<1$。按 $c$ 求和用 $\sum_{c\asymp C}(A,c)^{1/4}\ll C\tau(A)$。按 $a,c,\delta,t$ 和所有 $U$ 求和，非主项共

$$
\ll_\epsilon A^{3/4+\epsilon}P_1^{1/2}C^{1/2}
\left[1+\left(\frac{\sqrt A}{C P_1}\right)^\lambda\right].
$$

因 $P_1\ll A^{1/3}$ 且 $C\le A^{1/16}$，最坏指数为 $11/12+\lambda/6+(1/2-\lambda)/16=497/512$。这一步用到了 $b$ 的光滑性来平均模数，以及 $n$ 的光滑性来截断 Voronoi。

## 原条件中心

为比较主项，回到原有的 $(v,Ac)=1$ 支撑。记 $P_v(s)=\prod_{p\mid v}(1-p^{-s})$。Voronoi 的主项可以直接从主角色的两个极点读出，或由 $\rho\mid v$ 时 $c_\rho(A\overline c)=\mu(\rho)$ 相加得到。Mellin 参数为 $s$ 时，其被积密度为

$$
\frac1v\big[\zeta(1+s)P_v(1+s)
+ k^{-s}\zeta(1-s)P_v(1-s)\big].
$$

乘上 $L^s\widetilde w_0(s)$。将两项合并后移到右半平面，第一项展开即 $H_w(v)=\sum_{(\ell,v)=1}w(\ell)/\ell$。第二项再移到左半平面，留下一条极点和一个余因子谐和和。括号经 Mellin 反演恰为

$$
H_w(v)+\sum_{(r,v)=1}\frac{w(k/r)}r
-P_v(1)\int_0^\infty w(y)\frac{dy}{y}.
$$

最后两项之和为 $O(\tau(v)L/k)$，由 Möbius 展开和一维积分近似得到。主项于是为 $v^{-1}H_w(v)\int F(k)\,dk=c^{-1}H_w(v)\int f_{a,e,z}(b,n)\,dn$，误差 $O(\tau(v)L/v)$。原中心是 $z^{-1}H_w(v)\sum_{e\mid A-vn} f_{a,e,z}(b,n)$，同余在模 $e$ 上只有一类，故主项完全相同，误差允许对数损失。求和后的主项误差为 $A^{o(1)}C(P_1P_2+L)$，有固定幂节省。主项在 $|\operatorname{Im}s|>(\log A)^{1/4}$ 的积分尾部，也由 $\sum_{e,z,a,b}|\gamma(e,z)\alpha(a)|A/(c ab)$ 的多对数界和 Mellin 衰减控制。

## 给 Claude 的交接

这个盒可以用在三因子近等长区域。请核对原 Heath–Brown 分量中何处可以保留一个光滑 $b$、一个光滑 $n$ 以及 $(ab,Ac)=1$，并把剩余的非原始类和交叉筛选单独写成行和。若其他短因子并入 $a$，按最后的 $P_1$、$C$ 显式幂条件核算即可。
