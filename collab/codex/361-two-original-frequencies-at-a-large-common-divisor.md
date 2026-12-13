# 大公因子处同时数两列的原频率

## 1. 目标中的第一轮换层

尝试 [360 式 (7)](360-a-single-scale-for-the-six-prime-remainder.md)。记 $R$ 为逆元标签长度，$X=vR$。本篇用的新尺度为
$$
 \begin{gathered}
 S^{2/7}\lesssim R\lesssim S^{1/2},\quad X\lesssim S,\qquad
 W=\max(S v^2,S^{5/17}X^2)=S v_*^2,\qquad R_*=X/v_*\le S^{6/17},\\
 1\le b_0\le d_*\lesssim R,\qquad S\lesssim Y,\quad d_*Y\lesssim S X,\qquad
 W'=W/b_0,\qquad L_0=Y^2/(SW)\lesssim R_*^2/d_*^2 .
 \end{gathered}
$$
采用 [352 第 1 节](352-the-common-factor-in-inverse-frequencies.md) 的 $s,b_0,d_*,B_n$ 及 $C_s(m)$。本篇可固定 $s$。$W$ 比该文的小，但在第一次交换以前只需 $W\ge S$，$d_*R\lesssim S$ 及 $L_0\lesssim W'$，均成立。$L_0\lesssim1$ 时普通谱大筛已足够。其余按该文的第一轮换层得
$$
    l\asymp_{\log}L_0/Z,\qquad P=s b_0 l,\qquad
    \Omega=V^2/Z,\qquad P V^2\asymp_{\log}Y^2\Omega/W'.
$$
$Z$ 为几何参数，$V$ 是换层后的谱高，$\lesssim$ 仍允许任意预定小幂。

固定 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 中 $C\mid P,\ D_0=P/C,\ b_i\mid D_1\mid D_0,\ Z_0\le1/D_0$，并记
$$
 \begin{gathered}
 I_i=Y/(b_i U),\quad
 A_{i,u}(m)=\frac{F_i(b_i u m/Y)}{\sqrt{I_i R}}
       \sum_{\substack{0<|r|\lesssim R\\(r,s)=1}}
            z_{i,r}\,\mathrm e_s(\pm d_* b_i u m\overline{v r}),\\
 \mathcal U_{i,\pi}(u)=\sum_m A_{i,u}(m)\lambda_\pi(m),\\
 \mathcal E= Z_0 V^{-2}\sum_{\pi\ \mathrm{prim.}\ C}^{V,*}
     w_\pi\left|\frac1U\sum_{u\asymp U}\xi_u
                     \mathcal U_{1,\pi}(u)\mathcal U_{2,\pi}(u)\right|^2 .
 \end{gathered}
$$
其中 $|z_{i,r}|\le1,\ |\xi_u|\lesssim1$，允许对 $u$ 任意限制。$F_i$ 为共有光滑帽，可包含归一化 Mellin 模式。下面证明
$$
       \boxed{\displaystyle
       U\ge S^{4/17}\quad\Longrightarrow\quad
                     L_0\mathcal E\lesssim W'(1+\Omega^{-1}).}        \tag{1}
$$
这是 352 式 (4) 所需的充分界。无需先区分极点部分和变换余项。把两列都留在原频率，比仅对一列用变换后合计 $u$ 多保留一份同余。$U$ 较小时仍需要别的估计。

## 2. 谱大筛的常数项

记
$$
      B_{jm}=\frac1U\sum_u\xi_u A_{1,u}(j)A_{2,u}(m),\qquad
      H(B)^2=\sum_{j,m}|B_{jm}|^2 .
$$
按 [330 式 (1)](330-a-matrix-form-of-the-spectral-sieve.md) 的证明，常数项可用张量分解的三角不等式，因为对张量 $A\otimes A'$，该文 $L(A\otimes A')\lesssim\|A\|_2\|A'\|_2$ 由 Cauchy 和除数界得到。长度项则保留矩阵的平方和。原本原层的中心特征平凡。由此
$$
   \mathcal E\lesssim Z_0 \mathcal N_1\mathcal N_2+
      \frac{Z_0 I_1 I_2}{C V^2} H(B)^2,\qquad
       \mathcal N_i=\frac1U\sum_u\|A_{i,u}\|_2^2 .                   \tag{2}
$$
合并 $u m$ 后只付除数级重数。按 [349 式 (3)](349-inverse-twists-with-a-squarefree-modulus.md)，令 $d_i=(s,d_* b_i)$，则
$$
   \mathcal N_i\lesssim\min\{R,(1+S b_i/(d_iY))(1+R d_i/S)\}
       \lesssim\min\{R,1+b_i(S/Y+R d_*/S)\}.
$$
第二步用 $d_i\le d_* b_i,\ R\le S$。对任意 $D\ge1,\ \delta\ge0,\ R\ge1$，有
$\min(R,1+D\delta)^2/D\ll1+R\delta$，只需令 $\min(R,D\delta)^2\le R D\delta$。从而
$$
     L_0 Z_0\mathcal N_1\mathcal N_2
             \lesssim L_0(1+R S/Y+R^2 d_*/S)\lesssim W'.           \tag{3}
$$
首项以及末项用 $L_0 d_*\lesssim R_*^2/d_*\lesssim S/b_0$，中间项用 $Y R/W\lesssim X R/(v_*^2 d_*)\lesssim S/b_0$。这一步对所有 $U$ 有效，不能在新的 $L_0$ 范围内直接套用 $L_0 R\lesssim W'$。

## 3. 两坐标同时相同的次数

若 $U\ge\sqrt{L_0}$，用 $H(B)^2\lesssim\mathcal N_1\mathcal N_2\lesssim b_1 b_2$，(2) 的长度项乘 $L_0$ 至多 $\lesssim W' L_0/(\Omega U^2)$，足够。于是取 $U<\sqrt{L_0}$，特别有
$$
                        d_* U R\lesssim R_* R\lesssim S .
$$
先在 $u$ 上按 $d=(u,s)$ 分组，组数只费小幂。写 $u=d a,\ A=U/d$，$a$ 与 $s/d$ 互素。在非空组 $A\gg1$。两个频率的分母分别约至
$$
      p_i=\frac{s/d}{g_i},\qquad
      g_i=(s/d,d_* b_i) .
$$
每份约分后的分子是固定单位乘 $a\bar r_i\bmod p_i$。对 $u$ 的归一化光滑依赖先在共同变量 $u/U$ 与两个坐标上分离，只需估计一个模式，保留任意 $a$ 上标量。两个坐标均先按同频率合并，再作完整周期加性正交。因为 $p_1,p_2$ 可不同，直接取矩形周期 $p_1$ 乘 $p_2$ 即可。

计算两坐标均相同的三元组 $(a,r_1,r_2)$ 与 $(a',r_1',r_2')$ 的有序对数。第一坐标固定 $a,r_1'$，则 $a' r_1$ 非零且在模 $p_1$ 的一个类内，只有 $\lesssim 1+A R/p_1$ 种，再用除数界。第二坐标已固定 $a,a'$，固定 $r_2'$ 后，$r_2$ 在模 $p_2$ 的一个类内。故总数
$$
                      \lesssim A R^2(1+A R/p_1)(1+R/p_2).
$$
符号可分别指定。于是这一组产生的矩阵 $B_d$ 满足
$$
 \begin{aligned}
 H(B_d)^2
   &\lesssim \frac1{d^2 A}
        \prod_{i=1}^2(1+p_i/I_i)(1+A R/p_i)\\
   &\lesssim\frac{b_1 b_2}{d U}
                (1+S U/Y)^2(1+d_* U R/S)^2 .
 \end{aligned}                                                       \tag{4}
$$
首行把 $1+R/p_2$ 放宽到常数倍 $1+A R/p_2$。第二行对每个 $i$ 展开，$p_i/I_i\ll b_i S U/Y$，$A R/p_i\ll d_* b_i U R/S$，交叉项直接为 $A R/I_i\le b_i U^2 R/Y$，不出现 $b_i^2$。这里先取 $(u,s)$ 的目的在于不对一个未必可逆的 $u$ 直接求逆。

## 4. 两个长度的折点

对 $d$ 作三角不等式，由 $d_*UR\lesssim S$ 得
$$
 \begin{aligned}
     L_0\,\frac{Z_0 I_1 I_2}{C V^2}H(B)^2
        &\lesssim\frac{W'}{\Omega}
                  \frac{L_0}{U^3}(1+S U/Y)^2\\
        &\lesssim\frac{W'}{\Omega}
                  \left(\frac{R_*^2}{d_*^2 U^3}+\frac{S}{WU}\right)
        \lesssim\frac{W'}{\Omega}.
 \end{aligned}
$$
用 $U^3\ge S^{12/17}\ge R_*^2$。结合 (3) 即得 (1)。若只用常数项的三角不等式处理长度项，最后会出现 $U^2$，在 $U=S^{4/17}$ 处明显不足。

为记录下一个区间的目标，在 $U\le S^{4/17}$、$R_*\le S^{6/17}$ 下有
$$
                      R_*^5 U\le S^2.                               \tag{5}
$$
取两个约束相等时分别为 $U^3=R_*^2$ 和 $R_*^5 U=S^2$，解得这两个指数。第二式预备在变换两列并以 $s$ 再换一次层时使用。尚未由本篇证明所需的第二次换层界。
