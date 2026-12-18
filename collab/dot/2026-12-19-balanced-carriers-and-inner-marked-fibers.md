# Balanced carriers, joint conductors, and inner-marked Hecke fibers

These estimates retain a single fixed input, with the original weights and prime conditions at Codex baseline `5cde371d`. No intersection is taken between inequivalent positive comparisons.

- For the original full-k PQ balanced geometry, genuine zero-mean affine tests on prime pages and primitive additive tests on composite pages are bounded. The constant signed term is not controlled.
- The shared real-height integral gives an unmodulated bound when the actual product of the two source scales is small. In the main-scale geometry, the two actual peaks yield one genuine reduced integer difference; any prescribed small set of such values is paid without any independence assumption.
- The two original finite phases combine at an actual common inverse modulus with an exact real correction. Low joint conductors, truly reduced additive denominators, and specified rational arcs in the original phase are bounded; the full high-conductor ordinary part is not.
- On a jointly chosen rational representative of the same I‑56 marked traces, with the true inverse density, complete small-integer-lift bands (all k) and specified whole integer-frequency progressions are paid. This is not a bound for the ordinary wide lifts or the complete frequency sum.
- For the single two-large-prime I‑56 mark, the opposite endpoint has two small primes in the true denominator. That gives a full-frequency bound over the stated shorter raw ranges and certain smaller-source balanced ranges, not for the full balanced top box or the other two marked traces.
- Conditional on the written common-source square/fourth-moment input #573(1) and its analytical chain, genuine geodesic incidence pays larger ordinary maximum-divisor bands in four outer directions, with all gcds. The full-size sources near X≈1 and the other marked directions remain open. The written analytic chain is not asserted to be independently certified or Lean-verified here.
- In a genuinely inner-marked direction at the ordinary maximum divisor, the full U=1 physical row is bounded only after subtracting its own complete horizontal reference, which need not be small. Larger U references and specified small ordinary rows are separately bounded.
- A true complete Fricke reversal maps the entire already-estimated U=1 row to an exact fiber, without cutting its potentially large reference. Long raw U bands of the contragredient marked directions are then bounded. The full marked signed central moment is not estimated.

Sibling coordination: the reviewed counterpart HEAD [`7cd35cb`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/7cd35cba0c7c807f4022049e25c00a8a69e2e0a8) is unchanged. See the [preceding batch](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/01170524896640e5e8625728864c00b7135b7621/collab/dot/2026-12-19-geodesic-ranges-and-signed-role-moments.md) for the public estimate and its supporting addendum. No withdrawn full-right or #531 T56° estimate is used. The frozen theorem and Lean proof remain open.

---

## ellrawleftnativeincidence

# 四素中央平衡整轴：本原仿射线的同一原两钟有号分布（原余模可合）

同固定偶 \(A\)、ellrawleftcentralgeodesic 20:37:24 的 A 档 (1) 与 ellrawleftbalancedprogressions 20:47:23 的 (1)–(4)，下称 CG、BP。真实 \(v\asymp |l|\asymp S\)；保 \(1/\mathcal D=1/(N^4S^2)\)、实际完整两臂 \(j,j'\)、所有 \(k\) 的原物理代表（不把下面的图施到逐 \(k\)）。真实 \(p\mid v\) 或 \(p'\mid v\) 已是 BP(4) 的整支；余下 \((pp'dd',v)=1,\ (l,pp'v)=1\)，取各符号/方向，用 BP 的真四色把跨端不等分离。写 \(i=(p,d,g,\ell)\)，\(|p-d|=g\ell>0,\ d,p\asymp N\) 真素，\(g\asymp G\le F,\ell\asymp P\)。两个 \(p,p'\) 来源不交，\(d,d'\) 同理；原匹配系数为常数。下文可给每单元 \((v,l,s,z)\) 的两边分别再选任意只依 \(i\)（不依内部 \(j\)）的模一以下权，这不改变真有号短钟；不准让一个臂的单边权看对端 \(i'\)。\(s\) 为原真紧正相对高度，\(z\) 是真 Fermi 横坐标，\(v,l\) 是原整数。

## 1. 占位二能：尖、尾只在同一原径母各领一次

令一臂的真复振幅 \(B_i=\sum_j a_{i,j}e_{pv}(Ajg/(d l))e(Ajg\,s z/(pdS^2))\)，另一臂同式自身标签（乘积取共轭）；逐 \(i\) 的符号帽 \(a_{i,j}\) 正如 BP §1，必须有原 \(j/J\) 的一致可和光滑模，不是逐 \(j\) 任意掩码。原正测度 \(W_{v,l}(s,z)dz\,ds/s\) 是 BP(1)（正倍档帽，若原固定有界模态则以同位置非负包罩），写 \(\int_*\) 为 \(\mathcal D^{-1}\sum_{v,l}\int W_{v,l}dz\,ds/s\)。有
\[
 {\cal V}:=\int_*\ S\sum_i|B_i|^2\ \lesssim\ A^{-.00329},\qquad
 \int_*\ S\sum_{i'}|B'_{i'}|^2\ \lesssim\ A^{-.00329}.                \tag{1}
\]
此处以及下文最终取安全 \(A^{-.0032}\) 允许原软损。先证。对定 \(s,z,p,d,g\)，真 \((d l,pv)=1\)；若 \(l\) 与 \(d\) 共有因子仍无害。整 \(j\) 的 Fourier 峰给实际有号整数 \(h\)：
\[
 h\equiv A g/(d l)\pmod {pv},\qquad
 \left|h+\frac{Ag v\,s z}{dS^2}\right|
           \lesssim (1+R)\frac {N V}{J},\quad v\asymp V,\quad |l|\asymp B.
\]
\(R\ge1\) 是归一远峰；第 \(R\) 二进环权任意快降。由 \(AJG\lesssim N^2S^2\)，对 \(w=l h\) 有 \(|w|\lesssim NBV(1+R+|z|)/J\) 且 \(w\equiv Ag/d\pmod p\)。\(w\ne0\) 因 \(p\nmid Ag\)；\(dw-Ag\ne0\) 因 \(d\nmid Ag\)。给原 \(p,d,g,w\)，\(|l|\mid |w|,\ v\mid |dw-Ag|/p\) 两个真实整数只给软多数，再读取 \(h=w/l\)。因此在固定 \(s,z\)，先以 \(|B_i|^2\) 的真正光滑 Poisson 包，给定 \((p,d)\) 的 \(g\mid |p-d|\ne0\) 及唯一 \(\ell\)，得
\[
 \sum_{v,l,i}|B_i|^2\lesssim N^2 J^2\big(1+VB(1+|z|)/J\big).
                                                                         \tag{2}
\]
若一远环容多个 \(h\)，可用正快降窗先在每行对 \(h\) Cauchy，其总权 \(O(1)\)（格步 \(pv\)、\(J\ge1\)）；计数上保全部原像。宽尾另用统一逐 \(p,v,l,s,z\) 的 \(\sum_{d,g,\ell}|B_i|\lesssim NG\)：BP(3) 的证明先在每个真的 \(d\) 对整个 \(j\) 取模，才用 \(\eta\) 读 \(d\)，故这里准用各 \(i\) 的绝对和、任有界单边权。 \(|B_i|\lesssim J\)，故 \(\sum_i|B_i|^2\lesssim N^2 GJ\) 逐单元。

在 \(VB\asymp S^2\)，CG §2 的同一实际 Abel 核逐点给 \(W_{v,l}\lesssim (1+|z|)^{-1}\) 且 \(|z|\le A^{.6065/2+o(1)}\)：大 \(|z|\) 时 \(|\epsilon z+(v|l|/S^2)s(1+z^2)|\asymp z^2\)，核距 \(\rho\ge2\log|z|-O(1)\)，从原 \(K_+(\rho)\) 对垂足参数积分只用 \(\int(\cosh t)^{-1/2}dt=O(1)\)；小 \(|z|\) 无需排二次式真零。若 \(|z|>A^\alpha,\ \alpha=.043\)，同一包还含 \(A^{-\kappa+o(1)}\)，\(\kappa=.640(.6065-\sqrt{.6065^2-4\alpha^2})=.0039220737\ldots\)。短段用 (2)，宽段才用上述逐单元粗能，则 (1) 右端在未代数时是
\[
 \lesssim\frac{J^2}{S N^2}+
 \frac{S J A^\alpha}{N^2}+
 \frac{S J G A^{-\kappa}}{N^2}.                                        \tag{3}
\]
十六真角指数至多 \(-.543862,-.003896,-.00329607\)。去掉径衰减的末项可到 \(+.000626\)，并不能笼统当已付。这里是从已核原圆核的新能量；未用模 \(v\) 的猜想均匀。

## 2. 合余模：对整个本原页直接比较，两个原坐标的真重

逐单元选 \(m\mid v,\ m>1\) 满足
\[
              m(1+N/m)(1+NG/m)\ \ll\ S .                               \tag{4}
\]
例如 \(m=v\) 恒可；任意 \(N^2 F/S\ll m\mid v\) 亦可，因为 \(NF\ll S\) 的十六角余量至少 .010662。取
\[
 x_i=\bar p\pmod m,\qquad y_i=g\bar d\pmod m.
\]
这是原物理页真正的乘积坐标：在 \(\mathbb Z/v\) 内原本地频率 \(Ajg/(p d l)\) 对应 \(Ajx_i y_i/l\)；若 \(m\mid v\) 而 \((m,v/m)>1\)，只取该坐标的自然归约，绝不声称有独立 CRT 因子。 \((l d p,m)=1\)；\(g,A,j\) 在 \(m\) 可非单位。给定一个 \(x\) 至多 \(O(1+N/m)\) 个真 \(p\)。给定一 \(y\) 后分数 \(g/d\) 都既约，两个不同者差至少 \(m/O(N^2)\)（分子 \(g d'-g'd\) 是 \(m\) 的非零倍数）；它们在 \(O(G/N)\) 实窗，故至多 \(O(1+NG/m)\) 个，字面相等由真大素 \(d>g\) 读 \(d,g\)。一旦以上三者定，\(\ell\) 已定。对每臂都只取真实存在的记录。

令 \(c_m(h)=\sum_{a(m)^*}e_m(ah)\)。在完整均匀 \(C,B\bmod m\) 上定义
\[
 {\cal Z}(C,B)=\sum_i B_i c_m(y_i-C x_i-B),\qquad
 \mathbb E_{C,B}|{\cal Z}|^2
 \le m(1+N/m)(1+NG/m)\ O(1)\sum_i |B_i|^2.                            \tag{5}
\]
证：先在 \(B\) 真正交使同一单位 \(a\)，再在 \(C\) 得 \(x_i=x_j(m)\)。在同一 \(x\) 纤维合所有真 \(y\) 后只在正平方放 \(a\) 为全部，代有限 Parseval。每 \((x,y)\) 取上述真实最大重即可。此处 \(c_m\) 是完整有号 Ramanujan，不是稀事件概率；不把单位平均替换为任意平移。对第二原色臂同理，故由 (1),(4),(5)
\[
 \int_*\,\mathbb E_{C,B}|{\cal Z}_1(C,B){\cal Z}_2(C,B)|
              \lesssim A^{-.00329}.                                     \tag{6}
\]
包括 \(m\) 随真实 \(v,l,s,z\) 与事前/事后正数据而变，只须 (4) 逐单元有一个一致绝对常数。

## 3. 全 \(k\) 的有号横截函数；本原条件不是虚设

选 \(\alpha_0,\beta_0\bmod m\) 与任意 \(|f|\le1\) 的纯本原加性函数，即 \(f(t)=\sum_{h(m)^*}\widehat f(h)e_m(ht)\)，约定概率 Fourier。三者只看同一物理单元、不可对不同 \(i,i'\) 重新挑；任一端先保分离真实门 \((\alpha_0-\beta_0 x_i,m)=1\) 及对端同门。对两臂的 \((x_i-x_{i'},m)=1\) 记录，真连线
\[
  C_{ii'}=(y_i-y_{i'})/(x_i-x_{i'}),\qquad D_{ii'}=y_i-C_{ii'}x_i\pmod m
\]
唯一。则整个平衡满钟的有号估计是
\[
 \left|\int_*\!\!\sum_{\substack{i,i':(x_i-x_{i'},m)=1\\
        (\alpha_0-\beta_0 x_i,m)=(\alpha_0-\beta_0 x_{i'},m)=1}}
    B_i\overline{B'_{i'}}\,
       f(\alpha_0 C_{ii'}+\beta_0 D_{ii'})\right|\lesssim A^{-.0032}.    \tag{7}
\]
在 (6) 乘模一以下 \(f(\alpha_0 C+\beta_0 B)\)，开两真单位 \(a,b\) 和一个 Fourier \(h\)。完整 \(B,C\) 两均值给 \(a-b=h\beta_0,\quad a(x_i-x_{i'})=h(\alpha_0-\beta_0 x_{i'})\)。右侧是单位才强制 \(x_i-x_{i'}\) 单位（非单位对严格消失，不给其虚构唯一线）；此时两取值唯一且皆单位，余相 \(a y_i-b y_{i'}=h(\alpha_0 C_{ii'}+\beta_0D_{ii'})\)。这是全 \(h\) 同一有界 \(f\) 的恒等，再取 (6)，无 Fourier 一范损失。斜率坐标 \((\alpha_0,\beta_0)=(1,0)\) 没有单边门。\((p-p',m)>1\) 的多条/无条物理线不能误记作 (7) 中的一条。

若取真素 \(m=q\mid v,\ q>C_0 N\)（只需 (4)，不需 \(q>NF\)），则 \(p,p'\) 四色互异在 \(q\) 仍互异，所有两端点有唯一连线。非零 \((\alpha_0,\beta_0)\) 时上述两个单边门至多扔一个真 \(p=p_0\)，或一个真 \(p'=p_0\)；两个原色不交。此时测试在该行的值是 \(f(\beta_0 y_i)\)（或另一端自己的 \(y\)），不依对端或内部 \(j\)。用 BP(3) 的真逐 \(p_0\) 绝对钟 \(NG\)，对端合 \(N^2G\)，并用 BP(2) 真 \(s,z\) 的整积分，错误 \(\lesssim G^2/N\le A^{-.180174+o(1)}\)。故素页时 (7) 对**完全所有原四异对与所有非零线性坐标**，且 \(f\) 只是任意有界零均值，不需负正 Fourier 支撑、也不需小谱面积。它包括所有非零二维加性谐波，亦包括每个预选/随单元选的任一真线性坐标上的任一集合指示减其**同素页真密度**，从未指定某一多项式小真素与本原坐标必然碰撞。合数时则保 (7) 的真实单位门与整本原函数，不把任意零均值误解为本原。

这些是同一真实 \(k\) 完整反变换后对实际平衡几何、原 \(B_i\bar B'_{i'}\) 的净负幂，非逐 \(v,l\) 的点估，也不是将 (7) 再施于旧抽出的某条 \(k\) 进程。对素页比例为 \(\delta\) 的横截集合，只能说带权值与 \(\delta\) 倍原常表值之差小；若放大真窄截面仍须付 \(1/\delta\)。对无调制常数，(5) 本原性使两不同 \(x\) 的常协方差严格零，不能从这个恒等推出原有号常表小。原平衡全常矩、最高四素固定 \(A\) 的中央主余仍未解决。


---

## ellrawleftpairedpeaks

# 真平衡整轴原普通项：共用高度下的一范与双峰整行列式

仅固定每个给定偶 \(A\) 的 ellrawleftmatchedcentral A 档及其同一 Fermi 物理代表，\(v\asymp |l|\asymp S,\ n=v|l|\asymp S^2\)，记 CG=ellrawleftcentralgeodesic 20:37:24，BP=ellrawleftbalancedprogressions 20:47:23，NI=ellrawleftnativeincidence 20:57:58。\(v>0,\ l\ne0,\ (l,Qv)=(v,D)=1\)，\(Q=p_1p_2,D=d_1d_2\)，四真有向素按原有号四色分离； \(|p_i-d_i|=g_i\ell_i,\ \ell_i\asymp P=N/F,\ g_i\asymp G_i\le F,\ 0<|j_i|\asymp J\le H\)。\(A g_i\) 在本端 \(p_i,d_i\) 均是单位；\(g_i\) 在 \(v,l\) **不必**单位，两个 \(g_i\) 也可有任意公因。\(p_i\mid v\) 并非下文计数的禁门，可在已独付的 BP(4) 前或后使用各断言，但不重复入账。用 NI 的 \(\int_*=(N^4S^2)^{-1}\sum_{v,l}\int W_{v,l}(s,z)\,dz\,ds/s\)，\(s\) 在固定正紧档，\(B_i\) 为一条本端几何标签上的真实整个短 \(j_i\) 钟。以下保整 \(k\) 两号的原物理回复；先完整合四异再看任何双峰，不把这些窗附会成一个固定 Maaß 形式的谱投影。

**结果。** 未加新调制、所有真实整数 \(v,l\) 的完整原平衡项，在任何事前的 \(G_1G_2\le F A^{-\delta}\) 整块上 \(\lesssim A^{-\delta+o(1)}\)，其所有 \(J\) 均可。整个共同 \(G\le F^{1/2}A^{-\delta/2}\) 是实例。对于仍包括 \(G_i\asymp F\) 的同尺度主区，再从共用高度的原整 Poisson 展开中付一个真正的双峰整数 \(\Delta\)：任一至多 \(A^{.3300}\) 个**归约值**的目录可净 \(-.0028\)；包括整区间 \(|\Delta|\le A^{.3300}\) 或更广的 \(|\Delta|/(g_1,g_2)\le A^{.3300}\)，不要求真 \(T\ne0\)、\((v,g_i)=1\) 或任何一端低响应。自然全宽可到 \(A^{.42808+o(1)}\)，未报已尽。

## 1. 在真正的同一 \(z\) 实窗积分，而不先付宽窗上确

对每个固定 \(s,p,d,g,\ell\) 和原 \(V\asymp S,\ B\asymp S,\ v\asymp V,\ |l|\asymp B\)，有
\[
 \sum_{v,l}\int W_{v,l}(s,z)|B_{p,d,g,\ell}|^b dz
       \ \lesssim J^{b-1}VB,\qquad b=1,2.                                 \tag{1}
\]
这里 \(s\) 固定但不对每个 \(z\) 声称同界；\(W_{v,l}\) 含相同真实 \(s\)，最后 \(ds/s\) 是有限积分。真实单臂为 NI §1 的
\(\sum_j a_{p,d,g,\ell,j}e_{pv}(Agj/(dl))e(Agj\,s z/(pdS^2))\)。权逐几何在 \(j/J\) 有原一致光滑包；可在算出完整 \(B\) 后乘额外依单元及本边几何的有界权，不能对 \(j\) 后设阈再用 (1)。

照 NI 在整有号频 \(h\equiv Ag/(dl)\bmod pv\) 作 \(j\)-Poisson。令 \(\Lambda=AJG/(N^2S^2)\lesssim1\)（允许初始软损），将 \(|z|\) 分作 \(Z\asymp1\) 的中心以及 \(1\ll|z|\asymp Z\) 两种半轴。共同峰的宽环倍率 \(R=1,2,4,\ldots\) 各乘任意高次 \(R^{-C}\)；非空须
\[
 \big|h+Agv\,s z/(dS^2)\big|\ll RNV/J,\quad
 w=l h\equiv Ag/d\pmod p,\quad
 |w|\ll (NVB/J)(R+\Lambda Z).                                           \tag{2}
\]
\(w\ne0,\ dw-Ag\ne0\) 分别由真 \(p,d\) 不整除 \(Ag\)。每个 \(w\) 用 \(|l|\mid |w|\)、\(v\mid(dw-Ag)/p\) 读回实际 \(v,l,h\) 至软重，两号各计；真实 \(s\) 已固定。因此整个 \(Z\) 档可能的 \((v,l,h)\) 总数至多 \(1+ (VB/J)(R+\Lambda Z)\)，不是逐 \(z\) 各领一整档。在每个已给定的三元组上，(2) 关于共同 \(z\)**实际是线性的**，故该档的真长度 \(\ll\min(Z,R/\Lambda)\)，包括 \(\Lambda Z\ll1\) 的端点。NI §1 的同一径核有 \(W_{v,l}\lesssim1/Z\)，其真实紧支只软多 \(Z\) 档。乘回得
\[
       [1+(VB/J)(R+\Lambda Z)]\min(1,R/(\Lambda Z))
                 \ll 1+RVB/J .                                          \tag{3}
\]
不使用将不同 \(s\) 各挑不同测度、也不向 \(\Lambda\to0\) 还一份分母。原 \(j\) 单项光滑 Poisson 幅 \(J\)；每行 \(h\) 的格步 \(pv\)、周期化光滑包一范 \(O(1)\)，故 \(b=1,2\) 的正幂都可用 \(O(J^b)\) 乘同一快降计数。合 \(R,Z\)，因 \(VB\gg J\) 得 (1)；远环中软除数的多项式 \(R^\epsilon\) 可由任意阶衰减吸收。

每端在给定 \(p,g,\ell\) 后 \(d=p\mp g\ell\) 唯一，故真正本几何记录数 \(O(NPG)\)，并非总 \(N^2\)。由 (1) 和 BP(3) 的逐 \(p\) 绝对短钟：
\[
 \int_*\sum_i |B_i|\lesssim \frac{G/F}{N^2},\qquad
 \int_*\sum_i |B_i|^2\lesssim \frac{G}{F}\frac J{N^2},\qquad
       \sup_{v,l,s,z}\sum_i |B_i|\lesssim N^2G.                        \tag{4}
\]
前两项含原 \(N^4S^2\) 归一，最后一项在一个真单元不含归一。用一边第一项、另一边第三项，原**两端整无调制** \(\int_*|\sum_i B_i|\cdot|\sum_{i'}B'_{i'}|\lesssim G_1G_2/F\)。甚至可对完整两钟后的原记录对乘任意有界权再取绝对。不把末式误解为单个 \(j,j'\) 的点态绝对估计。另以 \(G\le F\) 的 (4) 第二项换入 NI 的同一两 Ramanujan 正交，NI(7) 在原 (4) 的全部目录可将 \(-.0032\) 改为 \(-.0468\)（十六角 \(s_0+h-2\nu\le-.046896\)）；这是次级推论，不用它估无调制常数。

## 2. 两端同时 Poisson：归约前要从两个真整数读公因

取可比 \(G_1,G_2\asymp G\)；两边各自原有号 \(j\)-帽独立，\(h_i\) 现在是该原帽的真实 Fourier 频，不是人为给一几何点任选一个最近命中。保任意快降远环 \(R_i\) 和所有实际重复峰。写
\[
 X_i=d_i h_i,\qquad Y_i=(lX_i-Ag_i)/v=p_i r_i .
\]
这是整数，因为 \(h_i\equiv A g_i/(d_i l)\pmod{p_i v}\)。\(X_iY_i\ne0\)：\(h_i=0\) 会迫 \(p_i\mid Ag_i\)，\(Y_i=0\) 会迫 \(d_i\mid Ag_i\)。不假这些数在模 \(v\) 是单位。由 \((l,v)=1\) 及 \(l X_i\equiv A g_i(v)\)，有原始 double-peak 指标
\[
 \Delta=\frac{g_2 X_1-g_1 X_2}{v}\in\mathbb Z,\qquad
 l\Delta=g_2 Y_1-g_1Y_2 .
\]
\(v\Delta\) 与 \(l\Delta\) 都被 \(\gamma=(g_1,g_2)\) 整除，故 \(\gamma\mid\Delta\) **即便 \((\gamma,v l)>1\)**。写 \(a=g_1/\gamma,\ b=g_2/\gamma,\ T=\Delta/\gamma\)，取任一整 \(m_0,n_0\) 使 \(b m_0-a n_0=T\)（如令一项是模 \(a\) 的居中代表控制所有大小；\(a=1\) 亦可）。所有命中必且就两组线性式而言恰有
\[
 \begin{array}{cc}
 X_1=v m_0+a U,&X_2=v n_0+b U,\\
 Y_1=l m_0+a W,&Y_2=l n_0+b W,\qquad lU-vW=A\gamma .
 \end{array}                                                            \tag{5}
\]
第一行、第二行分别由两本原线性丢番图式及 \((a,b)=1\)；余式来自 \(l X_i-vY_i=Ag_i\)。反过来 (5) 仍须真实质因和原尺度，不扩大为每解都有一原记录。给定 \(v,l\)，\(U\) 在**一个真实 \(v\)-进程**，\(W\) 随即唯一，与 \(a,b\) 是否整除 \(v,l\) 无关。还得确切整式 \(X_1Y_2-X_2Y_1=-A\gamma T=-A\Delta\)，余非共峰的行列式一般真非零。

依实际同一 \(s,z\) 的 (2)，乘以 \(d_i\) 后
\(\left|X_i+(Ag_i v\,s z)/S^2\right|\ll R_i N^2V/J\)，中心已**完全不含 \(p_i,d_i\)**。因此固定 \(s,z,v,l,g_1,g_2,T\) 后，(5) 在原 \(U\) 进程至多 \(O(1+(R_1+R_2)N^2/[J\max(a,b)])\) 个真 \(U\)。每个恢复的非零 \(X_i,Y_i\) 依次给真 \(d_i\mid X_i,\ p_i\mid Y_i\) 的软多个候选，\(\ell_i\) 及 \(h_i\) 再由本边已知 \(g_i,d_i,p_i,X_i\) 唯一。\(T=0\) 时只需 \(m_0=n_0=0\)，仍有两非零 \(U,W\) 的四个真 divisor，未将整零当作可读整数。整个有限帽的多项式支及远环同上。

## 3. 真双峰小差与原全宽的分界

给上述固定的 \(v,l,s,z,g_1,g_2\) 一张 \(\#\mathcal T\le M\) 的 \(T\) 表，确定 (5) 后才数 \(p_i,d_i\)，所以 \(\mathcal T\) 不能再看这四素或 \(h_1,h_2\)。可任意平移，或按真实 \(\Delta\) 的一段取 \(\gamma\)-归约的交。将每个原 Poisson 展开项按 \(T\in\mathcal T\) 真正选择、付原包 \(J^2 R_1^{-C}R_2^{-C}\)，取 \(W_{v,l}\) 的整 \(s,z\) 一范 \(\lesssim1\)，合 \(V B\asymp S^2\) 与原归一。因
\(\sum_{g_i\asymp G}1/\max(a,b)\ll G\log(2G)\)（将 \((g_1,g_2)\) 上界为 \(\sum_{d|(g_1,g_2)}\varphi(d)\)，再合 \(d\le O(G)\) 的真倍数），得到整个实际子和
\[
 \boxed{\quad\lesssim M
       \left(\frac{G^2J^2}{N^4}+\frac{GJ}{N^2}\right)
             \quad} .                                                    \tag{6}
\]
若 \(T\) 仅在 \(\pm M\) 之间常数2无妨。原 \(T=0\) 获 \(M=1\)，不限各端的峰大小。十六真角 \(f+h-2\nu\le-.332916\)；\(M=A^{.3300}\) 给 \(-.002916\)，故可守 \(-.0028\)。由两个 \(X_i\) 共享的中心，同时有 \(|\Delta|\ll(R_1+R_2)G N^2/J\)，在顶 \(J=H,G=F\) 尺度其指数至多 .428080，不是 .3300；(6) 尚不足以把宽整数全部相加。具体归约率须按 \(\gamma\) 真实算，不另称每份 \(g_i\) 免费。所列 (4) 是全部 \(h_i,k\) 的原物理值，(6) 才是实际两 Poisson 频的子和；不能事后将不同原窗的负均值或四素中心值暗配给各个 \(T\)。原 \(G_i\asymp F\) 的全高差普通有号矩仍开。


---

## ellrawleftjointgapconductor

# 平衡中央轴的合模：真正四素有号相的共乘导子、原实端有理逼近

固定每个给定偶 \(A\)，只用 ellrawleftmatchedcentral 的 A 档、ellrawleftcentralgeodesic（CG）§1 的**完整**物理代表。记 \(v>0,\ l\ne0,\ v\asymp |l|\asymp S,\ (v,d_1d_2)=(l,p_1p_2v)=1\)，四个有向真素 \(p_1,d_1,p_2,d_2\asymp N\) 全异、均不整除 \(A\)；\(\varepsilon_i(p_i-d_i)=g_i\ell_i,\ \varepsilon_i=\pm1,\ g_i\asymp G_i\le F,\ \ell_i\asymp P=N/F,\ (A,\ell_i)=1,\ 0<|j_i|\asymp J\le H\)。原左帽/符号仍是同一 CG(1) 的；四异匹配权恒 \(n/(n-1)\)。归一 \(1/(N^4 S^2)\)，Fermi 实积分 \(\int |W_{v,l}(s,z)|\,dz\,ds/s\lesssim1\) 在平衡倍档一致，与几何标签无关。允许 \(p_i\mid v,\ d_i\mid l,\ (\ell_i,vl)>1\) 或 \((A,vl)>1\)。以下对整个普通 \(G_i\asymp F,\ J=H\) 亦适用；**不是**在已截的双 Poisson 值 \(T\) 上重分自造的均值。

**结论。** 原两有号有限相可在一个不含任何指定真素作必需因子的模 \(m=[\ell_1,\ell_2]v|l|\) 上合成一相 \(e_m(AY)\) 与**一个明确实校相**。确定每一真模的完整共同单位乘法展开、在单位 1 还原时，所有损失 \(m/\mathfrak f\ge A^{.3440}\) 的整导子贡献合计 \(\lesssim A^{-.0037+o(1)}\)。其中甚至包括两个原臂的角色各自很高、但其乘商低的分量。真正的有限**加性**分数 \(AY/m\) 的约分损失若达到同一阈值，相应全体原记录不经任何角色展开即已付。另将整个 gap 因子 \([\ell_1,\ell_2]\) 去掉所得的合乘谱（导子整除 \(v|l|\)），独立总价 \(\lesssim A^{-.1152+o(1)}\)；另去 \(v|l|\) 的谱总价 \(\lesssim A^{-.3268+o(1)}\)。还列出原端点有限相本身（不人为拿掉实校正）的整有理弧估计。原固定 \(A\) 的其余高联合有号项未付。

## 1. 真原两次逆数合为一个单位，无须把 gap 与两轴互素化

置 \(L_0=|l|,\ w=vL_0,\ \omega_i=\varepsilon_i\operatorname{sgn}(l)\)。取模 \(\ell_i w\) 的真唯一 \(r_i\)：
\[
   r_i=p_i\pmod{\ell_i L_0},\qquad r_i=d_i\pmod{\ell_i v}.
\]
因 \((v,L_0)=1\)，两模的 gcd 恰是 \(\ell_i\)，而 \(p_i=d_i(\ell_i)\)。前一模上 \(p_i\) 是单位，后一模上 \(d_i\) 是单位，故 \(r_i\) 在合模确为单位。用其任一整逆 \(R_i\) 得
\[
 e_{p_i v}\!\left(Ag_i j_i/(d_i l)\right)
   =e_{\ell_i w}(\omega_i A j_i R_i)\,
        e\!\left(-\omega_i A j_i/(p_i\ell_i w)\right).                 \tag{1}
\]
确 \((p_iR_i-1)/(\ell_i L_0)\) 是整，乘 \(d_i L_0\) 后与 \(\varepsilon_i g_i\) 之差为 \(p_i(d_iR_i-1)/\ell_i\)，被 \(p_i v\) 整除。真正 CG(1) 的另一个实相 \(e(A j_i g_i s z/(p_i d_i S^2))\) 也留着；只在后面明确取模的上界才同时罩实相。没有为两个臂各重新规定一个 \(s,z\)。

写 \(h=(\ell_1,\ell_2), a=\ell_1/h,\ b=\ell_2/h,\ H_0=[\ell_1,\ell_2]=hab\)，故 \((a,b)=1\)。两相一正一共轭，确在 \(m=H_0w\) 给
\[
 Y=\omega_1 b j_1 R_1-\omega_2 a j_2 R_2\pmod m,\qquad
 M_q=\omega_1 b j_1 q_2-\omega_2 a j_2 q_1
 \quad(q_i=p_i\ \text{或}\ d_i).                                     \tag{2}
\]
不要求各 \(R_i\) 是较大模 \(m\) 的单位；乘 \(b,a\) 已使 \(Y\) 良定。真同时 \(p_1p_2Y=M_p\bmod H_0 L_0,\ d_1d_2Y=M_d\bmod H_0v\)。由于每个 \(q_i\) 是大于 \(|j_j|,a,b,\ell_j\) 的不同真素，两个 \(M_q\) 各自在 \(q_1,q_2\) 处非零，特别均非零整数。这给不需 \((H_0,w)=1\) 的上包
\[
 (m,AY)\ \le\ (H_0,M_p)(v,A M_d)(L_0,A M_p).                          \tag{3}
\]
这里 \(A\perp H_0\) 是原 \(\ell_i\) 门；前两对模下相应的 \(p_1p_2,d_1d_2\) 都是真单位。

## 2. 一张实 gap 位的 gcd 均值，不把短整数模假装均匀

固定实际 \(\ell_1,\ell_2,g_1,g_2\) 和朝向，\(d_i=p_i-\varepsilon_i g_i\ell_i\) 已由 \(p_i\) 确定。对于任一 \(q\mid H_0\)，有
\[
 \#\{p_1,p_2,j_1,j_2:\ q\mid M_p\}\ \lesssim N^2J^2/q.              \tag{4}
\]
只对此非负计数用有界原权及真素单位后扩大。给 \(p_1\)，令 \(t=(bj_1,q)=(aj_2,q)\)；若两者不同，两素皆是 \(q\) 单位而无解。给 \(j_i\) 真 \(p_2\) 只有一类模 \(q/t\)，至多 \(O(1+Nt/q)\)。前项 \(Nt/q\) 中按 \(u\mid t\) 用 \(u\mid bj_1,aj_2\)，两个非零有号 \(j\) 的倍数人数分别 \(\ll J(u,b)/u,J(u,a)/u\)，所以合权 \(t\) 至多 \(J^2\sum_{u|q}(u,ab)/u\lesssim J^2\)。短窗没有虚 \(+1\)：需出现的正/负非零倍数在 \(|j|\ll J\) 内。另一个端点 1 不能先按两份完整 \(J\) 硬付：真相容必有 \((a,q)\mid j_1,\ (b,q)\mid j_2\)，其联合人数 \(\ll J^2/(q,ab)\)。而 \(q/(q,ab)\mid h<N\)，所以也 \(\ll N J^2/q\)。最后 \(p_1\) 的 \(O(N)\) 个选择给 (4)。随即
\(\sum_{p_i,j_i}(H_0,M_p)\lesssim N^2J^2\)，未按 \(H_0\) 大于 \(N\) 时仍假每类有 \(N/H_0\) 个素。所有 \(v,l\) 的真门仍可留在左侧。

固定**原** \(p_i,d_i,\ell_i,g_i,j_i\) 后，由非零 \(A M_d,A M_p\)，整档有 \(\sum_{v\sim S}(v,A M_d)\lesssim S,\ \sum_{L_0\sim S}(L_0,A M_p)\lesssim S\)；真单位门只在该正上包才放宽。之后才用 (4) 放宽 \(p_i\) 等，不能先让 \(M_q=0\) 的非原假记录进这两次读回。由 (3),(4)，合全部整标签、\(v,l\)、原实测度与归一，有
\[
 \frac1{N^4S^2}\sum_{\rm actual}\int |W_{v,l}|\,(m,AY)\,dz\,ds/s
       \lesssim \frac{G_1G_2}{F^2}J^2.                                \tag{5}
\]
这里 \(\ell_i\) 给至多 \(O(P^2)\) 对，\(g_i\) 给 \(O(G_1G_2)\) 对。若只取 \((H_0,M_p)/H_0\)，则无需两外 gcd，改用 \(\sum_{\ell_1,\ell_2\asymp P}H_0^{-1}\lesssim1\)：真实 \(1/H_0=h/(\ell_1\ell_2)\)，用 \(h=\sum_{q|h}\varphi(q)\) 合约数。于是总费 \(\lesssim G_1 G_2 J^2/N^2\)。若只取 \((w,AY)/w\)，则两外非零读回与 \(w\asymp S^2\) 给 \((G_1G_2/F^2)J^2/S^2\)。

## 3. 在 1 还回整乘谱；真加性少导子支也可直接删

对**已经给定的每一原记录对和两只 \(j\)**，只对联合有限相定义 \(K(x)=e_m(AY x)\)，\(x\in(\mathbb Z/m)^\times\)。其余实相、单位门、测度和权从不换 \(A\) 或 \(x\)，原值正是 \(K(1)\)，不是期待 \(x=1\) 对均值典型。令 \(E_e\) 为投到从 \(e|m\) 引来之全部乘法角色的正交投影，\(E_e K(1)\) 等于在 \(x=1(e)\) 的所有单位升举的真实均值。写 \(b'=m/e\)，在 \(x=1+e t,\ t(b')\) 的升举仅对 \(\prod_{p|m,p\nmid e}p\) 作 Möbius；每个 \(c|\prod p\) 的 \(t\) 为一类模 \(c\)，该全子和只在 \(b'/c\mid AY\) 时活，未归一幅是 \(b'/c\)。真升举数为 \(\varphi(m)/\varphi(e)\gtrsim b'A^{-o(1)}\)，故
\[
                |E_e K(1)|\lesssim (b',AY)/b'.                         \tag{6}
\]
\(e=1\) 含有限群平均，非单位 \(AY\)、复合重素全照此式。精确导子 \(\mathfrak f\) 的**整组角色**为 \(\sum_{e|\mathfrak f}\mu(\mathfrak f/e)E_e\)。故可让原每对每个真 \(j,j'\) 任挑整导子（或乘各整组的模一以下标量），不能让同一导子内任意改各角色相。若 \(m/\mathfrak f\ge B_*\)，(5),(6) 给全部这样的单项的合账
\[
 \boxed{\quad\lesssim (G_1G_2/F^2)\,J^2/B_*.\quad}                    \tag{7}
\]
同一 (5) 对**字面物理事件** \((m,AY)\ge B_*\) 以 Markov 给相同绝对界，不必作任何乘谱投影。这是原离散相 \(AY/m\) 约分后的真实导子；不是删某个 \(t_f\) 或某先前有号 \(T\) 子图。两种结论若同用，(6) 论证允许额外此物理指示，故交集可按同一 (7) 还。

若 \(\mathfrak f|w\)，(6) 内 \(H_0\mid b'\)，故 \((b',AY)/b'\le (H_0,M_p)/H_0\)；若 \(\mathfrak f|H_0\)，则上包为 \((w,AY)/w\)。上一节两件独算正界给这两种**联合**乘谱的完整贡献；即便先在两个单臂各展开，乘商导子低但各臂导子高者也在其中，不是只付原某一边的主角色。实际有限群作用是把同一单位 \(x\bmod m\) 限制到两个 \(m_i=\ell_i w\)，不弄成两个独立均值。十六真角 \(2h_{\rm clk}\le .340276,\ 2(h_{\rm clk}-\log_A P)\le-.115236,\ 2(h_{\rm clk}-\log_A S)\le-.326808\)。取 \(B_*=A^{.3440}\)，(7) 原平方至多 \(-.003724\)；其余两界如首段。

## 4. 对原两个实端点的有限相，另有不改模的整有理弧

此处用的是 (1) **合回实校相**后 CG(1) 之 \(e_{Qv}(AE/(Dl))\)，\(Q=p_1p_2,\ D=d_1d_2,\ E=j_1g_1p_2d_2-j_2g_2p_1d_1\)。它与全种子里的真 \(e(AE s z/(LS^2))\) 相乘。设 \((y,L)=1,\ y>0,\ L=QD\)，给每组真实内标签一份事前的整数表 \((y,k)\)，至多 \(K_*\) 对、与 \(v,l\) 无关、整数系数为固定多项式量级。若原有限相落入
\[
             y A E\equiv k D l\pmod{Q v},                              \tag{8}
\]
则 \(k\) 在 \(Q\) 两素全单位，因为 \(A,E,D,l,y\) 在其上均单位。先模 \(Q\) 读 \(l\) 的唯一短实代表（或 \(O(1)\)，\(S\ll Q\)），再由 \(v\mid(yAE-kDl)/Q\) 读软多整数；后者非零因任一 \(d_i\) 不整除 \(yAE\)。不需 \((y,v)=1,\ (D,l)=1\) 或 \(y\) 为素。于是这些实际无改动端点标签全体费 \(\lesssim(G_1G_2/F^2)J^2K_*/S^2\)；可先真合不同表的并。涵盖对每个 \(y\) 的所有分子 \(\|\; y AE\,\overline{Dl}/(Qv)\;\|\le K_y/(Qv)\)，其中 \(\sum_y(1+K_y)\le K_*\)；取 \(K_*=A^{.3250}\) 有 \(-.001808\) 余量。另一端点 \(x_-\) 只需交换 \((Q,v)\) 与 \((D,|l|)\) 及 CG 原号，证明相同。两端同时施单不靠乘概率。这里不把纯 \(z\)-实相说成有理，保原整实积分，只在取绝对时用其模1。

一般固定原 \(A\) 的平衡四素有号矩仍含两个高臂、高合乘导子、通常实端点的原常分量。(7) 与 (8) 均是同一未裁全 \(k\) 父上的新结论；不把低角色所得绝对量当成最高 exact 谱的全部。


---

## sourcei56slopegeodesic

# I‑56 的八异中央首矩：同一还权有理斜率上，实整数提升的小束取全 \(k\)，平衡余段取真实一素/两素 \(k\) 进程

固定原偶数 \(A\)。由 #551 §1 所引 #517(3) 的有号父（在 #551(1) 对各槽取绝对之前），用 sourcei56rolecompanions 20:05:52、sourcei56sharedcarriers 20:28:42 及 sourcei56affineslopes 20:38:43 的 **同一个**三非恒方向、\((5,.170)\) 径核和未剪的真八异几何。不是让另一条 PQ 线的独素结论代表此处半素。新估计在真实平衡区 \(\upsilon\asymp |\lambda|\asymp S,\ \upsilon|\lambda|\asymp S^2\)；一个外整数 \(\lambda\) 的完整 Poisson 频记为 \(k\)。先在**整个**八异表给实际 \(k\) 进程的、对两完整内钟的估计，再返回 (1528′) 的同一真实斜率，保还权 \(QV\)。所选斜率上还可在原全 \(k\) 值中扣去 .060 幂个真实大素差的整提升。剩下的普通宽提升和普通 \(k\) 不宣称已付；特别没有把每个谱面在此点作几何估计。

## 1. 有号实钟和它的真实 \(v,\lambda\) 二能

记 \(i=(p_1,x_1,p_2,x_2,g,\ell)\)，\(u-d=p_1x_1-p_2x_2=g\ell>0,\;(A,ud)=1,\ M\asymp (PX)^2,\ g\asymp G\le A^{.047760},\ 0<|j|\asymp J\le A^{.172660},\ AGJ\lesssim MS^2\)。\(P,X\) 的幂区间分别是 [.25995,.26005]、[.14995,.15005]；每组真标签都用自身 dyad。各方向 \(U D=ud\)：\(U=p_1x_1,p_1x_2,p_1p_2\) 中选一项，\(U,D>1\)。另一端加撇。八素两两异，\(C=UU',\ D_\Sigma=DD',\ L=CD_\Sigma,\ m=A(U'D'jg-UDj'g')\)。原 \(g,\ell\) 只给每四素软多少个标签，\(c_i\) 为原有界表，每个原实模式的 \(f_i(j/J)\) 有统一可积的正规导数包。若在配对平方估计中须分两臂，先在**已经指定八异的有号和**作四色每色再独立二染，以常数倍期望让左右角色池不交；取上界后无需任何原素分布。

以下 \(\upsilon>0,\ \lambda\ne0\) 是 (1468′) 真下行的 \(R,s\)，以免与以下实高度 \(\eta\) 混。真门 \((\upsilon,D_\Sigma)=(\lambda,C\upsilon)=1\)，允许 \((D_\Sigma,\lambda)>1\)。两素大角色均大于 \(2\max(\upsilon,|\lambda|)\)（固定平衡 dyad，\(S\le A^{.200060}\)）。由 (1468′) 的 \(D_\Sigma a\lambda-b C\upsilon=1\)，在已取的**全**真实轴上用 \(x_+=a/(C\upsilon),\ x_-=x_+-1/(L\upsilon\lambda)\)，以 \(y=\eta/(L S^2),\ x=x_++yz\) 作实坐标，\(\eta\) 在正紧窗，\(dx\,dy/y^2=dz\,d\eta/\eta\)。弧长全积分给
\[
 G_\nu(P)=\int_{\mathbb R} K_\nu(\operatorname{arcosh}(\sqrt{1+P^2}\cosh t))dt,\quad
 P=\epsilon z+(\upsilon|\lambda|/S^2)\eta(1+z^2).
\]
这由中心为 \((x_++x_-)/2\)、半径 \(1/(2L\upsilon|\lambda|)\) 的真半圆距离公式得。见 [Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5) 和独立 PQ 的 ellrawleftcentralgeodesic 20:37:24 §1（这里代入**本线**两半素和本线的径）。分实际 \(\lambda\) 正负、\(\epsilon\) 后，置 \(W_{\upsilon,\lambda}(\eta,z)\) 为原 \(b^2(1/\eta)\)、平衡两整数 dyad 帽乘 \(G_\nu(P)\)。在每一档，实际被积式是
\[
 \frac1{M^2 S^2}\sum_{i,i'}\sum_{\upsilon,\lambda}\int
 W_{\upsilon,\lambda} B_i\overline{B'_{i'}}\, dz\,d\eta/\eta,\qquad
 B_i=c_i\sum_j f_i(j/J)e_{U\upsilon}(Agj\overline{D\lambda})
                   e(Agj\eta z/(UDS^2)).                                \tag{1532′}
\]
有限相在两端各自 \(U\upsilon,U'\upsilon\) 上；没有把 \(j\) 自带的实相绝对化再卷整个钟。真门可按记录分离。在 \(B_i\) 内不许任意裁 \(j\)，真实颜色、符号帽和 \(g|\ u-d\) 均保。\(R=0\) 或 \(s=0\) 不在平衡档；亦未将谱项只截到这段轴。

设 \(B_\upsilon\asymp S^2/\upsilon,\ {\cal V}\asymp S,\ {\cal B}\asymp S\) 是本段真长度，\({\cal V}{\cal B}\asymp S^2\)。有对所有平衡整数一致、与两端标签无关的非负包 \(W^*(z)\)（含 \(\eta\) 紧窗）满足
\[
  |W_{\upsilon,\lambda}|\le W^*(z),\qquad
 \int W^*(z)\,dz\lesssim1,\qquad
 \int (1+|z|)W^*(z)\,dz\lesssim A^\mu,\qquad \mu=.004240.              \tag{1533′}
\]
确用 (1479′) 所给 Abel 核在 \(\kappa=5,T=.170\log A\) 的原参数。由逆 Abel（[Zagier §2](https://people.mpim-bonn.mpg.de/zagier/files/scanned/EisensteinSelberg/eisenstein-selberg-I-978-3-662-00734-1_11.pdf#page=17) 或上引 PQ §§1–2），径的上包为
\((1+T)^{O(1)}1_{\rho\le T+O(1)}e^{-\rho/2}\exp[-5\{T-\sqrt{T^2-\min(T,(\rho-O(1))_+)^2}\}]\)。
在 \(|z|\gg1\) 因 \(P\asymp z^2\)，弧参积分留下 \((1+|z|)^{-1}\int(\cosh t)^{-1/2}dt\)，余包以 \(2\log(2+|z|)-O(1)\) 代 \(\rho\)。第一矩只需到 \(A^{.085+o(1)}\) 的对数积分；第二矩令 \(w=2\log(2+|z|)-O(1)\)，指数极大值为 \((\sqrt{25+1/4}-5)T\)。保实移 \(O(1)\) 在 \(w\) 内，不假根号端点一致 Lipschitz。小 \(|z|\) 的 \(P\) 可零，原核有界即可。这里和以下 \(\lesssim\) 容原软损。

**整钟占位。** 固定一个真实 \(i,\eta,z\)，原 \(j\)-Poisson 的非忽略峰给
\[
 hD\lambda\equiv Ag\pmod{U\upsilon},\qquad
 |h+Ag\upsilon\eta z/(D S^2)|\lesssim (1+H)U\upsilon/J .
\]
在 \(H\ge1\) 的二进远环原正规帽任意幂快降；对平方可先在同一 \(h\bmod U\upsilon\) 的快降包作一次 Cauchy，总权 \(O(1)\)。真 \(b=\lambda h\equiv Ag/D\pmod U\)，\(|b|\lesssim (U{\cal V}{\cal B}/J)(1+H+|z|)\)。由于 \((UD,Ag)=1\) 且 \(U,D>1\)，实际 \(b\ne0,\ Db-Ag\ne0\)。每一候选 \(b\) 由 \(\lambda|b,\ \upsilon|(Db-Ag)/U\) 只生软多个两整数，\(h\) 后读唯一。环极远先用 Schwartz 尾，余整数皆 \(A^{O(1)}\)。结合 (1533′)、\(J\ll S^2\)，对两端及各自所有原门有
\[
 \sum_{\upsilon,\lambda}\int |W_{\upsilon,\lambda}|\,|B_i|^r
               \lesssim S^2 A^\mu J^{r-1},\qquad r=1,2.                 \tag{1534′}
\]
这确是**逐一个完整原记录**，在给定 \(z,\eta\) 取共包后才合整数；不是从外平均换量词。

## 2. 一素的整 \(k\) 同余类：有反密度的另一真大素 Parseval

定一真实大素角色 \(p|U,\ p'|U'\)（两端同角色），写 \(U=p d_0,\ U'=p'd'_0\)，\(D'_{\rm sc}\) 为实际 \(D'\) 的 dyad 乘积尺度。外部尺度 \(U'_{\rm sc}D'_{\rm sc}\asymp M\)，\(p'\asymp P_r\)。先对完整整数 \(\lambda\) Poisson，模式 \(k\) 阶为 \(C\upsilon\)，即单元的精确
\[
 \frac{B_\upsilon}{C\upsilon}\sum_{k\in\mathbb Z}
 \widehat\Phi_{\eta,z}(k B_\upsilon/(C\upsilon))\,
 S(m\overline{DD'},k;C\upsilon);
\]
\(\Phi\) 是由 (1532′) 的同一符号 \(\lambda\) 帽（含 \(G_\nu\)）归一得，\(j\) 的实相不随 \(\lambda\)。此处 \(S(a,b;c)=\sum_{x(c)^*}e_c(a\bar x+bx)\)；按 \(\widehat\Phi(t)=\int\Phi(x)e(-tx)dx\)。现在只拿真实 \(k\equiv t_0\pmod p\) 的**完整**进程，包括其真零若适用，不造短截 \(k\) 的 Fourier 假正性。设 \(C_1=d_0 p'd'_0\upsilon\)，则对余下所有频反变换严格是 \(x\equiv\lambda(C_1)\) 的加性投影，给 \(p^{-1}\sum_{x(p)^*}e_p[m\overline{DD'C_1x}+t_0(x-\lambda)/C_1]\) 及原 \(C_1\) 相。\((p,C_1)=1\)，不将 \(v\) 假为平方自由。拆两臂得 \(Y_{i,p'}(\lambda)\overline{B'_{i'}(\lambda)}\) 乘原同一实帽，其中
\[
 \begin{split}
 Y_{i,p'}&=p^{-1}\sum_{x(p)^*} Z_i(x)e_p(b_{p'}(x-\lambda)),
 &b_{p'}=t_0/(d_0d'_0p'\upsilon)\pmod p,\\
 Z_i(x)&=c_i\sum_j f_i(j/J)e_{d_0\upsilon}(Agj/(pD\lambda))
 e(Agj\eta z/(UDS^2)) e_p(Agj/(D d_0\upsilon x)).                    \tag{1535′}
 \end{split}
\]
All fractions in finite phases are by units there. \((\lambda,p)=1\) originally and automatically throughout this balanced integer box; when projecting, the dummy \(x=0(p)\) is **not** inserted. The independent constraints \((\upsilon,D')=(\lambda,U'\upsilon)=1\) stay on the right (common \((\lambda,\upsilon)\) imposed once).

For fixed \(i,d'_0,\upsilon,\eta,z\), allow \(t_0=t_0(i,d'_0,p',\upsilon,\eta,z)\) chosen before the \(k\)-sum, not depending on \(\lambda,D',g',j,j'\) or the selected global slope. Suppose the actual map \(p'\mapsto b_{p'}\) on true prime labels has fibres bounded by \(D_*\). This includes any fixed nonzero \(t_0\), with \(D_*\ll1+P_r/p\) (no prime-distribution hypothesis). More generally it is a condition on the actual list, not on a formal field permutation. Since \(j(p)\) distinct on this true \(J\)-window and \(Ag/(Dd_0\upsilon)\) is a unit, first sum over the complete inverse \(x^{-1}(p)\) in the positive square, and then apply ordinary Parseval in \(b\), to obtain
\[
              \sum_{p'}|Y_{i,p'}|^2\lesssim D_*J .
\]
The removed \(x=0\) is harmless in the first positive norm after changing variables on units. No factor \(p\) remains from the physical \(p^{-1}\).

Put \(H_{p'}=\sum_{D',g'}|B'_{i'}|\) for fixed \(p',d'_0,\upsilon,\lambda,\eta,z\), restricting to actual records. Two genuinely different bounds hold:
\[
 \begin{split}
 H_{p'}&\lesssim D'_{\rm sc}\,G(1+J/P_0),\\
 \sum_{\upsilon,\lambda}\int |W_{\upsilon,\lambda}|\sum_{p'} H_{p'}
 &\lesssim S^2 A^\mu P_r D'_{\rm sc},
 \end{split}
\]
where \(P_0\) is the size of the largest prime in \(D'\). For the first, fix the other prime of \(D'\) and actual \(g'\) first. In
\(\bar{D'\lambda}/(U'\upsilon)=-\bar{U'\upsilon}/(D'\lambda)+1/(U'D'\upsilon\lambda)\pmod1\), the candidate integer for the peak lies in the class \(Ag'/(U'\upsilon)\) mod \(D'_0|\lambda|\), with \(D'=p_0D'_0\). Its centre is \((Ag'/U')(1/\upsilon+\lambda\eta z/S^2)\), independent of the prime \(p_0\) being read; the radius is \(O((1+H)D'|\lambda|/J)\). Each integer \(b'\) reads \(p_0|U'\upsilon b'-Ag'\ne0\). This costs \(G\), *once*. In the second bound use (1534′) per record and \(g'|u'-d'\ne0\) **after fixing all true original primes**, so no \(G\) there. Thus the corresponding second moment of \(H_{p'}\) is bounded by the product of the first and second lines. Cauchy first in \(p'\), then in the remaining geometrical measure of total \(O(S^2 A^{o(1)})\) by (1533′), gives
\[
 \frac1{M^2 S^2}\sum_{i,i',\upsilon,\lambda}\int
       |W_{\upsilon,\lambda}|\, |Y_{i,p'}\overline{B'_{i'}}|
 \lesssim
 \left(\frac{D_* J}{P_r}\,G(1+J/P_0) A^\mu\right)^{1/2}.               \tag{1536′}
\]
Here one sums \(\#i\lesssim M,\ \#d'_0\lesssim U'_{\rm sc}/P_r\); multiplying by \(D'_{\rm sc}\sqrt{P_r}\) leaves \(P_r^{-1/2}\) after \(M^{-2}\). Different dyad sizes are therefore not hidden. Before multiplying by \(D_*^{1/2}\), the exponent is at most \(-.017645\) in the two mixed directions, \(-.006290\) when \(U'=p'_1p'_2\) and \(P_0\) is small. The bound remains negative for \(D_*\le A^{.010}\), uniformly \(-.001290\). For the single special class \(t_0=0\), not subject to the fibre condition, \(S_p(Agj/(Dd_0\upsilon),0)=-1\) exactly (all prime holes, \(j\ne0,\ |j|<p\)); now \(|Y|\lesssim J/p\), (1534′) on the other side gives \(A^\mu J/P_{\min}\le A^{-.08305+o(1)}\).

Both local primes can be used simultaneously. Prescribe \(k=t_1(p),\,k=t_2(p')\) with the above left and symmetric right dependencies and bounds \(D_1,D_2\) on the two genuine maps. The two exact commuting projections give \(Y_{i,p'}\overline{Y'_{i',p}}\) at the same \(\lambda\), with the right field using \(-t_2\) on taking the conjugate. The base modulus is now \(d_0d'_0\upsilon\); the two factors \(t_1/(d_0d'_0p'\upsilon),-t_2/(d_0d'_0p\upsilon)\) retain the other prime, not independent random arguments. Both arms' residual finite phases are their own \(d_0\upsilon\)- and \(d'_0\upsilon\)-phases. For the left positive square, at each \(p'\) the number of original \(D',g'\) is \(\lesssim D'_{\rm sc}\) by its nonzero original difference; the left \(Y\) does not depend on these two labels. Then sum \(p'\) by (1535′); similarly the other side. The original two-label positive squares and one Cauchy give
\[
 \frac1{M^2 S^2}\sum_{i,i',\upsilon,\lambda}\int |W|\,|Y_{i,p'}Y'_{i',p}|
 \lesssim J\sqrt{D_1D_2/(P_rP_l)}.                                    \tag{1537′}
\]
No \(G,J\) is charged a second time. A zero prime uses the point bound \(J/p\) instead (two zero primes give \(J^2/(P_lP_r)\)). Thus (1536′)–(1537′) also repay the actual intersections of left/right single progressions; on either side a single finite list must pay its own number of distinct cells. In particular two fixed nonzero classes have exponent \(\le-.08729+.00010\), allowing true dyad ratios. These are bounds after both original clocks are summed, not absolute bounds over \(j,j'\).

## 3. One restored slope, not a new positive parent; a full-\(k\) integer band

In (1528′) choose the actual coprime \(a,b\in[T/2,T]\), \(T=A^{.240}\), \((ab,QV)=1\), with their signed common residue slopes \(\gamma=(a/b\bmod Q,a/b\bmod V)\). Although some rational lifts now repeat, the distribution is dominated by \(O(1)\) times the **uniform** field pair. Indeed at each CRT residue the lattice \(a-rb=0(QV)\) has index \(QV\). Two independent primitive rays span a triangle of area at least \(QV/2\); the triangles between consecutive rays in the box lie in a square of area \(O(T^2)\), and on one ray at most one positive primitive point. Hence every residue has \(O(1+T^2/(QV))\) inverse images; the full coprime, unit pairs number \(\gg T^2\) by elementary Möbius, and \(T^2\gg QV\). No pointwise comparison by (1528′) alone.

For a residue packet \(P(\gamma)\) of (1536′) or (1537′) write \(\mathcal A_{\rm pack}(\gamma)\) for its sum with the absolute values **exactly as in those displayed formulae**, after both full \(j\)-sums and the exact partial inverse, and after cutting the actual eight prime labels to \(\gamma\). Since each true eight-tuple has exactly one slope, with genuine \(QV\), not \(|\mathcal A|\), one gets
\[
 \mathbb E_{a,b}\, QV\,\mathcal A_{\rm pack}(\gamma(a,b))
 \lesssim \sum_{\gamma}\mathcal A_{\rm pack}(\gamma)
 \lesssim \text{the right side of (1536′) or (1537′)}.                  \tag{1538′}
\]
Consequently the same one \(a/b\) can satisfy (1528′) for all three ordinary marked traces, (1538′) for a finite predeclared menu on all three, and the original absolute two half-axis DC and nonzero Eisenstein bills on those slopes (affineslopes §3 gives \(A^{-.15}\), averaged with exactly this factor). Sum the normalized nonnegative tickets, then choose one actual lift. The estimates may also be applied to any subset of eight labels in the resulting **absolute packet ticket**; no \(j\)-adaptive subweights allowed. This pays graph intersections on this same representative; it is not a transfer from a selected spectral subset. It does not say that the old chosen lift with \(a,b\sim A^{.182}\) meets these bounds (its scarcity would cost exponent .04610).

For the very same representative, write
\[
    b(p_2-p'_2)-a(p_1-p'_1)=Q h_P,\qquad
    b(x_2-x'_2)-a(x_1-x'_1)=V h_X.                                     \tag{1539′}
\]
For each \(h_P\) and fixed left record, \((p'_1,p'_2)\) lies on one true integer line of step \((b,a)\) in coprime coordinates, hence \(O(1+P_{\max}/T)\) candidates; the small congruence fixes \(x'_2\) mod \(V\) once a genuine \(x'_1\) is given, hence \(O(X_{\max})\). \(g',\ell'\) are soft per actual right tuple. The reverse bound is the same. Choose any integer-lift graph with at most \(H_0\) choices of \(h_P\) at each fixed endpoint in each direction (in particular \(|h_P-h_*|\le H_0\) for any fixed real \(h_*\)). Its two degrees are \(\lesssim H_0(1+P_{\max}/T)X_{\max}\). Applied to the original **unprojected** physical amplitudes \(B_i\) in (1532′) via (1534′) and weighted Schur, this proves
\[
  QV\,|\mathcal G_{8,\mathrm{bal}}(\gamma;\text{lift graph, all }k)|
 \lesssim A^{\mu}J H_0
       \frac{QV (1+P_{\max}/T)X_{\max}}{M}\ .                                                          \tag{1540′}
\]
In the last quotient the factor \(QV/M\) is dimensional; \(QV\asymp P_{\max}X_{\max}\), \(M\ge A^{2(.25995+.14995)}\). Thus (1540′) is \(\lesssim A^{.004240+.172660+.000400-.240}H_0=A^{-.062700}H_0\), allowing distinct dyads in all roles. At \(H_0=A^{.060}\) its squared-parent cost is \(-.002700\). The assertion remains true with any further label mask and any bounded multiplier on the **physical** sum, at the same normalized degree. If combined with a true \(k\)-packet one must instead use its entire separate absolute ticket (1538′) for the intersection; it is not an independent Schur gain.

In this lift \(T\gg X_{\max}\) so \(h_X=0\) is impossible for genuine eight-distinct primes: \(b\mid(x_1-x'_1)\ne0\) contradicts the actual length. Nor can the two true difference vectors be proportional over the integers: in that case the first congruence and \(p_1-p'_1\) a unit modulo \(Q\) force \(Q\mid b(x_2-x'_2)-a(x_1-x'_1)\); this already has \(V\) as a factor and its size \(O(T X_{\max})<QV\) forces it to vanish. This zero exclusion does not supply a density for other lifts.

Thus on the **ordinary eight-prime signed constant-direction problem**, (1528′) can be evaluated up to the specified errors at one weight-\(QV\) true rational representative, subtracting from the balanced geometric term the whole physical \(k\)-band at the actual small \(h_P\) lifts and the nominated true \(k\)-progressions (on their complement by the just-repaid intersections). The rest includes genuine large \(h_P\), nonexceptional true \(k\), and the geometric blocks outside balance; the other parent/spectral comparisons retain their own scopes. No saving is claimed for their complete signed sum, for the exact low spectrum separately on the chosen lift, or for the frozen Goldbach proposition.


---

## sourcei56smalludual

# I‑56 第三个真实 central mark 的无调制整几何：换到两小素端，完整 \(k\) 与全部非单位及整提升同算

固定原偶 \(A\)，同 sourcei56rolecompanions 20:05:52、sourcei56sharedcarriers 20:28:42 的三伴全轴正父。本稿只估其中**两大素同向**的第三标记。不是用另一盒的谱界，也不是给已变换的 \(k\) 再加目录。在曲率乘积 \(v|\lambda|\asymp S^2\) 下：
* \(A^{.096}\le v\asymp V\le A^{.177}\)，另一真实下行 \(|\lambda|\asymp B\asymp S^2/V\)：**全部**原 \(g,g',j,j'\)，全部 \(k\) 两号、八异及全部整数差商均可有号整付，平方归一省 \(.00220\)。这里 \(v\) 是靠两小素的那一边，并非对称任选两个下行中较小者。
* 平衡 \(v,|\lambda|\asymp S\)：任意 \(G_1G_2\le F A^{.0250}\) 全块且 \(J\) 全宽，或 \(J\le A^{.1500}\) 而 \(G_1,G_2\) 全宽，整普通项省 \(.00205\)。在 \(G_1,G_2\asymp F,\ J=H\) 的真顶段，可估 \(\ell^2(g)\) 范 \(\le A^{.0250}\) 的真正整有号测验（包括同 \(g\) 全部），未报 \(g\times g'\) 全一矩阵。以下都不用这类测验去补报完整 \(g\) 已过。
* 上述未调制窗还可在 (1528′) 的同一份还真 \(QV\) 斜率比较中使用，因其物理选择在全轴之前已只见真下行；证明不是把单一谱值投到一小块。一般平衡 \(G,G',J\) 同时取顶、另外两个 mixed 标记与冻结引理未付。

## 1. 精确用真实半圆另一端，不假 \(v\) 或 \(\lambda\) 素

起点 [#551 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/551-counting-before-the-residue-average.md) 所引 [#517(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的有号第一次量，**先于** #551(1) 逐行取模，见 (1466′),(1473′),(1505′)–(1507′)。原 \(u=p_1x_1,\ d=p_2x_2,\ u-d=g\ell>0,\ \ell\asymp N/F,\ p_i\asymp P_i,\ x_i\asymp X_i,\ g\asymp G\le F,\ 0<|j|\asymp J\le H\)。大、小真素幂在 [.25995,.26005]、[.14995,.15005]，\(N\asymp p_ix_i,\ S=A^{[.199815,.200060]},\ F\le A^{.047760},\ H\le A^{.172660},\ A G J\lesssim N^2 S^2\)。原系数可任意依本端实际四素及 \(g\)，但 \(j/J\) 留原统一正规光滑包。平方归一 \(1/(M^2S^2),\ M\asymp N^2\)。八异有号和可先对已不相同的真素加有限次独立颜色，以固定概率把左右两份分离；此后固定色，两臂各自在真记录池，不在开完的平方随意删边。

本标记原 \(U_{\rm old}=p_1p_2,\ D_{\rm old}=x_1x_2\)。对一对八异，\(C=U_{\rm old}U'_{\rm old},\ D_\Sigma=D_{\rm old}D'_{\rm old},\ L=CD_\Sigma,\ m=A(u'd'jg-udj'g')\)。(1468′) 真实下行 \(R>0,l\ne0\) 的全竖轴沿测地线，实端
\[
 x_+=a/(CR),\quad x_-=a/(CR)-1/(LRl)=b/(D_\Sigma l),\qquad
 D_\Sigma a l-b C R=1.
\]
此次取 **\(x_-\)** 作实中心，有限相严格 \(e_{D_\Sigma |l|}(-\operatorname{sgn}(l)\,m\,\overline{CR})\)。置 \(v=|l|,\ \lambda=R>0,\ U=x_1x_2,\ D=p_1p_2\)，撇同理；\(\varepsilon_0=-\operatorname{sgn}(l)\)。原 \((R,D_\Sigma)=(l,CR)=1\) 换成 \((v,DD')=(\lambda,UU'v)=1\)，**不**强 \((U,v)=1\)。在全谱上全 Fricke 负的完整周期真为零，正者两端符号配合；这里局部几何的等价更直接：在**同一**实际半圆上写 \(x=x_-+y z,\ y=\eta/(LS^2)\)。不靠给半圆的一段强行施 \(W_L\) 号。按 (1532′) 的弧长公式，\(\eta\) 是正紧实窗，几何归一
\[
 \frac1{M^2S^2}\sum_{v,\lambda}\int W_{v,\lambda}(\eta,z)
 \sum_{U,D,g}c_i\sum_{j\ne0} f_i(j/J)e_{Uv}(\varepsilon_0 Agj/(D\lambda))
       e(Agj\eta z/(UDS^2))\ \overline{\mathcal F'(\lambda)}
                         \,dz\,d\eta/\eta .                            \tag{1541′}
\]
\(\mathcal F'\) 是相同公式的独立另一真端。\(W=b^2(1/\eta)\) 乘实际倍档帽与 \(G_\nu(\epsilon z+(v|\lambda|/S^2)\eta(1+z^2))\)；\(\epsilon\) 由所取端及 \(l\) 真号决定。真两门可拆在各自臂内。本稿 \(v|\lambda|/S^2\asymp1\)，故 (1533′) 的公共非负包 \(W^*(z)\) 及 \(\int W^*\lesssim1,\ \int(1+|z|)W^*\lesssim A^\mu,\ \mu=.004240\) 的证明逐字可用（仅需曲率在正紧档，不需 \(v,\lambda\) 分别同长）。原完整 \(k\) 恰是在 \(\lambda\) 全实际整数上的这份物理代表；没有打开、删除或虚补任何残基 \(k\)。

## 2. 固定两枚小素和一个真 \(g\) 的整 \(D\) 对偶

记 \(U_s\asymp X_1X_2,\ D_s\asymp P_1P_2,\ U_sD_s\asymp M\)。固定真实 \(x_1,x_2,g\)。正差或其原交换支各自处理。给一个 \(p_1\) 后 \(p_2\) 在 \(\ell\asymp N/F\) 指定的、长 \(O(g N/(F x_2))\) 的一段中，还须
\(p_2\equiv p_1x_1/x_2\bmod g\)，\(x_2\) 是单位。此段至多 \(O(1+P_2/F)\) 个真整数；\(\ell\) 然后唯一。故所选 \(D=p_1p_2\) 的真实标签数
\[
                  \#\mathcal D_{U,g}\lesssim D_s/F,                    \tag{1542′}
\]
是 \(D_s/F\) 而非每个 \(g\) 都收 \(D_s\) 或 \(D_s/g\)。定 \(D\) 只软多有向分拆（四色可唯一），可分表或用软重 Cauchy。在以下正操作中，只放用于对偶平方的整数 \(D\)，真实原系数仍只在这个稀表，素门和 \(g\) 没被恢复为均匀源。

令 \(q=Uv,\ q_*=q/(Ag,v)\)，\((Ag,U)=1\) 即便 \(U,v\) 有交亦有 \((Ag,Uv)=(Ag,v)\)。\(q_*\ge U\)。原有 \((D,q)=1,\ (\lambda,q)=1\)；这在指定小 \(V\) 或平衡时还由 \(v<P_{\min}\) 保证全部真实大素不整除 \(v\)。有限相就是 \(e_{q_*}(a j\bar D\bar\lambda)\)，\(a=\varepsilon_0Ag/(Ag,v)\) 在 \(q_*\) 单位。以 \(F_{U,g}(\lambda)\) 表 (1541′) 左臂尚未合 \(U,g\) 的真实复和；实部无须为正。对每个 \(v,\eta,z\)，有
\[
 \sum_{\substack{\lambda\asymp B\\(\lambda,q)=1}}|F_{U,g}(\lambda)|^2
 \lesssim \frac{D_s}{F}\,[D_s+(1+|z|)q_*]\,
                   J\big(1+JB/q_*\big).                                \tag{1543′}
\]
正负 \(\lambda\) 用分号区间均可。证：对任意 \(\ell^2\) 测试 \(t_\lambda\)，先 Cauchy 去掉原 \(\mathcal D_{U,g}\) 的有界源和叠标签，买 (1542′)。为保 \(j\) 实帽，把 \(s_D=AgJ\eta z/(UDS^2)\) 按整数部 \(b_D=\lfloor s_D\rfloor\) 分段。固定 \(U,g,v,\eta,z\) 后 \(s_D\) 为真 \(D^{-1}\) 的单调函数，连段数 \(\ll 1+|z|\)，全部真段之实长度合 \(\ll D_s\)。在一段内把 \(e((s_D-b_D)j/J)f_i(j/J)\) 以固定大周期在实际有限 \(j/J\) 窗作统一快降 Fourier 展开；频数系数可随记录，但按原共同导包一致可和。由加权 Cauchy，可逐频只看同一 \(\sum_{\lambda,j}t_\lambda w_j e_{q_*}(a j\bar D\bar\lambda)\)，\(|w_j|\ll1\) 仅随该段的整数 \(b_D\) 与该共同 Fourier 频而变，**对要完成的 \(D\) 相同**。真正 \(j\ne0\) 保持，原支外即便为了上包加入需也只加同一非零倍档。

在每段 \(I_b\) 的这个正平方中将 \(D\) 放大至所有 \(q_*\)-单位整数。每个余类的真实重数 \(\ll1+|I_b|/q_*\)，再将 \(\bar D\) 的单位 Fourier 圈以正平方放至全部。得 \(q_*+|I_b|\) 乘计数 Gram
\[
 K_{\lambda,\lambda'}=\#\{0<|j|,|j'|\lesssim J:
                  j\lambda'-j'\lambda=0(q_*)\}.
\]
对原单位 \(\lambda\) 的每一行，写 \(j\lambda'=j'\lambda+bq_*\)，\(|b|\ll JB/q_*\)。先定 \(j'\ne0,b\)，右边若零则 **根本没有** 非零 \((j,\lambda')\)；其余真整数仅除数软多。\(b=0\) 时 \(j'\lambda\ne0\)，也不出现虚 1 的整零纤维。以同理列和取 Schur（覆盖所有原 \(w_j,t_\lambda\) 及滤后 \(\lambda\)-孔）得到 \(J(1+JB/q_*)\)，再合真实各段的 \(q_*+|I_b|\) 即 (1543′)。没有假 \(JB<q_*\)；\(A\)、\(g\) 或 \(j\) 与 \(v\) 非单位、\(j\) 与真实任一小素共有因子全部在式内。预先 Fourier 的软模式费用只按原 Sobolev 一范。

## 3. 合所有真实 \(v\)，包括 \((Ag,v)>1\)；实际全 \(k\) 结论

用 (1541′) 的同一 \(W^*\)，先对一个固定 \(g\) 把 \(U\) 合成 \(F_g=\sum_U F_{U,g}\)。三角或真 \(\#U\lesssim U_s\) 的 Cauchy 合 (1543′)。在固定 \(g\) 有
\(\sum_{v\asymp V}(Ag,v)\lesssim V\)：从 \(d|Ag\) 枚举真的 \(d\) 倍数，\(d\) 过长时无真 \(v\)，未使除数或 \(A\) 的素孔依赖所读 \(\lambda\)。\((Uv)/(Ag,v)\le Uv\) 无须以 \(V\) 的最大公因子付整档。有限 \(\eta\) 实积分后，得到原规格的单 \(g\) 票
\[
 \begin{split}
 \frac1{M^2S^2}\sum_{v,\lambda}\int |W_{v,\lambda}|\,|F_g(\lambda)|^2
 &\lesssim \frac1F\,\mathscr E(V,B),\\
 \mathscr E(V,B)&=\frac{J}{B}+\frac{J^2}{U_s V}
             + A^\mu\left(\frac{J U_s V}{D_s B}+\frac{J^2}{D_s}\right),
 \qquad VB\asymp S^2 .                                                  \tag{1544′}
 \end{split}
\]
实宽税只在 \((1+|z|)q_*\) 的边项，两者展开后为 \(U_sV+JB\)；\(D_s\) 主项只取 \(\int W^*\lesssim1\)。这是固定 \(g\) 的原权二能，不是从已平均的物理有号首矩取上确。

各自有限颜色的两个端由 (1544′) 一次 Cauchy，于是这份真八异完整几何，不裁任何 \(k\)、不读单条选后谱，满足
\[
 \left|{\cal G}_{8,{\rm big\ mark};V,B,G_1,G_2}\right|
                 \lesssim (G_1G_2/F)\,\mathscr E(V,B).                  \tag{1545′}
\]
两个真实 \(J_i\) 或轻微异标尺时用两张实际 (1544′) 的几何平均。可另在同一物理单元按 \(g,g'\) 插整矩阵 \({\cal B}\) 后再合；只要该矩阵不依任一臂的内部素、\(j\) 或待相配的另一个标签，Hilbert–Schmidt 或假独立都不需要，真平方和给
\[
     \lesssim \sup\|{\cal B}\|_{\rm op}\,
                   \frac{\sqrt{G_1G_2}}F\,\mathscr E(V,B).              \tag{1546′}
\]
允许它在所测的实体 \(v,\lambda\) 随行变（在此 Fermi 物理式也可见公共 \(\eta,z\)）；普通全1测验的范是 \(\sqrt{G_1G_2}\)，不能把这个因子改成1。每一个指定整数 \(g\) 的两边都可有完整密集素标签，不能把额外的跨素配边强称同一 \(g\) 图。

核幂数。平衡时后面三项均比 \(J/B\) 小：\(J/U_s< A^{-.1272}\)，\(A^\mu U_s V/D_s\le A^{-.01550}\)，另 \(A^\mu JB/D_s< A^{-.1429}\)。\(J/B\le A^{-.027155+o(1)}\)。故 \(G_1G_2/F\le A^{.0250}\) 或 (1546′) 的实际范 \(\le A^{.0250}\)（\(\sqrt{G_1G_2}\le F\)）为 \(-.002155\)。若 \(J\le A^{.1500}\)，则所有 \(G_i\le F\) 也有 \(.047760+.1500-.199815=-.002055\)，无任何 \(g\)-图条件。对 \(A^{.096}\le V\le A^{.177},\ VB\asymp S^2\)，即使 \(G_1=G_2=F,\ J=H\)，(1545′) 四项独立保守指数为
\[
\begin{array}{c|rrrr}
 & FJ/B & FJ^2/(U_s V) & A^\mu FJ U_s V/(D_s B)
                            & A^\mu FJ^2/D_s\\ \hline
 \text{上界} & -.002210 & -.002820 & -.040770 & -.122580
\end{array}                                                            \tag{1547′}
\]
第三项用 \(B\gtrsim A^{.399630-.177}\)；用真实上下端直接算亦可更强，未用素数密度。故取 \(-.00220+o(1)\)。每个普通真区间已经含全非恒、恒 \(k(p)\) 和 \(k=0\)；不用给之前单进程再领一次。全曲率在固定紧正区，强 PDE/深谱假设未入。

## 4. 何时可以回 (1539′) 的整斜率

(1545′) 首先是未抽样的原八异 signed 后的**整物理档**；它不是对子标签任取绝对。因此与 (1538′) 的逐标签绝对包要区别。要在先前的**同一代表**上使用，可在 (1524′) 的原几何正范中先插这里的档：\(R=|\lambda|,\ |l|=v\)，所选的 \(G\) 段是原端源；\(v|\lambda|/S^2\) 及各倍档只看两个原公共下行。原 (1518′) 的变量是 \((\sigma,W,R,l)\)，所以插这些非负权在两份原 Hilbert 范内仍合法。原 (1522′) 证明是给定 \((R,l,\sigma,W)\) 的两个完整 \(j\)-端包再做正计数；加档、加真颜色与 \(g\)-段不增 (1525′),(1527′) 的方差上界。这里不需要也不可用特定谱面在各几何档的假正性。于是用 (1524′)–(1528′) **在这个物理档重新计算**，其八异几何满足
\(\mathbb E_\gamma |QV{\cal G}_8(\gamma)-{\cal G}_8|\lesssim A^{-.050190}\)；有限或软多个预定档可与 (1538′) 一起挑同一 \(.240\) 原始斜率。也可对 \(g\)-图固定、或只依共同原 \(R,l\) 的 (1546′) 用公共独立 Rademacher 号 \(\varepsilon_{g'}\)，右号 \(\varepsilon_{g'}\)、左号 \(({\cal B}\varepsilon)_g\) 在期望中准确还 \({\cal B}_{g,g'}\)。按分量的 Khintchine 与各原整数/有限标签只多项式多个，期望左号上确 \(\lesssim\sup\|{\cal B}\|_{\rm op}\sqrt{\log A}\)（先归一矩阵再用上述正根/极化）。这里斜率平均的比较误差相应为 \(\lesssim A^{-.050190}\sup\|{\cal B}\|_{\rm op}\)，不是对任意范的矩阵免费。如矩阵只在换 Fermi 后看 \(\eta,z\) 而非原共同变量，不转到 (1528′) 附加抽样。只在先前共同的平衡档且同一角色方向，若从新估的未调制 (1545′) 另去小 \(h_P\) 或旧 \(k\) 进程，才用 (1540′) 的整物理图、(1538′) 正包各自重付实际交；额外矩阵的最大条目另费，未声称其所有重交也过。不能对 (1545′) 任意裁杂乱素对。

真正最难处仍包括第三标记顶 \(G_1G_2\asymp F^2,\ J\asymp H,\ V,B\asymp S\)。本法在这项的四份中普通第一份只给 \(F H/S\le A^{+.020605+o(1)}\)；要再有净幂，尚须利用不同真 \(g,g'\) 时同一批非任意系数的相干或分母 \(p_1p_2\) 与整除 \(g|p_1x_1-p_2x_2\) 的进一步耦合。这里没有用一个零均值测验假冒这张全1表，也没有将八异首矩称为 frozen proposition 的证明。


---

## rawsixunmarkedcentralgeodesicincidence

# 原六素未扭中央的普通最大 Hecke 除数：整测地线与真实比值的跨模二阶入射，全公因的大 U 带

**分析依赖。** 下文将项目 #573 (1) 的 \(m=1,2\) 两条共同源大筛作为书面分析输入；它们上游的 #571–572 射影筛未在本稿独立证明，局部 Lean 恒等式不替代该分析审计。下列余量均是在此输入下证明的原物理子区结论。

同 centralweightedmarks 20:47:15.043663Z 剩八项中的四个**无内标纯外**方向：\(Q=q\mid t,\ B=D_o ss',\ t=qD_o\asymp S,\ s,s'\asymp S\) 各为原真两素，\(L=tss',D=js'-j's\ne0\)。从 centralheckefibers (1)–(3)、centralheckediscrepancy (1),(2) 和 centralpartnerproducts（PP）回到整个实轴；不是在已按 \(w\) 剪的谱子图上重设实权。专门攻普通最大层 \(\beta=h=\gamma=1,\ d=a=Ak,\ (U,Ak)=1,\ k\asymp G\le F,\ 0<|j|,|j'|\asymp J\le H_{\rm clk}\)，不限制 \((k,n)\)。原六角色着色，保同一指定 \(A\)、各自原有界内表与 \(j\) 帽。原归一 \(\mathcal N=(G/F)/(N^2S^3)\)。

令 \(C=qU,\ n=n_1\ne0\)，\(\mathfrak X=U|n|/N^2\)。主张是整个固定乘积档 \(\mathfrak X\asymp X\) 的实际**有号物理项**，不是给散射/某个谱项另设 \(\mathfrak X\)。选 \(C\asymp C_*\ge A^{.2500}\)，PP (7) 的最后两个平均项早已单独付这一整 \(C\) 范围的**完整**原负 DC，无须/不许给每档 \(n\) 分摊虚拟 DC；小 \(w\) 尾亦可从完整 DC 的 \(2w\,dw/w\) 和真实 \((H,U)\) 可和性直接还。本文所有 \(w\) 和 \(W\) 均未另截，\(U=0,n=0\) 两接触在本普通区不出现。

**三个可直接使用的整带：**
* \(X\ge A^{.0900},\ A^{.2500}\le C_*\le A^{.5850}\)：全部 \(G,J\) 和全部 \((k,n)\) 原物理档净 \(-.00040\)；
* \(X\gtrsim1,\ C_*\) 在同一下限到 \(A^{.5840}\)，若 \(J\le H_{\rm clk} A^{-.0030}\)，全部原物理档净 \(-.00060\)；
* \(X\gtrsim1,\ C_*\le A^{.5850}\) 同一下限，若 \(G\le F A^{-.0085}\)，全部原物理档净 \(-.00048\)。

各余量以原平方的 \((G/F)A^{-\epsilon+o(1)}\) 计。特别 \(q=1,\ U\ge A^{.5510}\) 时因 \(n\ne0,\ 2\log_A N\le.550596\)，**所有**实际档都有 \(X\gtrsim1\)。于是后两条真是 \(A^{.5510}\le U\le A^{.5840}\) 或 \(.5850\) 的全 \(n\)、全径轴、任意大的真 \((k,n)\) 付款，不止 PP 的 \(b=1\) 到 \(.5230\)。这不是说两者之间任意窗口已经相接。

## 1. 正规整轴从真下行的两个端点开始

本段与 PQ ellrawleftcentralgeodesic 20:37:24.060516Z §1 的上半平面距离公式相同；此处亲自回到**六素、\(d=Ak\) 的 \(d\) 个原中心**，而非借用对方不同的左标签估计。按 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4)，取真下行 \(\sqrt B(qU,z_0)\)，\((z_0,qU)=(U,B)=1\)，\(n=d z_0+qU b\) 来自 \(b\bmod d\) 全升举。由于 \((d,qU)=1\)，每个 \((n,qU)=1\) 对应唯一真实 \((z_0,b)\)，\(z_0\equiv n\bar d\bmod C\)。以 \(\xi_\infty=\alpha/(qU)\) 为 \(\Gamma W_B\) 将 \(\infty\) 送到的端点，\(\alpha\equiv\overline{Bz_0}(qU)\)；另一实际端点是 \(\xi_\infty-d/(L U n)\)，这是 determinant 1 给出的端点差，不丢 \(d\)。轴上从 \(b/d\) 至 \(\infty\) 的 \(dy/y\) 是双曲弧长。先移动球卷积到 seed 再沿整半圆积分，可把实际 cuspidal 代表的几何部分逐条写成
\[
 e_C\!\left(-A kD\,\overline{D_o ss'n}\right)
 \int b_0^2(1/v)\,
     P_\nu\!\left(\epsilon z+\mathfrak X\,v(1+z^2)\right)
 e\!\left(-\frac{Ak}{tN^2}\,v z
                   \left(\frac js-\frac{j'}{s'}\right)\right)\,dz\,\frac{dv}{v}.
\tag{1}
\]
这里 \(v>0\) 是固定紧正区间的相对高度（不是原内素），\(\epsilon=\operatorname{sgn}(n)\) 在指定端的相应符号（反号亦可另计）。取 \(y_*=(L\mathcal B)^{-1},\mathcal B=N^2/(Ak)\)，并作 \(\Im Z=y_*v,\ \Re Z=\xi_\infty+\Im Z\,z\)，面积即 \(dz\,dv/v\)。半圆真半径 \(d/(2LU|n|)\) 给有号距离之双曲正弦 \(\epsilon z+LU|n|y_*v(1+z^2)/d\)，所以 (1) 的乘积标尺是 **\(U|n|/N^2\)**，既无 \(k\) 亦无 \(q\)。而完整非零原频 \(H=-D\) 给所写连续相（两个真钟共享 \(vz\)）。\(C>1\) 已排 \(n=0\)。\(b_0\) 为同一原 seed 帽。

弧长方向的积分恰为 PP (1) 的密度：若 \(\zeta\) 为有号距离的双曲正弦，垂足弧长 \(t'\) 把球心距离写作 \(\operatorname{arcosh}(\sqrt{1+\zeta^2}\cosh t')\)。故
\(P_\nu(\zeta)=R^{3/2}\int_{\mathbb R}K_R(\operatorname{arcosh}(\sqrt{1+\zeta^2}\cosh t'))dt'\)，没有再乘 \(M_\nu\)。对 \(X\gtrsim1\) 其正包有实际曲率：
\[
 \begin{split}
 x&=\max(0,\log_A X),\quad r_*=.642,\quad a_*=.655,\\
 \psi(x)&=a_*\bigl[r_*-\sqrt{r_*^2-\min(x,r_*)^2}\bigr],\\
 {\cal Z}_X&=X^{-1/2}A^{-\psi(x)+o(1)} . 
 \end{split} \tag{2}
\]
解释为：在 (1) 的正上界将 \(z\) 换为 \(\zeta=(k/G)(S/t)v z\)。倍数与其逆有界；在 \(v\) 的紧区间及真 \(\mathfrak X\asymp X\) 上，如 \(X\) 足够大，则
\(\left|\epsilon z+\mathfrak X v(1+z^2)\right|\gg X(1+\zeta^2)\)。\(X\asymp1\) 时至少在 \(|\zeta|\gg1\) 同样成立，紧 \(\zeta\) 上只需 \(P_\nu\lesssim1\)。由 PP (1) 的真 Abel 核，
\[
 P_\nu(y)\lesssim (1+|y|)^{-1/2}g_R(\operatorname{arsinh}|y|),\quad
 g_R(u)\lesssim
 \exp\{a_*[\sqrt{R^2-\min(R,(|u|-O(1))_+)^2}-R]\},\quad R=r_*\log A .
\]
后一式来自 sphericalabel (1) 的归一 \(I_0\) 实帽与定宽紧正卷积；任何定宽平移即使在根号端点只花 \(\exp(O(\sqrt{\log A}))=A^{o(1)}\)。全支为 \(x\le r_*+o(1),\ |\zeta|\le A^{O(1)}\)。故所有记录在**同一个** \(\zeta\) 上有非负点包 \({\cal Z}_X\,O(1/\langle\zeta\rangle)\)（软常数），其整积分仍为 \({\cal Z}_X A^{o(1)}\)。这一步专为 \(X\gtrsim1\)；当 \(X\) 真为负幂时，第二端附近的大 \(z\) 可抵掉线性项，不能宣称等式 (2) 仍同时上确。尤其不把 \(M_\nu\) 的全质量再乘给 (2)。

## 2. 全部 \(k,n\) 共有因子：一个不依内钟的整数比重数

在 (1) 经上节共同实模式后，两钟的有限地址都是 \(y\bmod C\) 的同一真正单位：
\[
          y D_o n=-A k\pmod C,\qquad
 F_{\zeta}(C,y)=\sum_{\substack{s\perp C\\ 0<|j|\asymp J,\ (s,j)=1}}
       \beta_s f_0(j/J)e_C(y j\bar s)\,
             e\!\left(-\frac{AG}{SN^2}\zeta\,\frac js\right).             \tag{3}
\]
两不同原色内表都保；半素与 \(D_o\) 的互素已在真六色上自动，\(s\perp k\) 来自 \(G<E\)，不额外要求 \(s\perp n\)。不论 \((q,U)>1\) 与否，\((A,C)=1\)，\((D_on,C)=1\)，原 \(b_k\) 与 \(t\) 权在随后上包时只用模长。\(q\) 是指定一种外标签（1、一素、二素），若固定 \(C\) 则 \(q|C\) 仅软多。定 \(q\asymp Q_0,\ U\asymp U_0,\ C_*\asymp Q_0 U_0\)。实际有号 \(b=D_o n\asymp B_*:=S N^2 X/C_*\)；每个非零 \(b\) 只软多个 \(D_o,n\)，\(D_o=1\) 亦然。令 \(I(C,y)\) 为 (3) 真物理记录的个数。两票为
\[
 \|I\|_\infty\lesssim G(1+B_*/C_*),\qquad
 \sum_{C,y} I(C,y)^2\lesssim (G B_*)^2+C_*G B_* .                    \tag{4}
\]
第一式是每个非零 \(k\) 对 \(b\) 真一类。第二式同时处理任意大的 \((k,n)\)，不是先按 \(b_0=(k,n)\) 各领一个空端点。开两份 \(k_i,b_i\)，若 \(k_1 b_2-k_2 b_1\ne0\)，则同地址迫真 \(C\) 除该非零整数（先用 \(A\perp C\)），每组至多软多个 \(C\)，每个 \(C\) 至多一个 \(y\)。若字面等，用真最简比 \(k_1/k_2=u_1/u_2,\ \max(u_1,u_2)=u\)；\(k_i=h u_i,\ b_i=l u_i\) 其中 \(h>0,l\ne0\) 有号。定 \(u\) 至多 \(O(u)\) 对 \((u_1,u_2)\)、\(O(G/u)\) 个 \(h\)、\(O(B_*/u)\) 个 \(l\)，非空时短倍数无虚 \(+1\)。总 \(O(G B_*\log A)\) 个真碰撞，各自再计 \(O(C_*)\) 个模。这是实际**共同比例**给的账；\(gcd(k,b)\) 不是被假成1。恢复每个 \(b_i\) 的 \(D_{o,i},n_i\) 和每个 \(C\) 的真 \(q_i\) 都只有除数软重。若 \(B_*\) 太短而无实际非零整数，整档为空。

## 3. 两个不同正范取优，不把它们的收益相乘

固定 \(\zeta\)，[原 #573(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) \(m=1,2\) 给
\(\sum_{C,y}|F_\zeta|^2\lesssim(C_*^2+SJ)SJ\) 和
\(\sum_{C,y}|F_\zeta F'_\zeta|^2\lesssim(C_*^2+S^3J)(SJ)^2\)。
输入的相在 (3) 只依原 \(s,j,\zeta\)；因此是这一定理准许的有界共同表，不随 \(C,y,k,t,n\) 改帽。各模只取真有限单位点，所还射影权已在原 #573 的统一定理中整均化，绝不逐模将阶乘写软。由 (2),(4) 得同一真实标量的两份上包：
\[
 \begin{split}
 {\cal E}_1 &\lesssim
 \frac GF\,\frac{J{\cal Z}_X}{N^2S^2}\,
       G(1+B_*/C_*)(C_*^2+SJ),\\
 {\cal E}_2 &\lesssim
 \frac GF\,\frac{J{\cal Z}_X}{N^2S^2}\,
       (G B_*+\sqrt{C_*G B_*})(C_*+S^{3/2}\sqrt J).
 \end{split}                                                           \tag{5}
\]
首式在同一个 \(I\) 上用上确，再两臂原二范；次式 Cauchy 一次配真正 \(I\) 二范与两臂联合四范。此处可对实际物理终端的有界乘子作同样估计，只要它不拆已经合好的两个 \(F\)（不可按 \(j,j'\) 后选终端）。实模的共同包仅一份。

在两式中相同或易付项是
\({\cal Z}_X GJX/S,\ {\cal Z}_X GJ^2/(N^2 S),\
{\cal Z}_X GJ^2X/C_*^2\)（整体 \(G/F\) 略）。因
\(\sup_{0\le x\le r_*}(t x-\psi(x))
   =r_*(\sqrt{a_*^2+t^2}-a_*)\) 对 \(t\ge0\)，有 \({\cal Z}_X X\lesssim A^\mu,\ \mu=.108517089\)；\(C_*\ge A^{.2500}\) 给第一、三项分别 \(-.00734491,-.00366491\)，第二远低。真正互为替代的两项为
\[
  {\cal Z}_X\,\min\!\left\{\frac{G\sqrt S\, J^{3/2}X}{C_*},\
                            \frac{G C_*^2J}{N^2S^2}\right\}
 \ \le\ \frac{G J^{4/3}}{N^{2/3}S^{1/3}}\,X^{1/6}A^{-\psi(x)+o(1)} .
\tag{6}
\]
确对大括号内第一项取 \(2/3\)、第二项取 \(1/3\)，\(C_*\) 恰消；\({\cal Z}_X\) 的 \(X^{-1/2}\) 只抵一次。由真实球的 \(t=1/6\) 上确和 PQR 角，(6) 一致 \(-.00692026\)。这不是从两张不同的剪图拿负幂相乘；先从两同父上界移出其余正误差，才对同一最小值插值。

真正余二税（全的估计显然还可直接取 (5) 较优者）因此至多
\[
 (G/F)\,A^{-\psi(x)+o(1)}
       \left\{\frac{C_*\,J\sqrt G}{N S^{3/2}}
                     +\frac{\sqrt G\, J^{3/2}}{N}\right\}.
\tag{7}
\]
第二项是字面同一有理比例的原四范面积，不是所有目标无撞的假设。顶 \(G=F,J=H_{\rm clk},x=0\) 原 16 角其指数为 **\(+.003680\)**，未由本稿穿线；此余亏不可写成已受控常项。

## 4. 回真实数值窗

(7) 在 \(C_*=1\) 的首项原最大指数 \(-.581702\)（此值只作指数线的截距）。\(\psi(.0900)=.0041525122\ldots\)，对 \(x\ge .09\) 单调不减，故 \(C_*\le A^{.5850}\) 时两税至多 \(-.00085451,-.00047251\)。当 \(J/H_{\rm clk}\le A^{-.0030}\)，两税在 \(X\gtrsim1,C_*\le A^{.5840}\) 内至多 \(-.000702,-.000820\)；当 \(G/F\le A^{-.0085}, C_*\le A^{.5850}\) 则 \(-.000952,-.000570\)。全报在整平方标尺，原一次值另依相应比较取根。从 \(X\sim1\) 延至任意大真 \(X\) 靠的是式 (2),(6) 的径弧量，不是把以前的小 \(U,w\) 窗同新的 \(z\) 窗直接相交。这里对四个纯外 \(Q=q\mid t\) 的普通 \(d=a\) 才成立；其余四个每端含一内标的未薄方向、\(d\ne a\) 一般主层及真正 \(X\sim1,G\sim F,J\sim H_{\rm clk}\) 的密集相关仍开放。


---

## rawsixunmarkedcentralinnerunitrow

# 六素中央首矩的一对真正内标：Fermi 横轴的精确零模、满钟的单参考与本征小下行

同原 centralheckefibers（CF）、centralheckediscrepancy（CD）、centralweightedmarks（WM）以及 centralgeodesicincidence（CGI）的**固定 \(A\)**，不取一个新局部谱号；六个素颜色先在四异有号和中固定。这里正攻尚未付款的不带 \(1/\ell\) 单项：\(s=pv,\ s'=p'v',\ t=rb\)，取真内标 \(Q=pp', B=t v v', L=tss',D=js'-j's\ne0\)，\((D,ss')=(Ak,L)=1\)。各素 \(\ge E=A^{.166050},\ s,s',t\asymp S,\ k\asymp G\le F,\ 0<|j|,|j'|\asymp J\le H_{\rm clk}\)，真 \((j,s)=(j',s')=1\)，两内表各为共同有界 \(\beta_s\) 与定阶光滑 \(j/J\) 帽，原归一 \(\mathcal N=(G/F)/(N^2S^3)\)。在普通最大 Hecke 除数 \(\beta=h=1,\ d=a=Ak,\ {\cal B}=N^2/d\) 上作估计；本稿不处理其他 Hecke 除数或其它外素标号。

**结论。** (i) 此整 \(d\) 的 \(U>1\) 水平参考全体（包括 \((U,d)>1\)）与互补 \(B\) 的全部参考均已付；\(U=1\) 的参考可能很大，绝不直接舍。(ii) \(U=1\) 的完整有号物理行减它自己的**全部**水平参考已付，所有真正的 \(k,j,\nu\) 都保留；(iii) \(1<U\le A^{.0105}, (U,d)=1\) 的全部原物理行亦可付，不论其 \(n\) 与 \(k,A\) 的公因。误差分别见后，统一可留 \((G/F)A^{-.00055+o(1)}\)。这使随后能在互补取向的物理表先扣**全** \(U_{\rm can}=1\) 纤维，而非在一个有号大项里逐条丢疑似整零。本稿不需 #571–573 的分析大筛；其余谱父声明与原归一仍照 CF/CD。全八中央单项并未付清。

## 1. 一个整行的水平平均确是连续 \(n\) 而非配给每个点的负值

令 \((U,d)=1,\ (U,B)=1\)，用 CGI §1 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4) 的真下行 \(\sqrt B(QU,z_0)\)，\(n=d z_0+QU b,\ b\bmod d\)，\((n,QU)=1\) 保原全部 \(d\) 个加性中心。在实端 \(\xi_\infty=\alpha/(QU)\) 写 \(y=y_*v_0,\ x=\xi_\infty+y z,\ y_*=(L{\cal B})^{-1}\)，\(v_0\asymp1\) 在固定正帽上。\(P_\nu\) 是同一真实径球在测地弧长上的积分，偶且非负，\(\int_{\mathbb R}P_\nu=M_\nu\lesssim A^{.108517089}\)。给有号整数 \(n\)，真实径因子可以统一写成
\[
 K(n)=P_\nu\!\left(z+\frac{U n}{N^2}v_0(1+z^2)\right),\qquad
 {\cal R}=-\frac{Ak}{tN^2}\,v_0 z.                                           \tag{1}
\]
这是将两个端点差的有号半径一直保到 \(P_\nu\)，必要时一次用其偶性；实线性两钟为 \(e({\cal R}j/s)\) 及对端共轭。符号 \(e(x)=e^{2\pi ix}\)。还要积 \(b_0^2(1/v_0)dz\,dv_0/v_0\)。定 \(t,k,s,s',j,j',U,v_0,z\)，有限 \(n\) 系数为 \({\bf1}_{(n,QU)=1}e_{QU}(-dD\,\overline{B n})\)，真正整周期平均 \(c_{QU}(D)/(QU)\)，因 \(d,B\) 在此为单位。

在这一平均上以 \(\int_{\mathbb R}K(x)\,dx\) 替代 \(\sum_nK(n)\)，**恰是同 \(U\) 自己的 full DC**。确连续积分为 \(N^2 M_\nu/[U v_0(1+z^2)]\)，且 \(\int_{\mathbb R} e({\cal R}(j/s-j'/s'))\,dz/(1+z^2)=\pi e^{-2\pi |H|v_0/(L{\cal B})}\)，其中 \(H=-D\)。于是连 \(v_0\) 积分后正好是 CF/CD 与 orbitinnermatch (6) 的
\[
 \frac{N^2 M_\nu}{Q U^2}\,c_{QU}(D)\,{\cal K}(H/(L{\cal B})),
 \quad {\cal K}(\xi)=\pi\int b_0^2(1/v_0)e^{-2\pi|\xi|v_0}\,dv_0/v_0^2 .
                                                                            \tag{2}
\]
原 \(d{\cal B}=N^2\)，没有另乘 \(d\) 或 \(Q\)。一般 \((d,U)>1\) 的整 \(U\) 水平平均亦是 (2)，直接由原 full 水平积分得，勿在这种行套上面单一 \(n\) 的单位相。可在 (1) 的实/整 \(n\) 两处用**同一个**滑的有号 \(|n|\asymp Y_N\) 数字分割；各连续片的总和才是 (2)。不为任意单条 \(n\) 假造负参照；零点非单位、连续点质量零。

写 \(X=U Y_N/N^2>0,\ T_X=1+X^{-1}\)。对 \(\Phi(\xi)=\psi(\xi)P_\nu(z+X\xi v_0(1+z^2))\)（\(\xi\) 取一个固定符号的紧正/负档，\(\psi\) 光滑）有一非负共同实包
\[
 |\widehat\Phi(\lambda)|\ll_C B_{v_0,z}(X)(1+|\lambda|/T_X)^{-C},\qquad
 \int B_{v_0,z}(X)\,dz\,dv_0/v_0\ \lesssim\ {\cal M}_X
 :=\min(M_\nu,X^{-1/2},M_\nu/X).                                           \tag{3}
\]
原整 \(n\) 单点在相同 \(X\) 的径积分也 \(\lesssim{\cal M}_X\)：在真 \(v_0\) 的正紧区先积，不声称 \(v_0,z\) 点态就有 \({\cal M}_X\)。说明：同 ellrawleftcentralgeodesic §2 的二次根证明，此处核换成实际 \(a_*=.655,\ R=.642\log A\) 的固定卷积逆 Abel。[Zagier (2.20)–(2.22)](https://people.mpim-bonn.mpg.de/zagier/files/scanned/EisensteinSelberg/eisenstein-selberg-I-978-3-662-00734-1_11.pdf#page=17) 中 \(w=\cosh r-\cosh\rho\) 后以定阶导数打原紧平滑卷积，所得正包 \(P_+\) 满足 \((1+|P|)^j|P_\nu^{(j)}(P)|\lesssim P_+(P)\)，\(\int P_+\lesssim M_\nu,\ \int P_+(1+|P|)^{-1/2}\lesssim1\)。后两界由真球径包 \(e^{-\rho/2}\exp\{a_*[\sqrt{R^2-\min(R,(\rho-O(1))_+)^2}-R]\}\) 及 \(P=\sinh\rho\cos\theta\) 整角；原点用偶光滑。\(w=X|\xi|v_0\asymp X\) 时 \(w(1+z^2)\ll T_X(1+|P|)\)；换 \(P=\pm z+w(1+z^2)\) 的两根，定 \(P\) 后对 \(w\) 紧倍率平均 Jacobian \(\ll\min(1,[X(1+|P|)]^{-1/2})\)（端 \(w_*=(P+\sqrt{P^2+1})/2\) 的根号可积）。反先 \(w\to P\) 给 \(X^{-1}\int dz/(1+z^2)\int P_+\)。这些给 (3) 及逐真实 \(n\) 的积分界；两个用途各用一次。超小 \(X\) 的连续尾用 \(X{\cal M}_X\ll X M_\nu\)，不另放虚整数 1。

## 2. 真小模大乘积：连同原参考一次付

在 \((d,U)=1\) 处，成对源和及所有真 \(e({\cal R}j/s)\) 在固定 \(v_0,z\) **不随 \(n\)**；故先按 \(QU\) 的完整单位进程在带 \(\psi(n/Y_N)\) 反 Poisson。零频就是上一节的同片参考，非零模 \(m\) 的实频 \(mY_N/(QU)\)。当
\[
                \frac{N^2 X}{Q U^2(1+X^{-1})}\ \gg A^{\epsilon},          \tag{4}
\]
用 (3) 取足够大固定降阶，整非零 \(m\) 含原所有真门与有界权任意幂小。这里即使 \(p,p'\) 随两内表变，先对每对真实源完成也合法；没有各自虚设 \(U\) 或 \(n\) 再乘方差。对 \(U=1\) 用 \(X\ge A^{-.1065}\)，对 \(1<U\le A^{.0105}\) 用 \(X\ge A^{-.0965}\)。因 \(Q\le O((S/E)^2)\)，真实 PQR 十六角 (4) 各有至少 \(+.002572,+.001572\) 库存。大的 \(X\) 更足，紧原球令非空整数档多项式长，尾按 (2),(3) 可先合法截掉。

## 3. 两次读素而不乘两个短钟损；\(U=1\) 的大项要与负均值精确配对

先定 \(U,n\ne0,k,t,v_0,z\)。若 \((n,U)>1\) 整源零；否则一臂有限钟为 \(e_{Up}(-d j\,\overline{t v n})e({\cal R}j/(pv))\)，其中 \((p,n)=(v,U)=1\)（其余真外门照旧）。本节 \(U\le A^{.0105}<E\)。在全 \(j\) 的 Poisson 中给真整数 \(y\equiv-d/(t v n)\pmod{Up}\)，且 \(w=v y=x+Ui\) 在中心 \(-{\cal R}U\)、半宽 \(O(US/J)\)；\(x=-d/(tn)(U)\) 固定，故 \(i\) 只 \(O(1+S/J)\) 种。\(w\ne0\)：即使 \(U=1\)，\(p\nmid d\) 强制 \(y\not\equiv0(p)\)。由 \(v|w,\ p|tnw+d\ne0\) 先后读两枚真素（第二式由 \(t>1,\ t\perp d\)），每 \(i\) 只有除数软重，每条频费 \(J\)，所以 \(\lesssim S\)。快速衰减的远 Fourier 档或 \(|{\cal R}|\) 较大时中心仍多项式，全程不从零读素。

去 \(v|j\)，令 \(j=v c\)，容量 \(J/v\)。此时 \(y\equiv-d/(tn)\pmod{Up}\)，在同一 \(U\)-进程内、中心 \(-{\cal R}U\)、宽 \(O(US/J)\)，故 \(O(1+S/J)\) 个 \(y\)，真实 \(p|tn y+d\ne0\)。把消去的 \(v\asymp V_p\) 全合只 \(O(V_p)\) 个，正好抵 Poisson 的 \(1/v\)。若 \(J/v\) 太短使原非零 \(c\) 窗为空，直接为0；非空时 \(J/v\gg1\)。所以这张孔也是 \(\lesssim S\)。去 \(p|j\) 则有限只在 \(U\)：\(j=p c\)，依 \(v\) 的分母及 \(v y=x+Ui\) 同样真给 \(O(1+S/J)\) 个；当 \(U>1\) 时 \(x\) 单位，\(v y\ne0\) 并读 \(v\)，消去的 \(p\) 由 \(J/p\) 抵其人数，亦 \(\lesssim S\)。\(pv|j\) 空。由此 \(U>1\) 整个臂 \(\lesssim S\)，不是 \(S(1+J/E)\)。

在这些 \(U>1\) 的 DC，\(p,p'\) 若整除 \(U\)，真 \(p^2|QU,\ p\nmid D\) 令 (2) 严格零；否则 \(c_{QU}(D)=c_U(D)\)。在 \(U\) 圈的完整单位变量依两内素对真正换成 \(w/(ss')(U)\)，因为余 \((U,tss')=1\)。两臂只剩 \(e_U(wj/s)e({\cal R}j/s)\)，各带真实 \(1/p\)；全 \(j\) 与两孔均可由 \(s y=w+Ui\ne0\) 或消去一素后相同原实窗整读，分别 \(\lesssim S/E\)。此点甚至适用**任意 \(U>1\)**、不须 \(U\perp d\)：用 (2) 的 \(c_U(D)\)，不取含 \(d\) 的非单位相；\({\cal K}\) 以其上节真实 \(dz/(1+z^2)\) 表示以分开两臂。遂完整 \(U>1\) 的全部 DC 至多
\[
 (G/F)\,G M_\nu/E^2\quad\text{(原最坏指数 \(-.17602091\))}.               \tag{5}
\]
这里 \(\varphi(U)/U^2\) 只合到足够大固定幂 \(A^C\) 后付对数，余下按原非零 \(D\) 的 \(\sum_{U>A^C}(U,D)/U^2\lesssim A^{-C}\) 真除数平均还，不做无穷调和和。另一端四素 \(B\) 的整 DC 照 CD §1 由至少三素、\((H,t)\) 真的一份外平均，以 \(-.00181491\) 或更好独立控制。

剩 \(U=1\) 的 \(p|j\) 真孔不能再除 \(w=0\)。取实际整臂 \(F_n\)，定义
\[
 B=\sum_{p,v}\beta_{pv}\sum_{j=p b} f(j/J)e({\cal R} b/v).
\]
此处 \(B\) 暂作一臂的幅，不是外级。对每个**非零** \(n\)，刚核的全 \(j\) 与 \(v|j\) 两支给 \(F_n=-B+O(S A^{o(1)})\)：恢复缺 \(p|n\) 时每个真 \(p|n\) 的 \(O((S/p)J/p)\le S A^{o(1)}\)，这样的 \(p\) 仅除数软多；\(|B|\lesssim SJ/E\)。定 \(U=1\) 的真正单位平均臂是 \(\mu_F=-\sum_{p,v}\beta_{pv}p^{-1}\sum_{(j,pv)=1} f(j/J)e({\cal R}j/(pv))\)。不是把 \(n\) 取作所有素模的一个巨大整数。Poisson 表明 \(\sum_{j=p b}f e-\frac1p\sum_j f e\) 只含实监频 \(\widehat f(J(mv-{\cal R})/(pv)),\ p\nmid m\)，前因 \(J/p\)；\(m\ne0\)，故短窗 \(|mv-{\cal R}|\lesssim S/J\) 的每个非零整积真读 \(v\)，消去的 \(p\) 的数恰抵其分母。均值中两真 \(j\) 孔的额外 \(1/p\) 亦给 \(O(S)\)。所以 \(\mu_F=-B+O(S A^{o(1)})\)。原四色使不同 \(p,p'\) 的 **同一 \(n\)** 圈在一对固定真实表上真 CRT，故联合参考是这两种单边均值的乘积。物理与参考各自扣出 \(B\bar B'\) 后的两端误差分别
\[
                    \ll S^2(1+J/E)A^{o(1)}                       \tag{6}
\]
而不是 \(S^2(1+J/E)^2\)。在真实选择后的 \(n\) 小表中不能把两项大 \(B\bar B'\) 直接约掉；数值标尺如下。

## 4. 归一与整 \(U=1\) 接触的用法

各 \(\mathfrak X=U|n|/N^2\asymp X\) 档，真的非零 \(n\) 数至多 \(O(N^2 X/U)\)，短至无非零整数则空。连续同长。真 \(s,z\) 积分仅一份 \({\cal M}_X\)，\(\sum_{U\asymp U_*}1/U=O(1)\)（\(U=1\) 单列），两实际外素仅 \(O(S)\) 对，单 \(G\) 份。于是 \(U>1,\ X<A^{-.0965}\) 的物理和自己的同片参考 \(\ll(G/F)GX{\cal M}_X\)，因 \(X{\cal M}_X\le\sqrt X\) 得 \(-.000688\)。

\(U=1,\ A^{-.15}\le X<A^{-.1065}\) 的 (6) 两余费 \((G/F)GX{\cal M}_X(1+J/E)\)，最坏 \(-.001620\)。保留下的真常钟 \(B\bar B'\) 在**模1** 的同一整档做 (4)，此时 \(N^2 X^2\ge A^{.250556}\)，所以其整数和与同连续积分差任意幂小；它依 \(k,t,v_0,z\) 不依 \(n\)，未重借 \(Q\) 的零频。更小 \(X<A^{-.15}\) 不劳抵消，直接对两真幅、两原参考用 \(G\sqrt X(1+J/E)^2\) 得 \(-.019282\)。故真 \(U=1\) 整体已付到 \((G/F)A^{-.0015+o(1)}\)，其原 DC 本身不称小。配合 (5) 后，余下的几何是整个 \(U>1\) 原样本扣除已知小行；它也可以经完整有理端点反折解读，但不允许把刚消去的大参考再次分配到另一支。这些结论不由裁好的低本征形式逐项成立。


---

## rawsixunmarkedcentralmarkedopposite

# 最大 Hecke 除数的真实换端：去完整 \(U_{\rm can}=1\) 纤维，两内标 Kloosterman 的原短 \(j\) 合与宽 \(U\) 相消

固定同一 \(A\)，前置 centralinnerunitrow 21:07:55.907862Z、CF、CD、WM、CGI。只取中央首矩 \(\beta=h=1,\ d=a=Ak,\ {\cal B}=N^2/d\)，原 \(G,J,N,S,E,t=rb,\ s=pv,s'=p'v',\ (d,L)=1,\ D=js'-j's\ne0,\ L=tss'\) 与真实两 \(j\) 孔。无内素倒数的四个**每臂一内标**单项，保六个真颜色及原有界的两源 \(\beta_s f(j/J)\)，不剪低谱或挑权。取
\[
 Q=q p p',\quad B=D_o v v',\quad qD_o=t,\qquad
 \mathcal N=(G/F)/(N^2S^3).
\]
根据全圈可翻 \(B,Q\)，本稿在 \(q=t\) 或一真外素 \(q\) 的**指定真实取向**陈述，不假此处下行 \(U\) 与另一取向的下行同名同值。令 \(V\) 是 \(U\) 的实际整数倍档，\(\mathfrak X=U|n|/N^2\asymp X>0,\ Y=N^2 X/V\)，以下实际 \(U,|n|\) 及乘积用固定光滑倍档；区间可由该分解组成，非声称可任意给每个 \(U\) 换系数。

**满 \(G,J\) 结论。** (a) 对在一个取向有 \(q=t,\ D_o=1\) 的两种内标，先按 §1 真正去掉其互补方向的整个 \(U_{\rm can}=1\) 行及其可能很大的参考，然后在此 \(q=t\) 取向、\((U,d)=1\) 的所有真剩记录中，
\[
       V\ge A^{.4710}\max(1,X)^{3/4},\qquad Y\le A^{.1659}              \tag{1}
\]
的整有号物理档 \(\ll (G/F)A^{-.0035+o(1)}\)，不限制 \((k,n)\)，剩余条件 \(n\nmid d\) 是**所扣整圈的精确后果**，不是将某个昂贵子图丢掉。\(X\asymp1,\ V\ge A^{.4710}\) 自动有 \(Y<E\)，包括 \(V\) 达 \(N^2\) 附近的所有非空档。(b) 另外两种 \(q,D_o\) 各一真素的中央单项，事前按实际六角色的尺度选 \(B\ll S^{3/2}\) 的取向；在 \((U,d)=1\) 的整个
\[
                   V\ge A^{.5497}\max(1,X)^{3/4}                       \tag{2}
\]
上原有号档统一 \(\ll(G/F)A^{-.00038+o(1)}\)，含 \(n|d\)，仍不假外素或非单位分布。两端原 DC 都确已付。若不交换取向，可用下文 (7) 自己的真实 \(B\) 尺度。这些是原普通最大 \(d\) 内真正的有号片，不称四个完整单项、另四个纯外项、一个新谱宗族或 frozen 主引理已过。本篇在这些行的估计不用通用 #571–573 分析命题。

## 1. 哪个字面整除支正好是刚扣掉的真实整行

\(q=t\) 时本几何 coset 为 \(\Gamma W_B,\ B=vv'\)；另一取向是 \(\Gamma W_{Q},\ Q=tpp'\)，其下行模的前缀为 \(vv'\)，即 centralinnerunitrow 中的 \(Q_{\rm can}=vv'\)（互换两对内素即同引理）。两原单项的标签若交换 \(p,v\) 则同证；从 \(w_T(1+w_r)(1+w_b)w_p w_{p'}\) 的四项中，外标取零或两枚正好是这两种。先在 \(b(d)\) 的完整有理圈令 \(\eta=(b,d),l=d/\eta,b/\eta=b_0\)，以真实置换 \(b_0'\equiv-\overline{L b_0}\pmod l\)（\(l=1\) 单点）翻整轴。具体
\[
 S=\begin{pmatrix}\sqrt L\,b_0&-(L b_0 b_0'+1)/(l\sqrt L)\\
 l\sqrt L&-\sqrt L\,b_0'\end{pmatrix}\in\Gamma_0(L)W_L,\quad
 S(b_0'/l+iy)=b_0/l+i/(L l^2y).
\]
该等距保径核与 \(d\log y\)，且 \(\Gamma W_B S=\Gamma W_Q\)；矩阵下行模规范及 cusp 相见 [Kıral–Young (2.8)–(2.14)](https://arxiv.org/pdf/1710.00914#page=4)。将真实 \(\sqrt B(QU,z_0)\) 乘 \(S\)，其首坐标是 \(\sqrt Q\, B(Q U b_0+l z_0)\)。因此取代表正号后
\[
 U_{\rm can}=|n|/\eta,\qquad n=d z_0+QU b.                              \tag{3}
\]
在本稿所估 \((U,d)=1\) 上，\((n,d)=(b,d)=\eta\)，所以 \(U_{\rm can}=1\) 当且仅当 \(|n|\mid d\)。在**全 \(d\) 真几何**中，两端 \(b\) 与 coset 构成双射，先在 canonical 父付掉 \(U_{\rm can}=1\) 的完整样本减其完整 DC，再把余真实样本按 (3) 搬来；\((U,d)>1\) 等未研究行也按其自身 (3) 加工但不宣称小。互补取向其余 \(U_{\rm can}>1\) 的完整真水平 DC 已由 centralinnerunitrow (5) 付过。此 \(q=t\) 取向自己的水平 DC 因 \(Q\) 有四真素、\((D,ss')=1\)，由 CD §1 的真 \((D,t)\) 外平均已付。两个非零连续与两半延伸误差仍 CF/CD 同父。这里绝不只正删 \(n|d\) 的某部分而留下其可能很大的原参考；也不把原本不同的 \((U,d)\) 交叉偷偷当作同样本。

当 \(q,D_o\) 皆为一个外素时各方恰三素，CD §1 已单付两份全 DC，毋须 (3) 再去任何一行。可以在所有 \(b(d)\) 尚完整时按事前原六个角色已给的倍档比较 \(B,Q\)，选较小的一向；因 \(BQ=L\asymp S^3\)，有 \(B\ll S^{3/2}\)，只差固定倍数。此选择不依 \(b,U,n,j\) 或某个物理复相，翻后用新 \(U\) 的真值。

## 2. 第二端最后一次互反，真 \((U,d)\) 门只开一个除数

在 CGI 的 \(\xi_b=\xi_\infty-d/(LUn)\) 写 \(x=\xi_b+y z,\ y=y_*v_0,\ y_*=d/(LN^2)\)。令 \(\epsilon=\operatorname{sgn}n,\ n_+=|n|>0\)。由两端相差和加性互反，相位**精确**为
\[
 e_{QU}(-dD\,\overline{B n})\,e(dD/(LUn))
     =e_{B n_+}(\epsilon dD\,\overline{QU}).                             \tag{4}
\]
实频仍 \({\cal R}=-d\,v_0 z/(tN^2)\)，两原钟分别 \(e({\cal R}j/s)\) 与其对端共轭；径帽 \(P_\nu(\pm z+\mathfrak X\,v_0(1+z^2))\) 的线性符号随所选端、\(n\) 而变，曲率仍是同一 \(\mathfrak X\)。全实帽的共同 Fourier 包用 centralinnerunitrow (3)，针对 \(U/V\) 变而非 \(|n|/Y\) 变，完全相同：\(T_X=1+1/X,\ \int B_{z,v_0}\lesssim {\cal M}_X\)。\(v_0\) 是实相对高度，勿与真内素 \(v\) 混。

固定真 \(k,t,n\) 后 \((n,Q)=1\)，另有 \((U,Bn)=1\)，**没有**另加 \((U,Q)=1\)。用 \({\bf1}_{(U,d)=1}=\sum_{\ell|d,\ell|U}\mu(\ell)\)。如 \((\ell,B n)>1\) 则该项真空，否则置 \(U=\ell u\)；\(d'=d/\ell\) 为整数，所以在 (4) 有 \(\epsilon d'D\,\overline{Q u}\)，没有莫名的 \(\bar\ell\) 残相。事前 \(d\perp L,\ \ell|d\)，真 \((u,B n)=1\) 且 \(u\) 无需与 \(d\) 互素。\(Y<E\) 保证 \((n,L)=1\)。完整 \(u\) Poisson 的因子与有限和为
\[
 \frac{V}{\ell B n_+}\sum_{m\in\mathbb Z}
 \widehat\Phi\!\left(\frac{m V}{\ell B n_+}\right)
 S(\epsilon d'D\,\bar Q,m;B n_+),\qquad
 S(h,m;M)=\sum_{x(M)^*}e_M(h\bar x+mx).                                \tag{5}
\]
几何本来可乘各倍档的固定光滑实帽，已入同一个 \(\Phi\)。所有原任意系数 \(\beta_{pv},b_k\) 与 \((j,s)=1\) 仍在，不让它们随整数 \(u\) 或输出 \(m\) 任意变。真实软数 \(\ell|d\) 不因 \(m=0\) 而另生一份除数损。完整 \(\sum_{n\asymp Y,\ n\neq0}1\ll Y\)，无虚 \(n=0\)。

## 3. 全非零频率在真实两个标素分别做原 \(j\)，不用假 \(v,v'\) 独立

开 (5) 的 \(D_on_+\) 单位残余圈（若模1则单点）。因 \((D_o n_+,vv')=1\)，余下的两个真内素 CRT 页：在 \(v\) 处 \(D=j p'v'\) 故一相是真 \(S_v(\alpha j,\beta m)\)，\(\alpha,\beta\) 为单位且不随 \(j\)；\(v'\) 处同样只含对端 \(-j'\)。余圈在 \(j,j'\) 是一个可分的线性相，\(m\) 相只随余圈；固定一组真 \(p,v,p',v'\) 后原 \(\beta_s,\beta_{s'}\) 与此二钟无关。真实 \(j\)-Poisson/全 \(v\) 圈使对任一实移 \(\theta\) 与任意整数 \(m'\) 有
\[
 \left|\sum_{(j,pv)=1} f(j/J)e(\theta j) S_v(\alpha j,m')\right|
       \lesssim J+v.                                                      \tag{6}
\]
确打开 \(x(v)^*\)，整 \(j\) 和为 \(J\widehat f(J(h-\theta-\alpha\bar x/v))\)，\(\alpha\bar x\) 在非零 \(v\) 类一一，故总绝对 \(\ll J+v\)。减 \(v|j\) 时 \(S_v(0,m')=c_v(m')\) 最多 \(v\)，原非零 \(j\) 倍数仅 \(O(J/v)\)，故 \(\ll J\)。减 \(p|j,\ v\nmid j\) 可由同一全 \(x(v)\) 的整 \(j/p\) 论证给 \(J/p+v\)（\(p\perp v\)，空短窗略），或由素 Weil 给 \(O((J/p)\sqrt v)\)。\(pv|j\) 空。此法包括 \(v|m\)，不把所选单纯的 \(m=0\) 核误估为两真随机波。实频 \(\theta\) 含原整个 \(v_0z\)，不需双份实税。

对于 \(m\ne0\)，定 \(n,k,t,\ell,s,s'\)，余圈只取 \(D_o n_+\) 个真实项而不需对合数 \(n\) 用素 Weil。两端 (6) 后整有限值至多 \(D_o n_+(J+v)(J+v')\)。实际 \(\widehat\Phi\) 的 \(n,U\) 尺度在 (5) 中 \(B\) 随 \(s,s'\) 而变，但同一 \(s,s'\) 上与 \(j,j'\) 无关，故上述操作合法。任意正 \(T\) 均有 \(\sum_{m\ne0}(1+|m|/T)^{-C}\ll_C T\)（\(T<1\) 用首个真非零整数），取 \(T=T_X\ell B n_+/V\) 后只剩 \(T_X\)，没有 \(1+V/(\ell B n_+)\) 的虚尾。\(q=t\) 时 \(D_o=1\)，合 \(O(S^3)\) 个四异 \(t,s,s'\)、所有 \(|n|\asymp Y\) 的 \(n_++1\) 总和 \(\lesssim Y^2\)、\(O(G)\) 个真 \(k\)，得到归一
\[
         (G/F)\,G (J+S/E)^2 N^2 X^2 T_X{\cal M}_X/V^2.                 \tag{7a}
\]
全盒 \(H_{\rm clk}\ge S/E,\ \max[f+2h_{\rm clk}+2\nu]=.938414\)。\(X^2T_X{\cal M}_X\ll\max(1,X)^{3/2}\)，所以 (1) 整非零频至多 \((G/F)A^{-.003586+o(1)}\)。不将未展开的 \(m=0\) 也按此密度去掉。

\(q,D_o\) 各一个外素时可用不同的 (5) 估计，免在 (7a) 附加粗 \(D_o\)。设 \(H_* =G\max(1,X)^{1/2} A^{.00040}\)。当 \(\ell\le H_*\) 且
\[
              V^2\ge N^2 B\, G\,\max(1,X)^{3/2} A^{.00085},              \tag{7b}
\]
\(V/(\ell B n_+T_X)\gg A^{.00045}\)，由 (5) 所有非零波任意幂小，无须统计 \(\ell\) 的频宽。用 \(B\ll S^{3/2}\) 和 \(\max(\nu+\tfrac34\sigma+\tfrac12 f)=.5492355\)，(2) 完全蕴含 (7b)。真 \(X\lesssim A^{.642+o(1)}\) 由非空径支（若 \(X>10\)，二次式全程 \(\gg X\)），所以 \(Y\lesssim A^{.550596-.5497+.642/4+o(1)}=A^{.161396+o(1)}<E\)。

大 \(\ell>H_*\) **回到 (5) 之前**整 \(u\) 物理相，不能在已选非零波后硬乘 \(1/\ell\)。记 \(g_0=(n_+,d')\)，\(M=D_o n_+/g_0>1,\ d_0=\epsilon d'/g_0\) 与 \(M\) 互素。每真 \(u\) 一臂的物理相为 \(e_{Mv}(d_0 j\,\overline{q p u}) e({\cal R}j/(pv))\)；另一端同理。可还 (6) 之前的更强整臂界 \(\lesssim S\)：在全 \(j\) 的 Poisson 中 \(p y=x+Mi\ne0,\ x\equiv d_0/(qu)\pmod M\) 单位；中心 \(-{\cal R}M\)、长度 \(O(MS/J)\)。每个真实 \(i\) 令 \(p|(x+Mi),\ v|qu(x+Mi)-d_0\ne0\)，后者因 \(q>1,q\perp d'\)。若 \(p|j\) 则 \(j=p b\)，同一 \(M\) 进程的 \(y\) 给 \(v|qu y-d_0\ne0\)，合消去的 \(p\) 人口抵 \(1/p\)；若 \(v|j\)，只余 \(p y=x+Mi\ne0\) 以读 \(p\)，补 \(v\) 抵 \(1/v\)。非空进程宽如 centralinnerunitrow §3，\(\beta_{pv}\) 可任有界，也无 \((u,d)\) 的偷渡。非零 \(U=\ell u\asymp V\) 的真实人大 \(\ll V/\ell\)（\(\ell\gg V\) 空），每项逐真 \(U,n\) 积仅 \({\cal M}_X\)，所以整大 \(\ell\) 原贡献 \(\lesssim (G/F)G X{\cal M}_X/H_*\ll(G/F)A^{-.00040+o(1)}\)。不再给这部分单扣一个人造的 \(u\) 均值。

## 4. 剩下的真正 \(m=0\) 用两原素 Ramanujan，而非无符号平方根

在 (a) 所有 \(\ell\)，以及 (b) 的小 \(\ell\) 中，(5) 的整零频为 \(\hat\Phi(0)(V/\ell)c_{Bn_+}(d'D)/(Bn_+)\)。因 \(v,v'\nmid d'D\)，两真独占内素各给 \(-1/v,-1/v'\)（除以模数归一，不除以 \(\varphi\)）；\(n_+<E\) 后无高内幂遗漏。余 \(D_o n_+\) 圈先在每一对色分离的实际源上用 \(\bar w/(ss')\) 的单位置换，或直接用 \(c_{D_o n_+}(d'D)\) 的单位不变性。约掉 \(g_0=(n_+,d')\)，只留下 \(M=D_o n_+/g_0\) 上的单位 \(x\)；\(q=t\) 时由 \((\ell,n)=1\) 与 (3) 后 \(n\nmid d\) 得 \(M>1\)，\(q,D_o\) 分支由 \(D_o>1\) 亦然。在 \(D_o n_+\) 单位中是 \(ss'\) 而非 \(tss'\) 一律可逆：若 \(D_o>1\) 则不可乘 \(t^{-1}\)；这时只用 \((ss')^{-1}\) 的置换即可。故两臂真分离为 \(e_M(xj/s)e({\cal R}j/s)\) 与对端共轭；每个余圈点的乘数模长 \(\le1\)，归一合它们仅一次。每真小素 \(1/v\) 可吸 \(E/v\) 入本边表；真实 \(\sum_{s,j}\lesssim S\) 由 \(sy=x+Mi\ne0\) 及两原 \(j\) 孔的短钟整读（centralinnerunitrow §3）给出，两臂共 \(S^2/E^2\)。实际 \(\hat\Phi(0)\) 只依 \(k,t,n,X,v_0,z\)（以相同 \(U\) 倍档定义 \(\Phi\)），不依内素或 \(m\)；\(V/\ell\) 为已提公因子。故该零频在原归一最多 \((G/F)G X{\cal M}_X/E^2 \le (G/F)A^{-.17602091+o(1)}\)。此处 \(M=1\) 本可是真正大 DC，必须先靠 §1 的整回折才能在 \(q=t\) 一支删除；没有把它写成一枚空本原字符。若 q、B 的方向或 \(\gamma=(U,d)\) 改变，应重作此步。普通全部最大除数、一般中小 \(U\)、全固定 \(A\) 的低未扭中央量仍不由上述两窗口推出。
