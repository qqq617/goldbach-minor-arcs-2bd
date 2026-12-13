# 在有符号变换中保留两枚辅助素数

## 1. 一个整模判据

要处理 [379 式 (2)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 以及含两枚或三枚短列素数的同类和。逐个取充分大的整数 $A$，$L=\log(2A)$。取独立区间上的素数 $p$ 及一枚或两枚素数之积 $d$，每枚均大于 $\lfloor A^{.1336}\rfloor$ 且不整除 $A$。设 $p,d,m,l$ 尺度为 $P,D,M,Q_*$，$N=D P,\ MN\asymp_{\log} A$，$(l,A)=1$。$m,l$ 上允许联合权 $|\lambda(m,l)|\le L^C\tau(ml)^C$，$dp$ 上只取独立区间和可逐列分部求和去掉的对数权。记
$$
  \nu=\log_A N,\quad \sigma=\log_A P,\quad q=\log_A Q_*,
 \qquad f=\nu-q,\quad h=\nu+q-1,\quad\theta=7/64.
$$
以下严格不等式均要求固定余量，代表点与尺度间允许一致 $o(1)$ 的变化。用到的范围为
$$
 \begin{gathered}
 .529\le q\le .5625,\quad q<\nu\le.655,\quad .139\le\sigma\le.30,\\
 0<\alpha<f,\quad f+\alpha<\nu-\sigma,\quad
 h<\sigma,\quad f+h-\sigma<\alpha,\quad
                 2\theta(h+\sigma+\alpha)<h .                      \tag{1}
 \end{gathered}
$$
对 $\tau=0,\alpha$ 分别写
$$
 \begin{gathered}
   \beta=\sigma+\tau,\quad r=\beta-h,\quad
   E=(\nu+q)/2+3\beta/2-1,\quad B=E+(.25-\beta)_+,\\
   J_c=\min\{f/2,\ (3(f+\tau)-25\sigma/32)_+/4\},\\
   K_c=\begin{cases}
      (r-6\beta/17)_+/2,&7(\sigma-h)>\sigma,\\
      r/2,&\text{其余情形}.
   \end{cases}
 \end{gathered}
$$
若第一行分支的严格余量不够，可以改取 $r/2$。要求
$$
               E+\theta+f-\alpha+h/2-\sigma<0                      \tag{2}
$$
及以下三项中的任意一项，不同 $\tau$ 可作不同选择。
$$
 \begin{array}{ll}
 {\rm I}&E+\theta<0,\\
 {\rm II}& E+J_c+\theta/2+(.25-\beta)_+/2<0,\\
 {\rm III}& \beta<2h,\quad B+J_c+K_c<0,\quad
                  B+\max(\theta\beta,f/2)-(1/2-\theta)r<0,\\
          & B+(f-h)/2+\tau<0,\quad B+\theta(\beta+\tau)-h/2<0 .
 \end{array}                                                        \tag{3}
$$
本篇给出的书面结论为
$$
 \boxed{\displaystyle
       \sum_{d,p,m,l}\lambda(m,l)
           \left(\mathbf1_{l\mid A-mdp}
                   -\frac{\mathbf1_{(mdp,l)=1}}{\varphi(l)}\right)
                            \ll_J A L^{-J}\qquad(J>0) .}            \tag{4}
$$
每份标签按原来的重数计算。在 379 式 (4) 取 $\nu=.625,\ \sigma=.25,\ q=.5625,\ \alpha=.001$，两个 $\tau$ 都满足 III。

## 2. 第一次平方及换元的次序

令 $F=N/Q_*,\ H=L^{C_1}Q_*/M,\ R=A^\alpha$，$C_1$ 充分大。按 [278 式 (4)](278-the-whole-large-third-prime-range.md) 在首次 Cauchy 前对 $a\asymp R,\ a$ 为不整除 $A l$ 的素数取平均，并按 $dp\bmod a$ 分组。每个 $l$ 上这些素数至少有 $\gg R/L$ 个。外权平方代价 $\ll M Q_* L^{O(1)}$，故目标是方差 $\ll MN^2 L^{-B_1}/Q_*$，$B_1$ 任意。$l,m$ 放宽为光滑大权。

* 完整周期用 $Q_*R/N$ 省固定幂。在模 $la$ 的类向量中，可以逐个模 $a$ 的类先减本类均值，再以上界改减共同均值。每个 $la$ 只有除数级表示。按 278 的本原乘性大筛、诱导误差及 $p$ 上的 Siegel–Walfisz，得到任意对数精度。同一短积的误差用 $Q_*R/N$。混合项按该文的 Weil 界在 $h_1$ 上合计公因子，有 $\sqrt N/M$，因 $1.5\nu\le.9825$ 足够。双中心同那里。
* 非零差写成 $c-dp=\pm l a g$，$c$ 是另一份左积。$ag\ll F$，$f\le.126<.1336$，故 $(c,dp)=1$，$a$ 与两份左积互素。按 278 第 2 节先在真乘积和周期上去掉 $a\nmid l$ 的限制，误差 $\lesssim Q_*/N+1/R$。$l$ 的剩余单位条件 $(l,A)=1$ 用 $\sum_{t_0\mid(l,A)}\mu(t_0)$，固定 $t_0$。本篇直接保留 $g$，允许 $(g,A)>1$ 和 $a\mid g$。所有 $t_0$ 只有除数个，容许的任意小幂只花在以下有固定幂余量的部分。
* 在 $m$ 上作 Poisson，固定一个差的符号，提出 $M/Q_*$。非零频 $0<|h_1|\ll H$ 的有理相位为 $\mathrm e_c(A g a h_1\overline{dp})$。目标尺度为 $N^2$。取 $g\asymp G\ll F/R$，按 278 第 3 节、[284 第 4 节](284-the-balanced-three-prime-window.md) 对 $p,a$ 做混合分部求和，对 $h_1/H$ 保留整条实轴上的光滑帽。$l/Q_*$ 是 $\pm(c-dp)/(g R Q_*)$ 除以 $a/R$，第一变量关于 $p$ 单调，分离的费用没有 $F/(GR)$ 的损失。$t_0\mid l$ 只要求 $c\equiv dp\bmod g a t_0$。外列 $g,c,d$ 作 Cauchy，位置数 $\ll G N D$。固定原位置时 $p\bmod gt_0$ 是唯一的单位类。用所有类的平方和作上界，仍留 $c\equiv dp\bmod ga$ 于内列。两个条件是原条件的等价写法，因为 $(t_0,a)=1$。

对单位类 $i\bmod gt_0$ 取 $\lambda=\bar i\bmod g$ 的整数代表。令
$$
   d=c\lambda+g z,\qquad
   \lambda_{p,a}\equiv\bar p\bmod ga,\qquad
   b_{p,a}=(\lambda_{p,a}-\lambda)/g .
$$
于是 $z\equiv c b_{p,a}\bmod a$。原位置 $(c,g)=1$，故相位变为 $\mathrm e_c(A a h_1\overline{z p})$。这时才放宽外列，在所有新位置直接用这个表达式，保留 $(z,c)=(pa,c)=1$，不再要求 $(g,c)=1$。所需平方和以及目标尺度为
$$
 \begin{split}
 \mathcal W_G={}&\sum_g\sum_c w_1(c/N)
 \sum_{i\bmod gt_0}^*\sum_{(z,c)=1} w_2((c\lambda+g z)/D)\\
   &\quad\cdot
 \left|\sum_{\substack{p\equiv i\bmod gt_0,\ a\asymp R\\
                  (pa,c)=1,\ z\equiv c b_{p,a}\bmod a}}
      \lambda_p'\xi_a\sum_{h_1\ne0}\psi(h_1/H)
                     \mathrm e_c(A a h_1\overline{z p})\right|^2,
      \qquad \mathcal D_G=\frac{D^2P^3}{G}.                         \tag{5}
 \end{split}
$$
$\lambda_p',\xi_a$ 为分离权，模长 $\lesssim1$，$w_i$ 是固定光滑非负大权。$a,p$ 都只取不整除 $A$ 的素数。

## 3. 辅助素数相同与不同

把 (5) 展开为 $p,p',a,a'$。先全取 $a=a'$ 的部分，这是对 $a$ 求和的一组非负平方。固定 $a$，再按 $b_{p,a}\bmod a$ 分组。因为 $(a,c)=1$，每个 $z$ 至多对应一个类 $b$。在这个类上写 $z=cb+a y$。此时 $(y,c)=1$，相位成为 $\mathrm e_c(A h_1\overline{y p})$。仍在非负平方内，故可以把 $a\mid c$ 的新位置一起补入，直接用新相位。若 $a\ne a'$，取 $b$ 为模 $a,a'$ 的 $b_{p,a},b_{p',a'}$ 的 CRT 代表。这一步在交叉项里，保留 $(aa',c)=1$。统一写成
$$
 l_0=(a,a'),\quad u=a/l_0,\quad u'=a'/l_0,\quad
 u,u'\asymp U=A^\tau,\qquad B_0=g[a,a'],\quad
                      b_0=\lambda+g b .
$$
相同时 $\tau=0$，不同则 $\tau=\alpha$。于是 $b_0 p\equiv1\bmod ga,\ b_0 p'\equiv1\bmod ga'$，所以 $(b_0,B_0)=1$，不必假定 $g$ 与 $aa'$ 互素。令
$$
 S_1=P U,\quad s_1=u'p,\quad t=u p',\qquad
             k=h_1 t-h_2 s_1,\quad Q=s_1 t .
$$
取 $z=c b+[a,a']y$，合并相位为 $\mathrm e_c(A k\overline{y Q})$。相同时除 $\lambda$ 外还固定同一个 $b$，不同时 $b$ 由两枚内标签决定。没有新的自由余类因子。$k\ne0$ 时在 $y$ 上补全得
$$
       \frac{D}{B_0 c}\sum_{j\in\mathbb Z}
          \widehat w_2(jD/(B_0 c))\,\mathrm e_{B_0}(j b_0)
                      S(A k\overline Q,j;c),\qquad(c,Q)=1 .           \tag{6}
$$
$S$ 为经典 Kloosterman 和。这正是先把 $g$ 移入整数坐标的作用。即使 $(B_0,Q)>1$，求和模数 $c$ 上也没有额外的 $(c,g)=1$ 限制。

$k=0$ 时 $H\ll P A^{-c_1}$，必有 $p=p'$，$h_1=u' j_0,\ h_2=u j_0$。每次的频率数 $\ll H/U$（无解时仍成立）。每个 $c$ 有 $\ll D/(G R U)$ 个 $y$，由 $f+\alpha<\nu-\sigma$。有 $O(G R U P)$ 个位置。除以 $\mathcal D_G$ 后至多 $\lesssim GH/(P U)$，由 $f+h-\sigma<\alpha$ 省固定幂。

$k\ne0$ 时，$p\ne p'$ 的位置数 $\lesssim R U P^2$，因 $g\mid p-p'$。相同 $p$ 的位置至多 $O(G R U P)$，$G<P$。因此 (6) 中 $j=0$ 按 $\sum_{c\asymp N}(A k,c)/c\lesssim1$ 合计，除以 $\mathcal D_G$ 至多 $\lesssim H^2/N$，而 $2h-\nu=\nu+2q-2\le-.22$。

## 4. 非零模式和两个较直接的界

取 $|j|\asymp J_1\lesssim J_*=G R S_1,\ |k|\asymp K\ll K_*=C_2 H S_1$，$C_2$ 充分大，$D'=K_*/K\ge1$。将 (6) 的权按 [350 第 3 节](350-two-fourth-moments-for-the-six-prime-range.md) 及 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 分离，保留两个符号的同一个实轴帽供下一节使用。Bessel 参数的平方及谱和前的因子分别为
$$
    Z^2\asymp_{\log}\frac{A K J_1}{Q N^2}
         \asymp_{\log}\frac{G R}F\frac{J_1}{J_*}\frac1{D'},\qquad
                 \frac{D\sqrt Q}{B_0}\asymp\frac{DP}{G R}.
$$
这里 $J_*,K_*\lesssim Q$，$f<\sigma,\ h<\sigma$。谱高及分离权的损失照 350 取在各固定余量之内。按 $R U P^2$ 个位置及 $\sqrt{J_*}H$ 的两列范数合计，除以 (5) 的目标所得基本量为
$$
   \frac{R U P^2 (D P/(G R))\sqrt{G R S_1}\,H}{D^2 P^3/G}
           =\frac{H U^{3/2}\sqrt{F P}}D (G R/F)^{1/2}
           \asymp_{\log} A^E (G R/F)^{1/2} .                        \tag{7}
$$
这支付小 $G$ 的 Bessel 损失 $(F/(GR))^\theta$。同样 $\sqrt{J_1}$ 支付 $(J_*/J_1)^\theta$。

若 $p=p'$，则 $k=p(u h_1-u'h_2)$。每个非零差有 $O(1+H/U)\ll H/U$ 种频率对，因为 $(u,u')=1,\ \alpha<f<h$。长度 $K$ 上的列二范数至多 $\lesssim H^{3/2}/\sqrt{D'}$。用 277 的二阶估计，固定指标付 $A^\theta$，位置数多出比例 $G/P$，得到 (2)。$Q$ 可含 $p^2$。

以下 $p\ne p'$。$s_1,t$ 平方自由、两两互素且与 $A$ 互素。因为 $H\ll P A^{-c_1}$，每个 $k$ 表示唯一，分块二范数 $\lesssim H(H^{-1}+1/D')^{1/2}$。乘 $(D')^\theta$ 至多 $\lesssim H$，由 (1)。按 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 的层外展开，写固定指标为 $A/v$，差值列为 $b_{v m}$，其中 $v\mid A,\ \mu(v)\ne0$。连续及全纯谱的固定指标只费除数界，普通谱大筛得到相对指数 $E$。Maaß 尖点谱上直接用 $A^\theta$ 和两列普通大筛得到 I。

要用 II 或 III，先对加性列 $a_j=F_1(j/J_1)\mathrm e_{B_0}(\pm j b_0)$ 用 [380 式 (1)](380-two-fourth-moments-at-multiples-of-the-original-level.md)。取 $Q_0=p p'$，有 $(Q_0,B_0)=1$，$J_*\asymp B_0\sqrt{Q_0}$。$B_0\lesssim A^{f+\tau}$ 且 $J_*^2/Q\lesssim A^{2f}$，故逐层
$$
          \langle\mathscr A_\pi(a;J_1)^4\rangle_Q^{1/4}
                              \lesssim A^{J_c}.                     \tag{8}
$$
由 350 第 4 节的固定指标二阶矩 $\lesssim1+\sqrt A/Q$，再用 $|\lambda_\pi(A/v)|\lesssim A^\theta$，其四阶矩开四次方至多 $\lesssim A^{\theta/2+(.25-\beta)_+/2}$。在同一旧空间中对两个尖点先用 Cauchy，再按 $4,4,2$ 取 Hölder，最后一列用二阶大筛。这就给出 II。

## 5. 有符号变换

证明 III。$\tau=0$ 时先固定 $a=a'$，最后乘回 (7) 已计的 $O(R)$ 个选择。$\tau=\alpha$ 时把 $u,u'$ 附在相反的两侧，给定 $s_1,t$ 后只有除数个分解，每个 $p\ne p'$ 下 $g\mid p-p'$。故这两种情形都可用 $S_1^{-2}\sum_{s_1,t}$ 的归一化，允许除数个重数。第一列的帽和相位可以随位置改变，(8) 是逐层的。第二列对变换中要一起求和的层共用，约数及互素限制见下文。

令 $R_1=S_1/H$，指数为 $r$。先在固定指标上用二阶矩，按 350 式 (5)，相对费用为
$$
  \lesssim A^B (D')^\theta
       \left(\frac1{S_1^2}\sum_{\rm 位置}
         \left\langle\mathscr A_\pi(a;J_1)^2
                   \mathscr A_\pi((b_{v m})_m;H^2)^2\right\rangle_Q
       \right)^{1/2}.                                                \tag{9}
$$
这里第一列的 $a$ 指序列，$b_k$ 是 $h_1t-h_2s_1=k$ 的光滑系数。按固定位置的小 $k$ 块处理时保留 $(D')^\theta$。

**大 Hecke 除数。** 当 $v>H/U$，固定 $h_1$ 后 $h_2$ 落在长度 $O(H/D')$ 内的模 $v$ 指定类。由唯一性，
$$
     H^{-2}\sum_m |b_{v m}|^2\lesssim H^{-1}+(v D')^{-1},
        \qquad D'\lesssim S_1 H/v\lesssim S_1 U .
$$
按 348 式 (6) 的乘积界，(9) 除去 $A^B$ 后的平方至多
$$
    \lesssim (D')^{2\theta}
      (1+F H/(v D'))(H^{-1}+(v D')^{-1})
       \lesssim (S_1 U)^{2\theta}/H + F U^2/H .
$$
这给 (3) 最后一行。此处在 $H/U$ 分开，以后即使逆元模数缩小一枚辅助素数，变换所需的 $vR_1$ 仍不超过新模数的尺度。

**其余 $v$。** 取 $v\le H/U$，恢复所有 $|k|$ 块的同一有符号核。在 Maaß 谱上先加回两轴中 $k\ne0$ 的部分，再处理加回所需的减项。按 [353 式 (7)–(8)](353-the-six-prime-range-after-the-signed-transform.md)，轴按 $D'$ 分块后的相对指数至多 $B+J_c+(\beta-2h)/4$，由 III 足够。确实以 $h_1=0$ 为例，$k=-h_2 s_1$。对旧缩放 $D$（仅在本段表示缩放）和 $d=(D,s_1)$，只须取 $vD/d\mid h_2$，本原平滑列的长度是 $H d/(D v D')$。按该文的 Hecke 反演、无扭转第四矩与 $4\theta<1$，待合计的第四矩 $\lesssim S_1/(H v D')^2$。另一条轴互换两列即可。

添轴后的主和按 [351 式 (11)–(13)](351-keeping-both-signs-through-the-cusp-transform.md) 在谱变换内处理。因 $Z^2$ 在 $k$ 上是 $|k|/(H S_1)$ 乘 $\asymp_{\log}(GR/F)(J_1/J_*)$ 的参数，变换后的例外谱损失已在 (7) 的 $G,J_1$ 因子内支付。此处 (9) 不再带 $(D')^\theta$。在其余两个频率上记
$$
    |\ell|\lesssim R_1,\quad d_1=(\ell,s_1),\quad
    M_*=S_1 R_1 v,\quad |m|\asymp T,\quad \gamma=d_1 T/M_*\lesssim1 .
$$
有符号变换给出的相位与提出的系数上界为
$$
        \mathrm e_{s_1/d_1}\!\left(\pm m
                    \overline{d_1 v(\ell/d_1)}\right),\qquad
         \lesssim\frac{\sqrt{S_1 d_1}}{M_*}\gamma^{-\theta}.          \tag{10}
$$
$\ell=0$ 时按模 1 取相位 1。两列中全部光滑依赖按 351 分离。在每个模式上允许有依赖谱和位置的有界外标量，(10) 的内权在固定 $d_1,v$ 后对 $s_1,t$ 共用。层外指标只含 $A$ 的除数，特别是 $v$ 平方自由且 $(v,s_1 t)=1$。

## 6. 对偶长短块

$\ell=0$ 时用 353 第 4 节 $\ell=0$ 的计算，将该文的共因子取 1，$J_*/S_1\le F$。于是除去 $A^B$ 的平方费用 $\lesssim 1/(R_1 v)+F/S_1$，$B<0$ 足够。

$\ell\ne0$ 时 $d_1=1$ 或 $u'$，因 $R_1\ll P A^{-c_2}$，这里 $h>\tau$。记 $S'=S_1/d_1,\ R'=R_1/d_1$。$\beta<2h$ 给 $(R')^2\lesssim S'$。固定 $d_1$ 后的相位列记 $c_m$，包括对 $|\ell/d_1|\lesssim R'$ 的内和及光滑帽，不含 (10) 的系数。完整周期给 $\sum_m|c_m|^2\lesssim(T+S')R'$，因为 $\ell/d_1$ 在单位类上取逆后重数有界。

若 $T\le S'$，按 348 式 (6) 及 (10)，除去 $A^B$ 的平方费用按位置至多
$$
       \lesssim\frac{1+F T/S_1}{d_1 R_1 v^2}
                      \left(\frac{M_*}{d_1 T}\right)^{2\theta}.
$$
分子第一项取 $T\gtrsim1$，第二项取 $T\le S_1/d_1$，得到 $B+\max(\theta\beta,f/2)-(1/2-\theta)r$。在这里逐位置处理时，每个位置只有除数个 $d_1$。

若 $T\ge S'$，取 $d_1\asymp D_1$。由 (8) 和两次 Cauchy，余下 (9) 的相对费用至多
$$
  \lesssim A^{B+J_c}\frac{\gamma^{1/2-\theta}}{\sqrt{D_1 v}}
   \left(\frac1{S_1^2}\sum_{\rm 位置}
      \langle\mathscr A_\pi(c;T R')^4\rangle_Q\right)^{1/4}.
$$
可按公共的倍区间尺度取 $\gamma$，因 $S_1 d_1 T R'/M_*^2=\gamma/(d_1 v)$。由 $d_1\le 2U,\ v\le H/U$，有 $vR_1\lesssim S'$。当 $7(\sigma-h)>\sigma$ 时，
$$
       7\log_A R'-\log_A S'
        =7(\beta-h)-\beta-6\log_A d_1
                         \ge 7(\sigma-h)-\sigma+o(1)>0 .
$$
因此能对整个位置和用 380 式 (4)，给出 $B+J_c+(r-6\beta/17)_+/2$。另一种做法是直接按 353 式 (13) 逐层取第四矩 $\lesssim 1+S'R'/T+T^2/Q$。此时 $S'R'/T=1/(\gamma d_1 v)$，最后一项的四次方根乘前因子至多 $\lesssim\sqrt{R_1}/d_1$，总指数至多 $B+J_c+r/2$。两者即为 III 的 $K_c$。

各固定幂余量容许在选定原始方差的对数精度后取任意小的幂损失。合计 $G,J_1$ 及其余各块，先还原 (5)，再恢复第一次平方中的中心和外权，得到 (4)。全程按单个 $A$ 估计。
