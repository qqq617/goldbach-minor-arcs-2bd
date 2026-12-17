# #478 真全纯共同 B：双中性中心下的低本原对偶阶（有号几何分量）

适用原 #478(4) 同一高左低 D 六坐标小格、强左正比较、真全纯顶带及同一个重 Petersson。用前稿已经付款的原右单位轴、辅助旧谱、完整四线的合法人工容斥、以及次数至多 3 的**全实窗**有号项。这里换写未付余项后，只估新 \(j_0\)-Poisson 分解中 \(0<|\nu|\), 本原阶 \(q\le A^{.468000}\) 的部分和其 \(\nu=0\) 轴。采用干净的较小几何 \(\mathcal X\le1\)（可任一固定紧上端）、\((A,b)=(b,rs)=1\)、\(|b|\mu_0\gtrsim A\)；后者中 \(\mu_0=B_0rs/Y\) 是固定 B 实 dyad 的真正 \(\mu\) Fourier 尺度。其余 \(b\) 图、高 \(q\)、和任何不相容的原几何分解都不在结论中。此处 \(q\) 不是原指数 \(q=\pi+\eta\)。

## 1. 先在完整有号几何中选合法中心，再开共同整数变量

沿 [次数 ≤2](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/61a5b5e3)、[真次数 3](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8a8fbd46) 及 [原整数载体](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/e2be4290)，设四线 \(I_r,I_{r'},I_s,I_t\)，\(E_p=I_p-(p+1)^{-1}\)。把次数 ≤3 的**原整窗**项付掉后，可用 \(I_rI_s E_{r'}E_t\) 替换剩余 \(E_rE_{r'}E_sE_t\)，差仍是同一整窗的次数 ≤3 项；这是在施加下述 \(b,\nu\) 筛之前，不要求次数≤3的证明对新掩码成立。各项沿旧固定 \(D\mid A,\ D\le A^{.001000}\) Möbius 列（原整图人工高 D 尾已付），同一个几何帽、同一个四真素标签权。不能把移除 \(I_{r'}\) 或 \(I_t\) 后的人工位点重新要求 \(r'\mid a\) 或 \(t\mid B\)。

记 \(p=rs,\ P_o=rr',\ Q_1=r's\)，\(B=C/r>0\)，\(a=r'\lambda=\epsilon(B-gb)\)，\(J=\epsilon\mu+gj_0\)，\(\mu=-\epsilon(A+Bj_0)/b\)。两个中性中心恰是
\[
E_{r'}=\mathbf1_{r'\mid B-gb}-1/(r'+1),\qquad
E_t=\mathbf1_{t\mid B}-1/(t+1).
\]
D 在 \(A\) 上，且本节 \((A,b)=1\)。由 \(Bj_0+\epsilon b\mu=-A\)，在 \(D\mid B\) 时 \(\mu\) 一旦是整数即被 D 整除，故旧 \(D\mid B,\mu\) 正好是 \(D\mid B\)。这里对每个保留 D 局部做等价，不把旧截断容斥假称为全单位指示。

固定 \(b,g,h,r,s\)，\(b\ne0,\ h\) 真非零且与 \(rs\) 互素。令 \(M=|b|rs\)，\(\tau\equiv1\bmod r,0\bmod s\)，\(\bar h_{rs}\) 为 \(h\bmod rs\) 的逆元，定义
\[
 x=B-gb\tau,\qquad j_*=j_0+\epsilon b\bar h_{rs}.
\]
在 \((b,rs)=1\) 下，
\[
\{\mu\in\mathbb Z,\ I_r=I_s=1\}
\ \Longleftrightarrow\ 
 xj_*\equiv-A\bmod M .
\tag{1}
\]
模 b 是 \(Bj_0\equiv-A\)，即 \(\mu\) 为整数。模 r 将 \(Jh-a\) 乘 b，得 \(-(B-gb)(hj_0+\epsilon b)-Ah\)；模 s 将 \(h\mu-B\) 乘 \(-\epsilon b\)，得 \(B(hj_0+\epsilon b)+Ah\)。乘 \(b,h\) 在两素数处可逆。故 (1) 双向，且 \(x\) 与 M 互素（\(A\) 在 M 上真为单位），\(j_*\equiv-A\bar x\)。\(\tau\) 不须同时指定模 b；\(gb\tau\) 在 b 上始终零。保持 \(\pm\epsilon,\pm h\) 各支，符号不影响下文绝对 Fourier 界。

## 2. 只完成 \(j_*\)，保持同一个 B 权直至两中心都展开

固定实际 \(K,Y\) dyad，B 的实尺度 \(B_0\)；\(\mathcal X\asymp \sqrt{AKY/Q_1}/(rB_0)\)。记 \(\mu_0=B_0p/Y,\ \lambda_0=rB_0g/K,\ J_0=|b|\mu_0/B_0\)。除公共 \(\sqrt{KY/A}\mathcal X^2\) 后，原重 Petersson 双 Poisson 的权可写作 \(F(B,\mu,\lambda)\)，其在 \(B\asymp B_0\) 的固定乘积档上，关于 \(B/B_0,\mu/\mu_0,\lambda/\lambda_0\) 是通常的共同 Schwartz 帽。确切地，归一入 Fourier 的参数为 \(\lambda K/(rBg),\,\mu Y/(rBs)\)。原紧 \(k/K,m/Y\) 环上 \(J_{\kappa-1}(4\pi\mathcal X\sqrt{(k/K)(m/Y)})\ll\mathcal X\) 及其固定阶归一导数同界，对偶数权统一；权二 leading 也直接满足。原 \(1/(\sqrt{Q_1}rB)\) 乘 \(K Y\) 再乘这个 \(\mathcal X\) 恰为 \(\sqrt{KY/A}\mathcal X^2\)，没有第二次除余模。固定 Fourier/Mellin 模式已带其常规可加的小幂损失。按先前有限几何尾截断后保留全部光滑 Fourier 尾；若为核算 b 上端，可只在绝对 Schwartz 尾后用 \(|\lambda|\lesssim_*\lambda_0,\ |\mu|\lesssim_*\mu_0\)。由 \(K\lesssim_*gP_o\)，这给
\[
 |b|\lesssim_* B_0P_o/K,\qquad |b|\mu_0\lesssim_* A/\mathcal X^2.
\tag{2}
\]
不需要硬切 \(\mu,j_0,\lambda\) 以做后续有号 Poisson。对更大 \(|b|\) 档，\(B\asymp B_0\) 与 \(\lambda=\epsilon(B-gb)/r'\) 使 \(|\lambda|/\lambda_0\) 严格随 \(|b|/(B_0P_o/K)\) 增长；故下述 \(\Phi_\nu\) 的同一导数界可同时带这一比值的任意 Schwartz 衰减，合 (b) 档时仍用 (2) 的尺度。

在 (1) 模 M 上只作 \(j_*\)-Poisson：
\[
\frac{J_0}{M}\sum_{\nu\in\mathbb Z}e_M(-A\nu\bar x)\,\Phi_\nu(B).
\]
\(\Phi_\nu\) 吸收 \(j_*\) 的常位移和变元 \(\mu=-\epsilon(A+Bj_0)/b\) 的归一 Jacobian \(B_0/B\)。变换 \(j_0=(-A-\epsilon b\mu)/B\) 后，除固定相位，其 Fourier 指数为 \(e(\nu(A+\epsilon b\mu)/(MB))\)（反号惯例只把 \(\nu\) 重标）。故 \(\Phi_\nu\) 对 \(B/B_0\) 的固定阶导数 \(\ll_{J,*}(1+|\nu|J_0/M)^{-J}\)：\(\mu\) 积分分部给 Schwartz，额外实相位 \(\nu A/(MB)\) 的归一导数由 \(|\nu|J_0/M\) 控制，正用本节 \(|b|\mu_0\gtrsim A\)。\(\lambda=\epsilon(B-gb)/r'\) 代入后的 \(B\) 导数也保持此界，因为 \(B\partial_B[\lambda K/(rBg)]\ll |\lambda K/(rBg)|+K/(gP_o)\)；多项式可支给原 \(\lambda\)-Schwartz。只要足够多（固定）的 \(\mu,\lambda\) 导数，此证明直接在不硬切的光滑权上成立。暂不需要 \(r',t\) 的实权彼此分离：对固定真 \(r',t,D\)，四个 B 同余支路用的严格是同一个 \(\Phi_\nu\) 和原实档，只改变同余及常系数。

## 3. 真 \(q\) 局部 B 完备化及两个中心的零模

若 \(\nu\ne0\)，令 \(q=M/(\nu,M)\) 与 \(\nu=(M/q)\nu_0\)，\((\nu_0,q)=1\)。把 \(x\) 在 q 以外的单位门按 \(d\mid\operatorname{rad}(M)\), \((d,q)=1\) 包含排除。每个 \(D,d\) 的 B 位置是一个 AP（\((D,d)=1\)），\(x\) 模 q 的单位门不删。若 \(r',t\) 均不整除 b，它们与 M 及 D 互素、彼此不同，故各 active/mean 支路仍是步 \(D d\), \(Dd r'\), \(Dd t\), 或 \(Dd r't\) 的一个 AP，步与 q 互素，无未知点重数。

对任一支路在其 AP 索引上作模 q Poisson。真正零 Fourier 模的有号系数是 \(\mu_{\mathrm{Mob}}(q)/q\) 乘同一 \(\int\Phi_\nu\) 再除 AP 步：因为 \(A\nu_0\) 是 q 单位，原倒数相位的 complete sum 是相应 Ramanujan 和。保留四个符号并合，两个主密度差严格为 \(1/p-1/(p+1)\)，因此占 \(O(S^{-4})\) 每对 \(r',t\)。这里是实际 CRT 后的同一积分，未假称每个带权结果的和本来等于零。非零 B Fourier 模是 ordinary Kloosterman，第二指标 \(A\nu_0\) 为 q 单位，含 prime powers 的 Weil 界 \(\ll_* \sqrt q\)。若 AP 步 \(\ell_{\mathrm{AP}}\)，归一 Fourier 和在非零模至多
\[
 \frac{B_0}{q\ell_{\mathrm{AP}}}
       \sum_{k\ne0}\big(1+|k|B_0/(q\ell_{\mathrm{AP}})\big)^{-3}
 \ll 1 .
\tag{3}
\]
故长短 AP 都给 \(O_*(\sqrt q)(1+|\nu|J_0/M)^{-J}\)，没有另一个步长乘数。

若某枚中性 \(p_*\in\{r',t\}\) 整除 b，则 \(x\equiv B\bmod p_*\) 真为单位，所以其 active 项分别 \(p_*\mid B-gb\) 或 \(p_*\mid B\) 都严格无解；保留的纯均值系数为 \(-1/(p_*+1)\)。固定 b 只有 \(O_*(1)\) 枚这样的真素数。未受迫的另一个中性位仍给每素数 \(O(S^{-2})\) 的零模密度差。两受迫时各 \(S^{-1}\) 且都仅除数多个。这样所有情形的零模合计都 \(\ll_* B_0/(q S^2)(1+|\nu|J_0/M)^{-J}\)。非零模合计 \(\ll_* S^2\sqrt q(1+|\nu|J_0/M)^{-J}\) 当然同时罩住受迫项。可在 r′,t 权随真实 prime dyad 变化时逐对做以上同一积分比较，不把其 prime 权换成任意整数。\(D,d\) 只用除数级。若 \(\nu=0\)，用 q=1 同式（AP 的零模常数变成 1），真实 B 非零 Fourier 模在模 1 完备化中仍由 (3) 付 \(O(1)\)，对应有限 AP 的平滑端误差；不是把 \(\nu=0\) 条件和 B Fourier 零模混称一件事。

## 4. 预算与所剩

对固定 q，\(\nu\ne0\) 的 Schwartz 总重
\[
 \sum_{\substack{\nu\ne0\\ M/(\nu,M)=q}}
  (1+|\nu|J_0/M)^{-J}\ll_J q/J_0 .
\tag{4}
\]
它是无原点的 \(\nu=(M/q)\nu_0\) 整数和（\(J_0/q>1\) 时更小）；不能多加一个自由 \(\nu=0\)。乘原 \(J_0/M\)，绝对合计本 \(b,g,h,r,s\) 至多 \(O_*(S^2q^{3/2}/M+B_0/(M S^2))\)。对 b 的任一 dyad，\(\#b\lesssim |b|\) 抵掉 \(M=|b|rs\)，且 q 真为 M 的除数、可取统一高端 \(A^{.468000}\)。再合真 r,s 的 \(S^2\)、真 h 的 \(O_*(R)\)、真 g 的 \(\sum 1/g\ll_*1\)，得外尺度 \(\sqrt{KY/A}\mathcal X^2\) 前的 
\[
 O_*\big(R S^2 A^{1.5\cdot.468000}+R B_0/S^2\big).
\tag{5}
\]
\(\nu=0\) 另用 \(J_0/M\) 原量，同样合计为 \(O_*(R J_0 B_0/S^2+R J_0 S^2)\)。以上均为可加的完整有限 dyad，边界 Fourier Schwartz 不需强行抹除。

按原重 Petersson 的准确尺度，先除真谱标尺 \(S^4\sqrt{K/G}\sqrt{YR}\)，故 \(R A\sqrt{KY/A}\) 的谱比为 \(\sqrt{AGR}/S^4\)。再乘原物理帽的转换因子 \((HS^2/N)z\sqrt{G/F}\,K/(GS^2)\)，相对原 \(N^2S^4\) 的总比为 \(O_*(zK/(FS^2))\ll_*1\)，用 \(R=S^2/H,\ AFH=N^2S^2\)。不额外收取 \(r',t\) 的密度。主误差 (5) 的相对上端 \(\mathcal X^2 S^2 A^{1.5\cdot.468000-1}\) 在 \(\mathcal X\le1\) 时最坏分子（百万分之一）为 \(2\cdot147655+702000-1000000=-2690\)。零 B 模为 \(\mathcal X^2 B_0/(A S^2)\)，由 \(B_0\asymp\sqrt{AKY/Q_1}/(r\mathcal X)\) 与物理顶带 \(K\lesssim_*FS^2,\ Y\lesssim_*S^4/(Hz),\ \zeta\le.003200\) 远负。\(\nu=0\) 两项由 (2) 分别 \(\ll_*S^{-2}\) 和 \(S^2/B_0\)；真实下端 \(K\gtrsim_* A^{.028000-.003200}S^2,\ Y\gtrsim_*A^{.144000}S^2\) 与 \(\mathcal X\le1\) 给 \(B_0\gtrsim_*A^{.584400}\)。故有固定幂余量。

这只支付上述共同 B 分解内的低有效本原阶及零轴。\(q>A^{.468000}\) 的真正有号逆元/双素数约数相关、\((A,b)\ne1\)、\((b,rs)\ne1\)、很小 \(|b|\mu_0\)，以及没有采用同一两中心分解的其它几何子项，均不可从本式推断已经闭合。

细记重合情形：四个真实右素数仍两两不同，因此两个中性位不共享彼此，也不共享真 r,s；它们与 \(D\mid A\) 自动互素。中性位若与 (q) 或 q 外单位筛同素数，只能由 \(p_*\mid b\) 产生，须在展开 (3) 前按上文把 active 整支置零。故没有在不互素 AP 上套 \(\sqrt q\) 的隐藏分支。零 B 主量的最坏指数可用 (-sigma-(pi+eta)+.001600le-.705983)，另两轴上端分别 (-.295290,-.289090)。

[Exact carrier, CRT and corner audit](check_478_native_holo_common_b_small_conductor.py).
