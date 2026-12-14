# 长模数因子上的 Bessel 不等式与一个短和判据

## 1. 允许 $q$ 接近 $A$

沿用 [497 第 1 节](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 的 $A,L,r,v,y,\mathcal I,\mathcal E(q)$。固定
$$
           0<\rho<\beta<1/3,\quad C,\eta,J>0 .
$$
允许任意权 $0\le w_q\le L^C\tau(q)^C$，支于 $(q,A)=1,\ q\le A^{1-\beta}$。对 $B>0$ 写
$$
  \Delta_\rho(A,B)=
       \max_{\substack{d\le L^B,\ \chi\bmod Ad\\\chi\ne\chi_0}}
       \ \max_{A^\rho\le N\le A}
       \frac1N\left|\sum_{1\le t\le N}\chi(t)\right| .
$$
包括诱导特征。只看从 1 开始的和。下式沿用 [488](488-primitive-roots-in-the-lattice-of-the-shift.md)–[494](494-wider-bands-by-charging-only-first-appearances.md) 的书面解析输入，这些输入尚未独立复核。存在固定 $B,C_*$，使
$$
 \boxed{\displaystyle
 \sum_q w_q\,\mathcal E(q)
    \ll A L^{-1/2+\eta}\sum_q\frac{w_q}q
               + A L^{-J} + A L^{C_*}\Delta_\rho(A,B) .}             \tag{1}
$$
尤其中间的有标记部分只需短和省足够大的固定对数幂。直接按 [492 第 4 节](492-centered-right-divisors-after-one-sided-marking.md) 逐特征取绝对值会多付 $|\Phi_*|$，该数虽为 $A^{o(1)}$，却未必有对数幂上界。这里将模数的长因子用来消除该损失。

对 $q\le A^{13/20}$ 直接用 497，以下设 $q>A^{13/20}$。用 [496](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 和 497 的标记段，$0<\epsilon<\min(1/4,\eta/4)$。仍写
$$
         q=jk,\qquad j=\prod_{p\le Z}p^{v_p(q)},\quad
         Z=\exp(L^\zeta),\qquad P^-(k)>Z .
$$
当 $j>A^{1/10}$，由 497 式 (2) 可删去，因为 $q<A$ 时两个计数仍 $\ll (A/q)L^{O(1)}$。其余 $k>A^{11/20}$。

## 2. 一个移动双曲线上的二范数估计

令 $Q=Ad/g,\ d\le L^B,\ g\mid d$，取模 $Q$ 的 $A^{o(1)}$ 个**不同**非主特征组成 $\mathcal X$。向量范数下标为这组特征。令 $P\ge A^{11/20}/2$，$P<k\le 2P$，取实数 $R\le A$，并设
$$
    N=R/P\ge A^{(\rho+\beta)/2},\qquad
    b_\chi(k)=\sum_{t\le R/k}\chi(t)\mathrm e(\xi kt/R).
$$
当 $R$ 不是整数时，上界仍表示整数 $t$ 不越过实端点。对任意复数列 $z_k$，任意固定 $D_0>0$，有
$$
 \boxed{\displaystyle
    \left\|\sum_k z_k\chi(k)b_\chi(k)\right\|_2
       \ll (1+|\xi|)^2 N
        \left(\Delta_\rho(A,B)+L^{-D_0}\right)
                           \left(P\sum_k|z_k|^2\right)^{1/2}.}       \tag{2}
$$
只要 $|\mathcal X|=A^{o(1)}$ 的上界一致，起点也是一致的。

先取 $M_0=\lceil L^{D_0}\rceil$，等分 $(P,2P]$ 为 $M_0$ 个区间 $I=(u,w]$，长度 $H=P/M_0$。每个 $I$ 内的任意子区间 $I'$ 上，
$$
       \left\|\sum_{k\in I'} a_k\chi(k)\right\|_2
                    \ll \left(H\sum_{k\in I}|a_k|^2\right)^{1/2}.    \tag{3}
$$
确实 Gram 矩阵对角至多 $H+1$，非对角由 [490 第 4 节](490-positive-major-arcs-at-the-full-shift.md) 的 Pólya–Vinogradov 论证为 $O(A^{1/2+o(1)})$。行绝对和 $O(H)$ 给出 (3)。在 $Q=A(d/g)$ 上可直接使用第 1 节的最大值，无须将特征提升到别的模。

把每个 $I$ 内的 $t$ 分为两部分。

* 对 $t\le R/w$，令
$$
       f_\chi(s)=\sum_{t\le R/w}\chi(t)\mathrm e(\xi st/R)
                   \qquad(u\le s\le w).
$$
  对 $T'\le N$ 的初段和用 $N\Delta_\rho(A,B)+A^\rho$ 作界，短于 $A^\rho$ 的部分直接数。分别对指数和乘 $t$ 的指数作分部求和，得
$$
    \sup_{\chi,s}(|f_\chi(s)|+P|f'_\chi(s)|)
        \ll (1+|\xi|)^2(N\Delta_\rho(A,B)+A^\rho).
$$
  在 $k$ 上再分部求和，取向量二范数时对每个截点用 (3)，再对导数积分。费用至多上式右边乘 $O((H\sum_I|z_k|^2)^{1/2})$。这里 $\sum_I$ 表示对 $k\in I$ 求和。

* 对 $R/w<t\le R/u$，共有 $\le 1+N/M_0$ 个整数。固定 $t$ 后，$k\le R/t$ 仍是 $I$ 的子区间。将相位 $\mathrm e(\xi kt/R)$ 吸入 $z_k$，逐个 $t$ 用 (3)，外乘的 $\chi(t)$ 模长至多 1。费用至多 $(1+N/M_0)O((H\sum_I|z_k|^2)^{1/2})$。这一步没有冻结实际截点，也没有估计每个特征后再合计。

由 $A^\rho+1\ll N L^{-D_0}$ 和
$\sum_{\text{各格 }I}(H\sum_I|z_k|^2)^{1/2}\le(P\sum_k|z_k|^2)^{1/2}$
即得 (2)。特别地，(2) 中 $\Delta_\rho$ 的系数不随 $M_0$ 增长。

## 3. 把长因子放在投影之后

在 [496 第 3、4 节](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 先取最大值位置和相位。平方删项、傅里叶分离以及 $\mathcal G_j$ 的选择照原证明，因为只需 $jk\le A$。第 2 节要替换的是 [492 式 (5)](492-centered-right-divisors-after-one-sided-marking.md) 中的第一项。对每个物理格和标记组合，写 $D=A/Y,\ T=L^B$，仍取 [490 式 (9)](490-positive-major-arcs-at-the-full-shift.md) 的 $H_u$。记 $G_H$ 为 492 第 2 节的布尔截断，$H=\lceil C_2\log L\rceil$。原函数及截断的二次矩估计不变。要估计
$$
        \left(\sum_{h\le D}\overline{\phi(h)}\,\mathrm e(\xi h/D)
                                  G_H(h)\right)_{\phi\in\Phi_*}
                       \qquad (|\xi|\le64T).
$$
将 490 式 (3) 按 $d,g$ 分组，先只看一组的不同特征，改用 $\chi$ 表示共轭。取 $S$ 为截断中的一个子集，$s=r_S,\ l=[s/(s,g),j/(j,g)]$，$W=D/g$。此时 $s=\exp(O(L^\zeta\log L))$ 或更小，且
$$
        \frac W{lk}\ge\frac A{Yg s q}
                        \ge A^{(\beta+\rho)/2} .                     \tag{4}
$$
$k$ 不含 $Qgs$ 的素因子。如 492 式 (4)，去掉 $g$ 和合并条件后，除去公共归一化及布尔系数，每对 $j,k$ 给出
$$
    \chi(l)\left(
         \chi(k)\sum_{t\le W/(lk)}\chi(t)\mathrm e(\xi lkt/W)
          -\frac1k\sum_{t\le W/l}\chi(t)\mathrm e(\xi lt/W)
              \right).                                             \tag{5}
$$
主特征的两项主部仍相消，容斥取整误差相对于 $W/(lk)$ 省固定幂。非主特征的第二项由 $W/l\ge A^{.89}$ 和 Pólya–Vinogradov 一致省固定幂。这两类即使用 $A^{o(1)}$ 的特征数和记录数也足够。

非主特征的第一项对固定 $j,S$ 取倍区间 $(P,2P]$，令 $R=W/l$。只用含实际支撑的倍区间，故 (4) 给出第 2 节的下限。布尔系数和模数权合在 $z_k$ 内，$|z_k|\le 2^{|S|} L^C\tau(j)^C\tau(k)^C$，可在任意支撑外置零。由 (2) 和除数矩，在此一组不同非主特征上的二范数至多
$$
       L^{O_{B,C}(1)}\frac Wl\,
              2^{|S|}\tau(j)^C\left(\Delta_\rho(A,B)+L^{-D_0}\right).
$$
合计记录时不能再用 $A^{o(1)}$。因 $l=[s,j]/([s,j],g)$，
$$
 \begin{aligned}
 \sum_S\sum_{j\le A^{1/10}}\frac{2^{|S|}\tau(j)^C}l
  &\le g\sum_S\frac{2^{|S|}}s
                \sum_{j\le A^{1/10}}\frac{\tau(j)^C (s,j)}j\\
  &\ll g L^{O_C(1)}\sum_S\frac{2^{|S|}}s\sum_{a\mid s}\tau(a)^C\\
  &\le g L^{O_C(1)}
        \prod_{p\le Z}\left(1+\frac{2(1+2^C)}p\right)
   \ll L^{O_{B,C}(1)} .
 \end{aligned}                                                     \tag{6}
$$
第二行用 $(s,j)=\sum_{a\mid(s,j)}\varphi(a)$ 后写 $j=a j_1$。$s$ 平方自由。此处对长因子只付 $O(L)$ 个倍区间。

归一化 $\sqrt{Ad/\varphi(Q)}$、$d,g$ 的组数和正交变基均至多损固定对数幂。具体地，在固定 $d$ 的每条特征空间内，取到 $\mathcal B_d$ 的坐标是收缩映射。按 $g$ 合计时同组同一特征只需计一次。由 490 第 3 节的 $B_\phi$ 二次矩以及 $\sum_a |w_a|/a\ll_K1$，$\sup_\xi\|u(\xi)\|_2\ll A L^{O_{B,C}(1)}$。因此对上述向量与 $u$ 用 Cauchy，积分并除以 $D$，得到
$$
       \left|\sum_{h\le D}H_u(h)G_H(h)\right|
          \ll A L^{O_{B,C}(1)}\left(\Delta_\rho(A,B)+L^{-D_0}\right).
$$
所需的投影和记录精度先由 $J,C$ 及 496 的切格、区间分离损失确定，取相应的 $B,K$ 和 $C_2$。式 (6) 及 (2) 都没有随 $D_0$ 增长的对数幂，最后再选 $D_0$。因此 496 式 (1) 在本篇 $j,k$ 上成立，右边加 $A L^{C_*}\Delta_\rho(A,B)$，并允许该文第 4 节的逐模区间最大值。

## 4. 不先固定 $r$ 的筛

最后核对 [497 第 2、3 节](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 在新范围中的两个问题。

**短中心。** 照 497 式 (3) 把 $\mathbf1_{(q,rv)=1}/\varphi(q)$ 换成 $\mathbf1_{j\mid y}/k$。$j$ 的 Bombieri–Vinogradov 范围未变，$k/\varphi(k)-1\ll L/Z$。去掉 $r\mid q$ 的代价仍按 $\sum_{r\mid q}1/r\ll LA^{-.127}$。现有可能 $v\mid q$，但 $v>A^{2/3}$，至多一个这样的素数，每个至多配 $A^{1/4}$ 个 $r$。在中心中的总代价
$$
         \ll A^{1/4} L\sum_q w_q/\varphi(q)\ll A^{1/4} L^{O_C(1)} .
$$
没有在真项中删去单位条件。若 $q\mid A-rv$ 则 $(q,rv)=1$ 由 $(q,A)=1$ 自动给出。

**未命中项。** 仍取 497 第 3 节的 $\mathscr P$，已排除 $Aq$ 的素因子，$\sum_{\mathscr P}1/p=\gamma\log L+O(1),\ \gamma>1/2-\epsilon$。令 $n=q$ 或 $j$。逐个 $z=y/n$ 计数，$1\le z\le A/n$。因为
$$
              x=A-nz=rv,\qquad r<v ,
$$
两个因子都是素数，故至多一个符合条件的 $(r,v)$。令 $\ell=1+\log L,\ z_0=\exp(L/\ell^2)$。两枚素数均大于 $z_0$，所以对每个 $p\le z_0,\ p\nmid An$ 可禁止 $z\equiv A\bar n\bmod p$。若 $p\in\mathscr P$ 还禁止 $z\equiv0\bmod p$。两类不同，$2\mid A$。与 497 第 3 节相同的局部积和偶数阶上截断给出
$$
    \#\{z\text{ 通过上述筛}\}
         \ll \frac A n \left(L^{-1-\gamma}\ell^{O(1)}+L^{-4}\right)
                          +A^{o(1)} .
$$
现在取整误差只需与 $A/n\ge A^\beta$ 比较。乘 $\log v\le L$ 后就得 497 式 (5)，不再求和 $r$。在 $n=j$ 的项上除以 $k$，与 $n=q$ 的项合并，再对有限个 $\mathscr P$ 求和，得到 (1)。

此处只用了原左行是两个不同素数的乘积且都足够大。若左行改成一般卷积，放大到筛集前必须另外估计同一 $x$ 的分解重数。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_502.py`。[程序](check_502.py) 在 480 组非主特征和截点上检查 266,156 个双曲线点，含边界部分 11,945 个。另核 6,000 组公倍数和记录费用、38,242 个筛位置，其中真项 2,791 个、$q>v$ 的真项 1,227 个。[LongModulusBessel.lean](LongModulusBessel.lean) 的 10 条局部定理通过锁定的 Lean 4.36.0 和 Mathlib，公理只用 `propext`、`Quot.sound`、`Classical.choice`。核对的是唯一性、局部类、长度、格边界及范数合计等步骤，未形式化特征和估计及 (1)、(2)。
