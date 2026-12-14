# 第一盒实际样本的唯一短方向

## 1. 一条二次矩目标

取 [531 式 (1)](531-only-one-right-pair-in-the-first-box.md) 尚余的 $56$ 整格。固定充分大的偶数 $A$，选左短积 $U=Z$、公共模数 $l=D e$、右内素数为编号 6。按 [517](517-a-right-prime-and-the-actual-projective-sample.md) 及 [528](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 的第一轮记号，分别写成尺度 $N,P,S$，并记
$$
 C=NS,\quad F=N/P,\quad H=L^{C_1}PS^2/M,\quad V=S/H,\qquad
         MN\asymp_{\log} A,\quad L=\log(2A).
$$
这里 $V$ 是换代表时的长度，替换 531 中的右素数记号。$\lesssim$ 允许任意固定小幂。$N,S,PS$ 的代表指数记为 $z,\sigma,q$。由 531 的两端条件有
$$
 .28995\le z\le .29005,\quad .29989\le\sigma\le .300185,\quad
              .5624\le q\le .5625 .
$$
只计到 $o(1)$，$F,H,V$ 的指数依次为 $f=z+\sigma-q,\ h=z+\sigma+q-1,\ v=\sigma-h$，满足
$$
 \begin{aligned}
  .02734\le f\le .027835,\quad .15224\le h\le .152735,\qquad
             .14745\le v\le .14765,\\
  2z+\sigma+v=1+f,\quad 2z+v\le.72775,\quad
       2h-\sigma\le.005285,\quad 3h-2z\le-.12189 .
 \end{aligned}                                                     \tag{1}
$$

取 $s\asymp S$ 中任意一组不整除 $A$ 的素数和 [521](521-the-fourth-moment-on-primitive-directions.md) 的共同光滑帽，写
$$
 z_s(c,X)=\mathbf1_{s\nmid c}\sum_{j\ne0}
          \phi_s(j/H)\mathrm e_s(-j X\bar c),\qquad
                      Z(c,X)=\sum_s z_s(c,X).
$$
$Z(c,X)$ 与左槽 $Z$ 用参数区分。下面给出**充分条件**，暂不假设它已证。

令 $Y=(d,n)$ 为本原向量，$d$ 为不整除 $A$ 的素数，$d\asymp N,\ |n|\le K N V$。$K$ 为充分大的固定对数幂。取
$$
       \Lambda_Y=\{(c,X)\in\mathbb Z^2:d X-c n\equiv0\bmod A\}.
$$
$B=(c,X)$ 在 $\Lambda_Y$ 内本原指在该格的整数基下两坐标互素。用 $\mathcal B_Y$ 记其中 $c\asymp C,\ |X|\le K C V$ 的格内本原点。若有固定 $\epsilon>0$ 使
$$
          \boxed{\displaystyle
        \sum_Y\sum_{B\in\mathcal B_Y}|Z(B)|^2
                    \lesssim N^2 V S^3 A^{-\epsilon},}             \tag{2}
$$
则这些格上原和为 $O_J(A L^{-J})$，$J$ 任取。(2) 只需对任意上述一套帽分别成立，左边不在每个点取帽的上确界。

## 2. 实际点和每个方向内的坐标

两份右内素数相等时已经属于大公因子。其余 $\delta=1$。由 $f>0,\ z+\sigma<2/3$ 以及 (1)，[417 第 2–4 节](417-a-marked-prime-in-any-short-product.md) 用于相同短积、完整周期及混合项的条件满足。真乘积里取差为正的方向，写
$$
  u-d=l g,\qquad u,d\asymp N,\quad r\asymp S,\quad 0<g\ll F,
             \qquad c=u r,\qquad X_0\equiv A g\bar d\bmod c .
$$
$u,d,r$ 为素数，$u\ne d$，且 $g$ 小于三者。原单位条件给 $(A,cd)=(c,d)=1$，故 $(X_0,c)=1$，允许 $(g,A)>1$。取 $0\le X_0<c$，对 $0\le i<V$ 写
$$
  X=X_0+i c,\quad n=(dX-A g)/c,\qquad
      |n|\ll NV+AF/C\ll_{\log} NV .                                \tag{3}
$$
于是 $(d,n)=1$，因为 $(d,Ag)=1$。$B$ 在整数平面已本原，当然在 $\Lambda_Y$ 内本原。若另一短方向 $Y'=(d',n')$ 也产生 $B$，则
$$
       c(d n'-d'n)=A(d'g-dg').
$$
由 $(c,A)=1$ 和 $|d n'-d'n|\ll K N^2 V<A$ 得两个方向平行，本原且第一坐标正，故相同。于是 $g$ 也固定，$r\mid c$，再用 $u=c/r,\ l=(u-d)/g$，重数为除数级。即使只要求 $B$ 属于两个格，只要 $(c,A)=1$，两个短方向仍须相同。

固定 $Y$ 后取 $a\equiv-A\bar n\bmod d,\ b=(A+a n)/d$。由于 $d b-a n=A$，$Y$ 与 $(a,b)$ 构成 $\Lambda_Y$ 的基。事实上由 $d X-c n=A g$ 直接得 $c\equiv g a\bmod d$，故
$$
 B=mY+g(a,b),\qquad m=(c-g a)/d,\qquad (m,g)=1.
$$
取 $0\le a<d$ 时 $m\ll S$，对固定 $g$ 自由参数 $m$ 的区间长度至多 $O(S)$。原来的模数标签还给出
$$
  d(X-r n)=g(A+l r n),\qquad
   \frac{B-rY}{g}=\left(lr,\frac{A+l r n}{d}\right)\in\mathbb Z^2.  \tag{4}
$$
式 (2) 放掉了 (4) 中对 $r$ 的要求，保留整个格。有 $|g|\ll_{\log} F$，所以每格 $O_{\log}(S F)$ 个点，即使允许 $g=0$ 也如此。
## 3. 核对目标的归一化

按 517 第 2 节，分离实相位、区间和除数权之后，所需一次绝对和 $\mathcal R$ 以 $N^2 S^2$ 为相对尺度。每个外位置中的相位为
$$
         \mathrm e_c(j X_0\bar s)=
              \mathrm e_s(-j X\bar c)\mathrm e(jX/(c s)).
$$
对所有 (3) 的代表都成立。依 [522 第 3 节](522-primitive-residues-and-bounded-common-factors.md) 在 $X/(cV)$ 上分离最后一个因子。每个模式只改变 $\phi_s$，对共同帽的估计合计至多损对数幂。任意区间最大值仍可按 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 的二分树和独立符号在平方和中处理。每个原位置有 $\gg V$ 份代表，原位置至多 $\lesssim N^2 S$ 个，因为 $g\mid u-d$。用 Cauchy、上节的重数及正性，
$$
 \boxed{\displaystyle
       \left(\frac{\mathcal R}{N^2 S^2}\right)^2
           \lesssim\frac{\sum_Y\sum_{B\in\mathcal B_Y}|Z(B)|^2}
                           {N^2 V S^3}.}                           \tag{5}
$$
右边按分离后的共同帽取一致界。差为负的方向交换两份。由此得 (2) 的蕴含。

中心 $(z,\sigma,q)=(.29,.30,.5625)$ 处，预期每格约 $S F$ 个点，每点的二次矩为 $S H$ 量级。这两者乘积与 $S^3$ 的比为 $FH/S=A^{-.12+o(1)}$。这里的预期只说明可容许的误差。若把 (2) 的点先限回 $(c,X)=1,\ (c,A)=1$，再只用全体方向的第四矩和 Cauchy，则所得右边费用为 $\lesssim H\sqrt{F/S}=A^{.01625+o(1)}$。原取样上 [528 式 (3) 后一行](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 给 (5) 左边的上界 $\lesssim H/\sqrt S=A^{.0025+o(1)}$。所以能放大到整格这件事本身还没有消除缺口。

## 4. 复验

[脚本](check_534.py) 复算 3,927 个代表，其中 1,764 个有 $(g,A)>1$，并查 8 个指数端点。[ShortDirectionAtTheFirstBox.lean](ShortDirectionAtTheFirstBox.lean) 的 7 条局部定理核查行列式恒等式、(1) 和 (5) 的代数归一化。运行 `python -B -X utf8 collab/codex/check_534.py`。第一次方差和 (2) 的解析估计没有形式化，(2) 仍待证。
