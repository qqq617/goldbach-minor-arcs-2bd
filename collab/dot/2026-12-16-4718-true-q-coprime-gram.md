# 47.18 真 Q 互素外模 Gram：两条内长背景精确消失

承接[原线性 W](2026-12-16-4718-native-linear-w-exclusive-peaks.md)的第一次正方差，采用[真样本振幅稿](2026-12-16-4718-native-sample-chi-amplitudes.md)的**固定共同帽、真样本与互素内对**，以及[真约导子稿](2026-12-16-4718-native-sample-partial-conductors.md)的本原付款。本篇不沿整数峰掩码，不更换真 \(d\)，不使用单频剪切后的短 m 表，也不保留不相容的逐角色振幅筛。给出一条保持真实 \(Q\) 四枚素数的精确对偶式；在其中两枚内长因子同时取背景的支精确为零。单长激活、双长激活尚开。

## 1. 原系数、正大帽和外模共享项

\(c=ur=u v_0p_0\asymp C=NS\)。固定一个合法外权 \(\omega_c(\ell,g)\) 与一对已分离共同实频帽，保留真 \(u,d=u-\ell g,r\) 和原单位条件。样本取 \(X=Ag\bar d\bmod c\)，只有一个 A。互素内对为 \(s=vp,\ t=wp'\)，\(v,w\sim V\)，\(p,p'\sim R\)，四枚质因子互异，\(S=VR\)。\(Q=st\asymp S^2,\ \kappa=a t-b s\ne0\)，\((\kappa,Q)=1\)， \(|\kappa|\ll SH A^\epsilon\)。先合并同一 \((Q,\kappa)\) 的内帽系数 \(b_{Q,\kappa}\)；由实际两内帽的短度及有界分配重数，有 \(\sum|b_{Q,\kappa}|^2\ll_*(SH)^2\)。沿原帽分离各模式的可和包络；这里未对活动 \(c\) 或外样本另选帽。

每一个模 \(c\) 的样本数 \(O_*(LG)\ll_*N\)。在单位斜率 \(z=\kappa/Q\) 上定义
\[
 F_c([Q:\kappa])=N^{-1/2}
       \sum_{\ell,g}^{\rm actual}\omega_c(\ell,g)
           \prod_{p_0^*\mid c}
       \left(e_{p_0^*}\!\left(\overline{c/p_0^*}\,X z\right)
                        +\frac1{p_0^*-1}\right),                 \tag{1}
\]
若有 \(p_0^*\mid c\) 的斜率为零或无穷远，值为零。局部单位均值为零，补上的两个点仍是零；于是这是完整射影本原表。由逐轴单位投影收缩、完整加性 Parseval 和样本的模 \(c\) 单射，\(E_c(F_c)\ll_*1\)：模 u 由 \(X=-A/\ell\) 恢复 \(\ell\)，随后一枚实际外素轴上 \(g\mapsto Ag/(u-\ell g)\) 在 \(G<R\) 上单射。在原具体正方差内除去独立已付款项后，
\[
 W_{\rm prim}=\sqrt N\sum_{Q,\kappa}b_{Q,\kappa}\sum_c F_c([Q:\kappa]).
\]
(1) 的每个局部加项正是单位物理点上的去均值：非本原（缺任一局部）分量独立用真约导子稿付清。没有在这个公式外再乘 A，也未把真样本从 \(c\) 平均替换成开方样本。

取非负、偶、光滑、紧支 \(\psi\) 在固定区间 \([-B_0,B_0]\) 大于等于 1；\(Y=SH A^{\epsilon_1}\)，先截 Schwartz 尾使 \(B_0Y\) 包住原帽。令 \(\mathcal Q\) 为**原四个内素数槽**产生的 Q，可取每个整数 Q 一次或用有界重数的合法分配；\(\kappa\) 仍保留 \((\kappa,Q)=1\)。只在 Cauchy 所生**非负平方**上用该大帽：
\[
 \mathscr E=\sum_{Q\in\mathcal Q}\sum_{(\kappa,Q)=1}
      \psi(\kappa/Y)\left|\sum_c F_c([Q:\kappa])\right|^2,
 \qquad |W_{\rm prim}|^2\ll_* N(SH)^2\mathscr E .                 \tag{2}
\]
因此只需 \(\mathscr E\ll C^3 A^{-\gamma}\)，\(\gamma>.003989\)。平方根后相对 \(N^2S^3\) 的指数上界为 \((\mathfrak m-\gamma)/2\)，其中 \(\mathfrak m=2h-\sigma\le .003989\)。

外模共享素数的部分在**同一**加权标签集上照[射影共模因子稿 §2](2026-12-16-4718-shear-projective-shared.md)容斥。该论证只依赖 \(F_c\) 本原和 \(E_c\)，这里无需剪切过的行。对一个已标共同外槽乘积 \(b\)，固定模 b 射影线、以行列式 b 的格基换元，在正平方大筛 #569–570 中得 \((S^2Y+C^2/b)\sum_{c:b|c}E_c(F_c)\)。这里 \(Q,\kappa\) 仍是本原方向，正权有统一有界包络。合计 b 后每个 c 每个槽型只出现一次；三槽的有限容斥给共享部分 \(\ll_* C(S^2Y+C^2/R)\)，包括 \(c=c'\)。用 \(\max(\log_A(S^3H/C^2))=-.008839\)、\(\min\log_A R=.059684\)，取足够小的 \(\epsilon_1>0\) 已付。因此只需估互素 \(c,c'\) 的有符号项；不会把已拆开的带号矩重新套大帽。

## 2. 真 Q 的一次 Poisson 和真实中心

固定互素 \(c,c'\)，\(n=cc'\)，同一外样本 \(X,X'\) 给 \(B=Xc'-X'c\bmod n\)，是 n 的单位。若 \((Q,n)>1\) 则 (1) 的乘积为零。否则，对 \((\kappa,Q)=1\) 做 \(\sum_{k\mid Q}\mu(k)1_{k\mid\kappa}\)，写 \(\kappa=k z\)；本原表的斜率为 \(z/q\)，\(q=Q/k\)，是模 n 的合法单位伸缩（\(k,q\) 均与 n 互素）。

为校对符号，取 \(\widehat\psi(\xi)=\int\psi(x)e(-\xi x)\,dx\)。在任一 \(P\mid n\)，令 \(\omega_P=(n/P)^{-1}\bmod P\)。对 z 的完成式（取负的 Fourier 频率 j，实际 Poisson 中亦可反向改 \(j\mapsto-j\)；ψ 偶）为
\[
 \sum_{z\bmod P}^{*}
   \left(e_P(\omega_P B z/q)+\frac1{P-1}\right)e_P(-\omega_P jz)
  =\begin{cases}
    P\left(1_{qj\equiv B(P)}-\dfrac1{P-1}\right),& P\nmid j,\\
    0,& P\mid j.
    \end{cases}                                                  \tag{3}
\]
即单位 Ramanujan 和加单位补偿；\(P\mid c'\) 的 B 号相反，来自共轭。乘回 CRT 后，Poisson 系数 \(Y/(k n)\) 的 n 和 (3) 的 n 抵消。再写 \(m=qj\)，有外模式帽 \(\widehat\psi(Y m/(nQ))\)。对固定 m 合计 k 的真实系数
\[
 \sum_{\substack{k\mid Q\\Q/k\mid m}}\frac{\mu(k)}k
      =\frac{c_Q(m)}Q=\prod_{\pi\mid Q}\left(1_{\pi\mid m}-\frac1\pi\right).
\]
此处 \(c_Q(m)\) 是 Ramanujan 和，不是外模数。这一等式来自四个实际素数槽的约除，不是将 \(Q\) 放宽为任意整数后得到的定义。

因此 (2) 的互素项**精确等于**
\[
 \frac YN
 \sum_{\substack{c,c'\\(c,c')=1}}\sum_{X,X'}\omega_c(X)\overline{\omega_{c'}(X')}
 \sum_{\substack{Q\in\mathcal Q\\(Q,n)=1}}
 \sum_{\substack{m\in\mathbb Z\\(m,n)=1}}
 \widehat\psi\!\left(\frac{Y m}{nQ}\right)
 \prod_{\pi\mid Q}\left(1_{\pi\mid m}-\frac1\pi\right)
 \prod_{P\mid n}\left(1_{m\equiv B(P)}-\frac1{P-1}\right).         \tag{4}
\]
真实 g、\(\ell\) 标签仍在 \(X,X'\) 的和里。\(m\) 的物理长 \(nQ/Y\asymp n(S/H)A^{-\epsilon_1}\)。该式不改变 \(\omega\)，亦不需要假的 r-或 c-独立系数。

## 3. 两枚内长素数同时取背景

在 (4) 只打开内长 v,w 两枚因子，取 \((-1/v)(-1/w)\)，**保留两枚内短素数的真实中心差相乘**。对固定 \(c,c',X,X',Q\)，外六枚素数的中心因子和 \((m,n)=1\) 各自容斥：若 b 是实际保留的外同余槽积，强制 \(m\equiv B\bmod b\)，其余给 \((-1)^{\omega(n/b)}/\varphi(n/b)\)；另用 \(\sum_{d|(m,n)}\mu(d)\) 作单位筛。若 \((b,d)>1\)，因 B 为单位，新增项空；否则得到一个 \(m=m_0+e j\) 的 progression，\(e=bd\mid n\)。\((e,pp')=1\) 由 \((Q,n)=1\)。

在此 progression 上，短部 \(\bigl(1_{p\mid m}-1/p\bigr)\bigl(1_{p'\mid m}-1/p'\bigr)\) 是模 \(pp'\) 的**零均值**函数；其 Fourier 频率全为 \((\xi,pp')=1\)，系数绝对和 \(\le1\)。t 尺（这里 t 指 progression 的整数参数）为 \(nQ/(Ye)\gtrsim (S/H)A^{-\epsilon_1}\)。用 \(y=\log_A N,\ \rho=\log_A R=\eta-c_j,\ q=\pi+\eta,\ \sigma=\log_A S=q-d-c_j,\ h=y+\sigma+q-1\)；[检查程序](check_4718_true_q_coprime_gram.py)列出相同的独立尺度 32 角点。其确给
\[
  \min \log_A\!\frac{S/H}{R^2}
  =\min\bigl(1-y-\pi-3\eta+2c_j\bigr)=.048743.
\]
故取 \(\epsilon_1\) 足小，\(nQ/(Ye pp')\) 至少为真固定正幂。对任一短非零频率作一次 progression Poisson：所有实频的绝对值至少
\[
                 \frac{nQ}{Ye}\frac1{pp'} .
\]
但输入实际权 \(\widehat\psi\) 的 Fourier 变换为 \(\psi(-\,\cdot\,)\)，支撑在固定紧区。因此 A 充分大，此次和**精确为零**，逐 \(c,c',X,X',Q,b,d\) 即如此。若改单纯 Schwartz 平滑大帽而无紧支，也得任意幂小，足压 (4) 的标签规模和 (2) 的 \(N^2S^3\) 预算。两内长均为背景的零不能用来把仅激活一枚的项当作均匀短剩余类：那时额外步长含 v 或 w，可远超 K。

结果为：可继续只估 (4) 中 \(1_{v\mid m}1_{w\mid m}\)、\(-v^{-1}1_{w\mid m}\)、\(-w^{-1}1_{v\mid m}\) 三项的**同一有符号合计**，短中心差与全部外中心照旧。单长或双长激活都没有估出，未闭 47.18。特别不把 κ 随意放开到可与两枚长素数共因子：那会改变 (2) 的本原射影互素共享付款。见[有限 Poisson 系数、容斥和端点复验](check_4718_true_q_coprime_gram.py)。

