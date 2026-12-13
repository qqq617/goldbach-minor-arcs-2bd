# 指定小素因子记录时，回到单个反射 $n+m=A$

## 1. 结论和限制

$A$ 是充分大的偶数，取 $x=A,\ L=\log(2A)$。按 [428](428-dilation-graphs-at-an-arbitrary-coprime-step.md) 第 1、4 节选小组和大组，删除整除 $A$ 的素数。可取
$$
        (a,b,c,d)=(.13,.24,.34,.46),\qquad
             1/2\le V_g\le2 .                                      \tag{1}
$$
删前在两段规定的范围内依次累计 $1/p$ 至 1 后另起一组，去掉末段未满者，Mertens 公式给出所需组数。指数所留间隔吸收 $\log A$ 与 $\log(2A)$ 的差别。称所有组素数为标签素数。写
$$
     \Omega_{\mathbf t}(u)=\prod_g\mathbf1_{\omega_g(u)=t_g},\qquad
     P(u)=\prod_{g}\prod_{p\in P_g,\ p\mid u}p .
$$
当所有 $t_g=t$ 时记为 $\Omega_t$。

设 $G$ 如 [426 式 (1)](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md)，$jk\le A^{.60}$，所有 $jk$ 避开标签素数，$k$ 与 $A$ 互素且无 $\le\exp(L^{1/8})$ 的素因子。设 $f$ 为任意满足
$$
         |f(u)|\le L^C\tau(u)^C,\qquad f(pu)=f(u)
                             \quad(p\text{ 是标签素数})              \tag{2}
$$
的函数。两权 $\Psi_1,\Psi_2$ 光滑，支在 $[L^{-C},2]$，第 $j$ 阶导数 $\ll_j L^{C(j+1)}$，$C>0$ 固定。可取 $\xi_1,\xi_2\in[-L^C,L^C]$。在 428 载明的图定理及 426 的书面输入下，对任意固定 $J>0$，
$$
 \boxed{\displaystyle
 \left(\prod_g V_g^{-2}\right)
 \sum_{\substack{u+v=A\\u,v>0}}
 \frac{\Psi_1(u/A)\Psi_2(v/A)}u\,
      f(u)G(v)\,\Omega_1(u)\Omega_1(v) P(u)^{i\xi_1}P(v)^{i\xi_2}
                    \ll_J L^{-J}.}                                 \tag{3}
$$
特别地左、右两端各组都恰有一枚**不同**的标签素数，允许高次幂。归一化因子和其倒数均只有固定对数幂。将 $\Psi_1(y)$ 换成 $y\Psi_1(y)$，就得到无 $1/u$ 的 $O_J(AL^{-J})$。此处 $\xi_i$ 的作用是保留标签乘积上的光滑大小条件。

例子是 $f(u)=\sum_{d\mid u}a_d$，其中 $a_d$ 有除数和对数幂包络，并且 $d$ 避开所有标签素数。可让 $d$ 为三枚 $.23$ 次幂尺度素数之积，给自由余因子加区间时须另行分离条件。$G$ 可用 $k$ 为 $.50$ 和 $.0625-\gamma$ 两个尺度素数的积，$j$ 在 $\gamma\le.0051$ 的尺度，仍须满足避开条件。

**这没有覆盖原四素数。** 原左积 $u$ 在此例的每个标签组都没有素因子。类似地，本篇也没有从 (3) 中删去右记录的限制。[426 式 (9)](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 的短中心估计未带右记录，不能直接给 (3) 换中心。

## 2. 对物理图求和

在 428 中取步长 $-A$，$M$ 依其定理选择。对模式 $\nu$，共享及辅助乘积写作 $D_R,D_C$，$D=D_R D_C$。每条边的源为 $n>0$，目标为 $n-AD=-m<0$。只保留 $\Omega_M(n)\Omega_M(m)=1$ 的边。由此衰减为 1，端点函数对排列不变，可在求和中去掉两端排列投影，按原槽位规则使用 $K_\nu$。考虑总和
$$
 \mathcal B=\lambda_M\sum_\nu\mathbb E_{\mathbf r}\!
      \sum_{\text{上述边}}
         \left(\prod_g V_g^{-t_g}\right) K_\nu
         \frac{\Psi_1(n/(AD))\Psi_2(m/(AD))}{n}
               f(n) G(m)\,
       P(n)^{i\xi_1}P(m)^{i\xi_2}D^{-i(\xi_1+\xi_2)} .              \tag{4}
$$
边内含全部有序列表，辅助抽样的禁用条件保留在边指标，未重新归一。先证 $\mathcal B\ll_J L^{-J}$。

令 $D_{\max}=\exp((M-1)s L^d)$。在 $[A/L^C,A D_{\max}]$ 上作 $O(L)$ 个源二进块 $I=[X,2X)$，$X=A^{1+o(1)}$。对原支撑，$n/(AD)$ 和 $m/(AD)$ 均在 $[L^{-C},1]$，故可在每块先限制
$$
                       X L^{-C}\le m\le 2X L^C .                    \tag{5}
$$
这里用负目标的绝对值，未使用 $AD=o(X)$。

检查两个端点的范数。若 $h=f$ 或 $G$，则 $h$ 对乘标签素数不变，并在去掉所有标签因子后满足相同的固定次除数包络。这里 $G$ 用 426 第 2 节。取 $r=2,4$ 和 $Y=X,2X L^C$，有
$$
 \begin{aligned}
 \lambda_M\sum_{1\le n\le Y}\Omega_M(n)
       \sum_{\mathbf p\ {\rm 合法于}\ n}|h(n)|^r
 &\le \lambda_M \sum_{\mathbf p\ {\rm 各组内互异}}
       \sum_{z\le Y/\prod p}|h(z)|^r\\
 &\ll Y L^{C_7}\prod_g V_g^{-M}
          \sum_{\mathbf p\ {\rm 各组内互异}}\frac1{\prod p}
   \le Y L^{C_7}.                                                   \tag{6}
 \end{aligned}
$$
第一步除去列表中每枚素数的一份即可。最后放开重复。$C_7$ 与 $M$ 无关，这避免了把 $(M!)^s$ 用在选图精度之前。

取 $\Phi(t)=\Psi_1(e^t)\Psi_2(1-e^t)$，在 $t=\log(n/A)-\log D$ 作 Fourier 反演。对每个频率 $\zeta$，由 (4) 得到 $X^{-1}$ 乘 428 的配对，图频率为 $-\zeta-\xi_1-\xi_2$，源测试函数为
$$
   \overline{\mathbf1_I(n)\Omega_M(n)(X/n)f(n)P(n)^{i\xi_1}(n/A)^{i\zeta}},
$$
目标函数在 $-m$ 上取 $\mathbf1_{(5)}\Omega_M(m)G(m)P(m)^{i\xi_2}$，其余延零。取两函数的二范数指数 $C_3$ 和源四次矩指数 $C_4$ 足以覆盖 (6)。对 $|\zeta|\le L^{C+3}$，图取统一频率范围 $L^{C+4}$，按 428 式 (2) 得上界 $O(L^{-E+2C_3})$。$\|\widehat\Phi\|_1\ll L^{O_C(1)}$，先据此和块数选 $E$，再定图参数。尾部仅用 428 第 2 节的绝对行列和。由于
$$
      |\widehat\Phi(\zeta)|\ll_j (1+\log L)L^{C(j+2)}|\zeta|^{-j},
$$
在图参数固定**后**选择足够多次分部积分即可。由此证明 (4) 的界。

## 3. 约掉共享标签

固定模式和槽位。共享标签的积 $D_R$ 同时整除 $n,m$，写 $n=D_R u,m=D_R v$，则
$$
        u+v=A D_C=:Y,\qquad
 \frac{\lambda_M\prod_g V_g^{-t_g}}{D_R u}
      =\frac1u\prod_g V_g^{-2t_g}
           \prod_{g,\ i\ {\rm 共享}}\frac1{V_g p_{g,i}} .           \tag{7}
$$
每组恰有 $M-t_g$ 个共享槽。故可将它们先视作独立抽样，再施加原来的限制。$f(n)=f(u),G(m)=G(v)$；所有不共享的标签必定在相应的 $u,v$ 上。

下列任一事件的总影响均 $\ll_{J'}L^{-J'}$，$J'$ 任意。

1. 共享列表有重复，有共享标签整除 $uv$，或共享标签与辅助标签相同。
2. 有辅助标签整除 $uv$。

具体地，给定 $\mathbf r,u,v$，事件 1 的抽样概率 $\ll_M (s^2+s L)e^{-L^a}$，用每一份概率的最大点质量及 $uv\le Y^2$ 的不同素因子数即可。事件 2 对固定 $\mathbf r$ 至多占 $O_{m_0}(s Y e^{-L^a})$ 个 $u$。这些计数都可以先放掉精确记录。因为给 $u$ 配上自由有序列表的方式至多
$$
       2^{\omega_{\rm all}(u)}\prod_g t_g!
                         \le \tau(u) L^{O_{m_0}(1)},
$$
先选自由标签的集合再排列，$\omega_{\rm all}$ 计所有不同素因子。$v$ 同样。其余权除 $1/u$ 和 $\sup |K_\nu|$ 外至多 $L^{O(1)}\tau(u)^{O(1)}\tau(v)^{O(1)}$，支撑上 $1/u\le L^C/Y$。对 $u$ 做 Cauchy，利用 $u$ 和 $Y-u$ 各自的固定次除数矩，足以支付两种误差以及 $\sum_\nu\sup|K_\nu|$。这一论证同时适用于原组合和放开限制后新加入的组合。

在其余情形，精确的 $\Omega_M(n)\Omega_M(m)=1$ 等价于 $\Omega_{\mathbf t}(u)\Omega_{\mathbf t}(v)=1$，自由列表恰是这些记录的全部排序。若两张自由列表共有素数 $p$，它整除 $A D_C$，与 $p\nmid A$ 及事件 2 已排除矛盾。反向重建原边时因而没有额外排斥条件。又有
$$
    P(n)^{i\xi_1}P(m)^{i\xi_2}D^{-i(\xi_1+\xi_2)}
       =P(u)^{i\xi_1}P(v)^{i\xi_2}D_C^{-i(\xi_1+\xi_2)} .
$$
右边不含共享标签，$K_\nu$ 也不含。于是以同样的误差放掉事件限制，共享抽样合计为 1。辅助表内部始终允许重复，没有改动其概率律。

## 4. 对比较项用两个乘子的估计

原模式每组 $t_g=1,\ D_C=1,\ K_0=1$，(7) 正好给出 (3) 的左端，无阶乘或额外密度因子。其他模式用 [428 式 (6)](428-dilation-graphs-at-an-arbitrary-coprime-step.md)。每个可分项上的辅助因子可吸收 $D_C^{-i(\xi_1+\xi_2)}$，因为 $D_C=d e$ 分成两个互不相交的大组块的乘积。两块均非空，大小和抽样重数满足 [427 第 4 节](427-reflected-correlations-at-products-of-two-dilations.md)。两端自由排序分别求和后，模至多 $\prod_g t_g!\le L^{O_{m_0}(1)}$，只依赖相应端点的记录。归一化 $\prod_g V_g^{-2t_g}$ 也只花固定对数幂。

选一小组 $P_{g_*}$ 作 [426](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 的 $\mathscr P$，其余取为 $\mathscr R$。在 $v$ 上 $t_{g_*}=1$，排序系数不读此组，故右端点除 $G(v)$ 外的全部记录权正是 426 第 1 节的 $B_0(v)$，其中 $z_p=p^{i\xi_2}$。左端点允许任意记录权。因此每个可分项由 [427 式 (5)](427-reflected-correlations-at-products-of-two-dilations.md) 得任意固定对数节省。在图参数固定后再取该节省的幂，足以支付全体比较项绝对系数和。由 (4) 的界，得到 (3)。

## 5. 一项可用的扩展和复验

若有另外一些素数集与图标签组不相交，素数均与 $A$ 互素、大小在 426 规定的 $\mathscr R$ 范围内，可以在右端再乘它们的任意对数幂大小的记录权。它们在 (4) 至 (7) 之间不变，最后并入 $\mathscr R$。按 426 第 7 节，$j$ 可含这些额外的素数，仍不能含图标签。左权也可依赖额外的记录，只须保持 (2)。不能由此给图标签本身任意删组。

[有限复验](check_429.py) 同时枚举原边及约去共享后的组合，分别核对无碰撞项、放开后新增的项和原模式。[局部形式化](ReflectedRecords.lean) 检查整数换元、调和质量和截断。两者均未验证图的解析输入或原四素数估计。

程序核对 536 份无碰撞组合的逐项有理数质量，另计 4,168 份放开后的组合和 404 份共享素数重复整除的原边。锁定 Lean 4.36.0 下 9 条局部定理通过，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。
