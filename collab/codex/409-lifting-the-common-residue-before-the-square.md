# 第一次平方时为公共模数的每个解单独记账

## 1. 平衡格和新的充分估计

取 [401 式 (1)–(2)](401-the-balanced-point-with-two-free-right-factors.md) 的独立整格。对每个充分大的偶数 $A$，$L=\log(2A)$，保留原开闭端点、单位中心、四枚左真素数及右真素数 $b$。要求原格的中心化和对任意固定 $J>0$ 为 $O_J(AL^{-J})$。本篇给出不需辅助素数、不带 $T\mid A$ 的充分估计。四个左指数和两个右指数仍满足
$$
  .22999\le x\le y\le z\le.23001,\quad w=1-x-y-z,\quad
  .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad q=\pi+\eta.
$$
左积为 $n$，沿用 $\min(n,A-n)\ge A/L^{C_0}$ 的整格。代表指数的扰动为一致 $o(1)$。按第 2 节将 $e$ 的剩余部分写成 $j p$，$\gamma=\log_A j\in[0,.006]$，$p$ 为真素数。各尺度为
$$
 \begin{gathered}
 S=A^{x+o(1)},\quad D=A^{w+o(1)},\quad N=DS,\quad
 M=A^{y+z+o(1)},\quad MN\asymp_{\log} A,\\
 B=A^{\pi+\gamma+o(1)},\qquad \rho=\eta-\gamma,\quad
 R=A^{\rho+o(1)},\qquad F=N/B,\quad f=x+w-\pi-\gamma,\\
 C=NR,\quad D_*=DR,\quad X=A/(B R),\quad H=C/X,\quad
 h=2q+f-1,\quad V=S/H .
 \end{gathered}                                                      \tag{1}
$$
$B$ 是 $b j$ 的尺度。$C=D_* S$，$H=A^{h+o(1)}$，$X=A^{1-q+o(1)}$。$\asymp_{\log}$ 允许固定对数幂；$\lesssim$ 允许任意小正幂，只在有固定余量时使用。

给定 $1\le G\ll F$ 的二进段 $r\asymp G$。取 $u,v\asymp R$ 为**不同的素数**，$(uv,A)=1$。取 $c_0,d_0$ 为正整数，置
$$
          c=c_0 v,\qquad d=d_0 u,\qquad (c,d)=1.
$$
对每个位置 $\omega=(r,u,v,c_0,d_0)$ 取非负大权 $w_\omega=w_1(c_0/N)w_2(d_0/D)$，$w_i$ 固定光滑紧支于正轴。给定原 $S$ 槽内任一组两两不交的整数区间 $\mathscr I$，令
$$
 \mathcal S_{\omega,I}=\{s\in I:\ s\text{ 为素数},\ s\nmid Ac,\
                                        d_0 s\equiv c_0\bmod r\}.
$$
只要此集非空，$(c d,r)=1$。事实上 $r<u,v,s$，若 $p_0\mid (d_0,r)$ 或 $p_0\mid(c_0,r)$ 为素数，则 $p_0$ 同时整除 $c_0,d_0$。

令 $\Phi$ 为非负光滑函数，支在 $[L^{-C_1},C_1]$，第 $i$ 阶导数 $\ll_i L^{O_i(1)}$。$C_1$ 可依赖格的精度。设
$$
 \begin{split}
    \kappa&=\int_0^\infty\Phi(y)\,dy,\qquad
    X_s=\frac cX\sum_{\substack{Y>0\\d s Y\equiv -A r\bmod c}}\Phi(Y/X),
                  \qquad Z_s=X_s-\kappa,\\
    \mathcal W_G&=\sum_{\omega,I\in\mathscr I}w_\omega
                    \left|\sum_{s\in\mathcal S_{\omega,I}} Z_s\right|^2,
      \qquad \mathcal D_G=C D_* S^2/G .
 \end{split}
$$
这里 $\sum_{\omega,I\in\mathscr I}$ 指对全部位置及 $I\in\mathscr I$ 求和。本文证明只需要对某个固定 $\epsilon_0>0$ 一致地有
$$
      \boxed{\displaystyle
          \mathcal W_G\ll \mathcal D_G A^{-\epsilon_0}.} \tag{2}
$$
**(2) 尚待证。** 与 [407](407-two-divisibilities-in-the-selected-class.md) 相比，这里只用差商 $r$ 本身，保留整个指定类。每次命中给出
$$
                  d s Y+A r=c L_s,\qquad
                  Y\asymp_{\log} X,\qquad L_s\asymp_{\log} X .       \tag{3}
$$
特别地两数都正。第二个尺度由 $d S\asymp C$ 与 $A F=C X$ 得到。这里 $AF=CX$ 由 (1) 按实际尺度精确成立。

## 2. 先留下 $e$ 中唯一的大素数

原 $\mu(e)$ 只在平方自由的 $e$ 上非零。按 [401 第 5 节](401-the-balanced-point-with-two-free-right-factors.md) 对 $\mu(e)$ 自己作选择。取全部 $\le A^{.006}$ 的素因子的积 $j$。若 $j\ge A^{.006}$，选择递增次序首次达到 $A^{.006}$ 的前缀，其指数至多 $.012$。否则若存在素因子在 $(A^{.006},A^{.039}]$，选最小的一个。两种选出的因子均落入 401 式 (7)，按该节的 [326 第 2 节](326-the-complementary-right-factor.md) 估计删去，右真素数权允许作为 $b$ 上的单列。其余必为
$$
           e=j p,\qquad j<A^{.006},\qquad
        p>A^{.039}\ \text{为素数},\qquad \mu(e)=-\mu(j).
$$
因为 $\eta>.006$ 而 $2(.039)>\eta$。这些标签反过来自动没有前述两种选择。故本段可直接写 $\mu(j)$，无须在 $p$ 上引入额外的筛。$j p$ 的原区间先在物理格上处理穿界：对固定 $j$，端点附近 $p$ 的倒数和至多相对带宽加 $O(1/R)$，再用 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 的真行与中心矩。等价地可用有限 Fourier 分离，在 $j,p$ 两列各保留有界复权。所有左槽的对数先分部求和，还原时只需独立子区间上的一致界。

令 $l=b j$，$U=P_x W$，$m=P_y P_z$，其中 $P_x,P_y,P_z,W$ 为左素数槽。$U$ 有唯一表示，$(U,A)=1$，在该范围 $U$ 的素因子均大于 $R$ 的固定幂倍。合并 $l,m$ 上的权，其平方和 $\ll B M L^{O(1)}$。对 $U$ 保留独立素数区间指标 $\alpha_U$，对 $p$ 保留 $|\beta_p|\le1,\ p\nmid A$。下面的替换只在 $l,m$ 上用一次 Cauchy **之后**生效。原 $(l,A)=1$ 时用的是
$$
          D_{lp}(mU)=\mathbf1_{lp\mid A-mU}
                       -\mathbf1_{(mU,lp)=1}/\varphi(lp).
$$

## 3. 公共模数上有多个解时的平方

对任意 $l$，包括 $(l,A)>1$，令
$$
  \mathscr B_l(m)=\{b_0\in(\mathbb Z/l)^\times:b_0m\equiv A\bmod l\},
       \qquad h_l=(l,A),\qquad z_l=\varphi(l)/\varphi(l/h_l).
$$
当 $(m,l)\ne h_l$ 时该集为空。否则约去 $h_l$ 后得到模 $l/h_l$ 的一个单位类，全部单位提升正好有 $z_l$ 个。对每个 $b_0\in\mathscr B_l(m)$，定义
$$
 D^*_{l,p,b_0}(U,m)=\mathbf1_{(U,lp)=1}
      \left(\mathbf1_{U\equiv b_0\bmod l}\mathbf1_{lp\mid A-mU}
                -\frac{\mathbf1_{(m,p)=1}}{\varphi(lp)}\right).
$$
$(l,A)=1$ 时，若 $(m,l)=1$，只有一个 $b_0$，此式等于原差；否则原差为零。于是对 $l,m$ 用 Cauchy，先给每个原位置放入上述标签，再在**非负的平方**中补进所有 $l$。只须对任意固定 $K>0$ 证明
$$
 \begin{split}
 \mathcal V
   &=\sum_l w(l/B)\sum_m\psi(m/M)\sum_{b_0\in\mathscr B_l(m)}
           \left|\sum_{U,p}\alpha_U\beta_p D^*_{l,p,b_0}(U,m)\right|^2\\
   &\ll_K \frac{M N^2}{B} L^{-K}.                                   \tag{4}
 \end{split}
$$
$w,\psi$ 为非负光滑大权，取 $w$ 支在固定正紧区间，$\psi$ 覆盖原 $m$ 区间并只稍加宽，使其与所有原 $U$ 的乘积仍满足 $\min(mU,A-mU)\ge A/(2L^{C_0})$。这可先在独立整格上用相对宽度为足够小负对数幂的过渡带完成。代价为固定阶导数只有固定对数幂界。

固定两份 $U_i,p_i$，$(U_i,l p_i)=1$。写
$$
       j_0=l(p_1,p_2),\qquad L_0=l[p_1,p_2].
$$
每一项都先对 $b_0$ 求和，再取模 $L_0$ 的 $m$ 周期均值。四项各自的无符号均值为
$$
 \begin{array}{c|c}
   \text{真项乘真项}&\mathbf1_{U_1\equiv U_2\bmod j_0}/L_0\\
   \text{两项混合及双中心}&1/(L_0\varphi(j_0)).
 \end{array}                                                       \tag{5}
$$
第一行中，公共标签强制 $l\mid U_1-U_2$。若 $p_1=p_2=p$，两份同余还要求 $lp\mid A(U_1-U_2)$，这只可能给出 $lp/(A,l)\mid U_1-U_2$。与 $l\mid U_1-U_2$ 合并后，因为 $p\nmid A$，最小公倍数正好是 $lp$，即使 $p\mid l$ 也成立。条件满足时 CRT 给唯一的 $m$ 类，真项只选中一个 $b_0$。

以第一份为真时，该份同余选出一个模 $lp_1$ 的 $m$ 类和一个标签。若 $p_2\mid lp_1$，这个 $m$ 自动不被 $p_2$ 整除；否则有 $1/p_2$ 的提升须扣除。除以 $\varphi(lp_2)$ 后都给 (5)。双中心有 $z_l$ 份，含有 $\mathbf1_{(m,L_0)=h_l}$。由于 $p_1p_2$ 与 $A$ 互素，
$$
 z_l\varphi(L_0/h_l)=\varphi(L_0),\qquad
 \varphi(lp_1)\varphi(lp_2)=\varphi(j_0)\varphi(L_0).
$$
因此双中心也给 (5)。若把不同 $b_0$ 的真项先合并再平方，第一行可能只要求 $l/h_l\mid U_1-U_2$，不能作此替换。

## 4. 完整周期和另外三项的误差

先合计 (5) 给出的完整周期。若 $p_1\ne p_2$，$j_0=l$，$(U_i,p_i)=1$ 自动成立。将真周期减去一个中心周期后，短列的双和就是模 $l$ 的单位类方差。对 $l\ll B$ 合计，[276 式 (3)](276-using-composite-divisors-of-the-right-variable.md) 和 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 给任意 $K_1$ 的 $O(N^2 L^{-K_1})$，因为 $B/N\le A^{-.03397+o(1)}$，两枚短素数都大于 $A^{.2299}$。这里只在单位类上对 $U$ 用乘性大筛和一个真素数槽的 Siegel–Walfisz。对 $p_1,p_2$ 的倒数和至多常数，再乘 $O(M/B)$ 得到所需的界。

$p_1=p_2$ 时，周期中以 $O(N+N^2/(BR))$ 计相容对，以 $N^2/\varphi(lp_1)$ 计中心部分，合计
$\lesssim MN+MN^2/(BR)$。对应的实际真乘积也有此界。固定 $m,U_1$ 时 $A-mU_1\ne0$，$l,p_1$ 按除数取，$U_2$ 至多有 $O(1+N/(BR))$ 个值。$U_1=U_2$ 而两素数不同的真项和真均值只需 $\lesssim MN$。这些项均有固定幂节省。

双中心用 (5) 替换的误差由 $m=h_l m'$ 后单位条件容斥给出，每对至多 $\lesssim z_l/(B^2R^2)$。有 $z_l\le h_l$，且 $\sum_{l\asymp B}h_l\lesssim B$，所以总共 $\lesssim N^2/B$。这里 $A$ 可以含高次素数幂。

对第一份真、第二份中心，因标签唯一，待补全的是
$$
 \sum_m\psi(m/M)\mathbf1_{mU_1\equiv A\bmod lp_1}
                    \frac{\mathbf1_{(m,p_2)=1}}{\varphi(lp_2)}.
$$
只需 $(l,U_1 U_2)=1$，无需 $(l,A)=1$。如 [281 式 (4)](281-a-left-prime-in-a-single-residue-class.md)，将 $m=t m'$，$t\mid p_2$ 带 $\mu(t)$，有项时 $(t,lp_1)=1$。零频正是本项的周期。非零频部分乘外权后为
$$
 \frac{M w(l/B)}{t l p_1\varphi(lp_2)}
  \sum_{h'\ne0}\widehat\psi\!\left(\frac{h'M}{t l p_1}\right)
    {\rm e}\!\left(\frac{A h'}{U_1 t l p_1}\right)
    {\rm e}_{U_1t}(-A h'\overline{l p_1}).
$$
固定任意充分小的 $\varepsilon>0$，截在 $|h'|\le A^\varepsilon t B R/M$；尾由足够高阶分部积分支付。展开
$$
     lp_2/\varphi(lp_2)=\frac{p_2}{p_2-1}
          \sum_{d'\mid l,\ (d',p_2)=1}\frac{\mu^2(d')}{\varphi(d')}
$$
和 $(l,U_2)=1$。在每条可用倍数列上保留 $(l,U_1t)=1$。长度 $O(B)<U_1 t$，归一后的总变差 $\ll A^{O(\varepsilon)}L^{O(1)}$，因 $A\asymp_{\log}U_1 M$。补全 $l$ 用 Weil 界，费用
$\lesssim A^{O(\varepsilon)}\sqrt{Nt}\,(U_1t,h')^{1/2}$，因 $(p_1,U_1t)=(A,U_1t)=1$。频率合计最大公因子平方根由除数展开至多为截断长度乘 $A^{o(1)}$。提出 $M/(t B^2 R^2)$，按 $O(N^2 R^2)$ 个标签求和并除以 $MN^2/B$，得
$$
             \lesssim A^{O(\varepsilon)}R\sqrt{N R}/M,
       \qquad \log_A(R\sqrt{N R}/M)=1.5(q+f)-1+o(1)<-.096 .
$$
第二份为真时完全交换两份。完整周期上的对数节省不乘这里的小幂损失。

## 5. 在真同余中换到正的 $Y$

剩下 $p_1=u\ne v=p_2$ 和 $U_1\ne U_2$ 的真乘积减真周期。交换两份取共轭，可只处理 $U_1>U_2$。令
$$
       c_0=U_1,\quad d_0 s=U_2,\quad c_0-d_0s=l r>0,\qquad r\ll F .
$$
两份 $U_i$ 的公素因子与 $l$ 互素，故应整除 $r$，而它大于 $r$。所以 $(c_0,d_0s)=1$。反过来，差式和该互素条件推出 $(l,c_0d_0s)=1$。两枚右素数均小于全部左槽的素数，于是整组条件可写作 $(d s,c)=1,\ d=d_0 u,\ c=c_0 v$。原左、右素数与 $A$ 的单位条件仍保留。

在真项中置
$$
          Y=(A-c_0m)/(lu),\qquad L_s=(A-d_0s m)/(lv).
$$
两者都正，直接相减给 (3)。反过来若 $d sY\equiv-Ar\bmod c$，则
$$
             c_0\mid r(A-l uY),\qquad (r,c_0)=1,
$$
所以 $m=(A-luY)/c_0$ 是整数。代入即有 $A-d_0s m=lv L_s$。只保留 $\psi(m/M)$ 的支撑。令
$$
        W_s(y)=w(l/B)\psi\!\left(\frac{A-luXy}{c_0 M}\right).
$$
在 $s$ 与 $c_0,d_0$ 取原素数位置时，$W_s$ 的支撑包含于 $[L^{-C_1},C_1]$，可把 $C_1$ 取大以固定余量包住整个支撑。$l\le0$ 时直接置 $W_s=0$。有
$$
 \begin{split}
  &w(l/B)\left(\sum_{mU_1\equiv A\bmod lu\atop mU_2\equiv A\bmod lv}
                      \psi(m/M)-\frac{M}{luv}\int\psi\right)\\
  &\hspace{1cm}=\frac Xc\left\{\frac cX\sum_{d s Y\equiv-Ar\bmod c}
                          W_s(Y/X)-\int W_s\right\}.                \tag{6}
 \end{split}
$$
这里左边的求和变量为 $m$，右边为正整数 $Y$。积分项的相等来自 $dy=-c_0\,dm/(luX)$。与直接选任意 Fourier 模式不同，(6) 在扩大 $c_0,d_0$ 之前就把权限制在正轴。以后对任意补入的位置，(3) 中两项同号的事实仍然成立。

## 6. 将 $s$ 的依赖留在外面

这里可以只用对数幂宽度的**非负**小区间权。取固定 $0\le\phi\in C_c^\infty((-1,1))$，$\sum_{j\in\mathbb Z}\phi(x-j)=1$；可把一个在 $[-1/2,1/2]$ 上为正的帽除以它的周期和。取 $T_0=L^{B_0}$，$B_0$ 足够大，写
$$
     W_s(y)=\sum_\nu W_s(\nu/T_0)\phi(T_0 y-\nu)
                        +O(L^{C_3}/T_0).                            \tag{7}
$$
这里只用 $W_s$ 的一阶导数，$C_3$ 与 $B_0$ 无关。有贡献的 $\nu$ 有 $O(T_0)$ 个，$\Phi(y)=\phi(T_0 y-\nu)$ 仍支在指定正区间，$\kappa=1/T_0$。误差只取在 $l\asymp B$ 和 $0<y\le C_1$，同时作用于 (6) 的求和及积分。

为支付点态误差，需在原位置上按绝对值合计。积分部分每项代价 $O(X/C)$，有 $O(L F N D R^2(1+S/F))$ 个位置含 $s$ 的选择。这里按 $r$ 分段，每段至多 $O(G N D R^2(1+S/G))$，所有段合计允许另乘 $O(L)$。总费用为 $O((MN^2/B)L^{O(1)})$。

求和部分的每个误差命中仍还原一个 $|m|\ll M L^{O(1)}$ 的整数。置 $x_i=|A-mU_i|>0$，固定 $m,U_1,U_2,l$ 时右素数对至多有 $\tau(x_1)\tau(x_2)$ 种。用两份平方覆盖，估计第一份时由 $l\mid x_1$ 选择 $l$，再以 $O(N/B)$ 计 $U_2\equiv U_1\bmod l$。总数至多
$$
    \ll (N/B)\sum_{m,U_1}\tau(x_1)^3\ll (MN^2/B)L^{O(1)} .
$$
$m\ne0$ 时按 $|mU_1|$ 的除数计并用普通矩的 Cauchy；$m=0$ 时 $N\tau(A)^3\ll NM$。第二份同理。因此可先按所求精度定 $B_0$，再对每个小区间使用 (2)。

在原 $s$ 区间上将 $l$ 代作 $(c_0-d_0s)/r$。$W_s(\nu/T_0)$ 的大小及关于 $s$ 的总变差均为固定对数幂。确实在 $w$ 的支撑内 $l/B$ 单调通过固定区间，换成对此坐标积分，$u B X/(c_0 M)\asymp_{\log}1$。

关于 $s$ 分部求和后，用 [407 第 2 节](407-two-divisibilities-in-the-selected-class.md) 的二分树。每个变端点区间至多是每层两个节点的并，故最大区间和的平方被 $O(L)$ 乘全部层的节点平方和控制。每层正好给出第 1 节的一个 $\mathscr I$。这时对 $r,c_0,d_0,u,v$ 用 Cauchy，有 $O(G C D_*)$ 个外位置，$X/c\ll X/C$。唯一的指定类正是 $d_0s\equiv c_0\bmod r$，无需补入其他类。在非负平方中放宽 $c_0,d_0$ 到光滑大权，保留 $(c,d)=1$ 和 $s\nmid c$。于是每块的界为
$$
     \ll L^{O(1)}\frac{X}{C}\,(G C D_*\,\mathcal W_G)^{1/2}
$$
其中已计入对数幂个区间的费用，且
$$
             \frac XC\,(G C D_*\,\mathcal D_G)^{1/2}
                  =X D_* S= A N/B\asymp_{\log} MN^2/B .
$$
这说明 (2) 足以给 (4) 以及原目标。该规约没有使用 407 的混合项估计，也不需要对 $A$ 取平均。下一步须在 (2) 中比较两枚不同 $s$ 同时命中 (3) 的次数和它的主项。

## 7. 复验

运行 `python -B collab/codex/check_409.py`。[整数程序](check_409.py) 比较 765 个解集的大小、1,329 组完整周期的四个有理均值。935 组公共模数与 $A$ 不互素，其中 147 组还有 $p_1\mid l$。若把不同标签合并，66 组真乘积会算错。另在 261 组双同余中逐项还原 783 次正整数命中和积分缩放。

[CommonResidueLift.lean](CommonResidueLift.lean) 的 8 条局部引理在锁定的 Lean 4.36.0 下通过。它们涉及单位标签唯一性、相同右素数时的整除、中心分式、(3) 双向代回及尺度。公理只有 `propext`、`Classical.choice`、`Quot.sound`。完整周期的一般计数、大筛、混合项和分离仍须书面复核。
