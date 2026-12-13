# 只需短等差数列中大素因子计数的上偏差

## 1. 一个没有光滑权的充分条件

取 [413 式 (1)](413-localizing-the-left-product-before-dispersion.md) 的 $S,D,M,N,B,R,C,D_*,X,H,V,F,T$ 和平衡格
$$
 \begin{gathered}
 .22999\le x\le y\le z\le .23001,\quad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad 0\le\gamma\le.006,\\
 C=D_* S,\quad D_*=D R,\quad H=C/X,\quad
 T=B/D=S/F,\quad V=S/H,\quad V/F=T/H,\quad C D_* T/H=A .
 \end{gathered}                                                       \tag{1}
$$
其中 $S=A^{x+o(1)},D=A^{w+o(1)},R=A^{\eta-\gamma+o(1)},B=A^{\pi+\gamma+o(1)}$，$N=D S,\ X=A/(B R)$。$A$ 为任一充分大的偶数，$L=\log(2A)$。中心点 $\gamma=0$ 时，公差、样本第二坐标、素数、素数窗长、数列长度和计数的自然尺度依次为
$$
   \log_A(C,D_*,S,T,V,V/F)=(.6025,.3725,.23,.19,.065,.025)+o(1).
$$

固定任意 $B_1>0$ 和正整数 $1\le r\le L^{B_1}$，$i$ 为模 $r$ 的任一单位类，模 1 时取唯一的类。取所有
$$
 c\asymp C,\quad d\asymp D_*,\quad(c,d)=1,\quad(cd,A r)=1,\qquad
 0<b_{c,d}<c,\quad b_{c,d}d\equiv -A r\bmod c.
$$
固定一个充分大的常数 $C_1$，令 $I$ 为 $S$ 槽内长至多 $\lceil T\rceil$ 的整数区间，$J$ 为 $[0,C_1 V]$ 中的整数区间，可空。记
$$
 \begin{split}
 \mathcal P_i(I)&=\{s\in I:\ s\ \text{素数},\ s\equiv i\bmod r,\ s\nmid A\},\\
 N_{I,J}(c,d)&=\sum_{j\in J}\ \sum_{s\in\mathcal P_i(I)}
                         \mathbf1_{s\mid b_{c,d}+c j},\qquad
 \mu_{I,J}=\#J\sum_{s\in\mathcal P_i(I)}\frac1s,\\
 E(c,d)&=\max_{I,J}\big(N_{I,J}(c,d)-\mu_{I,J}\big)_+,\qquad
                         t_+=\max(t,0).
 \end{split}
$$
只须对任意固定 $B_1,B_2>0$ 一致地有
$$
    \boxed{\displaystyle \sum_{c,d} E(c,d)
        \ll_{B_1,B_2} C D_*\,\frac VF L^{-B_2}.}                    \tag{2}
$$
**(2) 待证。** 结论是 [401 式 (2)](401-the-balanced-point-with-two-free-right-factors.md) 的平衡格中心化和为 $O_K(A L^{-K})$，$K$ 任意。这里只要单侧上界，允许任意对数节省，且 (2) 的比较量按实际素数表求和。其充分性直接从第一次方差推出，不用证明 413 式 (2) 的双侧最大值。

每个 $j$ 的贡献至多为 2，因为 $b_{c,d}+c j\ll C V$ 且 $C V/S^3\le A^{-.022+o(1)}$。同一个 $s$ 最多命中一个 $j$，因 $(b_{c,d},c)=1$ 和 $V=o(S)$。$s\mid c$ 时不命中。与完整原始对的 [405 式 (5)](405-the-fourth-moment-on-primitive-pairs.md) 不同，这里 $b_{c,d}$ 由 $d$ 确定。把它补为所有原始剩余类会增加 $C/D_*=S$ 倍的样本量。

## 2. 右侧的符号和对数预算

用 [409 第 2 节](409-lifting-the-common-residue-before-the-square.md) 先在左边全是真素数时处理有合适前缀的 $e$。余项 $e=j_0 p,\ j_0<A^{.006}$，$p$ 是不整除 $A$ 的素数，$p\asymp R$，$\mu(e)=-\mu(j_0)$。这里 $j_0$ 表示 413 的 $j$，与等差数列的下标分开。以下要使 $p$ 上的权非负。

在 $j_0,p$ 的二进段上用相对宽度 $L^{-B_3}$ 的物理小格处理 $j_0p$ 的区间，穿界小格合计删掉。固定 $j_0$ 时，穿界所涉及的 $p$ 的倒数和至多 $O(L^{-B_3}+1/R)$，对 $j_0$ 再按 $1/j_0$ 求和。[306 第 2 节](306-three-right-groups-in-the-high-range.md) 的真行用 $A/(b j_0p)$ 计，中心用 $1/\varphi(b j_0p)$ 计，固定阶除数矩或 Cauchy 足以给任意预定对数精度。先定原目标，再取 $B_3$。整格有至多固定对数幂个。左边各槽的对数先作分部求和，只估各子区间的和。保留 [413 第 2 节](413-localizing-the-left-product-before-dispersion.md) 的 $W$ 槽替换，得到其中的 $\alpha_U\ge0$，$U=sW$，重数有常数界。

将 $-\mu(j_0)$ 和原右真素数 $b$ 的权一起放进 $l=bj_0$ 的外系数。每一格内 $p$ 只带素数区间指标。这里**不能先对每一个 $j_0$ 单独作 Cauchy 再将 $l$ 放大到整段**，那样会多付 $j_0$ 的数量。现在 $j_0$ 在外权内合并，外平方和为 $\ll B M L^{O(1)}$，和 413 完全相同。

改用 $\Omega_0=L^{B_4}$，$P=B\Omega_0$，$B_4$ 按本次方差的要求选得充分大。在 [413 第 3–4 节](413-localizing-the-left-product-before-dispersion.md) 的证明中有以下依赖关系。

* 对所需的 $L^{-K_1}$ 精度，完整周期估计的 $a=1$ 大导子项在除以 $P^2$ 后至多 $L^{O(1)}(L^{-C_2}+1/\Omega_0)$。对数幂来自大筛、$\varphi$ 和二进分块，与 $C_2,B_4$ 无关。取 $C_2,B_4$ 足够大后再选小导子的精度。$a>1$ 仍有 $z_0=\exp(L/\log^2(2L))$ 的节省。截断只用 $W$，区间长度上界仍为 $O(P/S)$。
* 相同右素数的真项和相同左积项，按 $MN\Omega_0$ 归一只需 $L^{O(1)}/\Omega_0$。该对数幂来自 $mU$ 和 $A-mU$ 的固定阶除数矩，独立于 $B_4$。$P/(BR)$、右素数单位删项以及混合项仍有固定幂节省。外平方的费用是 $(N/P)BM L^{O(1)}$，选择 $B_4$ 不改变它与 $MN\Omega_0$ 的乘积。

因此可先固定 $K_1$，再固定 $B_4$。剩下的是两份左积不同、两枚右素数不同的真乘积减真周期。此时只求这个差的**合计上界**，因为要估的是非负方差。各位置前的 $\alpha_{U_1}\alpha_{U_2}$、$p_1,p_2$ 的区间指标和外光滑大权均非负。交换次序对称，以下取 $U_1>U_2$。

## 3. 真乘积与一个二维矩形计数

仍按 [413 第 5 节](413-localizing-the-left-product-before-dispersion.md) 写
$$
 \begin{gathered}
 U_1=c_0,\quad U_2=d_0 s,\quad c_0-d_0s=l r,\quad
 1\le r\ll\Omega_0,\qquad u=p_1,\quad v=p_2,\quad u\ne v,\\
 c=c_0 v,\qquad d=d_0 u,\qquad (c,d s)=1,\quad(cd,A r)=1 .
 \end{gathered}
$$
两份左积的公素因子若存在须大于 $z_0$ 且整除 $r$，故不可能。给定 $r,c_0,d_0,u,v$，有贡献时 $(c_0 d_0,r)=1$，$s$ 在一个长 $O(r T)$ 的区间内，$s\equiv i=c_0\overline{d_0}\bmod r$。区间由同块条件、素数槽和 $l$ 的大权支撑给出。$s\mid c$ 须排除，$s\mid d$ 无须排除。对 $(c,d)$ 的外限制如第 1 节。

令 $w_0(l/B),\psi(m/M)$ 为第一轮 Cauchy 的光滑大权，均取非负、支在固定正紧区间、每一固定阶导数至多固定对数幂。用 [409 式 (6)](409-lifting-the-common-residue-before-the-square.md) 的正实支撑和双向代回。置 $b'=b_{c,d}$，
$$
  W_s(y)=w_0(l/B)\psi((A-lu X y)/(c_0 M)),\qquad
  G(s,j)=W_s\!\left(\frac{b'+cj}{s X}\right),
  \qquad l=(c_0-d_0s)/r .
$$
对 $s\nmid c$，真项减真周期，已经乘上 $w_0$，恰好为
$$
  \sum_{j\in\mathbb Z}\mathbf1_{s\mid b'+c j}G(s,j)
                      -\frac1s\int_{\mathbb R}G(s,t)\,dt .          \tag{3}
$$
实际上 $d sY\equiv-A r\bmod c$ 等价于 $sY=b'+c j$，$Y>0$ 的支撑只取 $j\ge0$ 的整数。积分由 $dt=sX\,dy/c$ 给出。实支撑可能延伸到 $-1<t<0$，故这里保留整个积分。$C_1$ 取足够大，支撑上 $t\le C_1 V$，因为 $l\asymp B,\ u\asymp R$ 以及 $A=BRX$。

在 (3) 中将积分换成全整数和，每个 $s$ 的误差至多 $L^{O(1)}/s$，由总变差得到。补回 $s\mid c$ 时只会添负的比较项，为求原式上界须补偿至多 $O(L^{O(1)}V/S)$，因 $c$ 只有常数个这样的 $s$。这些补偿在下文每段上同算。

将 $s$ 先切成 $O(r+1)$ 个长 $\le\lceil T\rceil$ 的区间 $I_0$。在各段上有
$$
       0\le G\ll L^{O(1)},\qquad
       T\,|\partial_s G|+V\,|\partial_j G|\ll L^{O(1)}.              \tag{4}
$$
因为 $d_0 T/(r B)\ll1$，$l u X/(c_0M)\ll L^{O(1)}$，$c/(s X)\ll1/V$ 且 $T\ll S$。固定导数界不随接下来的小格精度改变。

任取 $B_5>0$，将 $I_0$ 和 $[0,C_1 V]$ 上的整数各分成 $O(L^{B_5})$ 个区间，长度分别 $\ll T L^{-B_5}$ 及 $\ll V L^{-B_5}$。在每个矩形 $I\times J$ 上用 $G$ 的上确界 $G^+$ 估计真项，以下确界 $G^-$ 估计比较项。由 (4)，$G^+-G^-\ll L^{C_2'-B_5}$，所以
$$
   G^+ N_{I,J}-G^-\mu_{I,J}
       \le G^+ E(c,d)+(G^+-G^-)\mu_{I,J}.
$$
这里第二项只含比较量，**未假定命中数有逐点渐近式**。所有小矩形的比较量之和 $\ll T V/S=V/F$。每段合计 (3) 的上界因此为
$$
    \ll L^{C_3'+2B_5} E(c,d)
        +L^{C_3'-B_5}\frac VF
        +L^{C_3'}(T/S+V/S).                                         \tag{5}
$$
$C_3'$ 独立于 $B_5$。最后一项相对于 $V/F$ 只占 $L^{C_3'}O(1/V+1/T)$。

对 $r$ 及分段数总共损失 $O(\Omega_0^2)$，为消去 $i$ 对分解的依赖，可再付 $O(\Omega_0)$ 取所有类。固定 $c,d$ 后，选择 $v\mid c,u\mid d$ 各只有常数种，因为它们是 $>A^{.056}$ 的素数。每次选择唯一恢复 $c_0,d_0$，$c_0$ 只属一块，$\alpha_{c_0}$ 亦有常数界。$R_0(d_0)$ 和自己的单位条件留在外层。用 (1) 中 $C D_* V/F=A$，先把 $B_5$ 取得足以支付第二项与全部对数开销，再在 (2) 中取 $B_1>B_4+1$、$B_2$ 充分大，即得所需的 $O_{K_1}(MN\Omega_0 L^{-K_1})$。由第 2 节得到原格结论。

## 4. 只查预定网格即可

对任意固定 $B_6>0$，从 $S$ 槽的最左整数和 0 分别开始，按
$$
           \lfloor T L^{-B_6}\rfloor,\qquad
           \lfloor V L^{-B_6}\rfloor
$$
个整数为一格，末格可短。记 $E_{\rm grid}$ 为把第 1 节的最大值改取各自连续若干整格、$s$ 区间长 $\le2\lceil T\rceil$ 后的上偏差。则
$$
                E(c,d)\le E_{\rm grid}(c,d)
                              +O\big((V/F)L^{-B_6}\big).           \tag{6}
$$
对非空矩形向外扩至整格，命中数只增。多出的比较量用新添的整数个数和 $1/s\ll1/S$ 即得。故 (2) 也可在预定网格上证，按 $B_2$ 选 $B_6>B_2$。$J$ 的选择只有固定对数幂种，$I$ 仍有 $O(F L^{2B_6})$ 种。在每个小格内的高精度素数计数并非这步的输入。

一个直接的充分条件是对每个预定的网格矩形先对样本取上偏差的一次矩，再合计所有矩形，即把 (2) 左边放大到
$$
        \sum_{I,J\ {\rm grid}}\sum_{c,d}
                  (N_{I,J}-\mu_{I,J})_+.
$$
此界较强，直接由典型的平方根波动去估会过大。若引入阈值 $\delta=(V/F)L^{-B_7}$，则只需估
$$
  \boxed{\displaystyle
    \sum_{I,J\ {\rm grid}}\sum_{c,d}
                 (N_{I,J}-\mu_{I,J}-\delta)_+
                  \ll C D_* (V/F) L^{-B_2}.}                       \tag{7}
$$
事实上最大上偏差至多为**一次** $\delta$ 加上述所有正部。取 $B_7>B_2$ 即可。(7) 仍待证。与 (2) 相比它可以先固定区间，代价是只在超出阈值的样本上求和时要比平方根界更强。

## 5. 删去最大的上偏差

写 $D_{I,J}=N_{I,J}-\mu_{I,J}$。对 (7) 用的同一个 $\delta$，有
$$
  \sum_{I,J\ {\rm grid}}\sum_{c,d}
          \mathbf1_{D_{I,J}>\delta}\,D_{I,J}^2
                  \lesssim C D_* V .                               \tag{8}
$$
$\lesssim$ 从此处才允许任意预定小幂。证明如下。

固定 $I,J$ 非空，取一个 $s_*\in I$。把 $c$ 按 $c/C$ 的长度 $L^{-B_8}$ 分段，$B_8>B_7+2$。取该段中点 $c_*/C$。$j$ 从 $J$ 的最小整数 $a$ 到最大整数 $b$。给
$$
    \left[\frac{c_* a}{s_* X},\frac{c_* (b+1)}{s_* X}\right]
$$
作一个两边各扩 $O(L^{-B_8})$ 的非负光滑大权 $\Phi_*$，在扩张一半的区间上等于 1，其余处至多 1。用 [410 第 6 节](410-positive-determinant-and-a-local-density.md) 的二阶 Gevrey 核作卷积。因 $|s-s_*|/S\ll1/F$、$0<b_{c,d}/c<1$ 和 $V\asymp S X/C$，可取扩张常数使每个命中的 $Y/X$ 均落在值为 1 的部分。积分
$$
   \kappa_*=\frac{c_*\,\#J}{s_* X}+O(L^{-B_8}).
$$
若靠近 0，允许支撑越过零，并将相应的 $Y$ 列改作全整数。这样只增加非负项，且 [414 式 (1)](414-second-moments-on-short-prime-intervals.md) 的证明对整条实轴紧支的这种帽逐字适用。那里对 $Y$ 作 Poisson，随后只用帽的导数、衰减和支撑上界，均保持相同的对数幂约定。

取 $\mathcal P=\mathcal P_i(I)$，$m=\#\mathcal P\ll T$。令 $Z_s^*$ 为使用此帽及全整数列的 414 中的 $Z_s^0$。于是
$$
 \begin{split}
  D_{I,J}
  &\le \frac Xc\sum_{s\in\mathcal P} Z_s^*(c,d)
     +O\left(\frac TH (L^{-B_8}+1/F)\right)\\
  &\le \frac Xc\sum_{s\in\mathcal P} Z_s^*(c,d)+\delta/2 .
 \end{split}
$$
确实对 $s\mid c$ 不计帽的中心只会减小右端，其余中心先由 $c_*/c=1+O(L^{-B_8})$、$s/s_*=1+O(1/F)$ 比较。故 $D_{I,J}>\delta$ 时，$D_{I,J}$ 至多为第一项的两倍。由 414 式 (1)，固定矩形的平方费用 $\lesssim C D_* m/H$。这里只在取平方后把每个小 $c$ 段放宽，总代价为对数幂。合计 $I,J$ 用 $\sum_{I,J}m\ll S L^{O(1)}$，得到 (8)。

取 $U_*=F A^{.0002}$。由 (8) 高于 $U_*$ 的上偏差总和
$$
             \lesssim C D_* V/U_*\ll C D_* (V/F) A^{-.0001}.
$$
所以 (7) **只需在**
$$
               (V/F)L^{-B_7}<D_{I,J}\le F A^{.0002}                  \tag{9}
$$
**上证明**。在中心点两端的指数为 $.025,.0402$。这一步删除高上偏差用的是已得的平方上界，不能同样删去低于 $U_*$ 的整个区间。直接以 (8) 除以 $\delta$ 的代价相对于目标为 $F^2/V$ 乘小幂，仍有 414 的 $.015$。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_415.py`。[程序](check_415.py) 从两个方向检验 330 组素数同余及 146 次命中，另核对 561 个数列项、1,657 个有理矩形比较和 32 个有理端点。118 个矩形超过测试阈值。

[UpperProgression.lean](UpperProgression.lean) 的 10 条局部定理在锁定的 Lean 4.36.0 下通过。覆盖同余代回、唯一性、正权矩形、向外取整、两个截断、归一化与三个素因子的尺度。公理只含 `propext`、`Classical.choice`、`Quot.sound`。这些核查不包含原格的分列与方差估计，也没有证明 (7) 的中段。
