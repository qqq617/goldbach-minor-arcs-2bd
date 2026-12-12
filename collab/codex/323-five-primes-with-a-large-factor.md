# 五枚左素数中有一枚较大的情形

## 1. 目标

采用 [322 第 1 节](322-the-four-prime-intervals.md) 的 $A,I_A,L,U,b,e,\pi,\eta,q,D_{be}(n)$，$q\in(.529,9/16]$。以下左列为五枚各自独立区间上的素数，均 $>\lfloor A^{.1336}\rfloor$，均不整除 $A$，乘积 $n\in I_A$。可用对数权及乘积比较，先如 308、322 作端带、重复和穿格处理。每一保留格有 $n,A-n\ge A/L^{C_0}$，已分离排序、各槽对数及原窗口。以一组实际左标签为代表，**本篇左指数按代表点的 $\log n$ 归一化**，所以五个指数的和恰为 1。换回 $\log A$ 仅有 $o(1)$ 扰动。右指数仍按 $\log A$。条件用于逐格选方法，格内允许一致的 $o(1)$ 扰动。

记五枚左素数为 $P_x,P_y,P_z,P_p,P_v$，下标是其指数。取 $\lambda_e$ 满足 $|\lambda_e|\le L^C\tau(e)^C$，仅依赖 $e$。用 [319 第 3 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的截断将有界权估计延伸至该包络，先按所需精度固定截断，再选各方差的精度。在所引书面估计下，对任意固定 $J$，若
$$
       x\le y\le z,\qquad v\ge.2774,\qquad x+p+v\le q+.00021,         \tag{1}
$$
则每个充分大偶数上有
$$
 \boxed{\displaystyle
   \sum_{\text{格内标签}}(\log b)\lambda_e D_{be}(n)\ll_J A L^{-J}.}  \tag{2}
$$
这里 $b$ 仍是真素数，保留 $(be,A)=1$。右侧物理格可先按 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 支付截断端点的穿格费用。

**推论。** 若五枚中至少两枚的指数 $\ge.2774$，也有 (2)，**不要求** (1) 的三枚和上界。将指数改记为 $a\le b_1\le c\le d\le e_1$，$d\ge.2774$。若 $a+b_1+d$ 或 $a+b_1+e_1$ 至多 $q+.00021$，用其中一组作 $x,p,v$，余下按升序作 $y,z$。否则
$$
      q+.0002\le a+b_1+d\le.589,\qquad b_1\le.178,\quad
                 a+d+q\le.9998
$$
由 $a+c+d\ge a+b_1+d$ 及 $b_1+c+e_1>q+.00021$ 得到。用 [310 式 (2)](310-seven-primes-and-the-two-six-prime-ranges.md) 取 $b_1$ 为内列。这里及以下 310 对三枚的方差只需补积带固定除数幂及对数幂的包络。

## 2. 两个整模估计的余量

取 [317](317-the-paired-column.md) 和 [318](318-removing-the-upper-six-prime-range.md) 中满足全部所需严格余量的固定 $\kappa>0$。再固定
$$
                 0<\delta\le\min(10^{-6},\kappa/32).
$$
在 310 式 (2) 可以用下列参数，$N$ 为三枚左素数乘积尺度，$\nu=\log_A N$，$\sigma$ 为其中任意一枚的指数，$l=be$。
$$
     q+\delta\le\nu\le.6001,\quad .1336\le\sigma\le.205,\qquad
                       \nu-\sigma+q\le1-\delta .                      \tag{3}
$$
确实，按 [309 第 2 节](309-six-slots-through-1099-over-2000.md) 取 $f=\nu-q,\ h=\nu+q-1,\ r_0=(2\nu-\sigma-1)_++\delta/4$，有
$$
 f-r_0\ge3\delta/4,\quad h-\sigma\le-\delta,\quad
 f\le.0711,\quad \sigma+r_0\le.2051,\quad f+r_0\le\nu-\sigma-.19,\quad
 f-r_0+h/2-\sigma\le-.029 .
$$
代入该文两个谱指数分别至多 $-.0016,-.042$。混合项 $1.5\nu-1\le-.09985$，补全零频 $2h-\nu\le-.2749$。在 278 的辅助模数和截断处用远小于 $\delta$ 的固定正幂，故 (3) 可用。前面各篇的实际数字 $.0002$ 无须固定。

另可在有三枚 $P_z,P_x,P_t$ 可用时，将 $P_z$ 作 $d$，后两枚之积作 318 的 $s$，$\sigma=x+t,\ \nu=z+\sigma$。只要 317 式 (1) 成立，$z\ge.2672,\ \nu\le.5992,\ f\ge.0084$，就可以将 318 式 (3) 换为
$$
                        \nu+1.5\sigma-1\le\delta.                    \tag{4}
$$
其余左列在该证明中只使用补积的平方包络。第一轮混合项、第二轮的零频、共一枚素数和相同乘积的上界用同一计算。最后两种公因子情形在 318 第 5 节还有大于 $.01$ 的指数余量，允许另损 $\delta$。互素部分由 318 式 (7) 给 $\delta-\kappa/2<0$。这样可以包括 (4) 左侧恰为零的情形。

## 3. 应用到 (1)

由 (1) 及每枚的下界，
$$
 \begin{gathered}
 q\ge .54439,\quad x,p\le .15171,\quad y+z\ge.43729,\quad p+v\le.42911,\\
                        .57089\le p+y+z\le.589 .
 \end{gathered}
$$
先按 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md) 处理短素数 $P_x$，余下可设 $2q+6x+7/96\ge2-.0003$。

**第一组三枚。** 取 $\nu=p+y+z$。若 $y\ge.205$，取内列指数 $z$。有
$$
 \begin{gathered}
  .21864\le z\le .2504,\quad f=\nu-q\le.04461,\quad
       .13339\le h=\nu+q-1\le.1515,\quad 2f+h-z\le-.005,\\
 \nu+1.5z-1\le-.024,\quad \nu+.5z-.75+f/4\le-.024,\qquad
 \nu+.5z-1+7/64+f+h/2\le-.05.
 \end{gathered}
$$
对角一式用 $z\ge(\nu-p)/2$，得到 $3\nu-q-1-z\le1.50021-3.5(x+v)-p/2$。用 [319 第 2 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的三枚版本，$l=be$，剩余右除数为 1，$10z<27h$，所以 (3) 以外的这个情形也有任意对数精度。这里和第 4 节最后一段一样，差商比任一左素因子小固定幂，混合项 $1.5\nu-1<-.1$，补全零频 $2h-q<-.2$。

若 $y\le.205$ 且 $p+z+q\le1-\delta$，取内列 $P_y$，用 (3)。否则只须考虑 $p+z+q\ge1-\delta$。于是
$$
             x+y+v\le q+\delta,\qquad y\le.151501.
$$
若 $p+y+v\ge q+\delta$，换为 $p,y,v$，仍取 $P_y$ 为内列。因 $p+y+v\le.580611,\ p+v+q\le.99161$，再用 (3)。

## 4. 在一枚和两枚之间选择

余下令 $t=\min(y,p),\ c=\max(y,p),\ \sigma=x+t$。因 $x\le y$，前面留下的两条不等式合起来给
$$
         c\ge\max(x,t),\qquad c+\max(x,t)+v\le q+\delta .            \tag{5}
$$
由 $q\ge2x+v-\delta$ 和短素数下界得 $q\ge.55179$。

* 若 $v+\delta>\sigma$，则 $\sigma\le.28135$，因为 $\sigma+v\le q+\delta$。又有 $1.5\sigma\le c+v+\delta$。用 $\nu=x+t+z=1-c-v$。此时
$$
 \nu\le.589,\quad .0085\le f\le.034,\quad
 .13359\le h\le.1515,\quad h-f\ge.1035,\qquad
               \sigma-h\le\min(x,t)+.00001 .
$$
其中 $f$ 的上界用 $c\ge x$ 和短素数下界，$\sigma-h$ 一式用 (5)。$z=\nu-\sigma\ge.55179+.0085-.28135>.2672$，故用 (4)。
* 若 $v+\delta\le\sigma$，有 $1.5v-(x+t+c)\le-\delta$。取 $\nu=z+v=1-x-t-c$，内列为单枚 $P_v$。由 $x+t+c\le1.5(q+\delta-v)$ 得
$$
 \begin{gathered}
 .5723\le\nu\le.5992,\quad .0098\le f\le.04741,\quad
                    .124\le h\le.1617,\quad 2f+h-v\le-.0315,\\
        7/64+f+h/2-v\le-.039,\quad 10v\le27h,\quad .25+f/4\le v.
 \end{gathered}
$$
按 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md) 及 303 第 3 节的推导，两个附加正部都为零。不同素数的费用指数是 $\nu+1.5v-1\le-\delta$。同素数另有上面的 $.039$ 余量。因此 (2) 得证。

## 5. 复核

运行 `python -B -X utf8 collab/codex/check_323.py`。[程序](check_323.py) 按百万分之一为单位检验 80,000 组尺度，有 728 组使用两枚作内列，16 组使用最后一段。另在装有 `z3-solver` 的 Python 下加 `--smt`，在有理系数实线性算术中检查 (1) 及 $0<\delta\le10^{-6}$ 下所有分支的并集，未覆盖集合为空。[SplitPair.lean](SplitPair.lean) 的 9 条局部引理在锁定 Lean 4.36.0 和 Mathlib 下独立复编，无警告，公理均限于三项标准公理的子集。所有检查都只验证参数及逻辑覆盖，(2) 的无穷估计仍依赖书面论证。
