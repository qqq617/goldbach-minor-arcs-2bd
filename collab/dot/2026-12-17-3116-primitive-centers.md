# 31.16 与第一盒：真实中心、双列变换及余下相关

接 [15:34 的全偏移交接](./2026-12-17-3116-all-offsets.md)；以下分别使用注明的原方差，不从其它范数移用局部节省。冻结引理没有闭合。

- **真二素 31.16 的独立真素数分母。** 对独立素数 \(p\asymp A^{.274}\) 平均的精确 \(\delta\) 是另一展开。外围、各个实际零轴、以及 \(q=p b\) 时的低导子乘全列，均在保留原分子相位时取得正余量。中心配对使用确切的 \(p-1\) 个单位点；剩下的是真中心乘 \(e_p(-Ag\lambda)\) 的带符号估计，不能用无调制的素朴大筛当答案。此稿不与上一批两个 \(\delta\) 参数证明相加。
- **真三素 XY 的原四角。** 保留交叉素因子，在同一真实层上让两栏各采用固定不同素数对的跨层四矩。全长上界缺额从约 .169 降至 .061；同一迹的明确短 \(m\) 带可付全 \(n\)。长 \(m\) 有符号相关仍未估完。不叠加 XW。
- **第一盒真实图。** 两步闭合在全异六/八迹上再省 .00432，但仍超预算。另从完整余类表先扣真实均值，均匀部分已付；纯有号余项写为三枚互异素数、两频不同的同一位移/频率锁。此余项仍开。

- **同行分工。** 已读取对端 `0cd029b5`：#478 真长对偶带在漏掉一枚真右素数的旧空间上保留 AL 错位收缩，局部是 \(-g_p/(1-g_p^2)\)；四枚真右素数全在本原层的有号项仍未估。本稿不接管这一支，也不把其旧层节省移到 XY 的新层。对端已确认不重复 31.16。

---

# 31.16 真二素：在精确 δ 中预置一个独立真素数因子

本稿是《把精确除数参数取为 A^.664，保留真分子及高端整带》（大参数稿）的替代展开，不把其完整 q 的有符号估计或零四迹支付移到新核上。只借大参数稿的光滑窗界和未移位范数，以及《在全部精确分母与实偏移上保留短的互补导子乘积》（全偏移稿）§§2–3 的未移位方法；物理起点完全沿 D《保留真 Y 的精确分母式，零轴与双非零斜率》§1。结论把真实双非零的剩余限制到 \(q=p b,\ p\asymp A^{.274}\) 是独立真素数，并改成一个有符号的局部射影配对。**没有**得到该配对的所需幂省。

## 1. 先作除法，再合全部约分分母

沿用 D 的 \(\nu,\sigma,f,c,h\)，\(N=A^\nu,S=A^\sigma,P=N/F,F=A^f,C=NS,H=C^2/(AF)\)，同一真素数 \(u,d,s,t\)、\(F A^{-\kappa}\le g\ll F,\ u>d,\ u\equiv d(g),\ Y\equiv Y'(g)\)。先在 D (1) 的逐类正平方完成物理预处理，保留 \(w_2((u-d)/(gP))\) 及 \(W_g\) 的原截帽。置
\[
 b_*=(dY-uY')/g-A\in\mathbb Z,\qquad
 Q_0=A^{.664},\qquad U=A^{.274}.
\]
取 \(p\in[U,2U]\) 为不整除 A 的真素数，记集合为 \(\mathcal P\)。本稿 p **不是**组成外 \(\ell\) 的那枚原右素数。由 \(\nu\ge.275278\)，真 d,u 均大于 p，s,t 更大，p 也大于 g。选所有这类 p 作均匀平均，\(\#\mathcal P\gtrsim U\)；下文 \(\lesssim\) 允许固定次小参数及任意预定小幂损失。只用对每个 p 都严格成立的有符号等式，不假设 \(p\mid b_*\) 在原方差中有概率 \(1/p\)。

取大参数稿的 \(w,\Phi,B_*\)，令 \(T_p=Q_0/p,\ c_p=T_p/\sum_{r\ge1}w(r/T_p)\asymp1\)。逐整数有
\[
 \mathbf1_{b_*=0}=\frac{c_p}{T_p}
       \sum_{r\ge1:\,p r\mid b_*}
       \left\{w(r/T_p)-w(|b_*|/(rQ_0))\right\}.                     \tag{1}
\]
若 \(p\nmid b_*\) 则空；非零且 p 整除时是对 \(|b_*|/p\) 的因子配对；零时按 \(c_p\) 归一。将 \(p r\mid b_*\) 用模 \(p r\) 的加性分数展开，写 \(p r=q j\)，分数约为 \(a/q,\ (a,q)=1\)。每个允许的 j 对固定 a 贡献一次，系数为 \(c_p/(Q_0 r)\)。若 \(p\mid q\)，则 j 遍历全部正整数，\(r=j q/p\)，系数为 \(c_p p/(Q_0 q j)\)；若 \(p\nmid q\)，写 \(j=p j_1\)，则 \(r=q j_1\)，系数为 \(c_p/(Q_0 q j_1)\)，没有额外的 p。这一步不假设 p 在 q 中恰一次。

记 \(x=q/Q_0\) 于 \(p\mid q\)，\(x=p q/Q_0\) 于 \(p\nmid q\)；统一令 \(\tau=p A/Q_0^2\)。用大参数稿的 \(H_*(x,y)=\sum_{j\ge1}(w(xj)-w(|y|/(xj)))/(xj)\)，其中第二支的 j 已重标为 \(j_1\)。则 (1) 为
\[
 \frac{c_p}{A}\sum_q\sum_{a(q)}^* e_q(a b_*)
      \int e(v b_*/A)\,\Omega_{p,q}(v)\,dv,\quad
 \Omega_{p,q}(v)=\int \Phi(y/B_*)\,\tau H_*(x,\tau y)e(-v y)\,dy.    \tag{2}
\]
先合至既约分母之后，仍以模 \(gq\) 的全部单位提升乘 \(\varphi(q)/\varphi(gq)\)，按 D (3) 展开两端并 Poisson。因此非零分子相位仍为 \(e_q(-Aa)\)，未引入 \(e_q(-A p a)\) 或把 \(gq\) 改成 \(g p q\)。

由大参数稿 §1 同一导数证明，\(x\le2 B_*\tau\) 时 \(\Omega_{p,q}(v)\lesssim_J(1+|v|x/\tau)^{-J}\)，反向区间则精确为
\[
  \frac{\tau}{x}\left(\sum_{j\ge1}\frac{w(xj)}j\right)
                  \widehat{\Phi(\cdot/B_*)}(v).                      \tag{3}
\]
所有预定阶数先固定，再取足够小的 \(\epsilon,\kappa\)。尾均在实帽原位付任意所需负幂，以下忽略。写 \(q\asymp Q,\ 1+|v|\asymp V\)，窄段用全偏移稿的 \(V=1\) 约定。

## 2. 缺失因子、真实零轴与整带支付

D (3) 给 \(|n|,|n'|\lesssim B=C Q V/A\)。若 \(p\nmid q\)，在 (2) 小 x 区有 \(Q V\lesssim A/Q_0\)，在 (3) 有 \(Q V\lesssim Q_0/p\)。因此 \(\log_A B\le .608840+.390-1=-.001160\) 至小损失，此处定全部截尾和帽伸缩引起的频长附加指数小于 .0005（下段 \(|n|<p\) 处亦然），两 n 必同为零。原同余强迫 \(q=s\) 或 \(q=d s\)，后者大于此区间；另一端同理，故 \(q=s=t\)。该 q 处于小 x 区，\(\int|\Omega_{p,q}|\lesssim A/(q Q_0)\)，单位提升合回 \(c_q(A)=-1\)，两 \(b_i\) 非零且唯一，\(\lambda=-d\bar s\bmod g\)。与大参数稿 §2 同一计数给相对逐 g 的 A 至多 \(A/(Q_0 S^2)\lesssim A^{-.317444}\)。

若 \(p\mid q\)，任一 n 为零均迫 \(q\mid d s\) 或 \(q\mid u t\)，与 p 不等于四枚真素数矛盾。小 x 区有 \(QV\lesssim p A/Q_0\lesssim A^{.610}\)，大 x 区有 \(Q V\lesssim Q_0\)；于是
\[
           0<|n|,|n'|\lesssim A^{.272840}<p<d,u,s,t .
\]
第一同余在模 q 上是 \(n\equiv a s d(q)\)，故若 \((q,ds)>1\)，必有 d 或 s 整除 n，矛盾；进而 \((n,q)=1\)。另一端同理。这才给 D (5) 的所有单位门，而不是仅由 \(B<p\) 推断。两列的同余和提升合并同 D，得到 D (6)，把标量换作
\[
 \frac1{\#\mathcal P}\sum_{p\in\mathcal P:\ p\mid q}
                                     c_p\,\Omega_{p,q}(v) .         \tag{4}
\]
小 x 与大 x 对每个 p 分开后再合此和。每 q 的 p 计数有界，故两种标量依次 \(\lesssim U^{-1}\) 和 \(\lesssim A/(Q_0Q)\)。这些只是用于 Cauchy 之后的包络。

小 x 的双非零在同一 \(Q,V\) 带上使用全偏移稿 §§2–3 未移位范数。置 \(\rho=\log_A Q,\ \theta=\log_A V,\ k\asymp K\) 为该稿的外导子。从原两列 Cauchy，乘移位的部分仍是模一乘数，各自先保真窗；正平方内再放宽 q 的限制。其 (6) 的第一、三界仍为
\[
 M(K)\lesssim\min\left\{V+gK^2/S,\quad g K B/C+B^2/(K V)\right\}.
\]
这里只用该式的代数证明：\(E=(n,g),\ l=g/E,\ k\mid q\)；正平方的 \(E/(C^2 Q)\) 前因子、\(j=q/k\) 的合计、\(\zeta\) 等距后的容量 \(k_0 K^2+X/V\)、主特征回原零积分帽均不需 \(QV\le\sqrt A\)。此处 \(B\ll d,s\)，宽段截在 \(|n|\asymp B,\ nv<0\)，窄段沿原稿分离，故所需条件不变。与第三界的下降项比较，第一界的 V 项给
\(\min(\theta,2\log_A B-\log_A K-\theta)\le \log_A B\)，另一个增长项取交点；第三界的上升项用 \(K\ll Q\)。故上式指数不超过
\[
 \max\left\{c+\rho+\theta-1,\ f+2\rho+\theta-1,\
    \frac{f-\sigma+4(c+\rho+\theta-1)-2\theta}3\right\}
 \ \le\ \max\{.218840,.267562,.198734\}.
\]
乘 \(U^{-1}\) 后相对费用 \(\lesssim A^{-.006438}\)。

大 x 区保留 (3)，故 \(V=1\) 至小幂。按 (4) 的包络直接复用大参数稿 §3 **未移位正平方** 的 Cauchy，付掉 \(Q\le A^{.614}\) 或 \((A,q)>A^{.053}\) 的整带；该处不要求在真实权上删除 p 后另作分离。剩余 \(q=p b,\ Q>A^{.614},\ Q\ll Q_0,\ (A,q)\le A^{.053}\) 必在大 x 区。可再除去 \(p\mid b\)：按大参数零四迹稿 §2，固定 d,u 有至多 \(\lesssim I=H S B/(E N)\) 项，\(d\equiv u(g)\) 对数 \(\lesssim N^2/g\)，乘 D (6) 前因子和 \(A/(Q_0Q)\) 得每 q 相对费用 \(\lesssim (F/g)^2 H/(E Q_0)\lesssim H/Q_0\)；含 \(p^2\) 的倍段内记录数 \(\ll\sum_{p\in\mathcal P} Q/p^2\lesssim Q/U\)，共 \(\lesssim H/U\)。\(q\) 若有两枚不同的 p 各自按 (4) 计，不合并成仅一次。

## 3. 大 x 余项的局部射影矩阵

先固定 \(E=(n,g)=(n',g),\ l=g/E,\ n=E m,\ n'=E m',\ L=l q\)，简记 \(T=l b,\ q=p b\)。按大参数零四迹稿 §1 保留不交的有序 \(d,u\) 真窗、同一 \(d_0\bmod g\)，分离实帽及 \(w_2\) 于紧区间。每端对 \(p,b\) 共同的有界列系数记作
\(c(d,s,m)=\alpha_1(d)\beta_1(s)b_1(m/(B/E))\)，另一端可不同；这里 \(b_i\) 为光滑截帽，不是 D (3) 中的加性频率。合计的外权仍有
\[
 \frac{c_p}{\#\mathcal P}\frac{p A}{Q_0 q}
     \left(\sum_{j\ge1}\frac{w(qj/Q_0)}j\right)
        e(-v)\widehat{\Phi(\cdot/B_*)}(v)                             \tag{5}
\]
以及分离模式的 q 因子。下文把 \(A/(Q_0 Q)\) 和可积包络先提到外面，其余保留为有界的 \(\omega_{p,b}\)，含所有真实 p,b、q 门和固定的实模式；只允许固定次对数损失。

取 \(r\bmod T\) 单位，固定 \(0\le r<T\)。第一端向量支撑在
\[
 X=d s,\qquad m=r X+T y,\qquad 0<|m|\lesssim B/E,\qquad
 (d s m,T)=1 ,\qquad d\equiv d_0\bmod g .                         \tag{6}
\]
第二端 \(X'=u t,\ m'=r X'+T y'\) 同理。因为 \(|m|<d,s\)，有 \((m,X)=1\)，进而 \((X,y)=1\)。真 d,s 不交，故向量 \((X,y)\) 唯一读出原记录。所有 \(X,X',m,m'\) 对任意 \(p\in\mathcal P\) 自动为单位，故 (6) 不含隐性 p 依赖。D (5) 先给唯一共同 r，再要求
\(y X'-y' X\equiv0(p)\)。此时
\[
 e_q(-A n\overline{d s})
       =e_{p b}(-AE r)\ e_p(-Ag\,y\bar X).
\]
因为 \(E T=g b\)，该等式直接在模 \(p b\) 化简，无须把 r 当作平滑参数。对任意 \(p,b\) 的实际余项，局部矩阵为
\[
 \mathcal K((X,y),(X',y'))=
    \sum_p\omega_{p,b}\, e_{p b}(-AE r)
       \mathbf1_{p\mid y X'-y' X}
       e_p(-Ag\,y\bar X).                                          \tag{7}
\]
两窗不交，所有行列式均非零。其绝对值至多
\(C B/(E T)\lesssim U H\)，故每个格仅需有界多个 p。每端表落在行列式一的线性形变后半径 \(O(\sqrt{U H}\,A^{O(\epsilon+\kappa)})\) 的圆内：在坐标 \((X,y+rX/T)\) 上再乘行列式一的对角形变即可。

## 4. 两边先扣真单位平均，再求中心扭谱

在模 \(L=pT\) 的单位群上写 \(z=m\overline{ds}\)；固定 \(z\equiv r\bmod T\) 后，
\[
 z=r+T\lambda\pmod{pT},\qquad
 \lambda=y\bar X\in\Lambda_p:=\mathbb F_p\setminus\{-r\bar T\}.
\]
因 \(p\nmid b g\)，这里的 \(\bar T\) 存在。分子权正是 \(e_q(-AE z)=e_{p b}(-AE r)e_p(-Ag\lambda)\)。定义
\[
 (P_p c)(\lambda)=\sum_{\substack{(X,y)\ \text{如 (6)}\\ y\equiv\lambda X(p)}} c_{X,y},
 \quad (P_p^\circ c)(\lambda)=(P_p c)(\lambda)
                 -\frac1{p-1}\sum_{X,y} c_{X,y},\qquad \lambda\in\Lambda_p .
\]
右列同理。由于 \(|m|<p\) 且 \(m\ne0\)，被挖去点没有真实记录；\(p\nmid X\)，无穷远也没有。减去的常量是**严格的** \(p-1\) 点均值，不用 \(1/p\) 或 \(1/(p+1)\)。在 \(z\) 上这是到模 T 单位群的条件均值，等价于乘法特征的 \({\rm cond}\mid T\) 投影；在 L 稿 (3) 的 \(a\) 变量中 \(z=a z_0\)，乘单位仅重标单位类，投影不变。也可不经 \(\lambda\bmod g\) 的旧记号直接用 \(z\) 展开，L (4) 的 \(\lambda\) 提升已消在 D (6)，Parseval 归一为 \(1/(gP^2S^2\varphi(lq))\lesssim E/(C^2Q)\)，一致。

在原 (5) 同一配对中，令 \(\Pi\) 为这个条件均值，先投影两列、再乘原 \(e_q(-AE z)\)。低×全、全×低、低×低按加、加、减作容斥。逐个非负范数中才按 (5) 包络扩大；\(\Pi\) 的特征必有 \(k={\rm cond}/({\rm cond},l)\mid b\)，故 \(K\ll Q/U\)。同一实际 q 的不同 p 此处可按除数重数计。按大参数稿 §3 \(r=1\) 的证明（该处 r 是 \((A,q)\) 的除数，并非本稿的剩余类），把 \(A/(Q_0Q)\) 已算进两列各自平方，平方指数上界是
\[
 \max\left\{1-.664-\rho,\ f+\log_A K-.664,\
           (4\nu+3\sigma+f-1+\rho)/3-.664\right\}.
\]
在 \(.614\le\rho\le.664\) 上，低部三项分别至多 \(-.278,-.226438,-.059540\)，全部至多 \(.047562\)。所以三种扣项绝对费用均 \(\lesssim A^{-.005989}\)。这一步允许每一方向的有符号权不同，未把移位后的两列误作正交。

因此可把 (7) 改成中心矩阵 \(\mathcal K^\circ\)：对两边向量直接配对
\[
 \sum_p\omega_{p,b}e_{p b}(-AE r)\sum_{\lambda\in\Lambda_p}
       e_p(-Ag\lambda)(P_p^\circ c)(\lambda)
                            \overline{(P_p^\circ c')(\lambda)}.      \tag{8}
\]
此处实际成立的是**投影前后原和的差已付**，不是把 \(P_p c\) 当均匀列。

对每个 \(b,d_0,r\) 以 (6) 的系数向量配对 (8)。一种**尚未证明**的充分输入是，统一于保留的窗、模式、b 和 r，
\[
               \|\mathcal K^\circ\|_{\mathrm{op}}
                 \lesssim (U E/F)(Q_0/Q)\,A^{-\delta}.              \tag{9}
\]
因为固定 b，每端向量的平方范数合 \(d_0,r\) 只计每个原 \(d,s,m\) 一次，至多 \(\lesssim N S B/E\)。合 \(O(Q/U)\) 个 b 后，(5)、D (6) 的归一及 Cauchy 只费
\[
  \frac{A}{gP^2 S^2 Q_0 U}\frac{N S B}{E}\|\mathcal K^\circ\|_{\mathrm{op}}
      =\frac{F^2}{g}\frac Q{Q_0}\frac{\|\mathcal K^\circ\|_{\mathrm{op}}}{E U}.
\]
因此只需 (9) 的上述向量与参数的加权版本即可，不必逐点。随机矩阵若达到 \(\sqrt{U H}\)，相对 (9) 在 \(E=1,Q=Q_0\) 尚有 \((.274-.170138)/2-.047562=.004369\) 的指数余量；这仅是预算说明，绝非随机性假设。将 \(\Lambda_p\) 上均值为零的测试向量以零补至整张射影直线，其均值仍为零，模平方和不变；用 #567 §4 的 [实形变式（113′）](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/9c3fd3be19a20eff9ed9823fbd7aee599beef592/collab/dot/2026-12-16-first-box-handoff.md#L8056-L8069) 取对偶，\(\sum_p\|P_p^\circ c\|_2^2\lesssim ((UH+U^2)/U)\|c\|_2^2\lesssim U\|c\|_2^2\)，因为 (6) 是本原点的共同椭圆，模 p 的归一均值分母为 \(p+1\)。故对 (8) 只做 Cauchy 而丢掉调制，能得到 \(\|\mathcal K^\circ\|_{\rm op}\lesssim U\)，仍有 F。这不是完成原二素数支的证明。

---

# 31.16 真三素 XY：不排交叉素因子的四角层与交错的两族四矩

这是最小右素数作内列的 **XY** 方案。沿用《XY 合列的一素数图、共同表大筛及原 X 掩码》§§1–3、《真双素 XY 四角：一条合成的 Kloosterman 和与低乘积范围》（四角稿）的思路、《平方自由新层的跨层 Rankin 大筛》（跨层稿）(9)，及 Codex 5cde371d12f8a39f4681a1241292b40035bdb077 的 #283、#285、#287、#295、#351、#484 书面输入。本稿以原四角归一给一条谱界，结论见 (14)。**全长仍有正缺额**，不把谱界当作主项付款，不叠加 XW 的正平方或在别的核上作的截断。

## 1. 真正的同一张矩阵

在 \((x,y,z,\pi,\eta)=(.166098,.275288,.275554,.499582,.061696)\) 各 \(\pm.000010\)，\(w=1-x-y-z\)。真三素为 \(b=P Q_r R_p,\ A^{.166050}<P<Q_r<R_p\)，内列取最小的 \(P\sim T\)，外 \(\ell=Q_r R_p e\sim L\)，\(q=\pi+\eta,\ a=\log_A T\in[.166050,.166531]\)。记
\[
 N=XY,\quad M_{\rm left}=ZW,\quad F=N/L,\quad J=M_{\rm left}/L,
 \qquad S=T^2,\quad H=S/J,\quad N^2 J\asymp_{\log}AF .
\]
相应指数为 \(\nu=x+y,\ f=\nu+a-q,\ \iota=1-\nu-q+a,\ h_0=2a-\iota\)；\(\lesssim\) 容许任意小固定幂，所有端点至一致 \(o(1)\)。
\[
\begin{array}{c|rrrr}
 & f&\iota& h_0& h_0-a\\\hline
 \min&.046118&.163346&.168674&.002624\\
 \max&.046679&.163907&.169235&.002704
\end{array}
\]
特别 \(J<T<H\)，两处有严格幂余量。XY 稿 (2) 的分离、#484 换 Y 及 Rankin 尾不因重排最小右素数而改变：在原 b,e 分离时操作，\(p_*\le A^{.137649+o(1)}\)，仍有 \((P,\ell)=1\)，右列支集由原比较切成独立格。XY 稿第一方差只需 \(F\gg1,\ M_{\rm left}\gg L\)，以及已核的三个比较和中心预算，均在其宽端点内。

用 \(D\sim N\) 表示原 u，取 \((D,\ell)=1,\ 0\le Y_0<D,\ Dm_0+\ell Y_0=A\)。这是同一行的整数基点，\(m_0=(A-\ell Y_0)/D\) 未必在一个模 \(\ell\) 的标准区间。写
\[
 m_i=m_0-\ell i,\quad Y_i=Y_0+D i,\quad
 c=D+\ell g,\quad Z_{g,i}=g m_i-Y_i=Z_{g,0}-ci,\qquad
              c m_i-\ell Z_{g,i}=A .                               \tag{1}
\]
即把 XY 稿 (4) 的 g 反号；相应整数指标 \(|i|\ll_{\log} J,\ |g|\ll_{\log}F\)。原 X 素数、短 a 截断的类和实模式形成行权 \(a_{D,\ell,g}\)，与 i 无关且 \(\sum_g|a_{D,\ell,g}|^2\lesssim F\)。取原共同块使 \(c\asymp N>0\) 在整块上成立。令
\[
 B(z)=\sum_{t\sim T}\gamma_t(\mathbf1_{t\mid z}-1/t),\quad
 \mathsf M(g,i)=B(Z_{g,i}),
\]
各 t 均为不整除 A 的真素数，\(\gamma_t\) 是该共同模式中的有界权。按 XY 稿 (6)，原方差把 i 放大到上面整个窗后，用谱范数上界和 Cauchy，至多
\[
 F\sqrt{NL}\left(\sum_{D,\ell}\operatorname{tr}
                 ((\mathsf M\mathsf M^*)^2)\right)^{1/2}.
\]
原非空时 \((D,\ell)=1\)。按照四角稿 §1，令 \(J_1=3\lceil J A^\xi\rceil\)，\(\xi>0\) 任意充分小。扩行、扩列权都按半正定序作用于相应的 Gram，保持迹平方上界，故只需在
\[
 \mathcal T=\sum_{D,\ell}W_1(D/N)W_2(\ell/L)
   \sum_{g,g'\in I}\left|\sum_i\omega((i+Y_0/D)/J_1)
                 B(Z_{g,i})\overline{B(Z_{g',i})}\right|^2
                 \quad\text{对}\quad NL F^2 J^2                     \tag{2}
\]
上省固定幂，因为 \(NLJ\asymp_{\log}A\)。只留 \((D,\ell)=1\)，\(W_1,W_2,\omega\) 为光滑非负大权，前两者支于正紧区间，I 为 g 的共同区间。可用稍宽块使 \(c,c'=D+\ell g'\) 都在 N 的固定正常数倍内。i 的原权已经在这次正扩大之前处理。

## 2. 重复标记及简化的层

以下 \(h=g-g'\)。照四角稿去掉 \(g=g'\)、先删再恢复 \(c\mid A\) 或 \(c'\mid A\) 的行。明确地，\(Z_{g,i}\ne0\) 时所有 t 项绝对值合计 \(\lesssim1\)；若为零则 \(c\mid A\)，固定 \(\ell,g\) 限制 D 到除数种，每行至多一处零。两异行不能同列为零。以上归一代价
\[
 \lesssim (J_1/J)^2/F+T^4/(N F J^2)+(J_1+T)^2/(N J^2).
\]
其它行中用 \(s,t\) 标记 g 和 \(g'\) 两中心，另一对记 \(s',t'\)。只删 \(s\mid c,\ t\mid c'\) 及另一对的对应条件：相应中心只有常数 \(-1/s,-1/t\)，由 (1) 及 \(s,t\nmid A\)。**保留** \(t\mid c\) 和 \(s\mid c'\) 的可能。若 \(s=t\)，同 i 双命中会使 \(s\mid Ah\)，不可能。打开平方，若同一标记在两个 i 位置出现，固定一次真实命中及其真素因子，另一行有斜率单位，另一个 i 在长度 \(O(J_1)<T\) 内至多一处。其它只带均值者，同一标记有一次 \(1/T\) 或两次 \(1/T\) 和 \(O(T)\) 种选择。合计这些删项 \(\lesssim J_1+J_1^2/T\) 每行对。故可保留四枚互异；上述各项对 (2) 都有严格幂余量。

令
\[
 U=ss',\quad V=tt',\quad Q=UV,\quad C=cV,\quad
             b_1=st,\quad b_2=s't'.
\]
\(U,V,b_1,b_2\asymp S\)，只需 \((c,U)=(c',V)=1\)。在一个 i 和的两中心中，有限斜率频率取 \(a_1\bar c(s),a_2\overline{c'}(t)\)，均非零。令 \(k\equiv a_1t-a_2s\bmod st\)，于是 \((k,st)=1\)，反向唯一。置
\[
          z=\ell-c\bar h\bmod ct,\qquad
   B_1=\frac{Z_{g,0}+s A\,\overline{s z}^{\,(ct)}}{c}.              \tag{3}
\]
\(\bar h\) 只取模 t 的逆。因为 \(z\equiv\ell(c)\) 且 \(z\equiv-c'\bar h(t)\)，有 \((z,ct)=1\)。另有 \((s,ct)=1\)，故 (3) 的逆在 \(t\mid c\) 时仍存在。由 \(A+\ell Z_{g,0}=c m_0\)，\(B_1\) 是整数。逐项得
\[
 B_1\equiv Z_{g,0}\bar c\ (s),\qquad
 B_1 z\equiv (Z_{g,0}z+A)/c
       \equiv m_0-\bar h Z_{g,0}=-\bar h Z_{g',0}\ (t).
\]
故 \(B_1\equiv Z_{g',0}\overline{c'}(t)\)。这一步先在模 \(ct\) 上给足精度再除 c，绝非在模 t 上除 c。两有限相位之积为
\[
 e_{st}(k B_1)= e(k Z_{g,0}/(c st))\,e_{ct}(A k\overline{s z}).
\]
Poisson 中 \(i+Y_0/D\) 的实平移给 \(e(kY_0/(D st))\)，和首因子合为 \(e(A g k/(D c st))\)。两对同做，统一取
\(z=\ell-c\bar h\bmod cV\)，其中 \(\bar h\bmod V\)。因 \(C/(ct)=t'\)、\(C/(ct')=t\)，相减得到
\(e_C(A n\overline{U z})\)，\(n=k b_2-k' b_1\)，且 \((n,Q)=1,\ n\ne0\)。换 \(D=c-g\ell\)，对 \(\ell\) 作 Poisson，\((\ell,c)=(c',V)=1\) 正好是 \((z,C)=1\)。于是四异的式子为
\[
 \sum_{g,g'\in I,\ h\ne0}\sum_{s,t,s',t'}
 \frac{J_1^2\,\gamma_s\overline{\gamma_t\gamma_{s'}}\gamma_{t'}}{Q}
 \sum_{\substack{k,k'\in\mathbb Z\\(k,b_1)=(k',b_2)=1}}
 \widehat\omega(J_1 k/b_1)\overline{\widehat\omega(J_1 k'/b_2)}
 \sum_{(c,U)=1}\frac L{cV}\sum_m
 \widehat{\mathcal W}\left(\frac{m L}{cV}\right)
 e_V(m\bar h)\ S(A n\bar U,m;c V),                                  \tag{4}
\]
其中
\(\mathcal W(y)=W_1((c-g L y)/N)W_2(y)e(A g n/((c-gLy)c Q))\)；
\(S(x,y;r)=\sum_{z(r)}^* e_r(x\bar z+yz)\)。在 (4) 只取互异标记。因 **不要求** \((c,V)=1\)，两尖点的层正是平方自由 \(UV\)。\(m=0\) 用 \((A n,V)=1\) 及 \(\sum_{c\asymp N}(A n,c)/c\lesssim1\)，相对只费 \((J_1/J)^2 H^2/(N T^2)\)。置
\[
             M_*=F S,\qquad N_*=H S,\qquad
             \|A_*\|=F\sqrt S .
\]
具体取两 k 共用的双侧光滑截断 \(H'=H A^\xi\)，以 \(k/H',k'/H'\) 归一到固定紧支，恢复全实轴在此截断内进行。#351 可先按 \(H'\) 读，\(R'=S/H'\) 更短，后文各尺度替回 H 只损 \(A^{O(\xi)}\)。双帽分别截 \(|k|,|k'|\lesssim H\)，另有 \(|m|\lesssim M_*\)，实相位尺度至多常数至对数幂；导数可以另付 \(A^{O(\xi)}\) 或任意小幂。也可使 \(J_1\) 的扩张仅缩短 k 窗，配合后文每处 \(H\) 上限和统一小幂。

## 3. 一张表先合 h；连续谱、全纯及旧层

固定 g，按符号分 \(0<|m|\asymp M_1\lesssim M_*\)，写 \(\Lambda=M_1/M_*\)。在 (4) 先合 h：
\[
 \alpha_m=\sum_{g'\in I,\ g'\ne g}e_V(m\overline{g-g'}),\qquad
 \|\alpha\|_2^2\lesssim
      \min(F^2 M_1,\ F(M_1+F^2)).                                  \tag{5}
\]
分正负 h 后由 \(\bar h/V\equiv-\bar V/h+1/(Vh)\) 及 \(F^2\ll V\)，各组间距 \(\gtrsim F^{-2}\) 至对数，普通加性大筛即可。特别
\[
 \frac{\|\alpha\|_2}{F\sqrt S}\Lambda^{-\theta}
 \lesssim
 \min\{\sqrt{F\Lambda},\sqrt{\Lambda+F/S}\}\Lambda^{-\theta}
 =:\mathfrak A(\Lambda),\qquad \theta=7/64.                         \tag{6}
\]
此量全程 \(\lesssim1\)。令 \(\beta_n\) 为 (4) 的两帽在 \(n=k b_2-k'b_1\) 上合并的系数，先保留单位门。因 \(H\ll S\)，每 n 只有常数种重数。分 \(0<|n|\asymp N_1=\lambda N_*\) 时
\[
       \sum_{s,t,s',t'}\|\beta\|_2^2\lesssim T^4 H^2\lambda .        \tag{7}
\]
证明为四角稿 (5)：\(d=(k,k')\) 给 \(O(N_1/d)\) 个可能的非零 n，每条线的解数 \(\ll S d/\max(|k|,|k'|)\)，两素数乘积的重数有限，合 \(k,k'\) 即得。

以 #295 的归一，(4) 从 \(L/(cV)\) 提出的是 \(L\sqrt U\)。两尖点为互素分解 \(U,V\)，层 Q，见 #295 §1 及 #351 §§1、4 的同号异号归一。Kuznetsov 变换的自变量平方为 \(16\pi^2 A|n m|/(U(cV)^2)\asymp_{\log}\lambda\Lambda\)。可按 #287 §2 去掉高谱尾；留下的更小谱高只付任意小幂。连续、全纯和旧层先按 n 的大小和符号分块，以 \(\lambda,\Lambda\) 的损失 \((\lambda\Lambda)^{-\theta}\) 为上界。每块按 #295 / #351 的实参数分离，允许 \(\alpha,\beta\) 各乘光滑有界模式。对 \(A n\) 侧以层外 Hecke 关系
\[
 R_f(A n)=\sum_{v\mid(A,n)}\mu(v)\lambda_f(A/v)R_f(n/v)             \tag{8}
\]
处理，\(v\) 始终按 A 的除数计。\(R_f\) 用 #283 的归一；在尖点算子侧可换基，因正合因子算子酉且与层外 Hecke 交换。以下每个 \(M_1\) 块，目标为去掉 \(L\sqrt U\)、原几何权及外 g 以后，谱和按所有位置的绝对值合计至多
\[
                         \lesssim T^4 F\sqrt S\,H .                  \tag{9}
\]
* 全纯及连续谱的 \(|\lambda_f(A/v)|\lesssim1\)。两列原长 \(M_*,N_*\ll Q\)，普通谱大筛和 Cauchy 即得 (9) 乘 \(\mathfrak A(\Lambda)\)，因 (7) 的 \(\sqrt\lambda\) 吸收 \(\lambda^{-\theta}\)。只在 \(R_f(A n)\) 侧需要选层外本征基，不使用连续谱上的双符号尖点变换。
* Maaß 旧层。令本原层 \(Q_0=Q/D_0,\ D_0>1\)，故 \(D_0\gtrsim T\)。在不可约来源内两尖点间可先作酉基变换。按 #285 (6)，任意长度 X 的列 \(b\) 在这一旧层的谱平方至多
\[
       \lesssim \sum_{D_1\mid D_0}
        \left(\frac{D_1}{D_0}+\frac{X}{Q}\right)
                       \sum_{D_1\mid j}|b_j|^2 .
\]
这是对每个 \(D_1\) 缩到 \(X/D_1\) 后用本原层普通大筛。对 (8) 的 \(n/v\) 列因 \((n,Q)=1\) 只余 \(D_1=1\)，平方至多
\((T^{-1}+H/S)\|\beta\|_2^2\)。对 m 列只用 \(|\alpha_m|\lesssim F\) 及 \(\sum_{D_1\mid m}1\ll M_1/D_1\)（m 非零），平方除以 \(F^2 S\) 至多
\[
            \lesssim (M_1/S)(T^{-1}+F/S)\lesssim \Lambda F/T .
\]
用 (7)，以及 \(|\lambda_f(A/v)|\lesssim A^\theta\)，相对 (9) 至多
\[
 A^\theta\sqrt{(F/T)(T^{-1}+H/S)}\,\Lambda^{1/2-\theta}
           \lesssim A^{-.032244}\Lambda^{1/2-\theta}.               \tag{10}
\]
这里没有把旧层上 \(D_1\mid m\) 当作无代价换长。

## 4. 新层两份不同的四矩

以下只在平方自由本原 Maaß 谱。每个新形式是各正合因子算子的本征向量，相关号可在一整个谱项外取绝对值，首项权记 \(w_f=|R_f(1)|^2\)。每轮跨层先按共同奇偶性分组；同一层内有限个标记次序分别计。用位置和谱的测度
\[
           \mathbb E\,Z=T^{-4}\sum_{s,t,s',t'}\sum_f w_f Z .
\]
(8) 的固定指标由 #287 (5) 同一引理给 \(\mathbb E|\lambda_f(A/v)|^2\lesssim1\)，因为 \(Q\gg\sqrt A\)。将同时对 m 列用四矩、对 \(n/v\) 列用四矩，再用 Hölder 指数 \(2,4,4\)。这里 **两份四矩的固定素数对不同**，不是在两张独立位置表上假设乘积独立。

先说实权的次序。对每个非零 n 和 m 用两尖点公式，去高谱尾时可分 \(|n|\) 的块，但 **保留的新层 Maaß 先复原两个符号和所有大小**。在变换积分把几何变量换回 \(c/N\)，用共同 \(dc/c\)（c 此时为积分变量）。相对系数 \(m/M_1,n/N_*,s/T,t/T,s'/T,t'/T\) 等的实部分均可在紧区间 Fourier 分离，n 变量在含零的整实轴截断。两个符号的 \(\widehat\omega\) 保留原整轴光滑帽。其余 Bessel 核按 #351 (1) 取
\[
  Y=N_*/v,\qquad \epsilon_m=\operatorname{sgn}m,\qquad
           \Lambda_*=\frac{A N_*|m|}{U(cV)^2}\asymp_{\log}\Lambda .
\]
用 \(S(-x,y;C)=S(x,-y;C)\) 将负指标放于 n 一端；#351 §1 的共同奇偶性给出同一核，\(\epsilon_m<0\) 时可有一整个式子共同的奇偶号。现在对 \(n/v\) 用 #351；变换前后关于 \(\Lambda_*/\Lambda\) 等实参数各固定阶导数均可用 #351 (3) 的相同包络。因而能在估计前分离 \(m/M_1\) 和对偶整数方向的实模式。每个模式只容许依形式的标量在 **整个乘积之外**；各列的共同系数本身不依赖表示或变化的另一对素数。为保证这个次序，可先对 \(n/N_*\) 的普通光滑因子分离，再在 #351 变换后对频率尺度、\(\Lambda_*/\Lambda\) 及物理尺度分离。各次足够多阶分部积分给绝对可和的模式包络。下面的界均已在这种分离后写出；\(\Lambda^{-\theta}\) 只计一次。

### m 列

固定 \(V=t t'\) 及其次序，变 \(U=s s'\)，(5) 的表只依赖 V 及 g。跨层稿 (9) 在 \(k=2,\ P=T\) 的容量是 \(V T^4\asymp T^6=S^3\)。因 \(M_*^2=F^2 S^2\ll S^3\)，且 \(w_f\asymp Q^{-1}d_f^{-1}\)，得
\[
   \mathbb E\left|\sum_{|m|\asymp M_1}\alpha_m W(m/M_1)
                                 \lambda_f(|m|)\right|^4
                       \lesssim \|\alpha\|_{2,\rm bd}^4 ,
\]
右边指 (5) 的统一二范数上界的四次方。具体归一是每个 V 先得 \(T^6/T^4\)，再乘 \(O(T^2)\) 个 V 和 \(T^{-4}\)；没有多计固定素数位置。m 与层可有公因子。

### n 列：恢复全轴所添的项

在谱中只对 \(n\ne0\)，添回 \((k,b_1)>1\) 或 \((k',b_2)>1\) 的项，含单个 k 为零。这些项满足 \(p\mid n/v\) 对某个层素数 p，因为 \((v,Q)=1\)。每位置至多 \(O(H^2/T)\) 个，因 \(H>T\)。对一枚 p 的支，任意交叠按固定顺序计。平方自由新层有
\(\lambda_f(p n')=\pm p^{-1/2}\lambda_f(n')\)，所以所添的列可按原符号分 \(|n|\) dyadic 块后，用 #285 (5) 在单个层直接作四矩；除以 \(H^4\) 后至多
\[
      \lesssim \lambda^{-4\theta}
        \left(1+\frac{(N_*/T)^2}{Q}\right)T^{-4}
           \le \lambda^{-4\theta}(1+H^2/S)T^{-4}.                    \tag{11}
\]
这里已提出 \(\Lambda^{-\theta}\)，实际 \(\lambda\gtrsim1/N_*\)。取四次根后指数至多
\(\theta\log_A N_*+(h_0-a)/2-a<-.109\)，有充分余量。单独的 \(n=0\) 绝不添回，也不作为非零模式的实端点误差。

### n 列：换到另一对固定标记

在全 k 轴用 #351 (12)–(13)，其 \(s,s'\) 取这里的 \(b_1=st,b_2=s't'\)，\(S\) 取 \(T^2\)。令
\[
                 R=S/H=J,\qquad M_v=S R v .
\]
Poisson 非零频 \(0<|\ell_1|\lesssim R\) 均小于每个层素数，故 \((\ell_1,b_1)=1\)。精确的变换模为 \(b_1\)，而 \(Q/b_1=b_2\)；初始频率 \(\ell_1 v\bar b_2\bmod b_1\) 在 #351 (2) 变成 \(-\overline{\ell_1 v}\bmod b_1\)。此处用的是正合因子，不要求 \(b_1\) 为素数。变换的尖点算子 \(W_{b_2}\) 在新层只给共同本征号。于是 n 列除以 H、提出 \(\Lambda^{-\theta}\) 后，在 \(0<|j|\asymp D\lesssim M_v\) 上的权形如
\[
 \frac{\sqrt S}{M_v}\left(\frac{M_v}D\right)^\theta
 \sum_{0<|\ell_1|\lesssim R} w_{\ell_1} e_{b_1}(-j\overline{\ell_1 v})
                               W(j/D), \qquad |w_{\ell_1}|\lesssim1,
                                                                          \tag{12}
\]
其中 \(\ell_1/R\) 含正负号，固定模式下这些权均不依赖 \(b_2\)。零频 \(\ell_1=0\) 另有长度 \(M_v/S\)，系数上界 \((S/M_v)(M_v/(SD))^\theta\)，无扭转。

固定 **\(b_1\)**，变 **\(b_2\)**。现在又是跨层稿 (9) 的 \(S^3\) 容量。以 \(u=D/M_v\) 记，式 (12) 的四次均值的平方根至多
\[
 \lesssim \left(1+\frac D{S^{3/2}}\right)
   \frac S{M_v^2}u^{-2\theta}
                \min\{(D+S)R,\ D R^2\}\ \lesssim 1 .                \tag{13}
\]
第一界来自模 \(b_1\) 上互异逆元的完整正交和逐项界。第二界分两段：
* \(D\ge S\) 时为 \(\lesssim u^{1-2\theta}/v
                   +u^{2-2\theta} R/\sqrt S\)，而 \(R/\sqrt S=T/H<1\)。
  **任意 \(v\mid A\)** 均可，长对偶表带出的 v 已在第二项相消。
* \(D<S\) 时为 \(\lesssim u^{-2\theta}\min(1/(R v^2),u R/v)\)，
  两界交点 \(u=1/(R^2v)\)，最大值 \(\lesssim R^{-1+4\theta}v^{-2+2\theta}\le1\)。

零频置 \(w=D/(M_v/S)\lesssim1\)，同法得
\(\lesssim w^{1-2\theta}S/M_v+w^{2-2\theta}S^{-3/2}\)。所有块和 v 只损任意小幂。由 (11)–(13) 及 m 的四矩和固定 A 的二矩，Hölder 证明 (9) 乘 \(\mathfrak A(\Lambda)\) 也适用于新层。

## 5. 外归一与剩余高端

把 (9) 乘回 g 的 F、\(J_1^2/Q\)、\(L\sqrt U\)，以 (2) 的 \(NL F^2 J^2\) 除，得到每个 m 倍段的四异部分
\[
 \boxed{\quad
  \lesssim (J_1/J)^2 \frac{T^2 H}{N}
     \left\{\mathfrak A(\Lambda)
                   +A^{-.032244}\Lambda^{1/2-\theta}\right\}.
       \quad}                                                       \tag{14}
\]
全长的指数上端是 \(3a+q-1\le+.060891\)。这是相对正迹目标的 **上界缺额**，不是精度已达到正幂的节省。只算上端，(4) 若直接按 #295 作两列长度乘积，还会多 \((1+F H)^{1/2}\)，相应宽界为 \(+.168828\)。两界必须作用于 (4) 的同一真层、同一标记支集，不能由它们倒推另一种正平方的节省。

在 \(0<|m|\lesssim M_* A^{-.160}\) 时，(6) 的上界由
\(\Lambda^{1/2-\theta}+\sqrt{F/S}\,\Lambda^{-\theta}\) 给出。首项指数至多 \(-.0625\)，次项用 \(M_1\gtrsim1\) 为
\((f-2a)/2+\theta(f+2a)<-.101\)。故全部 n 和此 m 带在 (2) 中可省至少 .001（先取 \(\xi\) 及其余小损失足够小）；没有对 \(n\) 再选低乘积才调用 #351。未得此种余量的仍是长 m 的带符号四标记相关。

局部端点复算：用 \(10^{-6}\) 为单位，取 \(x=166098\pm10,\ y=275288\pm10,\ q=561278\pm20,\ a=166050,166531\) 的 16 个角点；f、\(\iota\)、\(h_0\) 如首节。下式逐行取最大，\(z\) 未进入：
~~~js
let R=[];
for(let x of [166088,166108]) for(let y of [275278,275298])
for(let q of [561258,561298]) for(let a of [166050,166531]){
 let n=x+y,f=n+a-q,h=n+a+q-1e6,j=2*a-h,t=7/64;
 R.push([4*a-n-f-2*j,2*a-n-2*j,2*h-n-2*a,
   t*1e6+(f-a+h-2*a)/2,
   t*(h+2*a)+(h-a)/2-a,
   3*a+q-1e6,3*a+q-1e6+(f+h)/2,
   (f-2*a)/2+t*(f+2*a)]);
}
console.log(R[0].map((_,j)=>Math.max(...R.map(x=>x[j]))));
~~~
八项依次为
\(-149575,-435998,-435998,-32244,-109917.09375,60891,168828,-101574.65625\)。

---

# 真双线性图：完整模表的中心与实际非零频率配对

沿 (173′)–(174′)，$J=RL,\ D_*=FL,\ H=R/L$，$\ell z-nY_0=A$。本稿回到 (185′) **删顶点以前**的原共同正平方，矩阵上先按 (174′) 删真零矩阵。没有从全异闭路的估计推测谱间隙。

## 1. 每一个实际模数的选择表

对每枚右素数 u，记
\[
 I_u=\{1\le i\le C_*F:u\nmid n+i\ell\},\quad
 f_u(i)=-(z+iY_0)\overline{(n+i\ell)}\pmod u,\quad
 \omega_u=|I_u|.
\]
因为 $u\nmid A$，极点不产生解，且 $f_u$ 在 $I_u$ 单射。允许 $u\mid\ell$，此时根本没有极点。定义完整表
\[
 \mu_u(b)=1_{b\in f_u(I_u)}-\omega_u/u\quad (b\in\mathbb Z/u).
\]
团截到共同 r 窗后，$K=K^{\rm av}+K^\#$，其中
\[
 K^{\rm av}(r,r')=\sum_{u\mid r'-r}\omega_u/u,\qquad
 K^\#(r,r')=\sum_{u\mid r'-r}\mu_u(r\bmod u).                       \tag{195'}
\]
均值扣的是**完整模表**，不是每个截短团自身的平均；$\omega_u$ 可依赖 u、矩阵及实际 i 窗。选择 $r$ 或 $r'$ 一端都相同。两项绝对行和均 $\lesssim FL$，因 (174′) 好矩阵上每点至多 $\lesssim F$ 个实际方向，每团 $\lesssim L$。剪去先前 (185′) 的坏点亦可按行和处理，但这里全窗可直接用 Fourier。

## 2. 真共同内表上的均匀项

固定矩阵、j 及共同实模式，写 $b_r=\mathcal B_{j,r}$，$\Phi(\theta)=\sum_r b_r\,{\rm e}(\theta r)$。有 $\|b\|_2^2\lesssim J$。分离实模式时 r 的权 $\lambda_r$ 可取一段上有界变差（允许小幂），故
\[
                 |\Phi(0)|\lesssim R .
\]
事实上每个 $s\nmid n+j\ell$ 的 $1_{s\mid Q(j,r)}-1/s$ 在完整一周期均值为零，任意区间和 $\ll1$，按分部求和；改 $1/s$ 为 $1/(s+1)$ 的总费用 $\lesssim J/R$。极点 $s\mid n+j\ell$ 按除数种，因 $n+j\ell\asymp N$，总费用也 $\lesssim J/R$。所以这里的 $O(R/J)$ 是相对**长度 J 的常量系数** $|\Phi(0)|/J$，不是相对某个可能极小的 $\|b\|_2$。

由有限 Fourier 和普通加性大筛，
\[
 \begin{split}
 \sum_{r,r'} b_r\overline b_{r'} K^{\rm av}(r,r')
 &=\sum_u\frac{\omega_u}{u^2}
           \sum_{a\bmod u}|\Phi(a/u)|^2 \\
 &\lesssim (F/R)|\Phi(0)|^2+(F/R^2)(J+R^2)\|b\|_2^2
 \lesssim F R+F J .                                                 \tag{196'}
 \end{split}
\]
只在第二项将 $\omega_u/u^2$ 取上界；非零 $a/u$ 既约、间距 $\gg R^{-2}$，b 不随 u、a 改变。相对每矩阵每 j 的预算 $FJL$，两项分别为 $L^{-2},L^{-1}$。$K^\#$ 的 $r'=r$ 项绝对值同样 $\lesssim FJ$。余下真项为
\[
 \sum_{\mathcal M,j,u}\sum_{\substack{0<|k|\lesssim L\\ h\bmod u,\ h\ne0}}
    c_{u,h}\sum_r {\rm e}_u(h r)b_r\overline b_{r+k u},
 \qquad
 c_{u,h}=\frac1u\sum_{i\in I_u}{\rm e}_u(-h f_u(i)).                \tag{197'}
\]
b 在窗外置零。此处位移与频率必须用同一 u；$c_{u,h}$ 的矩阵依赖仍是原来的。

## 3. 在同一权下只保留三素数互异的短频率

本节给 (197′) 另一精确余项。可在初始共同实模式中给 r 加光滑紧帽 $w(r/J)=\lambda_r$，固定阶导数 $\lesssim1$，因原帽快速衰减，先在截尾稍外光滑置零再分离；取超出尺度的任意小幂截断，余量任意负幂。若需处理硬窗，(196′)–(197′) 本身不依赖此光滑加强。

先在 b 中用 $\gamma_j w(r/J)\sum_{s:j\in I_s}\beta'_s(1_{r\equiv f_s(j)(s)}-1/s)$ 代替原表。差逐点 $\lesssim1/R$，由两图行和，带符号误差 $\lesssim FJL/R$。对 K 与 $K^{\rm av}$ 各自去掉 **该 u 的** $s=u$ 份额：在 K 的 u 平方内，对每个 i 除 $i=j$ 外相应团和大小 $\lesssim L/u$，$i=j$ 至多 $\lesssim L$，故误差表的正平方合 u 为 $\lesssim R L^2$。在 $K^{\rm av}$ 内把全部 u 个类求平方再乘 $\omega_u/u$，同样 $\lesssim R L^2$。两者原平方至多 $\lesssim FJL$，所以 Cauchy 后各自差额相对 $\lesssim F^{-1/2}$。没有把逐 u 异表直接送进 (196′) 的加性大筛。

接下来 b 在 u 上已去掉 $s=u$。在 $K^\#$ 中重新计入 $k=0$ 也只需 $\lesssim FJ$，由逐点有界及 $\sum_u|\mu_u(r)|\lesssim F$。再删去 $s=t$：当 $k\ne0$ 时，$s\ne u,\ 0<|k|<s$ 保证 s 不能在两端同时命中；单命中及常量乘积对 s 总计 $\lesssim1/R$，仍依赖 (174′) 的无真零保证。$k=0$ 同 s 合计 $\lesssim1$。故这一步相对 $\lesssim 1/R+1/L$。

对 $s\ne u,\ j\in I_s$ 定义
\[
 \Phi_{s,u,j}(a)=\frac{J\gamma_j\beta'_s}{s}
     \sum_{\substack{0<|m|\lesssim H\\m\equiv a s\pmod u}}
        {\rm e}_s(-m\bar u f_s(j))\
          \widehat w(-Jm/(us)) .                                    \tag{198'}
\]
这里 $\widehat w(t)=\int w(x){\rm e}(-tx)\,dx$。确实将 $1_{r\equiv f_s(j)(s)}-1/s$ 展成 $s^{-1}\sum_{d\ne0(s)}{\rm e}_s(d(f_s(j)-r))$，乘 $\mathrm e_u(ar)$ 后对 r 作 Poisson，得到 $m=as-du\bmod us$ 的整提升；因 $H\ll R$，零 m 不允许且每个非零 m 自动与 $us$ 互素。$a=0$ 时无有效频率。对固定 $s,u,a$ 至多一个 m，截尾如上。

由 $1_{r\equiv r'(u)}\mu_u(r)$ 的两变量有限 Fourier，(197′) 在上述已付款项之外等于
\[
 \boxed{\quad
 \sum_{\mathcal M,j,u}\frac1{u^2}
 \sum_{\substack{a,b\ne0\bmod u\\a\ne b}}
    \left(\sum_{i\in I_u}{\rm e}_u((b-a)f_u(i))\right)
 \sum_{\substack{s,t\ne u,\ s\ne t\\j\in I_s\cap I_t}}
       \Phi_{s,u,j}(a)\overline{\Phi_{t,u,j}(b)} .
 \quad}                                                            \tag{199'}
\]
符号来自取 $r,r'$ 频率分别 $a,-b$。$a=b$ 被完整模表减均精确去掉。若写出 (198′) 两份标签 m、m′，则 $a-b\equiv m\bar s-m'\bar t\pmod u$，这条非零频率和原 i,j 两个逆相位不能拆开。目标仍为 $A J F^2 L A^{-\epsilon}$；(199′) 本身未付。

---

# 真双线性图：短步子进程与关门双边图的四步连乘

沿 (185′)–(188′) 的删点后原图，$K_0=A^{.0195}$，$D_*=FL$，$J=RL$。记 $\lesssim$ 允许 $A^{o(1)}$，固定小余量可按母稿为截尾留出。下面的四步是**末两步解集的辅助图路径**，不是从母图任选四条边。只用真实行和、整除关系和高度；没有使用素数独立性或理想秩假设。

## 1. 任意短步子进程

固定母图保留点 r，固定 v 方向的一条团，写团点 $r'=b+v m$，$|m|\lesssim L,\ |b|\lesssim J$。则对任意正整数 h 和整数 a，
\[
 \#\{r':m\equiv a\pmod h,\ \sum_{u\ne v}T_u(r,r')\ne0\}
               \lesssim 1+K_0/h .                                   \tag{189'}
\]
若 $v\mid b-r$，如 (186′) 为空；若 $h>A^{.02795}$，步长已超过整窗，直接计数。否则令
\[
 w=\min(.00850,\ .02795-\log_A h)\ge0.
\]
按子进程的实际步数每 $A^w$ 项分一段，段数
$\lesssim 1+L/(h A^w)\lesssim1+K_0/h$。从每段的实际第一点起记
$r'-r=\delta'+vh y$，故 $|\delta'|\lesssim J,\ v\nmid\delta',\ 0\le y\le A^w$。由于 $h\ll R$，所计边的方向 $u\ne v$ 不整除 $vh$。取
$\alpha=-z_r/Y_r,\ \beta=-\delta'/(v h)$，则 $i\equiv\alpha,\ y\equiv\beta\pmod u$。

重复 (187′) 的盒，但系数界为 $A^{.19970-.04780a'-(w+.00002)b'}$，$0\le a'\le1,\ 0\le b'\le7$。抽屉的容量指数至少
$2.33568+56(.00850-w)$。清分母后的整数 $Y_r(vh)^7P(\alpha,\beta)$ 的绝对值指数至多
\[
 .19970+.5902+7(.22810-w),
\]
因为 $\log_A(vh)\le .200060+.02795-w$ 且 $\log_A J\le .22796$。在 $w=.00850$ 此值为 $2.32710<2.33568$，w 减小时差额只会增大。因此得非零 $P(X,Y)=U(Y)+X V(Y)$，在 $(\alpha,\beta)$ 为零，在每个解 $(i,y)$ 上由 $|P(i,y)|<u$ 与模 u 整除而严格为零。

$\beta$ 的既约分母仍含 v，故 $V(\beta)\ne0$ 的证明不变。若 $-U/V$ 非多项式，仍由 Bézout 与除数界逐段得 $\lesssim1$ 个 y。若 $-U/V=f\in\mathbb Q[Y]$，由 Gauss 引理，f 的系数共同分母整除 $\operatorname{content}(V)$：把 $f=f_0/d$ 写成正整数 d 与整系数 $f_0$，$(d,\operatorname{content}(f_0))=1$，则 $d\mid\operatorname{content}(V f_0)$。因此 $\alpha=f(\beta)$ 的既约分母去掉 v 的所有幂后至多
$\operatorname{content}(V) h^7\le A^{.15190+7(.02795)}<A^{.36}$，与 (185′) 矛盾。这也含常数情形；$V(y)=0$ 的固定个数例外逐点计。遂得 (189′)。

## 2. 末两步的真实闭合图

固定两个保留点 r,t，记 $\delta=t-r$。只计由不同方向 p,q 组成的两步 $r\to x\to t$，故
\[
                p k+q l=\delta,\quad x=r+pk=t-ql,\qquad
                     0<|k|,|l|\lesssim L .                         \tag{190'}
\]
p 在 r 的方向集，q 在 t 的方向集，各 $\lesssim F$ 种。必须 $\delta\ne0$ 且 $(pq,\delta)=1$：若 p 整除 $\delta$ 则 p 整除 l，不可能，q 同理。每对 p,q 至多一个解，因 $L\ll R$。把 p,q 看作左右两份顶点，(190′) 的实际解为边。用固定 $d_0=(k,l)\mid|\delta|$ 的一层，写
$k=d_0 a,\ l=d_0 b,\ \delta_0=\delta/d_0,\ L_0=L/d_0$。层数为除数级。每条边
\[
         a p+b q=\delta_0,\qquad (a,b)=1,\quad
         0<|a|,|b|\lesssim L_0 .
\]
下述路径从左右任意一边出发时，a,b 按出发端、到达端交换命名。

固定一端 P 和非零整数 W，$|W|\le A^{O(1)}$，则对每个 $H_0\ge1$ 由该端出发的边满足
\[
       \#\{(a,b): (|ab|,|W|)>H_0\}
                      \lesssim 1+K_0/H_0.                           \tag{191'}
\]
确实令 $a_0=(|a|,|W|),\ b_0=(|b|,|W|)$，互素且积 $>H_0$，除数种选择。因为 $a P+b Q=\delta_0$，$a\equiv0(a_0),\ a\equiv\delta_0\bar P(b_0)$；$P\gg|b|$ 保证逆元。这给实际团步长 $\pm d_0 a$ 一个模 $a_0 b_0$ 的类。固定 P 后 x 在 P 团且由另一端经异方向连到，故用 (189′)；每个 x 由另一非零差值唯一恢复 Q。若 P 在右端，团步长取负号，同证。

## 3. 双边图四步连乘

在一层记边数 E，两边顶点数各至多 $F_1\lesssim F$，$\Delta=E/(4F_1)$。逐次删掉度小于 $\Delta$ 的点及邻边，至多删 $2F_1\Delta=E/2$ 边。若 $\Delta$ 至多小幂结论显然。精确地，对任意充分小的固定 $\xi>0$，先只处理 $\Delta>A^{2\xi}$，取 $H_0=A^\xi(1+K_0/\Delta)$。从第一条有向边起逐次延长，每步取 W 为先前所有 $a_j b_j$ 的乘积，用 (191′) 剔掉的选择为 $o(\Delta)$。于是有 $\gg E\Delta^3$ 条四步辅助路径
\[
  P_0,P_1,P_2,P_3,P_4,\qquad
          a_iP_{i-1}+b_iP_i=\delta_0,\quad i=1,\ldots,4,
\]
其每步满足 $(|a_i b_i|,\prod_{j<i}|a_j b_j|)\le H_0$。不要求辅助路径的五个顶点互异；母图末两步方向不同已保证所有 $P_i\nmid\delta$。也不要求下式中的 c 非零。

逐次代入得
\[
 A_4 P_0-B_4 P_4+c\delta_0=0,\quad
 A_4=\prod_i a_i,\quad B_4=\prod_i b_i,\quad
 c=\sum_{i=1}^4(-1)^{4-i}\prod_{j<i}b_j\prod_{j>i}a_j.              \tag{192'}
\]
$A_4,B_4\ne0$，三系数至多 $\lesssim L_0^4$。令 $A_i,B_i$ 为对应前 i 项积；因 $(a_i,b_i)=1$，
\[
 (|A_i|,|B_i|)\ \mid\
 (|A_{i-1}|,|B_{i-1}|)\,
 (|a_i b_i|,|A_{i-1}B_{i-1}|).
\]
逐素数比较指数即得。故 (192′) 三系数的公因子至多 $H_0^3$。

固定 $P_0,P_4$。法向量 $(P_0,-P_4,\delta_0)$ 本原，即使 $P_0=P_4$ 仍由 $(P_0,\delta)=1$ 成立。其正交二维整数格的余体积为法向量长度 $\asymp\max(R,|\delta_0|)$。半径 $\lesssim L_0^4$ 内的**本原方向**个数至多
\[
 \lesssim 1+\frac{L_0^8}{\max(R,|\delta_0|)}
        \le 1+\frac{L^8}{\max(R,|\delta|)} .
\]
若没有两个线性独立的向量，只有一个方向；否则按二维逐次极小值或格基平行四边形计数即可。每方向至多 $O(H_0^3)$ 个可能的三系数。固定三系数后，按非零 $A_4,B_4$ 的有序整因子分解，所有 $a_i,b_i$ 只有除数种；由起点逐步恢复每个 $P_i$，不需除以 c。故
\[
 E\Delta^3\lesssim F_1^2 H_0^3
          \left(1+L^8/\max(R,|\delta|)\right).
\]
逐点先用 (189′) 有 $\Delta\lesssim K_0$。代入 $H_0$、令 $\xi$ 任意小、合并 $d_0$ 的除数种可能，得真实异方向两步数
\[
 \boxed{\quad C_2(r,t)\lesssim F(F K_0^3)^{1/7}
        \big(1+L^8/\max(R,|t-r|)\big)^{1/7} .\quad}                 \tag{193'}
\]

## 4. 回到所有方向互异的迹

对 $m=6,8$ 先选首点与前 $m-3$ 步，至多 $\lesssim J D_*^{m-3}$ 种。倒数第三步先选其方向，再要求该步终点与首点的差满足 $D\le|\delta|<2D$，$1\le D\lesssim J$。该步至多 $\lesssim F(1+D/R)$ 种。末两步直接用 (193′)，把此前方向的排除放宽，不放掉末两步实际团和方向不同。由
$L^8/J=L^7/R\lesssim A^{7(.02790)-.199815}<1$，
\[
  \frac{1+D/R}{L}\left(1+\frac{L^8}{\max(R,D)}\right)^{1/7}
                   \lesssim1
\]
（令 $D'=\max(D,R)$，用 $D'/J$ 和 $L^8/D'\le J/D'$）。合 dyadic 后
\[
 \boxed{\qquad
       \mathcal C_{m,m}\lesssim J D_*^{m-2} F(F K_0^3)^{1/7}.
                           \qquad}                                \tag{194'}
\]
$(F K_0^3)^{1/7}\lesssim A^{.015180}$，相对 (188′) 再省至少 $.00432$ 次幂。相对 $D_*^m$ 仍超出 $R(F K_0^3)^{1/7}/(F L)$，中心指数约 $+.14014$；即使另有理想秩 F 的增益也仍为 $+.09264$。此为全异闭路上界改进，不是原 (173′) 的支付。