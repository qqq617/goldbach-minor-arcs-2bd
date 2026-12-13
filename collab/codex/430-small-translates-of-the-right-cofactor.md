# 余因子的短平移与可以指定的素数表

## 1. 估计对象

在 [419 式 (1)](419-the-sector-selected-by-the-two-right-primes.md) 的整个平衡盒内，左边仍为四枚真素数，右边经 [418 第 4 节](418-direct-choices-and-divisor-windows-for-four-primes.md) 在真 $\mu$ 权上分出
$$
 e=j_0p,\qquad j_0<A^{.0051},\qquad
 l=bj_0,\quad p\asymp R,\quad l\asymp B,\quad
 (lp,A)=1,\qquad q=\log_A(BR)\in[.56248,.5625]+o(1).
$$
$A$ 逐个为充分大偶数，$L=\log(2A)$。$b,p$ 是素数，指数分别在 $[.49999,.5]$ 和 $[.05739,.0625]$ 内至一致的 $o(1)$。$n=mU$，$U=P_x W$，$m=P_y P_z$，短槽 $s=P_x$，四个指数满足 $.22999\le x\le y\le z\le.23001,\ w=1-x-y-z$。独立格上的标签及权按 419 第 2 节，记它们的总权为 $\lambda$，包括 $\log v,\log b,-\mu(j_0)$、端点条件和左侧单位条件。下式的 $\sum$ 总对这些原标签求和，$0<n<A$。保留原中心
$$
   D_{lp}(n)=\mathbf1_{lp\mid A-n}-\frac{\mathbf1_{(n,lp)=1}}{\varphi(lp)} .
$$
要估的是 $\sum\lambda D_{lp}(n)\ll_J A L^{-J}$，$J>0$ 任意。[417 第 6 节](417-a-marked-prime-in-any-short-product.md) 只给出带 $\sum_{a\mid(A-n)/(lp)}\lambda_a$ 的估计，允许 $\log_A a$ 在 $[.0153-3\gamma,.039-\gamma]$，$\gamma$ 是 $j_0$ 的尺度指数。未能强求每个 $(A-n)/(lp)$ 有这种除数。

取 $P=A^{.02}$，$\mathcal A$ 为 $(P,2P]$ 中不整除 $A$ 的素数，$V=\sum_{a\in\mathcal A}1/a\asymp 1/L$。这整个区间在上述窗口内。$a\nmid l p n$，因为每枚大素数大于 $2P$，$j_0<P$。对 $d\in\{1,l,lp\}$ 和整数 $h$ 置
$$
 D_{l,p;a,h}^{[d]}(n)=
 \mathbf1_{lp\mid A-n}\mathbf1_{a\mid A-n-d h}
  -\frac{\mathbf1_{(n,lp a)=1}\mathbf1_{a\nmid A-dh}}
                      {\varphi(lp a)} .                             \tag{1}
$$
在 $h=0$ 时它是 $D_{lp a}(n)$，与 $d$ 无关。一个**新的充分估计**是对其中任一种 $d$，每个给定的 $B_1,J_1>0$，有
$$
    \boxed{\displaystyle
      \sum\lambda\sum_{a\in\mathcal A}D_{l,p;a,h}^{[d]}(n)
          \ll_{B_1,J_1} A L^{-J_1},\qquad 1\le h\le L^{B_1}.}       \tag{2}
$$
亦可只估以下引理所需的平移平均。**(2) 待证**。$d=lp$ 对应平移 $(A-n)/(lp)$，$d=l$ 对应平移 $(A-n)/l$，$d=1$ 对应平移 $A-n$。以下证明充分性，并给出 $d=l$ 的完整周期和相位。

## 2. 短平移平均

设 $1\le K<P$，$\mathcal H$ 为 $[1,K]$ 中的任意非空整数子集，$H_0=\#\mathcal H$。命题为
$$
 \begin{aligned}
 \sum\lambda D_{lp}(n)
     &=
       \frac1{H_0 V}
       \sum_{h\in\mathcal H}\sum\lambda
                         \sum_{a\in\mathcal A}D_{l,p;a,h}^{[d]}(n)\\
     &\quad +O\left(A L^{C_1}
         \left(H_0^{-1/2}+ P/\sqrt X+P^{-1}\right)\right),
       \qquad X=A/(BR).                                             \tag{3}
 \end{aligned}
$$
$C_1$ 固定，只依赖原权包络，与 $K$、$\mathcal H$ 无关。因为 $X=A^{.4375+O(.00002)+o(1)}$，给定 $J$，只要有足够多的平移，$H_0\ge L^{2(J+C_1+1)}$ 即可。因 $V^{-1}\ll L$，(2) 取 $J_1=J+2$ 足够。对 $h$ 取任意子集的自由度允许按应用选择有算术结构的一组平移。也可将 $H_0$ 取到一个小的固定幂。

先在任意 $Z\ge1$ 上对自然数 $z$ 证明
$$
 \mathcal R(z)=\frac1{H_0 V}
           \sum_{a\in\mathcal A}\sum_{h\in\mathcal H}
                    \mathbf1_{a\mid z-h},\qquad
       \sum_{1\le z\le Z}|\mathcal R(z)-1|^2
          \ll \frac{Z}{H_0 V}+\frac{(\#\mathcal A)^2}{V^2}.          \tag{4}
$$
对每个 $a$，$B_a(z)=\sum_{h\in\mathcal H}\mathbf1_{a\mid z-h}$ 是指标，因 $K<a$。完整周期的均值为 $H_0/a$，方差不超过 $H_0/a$。两个不同 $a$ 的中心化函数在乘积周期上内积为零。精确到区间，展开两份 $B_a-H_0/a$，每个基本同余的计数舍入至多 1，总误差 $O(H_0^2)$。同一 $a$ 也满足此舍入上界。合计并除以 $(H_0 V)^2$ 得 (4)。此外 $\#\mathcal A\le2P V$。

在真项上，$z=(A-n)/d$ 为正整数，$a\mid A-n-d h$ 等价于 $a\mid z-h$。按 $d$ 的实际值分组。固定 $d,z$ 则 $n=A-d z$ 已定。右标签均在 $A-n$ 的除数中，$n$ 的左标签也只有除数重数。于是 Cauchy 的第一份满足
$$
   \sum_{0<n<A}
       \left(\sum_{\substack{\text{本项的标签}\\lp\mid A-n}}
                    |\lambda|\right)^2\ll A L^{O(1)} .
$$
这只用固定次除数矩和 $n,A-n$ 上的 Cauchy。把每个 $n$ 的非负内和按 $d$ 拆分后，平方和至多变小。第二份在 $d$ 的倍区间 $d\asymp D$ 上用 (4)，$D=1,B,BR$ 中相应一个，故
$$
   \sum_{d\asymp D}\sum_{1\le z\le A/d}|\mathcal R(z)-1|^2
          \ll A/(H_0 V)+D P^2 .
$$
两式相乘开方，得到 (3) 的前两项误差。这里放大的是**整数对** $(d,z)$，没有假设原来带权的 $z$ 在所有小模数上均匀。

在中心上，$\varphi(lp a)=\varphi(lp)(a-1)$ 且 $a\nmid n$。每个 $h,d$ 有 $0<A-d h<A$，因 $d\le O(BR)$ 且 $K<P$。它在 $\mathcal A$ 中至多有常数个素因子。故一致有
$$
  \frac1V\sum_{\substack{a\in\mathcal A\\a\nmid A-d h}}
           \frac1{a-1}=1+O\!\left(\frac1P+\frac1{PV}\right).
$$
原中心的绝对总量 $\ll A L^{O(1)}$，由 $\sum_{l,p}|\lambda|/\varphi(lp)$ 的右侧调和除数矩和左标签除数矩即得。误差进入 (3) 末项。

## 3. 中间一种平移的周期

以下只取 $d=l$。真项两条同余变成
$$
           m U\equiv A-l h\pmod {la},\qquad
           m U\equiv A\pmod p.                                      \tag{5}
$$
$p\nmid la$，两式合起来正是 (1)。重要的是首式右端不依赖 $p$。若 $a\mid A-lh$，因 $a\nmid n$，真项和中心均为零。其余原标签有 $(la,A-lh)=1$。故在 $m,l,a$ 上作 Cauchy 时，可以照 [409](409-lifting-the-common-residue-before-the-square.md) 对
$$
       b_0\in(\mathbb Z/la)^\times,\qquad m b_0\equiv A-lh\pmod{la}
$$
逐个解放一份平方，$b_0$ 在原非零位置唯一。置 $\mathcal L=la$，平方内每份为
$$
 \mathbf1_{(U,\mathcal L p)=1}
 \left(
  \mathbf1_{U\equiv b_0\bmod\mathcal L}
      \mathbf1_{m U\equiv A\bmod p}
      -\frac{\mathbf1_{(m,p)=1}}{\varphi(\mathcal L p)}
 \right).                                                          \tag{6}
$$
原来 $(m,\mathcal L)>1$ 时没有解，原差也为零。对角平方是非负的，因此平方后允许补进 $(l,A)>1$ 或 $a\mid A-lh$ 的整行，用 (6) 的规则，仍要求 $a\nmid l,\ p\nmid\mathcal L,\ p\nmid A$。

给定 $U_i,p_i$ 且 $(U_i,\mathcal L p_i)=1$，设 $\delta=(p_1,p_2)$，$j=\mathcal L\delta,\ J_*=\mathcal L[p_1,p_2]$。对所有 $b_0$ 求和，再对 $m\bmod J_*$ 取平均。两个真项的乘积、真项和中心的两个混合积、双中心的无符号均值依次为
$$
       \frac{\mathbf1_{U_1\equiv U_2\bmod j}}{J_*},\qquad
       \frac1{J_*\varphi(j)},\qquad\frac1{J_*\varphi(j)},\qquad
       \frac1{J_*\varphi(j)}.                                      \tag{7}
$$
事实上共用 $b_0$ 给第一条相容条件，$p_1=p_2$ 时模 $p_1$ 的相容性来自 $p_1\nmid A$。相容时 $m$ 唯一。一个真项固定 $m$ 在模 $\mathcal Lp_1$ 上的类，若 $p_2\ne p_1$，模 $p_2$ 的提升只留非零的 $p_2-1$ 个。双中心可先选 $\varphi(\mathcal L)$ 种 $b_0$，各自给唯一的 $m\bmod\mathcal L$，再配上 $\varphi([p_1,p_2])$ 种剩余。利用 $\varphi(\mathcal Lp_1)\varphi(\mathcal Lp_2)=\varphi(j)\varphi(J_*)$，得到 (7)。这一计算甚至不要求 $(a,l)=1$，只要 (6) 作为定义且 $p_i\nmid\mathcal L$。

## 4. 非零频率的变化

用 $p_1=u\ne v=p_2,\ U_1=c_0,\ U_2=d_0s$ 且 $c_0>d_0s$。真乘积给
$$
 c_0-d_0s=la g,\qquad c=c_0v,\quad d_*=d_0u,\qquad
                    i\,d_*s\equiv1\pmod c .
$$
这里 $d_*$ 是整数。$g\ll N/(B P)$，$N$ 为 $U$ 的尺度，指数 $.04-\gamma-.02+O(.00003)$，比任一左素数小。两左积互素，因为公素因子与 $la$ 互素而应整除 $g$。再用 $u,v$ 均比左素数小，得 $(d_*s,c)=1$。写
$$
      m_A=\frac{A(1+la g u i)}{c_0},\quad
      z\equiv-h\overline{c_0 u v}\pmod a,\qquad
      m_0=m_A+l u v z .
$$
$m_A$ 为整数，因 $la g\equiv-d_0s\bmod c_0$。它满足 $m_A c_0\equiv A\bmod la u$，而 $m_A d_0s\equiv A\bmod v$ 由 $d_*s\, i\equiv1\bmod v$ 得到。校正项不扰动模 $l,u,v$ 的三条条件，并让 $m_0 c_0\equiv A-lh\bmod la$。于是 $m_0$ 是 (5) 两份共用的模 $la u v$ 代表。在 $m$ 上作 Poisson，任意整数频率 $j'$ 有
$$
 \boxed{\displaystyle
 \mathrm e\!\left(\frac{j'm_0}{la u v}\right)
   =\mathrm e\!\left(\frac{A j'}{c_0 la u v}\right)
      \mathrm e_c(A g j'\overline{d_*s})\
      \mathrm e_a(-h j'\overline{c u}) .}                          \tag{8}
$$
记 $\mathrm e_b(y)=\exp(2\pi i y/b)$。若 $a\mid j'$，最后一项恒为 1，令 $j'=a j''$，前两项与无附加模数、差商 $ag$ 的公式完全相同。这共有的一支也须估计。$h=0$ 时最后一项对全部频率均为 1，才可以直接按 $\mathcal L=la$ 抹去外列的因子标记。$h\ne0$ 时末项虽与 $s$ 无关，但依赖 $a$ 和 $u$。一旦把 $l=(c_0-d_0s)/(ag)$ 代回，$a$ 的可选值也依赖 $s$。因此 (7) 和 [417](417-a-marked-prime-in-any-short-product.md) 的无平移估计本身不足以断言 (2)。

## 5. 复验

[有限复验](check_430.py) 用有理数核对平移指标的二次矩，逐个计数 (6) 的四种完整周期并枚举 (8) 的整数代表。[局部形式化](TranslatedCofactor.lean) 涉及两条同余、校正项、密度和误差。均未证明 (2)。

程序核 225 个平移块、4,008 个周期乘积（含 2,290 个非单位情形）、17,766 个频率（含 7,614 个整倍数）。锁定 Lean 4.36.0 下 11 条局部定理通过，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。
