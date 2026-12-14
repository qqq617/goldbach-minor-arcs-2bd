# 在两个格点尺度算出对角主项

## 1. 同一个密度

用 [534](534-the-unique-short-direction-in-the-first-box.md) 的格、素数、帽及 [536](536-integral-slopes-in-a-lattice-of-index-a.md) 的 $P_0,R_T,D,D_{st}$。写
$$
 B_s=|z_s(Y)|^2,\qquad H_s=\sum_{j\ne0}|\phi_s(j/H)|^2,\qquad
 \kappa=\frac1{2\zeta(2)}\int_{\mathbb R^2} P_0(|x|)\,dx .
$$
由 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md)，$0<\kappa<\infty$。对每个 $s$ 任取 $T_s\asymp T$，其中 $T=C$ 或 $D$。下式逐格成立，
$$
 \boxed{\displaystyle
 \sum_s\frac C{T_s}\sum_{B\in\Lambda_Y}^* P_0(R_{T_s}(B)) |z_s(B)|^2
   =\kappa\sum_s\frac{C T_s V}A\frac{s}{s+1}H_s
                  +O_\epsilon(A^\epsilon F S^2 H) .}               \tag{1}
$$
相同素数的对角项没有使用 535 式 (1)，该换长式要求两枚不同的素数。这里 $2\sigma+f+h\le.78094$ 且 $f+h-\sigma\le-.11932$，能把误差控制到 534 的尺度以下。特别地，$T_s=C$ 时整个对角是误差量级，$T_s=D_{ss}$ 时主项中 $C T_s V/A=s^2$，必须保留。

## 2. 固定一条平行线

用 534 的 $Y=(d,n),\ J=(a,b),\ d b-a n=A$。写 $B=mY+gJ$。先恢复 $c$ 的两个符号并在最后除以 2，因 $z_s$ 在变号时不变，$c=0$ 时为零。格内本原条件为 $(m,g)=1$。为避免混淆，$P_0$ 中的第一坐标为 $c$，帽仍按 $H$ 取值。由 $z<\sigma$，有 $s>d$。在 $g=0$ 上只有 $\pm Y$。由 536 第 3 节对非零 $n-kd$ 的计数及 $|z_s|\lesssim H$，
$$
            \sum_s |z_s(Y)|\lesssim S,\qquad
                   \sum_s B_s\lesssim S H .                        \tag{2}
$$
这里 $d$ 为素数、$(d,n)=1$，没有 $n=kd$。

对 $g\ne0$ 写
$$
 W_g(u)=P_0(R_{T_s}(u Y+g J)),\quad U(g)=\int_{\mathbb R}W_g(u)\,du,
 \quad \Omega=\sqrt{d^2+(n/V)^2},\quad
             M_s=T_s/\Omega,\quad G_s=T_s\Omega V/A .
$$
垂距是 $|g|A/(\Omega V)$。令 $U_0(v)=\int_{\mathbb R}P_0(\sqrt{y^2+v^2})\,dy$，则
$$
 U(g)=M_s U_0(g/G_s),\qquad
 \|W_g\|_\infty+\operatorname{Var}(W_g)
                         \ll (1+|g|/G_s)^{-10}.                    \tag{3}
$$
事实上 $W_g$ 是 $P_0(\sqrt{y^2+(g/G_s)^2})$ 经平移及伸缩而来。$P_0$ 在 $[0,1]$ 的总变差有限，直接对 520 式 (2) 前的级数逐项计变差，单项 $p$ 的变差由其在零点的快速平坦性与无穷处高斯衰减给出，系数绝对可和。在 $[1,\infty)$ 用该文导数界。由同样的分段或极坐标积分，$U_0$ 可积、有界变差且为 $O((1+|v|)^{-11})$。有 $M_s\asymp_{\log} T/N,\ G_s\asymp_{\log} NT V/A$，两者都超过 $A^{.027+o(1)}$。

若 $s\nmid g$，$m$ 遍历模 $s$ 时有限斜率
$$
                       \frac{mn+gb}{md+ga}
$$
恰取除 $n/d$ 外的全部值一次。理由是变换行列式为 $-gA\ne0\bmod s$，惟一分母为零处 $z_s=0$。由于帽内不同非零频率模 $s$ 不同，平方模关于 $m$ 的完整周期均值为 $H_s-B_s/s$。若 $s\mid g$，由本原条件 $s\nmid m$，全部取值是 $B_s$。

## 3. 在本原条件内求和

对 $s\nmid g$，按 $k\mid g$ 作 Möbius 容斥，令 $m=k v$，$k$ 在模 $s$ 下可逆。对周期非负序列，减去均值后任意部分和至多为两倍整个周期的质量。因此分部求和及 (3) 给
$$
 \sum_{(m,g)=1}W_g(m)|z_s(mY+gJ)|^2
  = \frac{\varphi(|g|)}{|g|}U(g)(H_s-B_s/s)
       +O\!\left(\tau(|g|)s H_s(1+|g|/G_s)^{-10}\right).           \tag{4}
$$
这里也用到了格距 $k$ 的普通积分近似，误差为变差级。$s\mid g$ 时同式的均值换成 $B_s$，误差中 $sH_s$ 换成 $B_s$，只需对常数权容斥。

记 $\rho(g)=\varphi(|g|)/|g|$。在 $g\ne0$ 上分成两类，有
$$
 \begin{aligned}
 \sum_{s\nmid g}\rho(g)U(g)
      &=\frac1{\zeta(2)}\frac{s}{s+1}\int U
                  +O_\epsilon(A^\epsilon M_s),\\
 \sum_{s\mid g}\rho(g)U(g)
      &=\frac1{\zeta(2)}\frac{1}{s+1}\int U
                  +O_\epsilon(A^\epsilon M_s).
 \end{aligned}                                                      \tag{5}
$$
展开 $\rho(g)=\sum_{k\mid g}\mu(k)/k$。先数正 $g\le X$，不受限时密度为 $1/\zeta(2)$，误差 $O(\log(2X))$。限制 $s\nmid g$ 时只取 $s\nmid k$，在 $g/k$ 上去掉 $s$ 的倍数，主项密度相对乘 $(1-1/s)/(1-1/s^2)=s/(s+1)$，误差同样一致。减法给第二类。对两种符号用 (3) 分部求和，远尾按二进段合计即得 (5)。

在 (4) 中代入 (5)，漏掉的斜率消去，
$$
       \frac{s}{s+1}(H_s-B_s/s)+\frac1{s+1}B_s
                                      =\frac{s}{s+1}H_s.
$$
又 $\int U=(T_s^2 V/A)\int_{\mathbb R^2} P_0(|x|)\,dx$。最后除以 2 即得到 (1) 的主项。若先把 $s\mid g$ 的行用逐点界全部删去，恰会丢掉上式的第二项。

取 $M_*=T/N,\ G_*=NTV/A$。由 (2) 和 $H_s\lesssim H$，$g=0$、(4) 的全部误差和 (5) 的全部误差，在乘回 $C/T_s$ 后合计至多
$$
     \lesssim\frac CT\left(SH+G_* S^2 H+M_* S H\right)
            \lesssim F S^2 H .
$$
最后用 $N^2 S V/A\asymp_{\log} F$。这证明 (1)，没有用对偶非对角项的任何符号。

## 4. 复验

[脚本](check_537.py) 查 5,200 个普通模周期和 344 个 $s\mid g$ 的周期，含非实帽、负 $g$ 及 $d b-a n=A$ 的歪斜基，另查 108 组体积恒等式。[DiagonalOnTheTwoLatticeScales.lean](DiagonalOnTheTwoLatticeScales.lean) 的 8 个局部结论覆盖斜率矩阵、密度消去、到直线的距离、两端体积和幂余量。运行 `python -B -X utf8 collab/codex/check_537.py`。无穷求和及 (1) 未形式化。
