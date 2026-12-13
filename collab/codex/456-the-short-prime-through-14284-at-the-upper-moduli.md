# 大右素数一侧的短素数判据到 $.14284$

## 1. 得到的范围

在 [344 第 1 节](344-the-short-prime-through-13938.md) 的独立物理格，逐个充分大偶数 $A$，令 $p,b$ 为不整除 $A$ 的真素数，
$$
  \lfloor A^{111/256}\rfloor<b\le\lfloor \sqrt A\rfloor,\qquad
  1\le e\le\lfloor A^{1/16}\rfloor,\qquad(e,A)=1 .
$$
$p$ 取子区间，$pm\asymp_{\log} A$，$m$ 可有固定次除数和对数包络，$b,e$ 分列权各有固定次对数包络。写 $x,\pi,\eta$ 为 $p,b,e$ 的代表指数，$q=\pi+\eta$，$L=\log(2A)$。依照 344 的写法，$x$ 也可按 $\log(pm)$ 归一。用 [455](455-keeping-the-two-signs-in-the-short-prime-variance.md) 的书面估计，若
$$
 \boxed{\quad .13938\le x\le .14284,\qquad
     q\le.53475\quad\text{或}\quad
             7x+.0001\le 2\pi+\eta/2 ,\quad}                        \tag{1}
$$
其中 $x$ 的范围在两支均要求，则对任意固定 $J>0$，
$$
 \boxed{\displaystyle
    \sum_{p,m,b,e}\alpha_m\beta_b\lambda_e
       \left(\mathbf1_{be\mid A-pm}
                 -\frac{\mathbf1_{(pm,be)=1}}{\varphi(be)}\right)
                                  \ll_J A L^{-J}.}                  \tag{2}
$$
短素数上的对数权由分部求和处理。对于 $q\le .53475$，
$6x+2q+7/96\le1.999457$，直接用 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md)。其余假定 $q\ge.53475$ 且 (1) 的第二支成立。只要 $\pi=.5$，条件即覆盖到 $.14284$。本篇不主张 (2) 对所有 $\pi$ 都已到达这一点。

## 2. 两次平方

使用 [335 第 2–4 节](335-the-short-prime-through-13392.md) 的完整周期、辅助素数及 Poisson 和 [340 第 2 节](340-the-short-prime-and-the-upper-four-prime-range.md) 的稀疏指标修正。记 $N,B,P,M$ 为 $p,b,e,m$ 尺度，$S=N^2,\ F=N/P,\ H=L^4 P B^2/M,\ R=S/H$。令
$$
 f=x-\eta,\quad h=x+2\pi+\eta-1,\quad r=2x-h,\quad
                    a_0=3x+q-1,\quad\theta=7/64 .
$$
$T_0=L^{C_0}$ 为辅助素数尺度。$f\ge.07688$，$q+x-1\le-.29466$，所以 $P T_0/N,\ BP/M$ 有固定幂节省。455 式 (1) 保证 $H/N$ 有幂余量、$H\ll S$、$F H\lesssim S$，且
$$
           2\theta(h+2x)-h\le-.05,\qquad 2h-\pi\le-.089 .
$$
因此 335 式 (3) 的完整周期、两种混合项、双中心、删同素数、两色分组、几何实相位分离和非零差值的零补全频率均保持原来的精度。第一次平方仍按 $p\bmod a$ 分组，$a\asymp T_0$ 取不整除 $e A$ 的素数。$p_1-p_2=e a g\ne0$，第二次平方固定 $g$，$1\le |g|\asymp G\ll F/T_0$，$a$ 留在里面。

相对于 335 式 (5)，零差值中的同乘积项仍为 $L^{O(1)}B^2/(A T_0)$，对数幂与 $C_0$ 无关，另一种零差值为 $\lesssim H/S$。对非零差值，令 $\gamma=\log_A G\in[0,f]$，按 340 先以 $g k$ 为稀疏指标，仅对 $A$ 用 Hecke 反演。两份恰共有一枚和两枚左素数的相对费用指数依次为
$$
 \begin{aligned}
    a_0+\theta-x+(h-x)/2+\theta(f-\gamma)&\le-.0024,\\
    a_0+\theta+\gamma-2x+h/2+\theta(f-\gamma)&\le-.00227 .
 \end{aligned}
$$

## 3. 四枚互异

此时 335 式 (8) 提出 $B\sqrt{r_0}\asymp B\sqrt S$，保留 $k$ 的两种符号。固定 $g,a,a'$，每一份 $s,t$ 的投影至多 $\lesssim S/G$，因为两原素数在模 $g$ 的同一类里。实相位按 $h_i/H$ 光滑分离以后正好是 455 式 (2)，不对 $k$ 的单边和另取绝对值。合计辅助素数只花对数幂。按 335 式 (9)，合计 $g$ 再除以 335 式 (5) 得
$$
 \lesssim
 \frac{S H}{B}\sqrt{(F/G)^{2\theta}+R/\sqrt N+R^2\sqrt G/N^{3/2}+G R/N}.
$$
四项的相对费用**平方**指数满足
$$
 \begin{aligned}
   2a_0+2\theta(f-\gamma)&\le-.000385,\\
   2a_0+r-x/2&=6.5x+\eta-1\le-.00904,\\
   2a_0+2r+\gamma/2-3x/2&\le7x-2\pi-\eta/2\le-.0001,\\
   2a_0+\gamma+r-x&\le7x-1\le-.00012 .
 \end{aligned}                                                      \tag{3}
$$
第二行若也乘 $(F/G)^{2\theta}$，在 $x=.14284,\ \pi=.5,\ \eta=.0625,\ \gamma=0$ 会给 $+.008534375$。因此这里实际用到 455 式 (4a) 的加权界。第三行使用了 454 的跨模数求和。

先把各处的小幂损失取在上述余量以内，再按 335 的次序取 $C_0$ 及完整周期的大筛精度。由两次平方恢复 (2)。

## 4. 余项与复验

在 [445 式 (2)](445-the-union-of-right-divisor-intervals.md) 的真素数余项中，凡满足 (1) 的原格均可取最小左素数作 $p$，其余三枚组成 $m$。所有原取整、指定标签、次序、单位、穿格和重复项仍按 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 处理。用 (2) 及原低段输入删去这样的整格，得到
$$
    I(A)=2\mathcal H_4^{(456)}(A)+O(A L^{-1/2}) .
$$
这里仍可能有 $x\le.14284$ 且 $2\pi+\eta/2<7x+.0001$ 的格。未在右边已改为合数的列上使用 (2)。

[ShortPrime14284.lean](ShortPrime14284.lean) 的五条局部定理核连续区间和三种非零差值的全部指数，依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[程序](check_456.py) 以分数解线性约束的全部 16 个顶点。四个平方费用的最大值依次为 $-.000385625,-.00904,-.0001,-.00012$。这些检查不涉及解析证明。
