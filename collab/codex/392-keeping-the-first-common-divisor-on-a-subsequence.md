# 在任意倍数列上保留第一次换层的公因子

## 1. 要改进的范围

用 [368 式 (1)](368-averaging-the-inverse-column-over-both-level-factors.md) 的 $s,t',v$、逆元列 $c$、谱权和光滑性。要在同样的平均上证明
$$
 \begin{gathered}
 S^{2/7}\lesssim R\lesssim S^{1/2},\qquad X=vR\lesssim S,\qquad
                S\lesssim T_{\rm orig}\lesssim SX,\\
 \sum_{s,t'}\left\langle\mathscr A_\pi(c;T_{\rm orig}R)^4\right\rangle_{st'}
   \lesssim S\left(W+\frac{S^2R}{T_{\rm orig}}\right),\qquad
          W=\max(Sv^2,S^{1/4}X^2).
 \end{gathered}                                                        \tag{1}
$$
这里 $s,t'\asymp S$，两者平方自由且互素，$v$ 平方自由并与两者互素。$c_m$ 是 $H(m/T_{\rm orig})$ 乘 $\sum_{0<|r|\lesssim R,(r,s)=1}z_r\mathrm e_s(\pm m\overline{v r})$，帽及 $|z_r|\le1$ 对所有位置共用。$\lesssim$ 仍容许原大参数的任意小固定幂。记 $v_*=\sqrt{W/S}$，则 $R_*=X/v_*=\min(R,S^{3/8})$。在 368 该上限为 $S^{6/17}$。

[361](361-two-original-frequencies-at-a-large-common-divisor.md) 中的公因子 $u\asymp U$ 源自第一次换层后对乘积指标用 Möbius 反演。若先对 $u$ 作三角不等式，368 式 (9) 第一项需要 $R_*^{10}U^2\le S^4$。希望改成 $R_*^{10}U\le S^4$。为此第二次换层后只变换一列，另一列仍带 $u$，但指标可能已限在任意倍数上。本篇证明这条列的算子估计。谱平均和 (1) 还需后两步。

## 2. 频率及倍数

以下 $T$ 是第一次变换后的单列长度。取 $1\lesssim U\lesssim R,\ 1\lesssim M\lesssim R,\ B\ge1,\ BM\lesssim R$，$D,w$ 为固定正整数，$0<\zeta\le1$，$\beta=(v,w)$。$u\asymp U$，$r\asymp M$ 均正，允许任意子集及有界重数。考虑
$$
 \begin{gathered}
 g=(D u,v r)\asymp G,\qquad
             k=\frac{v r}{g w}\in\mathbb N_{>0},\qquad (k,w)=1,\\
 \alpha_{u,r}\equiv \rho_k\,\overline{D u/g}\pmod k,\qquad
                   (\rho_k,k)=1 .
 \end{gathered}                                                        \tag{2}
$$
允许模 1，$\rho_k$ 对同一 $k$ 固定。这里按 $G$ 分段，**不固定 $g$**。给模 $w$ 的共同特征 $\psi$，定义
$$
 A_{u,n}=\left(\frac{w\zeta}{R n}\right)^{1/2}\psi(n)
    \sum_{r} F_{u,r}(\log n)\mathrm e_k(\alpha_{u,r} n),\quad n\asymp T .
$$
各帽支于该尺度，满足 $\|F_{u,r}^{(j)}\|_2\lesssim B^j$，取足够多固定阶。可以将一次外部谱参数导数或允许范围的 Mellin 模式预先放在帽内。取正整数 $H$，令 $I=T/H$，非空时 $I\gtrsim1$。对于任意复向量 $(b_u)$ 断言
$$
 \boxed{\displaystyle
  \sum_m\left|\sum_u b_u\sqrt H A_{u,Hm}\right|^2
   \lesssim \beta \min(U,\zeta G w)
               \left(1+\frac{XR}I\right)\sum_u |b_u|^2 .}             \tag{3}
$$
还要两个单列界
$$
  H\sum_m |A_{u,Hm}|^2\lesssim\beta\min\{R,1+XR/I\},\qquad
           \sum_n|A_{u,n}|^2\lesssim\beta\quad(T\gtrsim XR).          \tag{4}
$$
这里的 $H$ 可以含 $v$ 的素因子，也无须是平方自由数。

## 3. 先缩放再合相同的频率

$(w,H)>1$ 时整列为零。其余情形提出 $\psi(H)\psi(m)$。固定
$$
       \delta=(H,k),\qquad k'=k/\delta,\qquad \gamma=(v,\delta).
$$
$\delta\mid H$ 只有除数级选择。对每个 $u$，$w\delta\mid v r$ 且 $(w,\delta)=1$，所以标签数至多
$$
                   \lesssim M\beta\gamma/(w\delta).                  \tag{5}
$$
非空时右边的步长不超过常数倍 $M$。缩放后的既约频率为 $(H/\delta)\alpha_{u,r}/k'$。若频率给定，则 $k'$ 及 $k=\delta k'$ 均给定，$D u/g$ 在模 $k'$ 的一个固定单位类内。沿用 [362 式 (3)](362-counting-pairs-of-dual-frequencies.md) 的计数，写 $g_0=(g,D),\ g_1=g/g_0\mid u$。$g_0$ 仅为 $D$ 的除数，对每个 $g_1\asymp G/g_0$ 有 $O(1+U/(g_1 k'))$ 个 $u$，$r$ 由 $g,k$ 恢复。总重数至多
$$
              \lesssim G+U/k'\lesssim G(1+U w\delta/(vM)).           \tag{6}
$$
固定 $u$ 时只需除数界，因为 $g\mid D u$。

不同频率的分母最小公倍数整除 $v[r,\tilde r]\ll vM^2$，故间距 $\delta_0$ 满足 $B/\delta_0\lesssim XR$。若只有一个频率取 $\delta_0=1$。合并同频率的帽，平方积分以 (6) 乘各帽的平方积分和为界，导数同样。用 [338 式 (12)](338-small-denominators-in-the-inverse-twist.md) 的加性大筛，长度为 $I$，输入对数变量只多平移 $\log H$。代入 (5)–(6)，扣除 $(1+XR/I)\sum |b_u|^2$ 后的平方费用至多
$$
 \begin{aligned}
    \frac{w\zeta}{R}\frac{M\beta\gamma}{w\delta}\,
                    G(1+U w\delta/(v M))
        &\lesssim \zeta\beta G\left(\frac MR+\frac{U w}R\right)\\
        &\lesssim \zeta\beta G w .
 \end{aligned}                                                        \tag{7}
$$
两项分别使用 $\gamma\le\delta,\ \gamma\le v$。若 $v$ 与 $H$ 有公因子，第一步不能把 (5) 的 $\gamma$ 略去。

单个 $u$ 仍用同一大筛，将 (6) 换成除数级即可得到 (4) 的 $1+XR/I$ 上界。其余一条对 $r$ 作平凡 Cauchy，每一帽按 338 式 (12) 后的单函数估计，费用
$$
       \lesssim\frac{w\zeta}{R}
                    \left(\frac{M\beta}{w}\right)^2(1+B/I)
       \lesssim \beta R ,
$$
因为 $\beta\le w,\ M B\lesssim R,\ I\gtrsim1$。对 (4) 取 $H=1$ 得到末式，直接在 $u$ 上做 Cauchy 给出 (3) 的 $U$ 分支。所有 $\delta$ 按二范数求和。至此 (3)–(4) 均已证明。

## 4. 在两列乘积中的用法

给定任意矩阵 $P_{u,j}$ 和 $|\xi_u|\lesssim1$，令
$$
    \mathcal M_{j,m}=\frac1U\sum_{u\asymp U}
                    \xi_u P_{u,j}\sqrt H A_{u,Hm}.
$$
对每个 $j$ 用 (3)，再相加，得
$$
  \boxed{\displaystyle
     \|\mathcal M\|_2^2
       \lesssim\beta\min\!\left(1,\frac{\zeta G w}U\right)
          (1+XR/I)\frac1U\sum_u\|P_{u,\cdot}\|_2^2 .}               \tag{8}
$$
左边是所有矩阵元素的平方和。这一估计适用于 [330 式 (1)](330-a-matrix-form-of-the-spectral-sieve.md) 中的长度项。常数项仍可按张量分解逐个 $u$ 用三角不等式。对另一列的任何变换只需逐 $u$ 的平方和，无须再证明那一列在 $u$ 上的正交性。

在 368 式 (5) 中，$D=d_* b_i$，固定符号、正合因子、特征和 Euler 指标后，逆元外的分子及 $D u/g$ 以外的分母对给定 $k$ 固定。因而符合 (2)。另由 362 式 (5) 以前带 $G^2$ 的长度界以及 368 式 (7)，
$$
                \zeta w G^2 T\lesssim T_* ,
$$
所以在长度项中可以将 $\min(1,\zeta G w/U)\,T$ 换成 $T_*/U$。该节只说明应用所需的两个性质。第一次换层的谱标量和支撑条件是否会使 $u$ 权随 $s$ 改变，须在合回两轮换层时另核对。
