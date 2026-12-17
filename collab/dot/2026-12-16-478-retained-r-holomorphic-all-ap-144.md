# #478 所有 AP 导子、所有 a 的真全纯长带：两份不同的小参数增益

沿真 #478 高左低 D 六坐标小框及 [真实原变化](2026-12-16-478-retained-r-beta-voronoi-zero.md)、[真右旧源](2026-12-16-478-retained-r-true-right-old-al.md)和[真双本原 β](2026-12-16-478-retained-r-long-beta-local-means.md) 的同一个保留右列有号谱式。仍是 \(L=rr'st\) 真四右新、\(q_*=aL,\ C_0=cL,\ c|a\)，原右单位 k/m、\(h_{\rm tw}\ne0\)、β 双本原。这里**不分 AP 主/非主与导子**：保留每个真实 \(\sum_{g\sim G,a|g}e_g(k\overline{rr'})/g\)，不缩 \((k,g)\)，包括一切平方自由原 \(a|g\)。全纯权二及以上付整个截止 \(Y\lesssim S^2 A^{.144000}\) 的长带；偶权至少四至 \(S^2 A^{.145500}\)。可另外付下面明确 G/raw-n 条件内的**完整实际** Voronoi m 支撑。Maaß、一般 true top、全局修正皆未处理；不使用原 AP 拆成 Dirichlet 特征再丢其相位的估计。

## 1. 两份实际全纯 Bessel 在不同阶段

固定真 \(g\asymp G,\ |k|\asymp K,\ |n|\asymp M,\ z=M/(HS^2),\ p=rs,\ R=p/H\)，取原真实分离的实模式。原 Kuznetsov 的全纯谱权 [Pascadi (3.18),(3.25)](https://arxiv.org/html/2404.04239#S3.SS3) 含 \(\int \Phi(x)J_{k_{\rm wt}-1}(x)\,dx/x\)，在第一几何自变量
\[
 \mathsf Z\asymp\frac{\sqrt{AKM}}{N S^3},\qquad
 \mathsf Z^2\asymp \frac K{F S^2}\,z,\qquad AFH\asymp N^2 S^2 .
\]
因此在真 \(k_{\rm wt}\ge2\) 可用 \(\ll_*\min(1,\mathsf Z)\)，在 \(k_{\rm wt}\ge4\) 用 \(\ll_*\min(1,\mathsf Z^3)\)。小参数时 J 幂级数及有限阶归一化导数给真所用正幂；\(\mathsf Z\lesssim_*1\)，界外可把这些上包络直接替换为对应的非负幂。按原论证只保留充分小幂权高与公共 real modes，傅里叶分离保留此小端（不是在大参数再细分到任意高频）。

**另一份不同的核**：原 n 的第一个数字依同一方式 Poisson，非零 h 的确切导子 \(\mathscr C=p q_*\)；由 [Codex #283 式 (4)–(5)](../codex/283-voronoi-on-the-difference-of-two-frequencies.md) 的全纯归一化，第二核变量是 \(\upsilon=mM/(p q_*)\asymp Y/T\)，\(T=p q_*/M\asymp a S^4/(Hz)\)，前因子仍 \(HM/(p\sqrt{p q_*})\)，未混进任何原第一 Bessel。对 holomorphic \(G(w)=(2\pi)^{-w-(k_{\rm wt}-1)/2}\Gamma(w+(k_{\rm wt}-1)/2)\)，(5) 的 Mellin 线移到 \(-3/4\)（一般偶权），权二唯一跨 \(w=-1/2\) 的简单极点给 \(\upsilon^{1/2}\)，余项 \(O_*(\upsilon^{3/4})\)；高权至少四时移至 \(-7/4\)，权四可能跨 \(-3/2\)，故 \(O_*(\upsilon^{3/2})\)。分母 reciprocal Gamma 没有新极点；没有把固定权次幂藏入长度。有限阶归一化导数/原实分离模式仍服同界，Stirling 仅用小幂的真权高。双本原投影在同一个第二核与 h 模式固定后进行，不更换原相位或实际 h 帽；其 \(\beta_{D_2\bullet}\) 的完整周期界沿用 920ec229 和后续证明，\(\|\beta_{D_2\bullet}\|_2^2\ll_* (Y/D_2)R\)（本注长带下端 \(S^2A^{.043}\)，\(D_2\le a\ll F\) 仍给 .014749 余量）。于是吸收 \(\sqrt{D_2}\) 后，前因子乘 β 二范数为
\[
 H\sqrt z\min(1,Y/T)^{w/2},\quad
    w=2 \ (k_{\rm wt}\ge2),\qquad w=4\ (k_{\rm wt}\ge4).
\]
确切地说 \(Y<T\) 时 \(\sqrt{Y/T}\) 从二范数长度来，乘新的 Voronoi 小端，不是再用第一 Bessel；\(Y\gtrsim T\) 到 \(T A^{o(1)}\) 以小幂包住，外尾由正 Mellin 线任意大、真实权高界和普通 LS 取任意负幂。所有真实长 m dyad 包在此支撑，原更短 m≤.043 用既有支付。

## 2. 在每个真层分别估两列：AP 全体的直接加性大筛

原第一列 \(\alpha^{(a)}_k=\psi(k/K)\sum_{g\asymp G,a|g}w_g e_g(k\overline{P_o})/g,\ P_o=rr'\)，实模式固定后 \(|w_g|\ll_*1\)，g 与所有真右素数互素。保留原右 k 单位作为许可子列，另保留 \(D_1|Ak\) 的真正旧条件。置 \(d_A=(D_1,A),d_0=D_1/d_A\)。可直接逐真 \(C_0=cL\) 作 Hecke 反演提出 \(\lambda_f(A/d_A)\) 的有限除数族，真全纯源由 Deligne 统一 \(\ll_*1\)（坏质数本原系数至多一）。任何共同除数 \(v\) 只把 k 限于 \(d_0 v\) 的倍数，\(v\) 真为固定 A 的除数。存在 \(k=d_0v j\) 时，固定 \(\delta=(g,d_0 v)\)；不同标签 g 给不同的既约分母 \(g/\delta\)。其最小圆距 \(\gg a\delta/G^2\)，因整组 g 都是 a 的倍数（\([g,g']\le O(G^2/a)\)，去同一 δ 后约成 \([g,g']/\delta\)）。δ 是单个固定 \(d_0v\) 的除数级选择，即使 \((g,k)>1\) 原相位仍精确。每组 \(\sum_g |w_g/g|^2\ll_*1/(aG)\)，直接加性大筛给
\[
     \|\alpha^{(a)}_{d_0v\bullet}\|_2
        \ll_* \sqrt{K/(a d_0 G)}+\sqrt G/a .
\]
非空短端和任意单位掩码只缩平方和。此处未在变层时把不共用的相位当共用；这是每个真实 \(r,s,r',t\) 上的独立范数。

原真层 \(C_0\ge L\asymp S^4\)，α 与 β 长均远小于 L（在真实原 raw n 删除 \(z\gtrsim_*A^{-.110}\) 后，\(T\lesssim_* F S^2 A^{r_0+.110}\ll S^4\)，\(r_0=2\sigma-h\)；若仅取绝对带甚至无需这个 raw n 条件）。所以分别在**真实**源上对两列用 H，不合并成乘积给长度税。第一边 Deligne 不由 Maaß 界外推，第二边真 beta 不动 projection；没有为了共用层而需要补任何 moving k/m 筛。旧正规化因子 \((c/a)\sqrt{D_1D_2}\) 同此前，\(\sqrt{D_2}\) 已被 β 周期抵，留下第一项 \((c/a)\sqrt{d_A}\sqrt{K/(aG)}\le\sqrt{K/G}\,a^{-1/2}\)，因 \(d_A\le D_1\le a/c\)。第二项 \((c/a)\sqrt{D_1}\sqrt G/a\le\sqrt G/a\)。二者各乘原第一 Bessel 的 \(\sqrt{K/(FS^2)}\)，以 \(K\lesssim G S^2\) 付真实小端；第二相对至少额外 \(\sqrt G/(S\sqrt a)\)，不会吃掉紧幂余量。真正 c、D1、D2 和 A 的固定除数选择仅次幂；a 不是固定原 g 的除数计数，下一节真实按 a 求和。

## 3. 原归一、绝对窗与完整的部分 raw-n 支持

原几何外 \(NS\)，四真右位置 \(O(S^4)\)，目标 \(N^2S^4\)，故相对主成本
\[
 \ll_*\frac{H S^2}{N}\,
        z\sqrt{G/F}
        \sum_{a\ll G} a^{-1/2}\min(1,Y/T_a),
 \qquad T_a\asymp a S^4/(H z).
 \tag{1}
\]
更高原全纯权可将 min 的幂取 2，并将前面 \(z\sqrt{G/F}\) 加强为 \(z^2(G/F)^{3/2}\)，这里后者仅按上包络常数。全 a 用绝对截点 \(Y\le S^2A^y\) 时 \(Y/T_a\lesssim a^{-1} z A^{y-r_0}\)，\(r_0=2\sigma-h\) 真各角最小 .147153。权二和权至少四的两种指数分别由 \(y=.144000,.145500\) 给出
\[
 \max(h+2\sigma-\nu+y-r_0)=-.000240,\qquad
 \max(h+2\sigma-\nu+2(y-r_0))=-.000403 .
\]
两种均有绝对收敛的 a 和（分别 \(a^{-3/2},a^{-5/2}\)），因此没有额外 \(G^\theta\) 或原 g 除数计数偷用。小 raw z、G 和 K 只帮助，两份小参数作用于不同变换。

(1) 还给两个**完整真 m 支持**条件，按包括真实 Schwartz 尾后的上包络 \(\min\le1\)：
* 只选真 a=1 原分支，\(z\sqrt{G/F}\lesssim A^{-.003200}\)；
* 同一真 G/raw-n 分块的所有原 a，\(zG/\sqrt F\lesssim A^{-.003200}\)，用 \(\sum_{a\ll G}a^{-1/2}\lesssim\sqrt G\)；例如 \(z\lesssim A^{-.017400}\) 对全体 G 成立（真 \(f\) 最大 .028251）。   
两者不另外切绝对 \(Y\)，相对最差 \(h+2\sigma-\nu-.003200=-.000277\)，例示 raw-n 截点的最差 -.0003615。真实原右单位、β 双本原和已付旧源在这些条件内都保持；没有变平方比较、没有把高导子的投影和既有部分得分重复相加。一般 \(Y\) 顶部与大 G/raw M 的交集及全部真正 Maaß 仍需处理。


[Exact AP spacing, contour pole crossings and closed-corner checks](check_478_retained_r_holomorphic_all_ap_144.py).
