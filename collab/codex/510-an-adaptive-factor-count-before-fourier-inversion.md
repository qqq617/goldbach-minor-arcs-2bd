# 按最小素因子限制原行的素因子个数

## 1. 在变换前用一个共同的集合

沿用 [504](504-cutting-the-original-prime-row-at-the-product.md) 的原行、$A,L,U,V_b,\mathcal Z_K$，$\sum^*$ 表示原窗内带 $(\log v)(\log b)$ 的求和。固定 $0<\delta<1/10$，以 $0<\epsilon\le\delta/1000$ 及 $J\ge2$ 选 [494 第 5 节](494-wider-bands-by-charging-only-first-appearances.md) 的各段。写
$$
   x(c)=\min\left\{\sqrt L,\frac L{\log P^-(c)}\right\},\qquad
   \mathcal R_\delta=\{c:\ \mathcal Z_K(c)=1,\quad
                \omega(c)\le3.31\log x(c)+\delta\log L\}.
$$
这里 $c>1$，$\omega$ 只计不同素因子。对任取 $A^{.028}\le D_{r,b}\le U$，有
$$
 \boxed{\displaystyle
    \sum_{\substack{\mathcal Z_K(c)=1\\c\notin\mathcal R_\delta}}^*
                        |M_{D_{r,b}}(c)|
           \ll_\delta A L^{-\delta/2}.}                             \tag{1}
$$
隐常数还可依赖于固定的选段参数。因而在 504 的书面输入下
$$
 \boxed{\displaystyle
    P(A)=\sum_{c\in\mathcal R_\delta}^*
                   \big(M_U(c)-M_{V_b}(c)\big)
                         +O_\delta(A L^{-\delta/2}).}               \tag{2}
$$
式 (2) 中的 $\sum^*$ 仍按原行计重。这里在引入频率前删行，在 [505](505-pairing-the-two-endpoints-before-the-odd-transform.md) 的变换中可让每个频率使用同一个限制。最大斜率给 $\omega(c)\le(1.655+\delta)\log L$。若 $P^-(c)>\exp(L^{.8})$，则为 $(.662+\delta)\log L$。在 [507](507-a-single-large-prime-part-at-the-two-cutoffs.md) 的第一项可加上本限制，第二项本有 $1.36\log L$ 的上界，只须将该文的 $\epsilon$ 一起减至 $\min(10^{-5},\delta/1000)$，两处误差相加。

## 2. 两个权和同一个阈值

以下先取 $Y=\sqrt L$，用 [494 式 (7)](494-wider-bands-by-charging-only-first-appearances.md) 将缺段条件放大为有限多个避开条件之并。于是每一组禁止 $p\mid c$ 的素数集 $\mathscr P$ 满足
$$
     \mathscr P\subset[2,e^Y],\qquad
        \sum_{p\in\mathscr P}1/p\ge(1/2-\epsilon)\log L-O(1).
$$
第二种情形取 $\sqrt L\le Y\le L/\ell^2$，$\ell=1+\log L$，禁止全部 $p\le e^Y$。记 $X=L/Y$，$\sum^\circ$ 为 $\sum^*$ 上另加本组禁止条件。对 $a\in[1,4]$，令 $g(p)$ 在禁止集上为 0，其他地方为 $a$，则 [509](509-a-moving-prefix-under-the-weighted-prime-law.md) 中 $B\le a\epsilon\log L+O(1),\ E=a\log X$。取
$$
     k=331/100,\qquad u=k/2,\qquad w=\sqrt{ku},\qquad
     H=k\log X+(3\delta/4)\log L .
$$
用 [509 式 (2)](509-a-moving-prefix-under-the-weighted-prime-law.md) 时，零次矩用 $a=k$，二次矩用 $a=u$，记 $\eta=\delta/50$。由 Cauchy，
$$
 \begin{split}
   \sum_{\omega(c)>H}^\circ |M_{D_{r,b}}(c)|
    &\le w^{-H}\left(\sum^\circ k^{\omega(c)}\right)^{1/2}
             \left(\sum^\circ u^{\omega(c)}M_{D_{r,b}}(c)^2\right)^{1/2}\\
    &\ll A L^{\eta+(k+4u)\epsilon/2-(3\delta/4)\log w}
           X^{(k+2u-1)/2-k\log w}
     \ll A L^{-3\delta/5}X^{-.0035}.                               \tag{3}
 \end{split}
$$
最后一步用 $\log w\ge17/20$。一个有理数证明是令 $r=20480/20463$，
$$
    r^{256}\le123688/100000,\qquad
    (123688/100000)^8\le109561/20000=w^2.
$$
由 $\log r\ge1-1/r$ 得结论。于是 $X$ 的指数至多 $3.31-.5-3.31\cdot.85=-.0035$，$L$ 的指数至多 $(.02+.004965-.6375)\delta<-.6\delta$。

## 3. 回到实际最小素因子

令 $t=\log P^-(c)$。若 $t\le\sqrt L$，用第一种情形，$X=x(c)$。若 $\sqrt L<t\le L/\ell^2$，取最大的 $Y=2^j\sqrt L<t,\ j\ge0$，有 $Y<t\le2Y$。于是第二种情形适用，且 $X\le2x(c)$。若 $t>L/\ell^2$，就取第二种情形的 $Y=L/\ell^2$，此时 $\log X=2\log\ell$，并有 $x(c)\ge1$。三种情形均有
$$
      H\le k\log x(c)+\delta\log L
$$
对所有充分大的 $A$ 成立。第二种的严格下端防止将最小素因子本身放入禁止集。共 $O(\ell)$ 组，故 (3) 给出 (1)。分别用在两个截点上，[504 式 (2)](504-cutting-the-original-prime-row-at-the-product.md) 即给 (2)。

## 4. 对数子区间上的版本

在第 2 节任一固定组，另取 $Y\le Y_1\le Y_2\le L/\ell^2$，记 $B_0=(e^{Y_1},e^{Y_2}]$，$N_{B_0}(c)$ 为其中不同素因子的个数，$s=\log(Y_2/Y_1)$。给定 $1\le a,b'\le4$ 且 $ab'>1$，有
$$
   \sum_{N_{B_0}(c)>N}^\circ |M_{D_{r,b}}(c)|
      \ll A L^{\eta+(a+4b')\epsilon/2}
      X \exp\left(\frac{a+2b'-3}{2}s-\frac{N}{2}\log(ab')\right).   \tag{4}
$$
这是让两个权在 $B_0$ 内分别取 $a,b'$，其余允许的素数都取 1。509 的 $E$ 分别是 $\log X+(a-1)s,\ \log X+(b'-1)s$，按 (3) 的第一步即得。若 $s$ 很短，式 (4) 仍有整个 $X$，不能在每个短段各自套用 $3.31s$ 的阈值。

## 5. 复验

[程序](check_510.py) 核有理数不等式、10,447 组网格和 10,000 个前缀，其中 6,896 个超过测试阈值。[AdaptingToTheLeastPrime.lean](AdaptingToTheLeastPrime.lean) 的 9 条局部定理核对数下界、指数和两种截断。`python -B -X utf8 collab/codex/check_510.py`。没有形式化 (1) 的解析输入。
