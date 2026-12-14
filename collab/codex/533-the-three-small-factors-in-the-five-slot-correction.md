# 五槽修正中同时使用三个短因子

## 1. 有效的除数区间

取 [532 式 (4)](532-three-independent-right-cutoffs-in-the-first-box.md) 的第一盒及右整数标签
$$
 D=d_0 D',\quad V=v_0 V',\quad e=j i,\qquad
        (d,v,a,r,c)=\log_A(D,V,d_0,v_0,j)
$$
的代表指数，保留 532 式 (6)，$\epsilon=.00001$。在 $I_5$ 中写 $u,w$ 为 $T_1,T_2$ 的代表指数，$u+w=t$。设
$$
 M=\max\{1-5y/2-d+a-\epsilon,\quad x+t+d+r-\pi-\epsilon\}.
$$
在 $I_4$ 中 532 的前两条条件为 $x>M$。在 $I_5$ 中可以同时要求
$$
           \boxed{\quad x>M,\qquad M<u<t-M,\qquad
                               y+v+a+c<q+\epsilon .\quad}           \tag{1}
$$
仍为选取整格，槽次序和所有整数端点不变。特别地，
$$
 \boxed{\begin{gathered}
   .1498775<u,w<.1501225,\qquad
   t-2M\le 5y/2+\pi-1-x-a-r+2\epsilon,\\
   2(x-m)+a+r<x+5y/2+\pi-t-1+2\epsilon\le.000245,\\
   x-m+a+r+c<q-y-t+2\epsilon\le.00262,\qquad m=\min(x,u,w).
 \end{gathered}}                                                     \tag{2}
$$
原先 [448 式 (1)](448-integer-rectangles-on-both-sides-of-the-two-boxes.md) 只给 $u,w$ 落在 $[.1484,.15165]$ 至 $o(1)$。本篇尤其把左侧偏离与右侧两个截断除数放在同一个不等式中。对每个固定 $J>0$，写 $I_4^\circ$ 为 532 第 3 节保留的四槽和，$I_5^\circ$ 为按 (1) 保留的五槽和，则逐个充分大偶数 $A$ 的书面规约为
$$
                 \boxed{\quad
      \mathcal T=I_4^\circ-\tfrac12 I_5^\circ+O_J(A L^{-J}).\quad}  \tag{3}
$$

## 2. 先在真素数上改变短积

沿 532 第 4 节的次序。在 $T$ 的双素数修正里，$T_1,T_2$ 都超过 $A^{.1484}$，在原左粗糙阈值 $A^{.1336}$ 上每个槽只能是一枚素数。$X$ 也是一枚素数。$Z$ 若暂拆成两枚，也只进下面的补积。先按 532 式 (5) 换成 $\mathcal R_{56}$ 的整数列，$a+r+c\le.003$ 至 $o(1)$。此时不改变 $X,T_1,T_2$ 的实际位置，按代表选出其中最小的一枚 $P_*$，并记另外两枚的积为 $W$。并列时选下标在前者。现在
$$
       .1484\le m\le x\le.15005,\qquad
               .29995\le x+t-m\le.30170 .
$$
原来 $T_1T_2$ 上的比较及左槽对数在独立物理格内按原位置处理。若比较跨越新短积和补积，先沿 448 的整格约定处理穿界，格内只需对单素数区间作分部求和。

重复 532 的第一种移动，改取 $U=P_*Y$，标记仍为 $Y$，$l=d_0 V e$，内列 $D'$。这次
$$
       .04005\le f=m+y+d-a-q\le.048,\qquad .16495\le h\le.173 .
$$
对 [470 式 (1)](470-the-refined-dilation-window-for-four-prime-cells.md) 和 [471 式 (1)](471-two-restricted-projections-for-a-long-right-column.md) 仍取 $\alpha=.018$。确实 $2\alpha<.04005,\ q+f+\alpha\le.6285$，且 $4\alpha,7y/25+\alpha<.091<.16495$。用到 $f,h$ 上端的各式已在 531 第 3 节检查。唯一取决于选格的严格条件为
$$
                    q+f+3y/2=m+5y/2+d-a<1 .
$$
所以只保留 $1-m-5y/2-\epsilon<d-a$。

第二种移动取 $U=W,\ l=V',\ s_0=Dv_0,\ r_0=e$。这里 $W$ 是两枚指数至少 $.1484$ 的左素数之积。按 532 的小公因子分配用 [307 式 (3)](307-triples-through-17-over-32.md)。有 $\beta=x+t-m+\eta\le.36420,\ \sigma=d+r\le.2033$，因此
$$
 \begin{gathered}
       x+t-m+q\le.8642,\quad 2\beta+\sigma\le.9317,\quad
       2\beta+q+2\sigma\le1.6975,\\
       \beta+q+4\sigma+7/96+4(.25-\sigma)/3<1.88 .
 \end{gathered}
$$
$f_*=\beta+\sigma-q=x+t-m+d+r-\pi$。故只保留 $d+r<\pi-(x+t-m)+\epsilon$。第三种移动仍用 $U=Y$，没有变化。

新增的两条剩余条件等价于 $M<m$，也就是 $x>M,\ u>M,\ w>M$。由 $u+w=t$ 得 (1)。在改变左粗糙阈值和恢复自由整数前先应用这些估计。新选列只用于估去整格，在留下的格上仍有 $T_1,T_2$ 的两个原位置。按 532 第 4 节做完左槽替换，得 (3)。合回有序修正时，原相等素数部分仍按 448 的平方因子界处理，保留 $-1/2$，不因有三种选择再乘或除以 3。

## 3. 长度和实际端点

$2M$ 至少为定义中的两项之和，所以有 (2) 首行的宽度界。同时
$$
  2m>1+x+t-5y/2-\pi+a+r-2\epsilon .
$$
代入 $x\ge.14995,\ t\ge.29995,\ y\le.26005,\ \pi\le.5$ 得 $m>.1498775$。求另一端时先用
$2(t-m)<t-1-x+5y/2+\pi-a-r+2\epsilon$，
再代入 $t\le.30005$，得到 $t-m<.1501225$。将下界重排给 (2) 第二行。用 $x+t-m+d+r<\pi+\epsilon$ 和 (1) 末式相加即得第三行。

在第一盒正中心 $a=r=c=0,\ d=.2$，有 $M=.14999$。因而两个 $T$ 槽均须在 $(.14999,.15001)$ 内。若 $a+r\ge.00002$，该中心的五槽也不再有容许的拆法。这里取的是代表值，实际整数仍按原格计。中心 $u=w=.15$ 本身尚不能删去。

[程序](check_533.py) 核对 256 个移动端点、19,440 个有序位置和 12,800 个含对角的除数配对。其中 2,283 个位置通过了 $x>M$，被另一次选列删除。[TheThreeSmallFactorsTogether.lean](TheThreeSmallFactorsTogether.lean) 的 8 条定理检查最小值、宽度、两侧端点及尺度。运行 `python -B -X utf8 collab/codex/check_533.py`。解析输入和 (3) 未形式化。
