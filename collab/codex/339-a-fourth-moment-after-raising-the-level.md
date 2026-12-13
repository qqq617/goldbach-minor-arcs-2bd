# 先提升到倍数层，再估逆元扭转的第四矩

## 1. 结论

沿用 [338](338-small-denominators-in-the-inverse-twist.md) 的光滑约定及 $\lesssim$。取 $S=N^2$，$s$ 为两枚不同的 $\asymp N$ 素数之积。$q_0$ 为 $s$ 乘一个至多固定对数幂的正整数。$p$ 为 $s$ 乘固定对数幂以内的正整数。取 $a\ne0$，$|a|$ 至多固定对数幂，$(v,p)=1,\ (v,s)=1$。置
$$
     C_p(m)=\sum_{0<|r|\lesssim R,\ (r,p)=1} z_r\,
                      \mathrm e_p(a m\overline{v r}),\qquad |z_r|\le1 .
$$
所有系数对 $t$ 共用。设
$$
    S^{1/4}\lesssim R\le N A^{-\epsilon_0},\qquad
    v R\lesssim X,\qquad X\lesssim R S^{1/4},\qquad X\le N A^{-\epsilon_0},
       \qquad S\lesssim T\lesssim S X                                 \tag{1}
$$
其中 $\epsilon_0>0$ 固定。若在 $S^{1/4}\lesssim R$ 中取小幂损失，外层目标精度须先固定。$J\lesssim S$，$J\ge1/2$。取任意 $\mathscr T\subset\{t:t\asymp S\}$，其中每个 $t$ 是两枚 $\asymp N$ 的素数之积，$(st,v)=1$。在层 $Q=q_0 t$ 的平凡乘子 Maaß 尖点谱，谱高至 $A^{o(1)}$，系数和算子如 [314 第 2 节](314-short-variance.md)。设 $\#\mathscr T\lesssim S/G,\ 1\le G\lesssim S$，则有书面估计
$$
 \boxed{\displaystyle
 \sum_{t\in\mathscr T}\frac1{J T R}
 \sum_f\left|\sum_{(j,Q)=1}\lambda_f(j)F(j/J)
                     \sum_m R_f^{(Q)}(m)H(m/T)C_p(m)\right|^2
 \lesssim\frac S G
        \left(\sqrt{\frac{G X^2}{N}}+\frac{R}{N}(1+T/S)\right).}       \tag{2}
$$
$F,H$ 是光滑权。$F$ 可逐层变化，$H$ 要共用。第二列的 $R_f$ 亦可取酉的正合因子算子变换后的系数，因为算子与层外 Hecke 算子交换。$G$ 较大时，直接把 $t$ 补到全长会使右端括号里出现 $G$。下文只对一份第四矩补到全长，另一份第四矩在原层上计算。

## 2. 两个逆元列的卷积

取整数 $d_*>0,\ d_*Y\lesssim S X,\ Y\gtrsim S$，取共同的光滑帽 $F_i$，定义
$$
    c_n=\frac1{Y R}\sum_{ij=n}
      F_1(i/Y)F_2(j/Y) C_p(d_* i) C_p(d_* j).
$$
若 $d_*$ 含 $s$ 的素因子，(1) 使 $d_*\lesssim X\ll N$ 矛盾，故 $(d_*,p)$ 至多固定对数幂。由完整加性正交及除数界 $\sum_n |c_n|^2\lesssim1$。较小对数因子导致的重合只计固定对数幂。将证
$$
 \boxed{\displaystyle
  \sum_{t\asymp S}\sum_f
        \left|\sum_n c_n R_f^{(q_0 t)}(n)\right|^2
      \lesssim W,\qquad W=N X^2 .}                                 \tag{3}
$$
此处 $t$ 为全体整数，允许先限制子集。注意 $S\lesssim W$。若 $W<S$，下文的 $W$ 一律改成 $\max(S,N X^2)$，相差至多允许的损失。

令 $L_*=W/S$。对 $h\asymp L_*$ 的每个正整数，层 $q_0t$ 上的标准正交系提升到层 $q_0 t h$，范数平方乘以群指数 $\le h\prod_{\ell\mid h}(1+1/\ell)\lesssim h$，无穷远处的 Fourier 系数不变。提升后仍是尖点形式，谱高不变。用 Bessel 不等式，再按 $h$ 的倒数求和，左边被
$$
                  \lesssim \sum_{u\asymp W}
                       \sum_f\left|\sum_n c_n R_f^{(q_0u)}(n)\right|^2
                                                                    \tag{4}
$$
控制，因为 $u=t h$ 只有除数个分解。即使 $L_*$ 有正幂，右边也没有再乘 $L_*$。这一步使换层后的两个估计在同一尺度上接合。

## 3. 交换层

记
$$
           L_0=\frac{Y^2}{S W}\lesssim N .
$$
$L_0\lesssim1$ 时 (4) 直接用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)。以下取 $Y^2\gtrsim S W$。按 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md)、[327 第 2 节](327-switching-only-the-inverse-twist.md) 在 (4) 用非负光滑大权，交换 $c=q_0 u l$ 的 $u,l$。写 $Z$ 为几何自变量的二进尺度，$P=q_0 l,\ l\asymp_{\log} L_0/Z$。新层谱高块为 $V$，记 $\Omega=V^2/Z$，有
$$
         P V^2\asymp_{\log}\frac{Y^2}W\Omega,\qquad
 H_Z(V)\lesssim
 \begin{cases}
   Z^{10}(1+V)^{-D},&Z\le1,\\
   Z^{-1}(1+V^2/Z)^{-D},&Z\ge1 .
 \end{cases}                                                        \tag{5}
$$
$D$ 可任意大。这里所用步骤对任意共同的 $\ell^2$ 有界系数成立。两层都在取绝对值以前扣去两来源平凡且 $|t_f|\le A^\delta$ 的连续谱。按 [005a](moments/005a-principal-eisenstein-mean.md) 及 286 式 (6)–(7)，连续积分主值换元后相同，只用 $\sum|c_m c_n|(m,n)\lesssim Y^2$，由按公因子分组和除数界即得。其离散误差在 $Z$ 块为 $\lesssim\min(Z^{10},Z^{-1})(L_0+W Z)$。两侧对角及原截断的费用合计 $\lesssim W$。$u$ 帽的 Mellin 分离只使 $c_n$ 附加 $n^{i\xi}$，可分给两个 $F_i$。这一步不对 Möbius 公因子给出任何预设的抵消。

若 $(s,l)>1$，层数 $\lesssim L_0/(Z N)$，直接在该层用一般谱大筛，费用 $\lesssim V^2+W Z$，可由 (5) 和 $L_0\lesssim N$ 合计成 $\lesssim W$。以下 $(s,l)=1$。设 $b=(v,P)$，因 $(v,s)=1$，有
$$
               \sum_{l\asymp_{\log}L_0/Z} b\lesssim L_0/Z .         \tag{6}
$$
只须对 $(v,l)$ 按除数求和，$q_0/s$ 至多固定对数幂。令 $E$ 表示新层所余全部谱在 $V$ 块的平方和除以 $V^2$，以下证明
$$
             E\lesssim [V(1+\Omega+\Omega^{-1})+Z]\,b X^2 .             \tag{7}
$$
由 (5)，$H_Z(V) V^3(1+\Omega+\Omega^{-1})/Z$ 可按两个二进参数合计。对 $Z\ge1$ 的最大块为 $O(Z^{-1/2})$，若 $V^2<Z$ 用 $V/Z$，若 $V^2>Z$ 用高谱衰减。新增 $Z$ 项的相应因子是 $H_Z(V)V^2$，在 $Z\ge1$ 时至多 $\lesssim\Omega(1+\Omega)^{-D}$，故也可合计。再由 $L_0 X^2\lesssim W$ 即得 (3)。

## 4. 本原层上的两种估计

取本原层 $C\mid P,\ D_0=P/C,\ D_1\mid D_0$。按 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 展开旧形式，固定
$$
 b_i\mid D_1,\quad B_0=b_1b_2=D_1 k k_2^2,\quad
 Z_0=\frac{D_1 k^{2\theta}}{D_0 B_0}\le\frac1{D_0}.
$$
特别有 $b_i\le D_0,\ B_0\le D_0^2$。在局部生成函数中除去 $D_1$ 的素因子后，剩下一个公因子 $u\asymp U,\ (u,C D_1)=1$，权为 $\mu(u)$。这里的 $u$ 与 (4) 的层因子无关。用
$$
 I_i=Y/(b_i U),\qquad D_i=d_* b_i u,\qquad
 \mathcal U_{i,\pi}=
   \frac1{\sqrt{I_i R}}
       \sum_j F_i(b_i u j/Y)\lambda_\pi(j) C_p(D_i j).
$$
即 338 式 (1)，其中 $D_i I_i\asymp d_*Y\lesssim S X$。只看非空的 $I_i\gtrsim1$。在二范数中对每个 $u$ 取三角不等式，平方后 $E$ 的该块至多为
$$
 Z_0\left(\frac1U\sum_{u\asymp U}
   \left[V^{-2}\sum_{\pi\,{\rm prim.}\ C}^{V,*} w_\pi
           |\mathcal U_{1,\pi}\mathcal U_{2,\pi}|^2\right]^{1/2}
            \right)^2                                               \tag{8}
$$
乘允许的小幂，因 $U^2 I_1 I_2=Y^2/B_0$。星号仍扣上述低位连续谱。生成函数等式与旧形式分解的使用不要求两列系数相互独立为随机变量，只须在固定 $u$ 后为两个单列的乘积。

**直接估计。** 有
$$
       \frac1U\sum_u \frac1{I_i R}
       \sum_{j\asymp I_i}|C_p(d_* b_i u j)|^2\lesssim b_i.
$$
按 $u j$ 合并并用除数界，再由加性正交。令 $g_i=(p,d_* b_i)\lesssim b_i$，完整周期长 $p/g_i$，每频率的重数至多 $O(1+R g_i/p)$ 乘允许的损失。故左边至多
$(1+p b_i/(g_iY))(1+R g_i/p)\lesssim b_i$。每个 $u$ 用 285 式 (5)，再对 $u$ 平均用 Cauchy，(8) 的长度项至多
$$
          Z_0 B_0 I_1 I_2/(C V^2)
                    \lesssim W/(\Omega U^2).
$$
大筛常数项用每列平凡的平方范数 $\lesssim R$，两列只费 $R^2\lesssim X^2$。两项可先用平方根的次可加性分开。因此
$$
                     E_{\rm block}\lesssim X^2+W/(\Omega U^2).       \tag{9}
$$
若 $U^2 b X^2\ge W$，已得 (7)。

**小分母估计。** 以下 $U^2 b X^2\le W$。先取 338 的两列余项，代入该文式 (3)。其中 $(C,v)\le b$。在 (8) 逐个 $u$ 使用，去掉一次 $V$ 后至多
$$
     \lesssim X^2+
       \frac{b^2 X^4}{P V^2}\,
             (1+C V^2 b_1 U/Y)(1+C V^2 b_2 U/Y).                   \tag{10}
$$
第二项括号展开如下。

* 常数项用 $P\gtrsim S b,\ X^2\lesssim S$，得 $\lesssim b X^2$。
* 一次项用 $b_i\le D_0$，至多 $\lesssim b^2 X^4 U/Y$。又 $b\lesssim l\lesssim Y^2/(S W Z)$，故
$$
                b X^2 U/Y\le X\sqrt{bW}/Y\lesssim X/\sqrt{S Z}
                     \lesssim 1+\Omega .
$$
* 二次项利用 $B_0\le D_0^2$，至多 $\lesssim b^2 X^4 U^2 P V^2/Y^2\lesssim b X^2\Omega$。

**连续谱极点。** 由于 $(l,s)=1$，可设 $(q_0/s,s)=1$，这对充分大的 $A$ 自动成立。连续谱本原层是平方，故 $D_0\ge s\gg S$。两份都是极点时，使用 338 式 (2)，对原层本原权用 $\sum_\pi^V w_\pi\lesssim V^2$ 即足够。贡献至多
$$
         \lesssim \frac{I_1 I_2}{D_0 C R^2}
          \lesssim \frac{W Z}{R^2}
          \lesssim X^2 Z.
$$
这里 $D_0 C=P\asymp_{\log}Y^2/(W Z)$，故 $Z$ 在分子。另有 $C=d^2$，$W=N X^2$，$R^2\gtrsim N$。只有第一列取极点时，用 338 式 (3) 单列版，除去一次 $V$ 的代价至多
$$
        \lesssim \frac{I_1}{D_0 R}
                     \left[X+b X^2\left(\frac1{C V^2}+\frac1{I_2}\right)\right].
$$
有 $I_1/D_0\lesssim X,\ I_1/(D_0 I_2)\le1$，而
$$
       \frac{I_1}{P V^2 R}\lesssim
          \frac W{\Omega R Y}
            \lesssim\frac{X}{\Omega R S^{1/4}}
            \lesssim\Omega^{-1}.
$$
末两步用 $Y^2\gtrsim S W$ 及 (1)。交换两列同样成立。这就证明 (7)，从而得到 (3)。

## 5. 在原层拆成两个第四矩

回到 (2)，先作 285 式 (6) 的旧形式分解。层 $Q=q_0 t$，本原层 $C\mid Q$，令 $D_0=Q/C$。记短列
$$
           P_\pi=J^{-1/2}\sum_{(j,Q)=1} F(j/J)\lambda_\pi(j).
$$
它在同一本原来源的旧空间上是标量。按 285 式 (6)，每层至多需估计
$$
 \sum_{C\mid Q}\sum_{D\mid D_0}\frac D{D_0}\sum_{\pi\,{\rm prim.}\ C}
  w_\pi |P_\pi|^2
      \left|\frac1{\sqrt{T R}}
             \sum_m H(Dm/T) C_p(Dm)\lambda_\pi(m)\right|^2.          \tag{11}
$$
省去的依旧是任意小幂。若 $D$ 含 $st$ 的素因子，则 $D\gg N$。按 285 式 (5)，用 $|C_p|\lesssim R$ 和 $D_0\ge D$，这部分每层至多
$$
          \lesssim \frac R{D_0}\left(1+\frac{J T}{D C}\right)
             \lesssim \frac R N(1+T/S).
$$
这给出 (2) 第二项。

其余 $D$ 均整除 $q_0/s$，至多固定对数幂，在 $t$ 和外固定。对 (11) 用 Cauchy。第一份第四矩在每个 $t$ 上分别估计，用 285 式 (5) 得
$$
      \sum_{C\mid Q}\frac1{D_0}\sum_{\pi\,{\rm prim.}\ C}
                      w_\pi |P_\pi|^4\lesssim1+J^2/Q\lesssim1 .
$$
合计 $\mathscr T$ 给 $\lesssim S/G$。第二份在全体 $t$ 上证明 $\lesssim W$ 即可。把其中 $(\sum_m)^2$ 用本原 Hecke 乘法展开，令 $h$ 为公因子标签，$a_m=H(Dm/T) C_p(Dm)/\sqrt{T R}$，则
$$
      \left(\sum_m a_m\lambda_\pi(m)\right)^2
       =\sum_{(h,C)=1}\sum_{i,j}a_{hi}a_{hj}\lambda_\pi(i j).         \tag{12}
$$

* 当 $T/(D h)\le S$ 时，合并后的长度 $\lesssim S^2$。对固定 $C$，全部这类 $h$ 合成的系数二范数至多
$$
          \lesssim \sum_h\sum_i|a_{hi}|^2\lesssim1 .
$$
第一步对每个乘积用除数界再对 $h$ 取三角不等式。第二步把 $h$ 看成 $m$ 的除数，$C_p(Dm)$ 在 $m\asymp T/D$ 上用加性正交，因 $D$ 至多对数幂、$T\gtrsim S$。普通单列谱大筛乘 $1/D_0$ 后，每层费用 $\lesssim1$，已够。
* 若 $Y=T/(D h)> S$，可以在二范数中逐个 $h$ 求和。此时取 $d_*=D h$，(12) 中固定 $h$ 的系数是 (3) 的 $c_n$ 乘 $1/(D h)$。在固定 $h$ 的平方和上先删去 $(h,C)=1$ 的限制。各本原层的无缩放向量提升到 $Q$ 后互相正交，指数 $[\Gamma_0(C):\Gamma_0(Q)]\lesssim D_0$，故
$$
 \sum_{C\mid Q}\frac1{D_0}
       \sum_{\pi\,{\rm prim.}\ C} w_\pi
          \left|\sum_n c_n\lambda_\pi(n)\right|^2
              \lesssim \sum_f\left|\sum_n c_n R_f^{(Q)}(n)\right|^2 .
$$
也可先对每个 $C$ 用无缩放的正交系，再乘 $\tau(Q)$。现在合计 $t$ 可用 (3)，在二范数中恢复 $1/(Dh)$ 后只需调和和界。

因此第二份第四矩合计 $\lesssim W$，(2) 中的第一项为 $\sqrt{(S/G) W}$。这里对 $m$ 从未要求与 $Q$ 互素。$h$ 的条件依赖本原层，故在第二行中先取范数再解除条件，不能把它一开始就从系数中删去。

有关谱公式、换层、连续谱和无穷估计的结论仍是书面推导。应用和有限复核见 [340](340-the-short-prime-and-the-upper-four-prime-range.md)。
