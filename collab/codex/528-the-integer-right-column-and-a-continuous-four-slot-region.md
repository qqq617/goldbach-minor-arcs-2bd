# 任意整数右内列和一个连续的四槽区域

## 1. 三条严格不等式

取 [417 第 1 节](417-a-marked-prime-in-any-short-product.md) 的独立整格，$U\asymp N$ 是一至三枚不整除 $A$ 的左素数之积，每枚的指数至少 $.1336$。取 $m\asymp M,\ l\asymp P,\ t\asymp S,\ MN\asymp_{\log} A$，$(lt,A)=1$，$\lambda_{m,l}$ 与 $\beta_t$ 各有固定次除数幂与对数幂包络，$\alpha_U$ 计左短积标签。$t$ 可以是任意整数，允许 $(l,t)>1$。写
$$
 \nu=\log_A N,\quad \sigma=\log_A S,\quad q=\log_A(PS),\quad
 f=\nu+\sigma-q,\quad h=\nu+\sigma+q-1 .
$$
设 $.529\le q\le.6015$，下列严格不等式有固定余量，
$$
     \boxed{\qquad f>0,\qquad 2h<\sigma,\qquad 3h<2\nu .\qquad}       \tag{1}
$$
则在 417 第 2–4 节和 [520](520-a-fourier-sign-with-positive-ray-sums.md)–[527](527-a-primitive-fourth-moment-for-squarefree-denominators.md) 的书面估计下，逐个充分大的偶数 $A$ 及任意固定 $J>0$，
$$
 \boxed{\displaystyle
       \sum_{m,l,U,t}\lambda_{m,l}\alpha_U\beta_t
          \left(\mathbf1_{lt\mid A-mU}
              -\frac{\mathbf1_{(lt,mU)=1}}{\varphi(lt)}\right)
                  \ll_J A L^{-J},\qquad L=\log(2A).}                 \tag{2}
$$
(1) 蕴含 $0<f<h<\min(\sigma,\nu)$，且 $5(\nu+\sigma)<7(1-q)$。因此 $\nu+\sigma<.6594<2/3,\ f<.1304<.1336$。$.6015$ 是沿用 417 的外框，实际上 (1) 强制 $q<7/12$。这里无需 [523](523-removing-the-entire-second-box-by-primitive-classes.md) 中对 $\nu$ 的另一个上界，内列也没有素因子大小要求。

## 2. 先付极大平方因子

依 417 第 2 节先截到 $\tau(t),|\beta_t|\le L^{C_2}$，$C_2$ 随所需精度选定。可在超限项多提取一个任意高的对数幂，再用真项的移位除数矩和中心的调和除数矩。选固定 $\epsilon>0$ 使 $2\epsilon<\sigma-h$。若 $a^2\mid t$ 有某个 $a>A^\epsilon$，真项中 $a^2$ 必整除非零的 $X=|A-mU|\ll A$。这样的 $X$ 有 $O(A^{1-\epsilon})$ 个，每个付除数级重数。中心按
$\sum_{a>A^\epsilon}\sum_{a^2\mid t,\ t\asymp S}1/t\ll A^{-\epsilon}$，
其余除数级损失可吸收。这一步先在原和删除，删后仍为 $t$ 的独立权。

现在按 417 的第一轮方差，$\delta=(t_1,t_2)$，$F=N/P,\ H=L^{C_1}PS^2/M$。大公因子及相同短积、完整周期、混合项的各处余量分别用 $F^{-1}$ 和 $\delta^{-1}$、$P L^{C_3}/N$、$S\sqrt{NS}/M$。小导子在一枚左素数上用 Siegel–Walfisz，原槽上的对数权先分部求和。保留 $\delta\le L^{C_3}$，写
$$
   t_1=\delta s,\quad t_2=\delta r,\quad
   U_1=u,\quad U_2=d,\quad u-d=l\delta g>0 .
$$
另一方向交换。按 [476 第 2 节](476-a-short-right-factor-beyond-the-old-diagonal.md)，$f<.1336$ 给 $(u,d)=1$，再有 $(ur,ds)=1$。在 $m$ 上 Poisson，实相位、帽、$s$ 的区间和权按同节分离，非零频率为 $H/\delta$ 尺度。此时
$$
      c=ur,\quad x\equiv A g\bar d\bmod c,\qquad
          b=(x,c)=(g,r),\quad C=NS.
$$
每份 $s\asymp S/\delta$ 有 $\tau(s)\le L^{C_2}$，且 $s=j^2 v$ 的唯一平方自由分解满足 $j\le A^\epsilon$。

## 3. 约分后按最大平方因子分列

对 $c\asymp C/\delta$，设内列为
$$
          T(c,x)=\sum_{\substack{s\asymp S/\delta\\(c,s)=1}}
              \sum_{k\ne0}\psi_s(k\delta/H)\mathrm e_c(k x\bar s) .
$$
固定模式的帽可随 $s$ 变化，固定各阶导数的对数幂及分离总量按 476 提出。支集若为固定倍或固定对数幂倍，先放大 $H$ 相应倍数，再归一导数。固定 $b=(x,c)$，写 $c=bc_0,\ x=bx_0$。按 [522 第 3 节](522-primitive-residues-and-bounded-common-factors.md) 先删 $s$ 与 $b$ 不互素的项。固定 $j$，要求 $(j,c_0)=1$，可以去掉限制此条件的外位置后用非负矩放大。因
$$
         \mathrm e_c(k x\bar s)
            =\mathrm e_{c_0}(k x_0\overline{j^2}\bar v),
$$
只须把可逆类乘 $\overline{j^2}$。即使 $(j,v)>1$ 仍正确。

取 527 的 $Y=2A$，$K=\lfloor(\log(3+\log Y))^3\rfloor$。由 $\omega(v)\le\log_2 \tau(s)\le K$，可用其式 (1)。具体地，$v$ 的尺度 $S'\asymp S/(\delta j^2)$ 大于 $H/\delta$ 固定幂。对每个 $x_0$ 换取 $\asymp S'\delta/H$ 个代表，分离实相位，如 522 第 3 节。这里的互反对全部 $(c_0,v)=1$ 成立。将 $v$ 拆成固定多个倍区间后，该份的第四次方和至多
$$
        \lesssim\left(\frac{C^2}{b^2}
                       +\frac{S^3 H}{j^6}\right)
                         \frac{(S H)^2}{j^4}.
$$
$\lesssim$ 允许任意预定小幂，已吸收 $\delta$ 和 $L^{O(K^2)}$。取四次根后按 $j$ 合计只损调和和。再对 $b\asymp B$ 求和，得到
$$
 \sum_{c\asymp C/\delta}\sum_{\substack{x\bmod c\\(x,c)\asymp B}}
      |T(c,x)|^4\lesssim (C^2/B+B S^3 H)(S H)^2 .                  \tag{3}
$$
固定 $u,d$ 后 $g\mid u-d$，$b\mid g$，$b\mid r$，所以原位置数 $\lesssim N^2 S/B$。给定 $c,x$，$r\mid c$，$g/d$ 既约且由 $FN<C/\delta$ 的固定余量唯一确定，如 [517 第 3 节](517-a-right-prime-and-the-actual-projective-sample.md)。因此所需的一次绝对和 $\mathcal R_B$ 满足
$$
    \left(\frac{\mathcal R_B}{N^2 S^2}\right)^4
          \lesssim \frac{H^2}{B^4 S}+\frac{H^3}{B^2 N^2}.
$$
由 (1) 有固定幂节省，逐个模式及公因数合计，照 517 的归一化和第一次 Cauchy 即得 (2)。

## 4. 右除数轴上的应用

按 [446 第 1 节](446-six-remaining-right-factorizations-in-two-boxes.md) 取 $X,Y_1,Z,T$ 四个左槽，前三槽各一枚真素数，$T$ 允许一枚或两枚真素数，每枚指数至少 $.13938$。用 $x,y,z,t_0$ 表示四个指数，仍要求和为 1。取 [398 第 1 节](398-three-criteria-for-a-split-of-the-right-prime.md) 的原权、单位中心、端点及独立物理格。以下连续区域内，每格原和在所用书面输入下均为 $O_J(A L^{-J})$，
$$
 \boxed{\begin{gathered}
 .151\le x\le.160,\quad .258\le y\le.268,\quad
 .280\le z\le.290,\quad .286\le t_0\le.303,\qquad
                    2z-y\le.312,\\
 .499\le\pi\le.5,\qquad .062\le\eta\le.0625,\quad q=\pi+\eta .
 \end{gathered}}                                                       \tag{4}
$$
先用 398 第 2 节，标记 $X$，$x<\pi/3$。右素数已换成平方自由合数筛权，$b=D W,\ d=\log_A D\in[x-.0005,\pi/2]$。仍用该文分列，比较、最小前缀及所有标签的有限分离按 [306 第 4 节](306-three-right-groups-in-the-high-range.md)。按下表自上而下选第一条适用的行。

| $d$ 的条件 | 短积 | 公共模数 | 所用估计 |
|---|---|---|---|
| $d\le 2y-.3749$ | $X Y_1$ | $W e$ | 417 式 (2)，标记 $Y_1$ |
| $d\le y-\eta-.0001$ | $Y_1$ | $D e$ | 本篇 (1)，内列 $W$ |
| $d\le \pi-t_0+.00015$ | $Z$ | $D e$ | 本篇 (1)，内列 $W$ |
| 其余 | $T$ | $W$ | 398 式 (3)，$s_0=D,\ r_0=e$ |

首行 $.00015\le f=x+y+d-q\le.0281$，下界由 $2y\ge d+.3749,\ d\ge x-.0005$ 得。于是 $3f+2q-y\le.9998,\ q+1.25f+y/2\le.7498,\ q+f+1.5y\le.9998$，$y<.279$。

中两行取 $\nu=y,z$，$\sigma=\pi-d$。依次有
$$
 \begin{array}{c|ccc}
    & f=\nu-\eta-d\ \text{下界}
    & 2\nu+\pi-d+2q-2\ \text{上界}
    & \nu+3(\pi-d)+3q-3\ \text{上界}\\ \hline
  Y_1 &.0001&-.0001&-.0013\\
  Z   &.00335&-.0004&-.1
 \end{array}
$$
第二行的末项用 $y\le(d+.3749)/2,\ d\ge.1505$，第三行的中项用 $2z-y\le.312$。末行 $t_0+\eta+d\ge q+.00015,\ 2(t_0+\eta)+d\le.981,\ t_0+\eta+q\le.928$。$D$ 平方自由，$T$ 的两种取法都符合 398。比较只用于选整格，代表与实际指数的一致 $o(1)$ 由各处严格余量容纳。

这给 [523 式 (5)](523-removing-the-entire-second-box-by-primitive-classes.md) 原格的另一条证明，并包含 $(.155,.260,.286,.299;.5,.0625)$，在该点 [445](445-the-union-of-right-divisor-intervals.md) 原区间并仍缺 $(.19735,.20115)$。第一盒中心的 $2z-y=.320$ 没有通过 (4)。

## 5. 复验

[程序](check_528.py) 核 799 个平方自由分解、358,676 个相位、四行分别 9,144、20,264、17,632、32,032 个端点位置及三个原区间缺口。[RightIntegersByPrimitiveMoments.lean](RightIntegersByPrimitiveMoments.lean) 的 8 条定理核 (1) 的推论、归一化、四段连续余量等。运行 `python -B -X utf8 collab/codex/check_528.py`。解析估计和 (2)、(4) 尚未形式化。
