# 左侧自由整数与两边各一列平方自由因子

## 1. 要估计的和

希望在 [004 式 (6)](moments/004-the-long-integer-factor.md) 中将右边的 $e$ 放入内和，并且使用左自由列给出的实际补全长度。先在一个一般范围做。固定充分大的正整数 $A$，$L=\log(2A)$，令 $u,d,i,c$ 的尺度分别为 $U,D,I,C$，均在固定的二进区间内，允许 $U=1$ 或 $I=1$。$y$ 为自由正整数，光滑权 $W(y/Y)$ 支于正紧区间，各固定阶导数至多固定对数幂。权 $\lambda_{u,i},\gamma_{d,c}$ 有固定次除数幂、对数幂包络。要求 $u,i$ 平方自由，$(ui,A)=1,\ (c,A)=1$。定义
$$
 \begin{gathered}
 D U Y\asymp_{\log} A,\quad T=U I,\quad H=L^{C_0} C I/Y,\quad
           R=T/H,\qquad \xi=\frac{C I}{D U},\\
       q=\log_A(CI),\quad w=\log_A Y,\quad
      \beta=\log_A T,\quad h=q-w,\quad \theta=7/64 .
 \end{gathered}
$$
$C_0$ 足够大。允许代表指数有一致 $o(1)$ 的变化，所有严格不等式有固定余量，$\lesssim$ 吸收任意小的预定幂。假设
$$
 \begin{gathered}
     .529\le q\le .5625,\quad .10\le h<\beta\le.30,\quad q+w<1,\\
     E=\tfrac12(3\beta+h-1),\qquad
     B=E+(.25-\beta)_+,\qquad
     \boxed{\displaystyle B+\tfrac12(\beta+2w-1)_+<0 .}             \tag{1}
 \end{gathered}
$$
在下列书面输入下，对每个固定 $J>0$ 有
$$
 \boxed{\displaystyle
 \sum_{u,i,d,c,y}\lambda_{u,i}\gamma_{d,c} W(y/Y)
   \left(\mathbf1_{ci\mid A-duy}
            -\frac{\mathbf1_{(duy,ci)=1}}{\varphi(ci)}\right)
                       \ll_J A L^{-J}.}                              \tag{2}
$$
$ci$ 不必平方自由，$d,c$ 的权在第一次平方后消去。本篇在内列上允许合数，不要求 $i<u$。决定 (1) 最后一项的是 $\xi R=A^{\beta+2w-1+o(1)}$。

## 2. 一次平方和两侧的公因子

$(du,ci)>1$ 时括号为零。其余在 $y$ 上 Poisson，零频是 $Y\int W/(ci)$。单位中心以逐除数容斥得到同一主项，总误差 $\lesssim D U$。以任意多次分部积分截至 $0<|h_1|\le H$。提出 $Y/(CI)$，在 $c/C$ 和 $i/I$ 上用矩形 Fourier 分离。帽按 $h_1/H$ 在包含零的实轴上分离，系数与导数的费用为固定对数幂。各模式的衰减可付任意阶，截断和低谱高选取同 [350 第 3 节](350-two-fourth-moments-for-the-six-prime-range.md)。

对内列先要求 $(u,i)=1$，对出现的素数独立均匀二染色，仅选 $u$ 的素因子全为第一色、$i$ 的素因子全为第二色。将权乘 $2^{\omega(ui)}$ 后对染色取期望，恢复原和。该倍数属除数包络。以下固定染色，有 $(u_1u_2,i_1i_2)=1$，交叉的公因子也已排除。对 $c,d$ 作 Cauchy 后用光滑非负大权放宽，删去 $(c,A)=1$。按 004 式 (6) 同一归一化，只须以下平方和相对 $\mathcal D=D C T^2$ 有固定幂节省
$$
 \sum_{d,c} W_1(d/D) W_2(c/C)
   \left|\sum_{\substack{u,i\\(du,ci)=1}}\lambda'_{u,i}
     \sum_{h_1\ne0}\psi(h_1/H)
                 \mathrm e_{ci}(A h_1\overline{d u})\right|^2 .      \tag{3}
$$
这里 $|\lambda'_{u,i}|\lesssim1$，$W_1,W_2$ 固定。展开后记
$$
 \begin{gathered}
  g=(u_1,u_2),\quad a=(i_1,i_2),\quad m=ag,\quad
  u_j=g u'_j,\quad i_j=a i'_j,\quad
  s=u'_1 i'_1,\quad t=u'_2 i'_2,\quad S=T/m,\\
  Z=[u_1,u_2],\quad V=[i_1,i_2],\quad Q=Z V=m s t,\qquad
                k=h_1 t-h_2 s .
 \end{gathered}
$$
$m,s,t$ 两两互素且平方自由，$(Q,A)=1$。原两份单位条件恰为 $(d Z,c V)=1$。合相位后得到
$$
            \mathrm e_{c V}\big(A k\overline{d Z}\big) .           \tag{4}
$$
确实 $V/i_1=i'_2,\ Z/u_1=u'_2$，另一份同理。共用的 $u$ 因子在逆元中也只留一次。

按 $g,a$ 的大小分块，以下用同一记号表示对应尺度。位置数 $\lesssim T^2/m$，因为给定 $g$ 的两份 $u$ 至多 $O((U/g)^2)$ 对，再计区间上 $O(g)$ 个选择，$a$ 同理。$k=0$ 每个位置只有 $O(H/S)$ 对非零频率，相对费用 $\lesssim H/T$。$k\ne0$ 在 $d$ 上补全得到
$$
 \frac D{c V}\sum_{j\in\mathbb Z}\widehat W_1(jD/(cV))
                    S(A k\overline Z,j;c V),\qquad(c,Z)=1 ,          \tag{5}
$$
这里 $S(\cdot,\cdot;\cdot)$ 表示 Kloosterman 和。$j=0$ 利用
$$
  \sum_{c\asymp C}\frac{(Ak,cV)}{cV}
      \lesssim\frac{(k,V)}{V},\qquad
     (k,V)\le a(h_1,i'_1)(h_2,i'_2).
$$
前者用 $\sum_{c\asymp C}(Ak,c)/c\lesssim1$，后者用 $(s,t)=1$。固定 $i'_j$ 后非零 $h_j$ 上的最大公因子之和 $\lesssim H$。故相对费用
$$
            \lesssim\frac{H^2 a^2}{m C I^2}\lesssim\frac{H^2}{CI}.
$$
(1) 蕴含 $h<1/4$，因此 $2h<q$。即使 $C<H^2$ 也够用。

## 3. 补全后的两个长度

对 $j k\ne0$ 写
$$
 \begin{gathered}
       |j|\asymp J_1\lesssim J_*=C V/D\asymp g S\xi,\qquad
       |k|\asymp K\ll K_*=S H,\qquad D'=K_*/K,\\
       Q\asymp m S^2,\quad
            J_*/Q\asymp \xi/(a S),\quad K_*/Q\asymp H/T .
 \end{gathered}                                                       \tag{6}
$$
固定支撑倍数省略。两个长度都不超过层。由 $D U Y\asymp_{\log} A$，
$$
    \frac{A K J_1}{Z(C V)^2}
         \asymp_{\log}\frac{K}{K_*}\frac{J_1}{J_*},\qquad
    \frac{(T^2/m)D\sqrt Z\,\sqrt{J_*} H}{D C T^2}
         \asymp_{\log}\frac{T H}{m^{3/2}\sqrt{D C}}
         = A^{E+o(1)}m^{-3/2}.                                      \tag{7}
$$
第一式是 Bessel 参数平方，第二式为两列范数分别取 $\sqrt{J_*},H$ 时的基准。固定位置即可使用 [350 第 3–4 节](350-two-fourth-moments-for-the-six-prime-range.md) 的两尖点展开，模数为 $V$ 的倍数且与 $Z$ 互素。$V,Z$ 是 $Q$ 的互素正合因子。在谱侧两尖点及下文的变换均保持每个本原来源的旧空间。小 $J_1$ 的例外谱损失由 $(J_1/J_*)^{1/2-\theta}$ 支付。

先记原差值列 $b_k$，包括两频率的光滑权，两频率都非零。不论 $H$ 和 $S$ 的大小，都有
$$
        (D')^{2\theta}\sum_{|k|\asymp K}|b_k|^2
                                    \lesssim m H^2.                 \tag{8}
$$
当 $H\le S$ 时，每个 $k$ 的重数有界，固定 $h_1$ 后至多 $O(1+H/D')$ 个 $h_2$。由 $2\theta(h+\beta)<h$，$D'\ll S H$，即得 (8)。当 $H>S$ 时，每个差值的重数 $O(H/S)$，故平方和 $\lesssim K(H/S)^2\lesssim H^2(H/S)/D'$，而 $H/S=m/R\le m$。

在固定指标 $A$ 上按 [287 式 (4)](287-the-spectral-bound-for-the-balanced-difference.md) 作层外展开，固定 $v\mid A$，得到指标 $A/v$ 和第二列 $b_{v n}$，不要求 $v$ 小。连续和全纯谱用 (8) 和两次普通谱大筛，相对费用 $\lesssim A^E/m$。Maaß 尖点谱以 [350 式 (5)](350-two-fourth-moments-for-the-six-prime-range.md) 的方法提出固定指标，费用
$$
          (1+\sqrt A/Q)^{1/2}\lesssim\sqrt m\, A^{(.25-\beta)_+} .
$$
于是 (7) 变为 $A^B/m$。以下只须在每个位置估计余下两列的乘积在旧空间上的加权二范数。第一列除以 $\sqrt{J_1}$，第二列除以 $H$。按 [348 式 (6)](348-fourth-moment-of-the-periodic-column.md)，第二列归一化后若为长度 $M$ 的序列 $b'$，该二范数的平方
$$
                  \lesssim (1+J_* M/Q)\|b'\|_2^2 .                  \tag{9}
$$
在频率分块处对 $b'$ 的系数还须计入 $(D')^\theta$，合并变换后改用核的实际衰减。各项外部分离系数和谱权按绝对值处理。

## 4. 不截断 Hecke 除数的有符号变换

恢复 $k$ 的两种符号和原光滑实轴帽，先添回两轴 $h_1 h_2=0,\ k\ne0$。以 $k=-h_2s$ 为例，$v\mid h_2$，每块至多 $O(H/(vD'))$ 项。用 (9)，$M\asymp S H/(v D')$，扣除轴的平方费用至多
$$
       \lesssim \frac{(D')^{2\theta}}{H v D'}
                    \left(1+\frac{\xi H}{a v D'}\right)\lesssim1 .
$$
另一条轴同理。$v>H$ 时两轴为空。

对添轴后的 $k=v n\ne0$ 使用 [351 式 (11)–(13)](351-keeping-both-signs-through-the-cusp-transform.md)。先固定 (5) 的谱积分中 $c/C$ 这个实变量，Bessel 参数中的
$\Lambda\asymp_{\log}J_1/J_*$，$Y$ 在 351 的位置取 $S H/v$。原来 $k$ 上的权只有两频率实轴帽及该核，故可以合回。若 $j$ 的符号相反，用 351 的共同奇偶性。高谱尾可在此前按 (8) 分块截掉。

为核对共有因子，频率直线上的 Poisson 先给出相位
$\mathrm e_s(\ell v\bar t n)$，$|\ell|\lesssim R_a:=S/H=R/m$。置
$$
      d_1=(\ell,s),\quad p=s/d_1,\quad W_*=Q/p=m d_1 t,\quad
          M_*=S R v,\quad \gamma=d_1 M/M_*\lesssim1 .
$$
$p$ 是正合因子，因为 $s,t,m$ 两两互素且平方自由。约分后变换的逆元相位为
$$
     \mathrm e_{s/d_1}\big(\pm n'\overline{m d_1 v(\ell/d_1)}\big),
                    \qquad |n'|\asymp M\lesssim M_*/d_1 .            \tag{10}
$$
$\ell=0$ 时 $d_1=s$ 且相位为 1。确实 351 式 (2) 的导子 $pQ\asymp m S^3/d_1$，乘 $v/(S H)$ 得 $M_*/d_1$。原列除以 $H$ 后，Poisson 的系数为 $1/s$，再乘 $(S H/v)/\sqrt{pQ}$。所以每个 $\ell$ 的系数满足
$$
       \lesssim\frac{\sqrt{m S d_1}}{M_*}\gamma^{-\theta},          \tag{11}
$$
小 $\Lambda$ 的费用已由 (7) 支付。谱参数与光滑依赖按 351 在两条变换后的坐标上分离，$\ell$ 上剩余任意有界系数。$v$ 很大时 $M_*$ 可以相应很大，(9) 保留这个长度，不预设 $M\le Q$。

## 5. 完整周期和逐项界取小

先取 $\ell=0$，此时 $d_1=s$，$M\asymp \gamma R v$。由 (9) 和 (11)，变换后乘积二范数的平方至多
$$
       \lesssim \gamma^{1-2\theta}
              \left(\frac m{R v}+\frac{g\xi\gamma}S\right)
                   \lesssim m .                                    \tag{12}
$$
这也处理了 $R_a$ 比 1 小固定幂时的整个变换。

再取 $\ell\ne0$，固定 $d_1\mid s$。在模 $s/d_1$ 的单位类上，$\ell/d_1$ 的逆元只有除数级重数，因为 $|\ell/d_1|\lesssim R_a/d_1\le S/d_1$，$(m d_1 v,s/d_1)=1$。于是对 (10) 先求 $\ell$ 的和后，在 $|n'|\asymp M$ 上的平方和，不含 (11)，至多
$$
    \lesssim\frac{R_a}{d_1}
              \left(M+\min\left\{\frac S{d_1},
                                        \frac{M R_a}{d_1}\right\}\right).
$$
首个选择来自补至完整周期，第二个来自逐项上界，权以共同 Fourier 模式分离。代入 (9)、(11) 后所需的平方界为
$$
   \lesssim
    \frac{\gamma^{-2\theta}}{S R v^2}
      \left(1+\frac{\xi R v\gamma}{a d_1}\right)
      \left(M+\min\left\{\frac S{d_1},\frac{M R_a}{d_1}\right\}\right).
                                                                    \tag{13}
$$
括号中的 $M$ 给出
$$
     \frac{\gamma^{1-2\theta}}{d_1 v}
                 \left(1+\frac{\xi R v\gamma}{a d_1}\right)
                                   \lesssim 1+\xi R .
$$
取小项与 $\xi R v\gamma/(a d_1)$ 相乘时直接用 $S/d_1$，得 $\lesssim \xi/(a d_1^2 v)$。取小项与 1 相乘时，代入 $M=\gamma S R v/d_1$，用 $\min(1,z)\le z^{2\theta}$，
$$
    \frac{\gamma^{-2\theta}}{d_1 R v^2}
                \min\left(1,\frac{\gamma R v R_a}{d_1}\right)
       \lesssim\frac{R^{4\theta-1}}{v^{2-2\theta}d_1^{1+2\theta}}
       \lesssim1 .
$$
这里 $R_a\le R,\ R>1,\ 4\theta<1$。以上只需 $v\ge1$，所以不必在 $v R$ 超过变换模数时再截一次。合计 $d_1\mid s$，由 (12)–(13) 得到 Maaß 尖点谱相对 (3) 目标的费用
$$
           \lesssim \frac{A^B}m\sqrt{m+1+\xi R}
              \lesssim A^{B+(\beta+2w-1)_+/2}.
$$
(1) 给固定幂节省。按每个整格的固定余量选小幂损失，合回频率、谱积分的模式和公因子分块，再由 (3) 开平方并恢复零频，得到 (2)。该书面估计没有在平移量 $A$ 上求平均。
