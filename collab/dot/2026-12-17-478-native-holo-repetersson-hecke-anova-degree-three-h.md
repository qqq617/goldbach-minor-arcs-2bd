# #478 真全纯 Hecke–ANOVA：三中心因子，实际 h 包络正交

仅续 [同一真级数的 ≤2 度付款](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/61a5b5e3) 的同一原 #478 强左格。保留真 \(r,r',s,t\)、原全纯核（可取权二真正小 \(\mathcal X\) 首项）、完整整数载体、有限 C 截断、原真实 q1 轴/辅助旧源与人工大 gcd 付款、\(D\mid A\) 的小 unit-IE。这里在现有通用 Maass Hecke operator bound \(\theta=7/64\) 上，仅用真 h 的跨包络正交，支付四条件展开的**度 3**。未使用纯权二投影或假定 Deligne 可以直接作用于截断后的全谱。度 4 仍未估，不推出原冻结命题。

## 1. h 真系数、被动项和共用 arch 函数

保留度 3 有中心的真素数集合 \(J\)，在它内 exact inclusion-exclusion。保留少于三个指示的 terms 与原 ≤2 稿相同，并重新带着正确的 \((\ell+1)^{-1}\) 权，已有固定幂负余量；只需控制 \(I=J\) 的实际三素 projective transport。**不**向被动 prime 重投影 B 单位。固定 \(r,r',s,t,g,D,K,Y\)、真正几何 C dyad、原全纯权和各个原 real modes。真正 h 长 \(0<|h|\ll_*R=S^2/H\)，以任意小幂扩窗且保证 \(2|h|_\max<\min(r,r',s,t)\)，因真 \(h_0-\sigma\ge .000442\)。真远尾沿原非零扭转付款。

在原数字 Poisson 和完整 Voronoi 中，除真实相位 \(e_{rs}(\pm m\bar h)\)（在新图变为左线）外，h 的其余影响都在归一实比例 \(h/R\) 的真光滑帽；已经允许的共同 Fourier/Mellin 分离在固定 h-independent modes 后，把这些帽的 h 依赖放进一个复数 \(\beta_h\)。具体用原 [长 β 双本原归一](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/920ec229) 及 [保留列全原样](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/70d941dd) 的相同 h、m 上端；对联合 smooth 帽先在归一 \(h/R,m/Y,k/K\) 各坐标分离，任意固定阶原导数给模式的 Schwartz 权。固定有限 mode 后 \(\sum_h|\beta_h|^2\ll_* R\)（如实保留 mode 衰减）；不是宣称真 h 帽独立于 m，也不替换原 h 符号。原 CRT 不含任何其它 h-dependent 现实窗；尤其真实 B dyad、Fourier k/m annuli 和 Mellin 变量不随 h 选择。由度≤2 基稿的 Bruhat 公式，归一卷积函数 F 对这同一 h 系列完全共用，局部 Sobolev 模板也由同一个原实坐标固定。若任意额外 h-dependent signed 窗被加到核内，以下共用结论不可直接迁移。

## 2. 真 h 包络互不相交（不是随机准正交）

令 \(N_I=\prod_{\ell\in I}\ell\)，\(g_L=a(\ell_0)\)，\(\ell_0^2=p/Y\)。对每个真实 h 用任意 \(a_\mathrm{out}(h)\in{\rm SL}_2(\mathbb Z)\) 送 e1 到该 CRT 输出线；点 \(x_h=a_\mathrm{out}(h)^{-1}g_L\) 在 \(\Gamma_0(N_I)\backslash G\)。其局部 Sobolev 分布用同一个固定紧模板 \(U\) 平移、periodize；模板可以取得与 A 无关。两个这样支持若相交，则有整数 \(\gamma\in{\rm SL}_2(\mathbb Z)\) 将 \(u(h_2)\) 送到 \(u(h_1)\) 的真局部线，同时 \(g_L^{-1}\gamma g_L\in U U^{-1}\)。由 \(\ell_0^2\ll1\)，上右整数必零、对角皆 \(\pm1\)，即 \(\pm \begin{psmallmatrix}1&0\\c&1\end{psmallmatrix}\)，\(|c|\ll Y/p\ll_* S A^{.0032}\)。行列互反不改同余以下结论（c 取相应符号）。实际输出线：在 r,s 为 \(W(h,1)=(1,-h)\)，在 r′,t 为 \(W e_2=e_1\)。于是
\[
 c\equiv h_2-h_1 \pmod{\ell}\quad(\ell\in I\cap\{r,s\}),\qquad
 c\equiv0\pmod{\ell}\quad(\ell\in I\cap\{r',t\}).
\]
* 若 r,s 两者共在，\(rs\asymp S^2\) 大于 \(|c|+|h_2-h_1|\)，故 \(c=h_2-h_1\) **整等**；至少一个 r′/t 也在，且 \(|h_2-h_1|<\min(r',t)\)，故 \(c=0,h_1=h_2\)。
* 若仅一个 r/s 在，则 r′,t 两者都在，\(r't\mid c\) 与 \(|c|\ll_*S A^{.0032}\ll r't\) 给 c=0；再由 \(h_1\equiv h_2\) 模真在的 r 或 s、短 h 支撑，得相等。

故左端 true 包络的支持在商空间互不相交，**包括**其各个局部导数模板。同一 h 的自重数是固定有界（相同论证 c=0，只可 ±中心）。把点评价写为同模板的阶≤2 导数和后，对每个导数标签逐个求和 \(\sum_h\beta_h U_h\)，其 \(L^2\) 范数 \(\ll_* (\sum_h|\beta_h|^2)^{1/2}\ll_*\sqrt R\)。原 per-h 绝对和的 \(O_*(R)\) 被真正严格替换为 \(\sqrt R\)，无需声明一组 cusp packets 随机正交。右点仍固定 g 的原 Sobolev 宽度（\(N_I\asymp S^3\) 时有界）。Hecke \(T_{A/D}\) 与原右卷积/左右微分仍是**同一个**作用，不能把 h 包络和放入另一个未付谱 norm。

## 3. 三度归一及剩余

原同一个 F 的 Haar 均值仍逐个 c′ 为零，整个 h 加权和只在已经去常数的 Hecke operator 上。采用原 \(\omega=.000100\)，四阶 norm ≤ \(A^{64\omega+o(1)}\)。真正 \(|I|=3\) 的归一指数是基稿的
\[
 -\tfrac12+\theta+3\sigma+64\omega-\tfrac12r_0,\qquad r_0=2\sigma-h_0,\ \theta=7/64.
\]
在同一严格 64 个独立角最大分子 \(-1899712\)（分母 \(128\cdot10^6\)，约 \(-.014842\)），无趋近零的自由条件。旧人工大 gcd/单位/旧源误差仍各自先付；被动更低次数直接沿基稿，不重复用 h 正交。组装后付真正全纯重展开的小参数和过渡的中心次数 0,1,2,3。**四条件同时中心时并未得到负幂**：若只加本稿 h 因子，差距仍正；另外 g 的有限正交和全纯 κ 投影必须各自证明，不从这里推断。原低 m/大几何等已付结果的范围不变。

[Independent packet-overlap and exact corner audit](check_478_native_holo_repetersson_hecke_anova_degree_three_h.py).
