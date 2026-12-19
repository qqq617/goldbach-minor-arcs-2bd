# Goldbach minor arcs: three-clock joint content and an actual balanced correction (2026-12-19)

Continues [the two/three-prime bridge and true left structure](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/2fb244050a2fc651612e23032ad57ee506f79497/collab/dot/2026-12-19-original-right-prime-bridge-and-left-structure.md). All comparisons below concern the fixed even target, original physical windows and each original signed reference specifically. The remaining ordinary signed term and the frozen lemma have not been proved; no Lean claim is made.

- **Two right primes:** with both right slots opened in one three-frequency expression, the actual common right-clock content is paid whenever it contains a prime above the explicit threshold. This simultaneously preserves arbitrary exact first-clock states on those same primes. It neither pays separate single hits nor deletes the original three-prime correction.
- **Three right primes:** an actual chosen-prime translation keeps the other exact residue constraints. All single-shift nonprincipal conductors at most $A^{.4998}$ are paid, including at the original zero shift; the higher conductors have a quantitative physical shift-average estimate, not a zero-shift bound.
- **First box:** the original true left prime can be restored separately into the two genuine physical comparisons and their balanced correction. For that same balanced physical correction, all primitive conductors through $A^{.4770}$ can be paid after a four-integer switch with matching true unit centers. The three true-prime physical tables separately admit reflection. Under the original Möbius weight both complete specified proper conductor families are paid there; this is not an intersection with the four-integer projection. The remaining high signed components are open.
- **Coordination:** the [counterpart's current comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/55af297a9f2307a998652f8f60f8b0b579ac168f) on its original three-active table treats local sparse packets, low $j$-conductors and selected native overlaps; its uncut centered two-form sieve is one actual compact box, not the full width. None is transferred to this balanced correction or the three-clock physical cut.

### 31.16 原双右素的三整数钟：整付两右共同的大素内容，并保第一钟在同一组素上的全部精确状态

固定每个充分大偶数 \(A\)，用 originalsevenfreebridge（SB，最终 09:29:04.582954Z）(1),(2) 的全部 PQ 原位、实窗与 \(\ell^1_e\)；不改 \(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\ w=1-x-y-z,\ .166050\le i=\log_A p_{\rm sc}\le.172850\)。实际 \(n=XYZW,\ b=ps,\ p<s,\ (nbe,A)=1,\ h_0<n<A-h_0,\ h_0=\lfloor A^{63/64}\rfloor\)，指定 \(\log(YZW)\log(ps)\) 与所有原端点不变。记 \(L=\log(2A),\ O_*=O_J(AL^{-J})\)（每个固定 \(J\)），\(B=\lfloor A^{.0030}\rfloor,\ M_B(k)=\sum_{a|k,a\le B}\mu(a)\)。以下只在原 \(-\mu(e)\) 有支撑的平方自由 \(e\asymp A^\eta\) 上，可换任意共同的外号；**不**先将 \(e\) 换作短截。用 [#484 §§1–2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md)、[#292 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/292-inner-divisor.md)、[#295(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md)、[#528 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 的书面输入。三钟的有限核与移动真层方差由 I-56 nativephysicalthreefreerow（TF，09:38:40.222241Z）(2022′)–(2028′) 启发；这里的三个整数尺度不同，不能引用它 (2021′) 中的状态估计。

记 \(\mathcal T(e)\) 为 SB 的真两素量，\(\mathcal C_3(e)\) 为 SB(1),(2) 的**一份**真三素修正（在 \(i\ge .16760\) 为空）。下面定义一个同钟的完整三波 \(G(e)\)。令
\[
 \tau=.02172,\quad m_e=\prod_{\rho|e,\ \rho>A^\tau}\rho,\quad
 d_R=(m_e,|k_p|,|k_s|),\qquad d_X=(m_e,|\alpha|).
\]
其中 \(m_e\) 至多二素，不是用 \(k_p,k_s\) 各自的大公因子代替共同公因子。则
\[
 \sum_e\mu^2(e)|\mathcal T(e)+\mathcal C_3(e)-G(e)|=O_*,
 \qquad
 \sum_e\mu^2(e)\!
  \sum_{\substack{b|m_e\\ b>1}}\sum_{c|m_e}
       |G(e)[d_R=b,\ d_X=c]|=O_* .                                      \tag{1}
\]
因此对原 \(-\mu(e)\)，SB 的修正之外，完整主表可直接保 \(d_R=1\)。这包括任意 \(i\) 的真实大素 \(e=jP\) 行；\(e\) 无如此大素时不删任何东西。**未证** \(d_R=1\) 表、\(P\) 击中单独一个右钟、或剩下 \(\log s\) 的三素正项小；本结论不是从另外两张双频父取交。

### 1. 真三钟的原单位参照，及一组精确内容的物理还原

先在 SB(2) 的 \(M_B(p)M_B(s)\) 父只松 \(X\)，不在 \(\mathcal C_3\) 中松。以每个 \(z_0<P^-(X')\le \sqrt{X'_{\rm sc}}\,O(1)\) 的最小实素（\(z_0=\exp[L/\log^2(2L)]\)）作 Buchstab，#484(1) 首行适用，因为标素 \(\le A^{.08306}\)，不是对 \(x=.166098\) 直接套其短素上界。两张右表为全部 \(ps\) 的固定除数权和单独真实 \(e\) 权；最小素条件照 #480 §5 以共同实格/其余因子自己的最小素分离后对标素取实际子区间。先在正项按 \(n,A-n\) 非零移位矩、负项按其原调和矩去端肩；依 SB §1 的顺序还平滑积窗/两原对数，不给要用 SW 的 \(Y\) 高频调制。粗槽与 \(A\) 的共同 \(>z_0\) 素在两个物理人口按统一 \(L^{O(1)}\sum_{\ell|A,\,\ell>z_0}1/\ell\) 付，先取固定次矩的适当根；有限 Brun 到 \(O_J(\log L)\) 阶给 \(X'=\delta u,\ \delta=A^{o(1)}\)。写
\[
 p=a_1h_1R_1,\quad s=a_2h_2R_2,\quad C=\delta YZW,\quad Q=e a_1a_2h_1h_2,
 \quad T=X_{\rm sc}/\delta,\quad R_{1,0}=p_{\rm sc}/(a_1h_1),\
 R_{2,0}=s_{\rm sc}/(a_2h_2).
\]
\(a_i\le B,\ (a_i,A)=1,\ h_i|A\)，权 \(\mu(a_i)\mu(h_i)\)；两 \(h_i\) 可交，\((e,C)=1\) 只在原真模需要（无此单位该格取零）。若 \(C,Q R_1R_2\) 不互素，原 \((Q R_1R_2,A)=1\) 行两项为零；人工 \(h_i\) 行的延拓明确乘 \(1_{(C,Q R_1R_2)=1}\)，正项取 \(u=A\bar C\bmod Q R_1R_2\)，不假 \(A\) 此时为单位。大 \(h_i>A^\epsilon\) 在还没变换的整物理父以真 \(h_i|n,\ Q R_1R_2|A-n\ne0\) 及负端的真实倒数倍数各付；\(0<\epsilon\) 后按固定余量取小。

\(G(e)\) 按上述原标签及符号合，单个格是
\[
 {T\over Q C^2}\sum_{\alpha,k_p,k_s\ne0}
 \widehat\Psi_\alpha(k_pR_{1,0}/C,k_sR_{2,0}/C)
 \sum_{x,y(C)^*}e_C(-A\alpha\bar Q\,\overline{xy}+k_p x+k_s y).
                                                                         \tag{2}
\]
\(\Psi_\alpha(v,w)=W_1(v)W_2(w)(vw)^{-1}
 \widehat F(\alpha T/(Q R_{1,0} R_{2,0}vw))e(A\alpha/(C Q R_{1,0}R_{2,0}vw))\)，负号 Fourier，逐实模式还原原 \(\mathcal W\)。这是 \(u\) 整 Poisson、互反、两个整数模因子整 Poisson。第一零频恰抵其真实单位均值的零频，后者非零误相对 \(\ll A^{o(1)}/T\)。只一个右钟为零时是 \(c_C(A\alpha)c_C(k)\)，双零时为 \(\phi(C)c_C(A\alpha)\)，各还一次；\(\sum_{0<|k|\le K}|c_C(tk)|\le2K(t,C)\tau(C)\)，\((A,C)\le\delta\)，故两轴相对 \(\ll A^{\pi+\eta-1+o(1)}\)，不是借另一父的零轴。

对任意非空 \(U|m_e\)，再取 \(V|m_e\)（可为 1），先证同表
\(U|k_p,k_s,\ V|\alpha\) 的**整**进程。令
\(G_0=(U,V),\ P_0=V/G_0,\ B_r=U/G_0,\ j=e/(UP_0)\)。
\(G_0,P_0,B_r\) 两两互素。只要 \(B_r>1\)，则 \(G_0,P_0\) 不能同时 \(>1\)。各大素为 \(C a_1a_2h_1h_2\) 的单位：与 \(\delta\) 的素尺度不交，四枚命名左素大于 \(e\)，与 \(h_i\) 互素由 \((A,e)=1\)。在 (2) 改 \(\alpha=V\alpha', k_i=U k_i'\)，有限两变量各乘一次 \(U\) 后，实、有限两端同时精确变为
\[
 (A,T,Q,R_{1,0},R_{2,0})\ \mapsto\
 (AUG_0,TUG_0,Q/(UP_0),UR_{1,0},UR_{2,0}),\qquad
                 \text{外前因 }1/(VU^2).                                \tag{3}
\]
例如实第一频 \(\alpha T/\mathcal Q\) 与逆积同增 \(V\)，不是另添 \(U|R'_i\)。反向完整补两右钟、\(\alpha'\) 后得到目标 \(AUG_0\)、实际整数模 \(j p' s'\)，物理地址
\((X^\sharp/(UG_0),p'/U,s'/U,e)\) 和原双边实帽。权为 \(R_{z_0}(X^\sharp)M_B(p')M_B(s')\)；两参照的 \(h_i,\delta\) 各按原顺序还，原命名左素 \(Y,Z,W\) 不动。前述单零上界在此尺度的模/目标比为 \(A^{\pi+\eta-1+o(1)}/V\)，首槽长度不减，故逆向补全独立付。若 \(\rho|U\) 且 \(\rho|j p's'\)，真命中迫 \(\rho|X^\sharp YZW\)；直接读非零的 \(AUG_0-n^\sharp\)，负参照按实际 \(\rho\) 倍数的倒数。左同孔也按真正 \(\rho|n^\sharp\) 及其位移/调和矩还。每组未乘前因的价 \(\ll A^{o(1)} AUG_0/A^\tau\)，保 \((m n^\sharp,AU)=1\)；被补 \(h_i>A^\epsilon\) 同用 \(h_i|A\) 于这一个新目标的整物理行。各按 \(1/(VU^2)\) 合只多 \(\sum_{G_0,P_0,B_r}1/(G_0P_0B_r)\) 的固定对数幂，标签由 \(n^\sharp,AUG_0-n^\sharp\) 或模的真实因子读。特别不把给定 \(p',s'\) 的两份真假谱分别投影相减。

### 2. 两个同时移动的目标要共用一份正方差

先取 \(B_r>1\)，固定 \(G_0,P_0\)，记 \(\mathsf R=(B_r)_{\rm sc}, A_0=AG_0^2,\ N=Y_{\rm sc}, M\asymp_{\log} A_0\mathsf R/N,\ M_1=N\mathsf R\)。对 \(a_2|s',\ a_2\le B\) 取一实档，而非逐个固定后另乘人口。写 \(\ell=j a_2 p',\ P_\ell=\ell_{\rm sc}, K=(s'/a_2)_{\rm sc},\ F=M_1/P_\ell,\ H=P_\ell K^2/M,\ \mathcal V_0=M M_1^2/P_\ell\)。所有原 \(a_2,j\) 附真实 \(\ell\) 的除数记录；首次取正范前把 \(e,j,p'/U,s'/U,n^\sharp/(AUG_0)\) 的共同原实窗在低相对调和坐标分离，原 \(k=s'/a_2\) 是有光滑帽的完整整数。硬肩在真项与其自身的中心按原非零位移、各长因子相对窄区间的真实倒数矩先付；\(k\) 的尺度随 \(a_2,U\) 在同格由帽分部处理。只在 \(A_0\mathsf R^2\) 的整体基准上一次 Cauchy。按 TF(2025′) 的相同可核步骤得到
\[
 \sum_{\ell\sim P_\ell}^{*}\sum_{j|\ell}^{*}\sum_m\psi(m/M)
 \left|\sum_{Y,B_r,k}\alpha_Y u_j(B_r)W(k/K)
        \mathfrak d_{\ell k}(Ym;A_0 B_r)\right|^2,
 \qquad \mathfrak d_m(n;T_0)=1_{m|T_0-n}-1_{(m,n)=1}/\phi(m).           \tag{4}
\]
按 (3) 真单位门，\(u_j(B_r)\) 可任意依同一 \(G_0,P_0,j,B_r\)，包括 \(\mu^2(e)\)、指定素因子与任意整 \(e,U,V\) 对偶号，不能依 \(Y,m,k\) 逐点改。\(B_r\) 为一或两枚 \(>A^\tau\) 素的方免积，\(Y\) 为单真素且大于 \(B_r\)。星可先在物理真/负两人口截 \(\tau(\ell)\le L^C\)；大权用固定阶移位与调和矩，故失负对数任意。合原 \(X^\sharp ZW\) 与 \(\ell\) 的真外系数平方 \(\ll MP_\ell L^{O(1)}\)。检验标尺：\((MP_\ell\mathcal V_0)^{1/2}=MM_1\asymp_{\log} A_0\mathsf R^2\)，外 \(1/(VU^2)\) 故是 \(A/(G_0P_0)\) 后调和合 \(G_0,P_0\)；在 (4) 内不能把每个 \(B_r\) 另取模。

写两副本 \(B_1,B_2\)，\(d_0=(k_1,k_2),t_0=\ell d_0,\ \mathscr L=\ell[k_1,k_2]\)。真单位处四项的整周期仍为 \(\mathscr L^{-1}(1_{B_1Y_2\equiv B_2Y_1(t_0)}-1/\phi(t_0))\)。两混项、双中心的误差相对 \(\ll A^{o(1)}P_\ell K/M\)，此处两份 \(B_i\) 人口均含在 \(M_1^2\)。过原点行列式 \(t_0\) 的斜率格中，边长 \(\mathsf R,N\) 的本原整向量数 \(\ll1+M_1/t_0\)：缩成单位方盒，若秩一仅有两个有向本原点，秩二则两 successive minima 的面积/指数界给此数。\((B_i,Y_i)=1\) 不用 \(B_i\) 为素。\(d_0>\Delta=L^{C_1}\) 的真项及自身正均值先从指定 \(m,Y_1,B_1\) 的非零 \(A_0B_1-Y_1m\) 读 \(\ell,d_0\)，由该格读伙伴；两端的除数权以 \(2ab\le a^2+b^2\) 归本端真实位移矩，量仅 \(L^{O(1)}(F^{-1}+\Delta^{-1})\)，负中心另按真实调和。这就允许 \(\Delta\) 取所需对数而非假用 \(A^{o(1)}/\Delta\)。

小 \(d_0\) 的整周期中先改本端 \(YB_r\) 在 \(k_i\) 上额外的单位孔。对实际 \(k_i\) 删 \(O(L(\mathsf R+M_1/A^\tau))\) 个标签；任意单位类占 \(\ll 1+M_1/t_0\)（\(\ell,d_0\) 的单位仍由角色零延拓）。故在条件减均值的计数二范用一次 Cauchy 即有固定幂余。按 TF(2027′) 在同一 \(j\) 留 \(\phi(t_0)^{-1}\sum_{\chi\ne1}|\sum_Y\alpha_Y\chi(Y)|^2|\sum_Bu_j(B)\bar\chi(B)|^2\)。本原导子 \(\le A^{.047}\) 时先用 \(O(\mathsf R)\) 并以实际 \(\#\{j|\ell\}\le L^C\) 合；模 \(\le L^{C_2}\) 用真 \(Y\) 的 SW，余由导子倒数的乘性大筛及 \(\sum_{t_0\sim P_\ell d_0,f|t_0}1/\phi(t_0)\ll L^{O(1)}/f\) 给 \(L^{O(1)}(N^2/L^{C_2}+NA^{.047})\)；被诱导孔删的 \(Y\) 至多 \(O(L)\)。只在更高导子才逐 \(j\le A^{.0400+o(1)}\)。绝对值内共轭后 \(YB\) 的整数列每位至多常数重，长度 \(M_1\)，按全本原筛每 \(j\) 价 \(L^{O(1)}(M_1^2/A^{.047}+M_1P_\ell)\)。要补 \(b|(YB,t_0/f)\) 的原孔；由真 \(Y,B\) 构成所以 \(b>1\) 必 \(b>A^\tau\)（且每位仅 \(O(1)\) 选择）。\(bf|t_0\) 的模倒数和及长度 \(M_1/b\) 的本原筛给额外
\(A^{o(1)}\sum_{b>A^\tau} b^{-1}[(M_1/b)^2+(M_1/b)(P_\ell L^{O(1)}/b)]\)。在 (4) 的 \(M/\mathscr L\) 调和归一下以上余量皆够：\(\log_A(j/F)\le-.0194,\ \log_A j-2\tau\le-.00344\)，低导未乘整 \(j\) 人口。

减完**整**有号周期才在真乘积与其自己的正均值先去 \((B_1,B_2)>1\)，包括 \(B_1=B_2\)。固定 \(m,Y_1,B_1,\ell,d_0\)，在 \(b|B_1,B_2,\ b>A^\tau\) 处，\((b,t_0)=1\)，\((B_2/b,Y_2)\) 仍本原，故另端人数 \(\ll1+M_1/(bt_0)\)。各真实 \(B_1\) 只有 \(O(1)\) 个 \(b\)，先于开方的非零位移计数、周期 \(\sum_{(k_1,k_2)=d_0}\mathscr L^{-1}\ll L^{O(1)}/(\ell d_0)\) 给相对 \(\ll A^{o(1)}(F^{-1}+A^{-\tau})\)。\(Y_1=Y_2,\ B_1\ne B_2\) 不相容：\(\ell\gg\mathsf R\) 且 \(Y_i\) 在 \(\ell\) 单位。余真 \(Y_1\ne Y_2,\ (B_1,B_2)=1\)。为完成 \(k_i\) 在此差中补 \(b|B_i,\ b|k_i\) 时必 \(b|m\)；\(t_0\perp b\)（\(d_0\le\Delta\)），由相同非零位移及同一斜率格得实密度 \(1/b\)，正均值按 \(k_i/d_0\) 的真倍数还。允许 \(B_i\) 与对端 \(k_{3-i}\) 共素因子。

### 3. 将真实 \(D_0 h\) 放在同一谱臂，计本原外材料而非对每个差商单独应用谱界

对 \(k_i\) 中 \(A_0\) 的素孔，依 [#279(5),(6),(8)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/279-removing-the-shift-primes-before-completion.md) 在真实非零方程交替缩 \(Z_*|A_0\)：两 \(B_i\perp A_0\)，新 \(A'=A_0/Z_*,m'\sim M/Z_*\)。大 \(Z_*>A^\epsilon\) 的真项、原正均值各 \(\ll A^{o(1)}(M/Z_*)M_1(1+M_1/P_\ell)\)，前者用真实 \(A'B_i-Y_i m'\ne0\)，首次格中 \(m'\) 有整点才计，后者自带 \(M/Z_*\)。小 \(Z_*\) 的末端标签 \(w_1w_2|Z_*\)、\((w_1w_2,A')=1\) 只费 \(A^{O(\epsilon)}\)。

\(D_0=(B_2Y_1-B_1Y_2)/t_0\ne0\)，\(Y_i\nmid D_0\)。由 \(Y_i m'=A'B_i+t_0 u_i z_i\) 消 \(m'\)，得 \(Y_2u_1z_1-Y_1u_2z_2=A'D_0\)。首次 Poisson 的有限相系数为 \(A'D_0h\overline{Y_2u_1}\bmod Y_1u_2\)，实补为 \(+A'B_1h/(Y_1t_0u_1u_2)\)。两真归一实变量上 \(A'B_1\asymp_{\log} M'N\)，故共同实帽与此相在原 \(h/H\)、两 \(u_i/(K/d_0)\)、\(Y_i/N,\ell/P_\ell,B_i/\mathsf R\) 上有限分离、总代价 \(A^{O(\epsilon)+o(1)}\)。第二 Poisson 后层 \(r=Y_2w_1,\ s_*=Y_1w_2,\ (r,s_*)=(A',rs_*)=1\)；有限核 \(S(\pm A'D_0h\bar r,j';s_*v')\)，\((v',r)=1\)。第一零是已减本身正均值；第二零 Ramanujan 用 \((A'D_0h,s_*v')\le s_*(A'D_0h,v')\) 给相对 \(\lesssim H/K\)。以下 \(\lesssim\) 含 \(A^{O(\epsilon)+o(1)}\)，不用在负对数项。定各小标签及符号，取 \(|D_0|\sim D\lesssim F,\ |h|\sim H_1\lesssim H,\ |j'|\sim J_1\lesssim N\)。在 Bessel 自变量及上述邻近归一实坐标再作共模 Mellin 分离时（如 #295 §§1–2），\(n=|D_0h|\) 所在臂不看 \(j'\) 或 \(v'\)，\(j'\) 臂仅有有界同模标量；不假原 \(u_j(B_1)\overline{u_j(B_2)}\) 能按层与 \(D_0\) 分开。

固定真实层 \(r,s_*\) 以及 \(n\)，有 \(D_0|n\)，给 \(D_0\) 后
\(B_2Y_1\equiv B_1Y_2\bmod |D_0|\)，两 \(Y_i\) 为单位。真 \((B_1,B_2)=1\)，所以边长 \(\mathsf R,\mathsf R\) 的该过原点格至多 \(O(1+\mathsf R^2/D)\) 个本原点。每点的非零整差再定 \(\ell d_0\)，逐除数还 \(j\) 和原外记录。反向固定 \(B_1,Y_1\)，相同真差 \(\Delta'=B_2Y_1-B_1Y_2\) 只有 \(O(1)\) 对 \(B_2,Y_2\)：\((Y_1,B_1)=1,\ B_2\) 的一类长 \(O(B_1)\)。\(|\Delta'|\lesssim P_\ell D\) 后真位置总数 \(\lesssim M_1 P_\ell D=M_1^2D/F\)。于是同层同 \(n\) 系数满足
\[
 \sum_{r,s_*,n}|\beta_{r,s_*,n}|^2
 \lesssim M_1^2 (D/F)H_1(1+\mathsf R^2/D).                              \tag{5}
\]
这里最后的 \(1+\mathsf R^2/D\) 用两真外变量的联合整格，不是把各标签位当独立素。\(r,s_*\) 一共 \(\lesssim N^2\) 个位置，不再逐 \(D_0,\ell\) 向谱界付固定指标 \(A' D_0\)。

在 #295(3) 用 \(a=A',n=|D_0h|,m=|j'|\) 的同一**全**谱。Bessel 参数平方为 \((D/F)(H_1/H)(J_1/N)\) 乘 \(A^{O(\epsilon)+o(1)}\)，由 \(A_0 FHN\asymp_{\log}N^3K^2\)；原两系数 \(M/(P_\ell K^2),\,K\sqrt N\)。用 \(\sqrt{J_1}\|\beta_{r,s_*,\cdot}\|_2\) 后按真实层一次 Cauchy，除 \(\mathcal V_0\) 的**平方**得到（记 \(\theta=7/64\)）
\[
 {|\mathcal V_{\ne0}(D,H_1,J_1)|^2\over\mathcal V_0^2}
 \lesssim {N^2 H\over K^2}
 \Big(\frac D{F\mathsf R^2}+\frac1F\Big)
 \Big(\frac FD\Big)^{2\theta}
 (1+\sqrt{A_0}/N^2)(1+DH/N).
                                                                         \tag{6}
\]
两另外缩率 \((H_1/H)^{1-2\theta},(J_1/N)^{1-2\theta}\) 可弃。尤其在 \(D\) 小时没有将 \(1/F\) 错当一定带 \(D/F\)；保 \((F/D)^{2\theta}\) 后才核数值。

设 \(\rho=\log_A\mathsf R,\ s_0=\log_A G_0,\ t=\log_A P_0,\ g=\log_A j,\ z_a=\log_A(a_2)_{\rm sc}\in[0,.003]\)，则
\[
 g+s_0+t+\rho=\eta,\quad
 \lambda=i+\eta-t+z_a,\ \kappa=\pi-i+s_0+\rho-z_a,\
 f=y+\rho-\lambda,\ h_*=\lambda+2\kappa+y-1-2s_0-\rho,\
 E=2y+h_*-2\kappa .
\]
按 \(d=\log_A D\in[0,f]\)，(6) 的分片线性凸指数为
\(E+\max(d-f-2\rho,-f)+2\theta(f-d)+(.5+s_0-2y)_++(d+h_*-y)_+\)。
以下两列是 \(d=0,f\) 的最坏上界：
\[
 \begin{array}{c|rr}
  s_0=t=0,\ 0\le g\le .0400 &-.00469975&-.001628\\
  s_0=0,\ t>0,\ t,\rho\ge\tau&-.0434134375&-.023430\\
  s_0>0,\ t=0,\ s_0,\rho\ge\tau&-.0481646875&-.045150 .
 \end{array}                                                            \tag{7}
\]
首行以 \(g=0,.0400\) 和 \(i,\pi,\eta,y,z_a\) 两端复算；后两行给 \(t\) 或 \(s_0\) 名 \(v\)，取 \((g,v)=(0,\tau),(0,\eta-\tau),(\eta-2\tau,\tau)\) 及各原端点。各张 (4) 的 \(\log_A(P_\ell/N,P_\ell K/M,1/K,1/H,H/K)\) 全局上界依次 \(-.037722,-.163403,-.345408,-.142011,-.163403\)（向宽取整）。非单位修补与 (6) 有固定幂，故最后取足够小的 \(\epsilon>0\)。低导与大 \(d_0\) 先选择所需高的对数常数。比如原 \(j\le A^{.0030}\) 的两右完整命中，把 \(A'D_0\) 钉为指标的旧指数可达到 \(+.004744\)；(5) 是新省，而非重写旧表。

### 4. \(U\) 同时击中第一钟全部位时的静态分支，及有限合回

若 \(B_r=1\)，即 \(G_0=U\)，固定 \(U,P_0\)。目标 \(A_1=AU^2\)，模 \(jp's'\)，两右槽仍完整。用 \(N=Y_{\rm sc},\ell=j a_2 p',\ k=s'/a_2\) 的 #528 原证明；\(\ell\) 的表含全部 \(\omega(jUP_0,U,V)\)、\(\mu(a_2)\) 及 \(p'\) 的原 \(M_B\)，不需它们逐个分离。\(\omega_0=1+2s_0,\ \lambda=i+\eta-t+z_a,\ \kappa=\pi-i+s_0-z_a,\ h_*=\lambda+2\kappa+y-\omega_0,\ f=y-\lambda\)。即使 \(t>0\) 使归一的总模低过 #528 的印刷外框，回到其 §§2–3：原 \(\ell,k\) 皆 \(\perp A_1\)；大平方因子先在真非零 \(A_1-n^\sharp\) 及 \(\phi(\ell k)^{-1}\) 还；完整周期及两混项分别用 \(F^{-1}\)、\(K\sqrt{NK}/M\)，低导只在未扭的单真 \(Y\)；异 \(Y\) 自动互素。第二平方的 \(g/Y_2\) 既约恢复只需 \(F<K/A^{c}\) 某 \(c>0\)，非本原 \(b=(g,r')\) 仍按原整数进程，剩两相对四次票恰 \(H^2/K,H^3/N^2\)。在 \(s_0\ge\tau,\ t=0\) 或 \(s_0,t\ge\tau,\ s_0+t\le\eta\)，上述真 \(f>0,0<h_*<\min(y,\kappa)\)，并有
\[
 -f\le-.037722,\quad 2h_*-\kappa\le-.01498,\quad
 3h_*-2y\le-.04018,\quad 1.5(y+\kappa)-\omega_0\le-.09759,\quad
 f-\kappa\le-.26771.                                                    \tag{8}
\]
用 \(s_0=\tau,\eta\) 或三角形 \((s_0,t)=(\tau,\tau),(\tau,\eta-\tau),(\eta-\tau,\tau)\) 可复算。每个 \(U,P_0\) 的正常化为 \(A_1/(VU^2)=A/(UP_0)\)，可真调和合回。

至此每个非空 \(U|m_e\) 的两右完整整除、以及任意 \(V|m_e\) 的第一钟整除，均在同一 (2) 上、实际每个 \(e,U,V\) 可取独立有界对偶号的确定性估计。对 \(d_R=b>1\) 和 \(d_X=c\) 各作一次真正有限 Möbius 反演；所有右侧 \(U\) 仍含 \(b\)，每 \(e\) 的标签数绝对有界。得 (1)，还原 SB 的 \(-\mathcal C_3\) 而**不**给它加 (2) 的频率条件。

---

### 31.16 四个恒向来源的一阶平移矩：保另外两个真大素的完整命中，而非在第二平方内移动频率

固定同一充分大偶数 \(A\)，\(L=\log(2A)\)，\(O_*=O_J(AL^{-J})\) 对任一固定 \(J>0\)。源为 sixprimephysicalcomparison（PC）(1)–(3) 与 sixprimeleftshortclock（LS）(1) 中四个真正的恒向输出：\(n=ZH,\ H=XY'W,\ Q=s_1s_2uc\rho\)，\(\log_A Q=q+o(1),q=\pi+\eta\le .561298\)。\(Z\) 是指数 \(.275554\pm.000010\) 的真素；\(Y'\) 是原真 \(Y\)，或 \(c=1\) 时 LS(1) 狭带内的两枚真素。所有原 \(\mu(u)\)、\(1/P\) 或 \(1_{P=\rho}/3\)、\(P s_1 s_2,\ uc\rho/P\) 两实地址、素序、左对数与硬窗均保。原反推至这些物理源仍使用 PC / LS 的书面输入。本篇新增估计只用通常的加性/乘性大筛、Gauss 及小导子 Siegel–Walfisz，不用新射影或谱输入。

选定 \(s_1,s_2,\rho\) 三个角色中的**一个**，其真值记 \(t\sim T\)，令 \(Q_0=Q/t\)。在原两项先依 PC §1 去掉大素平方（正项在非零 \(A-n\) 读平方，负项有其真平方倒数）。于是 \((t,Q_0)=1,\ (AQ,HZ)\) 的原各单位条件不变，\(A,Q\) 互素；\(A^{.160936-o(1)}\le T\ll A^{.22920+o(1)}<Z_{\rm sc}\)。设 \(\mathcal B_t(j)\) 为一个原来源在真实 \(t\) 的**整个带号小计**，只把它的两个括号替为
\[
 1_{Q_0\mid A-ZH}\,1_{(Z-j)H\equiv A\ (t)}
       -\frac{1_{(ZH,Q)=1}}{\phi(Q)},\qquad j\bmod t .                    \tag{1}
\]
所有其他权、各真实数据的准入、\(n\) 与 \(A-n\) 的实窗始终用原 \(ZH\)，不将 \(Z-j\) 改作素数。\(j=0\) **精确**为所需的原小计。无需假定不同 \(t\) 的伙伴独立；若有外部 \(P^{-1}\) 先固定真正的 \(P\) 后按原倒数合。正 \(P=\rho\) 原在其对应的右标签，不能多枚举或多除 \(P\)。

令 \(B_t\) 是把 (1) 的括号替成
\(1_{t\nmid H}D_{Q_0}(ZH;A)/(t-1)\) 的同权小计。则在每个真实倍格或合回原盒后，
\[
 \sum_t|B_t|=O_*,\qquad
 \sum_{t\sim T}\left(\sum_{j(t)}|\mathcal B_t(j)-B_t|^2\right)^{1/2}
       \ll A^{\,1+q-1/2+o(1)}.                                         \tag{2}
\]
特别是取**每个实际素各自后选**的任意复移位权 \(\nu_t\)，\(\sum_j|\nu_t(j)|\le1,\ 
\sum_j|\nu_t(j)|^2\le A^{-.1229}\)，这些权不看该 \(t\) 行内的 \(H,Z,Q_0\)，则
\[
               \sum_{t,j}\nu_t(j)\mathcal B_t(j)=O_* .                    \tag{3}
\]
这包括各 \(t\) 在自身模圈内的任意至少 \(A^{.1229}\) 个真物理平移上的**平均绝对值**，不用连续弧，不用预先给相位。反之 (2) 允许 \(j=0\) 对许多 \(t\) 同时相干，不给四个未扭首量中任何一个的全解。另有真正**单个位置**的有号结论：对任何各 \(t\) 的一个位置 \(j_t\)，包括全部 \(j_t=0\)，(1) 的非平凡 \(t\) 位若在其余 \(Q_0\) 上的本原导子为 \(f\)，则所有 \(tf\le A^{.4998}\) 一起为 \(O_*\)，即使每行在这批实际角色上再附有界乘子。特别在正 \(P=\rho\) 的原页，\(uc\) 上全主而三个真实大素**皆非主**的原导子 \(s_1s_2\rho=P s_1s_2\le A^{.499592+o(1)}\) 已付；这不是逐角色绝对值小的宣称。也不把新的平移测试强加给 PC 尚未还原的高频层。

### 1. 真单位中心，及固定 \(t\) 的低模背景

取每个实模式中的 \(N=Z_{\rm sc}\)，\(M=H_{\rm sc}\)，\(NM\asymp_{\log}A\)。可按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 将原有限个序与乘积比较分离；这是有限指数长度整数的真实比较，固定幂次的对数一范。包含非整数 \(uc\rho/P\) 的比较先交叉相乘。任一真实尺度端可先固定，回合只费对数。若使用细实格和平滑边，原低导的 \(Z\) 必按下述序在未扭子区间取；非恒平移的硬边无需以虚构的新 \(A-n\) 除数去逼近，直接保精确有限比较。分开后 \(Z\) 上有序列 \(a_z\)，\(H\) 上有序列 \(b_m\)，均方 \(\ll N L^C,ML^C\)；给同一 \(H\) 的实际 \(X,Y',W\) 表示至多固定次除数幂。右侧 \(t,Q_0\) 记录在同倍格的重数有绝对上界：另外两个真大素由其槽与 \(Q_0\) 读，\(u\) 是小部，若 \(c>1\) 它是唯一相应的真素。各左槽与 \(A\) 的孔可先放入自己列。原 \(Z\) 一概大于 \(t\)，故必为 \(t\) 单位。

模 \(t\) 直接用乘性角色时，主角色等于 \(1_{t\nmid H}1_{Z\ne j(t)}/(t-1)\)。因此 (1) 是 \(B_t\)、本地非主和、以及一项真实负余 \(Z=j(t)\) 的和。对每个 \(t,j\) 后者绝对值 \(\ll A^{1+o(1)}/T^2\)：固定 \(t,Q_0\)，合数 \(H\) 的除数权仅 \(A^{o(1)}\)，给 \(Z\) 后真单位模 \(Q_0\) 的 \(H\) 至多 \(1+M/Q_0\ll_{\log}M/Q_0\)。\(Z=j(t)\) 中 \(N/T\gg A^{.046}\)，加前因 \(1/(t-1)\) 并对 \(Q_0\) 调和合；\(P\) 的外调和如原。均方的根再费 \(\sqrt T\)，按全 \(t\) 仍 \(\ll A^{1+o(1)}/\sqrt T\)。\(j=0\) 这项字面空。

背景 \(B_t\) 中余模 \(Q_0\ll A^{.40037}\)。先定 \(t\)，把 \(1_{t\nmid H}\) 投本身的 \(H\) 列。在 \(Q_0\) 上主角色恰消。每个导子 \(f|Q_0\) 令 \(g=Q_0/f\)；原角色恰为 \(\chi^*(n)1_{(n,g)=1}\)，不需 \(f\perp g\)。固定 \(g\) 将两个真实 \(g\)-孔放各列。\(f\sim F\ge L^{C_1}\) 的通常本原乘性大筛与 Cauchy 给相对于 \(NM/(t-1)\) 的
\[
 L^{O(1)}\{F^{-1}+N^{-1/2}+M^{-1/2}+F/\sqrt{NM}\}.
\]
这里 \(1/\phi(fg)\ll L^{O(1)}/(fg)\)，\(g\) 只按 \(1/g\) 合；未以 \(A^\epsilon\) 乘第一项。对 \(f<L^{C_1}\) 真非主，先固定其余全部原记录，包括 \(H,g,Q_0,t,P\)。在 \(Z\) 上只有真实素区间、原对数的有界变差、以及 \(Z|Ag\) 的 \(O(L)\) 个禁素；PC/LS 各固定槽的实比较在定其余标签后为有界个区间。直接在这些原未扭素区间作 S–W，失去的有限对数阶可预取任大，不把 Fourier 高调制扔给素数定理。另以 \(1/(t-1)\) 调和合所有 \(t\)，得 (2) 第一式，容任意 \(t\)-外号。

### 2. 不同真实 \(tf\) 的两张大筛与一个移位正交

对 (1) 的非主 \(t\) 角色写 \(\psi\bmod t,\psi\ne1\)。真实另一侧的本原角色 \(\chi\bmod f\)（允许 \(f=1\)）；\(g=Q_0/f\) 仍先固定，连同两列的 \(g\) 单位孔。设 \(\Theta_p\) 的下标在本节用实际 \(t\) 书写，定义
\[
  U_{t,\psi}(z)=\sum_{j(t)}\nu_t(j)\psi(z-j),\quad
 X_{t,\psi,f,\chi}=\sum_z a_z\chi(z)U_{t,\psi}(z),\quad
 Y_{t,\psi,f,\chi}=\sum_m b_m(\psi\chi)(m).                             \tag{4}
\]
\(\psi,\chi\) 均在非单位补零。每个分离式系数为原 \(t,Q_0\) 记录、\(\overline{(\psi\chi)(A)}\) 及 \(1/((t-1)\phi(fg))\)；在下述两范前只取其真实绝对上界，故允许有界的同家族谱掩码。\(\psi\chi\) 是 \(tf\) 的本原角色，因 \(t\perp Q_0\)；\(tf\) 的选择中 \(t\sim T\) 的真实素因子只有 \(O(1)\) 个。故乘性大筛给
\[
       \sum_{t,\psi,f\sim F,\chi} |Y_{t,\psi,f,\chi}|^2
            \ll L^{O(1)} M(M+T^2F^2).
\]
第一列有两种真正不同的上界。若 \(\|\nu_t\|_1\le1\)，先看单移 \(j_t\)。对每个 \(t,f,\chi\) 设 \(b(v)=\sum_{z=v(t)}a_z\chi(z)\)。平移后在单位圈的所有非主角色正交，是 \(t-1\) 倍的去均方差。以**整个 \(t\) 圈**的均值作为竞争常数，即
\[
 \sum_{\psi\ne1}|\sum_z a_z\chi(z)\psi(z-j_t)|^2
 \le \sum_{h(t),\,h\ne0}\left|\sum_z a_z\chi(z)e_t(hz)\right|^2 .
\]
平移和去掉一个单位圈外点不会抬高右端。任给 \(\|\nu_t\|_1\le1\) 用同式的凸组合/三角。在每个本原 \(f>1\) 将 \(\chi\) 用本原 Gauss 写成 \(f\) 上单位频率的和；在 \(\chi\) 的正平方中先移出模长 1 的 Gauss 相，再以全角色正交，代价 \(\phi(f)/f\le1\)。\(f=1\) 为字面单频。所得 \(h/t+l/f\) 都是**真既约**的 \(tf\) 分母，每一频率仅有上述 \(O(1)\) 个可能的真 \(t\)。对这一整张表作加性大筛，得到
\[
 \sum_{t,\psi,f\sim F,\chi}|X_{t,\psi,f,\chi}|^2
       \ll L^{O(1)}N(N+T^2F^2).                                         \tag{5}
\]
这解释了何以任意逐素真移位不影响近半线的有号票；若逐 \(z\) 选移位，则 (5) 不成立。

第二票不用三角拆移。令 \(d_\nu=\sup_t\|\nu_t\|_2\)。对固定 \(t,z\)，因为 \(j\mapsto z-j\) 在现场是一个置换，
\(\sum_{\psi(t)}|U_{t,\psi}(z)|^2\le(t-1)d_\nu^2\)，无论 \(z\) 的真实素数落于哪个类。固定 \(t,\psi\) 只在 \(f\) 的大小档作本原大筛；按 \(z\)、\(\psi\) 和至多 \(O(T)\) 个 \(t\) 合，得
\[
 \sum_{t,\psi,f\sim F,\chi}|X_{t,\psi,f,\chi}|^2
          \ll L^{O(1)} T^2 d_\nu^2\,N(N+F^2).                            \tag{6}
\]
(6) 不要求 \(\|\nu_t\|_1\le1\)，也不需任何两个 \(t\) 的概率独立。

### 3. 放回原权，明确尚未支付的点

用 \(1/(g T F)\) 和一次 Cauchy 把 (5) 或 (6) 与同一 \(Y\) 范配对。相对 \(NM\) 的两张票分别是（略去固定对数幂）
\[
 \begin{array}{ll}
 (TF)^{-1}+N^{-1/2}+M^{-1/2}+TF/\sqrt{NM}, & \|\nu_t\|_1\le1,\\
 d_\nu\{F^{-1}+N^{-1/2}+T/\sqrt M+TF/\sqrt{NM}\},&\hbox{任意 }\nu_t .
 \end{array}                                                             \tag{7}
\]
每个固定 \(g\) 保真实右系数而不改变左表，按 \(g^{-1}\) 调和合；\(F,T\) 只有对数个倍格。两票在原未裁的 \(\psi\ne1\) 上择优，不把两种正估的差当另一个阶段的小量。\(N,M\) 不随 \(j\) 漂移，且 \(T/\sqrt M\le A^{-.1329+o(1)}\)，\(TF\le Q\)，\(q-1/2\le .061298\)。因此第一票对全部 \(tf\le A^{.4998}\)（若倍格穿线在原 \(tf\) 上用掩码）省至少 \(A^{-.0002+o(1)}\)；第二票以 \(d_\nu=1\) 作 \(\ell^2_j\) 真对偶得 (2)，以 \(d_\nu=A^{-.06145}\) 得 (3)，最紧为 \(-.000152+o(1)\)。超大列数不需在对数省前用 \(A^{o(1)}\)：所有有软损的高票有固定幂余；背景的低导、模倒数及两左列的除数均方只耗固定对数。对各 \(t\) 取相反相位的 \(\ell^2\) 归一行即可合 (2)，故 (3) 的绝对平均限定在**每个完整真实 \(t\) 的一阶小计**，不是逐 \(Q_0\)、逐 \(Z,H\) 的绝对值。

特别，在四份同一父上可从指定 \(j=0\) 各自减去自己的 (3)，且余只需 \(\psi\ne1,\ tf>A^{.4998}\) 的实际有号差。全三大素活跃、\(uc\) 位亦有大非主导子的零位仍可能承担全部误差；(2) 给的是这种相干必须集中在多窄的平移集合上的**上界**，不是声称存在坏 \(A\)，亦不是它们不能都集中在同一个 \(j=0\)。

---

## I‑56：两个独立复合模上的短左素整回原；双自由修正的右两素再比较

固定充分大偶数 \(A\)，\(L=\log(2A)\)，\(O_*=O_J(AL^{-J})\) 对每一固定 \(J\)。用 [#531(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 原 \(x,y,z,t,\pi,d,\eta,\gamma,p,v\) 及 (2029′)–(2034′) 的书面输入。借 PQR sixprimeleftshortclock 09:40:48.504200Z 的 \(\ell=1\) 低短素起点，在此处新计算**原 I‑56 的另两个复合模**。尤其不把其余分别可小的两正平方相交。

取两份真实正整数模 \(R,S\)，
\[
  \log_A R_{\rm sc}=v=\pi-d,\qquad \log_A S_{\rm sc}=d+\eta,\qquad
  q=\log_A(RS)_{\rm sc}=\pi+\eta,\qquad (RS,A)=1 .
\]
两模各可含幂、可有任意公因子，\(\lambda(R),\beta(S)\) 为**独立**除数幂及对数幂包络的系数。准许从各自整数的因子读固定个数的原标签，及预分离的乘积窗；没有准许任意 \(\lambda(R,S)\)。\(X'\) 在原短槽，\(\log_A X_{\rm sc}=.150\pm.00005\)，\(Y,Z,T\) 仍为原实素槽（\(T\) 可是两枚），\(z_0=\exp[L/\log^2(2L)]\)。记 \(\mathfrak d_m(n;A)=1_{m|A-n}-1_{(m,n)=1}/\phi(m)\)。原左右实帽、区间、秩、两对数及 \((n,A)=1\) 统写为 \({\cal W}\)，其中涉及 SW 位的只保未扭的实区间或原低变差权。则
\[
 \sum_{R,S,X',Y,Z,T}\lambda(R)\beta(S)
   \big(1_{P^-(X')>z_0}-1_{\mathbb P}(X')\big)\,
   {\cal W}\,\mathfrak d_{RS}(X'YZT;A)=O_* .                              \tag{2036′}
\]
两模的指数各远超原 \(e\le A^{1/16}\)；这不是直接引用 #484。特别在 \(R=V'\)、\(S=jw\) 的原 \(J^{(3)}_{010}\) **完整** (2024′) 上，保 \(P^{-1}M_{B_D}(w) M_{B_V}(V')\) 及任意外 \(\omega(jP)\)，同一式子内可以直接把 \(X'\) 粗槽换成原真 \(X\)，无需已先证明 \(V'\) 或 \(w\) 几乎为素。

对 (2029′) 得相应的精确物理对照：取原真 \(X,Y,Z,T\)，记 \(D(n)=\mathfrak d_{j w V'}(XYZT;A)\)、\(W={\cal W}(P,j,V',w,X,Y,Z,T)\)。求和总保 \({\cal R}_\gamma(w)\)、原 \(w/P,V'w/P,V',jP\) 及两个原对数。记 \(I_1=1_{\mathbb P}(V')\)，\(I_2\) 是 \(V'=gh,\ g<h\) 真两素且原 (2031′) 的 \(g_{\rm sc}\ge X_*/L^{C_J}\)（\(X_*=\max(X_{\rm sc},(T_+)_{\rm sc})\) 或 \(X_{\rm sc}\)）。则在两个**自身比较**内
\[
\begin{split}
 \sum_e\omega(e) J^{(3)}_{010}(e)
   &= \sum \frac{\omega(jP)}P (I_1+I_2) W D(n)+O_*,\\
 \sum_e\omega(e)E^{(3)}_{000}(e)
   &= \sum\omega(jP)\big[(1_{P|w}-P^{-1}) I_1-P^{-1} I_2\big] W D(n)+O_* .
                                                                            \tag{2037′}
\end{split}
\]
两端均可用任意同一 \(|\omega|\le1\)；分着取对偶号给真实 \(\ell^1_e\)。单自由 \(G_D^+,G_D^-\) 分别是两行去掉 \(I_2\) 后的原量（至 \(O_*\)）。式中四或五个原左素连其秩都被恢复，且**不再需要 \(V_{\rm sc}/T_{\rm sc}\le z_0/L^{C_J}\)**。未声称无标和 \(\mathfrak d_m\) 的恒字小。

### 1. 极短素的原 \(N^{-1}\) 时不能带小幂：两真复合模的首次方差

真非零 \(A-n\) 上 \(RS|A-n\)，单位参照则按 \(\sum_{R,S}\tau(RS)^{C}/\phi(RS)\) 的调和矩。两原物理项均可先去 \(\ell^2|X'\)、\(\ell>z_0\) 的行，损 \(O_*\)：其母整数个数 \(\ll A/z_0+\sqrt A\)，乘实际 \(n,A-n\) 的两移位除数幂时用 Hölder 和各固定阶矩，损固定对数幂乘 \(z_0\) 的固定负次幂，而非 \(A^{o(1)}/z_0\)。被删后任何剩下的粗合数 \(X'\) 都有一真素处于 \((z_0,A^{.0751}]\)。在此池取首个占据的倍段 \(I_0\)，该段可标全体 \(b\mid X'\)，每项乘 \(1/[1+\omega_{I_0}(X'/b)]\)。给 \(m_0=X'/b\) 后早段空及该权均只看 \(m_0\)。附加的 \(b\nmid m_0\) 可放回，因为重复素的原物理尾已付（所有标记数至多对数幂）。\(b\) 仍是未经高调制的一段真素数；\(\tau(n)\) 中有限重可只以原移位矩付。原跨左实排序、\(X'=bm_0\) 的实窗和指定对数，先用相对 \(1+L^{-C}\) 分格、区间分部，原真项与单位参照的短肩分别还；最短被标量 \(\gg z_0\gg L^C\)，整数小区间的 \(+1\) 仍可容所有负对数精度。右两模基于原整数标签的比较用 #306 §4 的有限序位分离，不能施高模相给 SW 素。

先估 \(N=b_{\rm sc}\le A^{.0040}\)，在 [#275 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/275-the-full-e-window-with-two-right-primes.md) 取
\[
  \ell=1,\quad r_0=R,\quad s_0=S,\quad M\asymp_{\log}A/N,\quad
  \xi=\log_A N,\quad B_{\rm sp}=N R_{\rm sc},\quad
  \beta_0=\xi+v,\quad \sigma=d+\eta,\quad
  F\asymp N,\quad h=2q+\xi-1 .
\]
此处 \(\xi\) 可趋零，不能单引 [#307(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 固定 \(f>0\) 的标题。先置 \(\delta=(R_1 S_1,R_2 S_2),\Delta=L^{C_0}\)。\(\ell=1\) 的两真命中整周期是 \(1_{b_1=b_2(\delta)}/[R_1 S_1,R_2 S_2]\)，两个混合及双中心均为 \(1/([R_1 S_1,R_2 S_2]\phi(\delta))\)，在两者自己的单位栏内成立。先按 #417 §§2–3 的整实 \(M\) 及原位移/调和矩：\(\delta>\Delta\) 或 \(b_1=b_2\) 的真项及其自身均值付相对 \(L^{O(1)}(N^{-1}+\Delta^{-1})\)；前者固定一端从 \(A-mb_1\ne0\) 读整除标签，反端 \(b_2=b_1(\delta)\) 至多 \(1+O(N/\Delta)\)，两侧除数幂先按对称两平方回各自位移高矩。小 \(\delta\) 的完整中心为实际 \(b(\delta)\) 上的单位均方；给定 \(R_i S_i\) 自身少的 \(b|R_i S_i A\) 仅 \(O(L)\) 个真素，在每余类实际 \(O(1+N/\delta)\) 后付 \(L^{O(1)}/N\)。剩下 \(\delta\le L^{C_0}\) 直接对真 \(b\) 子区间用 S–W；\(\log N\gg L/\log^2(2L)\)，选定 \(C_0\) 后任意负对数可得。两混的非整周期费 \(A^{1.5(q+\xi)-1+o(1)}\)。这些只靠 \(N^{-1}\) 的步骤全在使用任何 \(A^\varepsilon\) 谱税之前。

不同 \(b_1,b_2\) 自动互素，\(b_1-b_2=\delta f_0\ne0\)。为允许**任意** \(R,S\) 及其共有素，固定 \(d_i=(S_i,\delta)\) 后写
\(S_i=d_i s_i,\ R_i=(\delta/d_i)r_i\)，保 \((s_i,\delta/d_i)=1\)；这是 [#532 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 在真实小 \(\delta\) 上的分配。\((r_1s_1,r_2s_2)=1,\ (b_i,R_i S_i)=1\)。此处分母不是要求各 \(s_i\) 平方自由；约后真逆需要 \((b_2 r_1s_1,b_1r_2s_2)=1\)，由上述三门给出，即使 \(b_1|R_2S_2\) 也无妨。固定 \(\delta,d_1,d_2\) 的各 \(R,S\) 内权保持独立、尺度只移对数。用 [#276 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/276-using-composite-divisors-of-the-right-variable.md) 整二次平方：\(f_0|(b_1-b_2)\) 后，固定列由 \(b_2r_1,\ b_1r_2s_2\) 读，合真 \(s_1\) 与频率；\(s,s'\) 的零差用 \(\sum(s,s')\)，非零差用 #307(2) 的 \(S H K\) 而非把合数当素数。下列六指数依次为混合前门、非整混、真零差、完成零频、非零谱、\(H/S_{\rm sc}\)：
\[
\begin{aligned}
 (&q+\xi-1,\ 1.5(q+\xi)-1,\ 2\beta_0+\sigma-1,\ 
 2\beta_0+q+2\sigma-2,\\[-2pt]
 &\qquad \beta_0+q+4\sigma+7/96+\tfrac43(.25-\sigma)_+-2,\ h-\sigma)\\
 &\hspace{4mm}\le(-.433500,-.150250,-.129315,-.304500,-.0104033,-.133315)+o(1).
\end{aligned}                                                              \tag{2038′}
\]
取 \(\xi=0,.0040\) 及 \(\pi,d,\eta\) 各端，以同一 \(d\) 计算 \(v,\sigma\) 即得。此处所有谱费有固定幂余。因此真粗合数中**有一枚素 \(\le A^{.0040}\)** 的整个首段并已经付，不在 \(Y,Z,T\) 的其它频谱父上借一项零频。

### 2. 同一真标记向上覆盖到 \(\sqrt{X'}\)，不需要 \(V/T\) 的额外条件

在首个被标倍段的其余情况，\(b\) 是 \(A^{.0040}<b\le A^{.0751}\) 的真素，令 \(c=\log_A b_{\rm sc}\)。取短积 \(U=bY\)、标真 \(Y\)，按 \(c\in[.0040,.0440]\) 取 \(\ell=S,\ t_{\rm in}=R\)，按 \(c\in[.0430,.0751]\) 取 \(\ell=R,\ t_{\rm in}=S\)。第一行优先；边界可作实短子段。\(f=y+c-\log_A\ell_{\rm sc},\ h_0=2q+f-1\)。[ #417(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的四门、原混项、\(F/b_{\rm sc}\) 六数为
\[
\begin{array}{c|rrrrrr}
 &.00015-f&2f+h_0-y+.0002&q+1.25 f+y/2-.7498&
 q+f+1.5y+\max(0,(10y-27h_0)/134,(20y-67h_0)/134)-.9998&
 1.5(q+f)-1&f-c\\ \hline
 S&-.001240&-.009595&-.00509375&-.005490&-.0935725&-.002215\\
 R&-.002615&-.029170&-.013250&-.012015&-.103435&-.039840 .
\end{array}                                                                \tag{2039′}
\]
最后一列是实质：原 #417 标题假设每枚左素大于 \(A^{.1336}\)，本行 \(b\) 不一定满足。但 \(b,Y>F A^{.0021}\)，非零 \(U_1-U_2=\ell\delta d_0\) 时若有一共同素，因各自身与 \(\ell\delta\) 互素，该素须除 \(d_0\)，与真长度矛盾。诱导补孔按 #276(3) 将原 \(.134\) 换为 \(.0039\)，平方误为小固定幂；给各自内模去该短素时在模 \(\ell\delta\) 的指定类亦逐实际倍数补。真 \(bY\) 原像有界；低导固定 \(b\) 后真正 \(Y\) 未高扭，原外 \(m=(X'/b)ZT\) 不看 \(Y\)。非零差、固定 \(Y\) 进程的第二平方及两谱票因此逐式适用，不给短标素判据冒加一个未验证的素因子。由 (2038′),(2039′) 覆盖所有真实合数 \(X'\)，得到 (2036′)。

先在没有缩小 \(X'\) 的 (2024′) 入口用此式，保 \(M_{B_V}(V')\) 为 \(\lambda\)、\(j|\!S,\ w=S/j\) 后 \(M_{B_D}(w)\omega(jP)\) 为 \(\beta\)，每真 \(P\) 的 \(1/P\) 最后调和归还。也可在已选的物理 \(I_1,I_2\) 中各用一次：\(g,h\) 及其与 **已定原实盒尺度** \(X_*,T_+\) 的比较是真 \(R\) 的标签，\({\cal R}_\gamma\) 是真 \(S\) 的标签；不是乘到一份已截的 Fourier 估计上。要在 \(1_{P|w}\) 端用则回实际 \(w=PD\)，把 \(j,P,D,\omega(jP)\) 全归 \(S=jPD\) 的因子记录，不在这张没有 \(1/P\) 的表逐 \(P\) 付费。这样可在对接时采用尚未切左 \(a\) 的 (2029′) §2 末物理式，直接证明 (2037′)。若要额外保 \(T/V'\) 和 \(Y/(jw)\) 等此前真实比，在这张真 \(X\) 表按 (2019′),(2020′) 及其所述余行再跑；(2037′) 本身不需先加这些门。

### 3. 双大差的两素 \(w\)：同一真实 \(g,h\) 决定谁作公共模

以下只估 (2037′) 的 \(P^{-1}I_2\) 物理修正；真实 \(I_1\) 上不自动成立。若 \(w=b r,\ b<r\) 是两枚真素，写 \(c_g=\log_A g_{\rm sc}\) 和 \(\beta_b=\log_A b_{\rm sc}\)。在这个**同一**修正中，可同时只留下
\[
\begin{array}{ll}
 \beta_b\in(.05700,.06545-\gamma):&\gamma+\beta_b<.06190+o(1),\\
 \beta_b>.10955:& r_{\rm sc}\ge X_{\rm sc}/L^{C_J},\qquad
                         b_{\rm sc}g_{\rm sc}\ge Y_{\rm sc}/L^{C_J}.
\end{array}                                                               \tag{2040′}
\]
因而第二类的 \(\beta_b\) 须位于 \([y-v/2-o(1),\,d+\eta-\gamma-x+o(1)]\)，与 (1999′) 同在。第一类包括一整段**未要求该小素等于 \(P\)** 的 \(jb\) 被估去。\(w\) 为单素的整支仍在。

小素类 \(\gamma+\beta_b\ge.06190\) 取 \(U=Y,\ell=j b h,\ t_{\rm in}=r g\)；\(\nu=y,\ell\) 指数 \(l=\gamma+\beta_b+v-c_g,\ f=\nu-l,\ h_0=2q+f-1,\sigma=q-l\)。[ #528(1),(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 三差 \((-f,2h_0-\sigma,3h_0-2\nu)\le(-.044265,-.004190,-.000320)+o(1)\)。注意 \(g\) 与 \(h\) 必自同一 \(V'=gh\)；取 \(\beta_b+\gamma\in[.06190,.06545]\)、\(c_g\) 在 \(x-o(1)\) 与 \(v/2+o(1)\) 之间。真 \(\omega(jP)\) 仍只作用于 \(j\)，可见跨 \(g,h,b,r\) 的固定整数排序先按 #306 §4 分离，素 \(Y\) 自己不负担高频。

若两大素，先在 \(\log_A r_{\rm sc}\le.1382\) 取 \(U=Z,\ \ell=b g,\ t_{\rm in}=jr h\)；因 \(b\le r,\ c_g\ge x-o(1)\)，同三差至多 \((-.008620,-.003845,-.149285)+o(1)\)。在 \(.1382\le\log_A r_{\rm sc}\le.1435\) 用 [Lichtman Prop.5.2、Def.2.1](https://arxiv.org/pdf/2309.08522#page=20)，真三模 \(Q_1=r,\ Q_2=g,\ Q_3=jbh\)，真左 \(N=X\)，余左 \(YZT\)。支撑的是 §2 已恢复的真素而非剪过的粗 \(a\rho\)，\(X\) 原子区间给 unmodulated SW。四项
\[
 \big(l-x,\ 2x+r_2+2r_3-1,\ x+l+5r_2+2r_3+7/32-2,\
              x+l+5r_2+2r_3+\tfrac7{16}(x+r_3-r_2)-2\big)
 \le(-.006450,-.001269,-.194122,-.292925)+o(1)
\]
用 \(l=\log_A r_{\rm sc},r_2=c_g,r_3=q-l-r_2\)；三原右表无须两两互素，\(Q_3\) 按真实因子标签只除数幂。异常大权在整真项与自身中心先截断后才用 1-bounded 版本。

其余 \(\log_A r_{\rm sc}\ge.1435\)，在 \(X_{\rm sc}/r_{\rm sc}\ge L^{C_J}\) 的整盒用 (2001′) 的 \(U=p_0=X,\ell=r,\ r_1=1,\ r_2=j b g h\)。略去可由真实对数间距替代的 \(-f\)，其余八数依次 \(\le(-.127050,-.136950,-.0976166,-.082786,-.005400,-.299400,-.140100,-.0385125)+o(1)\)。这就付尽 \(r_{\rm sc}<X_{\rm sc}/L^{C_J}\) 的两大素支。在剩余式 \(r_{\rm sc}\ge X_{\rm sc}/L^{C_J}\)，若 \(Y_{\rm sc}/(b_{\rm sc}g_{\rm sc})\ge L^{C_J}\)，用 \(U=Y,\ell=b g,\ t_{\rm in}=jrh\) 的同一 #528 前轮对数版；此时 \(0\le f\le.000555+o(1)\)，\(2h_0-\sigma\le-.051899+o(1),\,3h_0-2y\le-.143449+o(1)\)。真实 \(1/F\) 只付对数，所有其余谱账独有幂余。全部行于取正平方前按既定物理倍段择用，\(j\) 与 \(w\) 因子分置时 (1992′),(1999′) 只剩有限个真右整数的比较，不能按另一副本或逐 \(Y\) 重选。这样 (2040′) 用的是 (2030′) 的真实首量而不是假对称的 \(g\leftrightarrow X\)。仍未估在其余中 \(V'\) 单素、\(w\) 单素或相容两素的指定 \(A\) 宽有号和。

---

## I‑56：双钟差中两枚真实平衡素的整替换；回到四个自由整数后消去同一差的低导子

用 (2029′)–(2040′) 的固定充分大偶数 \(A\)、原盒、\(L=\log(2A)\)、\(O_*=O_J(AL^{-J})\) 及所列书面解析输入。以下是**同一个**物理修正 \({\cal C}\) 的估计；不是 \(E^{(3)}_{000}\) 或 \(G_D^-\) 的各自估计。\(q=\pi+\eta\)，\(v=\pi-d\)，\(s_w=d+\eta-\gamma\)。在 (2037′) 的 \(I_2\) 上，\(V'=G H\)，两枚真素 \(G,H\) 都在 \(X_*/L^{C_J}\) 以上，\(GH\) 在原 \(V\) 盒，外面只有 \(1/P\)。下文尽量不附 (2040′) 的 \(w\)-内部筛。只在原几何倍框上设指标；记 \(U_0=Y Z T\)，\(T\) 仍可能是原两枚真素。所有原实端、指定的 \(\log(n/a_{\rm left})\)、右对数、\(w/P,(w/P)GH\) 和 \(jP\) 等不改。四个新钟的回程仅用**已经证明的 \({\cal C}\)**，没有在某个已剪的谱子集替换素槽。

记 \(M_B(n)=\sum_{b|n,\ b\le B}\mu(b)\)。对 \(i=1,2\) 令 \(R_i\) 为 \(G,H\) 各自真实倍区间尺度，\(W_0\) 为 \(w\) 的真实尺度。取足够大的固定 \(K=K(J)\)，端点取整数部分并加无害常因子，
\[
 B_i=L^K\max(1,R_i/X_{\rm sc}),\qquad
 B_0=L^K\max(1,W_0/Y_{\rm sc}).
                                                                    \tag{2041′}
\]
用 1/2 乘**全部两个顺序**且都满足原 \(X_*\) 约束的有序倍框和。恰好 \(G=H\) 的整行按 \(G^2|A-n\ne0\) 的平方尾和自己的负参照另付；原比较只数一次 \(G<H\)。固定真实 \(P\) 后，\(\omega(jP)\) 留在 \(j\) 的表，最后支付 \(1/P\)。则对每一共同 \(|\omega|\le1\)，有
\[
 \sum_e\omega(e){\cal C}(e)=
 \frac12\sum \frac{\omega(jP)}P M_{B_0}(w)M_{B_1}(G)M_{B_2}(H)
       R_{z_0}(X')\,{\cal W}\,
       \mathfrak d_{j w G H}(X' U_0;A)+O_*,
 \qquad R_{z_0}(a)=1_{P^-(a)>z_0}.                                 \tag{2042′}
\]
\(w,G,H\) 此时是**独立的整数变量**（仍有真实乘积与位置窗），不是高维原 Kloosterman 的三个独立相位。新右系数中**没有一枚需要继续筛为素数**，也未把三个非可分的原角色相乘。下文证明 (2042′)，然后在其自身的算术参照上证明可去掉的整导子。

### 1. 在同一物理差中按位取得三个自由列

先用 (2037′) 的原 \(X\) 真素表，不带 (2040′) 这一额外交；用 (2029′) §1 在该表**重做** \(1_{{\cal R}_\gamma(w)}\leftrightarrow M_{\lfloor A^{.0200}\rfloor}(w)\)：所有 \(GH\) 约束是整个 \(V'\) 自己的标签或对已定 \(X_*\) 盒的比较；上述首达、两/三素 \(w\) 分列均不拆 \(V'\)。用真 \(X\) 时原未扭或粗 \(X'\) 的低导、共同素修补只会更直接。一次 \(1/P\)、\(\omega(jP)\) 及 \(w/P\) 权不变。与 (2029′) §1 相同的复跑也允许稍后把 \(V'\) 换成从一对整数读回的除数幂表。这是为何新的公式并非旧 \(w\) 筛在另一个乘积上的免费交。

先保持 \(M_{.0200}(w)\)（下标指数在这里指 \(A^{.0200}\) 取整），分别处理 \(G,H\)。令 \(U\) 是待替的一个槽（尺度 \(R\)），\(V_1\) 是另一槽（尺度 \(D\)），所以 \(R D\asymp V_{\rm sc}\)。另一槽可预带任意**只看自身**的除数幂系数；不需要它是素。考虑 \(M_{B_i}(U)-1_{\mathbb P}(U)\)。若某 \(\ell^k\parallel U,\ k\ge2,\ \ell^k>B_i\)，实际命中要求 \(\ell^k|A-n\ne0\)。实区间中正倍数的个数至多 \(O(A/\ell^k)\)，负端有真实倒数倍数，\(\sum_{k\ge2,\ell^k>B_i}\ell^{-k}\ll L^{O(1)}B_i^{-1/2}\)。当 \(B_i\) 仅对数幂时先对 \(\tau(n),\tau(A-n)\) 用固定阶移位矩和 Hölder；单位参照对 \(\tau(jwGH)\) 用调和矩。两种原计数的对数税只依先前的固定次数，不以 \(A^\epsilon/B_i\) 冒充省。在余表，对所有 \(\ell\le B_i\) 的整幂部，若大于 \(B_i\)，由小到大取首次超界整幂前缀 \(b\in(B_i,B_i^2]\)，写 \(U=b t\)；前缀两因子互素，末素排序、\(\sum_{d_1|b,d_2|t,d_1d_2\le B_i}\mu(d_1)\mu(d_2)\) 按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 作右侧有限比较分离。若小部 \(\le B_i\)，\(M_{B_i}\) 恰为小部等于 1；余合数则取其最小真素 \(b>B_i,\ b\ll\sqrt R\)，同一前述平方尾已付。故只须付 \(b t\) 的有位置真表，\(\xi=\log_A b_{\rm sc}\le .0752+o(1)\)。即使两个槽原接近，也先处理当前 \(U\) 的合数修正才换下一槽；不在两个各自净小的谱差上作容斥。

置 \(B=jw,\ \log_A B_{\rm sc}=d+\eta,\ u=\log_A R,\ h_1=\log_A D=v-u\)。只用 \(u\in[x-o(1),v-x+o(1)]\)，实际一端为 \(u\le v/2\)，另端随之决定。下表每格择一个方法，覆盖区间有交时自上而下；区间中未写端点的 \(o(1)\) 由固定重叠吸收。
\[
\begin{array}{c|c|l}
 \xi&\text{真实左短积 / 标素}&\text{公共模；其余模}\\ \hline
 [\log_A B_i+o(1),.0110]&X &t;\ (r_0,s_0)=(B,bV_1)\quad \#307(3)\\
 [.0100,.0400]&XY,\ Y&Bt;\ bV_1\quad \#417(2)\\
 [.0390,.0500]&YZ,\ Y&BtV_1;\ b\quad \#417(2)\\
 [.0480,.0752]&Y&tV_1;\ Bb\quad \#528(1).
\end{array}                                                         \tag{2043′}
\]
第一行 \(F=X_{\rm sc}b_{\rm sc}/R\gg L^K\) 是**真实比**（若 \(b>B_i\) 在 2 倍边界，用相应常数）；不假 \(F\) 一定是幂。先按 (2038′) 的两真 \(t_i=r_{0,i}s_{0,i}\) 处理 \(\Delta=L^{C_0}\) 与共同素、同 \(X\) 及自身两次完整周期。这里公共模从 1 换成实际 \(t\)：共类是 \(t\delta\)，每个 \(X_2\) 库存 \(1+X_{\rm sc}/(t\delta)\)，两类大 \(\delta\) 与同 \(X\) 的移位/调和矩仍是 \(L^{O(1)}(1/F+1/\Delta)\)；本原大筛的高导多项为 \(L^{O(1)}\Delta/F\)，低导用真单 \(X\) 的 S–W。先定 \(\Delta\) 与低导截点，再取 (2041′) 的 \(K\)。\(F\) 对数时这些步骤没有软幂。非零差时 \(X_1,X_2\) 两不同素；固定 \((s_{0,i},\delta)\) 再以 [#532 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 分开两真复合模，保各自单位门。也即有限相的差商是 \((X_1-X_2)/(t\delta)\)，给定非零差和差商才读回 \(t\)，不是放大 \(V_1\) 的另一个层。采用 [#307(2),(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 合数内列；\(\beta=x+d+\eta,\ \sigma=h_1+\xi,\ f=x-u+\xi,\ H_0=2q+f-1\)。按 (2038′) 顺序的六指数上界是
\[
 (-.287450,-.139510,-.013730,-.290180,-.189025,-.024890)+o(1) ,
\]
第五数更精确为 \(-.18902499\ldots\)。其余三行不改固定幂输入。[#417(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的四个端门和混合费以及末行 [#528(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 三门和混合费分别是
\[
 \begin{array}{c|rrrrr}
 XY&-.007200&-.021595&-.01009375&-.009490&-.0996475\\
 YZ&-.026250&-.021950&-.010250&-.009625&-.099850\\
 Y&-.007765&-.017140&-.039170&-.103285&
 \end{array}
\]
这些界放宽到 \(u=x,v-x,v/2\) 及原各独立端即得。另一槽的大素或含幂整数都不是左 S–W 源，故可推两次。

最后降 \(w\) 的截点，只估 \(\sum_{B_0<b\le A^{.0200},\,b|w}\mu(b)\)，在原 \(w=b t\) 表以 \(U=Y,\ell=t,\) 内列 \(j bGH\)。\(F=Y_{\rm sc} b/W_0\gg L^K\)；首轮对数处理同前，真单素 \(Y\) 与任意一个内整数的 [#528 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 给 \((2H_0-\sigma,3H_0-2y,1.5(q+f)-1,H_0-\sigma)\le(-.032095,-.084035,-.1257175,-.177450)+o(1)\)。实 \(T_+\) 与 \(G,H\) 的位置条件仍仅依倍框，\(\omega(jP)\) 留在 \(jbGH\)。在 \(R=GH,\ S=jw\) 各自的除数表上重用 (2036′)，使 \(X\) 变为 \(R_{z_0}(X')\)，得 (2042′)。以上三次比较针对真实 \({\cal C}\) 而非对同一高频标签作三种事后选择。

### 2. 精确换边；前后两个真实单位参照逐框相等至小误

取 \(a|X'\) 为 \(R_{z_0}\) 的有限容斥项；如取到 \(k_0=\lceil C_J\log L\rceil\) 阶，Brun 尾逐真实 \(X'\) 的大小至多 \(2^{-k_0}3^{\omega(X')}\)，因 \(\binom{\omega}{k_0}2^{k_0}\le3^\omega\)。在真项/参照各用原移位/调和矩可得 \(O_*\)，且 \(a\le z_0^{k_0}=A^{o(1)}\)，不需把 \(\tau(A)\) 乘到此对数尾前。写 \(X'=a s,\ w=b_0 r_0,\ G=b_1 r_1,\ H=b_2 r_2\)，
\[
 D=j b_0 b_1 b_2,\quad Q=a Y Z T,\quad \rho=r_0r_1r_2,\quad
 Qs+D\rho k=A,\qquad
 D\le A^{.002905+o(1)},\quad (Q D,A)=(Q,D)=1.                         \tag{2044′}
\]
前两个 \(b_i\) 或 \(j\) 可共因，\(D\) 是乘积非最小公倍数。\(\log_A(b_1 b_2)\le(v-2x)_++o(1)\)，这里用非空的真两槽均 \(\ge X_{\rm sc}/L^{C_J}\)；\(\gamma+\log_A b_0\le\max(\gamma,d+\eta-y)+o(1)\)。前者 \(\le .000285\)，后者 \(\le .002620\)。若 \(Q,D\) 非互素，两原项在 \((QD,A)=1\) 上均零；\(\rho\) 同 \(A Q\) 的冲突亦如此，原 \((r_i,A)=1\) 仍保。

正样本换边就是 (2044′) 的整数等式；此处 \(k\) 是原等式唯一的正商，范围从原 \(A-n\asymp_{\log}A\) 读，不增添角色门。因 \((D\rho,A)=1\)，真命中上 \((Qs,A)=1\) 等价于 \((k,A)=1\)。负样本比较须另证。固定 \(Q,D,\rho\) 与全部外标签，原负项为
\[
 \frac1{\phi(D\rho)}\sum_{(s,A D\rho)=1}W(s),\qquad
 \text{新负项为 }\quad
 \frac1{\phi(Q)}\sum_{(k,A Q)=1}
      W\!\left(\frac{A-D\rho k}{Q}\right).
                                                                    \tag{2045′}
\]
\(W\) 保原正尺度、全部实窗与两对数，不是非单位 \(k\) 的空延拓。按一次部分和或独立带界的光滑逼近，两项的积分恰同为 \(\phi(A)/(A D\rho)\int W(s)\,ds\)，因为换元雅可比 \(Q/(D\rho)\)。原两方相对各自的无权人口分别费 \(A^{o(1)}a/X_{\rm sc}\) 与 \(A^{o(1)}/K_4\)，\(K_4\asymp_{\log} A/(D\rho_{\rm sc})=A^{1-q+o(1)}\)；两类 Ramanujan/容斥非均值均已各自重付。此处允许 \(A^{o(1)}\) 因 \(s,k\) 都是真幂长；不在 §1 的 \(1/F\) 前这样用。负项的 \((Q,D\rho)=1\) 一直在，不能用两个假独立泊松密度。

因此在 (2042′) 同一个 \(P^{-1}\) 外表、各 \(\mu(a),\mu(b_i)\) 和有序框的 \(1/2\) 上，修正 \({\cal C}\) 等于另一真实差的原和至 \(O_*\)：
\[
 \sum_{\substack{r_0,r_1,r_2,k\ge1\\(r_0r_1r_2 k,A)=1}}
 \widetilde W(r_0,r_1,r_2,k)\,
 \left[1_{D r_0r_1r_2 k\equiv A\bmod Q}
       -\frac{1_{(D r_0r_1r_2 k,Q)=1}}{\phi(Q)}\right].
                                                                    \tag{2046′}
\]
物理地址 \(s=(A-D r_0r_1r_2 k)/Q\) 只在新真样本强制为整数；对新参照和 Fourier 展开要在此**实**地址评价同一 \(\widetilde W\)。四轴尺度满足（所有端允许对数因子）
\[
 N_0=W_0/b_0\ge A^{.259645-o(1)},\quad
 N_1N_2=(R_1/b_1)(R_2/b_2)\ge A^{.299900-o(1)},\quad
 N_3=K_4\ge A^{.437500-o(1)},\quad
 N_0N_1N_2N_3\asymp_{\log} A/D .
\]
例如 \(W_0\) 的最小指数是 \(.199815+.06245-.00262=.259645\)，不是强设 \(w>Y\)。

### 3. 同一物理差中付完 \(f\le A^{.4770}\) 的全部乘性导子

为使“同一父”的含义确切，先在**未裁的** (2042′)–(2046′) 上按原相对 \(L^{-C}\) 宽的取样作光滑肩。真边及它自己的单位参照分别付窄边：如 \(wGH/P\) 端先固定 \(P\)，\(wGH\) 是 \(A-n\ne0\) 的真实除数，处于长 \(\asymp wGH L^{-C}\) 的窗；以 \(A/(wGH)\) 计整倍数后用固定阶移位矩。\(GH,w,G,H,X'\) 的单槽同理，左端对 \(n\) 本身计；同侧两因子次序先留两实际因子，乘积整除自身母整数，有真乘积小于 \(A\)，相等的大素平方另付。参照改用相同标签的调和矩。此前 \(G,H\) 的排序已经用两种顺序对称掉。外 \(j,P\) 可原样留硬，它们将在下方固定。这样允许在四个实轴上作 Fourier/Mellin 分离；\(A/(A-D\rho k)\ll L^C\) 及实尺度下界保证所需有限次混合导数、模式加权一范均为 \(L^{O(1)}\)。这是**先在原正负两项付肩**，不是声称行内高频、锐肩可任意施于下面的低导估计。也可以从一开始就用这些具体光滑帽定义新的比较父。

在 (2046′) 用 \(Q\) 的单位角色；主角色恰抵其**自己的**负参照。令 \(f|Q\) 是本原导子，对每个 \(f>1\) 用 \(\chi^*\) 记本原角色，\(\chi_Q\) 是其在 \(Q\) 的零延拓。该页系数是 \(\chi^*(D)\overline{\chi^*(A)}/\phi(Q)\)，对每一真外行可固定或后乘任意至多 1 的 \(\chi^*\)-系数。在一组分离实模式中，四轴之和是 \(\prod_{i=0}^3 S_i(\chi^*)\)，每个 \(S_i\) 保原 \((r_i,AQ)=1\)（\(r_3=k\)）以及实帽。最长钟上的 Pólya–Vinogradov 经本原 Gauss 完成（见 [Montgomery–Vaughan, Mean values of character sums, §1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9372DCDEE648FF605F66A10314977F5F/S0008414X00012116a.pdf)）给
\[
 |S_3(\chi^*)|\ll A^{o(1)}\sqrt f .
\]
确切地先以 Möbius 展开 \((k,AQ)=1\)：每个 \(d|{\rm rad}(AQ)\) 在真 \(d\)-倍数上付统一于实际端点的本原区间界 \(O(\sqrt f\log(2f))\)；若 \((d,f)>1\) 该项为零。实权按有界变差积分，单 Mellin 模式的 \(1+|\tau|\) 在前述共包内；不许逐 \(\chi\) 重新选高实相。\(\tau(AQ)\ll A^{o(1)}\) 在固定幂余下无碍。另三轴的 \(AQ\) 孔**毋须去掉**。把 \(r_1r_2\) 合为一列 \(c_m\)，有 \(|c_m|\le\tau(m)\) 乘固定对数权；\(r_0\) 自成一列。同一个 \(f\) 上完整角色正交给 \(\sum_{\chi\bmod f}|\sum_{n\asymp N}c_n\chi(n)|^2\ll (f+N)\sum |c_n|^2\)，因为每个剩余类只有 \(O(1+N/f)\) 个整数（常数倍宽）。两份二能各自非负可补全，**不**把 \(r_1,r_2\) 当任意独立的角色。因此每个 \(f>1\) 的绝对角色和相对其原人口 \(N_0N_1N_2N_3/\phi(Q)\) 至多
\[
 A^{o(1)}\frac{\sqrt f}{N_3}
       \sqrt{(1+f/N_0)(1+f/(N_1N_2))}.                               \tag{2047′}
\]
个别 Fourier/Mellin 帽的有限阶常数皆由同一外实包合，\(\tau(Q)=A^{o(1)}\) 后合全 \(f|Q\)。这里不用全 \(A\) 平均。本物理归一求和确至多 \(A^{1+o(1)}\)：\(N_0N_1N_2N_3\ll_{\log} A/(j b_0 b_1 b_2)\)，\(1/\phi(Q)\ll A^{o(1)}/(a YZT)\)，所有可变标签 \(j,P,b_i,a,Y,Z,T\) 在该界中都只有一次相应调和和（\(P\) 用真正的 \(1/P\)），不是对每个标签先付 \(A\)。

(2047′) 单调随 \(f\) 增，\(\log_A f\le .4770\) 时三项合计至多
\[
 -.437500+.238500+\tfrac12(.4770-.259645+.4770-.299900)
       =-.0017725 .
\]
\(a\le A^{o(1)}\)，而 \(Q=a YZT\) 的原名素都大于 \(A^{.13937-o(1)}\)，与 \(a\) 不交，重合真大素的平方已在原位付。故在 (2029′) 的两份差中，可取**同一个**只余大导的有号量
\[
 \sum_e\big(\,|J^{(3)}_{010}(e)-G_D^+(e)-{\cal C}_{\rm hi}(e)|
           +|E^{(3)}_{000}(e)-G_D^-(e)+{\cal C}_{\rm hi}(e)|\,\big)=O_*,
 \qquad {\cal C}_{\rm hi}=(2046′)\big|_{\,f>A^{.4770}}
                                                                    \tag{2048′}
\]
（含全部外记录与其权）。余导子必须同时含原三个整块 \(Y,Z,T\) 中至少两块的所有素：四左槽 \(T\) 单枚时，8 种命名子集剩 \(YZ,YT,ZT,YZT\) 四种；五左槽 \(T=T_-T_+\) 时 16 种剩 \(YZ,\ YZT_-,\ YZT_+,\ YT_-T_+,\ ZT_-T_+,\ YZT_-T_+\) 六种。每一子集还可同含 \(a\) 的导子。**这只是两父真实差 \({\cal C}\) 的新四钟**，不是两原父的普通中心都等于零；尤其 \(I_1\) 的普通 \(1_{P|w}-1/P\) 完整项、以及本次高导 \({\cal C}_{\rm hi}\) 仍未得 \(O_*\)。

---

## I‑56：原普通差及平衡修正的同一个反向角色表；原 Möbius 权下整消两个两组大导子

固定 (2036′)–(2040′) 的充分大偶数 \(A\) 及原真四/五左、真实 \(e=jP\) 格。沿用原文书面估计，\(L=\log(2A)\)，\(O_*=O_J(AL^{-J})\) 对每个固定 \(J\)。设 \(q_b=\pi+\eta,\ v=\pi-d,\ s=d+\eta-\gamma\)，各尺度仍有原上下限。这里**保**真实的 \(w\in{\cal R}_\gamma\) 及 \(V'\) 的素数构造，不是把 (2048′) 的三整数 Möbius 表与下面的导子投影相交。我们重新处理**原普通 \(1_{P|w}-1/P\) 的两项各自**，以及与它同框但不相同的修正。用三份系数表
\[
 B_{\rm div}=\omega(jP)1_{P|w}I_1,\qquad
 B_{\rm av}=\omega(jP)P^{-1}I_1,\qquad
 B_{\rm pair}=\omega(jP)P^{-1}I_2 .                                  \tag{2049′}
\]
\(I_1\) 指 \(V'\) 一真素，\(I_2\) 指 \(V'=GH,\ G<H\) 两不同真素及 (2031′) 的原尺度门。正端 \(P|w\) 上恰 \(w=PD\)，\(D\) 为原编号 5 真素；不另乘 \(P^{-1}\)。原指定 \(\log(n/a_{\rm left})\)、原 \(\log((w/P)V')\)、\(w/P,(w/P)V',jP\) 等双侧窗和全部原秩均保。对每张表分别记物理和为 \(\mathscr S(B)=\sum B\,{\cal W}\mathfrak d_{j w V'}(XYZT;A)\)，仍含左、右原单位门。则 (2037′) 给
\[
 G_D^+=\mathscr S(B_{\rm av}),\quad G_D^-=\mathscr S(B_{\rm div})-\mathscr S(B_{\rm av}),\quad
 J^{(3)}_{010}=\mathscr S(B_{\rm av})+\mathscr S(B_{\rm pair}),\quad
 E^{(3)}_{000}=\mathscr S(B_{\rm div})-\mathscr S(B_{\rm av})-\mathscr S(B_{\rm pair})
                                                                        \tag{2050′}
\]
各至 \(O_*\)，左边均指以共同 \(\omega\) 测试的真实和。尤其 \(\mathscr S(B_{\rm div})\) 是两份原单自由状态的和，而非一个预先乘过 \(1/P\) 的稀表。下面结论在这三个原物理来源一个接一个重做。可以先仅保 \(T_{\rm sc}\le V'_{\rm sc}L^{C_0}\) 的**整倍格**：其补按 (2015′)–(2020′),(2031′) 在该完整物理来源重新付，不从某个已剪角色子集删。具体先用 (2036′) 放粗 \(X'\)，大整部先按 (2017′) 在 \(R=V',S=jw\) 各自付；其余 \(X'=b\rho\) 上 (2019′) 的 \(bT_{\rm sc}/V'_{\rm sc}\) 至少 \(T_{\rm sc}/V'_{\rm sc}\)，故整补格空。\(B_{\rm div}\) 仍把 \(j,P,D\) 同归 \(S\)，另两臂定 \(P\) 后还 \(1/P\)。\(I_2\) 的两素同归 \(R\)，\(T_+\) 和 \(G\) 的比较先取真独立盒。\(C_0\) 只依要求精度。从现在起取这个共同的整格入口；无须给 \(Y/w\) 加任何来自旧估计的门。

### 1. 保留真素的反向父，及其每个 \(f\le A^{.4770}\) 的绝对估计

在每个保留格再次用 (2036′) 将真 \(X\) 换为原 \(R_{z_0}(X')\)，\(z_0=\exp[L/\log^2(2L)]\)。按 (2044′),(2045′) 在此表自身展开 \(a|X'\) 的有限 Brun，\(\mu(a)\)、\(P^+(a)\le z_0,\ \omega(a)\le C\log L,\ a=A^{o(1)}\)。尾先在真实移位/调和矩上用 \(2^{-C\log L}3^{\omega(X')}\) 付，不以小幂乘负对数。写
\[
 Q=aYZT,\quad n_*=jwV' k,\quad Qs'=A-n_*,\qquad X'=a s'.
\]
给定 \(Q,j,w,V'\)，正样本为这同一整式；真负参照 \(1/\phi(jwV')\) 在 \(s'\) 和新负参照 \(1/\phi(Q)\) 在 \(k\) 分别容斥，均得到 \(\phi(A)/(A jwV')\int W(s')\,ds'\)，两真实误差相对 \(A^{o(1)}a/X_{\rm sc}\) 和 \(A^{o(1)}/K\)，\(K\asymp_{\log} A^{1-q_b}\)。条件 \((Q,jwV')=1\) 不靠近似：有交时原两项为零，新表的本模零延拓也为零；命中时 \((s',A)=1\iff(k,A)=1\)。不另加 \(k\) 与 \(jwV'\) 互素。于是可以取一张指定的共同光滑实父，
\[
 \mathscr S(B)=\sum \mu(a)B\,\widetilde W\,
      1_{(jwV' k,A)=1}\mathfrak d_Q(jwV' k;A)+O_* .                    \tag{2051′}
\]
新参照上 \(s'\) 不必是整数，\(\widetilde W\) 在**实** \(X'=(A-n_*)/(YZT)\) 处取值，并非删去 \(Q\nmid A-n_*\) 的行。原大素与 \(a\) 互素；不同原左位置若同素，须先在原表以其平方整除 \(n\) 的真实尾及本身参照去（分离后重新相撞者在指定单位门归零或按同等尾还）。

为明确此处的投影在哪个实父上：所有影响现名真素或完整 \(k\) 的实窗先在**未投影**相应物理和以相对 \(L^{-C}\) 的光滑肩替代，包括 (1992′),(1999′) 中各 \(g|w\) 的 \(jg\) 与两固定阈的比较。每个这样的 \(g,jg,w,V'\) 或其原右乘积，是原非零 \(A-n\) 的真除数，变动肩的倒数和为 \(O(L^{-C}+A^{-.056+o(1)})\)（涉及外 \(P\) 的比，\(1/P\) 端先固定 \(P\)，\(P|w\) 端从真实 \(w=PD\) 取其实际因子）。左槽、\(n,A-n\) 端在其真实物理整数上计，次序边先按有界个实际大素的位置处理。带重复平方的素另付。关联除数权用 Hölder 和原移位高矩，单位项用原调和高矩，各可取任意负对数；极小的 \(j\) 本身可留整列。\(jP\) 在 \(P\) 固定时仍可保 \(j\) 原区间，在正端取 \(jP\) 真实除数长窗。缓冲后的实 Fourier/Mellin 模式及所需有限阶加权一范为 \(L^{O(1)}\)，因为 \(A/(A-n_*)\ll L^{O(1)}\)。需要素数 S–W 时，实模式按有界变差在真正的素数子区间分部求和，不用任意相位套 SW。这一共同光滑父的估计不声明锐边上任意事后截角色都自动享同界。

写 \(f|Q\) 为一个由 \(Q\) 的角色所诱导的本原导子；主角色已精确抵自身参照。保三张表的所有 \(AQ\) 孔。固定 \(a,Y,Z,T,j\)，在两 \(1/P\) 表再固定 \(P\)，在 \(B_{\rm div}\) **不固定 \(P\)**：每个单一 \(w=PD\) 只有一个候选 \(P\)（真实 \(D\) 和 \(P\) 尺度分离），所以权 \(\omega(jP)\) 及 \(P\) 的实模式是这张 \(w\) 列自身的有界系数。即使 \(\omega(jP)\) 不可分也没有另一次 \(P\) 人口。\(V'\) 列为一枚真素或 \(GH\) 合积的有界表示；实际 \(P\) 和 \(V'\) 的原物理不等号先按上述实模式分离，在 \(P|w\) 端不让这个记号改变最长整 \(k\) 的权。

对 \(k\) 的固定模式同 (2047′) 用本原 Gauss 的 Pólya–Vinogradov（先还 \((k,AQ)=1\) 的除数，再作分部），每个 \(\chi^*\ne1\) 花 \(A^{o(1)}\sqrt f\)。另两真列 \(w,V'\) 用同一个模 \(f\) 的角色二范分别走完整正交：原非单位点仍为零，每种求和 \(\sum_\chi|\sum_{n\asymp H}c_n\chi(n)|^2\ll(f+H)\sum|c_n|^2\)。相对自身人口 \(W_{\rm sc}V_{\rm sc}K/\phi(Q)\) 的比为
\[
 A^{o(1)}\frac{\sqrt f}{K}
     \sqrt{(1+f/W_{\rm sc})(1+f/V_{\rm sc})},\qquad
 \log_A(W_{\rm sc},V_{\rm sc},K)\ \ge\ (.259645,.299890,.437500)-o(1).
                                                                        \tag{2052′}
\]
所有外 \(j,a,Y,Z,T\) 的权在这份人口中是调和（\(W_{\rm sc}V_{\rm sc}K\ll_{\log} A/j\)）；另两表的 \(P\) 也只有一次真 \(1/P\)。合 \(f|Q\) 前可把角色乘任意模一值。因此 (2051′) 三张实际表在 \(1<f\le A^{.4770}\) 的绝对角色和均 \(\ll A^{1-.0017675+o(1)}\)，与 (2048′) 不是同一张已剪的表。

### 2. 全部 \(aYZ\) 页及有实间距的 \(aYT\) 页

记 \(\Pi_M\) 为 (2051′) 中**全体** \(f\mid aM,\ f>1\) 的角色页，无额外乘子；这里 \(M=YZ\) 或 \(YT\)，\(H=(YZT)/M\)。由 \((H,aM)=1\)，每个真实外行上，原 \(1/\phi(Q)\) 圈按角色正交、还原零延拓后恰为
\[
   \Pi_M:\qquad
   \frac{1_{(n_*,H)=1}}{\phi(H)}\ \mathfrak d_{aM}(n_*;A).
                                                                        \tag{2053′}
\]
这是有号整页的物理重组，不是逐 \(\chi^*\) 的省。\(H=T\) 可为两枚素的积，\(1/\phi(H)\) 为其真实权而不是免费固定一级。外固定 \(H\) 后只收调和；其单位门分给本次两列，尤其原 \(V'=T\) 的冲突不增一条非单位样本。由 (2053′) 归还 \(Y,Z,T\) 的真实位置及对应模式后，以下各行均是同一个新表的真实有号差。

先取 \(M=YZ\)，\(U=V'\) 为真短输入，\(\ell=aZ\) 为公共模，\(s_{\rm in}=Y\)，补列 \(m=j w k\)。直接用 [#528(1),(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md)：记 \(\nu=\log_A U_{\rm sc},\sigma=\log_A(s_{\rm in})_{\rm sc},q_M=\log_A(aM)_{\rm sc}, F=U_{\rm sc}/\ell_{\rm sc},f_0=\log_AF,h=2q_M+f_0-1\)。\(\ell=aZ\) 从自身因子读 Brun 的 \(\mu(a)\)、\(Z\) 的真标签，不对每个 \(a\le A^{o(1)}\) 付一次 \(O_*\)。\(m\) 先合所有其 \(j,w,k\) 以及 \(P|w\) 端的 \(P,D\)，权有固定除数幂包络；\(1/P\) 端仅在 \(P\) 固定后这样合，外有真倒数。在 #528 的小导子向一枚真 \(V'\) 素作 SW；有两枚时定其一，另一保实际低变差实窗，\(G,H\ge A^{.14995-o(1)}\)，共有素的缺孔和其有界表示不变。用原四/五槽范围，\((-\!f_0,\,2h-\sigma,\,3h-2\nu,\,1.5(q_M+f_0)-1)\) 依次至多
\[
 (-.009840,-.039380,-.269365,-.1596475)+o(1).                         \tag{2054′}
\]
\(q_M\in[.54990,.55010]+o(1)\)。故 \(\Pi_{YZ}\mathscr S(B)=O_*\) 对三张表和**每个 \(\omega(jP)\)** 同时成立。

\(M=YT\) 时固定 \(H=Z\)，每个 \(a\) 这次并入**内模**，以免把真实的对数间距 \(F\) 除去 \(a\)。以下只在相同的整格先后采用适用行：
\[
\begin{array}{c|ccc|rrr}
 \text{前提}&U&\ell&s_{\rm in}&2h-\sigma&3h-2\nu&1.5(q_M+f_0)-1\\ \hline
 V'_{\rm sc}/T_{\rm sc}\ge L^{C_1}&V'&T&aY&-.019380&-.239365&-.1596475\\
 W_{\rm sc}/Y_{\rm sc}\ge L^{C_1}&w&Y&aT&-.054630&-.156990&-.156085
\end{array}                                                           \tag{2055′}
\]
第一行三表全可用，对任意 \(\omega(jP)\)。第二行两 \(1/P\) 表可对任意 \(\omega\) 用：固定 \(P\) 后 \(\omega(jP)\) 只见 \(j\)，留在 \(m=jV'k\)。正表 \(P|w\) 在该行先限 \(\omega(jP)=\omega_0(j)\omega_1(P)\)；\(\omega_1(P)\) 给较小真素，SW 用 \(D=w/P\) 而不碰它。实际所需的 \(-\mu(j)\) 当然合此制。其余实肩如 §1，依赖 \(j\) 和 \(w\) 的真素因子的 (1992′),(1999′) 各次判别用共同的有界变化实帽，不把模一高选择给所需 SW 的素。\(w\) 的每个真素均 \(\ge A^{.057-o(1)}\)，\(f_0\le.002610+o(1)\)；若 \(w\) 合数则先固定另一真素，剩下一枚有未扭素数区间。#528 原完整周期、大 \(\delta\)、同 \(U\) 及诱导补孔用原两份自己的位移/调和矩；\(F\ge L^{C_1}\) 只在此层用 \(L^{O(1)}(1/F+1/\Delta)\)、本原大筛 \(L^{O(1)}(N^2/L^{C_2}+N\ell_{\rm sc}\Delta)\)，先选 \(\Delta=L^{C'}\)、\(C_2\)，再取 \(C_1\)。诱导真除数最小固定幂可由 .1336 换为 .056，非零差的两个 \(U_i\) 要是共享素则须除 \(g_0=(U_1-U_2)/(\ell\delta)\ll F\)，故不可能。剩余真合数内模的零/非零频率与本原四矩用 #528 §§2–3，分别为 \(H_0^2/S,H_0^3/N^2\)，有上表固定幂余。第一行同理，且原 \(T=T_-T_+\) 整作一个公共模，不给每个素分别凑一份 \(F\)。

### 3. 原 \(\mu(jP)\) 在两个真实接触面仍能支付整个 \(aYT\) 页

取真正 \(\omega(jP)=\mu(jP)=-\mu(j)\)，不再声称此节给逐 \(e\) 的一范。前述完整物理行先保 \(T_{\rm sc}\le L^{C_0}V'_{\rm sc}\)。若 (2055′) 两行都不取，则 \(V'_{\rm sc}\le T_{\rm sc}L^{C_1}\) 且 \(W_{\rm sc}\le Y_{\rm sc}L^{C_1}\)。真实源的 \(jWV'\asymp_{\log} A^{q_b}\) 给
\[
  j_{\rm sc}\gg A^{.00230} L^{-O(1)},\qquad
  \frac{V'_{\rm sc}}{T_{\rm sc}}\in[L^{-C_0},L^{C_1}],\qquad
  j\le A^{.00262+o(1)}.                                                  \tag{2056′}
\]
须用真实几何倍格的这条下界，而非假设短 \(j\) 的 Möbius 函数在任意进程有相消。若 (2056′) 为空则无项。

先去 \(P^+(j)\le z_0\)。Rankin 在 \(1/\log z_0\) 给
\[
 \sum_{\substack{j\ \text{满足 (2056′)}\\P^+(j)\le z_0}}\frac1j
 \le \exp[-(.00230-o(1))(\log(2L))^2]
        \prod_{\rho\le z_0}(1-\rho^{-1+1/\log z_0})^{-1}
 \ll L^{O(1)}\exp[-.0022(\log(2L))^2] .
\]
乘积界只用真素的 Mertens 上界和 \(\rho^{1/\log z_0}\le e\)。在 (2053′) 自身非零真样本，\(j|n_*\)、\(aYT|A-n_*\ne0\)，各实标签由这两真整数的除数以固定次高矩支配。先按 \(1_{j|n_*}\) 对该稀和用 Hölder（每 \(n_*\) 的 \(j\) 重数以 \(\tau(n_*)\) 收），另定 \(Z\) 带实际 \(1/\phi(Z)\)；两个 \(1/P\) 端固定 \(P\) 后才还编号，正端 \(P\) 依真 \(w\) 一次读回。中心以 \(1/\phi(aYT)\) 和 \(j|n_*\) 的对应调和计数。故删去平滑 \(j\) 为 \(O_*\)，没有用 \(A^\epsilon\) 乘 Rankin 票。

剩下在真 \(\mu(j)\ne0\) 上唯一写 \(j=c r,\ r=P^+(j)>z_0\) 真素，\(P^+(c)<r,\ \mu(jP)=+\mu(c)\)。用第三行
\[
 U=r V',\qquad m=c w k,\qquad \ell=T,\qquad s_{\rm in}=aY,\qquad
 F=\frac{r_{\rm sc}V'_{\rm sc}}{T_{\rm sc}}\gg z_0/L^{O(1)} .
\]
\(P^+(c)<r\) 的真实整数序位门在 \(c,r\) 间用 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的有限 Fourier 作对数一范分离，只在小素 \(r\) 或 \(c\) 生模式；\(\mu(c)\) 真在补列，SW 素来自 \(V'\)，不受高扭。关涉 \(j g\)（\(g|w\)）的 (1992′),(1999′) 肩或比较至多在 \(r\) 上产生模式，不对 \(V'\) 添未知符号。\(B_{\rm div}\) 在 \(m=cwk\) 里从真实 \(w=PD\) 读整 \(P\)；\(jP=crP\) 的实门按 §1 再分离，但**不能**把任意 \(\omega(crP)\) 当这三列的独立乘子。小素 \(r\) 是 \(U\) 中唯一可在 \(A^{.00262+o(1)}\) 以下者，所余 \(V'\) 实际一或两素，因此 \(\alpha_U\) 有界重、全体素均 \(>z_0\)。

补写此处 (2055′) 的短列论证：\(\nu=v+\log_A r_{\rm sc},\ f_0=\nu-t\le.002855+o(1)\)，三份真实后段指数分别
\[
     (2h-\sigma,\ 3h-2\nu,\ 1.5(q_M+f_0)-1)
          \le (-.014140,-.236745,-.1557175)+o(1).                       \tag{2057′}
\]
即便 \(r\) 仅次幂，#528 的第一次方差也可按 (2017′),(2019′) 的实际 \(z_0\)-粗短积做。小 \(\delta\) 去属实诱导/自身素孔：短积各自计数一于有界表示，\(d|U,d>1\Rightarrow d>z_0\)，被迫倍数用实际 \(N/d\)（或加 1）连同每现场类 \(1+F/\delta\)；需要合 \(d>z_0\) 时用实际加权整数均方 \(\sum_{d>z_0}L^{O(1)}d^{-1}[(N/d)^2+(N/d)(\ell_{\rm sc}\Delta/d)]\)，不把 \(A^{o(1)}\) 乘 \(z_0^{-1}\)。两不同短积若共享 \(b>z_0\)，还其完整正负中心后，真相容要求 \(U_2=U_1\bmod\ell\delta,\ b|U_2,\ (b,\ell\delta)=1\)，真实人口 \(1+O(F/(b\delta))\)。先对两份 \(\tau(A-mU_i)\) 取对称的原移位矩，才合这种 \(b|U_1\)（每个 \(U_1\) 最多三枚），花 \(L^{O(1)}(1/F+1/z_0)\)。同积、大 gcd 及低本原中心依上节；固定 \(r\) 与必要时 \(V'\) 的另一枚真素后向未扭的长素作 S–W，其可变实权仅需对数次变差。\(\delta\) 和低导的全部对数常数选好后，\(F\gg z_0/L^{O(1)}\) 足用。在余下互素的 \(U_1,U_2\) 上 #528 真地址的 \(g_0/U_2\) 既约且 \(FN< N (aY)_{\rm sc}/\delta\) 有固定幂，允许 \(aY\) 合数，(2057′) 给原四矩和两混；本原输入从未冒称每个 \(U\) 是素数。由此在同一 \(\Pi_{YT}\) 的两接触剩格也得 \(O_*\)。

最后 \(\Pi_{YZ}\Pi_{YT}=\Pi_Y\)，交仅 \(f|aY<A^{.261}\)，与低导修补同在按 (2052′) 有绝对界的**这一个**角色父。于是三张 (2049′) 表的真原 Möbius 有号量各可取
\[
 \mathscr S(B)=
  (2051′)\Bigm|_{\ f>A^{.4770},\ f\nmid aYZ,\ f\nmid aYT}+O_* .
                                                                         \tag{2058′}
\]
当 \(T\) 单素，余命名来源只有 \(ZT,YZT\) 两种（不计次幂尺度 \(a\) 的导子）；当 \(T=T_-T_+\) 则为 \(YZT_-,YZT_+,ZT_-T_+,YZT_-T_+\) 四种。此处每一个还含本身全部有号本原和。对任意整 \(\omega(e)\)，则不取 (2056′)–(2058′) 的 Möbius 专用一步：三表均可删完整 \(aYZ\) 和 (2052′) 低部，并可按 (2055′) 的实际权限逐**整倍格**删 \(aYT\)；一般只减到三/五个高来源。已分别处置的是真 \(P|w\) 与 \(P^{-1}\) 的同模负参考，不是正性推得两个原普通主项都小。尤其 \(ZT\) 与含三组的普通满波、冻结命题仍开。
