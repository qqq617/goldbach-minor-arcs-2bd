# Positive dyadic filters and exact Fricke companions

These comparisons start with the original true input at Codex baseline `5cde371d`. For PQ a positive Chebyshev weight in the true unramified Hecke operator at 2 pays the entire λ₂≤1.9570 side in one parent. A different joint configuration pays real |t|≥.550 or λ₂≤1.920 in one comparison. Neither result is intersected with the preceding .293 comparison.

For PQR the genuine Fricke companion has a controlled signed difference from its opposite-sign spectral part, not a bound on their sum. The difference is controlled in the compact comparison and, with the stated parameter choices, in a long positive Abel comparison. Actual Hecke transforms of the companion require shrinking the seed height as its frequency changes; three choices are kept separate. In the joint .80/1.50 comparison the low remaining signed sum can be reduced to either one of its full-Fricke sign contributions. Neither contribution has been shown small. In a different PQR entry, the original two right semiprime weights survive to a once-only Cauchy step, allowing the four-left-prime spherical comparisons before rowwise absolute values; this does not replace the six-prime adversarial comparison.

For I-56 of the First Box the new positive spherical comparison starts before the rowwise absolute value. For the true half-prime left objects it pays regular |t|≥.350, true heavily shared origins, and the full continuous contribution. The remaining low reflection-even spectrum is still open and only the eight-distinct case has the additional positive full-Fricke restriction. A different full-axis comparison replaces its surviving output by a true signed central L-value moment, removing negative full Fricke also on shared rows and all negative added-prime old directions. Its high-parameter threshold is .480, not an intersection with the .350 comparison.

Sibling coordination: the reviewed counterpart HEAD [`7cd35cba`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/7cd35cba0c7c807f4022049e25c00a8a69e2e0a8) is unchanged. The preceding spherical comparisons are in [`f105fdc9`](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f105fdc94b23a584e802d1ab530d6250a9abea72/collab/dot/2026-12-19-spherical-parents-and-full-high-parameters.md). None of the withdrawn full-right or #531 T56° claims is used. No frozen theorem or Lean closure is claimed.

---

## ellrawleftsphericaldyadic

# 一份对所有真级相容的非拱 Hecke 正母：固定偶数 A 时只余靠近 +2 的二进谱边（不是两端）

对象是 ellrawleftsphericalparent、ellrawleftsphericalshared 的真 [#517 §2(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 一次量，仍未对两个右素逐行取绝对。沿同一原 \(a_z\)（可复），分色真 \(u,d\asymp N,\ u-d=g\ell,\ e=jg,\ 0<|j|\asymp J\le H,\ x_z=e/(ud),\ g\asymp G\le F,\ (A,ud)=1\)，右素 \(r,s\asymp S\)，全部实际孔保持。对任一指定充分大偶数 \(A\) 构造下列**任选其一**的完整正平方上包：

* **纯二进版：**四异反射偶、全 Fricke 正 Maaß 中，\(\lambda_f(2)\le1.9570\) 的全部带号量（包括所有负 \(\lambda_f(2)\)、整个无界通常拱谱及可能的互补谱）均有净幂省。
* **联合版：**在同一份原父及同一固定权，真四异的所有实 \(|t_f|\ge.550\)，**或** \(\lambda_f(2)\le1.920\)（实/互补），其并集均有净幂省。只余真 \(\lambda_f(\Delta)<.5525,\ \lambda_f(2)>1.920\) 的偶正 Maaß，未证它们的总和小。

两版共享、连续及本原字面零全部以各自同母重付；没有把上稿 \(.293\) 的谱阈与本稿交。这里 \(\lambda_f(2)\) 是通常归一 \(T_2\) 特征值，而非 Laplacian 谱参。2 可以且实际必定整除 \(A\)，**没有对 \(A\) 平均或去其 2-adic 因子**。

## 1. 一组只在正平方之后共用的仿射提升

先逐原光滑模式履行 ellrawleftsphericalheat §1 的小球相位恢复、同一原着色与 Cauchy。记 \(\sigma\asymp1,\ V=\sigma W,\ h_z(\sigma)=h(\log\sigma-\log(u/d))\)，及 \(\Phi_\sigma(V)\ge0\) 为该稿 (2) 的**完整** \(R\ge1,s\in\mathbb Z\) 平方之和（含 \(h_z\)、真实单位门 \((R,d)=(s,uR)=1\)、有限相 \(e_{uR}(Ae/(ds))\)、原实修相与共同径帽）。尚未把它按有序两臂开为带号和。取 \(\mathfrak c\) 为所有可能第一色素 \(u\) 的乘积，故奇，且每个 \(Q=\mathrm{lcm}(u,u')\) 都整除 \(\mathfrak c\)。它只用作整平移标签，不以其数值大小读约数、分部或计误差。任一 \(i\ge0\) 定正算子
\[
 (\mathcal S_i\Phi_\sigma)(V)=2^{-i/2}\!
   \sum_{\alpha d_0=2^i}\ \sum_{0\le a<d_0}
           \Phi_\sigma((\alpha V+\mathfrak c a)/d_0).                     \tag{1}
\]
\(i=0\) 就是原整正平方，对 \(\sigma\) 无改动。任一重 \(b_i\ge0,\ b_0=1\)，可以用 \(\sum_i b_i\mathcal S_i\Phi_\sigma\) 原位上包 \(\Phi_\sigma\)。不将此正比较用于已抽的有号双臂，亦不把 \(\mathfrak c a/d_0\) 放回原素盒补相。所有复位无需跨 \(\ell,g\) 重新选择系数。在下文 \(d_0,\alpha\) 只在仿射式用，不是原真素 \(d\)。

开平方后对每个实际有序对取上稿的 \(D=\mathrm{lcm}(d,d'), L=QD,\ m=AE,\ E=L(x_z-x_{z'})\)。无论共享、\(R\perp Q\) 与否，实际核仍为 \(P_{m,L}(W_D(V/Q))\)。由于 \(\mathfrak c/Q\) 是奇整数，\(a\mapsto (\mathfrak c/Q)a\) 是模 \(d_0\) 置换，而 \(P_{m,L}\circ W_D\) 是周期1的真实层 \(L\) 函数。故 (1) 在**每个自己的级**恰是标准 \(T_{2^i}\) 作用在 \(P_{m,L}\circ W_D\)。可参 [Fouvry–Kowalski–Michel §1.5, (2.2)](https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/twists.pdf#page=13) 的归一；所有 \(L\) 为奇平方自由，故无例外坏层。正 \(T_{2^i}\) 的实归一与同一球面方向的 Hecke 关系为
\[
 T_{2^i}=V_i(T_2),\quad V_i(x)=U_i(x/2),\quad
 V_0=1,\quad V_1=x,\quad V_{i+1}=xV_i-V_{i-1}.                         \tag{2}
\]
亦可直接从 (1) 普通周期版复合 \(T_2\) 看：把 \(\alpha,d_0\) 各乘2的两支按分子奇偶分解，重复的较低级恰 \(T_{2^{i-1}}\)。这些算子与 \(\Delta\)、实反射及部分/全 Atkin 相容：在相应同时本征基上，特别 \(f\circ W_D=w_D f\)，作用后仍只是同一 \(T_2\) 本征值的多项式。任一 \(W\) 的 \(R,s\) 本原椭圆点 \(O(S^2)\)，不看其巨大水平中心，见 sphericalheat §2；故有限仿射和与球面积分可以先在几何、再在每真层的普通谱定理换序。之后才按谱标量估计，不按上界 \(2^{i/2}\) 再收费四异。

## 2. 一个常系数确实够大、各提升系数都非负的多项式

记 \(\vartheta_0=7/64,\ B=2\cosh(\vartheta_0\log2)=2.0057503603\ldots,\ B_{\rm triv}=3/\sqrt2\)。四异或共享任一 cusp 均有 \(|\lambda_f(2)|\le B\)：由主特征未分歧 Satake 参数 \(\{a,a^{-1}\}\) 在单位圆或实互逆，结合 [Kim–Sarnak 界的该归一](https://ems.press/content/serial-article-files/43365#page=2)。连续的平方自由主特征谱在2处均为 \(2^{it}+2^{-it}\) 的本征方向（低层复制同值），模 \(\le2\)；常函数本征值 \(B_{\rm triv}\)。

固定本文两种实数 \(b<2\) 之一，置 \(d_b=(B+b)/2,\ c_b=(B-b)/2,\ a_b=d_b/2<1\)，以 \(2m=\eta\log A+O(1)\)，\(m\) 正整数。取
\[
 P(x)= V_m((x+c_b)/a_b)^2=\sum_{i=0}^{2m} v_i V_i(x),\qquad
 \gamma(x)=\operatorname{arcosh}\max\{1,(x+c_b)/d_b\}\quad(x\ge-B).
                                                                            \tag{3}
\]
全部 \(v_i\ge0\)，不是因为 \(P\) 点态为正就推算子系数为正。实证：以 \(w=z/a_b\)，一份未平方的生成函数为
\[
 \sum_{n\ge0} V_n((x+c_b)/a_b)z^n
 =\sum_{\ell\ge0}\big(c_bw+(1-a_b^2)w^2\big)^\ell
            \Big(\sum_{r\ge0}V_r(x)w^r\Big)^{\ell+1}.
\]
逐次数有限，且 \(V_iV_j=\sum_{l=0}^{\min(i,j)}V_{i+j-2l}\)，故各系数非负，最后平方也一样。由半圆测度 \(d\mu_0=(2\pi)^{-1}\sqrt{4-x^2}\,dx,\ -2\le x\le2\) 上第二类 Chebyshev 的正交，
\(v_0=\int P(x)d\mu_0\gg_b (1+m)^{-3/2}\exp(2m\gamma(2))\)：只取 \(2-1/m\le x\le2\)，此处 \(x>b\) 时 \(V_m((x+c_b)/a_b)=\sinh((m+1)\gamma(x))/\sinh\gamma(x)\)，\(\gamma(2)-\gamma(x)\ll_b 1/m\)。这是代数恒等基系数，不是假设实际 Hecke 谱具有半圆分布。用 (1) 取 \(b_i=v_i/v_0\)，恒等系数严格为1；其谱及几何总质量分别真为
\[
 M_2(x)=P(x)/v_0\ll_b (1+m)^{O(1)}
        \exp\{2m[\gamma(x)-\gamma(2)]\},\qquad M_2(B_{\rm triv}).         \tag{4}
\]
用 \(V_m(2\cos\theta)=\sin((m+1)\theta)/\sin\theta\) 对整个 \([-B,b]\) 包括端点给 \(|V_m|\le m+1\)，不排负大 Satake 或零。\(M_2(B_{\rm triv})\) 是 (1) 对常函数的实际结果，\(M_2(2)\) 只软；后者亦可从 (1) 作用于 \(\sqrt{\Im V}\) 时每 \(i\) 恰给 \(i+1\) 次原值读出。整个归一 \(v_0\) 都在原 \(N^{-4}S^{-2}\) 的真平方上，不能将此权当给予输入 \(j\) 的概率。

## 3. 互补四异的两份真加权谱筛

几何先用 (1) 的和**同一** \(W\) 径积分，再用 §1 等式，逐形式只乘 \(M_2(\lambda_f(2))\,H_\infty(t_f)\)；\(H_\infty\) 是此处选用的普通曲率−1球面变换。原负全 Fricke 与奇反射在真 \(\sigma\) 全频积分的零仍精确，每个形式只多一个常标量。幺常函数在 \(E\ne0\) 仍零。共享非零、实连续和定量四异通常参数的帽见 sphericalshared (4)–(7)、sphericalheat §4；共享字面零每 \(u,d\) 仅 \(O(JA^{o(1)})\) 对，用本原椭圆对任一仿射后 \(V\) 一致上包，故只付 \((J/N^2)H_\infty(i/2)M_2(B_{\rm triv})\)。完整连续只多软的 \(M_2(x)\), \(|x|\le2\)。若另单校几何 \(k=0\)，真水平积分宽以 \(\sqrt{\Im V}\) 伸缩，经对应的 \(M_2(2)\) 及基径的真 \(H_\infty(0)\) 仍软，\(\log\Im V\) 的额外变化为 \(O(m)\)，不含 \(\log\mathfrak c\)。不从这一校准另扣谱成本。

这里补全四异互补，而非偷用仅在 real \(t\) 写出的结论。每实际 \(L\asymp N^4,\ Q\asymp N^2,\ (A E,L)=1\)；真固定四素的 \(|E|\asymp Y\) 记录为 \(\Gamma(E)\)，\(\|\Gamma\|_2\lesssim J\)，且 \(Y\lesssim LS^2/A\)。出端 \(|k|\asymp K\)，原帽支 \(K\lesssim Q\) 外有快尾。\(t=i\vartheta,\ 0<\vartheta\le7/64\) 两处真小 Bessel 的成本至多 \((1+LS^2/(A Y))^\vartheta(1+Q/K)^\vartheta\)，共同实模式见 sphericalshared §2，不另给各 \(f\) 任意 \(k\)-表。

在 \((k,L)=1\) 的完整和，仍按 sphericalheat (6) 的真 \((4,2,4)\)：\(\lambda_f(A/\delta)\) 第四范、\(\sum_{E:\delta\mid E}\Gamma(E)\lambda_f(|E|/\delta)\) 第二范、\(\sum_k b_k\lambda_f(|k|)\) 第四范，于 \(\omega_f=|\rho_f(1)|^2/\cosh(\pi t_f)\) 同一张谱。第一范只需固定 \((A/\delta)^2/d^2\) 的 [Pascadi Lemma G, (3.28)](https://arxiv.org/pdf/2404.04239#page=17)，\(A/L<1\)。第二范以 [Lemma I, (3.29)](https://arxiv.org/pdf/2404.04239#page=18) 的真无模带，在平方加 \(X_E^{2\vartheta_f}\)，\(X_E=\max(1,cL/Y)\)。第三范开平方以 Hecke 乘积聚 \(k_1k_2/d^2\)，合系数二范 \(\lesssim K\)（每实际 \(d\mid k_1,k_2\) 范 \(\lesssim K/d\)），再在该**第四范被积式**加 \(X_K^{2\vartheta_f}\)，\(X_K=\max(1,cL/K^2)\)；均在自己的实际 \(\infty,\infty\) 层，\(c>0\) 固定足小，最小此处模 \(L\)，\(X=1\) 时直接 Lemma H。这样只交付
\(X_E^\vartheta X_K^{\vartheta/2}\)，恰足覆盖 Bessel 后还余
\[
 (S^2/A)^\vartheta A^{o(1)}.
                                                                            \tag{5}
\]
因 \(Q\asymp\sqrt L\)，不是误将两份全权用于同一端。可分 \(K>Q\) 为指数外尾，其显出的固定幂 \(K/Q\) 在原帽回收。三臂给未乘 (5) 的每组 \(\ll S\sqrt L\,J\)。\(\rho_f(1)=0\) 的复制在好端入系数本来零。

若 \((k,L)>1\) 则实库存 \(O(K/N)\) 且 \(K\ll N\) 时为空；不替旧向量分坏 \(k\)。以 \(A^{7/64}\) 付真好位 \(\lambda_f(A/\delta)\)，对 \(E\) 和真实的 \(\rho_f(k)\) 各作一次二范，分别以 \(X_E=\max(1,cL/Y),\ X'_K=\max(1,cL/K)\) 支付两 Bessel，留显式税 \(A^{7/64}/\sqrt N\)，不再索取 (5) 的额外小幂。合四素实际至多 \(N^4\) 组并除原 \(N^4S^2\)，故四异无窗的统一平方标尺 \(N^2 J/S\)，real 配 \((1+|t|)^C\) 由固定时间热步收全无界尾；互补好/坏 \(k\) 分别有 (5) 或 \(A^{7/64}/\sqrt N\)。不需要在层、谱、\(A\) 或 λ 之间假均匀；即使 \(2\mid A\) 也未把 \(\lambda_f(A/\delta)\) 当作独立于 \(\lambda_f(2)\)。

## 4. 同一母成本与留余

纯二进取 \(b=1.9570,\ \eta=1.8700\)，\(H_\infty\) 为仅固定时间1的热核按原点归一。在原 16 角 \(n=\log_A N,\ s=\log_A S,\ h=\log_A H\) 有 \(\max(2n+h-s)=.387192\)，\(\max(h-2n)=-.380438\)，\(\max(n/2+h-s)=-.025755\)。由 (3),(4) 取
\[
 \mu_2=\eta[\gamma(B_{\rm triv})-\gamma(2)],\
 U_2=\eta[\gamma(B)-\gamma(2)],\quad Z_2=\eta\gamma(2).
\]
数值分别 \(.36752989,.02508796,.38888855\)（保守尾数）。常几何 \((J/N^2)A^{\mu_2}\) 最坏 \(-.0129081\)，共享单素的通常及互补好 \(k\) 最坏 \(-.0006670\)，互补坏 \(k\) 最坏 \(-.0289410\)。这里采用前稿共享好 \(k\) 的 \((NS^2/A)^\vartheta\le1\)，双共非零更小。四异所述全部 \(\lambda_f(2)\le b\) 的通常参数/互补好均 \(.387192-Z_2<-.0016965\)，坏 \(k\) 更小。所有支可保 \(-.00060+o(1)\)。

联合取 \(b=1.9200,\ \eta=1.3900\)，**在 (1) 同一套正平方内**取 ellrawleftsphericalabel (3),(4) 的正径核（含固定时间1热步），拱阈 \(a_0=.550,\ \mathcal R=.745\log A\)。其真实额外质量 \(\mu_\infty=.745(\sqrt{a_0^2+1/4}-a_0)\)，实 \(|t|\ge a_0\) 压 \(.745a_0\)，互补增 \(\chi(\vartheta)=.745(\sqrt{a_0^2+\vartheta^2}-a_0)\)。各成本依次为
\[
\begin{array}{c|c}
\text{真分量}& \text{最坏 PQ 指数}\\ \hline
 h-2n+\mu_2+\mu_\infty&-.00765766\\
 n/2+h-s+U_2+\max_{0\le\vartheta\le7/64}
       [\chi(\vartheta)+(n+2s-1)\vartheta]&-.01016371\\
 n/2+h-s+U_2+7/64-n/2+\chi(7/64)&-.03213574\\
 2n+h-s+U_2-.745a_0\quad(\text{四异全部实高})&-.00868832\\
 2n+h-s-Z_2+\max [\chi(\vartheta)+(2s-1)\vartheta]
       \quad(\text{四异低二进含通常/互补好 }k)&-.00832424\\
 2n+h-s-Z_2+7/64-n/2+\chi(7/64)
       \quad(\text{同一低二进互补坏 }k)&-.02857465 .
\end{array}                                                               \tag{6}
\]
两处 \(\vartheta\) 上界按凸函数在0与 \(7/64\) 取大。高实全谱先合完整，低二进只取所余真实谱，不重复领取。双共非零和连续的旧负幂余量更大。可统一保 \(-.00760+o(1)\)。剩余的四异 \(\epsilon_f=w_L(f)=+1,\lambda_f(2)>1.920,\lambda_f(\Delta)<.5525\) 留完整同一个 \(H_\infty(t_f)M_2(\lambda_f(2))\) 与原 \(a_z\bar a_{z'}\) 的真有号轴周期，未证净省。两个数并非声称这些形式不存在、不宣称任一固定 \(k\) 窗有上述对称，也不将此结果改写成旧无滤波谱的估计。

---

## rawsixunmarkedsphericalfrickecompanion

# 未卷积六素球面的全 Fricke 伴差：同一原短有理点评，另一部分除子几何有幂省

取 sphericalswap §§1–3 的**原未卷积**正父；\(t=rb\asymp S,\ s=pq,\ s'=p'q'\asymp S,\ T=ss',\ L=tT,\ D=js'-j's,\ m_{\rm sp}=-AD,\ 0<|j|,|j'|\asymp J\le H,\ (j,s)=(j',s')=1\)。各真素不除同一 \(A\)，\(t\) 与两内端互素。\(1\le k\asymp G\lesssim F\) 是原外短 \(g\)，\((k,tT)=1\)，取同一 \(b_k,\delta=\pm1,\ \alpha_\delta\equiv-\delta\bar t(k),\ \zeta_\delta=\alpha_\delta/k+i\sigma/(tk)\)，\(k=1\) 时 \(\alpha=0\)。原 \(B_k=N^2/k,\ \mathcal N=(G/F)/(N^2S^3),\ A JG\lesssim N^2S^2\)。固定同一原实分离模与两张有界内源、光滑短 \(j\) 帽（对方可与自己相同）；所有统一实模费用由快衰包合回。原 \(\mathsf P_{m,L,k}\) 的 seed 为 \(b^2(1/(LB_k y))e(mx)\)。本稿换**部分除子但不换点评**：
\[
 \mathscr F=\mathcal N\!\sum_{t,k,\delta,s,s',j,j'} b_k\beta_sf_j
       \overline{\beta'_{s'}f'_{j'}}\int h(\sigma)
       \mathsf P_{-AD,L,k}(W_t\zeta_\delta)\,d\sigma/\sigma .            \tag{1}
\]
这不是 sphericalswap (6) 在新点评 \(+\delta\bar T/k+i/(\sigma T k)\) 的 \(W_t\)，亦不称 (1) 为原一次量的正上包。以下估计同时适用于完整 (1) 和其四异原权，后一结论**不**靠有号子图单调：对每种内素颜色独立随机红蓝划分，左 \(p,q\) 取红，右 \(p',q'\) 取蓝，任一四异有序对的保留概率 \(1/16\)，其余为零。每个固定划分给两张分离的有界原内源；以下的真正左右 Cauchy 允许它们不同。若实际每端两素取自一池，亦以单池各素独立着红蓝得到同一 \(1/16\)。四异的因子是固定常数，且重新打开每张正平方后**本侧的所有共享**都须重付。

## 1. 短整数图与准确实相

用 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4) 的无平移 \(W_t\) 下行 \(\sqrt t(TU,z)\)，\(U>0,\ (U,t)=1,\ (z,TU)=1\)。上行的整系数 \(\alpha_1\equiv(tz)^{-1}(TU)\)，\(\gamma\zeta=\alpha_1/(TU)-[tTU(TU\zeta+z)]^{-1}\)。写
\[
 h_0=(t\alpha_\delta+\delta)/k,\quad w=tz+TU h_0,\quad
 n=t(kz+TU\alpha_\delta)=kw-\delta TU,\quad
 U_0=N/\sqrt S,\quad X=N S^{3/2}.
\]
原 kernel 的一项正好为
\[
 b^2\!\left({n^2+(TU\sigma)^2\over tT\sigma N^2}\right)
 e_{TU}(-AD/w)\ e\!\left({AkD n\over TU[n^2+(TU\sigma)^2]}\right).
                                                                         \tag{2}
\]
\(U\lesssim U_0,\ |n|\lesssim X,\ U_0X=N^2S\)，且 \(U_0\) 比最小一枚内外素小一固定幂。\(w\) 为 \(TU\) 单位；\(n=0\) 将迫 \(k\mid U,\ T\mid w\)，不可能。给 \(k,U,t,T\)，用 \(n\equiv0(t),\ k\mid n+\delta TU,\ ((n+\delta TU)/k,TU)=1\) 替换 \(z\) 是字面双射：\(w=(n+\delta TU)/k\equiv TU h_0(t)\)，故还回原整 \(z\)。没有假 \((k,U)=1\)。

令 \(d=(k,U),\ k=d k_1,\ U=d U_1\)，并取 \(P=\prod_{\rho\mid k}\rho^{v_\rho(U)}\)（含全部真幂），\(u=U/P,\ Q_g=T u,\ n=d m\)。\((kP,Q_g)=1,\ (m,Q_g)=1,\ t\mid m,\ (U_1,k_1)=1\)。每个 \(m\ne0\) 决定 \(T\pmod{k_1}\)，若非单位则空；在 \(T=\rho\bmod k\) 的单位类仅 \(O(d)\) 个可能。给此 \(\rho\)，
\[
       w_\rho=(m+\delta\rho U_1)/k_1\pmod P
\]
良定：改 \(\rho\) 一个 \(k\) 只改变 \(w_\rho\) 一个 \(\delta U\)。原门还须 \(w_\rho\in U_P\)。在真有向对上有限相由 CRT 恰分
\[
       e_{Q_g}(-A k_1 D/(P m))\, e_P(-A D/(T u w_\rho)).               \tag{3}
\]
此处只用 \((P m,Q_g)=1\)，并未要求 \((P,m)=1\)。第二项逐钟是 \(e_P(-Aj/(s u w_\rho))\) 乘另一钟共轭。模1相恒1。

## 2. 先控制实相，再使用真乘性余类平方

若 \(U\ge c U_0\)，取固定小 \(c>0\)，则 (2) 的实相模参数及其真实归一变量的固定阶导数 \(\ll_c1\)，因为 \(A kJ/(U_0 X S)\ll1\) 且 \(TU\gg X\)。保留 (3) 第一项，逐端拆为 \(e_{su}(-A k_1 j/(P m))\) 与另一共轭。若 \(U<c U_0\)，径帽在 \(\sigma\asymp1\) 强迫 \(|n|\asymp X\)。**先**对 (3) 第一项互反至 \(P m\)（\(m\) 有号），得到 \(e_{P m}(A k_1D/Q_g)e(-AkD/(nTU))\)。与 (2) 相合只剩
\[
 e\!\left(-{AkD\over nTU}{(TU\sigma)^2\over n^2+(TU\sigma)^2}\right);
\]
此相的每个归一实模导数 \(\ll U/U_0\)，原有限部分在 \(P m\) 仍可逐钟拆为 \(e_{P m}(A k_1j/(su))\)。这一步不能丢掉原 \(U\ll U_0\) 时的 \(U_0/U\) 大实相。在两区分别对径帽及现已小的实相作紧光滑 Fourier 分离（\(n/X,t/S,s/S,s'/S,j/J,j'/J,\sigma,k/G,U/U_0\)，必要时先分常个符号壳）。归一导数在小 \(U\) 区直到 \(U/U_0\to0\) 都有界；外标量有共同可积包，两内钟变为有界、各自只依本端 \(s,j\) 的固定系数。原 \((s,t)=1\) 及 \((s',t)=1\) 在 \((m,ss')=1,\ t\mid m\) 上自动保留。

在每个 \(m,k,U,t,\rho\) 内用单位角色正交表示 \(ss'=\rho(k)\) 的门。其系数 \(\bar\chi(\rho)/\varphi(k)\)，两内钟的 \(\chi(s)\) 与 \(\chi(s')\)（右侧共轭时用 \(\bar\chi\)）。对 \(\chi\) 取模、两端一次 Cauchy 后用完整 \(\chi\) 正交，得到两端各自的**正**上包
\[
  \sum_{\gamma(k)^*}\left|\sum_{s=\gamma(k),j}^{(s,m)=1}
                         c_{s,j}\,e_P(-Aj/(su w_\rho))\,\mathcal E_{s,j}(m)
                 \right|^2 ,
\]
大/小 \(U\) 区的 \(\mathcal E\) 分别是上段的 \(su\) 相或 \(P m\) 相。仅在这些正表内合除真实 \(t\mid m\)（非零 \(m\) 真除数软重），以 \(d\sum_{\omega\in U_P}\) 替代 \(O(d)\) 种实际 \(w_\rho\) 并去相应 \(m\) 门。不同 \(\omega\) 各自固定后，\(e_P(-Aj/(su\omega))\) 不随 \(m\)。这一步总票至多 \(dP\)，下面按 \(U\) 平均，绝不点态宣称 \(dP\) 软。一般原模式在 \(t,m\) 上的分离标量只在真正平方外，故不污染共同的 \(c_{s,j}\)。

开一侧正平方后只余 \(s=s'\bmod k\)。令 \(b_0=(s,s'),\ Q=(T/b_0)u,\ H_0=D/b_0\)，此处 \(s',j'\) 是同一正表中第二个指标，不再要求异色。大 \(U\) 成为 \(e_Q(-A k_1 H_0/(P m))\)。小 \(U\) 于**开方后**对这一对从 \(P m\) 互反回来，亦得到同一模 \(Q\)，但乘实相 \(e(AkD/(nTU))\)，在 \(|m|\asymp X/d\) 上总变差 \(O(1+U_0/U)\)。也可先在模 \(P m\) 以 \(D/b_0\) 及 \(T/b_0\) 约分，因 \(b_0\perp Pm\)。此单一变差不会再在两钟分别花一次。由 \((P k_1,Q)=1,\ (m,Q)=1,\ (A,T/b_0)=1\)，当 \(H_0\ne0\)，
\[
 (AH_0,Q)=(AH_0,u)(H_0,T/b_0),\qquad (H_0,T/b_0)\le b_0.
\]
最后不等式用真实 \((j,s)=(j',s')=1\)：任何一端独占的素不能除 \(H_0\)。不能按一般四异零化本侧共享。

## 3. 复合好模的完整均值与低 \(U\) 的误差分账

在 \((m,Q)=1\) 的完整周期上先扣准确均值 \(c_Q(-A k_1 H_0\bar P)/Q\)（非单位处补零）。任一未满周期该**零均**函数的前缀和，由加性 Fourier 完成与复合模 Kloosterman 的 Weil 界，
\(\lesssim\sqrt{Q(AH_0,Q)}\)；整个周期严格零。部分求和只给这个余项 \(1+U_0/U\)，均值项按实相模一乘实人数 \(O(X/d)\)。小 \(U\) 的 \(|n|\asymp X\) 真窗、较大 \(U\) 的 \(0<|n|\lesssim X\) 真窗可用整区间/统一光滑壳，均值不用重复付实变差。因此每个真非零 \(H_0\) 的余项
\[
       \lesssim (1+U_0/U) S \sqrt{u(AH_0,u)}.                           \tag{4}
\]
定 \(k,P,s,s',j,j'\) 后 \(d=(k,P)\)。按真正非零 \(AH_0\) 的除数，在 \(u\le C U_0/P\) 各壳有
\(\sum(1+U_0/(Pu))\sqrt{u(AH_0,u)}\lesssim(U_0/P)^{3/2}\)：把根 gcd 用 \(\sum_{\ell\mid (u,AH_0)}\sqrt\ell\)，每壳只合真实 \(\ell\) 倍数（\(\ell\le2\,\text{壳长}\)）。连 \(dP\) 及 (4)，新税 \(d/\sqrt P\le\sqrt k\)。每 \(k\) 的 \(P\le C U_0\) 均只含 \(k\) 的素，只有 \(A^{o(1)}\) 种：对固定 \(\epsilon>0\) 用 \(U_0^\epsilon\prod_{\rho\mid k}(1-\rho^{-\epsilon})^{-1}\)，有限小素移出、其余据 \(\omega(k)\ll\log A/\log\log A\)。原 \(s=s'(k)\) 的有序对至多 \(S(1+S/k)\ll S^2/k\)，\(j,j'\) 至多 \(O(J^2)\)。把 (4) 合回 **\(\mathcal N\)**，得
\[
     (G/F)\frac{J^2 U_0^{3/2}\sqrt G}{N^2} A^{o(1)}.                   \tag{5}
\]

\(H_0=0\) 要求两个真实既约分数 \(j/s=j'/s'\)，故 \(s=s',j=j'\)。仅 \(O(SJ)\) 个；用 \(dP\cdot (X/d)\cdot (U_0/P)\) 得 \(XU_0\)，合 \(G\) 个 \(k\) 并还 \(\mathcal N\)，为 \((G/F)GJ/S\)。非零的均值按
\[
 dP(X/d)\!\sum_{u\le C U_0/P}\!\frac{(AH_0,u)}u
 \lesssim P X\lesssim U_0 X ,
\]
还另乘 \((H_0,T/b_0)/(T/b_0)\)，此栏可不靠 \(s=s'(k)\)。四异每组为 \(1/T\)，总 \(\ll J^2\)；共单一 \(p\) 有 \(O(S^2/P_i)\) 组，\(P_i\asymp p\)，每组 \(\ll P_i^2/S^2\)，总 \(\ll P_iJ^2\)；同 \(s\) 异 \(j\) 时 \(\sum_{j\ne j'}(j-j',s)\lesssim J^2\)，从各 \(d_0\mid s\) 的**非零** \(d_0\) 倍数计，故总 \(\lesssim J^2\)。取 \(E_+\) 两内素最大尺度。整几何
\[
 |\mathscr F|,\ |\mathscr F_{\rm four\ distinct}|
 \ \lesssim\ (G/F)\left[\frac{J^2 U_0^{3/2}\sqrt G}{N^2}
                   +\frac{GJ}{S}+\frac{G(1+E_+)J^2}{S^2}\right] A^{o(1)}.
                                                                         \tag{6}
\]
PQR 真十六角 \(\nu=.275278,.275298;\pi=.499572,.499592;
\eta=.061686,.061706;\ j_0=.166050,\pi/3;\ s_0=\pi-j_0,\ h=\nu+s_0+\pi+\eta-1,\ f=\nu-j_0-\eta\)。在 \(G=F,J=H\) 三项最高指数依次
\(-.0237585,-.115862,-.111774\)。\(U_0\) 与任一小素差至少 .05751。即使 \(G=1\) 亦无从零频读除数。

## 4. 伴差在谱上的确切意义

四异时 \(T,t,L\) 平方自由。部分 Fricke \(W_t\) 代 \(W_T\) 对逐个同时对角的真实 cusp eigenfunction 只多真实全 Fricke 符号 \(w_L\)；同一 \(\zeta_\delta\) 和两份相同 \(b_k,h(\sigma)\) 保留。故反射奇仍消，球面无 hol、常本征在 \(D\ne0\) 时不给量。连续**要在伴页重做**：sphericalswap (5) 的入端仍
\(\sqrt{B_k}(m_{\rm sp},v)/\sqrt v\)，\(v\mid L\)；出端非零波为 \(\sqrt{tG}/\sqrt{Lv^*}\)，但 \(v^*=vt/(v,t)^2,\ vv^*=t(v,T)^2\)。所以每组非零波 \(\lesssim N(D,t)/(\sqrt{Tt}(v,T))\)，常/散射项仍 \(\lesssim N\sqrt{(D,t)}/(G\sqrt t)\)。先固真实四内标签及 \(j,j'\)，真正非零 \(D\) 给 \(\sum_{t\asymp S}(D,t)\lesssim S\)，包含两种真单素及双素重合，不假虚单位。合全部并还 \(\mathcal N\) 分别至多 \((G/F)GJ^2/(NS^{3/2})\)、\((G/F)J^2/(N\sqrt S)\)，真角 −.387793、−.101793。

若 \(\mathscr C_\pm\) 表原未卷积 sphericalswap (2) 四异、反射偶、全 Fricke 为 \(\pm\) 的**实际带号**离散贡献（含真旧层和可能的互补），则
\[
        |\mathscr C_+-\mathscr C_-|\lesssim (G/F)A^{-.0235}.
                                                                         \tag{7}
\]
原正父的四异离散和是 \(\mathscr C_++\mathscr C_-\) 而不是 (7)。此小差仅给原和可写为两倍任一有号分量加误差；没有逐项正性、没有证明任一符号本身小，也没有给可独立替换原父的正谱投影。这个计算在固定紧 \(\sigma,b\) 上进行，不移植到半径 \(\mathcal R\asymp\log A\) 的 sphericalabel，也不改先前不同父的 63/64。

---

## rawsixunmarkedsphericalfrickeabel

# 原六素正 Abel 球上的全 Fricke 差：完整半径的真实两座标，及同一低谱窗中的带号对称

沿 sphericalabel (1)–(7) 的原充分正父与 sphericalfrickecompanion (1)–(7) 的**同点另一部分除子**。本稿真的在长径核上重算伴几何，不把紧球伴差点估乘一个旧衰减。\(t=rb\asymp S,\ s,s'\asymp S\) 各为真有色半素，\(T=ss',\ L=tT,\ D=js'-j's,\ m_{\rm sp}=-AD,\ (A,tT)=(t,T)=1,\ (j,s)=(j',s')=1\)。原 \(k=g\asymp G\le F<\min(r,b,p,q),\ 0<|j|,|j'|\asymp J\le H,\ B_k=N^2/k,\ \mathcal N=(G/F)/(N^2S^3)\)。固定 \(\delta=\pm1,\ \alpha\equiv-\delta\bar t(k),\ \zeta=\alpha/k+i\sigma/(tk),\ \sigma\asymp1\) 及原共同有界内权；两反射以同一原 \(b_k\) 与相同 \(\sigma\) 权合回。下面的“差”指原 \(W_T\) 谱插入 \(w_L\)，其伴几何是 **\(W_t\) 同一 \(\zeta\)**，不等于原充分父。覆盖两种窗：

* 换 Abel 参数 \(a=.612,\ R=.647\log A\)。在这**同一**新充分父，原四异 \(|\tau|\ge.612\) 可付，剩余低实及互补谱（反射偶）的全 Fricke 正负**带号差**也可付，均对全部真 \(G,J\)。因此未付原整量可化为两倍任一低实/互补的有号 Fricke 分量，不是两分量均已付。
* 原 sphericalabel 的 \(a=.502,\ R=.7885\log A\) **不改父**。当实际 \(GJ\le H\) 可作同一低窗差，留原相对 \(G/F\)；只求绝对原平方净省时 \(G^2 J\le F H\) 也够。其余满 \(G=F,J=H\) 在这份较宽球的人工对角尚为正，不能援第一条将此窗的 Fricke 差说成已证。

## 1. 把长球作用在本来的 Poincaré seed

原补相、真实小球恢复、非负空间核后的正扩照 sphericalabel §§1–2。核为 \(R^{3/2}K_R(d(i,W))\)，\(W=x+i y\) 取双曲面积，Abel 表 \(g_R=\psi*g_R^0,\ g_R^0(v)=a I_0(a\sqrt{R^2-v^2})1_{|v|\le R}/(2\sinh(aR))\)，\(\psi\) 固定光滑紧偶单调。参数 \(a\) 固定正。用双曲等距不变性，可将卷积从点评移到单个平移 seed：在 \(X_\gamma+i y_\gamma=\gamma\zeta\) 的项，提 \(e(m_{\rm sp}X_\gamma)\) 后真正积分
\[
 R^{3/2}\int K_R(d(i,x+iy))\, b^2(r/y)
       e(m_{\rm sp} y_* x/r)\ {dx\,dy\over y^2},
 \quad y_*=(L B_k)^{-1},\quad r=y_*/y_\gamma .                         \tag{1}
\]
有限真尺度、球及径帽紧支，先逐项换元，不近似以 \(\sup_W\) 乘整球质量。对于 \(W_t\) 几何的 \(\sqrt t(TU,z)\) 正下行，取
\(h_0=(t\alpha+\delta)/k,\ w=tz+TU h_0,\ n=kw-\delta TU=t(kz+TU\alpha)\)。\(n\ne0\) 因 \(k\perp T\) 且 \(w\perp TU\)；原 \(U,t\) 单位门保到真 \(t\) 计数。真实
\[
 r={n^2+(TU\sigma)^2\over tT\sigma N^2},\qquad
 Z=m_{\rm sp}y_*=-{A k\over tN^2}\,(j/s-j'/s').
\]
分 \(r\asymp Y\) 光滑二倍档。\(U\ll V=U_0\sqrt Y,\ |n|\ll M=X\sqrt Y\)，\(U_0=N/\sqrt S,\ X=NS^{3/2}\)。现在 \(U\) **可以超过任何一枚内素**，甚至较 \(S\) 大；后面不使用 \(U\perp T\)。若 \(V\) 小至无正整数，整档空。余者 \(|\log Y|\le R+O(1)\)，真整数皆多项式长。

由 companion (2),(3)，有限相在良模 \(T u\) 与坏模 \(P\) 分开，其中 \(d=(k,U),\ k=d k_1,\ U=d U_1=P u,\ P=\prod_{\rho\mid k}\rho^{v_\rho(U)},\ n=d m\)。\(P k_1\perp Tu,\ (m,Tu)=1,\ 0\ne m,\ t\mid m\)。若 \(U\ge c V\) 原良模不互反，(1) 的实 \(x\) 相与 \(X_\gamma\) 的实修正合成 \(e(Z(x-n/(TU\sigma))/r)\)；若 \(U<cV\)，\(|n|\asymp M\)，先把 \(e_{Tu}(-A k_1D/(P m))\) 互反到 \(P m\) 并保其修正，合成 \(e(Z(x+TU\sigma/n)/r)\)。这是同一相而非两份驻相收益。在各自的区间，实位移 \(x_c=n/(TU\sigma)\) 或 \(-TU\sigma/n\) 及其归一导数均 \(O(1)\)，无需把可能很大的 \(Z/Y\) 当小。

取 \(\Lambda=A kJ/(tN^2 S)>0\)，在一个外档上 \(\Lambda\asymp A GJ/(S^2N^2)\)。换 \(y=r e^\eta,\ x=x_c+(r/\Lambda)b\)。实相真正成为
\[
                e(-b S j/(J s))\,e(+b S j'/(J s')),                    \tag{2}
\]
\(b\in\mathbb R\) 对整张两钟共同，不随 \(s,j\) 另取。面积 \(dx\,dy/y^2=db\,e^{-\eta}d\eta/\Lambda\)，\(\eta\) 为固定紧窗。固定 \(b,\eta\) 后余下的平滑算术外帽需作实 Fourier 分离，不能将高 \(b\) 频导数打回 (2)；它已经分在两个内源上，后续只用其模一。

## 2. 变形后横 Fourier 的真实一范

以下给足这步统一费用，包括 \(Y\ll1\) 时的有界加法平移。写 \(F=(1+x^2+y^2)/(2y)=\cosh d(i,x+iy)\)，\(\mathcal L_R(F)=K_R(\operatorname{arcosh}F)\)。[Selberg 逆 Abel，Zagier §2](https://people.mpim-bonn.mpg.de/zagier/files/scanned/EisensteinSelberg/eisenstein-selberg-I-978-3-662-00734-1_11.pdf#page=17) 给常数倍
\[
 \mathcal L_R(F)=-C\int_F^\infty
   {(\partial_v[g_R(\operatorname{arcosh}v)])\,dv\over\sqrt{v-F}} .
\]
对任意固定 \(j\)，置 \(v=F+z\) 再求导，遂
\[
 |F^j\mathcal L_R^{(j)}(F)|
 \ll_j \int_F^\infty H_R(\log v){dv\over v\sqrt{v-F}},\qquad
 H_R(l)=\sup_{|l'-l|\le C_j}g_R^0(l') .                                 \tag{3}
\]
的确 \(v\ge2\) 时 \(v^i|\partial_v^i g_R(\operatorname{arcosh}v)|\ll_i H_R(\log v)\)，所有导数打固定 \(\psi\)，\(\operatorname{arcosh}v=\log v+O(1)\)；\(1\le v\le2\) 用 \(g_R\) 偶光滑的 Taylor 展开（取到 \(2j+4\) 阶，系数同样受其局部 \(H_R\) 控）使 \(v=1\) 处无假奇点。可在右端用自变量 \(z=v/F\ge1\) 写为 \(F^{-1/2}\int_1^\infty H_R(\log F+\log z) dz/(z\sqrt{z-1})\)，因此 \(F\) 变化常数倍时仅需再放宽 \(H_R\) 的固定邻域。

给 \(y\asymp Y,\ x=\asymp_+(Y/\Lambda_0)b+O(1)\)（正缩放在固定紧比例内、\(\Lambda_0=A GJ/(S^2N^2)\)），则 \(F\asymp[1+((Y/\Lambda_0)b)^2+Y^2]/(2Y)\)，任意固定阶外归一导数 \(\ll_j F\)。这来自 \(x_c=O(1)\) 及 \((1+|x|)|\partial_x F|\ll F,\ y|\partial_yF|\ll F\)，也适用于 \(x=0,\ Y\ll1\)。于是对所有上述紧比例取导数/上确界后再积分 \(db/\Lambda_0\)，(3) 给的费用
\[
 \ll (1+R)^{O_j(1)}Y^{-1/2}
           \sup_{|l-|\log Y||\le C'_j}g_R^0(l)=:\mathcal B_R(Y).        \tag{4}
\]
具体令 \(X_1=Yb/\Lambda_0\)，先固定 \(v\) 积分 \(dX_1/\sqrt{v-(1+X_1^2+Y^2)/(2Y)}\)，有效时恰 \(O(\sqrt Y)\)；余 \(\int_{v\ge(Y+Y^{-1})/2}H_R(\log v)dv/v\) 用正轴单调及支撑 \(R+O(1)\)，收 \(O(1+R)\) 与略宽定长邻域。\(R^{3/2}\) 亦计于多项式。\(\Lambda_0\) 很小时两相反 Jacobian 真抵，不损 \(1/\Lambda_0\)。以足够多固定阶紧 Fourier 模式分离 \(t/S,k/G,\sigma,s/S,s'/S,n/M,U/V\) 与光滑切档；由 (4) **所有**模式的绝对一范（连真实 \(b,\eta\)）至多 \(\mathcal B_R(Y)\)。外模式的 \(m,t\) 部分在真实正范外围，不会被写成依未合 \(t\) 的新钟；(2) 虽可高频，保在固定 \(b\) 的各自一端，不再对该内权求导。

## 3. 坏模多重只付一次；低径档的倒数 chirp 不收整变差

重复 companion §2 的 \(T\bmod k\) 角色平方。在给定非零 \(m\) 的真 \(k_1\) 类中，写 \(\rho=\rho_0+i k_1,\ 0\le i<d\)；实际坏余类为
\(w_\rho=w_{\rho_0}+\delta i U_1(P)\)。
因为 \((P,U_1)=P/d\)（\(U_1=(P/d)u,\ (P,u)=1\)），这些模 \(P\) 的值**互不相同**，包括 \(P=d=1\)。去 \(\bar\chi(\rho)\)、取完成的真 \(\chi\) 正交后，整平方只依 \(w_\rho=\omega\) 而不另依 \(\rho\)。故在这个正范中补所有 \(\omega\in U_P\) 仅损 \(P\)，不是旧安全上包的 \(dP\)。\(t\mid m\) 只按非零整数的除数软重；原 \((t,U)=1\) 可于此放开，原 \(s\perp t\) 已由 \(m\perp s\) 保住。要取四异父仍先给两色各作一次独立红蓝分拆，估真不同的左右完整内源，绝不从未剪有号和单调截取。

打开正平方，\(s=s'(k),\ b_0=(s,s'),\ Q=(T/b_0)u,\ H_0=D/b_0\)。尽管 \((u,T/b_0)\) 现在可不为1，仍有
\((AH_0,Q)\le(AH_0,u)(H_0,T/b_0),\quad (H_0,T/b_0)\le b_0\)。
\(P m\perp Tu\) 允许小 \(U\) 返回统一的 \(e_Q(-Ak_1H_0/(Pm))\)，另有 \(e(Ak D/(d m T U))\)。在真实 \(|m|\asymp M/d\) 的正窗，扩大成同壳固定光滑帽（只在尚未开的完整正平方扩），其归一倒数相 \(e(\lambda/(m/(M/d)))\) 有 \(|\lambda|\ll V/(U Y)\)。这个量在很小 \(Y\) 可大，不能只用一次 \(L^1\) 变差冒充够用。

对 \(H_0\ne0\)，从复合模单位逆波中先减准确的周期均值 \(c_Q(-Ak_1H_0\bar P)/Q\)。设 \(\Phi\) 光滑紧支于正或负固定非零壳。对任 \(M_1>0\)，
\[
 {M_1\over Q}\sum_{l\in\mathbb Z,\ l\ne0}
 \left|\widehat{\Phi(x)e(\lambda/x)}(M_1 l/Q)\right|
    \ll_\Phi (1+|\lambda|)^{1/2}.                                       \tag{5}
\]
在 \(|v|\le C(1+|\lambda|)\)，二阶导数给每点 \(O((1+|\lambda|)^{-1/2})\)；只算**非零** \(v=M_1 l/Q\)，故个数 \(\ll (1+|\lambda|)/(M_1/Q)\) 或空。在更远区，写相整体为大参数 \(v\) 乘归一非驻函数，\(\lambda/v\) 有界小，反复积分得 \(O_B(|v|^{-B})\)，其格和同界。周期均值扣除后所有 \(l=0(Q)\) 均零，特别没有 (5) 的字面零，且每个离散 Fourier 系数以复合 Weil 界 \(\lesssim Q^{-1/2}(AH_0,Q)^{1/2}\)。大 \(U\) 页无 chirp、可直接用未满周期的平滑或完整区间；不从 \(m=0\) 读除数。合得每对的零均费用
\[
  \lesssim S\sqrt{u(AH_0,u)}
                   \left(1+\sqrt{V/(U Y)}\right) .
\]
固定 \(k,P,H_0\ne0\)，把真实 \(u\le CV/P\) 分壳，按照 \(AH_0\ne0\) 的除数平均，\(\sum\sqrt{u(AH_0,u)}(1+\sqrt{V/(PuY)})\lesssim (V/P)^{3/2}(1+Y^{-1/2})\)。每真 \(k\) 的 \(P\) 软多（companion §3 的固定 \(\epsilon\) Rankin 计数），新 \(P\) 票还留 \(P^{-1/2}\le1\)，没有 \(\sqrt G\)。真正 \(s=s'(k)\) 有 \(O(S^2/k)\) 对，合 \(k\asymp G\) 后，一径档以上全部零均误差回原父为
\[
 \mathcal B_R(Y)\,(G/F)\frac{J^2 U_0^{3/2}}{N^2}
                   \,Y^{3/4}(1+Y^{-1/2}).                              \tag{6}
\]

字面 \(H_0=0\) 仍只有 \(s=s',j=j'\)，每 \(k\) 至多 \(S J\) 个，用 \(P(M/d)(V/P)\le M V=N^2 S Y\)，归一成本 \(\mathcal B_R(Y)(G/F)\,Y GJ/S\)。非零的 Ramanujan 均值只用原长度 \(M/d\) 不用 (5) 的 chirp 税。依 companion §3 的真 \(AH_0\) 除数均值，除内标签外每 \(k\) 共花 \(\ll M V\,(H_0,T/b_0)/(T/b_0)\)。四异免 gcd，同 \(s\) 异 \(j\) 用非零倍数。共单 \(p\)、\(s=p q,s'=p q'\) 则 \(H_0=jq'-j'q\)；固定 \(j\)，\(\rho=p\mid H_0\) 迫 \(j'\) 为唯一 \(p\) 类，故每对实际 \(s,s'\) 的 \(\sum_{j,j'}(H_0,p)\lesssim J^2+pJ\)。配 \(O(S^2/P_i)\) 对、\(1/(T/b_0)\asymp P_i/S^2\)，总均值归一至多
\(\mathcal B_R(Y)(G/F)Y\,G(J^2+E_+J)/S^2\)。该加强只需真实两个短整数的同余，不假 \(J\ge p\)。

## 4. 对整个 Abel 半径积分，不能只看原椭圆或一个谱根

对 \(\lambda\ge0\)，由 \(I_0(v)\le e^v\) 或真实一维双曲变换，
\[
  \sum_{Y=2^j}\sup_{|v-|\log Y||\le C}g_R^0(v)\,
                   e^{\lambda|\log Y|}
      \ll (1+R)^{O(1)}e^{(\sqrt{a^2+\lambda^2}-a)R}.
\]
这是对 \(\lambda v+a\sqrt{R^2-v^2}\) 真 \(|v|\le R\) 取极大值再计对数档，不是说 \(\int y^{-1}\) 成本小。结合 (4),(6) 给**完整同父的**四异伴差总几何
\[
 |\mathscr F_R^{\rm four}|\lesssim (G/F) A^{o(1)}
 \left[\frac{J^2 U_0^{3/2}}{N^2}e^{(\sqrt{a^2+1/16}-a)R}
     +\left(\frac{GJ}{S}+\frac{G(J^2+E_+J)}{S^2}\right)
                                 e^{(\sqrt{a^2+1/4}-a)R}\right].          \tag{7}
\]
两种指数不能交换：零均余波在小径侧用 (5)，\(Y^{3/4}Y^{-1/2}(1+Y^{-1/2})=Y^{1/4}+Y^{-1/4}\)；人工对角与均值则有 \(Y^{1/2}\)。真谱上 \(R^{3/2}h_R(\tau_f)\) 现与原正 Abel 父为同一个数。四异伴 Eisenstein 依 companion §4 用 \(vv^*=t(v,T)^2\)，在整个实轴 \(|h_R|\ll1\)；原连续与共内素依 sphericalabel §§1–2 的同核总质量，各不混。两母均权零无 hol，整 \(\delta=\pm\) 去反射奇。高实参数两符号的原绝对预算见 sphericalabel (6)：可插任一依固定 \(t,s,s',f\) 的有界符号 \(w_L\) 或其投影，**不得**依 \(D,n,k\) 改。全四异实 \(|\tau|\ge a\) 含两端花 \(A^{.395153+o(1)}e^{-aR}\)，互补低谱从不计为高谱余。

在 PQR 真端 \(\nu=.275278,.275298;\pi=.499572,.499592;\eta=.061686,.061706;
j_0=.166050,\pi/3,\ s_0=\pi-j_0,\ h=\nu+s_0+\pi+\eta-1,\ f=\nu-j_0-\eta\)。还原 \(G=F,J=H\) 后 (7) 的基础三指数（不计外 \(G/F\)）为至多 \(-.0475295,-.115862,\max(f+2h-2s_0,f+h+\log_A E_+-2s_0)<-.27\)。取 \(a=.612,R=.647\log A\) 两径税分别 .031763194、.115347783，真实高实谱抑制 .395964；共素总质量税亦是 .115347783，原未乘税的最坏 \(-.163404\)。故原新充分父的低实及所有互补两 Fricke 有号分量 \(\mathscr C_{R,\pm}^{\rm low}\) 满足
\[
 |\mathscr C_{R,+}^{\rm low}-\mathscr C_{R,-}^{\rm low}|
      \lesssim (G/F)A^{-.00045};
 \quad
 \mathscr S_R=\mathscr C_{R,+}^{\rm low}+\mathscr C_{R,-}^{\rm low}
                      +O((G/F)A^{-.00045}).                             \tag{8}
\]
这里 low 指 \(|\tau|<.612\) 实或互补，均四异、反射偶。取旧 \(a=.502,R=.7885\log A\)，两径税 .046368975、.162842918，高实抑制 .395827；第一项仍留 .00116，但人工对角在满 \(G,J\) 不够。若 \(GJ\le H\) 用 \(h-s_0\le-.163404\)，同式 (8) 以 .502 及保守 \(-.00045\) 在原同父成立；若只 \(G^2J\le FH\)，把 (7) 真的 \(G/F\) 合入该对角，也得绝对 \(A^{-.00045}\) 而非统一相对误差。未付的原低谱**和**可写作两倍任一有号符号分量加上述误差，不等于此差本身，更不称任一分量具有正性或已控制其相干值。

---

## rawsixunmarkedsphericalhecke

# 六素原正球的真二进筛与同球 Fricke 差：Hecke 移入 seed 时真频与真高度反缩

固定充分大正偶数 \(A\)。沿 sphericalswap、sphericalabel、sphericalfrickeabel 的同一六素原比较，仍有 \(t=rb,\ s=pq,\ s'=p'q',\ T=ss',\ L=tT,\ D=js'-j's,\ m=-AD,\ (A,tT)=(t,T)=1\)，各素奇、\(s,t\asymp S,\ k=g\asymp G\lesssim F<\min(p,q,r,b),\ J\le H\)。\(B_k=N^2/k,\ y_*=(LB_k)^{-1}\)，\(\delta=\pm,\ \alpha_\delta=-\delta\bar t(k),\ \zeta(V)=\alpha_\delta/k+V/(tk)\)（\(k=1\) 用0），原平方标尺 \(\mathcal N=(G/F)/(N^2 S^3)\)。取相同的 \(b_k\)、双反射、\(\sigma\asymp1,\ V=\sigma W\)。下面各参数组均对应**一份自己的**完整原正父，源可为任一原有界复 \(\beta_s\) 配同一真实短 \(j\) 模式。原未取 Cauchy 的外权任意有界。

纯有限筛可使整谱只余 \(\lambda_f(2)>1.880\)；另一个较弱有限阈 \(1.820\) 的父，满 \(G,J\) 还能把剩余化为两倍任一全 Fricke 符号的有号量。联合父满 \(G,J\) 给真实交集 \(\lambda_f(2)>1.50\) 且实 \(|\tau_f|<.80\) 或互补（互补也须该二进门），并可只攻其中一个全 Fricke 符号。全纯与反射奇本来没有。结论不是本征形式不存在，也不是两种全 Fricke 分量各自已付；特别不拿另一个只看拱位的 .502 阈与这里私自交。

## 1. 真正依外 \(k,t\) 的同一个正 Hecke 轨道

先照 sphericalabel §2 在原小球、原真 \(u,d,k,t\) 记录上反补实相并以共同实模式分离；所得整个 \(U,\ell\) 正平方记 \(\Phi_{k,t,\delta,\sigma}(V)\)，原 \(j\) 两孔已在该稿指定的一阶位置处理。只在这个正范之后加新非负求和。对 \(M=2^i,\ i\ge0\)，令
\[
 {\cal T}_i\Phi(V)=M^{-1/2}\sum_{a d=M}\sum_{b\bmod d}
   \Phi\!\left(\frac{a V+(a-d)t\alpha_\delta+t k b}{d}\right).
                                                                          \tag{1}
\]
这里的 \(a,d\) 只是正 Hecke 因子，不是原几何大素。每项非负，\(i=0\) 是原项。因
\(\zeta(V')=(a\zeta(V)+b)/d\)，逐有向内对开式后 (1) 真给 \(T_M(\mathsf P_{m,L,k}\circ W_T)\) 的标准 Hecke；外 \(k\) 即使偶数也无需除其 2 进单位，\(t,k,\delta\) 先于任何内标签固定。所有 \(2^i\) 及平移皆为 \(A^{O(1)}\)。定义见 [Fouvry–Kowalski–Michel, §1.5/§2](https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/twists.pdf)；\(2\nmid L\)，不论 \(2\mid A\) 几次。第0个提升前在真实小球有补偿，其他提升不用逐项反补，从未先在有号双臂加点态正项。随后同一 \(W\) 径核积分：纯二进版用 sphericalabel 的固定 \(a,R\)（例如 \(a=1,R=8\)），其非负光滑紧球核在原定小球严格正、实谱乘子快降；联合版用下指定增长的 \(a,R\)。两算子在谱上可交换，真 \(W_T\) 与 \(T_M\) 对易。真实双反射的权不随号改，原奇反射仍消。

采用 PQ ellrawleftsphericaldyadic §§1–2 的正系数构造，这里记录规范。令 \(\theta=7/64,\ B=2\cosh(\theta\log2)\)，全部尖点真未分歧 \(|\lambda_f(2)|\le B\)（Kim–Sarnak）；置 \(B_\sigma=2\cosh(\sigma\log2)\)。对固定门 \(b<2,\ c=(B-b)/2,\ d_0=(B+b)/2,\ a_0=d_0/2<1\)，令 \(V_i(x)=U_i(x/2)\)，
\[
 P(x)=V_l((x+c)/a_0)^2=\sum_{i=0}^{2l} v_i V_i(x),\quad
 2l=\eta\log A+O(1),\quad {\mathcal M}(x)=P(x)/v_0,\quad
 \gamma(x)=\operatorname{arcosh}\max(1,(x+c)/d_0).
\]
\(v_i\ge0\)：在未平方生成函数中以 \(w=z/a_0\) 展开 \(c w+(1-a_0^2) w^2\)，剩 \(1/(1-xw+w^2)\) 的幂只用正融合 \(V_i V_j=\sum_{h\le\min(i,j)}V_{i+j-2h}\)。半圆正交 \(v_0=\int_{-2}^{2}P\,\sqrt{4-x^2}dx/(2\pi)\)，取 \(2-1/l<x<2\) 得 \(v_0\gg l^{-3/2}e^{2l\gamma(2)}\)，未假垂直谱均布。因此在 (1) 合 \(v_i/v_0\) 后恒等项仍1；对 \(x\in[-B,b]\) 真实 \(|V_l|\le l+1\)，对 \(b<x\le B_{1/2}=3/\sqrt2\) 则按双曲正弦；记
\[
 Z_2=\eta\gamma(2),\quad U_2=\eta[\gamma(B)-\gamma(2)],\quad
 \mu_\sigma=\eta[\gamma(B_\sigma)-\gamma(2)] .
\]
低二进谱抑制 \(A^{-Z_2+o(1)}\)，任意 cusp 向上税 \(A^{U_2+o(1)}\)，全部连续 \(|x|\le2\) 仅软。原真 \((U,\ell)\) 在任一移后 \(V'\) 仍是本原椭圆面积 \(N^2/k\)，且原 \(j\)-Poisson 的 \(sn=X+tU b_1\ne0\) 仍从同一个 \(t\)-单位读回；中心虽换而所有变量至多固定幂。故原与任一内素共享支的物理费用照 sphericalabel (4)，只乘 (1) 真实总质量 \({\cal M}(B_{1/2})\)，联合时再乘拱总质量。\(D=0\) 含在其中。连续仍在其真实页按 \(vv^*=T(v,t)^2\) 另算；伴页则 \(vv^*=t(v,T)^2\)，两者只多实谱软乘子。这些都不许在已开四异任意有号子图中补。

## 2. 互补谱：原 \(k=g\) 圆梳、坏 \(D\) 与坏出端不能假作好 Hecke

沿 sphericalabel (5),(6)。真 \(\sum_{k\asymp G} k^{-1}\beta_k e(n\alpha_\delta/k)=b_t(n)\) 缩短到 \(|n|\lesssim tG\) 的共同实模式；只考察 \(k\) 被真正合后不随 \(k\) 的谱标量（如 \(w_L,{\cal M}(\lambda_f(2))\)）。\(\|b_t\|_2\lesssim\sqrt S,\ \|b_{t,(n,L)>1}\|_2\lesssim\sqrt{S/E_-}\)；真 \(D\) 表 \(\Gamma\) 的一般/与 \(t\) 不互素两范为 \(J\) 与 \(\sqrt{J(1+J/E_-)}\)。保 \((D,T)=1,\ (A,L)=1\)，可能 \((D,t)>1\)。原每组两 Bessel 在互补 \(\tau=i\vartheta,\ 0\le\vartheta\le7/64\) 的真额外因子，定 \(|D|\asymp Y_D,\ |n|\asymp K\)，为
\[
      (1+L N^2/(A G Y_D))^\vartheta(1+S G/K)^\vartheta.
\]
\(Y_D\lesssim S J\lesssim L N^2/(AG)\)，\(K\gg SG\) 的固定幂由原出端指数尾收；全共模分离用 \(K_\vartheta(x)\) 真积分给统一对数导数，\(\vartheta=0\) 只多对数。以下的谱筛均在同一真实层、\(\infty\) 尖点，最小正模 \(L\)，无模权 \(X=\max(1,cL/Y)\) 用固定足小 \(c\) 在 [Pascadi Cor. I (3.29)](https://arxiv.org/pdf/2404.04239#page=18) 的实际紧支，\(X=1\) 直接用 Lemma H。

* \(n\perp L\)，任意 \(D\)：真 \(\lambda(A/\beta)\) 第四范、出端好 Hecke 梳第四范、入端 \(\rho(D/\beta)\) 第二范，正如原 (6)，\(\beta\mid(A,D)\)。后两份可分别在**第四**及**第二**被积式置 \(X_{n4}^{2\vartheta},X_{D2}^{2\vartheta}\)，\(X_{n4}=\max(1,cL/K^2), X_{D2}=\max(1,cL/Y_D)\)。真第四范的 Hecke 同积按每个 \(d|(n_1,n_2)\) 合，定 \(d\) 共表二范 \(\lesssim\sum_{d|n}|b_t(n)|^2\)（非零积因数软重），再 Minkowski 合 \(d\)，每原 \(n\) 出现软多，**不用** \(b_t(n)\) 在 \(d\) 上平坦。开根实际交付 \(X_{n4}^{\vartheta/2}X_{D2}^{\vartheta}\)，不是两端都取整权。固定 \(A/\beta\) 臂仍只花 \((1+A/L)^{1/4}\)，未把 \(A\) 或其 2-adic 部分当独立样本。
* 坏 \(n\)、好 \(D\)：交换出入两臂，\(\rho(n)\) 第二范准用 \(X_{n2}=\max(1,cL/K)\)，好 \(D\) 第四范准用 \(X_{D4}=\max(1,cL/Y_D^2)\)，在 \(Y_D^2>L\) 仍须还原原 \(1+Y_D^2/L\) 大筛税。第四范都只用于真实好位可合的 Hecke；\(\rho_f(1)=0\) 的旧向量在好端即零，不除以它。
* \(n,D\) 同坏：支付 \(|\lambda(A/\beta)|\lesssim A^{7/64+o(1)}\) 后两臂均为实际 Fourier 系数，用 \(X_{n2},X_{D2}\)。原 \(D\) 坏支和原梳坏支各自的真范仍在，不冒两层都给独立概率。

前两类的 Bessel 税除以实际所得权后不超过
\((N^2 S/(A\sqrt L))^\vartheta A^{o(1)}\)；后二范者甚至是 \((N^2 S/(AL))^\vartheta\)。这由上面的真实 \(Y_D,K\) 两窗先解 \(1+\cdot\) 的主项，或保 \(K/(SG)\) 的固定幂由出端尾付，跟四异实谱同一标签/归一。PQR 全角 \(N^2 S/(A\sqrt L)\le A^{-.615+o(1)}\)。若用 \(\chi(\vartheta)=r_0(\sqrt{a^2+\vartheta^2}-a)\) 表增长拱窗的互补对数税（\(r_0=R/\log A\)），下例 \(\chi(\vartheta)\le .04\vartheta\) 因 \(0\le\vartheta\le7/64\)；固定紧球仅常数。因此四异低二进包括全部互补者，以 sphericalabel (6) 的真实三项最多 \(A^{.395153+o(1)}\) 乘 \(A^{-Z_2}\)。联合版先去整 \(|\tau|\ge a\) 的真实分量（\(.395153+U_2-a r_0\)），再对实际余谱中 \(\lambda_f(2)\le b\) 付款；两种谱投影可在同一绝对预算插任固定全 Fricke 号，不把两次付出的并集错相加为独立收益。

## 3. 谱与普通复合几何的桥：2 进转移会改变真 seed 尺度

需要同父 Fricke 差时，不能把未滤波的 companion 估计简单乘 \(\sup|{\cal M}|\)。对单个有向四异 \(D\ne0\)，先在真正 \(\mathsf P_m^\psi\) 上转移标准好位 Hecke（\(\psi(y)=b^2(y_*/y)\)，与拱乘子交换）。准确恒等式是
\[
  T_{2^i}\mathsf P_m^\psi
    =\sum_{\substack{0\le j_0\le i\\2^{j_0}\mid m}}
       2^{\,j_0-i/2}\,
       \mathsf P_{\,2^{\,i-2j_0}m}^{\,\psi(2^{\,i-2j_0}\cdot)} .         \tag{3}
\]
这里 \(j_0\) 只为本式的 2 进层，不是原频 \(j\) 或参数端点。可用自伴好 \(T_{2^i}\) 对任一测试的 Fourier 系数逐项展开验证：在重合分母 \(2^{j_0}\mid(2^i,m)\) 处新的下标 \(2^{i-2j_0}m\)，令 \(y'=2^{2j_0-i} y\) 后 \(y^{-3/2}dy=2^{j_0-i/2}(y')^{-3/2}dy'\)。这对每个 cusp/Eisenstein 的展开系数都成立，亦由先给一般测试展平 \(\infty\) 圈得到；\(m\ne0\) 不带常函数。故在普通几何计算使用 (3) 时实际姿态是 \(D\) 真门、\(m'=\lambda m,\ y_*'=y_*/\lambda,\ \lambda=2^{i-2j_0}\)，而不是只改变 \(m\) 忘了高度。**\(m'y_*'=m y_*\)**，sphericalfrickeabel 的两钟共同横 Fourier \(b S(j/s-j'/s')/J\) 完全不变。

为支付 \(j_0>i/2\) 的真降指数以及 \(2\mid U,m_{\rm row},k\) 的所有重合，以下详列整算术。\(M_* =2^{\max(0,j_0-v_2(A))}\)，原门等价 \(M_*\mid D\)，即 \(j/s=j'/s'(M_*)\)（\(s,s'\) 奇）。置 \(\lambda A=B'/C\) 为既约正分数，\(C=2^{\max(0,2j_0-i-v_2(A))}\mid M_*\)。在真实四异图未开 Cauchy 前，将 \(M_*\) 门用**完整**加性字符正交表示；固定其角色时相为两个原内端各自的单位相。红蓝拆四异照前稿，染色独立于这角色。稍后两端作 Cauchy 时，把该**概率**角色与真 \(k\) 角色都保在平方的求和测度；重开一端时同一个正交**再次迫** \(M_*\mid D_{\rm new}\)。不许以最坏角色代此平均，再去除可能的分母 \(C\)。

真 \(W_t\) 伴几何符号沿 sphericalfrickecompanion §1，\(U\) 为该处正下行整数，\(n_{\rm row}=t(kz+TU\alpha_\delta)=d m_{\rm row}\ne0,\ d=(k,U)\)。取 \(P\) 为 \(U\) 所有在 \(2k\) 之上的完整素幂乘积，\(u=U/P\) **奇**且 \((P,Tu)=1\)。\(P\) 含额外固定素 2 不增软种数，\(d\mid P\)，故 (前稿的) \(d\) 个可能 \(w_\rho(P)\) 仍逐一互异，只付 \(P\) 一次。在给定 \(M_*\mid D\) 的真原对上，良模 \(Tu\) 用整数 \(B'(D/C)\)，\((C,Tu)=1\)。坏相
\[
   e_P\!\left(-{B'(D/C)\over Tu\,w_\rho}\right)
      =e_{CP}\!\left(-{B'D\over Tu\,\widetilde w_\rho}\right)
\]
取任一 \(\widetilde w_\rho\equiv w_\rho(P)\) 且在 \(C P\) 单位（\(P\) 奇时取奇升举；\(P\) 偶时原单位已奇）。对待合的同一 \(\omega=w_\rho\) 预固定一份升举。两 \(s\) 钟真正可拆成 \(e_{CP}(-B'j/(s u\widetilde w_\rho))\) 及共轭。大 \(U\) 的良相可用 \(C^{-1}(Tu)\) 分成两个 \(su\) 钟。小 \(U\) 先对**原整数分子** \(B'k_1 D/C,\ k_1=k/d\) 互反到 \(P m_{\rm row}\)；有限良相为 \(e_{C P m_{\rm row}}(B'k_1D/(Tu))\)，因 \((CPm_{\rm row},Tu)=1\) 仍逐钟拆，不要求 \(C\perp m_{\rm row},P\)。对应实修相正是原相中 \(A\mapsto\lambda A\)，由 \(m'y_*'\) 不变仍取前稿相同 \(x_c\) 分支。以固定 \(\omega\) 和两种角色作上述正比较、去真 \(t\mid m_{\rm row}\) 的软重后，重开只在 \(s=s'(k),M_*\mid D_{\rm new}\)。若 \(b_0=(s,s')\) 则 \(C\perp b_0,\ C\mid H_0=D_{\rm new}/b_0\)。于是可以在 \(C P m_{\rm row}\) 回真实 \(Q=(ss'/b_0)u\) 的统一逆波，其分子 \(B' k_1 H_0/C\) 是真整数、无额外零载体。\((B'H_0/C,Q)\le(B'H_0,u)(H_0,ss'/b_0)\)，即便 \(u\) 与 \(ss'/b_0\) 非互素也可；\(A,2\) 与两内端互素。真 \(B'H_0\ne0\) 的除数软界在 \(i=O(\log A)\) 内统一。\(H_0=0\) 仍只是一份 \(s=s',j=j'\)，不能用新 \(C\) 门误减该人工项。

在 \(r'=(y_*'/y_\gamma)\asymp Y\) 真窗，新的 \(U\) 与 \(n_{\rm row}\) 长度为 \(U_0\sqrt{\lambda Y},\, X\sqrt{\lambda Y}\)；若无正 \(U\) 或真 \(n_{\rm row}\) 则空。前稿 (3)–(6) 的 Abel 导数一范在**这个 \(Y\)** 不变；低 \(U\) 回互反的实 chirp \(\ll (U_0\sqrt{\lambda Y})/(U Y)\) 因 \(m'y_*'\) 不变。故每支零均余波的尺度税是 \(\lambda^{3/4}\)，人工字面零和 Ramanujan 均值税为 \(\lambda\)。不能给各支未归一地直接插一个 \(2^{i/2}\)。乘 (3) 的 \(\lambda^{-1/2}\) 后，两种税恰为 \(2^{(i-2j_0)/4}\)、\(2^{(i-2j_0)/2}\)。真门已在两端保住、以真实相得到各估计之后，对 \(0\le j_0\le i\) 放宽取总，这正是 \(V_i(B_{1/4})\)、\(V_i(B_{1/2})\)。所以**同一**二进及拱滤后的真正四异伴几何（不内插未知低谱）
\[
 |\mathscr F_{\rm both}^{\rm four}|
 \lesssim (G/F) A^{o(1)}
 \left[\frac{J^2 U_0^{3/2}}{N^2} A^{\mu_{1/4}}
          e^{(\sqrt{a^2+1/16}-a)R}
 +\left(\frac{GJ}{S}+\frac{G(J^2+E_+J)}{S^2}\right) A^{\mu_{1/2}}
          e^{(\sqrt{a^2+1/4}-a)R}\right].                              \tag{4}
\]
\(\mu\) 在这里是上文定义的指数；纯有限版的固定空间帽两指数因子只为常数。将 \(w_L\) 或其投影插进 §2 的绝对谱支都合法，所以待同窗实高/低二进分量与伴连续**另付后**，(4) 才给真正剩余两个 Fricke 有号分量之差；没有给其和或对每个 \(f\) 的界。

## 4. 三个确定的选择，原权与剩余谱

PQR 十六角参 sphericalfrickeabel §4。固定本征测试的实通常/互补基本费用按 §2 最高 .395153。原共素不乘滤前最高 −.163404；(4) 的零均及人工对角不乘滤前分别 −.0475295、−.115862，另均值不超 −.279266。以下小数均为 \(\log_A\) 指数，给足有效位以示不是定性阈值：

\[
\begin{array}{c|c|c|c|c|c}
 (b,\eta;\ a,R/\log A)& Z_2& U_2&\mu_{1/4}&\mu_{1/2}
    &\text{原及伴的结论}\\\hline
 (1.880,1.133;\text{固定球})&.396189217&.009283794&.046359020&.162825431&
      \lambda_f(2)\le1.880\text{ 原谱小}\\
 (1.820,.920;\text{固定球})&.396047678&.006179049&.031297467&.113788506&
      \lambda_f(2)>1.820\text{ 的原两号差小}\\
 (1.500,.537;\ .800,.498)&.396530334&.002174921&.011234688&.043217677&
      \lambda_f(2)>1.500\text{ 且低拱的两号差小}
\end{array}                                                               \tag{5}
\]
第一行原最大共享余 \(-.00057857\)，被删低二进余 \(-.0010362\)；满 \(G,J\) **不称**该行的残谱 Fricke 差已付，但 \(GJ\le H\) 时 (4) 也付其相对差（或 \(G^2J\le FH\) 只给总量绝对差）。第二行原低二进余 \(-.0008947\)，(4) 的最紧对角 \(-.00207349\)，故全窗可守 \(-.0008\)。第三行原高实、原低二进、(4) 的零均与对角依次不超 \(-.00107208,-.00137733,-.01729475,-.00123206\)；原真实共素更小，故可守 \(-.0010\)。三行所有相对余量仍乘 \(G/F\)（刚才注明的绝对交除外）。最后两行的原充分平方是真剩余 \(\mathscr C_++\mathscr C_-\) 加可付余，而 \(\mathscr C_+-\mathscr C_-\) 同窗可付，故可继续只攻 **\(2\mathscr C_+\)** 或 **\(2\mathscr C_-\)**。这不证明 \(\mathscr C_\pm\) 小、不声称他们逐点或逐级正，也不改旧六素 exact 计数。

---

## rawprefixsemiprimebridge

# 31.16 PQR 原有号第一次方差：真右半素对的一次 Cauchy 与四左素球面（不是六素敌对父）

源是固定充分大偶数 \(A\) 的原独立 PQR 格，在 [#417 §§2–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)、[#528 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 对任意整数右列的第一次平方之后，但在 [#517 §2 (3)→(4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的逐外行三角之前。只沿用这些文献到指定位置的代数与已具余量的误差，不调用 #517(1) 或 #528(1) 在顶窗为假的 \(2h<\sigma\)。

**1. 真两次右列、共同相位与尺度。** 每一份原右标记 \(v\) 为两真小素的积，\(v\asymp S\)，其素因子 \(\ge A^{.166050+o(1)}\)；允许原外因子与公共 \(\ell\) 共享素。先在最初的整格分离有限个排序/乘积比较，整数对数网与有限循环群的区间一范依 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md)；此处真项和单位中心共用同一分离。 \(\lambda_{m,\ell}\) 随第一轮 \(m,\ell\) Cauchy 消失；\(v\) 的真系数为 \(\beta_v\)，逐固定分离模式有对数幂/除数幂包络（两素有序分解至多两份），不让它随后看 \(u,d,g\)。左右的 A 孔保原位；\(\ell\) 在单位解放大后不新加 \((\ell,A)\) 乘子。

在此第一次方差，记 \(R=t_2,\ s=t_1\) 为两次真半素。若 \((R,s)>1\)，该 gcd \(\ge A^{.166050+o(1)}\)，故**在未截的原方差**用 #417 §3：对 \(\delta>(\log A)^B\) 的真实同余和完整周期，按非零 \(X_i=|A-mU_i|\) 的除数回读 \(\ell,\delta,t_i\)，两真素 \(U_i\) 的差是 \(\ell\delta\) 的倍数，除数矩恢复后相对成本 \((\log A)^{O(1)}(F^{-1}+(\log A)^{-B})\)。混合项 \(\lesssim S\sqrt{NS}/M\)，\(M N\asymp_{\log}A\)，最坏指数 \(-.08674+o(1)\)；小导单位周期用 \(P(\log A)^B/N\) 与真左素 Siegel–Walfisz，\(P=N/F\)，左素远大于 \(F\)。同 \(u=d\) 另付 \(1/F\)。只保真 \((R,s)=1\)，\(u>d\asymp N\) 为两个不同真素，另一方向互换。\(z=(u,d,g,\ell,j)\)，\(u-d=g\ell,\ \ell\asymp P,\ 1\le g\asymp G\lesssim F,\ 0<|j|\asymp J\lesssim H\) 两号皆在，\(e=jg,\ x_z=e/(ud)\)。不用先前六素父已做的任何内外 \(p\mid j\) 删孔：这里从真正**未删 \(j\)** 的 (3) 起。真有限相与模门完整为
\[
  (R,d)=(s,uR)=1,\quad {\rm e}_{uR}(Ae/(ds))\ { \rm e}\!\left(\frac{Aj}{u\ell Rs}\right).
                                                                    \tag{1}
\]
无需 \((R,u)=(s,d)=1\)（原物理尺度本已分开）；也不假 \((R,\ell)=1\)。真正 Poisson 前因 \(M/(\ell Rs)\)、\(\widehat\psi(jM/(\ell Rs))\) 仍在，提取公共 \(M/(PS^2)\) 后归一原一次 \(N^2S^2\)。\(AH/(N P S^2)\lesssim A^{o(1)}\)、\(A H F/(N^2 S^2)\lesssim A^{o(1)}\) 是同一真实尺寸。这里没有自由的 \(\xi_{u,d,g,\ell,R}\)，尤其两个半素的原权仍是 \(\overline{\beta_R}\beta_s\)，而非按每个外位置调相后的表。

**2. 只对两个外半素作一次新的 Cauchy。** 在原线性量随机把 \(u,d\) 所属真素分两色，一条记录命中概率 \(1/4\)。固定着色、真实有序方向和原两端的有界权。令 \(W=X+iY\) 先在 \(i\) 附近一个固定球、\(\sigma>0\) 在固定紧窗，\(V=\sigma W\)。取非负偶 \(h\in C_c^\infty\) 积分1，插 \(h_z=h(\log\sigma-\log(u/d))\,d\sigma/\sigma\)，再插共同小球概率。选 \(b\in C_c^\infty((0,\infty))\) 在所有真 \(R,s\) 及上述小球紧窗的 \(|RV+s|^2/(S^2\Im V)\) 上等1。原盒加上
\[
 b\big(|RV+s|^2/(S^2\Im V)\big)
 {\rm e}\!\left(-A x_z\Re\frac1{R(RV+s)}\right)
\]
并逐真实标签把附加实相的倒数乘回。它与 (1) 真 arch、上述帽及 \(PS^2/(\ell Rs)\) 在 \(R/S,s/S,\log\sigma,X,\log Y\) 的共同归一紧域有可和 Fourier 上包：\(Y\gg1, |RV+s|\gg S\)，各固定阶导只软损。分离后一个模式给有界复 \(a_z\) 与只见两真外变量/实积分的相；任何关于右内部两素分解的模式仍只作外权。可在每个真对整合其有限分解标签，或先以其平方和计，均 \(\sum_{R,s}|\overline{\beta_R}\beta_s|^2\lesssim S^2\)。关键不是把 \(\beta_R\) 逐 \(u,d,g\) 变号。只在这次 \((R,s,\sigma,W)\) Cauchy 后，放大成 \(R\ge1,\ s\in\mathbb Z\)、完整允许的 \(W,\sigma\) 正平方。新整数可以与 \(A\) 共素；仍严格保每 \(z\) 的 (1) 两门。有
\[
 \mathcal B={1\over N^4S^2}\int\!\!\int
 \sum_{R\ge1,\ s\in\mathbb Z}
 \left|\sum_{z:\ (R,d)=(s,uR)=1} a_z h_z\, b\!\left({|RV+s|^2\over S^2\Im V}\right)
 {\rm e}_{uR}(Ae/(ds))\,{\rm e}\!\left(-A x_z\Re {1\over R(RV+s)}\right)\right|^2
 {\rm d}\nu(W)\,{\rm d}\log\sigma .                                      \tag{2}
\]
(2) 是原 (1) 平方的充分上包（逐共用模式、固定着色，最后根尺度合），不是原强敌对 absolute #517(4) 的上包。\(R,s\) 从各自真右半素变成两个整数**不是**把它们四枚真因子分别放整，也不额外支付两素因子的个数或半素的逆密度。

**3. 真级与已证窗。** (2) 已**逐式等于** ellrawleftsphericalparent/heat/shared/dyadic 的四左素母。两有向记录置 \(Q=[u,u'],D=[d,d'],L=QD,E=L(x_z-x_{z'})\)；着色给 \((Q,D)=1\)。新真实单位下行 \(D\alpha s-b_1 Q R=1\) 不需 \((R,Q)=1\)，两源实相、有限相及帽的合积给该稿 \(P_{AE,L}(W_D(\sigma W/Q))\)。四异偶正、真实共素的 \(E=0\) 及 \(E\) 可能与共素相交、Eisenstein 与 \(k\) 非单位等恰在同一层的原估计中，不挪别的已剪谱。PQR 真角取 \(n\in[.275278,.275298],\pi\in[.499572,.499592],\eta\in[.061686,.061706],j_0\in[.166050,\pi/3]\)，\(s_0=\pi-j_0,\ f=n-j_0-\eta,\ h=n+s_0+\pi+\eta-1\)。此为所用 PQ 整盒 \(j_0\le .172850\) 的子集；\(2HF<N,\ F<\) 每枚右素，实际16端 \(\max(2n+h-s_0)=.387192,\ \max(n/2+h-s_0)=-.025755,\ \max(h-2n)=-.380438\)。

在同一原有号量上**独立任选**以下三种完整比较，已核相应四左素原定理从正父起无需改结论：(a) 原长 Abel 窗 \(a=.293,\mathcal R=1.323\log A\)，共享/连续/四异高实 \(|t_f|\ge.293\) 总误平方 \(\lesssim A^{-.00040}\)，只余四异偶、全 Fricke 正且 \(\lambda_\Delta<.335849\)；(b) 原纯二进正父整非剩误平方 \(\lesssim A^{-.00060}\)，只余四异偶正 \(\lambda_f(2)>1.9570\)；(c) 同一联合正父只余四异偶正 \(\lambda_\Delta<.5525,\lambda_f(2)>1.9200\)，其余 \(\lesssim A^{-.00760}\)。三份余项是各自不同真实球乘子/轴窗下的带号量，不取交。没有估计这些余项，不称冻题证明、六素第64位、八素全层或任意外行敌对 \(\xi\) 已解决。

---

## sourcei56spherical

# 第一盒 I‑56 的两份真半素源：在 #551(1) 取绝对前的八素球面正父、完整连续和所有实高谱

这是 [#551 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/551-counting-before-the-residue-average.md) 引用的 [#517 §2 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) **有号第一次方差**，不是 #517(4)/#551(1) 逐 \((U,d,r,g)\) 取模后的敌对充分量，也不是 (1464′) 的四阶。新父使用另两条线的已审 \(\mathrm{ellrawleftsphericalparent/abel/shared}\) 球面构造；本处真正的左对象各有一枚小素与一枚大素，非那里的两枚单素。在 [#531(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 原格取 \(U=p\xi,d=\tilde p\tilde\xi\asymp N,\ p,\tilde p\asymp P_b,\ \xi,\tilde\xi\asymp X_b\)，四真素均不整除这个**指定**的大偶数 \(A\)。指数 \(P_b\) 在 \([.25995,.26005]\)，\(X_b\) 在 \([.14995,.15005]\)，两右素 \(r,s\asymp S\)，\(G\le F,\ 0<|j|\asymp J\le H\)；\(u-d=\ell g>0,\ g\asymp G\)，下文 \(u=U\)。\(\nu=\log_A N\in[.40990,.41010],\,s_0=\log_A S\in[.199815,.200060],\,h_0=\log_A H\le.172660,\,\log_A F\le.047760,\ AH F\lesssim N^2 S^2\)。\(\lesssim\) 容任意小幂；逐实际 dyad，所有书面余量先固定。出端的 \(k\) 别于原 \(j\)。

**结果。** 在一份罩住原有号量的完整正平方上，不用对 \(A\) 平均。新父的全共享型/八素全异的几何字面零、连续谱及所有真实 \(|t_f|\ge.350\) 尖点谱都能付；且共享素积 \(C_*=(u,u')(d,d')\gtrsim N X_b\) 的整个尖点谱（含互补）也能付。其余是小实谱或互补的反射偶 Maaß 有号和；八素全异还须全 Fricke 正。低谱残项含轻共享，不声称整个原方差有净省。所有数字是原一次量**平方**归一，亦非旧多次平方矩阵的收益。

## 1. 直接原一次权与各自真正的级

原标签 \(z=(u,d,g,\ell,j)\)，\(e=jg,\ x_z=e/(ud),\ c_z=\log(u/d)\)。用 #551 §1 的第一轮而非该文 (1) 末的三角。具体 [#417 §§2–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)：原 \(\lambda_{m,\ell}\) 在第一次 Cauchy 已去，\(m,\ell\) 用共同正光滑帽。互素右素的非零真项逐项权是原 \(\alpha_u\bar\alpha_d\beta_s\bar\beta_r\) 乘 \(M w(\ell/P_0)(\ell rs)^{-1}\widehat\psi(jM/(\ell rs))\, e(Aj/(u\ell sr))\)，\(P_0=N/F\)，以及只依 \(u,d,g,\ell\) 的标签与一个非零频门。原整 \((m,\ell)\) 单位解放大没有新增 \(A\) 门依赖 \(r,s\)。原 56 槽各硬比较已按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 在第一次平方前有限分离（整乘积对数网、周期区间 Fourier 一范 \(\ll\log A\)）；所以不是经事后依 \((u,d,r,g)\) 的相位挑整 \(\beta_s\)。\(\ell\sim P_0\) 与 \(AH/(N P_0 S^2)\lesssim1\) 保此原实相及帽在 \(r/S,s/S\) 的各正规导软有界，公共 \(M/(P_0 S^2)\) 已按 #517(4) 的标尺除出，两个真素的原系数保到外 Cauchy。固定共同模式，\(a_z\) 复有界，可依整个 \(z\)，不依待合 \(r,s\)。非平凡公共左素原须整除 \(g<F< X_b\)，故同一记录 \((u,d)=1\)。在原有号和把大素、小素各自独立二色，保 \(u\) 的两枚均第一色、\(d\) 的两枚均第二色的精确概率 \(1/16\)，后估每固定颜色的正父。不能在已经平方的有号圈任意重染色。

取 \(W=X+iY\in\mathbb H,\ V=v_x+i v_y=\sigma W\)，\(h_z(\sigma)=h(\log\sigma-c_z)\)，\(h\) 偶、非负、紧支、积分1；真 \(\sigma\asymp1\)。取 \(b\in C_c^\infty(0,\infty)\) 非负，在真素 \(r,s\) 和 \(W\) 的一个固定小球内所需范围 \(b=1\)。插入 \(\int h_z=1\)（\(d\log\sigma\)）及该球的质量1紧帽，留真实臂
\[
 M_z=h_z(\sigma)b\bigl(|RV+s|^2/(v_y S^2)\bigr)
 e\!\left(-A x_z\,\Re\frac1{R(RV+s)}\right)e_{uR}\big(Ae/(d s)\big).
\]
原盒以其**实相的逆**补回，并就 \(r/S,s/S,\log\sigma,X,\log Y\) 取共同实 Fourier。分母在此真盒无零，\(A |x_z|/S^2\lesssim1\)，各固定阶导及 Fourier 一范软，所得 \(a_z\) 仍不见 \(\sigma,W,r,s\)。外真右权平方和 \(\lesssim S^2\)，定色定模式仅一次 Cauchy，之后才把 \(R>0,s\in\mathbb Z\) 放整，把 \(W\) 在任一固定小球密度下界的正径测度 \(d\nu(W)\) 放全。原 \(N^{-2}S^{-2}\) 一次量的平方由
\[
 {\cal B}=\frac1{N^4S^2}\iint\sum_{R\ge1,s\in\mathbb Z}
 \left|\sum_{z:\,(R,d)=(s,uR)=1}a_z M_z\right|^2\,d\nu(W)\,d\log\sigma .\tag{1466′}
\]
新 \(R,s\) 可含 \(A\) 或左素的其他因子；未把其真实两门改成全体单位。椭圆 \(|RV+s|^2/v_y\ll S^2\) 面积 \(O(S^2)\)，两个实独立格点时由 rescale 格的两 minima 数 \(O(S^2)\)，只有一方向时由 \((R,s)=1\) 至多两个，故此数对任意 \(W\) 一致。不会拿大范围球的总质量付原 Cauchy。

任一对（包括共享）置
\[
 \gamma=(u,u'),\quad\delta=(d,d'),\quad C_*=\gamma\delta,\quad
 Q=[u,u'],\ D=[d,d'],\ {\cal L}=QD\asymp N^4/C_*,\quad
 B_0=N^2/C_*,\quad E=(u'd'/C_*)e-(u d/C_*)e'.                         \tag{1467′}
\]
\((Q,D)=1,\ {\cal L}\) 平方自由；\(m=AE\) 可在真级非单位。像 KY 的 \(\Gamma_\infty\backslash\Gamma_0({\cal L})W_D\)，下行 \(D^{1/2}(QR,s)\)，上行满足 \(D a s-b_0 Q R=1\)，两真门等于 \((R,D)=(s,QR)=1\)。因此两有限相合 \(e_{QR}(m/(Ds))\)，不要求 \((R,Q)=1\)，实修相恰 \(-m\Re(1/[R(RV+s)])/{\cal L}\)。于是每对的核是
\[
 \int h_z h_{z'}(\sigma)\int P_{m,{\cal L}}(W_D(\sigma W/Q))\,d\nu(W)\,d\log\sigma,\qquad
 P_{m,{\cal L}}(w)=\sum_{\Gamma_\infty\backslash\Gamma_0({\cal L})}
 b^2(1/[{\cal L}S^2\Im(\omega w)])\, e(m\Re(\omega w)).                 \tag{1468′}
\]
[KY Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5) 的陪集可由 \(R=Dc+d_0,\ s=w_0R-c,\ Dw_0-Qv=1\) 直接升回；\(\omega W_D(\zeta)=a/(QR)-[DQR(QR\zeta+s)]^{-1}\)，以 \(\zeta=V/Q\) 验两个相。\(R=0\) 因 \(D>1\) 不可能。径算子在此真球面谱作同一个乘子 \(\tilde k(t)\) 后点评于 \(i\sigma/Q\)。只用权零，故无全纯。反射奇者逐点评为零；若 \(\gamma=\delta=1\)，\(c_z+c_{z'}=\log(Q/D)\)，\(\sigma\mapsto Q/(D\sigma)\) 保 \(h_z h_{z'}d\log\sigma\)，所以 \(W_{\cal L}=-1\) 的形式逐个整 \(k\) 消失。共享时此等式一般假，只在逐 \(f\) 估计时以 \(W_{\cal L}\) 交换点评令 \(q_*=\min(Q,D),\ d_*={\cal L}/q_*,\ \sigma_*=\sigma\) 或 \(1/\sigma\)，实出端 \(i\sigma_*/q_*\)；谱标量为模1的部分/全 Fricke 号。

## 2. 原半素的字面零、非单位及连续成本

每一种指定共享身份（\(\gamma,\delta\) 各指无、小、大、整半素的**型**，其本身仍合真素）的有向四标签组数 \(\lesssim N^4/C_*\)：每个不同真实素只数其整个 dyad；不同颜色排跨槽重合，排列常数。\(b_1=ud/C_*, b_2=u'd'/C_*\) 本原且各 \(\asymp B_0\)；真 \(g,g'\) 分别整除非零 \(u-d,u'-d'\)，整组仅软多，且均与全部左素互素。固定这对 \(g,g'\) 和 \(E\)，\(j\) 在 \(b_1\) 的一类，随后 \(j'\) 唯一；真实最多 \(1+J/B_0\) 项。合真权为 \(\Gamma(E)\)，可对各组各模式不同；总记录 \(\lesssim J^2\)。故
\[
  \|\Gamma\|_2\lesssim J\sqrt{1+J/B_0},\quad |E|\lesssim B_0 JG\lesssim
  {\cal L}S^2/A .                                                       \tag{1469′}
\]
若 \(E=0\)，是 \(b_1\mid j\) 的真非零**倍数**，没有 \(+1\)；即使 \(b_1=1\) 也只 \(O(J/B_0)\) 对。这些零既有同地址也可能由一枚小素 |j 造成，不能按两整半素全部相同才算。由 (1466′) 真椭圆每对至多 \(O(S^2)\)，乘径质量 \(M=\tilde k(i/2)\)，合所有型的零价 \(\lesssim M J/N^2\)。\(E\ne0\) 的常函数投影因水平 seed 的整周期零而真死。

\(m=AE\ne0,\ (A,{\cal L})=1\)。对任一 \({\cal L}\) 的专属素（非共享的素），模该素 \(E\) 的一项系数为0、另一项为单位。\(g,g'\) 都比所有这些素小；故专属素整除 \(E\) 必整除相应的 \(j\) 或 \(j'\)。非零 \(|j|,|j'|\lesssim H<P_b,\ X_b^2\) 各至多含一枚左小素；共享素不作这种断言。因而
\[
             (E,{\cal L})\lesssim C_* X_b^2 .                            \tag{1470′}
\]
平方自由 \(1/v\) 的 Eisenstein 入系数除标准 arch Gamma 后 \(\lesssim (m,v)/\sqrt{{\cal L}v}\)，可见 [KY Thm 3.4](https://arxiv.org/pdf/1710.00914#page=8)，水平实谱散射是酉矩阵。换到真 \(W_{d_*}\) 后 \(v^*=v d_* /(v,d_*)^2,\ vv^*=d_*(v,q_*)^2\)。由同一 unfolded 入核 \(S\sqrt{\cal L}\) 和出端真 \(\sqrt{q_*}/\sqrt{{\cal L} v^*}\)（非零 \(k\) 合 \((k,v^*)\) 的倍数，常幂 \(\ll q_*^{-1/2}\)），两者乘积依次
\[
  \lesssim S(E,d_*)/d_*,\qquad S\sqrt{(E,{\cal L})/q_*}.
\]
实际取 \(|\tilde k(t)|\ll(1+|t|)^{O(1)}e^{-t^2}\)，移 Bessel 轮廓后含 \((1+|t|)^C A^{o(1)}\) 的软量。合组与 \(J^2\) 除 \(N^4 S^2\)。非零出频 \(C_*>1\) 时直接用第一项 \(\le S\)，最坏 \(J^2/(S X_b)\le A^{-.004445+o(1)}\)；全异则 \(d_*\asymp N^2,\ (E,d_*)\ll X_b^2\)。出端常/散射项在每一个型以 (1470′) 得 \(J^2 X_b/(S N\sqrt{\min(\gamma,\delta)})\le A^{-.114345+o(1)}\)。不把几何常频再从 Eisenstein 扣。


## 3. 原 \(E\) 在级坏素时也适用的 \(4,2,4\)；三个重合素时全部谱

取 \(|E|\asymp Y>0,\ |k|\asymp K\) 的入/出端，各个真组固定。\(\sigma\) 的 \(h_z h_{z'}\) 只依外四个有序半素。两组 Bessel 归一后有 \(S\sqrt{\cal L}/\sqrt{q_*}\)；每一单位实谱档 \(T\le|t_f|<T+1\) 只费 \((1+T)^C\)，对 \(K\gtrsim q_*(1+T)\) 按实际出帽以任意幂取尾。确切是 unfold 入端 \(\int b^2(1/[{\cal L}S^2y])\sqrt y\, K_{it_f}(2\pi A|E|y)\,dy/y^2\) 和出端 \(\sqrt{\sigma_*/q_*}K_{it_f}(2\pi |k|\sigma_*/q_*)\)；对两核各取出 \(e^{-\pi|t_f|/2}\)，合一次 \(1/\cosh(\pi t_f)\)。实帽分离在 \(|E|/Y,|k|/K\) 的固定 dyad：入端以 \(A Y/({\cal L}S^2)\lesssim1\) 或用分部移导到 \(b^2\)；出端在 \(K\lesssim q_*(1+T)\) 以移 \(i\,{\rm sgn}(t_f)(\pi/2-(1+|t_f|)^{-1})\) 的 \(K\) 积分求导，外有任意幂余项。因此可取对全 \(f\) 共同的 \(\Gamma(E),b_k\)，只提一个依 \(f\) 的有界标量及此可积上包，不可给每个 \(f\) 独立改权。互补 \(t_f=i\vartheta,\ 0<\vartheta\le7/64\) 有两处真实税
\[
       (1+{\cal L}S^2/(A Y))^\vartheta (1+q_*/K)^\vartheta ,
\]
由 \(K_\vartheta(x)\) 的 \(\cosh(\vartheta v)e^{-x\cosh v}\) 积分及正规导得；在 \(\vartheta\to0\) 仅软对数，不除 \(\vartheta\)。正负输入/输出分开估，反射和负全 Fricke 的消项只在未分的整母主张。

真实 \((A,{\cal L})=1\)，对**任意** \(E\ne0\) 有
\(\bar\rho_f(A|E|)=\sum_{\beta\mid(A,E)}\mu(\beta)\lambda_f(A/\beta)\bar\rho_f(|E|/\beta)\)，由好位 Hecke 卷积反演；未要求 \(\rho_f(E)=\lambda_f(E)\rho_f(1)\)。在 \((k,{\cal L})=1\) 才写 \(\rho_f(k)=\rho_f(1)\lambda_f(|k|)\)（带固定反射号）。\(\rho_f(1)=0\) 则此支从出端真零；其余取 \(\omega_f=|\rho_f(1)|^2/\cosh\pi t_f,\ R_f(n)=\rho_f(n)/\rho_f(1)\)。用同一 \(\omega\) 的 \((4,2,4)\)。固定 \(n=A/\beta\) 的 \(\lambda_f(n)^2=\sum_{d\mid n}\lambda_f(n^2/d^2)\)，[Pascadi Lemmas G,H,I, (3.28),(3.29)](https://arxiv.org/pdf/2404.04239#page=17) 的固定指数二矩给第四根 \(\lesssim (1+A/{\cal L})^{1/4}(1+T)^C\)（重合后 \({\cal L}\) **未必**大于 \(A\)）。源 \(R_f(|E|/\beta)\) 第二范恰由原全谱 \(\rho_f(E/\beta)\) 的标准筛控制，因 \(Y\ll{\cal L}\) 为 \(\lesssim (1+T)^C\|\Gamma\|_2\)，不将非单位拿出 \(\rho_f\)。出端 \(\sum_{k\sim K}^{(k,{\cal L})=1} b_k\lambda_f(|k|)\) 的第四范在真 \(\omega\) 上 \(\lesssim (1+T)^C\sqrt K(1+K^2/{\cal L})^{1/4}\)：两 Hecke 的积按 \(d|(k_1,k_2)\) 聚 \(k_1k_2/d^2\)，各非零积软重，定 \(d\) 之表二范 \(\lesssim K/d\)，再合 \(d\) 并用 \(\infty,\infty\) 谱筛。这里 \(q_*^2\le{\cal L}\)，\(\sqrt{K/q_*}\) 与多项式超长税皆由真尾收。

在 \((k,{\cal L})>1\) 则所有真实 \(\rho_f(k)\) 均保留。非零 \(k\) 仅 \(\ll K/X_b\) 个（实际最多八个素的非零倍数，不添虚 \(+1\)）。点估 \(\lambda_f(A/\beta)\ll A^{7/64+o(1)}\)，两个一般 Fourier 系数的二范分别以 \(\|\Gamma\|_2,\sqrt{K/X_b}\) 付。不从 \(\rho_f(1)=0\) 的旧副本免费。于是任一指定共享型的完整实档额，已合所有有向素组并还 \(N^{-4}S^{-2}\)，满足
\[
 \begin{split}
 B_*&=\frac{N^2 J}{S C_*^{3/2}}\sqrt{1+JC_*/N^2},\\
 {\rm good}\ k&\lesssim (1+T)^C B_*(1+A C_*/N^4)^{1/4},\\
 {\rm bad}\ k&\lesssim (1+T)^C B_*\,A^{7/64}/\sqrt{X_b}.              \tag{1471′}
 \end{split}
\]
这两式对互补也保下面的因子 \((S^2/A)^\vartheta\)。在两次 LS 的平方正量依据 Lemma I 真无模带，在入端加 \(X_E^{2\vartheta},\,X_E=\max(1,c{\cal L}/Y)\)，小 \(c\) 固定；在好 \(k\) 发去的第四范正量加 \(X_K^{2\vartheta},\,X_K=\max(1,c{\cal L}/K^2)\)；在坏 \(k\) 第二范加 \(X'_K{}^{2\vartheta},\,X'_K=\max(1,c{\cal L}/K)\)。\(\sqrt{mn}X/{c_{\rm mod}}\) 在最小 \(\infty,\infty\) 真模 \(c_{\rm mod}={\cal L}\) 以下取小固定常，故 (3.29) 的 Kloosterman 项全空；\(X=1\) 用通常大筛。共 \(\vartheta\) 可按 \(O(\log A)\) 个宽 \(1/\log A\) 的档同步取两端上下包。平方根或四次根后好 \(k\) 有 \(X_E^\vartheta X_K^{\vartheta/2}\)；坏 \(k\) 有 \(X_E^\vartheta X'_K{}^\vartheta\)。以 \(Y\lesssim {\cal L}S^2/A,\ K\lesssim q_*\) 与 \(q_*\le\sqrt{\cal L}\)，分别将两个真实 \(1+\cdot\) Bessel 税除入两份增权，即保至多 \((S^2/A)^\vartheta\) 乘软量。超出 \(K\) 时只多固定次 \(1+K/q_*\)，由真出端尾收。无任何谱密度或随机符号假设。

## 4. 选择同一完整核及有号余式

用 \(\mathrm{ellrawleftsphericalabel}\) (3),(4) 已证的非负空间测度，具体 \(a=.350,\ {\cal R}=2.390\log A,\ g(v)=[I_0(a\sqrt{{\cal R}^2-v^2})-1]1_{|v|\le{\cal R}}\)。求 \(-(\sqrt 2\pi)^{-1}\int_{d(i,W)}^\infty g'(v)(\cosh v-\cosh d(i,W))^{-1/2}dv\)，再卷时间1概率热核、以原点值归一。[Selberg 逆 Abel 公式](https://link.springer.com/article/10.1007/s00208-023-02671-1) 给其本征乘子为 \(2[\sinh({\cal R}\sqrt{a^2-t^2})/\sqrt{a^2-t^2}-\sin({\cal R}t)/t]e^{-1/4-t^2}\) 除归一值 \(\asymp e^{a{\cal R}}(1+{\cal R})^{-3/2}\)。小球真正下界为常数；\(M\lesssim A^{.622184}\)，所有实 \(|t|\ge a\) 一致 \(\ll A^{-.8365+o(1)}e^{-t^2}\)，低实乘子只软，互补有增幅 \(A^{2.390(\sqrt{a^2+\vartheta^2}-a)+o(1)}\)。由 \(\vartheta\le7/64\) 的凸性，后者乘 (1471′) 的 \((S^2/A)^\vartheta\) 仍只软：两个端点指数分别 \(0,\le-.025718\)。

\(z_0=\log_A C_*\ge0\)。对任何共享型合组后 (1471′) 好/坏未滤实税指数上界分别为
\[
 .793045-1.5z_0+\tfrac12(.172660+z_0-.81980)_+
       +\tfrac14(1+z_0-1.63960)_+,\qquad
 .793045-1.5z_0+\tfrac12(.172660+z_0-.81980)_++ .034400 .
\]
皆随 \(z_0\) 非增。对任意型高实上界 \(.827445-.8365=-.009055\)；若 \(C_*\gtrsim N X_b\)，即 \(z_0\ge .55985+o(1)\)，原低实与互补两档分别 \(\le-.046730,-.012330\)。所有字面零 \(h_0-2\nu+.622184\le-.024956\)。与 (1470′) 的两连续预算同母合，取保守 \(A^{-.00440+o(1)}\) 平方误；不取两个根之前误称同样的一次幂。

余式是同一 \(a_z\bar a_{z'}\) 序对在 (1468′) 展开后的**实际带号** 
\[
 \frac1{N^4S^2}\!\!\sum_{\substack{z,z':\,E\ne0,\, C_*\text{ 为较轻型}}}
 a_z\bar a_{z'}\!
 \sum_{\substack{f\ ({\cal L}),\ \epsilon_f=+\\
 \lambda_f(\Delta)<.25+.350^2\\w_{\cal L}(f)=+\ \text{若八素全异}}}
  \tilde k(t_f)\langle P_{AE,{\cal L}},f\rangle
  \int h_z h_{z'}\, f(W_D(i\sigma/Q))\,d\log\sigma .                  \tag{1472′}
\]
可把较轻型确切指定为 \(C_*=1,\ \gamma,\delta\) 至多各含相应真素且 \(\log_A C_*<.5598\) 的离散型；即无共享、一小或一大、两小、一小一大（含整一份半素）、两大。三个以上共享全在已付范围。\(\lambda_f<.3725\) 不断言这些形式不存在，更未对 (1472′) 给出净省。它与逐物理 \(p\) 或逐斜率第四矩是独立充分途径，绝不把后者的负幂乘进此式。

---

## sourcei56period

# 第一盒 I-56：完整分裂环面周期、固定级平方自由旧符号与中心值的有号一次矩

接 sourcei56spherical (1466′)–(1472′)，**另起** [#551 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/551-counting-before-the-residue-average.md) 所据的 [#517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 未逐槽取模的第一父（非 #551(1) 之敌对上包）。仍是同一个指定的大偶数，两真左半素各一大一小、两个原有界外素权；不是其他两个 boxes 的球面问题。

本稿把真实的竖轴积分作**完整** \(d\sigma/\sigma\)，不把两个不同的窗估计相交。在每个真实级乃至共享素处，全 Fricke 负、反射奇、每个缺失真素的旧负方向，逐形式整周期都为零。实谱 \(|t|\ge .480\)、连续谱（含出去的水平常项）、几何字面零和至少三素共享的低/互补谱可付。留下的是一个真实单中心 \(L(1/2)\) 的带号矩，而非在一串 \(k\) 频上自由取模的命题。它并不证明这份有号矩小。

## 1. 原正父扩整竖轴

沿 (1466′) 的三次实际操作：源素按左右二色，两原外臂的有限+实相在紧实盒用反相补入并 Fourier 分离，原有号 \(r,s\) 短和各自真权只在**这次**外 Cauchy 用。这里改为起初插入与 \(z\) 无关的质量1光滑紧帽 \(\chi(\log\sigma)\)，不把 \(h_z\) 放进内和；仍只在 \(\sigma\asymp1,W\) 在固定小球时分离，因此所有正规导与原文相同。所得单个共同模式 \(a_z\) 有界，不依 \(R,s,\sigma,W\)。在尚未展平方时，以固定小球上有下界的非负径测度 \(d\nu\) 罩原球、将 \(\log\sigma\) 放到全实轴、\(R>0,s\in\mathbb Z\) 放整。新十分子为
\[
 \frac1{N^4S^2}\int_{\mathbb H}\int_0^\infty
 \sum_{R,s}\left|\sum_{z:(R,d)=(s,uR)=1}a_z M_z^0(\sigma,W;R,s)\right|^2
 \,\frac{d\sigma}{\sigma}d\nu(W),\qquad M_z^0=M_z/h_z\quad\text{意指原式删去该因子}.       \tag{1473′}
\]
这里沿用 \(z=(u,d,g,\ell,j),\ u-d=\ell g>0,\ e=jg,\ x_z=e/(ud)\)，\(V=\sigma W,\ W=X+iY\)。真臂为 \(b(|RV+s|^2/(\sigma Y S^2))e(-A x_z\Re(1/[R(RV+s)]))e_{uR}(Ae/(ds))\)，特别 \((s,uR)=1\) 仍在，\(p\mid R\) 未删。原第一量的平方 \(\lesssim\) 这正父，而非两者逐项相等。由 \(u>1\) 知 \(s\ne0\)。椭圆给 \(R\le C S/\sqrt{\sigma Y}\)、\(|s|Y/|W|\le |R\sigma W+s|\le C S\sqrt{\sigma Y}\)，所以对固定 \(W\) 非空的 \(\log\sigma\) 长度 \(\ll1+\log A+d(i,W)\)。每点照 (1466′) 的本原格至多 \(O(S^2)\) 项。以下选的径核支在 \(d(i,W)\ll\log A\)，无无穷尾偷算。

每个有向真序对沿 (1467′)，写 \(\gamma=(u,u'),\delta=(d,d'),C_*=\gamma\delta,Q=[u,u'],D=[d,d'],L=QD\)，且 \(b_1=ud/C_*, b_2=u'd'/C_*\) 本原，\(E=b_2 jg-b_1j'g'\)。\(L\) 平方自由，\((A,L)=(Q,D)=1\)。原相与两门仍完全等于 (1468′) 的 \(P_{AE,L}\circ W_D(\sigma W/Q)\)；球面卷积记 \(T_\nu\)，其在 \(x+iy\) 是 \(\int F(x+yW)d\nu(W)\)。换 \(\sigma/Q=y\) 后支集变了，测度却**恰为** \(dy/y\)。在 \(y=L^{-1/2}\) 折半，以 \(W_L(iy)=i/(Ly)\) 及 \(W_DW_L=W_Q\)（在商上）得每对的精确积分
\[
 \sum_{B\in\{D,Q\}} \int_{1/\sqrt L}^{\infty}
  T_\nu(P_{AE,L}\circ W_B)(iy)\,\frac{dy}{y}.                         \tag{1474′}
\]
这是一标号双和，即使两端同尺度也保两次。先以有限截断做此分割，再用下述绝对预算过极限。\(E=0\) 的所有对直接在 (1473′) 按 (1469′) 的真实 \(J/(N^2/C_*)\)（绝不添1）计，共 \(\lesssim M_\nu J/N^2\)，\(M_\nu=\nu(\mathbb H)\)。以下 \(m=AE\ne0\)。

## 2. 几何水平常项先取，不能逐个 Eisenstein 整轴积分

对 (1474′) 每个半轴及每个 \(y\) 先分
\(F_B(iy)=\int_0^1F_B(x+iy)dx +[F_B(iy)-\int_0^1F_B(x+iy)dx]\)，\(F_B=T_\nu(P_m\circ W_B)\)。
第一项直接在**原几何**算，无一个大 \(y\) 散射幂独自积到无穷。置 \(q=L/B,\sigma_0=qy\)。[Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5) 或 (1468′) 的下行给 \(R>0,(R,B)=1,\ (s,qR)=1\)。输入 \(x+yW\)，对 \(s\bmod qR\) 完成并搬 \(s\mapsto s+qR n\)，实线变元 \(v=s+qRx+q R yX\) 的雅可比恰 \(1/(qR)\)。实修相 \(-m\Re[1/(BqR(v+iR\sigma_0Y))]\) 与 \(b^2((v^2+(R\sigma_0Y)^2)/(\sigma_0 Y S^2))\) 此后均不依单位类。故该类和是 \(c_{qR}(m\bar B)\)，绝对值 \(\le (m,q)(m,R)\)，并无 \((q,R)=1\) 假设。每 \(W,R\) 的实支长至多 \(C S\sqrt{\sigma_0Y}\)，且 \(\sigma_0 Y\ll S^2/R^2\)。把此**正上包**的 \(\sigma_0\) 半轴补为正全轴，其积分至多 \(CS^2/R\)。因 \(\sum_R (R,m)/R^2\ll\tau(|m|)\)，逐对每半轴几何 DC
\[
                 \lesssim M_\nu S^2 (E,q)/q .                         \tag{1475′}
\]
\(R=0\) 在 \(B>1\) 无单位下行，\(m\ne0\) 也使 \(P_m\) 的全域常函数投影真零；后二者不等同于水平 DC。

关键是真实源的 \((E,q)\) 平均，不是随机素分布。固定任一共享**型**（大、小是否相同而不是固定其值，名义四标签预算 \(N^4/C_*\)）。对 \(q=Q\) 任一素支集 \(c\mid q\) 写 \(c=c_0c_1c_2,\ c_i=(c,b_i)\ (i=1,2)\)。则 \(c_0\mid\gamma,\ (c_0,c_1c_2)=1\)。\(c\mid E\) 强 \(c_1\mid j,\ c_2\mid j'\)，两真非零倍数共 \(\ll J^2/(c_1c_2)\)。若 \(c_0=1\) 在固定四标签后真 \(g\mid u-d,g'\mid u'-d'\) 仅软多。若 \(c_0>1\)，改先固定未被 \(c_0\) 选的全部素、\(g,g'\le C G\)（在本支明确付 \(G^2\)）、及这两非零倍数。\(b_1,b_2\) 在**去掉所有公共素后**不含 \(c_0\) 的任何一枚；故 \(E\ne0\) 已是一个固定的非零整数，\(c_0\mid E\) 只还软多有序真素。每枚只读一次。未指定素的名义次数相比 \(N^4/C_*\) 正好少去 \(c_0\) 的 dyad 尺（不用下界、素密度或允许任意依素相）。于是 \((E,q)\le\sum_{c\mid(E,q)}c\)，真有向记录总和
\[
 \sum_{\rm type,\ E\ne0}(E,q)\lesssim (N^4/C_*)J^2(1+G^2),\qquad q=Q\text{ 或 }D.      \tag{1476′}
\]
\(q=D\) 互换两侧同证，连 \(Q=u=u'\) 也不失效。因 \(C_*Q\asymp N^2\delta,\ C_*D\asymp N^2\gamma\)，(1475′) 合后至多 \(M_\nu J^2(1+G^2)/N^2\)。

第二个水平差作谱展：尽除所有出去的水平常幂，**每个尖点向量未变**。对于连续谱的非零出傅里叶系数，(1470′) 后的 [Kıral–Young Thm 3.4](https://arxiv.org/pdf/1710.00914#page=8) 在任意 \(y\)，取 \(v|L,v^*=v B/(v,B)^2\)，给
\[
 \ll (1+|t|)^C A^{o(1)} S\frac{(E,B)}{B}\sqrt{\frac{1}{yq}} .
\]
这里入端 \(S\sqrt L\,(m,v)/\sqrt{Lv}\) 与非零出端 \(\sqrt{1/y}/\sqrt{L v^*}\) 相乘；\(vv^*=B(v,q)^2\)。出端 \(k\ne0\) 在 \(|k|\le (1+|t|)/y\) 以内用 \((k,v^*)\) 的实际非零倍数，之外取 Bessel 真尾；\(y>1+|t|\) 仍满足所列界。乘 \(|\tilde k_\nu(t)|\) 后可积。由 \(\int_{1/\sqrt L}^\infty y^{-1/2}dy/y=2L^{1/4}\) 及 (1476′) 对 \(B\) 而非 \(q\) 使用，本型归一至多 \(\lesssim J^2(1+G^2)/(S C_*B)(B/q)^{1/4}\lesssim J^2(1+G^2)/(S N^2)\)。例如 \(B=D\) 额外共享因子恰 \(\gamma^{-3/4}\delta^{-1/4}\)。不把允许消失的非零出频负误认作需另还的 \(y^{1/2}\)。

## 3. 真全周期与旧空间，非负谱筛仅用于交代余式

设 \(f\) 是 \(L\) 上 \(L^2\)-单位的 Maaß 尖点向量，对全部 \(W_\rho,\rho\mid L\)、反射及好位 Hecke 同时对角。真 \(y\) 周期在 \(0,\infty\) 两端指数收敛（在0用 Fricke）。它在原未折母和折半的两个臂完全吻合：
\[
 \int_0^\infty f(W_D(iy))\,dy/y=w_D(f)\,\mathscr P(f),\qquad
 \mathscr P(f)=(1+w_L(f))\int_{1/\sqrt L}^\infty f(iy)\,dy/y .          \tag{1477′}
\]
不再要求 \(\log(u/d)+\log(u'/d')=\log(Q/D)\)；所有相重型也逐个消去全 Fricke 负。更细：固定平方自由 exact 级 \(M|L\) 的原始形式 \(f_0\)，取标准未归一零权旧基 \(f_a(z)=f_0(az)\), \(a|L/M\)。每个 \(\mathscr P(f_a)=\mathscr P(f_0)\) 是实变量正伸缩，不付 \(a^{\pm1/2}\)。若 \(\rho|L/M,\rho\nmid a\)，\(W_\rho\) 真互换 \(f_a,f_{a\rho}\)：写 \(W_\rho=\rho^{-1/2}[\rho A_0,B_0';L C_0,\rho D_0]\)，\(H_a=\operatorname{diag}(\sqrt a,1/\sqrt a)\)，则
\(H_a W_\rho H_{a\rho}^{-1}=[A_0,a B_0';L C_0/(a\rho),\rho D_0]\in\Gamma_0(M)\)，反向用 \(W_\rho^2=1\) 在商上。故周期泛函在这个**完整旧空间**上由每个额外 \(W_\rho\) 保持；任一缺素的负方向逐个真零，即使另一个负号使总 \(w_L\) 为正。其余只可能是每个缺素均正的单条直线；原始 \(w_M(f_0)=-1\) 也使整旧系真零。反射奇仍在虚轴逐点零。对余下原始 \(f_0\)，若 \(\rho_{f_0}(\pm n)\) 是 (1468′) 所用 \(\sqrt y K_{it}(2\pi |n|y)e(nx)\) 系数、\(\epsilon\) 是反射号，则
\[
 \mathscr P(f_0)=\frac{1+\epsilon}{4\sqrt\pi}
 \Gamma\bigl(\tfrac14+\tfrac{it}{2}\bigr)
 \Gamma\bigl(\tfrac14-\tfrac{it}{2}\bigr)\rho_{f_0}(1)L(\tfrac12,f_0). \tag{1478′}
\]
证法：先向竖轴上插 \(y^{s-1/2}\)，在 \(\Re s\) 大时以 \(\int K_{it}(2\pi n y)y^{s-1}dy=\pi^{-s}\Gamma((s+it)/2)\Gamma((s-it)/2)/(4n^s)\) 合真 \(n\)；由两尖点指数衰减延拓到 \(s=1/2\)。旧正组合的周期只乘其**在实际正交归一中的系数和**，不假每个旧向量都满足 \(\rho_f(k)=\rho_f(1)\lambda_f(k)\) 在坏素。

取 \(\psi\) 非负偶降的紧支平滑概率，\(a=.480,\ R_0=1.750\log A\)，\(g=\psi*[\frac{a}{2\sinh(aR_0)}I_0(a\sqrt{R_0^2-v^2})1_{|v|\le R_0}]\)，用 \(-R_0^{3/2}(\pi\sqrt2)^{-1}\int_{d(i,W)}^\infty g'(v)(\cosh v-\cosh d(i,W))^{-1/2}dv\) 作 \(\nu\) 的双曲面积密度。见 rawsixunmarkedsphericalabel (1)–(3) 或 [Zagier §2 (2.20)–(2.22)](https://people.mpim-bonn.mpg.de/zagier/files/scanned/EisensteinSelberg/eisenstein-selberg-I-978-3-662-00734-1_11.pdf#page=17)：径密度非负，支持 \(R_0+1\)，固定小球下界 \(\gg1\)。乘子为 \(R_0^{3/2}\hat\psi(t)a\,\sinh(R_0\sqrt{a^2-t^2})/[\sinh(aR_0)\sqrt{a^2-t^2}]\)，根号零取连续值。故
\[
 M_\nu\lesssim A^{.372941},\quad
 |\tilde k_\nu(t)|\lesssim_B A^{-.840}(1+|t|)^{-B}\ \ (|t|\ge a),\qquad
 |\tilde k_\nu(i\vartheta)|\lesssim A^{1.750(\sqrt{a^2+\vartheta^2}-a)} .             \tag{1479′}
\]
\(t\) 实低档无幂税。

把 (1471′) 的好/坏 \(k\) 两份原方法用于 (1474′) 的 \(y\ge L^{-1/2}\)，令 \(q_{\rm eff}=1/y\le\sqrt L\)（此非 \(q=Q,D\)）。实际实核在出端变成 \(\sqrt yK_{it}(2\pi|k|y)\)。对 \(1\le q_{\rm eff}\le\sqrt L\)，原正筛只用 \(K\ll(1+|t|)q_{\rm eff}\) 或迅速尾和 \(q_{\rm eff}^2\le L\)，故好位四范 \(B_*(1+A/L)^{1/4}\) 及坏位二范 \(B_* A^{7/64}/\sqrt{X_b}\) 都一致，\(B_*=N^2J/(SC_*^{3/2})\sqrt{1+JC_*/N^2}\)。实 \(dy/y\) 只对数。\(q_{\rm eff}<1\) 时 \(K\ge1\)，以真 \(K\)-Bessel 尾 \( (1+|t|)^C(1+K/q_{\rm eff})^{-4}\) 另留至少 \(q_{\rm eff}\) 的可积因子；互补档亦同。入端 \(X_E\) 与输出 \(X_k\) 的无几何模谱筛见 (1471′) 和 [Pascadi (3.28)–(3.29)](https://arxiv.org/pdf/2404.04239#page=17)，互补仍多 \((S^2/A)^\vartheta\)，乘 (1479′) 后端点 \(0,-.044080\)（凸性）。奇/负及旧局部符号的消项只在整半轴之和说，不截单个 \(k\)。

几何零指数至多 \(.372941+.172660-.81980<-.27419\)，两水平 DC 最坏 \(.372941+2(.172660+.047760)-.81980<-.006018\)，非零连续更小。所有高实尖点 \(.827445-.840=-.012555\)；\(C_*\) 含至少三枚真素时，低实/互补也如 (1471′) 支付 \(\le-.012330\)。原平方父保守总净误差 \(O(A^{-.0060+o(1)})\)。只在此足够父上，同一个 \(a_z\bar a_{z'}\) 的余式成为
\[
 \frac1{N^4S^2}\!\!\sum_{\substack{z,z':\ E\ne0\\C_*\text{至多两素}}}
 a_z\bar a_{z'}\!\!\sum_{\substack{M|L,\ f_0\ \mathrm{new}(M),\
  \epsilon(f_0)=w_M(f_0)=+\\\lambda_\Delta(f_0)<1/4+.480^2}}
   \tilde k_\nu(t_{f_0})\,w_D(F_+)\,
   \langle P_{AE,L},F_+\rangle\, \mathscr P(F_+).                         \tag{1480′}
\]
每源 \(F_+\) 是 \(L\)-级唯一全缺素正的**单位**旧向量，方向为 \(\sum_{a|L/M}f_0(a\cdot)\)，保持真实 \(W_D\) 号（原始 ramified 处无需逐正）。\(\mathscr P(F_+)\) 真由 (1478′) 给；不把 \(\rho_{f_0}(1)\) 略掉。可令全部 eigenbasis 实，等价地保标准复共轭。原 \(.350\) 父是 (1472′)，不是 (1480′) 的另一个投影条件；这里只依同一个固定 \(A\) 的中央第一矩，未证一般正号中心值相消，未证第一盒闭合。
