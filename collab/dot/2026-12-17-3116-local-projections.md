# 真实局部投影与宽偏移勘误

承接 [15:34 的全偏移估计](./2026-12-17-3116-all-offsets.md) 与 [16:04 的真实中心交接](./2026-12-17-3116-primitive-centers.md)。所有下列范围均保原权，仍未闭合冻结引理。

- **先列勘误。** [15:34 全偏移稿](./2026-12-17-3116-all-offsets.md)、[16:04 的 A^.274 稿](./2026-12-17-3116-primitive-centers.md)及本批 A^.326 初稿的宽带中间范数各漏计一个 \(V\)。按修正式重新核账，最终指数与范围不变。此文件首节给出修正与后续使用范围。
- **真二素 31.16。** 这是另一精确 \(\delta\) 展开：对未除 \(g\) 的原行列式及独立长素数 \(p\asymp A^{.326}\) 作检测。真实低导子乘全列的配对已付；剩下的高带写成同一余类中的 \(h\leftrightarrow h+Ag\) 调制，保留外 \(b\) 相位。主项仍未估完，不叠加此前的分母展开。
- **第一盒真 \(XYu\)。** 原中心锁中非单位长频及低频已付；其余单位长频可在每个 \((c,j)\) 按整个局部差值类选取稀疏部分。差值非单位的并集也有界。密集单位类共同相加仍未估。
- **真三素 XY。** 在另一个原线性和先保真实 \(m=ZW\) 权，\(e\) 条件可约分成短 Farey 投影，无需额外损 \(E\)；同位置与同右素数部分已付，另以真模 t 进程和裸 Gram 的六矩支付带真实左权的短分母 \(d\le A^{.0015}\)；原顶带的不同右素数相关仍开。此处不移用已有 XW 时间矩。

- **同行分工。** 已阅对端 `0bd341dc` 的 #478 原保留右列中间带扩展：全纯谱明确含权二，小参数不换层；更长真单位带仍由对端估。本分支的 Farey 短分母和第一盒局部类均不移用该结论。

---

# 31.16 真二素：实偏移未移位平方中一个 V 因子的勘误

更正《在全部精确分母与实偏移上保留短的互补导子乘积》（全偏移稿）§3 (6) 第一界和 §5 (10) 的对应项，并列出两份预置独立素数的同一计算。仅中间界更正，下列三份的已报最终区间、指数余量和仍待估的有符号核均不变。

1. 全偏移稿 §3 对非主本原导子 \(k_0k\)、\(k\asymp K\)，m 列取 \(\sqrt{k_0 K(1+|\zeta|)}\) 后，在 (4) 的光滑实平均下，s 单列的**整个**大筛容量 \(k_0 K^2+S/V\) 要乘 V。因此非主的计算是
\[
 \frac{E}{C^2K}\frac{N^2}{g}\ k_0 K V\ (k_0 K^2+S/V)S
   =\frac{E k_0}g(1+V k_0 K^2/S).
\]
主特征仍按完整实帽的零积分及 Euler 格比较得 \(\lesssim(E/g)V\)。合计后 (6) 的第一上界应为
\(\boxed{V+VgK^2/S}\)，不是 \(V+gK^2/S\)；第二、三界和 (7)–(9) 不变。

2. 全偏移稿 §5 (10) 的第一项改为 \(\max(\theta,f+2\xi-\sigma+\theta)\)。在 \(\xi\le.220\) 与第二上界取小，第二界增长项 \(\xi-a_0-\Delta<0\)。用
\[
 \min(\theta,h-\xi-2\Delta-\theta)\le h/2,\qquad
 \min(f+2\xi-\sigma+\theta,h-\xi-2\Delta-\theta)
       \le (2h+f-\sigma-\theta-4\Delta)/3
       \le .018092
\]
（允许原小幂伸缩），故原 \(\mu\le.085069\) 仍成立。该段移位异项仅用此上界，同项只用第二界。中段 \(.220<\xi\le.273\) 只用第三界；低低扣项的增长支只用第三界与另一端 \(\mu\le.085069\)，下降支及余下两端均大于 .273 的所有配对只用第三界。因此全偏移稿 (1)–(2) 与 \(O(A^{-.002})\) 不变。

3. 在 \(p\asymp A^{.274}\) 的《在精确 δ 中预置一个独立真素数因子》§2，小 x 的第一界同改为 \(V+VgK^2/S\)，交点一项改为
\[
                 \{f-\sigma+4(c+\rho+\theta-1)-\theta\}/3 .
\]
因 \(\rho+\theta\le.610\) 且 \(\theta\ge0\)，原上限 .198734 仍可用。其余两项不变，故小 x 仍有 \(-.006438\)。在未除 g、\(p\asymp A^{.326}\) 的替代展开中，(5) 第一界取 \(V+VK^2/S\)，交点为 \((-\sigma+2 f+4 b_0-\theta)/3\)；同理由 \(\rho+\theta\le.661\) 得至多 .216912，小 x 仍有 \(-.004\)。两份大 x 以及 \(Q_0=A^{.664}\) 的纯窄带均用 \(V=1\)，无需更改。

---

# 31.16 真二素：未除 g 的精确分母与长素数上的联动平移

沿《保留真 Y 的精确分母式，零轴与双非零斜率》（D）§1 逐类正方差起点；与《在精确 δ 中预置一个独立真素数因子》（小素数稿，\(p\asymp A^{.274}\)）为替代展开。仍有 \(F A^{-\kappa}\le g\ll F,\ u>d,\ u\equiv d(g)\)，\(u,d\sim N,\ s,t\sim S\) 为不整除 A 的真素数，\(P=N/F,\ R=A/P,\ C=NS,\ H=C^2/(A F),\ \nu=\log_A N,\ \sigma=\log_A S,\ f=\log_A F,\ c=\nu+\sigma\)。这里 \(j_0\in(.166050,.172850)\)，\(\nu,\pi,\eta\) 分别在 \(.275288,.499582,.061696\) 的 \(\pm.000010\)，\(\sigma=\pi-j_0,\ f=\nu-j_0-\eta\)。每 g 的基准是 A。下文 \(\lesssim\) 吸收任意预定小幂、固定次对数和 \(A^{O(\epsilon+\kappa)}\)，先固定所有截尾及阶数，再取 \(\epsilon\) 和更小的 \(\kappa\)，使下列端点的小幂总损失低于 .0002。

**结论。** 只需处理 \(q=p b\) 且 \(p\asymp A^{.326}\) 为独立真素数，\(A^{.662}<Q\ll g A^{.665},\ q\asymp Q,\ p\nmid b\)，在模 b 条件均值外的两列同一加性平移。此时 \(p>NF\) 一致分开。给出该平移的精确式 (8) 和目标 (9)；**未证明**整个平移有幂省。

## 1. 先去冗余同余，后作独立素数检测

由 D (2)，行列式等号和 \(u\equiv d(g),\ (d,g)=1\) 已蕴含 \(Y\equiv Y'(g)\)。因此只在保留精确等号时，可先删除这后一条冗余同余，再改用
\[
 b_*=dY-uY'-Ag,\quad G=Ag,\quad Q_0=g A^{.665},\quad U=A^{.326}.
\]
原来的 \(w_1((Y-Y')/(g M))\)、两个物理截帽构成的 \(W_g\)，和 \(w_2((u-d)/(gP))\) 不变。这里 \(Y,Y'\) 是 D 的两个整变量；u,d 两真素数仍按原同类相配。在 \([U,2U]\) 取不整除 A 的真素数集 \(\mathcal P\)，其大小 \(\gtrsim U\)。因
\[
 \nu+f\le.322860 <.326<.326722\le\sigma,
\]
p 不整除 \(g u d s t A\)；此为真素数原倍段，非频率截尾所得。固定倍数仅改 \(o(1)\)。

逐个 \(p\in\mathcal P\) 用小素数稿 (1)–(3)，把该处 \(b_*,Q_0,A\) 在精确符号中换为本稿 \(b_*,Q_0,G\)。即 \(T_p=Q_0/p,\ c_p=T_p/\sum_{r\ge1}w(r/T_p)\)，
\[
 \mathbf1_{b_*=0}=\frac{c_p}{T_p}
       \sum_{r>0:\,p r\mid b_*}\{w(r/T_p)-w(|b_*|/(r Q_0))\}
 =\frac{c_p}{G}\sum_{q}\sum_{a(q)}^* e_q(a b_*)
       \int e(v b_*/G)\Omega_{p,q}(v)\,dv.                           \tag{1}
\]
其中 \(\tau=pG/Q_0^2,\ x=q/Q_0\) 若 \(p\mid q\)，\(x=p q/Q_0\) 若 \(p\nmid q\)。二者的区别源于约分前 \(p r=j q\)，第一支 \(r=j q/p\)，第二支 \(j=p j_1,\ r=j_1q\)，各个允许的 j 全计。记 \(B_*\lesssim A^{O(\kappa)}\) 为 \(|b_*|/G\) 的上界，可取 \(\ge1\)。仍有
\[
 \Omega_{p,q}(v)=\int\Phi(y/B_*)\tau H_*(x,\tau y)e(-v y)\,dy,\quad
 H_*(x,y)=\sum_{j\ge1}\frac{w(xj)-w(|y|/(xj))}{xj}.
\]
当 \(x\le2B_*\tau\) 时（小 x），\(|\Omega_{p,q}|\lesssim_D(1+|v|x/\tau)^{-D}\)；当 \(x>2B_*\tau\) 时（大 x），第二支精确为空，
\[
      \Omega_{p,q}(v)=\frac{\tau}{x}\sum_{j\ge1}
                    \frac{w(xj)}j\ \widehat{\Phi(\cdot/B_*)}(v).      \tag{2}
\]
导数论证同大参数稿 §1，\(\tau/x<1\) 时的额外 \((1+2 B_*)^D\) 计在小幂。取上述 p 的概率平均，不以 p 整除有概率 \(1/p\) 代替恒等式。

和 D 不同，(1) 已不用模 g 的 Y 同余检测或 a 的提升。以 \(e_s(b_1Y)\) 和 \(e_t(-b_2Y')\) 作两中心的非零频展开后，Poisson 给出
\[
 \begin{aligned}
 n&\equiv a d s+b_1 q\bmod qs,\quad 0<b_1<s,\\
 n'&\equiv a u t+b_2 q\bmod qt,\quad 0<b_2<t,\\
 \mathcal W&=\alpha_u\bar\alpha_d\beta_s\bar\beta_t
     \frac{S^2}{s t}w_2\!\left(\frac{u-d}{gP}\right)
     \widehat W_g\!\left(-\frac{nR}{q s}-\frac{v dR}{G},
                            \frac{n'R}{q t}+\frac{v uR}{G}\right).
 \end{aligned}                                                       \tag{3}
\]
原相位为 \(e_q(-G a)e(-v)\)，相对 A 的前因子为 \(R^2/(G A S^2)=1/(gP^2 S^2)\)。记 \(q\asymp Q,\ 1+|v|\asymp V\)，\(|v|\le A^\epsilon\) 合为窄带 \(V=1\)。则
\[
  |n|,|n'|\lesssim B=\frac{S Q V}{R}=\frac{C Q V}{A F}
                            =\frac gF\frac{C Q V}{Ag}.
\]
具体地帽中心可大 \(F/g\) 倍，故这里的 \(\lesssim\) 确实包含 \(A^{O(\kappa)}\)。这不是把 g 和 F 当成严格相等。

## 2. 零轴、双非零和未移位的正平方

若 \(p\nmid q\)，小 x 时 \(QV\lesssim G/Q_0=A^{.335}\)，大 x 时 \(QV\lesssim Q_0/U=g A^{.339}\)。因此 \(\log_A B\) 分别至多 \(-.103702,-.052160\) 至小幂，均只留 \(n=n'=0\)。第一同余除以 \(b_1\) 的逆取模 s 得 \(s\mid q\)，又 \(q\mid ds\)，所以 \(q=s\) 或 \(q=ds\)。后者超出 Q 上界。第二端同理，故 \(q=s=t\)，此时 \(q\ll A^{.333542}<G/Q_0\) 在小 x。两非零频 \(b_1\equiv-ad(s),\ b_2\equiv-au(t)\) 唯一，帽不依赖 a，单位分子合得 \(c_q(G)=-1\)。积分绝对值 \(\lesssim G/(Q_0 q)\)。合至多 \(\lesssim N^2/g\) 个真同类对和 \(O(S)\) 个 q 后，相对费用
\[
       \lesssim (F/g)^2 G/(Q_0 S^2)\lesssim A^{-.318444}.
\]
此为 \(p\nmid q\) 全部情形，包含预置 p 后的全部约分。

若 \(p\mid q\)，小 x 时 \(Q V\lesssim p G/Q_0\lesssim A^{.661}\)，大 x 时 \(Q V\lesssim Q_0=g A^{.665}\)。相应 \(\log_A B\le.222298,.273840\)，并有 \(\log_A(B/N)\le-.001458\)。任一 n 为零要求 \(q\mid d s\) 或 \(q\mid u t\)，与 p 的真素数门矛盾。若 \(d\mid q\) 或 \(s\mid q\)，则 d 或 s 整除非零 n，也不可能。故 \((ds,q)=1\)，从而 \((n,q)=1\)，另一端同理。两个非零 \(b_i\) 由同余唯一恢复，反向因 \(0<|n|<s,\ 0<|n'|<t\) 也成立。因此原目标等于已付零轴加
\[
 \frac1{gP^2 S^2}\sum_q\int e(-v)
 \left(\frac1{\#\mathcal P}\sum_{p\mid q,\ p\in\mathcal P}c_p\Omega_{p,q}(v)\right)
 \sum_{\substack{u>d,\ u\equiv d(g),\ s,t,\ nn'\ne0\\
       (q,udstnn')=1,\ q\mid n u t-n'ds}}
         \mathcal W\,e_q(-G n\overline{ds})\,dv .                    \tag{4}
\]
不要求 \((g,q)=1\)。括号的真实标量先保留，在正平方中取上界时可按小 x、大 x 分别用 \(\lesssim U^{-1},\ \lesssim G/(Q_0 Q)\)，因为每 q 的 p 计数有界。

记 \(d_0=d\equiv u(g)\)，以 \(a=n\overline{ds}\bmod q\) 的单位群分列；\(k\asymp K\) 是乘 \(e_q(-G a)\) 以前的乘法特征本原导子。先按全偏移稿 §§2–3 分离实帽。同稿宽带的变量换为
\[
 z=\log\frac{|n|G}{q s V d},\qquad T=V F/g;
\]
真实帽中心在 \(|n|\asymp B F/g,\ nv<0\)，用此尺度作紧外帽。因只差 \(A^{O(\kappa)}\)，下文多项式长仍报 B 至小幂。窄带以 \(A^{O(\epsilon+\kappa)} B\) 截 n，留完整实积分为零至任意预定负幂的光滑列。宽带在正平方以共同的非负 \(\zeta\) 包络作实偏移 Plancherel；\(e^{i\zeta z}\) 给整列单位标量乘 \(d^{-i\zeta}s^{-i\zeta}|n|^{i\zeta}\)，故同一乘积多项式长度 X 的本原大筛容量仍为 \(K^2+X/V\)。正负 n 可按全偏移稿要求分开。窄带无 \(\zeta\)。

把 (4) 括号内的标量包络暂列在外，其余作 Cauchy 后，任一列平方的 Parseval 前因子（未合 \(d_0\)）为
\[
             \frac1{gP^2 S^2\varphi(q)}
      =\frac{(F/g)^2 g}{C^2\varphi(q)}
             \lesssim \frac g{C^2 Q}.
\]
这里没有 \(\lambda\) 提升，不能另付或另省 g。写 \(q=k j\)，固定 j 保 \(d,s,n\) 各与 j 互素。d 列的 \(d_0\) 平方合计为乘 \(\psi(d)\) 后对 \(\psi\bmod g\) 作概率平均，因为 d 与 g 互素。未移位平方在固定 K 带的两个上界是
\[
  M(K)\lesssim
   \min\left\{V+\frac{V K^2}S,\ 
              \frac{g K B}C+\frac{g B^2}{K V}\right\}.              \tag{5}
\]
第二界将 n 列共轭后与 d,s 同向，系数平方和与长度均 \(\lesssim C B\)，本原大筛后按 j 的数目 \(\ll Q/K\) 求和，即
\(g(C^2 K)^{-1}(K^2+C B/V) C B\)。第一界对非主 n 列用全偏移稿 §3 的 \(\lesssim\sqrt{K(1+|\zeta|)}\)，d 类平方和 \(\lesssim N^2/g\)，s 单列大筛，得
\(g(C^2K)^{-1}(N^2/g)K V(K^2+S/V)S=1+V K^2/S\)。主特征先回到 (3) 未截单侧的全 n 轴，按 \((n,q)=1\) 容斥和各格 Euler 比较，完整帽积分为零，扣零及变差只费 \(\lesssim1\)；合 d 类、s、q,v 后至多 \(\lesssim V\)。第二界主特征直接同表用大筛。平移乘子模为一仅用于 Cauchy，不把它当作与投影可交换。

## 3. 整带及中心扣项的指数

写 \(\rho=\log_A Q,\ \theta=\log_A V,\ \xi=\log_A K,\ b_0=\log_A B=c+\rho+\theta-1-f\)。由 (5) 的第一界两项分别与第二界下降项取小，增长项另计，平方指数不超过
\[
  \max\left\{b_0+f/2,\ \xi+\rho+\theta-1,\
                       (-\sigma+2f+4 b_0-\theta)/3\right\}.
\]
第一项用了 \(\min(\theta,f+2b_0-\xi-\theta)\le b_0+f/2\)。在小 x 有 \(\rho+\theta\le.661,\ \xi\le\rho\) 至小幂，三项至多 \(.246069,.322,.216912\)，故乘 \(U^{-1}\) 后整带至多 \(\lesssim A^{-.004}\)。

大 x 则 \(V=1\) 至小幂，\(1+f-c\le\rho\le.665+f\) 至小幂。此时将上式第一项改用 0，再计入 \(G/(Q_0 Q)=A^{.335}/Q\) 得
\[
 \max\left\{.335-\rho,\ \xi-.665,\
                  .335+(4\nu+3\sigma-2f-4+\rho)/3\right\}.          \tag{6}
\]
第一、三项至多 \(-.103702,-.091908\)。所有数字在 \(\nu,\pi,\eta,j_0\) 的十六个端点计算。于是 \(Q\le A^{.662}\) 给整带 \(\lesssim A^{-.003}\)；全带的任一列平方至多 \(\lesssim A^{.047562}\)。

在余下 \(q=p b,\ A^{.662}<Q\ll Q_0\) 的大 x 段，先按 p 区分同一 q 上的各项。可去 \(p^2\mid q\)：固定 d,u 后 \(n u t-n'ds=q z\ne0\)，因为 \(u\ne d\) 且 \(u>|n'|,\ u\ne s\)。有 \(0<|z|\lesssim C B/Q=H\)，固定 z 后 \(n t\bmod d\) 唯一，\(|n t|\lesssim B S,\ B S/N\gg1\)，故 \(n,t\) 按除数界只有 \(\lesssim B S/N\) 种，\(n',s\) 同样按已知非零乘积读回。每 q 相对费用至多
\[
 \lesssim\frac{1}{gP^2 S^2}\frac{N^2}g
               \frac{H B S}N\frac{G}{Q_0 Q}
      =\frac Fg\frac H{Q_0}.
\]
有 \(O(Q/U)\) 个 \(p^2\mid q\) 记录，合计 \(\lesssim H/U\)。

若 \(p\nmid b\)，对模 q 单位列先作到模 b 的条件均值投影 \(\Pi\)，等价于导子 \(k\mid b\)。由 \(\xi\le\rho-.326\) 和 (6)，投影平方指数至多 \(-.091908\)，故在**相同原带**上先投影再乘 \(e_q(-G a)\)，低×全、全×低、低×低按加、加、减扣除的总费用 \(\lesssim A^{-.022173}\)。各 q 上出现的不同 p 仅按除数级，未改变有符号配对。

## 4. 模 p 平移，保留同一组 r 及行

仅余 \(q=p b,\ p\nmid b,\ A^{.662}<Q\ll Q_0\)。按大参数零四迹稿 §1 的不交真窗分离，先确保 \(u>d\) 和 d,u 的真区间不交（原 \(u-d\asymp gP\gtrsim N A^{-\kappa}\)），再分离 \(w_2,W_g\) 及 (3) 的列内帽，保原窄带实模式。分离后第一列系数为 \(\alpha_1(d)\beta_1(s)b_1^*(n/B)\)，第二列为 \(\alpha_2(u)\beta_2(t)b_2^*(n'/B)\) 的共轭；两列均可不同，固定实模式后共同于 p,b。这里 \(b_i^*\) 是光滑帽，不是 (3) 的有限频率。将原大 x 标量
\[
  \frac{c_p}{\#\mathcal P}\frac{pG}{Q_0 q}
      \left(\sum_{j\ge1}\frac{w(qj/Q_0)}j\right)
             e(-v)\widehat{\Phi(\cdot/B_*)}(v)
\]
及模式外权提出 \(G/(Q_0 Q)\) 和可积包络，余下记作 \(\omega_{p,b}\)，有界至小幂，保留所有 q 门。下式的内和不能先去 \(\omega_{p,b}\) 再声称有符号估计。

固定 \(d_0\bmod g,\ r\bmod b\) 单位及 \(0\le r<b\)。写 \(a=r+b\lambda\bmod p b\)，单位条件是 \(\lambda\in\Lambda=\mathbb F_p\setminus\{-r\bar b\}\)。真实第一列
\[
 d\equiv d_0(g),\quad (d s n,b)=1,\quad 0<|n|\lesssim B,\quad
      n=r d s+b y,\qquad \lambda=y\overline{ds}\pmod p .
\]
所有 \(d,s,n\) 自动为模 p 单位。第二列同理。把 \(\Lambda\) 上的每列减去它的 \(p-1\) 点均值，再往挖去点补零；这正是 \(1-\Pi\)。对 \(\lambda\) 作正号非归一 Fourier 变换，频率 0 为零。对 \(z\bmod b\) 单位、\(x\in\mathbb F_p^\times\)，令
\[
 F_{i,z}(x)=
 \sum_{\substack{s,n:\ 0<|n|\lesssim B,\ (s n,b)=1\\ n\equiv z s(b)}}
      \beta_i(s)b_i^*(n/B)
          \left(e_p(x n\overline{b s})+\frac1{p-1}\right).           \tag{7}
\]
第二端用其自身的 t 窗。第一列的非零频率 h 恰为
\(e_p(-h r\bar b)\sum_{d\equiv d_0(g),(d,b)=1}\alpha_1(d)F_{1,r d}(h\bar d)\)；
加号 \(1/(p-1)\) 来自均值向量在 \(\Lambda\) 上的非零频率和等于 \(-e_p(-h r\bar b)\) 乘均值。

配对时 \(e_{p b}(-G a)=e_{p b}(-G r)e_p(-G\lambda)\)，两频相差 G；外相位合成
\(e_{p b}(-G r)e_p(G r\bar b)=e_b(-G\bar p r)\)。故 (4) 剩余的实际局部和为
\[
 \begin{aligned}
 \Gamma_{p,b}={}&\frac1p\sum_{r(b)}^*e_b(-G\bar p r)
       \sum_{d_0(g)}^* \sum_{\substack{h(p)\\h\ne0,-G}}
     \left(\sum_{\substack{d\equiv d_0(g)\\(d,b)=1}}
                 \alpha_1(d) F_{1,r d}(h\bar d)\right)
     \overline{\left(\sum_{\substack{u\equiv d_0(g)\\(u,b)=1}}
                 \alpha_2(u) F_{2,r u}((h+G)\bar u)\right)} .        \tag{8}
 \end{aligned}
\]
精确联动为 \(z'=z u\bar d\bmod b,\ x'=(d x+G)\bar u\bmod p\)。充分输入是固定以上模式、真窗及 Q,g 后
\[
       \left|\sum_{b,p}\omega_{p,b}\Gamma_{p,b}\right|
           \lesssim A^{-\delta}\frac{Q C B}{F}\frac{Q_0}Q             \tag{9}
\]
对某一固定 \(\delta>0\) 成立，或其原模式加权平均成立。确实 (4) 剩余归一为 \(G/(gP^2 S^2 Q_0 Q)\)，乘 \(Q C B\) 恰是 \(F Q/Q_0\)。此为目标，非已证结论。

固定 z 后，\(B/b\asymp C U/(A F)\) 的指数在 \([-.112742,-.112702]\)，故每个 s 至多一个 n。设 \(J=S B/b\)，则 \(\log_A J\in[.213980,.220840]\) 至小幂，严格小于 \(\log_A p\)。若同一 z 的频率 \(n\overline{b s}\) 重合，则 \(p b\mid n t-n's\)；绝对值 \(\lesssim S B\ll p b\)，故为整数相等。由 \(0<|n|<s,\ 0<|n'|<t\) 和 s,t 真素性只剩同一标签。因此
\[
         \sum_{z(b)}^*\sum_{x(p)}^*|F_{i,z}(x)|^2\lesssim p S B .
\]
此处先在每个 z 用正交；扣均值是到非零频率标签上的常数正交补，不会增大平方和。单 h 时 \(d\mapsto h\bar d\) 在 d 真窗内无重数，但这并非 (9) 对全部 h 的联合估计。事实上逐项分别作两列范数的粗界不使用 \(e_b(-G\bar p r)\) 也不使用 \(h\leftrightarrow h+G\)，不能把稀疏真 d 窗的理想密度作为额外收益。


---

# 第一盒真 XY：同类投影、指定进程平移与中心化低频矩

本稿从 (150′) 的真平方直接开始，不把 (173′)–(199′) 扩大正量后的 n 当成真素数积。这里 $n=XY\asymp N,\ u\sim R,\ c=n u\asymp C=NR$，三枚真素数区间彼此分离，$(c,A)=1$，每个 c 恢复 n、u 至多除数种。$B=Ve,\ F=N/B,\ H=BR^2 N/A,\ L=R/H,\ J=R L$，$g\sim G\lesssim F$ 正，$G$ 大于等于常数。故 $(g,c)=1$。内表实模式在 h 上用共同的整轴光滑帽 $\psi(h/H)$，$h\ne0$；截尾 $|h|\lesssim H$，可在略外加光滑紧帽，误差任意负幂。共同 $\beta_s$ 有界。d 上用同一光滑大帽 $w(d/N)$，外部 c 帽及真实 n,u 筛保留，以下上界也允许每 c 有统一导数界的 d 帽。估计尺度为 $C N R^2$。约定 $\lesssim$ 含任意小幂。

## 1. 真正的等类正量

令
\[
 P_c(y)=\sum_{s\nmid c}\beta_s\sum_{h\ne0}\psi(h/H)
                      {\rm e}_c(hy\bar s),\qquad y=A g\bar d\bmod c
\]
且 s 均为 R 段真素数。开模平方，先在模 u 的 $a=h\bar s$ 坐标把 $a=b$ 的项合起来。记 $d=n+g\ell$，真实 $x=d\bar g\bmod c$ 满足 $x\equiv\ell\bmod n$，故 $y\equiv A\bar\ell\bmod n$。固定 $n,\ell,u$ 且 $(n,\ell)=1$，令 $0<z<n$ 代表 $A\bar\ell\bmod n$。则
\[
  M_{c,z}=\sum_{a\bmod u}\left|
    \sum_{\substack{s\nmid c,\ h\ne0\\h\equiv a s\ (u)}}
      \beta_s\psi(h/H){\rm e}_n(z h\overline{us})\right|^2
    =\frac1u\sum_{r\bmod u}|P_c(z+n r)|^2 .                         \tag{200'}
\]
这是对 $y\bmod u$ 取均值，**含零类**，用的是底层模 n 的同一 z；未让两份 h 帽或 s 权各自依赖 r。坐标 $a=b$ 在平方中恰是 (200′)，并非对其余部分的非负放宽。

一致有 $\sum_u M_{c,z}\lesssim R^2 H$。事实上按 (151′) 的 Poisson，
\[
 P_c(z+n r)
 =H\sum_{\substack{v\in\mathbb Z\\v\equiv r\ (u)}}\sum_{s\nmid c}
 \beta_s\,\widehat\psi\!\left(-\frac{H(v+z/n)}{u s}\right)
          (1_{s\mid z+n v}-1/s)+O(A^{-D}).
\]
减均来自整周期合计 $\sum_{k\in\mathbb Z}(H/s)\widehat\psi(-H(k+(z/n+r)/u)/s)=\psi(0)+O(A^{-D})$。取共同 $|v|\lesssim J$，归一变量 $v/J,u/R,s/R,z/n$ 上分离实帽，模式按二范数三角。先添回 $s=u$，其在各 u 上只在一个类有真命中，其余为常量；对 (200′) 的误差正平方合计
$\lesssim \sum_u H^2 L^2/u\lesssim R^2$。余表在同一模式上是
$B(v)=\lambda_v\sum_s\beta'_s(1_{s\mid z+n v}-1/s)$，不随 u 改变；s 窗与 X,Y 分离。由 $n\nmid z$ 没有整数真零，$\sum_v|B(v)|^2\lesssim J$；一周期和分部给 $|\sum_v B(v)|\lesssim R$。因此合 u 的右式至多
\[
 H^2\left(\frac1R\left|\sum_v B(v)\right|^2+
 \frac1{R^2}(J+R^2)\sum_v |B(v)|^2\right)\lesssim H^2 J=R^2 H
\]
至小幂，由普通加性大筛。这里可扩大 u 的真支，因为 (200′) 是正量。对每 n、g 只有 $\lesssim N/G$ 个 $\ell$，故合计 (200′) 对 (150′) 的相对费用 $\lesssim H/R=1/L$。同 s 的正量由 (151′) 也付 $1/L$；交集 $s=t,\ a=b$ 强制 $h=h'$，逐点 $\lesssim R H$，只按一次计。

## 2. 保持真实两窗的同一平移

对 $x\bmod c$ 定义中心余项
\[
 \phi_c(x)=1_{(x,c)=1}
  \sum_{\substack{s,t\nmid c,\ s\ne t,\ h h'\ne0\\
                      h\bar s\ne h'\bar t\ (u)}}
   \beta_s\overline{\beta_t}\psi(h/H)\overline{\psi(h'/H)}
                  {\rm e}_c(A\bar x(h\bar s-h'\bar t)),\qquad
 \widetilde\phi_c(j)=\sum_{x\bmod c}\phi_c(x){\rm e}_c(jx).           \tag{201'}
\]
这里 $s,t\nmid c$ 指两枚均不整除 c。模 u 的频率差非零与两份内权均保留。实际平移为
\[
       d=n+g\ell,\qquad x\equiv \ell+n\bar g\bmod c,\qquad
                         w\left((n+g\ell)/N\right).
\]
两份内表在同一 x 上，只有一条 $\ell$ 窗，不是两份独立位置；$g$ 只在该窗和模 u 平移内。由 Fourier 反演及对 $\ell$ 的 Poisson，(150′) 的剩余部分（略去有界 c 外帽），即 (150′) 保留真 c 并已正扩大 d 支的带符号余项，等于
\[
   \sum_c\frac{N}{c}\sum_{j\in\mathbb Z} b_{u,c}(j)\,
       \widetilde\phi_c(j),\qquad
   b_{u,c}(j)=\sum_{g\sim G}\frac1g
       \widehat w\left(\frac{j N}{g c}\right){\rm e}_g(j\bar u).
                                                                      \tag{202'}
\]
确实令 $j$ 为模 c 频率的全整数提升，两相位相乘给
$\mathrm e(j/(ug)-j\bar g/u)=\mathrm e_g(j\bar u)$。故 j 的共同窗 $|j|\lesssim G R$，截尾任意负幂；同一个 u 一方面在非零类门 (201′)，另一方面在 (202′) 的逆元相位。尤其不能单独随机置换这两枚 u。

## 3. 共同真表的无条件能量

由第 573 篇 (1) 在同表四次矩，
\[
 \boxed{\qquad \sum_c\sum_{j\bmod c}|\widetilde\phi_c(j)|^2
                   \lesssim C^3(R H)^2 .\qquad}                     \tag{203'}
\]
细节如下。有限 Parseval 后每 c 多 $c\asymp C$。在 x 单位上 $y=A\bar x$ 是置换；未扣任何中心的 $|P_c(y)|^2$ 由 $R^4/L\ll C^2$ 和 573 控制。扣除的同 s 及同 s 同类交集逐点 $\lesssim R H$，用 (151′) 与上面说明。等类正量的平方在每个 $y\bmod n$ 上用 (200′) 内 Jensen，合单位 y 后至多全体 $y\bmod c,\ (y,n)=1$ 的 $|P_c(y)|^4$ 和。非单位部分只有 $y=u v,\ (v,n)=1$；此时 $P_c(u v)$ 就是模 n 的同表去掉 $s=u$，这一枚去项逐点 $\lesssim H$。因 $R^4/L\ll N^2$，再用 573 模 n 后合 u，至多 $R N^2(R H)^2\lesssim C^2(R H)^2$。这证明 (203′)，没有把 (200′) 的均值误认为只取单位类。

## 4. 真非单位 j 在同一归一内可付

给定每 c 的任意一个步长 $p\ge1$、一条剩余类和 $1\le D\lesssim G R$，有
\[
 \sum_{\substack{|j|\le D\\ j\equiv j_0\ (p)}}|b_{u,c}(j)|^2
                         \lesssim D/(pG)+G                         \tag{204'}
\]
（p 至多 A 的固定次幂）。先将实帽按 $j/(GR),g/G$ 分离，固定 c 的位置允许同一包络，费用至多小幂。按 $d_0=(p,g)$ 分组，频率 $p\bar u/g$ 的既约分母 $g/d_0\asymp G/d_0$，组内不同 g 给不同分母，间距 $\gtrsim(d_0/G)^2$。系数平方和 $\lesssim1/(G d_0)$；在长度 $O(1+D/p)$ 的进程索引上加性大筛及除数种分组给 (204′)。若 D 小于 p，则逐点有界也够。特别对 $p\mid c$ 的三枚真素数，因 $G\ll p$，总有 $d_0=1$；即使 $p=u$，频率也只是 $1/g\bmod1$，仍有上述间距。

于是 (202′) 上任意支集 $\mathcal D_c\subset\{|j|\lesssim G R\}$ 的相对费用平方，以 Cauchy、(203′) 及 $G R\ll C$，至多
\[
 \frac1{L^2}\max_c\sum_{j\in\mathcal D_c}|b_{u,c}(j)|^2.             \tag{205'}
\]
若 $(j,c)>1$，按三枚真素因子取并，用 (204′) 及最小因子 $\ge A^{.14995+o(1)}$，此式
\[
 \lesssim (R/A^{.14995}+G)/L^2
     \lesssim A^{.05011-2(.027155)+o(1)}=A^{-.00420+o(1)}.
\]
含 $j=0$，也允许每个 p 一条任意类。$|j|\le G L^2 A^{-\epsilon}$ 亦可按 $p=1$ 支付（$G/L^2\lesssim A^{-.00655+o(1)}$）。这是原带符号和的同权估计。未付的真实频带为
\[
             G L^2 A^{-\epsilon}<|j|\lesssim G R,\qquad (j,c)=1 .
\]
此处 (204′) 给 $O(R)$ 至小幂，(205′) 的上界相对平方仍超 $R/L^2$，中心 $+.145$。若在此支集有
$\sum_c\sum_j|\widetilde\phi_c(j)|^2\ll C^3(R H)^2(L^2/R) A^{-\epsilon'}$ 即够；此低频集中排斥尚未证明。

---

# 第一盒真 XY：单位长 j 上的局部差值投影

沿 (200′)–(205′)，只对 (150′) 真实 $c=XYu$、正扩大 d 支后的同一有符号余项 (202′) 操作。$D_0=G R,\ c\asymp C$，只取 $|j|\lesssim D_0,\ (j,c)=1$。记
\[
  \lambda=h\bar s-h'\bar t\bmod c,\qquad
  \mathcal A=\beta_s\overline{\beta_t}\psi(h/H)\overline{\psi(h'/H)} .
\]
所有标签满足 (201′)，特别 $s,t$ 不同、与 c 互素、$h h'\ne0,\ \lambda\ne0\bmod u$。短帽原样保留。以下 $\lambda$ 不是某一端点指数。

## 1. 任意局部类，允许依赖 j

取任一非平凡真因子 $p\mid c,\ 1<p<c,\ q=c/p$，可随 c 选取；此处 p 不一定为素数。对每个 c,j 可任意选集合 $\mathcal S_{c,j}\subset\mathbb Z/p$，$|\mathcal S_{c,j}|\le K$，只在 (202′) 保留 $\lambda\bmod p\in\mathcal S_{c,j}$ 的项。则该带符号和相对 $C N R^2$ 的费用平方
\[
 \boxed{\quad
 \lesssim\ \frac{R}{L^2}
       \max_c\frac{K}{p}\left(1+\frac{D_0}q\right).\quad}          \tag{206'}
\]
也允许先固定 (210′) 的全部单位差值门再选类。除此以外，只允许按**整个局部频率类**选择，并非对类内的 $s,t,h,h'$ 任意改权。

固定 $x_q\bmod q$ 单位，定义
\[
  \psi_{c,w}(x_q)=\sum_{\lambda\equiv w\ (p)}
                   \mathcal A\,{\rm e}_q(A\bar p\lambda\bar x_q),
 \qquad
  \Psi_{c,w}(b)=\sum_{x_q\bmod q}^*\psi_{c,w}(x_q){\rm e}_q(bx_q).
\]
用每项的原标签门。由 CRT，(201′) 的 $\widetilde\phi_c(j)$ 在上述选择后恰是
\[
 \sum_{w\in\mathcal S_{c,j}}
 S(A\bar q w,\bar q j;p)\ \Psi_{c,w}(\bar p j),
 \qquad
 S(a,b;p)=\sum_{x\bmod p}^*{\rm e}_p(a\bar x+b x).                \tag{207'}
\]
p 平方自由且 j 单位，故每个局部和 $\lesssim\sqrt p$，含 $w=0$ 或部分分量非单位。若
\[
     \mathcal E_c=p\sum_{w\bmod p}\sum_{x_q\bmod q}^*
                                   |\psi_{c,w}(x_q)|^2 ,
\]
则 (207′) 在所有允许 j 上的平方和由 Cauchy、每个 $j\bmod q$ 重数及有限 Parseval 至多
\[
     \lesssim K p(1+D_0/q)\,(q/p)\mathcal E_c
       = c\,(K/p)(1+D_0/q)\mathcal E_c .                            \tag{208'}
\]
这里没有假定所选类对所有 j 相同。

## 2. 全 p 坐标的真实能量

断言
\[
                    \sum_c\mathcal E_c\lesssim C^2(R H)^2 .         \tag{209'}
\]
对 p 频率作完整有限 Fourier，$\mathcal E_c$ 等于相应函数 $\sum\mathcal A{\rm e}_c(\lambda y)$ 在 $(y,q)=1,\ y\bmod c$ 上的能量，变量 $y=A\bar x$ 改为 y 任取，p 坐标含非单位及零。补入的非单位只用于这个非负能量上界，不是把 (202′) 的带符号余项换了支集。

先定义 $\mathcal F_c(y)$ 为只取 $s\ne t$ 的展开，还**不扣**任何素数的差值零类。单位 y 部分由第 573 篇四次矩及 (151′) 同 s 项控制，给总量 $\lesssim C^2(R H)^2$。对 $y\ne0\bmod c$，(151′) 的整轴 Poisson 仍给
\[
       |P_c(y)|\lesssim R,\qquad
       \sum_s\left|\beta_s\sum_{h\ne0}\psi(h/H)
                        {\rm e}_c(hy\bar s)\right|^2\lesssim R H ,
\]
因为每个 $y+k c$ 非零，且每 s 在短 k 窗最多命中一次；不需要 y 单位。每 c 非零非单位 y 至多 $\lesssim c A^{-.14995}$ 种，其能量 $\lesssim c A^{-.14995} R^4\lesssim c(R H)^2$，因 $L^2\lesssim A^{.05580}$。

在全体 y 上令 $E_d$ 为对模 $d\mid c$ 的坐标取完整平均（保留模 $c/d$ 坐标），故 $E_1$ 是恒等，$E_d$ 对应频率门 $d\mid\lambda$。原 (201′) 在 y 上用 $(1-E_u)\mathcal F_c$；若先加 (210′) 的全部单位差值门，则用 $\prod_{r\mid c,\ r\ {\rm prime}}(1-E_r)\mathcal F_c$。二者都是正交投影，展开最多八项。把 $\mathcal F_c$ 分为去掉全零点的部分和 $\mathcal F_c(0)1_{y=0}$。前者经任一投影后全能量不增。后者在 $d=1$ 时由 $(y,q)=1,\ q>1$ 根本不进入 (209′)，在 $d>1$ 时 $\|E_d 1_{y=0}\|_2^2=1/d$，故能量至多
\[
            |\mathcal F_c(0)|^2/d
            \lesssim (R H)^4/d\lesssim c(R H)^2.
\]
这里 $2(.200060+.172660)-.609715-.14995<-.0142$，最小素因子也够。因此即使某个均值含全部坐标同时为零，仍可支付。由此得 (209′)。在 (202′) 上同 (205′) 作 Cauchy，(204′) 用 $p=1$ 给 $\sum_j|b_{u,c}(j)|^2\lesssim R$，配 (208′)–(209′) 即 (206′)。

## 3. 实际覆盖与限制

$(h t-h's,c)>1$ 等价于 $\lambda$ 在某一枚素数处为零。u 坐标已在 (200′) 处理，其余两个用 $p=X,Y$ 的零类及 $p=XY$ 零类容斥，仅三项。因 $D_0\ll Y$，$R/L^2\lesssim A^{.145750}$，较小的 $X\gtrsim A^{.14995}$ 即已给负幂，交集的 $D_0/u$ 亦计入 (206′)。所以在 (202′) 中剩下的长频必须满足
\[
                    (j,c)=(h t-h's,c)=1 .                          \tag{210'}
\]

另取 $p=Xu,\ q=Y$，$D_0\lesssim A^{.24782}\ll Y$，$p\gtrsim A^{.349765}$，则对所有 $|j|\lesssim D_0$，每个 $(c,j)$ 任选 $K\le A^{.203}$ 个差值类，(206′) 仍给平方费用 $\lesssim A^{-.001015}$。取 $p=Yu,\ q=X$，$p/(1+D_0/q)\gtrsim\min(Yu,N/G)\gtrsim A^{.36214}$，可取 $K\le A^{.215}$，有 $\lesssim A^{-.00139}$。例如可在每个 j 上按完整的 $\Psi_{c,w}(\bar p j)$ 大小选最大 K 个 w。该结论也容许按 $j\lambda$ 的类选择，因为 j 可逆。由 §2 的正交投影，先加 (210′) 的全部单位差值门后也有相同估计。

这并未支付整个 (210′)；把 K 取 p 不给任何所需的好处。尚缺的是许多局部单位类与 (202′) 的同 u 逆元相位同时相加时的真实消去。

---

# 31.16 真三素 XY：把原 e 变成同一个短 Farey 投影

沿用《31.16 的原始格：整数提升后的无尾二素数和三素数》（无尾稿）和《31.16 真三素 XY：不排交叉素因子的四角层与交错的两族四矩》（四角稿）§1 的原坐标框与独立物理格。以下是**另一个线性和的首平方**，不把四角稿的低 m 区或 XW 时间矩删项叠加在这个平方。这里 m 是两个较长左槽的乘积，和四角稿 (4) 的对偶 m 不同。以下 \(\lesssim\) 允许任意小幂，真实比较口径不变。

## 1. 不改变 e 的原单位门

只取原负号的 \(b=t Q_r R_p,\ A^{.166050}<t<Q_r<R_p\)，置
\[
  \ell_0=Q_rR_p,\quad t\sim T,\quad e\sim E,\quad
  c\sim N=XY,\quad m\sim M=ZW,\quad
  \ell_0\sim L_0,\quad F_0=N/L_0,\quad J_0=M/L_0 .
\]
\(X,Y,Z,W\) 在此为四枚左真素数的槽尺度。m 保持原来的两素数乘积；c 可按 XY 合列稿 §§1–2 对 Y 作 #484 的预处理和合计截断，仍有 \(|\alpha_c|\lesssim1\)。特别 **e 小于 \(\ell_0\) 和 m 的每一枚真素因子**：前者均 \(> A^{.166050}\)，后者指数均 \(>.2755\)，e 指数至多 \(.061706+o(1)\)。故 \((e,\ell_0 m)=1\)，且 \((e,t)=1\)。还有 \((A,\ell_0 e t m)=1,\ (m,\ell_0)=1\)。原 m 的区间和系数记为 \(\rho_m\)，并非任意一个光滑整数窗。每个分离模式保留 \(\gamma_t,\delta_{\ell_0},\epsilon_e\)，最后一项含 \(\mu(e)\)、原物理支和 \((e,A)=1\)；提出对数幂后可取每份有界。这里 \(\epsilon_e\) 不依赖 \(c,m,\ell_0,t\)。

令 \(Z_c(m)=(cm-A)/\ell_0\)，只在 \(\ell_0\mid cm-A\) 时使用。XY 合列稿 (2) 在 \(\ell=\ell_0 e\) 上的中项及末项已付。其首项恰为
\[
 \sum_{c,\ell_0}\alpha_c\delta_{\ell_0}
   \sum_{m:\,\ell_0\mid cm-A}
       \rho_m B(Z_c(m))\,C(Z_c(m)),\quad
 B(z)=\sum_{t\sim T}\gamma_t(\mathbf1_{t\mid z}-1/t),
 \qquad C(z)=\sum_{e\mid z}\epsilon_e .                              \tag{1}
\]
确实在 \(e\mid Z_c(m)\) 时 \(t\mid Z_c(m)/e\iff t\mid Z_c(m)\)。\((m,A)=1,\ m>1\) 确保 \(Z_c(m)\ne0\)。因此 \(|B|,|C|\lesssim1\) 逐点，但不能只用此界丢弃 e 层里的符号。

## 2. 约分及同一频率

因 \((e,\ell_0 m)=1\)，在 (1) 的整数支上
\[
 \mathbf1_{e\mid Z_c(m)}
 =\frac1e\sum_{a\bmod e}{\rm e}_e(a(c-A\bar m)),\qquad
 C(Z_c(m))=\sum_{d\ll E,\ (d,A)=1} v_d
             \sum_{r\bmod d}^* {\rm e}_d(rc-rA\bar m),
 \quad v_d=\sum_{e:\ d\mid e}\frac{\epsilon_e}{e}.                   \tag{2}
\]
第一式用了单位条件；若只知道 \(e<\ell_0 m\) 不够。第二式把 \(a/e\) 按既约类唯一相合，\(d=1\) 取零频。因为 e 在原倍段或其子窗，\(|v_d|\ll d^{-1}\)，且
\[
             \sum_{d\ll E}\varphi(d)|v_d|^2\ll\log(2E).
\]
故对 \(c,\ell_0,d,r\) 作一次 Cauchy，含原外权、\(v_d\) 及 \({\rm e}_d(rc)\) 的平方和 \(\lesssim N L_0\)。此处没有另付 E 或 \(E^2\)。非空必 \((c,\ell_0)=1\)，令 \(m_0\) 是 \(A\bar c\bmod\ell_0\) 的标准代表，\(m_i=m_0+\ell_0 i\)。i 的实际窗长 \(\ll J_0\)，且 \(Z_c(m_i)=Z_c(m_0)+c i\)。

对任意两个有真权的 \(m_i,m_j\)，用 \(c_d(k)=\sum_{r\bmod d}^*{\rm e}_d(rk)\) 有
\[
 c_d(-A(\bar m_i-\bar m_j))=c_d(i-j).
\]
这是因为乘子 \(A\ell_0\overline{m_i m_j}\) 为单位。**不是**对每一 r 把逆元替成线性的说法。故 (1) 的绝对值平方 \(\lesssim N L_0\mathcal U\)，其中
\[
 \boxed{\quad
 \mathcal U=\sum_{c,\ell_0}\sum_{\substack{d\ll E\\ (d,A)=1}}
    \sum_{r\bmod d}^*
       \left|\sum_i \rho_{m_i} B(Z_c(m_i)){\rm e}_d(r i)\right|^2,
 \qquad \mathcal U_{\rm tar}=N L_0 J_0^2=\frac{N M^2}{L_0}.
 \quad}                                                            \tag{3}
\]
这里保留 \(\ell_0\) 的真支和 \((c,\ell_0)=1\)，c 可放到全部相应整数，i 保留 m 的真权。必要时删去 \(v_d=0\) 的 d 仍为正平方。因 \(MN\asymp_{\log}A\)，只须 \(\mathcal U\lesssim A^{-\delta}\mathcal U_{\rm tar}\) 有某个 \(\delta>0\)。频率框是共同的既约 Farey 频率，间隔 \(\gg E^{-2}\)，普通大筛只给 \(\mathcal U\lesssim\mathcal U_{\rm tar}\)：\(E^2<J_0\)，但没有节省。

## 3. 对角、同素数与确切剩余

先合 r 再开 (3)，时间差 \(k=i-j\) 上的算子为
\[
 K(k)=\sum_{d\ll E,(d,A)=1}c_d(k),\qquad
 K(0)\ll E^2,\qquad |K(k)|\lesssim E\quad(k\ne0).                   \tag{4}
\]
末界由 \(c_d(k)=\sum_{a\mid(d,k)}a\,\mu(d/a)\) 及 \(|k|\lesssim J_0\)。原时间对角 \(k=0\) 相对 \(\mathcal U_{\rm tar}\) 只费 \(\lesssim E^2/J_0\)。

对 \(k\ne0\) 再开两份 B，单独合相同 t。若 \(t\mid c\) 则 \(t\nmid Z_c(m_i)\)（\(t\nmid A\ell_0\)）。若 \(t\nmid c\)，同 t 双真命中强制 \(t\mid k\)；固定一处 i，真素数由 \(Z_c(m_i)\ne0\) 的除数给出，每 t 最多 \(O(J_0/T)\) 个 j，因 \(J_0>T\)。同 t 的单真命中乘一次 \(1/t\)，逐对相加 \(\lesssim1/T\)，双均值同界。故相对总费 \(\lesssim E/T\)，没有在同一格再算一次 \(k=0\)。即便在 t 不同的部分删去 \(t\mid c\) 或 \(t'\mid c\)，这类是常数中心，由 \(c\) 的除数界及另一真表的逐点界，同样只费 \(\lesssim E/T\)。

于是未证的是在 (3) 的同一口径上
\[
 \Re\sum_{c,\ell_0}\sum_{i\ne j}
 \rho_{m_i}\overline{\rho_{m_j}}\ K(i-j)
 \sum_{\substack{t\ne t'\\ (tt',c)=1}}\gamma_t\overline{\gamma_{t'}}
  \big(\mathbf1_{t\mid Z_c(m_i)}-1/t\big)
  \big(\mathbf1_{t'\mid Z_c(m_j)}-1/t'\big)
         \ \lesssim\ A^{-\delta}\mathcal U_{\rm tar}.                \tag{5}
\]
\(m_i,m_j\) 不同且同余模 \(\ell_0\)，若共享左真素数则该素数须整除 \(k\)（与 \(\ell_0\) 互素），而 \(|k|\ll J_0\) 小于每一枚，故没有这种交叉。不能给 \(\rho\) 换成跨行共同的时间帽，也未将平方内的两份 e 条件当独立抽样。

## 4. 端点与旧谱尺度说明

用 \(10^{-6}\) 为单位，\(x=166098\pm10,\ y=275288\pm10,\ \pi=499582\pm10,\ \eta=61696\pm10,\ a=166050,166531\)，每项取所有角点极值。设 \(\nu=x+y,\ l=\pi-a,\ f_0=\nu-l,\ j_0=10^6-\nu-l,\ h_0=2a-j_0\)。则
~~~js
const R=[];
for(let x of [166088,166108])for(let y of [275278,275298])
for(let p of [499572,499592])for(let e of [61686,61706])
for(let a of [166050,166531]){
 const n=x+y,l=p-a,f=n-l,j=1e6-n-l,h=2*a-j;
 R.push([f,j,h,j-a,2*e-j,e-a,2*e-f,3*a+p-1e6,3*a+p-1e6+(j-a)/2]);
}
console.log(R[0].map((_,i)=>[Math.min(...R.map(r=>r[i])), Math.max(...R.map(r=>r[i]))]));
~~~
得到
\[
\begin{array}{c|rr}
 &\min&\max\\\hline
 f_0&107824&108365\\
 j_0&225052&225593\\
 h_0&106988&107529\\
 j_0-a&59002&59062\\
 2\eta-j_0&-102221&-101640\\
 \eta-a&-104845&-104344\\
 2\eta-f_0&15007&15588\\
 3a+\pi-10^6&-2278&-815\\
 3a+\pi-10^6+(j_0-a)/2&27233&28706
\end{array}
\]
注意 (2) 里放 e 后时间判据反转：四角稿的 \(J\) 变 \(J_0=EJ>T\)，\(H\) 变 \(H_0=H/E<T\)。于是四角稿 (11) 的补轴数不能再直接用 \(H_0^2/T\)，而要含 \(O(H_0)\)；其 (12) 前的 \(\ell_1\) 也可能含层素因子。即便暂只看本原 \(\ell_1\) 且不含 e 乘子，四角稿 (13) 的长段二项中的 \(J_0/T\) 已非小量，四矩取根后上界会多 \((J_0/T)^{1/2}\)。表末两行只是这个诊断，既不是已证的无 e 界，也不能用于 (3) 的带权投影。

---

# 31.16 真三素，Farey 投影：模 t 真进程的六矩和一段原带权上界

从《31.16 真三素 XY：把原 e 变成同一个短 Farey 投影》（投影稿）(1)–(3) 开始。这里只用同一首平方，并依赖 Codex 5cde371d12f8a39f4681a1241292b40035bdb077 的 #572 (1)。结论是裸时间矩阵在任意共同频率上的行相关，再放回整列原 \(\rho_{m_i}\) 后的短分母费用。**不证明整个 e 窗**。下文 \(\lesssim\) 容许任意小幂，尺度可含固定对数幂。

## 1. 共用的物理矩阵

写 \(\ell=\ell_0\sim L_0,\ F=F_0=N/L_0,\ J=J_0=M/L_0\)，\(MN\asymp_{\log} A\)。有
\[
 F<T<J\ll T^2,\quad T^6\ll A,\quad
 K=J/T\gg 1,\quad K<T,\qquad N^2J\asymp_{\log} AF .
\]
\(\ell\) 仍是两枚真素数的乘积，与 A 和整张 t 表互素。每一个 c 写作 \(c=c_0+\ell g\)，其中 \(1\le c_0\le\ell,\ (c_0,\ell)=1\)，\(c\asymp N\)。可在每个 \((c_0,\ell)\) 上取全部允许的 \(g\ll F\)，但 c 的正常数上下界须保留。行组数 \(\ll L_0^2\)。在每组取 \(0<m_0<\ell,\ m_0\equiv A\bar c_0(\ell)\)，
\[
 m_i=m_0+\ell i,\qquad
 V_g=(c m_0-A)/\ell,\qquad Z_{g,i}=V_g+c i,\qquad
                    c m_i-\ell Z_{g,i}=A .                         \tag{1}
\]
取同时覆盖原 m 支的 \(|i|\le J_1\)，\(J_1\asymp_{\log}J\)，固定实光滑帽 \(\psi(i/J_1)\) 支于 \([-2,2]\) 且在 \([-1,1]\) 为 1。向量 \(b_i=\rho_{m_i}\) 仍有原窗，故与 g 无关，\(\sum|b_i|^2\lesssim J\)。

可先将 \(c\mid A\) 的行在原投影稿 (3) 直接付掉：每个 \(\ell\) 只有除数种 c，原 m 不会给 \(Z_{g,i}=0\)，普通加性大筛每行 \(\lesssim J^2\)，相对 \(\lesssim N^{-1}\)。其余行在扩大的 i 窗上也无整数零。再设 \(\Delta_g=(c,V_g)=(c,A)\)。可将 \(\Delta_g>F\) 的行同法付掉，相对 \(\lesssim F^{-1}\)，因为 \(\Delta_g\mid A\)，且每个 \(\ell\) 只有 \(\lesssim N/F\) 个这样的 c。于是以下矩阵在每组只看 \(c\nmid A,\ \Delta_g\le F\) 的 g，所有 i 有 \(B(Z_{g,i})\lesssim1\)（取绝对值），
\[
 B_g(i)=\sum_{t\sim T}\gamma_t(\mathbf1_{t\mid Z_{g,i}}-1/t),\qquad
 X_{gi}=\psi(i/J_1) B_g(i).
\]

## 2. 固定共同波的行相关

对任意**共同**的 \(\omega\in\mathbb R/\mathbb Z\)，证明
\[
 \boxed{\qquad
 \sum_{\ell,c_0}\sum_{g,g'}
    \left|\sum_i X_{gi}\overline{X_{g'i}}\,{\rm e}(\omega i)\right|^2
 \ \lesssim\ L_0^2 F^2 J^2
           \left(F^{-1}+\frac{T^{4/3}}J\right).
 \qquad}                                                           \tag{2}
\]
\(\omega=0\) 已足以下文。没有在左端平均前取逐行上确界；任意共同光滑 i 帽可代 \(|\psi|^2\)。

\(g=g'\) 逐点即给第一项。以下置 \(h=g-g'\ne0,\ c'=c_0+\ell g'\)。有
\[
 Z_{g,i}=Z_{g',i}+h m_i,\qquad
             c'Z_{g,i}-c Z_{g',i}=Ah .                            \tag{3}
\]
故同一 t 双真命中不可能，因为 \(0<|h|\ll F<t,\ t\nmid A\)。相同 t 的两中心乘积合计 \(\lesssim1/T\) 逐点，由真命中的除数界及双均值。\(p\mid c'\) 的第二列 t 表素数 p 只有常数 \(-\gamma_p/p\)；同理可去第一表中 \(t\mid c\)，但不必。总计在 (2) 的相对量至多 \(\lesssim T^{-2}\)。于是对每枚第一表 t，第二表只取 \(p\ne t,\ p\nmid c'\)；若先去同 t 再去 \(p\mid c'\)，交集亦按同样的 \(1/T\) 计。

固定 \(g',t\)，定义
\[
 P_y=\sum_{\substack{i\equiv y\ (t)\\i\in\mathbb Z}}
        |\psi(i/J_1)|^2\,{\rm e}(\omega i)
        \sum_{p\ne t,\ p\nmid c'}\overline{\gamma_p}
                   (\mathbf1_{p\mid Z_{g',i}}-1/p),\qquad y\bmod t . \tag{4}
\]
它随 \((\ell,c_0,g',t)\) 而变，不随 h。若 \(t\mid c\)，真命中为空，仍有 \(-t^{-1}\sum_y P_y\) 的均值。若 \(t\nmid c\)，真命中只在一类 \(y_h\)。这些被选类在所有允许 h 间互异：若两个 h 同类，(3) 相减给 \(t\mid m_i\)，再由 (1) 与命中得 \(t\mid A\)，矛盾。这里用 \(O(F)<t\)，没有假设所有 \(m_i\) 为 t 的单位。

因此令 \(Q_h\) 是这一 t 的第一表中心乘 (4) 的总和（不含 \(\gamma_t\)），有
\[
 \sum_h |Q_h|^6\ll\left(1+\frac Ft\right)\sum_{y\bmod t}|P_y|^6
                         \ll\sum_y|P_y|^6.                          \tag{5}
\]
第一项用注入，第二项对共同均值用 Jensen。没有逐个 h 用最坏余类。

## 3. 进程窗与投影矩

证明对固定 \(t,\omega\)（**此处必须合全部 \(g'\)**）
\[
                    \sum_{\ell,c_0,g'}\sum_y|P_y|^6\lesssim AF K^2 .   \tag{6}
\]
对每个 y 引入 \(0\le i_0<J_1,\ i_0\equiv y(t)\) 的全部副本，数目 \(\asymp_{\log}K\)。置 \(Z'=Z_{g',i_0}\)，则 \(Z'\ne0,\ |Z'|\lesssim NJ,\ (c',Z')=\Delta_{g'}\mid A\)。给定 \(c',Z'\)，由 \(c'm_{i_0}-\ell Z'=A\) 限 \(\ell\) 在模 \(c'/\Delta_{g'}\) 的一类内，至多 \(O(1+\Delta_{g'}/F)\lesssim1\) 种。再由标准代表 \(c_0=c'\bmod\ell\) 唯一读回 \(g'=(c'-c_0)/\ell,\ m_{i_0},m_0,i_0,y\)。按 \(\Delta=\Delta_{g'}\) 分层后，正第一坐标本原方向 \((c'/\Delta,Z'/\Delta)\) 因而只有除数级重数。

写 \(i=i_0+t a\)，则 \(|a|\lesssim K\)。取 \(|a|\ll J_1/T\) 的共同整数窗。把 \(|\psi((i_0+t a)/J_1)|^2\) 用实 Fourier 反演，\(i_0/J_1\) 的相位以及 \({\rm e}(\omega i_0)\) 是整列共同的单位标量；其余 a 权 \(w_a\) 有界，含 \({\rm e}(\omega t a)\)，只依赖固定的 t、\(\omega\)、实模式及共同尺度。按每个实模式在模 p 的射影直线上置
\[
 z_p(y)=\overline{\gamma_p}
           \sum_a w_a(\mathbf1_{y=-t a\ (p)}-1/p),
      \qquad z_p(\infty)=0\qquad(p\ne t).
\]
均值零，\(\Delta\mid A\) 与 p 互素，故该表在上面方向给 (4) 的 p 项，且 \(p\mid c'\) 时正是无穷点。由 \(p\ne t,\ O(J_1/T)<p\)，所有 a 给互异的类，平方均值 \(\ll (J_1/T)/T\lesssim K/T\)。以行列式一的实伸缩将本原方向矩形装入半径平方 \(\lesssim AF/\Delta^2\) 的圆，用正高斯权与 #572 (1) 三张同表。给定 \(\Delta\) 的六次和至多
\[
         \lesssim (AF/\Delta^2+T^6)K^3\lesssim AF K^3 .
\]
对实模式在六范数内作三角，系数有共同可积包络。合 \(\Delta\mid A\)，除以 K 个副本，得 (6)。

固定 t，合共有 \(\lesssim L_0^2 F^2\) 个 \((\ell,c_0,g',h)\)。由 (5)–(6) 及 Hölder，其 \(|Q_h|^2\) 总和至多
\[
 \lesssim (L_0^2F^2)^{2/3}(AF K^2)^{1/3}
       \asymp_{\log} L_0^2F^2\,T^{1/3}K ,
\]
因为 \(A\asymp_{\log}L_0^2F J,\ K^2J=T K^3\)。再合 t（Cauchy 和求和共 \(T^2\)），除以 \(L_0^2 F^2 J^2\) 得 \(T^{4/3}/J\)，即 (2)。

## 4. 回到原权与短分母

在投影稿 (3) 的**原正平方**只取 \(d\le D\)；也可在此支上保留任意固定 d 子集。先合每个 d 的完整本原 r。其核 \(K_D(i-j)\) 如投影稿 (4)，在 \(i=j\) 为 \(\lesssim D^2\)，在 \(i\ne j\) 为 \(\lesssim D\)。令 \(G=X^*X\)。每组的真平方等于
\[
 \langle b, (\mathsf K_D\circ G)b\rangle
 =\sum_{i,j}\overline{b_i}b_j K_D(i-j)\sum_g\overline{X_{gi}}X_{gj},
 \qquad (\mathsf K_D)_{ij}=K_D(i-j),
\]
其中 \(K_D\) 是实偶函数，\(\circ\) 指逐项乘积。对角用 \(|G_{ii}|\lesssim F\)，每组费用 \(\lesssim D^2 FJ\)。非对角以 Hilbert–Schmidt 范数上界，费用至多
\[
                   \lesssim D J\|G\|_{\rm HS}.
\]
这里 \(\|G\|_{\rm HS}=\|XX^*\|_{\rm HS}\)，故合组对 (2) 的 \(\omega=0\) 用 Cauchy，按投影稿 \(\mathcal U_{\rm tar}\asymp_{\log}L_0^2F J^2\) 归一得到
\[
 \frac{\mathcal U_{d\le D}}{\mathcal U_{\rm tar}}\lesssim
  N^{-1}+F^{-1}+\frac{D^2}J+
        D\left(F^{-1}+\frac{T^{4/3}}J\right)^{1/2}.                   \tag{7}
\]
**b 从未进入 (2) 的六矩**，而在同一组所有 g 共用同一个 b，所以最后一步才允许如此回代。没有用 (2) 给随行变化的实帽估计。

用投影稿的 32 角点，\(\log_A(J/T^{4/3})=1-x-y-\pi-a/3\ge.0034916666\ldots\)。因而 \(D\le A^{.0015}\) 时 (7) 最坏为 \(-.0002458333\ldots\) 至任意小幂；取总损失小于 .00004 后可保 \(-.0002\)。仅对这一带的原线性和再开平方，不能将相同指数当作线性节省。在 \(D\asymp E\) 时 (7) 仍是正缺额，未得整格。