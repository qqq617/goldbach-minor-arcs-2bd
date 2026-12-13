# 固定加性分母的第四矩

## 1. 从两份相同的相位得到的估计

本篇仍以 $\lesssim$ 允许任意预定的 $A^\epsilon$，沿用 [345](345-a-periodic-column-and-an-arbitrary-column.md) 的固定幂尺度、原谱高 $A^{o(1)}$ 及光滑约定。设 $q_0\asymp S,\ U\asymp S,\ g\ge1,\ (q_0,g)=(\lambda,g)=1$，且
$$
            g^4\lesssim S,\qquad 1/2\le X\lesssim g S.
$$
取共同的光滑权 $F_1,F_2$，令
$$
 c_n=\frac1X\sum_{ij=n}F_1(i/X) F_2(j/X)
                  \mathrm e_g(\lambda (i+j)).
$$
在层 $Q_u=q_0 u,\ u\asymp U$ 的平凡中心特征 Maaß 尖点谱上，$R_f$ 表示无穷远处的归一化 Fourier 系数。以下证明书面估计
$$
          \boxed{\displaystyle
           \sum_{u\asymp U}\sum_f
                     \left|\sum_n c_n R_f^{(Q_u)}(n)\right|^2
                      \lesssim S .}                                  \tag{1}
$$
$u$ 可先限制到任意子集，亦可有除数级的重数。两列均有光滑帽和同一既约分母，故可在换层后把两份连续谱极点都算出。仅将第二列按绝对值付费会在 345 式 (1) 的末项损失 $X^2/S^2$。

## 2. 换层后的极点

$\|c\|_2^2\lesssim1$ 由除数界给出。写 $Q=q_0 U,\ L_0=X^2/Q$。若 $L_0\le1$，用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4) 即得 (1)。以下用 345 第 4 节的交换，$l\asymp_{\log} L_0/Z,\ P=q_0l$，$Z$ 为几何参数，$V$ 为交换后的谱高。星号表示先扣去两来源均平凡的低位连续谱。只须证明
$$
 \begin{split}
    \sum_f^{V,*}\left|\sum_n c_n R_f^{(P)}(n)\right|^2
         \lesssim V^2(g,l)(1+g^2)
       +\frac{X^2}{P g^2}\sum_{\substack{d\mid g\\d^2\mid l}}d^2 .
 \end{split}                                                         \tag{2}
$$
相同估计允许 $c_n$ 乘 $n^{i\xi}$，实频按 345 第 2 节截断。

取本原层 $C\mid P$，$D_0=P/C$，用 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)。固定局部选择
$$
      D\mid D_0,\quad b_1,b_2\mid D,\quad b_1 b_2=D k k_2^2,\qquad
      Z_0=\frac{D k^{2\theta}}{D_0 b_1 b_2}\le D_0^{-1},\quad
      \theta=7/64 .
$$
对 $\mu(a)$ 的每个指标 $(a,CD)=1$，令
$$
   I_i=X/(b_i a),\quad g_i=g/(g,b_i a),\qquad
   \mathcal J_{i,\pi}=I_i^{-1/2}
      \sum_j F_i(j/I_i)\mathrm e_g(\lambda b_i a j)\lambda_\pi(j).
$$
用本原权 $w_\pi=|R_\pi(1)|^2$，在谱二范数中估计 $\mathcal J_{1,\pi}\mathcal J_{2,\pi}$，再乘 $\sqrt{Z_0}/a$。只看支撑非空的项。写 $\mathcal J_i=\mathcal V_i+\mathcal P_i$，两部分依次为 345 的对偶余项和极点。

* 对 $\mathcal V_1\mathcal J_2$ 用 345 式 (4)。去掉 $a^{-2}$ 后平方费用
$$
           \lesssim Z_0 V^2(g,l)(1+g^2 I_2/I_1)
                       \le V^2(g,l)(1+g^2)
$$
用 $Z_0 b_1\le1$。单列的 $\mathcal V_2$ 亦有界 $V^2(g,l)(1+g^2/I_2)$，在同一证明中取另一列只在 1 非零即可。
* 对 $\mathcal P_1\mathcal V_2$，极点仅在 $C=d^2,\ d\mid g_1$ 时可能存在，因 $(g,q_0)=1$ 有 $d^2\mid l$。由 [338 第 2 节](338-small-denominators-in-the-inverse-twist.md)，$|\mathcal P_1|^2\lesssim I_1 d/g_1^2\le I_1/d$。又
$$
       Z_0 I_1/d\le Xd/P\lesssim g,\qquad
                Z_0 I_1/(d I_2)\le1 .
$$
因此仍可用上行的最终界。以上两项在二范数上对 $a$ 只需调和和。
* 对 $\mathcal P_1\mathcal P_2$，有 $d\mid(g_1,g_2)$。保留两个真实分母。令 $B_i=(g,b_i),\ a_g=(a,g)$，因 $(a,D)=1$ 有
$$
         (g,b_i a)=B_i a_g,\qquad d B_i a_g\mid g .
$$
于是包括 $a^{-2}$ 的平方费用至多为
$$
 \begin{aligned}
  \frac{Z_0 I_1 I_2 d^2}{a^2g_1^2g_2^2}
   &\le\frac{X^2}{P}
       \frac{d^4 B_1^2 B_2^2 a_g^4}{g^4 b_1 b_2 a^4}
     \le\frac{X^2}{P}\frac{d^2}{g^2}\frac{a_g^2}{a^4}.
 \end{aligned}                                                       \tag{3}
$$
这里 $B_i^2/b_i\le B_i\le g/(d a_g)$。在二范数上 $\sum_a (a,g)/a^2\lesssim1$，按 $g$ 的除数求和即得。按 345 第 3 节，极点有效谱高内的本原总权 $\lesssim1$，极点接近时合并留数的界也一样。这证明 (2)。

在 $l$ 上合计，第一项给 $\lesssim V^2(1+g^2)L_0/Z$，而 $L_0(1+g^2)\lesssim g^4\lesssim S$。第二项利用 $P\asymp_{\log} X^2/(U Z)$ 及 $\sum_l\sum_{d\mid g,\,d^2\mid l}d^2\lesssim L_0/Z$，合计 $\lesssim U L_0/g^2\lesssim S$。乘 [286 式 (3)](286-averaging-over-one-prime-of-the-level.md) 的核后按 $Z,V$ 求和，前述扣除的主积分和对角同 345 第 4 节，得 (1)。

## 3. 原层含旧形式的第四矩

对 $C\mid Q_u,\ D_0=Q_u/C$，固定本原 Maaß 尖点表示 $\pi$。令 $\mathscr B(\pi,Q_u)$ 是它在层 $Q_u$ 的提升空间的任一正交规范基。用
$$
     \mathscr A_\pi(a;L)=
       \left(\frac{D_0}{w_\pi L}
               \sum_{\omega\in\mathscr B(\pi,Q_u)}
                   \left|\sum_n a_n R_\omega(n)\right|^2\right)^{1/2}.
                                                                    \tag{4}
$$
$L>0$ 是归一化参数。采用无穷远处或任何正合因子尖点均可，后者的算子在此空间上酉。基变换在整个空间上进行。下文
$$
             \langle T_\pi\rangle_{Q_u}
                   =\sum_{C\mid Q_u}\frac1{D_0}
                       \sum_{\pi\ {\rm prim.}\ C} w_\pi T_\pi .
$$
令 $a_j=F(j/J)\mathrm e_g(\lambda j)$，$1/2\le J\lesssim gS$，$F$ 共用。设实际层 $Q_u$ 的最小素因子至少为 $R\gg1$，记这些 $u$ 的任意子集为 $\mathscr U$。则
$$
     \boxed{\displaystyle
      \sum_{u\in\mathscr U}\langle\mathscr A_\pi(a;J)^4\rangle_{Q_u}
          \lesssim S+\#\mathscr U\,(1+g^2/R^2).}                    \tag{5}
$$

按 285 式 (6)，$\mathscr A_\pi$ 至多为下列各项之和乘允许小幂
$$
            \sqrt{D/J}\left|\sum_m a_{Dm}\lambda_\pi(m)\right|,
                     \qquad D\mid D_0 .
$$
$D>1$ 时用 285 式 (5) 取两列相同，归一化的系数二范数有界。乘回 $1/D_0$ 后每项第四矩 $\lesssim 1/D_0+J^2/(D^2 Q_u)\lesssim 1+g^2/R^2$，给 (5) 末项。

$D=1$ 时用本原 Hecke 乘法。令 $h$ 为两指标的公因子，$(h,C)=1$，有
$$
      J^{-1}\left(\sum_m a_m\lambda_\pi(m)\right)^2
        =\sum_{(h,C)=1}\frac1h
                 \sum_n c_{h,n}\lambda_\pi(n),\qquad
      c_{h,n}=\frac1{X_h}\sum_{ij=n}a_{hi}a_{hj},\quad X_h=J/h .
$$
在二范数中逐个 $h$ 估计。固定 $h$ 后可去掉 $(h,C)=1$ 的限制。把 $C$ 的每个未缩放向量升到 $Q_u$，范数平方的倍率为群指数 $\lesssim D_0$。由 Bessel 不等式，先固定 $C$ 再按除数合计，得到
$$
   \left\langle\left|\sum_n c_{h,n}\lambda_\pi(n)\right|^2
       \right\rangle_{Q_u}\lesssim
          \sum_f\left|\sum_n c_{h,n} R_f^{(Q_u)}(n)\right|^2.
$$
此时两相位的既约分母都是 $g'=g/(g,h)$，而 $X_h\lesssim g'S$。由 (1) 得合计 $\lesssim S$，$X_h<1/2$ 时支撑非空只需常数长度的普通大筛。恢复 $1/h$ 的调和和即得 (5)。

还记下两列同时使用时的逐层界。$a_n$ 只要求 $|a_n|\le1,\ n\asymp J$，另列 $b_m$ 支于 $m\ll T$。有
$$
 \boxed{\displaystyle
    \left\langle\mathscr A_\pi(a;J)^2\mathscr A_\pi(b;L)^2
          \right\rangle_{Q_u}
       \lesssim(1+JT/Q_u)\frac{\|b\|_2^2}{L}.}                      \tag{6}
$$
两列的缩放分别取 $D_1,D_2\mid D_0$，再用 285 式 (5)。代价
$$
       \lesssim \frac{D_2}{D_0}
          \left(1+\frac{JT}{D_1D_2 C}\right)
                \frac{\sum_m |b_{D_2m}|^2}{L}.
$$
用 $D_2\le D_0,\ D_1\ge1$ 即得。特别是 (5)、(6) 均无 $(j,Q_u)=1$ 的限制。
