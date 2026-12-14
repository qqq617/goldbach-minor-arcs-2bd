# 避开零剩余类后按约分长度选择矩阶

## 1. 各表可以不同

令 $m$ 为固定正整数，$C\ge1$，$1\le H_i\le S_i$，各尺度至多为大参数 $A$ 的固定幂。取
$$
   T_i(c,x)=
       \sum_{\substack{S_i\le s\le 2S_i\\(s,c)=1}}
       \sum_{a\in\mathbb Z\setminus\{0\}}
           \psi_{i,s}(a/H_i)\mathrm e_c(a x\bar s),\qquad
       Q=\prod_i S_i,\quad V_i=S_i/H_i .
$$
$s$ 是任意正整数，每个帽在实轴上光滑，支于固定紧区间，各固定阶导数和上确界允许固定对数幂。各表与 $c,x$ 无关，允许缺项。对数幂伸缩也可以先放入尺度再吸收损失。下式不用 $(x,c)=1$，
$$
 \boxed{\displaystyle
       \sum_{c\asymp C}\sum_{x=1}^{c-1}\prod_{i=1}^m |T_i(c,x)|^2
            \lesssim (C^2+C Q)\prod_{i=1}^m S_i H_i .}              \tag{1}
$$
特别地，第四矩即两张相同的表时，第二项相对于第一项至多是 $S^2/C$。在 $S^2>C$ 时改进了 [515 式 (1)](515-a-fourth-moment-for-projective-prime-sums.md) 取整张素数表的 $(S^2/C)^2$，并允许一般整数分母。若只对单位类求和，仍可直接用 [573 式 (1)](573-even-moments-for-integer-denominators.md)，其另一项有时更小。

## 2. 每个公因子区间单独选表

按 $b=(x,c)$ 分开，写 $x=b y,\ c=b v$，有 $(y,v)=1$ 及 $1\le y<v$。给定 $b$，将 $(s,b)>1$ 的帽置零，其余项相位变成 $\mathrm e_v(a y\bar s)$。按 $B\le b<2B$ 分组，记 $D=C/B\gg1$，则 $v\asymp D$。常数尺度直接按 $D\ge1$ 处理。

每一张表在这些位置都有
$$
                         |T_i|\lesssim S_i .                        \tag{2}
$$
确实如 [548 第 3 节](548-sparse-sets-in-the-last-additive-frequency.md) 补 $a=0$ 后作 Poisson，所得上界为
$$
   \lesssim S_i+H_i
       \sum_{j\in\mathbb Z}(1+|j-y/v|/V_i)^{-4}
                          \sum_{\substack{s\asymp S_i\\s\mid y-jv}}1.
$$
因 $0<y<v$，被除数非零。按 $|j|$ 分倍区间，用除数界及衰减合计便得 (2)。这里必须排除 $x=0$。

按 $V_1\ge\cdots\ge V_m$ 重排，记 $Q_j=\prod_{i\le j} S_i$，$Q_0=1$。对前 $j$ 张用 573 式 (1)，其余各张用 (2)。除去 $\prod_i S_i H_i$ 后，给定 $b$ 的费用至多
$$
     \lesssim
         \left(D^2+\frac{Q_j^2}{V_j}\right)\prod_{i>j}V_i .          \tag{3}
$$
$j=0$ 时括号只取 $D^2$。573 的频率上端容许固定倍数，若超过 $S_i$，可在其证明中将提升长度下截到 1，各模数内的频率重数只增固定倍数。也可直接在 (3) 使用该证明的长宽比 $\max(1,V_j/K)$，$K$ 为共同支撑半径的固定上界。

## 3. 只看相邻两项

若 $Q\le D$，取全部 $m$ 张即可。若 $Q>D$，取第一处 $Q_i>D$，则 $Q_{i-1}\le D$。

* 若 $D\le Q_{i-1} H_i$，取 $j=i-1$。括号至多 $2D^2$，而 $D V_i\le Q_i$，故 (3) 至多 $2D Q$ 乘允许损失。
* 若 $D>Q_{i-1} H_i$，取 $j=i$。此时 $Q_i/V_i=Q_{i-1}H_i<D<Q_i$，括号至多 $2D Q_i$，其余乘积至多 $Q/Q_i$。

所以每个 $b$ 只付 $\lesssim D^2+D Q$，每组至多 $\lesssim C^2/B+C Q$，合计得 (1)。排序的用处在于每个前缀里控制提升长度的正是最后一张表。

## 4. 对第一盒的费用

在 [584](584-fourth-moment-on-inverse-rows.md) 中取共同光滑帽，允许 $u\asymp N,r\asymp S$ 为任意整数。设 $\mathcal T(c,X)$ 为相应逆元和。因 $u>1$，$(u,X)=1$ 排除了完整零类，且 $c=u r$ 有除数级重数。由 (1) 得
$$
 \boxed{\displaystyle
      \sum_{u,r}\sum_{\substack{X\bmod u r\\(X,u)=1}}|\mathcal T(u r,X)|^4
                    \lesssim (1+S/N)D_4 .}                         \tag{4}
$$
在这一和上乘任意至多为 $1/F$ 的权，费用除以 $D_4$ 后至多
$$
              \lesssim S/(N F)=A^{q-2z+o(1)}\lesssim A^{-.0174}.
$$
因此若有 $O(A^{.0119})$ 个这样的模式，可以全部取绝对值，合计指数仍至多 $-.0055$。这里未用到这些权的相位。

[程序](check_585.py) 对 4,459 组不同尺度精确检查两种取舍、全取与空前缀，另核 75,357 个约分相位。[MixedMomentsOffTheZeroClass.lean](MixedMomentsOffTheZeroClass.lean) 核 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_585.py`。解析估计待独立复核。
