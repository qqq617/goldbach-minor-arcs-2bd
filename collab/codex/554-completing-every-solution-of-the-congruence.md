# 把逆元的位置放宽到同余的全部解

## 1. 回到第一盒的另一个标记

取 [534 第 1、2 节](534-the-unique-short-direction-in-the-first-box.md) 的 $U=Z$，$l$ 是编号 5 与 $e$ 的乘积，右内素数在编号 6 上。沿用
$$
     N,\ S,\ P,\ C=NS,\ F=N/P,\ H,\ V=S/H,\quad
     z,\sigma,q,\ f=z+\sigma-q,\ h=z+\sigma+q-1 .
$$
以 $\lesssim$ 表示允许任意固定小幂。这里的两个字母 $D,Y$ 稍后作新用途。
取 $1\le G\ll F$，在 $g\asymp G$ 上原位置满足
$$
 u-d=l g,\quad u,d\asymp N,\quad r\asymp S,\quad c=u r,
     \qquad (A,cd)=(c,d)=1.
$$
$u,d,r$ 是素数，$g$ 小于其中任何一个。按 [534 第 3 节](534-the-unique-short-direction-in-the-first-box.md)，只需对如下绝对和取得固定幂节省
$$
 T(c,x)=\sum_{s\nmid c}\sum_{a\ne0}\psi_s(a/H)\mathrm e_c(a x\bar s),
 \qquad
 \mathcal R_G=\sum_{\rm 原位置}|T(c,A g\bar d)|,\qquad
                      \mathcal R_G\lesssim N^2 S^2 A^{-\epsilon}.
$$
内表 $s\asymp S$ 由不整除 $A$ 的素数组成。帽依 [515](515-a-fourth-moment-for-projective-prime-sums.md)，可损固定对数幂。每套帽在各位置通用，区间最大值可按 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 在平方和中用独立符号处理。原位置已放去部分限制，系数以除数界计。

原位置数 $\lesssim N^2 S G/F$，先数 $u,l,r,g$ 即可。给定 $c,A g\bar d\bmod c$，有 $c\mid g_1 d_2-g_2 d_1$，右边绝对值小于 $c$，故两个既约分数相等。再恢复 $r\mid c,u=c/r,l=(u-d)/g$，重数为除数级。由 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md) 和 Hölder
$$
       \left(\frac{\mathcal R_G}{N^2 S^2}\right)^2
                   \lesssim (G/F)^{3/2}H/\sqrt S .
$$
因 $2h-\sigma\le.005285$，$G\le F A^{-.002}$ 已足够。下面也容许这些小 $G$。

## 2. 加入公倍数

令
$$
      1\le K\le A^{.118},\quad D=K N,\quad Y=C/(K G),\qquad
                               D Y=C N/G .
$$
取 $w_1,w_2$ 是正半轴内紧支的光滑非负权，在所需固定倍区间上不小于 1。取 $f_0$ 为光滑非负偶函数，紧支且在零附近恒为零，在所需固定倍区间上也不小于 1。用 $\widehat f_0(\xi)=\int f_0(t)\mathrm e(-t\xi)\,dt$。置
$$
 W=\sum_{c,d'>0}w_1(c/C)w_2(d'/D)
   \sum_{g'\in\mathbb Z}f_0(Yg'/c)
   \sum_{\substack{x\bmod c\\d'x\equiv g'\bmod c}}
                       |T(c,A x)|^2 .
$$
则有
$$
 \boxed{\displaystyle
    \left(\frac{\mathcal R_G}{N^2 S^2}\right)^2
                \lesssim\frac{G W}{F K N^2 S^3}.}                 \tag{1}
$$
确实，对每个原位置、每个 $K\le m\le2K$，取 $d'=m d,g'=m g$。原来的 $x=g\bar d$ 仍是解，且 $Yg'/c\asymp1$。给定新位置后 $m\mid d'$，再从 $c$ 分出 $r$，故重数 $\lesssim1$。用一次 Cauchy 及上节的个数得 (1)。放大后 $d'$ 不必可逆，$c$ 可以和 $A$ 有公因子。

## 3. 同一个内素数

先在 $W$ 里去掉整个 $s=t$ 的部分。在 $Ax\not\equiv0\bmod c$ 时，每个单素数和 $\lesssim H$，其绝对值合计 $\lesssim S$。后一个界直接按 [548 第 3 节](548-sparse-sets-in-the-last-additive-frequency.md)，用 $0<X<c$ 代表 $Ax$，在 $a$ 上补零元并 Poisson，只会数 $s\mid X-b c\ne0$，$b$ 的有效长度是 $V$ 乘对数幂。故平方合计 $\lesssim S H$。同余解数至多 $(c,d')$，且固定 $c$ 时
$$
      \sum_{d'\asymp D}(c,d')\ll
        \sum_{\substack{b\mid c\\b\ll D}} b\lfloor O(D)/b\rfloor
                        \lesssim D .
$$
因此 (1) 的费用至多
$$
       \lesssim \frac{G}{F K N^2 S^3}C D K G S H
                    =\frac{K G^2 H}{F S}\lesssim A^{-.00132}.
$$
若 $Ax\equiv0\bmod c$，则 $c\mid A g'$，且 $g'\ne0$。先定 $g'$，只有除数级的 $c$。即使用 $(S H)^2$ 界整个平方，费用也只有
$$
       \lesssim\frac{G}{F K N^2 S^3}D K G (S H)^2
                  =\frac{K G^2 H^2}{F C}\lesssim A^{-.138535}.
$$
实际只去掉同素数项，异素数项仍含所有 $x$，以便使用完整正交。

## 4. 余下的两个除数和

在 $s\ne t$ 上，置 $Q=st,\ k=a t-b s$，其中 $a,b$ 是两个非零频率。因 $|a|,|b|<\min(s,t)$，有 $k\ne0,\ (A k,Q)=1$。对非零整数定义
$$
 \begin{aligned}
  \mathscr C(n)&=\sum_{c\mid n}\frac c C w_1(c/C),\\
  \mathscr D(v)&=\sum_{d'\mid v}w_2(d'/D)\widehat f_0\left(\frac v{d'Y}\right).
 \end{aligned}
$$
除数均取正。一个新的充分条件为
$$
 \boxed{\displaystyle
 \left|\sum_{s\ne t}\sum_{a,b\ne0}
     \psi_s(a/H)\overline{\psi_t(b/H)}
       \sum_{v\ne0}\mathscr D(v)\mathscr C(Qv+A k)\right|
               \lesssim \frac{F N^2 S^3}{G^2} A^{-\epsilon}.}        \tag{2}
$$
这里没有对 $c$ 或 $d'$ 的素数筛权。证明从恒等式
$$
 \sum_{g'\equiv d'x\bmod c}f_0(Yg'/c)
     =\frac1Y\sum_{i\in\mathbb Z}\widehat f_0(i/Y)\mathrm e_c(i d'x)
$$
出发。原本 $(c,Q)=1$，故对 $x$ 正交产生 $c\,\mathbf1_{c\mid A k+d'i Q}$。这个整除式本身蕴含 $(c,Q)=1$，且被除数不为零。代入 (1) 后外因子是
$$
              \frac{G}{F K N^2 S^3}\frac C Y=\frac{G^2}{F N^2 S^3}.
$$
$i=0$ 时 $c\mid A k$，费用 $\lesssim G^2 D(SH)^2/(F N^2 S^3)=K G^2 H^2/(F C)$。余下按 $v=d'i$ 合并，正好得到 (2) 左边绝对值内的和。所有无限和可由快速衰减绝对收敛，$|v|>DY A^\delta$ 对任意固定 $\delta>0$ 均可忽略到任意负幂。

中心 $G=F,\ K=A^{.118}$ 时，$C,D,Y,DY$ 的指数依次为 $.59,.408,.4445,.8525$。$Qv+A k$ 的上端为 $1.4525+o(1)$，互补因子的上端为 $.8625+o(1)$。(2) 的临界指数同为 $1.4525$，逐项取绝对值的估计多 $.305$。该差值并非原问题的最小缺口。

## 5. 复验

[脚本](check_554.py) 对 $f_0(t)=t^2 e^{-\pi t^2}$ 的快速衰减版本复算 269,996 个同余解，比较去同素数后的两边，包括 $i=0$。实际证明用紧支权。[CompletingEverySolutionOfTheCongruence.lean](CompletingEverySolutionOfTheCongruence.lean) 的 9 条局部定理核查同余提升、正交后的代数和费用。运行 `python -B -X utf8 collab/codex/check_554.py`。(2) 的解析估计未证。
