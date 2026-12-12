# 七枚素数及六枚高模数的两种形状

## 1. 目标

本篇用 [309 式 (1)](309-six-slots-through-1099-over-2000.md) 后的余项 $\mathcal T_5$。即在 [308 式 (8)](308-four-slots-through-529.md) 的定义中取 $\gamma_3=529/1000,\ \gamma_5=1099/2000$。$A$ 是任意充分大的偶数，$L=\log(2A)$。沿用 [298 第 1 节](298-the-lower-half-products.md) 的 $U,I_A,\mathcal B,W^\circ$ 和全部原取整。以下推导依赖所引用的书面估计。

用 $R_1=\lfloor A^{167/1250}\rfloor,\ z_0=\exp(L/\log^2(2L))$，设 $R_c(m)=\mathbf1_{P^-(m)>c}$。取六个独立正整数 $d_1,\ldots,d_5,W$，$n=d_1\cdots d_5W$，要求
$$
    R_1<d_i\le\lfloor A^{.189}\rfloor,\quad n\in I_A,\qquad
    b\in\mathcal B,\quad 1\le e\le U,\quad (e,A)=1,\quad be>A^{.5495}.
$$
写 $X=\lfloor A^{1/4}\rfloor$。定义支持在下列三段的权
$$
 H(n,W)=
 \begin{cases}
 -15\log n,&\lfloor A^{.212}\rfloor<W\le X,\\
 -3(4\log n+\log W),& X<W\le\lfloor A^{.272}\rfloor,\\
 4\log n+\log W,&\lfloor A^{.296}\rfloor<W\le\lfloor A^{.332}\rfloor,\\
 0,&\text{其余}.
 \end{cases}
$$
记
$$
 \mathcal U_6(A)=
        \sum_{d_1,\ldots,d_5,W,b,e}
       H(n,W)\,R_{z_0}(W)\prod_{i=1}^5 R_{z_0}(d_i)
                                W^\circ(n;b,e).
$$
这里五个 $d_i$ 有顺序，未加 $(n,A)=1$，也未加互异。要证
$$
 \boxed{\displaystyle
     \mathcal T_5(A)=\frac1{120}\mathcal U_6(A)+O(A L^{-1/2}).}      \tag{1}
$$
六个 $R_{z_0}$ 都可按 [003 式 (3)](moments/003-an-integer-expansion-through-six-factors.md) 换成有符号的有限除数和。第一步证明拆分 $W$ 产生的七枚素数修正项在 $17/32\le q=\log_A(be)\le9/16$ 上可全部处理。第二步只对 $q>.5495$ 的六枚素数工作。两步均不使用对 $A$ 的平均。

## 2. 七枚素数的统一估计

设左列有七枚大于 $A^{.1336}$ 的独立区间素数，乘积是 $n\in I_A,\ (n,A)=1$。可先固定左比较与排序的物理格，如 309 第 1 节。只要是独立格，允许各枚素数的对数权与右列的固定除数幂、对数幂权。这里的结论是各块的单位中心差为 $O_J(AL^{-J})$，任意固定 $J$。取 $\min(n,A-n)\ge A/L^{C_0}$，端点格和重复因子的恢复按 309。以下所有指数允许格内一致 $o(1)$。

先扩大 309 式 (2)。所选短积可有三枚或四枚，指定其中任意一枚为第二轮内列，指数为 $\sigma$，不必最小。只要求总指数 $\nu$ 与 $\sigma$ 满足
$$
      q+.0002\le\nu\le.6,\qquad .1336\le\sigma\le.205,\qquad
                      \nu-\sigma+q\le.9998.                          \tag{2}
$$
其余各枚仍大于 $A^{.1336}$。取 $r_0=(2\nu-\sigma-1)_++ .0001$。在 309 式 (3) 中仅须把 $\sigma+r_0$ 上界换成 $.2051$，并将 $f_*+r_0$ 上界换成 $\nu-\sigma-.19$。这使两个谱指数至多 $-.0017,-.042$。$f_*=\nu-q\le.06875$ 使差商小于所有左素数，$h_*=\nu+q-1$ 仍比 $\sigma$ 小固定量。完整周期可在指定的这一枚上用 Siegel–Walfisz，其余积的诱导误差和有界重数同 [013 第 3 节](moments/013-the-smallest-left-product-above-the-midpoint.md) 的四枚情形。第二轮 $G\sqrt H/S$ 的节省仍有 $.03$ 个指数。故 [278](278-the-whole-large-third-prime-range.md) 与 309 第 2 节的证明不变。

把七枚指数依次记成 $a_1\le\cdots\le a_6\le s$，总和 $T\in[.99999,1]$，则 $s\le.1984$。指定最大者为内列。依次取
$$
       D_1=a_1+a_2+a_3,\quad D_2=a_2+a_3+a_4,\quad
       D_3=a_3+a_4+a_5.
$$
选首个使 $D_i+s\ge q+.0002$ 的下标。一定存在，因为
$$
       2(D_3+s)-T=(a_3-a_1)+(a_4-a_2)+a_5+(s-a_6)
                           \ge.1336 .
$$
若首个是 $D_1$，有 $D_1\le3/7$。否则
$D_i\le D_{i-1}+s-.1336<q+.0002-.1336\le.4291$。
所以 $D_i+q\le.9916$。又 $D_i+s\le1-3(.1336)=.5992$。这给出 (2) 的全部条件。

## 3. 六枚的近半分估计

回到 $\mathcal T_5$，写 $q=\pi+\eta,\ \pi=\log_A b,\ \eta=\log_A e$。有
$$
 .5495<q\le.5625,\quad .487<\pi\le.5,\quad .0495<\eta\le.0625.
$$
六枚升序指数为 $x\le y\le z\le t\le u\le w$，总和在 $[.99999,1]$。本节只说明什么格可消去。从一个和中使用这些估计时，先在固定左格及 $b$ 倍区间上，对下面要用的四个三元组和各自的补集作 309 第 1 节的薄段操作，$E_b$ 取 $U$ 和 $\min(U,\lfloor A^{.5495}/b\rfloor)$。费用为 $O(A L^{-1/2})$。只在这些步骤之后按 $e$ 作进一步选择。其余各格的费用均可用任意对数精度。

先用 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md)，余下可设
$$
          2q+6x+7/96\ge2-.0003,\qquad q+x\ge.6874 .                 \tag{3}
$$
$x>.173$ 也符合 (3)。取
$$
                  m=\max(.520,(1.008+q)/3)\le.5235.
$$
若一组三枚与补集中的较大者为 $\nu\le m$，用 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 的 $j=1,\ \tau=\sigma+\eta$，其中 $\sigma$ 为较大一组中最小的指数。由 (3) 与 $x\ge.1336$
$$
        3\nu-\pi+\eta-1-\sigma\le-.0006 .
$$
又 $\tau\le.237$，六阶谱项至多 $-.013$，混合项至多 $-.12$。因此下面四个和各自在 $[0,1-m]$ 或 $[m,1]$ 之中
$$
              y+t+w,\quad x+t+w,\quad x+z+w,\quad x+y+w.             \tag{4}
$$

## 4. 最大三枚的和超过 $q$ 时

先设 $t+u+w\ge q+.0002$。若 $u+w+q\le.9998$，就对最大三枚用 (2)，内列为 $t$。确有 $t+u+w\le.5992$ 和 $t\le.2$。以下
$$
                          u+w\ge1-q-.0002.
$$

**当 $u\ge.205$。** $x+y+w\ge.48585>1-m$，据 (4) 有 $x+y+w\ge m$。取 $\nu=x+y+w,\ s=w$，由排序和余下三枚的下界
$$
      .52\le\nu\le.5278,\quad .23865\le s\le.2606,\quad s\le x+y .
$$
使用 [303 式 (5)](303-the-short-prime-and-the-middle-pair.md) 的推导，取 $\rho=\eta,\ f=\nu-\pi,\ h=\nu+\pi+2\eta-1$。这里 $d$ 为两枚素数之积，$\nu+\rho$ 可到 $.5903$。完整周期和第一次平方用 [009](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 的多枚版本。$f\le.0408$ 使差商小于 $d$ 中两枚素数，故第二次 Cauchy 之前的同余与光滑分离同 284，合并 $d$ 时重数至多二。内列仍只有一枚素数，层仍是这枚素数的两个副本的积。所需余量为
$$
 \begin{gathered}
   .02\le f\le.0408,\qquad .119\le h\le.1528,\qquad
   2f+h-s\le-.017,\quad 7/64+f+h/2-s\le-.012,\\
   10s\le27h,\quad s/4\le h,\quad
   \nu+\eta+1.5s-1+(.25+f/4-s)_+\le-.018 .
 \end{gathered}
$$
因而 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md) 最后一项为零，同素数误差有余量。补全零频 $2h-q\le-.2439$，混合项 $1.5(\nu+\eta)-1<-.11$。这消去了此情形。

**当 $u\le.205$。** 另选 $x+u+w$，有 $q+.008\le x+u+w\le.5992$。若 $x+w+q\le.9998$，就取内列 $u$，按 (2) 消去，这里用到内列可以不是三枚中最小的一枚。剩余必有
$$
 \begin{gathered}
   x+w\ge1-q-.0002,\qquad y+z+t+u\le q+.0002,\\
    q\ge.5504,\qquad u\le.1619,\qquad .2966\le w\le.332 .             \tag{5}
 \end{gathered}
$$
其中 $q$ 的下界由 $4x\le q+.0002$ 和 (3) 得到，$w$ 的下界用 $x\le(q+.0002)/4$。

此时原标签 $a$ 不可能是最大素数。余下五枚中，每一对含最大者的指数之和至少为 $.4373$，而 $\log_A v\le.8664$。不含它的每一对的指数和至多 $.3238$，而 $\log_A v\ge.74999$。故 $l(v)=4$。

## 5. 最大三枚的和不超过 $q+.0002$ 时

这里 $t+u+w\le q+.0002\le.5627$。从 (4) 出发有
$$
                        x+y+w\ge m .                                  \tag{6}
$$
证明如下。令 $g=2m-1\ge.04$。有
$$
 \begin{gathered}
 y-x\le.03968,\qquad
 t+u+w-(x+y+z)\le 2q-1+.00041\le3g-.0155 .
 \end{gathered}
$$
其中第一式用 $x\ge.1336$ 和 $x+5y\le1$。第二式给 $t-z<g$。因为 $y+t+w$ 至少是总和的一半，(4) 的首个和至少为 $m$。先换 $y$ 为 $x$，再换 $t$ 为 $z$，每次下降都小于 $g$。故 $x+z+w\ge m$，和补集相减得 $w-u\ge g$。再用
$$
   2(z-y)+(w-u)\le t+u+w-(x+y+z)\le 3g-.0155
$$
得 $z-y<g$，所以再换一次便得到 (6)。

于是 $z+t+u\le.48$，而 $x+y+z\ge.43729$，故
$$
    .14576\le z\le.16,\qquad u\le.18848,\qquad w\le.27118 .
$$
若 $w\le q/2-.0626$，取 $\nu=x+y+w$，指定 $y$ 为内列，取 012 式 (3) 的 $j=1,\ \tau=y+\eta$。因 $5\nu\le2+3w,\ y\ge(\nu-w)/2$，
$$
 3\nu-\pi+\eta-1-y\le 2w-q+2\eta\le-.0002.
$$
又 $\nu\le.5312,\ y\le.16$，六阶谱指数至多 $-.017$，混合项至多 $-.109$。这一步无须 $y$ 是最小者。故余下必有
$$
             u\le.18848,\qquad .21215\le w\le.27118.                  \tag{7}
$$
原来 $a$ 的指数记为 $\alpha$。任取 $v$ 中不同两枚的指数和 $b_*$，有 $\alpha+b_*\le.5627$。故 $2b_*-\log_A v\le 2(.5627)-.99999-.1336=-.00819$。于是 $l(v)=0$。

## 6. 只保留固定端点，再改为整数列

先定义 $\mathcal U^{\rm pr}_6$，在 $\mathcal U_6$ 的定义里把六个粗糙条件换成真素数，恢复 $(n,A)=1$。先去重复素数。在有 $H\ne0$ 的每一组标签上，$W$ 是唯一最大者，其他五枚都能充当 $a$。若 $W\le X$ 它也能充当 $a$。每次选定 $a$，其余五枚按升序唯一放入 $v$。在中央带中 $p_5^2<v$ 自动成立，因为 $.664<.74999$。对五个 $d_i$ 作任意排列时，同一无序集合出现 $5!=120$ 次。若只合计来自五枚 $d_i$ 的标记，则
$$
 \sum_{i=1}^5 \log(n/d_i)=4\log n+\log W .
$$
允许 $a=W$ 时还多 $\log(n/W)$，合计 $5\log n$。

比较 $\mathcal T_5-\mathcal U^{\rm pr}_6/120$。把两边写在同一批互异素数标签上。对 (5) 的格，最大素数落在第三个 $W$ 区间，系数 $l(v)-3=1$；对 (7) 的格，最大素数落在第一或第二个区间，系数为 $-3$。两边按上段逐项抵消。其余标签用第 3–5 节的格估计，允许在 $W,X,d_i$ 的各个固定端点先分格。**这里是在差中再作消去**。未从某一整段的总和估计推断其中任意子集也小。原权、替换权与两者的差都只有固定的槽位比较和可分离的对数，故能共用最先做的薄段估计。由此
$$
       \mathcal T_5-\mathcal U^{\rm pr}_6/120=O(A L^{-1/2}).           \tag{8}
$$

在 $\mathcal U^{\rm pr}_6$ 内，因 $.189<2(.1336)$，五个 $d_i$ 上的素数条件恰为 $R_{R_1}$。对 $W$ 而言 $.332<3(.1336)$，$R_{R_1}(W)$ 多出两枚素数之积。重因子误差由 $p^2\mid n,\ p>A^{.1336}$ 和移位矩支付。互异两枚取升序，另五枚已在独立区间，所得为七枚素数之和。先对 $W$ 的端点、两枚排序和 $I_A$ 的边界作物理格。端点穿格的母整数按窄区间内除数的调和和及重复、相近因子计数处理，同 [007 第 2 节](moments/007-odd-numbers-of-prime-factors-over-the-full-window.md)。不穿格时用本篇第 2 节，$\log W$ 按两枚分离。故 $W$ 也可换成 $R_{R_1}$，代价为任意负对数幂。

最后逐个坐标用 003 第 3 节的标记替换到 $R_{z_0}$。这里使用的是每一块的**中心化**估计。具体地，在差 $R_{z_0}-R_{R_1}$ 上等分选一枚 $z_0<p\le R_1$，其余标签并成长列，保留 $p\nmid A$。采用 [002 第 3–6 节](moments/002-reducing-the-left-cofactor-to-one-prime.md)、003 对 $p$ 较小时的对数核对及 [008 的延长范围](moments/008-a-longer-short-prime-range.md)。$be>A^{.5495}$ 的穿格真行和中心先按 306 第 2 节用移位矩、调和矩支付，其余格内 $b,e$ 各在独立区间，故无需局部 $\mu(e)$ 均值界。去掉 $(n,A)=1$ 的误差只含 $p\mid A,\ p>z_0$，同 003。若再把六个粗糙指标换成 003 式 (3) 的有符号各列，绝对重数仍有固定阶除数包络。由 003 第 4 节可取任意对数精度。与 (8) 合并得到 (1)。

## 7. 新余式与复核

按 [294](294-centered-cut.md) 的记号，在上述书面输入下
$$
  I(A)=2\mathcal T_3(A)+\frac1{60}\mathcal U_6(A)+C^\circ(A)
                                           +O(A L^{-1/2}).           \tag{9}
$$
这里 $I$ 表示该文的原积分。$\mathcal T_3$ 仍保留 $be>A^{.529}$。$\mathcal U_6$ 是带三种显式对数权的六个粗糙整数之和。各自的 $o(A)$ 或适当的合计抵消尚未证明。

运行 `python -B -X utf8 collab/codex/check_310.py`。[程序](check_310.py) 复算 40,834 组七枚尺度，三种选择分别出现 40,119、514、201 次。36,226 组六枚尺度中，1,831 组另作逐个 $a$ 选择的 $l(v)$ 及对数权合计核验。[SevenAndSix.lean](SevenAndSix.lean) 新增 18 条局部引理，和 307、309 合计 48 条，在锁定 Lean 4.36.0 及 Mathlib 下通过，无警告，仅用三项标准公理。其 `seven_cross` 给出对任意七个满足条件的实数的存在性结论。无穷估计和式 (9) 未形式化。
