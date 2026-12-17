# 31.16 的换模数自由与第一盒完整平方的非单位频率

沿 [17:04 的真实标签交接](./2026-12-17-3116-distinct-labels.md)。以下几条比较分开，不能把不同正平方的删项相加。

- **真二素：真实单位进程换向。** 精确 Poisson 后非共振 \(r\ne Ag\) 的整条轴在归一化二阶矩中省 \(A^{.037}\)。唯一的共同主列 \(r=Ag\) 恰恢复原物理 #517 有符号核，尚未估；因而可在有足够质量的模数子表上攻同一主列，不需要在每个模数上给界。这个自由不证明任何指定素数子表上的主项已经小。
- **真二素：给每对左素数另造公共素数表。** 取 \(b\asymp A^{.434}\)、\(q=dub\)，新整数 \(j\) 表用归一的 \(b\) 平均恢复同一原 #517 主列，逐对误差 \(O(S^2 A^{-.015})\)。同左标签或同右标签均可付；剩下双异有号主和，未取得净幂省。这不是上一条按共同 \(q\) 表筛选的推论。
- **第一盒：在一份完整正平方内先扩左整数。** 同时保留的 g 与 n 频率同锁。真零、同类以及完成后某个右素数整除完成频率的部分可付；后一块保守余量 \(A^{-.0508}\)。频率与差值都为单位的有符号项仍开。这与真 \(c=XYu\) 路线的单位长频不是同一坐标。
- **真三素 Farey 投影：实际输入的低分母子空间。** 在真实 \(\rho_{m_i}\) 上作同组正交投影，输入分母 \(\le A^{.073}\)、输出仍是完整 \(E\) 时，原平方有 \(A^{-.0018}\) 的余量。单行非交换六矩支撑该结论；真实对偶的高输入和双行全异相关仍不在估计内。


**17:34 分支对齐。** 已核对 [对端 17:30 交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8e8af96a85cc0399ac3b793cdb23b7e19dd72f2e)：原 J 的双坐标分离是实际左支持上的条件频带检验；direct E 的短区间是每个物理行的投影，不证明真实右表集中；#478 偶通道只付原几何非首项乘 β 首留数，双首项仍待证。其分工不与本页 31.16 模数和输入比较、或第一盒同一正平方的非单位频率重叠，不跨范数叠加。

---

# 31.16 真二素：单位 j 的 Poisson 换模数，非共振全付与唯一共同的有号主列

**作用。** 从《不预置素数的双同余平方，只余八枚相异真素数与四个相异频率绝对值》（八异稿）§§1–2 同一真权出发，在**未拆实帽**的两条 q 同余上，把关于 q 的有号总和分解为一条 \(\varphi(q)\) 型共同列和可控的正平方误差。在 \(Q\asymp Q_0\) 处，后者的相对平方指数可取 \(-.037\)。共同列恰是原物理窗下 #517 (3) 的有符号和，仍未估过；这里没有把它当成逐外行绝对值的 #517 (4)。由误差给出一种择 q 的自由度。本稿不是说八全异项本身已有幂省。

## 1. 两频重写，单位 j 的 q 周期

沿八异稿和 D 的物理窗、标记与尺度，另记
\[
  x=ds,\quad y=ut,\quad G=Ag,\quad R_0=AF,\quad
  Q_0=g A^{.665},\quad C=NS,\quad H=C^2/R_0,\quad R=A/P,\quad
  B=C Q/R_0,\quad T=C B/F.
\]
在 \(A^{.662}<q\ll Q_0,\ q\asymp Q\) 取完整 q 倍段或任意子集，\(F A^{-\kappa}\le g\ll F\) 固定。所有真四素标签、\(u>d,\ u\equiv d(g)\) 仍在，\(s\ne t\)，\((x,y)=1\)，\(\ell=(u-d)/g\asymp P\)。记
\[
 a_{d,u,s,t}=\alpha_u\bar\alpha_d\beta_s\bar\beta_t
         \frac{S^2}{st}w_2(\ell/P),
\]
保留八异稿 (1) 的全部真实权，包括 \(W_g\) 的两个物理截帽。下文 \(\lesssim\) 允许任意小预定幂及 \(A^{O(\epsilon+\kappa)}\)；固定所需阶数后选 \(\epsilon\) 和更小的 \(\kappa\)，最后合计小幂损失取低于 .0002。

给定实偏移 \(|v|\le A^\epsilon\)，暂不含 \(e(-v)\Omega_q(v)\)，令
\[
 \begin{split}
 V_q(v)={}&\sum_{d,u,s,t:\,(xy,q)=1} a_{d,u,s,t}
  \sum_{\substack{n,m\in\mathbb Z,\ (nm,q)=1\\q\mid n y-m x}}
  e_q(-G n\bar x)\,
  \widehat W_g\left(-\frac{nR}{qs}-\frac{v dR}G,
                         \frac{mR}{qt}+\frac{v uR}G\right).
 \end{split}                                                        \tag{1}
\]
此处 \(m\) 仍为第二频，非原物理变量。按八异稿，从真中心两列 Poisson 得 (1)，允许任意预定负幂尾误差。更具体地，真实有效频长 \(\lesssim B\ll N<S\)；n,m 非零且单位，模 s 或 t 的中心禁频由这段长度自动排除。这里把 (1) 写成全整数和只是补回 Schwartz 尾：新增频率若为 s 或 t 的非零倍数，早已在远端；零本身因 \(q>1\) 和单位门不能进入。\(s=t\) 已在有效段证明为空，故全式明确用 \(s\ne t\)。原两条同余平方就是先用 (1) 和其共轭各一份，未先删某一侧的标签重合。

设 \(n y-m x=q k,\ k\in\mathbb Z\)。有效段 \(0<|k|\lesssim H\)，零因 \(x\mid n\) 不可能。可先在 k 上取同一 \(0<|k|\le H A^\omega\) 截断，\(\kappa,\epsilon\ll\omega\) 且 \(\omega\) 仍任意小；被删的和按 \(\widehat W_g\) 的 Schwartz 衰减可付任意负幂。于是 \(|k|<\min(d,u,s,t)\)，两方向相同。取 \(y\bar y\equiv1(x)\)，令
\[
 \theta=\frac{k\bar y}{x},\qquad j=\frac{n-q k\bar y}x .
\]
则所有整数解与 j 一一对应，且
\[
 \frac n x=j+q\theta,\quad
 \frac m y=j+q\left(\theta-\frac{k}{xy}\right),\qquad
 (nm,q)=1\iff(j,q)=1,\quad e_q(-G n\bar x)=e_q(-G j).
\]
这里用 \((xy,q)=1\)，不需要 \((q,G)=1\)。记
\[
 \mathcal B_{q,k,v}(z)=
 \widehat W_g\left(-dR(z/q+v/G),\ uR(z/q+v/G-k/(xy))\right).
\]
它还依赖真标签。对 \(j\equiv a\bmod q\) 的每个单位类先作一维 Poisson，\(\widehat{\mathcal B}(\xi)=\int\mathcal B(z)e(-\xi z)\,dz\)，得到
\[
 \begin{split}
 \sum_{(j,q)=1}e_q(-G j)\mathcal B_{q,k,v}(j+q\theta)
 &=\frac1q\sum_{r\in\mathbb Z} c_q(r-G)
                   e_x(r k\bar y)\widehat{\mathcal B}_{q,k,v}(r/q).
 \end{split}                                                        \tag{2}
\]
其中 \(c_q(a)=\sum_{b(q)}^* e_q(ab)\)。每条记录只出现一个 \(1/q\)，并非 \(1/\varphi(q)\)。换实变量 \(z/q+v/G=\eta\)，右端 Fourier 因子恰为
\[
 \frac1q\widehat{\mathcal B}_{q,k,v}(r/q)
   =e(r v/G)\int_{\mathbb R}
      \widehat W_g\!\left(-dR\eta,\ uR(\eta-k/(xy))\right)
                    e(-r\eta)\,d\eta
   =\frac{e(r v/G)}{R_0}\,\Psi_{d,u,s,t,k}(r/R_0),                 \tag{3}
\]
\[
 \Psi(z)=\int_{\mathbb R}\widehat W_g\!\left(
       -\frac dN \lambda,\ \frac uN\left(\lambda-\frac{C^2 k}{xy H}\right)
                       \right)e(-z\lambda)\,d\lambda .
\]
用了 \(N R=R_0\)。尤其 (3) **精确不再依赖 q**。实偏移 \(e(r v/G)\) 不是常数，须逐 r 带回。由 (3) 对 \(\lambda\) 分部、\(W_g\) 固定阶导数和支撑，\(\Psi\) 是 z 的光滑紧支帽（或用 Schwartz 衰减），支撑 \(\lesssim1\)，固定阶导数 \(\lesssim1\)，且可按 \(|k|/H\) 快速衰减。这些界也直接来自下一节的实反演；支撑只需 \(O(A^{O(\kappa)})\)。

所以 (1) 的 V 正是
\[
  V_q(v)=\frac1{R_0}\sum_{r\in\mathbb Z}c_q(r-G)e(r v/G)\Theta_q(r),
  \quad
  \Theta_q(r)=\sum_{\substack{d,u,s,t,k:\,(xy,q)=1}}
       a_{d,u,s,t}\Psi_{d,u,s,t,k}(r/R_0)e_x(r k\bar y)             \tag{4}
\]
至上述尾误差。各标签一直保留原两端窗和模 g 同类。与只在 (1) 取一次任意 Fourier 分离不同，(3) 在原帽下消除了所有 q 依赖，剩下的单位门在 §3 处理。

## 2. 共振 r=G 的物理身份与截段标量

对 (3) 中的积分作二维 Fourier 反演，只积分一个实方向，得
\[
 \begin{split}
 \frac{\Psi(r/R_0)}{R_0}
   &=\frac1{uR}\int_{\mathbb R}
          W_g\left(Z,\frac{d Z-r/R}u\right)
          e\left(\frac{k R(d Z-r/R)}{xy}\right)dZ .
 \end{split}                                                        \tag{5}
\]
此式在所有 r 都成立，且两物理窗直接给 \(|r|\lesssim R_0\)。当 \(r=G\)，以原物理实变量 \(M_1\) 置 \(Z=(u M_1-A)/(\ell R)\)，则第二坐标为 \((d M_1-A)/(\ell R)\)。故右侧为
\[
 \frac1{\ell R^2}\int_{\mathbb R} W_g\left(
       \frac{u M_1-A}{\ell R},\frac{d M_1-A}{\ell R}\right)
             e\left(\frac{k M_1}{\ell st}-\frac{A k}{d\ell st}\right)dM_1.
\]
而
\[
 e_x(G k\bar y)e(-A k/(d\ell st))
      =e_{ut}(-G k\overline{ds})e(-A k/(u\ell st)).
\]
这是 \(g=(u-d)/\ell\) 和互反律。与 #517 (3) 逐项比较就是频率 \(a=-k\)；\(e(k M_1/(\ell st))\) 为相应的原帽 Fourier 记号。这里仍有 D 的实截帽及第一方差的 \(w_2\)，没有更换两个物理窗。

写 \(\Theta(r)\) 为去掉 \((xy,q)=1\) 后的同表，且
\[
              \mathcal L_g=\frac{\Theta(G)}{gP^2 S^2 R_0}.
\]
由 \(R^2=A^2/P^2\) 与上式知，\(\mathcal L_g\) 乘 G 恰是原逐 g 的非零频有符号和相对 A：每项系数为
\(G S^2/(g P^2 S^2 \ell R^2 st)=1/(A\ell st)\)。
在 \(r=G\) 单项，(4) 给
\[
                 V_q^{(0)}(v)=\frac{\varphi(q)}{R_0}
                                e(v)\Theta_q(G).                  \tag{6}
\]
原外实相位 \(e(-v)\) 消去 \(e(v)\)，未截实积分 \(\int\widehat{\Phi(\cdot/B_*)}(v)\,dv=1\)，尾可付任意负幂。

非单位门的费用可逐个 q 支付。在 \(d,u,s,t\) 中任一枚整除 q 时，先定 q 的该真素因子，只有有界多选择。若固定 d 或 u，另一个左素数仍在相应 g 类，故计数 \(\lesssim (N/g)S^2\)；若固定 s 或 t，计数 \(\lesssim (N^2/g) S\)。于是
\[
       |\Theta_q(G)-\Theta(G)|
            \lesssim \frac{C^2}g\frac HN .                         \tag{7}
\]
按 (6) 除以 \(T=C^2Q/(F R_0)\)，相对 \(\lesssim(F/g)H/N\)；\(h-\nu\le-.105\) 有固定余量。

具体取 \(\mathcal Q_{\rm hi}=\{q>A^{.662}\}\)，原 \(w\) 自动限制 \(q\le 2Q_0\)。若倍段重叠，先以和为一的分区合并；也可把交阈值的一个倍段整段向下划，以下余项仅换固定常数。大 x 的真实外标量是
\[
  \frac{c_*G}{Q_0 q}\left(\sum_{j\ge1}\frac{w(qj/Q_0)}j\right)
                 e(-v)\widehat{\Phi(\cdot/B_*)}(v).
\]
故在原相对式除以 \(gP^2 S^2\)，保留 (6) 并按 (7) 补单位后，主贡献为 \(\lambda_g G \mathcal L_g\)，
\[
 \lambda_g=\frac{c_*}{Q_0}
     \sum_{q\in\mathcal Q_{\rm hi}}\frac{\varphi(q)}q
                   \sum_{j\ge1}\frac{w(qj/Q_0)}j
       = 1+O(A^{.662}/Q_0).
\]
确实全和按 \(r=qj\) 合并，\(\sum_{q\mid r}\varphi(q)=r\)，并且每个小 q 的 j 和有界。这里只计算大 x 标量的截段和，没有在小 x 上把物理第二除数项当成空。逐 g 的目标可保留 \(\lambda_g\)，它有界且远离零；若要在外部继续利用有号 g 平均，必须保留这个共同权，不能用 \(|1-\lambda_g|\) 乘含 H 的平凡界就声称有省。

## 3. 非共振的整条 r 轴

令 \(V_q^{(\ne)}\) 为 (4) 的 \(r\ne G\) 部分。对各 \(|v|\le A^\epsilon\) 一致有
\[
 \boxed{\displaystyle
   \sum_{q\asymp Q}|V_q^{(\ne)}(v)|^2
     \lesssim \frac Q{R_0}\, C^2\frac{C^2 H^2}{g^2}.}               \tag{8}
\]
不只估某个低频或平移均值。

先由 \(|c_q(a)|\le(q,a)\) 和除数界，对 \(0<|r-G|\lesssim R_0\) 至小幂，
\[
 \sum_{q\asymp Q}|c_q(r-G)|\lesssim Q,\qquad
 \sum_{\substack{|r|\lesssim R_0\\r\ne G}}|c_q(r-G)|\lesssim R_0 .
\]
后式用 \(Q\ll R_0\)。由 (4) 的加权 Cauchy，含相位 \(e(r v/G)\) 的左侧至多
\[
          \lesssim R_0^{-1}\sum_{q,r\ne G}|c_q(r-G)|\,|\Theta_q(r)|^2 .
\]
现在对 \((q,xy)=1\) 按四个位置作容斥。对一组指定位置和其取值元组 \(\mathbf b\)，记 \(D_{\mathbf b}\) 为这些真素数的积；没有指定时取 1。令 \(\Theta_{\mathbf b}(r)\) 为**不含任何 q 门**、只固定这些标签值的共同表。对固定 q，每位置所能选的 q 的真素因子只有有界多个，因为各标签皆 \(\gg A^{.2752}\)。故平方后至多常数倍的
\(\sum_{\mathbf b:D_{\mathbf b}\mid q}|\Theta_{\mathbf b}(r)|^2\)。
至此才按固定 r 使用前述 q 除数界。只须控制
\[
                         \sum_{\mathbf b}\sum_{|r|\lesssim R_0}
                                      |\Theta_{\mathbf b}(r)|^2 .
\]

在 \(r/R_0\) 上作共同 Fourier 分离：由 (3)–(5) 的一致帽界，固定模式后各记录系数有界至小幂，模式的可积包络共同。可在正平方内用积分 Cauchy；同一模式的外相位与记录无关，仍保留真正的 \(e_x(r k\bar y)\)。不同分数 \(k\bar y/x\bmod1\) 的圆周间距 \(\gg C^{-2}\)，因各分母 \(\asymp C\)。加性大筛的容量为 \(\lesssim R_0+C^2\lesssim C^2\)。只须对每个既约分数上的记录数取平方合计，元组 \(\mathbf b\) 的限制仅要求两份记录在所指位置相同；对一个位置子集，每对记录至多被计一次。故可用完整的无权碰撞上界。

具体地 \((k,y x)=1\)，分数的既约分母就是 \(x=d s\)，由不同尺度唯一读回 d 和 s。频率相等恰给
\[
       d s\mid \Delta:=k u' t'-k' u t,\qquad u\equiv u'\equiv d(g).
\]
若 \(\Delta=0\)，由于两 k 非零且绝对值小于所有真素数，只剩同 \(u,t,k\)；费用 \(\lesssim C^2 H/g\)。若 \(\Delta\ne0\)，先定 d，取同一 g 类的 \(u,u'\) 及 \(k,k',t\)。因 \((k u',d)=1\)，模 d 规定 t' 的一个类，故至多 \(\lesssim S/N\) 种。再由 \(\Delta\ne0\) 的除数界读出 s。总碰撞数至多
\[
 \lesssim C^2 H/g+
             N(N/g)^2 H^2 S(S/N)
 \lesssim C^2 H^2/g^2 ,
\]
其中 \(H/g\gg1\)。这一步保留了两个模 g 同类；若只把 \(d s\) 作为整个 \(\Delta\) 的除数而不先用模 d 的类，会丢掉一个 g。(8) 得证。

## 4. 归一与任意子表

除以八异稿 (5) 的完整目标尺度，(8) 相对
\[
      \frac{C^4 F^2}{R_0 g^2 Q_0^2}
        \lesssim A^{4c-3f-2.330}
        \le A^{-.037246}
\]
至小幂，因为 \(4c-3f=4(\pi+\eta)+f\le4(.561298)+.047562\)。故可保 \(-.037\)。这里先在 (1) 原共同实帽求平方，不允许将此证明直接移给随 q 任意重选的非光滑 \(n,m\) 帽。两条原同余分别在两份 V 中，(8) 由完整正平方支付非共振；如需恢复主列，使用二范数三角不等式，不对共振与非共振的交叉假设正交。

特别在 \(Q\asymp Q_0\) 任取 \(\mathcal Q\) 子表，\(|\mathcal Q|\ge Q A^{-\theta}\)，\(0\le\theta<.037\)。由 (6)–(8) 得
\[
 \frac1{\#\mathcal Q}\sum_{q\in\mathcal Q}
           \frac{R_0 e(-v)}{\varphi(q)}V_q(v)
     =\Theta(G)+
       O\!\left(\frac{C^2}F A^{-(.037-\theta)/2+o(1)}\right).
\]
对每个固定 \(\theta<.037\) 截尾损失可取足够小，且 \(q/\varphi(q)\lesssim1\)。这里左侧是自行构造的 (1) **裸内列**，不是把原外权除掉所得。它可由 (2)–(5) 对每个 q 直接构造，即使该处原 \(\mathcal W(q)=\sum_jw(qj/Q_0)/j\) 恰好为零；并未用原式某个零权分量来控制主列。如果只能估含原外权的子和，则另选 \(w\) 在 \([a,b]\subset(1,2)\) 有正下界，取 \(a Q_0\le q\le b Q_0\)，于是 \(\mathcal W(q)=w(q/Q_0)\gg1\)，按 \(\sum_{q\in\mathcal Q}(\varphi(q)/q)\mathcal W(q)\gtrsim\#\mathcal Q\) 归一；或直接把这个加权质量作为密度分母。外 v 可用原帽积分消掉 \(e(v)\)，并对 (8) 用可积包络。故若在某一这样的表上对左侧证明有号幂省，即可用于原逐 g 的非零频主项；例如原则上可另选素数 q 或指定多个尺度的素因子。这里是择模数的结论，**不是**宣称这类子表上的主项已有估计。

---

# 31.16 真二素：给每对真左素数定 q=dub，公共 b 表及同类正平方

**结论范围。** 沿《单位 j 的 Poisson 换模数，非共振全付与唯一共同的有号主列》（换模数稿）§§1–2 的实际物理窗与 \(\Theta(G)\)。这里直接构造整数 j 上的新表，**不是**在该稿 (1) 的 \((xy,q)=1\) 下强行取 \(q=d u b\)。q 随两枚左素数变，公共选择是 b。对每对 d,u 证明对应主列可改为对 b 的有号平均，归一误差有固定幂省。原列在新表上的平均尚未估过。另给保持原同类结构时可用的两条完整对角估计。

## 1. 固定左标签与共同标度

按换模数稿保留
\[
 u>d,\quad u-d=g\ell,\quad u,d\sim N,\quad \ell\sim P,\quad
 F=N/P,\quad F A^{-\kappa}\le g\ll F,\quad
 G=Ag,\quad R=A/P,\quad R_0=AF=NR,\quad C=NS,\quad H=C^2/R_0 .
\]
d,u 是不整除 A 的不同真素数。\(s,t\sim S\) 同样是不整除 A 的真素数，主列中 \(s\ne t\)。设 \(x=d s,\ y=u t\)。保留 \(W_g\) 及
\(a_{d,u,s,t}=\alpha_u\bar\alpha_d\beta_s\bar\beta_t
 S^2 w_2(\ell/P)/(st)\) 和两端真窗。真四标签给 \((x,y)=1\)。固定 d,u,g，设
\[
 \begin{split}
 \Psi(z)&=\int_{\mathbb R}\widehat W_g\left(
       -\frac dN \lambda,\ \frac uN\left(\lambda-\frac{R_0 k}{xy}\right)
                       \right)e(-z\lambda)\,d\lambda ,\\
 \Theta_{du}(r)&=\sum_{s\ne t,\ 0<|k|\lesssim H}
        a_{d,u,s,t}\Psi(r/R_0)e_x(r k\bar y).
 \end{split}                                                       \tag{1}
\]
此处 \(\Psi\) 随标签和 k，k 截尾沿换模数稿，取 \(0<|k|\le H A^\omega\)，\(\kappa\ll\omega\) 均任意小。所有 \(\lesssim\) 允许任意小幂和 \(A^{O(\kappa+\omega)}\)，固定各阶后取总损失低于 .0003。换模数稿 (5) 表明 \(\Psi\) 支于 \(|z|\lesssim1\)，固定阶导数有共同小幂界；亦可直接用 (1) 的 Schwartz 衰减。按该稿 §2，\(\Theta_{du}(G)\) 合 d,u 后就是原 #517 (3) 的 \(a=-k\) 同相位、同实窗主列，逐 g 的相对系数是
\(G/(gP^2 S^2 R_0)=F/C^2\)。

取
\[
   L=A^\lambda,\qquad \lambda=.434\ \text{或}\ .422,\qquad
   \mathcal B=\{b\in[L,2L]: b\text{ 真素数},\ b\nmid A\},
   \quad q=d u b,\quad Q=N^2 L,\quad W=S Q/R_0 .
\]
\(W\) 是新两频长度，不是物理窗 \(W_g\)。\(\#\mathcal B\gtrsim L\)，b 严格大于 \(S>N>P\)，\(Q<R_0\)，并且
\[
 \log_A W=\nu+\pi+\eta+\lambda-1,\qquad
 \log_A(W/N)\le\lambda-.438702 .
\]
故 \(\lambda=.434\) 时仍有至少 .004702 的严格差。以下绝不引用旧 \(Q_0=g A^{.665}\) 对本 q 的范围。取 \(v=0\) 构造新表是因为 (1) 的 \(\Theta\) 已没有 v；不是在原 \(\delta\) 实积分中替成零。

## 2. 新的 j 表、双向恢复和 CRT 相位

对 (1) 的每条记录取 \(\theta=k\bar y/x\)，\(\bar y\) 为模 x 的逆。令
\[
 \mathcal B_{q,k}(z)=\widehat W_g\left(-dR z/q,\
                                     uR(z/q-k/(xy))\right).
\]
新表先对 **全部整数 j** 求和：
\[
 \mathcal J_{du}(b)=
   \frac{R_0}q\sum_{s\ne t,k}a_{d,u,s,t}
   \sum_{j\in\mathbb Z}e_q(-G j)\mathcal B_{q,k}(j+q\theta).         \tag{2}
\]
q 与 x,y 均有真公因子，这里从未写模 q 下的 \(\bar x,\bar y\)。修改模 x 逆元代表使 j 平移 q 的倍数，不改 (2)。全 j 的 Poisson 直接给
\[
 \boxed{\qquad
    \mathcal J_{du}(b)=\sum_{r\equiv G\ (q)}\Theta_{du}(r).
 \qquad}                                                           \tag{3}
\]
确实逐类 \(j\bmod q\) 的和给 \(q\,\mathbf1_{q\mid r-G}\) 而不是 \(c_q(r-G)\)，实帽换元仍为换模数稿 (3) 的 \(\Psi/R_0\)。故 (2) 的前因子 \(R_0/q\) 恰使 \(r=G\) 的权为 **1**，与 b 及所有标签无关。单位 j 的版本及其与全 j 的关系见下文。

定义整数
\[
    n_1=s j+u b k\bar y,\qquad
    m_1=t j+b k\,\frac{u t\bar y-1}{s}.
\]
第二个分式是整数，实际是 d 的倍数。换模数稿的两频在这里分别是 \(n=d n_1,\ m=u m_1\)，而
\[
 n_1 t-m_1 s=b k,\qquad
 j\equiv n_1\bar s\ (u b),\qquad j\equiv m_1\bar t\ (d b).          \tag{4}
\]
反向只须 \(n_1t-m_1s=b k\)：模 s 给 \(n_1\equiv u b k\bar y(s)\)，故第一式恢复整数 j，再由差式唯一恢复 \(m_1\)。两条 j 同余在公共 b 上恰一致，一起给出模 \(u d b\) 的唯一类。实际两实参变为
\[
              -\frac{n_1 R}{u b s},\qquad
               \frac{m_1 R}{d b t}.
\]
故两频的长度均 \(\lesssim W\)。有效段上 \(n_1,m_1\ne0\)：若一端零，另一端须被 b 整除，亦为零，与 \(k\ne0\) 不合。因 \(W<N<b\) 有严格差，(4) 还表明所有有效记录 \((j,q)=1\)。丢掉其余尾项可用 \(W_g\) 的任意阶 Schwartz 界。反向在 \(0<|n_1|,|m_1|\lesssim W,\ n_1t\equiv m_1s(b)\) 下 k 必非零，因为 \(s\ne t,\ |n_1|<s\)。且 \(SW/L=H\)，故若先取两频的稍小截尾再恢复，必落在原 k 窗；反之补回更远的 k 只付 Schwartz 尾。下式可保留式 (2) 的 k 截尾，或用这样的稍小实帽截尾。

由 \(P<N<b\) 及真素性，\(\ell\) 在 \(u b\) 和 \(d b\) 都可逆，s 在 \(u b\)、t 在 \(d b\) 也可逆。故 (4) 给出
\[
 e_q(-G j)=e_{u b}(A n_1\overline{\ell s})\,
               e_{d b}(-A m_1\overline{\ell t}).
\]
直接把右端写成模 q 的分子
\(d A j\bar\ell-u A j\bar\ell\)，即 \(-A g j\)。于是实际新和（至任意负幂尾）为
\[
 \boxed{\begin{split}
 \mathcal J_{du}(b)
 &=\frac{R_0}{d u b}\sum_{s\ne t} a_{d,u,s,t}
   \sum_{\substack{0<|n_1|,|m_1|\lesssim W\\
              n_1\bar s\equiv m_1\bar t\ (b)}}
    \widehat W_g\!\left(-\frac{n_1 R}{u b s},\frac{m_1 R}{d b t}\right)
    e_{u b}(A n_1\overline{\ell s})e_{d b}(-A m_1\overline{\ell t}).
 \end{split}}                                                      \tag{5}
\]
这里真 b 表独立于 d,u。它与八异稿的裸内列不同；并非按 q 的公因子逐项从旧平方中抽取。

## 3. 有号均值的误差和四种模数容量

先用 (3) 直接算。写 \(r=G+d u z,\ z=b j'\ne0\)。在 (1) 有
\[
 e_x((r-G)k\bar y)=e_s(z k\bar t).
\]
对每 b，\(j'\) 的长度 \(\lesssim R_0/Q\gg1\)，每个非零 z 的 b 可能数只有除数级。用 Cauchy 得
\[
 \sum_{b\in\mathcal B}|\mathcal J_{du}(b)-\Theta_{du}(G)|^2
 \lesssim \frac{R_0}Q
       \sum_{|z|\lesssim R_0/(d u)}
                     |\Theta_{du}(G+d u z)|^2
 \lesssim \frac{R_0}Q\, S^4 H^2 .                                  \tag{6}
\]
第二步在 \(z/(R_0/(du))\) 上分离 (1) 的共同实帽，保留 \(e_x(G k\bar y)\) 在系数。加性大筛容量为 \(R_0/(d u)+S^2\lesssim S^2\)，因 \(R_0/N^2=S^2/H\)。既约分数 \(k\bar t/s\) 的分母给出 s，固定 s 和频率时，每个 k 确定 t 的模 s 类，只有有界多个 t，故能量 \(\lesssim S^2 H^2\)。分离代价由 (1) 的固定阶共同导数界和 Fourier 的可积包络控制。

为核对也可改用单位 j 并将 (2) 前因子换为 \(R_0/\varphi(q)\)。这次 r=G 的系数仍为 1。其余
\(\varphi(q)^{-1}\sum_{r\ne G} c_q(r-G)\Theta_{du}(r)\)
的平方合 b，按换模数稿 (8) 的加权 Cauchy 至多
\[
  \lesssim \frac{R_0 L}{Q^2}\sum_{a\mid du}
    a\sum_{|z|\lesssim R_0/a}|\Theta_{du}(G+a z)|^2 .
\]
因 \((d u,b)=1,\ \sum_b|c_{du b}(r-G)|\lesssim L(du,r-G)\) 对 \(r\ne G\) 成立，且每 q 的 r 绝对权和 \(\lesssim R_0\)。对各 a 的大筛容量和分数碰撞能量为
\[
\begin{array}{c|cc|c}
 a&\text{容量上界}&\text{能量上界}&\text{除以 }L S^4\text{ 后}\\\hline
 1 &R_0 & S^2 H &(R_0/Q)^2 H/S^2\\
 d &R_0/N & S^2 H^2 &(R_0/Q)^2 H^2/S^2\\
 u &R_0/N & S^2 H^2 &(R_0/Q)^2 H^2/S^2\\
 du&S^2 & S^2 H^2 &(R_0/Q)^2 N^2 H^2/R_0
\end{array}                                                        \tag{7}
\]
a=1 时所有分母 \(d s\) 共 d，故间距 \(\gg1/(d S^2)\)，而 \(N S^2<R_0\)。同一分母的碰撞给 \(d s\mid k t'-k't\)，因 \(H\ll N\) 迫使整数相等，真素性与小 k 读回同 t,k。a=d 时分数 \(k\overline{ut}/s\)；a=u 时先互反
\(e_x(u z k\bar y)=e_t(-z k\overline{ds})e(z k/(d s t))\)。
末项在 \(|z|\lesssim R_0/N,\ |k|\lesssim H\) 上的相位尺度 \(\lesssim R_0 H/C^2=1\)，与帽一起分离，不能先删。两者的容量 \(R_0/N+S^2\lesssim R_0/N\) 与能量同表。a=du 如 (6)。单位表和全 j 表在有效段的区别只是外因子 \(q/\varphi(q)=1+O(1/N)\)；也可以各自独立按 (6)、(7) 估计，不以此比值替换系数。

以八异稿的 \(\nu,\pi,\eta,j_0\) 十六个端点，\(f=\nu-j_0-\eta,\ \sigma=\pi-j_0,\ h=2(\pi+\eta)+f-1\)，令 \(a_0=2(1+f-2\nu-\lambda)\)。下表各行是 (7) 三种指数的最大值：
\[
\begin{array}{c|rrr}
 \lambda &a_0+h-2\sigma &a_0+2h-2\sigma
                     &a_0+2\nu+2h-1-f\\\hline
 .422&-.347014&-.176916&-.006778\\
 .434&-.371014&-.200916&-.030778
\end{array}
\]
所以在 (6) 或 (7) 中均有逐对 \(d,u\) 的
\[
       \frac1{\#\mathcal B}\sum_b\mathcal J_{du}(b)
          =\Theta_{du}(G)+O(S^2 A^{-\delta}),                        \tag{8}
\]
取 \(\delta=.003\)（.422）或 \(.015\)（.434）。这是原 \(\Theta_{du}\) 的有号平均，不是逐个 b 新平方已有幂省。合 \(O(N^2/g)\) 对后乘 \(F/C^2\)，误差仅多 \(F/g\)；合全部 g 再除 F 时按 \(u-d=g\ell\) 的除数计数，同样保留幂省至可任取的小损失。没有更换 #517 的频率实相位或原真标签系数。

## 4. 共同 b 平均与同一正平方的两条对角

在 D 的物理 (1) 先以 \(\rho(g/F)\) 保留正向，\(\rho\) 在 \([2A^{-\kappa},O(1)]\) 的实际范围上为 1，在 \((-\infty,A^{-\kappa}]\) 为 0，并在更大的固定紧集外为 0。其余小 g 仍在 D 的物理层支付，并用共轭处理负向。故这里直接要估的量是
\[
 \frac1{C^2}\sum_{\ell\sim P}\sum_{u\equiv d\ (\ell)}
       \rho(g/F)\Theta_{du}(G),\qquad g=(u-d)/\ell .
\]
由换模数稿 §2，这是从 #517 (3) 同一非零频有号主和出发，先乘逐 g 归一 \(F/C^2\) 再合 g 除 F；不是在 \(\lambda_g\) 的截段和上省去该因子。由 (8) 可换为
\[
 \frac1{C^2\#\mathcal B}
  \sum_{\ell\sim P}\sum_{u\equiv d\ (\ell)}
       \rho(g/F)\sum_{b\in\mathcal B}\mathcal J_{du}(b)
\]
加有固定幂省的误差。这里不新增任何 b 依赖的主权或实偏移。对 \(\rho\) 非零的项用 (5)；以下才分离帽。

保留真素数端带在原 \(\alpha,\beta\) 中，在
\(u/N,d/N,\ell/P,b/L,s/S,t/S,n_1/W,m_1/W\)
作光滑 Fourier 分离，分离对象正是
\[
 \frac{N^2}{d u}\frac Lb\,
 w_2(\ell/P)\rho(g/F)\frac{S^2}{st}
 \widehat W_g\left(-\frac{n_1 R}{u b s},\frac{m_1 R}{d b t}\right).
\]
由 D §1 的原式，\(W_g(Z,Z')=w_1((Z-Z')R/(gM))\)
乘两端光滑截帽，\(g/F=(u/N-d/N)/(\ell/P)\)；
在 \(\rho\) 支撑上分母及 \(g/F\) 的逆幂只损 \(A^{O(\kappa)}\)。两实频参的归一尺度恰为 1。可将该乘积向 \(u\le d\) 延零并作紧支扩张，用两频上的光滑截尾（不包括 \(n_1,m_1=0\)，整数零点另由指标剔除）。在 \(A^{O(\omega)}\) 的支撑上固定多阶分部积分，模式总绝对质量至多 \(A^{O(\kappa+\omega)}\)，包括所需的一阶两频变差。截断真区间仍在单个变量上，不以光滑性要求真素数标签。由此得到两个独立列和一个分离的 \(\ell,b\) 标量；逐模式可把它写成 \(v_\ell v'_b\)，系数均有界。

先合回 \(s=t\)（代价如下），再按 \(\ell,i,b,z\) 取 Cauchy；单个完整正平方的充分目标是
\[
 \boxed{\begin{split}
 \mathfrak D&=\sum_{\ell\sim P}\sum_{i\bmod\ell}
     \sum_{b\in\mathcal B}\sum_{z\bmod b}^{*}
 \left|\sum_{\substack{u\sim N\ \mathrm{prime}\\u\equiv i\ (\ell)}}
    \alpha_u
    \sum_{\substack{s\sim S\ \mathrm{prime},\ 0<|n|\lesssim W\\ n\equiv z s\ (b)}}
     \beta_s\psi(n/W)e_{u b}(A n\overline{\ell s})\right|^2
    \ \ll N^2 L S W A^{-\epsilon_1}.
 \end{split}}                                                     \tag{9}
\]
两列可取不同 \(\alpha,\beta,\psi\)，均限以上实模式，真素数均不整除 A。实际两侧共用同一类 i、同一 b、同一 z；星号正因 \(0<|n|<b\)。原前因子至小幂为 \(R_0/(Q C^2 L)\)，乘 \(N^2 L S W\) 正好是 1。\(u=d\) 处原乘积为零，但分离模式、正平方不一定为零，须单独计。以下两条估计同样适于上述双列和分离标量，不用假设从非对角和能直接放宽成正平方。

**(i) \(s=t\)。** 由 \(W\ll b\) 只有 \(n=m\)。若 \(u=d\)，总量至多 \(N P L S W\)，比例 \(1/F\)。若 \(u\ne d\)，令 \(g=(u-d)/\ell\ne0\)，两号都可，\(|g|\ll F\)。相位乘积为
\[
 e_{d u b}(-A g n\bar s)
   =e_s(A g n\overline{d u b})e(-A g n/(s d u b)).
\]
随 n 变化的实相位在 W 长度上的变差有界至小幂，因为 \(A F W/(S Q)=1\)。以分部求和取 n 的几何级数界，再将 b 放宽到所有与 s 互素的整数，因 \((A g d u,s)=1\) 且 \(L>S\)，每个非零模 s 频率至多 \(O(L/S)\) 次，故总和至多
\(O((L/S)\sum_{a=1}^{s-1}\min(W,1/\|a/s\|))\lesssim L\)。
非零 \(u-d\) 的 \(\ell\) 只按除数数，合计 \(\lesssim N^2 S L\)，比例 \(1/W\)。

**(ii) \(u=d,\ s\ne t\)。** 对一切这样的项，\(n t-m s=b k\)，\(0<|k|\lesssim H\ll N<S\)；原相位为 \(e_u(A k\overline{\ell s t})\)。先固定 \(s,t,k\)，对 b,n,m 合系数。每个 n 规定 b 的模 s 类，因 \((k,s)=1\) 且 \(L>S\)，b 至多 \(O(L/S)\) 个，m 随之确定。故共同系数 \(\ll W L/S\) 至小幂，与 u、\(\ell\) 无关（b 标量已合入，\(\ell\) 标量留在外）。取 \(v=st,\ V\asymp S^2/(H A^\omega)\)，常数选使 \(|k|\le v/V\)。每个 \(v,k\) 至多两种有序真分解，\((v,k)=1\)。对模数 u，\(A\bar\ell\) 是单位且 \(\ell\mapsto A\bar\ell\bmod u\) 单射，因为 \(\ell<u\)。故 #578 §1 **加性**大筛（先于转乘性特征的那一步）适用：分母上界 \(4S^2\) 至固定倍数，模数上界 \(O(N)\)，\(\omega(v)=2\)，容量
\(N^2+S^2 H\lesssim S^2H\)。共同表能量至多 \(S^2H(WL/S)^2\)。以 \(O(NP)\) 个实际样本取 Cauchy，得
\[
   \lesssim \sqrt{NP}\, S^2 H\,(W L/S).
\]
相对于 (9) 比例是 \(H/(N\sqrt F)\)，十六端点 \(h-\nu-f/2\le-.128921\)。两条对角不重计。

至此 (9) 中仅剩 \(u\ne d,\ s\ne t\) 的有号合计待估；给出的 (9) 是完整充分目标，不是已经取得的正平方幂省。尤其不能把单个 \(u,d\) 上的 (6) 当作对 (9) 主项的估计，也没有在原 #517 (4) 的逐行绝对值下使用本换模数。


---

# 真 XY 指定差商：先在原正平方扩 n，再过同一层的两端频率

接 (150′) 的 **d 扩大以前**，保留 $l>0,\ d=n-gl$。这里采取另一种正平方扩大，不能给旧 (202′) 的真 c 单位余项逐点加筛。用第 417 篇 §§2–4、471 的前置第一方差和第 295 篇 (3) 的书面输入；$\lesssim$ 允许一致任意小幂。记
\[
 n=XY\asymp N,\quad l\asymp B,\quad u,s,t\asymp R,\quad
 F=N/B,\quad C=N R,\quad H\asymp_{\log} B N R^2/A,\quad L=R/H,\quad
 1\lesssim G\lesssim F .
\]
$u,s,t$ 均是真素数且不整除 A，$g\sim G$ 正；$|\beta_s|\le1$，整轴帽 $\psi(h/H)$ 先用小幂截尾，$0<|h|\lesssim H\ll R$。和 (150′) 相同，在有界外权 $n,d,u,g$ 上先用 Cauchy，所需平方预算为
\[
                         C N R^2=N^2 R^3 .
\]
原 $g$ 与 $l$ 上的限制仍在这个正平方外层。实际支上的 $c=nu$ 是三真素数的积，$(c,A)=(c,d)=1$，$s\nmid c$ 恰为 $s\ne u$。单端为
$\sum_{s\ne u}\beta_s\sum_{h\ne0}\psi(h/H)\mathrm e_{nu}(Agh\overline{d s})$。
真实 $n$ 满足 $(n,l)=1$，且 $(d,u)=1$，二者皆由 $(c,d)=1$ 及 $d=n-gl$ 推出。外权可在此正平方用 $n/N,l/B,g/G$ 的三个固定光滑非负大帽 $w_1,w_2,w_3$ 支配，各支于正紧段；$d=n-gl$ 以后不另加 d 帽。实模式在这一步前按原 (150′) 已取共用的 $\psi,\beta_s$。

## 1. 先在单端换坐标

若 $u\mid l$，在实际平方内由 (151′) 单端 $\lesssim R$；行数至多 $\lesssim N B G$（每个 l 只有除数个 u），相对费用 $\lesssim G/(FR)$。以下保留 $(l,u)=1$。在**原支**作 CRT 及互反得
\[
 \begin{split}
 \mathrm e_{nu}(A g h\overline{d s})
   &=\mathrm e_n(-A h\overline{l u s})\
                      \mathrm e_u(A g h\overline{n d s})\\
   &=\mathrm e_{ls}(A h\overline{n u})\
      \mathrm e_u(A h\overline{d l s})\
                \mathrm e\left(-\frac{A h}{n l u s}\right).        \tag{217'}
 \end{split}
\]
第二步用 $1/n+gl/(nd)=1/d$。因 $s\ne u,\ (l,u)=1$，允许 $s\mid l$。用 (217′) **右端** 定义单端后，在整个正平方内将 n 扩到全部整数，保留
\[
                   (n,l)=1,\quad(d,u)=1,\quad
                   s\ne u,\quad s\nmid n .
\]
不再要求 $(n,A)=(n,g)=(n,u)=1$，不要求 d 为左积，亦不要求 $(n,d)=1$；这些改变在平方非负时才作。$u,g,l$ 保留上述实帽和筛，u 只要求原素数段及 $u\nmid A l$。以下均估这一份扩大后的平方。

即使 $u\mid n$，同一恢复式仍在。取 $\mu$ 为 d 模 $lu$ 的逆，因 $d\equiv n(l)$，有
\[
                y=A(n\mu-1)/l\in\mathbb Z,\qquad
       y\equiv A g\bar d\pmod u,\qquad y\equiv -A\bar l\pmod n .
\]
$0<g<u$，故 y 在模 u 是单位，特别 $y\not\equiv0\bmod nu$，但不声称对 n 的其他因子均为单位。取 $\mu_s\equiv\bar n\bmod ls,\ \mu_s\equiv\bar d\bmod u$，则 $\mu_s\equiv\mu\bmod lu$。于是 (217′) 右端合为
$\mathrm e(Ah(n\mu_s-1)/(n l u s))=\mathrm e_{nu}(h y\bar s)$。
这里 $\bar n$ 仅模 ls 取，不需模 u 的逆，不把 (217′) 左端的旧逆元用于新行。

由 (151′) 的整轴 Poisson（只需 y 不是整零点），同 s 的部分逐行 $\lesssim RH$。所有行 $\lesssim NRBG$，相对费用 $\lesssim G/(F L)$。再看 $s\ne t$，写
\[
                         Q=s t,\qquad W=h t-h's .
\]
有 $W\ne0,\ (W,Q)=1$，且 $(A,Q)=1$。在平方内 $u\mid W$ 的全集是对 y 的 $y+n v,\ v\bmod u$ 取完整均值，含同 s 交集 $h=h'$，该交集逐行也至多 $\lesssim RH$。对固定 $n,l,g$，若 $n\nmid A$，取 $0<z<n$ 为 $-A\bar l(n)$。按 (200′) 的 **右边**，这个完整均值合 u 后 $\lesssim R^2 H$。具体是对 $P_{nu}(z+n v)$ 用 (151′) 按整变量 $r\equiv v(u),\ |r|\lesssim R L$ 展开，表
$\sum_{s\nmid n}\beta_s(1_{s\mid z+n r}-1/s)$
在分离实帽后与 u 无关；$s=u$ 只在 $u\nmid n$ 时需要补回，真命中仅一类，同 (200′)。零点 $z+n r=0$ 不发生。此均值步骤不要求 $u\nmid n$，因为完整的 v 遍历用的是平移，不是逆 $\bar u(n)$。若 $n\mid A$，用 $\lesssim(R H)^2$ 及 n 的除数数目，相对费用 $\lesssim(G/F)H^2/N$。故可只估
\[
                       s\ne t,\qquad (W,uQ)=1 .                   \tag{218'}
\]
这里已支付的是同一新平方的 $u\mid W$ 线性部分，不是说另一个扩大了的平方的均值可以搬来相减。

## 2. n、g 依次完成，真实同一实帽

记 $\mathcal A=\beta_s\bar\beta_t\psi(h/H)\overline{\psi(h'/H)}$，
$q_*=uQ,\ m=l q_*$（本页 m 只指这个模数），
\[
 \mathcal W_{l,u,Q,W}(\xi)
  =\int_0^\infty w_1(x)\,
          \mathrm e\left(-\frac{A W}{N x m}-\xi x\right)\,dx .
\]
在 (218′) 的核中，两个局部相位为
$\mathrm e_{lQ}(A W\overline{n u})\mathrm e_u(A W\overline{d l Q})$。
按 n 模 m 作 Poisson，有限和中取 $+\mathrm e_m(j n)$ 的约定。模 u 端写 $n=d+g l$，平移给 $\mathrm e_u(g j\bar Q)$，另两端正好是 $S(AW,j;m)$；此处 $S(a,b;m)=\sum_x^*\mathrm e_m(a\bar x+b x)$。所以余项是
\[
 N \sum_{\substack{u,s,t,l,h,h'\\(218'),\,u\nmid l,\ s,t\ne u}}
 w_2(l/B)\mathcal A
 \sum_{j\in\mathbb Z}\frac{S(A W,j;m)}m\,
 \mathcal W_{l,u,Q,W}(jN/m)
   \sum_g w_3(g/G)\mathrm e_u(g j\bar Q).                        \tag{219'}
\]
$A |W|/(N m)\lesssim1$，故 $|j|\lesssim R^3/F$，尾部任意负幂。$w_3$ 是先在正平方中使用的真实共用大帽，g 已无独立的乘性筛。若将 $w_1 w_2 w_3$ 换成共同的光滑联合大帽，相应两 Fourier 变换也只能取同一份联合帽。现在用一维 Poisson 于 g，得完整表达
\[
 \boxed{\quad
 N G \sum_{\substack{u,s,t,l,h,h'\\(218'),\,u\nmid l,\ s,t\ne u}}
 w_2(l/B)\mathcal A
 \sum_{a,b\in\mathbb Z}
   \frac{S(AW,Qa+ub;m)}m\,\mathcal W_{l,u,Q,W}((Qa+ub)N/m)
                \widehat w_3(-G a/u).\quad}                       \tag{220'}
\]
这里 $a\equiv j\bar Q\bmod u$，负号来自 $\widehat w_3(\xi)=\int w_3(x)\mathrm e(-x\xi)\,dx$。没有把 (219′) 的 g 频率独立于 j 置换。短窗为
\[
 |a|\lesssim R/G,\quad |b|\lesssim R^2/G,\quad
                           |Q a+u b|\lesssim R^3/F .
\]
当 $G\ll F$ 时最后一条仍须保留。$G$ 小时同一个 j 可有多份整提升，以原 (220′) 计，不将非零 $a\equiv0(u)$ 错认作空。

## 3. 同一核的零频和非单位 j

$j=0$ 直接在 (219′) 中估。每个 $u,Q,W$ 有
$\sum_{l\asymp B}|S(AW,0;l q_*)|/(l q_*)\lesssim 1/q_*$
因为 $(AW,q_*)=1$，用 $(AW,l)$ 的除数合计。总费用 $\lesssim N G H^2$，相对 $\lesssim G H^2/(N R^3)\lesssim A^{-.6162}$。

对 $j\ne0,\ (j,q_*)>1$，按固定次序取 $p\in\{u,s,t\}$ 中第一枚整除 j 的，置 $q_0=q_*/p,\ j=p j_1$。若 $p\mid l$，因 $p^2\mid m,\ p\mid j,\ p\nmid AW$，在模 m 上把单位 x 按 $x\mapsto x+m/p$ 成组即是零。否则 CRT 在 p 的局部给 $-1$，并且
\[
 \frac{S(A W,p j_1;l q_*)}{l q_*}
      =-\frac{1}{\sqrt p}
         \frac{S(A W\bar p,j_1;l q_0)}{\sqrt p\, l q_0}.         \tag{221'}
\]
若 $p=u$，$(l,u)=1$ 正是右边的模数筛。若 $p\ne u$，按 $u\nmid l$ 减去 $u\mid l$，分别用层 $p q_0$ 和 $p q_0 u$；$\bar p$ 在两层都有定义。

在 (219′) 先固定 g，每个三素数位置及 p 固定后 $j_1$ 的系数包含第一枚 p 的排他门及 $\mathrm e_u(g p j_1\bar Q)$，均为模长至多一的任意系数；(218′) 对 W 的限制不改。取
\[
 J_*=R^2/F,\qquad K_*=R H,\qquad
                  |j_1|\asymp \delta J_*,\quad |W|\asymp \tau K_*,
                \qquad 0<\delta,\tau\lesssim1 .
\]
两符号分别取。将 $\mathcal W$、$w_2$ 在归一实坐标分离，保留关于 $l/B$ 的固定光滑紧帽；缩放导数均 $\lesssim1$。确切地，把 $l/B$ 改成第 295 篇 (3) 所用的
$4\pi\sqrt{A|W j_1|}/(\sqrt p\,l q_0)$ 除其块尺度再分离，块尺度 $\asymp_{\log}\sqrt{\delta\tau}$，因为 $A K_* J_*\asymp_{\log} B^2 R^5$；所有分离均只在本固定位置和 p 上做。$W$ 的系数在固定 $s,t$ 时至多一个 $(h,h')$，由 $0<|h|,|h'|\ll R$ 和 $W\bmod s,t$ 可见；数对至多 $\lesssim H(1+\tau H)$，先固定 h 即得。因此其二范数乘 $\tau^{-\vartheta}$ 仍至多 $\lesssim H$，用 $(RH)^{2\vartheta}\lesssim H,\ \vartheta=7/64$；$j_1$ 侧乘 $\delta^{-\vartheta}$ 后二范数至多 $\lesssim\sqrt{J_*}$。

对 (221′) 用第 295 篇 (3)，取该式 $r=p,\ s=q_0$ 或 $q_0 u,\ a=A$，第一列为 $|j_1|$，第二列为 $|W|$。层均与 A 互素，$\sqrt A/q_*\ll1$，$J_*K_*/q_*=H/F$。合 $u,s,t$ 的 $\lesssim R^3$ 种位置及 g 的 $\lesssim G$ 种后，相对原平方预算有
\[
 \boxed{\qquad
 \lesssim \frac{G}{N\sqrt R}\sqrt{J_*}\,H\,(1+H/F)^{1/2}
       \lesssim \frac{G}F\frac{\sqrt R H^{3/2}}N
       \lesssim A^{-.0508}. \qquad}                               \tag{222'}
\]
最后用 $\log_A R\le .200060,\ \log_A H\le .172660,\ \log_A N\ge .40990$。这里 $p\mid j$ 的交集按“第一枚”只出一次，j 轴与 W 轴没有额外相关筛。

因此 (220′) 的真余项只要在
\[
         (W,u s t)=(Q a+u b,u s t)=1
         \quad\Longleftrightarrow\quad
               (W,u s t)=1,\quad u\nmid a,\quad (b,s t)=1
\]
上估计。$j$ 是本页的 n 完成频率，**不是** (202′) 的原 d 完成频率。两整数线性式 $h t-h's$ 与 $s t a+u b$ 的单位主段仍未获净省。


---

# 31.16 真三素：一行模 t 的非交换六矩与原 m 列的正交投影

**结论范围。** 从《把原 e 变成同一个短 Farey 投影》(3) 出发，取整段 \(d\ll E\) 的所有既约 r，或任一固定分母子集。沿用《四迹中全部时间和右标记复用》（四迹稿）§1 的同一原 \(b_i=\rho_{m_i}\)、真实行组和指数。此处证明**单行** \(B_g\) 与一整张低分母输入表、输出表的共同压缩估计。对原 b 可先作正交分解，低分母投影代回原平方有省。另一部分仍未付；这里没有对 \(B_g\overline{B_{g'}}\) 的完整算子界。记 \(\lesssim\) 可含任意小幂。

## 1. 矩形压缩

简记四迹稿
\[
 \ell\sim L,\quad c=c_0+\ell g\asymp N,\quad m_i=m_0+\ell i,\quad
 Z_{g,i}=(c m_i-A)/\ell,\quad
 B_g(i)=\sum_{t\sim T}\gamma_t(\mathbf1_{t\mid Z_{g,i}}-1/t),
 \qquad |\gamma_t|\lesssim1 .
\]
\(t\nmid A\ell\) 为真素数。物理分离后 t 表及权共同。\(\ell,c_0\) 标记一组，\((c_0,\ell)=1\)，\(g\ll F=N/L\)，\(I=\{i:|i|\le 2J_1\},\ J_1\asymp_{\log}J\)，\(J=M/L,\ MN\asymp_{\log}A,\ K=J/T\)，有 \(L^2 FJ\asymp_{\log}A,\ N^2J\asymp_{\log}AF\)。仍先在原 b 上支付 \(c\mid A\) 或 \(\Delta=(c,A)>F\) 的行，相对费用 \(\lesssim N^{-1}+F^{-1}\)；以下只取其余行，故整个 I 上 \(Z_{g,i}\ne0\)。上一句不能改为在原权窗外先添一个非零的 \(b_i\) 再引用无零点。

输出 \(\Theta\) 为同一 Farey 频率表，\(n=\#\Theta\ll E^2\)；输入 \(\Lambda\) 取全体分母不大于 D 的既约频率或任一固定子集，允许**共同实平移**，\(r=\#\Lambda\ll D^2\)。假设 \(1\le D<T\)，与 T 有固定幂差，且 \(D^2\ll J\) 有固定幂差。令
\[
 f_i=({\rm e}(\theta i))_{\theta\in\Theta},\qquad
 v_i=({\rm e}(\lambda i))_{\lambda\in\Lambda},\qquad
 H_g=\frac1J\sum_i w(i/J_1) B_g(i) f_i v_i^*,\qquad
        R=K+E^2+D^2 ,
\]
其中 w 为支在 \([-2,2]\) 的共同光滑帽。可取四迹稿的 \(\psi\) 或 \(\psi^2\)。证明
\[
 \boxed{\quad
 \frac1{L^2F}\sum_{\ell,c_0,g}\operatorname{tr}((H_gH_g^*)^3)
       \lesssim F\,\min(n,r)\left(\frac R J\right)^3
                           +\min(n,r)T^{-6} .
 \quad}                                                            \tag{1}
\]
若只需输入一个任意固定频率，可取 \(D=1,r=1\) 并平移。估计不随共同平移而变，但不在求和前对每行任取最佳平移。

## 2. 一处素数及六重相乘

先看独立有限空间，每枚 t 上 \(\mathbb P^1(\mathbb F_t)\) 均匀；不同 t 的坐标独立。对共同 \(|a_i|\le1,\ |i|\le 3J_1\)，设
\[
 M_t(y)=\frac{\gamma_t}J\sum_i a_i
       (\mathbf1_{i=-y\ (t)}-1/t) f_i v_i^* \quad (y\bmod t),
 \qquad M_t(\infty)=0 .
\]
其均值为零。记 \(\rho=R/J\)，在下列应用中 \(\rho\ll1\) 有幂差。两个方向都有
\[
 \sup_y\|M_t(y)\|_{\rm op}\lesssim\rho,\qquad
 \|\mathbb E_t M_t^*M_t\|_{\rm op},\
 \|\mathbb E_t M_t M_t^*\|_{\rm op}\lesssim\rho/t .                 \tag{2}
\]
确实在每条 \(i=-y\bmod t\) 进程上，t 为单位，乘 t 保持完整既约频率表的分母及其分离性；输入的共同平移只产生新共同平移。两个合成矩阵（列分别是 \(f_i\) 和 \(v_i\)）的算子范数平方由加性大筛分别 \(\lesssim K+E^2,\ K+D^2\)，全窗则均为 \(\lesssim J\)。所以真命中项和均值项的算子范数相加给第一界。对任意输入向量 x，先不减均值，有
\[
 \sum_{y\bmod t}\left\|\sum_{i=-y\ (t)} a_i f_i(v_i^*x)\right\|^2
 \lesssim R\sum_i|v_i^*x|^2\lesssim R J\|x\|^2 .
\]
减去各 y 的共同均值不增，除 \((t+1)J^2\) 即得第二界，交换输入输出给另一边。

令 \(M=\sum_t M_t\)。在这张有限表上有
\[
      \mathbb E\,\operatorname{tr}((M M^*)^3)
                 \lesssim \min(n,r)\rho^3 .                         \tag{3}
\]
逐字展开六个位置 \(M,M^*,M,M^*,M,M^*\)。某一 t 只出现一次，由零均值及独立性整项为零。否则只有重数型 \(2+2+2,\ 2+4,\ 3+3,\ 6\)。对含 j 枚不同素数、重数 \(m_t\) 的任一词，算子均值范数至多
\[
                       \lesssim\prod_t(\rho/t)\rho^{m_t-2}.
\]
为避免在交错词中交换不对易的矩阵，按**从右至左**从一个定向量开始：每个已出现且尚未末见的 t 保持一个独立的 \(L^2(y_t)\) 坐标。初见时从常向量提升到该坐标的向量值函数，范数代价 \(\lesssim(\rho/t)^{1/2}\) 由 (2)；中间出现时逐点乘，代价 \(\lesssim\rho\)；末见时左乘后对该坐标积分，是反向提升的伴随，代价 \(\lesssim(\rho/t)^{1/2}\)。所有估计可对其它尚在的坐标逐纤维使用。故任意嵌套或交错次序均成立。取迹最多乘 n，也可由 \(\operatorname{tr}((M^*M)^3)\) 从另一边得 r。合每种重数型用 \(\sum_{t\sim T}1/t\ll1\) 后得 \(\min(n,r)\rho^{6-j}\)，\(j\le3\)，证明 (3)。

## 3. 有限表接回真实行

凡 \(t\mid c\)，真命中为空；其在原 \(B_g\) 中只留下常数，合起来 \(\lesssim1/T\)。乘上共同两侧频率表由全窗大筛给压缩算子范数 \(\lesssim1/T\)，贡献 (1) 的末项。其余用射影直线的有限值，正好可按上一节把 \(\infty\) 置零。

引入 \(0\le i_0\le\lfloor J_1\rfloor\) 的全部副本，置 \(Z'=Z_{g,i_0}\)。则
\[
             c m_{i_0}-\ell Z'=A,\qquad
             (c,Z')=\Delta\mid A,\qquad |Z'|\lesssim NJ .
\]
给定 \(c,Z'\)，\(\ell\) 在模 \(c/\Delta\) 的一类，可能数 \(O(1+\Delta/F)\lesssim1\)。再读回 \(c_0,g,m_{i_0},m_0,i_0\)。按 \(\Delta\) 分开后，正第一坐标本原方向 \((c/\Delta,Z'/\Delta)\) 无额外幂重数。其模 t 斜率即 \(Z'/c\)，因为 \(t\nmid A\)。作行列式一的实伸缩，方向均装入半径平方 \(\lesssim AF/\Delta^2\) 的圆。

把 \(i=i_0+j\)，则 \(Z_{g,i}=Z'+c j\)。\(f_i,v_i\) 的平移只在外面左右乘酉对角矩阵，不改变奇异值。实帽按
\[
 w((i_0+j)/J_1)=
 \int\widehat w(u){\rm e}(u i_0/J_1){\rm e}(u j/J_1)\,du
\]
分离，\(j\) 取同一 \(|j|\le3J_1\) 表。第一相位是整矩阵标量，第二相位是上一节共同 \(a_j\)，不依赖行。可对 \(\ell^6\) 聚合的 Schatten 六范数用三角不等式或 Jensen，\(\int|\widehat w|\) 只付固定光滑代价。

每个实模式的 \(\operatorname{tr}((M M^*)^3)=\|M M^*M\|_{\rm HS}^2\)。对后者的每个矩阵元先在完整的有限表上作 Codex 5cde371d12f8a39f4681a1241292b40035bdb077 #572 §2 的正交分解。每个三重项只依赖不超过三枚素数的乘积，故本原模数 \(q\ll T^3\)，\(\omega(q)\le3\)，重复素数只出现一次于 q。由 #571 (2) 加正高斯大权，每个分量只付对数幂及容量
\[
                     \lesssim AF/\Delta^2+T^6\lesssim AF .
\]
把所有矩阵元的平方同向合回，正交性使有限表能量正好是 (3)，**不另乘矩阵元数**。合 \(\Delta\mid A\)，除 J 个副本，再除 \(L^2 F\)；因 \(L^2 F J\asymp_{\log} A\)，得 (1)。

## 4. 真 b 上可删去的输入分量

在四迹稿 §1 保留的同一个 \((\ell,c_0)\) 组，将真实 \(b=(\rho_{m_i})_{i\in I}\) 在 \(\ell^2(I)\) 正交投影到
\[
             \operatorname{span}\{({\rm e}(-\lambda i))_{i\in I}:
                                              \lambda\in\Lambda\}.
\]
记投影为 \(b_{\rm lo}(i)=v_i^* z\)。Gram 对角为 \(\#I\)，几何和及 \(D^{-2}\) 频率间距给非对角绝对行和 \(\lesssim D^2\ll J\)，故
\(\|z\|^2\lesssim J^{-1}\|b\|^2\lesssim1\)。z 可以**任意依赖整组实际数据**。四迹稿的 \(Y\) 矩阵含 \(\psi(i/J_1)\)；先用 \(b=\psi b\) 在原平方引入这张矩阵，再将 b 分解，不能认定投影后仍支于中间窗或仍是两个素数之积。

取 \(w=\psi\)，则 \((Y b_{\rm lo})_{g,\Theta}=J H_g z\)。由 (1)、Hölder，
\[
 \frac{\sum_{\ell,c_0}\|Y b_{\rm lo}\|^2}{L^2 F J^2}
 \lesssim \left(F\min(n,r)(R/J)^3\right)^{1/3}
                       +\min(n,r)^{1/3}T^{-2}.                      \tag{4}
\]
输入模式 \(\lambda\) 的选择和系数不是在线性和改变 \((e,m)=1\) 的做法，而是**原 Ramanujan 全类收回之后**对共同短时间列作的正交分解。三角或平方三角不等式允许保留 \(b-b_{\rm lo}\) 在同一 Y 下的剩余正平方，不需假定与低分量的交项为零。

投影稿 §4 同一 32 个角点，单位 \(10^{-6}\)，令 \(f=\log_A F,\ j=\log_A J,\ \eta=\log_A E\)，以下取最大值：
\[
\begin{array}{c|r}
 f+8\eta-3j&-73644\\
 f+2\eta+6\cdot.073-3j&-5880\\
 f+3(2\eta-j)&-197056
\end{array}
\]
第一行取 \(D\asymp E\)（六迹误差可保留 \(-.073\)），第二行取 \(D=A^{.073}\)，第三行取单个平移的输入频率。于是**输出 d 仍可到 E**，输入所有分母 \(\le A^{.073}\) 的共同 Farey 子空间（维数 \(\ll A^{.146}\)）在原正平方 (4) 中可保守给 \(-.0018\)。回到原线性和此分量须再开平方。

还有一个可选用法：在各组事后选取**一张**共同候选表的投影。若每张 \(D\asymp E\) 且平移来自同一预先固定的至多 \(A^{.060}\) 个实数，先在六迹正量中以求和上界最大值，(4) 右边第一项的三次方只多 \(A^{.060}\)，仍可省。此处并不声称同时投影到这些表的和空间；也不允许把实际 \(B_{g'}(i)\) 当成一张共同表。