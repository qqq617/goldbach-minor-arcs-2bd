# 随频率删去小素因子和重因子

## 1. 一个同时适用于所有奇频的范围

使用 [499 式 (1)](499-an-odd-fourier-sum-of-finite-euler-products.md) 的 $M=\lceil L^{1+\sigma}\rceil,\ t_n=\pi n/L,\ \lambda_M(n), f_t$ 和原求和范围。写
$$
  a=\frac4\pi,\qquad N_n=\min(1+n,\sqrt L),\qquad
  T_n=L^\delta N_n^a,\qquad X_n=\exp\left(\frac{L}{nT_n}\right),
        \qquad 0<\delta<1/10,\quad \sigma>0 .
$$
按 [494 第 5 节](494-wider-bands-by-charging-only-first-appearances.md) 取 $\epsilon=\min(\delta,\sigma)/1000$，精度 $J>2+\sigma$，固定相应的 $K,m$ 和 $\mathcal Z_K$。对每个 $n\ge1$ 只用以下 $c$，
$$
 \mathcal C_n=\left\{c>1:
 \begin{array}{l}
    \mathcal Z_K(c)=1,\qquad P^-(c)>X_n,\qquad
    c/\operatorname{rad}(c)\le T_n,\\
    \omega(c)\le a\exp(1)\log N_n+\delta\log L
 \end{array}\right\}.
$$
$\omega$ 只计不同素因子。记
$$
        B_A^\circ(n)=\sum_{\substack{rv+bc=A\\c\in\mathcal C_n}}
                 (\log v)(\log b) f_{t_n}(c).
$$
在 [494](494-wider-bands-by-charging-only-first-appearances.md)、[498](498-sifting-both-factors-at-a-moving-divisor-cutoff.md)–[499](499-an-odd-fourier-sum-of-finite-euler-products.md) 的书面输入下，
$$
 \boxed{\displaystyle
 P(A)=\frac2\pi\sum_{\substack{1\le n\le2M-2\\ n\ {\rm 奇}}}
           \frac{\lambda_M(n)}{n}\Im\!\left(U^{it_n} B_A^\circ(n)\right)
            +O_{\delta,\sigma}\left(A L^{-\min(\delta,\sigma)/2}\right).
 }                                                                  \tag{1}
$$
例取 $\delta=1/20,\ \sigma=1/32$。若 $n\le L^{.19}$，则
$$
  \frac{L}{n T_n}\ge 2^{-a} L^{1-1/20-(1+a)\cdot .19}>\sqrt L
$$
对充分大 $A$ 成立。故低频部分的 $c$ 必无 $\le\exp(\sqrt L)$ 的素因子，$\mathcal Z_K(c)=1$ 自动满足，且 $c$ 平方自由，因为一枚重素因子便令 $c/\operatorname{rad}(c)>T_n$。在 [499 式 (3)](499-an-odd-fourier-sum-of-finite-euler-products.md) 可用 $c$ 替代 $\operatorname{rad}(c)$。最高频时只保留 $c/\operatorname{rad}(c)\le L^{2/\pi+\delta}$ 以及至多 $(2\exp(1)/\pi+\delta)\log L$ 枚不同素因子的限制，此时 $X_n$ 可小于 2。上述结论按单个 $A$ 成立。

## 2. 先在原前缀上只留缺段项

先对 $P(A)$ 用 494 式 (6)，不对单个 Fourier 系数使用那一式。由于 $b$ 大于各段中所有素数，$\mathcal Z_K(A-rv)=\mathcal Z_K(c)$。对任一缺段指示 $(c,P_*)=1$，令 $P_*=\prod_{p\in\mathscr P}p$，$\mathscr P$ 满足 494 式 (7)，即
$$
 \sum_{p\in\mathscr P}1/p=\gamma\log L+O(1),\qquad
   1/2-\epsilon<\gamma<\theta=1/2-\epsilon/8,\qquad
                  p\le\exp(L^\theta).
$$
在这个指示下重复 499 的卷积。对 $|w|\le1/40$，改变的前缀只涉及两截点间的 $e\mid c$，带绝对值直接用 [498 第 3 节](498-sifting-both-factors-at-a-moving-divisor-cutoff.md) 的 $n=be$ 一项。$e$ 与 $c/e$ 都避开 $\mathscr P$，故对数宽度为 $L|w|$ 时费用
$$
      \ll A H_r H_b L^{-2\gamma}(1+\log L)^{O(1)} L|w|+A L^{-J}
      \ll A L^{1+\sigma/4}|w|+A L^{-J}.
$$
这里没有另减短中心。远端与零频照 499 逐行处理。由此 (1) 先只加 $\mathcal Z_K(c)=1$ 成立。下面按 494 中的有限容斥，在每个 $(c,P_*)=1$ 上估计其余三种删除的费用。

## 3. 素数调和和的常数

对实数 $t$ 设 $g_t(p)=|1-p^{-it}|=2|\sin((t\log p)/2)|$，$z=A^{1/1000}$。均匀地对 $1\le n\le2M$ 有
$$
      \sum_{\substack{p\le z\\p\notin\mathscr P}}
                    \frac{g_{t_n}(p)}p
           \le a\log N_n+4\epsilon\log L+O_{\delta,\sigma}(1).
                                                                        \tag{2}
$$
若 $1+n\le \sqrt L$，连 $\mathscr P$ 也不用排除，右边可取 $a\log(1+n)+O(1)$。

说明常数。写 $g(u)=2|\sin(u/2)|$。用[素数定理带余项，Fiori、Kadiri 和 Swidinsky](https://arxiv.org/abs/2206.12557) 的弱形式 $\pi(x)-\operatorname{Li}(x)\ll x\exp(-c_1\sqrt{\log x})$。$g$ 有界且 1-Lipschitz。以 $g(t\log x)/x$ 分部求和，对 $2\le Y<Z$ 有
$$
  \sum_{Y<p\le Z}\frac{g_t(p)}p
    =\int_{\log Y}^{\log Z}g(tu)\frac{du}u
       +O\left((1+|t|)(1+\sqrt{\log Y})\exp(-c_1\sqrt{\log Y})\right).
$$
折点可分段积分，函数值连续。$g$ 的整周期平均为 $a$，$g-a$ 有有界原函数，所以 $1\le v\le w$ 上
$$
            \int_v^w g(u)\frac{du}u=a\log(w/v)+O(1/v).
$$
若下限小于 1，用 $g(u)\le u$ 处理 $(0,1)$。故低频时取 $Y=2$ 并补上 2，得到上述 $a\log(1+n)+O(1)$。

当 $1+n>\sqrt L$，在 $p\le Y=\exp(L^\theta)$ 且 $p\notin\mathscr P$ 的部分，只用 $2(\theta-\gamma)\log L+O(1)$。在 $(Y,z]$ 上 $t_n\ll L^\sigma$，素数定理误差 $o(1)$。把积分在 $t_n u=1$ 处分开，上界为 $a(1-\theta)\log L+O(1)$，无论分点是否在区间内。由 $a(1-\theta)+2(\theta-\gamma)\le a/2+4\epsilon$ 即得 (2)。

## 4. 逐频的三种费用

记 $\sum'$ 为原窗另限 $(c,P_*)=1$，每行含 $(\log v)(\log b)$，所有被求和量取非负。用 [500 式 (1)](500-positive-products-on-the-prime-row.md)，在 $\mathscr P$ 上令 $g=0$，其他处取 $g=u\,g_{t_n}$，其中 $u=1$ 或 $u=\exp(1)$。由 (2) 及 $\mathfrak s(A)\ll1+\log L$，对 $1\le w\le A^{1/10}$ 一致地有
$$
 \sum_{w\mid c}' u^{\omega(c)}|f_{t_n}(c)|
    \ll_{\delta,\sigma} A\,L^{\delta/20}N_n^{a u}
               \frac{D(w)}w\prod_{p\mid w}\big(u\,g_{t_n}(p)\big).             \tag{3}
$$
确实 $4u\epsilon\le\delta/50$。若 $(w,AP_*)>1$，左边为零。这里 $D(w)$ 如 500 第 1 节。取低频 $u=w=1$ 时，即使去掉缺段条件，右边的 $L^{\delta/20}$ 可换成 $\mathfrak s(A)$。

**小素因子。** 充分大时 $X_n\le\exp(L^{1-\delta})\le A^{1/10}$。在 (3) 取 $u=1,\ w=p$，用 $D(p)\le3$ 与 $g_{t_n}(p)\le t_n\log p$。含任一 $p\le X_n$ 的总费用至多
$$
  \ll A L^{\delta/20} N_n^a\,\frac nL
           \sum_{p\le X_n}\frac{\log p}p
  \ll A L^{\delta/20} N_n^a/T_n=A L^{-19\delta/20}.
$$
若 $X_n<2$，该项为零。

**素因子过多。** 在 (3) 取 $u=\exp(1),w=1$，除以 $\exp(a\exp(1)\log N_n+\delta\log L)$。费用仍 $\ll A L^{-19\delta/20}$。

**重复部分。** $p>A^{1/100}$ 且 $p^2\mid c$ 时，$p^2\mid A-rv$。固定 $A-rv$ 至多一对 $r,v$ 和两个 $b$。$|f_{t_n}(c)|\le2^{\omega(c)}\ll A^{1/1000}$，按大于 $2^{1000}$ 的素数与余者分开可见。故这些行至多付 $O(A^{.991}L^2)$。现在设 $c/\operatorname{rad}(c)>T_n$ 且其素因子都 $\le A^{1/100}$。从 1 开始按重数逐次乘这些素因子，首次超过 $T_n$ 时得到
$$
 T_n<j\le T_n A^{1/100},\qquad j\mid c/\operatorname{rad}(c),
       \qquad w=j\operatorname{rad}(j)\mid c,\qquad w\le A^{1/10}.
$$
最后一条由 $T_n\le L^{\delta+2/\pi}\le A^{1/100}$。对 $u=1$ 使用 (3)，令 $\rho=\delta/8$。$D(w)\prod_{p\mid w}g_{t_n}(p)\le6^{\omega(j)}$。于是所需调和和至多
$$
 \sum_{j>T_n}\frac{6^{\omega(j)}}{j\operatorname{rad}(j)}
 \le T_n^{-1+\rho}
    \prod_p\left(1+\frac6{p(p^\rho-1)}\right)
 \ll_\delta T_n^{-1+\rho}.
$$
$\delta+2/\pi<1$，所以 $A L^{\delta/20}N_n^a T_n^{-1+\rho}\ll A L^{-4\delta/5}$。此项估的是重复部分的整个乘积，包含很多个不大的重因子。

三项合计再乘 $\sum_{1\le n\le 2M}1/n\ll_\sigma1+\log L$，即可用 $O_{\sigma,\delta}(A L^{-\delta/2})$ 控制。结合第 2 节得到 (1)。代回 [499 第 4 节](499-an-odd-fourier-sum-of-finite-euler-products.md) 时，原偶数、上下截点和 $U$ 都不变。仍需证明 (1) 的保留和为 $o(A)$。例如 $c$ 本身为大素数的一整类行尚在其中。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_501.py`。[程序](check_501.py) 核对 47,999 个重复部分、43,125 个指定除数、5,000 个带缺段条件的 Euler 积和 36,300 组对数余量。三角函数及复指数用浮点比较。[RemovingFactorsAtOddFrequencies.lean](RemovingFactorsAtOddFrequencies.lean) 的 10 条局部定理与 500 合计 19 条，用锁定 Lean 4.36.0 和 Mathlib 通过，公理仅限 `propext`、`Quot.sound`、`Classical.choice`。素数定理的使用及逐频估计没有形式化。
