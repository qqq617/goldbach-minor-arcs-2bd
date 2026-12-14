# 短段中只拆一槽也回到同一组五素数

## 1. 在分开右侧的 $e$ 之前选父格

逐个取充分大的偶数 $A$，$L=\log(2A)$，$Y=\lfloor A^{.1336}\rfloor$。采用 [322 第 1 节](322-the-four-prime-intervals.md) 的原整数范围、指定素数、三枚的次序、$p_3^2<v$ 及 $(nBe,A)=1$。右侧素数改记 $B$。左槽可以由整数乘积还原，先在代表点以 $\log n$ 归一并按大小写作 $x\le y\le z\le w$。取满足
$$
           w\le.3546,\qquad
             \max(x+w,y+z)\ge.512                                   \tag{1}
$$
的左格。可按左格与 $B$ 格选任意子族，但仍取**完整的**
$$
 \lfloor A^{111/256}\rfloor<B\le\lfloor\sqrt A\rfloor,\qquad
 e\le\lfloor A^{1/16}\rfloor,\qquad A^{.529}<Be\le A^{9/16}
$$
中符合所选 $B$ 的全部 $e$，保留 $(Be,A)=1$。权为
$$
   (\log v)(\log B)\mu(e)D_{Be}(n),\qquad
   D_m(n)=\mathbf1_{m\mid A-n}-\frac{\mathbf1_{(n,m)=1}}{\varphi(m)} .
$$

取原四槽中一个非指定位置为两枚 $>Y$ 的素数之积，内部按升序，另三槽均为 $>Y$ 的素数。保留原乘积的全部比较，合计各位置。记为 $\mathcal S_5$。在本文所引的书面输入下有
$$
       \boxed{\displaystyle
         \mathcal S_5=\mathcal S_{5,*}+O(A L^{-1/2}).}               \tag{2}
$$
$\mathcal S_{5,*}$ 只须保留下列五枚真素数，按 $a\le b\le c\le d\le k$ 排列指数，$\pi=\log_A B,\ \eta=\log_A e,\ q=\pi+\eta$，
$$
 \boxed{\begin{gathered}
  .145\le a\le b\le c\le.155,\qquad .2538\le d\le.2711,\qquad
             .2862\le k\le.3015,\\
  .4030\le a+d\le c+d\le.4169,\qquad
  d+k\le q+.0002,\qquad b+c+d\le q+.0002,\\
             \pi\ge.4932,\qquad \eta\ge.0554 .
 \end{gathered}}                                                    \tag{3}
$$
未拆的位置中指定素数必为三枚小素数之一，另外两枚小素数之积恰是所拆的槽。这里可以保留全部 (3)，也可以再去掉有逐格估计的部分。本篇只在五枚真素数上作规约，未估计 (3) 自身。

## 2. 先取平方根附近的两个前缀

先作 [477 第 1–3 节](477-two-against-three-before-cutting-the-mobius-sum.md) 的端带、重复及穿格处理。实际代表可在原槽和拆开的乘积间共用，或允许坐标有 $o(1)$ 误差。在 (1) 的第二条最后还留 $.00005$ 供换格。$\log v$ 仍按原指定位置，故为至多四个左对数之和。低段按 [344](344-the-short-prime-through-13938.md) 及其引用的更短范围删去 $a\le.13938$，若 $k\le.27475$ 用 [396 式 (1)](396-five-left-primes-through-27475.md)。两次选择只依赖左格。余下有
$$
       a+b+c+d+k=1,\qquad .13938\le a,\quad .27475\le k\le.3546 .
$$
若 $\max(d+k,a+b+c)\le.502$，取较大积，标记 $d$ 或 $c$。因 $.166\le c\le d\le.22725$，477 式 (5)–(6) 及其对数预算完全适用。具体地，格内较大积与 $B$ 的比若未保证大于所需对数幂，就在 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md) 用 $\lfloor A^{1/16}\rfloor$ 和 $\min(\lfloor A^{1/16}\rfloor,\lfloor A^{.529}/B\rfloor)$ 两个前缀。五枚中有指定素数 $\le A^{1/4}$，每组五枚还原所选左格只有固定种方法。$e$ 的前缀合计后才取绝对值，所有选位的并集只付一次合计费用。其余格按 477 第 3 节用 [417](417-a-marked-prime-in-any-short-product.md)，允许 $F$ 只超过充分大的对数幂。到此才需对仍有贡献的格取 $\eta$。

## 3. 两个上界

先把 [477 第 4 节](477-two-against-three-before-cutting-the-mobius-sum.md) 末尾的短素数检查前移，得到
$$
 \begin{aligned}
   &\text{I}\quad 1+4\pi+\eta\le21a+.0003,\qquad\text{或}\\
   &\text{II}\quad a\le.14284,\qquad 4\pi+\eta\le14a+.0002 .
 \end{aligned}                                                       \tag{4}
$$
用的是 [456](456-the-short-prime-through-14284-at-the-upper-moduli.md) 和 [461](461-common-primes-and-the-short-prime-through-14582.md)，另四枚在补积的固定除数幂包络内。由此得到不用假设 $c+d$ 下界的估计
$$
            a\le.181313,\qquad b+c+d\le.58587,\qquad
           b\le.19529,\qquad c+d+q\le.9962 .                        \tag{5}
$$
前三个直接由排序和 $k\ge.27475$。最后一个用 $c+d+q\le.72525+q-2a$。在 I 中若 $a\ge.1458$，用 $q\le.5625$；若 $a\le.1458$，用 $4q-8a\le13a-1+.0003+3\eta$。在 II 中用 $4q-8a\le6a+.0002+3\eta$。

若 $b+c+d\ge q+.0002$，用 [323 式 (3)](323-five-primes-with-a-large-factor.md) 标记 $b$。若 $d\ge.2774$，用该文第 1 节推论。若 $d+k\ge q+.0002,\ d\le.2774$，用 417 式 (2) 取 $l=Be$、标记 $d$。写 $\nu=d+k\le.58186$，有
$$
        3\nu-q-d\le.98932,\quad
        1.25\nu-q/4+d/2\le.733775,\quad \nu+1.5d\le.99796 .
$$
因此只剩
$$
        d+k\le q+.0002,\quad b+c+d\le q+.0002,\qquad
              c+d\le q-.13918,\qquad d\le.2774 .                   \tag{6}
$$

若 $c+d\ge.3746$，由 $a+b\ge.27876$ 有 $k\le.34664$。这时 [478 第 2–3 节](478-the-long-left-factor-in-a-single-interval.md) 的**整个五枚覆盖**正好适用。该覆盖只需要五枚的实数条件，不要求 $c,d$ 的来源，原四枚中最大槽的大小只在该文第 4 节恢复父格时使用。其余量就是 (3)，且仍有 (6)。因 $a+k>.3546,\ a+d>.3546$，(1) 中的拆分只能取前三枚中的两枚，$d,k$ 均不能充当指定素数。

## 4. $c+d\le.3746$ 时的封口

用 (5) 的 $a$ 在 [398 第 2 节](398-three-criteria-for-a-split-of-the-right-prime.md) 取截点 $T=\min(a,\pi/3)$，固定整数截点 $\lfloor A^{T-.0003}\rfloor$。如 478，先检查真素数判据，未通过才作一次完整权替换和独立分离。令 $B=D V$，$j$ 为 $D$ 的指数，取
$$
                    T-.0005\le j\le\pi/2 .                           \tag{7}
$$
真素数判据采用 417 式 (2)、[418 式 (2)](418-direct-choices-and-divisor-windows-for-four-primes.md) 的两种谱费用以及 [470 式 (1)](470-the-refined-dilation-window-for-four-prime-cells.md)。418 中 $(l,t)=(B,e)$ 或 $(Be,1)$，写 $\rho=\eta$ 或 $0$。短积有两或三枚，其中标记 $\sigma$，$f$ 为短积指数减 $\log_A l$，$\tau=\sigma+\rho$。左补积只需除数幂包络，$t$ 比任何左素数都小。检查的两式分别为
$$
  q+f+1.5\tau+\begin{cases}
    7/128+(.25-\tau)_+/2,\\
    7/192+2(.25-\tau)_+/3
  \end{cases}\le.9998 ,
$$
均附带 $f\ge.00015,\ 1.5(q+f)\le.9998,\ 3f+2q-\tau\le.9998$。470 只用短积 $a+c+d$ 标记 $c$，$l=B,\ t=e$，取 $\alpha=f/3,\ \lambda=.1336$，余量同该文式 (3)。换权后只用 478 第 2 节的 $\mathrm M,\mathrm R_{307},\mathrm R_{389},\mathrm R_{398}$，具体每次选列在下面的局部定理结论中给出。$D$ 上带 $e$ 时先按 [389 第 1 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 处理与 $e$ 有公因子的项。

**实数覆盖。** 在第 2 节的左限制、(4)、(6)、$c+d\le.3746$、$\max(d+k,a+b+c)\ge.502$、原右指数范围及 (7) 中，至少一个所列判据成立，或者
$$
             .48805\le a+k,\qquad c+k\le.51195,\qquad
                              b+c+d\le.51195 .                       \tag{8}
$$
[ShortFiveCover.lean](ShortFiveCover.lean) 用放大 $10^6$ 倍的实坐标证明它。`sfiveBase` 是公共条件，`sfiveShortA`、`sfiveShortB` 是上面的两种费用，`sfiveSmall` 是 (8)。`sfiveMark`、`sfiveDilate` 和 `sfiveW` 开头的定义与 478 同义。按表选 `sfive_branch_` 的编号。在 II 中连 (7) 的下界和 $.502$ 分支都不用，直接在 $a+c+d=\pi+.00015$ 处分开，较大侧取第一组三枚标记 $c$，较小侧取 $b+k$ 标记 $b$。

|编号|(4)|至少 .502 的和|$T$|初始顶点|末端|用 (8)|
|---:|---|---|---|---:|---:|---:|
|0|I|$d+k$|$\pi/3$|72|7|0|
|1|I|$d+k$|$a$|186|16|2|
|2|I|$a+b+c$|$\pi/3$|106|12|0|
|3|I|$a+b+c$|$a$|104|7|0|
|4|II|均可|均可|132|2|0|

最后说明为何 (8) 没有父格。$a+k\ge.41413$，所以 $k$ 一定未拆，$w\ge k$。在 $a,b,c$ 中至少有一枚未拆，故 $a\le x\le c$。当 $w=k$ 时 $x+w\le c+k$。当 $w>k$ 时 $x+w$ 是 $a,b,c,d$ 中三枚的和，至多 $b+c+d$。于是
$$
                   .48805\le x+w\le.51195 ,
$$
与 (1) 矛盾，另一个互补积是 $1-x-w$。这一步只需原父格条件。在 (7) 中按 478 第 3 节将实际 $j$ 投到闭区间，固定余量允许一致 $o(1)$ 改变。因此不用将 (8) 变成新的整数比较。得到 (2)。

## 5. 复核范围

运行 `python -B -X utf8 collab/codex/check_481.py`。[脚本](check_481.py) 用 478 的有理顶点切割重算上表，另对 418 两式及 470 各行作 8,000 组直接比较。锁定的 Lean 4.36.0 和 Mathlib 已通过 9 条局部定理，依赖的公理限于 `propext`、`Classical.choice`、`Quot.sound`。第 1–4 节的求和、薄段及解析判据仍是书面输入。
