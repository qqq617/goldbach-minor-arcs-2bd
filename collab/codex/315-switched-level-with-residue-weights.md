# 半素数层因子及带周期权的两列

## 1. 换层后需要的估计

本文给出 [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的一个变体。目标是在 [286](286-averaging-over-one-prime-of-the-level.md) 的第一次层平均中保留一条小模数的同余。新的困难有三处。一个层因子已经是两枚素数之积，光滑列还乘了周期权，连续谱中原来相消的部分需要直接估计。以下是书面推导。

采用 285 的归一化和 $\lesssim$，后者允许对任意固定 $\epsilon>0$ 损失 $A^\epsilon$。固定大尺度 $S\ge A^{c_0}$，$c_0>0$ 固定，各尺度及倒数为 $A$ 的有界幂。用 $\ll_a^*$ 表示另允许 $a^{C_1}$，其中 $C_1$ 为**绝对有界的固定数，与 $\epsilon$ 无关**。所有涉及 $a$ 的损失均在放入大尺度之前说明。设
$$
\begin{gathered}
 a\text{ 为奇素数},\quad a\le S^{.001},\qquad
 s=p_1p_2\asymp S,\quad p_1\ne p_2\text{ 为素数},\quad p_i\ge S^{.47},\\
 S^{.36}\le R\le S^{.502},\qquad R\le S^{.002}\min p_i,\qquad
 1/2\le X\lesssim a S,\quad S/a\lesssim Y\lesssim a S^2,\\
 N=XY,\quad P=a^i s l,\quad i=0,1,2,\quad l\in\mathbb Z_{\ge1},
 \qquad Z=N/(S^2 l),\quad \Omega=V^2/Z .
\end{gathered}
$$
$N$ 只在本文表示两个指标长度的积。取 $(w,s)=1$，$|u_r|\le1$，$F,G$ 归一化光滑，支于正紧区间，$B$ 为以 $a$ 为周期的任意模至多 1 的函数。定义
$$
 C_s(m)=\sum_{\substack{0<|r|\lesssim R\\(r,s)=1}}
    u_r\,{\rm e}_s(wm\bar r),\qquad
 c_n=\frac1{\sqrt{XYR}}\sum_{jm=n} F(j/X)B(j)G(m/Y)C_s(m).
$$
$r$ 的截断只容许任意小的固定幂，按 285 的约定在取 $\epsilon$ 后选择。可给 $c_n$ 乘 $n^{i\xi}$，$\xi$ 的截断和光滑导数按 285。令 $b=1$ 或 $a$。层 $P$ 取任意由模 $a$ 的偶特征诱导的乘子，含平凡乘子。对所有 Maaß、全纯、连续谱，在 285 的谱高块 $V$ 上考虑
$$
                  \mathscr E=\sum_g^V\left|\sum_n c_n R_g(bn)\right|^2 .
$$
记 $\mathcal U=1+S/X,\ \mathcal V=1+SR/Y$。我们将证
$$
 \boxed{\displaystyle
 \mathscr E\ll_a^* V^2(1+\Omega+\Omega^{-1})
 \left[S^{.26}\mathcal U\mathcal V+
       \mathbf1_{(s,l)>1}S^{.002}\mathcal U\,Y/S\right]
          +\mathbf1_{V\ll A^\delta}\, S^{-.02}\mathcal V\,\frac{N}{P}.}       \tag{1}
$$
$\delta>0$ 可以任意小，先取它再把光滑权的附加参数截在更小的幂内。右边最后一项也允许同一个 $\ll_a^*$。在 $\lesssim$ 或 $\ll_a^*$ 中出现固定次的 $A^\delta$ 按上述次序计入 $A^\epsilon$。$\mathcal V$ 在低连续谱上很有用。没有要求 $l$ 与 $a$ 互素。

## 2. 本原系数与两次变换

下述外部输入和 285 一样按谱大筛的归一化使用。

* [Drappeau 引理 4.5、命题 4.7](https://arxiv.org/pdf/1504.05549#page=12) 允许奇异尖点和 Dirichlet 乘子。仅用偶特征，$\infty$ 的大筛代价是 $\lesssim V^2+\sqrt a\,L_1/C$，$C$ 为本原层，$L_1$ 为长度。平凡乘子按导子 1 处理。用 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3) 和 [Young 第 8–9 节](https://arxiv.org/pdf/1710.03624#page=20) 在 $C\mid P$ 作旧形式分解。记 $w_\pi=|R_\pi(1)|^2$ 用本原层范数，$D_0=P/C$。按 285 式 (6)，每个本原表示的费用以
$$
       \lesssim w_\pi\sum_{D\mid D_0}\frac D{D_0}
           \left|\sum_{D\mid bn} c_n \lambda_\pi(bn/D)\right|^2          \tag{2}
$$
为界。这里及下文 $D\mid bn$ 的内和是对 $n$ 求和。用 $\theta=7/64$。本原系数满足 $|\lambda_\pi(u)|\lesssim u^\theta$，非本原层上不使用这种逐点比较。归一化旧向量的系数界在非平凡乘子下也只损任意小幂，局部正交时的二次项改为中心特征，模至多 1。连续谱用两本原特征导子的积作为 $C$。
* 若 $b=a,\ a\mid D$，把 $D$ 换成 $D/a$。若 $b=a,\ a\nmid D$，用 $\lambda_\pi(a n')=\lambda_\pi(a)\lambda_\pi(n')-\omega_\pi(a)\mathbf1_{a\mid n'}\lambda_\pi(n'/a)$，$\omega_\pi$ 在 $C$ 的非单位上延为 0。第二项存在时 $a\nmid C$，故 $aD\mid D_0$。这样只须在 (2) 中估 $b=1$，至多损 $a^{O(1)}$。
* 在 285 式 (7) 的生成函数中将 $\epsilon_p$ 改为 $\omega_\pi(p)$。$p\nmid D$ 处为 $1-\omega_\pi(p) X_1X_2$。于是仍有该文式 (8)，即
$$
 B_0=b_1 b_2=D k k_2^2,\qquad b_1,b_2\mid D,\qquad k\mid(b_1,b_2).
$$
原式 (9) 的公除数改记为 $u\sim U$，$(u,CD)=1$。其系数含 $\mu(u)\omega_\pi(u)$，对同一 $C$ 共用。原来两列的指标为 $b_1u j,b_2u m$，$B(b_1u j)$ 只需先按 $u\bmod a$ 分开。记
$$
 I=X/(b_1 U),\qquad T=Y/(b_2 U),\qquad
 Z_0=D k^{2\theta}/(D_0 B_0)\le1/D_0.
$$
以下 $I,T$ 均至少为固定正常数，空和略去。对每组 $C,D,b_i,k,k_2,U$，将 (2) 连同全部归一化及 $k^{2\theta}$、除以 $V^2$ 后称为费用 $E$。两列本原系数的乘积用 285 式 (5)，允许一个固定的 $a$ 幂。Hecke 公因子项带 $\omega_\pi$，同一块内是固定权。

这里详列初等变换的改动，以免在坏素数的幂上作层外乘法。以下先去掉两本原来源特征的导子都整除 $a$ 且 $|t|\le A^\delta$ 的连续谱，留给第 5 节。

**第一列。** $B(b_1 u j)$ 展成常数和模 $a$ 的乘性特征，单位类用正交，$a\mid j$ 的指标用 $1-\mathbf1_{(j,a)=1}$。至多 $O(a)$ 项。对扭转 $\eta$ 用本原 $\pi\otimes\eta$，并从其 Euler 积中删去 $a$ 因子。删去操作是次数至多 2 的多项式，故至多三种长度 $I/a^e,\ 0\le e\le2$。不带扭转的常数项直接用原列。[Corbett 定理 2.6 和推论 2.9](https://arxiv.org/pdf/1706.04988#page=4) 给出扭转与反向扭转的导子比在 $[a^{-2},a^2]$ 内，其他素数的导子不动。按 [283 式 (4)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md) 的 Mellin 证明用标准函数方程，第一列变为对偶列。其长度和归一化前因子，允许乘除固定的 $a$ 幂，分别为
$$
                    I_*=\frac{CV^2}I,\qquad \sqrt{I/I_*}.
$$
对偶系数在 $a$ 外是 $\overline{\lambda_\pi(j')}\bar\eta(j')$。若需换回 $\lambda_\pi$，在 $a$ 外用 $\overline{\lambda_\pi(n)}=\overline{\omega(n)}\lambda_\pi(n)$，这里 $\omega$ 用中心特征的本原 Dirichlet 特征值。对 $p\mid C,\ p\ne a$ 此式由局部无分歧中心特征下的 Steinberg 系数或零系数得到。把 $a^e\Vert j'$ 取出，付 $a^{e\theta}$，剩下列的长度缩短 $a^e$。在谱大筛二范数平方中带来 $a^{-e(1-2\theta)}$，可求和。此处先按完整 $j'$ 的二进尺度估变换权，再取出素数幂。变换中导子、无穷位的奇偶以及 Euler 因子可能随表示改变，先按有限种数据分开，系数依 283 以共同光滑基分离。未将扭转后表示的第一系数代替原测度中的 $w_\pi$。

**第二列。** 只在 $(s,l)=1$ 时作变换。写 $g=(s,b_2 u),\ s_1=s/g$。变换前分母为 $s_1$，令
$$
        \kappa=s_1/(s_1,C),\qquad W_C=C/(s_1,C),\qquad D_*=D_0/\kappa .
$$
$W_C$ 是 $C$ 的正合因子，$(s_1,W_C)=1$。283 式 (2)–(4) 的矩阵证明用 $s_1$ 替代素数仍成立，包括 $s_1=1$。若乘子非平凡，$a\mid W_C$，两矩阵相乘取一逆时右下角模 $a$ 等于 $-s_1 b'\equiv1$，其中 $b'$ 为被取逆矩阵的右上整数。因此相位不依赖于分子。所得系数是反表示的系数乘与列无关的单位常数。具体地，$C/W_C$ 处各素数在层中只有一次，中心特征在这些素数处无分歧。其正合因子算子保持本原线且只乘常数，再合成全 Fricke 就得到 $W_C$ 的作用。等价地可把 $M(x)$ 与全 Fricke 矩阵比较，余下为 $C/W_C$ 的算子。连续谱若 $p\mid s_1$ 又 $p\mid C$，因 $p\nmid a$，两来源在 $p$ 处导子相同，会有 $p^2\mid C$，矛盾。所以连续谱用全 Fricke，见 [Young 第 9 节](https://arxiv.org/pdf/1710.03624#page=26)。对偶扭转为
$$
           {\rm e}_{s_1}(\pm\overline{w(b_2u/g)W_C}\ r m').
$$
实际导子是 $s_1^2 W_C=s_1\kappa C$。第二列长度为 $T_*=s_1\kappa C V^2/T$，前因子 $\sqrt{T/T_*}$。两列变换后的每一非空二进块 $I_1=\alpha I_*,T_1=\beta T_*$ 上，归一化权的导数损失至多 $(\alpha\beta)^{-\theta}$，$\alpha,\beta\lesssim1$。这里和下文的尺度比较对于第一列用**实际**导子和删去 Euler 因子后的长度，再以 $\ll_a^*$ 代换。由 283 第 3 节的伽马比计算，任意高的分部积分只用于相对实际长度的尾项，故不会出现依赖 $\epsilon$ 的 $a$ 幂。连续谱若在扭转后有一来源平凡，由中心特征可知两来源导子都整除 $a$。在未扣去的高谱高上，相应留数按 283 第 3 节由 Mellin 权衰减处理，Dirichlet 因子只需多项式界。

## 3. 大公除数及不作第二列变换时的费用

下文以 $\mathcal U,\mathcal V$ 覆盖常数项。置 $v_0=Y/S$。先取 $U\ge S^{1/4}$。若 $(s,b_2u)=1$，按 285 式 (4) 的碰撞计数，对同一 $u\bmod a$ 的所有 $u$ 先合计，有
$$
 E\ll_a^*\frac{Z_0}U
   \left(1+\frac{S D_0}{\Omega B_0 U^2}\right)
   \left(1+\frac{b_2 U}{v_0}\right)
   \left(1+\frac{UR}S\right).
$$
$u\bar r$ 和 $r\bar u$ 的碰撞计数仅需分母为单位。由 285 式 (10)–(11) 同样得到 $\ll_a^*(1+\Omega^{-1}) S^{1/4}\mathcal V$，这里 $R\ge S^{.36},\ R\le S^{.502}$。

若 $g=(s,b_2u)>1$，按每个 $u$ 单独用谱大筛，二范数按三角不等式求和。$g<s$ 时分母 $s_1\ge S^{.47}$，按加性正交
$$
 \sum_{m\asymp T}|C_s(b_2u m)|^2\lesssim
       (T+s_1)R(1+R/s_1)\lesssim S^{.002}(T+s_1)R .
$$
因此
$$
 E\ll_a^* S^{.002}
      \left(\frac1{D_0}+\frac S{\Omega B_0 U^2}\right)
      \left(1+\frac{s_1 b_2 U}Y\right).                                \tag{3}
$$
$g\mid D_0$，因为 $p\mid(s,b_2)$ 时 $p\mid D$，$p\mid(s,u)$ 时 $p\nmid C$。不含 $\Omega^{-1}$ 的括积至多 $1+s_1 U/Y\ll_a^* 1+S^{.53}/v_0$，这里 $U\lesssim X$。含 $\Omega^{-1}$ 的系数至多 $S/(B_0 U^2)+s_1/(U v_0)$。若 $g\mid b_2$ 则 $B_0\ge S^{.47}$，否则 $U\gg S^{.47}$。又 $s_1/U\lesssim S^{.28}$。这给出 $\ll_a^*(1+\Omega^{-1}) S^{.26}\mathcal V$。

若 $g=s$，改用 $|C_s|\lesssim R$，代价为
$$
           E\ll_a^* R\left(\frac1{D_0}+\frac S{\Omega B_0 U^2}\right).
$$
此时 $s\mid D_0$。若 $s\mid b_2$，有 $B_0 U^2\gg S^{1.5}$。否则 $s\mid b_2u,\ U\gg S^{.47}$ 给出 $B_0 U^2\gg S^{1.47}$。这也足够。以上没有要求 $(s,l)=1$。

以下只剩 $U\le S^{1/4}$，此时 $(u,s)=1$。若 $(s,l)>1$，只在第一列作变换。先固定 $u$，按上段的正交估计及 $I_* T/(C V^2)=T/I$，再在二范数上合计 $u$。当 $g<s$ 时得到
$$
 E\ll_a^* \frac{S^{.002}}{D_0}
      \left(1+\frac{Y b_1}{X b_2}\right)\left(1+\frac{S b_2 U}Y\right)
    \ll_a^* S^{.002}\mathcal U\left(S^{1/4}+Y/S\right).               \tag{4}
$$
每个短对偶块带 $\alpha^{1-2\theta}$ 或 $\alpha^{2-2\theta}$，因而同界。$g=s$ 时前两项改成 $R(1+Y b_1/(X b_2))/D_0$，由 $s\mid b_2,\ b_2\mid D_0$ 更小。这给出 (1) 中带指标的项。

## 4. 小公除数且 $(s,l)=1$

仍取 $U\le S^{1/4}$，先设 $g=1$。此时 $UR\le S^{.752}$，$k\mid D_*$。后一整除性来自 $k\mid b_2$ 和 $(s,b_2)=1$，因为 $\kappa\mid s$。取两次变换。一般 $g\mid b_2$ 时有如下两个比例，忽略固定的 $a$ 幂
$$
   \frac{I_*T_*}{C V^2}\asymp\frac{\Omega B_0 U^2}{gD_*},\qquad
   \frac{s_1}{T_*}\asymp\frac{D_* S}{X b_2 U\Omega}.                   \tag{5}
$$
当 $g=1$，对 $u\bmod a$ 的每个子集使用 285 式 (4) 的 $r\bar u$ 碰撞计数，经共同 Fourier 分离后得到
$$
 E\ll_a^*\frac{Z_0}U
        (1+\Omega B_0 U^2\alpha\beta/D_*)
           (\alpha\beta)^{-2\theta}\alpha(\beta+S/T_*) .
$$
具体估算同 285 式 (13)。含谱长度的项至多 $\ll_a^*\Omega U+S/X$，其余用 $\beta^{-2\theta}S/T_*\ll S^{2\theta}(1+S/T_*)$，因为 $T_1\gg1$。得 $\ll_a^*(1+\Omega+\Omega^{-1})S^{1/4}\mathcal U$。

若 $1<g<s$，不再同时估计多个 $u$。由对偶加性正交及 $R/s_1\le S^{.002}$，
$$
 E\ll_a^* S^{.002} Z_0
     \left(1+\frac{\Omega B_0 U^2\alpha\beta}{g D_*}\right)
        (\alpha\beta)^{-2\theta}\alpha(\beta+s_1/T_*).
$$
不含第二个加数的部分同上，至多 $S^{.002+2\theta}(1+S/(X\Omega))$ 乘允许的损失。其余至多
$$
 S^{.002}\left(
 \frac{\Omega U^2 D k^{2\theta}}{g D_0 D_*}
      +\frac{U S D k^{2\theta}}{g X D_0 b_2}\right)
 \le S^{.002}(\Omega U^2/g+ US/(gX)).
$$
这里 $k\mid b_2$ 与 $(b_2,s_1)=1$ 给出 $k\mid D_*$。$g\ge S^{.47}$，足够。若 $g=s$，两列均作无加性扭转的变换，第二列只对 $r$ 用平凡界。得
$$
 E\ll_a^* R Z_0(1+\Omega B_0 U^2/(s D_0))
 \ll_a^* R/D_0+ R\Omega U^2/(s D_0^{1-2\theta}).
$$
因 $D_0\ge s$，亦小于所需界。以上给出 (1) 的第一部分。

## 5. 直接估计低处的连续谱

余下两来源导子都整除 $a$，$C\le a^2,\ |t|\le A^\delta$。$\lambda_\pi$ 是两条带模 $a$ 或 1 的特征及 $n^{\pm it}$ 的卷积，逐点至多 $\tau(n)$。$w_\pi$ 的这部分总积分由单指标大筛 $\ll_a^*1$。直接回到 (2) 和第 2 节的 $u$ 展开，去掉 $b$ 后把每组费用**不除以 $V^2$**，改除以 $N/P$，称为 $E_0$。第一列只作平凡估计。令
$$
             B_m=\sum_m G(b_2u m/Y)\lambda_\pi(m) C_s(b_2u m).
$$
逐 $u$ 取绝对值，有
$$
 E_0\ll_a^* \frac{1}{D U^2}\max_{u\sim U}\frac{|B_m|^2}{T^2 R}.       \tag{6}
$$
由 $U I T=N/(B_0 U)$、$P/D_0=C\le a^2$ 和 $D k^{2\theta}/B_0^2\le1/D$ 得 (6)。

**对所有逆元一起作除数计数。** 令 $g=(s,b_2u)$，$s_1=s/g$。有
$$
       |B_m|\ll_a^* T+ R\sqrt T+RT/s_1 .                            \tag{7}
$$
展开 $\lambda_\pi(m)$，在两个有序因子的较小者 $d\ll\sqrt T$ 上先求和，相等时只计一次。较大因子按模 $a$ 分类，对光滑权和复幂分部求和。取 $n$ 为 $a w (b_2u/g)d\bar r\bmod s_1$ 的最小绝对值代表，平局时统一取正。几何和上界在 $n=0$ 时为 $T/d$ 乘允许损失，否则为 $\min(T/d,s_1/|n|)$ 乘允许损失。零余类要求 $s_1\mid d$，总共 $\lesssim RT/s_1$。对非零 $|n|\asymp B'$，固定 $d$ 后
$$
             nr\equiv a w (b_2u/g)d\bmod s_1 .
$$
非零整数 $nr$ 只有 $O(1+B' R A^{o(1)}/s_1)$ 种，每种的分解数至多 $A^{o(1)}$。把 1 乘 $T/d$，另一项乘 $s_1/B'$，再对 $d$ 和各块合计即得 (7)。此处不曾假设 $d$ 与 $s_1$ 互素，$s_1=1$ 也成立。

下面给出一个比逐层界更方便的求和形式。取任意 $j_0\ge0,\ a^{j_0}$ 为 $A$ 的有界幂，$L_0\ge1$。令 $\mathcal D$ 是所有可写成 $d_0 d$ 的整数，$d_0\mid a^{j_0}s,\ d\le L_0$。允许 (6) 右侧的分解依 $D$ 任取，令
$$
 \mathcal M(D)=\sup_{b_2\mid D,\ U\ge 1,\ u\asymp U}
                  \frac{|B_m|^2}{D U^2 T^2 R}.
$$
仍略去空列。则
$$
 \boxed{\displaystyle
 \sum_{D\in\mathcal D}\mathcal M(D)
 \ll_a^* R^{-1}+R L_0/Y+R/(\min p_i)^2 + R/s .}                       \tag{8}
$$
由 (7)，第一项用 $\sum_{D\in\mathcal D}D^{-1}\lesssim1$，第二项用 $b_2\le D$ 和 $\#\mathcal D\lesssim L_0$。若 $s_1>1$，第三项也用调和和。若 $s_1=1$，则 $s\mid D u$，故 $1/(D U^2)\ll (D,s)/(sD)$。对 $D=d_0 d$ 在 $(d_0 d,s)\le (d_0,s)(d,s)$ 下求和，用 $\sum_{d\le L_0}(d,s)/d\lesssim1$，得最后一项。

在单个 $D$ 上无需 $L_0$，直接用 $b_2\le D$，即得 $\mathcal M(D)\ll_a^* R^{-1}+R/Y+R/(\min p_i)^2+R/s\ll_a^* S^{-.36}$。合计 (2) 的除数及全部二进块得 (1)，其中最后一项实际可用 $S^{-.36} N/P$。换层中仅逐层使用此项仍可能不足，(8) 将用于非主特征所带的层平均。

## 6. 局部核对

[复算程序](check_315.py) 按整数和有理数核对 120,288 个逆元余类，包括 43,664 个零余类，32,200 个不同的非零乘积，3,437 个正合因子矩阵和 10,829 组对偶长度。另检查 5,932 个完全约分的尺度和 32,767 组指数。[SemiprimeSwitch.lean](SemiprimeSwitch.lean) 的 10 条局部引理已由锁定的 Lean 4.36.0 与 Mathlib 复编通过。只对有限关系、尺度恒等式及部分幂次余量作了形式核验，(1) 的谱估计尚未形式化。
