# Dominant prime powers and complete endpoint progression bounds

Each estimate retains the actual fixed input and the original prime tables at Codex baseline `5cde371d`. Different positive comparisons are not intersected. In particular, complete original sums, differences of signed halves, and restricted pairing matrices are listed separately.

- The full unretwisted original Salié sum is bounded on the actual integer product-shell family having a dominant prime power and cofactor at most A^.2440. This includes the true highest quadratic band in that family, not the general ordinary family without a dominant factor.
- In the real highest-conductor shell, the difference of the two original Jacobi-sign halves is small (an extra true quadratic twist). The unretwisted ordinary sum of those two halves is not inferred from this difference.
- In the full original designated-side comparison, a wider initial conductor segment has actual one-arm energy and a narrower one can be paired with an uncut other arm. The equal high primitive diagonal is also bounded in the same parent, not the high unequal sum.
- For the entire product shell, including true prime-power overlap with the four original primes, original unit-point modes in low-operator-norm quotient matrices are bounded. This includes actual specified high Jacobi ratio characters and genuine Jacobi gates; not the entire Salié kernel.
- Fixed-A mixed marks at the actual physical unit element: true equal and lower-difference classes, bounded physical pairing matrices, and specified denominator families have deterministic bounds. A probability Haar identity is not substituted for the remaining wide physical sum.
- A true Farey factorization at fixed A gives a signed estimate when the strictly defined unmarked real wave is paired with a complete original other arm. There are also separate partial one-arm marked-energy cases; the actual wide mixed pair remains.
- In the true same-axis auxiliary four-prime midpoint representation, the full small quotient-conductor ranges and specified lists of high characters are controlled. This is a geometric expansion, not elimination of the highest new spectral class.
- The actual auxiliary whole Jacobi shell of reduced conductor at most A^.4475 is bounded with full original sources and full multiplicative-ratio support inside that shell. Ordinary highest conductors are still open.
- Two actual negative horizontal references are kept as their own continuous-variable integrals. In the original ordinary marked geometry, a short physical endpoint is bounded at all frequencies, and specified true smaller dual frequencies are bounded in balance.
- In the genuine balanced auxiliary raw endpoint comparison, the original nonunit frequency progressions and bounded true full unit-progressions matrices are estimated after correct reference accounting. The wide double-unit full progression sum remains open.

Sibling coordination: reviewed counterpart head [`7cd35cb`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/7cd35cba0c7c807f4022049e25c00a8a69e2e0a8) and the required handoffs are unchanged; see the [preceding batch](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f22ce0728fb8484c69090ca40eb099f1d78e6291/collab/dot/2026-12-19-fixed-target-clocks-and-auxiliary-origins.md). No withdrawn full-right or #531 T56° estimate is used. The frozen Goldbach proposition and its Lean proof are both open.

---

## ellrawleftsaliedominantpower

# 有一个主素幂的整个原 Salié 和：不扭真正 \(k\)，允许真实 Jacobi 壳

固定同一充分大的偶数 \(A,\ A_0=A/2\)。用 matchedcentral 的 A 档、centralgeodesic（CG）(1),(2),(5)、midpointroots（MR）(1)–(4) 与 saliecore（SC）(1)。取完整原乘积档 \(w=v|l|\asymp W=S^2\)，全 \(G_i\le F,\ J_i\le H\)，原真四素 \(B_i=p_i d_i,\ L=B_1B_2,\ h_i=g_i j_i,\ E=h_1B_2-h_2B_1\ne0,\ (A E,L)=1\)，以及原每臂有向素 \(p_i-d_i=\pm g_i\ell_i,\ \ell_i\asymp N/F,\ 0<|h_i|<\min(p_i,d_i)\)。正平方归一始终 \(\mathcal D=N^4S^2\)。原四异有号和先四色分离，共同实模式、原输入与真实匹配总份额均不变。以下是**未额外扭曲的、包括所有真实 Salié \(k\) 的整值**；不是两个 Jacobi 半和之差，也不是一组 \(\xi^2=1\) 的部分 Fourier 系数。

令 \(Y=A^{.2440}\)，只看满足
\[
 \text{存在 }P_*=\varpi^a\parallel w,\ a\ge1,\quad
                         h_*:=w/P_*\le Y                                \tag{1}
\]
的全部实体整数 \(w\)。因 \(W\gg Y^2,\ h_*<\min(p_i,d_i)\)，\(P_*\gg W/Y>Y\) 且它唯一。每个这样的 \(w\) 仍在同一 \(s,z\) Fermi 几何中合**所有**真实互素因子分割和四臂反号选择。设 \(\delta=(c,A_0E)\)、\(m=c/\delta,\ \kappa=\prod_{\rho:\,v_\rho(m)\ {\rm odd}}\rho\)，其中 \(c\) 是 \(w\) 去掉 \(2L\) 支撑后余正整数（SC 的原定义）。可对每个 \(w\) 事先或事后给一个任意函数 \(T_w(\delta,\kappa)\)，\(|T_w|\le1\)，对合上述整个 \(k\)、整个原几何，未带该行参数之外的自由测试。特别各 \(w\) 的任意真 Jacobi 区间或确值，**包括 \(\kappa=w\)**，单独或成并均允许。则整贡献平方规格
\[
                      \lesssim A^{-.00214+o(1)}.                         \tag{2}
\]
未加附门时 (1) 本身在乘积档有正比例，而非仅一个附加移频；这不代表所有素因子均中等、允许 \(v,|l|\asymp S\) 的其余实体也小。CG 的原长整数 Poisson 不容按 \(w\) 任换筛，因此此处要在取正范后重做一份整数大筛，不能仅以 (1) 使较短因子小就套其已刊有号片。

## 1. 一个真大素幂及一个完整的小余因子

对原每对真输入先独立付 \(\varpi\mid 2 A_0 E L\) 的全部行：此为已定非零整数，可能的 \(\varpi\)、指数 \(a\) 的总数只软多，再有至多 \(O(Y)\) 个真 \(h_*\)。每个 \(w\) 的有向根/实体分割只软多，在**原物理端**逐项有界，CG(2)/MR(2) 的本档 Fermi 绝对质量 \(\lesssim1\)。真几何数每端 \(\lesssim N^2J_i\)（两素定后读 \(g_i|p_i-d_i\ne0\)），故这一价连任何模 \(\le1\) 的完整行权为
\[
                            Y J_1J_2/W\lesssim A^{-.08280+o(1)}.        \tag{3}
\]
这也付恢复比较时的同一坏集合；不能把含 \(\varpi\mid E\) 的筛留在一份已分离的正方里。

在其余行 \(w_L=1,\ \varpi\) 为奇素且不整 \(A_0 E\)。设 \(c_0\) 为 \(h_*\) 的奇部，故 \(\delta=(c_0,A_0E)\)，\(\kappa=\kappa(c_0/\delta)\varpi^{a\bmod2}\)。于是先把每行的 \(T_w\) 改成只依 \(w,\, (c_0,A_0E)\) 的有界函数（依上述规则取，偶 \(\varpi\) 处任取模 \(\le1\) 延拓）；按 (3) 原坏行亦可全部纳入该比较的原物理核，无需再剔 \(\varpi\mid E,L\)。这里没有把它们当作真正的高 \(\kappa\)。因为 \(P_*\) 是 \(w\) 的**整个**一素幂，每一实际互素因子分割必须把它整个放在一个因子；同时转至另一真有向端即可把较小侧写为 \(v\)、较大侧为
\[
              |\lambda|=bP_*,\qquad v b=h_*,\quad(v,b)=1.               \tag{4}
\]
两个端上真有限逆相符号依 CG(1) 各用自己的号，转端也转真实实坐标 \(x=x_\pm+y z,\ y=s/(LW)\)。较小侧无原左素，\((v,d_i)=1\) 自动；只让真正 \((\lambda,p_1p_2v)=1\) 的源非零。\(d_i\mid\lambda\) 不必禁止。由 CG(1)，此页每臂的有限相是 \(e_{p_i v}(\epsilon A h_i/(d_i bP_*))\)，实相为 \(e(Ah_i s z/(B_iW))\)，在固定实点落入本端系数 \(\alpha_i\)，不看 \(b,P_*\)。径权则可由 CG(2) 的共同正包 \(B_*(s,z)\) 罩（上确取固定倍窗之一阶差），\(\int B_* dz\,ds/s\lesssim1\)。从未给两端不同的实点，亦未令长整数仍在某个不准平移的已截 Abel 谱窗。

在 (4) 定 \(v,b\)，真实 \(c_0\mid vb\) 与 \(B_i\) 互素。任何上段允许的 \(T_w\) 都可用有限除数反演写成 \(\sum_{e|c_0} C_w(e){\bf1}_{e|A_0E}\)，\(|C_w(e)|\le\tau(c_0)\)，共有软多项。对每个 \(e\)，指示恰为同一有限平均
\[
 {1\over e}\sum_{\xi(e)}e_e\!\left(\xi A_0h_1/B_1\right)
                 \overline{e_e\!\left(\xi A_0h_2/B_2\right)} .          \tag{5}
\]
这些单臂相可以依真实 \(v,b,e,\xi\)，不依 \(P_*\)。因此在两臂同数据的 Cauchy **之前**，所有任意的 \(w\) 筛、\(P_*\) 的素幂与互素条件、\(C_w(e)\) 均只是共同行权或软个这样的权。取 Cauchy 后可把正 \(P_*\) 和扩到对应整正区间的所有整数 \(n\)，只保 \((n,v)=1\)；本臂的 \(p\nmid n\) 是下述倒相的零延拓。扩表并不声称原真素幂均布。对 \(e,\xi\) 的正票在每个 \(v,b\) 是软多个**平均**，不可把它们改成一个看 \(n\) 的几何权。

## 2. 进程上的真实小素表和一次共同的 \(v\) 正交

取 \(v\asymp V,\ b\asymp B,\ VB\ll Y,\ n\asymp W/(VB)\)，固定 \(s,z,v,b,e,\xi\) 及本臂。将 (5) 的本臂乘子并入其 \(\alpha_i\)。固定 \(n\equiv t(v)\) 的真单位类，写 \(n=t+v y\)（\(v=1\) 为一类）。在模 \(p\) 上的完整函数，作为 \(y(p)\) 的表，为
\[
 H_{p,t}(y)=
 {\bf1}_{p\nmid t+vy}
 \sum_{i:p_i=p}\alpha_i
 e_v\!\left(\epsilon A h_i/(B_i b t)\right)
 e_p\!\left(\epsilon A h_i/(d_i vb(t+vy))\right).
\]
因为 \(p>N^{1-o(1)}>vb\) 且 \(p\) 不整 \(A h_i d_i\)，其加性常数恰 \(-p^{-1}\sum_{i:p_i=p}\alpha_i e_v(\epsilon A h_i/(B_i b t))\)。合所有 \(p\) 每行 \(\lesssim NJ\)，故全 \(v,b,t,y\) 的常表，按原正二规范仅 \(\lesssim(J/N)^2\)：每个 \(v,b\) 的 \(n\) 总长 \(W/(VB)\)，而 \(v,b\) 共有 \(O(VB)\) 对。不要把全一相的平均当作逐个素内为零。

对各 \(p\) 的非零加频 \(k/p\)（不是 SC 的 \(k\)），跨不同素都既约、两两距离 \(\gg N^{-2}\)。在 \(y\) 段长度 \(T\ll W/(V^2B)\) 上真实加性大筛给 \(O(W/(V^2B)+N^2)\) 乘这些 Fourier 系数的计数平方和。此处 \(W/(V^2B)\gg W/Y^2\gg1\)；也可用长度 \(W/(V^2B)\) 的正光滑帽、Poisson 后的平方快降核与 \(N^{-2}\) 间隔逐行求和直接证。依照概率 Fourier 对每个 \(p,t\) 的原表 Parseval，在 \((t+vy)^{-1}(p)\) 完整单位页上再作正扩至全加性页，有
\[
 \sum_{k(p)}|\widehat H_{p,t}(k)|^2
 \ \le\ \sum_{x(p)}
   \left|\sum_{i:p_i=p,\ h_i/d_i=x(p)}
             \alpha_i e_v(\epsilon A h_i/(B_i b t))\right|^2.           \tag{6}
\]
(6) 的 \(1/p\) 是先前概率 Parseval 自带，第二处加性 Parseval 恰抵；不把首个 Fourier 大筛多乘一 \(p\)。在右边合 \(t\in U_v\)，用 \(t\mapsto\bar t\) 的置换后，正扩至全加性页 \(v\) 再正交。这里 \(\alpha_i\) 虽依 \(v,b,e,\xi\)，与 \(t\) 无关，故得到 \(v\,\mathfrak E(p,v)\) 的真上包。同一平方内两个输入满足
\[
 p\mid j_1\ell_2-j_2\ell_1,\qquad
 v\mid A(h_1d_2-h_2d_1).
\]
首式来自 \(d_i\equiv\pm g_i\ell_i(p)\)（本臂同一个真方向），后式仅除去模 \(v\) 的真实单位 \(p,d_1,d_2,b\)，没有除 \(A\) 或 \(h_i\)。原 \(\alpha_i\) 及 (5) 的单相仅在此时取模。CG(5) 的实际回读给
\(\sum_{v\sim V,p}\mathfrak E(p,v)\lesssim N^2J(J+F+V)\)：第一载体非零时先读 \(p\)，第二不能为零（真 \(d_i\) 大素和 \(|h_i|<d_i\)），再读整个 \(v\)；第一为零而第二非零只花 \(N(N/F)JG^2\)；两个均零才真有 \(O(V)\) 个 \(v\)。本端真实 \(g,\ell,j\) 未挪到对边。

## 3. 真整 \(k\) 的范围与归一

合 \(b\sim B\) 只收 \(B\)；对每个 \(v,b\) 的软多个 \(e\mid vb\)、每个 \(e\) 的概率 \(\xi\) 收费仍软，因为 (6) 后的库存不看它们。在一端的原正二范，非零加频因此至多
\[
 {B V\over N^4 W}\left({W\over V^2B}+N^2\right)
                    N^2 J(J+F+V)
 =\left({1\over V N^2}+{VB\over W}\right)J(J+F+V).                    \tag{7}
\]
另保前述 \((J/N)^2\)；定 \(V,B\) 后共用实包只积一次。两端经原 Cauchy 各开一次根。令 \(VB\ll Y,\ V\lesssim Y,\ J_i\le H,\ G_i\le F\)：(7) 次组的三项分别受 \(Y H^2/W,\ Y H F/W,\ Y^2 H/W\) 控；头组 \(\lesssim[H(H+F)+H]/N^2\)。十六原 PQ 角中 \(\max(2h+.2440-2\sigma)=-.082808,\ \max(h+.4880-2\sigma)=-.002146,\ \max(2h-2\nu)=-.210320\)，并已含 (3) 两次；软合所有档即 (2)。本稿既未假短端 \(v\) 只取素，也未将两端在不同的真实 \(n\) 上取均值。

普通乘积区间例如 \([W,2W]\) 的确有 \(\gg W\) 个满足 (1) 的整数：对 \(h_*\le Y\) 取真素 \(P_*\in[W/h_*,2W/h_*]\)，均 \(>Y\) 且足够大。通常素数定理给每段至少 \(cW/(h_*\log W)\)，是倍档而非短进程；同一整数至多一个这样的素。求和 \(\sum_{h_*\le Y}1/h_*\asymp\log A\) 即得。这里的正比例说的是 \(w\) 的真实库存，**不**声称在每幅未知原权上承载固定比例。对任何既定四素与两钟，取 \(h_*=1,\ P_*\nmid 2A_0EL\) 还给 \(\gg W/\log W\) 个真正 \(\kappa=w\) 实例，(2) 是这些和更广 (1) 的原未扭完整 Salié 首矩。不能反推普通中等素因子的 \(v,|l|\asymp S\) 满带抵消，也没有完成冻结引理。


---

## ellrawleftsaliefulltwist

# 真最高 Jacobi 壳的整 Salié 变量：两半符号比较与严格越过平方根的同母 Gram

仅用同一固定偶数 \(A\)、\(A_0=A/2\)、matchedcentral A 档的原完整 \(j\) 光滑钟、MR(1)–(4) 与 SC(1) 的原 Salié 和。本稿的相消在**实际 Salié 求和整数** \(k\) 上，不是 ellrawleftsaliewholegram 22:32:09.232661Z（WG）中的指定两臂商角色。固定原整乘积档 \(w=v|l|\asymp W=S^2\)（所有原分解与两号），不另挑 \(v,|l|\) 的短档。每臂 \(B_i=p_i d_i,\ |p_i-d_i|=g_i\ell_i,\ g_i\asymp G_i\le F,\ell_i\asymp N/F,\ h_i=g_i j_i,\ 0<|j_i|\asymp J_i\le H,\ (A,B_i)=(h_i,B_i)=1\)。原四异有号和按原真实固定概率的四色恒等先分两臂；各自的 dyad 可异，系数和实相如 CG/PP，尤其每个给定几何的 \(j_i/J_i\) 帽一致光滑、任固定阶的导数只软。**此处不能以任意逐 \(j_i\) 模一数代替原帽。**

令 \(\eta=.0006\)，留实际 SC(1) 的**全部**
\[
              \kappa\ \ge W A^{-\eta};                                    \tag{1}
\]
可乘任何仅取决于其真实 \(\delta\) 与外行的有界权。SC(1) 的奇模 \(m\) 与 Jacobi 系数 \((k/m)\) 均为该原记录自己的。将其中所有真实 \(k\in U_m\) 按 \((k/m)=+1,-1\) 分成两半，各半仍带原 signed summand（负半有自己的负号）。**这两个整宽贡献的差**在原 \(1/(N^4S^2)\) 平方标尺 \(\lesssim A^{-.00074+o(1)}\)。亦即把 SC(1) 中已存在的 Jacobi 再乘同一个 Jacobi 后，整 \(k\) 的（通常无扭）归一 Kloosterman 在同一真最高壳有号合计小；原 Jacobi 扭的两半**和**即原低偶正首矩的这片，仍没证明小。以下也允许逐 \(\delta\) 在整 \(k\) 上乘其它本原导子 \(\ge W A^{-\eta}\) 的真正单位群字符。相比 WG 的 \(.3250\) 任意表，这里真实正能能在最大 \(\kappa\)、全 \(G_i,J_i\) 上承担 \(S A^{.0003}\) 的物理算子范。

## 1. 原普通最高壳所需的正平方，先去掉不能穿过带号展开的行权

在 WG §1 的 \(w=2^\alpha w_L c,\ (c,2L)=1\) 中，\(\delta=(c,A_0E),\,m=c/\delta=\kappa b^2,\ E=h_1B_2-h_2B_1\ne0\)。由 (1) 必有 \(2^\alpha w_L\delta b^2\ll A^\eta\)，所以 \(w_L=1\)（每个左素 \(\asymp N\gg A^\eta\)），且 \(D_A=(w,A_0)\le 2^\alpha\delta\ll A^\eta\)。这是由实际最高壳推出的支持，不将旧门下的假稀度搬来。先定每个真 \(D_A|A_0\)，总软多。对给定 \(w\) 枚举每臂的一组实际反号，将 \(R_i(B_i)\) 定为正号素取 \(+1\)、负号素取 \(-1\)。令
\[
 y_i=A_0h_i\overline{B_i}\pmod w,\quad
 Z_i(y)=\!\!\sum_{y_i=y}\! a_{i,j_i}\,e_{B_i}(A_0 h_i R_i\bar w)
                  e(A h_i s z/(B_iW)),                                  \tag{2}
\]
保 \((w,B_i)=1\)。其中 \(s\) 是正紧实高度（非素），\(z\in\mathbb R\)，原 \(a_{i,j_i}\) 含真实 \((p_i,d_i,g_i,\ell_i)\) 权与光滑短钟，未含 \(w\) 的任意几何门。原共同正径 \(d\mu_w\) 为 WG §1 的 MR 中点核。高 \(\kappa\) 的精确图在 §4 的物理矩阵上处理，**不能先在 (2) 正能中逐 \(j_1,j_2\) 裁边**。

每一端充分正能
\[
 {\cal E}_i^0=(N^4S^2)^{-1}
     \sum_{\substack{w\asymp W\\(w,A_0)=D_A}}
          \int\sum_{y(w)}|Z_i(y)|^2d\mu_w .
\]
可在此正平方中以固定非负光滑倍档帽覆盖原 \(w\) 区间，任何只看 \(w\) 的根重、原有界 \(w\) 权先以软上包取掉（固定号的 \(R_i\) 在 \(w_L=1\) 时只依本几何）。写 \(w=D_A q,\ A_1=A_0/D_A,\ Q_0=W/D_A\)。原 \(q\perp A_1\)，于是 \(y\) 的实际支持 \(D_A|y\) 与 \(h_i/B_i\bmod q\) 完全一一，对应 \(y/D_A=A_1 h_i/B_i(q)\)。左相恰改为 \(e_{B_i}(A_1 h_i R_i\,\bar q)\)，因 \(D_A\perp B_i\)。**现可在未开正方的这一重新标记的 \(h_i/B_i(q)\) 能量上**扩到所有光滑 \(q\asymp Q_0\)，不需 \((A_1,q)=1\)（人工行采用刚给的重新标记定义，而非仍以不可逆乘数识别物理位置）。保本端实际 \((q,B_i)=1\)。实相仍 \(e(Ah_i s z/(B_iW))\)，径权只看 \(D_Aq/W=q/Q_0\)。不能在展开的某一异号对上直接去此孔。下文只在扩后的完整正方求上界。

固定一端，略下标 \(i\)，令 \(G,J\) 为它的真 dyad。字面相同 \(h/B=h'/B'\) 迫 \(B=B',h=h'\)，\(\#(b,b')\lesssim N^2J\)；每对至多 \(O(W)\) 个 \(q\)，归一 \(\lesssim J/N^2\)。非字面相等但 \(B,B'\) 共至少一素时 \(q|E_{bb'}=hB'-h'B\ne0\) 只软多，故归一 \(\lesssim J^2/(N S^2)\)。它们是这个真实自平方的重合，不混作原四异低谱。在任意 \(q\) 全行上，所有真几何至多 \(NP G=N^2G/F\)（\(P=N/F\)，给一枚左素、\(g,\ell\) 再读另一枚），任意非零 \(E_{bb'}\) 的原 \(q\) 也只软多个，故不求消相即可用
\[
 {\cal E}_i^0\ \lesssim\ J/N^2+(G/F)^2J^2/S^2 .                         \tag{3}
\]
每个真实 \(q\) 的共同 \(\int d\mu_{D_Aq}\lesssim1\)。直接乘 \(S A^{\eta/2}\)，若 \(J\le \sqrt S A^{-.001}\) 或 \(G\le F A^{-.005}\)，(3) 在全十六角已给负幂，详见 §5。这也覆盖小于单位的后续商窗。硬情形假 \(J>\sqrt S A^{-.001},\ G>F A^{-.005}\)。

## 2. \(q\) 由短真整数读回后，完整两钟的零频可保

只余同臂自平方中四枚全异的 \(B_1,B_2\)，现在 \(h_i=g_i j_i\) 的两 \(J_i\) 都是本臂的同一 \(J\)、两 \(G_i\) 也同一 \(G\)。此时自动 \((E_{12},L)=1,\ L=B_1B_2\)（每处 \(0<|h_i|<\min(p_i,d_i)\)，真既约），故 \(q|E_{12}\) 后 \((q,L)=1\) 自动，**没有残余的素孔要从 \(t\) 或连续积分中偷去**。令
\[
 E_{12}=g_1 B_2j_1-g_2 B_1j_2=q t,\quad t\ne0,\qquad
 T_0=N^2 GJ/Q_0,\quad |t|\lesssim T_0 .                                 \tag{4}
\]
把 \(R_L\bmod L\) 取成其在两 \(B_i\) 为各自 \(R_i\) 的 CRT。给定 \(j_1,j_2,t\) 后 \(q=E_{12}/t>0\) 唯一，真两个有限相的积是
\(e_L(A_1 E_{12}R_L\bar q)=e_L(A_1 tR_L)\)；这是可重新对所有短 \(t\) 合相的关键。未先对 \(q\) 或这两几何取绝对。

设 \(Z=A^{.0605}\)。在 \(|z|>Z\)，原同一 A 档正 Abel 核给每个 \(w\asymp W\)
\[
 \int_{|z|>Z}d\mu_w\ \lesssim A^{-\gamma},\qquad
 \gamma=.640\big(.6065-\sqrt{.6065^2-4(.0605)^2}\big)>.00780328 .
\]
确中点 \(P=(w/W)s(1+z^2)-1/(4(w/W)s)\) 在大 \(|z|\) 有 \(|P|\asymp z^2\)，径支 \(\rho\ge2\log|z|-O(1)\) 且原 \(K_+\) 沿垂足积分给 \(O(1/|z|)\) 乘上述增益；再用实际 \(s\) 紧段、\(z\) 多项式支积分。参 NI（ellrawleftnativeincidence 20:57:58）§1 与 CG(2) 的明确径密度，不把此尾混给另一球母。用 (3) 的证明即得尾正能 \(\lesssim A^{-\gamma}(J/N^2+J^2/S^2)\)。

在 \(|z|\le Z\) 固定 \(s,z\)，按 \(0<|t|\asymp T\) 及两号分档。以 \(a_1=g_1B_2,\ a_2=g_2B_1,\ E(x,y)=a_1 x-a_2 y\) 记连续变量。原整 \(j_1,j_2\) 的权是两 \(J\)-光滑紧帽乘
\[
           \Phi_{s,z}(E(x,y)/(tQ_0))\, e(A E(x,y)s z/(LW)).
\]
\(\Phi\) 是扩后光滑的 \(q/Q_0\) 帽与原真实径核；在正紧自变量的任定阶普通/对数导有公共正包 \(B_*(s,z)\)，\(\int B_*dz\,ds/s\lesssim1\)。CG(2) 的同径证书亦适用于中点：在 \(x\asymp1\) 上 \(x\partial_x P\ll1+|P|\)，用 \((1+|P|)^aG^{(a)}(P)\ll G_+(P)\) 的真径包，或在略宽 \(x\) 段积分其相邻一导得共同上确；大 \(|z|\) 至多 \(O((1+|z|)^{-1})\) 且真核支多项式，亦足给软的一范。第一项正规化到 \(x,y\) 的尺度 \(J|t|/T_0\)，第二项的一阶频率 \(\ll |z|/J\)（用 \(A GJ/(N^2 W)\lesssim1\)）。在每个 \(j_1,j_2\) 的模 \(|t|\) 进程上作二维普通 Poisson，正规导数乘该步长每阶最多软倍
\[
             (1+Z)\,T_0/J=(1+Z)N^2G D_A/W
               \lesssim A^{-.000986+o(1)}.                               \tag{5}
\]
这里 \(\min(2\log_A S-2\log_A N-\log_A F)=.062086\)；\(D_A\ll A^{.0006}\)。因而每一进程只有双零频，其他所有频率经任高**固定阶**分部，总和（包括多项式个几何、所有 \(|t|\) 及双进程）\(\ll A^{-10}\)。例如在归一后，非零双频至少一方向以 \((1+|n|)^{-3}A^{-C\cdot.0009}\) 界，另一方向用同样分部至可和；多项式系数由取够大的固定 \(C\) 吸收。没有假 \(j_i\) 是任意有界数；\(z\)-相只在本段才能如此完成。真 \(|t|\ll A^{.1018}\ll\min(p_i,d_i)\)，故 \((t,B_1B_2)=1\)，而 \(t\) 可以与两 \(g_i\) 共因。原 congruence \(E_{12}=0(t)\) 的解在 \((\mathbb Z/|t|)^2\) 真有 \(|t| (|t|,g_1,g_2)\) 个；双零频的系数为 \((|t|,g_1,g_2)/|t|\)。这个步骤并未把左根相 \(e_L(A_1tR_L)\) 换为绝对值。

## 3. 短 \(t\) 的实际有限相与近整数的四素回读

交换此双零频的连续 \(x,y\) 积分和原短 \(t\) 和。给定实 \(x,y\) 时，\(e(A E(x,y)s z/(LW))\) 与 \(t\) **完全无关**，\(\Phi_{s,z}(E(x,y)/(tQ_0))\) 在每个带号 \(T\) 段的总变差/上确 \(\lesssim B_*(s,z)\)。其非空支须 \(E(x,y)\) 处于长 \(O(T Q_0)\) 的对应带，故两 \(J\) 帽上的连续面积 \(\ll J^2\min(1,T/T_0)\)，真 \(a_i\asymp GN^2\)。以 \((t,g_1,g_2)=\sum_{b|t,b|g_1,g_2}\varphi(b)\) 展开，原有号 \(t\) 和除去 \(B_*(s,z)\) 的绝对值至多
\[
 \sum_{\substack{b|g_1,g_2\\b\ll T}}
    \min\left(1,\frac{b}{T\|b A_1 R_L/L\|}\right) .                      \tag{6}
\]
整 \(b|t\) 上用几何级数，\(1/|t|\) 仍在，\(\varphi(b)\le b\)，负 \(t\) 同算。对各 \(b\) 不可逐行把这个级数的相任改。

固定正整数 \(b\ll\min(G,T)\)（常数倍的支撑端同理）。同 \(b|g_1,g_2\) 的真这两几何总数 \(\lesssim N^4/b^2\)：每一几何先给 \(p,\ell\) 及本档内 \(b\) 的非零倍数 \(g\)，\(d\) 才确定。另取居中非零整数 \(n_b\equiv b A_1 R_L\pmod L\)。每枚正号真素整除 \(n_b-b A_1\)，每枚负号真素整除 \(n_b+b A_1\)；两个整数都**非零**，因为另一符号的真大素不整除 \(2bA_1\)。于是 \(0<\|b A_1R_L/L\|\le x\) 的真实几何至多 \(\lesssim x N^4\)：枚举 \(0<|n_b|\ll xN^4\)，两非零整载体各读两素，复以 \(g_i|p_i-d_i\ne0\) 的软重即可。无任选 \(A\) 的均值或伪素分布。即在原真整数 \(D_A|A_0\) 段，\(A_1=A_0/D_A\) 也是固定。对距离 dyad 合 (6)，再合 \(b\)，每个 \(T\) 的总几何价
\[
 \lesssim N^4\sum_{b\ll\min(G,T)}
                 \min(b^{-2},\,b/T)
           \ \lesssim N^4 T^{-1/3}
\]
（在 \(b\sim T^{1/3}\) 分界）。带连续面积/原归一及共同实包，整 \(|z|\le Z\) 四异非零差正能的有号展开部分，绝对
\[
           \lesssim \frac{J^2}{S^2}
              \sum_{1\lesssim T\lesssim T_0}^{\rm dyadic}
                    \min(1,T/T_0)T^{-1/3}
           \lesssim \frac{J^2}{S^2}\,T_0^{-1/3}.                         \tag{7}
\]
若极小 \(T\) 是非空的整数单点，上式首档取 \(T=1\)。硬情形十六角 \(\log_A T_0\ge .091765\) 至常数，无 \(T_0\to0\) 假节省。此步靠**自 Gram 内同一 \(A_1\) 与四素反号**，不能改为每个 \(j\) 后取模再套四素人口。

## 4. 真 Salié 变量的完整二次号能否在此正能上比较

定当前 \(w=2^\alpha c,\ \delta=(c,A_0E),\ m=c/\delta,\ \kappa=\kappa(m)\)；先按实际 \(\delta|c\) 软多个值分。WG(3) 物理坐标 (2) 满足
\((c,y-y')=\delta\)。模 \(2^\alpha\) 的一或两真根各给
\(e_{2^\alpha}(r_2(y-y')/\!c)\)，完整 \(\pm\) 重照原付。奇部原输入 \(h_*= (y-y')\overline{2^\alpha}\ (c)\) 满足 \((h_*,c)=\delta\)。在每个相同 \(\delta\)-余类的物理块上，写 \(y=a+\delta u,\ y'=a+\delta u'\) 模 \(c\)；\(h_*/\delta=(u-u')\overline{2^\alpha}\pmod m\)。实际还须 \(u-u'\) 在 \(m\) 单位；这按 WG(6) 用 \(\sum_{b|m}\mu(b)1_{u=u'(b)}\) 的同类直和 Schur 收缩，仅软损，既不强迫 \(\delta\perp m\) 也不放错全部非单位。SC(1) 中消尽素的复制因子至多 \(2^{\omega(c)}\)。

令 \(e_m(x)=\exp(2\pi ix/m),\ m\) 奇，\(\mathfrak g=\sum_{x(m)}e_m(x^2)\)。在完整 \(u\) 页暂置对所有 \(x(m)\) 定义的核
\[
 D_\omega(x)=\frac{\mathfrak g}{m}\sum_{k(m)^*}
      \left(\frac{k}{m}\right)\omega(k)
            e_m\!\left(-k-\frac{x^2}{4k}\right).
\]
先添上所有 \(x\) 仅为计算该明确线性矩阵，随后用上段原 \((x,m)=1\) 返回真 Salié。由二次 Gauss 完全平方、\(\mathfrak g^2=(-1/m)m\)，计数圆上的卷积矩阵 \(D_\omega(u-u')\) 的精确本征值是
\[
       \sum_{k(m)^*}\omega(k)e_m(k(\xi^2-1)),\qquad \xi\bmod m;          \tag{8}
\]
确 \(\sum_x e_m(-x^2/(4k)-\xi x)=(-k/m)\mathfrak g\,e_m(k\xi^2)\)，两份 Jacobi 与公共 Gauss 恰抵。\(x=(u-u')\overline{2^\alpha}\) 仅置换 \(\xi\)。若 \(\omega\) 是任一实际单位群角色、primitive 导子 \(f_\omega\)，每个 (8) 模 \(\lesssim m/\sqrt{f_\omega}\)：扩 \(k\) 时只对 \(m/f_\omega\) 的、\(f_\omega\) 未见的素用 Möbius，在剩余完整进程上合一次 mod \(f_\omega\) 的 primitive Gauss；即使 \((m/f_\omega,f_\omega)>1\) 也只花 \(O((m/f_\omega)\sqrt{f_\omega}\tau(m))\)，不假 \(\xi^2-1\) 是单位。定 \(\delta\)、\(a\) 的各块直和；放回 \(\ell^2(\mathbb Z/w)\) 时 dyadic \(2^\alpha\) 页的整单相是计数范 \(2^\alpha\) 的秩一矩阵（其额相全程保），不是范 1。因此总算子税
\[
    \lesssim 2^\alpha m/\sqrt{f_\omega}
         =w/(\delta\sqrt{f_\omega})\lesssim S A^{\eta/2}                 \tag{9}
\]
只要 \(f_\omega\ge W A^{-\eta}\)。在一给定 \(\delta\) 可选真不同的 \(\omega\)，不能在同一 \(k\) 表上任改等价角色。选 \(\omega(k)=(k/m)\) 恰 \(f_\omega=\kappa\)，原所有高 \(k\) 仍在，得到所述两半**差**；非主 quadratic 在这里的两半均非空。更一般只要 \(2^\alpha\sup_\xi|(8)|\le S A^{\eta/2}\) 的整 \(k\) 表也可，如最高壳内任一 \(\ll S A^{\eta/2}/2^\alpha\) 个真 \(k\) 的实际目录，帽不能同几何再改。原无额外乘子的 \(\omega=1\) 在 \(\xi^2=1\) 时 (8) 是 \(\phi(m)\)，不能据 (9) 付掉它。

## 5. 指数与范围

前述每真 \(D_A\) 的一端 \({\cal E}_i^0\) 与 (9) 的乘积（两端最终 Cauchy 开根）各自在原十六角均负。小 \(J\) 或小 \(G\) 的 (3) 次项至多 \(-.001700,-.002966\)；字面对角（含实际全部 \(k\) 自对角） \(\le-.046596\)，共一素非等 \(\le-.268264\)。硬情形的大 \(|z|\) 回 (3) 的非等项最坏 \(.006734+.000300-.007803283<-.00076928\)；小 \(|z|\) 的 (7) 即用粗 \(.006734+.000300-.091765/3<-.02355\)。\(D_A|A_0\) 的总数软、正扩在各段自己的 \(q\) 窗，故可统一留 \(-.00074\) 平方量。全 \(G_i=F,J_i=H\)、固定原 \(A\)、真正最宽奇/偶 \(w\) 与几个共 \(A\) 小因数均含；(1) 会真实排大共 \(A,L\) 者，不能借给低 \(\kappa\) 母的同一签名。实际整个最高 Jacobi Salié 零额乘子的首矩（两半的共同值）仍是难点。


---

## ellrawleftsaliearmsieve

# 原两外页的真整单臂乘法大筛，与同一有号母的双高异角色余量

只用固定偶数 \(A\) 的 matchedcentral **A 档**、CG（ellrawleftcentralgeodesic 20:37:24）(1),(2)、PP（ellrawleftpairedpeaks 21:07:12）(1)–(4)，及 CG 相同真四标签、相同固定颜色与 \(N^4S^2\) 的归一。联读 SCG（ellrawleftsaliecharactergram **22:20:32.212814Z**），不是把它的商导子与一端角色导子混用。令 \(v\asymp V,\lambda=|l|\asymp B,\ V,B\asymp S\) 真平衡，两有向端各在其实际 \(p,d,\ p-d=\pm g\ell,\ g\asymp G\le F,\ell\asymp N/F,\ h=gj,\ 0<|j|\asymp J\le H\) 上。承袭 \((A,pd)=1,\ (g,d)=1,\ |h|<\min(p,d)\) 和原两 \(j\) 的各自真窗，四异在有号母以四色恒等回收。逐臂可有不同 \(G,J\)。在原完整量先付真 \(p_1|v\) 或 \(p_2|v\) 的 BP(4)；以下只谈剩下 \((v,L)=1,\ (\lambda,vp_1p_2)=1\)，允许任意 \((A,v)\)。每臂乘性角色指原 \((\mathbb Z/v)^\times\) 上 \(e_v(\epsilon Ah/(pd\lambda))\) 的角色；其实际本原导子为 \(m\)。

**结果。** 一端 \(m\le A^{.2440}\) 的真实整投影，在本身充分正方付 \(\lesssim A^{-.00214+o(1)}\)。一端 \(m\le A^{.2235}\) 与另一端**整张未截的真内钟**的原有号配对付 \(\lesssim A^{-.00120+o(1)}\)，两端均可如此。这两个断言不靠单端为主特征，\(.2235>\frac12\log_A v\) 在全盒。付两端的并以后，剩余是真双高 \(m_1,m_2>A^{.2235}\)；在这个同一母上，可再付其**双方相同 primitive character**的完整真对角（允许任意实际导子，且两臂各自可设整导子门）。故剩余可取真双高且 \(\psi_1\ne\psi_2\)。不把上稿的普通小商全部与本稿的双高门相交；亦不把这里只对完整两端的低臂界附到事后按 \(E\) 选的 Jacobi 门。该门上可直接单列的是 §4 的匹配本身。

## 1. 同一 \(v,\lambda\) 的原两页和真实正方

记 \(\|Z\|_*^2=(N^4S^2)^{-1}\sum_{v,\lambda}\int W_{v,\lambda}(s,z)|Z(v,\lambda;s,z)|^2\,dz\,ds/s\)，\(W\) 是 CG(1) 的真实公共正权（另乘平滑 dyad 的固定上包），\(s\) 在同一正紧窗。CG(2) 在 \(V B\asymp S^2\) 给正包 \(W_{v,\lambda}\le B_*(s,z),\ \int B_*\,dz\,ds/s\lesssim1\)。未改原负/正号或匹配系数。单臂各记录的实际复系数记 \(\alpha_i(s,z)\)，含原 \(e(Ah_i s z/(p_i d_iS^2))\)，与 \(v,\lambda\) 无关。以下单臂正方中只需 \(\sum_i|\alpha_i|^2\lesssim N^2(G/F)J\)；与未切另一臂配对时另一臂必须有原整 \(j\) 光滑钟，不能事后换帽。升幂容纳软多相同档和原可积共模。

定 \(d_0=(A,v),\ v_0=v/d_0\asymp V_0=V/d_0,\ t=(h,v_0),\ h'=h/t,\ q=v_0/t\)。CRT 的真 \(p\) 页及 \(v\) 页是
\[
 e_p\!\left(\epsilon A h\,\overline{d v\lambda}\right),\qquad
 e_q\!\left(\epsilon(A/d_0)h'\,\overline{p d\lambda}\right),\quad
 (A/d_0,q)=(h',q)=1.                                                     \tag{1}
\]
把第二相作单位群的乘法 Fourier 于 \(x=\bar\lambda\)；它来自模 \(q\)，不论 \(q,v/q\) 是否互素，诱到 \(v\) 的所有其它角色系数严格零。原始 \(\psi\bmod m,\ q=m n_0\)，权为 \(\mu(n_0)\bar\psi(n_0)\tau_m(\bar\psi)/\phi(q)\) 乘 \(\psi(\epsilon(A/d_0)h'/(pd\lambda))\)。因此幅 \(\lesssim1/(n_0\sqrt m)\)；非方自由 \(n_0\) 或 \((n_0,m)>1\) 项本身为零。\(m=1,q=1\) 亦按真平凡角色。第一相独立展开 \(\chi(p)\)，指 \(\chi\bmod p\)，系数 \(\tau_p(\bar\chi)/(p-1)\) 乘 \(\chi(\epsilon Ah/d)\bar\chi(v\lambda)\)。\(\chi=1_p\) 给恰 \(-1/(p-1)\)。定任意整导子 \(m\) 的 \(v\) 端投影按 \(\sum_{e|m}\mu(m/e)P_e\) 是软多个单位纤维平均，故点态软；真低 \(m\) 至多 \(\tau(v)\) 组。因此这一 \(p\)-主成分单臂绝对 \(\lesssim NJ\)，正方 \(\lesssim(J/N)^2\)，即使在 \(m\le Y\) 内按整导子取子表亦然。不说逐个原始 \(\psi\) 的模长总和也点态小。

## 2. 先保持 \(p\) 的真频，再把两次单位正交用在同一个有理数

以下 \(p\) 页非主；固定 \(s,z\) 及 \(d_0|A\)，先在真正正方外用 \(O(\tau(v)^C)\) 的 Cauchy 分 \(t,m|v_0\)。在该方内 \((d,d_0t)=1,\ t|h\) 保在固定源；\((d,m)=(h',m)=1\) 由 \(\psi\) 延零。为令 \(\alpha_i\) 不看变动的 \(n_0\)，精确展开 \((h',n_0)=(d,n_0)=1\)：取 \(e_1,e_2|n_0\) 两枚 Möbius 分别令 \(e_1|h', e_2|d\)（二者不需互素），各正方只付该行真除数的软数。\(p\) 与 \(v\lambda\) 的真互素由 \(\bar\chi(v\lambda)\) 保；若 \(\lambda\) 与 \(v\) 的额外孔要放，仅在固定 \(\psi\) 的正方上放。在原 \(\psi\bmod m\) 有限表用 Cauchy；至多 \(\phi(m)\) 项，恰消 Gauss 模方的 \(1/m\)，留 \(1/n_0^2\) 乘 \(\sum_\psi\) 而非原相为常。定 \(\psi\) 后 \(\bar\psi(\lambda),\bar\psi(n_0)\) 只是行标量。允许组成同一低臂的整 \(m\) 门由 \(v,\lambda\) 预定、对全本边 \(p,d,g,j\) 共用；以下正方可放。去掉 \((d_0t m n_0,A)=d_0\) 所对应的原行筛也只在这一步，\(A/d_0\) 仍为同一整数。非零源必有 \(p\nmid m\)。

固定上述 \(d_0,t,m,e_1,e_2,\psi\)，令 \(n'=v\lambda/(d_0 t m)=n_0\lambda\)，其真范围长度 \(O(S^2/(d_0 t m))\)，每个真正整数只有软多 \((n_0,\lambda)\)。\(\bar\chi(v\lambda)=\bar\chi(d_0tm)\bar\chi(n')\)；\(1/n_0^2\ll \min(1,(t m/V_0)^2)\)。剩源在每个 \(p,\chi\) 上，除不依输入 \(i\) 的标量外是
\[
 \frac{\tau_p(\bar\chi)}{p-1}
       \sum_{i:p_i=p}\alpha_i\,\chi(h_i/d_i)\,\psi(h'_i/d_i).
\]
\(\bar\psi(p)\) 不依同 \(p\) 内的几何；不可在未固定 \(\psi\) 的原有号合先丢相位。现在于整 \(n'\) 正方用真的对偶乘法大筛，常数 \(O(N^2+S^2/(d_0tm))\)。直接证明：每个非主 \(\chi\bmod p\) 经一份 Gauss 和展开为所有真 \(b/p\) 的加性波，\(|\tau_p|^2=p\) 及每个 \(p\) 的角色正交使变换后的总系数二范不增；不同既约 \(b/p\) 的距离 \(\gg N^{-2}\)，故用普通加性大筛。未对任意固定素类假等分布。

此时可真合全部 \(p\) 素角色和全部 \(m\) 角色，包括在正方补原本非本原者；\(|\tau_p|^2/(p-1)^2\ll1/p\) 先提。由于 \((p,m)=1,\ (p,t)=1\)，这两处正交是同一个 \(h'/d\bmod pm\) 的纤维，前因 \(O(m)\)，不是两张任意表。固定 \(p\) 时不同本原实分数 \(h'/d\) 落同模类，两实斜率间隔至少 \(pm/O(N^2)\)；其真窗宽 \(O(JG/(tN))\)。确 \(d>|h|\) 真素、\(h'\ne0\)，同字面斜率只读同 \(d,h'\)，再由 \(g\mid |p-d|\ne0\) 读 \(g,j,\ell\) 至软重。每纤维的度因此 \(\lesssim1+JG/(tm)\)，含正负帽。不是固定 \(m\) 后允许 \(\alpha_i\) 随 \(n_0\) 改动。

## 3. 一次合整数子导子，在原 A 档成真实双高余项

把上述真源的 \(\sum|\alpha_i|^2\) 放最后。每个原记录只养软多 \(t|h,\ e_1|h/t,\ e_2|d\)，故无需花所有 \(t\le JG\)；每一 \(d_0|A\) 亦软多个。对各已给定 \(i,t,e_1,e_2\) 只须合
\[
 \sum_{m\le\min(Y,O(V_0/t))}
 \min(1,(tm/V_0)^2)\,\big(N^2+ S^2/(d_0tm)\big)
                     m(1+JG/(tm)).                                     \tag{2}
\]
把 \(m\) 看成所有整数是正扩大，不假每个 \(m\) 的 primitive family 均有相同稠密度。用 \(\min(1,x^2)\le1,x,x^2\) 分别作用在 (2) 的四种单项，置 \(M=\min(Y,O(V_0))\)。首两项至多 \(O(N^2 M^2[1+JG/V_0])\)：\(m\) 项直接和，\(JG/t\) 项用 \(tm/V_0\)。后两项至多 \(O((S^2/V) M^2[1+JG/V_0])\)：常项 \(S^2/(d_0t)\) 取一次 \(tm/V_0\)，\(S^2JG/(d_0t^2m)\) 取两次。故本臂全部 \(m\le Y\) 的函数 \(\mathcal L_Y\) 满足
\[
 \|\mathcal L_Y\|_*^2\ \lesssim\
  (J/N)^2+(G/F)\,\frac J{S^2}\,Y(Y+JG),                               \tag{3}
\]
这里 \(S^2/V\ll N^2\)，且 \(M^2/V_0\ll Y\)：若 \(V_0\) 很小，实际 \(m\) 范围同时缩小；例如 \(v|A\) 并未假为单位。式 (3) 包含已逐 \(p\) 付掉的主成分，只是一个真实平方的估计。

PP(4) 直接给另一完整源 \(\|\mathcal F'\|_*^2\lesssim (G')^2/F\le F\)：同一 \(\int_*\sum |B_i|\) 乘同页 \(\sup\sum|B_i|\)；完整干净颜色和单边单位门原样可用。比较 \(\mathcal L_Y\overline{\mathcal F'},\ \mathcal F\,\overline{\mathcal L'_Y}\) 及 \(\mathcal L_Y\overline{\mathcal L'_Y}\) 的原有号积分，均取**同一个真实正方内积**。十六 PQ 角 \(\max(h+f)=.217680,\ \min(\sigma-h/2)=.245073,\ \min(\sigma-(h+f)/2)=.224702\)。故 \(Y=A^{.2440}\) 时 (3) 自身最坏 \(-.002146\)；在 \(Y=A^{.2235}\) 后与完整他臂的根预算最坏 \(-.001202\)（另一单项 \(-.004112\)，\(p\)-主的根 \(\le-.081389+o(1)\)）。从两整臂乘积准确减这三项的容斥，余真实双高；不能在此环节将有号原量按 \(\lambda\) 的任意后设掩码改写。

## 4. 相同的高角色可以在上述同一母单独再付

证明 SCG 的 \(\chi_1=\chi_2\) 不仅在全部输入合并时小。对固定两真记录与 \(v\)，沿用 \(t_i=(h_i,v_0),q_i=v_0/t_i\)。匹配为同一个 primitive \(\psi\bmod m\)，需 \(m|q_1,q_2,\ n_i=q_i/m\) 均与 \(m\) 互素且方自由；若不满足两 Gauss 之一为零。定任一整 \(m\) 组，使用**真实** (1) 的诱导 Gauss，其乘积中 \(\tau_m(\bar\psi)\overline{\tau_m(\bar\psi)}=m\)；\(\psi(\bar\lambda)\) 与实 \(\epsilon A/d_0\) 两已知单位亦抵。设 \(t_m=\prod_{\rho|m}\rho^{v_\rho(t_1)}\)。因 \(n_i\perp m\)，两 \(t_i\) 在所有 \(\rho|m\) 处的赋值相等，恰 \(v_\rho(v_0)-v_\rho(m)\)，故 \(h_1/t_m,h_2/t_m\) 同为 \(m\) 单位。相除时需保 \(\bar\psi(n_1)/\bar\psi(n_2)\)；\(n_2/n_1=t_1/t_2\)，因而最终只剩
\[
 \sum_{\psi\bmod m}^{*}
       \psi\!\left((h_1/t_m)\, B_2\ /\big[(h_2/t_m) B_1\big]\right),
 \qquad B_i=p_i d_i .                                                     \tag{4}
\]
这不是忽略诱导 Gauss 对高幂的相位；\(m=1\) 解释为 1。按 \(\sum_{a|m}\mu(m/a)\sum_{\chi(a)}\) 的本原正交和式 (4) 绝对值 \(\lesssim (m,E/t_m)\)。故单 \(m\) 的全部匹配标量
\[
 \lesssim \frac{m}{\phi(q_1)\phi(q_2)}(m,E/t_m)
 \lesssim \frac{(t_1,t_2)}{v_0}(m,E/t_m)
 \le \frac{(v_0,E)}{v_0}=\frac{(v,AE)}v .                               \tag{5}
\]
倒数第二界先用 \(m| (q_1,q_2)=v_0/[t_1,t_2]\)；逐 \(\rho\) 验末不等式：\(\rho|m\) 处 \(t_m\) 的赋值是两 \(t_i\) 所共享者，且 \(t_m m\) 在该处的赋值等于 \(v_0\)；其余处 \((t_1,t_2)|h_1,h_2\) 已足。这里只取一个原始导子一齐的有号和，无按单个 \(\psi\) 去号的说法。

(5) 不依 \(\lambda\)；还保 SCG §1 的真实 \(e_\Pi(C\bar\lambda)\) 与共同 Fermi 权。故按 SCG(2) 的 \(e=1\) 完整 \(\lambda\) 真 Weil、再依同一非零 \(AE\) 作 \(v\) 除数均值，给所有选定 \(m|v_0\) 组的**对角**界
\[
 |\mathcal C_{\rm matched,\ selected\ m}|
 \lesssim (G_1G_2/F^2) N J_1J_2/S^2
 \ \lesssim A^{-.05150+o(1)}.                                           \tag{6}
\]
选择可看 \(v\)、两记录及实变量但不得逐 \(\lambda\) 换组。特别两 \(m\) 同时高于上述阈值的**纯高高对角**确在 (6)。若只问对角本身，可在 SCG(5) 的真实 Jacobi 区间上先按 SCG(6) 展平方核再用 (5)；(6) 的 \(N\) 换为 \(\sqrt{BN}\)，同得 \(-.02238+o(1)\)（原实际平方自由/最高 Jacobi 档亦可）。这是独立对角断言，不倒称 §3 的整低臂在按两个 \(j\) 联选的这张新图上也小。综上未加此后设筛的普通平衡母，在原全部 \(G_i,J_i\) 可留下两个真乘谱导子均 \(>A^{.2235}\) 且实际本原角色不相同；尚无全部这一余项的有号省。


---

## ellrawleftsaliewholegram

# 整乘积上实际高角色的 Gram：共左素不失数，在真实最高 Jacobi 档也可后选

固定每个给定的大偶数 \(A,\ A_0=A/2\)，matchedcentral A 档、ellrawleftmidpointroots **21:25:38.666982Z**（MR）(1)–(4)、ellrawleftsaliecore **21:46:02.138788Z**（SC）(1)。用原两非零钟 \(0<|j_i|\asymp J_i\le H,\ h_i=g_i j_i,\ g_i\le F\) 与各臂真两素 \(B_i=u_id_i,\ u_i-d_i=g_i\ell_i>0\)；\((h_i,B_i)=1,\ |h_i|<\min(u_i,d_i)\)。两臂之间四真素全异，\(L=B_1B_2,\ E=h_1B_2-h_2B_1\)。保实际两系数、原匹配率、两实号及 \(1/(N^4S^2)\)。不同于 SCG（22:20:32）的有向 \(v\) 页，本稿只在原 \(w=v|l|\asymp S^2\) **整个整乘积档（一切真实分解同合）**才作乘性谱；不对 \(v,|l|\) 另截。每个 \(w\) 所带原径权、两个真实钟的实振荡及 MR 源前提完全不变。可带预定有界 \(w\) 权。四色隔离只在原四异有号和中以恒等概率回收、再定色，不能在未知的正方上随意删交叉。

**结论。** 在除去 \(w\) 中四个真左素的全部幂后的真实剩模 \(m\) 上，对两臂取完整单位群 Fourier。每个真实 \(w\)、共素标签、剩余根及实点上，若在两角色张量中筛一张算子范 \(\le K\) 的矩阵，则原有号总量
\[
 \lesssim K\left(\frac{\sqrt{J_1J_2}}{N^2}
       +\frac{J_1J_2}{S^2}
       +\frac{\sqrt{J_1}J_2+J_1\sqrt{J_2}}{NS}\right).                  \tag{1}
\]
这里的范用计数 \(\ell^2\)，不是把每条边逐个取模。包含在每实际行选 \(K\) 个任意指定的**商角色** \(\chi_1\bar\chi_2\)（不限制两端或该商的导子，允许模 \(m\) 的全部诱导现象），也容每行列至多 \(K\) 个、权模有界的矩阵。取 \(K\le A^{.3250}\) 仍 \(\lesssim A^{-.0018+o(1)}\)。可在同一估计内同时指定 SC 的真正奇 Jacobi 导子区间，**包括最高 \(\kappa\asymp S^2\)**，完整合 \(0<|j_i|\asymp J_i,\ G_i\le F\)，不另付 \(\kappa\) 的长度。不要求 \(w\perp LA\)，也未按奇模的全部平方根替代原 \(\pm\) 根标记。

## 1. 将共左素的额外幂分给真两边

MR(1),(2) 的 \(y=s/(L S^2), x=x_c+yz\) 给共同
\[
 d\mu_w=b^2(1/s)G\!\left((w/S^2)s(1+z^2)-1/(4(w/S^2)s)\right) dz\,ds/s.
\]
它非负、只看 \(w\) 与两个真实变量，逐个 \(w\asymp S^2\) 有 \(\int d\mu_w\lesssim1\)。后一式是先用真紧 \(s\) 段积可积二次根，不声称固定 \(s,z\) 的均匀均值。剩下实相各臂分别乘 \(e(Ah_i s z/(B_i S^2))\)，纳入原本臂的复权。对 \(w\) 仍有一个完整有限和，模 \(M=Lw\)，MR(4) 的每个左素对符号相反、其余各完整素幂自由选 \(\pm1\)；系数 \(1/2\) 包含原两号与四个等权方向。

置 \(t_i=\prod_{\rho|B_i}\rho^{v_\rho(w)},\ m=w/(t_1t_2),\ C_i=B_i t_i\)。三个模 \(C_1,C_2,m\) 两两互素；特别 \(m\) **含全部实际 2 幂**。定 \(w\)，先枚举两个 \(t_i|w\) 及各自在固定两个真假角色上的分拆（\(u_i\) 或 \(d_i\) 所支持的全幂），每个 \(w\) 只软多栏。对每臂的两反号先择一向，仍只有固定个数。记 \(R_i\bmod C_i\) 为真实合成根，\(r_i^t=R_i\bmod t_i\) 已完全由该栏真实幂及左右号确定，纵使该臂有另一个尚未确定的素也不改变 \(r_i^t\)。在 \(m\) 枚举实际 \(r\bmod m\) 的 \(\pm1\) 标记；\(2\parallel m\) 时同点两份、\(8|m\) 时仍只有所选的 \(\pm1\)。至多 \(2^{\omega(m)}\) 份。所有模 1 的相是 1。

原 \(e_M(A_0E R)\) 的 \(C_1,C_2\) 部分**可在同一栏逐臂严格分开**。第一臂得到
\[
 e_{C_1}\!\left(A_0h_1R_1\,\overline{t_2m}\right)
 e_{t_2}\!\left(A_0h_1r_2^t\,\overline{C_1m}\right);
                                                                            \tag{2}
\]
另一臂交换 \(1,2\) 后取共轭。确先在 \(C_1\) 用 \(h_1B_2-h_2B_1\)：第一项消去系数分母的 \(B_2\)，第二项使相位缩到 \(t_1\)；\(C_2\) 对称。**若 \(w\) 含左素，不能仅用 \(e_{B_i}\) 而遗掉 (2) 的交向 \(t_{3-i}\)**。上述对端交因子只看对端已定的素幂号 \(r_{3-i}^t\)，故在本端是真正的单臂权。余模 \(m\) 部分恰
\[
 e_m(r(y_1-y_2)),\qquad
        y_i\equiv A_0h_i\,\overline{B_i t_1t_2}\pmod m .                  \tag{3}
\]
不需 \((h_i A_0,m)=1\)。在每实点、每栏按 \(y_i\) 合本臂原记录，记完整物理向量 \(Z_i(y)\)。其中保 (2)、真实实相、输入和该栏真孔，尚不含 \(e_m(ry)\)。真 \(r\) 在两臂共用；不能给两边独择 \(w,s,z\)。允许从 \(\sum_yZ_i(y)e_m(ry)\) 的局部波作特征分析，而不允许同 \(y\) 后另选原 \(j,p,d\) 的符号。

## 2. 整数 \(w\) 的两份真实能量，\(t_1,t_2\) 的损益对称

固定各 \(k_i=\omega(t_i)\in\{0,1,2\}\) 及支持角色型，对 \(w,\ t_1,t_2,r\) 和实积分在这一类求总和，以 \(\mathcal D=N^4S^2\) 归一。对第 \(i\) 端有
\[
 \mathcal E_i=\mathcal D^{-1}\sum_{w,\mathrm{栏},r}
   \int\sum_{y(m)} |Z_i(y)|^2\,d\mu_w
 \ \lesssim\
       \frac{J_i}{N^{2+k_i}}+
       \frac{J_i^2}{S^2}N^{k_{3-i}-k_i}.                                \tag{4}
\]
证明时先把一端的真平方展开作正上界，仍按同 \(y\) 计，在这一步不使用有号消相。实/有限权的绝对值有原软上包；同一 \(w\) 的各栏及 \(r\) 可依非零的整数 \(w\) 的除数软数，积分上包只一次。若本端两列 \(b,b'\) 满足 \(h_b/B_b=h_{b'}/B_{b'}\) 字面相等，则由本原有向分数强迫 \(B_b=B_{b'}, h_b=h_{b'}\)。给两实际真素后 \(g|u-d\ne0\)，而 \(j,\ell\) 随同 \(g,h\) 唯一，故此种有序对数 \(\lesssim N^2J_i\)。属于本栏需其指定的 \(k_i\) 枚不同真实大素全整除 \(w\)；其乘积 \(\gg N^{k_i}\)，实际 \(w\) 数 \(\lesssim S^2/N^{k_i}\)（带常数的非零整倍数计数）。给 \(w\) 后即便对端 \(t_{3-i}\) 未指定也仅软多个可用，得 (4) 首项。

若 \(E_{bb'}=h_b B_{b'}-h_{b'}B_b\ne0\)，在同一栏的 \(y_b=y_{b'}\) **必要且充分** \(m|A_0 E_{bb'}\)，只软多个正整数 \(m\)。本端两真列已固定，\(t_i\) 只能是此端指定素的完整幂，指数由 \(w\ll S^2\) 逐素有界；另一端 \(t_{3-i}\) 可由 \(k_{3-i}\) 枚大小 \(O(N)\) 的素及有界指数组成，粗放至 \(O(N^{k_{3-i}})\) 种，随后 \(w=mt_1t_2\) 已定。此处不能假对端 \(t_{3-i}\) 在定 \(m\) 后仍只有软多！反面本端同栏的两几何须真的共享本端指明的 \(k_i\) 枚素；即便先不施 \(m\) 条件，整个有序人口仍 \(\lesssim N^{4-k_i} J_i^2\)，因为不同的真素至多 \(4-k_i\) 个（每一对 \(u,d\) 复乘 \(g\) 的软除数数，再选各 \(j\)）。未用 \(k_i\) 外的任何冲突稀度。各选定标签才读 (3) 的非零整除数，合得 (4) 次项。等分数项与非等项各自在同一真有限实父以上述方式处理；绝不把原须估四异表内的 \(E=0\) 与扩开真实自平方的字面对角混为一物。

所以同一类的 \(\sqrt{\mathcal E_1\mathcal E_2}\) 至多 (1) 括号：两非等支的 \(N^{k_2-k_1},N^{k_1-k_2}\) **开根时抵一次**，等/非等的交乘还额外带 \(N^{-k_i/2}\)，可正放掉；等/等亦更小。只有九个 \(k_1,k_2\) 档及固定角色型。这个对称预算覆盖 \(w\) 与所有四真素的实际相交。

## 3. 单个真 Jacobi 商、任意高商图、与真实二次导子门的交

在本端真实 \(y\) 处将 \(a\mapsto e_m(r a y),\ a\in U_m=(\mathbb Z/m)^\times\) 展开乘性 Fourier；\(a=1\) 就是原点。定义线性矩阵
\[
 (T_rZ)(\chi)=\frac1{\phi(m)}\sum_{a\in U_m}\bar\chi(a)
                              \sum_{y(m)}Z(y)e_m(r a y).
\]
\(r\) 是 \(m\) 单位，故完整概率角色 Parseval 和完整计数加性 Parseval 给
\[
              \|T_r Z\|_{\ell^2(\widehat U_m)}^2
           \le \frac m{\phi(m)}\sum_{y(m)}|Z(y)|^2.                       \tag{5}
\]
这用的是原所有 \(a\) 的正平均，**不是说 \(a=1\) 的全角色取值就是其平均**。在两个实际齐整角色表间插入一张矩阵 \(\Gamma(\chi_1,\chi_2)\)，两臂仍各在 \(a=1\) 复原其所选项；物理两列 \(y,y'\) 的新矩阵是该真实变换拉回（转置/共轭按原两臂次序），由 (5) 其算子范至多 \(K\,m/\phi(m)\)。原全部商等于一个指定的实际角色 \(\eta\)，即 \(\chi_1=\eta\chi_2\)，恰一置换，范为 1；该 \(\eta\) 可以是**任意高导子**的单位群角色、包括真实模 \(m\) 每一局部皆非主的 quadratic，也可逐真栏后定。\(K\) 个任意商的并由同一正范付款；不能先逐 \((\chi_1,\chi_2)\) 去号。两臂完整个人导子区间可先做角色坐标的对角收缩。更一般在真实栏目 \((m,y_i)\) 的每个 divisor 值上各选一次此类整门，再按软多栏重合，(4) 的真实列相符。不许随同一 \(y_i\) 中的实际几何更换门。

更关键是同父上的 **SC 真实 \(\kappa\)**。设 \(c\) 为 \(m\) 的奇部，\(\delta=(c,A_0E)=(c,y-y')\)。等号精确使用 \(B_i t_1t_2\) 在 \(m\) 单位；\(\kappa(c/\delta)\) 正为 SC(1) 的 Jacobi 导子，并非本稿人为定义的乘性商导子。对每个固定的 \(w\)、标签栏、根与实点，可选任一 \(\delta\mid c\) 子集（特别任意已定的 \(\kappa\) 区间），且可给每个 \(\delta\) 一张不同的 \(\Gamma_\delta\)，其范均 \(\le K\)。这是在物理矩阵 \(T_r^*\Gamma_\delta T_r\) 上的**逐项乘法**，其中
\[
 {\bf1}_{(c,y-y')=\delta}
     =\sum_{b\mid c/\delta}\mu(b)\,{\bf1}_{\delta b\mid(y-y')}.           \tag{6}
\]
对 \(d|m\)，把矩阵逐项乘 \(1_{y=y'(d)}\) 是将它按模 \(d\) 各类取同组对角块的直和，算子范不增，不以 \(d\) 放大。(6) 合完只有软多除数；不凭非正图的单调性。真实 \(h_i\) 在 \(m\) 非单位、\(y=0\)、\(m=1\)、\(w_L\ne1\) 所有例均在。由 (4),(5) 对两臂同 \(w\)、同标签和同真实测地变量做 Cauchy 即 (1)。

十六 PQ 角依次有 \(\max(h-2\nu)=-.380438,\ \max(2h-2\sigma)=-.326808,\ \max(3h/2-\nu-\sigma)=-.353633\)（保守于真实末位也可），故 \(K=A^{.3250}\) 可留 \(-.0018\) 原平方余量；如 \(K=1\) 可留 \(-.3268\)。特别在 \(\delta\) 已定后，也可选择 \(\eta\) 为由实际 Jacobi 角色 \((\,\cdot\,/(c/\delta))\) 于 \(U_m\) 膨胀所得者，或选择全部二次商、或其各自与规定高输入导子相交；这是原 \(a=1\) 两角色**完整比值簇**的带号和，并非对所有 \(\psi_1,\psi_2\) 分别取模。在任意实际真 \(w\) 可扣全部商导子 \(f\le K\) 与至多另 \(K\) 个任意高商：因 \(\sum_{f|m,f\le K}\phi(f)\lesssim K\)，并将名单中已取的直接去重即可。若 \(m\le K\) 整包皆可，此时本积分中已无剩商；一般最高 \(m\asymp S^2\) 远大于 \(K\)。**SC(1) 整个含 Jacobi 扭的 Salié 和不等于一个 Jacobi 商角色**，其它兼容高商簇和完整 \(a=1\) 的非稀真耦合仍待估，不能以 (5) 的 Haar 平均掩去。


---

## sourcei56mixedphysicaldifferences

# I‑56 的真实外复合模：固定单位元上的物理差纤维、整导子直和，以及双钟真正非零分子

在 mixedclockconductors **22:13:34.398142Z** (1584′)–(1592′) 的指定 \(A\) 物理父、同一原 \(U,D,g,s,k\) 列及 \(R|l|\asymp S^2\) 的实际两混标上。下文 \(v_0=v/(v,A)\)，\(B_i=U_iD_i=u_i d_i\asymp M\)，\(h=(g/s)k\ne0\)；\(J\) 两臂不同时各用自己的长度。普通域允许 \(|\lambda|\) 长，选真正 \(V\lesssim S\) 的较短端；加入 \(t_{\rm P}=(g,n)=1\) 则仅在 (1569′) 的原平衡域 \(v,|\lambda|\asymp S\)。没有在先做目标 \(A\) 平均再取点，也无额外 \(1/g\) 权。

**区别于只做 Haar：** 下文先在原两端**实际单位元**付所有物理 \(y=y'\)（包括全部大导子），及任意逐共同外行的有限表 \(\Gamma(y,y')\) 若算子范 \(\le A^{.0050}\)。真实 \(y\) 的定义见 (1593′)，为同一 \(A\) 与真 \(h,B_i\) 直接模 \(v_0\) 读的整数。随后把上一稿的低导子与这个物理图的每个交在其同一原页重付：保留高导子时只在**完整本原角色包**上做，不借微角色任意改号的假一范。最后物理八异直接读回两个整数外钟，\(v|\lambda|/(v|\lambda|,A\Delta)\le A^{.0530}\) 的全体及任意微子边均付，其中 \(\Delta=h B_{i'}-h' B_i\) 保原大素、实际非零。另证一个全高共同角色的直和（不是把平均给原点）。

## 1. 固定 A 的物理 y 栏真实正二能，原有限相留在单位元

先取真实 \((v,U_i)=1\) 的部分；在平衡域 \((v,U_i)>1\) 整臂包括与未裁另一端配对已由 (1586′),(1591′) 付。所有 \((v,D_i)=1,(\lambda,U_i v)=1\) 仍守原门；不需要 \(D_i\perp\lambda\)。在 \(H=(v,A)\) 的每一段 \(V_0=V/H\)，定义
\[
 y_i=\epsilon (A/H)h\overline{B_i}\pmod{v_0},\qquad
 Z_{v,\lambda}(y)=\!\!\sum_{\gamma:y_i=y}
 \frac{X_\gamma}{\sqrt{s w_h}}\ 1_{(v,U_iD_i)=(\lambda,U_i v)=1}
 e_{U_i}(\epsilon Ah\,\overline{D_i v\lambda}),\quad
 w_h=(h,U_iD_i).                                                        \tag{1593′}
\]
\(v_0=1\) 时为一个真零栏。真实 \(X_\gamma\) 含 (1577′) 反变后剩的 \(s^{-1/2}\)、\(\sqrt{w_h}\)、原实相及有界/除数权的实帽；固定实点 \(\sum|X_\gamma|^2\lesssim MJ\)。原单臂在输出行正是
\(\sum_y e_{v_0}(y\bar\lambda) Z_{v,\lambda}(y)\)。对指定非零 \(\epsilon\) 真实两个号可跟随各臂；在共同有向物理端两有限号一致时，\(y_i=y_{i'}\) 恰为 \(v_0\mid h B_{i'}-h' B_i\)。不同符号可把一端 \(y\) 取负。

精确的向量估计是（左为含原 \(\|X\|^2\) 后的一端，而不是给未归一单行数）
\[
 \frac1{M^2 S^2}\sum_{\substack{v\sim V\\(A,v)=H}}\,
              \sum_{\lambda,y}|Z_{v,\lambda}(y)|^2
 \lesssim aV_0+b,\qquad
 a=J U_s/(D_s S^2),\quad b=FJ^2/S^2 .                                 \tag{1594′}
\]
若有共实积分，只在原 \(W^*\) 下加一次。证明：先固定 \(U,v,y\)，\(h/D\) 在 \(v_0\) 的类已真由 \(yU H/A\) 指定（此记号是乘 \(U(A/H)^{-1}\) 及有限号，不在整数上除以 \(A\)）。在剩下的 \(U\) 相里对 \(\overline{v\lambda}\pmod U\) 完成；本行段 \(B\lesssim S^2\ll U\)，\(v\) 单位，每类仅有界个实际 \(\lambda\)。输入在 \(h/D(U)\) 的一个 Fourier 槽内，并在 \(h/D(v_0)\) 的一个真物理槽内；\(U\perp v_0\)，故二者共同锁一个 \(Uv_0\) 类。即使 \(h\) 非单位，(1585′) 中的过原点本原 \((D,h)\) 格与真 \(1/x'\) 的列费也给实际人数权 \(\lesssim1+D_sFJ/(U v_0)\)。这些 \(y\) 是真正交直和；complete Fourier 税只有 **\(U\)**，不是 \(U v_0\)。付固定 \(U,v\) 的正范是 \(U+D_sFJ/v_0\)。固定同 \(H\) 的实际 \(v=H v_0\) 有 \(O(1+V_0)\)，其 \(\sum1/v_0\lesssim1\)，给 \(U V_0+D_sFJ\)（非空段 \(V_0\gg1\)）；再按 (1585′) 的 \(U_s\) 个真 \(U\) Cauchy 与原 \(J/(MS^2)\) 得 (1594′)。只余软多个 \(H\mid A\)。因此 (1594′) 在全曲率紧带 \(\lesssim A^{-.00655+o(1)}\)。

将 (1593′) 两端按给定行的矩阵 \(\Gamma_{v,\lambda,\eta,z_F}(y,y')\)（可对实际表后定，但同一 \(y,y'\) 的内端整体保留）配对，原点相 \(e_{v_0}((y-y')\bar\lambda)\) 是矩阵两边真对角酉。由 (1594′) 两个真实向量的 Cauchy，
\[
 |\mathcal B_A[\Gamma]|
 \lesssim A^{-.00655+o(1)}\sup_{v,\lambda,\eta,z_F}\|\Gamma\|_{\rm op}.
                                                                         \tag{1595′}
\]
真实八异用同原色分离后 (1595′) 在固定色下均匀；若数据后定，先钉其原外表再着色。特别整体同 \(y\) 取 \(\Gamma=I\)，无需任何局部相平均。任何实际指定的位移 \(y'=y+c\)、单位伸缩与任意置换也同价。若 \(v_0/\gcd(v_0,y-y')\le A^{.0050}\)，每行列有 \(\le\sum_{q\mid v_0,\ q\le A^{.0050}}\phi(q)\lesssim A^{.0050}\) 邻，给整个物理支 \(-.00155\)。不称 \(y,y'\) 任意高连接时仍有同价。后者在每行可精确达到 \(v_0\) 的矩阵范，因为不作任何约束的单位元正核 \(e_{v_0}((y-y')\bar\lambda)\) 只有一个非零特征值 \(v_0\)。这只是该推断的边界，不是以任意向量充实际源的反例。

## 2. 哪些有号谱门可以与上述物理图同取

在指定 \(y\) 处令 \(t=(y,v_0)\)（\(y=0\) 时 \(t=v_0\)）、\(q_1=v_0/t\)。因 \(B_i\) 在 \(v_0\) 单位，\(t=(h,v_0)\) 对栏目里全部真实记录相同。对 \(e_{q_1}((y/t)\bar\lambda)\) 作 (1587′) 的完整本原导子分解；\(y/t\) 是模 \(q_1\) 的真单位类，\(q_1=1\) 则单常值。每个本原导子 \(f\mid q_1\) 的**整包** \(K_f\) 的绝对值 \(\lesssim \tau(f)/\varphi(d)\)，\(d=q_1/f\)；若 \(d\) 非平方自由或 \((d,f)>1\) 则零。精确原因是 (1587′) 中诱导 Gauss 给 \(\mu(d)\bar\psi(d)\tau_f(\bar\psi)\)，保留整个 \(\psi^*(f)\) 后在 \(f\) 的实际单位元上得到 \(\mu(d)/\varphi(d)\) 乘 \(e_f\) 的本原乘性投影在 \((y/t)\bar\lambda\bar d\) 的取值。后者可写成 \(\sum_{e\mid f}\mu(f/e)\) 乘模 \(e\) 的真实条件均值，每个均值模≤1，故此界对所有 \(f\) 的真素幂有效，亦不漏主角。于是所有完整 \(f\)-包绝对值之和仅软。这不适用于先对单个本原 \(\psi\) 任意改相再取其一范。

所以依该 \(y\)、真外行选完整低 \(f\)、高 \(f\)、或任意一组**整包**，其有号和在物理 \(y\) 栏只是模 \(\le A^{o(1)}\) 的行乘子。在 (1595′) 之前/之后皆可，图、相交都用同一真实图算子范。特别能真正从 (1584′) 的一般双高余中扣全真实 \(y=y'\)（也容上面的 .005 谱范），不用假定无条件一范的小字符抽样。旧 \(U\) 与 \(v\) 有公素的支只由原正父 (1586′) 声明；不在那个原本没有定义的 CRT 局部再造 \(y\)。

还有互补的**通全高角色**直和。把 \(\psi^*(f)\) 唯一膨胀成 \(\chi\bmod v_0\)，在固定行记该 \(\chi\) 的完整端 \(Z^\times_{v,\lambda}(\chi)\)；同一个 \(\chi\) 的所有实际 \(t\mid h,v_0\) 先有号加，缺失处补零。有限 Fourier 系数按概率归一：对 \(a\in(\mathbb Z/v_0)^\times\)，
\[
 F_{v,\lambda}(a)=\sum_y Z_{v,\lambda}(y)e_{v_0}(a y\bar\lambda)
 =\sum_{\chi(v_0)} Z^\times_{v,\lambda}(\chi)\chi(a).
\]
概率 Parseval 及完整有限**加性** Parseval 直接给
\[
 \sum_\chi |Z^\times_{v,\lambda}(\chi)|^2
 =\frac1{\varphi(v_0)}\sum_{a(v_0)^*}|F_{v,\lambda}(a)|^2
 \le\frac{v_0}{\varphi(v_0)}\sum_y |Z_{v,\lambda}(y)|^2.                \tag{1596′}
\]
包括原 \(y=0\) 值，而非只对两处都单位的 \(h\)；\(v_0/\varphi(v_0)\) 是软因子。故全部本原导子、全部 \(t\) 的共同 \(\chi=\chi'\) 有号和也真以 (1595′) 的原尺寸估，或在两个真实局部角色坐标上用任意相同范门的矩阵。也可两实臂的同外行分别把一份种类改用物理 \(y\)、另一份用角色 \(\chi\)。整共同 Haar/逐有序配对与原 \(a=1\) 的全高相加不同：不以 (1596′) 的平均替原点。真正原点界 (1595′) 用的是**物理** \(y\) 图。

## 3. 两个真外钟的一个真实相对整数，不靠局部 Haar

在真正**八异**配对而非上节刚扩的自 Gram 中，对每对非零虚钟/原钟 \(h,h'\) 置
\[
 \Delta=h B_{i'}-h' B_i,\quad w=v|\lambda|\asymp S^2,\qquad
             {\mathcal C}=\frac{w}{(w,A\Delta)}.                         \tag{1597′}
\]
每个 \(B_i\) 真有两枚大素，且都不整除另一 \(B_{i'}\)，\(|h|,|h'|\ll FJ<P_{\min}\)，所以 \(\Delta\ne0\)。不能在含自配的正 Gram 把此数一概当非零；这里只从本来的八异有号表逐项上包。给定 \(A\) 及这两记录、两钟，真 \(d=w/{\cal C}\) 是**非零** \(A\Delta\) 的正除数，软多；再给 \({\cal C}\) 后 \(w\) 确定，整数 \((v,\lambda)\) 有向分拆亦软多。包括 \(v\) 与相应 \(B_i\) 不互素时；在这样的支 (1597′) 只是整除数准则，不能谎称有未定义的局部逆。若 \((B_iB_{i'},w)=1\)，它正是两个物理外坐标上原相对有理数 \(A(h/B_i-h'/B_{i'})\) 的联合加性导子。给定两记录及 \(h,h'\)，任意 \(\le K\) 个 \({\cal C}\) 的列表（不再依尚未确定的 \(v,\lambda\)），其任取微子边有
\[
  |\mathcal B_A[\mathcal C\text{ 在该表}]|_{\rm 逐项绝对}
       \lesssim {J J'\over S^2}K \lesssim A^{-.05431+o(1)} K .          \tag{1598′}
\]
确每个真四素仅软多 \(g,s\)，该端原 \(\sum_s s^{-1}\#\{k:0<|k|\ll sJ\}\lesssim J\)；四素面积每端 \(M\)，外归一 \(M^{-2}S^{-2}\)。实际 \(X_\gamma\) 在此使用原点态实帽/除数权，不把任意仅给 \(\ell^2\) 的大单点当真实输入。先钉实点的菜单，最后合 \(\int W^*\lesssim1\)；原 \(h,h'\) 高频上合法。取全部 \({\cal C}\le A^{.0530}\)，获 \(-.00131\)；不局限 \({\cal C}\) 为素或平方自由。这也可在真物理筛图和两端保留完整 \(f\)-包后应用，因上节在每真实记录给了软的***整包***点态界；若物理矩阵的条目另有放大须真乘其量，度数门不自动意味条目≤1。与常用的真实 \(0/1\) 图交不另费。未作完整角色包的任意微角色复号不在此声明。

因此在同一平衡八异双中心真实父，一个具体待估余是：两臂都保持 (1584′) 之上的**整包**、都在可逆的 \(v\) 页，真物理 \(\mathrm{cond}_{v_0}(y-y')>A^{.0050}\) 且 (1597′) \(>A^{.0530}\)。已付的是这些事件的整并和严格许可的交，不是以几个分量或平均替一般单位元的带号和。


---

## sourcei56mixedfareyarch

# I‑56 固定偶数的两对真正 Farey 邻点：无标实波乘原未截端，及保留真实素相的整窗估计

对象是 #551 §1 引用的 #517(3) 在 (1466′),(1505′),(1532′),(1569′),(1576′),(1577′) 的两个混标，原八异池先在有号和中分色。固定目标偶数 \(A\)，\(v=R,\lambda=|l|\asymp S,\ R\asymp S\)，两端共享 \(v,\lambda,\eta,z_F\)，每个符号档用自己的 \(\epsilon=\pm1\)。不在本稿改方向。各真端 \(U=px,\ D=p'x'\)，\(B=UD=ud\asymp M=N^2\)；原两个半素 \(u,d\) 的小素配对由真角色决定，未必是 \(U,D\)。保 \((D,v)=(\lambda,Uv)=1\)，允许 \((A,v\lambda)>1,\ (U,v)>1,\ (D,\lambda)>1\)。原 \(u-d=g\ell\ne0,\ g\asymp G\le F,\ |\ell|\ll N/F\) 来自 [#417 §§2–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的 \(\ell/P_0\) 真帽 \(P_0=N/F\)，见 (1466′) 前；不用虚构 \(g\mid U-D\)。数字按原第一盒 \(N=A^{[.40990,.41010]+o(1)},\, S=A^{[.199815,.200060]+o(1)},\,J\lesssim A^{.172660},\,F\lesssim A^{.047760},\,AFJ\lesssim MS^2\)。\(\lesssim\) 吸软幂。

在实际整带上，**无有限标记的实 Farey 波与完全未剪的另一原端的整有号交**，平方规格 \(\lesssim A^{-.001450+o(1)}\)。左右均可，包含两端最普通的 \((g,n)=(g',n')=1\)，未取 \(A\) 平均、未按 \(v,\lambda\) 选稀图。此“无标”是下式原核的实连续因子，替掉四个局部相为1的比较波，不是此前取 Fourier 的零模或已有单素 DC。另一结果：保指定的任意本臂素角色，真乘积 \(\le A^{.3200}\)，将余局部相改为1的整端，在同一正范平方 \(\lesssim A^{-.007140+o(1)}\)；包括两真小素同时保及任一大素单独保。后一个范本身不能同任意全宽另外一臂相乘仍称负幂。以下给出原核、实波和最后两位真抖动的精确关系；**没有**证明四个局部高相与对端同时全保后的余和小。

## 1. 在真正的相邻分数上作三整数分解

普通 (1576′) 置 \(s=1,\ h=gj\)。按 (1569′) 的精确 \((g,n)\) 取任一预定有界除数测试时，用 (1577′)：\(s\mid g,\ h=(g/s)k,\ 0<|k|\lesssim sJ\)，每个 \(\gamma=(u,d,g,\ell,s,k)\) 的原振幅 \(a_\gamma\ll A^{o(1)}/s\)，保原 \(g,\ell\)、帽、真正 Fermi 调制 \(e(Ah\eta z_F/(BS^2))\) 及两个真实色池。固定 \(\eta,z_F\) 时列权不看 \(v,\lambda\)；另 \(|W_{v,\lambda}|\le W^*(\eta,z_F)\)，本档 \(\int W^*\,d\eta\,dz_F/\eta\lesssim1\)。下面 \({\cal H}(F)=(M^2S^2)^{-1}\sum_{v,\lambda}\int |W|\,|F|^2\)。每臂保持自身 \(J,G\)，同一原 dyad 的 \(N,F,S\) 不变。

真 \((v,\lambda)=1\)。令 \(0\le a<v,\ a\lambda=1+bv,\ \alpha=a/v,\ \alpha_-=b/\lambda=\alpha-1/(v\lambda)\)。给定不同 \(\alpha\) 其圆距 \(\gg S^{-2}\)，每个 \(\alpha\) 来自至多 \(O(1)\) 个 \(\lambda\sim S\)：既约分母是 \(v\)，而 \(\lambda\) 在模 \(v\) 的一个类中。\(r=[\epsilon Ah/D]_U,\ t=[\epsilon Ah/U]_D\) 为最小非负代表，\[
 x_\gamma=\frac{\epsilon A h}{B},\qquad
 K_\gamma=x_\gamma-r/U-t/D\in\mathbb Z.
 \tag{1599′}
\]
三者 **\(r,t,K_\gamma\) 一起由同一个真实 \(A,h,U,D\) 锁定**。对每个真实输入有
\[
 e_{Uv}(\epsilon Ah\,\overline{D\lambda})
  = e(\alpha x_\gamma)\, e_U(-r b\bar\lambda)\,e_D(-t a\bar v)
  =e(\alpha x_\gamma)
   \prod_{\rho\mid U}e_\rho(-c_\rho b/\lambda)
   \prod_{\rho\mid D}e_\rho(-c_\rho a/v),\quad
 c_\rho=\epsilon Ah/(B/\rho)\pmod\rho .                                 \tag{1600′}
\]
核号：先把 \(\epsilon Ah/D\) 在模 \(Uv\) 写成 \(r+U(K_\gamma+t\bar D_v)\)；\(\bar\lambda_{Uv}=a+vm\) 给 \(m=-b/\lambda(U)\)，\(D\bar D_v=1+vn\) 给 \(n=-1/v(D)\)。收三个实分母即 \(\alpha x_\gamma\)。不在 \(v\) 处逆 \(U\)，不在 \(\lambda\) 处逆 \(D\)。对每个 \(\rho\) 的 \(c_\rho\) 可以零，仍按原相值。

另记 \(z_\lambda=[r/\!U]_\lambda,\ z_v=[t/\!D]_v\)。由 \(e_{Uv}(r/\lambda)=e_\lambda(-r/(Uv)) e(r/(Uv\lambda))\) 与 \(b v=-1(\lambda)\)，同一原核还精确为
\[
   e\big(\alpha(K_\gamma+z_\lambda+z_v)\big)
       e\!\left((r/U-z_\lambda)/(v\lambda)\right).                     \tag{1601′}
\]
因此若只去最后的实误差，点态核误差 \(O(S^{-1})\)；两真短整数却不能删除、互换成任意选取，或当作独立 \(K\) 系数。末节将其还到实际平方。

## 2. 共同的实大筛和需要保的原孔

指定各素角色的子集 \({\cal S}\)，记 \({\cal F}_{\cal S}\) 为真列合 (1600′)，只保 \(\rho\in{\cal S}\) 的有限相；无论子集怎样，两个原单位门不动。无标时 \({\cal F}_0\)，全标时 \({\cal F}\)。对每个固定 \(q=\prod_{{\cal S}}\rho,\ n_0=B/q,\ c=\epsilon Ah/n_0(q)\)，相乘子的整行只看 \(q,c,\alpha,(v,\lambda)\) 与有限个角色归属，因 \(c_\rho=c/(q/\rho)(\rho)\)。这些局部相仅在定义域求值；如正筛临时补行，可在非单位上任给有界扩张。共同 \((v,\lambda)=1\) 不需修补。其他门至多 \(x\mid\lambda\) 或 \(x'\mid v\)：两大素 \(>v,\lambda\)。在每个真列上以 \(1-1_{x\mid\lambda}\)、\(1-1_{x'\mid v}\) 做四项容斥。每个强制的真小素另作标签：对固定的真实行，能出现的这些标签仅是 \(v,\lambda\) 的真除数，故同时对这些标签的 Cauchy 只费软重、**不**收小素整个长度。固定此等标签后可丢原行限制以正筛；不同标签的输入库分开、每列只进一个。未强制且仍作行乘子的非单位位置按同一有界扩张，使四项复原原孔。

设整数箱 \(L_0=\lfloor x_\gamma\rfloor\)（与 (1599′) 的 \(K_\gamma\) 不同），\(|L_0|\lesssim S^2\)。\(x_\gamma=L_0+\delta_\gamma,\ 0\le\delta_\gamma<1\)。在固定 \((q,c,\text{小素孔标签})\) 上，\(e(\alpha\delta_\gamma)\) 在 \([0,1]^2\) 作幂级，绝对和 \(\le e^{2\pi}\)，每项只把有界行因子与 \(\delta_\gamma^m\) 列乘子分离。对不同真 \(\alpha\) 的加性大筛常数 \(\lesssim S^2\)，包括原同 \(\alpha\) 有界重。也可取截断到 \(|L_0|\lesssim S^2 A^{o(1)}\) 等1的正平滑帽，按 Fourier 衰减和 \(S^{-2}\) 间距对其 Gram 作 Schur。由此单组输出的计数二能为
\[
 \lesssim S^2\,{\cal N}_{\rm bin}\sum_\gamma |a_\gamma|^2/d_\gamma,
 \qquad {\cal N}_{\rm bin}=\sup_{L_0}\sum_{\gamma:\,\lfloor x_\gamma\rfloor=L_0}d_\gamma.
 \tag{1602′}
\]
正 \(d_\gamma\) 将按两法指定。原共同实相可在 \(a_\gamma\) 中，不要求相对于 \(g,k\) 有新光滑。固定实点证明后才以 \(W^*\) 积分。不同 \(q,c\) 的**有号**各组并回时，下节若需 Cauchy 会显列其总数。

## 3. 真原差的短积计数使无标波可直接碰未剪原端

先取 \(q=1,d_\gamma=1/s\)。给定 \(u,g,\ell\) 后 \(d=u-g\ell\) 固定，含交叉角色的四个真素及其排列均只有软重。用实际 \(\ell/P_0\) 帽，原列权总能
\[
 \sum_\gamma |a_\gamma|^2/d_\gamma
       \lesssim M(G/F)J.
\]
确 \(\#u\ll N,\ \#g\ll G,\ \#\ell\ll N/F\)，每个 \(s\mid g\) 有 \(O(sJ)\) 个非零 \(k\)。若额外 \(\ell\) 层已合，它们总共只在这个区间；另一个 dyad 的真实 \(g'\) 只满足 \(G'\le F\)，无需 \(G'=G\)。

在一个非空整数频箱，\(A|h|/B\gg A/M\gg1\)。定 \(g,s,k\) 后正整数 \(ud\asymp M\) 落实短段 \([X,X+\Lambda]\)，其中 \(X\asymp M,\ \Lambda\ll M/(|L_0|+1)\)。其有序原像必满足 \(u\equiv d\ (g)\)。无需素数的短区间分布：
\[
 \#\{u,d\asymp N:\ g\mid u-d,\ ud\in[X,X+\Lambda]\}
 \lesssim \Lambda/g+N^{2/3}g^{-1/3}+\sqrt{gN}.                         \tag{1603′}
\]
证明：固定 \(u\)，允许的 \((d-u)/g\) 是长度 \(O(\Lambda/(gN))\) 的区间，始点 \(f(u)=(X/u-u)/g\)。长度 \(\gg1\) 时直接得 \(\Lambda/g\)；否则用距整数 \(O(\Lambda/(gN))\) 的条件，Fejér 截至 \(H_0\asymp(Ng)^{1/3}\)（把圆弧先加宽 \(O(1/H_0)\) 再与非负 Fejér 核卷积覆盖原弧），上界为体积加 \(O(N/H_0+\sum_{m\le H_0}m^{-1}|\sum_{u\asymp N}e(mf(u))|)\)。对 \(m f\) 有单调一阶导，及二阶导 \(\asymp m/(gN)=:\lambda_m\le1\)；其一阶导经过 \(O(1+N\lambda_m)\) 个整数，距整数 \(O(\sqrt{\lambda_m})\) 的每段长 \(O(1+\lambda_m^{-1/2})\)，余段用一阶导估计 \(O(\lambda_m^{-1/2})\)（单调差分的几何级数分部）。于是内和 \(\ll N\sqrt{\lambda_m}+\lambda_m^{-1/2}\)；合 \(m\) 得 (1603′)。可先取每个真实 dyad 的固定扩区间，负 \(h\) 取绝对后同算。

同箱的真 \(|h|\asymp H_*=(1+|L_0|)M/A\)，\(H_*\ll GJ\)。给定 \(g,s\)，非零 \(k\) 的加权数至多 \(O(H_*/g)\)，因 \(|k|\ll H_*s/g\)，无非零倍数便为零。每 \(ud\) 的真有向四素拆分只软多，故合 \(g\asymp G,\ s\mid g\) 后
\[
 {\cal N}_{\rm bin}\lesssim \frac{M^2}{AG}
        +GJ\big(N^{2/3}G^{-1/3}+\sqrt{GN}\big).
\]
首项用 \(H_*\Lambda\ll M^2/A\)。合 (1602′)，原平方标尺为
\[
 {\cal H}({\cal F}_0)\lesssim
 \frac{JM}{AF}+\frac{G}{F}\,\frac{GJ^2}{M}
                  \big(N^{2/3}G^{-1/3}+\sqrt{GN}\big).                 \tag{1604′}
\]
两个误差即使放 \(G/F\le1\) 其指数亦至多 \(-.16937,-.19789\)。未从整正源取不合法 \(1/F\)：该因子来自真实短 \(\ell\) 帽，而 \(1/G\) 来自同一个频箱里实短积的带同余计数。没有用 \(g\mid U-D\) 或假定 \((u,g)\) 在短段等分。

另一端用 (1570′),(1572′) 的真实平滑 Poisson 总变差：逐共同行至多 \(M G'\)，逐真实四素记录在所有行的累积为 \(O(S^2 A^\mu)\)、\(g'\) 只软除数重，\(\mu=.004240\)。乘这两票得 \({\cal H}({\cal F}')\lesssim G'A^\mu\)；有界的 \((g',n')\) 测试也可在原 \(\widehat f\) **有两真素门**的绝对包上加入，不是说 \(k'\) 各自改符号仍得此范。故在同一原双线性型 \({\cal B}\)（分母 \(M^2S^2\)）上
\[
 |{\cal B}({\cal F}_0,{\cal F}')|+
 |{\cal B}({\cal F},{\cal F}'_0)|
 \lesssim A^{-.001450+o(1)},\qquad
 {\cal B}({\cal F},{\cal F}')
   ={\cal B}({\cal F}-{\cal F}_0,{\cal F}'-{\cal F}'_0)
        +O(A^{-.001450+o(1)}).                                        \tag{1605′}
\]
确主交幂 \(\frac12(.172660+.820200-1+.004240)=-.001450\)，其中 \(G'/F\le1\)；两个误差乘回整 \(.052000\) 仍有余。两无标交至多 \(A^{-.007140+o(1)}\)。即使整体两因子皆只有“普通” \(t_P=1\)，(1577′) 仍保同一真 \(g\)，此结论不变。各附加帽须还是对应真实记录的原平滑父；两个内部 \(n,n'\) 任意关联的掩码不在此结论。

## 4. 实短箱加局部码：两小素均保，或一大素全保

取预定角色子集、\(q\asymp Q\)，\(d_\gamma=1/(s w_h),\ w_h=(|h|,B)\)。这把真列两边反向加权，不改源。原 \(g/s\) 为 \(B\) 单位，非零 \(|k|\lesssim sJ\) 的 \(\sum(k,B)/s\lesssim J\tau(B)\)（按真正非零倍数求和、无虚 \(+1\)），故 \(\sum |a_\gamma|^2/d_\gamma\lesssim MJ\)，或按上节更短人口。固定 \(q,c\) 后，整点 \((n_0,h)\) 在 \(\epsilon Ah=c n_0(q)\) 的指数 \(q\) 格，并在由 \(n_0\asymp M/q,\ L_0\le\epsilon Ah/(q n_0)<L_0+1\) 切出的过原点扇形中，面积至多 \(O(M^2/(A q))\)（取至原点的两个边角与 \(n_0\) 上端）。若整点本原，则相邻不同方向与原点的三角形面积至少 \(q/2\)，同向仅一个，故人口 \(O(1+M^2/(Aq^2))\)，不需 \(c\) 是单位。若 \((n_0,h)>1\)，原 \(|h|\ll FJ<P_{\min},X_{\min}^2\)，故公因子是一枚实际小素 \(x_0\perp q\)。除 \(x_0\) 后同一个格和面积更小的扇形，\(d_\gamma\le1/x_0\) 且 \(\sum_{x_0\asymp X_b}1/x_0\lesssim1\)；给定 \(q,n_0,h\)，从 \(qn_0=B\) 只软多分拆，再从原**非零** \(u-d\) 读 \(g\) 及 \(s|g\)。因此同一个人口上包也控制 \({\cal N}_{\rm bin}\)。原四个小素孔容斥项照 §2，不再税小素长度； \(x_0\) 不需独立于两个孔标签。

整个 \(q,c\) 有 \(O(Q^2)\) 种，所以先合有号组再 Cauchy、对各组用 (1602′)，最后合互不重叠的列二能，得
\[
       {\cal H}({\cal F}_{\cal S})\lesssim (J/M)(Q^2+M^2/A).
                                                                         \tag{1606′}
\]
\(Q\le A^{.3200}\) 时两项分别不超过 \(A^{-.007140+o(1)}\)。这是同一实际 \(A\) 上整两有限小素相，或任一大素相；其余地方取1。任意两端均满足此条件时，用两范即付整乘积。亦可在单端真实正根符号下把上述有限多项及其容斥组合整个移开，**不能**以 (1606′) 单独对付每个未截高端的两个线性交。只有 §3 的精细 \(q=1\) 确给这样的整交。

最后，(1601′) 若保两个真正依列依行的整数，只去软小的末因子，因 \(\sum_\gamma |a_\gamma|\lesssim MJ\)，单端的原正规根误差 \(O(J/S)\)。与另一实际完整端的 \(\sqrt{G'A^\mu}\) 相乘最坏 \(.172660-.199815+.026000=-.001155\)；双误差更小，即这一整数校相在同父可有真绝对余量。不可于是把 \(K_\gamma+z_\lambda+z_v\) 当成与原标签无关的频表。例如只用范围 \(0\le z_v<v,0\le z_\lambda<\lambda\) 的统计模型容许 \(z_\lambda=0,\ z_v=[-K_\gamma]_v\)，整 \(\alpha\) 波便为1。但非原数据上的反例；在真实数据 \(z_v=-K_\gamma(v)\) 必 \(v\mid D K_\gamma+t\)，后者不可能字面零（否则 \(x_\gamma=r/U\)，而 \(|x_\gamma|\gg A/M\)）。真正指定 \(A\)、全带全高的两臂有限相剩余仍须估；不是以任意短整数、或以 (1597′) 的 Haar 代原点。


---

## rawsixunmarkedcentralfourprimemidpoint

# 真四素中央轴的同一个中点：两臂角色之比越过平方根的完整区间

固定真偶 \(A\)，接 centralfourprimesphere exact 22:20:34.711612Z（FS）(1)–(7)，其全部实际窗及平方归一不变。\(s_i=p_i v_i\asymp S\) 四真素相异，\(L=s_1s_2,\ \Delta=j_1s_2-j_2s_1\ne0,\ (A k\Delta,L)=1\)，\(n=-\epsilon Ak\Delta,\ 0<|j_i|\asymp J_i\le H,\ k\asymp G\le F\)。\(\mathcal N=(G/F)/(N^2S^3),\ B_0=CT\asymp N^2 S\)。每个 \(s_i\) 的四实际状态 \(d_i|s_i\) 及其系数如 FS(1)；\(Q=d_1d_2,\ D=L/Q\)。结论属于 FS 整轴四异物理和与其最高低谱中央首矩之间的**同父 signed 比较**，不是在谱展开的单个新形式上截某个整数变量。

## 1. 真中点而不是两臂各选模

原真下行 \(\sqrt D(Qa,b)\) 的 \(a>0,\ b\ne0,\ (a,D)=(b,Qa)=1\)。选整数 \(u,v\) 使 \(Dbu-Qav=1\)；两端 \(x_+=u/(Qa),\ x_-=v/(Db)\) 差 \(1/(Lab)\)。置
\[
 w=a|b|,\quad X=w/B_0,\quad \delta_b={\rm sgn}(b),\quad
 x_c=(x_++x_-)/2,\quad R_{a,b}=Dbu+Qav.
\]
若换 \(u,v\) 的共同代表，\(x_c\) 只移整数。因 \(A\) 偶，\(h=n/2\) 是非零整数，故
\[
 e(n x_c)=e_{Lw}(\delta_b h R_{a,b}),\qquad
 R_{a,b}\equiv1\ (Qa),\quad R_{a,b}\equiv-1\ (D|b|).                 \tag{1}
\]
两模真互素，包括 \(p|Qa\) 的幂留在本侧。令 \(w_L=\prod_{\rho|L}\rho^{v_\rho(w)},\,m=w/w_L,\ C_*=Lw_L\)。给 \(w\) 与状态后，每个 \(\rho|L\) 在 \(C_*\) 的整幂上已有固定正负，记合成 \(r_L\)；在 \(m\) 各实际 prime-power 处独选 \(\pm1\)，记所得带重集合 \(\mathscr R(m)\)。这些选择与所有准许的 \(a|w\)、\(b=\delta_bw/a\) 一一：素幂整个给 \(a\) 或整个给 \(|b|\)，真 \((a,b)=1\)，而 \(\rho|L\) 的分配由状态锁定。\(2\|m\) 时 \(\pm1(2)\) 两份同点保两次；\(2^\alpha\|m,\alpha\ge3\) 绝不取全部四个平方根。固定号 \(\delta_b\) 不增加或减少根的个数。因 \(C_*,m\) 互素，(1) 拆为 \(e_{C_*}(\delta_b h r_L/\!m)e_m(\delta_b h r/\!C_*)\)，分式在各自模取单位逆，\(r\in\mathscr R(m)\)。真 n 无需在 m 单位，m=1 取单点。

在实际测地线坐标 \(y=Y'/(L B_0),\ x=x_c+yz\)，卷积后的剩实权
\[
 I(w,n)=\int w_0^2(1/Y')\,G_\nu\left(XY'(1+z^2)-{1\over4XY'}\right)
                     e\left({nY'z\over LB_0}\right)dz\,dY'/Y' .       \tag{2}
\]
这里 \(w_0\) 是 FS 的紧种子，\(G_\nu(P)\) 为原径密度沿整测地线的弧长积分；\(d\log\sigma\) 是该弧长，无 \(D\) 或 \(Q\) 的新税。在原 \(\Theta,\beta,j\) 模及径内点给定后，(2) 不依 \(a,b\) 的拆法。因此先在**全轴实际有号和**组成 (1),(2)，没有在单个有限 \(\sigma\) 片上互换图。固定 \(w\) 时 (2) 的总变差满足
\[
 \int |w_0^2 G_\nu|\,dz\,dY'/Y'\ \lesssim\
 W_X:=\min(M_\nu,X^{-1/2}, M_\nu/X),\quad M_\nu\lesssim A^{.105432752}. \tag{3}
\]
为核这不是仅平均 \(w\)：把每个 \(Y'\) 的 \(z\) 移至半圆的一端，得 \(P=\pm z+u(1+z^2),\ u=XY'\asymp X\)。\(dY'/Y'=du/u\) 是原积分；定 \(P\)，在 \(u\asymp X\) 积两根的 Jacobian \(2/\sqrt{1+4uP-4u^2}\)，到正根端点是可积平方根。所得 \(\ll\min(1,(X(1+|P|))^{-1/2})\)：正根 \(u_*=(P+\sqrt{P^2+1})/2\)，分两档 \(u_*\gg X\) 与 \(u_*\asymp X\) 直接积分。径坐标到通过 \(i\) 的一条直线之带号 \(P=\sinh \rho\cos\theta\)；故 \(\int G_\nu dP=M_\nu,\ \int G_\nu(P)(1+|P|)^{-1/2}dP\lesssim1\)，后者用 FS 紧逆 Abel 的零参球矩（或直接其径包 \(e^{-\rho/2}\exp\{a_*(\sqrt{R_*^2-(\rho-O(1))_+^2}-R_*)\}\) 及真角均值），端点按核真紧支取。最后改以 \(u\) 积 \(P\)，\(Xdu/u\ll du\)，再积 \(dz/(1+z^2)\) 得 \(M_\nu/X\)。与 PQ 的 ellrawleftcentralgeodesic §2 同变元但这里 \(w/B_0,\ m,\ C_*,n\) 均不同。

## 2. 真两臂在同一点的比角色，及单个任定名单

在原整轴每个固定 tuple、号及 \(w\)，把 \(h\bar C_*\ (m)\) 记作 \(H_*\)。两臂中点波为
\[
 K_i(x)=e_m\!\left(-\epsilon(A/2)k\,j_i\,\overline{w_L s_i}\,x\right),
 \qquad K_1(x)\overline{K_2(x)}=e_m(H_* x)=K(x),\quad
 x=\delta_b r\in (\mathbb Z/m)^*.                                     \tag{4}
\]
这是 \(\Delta/L=j_1/s_1-j_2/s_2\) 的原恒等式，\,\((C_*,m)=1\)；\(e_{C_*}\) 的原单位商及全部实权照留。展开两臂的完整乘法 Fourier，按 \(\chi_1\bar\chi_2=\chi\) 先合，所得恰是 **\(K\) 的 \(\chi\) 系数**，不把两臂有限 Fourier 的模相乘。设 \(P_d\) 为在 \(U_m\to U_d,\ d|m\) 真单位纤维的条件概率平均，\(P_f^\circ=\sum_{d|f}\mu(f/d)P_d\) 正交取精确导子 \(f\)。写 \(h_d=m/d\)，\(B_d=\prod_{p|m,p\nmid d}p\)，则对 \(x\in U_m\)
\[
 P_dK(x)={\varphi(d)\over\varphi(m)}
   \sum_{b_1|B_d}\mu(b_1)c\ {\bf1}_{c|H_*}\,
 e_d\!\left((H_*/c)\overline{b_1}\,x\right),\qquad c=h_d/b_1 .       \tag{5}
\]
确是 \(y\equiv x(d)\) 上删掉 \(p\nmid d\) 的真孔后，将 \(b_1|y\) 代入；\(y/b_1\) 有 \(c\) 个实际自身提升。若 \(p|d\) 但 \(p|h_d\)，因 \(x\) 单位并无附孔，(5) 自动在所需幂处强迫 \(c|H_*\)。升整数代表的变换不影响 (5)。故每个完整精确导子在单位点
\[
 |P_f^\circ K(x)|\lesssim {f\over m}(m,h).
\]
亦可取任意稀的**单个**比角色。对 \(\chi\bmod m\) 由本原 \(\psi\bmod f\) 诱导，开真 Gauss 和，先删 \(b_1|\prod_{p|m,p\nmid f}p\)：每项若 \(c=m/(b_1f)\nmid H_*\) 为零，否则绝对至多 \(c\sqrt f/\varphi(m)\)，包括 \(f=1\)。因而
\[
 |\widehat K(\chi)|\lesssim {\sqrt f\over m}(m,h).                    \tag{6}
\]
(5) 对同导子下的 \(\varphi(f)\) 个角色是完整有号恢复，不能任意点改其系数；(6) 用在选定的小名单才逐个绝对。两者的软因只有素因子数、欧拉商与除数，不含未计的大阶乘。

## 3. 回原四素的统一阈值和真正仍开的矩

固定原 \(k,s_1,s_2,j_1,j_2\) 与状态。所有 \(w_L\) 只有 \(A^{o(1)}\) 种（四枚真素皆 \(\ge A^{.166050}/O(1)\)，\(w\) 在真轴核紧支容许的多项式范围），\(|\mathscr R(m)|\le2^{\omega(m)}\)。在每个真 \(m\asymp M\) 档，\(\sum (m,h)/m\lesssim1\)：按 \(c|h\ne0\) 计 \(m\) 的非零倍数 \(O(M/c)\)，即使 \(c>M\) 也无需虚 \(+1\)。因此整个齐导子 \(f\le Y\) （或其内任取完整导子块）给平方标尺
\[
 \boxed{\quad \lesssim (G/F)\,{GJ_1J_2\over N^2 S}\ Y W_X. \quad}      \tag{7}
\]
这里 \(f|m\) 的数目软，不是相邻 \(Y\) 个各再收 \(Y\)；四素 tuple 只有 \(O(S^2)\) 行，恢复的是原 \(\mathcal N\) 和真实 \(G,J_i\)。若 \(Y\) 依 \(m,w\)，(7) 按真档一致的上确，不是为每个不同除数重作一个外样本。同理，若每条实际记录仅指定 \(T_*\) 个**具体**比角色（允许任意导子），由 (6) 把 (7) 中 \(Y\) 替成 \(T_*\sqrt m\)。这两类的交集可直接从稀名单剔去已取的导子；不借非正子图单调。可依原参数和 \(Y',z,r\) 在两类各自合法的粒度指定，绝不因之删掉相同 \(\chi\) 下成对的某部分 \(\chi_1,\chi_2\)。若要用下一段的精确奇性，选择必须在根集上不变。

原十六 PQR 角、\(G=F,J_1=J_2=H\)，真指数最大
\[
 \log_A{F H^2\over N\sqrt S}\le-.054251,\qquad
 \log_A{F H^2\over N^2S}\le-.496320 .
\]
\(\sqrt m\le\sqrt{XB_0/w_L}\) 与 \(W_X\le X^{-1/2}\) 正抵。于是整个 \(f\le A^{.0500}\sqrt m\) 的全区间、再加每实际行 \(A^{.0500}\) 个**任意高导子**比角色，在所有 \(X\) 的原全窗均可扣，归一平方留 \(-.0042\)。若 \(X\asymp1\)，可同时扣全部 \(f\le A^{.4900}\)；不限制 \(X\) 而改为 \(f\le A^{.3890}\) 则最坏 \(-.001887\)。也可用 (7) 在实际 \(G,J_i,w_L,X\) 扩大窗；例如 \(K\) 下沉成 \(U_{m/(m,h)}\) 的函数，若 \(m/(m,h)\) 落在所选阈内，是该真实记录全部比谱而非仅部分角色。反之平衡 \(m\asymp B_0,\ (m,h)=1\) 仍有整个远高导子群。若不依 \(r\) 改权，完整 \(\mathscr R(m)\) 的平均还使任一在自由 \(\rho^\alpha\|m\) 的 \(-1\) 上非平凡的比角色**严格为零**（\(\rho=2,\alpha=1\) 的局部单位群只有1；两份复制已计）。

FS 的谱结论只在全 \(w\) 与全部真实状态合后使用一次。对这总和 (1)–(7) 控制的几何可以直接据有号恒等式扣掉；不声称把 \(\chi_1/\chi_2\) 施到了单独一个 automorphic form。尤其绝不说每个单独的 \(Q\) 端水平 DC 小：在 \((n,L)=1\) 上它真正带 \(\mu(Q)/Q\)，另一半带 \(\mu(D)/D\)，按 FS(5) 是两份不同实积分的同值总核，普通 \(Q=p_1p_2\) 单独两端可都大。全状态仍准确给 FS 的两次零。若只想写**谱侧**普通标号，则在最高 \(E=L\) 的真实有界符号上 \(H_{s_1}H_{s_2}=w_{p_1}w_{p_2}+O(E_-^{-1})\)；在固定四素与四符号后误差不随 \(j_i,k\)，FS(7) 的满级绝对 \(4,4,2\) 对它计费（最坏 \(.1400695+.0067602-.166050<-.0192\)，满级互补末项为零）。这可在谱侧只写 \(w_{p_1}w_{p_2}\)，**不能**由此逐段删去几何 15 个小系数状态及其水平负参照。未付仍是原四素全新低偶、全 Fricke 正的中央首矩在上述真实高比角色余池的同权物理表示；未给 Goldbach 冻结界。


---

## rawsixunmarkedcentralfourprimesalie

# 平衡四素中央：真中点的 Salié 二次导子在全乘积档越过半模

固定真偶 \(A,\ A_0=A/2\)。接 centralfourprimesphere **22:20:34.711612Z**（FS）及 centralfourprimemidpoint **22:26:11.595117Z**（MP）实际四素、两非零钟、共同 \(k\)、真实十六取向和同一原球轴。\(s_i=p_i v_i\asymp S,\ L=s_1s_2,\ \Delta=j_1s_2-j_2s_1\ne0,\ (A k\Delta,L)=1,\ k\asymp G\le F,\ |j_i|\asymp J_i\le H\)。\(w=a|b|\asymp B_0 X,\ B_0=CT\asymp N^2 S\)，\(a>0,b\ne0,(a,b)=1\)。各实倍档不对 \(a\) 与 \(b\) 另加原档以外的限制。设
\[
 w=2^\alpha w_L c,\quad w_L=\prod_{\rho|L}\rho^{v_\rho(w)},\quad
 (c,2L)=1,\quad \delta=(c,A_0 k\Delta),\quad
 \kappa=\prod_{p:\ v_p(c/\delta)\ {\rm odd}}p.                       \tag{1}
\]
原四素都是奇素。结论：在原整个 \(G,J_i\) 下，所有 \(\kappa\le A^{.4475}\) 的完整有号几何，在所有实际 \(X\) 合后于原平方标尺 \(\lesssim A^{-.00060+o(1)}\)，包括该片**全部高本原比角色和两原钟**。普通 \(c\asymp B_0,\ X\asymp1\) 的 \(\sqrt c\) 指数最多 \(.4421\)，此范围严格超过其平方根。还可在其补集扣 MP(7) 的全低比角色及其准许的稀高名单；不是说已过一般 \(\kappa\asymp c\) 的高比角色。这里没有改变 FS 的谱母。

## 1. 真二次字符与每个整数的径收费

在 MP(1),(2) 的四个位置标记及 \(2^\alpha\) 自身的两重号之外，奇部真根为 \(r^2=1(c)\)，输入 \(h=-\epsilon A_0 k\Delta\,\overline{2^\alpha L w_L}(c)\)。故 \((h,c)=\delta\)。奇素幂的两根就是 \(\pm1\)；降到 \(m=c/\delta\) 后每个根的复制重数是 \(2^{\#\{p|c:p\nmid m\}}\)。其余整根和等于
\[
  \sum_{r(m):\,r^2=1} e_m((h/\delta)r)
  ={ {\mathfrak g}(1;m)\over m}\sum_{y(m)^*}
       \left(\frac{y}{m}\right)e_m\!\left(-y-\frac{(h/\delta)^2}{4y}\right).
\]
确由 \(\mathbf1_{r^2=1}=m^{-1}\sum_y e_m(y(r^2-1))\)，\(h/\delta\) 单位使只有单位 \(y\) 存活，再完成平方。\(m=1\) 取单项1。Jacobi 符的本原导子恰是 (1)，不把它与 MP 的两臂角色比 \(f\) 等同。下面在变形前的真实几何中估这个事件。按 MP(3)，给每个 \(w\) 的原径绝对积分是 \(W_X\lesssim\min(M_\nu,X^{-1/2},M_\nu/X)\)，尤其 \(\sqrt X W_X\lesssim1\)。定 \(w\) 时其非负实包不看四素、\(j_i\)；在共用 \(Y',z\) 后，唯一的实相 \(e(nY'z/(L B_0))\) 真正分作两臂。

记 \(\mathcal K\) 为事前共同的平方自由奇数表、\(K_{\mathcal K}=\sum_{\kappa\in\mathcal K}\kappa^{-1/2}\)，截至核的多项式范围。给定整个 tuple 包括两 \(j\)，全部 \(\delta|A_0 k\Delta\) 真非零。定 \(2^\alpha,w_L,\delta,\kappa\)，每个 \(w\) 必为 \(2^\alpha w_L\delta\kappa u^2\)，\(u>0\)，故真实人数 \(\ll\sqrt{B_0 X/(2^\alpha w_L\delta\kappa)}\)，非空已使右边至少常数，不能多加1。各 \(w\) 的真根或真 \(a,|b|\) 分拆仅软多。大 \(\delta>Z\) 的归一费用于是
\[
 \lesssim (G/F){G\,K_{\mathcal K}\sqrt X W_X\over\sqrt{B_0}}\,
               {J_1 J_2\over\sqrt Z},                                 \tag{2}
\]
其中 \(w_L>1\) 时另获 \(E_-^{-1/2}\)，一旦至少一个 \(d_i\ne p_i\) 另获 \(E_-^{-1}\)；\(E_-=A^{.166050}\)。这两项额外因子直接来自 \(w_L\) 及真实 FS(1) 系数，不来自高谱扣除。

## 2. 完整除数门的一次共同旋转，保原两钟并还单素孔

固定 \(w,2^\alpha,w_L,c\) 及 \(\delta|c\)，取整指标
\[
 1_{(c,A_0k\Delta)=\delta}
  =\sum_{e|c/\delta}\mu(e)1_{t|\Delta},\quad
 t=\frac{\delta e}{(\delta e,A_0 k)},\qquad
 1_{t|\Delta}=\frac1t\sum_{\lambda(t)}
      e_t(\lambda j_1/\!s_1)\,\overline{e_t(\lambda j_2/\!s_2)}.        \tag{3}
\]
因 \(t|c,\ (t,L)=1\)，这是原 \(\Delta/L\) 同模的恒等式，不是假各端的独立随机变化。许在 \(\delta,\kappa,w\) 处乘预定有界权，而不能给尚未合齐的每个 \(j\) 另择表。真四异可先在完整有号母用均匀四色松紧恒等（四指定不同颜色的原概率 \(4^{-4}\)）分离两臂，固定颜色后再估。固定 \(a,|b|,\delta_b,Y',z,k,\lambda,t\) 时，原主要状态 \(d_i=p_i\) 的第一端点形式恰为
\[
 \sum_{p,v}\beta_{pv}
 \sum_{\substack{j\ne0\\(j,pv)=1}} f(j/J)\,
      e_{ap}(-\epsilon Akj/\!(bv))\
      e_t(\lambda j/\!(pv))\
      e(\theta j/(pv)).                                                  \tag{4}
\]
此 \(\theta\) 含 \(\Theta-\epsilon Ak(Y'z/B_0-1/(2ab))\)，统一积性模态可入 \(f,\beta\)，不依 \(p,v,j\)。若取另一端点，有限相为 \(e_{|b|v}(\delta_b\epsilon Akj/\!(ap))\)，实项改用 \(Y'z/B_0+1/(2ab)\)：两种逐臂写法相同，因为完整一次互反正好补实际 \(1/(abpv)\)，没有各给一份新的 Fermi 测度。

作**两真实载体**的解放。取 \(by\equiv-\epsilon Ak(a),\,0\le y<a,\ az-by=\epsilon Ak\)。即使 \(p|a,v|b\) 仍有 NC(2) 的两处有限相与实 \(y/a\)。新扭用 \(e_t(\lambda j/\!s)=e_s(-\lambda j/\!t)e(\lambda j/(ts))\)，\((s,t)=1\)。把 \(j\) 的原光滑窗暂填全后 Poisson，唯一一个整指标 \(i\) 在宽 \(S/J\)、中心 \(-\theta-y/a-\lambda/t\) 的迅降环内，真实两个素孔变为
\[
 v\,\bigm|\,t(y+ai)+a\lambda,\qquad
 p\,\bigm|\,t(z+bi)+b\lambda .                                          \tag{5}
\]
两整数的 \(a,b\) 行列式恒等 \(\epsilon Akt\)。若其中之一在实际**双命中**字面等零，另一枚素须整除 \(Akt\)，这与 \((Akt,pv)=1\) 矛盾。故每个 \(i\) 可从两个真实非零整数读回 \(p,v\)，全钟绝对至多 \(O(S A^{o(1)})\)，包括任意原颜色、\(\beta_{pv}\) 与有限相。一般的远环有任意次快降足以付其除数。这里 \(S/J\gg1\)，没有在逐 \(v\) 的短段偷省端点。

原 \((j,pv)=1\) 必还两处孔。\(j=pj'\) 时只余 (5) 的 \(v\) 孔，Poisson 费 \(J/p\)、宽 \(v/(J/p)\asymp S/J\)，中心仍上述共中心。若 \(t(y+ai)+a\lambda\ne0\)，\(v\) 只软多而 \(p\sim P\) 的真次数正抵 \(1/p\)，故此部也是 \(O(S A^{o(1)})\)。若字面零，至多一个 \(i\) 且 \(\lambda\) 必为模 \(t\) 的一个固定类（必须 \(a|ty,\ \lambda=-ty/a\bmod t\)）；额幅 \(\ll SJ/P\)。\(v|j\) 则只余另一真载体及至多一个类 \(\lambda=-tz/b(t)\)，额幅 \(\ll SJ/R,\ v\sim R,\ PR\asymp S\)；\(s|j\) 真空。写 \(U_i=1+J_i/E_-\)。两臂 (4) 在同一个实际 \(\lambda\) 上乘合后，其绝对均值 \(\lesssim S^2(1+U_1U_2/t)\)：取两岸的例外类之并至多4个，两处可重合，重合只收一个 \(1/t\)，绝不乘两次。真实 \(a=1,|b|=1,t=1\) 或 \(a,b\) 含 \(Ak\) 的接触亦在此式。帽 \(f\) 可随原几何一致光滑；先估变换后的绝对值，不利用各素权的符号。

先在主要状态 \(d_1=p_1,d_2=p_2\) 且 \(w_L=1\)，于是 (1) 中 \(c=w/2^\alpha\) 不依内素；其余的与 \(w\) 互素门在两端各自保。\(t\ge t_\delta:=\delta/(\delta,A_0 k)\)。每个已给的 \(w\) 仅软多 \(\delta,e\)；先按可能 \(w=2^\alpha\delta\kappa u^2\) 计其数。给定原 \(k\)，
\[
 \sum_{\delta\le Z}\delta^{-1/2}\ll\sqrt Z,\qquad
 \sum_{\delta\le Z}\frac1{\sqrt\delta\,t_\delta}\lesssim1                 \tag{6}
\]
（写 \(\delta=d l,\ d=(\delta,A_0 k)|A_0 k\)，真 \(\sum l^{-3/2}\) 收敛）。所以小 \(\delta\) 的同一归一费用为 (2) 的共同前因乘 \(\sqrt Z+U_1U_2\)。\(k\) 始终是原同一个整行，不曾把 \(\delta|A_0 k\) 当作稀的独立事件。

## 3. 改状态和撞素的进程，不能把此前原母的坏行搬来

当 \(w_L>1\) 时先指定四个标签中究竟谁整除 \(w\)，并固定这些素与在 \(w\) 的准确赋值；其余未钉标签各保不整除 \(w\)，故 \(w_L\) 此后已知、\(c\) 在给定 \(w\) 后不再依未抽出的标签。非主状态也照原系数，位于本分支。此处只需较粗的一臂上包，**不需**在坏行仍有第2节的 \(1/t\) 例外平均。

无指定素的普通臂可用 (5) 连其两个单孔给 \(S U_i\)。指定恰一真素时，取使它为下述 \(v\) 的真实端点（p 已定就换另一端与相应实校正）。写 \(t=t_a t_b,\ t_a|a,t_b||b|\)，由 \(a\perp b\) 唯一，\(t\perp pv\)。定 \(v\) 后合 \(e_{ap}\) 与 \(e_t\) 的共模 \(q=ap t_b\)。完整 \(j\) 的加频整数 \(H_0\) 满足
\[
 H_0\equiv-\epsilon Akt_b\,\overline{bv}^{(ap)}
     +\lambda p(a/t_a)\overline{pv}^{(t)}\pmod q .
\]
在 \(a t_b\) 上类不依 \(p\)：第一项只用真逆 \(bv(a)\)，第二项由 \(p\overline{pv}=\bar v(t)\) 后乘 \(a/t_a\)。并有 \(p\mid bvH_0+\epsilon Akt_b\)，此整数非零（\(v\nmid Akt_b\)）。Poisson 的真中心 \(-a t_b\theta/v\) 也不看 \(p\)，故只 \(1+O(P/J)\) 个类中整提升，每个真除数读 \(p\)。两孔在此可直接估，\(p|j\) 合所有 p 至多 \(O(J)\)，\(v|j\) 至多 \(O(PJ/v)\)。得到单臂 \(\lesssim (S/v) U_i\)。指定两素则只 \(O(J_i)\)。若 \(d_i\ne p_i\)，FS(1) 的真系数 \(\le1/E_-\)；有零或一指定素时即使平凡合短钟也在上述对应界内，两素全定仍 \(\le J_i\)。所有正负、两个真单位孔均保，未将原球上的某个已扣负均值移入新门。

对 \(\delta\le Z\) 仍照 (3) 及 \(w=2^\alpha w_L\delta\kappa u^2\) 的人数，再合指定素。对一条臂，给定标签的个数乘该臂上述上界、再除来自这条臂的 \(\sqrt {w_{L,i}}\)，总至多 \(S U_i\)：指定一素时原 \(O(v)\) 候选抵其固定后的 \(1/v\)；指定两素时 \(S\cdot J_i/\sqrt{s_i}\le S U_i\)；没指定则原式。枚举的是四真标签的实际状态，绝非允许 \(w_L\) 自由取全部整数。于是该支小 \(\delta\) 至多 (2) 的共同前因乘 \(U_1U_2\sqrt Z\)。在大 \(\delta\) 部分用 (2) 的真实额外 \(E_-^{-1/2}\)（撞素）或 \(E_-^{-1}\)（至少一个 \(d_i\ne p_i\)）。两种异常的交择前者已足。

## 4. 数值与同母组装

共同前因为 \((G/F)(G/\sqrt{B_0})K_{\mathcal K}\sqrt X W_X\)。主要状态取 \(Z=J_1J_2\)，主支 (2),(6) 即乘 \(O(\sqrt{J_1J_2}+U_1U_2)\)。异常支另取 \(Z=A^{.20}\)，不能把这个小截点移给主要状态的大 \(\delta\)。令 \(\mathcal K=\{1\le\kappa\le A^{.4475}\ \text{平方自由奇}\}\)；\(K_{\mathcal K}\ll A^{.22375}\)。真实十六角、\(G=F,J_i=H\)，各项归一指数按序：
\[
 \begin{array}{c|c}
 \text{主支普通，大/小 }\delta &-.000639\\
 \text{主支两个单孔的真实同类额收} &-.162601\\
 \text{异常支小 }\delta &-.062601\\
 \text{异常支大 }\delta\ (\text{撞素，较弱的额因子})&-.013526 .
 \end{array}                                                             \tag{7}
\]
第一行即 \(\max (f+h-\nu-\sigma/2)+.22375\)；其它按 (2),(6) 及 \(U_i\) 各出一份，所有 \(X\) 只借 \(\sqrt X W_X\lesssim1\)。也可直接用以上各式为任意共同目录 \(\mathcal K\) 计费。括号门在原单位 \(j\) 的同一物理首矩上，既不需真 \(G\) 小，也不把其中某个谱形式说成消失。若同时使用 MP 的比角色结论，先把这里完整 \(\kappa\) 栏的**全部**真比角色付过，再在其补集以 MP(5),(6) 逐 tuple 使用那份点态完整比角色票；\(\kappa\) 条件在该方向已只是实际 \(w,k,\Delta,L\) 的外指标。反向从已剪比角色表再用 (5) 的整 \(j\) 钟则没有这样的许可。FS 的两半水平 DC 各自只在全十六状态重组时消，留在剩的完整几何等式中；不从大 \(\kappa\) 子图凭空扣参考。普通高 \(\kappa\)、高比的真实中央有号首矩仍开。


---

## rawsixunmarkedcentralfourprimeendpoint

# 四素普通取向的双水平参考直接归还：偏边整高波、平衡真双频小段

仅用固定偶 \(A\) 的 FS=centralfourprimesphere **22:20:34.711612Z** (1)–(7)、MP=centralfourprimemidpoint **22:26:11.595117Z** §1 及 FO 的真有界共同两钟。\(s_i=p_i v_i,\ P\asymp p_i,\ R\asymp v_i,\ PR\asymp S,\ \Pi=p_1p_2,\ V=v_1v_2,\ L=\Pi V,\ \Delta=j_1s_2-j_2s_1,\ n=-\epsilon Ak\Delta\ne0,\ (n,L)=1\)。\(B_0=CT\asymp N^2S,\ \mathcal N=(G/F)/(N^2 S^3)\)；\(b_k\) 是 \(k\asymp G\le F\) 的真共同有界系数，\(0<|j_i|\asymp J_i\le H,\ (j_i,s_i)=1\)。不需要两钟、各真实 \(\beta_s\) 或 \(b_k\) 为正。本文回 FS 最高低偶正的原**普通标号 \(w_\Pi\)**，不是十五个很小物理状态的逐档单调比较，也不以水平 DC 小为假设。

## 1. 立同一张有两份参考的几何账

MP §3 末的同级绝对 \(4,4,2\) 给 \(H_{s_1}(w)H_{s_2}(w)-w_{\Pi}=O(E_-^{-1})\) 在最高低源的全误差 \(\lesssim A^{-.0192}\)，\(E_-=A^{.166050}\)。FS §3–4 的非零 continuous、高实和十五个正旧来源对**每个**实际状态也可用相同界：负旧向量/奇反射/负全 Fricke 仍由各自整轴消，剩真标号仅是有界且对固定原素、其符号不变的 \(w_V\)（\(w_L=+\) 上即 \(w_\Pi\)）。只漏一素的原聚合在此照 FS(6),(7)，没有在同形 \(f\) 内按 \(j,k\) 换号。于是 FS 的未付首矩与以下**整个**普通 \(Q=\Pi,D=V\) 四异量之差是已付误差：
\[
        \mathrm{physical}_{\Pi,V}-
          \mathrm{DC}^{+}_{\Pi}-\mathrm{DC}^{-}_{V}.                    \tag{1}
\]
这两个参考确需减，二者不互相抵消。每份是 FS(5) 把本折水平平均扩成完整轴后的真实项；低半补差及非零连续只在整轴付一次。另一个端点选 \(Q'=V,D'=\Pi\) 时角色全换且两臂相同步换，仍为 (1) 的同一对端点。

设 \(a>0,\ b\ne0,\ (a,D)=1,(b,Qa)=1\)；先在 (1) 的物理项取任一事前光滑乘积档 \(w=a|b|\asymp B_0\)，即 \(X\asymp1\)。再定 \(a\asymp B,\ |b|\asymp T_1,\ B T_1\asymp B_0\) 的光滑正/负两档，可用一份光滑分割且交换真两端令 \(B\lesssim T_1\)。**参考各自也分成全分割，但用其自身的连续变量**：对于 \(\mathrm{DC}^+_Q\) 是 \(a\in\mathbb Z_+\) 和连续实 \(b'\)，对于 \(\mathrm{DC}^-_D\) 是 \(|b|\in\mathbb Z_+\) 和连续实 \(a'\)（两种方向约定容常数对称），并取同样 \(\psi(a/B)\psi(|b'|/T_1)\) 等正分割。不要求一份虚拟整数 \(b\) 在两个参考都存在。下面每个小端物理格都以“物理减这两份”作 signed 估计。

这套分割的等式可直接验：在真水平移 \(x\in[0,1)\) 上，固定原下行 \(\sqrt D(Qa,b)\)，沿纵轴的高端点 \(x_+=u/(Qa)\) 不动，其中 \(u=(Db)^{-1}(Qa)\)；低端点改为 \(x_+-1/[La(b+Qa x)]\)。用弧长与 MP 的 Fermi 变元，再对全部 \(b\equiv b_1(Qa)\) 和 \(x\) 合，自然得到 \((Qa)^{-1}\int_{\mathbb R}db'\)，其中 \(b'=b+Qa x\)，有限因子在单位 \(b_1\) 求和恰 \(c_{Qa}(n\bar D)\)。新分割仅在此**完整**连续 \(b'\) 上做，绝非水平移以前的 \(b\) 标记。对端交换同理。特别有限 \(b\)-Poisson 的字面零频就是这份 \(\mathrm{DC}^+_Q\) 的对应分割，不是一般恒等为零。另端 \(\mathrm{DC}^-_D\) 在本格的绝对上界为
\[
 \lesssim (G/F)\,\frac{GJ_1J_2}{D\,T_1}.                                 \tag{2}
\]
因 \(n\perp D\)，若 \((D,b)>1\) 则 \(c_{D|b|}(n)=0\)；否则其幅 \(\le(|b|,n)\)。先取真实 \(w/B_0\asymp1\) 径绝对积分 \(O(A^{o(1)})\)，实 \(a'\) 档的长度 \(O(B_0/T_1)\)，再用 \(\sum_{|b|\asymp T_1}(|b|,n)\lesssim T_1\)（真非零 \(n\)）及 \(1/(D|b|)\)，恢复 \(\mathcal N\)、四素和各原 \(j,k\) 即 (2)。因此可扣整个本格的 \(b\)-Poisson 零频而不漏另一个端点的真实参照；在未处理的 \(X\) 仍保 (1) 的该两份参考。没有把 \(w_\Pi\) 的单标号在每个几何格誊作已付层。

## 2. 完成较长的真整数，保射影上同一个 \(j/v\)

固定 \(a,p_i,v_i,k\) 的两实际端点。把实坐标取 \(x=x_++Y'z/(LB_0),\ y=Y'/(LB_0)\)；剩实相 \(e(nY'z/(LB_0))\) 各入对应臂 \(\alpha_{p,v,j}\)，和原 \(\beta,j\) 帽、\(\Theta\) 一起保。原共同 \(Y',z\)，绝不为两臂各选一个实点。对 \(|b|\) 真正 Poisson 后除符号外得
\[
 {T_1\over Qa}\sum_h
    \widehat\Phi_{a,Y',z}\big(h T_1/(Qa)\big)\,
       S(n\bar D,h;Qa),\quad K_0=P^2 B/T_1\asymp P^2 B^2/B_0 .           \tag{3}
\]
\(S(m,h;c)=\sum_{x(c)^*}e_c(m\bar x+h x)\)；\(b<0\) 相应第一输入符号可同时移两臂。真正共同帽可取
\[
 |\widehat\Phi_{a,Y',z}(\xi)|\lesssim_C \mathcal B(Y',z)(1+|\xi|)^{-C},
 \qquad\int\mathcal B\,dz\,dY'/Y'\lesssim1 .
\]
为核 uniform 于 \(a/B\)：\(G_\nu(\pm z+(a/B)(|b|/T_1)(BT_1/B_0)Y'(1+z^2))\) 配 \(|b|/T_1\) 紧帽，任定阶导数因 \(BT_1/B_0\asymp1\) 只需固定倍宽正包 \(G_{\nu,+}\)；对 \(|b|/T_1\) 取导数绝对积分、缩 \(a/B\) 的收缩换成共同略大区间，可用 MP(3)/PQ ellrawleftcentralgeodesic (2) 的同一两根 Jacobian 证上述整范。该帽在固定 \(a,p,p',h\) 后与两个 \(v_i,j_i\) 均无关。\(K_0<1\) 时非零 \(h\) 依实际快尾支付，不附加虚 \(+1\)。

已借 (1) 唯一去掉 \(h=0\)。先 \((a,\Pi)=1,(h,\Pi)=1\)。以原四异的四色恒等定色分两臂。将模 \(a\) 的 Kloosterman 打开（可令 \(x\) 为原逆数，仍在单位页），两枚 \(p\) 的实际因子按 CRT 归位。第一臂为
\[
 T_{p,p'}(x)=
 \sum_{v,j}\alpha_{p,v,j}\,
   e_a(-\epsilon Akx\, j/\!(pv))\
   S\!\left(-\epsilon Akj/\!(av),\ h/\!(a p');\,p\right),               \tag{4}
\]
另一臂按所配符号互换 \(p,p'\)；另有共同 \(e_a(h/\!(pp'x))\) 模一，在两臂 Cauchy 时才取模。实际 \(a\perp v_1v_2\)、\((j,pv)=1\) 仍在各自源，\(a,k\) 可有公因。对固定 \(p,a,h\)，真 \(p'\mapsto h/\!(a p')(p)\) 只有 \(O(1)\) 重。对这一端的完整正方，扩 \(p'\) 此页及 \(x\) 到完整 \(a\) 加性页。先用 \(\sum_B|\sum_d C_d S(d,B;p)|^2\le p^2\sum_d|C_d|^2\)，再 \(x(a)\) Parseval，得到 \(a p^2\mathfrak E(p,a)\)，其中真自碰必须
\[
       p\mid j_1v_2-j_2v_1,\qquad a\mid Ak(j_1v_2-j_2v_1).             \tag{5}
\]
这里 \(j_1,j_2,v_1,v_2\) 暂指**同一臂的两个自副本**，不是原跨臂的 \(\Delta\)。读数时不假 \(a\) 为素，不除 \(A\) 或 \(k\)。字面非等的 \(j_1v_2-j_2v_1\) 和其 \(Ak\) 倍先读 \(p\) 后读 \(a\)，都仅软多。字面等则 \((j_i,v_i)=1,\ v_i\) 真素，迫 \(j_1=j_2,v_1=v_2\)；仅这一支保所有 \(a\)。故每臂
\[
     \sum_{a\asymp B,p}\mathfrak E(p,a)
                \lesssim (RJ_i)^2+B S J_i .
\]
在两端同 \(h,k,Y',z\) 作 Cauchy，只在上述同臂正方用几何库存。它对固定 \(k\) 不随 \(h\) 的具体值；若每 \(a,k,Y',z\) 事前只许至多 \(Y\) 个非零 \(h\)（对 \(p,p'\) 与内源共同），可以在 \(a,k\) 的 Cauchy 前先取这个行标或者在展开的正方外计该行次数。因 (3) 一范与列数至多 \(1\) 和 \(Y/K_0\)，归一主支在两端取 \(J=\max J_i\) 时为
\[
 \lesssim (G/F)\frac{G B P^2}{N^2 S^3}
       \big((RJ)^2+B S J\big)\ \min(1,Y/K_0).                            \tag{6}
\]
不问信用菜单时该 minimum 取1。

## 3. 素平方模、非单位真 \(h\) 与全窗

若 \(p|a\) 或 \(p'|a\)，在原 (3) 直接用 Weil \(\tau(Qa)\sqrt{Qa}\sqrt{(a,n,h)}\)，不试图把这个 \(p\) 的新高次拆成两个独立小素。固定非零 \(n,\ (n,p)=1\)，只有真 \(p\mid a\) 的非零整数，\(\sum_{a\asymp B,\ p|a}\sqrt{(a,n)}\lesssim B/P\)；若两大素皆整除，已被并覆盖。设 \(C_0=(G/F)GJ_1J_2/B_0\)，此支总量 \(\lesssim C_0 B^{3/2}\min(1,Y/K_0)\)。若 \((a,\Pi)=1,\ p|h\ne0\)，在 \(p\) 页的首输入真单位，故该局部是 \(-1\)；另一枚素至多 \(2\sqrt{p'}\)（亦坏时只1），整 \(a\)-页保 \((a,n)\)。非零 \(p\)-倍数沿真实平滑带的总系数 \(\ll 1/P\)，含 \(K_0<P\) 的真快速尾。然后再合 \(a\asymp B\) 的同一固定非零 \(n\) 的除数均值。故这一真实单坏/双坏的并 \(\lesssim C_0 B^{3/2}/\sqrt P\)。若专取全部 \(0<|h|\le A^{.1080}\)，因 \(P\gg A^{.166050}\) 此支本身为空；若选任意位置的目录要额保其每 \(h\) 对整 \(Q\) 的单位门，不能把短**位置**变为任意有坏素的小名单而照领该零税。

在 \(X\asymp1\) 所有 \(B\lesssim T_1\)，\(Q\) 取短端所配的两素，其尺度 \(P\) 可为原 \(P\) 或原 \(R\)，都满足 \(\alpha=\log_A P\in[.166050,\sigma-.166050]\)。固定真 \(A\) 的新结论：
* 若 \(\min(a,|b|)\) 的**整光滑档** \(B\le A^{.3300}\)，本档所有非零 \(h\)、所有 \(k,j,J,G\)，不论 \(w\) 的 Jacobi 导子与角色之比，全部 physical 减自己两份实际 DC 都 \(\lesssim A^{-.00125+o(1)}\)（原平方标尺）。不声称可在此结论上另后选依 \(j,v\) 的坏 \(\kappa\) 而仍有原 \(b\)-Poisson。
* 若 \(A^{.3300}\le B\lesssim \sqrt{B_0}\)，则在 (3) 的**真长端一整次 Poisson** 中可扣 \(0<|h|\le A^{.1080}\) 的整个子带（以及零频按前述配账），\(\lesssim A^{-.00125+o(1)}\)。更一般可在 (6) 与当前 \(p|a\) 估计的真实共同范围内，控制原行共同、至多 \(A^{.1080}\) 个单位 \(h\) 的任意位置，非单位的交须按上一段独自计。两端形状交换时总是两臂一起改用相应的同一原端。

十六 PQR 角的复算：\(C_0\) 满档 exponent 至多 \(-.496320\)。在 \(B=A^{.3300}\)，\(p|a\) 全项最高 \(-.001320\)，\(p|h\) 为 \(-.084345\)；(6) 的非等及字面等两项 \(-.166320,-.005016\)。在 \(B\ge A^{.3300}\)，代入 \(A^{.1080}/K_0\)：(6) 的字面等项为 \(GJ\,A^{.1080}/S\)，幂 \(\le-.007862\) 而与 \(B\) 无关；非等项至多 \(-.166282\)，\(p|a\) 的真平方区至多 \(-.001282\)，都在较小 \(B\) 最坏。(2) 在 \(T_1\gtrsim\sqrt{B_0}\) 后 \(\le A^{-.38635+o(1)}\)。软接口可统一留上述 \(-.00125\)。真正普通 \(a,|b|\asymp\sqrt{B_0}\)、大单位 \(h\) 的有号源仍开。若另用 MP 或 centralfourprimesalie 的 \(\kappa,f\) 条件，不能在 (3) 的一段 \(h\) 上盲截整数 \(w\)：它们只在整个未切的 \(b\)-整数源或明确重付交时适用。


---

## rawsixunmarkedcentralfourprimeprogressions

# 平衡四素中央真正高整数波：按原素的一整条进程作一次逆变换

固定偶 \(A\)，保留 FS=centralfourprimesphere 22:20:34.711612Z 的普通取向及 EP=centralfourprimeendpoint 22:37:59.977985Z 的两个真实水平参考。本文进入 EP 的未付普通几何：\(X=a|b|/B_0\asymp1,\ a\asymp B,\ |b|\asymp T,\ BT\asymp B_0=N^2S,\ A^{.3300}\le B\lesssim T\)；如原较短端为 \(|b|\)，先在两臂和两个参考同时作 EP §1 的对调。原两真 \(s_i=p_i v_i,\ P\asymp p_i,\ R\asymp v_i,\ PR\asymp S\)，四素全异、\(Q=p_1p_2,\ D=v_1v_2,\ n=-\epsilon Ak(j_1s_2-j_2s_1)\ne0,\ (n,QD)=1\)。真实 \(G\le F,\ J_i\le H,\ J=\max J_i,\ U=1+J/E_-,\ E_-=A^{.166050},\ \mathcal N=(G/F)/(N^2S^3)\)。全用同一原 \(Y',z,k,\Theta\)、原符号与相同两份短钟。不用 #571 或 #573。下述新进程是 **EP(3) 的整个有号整数 \(h\) 在本地的一类**（保原全 \(\widehat\Phi\)），不可再任意挑这类中若干 \(h\)。在 \(B\asymp T\) 时自然整数波长 \(P^2\)，单个模 \(p\) 的进程横过整个该带，绝非只取 \(h\) 的小绝对值。

## 1. 原几何中的分歧与本地真零类

先在 EP 的真正未拆 \(h\) 的有号物理项去 \(p_i\mid a\)。定 \(a\) 时其中的真 \(p\) 只有除数软多；按 FS §2 的原双载体 \(v\mid y+ai,\ p\mid z+bi,\ az-by=\epsilon Ak\) 的全钟及两个 \(j\)-孔（此处 \(z\) 为该式的整数）得一指定 \(p\) 的绝对钟 \(\lesssim(J+R)U\)，另一臂总绝对钟 \(\lesssim SU\)。若 \(a\mid Ak\) 或 \(b\mid Ak\)，真实双命中仍不能有整零载体，只原单孔的额峰已计在 \(U\)。所以该并的整物理费用 \(\lesssim(G/F)G(J+R)U^2/S\)。此处 \(p\mid a\) 导致 \(p^2\mid Qa\) 且 \(p\nmid n\)，故自己的整 \(h=0\) Ramanujan 严格为零。EP 的反端参考按它自身连续变量在整档一次估 (2)，不在连续 \(a'\) 上捏造 \(p\mid a'\)。以下 \((a,Q)=1\)，本端 \(h=0\) 若以整进程补入后须减回：在本档只用每个非零 \(n\) 的 \(\sum_{a\asymp B}(a,n)\lesssim B\)，其绝对成本 \(\lesssim(G/F)GJ^2/(QB)\)；反端仍是 \(\lesssim(G/F)GJ^2/(DT)\)。任意有界人数组分若实际含零，亦可用同一逐真实记录的正自端界；以下两个非零进程均不含此项。

定 \(a,k,Y',z\) 及四异预定四色。按有号源的精确四色期望分离标签，非某个正方删行。EP(3) 若取 \(h\equiv r(p)\)，只对剩余 \(a p'\) 的整数串作逆 Poisson。设 \(p=p_1,p'=p_2\)，定第一臂
\[
 C_p(x;b)=\sum_{\substack{v,j\\v\nmid a,\ (j,pv)=1}}\alpha_{pvj}
     e_a(-\epsilon Akj\overline{p v b})\
     e_p(-\epsilon Akj\overline{a v x}),\qquad
 \widehat C_p(u;b)=p^{-1}\sum_{x(p)^*}C_p(x;b)e_p(ux).                     \tag{1}
\]
\(\alpha\) 含原 \(\beta,f,j\) 真孔与 \(e((\Theta-\epsilon AkY'z/B_0)j/(pv))\)，不依 \(b,x,p'\)。有界的实分离模态仍附各自原臂。另一臂 \(C'_{p'}\) 用共轭**已含入**的实际相、自己的 \(v',j'\)，以下作乘积；不须假两系数相等。在整数 \(b\in\mathbb Z,\ (b,a p')=1\) 保另一原臂 \(\widetilde C'_{p'}(b)={\bf1}_{p'\nmid b}C'_{p'}(b;b)\)，而第一臂恰变为
\[
                   e_p(-u b)\widehat C_p(u;b),\qquad
                         u=r\,\overline{a p'}\pmod p .                    \tag{2}
\]
严格由 \(h=r+p l\)：原有限代表在 \(a p'\) 必等实际整数 \(b\)，在 \(p\) 为 \(x\ne0\)，残相为 \(e_p(r(x-b)\overline{a p'})\)。原 \(T/(Qa)\)、Poisson 的 Jacobian 只留下 (1) 的 \(1/p\)；\(\Phi_{a,Y',z}(b/T)\) 在 \(b\) 自己的原紧窗，允许 \(p\mid b\)，否则不是完整进程。两端各取一类时同时用 (2)，两处皆从 \(b\) 分离、剩 \((b,a)=1\)。对固定 \(a\) 已把 \(p,p',v,v'\mid a\) 的相应门分到各自源；\(\Phi\) 不看素或内部 \(j\)。

\(r=0\) 时 \(\sum_{x(p)^*}e_p(-\epsilon Akj\overline{a v x})=-1\)，第一臂正是无本地 \(p\) 的
\[
 -p^{-1}\sum_{v,j}\alpha_{pvj}e_a(-\epsilon Akj\overline{p v b}).        \tag{3}
\]
这是整个本地零类，非只 \(h=0\)。给 \(by=-\epsilon Ak(a)\)，\(e_a(y j/s)=e_s(-yj/a)e(yj/(as))\)。故在 \(a\nmid Ak\) 行所有相关 \(y+ai\ne0\)，整 \(j\) Poisson 读 \(s\mid y+ai\)，每个 \(i\) 软多真 \(p,v\)，真窗 \(S/J_1\)。填 \(p\mid j\) 后仅读 \(v\)，\(J_1/p\) 恰赔至多 \(O(P)\) 个 \(p\)；填 \(v\mid j\) 时对调，\(pv\mid j\) 空。远环快降可吸真实非零整数除数。外 \(1/p\) 始终在，所以此行 \(\sum_p|(3)|\lesssim S/P\)，含可能依 \(p,a,k\) 的有界选择。若 \(a\mid Ak\)，仅软多 \(a\)，允许粗 \(S J/P\)。另一原臂总绝对 \(\lesssim SU\)；即使两端都取零类，另一 (3) 亦有平凡 \(\sum_{p'}|(3)'|\lesssim SJ/P\le SU\)。因此 \(p\mid h\) 或 \(p'\mid h\) 的完整并及交，在上述原 \(h=0\) 校准后，成本
\[
             \lesssim(G/F) (G/P)\,U(1+J/B).                              \tag{4}
\]
未要求 \((a,Ak)=1\)，也未把 \(p\mid h\) 的去号逐频上界当作该恒等。

## 2. 一端全部非零类的真实矩阵，另一端完整原钟

对固定 \(a,k,p,Y',z\) 可给一个真矩阵 \(M_p[p',u]\)，行是该色真实的 \(p'\asymp P\)，列是 \(u\in\mathbb F_p^\times\)。在 EP(3) 的该有号对上对每非零类 \(h(p)\) 乘真实系数 \(M_p[p',\,h\overline{a p'}(p)]\)；\(h=0(p)\) 不入。允许各这样的父行后选矩阵，但不能看恢复出的 \(b\)、本地 \(x\) 或两端的内部 \(v,j\)。若 \(\|M_p\|_{\ell^2\to\ell^2}\le K_1\)（计数范），实际第一臂于每个 \(b,p'\) 是 (2) 在 \(u\ne0\) 的该行线性组合。乘 \(e_p(-u b)\) 是同一对角酉算子，故先全合真实 \(p'\) 再取二范，平方只费 \(K_1^2\)。特别每个 \(p\) 选自己任意 \(Y\) 个非零余类不依 \(p'\)，则 \(M_p[p',u]={\bf1}_{a p' u\in\mathcal T_p(p)}\)：每行 \(\le Y\)，每列 \(\lesssim Y\)，因真 \(p'\) 在长度 \(O(p)\) 的区间，每个有限非零类有界重，故 \(K_1\lesssim Y\)。一般带号密矩阵只要真算子范够小亦许，不是任意满图。

实际共同积分对 \(a/B,b/T\) 的紧支径包 \(B_*(Y',z)\) 有软一范，见 EP §2：\(P=\pm z+xY'(1+z^2)\), \(x\asymp1\)；大 \(|z|\) 时 \(P\asymp z^2\)，原核沿测地线的 \(|P|^{-1/2}\) 包给 \(O(1/|z|)\)，真有限支的对数软；小 \(|z|\) 原核及紧高度有界。故在每个 \(Y',z\) 的 Cauchy 后可在两正方用同一包。对固定 \(a,p\)，(1) 的 \(p\)-Parseval 与 \(b\asymp T,\ b\perp a,\ T\gtrsim a\) 的实际模 \(a\) 反数枚举（每类 \(O(T/a)\)）给
\[
 \sum_{\substack{|b|\asymp T\\(b,a)=1}}\sum_{u(p)}
       |\widehat C_p(u;b)|^2\ \lesssim\
     T\,{\cal E}(p,a),\qquad
  {\cal E}(p,a)=\#\{(v,j),(\tilde v,\tilde j):
      p\mid j\tilde v-\tilde jv,\; a\mid Ak(j\tilde v-\tilde jv)\}.
                                                                            \tag{5}
\]
证明是先用 (1) 的 \(p^{-1}\sum_x|C_p|^2\)，把单位 \(x^{-1}\) 扩满非负 \(p\) 页，再对每一有限频中的 \(\bar b(a)\) 完成；须保原 \(a\perp p v\tilde v,\ p\nmid Ak\)，无需 \(Ak\) 在 \(a\) 单位。权只在该两正交之后按真实自碰取模。字面不等时非零差读 \(p\)，其 \(Ak\) 倍再读 \(a\)，均除数软重。字面等时两 \(j/v\) 已约，确同 \(j,v\)。故 \(\sum_{a\asymp B,p}{\cal E}(p,a)\lesssim (RJ_1)^2+B S J_1\)，同 EP(5)，现在是真 \(b\) 而非假全 \(a p\) 周期的费用。

另一端在 (2) 的完整原 \(b\) 钟有 \(\sum_{p'}|\widetilde C'_{p'}(b)|^2\lesssim S(J+R)U^2\)：一份 FS 真总一范 \(SU\)，一份指定 \(p'\) 的一范 \((J+R)U\)。它不依再对 \(p\) 选了什么类。以矩阵 (5) 的平方和和此端在实际 \(a,p,b\) 的 \(O(BPT)\) 张票同时作 Cauchy，恢复 \(\mathcal N,G\) 与 \(BT\asymp B_0\)，得
\[
 {\cal V}(M,\mathrm{full})\ \lesssim\
  (G/F)\frac{G\,K_1 U}{S^2}
    \sqrt{P\,S(J+R)\{(RJ)^2/B+SJ\}} .                                  \tag{6}
\]
这是一个普通单端真有号进程的票，另臂**完全未截**，不声称每频绝对。若要与已扣的 \(p'\mid h\) 同用，(2) 第二端改为 (3)'。由 \(\sum_{p'}|(3)'|^2\lesssim P(RJ/P)^2\le S(J+R)U^2\)，同一 (6) 直接重付交，不从未知子图用单调。换短素角色时所有解释对称。

## 3. 双端联选与范围

可在第二端另给 \(M'_{p'}[p,u']\)，\(u'=h\overline{a p}(p')\ne0\)，计数范 \(\le K_2\)。两个系数在原同一个完整 \(h\) 相乘，每个 \(p,p'\) 确是完整模 \(pp'\) 的双进程，余 \((b,a)=1\)；不是事后在两个不同的开方上各截一道。现在两端都可用 (5)，实际平方和先对相反的真素行合，恢复
\[
 {\cal V}(M,M')\ \lesssim\
       (G/F)\frac{G K_1K_2}{S^2}
       \sqrt{\{(RJ_1)^2/B+S J_1\}\{(RJ_2)^2/B+S J_2\}} .              \tag{7}
\]
这含两边各取许多非零类、共同收缩表；若要取两单端菜单的并，先按原 \(h\) 累加再减这同一真实交，(6),(7) 独立给价。

在满 \(G=F,J=H\)、两种尺寸对调 \(P,R\) 及实际十六 PQR 角，\(B\ge A^{.3300}\)：原 \(p\mid a\) 整物理支至多 \(-.107685\)，(4) 两项至多 \(-.114419,-.2742\)，两真 DC 的本端成本 \(\le-.273\)、反端 \(\le-.38635\)。取 \(K_1=1\) 时 (6) 的自同项最坏 \(-.028028\)，另一项更小；(7) 的自同最坏 \(-.115862\)。故可统一取 \(K_1\le A^{.0260}\) 且另一端完整，或 \(K_1K_2\le A^{.1140}\) 的完整两端比较，各有至少 \(-.0018\) 的归一平方幂余；前述原真 \(h\ne0\) 且不与 \(\Pi\) 互素的全部行也已付。平衡 \(B\asymp T\) 的带宽 \(K_0\asymp P^2\)，一端取 \(A^{.0260}\) 个共同类可横贯约 \(P A^{.0260}\) 个**不同真实整数位**，并不把这个长度直接乘进剩余原号。普通双单位、双端在 \(h(p_i)\) 上的整常行对应含巨大相干方向，不能把它列入 (6) 或 (7) 已付。
