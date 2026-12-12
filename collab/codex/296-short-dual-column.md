# 差值作尖点变换后，另一列仍短于内频率的情形

## 1. 目的和界

[004 的长整数因子估计](moments/004-the-long-integer-factor.md) 在第二次补全时，可以把两份 $e$ 的公因子和左边两份素数分开。补全频率有时远短于产生差值的两个内频率。这时只用逐层谱大筛即可处理 [283](283-voronoi-on-the-difference-of-two-frequencies.md) 给出的实际导子。下列引理允许构成差值的两数是合数，也允许短列有任意权。它不使用 285–287 的换层估计。

写 $A\ge2,\ \theta=7/64$，$\lesssim$ 允许任意固定 $A^\epsilon$ 损失。各参数及其倒数至多为 $A$ 的固定幂。取正整数 $r,s$，$Q=rs$ 平方自由，$(A,Q)=1$。取互素正整数 $t_1,t_2\asymp T$，$t_1 t_2\mid Q$，$Q\asymp TS$。设
$$
\begin{gathered}
 1\le T\lesssim S,\qquad 1\le H\lesssim S,\qquad
 1\le J_0\lesssim\min(H,T),\qquad K_0=C_0 H T,\\
 K_0^{2\theta}\lesssim H,\qquad
 \frac{J_0}{H}\left(1+\frac{J_0 H}{S}\right)^{2\theta}\lesssim 1 .
\end{gathered}                                                        \tag{1}
$$
$C_0$ 为足够大的固定常数。令 $1/2\le J\le J_0,\ 1/2\le K\le K_0$，$D=K_0/K$，$Z\asymp_{\log}\sqrt{KJ/(K_0J_0)}$，下标表示最多差固定对数幂。对 $k\ge1$，取
$$
 b_k=\chi(k/K)
 \sum_{\substack{h_1 t_2-h_2 t_1=\iota k\\h_1 h_2\ne0}}
                \psi_1(h_1/H)\psi_2(h_2/H),\qquad \iota=\pm1 .
$$
$\psi_i$ 在固定实紧区间光滑，$\chi$ 在固定正紧区间光滑，$\Phi$ 光滑支于 $x\asymp Z$，归一化各阶导数均只花固定对数幂。对任意 $|a_j|\le1$，有
$$
\boxed{\displaystyle
 \left|\sum_{j\asymp J,k\ge1}a_j b_k
  \sum_{(c,r)=1}\frac{\mathrm{Kl}(Ak\bar r,\pm j;sc)}{\sqrt r\,s c}
       \Phi\left(\frac{4\pi\sqrt{Akj}}{\sqrt r\,s c}\right)\right|
 \lesssim \sqrt{J_0}\,H
       \left(1+\frac{\sqrt A}{Q}\right)^{1/2}
       \left(1+\frac H T\right)^{1/2}.}                                \tag{2}
$$
这里 $c$ 取正整数，$\mathrm{Kl}(m,n;l)=\sum_{a\bmod l}^* \mathrm e_l(m\bar a+n a)$，$\mathrm e_l(z)=\exp(2\pi i z/l)$。估计一致于每层、每对 $t_i$。$S$ 是层除以一份约去公因子后的长度尺度，不要求 $H<T$。

## 2. 抽出平移与层内因子

按 [Pascadi 第 3 节式 (3.12)、引理 D、命题 E 及引理 G、H](https://arxiv.org/html/2404.04239#S3) 及 [moments/001 第 2 节](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)，在 $\infty,1/s$ 两尖点作同号或异号 Kuznetsov，前者放 $Ak$，后者放 $j$。$R_g$ 表示该文归一化系数，第二尖点等价于 $g|W_r$ 在 $\infty$。Bessel 权损失至多为
$$
                         \lesssim (D J_0/J)^\theta .                 \tag{3}
$$
谱高可截在任意小固定幂内。截断外按照 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 用 Bessel 微分方程对 $dx/x$ 积分反复分部，$Z\ll_{\log}1$，原列只需一般谱大筛。下文 $A^{o(1)}$ 的谱高截断均先选得足够小，使固定阶导数及截断代价可由预定的 $A^\epsilon$ 支付，再将各尾的分部积分次数选得充分大。

直线方程中每个 $k$ 至多有 $O(1+H/T)$ 组解，固定 $h_1$ 最多有 $O(1+K/T)$ 个 $h_2$。于是
$$
  \|b\|_2^2\lesssim H^2(1+H/T)(1/H+1/D),\qquad
       D^{2\theta}(1/H+1/D)\lesssim1.                                \tag{4}
$$
用层外 Hecke 关系
$$
 R_g(Ak)=\sum_{v\mid(A,k)}\mu(v)\lambda_g(A/v)R_g(k/v).
$$
连续谱及全纯谱满足 $|\lambda_g(A/v)|\le\tau(A/v)$，由 $K\lesssim Q,\ J\lesssim Q$，两列分别用引理 H 和 (4) 即足。连续谱可在相应的平方和中换到同时本征基，见 001。

对 Maaß 谱固定 $v\mid A$。写 $j=j_b j'$，$j_b\mid Q^\infty,\ (j',Q)=1$。在 $j\ll A^{O(1)}$ 下这样的 $j_b$ 只有 $A^{o(1)}$ 个。对每个 $\epsilon>0$，由 $\sum_{d\mid Q^\infty} d^{-\epsilon}=\prod_{p\mid Q}(1-p^{-\epsilon})^{-1}\ll_\epsilon Q^\epsilon$ 并减小 $\epsilon$ 即得。利用
$$
 \lambda_g(A/v)R_{g|W_r}(j)
     =R_{g|W_r}((A/v)j_b)\lambda_g(j')
$$
及层外特征值为实，复共轭情形一样。Cauchy 的第一份平方和由引理 G 至多
$$
  \lesssim 1+\sqrt{(A/v)j_b}\,(Q,j_b)^{1/2}/Q
                       \le j_b(1+\sqrt A/Q).
$$
它与第二份短列缩短至 $J'=J/j_b$ 正好相消。无需假设 $j$ 与层互素，也没有除旧形式的第一系数。只需在截断的 Maaß 谱上证明
$$
 \sum_g\left|
     \sum_{(j',Q)=1} a_{j_b j'}\lambda_g(j')
       \sum_{n\ge1} b_{vn} R_g(n)\right|^2
       \lesssim J' H^2(1+H/T)D^{-2\theta}.                           \tag{5}
$$
确实 $J(J_0/J)^{2\theta}\le J_0$。第一和只取 $j_b j'\asymp J$。

## 3. 保留乘积长度

记 $B=vD,\ Y=K/v\asymp HT/B$。若将 (5) 内第二列改为支于 $m\asymp W$ 的 $d_m R_{g|W_*}(\pm m)$ 之和，$W_*$ 表示固定的 Atkin–Lehner 变换，左端至多
$$
               \lesssim J'(1+J'W/Q)\|d\|_2^2 .                       \tag{6}
$$
这是 [287 式 (7)](287-the-spectral-bound-for-the-balanced-difference.md) 的计算。对层外 $j'$ 展开为指标 $j'm/l^2,\ l\mid(j',m)$；固定 $l$ 后用乘积的除数界，合计 $l$ 用 Cauchy 与除数界，合并列的二范数至多为两列二范数之积乘任意小幂。用引理 H。变换算子酉，反射允许负指标。这里 $a_{j_b j'}$ 不要求光滑。

若 $J' Y\le Q$，(6) 和 (4) 已得 (5)。否则
$$
            1\le D\le B\lesssim J'H/S\lesssim H.                     \tag{7}
$$
补入 $h_1 h_2=0$ 两轴。由 $(v,t_1t_2)=1$，每条轴在 $k=vn$ 上仅 $O(Y/T)$ 项，包含可能为空的情形。按 (6)，每轴费用除以 $J' H^2$ 至多
$$
 (1+J'Y/Q)Y/(T H^2)\lesssim 1/(B H)+J'/(S B^2)\lesssim 1/B .
$$
故轴可在变换后扣回。

由 $h_1\equiv\iota v n\overline{t_2}\bmod t_1$，对 $h_1$ 用 [283 式 (1)](283-voronoi-on-the-difference-of-two-frequencies.md) 的 Poisson。所得为
$$
 \frac H{t_1}\sum_{l\in\mathbb Z}
          \mathrm e_{t_1}(\iota l v\overline{t_2}n)\,
                    W_1(lH/t_1,n/Y).
$$
第二变量在正紧区间，第一变量及其导数有任意次衰减。对每个 $l$ 写约分后的分母为 $p=t_1/(l,t_1)$，允许 $p=1$。因 $Q$ 平方自由，$(p,Q/p)=1$。用 [283 式 (2)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md) 时，取 $C=Q,\ W_*=Q/p$。这些式子在本处允许合数 $p$。具体地，约分后的分子 $x$ 与 $p$ 互素，$x d W_*-b p=1$ 可解，$Q\mid pW_*$，故
$$
  W_*^{-1/2}\begin{pmatrix}xW_*&b\\pW_*&dW_*\end{pmatrix}
$$
为层 $Q$ 的 Atkin–Lehner 矩阵。相同 $p$ 时矩阵之比在 $\Gamma_0(Q)$。竖线映射 (3) 的导子为 $pQ$，Mellin 推导不要求 $p$ 素数。这里仅需尖点谱，无常数项。对偶长度及变换系数的尺度为
$$
                 M=p Q/Y\asymp p S B/H,\qquad
                     (H/T)\sqrt{Y/M}.                               \tag{8}
$$
此处谱高的平方放入任意小幂，实际变换的 $V^2$ 缩放和小参数界均按 283 式 (6) 处理。对偶块 $m\asymp W$ 令 $x_0=W/M\lesssim1$，另付 $\max(1,x_0^{-\theta})$。先对 $m/W$ 和 $lH/t_1$ 分离光滑权，提出依赖谱的系数后再用 (6)。这可由紧支 Fourier 级数逐块进行，归一化导数用 283 式 (6)，大 $|l|H/t_1$ 用任意次衰减。所有需要施行大筛的列均与谱形式无关。

## 4. 小对偶指标

以下费用均除以 $J'H^2$。$l=0$ 时取 $p=1$，按 (6)、(8) 有
$$
 \lesssim \frac{Y}{T^2}
       x_0^{1-2\theta}(1+J'Mx_0/Q)
 \lesssim \frac{H}{TB}+\frac{J'}{T^2}
 \lesssim (1+H/T)/B .
$$
最后用 $B\lesssim J'H/S,\ J'\lesssim T\lesssim S$。对数多个二进块只损任意小幂。

$l\ne0$ 时按 $p\mid t_1$ 分组。写 $l=(t_1/p)l'$，$(l',p)=1$，$0<|l'|\lesssim p/H$。在变换后的相位中
$$
   d\equiv \overline{\,\iota l' v\overline{t_2}\,(Q/p)\,}\pmod p .
$$
它是 $l'$ 的逆元乘固定单位。故对 $|u_{l'}|\le1$，由完整加性正交和平凡界，任意固定单位 $w_0\bmod p$ 都有
$$
 \sum_{m\asymp W}\left|\sum_{l'}u_{l'}
          \mathrm e_p(w_0 m\overline{l'})\right|^2
 \lesssim \min\big\{(W+p)p/H,\ W(p/H)^2\big\}.                       \tag{9}
$$
每个单位类的重数至多为任意小幂。若 $p=1$，各相位按 1 计；有非零项时必有 $H\lesssim1$，同样成立。

由 (6)、(8)、(9) 及 $p/T\ll1$ 得费用
$$
 \lesssim \frac1B x_0^{-2\theta}
        \left(1+\frac{J'pB}{TH}x_0\right)
        \min\big\{x_0+H/(S B),\ x_0 p/H\big\}
 \lesssim \frac1B+\frac{J'}H.                                       \tag{10}
$$
为核对最后一步，带 $J'$ 的项用 $x_0^{1-2\theta}\lesssim1,\ H\lesssim S$。常数项用 $\min(a+b,c)\le a+\min(b,c)$，再用
$$
 x_0^{-2\theta}\min(H/(S B), x_0p/H)
 \ \le\ (H/(S B))^{1-2\theta}(p/H)^{2\theta}
 \ \lesssim\ (H/S)^{1-4\theta}\lesssim1 .
$$
只用 (9) 的第一项会在最小的 $W$ 上多付费用。由 (7) 及 (1)，
$D^{2\theta}(B^{-1}+J'/H)\lesssim1$。所有 $p$ 有至多 $\tau(t_1)$ 个，所有 $v$ 有至多 $\tau(A)$ 个，故 (5) 和 (2) 成立。

## 5. 使用边界

* 变换中仅用 $t_1$ 上的可逆性和每个约分分母是 $Q$ 的整除且与补因子互素。若 $Q$ 非平方自由，但 $(t_1,Q/t_1)=1$ 且 $t_1$ 平方自由，证明也适用。下篇只需要上述平方自由版本。
* 允许两份 $t_i$ 各自是合数，仍须互素。相同的左素数会破坏这个条件，须另作估计。$H$ 比 $T$ 长时 (4) 中的 $1+H/T$ 必须保留。
* (1) 中真正需要短的量是 $J_0$。当 $J_0=S=T>H$ 时，本篇不能替代 [287](287-the-spectral-bound-for-the-balanced-difference.md)。这里也未对 $A$ 取平均。

[局部 Lean](ShortDualColumn.lean) 和 [复算脚本](check_296.py) 只检查有限等式、幂次记账及有理尺度，不验证无穷谱估计。应用见 [297](297-the-two-remaining-bands.md)。
