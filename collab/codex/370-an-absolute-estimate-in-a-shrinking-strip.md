# 六素数等尺度附近的绝对估计

## 1. 随 $A$ 缩小的带宽

采用 [369 第 1–3 节](369-five-nearly-equal-primes-and-two-upper-endpoints.md) 的六素数余项 $\mathcal V_6(.00002)$。沿用该文的排序、重数、端点及物理格。逐个充分大的偶数 $A$，设 $L=\log(2A)$，$L^{-1/2}\le d\le.00002$。对所有代表满足 $\Delta\le d$ 的整格之并，有
$$
 \boxed{\displaystyle
 \sum_{\Delta\le d}|H_<(n,P_w)|(\log b)|\mu(e)|
        \left(\mathbf1_{be\mid A-n}
           +\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                  \ll A L^2 d^6 .}                                   \tag{1}
$$
和式用原始整数标签。先前已按完整范围支付的误差不在此和式内。特别地
$$
                      d=L^{-9/20}
               \quad\Longrightarrow\quad (1)\ll A L^{-7/10}.         \tag{2}
$$
这里及下文含这个带宽的不等式均取 $A$ 足够大。

## 2. 窗口的调和和

由 [329 第 1 节](329-the-entire-low-end-of-the-six-prime-range.md)，在还需处理的格上有 $n,A-n\ge A/L^{C_1}$。同一物理格各坐标的比值有界，$j_0,r$ 也在倍区间。因此代表点换成真行并把底数换成 $A$ 后，各指数的误差至多 $O(\log L/L)=o(d)$。记前五枚左素数为 $p_1,\ldots,p_5$，$D=p_1\cdots p_5$，最后一枚为 $W=P_w$。由 369 式 (5) 和 $\Delta$ 的非负分解，真行均满足
$$
 \begin{gathered}
  A^{.14}<p_1<A^{.16},\qquad p_1 A^{-2d}\le p_i\le p_1 A^{2d}
                  \quad(2\le i\le5),\qquad A^{.254}\le W\le A/D,\\
  A^{.5-2d}\le b\le A^{.5},\quad e=j_0 r\le A^{1/16},\quad
          j_0\le A^{2d},\qquad A^{1/16-2d}\le r\le A^{1/16}.
 \end{gathered}                                                       \tag{3}
$$
右边用 $\xi\le d/7$ 和 $1/16-\eta\le d/8$。$b,r$ 均为素数，$(A,be)=1$，$e$ 平方自由。估计非负和时可直接放宽至 (3)，按原始行仅有固定有限重数，之后不再对格求和。

对 $A^{.05}\le U\le V\le A$，用 $\pi(X)\ll X/\log X$ 在倍区间上求和得
$$
             \sum_{U\le p\le V}\frac1{p-1}
                 \ll\frac{1+\log(V/U)}L .
$$
又 $\sum_{j\le Y}1/\varphi(j)\ll1+\log Y$，由 $j/\varphi(j)=\sum_{m\mid j}\mu^2(m)/\varphi(m)$ 和 $\prod_p(1+1/(p(p-1)))<\infty$ 即得。于是
$$
 \sum_{p_1,\ldots,p_5}\frac1D\ll d^4,\quad
 \sum_{j_0,r}\frac1{\varphi(j_0r)}\ll(1+dL)d\ll Ld^2,\quad
 \sum_b\frac1{b-1}\ll d.                                           \tag{4}
$$
在第二个和中保留 $(j_0,r)=1$。四个 $d$ 来自固定 $p_1$ 后其余四枚素数。

## 3. 按 $e$ 计数

有 $|H_<|\log b\ll L^2$。真行中先固定前五枚左素数和 $j_0,r$。由 $(A,e)=1$，若 $(D,e)>1$ 则无解；否则
$$
                   W\equiv A\overline D\pmod e .
$$
只取 $A/D\ge A^{.254}$ 的 $D$，故 $(A/D)/e\ge A^{.1915}$。用 [Brun–Titchmarsh 不等式](https://math.dartmouth.edu/~carlp/aks240817.pdf#page=36) 得 $W$ 的选择数 $\ll A/(DL\varphi(e))$。对每个这样的 $W$ 保留 $DW<A$。整数 $0<A-DW<A$ 至多有两枚不同的素因子 $\ge A^{.5-2d}$，故 $b$ 至多两种。真行部分由 (4) 至多
$$
              \ll L^2\frac A L d^4\cdot Ld^2=A L^2d^6 .
$$
中心部分用 $W$ 的选择数 $\ll A/(DL)$、$b>e$ 和 (4) 三项，得到 $O(A L^2d^7)$。这就证明 (1)。

## 4. 尚需量化的范围

由 (2)，只须在 $L^{-9/20}<\Delta<.00002$ 保留此前按整格进行的抵消。在 369 式 (3) 中 $E_0=-\Delta/2$，故若能把关键项的额外因子控制到 $\exp(O(\sqrt L))$，则
$$
      A^{E_0}\exp(O(\sqrt L))
                \ll \exp(-L^{11/20}/3)\ll_J L^{-J}.
$$
这里的 $E_0$ 是开平方前的相对指数，固定次开平方后仍有任意负对数幂。369 中的任意小幂约定本身不给出这条量化。
