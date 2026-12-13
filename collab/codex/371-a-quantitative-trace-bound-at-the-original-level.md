# 在原层保留对角和固定指标的常数

## 1. 需要量化的两个估计

继续 [370 第 4 节](370-an-absolute-estimate-in-a-shrinking-strip.md)。$A$ 充分大，$L=\log(2A)$，所有尺度及倒数至多为 $A$ 的固定幂。$C$ 在 $L^C$、$B^C$ 和 $\tau(d)^C$ 中代表可改变的固定常数。写 $B\ge2$ 为待合计的辅助参数，以下的 $B$ 损失仅是固定幂。用 [355](355-averaging-the-translated-cusps.md) 的 $R_f$，平凡中心特征，正指标。固定一层 $Q$，令
$$
       \mathcal S_{\le B}(Q,a)=
         \sum_f^{\le B}\left|\sum_n a_n R_f^{(Q)}(n)\right|^2
$$
取 $|t_f|\le B$ 的 Maaß、连续，以及 $k\le B$ 的全纯谱。对支于 $n\asymp N$ 的任意列，有
$$
        \mathcal S_{\le B}(Q,a)
          \ll B^C L^2(1+N/Q)\|a\|_2^2.                              \tag{1}
$$
这已由 355 第 2 节的证明给出。该处已把大模数尾和分为两段，使用较精细的 $O(Y\log(2/Y))$ 及 Weil 界，不能直接求和展示式 (3) 的 $Y^{1/2}$。本篇还将使用以下两点。

* 对任意预定的大整数 $b$，有一组同号几何测试 $\Phi$，使得
$$
 \begin{aligned}
   \mathcal S_{\le B}(Q,a)\ll_b B^{C_b}
     \left(\|a\|_2^2+
       \sum_\Phi\left|
          \sum_{Q\mid c}\frac1c\sum_{m,n}
            a_m\overline{a_n}\,S(m,n;c)\Phi(4\pi\sqrt{mn}/c)
                       \right|\right).
 \end{aligned}                                                       \tag{2}
$$
测试数为 $O_b(B)$。归一化后各测试在 $0<x\le1$ 的固定有限阶 $x\partial_x$ 导数为 $O_b(x^{2b})$，在 $x\ge1$ 时有 [364 式 (3)](364-a-level-switch-between-two-spectral-bands.md) 去掉 $V^2$ 的界。所需阶数先固定，幂 $C_b$ 允许依赖这些阶数。对角只付 $\|a\|_2^2$ 及 $B$ 的固定幂。
* 对 $(n,Q)=1,\ 1\le n\le A,\ Q\ge A^{.53}$，有
$$
       \sum_{C_0\mid Q}\frac{C_0}Q
           \sum_{\pi\ {\rm prim.}\ C_0}^{\le B}
                      w_\pi|\lambda_\pi(n)|^2 \ll B^C\tau(Q)^C .     \tag{3}
$$
$w_\pi=|R_\pi^{(C_0)}(1)|^2$，左边可只含两类尖点谱。这里保留 $Q$ 及 $n$ 的条件，避免为每个 $n\mid A$ 支付 $\tau(A)$。

## 2. 从谱到几何

用 [Humphries 定理 2.3](https://msp.org/ant/2018/12-7/ant-v12-n7-p02-s.pdf#page=8) 的正向 Kuznetsov 公式，Maaß 及连续谱直接取 364 第 2 节的 $h_{B,0}$，其中有理因子从 $0$ 取至 $b$ 或更高。该函数在要求的条带内全纯，在所需谱上有固定正下界，在其余谱上非负。对角积分 $\ll_b B^2$。几何核为
$$
         \Phi(h;x)=\frac{2i}\pi\int_\mathbb R
                        \frac{t h(t)}{\cosh\pi t}J_{2it}(x)\,dt
$$
乘固定常数。小参数移线和大参数振幅的估计见 364 第 2 节，亦可用 [005c 第 2 节](moments/005c-a-test-function-for-switching.md) 的证明。$B$ 有限阶的幂均可提出。此处没有对高谱尾使用带 $A^\epsilon$ 的大筛。

全纯谱按 [Drappeau 式 (4.26)](https://arxiv.org/html/1504.05549v3#S4.SS2) 逐权用 Petersson。写 $j=k-1$ 为正奇数。由这里 $R_f$ 的归一化，对角及几何系数至多有 $O(j)$ 因子。$j\ge2b$ 时几何核 $J_j$ 的幂级数给小参数所需的界，在 $x\ge1$ 由整数阶积分表示得到振幅界，允许 $B$ 的幂。具体地，在 $e^{ix\cos z}$ 的两个驻点处用 364 第 3 节的二次换元，$e^{-ijz}$ 每次求导至多付 $j$。远离驻点按所需阶数分部，再并入任一支。

对 $j=2a+1<2b$，另取 $h_{1,0}$，只去掉下标 $a$ 的有理因子，记为 $h_a^*$。沿 $t$ 下移至虚部 $-b$，留数恰为
$$
              \frac{2(-1)^a j}{\pi}\,h_a^*(ij/2)\,J_j(x).
$$
乘数非零。故将 $\Phi(h_a^*;x)$ 减去此项后，小参数有 $2b$ 阶消失。在大参数处仍有两支振幅界，同 364 式 (6) 的证明。以这个差代替 $J_j$，剩余的 $\Phi(h_a^*;x)$ 几何和由正向 Kuznetsov 公式估计。它的对角有界，谱权在实轴和允许的例外段上均 $\ll_b h_{B,0}$，故已由上面的 Maaß 估计控制。全过程只用有限次线性组合，包含权二。这就证明 (2)。小 $x$ 尾绝对可和。

在用于换层时，将 (2) 先在原层变量上加非负光滑权，**在层和外**对同一测试的几何和取绝对值。确实，刚才在每一次用正性及三角不等式以前都可以先作此和，各测试不依赖层。固定层处理普通加性列时则直接用 (2)。

## 3. 固定指标

取只在 $n$ 处为 1 的列，直接对 (2) 的几何部分用 [Drappeau 引理 4.2](https://arxiv.org/html/1504.05549v3#S4.SS1) 的平凡乘子情形。对 $c=Qj$ 有 $(n,c)=(n,j)$。几何部分除去 $B$ 的固定幂，至多为
$$
    \ll_\epsilon \sum_{Q\mid c}
           c^{-1/2+\epsilon}(n,c)^{1/2}
                      \min((n/c)^2,(c/n)^{1/2})
       \ll_\epsilon A^{O(\epsilon)}\frac{\sqrt n}{Q}.
$$
第二步将 $j$ 按倍区间 $j\asymp J$ 分开，使用
$\sum_{j\asymp J}(n,j)^{1/2}\ll J\sum_{d\mid n}d^{-1/2}\ll_\epsilon J n^\epsilon$，再在 $QJ$ 的两侧求几何级数。可固定 $\epsilon$ 足够小，因 $\sqrt n/Q\le A^{-.03}$。对角等于常数乘谱高因子。

各 $C_0$ 的未缩放本原向量提升到 $Q$，范数平方倍率
$$
    [\Gamma_0(C_0):\Gamma_0(Q)]
                   \le (Q/C_0)\prod_{p\mid Q}(1+1/p)
                   \le (Q/C_0)\tau(Q)
$$
且系数不变。分层用 Bessel 不等式即得 (3)。连续谱的提升内积按 [285 第 3 节](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 解释。在后面的临界格 $Q$ 至多有六个互异素因子且平方自由，(3) 的除数因子有绝对上界。
