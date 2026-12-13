# 四素数余项的最小槽统一超过 $.14284$

## 1. 结论和分支

在 [456 第 4 节](456-the-short-prime-through-14284-at-the-upper-moduli.md) 的真素数余项中保留 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 的原标签、次序、端点、互素、指定素数和单位中心。四枚左素数的代表指数 $x\le y\le z\le w$ 按 $\log n$ 归一，$x+y+z+w=1$。右素数及 $e$ 的指数为 $\pi,\eta$，$q=\pi+\eta$。在本文及上游所列书面输入下，逐个充分大偶数 $A$，$L=\log(2A)$，有
$$
 \boxed{\displaystyle
     I(A)=2\mathcal H_4^{(457)}(A)+O(A L^{-1/2}),\qquad
     \mathcal H_4^{(457)}
       =\mathcal H_4^{(456)}\ \text{保留代表点 } x>.14284 .}          \tag{1}
$$
这只是对实际余项的整格删选。没有把 456 的一般短素数和推广到不满足该文式 (1) 的所有分列权，也未得到 $\mathcal H_4^{(457)}=o(A)$。

现在只需处理
$$
 \begin{gathered}
    .13938\le x\le.14284,\qquad .53475\le q\le.5625,\qquad
     2\pi+\eta/2\le7x+.0001,\quad \pi\le.5,\quad \eta\le.0625,\\
    y\le.2774,\quad y+w\le.60,\qquad
      .512\le\max(x+w,y+z)\le q+.00021 .
 \end{gathered}                                                     \tag{2}
$$
第一行由 456 删格后的必要条件得到，第二行用 [418 式 (1)](418-direct-choices-and-divisor-windows-for-four-primes.md)。取 $w\le.3746$ 时直接查四枚，$w\ge.3746$ 时按 [443 式 (1)–(2)](443-the-two-longest-sums-in-the-five-prime-correction.md) 先把最大槽拆为两枚修正。边界重合时选前一支。能在原来右素数 $b$ 上直接用 [417 式 (2)](417-a-marked-prime-in-any-short-product.md) 的格先做。其余使用 [445 式 (1)](445-the-union-of-right-divisor-intervals.md)，右合数分解 $b=D V$，$j=\log_A D$，$j_0\le j\le \pi/2$。这里 $D,V$ 只记标签，权和符号均用 445 原式。

## 2. 算术判据的记号

以下 $\mathrm M(s,f)$ 表示 417 式 (2) 的整套不等式，$s$ 为标记指数，$f$ 是短积与公共模数的指数差。所用公共模数只有 $b$ 或 $be$，由 $f$ 的减项可见。

写 $\mathrm R_i(\nu,\beta,\sigma)$，$i=398,307,389$，表示下列同时成立
$$
 \nu+q\le.9998,\qquad q+.00015\le\beta+\sigma,\qquad
  2\beta+\sigma\le.9998,\qquad 2\beta+2\sigma+q\le1.9998
$$
以及 445 第 3 节式 (7) 后对应编号的附加限制。这里 $\nu$ 取左短积指数，$\beta=\nu$ 或 $\nu+\eta$；后一种把 $e$ 放到 $r_0$ 中。$\sigma=j,j+\eta,\pi-j$ 分别用 $D,D e,V$ 作 $s_0$。所有组合均是 445 允许的三种 $(r,g)$ 之一。若有公因子，沿用该文在整格上预先安排的真项及中心删选。

先给 $j$ 一个下界。由 (2)，$\pi\ge.47225$，在 445 式 (3) 取 $T=x+\eta\le.25$，得到的区间包含 $[.07,x-.0002]$。事实上
$$
  2(x+\eta)+\eta+2\pi\le1.4998,\quad
  x-.0002\le\min(\pi/3,.4998-x-2\eta).
$$
故该文 $t_*\ge x-.0002$，可在下文放宽为 $j\ge x-.0008$。此外，记 $\mathrm C$ 为下列条件，取 $T=y+\eta,\ Z=(.5-2T)_+$，
$$
 \begin{gathered}
  T\le.30,\qquad 4T+\eta+2\pi+Z-1.9998\le x-.0003,\\
        j+.0006\le\min(y-.0002,\ .9998-3T-\eta-Z,\ \pi/3).
 \end{gathered}
$$
若 $\mathrm C$ 成立，445 式 (3) 在这个 $T$ 上给出的区间与前段相交且达到 $j+.0006$。这和 $j\ge j_0=t_*-.0005$ 矛盾。特别地，$\mathrm C$ 只用于排除一个不可能的 $j$。它不会增加新的算术和。

## 3. 四枚时的两段

令 $w\le.3746$。下面给出各步的二分顺序。每步取第一条适用的判据。等号时任取一支，由下述实数引理验证两侧都成立。所有 $\mathrm M$ 的可用性只依赖原格，因此实施时总在换右权之前检查。

若 $x+w\ge.512$，只需比较 $w+j$ 与 $q+.00015$。达到下界时用 $\mathrm R_{307}(w,w,j)$，否则用 $\mathrm R_{398}(w,w,j+\eta)$。

若 $y+z\ge.512$，记 $P=x+y$。

1. 若 $y+w\ge q+.00015$，在 $3(y+w)-q-y\le.9998$ 时用 $\mathrm M(y,y+w-q)$，否则用 $\mathrm M(y,y+z-\pi)$。
2. 余下若 $2y+3z-\pi+2\eta\le.9998$ 也用 $\mathrm M(y,y+z-\pi)$。再若 $2P+j\ge.9998$，用 $\mathrm R_{398}(z,z+\eta,j)$。
3. 余下若 $P+j\ge q+.00015$，用 $\mathrm R_{398}(P,P,j)$。还余下且 $2(P+\eta)+j\le.9998$ 时，先查 $P+j\ge\pi+.00015$，成立用 $\mathrm R_{398}(P,P+\eta,j)$。否则若 $z+j\ge\pi+.00015$，用 $\mathrm R_{398}(z,z+\eta,j)$。两者都未达到时必有 $\mathrm C$，已排除。
4. 剩余段有 $2(P+\eta)+j\ge.9998$。若 $j+\eta\le.25$ 用 $\mathrm R_{398}(P,P,j+\eta)$。否则若 $2(z+\eta)+j\le.9998$ 则用 $\mathrm R_{398}(z,z+\eta,j)$。再余下按 $62(\pi-j)\le17(.9998)$ 是否成立分别用 $\mathrm R_{389}(P,P,\pi-j)$ 或 $\mathrm R_{389}(w,w,j+\eta)$。

以上每个叶子只用线性不等式。把 $\mathrm M$ 的最大值和 $\mathrm C$ 的正部分支展开，逐支的完整证明见 [LowerModulusCover.lean](LowerModulusCover.lean) 的 `lc_upper_pair` 和 `lc_middle_pair`。

## 4. 较大最大槽的五枚修正

若 $w\ge.3746$，原格另有 $y+w\le q+.0005$，见 443 第 2 节。只对这组原格用 443 式 (2)。令 $a\le b_1$ 是从 $w$ 拆出的两个指数，$a+b_1=w$。修正中五枚均不小于 $.13938$，最大为 $z$，且 $z+b_1\le q+.0002$。因此 445 的五枚版本可用，第 2 节的 $j$ 下界仍由原 $x$ 给出。所需的六种选择如下。

1. 若 $x+y+j\ge\pi+.00015$，用 $\mathrm R_{307}(x+y,x+y+\eta,j)$。
2. 否则若 $2b_1+3z-\pi+2\eta\le.9998$，用 $\mathrm M(b_1,z+b_1-\pi)$。否则若 $2w+j\ge.9998$，用 $\mathrm R_{398}(z,z+\eta,j)$。
3. 余下若 $w+j\ge q+.00015$，用 $\mathrm R_{398}(a+b_1,a+b_1,j)$。否则按 $2w+j+\eta\le.9998$ 是否成立，分别用 $\mathrm R_{398}(a+b_1,a+b_1,j+\eta)$ 或 $\mathrm R_{398}(x+b_1,x+b_1,j+\eta)$。

这一段由 `lc_five_slots` 证明。每个修正格也是先查 $\mathrm M$，其余对 445 的整个右除数区间已有覆盖。以上各段有任意对数精度，443 中原有的总误差只按选中原格的并集付一次。三段合并得 (1)。

## 5. 连续验证

[Lean 文件](LowerModulusCover.lean) 中指数同乘 $10^6$，仍为实数。三个覆盖定理按上列比较两边分别取闭半空间，在每个叶子由 `linarith` 证明所列判据的全部条件。另两个定理核最初的完整权区间和排除 $\mathrm C$ 的最后一步。五个定理的依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。没有将解析估计写作公理。

另从根目录运行 `python -B -X utf8 collab/codex/check_457.py`。[程序](check_457.py) 用独立的齐次整数顶点切割。由盒子起，每次与半空间相交，保留内侧点及跨界边与新超平面的交点。$d$ 维中真边两端至少共用 $d-1$ 个活动面，按此必要条件取点对，额外的线段交点仍在截得的凸集内。对候选行逐条切出不满足的闭侧交给其余行，全部顶点通过即覆盖该凸集。三个初始多面体分别有 48、60、106 个所列顶点，最终分别用 2、12、6 个凸块。两套验证都不依赖随机取样。
