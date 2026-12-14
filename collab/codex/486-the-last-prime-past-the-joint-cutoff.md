# 首次越界的最后一枚素因子与五槽和的单个右整数

## 1. 用四列和五列自由整数表示左边

以 [483 式 (3)](483-nine-parents-of-the-same-five-primes.md) 为起点，保留第 1 节的全部整数端点、原格及对数权。仍逐个取充分大的偶数 $A$，$L=\log(2A)$。右侧用 $B,e$，$\pi,\eta,q$ 分别是 $B,e,Be$ 以 $A$ 为底的格代表指数。按 [480 第 5 节](480-the-entire-remainder-with-free-integer-factors.md) 使用独立物理格及端带约定。新增的分支也由代表选定，选定后不改变格内截点。

**四槽。** 在 483 式 (1) 进一步取
$$
 \nu=y+w\le q+.00015,\qquad
 g=\begin{cases}
         1/32& .2196\le y\le.2704,\\
         1/48&\text{其他}.
     \end{cases}                                                     \tag{1}
$$

**五槽。** 对 483 式 (2)，把前三槽的代表指数按大小记成 $a\le b\le c$，其余为 $d,k$。仍以有位置的三元组求和，不增加 6 的因子。取
$$
 \begin{gathered}
    \nu_+=d+\max(k,b+c)\le q+.00015,\qquad \nu=a+b+d,\\
    g=\min\left(\frac1{16},\frac{1.9998-q-\nu-3a}{7},
                            \frac{.2758-a}{2}\right)\ge.0593 .
 \end{gathered}                                                       \tag{2}
$$
特别要区分这里的两个短积。较大的一个用于先删整格，另一个用于改变右权。

两式共同取
$$
   \kappa=q-\nu+.0002,\qquad D_*=\lfloor A^\kappa\rfloor,\qquad
   G=\lfloor A^g\rfloor,\qquad
   J_G=\mathbf1_{(G,\infty)},\quad
   C_i(m)=\mu^{*i}(m)+i(\mu^{*(i+1)}*J_G)(m)\quad(m\le D_*) .
$$
$*$ 是 Dirichlet 卷积。对右边去掉 $B$ 为素数的条件，$\mu(e)$ 改为下式的求和系数。各新槽独立取正整数，再按所列乘积条件限取。
$$
 \boxed{\begin{gathered}
   B=d_0 B_1\cdots B_r,\qquad e=c_0 E_1\cdots E_t,\qquad
     c_0d_0\le D_*,\qquad B_i,E_j>G,\qquad B/B_i>A^{.1403},\\
        \frac{(-1)^{r-1+t}}{r}\ C_r(d_0)C_{t+1}(c_0),\qquad
       2\le r\le r_*,\quad 1\le t\le t_* .
 \end{gathered}}                                                      \tag{3}
$$
仍乘 $\log B$，要求 $(Be,A)=1$，保留完整的 $D_{Be}(n)$，不要求 $(B,e)=1$。列数上界为
$$
 \begin{array}{c|cc}
  &r_*&t_*\\ \hline
  \text{四槽，}g=1/48&23&2\\
  \text{四槽，}g=1/32&15&1\\
  \text{五槽}&8&1 .
 \end{array}
$$
五槽时 (3) 中 $c_0\le A^{.0032}$，系数即
$(-1)^r\mu^{*r}(d_0)\mu^{*2}(c_0)/r$。**右边没有任何粗糙条件。**

每个原左槽 $W$ 直接换成一列
$$
     W=\lambda u,\qquad
    h(\lambda)=\mu(\lambda)\mathbf1_{P^+(\lambda)\le z_0,\ \omega(\lambda)<K_0},
 \quad z_0=\exp(L/\log^2(2L)),\quad K_0=\lceil C_*\log(2L)\rceil .    \tag{4}
$$
这里 $u$ 自由，$h(1)=1$，$\omega$ 计不同素因子，$C_*$ 为充分大的固定常数。去掉 $(n,A)=1$，所有原位置权和原比较仍按 $W$ 计算。所得两和分别记为 $\mathcal V_4,\mathcal V_5$。在下文及上游书面输入下，
$$
       \boxed{\displaystyle
             I(A)=2\mathcal V_4(A)-\mathcal V_5(A)
                            +O(A L^{-1/2}).}                        \tag{5}
$$
与 480 式 (4) 相比，五槽系数已包括九种还原的权。两边的长列都是区间整数，左长列数恰好是四或五。短系数、乘积条件和中心仍须同时估计。

## 2. 先删整格

在动右边以前，四槽的 $y$ 槽和五槽的 $d$ 槽各可视为素数。确实各槽均为 $R_Y$ 粗糙，$Y=\lfloor A^{.1336}\rfloor$，指数小于 $3(.1336)$。这两个槽若合成，则较小的一枚素数指数至多 $.1387+o(1)$，由 [484 式 (1)](484-the-short-prime-with-an-arbitrary-right-weight.md) 删去。标记素数以外的所有标签并入左补积，穿过槽界、重复素数及余部的先后比较用 [386 第 2 节](386-expanding-the-largest-of-four-primes.md) 的细格和平方因子计数。四槽最小槽因 $x\le.25$ 已是素数。五槽前三枚同理。

凡使用 [417](417-a-marked-prime-in-any-short-product.md) 时，若所取的 $w$ 或 $k$ 槽合成，按同一步骤分成两个独立素数区间，指数至少 $.1336$。短积总共至多三枚。两个槽中没有用来作短积的部分始终可留在左补积。细格的工作只为估计相应整和，保留项恢复原区间。对数权拆成逐列的对数，按分部求和消去。下列所有格上费用都可取 $O_J(AL^{-J})$，$J>0$ 任意。

四槽若 $\nu\ge q+.00015$，直接取短积 $y,w$，标记 $y$，$l=Be$，内列取 1。[417 式 (2)](417-a-marked-prime-in-any-short-product.md) 中有
$$
  3\nu-q-y=2\nu+w-q\le.9514,\quad
  5\nu-q+2y\le 2.8403,\quad \nu+1.5y\le.979 .
$$
五槽在原窗可用
$$
  .1439\le a\le b\le c\le.1561,\quad
  .2529\le d\le.2721,\quad .2859\le k\le.3021 .
$$
由 $a+b+c\le1.5(b+c)$ 有
$$
   .55174\le(2+3d)/5\le\nu_+\le.5843 .
$$
若 $\nu_+\ge q+.00015$，取该短积，标记 $d$，仍用 417。对应的三个上界是 $.971,\ 2.9367,\ .99245$。所以留下 (1) 和 (2) 的第一行即可。临界取等处两种取法都可用，只选一次。

## 3. 允许的右内列

对 (1) 有 $.00005\le\kappa\le.0416$ 和 $\eta-\kappa\ge.0209$。只要把 $Be$ 分成 $lT$，$D_*<T\le D_*G$，置 $\rho=\log_A T,\ f=\nu+\rho-q$，则
$$
                       .0002\le f\le g+.0002
$$
至一致 $o(1)$。当 $g=1/48$ 时，$\rho\le.0625$，按 [480 式 (5)](480-the-entire-remainder-with-free-integer-factors.md) 分 $y\ge.189$ 与 $y\le.189$。后者允许 $l,T$ 为合数，标记与右内列共同放入第二个平方。用的只是右内列比每枚左素数小及其余部有除数包络。若 $g=1/32$，直接标记 $y$，按 417 式 (2) 有
$$
   3f+2q-y\le.99975,\qquad
   q+5f/4+y/2\le.7370125,\qquad q+f+1.5y\le.99955 .
$$
此处 $\rho$ 不必小于 $\eta$。417 的这一行允许任意分离的右内列。

对 (2) 有 $q\ge.55159$ 及
$$
 \begin{gathered}
   2a+.2529\le\nu\le q+.00015,\qquad
   \nu+a=1-k-c+a\le.7141,\\
    .00005\le\kappa\le.022,\qquad \eta-\kappa\ge.0405 .
 \end{gathered}                                                       \tag{6}
$$
由 $3a\le.4612$ 得 (2) 中 $g$ 的下界。先给出两种可用内列，均取前三槽中指数最小的两个和 $d$ 槽为短积。

* 若 $.0002\le f\le.029$，$T$ 可为任意列，标记 $d$ 用 417。上面三式把 $y$ 改成 $d$ 后分别至多 $.9591,.7348,.99965$。
* 若 $T$ 为素数，$\kappa\le\rho\le g$，$f\ge.0289$，改为标记 $a$。由 (2)、(6) 有
$$
       q+\nu+3a+7\rho\le1.9998,\qquad a+2\rho\le.2758 .
$$
  正是 [485 式 (1)](485-a-marked-triple-and-an-inner-prime-through-0593.md)。这里要用 $T$ 上有对数幂包络，$l$ 与 $T$ 不必互素。

现在说明为何这两行足够。给定一个不超过 $D_*$ 的起点，按固定槽序，槽内按升序逐枚添入不大于 $G$ 的素因子，含重数。设首次越过 $D_*$ 时最后一枚为 $p$，在添入 $p$ 前的积为 $u$。只在上述五槽分支改变内列的取法，
$$
 \boxed{\qquad
   T=\begin{cases}
      up & p\le D_*,\\
      p & p>D_* .
      \end{cases} \qquad}                                          \tag{7}
$$
首行有 $D_*<T\le D_*^2$，即 $f\le\kappa+.0002\le.0222$。次行 $D_*<T\le G$，故由 $f$ 的两段覆盖。后一行中 $u$ **整个放回 $l$**，以保持内列是素数。四槽一直取 $T=up$。

## 4. 真右权与整数右权都可用 (7)

取 $s_G(m)=\prod_{p\le G}p^{v_p(m)}$。在 (1)、(2) 均有 $B,e>D_*$，$B>G$。先在
$$
                            s_G(Be)\le D_*                            \tag{8}
$$
上用 [479 式 (3)](479-one-truncation-for-the-prime-and-the-mobius-weight.md)。此时 $B,e$ 各有一枚 $>G$ 的素因子，即使原窗含 $e\le G$ 也没有问题。取该文 $R(B)=1$。用 $\Lambda(B)$ 代 $\mathbf1_{\mathbb P}(B)\log B$ 与 $\mu(e)$ 相乘，导数恢复 (3) 外的 $\log B$，素数高次幂由 479 第 2 节删去。因 $\kappa<2g$，短逆系数恰如第 1 节。由 $B\le\sqrt A,\ e\le A^{1/16}$ 及严格下界 $B_i,E_j>A^g$，得到 (3) 的列数表，暂容许 $r=1$ 且不带 $B/B_i$ 的限制。五槽又有 $\kappa<g$。

为撤去 (8)，须分别验证两边。真右权从 1 开始，在 $e$ 中遇到首次越界，$\mu(e)$ 只需平方自由支集。整数右权从 $c_0d_0$ 开始，因为系数本身只支于 $G$ 光滑数，依次处理 $B_1,\ldots,B_r,E_1,\ldots,E_t$。若 $T=up$，按 479 第 3 节逐槽切开，已取和未取部分的端点比较及前缀条件全都分离。若 $T=p$，之前各整槽的光滑部分都属于 $l$。当前槽写成 $u' p v'$，条件为
$$
  P^+(u')\le p\le P^-(v'),\qquad p\le G,\qquad
      u=(\text{起点})\cdot(\text{先前各槽的光滑部分之积})\cdot u'
                    \le D_*<p .
$$
取 $P^+(1)=1,\ P^-(1)=+\infty$。平方自由槽要求两端严格不等，其 Möbius 权分到三段。自由槽取非严格比较。若 $v'$ 再含 $p$，选的是第一份，并无重复因子个数的乘数。如此恰好重建唯一越界，不再附加 (8) 的反面。比较 $\le G$ 和首次越界时使用整数截点。

按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 和 [moments/012 式 (2)](moments/012-splitting-the-centered-mobius-weight.md) 在第一次平方以前分离右侧所有跨列比较及原乘积窗。$\log B$ 按因子拆开。$T=p$ 的模式只有秩相位、区间、单位、素数指标及至多固定次对数，除数重数全在 $l$。内列是 $up$ 时只需固定除数幂包络。各模式系数绝对和总计对数幂。因而第 3 节给出两边的 (8) 外部分有任意对数精度。整个步骤在左槽恢复为任意整数以前完成。

还有一种保留真素数的写法。仅用真右权上的越界，在五槽留下
$$
       e=c_0P,\quad P>G\ \text{素数},\quad
       c_0\le D_*,\quad c_0\le A^{1/16}/P,\qquad
                         \mu(e)=-\mu(c_0).                           \tag{9}
$$
$P$ 唯一，因为 $2g>1/16$。例如 $a=b=c=.15,\ d=.26,\ k=.29,\ \pi=.5,\ \eta=.0625$ 时
$$
       \nu=.56,\quad \kappa=.0027,\quad g=.4273/7,\qquad
                      \log_A c_0\le .0102/7 .
$$
(9) 用于原来的 $B$ 素数时。不能把这里的 $-\mu(c_0)$ 当成 (3) 中的 $-\mu^{*2}(c_0)$。

## 5. 最长右列和左端的有限容斥

若 $B/B_i\le A^{.1403}$，按 [480 第 4 节](480-the-entire-remainder-with-free-integer-factors.md) 取 $l_0=B/B_i$，$B_i$ 本身是自由整数，不再有 $\delta_i$。这里的 $B_i>G$ 自动成立。若是四槽，取指数 $x$ 的左素数。若是五槽，取 $a$。两种选法的单素数指数都在 $[.14284,.25]$，左补积只需固定除数包络，故该节的整权估计仍成立。$r=1$ 时 $B/B_i=d_0\le D_*$，故整行消失。这就得到 (3)。

对保留的右权，按 306 分离 $c_0d_0$ 和 $Be$ 的限制，$B/B_i$ 是 $B$ 列内部条件。合计到 $B,e$ 后，各自有固定次除数幂包络。此时再用 484 式 (1) 加回第 2 节删去的 $y$ 槽、$d$ 槽中的合数，只在保留格上进行。其后在每个原槽逐次以 $R_{z_0}$ 代 $R_Y$。按 480 第 5 节的差分权，在 $(z_0,Y]$ 中标记一枚素数，删平方后其余部权除以 1 加上余部中这个区间的素因子数。各步只需 484 第一行，新乘积边界都先在更细的左格上处理。这里 484 允许任意 $B$，故在还原左端时无需在右边插入小素数筛。最后去掉 $(n,A)=1$ 的限制只涉 $p\mid A,\ p>z_0$，取 [402 第 5 节](402-the-balanced-point-as-an-integer-sum.md) 的容斥及其尾项，便得 (4) 和 (5)。

(5) 保留了五槽中 $P_i$ 的三个位置，左权为 $3\log n-\log(P_1P_2P_3)$。没有在 (4) 上再插入一次素数恒等式。未证的是 $2\mathcal V_4-\mathcal V_5=o(A)$，尤其 $P$ 接近 $A^{1/16}$ 的 (9) 需要另作估计。

## 6. 复验范围

运行 `python -B -X utf8 collab/codex/check_486.py`。[程序](check_486.py) 核四槽 79 个、五槽 196 个有理顶点。放宽五槽范围后算得 $10^6 g$ 最低为 $1247200/21$。另对 299,603 个首次越界重建切口，其中 162,768 个在末枚与补列有公因子，检查 29,176 个联合权，含 11,392 个非平凡的 $e$ 小段。这里的有限系数检验在 (8) 内含素数幂和 $r=1$，先于解析删项。[LastPrimeOfThePrefix.lean](LastPrimeOfThePrefix.lean) 的 11 条局部定理以锁定的 Lean 4.36.0 和 Mathlib 通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。没有形式化各解析估计或 (5)。
