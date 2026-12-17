# #478 保留右列：原 Maaß 真稀疏谱的例外参数加权与通用中长 m

只处理 [强左正比较](2026-12-17-478-retained-r-strong-left-poisson.md)、[小 G 的原物理付款](2026-12-17-478-retained-r-native-small-g.md) 中同一个高左低 D 六坐标框，仍取四个真正不同右素数 \(r,r',s,t\asymp S\)，\(p=rs,\ p'=r't,\ L=pp'\)，原本原源为 L-new，保留原非零短 h、真 k/m 右单位、β 双单位均值投影。强左阶段已合法消掉原左额外膨胀量，不声称旧比较的 \(a>1\) 谱项分别为零。使用既定 Dirichlet GRH 的真短 Möbius e 系数界。结论覆盖该比较的全部原 AP 导子、原 K（包括大 K）和原 Maaß 奇偶及例外参数，但仅覆盖表列的**绝对 m 上端**。一般顶端 Maaß/全纯、其它 #478 片及冻结命题仍开放。

## 1. 同一真稀疏第一范数的正例外试验

记 \(b\asymp D\le G/d\) 为原 primitive-AP 短腿，\(d\) 为真实本原导子，\(A_0\mid A\) 为原固定指标。按 [4c761edd](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/4c761edd) 式 (1) 在同一真原层展开 \(R_f(1)\lambda_f(A_0)\sum_b a_b\lambda_f(b)\)，固定有限 Hecke 除数 \(v\mid A_0\) 后指标 \(i=A_0 b/v^2\le O(AD)\) 单射、\((i,L)=1\)，其平方和仍是该压缩短腿的平方和。对真实 \(|t_f|\le V_0=A^{o(1)}\) 取 [Codex 005c](../codex/moments/005c-a-test-function-for-switching.md) 的 Gaussian × 消极点多项式 \(h_0(t)\)，令
\[
 h_E(t)=h_0(t)[2+\cos(2t\log E)],\qquad E=A^{.096000}d^3 .
\]
这里 \(E\ge1\)，与本原 d 同步固定在原第一真范数，并非在换层后用。对实谱 \(h_E\ge h_0\)；对 \(t=i\rho,\,|\rho|\le 7/64\)，\(h_E\gg E^{2|\rho|}\)（常数可依固定 005c 权）。对角实积分仍 \(O_*(1)\)。同号完整几何试验为 \(2i/\pi\int_{\mathbb R}t h_E(t)J_{2it}(x)/\cosh\pi t\,dt\)。x≤1 直接幂级数和 Stirling 给 \(O_*(1)\)；下移到 \(t\in\mathbb R-i\) 得 \(O_*(E^2x^2)\)，跨过的 \(\cosh\pi t\) 零点已由真正 \(h_0\) 消去。x≥1 可先在实轴合并 t 与 −t，用 005c §2 的 \(|B_t(x)|\ll x^{-1/2}\)；实轴倾斜因子模≤3，故
\[
 |\Phi_E(x)|\ll_*\min(1,(E x)^2).
\]
005c §1 的移线与反演仍成立：\(h_E\) 偶，消零相同，任何固定水平带上增长至多 E 的固定幂而横向为原高斯衰减；完整全纯变换仍为零。为逐条使用有限几何 Kuznetsov 块，005c §§2–3 同样可用，所需有限阶导数常数至多 E 的固定幂（\(G(w)\) 只添 \(w\mapsto w\pm\log E\) 平移），先把两端二进截断按原多项式尺度和 E 取足够大的幂再去尾。这里不把带 E 的块导数成本乘进 Weil 主估。

将 [4c761edd §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/4c761edd) 中的 \(X_0=AD\) 换成 \(EAD\)。真实 \((i j,L)=1\) 使 \(\gcd(i,j)\) 的每个除数 \(e\) 与 L 互素；按模数 \(c=L e n\) 的平方根积分与远尾求和，单对绝对为 \(O_*(\sqrt{EAD}/L)\)。因此原真 \(p'\) 固定时
\[
\sum_{\text{true }f} w_f E^{2\rho_f}
       \left|\lambda_f(A_0)\sum_ba_b\lambda_f(b)\right|^2
 \ll_* \left(1+\frac{\sqrt{EA}\,D^{3/2}}L\right)\|a\|_2^2,
\qquad
\rho_f=\begin{cases}0&t_f\in\mathbb R,\\|\Im t_f|&t_f\notin\mathbb R.\end{cases}
\]
\(D\le G/d,\ G\le F\) 后附项指数 \(\frac12+\frac32 f+.048000-4\sigma\le-.0002185\)，按独立六角检查。原压缩 b 腿更短不加成本。随后仍只对**真** \(p'\) 求和，给 \(O_*(S^2\|a\|^2)\)。这个试验未用在交换后的谱、旧源、或原先完成的移动右门比较中。

## 2. 原谱两个 arch 因子一起除去倾斜价

保留原两个符号的真实核及两种 Mellin parity。原几何端 \( {\mathsf Z}^2\asymp zK/(FS^2)\)，后一 Voronoi 真长 \(T\asymp S^4/(H z)\)。对同一个原真 f，前 Bessel 本身及平滑归一导数界为 \(O_*({\mathsf Z}^{-2\rho_f})\)；在 \(\rho_f\to0\) / \(t_f\to0\) 的去奇值差商只多出小参数的对数。后一 Mellin 在 \(\Re w=\rho_f+\epsilon\)（可按有限个宽 \(\epsilon\) 的 \(\rho_f\) 段取共同略右直线）估，分子两 Gamma 的极点均在左侧；因此在原完整真实 \(\beta\) 的 \(Y/T\lesssim1\) dyad 前的归一幅度为
\[
 O_*\left(H\sqrt z\,(Y/T)^{1/2-\rho_f}\right).
\]
所用确切 Gamma 与同号/异号原归一见 [#283 (2)–(5)](../codex/283-voronoi-on-the-difference-of-two-frequencies.md) 和 [原真奇偶拆分](2026-12-16-478-retained-r-maass-odd-voronoi-mid-ap-095.md) §§1–2；本注取**完整**两条线，未提出、遗漏或宣称抵消偶通道主要留数。ρ 很小时也由右线统一计价，不另估可能在 0 处相消的两留数。所有 \(*\) 记号允许任意小固定幂；真实长尾仍先由完整变换估。

在原归一 smooth 分离中，先从每个实际有界帽的导数提出上述两个大小。先取原真 dyad \(K,Y,D\) 和固定的 Fourier/Mellin 模式；对应谱标量除以 \(E^{\rho_f}\) 后仍有原任意阶模式衰减，余帽就是共用 \(\chi(j)F(j/X)\) 与原双中心 β，未给任一列加入随 p′ 变化的新索引。可把 \(E^{\rho_f}\) 置于 §1 真第一范数，除过的谱系数在原第二真范数取上确界，**其后**才合法按正性扩张第二边的 \(p'\)。得到提取因子
\[
 H\sqrt z \,(Y/T)^{1/2}
 \max\left\{1,\frac{FS^2}{Kz}\frac{T}{EY}\right\}^{\theta},
\qquad \theta=7/64 .
\]
未改 [acec865d](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/acec865d) 双变后的 Γ、旧权、层 \(P=pl\) 和辅助谱的例外 \(\theta\)。原非平凡辅助 pole 直接用 [743c67ae](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/743c67ae) **全 d/full Y** 的同一共用 β 付款；d=1 两次低真源扣项如旧。原移动右标记仍用原不倾斜公式的全带界。因这两项先前在同一个比较内有严格余量，本注不需把新的第一范数预算移给它们。

## 3. K、Y 和真正规则项的端点预算

原 GRH 给 \(b\sim D\) 上短腿 \(\|a\|_2\ll_*D/G^{3/2}\)，另一腿仍 \(X\le K/D\)。原两边结合的短权因子最多
\[
 (D/G^{3/2})\sqrt X\le \sqrt K\sqrt D/G^{3/2}
 \le \frac{\sqrt K}{G\sqrt d}.
\]
这是未代 K 顶的真正平方根，无需将小 K 舍弃；含例外价括号之后，\(\sqrt K\max(1,K_*/K)^\theta\) 在 K>0 单调递增（\(\theta<1/2\)）。双变后的规则长度税亦随 K 递增，故合法用 \(K\lesssim_*GS^2\) 同时替换。真实共同 Hecke 因子只缩短 \(X,Y\)；当缩短后 \(Y\lesssim S^3/d\) 转回 [acec865d §1] 原规则界，无额外倍数；其余 (9) 随 \(X,Y\) 单调。原 β 的 \(Y\) 位于**压缩前**光滑 \(m\) dyad，平方和的缩短按同一个和范式 \(\sum_v v^{-1/2}\|\beta_{v\bullet}\|\ll_*\|\beta\|\) 复原，未把压缩的某条谱系数当原额外小端。不在 p′ 扩大后重加移动右单位。按 d dyad 的至多 \(A^{2\gamma+o(1)}\) 个原 \((d,\chi)\) 求和，原 \(d^{-1/2}\) 系数仍得 \(3\gamma/2\)，此处无小导子或阶限制。

设 \(y=\log_A(Y/S^2),\,g_*=\log_A G,\,\gamma=\log_A d,\,
\zeta=-\log_A z,\,r_0=2\sigma-h\)；\(\nu=a_{\rm slot}+b_{\rm slot}+c_{\rm slot}\)，\(q_{\rm sc}=\pi+\eta\)，\(f=\nu-q_{\rm sc}+\sigma\)，\(h=\nu+q_{\rm sc}+\sigma-1\)。归一目标仍 \(N^2S^4\)。记 \(\tau=.096000+3\gamma\)，新底指数为
\[
 B=h+2\sigma-\nu-\tfrac12g_*+\tfrac32\gamma-\tfrac12\zeta
        +\tfrac12(y-r_0-\zeta)+
        \theta\max(0,f-g_*+r_0+2\zeta-y-\tau).
\]
真规则余成本依 [acec865d (9)] 为
\[
 E_{\rm good}=B+\max(0,\gamma+(g_*+y-\tfrac32\sigma)/2),\qquad
 E_{\rm bad}=B+\max(0,\gamma+y-\tfrac32\sigma).
\]
好层使用 \(p\asymp U\asymp S^2,\ X+p\lesssim_*S^2G\)，坏层仍是原一个真 p 素数整除辅助 \(l\) 的 \(1/S\) 密度，不将其给真 \(\ell\) 指标。体积 \(L_0/U\) 指数至多 \(g_*+y-2\sigma\)。在较短 \(Y\le S^3/d\) 时原 (9) 之外的单变换规则项本来 \(\lesssim 1\)，故上述 max 同样上包。

\(y\) 减小使 \(B,E_{\rm good},E_{\rm bad}\) 递减（斜率至少 \(1/2-\theta\)），\(\zeta\) 增大使它们递减（斜率至多 \(-1+2\theta\)）。于是仅需检查表给的上端 y、下端 ζ。六坐标各独立有 \(5\cdot10^{-6}\) 半宽，中心 \((.146161,.147033,.147325,.499179,.060769,.147650)\)。自由边为 \(.028000\le g_*\le f,\ 0\le\gamma\le g_*\)，\(\zeta\in[\zeta_{\min},.110000]\)。凸分段仿射各项只需在六坐标的 64 角和 \((g_*,\gamma)\) 的四端 \((.028,0),(.028,.028),(f,0),(f,f)\) 上检查。末两列采用 \(128\cdot10^6\) 单位。
| \(10^6\zeta_{\min}\) | \(10^6 y_{\max}\) | good | bad |
|---:|---:|---:|---:|
|0|84000|−54720|−54720|
|10000|104000|−54720|−54720|
|20000|124000|−54720|−54720|
|30000|140250|−70688|−294720|
|40000|150250|−70688|−934720|
|50000|160250|−70688|−1574720|
|60000|170250|−70688|−2214720|
|75000|185250|−70688|−3174720|
|90000|200250|−70688|−3237632|
|100000|210250|−70688|−2597632|
|106000|216250|−70688|−2213632|

各行 \(y-r_0-\zeta<0\) 显式验证，原 \(Y/T\) 小端统一合法，\(L_0/U\) 最大亦严格负。真旧 \(.043\) 短 m 与真低 raw 项已分别支付；在通常所剩长 m 中，本表给 \(\zeta=0\) 下至 \(S^2A^{.084}\) 的原全 Maaß 通用付款，非仅奇通道或偶残差；在 \(\zeta\ge .106\) 到 \(S^2A^{.21625}\)。即使最高 raw 截止附近，仍不可把此上端与 \(S^4/(Hz)\) 等同。不得据此宣称 H5′ 完成。

[Exact tilted-test and middle-band parameter audit](check_478_retained_r_maass_sparse_tilted_mid_m.py).
