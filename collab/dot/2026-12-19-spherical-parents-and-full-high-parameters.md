# Weight-zero spherical parents and complete high-parameter spectral estimates

These are new positive comparisons reconstructed from the original prime input at Codex baseline `5cde371d`, not spectral restrictions on the previous rectangular comparison. In PQ the weight-zero spherical identity removes all holomorphic, reflection-odd Maaß, and negative full-Fricke Maaß contributions on the full stated output. There are three distinct estimates for high regular parameters: the heat comparison reaches 3, a positive Abel comparison with genuine horizontal periodization reaches .640, and treating the shared-left terms in their own genuine levels allows a longer Abel window down to .293. In the last comparison the remaining genuine four-distinct even positive-Fricke spectrum has λ<.335849, including possible exceptional forms.

The PQR spherical comparison has no holomorphic contribution, and the two true reflected centers remove all odd Maaß forms. Two individual real single-clock sums are equivalent via a literal integer change of variables; the reciprocal model with each modulus `sU′` allows removal of the full single-primary character parts and large fixed menus of the double-nonprimary part. The unrestricted signed remainder in the physical model is not proved small. A separate positive Abel comparison combines the original short reciprocal denominators before the spectral sieve, pays all regular |τ|≥.5020, and leaves genuine reflection-even low real or exceptional spectrum (without an assertion about the full-Fricke sign). In the First Box the whole phase-bearing fourth trace of the native slope table is also bounded with a negative power, including different outer pages. This is not the original first trace or the all-ones signed sum.

Sibling coordination: the reviewed counterpart HEAD [`7cd35cba`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/7cd35cba0c7c807f4022049e25c00a8a69e2e0a8) is unchanged. The previous rectangular comparison is in [`6c1f9da8`](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/6c1f9da85d983325df6a58e0c1de64f07e2bf435/collab/dot/2026-12-19-fricke-cancellation-and-native-correspondences.md). None of the withdrawn full-right or #531 T56° claims is used. No frozen proof or Lean closure is claimed.

---

## ellrawleftsphericalparent

# 真四左素的球面正父：所有全纯、奇反射及负全 Fricke 消失，余一份偶正 Maaß 的真轴周期

从 [#517 §2 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 未对两个外真素独立取模的同一真实量开始。对每个固定充分大偶数 \(A\)，沿 ellrawbeforemoduli §1 的 PQ 盒：不同真素 \(u,d\asymp N,\ u-d=g\ell>0,\ g\asymp G\le F,\ \ell\asymp P=N/F,\ (A,ud)=1\)，真非零 \(0<|j|\asymp J\le H\)。初始不同右素 \(r,s\asymp S\)，\(2HF<\min(u,d)\)，\(AHF/(N^2S^2)\lesssim A^{o(1)}\)。每份本来存在的左孔、真权均可保留。本文的 \(\lesssim\) 容 \(A^{o(1)}\)，不许用其吞固定幂。以下是对同一 #517(3) 足够的**另一**正父，不是以前任意独立 \(R,s\) 截帽下的投影恒等式。

**结论。** 新正父的共享左素、连续谱、几何直流均可付。其四异部分是**普通权零**不完全 Poincaré 级数在真部分 Atkin–Lehner 尖点、虚轴上的值之平均。没有任何全纯尖点谱；每个 Fourier 频也没有全纯谱。在整频合并的实物理父中，每个反射奇的 Maaß 形式、每个全 Fricke 为负的 Maaß 形式均逐形式严格消失；不限最高起源或实谱参数。剩余是反射偶且全 Fricke 正的 Maaß 形式的实际有号和。本稿不将它、原强敌对行的 #517(4)、旧矩形试验或整个冻结目标称为过线。

## 1. 在未变几何之前还原原测试

写 \(z=(u,d,g,\ell,j),\ e=jg,\ x_z=e/(ud),\ c_z=\log(u/d)\)。取固定非负偶的 \(h\in C_c^\infty(\mathbb R)\)，\(\int h=1\)，令 \(h_z(\sigma)=h(\log\sigma-c_z)\)；所有可能的支撑在固定 \(\sigma\asymp1\) 内。取非负 \(b\in C_c^\infty((0,\infty))\)，在所有原 \(r,s,\sigma\) 上的 \((\sigma r^2+s^2/\sigma)/S^2\) 值域为1。定义 \(e(x)=e^{2\pi i x}\)，
\[
 M_z(\sigma;R,s)=h_z(\sigma)b\!\left(\frac{\sigma R^2+s^2/\sigma}{S^2}\right)
 e\!\left(-\frac{A x_z\, s}{R(s^2+\sigma^2R^2)}\right).                 \tag{1}
\]
原每一记录插入 \(\int h_z(\sigma)d\sigma/\sigma=1\)。在**原素盒**将 (1) 的实指数以其逆相补回；不除 \(h_z\)。这个逆相乘 #517 的原平滑测试（包括 \(Aj/(u\ell rs)\) 和原 Fourier 帽），在 \((r/S,s/S,\log\sigma)\) 的真实紧窗内具可和 Fourier 模式的共同上包，因为 \(A|x_z|/S^2\lesssim1\)（软量意义）。可在盒外先乘紧平台；分部取任意固定阶，故可用逐项三角/Minkowski，损软。每一模式留下的 \(a_z\) 可为任意有界复数、不依 \(\sigma,r,s\)；三实变量的公共模一因子均在外 Cauchy。原 \(r,s\) 的两真系数保持至该次正平方。

在原线性量先随机将 \(N\) 素染两色，取 \(u\) 第一色、\(d\) 第二色，命中密度 \(1/4\)。每固定着色只对 \(\sigma\) 的固定紧区间与这两个外真素用一次 Cauchy，外权平方质量 \(\lesssim S^2\)（\(d\sigma/\sigma\) 质量有界）。此后才把完整正平方的两外变量放到 \(R>0,\ s\in\mathbb Z\)；原 \(r\ne s\) 由单位门保。于是 \(1/(N^2S^2)\) 原一次量的平方由
\[
 {\cal V}=\frac1{N^4S^2}\int_0^\infty\sum_{R\ge1,\ s\in\mathbb Z}
 \left|\sum_{z:\,(d,R)=1,\ (s,uR)=1} a_z M_z(\sigma;R,s)
 e_{uR}\!\left(\frac{Ae}{ds}\right)\right|^2\frac{d\sigma}{\sigma}          \tag{2}
\]
控制。\(e_q(x/y)=e(x\bar y/q)\) 仅在该分母可逆时使用。由 \((s,uR)=1\) 无 \(s=0\)；在新增整数点不强求 \(A\perp Rs,\ R\perp u\) 或 \(s\perp d\)。这里没有在一个截出的有号谱图上使用扩大正表。尤其不需要原复 \(a_z\) 为实，也不要求先将 \(m\) 与 \(-m\) 两臂配对。

## 2. 真球面与真实尖点的逐项对应

在同一颜色的平方里固定四个互异素的有序两臂。令 \(Q=uu',\ D=dd',\ L=QD,\ E=e u'd'-e'ud,\ m=AE\)。由每个左素下恰一项非零，\(m\ne0,\ (m,L)=1\)。令 \(q=QR\)；纵使 \(u\mid R\) 或 \(u'\mid R\)，两原有限相的积仍是 \(e_q(m/(Ds))\)，单位门仅 \((R,D)=(s,q)=1\)。两实相积是 \(e(-ms/[L R(s^2+\sigma^2R^2)])\)。

取 [Kıral–Young, Prop. 2.6, (2.11)–(2.14)](https://arxiv.org/pdf/1710.00914#page=5) 的部分 Atkin–Lehner \(W_D\)，代表真尖点 \(1/Q\)。除 \(\pm I\) 后，\(\Gamma_\infty\backslash\Gamma_0(L)W_D\) 的所有元素有下式代表
\[
 \gamma=\begin{pmatrix}\sqrt D\,\alpha&\beta/\sqrt D\\
              \sqrt D\,q&\sqrt D\,s\end{pmatrix},
 \quad q=QR,\ R\ge1,\quad D\alpha s-\beta q=1.                           \tag{3}
\]
具体，\(W_D=D^{-1/2}\left(\begin{smallmatrix} D&y\\L&Dw\end{smallmatrix}\right)\)，\(Dw-Qy=1\)。以 \(\left(\begin{smallmatrix}a&b_0\\ Lc&d_0\end{smallmatrix}\right)\) 左乘，下行参数为 \(R=Dc+d_0,\ s=wR-c\)。反向 \(c=wR-s,\ d_0=Ds-QyR\)，故真原始下行等价于 (3) 的单位条件；也可直接右乘 \(W_D^{-1}\) 还原该整数矩阵。\(R=0\) 不可能（\(D>1\)）。给定 \(R,s\) 上行由 \(\alpha=\overline{Ds}\pmod q\) 唯一至左整平移；\(s\) 仍遍**所有整数**而非一份剩余系。对 \(\zeta=\xi+i\sigma/Q\)，
\[
 \gamma\zeta=\alpha/q-\frac1{Dq(q\zeta+s)},\qquad
 \Im\gamma\zeta=\frac{\sigma/Q}{D[(s+q\xi)^2+\sigma^2R^2]} .
\]
置
\[
 P_{m,L}(w)=\sum_{\gamma_0\in\Gamma_\infty\backslash\Gamma_0(L)}
 b^2\!\left(\frac1{L S^2\Im(\gamma_0 w)}\right)e(m\Re(\gamma_0 w)).
\]
在 \(\xi=0\) 有 \(1/(L S^2\Im(\gamma\zeta))=(\sigma R^2+s^2/\sigma)/S^2\)，实部乘 \(m\) 精确给上列有限相与纠相。因此 (2) 每一四异对的未归一内核（不含 \(a_z\bar a_{z'}\)）**等于**
\[
       \int h_z(\sigma)h_{z'}(\sigma)
            P_{m,L}(W_D(i\sigma/Q))\,\frac{d\sigma}{\sigma}.              \tag{4}
\]
对固定尺度，seed 在平移商带中光滑紧支（实部模 1、虚部紧在正实中），故 Poincaré 和局部有限，所得函数光滑且在模曲面上紧支。可用通常权零 \(L^2\) 谱分解后在 (4) 点评：对试验反复用 \(1+\Delta\)，谱截和在固定水平的高阶 Sobolev 范收敛；在该固定紧路径局部 Sobolev 嵌入给一致收敛。这里不从逐层截断取任何依等级一致的估计，只用恒等式。常函数投影因 \(m\ne0\) 整实周期积分而真零。

## 3. 全纯和两种对称的精确含义

(4) 是 \(K\)-不变函数，只在权零中分解，所以所有全纯离散系列（包括权2）不存在。这点甚至能固定输出 \(k\)：将 \(P_{m,L}(W_D(\xi+i\sigma/Q))\) 在 \(\xi\bmod1\) 取第 \(k\) 个 Fourier 系数，逐 \(R\) 按 \(s\bmod q\) 合，真实得到
\[
 \frac{S(m\bar D,k;q)}q
 \int_{\mathbb R} b^2\!\left(\frac{\sigma R^2+w^2/\sigma}{S^2}\right)
 e\!\left(-\frac{m w}{L R(w^2+\sigma^2 R^2)}-\frac{k w}{QR}\right)dw.    \tag{5}
\]
在求 \(R\) 后这仍是球面谱系数。原归一没有另一个 \(S\) 前因，(5) 用未缩放 \(dw\)。可由同号 \(mk>0\) 的经典 Petersson 核直接交叉检查：在其 \(dR/R\,dw\) 积分取 \(R=\rho\sin\theta/\sqrt\sigma,\ w=\rho\sqrt\sigma\cos\theta,\ v=\cot\theta\)。置 \(a=|m|/(L\rho^2),b_1=|k|\sigma/Q\)，则角积分常倍为
\[
 \int_\mathbb R e(\mp(a+b_1)v)
 \frac{J_{\kappa-1}(4\pi\sqrt{ab_1}\sqrt{1+v^2})}{\sqrt{1+v^2}}\,dv=0 .
\]
\(\kappa-1\) 为正奇数，Bessel 幂级数使被变换函数在整个复平面全纯；其指数型不超 \(4\pi\sqrt{ab_1}\)，可用整数阶圆积分及
\(\left|\Im\sqrt{1+z^2}\right|\le|\Im z|\)，在两可去点用级数。实轴 \(O_{a,b_1,\kappa}((1+|v|)^{-3/2})\)，Paley–Wiener 给连续 Fourier 支在 \([-2\sqrt{ab_1},2\sqrt{ab_1}]\)，端点亦零，而 \(a+b_1\ge 2\sqrt{ab_1}\)。这里只核未另截 \(R\) 的天然插值，(4) 的严格谱结论并不依赖抽出一个有振荡的极限。

取平方自由主特征层上同时对角化反射 \(\iota:z\mapsto-\bar z\)、\(W_D,W_L\) 的实/复权零 cusp 基。两 Atkin–Lehner 在商中交换且对合，\(\iota W_D\iota\) 仍同一部分 Atkin 类（翻非对角两项的号不改相应整矩阵陪集），各保谱。对任一形式 \(f\)，展开的入系数 \(\langle P_{m,L},f\rangle\) 不依 \(\sigma\)，其出端 \(f(W_D(i\sigma/Q))=w_D(f)f(i\sigma/Q)\)。奇反射在每个虚轴点为零。同时 \(W_L(i\sigma/Q)=iQ/(L\sigma)=i\sigma'/Q\)，取 \(\sigma'=Q/(D\sigma)\)，有 \(c_z+c_{z'}=\log(Q/D)\)，故 \(h_z(\sigma')h_{z'}(\sigma')=h_z(\sigma)h_{z'}(\sigma)\)，\(d\sigma/\sigma\) 不变。负全 Fricke 的积分逐 \(f\) 真零，即使反射偶、即使 \(m<0\)、即使存在例外本征值。这两项是**完整** (4) 的两种精确零，不是只留半个 \(k\) 的结论；更非断言 \(W_D=-1\) 消失。其余的真有号因子为
\[
  w_D(f)\,\bar\rho_f(m)
 \int_0^\infty b^2(1/(LS^2 y))\sqrt y\,
             \overline{K_{it_f}(2\pi|m|y)}\,\frac{dy}{y^2}
 \ \int h_z h_{z'}\,f(i\sigma/Q)\,\frac{d\sigma}{\sigma},
 \qquad \epsilon_f=w_L(f)=+1,                                           \tag{6}
\]
这里用 Fourier 系数约定 \(f(x+iy)=\sum_{n\ne0}\rho_f(n)\sqrt y K_{it_f}(2\pi|n|y)e(nx)\)。外加的仍是 (2) 的 \(a_z\bar a_{z'}\) 和同一真 \(L,m\) 的标签和；一般未获负幂。

## 4. 真共享左素，不假新增 R 仍近 S

\(\sigma\asymp1\) 且 \(\sigma R^2+s^2/\sigma\asymp S^2\)，故 \(R\lesssim S,\ |s|\lesssim S\)，但其中之一可极小。固定共同 \(u\)，分 \(R\asymp B,\ 1\lesssim B\lesssim S\)，\(a=(A,R),\ q_0=uR/a\)，\((A/a,q_0)=1\)。若 \(B/S\le A^{-.1000}\)，或 \(a>A^{.1000} B/S\)，对应的实际 \(R\) 总数至多 \(\lesssim S A^{-.1000}\)：第一支直接计；第二支逐 \(a\mid A,\ a\lesssim B\) 用 \(O(B/a)\)，非空才计。每个 \(u,R,s\) 有 \(\lesssim NJ\) 个原标签，故此整正子量归一 \(\lesssim J^2/(N A^{.1000})\)。余下 \(q_0\gg NJG\)，来自 \(h+f+.1000-\sigma_S\le-.015862\)（\(\sigma_S=\log_A S\)），并 \(q_0\gg B\)。固定 \(u,R,\sigma\)，将 \(|s|\lesssim S\) 的真实区间分成 \(O(1+S/B)\) 个长 \(O(B)\) 的块。在每块上先除去实相在块中任一固定支撑点的常量，再就 \(s/B\)（平移坐标）展开公共 Fourier 波；归一导数每阶软有界。的确分母在支撑上 \(\asymp S^2\)，一阶变差 \(\ll(AJF/N^2) B/(RS^2)\lesssim1\)，更高阶无额外幂；若 \(B=o(S)\) 只需在 \(|s|\asymp S\) 的块，必要时用邻域紧平台，不在原点附近除小分母。径帽同样光滑。系数可依本块及 \(u,R,z,\sigma\)，公共 \(s\) 模态的模长为一。在这一完整正平方才用 Minkowski，将 \(s\mapsto\bar s(q_0)\) 经每块 \(O(1)\) 重扩到全有限表。两非零真实 \(e/d,\tilde e/\tilde d\) 在 \(q_0\) 同余迫整相等（交叉短于 \(q_0\)），\(d,\tilde d>|e|,|\tilde e|\) 皆真素，故 \(d=\tilde d,e=\tilde e\)。\(g\mid u-d\ne0\) 只有软多。于是每块 Parseval 价 \(\lesssim q_0 NJ\)。合 \(u,R\) 及各块，归一 \(\lesssim (B/S)J/N\)。

固定共同 \(d\) 先在其**正块**作精确互反：\(e_{uR}(Ae/(ds))=e_{d s}(-Ae/(uR))e(A x_z/(Rs))\) （\(s<0\) 用有号模，或把符号移入分子）。与 (1) 合后剩 \(e(Ax_z\sigma^2 R/[s(s^2+\sigma^2R^2)])\)，交换 \(B\asymp |s|\)、短块变量 \(R\)，上证完全同用；\(s\ne0\)，\(u\) 仍真素，所有满足的原分母仍在真单位。双共交集直接 \(\lesssim J^2/N^2\)。全共享以一次容斥，界
\[
 \lesssim J/N+J^2/(NA^{.1000})+J^2/N^2\ll A^{-.0349}.
\]
这一步不从另一个矩形父借已截的有号估计。

## 5. 连续谱与 k=0 在同一模型中的尺度

单看几何 (5) 的 \(k=0\)，实积分 \(\ll S\)，Ramanujan \(c_{QR}(m)\) 在 \((R,Q)>1\) 真零，而余下 \(|c_{QR}(m)|\le (m,R)\)。\(\sum_{R\lesssim S}(m,R)/R\lesssim1\) 来自 \(m\ne0\) 的除数和（含软量）。乘 \(Q^{-1}\) 和 \(\lesssim N^4J^2\) 份真原标签、并除 \(N^4S^2\)，得到 \(J^2/(N^2 S)\)。真整 \(k\) 已在 (4) 内，不把这笔当额外相消的借项。

对平方自由层 \(1/v,\ v\mid L\) 的 Eisenstein 系数沿 ellrawbeforemoduli §4 和 [Kıral–Young (3.4)](https://arxiv.org/pdf/1710.00914#page=8)：剥掉 \(2\pi^{1/2+it}|n|^{it}/\Gamma(1/2+it)\) 后的模 \(\lesssim (n,v)/\sqrt{Lv}\)（增加 \(\tau(n)^{O(1)}\) 与 \(t\) 对数）；\(W_D\) 送该标签到 \(v^*=vD/(v,D)^2,\ vv^*=D(v,Q)^2\)。这也可按各素的 Ramanujan：\(p\mid v,p\nmid n\) 的局部只有 \(-p^{-1-2it}\)，其余 \(\ll1+\operatorname{ord}_p(n)\)。将入端真 \(m\) 的 Bessel 积分 unfolded，因 \((m,L)=1,\ |m|/(LS^2)\lesssim A^{o(1)}\)，其绝对值
\(\lesssim_B S(1+|t|)^{-B}/\sqrt v\)，包括 Gamma。具体 \(\int b^2\sqrt y\,dy/y^2\ll S\sqrt L\)；用 \(K_{it}(x)=\tfrac12\int_{\mathbb R}e^{-x\cosh u+itu}\,du\) 平移 \(i\,\mathrm{sgn}(t)(\pi/2-(1+|t|)^{-1})\)，故 \(e^{\pi|t|/2}|K_{it}(x)|\ll K_0(c x/(1+|t|))\)。在入帽中 \(x\gg A^{-O(1)}\)，小端只损对数；应用 Bessel 的对数变量微分方程反复移到光滑帽上，\(t\) 足够大时得任意快衰减（每固定阶的 \(1+|m|/(LS^2)\) 次幂仅软费）。

出端 \(y=\sigma/Q\) 的非零频每 \(k\) 有 \(Q^{-1/2}(k,v^*)/\sqrt{Lv^*}\) 乘上述 \(K_0\) 上包与软对数。在 \(|k|\lesssim Q(1+|t|)\) 用 \(\sum_{1\le k\le X}(k,v^*)\le X\tau(v^*)\)，以 dyad 合同一个指数衰减尾。故全非零出端 \(\lesssim \sqrt Q(1+|t|)^{O(1)}/\sqrt{Lv^*}\)，乘入端、积分 \(t\) 后每对 \(\lesssim S/D\)。真实出端常项为 \(\delta y^{1/2+it}\) 与散射系数乘 \(y^{1/2-it}\)，后者临界线上单位散射矩阵的每项模长 \(\le1\)，故 \(\ll Q^{-1/2}\)；每对 \(\lesssim S/\sqrt Q\)。相加所有至多16个 \(v\)、全部真标签并归一，得到
\[
 |{\cal V}_{\rm cont,\ k\ne0}|\lesssim {J^2\over N^2 S},\qquad
 |{\cal V}_{\rm cont,\ k=0}|\lesssim {J^2\over N S}.                    \tag{7}
\]
后一档最坏指数不超过 \(-.2685\)。常离散谱已因 \(m\ne0\) 真零。(7) 不以几何零频重复扣费。

所以原正上包 (2) 在平方尺度仅需 (6) 的实际偶正 Maaß 合（含可能的互补谱），有共享、连续的上述幂误。可先限任一真正的有序四异记录集保有 (4) 的谱消失；不能把这样的任一子图自动当正上包。前稿对矩形帽得出的若干 proper 幂界不直接搬至这个球面径帽。尤其没有给出 \(W_L=+1,\epsilon=+1\) 的一般稠密项净估。

---

## ellrawleftsphericalheat

# 真球面父的长时热核：指定 A 的完整通常谱中，所有 |t_f|≥3 都有净幂省

母为 ellrawleftsphericalparent (1)–(7) 的 [真实 #517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 左四素比较。在此另造能罩同一原量的正父：不是声称上一未经热化的谱和在固定谱参已有幂省。仍用每个固定充分大偶数 \(A\)、\(z=(u,d,g,\ell,j)\)、\(x_z=jg/(ud),\ c_z=\log(u/d)\)，原着色、实短帽、\(u,d,r,s\) 的真素与孔均如前；\(C=NS,\ J\le H,\ G\le F,\ AHF/C^2\lesssim1\) 的软意义不变。结论在平方尺度。对新父，所有 hol、奇反射 Maaß 或负全 Fricke 仍消；**所有实 \(|t_f|\ge3\) 的偶正 Maaß 的有号和**在原整个 \(E,k\) 及所有四素层、含任一 old/new 起源，均 \(\lesssim A^{-.0178+o(1)}\)。其证明可对每个真本征形式再给任意有界系数，在同一整合的真实 Hecke 源上作。共享左素及整连续亦有幂省。只余反射偶、全 Fricke 正且 \(0\le\lambda_f<9+\tfrac14\) 的真实轴周期（含可能的互补谱），并未证明这一部分很小。

## 1. 小球内恢复原式，此后才可放全上半平面

取正 Laplacian \(\Delta=-y^2(\partial_x^2+\partial_y^2)\)，\(p_T(i,W)\) 指 \(e^{-T\Delta}\) 在曲率 \(-1\) 双曲面、对 \(d\mu(W)=dx\,dy/y^2\) 的概率热核，\(W=x+iy\)。定
\[
 T=.0450\log A,\qquad d\nu_T(W)=p_T(i,W)d\mu(W)/p_T(i,i).
\]
这**不是**总质量 1 的比较。真实 \(p_T(i,i)\asymp(1+T)^{-3/2}e^{-T/4}\) 对 \(T\ge1\)，且任一固定 \(d(i,W)\le c\) 小球上 \(p_T(i,W)/p_T(i,i)\gg_c1\)。例如用 [Alonso-Orán、Chamizo、Martínez、Mas 的热核显式式](https://pmc.ncbi.nlm.nih.gov/articles/PMC9852120/) 中的 \(e^{-T/4}T^{-3/2}\int_r^\infty v\,e^{-v^2/(4T)}(\cosh v-\cosh r)^{-1/2}dv\)：分母在 \(r=0\) 的积分有界，分子积分仅取 \(c+1\le v\le c+2\) 给下界。精确的所有实矩为
\[
 \int(\Im W)^\alpha\,d\nu_T(W)
   =p_T(i,i)^{-1}e^{\alpha(\alpha-1)T}
   \asymp (1+T)^{3/2}e^{(\alpha-1/2)^2T}.                               \tag{1}
\]
因概率 Brownian 的竖坐标 \(Y=e^{\sqrt2 B_T-T}\)（生成元 \(-\Delta\)，由 \(dY=\sqrt2Y\,dB\) 即知）；插入任意固定次的 \((1+|\log Y|+\log A)\) 只多对数幂。\(W\mapsto-1/W\) 保持起点 \(i\) 及这份热核。

固定如前稿的 \(h_z(\sigma)=h(\log\sigma-c_z)\)。写 \(V=\sigma W=v_x+i v_y,\ \sigma\asymp1\)，\(B_V(R,s)=|RV+s|^2/v_y\)。取实 \(b\in C_c^\infty((0,\infty))\) 在所有原 \(r,s\) 与所选固定小球、\(\sigma\) 真支上的 \(B_V(r,s)/S^2\) 等于1。新臂的实因子为
\[
 h_z(\sigma)b(B_V(R,s)/S^2)\,
 e\!\left(-A x_z\,\Re\frac{1}{R(RV+s)}\right).                         \tag{2}
\]
在原一次真实素盒中先插 \(\int h_z(\sigma)d\sigma/\sigma=1\) 和一个小球内积分为1的共同紧帽。只在这个有界区域将真正的原光滑振幅乘 (2) 中**实相的逆**再对 \(r/S,s/S,\log\sigma,v_x(\sigma W)/\sigma,\log(v_y(\sigma W)/\sigma)\) 作公共实 Fourier 展开；前后等式与前稿同。定同一模式，\(a_z\) 不见待合的 \(W,\sigma,r,s\)。这些逆相的模恒1，正规导数软；没有需要倒数的 \(e^{-A^{o(1)}}\)，也没用虚解析臂靠近边界的值。对外变量只一次 Cauchy，原小球体积固定，右素系数平方 \(\lesssim S^2\)。仅在这次正平方以后，才延拓 \(R\ge1,s\in\mathbb Z\)，并以小球上的密度下界把 \(W\) 延拓到全 \(d\nu_T\)。所得正父 \({\cal V}_{T}\) 即前稿 (2) 将该处 \(M_z\) 换成本稿 (2) 并加 \(\int d\nu_T(W)\)；原 \(1/(N^4S^2)\)、着色与有限相 \(e_{uR}(Ajg/(ds))\) 不变。改变 \(\sigma W\) 的参数不改变外 Cauchy 中的原面积。大 \(W\) 仅见新正母，不再有实 Fourier 补偿。

## 2. 新母共享左素须真正估到所有 W，高热时间有上限

下面不对 \(v_y\) 假定有界。定共同 \(u\)、\(\sigma,W\)，\(R\asymp B,\ a=(A,R),\ q_0=uR/a\)，\(B\lesssim S/\sqrt{v_y}\)；真实有号 \(s\) 位于中心 \(-R v_x\)、长度 \(\lesssim S\sqrt{v_y}\) 的区间，有孔仍保。\((A/a,q_0)=1\)。若 \(B\lesssim S A^{-.1000}\) 或 \(a>A^{.1000}B/S\)，每档这类 \(R\) 至多 \(\lesssim S A^{-.1000}\)（后者逐 \(a\mid A\) 只数真正倍数）。每 \(u,R,s\) 有 \(\lesssim NJ\) 个标签；此档归一至多 \(\lesssim J^2(1/S+\sqrt{v_y})/(NA^{.1000})\)。

其余 \(q_0\gg NJG\)，因为真 PQ 角 \(h+f+.1000-\log_A S\le-.015862\)。在各 \(u,R,V\) 的**同一个** \(s\) 区间上，切成 \(O(1+S/(B\sqrt{v_y})+S\sqrt{v_y}/q_0)\) 块，每块尺度至多 \(\min(B v_y,q_0)\)；若小于1，实际每整数可成一块，所列分块数仍是上界。块中若有贡献，则分母 \(|RV+s|\asymp S\sqrt{v_y}\)。把实相的一处常量吸进本臂表，再在块尺度作统一 Fourier 分离：一阶总变 \(\lesssim (AHF/N^2)\,(Bv_y)/(B S^2 v_y)\lesssim1\)，高阶多出的 \(B v_y/(S\sqrt{v_y})\lesssim1\)，径帽的标准化各导也同。必要时将块再分固定小常数倍，并在本来支撑稍外加紧平台；整数单点直接吸收。允许 \(v_x\) 任大，真正的区间中心不影响单位类次数。仅在此共享 \(u\) 的完整正平方，Minkowski 后每块把 \(s\mapsto\bar s(q_0)\) 放全，因块长 \(\lesssim q_0\) 只有常数重。\(jg/d\) 在该模相同真升字面，\(d\) 是大于 \(|jg|\) 的真素，给定 \(u,d,jg\)，\(g\mid u-d\ne0\) 仅软多。故每块价 \(\lesssim q_0 NJ\)。用 \(q_0\lesssim NB\)，合 \(u,R\) 并归一得到
\[
 \lesssim {J\over N}\left\{(B/S)^2+{B\over S\sqrt{v_y}}\right\}
     +{J\over N^2}{B\sqrt{v_y}\over S}
 \lesssim {J\over N v_y}+{J\over N^2}.                                 \tag{3}
\]
只有 \(O(1+\log A+|\log v_y|)\) 个 \(B\) 档。共同 \(d\) 用精确互反之后的剩余实相
\(e(Ax_z\,\Re[V/(s(RV+s))])\)。在 \(V'=-1/V,R'=-s,s'=R\) 后它是 (2) 同型，\(B_{V'}(R',s')=B_V(R,s)\)；两号分开，不用 \(s=0\)。\(\Im V'=\sigma^{-1}\Im(-1/W)\)，仍用 (1) 的同一矩。双共交集可在任一 \(V\) 仅花 \(J^2/N^2\)：全平方内 \((R,s)=1\) 且 \(B_V(R,s)\lesssim S^2\) 的有序整点只有 \(O(S^2)\)。确为行列式1的实椭圆；若含两实独立点，以二维格的 successive minima 给面积上界，若只一方向至多两个本原点。三种块都在新母各自付。由 (1) 取 \(\alpha=-1,0,1/2\)，完整共享并集
\[
 \lesssim {J\over N}e^{9T/4}+
 {J^2\over N A^{.1000}}\left(1+{e^{T/4}\over S}\right)
 +{J+J^2\over N^2} e^{T/4}\ll A^{-.00390+o(1)}.                       \tag{4}
\]
其中原先 \(h-\log_A N=-.105160\) 是**最大值**，\(.0450\times9/4=.101250\)；次项最坏 \(-.035022\)。没有假设热核下 \(\Im W\) 均匀，亦不按每个 \(W\) 重选原谱/源。

## 3. 真四异的热变换；不热化指定整数 A 或原钟标签

令 \(Q=uu',D=dd',L=QD,m=AE\) 与上一稿相同。此前矩阵 (3) 的实部、虚部等式在一般 \(V=\sigma W\) 同样成立；每个有序记录对的内核精确是 \(\int h_z h_{z'}\int P_{m,L}(W_D(\sigma W/Q))d\nu_T(W)\,d\sigma/\sigma\)。上半面等距不变性和完整商热核的周期化给
\[
 \frac1{p_T(i,i)}\int h_z h_{z'}\,
         (e^{-T\Delta}P_{m,L})(W_D(i\sigma/Q))\frac{d\sigma}{\sigma}.
                                                                         \tag{5}
\]
每个实际层/试验固定，输入光滑紧支，可先用有界紧逼近、上半面热核的概率与商周期化，再用 \(\Delta\) 的谱定理；不用对任意热化前的有号子图做正扩。直接地，给任意 \(W\) 的真本原 \((R,s)\) 由上面椭圆界至多 \(O(S^2)\)，热核总质量有限，有限源下换序无碍。

(5) 的每个原权零谱项乘 \(p_T(i,i)^{-1}e^{-(1/4+t_f^2)T}\)。实 \(t_f\) 的模至多 \(O(T^{3/2})e^{-Tt_f^2}\)；互补 \(t_f=i\vartheta_f\) 则因子是**增大** \(O(T^{3/2})e^{T\vartheta_f^2}\)，本稿不从中获省。恒常残谱仍因 \(m\ne0\) 真零。上一稿的反射与全 Fricke 在实际 \(\sigma\) 平均逐形式保持，完整实连续由上一稿 (7) 的逐 \(t\) 绝对证明只多对数幂。几何 \(k=0\) 若另需：在固定 \(W,\sigma\) 先取中心水平 \(\xi\) 的零频，真实 \(s+q\xi+R\sigma\Re W\) 积分长 \(\lesssim S\sqrt{v_y}\)，Ramanujan \(c_{QR}(m)\) 不变，\(\sum_{R\lesssim S/\sqrt{v_y}}(m,R)/R\lesssim \tau(|m|)(1+\log A+|\log v_y|)\)。由 (1) 的 \(\alpha=1/2\)，独立仍 \(\lesssim J^2/(N^2 S)\)，不与连续谱重减。

## 4. 实高谱的原算术价：不以固定一个 λ_f(A) 的最坏值去算整共轭表

以下在每个真实四异 \(L\) 的同时好 Hecke、部分/全 Atkin–Lehner、反射的权零标准正交基上，保整合 \(m=AE\) 与完整虚轴 Fourier 输出 \(k\ne0\)。只为实谱作估计；取 \(\mathcal T\le |t_f|<\mathcal T+1\), \(\mathcal T\ge3\)，多项式 \(1+\mathcal T\) 成本可保留。前稿 (6) 中，入端 Bessel 积分除出 \(S\sqrt L\)，出端展开除出 \(Q^{-1/2}\)，并将每个 \(K_{it_f}\) 乘 \(e^{\pi|t_f|/2}\)，两者的补偿相当于一次 \(1/\cosh\pi t_f\)。其余归一帽在 \(|E|/Y, |k|/K\) 的 dyad 上可用共同可积实模式分离：入端只见 \(|AE|/(LS^2)\lesssim1\)（软因），对数导数可移到紧径帽；出端 \(2\pi|k|\sigma/Q\)，实际 \(\sigma\asymp1\)，用 \(K\) 的积分轮廓移 \(i\,\mathrm{sgn}(t)(\pi/2-1/(1+|t|))\)，归一各导数在 \(K\lesssim Q(1+\mathcal T)\) 内只损 \((1+\mathcal T)^{O(1)}A^{o(1)}\)，外以任意幂 \((1+K/[Q(1+\mathcal T)])^{-B}\) 收尾。移导所需固定阶数不依 \(T,A\)，所选模式的 \(f\) 依赖只在公共上包/有界谱标量，不许每一 \(f\) 重选全 \(k\) 或 \(E\) 序列。每真标签与 \(\sigma\) 固定时 \(h_z h_{z'}\) 只看四素的比。正负 \(E,k\) 可分，仅估原绝对谱税，前述对称真零仍只按原整个母主张。

给四个素及真 \(E\)，\(e= jg\) 由 \(E=e u'd'-e'ud\) 在模 \(ud\) 唯一短代表，\(e'\) 随之真确定；\(g\mid u-d,\ g'\mid u'-d'\) 都是非零整数约数。因此定这些四素，真实合权 \(\Gamma(E)\) 有 \(\|\Gamma\|_2\lesssim J\)（总 \(O(J^2)\) 软记录，每 \(E\) 软多），不能假同一 \(\Gamma\) 适用于所有数值层。\(Y\lesssim N^2JG<L\)，且 \(A<L\)，二者均有固定幂隙。下述使用 [Pascadi，Lemmas 3.8–3.9，固定指数二矩 (3.28) 的 regular 版及大筛](https://arxiv.org/pdf/2404.04239#page=17)，在级 \(L\) 的 \(\infty\) 尖点 \(\mu=1/L\)。即对 \(|t|\lesssim1+\mathcal T\) 的正归一 Fourier 系数，固定下标平方成本 \(\lesssim(1+\mathcal T)^2+(n,L)^{1/2}\sqrt{n}/L\)，任一长度 \(V_0\) 的表成本 \(\lesssim[(1+\mathcal T)^2+V_0/L]\,\|\text{表}\|_2^2\)，均含软因。所有用到的 \(n\perp L\) 的系数严格有 \(\rho_f(n)=\rho_f(1)\lambda_f(n)\)，即使原 \(f\) 在旧空间；若 \(\rho_f(1)=0\)，入端全零。取正权 \(\omega_f=|\rho_f(1)|^2/\cosh\pi t_f\)。Hecke 的真反演
\[
 \lambda_f(A|E|)=\sum_{\delta\mid(A,E)}\mu(\delta)\lambda_f(A/\delta)
                                            \lambda_f(|E|/\delta)
\]
仅用原 \(A,E\) 在 \(L\) 单位，不假两者互素。对每个 \(\delta\mid A\)，第二因子的谱二范在 \(\omega\) 上至多 \(\lesssim(1+\mathcal T)^C J\)。第一因子取四范：\(\lambda_f(n)^2=\sum_{d\mid n}\lambda_f(n^2/d^2)\) 对 \(n=A/\delta\) 真成立；用固定指数二矩、\(\sqrt{n^2/d^2}/L\le A/L<1\)，故谱四范 \(\lesssim(1+\mathcal T)^C\)。

若 \((k,L)=1\)，输出各共同模式的真 \(k\)-和之第四范
\[
 \left\|\sum_{k\sim K,\,(k,L)=1}\beta_k\lambda_f(|k|)\right\|_{4,\omega}
       \lesssim (1+\mathcal T)^C\sqrt K\,(1+K^2/L)^{1/4},
       \qquad |\beta_k|\le1.                                            \tag{6}
\]
展开真 Hecke 平方，按 \(d\mid(k_1,k_2)\) 聚 \(k_1 k_2/d^2\)。定 \(d\) 的二范至多 \((K/d)A^{o(1)}\)，因每个非零乘积仅 divisor-soft 表示且各输入长度 \(O(K/d)\)；合 \(d\) 调和，再用长度 \(O(K^2)\) 的谱筛，给 (6)。原 \(K\ll Q(1+\mathcal T)\) 而 \(Q^2\asymp L\)，故除真 \(\sqrt Q\) 后成本只 \((1+\mathcal T)^C\)。极远 \(k\) 的多项式长外尾先用上述任意阶真实 Bessel 衰减，除数软量可相应记 \(K^{o(1)}A^{o(1)}\)，费用仍可和。三臂在**同一个**调和谱表的 \(4,2,4\)，给定有向四素的价 \(\lesssim (1+\mathcal T)^C J S\sqrt L\)，已含出端 \(\sqrt{K/Q}\)。

若 \((k,L)>1\)，特别不能对所有旧向量假用 \(\rho_f(k)=\rho_f(1)\lambda_f(k)\)。在整原短 \(K\) 有 \(O(K/N)\) 个这样的真非零整数：逐实际四素数倍数，\(K\ll N\) 则空。此时把入端第一 \(|\lambda_f(A/\delta)|\lesssim A^{7/64+o(1)}\) 点态付（它确是好素 Hecke）。用 \(1/\cosh\pi t_f\) 的全谱两份平方筛于 \(\sum_{E:\delta\mid E}\Gamma(E)\rho_f(|E|/\delta)\) 与 \(\sum_{(k,L)>1}\beta_k\rho_f(|k|)\)，不去 \(k\) 的真实 Fourier 系数或任意旧向量。与 \(Q^{-1/2}\) 合得的额外 \(A^{7/64}/\sqrt N\le A^{-.02826+o(1)}\)。仍满足同一 \((1+\mathcal T)^C J S\sqrt L\) 档价。上述估计可在任一个事先指定的真实 cuspidal 子谱上取绝，热乘子、Atkin 号、反射、Bessel 模式标量均至多相应上包；没有把 \(\sum_k\) 的模长从每个真谱项搬进逐个 \(k\)。

合 \(\lesssim N^4\) 份真有向级，除 \(N^4S^2\)；各正参数中实际 \(\sqrt L\asymp N^2\)。由 (5) 的热谱乘子，所有 \(|t_f|\ge3\) 一致有
\[
 |{\cal V}_{T,\ |t_f|\ge3}^{\rm cusp}|
  \lesssim {N^2 J\over S}\sum_{l=3}^{\infty}
        (1+l)^C(1+T)^{3/2} e^{-T l^2}
  \ll A^{-.0178+o(1)}.                                                  \tag{7}
\]
原 PQ 十六角 \(\max(2\log_A N+\log_A H-\log_A S)=.387192\)，而 \(9T/\log A=.405000\)。仅按实际 \(\mathcal P,E,k\) 的共同有界实帽使用 \(J\)，并不把预先依每个 \(f\) 另择的钟表当作同一原谱量。由 (4),(5),(7) 和本父的全连续真界，剩下确实仅是同一指定 \(A\)、同一共同 \(k\) 输入的偶正低 Maaß 及可能的互补谱，不是另一个模型的高参数已付；亦未证明低谱随数值层的密度为零。

---

## ellrawleftsphericalabel

# 在真实水平线上先周期化：一份固定 A 的正球面母，仅实 |t|<.640 或互补的偶正 Maass 尚余

从 ellrawleftsphericalparent 与 ellrawleftsphericalheat 的同一 [#517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 四左素入口出发。不是在已经逐右行取绝对值的 #517(4)；没有对任何指定大偶数 \(A\) 作平均。设 \(u,d\asymp N\) 为分色真素，\(u-d=g\ell>0,\ g\asymp G\le F,\ 0<|j|\asymp J\le H,\ e=jg,\ x_z=e/(ud)\)。保原真孔和同一有界系数表 \(a_z\)，\(AHF/(N^2S^2)\lesssim1\) 容软量。与前稿不同，这里不以垂直坐标的负一矩给共享 \(u\) 付费。**在共有一枚左素的原正平方之内先积真正的水平坐标，径向测度只损其总质量而非 \(\int y^{-1}d\nu\)**。结合下面的正逆 Abel 窗，可在一份新的完整正母同时付掉所有实 \(|t_f|\ge .640\) 的真四异尖点支；各共享支及整连续亦有幂省。只有反射偶、全 Fricke 正的 \(\lambda_f<.25+.640^2=.6596\) 还可能贡献，包括互补谱；不称这些本征值不存在，不把该结论搬回旧不带窗的有号投影。

## 1. 一个一般径减正测度的水平大圈

取 \(W=X+iY\)。对曲率 \(-1\) 的上半平面令 \(d\nu(W)=k(d(i,W))\,dX\,dY/Y^2\)，暂记 \(k\ge0\) 径减、有界、总质量 \(M\)，且在某固定小球上 \(k\gg1\)。记 \(H_{1/2}=\int \sqrt Y\,d\nu(W)\)。设 \(\sigma\asymp1,\ V=\sigma W,\ v_y=\sigma Y\)，真实新臂同上一稿 (2)：
\[
 h_z(\sigma)b\!\left(\frac{|RV+s|^2}{v_yS^2}\right)
 e\!\left(-A x_z\Re\frac1{R(RV+s)}\right)e_{uR}\!\left(\frac{Ae}{ds}\right).
\]
其中 \(h_z=h(\log\sigma-\log(u/d))\)，\(h\) 偶且紧支，\(b\) 的固定紧平台仅须覆盖原 \(r,s\asymp S\) 与那一固定小球。原补相和真实 Fourier 分离、着色均在初始素盒内，定同一模式后对原两右素及紧球一次 Cauchy 才能扩整 \(R>0,s\in\mathbb Z,W\in\mathbb H\)。新平方 \(\mathscr V_k\) 为前稿正父带 \(d\nu(W)\)，保 \(1/(N^4S^2)\)，没有以 \(M\) 乘原紧球的外 Cauchy。是每个 \(A\) 足够的整正父，不是为每个 \(W\) 改 \(a_z\)。

固定共同 \(u,R,\sigma,Y\)，\(a=(A,R),\ q=uR/a,\ (A/a,q)=1\)。**在各个 \(s\) 的真平方、在合 s 之前**令 \(w=s+R\sigma X\)。于是径帽、全部臂的实相、\(h_z\) 和 \(d\perp R\) 都不见 \(s\)：实相是 \(e(-A x_z w/[R(w^2+R^2 v_y^2)])\)。只余真正的单位逆 \(s^{-1}(q)\) 与外测度。对于每个 \(s_0(q)\)，向原 \(s\perp uR\) 放成整个该类只用非负权；沿 \(X\) 的真实核非负、关于0偶且随 \(|X|\) 递减。把最靠近峰的至多两项单取，余左右分别上包相邻区间积分，得到
\[
 \sum_{s\equiv s_0(q)}
 k\!\left(d\!\left(i,\frac{w-s}{R\sigma}+iY\right)\right)
 \le 2k(|\log Y|)+\frac{R\sigma}{q}\int_{\mathbb R}k(d(i,X+iY))\,dX . \tag{1}
\]
这里 \(dw/(R\sigma)\) 是真 Jacobian，不把每个 \(s\) 各自的 \(w\) 当不同目标。\(w\) 支长 \(\lesssim S\sqrt{v_y}\)，且 \(R\lesssim S/\sqrt{v_y}\)。

若 \(R\lesssim S A^{-.1000}\) 或 \(a>A^{.1000}R/S\)，按 \(R\) 档及 \(a\mid A\) 的真正倍数，非空 \(R\) 总数 \(\lesssim S A^{-.1000}\)；即使 \(R\) 可随 W 很大，第二支精确给 \(R/a<S A^{-.1000}\)，全合 \(a\) 只约数软。此支不走 (1)；对每 \(u,R,s\) 真实 \(O(NJ A^{o(1)})\) 标签、每 \(R,X,Y\) 只有 \(O(1+S\sqrt{v_y})\) 个 \(s\)，费用
\(\lesssim J^2( H_{1/2}+M/S)/(N A^{.1000})\)。
其余真实 \(q\gg NJG\)：\(\log_A(JG)+.1000-\log_A S\le-.015862\)。在每个固定 \(w,R,u,Y,\sigma\) 的完整 \(q\)-页将 \(s_0\) 的单位逆放到全加性圈，Parseval 仅花 \(qNJ\)（含软因）。确因 \(jg/d=j'g'/d'\pmod q\) 能真升字面，大素 \(d,d'>|jg|,|j'g'|\) 后给同 \(d,e\)，且 \(g\mid u-d\ne0\) 只软多。实相的 \(w\)-依赖只改每个记录的模一系数，不须作一个以 \(Y^{-1}\) 为价的短 \(s\) 分块。合 (1)、\(dw/(R\sigma)\)，再用 \(q/R\le u\lesssim N,\ \#R\lesssim S/\sqrt{v_y}\)，在原 \(N^4 S^2\) 归一得到
\[
 \ll {J\over N}\int_0^\infty k(|\log Y|)\,{dY\over Y^2}
                      +{J\over N^2}M .
\]
首积分 \(=2\int_0^\infty\cosh v\,k(v)\,dv\ll k(0)+M\)：小 \(v\) 用 \(k(0)\)，\(v\ge1\) 用 \(\cosh v\ll\sinh v\) 与真正极坐标 \(M=2\pi\int_0^\infty k(v)\sinh v\,dv\)。定共同 \(d\) 先用原互反，再用 \(V'=-1/V,\ (R',s')=(-s,R)\)。径帽不变，余实相变为同型（允许整体反号），\(V'=\sigma^{-1}(-1/W)\) 与原有相同径向正测度；原半轴约束只在该正平方放宽，\(\pm R'\) 分开。交集仍是真本原椭圆面积给 \(J^2 M/N^2\)，含退化时只一对本原方向。于是全共享在本父满足
\[
 \lesssim {J\over N}(k(0)+M)
 +{J^2\over N A^{.1000}}(H_{1/2}+M/S)+{J+J^2\over N^2}M.              \tag{2}
\]
例如前稿热比 \(p_T(i,W)/p_T(i,i)\) 此处只损 \(M\asymp T^{3/2}e^{T/4},\,H_{1/2}\asymp T^{3/2}\)，而不是原先的 \(e^{9T/4}\)。下面另造一个适合**整个实半轴**的母。

## 2. 不需有号空间测度的逆 Abel 窗

以下 \(a_0>0\) 为固定谱阈，\(\mathcal R=\rho\log A\)（与整数模 \(R\) 不同）。定义实偶紧支函数
\[
 g(v)=\big[I_0(a_0\sqrt{\mathcal R^2-v^2})-1\big]1_{\{|v|\le\mathcal R\}},
 \quad
 h(t)=2\left\{\frac{\sinh(\mathcal R\sqrt{a_0^2-t^2})}
                         {\sqrt{a_0^2-t^2}}-\frac{\sin(\mathcal R t)}{t}\right\}.       \tag{3}
\]
可去点取连续值。\(h(t)=\int_\mathbb R e^{itv}g(v)dv\)：在半径 \(\mathcal R\) 的二球面平均 \(e^{a_0 X_1+itX_2}\)，先沿 \(X_2=v\) 的圆积分得 \(I_0\)，球面均匀边际为 \(dv/(2\mathcal R)\)；另一方向先在实向量用旋转得 \(\sinh(\mathcal R\|\xi\|)/(\mathcal R\|\xi\|)\)，再对第二坐标作整函数延拓。减去常1给第二项。这是 Selberg 变换约定里的普通 \(e^{itv}\)，不是 \(e^{2\pi i tv}\)。

按 [Le Masson–Sahlsten 的 Selberg 变换与逆式](https://link.springer.com/article/10.1007/s00208-023-02671-1)，取曲率−1的径核
\[
 b_0(r)=-\frac1{\sqrt2\pi}\int_r^\infty
                       \frac{g'(v)\,dv}{\sqrt{\cosh v-\cosh r}} .
\]
这里减掉的“−1”使 \(g\) 在 \(\mathcal R\) 真连续，无跳边的原子。公式对本分片绝对连续 \(g\) 可从 Abel 互反直接得，或用非负核换序的两次 Abel 积分 \(\int_x^z(s-x)^{-1/2}(z-s)^{-1/2}ds=\pi\)。令 \(w=a_0\sqrt{\mathcal R^2-v^2}\)。在 \(0<v<\mathcal R\)，
\[
 B(v)=-g'(v)/\sinh v=a_0^2(v/\sinh v)\,I_1(w)/w .
\]
\(I_1(w)/w\) 的幂级数在 \(w\ge0\) 非减，故 \(B(v)\ge0\) 非增，越过 \(\mathcal R\) 则降为0。取 \(z=\cosh v-\cosh r\) 可见 \(b_0(r)\) 本身非负径减。任一固定 \(r\le c\)，在 \(v\in[c+1,c+2]\) 用 \(I_1(w)\gg e^w/\sqrt{w}\)（标准实大参数渐近，或 \(I_0\) 的圆积分近0处），得 \(b_0(r)\gg_c e^{a_0\mathcal R}(1+\mathcal R)^{-3/2}\)。上 \(b_0(0)\ll e^{a_0\mathcal R}\)，例如 \(I_1(w)/w\ll e^{a_0\mathcal R}\) 后积分 \(v/\sqrt{\cosh v-1}\)。

再在 \(\mathbb H\) 卷一次固定时间概率热核 \(p_1\)，令
\[
    b_1=b_0*p_1,\qquad k=b_1/b_1(0).
\]
\(b_1(0)\asymp e^{a_0\mathcal R}(1+\mathcal R)^{O(1)}\) 这里意为上下各容固定对数幂。事实上固定范围上 \(b_0(r)\asymp_c e^{a_0\mathcal R}\mathcal R^{-3/2}\)，全局 \(b_0(0)\ll e^{a_0\mathcal R}\mathcal R^{-3/2}\)：在 \(v\le \mathcal R/2\) 用 \(I_1(w)/w\ll e^{a_0\mathcal R}\mathcal R^{-3/2}\)，在 \(v>\mathcal R/2\) 用 \(w\le(\sqrt3/2)a_0\mathcal R\) 与上述同一可积上包。因此 \(b_1(0)\asymp e^{a_0\mathcal R}\mathcal R^{-3/2}\)，且 \(k(r)\gg_c1\) 在固定小球成立（卷积只取一固定小球）。\(k\) 径减：两个非负径减核的卷积径减；在双曲垂直平分线两侧作等距反射，配近、远点，两径函数之差同号即证。\(p_1\) 的径减也见[双曲热核的点态单调性](https://pmc.ncbi.nlm.nih.gov/articles/PMC9852120/)。固定这一步不可省：只 (3) 原实远端的多项式衰减不足以直接合有多项式常数的整谱尾。

对应的球面乘子为 \(\widetilde k(t)=h(t)e^{-1/4-t^2}/b_1(0)\)。常函数的真参数是 \(i/2\)，\(Y^{1/2}\) 的真参数是0；径算子于上半平面或商的 \(\Delta\)-本征函数皆由同一 Selberg 乘子作用。因此
\[
 \begin{split}
 M&=\widetilde k(i/2)\lesssim (1+\mathcal R)^{O(1)}
                 \exp\{(\sqrt{a_0^2+1/4}-a_0)\mathcal R\},\\
 H_{1/2}&=\widetilde k(0)\lesssim(1+\mathcal R)^{O(1)},\\
 \sup_{|t|\ge a_0}e^{t^2}|\widetilde k(t)|
    &\lesssim (1+\mathcal R)^{O(1)}e^{-a_0\mathcal R}.
 \end{split}                                                            \tag{4}
\]
最后的频域是**全部实 \(t\)** 的所列无界尾，包括 \(t=a_0\)。\(0\le |t|<a_0\) 的实乘子至多对数幂；对互补 \(t=i\vartheta\) 不从 (4) 获省。径向恒等式 \(Y^s\) 可先入原紧支 \(b_0\) 再过时间1热矩，无穷体积上不假 \(Y^{1/2}\in L^2\)。

## 3. 指定同一 A 的实际谱与数值

对四异两臂 \(Q=uu',D=dd',L=QD,E=e u'd'-e'ud,m=AE\)，实际有限/实相仍为前稿 (5) 的 \(P_{m,L}(W_D(\sigma W/Q))\)。各有向四标签都只受到一个 \(\widetilde k(t)\)，零种、全纯与反射奇/全 Fricke 负的原完整 \(\sigma,k\) 消失都原样保持。可先以 \(b_0\) 紧支、\(p_1\) 概率作交换，再用商热谱与径卷积。全谱回到原 \(\int h_z h_{z'}d\sigma/\sigma\) 的路径，非逐输出频。有界的 \(\widetilde k(t)\) 守住此前完整连续与两种真常项；若单独计几何 \(k_{\rm out}=0\)，每 \(\sigma,W\) 的真 Ramanujan 实宽 \(S\sqrt Y\)，故价 \(\lesssim [J^2/(N^2 S)]H_{1/2}\)（含 \((1+|\log Y|)\) 的软量：先在支径 \(\mathcal R\) 的 \(b_0\) 上至多 \(O(\log A)\)，再对一次固定热步用 \(d(i,W)\le\mathcal R+d(i,W_1)\) 及 \(Y^{1/2}\) 的固定热矩/对数矩）。

按 ellrawleftsphericalheat §4，在每个真实四异层于 \(|t|\in[l,l+1]\) 的**未乘 (4)** 完整两臂谱扣价 \(\lesssim (1+l)^C J S\sqrt L\)；该证明对任何实 \(l\ge0\) 的 regular 子谱均适用，最初写 \(l\ge3\) 只为旧热阈。尤其 \(.640\le|t|\le 3\) 的同一固定指数二矩/长表大筛可取 \(|t|\le4\)，\(K_{it}\) 不以 \(1/t\) 造成端点损。原输入 \(AE\) 在 \(L\) 单位，固定 \(L\) 的真合表有 \(\|\Gamma(E)\|_2\lesssim J\)。仅在输出 \(k_{\rm out}\perp L\) 用共同调和 \((4,2,4)\) 的 Hecke 乘法；非单位 \(k_{\rm out}\) 依真实旧层 Fourier 系数双谱筛、真倍数 \(O(K/N)\) 后另付 \(A^{7/64}/\sqrt N\)。并不把每个形式可改变的 \(k_{\rm out}\) 表当原共同表。合有向 \(N^4\) 组、除 \(N^4S^2\)、以固定热步的 \(e^{-t^2}\) 收全无界谱，得
\[
 |\mathscr V_{k,\ |t_f|\ge a_0}^{\mathrm{cusp}}|
       \lesssim (N^2J/S)\exp(-a_0\mathcal R).                             \tag{5}
\]
这允许任何已定的有界逐形式谱标量，不能改四素臂的真实合 E 或输出 k 表。仍只在新的原充分母，不把其有号子图自动释成别的旧正父。

令 \(a_0=.640,\ \mathcal R=.606\log A\)。原 PQ 十六角 \(\max(2\log_A N+\log_A H-\log_A S)=.387192,\ \max\log_A(J/N)=-.105160\)。依 (4) 的总质量指数至多 .104327518，故
\[
 \begin{array}{c|c}
 \text{同一正母的真正分量}&\text{最坏原平方指数（可加软损）}\\ \hline
 \text{共享主项 }(J/N)M&-.000832482\\
 \text{坏 }R\text{ 的 }J^2/(N A^{.1})&-.035022\\
 \text{双共 }J^2M/N^2&-.105992482\\
 \text{全部实 } |t_f|\ge .640 &( .387192-.606\cdot .640 )=-.000648 .
 \end{array}                                                            \tag{6}
\]
坏 \(R\) 的 \(M/S\) 只更小。可统一保 \(-.00060\) 平方余量。若较宽余量优先，\(a_0=.650,\ \mathcal R=.600\log A\) 则两关键数为 \(-.0031234,-.002808\)。两套是两份不同的原正父，不将两个局部门槛拼作一份。一般可检验的准则是
\[
 \rho a_0>\log_A(N^2H/S),\qquad
 \rho(\sqrt{a_0^2+1/4}-a_0)<\log_A(N/H),                               \tag{7}
\]
连同 (2) 两个有固定幂宽的副条件。最坏角刚好相切不作净省宣称。全文没有去掉低 \(\lambda\) 的偶正谱，也未证明任何固定大偶数的整个目标。

---

## ellrawleftsphericalshared

# 共享左素也按其真级展开：好出端与入端 Hecke 在同一实际胞卷，指定 A 的四异实谱阈降至 .293

母仍是 [#517 §2(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的原未取逐右行绝对值比较。沿 ellrawleftsphericalparent、ellrawleftsphericalheat 与 ellrawleftsphericalabel，固定一个真实充分大偶数 \(A\)，两真色 \(u,d\asymp N,\ u-d=g\ell>0,\ g\asymp G\le F,\ 0<|j|\asymp J\le H,\ e=jg,\ x=e/(ud)\)，所有真左素均不除 \(A\)，\(2HF<\min(u,d)\)，\(AHF\lesssim N^2S^2\)。保左原孔、真短实帽和任一固定原复 \(a_z\)。前稿的完整正母和原初真实紧球恢复方式不变，**换一份较长正逆 Abel 窗，并在该母的共素支实际换到自己的层，绝不借四异的 \(\rho_f(k)=\rho_f(1)\lambda_f(k)\) 给坏位**。

结论：在这份充分的原正母，所有共享支、完整连续、以及四异的全部实 \(|t_f|\ge .293\) 尖点谱均在原平方尺度有净幂省。四异仍严格没有全纯、反射奇和全 Fricke 负的整频投影。剩余为**反射偶且全 Fricke 正、\(\lambda_f<.335849\)** 的真实四异 Maaß（包含可能的互补谱）。不称该残项的带号值已付，不改旧矩形父/之前较短球面帽的固定谱分量。

## 1. 任一有向记录对的实际层及真实字面零

原充分平方为前稿 (2) 的真实有限相
\(e_{uR}(Ae/(d s))\) 及修相 \(e(-A x\Re(1/[R(R\sigma W+s)]))\)，共同正径帽与 \(h_z(\sigma)=h(\log\sigma-\log(u/d))\)，外整 \(R\ge1,s\in\mathbb Z\)、\((R,d)=(s,uR)=1\)。它仅在原真实右素盒、小球 Cauchy 后放出。对**包括共享**的每一个有序 \((z,z')\)，令
\[
 Q=\operatorname{lcm}(u,u'),\quad D=\operatorname{lcm}(d,d'),\quad
 L=QD,\quad E={L\over ud}e-{L\over u'd'}e',\quad m=AE.                  \tag{1}
\]
两色保证 \((Q,D)=1\)，不要求 \((m,L)=1\)。合相为 \(e_{QR}(m/(Ds))\)，不管 \(R\) 与 \(Q\) 是否有交。真实下行的门 \((R,D)=(s,QR)=1\)。ellrawleftsphericalparent 的 (3) 行列式 \(D\alpha s-bQR=1\) 及球面配对只用这几项，故在任何 (1)、也在 \(E=0\)，同一对的谱核为 \(P_{m,L}\) 经部分 \(W_D\) 于 \(i\sigma/Q\) 的实际点评乘 \(h_z h_{z'}d\sigma/\sigma\) 和前稿径算子 \(\widetilde k\)。同一 \(\sigma\) 下 \(h_z h_{z'}\) 对每组原 \(u,d,u',d'\) 不看 \(j,g,j',g'\)。四异时才继续用前稿的 \(c_z+c_{z'}=\log(Q/D)\) 消负全 Fricke；共享时不假该对称。

若仅 \(u\) 共，则 \(E=e d'-e'd\)；若仅 \(d\) 共，则 \(E=e u'-e'u\)。任一情形 \(E\ne0\)，对那两枚不共素都是单位，因为 \(e,e'\) 均为真非零短数；**允许 E 被共素整除**。出端 \(f(W_D(i\sigma/Q))=w_D f(i\sigma/Q)\)，若 \(Q>D\)，用全 Fricke \(f(i\sigma/Q)=w_L f(i/(D\sigma))\) 先换点评。此仅逐本征形式的精确换位，不需假为正号；在连续谱则相应实际尖点换成 \(W_Q\)。因此定
\[
 q_*=\min(Q,D)\asymp N,\quad D_*=L/q_* ,\qquad
 y_{\rm out}=\sigma_*/q_*,\quad \sigma_*=\sigma\ \text{或}\ 1/\sigma\asymp1. \tag{2}
\]
单共时 \(q_*\) 即该枚共素，\(D_*\asymp N^2\) 的两个真素均不除 \(m\)。双共时 \(E=e-e'\)，只要 \(E\ne0\) 则 \(|E|<\min(u,d)\)，此时在 \(L\) 两处均为单位，\(D_*\asymp N\)。

定同组素，对 \(|E|\asymp Y,\ E\ne0\) 合真权为 \(\Gamma(E)\)。单共时 \(\|\Gamma\|_2\lesssim J,\ Y\lesssim NJG\)：给 \(E\) 在一枚不共素处读 \(e\) 的唯一短代表，进而唯一 \(e'\)；给 \(u,d\) 时每个 \(g\mid u-d\ne0\) 只软重，原总量 \(\lesssim J^2\)。双共而非零时 \(Y\lesssim JG\)，\(\|\Gamma\|_2\lesssim J^{3/2}\)：固定 \(g,g'\) 与 \(j,E\)，\(j'\) 至多一个。**字面零只在双共且 \(e=e'\)**，每组 \(u,d\) 此时仅 \(\lesssim J\) 个标签对，因为给第一 \(j,g\) 与 \(g'\mid u-d\) 后 \(j'\) 唯一。每固定 \(W,\sigma\) 的本原 \((R,s)\) 椭圆面积 \(O(S^2)\)，只一条本原直线时也至多两点。若径核整质量为 \(M\)，则这唯一可能带真常函数的支总归一
\[
                       \lesssim J M/N^2.                                  \tag{3}
\]
不把 \(E=0\) 当作小非零的 Hecke 指数，不将 \(\lesssim J^2\) 的双共总标签全付 \(M\)。

## 2. 好 \(k\) 与非本原 \(E\) 的真正一个卷积二范

以下对单共或非零双共，不估任一另称四异的 \(\Gamma(E)\)。定同一真有向素组、实模式、\(Y\)，记 \(k\) 为在 (2) 二尖点真实 Fourier \(|k|\asymp K,\ k\ne0\)。展开两归一 \(K\)-Bessel 后领因子为 \(S\sqrt L/\sqrt{q_*}\)。符号与反射如实保留，可按真 \(E,k\) 符号分后取上界。对 real \(|t|\le T+1\) 实模分离与 ellrawleftsphericalheat §4 同，固定阶多项式 \(1+T\)，\(K\lesssim q_*(1+T)\) 外的任意幂尾；入端变量是 \(A|E|/(LS^2)\lesssim1\)。在互补 \(t=i\vartheta,\ 0<\vartheta\le7/64\)，源上可提一次
\[
 \left(1+\frac{LS^2}{A Y}\right)^\vartheta
 \left(1+\frac{q_*}{K}\right)^\vartheta.                                 \tag{4}
\]
余下两个原 dyad 的共同光滑包在此紧 \(\vartheta\) 段上一致（软量）。例如 \(K_\vartheta(x)=\int_0^\infty e^{-x\cosh v}\cosh(\vartheta v)dv\)，在 \(x\le1\) 按 \(v\sim\log(2/x)\) 分前后，得到 \((1+|\log x|)(1+x^{-1})^\vartheta\)，相同归一对数导数也由此积分得；无需 \(1/\vartheta\) 在0附近有界。大 \(K/q_*\) 仍有真指数尾。以下的 \(E,k\) 表对各实际 \(f\) 统一，允许共同 Fourier 模式系数为逐 \(f\) 的有界标量。大于固定阈值的极远 \(k\) 先以同一任意阶真实尾吸入；可等价保 \((1+K/q_*)^C\) 在下面各式再由该尾收回。

在 \(\infty\) 同时好 Hecke、反射及 Atkin 的正交基上，\((A,L)=1\) 给任何非零 \(E\) 的反演
\[
 \bar\rho_f(A|E|)=\sum_{\delta\mid(A,E)}\mu(\delta)
                      \lambda_f(A/\delta)\bar\rho_f(|E|/\delta).
\]
这是好位 Hecke 关系的 Möbius 反演，坏输入 \((E,L)>1\) 也可用。若 \((k,L)=1\)，输出 \(\rho_f(|k|)=\rho_f(1)\lambda_f(|k|)\)。两者一起将 \(\lambda_f(A/\delta)\rho_f(1)\) 变成一份真正的 \(\rho_f(A/\delta)\)；**整出端 \(\lambda_f(k)\) 留给入源 \(\rho_f(|E|/\delta)\)**，基的好位 eigenvalue 为实。相应双和由
\[
 \bar\rho_f(n)\lambda_f(k)=\sum_{d\mid(n,k)}\bar\rho_f(nk/d^2),
 \qquad n=|E|/\delta,\quad (k,L)=1
\]
化为一张长 \(\lesssim YK\) 的表。其 \(\ell^2\) 范 \(\lesssim\sqrt K\,\|\Gamma\|_2\)：定 \(d\) 后每个非零聚合积只有除数软重种 \((n/d,k/d)\)，故范数上包 \((K/d)^{1/2}(\sum_{\delta d\mid E}|\Gamma(E)|^2)^{1/2}\)（非空 \(d\lesssim K\)，小端只软常）；Minkowski 合 \(d\)，Cauchy 用 \(\sum1/d\) 与每个 \(E\) 的真实除数。这里允许 \(n\) 在 \(L\) 坏位，未用坏位的乘法性。源最大长度在单共 \(YK\lesssim N^2 JG(1+T)\)，双共 \(YK\lesssim N JG(1+T)\)，各较真层 \(L\asymp N^3,N^2\) 有同一固定幂隙（另含真实 \(T\) 因子）。

现在在同谱的 \(1/\cosh\pi t_f\) 权上只作一次 Cauchy。第一份为固定 Fourier 指数 \(A/\delta\) 的 [Pascadi Lemma G (3.28)](https://arxiv.org/pdf/2404.04239#page=17)，其 \(\sqrt A/L\ll1\) 即使 \(L\asymp N^2\)，所以为软的 \((1+T)^C\)。第二份为刚才原聚合卷的 Lemma H，长度不超 \(L(1+T)\)，故同一谱账 \(\lesssim (1+T)^C\sqrt K\,\|\Gamma\|_2\)。互补谱另准在第二份**平方**中安置 \(X^{2\vartheta_f}\)，\(X=\max(1,c L/(YK))\) 且 \(c>0\) 足小固定。[Pascadi Lemma I (3.29), \(\theta_j=\sqrt{1/4-\lambda_j}\)](https://arxiv.org/pdf/2404.04239#page=18)：在 \(\infty,\infty\) 真可用模至少 \(L\)，取该小常数后任一非零卷下标对的 \(\sqrt{mn}X/c_{\rm mod}\) 不在 (3.29) 的几何支撑，降阶 \(d^2,\delta\) 只会缩短；\(X=1\) 直接 Lemma H。若分若干积 dyad 则合软个，不增其最大长度。另一臂不花这份权。因 \(Y\lesssim LS^2/A\)（由实际 \(AHF\lesssim N^2S^2\)，两种层都同），\(K\lesssim q_* A^{o(1)}\)，所以 (4) 除去 \(X^{\vartheta}\) 后还可保**负**因子
\[
 \lesssim \left(\frac{q_* S^2}{A}\right)^\vartheta A^{o(1)}.            \tag{5}
\]
对 \(K/q_*\) 超出时可留其固定幂给 \(\exp(-cK/q_*)\)，不误将 \(K\gg q_*\) 的 \(1+q_*/K\) 上界为 \(q_*/K\) 而不付费。式 (5) 即使两 Bessel 已各小也合法：此时 \(X\gg A/(q_*S^2)\)，是真同一加权平方的额外储备。PQ 全角 \(\log_A(A/(q_*S^2))\ge .057618\)。

若 \((k,L)>1\)，不在旧向量的坏位强行除 \(\rho_f(1)\)。正整数 \(k\) 的每 dyad 真样点仅 \(O(K/N)\)（若 \(\ll N\) 则空），故实际输出 \(\ell^2\) 范 \(\lesssim\sqrt{K/N}\)。以好位 \(|\lambda_f(A/\delta)|\lesssim A^{7/64+o(1)}\) 点界，再对完整两个真正 Fourier 系数源 \(\rho_f(|E|/\delta),\rho_f(|k|)\) 用 Lemma H。若互补，\(K\gtrsim N\) 故输出不需 (4) 第二个扩大因子；用 Lemma I 的真实无模带 \(X_E=\max(1,cL/Y)\) 支付第一个 \((1+LS^2/(AY))^\vartheta\)，\(\sqrt{\phantom x}\) 后不再领 (5)。这些界都以 \(\sqrt{K/q_*}\) 还 (2) 的出端归一，近端至多常数，远尾如上。坏 \(k\) 相对好 \(k\) 的额外税因此仅 \(A^{7/64}/\sqrt N\)，另把径乘子在互补的真增幅单列。各步任一逐 \(f\) 的有界因子可保，不能让输入改为逐 \(f\) 的 \(\Gamma\)。

## 3. 新共享谱、真实常数及整个低实窗的统一标尺

仍用 ellrawleftsphericalabel (3),(4) 的非负径减、卷定时热核的空间窗，只令
\[
       a_0=.293,\qquad \mathcal R=1.323\log A.
\]
紧球上实际密度 \(\gg1\)，总质量 \(M\lesssim A^{\mu+o(1)}\) 其中
\(\mu=1.323(\sqrt{.293^2+1/4}-.293)=.37907231746\)。
任一互补谱有
\(\left|\widetilde k(i\vartheta)\right|\lesssim
 A^{\chi(\vartheta)+o(1)},\
 \chi(\vartheta)=1.323(\sqrt{.293^2+\vartheta^2}-.293)\)；
真实轴整个乘子软、有固定热步的快尾，且 \(|t|\ge.293\) 均额外 \(A^{-.387639}\)。按前节每组原素的实谱包 \(\lesssim S\sqrt L\,\|\Gamma\|_2\) 后，单共组至多 \(O(N^3)\)，双共 \(O(N^2)\)；除同一 \(N^4 S^2\) 得实谱基本税分别
\[
        B_3=\sqrt N\,J/S,\qquad B_2=J^{3/2}/(NS).                       \tag{6}
\]
互补好 \(k\) 时乘 \(A^{\chi(\vartheta)}(NS^2/A)^\vartheta\)，坏 \(k\) 时可用 \(A^{7/64}N^{-1/2} A^{\chi(\vartheta)}\)。前者对 \(0\le\vartheta\le7/64\) 的指数为凸函数，故只需检查两端；后者取最大端。各真谱参数的可积实帽仍如前，非将每个 \(k\) 任意夺为不同 \(f\) 的外号。

共享的连续也在自己这一组层重算：经 (2) 后部分 Atkin 是 \(W_{D_*}\)，\(vv^*=D_*(v,q_*)^2\)，\((m,D_*)=1\)。入端每个 cusp \(\lesssim S(m,v)/\sqrt v\)（含实谱快尾），非零出端 \(\lesssim\sqrt{q_*}/\sqrt{Lv^*}\)，故乘积 \(\lesssim S/D_*\)，因 \((m,v)\le(v,q_*)\)。出端散射及常幂单独 \(\ll q_*^{-1/2}\)，乘积 \(\lesssim S\) 亦足。单共/双共的非零 \(E\) 标签总数分别 \(\lesssim N^3J^2,N^2J^2\)，因此最坏也仅 \(J^2/(NS)\)；实径乘子有界到软量，不乘 \(M\)。谱常函数本来 \(E\ne0\) 时零。四异的一般 \(k_{\rm out}=0\) 及所有真实连续沿前稿 \(H_{1/2}\) 与实乘子原价，不能再减一次。共享 \(E=0\) 只由 (3) 整体上包。

四异始终是其真正的 \(Q,D\asymp N^2,L\asymp N^4,E\perp L\)，不能用 (6) 的短卷；沿上一稿 (5) 的真实四异 \(4,2,4\) 则用 \(N^2J/S\cdot A^{-.387639}\) 给整个实 \(|t|\ge.293\)。在原 PQ 十六角分别复算（这里仅列指数，加 \(o(1)\)）：
\[
 \begin{array}{c|c}
 \text{该新完整母的分量}&\text{最高平方指数}\\ \hline
 E=0\text{ 的全部真对，式 (3)}&-.00136568\\
 B_3,\ B_2\text{ 实谱}&-.025755,\quad -.353633\\
 B_3\text{ 互补好 }k,\ B_2\text{ 互补好 }k&-.00592914,\quad -.33380714\\
 B_3\text{ 非单位 }k\text{ 含互补最高成本}&-.02790117\\
 \text{四异所有实 } |t|\ge .293& .387192-.387639=-.000447 .
 \end{array}                                                             \tag{7}
\]
双共坏 \(k\) 以 \(B_2\) 代 \(B_3\) 更小。故可统一保 \(-.00040\) 的原平方余量。这个尺度中若退回前稿用 \(JM/N\) 付所有共享，数值会是正的；正的关键是真层短 Hecke 卷与字面零数，而不是将某个旧 signed 子图另换径核。原四异偶正小实（包括 \(t=0\)）及可能互补均未被 (7) 消去。

---

## rawsixunmarkedsphericalswap

# 六素原整数父的球面与互换：保真实短 g，两种单钟正平方恒等，权零偶 Maaß 的双有理点

本稿回 [#517 (3),(4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的 PQR 真三素单钟及 rawsixinteger §1 的**一次原 Cauchy 前**。受 PQ 的 ellrawleftsphericalparent 启发，PQR 的 \(g\) 短但一般不是1，且两端 \(t\) 与 \(T=ss'\) 的尺度不同，故不是其虚轴结论。这里给对同一固定正偶数 \(A\) 足够的一份独立正父：全纯与奇反射 Maaß 不出现，共内素、几何零频与整个连续谱有幂省；其余确为偶反射 Maaß 在两个指定有理数上方的等价评价。第二张图甚至在**未分新旧或谱符号**时重组成另一份真正的单钟正平方，每钟的整数模从共同 \(tU\) 换成各自的 \(sU'\)。不据此称正/负全 Fricke 或最高 exact 已付，不把旧矩形父的 63 个位置直接搬过来。

## 1. 原命中处的还原与真实有界的补相

记真实四个内外有色小素在一钟中分别组成 \(t=rb\asymp S,\ s=pq\asymp S\)，\((t,sA)=(s,A)=1\)；平方内两个 \(s\) 可以共享素。真实几何 \(u,d\asymp N,\ u=d+k\ell,\ 1\le k\asymp G\lesssim F,\ 0<\ell\asymp P=N/F\)。外整数 \(k\) 即原 \(g\)，本稿不以 \(k\) 表示旧内钟差。\(J\le H,\quad AHF/(N^2S^2)\lesssim1,\quad F<\min(p,q,r,b)\)。在原线性式之前还原 rawsixinteger §1 指定的 \(r,b\) 外孔、花原 rawfiveclock 费用去两内孔；以下 \(j\ne0,\ (j,s)=1,\ |j|\asymp J\)。可用两个符号的光滑窗与原可积共同实模式，源 \(\beta_s\) 任意有界且跨外行固定。原 outer \(\xi_{u,d,k,\ell,t}\) 可任意有界，正父不是对每个已剪的有号子图成立。令 \(\delta=\pm1,\ h(\sigma)\) 是支于固定 \(\sigma\asymp1\) 的非负光滑概率密度（用 \(d\sigma/\sigma\)）；原记录只用 \(\delta=+1\)。定义
\[
 x=\ell-\delta U/k,\quad Z=\ell-\delta U[\bar k]_t,\quad
 B_k=N^2/k,\quad
 W=b\!\left(\frac{\sigma U^2+(k\ell-\delta U)^2/\sigma}{N^2}\right),
 \qquad \mathcal K=\frac{A x}{tU[x^2+(\sigma U/k)^2]} .
\]
其中 \(b\in C_c^\infty((0,\infty))\) 非负，在所有真实 \(U=u\) 的上述径向尺度上等于 1，可预选同一固定紧平台：\(\sigma u^2/N^2\gg1,\ |k\ell|/N\lesssim1\)。每一真实 \(t\) 有 \(1\le[\bar k]_t<t\)，并不要求 \(k\) 在扩出的 \(U\) 可逆。定义第一钟
\[
 F_{\delta,k,t,U,\ell}(\sigma)=
  \sum_{s:\,(s,tU)=1}\ \sum_{j\ {\rm true}}
       \beta_s f(j/J)\,e_{tU}\!\left(-\frac{Aj}{s Z}\right)
                               e(\mathcal K j/s).
\]
在 \((Z,tU)>1\) 不定义该值，整行置零。原几何上 \(U=u,\ \delta=+1\) 且 \(kZ\equiv-d\pmod{ut}\)，故有限相恰为原 \(e_{ut}(A k j/(d s))\)。

在原一次量插入 \(\int h(\sigma)d\sigma/\sigma=1\)。在其真实素盒，补回新实相的倒数；不能说向各 \(s,j\) 加任意相后原平方仍上升。这里 \(|\mathcal K j/s|\lesssim A J k/(S^2 N^2)\lesssim G/F\)，在 \(U/N,\ell/P,k/G,t/S,\log\sigma,j/J,s/S\) 的任意固定阶归一导数仍有相同软包：实分母由 \((\sigma U/k)^2\) 保护。连原实际测试先在真实盒附近乘紧平台，作共同实 Fourier 分离，再把 (新实相、\(W\)) 乘回，每个原素点逐字还原。各外模态与原 \(\xi\) 只在同一次原 Cauchy 前出现；每个内模态仍是**同一**有界 \(\beta'_s\) 和光滑非零短 \(j\) 帽（可带 \(e(\eta j/J)\)）。没有取过 \(\sup_s\) 后改其对应外系数。代表源仍写 \(\beta_s f(j/J)\)；下文所有固定阶实模损可由原共同快速衰减包收回。

同 rawsixinteger (1)，先在原 \(u,d,k,\ell,t,\sigma\) 上 Cauchy，实际标签数 \(\lesssim NPGS\) 且固定 \(u,d,k\) 后 \(\ell\) 唯一。只在所得**完整正平方**放 \(U\ge1,\ell\in\mathbb Z\)，取 \(b_k\) 为同一非负有界的原 \(k\) 上包（可取整区示性）；再以同一个 \(b_k\) 补 \(\delta=-1\) 的完整非负平方。于固定共同模式、原归一 \(\mathcal R_0=N^2 S^2\)，一份充分平方父是
\[
 \mathscr S=\frac{G/F}{N^2S^3}
 \sum_{t=rb}\sum_{k\asymp G}b_k\sum_{\delta=\pm1}
 \int h(\sigma)\sum_{U\ge1,\ \ell:\,(Z,tU)=1}
                       W^2\,|F_{\delta,k,t,U,\ell}(\sigma)|^2
                           \frac{d\sigma}{\sigma}.                         \tag{1}
\]
外实 Fourier 三角用根尺度，最后仍有平方与相同原票。扩出的小 \(U\)、两种 \(\ell\) 号和 \(U\) 与 \(k,t,A\) 非单位都未暗删。

## 2. 从真实下行认出球面谱，区分反射与全 Fricke

给平方内两个真实端 \((s,j),(s',j')\)，设
\[
 T=ss',\quad D=js'-j's,\quad L=tT,\quad m=-AD .
\]
\((t,T)=1\) 足够。四内素全异时 \(D\ne0,(D,T)=1\)，但**没有**假设 \((D,t)=1\)。令
\(\alpha_\delta\equiv-\delta\bar t\pmod{k},\
 \zeta_\delta=\alpha_\delta/k+i\sigma/(tk)\)。当 \(k=1\) 取 \(\alpha_\delta=0\)。用 \(W_T\) 表层 \(L\) 真部分 Atkin–Lehner；取 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4) 的无附加平移代表。在 \(\Gamma_\infty\backslash\Gamma_0(L)W_T\) 每项可写
\(\bigl(\begin{smallmatrix}\sqrt T a& b_1/\sqrt T\\\sqrt T q&\sqrt T z\end{smallmatrix}\bigr)\)，其中 \(q=tU>0,\ (U,T)=1,\ (z,q)=1,\ Ta z-b_1q=1\)。给下行后上行仅差整平移；\(U=0\) 因 \(T>1\) 不可能。反向直接乘 \(W_T^{-1}\) 或在上行用 \(a=(Tz)^{-1}(q)\) 即得整数陪集。设普通权零不完全 Poincaré 级数
\[
 \mathsf P_{m,L,k}(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash\Gamma_0(L)}
          b^2\!\big(1/(L B_k\Im(\gamma\tau))\big)e(m\Re(\gamma\tau)).
\]
其 seed 在平移商上光滑紧支。对于固定尺度，求和局部有限，谱恒等式可在紧路径用高阶 Sobolev 收敛后点评。实际 \(\delta[\bar k]_t/t=\alpha_\delta/k+\delta/(tk)\pmod1\)，故可选相同的实代表或整移下行 \(z\)，使 \(z+q\Re\zeta_\delta=x=\ell-\delta U/k\)，其中 \(z\equiv Z(q)\)。由
\(\gamma\zeta_\delta=a/q-1/[Tq(q\zeta_\delta+z)]\) 得到该两端在 (1) 的未归一几何核**逐对恰为**
\[
                  \mathsf P_{m,L,k}(W_T\zeta_\delta).                    \tag{2}
\]
特别虚部给 \(W^2\)，实部的第二项给 \(+\mathcal K(j/s-j'/s')\)，第一项才是两原有限字符。没有把真实 \(q=tU\) 当作 \(q=t\)。

(2) 的分解属于球面 \(K\)-型零，**没有全纯离散系列**（权2也没有），甚至对 \(P(W_T(\xi+i\sigma/(tk)))\) 的每个真实完整 \(\xi\bmod1\) Fourier 系数亦如此。选与 \(\iota(z)=-\bar z\) 及真 \(W_T\) 同时对角的 Maaß 基；\(W_T\) 归一 Γ、且与反射在商中交换（翻非对角号仍同一 exact-divisor 陪集）。\(\zeta_-=\iota\zeta_+\pmod1\)，两份 \(k,\sigma\) 的权、seed 与原 \(s,j\) 系数相同，故 \(\sum_\delta f(W_T\zeta_\delta)=0\) 对每个奇反射形式成立，包括旧提升的反射奇空间和可能的例外。此零用**整**两点评值，非一个另截 \(h\) 窗的结论。无需 \(a_{s,j}\) 实，也不须先与 \(-m\) 配。常函数项在 \(m\ne0\) 由真整横圈积分为零。余极性是反射偶，不等于 \(W_L=+1\)。

## 3. 所有小 U 也适用的内共素、几何零频和整个连续谱

(1) 内每 \(U,\ell,k,\sigma,t,\delta\)，写 \(c=tU,\ X=[-A/Z]_c\)。即便 \((A,U)>1,\ X(t)\) 仍真单位。任意多项式高实数 \(\mathcal K\)（本稿实际值亦在此范围）无妨。固定 \(s\)，对整 \(j\) 的光滑帽 Poisson，真短代表 \(n\equiv X/s(c)\) 满足
\[
 sn=X+c i\ne0,\qquad
 \big|\,i+\mathcal K+X/c\,\big|\lesssim (1+|\eta|+\text{壳})S/J .        \tag{3}
\]
这是因为实调制为 \(\mathcal K j/s\)，故 **\(i\) 窗的平移不随 \(s\)**；没有在新增 \(U\ll N\) 处按 \(|\mathcal K| J/S\) 增费。固定内素 \(p\)，各这类 \(i\) 又须满足 \(X+ci=0(p)\) 的一类、每非零值再以真实除数读 \(q\)。真 \(p\mid j\) 孔以 \(j=pj_0\)、分母 \(q\)、短长 \(J/p\) 重做，平移仍恰 \(\mathcal K\)；另一 \(q\mid j\) 逐 \(q\) 付真正非零短倍数，固定 \(p\) 合 \(O(J)\)，重交空或单独同价。整一范亦可将两孔各固定被除素再合，只有软的调和和。给固定真 \(p\) 的一范 \(\lesssim(1+|\eta|)(J+S/p)\)，全一范 \(\lesssim (1+|\eta|)S\)。因此共享任一内素的全部有向对（含同 \(s\) 及 \(D=0\)）按原物理相逐绝对付。\(U\ll N,\ |k\ell-\delta U|\ll N\) 给总几何人数 \(\lesssim SN^2\)，并非只数 \(U\asymp N\)。共享相对费
\[
                \lesssim (G/F)\{J/S+1/E_-\}.                            \tag{4}
\]

按 \(\xi\) 的 full-constant physical Fourier coefficient，在 (2) 的每个 \(U\) 仅有 \(c_{tU}(m)/(tU)\) 乘实积分、模 \(\ll N/G\)（水平实宽实际 \(N/k\)）。四异 \(m\ne0\)。真 \(c=tU\ll NS\) 各 \(t\mid c\) 除数软重，\(\sum_{c\ll NS}(m,c)/c\lesssim1\) 从每个 \(d\mid m\) 的真实倍数调和和得。四内槽数 \(\lesssim S^2J^2\)。几何零频的相对费 \(\lesssim (G/F)J^2/(NS)\)。它属于 (2) 本身，不把它又从谱零项扣一次。

对四异真实平方自由 \(L\)，各 Eisenstein cusp \(1/v,\ v\mid L\)，用 [Kıral–Young §3](https://arxiv.org/pdf/1710.00914#page=8) 的真 Fourier 系数：去掉 arch Gamma 与 \(|n|^{i\tau}\) 后模 \(\lesssim (n,v)/\sqrt{Lv}\)（容除数和 \(\tau\) 的软/对数）。入端展开 \(\mathsf P\) 的 seed，\(y\asymp1/(LB_k)\)，\(|m|/(LB_k)\lesssim1\)；入积分的绝对包
\(\lesssim_B(1+|\tau|)^{-B} \sqrt{B_k}(m,v)/\sqrt v\)。例如用 [实 \(K_{i\tau}\) 积分](https://dlmf.nist.gov/10.32.E9) 先升角到 \(\pi/2-1/(1+|\tau|)\)，再以实际光滑入窗和 Bessel 微分方程反复积分；小参数仅固定多项式倒数、全 \(\tau\) 可和。不需 \((m,t)=1\)。出端循部分 \(W_T\) 得 \(v^*=vT/(v,T)^2,\ vv^*=T(v,t)^2\)。在 \(y=\sigma/(tk)\)，非零 Fourier 全和上包 \(\lesssim(1+|\tau|)^{O(1)}\sqrt{tG}/\sqrt{Lv^*}\)，因每个实带 \(\sum_{1\le n\le Y}(n,v^*)\le Y\tau(v^*)\)，余 \(K_0\) 指数尾；常项与散射项另 \(\ll (tG)^{-1/2}\)。

故每真内对、\(t,k\)，非零部分 \(\lesssim N(m,v)/[T(v,t)]\le N/T\)，其中 \((m,T)=1\)；常项 \(\lesssim N\sqrt{(D,t)}/(G\sqrt t)\)。给定原四内标签和 \(j,j'\) 后，\(D\ne0\)，所以 \(\sum_{t\asymp S}\sqrt{(D,t)}\lesssim S\)：按真实 \(d\mid D\) 的 \(O(S/d)\) 个非空倍数即可；不把 \((D,t)>1\) 强行删去。合 \(\lesssim S^3J^2G\) 原标签和 (1) 的规范，分别为
\[
 |\mathscr S_{\rm Eis,n\ne0}|\lesssim (G/F)GJ^2/(N S^2),\qquad
 |\mathscr S_{\rm Eis,n=0}|\lesssim (G/F)J^2/(N\sqrt S).                \tag{5}
\]
十六 PQR 联合角 \(J\le H,\ G\le F\)，(4) 的两幂至多 \(-.163404,-.166050\)，几何零频 \(-.268564\)，(5) 两幂至多 \(-.554564,-.101793\)。这里原球面窗无需 \(\Delta^{10}\) 或独立实 hol 模带。四异 cusp 残项只是 (2) 的真偶 Maaß 投影，包括可能的互补谱及旧层；各自所乘仍是原 \(m,L\) 的实际有号系数，不作为已证小量。

## 4. 一个不假 \((U,k)=1\) 的精确第二单钟正父

给 \(\alpha=\alpha_\delta\)，取 \(\alpha'\equiv\delta\bar T\pmod k\)。矩阵
\[
 \frac1{\sqrt L}
 \begin{pmatrix} L\alpha'&(-L\alpha\alpha'-1)/k\\ Lk&-L\alpha\end{pmatrix}
 \in\Gamma_0(L)W_L
\]
因为 \(L\alpha\alpha'\equiv-1(k)\) 且行列式为1（写的是正规化后）。它**精确**将 \(\alpha/k+i\sigma/(tk)\) 送到 \(\alpha'/k+i/(\sigma Tk)\)。两个互补 exact divisors 的陪集 \(W_TW_L^{-1}=W_t\) 在 Γ 商上；可将 (2.8) 的 \(T\) 矩阵直接右乘标准 \(W_L^{-1}\)，再按 \(\sqrt t\) 正规化核对。故
\[
 \mathsf P_{m,L,k}(W_T\zeta_\delta)
       =\mathsf P_{m,L,k}\!\left(W_t\left(\delta\bar T/k+
                                      \frac{i}{\sigma T k}\right)\right). \tag{6}
\]
\(k=1\) 两有理中心为 0，同式成立。这里 \(\bar T\) 为模 \(k\) 逆；一般不是 \(\bar t\)。这也是为何不能循 PQ 等尺度虚轴结论直接说 \(W_L=-1\) 消失。对每个同层 simultaneous eigenform，\(w_T f(\zeta_\delta)=w_t f(\delta\bar T/k+i/(\sigma T k))\)；不能忘 \(w_t\) 或只把右端相改作一份随机 \(t\)-表。

(6) 的右边若逐几何展开，虽 \(T\) 依**两端**，仍可严密恢复完整正平方。写新 \(U'\ge1,\ (U',t)=1\)，令
\[
 x'=\ell'+\delta U'/k,\quad
 W'=b\!\left(\frac{U'^2/\sigma+\sigma(k\ell'+\delta U')^2}{N^2}\right),
 \quad \mathcal K'=\frac{A x'}{tU'[x'^2+(U'/(\sigma k))^2]},\qquad
 Z'_s=\ell'+\delta U'[\bar k]_s .
\]
实际 \(q'=T U'\) 的整下行可取 \(z'=\ell'+\delta U'[\bar k]_T\pmod{TU'}\)，而
\(\delta\bar T/k=-\delta[\bar k]_T/T+\delta/(Tk)\pmod1\)。因此 \(z'+q'\Re\zeta'=x'\) 差一个已由整 \(\ell'\) 吸收的满周期；\(z'\equiv Z'_s\pmod{sU'}\) **对两端均成立**。于是
\[
 \begin{split}
 \mathscr S={G/F\over N^2 S^3}\sum_{t,k,\delta} b_k\int h(\sigma)
 \sum_{\substack{U'\ge1,\ (U',t)=1\\\ell'\in\mathbb Z}}
 |W'|^2\left|
    \sum_{\substack{s:\,(t,s)=1\\(Z'_s,sU')=1}}\ \sum_{j\ {\rm true}}
      \beta_s f(j/J)
      e_{sU'}\!\left(-{Aj\over t Z'_s}\right)
      e(\mathcal K' j/s)\right|^2\frac{d\sigma}{\sigma}.                \tag{7}
 \end{split}
\]
确因 \(e_{TU'}(-AD/(t z'))=e_{sU'}(-Aj/(tZ'_s))\,e_{s'U'}(Aj'/(tZ'_{s'}))\)，即使两 \(s\) 不互素也只要相应分母各为真单位；两侧 \((Z'_s,sU')=(Z'_{s'},s'U')=1\) 等价于 \((z',TU')=1\)。容 \(s,U'\) 共素因子，未作不合法 CRT。新的 \((U',t)=1\) 是 W_t 真下行条件，旧 \((U,T)=1\) 是 W_T 的；二者绝非逐原行假相同。共享项可先在旧物理表付 (4)，再由逐对 (6) 精确搬回；(6) 本身只要求 \((t,T)=1\)，适用于 T 不平方自由及 \(m=0\)，所以 (7) 是**整个** (1) 的正表恒等，没有为共素新做一个假均匀估计。(7) 只是相同困难项的另一份原始入口；普通反射偶 Maaß 与 (7) 的一般有号高频尚待实际负幂。

---

## rawsixunmarkedsphericallocalt

# 原球面双父的逐钟整数互换；在真新 t 母取走整个单主支及整幅双非主目录

接本线 **rawsixunmarkedsphericalswap** 18:29:50.713099Z (1),(7)，沿用所有参数和已在原一次式还过的四个 \(j\) 孔。\(t=rb,\ s=pq\asymp S,\ (A,st)=1,\ 1\le k\asymp G\le F<\min(p,q,r,b),\ A J F\lesssim N^2S^2\)；\(k\) 是原外 \(g\)，不是任何新的 Fourier 频。记 \(\mathcal N=(G/F)/(N^2 S^3)\)，每个共同可积实模式的两父归一仍为 \(\mathcal N\)。以下 \(\lesssim\) 许原除数软因和一个固定多项式的模式损。不给外权 \(\xi\) 加条件，也不从已经剪掉 \(s\) 或 \(t\) 的有号子图借费用。

## 1. 两张图其实在每个原 \(s,j\) 的复数值上都相等

第一父的真实下行记 \(U>0,\ell\in\mathbb Z\)；第二父用 \(U'>0,\ell'\in\mathbb Z\)，固定同一 \((t,k,\sigma,\delta)\)。做
\[
 k\ell-\delta U=\theta U',\qquad
 \theta=\mathop{\rm sgn}(k\ell-\delta U),\qquad
 \ell'=-\delta\theta\ell,\qquad D'=k\ell'+\delta U'=-\theta U.             \tag{1}
\]
原 \(Z=\ell-\delta U[\bar k]_t\) 在 \(t\) 单位，故第一式字面不零。反向取 \(U=|D'|,\theta=-\mathrm{sgn}(D')\)；若新行 \(D'=0\)， \(kZ'_s\equiv0\pmod s\) 对每个 \(s\) 故该行全空，\(Z'_s=\ell'+\delta U'[\bar k]_s\)。在两真实支上整几何双射，\((Z,t)=1\) 对应 \((U',t)=1\)，\((U,s)=1\) 对应 \((Z'_s,s)=1\)，\((\ell,U)=(\ell',U')\)；最后同时给两图整数位的 \(Z,Z'_s\) 单位。真 \(t\perp s\) 不变。\(W=W'\)，\(\mathcal K-\mathcal K'=\theta Ak/(tUU')\)。没有除 \(k\bmod U\) 的步骤。

给真 \(s\)，令 \(B(s Z)\equiv1\pmod{tU}\)。因为 \(kZ\equiv \theta U'\pmod{tU}\)，
\[
 B'=\frac{sU'B-\theta k}{tU}\in\mathbb Z,\qquad
 B'tZ'_s\equiv1\pmod{sU'},\qquad
 -\frac B{tU}+\frac{B'}{sU'}=-\frac{\theta k}{tUsU'}.                  \tag{2}
\]
中式的整证明：置 \(m_s=\delta(k[\bar k]_s-1)/s\)，则 \(kZ'_s=-\theta U+sU'm_s\)，且 \(Z'_s\equiv\theta s\ell m_s\pmod U\)、\(s\ell B\equiv1\pmod U\)。于是 \(B'tZ'_s-1=sU'(BZ'_s-\theta m_s)/U\) 是 \(sU'\) 的整倍。将末式乘 \(Aj\)，即被 \((\mathcal K-\mathcal K')j/s\) 精确抵销。因而每个单钟源的复贡献相等，不只是广义下行换元后两点的谱和相等；即使 \((U',s)>1\) 也成立。上一稿 (3) 的真实行一范、定 \(p\) 一范 \(S,\ J+S/p\) 现在可在**同一行**搬到第二父，包括小 \(U'\)、两符及径向权。

所以在第二父先去所有 \((s,U')>1\) 的原和，其平方和原平方之差绝对值 \(\lesssim(G/F)(J/S+1/E_-)\)：每行按 \(U'\) 的真内素除数付定 \(p\) 一范，另一臂用整 \(S\)；\(U'\ll N,\ k\ell'\ll N\)，几何人口 \(\ll SN^2\)。随后只在 \((s,U')=1,\ (D',s)=(\ell',U')=1\) 的真行展开。全源第二父（也包括这种删孔后的整源）为 \(O(G/F)\) 的软规模；这里需要的是真原 \(j\) 帽可 Poisson，并不假任意逐 \(j\) 符号点界。

## 2. 只在一个真内素平均，对端全频；不能对原几何预设均匀

第二图的原字符 \(e_{sU'}(-Aj/(tZ'_s))\) 其 \(p\) 处是 \(e_p(-Akj/(qU'D't))\)，\(q\) 处互换，且 \(U'\) 处是 \(e_{U'}(-Aj/(s\ell't))\)。原实相写成 \(e(\kappa_s j/t)\)，其中
\[
 \kappa_s=\frac{A x'}{s U'[\,x'^2+(U'/(\sigma k))^2\,]},\quad
 x'=\ell'+\delta U'/k,\qquad
 \frac{|\kappa_s|J}{S}\ll\frac{N}{U'}\,\frac GF.                        \tag{3}
\]
这是因为原 \(W'\) 保 \(k^2 x'^2+U'^2/\sigma^2\asymp N^2\)，而 \(|kx'|\ll N\)。即使 \(U'\ll N\)，实窗也只随 \(1/U'\) 增宽。这里的 Mellin 投影先按真实单地方因子作为 \(t(p)^\times\) 的函数展开，不是对完整含实相的 \(t\) 行取无权均值。给定任一原角色分解后仍将实权及其余地方照原样乘回。

因此 \(p\) 处主角色分量逐真 \(j\) 恰 \(-1/(p-1)\)。令 \(p\asymp P_i,\ q\asymp Q_i=S/P_i,\ c=qU'\)，保**完整的 \(q\) 因子**。其余有限相为 \(e_c(B_s j/t)\)，\(B_s\equiv-A/(p\ell')\ (U'),\ B_s\equiv-Ak/(pD')\ (q)\)，故 \((B_s,c)=(A,U')\)。定义 \(\mathscr S_{p,0}\) 为将整输入替为这些单主输入的**同规范正平方**。先在真 \(s\) 做 Cauchy、耗至多 \(S\)，这时才能把外 \(t=rb\) 放为长度 \(O(S)\) 的所有整数（保真 \(t\perp c\)，每个原 \(t\) 只常数种有序分解）。\(b_k,h,W'\)、输入 \(\beta_s f(j/J)\)、\(Z'_s\) 及除 \(t\) 以外的几何均不依改变后的 \(t\)。\(U'\ll S/Q_i\) 用原 \(p^{-1}\) 与每钟 \(J\) 逐点，几何比例 \(O(S/(Q_i N))\)，故付 \((G/F)J^2/(NP_i)\)。

余 \(c\gtrsim S\) 情形定 \(s,k,\ell',U'\)，对 \(j\) 双和中的 \(\Delta j=0\) 付 \(SJ\)。其余用真正复模 Ramanujan/Kloosterman 的有限完成和 Weil，上界
\[
 \left|\sum_{t\sim S,\,(t,c)=1} e_c(B_s\Delta j/t)e(\kappa_s\Delta j/t)\right|
 \lesssim (1+N/U')\sqrt{qU'(A,U')}\,(c,\Delta j)^{1/2}.
\]
确因区间长度 \(O(c)\)，截区指标的离散 Fourier \(\ell^1\) 软；实因子按 (3) 一次分部，Weil 的 gcd 含零完成频也同上。真非零差每个最多 \(O(J)\) 对；\(\sum_{0<|\Delta j|\ll J}(c,\Delta j)^{1/2}\lesssim J\) 由真非零倍数计数。对每 \(k,\sigma,U'\) 只有 \(O(N/G)\) 个 \(\ell'\)，而 \(\sum_{U'\le C N}(1+N/U')\sqrt{U'(A,U')}\lesssim N^{3/2}\) 由分壳、对每 \(d|A,d|U'\) 计 \(O(U_0/d)\) 个实际倍数。合两次 \(s\) 数及原 \(\mathcal N\) 即
\[
 \mathscr S_{p,0}\lesssim \frac GF\!
 \left\{\frac{J}{P_i^2}+
        \frac{J^2\sqrt{N Q_i}}{S P_i^2}+
        \frac{J^2}{N P_i}\right\}.                                      \tag{4}
\]
交换两内色完全相同；双主分量每钟系数只有 \(O(1/s)\)，即使 \(U'\) 位保实相，整平方也仅 \((G/F)(J/S)^2\)。故单主的并可在同一母按根范三角取两主减双主，不以一块负权图代替原平方。

## 3. 保真正的两个非主 Gauss；每原行与每内钟可选一大份角色对

固定 \((k,\delta,\sigma,U',\ell',s)\)，可取**任意**不依 \(t,j\) 的至多 \(M\) 个有序对 \((\chi_p,\chi_q)\)，两者均非主，附任意同量词的 \(|a_{\chi_p,\chi_q}|\le1\)。两地方均按完整单位群 Fourier。由于 \((j,s)=1\)，每个角色对在真实 \(t,j\) 上恰为一个定相的
\[
 \frac{\sqrt{pq}}{(p-1)(q-1)}\,\chi(t)\,\overline{\chi(j)}
\quad\left(\chi=\chi_p\chi_q,\ (t,s)=1\right),                         \tag{5}
\]
可统一改用共轭标号；Gauss 相和固定 \(D',U',k,A\) 的单位系数逐真角色吸为常相。\(U'\) 处仍是 \(e_{U'}(C_s j/t),\ (C_s,U')=(A,U')\)。不把 \(\chi(t)\) 在 \(t\) 合并之前当常数。设 \(\mathscr S_{\mathcal C}\) 为用这一整目录替换原输入的正平方。先 \(s\)-Cauchy，再对定 \(s\) 的真 \(M\) 对 Cauchy；现在单项 \(|\chi(t)|=1\) 才可去、把真 \(t\) 放为整个 \(S\) 窗而保 \((t,U')=1\)。合两个目录因素和 (5) 只耗 \(O(M^2/S)\)。这一步若未做正扩就把原 \(rb\) 当均匀的 \(U'\) 或 \(s\) 余类，是不成立的。

下面的短模整数均方同时控制源 \(\overline{\chi(j)}f(j/J)\) 和任意有界源，带 \(K'\) 实相。将 \(t\sim S\) 分成 \(L_0\asymp 1+N/U'\) 个相邻整区间，每片取实 \(t_0\)，则 \(|\kappa_s|J|1/t-1/t_0|\ll1\)。先吸 \(e(\kappa_s j/t_0)\) 为同片源；余参数 \(\lambda=\kappa_s J(1/t-1/t_0)\) 可在每行后定，但用一维 Sobolev
\(\sup_{|\lambda|\le C}|F(\lambda)|^2\ll_C\int_{-C-1}^{C+1}(|F|^2+|F'|^2)d\lambda\)，故真正只用两个相同 \(\ell^2(j)\) 级的源。每片各单位逆地址最多重复 \(1+O(S/(L_0 U'))\) 次；放满加性 \(y\bmod U'\) 后的 Parseval 计 \(C_s(j-j')=0\pmod{U'}\)，同余步为 \(U'/(A,U')\)。在 \(U'=1\) 也是精确的整页。因为 \(L_0 U'\ll N\ll S\)，**所有片末的余类补全合计不多过一个 \(S\) 窗**。于是对所有有界 \(a_j\)，包括真短非零两孔和两种符号，
\[
 \sum_{\substack{t\sim S\\(t,U')=1}}
 \left|\sum_j a_j e_{U'}(C_sj/t)e(\kappa_s j/t)\right|^2
 \lesssim S J\!\left(1+\frac{J(A,U')}{U'}\right).
\]
最后 \(\sum_{1\le U'\ll N}(A,U')/U'\lesssim1\)，由 \(d|A\) 的真调和倍数和；不是假设 \((A,U')=1\) 或逐模忽略 gcd。再合 \(k,\ell'\) 的 \(O(N)\)、两内 \(s\) 的 \(O(S^2)\) 和真正 \(\mathcal N\)，得到
\[
       \mathscr S_{\mathcal C}\lesssim (G/F) M^2
                         \left(\frac JS+\frac{J^2}{NS}\right).            \tag{6}
\]
本式没有要求列表在不同 \(s,\ell',U',k\) 共同，也没有把应有的 \(M^2\) 写为 \(M\)；但严禁随 \(t,j\) 后选或把两端独立外权塞入单对。它估的是完整两 Gauss 主部中的一个**宽高导子有号测试**，没有将独占两素的完整 \(\asymp S\) 个角色对付掉。

## 4. 原平方的实数值、删去的误差和作用域

十六个真 PQR 角 \(\nu=.275278,.275298;\ \pi=.499572,.499592;\ \eta=.061686,.061706;\ j_0=.166050,\pi/3\)；\(\sigma_s=\pi-j_0,\ h=\nu+\sigma_s+\pi+\eta-1\)，内素两档为 \(P_i=A^{j_0},A^{\pi-2j_0}\)。取最大 \(J=H,\ G\le F\)，(4) 三项指数按式内次序为
\[
             -.161962,\quad -.103971,\quad -.101072 .
\]
(6) 未乘 \(M^2\) 两项为 \(-.163404,-.268564\)。因此全原 \(J,G\) 窗，取 \(M\le A^{.0800}\)，实际整目录均方 \(\lesssim (G/F)A^{-.003404}\)。用 (1),(2) 的真实整源平方 \(\lesssim G/F\) 以及同一正母内
\(\big|\|B\|_2^2-\|B-E\|_2^2\big|\le 2\|B\|_2\|E\|_2+\|E\|_2^2\)，(4) 全单主的原平方误差可守 \((G/F)A^{-.0500}\)，再去 (6) 所选真双非主对后总原平方误差可守
\[
                           (G/F) A^{-.00165}.                             \tag{7}
\]
原共同模式的快速衰减包可在每份根上合；通不过共同性或变成随 \(t\) 改表的不在此结论。付的是第二物理图中的实际地方 **函数**，不是任一独立 exact 新形、原整反射偶 Maaß，或把原六素母 63/64 补成 64/64。

---

## rawsixunmarkedsphericalabel

# 固定 A、真六小素的球面长帽：全实参数 |τ|≥.5020 的完整带号谱

从 rawsixunmarkedsphericalswap 18:29:50.713099Z (1) 原 \(u,d,k,\ell,t,s,j\) 进入，构造另一份足以界同一原量的正父。借 PQ 的 ellrawleftsphericalheat 和正 Abel 帽思路；此处真实 \(k=g\asymp G\) 必须先在原分数 \(-\delta\bar t/k\) 合并，\(D\) 与 \(t\) 允许公因，且几何 \(U,\ell\) 是本原整向量；不能照搬其高谱阈值或负全 Fricke 结论。记 \(\mathcal N=(G/F)/(N^2S^3),\ L=tT,\ T=ss',\ D=js'-j's,\ m=-AD,\ B_k=N^2/k,\ t=rb\asymp S,\ s=pq\asymp S\)。\(\beta_s\) 有界且在原真行间共同，\(f(j/J)\) 含原两内孔及共同实模式。所有结论为原平方尺度，\(\lesssim\) 含 \(A^{o(1)}\)。

## 1. 正的球面帽与定量分母，不热化 A

设 \(a=.5020,\ R=.7885\log A\)（这里 \(a\) 非整数除数）。令 \(\psi\in C_c^\infty((-1,1))\) 为固定非负、偶且在正轴不增的概率密度，置
\[
 g_R=(\psi*g_R^0),\qquad
 g_R^0(u)=\frac{a}{2\sinh(aR)}I_0(a\sqrt{R^2-u^2})\,1_{|u|\le R}.
\]
均为偶概率，\(g_R\) 在正轴不增（两偶单调函数按中心区间层积取卷积）。以
\[
 h_R(\tau)=\int_\mathbb R g_R(u)e^{i\tau u}du
 =\widehat\psi(\tau)\frac{a}{\sinh(aR)}
       \frac{\sinh(R\sqrt{a^2-\tau^2})}{\sqrt{a^2-\tau^2}}                 \tag{1}
\]
为球乘子，根号零取连续值。后一整式可直接对单位二球的概率面元积分 \(\exp(Ra n_1+iR\tau n_3)\)：先按纬度 \(n_3=u/R\) 合方位角得到 \(I_0\)，再由实向量球积 \(\sinh |v|/|v|\) 对其坐标解析延拓。依 [Zagier, Selberg transform §2 (2.20)–(2.22)](https://people.mpim-bonn.mpg.de/zagier/files/scanned/EisensteinSelberg/eisenstein-selberg-I-978-3-662-00734-1_11.pdf#page=17)，写距离核
\[
 K_R(v)=-{1\over\pi\sqrt2}\int_v^\infty
               {g_R'(u)\,du\over\sqrt{\cosh u-\cosh v}}\ge0,\qquad
 d\mu_R(W)=R^{3/2}K_R(d(i,W))\,d\mathrm{vol}_{\mathbb H}(W).             \tag{2}
\]
归一下也可直接由 \(W=x+ie^u\) 得 Abel 关系 \(g(u)=\sqrt2\int_{|u|}^\infty K(v)\sinh v\,dv/\sqrt{\cosh v-\cosh u}\)。\(K_R\) 紧支 \(v\le R+1\)；在任意事前固定小球 \(v\le C\) 上 \(R^{3/2}K_R(v)\gg_C1\)，因 \(u\in[C+2,C+3]\) 时 \(-(g_R^0)'(u-z)\gg_C R^{-3/2}\) 对所有 \(|z|\le1\)（可由 \(I_1(x)\asymp e^x/\sqrt{x}\)，亦可在定义角积分的 \(x^{-1/2}\) 短弧取下界）。故可以在原 Cauchy 后用 (2) 做真正正扩，不以有号空间核当上包。整质量与根处严格区别：
\[
 \int d\mu_R=R^{3/2}h_R(i/2)\lesssim e^{(\sqrt{a^2+1/4}-a)R},
 \quad
 \int (\Im W)^{1/2}d\mu_R=R^{3/2}h_R(0)=R^{3/2},\quad
 R^{3/2}|h_R(\tau)|\lesssim_B e^{-aR}(1+|\tau|)^{-B}\quad(|\tau|\ge a).
                                                                            \tag{3}
\]
各式的 \(\lesssim\) 容对数，特别 \(|\tau|=a\) 有真 \(R\) 而不删端点。对其余实 \(\tau\) 仅用 \(|h_R(\tau)|\le1\)，虚 \(\tau=i\vartheta\) 可放大，不冒充已付。

## 2. 原比较、共内素与全连续系数

取 \(W=\xi+iy,\ V=\sigma W,\ Y=\sigma y,\ X=\ell-\delta U/k+(\sigma\xi)U/k\)。在 sphericalswap (1) 以 \(d\mu_R(W)\) 积，并将径帽及补相换成
\[
 b\!\left(\frac{YU^2+k^2X^2/Y}{N^2}\right),\qquad
 \mathcal K_W={A\over tU}\,\Re\frac1{X+iYU/k}.
\]
有限门仍 \(Z=\ell-\delta U[\bar k]_t\in(\mathbb Z/tU)^\times\)，各 \(s\perp tU\)。在**真实** \(\delta=+,U=u\asymp N,\ell\asymp N/F\) 的素盒先插入积分为1的固定小球紧帽、原 \(\sigma\) 概率；取 \(b\) 在全真实小球的径向紧域等于1。仅在这真实域反相并作共同实 Fourier 分离，\(|\mathcal K_W j/s|\ll(G/F)\) 和各归一导数同界；\(W,\sigma\) 模及原外 \(\xi_{\rm outer}\) 在一次 Cauchy 的外侧。才扩 \(U,\ell,\delta,W\) 到完整正平方。故 \(\mathcal N\) 不动，\(\beta_s f(j/J)\) 的补偿不依改变后的 \(k,W\) 等（共同模式包另还）。

每固定 \(W,k,\sigma,\delta,t\)，\((Z,tU)=1\) 强迫 \((\ell,U)=1\)。真 \((U,\ell)\) 落在中心椭圆面积 \(O(N^2/k)\)，不限偏心或倾角。本原整点数 \(\ll1+N^2/k\)：若不跨两个独立向量仅一条线上的两点；否则拉回单位圆，successive minima \(\lambda_1,\lambda_2=O(1)\) 给 \((1+\lambda_1^{-1})(1+\lambda_2^{-1})\ll1/(\lambda_1\lambda_2)\ll N^2/k\)。这是只需整质量、不需 \(\int y^{-1}\) 的地方。物理行中的真 \(j\)-Poisson 仍使 \(s n=X_0+tU b_1\ne0,\ X_0=[-A/Z]_{tU}\) 在 \(t\) 单位，短 \(b_1\) 窗中心 \( -\mathcal K_W-X_0/(tU)\) 不随 \(s\)。在 (2) 的紧支 \(e^{-(R+1)}\le y\le e^{R+1}\)，\(U\ll N/\sqrt Y,\ tU|\mathcal K_W|\ll A k/(N\sqrt Y)\) 由非零径帽。因此真整数载体大小连远实模及 Poisson 壳都至多固定 \(A\) 幂乘壳，允许以前的软除数估，并且同两个 \(j\) 孔的补票也成立。给真 \(p\) 的全 \(q,j\) 行一范 \(\lesssim J+S/p\)，全 \(s\) 一范 \(\lesssim S\)。合全椭圆人数后，共内素（含 \(D=0\)）总代价
\[
        \lesssim (G/F)e^{(\sqrt{a^2+1/4}-a)R}(J/S+1/E_-).                \tag{4}
\]
原几何若独看水平输出零频：真实实积分长 \(N\sqrt Y/k\)，Ramanujan 的 \(\sum_{c\ll NS/\sqrt Y}(m,c)/c\lesssim1\) 仅多 \(\log A+|\log y|\)。由 (3) 的中式仍 \(\lesssim (G/F)J^2/(NS)\)；不将它与谱常数相减。

四异真实 \(T\) 时 \(D\perp T\)，可与 \(t\) 公因。设 \(\alpha_\delta=-\delta\bar t\pmod k\)。下行真实 \(q=tU\) 直接给 \(\mathsf P_{m,L,k}(W_T(\alpha_\delta/k+\sigma W/(tk)))\)。该仿射及 \(W_T\) 均为双曲等距，(2) 卷积按每个真谱项乘 \(R^{3/2}h_R(\tau_f)\)，点评回 \(\zeta_\delta=\alpha_\delta/k+i\sigma/(tk)\)。给定 \(A\) 是有限光滑紧支试验，可在紧 \(W\) 上用高阶 Sobolev 收敛或球面本征函数均值证明；不采样层本身。与 sphericalswap 的真两有理点相同，权零全纯不出现，\(\zeta_-=-\bar\zeta_+\) 的整符号和杀尽反射奇（卷积亦与反射交换），**不**强 \(W_L=+1\)。常函数入系数为零。连续为原两次实际系数乘同一 \(R^{3/2}h_R(\tau)\)，实轴模仅软；sphericalswap (5) 保 \((D,t)\) 的逐项绝对估计仍付所有连续，原 \(A\) 没有取平均。

## 3. 真短 g 的全部既约水平分数先合；不同的两种非单位端

由 \(\mathsf P\) 展开与真 \(W_T\) 标号，实参数谱上每固定 \(t,s,s',\delta,\sigma\)，分离 arch 以后入端规模 \(\sqrt{L B_k}\)，出端 \(1/\sqrt{tk}\)；两 Bessel 各配 \(e^{\pi|\tau|/2}\)，外补一次 \(1/\cosh\pi\tau\)。乘得 \(N\sqrt T/k\)，这个 \(k^{-1}\) 必须留至全 \(k\) 合。入端归一尺度 \(|AD|k/(L N^2)\lesssim1\)，出端为 \(|n|\sigma/(tk)\)。于 \(|\tau|\le V+1\) 的实档，用 \(K_{i\tau}\) 的整积分右移 \(i\,\mathrm{sgn}\tau\,(\pi/2-(1+|\tau|)^{-1})\)，入/出帽在 \(k/G, |D|/Y_1, |n|/K,\sigma\) 的每固定阶对数导数至多 \((1+V)^{O(1)}A^{o(1)}\)。可将入端导数移到紧 seed；出端在 \(K\gg tG(1+V)\) 有任意快的 \((1+K/[tG(1+V)])^{-B}\) 衰减，因 \(K_0(cK/[tG(1+V)])\) 真指数尾。因而标准紧盒 Fourier 可积模将两端分开；每 Fourier 波的系数可依 \(f\) 但有相同可积上包，\(D,n,k\) 的三张实际表不依 \(f\)。两个符号与各 dyad 各自如此；不按某个 \(f\) 重新选择 \(k\) 的正父。出端水平 \(e(n\alpha_\delta/k)\) 原相不能拆或删。合真正 \(k\sim G\) 给
\[
 b_t(n)=\sum_{k\asymp G}\frac{\beta_k}{k}e(n\alpha_\delta/k),\qquad
 \sum_{\substack{0<|n|\sim K\\ \rho\mid n}}|b_t(n)|^2
                  \lesssim \frac{K/\rho+G^2}{G},                        \tag{5}
\]
\(|\beta_k|\lesssim1\) 含同一原 \(b_k\) 与共同实相。这里 \(\rho=1\) 或指定任一 \(\rho\mid L\) 的真实小素。因为 \(\rho>k\) 或 \(\rho=1\)，\(\rho\alpha_\delta/k\) 既约，异 \(k\) 的真圆间距 \(\gg G^{-2}\)（\(k=1\) 唯一零类）；将 \(n=\rho n'\) 后用普通加性大筛。按上述出端真尾，任意多项式 \(V\) 损下，全 \(\|b_t\|_2\lesssim\sqrt S\)，\((n,L)>1\) 的范 \(\lesssim\sqrt{S/E_-}\)，从 \(G\ll S/E_+\) 吸 \(+G\)。此时 \(\Gamma(D)=\sum_{js'-j's=D}\beta_s\bar\beta_{s'} f(j/J)\bar f(j'/J)\) 含入端共同符号/实模，\(\|\Gamma\|_2\lesssim J\)：\(s,s'\) 互素，固定 \(D\) 后短 \(j,j'\) 唯一至常数。若 \((D,t)>1\)，则 \(\|\Gamma_{\rm bad}\|_2\lesssim[J(1+J/E_-)]^{1/2}\)，因固定 \(j\) 后 \(j'\bmod r\) 或 \(b\) 只一类。这只在该处使用，绝不将四异原 \(D\) 当作对 \(t\) 总本原。

把 \(A\) 的好 Hecke 分出：对同时好 Hecke 的正交基（包括真实旧向量），任意非零 \(D\) 都有
\[
 \rho_f(A|D|)=\sum_{\beta|(A,D)}\mu(\beta)\lambda_f(A/\beta)
                                         \rho_f(|D|/\beta).
\]
它由好位 \(T_A\) 的标准 Fourier 展开 \(\lambda_f(A)\rho_f(n)=\sum_{d|(A,n)}\rho_f(An/d^2)\) 及 Möbius 反演，未在坏位除 \(\rho_f(1)\)。这也可直接从 \(T_A f=A^{-1/2}\sum_{ad=A}\sum_{b(d)}f((az+b)/d)\) 开式，适用 \((A,L)=1\) 而不需 \((D,L)=1\)。在好输入 \(n\perp L\)，\(\rho_f(n)=\rho_f(1)\lambda_f(n)\)。取 \(\omega=|\rho_f(1)|^2/\cosh\pi\tau_f\)。引 [Pascadi 实谱 Lemmas G,H](https://arxiv.org/pdf/2404.04239#page=17)，真 \(\infty\) 尖点 \(\mu=1/L\)。以下均略 \((1+V)^{O(1)}A^{o(1)}\)。

* 固定 \(A/\beta\) 的 \(\omega\) 四范 \(\lesssim(1+A/L)^{1/4}\)，因 \(\lambda(n)^2=\sum_{d|n}\lambda(n^2/d^2)\)，在每个好指标用固定指数真实二矩 \(1+\sqrt{n^2/d^2}/L\)。不假 \(A<L\)。
* 对好指标、任意同一表 \(c_n\)，其 Hecke 和的 \(\omega\) 四范 \(\lesssim (1+K_0^2/L)^{1/4}\|c_n\|_2\)，\(0<n\ll K_0\)。先平方按 \(d|(n,n')\) 聚 \(nn'/d^2\)。每定 \(d\)，每积仅真除数软重，聚后 \(\ell^2\) 范 \(\lesssim\sum_{d|n}|c_n|^2\)；应用 Lemma H 后用 Minkowski 对 \(d\) 合，原非零 \(n\) 的除数只软多，故不需 \(c_n\) 逐点平坦。入端在 \(D/\beta\) 的稠密区长 \(K_0\lesssim SJ\)，出端 \(K_0\lesssim tG(1+V)\) 长于此的尾按真实衰减，\(S^2G^2/L\ll1\)。
* 好 \(n\)、任意 \(D\)：两因子 \(\lambda(A/\beta)\sum b_t(n)\lambda(n)\) 的 \(\omega\) 二范用 \(4,4\)；余 \(\sum_{D:\beta|D}\Gamma(D)\rho_f(|D|/\beta)\) 用**原**无权 Fourier 系数 Lemma H、\(SJ<L\)。Cauchy 两边各有一半 \(1/\cosh\pi\tau_f\)；能用非本原 \(D\)，也不要求所有旧向量 \(\rho_f(1)\ne0\)。
* 坏 \(n\)、好 \(D\)：交换上段两平方臂，真 \(\sqrt{S/E_-}\) 来自 (5)，另付好 \(D\) 的四范因子 \((1+J^2/S)^{1/4}\)。坏 \(n,D\) 同时：仅此处以好位 \(|\lambda_f(A/\beta)|\lesssim A^{7/64}\) 点界，再用两次真实 \(\rho_f\) 二范，套 (5) 和 \([J(1+J/E_-)]^{1/2}\)。未宣称坏 \(n\) 满足新层 Hecke 因式。各 \(\beta|A\) 软多，原源映到 \(D/\beta\) 至多一份。

因此先于球乘子，合 \(O(S^3)\) 真有向 \(t,s,s'\)，乘 \(N\sqrt T\)、\(\mathcal N\)，实参数每个档的三项为（共同乘 \((1+V)^{O(1)}G/F\)）
\[
 \frac{S^{3/2}J}{N}
 \left[
 (1+A/L)^{1/4},\
 (1+A/L)^{1/4}\frac{(1+J^2/S)^{1/4}}{\sqrt{E_-}},\
 \frac{A^{7/64}}{\sqrt{E_-}}\sqrt{\frac1J+\frac1{E_-}}
 \right].                                                                  \tag{6}
\]
\(L\asymp S^3\) 可于费用中统一。第三项随 \(J\) 的原乘积是递增的 \(\sqrt{J(1+J/E_-)}\)。固定源/真实层下取绝再作上界，故这份高谱估计还能插入逐真 \(t,s,s',f\) 的任意有界标量；不可使标量依 \(k,n,D\) 另选。

## 4. 已付的实窗与剩余

按 PQR 真四端 \(\nu=.275278,.275298;\ \pi=.499572,.499592;\ \eta=.061686,.061706;\ j_0=.166050,\pi/3\)，\(s_0=\pi-j_0,h=\nu+s_0+\pi+\eta-1,\ f=\nu-j_0-\eta\)。取 \(J=H,G=F\) 后 (6) 三项的最大指数为 \(.395153,\ .3138115,\ .338478\)。这些为分段凸的线性上界（第三项按 \(J\le E_-\) 或相反）；亦可把所有 \(1+\cdot\) 开两项后逐角取最大。\(aR/\log A=.395827\)；将 (3) 的任意幂实谱尾逐档合，全部 \(|\tau_f|\ge.5020\) 的尖点谱 \(\lesssim (G/F)A^{-.000674+o(1)}\)。整质量税
\((\sqrt{.502^2+1/4}-.502)\times.7885=.1628429173\)，(4) 头角 \(\max(h-s_0,-\log_A E_-)=-.163404\)，故共享 \(\lesssim (G/F)A^{-.000561+o(1)}\)。连同连续、几何零频各自的费用，可守
\[
  \mathscr S_{\rm new}=
   \mathscr S_{\rm new,\ four\ distinct,\ reflection\ even,\ cusp,\
                              |\tau_f|<.5020\ or\ complementary}
     +O\!\left((G/F)A^{-.0005}\right).                                   \tag{7}
\]
互补参数在此表中包括所有真正可能的例外；权零反射奇与整全纯此前已消。这里是**另立原正上包**的完整真实 \(D,n,k\) 谱，不是替旧未卷积球面父或各局部角色裁剪给出逐项小量，不把本表强解为全 Fricke 正。也没有估遍 \(|\tau|<.5020\) 的普通低实谱、证明其稀少，或把先前另一六素正父的 63/64 改称 64/64。

---

## sourcenativeslopefour

# 固定原 A 的整个真斜率表：逐外页算子与全四阶有号协方差，含两个外页全异

回到 (1200′),(1218′),(1396′),(1417′) 的原素 \(p,\xi,u,t\)、真 \(s\asymp R,(s,wt)=1\)、指定 \(A\in U_w,\ w=\xi u,\ c=pw\)。这是未放宽 \(p\)、未抽新素、也未投 \(A\) 的第一份整正父；不是对 (1458′) 已抽锥的子图再操作。取同一固定真倍档，\(p\asymp P,\ \xi\asymp\Xi,\ u,t\asymp R,\ D\asymp Gu,\ \widehat C\asymp P\Xi R,\ K_i=c/U_i\asymp K,\ L_i\asymp L,\ KL\asymp R^2,\ \zeta=U/P,\ \mu=RK/(\widehat C L)\asymp R/(UL)\)。所有软损均可任意小。下述表保留 (1396′) 的完整真主体 \(h\in U_w,\ 0<|h|\lesssim D<p,\ 0<|E|\lesssim L<\min(t,\xi,u)\)。在其旧未去孔的原一阶正根，\(h\notin U_w\) 的两个先行根差仍为 (1207′)/(1396′) 的独立付款；不定义非单位 \(h\) 的虚斜率，也不声称该费用在任意四阶测试下可交换。

## 1. 原物理行和原 k 整钟定义同一矩阵，不是两个上界的乘积

固定外页 \(b_0=(u,\xi,s,t)\)。列空间为计数范 \(\ell^2(\mathbf F_\xi^\times)\)，真实列名 \(v=h/E\bmod\xi\)，行名是 \((p,x)\) 的全部真 \(p,1\le x<p\)。记 \(\theta=x/p\) 为实数，\(b=x/p(w)\) 为有限值；\(j_s=[w\bar s]_t,\ \phi=j_s/t\) 为实数，\(r=j_s/t(w)\) 为有限值。令 \(0\le\omega_i\lesssim1\) 为原行权的有界部分（外份额 \(1/(P\Xi R^3)\)，允许按原真素孔置零）。令 \(Z_{i,x,v}\) 为 (1396′),(1418′) 中只留真实列 \(h=vE(\xi)\) 的元素，明确为
\[
 {1\over U_iL_i}\sum_{\substack{h,E,\ell\\ h=vE(\xi)}} B_{u,c}(h)V_i(E/L_i)
 \widehat W_i\!\left({p\over U_i}(h\theta+\ell-E\phi)\right)
 {\bf1}_{b+z\in U_w} e_w\!\left({A\over stp^2(b+z)}\right),
 \qquad z=(\ell-Er)/h\ (w),\quad B_{b_0}[(p,x),v]=\sqrt{\omega_i/P}\,Z_{i,x,v}.
                                                                    \tag{1459′}
\]
The inverse in the exponential is evaluated only where the indicator is one. 保原有号 \(h,E,\ell\) 和整 \(k\) 的两真复帽。若对光滑尺度用共模分离，两端可以是不同模式，但每个模式的真实有号表须在线性级合回。

对**同一个** \(Z_{i,x,v}\)，(1218′) 的真 \(b\)-Poisson 收敛在每个固定 \(h,E\) 上；故完整操作和上述列指标可交换。取 \(\beta=x^{-1}(p),\ \nu=\beta/(wt)(p),\ \lambda=(\nu w^2t)^{-1}=x/w(p)\)，行的一一重标只将 \(x=1,\ldots,p-1\) 变为所有 \(\lambda\ne0(p)\)。于是同一元素为
\[
 {1\over\sqrt{pc}\,L_i}
 \sum_{\substack{h,E,k\\h=vE(\xi)}} B_{u,c}(h)W_{1,i}(k/K_i)V_{1,i}(E/L_i)
 e_t(-kE/s)\,{\rm Kl}_w\!\left(Ahk/(p^2st)\right)e_p(\lambda hk).
                                                                    \tag{1460′}
\]
这里 \(k\) 是对整个真单位进程作 Fourier 后的整数，允许 \(k=0,\ p\mid k,\ (k,w)>1\)。\(h\) 仍是原来的两处单位，所以真正的二输入和在此规范化成 \({\rm Kl}_w(1,\cdot)\) 不丢双零。未添 \(\lambda=0\)。式中 \(1/(\sqrt{pc}L_i)=\sqrt w/(U_iL_iK_i)\)；行外另有唯一 \(P^{-1/2}\)。

## 2. 所有列系数同时可测：真 ξ 进程上还保留整套 g 算术

取任意单位向量 \(f\in\ell^2(\mathbf F_\xi^\times)\)。它可依整页 \(u,\xi,s,t\) 甚至这一整矩阵，但同一向量作用于页内**每个**实际 \(p,\lambda\)。在原 (593′),(594′),(820′),(1220′) 可积实分离下每个模式的真系数有形
\[
 \alpha_u(h)=\sum_{g\asymp G}{\gamma_{u,g}\over g}F_g(h/D)e_g(h\bar u),
 \quad |\gamma_{u,g}|\lesssim1,\quad(g,u\xi)=1.
\]
它们不随被合的 \(p\) 改变算术相，原紧实比例的行外因子可以随 \(p\)；不能从逐 \(p\) 的标量二范推出逐 \(h\) 的上确界。对每一真 \(u,\xi\)、**每一** \(a(\xi)\)，
\[
 \sum_{\substack{0<|h|\lesssim D\\h=a(\xi)}}|\alpha_u(h)|^2
 \lesssim {D/\xi+G^2\over G}\lesssim {R\over\xi}.
                                                                    \tag{1461′}
\]
写 \(h=a+\xi j\)。不同真分母 \(g\) 给 \(e_g(\xi\bar u j)\) 的不同既约频，距 \(\gg G^{-2}\)；\(e_g(a\bar u)\) 模一。\(\sum_{g\asymp G}|\gamma_{u,g}/g|^2\lesssim1/G\)。在一共同真实长度 \(D/\xi\) 的 \(j\)-窗用加性大筛。若 \(F_g\) 随 \(g\)，先对共同的 \((a+\xi j)/D\) 在一个紧壳作实 Fourier；其每个频的 \(g\)-系数有任意次可积共同包，再用 Minkowski。快降壳同证。因 \(\log_A(G\Xi/u)\le.048005+.150050-.199815=-.001760\)，\(D/\xi\gg G^2\) 成立。其余 \(h\) 孔只在这份正平方处收缩。

现取 \(k\ne0\)，\(\Gamma_f(n)\) 为所有 \(hk=n\ne0\) 的
\(\alpha_u(h) W_1(k/K)\sum_{E\ne0} V_1(E/L) f(h/E\bmod\xi)e_t(-kE/s)\) 之和，保 \(h\in U_w\)。对非零有号 \(n\) 唯用真 \(hk=n\) 的除数软重；再固定 \(h\)，因 \(K\gg t,\ 0<|E|\lesssim L\) 互异模 \(t\)，真实 \(k(t)\) 正交使其平方和至多 \(C K\sum_E|V_1 f(h/E)|^2\)（每个 \(k(t)\) 的 Schwartz 总权 \(O(K/t)\)）。故 (1461′) 逐个 \(E\) 给
\[
 \sum_{0<|n|\lesssim DK}|\Gamma_f(n)|^2
    \lesssim {RKL\over\xi}\|f\|_2^2 .
\]
固定真 \(u,\xi,s,t\)，对**全部** \((p,\lambda\ne0)\) 用 (1245′) 未标两个地方的真 \((P^2)^{-1}\)-大筛，因这一 \(\Gamma_f\) 完全共同，得
\[
 \|B_{b_0}\|_{\rm op}^2
       \lesssim {1\over\widehat C L^2}\sqrt w\,{RKL\over\xi}
                 +{DR\over\widehat C}
       \lesssim \mu\sqrt{u/\xi}\le A^{-.039280+o(1)} .                    \tag{1462′}
\]
第二项是 \(k=0\) 自身的平方上包：其所有 \(\lambda\) 同一值，\(|{\rm Kl}_w(0)|=1/\sqrt w\)，即便丢该优势，对任意 \(\|f\|_2=1\) 用 \(|f|\le1,\ \sum|\alpha|\lesssim\sqrt{DR}\)，\(\sum_{p,\lambda}1/P^2\lesssim1\) 给上式。此项最坏指数不到 \(-.16\)，用同一正根三角。原 \(\omega_i\) 可在完整行平方置于上包。若 \(K_i,L_i\) 或 \(B_{u,c}\) 依 \(p\)，这里先造每个实模式下的同源算子，行外有界对角算子堆叠；用算子范 Minkowski 积回，**不是**把不同 \(p\) 自选的输入当作共同列。规范中 \(P^{-1}(pcL_i^2)^{-1}\asymp(P^2\widehat C L^2)^{-1}\) 正好只给一份 \(P^{-2}\)。

## 3. 同矩阵的迹：不能把逐页算子界当作无损的全列数

在固定 \(u,\xi\) 的 \(R^{-2}\sum_{s,t}\) 后直接用 (1459′) 数真实同列，\(\xi\mid D_0=h'E-hE'\)。在 \(|h|,|h'|\asymp H\) 的同段上，真实 \(\theta,\phi\) 箱宽为 \(\asymp\zeta/H,\zeta/L\)；(1419′) 给第一种原 Farey 行 \((p,x)\) 的库存 \(O(PU/H)\)，第二种 \((s,t)\) 的库存 \(O(w)\)。第一种由真既约间距及 \(PU/H\gg1\)，第二种由同一真指数 \(w\) 格内的基 \((t,j_s),(s,(s j_s-w)/t)\)；\(R^2\zeta/L\asymp w\)。两库存乘真箱数、再除 \(PR^2\) 得 \(O(P)\) 倍面积平均。这里只在绝对源包中将一箱真软带上包为其常数倍放宽的面积平均，未在原有号相位中取 \(\theta,\phi\) Haar。使用 (820′),(1396′) 跨各原行的真逐 \(h\) 包 \(B_h,\ \sum_h B_h^2\lesssim R\)。

* 若 \(D_0\ne0\) 字面非零，则 \((h\theta-E\phi,h'\theta-E'\phi)\) 在实二环面上保持 Haar 概率，两条整移位带占 \(O(\zeta^2)\)。给定 \(h,E,E'\)，\(\xi\mid D_0\) 指定 \(h'\) 一类，正反均至多 \(O(1+H/\xi)\) 个。两向 Schur 对 \(B_hB_{h'}\) 只收 \(R(1+H/\xi)\)，再合 \(O(L^2)\) 个 \(E,E'\)。 
* 若 \(D_0=0\)，只取 \(O(\zeta)\)。给 \((h,E)\) 后整数共线且 \(h'\asymp H\) 时至多 \(O((|h|,|E|))\) 个两号倍数；\(\sum_{E\ne0}(|h|,|E|)\lesssim L\tau(|h|)\)，故正反 \(2B_hB_{h'}\le B_h^2+B_{h'}^2\) 一共只付 \(RL\)。各 \(H\) 在实际 Hilbert–Schmidt 正根三角后恢复跨段，不把两套 \(h\) 窗的任意有号边视为可交换。软尾同 (1423′)。

于是对每个原 \(u,\xi\)，只在真实 \((s,t)\) 均值后，
\[
 {1\over R^2}\sum_{s,t}\operatorname{tr}(B_{b_0}^*B_{b_0})
   \lesssim {P\over (UL)^2}\{\zeta R L+\zeta^2 L^2 R(1+D/\xi)\}
   \lesssim \mu+{R(1+D/\xi)\over P}
   \le A^{+.038260+o(1)} .                                                \tag{1463′}
\]
这里特别**没有**从某个平均迹假设推出逐 \(s,t\) 的界。它与 (1462′) 对的是原固定 \(A\) 的同一振幅、同一真实 \(p\) 重、同一尺度，而非来自两个不同充分父。

## 4. 整个两页耦合的有号四阶量，有别于原一阶迹

先逐页 \({\rm tr}[(B^*B)^2]\le\|B\|_{\rm op}^2{\rm tr}(B^*B)\)。更强地，令 \({\cal H}\) 是任一公共计数 Hilbert 空间，给每个实际 \(b_0\) 一个收缩 \(J_{b_0}:{\cal H}\to\ell^2(\mathbf F_\xi^\times)\)。例如取真 \(v\) 的最小正代表，将各素位嵌入共同整数列；固定 \(\xi\) 时直接取恒等。因此允许两页的真算术标签作事前于**页内的单行作用**的不同等距对齐，甚至由整张数据选一套；但同一 \(J_{b_0}\) 必须作用于该页所有 \(p,x\)，不许逐行选择。令 \(m_{b_0}=1/(\Xi R^3)\)（或固定 \(u,\xi\) 时 \(R^{-2}\)），低密度真池不升权。设 \(({\bf B}g)_{b_0}=\sqrt{m_{b_0}}B_{b_0}J_{b_0}g\)。有 \(\sum m_{b_0}\lesssim1\)，故 \(\|{\bf B}\|_{\rm op}^2\lesssim A^{-.039280+o(1)}\)，且 \(\|{\bf B}\|_{\rm HS}^2\le\sum m_{b_0}\|B_{b_0}\|_{\rm HS}^2\lesssim A^{.038260+o(1)}\)。于是
\[
 \boxed{\ {\rm tr}[({\bf B}{\bf B}^*)^2]
  =\sum_{b_0,b_1}\sum_{\substack{a=(p,x)\\a'=(p',x')}}
      m_{b_0}m_{b_1}
    \left|\langle J_{b_0}^*B_{b_0}^*e_a,\,
                    J_{b_1}^*B_{b_1}^*e_{a'}\rangle\right|^2
   \ \lesssim\ A^{-.001020+o(1)} .\ }                                   \tag{1464′}
\]
同一界亦给 \(\sum m_{b_0}{\rm tr}[(B_{b_0}^*B_{b_0})^2]\)。这里无须剔除异 \(u,\xi,p,t,s\)，也未要求两端是同一个 \(\lambda\) 或同 \(v\) 的自配；内积仍包含全 \(v\) 的实际相位，平方展开含全 \(v,v'\)。两个不同实源可各得到同界，交四矩可用一次 Schatten Cauchy。数界独立用
\(-.064335+(.200060-.149950)/2=-.039280\)，以及
\(.200060+.248100-.149950-.259950=.038260\)。其和是 \(-.001020\)，指带**两次**原行权的四阶量，不是原方差本身的幂。

特别地对任意一个完整行空间上的 Hilbert–Schmidt 测试 \(T\)，
\[
 |{\rm tr}(T{\bf B}{\bf B}^*)|\lesssim
                  A^{-.000510+o(1)}\|T\|_{\rm HS};\qquad
 {\rm tr}(\Pi{\bf B}^*{\bf B})\lesssim M A^{-.039280+o(1)}
 \quad(\Pi\text{ 为秩 }M\text{ 的正交投影}).                               \tag{1465′}
\]
不能把行/列恒等在此当作有界 HS，也不能把所有斜率相干的原输入 \({\bf 1}\) 写成单位列而不付 \(\|{\bf1}\|^2=\xi-1\)。全部一阶斜率自迹 (1463′) 仍只到正幂，完整原一阶普通有号项仍开。本稿只直接控制真正的整四阶相关、任一个单位列及上述规范的测试。
