# 把权二也纳入全层平均六阶矩

## 1. 估计与参数

采用 [moments/010](moments/010-a-second-level-switch-without-subconvexity.md) 第 1–4 节的平凡中心特征、谱权及固定幂约定，$A\ge2,\ Q,V\ge1$，$\lesssim$ 表示允许任意预定的 $A^\epsilon$。取 $z=1/2+\epsilon_0+iu$，其中 $\epsilon_0>0$ 可任意小，$|u|\le A^{\delta'}$，先选低位平凡来源的截断 $A^\delta$，再取 $\epsilon_0,\delta'$ 充分小。记 $v_g=|t_g|$ 或全纯权减一，$w_g=|R_{g,\infty}^{(q)}(1)|^2$。本篇推导
$$
 \boxed{\displaystyle
 \sum_{q\asymp Q}\sum_{\substack{g\ \mathrm{new}\\ v_g\le V}}
                 w_g |L(z,\pi_g)|^6
       \lesssim Q V^{7/2}+Q^{3/4}V^{11}.}                             \tag{1}
$$
同时计 Maaß 与全部偶权尖点谱。依赖 010 第 2 节的系数引理、近似函数方程和第 3 节测试函数界，及 [005a](moments/005a-principal-eisenstein-mean.md)、[005c](moments/005c-a-test-function-for-switching.md) 的主项及反演。无需次凸性或 GRH。关键是把 010 式 (7) 的全纯目标和其余目标分开，仍在原层上估计最小的几何自变量。以下所有谱估计均为书面推导。

## 2. 先控制低处的 Maaß 与连续谱

令 $1/2\le N\lesssim(QV^2)^{3/2}$，$a_n=\mathbf1_{(n,210)=1}\tau_3(n)n^{-1/2}U(n/N)$ 如 010 第 2 节，$U$ 取共同光滑权。令 $S_g=\sum_n a_n R^{(q)}_{g,\infty}(n)$。记星号为仅扣去连续谱中两特征均平凡且 $|t|\le A^\delta$ 的部分。对固定的足够大 $D$，有
$$
 \sum_{q\asymp Q}\sum_{g\ \mathrm{Maass,cont}}^{*}
      (1+v_g)^{-D}|S_g|^2
       \lesssim Q+(N/Q)^{3/2}.                                       \tag{2}
$$
这里计入原层的旧形式。不对单列 $a_n$ 施加层外限制。

只须先证明 $v_g\le H$ 的同一估计乘某个固定 $H$ 幂。$H\ge1$，可在固定幂内，幂外直接用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4) 及 $\|a\|_2^2\lesssim1$。取 010 第 3 节的 Maaß 测试 $h_H$，谱权在所需谱上有常数正下界。对原层 $q$ 放入非负的光滑大权。按 [Pascadi 命题 E](https://arxiv.org/html/2404.04239#S3.SS3) 及 005c 第 1、3 节，先扣平凡低位，再作有限几何分割。取上下截断为足够大的固定幂及其倒数，取上端远大于 $H^2$。小端变换可取 $Z^{10}(1+v)^{-D_1}$，大端用 010 式 (6) 第二行的 $H^{7/2} Z^{-1}(1+v^2/(Z+H^2))^{-D_1}$。总截断误差 $\lesssim Q H^{7/2}$，上端高谱尾按 005c 第 3 节估已保留块，避免逐个取无穷多大块的绝对值。

在每个块按 010 第 4 节交换 $c=q l$，新层 $l\asymp Q'=N/(QZ)$。两次低位平凡来源之差由 005a 及 010 式 (7) 后的计算控制，至多
$$
 \lesssim (N/Q+QZ)
 \begin{cases}
    Z^{10},&Z\le1,\\ H^{7/2}Z^{-1},&Z\ge1 .
 \end{cases}
$$
对 $Q'<1$ 亦可，合计后 $\lesssim H^{7/2}(Q+(N/Q)^{3/2})$。对其余谱，用 Mellin 分离和 010 式 (3)，每个有新层的块费用分别至多
$$
 \lesssim
 \begin{cases}
   Z^{10}(Q')^{3/2},& Z\le1,\\
   H^{7/2}Z^{-1}(Q')^{3/2}(Z+H^2)^{3/2},& Z\ge1 .
 \end{cases}
$$
所以总费用 $\lesssim H^{13/2}(Q+(N/Q)^{3/2})$。这证明了 (2)，例如可取 $D\ge12$。这里 $H$ 是原始谱高，$N$ 始终由外部的 $Q,V$ 控制，无须 $N\lesssim(QH^2)^{3/2}$。新层估计 010 式 (3) 对 $N$ 无此要求。

## 3. 全纯目标的小块

对每个正奇数 $j\le V$ 取测试 $2jJ_j(x)$，按 010 第 3 节反演。原层完整变换只取全纯权 $j+1$。对 $x\asymp Z\le1$ 的块，所有这些输入求和，若目标也是全纯谱，目标核有额外一个 $Z$。由 [DLMF 10.2.2](https://dlmf.nist.gov/10.2#E2) 的幂级数，有
$$
 \sum_{\substack{1\le j\le V\\j\ \mathrm{odd}}}
 \left|\int_0^\infty J_v(x)\,2j J_j(x)\chi(x/Z)\frac{dx}x\right|
             \ll_D Z^2(1+v)^{-D}\quad(v=1,3,\ldots).                 \tag{3}
$$
事实上固定上限 $x\ll1$ 时 $|J_j(x)|\ll (x/2)^j/j!$，$v$ 也从 1 起算。全纯核的归一化如 010 第 3 节，固定幂的 $v$ 亦可由阶乘吸收。目标为 Maaß 或连续谱时仍用 010 式 (6) 的 $Z^{25/32}(1+v)^{-D}$，包括例外谱。

令 $Z_0=Q^{-1/4}$。先在**原层**估计 $0<Z<Z_0$。全纯目标由 (3) 与一般谱大筛至多花
$$
       \lesssim Q^{-1/2}(Q+N)\lesssim QV^3 .                          \tag{4}
$$
Maaß 和连续谱目标只须估星号内部分，因为完整变换在连续谱上为零，仍可在作有限截断之前扣去平凡低位。由 (2) 它们至多花
$$
   \lesssim Q^{-25/128}(Q+(N/Q)^{3/2})
                  \lesssim Q+Q^{3/4} V^{9/2}.                        \tag{5}
$$
式 (2) 已经直接由 Maaß 测试证明，它只用换层后的凸性版输入，不用全纯目标的改进。截断高端同 010 的原证明。

在 $Z_0\le Z\le1$ 按 010 第 4 节交换层。由 010 式 (8) 的第一步，新层扣平凡低位后至多花
$$
          \lesssim Z^{25/32}(N/(QZ))^{3/2}
                 \lesssim Q^{119/128} V^{9/2}.                       \tag{6}
$$
(6) 需同 (1) 的两项比较。若 $V\le Q^{9/128}$ 则由第一项覆盖；否则 $V^{13/2}\ge Q^{117/256}\ge Q^{23/128}$，由第二项覆盖。两层平凡低位相减的误差用 $Z^{25/32}(N/Q+QZ)$ 即足。最后 $Z\ge1$ 直接用 010 式 (9)，合计 $\lesssim Q^{3/4}V^{11}$。Maaß 目标另取 $h_V$，第 2 节的推导在低位求和不带 $H$ 损失，大块用 $H=V$，其费用为
$$
      \lesssim Q V^{7/2} + V^{7/2}(N/Q)^{3/2} V^3
          \lesssim Q V^{7/2}+Q^{3/4}V^{11}.
$$
于是得 010 式 (5) 的加强版。照该文第 2 节用式 (4) 的局部恒等式和 $L^3$ 的平滑近似函数方程即得 (1)。

## 4. 原始表示上的光滑短列

对原始层 $c\asymp C\ge1$ 的本原表示 $\pi$ 记 $w_\pi=|R_\pi(1)|^2$。这里连续谱也用其本原层、本原测度及星号。取共同光滑权 $F$ 支于固定正紧区间，$I\gg1$。则
$$
   P_\pi(I)=I^{-1/2}\sum_j F(j/I)\lambda_\pi(j),\qquad
   \boxed{\displaystyle
   \sum_{c\asymp C}\sum_{\pi\ \mathrm{prim.}}^{V,*}
      w_\pi |P_\pi(I)|^6
           \lesssim C V^4+C^{3/4} V^{11}.}                          \tag{7}
$$
尖点谱由 (1) 和 Mellin 反演，先把积分移到 $\Re z=1/2+\epsilon_0$，再用 Minkowski。平凡来源留存部分按 005b 第 4 节截在 $|\Im z|\le A^{\delta'}$ 后移线，避开 $|t|\ge A^\delta$ 的极点。任意高的固定光滑度足以支付横边和截断。对本原连续谱，$c=r^2$、特征导子 $r$。按 010 式 (12) 取 $h=1$，每对的权 $\lesssim 1/r^2$。010 第 6–7 节所用的 Dirichlet 四阶矩和凸性给定谱参量的十二阶矩 $\lesssim(rV)^3$，两列各六次用 Cauchy。故费用
$$
            \lesssim\sum_{r\asymp\sqrt C} r^{-2} V(rV)^3
                       \lesssim C V^4.
$$
这里积分在每个留存的参数上进行，$r=1$ 且谱高较大时可直接用 zeta 凸性。若 $I$ 或 $F$ 随位置变化，可先在 $j/I_0$ 上对共同尺度作归一化 Fourier 分离，使加到各层上的短列相同。还可在 (7) 的左边取各层的任意子集。对旧层的使用须先还原到本原表示，不要求旧形式有非零的第一系数。

(7) 在 $V\ll A^{o(1)}$ 时给出全层均值 $\lesssim C$。这样可以在 285 式 (9) 提出 $j$ 列后合计本原层，第二列允许依层改变，后者另用逐层大筛。

## 5. 复验

在根目录运行 `python -B -X utf8 collab/codex/check_299.py`。[复算](check_299.py) 对 169 对奇阶的 Bessel 级数核对了首项，对 2,940 组有理尺度核对各分段。[WeightTwoSixth.lean](WeightTwoSixth.lean) 的 9 条局部不等式通过锁定 Lean 4.36.0 与 Mathlib 的编译和标准公理检查。它们只核对幂次，式 (1) 和 (7) 依赖上述解析推导。
