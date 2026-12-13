# 在非负平方和上移动差商

## 1. 目标

考虑 [275 式 (4)](275-the-full-e-window-with-two-right-primes.md) 的第二次平方。保留 [307 式 (3)](307-triples-through-17-over-32.md) 的记号，短变量尺度为 $N$，右侧三组尺度为 $P,R,S$，$B=NR$，$F=N/P$，$H\asymp_{\log} B^2 S^2/(AF)$，$q=\log_A(PRS)$，$\beta=\log_A B,\ \sigma=\log_A S$。各尺度及倒数在 $A$ 的固定幂内，$\lesssim$ 允许任意预定的 $A^\epsilon$。目标是在
$$
      1\lesssim F,\qquad F^3\lesssim S,\qquad
      \sqrt S\lesssim H,\qquad FH\lesssim S
$$
时，对平方自由内除数将 307 的非零谱代价改为
$$
       \boxed{\displaystyle
       \Delta_*=2(.25-\sigma)_+
              +\left(\frac{11}{17}\sigma-\log_A H\right)_+.}          \tag{1}
$$
对角、完整周期、混合项和补全零频仍须另检验。本篇证明几何变换和第一列的矩估计。下一步还要处理两份内除数的公因子和第二列的矩。

## 2. 同时约去分子分母

写 $\mathrm e_c(x)=\exp(2\pi i x/c)$，$\bar x$ 表示模 $c$ 的逆。取非负紧支光滑权 $w_1,w_2$，支在正紧区间；$C_*\asymp_{\log} BS$。考虑
$$
 \mathcal W=\sum_{1\le f\ll F}\sum_{(d,c)=1}
  w_1(d/B)w_2(c/C_*)
  \left|\sum_{s_0\asymp S,\ (s_0,c)=1}\lambda_{s_0}
    \sum_{h\ne0}\psi(h/H)\mathrm e_c(A f h\overline{d s_0})\right|^2.
$$
$\psi$ 为整条实轴上的紧支光滑帽。所有谱估计约定如 [351](351-keeping-both-signs-through-the-cusp-transform.md)，各固定阶导数损失可取充分小。$\lambda_{s_0}$ 是模长 $\lesssim1$ 的任意共同权，支在与 $A$ 互素的平方自由整数上。负 $f$ 换掉 $h$ 的符号即可。允许把 $f$ 的上端扩为在 $[0,C]$ 上大于等于 1 的非负光滑帽 $w_3(f/F)$，再作光滑分段。

令 $g=(f,c),\ f=g u,\ c=g c_1$。固定 $g,c_1,u$ 时 $(u,c_1)=1$，先把 $d$ 的条件从 $(d,g c_1)=1$ 放宽到 $(d,c_1)=1$。内权仍有 $(s_0,g)=1$，此处不能随意去掉。对单位 $a\bmod c_1$，定义
$$
       P_{c_1}(x)=\sum_{d\equiv x\bmod c_1} w_1(d/B),\qquad
       Z_{g,c_1}(a)=
          \sum_{(s_0,g c_1)=1}\lambda_{s_0}
           \sum_{h\ne0}\psi(h/H)\mathrm e_{c_1}(A h\overline{a s_0}).
$$
代换 $d\equiv u a\bmod c_1$ 后，整项成为
$\sum_a^*P_{c_1}(u a)|Z_{g,c_1}(a)|^2$。**此时**可在 $u$ 的和中去掉 $(u,c_1)=1$，因为新增的每一项也是非负实数。即
$$
 \boxed{\displaystyle
  \mathcal W\le\sum_{g\ll F}\sum_{c_1,u\ge1} w_2(g c_1/C_*) w_3(g u/F)
                    \sum_{a\bmod c_1}^*P_{c_1}(u a)|Z_{g,c_1}(a)|^2 .} \tag{2}
$$
等式只用于互素的 $u$。对其余 $u$ 没有把乘 $u$ 当成置换。上述过程也允许先对 $d,c$ 取各自一个略有放宽的尺度。

展开平方。两内除数为 $s_0=m s,\ t_0=m t$，$m=(s_0,t_0)$，故 $m,s,t$ 两两互素且平方自由。令
$$
                 Q=m s t,\qquad k=h_1 t-h_2 s .
$$
$Q$ 是最小公倍数。对 $P_{c_1}$ 的整数和作 Poisson，两个内除数及频率固定后的几何因子为
$$
       \boxed{\displaystyle
       \frac B{c_1}\sum_{j\in\mathbb Z}
          \widehat w_1(Bj/c_1)\,S(A k\overline Q, j u;c_1),\qquad
                                           (c_1,Q)=1 .}              \tag{3}
$$
这里 $S(x,y;c)=\sum_{a\bmod c}^*\mathrm e_c(x\bar a+ya)$。式 (3) 的 $u$ 已和光滑的 $j$ 相乘。若在 (2) 展开后才想交换 Kloosterman 和的因子，通常会遇到 $(u,c_1)>1$。这也是先在非负式中变换的理由。

## 3. 两个零项与尺度

先把 $k=0$ 的项保持在 (2) 中。每个单位类 $P_{c_1}(x)\ll1+B/c_1\lesssim 1$，这里 $g\ll F\lesssim S$，$c_1\asymp C_*/g$。每对内除数有 $O(Hm/S)$ 对非零频率，且 $\sum_{s_0,t_0\asymp S}(s_0,t_0)\lesssim S^2$。若只按这个逐类上界会多算 $c_1/B$。实际对 $r=(u,c_1)$，乘 $u$ 的每个像最多有 $r$ 个原象，所以
$$
                 \sum_{a\bmod c_1}^*P_{c_1}(u a)
                      \le r\sum_{r\mid d} w_1(d/B)\ll B.
$$
最后一步用正紧支撑。于是对角除以 $\mathcal D=B^2 S^3$ 后至多
$\lesssim FH/S$，这里 $\sum_g (F/g)(C_*/g)\ll FC_*$。

对 $k\ne0,\ j=0$，Ramanujan 和及 $\sum_{c_1\asymp C_*/g}(Ak,c_1)/c_1\lesssim1$ 给出的相对代价至多
$$
                 \lesssim FH^2/(BS)
                       \asymp_{\log} A^{2\beta+q+2\sigma-2}.
$$
此处按 $g$ 只需调和和。余下 $|j|\asymp J\lesssim S/g,\ u\asymp X\ll F/g$。截掉高 $j$ 时用 $\widehat w_1$ 的快速衰减。为便于按谱高截断，先记 $|k|\asymp K\ll HS/m$，$D'=C_2 HS/(mK)\ge1$。设 $m\asymp M_0$。Bessel 参数的平方和谱和前的系数分别为
$$
       Z^2\asymp_{\log}\frac{A K J X}{Q(C_*/g)^2}
           \asymp_{\log}\frac1{D'}\frac{gJ}S\frac{gX}F,\qquad
                 B\sqrt Q\asymp BS/\sqrt{M_0}.                      \tag{4}
$$
采用 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 的两尖点公式。$k$ 的两符号以及 $\psi$ 在零点处的共同光滑性保留到 Maaß 尖点谱上，再按 351 式 (11) 对 $c_1/(C_*/g)$ 积分。对 $j/J,u/X$ 用共同光滑帽作 Fourier 分离，允许每个模式有依赖谱和位置的有界外标量。低谱高上的小参数损失是 $(S F/(g^2 J X))^\theta$，$\theta=7/64$，若保留 $K$ 分块还须付 $(D')^\theta$。归一化导数同样成立。两尖点迹公式与大筛的外部输入同 [Pascadi 第 3 节](https://arxiv.org/html/2404.04239#S3)。

## 4. 光滑乘积列的第四矩

用 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的 $\mathscr A_\pi,\langle\;\rangle_Q$，只计低位 Maaß 尖点谱。令
$$
       a_n=\sum_{j u=n} F_1(j/J) F_2(u/X),
 \qquad Q\asymp Q_*,
 \qquad \mathbb E T=Q_*^{-1}\sum_{Q\asymp Q_*}\langle T\rangle_Q .
$$
这里 $j,u$ 为正整数，二帽光滑、支在正紧区间，对所有层共用。允许除数级重数和任意层子集。下式可用于任意层，不要求 $j u$ 与层互素
$$
 \boxed{\displaystyle
       \left(\mathbb E\,\mathscr A_\pi(a;J X)^4\right)^{1/4}
                   \lesssim (1+X^6/Q_*)^{1/12}.}                    \tag{5}
$$
归一化短和记为
$P_{i,\pi}(Y)=Y^{-1/2}\sum_n F_i(n/Y)\lambda_\pi(n)$。
对本原层 $C$ 用 $w_\pi=|R_\pi^{(C)}(1)|^2$。两个输入是
$$
 \begin{aligned}
 \sum_{C\asymp C_*}\sum_{\pi\ {\rm prim.}\ C} w_\pi
                  |P_{1,\pi}(Y)|^6&\lesssim C_* ,\\
 \sum_{\pi\ {\rm prim.}\ C}w_\pi |P_{2,\pi}(Y)|^{12}
                        &\lesssim 1+Y^6/C .
 \end{aligned}                                                       \tag{6}
$$
首式是 [011 式 (2)](moments/011-smooth-indices-at-arbitrary-levels.md)。次式把六份本原短和用 Hecke 乘法并成线性式。一般两列合并时，每个公因子 $r$ 的卷积二范数由两列在 $r$ 的倍数上的二范数之积乘除数界控制。按 $r$ 用 Cauchy 及除数界，迭代五次，得到长度 $\ll Y^6$、二范数 $\lesssim1$ 的系数。公因子只要求与 $C$ 互素，故可逐 $C$ 用谱大筛。若 $Y$ 小到无项直接略去。

在 $Q=C L$ 的旧空间，按 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 先对缩放 $D\mid L$ 取三角不等式。所得项为
$$
          \sqrt{\frac{D}{JX}}\,
       \left|\sum_{D\mid ju} F_1(j/J)F_2(u/X)\lambda_\pi(ju/D)\right| .
$$
固定 $L,D$。写 $j=a i,\ u=b l$，其中 $a,b$ 各是原整数支于 $D$ 的全部素数幂之积，$(i l,D)=1$，$D\mid ab$。固定幂范围内 $a,b$ 各只有 $\lesssim1$ 种。确实对任意 $\delta>0$，以 Rankin 权计数用
$\prod_{p\mid D}(1-p^{-\delta})^{-1}\le O_\delta(1)^{\omega(D)}=A^{o(1)}$
再付任意小幂。设 $k_0=ab/D$，本原系数中可提出 $\lambda_\pi(k_0)$。对 $\lambda_\pi(il)$ 作 Hecke 反演，公因子 $r\mid(i,l)$ 满足 $(r,CD)=1$。余下的项至多是
$$
    \frac{|\lambda_\pi(k_0)|}{r\sqrt{k_0}}\,
       |P^{[D]}_{1,\pi}(J/(ar)) P^{[D]}_{2,\pi}(X/(br))|,
$$
其中上标表示仅保留素于 $D$ 的指标。除 $1/r$ 外前因子 $\lesssim1$。

为恢复光滑性，用本原 Euler 乘积的倒数在 $p\mid D$ 处的因子
$1-\lambda_\pi(p)p^{-z}+\mathbf1_{p\nmid C}p^{-2z}$。逐系数相乘给出
$$
       P_{i,\pi}^{[D]}(Y)=\sum_{d\mid\operatorname{rad}(D)^2}
               \frac{\alpha_\pi(d)}{\sqrt d}\,P_{i,\pi}(Y/d),
                   \qquad |\alpha_\pi(d)|\lesssim d^\theta .
$$
这也覆盖 $p\mid C$。对固定 $L,D,a,b,r,d_1,d_2$，两个尺度都与 $C$ 无关。取上界后可去掉 $(r,C)=1$ 的筛选。用 (6) 和 Hölder，在 $C\asymp Q_*/L$ 上的第四矩除以 $LQ_*$ 后至多
$$
      \lesssim L^{-2}\big(1+L X^6/Q_*\big)^{1/3}.
$$
小于 1 的层尺度有项时按常数处理。其余标签在第四范数中只用 $\sum_r 1/r\lesssim1$ 和除数级选择。最后**在四次方中**按 $L$ 合计，因 $\sum_L L^{-5/3}$ 收敛，得到 (5)。

回到 (4)，每个 $Q$ 按 $m,s,t$ 只有除数级个位置。取 $Q_*=S^2/M_0$，$F^3\lesssim S$ 给 (5) 的费用 $\lesssim M_0^{1/12}$。第二列仍为 $h_1 t-h_2 s$，不含 $u$。交换两个尖点的符号或在某个尖点作 Fricke 变换均不改变上述旧空间范数。这里的第十二矩仅用在长度至多 $F/g$ 的一侧。
