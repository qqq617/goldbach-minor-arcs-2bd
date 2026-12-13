# 层平均第四矩中的实线性相位

## 1. 目标

为 [419 第 5 节](419-the-sector-selected-by-the-two-right-primes.md) 的固定斜率扇形处理 $j$ 列。沿用 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的归一化。取 $S\ge A^{c_0}$，$c_0>0$ 固定，所有尺度在 $A$ 的固定幂内，$\lesssim$ 允许每个预定的小幂。固定素数 $s\asymp S$，对不同于 $s$ 的素数 $t\asymp S$ 求和。$Q=st$，在低位 Maaß 尖点谱上取平凡中心特征。令
$$
       a_j=W(j/J){\rm e}(\alpha j/S),\qquad
       \tfrac12\le J,\qquad B=1+J/S,\qquad B^5\lesssim S .
$$
$|\alpha|$ 位于固定正紧区间，允许任一符号，$W$ 光滑支于固定正紧区间。两者可依赖 $s$，须对 $t$ 共用。谱高及所需有限阶导数的上界为 $A^{o(1)}$。记 $C$ 为本原层，$D_0=Q/C$，$w_\pi=|R_\pi^{(C)}(1)|^2$，$\mathscr B(\pi,Q)$ 为本原来源 $\pi$ 在 $Q$ 的旧空间正交基。写
$$
 \mathscr A_\pi(a;J)^2=
   \frac{D_0}{w_\pi J}\sum_{\omega\in\mathscr B(\pi,Q)}
                   \left|\sum_j a_j R_\omega(j)\right|^2,\qquad
 \langle T_\pi\rangle_Q=
         \sum_{C\mid Q}\frac1{D_0}\sum_{\pi\ {\rm prim.}\ C}w_\pi T_\pi .
$$
用 [286](286-averaging-over-one-prime-of-the-level.md)、[345](345-a-periodic-column-and-an-arbitrary-column.md) 和 [348](348-fourth-moment-of-the-periodic-column.md) 的书面输入证明
$$
       \boxed{\displaystyle
            \sum_t\langle \mathscr A_\pi(a;J)^4\rangle_{st}
                               \lesssim S .}                          \tag{1}
$$
不要求 $(j,Q)=1$。$\alpha$ 无需是有理数。这个扩展只用一个共同实斜率，不适用于每个 $t$ 任意选一个新斜率。

## 2. 从第四矩换到乘积列

按 [285 式 (5)、(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)，各旧缩放 $D\mid D_0$ 的归一化列为
$$
          \sqrt{D/J}\sum_n a_{Dn}\lambda_\pi(n).
$$
$D>1$ 时 $D\gg S$，以两份同列用乘积大筛，含 $1/D_0$ 的第四矩
$\lesssim 1/D_0+J^2/(D^2 Q)\lesssim1$，故合计足够。

$D=1$ 时在本原层作 Hecke 乘法，平方后对每个公因子 $h,\ (h,C)=1$ 有 $1/h$ 乘
$$
 \sum_n c_n\lambda_\pi(n),\qquad
 c_n=\frac1X\sum_{ij=n}G_1(i/X)G_2(j/X),\quad
 X=J/h,\qquad G_i(y)=W_i(y){\rm e}(\alpha (J/S)y).
$$
可取 $W_1=W_2=W$。系数二范数 $\lesssim1$，支在 $n\asymp X^2$。外面用积分三角不等式支付调和和。对每个 $h$ 可在非负平方中放宽本原层的互素筛选，用 [348 第 3 节](348-fourth-moment-of-the-periodic-column.md) 的未缩放提升及 Bessel 不等式。只须估计
$$
          \sum_{t\asymp S}\sum_{\omega}
              \left|\sum_n c_n R_\omega^{(st)}(n)\right|^2
                                      \lesssim S .                   \tag{2}
$$
这里可放大至正整数 $t$，每个层取全体所需低位 Maaß 尖点谱。$X^2\lesssim S^2$ 时，直接用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)。以下设 $L_0=X^2/S^2>1$。尤其 $X\le BS,\ L_0\le B^2$。

按 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md) 和 [345 第 4 节](345-a-periodic-column-and-an-arbitrary-column.md) 作同号换层。原层截断、对角和两个低位平凡连续谱主积分的差，只用支撑及 $\|c\|_2\lesssim1$，合计 $\lesssim S+L_0$。特别地，这一步没有对 $G_i$ 求导。几何块 $Z$ 上，新层
$$
      P=s l,\qquad l\asymp L_0/Z .
$$
对谱高 $V\ge1$ 的倍块，待合计的是新层上 (2) 的单层谱平方和，乘
$$
 \mathscr K(Z,V)\lesssim
 \begin{cases}
    Z^{10}(1+V)^{-D'},& Z\le1,\\
    Z^{-1}(1+V^2/Z)^{-D'},& Z\ge1 .
 \end{cases}                                                       \tag{3}
$$
$D'$ 可任意大。包括全纯、Maaß 及连续谱，已经扣去低位两来源平凡的连续谱。允许 $c_n$ 乘 $n^{i\xi}$，$|\xi|\le A^{o(1)}$，两边的 Mellin 参数可先用 Cauchy 拆开。此处的 $V$ 是谱高，与 419 的数列长度无关。

## 3. 换层后只变换一列

重新在 $P$ 处记本原层为 $C$，$D_0=P/C$。依 [348 第 2 节](348-fourth-moment-of-the-periodic-column.md)、285 式 (6)–(9) 的局部展开，固定 $D\mid D_0,\ b_i\mid D$ 及其余局部标签，有
$$
    Z_0=\frac{D k^{2\theta}}{D_0 b_1 b_2}\le D_0^{-1},\quad
    b_1b_2=D k k_2^2,\quad k\mid(b_1,b_2),\quad\theta=7/64 .
$$
固定 Möbius 反演指标 $a$，$I_i=X/(b_i a)$。两份本原列为
$$
          \mathcal J_{i,\pi}
          =I_i^{-1/2}\sum_n G_i(n/I_i)(n/I_i)^{\mathrm i\xi}\lambda_\pi(n).
$$
此处幂指数中的 $\mathrm i$ 表示虚数单位。谱二范数内的乘积外有 $\sqrt{Z_0}/a$，其余外标量 $\lesssim1$。只算非空的支撑。写 $\mathcal J_i=\mathcal V_i+\mathcal P_i$，分别为函数方程的对偶余项和极点项。

下文用到的 Mellin 界如下。令 $M_i(z)$ 为 $G_i(y)y^{i\xi}$ 的 Mellin 变换。$\Re z$ 在固定紧区间时，
$$
   \sup_\tau\big(|M_i(\Re z+i\tau)|+|M_i'(\Re z+i\tau)|\big)
        \lesssim B^{-1/2},\qquad
   \int_{\mathbb R}|M_i(1/2+i\tau)|\,d\tau\lesssim B^{1/2}.          \tag{4}
$$
改取变量 $\log y$，相位的二阶导数在支撑上模长 $\asymp B$（$B\ge2$），带一次 $\log y$ 也不改变二阶导数估计。$|\tau+\xi|$ 大于 $B$ 的足够大倍数时，反复分部积分给任意次衰减。若 $B$ 大，$|\tau+\xi|$ 小于 $B$ 的充分小倍数也同样。$B\le2$ 时用普通光滑估计。这证明 (4)。

照 [338 第 2–4 节](338-small-denominators-in-the-inverse-twist.md)、[345 式 (4)](345-a-periodic-column-and-an-arbitrary-column.md) 的既约分母 1 情形，只变换第一列，保留第二列的原权。这里没有有限处的加性相位。对偶长度至多
$$
                      \lesssim C(V+B)^2/I_1 .                       \tag{5}
$$
具体地，在 Mellin 积分取函数方程，导子 $C$。截断后的 $\tau$ 范围 $\lesssim B$，Gamma 比在中心线上模长有界，向对偶级数绝对收敛一侧移任意固定距离时由 Stirling 界付 $(V+B)^{2}$ 的相应幂。因此对偶列在 (5) 以上可按任意小幂加长后截断。对留下的有限列回到中心线，每一 $\tau$ 的系数除外标量外为 $n^{-1/2+i\tau}$ 或其共轭，二范数 $\lesssim1$。根数、Gamma 比及权的纯虚幂均在列外。这一回移针对有限对偶多项式，取对偶变量向右移后的竖线与中心线之间，Gamma 比在那里没有极点。由 (4) 的积分三角不等式，平方多付 $B$。以 285 式 (5) 乘尚未变换的列，得
$$
 \begin{split}
  Z_0\sum_\pi^V w_\pi|\mathcal V_1\mathcal J_2|^2
   &\lesssim Z_0 B\left(V^2+(V+B)^2 I_2/I_1\right)
    \lesssim V^2 B^3 .                                             \tag{6}
 \end{split}
$$
最后用 $Z_0 b_1\le1$。第二列单独变换的平方费用至多
$B(V^2+(V+B)^2/I_2)\lesssim V^2 B^3$。这里尚未付 $a^{-2}$。

## 4. 极点所在的谱高

分母 1 的极点仅来自 $C=1$ 的平凡连续谱。按 338 第 2 节的留数计算，乘上 (4)，有
$$
       |\mathcal P_i|^2\lesssim I_i/B,\qquad
                 B\lesssim V\lesssim B                              \tag{7}
$$
以外可按任意固定幂精度忽略。确切地，对每个预先给定的小 $\epsilon>0$，在 $V<B A^{-\epsilon}$ 或 $V>B A^\epsilon$ 时取足够多次分部积分。两极点接近时合并后用导数界，$I_i^{it}$ 求导只损对数。低位的平凡连续谱本已扣去，这里也可对其以外的子集应用同一上界。

在 $\mathcal P_1\mathcal V_2$ 项，$Z_0|\mathcal P_1|^2\lesssim X/(P B)\lesssim1$，所以其平方费用也至多 $V^2 B^3$。对 $\mathcal P_1\mathcal P_2$ 保留两份 (7)。由 [Pascadi 引理 G](https://arxiv.org/html/2404.04239#S3.SS4) 的指标 1 估计，本原谱总权至多 $\lesssim V^2$。于是
$$
          Z_0\sum_{\pi}^V w_\pi|\mathcal P_1\mathcal P_2|^2
                    \lesssim \frac{X^2 V^2}{P B^2}.                 \tag{8}
$$
(3) 一致满足 $\mathscr K(Z,V)V^2\lesssim1$。所以每一层对 (8) 最多只花 $\lesssim X^2/(P B^2)$，无需把 $V$ 当成有界。三种乘积来自
$\mathcal J_1\mathcal J_2=\mathcal V_1\mathcal J_2+\mathcal P_1\mathcal V_2+\mathcal P_1\mathcal P_2$。二范数内合计 $1/a$ 只费调和和。

固定 $Z$，(6) 及单极点项乘 (3) 后按 $l$ 总计
$$
       \lesssim B^3 L_0\le B^5\lesssim S .
$$
确实 $Z\ge1$ 时 $l$ 的数目 $\ll L_0/Z$，而 $Z<1$ 时 (3) 另有 $Z^{10}$。双极点项用
$$
       \sum_{l\asymp L_0/Z}\frac{X^2}{s l B^2}
                  \lesssim \frac{X^2}{S B^2}\le S .
$$
合计二进 $Z,V$ 就得到 (2)，故有 (1)。这里的余量来自换层后的块数和对偶长度，原来的 $j$ 并没有截在 $S$。

## 5. 局部复验

运行 `python -B -X utf8 collab/codex/check_420.py`。[脚本](check_420.py) 独立比较 48 组带相位的 Hecke 乘积与抽公因子后的表示，共 11,260 个合并指标。另验 64,608 组换层后的费用及 [419](419-the-sector-selected-by-the-two-right-primes.md) 整盒的 $5f-x$。锁定 Lean 4.36.0 下 [ArchimedeanFourth.lean](ArchimedeanFourth.lean) 的 8 条局部定理通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。只检查列的缩放、核的上界及费用合计，未形式化函数方程、换层和 (1)。
