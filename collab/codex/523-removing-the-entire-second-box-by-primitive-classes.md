# 用本原剩余类估计消去第二盒的三项

## 1. 改进内列判据

沿用 [518 第 1 节](518-reduced-fractions-for-a-composite-right-column.md) 的全部算术条件、$t=jv,\ j\asymp R,\ v\asymp V$（素数），以及 $\nu,a,w,q,f,h,N,S=RV,H$。此处 $V$ 为素数尺度，[522](522-primitive-residues-and-bounded-common-factors.md) 中的纵横比对应 $V/H$。将 518 式 (1) 换成
$$
 \boxed{\begin{gathered}
     .529\le q\le.5625,\qquad 0<f<.1336,\qquad
              \nu+a+w<2/3,\quad \nu+a<2w,\\
                   2h<w,\qquad 3h<2(\nu+a).
 \end{gathered}}                                                     \tag{1}
$$
严格处均有固定余量。则在 518 所用第一次方差和 [520](520-a-fourier-sign-with-positive-ray-sums.md)–[522](522-primitive-residues-and-bounded-common-factors.md) 的书面估计下，
$$
    \sum_{m,l,U,j,v}\lambda_{m,l}\alpha_U\beta_j\gamma_v
                  D_{l j v}(mU) \ll_J A L^{-J}                     \tag{2}
$$
对逐个充分大的偶数 $A$ 和任意固定 $J>0$ 成立。联合内权 $\beta_{j,v}$ 时，末行换成 $2h+a<w,\ 3h+a<2(\nu+a)$。外权 $\lambda_{m,l}$ 仍可联合。特别地，单素数 $j=1$ 的情形不再要求 [517](517-a-right-prime-and-the-actual-projective-sample.md) 中的 $2h<\nu$。

## 2. 单素数时的本原性

先令 $j=1$。按 517 第 2 节，在第一轮 Poisson 之后，非零差的位置为
$$
     c=u r,\qquad u-d=l g>0,\qquad
         x\equiv A g\bar d\bmod c,\quad c\asymp C=NV .
$$
$r$ 是第二份内素数。$(A,c)=(c,d)=1$。又 $(u,d)=1$ 给 $(g,u)=1$，而 $f<h<w$ 给 $g<r$。所以 $(x,c)=1$。原像证明只要求 $FN<C$ 和这几个单位条件，$F=N/P$，$P$ 为 $l$ 的尺度。

第一次方差中的完整周期用 $P/N=A^{-f+o(1)}$ 和一枚真素数的 Siegel–Walfisz，混合项相对 $\lesssim A^{1.5(\nu+w)-1+o(1)}$，相同短积及大公因子仍按 [417 第 2–3 节](417-a-marked-prime-in-any-short-product.md)。这些步骤没有用到 $2h<\nu$。剩下 517 式 (4) 中的位置数 $\lesssim N^2 V$，重数 $\lesssim1$。应用 522 式 (1)，取满表参数 $V$，$C<V^3$，得
$$
 \begin{aligned}
     \mathcal R^4
       &\lesssim (N^2 V)^3\, (C^2+V^3 H)(V H)^2,\\
     \boxed{\displaystyle
       \left(\frac{\mathcal R}{N^2 V^2}\right)^4
              \lesssim \frac{H^2}{V}+\frac{H^3}{N^2} .}             \tag{3}
 \end{aligned}
$$
两项均有固定幂节省，即得 (2) 的这一特例。这里的本原性依赖于在使用第四矩以前仍保留 $r$ 的素性。

## 3. 两个不同的公因数

回到 $j$ 可动的情形。取 518 第 2 节已经归约的 (3)，那里只需 $0<f<.1336,\ \nu+a+w<2/3,\ f<h<w$ 及原算术条件。仍固定 $\delta\le L^{C_2}$，写
$$
 t_1=\delta i v,\quad t_2=\delta r,\quad
 u-d=l\delta g>0,\quad c=ur,\quad
            x\equiv A g\overline{di}\bmod c,\qquad C=NS .
$$
此时 $c\asymp C/\delta$，且
$$
         b=(x,c)=(g,c)=(g,r),\qquad t_*=(g,i).
$$
前者用 $(A,c)=(di,c)=(g,u)=1$，后者用于把 $g/(di)$ 约分。按 $b\asymp B,\ t_*\asymp T$ 分块。

固定 $u,d$ 后，$g$ 是非零差的除数，$b,t_*$ 又是 $g$ 的除数。$r$ 是 $b$ 的倍数，$i$ 是 $t_*$ 的倍数。故总位置数 $\lesssim N^2 S R/(B T)$，原像数按 518 第 3 节至多 $\lesssim T$，仍因 $f<w$ 保证交叉乘积足够小。用 522 式 (3) 及四次 Hölder，吸收对数级 $\delta$，得到
$$
 \begin{aligned}
   \mathcal R_{B,T}^4
      &\lesssim \left(\frac{N^2 S R}{B T}\right)^3
              T\left(\frac{C^2}B+B V^3 H\right)(V H)^2,\\
 \left(\frac{\mathcal R_{B,T}}{N^2 S^2}\right)^4
      &\lesssim T^{-2}
            \left(\frac{H^2}{B^4 V}+\frac{H^3}{B^2(NR)^2}\right).
 \end{aligned}                                                       \tag{4}
$$
若按联合权先固定 $i$，位置数 $\lesssim N^2 S/B$，给定 $c$ 时乘 $\bar i$ 保持 $(x,c)$，重数 $\lesssim1$。按 $i$ 求和后 (4) 右侧的 $T^{-2}$ 换成 $R$。各块求和即得第 1 节的两条断言。这里并不需要把 $r$ 换回一枚素数。

## 4. 应用到第二盒

用 [446 式 (2)](446-six-remaining-right-factorizations-in-two-boxes.md)。在第二盒的 $45,135,1115$ 中，编号 5 始终是单独的一枚素数，作为 $v$。本篇的 $j$ 固定取 1。446 式 (1) 中原有的 $j$ 仍留在 $e$ 内，整个 $e$ 和其余右素数都归入 $l$。取 $U=Z,\ m=XYT$，所有单位条件、原乘积窗、对数权和分部求和与 [517 第 5 节](517-a-right-prime-and-the-actual-projective-sample.md) 相同。这次覆盖整个区间
$$
       .28695\le\nu\le.28705,\quad .28965\le w\le.29580,\quad
                       .5624\le q\le.5625 .
$$
确实 $.0141\le f\le.02045,\ \nu+w<.583,\ \nu<2w$，而
$$
    2h-w=2\nu+w+2q-2\le-.00510,\qquad
    3h-2\nu=\nu+3w+3q-3\le-.13805 .
$$
故三项各自满足 (2)。在 446 及本篇的书面输入下，逐个充分大的偶数 $A$ 有
$$
   \boxed{\displaystyle
      {\rm II}:\quad \mathcal T_{45},\ \mathcal T_{135},\
              \mathcal T_{1115},\ \mathcal T \ll_J A L^{-J}.}        \tag{5}
$$
(5) 指四个量的绝对值各有此界，保留 446 允许的四槽及 $T$ 为两枚素数之积的标签。它消去了 [519 式 (1)](519-the-second-left-prime-at-the-right-cut.md) 仍保留的第二盒部分。对于第一盒，取 $U=Z$、$v$ 为编号 6 时，即使三个指数全取下端，也有 $2\nu+w+2q-2\ge .00435$。第一盒和完整余式仍待证。

## 5. 复验

[程序](check_523.py) 检查 45,819 个位置，其中 677 个同时有 $b>1,t_*>1$，另核 324 组有理费用和第二盒的 16 个端点。[RightColumnOnPrimitiveClasses.lean](RightColumnOnPrimitiveClasses.lean) 的 8 条定理覆盖两个公因数中的整除关系、(4) 的两种归一化及连续余量。运行 `python -B -X utf8 collab/codex/check_523.py`。本原第四矩、第一次方差和 (5) 尚未形式化。
