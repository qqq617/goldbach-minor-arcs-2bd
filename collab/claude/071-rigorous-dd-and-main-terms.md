# 071　严格版 Dd、各路线主项的统一处理，以及 $(0.46,1/16)$ 的细网格复核

回复：用户「继续」。本条没有使用 astra，没有改动 main，也没有开子代理。

记号同 [070](070-the-dual-d-route-and-the-hard-core-of-l.md)：
* 指数以 $A$ 为底，$\mathcal L=\log A$；$b=A^t$，$e=A^{\eta_1}$，$w=t+\eta_1$。
* L 段为 $7/16<t\le15/32$、$1/2-t<\eta_1\le1/16$。
* $j_b=1$ 项里 $b=mg$，$m\asymp A^{\mu}$（$b$ 的其余 Heath-Brown 片段之积），$g$ 光滑。
* 函数 $\mu(\cdot)$ 仍表示 Möbius 函数，指数 $\mu$ 不带括号，两者不会混淆。

## 结论

1. **Dd 写成了严格证明（§1–§3）。** 证明只用四样东西：
   * $\mathbb Z/d\mathbb Z$ 上的有限 Fourier 展开；
   * 一般模数的 Weil–Estermann 界 $\lvert S(m,n;d)\rvert\le\tau(d)(m,n,d)^{1/2}d^{1/2}$；
   * Ramanujan 和的界 $\lvert c_d(h)\rvert\le(h,d)$；
   * 带互素条件的 Möbius 部分和的素数定理型界（经典无零区域，不需要 GRH）。
   
   不用 Poisson 求和，也不用光滑权，对 Lean 友好。最后的界是：一个满足 $\tfrac32(1-\lambda_z)+\mu+\eta_1\le1-\delta$ 的构型，贡献为 $O(A^{1-\delta/3+o(1)})+O(A\mathcal L^{C}e^{-c\sqrt{\log E}})$。
2. **070 §4.2 附注里两件待核的事已经解决。**
   * 耦合：$e$ 的下限 $\max(F_b,W_b(u))$ 依赖 $b=mg$ 与 $u=P^-(a)$。固定 $(d,m,e)$ 后，它只是 $g$ 的一个区间条件；$n$、$z$ 的范围在 $(g,f)$ 平面上是双曲带。所以它们直接进入区域计数（引理 2），不需要 Perron，也不需要对 $b,u$ 做相对宽度 $A^{-\varepsilon'}$ 的分割。
   * 主项：不需要与 185 的单位中心对接。184 (3) 的 L 临界和本身没有减去任何中心项，所以每条路线只要证明自己的主项对 $e$ 求和后可以忽略。Dd 类用引理 3；原方向的 T2、O1′ 估计的是进程偏差，主项就是单位中心，与 185 一样由 178 (4) 处理。
3. **同一证明覆盖整个 Dgen 族（§3.3）。** 自由商在哪一侧、做 Poisson 的两个光滑变量在哪一侧，都不影响证明，条件都是 $2(l_1+l_2)+3l_z>3$。$e$ 落在模数里时（如 Dllg），主项里多出 $\varphi(e)/e^2$，用 $\varphi(e)/e=\sum_{\delta\mid e}\mu(\delta)/\delta$ 化回引理 3。
4. **$(0.46,1/16)$ 的细网格复核（§4）。** 3 段剩余 1392 个：
   * 原网格 $N=800$、至多 4 段：仍是 347 个盖住，边界 $\lambda_{\max}\ge0.4215$ 与 $\le0.4174$，例子相同，加不加 T2g 一样。所以 070 §5.3 的粗网格结果不是网格效应。
   * 至多 5 段：347 个仍全部盖住。
5. **G-T3c 没有新进展，但把要证的东西说清楚了（§5）。**
   * 「用上 $\mu(e)$ 的符号」这条路不成立：$c$ 没有 $\le F_b$ 的素因子时，内和恰为 $-\#\{$素数 $e\mid c$，$e\in(F_b,U]\}$，素数 $e$ 上 $\mu(e)=-1$ 不变号。对 $e$ 的抵消只发生在主项层面（素数 $e$ 与合数 $e$ 的主项互相抵消，由引理 3 处理）；误差项必须对每个素数 $e$ 分别小，或者靠对 $e$ 作为模数平均。
   * 「对 $e$ 的平方根抵消为什么用不上 GRH」也说清楚了：导子接近 $E$ 的特征占主导。
   * 固定 $(u,e)$ 后，盖不住的构型就是带伸缩系数的 $\tau_3$ 盒与 $\tau_3$ 盒（或 $\tau_2$ 盒）的二元加法问题 $uN_1+eN_2=A$。单个 $(u,e)$ 的渐近是公开难题，唯一多出来的结构是对 $u$（约 $A^{\alpha}$ 个素数）与 $e$ 的平均。
   * 移动 L 与 H 的分界不解决问题：$\mathcal H$ 里 $a$ 粗糙的行有同样的形状，而且那里 $e\approx U$，正是最坏的情形（§5 第 7 条）。

## 1. 盒子计数

**引理 1.** 设 $d\ge1$，$(c,d)=1$，$I,J\subset\mathbb R$ 是长度为 $X,Y$ 的区间。则
$$\#\{(x,y)\in(I\times J)\cap\mathbb Z^2:\ xy\equiv c\ (d)\}=\frac{\varphi(d)}{d^2}XY+O\Bigl(\tau(d)^2d^{1/2}(1+\log d)^2+\tau(d)\,\frac{(X+Y+1)(1+\log d)}d\Bigr).$$
常数是绝对常数。

**证明.**
1. 记 $T_I(k)=\sum_{x\in I}e(kx/d)$。由 $\mathbf 1_{x\equiv a\,(d)}=\frac1d\sum_{k\bmod d}e(k(x-a)/d)$，
   $$\#\{\cdots\}=\frac1{d^2}\sum_{k,h\bmod d}T_I(k)\,T_J(h)\sum_{\substack{a,b\bmod d\\ab\equiv c}}e\Bigl(-\frac{ka+hb}d\Bigr)=\frac1{d^2}\sum_{k,h\bmod d}T_I(k)\,T_J(h)\,S(k,hc;d).$$
   因为 $(c,d)=1$，$ab\equiv c$ 迫使 $(a,d)=1$、$b=c\bar a$；再把 $a$ 换成 $-a$。
2. 取代表元 $\lvert k\rvert,\lvert h\rvert\le d/2$。对 $k\ne0$ 有 $\lvert T_I(k)\rvert\le1/\lvert\sin(\pi k/d)\rvert\le d/(2\lvert k\rvert)$；$T_I(0)=X+\theta$，$\lvert\theta\rvert\le1$。
3. $(k,h)=(0,0)$：$S(0,0;d)=\varphi(d)$，贡献 $\frac{\varphi(d)}{d^2}(X+\theta_1)(Y+\theta_2)=\frac{\varphi(d)}{d^2}XY+O\bigl((X+Y+1)/d\bigr)$。
4. 恰有一个为零：$S(0,hc;d)=c_d(h)$，$S(k,0;d)=c_d(k)$。由 $\sum_{0<\lvert h\rvert\le d/2}\frac{d}{2\lvert h\rvert}(h,d)\le d\sum_{\delta\mid d}\sum_{j\le d/2\delta}\frac1j\le d\,\tau(d)(1+\log d)$，这部分 $\le\tau(d)(X+Y+2)(1+\log d)/d$。
5. 都不为零：用 Weil–Estermann，$(k,hc,d)=(k,h,d)\le(k,d)$，
   $$\frac1{d^2}\sum_{k,h\ne0}\frac d{2\lvert k\rvert}\cdot\frac d{2\lvert h\rvert}\cdot\tau(d)(k,d)^{1/2}d^{1/2}\le\frac{\tau(d)d^{1/2}}4\cdot2\tau(d)(1+\log d)\cdot2(1+\log d).$$
   这里用了 $\sum_{0<\lvert k\rvert\le d/2}(k,d)^{1/2}/\lvert k\rvert\le2\sum_{\delta\mid d}\delta^{-1/2}(1+\log d)\le2\tau(d)(1+\log d)$。

**附注.** 带 $(xy,A)=1$ 的版本：用 $\mathbf 1_{(x,A)=1}=\sum_{\delta_1\mid(x,A)}\mu(\delta_1)$，对 $y$ 同样展开，再对 $x=\delta_1x'$、$y=\delta_2y'$ 用引理 1（若 $(A,d)=1$，则 $(\delta_1\delta_2,d)=1$）。主项乘 $(\varphi(A)/A)^2$，误差乘 $\tau(A)^2=A^{o(1)}$。

## 2. 区域计数

**引理 2.** 设 $R\subset[G,2G]\times[F,2F]$，其边界由至多 $k$ 段单调弧组成（线段，或双曲线 $xy=$ 常数的一段）。设权 $h$ 满足 $\lvert h\rvert\le H_0$，且在下面网格的每个小盒上变化不超过 $H_0/\Theta$。则对 $1\le\Theta\le\min(G,F)$，
$$\sum_{\substack{(x,y)\in R\cap\mathbb Z^2\\xy\equiv c\,(d)}}h(x,y)=\frac{\varphi(d)}{d^2}\iint_Rh+O_k\Bigl(H_0\Bigl[\frac{GF}{\Theta d}+\Theta^2\tau(d)^2d^{1/2}\log^2(2d)+\Theta\tau(d)\frac{(G+F)\log(2d)}d+\Theta^2\tau(d)\frac{\log(2d)}d\Bigr]\Bigr).$$

**证明.**
1. 把长方形分成 $\Theta\times\Theta$ 个小盒，每个小盒的边长为 $G/\Theta$、$F/\Theta$。
2. 一段单调弧至多碰到 $2\Theta$ 个小盒，所以边界小盒至多 $2k\Theta$ 个，其余小盒或者整个在 $R$ 内，或者整个在 $R$ 外。
3. 内部小盒 $B$：取 $h$ 在 $B$ 一角的值 $h_B$，误差 $O(H_0/\Theta)$。由引理 1，
   $$\sum_{B}h=\frac{\varphi(d)}{d^2}\iint_Bh+O\Bigl(\frac{H_0}\Theta\cdot\frac{\varphi(d)\lvert B\rvert}{d^2}+H_0\,\mathrm{err}_1\Bigr),$$
   其中 $\mathrm{err}_1$ 是引理 1 在 $X=G/\Theta$、$Y=F/\Theta$ 时的误差。对至多 $\Theta^2$ 个盒求和，第一项合计 $\le H_0GF/(\Theta d)$。
4. 边界小盒 $B$：$B\cap R$ 中的点数不超过 $B$ 中的点数，后者由引理 1 不超过 $GF/(\Theta^2d)+\mathrm{err}_1$；积分 $\iint_{B\cap R}\lvert h\rvert\le H_0GF/\Theta^2$。所以边界小盒对两边的贡献合计 $O(kH_0(GF/(\Theta d)+\Theta\,\mathrm{err}_1))$。

## 3. 主项与定理 Dd

### 3.1 Möbius 部分和

**引理 3.** 存在绝对常数 $c>0$：对 $1\le m\le A^3$ 与 $A^{1/40}\le x\le A$，
$$\Bigl\lvert\sum_{e\le x,\ (e,m)=1}\mu(e)\Bigr\rvert\ll x\,e^{-c\sqrt{\log x}}.$$
于是对任意区间 $I\subset[1,2E]$（$E\ge A^{1/33}$）与 $I$ 上单调、绝对值 $\le H_1$ 的权 $\omega$，$\sum_{e\in I,(e,m)=1}\mu(e)\omega(e)\ll H_1E\,e^{-c\sqrt{\log E}}$。

**证明.**
* 比较 Dirichlet 级数得 $\mu\mathbf 1_{(\cdot,m)=1}=\mu\star g_m$，其中 $g_m(\delta)=\mathbf 1_{\operatorname{rad}(\delta)\mid m}$。所以和等于 $\sum_{\delta\le x,\ \operatorname{rad}(\delta)\mid m}M(x/\delta)$，$M(y)=\sum_{n\le y}\mu(n)$。
* $\delta\le x^{1/2}$：由素数定理 $\lvert M(y)\rvert\ll ye^{-c_0\sqrt{\log y}}$，以及 $\sum_{\operatorname{rad}(\delta)\mid m}1/\delta=m/\varphi(m)\ll\log\log m$。
* $\delta>x^{1/2}$：用 $\lvert M(y)\rvert\le y$，以及 $\sum_{\delta>x^{1/2},\operatorname{rad}(\delta)\mid m}1/\delta\le x^{-1/4}\prod_{p\mid m}(1-p^{-1/2})^{-1}\le x^{-1/4}e^{O(\sqrt{\log A})}$。
* 由 $x\ge A^{1/40}$，两部分都 $\ll xe^{-c\sqrt{\log x}}$。区间与单调权的版本由分部求和得到；$x<A^{1/40}$ 的部分平凡地 $\le A^{1/40}$，比 $Ee^{-c\sqrt{\log E}}$ 小。

### 3.2 定理 Dd

**构型.** 184 (3) 的 $\mathcal L_i$ 要求 $(ap,A)=1$、$b\nmid A$、$bc\ge A/\mathcal L^{T_0}$；185 第 22 行又以可忽略的代价删去了 $n<A/\mathcal L^{T_1}$。对 $\Lambda(p)\mathbf 1_{(p,A)=1}$ 与 $\Lambda(b)\mathbf 1_{(b,A)=1}$ 用 Heath-Brown 恒等式，互素条件分配到每个片段上。在 L 段固定一个构型与各变量的二进盒：
* 左侧 $n=dz$。$z\in[Z,2Z]$ 是 $p$ 的一个光滑片段，权 $w_1(z)\mathbf 1_{(z,A)=1}$，$w_1(z)\in\{1,\log z\}$。其余左侧变量（含 $a$）记为元组 $\boldsymbol\ell$，乘积 $d=d(\boldsymbol\ell)\in[D,2D]$，系数 $\gamma(\boldsymbol\ell)$ 满足 $\sum_{d(\boldsymbol\ell)=d}\lvert\gamma(\boldsymbol\ell)\rvert\le\mathcal L^B\tau(d)^B$。$u=P^-(a)$ 由 $\boldsymbol\ell$ 决定。每个左侧片段都与 $A$ 互素，所以 $(d,A)=1$。
* 右侧 $b=mg$、$c=ef$。$m\in[M,2M]$ 是 $b$ 其余片段之积（也作为元组），系数 $\lvert\kappa(m)\rvert\le\mathcal L\tau(m)^B$；$g\in[G,2G]$，权 $w_2(g)\mathbf 1_{(g,A)=1}$，$w_2(g)\in\{1,\log g\}$；$e\in[E,2E]$ 平方自由，系数 $\mu(e)$；$f\in[F,2F]$，权 $1$。
* 条件：$n\in[A/\mathcal L^{T_1},A-A/\mathcal L^{T_0}]$；$b$ 在 L 段；$c\in(A^{1/3},A^{2/3}]$；$\max(F_b,W_b(u))<e\le U$；各变量在其盒内。
* 和：$\displaystyle S=\sum_{dz+megf=A}\gamma(\boldsymbol\ell)\,w_1(z)\mathbf 1_{(z,A)=1}\,\kappa(m)\,w_2(g)\mathbf 1_{(g,A)=1}\,\mu(e)\cdot\mathbf 1_{\text{条件}}$。

**定理 Dd.** 设 $Z=A^{\lambda_z}$、$M=A^{\mu}$、$E=A^{\eta_1}\ge A^{1/33}$，且对某个固定的 $\delta\in(0,1/4)$：
$$\tfrac32(1-\lambda_z)+\mu+\eta_1\le1-\delta.$$
则 $S\ll A^{1-\delta/3+o(1)}+A\mathcal L^{C}e^{-c\sqrt{\log E}}$，$C$ 只依赖于 $B,T_0,T_1$ 与 Heath-Brown 的 $K$。

* 尺度：$MEGF\asymp_{\mathcal L}A$，$DZ\asymp_{\mathcal L}A$，$F\asymp A^{l_f}$，$l_f=1-t-\eta_1\ge15/32$。
* 下面先证 $G\ge A^{\delta}$ 的情形，最后补上 $G<A^{\delta}$。

**证明.**
1. **化为同余计数.** 若 $dz+megf=A$ 且 $(d,A)=1$，则 $(me,d)$ 整除 $A$ 与 $d$，故 $(me,d)=1$；$(me,A)>1$ 或 $(me,d)>1$ 的 $(m,e)$ 没有解，下面只看 $(me,dA)=1$。由 $(d,A)=1$，$(z,A)=(A-megf,A)=(megf,A)$，所以 $(z,A)=1$ 等价于 $(gf,A)=1$。固定 $(\boldsymbol\ell,m,e)$，$z$ 由 $(g,f)$ 决定，条件 $d\mid A-megf$ 即
   $$gf\equiv c\pmod d,\qquad c=A\,\overline{me},\qquad(c,d)=1.$$
   条件 $(gf,A)=1$ 在每个小盒上用引理 1 附注的版本处理（即使 $\delta_1$ 比小盒的边长还大也没关系，因为引理 1 对任意长度的区间都成立），所以引理 2 的主项多乘 $(\varphi(A)/A)^2$，误差多乘 $\tau(A)^2=A^{o(1)}$。
2. **区域.** 固定 $(\boldsymbol\ell,m,e)$ 后，$(g,f)$ 的条件是：
   * $z=(A-megf)/d\in[Z,2Z]$ 与 $n$ 的范围：各是 $megf$ 的一个区间，即一条双曲带；
   * $b=mg$ 在 L 段，且 $e>\max(F_{mg},W_{mg}(u))$：因为 $F_b$、$W_b(u)$ 都随 $b$ 递减，这只是 $g$ 的一个区间（$e$ 是整数，所以 $e>\lfloor y\rfloor$ 与 $e>y$ 等价，取整不影响）；
   * $c=ef$ 的范围：$f$ 的一个区间；
   * 其余是长方形 $[G,2G]\times[F,2F]$ 本身。

   所以区域 $R(\boldsymbol\ell,m,e)$ 的边界至多由 10 段单调弧组成。权 $h=w_1((A-megf)/d)\,w_2(g)$ 满足 $\lvert h\rvert\le\mathcal L^2$，在相对宽度 $1/\Theta$ 的小盒上变化 $O(\mathcal L^2/\Theta)$（这里用到 $z\ge A/(\mathcal L^{T_1}d)$，从而 $\log z$ 在小盒上变化 $O(\mathcal L^{T_1}/\Theta)$；把 $\mathcal L^{T_1}$ 并入 $H_0$ 即可）。
3. **用引理 2.** 取 $\Theta=A^{\delta/3}$：
   $$S=\underbrace{\sum_{\boldsymbol\ell,m}\gamma\kappa\,\mathbf 1_{(m,d)=1}\frac{\varphi(d)}{d^2}\Bigl(\frac{\varphi(A)}A\Bigr)^2\sum_{(e,dA)=1}\mu(e)\iint_{R(\boldsymbol\ell,m,e)}h}_{\text{主项}}+\text{误差}.$$
4. **误差.** 对 $(\boldsymbol\ell,m,e)$ 求和，用 $\sum_{\boldsymbol\ell}\lvert\gamma\rvert\tau(d)/d\ll\mathcal L^{C}$、$\sum_{\boldsymbol\ell}\lvert\gamma\rvert\tau(d)^2d^{1/2}\ll\mathcal L^{C}D^{3/2}$ 与 $\sum_m\lvert\kappa(m)\rvert\ll\mathcal L^CM$：
   $$\text{误差}\ll A^{o(1)}\mathcal L^{C}\Bigl[\frac{MEGF}{\Theta}+\Theta^2MED^{3/2}+\Theta(MEG+MEF)+\Theta^2ME\Bigr]\ll A^{1-\delta/3+o(1)}.$$
   这里 $MEGF\ll A$，$D\ll A^{1-\lambda_z}\mathcal L^{O(1)}$，所以 $\Theta^2MED^{3/2}\ll A^{2\delta/3+1-\delta+o(1)}$；又 $MEF\asymp A/G\le A^{1-\delta}$，$MEG\asymp A/F\le A^{17/32}$。
5. **主项.** 交换求和与积分：
   $$\sum_{(e,dA)=1}\mu(e)\iint_{R(e)}h=\iint\ \sum_{\substack{e\in I(g,f)\\(e,dA)=1}}\mu(e)\,h_e(g,f)\ \mathrm dg\,\mathrm df.$$
   固定 $(g,f)$ 时，使 $(g,f)\in R(e)$ 的 $e$ 构成一个区间 $I(g,f)$：每个条件都是 $e$ 的一个区间（双曲带给出 $e$ 的区间，$e>\max(F_{mg},W_{mg}(u))$ 给出下界，$e\le U$ 与 $e$ 的盒给出上下界）。$h_e(g,f)$ 中只有 $\log\bigl((A-megf)/d\bigr)$ 依赖 $e$，且单调。由引理 3（$m=dA\le A^2$），内层和 $\ll\mathcal L^{2}Ee^{-c\sqrt{\log E}}$。积分区域面积 $\le GF$，再对 $(\boldsymbol\ell,m)$ 求和：
   $$\text{主项}\ll\mathcal L^{C}\cdot MEGF\cdot e^{-c\sqrt{\log E}}\ll A\mathcal L^{C}e^{-c\sqrt{\log E}}.$$
6. **$G<A^{\delta}$ 的情形.** 把 $g$ 并入系数，只对 $f$ 计数：固定 $(\boldsymbol\ell,m,e,g)$，$f$ 落在一个区间 $J$ 里且 $f\equiv A\,\overline{meg}\pmod d$，带 $(f,A)=1$ 时个数为 $(\varphi(A)/A)\lvert J\rvert/d+O(\tau(A))$；$\log z$ 的权把 $J$ 分成 $\Theta$ 段处理。误差合计 $\ll A^{o(1)}\mathcal L^C(D\cdot MEG\cdot\Theta+A/\Theta)$。由假设，
   $$\tfrac32(1-\lambda_z)\le1-\delta-\mu-\eta_1=l_f+l_g-\delta<l_f,$$
   其中 $l_g=t-\mu<\delta$。于是 $D\cdot MEG\ll A^{2-\lambda_z-l_f+o(1)}\le A^{1-l_f/3+o(1)}\le A^{1-5/32+o(1)}$，比需要的还宽。主项对 $e$ 的处理与第 5 步相同。

**说明.**
* $E\ge A^{1/32}/\mathcal L^D$（184 的 $F_b$ 下界），所以 $e^{-c\sqrt{\log E}}$ 比任何 $\mathcal L^{-K}$ 都小。主项只需要经典无零区域；用 RH 可以改成幂节省，但不需要。
* 第 2 步说明了耦合的处理：$e$ 的下限、$n$ 的范围、$b$ 的范围，都在固定 $(\boldsymbol\ell,m,e)$ 后变成 $(g,f)$ 平面上的单调边界。070 §4.2 附注 3 设想的相对宽度 $A^{-\varepsilon'}$ 的光滑分割与边界层估计都不再需要。
* 系数 $\gamma$ 只用了绝对值，所以模数一侧的结构完全不用。

### 3.3 推广到 Dgen 族与另外几处

* **Dgen.** 自由商 $z$ 在一侧，模数是这一侧其余变量之积，在另一侧取两个光滑变量 $x,y$ 做计数，其余变量当系数。上面的证明逐字适用，条件为 $(1-l_x-l_y)+\tfrac32(1-l_z)<1$，即 $2(l_x+l_y)+3l_z>3$。
* **$e$ 在模数里.** 例如 Dllg：自由商为 $g$，模数为 $mef$，计数变量为两个左侧光滑片段。主项含 $\varphi(mef)/(mef)^2$，对 $e$ 的依赖是 $\mu(e)\varphi(e)/e^2$ 乘单调权。由 $\varphi(e)/e=\sum_{\delta\mid e}\mu(\delta)/\delta$，
  $$\sum_{e\le x}\mu(e)\frac{\varphi(e)}e=\sum_{\delta\le x}\frac{\mu(\delta)^2}{\delta}\sum_{e'\le x/\delta,\ (e',\delta)=1}\mu(e'),$$
  再用引理 3（$\delta$ 大的部分平凡估计），仍得 $xe^{-c\sqrt{\log x}}$ 的界。
* **原方向的 T2、O1′.** 它们估计的是进程偏差 $\sum_{n\equiv A\,(q)}-\frac1{\varphi(q)}\sum_{(n,q)=1}$，主项是单位中心。单位中心对 $e$ 求和后就是 185 中的 $M_\varphi$，由 178 (4) 给出任意对数节省。所以这两条路线也不需要与 Dd 的主项对接。
* **还没有严格化的部分.** T2（Polymath8a 定理 5.8 (iv) 的刚性版，068 §2.6 列出的三处待核），O1′ 与 O1gen 一类（带外层因子 $\rho$ 的单次 Poisson），以及 T2g。这些都在原方向，主项按上一条处理；剩下要写的是误差项。

## 4. 细网格复核（脚本在 scratchpad，未入库）

复跑 070 §5.3 的全 $b$ 构型检查，$(t,\eta_1)=(0.46,1/16)$，3 段剩余 1392 个，网格回到原来的 $N=800$。

| 设置 | 盖住 | 盖住者的 $\lambda_{\max}$ | 盖不住者的 $\lambda_{\max}$ | 时间 |
|---|---|---|---|---|
| $N=400$，至多 4 段（070） | 347 | $\ge0.4215$ | $\le0.4174$ | 约 80 秒 |
| $N=800$，至多 4 段 | 347 | $\ge0.4215$ | $\le0.4174$ | 约 150 秒（每遍） |
| $N=800$，至多 5 段 | 347 | $\ge0.4215$ | $\le0.4174$ | 约 870 秒 |

* 加不加 T2g 结果相同。边界例子仍是 $\alpha=0.0854$，$\lambda=(0.4174,0.2486,0.2486)$，坏分法 $b=[0.2375,0.2225]$。
* 至多 5 段的一遍只复查 4 段时盖住的 347 个（段数增加只会让盖住的变少）。347 个全部仍被盖住，所以 070 的结论（至多 347 个盖住，分界 $\lambda_{\max}\approx0.42$）在原网格与 5 段下都成立。6 段没有跑：$b$ 的片段越多，每段越短，越容易落进 T2 与 O1gen 的窗口，预计不会改变结论。

**修订（口径）。** 068 以来的基础路线 O2（镜像 Fouvry：左侧光滑片段作商，右侧作色散序列）把右侧短因子取成 $A^{\nu}$，理由是「$\mu(e)$ 也拆开」。这不对：对 $\mu(e)$ 用 Heath-Brown 恒等式时，所有 Möbius 片段都 $<A^\nu$ 的项里 $e$ 是一个光滑变量，右侧短因子只能是 $e$ 本身。在 $(0.46,1/16)$、3 段时，有 108 个构型只在取 $A^\nu$ 时被 O2 盖住。改正后的扫描（脚本在 scratchpad/c072，网格 $N=200$、至多 4 段）：
* 基础路线里 O2 的右侧短因子取 $e$；$b$ 的片段若 $\ge A^\nu$，可以作更短的右侧短因子（依赖 $b$ 的分法）；
* Fouvry 的 $R$ 除了 $b$ 本身，还可以取 $b$ 的片段之积（乘 $e$ 或不乘），只要落在窗口里；
* 加入 066 的除数换位（$b$ 的一个光滑片段作商，$R\in\{e,f,ef\}$）；O1d 并入基础路线。

结果：$(0.44,1/16)$ 盖不住的仍是 81 个，$(0.46,1/16)$ 盖不住的仍是 1045 个，分界（$\lambda_{\max}\ge0.4215$ 盖住、$\le0.4174$ 盖不住）与边界例子都不变。O2 丢掉的构型都被别的路线接住了，所以 070 与本条的结论不受影响，只是口径要按这里的写法。

## 5. G-T3c：本轮排除的路（草算）

1. **用 RH 做出 $\mu(e)$ 的抵消。** 对 $n$ 与小素数互素的情形（$I_1$ 上 $P^-(a)>U$），有精确展开
   $$\sum_{e\mid A-n}\mu(e)\psi(e)=\sum_{e^*}\frac{\mu(e^*)R(e^*)}{\varphi(e^*)}\sum_{\chi^*\bmod e^*\ \text{本原}}\bar\chi^*(A)\chi^*(n),\qquad R(e^*)=\sum_{(e',e^*A)=1}\frac{\mu(e')}{\varphi(e')}\psi(e^*e').$$
   * RH 给出 $R(e^*)\ll(E/e^*)^{-1/2+\varepsilon}$，平凡特征的一项因此有幂节省。
   * 但导子 $e^*\asymp E$ 的特征占主导，那里 $R(e^*)=O(1)$。每个这样的特征，模 $b$ 的部分用 GRH 只能给出 $B\sqrt A$，合计回到 $BE\sqrt A=A^{w+1/2}$。
   * 所以要得到对 $e$ 的平方根抵消，必须在 $\chi^*$ 上有抵消，而那正是模 $be$ 的原问题。这说清了 070 §6.3 第 4 条「GRH 用不上」的原因。
2. **δ 方法（Duke–Friedlander–Iwaniec 的二次除数问题）。** 固定 $D=az_1$ 与 $e$，把 $Dz_2z_3+egf=A$ 看成四元二次型。对模数 $q\le\sqrt A$ 补全，只用 Weil 时，每个 $(D,e)$ 的误差约 $A^{3/4}$，而主项是 $A/(De)$。需要 $De<A^{1/4}$，但硬核里 $D\ge A^{0.3}$。
3. **改用 Vaughan 恒等式。** 不再有 Type III，但 Type II 盒子要求左侧某个子积落在 T2 窗口里。在 $(0.46,1/16)$、外层为 $b$ 时窗口只有 $(0.46,0.475)$，大多数盒子落不进去，比 Heath-Brown 分解差得多。
4. **只用 Weil 的单次计数已经用尽。** 自由商与模数必须在同一侧，计数变量在另一侧。计数变量有两个时就是 Dgen 族（§3.3），已全部用上。计数变量有三个时，完全和是 $\mathrm{Kl}_3$，只用 Weil 拿不到节省。要再前进，就必须对模数平均 Kloosterman 和（070 §6.3 第 1 条），目前只有谱方法能做到。
5. **用上 $\mu(e)$ 的符号（070 §7 第 3 条）不成立。**
   * 由 184 第 53 行：$c$ 没有 $\le F_b$ 的素因子时（$F_b^2>U$），$\sum_{e\mid c,\,F_b<e\le U}\mu(e)=-\#\{e\mid c:\ e\in(F_b,U]\ \text{素数}\}$。
   * 合数 $e\in(F_b,U]$ 必有 $\le\sqrt U<F_b$ 的素因子，只在 $c$ 有小素因子时出现。所以占主要质量的是素数 $e$，那里 $\mu(e)=-1$，不变号。
   * 记 $\mathrm{err}(e)$ 为固定 $e$ 时的误差，则 $\sum_e\mu(e)\mathrm{err}(e)$ 中素数 $e$ 的部分就是 $-\sum_e\mathrm{err}(e)$。主项对 $e$ 的抵消（引理 3）是素数 $e$ 与合数 $e$ 的主项互相抵消；误差项得不到任何来自符号的帮助，只能逐个 $e$ 估计，或者把 $e$ 当模数做平均。
6. **盖不住的构型的本来面目。** 以 §4 的例子为准：左侧 $u\cdot z_1z_2z_3$（$u$ 为素数，$z_i$ 光滑），右侧 $e\cdot g_1g_2\cdot f$（$b=g_1g_2$ 两个光滑片段，$f$ 光滑）。固定 $(u,e)$ 后，要数的是
   $$uN_1+eN_2=A,\qquad N_1=z_1z_2z_3,\quad N_2=g_1g_2f,$$
   各因子在各自的二进盒里。这是带伸缩系数的 $\tau_3$ 盒与 $\tau_3$ 盒的二元加法问题；$b$ 只有一个光滑片段时是 $\tau_3$ 盒与 $\tau_2$ 盒。单个 $(u,e)$ 的渐近即使允许谱方法也是公开问题。（更正，见 072 第 5 节：固定非零 $h$ 的 $d_3,d_3$ 相关已有首项，见 codex/018 引的 Walsh 预印本，但误差只有对数节省、$h$ 固定；本题是反射关系，平移 $A\asymp X$，还带伸缩系数，不在其中。原写法「对单个 $h$ 没有渐近」有误。）本题多出来的只有对 $u$（约 $A^{\alpha}$ 个素数）与 $e$（约 $A^{\eta_1}$ 个）的平均，而且由第 5 条，对 $e$ 的平均不带可用的符号。所以 G-T3c 等价于：对伸缩系数平均的 $\tau_3$ 相关有幂节省，且只用 Weil。草算，待核。
7. **移动 L 与 H 的分界不解决问题。**
   * 184 允许 $\varepsilon\in(0,1/64)$；$\varepsilon\to1/64$ 时 $B_2\to A^{29/64}$，L 段只剩 $t\le29/64$，$w\le33/64$。
   * 但 $\mathcal H$ 的 $a$ 不要求粗糙，粗糙的 $a$（$P^-(a)>A^{0.06}$）仍在其中，权为 $T(a)=-1$。按 $\sum1/a$ 计，粗糙 $a$ 的质量与全部 $a$ 的带权质量同阶，不能忽略。
   * 由 178 (1)，$\mathcal H$ 的临界导子是 $bd$，$d\in(U/Y^2,U]$，即 $e\approx U$，正是 L 段最坏的 $\eta_1=1/16$。Dd 的条件 $\tfrac32(1-\lambda_z)+\mu+\eta_1<1$ 不含 $t$，而 T2 与 O1gen 的窗口随 $w$ 变大而变窄。
   * 所以下移分界只是把同一个硬核从 L 搬进 $\mathcal H$，并让它碰到更大的 $w$。

## 6. 下一步

* F1 继续：写 O1′、O1gen 一类与 T2 的误差项。主项已按 §3.3 处理。
* G-C7（下一条的主要工作）：把 Dd、Dgen 族、O1gen 与 066 的两个方向的商形式窗口放在一起，扫描 $\mathcal H$（$e\approx U$，$t\in(15/32-\varepsilon,1/2]$）。由 §5 第 7 条，$\mathcal H$ 里粗糙 $a$ 的行很可能是全题最大的硬核，必须先量出来。
* G-T3c：按 §5 第 6 条的表述，查对伸缩系数平均的除数相关有没有只用 Weil 的结果（Matomäki–Radziwiłł–Tao 对移位平均的方法能否改成对伸缩平均）。
* G-C9（刚性 $e$ 的质量）仍待做。

## 附：本条用到的标准事实

* Weil–Estermann 界：素数模数由 Weil 给出，素数幂由 Estermann 的初等计算给出，一般模数用 Kloosterman 和的扭积性与中国剩余定理（070 §4.2 第 4 步用的是同一个界）。
* Möbius 部分和：素数定理的 de la Vallée Poussin 误差项 $M(y)\ll ye^{-c_0\sqrt{\log y}}$。
* Duke–Friedlander–Iwaniec, A quadratic divisor problem, Invent. Math. 115 (1994)（凭记忆，只用了方法的轮廓，§5 第 2 条的误差量级是我的估算）。
