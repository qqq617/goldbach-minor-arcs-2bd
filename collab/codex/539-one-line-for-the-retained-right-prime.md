# 给第二枚右素数保留一条直线

## 1. 只用实际的行

沿 [534](534-the-unique-short-direction-in-the-first-box.md) 的第一盒 $56$ 余项，$N,P,S$ 为第三左素数、公共模数和右内素数的尺度。$F=N/P,\ C=NS,\ V=S/H$，$N^2 S V\asymp_{\log} A F$。取 $d\asymp N,\ r\asymp S$ 为不整除 $A$ 的素数，$n$ 为整数，
$$
 Y=(d,n),\qquad (d,n)=1,\quad |n|\le K N V ,
$$
其中 $K$ 是 534 的固定对数幂。取满足下式的全部标号 $\gamma=(d,n,r,l)$，记作 $\mathcal G$，
$$
     l\asymp P,\qquad l r n\equiv-A\bmod d,\qquad
     b=(A+l r n)/d,\qquad J_\gamma=(l r,b).
$$
允许 $(l,A)>1$，因 [417 第 2 节](417-a-marked-prime-in-any-short-product.md) 在非负平方中已经放大了 $l$。可将 $r$ 与下文右内素数 $s$ 取在两种不交颜色中。原来两枚素数不同，先作独立二色，再用四倍期望恢复，不损精度。

写 $Q=P S=C/F$。从 $S>N>P$ 各有固定幂余量，得到
$$
     |b|\ll_{\log} Q V,\qquad
     \Gamma_*:=N P S V\asymp_{\log} A,\qquad
     \#\mathcal G\lesssim\Gamma_*,\qquad
                   \Gamma_* F S^2=N^2 V S^3.                       \tag{1}
$$
事实上固定 $d,n,r$ 后 $l$ 只有一个可能的剩余类，区间上端小于 $d$。按 $d,l,r$ 先求和时，$n$ 落在模 $d$ 的一类，至多 $O_{\log}(V)$ 种，得 (1)。固定 $Y$ 时每个 $l$ 对应 $r$ 在模 $d$ 的一类，故有 $\lesssim P S/N=S/F$ 条线。

反过来，给定 $J_\gamma$，由 $l r$ 选 $r$ 只有除数级多种。因 $d b-l r n=A$，有 $(b,r)=1$ 且 $d\equiv A\bar b\bmod r$，于是 $0<d<r$ 唯一确定 $d$，再得到 $n$。还知道
$$
                        (b,l r)=(A,l),                              \tag{2}
$$
因为 $(d,l r)=1$。这里用到 $\sigma-z\ge.00984$，在 $S$ 比 $N$ 短的格上没有此唯一性。

## 2. 新的格基及其反演

定义
$$
 B_\gamma(m,g)=m r Y+g J_\gamma=(r u,X),\qquad
             u=m d+g l,\quad X=m r n+g b .
$$
基的行列式是 $A r$。这个格正是 $\Lambda_Y\cap\{(c,X):r\mid c\}$。包含关系直接，反向对任意 $r\mid c$ 且 $d X-c n=A g$ 的点用
$$
 \boxed{\qquad g=(d X-c n)/A,\qquad m=(u b-l X)/A,\quad u=c/r.\qquad} \tag{3}
$$
其中 $u b-l X$ 乘 $d$ 后等于 $A(u-g l)$，由 $(d,A)=1$ 得 $m$ 为整数。代回可得两个原坐标。改变代表 $X\mapsto X+i c$ 时 $n\mapsto n+i d,\ b\mapsto b+i l r$，坐标 $m,g$ 均不变。

在 534 式 (4) 的原样本上，$u=d+l g$，即 $m=1$。相反，以 $m=1$ 取 $g>0$ 时保留了 $r\mid c$ 和 $g\mid u-d$，也有 $(X-r n)/g=b$。所以可以放掉 $u$ 的素性而仍留一条整直线。这里 $0<g\le K_0 F$，$K_0$ 是充分大的固定常数，因 $u,d$ 及 $l$ 已在各自倍区间内。

## 3. 目标

用 534 的 $z_s$ 与 $Z$。下式足以消去第一盒，$\epsilon>0$ 固定，
$$
    \boxed{\displaystyle
    \sum_{\gamma\in\mathcal G}\sum_{1\le g\le K_0 F}
             |Z(B_\gamma(1,g))|^2
                  \lesssim \Gamma_* F S^2 A^{-\epsilon}.}          \tag{4}
$$
确实在 534 第 3 节换代表后保留 $(d,n,r,l,g)$，再把非负平方放宽到左边。$u$ 已由差式确定，原样本重数至多除数级。式 (1) 给回所需分母。这回每格只用 $O(F)$ 个点，标号数也计入了 $l$ 存在的必要条件。

从实际点走到 (4) 没有放成整个 $\Lambda_Y$。后者体积为 $O_{\log}(S F)$，再乘 $Y$ 的个数，与此处相比多出一个 $F$。下面继续考虑如何在保留这个区别时变换 (4)。

[程序](check_539.py) 查 7,026 条线及 210,780 个两坐标位置，4,582 条线有 $(l,A)>1$。[OneLineForTheRetainedRightPrime.lean](OneLineForTheRetainedRightPrime.lean) 有 8 条局部定理。运行 `python -B -X utf8 collab/codex/check_539.py`。式 (4) 是待证的二次矩界。
