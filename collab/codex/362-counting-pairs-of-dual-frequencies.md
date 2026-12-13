# 在两列都作尖点变换后计数相同的频率

## 1. 要留下的两条长列

用 [361](361-two-original-frequencies-at-a-large-common-divisor.md) 中的全部参数，取
$$
                 U\le S^{4/17},\qquad L_0\gtrsim1 .
$$
于是 $U\lesssim R$。对 $\mathcal E$ 的两列使用 [338](338-small-denominators-in-the-inverse-twist.md) 的互反及尖点变换，写 $\mathcal U_i=\mathcal P_i+\mathcal V_i$。本篇只取两列都是 $\mathcal V_i$ 的部分。给出两个正的对偶长度 $T_1,T_2$，按倍区间及固定符号取变换余项。目标是证明
$$
 \boxed{\displaystyle
  \min(T_1,T_2)\lesssim X R
   \quad\Longrightarrow\quad
      L_0\,\mathcal E_{\mathcal V_1\mathcal V_2}
      \lesssim W'\mathcal B(l)V(1+\Omega+V/\Omega),}                \tag{1}
$$
其中 $\mathcal B(l)$ 取 [352 式 (3)](352-the-common-factor-in-inverse-frequencies.md) 的定义。与 352 相同，右边足以合计原来的核。重点在于 $R$ 可以大于 $R_*=X/v_*$；直接逐个 $u$ 估计，在 $R_*^4 R U>S^2$ 时会损失。以下通过保留两列频率中的 $u$ 来补足。

## 2. 同一个既约频率的重数

先取任一列，暂略下标 $i$。写 $D=d_* b_i,\ I=Y/(b_i U)$，把 $r$ 的符号并入扭转。取 $r\asymp M,\ 1\lesssim M\lesssim R$。按 338 式 (4)–(11) 及 352 第 2 节，记
$$
 \begin{gathered}
   g=(D u,v r),\qquad k_0=\frac{v r}{g w},\qquad
   B\asymp 1+\frac{d_* Y}{S v M},\qquad B M\lesssim R,\\
   x\equiv\pm(D u/g)\bar s\bmod k_0,\qquad
   \gamma_{u,r}=\frac{\pm b'\overline{x e\bar w\, (C'/c_0)}}{k_0}
                                                            \bmod1 .
 \end{gathered}                                                       \tag{2}
$$
这里 $w$ 是约分后的分母中部分含于本原层 $C$ 的素数幂的乘积，$b_w=(v,w)$，$C'$ 为扭转层，$e\mid w^2$，$b'\mid w^\infty$，$c_0=(C,k_0)$。固定 $w,c_0,e,b',C'$、乘性特征、符号和 $g\asymp G$ 的区间，**不固定 $g$ 本身**。本节 $G$ 仅表示公因数尺度，不是 353 的差商。离散选择除特征外均只需小幂。$(x e\bar w\, (C'/c_0),k_0)=(b',k_0)=1$，所以 (2) 是分母为 $k_0$ 的既约频率，允许 $k_0=1$。

固定一个 $u$，给定 $k_0$ 时 $g\mid D u$，且 $r$ 由 $g,k_0$ 确定。因此同一个频率在每个 $u$ 上的重数只费小幂。现在让 $u$ 也变动。若频率给定，$k_0$ 随之给定，$D u/g$ 在模 $k_0$ 的一个单位类中。写
$$
       g_0=(g,D),\quad g_1=g/g_0,\qquad
            g_0\mid D,\quad g_1\mid u,\quad
                  D u/g=(D/g_0)(u/g_1).
$$
固定 $g_0$ 后，$D/g_0$ 在非空情形必为模 $k_0$ 单位。对每个 $g_1$，$u/g_1$ 的选择数至多 $O(1+U/(g_1 k_0))$。对 $g_1\asymp G/g_0$ 合计，得到总重数的一个上界
$$
       \boxed{\displaystyle
       \mathcal D\lesssim\min\{U,G+U/k_0\}
                   \lesssim\min\{U,G(1+U w/(vM))\}.}                \tag{3}
$$
这里未假定 $g$ 在不同 $u$ 间只有除数个值。每个 $u$ 的标签个数 $M_1\lesssim M b_w/w$，因为 $w\mid v r$。

## 3. 重数与导子一起计费

$E_T$ 仍表示 352 式 (7) 的系数平方范数上界，含一次谱高导数和计回特征后的费用。保留式中的各局部因子。对固定的一列，有
$$
 \mathcal J_T=(e b')^{2\theta-1}
      \frac{w M_1}{R}(T+X R),\qquad
                T E_T\lesssim\mathcal J_T,\quad\theta=7/64.        \tag{4}
$$
确实，352 式 (6) 对任意两个 $u,\tilde u$ 给出 $B/\delta_0\lesssim XR$，$\delta_0$ 是不同频率的间距下界。用 338 式 (12) 及 $w$ 的 Gauss 平方费用即可。即使 $T$ 小于 $B$ 亦适用。

特别地，在 (4) 的 $T$ 项上还可同时付 (3) 的重数。逐素数有
$$
               e^{2\theta} C'/C\le w.
$$
若 $p^\alpha\Vert w,\ p^c\Vert C$，则 $c\ge\alpha+1$，$\operatorname{ord}_p C'\le\max(c,2\alpha)$，故比值的指数至多 $\alpha-1$。$e$ 在该处指数至多 2，再用 $4\theta<1$。层的其他素数不变。由 338 式 (9) 有
$$
        T\lesssim\frac{e C' V^2 X^2}{b' I G^2 w^2}.
$$
于是
$$
 \begin{aligned}
 (e b')^{2\theta-1}\frac{w M_1}{R}\,\mathcal D\, T
      &\lesssim \frac{X^2 C V^2}{I}
              \frac{M b_w}{w R G}\left(1+\frac{U w}{v M}\right)
       \lesssim \frac{X^2 C V^2}{I},
 \end{aligned}
$$
因为 $b_w\le w,\ b_w\le v,\ U\lesssim R$。对于间距项只用 $\mathcal D\lesssim U$。综上
$$
   \boxed{\displaystyle
       \mathcal D\,\mathcal J_T
                   \lesssim U b_w X R+\frac{X^2 C V^2}{I} .}        \tag{5}
$$
去掉 $\mathcal D$ 并把首项中的 $U$ 去掉也成立。这一变化还可用于单列极点的处理。

## 4. 二维加性正交

给各列的 $G,w,M,B,\mathcal D,\mathcal J$ 加下标 $i$。固定每一列的离散选择，$u$ 共用。按 [342 第 3 节](342-one-original-column-and-one-transformed-column.md) 的方式，固定扭转特征、扭转层、局部 Euler 指标后，表示相关的局部标量可按上界提出；缩放矩阵带来的中心特征值可并入 $(u,r)$ 权。先固定实谱参数 $\tau$，全纯谱固定权。记 $\mathcal M$ 为两列乘 $\lambda_\pi$ 前的变换系数按 $U^{-1}\xi_u$ 合成的矩阵。下面的平方范数界 $\mathscr H^2$ 包括固定模式下 $\mathcal M$ 及一次谱参数导数的平方范数，以及合计过特征后的平方费用。

对 $(u,r_1,r_2)$，一对频率同时给定后的重数至多 $\lesssim\min(\mathcal D_1,\mathcal D_2)$。先用其中一列确定 $(u,r_i)$，另一列在给定 $u$ 后只剩除数个可能。对不同的频率对，在第一坐标以 338 式 (12) 的分段正交，再在第二坐标用同一式。更明确地，在完整的两个频率集合的笛卡儿积上补零，对点 $(a,b)$ 的权记为 $F_{ab}(\log m,\log n)$。第一次应用该式时把对第二频率的和当成第一坐标的函数，保留该函数和它一阶导数的加权积分；在其积分内再用一次。结果至多为
$$
  \lesssim (T_1+X R)(T_2+X R)
       \sum_{a,b}\sum_{i,j=0,1}
         B_1^{-2i}B_2^{-2j}
                     \|\partial_1^i\partial_2^j F_{ab}\|_2^2 .
$$
这里每份光滑函数的两个输入都是对数变量，每份 $n^{-1/2}$ 的尺度另在外面取出。$F_{ab}$ 是相同频率的张量权的和。对它用 Cauchy 及 338 式 (11)，和号右边的加权积分只需给标签总数 $U M_{1,1} M_{1,2}$ 再乘上述重数，其中 $M_{1,i}$ 为第 $i$ 列允许的标签数上界。含一次 $\tau$ 导数的情形按乘法求导只多两项。照 (4) 恢复归一化及特征平方费用，得到
$$
 \boxed{\displaystyle
     T_1 T_2\mathscr H^2\lesssim
       \frac{\min(\mathcal D_1,\mathcal D_2)}U
                    \mathcal J_{T_1}\mathcal J_{T_2}.}              \tag{6}
$$
这一处需要按**一对**频率分组。分别在两条轴上先取重数上界会多付一次。

## 5. 估计较短的一列

设 $T_1\lesssim XR$，其余情形交换两列。于是 $\mathcal J_{T_1}\lesssim b_{w_1} X R$。在 (6) 中对第二列用 (5)，得
$$
     T_1 T_2\mathscr H^2
       \lesssim b_{w_1}b_{w_2}
               \left(X^2R^2+\frac{X^3 R C V^2}{U I_2}\right).
$$
用 [330 式 (1)](330-a-matrix-form-of-the-spectral-sieve.md)，实谱高分成单位区间后用微积分基本定理及 Cauchy，全纯谱逐权合计，总共至多多出一次 $V$，同 342 第 4 节。长度项乘 $L_0/(V W'\mathfrak c(l))$ 后，因 $b_{w_1}b_{w_2}\le\mathfrak c(l),\ Z_0 b_2\le1$，至多
$$
  \lesssim \frac{X^2 R^2}{S W\Omega}
      +\frac{b_0 X^4 R}{d_* W^2}
  \lesssim \frac{R_*^2 R^2}{S^2\Omega}+\frac{R_*^4 R}{S^2}
  \lesssim 1+\Omega^{-1}.
$$
最后一项用 $4(6/17)+1/2<2$。由于 (5) 中 $T$ 项不必再乘 $U$，这里不要求 $R\le S^{6/17}$。

常数项仍按 (2) 的张量三角不等式处理，这里 (2) 指 361 式 (2)。若 $v\ge S^{7/34}$，则用 352 式 (7) 的 $E_T\lesssim b_w R$，有
$$
     L_0 R^2/W'\lesssim R_*^2 R^2/(S v_*^2)= R_*^4/(S v^2)
                         \lesssim1 .
$$
若 $v\le S^{7/34}$，改用 352 式 (8)，常数项除以 $V$ 至多
$$
          \lesssim b^2+\frac{X^2 Y}{R P V}\mathfrak b(l),
                       \qquad b=(l,v).
$$
有 $L_0 b^2/W'\lesssim1$，且
$$
   \frac{L_0 X^2 Y}{W' R P V}
      \lesssim \frac{X^3}{W R}\frac V\Omega
      =\frac{v R_*^2}S\frac V\Omega\lesssim V/\Omega
$$
由 $7/34+12/17<1$。故两种情形均满足 (1)。此常数项估计也适用于两个 $T_i$ 均长的情形。需要继续估计的是两列长时的长度项，以及取到极点的各项。
