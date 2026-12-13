# 光滑列乘逆元列在稀疏层集上的二次矩

## 1. 新界

使用 [339 第 1 节](339-a-fourth-moment-after-raising-the-level.md) 的谱归一化与共同权约定。$S=N^2\ge A^{c_0}$，$c_0>0$ 固定。$s,t$ 各由两枚 $\asymp N$ 的素数组成，$s$ 固定，$q_0/s$、$p/s$ 为正整数，至多固定对数幂。$Q=q_0t$，$\mathscr T$ 是至多 $\lesssim S/G$ 个 $t$ 的任意集合。取
$$
 \begin{gathered}
  1\le G\lesssim R,\quad X=vR\lesssim N,\quad
  (v,p)=1,\quad 1/2\le J\lesssim S,\quad S\lesssim T\lesssim SX,\\
  C_p(i)=\sum_{\substack{0<|r|\lesssim R\\(r,p)=1}}
    z_r\,\mathrm e_p(\lambda i\overline{vr}),\qquad
     |z_r|\lesssim1,\quad 0<|\lambda|\lesssim1 .
 \end{gathered}
$$
$v,\lambda$ 是整数，$v>0$，它们及标签权均须对 $t$ 共用。$F,H$ 为正紧区间光滑权。照 [449](449-multiplicative-energy-of-rounded-inverses.md)，$\lesssim$ 允许任意预定小幂，输入中的伸缩、谱高及所需有限阶导数损失先取得足够小。对低位 Maaß 尖点谱，以下给出书面估计
$$
 \boxed{\displaystyle
 \frac GS\sum_{t\in\mathscr T}\frac1{J T R}
      \sum_f\left|\sum_{(j,Q)=1}\lambda_f(j)F(j/J)
                 \sum_i R_f^{(Q)}(i) H(i/T) C_p(i)\right|^2
              \lesssim \frac X R+\frac{X^2 R}S .}                  \tag{1}
$$
允许正合因子酉算子作用在 $R_f$ 上，理由同 339。$F,H$ 可按归一化坐标作共同 Fourier 展开，标量系数允许依赖层。谱上的共同导数界也可同样处理。与 [343 式 (1)](343-the-fourth-moment-with-a-common-divisor.md) 相比，右边没有 $\sqrt G$，代价是附加项 $X^2R/S$。下文使用 [Pascadi 命题 E、引理 H](https://arxiv.org/html/2404.04239v2#S3) 和 [005c 的测试函数及有限截断](moments/005c-a-test-function-for-switching.md)，均按书面输入计。

## 2. 先估没有单位限制的乘积列

为便于除掉 Hecke 公因子，先以 $\kappa$ 替代 $\lambda$，要求
$$
       0<|\kappa|T\lesssim p X,\qquad (p,\kappa)\lesssim1 .
$$
仍写 $C_p$ 表示改过分子的列。令 $e$ 为 $q_0$ 的任意固定正除数，$e\lesssim1$。先证把 (1) 绝对值内替换为
$$
          \sum_{i,j} H(i/T) C_p(i) F(j/J) R_f^{(Q)}(e i j)           \tag{2}
$$
后同界。该列除以 $\sqrt{J T R}$ 的系数二范数 $\lesssim1$。事实上 $i$ 的长度 $\gtrsim p$，分数模 1 的重合要求 $r$ 在模 $p/(p,\kappa)$ 的一类中，故按整周期正交
$$
                 \sum_{i\asymp T}|C_p(i)|^2\lesssim T R .
$$
再用 $ij$ 的除数界。对 $eJT\lesssim S^2$ 由引理 H 直接得到 (1) 右侧。

否则在层 $Q$、两尖点均为 $\infty$ 用 005c 式 (1) 的 $\Phi$。其同号变换在低位 Maaß 谱上有统一正下界，连续谱同号非负，全纯变换为零，整体符号按 005c 处理。以该文第 3 节的有限截断先保留有限多个几何块，按上述二范数每层至多另付 $\lesssim1$。几何项取模数 $c_{\rm old}=e c,\ c=(q_0/e)t\ell$。有
$$
          S(e i j,e k l;e c)=
                \frac{\varphi(e c)}{\varphi(c)}S(i j,k l;c),
$$
由模 $e c$ 的单位向模 $c$ 的满射及其纤维数即得，不要求 $(e,c)=1$。因此把分母换为 $c$ 后只多一个不超过 1 的非负权。几何项的一份为
$$
 \frac1{J T R c}\sum_{i,k,j,l} W(i/T,k/T,j/J,l/J)
 C_p(i)\overline{C_p(k)}
   \Phi(4\pi\sqrt{i k j l}/c)\, S(i j,k l;c).                       \tag{3}
$$
方向取共轭亦同。$\Phi$ 可带几何二进截断，帽的参数导数一致。按 005c 第 2 节的小自变量界，$c>A^\delta JT$ 可总计为任意负幂，$\delta>0$ 足够小后把 005c 的消零阶数取足够大。只需 $\ell\lesssim JT/S^2$。

## 3. 两个不同长度下的 Poisson

在 (3) 展开 Kloosterman 和，对 $j,l$ 用 Poisson，沿用 [354 第 2–3 节](354-a-determinant-after-two-fourier-transforms.md) 的计算，但两原始长度不同。写
$$
 \begin{gathered}
 Z=JT/c,\quad u\equiv\alpha i,\qquad w\equiv\bar\alpha k\bmod c,\qquad
 m=(u w-i k)/c,\quad \mu=m J/T,\\
 x=i/T,\quad y=k/T,\quad U=u/T,\quad V=w/T,\qquad
      y=(U V-\mu/Z)/x .
 \end{gathered}
$$
$u,w$ 可取全体带符号的整数。Poisson 的两个实积分给出 $J^2/Z$ 乘
$$
 Z\int W(x,y,a,b)\,\Phi(4\pi Z\sqrt{xyab})
                         \,\mathrm e\big(Z(Ua+Vb)\big)\,da\,db.
$$
模 $c$ 的单位 $\alpha$ 仍求和。因为 $J^2/(J T R c Z)=1/(T^2R)$，这正是 [452 式 (1)](452-nonzero-determinants-at-sparse-levels.md) 及 [451 第 1 节](451-zero-determinants-with-inverse-twists.md) 的归一化。用 354 式 (5) 时，先按显示的关系消掉 $y$，对 $x,U,V$ 在固定 $\mu,Z$ 下求导，再乘一个在原 $y$ 支撑上恒等于 1 的紧支帽。这给 452 所需的四元光滑延拓。$Z\ge1$ 时用该式即可。$A^{-\delta}\le Z<1$ 时直接对 $a,b$ 分部积分，$|U|,|V|$ 的长度至多多 $Z^{-1}$，并由 $\mu=Z(U V-xy)$ 同时截断 $\mu$。所需固定阶导数损失可用 005c 的小自变量任意高阶零点抵消。故只留
$$
         |u|,|w|\lesssim T,\qquad |m|\lesssim T/J
$$
及前述 $\ell$ 范围，合并尾为任意负幂。

令 $Y=T/S$。零行列式在每个 $t$ 的费用由 451 式 (1) 给出
$$
    \lesssim Y\left(\frac1R+\frac X{\sqrt T}\right)
         \lesssim X/R+X^{3/2}/\sqrt S .
$$
非零行列式满足 $\ell,m$ 两个截断长度乘积 $\lesssim Y^2$，对 $t$ 合计由 452 式 (2) 得到 $Y/R$ 加一项，其平方为
$$
 \begin{aligned}
   &\frac{Y^2(Y+G)}{S}(1+X/R^2)+
                       \frac{Y(Y+G) X^2R^2}{S^2}\\
   &\quad\lesssim \frac{X^3}S+\frac{X^4}{S R^2}
                     +\frac{X^4R^2}{S^2}
       \lesssim (X/R+X^2R/S)^2 .
 \end{aligned}
$$
用了 $G\lesssim R\le X,\ Y\lesssim X,\ X^2\lesssim S$，且 $X^{3/2}/\sqrt S$ 正是 $X/R$ 与 $X^2 R/S$ 的几何平均。这证明了 (2) 的断言。

## 4. 回到层外 Hecke 列

回到 $\lambda$。对 $(j,Q)=1$ 用
$$
       \lambda_f(j)R_f(i)=\sum_{h\mid (i,j)}R_f(ij/h^2).
$$
在 $h\ge\sqrt{JT}/S$ 部分，将位置 $ij/h^2$ 的全部系数先合并。合并后的二范数平方至多 $\lesssim J T R$。具体地，按 $h$ 的倒数用 Cauchy，定 $h$ 以 $i'j'$ 的除数界处理 $i=h i',\ j=h j'$。总共至多
$$
       \lesssim \sum_h h(J/h)
                    \sum_{i\asymp T,\ h\mid i}|C_p(i)|^2
                \lesssim J T R
$$
（此处 $C_p$ 已恢复原分子）。输出长度 $\lesssim S^2$，用引理 H，每层足够。

其余固定 $h$，$(h,Q)=1$，记 $J'=J/h,\ T'=T/h$，有 $T'\gtrsim S$。归一化改为 $\sqrt{J'T'R}$ 时二范数外带 $1/h$，故可调和求和。分子改为 $\kappa=\lambda h$，有 $|\kappa|T'\lesssim pX$，且 $(\kappa,p)\lesssim1$，因为 $s\mid Q$ 而 $p/s$ 至多对数幂。只在系数 $R_f(i'j')$ 上操作余下的 $(j',Q)=1$。

先去掉 $s t$ 的四枚大素因子限制。所加的 $j'$ 数目为 $\lesssim J'/N$，即使很短也由正倍数个数成立。按整周期的 $i'$ 列二范数再用引理 H，每层的归一平方费用
$$
               \lesssim (1+J'T'/S^2)/N\lesssim1 .
$$
保留 $(j',q_0/s)=1$，以 $e\mid q_0/s$ 作 Möbius 反演，$j'=e j''$。得到 (2)，其短长度改为 $J'/e$，归一化只会更省。对固定 $h,e$，允许只在 $(h,Q)=1$ 的 $t$ 子集上用第 2–3 节。由于 (1) 为真正的层平均二范数平方，合计 $e,h$ 时可先用三角不等式。这证得 (1)，不需对层内素数用层外乘法。

## 5. 复验

[SparseMixedMoment.lean](SparseMixedMoment.lean) 的五条局部定理核对 $\mu$、归一化、平方费用及 $h$ 的截断，依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[脚本](check_453.py) 精确比较 8,150 个 Kloosterman 完整相位直方图，含 5,900 个有非平凡提升的例子，另核对 22,176 组单位条件及 7,470 组平方费用。没有对 Kuznetsov、Poisson 或 (1) 作 Lean 形式化。
