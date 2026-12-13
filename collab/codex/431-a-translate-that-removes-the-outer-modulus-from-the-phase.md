# 用左积作平移因子，消去相位中的外模数

## 1. 估计与参数

沿用 [430 第 1 节](430-small-translates-of-the-right-cofactor.md) 的 $A,L,n=mU,l=bj_0,p$ 及独立格。记
$$
 M\asymp m,\quad N\asymp U,\quad B\asymp l,\quad R\asymp p,\quad
 F=N/B,\qquad \log_A F=.04-\gamma+O(.00003)+o(1).
$$
令 $P=A^{.016}$，$\mathcal A$ 为 $(P,2P]$ 内不整除 $A$ 的素数，$V=\sum_{a\in\mathcal A}1/a\asymp1/L$。特别地
$$
       P^2/F\ll A^{-.0028},\qquad
              .0153-3\gamma<.016<.039-\gamma.                       \tag{1}
$$
设对每个 $a$ 选 $H_0$ 个不同的剩余组成 $\mathcal H_a\subset\mathbb Z/a\mathbb Z$，$1\le H_0\le P$。本文新平移为
$$
 \begin{split}
     \mathfrak D_{a,z}(m,U;l,p)
       &=\mathbf1_{lp\mid A-mU}
                        \mathbf1_{a\mid A-(m+l z)U}
             -\frac{\mathbf1_{(mU,lp)=1}}{\varphi(lp)(a-1)} .
 \end{split}                                                        \tag{2}
$$
两种中心都有原标签，$a\nmid A m U l p$。若 $a\mid m+l z$，(2) 的真项为零，中心仍按 (2) 计，后文说明如何处理。本篇证明
$$
 \boxed{\displaystyle
 \sum\lambda D_{lp}(mU)=
        \frac1{H_0 V}\sum\lambda
            \sum_{a\in\mathcal A}\sum_{z\in\mathcal H_a}
               \mathfrak D_{a,z}(m,U;l,p)
       +O\!\left(A L^{C_1}
             \left(H_0^{-1/2}+P/\sqrt F+P^{-1}\right)\right) .}      \tag{3}
$$
常数及固定 $C_1$ 与 $H_0$ 无关。令 $\mathcal H_a=\{1,\ldots,H_0\}$，可任取足够大固定对数幂作 $H_0$。故一个充分条件是对给定的 $B_1,J>0$，
$$
  \boxed{\displaystyle
       \sum\lambda\sum_{a\in\mathcal A}
                  \mathfrak D_{a,z}(m,U;l,p)
         \ll_{B_1,J} A L^{-J},\qquad 1\le z\le L^{B_1}.}             \tag{4}
$$
**(4) 尚待证。** 若只看 $z=0$，恰为 [417 第 6 节](417-a-marked-prime-in-any-short-product.md)。在 (3) 的证明中允许 $\mathcal H_a$ 依赖 $l,m$，但须在给定 $l,m$ 后独立于 $U,p$。后续使用固定 $z$ 的周期和相位时不引入这种依赖。

## 2. 一条差商数列上的平均

固定 $l,m$，若 $(l,m)>1$ 则两边原差均为零，因为 $(A,l)=1$。否则取 $b_0$ 为 $m b_0\equiv A\bmod l$ 的一个代表，写
$$
      U=b_0+l k,\qquad Y=(A-mU)/l=Y_0-m k,\qquad
                m b_0+l Y_0=A .
$$
先不筛选 $k$。$U$ 的整个倍区间给出长度 $O(F)$ 的整数区间 $\mathcal K$。对每个 $a\in\mathcal A$，定义
$$
     B_a(k)=\sum_{z\in\mathcal H_a}
           \mathbf1_{(m+l z)k\equiv Y_0-b_0 z\bmod a}.
$$
至多一个 $z$ 使 $m+l z\equiv0\bmod a$。若此时右端也为零，则 $a\mid m b_0+lY_0=A$，矛盾。其余 $z$ 各给一个不同的 $k$ 类。事实上两个类相同会使 $a\mid A(z_1-z_2)$。这就是矩阵行列式为 $-A$ 的分式线性映射。若 $a\mid U$，也没有命中。于是 $B_a$ 仍是指标，完整均值为 $(H_0-\varepsilon_a)/a$，$\varepsilon_a\in\{0,1\}$。

令 $\mathcal R(k)=(H_0 V)^{-1}\sum_a B_a(k)$。同 [430 式 (4)](430-small-translates-of-the-right-cofactor.md) 在不同素数上数两类的交集，真实均值之和与 $H_0 V$ 最多相差 $V$。因此
$$
       \sum_{k\in\mathcal K}|\mathcal R(k)-1|^2
            \ll \frac{F}{H_0 V}+P^2+\frac F{H_0^2}.                 \tag{5}
$$
不需要对每个 $p$ 仍有长数列。实际上给定 $p$ 时，$F/R$ 在这里小于 1。

在 (3) 的真项上，给定 $l,m,k$ 先将满足 $p\mid Y$ 的原标签权取绝对值合计，记为 $b(l,m,k)$。有
$$
        \sum_{l,m,k} b(l,m,k)^2\ll A L^{O(1)} .
$$
固定 $n=mU$ 后所有取法均在 $n,A-n$ 的除数中。按 $n$ 将非负项合并后再平方，只会放大左端，固定阶除数矩即够。另一份 Cauchy 因子按 (5) 放大到所有 $l,m,k$，$BM F=MN\ll A L^{O(1)}$。在原标签上 $B_a(k)$ 就是 (2) 中第二个指标对 $z$ 的和。故得到 (3) 真项所需的误差。中心只须用
$$
          V^{-1}\sum_{a\in\mathcal A}\frac1{a-1}=1+O(P^{-1}).
$$
若改为在 (2) 的中心另乘 $\mathbf1_{a\nmid m+l z}$，对每个 $a,l,m$ 最多改一项，(3) 的右边再付 $O(A L^{O(1)}/H_0)$ 即可。固定 $1\le z\le L^{B_1}$ 时 $0<m+l z<A$，每个 $l,m$ 至多遇到常数个这样的 $a$，故 (4) 在两种中心下等价。

## 3. 共同模数上的计算

此后 $z$ 固定。用第 2 节末尾**加上** $\mathbf1_{a\nmid m+l z}$ 的中心。令 $\mathcal L=l a$，$(p,\mathcal L A)=1$。与 [430 式 (5)](430-small-translates-of-the-right-cofactor.md) 不同，真条件是
$$
       (m+l z)U\equiv A\bmod\mathcal L,\qquad
              m U\equiv A\bmod p .                                 \tag{6}
$$
在原标签上由 $a\nmid l$ 可知这与 (2) 的真项等价。对
$$
       \mathscr B_{\mathcal L,z}(m)
        =\{b_1\bmod\mathcal L:\ (b_1,\mathcal L)=1,\
                               (m+l z)b_1\equiv A\bmod\mathcal L\}
$$
逐个 $b_1$ 放入 [430 式 (6)](430-small-translates-of-the-right-cofactor.md) 的内差。原非零位置只有一份。平方后补进 $l$ 为任意整数时，始终用 (6) 定义。完整周期仍为 [430 式 (7)](430-small-translates-of-the-right-cofactor.md)，因为 $m\mapsto m+l z$ 只是模 $\mathcal L$ 的平移，模 $p_i$ 上的要求没有改变。这里及以下 $\mathcal L$ 与 $p_i$ 互素。

固定 $p_1=u\ne v=p_2$，$U_1=c_0>U_2=d_0s$，$c_0-d_0s=\mathcal L g$。按 430 第 4 节记 $c=c_0v,\ d_*=d_0u$，逆元 $i\,d_*s\equiv1\bmod c$。两份真项的代表为
$$
           m_0=\frac{A(1+\mathcal L g u i)}{c_0}
                     +l u v t,\qquad
                     t\equiv -z\overline{uv}\bmod a .
$$
首项为零平移的代表，$luv t\equiv-l z\bmod\mathcal L$ 且同时是 $u,v$ 的倍数。故非零频率 $j$ 上
$$
 \boxed{\displaystyle
  \mathrm e\!\left(\frac{j m_0}{\mathcal L u v}\right)=
    \mathrm e\!\left(\frac{A j}{c_0\mathcal L u v}\right)
    \mathrm e_{c}(A g j\overline{d_*s})
    \mathrm e_{a}(-z j\overline{uv}).}                              \tag{7}
$$
附加相位完全不含 $c_0,d_0,s$ 或 $l$。同样在一个真项与另一个中心的混合项，若 $m=T m'$，$T\mid v$，则在无平移的 $m'$ 代表上加 $l u t$，$t\equiv-z\overline{T u}\bmod a$。因此非零频率上多出 $\mathrm e_a(-z j\overline{T u})$，固定 $a,u,v,T,j$ 后不妨碍补全 $l$。

在 (7) 中若 $a\mid j$，附加相位仍为 1。即便不在此支上，$a$ 也与 $c_0-d_0s$ 耦合。因此还不能把 $a$ 抹去，按所有 $\mathcal L$ 的无平移界来算。

## 4. 复验

[程序](check_431.py) 枚举分式线性映射的缺值、两素数上的联合周期、真项与混合项的平移代表。[局部形式化](MovingCofactor.lean) 核对行列式、不同命中的分离、尺度、两种校正和相位。未形式化 (3) 的除数平均或 (4)。

程序核 2,748 组双模映射、9,420 个真乘积频率和 18,840 个混合频率。锁定 Lean 4.36.0 下 9 条局部定理通过，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。
