# 四素数的两个互补短积和右除数的四种放法

## 1. 一个只查原格的判据

取 [443](443-the-two-longest-sums-in-the-five-prime-correction.md) 的 $T_4$。原四枚左素数按代表点归一的指数为 $x\le y\le z\le w$，$w\ge.3746$。右素数指数 $\pi$、Möbius 变量指数 $\eta$，$q=\pi+\eta$。逐格记
$$
 \begin{gathered}
      X=\max(x+y,z),\qquad Y=\min(x+y,z),\qquad X+Y=1-w,\\
      v_*=\min(q+.0002-X,\ .2774,\ w-.13938),\qquad
      j_0=\min(y,\pi/3)-.0005,\qquad \epsilon=.00015 .
 \end{gathered}
$$
短积的标记指数 $\sigma\le.279$，差商指数 $f$。将 [417 式 (2)](417-a-marked-prime-in-any-short-product.md) 中除 $f\ge\epsilon$ 和右模数范围以外的三项合写为
$$
 \mathcal P(\sigma,f):\
    3f+2q-\sigma\le.9998,\quad q+1.25 f+\sigma/2\le.7498,\quad
                   q+f+1.5\sigma\le.9998 .
$$
设
$$
  H(t)=\min\left(\frac{.9998-3t+\pi-2\eta}2,\
      \frac{4(.7498-1.25t+\pi/4-\eta)}7,\ \frac{2(.9998-t-\eta)}5\right).
$$
则 $\mathcal P(s,s+t-\pi)$ 恰为 $s\le H(t)$。

**第一段。** 要求 $w/2+X\ge\pi+\epsilon$。若 $v_*\le H(X)$，判据通过。否则再要求
$$
                         H(X)+Y\ge\pi+\epsilon.                      \tag{1}
$$
若 $v_*\le H(Y)$，也通过。其余格令 $u=\max(w/2,H(Y))$，进入下一段。

**第二段。** 若能选 $t=x$ 或 $y$，使下列六条同时成立，判据通过
$$
 \boxed{\begin{gathered}
    \mathcal P(w-u,w-u-j_0),\qquad
    \mathcal P(v_*,2v_*-w-\eta+\epsilon),\\
    \mathcal P(v_*,t+v_*-\eta-X+\epsilon),\qquad
                      t+2u\ge\pi+2\eta+2\epsilon,\\
      2(X+\eta)+\pi/2\le.9998,\qquad X+\eta+q\le.995 .
 \end{gathered}}                                                      \tag{2}
$$
从 [441 式 (8)](441-a-dilated-criterion-for-the-four-prime-remainder.md) 中删去本判据通过的原格，余式仍是带真素数和原整数条件的和，记为 $\mathcal H_4^{(444)}$。在所引书面输入下，逐个充分大的偶数 $A$，$L=\log(2A)$，
$$
      \boxed{ I(A)=2\mathcal H_4^{(444)}(A)+O(A L^{-1/2}). }         \tag{3}
$$

## 2. 连续覆盖

只需处理 443 式 (1) 的两枚修正。用 $r\le s$ 记新拆出的两个指数，$r+s=w$。不要求 $s$ 是五枚中第二大的。五枚最大的一枚有指数 $z$，所以 $s+z$ 至多是最大的两枚之和，而 $s+x+y$ 至多是去掉 $z$ 后最大的三枚之和。故
$$
                         w/2\le s\le v_* .
$$
第一段在 $l=b$、右内列 $e$ 上取短积为 $s$ 槽与 $X$ 所示的一枚或两枚之积，标记 $s$。所得 $f=s+X-\pi$，直到 $s=H(X)$ 可用。在此之后改用 $Y$，(1) 保证起点，$H(Y)\ge H(X)$。这些都直接满足 417，且 $e$ 的原权仅依赖 $e$。

还须处理的 $s$ 均在 $[u,v_*]$。对这些独立的物理整格按 [398 式 (1)–(2)](398-three-criteria-for-a-split-of-the-right-prime.md) 在 $y$ 上作完整权估计，因 $y\in[.13938,.1884]$。保留该式的负号和权以及原单位中心，写 $b=D V$，$j=\log_A D\in[j_0,\pi/2]$。下表依次取**第一条能用的行**，每个左指数代表对应的真素数，$\log_A N$ 栏写短积的指数。前三行用 417，右内列由 $be/l$ 给出。第四行用 398 式 (3)。

| 条件 | $\log_A N$ | 标记或右内除数 | $l$ | $f$ |
|---|---|---|---|---|
| $j\le r-\epsilon$ | $r$ | $r$ | $D$ | $r-j$ |
| $j\le s-\eta-\epsilon$ | $s$ | $s$ | $D e$ | $s-\eta-j$ |
| $j\le\pi-X+\epsilon$ | $t+s$ | $s$ | $V e$ | $t+s-q+j$ |
| 其余 | $X$ | $s_0=D,\ r_0=e$ | $V$ | $X+j-\pi$ |

首行 $r\le w-u$，$f-r=-j\le-j_0$。第二行 $j> w-s-\epsilon$，故 $f\le2s-w-\eta+\epsilon$。第三行 $j>s-\eta-\epsilon$ 给
$$
     f>t+2s-\pi-2\eta-\epsilon\ge\epsilon,\qquad
              f\le t+s-\eta-X+\epsilon .
$$
$\mathcal P$ 的三个左边都随 $\sigma$ 和 $f-\sigma$ 分别递增，故 (2) 给这三行的上界。第四行有 $\beta=X+\eta,\ \sigma=j\le.25$，由 (2) 最后一行及 $j>\pi-X+\epsilon$ 即可交给 398。左乘积 $X$ 只有一或两枚。

表内须在第一次平方前作分离。与 398 同样，先按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 分组粗糙合数的素因子、前缀、除数标签及区间条件，右两列或三列各有固定次除数幂、对数幂包络。$e$ 在 $D$ 或 $V$ 的同列时该列作为一个带标签的整数，不在 417 中要求它平方自由。第四行 $D$ 自身已平方自由。左边所有未选槽只给 $m$ 的除数幂重数。分离的对数及各次穿界照 443、398。故五素数修正这些格有任意对数精度。将 443 式 (2) 用于本次通过的原格的并集，得到 (3)。

## 3. 闭盒的复验

在原余式中取
$$
       \|(x,y,z,w,\pi,\eta)-(.1445,.1466,.3040,.4049,.4981,.0592)\|_\infty
                                 \le .0005 .                         \tag{4}
$$
此时 $X=z,\ Y=x+y$，(1) 可用 $H(X)\ge.22,\ H(Y)\ge.25$。具体地，$w/2+X-\pi\ge.0071,\ .22+Y-\pi\ge.0115$。在这两个下界 $.22,.25$ 上分别计算 $\mathcal P$，三个上界还各剩
$$
          (.0245,.048875,.0856),\qquad (.0017,.011875,.023).
$$
对 (2) 取 $t=y,\ j_0=y-.0005$，把 $u$ 降到 $.25$，把 $v_*$ 升到 $\pi+\eta+.0002-X$。全部条件只会更强。最小余量在第二个 $\mathcal P$ 的第一项，代入后是
$$
    3(2v_*-w-\eta+\epsilon)+2q-v_*
          \le5(.4986+.0597+.0002-.3035)-3(.4044)-3(.0597)
                 +3(.00015)+2(.4986+.0597)=.99975 .
$$
这里先合并 $\eta$，系数为正。同样合并后，另两个 $\mathcal P$ 各自的最小余量为 $.0092,.0151875$，另外三项还剩 $.0278,.0221,.0725$。因而 (4) 的整个闭盒都通过。

[TwoComplementarySums.lean](TwoComplementarySums.lean) 检查 $H$ 的公式、单调性、连续分段及闭盒条件。[check_444.py](check_444.py) 用有理数复算六坐标各取端点的 64 组以及 [441 的诊断样本](check_441.py)。种子 31、47 中，未通过 418 与 441 的样本有 54、57 个，其中 $w\ge.3746$ 的有 23、27 个，本判据各通过 14、16 个。抽样只用于诊断。$(.15,.15,.29,.41;.5,.0625)$ 仍未通过本判据。第 2 节调用的解析估计没有在本篇形式化。
