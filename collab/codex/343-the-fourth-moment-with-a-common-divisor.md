# 两列共用一个除数时的第四矩

## 1. 结论

沿用 [342](342-one-original-column-and-one-transformed-column.md) 及 [339 第 1 节](339-a-fourth-moment-after-raising-the-level.md) 的层 $q_0t$、逆元和 $C_p$、$S=N^2$ 和 $\lesssim$。仍取
$$
 \begin{gathered}
 S^{1/4}\lesssim R,\quad vR\lesssim X\le N A^{-\epsilon_0},
 \quad X\lesssim R S^{1/4},\quad S\lesssim T\lesssim S X,\quad
 1/2\le J\lesssim S,\\
 W=\max\{S(X/R)^2,S^{3/7}X^2\},\qquad
 s\asymp S,\quad q_0/s,\ p/s\ \text{为正整数且至多固定对数幂}.
 \end{gathered}
$$
$s$ 是两枚不同的 $\asymp N$ 素数之积，$(v,p)=1$。取 $t\asymp S$ 的任意子集 $\mathscr T$，每个 $t$ 同样是两枚 $\asymp N$ 的素数之积，$(v,st)=1$，$\#\mathscr T\lesssim S/G,\ 1\le G\lesssim S$。余下的光滑条件、Maaß 尖点谱高和算子同 339。以下是书面估计
$$
 \boxed{\begin{aligned}
 &\sum_{t\in\mathscr T}\frac1{J T R}\sum_f
 \left|\sum_{(j,q_0t)=1}\lambda_f(j) F(j/J)
        \sum_m R_f^{(q_0t)}(m) H(m/T) C_p(m)\right|^2\\
 &\hspace{15mm}\lesssim \frac S G\sqrt{\frac{G W}S}
      =\frac S G \sqrt G\,\frac X R
                         \max\{1,R/S^{2/7}\}.
 \end{aligned}}                                                       \tag{1}
$$
短列 $F$ 可逐层变化，长列 $H,C_p$ 对 $t$ 共用。以下两处都要加强 339。换层时允许 $l$ 与 $s$ 有公因子，回到原层后对旧形式的长列用实际的加性周期。

## 2. 换层与所需界

按 339 式 (3) 取 $d_*\ge1,\ d_*Y\lesssim S X,\ Y\gtrsim S$，固定两份帽，
$$
 c_n=\frac1{Y R}\sum_{ij=n} F_1(i/Y)F_2(j/Y)C_p(d_*i) C_p(d_*j).
$$
仍有 $\|c\|_2\lesssim1$。先证明对全体整数 $t\asymp S$
$$
  \sum_t\sum_f\left|\sum_n c_n R_f^{(q_0 t)}(n)\right|^2
                         \lesssim W.                                 \tag{2}
$$
因 $W\gtrsim S$，仍可按 339 第 2 节升到 $u'\asymp W$ 后再平均。以下以 $u$ 专指 342 的共同除数。令
$$
       L_0=Y^2/(S W),\qquad
          L_0\lesssim\min\{R^2,S^{4/7}\},\qquad B_*=X^2/S^{1/7} .
$$
若 $L_0\lesssim1$ 直接用谱大筛。其余按 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md) 及 [339 式 (4)–(6)](339-a-fourth-moment-after-raising-the-level.md) 交换 $c=q_0 u' l$ 的 $u',l$。本步所需的测试函数、低处连续谱的扣回及几何误差只用 $\|c\|_2\lesssim1,\ L_0\lesssim W$。Mellin 分离的 $n^{i\xi}$ 乘回两个帽。写 $Z$ 为几何变量尺度，$P=q_0 l,\ l\asymp_{\log} L_0/Z$。对谱高 $V$ 置 $\Omega=V^2/Z$，则
$$
 P V^2\asymp_{\log}(Y^2/W)\Omega,\quad
 H_Z(V)\lesssim
 \begin{cases}
    Z^{10}(1+V)^{-D},&Z\le1,\\
    Z^{-1}(1+\Omega)^{-D},&Z\ge1 ,
 \end{cases}
$$
$D$ 可任意大。令 $E$ 为新层上已扣低处连续谱后的平方和除以 $V^2$，$b=(v,P),\ b_s=(s,l)$。现在**不删** $(s,l)>1$ 的层。恒有
$$
 \sum_l b b_s\lesssim L_0/Z,                                        \tag{3}
$$
因为 $(s,v)=1$，$q_0/s$ 只为对数幂，按 $s,v$ 的除数分别计数。只须证明每个这样的层
$$
           L_0 E\lesssim W(b b_s+\mathfrak b(l)) V(1+\Omega+ V/\Omega) .          \tag{4}
$$
其中 $\mathfrak b(l)$ 在第 3 节定义。用 (3)、(7) 后只须合计 $H_Z(V) V^3 (1+\Omega+ V/\Omega)/Z$。$Z\ge1$ 时新增项至多 $\Omega(1+\Omega)^{-D}$，求和至多损失对数幂。旧形式按 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 分解，沿用 342 第 1 节的 $C,D_0,D_1,b_i,B_0,Z_0$。逐个 $U$ 块需估的正是
$$
             [\mathbb E_u \xi_u\mathcal U_1\mathcal U_2]^2,
             \qquad |\xi_u|\le1 .                                   \tag{5}
$$
单个 $U$ 块**内部**保留 $u$ 的和。对外面的除数与尺度才在二范数上用三角不等式。

下文常用
$$
 \begin{gathered}
       X\lesssim B_*,\quad L_0 B_*\lesssim W,\quad
       S X^3 S^{1/7}\lesssim W^2,\qquad
       W^3\gtrsim S^{9/7} X^6 .                                    \tag{6}
 \end{gathered}
$$
第三式按 $X\le S^{2/7}$ 或 $X\ge S^{2/7}$ 分别用 $W\gtrsim S$ 或 $W\ge S^{3/7}X^2$。

## 3. 对偶系数的小指标

这里补充 342 式 (5) 长度项以外的估计。只对一个固定 $u$、第 $i$ 列工作，沿用 338、342 的记号，另记
$$
       \mathfrak b(l)=l_v\prod_{\ell\nmid v}\ell^{\lfloor v_\ell(l)/2\rfloor},
       \qquad l_v=(l,v^\infty).
$$
乘积取素数。$l$ 的范围同第 2 节。按 $l_v$ 和平方因子计数，
$$
               \sum_l\mathfrak b(l)\lesssim L_0/Z .                 \tag{7}
$$
确实对固定 $l_v$ 写其余因子为 $d^2 k$，按 $k$ 计数后只需对 $d$ 作调和和，$l_v$ 选择数 $\lesssim1$。后者正是 [271 式 (7)](271-the-square-root-cutoff-for-the-long-variable.md) 的整数计数。

在 342 第 2 节固定 $g\mid aD_i$，对单个 $u$ 只有除数个。令 $K\asymp v M/(g w)$，则 $k_0\asymp K$，对偶间距 $\gtrsim K^{-2}$。因 $c_0\mid k_0$，有 $w c_0\mid v r$。故短标签个数及实相位的频率上界满足
$$
       M_1\ll M\frac{(v,w c_0)}{w c_0},\qquad B v M\lesssim X .
$$
以下只计非空块。取 $I=I_i,\ W_*=C'/c_0$。声称 342 式 (4) 的对偶平方范数还满足
$$
 \boxed{\displaystyle
          E_T\lesssim b+\frac{X}{\sqrt R}
                            \sqrt{\frac{I\,\mathfrak b(l)}{C V}} .}   \tag{8}
$$
同一上界适用于一次谱参数导数。这里及下文 $T$ 在换层估计内部指对偶指标的倍区间，与 (1) 的原始长度区分。

**移动积分线。** 用 [283 式 (5)](283-voronoi-on-the-difference-of-two-frequencies.md) 的 Gamma 比，除 338 式 (11) 用的 $\Re z=1/2$ 以外，另取 $\Re z=1/4$。两线之间无极点，因例外参数绝对值至多 $7/64<1/4$。实谱写 $z=1/4+i\tau'$。将分母的两个 Gamma 因子交换后，Stirling 给
$$
   |G(z)/G(1-z)|\lesssim
       \prod_\pm (1+|\tau'\pm t_\pi|)^{-1/4}\ll V^{-1/4}.
$$
固定阶谱参数导数只多对数幂，例外谱 $V\asymp1$，全纯用单 Gamma 比得到 $\ll V^{-1/2}$。第 338 篇实相位的 Plancherel 论证保持不变，紧支输入只多乘固定实幂。在 $n\asymp T$ 上将对偶输出的 $(n/T)^{1/4}$ 并入帽。因此 (11) 的**平方**界可再乘
$$
             V^{-1/2}\left(\frac{b'T I}{e K^2 W_*}\right)^{1/2}.    \tag{9}
$$
可取两条线的较小上界。保持在同一线上对 $r$ 求和，$k_0/K$ 的有界实幂并入系数。对每条线都可用 338 式 (12) 和紧随的平凡 Cauchy，于是
$$
 E_T\lesssim (e b')^{2\theta-1}\frac{w M_1}{R}
      \min\{1+B K^2/T,\ M_1(1+B/T)\}
      \min\left\{1,\sqrt{\frac{b'T I}{e K^2 W_* V}}\right\}.         \tag{10}
$$
注意 $B$ 可能很大。第一个最小值至多
$1+\sqrt{(B K^2/T) M_1(1+B/T)}$。常数 1 用中心线，其余乘 (9)，用 $T\ge1/2,\ B\ge1,\ 2\theta<1/2$ 得上界
$$
        \lesssim b+\frac{w M_1}{R} B
                              \sqrt{\frac{M_1 I}{W_* V}} .
$$
这里 $w M_1 B/R\lesssim X/R$，只须证明
$\frac{M_1}R\frac C{W_*}\lesssim \mathfrak b(l)$。

**局部导子。** 对 338 第 3 节的本原扭转再施逆扭转，用同一个 [Humphries 引理 2.1](https://arxiv.org/pdf/1502.06885#page=7)，有
$$
                C/C'\le (C,w^2),\qquad
 \frac{M_1}{R}\frac C{W_*}
     \ll \frac{(v,w c_0)}{w}\,(C,w^2).
$$
逆扭转的输入中心特征在 $\ell^\alpha\Vert w$ 处是原扭转特征的平方，导子指数至多 $\alpha$，故引理中含中心特征导子的和至多 $2\alpha$。第一式因为 $\ell^\alpha\Vert w,\ \ell^c\Vert C$ 时若 $c>2\alpha$ 则原扭转与逆扭转合用给 $v_\ell(C')=c$，其余逐素数用 $v_\ell(C')\ge0$。在 $w c_0$ 上没有 $s$ 的素因子，因为 $v |r|\lesssim X\ll N$。上式在 $\ell\mid v$ 处的指数至多为 $v_\ell(P)$，因 $(w,c_0)=1$ 且 $c_0\mid C$。在 $\ell\nmid v,\ \ell^\alpha\Vert w$ 处的指数至多 $\min(c,2\alpha)-\alpha\le\lfloor c/2\rfloor$。于是除去 $q_0/s$ 的对数幂，所得至多为 $\mathfrak b(l)$，证明 (8)。

此处只用 (8) 估计大筛的常数项。含 $T$ 的长度项继续用 342 式 (5)。对偶系数及其导数由两条线表示同一函数，故两项可以分别用相应上界。

## 4. 三段共用除数

**$U\ge S^{2/7}$。** 原位两列逐个 $u$ 用本原大筛，照 339 式 (9)，长度项为 $\lesssim W/(\Omega U^2)$。常数项还可减小。第 $i$ 列在 $u$ 上的平均平方范数同时 $\lesssim b_i$ 和 $\lesssim R$，由 342 第 4 节和系数逐点界。由 $Z_0 b_1\le1$，平均后两列的常数项 $\lesssim Z_0 b_1 R\le R$。故 (4) 由 $R\lesssim B_*,\ L_0\lesssim U^2$ 得到。

**$S^{1/7}\le U\le S^{2/7}$。** 用 342 式 (2)，极点项留到第 5 节。这里 $UR\lesssim S$。除 $V\sqrt b$ 后，(2) 右边至多
$$
   \lesssim X + X^2\left(\frac1U+\frac S Y\right)
                       \left(1+\frac W{\Omega Y U}\right).          \tag{11}
$$
乘 $L_0$，第一项与 $X^2/U$ 用 (6)。余下三项依次用
$$
 \frac{Y X^2}W\lesssim W,\qquad
 \frac{Y X^2}{S U^2}\lesssim X^3/S^{2/7}\lesssim W,\qquad
                  X^2/U\lesssim W .
$$
第二式的末步用 $X\le S^{1/2},\ W\ge S^{3/7}X^2$。出现的 $\Omega^{-1}$ 在 (4) 中保留。

**$1\le U\le S^{1/7}$。** 取两份 $\mathcal V_i$，沿 342 式 (3) 第二行的证明，但包括全部对偶块。含极点的乘积见第 5 节。对 $u$ 逐个取范数。用 (8) 后，两个平方范数的乘积由平方和控制，故大筛常数项除去 $V$ 后至多
$$
     \lesssim b^2+\frac{X^2\mathfrak b(l)Y}{R P V}.
$$
这里用了 $Z_0/C\le1/P$。$b^2\lesssim b X$ 因为 $b\le v\lesssim X$。第二项乘 $L_0$ 后用
$$
         \frac{L_0 X^2 Y}{R P V}
           \lesssim \frac{Y X^2}{S R}\frac ZV
           \lesssim W\frac V\Omega ,
$$
其中 $X^3/R\lesssim W$ 来自 $X/R\lesssim S^{1/4}$。长度项仍由 342 式 (5) 给出，乘 $L_0$、除去 $b V$、展开括号后分别至多
$$
  \lesssim \frac{X^4}{S\Omega},\qquad
  \lesssim \frac{Y X^4 U}{S W},\qquad
  \lesssim \frac{S X^6 U^2}{W^2}\Omega .
$$
中项用 $Y\lesssim S X,\ X^5 S^{1/7}\lesssim W^2$，末项用 (6) 第四式。一、二次项分别用到了 $b_i\le D_0$ 和 $b_1 b_2\le D_0^2$。

## 5. 连续谱极点与原层的缩放

在中段用 $\mathcal U_1\mathcal U_2=\mathcal U_1\mathcal V_2+\mathcal U_1\mathcal P_2$，小段将两列均展开为极点与对偶余项。把含极点项中的未变换列也写成极点与余项。两份极点同时出现时，按 [338 式 (2)](338-small-denominators-in-the-inverse-twist.md) 及 339 第 4 节，其费用至多
$$
    \lesssim \frac{I_1 I_2}{P R^2}\lesssim\frac{W Z}{R^2}.
$$
因 $L_0\lesssim R^2,\ Z=V^2/\Omega$，得到 (4)。这里用到了 (1) 中 $W$ 含有 $S(X/R)^2$ 的选择。

若一列来自极点，另一列为全部或部分对偶余项，只需增加一次 $V$。由 338 式 (2) 及 342 式 (5) 的单列大筛，除去该 $V$ 以后，费用至多
$$
     \lesssim \frac{I_1}{D_0 R}
                \left[X+\sqrt b X^2\left(\frac1{C V^2}+\frac1{I_2}\right)\right].
                                                                         \tag{12}
$$
连续谱的本原层是平方，$s$ 的每枚素数若不整除 $l$ 就在 $P$ 中恰出现一次，故 $D_0\gtrsim S/b_s$。于是 $I_1/D_0\lesssim b_s X$，且 $I_1/(D_0 I_2)\le1$。乘 $L_0$ 后，(12) 中的第一及末项用 $X^2/R\lesssim B_*$；中项除 $\sqrt b/\Omega$ 后用
$$
       L_0 X^2 W/(R Y)\lesssim X^3/R\lesssim W .
$$
最后用 $X/R\lesssim S^{1/4}$。两个位置互换同样。至此 (4) 及 (2) 得证。即使 $s$ 的两枚素数均整除 $l$，上述论证也只需 (3)。

回到 [339 式 (11)](339-a-fourth-moment-after-raising-the-level.md)。本节改用原层的记号 $Q=q_0t,\ C\mid Q,\ D_0=Q/C,\ D\mid D_0$。当 $D$ 含 $st$ 的素因子时，$D\gtrsim N$。令 $d=(aD,p)$。对 339 式 (11) 的长列平方范数按实际周期 $p/d$ 计得
$$
  \frac1{T R}\sum_{m\asymp T/D}|C_p(D m)|^2
     \lesssim \frac1D\left(1+\frac{S D}{d T}\right)
                         \left(1+\frac{R d}S\right).
$$
因为 $(v,p)=1$，同一频率的重数 $\ll1+R d/p$，对完整周期正交即可。短列平方范数 $\lesssim1$。代入本原乘积大筛并恢复 $D/D_0$ 后，每层的总费用
$$
 \lesssim\frac1{D_0}\left(1+\frac{S D}{d T}\right)
         \left(1+\frac{R d}S\right)
         \left(1+\frac{T D_0}{S D}\right)\lesssim1 .                \tag{13}
$$
这里 $1\le d\lesssim D,\ D\le D_0,\ S\lesssim T\lesssim S X,\ X\ll N$，八个展开项都只损允许的小幂。故 339 式 (2) 中的第二项在本篇可以整个并入常数。

其余 $D$ 仍至多固定对数幂。照 339 式 (11)–(12)，先在本原层用 Cauchy。短列第四矩只按实际的 $t$ 集合合计，至多 $\lesssim S/G$。对长列开平方前的第四矩，先在原层展开 Hecke 乘法。满足 $T/(D h)\le S$ 的公因子 $h$ 用短支撑和普通谱大筛，费用 $\lesssim S$。其余固定 $h$ 后解除 $(h,C)=1$，取 $d_*=D h,\ Y=T/(D h)$，按 339 最后一节升回 $Q$ 后代入 (2)，在二范数中逐个 $h$ 乘 $1/(Dh)$ 合计。这里的 $h$ 与换层后出现的共同除数 $u$ 分开处理。故长列第四矩至多 $\lesssim W$。与 (13) 合计得到 (1)。

关于 (2) 的谱测试函数、无穷积分及升降层仍以上述书面输入为前提。尺度和有限复核见下一篇。
