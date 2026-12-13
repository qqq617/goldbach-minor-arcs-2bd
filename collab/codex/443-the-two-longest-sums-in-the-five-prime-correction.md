# 五素数修正中最大的两枚和中间三枚

## 1. 先在真素数上分出两道界

沿用 [441 式 (8)](441-a-dilated-criterion-for-the-four-prime-remainder.md) 的 $\mathcal H_4^{(441)}$，整数条件、代表点以及 $x\le y\le z\le w,\ x+y+z+w=1,\ \pi,\eta,q=\pi+\eta$ 依 [399 第 1 节](399-retaining-the-larger-factor-in-the-correction.md)。本篇只取
$$
                              w\ge .3746 .
$$
将该段记为 $T_4$。用 $a\le b_1\le c\le d\le k$ 表示把最大槽 $W$ 拆成两枚有序素数后，五枚左素数以 $\log n$ 归一的指数。下标 $b_1$ 区别于右素数 $b$，$a$ 在本篇是指数。记 $T_5$ 为下列条件下的五素数修正，保留 $W$ 的原区间、拆分标签、指定素数以及原权 $(\log v)(\log b)\mu(e)D_{be}(n)$，$D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(be,n)=1}/\varphi(be)$。$W$ 在 $\log v$ 内换成这两枚的乘积。取
$$
 \boxed{\begin{gathered}
    a\ge .13938,\quad a+b_1+c+d+k=1,\quad k=z\in[.27475,.34664],
      \quad d\le .2774,\quad w\le c+d\le q-.13888,\\
        d+k\le q+.0002,\qquad b_1+c+d\le q+.0002 .
 \end{gathered}}                                                     \tag{1}
$$
指数条件在整格代表点上选用。下文同 [386 第 2 节](386-expanding-the-largest-of-four-primes.md)，沿原格取得到的拆分标签作代表，尺度间的一致 $o(1)$ 由固定余量吸收。对逐个充分大偶数 $A$，$L=\log(2A)$，在所引书面输入下
$$
            \boxed{T_4=-T_5+O(A L^{-1/2}).}                         \tag{2}
$$
式 (1) 有直接后果
$$
        b_1\le.1881,\qquad a+k\ge .4373,\qquad a+b_1+c\ge .4373.     \tag{3}
$$
由此可在整个 $T_5$ 先用 [398 式 (1)–(2)](398-three-criteria-for-a-split-of-the-right-prime.md)，选 $y$ 为 $b_1$，把 $b$ 换成该文带负号的平方自由合数权，提取 $b=D V$，其中
$$
          \min(b_1,\pi/3)-.0005\le j=\log_A D\le\pi/2.               \tag{4}
$$
这一步另有一个负号。以下也可先用左侧直接判据消去部分 $T_5$ 再作 (4)。

## 2. 拆分的精度

[382](382-a-pair-or-its-neighbouring-triple.md)、[391](391-two-product-intervals-in-the-four-prime-remainder.md)、[397](397-a-wider-free-slot-and-the-two-product-condition.md) 给出
$$
     .13938\le x\le y,\quad y+w\le q+.0005,\quad z\ge.27475,
        \qquad .529\le q\le.5625,\quad \pi\le.5,\quad\eta\le.0625 .
$$
因此 $y\le.1884,\ w\le.42362,\ z\le.34664$，且
$$
                  z=1+w-(x+w)-(y+w)\ge w-.126 .
$$
照 [399 第 2 节](399-retaining-the-larger-factor-in-the-correction.md)，将 $W$ 换成无不超过 $\lfloor A^{.1336}\rfloor$ 素因子的整数，再减去按非降次序的两枚及三枚素数积。四枚不可能。指定素数不在 $W$ 槽。保留所有原端点和互素条件，穿格、拆分后重复的平方因子、排序及对数分离按 386 处理。此处 $b$ 仍是真素数。两枚、三枚修正中有一枚指数不超过 $.13938$ 的部分先用 [344](344-the-short-prime-through-13938.md) 及其低段估计。

对粗糙整数沿 386 第 3 节降低阈值后截断容斥，取 [385 式 (1)](385-a-free-left-slot-and-two-squarefree-factors.md) 的 $\beta=x+\eta$。写 $h=q-w$，有
$$
 \begin{gathered}
 .10\le h,\quad \beta-h=x+w-\pi\ge .01398,\quad
      \beta\le.2509,\quad q+w\le.9862,\\
   3\beta+h\le.9998,\quad \beta+h\le.4998,\quad
      4\beta+q+w\le1.9998,\quad 2\beta+q+w\le1.4998 .
 \end{gathered}
$$
末行前两项用 $h\le.1879$，后两项把一个 $x+w$ 代以 $q+.0005$。这四项逐项对应 (1) 中两个正部展开后的四种组合。故这部分有任意对数精度。

三枚修正若仍有贡献，$w\ge3(.13938)=.41814$，从而 $z\ge.29214$。用 [324 式 (1)](324-six-primes-and-the-simultaneous-thin-bound.md) 的六素数合计估计，$|\mu(e)|\le\tau_3(e)$。沿 [325 第 5 节末段](325-two-rectangles-and-one-half-weight.md)，先在窄带标签上取绝对值，每组标签只有固定种还原 $W$ 和原四枚标签的办法，原格互斥。此处只付一次 $O(A L^{-1/2})$。

## 3. 留下两道上界

余下两枚修正的每一枚至多 $w-.13938<z$。因此 $k=z$，将拆分的两枚指数记为 $r\le s$，则
$$
        w\le c+d=\max(x+y,y+s,r+s)\le q-.13888 .
$$
的确 $y+w\le q+.0005$，$x+y$ 用 $w-x\ge.1862$，$y+s$ 用 $r\ge.13938$，$r+s$ 用 $y\ge.13938$。若 $d\ge.2774$，由 [323 第 1 节推论](323-five-primes-with-a-large-factor.md) 处理。下面 $d\le.2774$。使用 [417 式 (2)](417-a-marked-prime-in-any-short-product.md) 时取 $l=be,t=1$，$U$ 是所选两枚，标记指数为 $d$，其余左素数在 $m$ 的除数权中。该文对 $m$ 只需权的包络。写 $\nu=\log_A U$，$f=\nu-q$，则三项需验的上界为
$$
    3\nu-q-1-d\le-.0002,\quad
    1.25\nu-q/4+d/2\le.7498,\quad \nu+1.5d\le.9998.                  \tag{5}
$$
$d\le.279$，末项可省去 417 的正部。

* 若 $\nu=d+k\ge q+.0002$，则 $\nu\le1-3(.13938)=.58186$。首项写成 $2\nu+k-q-1$，至多 $-.01864$，次项至多 $.733775$，末项至多 $.99796$。
* 若 $\nu=b_1+c+d\ge q+.0002$，则 $\nu=1-a-k\le.58587$，$b_1\le\nu/3<.205$。因 $c+d+q\le.98612$，直接用 [323 式 (3)](323-five-primes-with-a-large-factor.md) 取标记 $b_1$。

这些估计均给任意固定对数精度。用 $b_1\le q+.0002-w$ 及补集得到 (3)，取合计即得 (2)。

后续如仅对部分原四素数格的全部拆分作了估计，可在这些原格的并集上使用 (2)。未处理的原格仍按原四素数和保留。

## 4. 局部复验

[LongestCorrection.lean](LongestCorrection.lean) 核对粗糙项、最大槽、两枚和、三枚和与 (3) 的连续参数。[check_443.py](check_443.py) 在最小素因子至少为 11 且小于 $11^4$ 的 3344 个整数上核对分拆符号，包含 171 个三因子例。整数网格上另有 2776 次两枚和检验、1996 次三枚和检验，两组允许相交。这些只检查局部代数，不证明解析输入。
