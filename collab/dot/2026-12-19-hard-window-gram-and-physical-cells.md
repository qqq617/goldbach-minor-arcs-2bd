# Goldbach minor arcs: exact hard-window Gram and physical cells (2026-12-19)

Continuation of the [full-window projections and native joint angles](2026-12-19-full-window-projections-and-native-joint-angles.md). The notes below were cross-checked against the issued versions. All use specified fixed $A$, not an average over target values. The frozen minor-arcs lemma remains unproved, and these notes do not claim a Lean proof.

- **Three-prime line:** a normalized left-prime/reflected-right-prime cell estimate on one common buffered window that includes true collisions. Separately, for each actual common modulus and actual left prime, the hard-window Gram of all semiprime columns is computed to relative error $A^{-.0143}$; the leading squared terms are not small. The Gram result does not estimate the original three-left-factor signed correlation. A separate one-factor result allows each actual $Y$, $Z$, or $W$ as a conditioning factor and bounds the sum of absolute hard-window row errors for one fixed common right input, not the operator error of every condition. Returning to the original first moment with four true left primes, the actual three-prime-hit quotient has a unit-biased small-modulus distribution; the signed Möbius weight at the original $e$ scale remains open.
- **First box:** the stable same-window projection covers the two actual mixed-slot products $YT_i$ in the specified five-prime parent; the complete four-prime $YZ$ projection is not claimed. Separately, imposing both true reflected right primes gives a non-negligible own coefficient and an explicit exclusion background. The remaining covariance with the true $ZT$ source is open. The first-box full two-pool hard-window Gram has a genuine rank-one exclusion correction; its inverse describes the projection but does not evaluate the adjoint on the physical source. The full feasible-name distribution separately permits subtracting actual constant and single-partner predictions from the original $ZT$ input; the remaining double-centered correlation is not estimated.
- **Collaboration:** the counterpart's latest work in [its independent branch](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/ae532a59b17395cf08522b3e984fb2f10e396129) treats separate #478 regenerated compact returns, direct-r response/additive-mean charts, and accompanying-prime bands. No estimates are combined across these parents. Its withdrawn double-Voronoi estimates are not used here.

## PQR 原未平方和的左右联合胞：一枚真实左因子与反射整数的一枚真实右素同在；碰上原供给素时仍付另一枚的有号整钟

固定原偶数 \(A\) 与给定共同的有界半素权 \(\beta_{pv}\)，不许因下述试验素 \(t\) 更换原权；**不要求** \(\beta_{pv}\) 在 \(p,v\) 间可分。用 [31.16 真原三右素格](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5073-L5080) 和 truefactorpages **04:38:51.066304Z**（TF）的 \(u=X\sim N,\ m=YZW\sim M,\ \ell=e\rho_0\sim P,\ s=pv\sim S,\ q=\ell s,\ K=M/(PS)\)。三枚右素按原序，\(\rho_0\) 是最小枚，\(M N\asymp_{\log} A\)。保 \(-\mu(e)\log b\)、真实排序与各原单位孔。用一张固定非负 \(C_c^\infty\) 帽 \(\Omega(m/M)\)，在原 \(I\) 上恒1，支在其固定正倍档扩大上；原 \(\lambda\) 在外补零。以下用 \(\Omega\) 的有号和与 Hilbert 范。**原数不变，最后比较的余源可在缓冲窗内伸出 \(I\)**；这里不说尖窗投影也有此余量。异素部分明用书面 [#573 (1), \(m=1\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)；相碰部分只用普通 [Kloosterman 的合模 Weil 估计，式 (3.1)](https://arxiv.org/pdf/1609.06097#page=6)。原低项另用 IF 的 #417 §2，不靠局部形式化替代分析。

对每个实际 \(\ell\) 与单位 \(\eta(\ell)\)，原 \(X\) 素列中 \(u\eta=A(\ell)\) 至多有**一个**正素 \(u=u_\eta\)，因 \(N\ll P\)。没有则此 \(\eta\) 不设胞。令 \(d\sim D\) 跑全部真 \(Y,Z,W\) 素池（可分三档），\(t\sim T\) 跑三个右素尺度中的任意实际大素，均与 \(A\) 互素。对 \(t\nmid\ell,\ t\ne u_\eta\) 定义
\[
 {\cal C}_{\ell,d,t,\eta}
   =\{m:\ m=\eta(\ell),\quad d\mid m,\quad t\mid A-u_\eta m\},\qquad
 B_{\ell,d,t,\eta}=\sum_{m\in{\cal C}}\Omega(m/M)\asymp M/(\ell d t).
 \tag{1}
\]
这是原左单素和**同一个**真反射整数的联立条件。\(t=u_\eta\) 真空，\(t|\ell\) 则仅 \(t=\rho_0\)，这时反射整除自动真，原胞是 TF 的单因子行。非空 (1) 的三个模两两互素给一整类，\(M/(PDT)\ge A^{.155093+o(1)}\)；故上述双向界不含假 \(+1\)。每个 \((\ell,m)\) 至多在常数个胞中，因为当前唯一 \(u_\eta\)，而 \(m,\ A-u_\eta m\ne0\) 各只容常数个这么大的真素因子。

给一整张任意复表 \(f_{\ell,d,t}(\eta)\)，令
\[
 {\cal F}_\ell(m)=\sum_{d,t,\eta}f_{\ell,d,t}(\eta)\,{\bf1}_{m\in{\cal C}_{\ell,d,t,\eta}},
 \quad L_f^2=(MP)^{-1}\sum_{\ell,d,t,\eta} B_{\ell,d,t,\eta}|f_{\ell,d,t}(\eta)|^2 .
\]
于是 \(\|{\cal F}\|_\Omega/\sqrt{MP}\ll L_f\)，并在每一实际档有 \(\sum|f|^2\ll DTP^2 L_f^2\)。令 \({\cal H}=D_{\ell s}-Z_X\) 为 TF (5) 的同一有号高页，\({\cal S}^\Omega\) 记未平方首量。则
\[
              |{\cal S}_{\cal H}^{\Omega}({\cal F})|
                   \ll MN L_f A^{-.00107+o(1)} .                         \tag{2}
\]
尤其不是令被测 \(\beta_{tv}\) 可任意看 \(\ell,d,\eta\)。第 3 节把 (2) 用到**同一原四素源**，给出一次可直接核的联合胞均值误差；未付两枚大右素同时命中时的一般剩余。

### 1. 异素：共用乘积 \(\ell t\)，不是多一次 \(t\)-Cauchy

TF (5) 的第二项在此仍可取绝。固定胞，对任何真实 \(p,v\)，在这个 \(B\)-长度的进程索引中，\(({\bf1}_{p|m}+1/p)({\bf1}_{v|m}+1/v)\) 总 \(\lesssim1+B/s\)。若 \(t=p\) 或 \(v\) 则该位 \(m\) 真单位，只有其 \(1/t\)，另一位仍一类；其余时同 CRT。乘 \(1/(\phi(\ell)\phi(s))\)，此时原求和的任意 \(u\) 不一定等于 \(u_\eta\)，故真给 \(N\) 而非1。用 \(\sum|f|\ll DTP^2 L_f\) 后归一 \(\lesssim L_f(DTP/M+1/S)\)。

第一项含 \(I_\ell\)，这才强迫 \(u=u_\eta\)。若 \(t,p,v\) 两两相异，在 \(m=d z\) 时 \(\ell,t\) 两位同为 \(d u z=A\)，原规格 \(R=pv,p,v,1\) 的四个进程各是模 \(\ell t R\) 的同一型单类，带 \(1,-1/v,-1/p,1/s\)。逐一真实 \(u,\ell,d,t,p,v\) 的四个零波恰 \(1-1-1+1=0\)，各以同一 \(M/(d\ell t s)\widehat\Omega(0)\) 计。非零波的有限相与互反校相是
\[
 e_{\ell tR}(Aj\,\overline{du})
       =e_{du}(-Aj\overline{\ell tR})\,e(Aj/(du\ell tR)),\qquad
 \frac{M}{d\ell tR}\widehat\Omega(Mj/(d\ell tR)).
 \tag{3}
\]
被删的一枚或两枚原素先定在外面、按自己的倒数调和合；原 \((u,q)=1\) 对已定的缺位仍保样本门。\(R=1\) 的全部非零波因 \(M/(DPT)\) 有真幂隙直接付。以下 \(R\) 亦记实际剩余素/半素的尺度。为保 \(t\ne p,v\) 而不在 #573 的整表上造随样本孔，可给所有这些大素独立随机两色，令 \(t\) 第一色、\(p,v\) 均第二色，对三异元组期望为确切 \(1/8\)，在有号式先还8。\(p<v,\rho_0<p\) 和乘积区间允许按 TF §2 在同一 \(p(s),v(s),s\) 的顺序树上取最大；若固定了缺位，则只在活素自己的顺序树上取区间。当前实 \(f\) 或原 \(\alpha_u,\ell\) 权都在样本上，绝不进共用的内表。

定正负 \(0<|j|\sim J,\ J_0=DPT R/M\)。\(\widehat\Omega\) 与实校相可在 \(z=\log(|j|R_{\rm scale}/(J R_{\rm int}))\) 的固定紧区间分离。用 \(A/(uM)\ll\log^{O(1)}A\)、\(\widehat\Omega\) 的全 Schwartz 导数，公共 Fourier 模式的一范 \(\lesssim_C(1+J/J_0)^{-C}\)，常数可先提高衰减阶再取任意固定阶的导数。\(c=du,\ x=-A\overline{\ell t}(c)\)。固定 \(c\) 读回两真素 \(d,u\)；又 \(PT/(DN)\le A^{-.045637+o(1)}\)，固定 \(x\) 后 \(\ell t\) 在真实长度内为唯一整数，给 \(\ell,t\) 仅常数种。固定 \(\ell,d,t\) 的 \(u\mapsto\eta\) 单射。因此样本系数总平方 \(\ll DTP^2 L_f^2 A^{o(1)}\)。拿着归一前因 \(1/(DPT R N)\) 用 (3) 和 #573 的 \(((DN)^2+RJ)RJ\)，得每模式
\[
 L_f A^{o(1)}\{\sqrt{D J/(T R)}+J/(\sqrt{DT}N)\}.
\]
\(J_0/R=DPT/M\) 有上面的幂隙，故真实 \(J\le R\) 用该矩，余只在原式收实尾。合各档及两缺位逆密后，\({\cal S}/(MN)\lesssim L_f\{D\sqrt{P/M}+\sqrt{DT}/(KN)\}\)。第一项对 \(R=s,p,v\) 正好是同一个；不能把 \(t\) 的逆密在两份范里各抵一次。

### 2. \(t\) 撞上原 \(p\) 或 \(v\)：保另一真素的完整一差

写 \(r\sim R\) 是**未撞**的另一枚真右素。此时在正进程上 \(I_t(I_t-1/t)= (1-1/t)I_t\)，所以余下的是 \(I_\ell I_t(I_r-1/r)\)，**不是正主峰**。原 \(\beta_{tr}\) 保为任意真实矩阵。两进程的零波逐 \(t,r\) 完全相消；低模 \(\ell t\) 的非零波因 \(M/(DPT)\gg1\) 已付。真 \(\ell t r\) 的非零波先**不互反**，只在 \(\widehat\Omega(Mj/(d\ell t r))\) 上分公共实模式。这里 \(J_1=D/K\)，同上各模式总量可带 \((1+J/J_1)^{-C}\)；有效 \(J\ll R\)，可用任意很小固定幂的缓冲再把尾压到任意精度，尤其 \(2|j|<r\)。固定号及 \(J\) 时，原前因是 \(1/(DPT R N)\)。先以 (1) 全样本系数平方 \(DTP^2 L_f^2\) 作 Cauchy，**再**在剩余复式正范把 \(c=du\) 扩成 \(c\sim DN\) 的完整整数段；给 \(c\) 的真 \(d,u\) 唯一，故没有 \(u\) 或 \(d\) 的额外重数。固定 \(\ell,t\) 的平方长成
\[
 \sum_{\substack{c\sim DN\\(c,\ell t)=1}}
       \left|\sum_{\substack{r\sim R\\(c,r)=1}}\ \sum_{|j|\sim J}
              b_{\ell,t;r,j}\, e_{\ell t r}(Aj\bar c)\right|^2 .          \tag{4}
\]
\(b_{\ell,t;r,j}\) 可含整个 \(\beta_{tr}\)、真 \(r\) 区间和单位外门，只要不随 \(c\) 换；原归一的 \(R/r\) 也在内。所有需看的原 \(u\)-单位门此时正是这几个模上的单位，原 \(d\) 较大本无交。完整 \(c\) 段可取共同固定倍档，原几项若再有只看外面的标签限制连同 \(f\) 作前一次 Cauchy。

展开 (4)。真 \(r=r',j=j'\) 的平方总量（合 \(\ell,t\) 后）\(\ll PTRJ DN\)。当 \(r\ne r'\)，实际 \(r,r'\) 均与 \(\ell t\) 互素，整个 \(c\)-钟按合模 \(l=\ell t r r'\) 为
\(e_l(A(jr'-j'r)\bar c)\)，\((c,l)=1\)。\(\delta=jr'-j'r\ne0\) 且 \((\delta,rr')=1\)，因两个真短 \(j,j'\) 非零且小于每个真 \(r\)。即使 \(\ell\) 有重幂也可补完 \(c\) 段：\(DN\ll \ell t r\le l\)，有限区间的归一 Fourier 一范 \(O(\log(2l))\)；对每一完整模 \(l\)，Weil 给 \(\ll l^{1/2+o(1)}(A\delta,l)^{1/2}\)。此处所有原模与 \(A\) 互素。定非零 \(\delta\)，先取绝再放 \(\ell\) 到其整倍档，\(\sum_{\ell\asymp P}(\ell,\delta)^{1/2}\ll P A^{o(1)}\)（非零倍数无虚 \(+1\)）。同一 \(\delta\) 对 \(t\sim T\) 亦给 \(TA^{o(1)}\)，无需假原四枚素独立。\(r=r'\), \(j\ne j'\) 的钟是模 \(\ell t r\) 的 \(A(j-j')\)，同理，且这份只含一枚 \(r\)，计数更小。故全 (4) 至多
\[
 A^{o(1)}PT\{RJ DN+ R^2J^2 (PT)^{1/2} R\}.
\]
再乘 (1) 的根及上述前因；把 \(J\) 合至 \(D/K\)（若真短档则按实际衰减，无虚零波），得归一
\[
 L_f A^{o(1)}
 \left\{\sqrt{P(D/K)/(RN)}
         +\frac{P^{3/4} T^{1/4} R^{1/2}\sqrt D}{K N}\right\}.             \tag{5}
\]
这一估计同时对给定的全部真实 \(\beta_{tr}\) 成立，不把它强行分成一维素权。两枚撞位交换 \(T,R\) 只是分别重算 (5)，不可把同一枚真素再作第二次平均。

十六基本角再遍 \(x,y,z\) 的真端点与 \(w=1-x-y-z\)，\(s=\pi-\log_A\rho_0,\ \log_A T+\log_A R=s,\ \log_A T,\log_A R\ge\log_A\rho_0,\ \log_A \rho_0\in[.166050,\pi/3]\)。最大值取各真余区间端：异位两票对所有真 \(d\) 分别 \(-.01974766,-.213411\)，中心 \(DTP/M\le A^{-.1550933+o(1)}\)。撞位对角 (5) 首项最坏 \(-.046953\)。第二项在 \(d=Y,Z,W\) 分别为
\[
                    -.0049775,\quad -.0048445,\quad -.0010815 .          \tag{6}
\]
故 (2) 保 \(-.00107\)。这里必用三大右素实际共乘积和三左素的真实 \(w\)；没有拿 Gevrey 缓冲的幂余去付 \(A^\epsilon\) 以外的硬肩。

### 3. 原联合观测的归一和同父可扣部分

在 \(\Omega\) 范上先记 \(P_0\) 为到 \({\cal V}_\ell(A^{.24040})\) 加**仅真 \(Y,Z,W\) 档**的全部单因子 \({\bf1}_{d|m}f_{\ell,d}(m(\ell))\) 的正交投影。为免换父，直接在本缓冲窗重复 TF：频平方 Gram 在 \(\Omega=1\) 的 \(I\) 与固定扩大段有上下同阶，\(\ell\max(D)^2/M\le A^{-.039495+o(1)}\)；IF 的非共振间距 \(K/A^{.24040}\) 有幂隙，固定平滑帽保任意阶。TF 的真单因子非零波仍用同一个 \(du\) 样本，首项 \(D\sqrt{P/M}\le A^{-.01974766+o(1)}\)，第二项直接为 \(\sqrt D/(KN)\)，现**无尖肩**。中心 \(DP/M+1/S\) 另付。故对任意 \(x\) 有 \(|{\cal S}^\Omega_{\cal H}(P_0x)|/(MN)\lesssim A^{-.0197}\|x\|_\Omega/\sqrt{MP}\)。低页 \(Z_X\) 的整函数已在 \(P_0\) 中。

定义 \(T\) 的每列为 \({\bf1}_{\cal C}/\sqrt{B_{\cal C}}\)，从计数平方范送到原 \(\Omega\) 空间（此 \(T\) 是算子，不是素尺度）。每物理行有常数个真实胞，故 \(\|T\|\ll1\)，不用声称各胞正交或 Gram 有统一下界。令
\[
 T'=(1-P_0)T,\quad \sigma=A^{-.0010},\quad
 P_1={\bf1}_{[\sigma,\infty)}(T'T'^*),\qquad
 \lambda_{\rm res}=(1-P_1)(1-P_0)\lambda .
\]
两个正交子空间在同一物理帽上。\(P_1(1-P_0)\lambda=T' x\) 可取 \(\|x\|_2\le\sigma^{-1/2}\|\lambda\|_\Omega\)；TF 与 (2) 分别对 \(P_0 T x\)、\(T x\) 应用，\(\sqrt{MP} L_f=\|x\|_2\)。因此指定 **原** \(\beta_s,A\) 的首量只留 \({\cal S}^\Omega(\lambda_{\rm res})\)，误为原低项 \({\cal S}_{Z_X}(\lambda)\) 加 \(O(MN L_\lambda A^{-.00055+o(1)})\)，\(L_\lambda=\|\lambda\|_\Omega/\sqrt{MP}\)。低项严格只在未动原四素表改用 \(YZ\) 作 IF §1 的 #417 BDH，故是真任意负对数。缓冲余源既精确消 \(P_0\) 的全部行，又同时满足
\[
 \sum_{\cal C} \frac{\big|\sum_{m\in{\cal C}}\Omega(m/M)\,
                          \lambda_{{\rm res},\ell}(m)\big|^2}{B_{\cal C}}
       \ \le\ A^{-.0010}\|\lambda\|_\Omega^2 .                             \tag{7}
\]
这是 \(T^*\lambda_{\rm res}=T'^*\lambda_{\rm res}\) 的真联合二范；不是声称各胞都精确零，也不是给任意依每个原样本的外图截断收费。若 \(t=\rho_0\) 的退化胞，已由 \(P_0\) 精确消。真正两枚不同右素**同时**进入反射整数、以及未近似的多因子/高阶相干余量仍开。

---

## PQR 原 X 向首方差：每个实际公共模、每枚实际左素上的整张半素 Gram，硬窗内的相对渐近式

指定原偶数 \(A\)。用 [31.16 原格](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5073-L5080) 及 [#417 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的实际符号。\(u=X\sim N\) 是真素、\(u\nmid A\)，\(m=YZW\) 原支持扩至实际硬整数窗 \(I\)（位置及长度 \(M_I\asymp M\)），\(MN\asymp_{\log} A\)。\(\ell=e\rho_0\asymp P,\ s=pv\asymp S\)，\(\rho_0,p,v\) 为原三枚不同右素，\(\rho_0\) 最小。各真独立盒上 \(x=\log_A N\in[.166088,.166108],\ \pi=\log_A(\rho_0s)\in[.499572,.499592],\ \eta=\log_A e\in[.061686,.061706],\ z=\log_A\rho_0\in[.166050,\pi/3]\)，端点均容原 \(o(1)\)。记 \(K=M/(PS)\)。\((A,\ell s)=1,\ (\ell,s)=1\)，有 \(N\ll P\)。下文**不用 #571–573、谱估计或目标平均**。这里计算的是原 **\(m,\ell\) 首平方** 的全部未扭半素列，恰恰有非小对角；绝不把方差的异伙伴净界当作原未平方四左素有号量的净界。

### 1. 逐真 \(\ell,u\) 的两个完整 Gram

固定一个真 \(\ell,u\)，\((u,\ell)=1\)。令 \({\cal T}\) 为这一对的实际 \(s=pv\) 目录，排掉 \(u|s\) 的原整零行（\(u|\ell\) 时原整行也为零）。不假两素池分开；同一个整数 \(s\) 的表示若重复须先按原符号合为一列，\((p,v)\) 与 \((v,p)\) 不算不同特征。可取任意复列 \(b_s\)；特别可取原给定、不在 \(p,v\) 内分离的 \(\beta_s\) 及任意原排序截取。记 \(I_j(m)={\bf1}_{um=A(j)},\ X_\rho=I_\rho-1/\rho,\ w_\rho=(1-1/\rho)/\rho\)。构造独立 Bernoulli \(B_\rho\) 各以概率 \(1/\rho\) 为1，**只用来书写完整有限周期的均值**，不假真正有限硬窗的物理原素独立。令 \(v_s^{\rm hi}=X_pX_v,\quad v_s^{\rm hit}=I_pI_v\)，相应模型内 \(G_s^{\rm hi}=(B_p-1/p)(B_v-1/v),\ G_s^{\rm hit}=B_p B_v\)。则对两种完整标记 \(\star\)，
\[
 \sum_{m\in I} I_\ell(m)\Big|\sum_{s\in{\cal T}} b_s v_s^\star(m)\Big|^2
   ={M_I\over\ell}\left\{ {\bf E}\Big|\sum_s b_s G_s^\star\Big|^2
       + O\Big(A^{-.0143}\sum_s |b_s|^2/s\Big)\right\}.                    \tag{1}
\]
常数在原尺度内一致；不要求 \(b\) 有点态界或随机。每个 \(\ell,u\) 上的式子是相对于整个系数平方范的误差，允许在**这个方差结论**逐 \(\ell,u\) 换列。原未平方应用仍只取原 \(\beta_s\) 并保 \(-\mu(e)\log(\rho_0s)\) 与左素权。对一个固定没有样本的 \(\cal T\) 则两边皆为零。

高页 \({\bf E}=\sum_s |b_s|^2 w_p w_v\)。真命中页还须再加
\[
       \left|\sum_s b_s/s\right|^2+
       \sum_{\rho} w_\rho
          \left|\sum_{\rho|s}b_s/(s/\rho)\right|^2 .                         \tag{2}
\]
这里 \(\rho\) 是原 \(p,v\) 并集中的逐个真素；若能在两位置出现，仍只取**一个**该素。式子由在同一组中心化独立变量中展开 \(B_p B_v\) 得，(2) 的第二项正是共享一个真素的行。模型全量在 \(c\sum |b_s|^2/s\) 和 \(A^{o(1)}\sum |b_s|^2/s\) 间；上界按每个已定 \(\rho\) 以 \(\sum_{r\ {\rm allowed}}1/r\ll\log(2A)\) 作带权 Cauchy，再各 \(s\) 计两次，常项用 \(\sum_s1/s\ll\log(2A)\)。

### 2. 四异才有长波；同一个短真素上用整个加性 Fourier 算子

以 \(\Delta=A^{-.0144}\)，在 \(m/M\) 上将 \(I\) 的两个真端向外和向内各移 \(2\Delta\)，分别与宽 \(\Delta\) 的固定非负光滑单位积分核卷积，得 \(0\le W_-\le{\bf1}_I\le W_+\)，\(\int W_\pm=M_I/M+O(\Delta+1/M)\)。若 \(I\) 由整数端点给，取半整数界即可。此**正平方**夹逼不把硬端对任意带号非平方核直接取绝。先证每个 \(W\) 的主项为 \(M\int W/\ell\) 乘上述模型均值。

展开平方再展开真 \(X_pX_v\) 的零/非零侧。若所需实际不同素的乘积为 \(l\)，与 \(\ell\) 互素，真命中 \(m=A\bar u(\ell l)\) 是一整类。Poisson 给零波 \(M\widehat W(0)/(\ell l)\)，各漏素原本带的 \(1/\rho\) 仍保，故全部零波的合就是上述同一完整模型乘 \(M\int W/\ell\)。若 \(l\) 含至多三枚右大素，则 \(\ell l/(\Delta M)\le A^{-.08926+o(1)}\)。固定高阶快尾在逐真 \(s,s'\) 上可任意幂小；合有限列一范后也为 \(O_C((M/\ell)A^{-C}\sum|b_s|^2/s)\)。这涵盖 \(s=s'\)、共一素以及四异但至少一漏的全部处。平方时一素重复命中只取一次，不能用两个独立零波替代。

四异全命中 \(l=ss'\) 的非零波在两个 \(\star\) 中系数均为 \(+1\)。用原 Fourier 负变换约定，写 \(H=\ell S^2/M\)。唯一的实校相与有限真相为
\[
 {M\over\ell}\sum_{h\ne0}\sum_{(s,s')=1}
   {b_s\bar b_{s'}\over ss'}\,
   \widehat W\!\left({Mh\over\ell ss'}\right)
   {\rm e}\!\left({Ah\over u\ell ss'}\right)
   {\rm e}_u\!\left(-Ah\,\overline{\ell ss'}\right).                       \tag{3}
\]
互反在准确的 \(\ell ss'\) 与素 \(u\) 之间；没有假单位 \(h\) 直至下面截去真尾。给各原右大素独立染两色，左列要求两素均第一色，右列两素均第二色。固定四异对的保留率 \(1/16\)，共素对保留率零；故在有号 (3) 先还16再求期望。每一染色左右都是**整列子集**，不会给随 \(s'\) 变化的左振幅。对 \(0<|h|<u\)，\(c=-Ah\bar\ell\) 为 \(u\) 单位。给 \(i=\bar s(u)\) 后实际半素列数不超过 \(1+O(S/u)\)：先数长度 \(O(S)\) 内的同余整数，每整数最多一个 \(s\)。两边将系数各自按 \(i,j\) 合并后，\(({\rm e}_u(cij))\) 的计数二范算子范数正是 \(\sqrt u\)（补零至完整 \(\mathbf F_u\)，直接正交）；故对两侧的任意单位模 Mellin 旋转，以及有界的 \(S/s\)、\(S/s'\)，
\[
 \left|\sum_{s\in{\cal T}_1,s'\in{\cal T}_2}
              B_s B'_{s'}\,{\rm e}_u(c\bar s\,\bar s')\right|
 \ll\sqrt u(1+S/u)\|b\|_2^2\ll (S/\sqrt N)\|b\|_2^2.                     \tag{4}
\]
不假 \(s(u)\) 等分布；也不是给两个端点各造一个独立的 \(u\) 模。

为核 (4) 所用的实共模，设 \(y=\log(ss'/S^2)\) 在固定紧区间，乘一等于1的固定平顶。\(t=(h/H)e^{-y}\) 时的实包是 \(\widehat W(t){\rm e}((A/(uM))t)\)。对 \(|h|\le H\) 其在此 \(y\) 的 Fourier 一范为对数幂。对 \(|h|\ge H\)，\(\widehat W(t)\) 恰为两真肩端点的指数之差除 \(2\pi it\)，再乘 \(\widehat\varphi(\Delta t)\)。两项实相的参数分别为 \((A/(uM)-a_\pm)h/H\)，\(a_\pm\) 是各自卷积前平移的真硬端坐标；\(A/(uM)\ll\log^{O(1)}(2A)\)，允许两参数大小不同甚至其中一项为零。由一维 Plancherel 和 Cauchy，\(\|\widehat F\|_1\ll\|F\|_2^{1/2}(\|F\|_2+\|F'\|_2)^{1/2}\)。因此两项总实模式费
\[
 \ll_B\log^{O(1)}(2A)\min(1,\sqrt{H/|h|})\,
                   (1+\Delta |h|/H)^{-B}.                                \tag{5}
\]
导数对紧核的频率只带 \(\Delta |h|/H\)，可先提高 Schwartz 阶数；每一模式 \({\rm e}(\tau y)\) 在两个真实列上确实可分。对 \(|h|\ge u\)，不用 (4)，用两侧一范平方 \(\ll S\|b\|_2^2\) 及 (5)；\(\Delta N/H\ge A^{.09076+o(1)}\)，使整尾任意幂小，特别真 \(u|h\) 的频无例外。所有剩余 \(|h|\) 的实包相加 \(\ll H\Delta^{-1/2} A^{o(1)}\)，实际 \(A^{.060394+o(1)}\le H\le A^{.060948+o(1)}\)。合 (3)–(5)，相对 \((M/\ell)\sum|b_s|^2/s\) 的有号误为 \(A^{o(1)}H/(\sqrt N\sqrt\Delta)\)。最坏 \( \log_A(H/\sqrt N)=\eta+2\pi-z-1+x/2\le-.022106+o(1)\)，所以光滑误 \(\le A^{-.014906+o(1)}\)，正肩相对费 \(\Delta A^{o(1)}\)，即 (1)。

若需原硬窗**带号四异**单块而非整平方，高页在同 \(s\) 的硬对角减自身模型只 \(O(1)\) 每列；共一素的每对积分差也只 \(O(1)\)，因至多16个单类计数的端点误各 \(O(1)\)。每固定 \(s\) 只 \(O(A^{.167492+o(1)})\) 个共一素的实际 \(s'\)；因此这两块的总误 \(\ll A^{.167492+o(1)}\|b\|_2^2\)，相对 \(\ll A^{-.10510+o(1)}\) 因 \(K\ge A^{.272594+o(1)}\)。由 (1) 相减，四异高页和在同一原硬窗确有相对 \(-.0143\) 净省（其完整模型值为零）；真命中页四异只能估**原和减其独立完整均值**，未减的正均值一般不小。这里并不将非正矩阵的硬端误当作正肩误。

### 3. 还原原 \(D_{\ell s}\) 后的不小库存和准确限制

令 \(b_{\ell,u,s}\) 为真 \((u,\ell s)=1\) 上的所有原复系数（含 \(\alpha_u,\beta_s\)，公共模权也可统一并入）。定义
\[
 D_*=\sum_{\ell}{M_I\over\ell}\sum_u\sum_{s\in{\cal T}_{\ell,u}}
                                     |b_{\ell,u,s}|^2/s .
\]
在 \(\sum_{\ell,m\in I}|\sum_{u,s} b_{\ell,u,s}D_{\ell s}(um)|^2\) 内，所有正命中仅在 \(m=A\bar u(\ell)\)；\(\ell\gg N\) 且 \((A,\ell)=1\)，故这些 \(u\) 的原类彼此不交。原单位中心绝不能据此也只用一个 \(u\)。但 \(\sum_{s\asymp S}s/\phi(s)^2\ll A^{o(1)}\)，完整中心对固定 \(\ell,m\) 以 Cauchy 的平方至多 \(A^{o(1)}N/\ell^2\) 乘 \(\sum_{u,s}|b_{\ell,u,s}|^2/s\)。全 \(\ell,m\) 合得 \(\|\mathrm{center}\|_2^2\ll A^{o(1)}(N/P)D_*\)，与主命中表的交至多 \(A^{o(1)}\sqrt{N/P}\,D_*\)，这里 \(\log_A\sqrt{N/P}\le-.030814+o(1)\)。于是**原完整有号括号**的真实首方差等于
\[
 \sum_{\ell,u}{M_I\over\ell}\left(
  \left|\sum_{s}{b_{\ell,u,s}\over s}\right|^2+
  \sum_\rho w_\rho\left|\sum_{\rho|s}{b_{\ell,u,s}\over s/\rho}\right|^2+
  \sum_{s=pv}|b_{\ell,u,s}|^2 w_p w_v\right)
        +O(A^{-.0143}D_*).                                               \tag{6}
\]
唯一去掉的中心是用上述实际正范支付的原中心，不是无条件令它为零。

若换成 inflatedfarey **04:33:15.138905Z** 的同父 \({\cal H}=D_{\ell s}-Z_X\)，真分解为 \(I_\ell v_s^{\rm hi}\) 减
\( C_\ell({\bf1}_{p|m}-1/p)({\bf1}_{v|m}-1/v)/\phi(s)\)，其中 \(C_\ell={\bf1}_{(m,\ell)=1}/\phi(\ell)\)。用同一原中心上界（两个额外括号模都 \(\le1\)），得
\[
 \sum_{\ell,m\in I}\left|\sum_{u,s}b_{\ell,u,s}{\cal H}_{\ell,u,s}(m)\right|^2
   =\sum_{\ell,u}{M_I\over\ell}\sum_s|b_{\ell,u,s}|^2w_p w_v
       + O(A^{-.0143}D_*).                                                \tag{7}
\]
这是整 \(s\) 观测的近等距而非稀边截断；各真 \(w_p w_v\asymp1/s\)，所以只要 \(D_*>0\)，这张双位净波的真平方**本来就与 \(D_*\) 等阶**。原典型未稀疏权若 \(D_*\asymp MN\) 至对数因子，先对不带 \(YZW\) 结构的全 \(m,\ell\) 作绝对 Cauchy 将要求 \(MN^2/P\) 量级，少掉 \(N/P\) 的真幂，不能由再降低四异误差补齐。可以用该真实列的共轭当人为测试表而饱和相应 Hilbert 对偶；它不是原三素物理源。特别不推原给定 \(YZW\) 与这张满秩列的带号相关小，也不把 X 向的这个结论搬给 \(Y>P\) 的另一向。

---

## I‑56 原五素源：两枚不同槽的真因子、全部公共模类与邻接分母在同一投影

沿 nativephysicalfactorfibers（04:44:35.648214Z）的实际 [#531 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 父。用其 \(u=X,\ m=YZT,\ I,\ M_3,\ P,\ e=\ell,\ L_F,\mathcal S,\mathcal R\)；\(X M_3\asymp_{\log} A,\ .14995\le x=\log_A X\le .15005,\ P\asymp A^\eta,\ .06245\le\eta\le.06250\)，真右内列 \(rV\)，\(r\asymp R,\ V\asymp S,\ .199815<\log_A R<.20006,\ R S=A^{\pi+o(1)},\ .49995\le\pi\le.50\)。下式均保真实 \(\mathcal R=D_{erV}-D_e/(rV)\)。与上稿允许任意 \(\beta_{rV}\) 不同，本稿用 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的**原**有号可分素数权/对数总变差模式，将 \(r\) 并入外模 \(er\)，\(V\) 是共同真列。也可先拆真 \(rV\) 区间的对数树节点；不能对任意逐 \(r\) 改动的 \(\beta_V\) 套此估计。

设 \(\mathcal P=\{\rho\ {\rm prime}:A^{.130}<\rho\le A^{.301},\ \rho\nmid A\}\)。令 \(b\) 的所有素因子（可重）在 \(\mathcal P\)，含 \(b=1\)。按真实数 \(b,d\) 取
\[
 \log_A d\le.125,\quad \tfrac34\log_A b+\log_A d\le.32150,\quad
 \log_A b+2\log_A d\le.48550,\qquad d\ge1.                                   \tag{1782′}
\]
记 \(D_b\) 为允许分母的最大整数；无允许者不取。\(b\le A^{.42866667}\)、\(\Omega(b)\le3\)。在每个原 \(\ell^2(I)\)（对每个 \(e\)）取**一次**
\[
 {\cal P}_e^*=\operatorname{proj}\!
 \operatorname{span}_{b}\{{\bf1}_{b\mid m} f(m):
       f\in{\cal V}_e(D_b)=\bigoplus_{1\le d\le D_b}{\cal H}_{e,d}\},
 \quad
 |\mathcal R({\cal P}^*F)|\lesssim XM_3 L_F A^{-.00030},\quad
 |\mathcal S({\cal P}^*F)|\ll_K XM_3 L_F\log^{-K}(2A).                       \tag{1783′}
\]
\({\cal H}_{e,d}\) 是乘 \(e\) 后其既约分母恰为 \(d\) 的**所有**升举（见 1774′）。除引用 [#573 (1), \(m=2\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 的书面四矩外，低页沿原 X 素区间的 #417 §2、\(b=1\) 用前稿已证的系数形估计；不作 Lean 证明声明。余源 \((1-\mathcal P^*)F\) 在每一个 \(b|m,\ m=a\bmod ed\) 上的实际和皆零。在 \(T=T_1T_2\) 真五素支，\(t_i\in[.13938,.16067]+o(1)\)，故 \(YT_1\) 与 \(YT_2\) **两种跨槽整积同时**可作 \(b\)，且可各就全部 \(d\le A^{.0058}\) 与所有 \(a\bmod ed\)。仍含真实 \(Y,Z,T,T_1,T_2\)；亦有全部 (1782′) 许可的三小素整积和平方。同一有号原量只减这一投影，不同旧稿人工包含的 \(>.301\) 的素数不能据此并入。本稿不含四素支完整 \(YZ\) 或五素支任意较大的一对。

### 1. 在小于全 Farey 最小间距测度的真窗，仍有稳定的粗因子行

写投影的合成 \(H(m)=\sum_{b|m} f_b(m)\)，暂固定 \(e\)。设 \(\gamma_b\) 为 \(f_b\) 的上述不同频的系数。互素于全部 \(ed\) 的整数 \(c\) 乘自变量时，仍保 Fourier 系数范与同一频率集。以整实际窗的几何级数逐距离行和，对任何整数段 \(J\) 有
\(\sum_{z\in J}|f_b(cz)|^2=(|J|+O(eD_b^2\log(2A)))\|\gamma_b\|_2^2\)；
误差为双向范围。没有要求原 \(I\) 长于 \(e\max(bd)^2\)。
令 \(\mathcal A_b=\{m=bz\in I: z \text{ 不含任何 }\mathcal P\text{ 素因子}\}\)，它们按精确的全 \(\mathcal P\) 部分互不交。删去各 \(\rho|z,\rho\in\mathcal P\) 只取一次上包；因 \((b\rho,ed)=1\)，每次都用同一帧界。由素数倒数定理 \(\sum_{\mathcal P}1/\rho\le \log(.301/.130)+o(1)<.841\)。所有端点及 Gram 误合 \(O(A^{.301}eD_b^2\log A)\)；(1782′) 给
\[
 b A^{.301}eD_b^2\le A^{.84900+o(1)}\ll M_3 A^{-.00094}.
\]
因此 \(\sum_{\mathcal A_b}|f_b(m)|^2\gg M_3\|\gamma_b\|^2/b\)，平方因子亦然。对任意 \(a|b,\ a<b\)，只须上估，在整 \(z\in I/b\) 上
\(\sum|f_a(bz)|^2\ll (M_3/b)\|\gamma_a\|^2\)，因对所有 \(b,a\) 一致 \(M_3/b\gg eA^{.250}\)。在 \(\mathcal A_b\) 上 \(H=\sum_{a|b} f_a\)；\(\tau(b)\le8\)。按 \(\Omega(b)=0,1,2,3\) 归纳，各层合计时
\(\sum_{b:a|b,\ \Omega(b)\le3}1/b\ll 1/a\)，由上面的素数倒数和之至多三次幂。先以已估的真小因子界住 \(\sum_{\mathcal A_b}|H-f_b|^2\)，可得
\[
 \sum_b \|\gamma_b\|^2/b\ll \|H\|_{\ell^2(I)}^2/M_3.                       \tag{1784′}
\]
这同时证明合成唯一与投影系数稳定，不假设不同的大 \(b\) 频率分离。任意真 \(b\sim C,\ d\sim D\) 档写 \(f_{e,b,d}\)；可用 \(\mathcal B^2=(PC)^{-1}\sum_{e,b,d}\|\gamma_{e,b,d}\|^2\ll L_F^2\)。

### 2. 真实重分右两素后，样本中只能付一次 \(r\) 和一次 \(g\)

\(b=1\) 依 (1777′)–(1780′) 的 \(C=1\)；此次 \(d\le A^{.125}\) 正在其范围。以下 \(b>1\)，\(U=ub\sim N=XC,\ m=bz,\ |I/b|\asymp M=M_3/C,\ N M\asymp_{\log} A\)。不要求 \(u\perp b\)。若 \(rV\) 与 \(b\) 相撞，真 \(D_{erV}\) 是零，余 \(-D_e/(rV)\)；沿前稿真实 \(1/\rho\ll A^{-.130}\) 和实际 \(X/e\) 行将它独付。余下普通处 \((U,erV)=1,\ (d,rV)=1\)，但可 \(e,d\) 共素。将 \(f_{e,b,d}(bz)\) 看作 \(z\bmod ed\) 的表，范不变。令 \(\ell'=er,\ P'=PR,\ y\equiv A\bar U\bmod\ell'\)。在 \(z=y+\ell' h+\ell'd k,\ 0\le h<d\) 上原 \(V\) 命中是单类。置 \(c_0=(Uy-A)/\ell',\ g=(d,c_0+Uh)\)，则有 (1778′) 的同一两相，以 \(\ell',V\) 替 \(\ell,s\)：
\[
 {M\over\ell'dV}\widehat W_b(Mj/(\ell'dV))
 e(Aj/(U\ell'dV))e_{Ud/g}\big(((c_0+Uh)/g)j\,\bar V\big).                  \tag{1785′}
\]
关键在于**原权只看 \(e\)**，且 \(r\nmid d\)。(1785′) 的 \(j=0\) 在 \(h\bmod d\) 合后，\(y+erh\) 在 \(ed\) 的值正是 \(A\bar U(e)\) 的全部 \(d\) 个升举，各一次；零波故严格等于**原低 \(D_e/(rV)\) 真命中的积分部分**。两中心按每个 \(z\bmod ed\) 的 \(rV\) 单位密度 \(\phi(rV)/(rV)\) 亦抵。原低单类及单位计数距各自积分的有界变差误，仍是 (1778′) 后的 \(\lesssim {\cal B}D^{3/2}P/M\)，只用真正 \(e\) 的全部 \(y\) 与 \(1/\phi(e)\)；从未用 \(er\) 上的 X 素 BDH。磨原硬窗两肩宽 \(\Delta M,\ \Delta=A^{-.040}\)，各真实 \(z,b,e\) 的全 \(r,V,u\) 绝对行由 \(rV|A-Uz\ne0,\ e|A-Uz\) 及中心倒数和一并 \(\lesssim X/P\)。\(eD^2\ll\Delta M\)，误 \(\lesssim\mathcal B\Delta\)。

定 \(g,\ c_1=Ud/g,\ w=(c_0+Uh)/g\bmod c_1\)。\(U\mid c_1,\ gy_1'\ell'\equiv-A(U)\)（\(y_1'=w\)），故按除数软重给 \(U,u,b,d\) 后可读唯一 \(\ell'\)：\(\log_A U>.14995+.130>.26256\)。\(\ell'\) 的真 \(e,r\) 分解唯一，模 \(Ud\) 读真 \(h(d)\)。反向给 \(i\bmod ed\) 与 \(e,b,d,r\)；其贡献必须满足 \(ubi=A(eg)\)，因为 \(i=y+\ell'h(ed)\)。故 \(u\) 最多 \(1+X(A,g)/(Pg)\) 个；每个真实 \(u\) 有唯一 \(y(\ell')\) 与 \(h(d)\) 映回 \(i\)，不再借一个 \(1/r\)。定 \(g\) 的实际带权样本和及未加权人数因而分别满足
\[
 \sum_{\text{原样本}}|f_{e,b,d}(bi)|^2\lesssim NP'D\,K_g {\cal B}_g^2,\qquad
 \#\text{原样本}\lesssim NP'D^2/g^2,\quad K_g=(A,g)/g+P/X,                  \tag{1786′}
\]
\({\cal B}_g\) 为上面范加 \(g|d\)，\(\sum_g{\cal B}_g^2\lesssim{\cal B}^2\)。第二项用 \(g|d\) 有 \(O(D/g)\) 个真实 \(d\)，给 \(u,b,r,e,d\) 后 \(h\) 只有 \(d/g\) 个可使 \(g|c_0+Uh\)。第一项用 \(\sum_i|f(bi)|^2=ed\|\gamma\|^2\)，以及真正外素 \(r\) 的 \(O(R)\) 份，恰从 \(P\) 变 \(P'\)，不能白拿 \(e\to er\) 的密度。

### 3. 一致硬端、四矩的两个不同分支与数值

记 \(H_D=D P'S/M\)。定实际 \(0<|j|\sim H\) 与符号。在 \(\log(|j|S/(HV))\) 上处理实际 \(I/b\) 两端、\(\widehat W_b\) 及 (1785′) 的实相，如 (1780′) 前：每个外点的共同模式一范包为
\(\lesssim\min(1,\sqrt{H_D/H})(1+\Delta H/H_D)^{-C_0}\)。具体是先提出两端 \(H_D/H\)，经二阶导与非驻给 \(O((1+|\tau|)^{-1/2})\) 到 \(1+H/H_D\)，更远才分部；外点不能自行更换整内表。固定一个模式，令内真 \(V,j\) 的和为 \(T(c_1,w)\)。在带权样本先 Cauchy，再对其真实 \(T\) 的二能用 (1786′) 人数之四分之一次方和完整 #573(1) 的四范
\(\lesssim \sqrt{S H}\{(ND/g)^2+S^3 H\}^{1/4}\)。节点符号只在扩开的完整正四矩前处理；本表原可分，也可直接用 #306 分离。以 (1785′) 的 \(M/(\ell'dV)\) 除回 \(MN\)，该壳不计实包为
\[
 {\cal B}_g \sqrt{K_g}\left\{
 {D^{1/2}\over g}(N/P')^{1/4}\sqrt{H/S}
  +{1\over\sqrt g}(S/(NP'))^{1/4}H^{3/4}\right\}.                          \tag{1787′}
\]
\(\sum K_g/g\lesssim1\)（按 \(h|A,\ h|g\) 合真实调和和）。真主频 \(H_D/\Delta\) 的指数至多 .18122，小于 \(V\) 的 .29989 下限；若 \(H_D/\Delta<1\) 则只用真非零 \(j\) 的快尾。合 \(g,H\) 后得
\[
 {\cal B}\{D(N/P')^{1/4}\sqrt{P'/M}
     +(S/(NP'))^{1/4}H_D^{3/4}\Delta^{-1/4}
     +D^{3/2}P/M+\Delta\}.                                                  \tag{1788′}
\]
以 \(c=\log_A C,\ d_0=\log_A D,\ \nu=x+c,\ p'=\eta+\log_A R,\ \sigma=\pi-\log_A R\) 表达。前两项分别是 \(d_0+(3\nu+p'-2)/4\le-.00032250\)、
\(3d_0/4+\nu/2+p'/2+\sigma-.75+.010\le-.01219\)。后一项分 \(c=.23550,.31500\) 两折点或直接在线性端核；其余两项最多 \(-.34457,-.040\)。\(b=1\) 的旧系数界与真 \(e\) 页 X 素 BDH 在原 \(\beta_{rV}\) 上分别给负幂、任意负对数。于是 (1783′) 是这张实际原表的线性有号剔除，既不推完整 \(YZ\) 或 \(ZT\) 页，也不推投影后余项本身已小。

---

## I‑56 真相同的左右联合胞：两枚反射素与真左 X、Y 同时给定时，整有号响应的自项和排斥背景

固定每个充分大的偶数 \(A\)，在 [#531 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 的独立物理格用 pairfibers 04:51:59.160586Z 的 \(u=X\sim X,\ m=YZT,\ e=jP_0\sim P,\ r\sim R,V\sim S,\ RS=A^{\pi+o(1)},\ Q_0=PRS\)，\(X M_3\asymp_{\log} A,\ |I|\asymp M_3\)。下文 \(u\) 是原不整除 \(A\) 的正素数，\(r,V\) 是与 \(Ae\) 互素的两张真素表，尺度分别 \([.199815,.20006]\)、\([.29989,.300185]\)，小、大两池不交。\(\Omega(m/M_3)\ge0\) 是固定正紧倍档的光滑帽，在真实硬窗 \(I\) 上为1；原源在外补零。允许结果在这张明示的缓冲窗上比较，不声称每个锐窗胞同样有此误差。记 \(\gamma=A-um\ne0,\ |\gamma|\ll A\log^{O(1)}A,\ I_l={\bf1}_{l|\gamma}\)，真物理域为 \(I_e=1\)（不预选 \(r,V\)）。设
\[
 K_\beta(e,u,m)=\sum_{r,V}\beta_{r,V}\,(I_r-1/r)(I_V-1/V),
 \qquad \beta_{r,V}=a_r\,b_V .                                                  \tag{1789′}
\]
保原 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的可分、有界对数包模式及固定对数总变差的恢复（原 \(\log(rV)\)、两素次序和乘积两端同样处理）；不是对任给逐伙伴改动的矩阵用相同大筛。

这是真**未平方**父：写 \(D_w(um)={\bf1}_{w|\gamma}-{\bf1}_{(um,w)=1}/\phi(w)\)，从原 \(D_{erV}\) 去 \(D_{er}/V+D_{eV}/r-D_e/(rV)\)，严格余下 \(I_e(I_r-1/r)(I_V-1/V)-C_e(C_r-1/r)(C_V-1/V)\)，\(C_l={\bf1}_{(um,l)=1}/\phi(l)\)。三个原低项在**未动的原左表**用真 \(XY\asymp A^{.410+o(1)}\)、补积 \(ZT\)，按 (1763′) 的单位类 BDH 支付；这几个模最多 \(eV\ll A^{.362685+o(1)}\)。每个原 \(m,u\) 的后面双中心合 \(r,V\) 的绝对值 \(\lesssim C_e/(RS)\)：在每素用 \(|C_\rho-1/\rho|\le({\bf1}_{\rho|um}+1/\rho)/\phi(\rho)\)，真实整数 \(um\) 只有常数枚这种素因子。因此留 (1789′) 的原 \(e|\gamma\) 表，原 \(e,u\) 外权可保。下面不是把 \(I_e\) 外的源改成可任取的正表。

### 1. 两枚试验真右素都在同一个非零整数上

\(b=1\) 或 \(b\le A^{.2850}\)，所有素因子 \(>A^{.130}\)、与 \(A\) 互素且不在两张原 \(r,V\) 素池内。尤其包括实际左 \(Y\)，以及 \(T=T_1T_2\) 时任一单 \(T_i\)；可任取这些标签的子集。\(u\mid b\) 不必排。取 \(t\) 在原 \(r\) 池、\(T'\) 在原 \(V\) 池，二者与 \(Ae\) 互素。给固定真 \(e,u,b,t,T'\)，用同一缓冲窗的真实胞与人口
\[
 {\cal C}=\{m: b|m,\ etT'|\gamma\},\qquad
 M_{\cal C}=\sum_{m\in{\cal C}}\Omega(m/M_3)
   \asymp {M_3\over b e t T'},\qquad
 H_{\cal C}={1\over M_{\cal C}}\sum_{m\in{\cal C}}\Omega(m/M_3)K_\beta(e,u,m).
\]
三个模 \(e,t,T'\) 互素，\(b,u\) 在其上均真单位；给 \(z=m/b\) 是一整类，最短人口仍 \(\ge A^{.00245+o(1)}\)。取如下真带号预测
\[
 B_\beta(t,T')=\beta_{t,T'}(1-1/t)(1-1/T')
             -\sum_{\substack{r\ne t\\V\ne T'}}{\beta_{r,V}\over rV}.           \tag{1790′}
\]
则同一指定 \(A\)、原 \(\beta\)，每个 \(b\sim B\) 倍档的**全部**这些真胞满足
\[
 \left({1\over XM_3}\sum_{e,u,b,t,T'}M_{\cal C}
           |H_{\cal C}-B_\beta(t,T')|^2\right)^{1/2}
 \lesssim (Q_0 B/M_3)^{1/2}+ Q_0\max(R,S)/(XM_3)
 \lesssim A^{-.00122}.                                                         \tag{1791′}
\]
若 \(b\) 取真正 \(Y\) 池则右边是 \(A^{-.01367}\)；这保完整原 \(X,Y\)、试验两真右素，非平均 \(A\)。\(B_\beta\) 一般不小，主项不可丢。对数个 \(b\) 档可一起取保守的 \(A^{-.00120}\)。\(\lesssim\) 允许任意小幂；取恢复模式用 Minkowski，包含随 \(e\) 的已分离外标量时相应乘回 (1790′)。

在一个固定胞内，\(r\ne t,\ V\ne T'\) 时有**字面** \(I_r I_V=0\)。否则五个互素因子 \(e,t,T',r,V\) 之积至少 \(A^{.06245+2(.199815+.29989)+o(1)}\)，会除非零的 \(\gamma\) 且大过其绝对值。故在实现场，能同时带两池的正命中只能是一边有单素的星形，不会有两小与两大一起。**不是**从这一支集观察把整有号和判零。令 \(\bar a=\sum_r a_r/r,\ \bar b=\sum_V b_V/V\)（横线是此处的和，不是共轭）。逐真胞展开 (1789′)，得精确等式
\[
 K_\beta-B_\beta
   =(b_{T'}-\bar b)\sum_{r\ne t}a_r(I_r-1/r)
     +(a_t-\bar a)\sum_{V\ne T'}b_V(I_V-1/V).                                 \tag{1792′}
\]
可在 \(r=t,V=T'\)、恰一处同位、双不同三类独查。同位自项有自己的两个 \(1-1/\rho\)；双不同留负 \(1/(rV)\)，不是把两独立物理钟均值相乘。测试系数可以任意随整五标签变，但不改变未定侧的共同单素源。

### 2. 原一条轴的全程回收；\(etT'>ub\) 的样本代价不能省

用对偶性：对任意 \(f_{\cal C}\) 要界 \(\sum f_{\cal C}M_{\cal C}(H_{\cal C}-B_\beta)/(XM_3)\)，其对照范为
\(L_f^2=(XM_3)^{-1}\sum M_{\cal C}|f_{\cal C}|^2\)。约定 \(|a_r|,|b_V|\) 有原对数包，于是 (1792′) 的单个外标量可吸入 \(f\)。固定 \(b\sim B\)，令 \(U=ub,\ N=XB,\ M=M_3/B,\ q_0=etT'\sim Q_0\)。有
\(\sum|f_{\cal C}|^2\lesssim NQ_0 L_f^2,\quad N M=XM_3\)。
以 \(s\sim S_1\in\{R,S\}\) 记当前真内素。由原有号表先作二色分离，试验同池素取色0、内 \(s\) 色1；对不等元组期望恰 \(1/4\)，还原常数4。另一素池不动。于是 \(s\perp q_0 U\) 且保持原 \(s\) 相。各真整数 \(z=m/b\) 的高低两进程分别是 \(Uz=A(q_0s)\)、\(Uz=A(q_0)\) 乘 \(1/s\)。两零波逐真元组完全同消；低进程的所有非零波有 \(M/Q_0\ge A^{.00245+o(1)}\) 的真间距，按原固定 \(\Omega\) 任意阶小（可覆盖所有真实标签，不加虚零频）。

高进程的非零 \(j\) Poisson 后，以 \(W_b(z/M)=\Omega(bz/M_3)\) 写为
\[
 {M\over q_0s}\widehat W_b(Mj/(q_0s))\,
 e(Aj/(Uq_0s))e_U(-Aj\,\overline{q_0s}),\qquad H_0=Q_0S_1/M .
                                                                               \tag{1793′}
\]
在 \(|j|\sim H,\ z_1=\log(|j|S_1/(H s))\) 的共同紧区间分光滑实模式；因 \(A/(UM)\ll \log^{O(1)}(2A)\)，每个样本系数的共同 Fourier 一范包 \(\lesssim_C (1+H/H_0)^{-C}\)。这保原 \(f_{\cal C}\) 复相，不把不同 \(U,q_0\) 的 \(s\) 表独立。固定有限样本 \((U,x_0=-A\bar q_0\bmod U)\) 后，\(u,b\) 的真分解软多；所有 \(q_0\) 在一原始类且 \(\ll Q_0\)，每个实际 \(q_0\) 可唯一拆回 \(e,t,T'\)（两大素池与短 \(e\) 尺度分离）。故取正平方时真重
\[
                  M_* \ll A^{o(1)}(1+Q_0/N),                                  \tag{1794′}
\]
并**不**声称 \(q_0\) 可由该类独读。拿归一前因 \(1/(NQ_0S_1)\)，先用 \(f\) 的真实二范，再按 (1794′) 与 [#573 (1), \(m=1\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 的原正二矩 \(\lesssim(N^2+S_1 H)S_1 H\)，得到单壳
\[
 L_f\sqrt{1+Q_0/N}\left\{\sqrt{N H/(Q_0 S_1)}
                         +H/\sqrt{NQ_0}\right\}
                         \lesssim_{H\sim H_0}
 L_f\left\{\sqrt{Q_0/M}+Q_0 S_1/(N M)\right\}.                               \tag{1795′}
\]
后式用 \(Q_0>N\)；在 \(H_0<1\) 的档只合真实非零频的快尾。\(H_0/S_1=Q_0/M\ll A^{-.00245}\)，故用矩的真 \(H\le S_1\)，余在原式直接快尾。这里实际解析输入为 [任意整数分母的固定偶矩 #573，式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)。\(b\le A^{.285}\) 给首项 \((.56250+.285+.15005-1)/2=-.001225\)，\(b=Y\) 用 .26005 得 \(-.013700\)；次项最多 \(-.137315\)。这就给出对偶整表 (1791′)。

### 3. 判据的范围

把 \(m\mapsto f_{\cal C}{\bf1}_{\cal C}\) 的系数以 \(\sqrt{M_{\cal C}}\) 归一，此族到真实 \(e|\gamma\) 行的合成范有统一常数：给每个现场记录，\(\gamma,m\ne0\) 都只有有界个这些大素因子，故只有有界多个胞。无须假不同胞的 Gram 从下有界。(1791′) 给出了整个测试族上原 signed kernel 的**有号主响应**，不许对每个 \(b,t,T'\) 事后另设 \(\beta\)；它不是估掉同一三槽原源在各胞的相关。特别 \(Y\) 与右边两素同给后的主对角 \(B_\beta\) 仍须同真实 \(Z,T\) 的投影均值配对，不能再以未条件的全表平均取代。

---

## PQR 未扭首方差条件在实际 \(Y,Z,W\) 素因子上：两右素全钟的模型主量与逐行偏差的绝对和

指定原偶数 \(A\)，沿 [#417 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)、[31.16 真三右素格](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5073-L5080) 与 truewholegram **04:57:17.860061Z**（WG）的真实 \(X\) 向：\(u=X\sim N,\ m=YZW\sim M,\ \ell=e\rho_0\sim P,\ s=pv\sim S,\ MN\asymp_{\log} A\)，\(K=M/(PS)\ge A^{.272594+o(1)}\)。三个右素不同且与原 \(eA\) 互素，\(u\) 是与 \(A\) 互素的真素，\(N\ll P\)。保原 \(-\mu(e)\log(\rho_0s)\)、排序和两孔。以下不用 #571–573，不平均 \(A\)。结果是**第一次完整平方**对一枚真左因子的带号条件二能；它不是对原三个左因子同时到位的首量的结论。

固定一整张未扭原半素表 \(|\beta_s|\le1\)；任意固定对数幂包只在两次权上照乘。可不分离 \(p,v\)，但这张表不能按各 \(\ell,u,d\) 后选。真 \(\ell\) 附带原来的 \(\rho_0\)，右列可按原 \(p(s),v(s),s\) 的有限个次序区间截取（端点可随该行），有界原外权/左权可照保。令 \(d\sim D,\ 1\le d\le A^{.3000}\)，可取任意固定的实际正整数目录，\((d,A\ell)=1\)；在该行只用真正 \((s,u d\ell)=1\) 的 \(s\)，且 \((u,\ell)=1\)。包含 \(d=Y,Z\) 或 \(W\) 各个全素池，在这三档新增 \(d\)-单位门自动成立；不要求 \(d\perp u\)。每个真盒的 \(\ell,u,d\) 源可任取子集。重复表示的右半素须先按真实方向合并，或按有限种方向极化比较。记 \(\mathcal T_{\ell,u,d}\) 为允许的真实右目录。取 \(I_\rho={\bf1}_{um=A(\rho)},\ v_s^{\rm hit}=I_pI_v,\ v_s^{\rm hi}=(I_p-1/p)(I_v-1/v)\)。沿 WG 只在书写完整周期时以独立 \(B_\rho\) 代各 \(I_\rho\)，\({\bf P}(B_\rho=1)=1/\rho\)，所得随机变量记 \(G_s^\star\)。对任一原整 \(m\) 窗 \(I\)（长 \(M_I\asymp M\)），有
\[
 {1\over MN}\sum_{\ell,u,d}\left|
 \sum_{\substack{m\in I:\ d|m}} I_\ell(m)
       \left|\sum_{s\in\mathcal T_{\ell,u,d}}\beta_s v_s^\star(m)\right|^2
 - {M_I\over\ell d}\,{\bf E}\left|\sum_{s\in\mathcal T_{\ell,u,d}}\beta_s G_s^\star\right|^2
                         \right|\ll A^{-.0078}.
                                                                            \tag{1}
\]
一次只在一个实际 \(D\) 倍档写 (1)，所有对数档、三真实素池可在同一预算合计。右端按 \(\|\beta\|_\infty^2\) 齐次；**不是**声称每个固定 \(d,u,\ell\) 的算子近等距：实际三个单素档常有 \(M/(\ell d s)<1\)（三档对数长度恰都为负），整列可能在某个真实胞上缺样本。固定同一输入，才给全体行的绝对偏差之和。这与 WG 不条件于 \(d\) 时逐行任意 \(\ell^2\) 输入的强算子式不同。

### 1. 先在原平方内区分完整均值；移动实频必须仍用共同的整数列

真 \(m=d n\)。选 \(\Delta=A^{-.0080}\) 并用 WG §2 的两个正平滑肩夹住 \(I\)，端点误 \(O(\Delta M+1)\)。对每一个肩 \(W\)，下式的光滑误可以先乘**任意**原行复数 \(|\omega_{\ell,u,d}|\le1\) 再求和；此 \(\omega\) 同一整 \(n,s,s'\) 行，不进入半素输入。最后选相位便得光滑的绝对偏差和，再对两个正肩分别使用。模型均值逐行 \(\ll\log^{O(1)}(2A)\)（WG (1),(2)），其两肩差合回 \(\ll \Delta MN A^{o(1)}\)。

展开平方及至多四个真实中心括号；指定原小素间哪些相等、哪些实际命中。所有实际命中素的**并**为方免整数 \(k\sim T\)，\(1\le T\ll S^2\)，全命中四异时 \(k=ss'\)。有一处只作中心的素若不在 \(k\) 中，须先固定在外面，带至少一份自身 \(1/\rho\)，合其总逆人口仅对数损失；对应的 \(u,d,\ell\) 单位门保在原行上。已在 \(k\) 中的重复/缺位按其真实权保留。给 \(k\) 与上述已定素，原 \(s,s'\) 与各命中位的排列只有固定种（四次出现），原复权之积从而合为一张 \(|a_k|\ll1\) 的共同表。严格比较和区间不会使它变成逐样本表：将每个固定排序（如 \(p(s)\) 或 \(s\)）中区间的两端写成差；在长度大于全排名两倍的整数圆上对排名差的半圈指示作有限 Fourier 展开，一范 \(O(\log A)\)。每模式严格分成行振幅与共同 \(s\) 振幅，两臂各自取一次；式中也允许固定的非可分 \(\beta_s\)。条件 \(k\perp u d\) 保至最后的加筛。对原 \(\ell=e\rho_0\)，各活右大素比 \(e\) 大，\((k,\ell)=1\) 在上述 \(\rho_0< p,v\) 门已处理。对真实 \(d\) 上有 \(u|d\) 时不用把它误作两素 CRT。

对每个真正的 \(k\)，\(ud n=A(\ell k)\) 有一整类。零波是 \(M\widehat W(0)/(d\ell k)\)，逐每套标号合回恰为 (1) 的完整模型。其余整数 \(h\ne0\) 的项有前因 \(M/(d\ell k)\)、有限相和实相
\[
 {\rm e}_{ud}(-A h\,\overline{\ell k})\;
 \widehat W(Mh/(d\ell k))\,{\rm e}(Ah/(u d\ell k)).
                                                                            \tag{2}
\]
令 \(C_0=ND,\ H_0=DPT/M,\ \Lambda=MN\)。先固定 \(h\) 的符号及 \(|h|\sim J\)。只须 \(1\le J\le H_0 A^{.0085}\)，余者由真肩的 \(\widehat\varphi(\Delta Mh/(d\ell k))\) 任意幂付；若上界小于1无此档。为使用第2节，在实际 \(h\) 上取固定光滑 dyadic partition，不在 \(h\) 制造非光滑刀口。在 \(\log(|h|T/(Jk))\) 的固定紧区间 Fourier 分离 (2) 两个实因子；\(A/(uM)\ll\log^{O(1)}A\)，故 \(|\tau|>A^{.0090}\) 的全模式一范任意幂小（\(J/H_0\le A^{.0085}\)，先依需要固定足够高阶导数）。其余每一 \(\tau\) 的外系数有共同常数上界，总积分费至多 \(O(A^{.0090})\)。保留非零 \(h\) 上的平滑 \(\psi_\tau(h/J)=\psi(h/J){\rm e}(\tau\log(|h|/J))\)，不将它换成任意系数；\(T/k,D/d,P/\ell\) 等有界倍率分别入真列或外行，频率 \(k\) 的单位旋转也同样共同。称 \(U_\tau=1+|\tau|\)。

### 2. \(h/\ell\) 在真合模上去其均匀轴；两份四矩中只有长的那份作 Gauss

定 \(c=ud\asymp C_0\)。给 \(c\) 的原 \(u,d\) 只有除数软多，分解与实模式可并入下述外 \(\ell\)-权，逐点 \(\ll A^{o(1)}\)。在 \((k,c)=1\) 的整列中固定 \(b=(h,c)\sim B,\ h=bj,\ m_0=c/b\asymp C'=C_0/B\)。固定真实 \(b\) 后将 \((k,b)=1\) 吸入共同表，从此只在 \(m_0\) 保 \((k,m_0)=1\)。实际 \(j\) 与 \(m_0\) 互素，不要求 \(b\) 与 \(m_0\) 互素。\(J_b\asymp J/B\) 是变后的实长度。\(m_0=1\) 不会出现：\(J/C_0\ll A^{.0085}PT/\Lambda\le A^{-.09665+o(1)}\)；实际非空 \(j\) 档有 \(J_b\gg1\) 至固定常数。固定外模 \(m_0\) 与 \(b\)，在单位 \(x(m_0)\) 上形成真实带号行
\[
 L_{m_0}(x)=\sum_{\substack{\ell\asymp P\\(\ell,c)=1}} w_{c,\ell}
     \sum_{\substack{j\equiv x\ell\ (m_0)\\(j,m_0)=1}} \psi_\tau(bj/J),
 \qquad T_{m_0}(x)=\sum_{\substack{k\sim T\\(k,m_0)=1}}a_k
                           {\rm e}_{m_0}(-Ax\,\bar k).
\]
未强迫 \(h\) 与 \(ud\) 单位。\(w\) 可含之前任意相位、实际 \(\ell=e\rho_0\) 的全门与单位，不需其在素因子处可分。只在取正四范后对它用绝对包。记 \(\overline L^{\,0}\) 为 \(L_{m_0}\) 的单位**平均值**，不是复共轭。因 \((A,m_0)=1\)，\(\sum_{x}^*T_{m_0}(x)=\mu(m_0)\sum_{(k,m_0)=1}a_k\)，即使 \(\mu(m_0)=0\) 也原样。于是所有主轴的归一绝对费用 \(\ll A^{o(1)}J/C_0\)：每个 \(m_0\sim C'\) 有 \(|\overline L^{\,0}|\lesssim P J_b/C'\)，每个 \(b\sim B\) 后有 \(O(C')\) 真实整模，最后乘 \(O(B)/(C_0PT)\) 并用 \(\sum_k|a_k|\ll T\)。这保留真均匀负/正参照，不把未知主角色波丢掉。

对每个真实 \(m_0>1\)，有
\[
 \sum_{x(m_0)}^* |L_{m_0}(x)-\overline L^{\,0}|^2
 \ \lesssim\ P J_b(1+P^2/m_0)^{1/2} U_\tau^2 .                          \tag{3}
\]
以下给出初等依据。单位群正交后，左边是非主角色两个实际和的绝对平方积除 \(\phi(m_0)\)。按**真实本原导子** \(f|m_0,\ f>1\) 分组，每一本原角色只诱导一份。第一张 \(\ell\) 表任意有界、已在 \((\ell,c)=1\) 补零，其本原四范（计数和除 \(\phi(f)\)）至多 \(A^{o(1)}(P^2+P^4/f)\)：把两正整数乘积合并，每值软重，每 \(f\) 类至多 \(1+O(P^2/f)\) 个真正整数。第二张不能照付 \(J_b^2/f\) 的拥挤。对 \((j,m_0)=1\) 用 \(\sum_{a|(j,m_0)}\mu(a)\)，非 \((a,f)=1\) 项本就为零。每一 \(j=a n\) 的真实长度 \(L\asymp J_b/a\)，只合有实际非零 \(n\) 的档。若 \(L\le\sqrt f\)，同一实乘积计数给归一四范 \(\ll A^{o(1)}L^2\)。若 \(L>\sqrt f\)，只对本原非主 \(\chi^*(f)\) 作整 \(n\)-Poisson。原 Gauss 对 \((l,f)>1\)（含 \(l=0\)）恰零，其余绝对归一 \(L/\sqrt f\)，剩 \(\bar\chi^*(l)\widehat\psi_\tau(Ll/f)\)。这一标准本原 Gauss 恒等式也可逐素幂证明：非单位频时有保持加性相的末层单位子群，若角色在其上平凡就不本原；单位频再用置换与 Parseval 得 \(\sqrt f\)。固定任意整数阶 \(j_1\)，\(|\widehat\psi_\tau(y)|\ll_{j_1}(1+|y|/U_\tau)^{-j_1}\)。在对偶真非零 \(l\) 各档重用整乘积第四范及四范根的三角，得归一四范
\[
 \ll A^{o(1)}(L/\sqrt f)^4
       \{(U_\tau f/L)^2+(U_\tau f/L)^4/f\}
 \ll A^{o(1)} L^2 U_\tau^4 .
\]
若 \(U_\tau f/L<1\) 只取实际非零频的快尾，该上包仍成立。不同 \(a\) 有 \(A^{o(1)}\) 份，不需错将 \(j\) 全视为本原素。两个归一四范作一次 Schwarz，再乘 \(\phi(f)/\phi(m_0)\)。因为 \(f(1+P^2/f)^{1/2}\) 随 \(f\) 增，加全部 \(f|m_0\) 后得 (3)。这里只用整数乘积计数及一段实际平滑完整和，未借任意短角色和点估计。

另一端只需一频的真实整算子：
\[
 \sum_{m_0\asymp C'}\sum_{x(m_0)}^*|T_{m_0}(x)|^2
               \ \lesssim\ (C'^2+T)\sum_k|a_k|^2.                         \tag{4}
\]
确在双开时 \(c_{m_0}(A(\bar k-\bar k'))=c_{m_0}(k-k')\) 只在**两端均为 \(m_0\) 单位**时使用；所以此完整正范精确等于正向 \(\sum_{(k,m_0)=1}a_k{\rm e}_{m_0}(xk)\) 的整单位频平方。以 \(\sum_{a|(k,m_0)}\mu(a)\) 消去单位门，在每个 \(m_0\) 先以 \(\tau(m_0)\) 作 Schwarz。写 \(m_0=a l,\ k=a k'\)：原单位 \(x(m_0)\) 到 \(x(l)\) 每点至多 \(a\) 个提升（不要求 \(a,l\) 互素）。不同既约频率 \(x/l,\ l\ll C'/a\) 距离 \(\gg(a/C')^2\)，普通加性大筛或几何级数的对偶逐距离和给 \(O((T/a+(C'/a)^2)\log A)\sum_{k'}|a_{a k'}|^2\)。乘回 \(a\)，再用每个**非零** \(k\) 仅除数软多，得 (4)。不将 \(x=0\)、模1或诱导角色冒作本原丢掉；这里只是在原 \(m_0>1\) 的完整单位圈使用 (4)。

### 3. 三个真实左池的全条件方差及其限制

对固定 \(b\) 的中心化部分，先将真实 \((m_0,x)\) 上的外行与 \(T\) 作一次 Schwarz；只在第二个正范扩 \(m_0\) 整数区间，保 \(\sum|a_k|^2\lesssim T\)。用 (3),(4) 及至多 \(O(B)\) 个 \(b\)，归一 \(1/(C_0 P T)\) 后每 \(J,B,\tau\) 的界为
\[
 \lesssim U_\tau
     \sqrt{J_b/(P C')}\,(1+P^2/C')^{1/4}
                         \sqrt{(C'^2+T)/T}.                               \tag{5}
\]
固定 \(b\) 后才可让 \((k,b)=1\) 入真内表。各模的 \(c=ud=b m_0\) 即使两原位尺度相交，软多真分解已在同一 \(w\) 里；这里没有把 \(b\) 的未知因子先验选掉。由 \(J_b\ll A^{.0085} P T C'/\Lambda\)，合实模式（\(\int_{|\tau|\le A^{.0090}} U_\tau\,d\tau\ll A^{.0180}\)）及软多档，误差至多
\[
 A^{.02225+o(1)}
 \max_{1\le C'\ll ND}
   {(1+P^2/C')^{1/4}(C'+\sqrt T)\over \sqrt{MN}} .                        \tag{6}
\]
四个真界分别来自 \(C',P^{1/2}C'^{3/4},\sqrt T,P^{1/2}\sqrt T/C'^{1/4}\)。用 \(D\le A^{.3000}\)、\(\sqrt T\ll S\)、\(C'\gg1\)；十六角 \(x\in[.166088,.166108],\ \eta\in[.061686,.061706],\ \pi\in[.499572,.499592],\ z\in[.166050,\pi/3]\) 上，未加 .02225 时首、次、末三种的最坏指数 \(-.033892,-.0363006667,-.052580\)，单独的 \(\sqrt T/\sqrt{MN}\) 更小。故 (6) 至多 \(A^{-.011642+o(1)}\)，主轴 \(J/C_0\) 在实积分后至多 \(A^{-.08765+o(1)}\)。和实际正肩 \(\Delta=A^{-.0080}\) 合，得明示保守值 (1)。例如原 \(d\) 即 \(Y\) 或 \(Z\) 时，\(d|m\) 后模 \(\ell s\) 的样本库存还不足一整周期，本证绝没有先在固定三标签上说双素独立。

对高页，(1) 的模型恰为 \(\sum_s|\beta_s|^2(1-1/p)(1-1/v)/s\)，所以**有号异半素伙伴的关联**可在这份真实 \(d|m\) 条件下整体净去，误如 (1)：硬对角自身也须按同样推导估算，只保 \(s=s'\) 及各个漏素模式时仍用相同的 (2)–(6)，不在每行把对角点误界 \(O(1)\) 充作足够。真命中页则另有 WG(2) 的完整共享素/常项，不能把那个未去的均值叫作已小。若要在 \(Y,Z,W\) 任一给定素池的物理首方差还入**完整 \(D_{\ell s}\)**（或高 \({\cal H}\)），该池每个真实 \(m\) 含的 \(d\) 仅常数个，且 \(d\) 无论是否整除 \(m\) 都不与真正的 \(u,\ell,s\) 同素。故原单位中心在这些真实记录上的总平方不多于 WG §3 原完整正范的常数倍，归一 \(MN\|\beta\|_\infty^2\) 后 \(\lesssim N/P\)；外 \(u\) 命中类对固定 \(\ell\) 仍不交，交项归一 \(\lesssim\sqrt{N/P}\)。于是 (1) 的未去均值模型给出此真实首方差的显式原票：
\[
 \sum_{\ell,m}\sum_{\substack{d\in{\cal D}_{Y,Z\ {\rm or}\ W}\\d|m}}
       \left|\sum_{u,s}\alpha_u b_\ell\beta_s D_{\ell s}(um)\right|^2
 =\sum_{\ell,u,d}{M_I\over\ell d}|\alpha_u b_\ell|^2
       {\bf E}\left|\sum_{s\in{\cal T}_{\ell,u}}\beta_s B_pB_v\right|^2
      +O(MN A^{-.0078+o(1)}).                                              \tag{7}
\]
单位门仍是原 \(u,s,\ell\) 的零延拓。原权有固定对数幂时放入 \(o(1)\)，原 \(\log(\rho_0s)\) 用两可分项及同一极化保留；若权已并入行/列则勿再乘一次。换为 \({\cal H}\) 时 (7) 的模型只余非小的双位对角。式 (1) 更强处是允许整行偏差先取模；原 \(\beta\) 自始为同一输入。真正同一 \(m\) **同时**指定 \(Y,Z,W\) 或两枚大左因子时，该证的 \(C_0=ND\) 已越过 \(\sqrt A\)；这里既无该方差也无原一次有号项的闭合。

---

## I‑56 未扭四地方的原硬窗 Gram：两种真星和一张非小负秩一；同时保 (m,A)=1

用 [#531 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 的同一固定偶数 \(A\)，真实 \(e=jP_0\sim E,\ r\sim R,\ V\sim S\) 两个不交素池，皆与 \(Ae\) 互素（\(e\) 自身与 \(A\) 互素）。\(u\sim U\) 可为原 \(Y\)（余 \(m=XZT\)）或原 \(X\)（余 \(m=YZT\)），\(u\) 是与 \(A\) 互素的真素。\(I\) 是该余积原硬整数窗，尺度 \(M\)、长度 \(M_I\asymp_{\log} M,\ UM\asymp_{\log} A\)。物理源在需要时在共同承载窗内按原端点补零。本稿对每个真 \((e,u)\) 独立，可用随其变的任意复数组；不要求右阵分离。不用 #571–573 或对 \(A\) 平均。相比 doublepartners **04:57:36.022197Z** 的一阶检测，这是完整原张量的同一行二次型。不同 \(u\) 仍不能在原平方中冒作独立。

令 \(J_\rho(m)={\bf1}_{\rho|A-um},\ B_\rho=J_\rho-1/\rho,\ w_\rho=(1-1/\rho)/\rho\)，且 \(J_e={\bf1}_{e|A-um}\)。系数向量 \(F=(a,a_r,b_V,C_{rV})\) 的真观测为
\[
 T F(m)=a+\sum_r a_rB_r+\sum_V b_VB_V+\sum_{r,V} C_{rV}B_rB_V,\quad
 \|F\|_0^2=|a|^2+\sum_r w_r|a_r|^2+\sum_Vw_V|b_V|^2+\sum_{r,V}w_rw_V|C_{rV}|^2.
                                                                            \tag{1796′}
\]
\(\langle F,G\rangle_0\) 按第一因子线性；它恰是各地 Bernoulli 命中率 \(1/\rho\) 的形式独立均值，不是对真素样本立随机假设。设 \(v(F)=\sum C_{rV}/(rV)\)。实算结论为
\[
 {e\over M_I}\sum_{\substack{m\in I\\(m,A)=1}} J_e TF(m)\overline{TG(m)}
 ={\phi(A)\over A}\big\{\langle F,G\rangle_0-v(F)\overline{v(G)}\big\}
   +O(A^{-\delta_u}\|F\|_0\|G\|_0),
 \quad \delta_Y=.00480,\quad \delta_X=.04140.                                \tag{1797′}
\]
去掉 \((m,A)=1\) 门时右边只去掉 \(\phi(A)/A\)。固定对数幂宽的原端点已留在误差余量。包括真实 \(Y\to er\) 的未裁 \(V\) 复列，以及在同 \(e,Y\) 里遍过所有 \(r,V\) 的两轴、单轴与常数。它不是逐 \(e,r,Y\) 已估原 \(XZT\) 未平方相关。

### 1. 四异空的是整正峰，不是四个有号差的乘积

\(\gamma=A-um\ne0\) 因 \(u\nmid A\)。若不同的 \(r,r',V,V'\) 都中，则 \(e r r' V V'\mid\gamma\)，左边指数至少 \(.06245+2(.199815+.29989)>1.0618\)，右边 \(\ll A\log^{O(1)}A\)。故相比完整独立模型，展开 \(TF\overline{TG}\) 后真正少掉的四阶项为
\[
     \sum_{\substack{r\ne r'\\V\ne V'}}{C_{rV}\overline{D_{r'V'}}\over rr'VV'},
       \qquad G=(a',a'_r,b'_V,D_{rV}).                                       \tag{1798′}
\]
此时不丢四异中心化块的三次及以下项。模型的 (1798′) 与 \(v(F)\overline{v(G)}\) 的重交差大小 \(\lesssim (R^{-1}+S^{-1})\|F\|_0\|G\|_0\)：同 \(r\) 的一项对每行用 \(\sum 1/V\lesssim1\) 的 Cauchy，然后在 \(\sum_r1/r^2\) 比原权多一份 \(1/R\)；同 \(V\) 反向，同双位两次不重复收。符号确是减而非加。

将 (1796′) 改写为 \(J_r,J_V,J_rJ_V,1\) 的原始单项式，低阶系数只多出带 \(1/\rho\) 的边际和或常项；其相应加权二范 \(\lesssim\|F\|_0\)，反向亦然。这可逐行以 \(|\sum C_{rV}/V|^2\le(\sum1/V)(\sum|C_{rV}|^2/V)\) 验。把这些原始系数改成绝对值时，在独立模型内的完整二范仍 \(\lesssim\|F\|_0\)。下文 \(\lesssim\) 允许任意小固定幂，只在有余量处使用。

### 2. 三次硬窗核只需两种真星；负实相与硬窗两肩

先可指定 \(d|A,\ m=d n\)，用 \(A_d=A/d,\ M_d=M/d\)。因为 \((A,erV)=1\)，真命中就是 \(un=A_d\bmod e l\)，**没有**新 \(ud\) 模。对无单位门的结论取 \(d=1\)。有至多两个不同右素支持的单项式，对每真元组整进程的硬计数是 \(M_I/(de l)+O(1)\)，故在 \(e/M_I\) 归一下算全系数，其误 \(\lesssim e\max(R,S)^2/M\cdot\|F\|_0\|G\|_0\)。这里先逐项把端点误与自己的 \(M_I/(e l)\) 比较，再合两份上节独立模型的绝对系数范；不靠各物理素均匀。

三次的不同真素若为一 \(r\) 两 \(V\)，先固定这枚真 \(r\)，每份双端实积是两张真实 \(V\) 表的极化（允许一侧为与 \(r\) 无关的边际表）。若两头原来都含 \(r\)，因 \(J_r^2=J_r\) 仍只固定一次；不同时含 \(r\) 而总次数为三的情形是一侧含 \(J_rJ_V\)、另一侧 \(J_{V'}\)。两 \(r\) 一 \(V\) 完全交换角色。故只需对 \(L=e r,\ s\sim S_1=S\)，或 \(L=e V,\ s\sim S_1=R\)，估硬窗内 \(J_L|\sum_s b_s J_s|^2\)。最后以实际 \(1/r\) 或 \(1/V\) 合两侧 Cauchy；内同 \(s\) 的对角先用上段单类再拨出，即得单独三次块。并非把任意三下标测试伪作两个向量。

令 \(H=L S_1^2/M,\ H_d=dH\)，在 \(n/M_d\) 上取宽 \(\Delta=A^{-\kappa}\) 的固定光滑非负卷积的内外两肩，\(\kappa_X=.04150,\ \kappa_Y=.00485\)。先夹住**原正平方**，不在有号非正块直接剪硬肩。实际 \(s\ne s'\) 非零波，Poisson 与倒数互反给单个因子
\[
 {M_d\over L s s'}\,\widehat W(M_d j/(Lss'))\,
 e(A_d j/(u Lss'))\ e_u(-A_d j\,\overline{Lss'}).                          \tag{1799′}
\]
与真 Fourier 的负帽配合。模型均值来自 \(j=0\)，原同 \(s\) 的进程只用一次 \(s\)。先以两色把异 \(s,s'\) 分为不同色的整列后乘4取均值，\(0<|j|<u\) 时在 \(\bar s(u),\bar s'(u)\) 间使用完整矩阵 \(e_u(-A_dj\bar L\,ij')\)，其计数算子范为 \(\sqrt u\)。每类真实内素至多 \(O(1+S_1/u)\)，不假其等分布。模一的 Mellin 旋转不改二范。

具体地，置 \(y=\log(ss'/S_1^2)\)，乘固定紧平顶。短 \(|j|/H_d\le1\) 的 \(\widehat W((j/H_d)e^{-y}) e((A/(uM))(j/H_d)e^{-y})\) 的 Fourier 一范为软量。长处将 \(\widehat W(t)\) 写为真实两端的指数之差乘 \(\widehat\varphi(\Delta t)/(2\pi it)\)。以 \(\|\widehat f\|_1\ll \|f\|_2^{1/2}(\|f\|_2+\|f'\|_2)^{1/2}\)，得每个真 \(j\) 的模数包
\[
 \lesssim_C \min(1,\sqrt{H_d/|j|})\,(1+\Delta|j|/H_d)^{-C}.                     \tag{1800′}
\]
两个真端各用自己的相系数，若其中为零仍有此界；\(\Delta t\) 的导数可提高衰减阶吸收。其实模式在 \(s,s'\) 上分别可乘。对 \(d\le A^{.0500}\)，\(\Delta u/H_d\gg A^{.045}\)（最差是 \(X,L=e r\)），\(|j|\ge u\) 用一范与整尾，含 \(u|j\) 无例外。对剩余 \(|j|\) 合 (1800′) 得 \(\lesssim H_d/\sqrt\Delta\)，即使 \(H_d<1\) 也可按该单调包的积分。因各真实 \(ss'\) 给 \(S_1^{-2}\)，相对 \((M_I/L)\sum |b_s|^2/s\)，**没有除 \(d\)** 的归一误差为
\[
     \lesssim \Delta/d+
           {H\sqrt u\over S_1\sqrt\Delta}(1+S_1/u).
                                                                            \tag{1801′}
\]
这里 \(H_d=dH\) 只许融资自己的 \(M_d/M=1/d\)；未假逐 \(d\) 相对误不随 \(d\) 变。同 \(s\) 项硬端的 \(L S_1/M\) 亦小。正肩再极化给不同实复输入的双线性结论。具体 \(X,Y\) 两行 \(\log_A[H\sqrt u(1+S_1/u)/S_1]\) 上界在内 \(V\) 分别 \(-.062290,-.007290\)，在内 \(r\) 分别 \(-.162415,-.047425\)。如内 \(V\)，等于 \(\eta+2\pi-\log_A R-1+(\log_Au)/2+o(1)\)。还 \(\sqrt\Delta\)、真肩和低度硬端后均有 (1797′) 的余量。

### 3. 真单位孔、所见秩与实际未平方源

有 \((m,A)=1\) 时，在**原整数硬窗**按 \(\sum_{d|(m,A)}\mu(d)\) 容斥。大 \(d>A^{.0500}\) 不可拿任意右矩阵的逐点无权上包代归一二范。每个真的 \(m,u\) 上，\(\gamma\ne0\) 的两种右素因子各只有有界个数；故上节原始单项式的平方逐点至多常数乘“各自模方乘各自命中”的和，含常项。固定真实 \(l=1,r,V,rV\) 时，\((d,e l)=1\)，\(d|m,e l|\gamma\) 的真库存 \(\ll M/(d e l)+1\)。于是对任意 \(d|A\) 有
\[
 {e\over M_I}\sum_{d|m,\ m\in I}J_e |TF(m)|^2
       \lesssim\{1/d+eRS/M\}\|F\|_0^2.                                      \tag{1802′}
\]
\(\log_A(eRS/M)\le-.287450\) 在 \(X\)，在 \(Y\) 也 \(\le-.177450\)。合 \(A\) 的软多约数并对交项 Cauchy，尾有 \(-.0500\)；小 \(d\) 的 (1801′) 只乘软因，模型原来的 \(1/d\) 还回 \(\phi(A)/A\)。四异正峰为空不受容斥改变。这正是原三槽补积中由所有左素与 \(A\) 互素所需的孔。

在系数 Hilbert 空间写 \(h_{rV}=1/(rV w_r w_V)\)，低槽为零。则 \(v(F)=\langle F,h\rangle_0\)，\(\|h\|_0^2=(\sum_r1/(r-1))(\sum_V1/(V-1))\)；真素倍档各和 \(O(1/\log A)\)（Chebyshev），故全硬 Gram 的一个模型本征值是 \(1-\|h\|^2\)，其余全为1，再乘本来 \(\phi(A)/A\)。一般满素池的秩一校正仅对数小，不能误丢作负幂。特别 \(h\) 的真实观测是各地 \(\rho/(\rho-1)\) 加权的两个素因数中心计数的乘积，而非一个虚构的负谱模式。实际 \(Y\) 行中令 \(b_{e,u}=T^*\lambda\) 是未改的 \(XZT\) 源对这张整表的观测（实际行权 \(eJ_e{\bf1}_{(m,A)=1}/M_I\)，不随 \(r,V\) 另造源）。其正交投影平方由 \(b_{e,u}^*(T^*T)^{-1}b_{e,u}\) 给；(1797′) 给真实逆至相对 \(O(A^{-\delta_u+o(1)})\)，其中必须保 \(I+hh^*/(1-\|h\|^2)\) 及 \(A/\phi(A)\)。这识别全部未扭测试的条件数，**没有**计算 \(T^*\lambda\) 本身或其与原右权的内积。只在同一真实 \(e,u\) 的二次父使用；原各粗帽及不同 \(u\) 的交不能凭此互换。

---

## I‑56 实际左因子条件下，两张右素表的完整命中名单之总变差；原 X,Y 后 ZT 的真实局部中心

固定原偶数 \(A\)，延续 [#531 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 与 exclusiongram **05:06:56.979163Z** 的真实 \(e\sim E,r\sim R,V\sim S\)；\(u=X\) 或 \(Y\)，原补积 \(m\in I,\ |I|=M_I\asymp_{\log}M,\ U M\asymp_{\log} A\)。加任意一批实际 \(d\sim D,\ d|m,\ (ud,Ae)=1\)，记 \(C=ud,\ C_0=UD\le A^{.4820}\)，\(m=d n\)，真实 \(e|A-Cn\)。不要求 \(u\perp d\)，亦不要求 \(C\) 与全部右素互素；不能命中的地方留真零。允许原行的硬端在共同倍档中变（所需位置、长皆在原对数窗）。给定原 \(e,u,d\) 的真实剩余 \(ZT\) 仍不是任意整数，对它的应用在 §3。主分析采用与 PQR 原真左条件稿 **05:04:40.507551Z** 同源的整单位 Gauss 与双四矩，在 I‑56 先用原物理不可同时命中，把所有需要的右整积严格压到 .901 以下；并非沿用三右素的独立 Bernoulli 全矩。无 #571–573、无 \(A\) 平均。

### 1. 可行集合与同一个全表测试

\({\cal R},{\cal S}\) 为两个真实素池（原 \(Ae\) 单位门；\(r,V>e\)），\({\cal H}(n)=\{\rho\in{\cal R}\cup{\cal S}:\rho|A-Cn\}\)。右非零整数只为 \(O(A\log^{O(1)}A)\)，而且有真 \(e\) 因子。其所含两池个数 \((i,j)\) 只能属于下面的向下封闭集：
\[
 (0\le i\le4,\ j=0),\quad(0\le i\le3,\ j=1),\quad
 (0\le i\le1,\ j=2),\quad(i=0,\ j=3).                                      \tag{1803′}
\]
确 \(eR^5,eS^4,eR^2S^2,eRS^3,eR^4 S>A^{1+\epsilon}\)，这里的 \(\epsilon>0\) 在原各角一致。所有余下的素集合 \(J\) 之积 \(k_J\) 满足 \(k_J\lesssim A^{.900555}\)：最大候选是 \(S^3\) 或 \(R^3S\)，后者指数 \(\pi+2\log_A R\le.900120\)。我们**未**说 (1803′) 中每一实际配置都在每个小胞有样本。

任取一份指定任意界1的复函数 \(F(H)\)，定义域是 (1803′) 中的**实际素名集合**，不是仅见素的个数。令 \(c_J=\sum_{L\subseteq J}(-1)^{|J|-|L|}F(L)\)，\(|c_J|\le16\)。真实 \((e,u,d)\) 上采用同一份测试，取
\[
 {\cal B}_{C}(F)=
     \sum_{\substack{J\ \mathrm{满足}\ (1803')\\(k_J,C)=1}}c_J/k_J .
\]
这是一个真正的概率律：给可见的原态 \(H\) 的质量为 \(1/k_H\) 乘所有与 \(H\) 不交、可并入的附加素集合 \(B\) 的 \((-1)^{|B|}/k_B\) 和，\(k_H\) 与 \(C\) 不互素则质量0。非空 \(B\) 的绝对总和 \(O(1/\log A)\)，用真 dyadic 素池的 \(\sum 1/\rho\ll1/\log A\)；故有非负、\(F=1\) 时总质量1。它不等于把独立模型直接条件归一在 (1803′)。包括任意依全部左右素名称的边图、星形测试等，输出只是共用一份 \(F\)。

在每个上述真 \(D\) 倍档有
\[
 \sup_{\|F\|_\infty\le1}
 {1\over UM}\sum_{e,u,d}\left|
 \sum_{\substack{dn\in I,\ (n,A)=1\\e|A-Cn}} F({\cal H}(n))
 -{M_I\over e d}{\phi(A)\over A}\,{\cal B}_{C}(F)\right|
       \ll A^{-.0038}.                                                       \tag{1804′}
\]
可任取原行子集。等价地，对任一固定原行界1复权，**先按行相加的整素名分布**到模型的总变差 \(\ll A^{-.0038}\)；不能把各现场先求总变差再合。包括 \(u=X,d=Y,Z,T\)，特别 \(T=T_1T_2\) 时三个指定的原左因子同时保；又包括 \(u=Y,d=X\) 的原 \(ZT\) 窗。真四异二次有号测试在此给 exclusiongram 同一负四异模型（有 \(\rho|C\) 时该处 \(J_\rho=0\)）。小于平方根的 \(C_0\) 是条件，不是声称全左积。

### 2. 统一偏差：真合模的单位主轴与一段光滑非主钟

写 \(\Lambda=UM\)。先不加 \((n,A)=1\)。合相同 \(k_J\) 后是同一张界16整表 \(a_k\)，每个 \(k_J\) 只对应一组真实素名；排 \((k,C)>1\) 在有限表保，不可把 \(a_k\) 现场换表。对 \(k\sim T_0\) 的一次真命中，原 \(C n=A\bmod e k\) 是一整类。用内外两张标准卷积硬肩宽 \(\Delta=A^{-.0040}\)：对 \(F\ge0\) 是正测量的夹逼，任意复 \(F\) 拆成四个非负界1测试，模型也是真的正概率。每真肩的零波为 \(M\widehat W(0)c_J/(d e k)\)，正肩的面积误最终仅 \(O(\Delta A^{o(1)})\)。可先给整个 \(e,u,d\) 行同一任意界1复号。非零 \(h\) Poisson 相是
\[
 e_{C}(-A h\,\overline{e k})\, e(Ah/(C e k))\,\widehat W(Mh/(d e k)).
\]
记 \(H_0=D E T_0/M\)。在物理 \(|h|\sim J_0\) 的固定光滑分割上只留 \(J_0\le A^{.0044}H_0\)。按 \(\log(|h|T_0/(J_0 k))\) 展实际两个实因子，\(A/(uM)\ll\log^{O(1)} A\)，共同模式可截 \(|\tau|\le A^{.0048}\) 且余任意小，保 \(h\) 的真平滑帽及 \(\psi(h/J_0)e(\tau\log(|h|/J_0))\)；外权可看 \(C,e\)，\(k\) 只乘同一模式。记 \(U_\tau=1+|\tau|\)，每频包软界1；不能把去掉实相的成本说成1。

定 \(b=(C,h)\sim B,\ q=C/b\sim C'=C_0/B,\ h=bj\)，\((q,j)=1\)。\(U\) 与 \(d\) 的拆回仅真约数软重。对每个固定 \(b\) 可将 \((b,k)=1\) 吸入共列；余 \(k\) 仍与 \(q\) 互素。给定 \(q\) 的外 \(\ell\)（本节普通是 \(\ell=e,\ P=E\)）及 \(j\) 自 \(x=j\bar\ell(q)\) 的单位进程计数，内表为 \(T_q(x)=\sum_{(k,q)=1} a_k e_q(-Ax\bar k)\)。真单位主轴合内表是 \(\mu(q)\sum^* a_k\)；从外进程平均 \(\lesssim P (J_0/B)/C'\)，主轴归一总费 \(\lesssim J_0/C_0\)。因 \(P T_0/\Lambda\le A^{-.036945+o(1)}\)，初始 \(J_0<C_0\)，\(q>1\)。

为明示解析输入：外单位行 \(L_q(x)\)（任给 \(\ell\)-权界1）减其真均值的计数平方和
\[
 \sum_{x(q)}^*|L_q(x)-\overline L_q^{\,0}|^2
 \lesssim P(J_0/B)(1+P^2/q)^{1/2}U_\tau^2,\qquad
 \sum_{q\sim C'}\sum_{x(q)}^* |T_q(x)|^2\lesssim(C'^2+T_0)\sum|a_k|^2.       \tag{1805′}
\]
前式按每非主本原导子 \(f|q\)：任意 \(\ell\) 的两整乘积计数给其概率四范 \(\ll P^2+P^4/f\)。光滑 \(j\) 用单位 Möbius 后，每 \((a,f)=1,\ a|q\) 的长度 \(L\asymp J_0/(aB)\)；\(L\le\sqrt f\) 同样以整乘积给 \(L^2\)。\(L>\sqrt f\) 时本原非主 Gauss-Poisson 的零频及非单位频恰0，留 \(L/\sqrt f\) 与长 \(U_\tau f/L\) 的真非零频，各 dyad 用同一整乘积四范。因此该四范 \(\lesssim(L/\sqrt f)^4[(U_\tau f/L)^2+(U_\tau f/L)^4/f]\lesssim L^2U_\tau^4\)。两四范 Cauchy 并按真实 \(\phi(f)/\phi(q)\) 合。后式先在两端均单位时以 Ramanujan 核 \(c_q(A(\bar k-\bar k'))=c_q(k-k')\) 改成正向；\((k,q)=1\) 的 Möbius \(a|(k,q)\) 后 \(q=a l\)，单位提升至多 \(a\)，整非零 \(k\) 每个仅软多 \(a\)，普通间距大筛费 \(T_0/a+(C'/a)^2\)。均保非本原页，不假 \(q\) 素。

用 (1805′) 先在 \((q,x)\) 上 Cauchy，再合真实 \(b\sim B\) 与同一实频；归一 \(1/(C_0 P T_0)\) 后每档至多
\(U_\tau \sqrt{(J_0/B)/(P C')}(1+P^2/C')^{1/4}\sqrt{(C'^2+T_0)/T_0}\)。
还 \(J_0/B\le A^{.0044}P T_0 C'/\Lambda\)，以及 \(\int_{|\tau|\le A^{.0048}} U_\tau\,d\tau\)。总谱费
\[
 A^{.0118+o(1)}
 \max_{1\le C'\ll C_0}(1+P^2/C')^{1/4}(C'+\sqrt {T_0})/\sqrt\Lambda .          \tag{1806′}
\]
在 \(P=E,\ T_0\le A^{.900555},\ C_0\le A^{.4820}\) 最大四项由 \(C_0,P^{1/2}C_0^{3/4},\sqrt T_0,P^{1/2}\sqrt T_0\) 上包，未加 .0118 的最坏 \(-.01800\)。主轴含模式积分也小，正肩用上面的 \(-.0040\)。

真 \((n,A)=1\) 用 \(a|(n,A)\) 容斥。\(a\le A^{.015}\) 在每个原 \(e k\) 与目标 \(A\) 同除，换 \(A/a,M/a,\Lambda/a\) **不增** \(C\)； \(J_0/C_0\le A^{.0044+.015-.036945+o(1)}<1\)。归一对原 \(UM\) 尚多 \(1/a\)，(1806′) 至多原来 \(a^{-1/2}\) 而非 \(a^{1/2}\)，主轴的 \(a\) 也抵消。大 \(a\) 在原整界1状态上只见 \(e|A-Cn\) 的 \(O(1+M/(d e a))\) 真样本，外合 \(\ll A^{o(1)}(1/a+P C_0/\Lambda)\)，足以；回主量得 \(\phi(A)/A\)。

### 3. 同原 X,Y、余 ZT 的粗糙行中心与两张真实伙伴全表

在 \(C_0\le A^{.4810}\) 还可要求 \(P^-(n)>z_0=\exp(\log A/(\log\log A)^2)\)，预测人口乘
\(L_{A,e}(z_0)=\prod_{\rho\le z_0,\ \rho\nmid Ae}(1-1/\rho)\)，误差对每固定 \(B_0>0\) 改为 \(O_{B_0}(\log^{-B_0}A)\)。真因子目录 \({\cal H}\) 未改。证明：对 \(n\) 的这些小素取相邻奇偶阶 \(k_0,k_0+1\) 的 Brun 容斥，\(k_0\asymp_{B_0}\log\log A\) 系数足够大，所有整小乘积 \(q_s\le z_0^{k_0+1}=A^{o(1)}\)，与 \(Ae\) 互素。将 \(d\) 换成 \(d q_s\) 再用 (1804′)，真分解软多、右素皆 \(>z_0\) 故模型不变。对每个真实 \(q_s\) 可单独用整档界，至多 \(A^{o(1)}\) 个而非付一整大尺度。截断差用 \((\sum_{\rho\le z_0}1/\rho)^{k_0}/k_0!\ll_{B_0}\log^{-B_0-1}A\) 和各真 \(e q_s\) 进程的 \(+1\)（总误 \(\lesssim A^{o(1)}P C_0/\Lambda\)）；有号测试先取绝对值不超过同一真实正人口。若 \(q_s\) 与原长 \(d\) 共素因子，仅是 \(q_s|n=m/d\) 的一个完整乘积，没假平方自由 \(d q_s\)。

对真正 \(u=Y,d=X\)（或交换），\(C_0\le A^{.41010}\)，左右两张真素池都与 \(XY\) 不交。令 \(K_\beta=\sum_{r,V}a_r b_V (J_r-1/r)(J_V-1/V)\)，此处保 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的真实可分右波。对每个原 \(e,X,Y\) 的真实 \(ZT\) 承载窗，同时可在原未平方源减去
\[
 {\bf1}_{(n,A)=1,\ P^-(n)>z_0}
 \left(\theta_{e,X,Y}+\sum_r \theta_{e,X,Y,r} J_r(n)
                    +\sum_V \vartheta_{e,X,Y,V} J_V(n)\right),                \tag{1807′}
\]
其中所有表可看实际原 \(ZT\) 输入和全部给定标签，各自任意有界（或固定对数幂包），与未动 \(J_e K_\beta\) 的总有号误为 \(O_{B_0}(A\log^{-B_0}A)\)。特别可先令各单素系数为每个真命中胞上实际 \(ZT\) 权的经验均值（空胞取0）；再令常数为同一真粗糙 \(J_e\) 行上扣去两份单素预测后的经验均值。每行只有有界个真素命中，故系数都仍有界，剩余在这一个粗糙原行恰零均。也可先取任意别的有界两表。这不保证残差对每个重叠的单素胞分别正交。

确 \({\cal B}_C(K_\beta)=0\)；对单个给定 \(t\in{\cal R}\) 的条件 \(J_t=1\)，其余测试只需至多两不同素的正幂，\(k\ll RS\)。所有 \(t,r,V\) 三种真命中都在 (1803′) 内，故其预测仍为0（定 \(t\) 的项留下另一端的中心）。同理给 \(t\in{\cal S}\)。不能只用 (1804′) 把行后选的 \(\theta_t\) 塞入共用 \(F\)。须把 \(\ell=e t,\ P\le A^{.362685}\) 当真正外元，按同一证明重作 (1805′)；每个实际 \(\ell\) 从真实 \(e,t\) 软多回读。\(r=t\) 或 \(V=t\) 的项由可分的真实 \(\beta\) 提出本边 \(a_t\) 或 \(b_t\)，内存另一共同表；真不相等的同池素用两色在原有号式先分离，乘4取均值，同色不被视为独立。只漏一边的素带真实倒数，固定再合其调和；\((k,\ell)=1\) 因真实异色而保。这一步需原可分权，主 (1804′) 的 \(F\) 本身不需可分。现在用 \(\Delta=A^{-.0020}\)，截 \(J_0/H_0\le A^{.0024},|\tau|\le A^{.0028}\)，总谱税 .0068。四项最紧 \(P^{1/2}C_0^{3/4}/\sqrt\Lambda\le A^{-.0110825+o(1)}\)，\(PT_0/\Lambda\le A^{-.137315+o(1)}\)。大 \(a\) 尾只数 \(e t\) 的真整 \(\ell\) 样本，原 \(K_\beta\) 逐现场有界。硬肩不是直接夹有号 \(K_\beta\)，分其正负一般会引入不准的高次项；这里应夹**积分的绝对肩误**：每现场 \(|K_\beta|\lesssim1\)，真实 \(\ell\) 的两短整窗人口 \(\ll 1+\Delta M/(d\ell)\)，先付这一正票，预测均值的肩同理。于是未粗筛时此交也有 \(O(A^{-.0019}\Lambda)\)，再容斥真小因子得到 (1807′)。恢复未平方原 \(D_{erV}\) 的三低项必须先在原 \(XYZT\) 上用 doublepartners (1789′) §1 的 \(XY\)-BDH 与原中心误；不将它们转给已经拟合的人工预测。原 \(ZT\) 权与 (1807′) 的差在粗糙支撑内、同一行零均，但和真完整双位 \(K_\beta\) 的有号相关仍开。

---

## PQR 真四左素的一阶返回：三右素全命中的真实人口、带单位的整商分布与原 Möbius 余项

指定每个充分大偶数 \(A\)，用 [31.16 原三素支](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5073-L5080)、[#400 的原左素与右 Möbius 权](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/400-analytic-inputs-for-the-four-prime-remainder.md#L8-L11)。这次**不展开第一次方差**：\(n=XYZW\) 四枚左素均处原真实槽、与 \(A\) 互素，\(m=YZW\) 仍是三真素而非其承载整数。\(b=\rho_0 p v\asymp B\) 是原有序三枚不同右素的真整积，\((b,A)=1\)，\(.499572\le\log_A B\le .499592\)；各素在 \([A^{.166050+o(1)},A^{.167492+o(1)}]\)。\(e\sim E=A^{.061696\pm.000010+o(1)}\) 在本支小于每枚左、右素，\((e,A)=1\)。本稿把**带原 \(e\) 的一阶问题**归到真实商 \(t=(A-n)/b\) 的一个指定有号函数，给出该商对全部 \(h\le A^{.00035}\) 的真单位中心，另证三素命中本身在有体积的无符号盒中确不小。**并未估去 \(e\asymp E\) 上的有号函数**。不借 #571–573，亦不平均 \(A\)。

写 \(\Lambda\asymp XYZW\asymp_{\log} A,\ L=\log(2A)\)，以 \(\sum_{\bf x}\lambda_{\bf x}\) 表示真实四槽的固定标签，不在 \(n\) 上用任意外表替代它；有界对数幂可照保。三素 \(b\) 的原序、任意固定 \(\beta_{pv}\)（不必在 \(p,v\) 间分离）、\(\log b\) 及只见右列的固定权可留。先在真实独立盒上写；可保 \(m=YZW\) 的原硬区间、\(n\) 的原硬区间。下面可再让每个 \((b,h)\) 选各自一个整数 \(n\) 区间，包括与 \(bt=A-n\) 等价的一个真商区间。有界多个区间分别计费。固定源若另带比较，其每个所用式的分离须按下文的真正变量进行。

### 1. 真三素模数本身在平方根内；在原两份左积上作一次有号比较

记 \(C_b(J)=\sum_{{\bf x}:n\in J}\lambda_{\bf x}{\bf1}_{b|A-n}\)；\(t\) 只在这一真命中支取整。设 \(1\le h<A^{.1660}\) 是一个固定整数，则与所有真 \(b,n\) 互素。每个 \(b\) 可任选 \(t\equiv j_b(h)\)。记 \(r_b=A-bj_b\)，若 \((r_b,h)>1\) 两边均为零。对原真 \(XYZW\) 有
\[
 \sum_b\sup_{j_b,\ J_b}\left|
 \sum_{{\bf x}:n\in J_b}\lambda_{\bf x}
   \left({\bf1}_{b|A-n}-{{\bf1}_{(n,b)=1}\over\phi(b)}\right)
   {\bf1}_{n\equiv A-bj_b\ (h)}
 \right|\ \ll\ \Lambda A^{-.000400}.                                      \tag{1}
\]
\(h=1\) 包含完整未扭三素首量。\(h\) 不同不误作同一检验；至 \(A^{.00035}\) 的全部 \(h\) 先合绝对值，只剩保守 \(-.000050\)。特别不把 (1) 的绝对错差当成相对 \(1/h\) 的错差。取外权做极化可随 \(b,j_b,J_b\) 保留任意有界相位。

证明：以 \(u_1=XY\asymp U,\ u_2=ZW\asymp V\) 实并两列，\(UV=\Theta(\Lambda)\)，\(\log_A U\in[.441366,.441406]+o(1)\)。各物理整数的真素对表示至多两种。在每个共同模式内可允许两张原左积表各为任意有界数组，不要求素内再分离。若另有原 \(m=YZW\in I\) 的硬门，则须**在合 \(XY\) 之前**先把 \(Y\) 与 \(ZW\) 的乘积门作实 Mellin 分离，于 \(Y\) 和 \(ZW\) 只加共同的单位模频，再合两表。\(n\in J_b\) 的两端亦然：端点取半整数，令对数坐标的阶跃与半径 \(A^{-3}\) 的光滑单位核卷积，仍在每一真实整数上精确。截于固定 \(\log A\) 宽盒中的两个端点，其 Fourier 包在 \(|\tau|\ge1\) 为 \(O_K(|\tau|^{-1}(1+A^{-3}|\tau|)^{-K})\)，在低频为 \(O(\log A)\)；即使端点是 \(b\) 或 \((b,h)\) 选的，公共绝对包的一范也只 \(O(\log^{O(1)} A)\)。这与有限比较的 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 同样保原端点，不把硬窗先压成一条无 \(b\) 的任取实权。下面每一模式的 \(u_1^{i\tau},u_2^{i\tau}\) 进各自真表，一范只在有固定幂余处照乘。

括号精确是 \(\phi(b)^{-1}\sum_{\chi\, (b),\,\chi\ne 1}\chi(n)\bar\chi(A)\)，其中主位保 \({\bf1}_{(n,b)=1}\)，不假 \(X\) 与右素永不相等。\(h\) 处只在 \(r_b\) 单位时以 \(\phi(h)^{-1}\sum_{\psi(h)}\psi(n)\bar\psi(r_b)\) 展开。**先固定 \(\psi\)**，它在 \(u_1,u_2\) 各是真共同输入；各真实 \(b\) 上不同的 \(\psi(r_b)\) 只是界1的外系数；再合 \(\phi(h)\) 个角色恰还前因，故 (1) 不虚耗 \(h\) 或声称可同时任选各 \(h\) 的整表。

给真导子 \(f|b,\ f>1\)，写 \(b=f g\)，\(b\) 方免，\((f,g)=1\)。根据三个已知大素的非空活位分至多七种，而非将许多 \(b\) 假作本原；令 \(f\sim F\)。固定真实 \(g\) 后，\({\bf1}_{(n,g)=1}\) 在 \(XY,ZW\) 各自补零，然后才放大 \(f\) 的两个正范。对本原 \(\chi_f\) 在所有实际 \(f\) Cauchy；[经典本原乘性大筛，Bombieri–Davenport 形式](https://kskedlaya.org/ant/chap-largesieve2.html) 给 \(\sum_{f\lesssim F}\frac f{\phi(f)}\sum_{\chi_f}^*|\sum_{k\sim U} a_k\chi_f(k)|^2\ll(U+F^2)\sum_k|a_k|^2\)，另一臂 \(V\) 同理。真 \(1/\phi(f)\) 以 \(1/F\) 还一次，\(1/\phi(g)\) 在真实 \(g\) 上的总和仅对数幂（\(g=1\) 仅一次）。归一 \(\Lambda\) 的界因而为
\[
 \ll L^{O(1)}\left\{F^{-1}+U^{-1/2}+V^{-1/2}+F/\sqrt{\Lambda}\right\}.
                                                                            \tag{2}
\]
原 \(f\) 至少一枚大素，最大可为完整 \(B\)；四项实指数至多
\(-.166050,\ -.220683,\ -.279297,\ -.000408\)，均容真实 \(o(1)\)。真 \(\sup\) 用每个 \(b\) 有限的实际余类与顺序端点选定之后再作上面的同包计算。这证明 (1)，未在原四左素谱权上施加秩或预选支持。

### 2. 原四真素的商分布不是均匀整数；可测出实际非小的局部偏置

在本节采用原可作 Siegel–Walfisz 的素标签（真素区间，允许固定次对数与有界变差；不是任意逐素指定的振荡权）。对 \(j\bmod h,\ J\) 记 \(C_b(h,j;J)\) 是上述 \(C_b(J)\) 再要求 \(t\equiv j(h)\)。全部 \(1\le h\le H_*=A^{.00035}\) 与所有真实 \(b\)，有
\[
 \sum_{h\le H_*}\sum_b\sup_{j,J}
 \left| C_b(h,j;J)-
    {{\bf1}_{(A-bj,h)=1}\over\phi(h)}\,C_b(J)\right|
 \ll_K \Lambda L^{-K}\qquad(K>0).                                          \tag{3}
\]
两项的 \(J\) 始终相同。对 \(h\) 范围先用 (1) 两次，一次是本 \(h\)，另一次是 \(h=1\) 给 \(C_b(J)\)，代价不超过 \(O(\Lambda A^{-.00005})\)。现两票都有 \(1/\phi(b)\)。删除各自的 \((n,b)=1\) 门仅可能删 \(X\) 在固定 \(b\) 的至多三枚素，完整未筛的绝对真行 \(\ll\Lambda A^{-.166050+o(1)}\)；乘 \(H_*\sum_b 1/\phi(b)\) 仍有幂余。于是只须证通常的小模平均
\[
 \sum_{h\le H_*}\sup_{(a,h)=1,\ J}
 \left|\sum_{n\in J}\lambda_{\bf x}
       ({\bf1}_{n=a(h)}-1/\phi(h))\right|\ll_K\Lambda L^{-K}.              \tag{4}
\]
这里的和是全部真 \({\bf x}\)，且 \(n\) 与每个这样的 \(h\) 自动互素。在模 \(h\) 的非主角色中只按其本原 \(f>1\) 收一次；递增 \(h\) 时 \(\sum_{h\le H_*, f|h}1/\phi(h)\ll L^{O(1)}/\phi(f)\)，由 \(\phi(fj)\ge\phi(f)\phi(j)\) 即得。\(f>L^{C_K}\) 的档用 (2) 同样的两列及区间共同包，此处 \(F\ll H_*\)，只在 \(1/F\) 项选择大 \(C_K\)；不把乘数 \(A^{o(1)}\) 花在它前面，所有计数仅固定对数幂。\(f\le L^{C_K}\) 则不展开高 Mellin 频：固定另三枚实素，在剩余一真素的原硬段用 [Siegel–Walfisz](https://kskedlaya.org/ant/chap-errorbounds2.html)；额外 \(n\in J\)、\(m=YZW\) 硬门给它的仍是一个区间，有限端点可取交。去 \(p|A\) 仅 \(O(\log A)\) 个素。对原固定对数权分部求和，任意大的对数精度可覆盖全部 \(f,\chi_f\) 及完整 \(\sum_b1/\phi(b)\) 的对数数目。若两积输入任意，则只保 (1) 与其中真实 \(n=a(h)\) 的参照，不偷用 (4)。

(3) 有具体非小的一阶校准。在原允许区域内取每个真左、右素区间有固定相对宽度、其乘积留在原硬窗的一块真子盒；若三右素池重叠，可先各取固定互不交且有序的子段，并确保始终符合 31.16 门。取各槽单位正权。由素数定理和每固定 \(b\) 最多删除三枚左素，\(h=1\) 的 (1) 给
\[
        {\cal C}:=\sum_b C_b(I)\ \asymp\ \Lambda/(\log A)^7 .               \tag{5}
\]
这里比较的是真 \(XYZW\) 与三枚右素**同时**命中的一阶人口；不是以全体整数的平方模型声称其非小。任意尖盒无一律下界，带符号权亦无此正性。再取最小的 \(\rho\nmid A\) 的素数；因 \(A\) 偶，它为奇素，且 \(\rho\ll\log A\)（否则所有该段素数乘积超过 \(A\)）。于是 \(\rho<H_*\) 且 \(\rho\nmid b\)。对 \(j=0\) 用 (3)，真正的 \(\rho|t\) 命中人口与错误的均匀整数预测 \({\cal C}/\rho\) 之差为
\[
    {{\cal C}\over \rho(\rho-1)} +O_K(\Lambda L^{-K})
              \ \gg\ \Lambda/L^9.                                         \tag{6}
\]
它是对**没有保原单位洞**的简单替代模型的实物理下界；不是对正确 \(D_{eb}\) 或 Möbius 有号首量的下界。(3) 的 \(\phi(h)\) 才是正确正规，且 \((h,A)>1\) 时 \(j=0\) 本来就禁。

### 3. 真正原始首量成为一个已知非小人口上的有号整除余项

保原全部 \(e\in I_b\subset[E,2E],\ (e,A)=1\)，令 \(B_b\) 为原固定三右素权（包括所需的总负号与 \(\log b\)）。对每个 \(b\) 定义真实商上的给定函数
\[
        W_b(t)=\sum_{\substack{e\in I_b\\(e,A)=1}}\mu(e)
                         \left({\bf1}_{e|t}-{1\over\phi(e)}\right).
\]
则原目标一次量准确满足
\[
 \sum_{{\bf x},b,e}\lambda_{\bf x}\, B_b\mu(e)\,D_{be}(n)
   = \sum_b B_b \sum_{{\bf x}: b|A-n}\lambda_{\bf x}\,
                          W_b\!\left({A-n\over b}\right)
      +O(\Lambda A^{-.00039}).                                             \tag{7}
\]
允许固定个原硬 \(m,n\) 门、原 \(I_b\) 和 \(B_b\) 不必在三素内分离；不把式子用于任意依 \(e,m\) 的 \(\lambda_{m,e}\)。因为 \((b,e)=1\)、\((n,e)=1\) 在**真四素**上成立，逐真 \(e,b\) 有等式
\(D_{be}(n)={\bf1}_{b|A-n}({\bf1}_{e|t}-1/\phi(e))+
 D_b(n)/\phi(e)\)；第一项在未命中时整个定义为0。最后一项合 \(e\) 只还 \(O(\sum_{E\le e\le2E}1/\phi(e))=O(1)\)，然后按 (1) 的 \(h=1\) 和原 \(B_b\) 取一份有号比较。亦可给每个真实 \(e,b\) 任意有界权代 \(\mu(e)\) 得相同类型的**比较**，那当然不等于其高段已估。用真 Möbius 时，前稿 mobiusconductor §1 由[经典 Mertens 估计](https://arxiv.org/pdf/1506.01945#page=4) 推出的均匀 Möbius 界还给 \(\sum_{e\in I_b,(e,A)=1}\mu(e)/\phi(e)\ll_K L^{-K}\)；此处于 (7) 无需先借它。

故冻结目标在这一实格内，等价于估 (7) 右边这一项到任意负对数精度，不需对所有带号函数或每个 \(b\) 单独成立。可从 \(W_b\) 扣有 \(\ell^1\) 有界系数的低整除组合 \(\sum_{h\le H_*} c_{b,h}({\bf1}_{h|t}-{\bf1}_{(A,h)=1}/\phi(h))\)，或每个 \((b,h)\) 一个真 \(j,J\) 的相应中心，按 (3) 在原正/负票同窗重新支付；甚至 \(\sup |c_{b,h}|\le L^C\) 即可，因为 (3) 先在 \(h,b\) 逐项取模。**实际 \(e\) 大于 \(H_*\) 达固定幂；(3) 不给它们的同时概率。** 此处的新一阶可见量、校准下界和未付余项分别是 (3)、(5)–(6)、(7)，既不是旧 Gram 的另一窗口也不是 Goldbach 首项的闭合。
