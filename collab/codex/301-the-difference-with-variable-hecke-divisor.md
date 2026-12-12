# 保留变化的 Hecke 除数，同时处理极小差值

## 1. 目标和适用范围

保留 [287 第 1 节](287-the-spectral-bound-for-the-balanced-difference.md) 的 $\mathcal P,\mathcal K_{f,s,s'},q=ss',B=Af,J,K,K_0=C_0HS,D=K_0/K$ 和所有光滑假设，$\theta=7/64$。$A^{c_0}\le S,\ 1\le G\ll F\le S A^{-c_0}$，$f\sim G$、$s,s'\sim S$ 为不同素数（$f$ 只要求正整数），$f\mid s-s',\ (ss',A)=1$。改用
$$
                1\le H\le S A^{-c_0}.
$$
不再要求 $K_0^{2\theta}\lesssim H$。设
$$
 \mathfrak L=\left(1+\frac{\sqrt{AF}}{S^2}\right)^{1/2},\qquad
 \mathcal B_*^2=1+\min\left\{
    H^{2/3},\ S^{10/67}H^{-27/67}
                   \left(1+\frac{S^{1/4}}{H}\right)^{40/67}\right\}.
$$
则逐个二进块
$$
 \boxed{\displaystyle
       \sum_{\mathcal P}|\mathcal K_{f,s,s'}|
        \lesssim S^2\mathfrak L\sqrt S\, H (F/G)^\theta\mathcal B_* .} \tag{1}
$$
$\lesssim$ 允许任意预定的 $A^\epsilon$，所以也可合计 $1/2\le J\ll_{\log}S,\ 1/2\le K\le K_0$ 的所有块。新增书面输入为 [299](299-sixth-moment-including-weight-two.md) 和 [300](300-two-averages-and-the-inverse-twist.md)。以下推导中，(1) 第一种代价只用 299 的低位 Maaß 特例，即 [moments/010 式 (16)](moments/010-a-second-level-switch-without-subconvexity.md)。

## 2. 两个整数计数

按 287 式 (1) 记 $b_k$，两个 $h$ 都非零。给定 $k$，$h\bmod s$ 确定，再由方程确定 $h'$，重数 $O(1)$。改进 287 式 (3) 的合计版如下
$$
         \sum_{\mathcal P}\|b\|_2^2\lesssim S^2 H^2/D .                \tag{2}
$$
对不同的 $s,s'$，$f$ 按 $s-s'$ 的除数计。固定 $0<|h|,|h'|\ll H$，令 $d=(|h|,|h'|),\,M=\max(|h|,|h'|)$。非零 $k$ 满足 $d\mid k$，故只有 $O(K/d)$ 个。当 $d$ 过大时没有这样的整数。给定 $k$，直线
$hs'-h's=\pm k$ 上相邻整数解的一坐标相差 $M/d$，故框内至多 $O(1+S d/M)\ll S d/M$ 对。对 $h,h'$ 求 $1/M$ 至多 $O(H)$，得到 $O(S K H)$，如 (2)。允许删掉任意 $(s,s')$。这里保留 $k\ne0$ 才能对 $D>H$ 也省到 $1/D$。

再令 $v\mid B,\ Y=K/v$。若 $Y>S$，则 $vD\ll H$，且每个实际位置有
$$
                  \sum_n |b_{vn}|^2\lesssim H^2/(D v).               \tag{3}
$$
因为 $(v,s)=1$，固定 $h$ 后由 $h's\equiv h s'\pmod v$ 限制一类，$h'$ 的区间长 $O(K/S)$，有 $O(1+K/(Sv))\ll H/(Dv)$ 种。这里不需要把 $v$ 分成来自 $A$ 和 $f$ 的两部分。

## 3. 谱展开及短列

按 [Pascadi 第 3 节的引理 B、D、G、H 与命题 E](https://arxiv.org/html/2404.04239#S3) 和 287 第 2 节，在 $\infty,0$ 展开，截谱高至可任意小的固定幂。外部变换花
$\lesssim ((F/G)D S/J)^\theta$。用
$$
   R_g(Bk)=\sum_{v\mid(B,k)}\mu(v)\lambda_g(B/v)R_g(k/v).
$$
连续、全纯以及 Maaß 中 $(j,q)>1$ 的部分按 287 第 2 节处理，在合计所有位置时用 Cauchy 与 (2) 代替其式 (3)，费用均满足 (1)，因为 $D^{2\theta-1}\le1$。具体说，后者在每层花 $B^\theta\sqrt{J/S}\|b\|_2$，用 $B^\theta\lesssim\sqrt S\,\mathfrak L$，另两类花 $\sqrt J\|b\|_2$，均未计上述外部变换。其余 Maaß 项在 Cauchy 的第一平方和上同 287 式 (5)，有 $\lesssim S^2\mathfrak L^2$。第二平方和除去固定尺度，记
$$
 \mathcal E=\frac1{S^2JH^2}\sum_{\mathcal P}\sum_{v\mid B}\sum_g^{V_0}
 \left|\sum_{(j,q)=1}a_j\lambda_g(j)\sum_n b_{vn}R_g(n)\right|^2 .
$$
只需证
$$
                        D^{2\theta}\mathcal E\lesssim\mathcal B_*^2 . \tag{4}
$$
若 $Y\le S$，按 287 式 (7)，$JY/q\ll_{\log}1$。每个位置仅有 $\tau(B)$ 个 $v$，所以由 (2) 这部分 $\mathcal E\lesssim1/D$。

## 4. 长列的第一种处理

只看 $Y>S,\ v\asymp V$, 因而 $D V\ll H$。以下 $V$ 表示正除数尺度，谱高仍是 $V_0$。记对应的 $\mathcal E$ 为 $\mathcal E_V$。有
$$
           \mathcal E_V\lesssim \frac{H^{2/3}}{(D V)^{5/3}} .          \tag{5}
$$
对非零系数，$k=hs'-h's$ 与 $q$ 互素，因为 $0<|h|,|h'|\ll H$ 且 $H$ 比 $S$ 小固定幂。故 $R_g(n)=R_g(1)\lambda_g(n)$，这里 $n=k/v$。在测度 $|R_g(1)|^2/S^2$ 上对所有位置、$v\mid B$ 与 Maaß 谱用 Hölder，三份分别为归一化 $j$ 列的六阶、$n$ 列的二阶、$n$ 列的四阶，各取三分之一次幂。

* $j$ 列除以 $\sqrt J$。每个 $q$ 至多有 $A^{o(1)}$ 个**实际的**位置及除数。分离共同的 $W(j/J)$ 后，六阶矩 $\lesssim1$。详证如下。依本原层 $c\mid q$ 分组，每个本原表示在原层的第一系数总权 $\lesssim w_\pi c/q$，由 285 式 (6) 取 $n=1$。在本原表示上先补入 $(j,q)>1$，数量 $O(J/S)$，归一化后差至多 $O(A^{o(1)}J^{1/2+\theta}/S)\lesssim1$。差项的测度由第一系数界或大筛控制。写 $q=c d$，对固定 $d$ 用 299 式 (7) 在 $c\asymp S^2/d$，谱高 $V_0\le A^{o(1)}$，合计的损失至多 $\lesssim\sum_{d\ge1} d^{-2}$。若权随位置变化，先用共同光滑帽作 Fourier 分离。
* $n$ 列除以 $H/\sqrt{D V}$。依 (3) 其系数二范数 $\lesssim1$，且 $Y\ll HS\ll q$，故二阶矩 $\lesssim1$。四阶矩 $\lesssim 1+Y^2/S^2\ll (H/(DV))^2$，用 285 式 (5) 的合并计算或直接在层 $q$ 用层外 Hecke 乘法后大筛。合并输出依然与层互素，公式 $R_g(n)=R_g(1)\lambda_g(n)$ 只用于层外；即使 $R_g(1)=0$ 也成立。

乘回尺度得 (5)。乘 $D^{2\theta}$ 后直接得到 (4) 的第一种代价，$H$ 可以只有常数大。

## 5. 长列的第二种处理

若 $H\le S^{1/8}$，则 $H^{5/3}\le S^{20/67}$，故第一种代价已经够用。以下设 $H\ge S^{1/8}$，$R=S/H,\ \Pi_R=1+S^{1/4}/H$。我们证
$$
      \mathcal E_V\lesssim \frac{\Pi_R}D+
             \Pi_R \frac{S^{1/4}D^{1/8}V^{9/8}}{H^{9/8}}.            \tag{6}
$$
用 [283 式 (7)](283-voronoi-on-the-difference-of-two-frequencies.md)，$q=ss'$，取 $\beta=Dv,\ M_*=S^3/Y\asymp S^2\beta/H$。补两轴和零模式的费用由 287 第 3–4 节，按各自位置合计至多 $\lesssim1/D$。$M_*\lesssim S^2$，非零 $r$ 的截断范围 $\lesssim R$，比 $s$ 小固定幂。非零模式的对偶相位为 $\mathrm e_s(\pm m\overline{vr})$，合并前因子 $H\sqrt S/M_*$，每个 $m\asymp T$ 块另付 $\lesssim (M_*/T)^\theta$，$T\lesssim M_*$。各列依 287 式 (9) 前后的方式在 $j/J,m/T,r/R$ 和变换核上分离。

* $T<S$。固定位置及 $v$，287 式 (7) 中 $J T/q\ll_{\log}1$。对 $r$ 的逆元相位平方和用 [296 式 (9)](296-short-dual-column.md) 的两界，即 $\lesssim\min(S R,T R^2)$。单项谱平方和除以 $JH^2$，令 $u=T/M_*$，有
$$
     \lesssim \frac{S}{M_*^2} u^{-2\theta}\min(S R,T R^2)
      \lesssim \frac1\beta u^{-2\theta}
                 \min\{1/(R\beta),uR\}\lesssim\frac1\beta .
$$
  末步取两项的 $1-2\theta,2\theta$ 幂，$4\theta<1$。只在实际位置合计除数，无需 $R\gtrsim S^{1/3}$。
* $S\le T\lesssim M_*$。**先固定整数 $v$**，$f$ 由 $s-s'$ 的除数计，提出各有界系数后扩大到全部 $(s,s')$，仅保留 $(v,s)=1$ 以定义相位。变换后的谱列 $R_{g|W_{s'}}$ 按 300 的酉性处理。由 300 式 (1)，固定 $v$ 的费用至多
$$
 \begin{split}
   &\lesssim (S/M_*^2)\,T R\,u^{-2\theta}
                 \Pi_R\big(1+T^{9/8}/S^2\big) \\
   &\lesssim \Pi_R\left(\frac1\beta+
                     \frac{S^{1/4}\beta^{1/8}}{H^{9/8}}\right).
 \end{split}
$$
  这是因 $S R/M_*\asymp1/\beta$，$u^{1-2\theta}\lesssim1$。这里对 $v$ 已不能使用单一 $B$ 上的除数界。按 $v\asymp V$ 的至多 $O(V)$ 个整数合计，得到 (6)。

## 6. 合并

用 $\min(x,y+z)\le y+\min(x,z)$，在 (5) 和 (6) 的第二项分别取 $27/67,40/67$ 次幂。直接算得
$$
 \mathcal E_V\lesssim \frac{\Pi_R}D+
       S^{10/67}\Pi_R^{40/67}H^{-27/67}D^{-40/67}.                    \tag{7}
$$
除数尺度 $V$ 恰好消失，两项都可付 $D^{2\theta}$。若 $H\ge S^{1/4}$ 则 $\Pi_R\le2$。否则 $\Pi_R\asymp S^{1/4}/H$，第二项系数 $\asymp S^{20/67}/H$，可覆盖 $\Pi_R$。在 (5) 与 (7) 之中取较小者，合计二进 $V$ 和短列，证明 (4)，进而得到 (1)。

**放回 [284 式 (10)](284-the-balanced-three-prime-window.md)。** 设其 $b$ 外列的指数为 $\pi'$（可为 $be$ 的合并指数），内侧剩余右除数为 $\rho$，$u=ds$ 的指数为 $\nu$，$s$ 的指数为 $\sigma$，令
$$
 f_*=\nu-\pi',\qquad h=\nu+\pi'+2\rho-1 .
$$
当 $0\le h<\sigma$ 且 $0<f_*<\sigma$，上端有固定余量，$H\ge1$ 时，不同素数的非零模式相对指数可取
$$
 \nu+\rho+\tfrac32\sigma-1+
        (\tfrac14+\tfrac14 f_*-\sigma)_+ +\tfrac12
   \max\left(0,\min\left(\tfrac23 h,\
        \frac{10\sigma-27h+40(\sigma/4-h)_+}{67}\right)\right).       \tag{8}
$$
用原始频率 $H$ 的尺度取对数，若其指数只差 $o(1)$ 低于 0 而 $H\ge1$，仍按 $h=0$。$H<1$ 时截断后为空。该式只改动不同素数一项。对角仍须 $2f_*+h<\sigma$，完整周期、混合项、同一枚素数和零模式也都须另核。

## 7. 局部复验

运行 `python -B -X utf8 collab/codex/check_301.py`。[脚本](check_301.py) 核对 134,560 个带符号非零差值，其中 59,742 个在 $D>H$；34,580 组除数计数含 20,538 组有解的非平凡除数，另检验 19,305 组有理数尺度。[VariableHeckeDivisor.lean](VariableHeckeDivisor.lean) 的 11 条局部引理在锁定的 Lean 4.36.0 及 Mathlib 下通过，公理均在标准三项以内。这些是有限恒等式和指数计算，未形式化 (1) 的谱估计。
