# 先在完整 Möbius 区间上处理两枚与三枚的分界

## 1. 从哪个和开始

逐个取充分大的偶数 $A$，写 $L=\log(2A)$。在 [335 第 5 节](335-the-short-prime-through-13392.md) 对 [325 的 $\mathcal H_4$](325-two-rectangles-and-one-half-weight.md) 还原真素数和 $\mu(e)$ 后，**先不取任何依赖 $e$ 的新删选**。左侧四枚原素数仍含指定槽，$n=av$，右侧真素数下文写成 $B$。沿用 [322 第 1 节](322-the-four-prime-intervals.md) 的整数端点、单位条件和中心。特别是
$$
 \lfloor A^{111/256}\rfloor<B\le\lfloor\sqrt A\rfloor,\quad
 1\le e\le U=\lfloor A^{1/16}\rfloor,\quad
 (Be,A)=1,\quad A^{.529}<Be\le A^{9/16}.
$$
权仍为 $(\log v)(\log B)\mu(e)D_{Be}(n)$。以下所选左格在全部 $e$ 上取这一原和。先按上游的办法去端带、重复以及左边界穿格，保留 $n,A-n\ge A/L^{C_0}$。以每个左格中的实际标签为代表，按 $\log n$ 归一左指数。考虑
$$
 \boxed{\quad
 .14284\le x\le y\le z\le w,\quad x+y+z+w=1,\quad
      w\ge.3746,\qquad y+w\le .563,\qquad z\ge\max(.27475,w-.126).
 \quad}                                                              \tag{1}
$$
可取其中由左格指定的任何子族。实际尺度相差一致的 $o(1)$。以 $\mathcal T$ 记其和。用 $P_a,P_b,P_c,P_d,P_k$ 表示把最大槽 $W$ 拆为两枚素数后的五枚，按指数 $a\le b\le c\le d\le k$ 排序，$k=z$。这些下标与原指定槽无关。令
$$
   \pi=\log_A B,\qquad \eta=\log_A e,\qquad q=\pi+\eta,\qquad
                    \nu=\max(d+k,a+b+c).
$$
在下列及 [443](443-the-two-longest-sums-in-the-five-prime-correction.md) 所引的书面输入下有
$$
 \boxed{\displaystyle
              \mathcal T=-\mathcal T_5'+O(A L^{-1/2}) .}             \tag{2}
$$
$\mathcal T_5'$ 沿用 443 的五枚修正、原格和所有标签，保留真素数 $B$ 和 $\mu(e)$。在整格代表点上只须保留
$$
 \begin{gathered}
    .13938\le a\le b\le c\le d\le k,\quad a+b+c+d+k=1,\quad
    d\le.2774,\quad .27475\le k\le.34664,\\
    w\le c+d\le q-.13888,\qquad d+k\le q+.0002,\qquad
                    b+c+d\le q+.0002,\\
    \nu>.502,\qquad
    \left\{\begin{array}{l}
        a\le.14284,\quad 4\pi+\eta\le14a+.0002,\\
        \text{或}\quad 1+4\pi+\eta\le21a+.0003 .
    \end{array}\right.                                               \tag{3}
 \end{gathered}
$$
还有 $.529\le q\le .5625,\ \pi\le .5,\ \eta\le .0625$。本篇要点是先处理 $\nu$ 靠近 $1/2$ 的整段。不能直接在 [474](474-the-boundary-of-the-residue-window-at-the-second-box.md) 已分过 $e$ 的某个子集上套前缀估计。

## 2. 打开最大槽

按 [443 第 2 节](443-the-two-longest-sums-in-the-five-prime-correction.md) 和 [386 第 2–3 节](386-expanding-the-largest-of-four-primes.md) 展开 $W$。因 $w\ge.3746$，指定素数仍在另外三枚内。两枚与三枚修正按非降序，保留乘积区间和位置，先去掉含指数 $\le .13938$ 的槽，用 [344](344-the-short-prime-through-13938.md) 和该文低段。对 $\mu(e)$ 有 $|\mu(e)|\le1$。原比较中的 $\log v$ 随 $W$ 一起还原。排序、端带及乘积穿格仍由移位矩支付。

原来 443 还用了 $y+w\le q+.0005$。这里在新切 $e$ 前只用 $y+w\le.563$。由 (1) 得
$$
       w\le.42016,\quad y\le.1884,\quad z\le.33972,\quad
                     w-.13938\le z-.01338 .
$$
三枚修正若存在，$w\ge.41814,\ z\ge.29214$，照 443 用 [324 式 (1)](324-six-primes-and-the-simultaneous-thin-bound.md)，重数组合只付一次合计误差。粗糙整数一项仍可在它自己的一支上分 $e$，用 [385 式 (1)](385-a-free-left-slot-and-two-squarefree-factors.md)。取 $\beta=x+\eta,\ h=q-w$，有
$$
 \begin{gathered}
  .10\le h,\qquad \beta-h\ge .01398,\qquad
                \beta\le.2509,\qquad q+w\le.98266,\\
  3\beta+h\le.9998,\qquad\beta+h\le.4998,\qquad
   4\beta+q+w\le1.9998,\qquad 2\beta+q+w\le1.4998 .
 \end{gathered}
$$
最后两式可用 $x+w\le.563$ 和 $x\le.1884$。这样 (2) 右边只余带负号的两枚修正。新指数记为 $r\le s,\ r+s=w$。由 $s\le w-.13938$，$k=z$。有
$$
         w\le c+d=\max(x+y,y+s,w)\le.42362.                         \tag{4}
$$
到此未在两枚修正中选取任何 $e$ 子集。

## 3. 两个互补积都靠近平方根

取 $\nu\le.502$。在一组左代表上令 $u$ 为较大的积 $P_d P_k$ 或 $P_aP_bP_c$，相等任选一方。取 $\sigma=d$ 或 $c$ 分别作标记。因 $a+b+c\ge.498$ 且 $d+k\le.502$，有
$$
                  .166\le c\le d\le.22725 .                         \tag{5}
$$
实际左积在原代表的常数倍内，因此整格上 $u\gg\sqrt n$。先按左格与 $B$ 倍区间检查 $u/B$ 的下端是否至少 $L^{C_1}$，$C_1$ 在下面选。若未达到，则全块上
$$
      \sqrt A L^{-C_2}\le B\le\sqrt A,\qquad
      \sqrt A L^{-C_2}\le u\le\sqrt A L^{C_2}
$$
对某一固定 $C_2$ 成立。应用 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md)，这是五个左素数的情形，原指定素数仍 $\le A^{1/4}$。所需两个前缀是
$$
                         U,\qquad
          \min\{U,\lfloor A^{.529}/B\rfloor\}.
$$
上截点 $Be\le A^{9/16}$ 由原整数上界自动保证。每个倍区间内正前缀的上限比有界。先把含 $\mu(e)$ 的和作完再取绝对值，按 $u$ 的两种选择及五枚的有限个位置分开。每个五元组还原原 $W$ 及指定槽的办法有界，$|\log v|\le L$。所以同时合计所有这些块的费用是 $O(A(1+\log L)^{O(1)}/L)$，不再乘左格总数。

其余块有 $F=N/P\gg L^{C_1}$，其中 $N,P$ 分别是 $u,B$ 的尺度。本步可切 $e$，在各独立格上取 [417](417-a-marked-prime-in-any-short-product.md) 的 $l=B,\ t=e$。记 $f=\nu-\pi,\ h=2q+f-1$。因 $\pi\ge.4665$，
$$
 \begin{gathered}
  0\le f\le.0355,\quad .058\le h=\nu+\pi+2\eta-1\le.127,\\
  2f+h-\sigma=3\nu-\pi+2\eta-1-\sigma\le-.0015,\\
  4q+5f+2\sigma\le2.8,\qquad 2(q+f)+3\sigma\le1.9 .
 \end{gathered}                                                       \tag{6}
$$
特别是 (5) 和 (6) 下无需让 $F$ 大于 $A$ 的固定正幂。这里给出放宽 417 式 (2) 首行 $f\ge.00015$ 的全部位置。

* 在 417 第 2–3 节，先按目标精度定外权截断和所需方差精度。取 $\Delta=L^{C_3}$，大公因子及相同短积的费用分别至多固定对数幂乘 $\Delta^{-1}+F^{-1}$ 和 $F^{-1}$。这里使用的是该文第 3 节对两个真行先合计移位除数矩的版本。取 $C_3$ 后，小公因子要求本原大筛及小导子估计达到某个 $L^{-K}$，其中 $K$ 可依赖 $C_3$。大筛中 $Q\ll P\Delta$ 的体积项除以 $N^2$ 至多是固定对数幂乘 $Q/N\ll L^{C_3-C_1}$。故最后取 $C_1$ 足够大即可。诱导误差仍用每个槽至少 $.13938$。不能在 $F^{-1}$ 前花任意小的 $A$ 幂。
* 双中心的非零频率用 $1/M$，混合项用 $1.5(q+f)-1\le-.15325$。$g\delta\ll F$ 比每枚短素数小固定幂，取逆和频率分离照 417 第 4 节。按整条频率帽分离时区间总变差和对数幂预算不依赖 $C_1$。
* 第二平方用 (6) 的对角余量。零补全与重复标记的指数满足 $2h-q\le-.27$ 与 $3q+13f/4-1.75-\sigma/2\le-.025$。不同标记用 [301 式 (1)](301-the-difference-with-variable-hecke-divisor.md)，只要求 $1\le G\ll F\le S A^{-c_0}$ 和 $1\le H\le S A^{-c_0}$，$S,H$ 分别为标记和频率尺度，$c_0>0$ 可固定。417 式 (4) 的两类费用由 (6) 支付。例如 $q+f+1.5\sigma\le.95$，两个补项由 (5) 和 $h\ge.058$ 均小于 $.011$；加上固定指标的正部时另用 $q+5f/4+\sigma/2\le.70$。

先定格数、各次分离和恢复所需的精度，再定这里的 $C_1$，只改变前一段的 $C_2$。故这一支总计也合格。这一顺序不要求对同一小量同时使用固定幂和对数幂两种估计。

## 4. 还原另外的限制

以下 $\nu>.502$，可逐格选 $e$。若 $d\ge.2774$，五枚中至少两枚达到此界，直接用 [323 第 1 节推论](323-five-primes-with-a-large-factor.md)。若 $d+k\ge q+.0002$，按 443 式 (5) 的三行，$d+k\le.58186$，取 $P_dP_k$，标记 $P_d$。若 $b+c+d\ge q+.0002$，用 323 式 (3) 取中间三枚，标记 $P_b$。所需
$$
          b+c+d=1-a-k\le.58587,\quad b\le.19529,\qquad
                    c+d+q\le.98612
$$
由 (4) 及排序给出。余下 $c+d\le q+.0002-b\le q-.13918$，比 (3) 略强。

在真素数 $B$ 上，取 $P_a$，另外四枚作为带除数包络的 $m$。若 $a\le.14284$，未被 [456 式 (1)](456-the-short-prime-through-14284-at-the-upper-moduli.md) 覆盖须有 $4\pi+\eta\le14a+.0002$。若 $.14284\le a\le.14582$，未被 [461 式 (1)](461-common-primes-and-the-short-prime-through-14582.md) 覆盖须有 $1+4\pi+\eta\le21a+.0001$。若 $a\ge.14582$ 则 $21a+.0003\ge3.06252>1+4\pi+\eta$。因此 (3) 的末行是并集。将以上步骤理解为在实际格上选用有余量的估计，拆分前后共用同一个父格标尺。具体取 $x,y,z,w$ 不变，拆出 $W=P_rP_s$ 时用 $r=w\log P_r/\log(P_rP_s),\ s=w-r$。这样新格选列时和仍精确为 1，在原乘积区间内换成实际尺度只有 $O(1/L)$ 的变动，未拆列也有此性质。排序时保留原位置。第 3 节的 $u$ 在代表值的常数倍内足够，其他步骤只需一致的 $o(1)$。至此证明 (2)。

## 5. 复验

[FivePrimeMidpoint.lean](FivePrimeMidpoint.lean) 的七条局部定理用实数核对父格、五枚修正、中点与两条短素数必要条件。[check_477.py](check_477.py) 复算 12 个尺度顶点、750 组两枚及 493 组三枚的选择，另用 2,376 组整数检验去掉下前缀的端点及窄带代数。执行 `python -B -X utf8 collab/codex/check_477.py`。解析大筛、上界筛与 (2) 本身尚未形式化。
