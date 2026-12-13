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
下文第 1.1–1.4 节直接证明稍强的
$$
       \mathcal S_{\le B}(Q,a)\ll B^3(1+N/Q)\|a\|_2^2 .            \tag{1a}
$$
这里只需 $Q\ge1$ 为整数，$B\ge2$，$0<c_1N\le n\le c_2N$，$c_1,c_2$ 固定。允许 $Q$ 有平方因子，允许 $(n,Q)>1$，列可随层改变。证明不用下文 (2)、(3) 或换层。关键是把权二的 Petersson 公式以正系数加到 Maaß 公式上，再对一整段模数作加性大筛。第 1.4 节末也给出分开估计两种公式的办法。

### 1.1. 谱权和两个几何核

沿用 [355 第 1 节](355-averaging-the-translated-cusps.md) 的内积和 Fourier 展开，在宽一的无穷远尖点取系数。Maaß、Eisenstein 的基函数为 $W_{0,it}(4\pi ny)\mathrm e(nx)$，全纯展开中 $\rho_f(n)$ 乘 $(4\pi n)^{k/2}\mathrm e(nz)$。因而分别有
$$
     R_f(n)=\sqrt{n/\cosh(\pi t_f)}\,\rho_f(n),\qquad
     R_f(n)=\sqrt{n\Gamma(k)}\,\rho_f(n).
$$
连续谱按所有奇异尖点求和，测度取 $dt/(4\pi)$，固定常数的改变只影响 (1a) 的隐常数。

**关于 [Claude 088 第 1 节](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/7845028/collab/claude/088-review-of-371-trace-bound.md) 的归一化。** 下两式用 $c_{\rm M},c_{\rm H}>0$ 标出谱侧的绝对常数。按下引两篇文献的公式原样书写，两常数取 1。换到同一基本域内积的其他约定时，须按正交基的归一化折算。例如取通常不除面积的全纯 Petersson 内积和普通 Fourier 系数 $a_f(n)=(4\pi n)^{k/2}\rho_f(n)$ 时，谱侧因子 $\Gamma(k-1)(4\pi\sqrt{mn})^{1-k}$ 乘 $\overline{a_f(m)}a_f(n)$，得到 $(4\pi/j)\overline{R_f(m)}R_f(n)$，即下式 $c_{\rm H}=\pi$。对 (1b) 的连续谱总是随该式的尖点谱一同取相应的 Plancherel 测度。两式各自几何侧的对角与 Kloosterman 项之比固定。本证明不要求两常数相等，也不把一个依赖 $Q$ 或 $k$ 的量吸入常数。记
$$
 \mathscr K(F)=\sum_{Q\mid c}\frac1c\sum_{m,n}\overline{a_m}a_n
                  S(m,n;c)F(4\pi\sqrt{mn}/c).
$$
这里 $c>0$，$S(m,n;c)=\sum_{d\bmod c}^{*}\mathrm e((md+n\bar d)/c)$。令 $h(t)=\exp(-t^2/B^2)$。它是偶整函数，在每个固定水平条带内快速下降，在实轴非负，在 $|t|\le B$ 的实谱上 $\ge e^{-1}$，在例外谱上 $\ge1$。按 [Humphries 定理 2.3，第 1587 页](https://msp.org/ant/2018/12-7/ant-v12-n7-p02-s.pdf#page=8)，令 $\sum^{\mathrm{MC}}$ 含 Maaß 尖点与上述连续谱的全谱和，则
$$
 \begin{aligned}
   c_{\rm M}\,4\pi\sum_f^{\mathrm{MC}}h(t_f)\Big|\sum_n a_n R_f(n)\Big|^2
     &=d_h\|a\|_2^2+\mathscr K(F_h),\\
   d_h&=\pi^{-1}\int_{\mathbb R} t h(t)\tanh(\pi t)\,dt\ll B^2,\\
   F_h(x)&=2i\int_{\mathbb R}
                   \frac{t h(t)}{\cosh(\pi t)}J_{2it}(x)\,dt .
 \end{aligned}                                                     \tag{1b}
$$
即 $F_h=\pi\Phi(h;\cdot)$，$\Phi$ 取第 2 节的约定。特别地，积分侧 $4\pi$ 与连续谱测度中的 $1/(4\pi)$ 抵消。这里用的正向公式允许 $h(i/2)\ne0$。

对偶数 $2\le k\le B$ 记 $j=k-1$。[Drappeau 式 (4.7)、(4.26)](https://arxiv.org/html/1504.05549v3#S4.SS2) 的 Petersson 公式对 $k>1$ 有效，给出
$$
       c_{\rm H}\,\frac4j\sum_{f\in\mathcal B_k(Q)}
               \Big|\sum_n a_n R_f(n)\Big|^2
          =\|a\|_2^2+2\pi i^{-k}\mathscr K(J_j).                   \tag{1c}
$$
取 $b_2=h(i/2)/\pi$，$b_k=j$ 对 $k\ge4$。把 (1c) 乘 $b_k$ 后合计并加到 (1b)。左边以绝对正常数控制 (1a) 左边，包括所有旧形式。对角至多 $O(B^2)\|a\|_2^2$。合并后的几何核为
$$
       F(x)=F_h(x)-2h(i/2)J_1(x)
                  +2\pi\sum_{4\le k\le B,\ 2\mid k} j i^{-k}J_j(x).
                                                                    \tag{1d}
$$
可先在同一模数上限处相加再取极限。各原公式对固定 $m,n$ 的大模数端由下节的 $O_B(x)$ 和普通 Weil 界绝对收敛。

### 1.2. 在零点相消，在无穷远只用一阶导数

写 $D=x\partial_x$。将证明，对 $r=0,1$，
$$
 |D^r F(x)|\ll B^3
    \begin{cases} x^{3/2},&0<x\le1,\\ x^{r-1/2},&x\ge1.\end{cases}  \tag{1e}
$$
先取 $0<x\le1$。由 [Bessel 级数](https://dlmf.nist.gov/10.2.E2)，$z=t-i\sigma$，$t$ 实，$0\le\sigma\le3/4$ 时，
$$
 |D^rJ_{2iz}(x)|\ll
    x^{2\sigma}(1+|t|)^r|\Gamma(1+2iz)|^{-1}
 \ll x^{2\sigma}e^{\pi |t|}(1+|t|)^{r-1/2-2\sigma}.
$$
第一步对第 $l$ 项用 $\prod_{s=1}^l|s+2iz|\ge l!$，导数只多出 $2iz+2l$，第二步用竖条带 Stirling 界。故 (1b) 可移至 $\Im z=-3/4$，连同一次 $D$ 的新积分为 $O(B^3 x^{3/2})$。只经过 $z=-i/2$。$\cosh(\pi z)$ 的导数在该点为 $-i\pi$，下移时旧积分减新积分等于 $-2\pi i$ 乘留数，贡献为
$$
        (-2\pi i)\frac{2i(-i/2)h(-i/2)}{-i\pi}J_1(x)
                        =2h(i/2)J_1(x).
$$
这与 (1d) 中的权二项相消。对奇整数 $j\ge3$，级数直接给 $|D^r J_j(x)|\ll (1+j)x^j/(2^j j!)$，故其加权和为 $O(x^3)$。

再取 $x\ge1$。由 [Bessel 方程](https://dlmf.nist.gov/10.2.E1)，令 $u=\sqrt x J_\nu(x)$，$p(x)=1+(1/4-\nu^2)/x^2$，则 $u''+pu=0$。在 $p$ 为实数时，
$$
        E=|u'|^2+p|u|^2,\qquad E'=p'|u|^2 .
$$
对 $\nu=2it$、$t$ 实，$p\ge1$ 且递减。用上面 $x=1$ 的两项估计得 $E(x)\le E(1)\ll e^{2\pi|t|}(1+|t|)$。故
$$
        |J_{2it}(x)|+|J'_{2it}(x)|
            \ll x^{-1/2}e^{\pi|t|}(1+|t|)^{1/2}.
$$
代回 (1b)，指数因子被分母吸收，剩下的积分 $\ll B^{5/2}$。对整数 $j\ge1$，[整数阶积分式](https://dlmf.nist.gov/10.9.E2) 给 $|J_j|,|J'_j|\le1$。当 $x\ge2j$，$3/4\le p\le1$ 且递增，故 $(E/p)'=-p'|u'|^2/p^2\le0$，从 $2j$ 处起算得 $E(x)\ll j$。连同 $1\le x\le 2j$ 的直接界，
$$
         |J_j(x)|+|J'_j(x)|\ll \sqrt j\,x^{-1/2}.
$$
用 $\sum_{j\le B}j^{3/2}\ll B^{5/2}$ 即得 (1e)。

### 1.3. 同时估计一段模数

取 $C=2^l Q$，$l=0,1,\ldots$，$C\le c<2C$，令 $Y=N/C$。选固定光滑函数 $\psi$ 支于紧区间，在所有可能的 $\log(4\pi\sqrt{mn}C/(Nc))$ 上等于 1。记 $g_Y(y)=\psi(y)F(Ye^y)$。由 (1e)，
$$
 \|\widehat g_Y\|_1\ll B^3\min(1,Y^{3/2}).                          \tag{1f}
$$
确实，频率按 $T=\max(1,Y)$ 分开，Plancherel 与 Cauchy 给出 $O(T^{1/2}\|g_Y\|_2+T^{-1/2}\|g_Y'\|_2)$。$Y\ge1$ 时两个范数分别至多常数乘 $B^3Y^{-1/2}, B^3Y^{1/2}$，$Y\le1$ 时均为 $O(B^3Y^{3/2})$。固定支撑内跨过 $x=1$ 只改变常数。

下面证明所用的加性大筛。令 $\mathcal R_C$ 收集这段 $Q\mid c$ 的全部既约 $d/c\bmod 1$。两不同分数在圆周上的距离至少 $\delta=Q/(4C^2)$，因为交叉乘积之差与 $cc'$ 都被 $Q$ 整除，最简分数也不会重复。对 $P(y)=\sum b_n\mathrm e(ny)$，指标支撑同 $a$，有
$$
   \sum_{\alpha\in\mathcal R_C}|P(\alpha)|^2
      \le \delta^{-1}\|P\|_2^2+2\|P\|_2\|P'\|_2
      \ll (C^2/Q+N)\sum_n|b_n|^2 .                               \tag{1g}
$$
每个 $\alpha$ 取长 $\delta$ 的中心弧，在弧上用 $|P|^2$ 的平均加导数绝对值的积分控制中心值。各弧内部不交，再用 Parseval 即得。$Q=c=1$ 时模 1 取唯一的类。

在 $g_Y$ 上作 Fourier 反演。每个实频率 $\xi$ 的幂因子分成 $m^{i\xi/2} n^{i\xi/2}$ 与模长 1 的模数因子。展开 Kloosterman 和后，两列的系数是 $\overline{a_m}m^{i\xi/2}$、$a_n n^{i\xi/2}$。对 $(c,d)$ 用 Cauchy，在第二个平方和中将 $d$ 换成 $\bar d$。两次用 (1g) 并计入 $1/c\le1/C$，每个模式至多花 $(N/C+C/Q)\|a\|_2^2$ 的常数倍。结合 (1f)，这段几何和的绝对值至多
$$
       \ll B^3\min(1,(N/C)^{3/2})(N/C+C/Q)\|a\|_2^2 .              \tag{1h}
$$

### 1.4. 收尾和精度

在 $C\le N$ 合计 $N/C$、$C/Q$ 两个几何级数均为 $O(N/Q)$。在 $C>N$，第一项变成 $(N/C)^{5/2}$，第二项变成 $(N/Q)(N/C)^{1/2}$，合计为 $O(1+N/Q)$，也涵盖 $N<Q$。与第 1.1 节的对角相加，证明了 (1a)，从而得到 (1)。整个估计对每个层单独成立，没有以 $\tau(Q)$、$\tau(n)$ 或 $A^\epsilon$ 计费的步骤。

还可**分开**使用 (1b)、(1c) 得到原需的精度。此时 (1e) 的小参数幂改成 $x$，(1h) 中相应改成 $N/C$。令 $M=2+N+Q$。到 $C\le M^{16}$ 为止，$C>N$ 只多花 $O((N/Q)\log M)$。更远处用 [普通 Weil 界](https://arxiv.org/html/1504.05549v3#S4.SS1) $|S(m,n;c)|\ll \tau(c)\sqrt{Nc}$，固定取 $\tau(c)\ll c^{1/8}$。去掉 $Q\mid c$ 后尾和至多
$$
     \ll B^3 N^{5/2}\|a\|_2^2 \sum_{c>M^{16}} c^{-11/8}
     \ll B^3\|a\|_2^2 ,
$$
其中用了 $\|a\|_1^2\ll N\|a\|_2^2$。于是即使不配平权二留数，仍只需 $1+\log M\ll L$。这个备用证明也不需要 355 的预迹核估计。

在仓库根目录用 `mpmath==1.3.0` 运行 `python -B -X utf8 collab/codex/check_371.py`。[脚本](check_371.py) 用有理数检查 50 组模数段共 20,101 个分数的间距与取逆置换。另在 $B=2,4$ 的三个测试点上，对 $F_h$ 及 $D F_h$ 分别沿实轴和下移后的直线作数值积分，加入 (1d) 的权二项后六次比较的最大绝对差小于 $2\cdot10^{-34}$。仅用于检查符号、常数和实现，证明不依赖截断积分。

### 1.5. 另外两个输入

本篇还将使用以下两点。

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
