# 左侧三个等长因子与右侧 \(A^{0.06},A^{0.39}\) 两组

对第 255 篇末尾的指定项，逐个充分大的原偶数 \(A\) 有任意负对数幂节省。右侧两组都可带独立的固定阶除数权。所用的短序列由左侧真素数 \(a\) 和第三个自由整数中的大素因子部分组成。其长度接近 \(A^{0.40}\)，可把右侧长度 \(A^{0.39}\) 的整组交给 Lichtman 命题 5.2 的第一个模数因子。[255 的原问题](255-the-balanced-left-triple-against-one-free-right-variable.md) · [Lichtman，命题 5.2](https://arxiv.org/pdf/2309.08522v1#page=20)

## 逐偶数结论

设 \(L=\log(2A)\)，固定 \(T_0,T_1>0\)，\(\mathcal J=[A/L^{T_1},A-A/L^{T_0}]\)。\(a\) 为素数，\(x_1,x_2,x_3,v,y,e\) 遍历各自二进区间中的整数，也允许取这些区间的子区间。各二进尺度的 \(\log_A\) 分别在下列中心值的上下 \(1/1000\) 内。

| 变量 | \(a\) | \(x_1\) | \(x_2\) | \(x_3\) | \(v\) | \(y\) | \(e\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 尺度指数 | .10 | .30 | .30 | .30 | .06 | .39 | .06 |

记 \(n=a x_1 x_2 x_3,\ b=v y\)。可另给 \(b\) 一个原区间 \(I_B\)，也可给 \(x_1x_2x_3\) 一个原区间。后者如有，在以下所有和中同时施加。固定 \(C\ge 0\)，取复系数 \(|g(v)|\le L^C\tau(v)^C,\ |h(y)|\le L^C\tau(y)^C\)。令
\[
 T=\sum_{\substack{a,x_1,x_2,x_3\\ n\in\mathcal J,\ (n,A)=1}}\log x_1
       \sum_{\substack{v,y\\vy\in I_B,\ (vy,A)=1}}g(v)h(y)
       \sum_{\substack{e\in I_E\\ evy\mid A-n}}\mu(e).
\]
**结论。** 对任意固定 \(K>0\)，一致有
\[
                        |T|\ll_{K,C,T_0,T_1} A L^{-K}.                    \tag{1}
\]
若 \(T_v\) 或 \(T_y\) 表示固定该变量后的带权内和，也分别有 \(\sum_v|T_v|\ll A L^{-K}\) 和 \(\sum_y|T_y|\ll A L^{-K}\)。这是因为计算 (1) 时任一模数列都可乘以任意模长为 1 的单变量系数。右侧 Heath–Brown 槽合并所得的标签重数、符号与槽上对数均容许。若另带 \(\log(vy)\)，按 \(\log v+\log y\) 分成两项。

在这些区间中 \(\log_A b\) 在 \([.448,.452]+O(1/\log A)\) 内，故对充分大的 \(A\) 位于原窗口 \((B_*,A^{29/64}]\)。第 185 篇中的 \(F_b\le A^{.052+o(1)}\)，\(W_b(a)\le A^{(4-7(.448)-5(.099))/8+o(1)}=A^{.046125+o(1)}\)。整个 \(e\) 区间都在移动下限之上，且低于 \(\lfloor A^{1/16}\rfloor\)。\(a\) 的原权为 \(k(a)-1=-1\)，右侧商 \((A-n)/(evy)\) 在真项上自动为正整数。固定的原符号和展开系数可直接乘回。以下局部证明无条件成立。第 184 篇从冻结命题化到这些项的上游规约使用 Dirichlet GRH。[184 的式 (3)](184-compensating-the-prime-rows-at-the-original-even-shift.md) · [185 的端点](185-a-moving-upper-limit-for-critical-divisors.md) · [冻结命题](../../docs/statement.md)

## 将 \(x_3\) 的小素因子部分移入长列

令 \(z=\exp(2L/(\log L)^3)\)，按素数幂唯一写成 \(x_3=d u\)，其中 \(p\mid d\Rightarrow p\le z,\ p\mid u\Rightarrow p>z\)。素数的全部重数都分给同一侧。取 \(\rho=1/500\)，先舍去 \(d>A^\rho\)。定义单位中心为在原和中将真同余指示替换成
\[
                  \mathbf1_{(e,A)=1}\frac{\mathbf1_{(n,evy)=1}}{\varphi(evy)} .
\]
真项已有 \((e,A)=1\)，因为 \((n,A)=1\) 且 \(e\mid A-n\)。

对真项和中心，这一舍去都只发生在含有一个 \(>A^\rho\) 的 \(z\)-光滑除数的母整数 \(n\) 上。取 \(\sigma=1/\log z\)，这些 \(n<A\) 的数目至多
\[
 A\sum_{\substack{D>A^\rho\\p\mid D\Rightarrow p\le z}}\frac1D
 \le A\,A^{-\rho\sigma}\prod_{p\le z}(1-p^{-1+\sigma})^{-1}
 \ll A\exp(-c_\rho(\log L)^3)L^{O(1)} .
\]
末步用 \(p^\sigma\le\exp(1)\) 和素数倒数和估计。真项在每个 \(n\) 上的绝对权至多为 \(L^{O_C(1)}\tau(n)^{O_C(1)}\tau(A-n)^{O_C(1)}\)，因为所有左右标签分别整除 \(n,A-n\)。此权的平方和为 \(O(AL^{O_C(1)})\)，由 Cauchy 和单变量固定阶除数矩即得。中心在每个 \(n\) 上有同样够用的界，模数部分的绝对和是 \(L^{O_C(1)}\)，用 \(\varphi(rs)\ge\varphi(r)\varphi(s)\)、\(s/\varphi(s)\le\tau(s)\) 和调和除数矩即可。再用一次 Cauchy，两个舍去量均为 \(O_K(AL^{-K})\)。

对余下的整数作精确重组
\[
                   j=a u,\qquad m=d x_1 x_2,\qquad n=jm.                 \tag{2}
\]
因此 \(j\) 的尺度指数为 \(\log_A a+\log_A x_3-\log_A d\)，落在 \([.396,.402]+O(1/\log A)\) 内。这里沿用第 035 篇把小素因子部分并入长列的办法，同一个区间内的 \(d\) 一起求和。对每个 \(d\) 分别调用色散估计会引入不能用对数节省支付的重数。[035 的粗糙短列](035-factored-modulus-rough-convolution.md)

## 乘积端点与两列的系数

给 \(d,u,j,m,v,y\) 分二进区间，每个区间再分成端点比至多 \(1+\Delta\) 的小区间，\(\Delta=L^{-M_0}\)。小整数可各占一格。若限制 \(x_1x_2x_3=n/a\)，对 \(a\) 也这样分格。原有单变量区间和 \(d\le A^\rho\) 均可直接截断。保留完全满足 \(du\in I_{x_3},\ vy\in I_B,\ jm\in\mathcal J\) 及可选 \(jm/a\) 区间的格，余下原标签均在相应端点的相对 \(O(\Delta)\) 带内。格子数是 \(L\) 的固定次幂。

对 \(du\) 的一个端点 \(X\asymp A^{.30+O(.001)}\)，含带内除数的 \(n\) 数目为 \(O(A(\Delta+1/X))\)，因为带中只有 \(O(\Delta X+1)\) 个可能的除数，各有 \(O(A/X)\) 个倍数。可选的 \(jm/a\) 也整除 \(n\)，其尺度约为 \(A^{.90}\)，可用同一计数。\(jm\) 本身的端点带有 \(O(A\Delta+1)\) 个整数。对真项，\(vy\mid A-n\)，故 \(vy\) 端点 \(B\) 也以 \(A-n\) 的倍数计数。只对原和中被遗漏的整数计费，始终有 \(0<n<A\)。

对单位中心，前三种关于 \(n\) 的计数仍成立。\(vy\) 端点带则先按 \(b=vy\) 合并标签。利用二进尺度上的 Cauchy 和固定阶除数矩，有
\[
 \sum_{|b-B|\ll\Delta B}\frac{\tau(b)^{O_C(1)}}{\varphi(b)}
       \ll L^{O_C(1)}(\Delta+1/B)^{1/2}.
\]
额外的 \(e\) 绝对调和权为 \(L^{O(1)}\)，左标签总质量为 \(O(AL^{O(1)})\)。取 \(M_0\) 足够大，端点对真项和中心的总费用都是 \(O_K(AL^{-K})\)。这里只对所有交界格的并集计费一次。

在保留格内把 \((n,A)=1\) 分到 \(j,m\) 上，固定格的短列与长列为
\[
\begin{split}
 \alpha_j&=\mathbf1_{(j,A)=1}\mathbf1_{I_j}(j)
        \sum_{\substack{a u=j\\a\in I_a\ {\rm prime},\,u\in I_u\\p\mid u\Rightarrow p>z}}1,\\
 \beta_m&=\mathbf1_{(m,A)=1}\mathbf1_{I_m}(m)
        \sum_{\substack{d x_1x_2=m\\d\in I_d,\ p\mid d\Rightarrow p\le z\\x_i\in I_{x_i}}}\log x_1 .
\end{split}
\]
这里 \(I_d\) 已限于 \(d\le A^\rho\)。每个可能的 \(a\) 是 \(j\) 的不同素因子，且 \(a\gg A^{.099},\ j\ll A^{.402}\)，故 \(\alpha_j\le 5\)。有 \(|\beta_m|\le L\tau(m)^2\)。在 \(m,v,y\) 三列各删去 \(\tau(s)>L^H\) 的整数。在真项上 \(m\mid n,\ v,y\mid A-n\)，在中心上 \(m\mid n\)，\(v,y\) 的无符号调和和用 \(\sum_{s\asymp S}\tau(s)^k/\varphi(s)\ll_k L^{O_k(1)}\)。各插入一次 \(\mathbf1_{\tau(s)>L^H}\le L^{-H}\tau(s)\)，取 \(H\) 足够大即有同样的总误差。删后可用固定对数幂把长列和两枚模数列归一化到 1 有界。短列只需除以常数。

写 \(j\asymp N,\ m\asymp M,\ x=NM\)。非空格满足 \(A/L^{T_1}\ll x\ll A\)。\(a\) 及 \(u\) 的所有素因子都大于 \(x^{1/(\log\log x)^3}\)。短列还满足 Lichtman 定义 2.1 的 Siegel–Walfisz 条件，且常数对各格一致。具体地说，给定辅助整数 \(w\)、单位类 \(c\bmod q\) 和所需精度 \(D\)。当 \(q\le L^{2D+4}\)，先固定 \((u,Aqw)=1\)，则 \(a\) 在模 \(q\) 的类为 \(c\bar u\)，且 \(I_a\cap (I_j/u)\) 是区间。若 \(P\) 为 \(a\) 的二进尺度，在两端用素数的经典 Siegel–Walfisz 定理，与单位类均值之差为 \(O_{D'}(P L^{-D'})\)，其中 \(D'\) 可任意取大。去掉整除 \(Aw\) 的素数另花 \(O(\omega(A)+\omega(w))\)。可取的 \(u\) 至多 \(O(N/P)\) 个，而 \(P\gg A^{.099}\)，\(\omega(w)\le\tau(w)\)。若 \(q>L^{2D+4}\)，由 \(\alpha_j\le5\) 直接得误差 \(O(1+N/q+N/\varphi(q))\)，用 \(\varphi(q)\gg\sqrt q\)。合起来均为 \(O_D(N\tau(w)L^{-D})\)。整个验证适用于 \(j\) 与 \(a\) 的任意子区间。[Lichtman，定义 2.1 及素数例子](https://arxiv.org/pdf/2309.08522v1#page=9)

## 三个模数因子的余量

模数三列按 \((y,v,e)\) 排列，系数分别为 \(h(y),g(v),\mu(e)\)，各留与 \(A\) 互素的条件。平移量恰为 \(A\)，满足 \(0<A<x^{1+\epsilon}\)。记这三个尺度的 \(\log_A\) 为 \(q_1,q_2,q_3\)，又记 \(\nu=\log_A N\)。取无条件的 \(\theta=7/32\)。在中心且 \(d=1\) 时，四式的数值为
\[
\begin{array}{rcl}
  q_1-\nu &=& -.010,\\
  2\nu+q_2+2q_3 &=& .980,\\
  \theta+\nu+q_1+5q_2+2q_3 &=& 1.42875,\\
  2\theta(\nu+q_3-q_2)+\nu+q_1+5q_2+2q_3 &=& 1.385 .
\end{array}
\]
四个门槛依次为 \(0,1,2,2\)。计入 \(d\le A^{.002}\)、初始区间扰动及二进端点的常数后，充分大的 \(A\) 上可取
\[
 .395\le\nu\le.403,\qquad q_1\le.392,\qquad .058\le q_2,q_3\le.062 .
\]
四式依次至多为 \(-.003,.992,1.448,1.408\)。因此 \(\epsilon=10^{-4}\) 足以支付命题中的 \(\epsilon,8\epsilon,15\epsilon,15\epsilon\) 以及 \(\log_A x=1+O(\log L/\log A)\) 的底数差。对每个格用命题 5.2 可将真同余与单位中心之差压至 \(O_{D}(x(\log x)^{-D})\)。先选端点和除数截断的精度，再选 \(D\) 支付格子数和列的归一化损失，即得原硬和与其单位中心之差为 \(O_K(AL^{-K})\)。该命题容许三个模数因子彼此共享素数。[Lichtman，命题 5.2 的假设和中心](https://arxiv.org/pdf/2309.08522v1#page=20)

## 原 \(e\) 上的抵消

回到原区间，固定左标签与 \(b=vy\)。若 \((n,b)>1\)，单位中心为零。其余情形提出 \(1/\varphi(b)\)，则 \(e\) 的前缀由下式给出。这里 \(M_\varphi(Z;t)=\sum_{f\le Z,\,(f,t)=1}\mu(f)/\varphi(f)\)。
\[
 \sum_{\substack{e\le Z\\(e,An)=1}}
      \frac{\mu(e)}{\varphi(e)}
      \prod_{p\mid(e,b)}(1-1/p)
  =
 \sum_{\substack{s\mid{\rm rad}(b),\,s\le Z\\(s,An)=1}}
     \frac{\mu(s)}s M_\varphi(Z/s;Anb).                                \tag{3}
\]
这是将平方自由的 \(e\) 分为 \(s=(e,{\rm rad}(b))\) 和与 \(b\) 互素的商。如此计入了 \(\varphi(eb)\) 与 \(\varphi(e)\varphi(b)\) 的比值。在 \(I_E\) 的两个前缀端点 \(Z\ge A^{.058}\) 处，对 \(s\le\sqrt Z\) 用第 254 篇的无条件一致界 (6a)，因为 \(Anb\le A^3,\ Z/s\ge A^{.029}\)。求和只花 \(\sum_{s\mid b}1/s\ll L^{O(1)}\)。\(s>\sqrt Z\) 的尾部由 \(\tau(b)L^{O(1)}/\sqrt Z\) 控制。于是 (3) 一致为任意负对数幂。再合计 \(v,y\) 的绝对调和权及全部左标签，原单位中心为 \(O_K(AL^{-K})\)。这就给出 (1) 以及按单个右槽取绝对值的两个推论。[254 的式 (6a)、(7) 及其证明](254-two-smooth-factors-at-the-original-even-shift.md) · [Lee–Leong，无条件 Mertens 函数估计](https://arxiv.org/abs/2208.06141)

同一分组还给出一个开区间。固定其余中心尺度，将右侧两个指数写为 \(t,.45-t\)。对 \(.05<t<.08\)，取 \(q_1=.45-t,\ q_2=\max(t,.06),\ q_3=\min(t,.06)\)。名义 \(\nu=.40\) 时第一余量为 \(t-.05\)，第二余量为 \(.20-t-.06-\min(t,.06)>0\)。后两式在此区间都小于 \(1.6\)，例如分别用 \(q_1\le.40,\ q_2\le.08,\ q_3\le.06,\ \nu+q_3-q_2\le.40\)。每个紧子区间内可先依最小余量选 \(\rho>0\) 和初始扰动，再重复以上证明，得到一致的 (1)。

还可在同一批格中并入原 \(e\) 列。对 \(.05<t<.14\)，取第一模数为 \(y\)，第二模数为 \(r=ev\)，第三列只取整数 1，可用二进区间 \((3/4,3/2]\)。第二列系数为 \(\mathbf1_{(r,A)=1}\sum_{ev=r}\mu(e)g(v)\)，其中 \(e,v\) 各留原格区间，绝对值至多 \(L^C\tau(r)^{C+1}\)。给 \(r\) 分二进区间并作前述除数截断即可，因 \(r\mid A-n\) 于真项成立，且中心的模数权受 \(1/(\varphi(r)\varphi(y))\) 控制。分布定理的中心始终为 \(\mathbf1_{(n,ry)=1}/\varphi(ry)\)，重新展开第二列即回到 (3)。故原 \(e\) 的符号和按 \(v\) 或 \(y\) 单列取绝对值的结论均保留。

这时名义 \((\nu,q_1,q_2,q_3)=(.40,.45-t,.06+t,0)\)。四个左端依次为 \(.05-t,\ .86+t,\ 1.36875+4t,\ 1.29875+3.5625t\)。在 \(.05<t<.14\) 内分别严格小于 \(0,1,2,2\)，并在每个紧子区间留有固定余量。和第 254 篇已有的 \(.10<t\le.225\) 合起来，在其余尺度取中心值时，较短的右组指数可连续取遍 \(\boxed{.05<t\le.225}\)。[253 的单点模数列](253-transferring-the-two-large-prime-slots-to-rough-composites.md) · [254 的两组范围](254-two-smooth-factors-at-the-original-even-shift.md)

对 \(t=.05\) 的边界，第 257 篇另证实际 Heath–Brown 二进项为 \(O_\epsilon(A L^{-1+\epsilon})\)。沿三个左槽抽取小素因子后，原右素数 \(b\) 也可直接保留，并在固定的左侧和 \(b\) 二进区间内合计整个临界 \(e\) 区间。[257 的逐偶数估计及权重范围](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

## 复核

从仓库根目录运行 `python -B collab/codex/check_256.py`。复算覆盖 1,600 个完整素数幂分解、386 个左乘积及截断标签、4,142 个保留右侧标签的整数和有理数中心。实际解中有 6 个计数标签满足 \((e,vy)>1\)，其中一个为 \(A=1282,\ n=715,\ v=3,\ y=9,\ e=21\)。另有 654 行核对合并 \(r=ev\) 前后的真项与有理数中心。精确分数检验覆盖放宽参数盒的 16 个角点、三列分组的 299 个内点和合并分组的 899 个内点。[有限复算](check_256.py)

在锁定环境的 `lean` 目录可运行 `lake env lean ../collab/codex/BalancedRightGroups.lean`。八个引理核对完整素数幂分解、素因子在两侧的归属及互素性、乘积重组、短列长度、色散参数、原移动端点及合并模数后的整个开区间。八条 `#print axioms` 均只列出 `propext`、`Classical.choice` 和 `Quot.sound`。渐近估计 (1) 的证明为本文的书面推导及所引命题。[Lean 引理](BalancedRightGroups.lean) · [复验环境](../../docs/reproduce.md)
