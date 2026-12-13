# 平衡点上只留辅助素数的非零频率类

## 1. 用真素数给出另一条充分估计

直接取 [401 式 (1)–(2)](401-the-balanced-point-with-two-free-right-factors.md) 的平衡格，保留真左素数、真右素数 $b$、$\mu(e)$、整数端点和单位中心。$A$ 逐个取充分大的偶数，$L=\log(2A)$。以下不需要 401–403 的右筛权替换。先写出余下需要的估计。用 $S,D$ 表示 $P_x,W$ 的尺度，$M$ 表示 $P_yP_z$ 的尺度，$B,E$ 表示 $b,e$ 的尺度。设
$$
 \begin{gathered}
 N=DS,\quad F=N/B,\quad H=L^{C_1}B E^2/M,\qquad
 f=x+w-\pi,\quad h=2q+f-1,\quad q=\pi+\eta,\quad \rho=\eta,\\
 .22999\le x\le y\le z\le.23001,\quad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\\
 \alpha=.0395,\quad P=A^\alpha,\qquad
       .03998\le f\le.04003,\quad .16494\le h\le .16503 .
 \end{gathered}                                                       \tag{1}
$$
$NM\asymp_{\log} A$，$\log_A F=f+o(1),\ \log_A H=h+o(1)$。所有代表指数的扰动为一致 $o(1)$。$\lesssim$ 可损任意预定小幂及固定对数幂，只用于已有固定余量的估计。

取以下标签，$a$ 仅在本篇表示辅助素数，并非原式的左槽。
* $a\in(P,2P]$ 为素数，$a\nmid A$。$1\le\delta\le L^{C_2}$，$T\mid A$ 固定。$g$ 为正整数，$a g\ll F/\delta$，可按二进块取 $g$。特别是 $a\nmid \delta g T$。
* $u,v\asymp R=E/\delta$，$(u,v)=1,\ (uv,aA)=1$。$s,t\asymp S$ 为不整除 $A$ 的素数，
$$
                       s\ne t,\qquad a g\delta T\mid s-t .
$$
* $c=c_0 v$，$c_0$ 取所有正整数，$(c,u s t)=1$。这里允许 $a\mid c$。$w_1,w_2$ 是正紧区间上的光滑非负大权。$|\lambda_s|\le1$，$\psi$ 是实轴上的光滑紧支函数。光滑权的各固定阶导数允许固定对数幂。固定分离模式后，$\lambda_s$ 对全部外层位置共用，见第 5 节。两频率 $h_1,h_2\ne0$，写
$$
 k=h_1t-h_2s,\qquad
 \Psi_{12}=\psi(h_1/H)\overline{\psi(h_2/H)},\qquad
 S(m,n;c)=\sum_{x\bmod c}^{*}\mathrm e_c(m\bar x+n x).
$$
$k$ 自动非零，因为 $H$ 比 $S$ 小固定幂。Fourier 变换取负号。

我们需要对这些范围证明如下**单侧**界，某个固定 $\epsilon_0>0$ 即可。
$$
 \begin{split}
 \mathcal R={}&
 \sum_{a,g,u,v,s,t}\lambda_s\overline{\lambda_t}
    \sum_{h_1,h_2\ne0}\Psi_{12}
    \sum_{\substack{c_0\\(c,u s t)=1}} w_1(c_0/N)\frac{D}{a c}\\
 &\qquad\quad\cdot\sum_{\substack{j\in\mathbb Z\\a\nmid j}}
        \widehat w_2\left(\frac{j D}{a c}\right)
        \mathrm e_a(j\overline{s v})\,
                   S(A g k\overline{u s t},j;c),\\
 &\boxed{\displaystyle
          \operatorname{Re}\mathcal R\ll
                    \mathcal D A^{-\epsilon_0},\qquad
        \mathcal D=\frac{D^2 S^3 R^2}{F}.}                         \tag{2}
 \end{split}
$$
各项的逆元取所在模数。$\mathcal R$ 的有序和包含共轭项。另要求在 $\psi(y)=\chi_0(y)\mathrm e(\ell y/C_3)$ 时允许 (2) 的常数随整数 $\ell$ 至多按固定多项式增长，其中 $\chi_0$ 是固定紧支光滑帽，$C_3$ 为固定正数。困难处是 $|j|$ 可达 $P S R A^{o(1)}$，其指数约 $.332$。下文证明在已引用的书面输入下，(2) 蕴含原格对每个 $J>0$ 的 $O_J(AL^{-J})$。**(2) 待证。**

## 2. 在原始右权上先分组

把 $U=P_x W$ 放在内列，$m=P_yP_z$ 放在外列，$l$ 是放宽后的 $b$。仍可在小格上先去掉左侧重数、跨列排序及对数权，按 [304 第 2 节](304-four-slots-through-21-over-40.md)、[326 第 2 节](326-the-complementary-right-factor.md) 处理。给每一行插入对 (1) 中辅助素数 $a$ 的等权平均。删去 $a\mid e$，因为每个 $e$ 只有 $O(1)$ 个这样的素因子，而可用的 $a$ 有 $\gg P/L$ 个，绝对值总和在真行及中心均为 $A L^{O(1)}$。原 $b$ 是大于 $2P$ 的素数。按 $U\bmod a$ 分组，对 $m,l,a$ 和该类作 Cauchy。依 [278 第 2 节](278-the-whole-large-third-prime-range.md)，两个平均因子足以支付 $\sum_a(a-1)$，只须对任意 $C_4$ 证明
$$
 \sum_a\sum_{\substack{l\\(l,aA)=1}}w(l/B)
 \sum_{i\bmod a}^{*}\sum_m w_0(m/M)
 \left|\sum_{\substack{U\equiv i\bmod a\\ e,\ (e,aA)=1}}
                 \alpha_U\mu(e)D_{le}(mU)\right|^2
              \ll_{C_4}\frac{MN^2}B L^{-C_4}.                      \tag{3}
$$
这里 $\alpha_U$ 是两个独立素数区间的乘积标签，按 $c_0$ 和 $d_0 s$ 记两份 $U$，$d_0$ 为 $W$ 槽。$w,w_0$ 为光滑大权，在 $m$ 上可用 [402 第 5 节](402-the-balanced-point-as-an-integer-sum.md) 的二阶 Gevrey 帽。

核查 [284 第 3 节](284-the-balanced-three-prime-window.md) 的第一轮，写 $e_1=\delta u,\ e_2=\delta v,\ (u,v)=1$，$\delta=(e_1,e_2)$。所有左素因子都大于 $E$ 的固定倍，故两份 $U$ 与两份 $e$ 交叉互素。

* 完整周期照 284。$\delta\le L^{C_2}$ 时，对每个 $a,l,\delta$，在模 $a$ 的各个单位类内取模 $l\delta$ 的单位类方差。把各类均值统一为总均值只会增大平方和。所得模数 $a l\delta$ 中固定 $\delta$ 时每个值只有 $O(1)$ 种 $a$。在 $\delta$ 固定时
  $\sum_{(e_1,e_2)=\delta}1/[le_1,le_2]\ll1/(l\delta)$。
  由 $P B L^{C_2}/N\le A^{-.00048+o(1)}$，[277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的本原大筛、诱导误差及一枚素数上的 Siegel–Walfisz 适用。权中 $a\nmid e_i$ 与类向量无关。
* 大 $\delta$ 时的真乘积先固定 $m,c_0$，从非零差取 $l,\delta$ 后，有 $O(1+N/(a l\delta))$ 个可能的第二份整数。两份除数权先用平方和覆盖，交换两份，如 284。合计 $a$ 后相对费用为 $L^{O(1)}(PB/N+L^{-C_2})$。真周期数 $O(N+N^2/(a l\delta))$ 个相容对，双中心及混合周期也按单位类密度计。相同左积另费 $L^{O(1)} PB/N$。先取 $C_2$，再定小导子精度。
* 混合项减周期按 [281 式 (4)](281-a-left-prime-in-a-single-residue-class.md) 补全 $l$。新增 $(l,a)=1$ 放进已有容斥。$U_1\equiv U_2\bmod a$ 只减少对数，甚至逐 $a$ 舍弃该限制，费用也只有 $\lesssim PE\sqrt{NE}/M$，指数 $\alpha+1.5(q+f)-1<-.056$。双中心减周期同样多付 $P$ 仍有余量。

小 $\delta$ 下真乘积减周期只剩
$$
          c_0-d_0s=\pm l\delta a g,\qquad g>0,\quad ag\ll F/\delta .
$$
在 $(l,a)=1$ 的原位置，若两份左积有公共素因子，它与 $l\delta$ 互素而大于 $a g$，矛盾。因此可加 $(c_0,d_0s)=1$，再用差式还原其余单位条件。接着展开 $\mathbf1_{a\nmid l}=1-\mathbf1_{a\mid l}$，两项均保持差式、左互素和相同的 $g$ 范围。第二项只把 $s$ 所在类的模数再乘 $a$。这可能让辅助素数的平方进入余类。为避免这一点，先在真行和真周期上删去该修正。固定 $m,c_0$ 从非零差选 $l,e_1$，只需在 $a\mid l$ 的 $O(1)$ 个 $a$ 上数 $O(1+N/(a l\delta))$ 个第二份整数，再取 $e_2$。周期则以 $O(B/a)$ 个 $l$ 和同样的相容对数计算。费用为 $\lesssim B/N+1/P$，所以可直接去掉 $(l,a)=1$。这里保留 $(l,A)=1$ 至该步骤完成。

展开 $(l,A)=1$ 的容斥，固定 $T\mid A,\ T\mid l$。左互素及差式保证扩大后仍满足两行 CRT，所有 $T$ 只需除数级求和。在 $m$ 上作 Poisson，非零频率 $h_1$ 的有理相位按 284 式 (5) 为
$$
               \mathrm e_{c_0v}(A a g h_1\overline{d_0 s u}) .
$$
另一符号作共轭。归一化实相位参数 $\ll_{\log} AH/(N B E^2)$ 只为对数幂。按 284 第 4 节先在 $h_1/H$ 上保留整条光滑帽，再在 $s$ 上分部求和。$l/B$ 关于 $s$ 单调，不损 $F/(a g)$ 一类长度比。各 Fourier 模式的任意阶衰减支付第 1 节所说的多项式损失。提出 $M/(BE^2)$ 后目标为 $N^2 E^2$ 乘节省因子，$\delta$ 的固定对数幂随同处理。

## 3. 在平方内保留模 $a$ 的指定类

记 $b_0=g\delta T$。对 $a,g,c_0,d_0,u,v$ 用 Cauchy，位置数 $\lesssim F N D R^2$。$s$ 的指定类来自 $c_0\equiv d_0s\bmod a b_0$。因 $d_0$ 是不整除 $A$ 的大素数，$(d_0,a b_0)=1$。只放宽模 $b_0$ 的类，模 $a$ 仍是唯一指定的类。固定 $s\bmod a$ 为 $i\ne0$，取
$$
              c=c_0v,\qquad \lambda\equiv\overline{i v}\pmod a,
                       \qquad d_0=c\lambda+a z_1 .
$$
原来 $(a,c)=1$，故相位变成 $\mathrm e_c(A g h_1\overline{z_1 u s})$。按 [347 第 3 节](347-keeping-the-quotient-with-two-outer-factors.md)，**此时**才以非负光滑权放宽 $c_0,d_0$，补进 $a\mid c$；对新增位置直接使用新相位。写
$$
 Z_i(r;c,u)=
     \sum_{\substack{s\equiv i\bmod a,\ s\equiv i_0\bmod b_0\\(s,c)=1}}
      \lambda_s\sum_{h_1\ne0}\psi(h_1/H)\,
                  \mathrm e_c(A g h_1 r\overline{u s}).
$$
$i_0$ 与外标签在 $Z_i$ 中省略。现在的充分目标是以下非负和小于 $\mathcal D$ 一个固定幂
$$
 \mathcal W=
 \sum_{a,g,u,v}\sum_{\substack{c_0\\(c,u)=1}} w_1(c_0/N)
    \sum_{i\bmod a}^{*}\sum_{i_0\bmod b_0}
     \sum_{(z_1,c)=1}
       w_2\left(\frac{c\lambda+a z_1}D\right)
                    |Z_i(\overline{z_1};c,u)|^2 .                  \tag{4}
$$
确实 $(N^2 R^2)^2/(F N D R^2)=\mathcal D$。固定原 $d_0,c_0$ 至多有一个 $i$，因此 (4) 没有另付 $a$。展开平方即有 $a b_0\mid s-t$。对 $z_1$ 作 Poisson 正好给出 (2) 的核，但还包括 $s=t$ 和 $a\mid j$。

将 (4) 的 $\lambda$ 换为 $\lambda+\ell$，对 $\ell\bmod a$ **取平均**，称为 $\mathcal W_0$。平移整数代表不改变求和。Poisson 后对应 $\mathrm e_a(j\ell)$ 的平均，恰好只留 $a\mid j$。同样记 $\mathcal W_{=}$ 为在 (4) 中把每个分量 $s$ 取平方后相加，$\mathcal W_{=,0}$ 为该项的平移平均。于是
$$
 \mathcal W=\mathcal W_0+\mathcal W_{=}-\mathcal W_{=,0}
                      +\operatorname{Re}\mathcal R
       \ \le\ \mathcal W_0+\mathcal W_{=}+\operatorname{Re}\mathcal R .
                                                                    \tag{5}
$$
这里 $\mathcal W_{=,0}\ge0$。将分别估计前两项。在第二次平方以前直接取上述平移平均没有这种上界。

## 4. 相同标记素数时只把 $s$ 放入层一次

先估 $\mathcal W_{=}$。记 $C=NR,\ D_*=DR$，忽略固定对数幂有 $C=D_* S$。若 $h_1=h_2$，固定 $i=s\bmod a$ 后 $z_1$ 只有 $O(D/a)$ 种。相对于 $\mathcal D$ 的对角费用为
$$
                      \lesssim \frac{F^2 H}{P S} .                  \tag{6}
$$
中心点的指数为 $-.0245$，未保留指定类时为 $+.015$。

若 $h_1\ne h_2$，写 $b=g(h_1-h_2)$，此处 $b$ 仅是频率。相位中只需 $u s$ 的逆，补全后是
$$
 \frac{D}{a c}\widehat w_2(jD/(a c))\,
             \mathrm e_a(j\overline{s v})\, S(A b\overline{u s},j;c).
$$
这一步**不取** $u s^2$。$j=0$ 时按 $v,c_0$ 合并，利用 $\sum_{c\asymp C}(A b,c)/c\lesssim1$，每个 $c$ 至多有除数个拆分。该项相对费用 $\lesssim F^2 H^2/(P D R S^2)$，指数小于 $-.45$。

$0<|j|\asymp J_1\lesssim J_*=P S R$，$|b|\asymp K\ll K_*=gH$。用 [295 式 (3)](295-two-cusp-product.md) 的两尖点估计，取层 $Q=u s v$，几何模数 $c$ 为 $v$ 的倍数且与 $u s$ 互素。$(u s,v)=(A,Q)=1$，没有要求 $g$ 与层互素。加性相位属于 $j$ 权。按 284 第 5 节分离光滑权。固定 $g$，差频率权二范数 $\lesssim H^{3/2}(K/K_*)^{1/2}$，因其为 $g$ 的倍数，每个值至多 $O(H)$ 个表示。Bessel 自变量的平方在固定对数幂以内为
$$
               \frac{A K J_1}{u s C^2}
              \asymp_{\log}\frac{ag}{F}\frac{J_1}{J_*}\frac K{K_*}.
$$
小块由两个平方根支付，$\theta=7/64$。提出 $\lesssim D\sqrt{R S}/P$，位置数 $\lesssim F S R^2$。合计后相对费用
$$
 \lesssim \frac{F^2 R H^{3/2}}{D S\sqrt P}
      (F/P)^\theta
      \left(1+\frac{\sqrt A}{S R^2}\right)^{1/2}
      \left(1+\frac{F H}{R}\right)^{1/2}.                         \tag{7}
$$
在 (1) 中指数小于 $-.025$。若按 347 末段未约去的 $s^2$ 估计，中心点原有的正指数 $.01625$ 并不够用。

## 5. 平移平均，先看 $a\nmid c$

在 $\mathcal W_0$ 中令 $d_0=c(\lambda+\ell)+a z_1$。当 $a\nmid c$ 时每个整数 $d_0$ 对应唯一的 $\ell\bmod a$ 和 $z_1$，相位回到 $\mathrm e_c(A a g h_1\overline{d_0u s})$。保留 $1/a$。将 $c=c_0v,\ d=d_0u$ 合并成两列，以下先核查 $\lambda_s$ 的共用性。

在第 2 节，$s$ 是区间素数，$\alpha_U$ 是两个独立区间权的乘积，$\mu(e)$ 在外面。按 284 第 4 节，对每个 $h_1$ 的 Fourier 模式，$s$ 上的有界变差系数用分部求和，产生的变端点区间再用有限 Fourier 展开。具体地，在包含 $s$ 支撑的整数周期 $L_0\asymp S$ 上，变端点区间指标的第 $j_0$ 个系数模长 $\ll (1+|j_0|)^{-1}$，$|j_0|\le L_0/2$。固定 $j_0$，内列只取原素数区间权乘 $\mathrm e_{L_0}(j_0 s)$。所有外部依赖留在第二次 Cauchy 前的外列，其平方所用上界一致。故全篇只要求 $\lambda_s$ 对 $u,v,c_0,d_0$ 共用。上述分离最多另付对数幂。

由此，合并后的重数可按除数界支付。保留 $(c,d)=1$，在非负平方内改用 $c/C,d/D_*$ 的固定大权。所得正是 [284 式 (7)](284-the-balanced-three-prime-window.md) 乘 $1/a$，其中原差商取 $a g$，类模数为 $a b_0$。若 $a g$ 给定，$a$ 的选择数为除数级。目标 $\mathcal D=D_*^2 S^3/F$ 与其归一化一致或更大。

* 对角费用已是 (6)。补全零频相对费用 $\lesssim F H^2/(P D_* S)$，用 $a g\mid s-t$ 及 $F<S$。
* 不同素数时，用 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md)，指数至多
  $$
          E_0+(.25+f/4-x)_+-\alpha,\qquad
            E_0=f+h+x/2-w-\rho .
  $$
  因 $10x<27h$ 且 $x/4<h$，无其余正部。$E_0=q+f+1.5x-1<-.052$。
* 同一素数时，不用 326 中单独要求 $7/64+f+h/2-x<0$ 的简写。按 284 第 5 节把整项相加，指数为 $E_0+7/64+f+h/2-x-\alpha<-.089$。

三处的 $1/a$ 只在**整个非负平方**用 $1/P$ 替换一次。不同 $g$ 的二进块均按 284 的小差商因子合计。

## 6. 平移平均中的 $a\mid c$，先在逆元上补齐

这是 (4) 中新增的位置。$a\nmid v$，故 $c=a c',\ c_0=a c'_0,\ c'=c'_0 v$。把 $d'=c'(\lambda+\ell)+z_1$ 作为整数变量。固定 $d'$，$\ell\bmod a$ 使 $z_1$ 在模 $c$ 下遍历 $d'$ 模 $c'$ 的全部提升。若 $(d',c')>1$ 则均不是单位。否则对单位提升取逆，所得是 $\bar d'\bmod c'$ 在模 $c$ 下的所有**单位**提升。于是
$$
 \frac1a\sum_{\substack{\ell\bmod a\\(z_1,c)=1}}
       |Z_i(\overline{z_1};c,u)|^2
 \ \le\
 \frac1a\sum_{\substack{r\bmod c\\r\equiv\bar d'\bmod c'}}
        |Z_i(r;c,u)|^2 .                                          \tag{8}
$$
右边的 $r$ 在相位里只作乘子，所以能补入非单位。即使 $a^2\mid c$，提升计数也成立。不得给非单位 $z_1$ 指定逆元。

展开右边，$s\equiv t\bmod a$ 且 $(A g,a)=1$。提升平均给出 $a\mid k$，等价于 $h_1\equiv h_2\bmod a$。留下的相位恰为
$$
       \mathrm e_{c'}\left(A g\frac{k}{a}\overline{d' u s t}\right).
                                                                    \tag{9}
$$
还可将 (9) 写回非负平方。按 $h_1\bmod a$ 分组，选 $b_1\equiv h_1\bar i\bmod a$。令 $n_1=(h_1-b_1s)/a,\ n_2=(h_2-b_1t)/a$，则 $k/a=n_1 t-n_2s$。每个组可写成使用 $\mathrm e_{c'}(A g n_1\overline{d'u s})$ 的平方。现在才合并 $d=d'u,\ c'=c_0' v$，按非负性放宽为光滑大权，尺度 $D_*/P,\ C/P$，$(d,c')=1$。$s$ 的单位条件只余 $(s,c')=1$。这里 $a s$ 的原始相对大小保证 $s\ne a$。

展开新平方，在 $d$ 上补全。对角 $k=0$ 只在 $s=t,\ h_1=h_2$ 出现，相对费用 $\lesssim F^2 H/(P^2 S)$。$k\ne0$ 时有 $\lesssim S^2$ 个 $a,g,s,t$ 位置。不同素数用 $a g\mid s-t$，相同素数用 $F S\lesssim S^2$。每个位置有 $O(H^2/P)$ 个频率对。Ramanujan 零频相对费用 $\lesssim F H^2/(P^2 D_* S)$。

非零频用 [295 式 (3)](295-two-cusp-product.md)，层 $Q=s t$，包括 $s=t$ 时的 $s^2$。外部指标为 $A$，将 $g$ 放入变动列 $b=g k/a$。补全频率上限为 $J_*\asymp S$，差值上限为 $K_*\asymp g H S/P$，Bessel 自变量平方仍为 $(ag/F)(J_1/J_*)(K/K_*)$ 的对数幂邻域。对 $|b|\asymp K,\ \Delta_*=K_*/K$ 有
$$
 \|b_{\rm coef}\|_2\lesssim
  \begin{cases}
   (H/\sqrt P)\,(P/H+1/\Delta_*)^{1/2},&s\ne t,\\
   (H^{3/2}/\sqrt P)\,\Delta_*^{-1/2},&s=t .
  \end{cases}                                                       \tag{10}
$$
不同素数时每个差值只有有界个表示，固定 $h_1$ 后，$h_2$ 在长 $O(H/\Delta_*)$ 的区间且已知模 $a$ 的类。相同素数时每个差值重数 $O(H)$，非零差数 $O(H/(P\Delta_*))$。因 $\Delta_*\ll HS$ 且 $2\theta(h+x)<h-\alpha$，第一行的 $P/H$ 也能支付 $\Delta_*^{2\theta}$。第二行可直接支付。

前因子为 $\lesssim D_* S/P$。合计不同素数的相对费用为
$$
 \lesssim \frac{F H\sqrt S}{D_* P^{3/2}}
       (F/P)^\theta\left(1+\frac{\sqrt A}{S^2}\right)^{1/2}
                  \left(1+\frac{F H}{P^2}\right)^{1/2}.            \tag{11}
$$
同一素数再乘 $F\sqrt H/S$ 即可。由 (1)，(11) 的指数小于 $-.028$，$f+h/2-x<-.107$。至此 (5) 的 $\mathcal W_0$ 与 $\mathcal W_{=}$ 都有固定幂余量。故 (2) 若成立，即可按第 2 节的次序回到 (3) 和原平衡格。

## 7. 复验与下一项

[复验脚本](check_404.py) 的入口为 `python -B -X utf8 collab/codex/check_404.py`。按整数剩余比较了 2,365 组提升，其中 463 组有 $a^2\mid c$。补入 1,902 个非单位，逐个核对 16,555 组正交、35,948 组平移频率、2,068 组 (9) 重组及 1,727 组重复因子约分。另计 16 个实尺度端点组合。

锁定 Lean 4.36.0 与 Mathlib 重编五个模块的 43 条局部定理通过，新增 [BalancedProjection.lean](BalancedProjection.lean) 八条，包括 (6)、(7)、(11) 的实数参数、(9) 的整除及交叉项。无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound`。这些检查不验证解析步骤。

(2) 没有 $k=0$、同一标记、$j=0$ 或 $a\mid j$ 的项。辅助素数 $a$ 保留在 $j$ 的加性相位里。若只按 [347 式 (8)](347-keeping-the-quotient-with-two-outer-factors.md) 的基准长度计算，即使不计额外谱矩代价，中心点仍有 $q+f/2+1.5x+2\rho-1=.0525>0$。因此还不能删掉这个格。
