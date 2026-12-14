# 第一盒只需长尺度上的一个单侧下界

## 1. 每个短方向的反射式

取 [534](534-the-unique-short-direction-in-the-first-box.md) 的 $56$ 格、$\Lambda_Y$ 及右内素数，沿用 [536](536-integral-slopes-in-a-lattice-of-index-a.md)、[537](537-the-diagonal-at-both-lattice-scales.md) 的星号、正权 $P_0$、常数 $\kappa$ 和 $H_s$。$V=S/H,\ C=NS,\ F=N/P$，$P$ 为 $De$ 的尺度。设
$$
 \begin{aligned}
  W_Y &= \sum_{B\in\Lambda_Y}^*P_0(R_C(B))\,|Z(B)|^2,\qquad
                 D_{st}=Ast/(CV),\\
  K_Y &= \sum_{B\in\Lambda_Y}^*\sum_{s,t}
       \frac C{D_{st}} P_0(R_{D_{st}}(B))
                        z_s(B)\overline{z_t(B)},\\
  M_0 &= \kappa\sum_s s^2\,\frac{s}{s+1} H_s .
 \end{aligned}
$$
$K_Y$ 是实数，因 $D_{st}=D_{ts}$，未要求它非负。$M_0$ 与 $Y$ 无关，至多 $\lesssim S^3 H$，允许稀疏素数表或零帽。由 536 式 (1) 和 537 式 (1)，
$$
  \boxed{\displaystyle
    W_Y+K_Y=M_0+O_\epsilon(A^\epsilon F S^2 H),\qquad
             K_Y\le M_0+O_\epsilon(A^\epsilon F S^2 H).}            \tag{1}
$$
确实，$s\ne t$ 的两份和已在 536 相消至 $O_\epsilon(A^\epsilon(S^2+F S H^2))$，$H<S$。原尺度对角含 $C^2V/A\asymp_{\log} S F$，属允许误差，长尺度对角主项正是 $M_0$。第二条只用 $W_Y\ge0$。特别地，这一步不把 $K_Y$ 当作共同正权下的平方。

记 $Y_*=N^2 V$，故 534 的短方向数 $\lesssim Y_*$，求和保持 $d$ 为原范围的素数。以下**单侧条件**足以给 531 的整个第一盒 $O_J(A L^{-J})$，$J$ 任取，
$$
  \boxed{\displaystyle
       \sum_Y (M_0-K_Y)\ \lesssim\ Y_* S^3 A^{-\epsilon_0}
                  \qquad(\epsilon_0>0\text{ 固定}).}               \tag{2}
$$
这是对每套共同帽提出的条件，左侧不取绝对值。理由是 $F H/S\le A^{-.11932+o(1)}$，且在 534 的 $\mathcal B_Y$ 上 $P_0(R_C)$ 至少为一个固定负对数幂。由 (1) 得 534 式 (2) 后，按其充分性及 [531 式 (2)](531-only-one-right-pair-in-the-first-box.md) 即可。这里未证 (2)。

## 2. 已能给出的双侧精度

不加 (2) 可证
$$
     \boxed{\displaystyle
       \sum_Y |M_0-K_Y|
         \ \lesssim\ Y_* S^3 H \sqrt{F/S}.}                        \tag{3}
$$
须处理格内本原但在整数平面不本原的点。由 (1) 只要界 $\sum W_Y$，误差 $F/S<\sqrt{F/S}$。写 $B=k B',\ k=(c,X),\ B'=(c',X')$ 在整数平面本原。因格基的伴随矩阵把 $B$ 送到 $A$ 乘一对互素坐标，所以 $k\mid A$。

**小的 $k$。** 对每个 $k\le A^{.05}$，若 $B$ 在 $Y=(d,n),Y'=(e,y)$ 两格内，则
$$
    d X'-c'n\equiv e X'-c'y\equiv0\bmod A/k .
$$
于是 $A/k$ 整除 $c'(dy-en)$ 和 $X'(dy-en)$，由 $(c',X')=1$ 整除 $dy-en$。而 $k N^2 V/A\lesssim A^{.05}F/S\le A^{-.222055+o(1)}$，故 $Y=Y'$。$k$ 与 $s$ 互素，所以 $z_s(B)=z_s(B')$。此处不需要 $(c,A)=1$。应用 [521 式 (1)](521-the-fourth-moment-on-primitive-directions.md) 并把 $C$ 换成 $C/k$，
$$
   \sum_Y\sum_{B\in\Lambda_Y,\ (c,X)=k}^*P_0(R_C(B))|Z(B)|^4
       \lesssim ((C/k)^2 V+ S^4)(S H)^2
       \lesssim C^2 V(S H)^2 .                                    \tag{4}
$$
确实 $SH\le C/k\le S^2$ 由 $z-.05>h,\ z<\sigma$，而 $C^2 V/(k^2 S^4)$ 的指数至少 $1+f-.1-3\sigma\ge.026785$。按 536 式 (3) 及 $P_0$ 的尾，每格总权 $\lesssim S F$。合计 $k\mid A$ 再用 Cauchy，所得为
$$
        \lesssim (Y_* S F\ C^2 V(S H)^2)^{1/2}
                =Y_* S^3 H \sqrt{F/S}.
$$

**大的 $k$。** 在 $c\le 2^j C,\ |X|\le 2^j CV,\ j\ge0$ 上按 $O(2^{-12j})$ 付权。由 $dX'-c'n=(A/k)g$，$|g|\ll_{\log}2^j F$，每个 $g$ 的 $c'$ 落在模 $d$ 一类，因为 $n$ 是单位。故每格每个 $k$ 的点数 $\lesssim 2^j F(1+2^j S/k)$。对 $X-b c\ne0$ 的项和补零常数用 536 第 3 节，合计 $k\mid A,\ k>A^{.05}$ 的贡献
$$
            \lesssim Y_* F(1+S A^{-.05})S^2
                    \lesssim Y_* S^3 A^{-.022165}.
$$

还要估计 $X=b c$ 的零值项。此时 $c=A/w,\ w=(A,db-n)\mid A$，故 $w\ge A/(2^j C)$。固定 $d,b,w$ 后 $n$ 由模 $w$ 的一类给出，有 $\ll_{\log}1+2^j N V C/A\ll_{\log}2^j F$ 种。按 536 的点态界在 $b$ 上带衰减求和，相当于 $O(V)$ 个选择。即使不要求 $k$ 大，这部分合计
$$
      \lesssim N V F(S H)^2 = Y_* S^3\frac{F H^2}{NS}
                  \lesssim Y_* S^3 A^{-.246535} .
$$
以上各项均够 (3)，因为 $h+(f-\sigma)/2>0$。这里用全体 $Y$ 平均才把有限的整数斜率付掉。

## 3. 中心的距离

取 $z=.29,\ \sigma=.30,\ q=.5625$。以 $Y_* S^3 H$ 为共同尺度，(1) 中的逐格上侧误差对应 $F/S=A^{-.2725+o(1)}$，(3) 给双侧误差 $A^{-.13625+o(1)}$，(2) 要求下侧误差为 $A^{-.1525-\epsilon_0+o(1)}$。后两者相差 $.01625$ 再加任意固定小余量。这里的相对尺度采用满表预算，即使 $M_0=0$ 也不作除法。

直接在 534 式 (4) 的实际点上估计时，原平方比值只多 $.0025$，两者相差 $f/2=.01375$，恰来自放大到全格的点数。故 (3) 没有改进原样本的幂指数。(1) 把任务分出一个具体的方向，若有助于保留 534 式 (4) 的信息，也可只对原点集另行估计。

[程序](check_538.py) 用单项高斯多项式的射线和复核 114,258 个带权有序对，保留两端对角与两端容斥修正，最大截断残差小于 $9\cdot10^{-13}$，另核 16 组端点。[AOneSidedDeficitOnTheLongScale.lean](AOneSidedDeficitOnTheLongScale.lean) 的 8 条局部结论已通过。534–538 合计 37 条局部 Lean 定理。运行 `python -B -X utf8 collab/codex/check_538.py`。解析界为书面推导，(2) 仍为待证输入。
