# 周期列逐层第四矩的对数版本

## 1. 临界格需要的范围

设 $A$ 充分大，$L=\log(2A)$，$Q,g\ge1$ 为 $A$ 的固定幂以内的整数，
$$
  (g,Q)=(\lambda,g)=1,\qquad
               g^3 Q^{-25/64}\le A^{-.01},\qquad
              1/2\le J\le B g\sqrt Q,\quad 2\le B\le A .
$$
取 $a_j=F(j/J)\mathrm e_g(\lambda j)$，$F$ 为支于固定正紧区间的光滑帽。用 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的全旧空间归一化，取 Maaß 及全纯尖点谱至高度或权 $B$。则有固定 $C,j_0$ 使
$$
 \boxed{\displaystyle
       \langle\mathscr A_\pi(a;J)^4\rangle_Q
             \ll (B L\,\tau(g)\tau(Q))^C\|F\|_{C^{j_0}}^4 .}        \tag{1}
$$
证明以 [359](359-the-periodic-fourth-moment-at-one-level.md) 为基础。这里保留 $\tau(g)$，以后按差值的除数矩求和。需要仔细处理的是零行列式和第二次 Poisson 的双零轴。

先设 $\|F_i\|_{C^{j_0}}\le1$，$1/2\le X\le B g\sqrt Q$，考虑
$$
       c_n=X^{-1}\sum_{ij=n}F_1(i/X)F_2(j/X)
                      \mathrm e_g(\lambda(i+j)).
$$
将 (1) 的左端先换成全层 $\mathcal S_{\le B}(Q,c)$，右端去掉光滑范数。因 $\tau(ij)\le\tau(i)\tau(j)$，$\|c\|_2^2\ll L^2$。$X\le\sqrt Q$ 或 $g=1$ 直接用 [371 式 (1)](371-a-quantitative-trace-bound-at-the-original-level.md)。以下取 $X>\sqrt Q,\ g\ge2$，应用该文式 (2)。由小参数的高阶消失，可先丢弃 $Z=X^2/c<A^{-\epsilon_1}$ 的模数，$c=Qv_{\rm out}$，这里 $\epsilon_1>0$ 取足够小的固定数，消失阶数随后取大。具体地，对各 $c$ 用 $|S(m,n;c)|\le c$ 及 $\|c_n\|_1\ll X$ 即可。

## 2. 有余量的部分

在 $v_{\rm out}\asymp Y$ 的块上用 [354 式 (3)–(5)](354-a-determinant-after-two-fourier-transforms.md)。按 371 提出的 $B$ 固定幂以外，在 $Z\ge1$ 有该文的所有所需有限阶 Schwartz 界，常数固定。$Z<1$ 时，对 $R,S_1,\mu$ 的衰减和各参数导数可另带任意预定的 $Z^{b_0}$。这是因为两次分部中出现的任意固定幂 $Z^{-1}$ 都能用 371 的小参数消失支付。更明确地，第一次二维积分的线性频率是 $ZR,ZS_1$，$y=(RS_1-\mu/Z)/x$ 在紧集内，故 $|\mu|\ll Z(1+|R S_1|)$。先给定导数与衰减阶数再令核在零点有足够高阶消失。对第二次 Fourier 变换和有限阶参数导数同样成立。下文在 $0<Z<1$ 至少保留 $Z^3$。

三个指标非零时，359 第 2 节给出的界为
$$
              \ll B^{C} A^{.005}g^3 Q^{-25/64}.                    \tag{2}
$$
说明损失的选择。按 [358 式 (8)–(9)](358-keeping-the-unit-ratio-at-the-common-primes.md) 的三段有效长度截在 $A^{\epsilon_2}$ 倍以内，$\epsilon_2$ 是任意充分小的正数。Schwartz 衰减阶数只须有限。359 中的代换以及 [356 式 (8)–(9)](356-the-coprime-geometric-moduli-of-the-periodic-fourth-moment.md) 的分段线性计算仍适用，其尺度条件 $Y Z\le g^2$ 变为 $YZ\le B^2 g^2$。把不等式的指数先统一乘 $\log g$，所用的上界至多增加 $O(\log B+(\epsilon_1+\epsilon_2)\log A+1)$。例如超过 2 的 $m,n$ 及超过 $2+d_*-b_*$ 的 $j$ 均可截回上界，$w$ 按其限制相应缩小，分段线性式的变化至多常数倍的同一误差。$h+v$ 的溢出及 $z<0$ 同理，减小 $h,v$ 不破坏最后一个和约束。$\theta=7/64$ 固定。所有除数估计及 357 中的任意小幂再取足够小即可。若 $g$ 有界，可直接用 371 式 (1)。

仅一个轴为零时，359 第 4 节的 $g/\sqrt Q$ 同样可乘 $B^C A^{.005}$，因 $Y\ll B^2 g^2 A^{\epsilon_1}$ 且 $X^2\asymp QY Z$。两处都有固定幂余量。

## 3. 零行列式

沿用 359 第 3 节。必须 $g\mid v_{\rm out}$，写 $c=g C_1$。对 $D\mid C_1$ 记 $r=R/D,\ s=S/D$，两者为非零整数。已知
$$
                 r-s\equiv\lambda C_1/D\pmod g,\qquad
                         (i/D)(k/D)=r s .
$$
容许比例的个数至多 $D$。因正因子对的数目至多
$\tau(|r|)\tau(|s|)\le(\tau(|r|)^2+\tau(|s|)^2)/2$，先固定带权的那个变量，另一个只数同余类。以 $M\ge1$ 遍历二进数，$|r|,|s|\le M X/D$，当 $M=1$ 以外时还要求较大者超过 $MX/(2D)$。用第 2 节的衰减及除数均值，这一段至多
$$
      \ll L^{O(1)} M^{-6}\min(1,Z^3)
              \frac{D}{X^2}\frac{M X}D
                      \left(1+\frac{M X}{Dg}\right).
$$
在原标签上只需取 $M\le A^{O(1)}$，或以 $L+\log(2M)$ 计均值再用衰减。对 $D,M$ 合计给
$$
             \ll L^{O(1)}\tau(c)\min(1,Z^3)(1/X+1/g).               \tag{3}
$$
这里 $|r|,|s|$ 非零使 $MX/D<1$ 的块自动为空。

## 4. 双零轴与模数求和

按 359 式 (4) 及相邻的 $I$ 变差论证，只有 $g\mid v_{\rm out}$ 时需要处理。各 $c$ 上 $D,b,d,a_0$ 选择数至多 $\tau(c)^4$。$1-(d\alpha/b)^2\equiv0\bmod g$ 的单位类至多 $2\tau(g)$ 个，其余类的几何级数费用为 $O(g)$。写 $\mathcal I=X/(D b a_0 a_1)$，不计前面已有的 $B$ 的幂、$\min(1,Z^3)$ 和除数对数因子。对每个非零 $m$ 有衰减
$(1+|m|\Delta a_1/g)^{-4}$。因此只须估
$$
      \frac1{d X g}\sum_{a_1\ll X}
            \frac{g}{\Delta a_1}\left(\frac{\mathcal I}g+g\right)
                 \ll L(1/g+g/X).
$$
这里 $a_1\ll X$ 来自 $D b a_0 a_1 I\asymp X,\ I\ge1$。恢复因子后，每个这样的 $c$ 的费用为
$$
          \ll (B L\tau(c)\tau(g))^{C}\min(1,Z^3)(1/g+g/X).           \tag{4}
$$
在 (3) 和 (4) 中按 $v_{\rm out}=g u$ 合计，
$$
       \sum_{u\asymp Y/g}\tau(Q g u)^C
                        \ll(L\tau(Q)\tau(g))^{O(1)} Y/g .
$$
乘上的两个尺度因子是
$$
       \min(1,Z^3)\frac{Y}{g^2}\ll B^2,\qquad
       \min(1,Z^3)\frac Y X\ll B g/\sqrt Q .
$$
故全部特殊项可按 (1) 支付。注意 (4) 若在 $I$ 上直接取绝对值，就不再有这里的 $1/g$。

## 5. 恢复旧空间

现在用 [372 第 2 节](372-the-cost-of-two-residues-with-a-squarefree-divisor.md) 及 359 第 5 节。每个 $D\mid Q/C_0$ 上，公因子为 $h_1$ 时的列长 $X=J/(D h_1)$，既约分母
$$
                 g_1=g/(g,D h_1),\qquad
            X\le B g_1\sqrt Q,\qquad \tau(g_1)\le\tau(g).
$$
只要列非空而 $X<1/2$ 时，$X$ 仍有固定正下界，直接用普通大筛。提升未缩放的本原向量只付 [371 第 3 节](371-a-quantitative-trace-bound-at-the-original-level.md) 的指数，$h_1$ 在二范数中按 $1/h_1$ 求和。本原层及缩放的选择至多 $\tau(Q)^2$，因此得到 (1)。这里 $j_0$ 只需取到前面的测试、Poisson 变换和 357 估计所用的有限阶数。
