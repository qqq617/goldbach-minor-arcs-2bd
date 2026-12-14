# 第一盒只余一对右素数

## 1. 原格和余项

逐个取充分大的偶数 $A$，记 $L=\log(2A)$。沿 [446 第 1 节](446-six-remaining-right-factorizations-in-two-boxes.md) 的 I 型各项和区间。左槽为 $X,Y,Z,T$，前三个各为一枚素数，$T$ 可以是一枚或两枚素数的积，两枚时各自指数至少 $.13938$。写 $x,y,z,t$ 为左代表指数，依次在 $.150,.260,.290,.300$ 的 $.00005$ 闭邻域，$\pi\in[.49995,.5],\ \eta\in[.06245,.0625],\ q=\pi+\eta$。取固定 $0<\epsilon\le.00001$。对 $56$ 记
$$
      b=D V,\qquad e=jP,\qquad
      d=\log_A D,\quad v=\pi-d,\quad a=\log_A j
$$
为格代表，$D,V$ 分别为编号 5、6 的真素数，$P$ 及 $j$ 如 446 式 (1)。定义 $\mathcal T_{56}^\circ$ 只留以下代表条件的整格，
$$
 \boxed{\quad 1-x-5y/2-\epsilon<d<\pi-t+\epsilon,\qquad
                    y+v+a<q+\epsilon .\quad}                      \tag{1}
$$
格内不移动原整数端点。用 446 的书面输入、[530 式 (3)](530-a-left-prime-with-one-right-factor-removes-036.md) 和下文估计，对于任意固定 $J>0$ 有
$$
 \boxed{\begin{gathered}
   \mathcal T_{036},\quad\mathcal T_{445},\quad
   \mathcal T_{56}-\mathcal T_{56}^\circ\ \ll_{\epsilon,J} A L^{-J},\\
                  \mathcal T=-\mathcal T_{56}^\circ
                                   +O_{\epsilon,J}(A L^{-J}).
 \end{gathered}}                                                     \tag{2}
$$
第一行逐项估计。特别地，(1) 蕴含
$$
      .199815<d<.20006,\qquad a<.00262,\qquad
                      x+5y/2+\pi-t>1-2\epsilon .
$$
对 $56$ 本身也可把这三个必要条件改用更精确的 (1)。$\epsilon$ 在选格前固定，不把 $\epsilon\to0$ 同 $A\to\infty$ 交换。

## 2. 在两枚 4 号素数之间拆开

$036$ 已由 530 处理。写 $445$ 中 $b=r_1r_2D$，两枚 4 号素数按 $r_1<r_2$ 排序。取
$$
              U=Y,\quad m=XZT,\quad l=e r_1,\quad
                            \text{右内列为 }r_2D .
$$
将严格比较、$b$ 的乘积窗口及对数权按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 分离，$e$ 的限制只在 $l$ 上。右边每列有固定的除数幂和对数幂包络。在 [528 式 (1)](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 记 $u=\log_A r_1,\ \nu=y,\ \sigma=\pi-u$。由 $.14970\le u\le.15270$，
$$
 \begin{aligned}
     f=y-u-\eta&\ge.04475,\\
     2h-\sigma=2y+\pi-u+2q-2&\le-.00460,\\
     3h-2y=y+3(\pi-u)+3q-3&\le-.00155 .
 \end{aligned}
$$
因此整段 $445$ 有 (2) 的界。将两枚 4 号留在同一列会错过这个选择。这一行及 530 式 (3) 也适用于以任意固定除数幂和对数幂包络的 $e$ 权取代原 $e$ 权，含去掉 $jP$ 的限制。$Z$ 在两项中只进入补积。

## 3. 把剩下的两端推到任意固定余量

对 $56$ 在整个 $.19720\le d\le.20030$ 上分别核查。前两步同 [472 第 2 节](472-the-long-column-on-the-right-divisor-axis.md)，重算严格界。各自独立选格，先分离右乘积端点再开始估计。

**左端。** 若 $d\le 1-x-5y/2-\epsilon$，取 $U=XY$，标记 $Y$，$l=V e$，内列 $D$。用 [471 式 (1)](471-two-restricted-projections-for-a-long-right-column.md) 和 [470 式 (1)](470-the-refined-dilation-window-for-four-prime-cells.md)，$\lambda=.1336,\ \alpha=.018$。有
$$
 .04460\le f=x+y+d-q\le.048,\qquad .1694\le h=2q+f-1\le.173 .
$$
于是 $2\alpha<f,\ 3\alpha<\lambda,\ q+f+\alpha<2/3$。470 的首行代入上述范围即得。其余各式有
$$
 \begin{aligned}
 2f+h-y-\alpha&\le-.00895, & 2h+\alpha-q&\le-.1984,\\
 5f/4+2h-q+1/4-y/2-\alpha/4&\le-.0408,&
 4q+5f+2y-3-\alpha&\le-.0079,\\
                q+f+3y/2&=x+5y/2+d\le1-\epsilon .
 \end{aligned}
$$
这里没有使用右内列短于 $X$ 的假设。

**右端。** 若 $d\ge\pi-t+\epsilon$，取 $U=T,\ l=V,\ r_0=e,\ s_0=D$。按 [389 第 2 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 的第一轮和 [307 式 (3)](307-triples-through-17-over-32.md)，$\beta=t+\eta,\ \sigma=d$，有
$$
 \begin{gathered}
    \beta+d-q\ge\epsilon,\quad t+q\le.86255,\quad
       2\beta+d\le.92540,\quad 2\beta+q+2d\le1.6882,\\
       \beta+q+4d+7/96+4(.25-d)/3<1.87 .
 \end{gathered}
$$
$D$ 是一枚素数，$T$ 含一枚或两枚素数，均满足该处的单位中心与分解要求。用 307 的严格形式使首项可用任意固定正余量。

**余下的 $j$。** 若 $y+v+a\ge q+\epsilon$，取 $U=Y,\ l=DP$，内列 $jV$，用 528。$e=jP$ 的原区间、$b=DV$ 的原区间分别作乘积比较分离，$\mu(e)=-\mu(j)$。此时 $f\ge\epsilon$，且 $v+a\le.30280+.0029=.30570$，所以
$$
      2y+(v+a)+2q-2<-.049,\qquad
      y+3(v+a)+3q-3<-.135 .
$$
这即给 (1)。前两步仍可用第 2 节所说的任意 $e$ 权。

## 4. 中心和复验

点 $(x,y,z,t;\pi,\eta)=(.15,.26,.29,.30;.5,.0625)$ 取 $d=.2,\ a=0$。两端同时取到无余量的临界值，第三步有 $f=-.0025$。取 $U=Z$、内列 $V$ 时 $2h-v=.005$。因此 (2) 并未估去这一点的 $56$ 型。

[程序](check_531.py) 核 16 组 $445$ 端点、160 个 $56$ 位置及中心等号。[OneRightPairRemains.lean](OneRightPairRemains.lean) 独立核 7 条局部定理，包括连续范围和符号合并。运行 `python -B -X utf8 collab/codex/check_531.py`。所引解析估计和 (2) 未形式化。
