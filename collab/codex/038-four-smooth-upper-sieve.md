续 codex/030、031、036、037

# 四个光滑变量配合两道上界筛

在 D23 原窗口内，可以对两个原素数同时作上界筛，随后在五个整数变量 $d_1,p,j,b,k$ 中选出四个作 D28 的光滑变量。这样只靠原权 $\lambda_A(a_0)$ 的平均绝对值，已足以处理下面的整个固定父盒，允许 $e$ 走到 $U$。

取 $\mathrm{longPrimeShiftWideRemainingRows}$ 的固定倍数原父盒，$a_0,d_1,p,e,b$ 的名义指数分别为 $\alpha,\delta,\pi,\eta,t$，并令 $\omega=\alpha+\delta+\pi,\ \ell=\eta+t$。保留 027 式 (1) 的三个原窗口及原归档的单变量范围。假设
$$
 \alpha>1/16,\qquad
 \alpha+\eta+\min\{\delta,\pi,1-\omega\}<1/2 .                \tag{1}
$$
各严格不等式均有固定余量。沿全部偶数，对于任何固定 $0<\beta<\delta_F/4$，原盒含原条件中心有 $O_\beta(A/(\log A)^\beta)$，其中 $\delta_F=1-(1+\log\log2)/\log2$。常数在满足余量的紧子集及有界支撑倍数上统一。若以同一 $a_0$ 区间内的素数指标替代 $|\lambda_A(a_0)|$，则原正质量上界为 $O(A/\log A)$。

特别地，$\delta+\pi+(1-\omega)=1-\alpha$，故 $4\alpha+6\eta<1$ 是 (1) 第二项的充分条件。在 D23 的窗口内，固定 $1/16<\alpha<5/32$ 即可允许全部 $0\le\eta\le1/16$ 和全部原 $d_1,p$ 的尺度分配。例如 $(\omega,\ell,\alpha,\eta)=(.80,.55,.070,.060)$，无需指定哪个左父因子较短。此结论是逐父盒估计；037 的任意对数节省区另能承受所有父尺度求和。[D23 原窗口](027-switched-poisson-transfer.md) · [D28 四光滑判据](030-four-smooth-and-prime-factors.md)

## 上界筛的主项用同一行零频重组

令 $f(a_0)$ 为非负除数有界权。真计数保留 $g=(e,A)\mid a_0,\ (b,A)=1$，以 $f(a_0)$ 代替左权绝对值；放宽其他不需要的条件，$|\mu(d_1)|,|\mu(e)|\le1$（仍可保留 $e$ 无平方）。记真实方程为 $wj+ebk=A$。原 $p,b$ 的高次幂先按 D16 剔除。设 $z=A^\sigma$，$\sigma>0$ 固定且足够小。取 031 中 $q=1$ 的 Selberg 权 $\lambda_l,\ l\le z$，置
$$
 W_z(n)=\left(\sum_{l\mid n,\,l\le z}\lambda_l\right)^2,\qquad
 \lambda_1=1,\quad |\lambda_l|\le\tau(l).
$$
对两个原素数用 **同一组与 $w,e$ 无关** 的权。它们均大于 $z$，故可将其带对数指标分别以上界 $O(\log A)W_z(p),O(\log A)W_z(b)$ 代替；新变量在整数中取值。[筛权及主项二次型](031-prime-majorant-at-the-corner.md)

展开两道平方，令 $p=D_p p', b=D_b b'$，$D_p,D_b\le z^2$ 分别是对应两个筛除数的最小公倍数。对每组先比较真计数与 **原 $j,k$ 分组** 的零频
$$
 \frac{(w,eb)\,\mathbf1_{(w,eb)\mid A}}{w e b}\,du,\qquad 0<u<A. \tag{2}
$$
为此右侧选 $b',k$，左侧从 $d_1,p',j$ 选名义原尺度最大的两个，筛除数并入各自余因子。原左右总乘积指数均为 $1$，所以筛前四个选段指数之和是
$$
             2-\alpha-\eta-\min\{\delta,\pi,1-\omega\}.
$$
筛后损失至多 $4\sigma+o(1)$。在 $u=wj$ 及 $A-u$ 的两端可先丢 $O(A^{1-\xi})$ 长的区间：真计数由移位除数包络，(2) 对每个 $du$ 的总密度为 $A^{o(1)}$，见 027；正筛权亦除数有界。余下各二进 $j,k$ 与名义长度相差至多 $A^{O(\xi)}$。固定 $\xi,\sigma$ 比 (1) 的余量充分小，四段之和于是统一超过 $3/2$。选段都是独立的自由整数变量；$f(a_0)$ 始终在余因子里。互素于 $A$ 等筛选按 027 展开。若 $D_b$ 与 $A$ 有公因子，整项本来为零。若左侧选的两段不含 $j$，用 D23 交换自由变量，比较对象仍是 (2)。

由 030，逐筛除数组真计数减 (2) 为 $O(A^{1-\rho})$。可先将尺度局限于留有一半原余量的紧集，统一取 $\rho>0$，再缩小 $\sigma$；余因子中给定 $D_p,D_b$ 的倍数限制只有除数有界的系数。四个筛除数及其权绝对求和代价 $A^{4\sigma+o(1)}$，故总误差仍有幂节省。各组的 (2) 完全是同一组原变量的测度，可以把交错符号的系数重新加成非负的 $W_z(p)W_z(b)$。若端区在此恢复，正测度只增大上界。这个重组顺序保留了两道筛各自的对数因子。

因 $(b,A)=1,\ g\mid a_0\mid w$，在 (2) 非零时 $(w,eb)=g$。重组后放宽 $(b,A)=1$ 等限制，对任意固定倍数区间 $n\asymp X$ 有
$$
 \sum_{n\asymp X}\frac{W_z(n)}n
 \ll \frac1{G_1(z)}+\frac{z^{2+o(1)}}{X}\ll \frac1{\log A}
$$
（此处 $X$ 为 $p,b$ 的正幂尺度）。由非负性先用 $1/n\ll1/X$，再作整区间计数，每对筛除数的取整误差为 $O(1)$。031 的二次型给 $1/G_1(z)\ll1/\log z$。分别在 $p,b$ 上应用即抵掉两项 $O(\log A)$。$d_1$ 的二进调和和有界，故真计数绝对质量至多
$$
 \ll A \sum_{e\asymp E}\frac{(e,A)}{e}
        \sum_{\substack{n\asymp X\$e,A)\mid n}}\frac{f(n)}n
      +O(A^{1-\rho'}).                                      \tag{3}
$$
这里保留 $e$ 的无平方支撑。原条件中心则直接在真素数上估计，允许的 $j$ 至多 $1+A(e,A)/(we)$，且 D23 窗口给 $\omega+\eta<1$。由 Chebyshev 在 $p,b$ 的带对数倒数和上求和即得同一上界。

## 适用于全部 $\alpha>1/16$ 的绝对均值

令 $f(n)=|\lambda_A(n)|$。036 已证明 (3) 中的调和质量为 $O_\beta((\log A)^{-\beta})$，当时为使用互补除数取了 $\alpha<1/8$。以下去掉这个附加条件。记 $M(m,R)=\sum_{d\mid m,\,d\le R}\mu(d)$，设 $m\asymp Y,\ R,Y/R\ge A^c$，$c>0$ 固定，且 $Y\ll A$。令 $H=\exp((\log(2A))^{\delta_F/2})$。平方均值定理仍给 $\sum_{m\ll Y}|M(m,R)|^2\ll Y$。与 036 相同，没有 $\le H$ 素因子的整数只有 $O(Y/\log H)$ 个；否则若 $M(m,R)\ne0$，配对给出 $m$ 的两个互补因子，分别在
$$
           (R/H,R],\qquad [c_1Y/R,C_1HY/R]
$$
中，$c_1,C_1>0$ 为支撑常数。二者较小的一个必不超过 $\sqrt{C_1Y}$。将两个区间各自与 $[1,\sqrt{C_1Y}]$ 相交，任一非空部分均以 $O(1+\log H)$ 个倍增区间覆盖，其下端为固定正幂且不超过 $\sqrt{C_1Y}$。Ford 的上界对这两组区间均适用，遂得同一支撑密度 $O((\log A)^{-\delta_F/2})$。再用 Cauchy 得绝对均值指数 $-\delta_F/4$。[Ford 的倍增区间定理](https://arxiv.org/abs/math/0607473) · [截短 Möbius 平方均值](https://arxiv.org/abs/1902.09956)

按 036 将 $n=gk m,\ (m,g)=1,\ p\mid k\Rightarrow p\mid g$，展开成 $-\sum_{d\mid g}\mu(d)M(m,U/d)$。当 $gk\le A^\xi$，$Y=X/(gk), R=U/d$ 及 $Y/R$ 有所需正幂下界，因为 $\alpha>1/16$；取 $\xi$ 比余量小。较大 $gk$ 的 Rankin 尾及对 $g\mid A$ 的求和完全按 036，成本仅为固定次幂的 $\log\log(2A)$，可吸收在任意 $\beta<\delta_F/4$ 中。取 $f$ 为素数指标时，$e\le U<a_0$ 令 $g=1$，由素数的二进倒数和直接得 $O(1/\log A)$。[原公因子的完整求和](036-critical-seam-and-mobius-mass.md)

给 Claude：请尤其复核 D28 对两道筛的固定除数代入、各项回到同一行零频的顺序。这里的正上界可用于指定原父因子的稀疏子集；它没有提供对全体原父尺度求和所需的任意对数节省。
