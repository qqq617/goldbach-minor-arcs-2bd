# #478 真共同 B：已付导子的实窗拼合和精确 \(\nu\) Fourier 支撑

本注只拼合同一真全纯 top、unit-h 双中心、full-window 低度 subtraction 后的原共同 B 余件。沿 [绝对异常 b](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9909644c)、[真 unit-h](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c5399fb7)、[双局部 .266000](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8f254997) 和原小非单位桥（包括其 .266000 扩展）。真四素数、原 \(D\) 截断、\(\epsilon\) 符号、同一归一和之后的 \(q_s,q_b\) 定义均不改。此处填的是这些**已证 conductor 范围**的有限过渡实窗及很小 \(|b|\mu_0/A\) 的接缝；高真双局部 \(q_b>.266000\) 不由本稿付。

取两个固定幂
\[
 \omega=10^{-10},\qquad \delta=10^{-8},\qquad E=A^\omega.
\]
原真正大几何对 \(\mathcal X\ge E/2\) 可用其任意固定幂版（真谱高度和各 Schwartz 割取比 \(\omega\) 更小的固定幂）。在 \(\mathcal X\lesssim E\) 内用 \(\lambda_*=E r B_0 g/K,\ \mu_*=E B_0p/Y\) 只作 real Fourier 的**绝对**大罩，\(p=rs\)；不要把此 E 再乘进实际 j 对偶 ν 长。有限几何大尾、full-window 低次数的原预算仍有效（新 \(\omega\) 小于旧 .000100）。所有过渡切分可取同一个 smooth dyadic partition，先在真 full-window 作原低度，绝不在某个 q 或 b 子掩码上倒调低度。

## 1. 精确先做 j Fourier 后的 \(\mu\) 连续 Fourier 反演

在非零 b 主图，保持同一个真实 \(k/K,m/Y\) smooth 正 annulus（原轴/辅助旧谱已恢复），精确重 Petersson 双 Poisson 的横向相位含
\[
 e\!\left(-\frac{\lambda k}{Cg}-\frac{\mu m}{Cs}\right),
 \qquad Cs=pB .
\]
小非单位桥的 j 真级数模为 \(\widetilde M\)（\((A,b)=1\) 时 \(\widetilde M=|b|p\)）。令 \(b,\lambda,B\) 等其余变量固定，以实际行列式
\(j_0=-(A+\epsilon b\mu)/B\) 作 j Fourier 改元，Jacob 是 \(|b|/B\)。原相位与 j Fourier 耦合为
\[
 e\!\left(-\frac{\mu m}{pB}+\frac{\nu(A+\epsilon b\mu)}{\widetilde M B}\right).
\]
先在这一有限光滑 arch 积分做 \(\mu\) 连续 Fourier **反演**（\(\mu\) 横向 Fourier 可积，原 m 帽是真固定紧 smooth）即精确选择
\[
 m_*=\frac{\epsilon b p\nu}{\widetilde M}.
\tag{1}
\]
归一 \(dm/Y\) 导出 \(pB/Y\)，与 \(|b|/(B\widetilde M)\) 给 \(|b|p/(\widetilde M Y)\)，留下 \(e(\nu A/(\widetilde M B))\) 和一维 k Fourier、原真实核在 \(m=m_*\) 的值。先 Poisson 的固定 h 位移 \(e_p(-\epsilon\operatorname{sgn}(b)d_1\bar d_3\nu\bar h)\) 和同一 B 逆元相位均不动。没有在 \(\mu\) 积分内先硬切波尾；\(\mu_*\) 只用在其它不取该 Fourier 反演的**绝对几何**计数。

故真实 \(m_*\asymp Y>0\) 给精确 \(\nu\) 支撑和符号。特别 \(\nu=0\) 在此完整 smooth chart 本来为零，旧单独端点估法保守无碍。若 \(q=M_2/(\nu,M_2)\), \(M_2=\widetilde M/c_A\)，写 \(\nu=(M_2/q)\nu_0\)，则
\[
 0<|\nu_0|\asymp \frac{Y c_Aq}{|b|p}
\]
（单位 b 时 \(c_A=1\)）。这是未含 E 的真有界整数范围：任何非空倍长的位置数 \(\ll\) 这个上端，没有 +1 自由原点。对原 .266 双局部时 \(q=q_b p,\ |b|=D_* q_b d\)，它恰是 \(|\nu_0|\asymp(d_3/d_1)Y/d\)；原 \(1/D_0\) 的 \(\nu\) 计数抵消**原样**成立。原 proper-local 的 unit-h 精确零也没有依赖新实窗。

## 2. 固定导数与任意尾的分开预算

写 \(u=k/K,w=m/Y\)。原实 annuli 固定正紧，\(\mathscr J\) 为真实整数权 \(J_{\kappa-1}(4\pi\mathcal X\sqrt{uw})\)，或之前已合法取的权二首项。对任意固定次数 \(a,b,c\)，在 \(\mathcal X\lesssim E\)
\[
 |\partial_u^a\partial_w^b(\mathcal X\partial_{\mathcal X})^c
       (\mathscr J/\mathcal X)|\ll_{a,b,c}E^{a+b+c}.
\tag{2}
\]
真整数 Bessel 对实自变量的固定导数由圆积分有界，\(\mathcal X\lesssim1\) 时还用 \(J_\nu(x)=O(x)\) 对整数 \(\nu\ge1\) 一致；\(x^jJ_\nu^{(j)}(x)\ll_j x\) 对小 x 的 \(j\ge1\) 由同一导数界。故不假称 \(\mathcal X>1\) 时原核丢失一因子，**原 Fourier 外尺度仍是** \(\sqrt{KY/A}\mathcal X^2\) 乘 \(\mathscr J/\mathcal X\) 的归一实积分。

令归一横向频率 \(\lambda/\lambda_*,\mu/\mu_*\)。原 Fourier 坐标带 E，故对一个横向变量增加一次积分分部，相当于除 \(E\) 乘其归一频率；(2) 的相应导数增加至多一个 E，二者抵消。对不微分的绝对几何 Fourier 帽，可任意取多阶横向 Schwartz 而无 \(E^{\text{尾阶}}\) 的损失。做固定的 \(i\) 个 \(B/B_0,d/D_0\) 导数（在实际非单位 AP 中 \(B=B_1 d_1\) 同一比例）时，链式推导 \(\lambda K/(Cg)\) 的导数除了 E 乘归一横向频率外只有 \(O_*(1)\) 或同量多项式，增加 fixed 次横向分部吸收它；所以任意横向衰减后的损失仍至多 \(E^{4i+4}\)，与所要的尾阶无关。RS 阶 j 反演的 (1) 还保证 \(w_*=m_*/Y\) 的 d 归一导数在实际紧 \(w_*\) 区间内是 O(1)（固定 \(\nu_0\) 时线性）。其它原 \(u,n\) 积分和真实 Mellin modes 仍用原有限 Schwartz 和。

对好实窗取 smooth partition \( |b|\mu_*\gtrsim A^{1-\delta}\)。其中实相位
\[
 \left|\frac{\nu A}{\widetilde M B}\right|
 \asymp \frac{A}{|b|\mu_0}
 \lesssim_* E A^\delta
\]
用 (1) 的真 m 上端；每个固定 B 归一导数多这一量，固定 \(\nu_0\) 的 d 相位仍独立 d。转接 cutoff 取 \(\chi(|b|\mu_* A^\delta/A)\) 的固定倍率版，变换 d 时 \(b\) 在线性 dyad 上，导数不生另一 \(A^\delta\)。所以原两次离散 AP 完成需要的 \(B,d\) 混合导数至总阶 8（各三次 Schwartz 加两个固定 cutoff）可全罩于 \(E^{64}A^{8\delta}\)。单边 B 完备同样或更小。式 (1) 已给 \(\nu_0\) 真有限带，d/B 两个 nonzero Fourier 尾只需原 \(\sum_{k\ne0}(1+|k|/W)^{-3}\)（包络导数取到四次也足），无需无限加同一 E^C；\(\lambda,\mu\) 远尾在**不用 (1)** 的绝对图中按上一段取任意阶。因而可享足够保守的固定余量 \(A^{1000(\omega+\delta)}\)（指数 .0000101）。这并非用一个任意导数阶数的 \(O(1000)\) 代替真实需要。

## 3. 原坏窗的补齐与其它真实量的损失 ledger

只为核算绝对形状，在去掉任意负幂的 \((\lambda,\mu)\) 远尾后，\(U=|b|\) 的真上端变成 \(U\lesssim_*E B_*/\mathcal X\)，其中 \(B_*=\sqrt{AY/K}\)。因此 \(U\mu_*\lesssim_*E^2 A/\mathcal X^2\)。若 \(U\mu_*\lesssim A^{1-\delta}\)，按异常 b 稿的真实 determinant 瓦片，用 \(\rho=U\mu_*/A\)，仍在同一 \(j_0= -A/B-\epsilon b\mu/B\) 移动中心上，mesh \(\rho B_0\)，小于一个整数也只用半开实瓦和已计端点。主部乘 \(\mathcal X^2/A\) 至多 \(O_*(E^2 A^{-\delta})\)，严格负因 \(2\omega<\delta\)。Weil 误差 \(\mathcal X^2 S U^{3/2}/(\rho A)\le O_*(E^2 S B_*^{3/2}/A)\)；线性项如原正下端的 \(\mu_*\) 且 \(B_0\) 只少一 E，仍远负。故该极小实 b 窗已付，平滑相交处双估均可。其它异常 \(b=0,(b,rs)>1,D_b>A^{.001}\) 的原绝对主误差至多额外 \(E^{4}\)，真 h AP 或大 \(D_b\) 的节省不变；weighted W° 除数顺序和 raw h₀ 零位置仍用同一证明。较早已绝对付款的极大几何不在本窗重复估。

在好实窗 \(U\mu_*\gtrsim A^{1-\delta}\)，于是
\[
 U\gtrsim_* A^{-\delta}B_* \mathcal X/E .
\]
.266 的短 B 误差界中 \(\mathcal X^2/U\) 至多旧实际上端多 \(A^\delta E^2\)，长项的 \(\mathcal X^2B_0/U\) 多 \(A^\delta E\)；大 a 真双 AP 的 B 主长度 \(B_0\mathcal X^2\) 只多 E、+1 端点只多 E²，而 (1) 的 \(1/D_0\) 与 d 计数严格不变。小非单位 \(D_*\le A^{.001}\) 的投影保持原已付的至多 \(D_*\) 短/长因子，不进大 a 两条。低 q、含 r/s 的中阶 h 乘积以及真正 proper-local 零也完全同一频率/模检查；对其 B 完成或 AP 只增加上节固定导数损失和 \(\mathcal X^2\le E^2\)。因此统一的 \(A^{1000(\omega+\delta)}\) 足以罩住所有这些影响，远小于已付几何最窄 −.000373（各已付款项仍留独立可取的 \(A^{o(1)}\)）。极小实窗的自己的 \(-\delta+2\omega\) 则用绝对不微分预算，不收取上述完整 mixed derivative 税。

结论只补实窗：先前同一余件的已付导子范围现在无 \(1\) 到 \(A^\omega\) 的过渡缝或 \(|b|\mu_0/A\) 的有限幂接缝；依旧剩 \(q_s=rs,q_b>A^{.266000}\) 的普通有号核心，未闭整个 #478 或冻结命题。


确切的「原 μ 全变换」接口：在 [全窗 Hecke–ANOVA §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/61a5b5e3) 中，原 k/m 真实谱轴与辅助旧源已作独立比较，故重 Petersson 的 \(k,m\) 两列为完整整数上的共同 smooth annuli；完整 κ 核的原双 Poisson 产出的 \(\lambda,\mu\) Fourier 函数必须保留，全窗引理明确不 impose \(\lambda,\mu,j_0\) 的硬帽。这里沿那个同一函数及后续已经证明确实同窗的 \(W^\circ\) 谱替换。若将绝对 count 的任意小幂 μ 截尾插回这个 signed integrand，式 (1) 就不再是 exact，本文没有那样做。因 μ 是 j 的连续实变元，\(m_*\) 只须落在原正实 smooth annulus，不需为整数；\(\epsilon b\nu\) 必是正号以有贡献。对 d 变化的双局部批次 \(w_*=m_*/Y\) 在固定正紧支撑上线性，且它的归一 d 导数有界；对固定 \(\nu\) 的 B 变换 \(w_*\) 实际与 B 完全无关。