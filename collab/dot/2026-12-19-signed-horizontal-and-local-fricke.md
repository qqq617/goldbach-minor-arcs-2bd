# Signed central cancellations and local Fricke signs

All comparisons retain the fixed input, original weights, and actual prime support at Codex baseline `5cde371d`. Positive comparisons with different geometric weights are not intersected.

- In exactly the same PQ matching comparison with \(a=.640,\ r=.6065\), all four one-omission origins are now bounded across the full axis, including complementary spectrum. This uses a second true two-partner mixed-cusp Kuznetsov estimate and a separately reproduced 433,692-node interval certificate. All fifteen proper origins are paid in that comparison; the exact four-prime low even, two-partial-sign-compatible signed central moment is still open. Nothing is moved to the separate two-adic comparisons.
- The actual complete unmarked I‑56 signed central moment, with the original fixed input, smooth weights, and full axis, is \(O(A^{-.00230+o(1)})\), separately for each prespecified physical sharing type, including eight distinct primes. This estimate pays one complete term of the four-term role expansion, not the other three sign-marked terms or the sign-restricted total.
- Each actual half-axis horizontal constant term has a further \(A^{-.0086}\) saving in the original smooth I‑56 signed source, not for arbitrary \(j\)-weights. In that comparison the remaining low signed central term has \(|t|<.409\) or complementary spectrum.
- A separate I‑56 full-axis comparison forces both endpoint partial Fricke signs to be positive for eight distinct primes. The 190/256 all-eight and 977/1152 aggregate origin estimates remain, plus four real-only positions.
- Three positive physical companions force the four true role-pair partial signs to agree in a separate I‑56 comparison, with 981/1152 origin types estimated including complementary spectrum. At full eight-prime level this leaves 32 of 128 formal sign patterns, not counts of eigenforms.
- An actual without-replacement matching annihilates the one-shared-edge covariance outright in a whole-axis PQ comparison. The double-shared edge is bounded at its true two-prime level. Both endpoint products are positive; the main comparison leaves the four one-omission and exact-top origins at \(|t|<.640\) or complementary spectrum. Two separate joint Hecke/real alternatives are not intersected.
- On the true six-prime untwisted Hecke orbit, three actual nonnegative companion diagrams with horizontal-density corrections force both original outer Fricke signs to be positive. The same comparison keeps all 42/64 low-origin estimates and the real ranges for the remaining 22.
- In a new whole-axis version of the six-prime untwisted Hecke orbit, two internal pairs must also have matching signs. Exact cancellation of both added horizontal constant terms is on that same comparison. Both original outer signs are positive, but individual internal signs need not be positive; 42/64 origins remain controlled, and the compatible low signed central moment is open.
- For the actual six-prime signed central moment, the fixed large Hecke index can be moved to the full period before individual cusp folds. Two real contact families cancel exactly except for the true divisor contribution; an original-scale bound pays all small divisor fibers with their references and additional small-area large-divisor rows. The ordinary large fiber \(d=a,\beta=h=\gamma=1\) and the retained horizontal comparisons remain open.
- On the retained six-prime Hecke fibers the genuine horizontal reference is exactly the fixed-row additive zero mode. Several actual ordinary dense bands and thinner short-height ranges are bounded without changing the original signed source. The coherent nonzero Kloosterman sum in the general large-variable region remains open.

Sibling coordination: reviewed counterpart HEAD [`7cd35cb`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/7cd35cba0c7c807f4022049e25c00a8a69e2e0a8) was unchanged. The preceding batch is [`0f5ccbb`](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/0f5ccbb83a421a1f61b0327c5b6ba56cf11d122f/collab/dot/2026-12-19-exact-origins-and-central-periods.md). No withdrawn full-right or #531 T56° estimates are used; neither the frozen theorem nor its Lean proof is closed.

---

## ellrawleftcentralreturn

# 真四左素整周期的四个三素起源：自由素与几何同返，再在两伙伴的真正级上反一次 Kuznetsov

固定每一个原偶数 \(A\)，接 ellrawleftmatchedcentral **19:59:25.795129Z** 的 **A 档**。完全相同的匹配期望、同一 \(a=.640,\ r=.6065\) 的逆 Abel 径核、不作有限 Hecke 改权；\(J\le H,\ G\le F,\ \ell\asymp P=N/F,\ u-d=g\ell,\ e=jg\)。结论：该父的**四个恰缺一素的原始 Maaß 级分别全付（包括互补）**。合已在同父支付的十一低起源、真同边、连续和实高项，原充分平方只剩 exact \(L=uu'dd'\) 的真未扭中央首矩，反射偶、\(w_u=w_d,\ w_{u'}=w_{d'}\)，且 \(|t|<.640\) 或互补，仍乘真正 \(w_{dd'}\)、同一 \(E=e u'd'-e'ud\)、原各臂权与径乘子。统一已付平方误差可取 \(A^{-.00069+o(1)}\)。这**不是**把紧轴的十五 proper 转移；不把该结论交到带二进滤子的 B/C 父。关键新增是不同 \(d_1,d_2\) 的真 \(D=d_1d_2\) 级反 Kuznetsov，对 \(H_1>1\) 的一般宽窗实质强于只按射影大筛计数。

## 1. 原缺位、自由素、全周期与远时间

记 \(p\) 为真漏素，\(M=L/p\asymp N^3,\ m=AE,\ y_*=(LS^2)^{-1},\ \theta=7/64,\ \mathcal D=N^4S^2\)。每个真方向独立做，四色仅按 ellrawleftsphericalsignedproper 修订 §3 在**已有号四异和**内取四色期望，确保以下各臂色各看自身。原第1个匹配的 \(n/(n-1)\) 不看 \(p,j\)。由于原输入在全部 \(L\) 素上单位，而两份旧复制有同一整周期，这一方向的精确贡献为
\[
 \frac1{\mathcal D}\sum_{z,z'}\frac{a_z\bar a_{z'}}{p+1}
 \sum_{f\ {\rm new}(M)} \frac{w_{B_0}(f)}{1+a_p}\,\widetilde k(t_f)
 \langle P_{m,M}^{\,y_*},f\rangle\,\int_0^\infty f(iy)\,\frac{dy}{y}.
 \tag{1}
\]
在此式中 \(1/(1+a_p)\) 在 \(f\) 和**之内**，\(a_p=\sqrt p\,\lambda_f(p)/(p+1)\)；\(B_0=(D_o,M)\)，方向的原 \(U_1U_2=Q_o,D_1D_2=D_o\)。不预先依 \(f\) 换任何左表。真种子为旧 \(b^2(y_*/Y)e(mx)\)，不是 \(M^{-1}S^{-2}\)。完整周期的旧正线配平才有 (1)；不向逐 \(k\) 窗作此断言。

展开 \(1/(1+a_p)=1-a_p+O(N^{-1+2\theta})\)。定其它三素，按 \(\delta|(A,E)\) 真 Hecke 反演拆 \(\lambda_f(A/\delta)\rho_f(|E|/\delta)\)。领项可先合 \(p\)：给 \(E\) 后先从同臂未漏的素读另一端的有号短 \(e\)（长度 \(JG<N\)），由 \(e u'd'-E=e'ud\ne0\) 或倒序读 \(p\)，每真 \(E\) 仅软多人；共 \(O(NJ^2)\) 个，故 \(\|\Gamma\|_2\lesssim\sqrt N J\)。所有平滑比例（特别 \(p/N,|E|/Y\) 与真输入 \(K_{it}\)）共同 Mellin 分离，故相同源在每一模式只用一次。\(-a_p\) 的 \(\lambda_f(p)\) 在 \(p\nmid AE\) 时真正移至 \(\rho_f(p|E|/\delta)\)，新输出先由其非零索引读 \(p\)，仍同一源范、另有 \(N^{-1/2}\)。余项则**先固定** \(p\)，每 \(p\) 源范 \(J\)，多付 \(\sqrt N\)。这里及下文 \(\lesssim\) 余 \(A^{o(1)}\)，真两号的 \(E\) 各取其原 Fourier 号。

在每个真 \(y\)-档，出端用 \(W_M\) 得 \(q_{\rm eff}=\min(1/y,My)\)；此法只作绝对谱预算，回几何保原 \(iy,B_0\)。非零输出 \(|k|\asymp K\lesssim q_{\rm eff}(1+|t|)\)；\(Ky_\mathrm{eff}\gg1+|t|\) 真实 \(K\)-Bessel 保任意幂尾，\(q_{\rm eff}<1\) 的两无限侧可积。源 \(Y\le N^2JG<M\)，谐测度用 \(|\rho_f(1)|^2\) 及通常归一；真 \(S\sqrt L\,\sqrt{K/q_{\rm eff}}\) 后领项标尺 \(\sqrt N J/S\)。令 \(n=\log_A N,\ s_0=\log_A S,\ h=\log_A H,\ f_0=\log_A F,\ q=\log_A q_{\rm eff}\)，\(\vartheta=|\Im t_f|\)；实谱按0及多项式 \((1+|t_f|)^C\) 理解。对固定偶数 \(d=4,6,8\) 取 \(2d/(d-2),2,d\) 次 Hölder，径核**以前**的领项指数为
\[
 B_d(q)-g_d(q)\vartheta,\quad
 B_d=n/2+h-s_0+(1-3n)/d+(q/2-3n/d)_+,\quad
 g_d=1-n-2s_0+(1-4/d)(6n-1)+(6n/d-q)_+.                    \tag{2}
\]
证明：固定好频 \(A/\delta\) 的普通四矩为 \(1+A/M\)（先 Hecke 平方，再用 [Pascadi Lemma G (3.28)](https://arxiv.org/pdf/2404.04239#page=17) 的单数二矩）；其二矩带 \(X_A\asymp M^2/A\) 的例外权，插值得 (2) 的 \(1-4/d\)。真源用 Lemmas H,I 的空几何 \(X_E\asymp M/Y\)，抵入力 \(LS^2/(AY)\) 留 \(NS^2/A\)。在 exact new 上 \(k\) 即使与 \(M\) 有交也用真正新向量 Hecke 关系（降约因子与 \(M\) 互素）。\(d/2\) 次积的长度 \(K^{d/2}\)，系数平方质量 \(\lesssim K^{d/2}\)：每个合指标 \(m'\) 的原乘积为 \(m'b^2\)，除数软重，\(b\ll K^{d/4}/\sqrt{m'}\)，再合平方。领 \(X=(c M/K^{d/2})\vee1\) 的 (3.29)（小固定 \(c>0\)），取 \(d\) 次根。真实出端 \(K/q_{\rm eff}<1\) 时的 \(\sqrt{K/q_{\rm eff}}(q_{\rm eff}/K)^\vartheta\) 保证上界最大可取 \(K=q_{\rm eff}\)（空模带权在小 \(K\) 只增强）。有关射影/谱筛的规范见上述论文 Prop. E、Lemmas G–I、前件 leftsphericalsignedproper §§1–2。

两校正对全部 \(y\) 不回几何：用 \(d=4\)，\(K^2\lesssim M\)，一阶的新增输入长度 \(N Y\)，二阶误差的 \(X_E\) 可领。令 \(z=\log_A Y,\chi(t)=r(\sqrt{a^2+t^2}-a)\)。上界分别是
\[
 h-s_0+(1-3n)/4+(z-2n)_+/2+(4n+2s_0-1-z)_+\vartheta+\chi(\vartheta),\quad
 n/2+h-s_0+(1-3n)/4+(-1/2+2\theta)n+(n+2s_0-1)_+\vartheta+\chi(\vartheta).
\]
在 \(0\le z\le2n+h+f_0,\ 0\le\vartheta\le\theta\) 最紧 \(-.0054099,-.0540285\)。这避免把一个未合 \(p\) 的 \(O(a_p)\) 误作小。

若 \(q\le3n/4\)，直接 (2) 用 \(d=8\) 付，实轴 \(\le-.0039917\)，互补原 \(\chi\) 亦足。其余真实 \(y\) 只在 \(N^{-9/4}\lesssim y\lesssim N^{-3/4}\)。按固定外实 \(y\) 的倍档**先于合 \(p\)**选 \(d\) 与短时间 \(\rho\le.279\)（末节给可复算规则）。写原 Abel 投影 \(g=g_{\rm sh}+g_{\rm far}\)，\(g_{\rm sh}=g\,\omega\) 用 \(|v|\le\rho\log A\) 的偶降平顶、宽1过渡。若 \(\rho=0\) 表直接用全谱界；否则 \(\rho\ge r\theta/\sqrt{a^2+\theta^2}\)，真实远表在互补处的增量至多
\[
        a(\sqrt{r^2-\rho^2}-r)+\rho\vartheta.                             \tag{3}
\]
在实轴任意幂衰减由实际平滑导数给出。末节验证 (2)+(3) \(\le-.0012\)。只有同一 \(y\)-档的短表领项暂放完整 \(\Gamma_0(M)\) 后回几何，四阶/八阶估计不替换这个实帽。

## 2. 回三素几何：真实 p/v 与两座实际稀进程

先看漏 \(p\in Q_o\)，定称 \(p=u,\ M=u'dd'\)。在点 \(iy\) 令 \(\sigma=p u'y\)。精确 KY 的下行 \(\sqrt{dd'}(u'v,l)\)，\((v,dd')=(l,u'v)=1,\ v>0,\ l\ne0\)。高 \(v\) 两相为 \(e_v(Ae/(dl))\) 与 \(e_{u'v}(-Ap e'/(d'l))\)，其径比 \(H_\gamma=(l^2+(v\sigma/p)^2)/(\sigma S^2)\)。若缺 \(p\in D_o\)，以 \(\sigma_0=Q_o y/p\) 回原 \(W_{D_o/p}\)；两真有限相同时互反，互换带号 \(l^*,v\)、交换本臂 \(u,d\) 后置 \(\sigma=1/\sigma_0\)，完全同上述，至共轭；修相详式已在 leftsphericalsignedproper §3，\(l^*\ne0\) 因 \(Q_o>1\)。真 \(p|v\) 并未在前一表示排除。下面 \(\sigma_{\rm ref}=N^2y\) 或 \(1/(Ny)\)，固定 \(t=\log_A\sigma_{\rm ref}\)，\(\sigma/\sigma_{\rm ref}\asymp1\) 仅进共同可积实分离。此时 \(q=\min(n+t,2n-t)+O(1/\log A)\)，与选时间的固定外量相容。

径比 \(H_\gamma\sim\mathcal H=A^\xi,\ |\xi|\le\rho+O(1/\log A)\)。记 \(B=S\sqrt{\mathcal H\sigma_{\rm ref}},\ V_m=NS\sqrt{\mathcal H/\sigma_{\rm ref}}\)，实际 \(v\sim V\lesssim V_m,\ |l|\lesssim B\)。若 \(v\asymp V_m\) 且不比其低一固定小倍，保本相；否则 \(|l|\asymp B\)，两臂先互反到 \(dl,d'l\)。照前件 §3 (4) 令 \(x=x_c+(H_\gamma/\Lambda_0)\zeta\), \(\Lambda_0=AJG/(N^2S^2)\)，使 \(|x_c|=O(1)\)，真实 \(\zeta\) 相各臂可分、与 \(v,l\) 无关。原两臂真系数、额外四色孔、各紧尺度正规 Fourier 模及 \(p/(p+1)\) 全保。这里可用更精确的积分包
\[
 \mathcal H^{-1/2}\,A^{a(\sqrt{r^2-\xi^2}-r)+o(1)}.                      \tag{4}
\]
确实在 \(Y'\asymp H_\gamma\) 必有 \(d(i,X+iY')\ge|\log H_\gamma|-O(1)\)；前件 (4) 的逆 Abel \(F^j\partial_F^j\) 积分只从该距离以上开始，所有固定阶导的 Abel 包在该处有显示的指数（\(\rho<r\) 留固定余量），故在作水平 \(\zeta\) 的 \(L^1\) 以前即可提该因子。截边的紧卷/过渡只损软。每个模式在同一物理 \(p,v,l\) 上一次 Cauchy，连 (4) 以前的原标尺 \(\sqrt{\mathscr L\mathscr R}/(N^5 S^2)\)。这两正票都含真正 \(p\) 的原次数。

令 \(K_l=1+NS^2/(VB)\)。大 \(v\) 记 \(K_R=K_l,K_L=1\)，小 \(v\) 则 \(K_R=1,K_L=K_l\)。右票有三个真估计
\[
 \mathscr R\lesssim \min\{R_o,\ R_n+R_e\},\quad
 \begin{cases}
 R_o=N^4J(B+JG)(V+NB K_R),\\
 R_n=N^4J(B+JG)(V+B K_R),\\
 R_e=N^3J(V+NJG)(B+V K_L)\,1_{V\gtrsim N}.
 \end{cases}                                                             \tag{5}
\]
原 \(l\) 非零小档 \(B'<B\) 在大 \(v\) 时先用 \(K_R'=1+NS^2/(VB')\)；\(B'K_R'\le B K_R\)，(5) 可用所列 \(B\)。证明：在正平方先 Cauchy \(O(N)\) 个 \(d'\)，定 \(d',l\)，右相在 \(q_1=d'|l|/(A,l)\) 的变量 \(p/v\)，不用 \((p,l)=1\)。每个给定的真实 \(e'/u'\) 软重，模 \(q_1\) 同类的不同既约数间距 \(\gg q_1/N^2\)，故最多 \(1+NJG/q_1\) 束。若 \(p\nmid v\)，实数 \(p/v\) 本原且只一对；定有限剩余与长度 \(O(N/(V K_R'))\) 的实斜率区间，不同者间距 \(\gg q_1/V^2\)。取 \(O(K_R')\) 个斜率块，中心的实修正放到各 \(e'/u'\) 权，块内依 \(p/v\) 的伸缩变量以有界导数分离。所有块按完整有限 Parseval 共付 \(O(NV+q_1 K_R')\)，每块原源能 \(\lesssim NJ(1+NJG/q_1)\)。对 \(l\) 用实际 \(\sum_{|l|\sim B'}(A,l)\lesssim B'\)，再合 \(d'\) 得 \(R_n\)。不作 \(p/v\) 采样时定单个 \(p\)，用 \(d'|l|/(Ap,l)\) 与真实 \(\sum_{|l|\sim B'}(Ap,l)\lesssim B'\) 得 \(R_o\)，包括所有 \(p\)。若 \(p|v,\ v=pw\)，右原相按 \(u'w\)；小 \(v\) 的互反实幅 \(\lesssim K_L\) 不丢。改为先 Cauchy \(u'\)，定 \(p,u',w\) 在 \(q_2=u'w/(A,w)\) 上完 \(l\)（分 \(O(K_L)\) 个实块）。每类 \(e'/d'\) 至多 \(1+NJG/q_2\)，\(w\asymp V/N\) 的除数均值给 \(R_e\)。此处允许 \(u'|w\)，只逆真单位 \(d',l\)。

左票把整个正的 \(l,v\) 窗先用共同非负光滑帽上包，保分别的 \((v,d)=1\) 及 \((l,v)=1\)；大 \(v\) 可扩 \(|l|\ll B\)，小 \(v\) 原 \(|l|\asymp B\) 保其非零紧帽。异真 \(d_1,d_2\) 给 \(D=d_1d_2,\ 0\ne\Delta=j_1g_1d_2-j_2g_2d_1,\ (\Delta,D)=1,\ |\Delta|\ll NJG\)。固定 \(D,\Delta\) 两个非零短 \(j_i g_i\) 真由模 \(d_i\) 唯一。对 \(b\sim b_1\) 分 \(b=(g_1,g_2)\)：每个源格的真实 \(p\equiv d_i(g_i)\) 只有 \(O(1+Nb_1/G^2)\) 个（另仅约数重）；总票固定 \(p\) 后 \(d_i\equiv p(b),\,|p-d_i|\lesssim NG/F\)，故合 \(b\sim b_1\) 至多 \(N^3(G/F)^2J^2/b_1\)，此时 \(g_i|p-d_i\ne0\) 各只软多。于是合权后的本原方向
\[
  \|\gamma(D,\Delta)\|_2\lesssim N^2 J/F,\qquad
       \sum_D\|\gamma(D,\cdot)\|_2\lesssim N^3J/F .                       \tag{6}
\]
同 \(d\) 是正子块，先对 \(g|p-d\) 作软 Cauchy，只剩一个 \(g\)；非零 \(\Delta=g(j_1-j_2)\) 对 \(D=d\) 本原。给 \(d,\Delta\) 读 \(g\)，再 \(p=d+g\ell\) 只有 \(O(N/F)\) 个，\(j_1,j_2\) 至多 \(O(J)\) 对。总票 \(\lesssim N^2(G/F)J^2\)。其对应两范为 \(N^{3/2}J^{3/2}\sqrt G/F,\ N^2J^{3/2}\sqrt G/F\)。同 \(d,\Delta=0\) 是 \(j_1=j_2\) 的真 \(N^2J VB\)。没有把单 \(d\) 的厚钟当成各模全异。

## 3. 两层真实完整算子：先读射影频，再逆两伙伴的混尖点

在下列公式 \(l\) 为真实整钟而 \(k\ne0\) 是**这一轮**的 \(l\)-Poisson 频，不是 (1) 的出频。除对角，所有 \(k=0\) 的总价 \(\lesssim BN^3J^2\)：固定非零整数 \(A\Delta\) 按 \(v\) 合 \(c_v(A\Delta)/v\) 的绝对值（\((D,v)=1\)）。若小 \(v\) 返到 \(v\) 模有附加实相 \(e(-A\Delta/(D v l))\)，共同 Mellin 后该 DC 的 \(\widehat\Phi_{\tau}(0)\) 任意幂衰减，配每 \(\tau\) 的 Mellin 系数点态 \(O(1)\)；不是把 \(\sqrt{K_L}\) 乘给 DC。

第一途径把 \(a_1=(A,v),\,v=a_1 v_0\) 分开，\(A_1=A/a_1\) 在 \(v_0\) 真单位。小 \(v\) 返相的 Mellin 总费用 \(\ll\sqrt{K_L}\)，每模式的原源仅多 \((|\Delta|/D)^{i\tau}\)。给 \(v_0\) 的 \(l\) 非零 Fourier 进射影 [#571(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md)；有限页由各实际 \(l\) 单位的加性字符生成、无穷补零，故最后素幂层均值零。精确概率范有两法：直接完整有限 Parseval（含零频亦可）给 \(O(1/B+1/v_0)\)；或去上述实 DC 后对 \(\Phi(l/B)|l/B|^{-i\tau}\) 作实 Poisson，\(\sum_{k\ne0}|\widehat\Phi_\tau(kB/v_0)|^2\lesssim v_0/B\)（活 \(\asymp|\tau|\) 区二导数给 \(O((1+|\tau|)^{-1/2})\)，非零点数不用虚 \(+1\)，外尾分部）。同一模类的合并额外重数 \(\lesssim1+K_L/B\)；在远 \(|\tau|\) 取相应快降尾。大 \(v\) 直接 \(\tau=0\)，小 \(v\) 的 \(l\) 帽离零。除去 \(k=0\) 后的页等于全页减单位逆和的常 Fourier 分量，仍本原（其单位加频是 \(A_1 l^{-1}\)）。\(\sum_{v_0\asymp V/a_1}W_*(v_0)/v_0\lesssim1\) 只用**整模平均**，不逐点丢阶乘。对原方向盒面积 \(N^3JG\) 用 (6)，得异 \(d\) 的非零上包
\[
 S_1=B(N^2J/F)(V+\sqrt{N^3JG})\sqrt{K_L}
       \min\!\left(\sqrt{1+V/B},\,\sqrt{(V/B)(1+K_L/B)}\right).          \tag{7}
\]
同 \(d\) 的范、面积都更小。\(v|A\) 的低模1只用前述 \(k=0\) 加原绝对 \(O(BN^3J^2)\)，对每个真实倍档仅软多 \(v\)。平凡全票另可取 \(N^3J^2 VB\)。

**第二途径，是大径比的关键。** 当 \(VB\gtrsim NS^2\)，上述整平方的 \(l\) 窗在小 \(v\) 返相的正规实幅 \(\ll1\)，故可先在 \(\Delta/D,v,l\) 的紧档共同有界分离。在此途径**不**预切任何 \((A,v)\) 分母。对每个 \(D,\Delta\) 真 \(l\)-Poisson 给
\[
 \sum_{\substack{v\asymp V\\(v,D)=1}}\frac Bv
 \sum_k\widehat\Phi(k B/v)\, S(A\Delta\bar D,k;v)\,\phi(v/V).            \tag{8}
\]
额外归一模在 \(\gamma,\phi,\Phi\)；原 \((l,v)=1\) 正是单位和允许 \(k\) 在 \(v,D,A\) 任意非单位。\(k=0\) 已单付。因 \(D>1\) 且平方自由，真实 \(\infty,0\) 两尖点的模为 \(v\sqrt D,(v,D)=1\)，Kloosterman 是 (8)（\(\bar D\) 放在第一或第二端相同，按单位换元）；没有对角。见 [Kıral–Young Prop.2.6](https://arxiv.org/pdf/1710.00914#page=5)、[Pascadi Prop.E](https://arxiv.org/pdf/2404.04239#page=15)。故 (8) 的外因子为 \(B\sqrt D\) 而无需任何额外 \(D\)。四个实际 \(\Delta,k\) 号逐一使用含全纯/两种 Maaß/连续的正确混尖公式。

定 \(|\Delta|\asymp T,\ |k|\asymp K,\ K_c=1+V/B\)。实际正恢复式的窗口变量 \(x_0=4\pi\sqrt{A T K/D}/V\ll(1+K B/V)^{1/2}\)，因 \(T/D\lesssim JG/N,\ AJG\lesssim N^2S^2,\ VB\gtrsim NS^2\)。把 \(\phi(v/V),\widehat\Phi(kB/v)\) 视作 \(x/x_0,|\Delta|/T,|k|/K\) 紧档上的共同函数，以后二变量取 Mellin；远 \(KB/V\) 原光滑 Fourier 尾能吸所有固定的导数/谱多项式。小 \(x_0\) 的同号 \(J\) 与异号 \(K\) 变换在实谱仅软并有可积高谱尾，互补多 \((1+x_0^{-2})^\vartheta\)，由小参 Poisson/Bessel 展开或上述 Prop.E 的变换积分；\(t=0\) 的对数亦软。对 \(A\) 在 \(D\) 良素的 Hecke 反演及实际顶点界 \(|\lambda(A/\delta)|\lesssim A^\theta,\ \delta|(A,\Delta)\)，两处普通正谱筛给 \(\|\gamma_D\|_2\sqrt K\sqrt{(1+T/D)(1+K/D)}\)。可取全谱的 \(W_D\) 本征基，故 0 尖点只是真实符号或 Eisenstein cusp 的置换。例外输入和输出分别领 \((cD/T)\vee1,(cD/K)\vee1\)，由 (3.29) 在无模带中同估，不在非正迹取绝对后称它消去。两者抵 \(x_0^{-2\vartheta}\) 后，最粗余 \((1+V^2/(A D))^\vartheta\)，并保真实 \(1+K/D\)；若 \(K>D\) 即使用较小的输出权1也比形式 \(D/K<1\) 更好。这里 \(T<D\)（两种 \(D\) 均真）。于是以 (6) 合全部真实 \(D\)，异/同 \(d\) 两个非零票分别有
\[
 \begin{split}
 U_2&= B N^4 J F^{-1}K_c^{1/2}A^\theta
                  (1+V^2/(A N^2))^\theta,\\
 U_1&= B N^{5/2} J^{3/2}\sqrt G F^{-1}K_c^{1/2}
          (1+K_c/N)^{1/2} A^\theta(1+V^2/A)^\theta .                   \tag{9}
 \end{split}
\]
对 \(U_2\) 已用 \(K_c\ll N^{5/4}\ll D\)（本处固定 \(t\in[-n/4,5n/4]\)）。(9) 的小对角分母非 \(d^2\)；即使只保输一侧无模储备也足。原整数 \(A\) 固定未平均；内层的 \(\lambda(A/\delta)\) 只作传统点界。两次开谱的 \(t,\Delta,k\) 各在它自己原有的正/有号步骤，未给外原始级取一个杜撰的符号小量。

综合 (7),(9)，非零部分可取 \(Z=S_1\)，若 \(VB\gtrsim NS^2\) 则再取 \(Z=\min(S_1,U_1+U_2)\)。因此
\[
 \mathscr L\lesssim
 \min\{N^3J^2VB,\ N^2JVB+ BN^3J^2+Z\}.                                \tag{10}
\]
合 (4),(5),(10) 是不依未知 \(A\) 分解、保真正几何窗口的可复算上界。

## 4. 二次回扣；连续没有被当尖点

只对第1节领项的 \(p\) 取完整 \(M\)。其每个二级旧向量 \(M_1|M,M_1\ne M\)，在同一 \(iy,B_0\) 逐其它缺素按 Gram 逆再展；若 \(w=\omega(L/M_1)\ge2\)，包括已取出的真实 \(1/(p+1)\) 总至多 \(N^{-w}\)（各其它素的 \(1/(1-a_l^2)\) 有界），还有一个真实输出 \(f_1(ib y), b|M/M_1\) 及只依已定素/形式的 \(W_{(B_0,M_1)}\) 符号。输入 \(m\) 在整个 \(L\) 单位故只有首复制。此处的 \(p\) 仍先合，源 \(\sqrt N J\)；\(b\) 不看 \(p\)，折低层本身的 \(W_{M_1}\) 后 \(q_1\le\sqrt{M_1}\)，只用普通二范、真 \(\rho_{f_1}(k)\) 不要求 \(k\perp M_1\)。故同一截短时间、同一有限 \(y\)-档上界指数为
\[
 (3/2-w)n+h-s_0+\theta+(z-(4-w)n)_+/2+
               (4n+2s_0-1-z)_+\vartheta+.279\vartheta .
\]
全参数三项上界 \(-.0523223,-.1899713,-.3276203\)。不是把原全周期的正旧线强塞到局部 \(y\)-窗。辅助连续按 [KY (3.4)](https://arxiv.org/pdf/1710.00914#page=8)：定实际平方自由 \(v_c|M,\ v_c^*=v_c B_0/(v_c,B_0)^2\)。归一入端 \(\lesssim S\sqrt{L/M}/\sqrt{v_c}\)；去水平常项的出端非零和 \(\lesssim y^{-1/2}/\sqrt{M v_c^*}\)，用每真 \(K\) 的 \(\sum_{0<|k|\lesssim K}(k,v_c^*)\lesssim K\) 和真实 Bessel 尾。此有限 \(y\)-带的两个水平常幂各自 \(\ll\sqrt y\)（临界线散射矩阵酉），无跨无界轴的发散积分。短乘子实轴、实际平滑模给可积尾。因 \(N^{-9/4}\lesssim y\lesssim N^{-3/4}\)，连总真标签与 \(1/(p+1)\) 归一，连续两类均 \(\lesssim J^2/(S N^{7/8})\)，指数 \(\le-.2341517\)。全域常函数投影为零（真 \(m\ne0\)）。可先以截尖的光滑 test 做展开再在此紧 \(y\)-带取极限，非零系数及常幂上包均已单列。辅助几何两次混尖口的 \(D>1\) 与 \(B_0>1\) 都没有身份下行。

## 5. 覆盖全部真实半轴的有理区间证书

给出复制 (2)–(10) 跨实档最大值的伪码；区间均包含端点、四则逐端外扩，根号只取正根。参数 \(n\in[.275278,.275298],\pi\in[.499572,.499592],\eta\in[.061686,.061706],s_0\in[.326722,.333542]\)，故甚至允许这四数独立；\(h=n+s_0+\pi+\eta-1,\ f_0=n+s_0-\pi-\eta\)。各界关于 \(J,G\) 用其最大 \(H,F\)，(6) 中 \(F^{-1}\) 全 \(G\) 一样。这里 \(x_+=\max(x,0)\)，两数和在指数上写 max，区间的 max/min 都逐相应端点算。审计可用如下纯区间覆盖，无需相信只枚举几何盒角。缺一局部常数的 \(\gtrsim\) 比较可将真档向外宽 \(O(1/\log A)\)，下列阈值有固定余量。

1. \(\mathcal T=[-n_{\max}/4,5 n_{\max}/4]\) 从左端起按 .002 等分（最后不足照取）。对每个小格 \(t\) 用 \(q^+=\min(n^++t^+,2n^+-t^-)\)。从 \(i=0,\ldots,290\) 顺次测试 \(\rho=i/1000\)，正 \(\rho<r\theta/\sqrt{a^2+\theta^2}\) 跳过。取第一个有 \(d\in(4,6,8)\)（依次）的下列上界 \(<-.0012-5\cdot10^{-13}\)：
\[
 b_d^+=1.5n^++\pi^++\eta^+-1+(1-3n^-)/d+(q^+/2-3n^-/d)_+,\quad
 c_d^-=1-n^+-2s_0^++(1-4/d)(6n^--1)+(6n^-/d-q^+)_+;
\]
零 \(\rho\) 用 \(b_d^++\max(0,\chi(\theta)-c_d^-\theta)\)；非零用
\(b_d^++a(\sqrt{r^2-\rho^2}-r)+(\rho-c_d^-)_+\theta\)。每个小格均有选择，最大 .279，有202个格需要短几何。因为 \(\vartheta\) 上的最大在0或 \(\theta\)，这是真补谱也控制的共同规则，而非给每个 \(p\) 自选。

2. 对每个非零 \(\rho,t\) 及“大 \(v\)”与“小 \(v\)”两类，从盒 \((s_0,t,\xi,v)\in[\underline s,\bar s]\times t\times[-\rho,\rho]\times[0,.82]\) 开始；这里最后一个 \(v\) **仅在本证书**表示 \(\log_A V\)，大 \(v\) 时不作为独立坐标，取其区间退化占位 [0,0]。令
\[
 b=s_0+(\xi+t)/2,\ d_m=n+s_0+(\xi-t)/2,\ c_2=(3n+h+f_0)/2 .
\]
大 \(v\) 直接置 \(v=d_m\)；小 \(v\) 若下端 \(>d_m^+\) 则空，否则只将其上端截至 \(d_m^+\)。\(k=(n+2s_0-v-b)_+\)，大档 \((k_R,k_L)=(k,0)\)，小档反之。
\[
\begin{array}{ll}
 r_*=4n+h+\max(b,h+f_0),&
 r_o=r_*+\max(v,n+b+k_R),\quad r_n=r_*+\max(v,b+k_R),\\
 r_e=3n+h+\max(v,n+h+f_0)+\max(b,v+k_L),&
 R=\min(r_o,\max(r_n,r_e)),\\
 L_d=2n+h+v+b,\quad L_z=b+3n+2h,& L_b=3n+2h+v+b,\\
 L_s=b+2n+h-f_0+\max(v,c_2)
        +\tfrac12\min((v-b)_+,v-b+(k_L-b)_+)+k_L/2 .
\end{array}
\]
若 \(v^+<n^-\) 令 \(r_e=-\infty\)。若区间 \((b+v-n-2s_0)^-\ge0\)，设 \(k_c=(v-b)_+\)，以
\[
 \min\!\left(L_s,\max\!\left\{
 b+4n+h-f_0+k_c/2+\theta[1+(2v-1-2n)_+],
 b+\tfrac52 n+\tfrac32 h-f_0/2+k_c/2+(k_c-n)_+/2+\theta[1+(2v-1)_+]
 \right\}\right)
\]
替换 \(L_s\)；这正是 (8),(9) 的真实适用条件，边界模糊的一侧只用原 (7)。最后 \(L=\min(L_b,\max(L_d,L_z,L_s))\)。以 \(\xi_*=\max(0,\xi^-,-\xi^+)\)，验
\[
 \big[(L+R)/2-5n-2s_0-\xi/2\big]^+
           +a(\sqrt{r^2-\xi_*^2}-r)+5\cdot10^{-13}\le-.0010 .
\]
通过则收叶；否则在 \((s_0,t,\xi,v)\) 的**原盒**中沿最宽维的中点二分（等长选先列维），只在 bound 内临时截 \(v\)，不反改盒。所有节点均正常结束：小、大两类成功叶分别158650、58398，总访问433692（含空子盒）；最长维尚未小于 .0001 即已过。端点的平方根也可平方验或用 15 位外包。这里不是把口袋中的中点拟合作证明。

综上，临界原第一父的四个单漏在全实际 \(y,k,E\)、全普通 \(g,j\)、指定 \(A\) 下各过；配原 19:59 A 档其 .00070 前置余量留 .00069。最高四素的低谱有号矩未估。


---

## sourcei56centralunmarked

# I‑56 第一盒：实际无局部号的整个中央首矩有号消去，不只是在中心值上辨识一个形式投影

固定原偶数 \(A\)。沿 [#551 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/551-counting-before-the-residue-average.md) 所据的 [#517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 第一盒，**不是** #551(1) 的逐槽绝对值版。使用 sourcei56rolecompanions (1505′)–(1511′) 同一真表和同一径核，下面真正估计这篇 (1511′) 中的完整无标号项 \(1=w_L\)；不只给它一个闭合式。关键是比较**所有**实际样本和其自身的水平平均，不再只校准未添的密样本并上包其余水平常项。未把有号全迹的小量移到任意按谱选过的子族。

## 1. 要估计的量及两处坐标不能混用

记 \(N=A^{.40990\ldots .41010},\,S=A^{.199815\ldots .200060},\, J\le A^{.172660+o(1)},\,G\le A^{.047760+o(1)},\,M=N^2\)。每个真实 \(z=(u,d,g,\ell,j)\) 保 \(u,d\asymp N,\ u-d=g\ell>0,\ n_z=ud,\ x_z=jg/n_z,\ 0<|j|\asymp J,\ g\asymp G,\ AJG\lesssim M S^2\)。原左右真素角色已按 (1466′) 颜色分池，指定有界表及真实光滑 \(j\)-帽按 (1505′) 先在原正阶段分离，单模写 \(a_z=c_{u,d,g}f(j/J)\)。Dyad、正负与帽的统一性同前稿，不允许任意依 \(j\) 的新号。可对两个有界左表、右表用极化，若两真 \(j\) 帽不同则全程双线性 Cauchy，或分别归同公共平顶作 Fourier。

\(L=[u,u'][d,d'],\,C_*=(u,u')(d,d'),\, b_1=ud/C_*,\,b_2=u'd'/C_*,\, E=b_2jg-b_1j'g'\)。\(N^2\lesssim L\lesssim N^4,\ (A,L)=1\)。令 \(P_{AE,L}\) 为 (1468′) 当时的原非零种子 Poincaré 级数；本文归一内积、\(\rho_f\)、卷积 \(\tilde k_\nu\) 以及实权见 (1473′)–(1478′)。定义
\[
 \mathcal U_\nu=\frac1{M^2 S^2}\sum_{z,z':\,E\ne0}a_z\bar a_{z'}
 \sum_{f\in\mathcal B_{\rm cusp}(L)}
 \tilde k_\nu(t_f)\,\langle P_{AE,L},f\rangle
             \int_0^\infty f(iy)\,\frac{dy}{y}.                       \tag{1512′}
\]
真实整轴自然使反射奇、全 Fricke 负及额外旧素的负向量为零；其余系数是 (1478′) 的真实 \(\rho_{f_0}(1)L(1/2,f_0)\) 乘 Gamma 和旧基归一。**除此之外不选任何局部符号**，并包括互补。对任一 \(E\) 实际级由该端对决定；并非一份任意固定级的算子范。本稿给 \(|\mathcal U_\nu|\lesssim A^{-.00230+o(1)}\)（下述半径），含真八异全支、所有 \(A\)-素门与任何一个预选精确共享型。后者由 §4 的独立符号隔离，不是从一个有号总和任剪标签。

暂取物理方向 \(U_o=1,\ D_o=n_z\)，**整页，不扣任何密样本**。此页只用于估算 (1512′)，无需把它整个加到原正母。单臂有限相是 \(e_R(Ajg\,\overline{n_zs})\)，\((s,R)=(R,n_z)=1\)，真帽与实相仍是 (1505′)。每端对给 \(P_{AE,L}\circ W_L(\sigma W)\)，所以尖点整周期恰为 (1512′)。在 \(B=L,\ q=1\) 的原坐标 \(y=\sigma\)，对每个 \(W=X+iY\)、每个 \(\sigma>0\) 将实际几何值记作 sample，将其真实 \(x\)-水平平均记作 DC；这时单位类 \(s(R)\) 在不动的有限相中，实帽作 \(s+R x+R\sigma X\) 平移。请注意这是真 \(P_{AE,L}\circ W_L\) 在 \(x+\sigma W\) 的平均，**不是**对普通 \(B=1\) 的另一半先取常项。令 \(\mathcal V_\nu\) 为上述 \(\sigma\in(0,\infty)\) 的整 sample−整 DC 之真实有号合，先只用 \(E\ne0\)。

## 2. 空样本带及该处未消失的常项

写 \(Y'=\Im(-1/W)=Y/|W|^2\)。对 \(s\ne0\)，就算将 \(R\) 放宽为任意实数，仍有
\[
 \frac{|R\sigma W+s|^2}{\sigma Y}\ \ge\ \frac{s^2Y'}{\sigma}.
\]
\(s=0\) 的真实本原点只有 \(R=1\)；其原径帽要求 \(\sigma/Y'\asymp S^2\)，故它也不在 \(\sigma<c_1Y'/S^2\)，其中 \(c_1>0\) 仅随固定紧帽。这一低带的 sample 严格为空，不论 \(A,g,j\)；但其 DC 不能删。由 (1496′) 原 \(q=1\) 真非零 \(m=AE\)，每对在固定 \(W\) 的 DC 绝对值为 \(\lesssim S\sqrt{\sigma Y}\)（软对数可积），这里用 \(\sum_{R\le T}(R,m)/R\ll\tau(|m|)(1+\log^+ T)\)。故积分至 \(c_1Y'/S^2\) 后仅 \(\lesssim\sqrt{YY'}\le1\)。按所有原端对 \(\lesssim M^2J^2\)，这一带
\[
                |\mathcal V_{\nu,\mathrm{low}}|
                  \lesssim M_\nu J^2/S^2,\qquad M_\nu=\nu(\mathbb H).
                                                                         \tag{1513′}
\]
所有 \(g\) 都是各固定 \(u-d\ne0\) 的真除数。不能在此无限低带虚补 \(m=0\)。

高带 \(\sigma\ge c_1Y'/S^2\) 才把 \(E=0\) 加回两端使其为整平方。每张真平方 sample 的 \(E=0\) 代价 \(\lesssim M_\nu J/N^2\)，用 (1469′) 真实 \(J C_*/N^2\)、本原椭圆 \(O(S^2)\) 与有效 \(\log\sigma\) 长度，各真实共享级按一次原权。对 DC 的临时零输入不读 \(\tau(0)\)：\(R\ll S/\sqrt{\sigma Y}\)；每个实积分长 \(\ll S\sqrt{\sigma Y}\)，单位均值至多1，故逐点 \(\lesssim S^2\)。高带中的 \(\sigma\lesssim S^2/Y\) 有对数长 \(O(\log A+d(i,W))\)，与同一个 \(J C_*/N^2\) 配即同价。低带没有这一步。

## 3. 不丢任何有困难的稀格，利用原椭圆面积与球面四阶矩

沿 (1507′)–(1509′) 的实际 dyad \(R=b_0 C\asymp V,\ b_0=(A,R),\,C\asymp C_0=V/b_0,\ w=R\sqrt{\sigma Y}/S\asymp w_0\ll1,\ Z\asymp S^2w_0/V,\ K=1+\Lambda/w_0,\ \Lambda=AJG/(MS^2)\lesssim1\)。在高带每个 \(W\) 的非空 \(w_0,V\) 至多对数多；\(Y,Y'\gtrsim A^{-O(1)}\) 及 \(R\ge1\) 给真实 \(w\) 软截下界。固定真 \(a(C)^*\)，允许的 \(s\) 在一个 \(C\)-进程与 \((s,b_0)=1\) 的实际剩余孔，其任意区间计数与相应水平密度的误差 \(\ll\tau(R)\)。这在 \(Z<C\) 时也成立，只是不再声称相对误差小。全部样本减全部 DC 直接对整实钟乘积作分部；相对于 \(Z C^{-1}\sum_{a(C)^*}\) 绝对正臂积分，单导数成本 \(C K/Z\)，不使用 (1508′) 对非密格留下的 1。在 \(R=1,s=0\) 处同一完整整数进程计数含它。不以某一格实际采样数约等于密度。

把 (1509′) 的完整平方库存在这一 dyad 乘 \(Z(C_0 K/Z)/(M^2S^2)\)。该上游的共原源、\((R,n_z)\) 单位、固定 \(u_0\mid jg\) 后 \(h=(u_0,g)\)、\(G/h\) 一费及 \(1/K\) 的真 Mellin–本原大筛，在此原封不动。具体该式给 \(GMJ(C_0+MJ/(C_0K))\)，故本固定 \(W\) 的两项至多
\[
               {GJ\over M S^2}C_0^2K+
                         {GJ^2\over S^2}.                                \tag{1514′}
\]
对 \(\sigma\) 的 \(dw/w\)、\(\eta\) 的两紧符号实窗均已在 (1509′) 的积分中；若某个 dyad 只在高带的部分 \(\sigma\) 出现，在同一正包中向外延拓，并用该 dyad **至少有一个实际 \(\sigma\)** 来约束 \(C_0^2K\)。不能逐个固定 \(\sigma,a\) 假设该附带平均已成立。由
\[
 C_0^2K\ \lesssim\ {S^2\over \sigma Y}\,
            w_0^2(1+\Lambda/w_0)
       \ \lesssim\ {S^4\over Y Y'},
\]
(1514′) 的第一项在点 \(W\) 最多 \(GJ S^2/(MYY')\)。指数不该取密度的最坏 \(e^{2d(i,W)}\) 后再将其在整个径球记满；在同一个真实径测度内
\[
 {1\over YY'}=1+(X/Y)^2,\qquad
 {1\over2\pi}\int_{\angle,\,d(i,W)=v} [1+(X/Y)^2]
      =1+\tfrac12\sinh^2 v\ \le\
 P_2(\cosh v)=\tfrac12(3\cosh^2 v-1).
\]
这是双曲面坐标 \(X/Y=\sinh v\cos\angle\)（交换 \(\sin,\cos\) 不影响）。右边等于参数 \(5i/2\) 的球函数；等价地可从 \((2\pi)^{-1}\int Y^{-2}d\angle=P_2(\cosh v)\) 直接验证。故
\[
 |\mathcal V_\nu|\lesssim
     \widetilde k_\nu(5i/2){GJ S^2\over N^2}
    +M_\nu\!\left({GJ^2\over S^2}+{J\over N^2}\right).                 \tag{1515′}
\]
这里 \(G\ge1\)，已吸收 (1513′)。在 (1509′) 的长项中未取逐 \(R,s\) 最大，实际 \(1/K\) 与导数费抵；短项的径矩允许估整个原始稀采样页。这正是与 rolecompanions 的区别。

## 4. 还原一个完整谱迹；可按物理共享型隔离，但不能去谱投影

从 \(\mathcal V_\nu\) 到 (1512′)，对每个真 \(E\ne0\) 才按 \(y=L^{-1/2}\) 折下半，折出 \(B=1,q=L\) 的另一种水平。这步**不说两个水平等于一份**。具体从 full sample 去两次各自高半的 DC，和从 full sample 去 \(B=L,q=1\) 的全 DC 之差，是 \(q=1\) 的低半 DC 减 \(q=L\) 的高半 DC。前者逐 (1496′) 不含 \(M_\nu\)，总 \(\lesssim \widetilde k_\nu(0)J^2/(S\sqrt N)\)。后者按 (1475′) 与角色估计 (1506′) 后的真 \((E,L)\lesssim C_* X_b^2\) 及 \(L\asymp N^4/C_*\)，合全部型 \(\lesssim M_\nu J^2X_b^2/N^2\)。反折可能的 \(R=0\) 种子在非零 \(m\) 的完整水平平均严格为0；其在被取 sample 的 \(y\ge L^{-1/2}\) 上也处于实际帽外，按 \(Y\gtrsim A^{-.17-o(1)}\)、种子高 \(1/(LS^2)\) 可直接看出。其余非零 Eisenstein 沿 (1475′) 后的真 \(vv^*=B(v,q)^2\) 与两半分别给
\[
 \lesssim \frac{J^2 X_b^2 C_*^{3/4}}{S N^3}
        +\frac{J^2}{S N C_*^{3/4}}
\]
每共享型，乘实线软包，不积分两个孤立发散常幂。没有改动任何尖点 Fourier 项。故 (1515′) 加上这几项即为 (1512′) 的**有号绝对值**上界。

选 (1511′) 同一真实 \(\kappa=5,\ {\cal R}=.170\log A\) 的非负紧径。由 (1479′) 的 Selberg 变换在 \(5i/2\) 的确切值，
\(M_\nu\lesssim A^{.004240+o(1)}\)，\(\tilde k_\nu(5i/2)\lesssim A^{.100331+o(1)}\)，\(\tilde k_\nu(0)\lesssim A^{o(1)}\)。第一项即使用独立最坏角也至多 \( .100331+.047760+.172660+.400120-.819800<-.09892\)；第二项最紧 \( .004240+.047760+.345320-.399630=-.002310\)；低半修复 \(.345320-.199815-.204950<-.05944\)，高半与非零连续均更负。于是得
\[
                |\mathcal U_\nu|\ \lesssim\ A^{-.00230+o(1)} .            \tag{1516′}
\]
这是原第一盒尺度的平方型首矩估计，非单个 \(L\) 或 \(f\) 的点界。包含从各保留级一起得来的低实及互补。若只取某个事前指定的确切共享型，对每个要求同一的角色，在单臂乘该角色真实素的独立 Rademacher 号；两端取同套号的期望恰是相同素指标。对要求不同的角色用 \(1-1_{p=p'}\) 容斥。每一项全程仍是 (1512′) 那一套可双线性极化的原平方正估计，真 \(j\)-帽不变，故 (1516′) 对各精确型（含八枚全异）分别成立。也可在这些型上扣除 (1488′) 已在同一核逐真起源绝对支付的整低级组、(1471′) 的全高实及三四共享；其余**合计**无额外 \(w_D\) 的低谱 signed 首矩同样小。不能因此称单个最高层已付。

在 (1511′) 的完整中央展开里，未标的一个项现在可按 (1516′) 直接扣。余下三个带实际角色号乘积的迹，与四号全等的受限迹 \(4\mathcal U_{\rm equal}\) 的有号关系为
\[
 4\mathcal U_{\rm equal}
   =\mathcal U_{w_{\mathfrak P_2}w_{\mathfrak X_2}}
    +\mathcal U_{w_{\mathfrak P_2}w_{\mathfrak X_1}}
    +\mathcal U_{w_{\mathfrak X_1}w_{\mathfrak X_2}}
    +O(A^{-.00230+o(1)}).                                                \tag{1517′}
\]
这里所有 \(\mathcal U_\omega\) 用 (1512′) 的同一真表、同一径核和原 \(\omega(f)\)；不是拿无标迹的绝对值来压受限迹。一般三个非恒角色、原 \(w_D\) 或主 first-box 结论均未过。


---

## sourcei56signeddc

# I‑56：把两份完整水平常项真正合回原振幅，并在非零 Ramanujan 主频作有号消去

对象是 sourcei56productperiod (1486′)–(1489′) 的**全轴**物理正父，及 sourcei56coloredfricke (1490′)–(1495′) 所述的同一来源、逐臂投影版本；两者分别估。固定原大偶数 \(A\)，不平均 \(A\)。记大、小左素的尺度 \(P_b=A^{.25995\ldots .26005}\)、\(X_b=A^{.14995\ldots .15005}\)，\(N=P_bX_b\)，右素尺度 \(S\ge A^{.199815}\)，\(G\le A^{.047760}\)，原非零 \(m\)-Poisson 频 \(|j|\asymp J\le J_*=A^{.172660+o(1)}\)。用同一 \(\delta_0=.0086\)。下文 \(\lesssim\) 可损任意小幂，亦包含有限颜色、对数和模式代价。

新结论针对**原有号**物理半轴水平 DC，而非对任意 \(j\)-权的点界：两真实半轴各自的总 DC 在 (1487′) 的 \(M_\nu M_2(B_{\rm triv})J_*^2/N^2\) 上再省 \(A^{-\delta_0}\)。所用的是 [#517 §2 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 在未取 #551(1) 绝对值时真正平滑的 \(j\) 帽、两份半素的真实公素位置与 \(u-d=g\ell\)，不是用 \(|c_q(j)|\) 或把一般有号谱分量当同一常项。新的同一充分母可以只留下 \(|t_f|<.409\) 或互补的那些前卷未付中央首矩；仍非一般中央矩过线。

## 1. 在各自半轴补下端，用完整物理常项而非散射常数

沿 (1474′)，取一个实际方向 \(B\in\{D,Q\},q=L/B\)，\(L=[u,u'][d,d']\)，\((q,B)=1\)，且 \(m=AE\ne0\)。对 \(F=P_{m,L}\circ W_B\) 在卷径之前取水平常项 \(C_F(y)=\int_0^1F(x+iy)\,dx\)。Kıral–Young 下行在 (1475′) 已算；此处保真符号：
\[
 C_F(y)=\sum_{R\ge1,\,(R,B)=1}\frac{c_{qR}(m\bar B)}{qR}
 \int_{\mathbb R} b^2\left(\frac{v^2+(Rqy)^2}{qyS^2}\right)
 e\left(\frac{-m v}{LR(v^2+(Rqy)^2)}\right)\,dv .                       \tag{1496′}
\]
\(\bar B\) 指模 \(qR\) 的逆；Ramanujan 和只看 gcd，但分离两个真实臂时保此逆。\(R=0\) 因 \(B>1\) 空。\(R\ll S/\sqrt{qy}\)，\(v\) 真长 \(\ll S\sqrt{qy}\)，\(|c_{qR}(m\bar B)|\le(E,q)(R,m)\)（不设 \(q\perp R\)）。于是
\[
 |C_F(y)|\lesssim S(E,q)\sqrt{y/q}\,[1+\log^+(CS/\sqrt{qy})].
\]
用 \(\sum_{R\le T}(R,m)/R\ll\tau(|m|)(1+\log^+T)\)。\(T_\nu\) 的水平平均只把 \(y\) 变为 \(yY\), \(Y=\Im W\)；\(T_{2^i}\) 的平均只把 \(yY\) 变为 \(\alpha yY/d_0\)，带 \(2^{-i/2}d_0\)（\(\alpha d_0=2^i\)）。因此 \(0<y<L^{-1/2}\) 的**绝对**原价每对至多
\[
 A^{o(1)}\frac{S(E,q)}{\sqrt q\,L^{1/4}}\,
      \widetilde k_\nu(0)\,M_2(2).
\]
确实 \(\int Y^{1/2}d\nu=\widetilde k_\nu(0)\)，且 \(2^{-i/2}\sum_{\alpha d_0=2^i}d_0\sqrt{\alpha/d_0}=i+1=V_i(2)\)；对数与 \(d(i,W),i\ll\log A\) 相容。上述两乘子均软，与 \(M_\nu\) 不同。相对未乘径质量之 (1475′) 逐对仅 \((q/B)^{1/4}/S\lesssim N^{1/4}/S\)。按 (1487′) 对各有向型求和后，这份完整补下端是 \(\lesssim N^{1/4}(J^2+JG)/(S N^2)\)，不能借一边的 \(q\) 估另一边。这里**不**单独积分任何 Eisenstein 出去的常幂。

在完整 \(dy/y\) 上，先令 \(z=Rv/S^2,\,v_0=R^2 qy/S^2\)，再以 \(-1/(z+iv_0)=X+iY\) 反演。\(dz\,dv_0/v_0=dX\,dY/[Y(X^2+Y^2)]\)；真实一维 Fourier 给
\[
 \int_0^\infty C_F(y)\frac{dy}y=
 \frac{S^2}{q}\,\mathcal K\!\left(\frac{m}{L S^2}\right)
   \sum_{\substack{R>0\\(R,B)=1}}\frac{c_{qR}(m\bar B)}{R^2},
 \quad \mathcal K(t)=\pi\int_0^\infty b^2(1/Y)e^{-2\pi |t|Y}\frac{dY}{Y^2}.
                                                                            \tag{1497′}
\]
对 \(m\ne0\) 每次换元可由 (1475′) 的绝对可积上包交换。有限 Hecke 与球面径核在这个**完整水平项**上的额外标量恰为 \(M_2(B_{\rm triv})M_\nu\)，因每个纵向正伸缩都不改 \(dy/y\)。完全没有说两折的水平常项本身可通过点的 Fricke 反演互换。

## 2. 先合法截真 \(R\) 和一个实 Fourier，再在彼此独立的两臂合原 \(j\)

\(m/L=A(x_z-x_{z'})\)，\(x_z=jg/(ud)\)，且 \(|A x_z/S^2|\lesssim1\)（原固定对数幂）。在覆盖该真窗的共同周期 \(C_0=A^{o(1)}\) 上平滑展 \(\mathcal K\)：两边 \(C^\infty\)，0 处一阶导有界跳跃、二阶分布导在该固定尺度总变差软。故 \(\mathcal K(\cdot)=\sum_k b_k e(k\,\cdot/C_0)\), \(|b_k|\lesssim(1+|k|)^{-2}\)，选择截支延拓在所用真区间相同。令 \(R_0=K_0=A^{\delta_0}\)。\(\sum_{R>R_0}(R,m)/R^2\ll\tau(|m|)/R_0\)（按 \(d|(R,m)\) 分，保 \(d>R_0\)），\(\sum_{|k|>K_0}|b_k|\lesssim K_0^{-1}\)；两尾用 (1487′) 的真实绝对库存，合费 \(\lesssim(J^2+JG)A^{-\delta_0}/N^2\)，下文暂不写 \(M_\nu M_2(B_{\rm triv})\)。\(J\le J_*A^{-\delta_0/2}\) 时整层直接 (1487′) 已够，因 \(G\ll J_* A^{-\delta_0}\)。余下大 \(J\) 事前作同一光滑 dyad，正负真 \(j\) 分开；原 Poisson 源仅有 \(j\ne0\) 的孔，Dyad 不含0。#517(3) 原 \(\widehat\psi(j M/(\ell rs))\) 与实相，或 (1490′) 的实偶双帽及 (1491′) 补偿，皆在 \(j/J\) 的每个固定阶导数软有界。外真素权、颜色、\(\ell=(u-d)/g\) 及其它本来标签均不依 \(j\)；实 Fourier 分离亦可同步保每个固定阶导数并取共同可积包。对数多个 \(J,G\) 在平方前用 Cauchy 归同 dyad。**不**在敌对的逐 \(j\) 任取 \(a_z\) 上作此结论。

今日的 \(R\le R_0\) 小于一切实际左素，故 \((R,L)=1\)，但可有 \(R|A,g\)。为因式分离，在这个有限 \(R,k\) 上暂还 \(E=0\)，只用 \(c_{qR}(0)=\varphi(qR)\) 和 \(1/R^2\) 及 \(\sum_{R\le R_0}1/R\)；(1469′) 的真非零 \(j\) 倍数使每型归一总价 \(\lesssim J/N^2\)。对这种记录从未用 \(\tau(0)\)，不把它带进无限 \(R\) 和。

以 \(q=[u,u']\) 为例，\(\gamma=(u,u'),\,\delta=(d,d'),\,C_*=\gamma\delta,\,u=\gamma a,\ u'=\gamma a'\)；\(\gamma,a,a'\) 两两互素，\(B=dd'/\delta\)。当 \(\delta>1\)，(1476′) 在此型的有限或完整**绝对**记账给
\[
 \lesssim (J^2/N^2)(1+G^2)/\delta_{\rm sc}\lesssim (J^2/N^2) A^{-.05443}
\]
（\(E\ne0\)；暂还的零按上段）。所以余下只需 \(\delta=1\)，也可用这个费用从全组减回。给定 \(\gamma\) 的实际角色型和值，把左右记录除 \(\gamma\) 外的全部素再作独立二色，要求左的剩余素全为0，右的剩余素全为1，固定型的逆概率是至多 \(2^8\) 的常数。有任一额外交素时权为0，其余的期望为固定正数；这次在**有号**双线性和直接作恒等，继而两独立臂可分别 Cauchy。不预告 \(j\) 或 Fourier 角色。于是 \((a,a')=1\)、\(\delta=1\) 与跨臂的所有真实孔确已保；原有每端内部的半素构造、\((\ell,A)=1\) 等一律留真。换 \(q=[d,d']\) 时交换两半素并把 \(d=\gamma a-g\ell\) 换成 \(\gamma a+g\ell\)。八异的两类混合方向 (\(1493′\)) 时两端的 \(\pm\) 可分别不同、\(\gamma=\delta=1\)；共享的纯向颜色权仅为按型常数。

真实 \(m/(Baa')= A(jg/(ad)-j'g'/(a'd'))\) 在 \(\gamma R\) 成立（原有理等式亦成立）。以 \(R,\gamma\) 的单位分别重新编号，\(c_{qR}(m\bar B)/q\) 恰化为分母 \(\gamma aa'\)、各端独占素因子 \(c_a(j),c_{a'}(j')\)，和 \((v,w)\in(\mathbb Z/\gamma)^*\times(\mathbb Z/R)^*\) 的两端积。单端的有限相是
\[
 e_\gamma(\pm A v j/(a\ell))\ e_R(A w jg/(ad)),
 \qquad d=\gamma a\mp g\ell,                                             \tag{1498′}
\]
首个符号按 \(g/d\equiv\mp1/\ell\) 取，两个端各保原实 Fourier \(e(k A jg/(C_0 S^2ud))\)。这是 \(a,a'\) 各自处 \(E\not\equiv0\) 的另端单位导致的真 Ramanujan 因子；并非按单个 \((u,d)\) 先猜局部素分布。

\(\gamma=1\) 时 \(a=p\xi\)，\(p\gg J\) 故 \(c_a(j)=-c_\xi(j)\)。定一个实物理端的其它标签和 \(w(R)\)，展开 \(c_\xi(j)=\sum_{v=1}^{\xi-1}e_\xi(vj)\)。每个 \(\xi\)-格上叠 \(e_R(rj)\) 后到整数的距离仍至少 \(1/(R\xi)\)，小实偏移 \(\ll(1+|k|)A^{o(1)}/J\)。因
\[
 .172660-\delta_0/2-.150050-2\delta_0=.001110>0,
\]
整光滑 \(j\) Poisson 给任意固定幂省，涵 \(\xi\mid j\) 的真实正项，不把那些单独扔掉。此步也覆盖八异所有混向。

## 3. 公共真素或半素：先在水平有限相上作算子，再平均真实导子

若 \(\gamma>1\)，先定 \(\gamma,a,g,w,k,R\)。按 \(r=\ell(R)\) 分类，则 \(e_R(Aw jg/(ad))=e_R(r'j)\) 的 \(r'\) 在同类固定。令 \(T_0=CJ\) 为共同周期，选择固定光滑 \(f_0(j/J)\) 在实际 dyad 起平台。所有包含 \(k\) 线性实相的其它原 \(j/J\) 帽可写为
\(f_0(j/J)\sum_n c_{\ell,n}e(nj/T_0)\)，\(\sum_n|c_{\ell,n}|^2\lesssim1\)，在 \(|n|>(1+|k|)A^\epsilon\) 任意幂小；这里用 \(A|x_z|/S^2\lesssim1\) 與未调制帽的全部定阶导数。固定 \(\ell\) 的每个 \(d\) 由原关系唯一，所有素权进入 \(c_{\ell,n}\)。令
\[
 H_{r,n}(x)=\sum_{\ell\equiv r(R),\ \overline{a\ell}=x(\gamma)}c_{\ell,n},
 \qquad \sum_{r,n,x}|H_{r,n}(x)|^2\lesssim
       (N/G)(1+N/(G\gamma R)).
\]
正确原进程长 \(O(N/G)\)，\(\ell\) 在 \(\gamma\) 单位，且 \(\gamma\perp R\)；用了同模类内实际次数，没给每行独立选 \(j\)-名单。(1498′) 随 \(v\) 是单位群上的乘卷积。以 \(\gamma^{-1}\sum_{v(\gamma)^×}|\cdot|^2\) 为输出范平方，计数 \(\ell^2(x)\) 作输入；完整乘法角色的标量上界
\[
 Z_\gamma={1\over\sqrt\gamma}\max_{\chi(\gamma),\,a,\,r',\,n}
 \left|\sum_{j\sim J} c_a(j)f_0(j/J)e(r'j/R+n j/T_0)
           \sum_{v(\gamma)^×}\bar\chi(v)e_\gamma(vj)\right| .            \tag{1499′}
\]
对于 \(A\) 与符号的乘法置换模已吸收，不消去 \(j\) 非单位。输入按真 \(r,n\) 一次 Cauchy，菜单实际 \(R(1+|k|)A^\epsilon\)。故固定 \(a,g\) 后的单端 L² 范
\[
 \lesssim {N/G\over\sqrt\gamma}
 \sqrt{(1+|k|)(1+G\gamma R/N)}\,Z_\gamma .
\]
实际量中的臂还含 \(1/a\)；定 \(\gamma\) 有 \(\sum_{a\asymp N/\gamma}1/a\lesssim1\)，\(\#g\lesssim G\)，Minkowski 合它们。两臂分别用此范，不需共用 \(c_{\ell,n}\)。乘原 \(N^{-4}\) 与原 \(1/\gamma\)（这正是输出范的概率权，不能再除），给每个 \(R,k\) 在一个 \(\gamma\) 型的归一上包
\[
 \frac{(1+|k|)(1+G\gamma_{\rm sc} R/N)}{N^2}\,
 \frac1{\gamma_{\rm sc}}\sum_{\gamma\ {\rm true}}Z_\gamma^2.             \tag{1500′}
\]
\(w(R)\) 的绝对计数至多 \(R\)，同 (1497′) 的 \(R^{-2}\) 留 \(1/R\)。所余 \((1+|k|)|b_k|\) 只有对数。不同 \(q\) 的算术同余从未假为独立随机。

为核验 (1499′) 的非主包，记 \(Q_0\) 为一族实际 \(\gamma\) 的同 dyad，真正共同长度 \(T\)。在 \(r'/R\) 上附加任意 \(|\theta|\ll(1+|k|)/T\) 的线性频。取共同格 \(1/(C T)\) 共 \(O(1+|k|)A^{o(1)}\) 项（平移频 \(r'/R\) 有 \(R\) 项），格内小变差和光滑伸缩 \(f_0(\cdot/T')\), \(T'\asymp T\)，由在 \(\cdot/T\) 上展开共同 Fourier 系列以 \((1+|l|)^{-2}\) 一范制服。对真本原角色的最坏平方平均、含该实频窗的上确界，任意固定 \(h\ge1\) 的乘性大筛给
\[
 {1\over Q_0}\sum_{q_0\sim Q_0}
  \left(\max_{\chi\bmod q_0}^{*}\sup_\theta
       \left|\sum_{n\sim T} f(n/T')\chi(n)e((r'/R+\theta)n)\right|\right)^2
 \lesssim T^2
 \{R(1+|k|)(Q_0/T^h+1/Q_0)\}^{1/h}.                                  \tag{1501′}
\]
也对所有 \(r'(R)\) 取上确界。证：每个共同菜单把和作 \(h\) 次整乘积，支撑 \(\ll T^h\) 且非零整积系数为除数软、平方和 \(\lesssim T^h\)；经典[乘性大筛，Baier–Zhao Lemma 2](https://www.impan.pl/shop/en/publication/transaction/download/product/82297#page=5) 给全原始角色二范 \(\lesssim(Q_0^2+T^h)T^h\)。每 \(q_0\) 的最大号由同一正矩罩，\(h\) 次 Hölder 与真族基数 \(\le O(Q_0)\)；所有共格 Fourier 软平移先取 \(\ell^1\)。不可用依 \(q_0\) 任意变的 \(j\) 系数；它们已先进入 \(H\)。本原 Gauss 和模长 \(\sqrt{q_0}\) 在 (1499′) 的分母恰抵。

* \(\gamma\) 是一真大素 \(p\asymp P_b,\ a=\xi\asymp X_b\)。所有 \(j\) 在 \(p\) 单位；主角色只给 \(-1\)，\(\sum_{j\sim J}|c_\xi(j)|\lesssim J\) 因 \(J>X_b\)。非主用 \(c_\xi(j)=\xi\,1_{\xi|j}-1\)，实际两个长度 \(T=J/X_b,\ J\)；前一支在 \(j=\xi n\) 后给一个 \(\chi(\xi)\) 定值、频分母仍为 \(R\)，\(T'\asymp T,\ |\theta|\lesssim(1+|k|)/T\) 一致。系数无任意依 \(\xi\) 的集合。用 (1501′) \(h=23\)，\(1+GpR/N\lesssim1\)。相对 \(J_*^2\) 的最坏指数至多
\[
 {2\delta_0\over23}
  -\min(.259950/23,\ .172660-.150050-.260050/23)<-.01054 .              \tag{1502′}
\]
换 \(J_*\) 算因 \(J^2(Q_0 X_b^h/J^h+1/Q_0)^{1/h}\) 随 \(J>0\) 非减，不将一短 dyad 强取其人数。
* \(\gamma=\xi\asymp X_b,\ a=p>J\)，\(c_a(j)=-1\)。非主时内 Gauss 在 \((j,\xi)=1\) 还 \(\chi(j)\sqrt{\xi}\)，在 \(\xi|j\) 真零；完整周期 CRT 加任意实线性调制的短和上界 \(\lesssim(1+J/\xi)\sqrt\xi\)。将真窗分为不长于 \(\xi\) 的段，每段在 \(\mathbb Z/\xi\) 完成，线性实移的区间 Fourier \(\ell^1\) 仅 \(O(\log\xi)\)。主角在两种 \(j\) 上分别 \(-1,\xi-1\)，实际 \(\xi\)-非零倍数至多 \(J/\xi\)，故同样 \(\lesssim J/\sqrt\xi\) 经归一；\(G\gamma R/N\lesssim1\)。
* \(\gamma=p\xi\asymp N,\ a=1\)，需留 \(1+G\gamma R/N\ll GR\)。在 \((j,\gamma)=1\) 的非本原角色，Gauss 乘积相对 \(\sqrt\gamma\) 至少省 \(1/\sqrt{X_b}\)，故相对 \(J\) 也如此。若 \(\xi|j\)（\(p|j\) 空），非零仅在 \(\chi_\xi\) 主，其质量至多 \(\sqrt\xi\) 乘 \(O(J/\xi)\)，同价，含双主。剩下本原 \(\chi\bmod p\xi\) 在非单位本来为零，取 \(h=5,T=J\) 且本原半素模在全部 \(q_0\sim N\) 内只一次（大小素角色不同）。(1500′) 相对 \(J_*^2/N^2\) 的指数至多
\[
 .047760+\delta_0+2\delta_0/5
   -\min(.409900/5,\ .172660-.410100/5)<-.02217 .                       \tag{1503′}
\]
另非本原及非单位即 \(.047760+\delta_0-.149950<-.0935\)。

这样真 \(\gamma=1,X_b,P_b,\) 整半素四档及两翼对换全部用同一 \(\delta_0\) 合回；高频 \(R\) 或连续 Fourier \(k\) 的尾而非场平均是当前限制。

## 4. 真实指定 \(A\) 的单父结论

在原 \(N^{-4}S^{-2}\) 上，**两份真实折半各自先取的整个水平 DC**（仅 \(m\ne0\)）之模，逐份满足
\[
 \lesssim M_\nu M_2(B_{\rm triv})\,\frac{J_*^2 A^{-.0086}}{N^2}
       +\widetilde k_\nu(0)M_2(2)\,
           \frac{N^{1/4}(J_*^2+J_*G)}{S N^2}.                            \tag{1504′}
\]
只在 (1497′) 全范围和真 \(j\) 共源后得到；不许事后删记录或给 \(j\) 依赖选择柯西符号。字面零、非零连续与真正尖点周期仍各按其本身付，不把负 DC 估计误称中央谱抵消。

例如在同一个新的纯向或 (1492′) 着色充分正父选 \(\kappa=.409,\ \mathcal R=2.029\log A\)，不加二进权。逆 Abel 的原核 (1479′) 给 \(m_\infty=2.029(\sqrt{.409^2+.25}-.409)<.480819\)，高实余量 \(.827445-2.029\cdot.409=-.002416\)，本 (1504′) 的质量项 \(\le .480819+.345320-.819800-.008600=-.002261\)。补下端、\(E=0\)、非零连续有更大余量。三重共享仍 \(\le-.012330\)，因互补粗档 \(\chi(7/64)-.59988(7/64)<0\)。在 (1488′) 那 977/1152 个含互补的位置上，\(\chi(7/64)<.029161\) 加原未税最紧 \(-.03049750\)，仍 \(\le-.0013365\)；额外4个仅实位置未变。故保守 \(O(A^{-.00130+o(1)})\) **平方**误，仅剩本父的低实 \(|t|<.409\) 或互补且其余未付的有号真中心矩；在八异的着色版本还须同时 (1495′) 两个逐臂正号。A/B/C 旧父不相交；从 .413 到 .409 使用的是全宽有号水平估计，不是任改局部符号，更未证明整个 I‑56 或 Goldbach 冻结引理。


---

## sourcei56coloredfricke

# I‑56 的逐半素对 Fricke 消项：用一次着色先消掉共享素的交向，再展开八异的同一中心首矩

第一盒 [#551 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/551-counting-before-the-residue-average.md) 所据的 [#517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 真有号父，定每个充分大偶数 \(A\)。记号如 sourcei56spherical (1466′)–(1468′)、sourcei56productperiod (1486′)–(1489′)。启发来自 PQ 的 ellrawleftarmfricke 19:48:48.293092Z (1)–(6)。这里 \(u,d\asymp N\) 各包含一真大素和一真小素；两份左记录仅共任意一枚真素即会使错向的两个 cusp 分母不互素，不能套其四异计算。下面在原正性用掉之前设计相反支撑，把这一整类错向**严格消成零**；所得八异的原始低中央项亦非仅受此前的全 Fricke 条件。

## 1. 只用原相同的右素表，不假任意两外权有对称

原一次线性问题的 \(r,s\) 来自同一 \(\beta\)，不把已加绝对的 #551(1) 拿来换向。先如 [#417 §§2–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 对缺对数权截断、原硬比较作有限分离；对每一个已分的原**线性**模式先分 \(\beta\) 的实虚部，左单列若复亦同样先分。真实内对于是有 \(\beta_r\beta_s\) 而非两任意复数列；允许外 \(\lambda_{m,\ell}\) 复且联合。第一次平方正放大之前，每一真实 \(U\) 臂都可乘 \(\phi((m-A/U)/M_0)=1\)，\(M_0\asymp M+A/N\asymp_{\log}M\)，\(\phi\) 固定偶非负紧 Gevrey 平台。随后只在完整非负平方补 \(m\in\mathbb Z\)，不再添不对称 \(m\) 帽。对 \(u,d\) 两臂设 \(m_c=(A/u+A/d)/2,\ \Delta=(A/u-A/d)/(2M_0)\)。两帽之积的实 Fourier 幅 \(\widehat{\phi(\,\cdot-\Delta)\phi(\,\cdot+\Delta)}\) 真偶，载相为 \(e(-m_c\lambda)\)。

针对本盒的旧账：同一 [#417(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 四项完整周期的公共新权为 \(M_0\int |\widehat\phi(t)|^2 e(t(A/u-A/d)/M_0)dt\)。故两个左短积是共轭的各自单臂模，\(u/N\) 正规变差 \(O(1+|t|)\)；原标记素的 Siegel–Walfisz 分部及大导子正筛不变。大公因子、重复时 \(A-mu\ne0\) 因 \((u,A)=1,\ u>1\)，两符号 \(m\ne0\) 的移位除数矩仍 \(\ll NM_0\log^{O(1)}A\)（按有号 \(mu\) 及 \(\tau(|mu|)\) 一次合），\(m=0\) 原 \(\ell>1\) 真单位门为空。双中心用同一有界变差；混合项的 \(\ell\)-完成多实相 \(e(-m_c i/(t'\ell t_1))\)，在真实 \(|i|\lesssim_{\log}t'\ell t_1/M_0\) 只损对数变差，\(m_c/M_0=O(1)\)；模相及 Weil 的 \(S\sqrt{NS}/M_0\) 相对费用不变。输入非零 \(j\) 的真上界不增长。未改变单位解放大、\((\ell,A)\) 或两处中心。按 (1466′) 真实左色（大、小素各分第一、第二岸），使同一记录 \(u,d\) 的真素互异且两岸在所有记录中不交；这是下面第二次独立着色以外的第一颜色。

在 \(u>d,\ u-d=g\ell>0\) 且 \(e=jg,\ x_z=e/(ud)\) 下，#517(3) 的实因子恰代为
\[
 e\big(j(A/u-m_c)/(\ell rs)\big)e_{ur}\!\big(Ae/(ds)\big)
       =e\big(-A x_z/(2rs)\big)e_{ur}\!\big(Ae/(ds)\big).               \tag{1490′}
\]
\(j<0\) 是严格共轭，只需 \(2\Re\) 的整个 \(j>0\) 和。每真 dyad 可用相同正半线光帽。\(g\le F<X_b,\ \ell\asymp N/F,\ AJG\lesssim N^2 S^2\)，故没有大导数藏在这次居中中。

## 2. 原取模前的 Hermitian 模，以及两互斥而各自均值一的物理臂

用 (1473′) 的 \(F_z=M_z^0\)：原两门 \((R,d)=(s,uR)=1\)，同一个实帽 \(b(|RV+s|^2/(\Im V S^2))\)，模 \(uR\) 的 (1490′) 有限相和实补 \(-A x_z\Re(1/[R(RV+s)])\)，\(V=\sigma W\)。令 \(F_z^\vee\) 只把 \(u,d\) 的模位置互换，保持同一原 \(j,g,\ell,x_z\)（不说 \(d-u>0\)）。在原正右素盒 \(R,s>0\)，
\[
 \mathcal T:(R,s,\sigma,W)\mapsto(s,R,\sigma^{-1},1/\bar W),
 \qquad \overline{F_z\circ\mathcal T}=F_z^\vee .                         \tag{1491′}
\]
核：两个实分式之和 \(1/(Rs)\)；有限互反给共轭后的 \(-A x_z/(Rs)\) 正与多出的实因子抵。小球径测度、\(\log\sigma\) 偶紧质量1帽、\(\beta_R\beta_s\)、\(r\ne s\) 全保持。真补权是实且关于 \(Rs\) 对称的已居中 Fourier 帽乘 \(e(Ax_z(\Re(1/[R(RV+s)])-1/(2Rs)))\)，故 \(C_z\circ\mathcal T=\bar C_z\)。在共同紧盒对 \(R/S,s/S,\log\sigma,W\) Fourier 分离，用 \(\mathcal H(h)=(h+\overline{h\circ\mathcal T})/2\) 代每一项：若系数是 \(c_z\)，保 \((\Re c_z)\mathcal H(h)+(\Im c_z)\mathcal H(i h)\)。两份源皆实、共同外模 \(h\circ\mathcal T=\bar h\)；原 \(j/J\) 任意定阶正规导仍软且可同时保其可和模包。故在模之前，真实 \(2\Re\) 等于外积分内 \(F_z\) 改为 \((F_z+F_z^\vee)/2\)（整体常数2照还）。

现在对所有真实左素独立再作公平的0/1着色，与起初左右两岸无关。每一个原 \(z\) 含四枚不同素；给它两不同系数
\[
 I_z=16\,1_{\text{\(ud\) 四素全色0}},\qquad
 J_z=16\,1_{\text{\(ud\) 四素全色1}},\qquad
 \mathbb E I_z=\mathbb E J_z=1.                                         \tag{1492′}
\]
在尚未展开的正平方用 Jensen（也可先取颜色期望再作同一次外 Cauchy）。不选择颜色后单取任意交项，而是**保完整颜色期望**。所得同一充分正父是将 (1473′) 内和换为 \(\sum_z a_z (I_zF_z+J_zF_z^\vee)/2\) 后外取期望，\(a_z\) 为上述同一实系数，真实原标尺 \(1/(N^4 S^2)\)；照原先只在正处将整数 \(R,s\)、全 \(d\sigma/\sigma\) 及径测度扩出。要用 (1489′) 的场，取共同奇 \(\mathfrak c\) 包含两岸**所有**可能真左素的乘积；任一个实际 \(Q_o\mid\mathfrak c\)，\(\mathfrak c/Q_o\) 奇，故真 \(2^i\) 上的水平位移仍置换各相应的 \(z(d_0)\)。每个物理非空行的 \(s+R\mathfrak c z/d_0\ne0\) 分别由原方向 \(u|s\) 或反向 \(d|s\) 的矛盾排除；无需以 \(\mathfrak c\) 作大小参数。四个原取模步骤都不在已裁的谱父上作。

## 3. 先取明确颜色期望，才读谱；共享时绝不造出非互素的假尖点

对两真实记录写 \(C_*=(u,u')(d,d'),\ d_c=\omega(C_*)\)。第一色排除了跨岸同素；每个真信号本身有四个不同素。若 \(d_c=0\)，两记录的八枚真素全部不同，四种系数配比的期望全为1。若 \(d_c>0\)，则
\[
 \mathbb E I_zI_{z'}=\mathbb E J_zJ_{z'}=2^{d_c},\qquad
 \mathbb E I_zJ_{z'}=\mathbb E J_zI_{z'}=0.                              \tag{1493′}
\]
后一项是任一共同素被要求两种互斥颜色，**不是一个小概率估计**。故只在真的 \(Q_o,D_o\) 互素的方向使用 Poincaré 核（八异的四向、共享的两纯向）。八异令 \((U_i,D_i)=(u_i,d_i)\) 或 \((d_i,u_i)\)，\(Q_o=U_1U_2,\ D_o=D_1D_2,\ L=uu'dd'\)。四向的输入同是
\(E=(u'd')jg-(ud)j'g'\)，包括属于真实级的非单位 \(j\)，\(A E\) 不能一律当单位。原球面对每向各先换 \(y=\sigma/Q_o\)，遍完整 \(dy/y\)，每个 \(f\) 的真实尖点周期为
\[
 \widetilde k_\nu(t_f) M_2(\lambda_f(2))\langle P_{AE,L},f\rangle
 \,w_{dd'}(f)\,\frac{(1+w_{ud}(f))(1+w_{u'd'}(f))}{4}\,\mathscr P(f).
                                                                            \tag{1494′}
\]
所有 \(w_d\) 表 \(d\) 的实际各素 Atkin–Lehner 号之积，绝不将一个半素误作单一素位。(1494′) 只对整轴尖点使用；常项/连续两向相位如下另验。已在 (1477′) 含反射偶、\(w_L=+1\)、每枚漏素 old 取+ 的实际条件由此仍保留。

在 \(d_c>0\)，原纯向 \([u,u'],[d,d']\) 照 (1467′)；双反向只把二者对换、\(E=(u'd'/C_*)jg-(ud/C_*)j'g'\) 不变。由实际全轴 \(y\mapsto1/(Ly)\) 与 \(W_L\)，两次完整几何积分一致（有限 Hecke 也对易）；或先按 (1474′) 折半观察只是交换两个实际项。故这一类每对在新父的总核是旧纯向的 \(2^{d_c-1}\) 倍，常数只看共享型，不看 \(E,L,f\) 的素值。**不**对任何共享型主张 (1494′) 的额外两号投影。

数值继承的实际检查：每个互素方向都用自身 \(q=[U_1,U_2]\) 和 \(q=[D_1,D_2]\) 的两真实半轴做水平项，绝不去掉其中较小的分母。八异时四个 \(Q_o,D_o\asymp N^2\)，(1470′) 仍由所有专属素若除 \(E\) 必除 \(j\) 或 \(j'\) 给出；在每固定四实体 \(ud,u'd'\) 上合真正非零倍数，\(\sum_{j,j'}(E,q)\lesssim J^2\)（\(g,g'\) 固定且真除数软重），于是 (1487′) 甚至不用其 \(JG\) 次项。共享纯向直接上式各自可用 (1486′)–(1487′)。字面 \(E=0\) 在八异因 \(B_0=N^2\gg J\) 不可能，余共享以旧费用乘 \(2^{d_c-1}\)。水平差的真实非零 Eisenstein 用 (1474′) 同级两 cusp 的 \((AE,v)/\sqrt{Lv}\)、\(vv^*=B(v,q)^2\) 与真 \(k\ne0\)；八异更向均 \(q,B\asymp N^2\)，所据 \((E,B)\lesssim X_b^2\) 不变；共享是同一两个旧半轴。高实及三重以上共享按 (1471′),(1479′),(1489′) 的真实好/坏出 \(k\) 二范、四范同算，并非从四异的符号消项猜出共享小。对 (1494′) 的 exact \(M|L\)，两新增号只取 \(M\) 中的原臂素，其他均是固定 old+；固定 \(M\) 的实体和有向角色后与所有待合 \(B\) 的自由素和 \(j,j'\) 无关。因而可在 (1481′) 的实际 Gram 分母与 (1488′) 的两乘积有号源上一致保留该投影，三正 Hölder 用的共同 \(\Gamma\) 无需让步。第一色的确定可分槽及八异 prime exclusions 原样保留。

## 4. 哪些剩余的真实谱角严格变了

在本稿的同一实权、颜色平均正父上，任选 sourcei56productperiod §4 的一套 A、B、C 参数；各自的高实、低二进（后两套）、轻共享 977/1152 整位及另外4仅实位、原平方 \(-.0014,-.0011,-.00065\) 依次成立。不同套之间不取交。八异未付 66/256 个 exact 位置在式 (1494′) **全部**还同时需
\[
  w_{\gcd(M,ud)}(f_0)=+1,\qquad
  w_{\gcd(M,u'd')}(f_0)=+1.                                                \tag{1495′}
\]
这一次消的是原有号首矩内的真 Atkin–Lehner 分量。实际 \(M\) 两臂的保留素积都非1：若某臂全缺，则缺的名义指数至少 \(.82\)，早在 (1485′) 的整已付表。复取 (1488′) 的八异表，按保留素数 \(4,5,6,7,8\) 的未付位数分别为 \(1,28,28,8,1\)。在形式符号标签（**不假每个组合均有本征谱**）中，每位置 \(\omega(M)=d\) 时原全正积的 \(2^{d-1}\) 配置中，(1495′) 精确只余 \(2^{d-2}\)；66 位合 996 种原候选局部符号被删、另 996 种保留。特别真正最高八素级由128个形式全正积符号降至64，不因只剩半数就报告固定 \(A\) 的中央首矩有净省。若一个臂的 \(M\)-素全在 \(u_i\) 或全在 \(d_i\)，(1495′) 也令该臂签在 (1494′) 中为+；未强制同臂每枚真素皆正。

本父只用原可拆实的同一右列。不覆盖已固定两个无关复外列、任意重选 \(j\) 符号或 #551(1) 敌对绝对充分父。轻共享剩余未额外减半；八异普通剩下的有号未扭中心值仍待估。


---

## sourcei56rolecompanions

# I‑56 的三份几何正伴：全八素未扭中心首矩只留四个角色的跨臂局部号全等

固定每个原充分大偶数 \(A\)，在 [#551 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/551-counting-before-the-residue-average.md) 所据 [#517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的原第一方差取绝对以前。母是 sourcei56period (1473′) 真实纯原方向；**不**要求 sourcei56coloredfricke (1492′) 的第二层颜色。沿 sourcei56signeddc (1496′)–(1498′) 的实际逐 \(j\) 光滑原表。部分添加真正非负的未采样页，借用 PQR rawsixunmarkedorbitouterplus 19:52:21.756692Z (4)–(6) 的采样减常项思路；其六素父、共享归一与本稿均不同。此处的困难是所有真实半素的积 \(ud\) 达 \(N^2\)，还要合 \(g|(u-d)\) 的非单位行，不能把 \(g\) 当公共常量。

新结果：同一新正父中可付几何零、水平、连续、所有实 \(|t_f|\ge5\)、三个或四个共同左素以及不超过两共同左素的 \(981/1152\) 个完整 exact 位置（含互补）；每一个余下真实首矩的四个跨臂角色号积必须**全相等**。对真最高八素级，反射偶/全 Fricke 正的 128 个形式局部符号配置只余 32 个；对任一共素按真实 lcm 只出现一次。此父不是前稿的 \(.409\) 父，也非前稿每一单臂自身全正的结论取交。没有假定任意选出的普通尖点迹享全谱 Kuznetsov 的抵消。

## 1. 固定同一真实系数表才添三份非负平方

记 \(z=(u,d,g,\ell,j)\)，原 \(u=P_1 X_1,d=P_2 X_2\)，每 \(P_i\) 真大素、每 \(X_i\) 真小素，\(u-d=g\ell>0,\ e_z=jg,\ n_z=ud,\ x_z=jg/(ud)\)。按 (1466′) 的原第一次颜色，各个大、小角色的池分别互不相交，不跨岸重复；同一角色的两份记录可以恰同。\(N,S,J,G,P_b,X_b\) 等皆 (1466′) 同一真 dyad；有上界 \(h=.172660,\ f=.047760,\ \nu\in[.40990,.41010],\ s_0\in[.199815,.200060]\)，\(A JG\lesssim N^2S^2\)。先在原正阶段将对数多个 \(G,J\) 用 Cauchy 归同，正负 \(j\neq0\) 亦可分。冻结一份原共同模式：\(a_z\) 有界，\(u,d,g,\ell\) 权不改，\(j/J\) 上是共同正规导软有界的原实帽及其 Fourier 模。先在 \(j/J\) 公共紧盒展开、移出有界 \(\ell^1\) 模，又可写 \(a_z=c_{u,d,g} f(j/J)\)，每个分离模式反向还原时只在**原正父阶段**作一次 Cauchy。这个 \(f\) 可以复，可以有原调制，不能任意逐 \(j\) 指定新号。所剩原 \(\lambda,\beta\) 的消去及原有限+实相一概如 (1466′),(1473′)。

给定该份 \(a_z\)，对每个如下 \({\mathfrak o}\) 写 \(u_{\mathfrak o}d_{\mathfrak o}=ud\)，采用保原 \(n_z,j,g,x_z\) 不变的物理核
\[
 F^{\mathfrak o}_z=b\left(\frac{|R\sigma W+s|^2}{\sigma\Im W\, S^2}\right)
 e\left(-A x_z\,\Re\frac1{R(R\sigma W+s)}\right)
 e_{u_{\mathfrak o}R}\left(\frac{A jg}{d_{\mathfrak o}s}\right),
 \quad (R,d_{\mathfrak o})=(s,u_{\mathfrak o}R)=1 .                     \tag{1505′}
\]
\(R\ge1,s\in\mathbb Z\)，模1有限相定义为1。把 (1473′) 的 \((u_{\mathfrak o};d_{\mathfrak o})=(P_1X_1;P_2X_2)\) 保为**恒等系数1**的一整张原平方。向其增加同一 \(d\nu(W)d\sigma/\sigma/(N^4S^2)\)、同一 \(a_z\) 的下列三张真实非负 \(\sum_{R,s}|\sum_z a_z F_z^{\mathfrak o}|^2\)：
\[
 \begin{array}{c|c|c}
 & (u_{\mathfrak o}; d_{\mathfrak o}) &\text{外样本}\\\hline
 1&(P_1X_2;\,P_2X_1)&\text{全部}\\
 2&(P_1P_2;\,X_1X_2)&\text{全部}\\
 3&(1;\,ud)&\text{低 }\sigma\text{ 全部；高 }\sigma\text{ 仅下列非密格。}
 \end{array}                                                             \tag{1506′}
\]
新增平方无需声称其物理单臂就是原相；它们是对既有原正上包加非负项。没有先展谱再删系数。新增方向不能假 \(u_{\mathfrak o}-d_{\mathfrak o}=g\ell\)；原关联只对真实 \(u,d\) 用。各真实 \(Q_o=[u_{\mathfrak o},u'_{\mathfrak o}], B_o=[d_{\mathfrak o},d'_{\mathfrak o}]\) 均互素，\(L=Q_oB_o\) 等于原共同级，\(C_*=(u,u')(d,d')\) 及 \(E=(u'd'/C_*)jg-(ud/C_*)j'g'\) 不依方向。

对第三伴 \(b_0=(A,R)\), \(C=R/b_0\), \(W=X+iY\)。取固定 \(\sigma_* \asymp N^{-1}\)，常数足以在所有真实有向对上 \(\sigma_*\ge1/\sqrt L\)（\(L\gtrsim N^2\)）。\(\sigma<\sigma_*\) 留全；其上按 \(R\sim V,\ w=R\sqrt{\sigma Y}/S\sim w_0,\ 0<w\ll1\) 切真 dyad，令
\[
 Z\asymp S^2 w_0/V,\quad K=1+\Lambda/w_0,\quad
 \Lambda= A JG/(N^2S^2),\qquad
        \text{密格}:\quad (V/b_0)K\le S^2w_0/V .                        \tag{1507′}
\]
右式用固定 dyad 代表，因子2的边界照此定义；**只有第3伴**的密格未被添。\(C,Z,K\) 及其门不依任何内源 \(u,d,g,j\)。\(s=0\) 在第3伴的 \(R=1\) 是真正的一个点，直接保留。此时径帽离零，\(\sigma |W|^2/(Y S^2)\) 在固定紧区间，纵轴对数长有界。其余 \(R>0,s\ne0\) 的真本原格和纵轴长 \(O(1+\log A+d(i,W))\) 同 (1473′)，每点至多 \(O(1+S^2)\)；这一检验对 (1506′) 各向都成立。

## 2. 完整平方的同一中央源；两张大模伴和第三伴的另一半

前三张完整平方（含原）及第三伴的**临时全页**，由 (1468′) 真下行直接是每对 \(P_{AE,L}\circ W_{B_o}(\sigma W/Q_o)\)，在 \(Q_o=1\) 也成立（此时 \(B_o=L>1\)，无 \(R=0\)）。若 \(E=0\)，原 (1469′) 每对半素至多 \(\lesssim J C_*/N^2\) 个真实 \(j,j'\)；真 \(g,g'\) 分别来自原两份非零差，故即使新角色拆开仍只有软多。按 (1505′) 椭圆与全轴长，所有这类有限项（含扣一部分样本）各归一 \(\lesssim M_\nu J/N^2\)。以下先对 \(E\ne0\) 用 \(y=\sigma/Q_o\)、\(y\mapsto1/(Ly)\) 在 \(L^{-1/2}\) 两折，分别于 \(B\in\{B_o,Q_o\},q=L/B\) 扣各模的**真实水平 DC**（(1496′)）；只有完整 cusp 分量才各自合回 \(\mathscr P\)。

在前两完整伴的每一半，立 \(N_U,N_D\) 为本向两模端尺寸，各为 \(N\) 或 \(P_b^2,X_b^2\)，\(N_U N_D\asymp N^2\)。按本向重数 \(\gamma_o,\delta_o\) 有 \(Q_o\asymp N_U^2/\gamma_o,\ B_o\asymp N_D^2/\delta_o,\ C_*=\gamma_o\delta_o\)。即使混向，(1476′) 的**较粗**原证仍给每个角色共享型
\[
 \sum_{E\ne0}(E,q)\lesssim (N^4/C_*)J^2(1+G^2).
\]
具体 \(e_1|j,e_2|j'\) 为各自独占的真素，公共因子 \(\eta|\gamma_o\) 或 \(\delta_o\) 若非1，先定其余素、两枚真实 \(g,g'\sim G\)（付 \(G^2\)），两真 \(e_i\)-倍数再从固定非零 \(E\) 读 \(\eta\)。若 \(\eta=1\) 则真 \(g,g'|u-d,u'-d'\) 只软多。每型最多 \(N^4/C_*\) 原四标签。于是各完整伴的半轴 DC 归一 \(\lesssim M_\nu J^2(1+G^2)/X_b^4\)，因 \(C_*q\gg X_b^4\)。这里没有把完全重新拆的 \(B_o\) 代入依赖原 \(u-d\) 的 (1486′)。真实非零 Eisenstein 由 (1474′) 半线的两 cusp 系数，每型归一 \(\lesssim J^2(1+G^2)(B/q)^{1/4}/(S C_* B)\)；例如 \(B=B_o\) 的分母为 \(S N_D^{3/2}N_U^{1/2}\gamma_o^{3/4}\delta_o^{1/4}\)，各项远负。

在 \(Q_o=1,B_o=L\) 的第三伴，反折的 \(B=1,q=L\) 上半，因 \((E,L)\lesssim C_* X_b^2\)，DC \(\lesssim M_\nu J^2 X_b^2 C_*/N^4\)，用 \(C_*\lesssim N^2\) 已负。可能的 \(R=0\) 身份 seed 在水平 \(m=AE\ne0\) 真零，且 \(y\ge1/\sqrt L,\ Y\gtrsim A^{-.17-o(1)}\) 时 \(yY\gg1/(LS^2)\)，不在本实帽支集。两折的非零连续分别用真 \((E,B)/[S C_* B]\cdot(B/q)^{1/4}\) 乘 \(J^2\)，其中 \(B=L,1\) 的最坏尺度各 \(\lesssim J^2 X_b^2 C_*^{3/4}/(S N^3),\ J^2/(S N C_*^{3/4})\)。球乘子在连续实线仅软，不积分发散散射幂。

余是 \(q=1,\ B=L\) 原上半的 DC 与确实没添的密格采样作差。\(L^{-1/2}\le y=\sigma<\sigma_*\) 的未抵消水平项由 (1496′) 的 \(|C_F(y)|\lesssim S(E,1)\sqrt y\) 和 \(\widetilde k_\nu(0)=\int\sqrt Yd\nu\lesssim1\)，合全原表归一 \(\lesssim J^2/(S\sqrt N)\)；这里不用 \(M_\nu\)、不对小 \(y\) 的实际取样任意估绝对。

## 3. 一个共同高 \(\sigma\) 截面上，真实采样减去自己的 DC

以下每个 \(y\ge\sigma_*\) 正是未折第三伴的真实 \(y=\sigma\)，出端中心0。在 **这个小节的水平项及密样本差**暂合 \(E=0\) 以组成完整原臂的核；补价仍 \(\lesssim M_\nu J/N^2\)。初始密格样本按真椭圆数。对水平的零输入也无需 \(\sum_R(R,0)/R^2\)：每个 \(yY\) 的 \(1\le R\ll S/\sqrt{yY}\)，每个 \(R\) 的水平均值至多 \(S\sqrt{yY}\)，全 \(R\) 至多 \(O(S^2)\)；非空 \(\sigma_*\le y\lesssim S^2/Y\) 仅对数长。四个原标签在 \(E=0\) 的人数原样。密格外的 DC 和密格的 DC−sample 可一起用真完整平方，不需拆其每个相同左素型。

取 \(R=b_0 C\)。真实 \(s\) 在 \(R\) 单位，\(g,j\) 暂不作单位假设。对于 \(z_0\in(\mathbb Z/C)^\times\)，原 \(s\equiv z_0(C),(s,R)=1\) 在任一实区间的计数等于 \(\varrho |I|/C+O(\tau(R))\)，\(\varrho=\prod_{\rho|R,\rho\nmid C}(1-1/\rho)\)，按这些新素 Möbius。这个主量正是原 \(x\bmod1\) 完成 \(s\bmod R\) 的水平均值。将 \(s+RyX=Z_*\eta,\ Z_*=S\sqrt{yY}=S^2w/R\) 正规化。\(R yY/Z_*=w\)，真径帽是 \(b^2(\eta^2+w^2)\)，支于离零紧区间。有限相成为 \(e_C(a jg/(ud))\)，\(a=(A/b_0)\bar z_0\) 枚举完整单位；\((ud,R)=1\) 留在每臂。对每个 \(a\) 两端的真实非有限相为
\[
 e\left(-\frac{\Lambda}w\frac{jg}{JG}\frac{N^2}{ud}
                  \frac{\eta}{\eta^2+w^2}\right).
\]
按前一实区间计数作一次分部，误差 \(\lesssim\int|\partial_\eta H|d\eta\)，\(H\) 为含径帽的真钟乘积。导数可落在任一臂，最多 \(K\) 及有界的 \((j/J)(g/G)(N^2/ud)\) 乘子；可用同样正臂预算。非密格水平均值自身用 \(Z_*/C\) 乘真 \(\sum_{a(C)^×}\int |H|d\eta\)。所以每个 \(V,b_0,w_0\) 档相对这个完整正臂均值只费
\[
                     \min(1,\ (V/b_0)K V/(S^2 w_0)).                    \tag{1508′}
\]
没有把一份可能很大的密格实际平方当小。

为保真实的 \(K\) 频宽：\(w\) 小时 \(\eta/(\eta^2+w^2)\) 在两紧支符号内是导数与逆导数有界的实坐标。换元后以固定紧正区间变量 \(b\) 表绝对值，可在正臂放宽到对所有 \(R,w\) 共同的 \(b\) 区间、把 \(w_0/w\) 吸进 \(b\)。令 \(\tau\) 为 \(\log b\) 的 Fourier 变量。对共同紧乘积窗 \(x=(|j|/J)(g/G)(N^2/ud)\) 取平顶 \(\psi(bx)\)，核 \(\psi(u)e(\pm\lambda u)\) 的 log-Mellin 平方模 \(\lesssim_D K^{-1}(1+|\tau|/K)^{-D}\)，\(|\lambda|=\Lambda/w_0\)。二阶振荡在固定正区间的 \(\log u\) 二阶导与 \(|\lambda|\) 同阶，远实频反复分部；\(|\lambda|\ll1\) 时直接光滑界。先对 \(\log b\) Plancherel 再取此包；若 \(w\) 有正下界则只 \(K\asymp1\)（软对数），直接在共同 \(x\) 盒作可积 Mellin、Cauchy。所有导数项同理。\(y\mapsto w\) 有 \(dy/y=2dw/w\)，未开户前没有把原依 \(R,W\) 的积分换独立分布；开户后范围可向外取统一真 dyad。在 \(\sigma\ge\sigma_*,Y\gtrsim A^{-.17-o(1)}\) 且 \(R\ge1\) 的非空区，\(w\) 正下界为 \(A^{-O(1)}\)，只有对数多档。

## 4. 真 \(u|jg\) 的三因子有限 Gauss，不能先逐 \(g\) 丢正交

下面 \(l,u_0,v\) 是 \(C=l u_0v\) 的三个局地因子，\(u_0\) 不指原半素 \(u\)。记 \(M=N^2\) 仅在本节作原 \(n=ud\) 的长度，不指原始谱级。固定真实 \(g\sim G\)，从 \(n\) 仅除数软多 \((u,d)\)，且 \(g|u-d\)，故单独展开原物理权 \(\theta_{g,n}\) 给
\[
 |\theta_{g,n}|\lesssim1,\qquad
      \sum_{n\ll M}|\theta_{g,n}|^2\lesssim M/g .
\]
确因先定 \(u\sim N\) 后 \(d\sim N\) 的模 \(g\) 单进程，\(g\ll N\)；各 \(j\)-权如 §1 已共分，每个固定非零乘积软重。这保任意原素门或有界源标签，不用素密度。

定 \(C\asymp C_0=V/b_0\)，对真 \(a(C)^*\) 以单位群乘性 Fourier 展 \(e_C(a\,jg\,\overline n)\)，给每个诱导自本原 \(\chi\bmod l\) 的角色取非本原 Gauss。由在 \(C/l\) 的额外素 Möbius，将 \(C=l u_0 v,(v,l)=1\)；一项系数是 \(u_0\tau(\bar\chi)\mu(v)\bar\chi(v)\,1_{u_0|jg}\,\chi(jg/u_0)\bar\chi(n)\)，或其归一等价共轭。保 \((n,b_0 C)=1\)，其中 \((n,b_0u_0v)=1\) 可作固定系数孔，\((n,l)=1\) 由角色自身保证。对每个诱导角色的 \(v\) 先作软除数 Cauchy，给 **概率且未除实际素数** 的原 \((1/C)\sum_a\) 在 Plancherel 产生 \(1/(C\varphi(C))\)，乘 \(u_0^2l\) 后正是 \(\lesssim1/(lv^2)\)，包括 \(l=1\)。

这时才按 \(h=(u_0,g)\)（\(h|u_0,\ h\lesssim G\)）分，零损除数数。条件 \(u_0|jg\) 等价 \(j=(u_0/h) j_2\)，\(0<|j_2|\ll Jh/u_0\)；非空则 \(u_0/h\lesssim J\)。在**这一固定的 \(u_0,h\) 项**内对真正 \(g\) 用 Cauchy，费用 \(O(G/h)\)，而非每项都花 \(G\)。然后 \(g/h\) 在 \(\chi((g/h)j_2)\) 中是标量，非单位使该 \(\chi\)-项为零；在实 \(\tau\) 中的 \(g/G\) 为模一标量。正负真 \(j\) 分开，\(\chi(j_2)|j_2|^{i\tau}\) 与 \(\bar\chi(n)n^{-i\tau}\) 和真 \(c_{g,n}\) 分离；在绝对平方中共轭后一个整和，把变量接成同一 \(\chi(n|j_2|)(n|j_2|)^{i\tau}\) 非零整积。定 \(g,h,u_0,v\) 的表对所有 \(l,\chi,\tau\) 共同，长度 \(\lesssim M J h/u_0\)，平方质量 \(\lesssim (M/g)J h/u_0\)，各非零乘积只软多因子。真实 \(f((u_0/h)j_2/J)\) 在此步不随 \(l\) 更换。

本原模 \(l\asymp C_0/(u_0v)\) 和平均 \(K^{-1}d\tau\) 的混合大筛给此平方质量乘 \(\lesssim (C_0/(u_0v))^2+MJh/(u_0K)\)。这是[普通本原乘性大筛](https://www.impan.pl/shop/en/publication/transaction/download/product/82297#page=5) 配每个 \(\log n\) 的 \(1/K\) 移区间；Plancherel 的短窗每个整数只取一次 \(1/K\)，故长项有真 \(1/K\)，尾按 (1508′) 后的快降倍档。带实际 \(1/(lv^2)\lesssim u_0/(C_0v)\) 及 \(G/h\) 后，先在 \(g\sim G,h|g\) 用 \(\sum 1/g\lesssim1/h\)。两个剩余系数分别为
\[
 \begin{split}
 &G M J C_0\sum_{u_0v\lesssim C_0} \frac1{u_0^2 v^3}
                         \sum_{\substack{h|u_0\\h\lesssim G}}1/h,\\
 &\frac{G(MJ)^2}{C_0 K}\sum_{u_0v\lesssim C_0}\frac1{u_0v}
                         \sum_{\substack{h|u_0\\h\lesssim G}}1 .
 \end{split}
\]
两和均软。不在 \(g\) 上先交一个 \(G\) 再按 \(C/(C,g)\) 的劣长项多交一个 \(G\)。因此每个实 dyad 的完整正臂有
\[
 \sum_{C\asymp C_0}\frac1C\sum_{a(C)^*}
    \int_{\rm real}\left|\sum_{n,g,j} a_z e_C(a jg\bar n)e(\text{真补相})\right|^2
       \ \lesssim\ G M J\big(C_0+MJ/(C_0K)\big).                      \tag{1509′}
\]
\(b_0|A\) 固定时 \(R=b_0 C\)，一次真实模仅一次，所有被放宽的 \(C,l\) 限制都只在正表。未把 \(j\) 或 \(g\) 先强作 \(R\) 单位。

乘 (1508′)、实际实长 \(Z_*\asymp S^2 w_0/V\)、\(M_\nu/(M^2 S^2)\)，第一项取 min≤1，第二项取有导那一支，第三伴的高 \(q=1\) 总差最终
\[
            \lesssim M_\nu G\left(\frac{J}{N^2}+\frac{J^2}{S^2}\right). \tag{1510′}
\]
第一项的原 \(w_0/b_0\) 只被上包为常数，第二项的 \(b_0,K\) 真抵。真实 \(b_0|A\) 软多，所有 \(V,w_0\) 真 dyad、正测度和 \(E=0\) 的修复都已单列。这里是大 DC 与恰未添的密样本的**有号差**小，非认为二者各自绝对小。

## 5. 四个真角色号集、谱数据及其适用边界

对所有方向，\(L\)、\(E\)、seed 的 \(S\sqrt L\) 和整轴 \(dy/y\) 完全相同。令 \(\mathfrak P_i=[P_i,P_i']\)、\(\mathfrak X_i=[X_i,X_i']\)，其中同素时如实是那枚素，四个整数两两互素。若真实旧正线为 \(F\)（原始 \(M_f|L\)），记 \(w_{\mathfrak H}=w_{(\mathfrak H,M_f)}(f)\)，所有缺素均取正。原 \(\mathscr P(F)\) 已严格杀反射奇与 \(w_L=-1\)，四个角色号的积为+。前三张完整图与第三伴补成整轴的尖点系数，在 (1481′) 的真实同一 \(E,L,F,a_z\bar a_{z'}\) 上精确合为
\[
 w_{\mathfrak P_2}w_{\mathfrak X_2}
 + w_{\mathfrak P_2}w_{\mathfrak X_1}
 + w_{\mathfrak X_1}w_{\mathfrak X_2}+1
   =(1+w_{\mathfrak P_2}w_{\mathfrak X_2})
    (1+w_{\mathfrak P_2}w_{\mathfrak X_1}).                              \tag{1511′}
\]
其中最后的 1 来自 \(B_o=L\)，不是另加一次物理常数。故恰可只留
\(w_{\mathfrak P_1}=w_{\mathfrak P_2}=w_{\mathfrak X_1}=w_{\mathfrak X_2}\)，在该子族的 (1511′) 系数是4。八异满级等价于两真记录对应角色的四个符号逐一相同，**或全部相反**；正式符号候选 \(2^4\cdot2=32\)，非本征谱人数。若某一角色在 \(M_f\) 全缺则四个角色乘积号各+，不强未缺的成对素每枚各+。对轻共享也按各自真实 \(\mathfrak P_i,\mathfrak X_i\) 的 lcm，无需共素系数虚平方。相连的单臂符号条件 (1495′) 不在本父。

在这**同一个**充分父取 (1479′) 的正 Abel 径 \(\kappa=5,\ \mathcal R=.170\log A\)、无二进改权。整质量幂 \(\mu=.170(\sqrt{25.25}-5)<.004240\)，实 \(|t|\ge5\) 衰减 \(A^{-.850+o(1)}(1+|t|)^{-D}\)；低实软，互补最大税 \(.170(\sqrt{25+(7/64)^2}-5)<.000204\)。所有半轴在真实 \(L^{-1/2}\) 折，实际 \(q_{\rm eff}=1/y\le\sqrt L\) 与原 partial divisor 无关；(1471′) 的好/坏 \(k\) 仍在同一真 \(E,L\) 上，故统一的高实/三四共享余量分别 \(.827445-.850=-.022555\)、\(-.012330\)（粗互补的 \((S^2/A)^\vartheta\) 足抵此径）。新几何最紧来自 (1510′) 的
\[
                  .004240+.047760+2(.172660)-2(.199815)=-.002310 .
\]
(1488′) 的精确漏素组先定 \(M_f,e,T\)，(1511′) 只依该组的已留真素和 \(f\)，不见正在合的自由素或 \(j,j'\)。三处 Hölder 仍在其真实正矩。原表全部低实 981/1152 的未税最紧 \(-.0182979\)，现在加最大互补税仍负，故这 981 位全含互补。保守平方误 \(O(A^{-.00230+o(1)})\)。余下只是真同号条件下、低实 \(|t|<5\) 或互补的实际未扭中央首矩。它**可以在此受限子族把原 \(w_D\) 替成1，不可在用普通 \(\infty,\infty\) 非正 Kuznetsov 迹时把这个投影凭空抹掉**。未合闭普通全级，也未和 \(.409\) 父交乘。


---

## ellrawleftmatchedcentral

# 四素左臂的真正匹配正父：整分裂周期同时保两臂局部号，并把实端压到 .640

固定每一个给定大偶数 \(A\)，接 ellrawleftarmfricke 19:48:48.293092Z (1)–(8)，仍是 #417 §§2–4、[#517 §2(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 两真右素共用同一原表的有号一次量，不是逐行已取绝对的 #517(4)。借第一盒 sourcei56coloredfricke (1492′)–(1494′) 避共享交向的思想，但这里在真正左右两岸加**不放回完美匹配**，使恰共一端的所有记录期望严格为零，不再以 \(3i/2\) 球矩付它。代价是真同一边厚 \(N\) 倍，不假它小；下文另开同边的两素真实整轴和字面零。

结论：有一份从原真表出发的充分正父，其余量至多是四个单漏及最高四真素的原本征中央有号首矩；它们均须反射偶、每个漏素旧位为正、每一条原 \((u,d),(u',d')\) 臂的局部号积为正，且实 \(|t|<.640\) 或属互补。还给另两份各自同父的联合真实限制 \((|t|<.820,\lambda_f(2)>1.40)\)、\((|t|<1.180,\lambda_f(2)>1.70)\)（实窗包含互补）；三者不取交。原充分平方各可保 \(A^{-.00070+o(1)},A^{-.0020+o(1)},A^{-.0015+o(1)}\) 的**已付部分**。未估这些普通剩项自身。

## 1. 真实母及协方差

仍以 \(z=(u,d,j,g,\ell),u-d=g\ell>0,\ e=jg,\ x_z=e/(ud),0<j\asymp J\le H,\ g\asymp G\le F\)，真 \(u,d\asymp N\) 为不同颜色素、\(u,d\nmid A,\ e<\min(u,d)\)。两臂初始颜色在整个估计中相同，排 \(u=d'\) 或 \(d=u'\)。共同右素权在首次 Cauchy 前拆实；真正 \(m\) 平台已取中心 \((A/u+A/d)/2\)，故实原半相为 \(-Ax_z/(2Rs)\)，源 \(a_z\) 为 ellrawleftarmfricke §§1–2 真正 Hermitian 实 Fourier 分离所留的实系数。正反两钟 \(F_z,F_z^\vee\) 的有限模分母各为 \(uR,dR\)，后者仅对调 \(u,d\) 模位置（不是改变 \(u-d\) 的原记录）；两者的真实单位门、共同实正帽 \(b(|RV+s|^2/(\Im V\,S^2))\)、实际实修相与原文 (2),(3) 全保。在原右素样点、对称小 \(\sigma,W\) 盒上取实部，**先于第二次 Cauchy** 可将单臂换成 \((F_z+F_z^\vee)/2\)。归一 \(\mathcal D=N^4S^2\) 不变。凡本稿谈“正父”均指全 \(\sigma>0\) 的 \(d\sigma/\sigma\)、\(R\ge1,s\in\mathbb Z\) 的原同一完整正平方，非在已展开谱上删共享项。

把给定真 dyad 的两端分别嵌到两份长度相同的整数表，各补到固定 \(n\asymp N\)。选均匀双射 \(\pi\)，每个可能的有向真边 \((u,d)\) 另独立选公平位 \(\epsilon_{ud}\)，不随 \(g,j,\ell\) 相变。在上面共同的线性式中单臂换为
\[
 {\mathbb E}_{\pi,\epsilon}
 n\,{\bf1}_{\pi(u)=d}\bigl({\bf1}_{\epsilon_{ud}=0}F_z+
                               {\bf1}_{\epsilon_{ud}=1}F_z^\vee\bigr).
                                                                         \tag{1}
\]
均值逐真记录恰是原所需平均，判定\(\pi(u)=d\)只涉及各自整数地址而非谱、右素或所选共模。取 Jensen / 外 Cauchy 后用**整份颜色及匹配期望**，非声称任一匹配都给原源。扩整与非负径卷只在每个匹配的真平方上作。对两真边非交、恰一端共及全共依次有
\[
 {\mathbb E}\,n^2{\bf1}_{\pi(u)=d,\pi(u')=d'}=
 \frac n{n-1},\quad0,\quad n.                                          \tag{2}
\]
非交的四种朝向各再乘 \(1/4\)；同边两纯向各乘 \(1/2\)、交向严格零。这里的“同边”包括一切不同的 \(j,g\)；不依赖素密度、真实度或独立同位抽样。首系数为所有四异同一个常数，故在后续真正合一个漏素之前、与之后一样；若有固定独立原 Fourier 槽，每槽分别做 (1)。同边两纯向的完整轴经 \(W_L\) 换端相等，亦可逐方向分开估。

## 2. 同一真边的整轴：先付实际 \(E=0\)，余波不混高行度

同边 \(Q=u,D=d,L=ud\)，\(E=e-e'\)（反向交换 \(Q,D\)），真实级为两素而非四素。\(E=0\) 时给 \(u,d,g,g',j\) 后 \(j'\) 唯一，\(g,g'|u-d\ne0\) 只软；一边仅 \(O(J A^{o(1)})\) 对。每固定 \(\sigma,W\) 的真 \((R,s)\) 为过原点面积 \(O(S^2)\) 的椭圆中本原点，若最短格只有一实射线也只两点。同边原方向 \(s\ne0\) 由 \((s,u)=1\)，反向同理；椭圆的两半 \(R\ge1,|s|\ge1\) 给 \(\log\sigma\) 有效长度 \(O(1+\log A+d(i,W))\)。故 (2) 后的全字面零仅
\[
                          \lesssim (J/N) M_\infty M_{\rm const},          \tag{3}
\]
\(M_\infty\) 是实际选径测度的整质量，\(M_{\rm const}=1\) 或 §4 同一正有限 Hecke 在常函数的质量。这个 \(N\) 的损失不能免；比前稿用 \(J/N\) 乘 \(3i/2\) 球矩不同。

\(E\ne0\) 则 \(0<|E|\lesssim JG<\min(u,d)\)，故 \(m=AE\) 在两素都真单位。对每个 \((u,d)\)，实际正负有号 \(E\) 表在 \(Y_1=|E|\) 真 dyad 上的二范 \(\|\Gamma\|_2\lesssim J^{3/2}\)：每个 \(g,g',j,E\) 只一个 \(j'\)。其余 \(g,g'\) 从同非零整差读。正反均为 KY Prop. 2.6 的真下行，折本身的 \(W_L\) 半轴得到 \(y\ge L^{-1/2},\ q_{\rm eff}=1/y\lesssim N\)，并非选一短 \(\sigma\) 段。先逐半轴去真实横 DC：各组非零 \(E\) 的 \(\sum_R (m,R)/R^2\lesssim1\) 与 \((m,q)=1,\ q\asymp N\) 给每对 \(M_\infty M_{\rm const}S^2/q\)。归一后 \(O(M_\infty M_{\rm const}J^2/N^2)\)，包括 (2) 的 \(n\)。余非零 Eisenstein 的入出系数乘积用 \(v v^*=B(v,q)^2\)、\((m,L)=1\)、\(\int_{L^{-1/2}}^\infty y^{-1/2}dy/y=2L^{1/4}\)，每对 \(O(S/N)\)；归一后 \(\lesssim J^2/(N^2 S)\)。不能逐发散常幂积分。四异的横 DC、连续也分别是同量级，由前稿 §4 的各半轴重算，仅多共同 \(n/(n-1)\)。

对同边差非零的整个两素尖点谱（含真实旧向量），沿 ellrawleftsphericalshared (4)–(6)：写 \(k\ne0,\ |k|\asymp K\lesssim(1+|t|)q_{\rm eff}\)（外段留可积的真 \(K_{it}\) 尾）。固定 \(\delta|(A,E)\)，\((A,L)=1\) 的真实反演用 \(\lambda(A/\delta)\rho(|E|/\delta)\)。好 \(k\) 的 \(\rho(k)=\rho(1)\lambda(|k|)\) 与 \(\rho(|E|/\delta)\) 按真 Hecke 合作一表，范 \(\lesssim\sqrt K\,\|\Gamma\|_2\)（降约 \(d^2\) 后每项只软多乘积，最后按 \(d|k,E/\delta\) Cauchy）。最大长 \(Y_1K\lesssim JGN(1+|t|)<L(1+|t|)\)；固定 \(A/\delta\) 的另一真实 \(\rho(A/\delta)\) 二范由 \(\sqrt A/L<1\) 为软。互补 \(\vartheta\) 将 \(X=\max(1,cL/(Y_1K))\) 的模带储备置在后一整积表，配真实 \(A|E|/(LS^2)\) 及 \(K/q_{\rm eff}\) 两 \(K\)-Bessel，剩 \((q_{\rm eff} S^2/A)^\vartheta\lesssim(NS^2/A)^\vartheta\) 与 \(\sqrt{K/q_{\rm eff}}\)（多项式的 \(K/q_{\rm eff}\) 超尾另还）。坏 \(k\) 只 \(O(K/N)\) 个，真两傅里叶二范及好位点界另付 \(A^{7/64}/\sqrt N\)，入表的例外储备 \(X_E=cL/Y_1\) 足够。\(y>1\) 时 \(K\ge1\)，真实 \(K\)-Bessel 的任意次尾在整 \(dy/y\) 可积。所有共同实模式把 \(\Gamma\) 留在原两素；不从某个选出的匹配事后更换表。

于是 (2) 已乘后，整个两素尖点粗价为
\[
 \lesssim \frac{J^{3/2}}{S}\cdot
       \sup_{\vartheta=0\ {\rm or}\ 0<\vartheta\le7/64}
 |\widetilde k_\nu(i\vartheta)|\,M_{2,\max}\,
 \left[(NS^2/A)^\vartheta + A^{7/64}/\sqrt N\right].                  \tag{4}
\]
在实轴低段把 \(\vartheta=0\) 意解为共同软上包，实高的固定阶热/光帽可积。前因是 \(n \cdot N^2 S\sqrt L\,J^{3/2}/\mathcal D\)；不假每个同边 \(E\) 只有软重。

## 3. 四异的真谱与十一低起源

四异恰乘不依真四标签的 \(n/(n-1)\)，故取完整竖轴后保前稿 (6) 的 \(w_{dd'}(1+w_uw_d)(1+w_{u'}w_{d'})\mathscr P(f)/4\)，\(\mathscr P(f)\) 正是未扭中央值乘真 Gamma 和 \(\rho_f(1)\)，\(\mathscr P(f_0(a\,\cdot))=\mathscr P(f_0)\) 逐个漏位旧负严格零。所有符号只在整周期合后使用，无逐 \(k\) 选号。对 \(L\asymp N^4\) 的全部尖点本征系（未挑起源之前），同前 (7) 的 \(4,2,4\) 给实谱毛预算 \(N^2J/S\)。互补细节：在真实 E 臂用 [Pascadi (3.29)](https://arxiv.org/pdf/2404.04239#page=17) 的空几何权 \(X_E\asymp L/Y_1\)，因 \(Y_1\lesssim N^2JG<L\)，\((m,L)=1\)，只用在正的 E 二范一次。入端 \(K_\vartheta(A|E|/(LS^2))\) 在 \(AY_1/(LS^2)\lesssim1\)；相应剩 \((S^2/A)^\vartheta\)。出端 \(\sqrt{Ky}(1+1/(Ky))^\vartheta\) 在 \(Ky\ll1\) 有界，\(K^2\lesssim L\) 的好位真实四范无需再取例外储备；坏 \(k\) 以 \(A^{7/64}/\sqrt N<1\) 的两真实谱范还。故四异全实/互补预算连同实际径乘子是
\[
             (N^2J/S)(S^2/A)^\vartheta
              |\widetilde k_\nu(i\vartheta)|                              \tag{5}
\]
（实轴 \(\vartheta=0\) 时用该实参数自己的乘子）。测试 \(M_2(\lambda_f(2))\) 可另乘上包；先在这个有号和的真实 Hölder 内筛高实、再在其余真谱筛低二位，不称任一密度可单独乘在照面相位。对于前稿 (8) 的 11 个 \(w\ge2\) 真 proper，仍然是同样的真实 \(\sqrt N J\) 聚源或单个 \(p\) 的 \(O(N^{-1/2+7/64})\) 余项；几何系数不随自由 \(p\)，谱位因子只看 \(f_0,M\)。故 (8) 仅需换上以下各自的 \(\chi(\vartheta)\) 并乘 \(M_{2,\max}\)；原三层上界均 \(\le-.0521142\)，即使粗加 .006+.004 仍负。这不是把其他新父谱的“已付”移置。

## 4. 同一母的有限二位、多套可单选预算

A 档不用有限处。B、C 档在 (1) 已正扩的母上实际先添非负组合 \(\sum_{i=0}^{2m}(v_i/v_0)\,\mathcal S_i\)，其中 \(\mathcal S_i\Phi(V)=2^{-i/2}\sum_{ad_0=2^i}\sum_{l(d_0)}\Phi((aV+\mathfrak c l)/d_0)\)。共同奇 \(\mathfrak c\) 是含各可能真左素一次的乘积；定一个真实方向后 \(\mathfrak c/Q_o\) 奇，使 \(l\) 在 \(d_0\) 的真类上置换，故归一正是该奇层的 \(T_{2^i}\)。若 \(s+R\mathfrak c l/d_0=0\)，原方向强制 \(u\mid s\) 或反向 \(d\mid s\)，都不可能；故 \(|s+R\mathfrak c l/d_0|\ge1/d_0\)，前面全轴长度只多 \(O(i)\)，无需以上公倍数的实大小读除数。各点的原本原椭圆经行列式1仿射作用仍为同面积。取横 DC 的全周期在每 \(T_{2^i}\) 先完整拼合，真半轴高度伸缩后上包为全正轴；所以只付它对常函数的本征值一次。非零 Eisenstein 的临界线在2温和，乘子仅软。详见 sourcei56productperiod (1489′) 后整轴/水平权证明，此处每一个 \(Q_o\) 是实际 PQ 有向输出级。

记 \(\theta=7/64,\ B_s=2\cosh(\theta\log2),B_0=3/\sqrt2,c=(B_s-b)/2,d=(B_s+b)/2,\gamma(x)=\operatorname{arcosh}\max(1,(x+c)/d)\) 对 \(-B_s\le x\)。取 \(P(x)=U_m((x+c)/d)^2=\sum_i v_i U_i(x/2)\)，\(2m=\eta\log A+O(1)\)。ellrawleftsphericaldyadic (3) 的生成式与 SU(2) 线性化给 \(v_i\ge0,v_0\ge A^{\eta\gamma(2)-o(1)}\)。故 \(M_2=P/v_0\) 在所有 \(\lambda_f(2)\le b\) 处至多 \(A^{-Z+o(1)}\)，在包括互补的全部尖点谱至多 \(A^{U+o(1)}\)，在常函数至多 \(A^{m_2+o(1)}\)，其中 \(Z=\eta\gamma(2),U=\eta(\gamma(B_s)-\gamma(2)),m_2=\eta(\gamma(B_0)-\gamma(2))\)。归一恒等系数1，未对原几何挑随标签的二位有号权。径核仍正逆 Abel，参数 \(a,R=r\log A\)，记 \(\mu=r(\sqrt{a^2+.25}-a),\chi(\vartheta)=r(\sqrt{a^2+\vartheta^2}-a)\)。整质量指数 \(\mu\)，实 \(|t|\ge a\) 额外 \(-ra\) 含快尾。

|同一套参数| \(a,r;\ b,\eta\) | \(\mu,m_2,U,Z\) | 同边字面零 | 四异实高 | 四异低二位 |
|---|---|---|---:|---:|---:|
|A| .640,.6065；无 |.10441360,0,0,0|−.00074640|−.00096800|不切|
|B| .820,.477；1.40,.4775|.06697871,.03538615,.00176628,.38991748|−.00279515|−.00218172|−.00272548|
|C|1.180,.333；1.70,.6935|.03382000,.06973989,.00361924,.38949854|−.00160012|−.00212876|−.00230654|

这三列分别是 \(\mu+m_2+h-\nu\)、\(2\nu+h-\sigma_S+U-ra\)、\(2\nu+h-\sigma_S-Z\) 的十六角最大（\(\sigma_S=\log_A S\)）。(5) 低二位的额外 \((2\sigma_S-1)\vartheta+\chi(\vartheta)\) 凸，两端中0为最大。所有实际非零水平项费用 \(\mu+m_2+2(h-\nu)\le-.1059\)；(4) 的实底 \(3h/2-\sigma_S\le-.07825\)，加 \(\max\chi\le .005628,\ U\le .003620\) 和 \(A^\theta/\sqrt N<1\) 尚有严格余量。因此 (3) 的同边对角、而非任一单共享的假残留，是本表最紧的物理预算；各种余谱仍是同一真正四异最高或漏1位的有号首矩，不以已扣掉两个物理素槽为证明。


---

## rawsixunmarkedorbitouterplus

# 饱和六素真实 Hecke 中央父的两个外 Fricke 正号：三张补图只添非负稀页，不把大水平常项硬估成小

接 rawsixunmarkedheckeorbit 19:31:46.010066Z (1)–(7)、orbitlower 19:39:38.846392Z (1)–(6)，并沿用它们真正的 \(a=.6340,R=.6624\log A\) 球帽、全 \(\delta\bmod k\) 的权 \(\tau((\delta,k))\)。本稿是从相同原物理正父**另加三份非负项**所得的充分父，不是在旧有号中央和中任意保留某些谱号。除 orbitlower 原来还余的 22 个低实/互补起源外，现还能同时严格要求原六素上的 \(W_r=W_b=+1\)；已经有 \(W_L=+\)，故内四素总 \(W_T=+\)。每一漏素的旧向量仍必须正，中心周期未扭。仍不估这些真同号主方向自身。

## 1. 同一点评的三张真实平方；只添客观定义的部分行

照旧 \(t=rb\asymp S,\ s,s'\asymp S\) 是各自的真实两内素积，\(T=ss',L=tT,m=-A(js'-j's)\)，\(b_k\ge0,k=g\asymp G\le F,\ B_k=N^2/k,\ \mathcal N=(G/F)/(N^2 S^3)\)。只在 \(d\in\{r,b,rb\}\) 添图，记 \(q=t/d\)（最后一张 \(q=1\)），评价原来的 \(\zeta=\alpha/k+yW\)，\(W=X+iY,\ \alpha=-\delta\bar t\bmod k,\ y=\sigma/(tk)>0\)，\(\alpha/k\) 约分后的真分母 \(d_0\mid k\)。部分除子换成 \(Td\)，互补为 \(q\)。据 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4)，下行为 \(\sqrt{Td}(qU,z)\)，\(U\ge1,\ (U,Td)=1,\ (z,qU)=1\)；\(Td>1\) 故无 \(U=0\)。令 \(c=qU,\ x=z+c(\alpha/k+yX),\ h=cyY,\ w=U\sqrt{qyY/B_k},\ Z_*=B_k w/U=\sqrt{q B_k yY}\)。上行确定的实部 \( (Td\,z)^{-1}/c-(Td\,c)^{-1}\Re(1/(x+ih))\)。因此每一真下行的平方是
\[
 b^2((x^2+h^2)/Z_*^2)
 \left|\sum_{s\perp tU,\,0<|j|\asymp J,\ (j,s)=1}
       \beta_s f(j/J)e_c(-Aj/(dsz))\,
       e\!\left({A j\over tUs}\Re {1\over x+ih}\right)\right|^2 .       \tag{1}
\]
这里 \((U,d)=1\) 另为外门、\((s,U)=1\) 在各臂内；\(q=1,\ U=1\) 的有限字符为1。\(b\) 是原同一平台，\(b_k,\beta_s,f\) 与原父**相同**。上式开平方正是核 \(\mathsf P_{m,L,k}(W_{Td}\zeta)\)，也在共享内素成立（此时仍有 \((Td,q)=1\)）。

定共同分割 \(y_*=1/(d_0 S^{3/2})\)，不依 \(s,s'\)；在 \(y\ge y_*\) 切 \(q\asymp Q,\ U\asymp V,\ w\asymp w_0\) 的固定二进格（\(q=1\) 取 \(Q=1\)），外置 \(b_0=(A,c)\mid U,\ C=c/b_0\)。记 \(\Lambda=AkJ/(S^2N^2)\lesssim1,\ K=1+\Lambda/w_0\)。给定 \(k\)，以下格条件允许固定绝对倍数边界，实用定义取
\[
 \text{密格}\quad \frac{(QV/b_0)K}{B_k w_0/V}\le1.                   \tag{2}
\]
新父是旧原充分平方加三张 (1)，共用 \(\mathcal N,b_k,\tau((\alpha,k)),d\nu(W)\,dy/y\)，只添 \(y<y_*\) 或 \(y\ge y_*\) 的**非密格**。故它真的逐张正扩。原 \(\delta=1\) 命中与所有外敌对系数仍由 heckeorbit §1 还原。真实 \(U,z\) 本原椭圆面积 \(O(B_k)\)。对固定 \(W\) 的支上 \(y,U,z\) 与 \(1/y\) 皆多项式：若 \(kz+c\alpha\ne0\) 用整数及径帽；整零则 \(U\mid k\)（\(U\mid kz\) 且 \((U,z)=1\)），径帽**离开零**给 \(y\asymp B_kY/(qU^2|W|^2)\)。于是只花软多个档。尚未用任何四异谱剪去正质量。

## 2. 实际新增共内素的费用，尤其 q=1 的真零

固定 \(W,k,t,\alpha,y\)，(1) 的有限地址 \(X_0=[-A/(dz)]_c\)。新实相依 \(j/s\) 一根。直接用 sphericalabel §2 的实际 \(j\)-Poisson：全钟及其两内孔的非零整载体 \(s n=X_0+c i\ne0\)（剥一内素时改为剩余分母），同一真移心，给全行 \(\lesssim S\)、固定一共有内素 \(p\) 后 \(\lesssim J+S/p\) 的钟一范；任意非零载体连远壳只软多除数。若 \(q>1\)，它在 \(q\) 是单位；若 \(q=1,U\nmid A\) 也不可能字面零。用椭圆本原人数 \(O(B_k)\)、饱和权和 \(\lesssim k\) 给共内素（含 \(D=0\)）总价 \(\lesssim (G/F)GM_\nu(J/S+1/E_-)\)，\(M_\nu=\int d\nu\lesssim A^{.114885281}\)。

仅 \(q=1,U\mid A\) 才真有 \(X_0+c i=0\)，这些 \(U\) 共软多个。\(y<y_*\) 时每个 \(U\) 的实际 \(z\) 数 \(\lesssim1+\sqrt{B_kY/(d_0S^{3/2})}\)。此处甚至用全两钟 \(O((SJ)^2)\)，因为 \(\int\sqrt Y\,d\nu\lesssim1\)（容对数），\(\sqrt{B_k/S^{3/2}}\ll N/S^{3/4}\ll M_\nu\) 对原选帽及所有 \(k\)。上半需估的**保留非密格**在 \(C=1\) 即 \(Z_*\ll K\)，同一 \(y\) 只有 \(O(1+K)\) 个 \(z\)。当 \(w\) 小于一个固定小常数时，径帽强迫 \(x/Z_*=\eta\) 的绝对值在固定正区间，故真零 Poisson 权为 \(O_M(J(1+\Lambda/w_0)^{-M})\)，因实际频 \((A j/(tUs))\Re(1/(x+ih))\) 的 \(j/J\) 系数大小 \(\asymp\Lambda/w_0\)；先去内孔 \(j=pj_1,s=ps_1\) 后尺度仍是同一 \(J/s\)。当 \(w\) 有固定正下界，支上 \(w=O(1)\)，\(K=O(1)\)。凡包含真零的一臂用该衰减，另臂用原 \(O(SJ)\) 即够；两非零照前。于是例外总至多
\[
 \lesssim (G/F)\,G M_\nu\, J^2/B_G,\qquad B_G=N^2/G.                   \tag{3}
\]
不以人为假设 \(U\perp A\) 消掉这一项。以下已开**四异**部分可用真实四素颜色期望写两张可不同的分离内源；需要上界乘积时才分别对这两个实际臂 Cauchy。后面不会把四色剪在未开正平方上。

## 3. 密格的样本反补本身的水平 DC，并在稀格留真 DC

四异的完整 (1) 先按 \(y_*\) 折：第一半 \(W_{Td}\) 以上述原中心，第二半 \(W_q\) 中心由 \(LA_1A_2=-1(d_0)\) 给，真下限 \(1/(d_0^2 L y_*)\asymp1/(d_0\sqrt L)\)。真实删掉的上半密格物理样本仍须**减回**。第一半水平均值在定 \(U,W,y\) 就是逐 \(a\bmod c\) 的单位和乘 \(c^{-1}\int_{\mathbb R}dx\)，有限相见 (1)，由平移真实 \(x\bmod1\) 得，和 heckeorbit §3 一致。设 \(C=c/b_0,\ b_0=(A,c)\)，剩有限相在 \(C\) 单位（模1独点）。定 \(z_0\in(\mathbb Z/C)^\times\) 时额外 \((z,c)=1\) 只去 \(p|c,\ p\nmid C\) 的倍数；这些 \(p\) 都与 \(C\) 互素。任意实区间的计数是 \(\varrho |I|/C+O(\tau(\mathrm{rad}(c)))\)，\(\varrho=\prod_{p|c,p\nmid C}(1-1/p)\)，由 Mobius，**无 \(b_0\) 的步长损失**。分部和给对任意紧 \(C^1\) 函数（任意平移 \(\theta\)）
\[
 \left|\sum_{z=z_0(C),(z,c)=1} H(z+\theta)-
     \frac{\varrho}{C}\int H(x)\,dx\right|
          \lesssim\int |H'(x)|dx .                                      \tag{4}
\]
主量恰为原真 DC，在 \(C=1\) 也成立。应用于那一对**仍含所有内标签**的钟乘积和径帽：\(x=Z_*\eta,\ h/Z_*=w\)，积分长 \(Z_*\)；对 \(\eta\) 的导数最多代价 \(K\)，且至多在一个钟乘多一个共同分离的 \(jS/(Js)\)。故每个密格所得差与非密格真实 DC 均可用下节同一正的两个臂；相对 \((Z_*/C)\sum_{a(C)^*}\) 的系数为
\[
          \min\{1,\ (QV/b_0)K V/(B_k w_0)\}.                             \tag{5}
\]
这不是逐 \(z\) 或逐双钟认定已小，也不是擅自从旧谱删 DC；密格恰是新父未添加、故在完整 \(W_{Td}\) 展开式中需还其真实采样。不同 \(d\) 仅有限相加。

## 4. 整合数有限 Gauss 与同一实频的带宽节省

在定 \(k,W,d_0,Q,V,b_0,w_0\) 时，把每个 \(U,q\) 的 \(y\) 换为 \(w\)，\(dy/y=2dw/w\)。先开 (4) 的误差上界或 DC 的正臂才可去原 \(y\ge y_*\) 与部分 \(U,q\) 门。外补素乘积 \(d\sim S/Q\) 单独固定，最后合其真实人口 \(\lesssim S/Q\)（\(q=1\) 包真两素 \(t=d\)）；给 \(c=b_0 C\) 时 \(q\) 从真 \(c\) 读，只软多或为1，\(U=c/q\)。有限相的 \(A/b_0,d\) 单位只置换 \(a(C)^*\)，原 \(s\perp d b_0 C\) 仍在。

薄 \(w\) 时 \(\eta/(\eta^2+w^2)\) 在帽的两支各为导数与逆导数有界的实坐标，远离0。固定符号，真实实模式是 \(e(\lambda b\, |j|S/(Js))\)，\(b\) 在固定紧正区间，\(|\lambda|\asymp\Lambda/w_0\)。可在实积分 Cauchy 后把 \(t/S,w/w_0\) 的有界倍数吸进 \(b\) 并在正范放宽为共同紧区间，使所有 \(c\) 用同一 \(\lambda\)。对 \(\psi(b|j|S/(Js))\equiv1\) 选择紧补帽，令 \(\widehat K_\lambda\) 为 \(\psi(u)e(\lambda u)\) 的 log-Mellin 变换。在 \(\log b\) 完整 Plancherel，\(|\widehat K_\lambda(\tau)|^2\ll_M K^{-1}(1+|\tau|/K)^{-M}\)，由 \(\log u\) 二阶导与远频分部。\(w\) 有固定正下界时实相全导有界；不用该可能分歧的换元，只将有界频作同样紧 Fourier/Mellin 分离取 \(K\asymp1\)（可按 \(e(\lambda\eta/(\eta^2+w^2)\,x)\) 对单变量 \(x\) 作迅降 Mellin、再 Cauchy，包与 \(\eta,t,c\) 无关）。故费用是一个**平均**的 \(\tau\) 窗；在 (4) 两臂衍生项同样适用。

以下给出真实所用归一的正臂界，\(C\asymp C_0=QV/b_0\)。对 \((j,s)=1\) 先按 \(\omega|s,j\) Mobius，只有 \(\omega=1\) 或一枚内素。定 \(\omega\asymp P\)，写 \(s=\omega s_1,\ j=\omega j_1\)；原模上 \((\omega,c)=1\) 后相为 \(j_1/s_1\)。先对 \(\omega\) 作 Cauchy 并求和至多花 \(P^2\)，不是假不同素独立。对单位 \(a\bmod C\) 作完整乘性 Parseval。令诱导本原角色模 \(l\)，开 Gauss 和：给 \(C=l u v,\ (v,l)=1\)，Mobius 项系数 \(\mu(v)\bar\chi(v)\,u\tau(\bar\chi)1_{u\mid j_1}\chi(j_1/u)\)（用共轭角色则全式共轭），\(|\tau(\chi)|=\sqrt l\)，\(l=1\) 也保。各 \(u,v\) 用软除数 Cauchy 后，在 \((1/C)\sum_{a(C)^*}\) 的实际 \(1/(C\varphi(C))\) 归一里只花 \(\lesssim1/(l v^2)\)。先固定 \(u,v\) 则 \((s_1,uv d b_0)=1\) 可留在共同系数，\((s_1,l)=1\) 由角色保；其它外门在正平方去。真 \(j_2=j_1/u\ne0\) 的角色与 \(|j_2|^{i\tau}\) 同向，而 \(s_1\) 的角色与 \(s_1^{-i\tau}\) 正好反向；在乘积的绝对平方内共轭 \(s_1\) 这一个因子，得到同一 \(\chi(s_1|j_2|)(s_1|j_2|)^{i\tau}\) 整积表。它不随 \(l,\chi,\tau\) 改源，归一伸缩的模一常量不影响绝对值；\(j_1/u\ll J/(Pu),\ s_1\ll S/P\)，由真非零乘积除数，其长度和平方质量各 \(\lesssim SJ/(P^2u)\)。若 \(P u\gg J\) 无项。原两内孔、\(C=1\)、\(u|j\) 非单位均在此式内。

本原角色对 \(l\asymp C_0/(uv)\) 的混合大筛，在平均 \(K^{-1}d\tau\) 及上述迅降包下，乘这张质量 \(O((C_0/(uv))²+SJ/(P²uK))\)。可从[普通本原乘性大筛](https://mypage.concordia.ca/mathstat/cdavid/PAPERS/Balog-Cojocaru-David-2010.pdf#page=10)独立推：对长 \(O(K)\) 的积分，用 \(\log n\) 长 \(1/K\) 区间示性的 Fourier 变换在该频窗 \(\gg1/K\)，Plancherel 后为 \(O(K)\int\) 该短和的平方；此整区间长 \(O(1+N_1/K)\)，给每项恰 \(1/K\) 的回重。远窗分倍用迅降。最后合 \(u v\lesssim C_0\)：定 \(u,v\) 的 \(1/(lv^2)\lesssim u/(C_0v)\) 与短积质量相乘后，两项分别只合 \(\sum u^{-2}v^{-3}\) 及 \(\sum(uv)^{-1}\)。补两个 \(P\) 后，得全部 \(C\) 的正臂
\[
 \sum_{C\asymp C_0}\frac1C\sum_{a(C)^*}\int_{\rm real}
      |\mathcal A_{C,a}|^2
 \ \lesssim\ SJ\left(C_0+\frac{SJ}{C_0 K}\right).                     \tag{6}
\]
不以多素模数的射影阶乘逐模作软，本处只用经典 Dirichlet 角色大筛；\(q\) 是从 \(c\) 真实读而非每条 \(C\) 再乘 \(Q\)。原归一在 \(w\) 档的实宽 \(Z_*=B_k w/U\)，故 (6) 乘 \(w_0/V\)，是真 \(1/V\) 而非 \(1/V^2\)；外 \(d\) 人数 \(S/Q\)，且 \(\mathcal N\sum_{k,\alpha}B_k \lesssim (G/F)G/S^3\)（此处各定 \(k\) 的票系数一致）。定 \(b_0|A\) 后，(5)–(6) 总给
\[
 \lesssim(G/F)GM_\nu\, w_0
  \min\!\left(1,\frac{QV^2 K}{b_0 B_k w_0}\right)
  \left[\frac{J}{S b_0}+
        \frac{b_0 J^2}{Q^2 V^2 K}\right]
 \ \lesssim (G/F)GM_\nu
       \left(\frac{J}{S}+\frac{J^2}{Q B_G}\right).                      \tag{7}
\]
第一项用 min≤1，第二项用真实 discrepancy 的那一臂；故两处 \(b_0\) 精确抵，不假 \(A\) 素，合真实 \(b_0|A\) 只软。临界 \(Q=1\) 也过。

## 5. 另一真半、全部谱与余项

\(y<y_*\) 的折半下行 \(B'=q,\ q'=Td\)。\(U>0\) 水平 DC 仍是 additiveperiod (3)，\((m,q')=(D,d)\) 四异时成立，\(\sum_U(m,q'U)/U^2\lesssim(D,d)\)。固定真实非零 \(D\) 先合 \(d\sim S/Q\) 的 \((D,d)/d\lesssim1\)（双素亦同普通整数和），再合外 \(q\ll Q\)；总 \(\lesssim (G/F)GM_\nu J^2 Q/S^3\)。若 \(q=1,B'=1\)，额外 \(U=0\) 是单位阵 seed，水平 DC 因 \(m\ne0\) 零；即使看实际样本亦不在支上，因 \(y'Y\gtrsim A^{-.6624}/(d_0\sqrt L)\gg1/(L B_k)\)。去常项后的两真 Eisenstein 的 \(v_c^*=v_c B/(v_c,B)^2\)，用原真实 \(\sup_{v_c|L}(m,v_c)/\sqrt{v_c v_c^*}\le(D,B)/\sqrt B\)，\(B=Td\) 或 \(q\)，以及 \(\sum_{t\asymp S}(D,t)\lesssim S\)。下限 \(y_\circ\asymp1/(d_0\sqrt L)\)，出端 \(2\sqrt{d_0}L^{1/4}\) 与入端 \(N/\sqrt k\) 相配，最坏 \(B=1\) 留 \(\lesssim (G/F)G^2J^2/(NS^{3/4})\)。常函数入系数为零；共内素只在 (1) 原物理行上已付，不靠选择谱号去掉。

对每一个真四异层，完整三张添图在两半去 DC 后的尖点和加原图，**先各自合回整 \(y\)** 方合 \(\alpha\) 的全 \(k\)-Hecke，所得同一中央项精确替换
\[
 w_T(f)\sqrt k\,\lambda_f(k)\mathscr P_f(0)
 \quad\longmapsto\quad
 w_T(f)(1+w_r(f))(1+w_b(f))\sqrt k\,\lambda_f(k)\mathscr P_f(0).        \tag{8}
\]
没有说每个补图整体本来小；它的大 DC 在同图的密格真实样本内扣回。三个符号皆为同一 eigenbasis。高谱的四/四/二和真 \(k\)-源 (heckeorbit (6)) 至多多常数4；orbitlower 的真实 fixed-\(M,t\) 合源也合法：缺某外素时保留旧向量已强迫其号 +，保留外素的 \(w_\rho\) 只依固定的 \(M,t,f\)，绝不依自由内素或 \(j,k\)。所以已审的 42/64 整付和另外 22 的逐位 \(.634/.606/.566/.512/.423/.392\) 与三种真 \(D\) 窗全部仍在**这个新父**成立，仅余 \(w_r=w_b=w_T=+1\) 的反射偶、全正 Fricke 及所有漏位正旧向量；**不要求各枚内素的 primitive 符号都正**，也不称 \(A,k,D\) 与中央值已相消。

PQR 16 真角：原共享 \(f+\mu+h-s_0=-.0009767196\) 最大，新增最紧 \(q=1\) 的 (3),(7) 为 \(2f+\mu+2h-2\nu=-.0003507196\)，\(\mu=.6624(\sqrt{.634^2+.25}-.634)\)。全部估计只用原有限平方，可保 \(-.00030+o(1)\)。不与先前矩形或四左素父的谱位置交计。


---

## rawsixunmarkedorbitinnermatch

# 六素未扭中央父中两对内素的 Fricke 号分别匹配：同轴四状态、双端去水平常项与一个真实素模逆和

固定原大偶数 \(A\) 和同一任意外 \(\xi\)。从 rawsixunmarkedheckeorbit、orbitlower 和 orbitouterplus 的原六素充分正父开始；本稿另取球面正帽 \(a_*=.655,\ R_*=.642\log A\)。不更改真实 \(g=k\asymp G\)、\(\delta(k)\) 的 \(\tau((\delta,k))\) 或全实轴。记 \(s=pv,\ s'=p'v',\ t=rb,\ T=ss',L=tT,D=js'-j's,m=-AD,B_k=N^2/k,\ \mathcal N=(G/F)/(N^2S^3)\)，\(E_-=A^{.166050}\)。\(p,v\) 为两个原有色内角色，各在 \([E_-,O(S/E_-)]\)，\(s\asymp S,\ 0<|j|\asymp J\le H,(j,s)=1\)。所有源仍是有界共表 \(\beta_s f(j/J)\)，无外 \(r,b|j\) 孔；逐实模式的定阶光滑费回原可积包。以下 \(\lesssim\) 可损 \(A^{o(1)}\)。新父仅余 \(w_r=w_b=+1,\ w_p=w_{p'},\ w_v=w_{v'}\) 的真实中央谱，仍不令各内素号正，不估此同向中央首矩。

## 1. 逐真四异的整轴换址；共享在物理正范另付

选 \(d\mid t,\ q=t/d\)。每端给状态 \(e|s\)（四种 \(1,p,v,pv\)），另一端 \(e'|s'\)。在四异真实记录上设置 \(Q=qee',\ B=d(s/e)(s'/e'),\ BQ=L,\ (B,Q)=1\)。真 \(\sqrt B(QU,z_Q)\) 下行如 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4)。在未按高度截断的 \(\sum_{\alpha(k)}\tau((\alpha,k))\int_0^\infty d\log y\) 内，整数代表取
\[
 \eta=[Q\alpha]_k,\quad \tau=Qy,\quad z=z_Q+U(Q\alpha-\eta)/k,\quad
 D_0=kz+U\eta,\quad Z_a=z+U\eta[\bar k]_a .
\]
\(Q\perp k\)，故 \((\eta,k)=(\alpha,k)\)，模1合法，\(z_Q\equiv Z_a\bmod aU\) 对每个 \(a|Q\)（不需 \((a,U)=1\)）。写 \(W=X+iY,\ \zeta=\alpha/k+yW,\ x=z+U\eta/k+U\tau X,\ h=U\tau Y,\ \kappa=A\Re(1/(x+ih))/(tU)\)，径平台 \(b^2((x^2+h^2)/(B_k\tau Y))\) 与 \(Q\) 无关。对每 \(U>0,(z,U)=(U,d)=(D_0,q)=1\) 定真正单钟状态
\[
 F_{s,e}(j)={\bf1}_{(U,s/e)=(D_0,e)=1}
 e_{qeU}\!\left(\frac{-Aj}{d(s/e) Z_{qe}}\right)e(\kappa j/s).              \tag{1}
\]
未满足门就置零。给定四异，积 \(F_{s,e}(j)\overline{F_{s',e'}(j')}\) 的有限相恰 \(e_{QU}(m/(B z_Q))\)：两个原分子先分别消 \(e'\)、\(e\)，不需 \(e,e'\) 在 \(U\) 为单位。四状态因此都在同一 \((t,k,\eta,U,z,\tau,W)\) 的真实行上。共享时**直接**用 (1) 定义，不声称此时 \(B,Q\) 必互素。凡只要有号四异比较，可先对四指定角色独立着色再分左右两臂实现原四异的恒等期望，费用常数；绝不剪原正平方。

令符号变量 \(X_p,Y_v\in\{\pm1\}\)，实多项式按 \(X_p^2=Y_v^2=1\) 对应上述四个**状态系数**（非谓物理字符平方为1）：
\[
 h_s(X_p,Y_v)=(1+X_p/p)(1+Y_v/v),\quad
 H_0=h_s,\quad H_p=X_p h_s,\qquad
 \omega_s=(1-p^{-2})(1-v^{-2}).                                          \tag{2}
\]
记 \(H_0[\beta],H_p[\beta],F^0[\beta]\) 为相应的 \(\sum_{s,j}\beta_s f(j/J)\) 钟，\(F^0\) 只用状态1。所有估计允许左右两张不同但各自共同有界的表。先用 orbitouterplus 在本球上给真实原 \(\gamma_s\) 的充分估计；以下取 \(\beta_s=\gamma_s/\omega_s\)，仍是真共同有界表。

## 2. 每个共享素的两向真单钟；上、下整数不能换错

在固定真实行令 \(E=\!E_-\)。若固定 \(p\)，领先状态 \(F_{pv,p}\) 的整 \(j\)-Poisson 是 \(v n=X_*+(qpU)i\) 且 \(X_*=[-A/(dZ_{qp})]_{qpU}\) 在 \(p\) 为单位；同一 \(i\) 窗中心依 \(\kappa/p\) 而不依 \(v\)，长度 \(O((S/p)/J)\) 加迅降尾。每一非零整载体只软多个 \(v\)。再去 \(p|j\)、\(v|j\) 可以逐个实际非零倍数计至多 \(O((S/p)J/p+J)\)；不用假这些孔的短 Poisson 零不存在。故给定 \(p\)，整 \(v\) 的一范 \(\lesssim(S/p)(1+J/E)\)。

反向定 \(v\) 而 \(p\) 变：\(p|U\) 仅软多个，原 \(J\) 付。余 \(p\) 要求 \((p,U D_0)=1,D_0\ne0\)。记 \(C=qU,\ h_*=[(d v Z_q)^{-1}]_C\)（模1取0），\(M=dvD_0,\ E_* = A(k-Mh_*)/C\in\mathbb Z\)。因 \(kZ_q\equiv D_0(C)\)，且 \(v\perp A k C\)，有 \((E_*,v)=1\)。两真互反（允许 \(M<0\)，用有号模）给
\[
 e_{qpU}\!\left(\frac{-Aj}{dvZ_{qp}}\right)
 =e_C(-A h_*j/p)e_p(-Ak j/(CM))
 =e_M(E_*j/p)\ e(-Ak j/(C M p)).                                      \tag{3}
\]
于是同一固定实移的 \(p n=E_*+Mi\ne0\)，再以真除数读 \(p\)。\((j,pv)\) 两孔实际短倍数同前，定 \(v\) 的一范 \(\lesssim(S/v)(1+J/E)\)。无局部单位或 \(D_0=0\) 的状态原为零。故 \(H_p\) 的主状态 \(F_p\) 在给定 \(\rho=p\) 或 \(v\) 的一范均 \(\lesssim (S/\rho)(1+J/E)\)；它另三状态各有系数 \(\le1/E\)，完整平凡 \(O((S/\rho)J)\) 足够。按 \(\sum_{\rho\sim P}\rho^{-2}\ll1/P\) 得全共享（含同 \(s\)、\(m=0\)）合
\[
 \mathcal E_{H_p,\rm shared}\lesssim (G/F)G M_\nu\,E^{-1}(1+J/E)^2 .     \tag{4}
\]
这里每个实际 \(k,\eta,\tau,W\) 的 \((U,z)=1\) 同一斜椭圆仅 \(O(1+B_k)\) 个点；行不依四状态。非空 \(\log\tau\) 长软：若 \(D_0\ne0\) 用非零整数及径帽，若 \(D_0=0\) 则 \(U|k\)，支离开0给 \(\tau\asymp B_kY/(U^2|W|^2)\)。球支与所有参数皆多项式，\(\sum_\eta\tau((\eta,k))\lesssim k\)。这是唯一整 \(G\) 份额。每 \(d\) 的 \(H_p\) 整张（\(U>0\)）是可以新添的非负平方。

## 3. 原四异整物理表中无条件的 \(H_0\) 替换；只有模1真零需完备

记 \(\Delta=H_0[\beta]-F^0[\omega\beta]\)。两个单素状态分别有 \(1/p,1/v\)，用 §2 的固定活素方向合给 \(\lesssim (S/E)(1+J/E)=:D_*\)；\(F_{s,s}/s\) 以及 \((1-\omega_s)F_{s,1}\) 平凡也至多 \(O(D_*)\)。故每行 \(|\Delta|\lesssim D_*\)，不需 \(U\) 单位。非零载体的 \(F^0\) 一范 \(\lesssim S\) 是 sphericalswap (3) 的 \(s n=X_*+qU i\ne0\)（消一内孔后保非零载体，合仍 \(\lesssim S\)）。当 \(q>1\) 或 \(U\nmid A\) 时 \(X_*=[-A/(dZ_q)]_{qU}\not\equiv0\)，没有字面零。余 \(q=1,\ U|A\) 将 \(F^0\) 按 \(h'|s,j\) 分 Mobius、对 \(j/h'\) 作完整 Poisson；只有零频 \(F^0_{\rm z}\) 可能大。其它与 \(\Delta\) 的所有交、包括 \(\Delta\overline\Delta\)，在前述真共同椭圆以 \(\lesssim(G/F)GM_\nu[(D_*/S)+(D_*/S)^2]\) 付。独立颜色可在开完四异后施，不需对 \(H_0\) 的共享常方向给点界。

对例外 \(q=1,U|A\)，每内素与 \(U\) 互素。令 \(Z_*=\sqrt{B_k\tau Y},\ w=U\tau Y/Z_*,\ \xi=x/Z_*\)；支上 \(\xi^2+w^2\) 在固定正区间。零 Poisson 项是各真 \(s,h'|s\) 的 \((J/h')\widehat f(-J\kappa/s)\)，与单位 \(Z\) 无关；可含外置共同平滑 Fourier 模。薄 \(w\) 时 \(|\xi|\asymp1\)，其及每固定阶 \(\xi\) 导数均 \(\ll_M SJ(1+\Lambda/w)^{-M}\)，其中 \(\Lambda=AkJ/(S^2N^2)\)；厚 \(w\) 导数 \(O(SJ)\)。故与另一臂单个 \(e(\kappa j/s)\) 和径帽相乘，在 \(\xi\) 的无穷范及一次总变差 \(O(SJ)\)，不领第二次 \(Z_*\) 或 \(\Lambda/w\)。这里 \(F^0_{\rm z}\) 可含任意给定的左颜色与 \(\omega_s\)。

固定右端 \(s,j\)，在 \((z,U)=1\) 上的第 \(e|s\) 有限值是
\({\bf1}_{(D_0,e)=1}e_e(-Ak j/[d(s/e)U D_0])\)。在完整 \(z(e)\) 上的均值精确 \(\mu(e)/e\)，因 \((j,s)=1\) 且 \(e\perp Ak U d\)。故 \(\Delta\) 的有限平均为 \(\sum_{e|s}\mu(e)/e^2-\omega_s=0\)。以 Mobius 保 \((z,U)=1\) 后，每个 \(z\) 进程步 \(l|U\) 都是 \(e\) 单位；对各 \(e>1\) 的去均值项，任何整区间和 \(\lesssim\sqrt e\)，由完整非零 Fourier、各素位有一个单位倒数系数的 [Weil 界 (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291) 与区间 Fourier 对数一范。因已**逐 \(e\)** 减自己的 \(\mu(e)/e\)，不能将逐行有号交误作相干常项。乘 (2) 的 \(1/e\)、上段变差及所有右原 \(s,j\)，每真 \(k,t,U,\eta,\tau,W\) 的完整 \(z\) 交至多 \(\lesssim S^2J^2/\sqrt E\)。只有软多个 \(U|A\)，无需 \(Z_*\)，归一 \(\lesssim (G/F)G^2 M_\nu J^2/(N^2\sqrt E)\)。于是即使在 \(q=1\) 完整原基钟的 DC 本身巨大，仍有**在整个四异、有号、未截父上**的比较
\[
 |\mathcal E_{H_0,d}^{(4)}[\beta]-\mathcal E_{0,d}^{(4)}[\omega\beta]|
 \lesssim (G/F) M_\nu\{G D_*/S+G(D_*/S)^2+ G^2J^2/(N^2\sqrt E)\}.      \tag{5}
\]
两臂加权不同用两次 \(F^0\Delta\)；\(\omega\) 不用换成1。未借旧密格在此父重新分 \(s\)。

## 4. 两个真实半轴分别延长其水平常项，既不相减散射常幂，也不把谱号当物理符号

只对四异 \(m=-AD\ne0,(m,T)=1\)。任一区别的 \(e,e'\) 在原 \(\alpha/k\) 处按真正 \(d_0=k/(\alpha,k)\) 及 \(y_\circ=1/(d_0\sqrt L)\) 作 \(W_L\) 折半（共轭中心由 \(LA_1 A_2\equiv-1(d_0)\)），两半有效 \(Q=qee'\) 与 \(B=d(s/e)(s'/e')\) 对换。每半先去完整水平平均，再展开真非零谱；其水平平均**各自**扩成整轴，参考 sourcei56signeddc (1496′),(1497′)，这里 seed 是 \(B_k=N^2/k\)，中心可以非本原。真 \(\sum_{U>0,(U,B)=1}\) 代入 additiveperiod (3) 的 \(y\) 变量：在整轴上有
\[
 \frac{B_k}{Q}\,\mathcal K\!\left(\frac{m}{L B_k}\right)
    \sum_{U>0,(U,B)=1}\frac{c_{QU}(m)}{U^2}\ M_\nu ,
 \qquad
 \mathcal K(\theta)=\pi\int_0^\infty b^2(1/Y')e^{-2\pi|\theta|Y'}\,\frac{dY'}{Y'^2}.   \tag{6}
\]
确由 \(v=U^2 QyY/B_k,\ z_1=U x_*/B_k\) 后在 \(-1/(z_1+iv)\) 上的一维 Fourier；\(c_{QU}(m\bar B)=c_{QU}(m)\) 因真单位，仅在完整平均后使用。绝对收敛因 \(m\ne0\)。补 \(0<y<y_\circ\)：固定 \(y,W\)，实际 \(U\lesssim\sqrt{B_k/(QyY)}\)、实长 \(O(\sqrt{B_k Q yY})\) 与 \(\sum_{U\ll T_0}(m,U)/U\lesssim1+\log^+T_0\)，故每对补项 \(\lesssim \sqrt{B_k/Q}\,(D,q)/( \sqrt{d_0} L^{1/4})\int\sqrt Y\,d\nu\)。后者软，不是 \(M_\nu\)；用 \(\sum_\alpha\tau((\alpha,k))/\sqrt{d_0}\lesssim\sqrt k\)、固定非零 \(D\) 后 \(\sum_{t=rb}(D,q)\lesssim S\)（先 \(q\) 后 \(t/q\)，保真分解数）得归一两半各 \(\lesssim(G/F)GJ^2/(NS^{3/4})\)，另一半 \(d\) 同理。原 \(U=0\) 若 \(B=1\) 是单位阵自身，前节物理父规定只 \(U>0\)，现在补该 seed：每真四异记录、每中心全轴绝对 \(\ll M_\nu\)（\(b^2(1/(L B_k yY))\) 的 \(\log y\) 长常数），故合 \(\lesssim(G/F)G^2M_\nu J^2/N^2\)。其水平均值因 \(m\ne0\) 真零；不以此忽略几何 seed。

式 (6) 的关键是同一组的 \(U\) 库可还成 \((U,dT)=1\)：非活内素在 \(B\) 本有此门；活内素 \(\rho|ee'\) 若 \(\rho|U\)，则 \(\rho^2|QU,\ \rho\nmid m\)，Ramanujan 严格零。于是
\(c_{QU}(m)=\mu(ee')c_{qU}(m)\)，即便 \((q,U)>1\)。在 \(U\) 的全和内，所有共同实、算术权和 \(\mathcal K\) **不随 \(e,e'\) 改变**，只余每臂 \(\mu(e)/e\)。因此整轴第一端对 \(H_p\) 的取值 \(H_p(-1/p,-1/v)=0\)；此处指先把 \(X_ph_s\) 约成多重线性多项式 \((X_p+1/p)(1+Y_v/v)\) 再代值。第二端的翻转系数多项式是 \(X_pY_v H_p=Y_v h_s\)（布尔约化），在同一两负倒数也真零。\(H_0\) 第一端是 \(\omega_s\)、第二端 \(X_pY_v h_s=(X_p+1/p)(Y_v+1/v)\) 亦严格零。比之 \(\omega_s F^0\) 第一端逐组正好相同；其第二端尚有 \(\omega_s/s\) 每臂，不能漏掉：\(Q'=dss'\)、\((m,T)=1\)、\(\sum_U(m,Q'U)/U^2\lesssim (D,d)\)，合 \((D,d)/d\) 的非零除数预算给归一 \(\lesssim (G/F)GM_\nu J^2/S^2\)（最坏 \(d=1\)）。这是 (5) 能用于同一中央 cusp 主项、而不仅是两个大 DC 偶然接近的原因。

两半的全部非零 Eisenstein 如 orbitouterplus §5 对真 \(B\) 及互补各一次，\(\sup_{v_c|L}(m,v_c)/\sqrt{v_c v_c^*}\le (D,d)/\sqrt B,\ v_c^*=v_c B/(v_c,B)^2\)；上式模数互换则换 \(d\) 为 \(q\)。在 \(y_\circ\) 处出端 \(2\sqrt{d_0}L^{1/4}\) 与入端 \(N/\sqrt k\) 匹配，固定 \(D\) 的同一个外除数和还一次，即使 \(B=1\) 也总 \(\lesssim(G/F)G^2J^2/(N S^{3/4})\)。常函数入投影为零。(6) 没有试图逐项整轴积分连续谱的出去常幂。

## 5. 如何从原敌对输入获得同父四号；不可反向断言每谱项小

先以原 \(\gamma_s\) 在 orbitouterplus 的**真实稀图正父**重复其 (1)–(8)，只换同一正球 \(a_*,R_*\)（其几何无小球损）。继续得到已校准的四异中央谱 \(\sum_{d|t}\mathcal C_{0,d}[\gamma]\) 加小误差作原平方的充分上界；\(\mathcal C\) 指完整尖点、有号、包含真实各模式与全部 \(k\) 的量，不指任取新谱子图。取 \(\gamma=\omega\beta\)。前节与 (5) 表明 \(\mathcal C_{0,d}[\omega\beta]-\mathcal C_{H_0,d}[\beta]\) 小，是已展开**真实有号全表的差**；证此步才用全几何，未在上轮删密页的原正表上强换钟。现在按每 \(d\) 添完整非负的 \(\mathcal E_{H_p,d}[\beta]\)；由 (4)、(6) 和两半补项，此非负量等于 \(\mathcal C_{H_p,d}[\beta]\) 加受控误差。四个 \(d\) 与每个实体输入的有号式没有另选几何行或谱号。整轴后合 \(\alpha\) 得 heckeorbit (3) 的同一 \(\sqrt k\lambda_f(k)\mathscr P_f(0)\)，\(k\) 和两指标从未移动。真实新乘数总为
\[
  w_T(1+w_r)(1+w_b)\,[1+w_p w_{p'}]\;
  h_s(w_p,w_v)\,h_{s'}(w_{p'},w_{v'}).                                  \tag{7}
\]
\(\beta_s=\gamma_s/\omega_s\) 未吸谱号。因为整轴本来迫反射偶、全 \(w_L=+\)、各漏素旧向量正，(7) 才进一步迫 \(w_r=w_b=+,\ w_p=w_{p'},\ w_v=w_{v'}\)。内部四种匹配模式 \((+,+),(+,-),(-,+),(-,-)\) 均仍可能；不是只留下所有局部正号。未曾假原常方向本身小，也不将其移到前置四左素父。

所有高实原三支先定 \(t,s,s'\) 可用有界 (7) 与 heckeorbit (6),(7) 的真正有号源及 4,4,2。exact \(M|L\) 的 orbitlower (1)–(5) 合跨漏素：已保留的素、它们的符号都只见固定 \(M,f\)；所有漏掉的素在本旧向量符号为 \(+\)，故 (7) 的等号筛在此组只见 \(f,M\)，漏内素的 \(1+1/p\)、\(1+1/v\) 及真 \(1/\omega_s\) 是带入各自原有界源的实系数。故仍是 42/64 个完整起源（含互补）。另外 22 位置按不漏、单漏外、单漏内、双漏外、内外各漏一、双漏内，在此**较廉价球**上剩余实 \(|\tau_f|<.655,.626,.585,.528,.436,.405\) 或互补；三个双漏短 \(|D|\) 旧窗也因互补税较小照旧。这里不声称这些真匹配可另与 .634 原父的短窗取交，更不是早期六素矩形的 63/64。

16 联合 PQR 角 \(J=H,\ G=F\)，\(\mu=\log_A M_\nu\le .642(\sqrt{.655^2+.25}-.655)+o(1)=.108517089+o(1)\)，互补税最高 .005822421。式 (4) 最高 \(-.00181491\)；(5) 三个价分别 \(-.00590291,-.16786491,-.08974391\)；新增 \(U=0\)、补下端、全连续分别 \(-.00671891,-.1376365,-.0900945\)，未截互补 \(q'=dT\) 的水平尾 \(-.17074891\)。原高实为 \(.418924-.655\cdot.642=-.001586\)；表内余五种各自实 cutoff 后至少 .00114，42 种最紧互补 \(-.008178+.005823<-.00235\)。故同父原平方的总误差可守 \(O((G/F)A^{-.0010+o(1)})\)。仍余这些真实内外符号相容、同一 \(A,k,D,\lambda_f(k)\) 与未扭中央值的低谱首矩。


---

## rawsixunmarkedcentralheckefibers

# 固定大指标移到六素整轴：原相容号中央首矩的有号升举、两个精确接触和大商余项

用 rawsixunmarkedorbitinnermatch 20:07:46.531934Z (7) 中**已在全体参考项还原后的整个**尖点首矩，不对某个已筛实谱或 exact 新层逐项反演。原 \(A,t=rb,s=pv,s'=p'v',T=ss',L=tT,D=js'-j's,k\sim G\le F,\mathcal N=(G/F)/(N^2 S^3)\) 及共同两张内表原样；六小素全异，\(D\ne0,(D,T)=1,\ (Ak,L)=1\)，保真正两 \(j\) 孔。径核还是 \(.655,.642\log A\) 的全 \(\nu\)，质量 \(M_\nu\lesssim A^{.108517089}\)。对 (7) 的有限个单项，保各自的实际有界系数和 \(W_B\)（\(B\mid L,\ Q=L/B\)）；不再加符号筛，不假设原短 \(b_k\) 有抵消。以下估计容 \(A^{o(1)}\)。

**结果。** 原固定 \(A\)、完整相容号的这个有号首矩，被等式化为下述大除数轨道上的非接触、低重升举几何及其各自的水平参照，误差在原平方尺度 \(\ll (G/F) A^{-.0015+o(1)}\)。特别原固定 \(A\) 的 Hecke 模 \(a\) 上所有 \(d\le a(\beta h)^2 A^{-.4980}\) 的**整折半中央样本（含参照）**已付；在余下 \(d\) 的几何还可付 \(d\le a(\beta h\gamma)^2 A^{-.4980}\) 的全部真实行。\(d=a,\beta=h=\gamma=1\) 的普通行仍开。不从中推某个低 \(f\) 或第64个 exact 起源小。

## 1. 一次好 Hecke 把原固定 \(A\) 移至有号出端

写 \(\beta\mid(A,|D|),\ H=-D/\beta,\ h\mid(k,A/\beta),\ a=Ak/(\beta h^2),\ {\cal B}=N^2/(Ak\beta)\)。原 \(m=-AD\)，原种子尺度 \(B_k=N^2/k\)。包括真正旧向量，因 \((A,L)=1\)，有 \(\rho_f(-AD)=\sum_{\beta\mid(A,D)}\mu(\beta)\lambda_f(A/\beta)\rho_f(H)\)，再用 \(\lambda_f(A/\beta)\lambda_f(k)=\sum_{h\mid(k,A/\beta)}\lambda_f(a)\)；不以 \(\rho_f(1)\) 作除数。由真 \(\rho_f(m)\sqrt{L B_k}\) 的 unfolding，\(H/(L\mathcal B)=m/(LB_k)\)，故换到新 \(\mathsf P_{H,L,\mathcal B}\) 恰补 \(\sqrt{A\beta}\)，包括实际的球乘子及 \(K_{i\tau}\) 形状。若原 seed 还有共实模式，就在原 unfolding 的同一个实参数上保持它；用下文 \(j\)-独立的基本径帽 \(b^2\) 作表示。将好位算子 \(T_a\) 在**整轴**施到周期端后，各 \(d\mid a\) 取全 \(b\bmod d\)，高度伸缩只因 \(dy/y\) 全轴才消失。下式的前因不是 \(A^{1/2}\) 或 \(k^{1/2}\)：
\[
      \sqrt{k}\sqrt{A\beta}/\sqrt a=\beta h .
                                                                    \tag{1}
\]
所以每张 \(W_B\) 首矩精确等于原 \(\mathcal N\) 与真实两源、\(b_k\)、\(\sum_{\beta,h,d}\mu(\beta)\beta h\) 之积，乘 \(F=(\nu*\mathsf P_{H,L,\mathcal B})\circ W_B\) 的尖点投影在各 \(b/d+iy\) 的有号整轴。\(a\) 与 \(L\) 互素，但无需与 \(H\) 互素；发生 \(d\sim A k\) 是固定同一个 \(A\)，不是引入任意长整数的平均。

对各 \(d\)，先以 **F 本体**（非其尖点投影）在全轴全 \(b(d)\) 有限求和。它和原球卷积在商上紧支，每条有理测地线积分收敛。随后分别按 \(b/d=b_0/l\) 真约分、下限 \(1/(l\sqrt L)\) 折半，扣各半自己的水平 DC 和全非零 Eisenstein，回尖点投影；反折 \(B\leftrightarrow Q\) 且 \(b_0(l)^*\mapsto-\overline{L b_0}(l)\) 是单位置换。这样升举的几何不夹杂依 \(b\) 变动的半高门。若先截各 \(b\) 再宣称全升举消去则不成立。

## 2. 原几何的完整升举，复合重素的真相

定 \(W=X+iY\)。引用 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4) 与本支 sphericalswap (2) 的同样下行规范。\(\sqrt B(QU,z)\) 中 \(U>0,(U,B)=(z,QU)=1\)。若 \(B=1\)，另有单位下行 \(U=0\)。把真实整数 \(n=dz+QUb\) 引入。给定 \(U,n\)，一切实量只见
\[
 x=n/d+QUyX,\quad w=QUyY,\quad
 b^2\!\left(\frac{x^2+w^2}{\mathcal B Q yY}\right)
 e\!\left(-\frac{H}{L U}\Re\frac1{x+iw}\right),                       \tag{2}
\]
有限量是 \(e_{QU}(H\overline{Bz})\)。\(b\) 遍全 \(d\) 后，每个 \(z\bmod QU\) 满足 \(d z=n\bmod QU\) 恰一次（给定一代表 \(0\le b<d\) 后相应 \(z\in\mathbb Z\) 唯一）。令 \(\gamma=(d,QU)=(d,U),\ U=\gamma V,\ d=\gamma d_1\)；只在 \(n=\gamma n_1,\ (n_1,QV)=1\) 有真像，\(z=n_1\bar d_1(QV)\)。分 \(\gamma=\gamma_a\gamma_0\)，\(\gamma_a\) 含 \(\gamma\) 中支于 \(QV\) 的全部素幂。取倒数置换，再将与 \(QV\gamma_a\) 互素的 \(\gamma_0\) CRT 分开，得到确切升举和
\[
 {\bf1}_{\gamma_a\mid H}\,\gamma_a\,c_{\gamma_0}(H)\,
 e_{QV}\!\left(\frac{(H/\gamma_a)d_1}{B\gamma_0n_1}\right),
 \qquad |\cdot|\le(\gamma,H).                                           \tag{3}
\]
确因 \(\gamma_a\) 的每个进程升举皆单位，线性全和只有 \(\gamma_a\mid H\) 才活；\(\gamma_0\) 的整个单位圈给真 Ramanujan。未要求 \(d_1,\gamma\) 互素，\(Q=V=1\) 亦合法。这是整有号样本归并，不是把同 \(b\) 的两个平方假定独立。

## 3. 两个接触都不是一般频率

\(U=0\) 只在 \(B=1\)：完整 \(b(d)\) 的有限相恰为 \(d{\bf1}_{d\mid H}\)。相伴的整 \(y\) 实积分绝对 \(\ll M_\nu\)，径帽在固定正区间，\(d\log y\) 长度常数。反端 \(n=0,U>0\) 要将 \(b/d=b_0/l\) 约分；\((z,QU)=1\) 迫 \(QU=l,\ z=-b_0\)，故 \(Q=1\)（\(l\perp L\)）。固定 \(l\mid d\)，倒数相给 \(c_l(H)\)，包括 \(l=1\)。反端 \(W_L\) 把这个接触变成定 \(l\) 的单位 seed、在倒数中心 \(b'_0/l\)；\(W\mapsto-1/W\) 保 \(\nu\)，\(y\mapsto1/(Ll^2y)\) 保全轴。故所有 \(l\) 的残留实积分相同，实际上 \(\sum_{l|d}c_l(H)=d{\bf1}_{d\mid H}\)；不可把内部 \(\varphi(l)\) 全作绝对。这两次接触是 full sample，不给水平 DC 再加一份。

用于合源的真实占位是
\[
 \#\{(s,j,s',j'):\ q\mid D,\ D\ne0\}\ \lesssim\ S^2J^2/q
       \qquad(q\lesssim SJ);                                           \tag{4}
\]
更大 \(q\) 时为空（隐含原支常数）。确因固定第一真本原 \((s,j)\)，后一向量在指数 \(q\) 的行列式格中，非零方框内的本原点 \(\ll 1+SJ/q\)：伸缩成定形椭圆后，同一方向的整本原向量至多两枚，互异相邻方向三角形的总面积有限、每个非零叉积至少 \(q\)。各半素分解和正负角色仅软重。式 (4) 只拿来上包原几何绝对票，不丢未估中的两张有界真表。应用 \(q=\beta d\)，固定 \(k,\beta,h,d\) 的 \(\beta d1_{\beta d\mid D}\) 在两源的总质量至多 \(S^2J^2\)。对 \(h\mid A/\beta,\ h\mid k\) 的非空 \(k\sim G\) 只有 \(O(G/h)\)，故两个接触归一各 \(\lesssim(G/F) M_\nu GJ^2/N^2\)。

## 4. 任意球中同一原椭圆的面积、整中央还原和新已付区

对 \(n_1\ne0\) 令 \((V,n_1)\) 作真实本原点。给定 \(d,\gamma,Q,y,W\)，(2) 支的中心椭圆面积 \(O(d\mathcal B/\gamma^2)\)，与 \(W,y,Q,L\) 都无关（两线性坐标 \(n_1/d_1+Q\gamma V y X,\ Q\gamma V yY\) 的面积 Jacobian 即 \(Q\gamma yY/d_1\)）。故至多 \(O(1+d\mathcal B/\gamma^2)\) 个。\(n_1,U\) 都非零时支上 \(Y'/[d^2Q\mathcal B]\ll y\ll \mathcal B/(QY)\)，\(Y'=\Im(-1/W)\)；球紧支故有效 \(\log y\) 仅 \(O(\log A)\)。图可有倾斜而不以 \(Y^{-1}\) 损球矩。结合 (3) 的系数实际以 (4) 还：
\[
 \sum_{s,j,s',j'}{\bf1}_{\beta\mid D}(\gamma,D/\beta)\lesssim S^2J^2/\beta.
                                                                            \tag{5}
\]
这是定真 \(k,\beta,h,d,\gamma\mid d\)（故可依 \(A,k\)，而不依已开的两内钟）；分 \(u|(\gamma,H)\) 的非零 \(\beta u|D\) 才用 (4)。不对 \(Q\) 变动的旧级假独立。第一项 \(1\) 总仍以 \((G/F)M_\nu G J^2/N^2\) 付。面积项在 \(d/[a(\beta h\gamma)^2]\le A^{-\sigma}\) 上，用
\[
 \mathcal N\cdot h\beta(d\mathcal B/\gamma^2)\cdot
 S\frac{S^2J^2}{\beta}\cdot\frac{G}{h}
 =\frac GF\,GJ^2\,\frac{d}{a(\beta h\gamma)^2}                           \tag{6}
\]
作逐尺度上包，最后积分 \(M_\nu\)。严言先定 \(\beta|A,h|A/\beta\)，求 \(k\) 的 \(G/h\) 个非空项；每 \(k\) 的 \(d|a,\gamma|d\) 只软多，并在求和前取门内最大 \(d/a\gamma^2\)。未将 \((d,U)\) 设为随机。剩下的非接触物理算子依 (2),(3) **保实际相**。

对于**整** \(d\) 的两半 DC：在 \(y\) 上先作真水平平均，则每一真 \(U>0\) 有 \(c_{QU}(H)\) 和 Jacobian \(1/(QU)\)。按 additiveperiod (3) 的 \(v=U^2 QyY/\mathcal B,\ z_1=Ux/\mathcal B\) 座标，绝对实积分有界，故单中心的任一半 \(\lesssim M_\nu\,\mathcal B (H,Q)/Q\lesssim M_\nu\mathcal B\)，因 \(\sum_{U}(H,U)/U^2\lesssim1\)。另一半互换 \(Q,B\)，\(U=0\) 的水平均值为零（\(H\ne0\)）。乘实际 \(d\) 个中心后，对 \(d/[a(\beta h)^2]\le A^{-\sigma}\) 同 (6) 付整 DC。**未对所留大 \(d\) 的 DC 按 \((U,d)\) 任意拆作已付**；几何小行一经扣除，大 \(d\) 的两原半高 DC 仍整份留在余项里。

两个非零 Eisenstein 可对所有 \(d|a\) 还清：定 \(l|d\) 后先合所有 \(b_0(l)^*\)，两个端的 \(n\ne0\) 都给 \(c_l(n)\)，不是 \(\varphi(l)\)。相应真实尖点分母 \(v_c|L,\ v_c^*=v_c B/(v_c,B)^2\)；重新展开种子后入端 \(\lesssim \sqrt{\mathcal B}(H,v_c)/\sqrt{v_c}\)，出端各 \(n\) 的真非零 \(K\)-波系数 \(\lesssim(n,v_c^*)/\sqrt{Lv_c^*}\)，留实谱软包。\(l\perp v_c^*\)，故非零 \(n\) 同时的两 gcd 在长度 \(X\) 的整带平均 \(\sum_{0<n\le X}(l,n)(v_c^*,n)\lesssim X\)，按乘积除数从非零倍数计，无 \(+l\)。用原半高 \(1/(l\sqrt L)\) 的实际输出 \(y^{-1/2}\) 积分，两个端分别各 \(\lesssim \sqrt{d\mathcal B} L^{-1/4}(H,t)\)（软增来自 \(l|d\)、\(v_c|L\)）。这里 \((H,T)=1\)，\((H,v_c)/\sqrt{v_c v_c^*}\le(H,t)\)；反端用它自己的 \(v_c^*\)。当前球 \(H_\nu\) 实线仅软/迅降，无须付 \(M_\nu\)；保守多付它亦过。\(\beta h\sqrt{d\mathcal B}\le N\)，对固定非零 \(D,\beta\) 真 \(\sum_{t=rb\sim S}(H,t)\lesssim S\)。所有列给 \(\lesssim (G/F)GJ^2/(N S^{3/4})\)。常函数入端系数因 \(H\ne0\) 严格零。

取 \(\sigma=.4980\)。16 个原 PQR 真角 \(G=F,J=H_{\rm clocks}\) 上 \(f+2h_{\rm clk}+\log_A M_\nu=.496335089\) 为最高，(6) 最坏 \(-.00166491\)；(3) 的单点、两接触为 \(-.05426091\)，全部非零连续 \(-.1376365\)。可为这条重新展开的首矩留净 \(-.0015\)，原 innermatch 转来的一次平方误差仍独立为 \(-.0010\)。各范围分母都是真正从指定 \(A\) 的 \(T_{A/\beta}\) 转出，不能把这条筛当成对某个原新形式或旧 \(k,\ell\) 目录的界。一般 \(d=a,(\beta,h,\gamma)=1\) 的非零本原平面仍有 \(\asymp N^2\) 的容许面积；真正余量是带 (2),(3) 的有号和减两半各自的真实水平参照，未去其符号。


---

## rawsixunmarkedcentralheckediscrepancy

# 原相容号六素中央首矩的逐下行有号差：完整负均值、精确非零 Poisson 波与稠密整页

前置 rawsixunmarkedcentralheckefibers 20:16:59.324239Z (1)–(6)，原 innermatch (7) 的完整有号首矩、同 \(\nu\)、同一指定 \(A\)，不选任何新谱号。记 \(B Q=L,\ L=tss'\) 与其所有真实门、\(H=-D/\beta,\ h\mid(k,A/\beta),\ a=Ak/(\beta h^2),d\mid a,\ \mathcal B=N^2/(Ak\beta)\)，\(\gamma=(d,U), V=U/\gamma,\ d_1=d/\gamma,\ \gamma=\gamma_a\gamma_0\) 如前稿。下文 \(U>0\)。所示门均是从**有号完整几何及其自己确切的负均值**扣除，既不在旧截谱中加投影，也不把别的父的正支移来相减。

## 1. 两半的实际水平参照都可整轴化，且只留一个真实方向

对每个 \(W_B\) 单项、每个 \(d\)，按 \(b/d=b_0/l\) 逐真最简分母在 \(1/(l\sqrt L)\) 折半；允许交换 \(B,Q\)，因整 \(b_0(l)^*\) 的样本在真 \(W_L\) 可逆置换并交换两端。这只对本 \(l\) 的**整个样本**说，不称逐几何行可逆换选。预先按原六标的位置取 \(Q\) 含至多三枚、互补 \(B\) 含至少三枚原小素；三对三任固定一向，因此不随 \(D\) 或某根频重新选。两个半轴的水平 DC 各补其 \(0<y<1/(l\sqrt L)\)：据真每 \(U\) 的 \(c_{QU}(H)/(QU)\)、实宽 \(O(\sqrt{\mathcal B Q yY})\) 及 \(\sum_{U\ll Z}(H,U)/U\lesssim 1+\log^+Z\)，单中心下段至多 \(\lesssim\sqrt{\mathcal B/Q}(H,Q)/(\sqrt l\,L^{1/4})\int\sqrt Y d\nu\)，允许可积的下端对数。互补亦然。所有 \(l\mid d\) 真分子合 \(\sum\varphi(l)/\sqrt l\lesssim\sqrt d\)。用 \(\int\sqrt Yd\nu\lesssim1,\ (H,T)=1,\ \beta h\sqrt{d\mathcal B}\le N,\ \sum_{t\sim S}(H,t)\lesssim S\) 得原平方 \((G/F)GJ^2/(N S^{3/4})\)。前稿两个非零连续已有同价，常函数仍为零。

整轴 \(Q'=B\) 的完整水平 DC 至多每中心 \(M_\nu\mathcal B(H,B)/B\)；\(B\ge E_-^3,\ (H,B)\le(H,t)\)。归一合 \(d\) 个中心，以 \(\beta h d\mathcal B\le N^2/(\beta h)\) 得 \(\lesssim(G/F)G M_\nu J^2/E_-^3\)。固定 \(D\) 后才合其外 \(t\) 的真 gcd，不能把它点态软化。因 \(f+2h_{\rm clk}+\mu-3(.166050)\le-.00181491\)，余首矩现为**一个**真 \(Q\) 方向的 full sample 减它自己的 full DC，而非两个悬空参考。剩余单位下行 \(U=0\) 整样本在前稿 §3 已付，\(H\ne0\) 使该下行的水平平均严格零。

## 2. 先取真实均值；非零输出的两个参数都归回同一原记录

定 \(U,\gamma,V,Q,y,W=X+iY\)，有限源暂不取绝对。置
\[
 T_*=\frac{d\mathcal B}{\gamma^2},\quad
 \varepsilon=\frac{d\mathcal B}{Q U^2}=\frac{T_*}{Q V^2},\quad
 w=U\sqrt{QyY/\mathcal B},\quad
 \sigma=\frac{H}{L\mathcal B}=\frac{-ADk}{LN^2},\quad K_w=1+|\sigma|/w .
                                                                         \tag{1}
\]
真几何 \(w\ll1,\ |\sigma|\lesssim1\)。\(n=dz+QU b=\gamma n_1\)。记 \(C_\gamma={\bf1}_{\gamma_a\mid H}\gamma_a c_{\gamma_0}(H)\)；若为零则整行与 DC 都零，以下仅活行 \(H_1=H/\gamma_a,\ M=QV,\ A_1=H_1d_1\overline{B\gamma_0}(M)\)。前稿 (3) 是完整有限序列 \(1_{(n_1,M)=1}C_\gamma e_M(A_1/n_1)\)。其零频完全匹配：
\[
 C_\gamma c_{QV}(H_1)=c_{QU}(H),\qquad
 \frac{d_1}{QV}C_\gamma c_{QV}(H_1)=\frac{d}{QU}c_{QU}(H).              \tag{2}
\]
于每个素幂，\(\gamma_a\) 的支已在 \(QV\)，所以全圈过幂先迫 \(\gamma_a|H\) 再给 \(\gamma_a c_{QV}(H/\gamma_a)\)；独立 \(\gamma_0\) 再给 Ramanujan。模1保其单值。这就把整个有号负均值逐 \(U\) 与真 sample 对齐，而非随意截取一个为正的 DC。

定义 \(\Phi_\nu(x)=\int e(xX/Y)d\nu(W)\)，\(\Psi_{\sigma,w}(z)=b^2(z^2+w^2)e(-\sigma z/[w(z^2+w^2)])\)，\(\widehat\Psi(\lambda)=\int\Psi(z)e(-\lambda z)dz\)。固定 \(w\)（在各 \(U,W\) 的 \(dy/y=2dw/w\) 后），对实际 \(n_1(M)\) 作 Poisson。原 \(x=n_1/d_1+QUyX\)，换 \(x=(\mathcal B/U)wz\)，有限互逆相给以下完全级数：
\[
 C_\gamma\,\varepsilon w
 \sum_{m\ne0} S(m,A_1;M)\,
    \widehat\Psi_{\sigma,w}(\varepsilon m w)\,
    \Phi_\nu(\varepsilon m w^2) ,                                        \tag{3}
\]
再积 \(2dw/w\)。注意两个波实频的正负：中心平移给 \(+\varepsilon m w^2X/Y\)，而原非零 \(H\) 给 \(\Psi\) 的负号，有限 \(S(m,A_1;M)=\sum^* e_M(mz+A_1/z)\)。前面的 \(d_1/(QV)\) 与 Jacobian \(\mathcal B w/U\) 合为 \(\varepsilon w\)。\(m=0\) 恰为 (2)。本公式暂含 \(n_1=0\) 的真接触；若要显写非接触几何，则只从**全部**物理表一次减回前稿已算的小接触。不得从一个 \(m\)-目录假扣该点。

支的软截有据：\(n_1V\ne0\) 时来自原帽的真实整数区间
\[
    n_1 V\in T_* w\big([-C,C]-w X/Y\big).                               \tag{4}
\]
给 \(w,W\)，长度 \(O(T_*w)\)，任意非零积有软多分解（中心有可能大，但由球支知为多项式）。有接触时 \(QV=1\) 且 \(\gamma\mid d,\ U\mid d\)；其帽在 \(w^2(1+(X/Y)^2)\asymp1\)。于是 \(w<A^{-C_1}\) 全 sample 空，\(V>A^{C_1}\) 只余 DC，\(C_1\) 可取足够大固定常数。\(w\) 的 DC 密度按 \(2dw/w\) 为 \(\ll M_\nu d\mathcal B w(QU,H)/(Q U^2)\)，故极小 \(w\) 与极大 \(U\) 的真实尾可任意幂小（非零 \(H\) 的除数均值）。因此后面的实际 \(U,w\) 各软多档，Poisson 的截尾也可合法取任意固定幂。

## 3. 深薄、稠密与中频角平均三种同父付款

(4) 与 (3) 前的真实 \(|C_\gamma|\le(\gamma,H)\) 给每 \(k,\beta,h,d,\gamma\) 非接触的票 \(\lesssim M_\nu(\gamma,H)(1+T_* w)\)。同样定 \(\gamma\) 的该 \(w\) 水平均值以 \((QU,H)\le(\gamma,H)(QV,H)\) 和 \(\sum_V(V,H)/V^2\lesssim1\) 给上包 \(M_\nu(\gamma,H)T_*w\)。用前稿真 \(\sum_{s,j,s',j':\beta|D}(\gamma,D/\beta)\lesssim S^2J^2/\beta\) 及 \(k\) 的 \(G/h\) 个候选，于是所有
\[
              \frac{wd}{a(\beta h\gamma)^2}\le A^{-.4980}                 \tag{5}
\]
的样本减**同样条件的**均值均付（接触若只取某些 \(w\) 此处见下段）。对深薄含接触的切法：接触 \(n=0\) 真的发生时 \(Q=1,V=1,U=\gamma=l\)；每一 \(l|d\) 的满原始中心给 \(c_l(H)\)，当按 \(w,\gamma=l\) 限制时已不能将 \(l\)-和变成 \(d1_{d|H}\)，但逐真 \(l\) 仍有 \(|c_l(H)|\le(l,H)\)。每个非零 \(W\) 的 \(d\log w\) 帽长 \(O(1)\)，应用上述固定 \(\gamma\mid d\) 的真实两钟占位即可付 \((G/F)M_\nu GJ^2/N^2\)；这里不是在截后借全接触抵消。

若 \(\varepsilon w\ge A^{.0001}K_w\)，每个非零 \(m\) 在 (3) 的实 Fourier 非驻。原帽定支 \(z^2+w^2\asymp1\)，各定阶导至多 \(K_w^{O(1)}\)，反复分部给 \(\ll_B(1+|\varepsilon m w|/K_w)^{-B}\)，支外零。因 \(A\) 固定、所有实整参数多项式大小，可对全部这些事件在原整源付任意负幂，包括接触和自身参考之差。更一般，普通真非零输出必须在
\[
     0<|m|\le A^{.0001}\frac{Q V^2}{T_* w}(1+|\sigma|/w) .              \tag{6}
\]
这是实际 \(k,s,s',D\) 的接口；不令 \(D\) 小以凑门。例如普通 \(d=a,\beta=h=\gamma=1,w\asymp1\) 的所有 \(Q U^2\le N^2 A^{-.0002}\) 整差均付，\(Q=1\) 可至近 \(U=N\)。不是只称小除数或小重数。

以下付非驻以外的真实短 \(V\) 薄带。由 \(\sinh R\) 角上 \(X/Y=\sinh R\cos\theta\)，实积分为 \(J_0(2\pi x\sinh R)\)。[DLMF 10.9.1](https://dlmf.nist.gov/10.9#E1) 或在圆积分两驻点取二阶给 \(\ll\min(1,|x\sinh R|^{-1/2})\)。\(R\ge1\) 的 \(\int e^{-R/2}d\nu\le\int\sqrt Yd\nu\lesssim1\)（球半径固定时每点 \(Y\ge e^{-R}\)）。\(0<R<1\) 上实际 Abel 密度软有界：sphericalabel (1),(2) 的 \(g=\psi*g^0\) 有 \(\|g''\|_\infty=O(1), |g'(u)|\ll u\) 于 \(0\le u\le2\)，以 \(\cosh u-\cosh R\gg u^2-R^2\) 积、远段用指数尾；\(R_*^{3/2}\) 仅对数。故 \(\int_{R<1}R^{-1/2}d\nu\lesssim1\)。特别对真正**非零** \(x\) 有 \(|\Phi_\nu(x)|\lesssim |x|^{-1/2}\)，不在零频用此界。

\(\widehat\Psi_{\sigma,w}(\lambda)\ll K_w^{-1/2}(1+|\lambda|/(C K_w))^{-B}\)。若 \(w\) 薄且 \(|\sigma|/w\gg1\)，在实帽的两支 \(|z|\asymp1\)，\((z/(z^2+w^2))''=2z(z^2-3w^2)/(z^2+w^2)^3\) 非退化，故任一线性 \(\lambda\) 的二阶界给前因。厚 \(w\) 或 \(|\sigma|/w=O(1)\) 时 \(K_w=O(1)\)；\(|\lambda|>C K_w\) 的非驻再分部，因高导 \(O(K_w)\) 且导数远离0，可取 \(\ll_B|\lambda|^{-B}\)。这与 \(\Phi_\nu\) 的半次省来自不同积分，并非重复领取 \(z\) 的驻相。以复合 Weil 界与真实非零和
\(\sum_{m\le X}(m,M)^{1/2}/\sqrt m\lesssim\sqrt X\)（按真 \(d|m,M\) 的短倍数，\(X<1\) 为空），(3) 给每个 \(U,w\) 的统一签名上界
\[
       \lesssim (\gamma,H)\sqrt{Q V/w}.                                  \tag{7}
\]
核算：\(\varepsilon w\cdot K_w^{-1/2}\cdot(\varepsilon w^2)^{-1/2}
\cdot\sqrt{K_w/(\varepsilon w)}=w^{-1/2}\)。尾用倍频快降同证；\(0<K_w/(\varepsilon w)<1\) 时只从首个非空倍频档起，仍适用。零输出若在则不成立。

故每实际 \(V\asymp V_0,w\asymp w_0\) 满足
\[
                 V_0^{3/2}\sqrt{Q/w_0}\le A^{.1600}                      \tag{8}
\]
的整子带在原平方上可付；回源一律用同一 (5) 的固定 \(\gamma\) 实占位还 \(\beta h\)，不是把两端真源分成独立。真 16 角 \(f+2h_{\rm clk}-2\nu\le-.162778\)，故 (8) 余 \(-.002778\)。一个普通且不被 (5) 或稠密门强制的例子为 \(Q=1,d=a,\beta=h=\gamma=1,\ V_0\le A^{.010},\ w_0=A^{-.28},\ |\sigma|\asymp1\)；其最坏 (8) 指数 .155，且 (6) 有许多非零 \(m\)。所有门取并可按原 \(k,D,U,w\) 门选先后：深薄对任意子集时用 (4) 的非接触绝对及同样的 DC 绝对票；稠密与 (8) 只在**定 \(U,w\) 的完整余类差**上可相交，不能在它们内任取 \(n_1\) 或 \(m\)-依赖的新权。

(5) 的 16 角仍 \(-.0016649117\)，共享等是前稿另付，换整参照和互补 DC 分别 \(-.1376365,-.00181491\)。本稿的新余表示单独可守 \(-.0015\)，上游充分比较仍 \(-.0010\)。普通大 \(V\)、不深的 \(w\)、(6) 内相干的非零 Kloosterman 尚无整界；不另删低谱或局部 Fricke 号。
