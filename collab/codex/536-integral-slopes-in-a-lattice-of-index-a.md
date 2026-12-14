# 格内本原方向中的整数斜率

## 1. 同时去掉两端的容斥修正

沿用 [534](534-the-unique-short-direction-in-the-first-box.md) 的全部格及尺度。以下以 $P_0(r)$ 记 [520](520-a-fourier-sign-with-positive-ray-sums.md) 的正射线和，以免同公共模数尺度 $P$ 混淆。用 [535](535-the-index-in-the-fourier-sign.md) 的格内本原星号。设
$$
     D=\frac{A S^2}{CV},\qquad D_{st}=\frac{A st}{CV},\qquad
                   R_T(c,X)=\frac{\sqrt{c^2+(X/V)^2}}T.
$$
对每个 $Y=(d,n)$ 及 534 的共同帽，给出
$$
 \boxed{\displaystyle
 \left|\sum_{s\ne t}\sum_{B\in\Lambda_Y}^*
 z_s(B)\overline{z_t(B)}
 \left(P_0(R_C(B))+\frac C{D_{st}}P_0(R_{D_{st}}(B))\right)\right|
                         \lesssim S^2+F S H^2 .}                   \tag{1}
$$
此处完全保留 $D_{st}$ 的变化。右边至多 $A^{.63349+o(1)}$ 乘任意小幂，离 $S^3$ 有固定幂余量。

按 535 式 (1) 只需支付 $P_{st}-P_0$，用 520 式 (2) 和 $s,t\asymp S$，充分估计下面两个量之和，
$$
 Z_T=\frac CT\sum_{B\in\Lambda_Y}^{*}
            (1+S R_T(B))^{-12}\left(\sum_s|z_s(B)|\right)^2,
                    \qquad T=C,D.                                  \tag{2}
$$
不能用整数平面的本原性推断 $X=bc$ 蕴含 $c=1$。

## 2. 两种计数

放长到 $1\le c\le R,\ |X|\le R V$，其中 $R=2^j T/S,\ j\ge0$，给相应区域权 $O(2^{-12j})$，可重叠。此时 $R\ge N$，允许固定倍数。对 $B\in\Lambda_Y$ 写 $dX-cn=A g$，于是 $|g|\ll_{\log} N R V/A$。若 $g=0$，格内本原性只许 $B=Y$。非零 $g$ 的个数为 $O_{\log}(N R V/A)$，且每个 $g$ 至多有 $1+R/d$ 种 $c$。故
$$
        \#\{B\text{ 格内本原}\}\ll_{\log} 1+R^2 V/A .               \tag{3}
$$

另数 $X=b c,\ |b|\le 2^i V,\ i\ge0$，$b$ 为整数。因为 $(d,n)=1,\ d>1$，所以 $db-n\ne0$。格与射线的交要求 $A\mid c(db-n)$。沿射线只有第一个正倍数是格内本原，恰为
$$
      c=\frac A{(A,db-n)},\qquad
                       A\ll_{\log} 2^i R N V.                       \tag{4}
$$
给定 $w=(A,db-n)\mid A,\ w\ge A/R$，$d$ 与 $w$ 互素，故 $b$ 落在模 $w$ 一类。合计这样的点数
$$
                 \lesssim 1+2^i V R/A .                            \tag{5}
$$
不需要 $w$ 平方自由，也不在所有方向上删掉 $c$ 与 $A$ 有公因子的点。

## 3. 从频率变回整除

如 [521 第 2 节](521-the-fourth-moment-on-primitive-directions.md)，补入 $j'=0$ 并在 $j'$ 上作 Poisson。任取足够大的固定 $K_1$，
$$
       |z_s(c,X)|\ll_{\log} 1+
       H\sum_{b\in\mathbb Z,\ s\mid X-bc}
                              (1+|b|/V)^{-K_1}.
$$
非零 $X-bc$ 的素数除数按 $\log(2+|X-bc|)/\log S$ 计。对 $b$ 合计并用 $HV=S$，连同常数项得到 $\ll_{\log}(1+j)S$。剩下的零值部分只在 (4) 出现，按 $\ll_{\log} S H(1+|b|/V)^{-K_1}$ 计。两部分各自平方再相加，多付常数。

用 (3)，非零部分对 (2) 的费用至多
$$
      \lesssim \frac CT S^2\left(1+\frac{T^2 V}{S^2 A}\right)
                 \lesssim S^2 .
$$
最后用了 $C^2 V/A\asymp_{\log} S F,\ CDV/A=S^2$。对零值部分按 (5) 分 $i,j$，取 $K_1\ge 6$。因 $V T/(S A)\ll_{\log}1/N$，对 $T=D$ 直接合计，只付
$$
                        \lesssim(C/D)S^2 H^2\lesssim F S H^2 .
$$
对 $T=C$，(4) 进一步要求 $2^{i+j}\gg_{\log} A/(N^2 V)\asymp_{\log} S/F$。从 $2^{-12(i+j)}$ 中取出 $2^{-2(i+j)}$，余下仍绝对可和，费用 $\lesssim S^2 H^2(F/S)^2$。合计即为 (1)。从 534 式 (1) 代入，$2\sigma\le.60037,\ f+\sigma+2h\le.63349,\ 2h+2f\le.36114$，而 $3\sigma\ge.89967$。

## 4. 局部复验

[脚本](check_536.py) 检查 44,415 条整数斜率，其中 44,095 条的首个格点在整数平面不本原。另查 8 组端点。[IntegralSlopesInAnIndexLattice.lean](IntegralSlopesInAnIndexLattice.lean) 核对 7 条局部恒等式和界。运行 `python -B -X utf8 collab/codex/check_536.py`。对偶交叉项仍须另估，(1) 只处理两端的修正。
