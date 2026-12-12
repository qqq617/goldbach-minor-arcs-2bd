# 四枚左素数的固定区间和右侧自由整数

## 1. 余项

沿用 [308 式 (8)](308-four-slots-through-529.md) 的 $\mathcal T_3$。$A$ 是充分大的偶数，$L=\log(2A)$。取 $a,p_1,p_2,p_3,b$ 为素数，$v=p_1p_2p_3,\ n=av$，$e$ 为正整数。保持
$$
 \begin{gathered}
 \lfloor A^{.1336}\rfloor<a\le\lfloor A^{1/4}\rfloor,\quad
 \lfloor A^{.1336}\rfloor<p_1<p_2<p_3,\quad p_3^2<v,\quad v>U,\quad
 U=\lfloor A^{1/16}\rfloor,\\
 \lfloor A^{63/64}\rfloor<n<A-\lfloor A^{63/64}\rfloor,\qquad (n,A)=1,\\
 \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad e\le U,\quad
 (be,A)=1,\qquad A^{.529}<be\le A^{9/16}.
 \end{gathered}
$$
权为 $(\log v)(\log b)\mu(e)D_{be}(n)$，其中 $D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$。把四枚左素数连同 $a$ 一起按指数 $\log_A$ 排成 $x\le y\le z\le w$。有 $w\le y+z$，因为最大者若为 $p_3$ 可用 $p_3^2<v$，若为 $a$ 则 $y+z>.2672$。令
$$
       \nu=\max(x+w,y+z),\qquad \lambda=\min(x+w,y+z).
$$
用 $u=ds$ 表示较大一对的原整数积，$\sigma=\log_A s$ 为这对中较小的指数，$d_0=\nu-\sigma$。相等时取 $x+w$ 作较大的一对。写 $\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。

保留以下两项，所有新条件都只取决于左边的四枚素数。

* $\mathcal C_4$ 是 $\mathcal T_3$ 中 $y+z>.5705,\ y>.281$ 的部分，右权不变。这里 $x\le.14425,\ w<.2959,\ x+w<.4295$。特别是 $a$ 必为最小者。
* $\mathcal F_4$ 取 $.512<\nu\le.5627$。按下表第一条符合条件的行给定 $\zeta,k$。令 $Z=\lfloor A^\zeta\rfloor$，将 $\mu(e)$ 换成 [321 式 (1)](321-inverting-the-short-prefix.md) 的 $F_{Z,k}(e)$。故 $e=D i,\ i>Z$，右系数为 $-B_{Z,k}(D)$，仍取 $D i\le U$ 及上列其余限制。$D$ 不表示单位类中心。

| 条件 | $\zeta$ | $k$ | $\log_A D$ 严格上界 |
|---|---:|---:|---:|
| $.2175\le\sigma\le.271$ | .0305 | 2 | .032 |
| $d_0\le.3945,\ \sigma\le.2774$ | .021 | 2 | .0415 |
| $d_0\le.4065$ | .015 | 4 | .0475 |
| 其余 | .0025 | 24 | .060 |

在所引书面输入下，逐个充分大的偶数有
$$
 \boxed{\displaystyle
  \mathcal T_3(A)=\mathcal C_4(A)+\mathcal F_4(A)+O(A L^{-1/2}),\qquad
  I(A)=2\mathcal C_4(A)+2\mathcal F_4(A)
               +\mathcal U_{6,\rm free}(A)/60+O(A L^{-1/2}).}        \tag{1}
$$
第二式代入 [320 式 (3)](320-a-fixed-half-weight-for-the-six-factors.md)。以下给出第一式。$k$ 只按行改变，$(k+1)\zeta\ge1/16$。各行的 $D$ 上界由 $D\le U/(Z+1)$ 得到。前两行系数仅为两个卷积之和，详见 321 式 (3)。

## 2. 先去掉 $\nu\le .512$

先照 [304 第 2 节](304-four-slots-through-21-over-40.md) 和 308 处理端带、重复素数、排序与物理格。权的除数幂可以依赖最大的 $k$。除本节薄段外，要求任意固定 $J$ 的 $O_J(AL^{-J})$，在估计完格数与固定阶矩后选各格所需的精度。$n,A-n\ge A/L^{C_0}$，于是
$$
       .99999\le x+y+z+w\le1 .
$$
新添的固定指数端点穿格只需数有一个相应除数的母整数。相对宽 $L^{-C}$ 时数量 $\ll A(L^{-C}+A^{-.1336})$，再用 319 的移位矩和中心调和矩。两对相近时若须确定较大者，在一个左格上按某一代表选择即可，两者指数相差 $o(1)$ 时都在本节。所有有固定余量的指数比较都容许一致的 $o(1)$ 扰动。

在切 $e$ 以前按左格及 $b$ 倍区间选取 $u/b\ge L^{B_*}$ 的块。未达到该门槛的整块符合 [302 式 (1)](302-a-thin-left-product-and-the-endpoint-prime.md)，因 $u\ge\sqrt n$ 在代表点成立。对其并集使用该文式 (2)，在 $e$ 上取 $U$ 和 $\min(U,\lfloor A^{.529}/b\rfloor)$ 两个前缀之差。由 $\log v\le L$，合计费用 $O(A L^{-1/2})$。这时仍有原来的 $\mu(e)$。

其余切 $e$ 的倍区间，按 012 保留精确的右侧比较。若 $\lambda\ge\pi+.0001$，用 [298 式 (2)–(3)](298-the-lower-half-products.md)。否则 $\pi\ge.48789$。在 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 取 $j=1,\ \rho=\eta$，$\sigma\le.19$ 时取 $\tau=\sigma+\eta$，其余取 $\tau=\sigma$。由 $.1336\le\sigma\le.256$ 得
$$
 \begin{gathered}
 3\nu-\pi+2\eta-1-\tau\le-.0168,\qquad
 \tfrac32(\nu+\eta)-1\le-.138,\\
 \nu+\eta+1.5\tau-1+7/192+\tfrac23(1/4-\tau)_+\le-.005 .
 \end{gathered}
$$
最后一式的左端关于 $\tau$ 单调，使用 $\tau\le.256$。这就处理了本节所有格，以下 $\nu>.512$。

## 3. 当 $\nu\ge q+.0002$ 时的整模估计

本节允许原 $\mu(e)$，也允许表中的 $F_{Z,k}$ 或两权之差。将 $be$ 整体放在首次 Cauchy 的外列，权的平方代价只有固定对数幂。各格内有
$$
 \begin{array}{c|ccc}
 \nu & \nu\ \text{的上界} & 2\nu-\sigma & \nu-\sigma\\ \hline
 x+w &\min(.6,1-2\sigma)&\le1&\le.4332\\
 y+z &.5776&\le1&\le.3664 .
 \end{array}                                                       \tag{2}
$$
对首行用 $w\le y+z$，第二行用 $z\le w$，均用 $x\ge.1336$。写 $f=\nu-q,\ h=\nu+q-1$。

**辅助素数。** 若 $\sigma\le.205$，或 $\nu=x+w$ 且 $\sigma\le.215$，按 [309 第 2 节](309-six-slots-through-1099-over-2000.md) 和 [013](moments/013-the-smallest-left-product-above-the-midpoint.md)，取 $r_0=.0001$。这里 $f\le.071$，仍比两枚左素数的指数小，$f-r_0\ge.0001$，$h-\sigma\le-.0043$，$f+h/2-\sigma\le-.047$。两素数乘积的完整周期及混合项见 304 第 3 节，后者 $1.5\nu-1\le-.1$。辅助模数指数不超过 $f+r_0$，小于 $d_0\ge\sigma$。$2\nu-\sigma\le1$ 支付对角，补全零频用 $2h-\nu\le-.275$。非零模式在 309 式 (3) 后的两个指数满足
$$
 \begin{aligned}
   7/64-1+(\nu+q)/2+1.5(\sigma+r_0)&\le-.0017,\\
   7/64-1/2+1.5(\sigma+r_0)+(7/64)(h+\sigma+r_0)&\le-.027 .
 \end{aligned}
$$
$\sigma\ge.205$ 的延伸只用在首行，代入 $\nu\le1-2\sigma$。各项可支付充分小的固定容斥指数。

**六阶矩。** 余下 $\sigma\le.245$ 时 $\nu\le.5776$，因为首行此时 $\sigma>.215$。按 012 取 $j=e,\ \tau=\sigma$。有 $3\nu-q-1-\sigma\le-.0012$，六阶谱指数至多 $-.0027$。故已覆盖。

**指定内列为素数。** $\sigma>.245$ 时只能为第二行，因首行给 $\nu<.51$。略去 $\mathcal C_4$，故有
$$
 (\sigma\le.281,\ \nu\le.5776)\qquad\text{或}\qquad
 (\sigma\le.28525,\ \nu\le.5705).
$$
用 [303 第 3 节](303-the-short-prime-and-the-middle-pair.md) 的推导。该处需要的 $f$ 下界 $.0005$ 可在本范围换成 $.0002$，因实际只需 $F$ 超过固定对数幂、在 $t\mid(l,A)$ 的去除中取更小的固定截断指数。这里
$$
 f\le.0486,\quad h\le.1401,\quad 2f+h-\sigma\le-.0412,\quad
 7/64+f+h/2-\sigma\le-.016,\quad 2h-q\le-.28.
$$
记
$$
 \mathscr S(v_0,s_0,q)=v_0+1.5s_0-1+
    (1/4+(v_0-q)/4-s_0)_+
    +\frac{(10s_0-27h_0+40(s_0/4-h_0)_+)_+}{134},\quad
 h_0=v_0+q-1.                                                       \tag{3}
$$
这上估 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md) 中不同素数的那一项。在上述两区间 $\mathscr S(\nu,\sigma,q)\le-.0002$。确实展开正部后关于 $\nu,\sigma$ 单调递增，关于 $q$ 单调递减，分别代入两组上端和 $.529$ 即可。至此所有不在 $\mathcal C_4$ 的整模格均受控。特别地 $\nu>.5627$ 必符合本节的下界。

## 4. 当 $.512<\nu\le q+.0002$ 时分离自由整数

本节只需估计 $\mu-F_{Z,k}$。在每一非空组合取一组实际右标签。按 [321 式 (4)](321-inverting-the-short-prefix.md)，只须在 $P^+(e)\le Z$ 上处理 $V_{Z,k+1}$。置
$$
                    B=\nu-\pi-\zeta-.0002 .
$$
若 $B\le0$ 取 $j=1$。若 $B>0$，有 $B\le\eta-\zeta$，全格 $e\ge A^B$，按 321 第 2 节取首个达到 $A^B$ 的前缀 $j$，有 $j<A^{B+\zeta}$。以 $e=j r,\ \xi=\log_A j,\ \rho=\log_A r$，在 012 取 $l=bj$。尺度满足
$$
 \begin{gathered}
     f=\nu-\pi-\xi,\qquad v_0=\nu+\rho=q+f,\qquad h=2q+f-1,\\
                         .0002\le f\le\zeta+.0002 .                 \tag{4}
 \end{gathered}
$$
$j=1$ 时下界由 $\nu-\pi>.012$ 得到。首达是按整个整数选出的，只在有实际分解的 $j,r$ 倍区间上分离，故 (4) 在应用方差时最多变动 $o(1)$。右列固定阶除数包络的处理按 319 第 3 节。两素数的区间条件和 $\log v$ 按 303 分离，短列不带随右列而变的素数筛选。

**对角。** 表中第二行在 $\sigma<.189$ 时、第三行在 $\sigma<.171$ 时将 $r$ 并入内列，即 $\tau=\sigma+\rho$。其余统一用 $\tau=\sigma$。两种情况分别有
$$
 \begin{array}{ll}
 \tau=\sigma+\rho:&
     2f+h-\tau=2f+d_0+q-1\le-.0006,\qquad \tau\le.2515,\\
 \tau=\sigma:&
     2f+h-\tau=3f+2q-1-\sigma\le-.0004 .
 \end{array}                                                       \tag{5}
$$
第二式按表四行依次使用 $\sigma\ge.2175,.189,.171,.1336$。混合项指数 $1.5v_0-1\le-.11$。

**非零频率。** 第二至第四行且 $\sigma\le.25$ 时，012 式 (3) 的六阶谱指数
$$
     v_0+1.5\tau-1+7/192+\tfrac23(1/4-\tau)_+\le-.0025
$$
由 $v_0\le q+.0212,\ \tau\le.2515$ 直接得到。其余情况 $\tau=\sigma$，且 $\sigma\ge.2175$。按 [319 第 2 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 用 301，此时 $d$ 只含一枚素数，其指数至少 $\sigma$，远大于 $f$。有
$$
 \begin{gathered}
 .058\le h\le.1557,\qquad f+h-\sigma\le-.031,\qquad 2h-q\le-.25,\\
       v_0+1.5\sigma-1+7/64+f+h/2-\sigma\le-.047 .
 \end{gathered}
$$
所以补全零频、同素数的非零模式均有固定余量。对不同素数用 (3)。按前三行分别代入
$$
  (\sigma,f)\le(.271,.0307),\quad (.2774,.0212),\quad (.28135,.0152).
$$
最后一组也覆盖表格第四行，此处用 $\sigma\le\nu/2$。展开正部后 $\mathscr S(q+f,\sigma,q)$ 对 $\sigma,f$ 递增，对 $q$ 非降，代入 $q=.5625$ 均至多 $-.0002$。因此本节有任意负对数幂节省。

由第 3 节，$.512<\nu\le.5627$ 内采用整模估计的格也能处理两权之差。故两部分合回时无需再保留 $\nu\le q+.0002$ 这条与右侧变量相关的限制。此即 (1)。

## 5. 复核与边界

运行 `python -B -X utf8 collab/codex/check_322.py`。[复算](check_322.py) 用整数卷积和递推求逆两条途径检查 384,000 组 $(e,Z)$，含 354,451 组有大素因子的整数，其中 127,825 组非平方自由。另检验 117,540 组有理尺度，表中四行及第 3 节的各个分支均有样本。[FourIntervals.lean](FourIntervals.lean) 中 13 条局部引理连同 [321](TruncatedInverse.lean) 的 14 条，已在锁定的 Lean 4.36.0 和 Mathlib 下复编，无警告，公理均限于三项标准公理的子集。

(1) 是书面规约。还须给出三项的合计估计及独立核查所引的解析输入。例如 $x=.134,\ y=.288,\ z=.2885,\ w=.2895$ 且 $q=.5625$ 时，$\mathscr S(y+z,y,q)=.0085$，确实未由第 3 节处理。
