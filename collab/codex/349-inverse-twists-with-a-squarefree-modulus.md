# 平方自由分母的逆元列与旧形式

## 1. 估计与层族

沿用 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的 $\mathscr A_\pi$ 及 $\langle\ \rangle_Q$，并用同样的光滑、谱高和 $\lesssim$ 约定。令 $s\asymp S$ 为平方自由整数，$(s,v)=1$，$v\ge1$，固定 $a=\pm1$。设
$$
    1\le R_0,\qquad vR_0\lesssim X,\qquad X R_0\lesssim S,\qquad
             S\lesssim T\lesssim S X ,
$$
并令
$$
   C_s(m)=\sum_{\substack{0<|r|\lesssim R_0\\(r,s)=1}}
          z_r\,\mathrm e_s(a m\overline{v r}),\qquad
   c_m=H(m/T) C_s(m),\qquad |z_r|\le1 .
$$
$H$ 和 $z_r$ 对层的变化因子共用，$H$ 为光滑帽。取任意 $t\asymp S,\ (t,sv)=1$ 的子集。在原层 $Q=st$ 的 Maaß 尖点谱上要证明
$$
 \boxed{\begin{aligned}
     \sum_t\left\langle\mathscr A_\pi(c;T R_0)^4\right\rangle_Q
       &\lesssim W+ S\frac{S R_0}{T},\\
     W&=\max\left(S,\ S(X/R_0)^2,\ \sqrt S X^2,\ X^3\right).
 \end{aligned}}                                                       \tag{1}
$$
不要求 $t$ 只有两个素因子，也不对 $s,t$ 的最小素因子作大小假设。相比 [339](339-a-fourth-moment-after-raising-the-level.md)，另需处理 $(l,s)>1$ 的交换层，允许 $X>\sqrt S$，以及求和指标中实际出现的旧形式缩放。对最后一项，在层 $st$ 的缩放 $D$ 中先固定 $D_t=(D,t)$，再把 $D_t$ 放进换层时的不变部分。这样变动层的总长度相应除以 $D_t$。

## 2. 在固定除数下提升和换层

固定正整数 $b_0$，$(b_0,sv)=1$。令 $d_*\ge b_0$，$Y\gtrsim S$，$d_*Y\lesssim SX$。对两个共同的光滑帽 $F_i$，取
$$
     B_n=\frac1{Y R_0}\sum_{ij=n} F_1(i/Y)F_2(j/Y)
                                  C_s(d_* i)C_s(d_* j).
$$
先证以下书面界，原始的 $t$ 只计 $b_0\mid t$，无需余下互素条件
$$
          \sum_{t\asymp S,\ b_0\mid t}\ \sum_f
           \left|\sum_n B_n R_f^{(st)}(n)\right|^2
                         \lesssim W/b_0 .                           \tag{2}
$$
若 $d=(s,D)$，在长 $M$ 的区间上用完整周期 $s/d$ 覆盖，再数每个剩余类中 $r$ 的重数，得
$$
   \frac1{M R_0}\sum_{m\asymp M}|C_s(Dm)|^2
       \lesssim \min\{R_0,(1+S/(dM))(1+R_0 d/S)\}.                 \tag{3}
$$
负的 $r$ 另计符号。取 $D=d_*,M=Y$，由 $d_*\lesssim X$ 及除数界得 $\sum |B_n|^2\lesssim1$。

照 339 第 2 节提升未缩放向量，将 $t/b_0$ 乘 $h\asymp W/S$，归一化后用 Bessel 不等式。求和 $\sum_h h^{-1}\asymp1$，同一乘积的表示数为除数级，故 (2) 左边由下式控制
$$
          \lesssim\sum_{u\asymp W'}\sum_f
             \left|\sum_n B_n R_f^{(s b_0 u)}(n)\right|^2,
                  \qquad W'=W/b_0 .
$$
令 $L_0=Y^2/(S W)$。将反复用
$$
 \begin{gathered}
  L_0\lesssim \frac{S X^2}{b_0^2 W}\le
       \frac1{b_0^2}\min(R_0^2,\sqrt S,S/X),\\
  L_0(X^2+X^4/S)\lesssim W/b_0^2,\qquad
       L_0 X^2 W'/(Y R_0)= Y X^2/(b_0 S R_0)\lesssim W' .
 \end{gathered}                                                       \tag{4}
$$
$L_0\le1$ 时逐层用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)。否则同 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md) 及 339 式 (5)，固定部分为 $s b_0$，交换后层、几何块及谱高分别记为 $P,Z,V$。有
$$
  P=s b_0 l,\qquad l\asymp_{\log} L_0/Z,\qquad
     \Omega=V^2/Z,\qquad P V^2\asymp_{\log}Y^2\Omega/W' .
$$
两对角及扣去低位双平凡来源连续谱后的主积分差，按 339 第 3 节控制为 $\lesssim W'$，因 $L_0\lesssim W'$。Mellin 模式乘到 $F_i$ 上。记
$$
             b=(l,v),\qquad b_s=(l,s),\qquad
                \sum_{l\asymp_{\log} L_0/Z} b b_s\lesssim L_0/Z .    \tag{5}
$$
末式由 $(s,v)=1$，按 $sv$ 的除数计数。无需对 $(l,s)>1$ 另付逐层长列大筛的代价。

## 3. 在交换后的层上估计两个逆元列

写 $E=V^{-2}\sum_f^{V,*}|\sum_n B_n R_f^{(P)}(n)|^2$，星号同 339。沿用该文式 (8) 的推导，取本原层 $C\mid P,\ D_0=P/C$，局部缩放给出 $b_1,b_2\mid D_0,\ Z_0\le1/D_0$。再对公因子 $u_1\asymp U$ 分块。令
$$
 I_i=Y/(b_i U),\quad D_i=d_* b_i u_1,\quad
 \mathcal U_{i,\pi}=(I_i R_0)^{-1/2}\sum_j
               F_i(b_i u_1 j/Y)\lambda_\pi(j) C_s(D_i j).
$$
非空块的 $I_i\gtrsim1$。按 [285 第 3 节](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的局部恒等式和三角不等式，需估计
$$
  Z_0\left(\frac1U\sum_{u_1\asymp U}
    \left[V^{-2}\sum_{\pi\ {\rm prim.}\ C}^{V,*}
        w_\pi|\mathcal U_{1,\pi}\mathcal U_{2,\pi}|^2\right]^{1/2}
        \right)^2.                                                  \tag{6}
$$

**公因子大时。** 按 $u_1 j$ 合并、用除数界和 (3)，在 $u_1$ 上平均的每列系数二范数平方至多
$$
         \lesssim (1+S b_i/(d_i Y))(1+R_0 d_i/S)\lesssim b_i,\qquad
                       d_i=(s,d_* b_i).
$$
展开后分别用 $d_i\lesssim X b_i,\ Y\gtrsim S,\ R_0 X\lesssim S$。对两列用 285 式 (5)。常数项用两列的平凡界 $R_0^2$，长度项在 $u_1$ 上用 Cauchy 及刚才的平均，故 (6) 至多
$$
      \lesssim X^2+ Z_0 b_1 b_2 I_1 I_2/(C V^2)
                 \lesssim X^2+W'/(\Omega U^2).                     \tag{7}
$$
当 $U^2 b X^2\ge W'$，此式已由 $b X^2(1+\Omega^{-1})$ 控制。

**公因子小时。** 设 $U^2 b X^2\le W'$。用 [338 式 (1)–(3)](338-small-denominators-in-the-inverse-twist.md)，其中 $(C,v)\le b$，参数 $D_i I_i\asymp d_*Y\lesssim S X$。两列均取对偶余项时，(6) 除以 $V$ 至多
$$
   \lesssim X^2+\frac{b^2 X^4}{P V^2}
             (1+C V^2 b_1 U/Y)(1+C V^2 b_2 U/Y).                   \tag{8}
$$
括号展开的常数项用 $P\gg S b$，给 $b X^4/S$。一次项用 $C b_i\le P$，且
$$
       b X^2 U/Y\le X\sqrt{bW'}/Y\lesssim X/\sqrt{S Z}
                      \lesssim(1+X^2/S)(1+\Omega),
$$
此处 $b\le l\lesssim Y^2/(SWZ)$。二次项用 $C^2 b_1 b_2\le P^2$，给 $b^2 X^4 U^2 P V^2/Y^2\lesssim b X^2\Omega$。因此 (7)、(8) 在各自范围对 $E$ 的贡献均至多
$$
                \lesssim V(1+\Omega+\Omega^{-1})\,b(X^2+X^4/S).
                                                                    \tag{9}
$$

**有极点时。** 本原层 $C$ 为平方。每个 $p\mid s,\ p\nmid l$ 只整除 $P$ 一次，因为 $s$ 平方自由且 $(b_0,s)=1$。故 $D_0\ge s/b_s$。两列都取极点时，按 338 式 (2) 及本原总权 $\lesssim V^2$，有
$$
               E_{\rm block}\lesssim \frac{I_1 I_2}{P R_0^2}
                                \lesssim\frac{W' Z}{R_0^2}.
$$
仅第一列取极点时用 338 的单列界，得
$$
 \begin{aligned}
   V^{-1} E_{\rm block}
    &\lesssim\frac{I_1}{D_0 R_0}
              \left[X+bX^2\left(\frac1{CV^2}+\frac1{I_2}\right)\right]\\
    &\lesssim (b_s+b) X^2/R_0 + b X^2 W'/(\Omega Y R_0).
 \end{aligned}                                                       \tag{10}
$$
用 $I_1/D_0\lesssim b_s X,\ I_1/(D_0 I_2)\le1$。交换两列相同。

由 (4)、(5)，对 $l$ 合计，(9)、(10) 至多给 $V(1+\Omega+\Omega^{-1})W'/Z$，双极点用 $L_0\lesssim R_0^2$，至多给 $W'$。乘回 $V^2$ 再乘 339 式 (5) 的核。$Z\ge1$ 时第一项在 $V\le\sqrt Z$ 的每块至多为 $\lesssim W'V/Z$，双极点至多为 $\lesssim W'V^2/Z$。其余高谱块和 $Z<1$ 时都由核衰减合计。这证明 (2)。

## 4. 回到原层

$C$ 现为 $Q=st$ 的本原层，$D_0=Q/C$。由 285 式 (6)，对每个 $D\mid D_0$ 要估计的列是
$$
       \sum_m a_{D,m}\lambda_\pi(m),\qquad
           a_{D,m}=\sqrt{D/(T R_0)}\,c_{Dm}.
$$
按除数界可先分开 $D$ 取第四矩。写 $N_D=\sum_m|a_{D,m}|^2$，$d=(D,s)$。由 (3)
$$
 N_D\lesssim \min\{R_0,(1+SD/(dT))(1+R_0 d/S)\}.
$$
特别有
$$
 \frac{N_D}{\sqrt D}\lesssim 1+\sqrt{S R_0/T},\qquad
 \frac{T N_D}{D S}\lesssim1+\frac{T}{DS}.                            \tag{11}
$$
第一式把乘积展开，两个含 $D/T$ 的项由 $\min(R_0, SD/T)\le\sqrt{S R_0 D/T}$ 控制，余下的 $\min(R_0,R_0 d/S)/\sqrt D\le R_0/\sqrt S\lesssim1$。第二式直接乘开，用 $R_0 T\lesssim S^2$。$T/D\le S$ 时按 285 式 (5) 取两列相同，每个 $C,D$ 的第四矩已含权 $1/D_0$，至多
$$
          \lesssim N_D^2(1/D_0+T^2/(D^2 Q))
                       \lesssim 1+S R_0/T.
$$
这给 (1) 的短列费用。

设 $T/D>S$，有 $D\lesssim X,\ N_D\lesssim1$。照 339 式 (12) 用本原 Hecke 乘法，公因子 $h$ 满足 $(h,C)=1$。$T/(D h)\le S$ 的全部项可合成一列，长度 $\lesssim S^2$，二范数 $\lesssim\sum_h\sum_i |a_{D,hi}|^2\lesssim1$，由除数界得到。故在每个原层的费用 $\lesssim1$。以下 $Y=T/(D h)>S$。在本原平方中，固定 $h$ 对应的卷积正是 (2) 的 $B_n$ 乘 $1/h$，此处取 $d_*=D h$。

将 $D=D_s b_0,\ D_s\mid s,\ b_0\mid t$。因为 $(s,t)=1$，分解唯一。固定 $D_s,b_0,h$ 后，$B_n$ 与 $t$ 无关。对这一步的平方和去掉 $(h,C)=1$ 和 $D\mid Q/C$，保留 $b_0\mid t$。照 348 第 3 节，把未缩放的本原向量提升到 $Q$。由 (2) 得
$$
   \sum_{t\asymp S,\ b_0\mid t}
      \left\langle \left|\sum_n B_n\lambda_\pi(n)\right|^2
                       \right\rangle_{Q}
              \lesssim W/b_0 .
$$
在二范数中恢复 $1/h$ 只付调和和。最后在平方和上对 $D_s\mid s$ 和 $b_0\lesssim X$ 求和，$\sum_{b_0\lesssim X} W/b_0\lesssim W$。这里使用的是每个原层的 $D$ 只有除数个，故**先在每层分开第四矩，再逐个 $b_0$ 合计**。至此 (1) 得证。

上述估计容许 $D$ 同时含 $s$ 和 $t$ 的素因子；若将所有 $b_0$ 一开始就放宽为 $t$ 无限制，(2) 右端的 $1/b_0$ 将丢失。层交换、连续谱及尖点变换仍为书面推导。
