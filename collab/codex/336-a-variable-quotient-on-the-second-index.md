# 把差商的可变部分放在第二个指标

## 1. 换过指标的估计

沿用 [333](333-the-middle-pair-with-one-congruence.md) 的四素数尺度。$s,t\asymp S$ 为互异素数，$(st,A)=1$，辅助奇素数 $a\nmid A$。取
$$
 \begin{gathered}
 .5705\le\nu\le.5776,\qquad .281\le\sigma\le\nu/2,\qquad
 .5347\le q\le.5625,\qquad f=\nu-q,\quad h=\nu+q-1,\quad r=\sigma-h,\\
 S=A^\sigma,\quad F=A^f,\quad H=A^h,\quad R=S/H,\quad a\asymp A^\alpha,
       \qquad \theta=7/64 ,\\
 .0001\le\alpha\le.016,\qquad \alpha+.00005\le f,\qquad
              (17/4+\theta)\alpha+\sigma/4-h\le-.0001 .
 \end{gathered}                                                       \tag{1}
$$
尺度可有对数幂扰动。$\lesssim$ 允许任意预定的 $A^\epsilon$，有固定余量的条件可容许一致 $o(1)$ 变化。取 $a_0\in\{1,a\}$，$Q'=a_0st$。在
$$
     1\le G\lesssim F/a,\quad g\asymp G,\quad (g,a)=1,\quad ag\mid s-t
$$
的任意位置子集 $\mathscr P$ 上，定义
$$
 \begin{aligned}
 K_0&=C_0 H S,\quad 1/2\le K\le K_0,\quad D'=K_0/K,\qquad
      1/2\le J\ll_{\log}a S,\qquad X^2\asymp_{\log}\frac{aG}F\frac1{D'}\frac J{a S},\\
 B_k&=\chi_0(k/K)\!\!\sum_{\substack{h_1,h_2\ne0\\ h_1t-h_2s=\iota k}}
              \psi_1(h_1/H)\psi_2(h_2/H),\qquad
 U_j=W(j/J){\rm e}_a(\epsilon_0 j\bar s),\\
 \mathcal K^\natural&=\sum_{j,k\ge1}U_j B_k
       \sum_{\substack{a_0\mid c\\(c,st)=1}}
       \frac{S(A k\overline{st},\pm g j;c)}{\sqrt{st}\,c}
       \Phi\left(\frac{4\pi\sqrt{A g k j}}{\sqrt{st}\,c}\right).
 \end{aligned}                                                       \tag{2}
$$
光滑条件、正负号和位置依赖如 [317 第 1 节](317-the-paired-column.md)，$C_0$ 为足够大的定常数。则
$$
 \boxed{\displaystyle
       \sum_{\mathscr P}|\mathcal K^\natural|
             \lesssim\frac{S^2}a\sqrt{a S}\,H
                         \left(\frac F{a G}\right)^\theta .}         \tag{3}
$$
这里 **$g$ 在 $j$ 上**，没有要求 $(c,g)=1$。一般不能把它在 Kloosterman 和中换到另一侧。下一篇直接产生 (2)。

## 2. 处理例外谱的固定指标

位置数 $\lesssim S^2/a$，先数 $s\equiv t\bmod a$ 再取 $g\mid s-t$。由 (1) 有 $(Ag,Q')=1$，$GJ,K\lesssim S^2$，且
$$
 \begin{gathered}
 .4\sigma\le r\le.65\sigma,\qquad \alpha\le .06\sigma,\qquad
       7\alpha\le\min(r,h)-.028,\quad \alpha+h\le .1561,\\
 \alpha+2\theta(h+\sigma)-h\le-.002,\qquad
   3\alpha+2\theta\sigma-(1-2\theta)r\le-.0005,\\
 4\sigma-1-f\ge.081,\qquad
       \alpha+2\theta(.0795)+(1+f)/2-2\sigma\le-.007 .
 \end{gathered}                                                       \tag{4}
$$
这是实线性不等式，见 [LiftedColumn.lean](LiftedColumn.lean) 的 `lift_scale_input`。由 317 式 (3) 有 $\|B\|_2^2\lesssim H^2(1/H+1/D')$。

按 [Pascadi 第 3 节的引理 B、D、G、H 及命题 E](https://arxiv.org/html/2404.04239#S3)，同 317 用 $\infty,1/a_0$ 两尖点，后一尖点用正合因子 $st$。全纯和连续谱用 $A$ 的层外反演和两次一般大筛。$gj$ 仅为稀疏指标，二范数 $\lesssim\sqrt J$，$GJ$ 是长度上界。由 (4) 和 $D'\le 2K_0$ 足够。谱高和归一化光滑权的处理同 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md)。对 Maaß 谱用 $\omega$ 标记每个形式，取例外谱参数 $\theta_\omega=\sqrt{1/4-\lambda_{\rm Lap}}$，其余取 0。由上述引理 D，小自变量费用只须
$$
           \lesssim (F/(aG))^\theta(a S/J)^\theta (D')^{\theta_\omega}.
$$
相应的三项各不小于 1 或只差允许的损失。截断高谱用 Bessel 方程，实参数接近 0 时的对数也可吸收。

逐个形式用两次层外 Hecke 反演
$$
 \begin{aligned}
 R_\omega(Ak)&=\sum_{v\mid(A,k)}\mu(v)\lambda_\omega(A/v)R_\omega(k/v),\\
 R_{\omega|W_{st}}(g j)&=\sum_{u\mid(g,j)}
             \mu(u)\lambda_\omega(g/u)R_{\omega|W_{st}}(j/u).
 \end{aligned}
$$
平凡中心特征下层外本征值为实数，允许相应共轭。写 $j=u b' j_1,\ b'\mid(Q')^\infty,\ (j_1,Q')=1,\ J_1=J/(ub')$。由乘法公式
$$
 \lambda_\omega(A/v)\lambda_\omega(g/u)
       =\sum_{d\mid(A/v,g/u)}\lambda_\omega(n_*),\qquad
                n_*=\frac{A g}{v u d^2}.
$$
所以取出 $\lambda_\omega(j_1)$ 后留下的固定指标为 $b'n_*$，并且 $(n_*,Q')=1,\ n_*\lesssim AF$。这里没有假设 $(A,g)=1$。

置
$$
       D_0=\min(D',A^{.0795}),\qquad Y_*=\frac{S^4}{A F},\qquad
       \Delta_0=A^{2\theta(.0795)}(S^{-1}+Y_*^{-1/2}).
$$
由 (4) 有 $D_0\lesssim Y_*,\ a\Delta_0\lesssim1$。第一列的平方费用为
$$
 \frac1{b'}\sum_\omega D_0^{2\theta_\omega}
               |R_{\omega|W_{st}}(b'n_*)|^2
 \lesssim \min(D_0,b'^2)^{2\theta}\big(1/b'+Y_*^{-1/2}\big)
 \lesssim 1 .                                                       \tag{5}
$$
第一步在例外谱用 [Pascadi 引理 G 式 (3.28)](https://arxiv.org/html/2404.04239#S3.SS4)，加权参数取 $\max(1,D_0/b'^2)$，因为 $\mu(1/a_0)=1/Q'$，且 $(b'n_*,Q')\le b'$。若尺度有任意小幂扰动，可直接将参数截到该式上界，差额至多任意小幂。非例外谱用同一引理的普通界。第二步用 $4\theta<1,\ 2\theta<1/2$。当 $(b',st)>1$ 时，(5) 可用 $\Delta_0$ 代替 1。若 $(b',st)=1$ 而本原层漏掉 $p\in\{s,t\}$，则 $p\nmid b'n_*$，照 317 第 2 节在 $p$ 处提升，用 $1/p$ 乘层 $Q'/p$ 的无权界，再付 $D_0^{2\theta}$，也得 $\Delta_0$。这是对相应旧子空间的估计，正合因子算子保持该空间且酉。

## 3. 变化的除数得到调和权

按 317 第 2 节分以上两种及其余一种本原来源，记第一列费用界为 $\xi=\Delta_0$ 或 1。第二列记
$$
 E=\frac1{J_1H^2}\sum_\omega
 \left|
 \sum_{(j_1,Q')=1}U_{ub'j_1}\lambda_\omega(j_1)
                 \sum_n B_{vn}R_\omega(n)
 \right|^2,\qquad \beta=D'v .                                       \tag{6}
$$
仅对各自本原来源和保留的谱高求和。**先对真实位置及其除数用 Cauchy**。每个位置的 $v,u,d,b'$ 合计只有 $A^{o(1)}$ 种，故第一列除以 $\sqrt{b'\xi}$ 后总平方和 $\lesssim S^2/a$。第二列乘回 $\sqrt{b'\xi}$，由 $b'J_1=J/u$ 及 $J(aS/J)^{2\theta}\lesssim a S$，只须
$$
       \sum_{\mathscr P}\sum_{v,u,d,b'}\frac{\xi}u
             (D'/D_0)^{2\theta} E \lesssim S^2/a .                   \tag{7}
$$
求和中 $v\mid A$ 在全部位置上只有除数个选项。$u$ 可变，但展宽以后只须 $\sum_{u\ll G}1/u$。$d$ 不进入 (6)，逐位置按除数计。$b'$ 含 $s,t$ 时逐位置估计，其余 $b'$ 是 1 或 $a$ 幂。这个次序省去了 333 式 (8) 中的 $\min(G,V)$。

若 $K/v\le S$，由 317 第 3 节 $E\lesssim a/H$，用 (4) 即可。否则 $\beta\ll H$，由该节
$$
                  E\lesssim \beta^{-1}+aH/(u b'\beta^2).            \tag{8}
$$
$D'> A^{.0795}$ 时直接以 (8) 结束。确实 $(D'/D_0)^{2\theta}/\beta\le1$，另一项即使删掉 $ub'$ 后至多 $A^{.1561-2(.0795)+o(1)}$。余下 $D'\le A^{.0795}$ 时 (7) 已无 $D'$ 的外部损失。

## 4. 余类平均的范围

先说明 [331 式 (1)](331-the-cost-of-one-residue-prime.md) 与 [332 式 (1)](332-the-translation-sum-at-the-second-cusp.md) 所需的一处延伸。当 $S^{.4}\lesssim R\lesssim S^{.65}$ 时，331 保持原式，332 将中间项 $a^6S^{.6}$ 换为
$$
                          a^6(S/R+R).
$$
事实上 331 的 $U_c\le S^{1/4}$ 仍有 $U_c\lesssim R,\ U_c R\lesssim S$。在该文式 (2) 后，谱高项所用的 $U\lesssim aS$ 及 $R\lesssim S$ 不变，含 $U R/S$ 的乘积项以 $a^2(1+R/v_0)$ 估计。含 $s\mid b_2u$ 的粗界只用 $R\le S$，式 (5) 用 $U R\lesssim S$。末节 $s\mid b_2$ 用 $D_0\ge s$ 和 $R\lesssim S^{.65}$ 足够（这里的 $D_0$ 是 331 的提升比）。332 第 4 节式 (6) 直接保留 $R^{-1}+a^2 RK/Y+R/S$，再在结尾保留
$$
        H_Z\big[a^4(Q_0+S Z)(R^{-1}+R/S)+a^5 XR/S\big].
$$
用该处的 $Q_0\lesssim a^2 S,\ X\lesssim a S$ 即得。除以 $S/a$ 后，这个更改的中间项由 (4) 支付。

回到 (6)。逐位置部分可沿用 [333 第 3 节](333-the-middle-pair-with-one-congruence.md)，把 $v'$ 换为 $v$，$b'$ 的长度分母换为 $u b'$。具体地，补轴费 $\lesssim 1/(H\beta)+a/(u b'\beta^2)$，前两种本原来源用 $a\Delta_0\lesssim1$，其余用一次整除的本原关系取出 $s,t$。零模式费 $\lesssim (1+a\beta/H)/(R\beta)$。在非零模式 $0<|r'|\lesssim R$ 上 $s\nmid r'$。令 $M_*\asymp a_0 S R\beta$ 为变换后的长度。对 $T\le aS$，模 $s$ 正交及一般大筛给出至多 $a^3 S^{2\theta}R^{-1+2\theta}$，由 (4) 足够。

对 $T>aS$，先看 317 式 (7)。变换后 $j_1$ 列的相位为 $\mathrm e_a(\epsilon_0 u b' j_1\bar s)$，另一列的相位为 $\mathrm e_s(\pm m\overline{a_0 v r'})$。逐位置费用为 $\lesssim 1/\beta+aR/(u b')$，故 $(b',st)>1$ 时已够。其余同 333 第 4 节合并，两指标公因子记为 $d'$。$d'\ge\sqrt{J_1 T}/S$ 时只用普通大筛，余下
$$
      X_1=J_1/d'\lesssim aS,\quad S\lesssim Y_1=T/d'\lesssim a S^2 .
$$
仅在合并的线性式上去掉第一因子与 $st$ 互素的条件，代价 $\lesssim S^{-1}(1/\beta+aR)$，由 $a\lesssim H$ 足够。对固定 $s,v,u,b',d'$，分离后两列对 $t$ 共用，第一列的加性分子允许任意变化，但在此步已经固定。$(j',a_0)=1$ 与此相位之积的 Fourier 系数绝对值和至多为 2。

按 $g\mid s-t$ 计重，才放大到 $t\equiv s\bmod a$ 的全体位置。应用上述 332 的延伸，除以 $S/a$ 后长度项至多
$$
 a^{9/4+\theta}\frac{a S^{1/4}}{a_0 S^3}(X_1+S)(Y_1+SR)
       \lesssim a^{17/4+\theta} S^{1/4}\frac{\beta}H .
$$
已用 $T\lesssim a_0 S R\beta$。再乘 $(T/M_*)^{1-2\theta}/\beta$，合计 $d'$ 的调和和、各块和 $s$。对每个固定的 $u,v,b'$，总费用除以 $S^2/a$ 至多
$$
                    \lesssim 1/\beta + a^{17/4+\theta} S^{1/4}/H
                    \lesssim1
$$
由 (1) 得到。用第 3 节的 $1/u$ 合计即证 (7)，因而得到 (3)。这一证明只在 $D'\le A^{.0795}$ 用变换后的平均，与 (8) 分开使用。
