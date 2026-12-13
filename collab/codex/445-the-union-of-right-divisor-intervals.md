# 在一条右除数轴上合并所有可用区间

## 1. 结论

取 [390 第 1 节](390-returning-to-the-right-prime-on-a-product-interval.md) 的四枚或五枚左真素数，乘积 $n$，左指数以 $\log n$ 归一，各槽至少 $.13938$，右素数 $b$、$\mu(e)$ 与原端点及分列权不变。设
$$
  \pi=\log_A b,\quad \eta=\log_A e,\quad q=\pi+\eta,\qquad
  .529\le q\le.5625,\quad \pi\le.5,\quad\eta\le.0625 .
$$
$A$ 逐个取充分大的偶数，$L=\log(2A)$。以下用代表点选整格，保留所有原标签、$(nbe,A)=1$ 和
$D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$。
以下常数固定为
$$
     \epsilon=.00015,\qquad B=.9998,\qquad C=.7498 .
$$
第 2 节给出 $j_0$，第 3 节给出有限个闭区间的并 $\mathcal J$。在所引书面输入下，判据为
$$
 \boxed{\quad [j_0,\pi/2]\subset\mathcal J
    \quad\Longrightarrow\quad
    \sum_{\rm 格}\lambda(n;\text{左标签})(\log b)\mu(e)D_{be}(n)
                               \ll_J A L^{-J}\quad(J>0).\quad}       \tag{1}
$$
左权是原先可逐列分部求和的对数权。先前的中心、穿格、重复及端带费用仍按原次序支付。这里只估计在这些处理后留下的独立物理格。

取 [444 式 (3)](444-two-complementary-sums-and-four-choices-of-residue.md) 的四素数和，删除通过 (1) 的整格，写成
$$
          I(A)=2\mathcal H_4^{(445)}(A)+O(A L^{-1/2}) .             \tag{2}
$$
本篇不改变尚未通过的四素数标签。五素数版本可另用于 [443 式 (2)](443-the-two-longest-sums-in-the-five-prime-correction.md) 的修正项，不能仅凭某个拆分通过就删原格。

## 2. 完整筛权的最长连续段

在 $[0,\pi/3]$ 中先放入 $[0,.07]$。对任一单素数指数 $a$ 和 $r=0,\eta$，置 $T=a+r,\ z=(.5-2T)_+$，只用 $T\le.30$。再放入
$$
  [\,4T+\eta+2\pi+z-1.9998,\quad
          \min(T-\eta-.0002,\ .9998-3T-\eta-z)\,].                 \tag{3}
$$
区间都与 $[0,\pi/3]$ 取交，反序的区间作空集。设 $t_*$ 为并集中包含 0 的连通分量的右端，取
$$
      F_0=\lfloor A^{t_*-.0003}\rfloor,\qquad j_0=t_*-.0005 .
$$
这时可用 [398 式 (1)](398-three-criteria-for-a-split-of-the-right-prime.md) 将真素数指标换为
$$
   -\mathbf1_{\substack{b\ {\rm squarefree,\ composite}\\
       P^-(b)>z_0,\ P^+(b)<b/F_0}}
           \sum_{l_0\mid b,\ l_0\le F_0}\mu(l_0),
       \qquad z_0=\exp(L/\log^2(2L)).                               \tag{4}
$$
误差为任意对数精度。确实在完整筛权中取 [390 第 2 节](390-returning-to-the-right-prime-on-a-product-interval.md) 的 $b=l_* k$，$k$ 是带区间帽的整数，$t=\log_A l_*\le t_*-.00025$。当 $t\le.07$，用 [408 第 6 节](408-cofactor-switch-at-small-t.md) 标记最小左素数。其指数在 $[.13938,.25]$，该处对左补积只需固定除数包络，所以也允许五枚左素数。若 $t$ 属于 (3)，取 $r=0$ 表示将 $e$ 放在公共模数中，$r=\eta$ 表示将 $e$ 留在内列。390 式 (4) 的上界及短列长度要求正是
$$
    T-t-\eta\ge.0002,\qquad
       3T+\eta+t+z+(T+2\pi-2t-1)_+\le.9998 .
$$
这等价于 (3)。[295 式 (5)–(6)](295-two-cusp-product.md) 前的完整周期及其余准备只需 $H_0$ 的指数 $2q+T-t-\eta-1\ge.0582$，$H_0/K$ 与 $be/M$ 的指数 $q+T-1,q+a-1\le-.1375$，以及上述短列余量。单素数标签与右侧分列满足 390、292 的条件，补全后的 $T$ 是两个尖点因子的共同指数。平移素因子的约分范围取在固定余量以内。故每个 $t$ 可独立选择一行。截断、删平方、最大素因子及前缀按 390 第 2–3 节，由 $F_0^3<b$ 得 (4) 上有分解
$$
              b=D V,\qquad j=\log_A D\in[j_0,\pi/2]               \tag{5}
$$
至一致的 $o(1)$。先将原比较与除数标签按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 在第一次平方前分离。

## 3. 两族闭区间

分别令 $Z=D,V$，以 $z'=\log_A Z$ 为横轴。下文每得到一个 $z'$ 区间 $[a,b']$，便同时将 $[a,b']$ 和 $[\pi-b',\pi-a]$ 放入 $\mathcal J$，因为两种选择均允许。区间用实数闭端，实际只在 (5) 的范围上读，所有选列不等式均留足原判据严格条件的固定余量。

**标记左素数。** 取一、二或三枚作左短积，$\nu$ 为其指数和，任选其中一枚作标记，指数为 $\sigma$。令 $h_0=2q-1,\ b_*=B-q-1.5\sigma$，取
$$
 M_q(\sigma)=\min\left\{
 \frac{B+\sigma-2q}3,\ \frac{4(C-q)-2\sigma}5,\ b_*,\
 \frac{134b_*-10\sigma+27h_0}{107},\
 \frac{134b_*-20\sigma+67h_0}{67}\right\}.
$$
对 $g=0,\eta$ 放入
$$
            [\,\nu-g-M_q(\sigma),\ \nu-g-\epsilon\,].              \tag{6}
$$
对应 $l=Z$ 或 $Z e$，其余右因子作一列。[417 式 (2)](417-a-marked-prime-in-any-short-product.md) 的末行将 $h=h_0+f$ 代入，三个分支依次给最小值中的后三项。因此 (6) 等价于该文关于 $f=\nu-g-z'$ 的条件。这里允许左短积只有一枚，右内列较长时仍保留真乘积及混合项的全部单位限制。

**右内除数。** 取一或两枚左素数，其指数和为 $\nu$，取
$$
   (r,g)=(0,0),\ (0,\eta),\ (\eta,0),\qquad \beta=\nu+r .
$$
对应 [389 第 1 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 中 $r_0=1$ 或 $e$，$s_0=Z$ 或 $Z e$，$\sigma=z'+g$，$l=be/(r_0s_0)$。$s_0=Z e$ 时先按那里删去 $Z$ 与 $e$ 有公共素因子的真项及中心，$s_0$ 平方自由。要求 $\nu+q\le B$。先取
$$
     \sigma\in [\,q+\epsilon-\beta,\
             \min(B-2\beta,(1+B-2\beta-q)/2)\,] .                   \tag{7}
$$
与以下三种范围分别取交，每次将所得区间**减去 $g$** 后放入。

1. $\beta+q\le.995,\ \sigma\le.25$。这是 [398 式 (3)](398-three-criteria-for-a-split-of-the-right-prime.md)。
2. 置 $z_1=1+B-\beta-q-7/96$，取 $\sigma\le\min(z_1/4,(3z_1-1)/8)$。这是 [307 式 (3)](307-triples-through-17-over-32.md) 中取 $7/96+4(.25-\sigma)_+/3$ 的分支，按 389 第 2 节执行同样的完整周期。两列补全均保留原中心。
3. 取
$$
 \begin{gathered}
   2-2\beta-2q\le\sigma,\qquad
   \sigma\le\min\left\{\frac{3(q-\beta)}2,\frac{1+B-\beta-q}4,\
      \frac{.5+B-\beta-q}2,\frac{17B}{62},\frac{17(B-.5)}{28}\right\}.
 \end{gathered}                                                       \tag{8}
$$
这来自 389 式 (1)。下界与第一个上界分别是 $2h_*\ge\sigma$ 与 $3f_*\le\sigma$。谱项的两个正部逐个打开，若选中了 $11\sigma/17-h_*$，代入 $h_*=\beta+\sigma+q-1$ 即消去 $\beta,q$，给出最后两项。

上述区间只用于在 (5) **已分离的物理格**选择方法，每格取任意一个包含该代表的选项，不按同一个 $b$ 的可用分解个数加权。所有分列权都有固定次除数与对数包络，补积 $m$ 允许多于两枚左素数。于是覆盖 (5) 便得到 (1)。

## 4. 相同的缺口

[check_445.py](check_445.py) 以有理数排序、取并及求补，无步长。下表均取 $(\pi,\eta)=(.5,.0625)$。只列 (1) 的未覆盖段，端点已经覆盖。

| 左指数 | $j_0$ | 未覆盖段 |
|---|---:|---|
| $(.15,.26,.29,.30)$ | $.1568$ | $(5923/30000,\ 4003/20000)$ |
| $(.15,.15,.15,.26,.29)$ | $.1568$ | $(5923/30000,\ 4003/20000)$ |
| $(.156,.267,.287,.290)$ | $.1553$ | $(4087/20000,\ 4203/20000)$ |

第一行与第二行低段先由 $.26$、$l=D e$ 给到 $.19735$，再由 $.15+.26$、标记 $.26$、$l=V e$ 给到 $5923/30000$。高段同取 $\nu=.30$，第二行用两枚 $.15$，$s_0=D,r_0=e$，自 $j=\pi-.30+\epsilon$ 起用 398。第二行正是 $(.15,.15,.29,.41)$ 在 $W$ 拆出 $.15,.26$ 时出现的标签。这个计算未证明余式确有非零主项。

在 [444](444-two-complementary-sums-and-four-choices-of-residue.md) 后的种子 31、47 两组诊断样本中，40、41 个仍留样本各有 18、14 个由 (1) 直接通过。余下 22、27 个，其中 $w\ge.3746$ 的分别有 8、5 个。样本比例不代表算术权重。

[RightIntervalUnion.lean](RightIntervalUnion.lean) 的五条引理核对 (3)、(6)、第 3 节的两种谱条件及反射。程序用 6000 个标记尺度及 70,356 个区间端点或其单侧测试核对未解出 $\sigma$ 前的各式。没有形式化各解析输入或原命题。
