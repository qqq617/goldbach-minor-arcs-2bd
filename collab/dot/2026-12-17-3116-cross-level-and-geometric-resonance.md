# 31.16 的跨水平有号核、三素几何四矩与第一盒双满秩余项

上游仍固定为 [#588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)。[23:04 核对稿](2026-12-17-3116-primitive-output-and-signed-spikes.md) 载此前的原频窗和第一盒比较。

- **二素。** 旧单水平放宽范数不能只靠抽象范数控制；这不是原双钟的反例。对原线性短输出，真 \(g\) 表的十四矩可直接控制少量高相干实际输出。另从完整原线性和先合真 \(u\)，再作不同真素 \(u,u+a\) 的跨水平平方；其归一预算是 \(N\mathscr D\)。共享 \(r\) 上一个真差窗和一般 \(h\) 上满足真实稀疏图条件的移动角色可分别控制。共享角色的实际移动矩阵用 TT* 节省约 .0305 次幂（不切两移动端角色），但稠密共享角色仍差约 .143。再对原跨水平项互反，整个共享 Kl 核连有限线性相位也与 \(u,u+a,a\) 无关。先把内素整除真实 h 的原有号并集和补口分别付掉后，余下可真正分拆模 \(q\) 与 \(h\)，两移动端仍用同一个 \(a/u\) 及其 Möbius 变换；密集有号和未证。没有把稀输出从新的高斯平方中任意扣除。另回到独立的原物理线性比较，用真几何四矩控制高响应及低响应两群，留下包含普通平方根尺度的中间响应。
- **三素。** 原 \(d=u-g\ell\) 的有理几何给完整乘法四矩 \(\ll\varphi(J)N^2\)。可整体控制 \(|Q_J|\ge A^{.226}\) 的高响应角色（安全幅度 .0011），不用逐个局部角色切段；旧远差版本只在先支付原空间尖峰的等价中心化全长表达中使用，不与任意实 \(n\) 窗交换。共享角色的连续轴另给存在性与指定有理方向两种不同量词。另从完整原平方重新取宽 Fejér 平移，对真同钟加性大筛，留下 .1260 到 .1490 的中间响应指数带；不沿用旧实差和六斜率掩码。
- **第一盒。** 两次真短格位移及真实例外质量给全斜率的原 \(j\) 符号节省 .005，但所得整个上界仍高于目标指数 .544649；不能当作主项付款。另在完整原平方中分离真短向量共线的整子表并逐项恢复混合反馈，再用真实同线参数的有号自相关控制两侧小高度的正范数，回原平方后余件可收缩到两侧各自满秩且本原 \(W\) 方向高度大于 \(A^{.1035}\)。这一剩余仍需直接控制其有号 \(W\) 和。另在完整原正比较支付所有方向的空间均值；经重新支付共享和近图后，留下含虚拟输出位置的新非恒频有号目标，不能与原大高度掩码任意相交。

以下仅为各自母比较中的独立结果。冻结引理未证，不作整体 Lean 形式化的声称。

## 二素：为何不能只用旧单水平范数

### 普通 Jacobi 核的范数障碍：一个真正的短输出测试，但不冒充内谱

只检验把真实 \(d_c^\circ\) 放宽为「每模均值为零、两素皆单位、\(\sum_{c,\omega}|d|^2\lesssim C\Sigma\)、物理点态 \(\ll S^2\)」的策略。以下测试**没有**原两真钟 \(j_1/s_1-j_2/s_2\) 的共同有理标签，亦不能替它捏造原实差、四内素颜色；绝不是原数学目标反例。结论比说某个上界未过强：在保相同真外素、同一 b 高斯与相同有限差排除的这项放宽中，实际**有号**普通核确能超过预算。

\(c=ur\)，取原尺度的正长 dyadic 真素窗，排 \(p\mid A\)；因测试只需存在这样的真外族，不对任意被稀疏化的颜色表主张下界。全窗或固定正比例分色有 \(\gtrsim C A^{-o(1)}\) 个真外对（常规 dyadic 素数定理，两个尺度不同）。\(b_*=1,\ F_c(\omega)=S(-1,A\omega;c)\)。定义放宽谱
\[
 v_c(\omega)=\frac{\sqrt\Sigma}{c}
       {\bf1}_{(\omega,c)=1}\left(\overline{F_c(\omega)}-
                                     1/\varphi(c)\right).            \tag{1}
\]
使用的导子是两不同的真素，并非取虚拟易解算子。直接 \(\sum_{\omega(c)^*}F_c(\omega)=c_c(A)c_c(-1)=\mu(c)^2=1\)。素 p 的单位输入有 \(\sum_{x(p)^*}|S(1,x;p)|^2=p(p-1)-1\)，由完整加性 Parseval 和 \(S(1,0;p)=-1\)。CRT 的单位伸缩不影响该和，从而
\[
 \sum_\omega v_c(\omega)=0,\quad
 \sum_\omega|v_c(\omega)|^2
 =\frac{\Sigma}{c^2}
       \left(\prod_{p\mid c}\{p(p-1)-1\}-1/\varphi(c)\right)
                      \asymp\Sigma .                                 \tag{2}
\]
并有 \(\sup_\omega|v_c(\omega)|\ll\sqrt{\Sigma/c}\)。甚至 \(\sup_x|\sum_\omega v_c(\omega)e_c(\omega x)|\ll\sqrt\Sigma=SH\)，严格低于真实两钟已用的 \(S^2\)：开 \(\overline{F_c}\) 后是 \(\sum_{t(c)^*}e_c(t)c_c(x-A/t)\)，各 p 的局部**精确**为 \(1+p\,{\bf1}_{x\ne0(p)}e_p(\overline{c/p}\,A\bar x)\)（指示为零时无需取逆），因为 \(\sum_{t(p)^*}e_p(\overline{c/p}\,t)=-1\)。所有这些当地式取乘积后减 \(c_c(x)/\varphi(c)\)，再乘 \(\sqrt\Sigma/c\)。故本表不是依靠异常的非单位输入或物理整零。

在同一个真实 Gaussian 的 \(b=1\)，输出振幅
\[
 \sum_\omega v_c(\omega)S(-1,A\omega;c)
       =\frac{\sqrt\Sigma}{c}
        \left(\prod_{p\mid c}\{p(p-1)-1\}-1/\varphi(c)\right)
                          \asymp c\sqrt\Sigma .
\]
两边同取 (1) 形成完整正表达，\(w_1\asymp1\)。于是
\[
 \mathcal M(v)\gtrsim C^3\Sigma\,A^{-o(1)},\qquad
             \mathcal M(v)/\mathscr D\gtrsim H^2/S\ A^{-o(1)} .      \tag{3}
\]
在原 PQ 最坏真实端点 \(2h-\sigma=.006734>0\)，(3) 比预算确实高固定幂。它也有精确 Mellin 解释：对两地非主 \(\chi\)，fourmellin (2) 的系数在无额外扭时为
\[
 a_{c,v}(\chi)=\frac{\sqrt\Sigma}{c\varphi(c)}|\tau_c(\chi)|^4>0.
\]
这里因 \(\sum_{\omega^*}F_c(\omega)\chi(\omega)=\bar\chi(-A)\tau_c(\chi)^2\)，非主角均值相减项严格零。故当 \(b=1\) 基底值 \(\bar\chi(1)=1\) 时确实同相，不是把真有号和误作逐项绝对。

为定位障碍在普通未付有号核而非已付副项，逐项检查先前哪些估计**根本不需要**额外的两钟信息。在 (2) 的单位支撑上，m 或 r-CRT 标签的零整组恒无。对任一额外每 c 的加法扭，局部非零组能量用 fouraxis / fourrproj §2 的整 \(b_0\) Parseval、相应局部位置正交，仅需 \(O(B)\) 乘整物理能量 \(\sum_{c,x}|\sum_\omega v_c(\omega)e_c(\omega x)|^2\lesssim C^2\Sigma\)。故可先删 \(|m-m'|_u\le A^{.219}\)，再在其补内删指定 r-CRT 带 \(W=A^{.202}\)，总误差分别 \(\lesssim (1+U)B C^2\Sigma,\ (1+W)B C^2\Sigma\)，均低于 \(\mathscr D\) 固定幂。后者对 m 门先真实共模，两侧仍全单位，不出现测试原来没有的局部零标签。每个已选整圈/仿射带在单位测试上由 fourcenter/fouraffine 的行列 Schur 直接付清，包括与此前任何形式的远部相交；有限次相减即可，不叠无限多中心。全 h 的 Gaussian 不换权；若另把整 \(h=0\) 移走，任意这些 Fourier 扭的两表整 Parseval 亦付 \(O(B C^2\Sigma)\)。

随后对这些远补的实际有限 Fourier 作 **同一** fourmellin 展开：两侧各自对任意加法扭都有 (2) 的能量。非单位 b、低导子 \(\chi,\chi'\)、比值相等/仅一地主的 Gaussian 修补、本原奇比值及 \(|G_c|\ge A^{.175}\) 的六矩图，均只用 (2)、单位支撑和真实 h 数，故前稿的全部绝对误差仍成立；不把 \(b=1\) 的单点下界直接偷移给任何带符号远子图。由**完整** (3) 减这些真正小的误差，余下合原外模态的普通本原、偶、小 \(G_c\) Jacobi 核的实部仍 \(\gtrsim C^3\Sigma A^{-o(1)}\) 在此放宽测试族成立。无须声称每 c/每个掩膜模式分别大。说明想超越 \(\mathscr D\)，必须利用真实内表跨 c 的 \(\kappa/q\) 标签或其等价结构，单靠已用中心能量、物理点态、独立素上的单位 Gauss/Weil 与局部差图不能保证成功。

---

## 二素：按真实线性输出合移动素，再作跨水平比较

### 原线性短输出不要求每个模独自反模板：真 g 十四矩、先合实有的两移动 u

回到 physical_inverselevel (2) 及 physical_shortb_fourwindow 从完整非负行开始保真素 \(u\sim N,r\sim S\) 的版本。此页是**原有号线性短输出的一条新充分路线**；不说 fourbarrier 的放宽 Gaussian 结论为假，也不在已开的 Jacobi 窗上硬移掩膜。两端真帽、\(q=s_1s_2,\ (\kappa,q)=1,\ 0<|\kappa|\lesssim SH\)、原实顶和有序色权都保留；\(G(g)\) 是原 g 帽，\(P F=N,\ B=C/P=FS,\ C=NS,\ X_0=N^2S,\ \Sigma=S^2H^2\)。\(\mathcal R=X_0S^2=N^2S^3,\ \mathscr D=N^3S^6\)，故本线目标幅度 \(\mathcal R\)，与旧逐 c Gaussian 预算 \(\mathscr D\) 不同。写
\[
 L_{u,r}(b)=\sum_{\alpha:(q,ur)=1}\gamma_\alpha
                     S(-b,A\kappa\bar q;ur),\qquad
 G_r(b)=\sum_{1\le g\lesssim F}G(g)e_r(b\bar g).
\]
\(\mathcal T=P\sum_{r,b}G_r(b)\sum_u W_1(u/N)\widehat W_2(bP/(ur))L_{u,r}(b)/(ur)\)。真 \(A,u,r\) 两地单位，\(s_i>u\) 且与 r 不同色。软伸缩/Schwartz 尾以下统一先在 \(|b|\lesssim B A^\tau\ll ur\) 截至任意阶。对同一真正整表，单位加性 Parseval、physical_ksieve (4) 给
\[
 \sum_{u,r,\,|b|\lesssim B A^\tau}|L_{u,r}(b)|^2
 \ \le\sum_{u,r}c\sum_{t(c)^*}|T(c,A\bar t)|^2
 \ \lesssim C(C^2+S^3H)\Sigma\lesssim C^3\Sigma .                  \tag{1}
\]
不要求 raw 表在全谱有中心能量；(1) 的物理点因真 \(A\) 单位皆非零。加权一切帽或分色可先用真整表的同样证明。

#### 一：按真正的 g 骨架排除任意最相干输出，不是假称原方差小

对正整数 g 帽、各 dyadic 的有界原权，实际有
\[
 \sum_{r\sim S\ {\rm true}}\sum_{|b|\lesssim B A^\tau}|G_r(b)|^{14}
                   \lesssim B(S F^7+F^{14})\lesssim B S F^7 .       \tag{2}
\]
每个 r 用 \(\ll B A^\tau/r\) 个模 r 的整周期非负上包。十四矩完全正交后可用非负个数，条件为七个 \(1/g\) 减七个 \(1/g'\) 在模 r 等于零。若在有理数中已等，令 \(\mathcal L\) 为十四个正分母的最小公倍数。每个素在分母中的最大赋值至少有两个分母到达，否则全式乘 \(\mathcal L\) 再模该素给一项单位，矛盾。于是 \(\mathcal L^2\mid\prod_i g_i g_i'\)，且 \(\mathcal L\lesssim F^7\)。定 \(\mathcal L\) 只有 \(\tau(\mathcal L)^{14}\) 个有序组，故有理等号数 \(\lesssim F^7\)。若不等，真素 \(r>g\) 只可整除非零整数分子；其大小为 \(A^{O(1)}\)，这仅除数多个 r，全部组至多 \(O(F^{14})\)。这两种在原十四矩**完成 b 后**分开，不要求每个 r 自有相同高矩。原十六角 \(7f-\sigma\le-.000588\)（\(f=\nu-j_0-\eta,\ \sigma=\pi-j_0\)），故 (2) 最后一项可吸收，软伸缩预留小于这个固定间隙。\(b=0\) 已含。

设 \(\mathcal E\) 为任意实际三元组 \((u,r,b)\) 集，从真 \(L\) 或 \(G\) 的相干度逐行挑亦可，\(\#\mathcal E\lesssim C B A^{-\rho}\)。取平方后所说的是**原 \(\mathcal T\) 对这份有号子和**，用 (1)、(2) 和 Hölder：
\[
 {|\mathcal T_{\mathcal E}|^2\over\mathcal R^2}
 \lesssim {(P/C)^2 C^3\Sigma\over\mathcal R^2}
         (\#\mathcal E)^{6/7}(C B F^7)^{1/7}
 \lesssim \frac{H^2}{S} A^{-6\rho/7}.                             \tag{3}
\]
因 \(2h-\sigma\le.006734\)，\(\rho=.0085\) 给平方指数 \(<-.00055\)。例如每真 c 最对齐的 \(B A^{-.0085}\) 个实际输出，包括单 \(b=1\) 模板，或只依 \((r,b)\) 的同量少组，都可在原有号 \(\mathcal T\) 直接排除。不是在 fourbarrier 存在反例的旧正范数里任意扣掉这些 b，更不暗示剩余较稠密输出自动省幂。同理 \(G_r(b)>\sqrt F A^\delta\) 的实际集合（此处指绝对值）用 (2) 在平方权上给比例 \(A^{-12\delta}\)，\(\delta=.0006\) 已够。两个门联合可对原有号项以严格一高、另一剔除前门的同一绝对估计。未用任意删孔后的 Fourier 光滑性。

#### 二：把真实 c 唯一共用的 \(G_r(b)\) 留在外面，允许不同真水平的有号相消

这是另一完整充分比较；若任意执行 (3) 的数据依赖删孔，本节的精确高斯逆变换不自动保留。为避免假孔，本节一律从未删数据依赖门的**完整原 \(\mathcal T\)** 起步。先在固定 \(r,b\) 合真正 \(u\)。原平滑 \(N/u,\ W_1(u/N),\widehat W_2(bP/(ur))\) 在 \(u/N\) 的固定紧区间作实 Fourier（外 \(S/r\) 有界），即各 u 取共同 \(\exp(2\pi i z u/N)\) 和一个更大固定紧支帽，其他系数只依 \(r,b,z\)。在所有 \(u/N,r/S\) dyadic 内，任意阶分部积分给 \(\ll_M(1+|z|)^{-M}\) 包络，对 \(b/B\) 一致，因为 \(\widehat W_2\) 是真正 Schwartz 且 \((b/B)^k\widehat W_2^{(k)}\) 有界。先按可积 z 在平方根范数合回。固定 z 记 \(w_u\) 为含素门的有界真 u 权，区间外补零。此处不需把真素数扩大到全整数。\(G_r(b)\) 与 u 无关，(2) 推出 \(\sum_{r,b}|G_r(b)|^2\lesssim S B F\)。在有效 b 窗以 \(w_b=\exp(-\pi b^2/\tilde B^2)\), \(\tilde B=B A^{2\tau}\) 支配**整个**非负因子；故
\[
 |\mathcal T|^2\lesssim (P/C)^2 S B F\
     \sum_{r,b\in\mathbb Z}w_b\left|\sum_{u}w_u L_{u,r}(b)\right|^2
 \asymp_{\log} \sum_{r,b}w_b\left|\sum_u w_u L_{u,r}(b)\right|^2.    \tag{4}
\]
严格说右边对固定 z 取统一上界后合其可积包络。其预算为原 \(\mathcal R^2=N\mathscr D\)，**并非**逐 c 比较的 \(\mathscr D\)。对 \(w_u L_{u,r}\) 作零延拓的整数 Fejér 平移，\(D=\lceil A^{.010}\rceil\)，每个 \(r,b\) 用
\[
 |\sum_u f(u)|^2\le{O(N+D)\over D}
 \sum_{|a|<D}(1-|a|/D)\sum_u f(u)\overline{f(u+a)}.                \tag{5}
\]
这是先对连续 D 个平移平均再 Cauchy 的正恒等上界。保真正两素 \(u'=u+a\) 与共同 r，不假设素对分布；a 正负可共轭合回。同真水平 \(a=0\) 使用 (1)（Gaussian 每模类合权 O(1)），对 \(\mathcal R^2\) 相对 \(\lesssim H^2/(S D)\le A^{-.003266+o(1)}\)。剩余是真不同水平有号项，不能在 (5) 的正范数转开后称每个符号皆正。

#### 三：非零实移 a 的真实局部相位，以及共享 r 的近差

固定 \(a\ne0\)，\(J=r u u'\)。每端的整数单位物理点 \(t\bmod ur,\ t'\bmod u'r\)。按
\[
 h=u t'-u't\bmod J,\qquad
 K_J(h)=\sum_b w_b e_J(bh)=\tilde B\sum_{k\in\mathbb Z}
                       e^{-\pi\tilde B^2(k+h/J)^2}\ \ge0             \tag{6}
\]
合两端全部真 b。有效 \(|h|\lesssim J/B\asymp NP\)（软伸缩），并且 **\((h,uu')=1\) 自动，恰零根本不存在**。在 u、u′ 处两真实输入 \(A/\!t,A/\!t'\) 各自恰等于同一有理数 \(-aA/h\) 的局部值。在 r 处令 \(v=u't,\ u t'=v+h\)，\(v,v+h\ne0(r)\)。对同一真谱标签 \(\alpha,\beta\) 逐式为
\[
 K_J(h)\,e_u(-aA\kappa\overline{qrh})
 e_{u'}(+aA\kappa'\overline{q'rh})
 \sum_{v,\ v+h\ne0(r)\atop v\ne0(r)}
 e_r\!\left({u' A\kappa\over u q v}-
             {u A\kappa'\over u' q'(v+h)}\right).                   \tag{7}
\]
分母皆在该地方取逆；\(h\) 可为 r 的倍数。第一、二式可合成 \(e_{uu'}(aA(u\kappa' q-u'\kappa q')\overline{r q q' h})\)，但不能消去 a 或任意扔掉 h 的公共有号合。原 \(\gamma,\overline{\gamma'}\) 在 (7) 外为共同两钟实标签，与 u、u′ 无关。

在 (6) 共同**物理空间**中对任意每 \((u,u',r)\) 已定的中心 \(z_*\bmod r\) 考虑 \(|h-z_*|_r\le U\)。此门仅依真实 h，不依谱标签。固定 t 后，定一个 \(h\bmod r\) 即定 \(t'\bmod r\)，故 \((6)\) 的 h 位落一路模 \(ur\) 的进程，最多 u′ 项；合周期高斯
\[
 \sum_{t'(u'r)^*:h=h_0(r)} K_J(h)
       \lesssim \tilde B+J/(ur)=\tilde B+u'\lesssim B A^{O(\tau)} .
\]
列向同理用 \(u'r\) 与 u。合 \(O(1+U)\) 个 r 类、行列 Schur，再对 \((u,u',r,a)\) Cauchy（每 u 至多 \(2D\) 个真邻居），(1) 中真实物理单位点能量 \(\sum_{c,t^*}|T(c,A/t)|^2\lesssim C^2\Sigma\)。回到含 \(N/D\) 的 (5)，这个**跨不同水平**有号项相对
\[
  \ll {N (1+U)B C^2\Sigma\over \mathcal R^2}
        ={(1+U)H^2\over PS}\lesssim A^{-.0020+o(1)}
       \quad (U=A^{.2190}).                                        \tag{8}
\]
这包括全实差、所有真 \(\kappa,\kappa'\)、任意模各一个中心及真实 \(r\mid h\)（中心选 0 时）。可同时对同一个新 (5) 保不同给定有限个窄中心的补，重叠只减正行数。没有把旧同 c 的四个付窗直接挪到跨 c 正比较。尚开的主要目标是在同一 (5)–(7) 中 \(0<|a|<D\)、\((h,uu')=1\)、\(h\) 远于选定 r 窗、真实两份 \(\kappa/q\) 的动水平有号核。也不是整个 31.16 的闭合。

---

## 二素：真移动端均值与整个有号 h 的 Gauss 筛

### 两个真实不同 u 的普通动谱：精确去单位均值、合整 h 才得到共享 r 的 Gauss 筛

与 physical_truelevel_pair (4)–(7) 完全同一原线性变层比较。\(u,u'=u+a\sim N\) 是两不同真素，\(0<|a|<D=A^{.010}\)，\(r\sim S\) 是共同另真素，\(U_*=uu',\ J=rU_*,\ B=FS=C/P,\ \mathcal R^2=N^4S^6=N\mathscr D\)。先不删任何原 \(\kappa\) 或实差；若已有两个原带的各自实扭，以下分别用其原表。共同 h 和 \(v,v+h(r)\) 用上一稿 (6),(7)，是否另留每外模一个 r 差短窗的补将在 §3 说明。不得将旧的逐 c Jacobi 差窗擅自移入本正比较。

#### 1. 两个移动端的单位物理均值，在任何 h 门内都有真实小能量

\(T_c(x_u,x_r)=\sum_{\alpha}\gamma_\alpha e_u(\kappa x_u\overline{qr})e_r(\kappa x_r\overline{qu})\) 是确切 CRT 的两钟表。对一个真实水平 \(c=ur\)，定义
\[
 M_{u,r}(x_r)={1\over u-1}\sum_{x_u(u)^*}T_c(x_u,x_r)
 ={u\over u-1}\sum_{u\mid\kappa}\gamma_\alpha
                 e_r\!\left((\kappa/u)x_r\bar q\right)
   -{1\over u-1}\sum_\alpha\gamma_\alpha e_r(\kappa x_r\overline{qu}).
                                                                    \tag{1}
\]
(1) 是在移动**物理单位**上的平均，不是删掉 \(b=0\)，也不是对已调相的 raw 谱凭空减均值。真 \((q,ur)=1,\ (A,ur)=1\) 不动。首表 \(k_\alpha=\kappa/u\) 为真整数、\((k_\alpha,q)=1,\ |k_\alpha|\lesssim SH/N\)。定 u 后每份有序 \((q,k_\alpha)\) 仍至多原常数重，且每个非零 \(\kappa\) 只有除数多个真 u 可整除，故 \(\sum_u\Sigma_u\lesssim\Sigma\)。physical_ksieve (4) 应用于每 u 的实际稀表和 r 单位样本。次项 \(x_r/\!u\) 遍历同一完整 r 单位集，仍是 **原真**顶表的小导子，physical_shortb_fouraxis (3) 的单钟 \(m=1\) 及另一单钟物理点界给 \((S^2+SH)V\Sigma,\ V=S/H\)。在所有 \(x_u\) 上延作常数后的总能量为
\[
 \begin{split}
 E_{\rm av}
 &=\sum_{u,r}\sum_{x_u(u)^*,x_r(r)^*}|M_{u,r}(x_r)|^2\\
 &\lesssim \{ N S^2+S^3H+(S^2+SH)V\}\Sigma .
 \end{split}                                                        \tag{2}
\]
特别这里是**实际 u 除数**的和，没有在每个 u 另付一次满表 \(S^3H/N\)。\(H<S\)，相对正常 \(E=C^2\Sigma\) 为 \(O(1/N+SH/N^2+V/N^2)\)。

定 \(u,u',r\)，(6) 的 \(K_J\) 对定 t 的所有 t′ 行和 \(\lesssim \widetilde B+J/u\ll C\)：h 在一路模 u 的进程内，t′ 在其全部模 \(u'r\) 单位的子集。列向同样。故**任何储存当时实际的** \((u,u',r,h,t,t')\) 门、只要不夹在内标签求和里且绝对值≤1，都可用此非负行列 Schur。对所有 a 后每端 \(O(D)\) 个邻居，根本不需要固定另一端同相。用上一稿 (5) 的 \(N/D\)，整个正比较中单均值角×全角相对
\[
 {N C\sqrt{E_{\rm av} E}\over\mathcal R^2}
 \lesssim {H^2\over S}
       \sqrt{\,1/N+SH/N^2+V/N^2\,}\le A^{-.016724+o(1)} .          \tag{3}
\]
（十六角分别求，未将各个不共角的项相减。）双均值更低，故在新变层剩余中，两端都可准确改为 \(T^0_c=T_c-M_{u,r}\) 仅付 (3)。这是实际零均值的表，在固定 \(x_r\) 上 \(\sum_{x_u^*}T^0_c=0\)。零化后 \(u\mid\kappa\) 的真实单列本身等于其均值，**准确消失**；\(u\nmid\kappa\) 的剩余每列是 \(e_u(\kappa x_u\overline{qr})+1/(u-1)\)，不可遗漏这个小补项。其它端和 u′ 同理。r 上的函数、两极点和实际 h 权均未被中心化。

#### 2. 两个动角的乘法角色必然在其乘积水平上本原

在固定 \(x_r\) 按真实单位 \(x_u\) 定
\[
 A_c(\chi;x_r)={1\over u-1}\sum_{x_u(u)^*}T^0_c(x_u,x_r)
                   \overline{\chi(x_u)},\quad
 T^0_c(x_u,x_r)=\sum_{\chi\ne1(u)} A_c(\chi;x_r)\chi(x_u).
\]
故 \(\sum_{\chi\ne1}|A_c(\chi;x_r)|^2=(u-1)^{-1}\sum_{x_u^*}|T^0_c(x_u,x_r)|^2\)。另一端有 \(\chi'\ne1(u')\)。因 \(x_u,x_{u'}\) 在 (7) 均是 \(-aA/h\)，两端配对的 h 因子除掉常数 \(\chi_u(-aA)\overline{\chi'_{u'}(-aA)}\) 后是 \(\eta(h)=\bar\chi_u(h)\chi'_{u'}(h)\)。这是**自动模 \(U_*=uu'\) 本原**而不是两个同模角色之比可以为主。非单位 h 已自然补零，若 \(p\mid aA,\ p=u,u'\) 不可取此步，但这里 \(|a|<u,u'\) 且 \(A\) 真单位，故无此例外。

令 \(f_\chi(v)=A_c(\chi;A u'/v)\)，\(g_{\chi'}(v')=A_{c'}(\chi';A u/v')\) 在各自 \(v,v'\in\mathbb F_r^*\) 上定义，零点补零。共享位置确切就是
\(\sum_{v(r)} f_\chi(v)\overline{g_{\chi'}(v+h)}\)，故按 r 加性 Fourier 用真正的一对共同位置，而非将每端先绝对。对任一 \(k(r)\)，以 \(\tau_{U_*}(\eta)=\sum_{z(U_*)}\eta(z)e_{U_*}(z)\) 记实际 Gauss 数，有精确式
\[
 \sum_{h(J)}K_J(h)\eta(h)e_r(kh)
   = r\,\tau_{U_*}(\eta)
       \sum_{\substack{b\in\mathbb Z\\ r\mid b+kU_*}}
          w_b\,\bar\eta\big((b+kU_*)/r\big).                        \tag{4}
\]
固定 b 后先合 h 的 r 纤维强制 \(r\mid b+kU_*\)；然后余 h 跑模 \(U_*\) 一次，因本原连右边的非单位也准确为零。\(|\tau_{U_*}|=\sqrt{uu'}\asymp N\)，每 r 类的高斯和 \(\ll1+\tilde B/r\)，故 (4) 对所有 k 一致 \(\lesssim BN\)，比 \(\sum_hK_J(h)\asymp J\) 的逐 h 绝对界确省 \(P\)。这是对实际整 h 保符号后才有，不是单侧贴一个 Gauss 大小就算全相关。本步既含 h 在共享 r 处可非单位，也含 b 的两个移动单位筛；未把长 \(\eta\) 当一个固定较小素上的角色。

由 (4)、共享 v 相关的加性 Plancherel 和 Cauchy，固定两个角色的绝对费用
\(\lesssim B N\,\|f_\chi\|_{2,r}\|g_{\chi'}\|_{2,r}\)。考虑任意每个 \((u,u',r)\) 固定的两非主**角色关联图** \(\mathcal E\)，行列度 \(\le M\)，系数可另有有界相位但不能依 h 或 v。对图作真正双向 Schur，然后对所有 \(u,u',r\) 的原邻接 Cauchy；每个 \(v\mapsto A u'/v\) 为置换，先前 \(A_c\) 的 \(1/(u-1)\) 归一不能遗漏。得整个 (5) 中这个有号子块相对
\[
 \frac{(N/D)\,D\, BN\, M\, E/N}{\mathcal R^2}
       \lesssim \frac{M H^2}{P S}.                                 \tag{5}
\]
故 \(M=A^{.2190}\) 过线，最坏 \(2h-\sigma-\log_A P+.2190=-.002022\)。这可处理两端各自长而以任意每真三素指定的归一角色差相近，如
\(\|j/(u-1)-j'/(u'-1)-\theta_{u,u',r}\|\le A^{.2190}/N\)；给每素固定任何生成元，不更改真系数。也可处理任意满足上述行列界的散图，而非必须同段。不能免费合所有 \(N\) 个角色邻居，亦不能从任意整个物理表的同号下界把它移入。

#### 3. 与旧 r 差门共存，并留下真实矩阵

若前稿 (8) 已扣 \(|h-z_*|_r\le A^{.219}\)，在 (4) 左端应保其真补集。此一个 r 间隔的指示/补有归一加性 Fourier \(\ell^1\ll\log(2r)\)，从而只需将 k 换为 \(k+k_0\) 再用一致 (4)；也可先付整个 (5) 并另付与该物理窗之交后相减。各取有限个预先选定的 r 窗仍可。因为 (3) 对这个同门已付，所余是在同一变层比较中真实 h 远、两个动角均非主且其实际角色对在选定疏图外、r 的两极点仍耦合的主核。实际 \(\gamma_\alpha\) 横跨 \(u,u',r\) 共用；不把每水平的 \(A_c\) 当任意向量断言全密矩阵也小，不报告全短输出或冻结目标已闭。

---

## 二素：共享有限核与两侧移动素的准确分离

### 跨两真移动水平后，共享 r 的完整 Kl 与其全部有限相位都可脱离 u，不只是模长

使用 truelevel_pair (4)–(8) 的**同一**半正定变层比较，\(0<|a|<D=A^{.010},\ u'=u+a\) 两真素，\(J=ruu'\)，\(C=NS,\ B=FS=C/P,\ \mathcal R^2=N^4S^6\)。本页是从原完整双表（并非从已投 Mellin 的个别模式）重新写出一个普通大 h 的真正等价充分余项。先依前稿 (8) 付 \(r\mid h\)，或整个 \(|h|_r\le A^{.2190}\)；下述等式在 \(r\nmid h,\ (h,uu')=1\) 才取所得逆。另取共同实位置短下端 \(|h|\le NP A^{-.010}\)。固定 t 时 (6) 沿 \(h\equiv -u't\bmod u\) 取一类，给该实窗的非负行和 \(\lesssim B(1+NP A^{-.010}/u)\)，列同理，故如 (8) 其在 \(\mathcal R^2\) 相对 \(\lesssim H^2/(PS)+(H^2/S)A^{-.010}\le A^{-.0032+o(1)}\)。这些真实物理门只在整谱求和的外面，交集由同一非负行列界。大端 \(|h|\lesssim J/\tilde B\) 的任意软伸缩之外，高斯在全原式可任意阶截掉；取最小绝对有符整数代表 h。故可一直保真
\[
 NP A^{-.010}<|h|\lesssim (J/\tilde B) A^\tau,\qquad r\nmid h,\quad (h,uu')=1,  \tag{1}
\]
及前述共享 r 的宽远门，用其它选定有限个 r/实 h 窗亦同理。原 \(\kappa,\kappa'\) 与实差在本页不另删。

#### 1. 填 Möbius 截口的代价是原真实小导子表

在 (7) 的 r 因子记 \(\lambda=\kappa/q,\lambda'=\kappa'/q'\)（r 地真有理单位分母；不需 \(\lambda,\lambda'\) 本身单位），\(c_1=A\lambda u'/u,\ c_2=A\lambda'u/u'\) 于 \(\mathbb F_r\)。对 \(v(v+h)\ne0\) 用 \(z=(v+h)/v\)，双射到 \(z\ne0,1\)，故
\[
 \sum_{v(v+h)\ne0} e_r(c_1/v-c_2/(v+h))
   =e_r(-(c_1+c_2)/h)\,S(c_1/h,c_2/h;r)-1.                      \tag{2}
\]
最后的实数 \(-1\) 连外相位均已算入，因补入 \(z=1\) 的完整相位是 1；若两参数为零，该式仍是 \(r-2\)。扣口 (2) 的 \(-1\) 假如逐真有序谱合回，不是 \(S^4H^4\) 的空代价：对每个 \(u,u',r,h\) 是准确的
\[
    -T(u,-aA\overline{rh})\,\overline{T'(u',-aA\overline{rh})}.
\]
其中 \(T(m,x)=\sum_{\alpha:(m,q)=1}\gamma_\alpha e_m(\kappa x\bar q)\)，真 u、u′ 小于每个内素；原 q 与 r 不同色，未另加随 r 的内表。旧共同实扭及顶帽都在 \(T,T'\) 中。真 \(|a|<u,u'\) 且 \((Arh,uu')=1\)，上述两输入都是移动素各自的单位。定 \((u,u',r)\) 时，一侧输入固定即 h 固定在该素一类；\(\sum_{h\equiv h_0(u)} K_J(h)\lesssim B+J/u\ll C\)，另一侧同理。任何本页外 h 门只会减小这个非负 Schur 行列界。#573 一真钟 \(m=1\) 和另一真钟点态（fouraxis (3) 同证在 \(u\sim N\)）给 \(\sum_{u,x_u^*}|T(u,x_u)|^2\lesssim (N^2+SH)V\Sigma\)，\(V=S/H,\ \Sigma=S^2H^2\)。合 \(O(S)\) 个 r、每端 \(O(D)\) 个真邻居及 (5) 的 \(N/D\) 后，截口有号量相对原 \(\mathcal R^2\) 为
\[
       \lesssim\frac{N C S (N^2+SH)V\Sigma}{\mathcal R^2}
         =\frac H S(1+SH/N^2)\ll A^{-.16+o(1)} .                  \tag{3}
\]
这是普遍的真实补口，不是假定两内 \(\kappa\) 在 r 都本原。若在端内任意依真 \(q,\kappa,u,r\) 加新掩膜，(3) 的小导子界需重新证明；本页不作此声称。

#### 2. 连同有限线性相位的确切独立性

令 \(c=ur,\ c'=u'r\)。任取 (1) 的实际 h，第一移动相位的互反完全是
\[
 e_u(-aA\kappa\overline{q r h})
 = e_{q h}(aA\kappa\overline{r u})\,
   e_r(aA\lambda\overline{h u})\,
   e\left(-{aA\lambda\over c h}\right).                            \tag{4}
\]
先在互素的 \(u,qrh\) 互反，再在 \(r,qh\) 上做 CRT。\(s_i\ne r,\ r\nmid h\) 即 \((qh,r)=1\)；**无需 \((q,h)=1\)**，完整复合整数 \(qh\) 不往里拆。若 h 为负，可按 \(e_d(z)=e(z/d)\) 的有符模及模 \(|d|\) 逆元理解，或将符号移入正模的分子。第二移动相位是交换 \(u,q,\lambda\leftrightarrow u',q',\lambda'\) 并共轭的同式。

在 (2) 完整 Kl 里取 \(z=(u/u')y\)，给 \(S(A\lambda/h,A\lambda'/h;r)\)，当任一输出参数非单位甚至为零仍恰相等。两份 (4) 的 r 线性因子再乘 (2) 的外相位，因 \(a=u'-u\)，
\[
 {a\lambda\over u}-{a\lambda'\over u'}-
                 {u'\lambda\over u}-{u\lambda'\over u'}
              =-\lambda-\lambda' .
\]
于是算上全部有限常数的真正共享核为
\[
 {\cal J}_{r,h}(\alpha,\beta)=e_r(-A(\lambda+\lambda')/\!h)
                        S(A\lambda/h,A\lambda'/h;r),                \tag{5}
\]
**独立于 \(u,u'\) 及 a**。把同式 (5) 从前一项只取绝对将丢掉这项去耦收益。余下的真实两端分别是 \(D_u(\alpha)\)、\(\overline{D_{u+a}(\beta)}\)，其中
\[
 D_v(\alpha)=e_{q h}(aA\kappa\overline{rv})\,e(-aA\lambda/(rvh)).
\]
保原 a 的正负、真实两素和 \(W_1\) 共实模式、每 c 本来的 \(\tilde B\) 周期化和共色外 r。原 reciprocal 的实相位无需删：由 inverselevel (3) 的 \(A (SH)/(S^2 C)\asymp P\)，在 (1) 上 \(|a A\lambda/(r v h)|\lesssim D P/|h|\ll A^{.020}/N\)，故若需分离有共同可积 Fourier 包络；后续不准以这个小数逐项乘全部谱的绝对大和便称误差小。

为显示这确是同一跨水平有号项，而非把一项估计变造为另一项，写最终量（乘原 \(O(N)/D\) 的 (5) 因子前）
\[
 \sum_{r,a,h}\!\left(1-\frac{|a|}{D}\right)
  \sum_{\alpha,\beta}\gamma_\alpha\overline{\gamma'_\beta}\,
      {\cal J}_{r,h}(\alpha,\beta)
  \sum_{\substack{u,\ u+a\ {\rm true}\\(u(u+a),h)=1}}
       w_u\bar w_{u+a}\,K_{ru(u+a)}(h)\,
                    D_u(\alpha)\overline{D_{u+a}(\beta)} .           \tag{6}
\]
\(a\ne0\)，全部原窗、(1) 及任何选定共享 r 远窗依真实 \((u,u+a,r,h)\) 放在最内 u 和，若中心依这三素更不可从 u 和提出。\(w_u\) 是上一稿平滑分离后真实同一模式的有界 u 权。r 对偶 \(z\) 未作正量扩张，两端的 \((q,c),(q',c')\) 由实际颜色及内素尺度确保，\((q,h)>1\) 的普通 h 仍在。若改写 (5) 为 y 和，其两个真实 r 空间点分别是 \(A(y-1)/h\)、\(A(1-\bar y)/h\)，也不再随移动真素改变。(6) 是真实高输出层中，全部 \(\alpha,\beta\)共用同一外函数而 \(u,u+a\) 成组的准确主核。除 (3) 及已指明的外门，本稿未给其整体额外净幂，不将该重排本身称为主项过线。

---

## 二素：原四时钟与实际 h 的真互素化

### 不切两端角色、整套原两钟：联合真实物理位移 h 与四个内素互素，此后 qh 才可真的 CRT

从 truelevel_pair (5)–(7) 的完整两份真高钟表与真正非零移动 \(a=u'-u\) 出发，保 truelevel_recip (1) 及任何已指定的只依 \((u,u',r,h)\) 的实/共享 r 物理窗。这里只处理这同一原变层比较；无须先去任何 \(\chi,\rho\) 角色、原 \(\kappa,\kappa'\) 高低邻接或实差门。结论比给一个固定标签求除数强：**所有至少一枚真内素整除 h 的完整四列表有号并集**在原 \(\mathcal R^2=N\mathscr D=N^4S^6\) 里可支付，含任意两侧的复用素及所有不同的局部输出。于是满的 (6) 此后可合法用 \((h,qq')=1\)，而此前含这个 h 依赖的删项需单独付真实 Möbius 截口。定 \(C=NS,\ B=C/P,\ E=C^2\Sigma,\ \Sigma=S^2H^2,\ V=S/H\)。

#### 1. 一个 h 的坏钟只有一枚；每个真实输入与该 s 又只有一个可能位移

非零有效 h 满足 \(|h|\lesssim (J/\widetilde B)A^\tau\ll\min(S^2,uS,u'S)\)，因 \(J/\widetilde B\asymp NP A^{O(\tau)}\)，\(P\ll S,\ NP\ll S^2\) 均有固定余量。故 h 至多有一枚本段真素 \(s_h\sim S\) 的因子（即使重复素幂，\(s_h^2\) 亦太大）。在真物理和 (6)，给定 t 后 h 在 \(-u't(u)\) 的一类；给定真内 \(s\mid h\)，联合的模 \(us\) 已超过整个有效 h 实窗，至多一个实际 h，进而至多一个 \(t'(u'r)\)。列方向换 u′ 同样成立。故对每 s 的相应非负行/列高斯总权 \(\lesssim B\)，而无此 s 门的总行/列 \(\lesssim C\)。高斯有效窗外可以把整原表的所有权取多项式粗界任意阶付掉，h=0 已由 \(a\ne0\) 的两动素单位门排清。

固定每端 \(1-\chi\) 实顶的一个真正共同 Fourier 移位 \(\theta\)（两端可不同），及用于检测本端 \(s_1\ne s_2\) 的两个互异内颜色。每个原有序线坐标的两钟于是为 \(U_1(c,x)\overline{U_2(c,x)}\)，其中 \(U_i=\sum_{s\text{ 该真色}}Z_s\)，
\(Z_s=\sum_{0<|j|\lesssim H} a_{s,j,\theta} e_c(jx\bar s)\) 保相应原 \(S/s\) 和 Schwartz 帽。若母式尚未对两端同时选四个不交色，可独立在两端各二色，有限期望准确检测各自内部两素不同，**不排**跨端共享。对每一颜色、两端均有
\[
 \sup_{c,x(c)^*}\sum_s |Z_s(c,x)|^2\lesssim SH,\quad
 \sum_{c,x^*}|U_i(c,x)|^2\lesssim (C^2+SH)SH,\quad
 \sum_{c,x^*}|U_1\bar U_2|^2\lesssim C^2\Sigma .                 \tag{1}
\]
第一是单钟原整 Poisson 的非零整数 \(x+cw\) 除数估计（topfour (2)，实移只动帽）；第二原 #573 单钟 \(m=1\)；第三可直接用各色单钟 \(m=2\) 的四矩与 Cauchy，容量 \(S^3H\ll C^2\)。这些是在**同一**实际 \(\theta\) 上的一致界，不能对已任意裁碎的联合谱假设第一项。顶帽的两份独立可积移位最后在平方根范数合回。

设某端的第一钟取 \(s\mid h\)。在每 h 至多一个后，坏钟真列的模方就是 \(\sum_{s\mid h}|Z_s|^2\)，不是所有单钟的任意复号重新组合。合 \(O(D)\) 个真移位邻居，用上面的每 s 行权和 (1)，在核 K 所定义的正测度上，
\[
 \sum_{a,u,r,t,t'} K_J(h)\left|\sum_{s\mid h}Z_s(c,A/t)\right|^2
                           |U_2(c,A/t)|^2
     \lesssim D B\, E .                                            \tag{2}
\]
另一端不加选素的真实二钟平方同测度 \(\lesssim D C E\)。因而在完整原有号量上先对 K 作 Cauchy，再乘真正 Fejér \(N/D\) 得相对预算
\[
     \frac{(N/D)\sqrt{D B E\cdot D C E}}{\mathcal R^2}
          \lesssim {H^2\over S\sqrt P}\le A^{-.1071+o(1)} .          \tag{3}
\]
原 \(w_u\bar w_{u'}\) 等有界外模可在该步取绝对；这是使用原单钟定位后估计，不假定所有内谱项可删。若两端各有一个选中坏钟，两角皆用 (2)，更小；同一端两枚不同真素同时整除 h 的交为空。故在四个标记位置的有限容斥里，每个非空交均由上述同权界覆盖。实现任何外物理窗或补部只会减少 (2) 的非负权。不把 (3) 套在无法因式分解的任意角门里。

#### 2. 填 r-Möbius 的截口必须连新内标签门一起重新估

truelevel_recip (2) 的截口是 \(-1\)。在原没有 h 内标签条件时，完整两端为 \(T(u,-aA\overline{rh})\)、\(T'(u',-aA\overline{rh})\)； (3) 说的是原未填 r 点时的坏事件，不能据此给带补点的坏事件同样范围。现独立重付其截口。固定任一移位、外 r、真 h 门；\(x_u=-aA\overline{rh}\ne0(u)\)。固定 \(x_u\) 后 h 模 u 一类，加 \(s\mid h\) 仍至多一个有效 h；同理次端。单位模上 \(\sum_s|Z_s(u,x_u)|^2\lesssim SH\)，\(\sum_{u,x_u^*}|U_i|^2\lesssim(N^2+SH)SH\) 与 (1) 同证。真实完整双钟小模 \(\sum_{u,x_u^*}|U_1\bar U_2|^2\lesssim (N^2+SH)V\Sigma\)，用另一端单钟点态 \(\ll S\)，不假定小模四矩面积占优。因此某端有坏钟的平方成本为 \(\lesssim D B S (N^2+SH)\Sigma\)；另一端一般 \(\lesssim D C S (N^2+SH)V\Sigma\)。两坏、空交与有限容斥仍同上。其实际截口有号支比 recip (3) 完整截口的那一上界再乘 \(\sqrt{B/(CV)}\ll1\)，即
\[
  \ll {H\over S}(1+SH/N^2)\sqrt{B/(C V)}
                                                        \tag{4}
\]
相对 \(\mathcal R^2\)。所以**良**内标签 \((qq',h)=1\) 上的截口也是 (原截口减其坏并) 的已付真交；既可在这个良部填 \(z=1\)，也可从原全填的标签精确去掉坏并。不需要声称旧各 Jacobi 角色窗有相同的原单钟分解。

#### 3. 良 h 的有号主式同时出现三处真实几何，不当作独立满表

对所有剩标签，\(h\) 与 \(q,q',r,u,u'\) 都互素，但 h 可合数，且 \(a\) 或 A 未必与 h 互素。此时 recip (6) 的每真端确切写成
\[
 D_u(\alpha)
 =e_q\big(A\kappa\, (a/u)\overline{rh}\big)\,
  e_h\big(A (\kappa/q)\,(a/u)\bar r\big)\,
  e\big(-A\lambda (a/u)/(rh)\big).                                \tag{5}
\]
有限 \(a/u\)、\(\kappa/q\) 各在该素/合数真正可用的单位分母取局部值，不要求 \(\kappa\) 在 h 单位。次端同式以 \(u'=u+a\) 及共轭；例如若 \(v=a/u\)，它使用的是 **\(v'=a/(u+a)=v/(1+v)\)**，在 q′、h、r 及实轴都是同一个真 Möbius 变换；这里 \(u'\) 在这些分母处均单位。原共同 \(K_{ruu'}(h)\)、真两素及 (1) 的 h 紧窗仍保留。shared r 的确切核是 recip (5)，不依 u 或 a。另在 r 上 \((u,a)\mapsto a/u\) 注入于这个真 \(D=A^{.010}\) 近移位族：若 \(a/u=\tilde a/\tilde u(r)\)，整数差 \(|a\tilde u-\tilde a u|\ll DN<r\)，故为整等；u 真素大于 \(|a|\)，有向既约对唯一。此前填掉的位 \(y=u'/u=1+v\) 因此为每个实际真 u,a 唯一的 r 位置，非一般双函数的任意一行。 (5) 给处理一般良 h 的实际原谱耦合，**未**给其全部过线；(3) 是已定量支付的真内素例外，非给剩余所有 \(v\) 单独取绝对。

---

## 二素：原物理几何的高、低响应与真实中间包

### 真二素原物理行的乘法几何四矩：整数不等时先用 u 处的两个短 ℓ，再只从真 r 读除数

这是和 truelevel_pair/truelevel_moving 的扩层路线**独立**的一份原物理充分比较，不在已补成 Gaussian 的有号子窗扣几何响应。取原 #517 §2 (3) 的真 \(u,d\sim N,\ r,s\sim S,\ u-d=g\ell>0,\ \ell\sim P,\ 1\le g\lesssim F=N/P\)；真 \(u,d,r,s\) 及原 \((ur,ds)=1,\ (\ell,A)=1\) 和色门按 physical_gjoint_max §1。第一 Cauchy 在各完整原 \(s,k\) 和后移走不可分外权；实际复内权/Schwartz 帽只依内素和固定分离模式。然后在**完整非负物理行平方**选择保 \(u,r\) 真素、\(r\) 为预选外色、\(u,r\nmid A\)，及正实窗 \(g\lesssim F,\ \ell\asymp P,\ d=u-g\ell\asymp N,\ d>0\)。可以就在此保留 d 真素、\((d,A r\ell)=1,\ (\ell,A)=1\)、任何已知仅依该行的原门，或用有界非负主帽扩成这些窗上的整数，只需不漏原行；**无需**把这些门开到真实内标签里。所有内 \(s>u,d,\ell,g\)，与 r 不同色，故 \((q,ur)=1\) 自动；不另假设某个可整除原 \(\ell\) 的一般右素在别的框也不整除。真 \((g,ur)=(d,ur)=1\)：\(g<u,r\)，\(u\nmid g\ell\) 且 \(0<d<r\)。令 \(w_{u,r}(g,\ell)\) 是所选行权、帽和所有这些真行门；模长 \(\lesssim1\)。保真 d 的素门与联合 \(\ell,d\) 窗不妨碍以下正四矩，因为取绝对计数仅在矩的展开以后。每份有序槽的有界重数可先分开。

原单 \(s\) 自项逐单位点仍按真整数除数法付；两不同内素的两时钟 \((q,\kappa)\) 如原，顶窗亦可先施 physical_ksieve (5) 的低带原正行付款（保较窄真行只使其采用的行数/重数与能量上界不增，不是从一个旧有号结果任删行）。这里也可不切低带，保完整两非零钟。两钟的共同实际表 \(T(c,x)=\sum_\alpha\gamma_\alpha e_c(\kappa\bar q x)\)，\(c=ur\)。提出 \(V^2/S^2\) 后本次原线性有号量与预算为
\[
 {\cal T}_{\rm geom}=\sum_{u,r}\sum_{g,\ell}w_{u,r}(g,\ell)
                      T(c,A g\bar d),\qquad
 {\cal R}=X_0 S^2=N^2S^3,\quad \Sigma=S^2H^2 .                    \tag{1}
\]
\(V=S/H,\ X_0=N^2S\)。不同内标签仍在同一 \(\gamma\) 表里，不给每个 \(\chi\) 另造物理门。原 16 角如 physical_ksieve §4。令
\[
 Q_c(\chi)=\sum_{g,\ell}w_{u,r}(g,\ell)\chi(d/g),\qquad
 \widehat T_c(\chi)=\frac1{\varphi(c)}\sum_{x(c)^*}
                                    T(c,A\bar x)\overline{\chi(x)}.
\]
确切单位反演给 (1) 为 \(\sum_{u,r,\chi}\widehat T_c(\chi)Q_c(\chi)\)。没有在非单位点使用这个角色分解。顺序是先有原物理平方，再对其确实产生的**线性**两钟和用本恒等式；不是把非负全量替为一条有号 < 子式。

#### 1. PQ 模仅 \(ur\)，整数不等时确需真 r 平均

有交叉真水平平均
\[
   \sum_{u,r}\frac1{\varphi(ur)}
          \sum_{\chi(ur)}|Q_{ur}(\chi)|^4\lesssim C N^2,\qquad C=NS. \tag{2}
\]
四分数积的最大高度 \((FN)^2\) 在部分真 PQ 盒超过 \(ur\)，故不能借 PQR 的「模等必整等」。将 g 分 \(g\asymp G_0\le F\) 的倍段，以总四范数三角；每次四个 \(g_i\asymp G_0\)。固定 u 后四分数相等模 ur 须
\(\Delta=g_1g_2 d_3d_4-g_3g_4 d_1d_2=0(ur)\)。先正交，再按局部真实权的绝对包络计数。

* \(\Delta=0\) 在整数。给定首两行，\(k_0=(g_1g_2,d_1d_2)=(g_1,d_2)(g_2,d_1)\)，因 \(d_i=u-g_i\ell_i,\ (d_i,g_i)=1\)。化首分数为最低项 \(a/b=(g_1g_2)/(d_1d_2)\)。后两行必给 \(g_3g_4=a t,\ d_3d_4=b t\)，其中 \(t\lesssim k_0\) 才能在同一 g 倍段；每 t 只有除数多个分解，每个 \(d_i,g_i\) 还唯一决定 \(\ell_i\)。定 \(g_1,g_2\)，用 \(m\mid g_1\) 分解 \((g_1,u-g_2\ell_2)\)：若 \((m,g_2)>1\) 则相应除法同余无解，因 u 真素；其余一类、\(m\le F\ll P\)，在 \(\ell_2\) 实窗的加权计数 \(O(P\tau(g_1))\)。另一交叉 gcd 在**另一个真实变量** \(\ell_1\) 同证。于是整等组 \(\lesssim(G_0P)^2\le N^2\)，每 u 算 \(O(S)\) 个 r。
* \(\Delta\ne0\) 在整数。模 u 用 \(d_i=-g_i\ell_i(u)\) 且 \(g_i\) 均不为零，必要 \(\ell_1\ell_2=\ell_3\ell_4\bmod u\)。定 \(\ell_1,\ell_2\) 后在 \(O(P^2)\) 的整数区间只剩 \(O(1+P^2/u)\) 个候选乘积，真实正整数 \(\ell_3,\ell_4\) 为其除数对。故每 u 的这一支在再定 r 前，最多
\[
       \lesssim F^4 P^2(1+P^2/N)=F^2N^2+N^3\lesssim N^3
\]
组（\(F^2<N\) 有固定余量）。现在每组的同一真 \(\Delta\ne0\) 固定、多项式大；只有除数个 r 能整除它，不能再乘一个 S。对真 u 合回 \(\lesssim N^4\)，严格小于 \(CN^2=N^3S\)，因 \(N<S\)。若原行权随 r 变，此处只用了它的一致绝对包络，不把随 r 变化的有号权通过该除数计数乱改。
合两支证 (2)，没有假定全 \(FN\) 个分数都来自 \(\ell=(u-d)/g\)。

#### 2. 高响应是真 Q、真 T 的整组有号付款；低响应亦可用同一母式

(2) 与实际单位 Parseval 给
\(\sum_{u,r,x^*}|T(ur,A\bar x)|^2\lesssim (C^2+S^3H)\Sigma\lesssim C^2\Sigma\)。于是 \(|Q_c(\chi)|\ge J_+\) 的任何真 \((u,r,\chi)\) 子集上的有号量，以 \(\varphi(c)^{-1}\sum|Q|^2\lesssim CN^2/J_+^2\) 与 \(\sum\varphi(c)|\widehat T_c|^2\) Cauchy 得
\[
     {|{\cal T}_{|Q|\ge J_+}|^2\over{\cal R}^2}
         \lesssim \frac{N H^2}{S J_+^2}.
                                                                    \tag{3}
\]
取 \(J_+=A^{.1420}\)，原十六角最大 \(\nu+2h-\sigma-.284=-.001968\)；开平方可保 \(-.0009\)。这是对 (1) 上**原实际采样的几何响应**而非任意补好模板的排除。相反 \(|Q_c(\chi)|\le J_-\) 时，\(\varphi(c)^{-1}\sum_{\chi:\,|Q|\le J_-}|Q|^2\le J_-^2\) 逐真实 c，故同一有号母式有
\[
     {|{\cal T}_{|Q|\le J_-}|^2\over{\cal R}^2}
         \lesssim \frac{H^2 J_-^2}{S N}.
                                                                    \tag{4}
\]
取 \(J_-=A^{.1335}\)，十六角最坏 \(2h-\sigma-\nu+.2670\le-.001564\)。两部真正不交，故可在 (1) 同时去，只留下中间 \(A^{.1335}<|Q_c(\chi)|<A^{.1420}\)、包含通常平方根尺度的真几何响应和 \(\widehat T_c(\chi)\) 的相关。即便这里 χ 为任意本原，这两群的付款亦成立，但未声称中间群已估；不得把这种依每 c 的几何角色分层从原 (1) 硬搬到 truelevel_pair 或四异 Gaussian 中。

---

## 二素：共享 r 角色的真移动矩阵与 TT*

### 实共 h 驱动的两真移动水平 TT*：两动角完全不切，普通共享角色的整图确有额外约 .0305 次幂

从 truelevel_pair (4)–(8) 的变层比较起步，取 \(u'=u+a\ne u\) 两真素，\(|a|<D=A^{.010}\)，共同 r 真素，\(J=ruu',\ K_J(h)=\sum_b e^{-\pi b^2/\widetilde B^2}e_J(bh)\)，\(\widetilde B=B A^{2\tau},\ B=FS=C/P,\ C=NS\)。\(N\mathscr D=\mathcal R^2=N^4S^6\)。本页直接在真实 \(v,\ v+h(r)\) 这**一对**共享物理位置分离；不使用 truegeometry_fourth 的角色响应截断，也不把逐标签的互反后绝对值当作相消。先由 pair (8) 付 \(r\mid h\) 或一个含该点的物理 r 窄带。可另在 (6) 中保 truelevel_recip (1) 的真实 h 大端和低端之补，或固定个数的其它 r/实 h 区间及其补（仅依外三素、h）。两移动角色在本页的主估中**无大小限制**。

#### 1. 共享素主角色和真角色恰等先分清

写 \(T_c(x_u,x_r)\) 如 moving (1)。对每固定 \(x_u^*\) 在真实 \(x_r(r)^*\) 上减均值。实均值是
\[
 M_r(x_u)=\frac r{r-1}\sum_{r\mid\kappa}\gamma_\alpha
                   e_u((\kappa/r)x_u\bar q)
       -\frac{1}{r-1}\sum_\alpha\gamma_\alpha e_u(\kappa x_u\overline{qr}).
\]
首表余 \(|\kappa/r|\lesssim H,\ \sum_r\Sigma_r\lesssim\Sigma\)，ksieve (4) 的容量 \(S^2H\)；次表仍是真一钟 (3) 小导子。故在所有单位物理行上常数延拓后的能量
\[
 E_{\mathrm{av},r}\lesssim
     [S(N^2+S^2H)+(N^2+SH)V]\Sigma
\]
相对于 \(E=C^2\Sigma\) 仍以 \(SH/N^2\) 等小项控制。用 moving (3) 完整 \(K_J\) 的行列 \(O(C)\) 与 \(O(D)\) 真邻居，一端常数各自与另一完整端的原交相对 \(\mathcal R^2\) \(\lesssim A^{-.0167+o(1)}\)。如先同时减了移动端物理单位均值，在两个不同单位坐标的中心化正交投影交换、缩范，结论不变；未把依 \(\kappa\) 的未知筛插进这个均值。以下 \(T^0,T'^0\) 在 r 单位纤维无主角。

定义真实共享角色系数
\[
 f_{\rho,c}(x)=\frac1{r-1}\sum_{y(r)^*}T^0_c(x,y)\bar\rho(y).
\]
所以 \(\sum_{u,r,\rho\ne1}\|f_{\rho,c}\|_{2,u}^2\lesssim E/S\)，次端同。定 \(h\ne0(r)\)，用 \(v=h z\)，取 \(z\ne0,-1\)；两个共享输入仍为 \(Au'/(h z),\ Au/[h(z+1)]\)。固定 \(\rho,\rho'\ne1\) 后，除恒模一的 \(\rho(Au')\bar\rho'(Au)\)，h 的**准确**共享局部项是
\[
 \sigma(h)\,j_r(\rho,\rho'),\quad \sigma=\bar\rho\rho',\quad
 j_r(\rho,\rho')=\sum_{z\ne0,-1}\bar\rho(z)\rho'(z+1).             \tag{1}
\]
若 \(\rho\ne\rho'\)，非平凡 Jacobi–Gauss 给 \(|j_r|=\sqrt r\)。若 \(\rho=\rho'\ne1\)，以 \(y=(z+1)/z\) 看到此和确为 \(-1\)，此时只用 h 在 r 单位的原门，不误用普通比值的 Weil。固定 \(x_u\) 即 h 在 u 处一类，固定次端同理，故完整 h 高斯行列 \(O(C)\)；(1) 的恰等图每端度 1，经过同一 Fejér 与 \(E/S\) 归一，**整个实际共享非主对角**相对至多 \(H^2/S^2\le A^{-.3268+o(1)}\)。两端移动角色仍全部在；这个估计不强迫 \(\kappa/q\) 在其它素处有相同输出。

#### 2. 非主比值的真实移动矩阵；同列后只有一个共享 r 上非零的移位

令 \(s=h(u), t=h(u')\)，两真实动输入为 \(-aA/s,-aA/t\)，因此在每端只是单位坐标的一个置换。对 (1) 中 \(\sigma\ne1\) 的每对共享角色，真实动矩阵（两坐标零位补零）是
\[
 {\cal H}_\sigma(s,t)=
   \sum_{\substack{h=s(u),\,h=t(u')}} K_J(h)\,I(h)\,\sigma(h).     \tag{2}
\]
\(I\) 是上述实际窗（如无则 1）。以最小绝对 h 代表，\(\mathcal L=(J/\widetilde B) A^\tau\asymp NP A^{O(\tau)}\ll uu'\)。\(K_J\) 在 \(|h|>\mathcal L\) 的尾借任何多项式粗界任意阶付清，截为 \(I\) 的一实区间或适当光滑掩膜皆可。真实 \(K_J(h)\) 在此与 \(\widetilde B e^{-\pi(\widetilde B h/J)^2}\) 除任意负幂外一致。故每 \((s,t)\) 至多一个整数 h，并保 \((h,uu')=1\)。对于 \(H_\sigma H_\sigma^*\) 的 \(s,s'\) 元，同列 t 强制
\[
 h'=h+d u',\qquad |d|\le 2\mathcal L/u'\lesssim P A^{O(\tau)},\qquad
                         d u'=s'-s\bmod u.                           \tag{3}
\]
因 \(\mathcal L/u'\ll u\) 有固定幂余、\(u'\ne u\) 真素，所有可能 \(|d|\) 仅有**至多一个**符合该行对。反之固定 s 至多 \(O(P A^{O(\tau)})\) 个 s′ 有条目，未误计全部 N 行。\(d=0\) 仅 \(s'=s\)，取模长、\(h=s_0+uk\) 且 \(|k|\lesssim P A^{O(\tau)}\)，故对角 \(\lesssim B^2 P\)。

若 \(d\ne0\)，因 \(|d|\ll r\) 且 \(u'\ne r\)，\(d u'\ne0\bmod r\)。行内真实有号字符积 \(\sigma(h)\overline{\sigma(h+d u')}\) 在 \(h=s_0+u k\) 上是 \(\sigma((s_0+uk)/(s_0+uk+d u'))\)。两个零/极点确不同，且 u 在 r 处单位。对任意局部加性 Fourier 频（含零），[Mérai–Shparlinski–Winterhof，Lemma 3.1](https://www.ricam.oeaw.ac.at/files/reports/22/rep22-33.pdf#page=9) 的混合有理字符 Weil 界给 \(O(\sqrt r)\)：非主 \(\sigma\) 的阶至少 2，真比率有单零、单极，不可能为该阶幂。若不加其它窗，即只沿 k 完成长度 \(\asymp P\ll r\) 的光滑和，非归一 Fourier 的真正双 Gaussian 权 \(K_J(s_0+uk)\overline{K_J(s_0+uk+d u')}\) 模长与离散总变差皆 \(O(B^2 A^{O(\tau)})\)；两个缩放 Gaussian 各 \(\ell^\infty,\mathrm{Var}=O(\widetilde B)\)，对 |h| 的每个真线性实窗或补至多常数跳。可用 Abel 和完整 r-Pólya 展开（任一短区间指示的归一加性 Fourier \(\ell^1\ll\log r\)）得 \(O(B^2\sqrt r)\)，不是给未平移的平方权取错误同一中心。

如另保原 \(|h-z_*|_r\) 窗或补，TT* 的两份是 \(I_r(h)\overline{I_r(h+d u')}\)。分别展开，得到 \(e_r(k_1 h-k_2(h+d u'))\) 的两**可不同**频率及系数之积，其 \(\ell^1\) 仅对数平方；Weil 对 \((k_1-k_2)u\) 的每个模 r 频都一致。多个有限窗同理。\(h\) 在 r 两非单位点由 \(\sigma\) 的零延拓自动排去。共列 \(t=0\) 的排除还需明确：在 \(|h|\lesssim NP\) 中，\(h=u'n\) 时 \(s=u'n(u)\) 使 \(|n|\lesssim P\ll u\)，定 s 至多一个这样的 k；故可从已完整的 k 和删去该项，只增 \(O(B^2)\)。同样 \(h'=0(u')\) 等价于 \(h=0(u')\)，其它动位 \(s,s'\ne0\) 固定。不能给 h 的周期 k 表擅去一个可能稠密的非单位类。

对 (3) 的每个非零 d，这样 TT* 元 \(\lesssim B^2\sqrt S\)。按真正可达的 s′ 个数并加 \(d=0\) 项，行列 Schur（此矩阵 Hermitian）给
\[
        \|{\cal H}_\sigma\|_{2\to2}^2
           \lesssim B^2(P+P\sqrt S),\qquad
        \|{\cal H}_\sigma\|_{2\to2}\lesssim B\sqrt P\, S^{1/4}.
                                                                    \tag{4}
\]
逐 h 绝对的旧动行范数为 \(O(BP)=O(C)\)；真实非主关联的 (4) 确省 \(P^{1/2}/S^{1/4}\)，没有移动或删除 \(r\) 处的 \(v+h\)。

#### 3. 原归一、允许的交与明确未过线的稠密缺口

设每个实际 \((u,u',r)\) 的两共享非主角色关联图双向度 \(M_r\)。此图可依这三个真素，但不依 h、两动输入或真内谱。对 \(\rho\ne\rho'\) 先用 (4) 与真两个 \(f_\rho\) 的动端二范，再乘 (1) 的 \(\sqrt r\)。在同一共享图 Schur，合 a 上每端 \(O(D)\) 邻居及外 Fejér \(N/D\)。与真正 \(E/S\) 配后
\[
 \frac{|{\cal T}_{\rm TT^*,graph}|}{\mathcal R^2}
 \lesssim \frac{N\,M_r\sqrt S\,B\sqrt P S^{1/4}(E/S)}
                  {\mathcal R^2}
        =\frac{M_r H^2}{S^{5/4}\sqrt P}.                            \tag{5}
\]
取 \(M_r=A^{.1890}\)，16 个真角的最坏 \(-.0015295\)（不使用 TT* 时同图只能到 \(\log_A M_r<.160037\)）。该整图容许移动端两个角色均在整个普通稠密部分，真实 κ/实差全长。若还要保 moving (5) 中**一个具体**归一动指标差区间的补，它在 \(j_u/(u-1)-j'_{u'}/(u'-1)\) 的实际有理周期上有共同整数 Fourier、\(\ell^1\) 对数；各模式对每个动单位群是一次真乘法坐标置换，(4) 对两任意端函数的 \(\ell^2\) 均一致，故重付该交后可保其补。不声称可同保任意毫无共同绝对 Fourier 包络的动角色稀图。若先删非主动角主角色，因 moving §1 已先换物理中心化，两地中心化与共享去主交换，(5) 不因此增加。

若把共享图放回全部 \(M_r\asymp S\)，(5) 仍有明确缺口 \(2h-\sigma/4-\log_A(P)/2\)，最坏 \(+.143\) 左右；不能把不同 \(\rho,\rho'\) 的 Jacobi 符号与 (4) 平方根再随意相乘。真正密集剩余仍需利用相同两钟 \(\gamma_\alpha\) 跨动水平的关系或等价原创有号相关。

---

## 三素：共享角色的真连续轴与确定性有理方向

### 普通 n 全长的共享 u、r 乘法方向：一组真实生成元的双轴支付，及无需选择方向的有理测试

沿 ellkloo_mellin §§1–5、mellindiff。原 \(J=urbb'\) 四外素均异，\((nAz,J)=1\)，两原顶钟上八内小素不同，五差远、原 \(W=A^{.020}\) 六斜率长、r 非碰撞，真短 \(b'=b+a\) 及同一 Fejér/实窗。四个本地主角色可在这一全长普通 n 的比较中另按上稿 §5 支付。本文的投影都是对原 (2) 的**当地输出 n 角色**，非内表自己赋的频率，也不是 n 的小实区间。旧的两个移动角色单段及其归一差的既定补部、和一个已经指定的短实 n 段的补部，均可同时保留。

* 一套合适的**实际局部生成元**可预选，使在共享 \(u,r\) 分别取任一预定的连续非主角色段
\[
                |E_u|\le A^{.2675},\qquad |E_r|\le A^{.1580}       \tag{1}
\]
时，两者**至少一处命中**的整个真有号子部相对 \(\mathfrak D=DX_1S^4\) 有 \(\lesssim A^{-.0008}\)。原根选择仅为证明所用的辅助量；不是断言对外给的每套坏生成元都成立。共享位置的辅助生成元只依相应真素数，不依原内外行、n、标签；即使某数值相同的素在别行担任移动位置，该位置仍用此前固定的移动生成元，不参与这里的选择；给定它们后用真实角色的整个连续段。依固定旧窗口和下文正包络可同时选好这两个真模方向。段的中心可以依真实外四元组，不能依 \(g,\ell,n\) 或具体内标签。
* §4 另给**任何既定合规 \(\alpha/\beta\)** 的确定性版本：在单个预选共享角色 \(p=u\) 或 \(r\) 上按 \(\chi_p(\alpha/\beta)\) 的真光滑圆周窗，宽 \(A^{-.00705}\)，同五差、六长及所有旧移动角色门亦付 \(\lesssim A^{-.0002}\)。这一款不以好原根的存在替代指定的测试，亦不声称这个确定性单轴结论可对 u,r 两个指定方向免费相交。两条均保真实顶部 n，未证明所有共享角色的稠密补部或总冻结引理。

#### 1. 共享位置投影的是两张真表的乘积，不是两个独立投影

令 \(\mathcal L\subseteq\{u,r\}\) 为选中非主角色段的位置集合，至少一枚；分别估这三种子集后按容斥。当地加性 Fourier 取 \({\cal F}_p f(n)=\sum_v f(v)e_p(-\overline{J/p}\,nv)\)。由上稿 (2),(3)，每个选中素的输出乘法投影在逆变换后准确对应
\[
 {\bf1}_{v_*(p)\ne0}\sum_{t(p)^*}K_{E,p}(t) f(t v_*),\qquad
 K_{E,p}(t)=(p-1)^{-1}\sum_{\chi\in E_p}\chi(t).                   \tag{2}
\]
这里 \(f(v)={\bf1}_{v\ne0} e_p(A z\bar v\,\overline{J/p})\) 含**两侧的实际差** \(z=b'\kappa\bar L-b\kappa'\bar L'\)。因而同一个 \(t^{-1}\) 同时乘两份真实空间坐标 \(Ag/d\)；其后才加旧 \(s_p\) 与各端的短标记有限 Fourier 平移。绝不让两端在共享素取独立随机伸缩。

选中非主时 \(p\mid n\) 上恰为零，其余素的 n 单位门严格按 \(\delta\mid J/\prod_{p\in\mathcal L}p\) 容斥。若还选旧移动非主角色，亦把那些素从 \(\delta\) 的可选集合去掉。每个真 \(\delta\) 的完整子列 \(n=\delta m\) 在原 \((Az,J)=1\) 时先把被删当地真 Ramanujan 取 \(-1\)，再作原 \(G(g)\widehat W_{u,g}(mP/J_0)e_{J_0}(m a_g)\) 逆变换，\(J_0=J/\delta\)。归一 \(1/\delta\)、真实 \(v_*=d/g,\ d=u-g\ell\) 在各幸存素单位，被删点基准为 0，均同上稿；选中素的 (2) 与 n 的单位伸缩交换。若另扣未选素上的主角色，依上稿 §5 保真实 \(1/(\epsilon\prod_{e\in H_0}(e-1))\) 及 \(e\in H_0,\ e\nmid\epsilon\) 时的 \(d=0(e)\)。在合真实 \(\delta\) 的原核前，不能把其余三个或两个 n 单位门都说成自动。

#### 2. 正常部分：共享真单位纤维的双边 Cauchy

在 \(\delta=1\)、无主角色补偿时，按原六标记的有限容斥，对每端先在基础物理表删**整个** c 零点再施标记得 \(T_I^0\)。真实非整零总能量 \(\sum_{u,r,b,x(c)} |T_I^0(c,x)|^2\lesssim C^2\Sigma\)，\(C=NS,\ \Sigma=S^2H^2\)。所有旧移动角色补部或允许归一差，均先按 mellindiff §2 的真整数模态展开（在非主单位群内一平移减单位群均值），其共同 \(\ell^1\) 仅对数；给定原 \(b,b'\) 后各自物理单位伸缩已知。若另一共享素也选，先将它的 (2) 按其实际生成元幂 \(j\) 展开，系数有共同 \((1+|j|)^{-1}\) 对数包络，故同样可固定它的伸缩。

对剩下选中的一个 \(p\in\mathcal L\)，在真正 \((d,J)=1\) 行，定其它坐标后 (2) 的这项是 \(\sum_t K(t) T_I^0(c,X(t))\overline{T_{I'}^0(c',X'(t))}\)。\(\sup|K|\le |E_p|/(p-1)\)，而 \(t^{-1}Ag/d+s_p\) 在两个端点各单遍整个单位平移纤维，真实 \(T_I^0,T_{I'}^0\) 可不同。逐 t 的 Cauchy 上界是 \((|E_p|/(p-1))\) 乘两个**分别的**完整 p 纤维二范数，不是用一份点态粗界。给定 \(c\) 的有序分解及两保留坐标，减旧移并撤已知单位伸缩；若 \(p=u\)，保真 \(rb>FN\)，若 \(p=r\)，保真 \(ub>FN\)。各自模这两个幸存素可读唯一正既约 \(g/d\)，继而 \(\ell=(u-d)/g\)，每端只有 \(O(D)\) 真邻居。因此在原行上再作正 Cauchy，两范数各给 \((DC^2\Sigma)^{1/2}\)。归一得
\[
       \frac{H^2}{S}\frac{|E_p|}{p-1}
 \lesssim A^{.006734}
     \begin{cases}A^{.2675-.275278},&p=u,\\ A^{.1580-.166050},&p=r.\end{cases}       \tag{3}
\]
若两端均选，只用其中一枚的实际节省，绝不算两次无重投影。\(\delta>1\) 或已删隐含主角色时，正常点均用 \(S^2\) 及 (2) 的对数总绝对和，已另有被删素分母。以上对生成元的任意选择均成立，难点在所减原整零项是否能原样付回。

#### 3. 适当生成元的选择只用于正误差包络；所有原零点及截 n 交都保

对每枚可能扮演共享 u 或 r 的实际素 p 独立从 \(\mathbb F_p^\times\) 的原根中等概率取 \(g_p\)。u 和 r 尺度不交，特别每个原四元组内两次选择确实不同；**同一枚素在两个端点永远是同一个选择**。对任何 \(t_*\in\mathbb F_p^\times\)（包括 1）及非零最小整数代表 j，取 \(T=p-1\)。群的幂同态给
\[
 {\bf P}(g_p^j=t_*)\le {(j,T)\over\varphi(T)},\qquad
 \sum_{0<|j|\le T/2}{(j,T)\over1+|j|}
       \lesssim \sum_{d\mid T}d\sum_{0<|j|\le T/2:\ d\mid j}|j|^{-1}
       \lesssim A^{o(1)}.                                           \tag{4}
\]
同时 \(\varphi(T)\ge T A^{-o(1)}\)。\(K_{E,p}(g_p^j)\) 的绝对统一包络为 \(O((1+|j|)^{-1})\)，不需要 E 的中心固定在生成元取样前；任一相同尺度的真实连续段皆服从此包络。故 j 非零时，某个共享坐标**被要求归零**，即在 z 存活、未作该端短标记时 \(t^{-1}Ag/d+s_p=0(p)\)，若 \(s_p=0(p)\) 则无；否则真实目标 \(t_*=-Ag/(s_p d)\) 固定于当前行。对 (4) 合绝对权后，只花 \(A^{o(1)}/p\)。j=0 分开，不对概率用错 (4)，这时只是原 \(p\mid Ag+s_p d\)。若并不要求此 p 归零，只用 (2) 全 \(\ell^1\) 对数。对于 u、r 两个同时受约束的位置，先固定原行及所有其余模式，二者独立地作此期望；这是两**不同**真素的两个选择，绝非同一 u 在两边作两次概率稀性。

详细合算同下。若 Z 是一端或双端整零要求的所有幸存未标记素的并，对选中共享素中的 j 非零受约束子集 \(G\subset Z\)，令 \(Z_0=Z\setminus G\)。留给实际整数行的约束现为 \(Z_0\)，而额外得到 \(\prod_{p\in G}1/p\)。定两移动素和它们的旧移动伸缩，未移走的 Z₀ 仍按 ellkloo_mellin §3：无移动零取 \(FN\) 对，一移动零取 \(FN/B\)，两移动零取至多一组模 \(bb'\) 的原始 \(g/d\)；u,r 若在 Z₀ 则从 \(Ag+s_e d\ne0\) 选真素除数，若不在则照原放宽。字面整零 \(d\mid A\) 及旧模式大移的谐和卷积 \(H^4/A\) 不改，对 \(G\) 根本无需读相关整数的除数。由此得同一个
\[
 \Psi(Z_0)={H^4\,{\Pr}(Z_0)\over\prod_{p\notin Z_0}{\rm sc}(p)}
 \lesssim
 \begin{cases}H^4/(N^2R),&b,b'\in Z_0,\\ F H^4/(NSB),&\text{其余}.\end{cases}
\]
原标记整零每端仍至多一个自轴 Fourier 组合，付 \(H^2\prod_{I}W/{\rm sc}(e)\)。实际有效分母是 \(\delta\prod_{i,e\in I_i}{\rm sc}(e)\prod_{p\in G}{\rm sc}(p)\)（若有真主角色补再乘其实际因子）。它覆盖 \(\mathcal P\setminus Z_0\) 全素；任一已删或共享处出现标记仍至少额外覆盖一枚真素。共享 p 若由 (4) 代去了真实归零，标记在另一端时 \(\prod_Gp\) 与该标记的 p 确实是两份不同来源的因子。否则无多余因子时至多两个移动标记 \(W^2\)，两移动零并在时均未标记。因此双端奇点的整个**非负绝对包络的期望**仍 \(\lesssim A^{-.0060}\mathfrak D\)，单端奇点 \(\Psi(Z_0)BW^3/H^2\) 更小。已被 \(\delta\) 去掉的 p 只保其原 \(1/\delta\) 及谱门，不向它施 (4)。若某共享素只取真主角色，上稿 §5 的实际缩模/分母同样成立。由期望选生成元只用在这些**正包络已明示**的步骤；三种选择子集、全部有限原标记及缺素集、两端奇点等的总包络相加后一次选一套，实现其和不超过期望。正常项 (3) 不依这次选择。不能由一个已证有号总量的期望擅选单边。

若保先前一个 n 段的补部，则按 shortnout (3)–(6) 在同一各子集内重付该段。两个正常端的完整 n Parseval 中，先按 (2) 共同幂展开：同一共享伸缩是 J 单位 v 空间的一个置换，故未投影的整体 \(J_*DBS^4 C^2\Sigma\) 仍可用；其它移动平移同理。r 对真 g 的 \(\mathcal G(n)\) 二矩不含这些投影。截段奇点用 \(\ell_*=[a_g-v]_{J_0},\ d_*=u-g\ell_*\) 及 \(P/L_\ell\) 的共同正段包络。固定人工行时 (4) 对 \(-A g/(s_e d_*)\) 同样成立，不依 n 的中心；留下的 \(Z_0\) 逐真 \(b,b'\) 给 \(G_1(N+G_1L_\ell)/B\) 或 \(1+G_1(N+G_1L_\ell)/B^2\) 原始格数，余完全如前。真字面零用 \(d_*\mid A,\ g\mid u-d_*\) 与调和卷积；若无幸存素的主角色校正则直接 \(H^4/J\)。故可在总正包络中一起选择生成元，未从无投影的 n 段有号估计随意扣除。结论 (1) 单轴最坏由 (3) 给 \(-.001044\)，开软损后共同写 \(-.0008\)。这只断言可以预选一套辅助坐标系，不声称输入的任一生成元都可用。

#### 4. 不选好生成元的显式有理方向：一个共享素的真正光滑区间

现在任取两枚不同辅助素 \(\alpha,\beta\) 于 \([A^2,5A^2]\)，它们大于 \(Ag\)，且与所有外小素互素。存在只需 Bertrand 取两个固定倍段；不需原根猜想、素数短间隙或依原行调参。在指定的 \(p=u\) 或 \(r\) 之一，对原非主输出角色按
\[
        w(\chi)=\Phi_L\!\left({\arg\chi(\alpha/\beta)\over2\pi}
                                     -\vartheta_{u,r,b,b'}\right),
              \qquad L=A^{.00705}                                    \tag{5}
\]
加权。\(\Phi_L\) 是非负光滑周期窗，等于 1 于 \(\|x\|\le1/(2L)\)，支于 \(\|x\|\le1/L\)；平移中心与 (1) 同样独立于 n、g 及内谱。它是**实际光滑分解**，即余项乘 \(1-w\)，在内半窗恰为零；不称已证明任意尖锐删薄子集。可与旧移动 Mellin 两单段及其圈差的补、一个旧实际 n 段的补并用，没说还可任意加上另一共享投影。

令 \(\lambda=\alpha/\beta\)。在输入单位纤维，(5) 逆 Fourier 是 \(\sum_{j\in\mathbb Z}a_j f(\lambda^j v_*)\)，\(|a_j|\ll_D L^{-1}(1+|j|/L)^{-D}\)，合同一有限类的 j 均计。若只取非主角色，还须减 \(w(1)(p-1)^{-1}\sum_{t(p)^*} f(t v_*)\)。在未拆原谱门的单个本地 \(f(v)=e_p(z_1/v)\)、\(z_1\ne0\) 时，这个均值准确为 \(-w(1)/(p-1)\) 再用减号；幸存 \(v_*\) 此时仍须为单位。故其为已删该空间点、另有 \(1/(p-1)\) 的常数补偿，可由上述缺素的 \(\Psi\) 重付，不能把均值误作零。正常双表中也可直接保完整平均，核的 \(\ell^\infty\) 再多 \(O(1/p)\) 而已。

若 \({\rm ord}_p(\lambda)\ge L\)，同一物理伸缩的总绝对权 \(\ll1/L\)，由按该阶的剩余类合上列快衰包络；用 §2 的同一双纤维给 \(H^2/(SL)\)。低阶真素仅 \(O(L^2 A^{o(1)})\) 个：它们整除 \(\prod_{1\le j\le L}|\alpha^j-\beta^j|\)，这些数均非零，合取对数 \(\ll L^2\log A\)。在正常支按实际行数及 \(S^2\) 点态，低阶素相对 \(\ll L^2/{\rm sc}(p)\)；不以内谱依行选其它截断。

对需归零的所选共享素，固定 j 与原真 \(g,d\) 时，其真非零整数载体在 \(j>0\) 为
\(\beta^j A g+\alpha^j s_p d\)，在 \(j<0\) 交换 \(\alpha,\beta,|j|\)。当 \(j\ne0\) 它绝不字面为零，因为 \(\alpha,\beta>Ag\) 且互异；j=0 的原字面零仍照上稿。每一载体只能有 \(O(1+|j|)\) 个与 p 同尺度的真素因子，这是按整数对数所得，**不将指数大整数的除数数偷称为 \(A^{o(1)}\)**。故在已固定真移动素时，原所需 \(\Psi\) 只有当该共享点真需归零才损一份 \(O(L)\)，因 \(\sum_j(1+|j|)|a_j|\ll L\)。j 可先截 \(L A^\tau\)，高固定阶余尾任意负幂；另一共享素、所有移动条件照旧。对长人工 \(d_*\ne0\) 真整数载体同样非零、同样 \(O(1+|j|)\)，\(d_*\) 多项式大小。缺素补及原非主均值的同窗子列也按真 \(P/L_\ell\) 重新付。

这一步不能沿用旧粗角点 \(-.006255\) 抵去 .00705。用该真比较原角色 \(B\ge R,\ RB\asymp S\)，故 \(b_*=\log_A B\ge\sigma/2+o(1)\)。最坏为没有额外重复分母、两个移动外短标记都出现的分支，此时
\[
 f+4h-\nu-\sigma-b_*+.040
 \ \le\ f+4h-\nu-\tfrac32\sigma+.040
 \ \le -.007517 .                                                    \tag{6}
\]
在 \(j_0\in[.166050,.166531],\
\nu\in[.275278,.275298],\ \pi\in[.499572,.499592],\
\eta\in[.061686,.061706]\) 的保守 16 角，
\(\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta\)；
仿射最大在 \((.275298,.499592,.061706,.166050)\)，该点 \(b_*\ge.166771\)。两移动均在 \(Z\) 时原 \(-.036054\)，或有多余真素分母抵 \(W^6\)，均远小。即使一端整零或真实主角色补亦非 (6) 最坏。故一份确定性 \(L\) 后，奇点仍 \(-.007517+.00705=-.000467\)，正常 \(.006734-.00705=-.000316\)，软损后可保 \(-.0002\)。这给对**每个既定有理 \(\alpha/\beta\)** 的本原全长证据；并不将连续圆周上的 \(\chi(\alpha/\beta)\) 与任一本地加法斜率或任意给定原根指标混为一谈。

---

## 三素：原有理几何的完整四矩与高共振

### 真实三素有理几何的乘法四矩：无须再按任何一条局部坐标切段

先在同一真短 \(b'=b+a,\ 1\le a<D=A^{.008}\) 的**原完整物理**比较证明，再说明已筛普通四外素输出的等价中心化版本。\(u\sim N,r\sim R,b,b'\sim B\) 为相应真外素，\(S=RB,\ C=NS,\ J=urbb'\sim J_*=CB,\ X_1=N^2S,\ PF=N,\ \mathfrak D=DX_1S^4\)。\(d=u-g\ell\asymp N\) 保自己的原实窗、\(g\le F_1\lesssim F,\ \ell\asymp P,\ g<u,\ (g,d)=(g,u)=1\)。固定这四外素，在整个乘法单位群 \(V_J=(\mathbb Z/J)^\times\) 上记
\[
 Q_J(\chi)=\sum_{g,\ell:\ (d,J)=1}
    G(g)W_{u,g}(\ell/P)\,\chi(d\bar g),\qquad
           {\mathscr H}_J=\{\chi:\ |Q_J(\chi)|\ge A^{.2260}\}.
                                                                    \tag{1}
\]
使用的是自己真实 \(W_{u,g}(t)=W_\ell(t)W_d((u-gPt)/N)\) 及 \(G(g)\)，亦可留另一原以绝对值有界的行筛（如 \(d\nmid A\)）。本页真正估的是包含全部四素普通长方向的**整个高几何响应集合** \(\mathscr H_J\)，不要求任何 χ 指标短、不要求 \(\chi(2)\) 近 1，也不保证每 J 有本原角色落入它。低响应的大量普通角色仍未证明，不能把逐行几何的四矩当原目标已经过线。

#### 1. 固定每个真水平，积分几何下四次相等恰为有理数相等

有真正统一的
\[
      \sum_{\chi\in\widehat V_J} |Q_J(\chi)|^4
                            \lesssim \varphi(J) N^2 .                \tag{2}
\]
不依四外素的平均来去掉分母。证明：将 g 分 \([G_1,2G_1]\) 倍段，以四范数三角合，软损仅对数；对给定段，乘法正交给四份带真 \((d_i,J)=1\) 的合同
\[
    (g_1g_2)(d_3d_4)\equiv (g_3g_4)(d_1d_2)\pmod J .
\]
两侧绝对高度 \(\ll(FN)^2\ll J\) 有严格幂差：保守 \(2(.047562+.275298)=.645720\)，而 \(\log_A J\ge .275278+.333041+.166050=.774369\)。故为**真正整数等式**。在正计数中可取各实权模并放宽部分原窗；这一步不需要给原复权造素数分布模型。

固定第一、二行，最低项有理数为 \(a/b=(g_1g_2)/(d_1d_2)\)，置
\[
 k=(g_1g_2,d_1d_2)=(g_1,d_2)(g_2,d_1),\qquad
                             a=g_1g_2/k .
\]
最后的等式用每一行 \((g_i,d_i)=1\)，可逐素核。当第三、四行给出同值，\(g_3g_4=a t,\ d_3d_4=b t\) 某正整数 t；四个 g 都在同一倍段，故 \(t\ll k\)。每个 t 的两份乘积分解至多多项式大小整数的除数重数，各 \(d_i,g_i\) 也唯一决定 \(\ell_i=(u-d_i)/g_i\)。因此为每个首对最多 \(k A^{o(1)}\) 后继，不是默认原 g 与另一行 d 天然互素。固定 \(g_1,g_2\)，实际
\[
 \sum_{\ell_2\asymp P}(g_1,u-g_2\ell_2)
 \le\sum_{m\mid g_1}m\,\#\{\ell_2\asymp P:g_2\ell_2=u(m)\}
                 \lesssim P\tau(g_1).
\]
若 \((m,g_2)>1\) 无解，因 \(m,g_2<u\) 而 u 真素；否则一类，且 \(m\le F_1\ll P\)，\(1+P/m\lesssim P/m\)。另一交叉 gcd 含独立真实 \(\ell_1\)，同样上界。这里两份独立是四矩两条**不同求和行**的两个原变量，不将同一行上的两种真素条件当概率乘积。故所有首对的 k 之和仅 \(\lesssim G_1^2P^2\)，\(G_1P\lesssim N\)。证得 (2)，没有粗用全 \(F N\) 个不满足 \(\ell=(u-d)/g\) 的分数。特别
\[
   {1\over\varphi(J)}\sum_{\chi\in\mathscr H_J}|Q_J(\chi)|^2
                            \lesssim N^2 A^{-.4520}.                 \tag{3}
\]

#### 2. 先说原完整物理高带：不用中心化，也不需要额外的五个差门

从 tshift_* 共同起始的真 \(u,r,b,b'\) 比较、两真半素时钟的平滑高 \(\kappa/L\) 及八内素异起步，取**尚未另施**实差、u/r/b/整圈差、六外斜率等两表间投影的完整非零移位有号交。独立辅助颜色准确检测八异，固定后两侧各是真两钟、不必同色。若原书写在这里还带 \((d\ell,L L')=1\)，其与带有任一指定内素整除行的整交之差已在 tshift §3 的真实物理绝对付款；这里用无该附加筛的完整充分比较，不将行相关的它移入真 \(\gamma\)。固定真外四元组，在 V_J 上定义
\[
 H(v)=T(c,A\bar v)\overline{T'(c',A\bar v)},\qquad
 \widehat H(\chi)=\frac{1}{\varphi(J)}
                \sum_{v\in V_J}H(v)\overline{\chi(v)} .
\]
每个 \(A\bar v\) 在两物理模 c,c′ 的**每个坐标**真单位；无须删去原表的空间零点。完整有号项准确是
\(\sum_{u,r,b,b'} w_{\rm ext}\sum_{\chi}\widehat H(\chi)Q_J(\chi)\)，\(w_{\rm ext}\) 含原两端零延拓、实光滑边窗、真实 Fejér 权等有界系数。此处未要求结合新 \((n,J)=1\) 解读未筛掉的 z；这是在真正原物理式上直接普通乘法展开。

沿 shortnout §2，真实两钟非零点 \(|T'|\lesssim S^2\)，单位及所有非零导子谱表的总能量 \(\sum_{c,x\ne0}|T(c,x)|^2\lesssim C^2\Sigma,\ \Sigma=S^2H^2\)。固定 c 及一个第一端单位 x，整 \(v(J)\) 至多 \(O(B)\) 个升举；每 c 至多 \(O(D)\) 个 b′。故
\[
 \sum_{u,r,b,b'}\sum_{v\in V_J}|H(v)|^2
                           \lesssim D B S^4 C^2\Sigma.
\]
真实四元组至多 \(O(CD)\) 个。将 (3) 与乘法 Parseval 在同一 Cauchy 中合，整个 \(\mathscr H_J\) 的幅度**平方**除 \(\mathfrak D^2\) 不超
\[
 \frac{(C D N^2 A^{-.4520})(D B S^4 C^2\Sigma)}
                              {(D X_1S^4)^2}
             =\frac{N B H^2}{S}\,A^{-.4520}
             \ \le\ A^{-.002476+o(1)} .                             \tag{4}
\]
用了 \(\log_A N\le.275298,\ b_*\le.167492,\ 2h-\sigma\le.006734\)。归一 \(\varphi(J)\) 是同一完整角色 Plancherel 的分母，不因四真素分解多出 J 或 \(\sqrt J\)。开方可留 \(-.0011\)。在这个 **raw** 版本，任再限一个真实角色子集，或乘任意 \(|L_J(\chi)|\le1\) 的角色权，均未改变 (3)–(4)；不能因此对依 \(g,\ell\) 的谱子集声称同样结论。

#### 3. 普通变换在已筛差的真比较：必须先处理整个空间尖峰，才对高响应截角色

另一种使用法接 ellkloo 系列真正 \((Az,J)=1\) 的原五远、六长、r 非碰撞、全部普通 n **全长**。在这些真门内，去任一当地输出主角色已按 ellkloo_mellin §5 将整条真实子部支付。在余下四个输出角色都非主时，额外 n 单位自动；对每一当地原 n 角色，逆加性 Fourier 给物理单位群的**共轭**角色，正如 ellkloo_mellin (2),(3)。因此在解开原五差及六短标记的每组既定 Fourier/容斥模式，原式恰是
\[
              \sum_{\chi\in\widehat V_J}
                    L_J(\chi)\widehat H_{\rm raw}(\chi)Q_J(\chi),
 \quad H_{\rm raw}(v)=
 T_{I_1}(c,A\bar v+\mathbf s)
      \overline{T_{I_2}(c',A\bar v+\mathbf s)} .                    \tag{5}
\]
\(L_J\) 包含四个物理非主门和在 n 空间指定的已证局部 Mellin 窗（按共轭读回），而 \(\mathbf s\) 是旧共同加法/圆周移。由真共同窗口得到的行外模式系数和实模式包络照旧。此时 \(A/v+\mathbf s\) 即便 \(v\) 是单位也可能整点为零；**不能**径对 \(H_{\rm raw}\) 沿用 §2 的能量。

在**尚未用 (1) 切 χ 的完整** (5) 上，按旧稿把两端改为先删全空间零、后作短标记的 \(T_{I_i}^0\)，即 \(H^0(v)=T_{I_1}^0(c,A\bar v+\mathbf s)\overline{T_{I_2}^0(c',A\bar v+\mathbf s)}\)。确切误差是
\(\sum_{g,\ell}G W\,{\cal P}_L(H_{\rm raw}-H^0)(d/g)\)，其中 \({\cal P}_L\) 是物理单位群上乘子 \(L_J(\chi)\)。说明可同时保的门如下。

* 无额外 Mellin 窗、或保两个移动角色的既定连续段/补、mellindiff 的一个真实指标差窗/补：展开后均是固定 \(b,b'\) 再读的两个单位乘法伸缩，系数共同谐和可和。未选当地非主门是物理单位群的恒等减均匀平均，不是把恒等当成全非主。移动均值同样可按所有移动单位伸缩的正规化平均。
* 在共享 u/r 处若是均匀均值，对需要归零的未标记共享坐标，固定真实 \(g,d\) 后最多一 t 可使 \(t^{-1}Ag/d+s_e=0(e)\)；付 \(1/(e-1)\) 并从 Z 删去这一个要求，若不要求则付 1。两端同素不双计。故其与恒等的所有交仍是 sharedmellin §3 的同一有效缺素分母。可再保该稿预选适当生成元后的两个确定共享连续角色段/补，按其 (4) 已选的总正包络；或依照该稿 §4 改取**一个**指定有理 \(\alpha/\beta\) 的光滑窗/补，仍用其真实伸缩与严格 \(-.007517+.00705\) 的六短标记角。后一均匀均值也可直接按上述唯一 t 正计，毋须对空间已删的 \(H^0\) 谬用原谱的 Ramanujan 常数。这两种共享选择不混成旧稿未证的双指定有理窗。
* 对这些伸缩的 \(\mathcal P_L(H_{\rm raw}-H^0)\)，至少一端整零，原单、双端的 \(\Psi(Z)\) 行数、每份短标记唯一空间模式及 \(d\mid A\) 真实载体补偿正是 ellkloo_mellin §§2–3、sharedmellin §§3–4；原重标/实际 \(d\ell\) 掩膜依 ellkloo §1 在变换之前的整有号比较已处理，不当作任意角色子表的结论。故这一**整总量**差确切低阶，只有在此后才得到 (5) 换 \(H^0\) 的等价充分余项。

对 \(H^0\) 用 shortnout §2 真非零物理能量，任一固定模式仍
\(\sum_{\rm rows,v}|H^0(v)|^2\lesssim D B S^4 C^2\Sigma\)。共同模式疏筛的 \(\ell^1\) 包络在最终幅度合回。于是在这个**等价中心化的全普通 n 表达**中，(3)–(4) 对 \(\mathscr H_J\) 及上述 \(L_J\) 乃至其任意再选的有界角色乘子成立；除几何高响应后，充分待证的是同一表中 \(|Q_J(\chi)|<A^{.2260}\) 的真实密集剩余。未证明先在 (5) 的原未中心化表示上按未知高响应切开仍能逐个支付其空间均值；也没有在该截角后任意挖掉一个 n 实段，短实 n 投影不与整个单位群角色分解对角化。本页是对真实有理几何的四矩及一整高共振包，不是整普通 n 或 31.16 的闭合。

---

## 三素：同一真除数列的大筛与宽平移下的整段高低响应

### 三素真两移动位置：共同整数除数列的大筛，及原四真角色在典型几何尺度以外的整组付款

在原 PQR 的完整两钟线量重新选择 Fejér 尺度。这里不先附实差、六斜率、r 碰撞或已挖 n 段。这是 tshift_geomquartic §2 的 **raw** 比较；同一真实两钟有符号顶滤和八内素互异全部保留，非猜测各角色逐项小。核心新的估计是即使整个共同模 \(M=ur\) 的空间点完全固定，真双钟在一簇不同移动素数上的**非主角二范数**仍有幂收益。以下 \(\lesssim\) 含任意小固定软损及有界着色损。

#### 1. 同一母量可另选宽的 b 平移；不能挪用有号旧洞

沿 semiclock/ellkloo §1，只在已去两真单中心的完整非负母量扩行，保真外 \(u\sim N,r\sim R,b\sim B\) 的色与窗，\(S=RB,\ C=NS,\ M=ur,\ c=M b,\ V=S/H,\ PF=N,\ X_1=N^2S\)。真实几何行 \(d=u-g\ell\asymp N,\ g\le F,\ \ell\asymp P,\ (d,urb)=1\)，原有界实帽可用该文的原正帽。真实 \(A\) 在外素处单位，内八色与外素色不交，\(g\) 小于每个外素。每个固定 \(u,r,g,\ell\) 的 b 轴按原整数窗、原真素色及 \((d,b)=1\) 零延拓。任选
\[
             D=\lfloor A^{.008}\rfloor\quad\hbox{或}\quad
             D=\lfloor A^{.157}\rfloor,\qquad D\ll B.                 \tag{1}
\]
整窗平移平均后外联支 \(O(B+D)=O(B)\)；同时合实际其余原行，得到 tshift (2) 的同一前系数 \(O(X_1/D)\)，括号预算 \(\mathfrak D=D X_1S^4\)。对角由原真样本射入 \(c,x\) 和原稀双钟大筛相对 \(\lesssim (H^2/S+H^3/N^2)/D\)，两种 D 均过。重复内素、原内素整除 \(d\ell\) 的误差在该**整比较**实际非零点，每对行由 tshift §3 的明确单素列 \(H\) 及其它三钟 \(S\) 得 \(H/S\)；沿原着色八槽挑八异真顶跨项。此前在母量支付真低 \(\kappa/L\) 的完备正平方亦不依 D。余下 \(b'=b+a,\ 1\le a<D\) 真不同素、两边均在原窗，Fejér 真权 \(1-a/D\)、其余实际外帽保留。没有将窄 D 的已筛有号补项直接拿作宽 D 的结论。

记 \(J=urb b'\sim C B\)，每个真实 \((u,r,b,b')\) 的 \(Q_J(\chi)=\sum_{g,\ell}w(g,\ell)\chi(d/g)\) 如 geomquartic (1)，原 \(w\) 可含任意已知有界的真行门。对 \(\alpha=(L,\kappa)\) 真系数 \(\gamma_\alpha\)、\(\Sigma=S^2H^2\) 写
\[
 T(c,X)=\sum_\alpha\gamma_\alpha e_c(\kappa X\bar L),\qquad
 H_J(v)=T(c,A/v)\overline{T'(c',A/v)},\qquad
 \widehat H_J(\chi)=\varphi(J)^{-1}\sum_{v(J)^*}H_J(v)\bar\chi(v).
\]
原跨项确为外行有界权乘 \(\sum_{\chi(J)}\widehat H_J(\chi)Q_J(\chi)\)。两端 \(\gamma,\gamma'\) 可不同，但各真色的两单钟均保真实光滑帽。没有额外任意截过 \(j\) 或 \(\kappa\) 的散表。

#### 2. 定整个共享空间点；取 b 纤维上的非零加性频率，不是把两个移动素数取成一个模

固定真 \(M=ur\)、原共享位置 \(x=x_M\in(\mathbb Z/M)^*\) 并取 \(0\le x<M\)。令 \(X\bmod Mb\) 在共享处为 x，移动处为 \(x_b\)。单钟的真实物理表示（tshift (4)）是
\[
 U_b(x,x_b;\theta)=
 H\sum_{p,q,w}\beta_p\gamma_q
 \phi_{pq}\big((w+X/(Mb)+\theta)/V\big)
                 D_p(X+M b w)D_q(X+M b w),\qquad
 D_p(n)={\bf1}_{p\mid n}-1/p .
\]
选 \(X=x+M z_b,\ 0\le z_b<b,\ z_b=(x_b-x)\bar M\bmod b\)，改选 X 的代表仅重编号全部 w。令 \(z=z_b+bw\)，则整数载体**恰**是 \(x+Mz\)，实帽的自变量为 \((z+x/M+b\theta)/(bV)\)。因 \(x\) 为单位，每个 \(x+Mz\ne0\)。每个实顶滤 \(1-\chi((\kappa/L)/\lambda_0)\) 的共同实平移 \(\theta\) 筛在 \(|\theta|\le H A^{.0006+\tau}\) 以外的尾任意阶（\(\lambda_0=A^{-.0006}/H\)；两表可取不同模式）。对任何长度 \(O(D)\) 的真实 b 簇、中心 \(b_0\sim B\)，
\[
 |\theta|D\ll BV,\quad |z+b_0\theta+x/M|\lesssim BV A^\tau .
                                                                    \tag{2}
\]
最坏 \(.157+.170138+.0006=.327738<.166050+.163404=.329454\)。可取任意充分小 \(\tau\)，Schwartz 各尾由原多项式粗界付掉。这个限制正是不能随意加既往尖锐实差高频的原因。

具体分离 \(\phi_s(y)=\widehat\psi(-(S/s)y)\)：在 \(s/S\) 的固定紧区间及 \(Z=(z+b_0\theta+x/M)/(BV)\) 上作实 Fourier，系数可依 \(b/B,(b-b_0)\theta/(BV)\) 且由同一可积包络控制，因为后者在固定区间，前者有正下界，帽及各导数对 Z 是一致 Schwartz。亦可先按整数格切 Z、用任意阶可和的尾。每个模式下所得一条有效区间 \(I\) 长 \(\lesssim BV A^\tau\)（中心可远，但所有载体多项式大），和一条**对簇内所有 b 共同**的原除数序列
\[
 a_z=\rho_z\sum_{p,q\ {\rm 原色}}\beta_p\gamma_q\,\rho_{pq}
                      D_p(x+Mz)D_q(x+Mz),\quad z\in I,\qquad
               \sum_{z\in I}|a_z|^2\lesssim BV A^{O(\tau)}.          \tag{3}
\]
\(\rho_z,\rho_s\) 只是可分离的模一或有界因子。每个非零 \(x+Mz\) 的真素除数仅 \(A^{o(1)}\) 个，其余 \(1/p,1/q\) 的绝对和为软损；故 \(|a_z|\lesssim1\)，得的是 **(3) 的真短二能量** 而非所有 b 各造一条长向量。原色已保证 \((s,Mb)=1\)，不依 b 新删内素。对本模式 \(U_b=H\sum_{z=z_b(b)}a_z\) 乘一个随 b 的一致有界系数；全模式在下述平方根范数三角合回。

令 \(\mu_b=b^{-1}\sum_{x_b(b)}U_b(x,x_b)\)。\(x_b\leftrightarrow z_b\) 是双射，减均值仅剔除该钟的 b-加性零模。对不同真素 b 及 \(0<k<b\) 的真正分数 \(k/b\)，间距 \(\gg1/B^2\)，一般区间上经典加性大筛（任意平移 I 相位不影响）给
\[
 \begin{split}
 \sum_{b\in{\rm 簇}}\frac1b\sum_{x_b(b)}
             |U_b-\mu_b|^2
 &\lesssim \frac{H^2}{B^2}
       \sum_{b\in{\rm 簇}}\sum_{0<k<b}
          \big|\sum_{z\in I}a_z e(kz/b)\big|^2\\
 &\lesssim \frac{H^2}{B^2}(B^2+BV)BV\ \lesssim B S H .            \tag{4}
 \end{split}
\]
此处 \(V<B\) 有固定余量。每 b 的 \(1/b^2\) 是完整加性 Parseval 和外面已经写明的 \(1/b\) 各一份。允许任意子簇真素、两端自己的颜色与帽；绝非在两个不同模的 \(k,k'\) 间人为匹配。

#### 3. 真双钟的乘法非主投影及四真角色面积

在对应 \(\theta\) 模式内 \(T_b=U_{1,b}\overline{U_{2,b}}\)（顶滤在可积测度内合回）。全 \(x_b\) 上每真钟点态 \(\lesssim S\)：因每个非零载体的内列绝对和有界，只合 \(O(V)\) 个 w，所以 \(|\mu_{i,b}|\lesssim S\)。在固定共享 \(v_M\) 时取 \(x=A/v_M\)，令 \(P_b^\perp\) 表示对真实乘法变量 \(v_b\in\mathbb F_b^*\) 的恒等减单位均值。它不是在 j 自变量上删主角色。但它在 \(L^2(v_b^*)\) 的残差小于减**任何**常数的残差；取常数 \(\mu_{1,b}\bar\mu_{2,b}\)，写出两单钟差的乘积展开/三角，而 \(v_b\mapsto x_b=A/v_b\) 遍历全 b 单位。由 (4)
\[
 \boxed{\ \sum_{b\in{\rm 簇}}\frac1b\sum_{v_b^*}
   |P_b^\perp T(Mb,A/v)|^2\lesssim B S^3 H\ }.                     \tag{5}
\]
此界对每个真共享单位 \(v_M\) 一致。另一端不要求 \(P_b^\perp\)，仍有真全单位总能量 \(\sum_{u,r,b,v_M,v_b}|T(c,A/v)|^2\lesssim C^2\Sigma\)；若也投影，正范数只收缩。两端 b、b′ 的乘法变量在完整 \(v(J)\) 能量中独立，唯 \(v_M\) **共用**。因而只要至少一个移动输出角色非主，在 (5) 所对应一端可换 \(P^\perp\) 不改该真实 \(\widehat H_J(\chi)\)；固定另一端的 b 后，所选 \(b'\) 仅一个 \(O(D)\) 的簇。先对 \(v_{b'}\)、真 b′ 用 (5)，乘回 b′ 尺度 \(B\)，再合原等位 \(v_M,v_b,c\)。交换端同理，先按第一动角是否非主分不交两类（另一端主投影亦可只在截角前用粗能量）。于是每类在整个角色空间可用替代表的真正能量
\[
 \sum_{u,r,b,b',v(J)^*}|H_{\perp}(v)|^2
    \lesssim B^2 S^3 H C^2\Sigma
   = D B S^4 C^2\Sigma\,\frac{B}{D V}.                               \tag{6}
\]
旧完整点态给 \(\min(1,B/(DV))\)。与先将双钟各自点态 \(S^2\) 放大不同，(6) 用了一端在非零 b 加性大筛里的实际有号起伏；这对低 \(|Q|\) 的大量普通角色同样有效。

两动角色均主的**整个**真实子部单独付。其实对任意**固定** \(\psi_b,\psi_{b'}\)，共同 \(M=ur>FN\) 的乘法正交、\((g,d)=1\) 给
\[
 \frac1{\varphi(M)}\sum_{\chi_M}|Q_J(\chi_M,\psi_b,\psi_{b'})|^2
       \lesssim N .                                                  \tag{7}
\]
给定 \(d/g\bmod M\) 只有一对既约真实 \(d,g\) 及 \(\ell=(u-d)/g\)，模一的移动角色绝不影响这一步。两主时除整个 \(\varphi(J)\) 即 \(O(N/B^2)\)，用旧完整 \(D B S^4 C^2\Sigma\) 能量及 \(O(CD)\) 个外四元组，在 \(\mathfrak D^2\) 后成本 \(H^2/(SB)\ll A^{-.15}\)。内外任意额外有限角色选择不损这个绝对的 Cauchy。

#### 4. 新的真正低/高响应，及随真双钟选的二维散图

geomquartic (2) 的**每个** \(J\) 精确四矩 \(\varphi(J)N^2\) 不依 b′ 的短窗宽度，因 \((FN)^2\ll J\) 且实际每一 \(\ell\) 的交叉 gcd 平均仍为除数损。依 (6)，对任意建立在真实角色上的再截（模长 \(\le1\)），高 \(|Q_J|\ge Y_+\)、低 \(|Q_J|\le Y_-\) 两不交部幅度**平方**除 \(\mathfrak D^2\) 各为
\[
 \lesssim \frac{B}{D V}\frac{B H^2}{S}
       \begin{cases} N/Y_+^2 &(\text{高}),\\ Y_-^2/N &(\text{低}).\end{cases}       \tag{8}
\]
前者用每行 \(\varphi(J)^{-1}\sum_{\rm 高}|Q|^2\lesssim N^2/Y_+^2\)，后者至多 \(Y_-^2\)；两个 Parseval 中的同一 \(\varphi(J)\) 抵消。双动主角可整付，亦可切同样高低。令 \(K_D=(B/(DV))(BH^2/S)\)。原 16 角保守给 \(b_*\le.167492,\ \log_A V\ge.163404,\ 2h-\sigma\le.006734,\ \nu\in[.275278,.275298]\)。因此
\[
\begin{array}{c|c|c|c|c}
 \log_A D &\log_A K_D\ \le&\log_A Y_-&\log_A Y_+&
     \text{低、高相对平方指数上界}\\\hline
 .008 & .170314& .0515& .2235&-.001964,\ -.001388\\
 .157 & .021314& .1260& .1490&-.001964,\ -.001388
\end{array}                                                         \tag{9}
\]
开方可统一保 \(-.0006\)。宽尺度**另一次原正比较**内，在所有四真角色上，仅剩 \(A^{.1260}<|Q_J(\chi)|<A^{.1490}\)，其中含有通常的 \(N^{1/2}\) 真中段，不称整个低响应密集区已付。

另外任意每真四元组选的二动角色散集 \(E\subset\widehat{\mathbb F_b^*}\times\widehat{\mathbb F_{b'}^*}\)，若 \(|E|\le B^2 A^{-.0230}\)，可在宽 D 的**同一**完整中段或全段去掉它上全部真实 \(\chi_M\)。不要求行列度、生成元连续性或没有大个别轴，可按实有的 \(\widehat H_J\) 选择边，但不可给逐 \(g,\ell\) 的非共同乘子。确由 (7) 合 \((\psi_b,\psi_{b'})\in E\)，除 \(\varphi(J)\) 后是 \(\lesssim N |E|/B^2\)，配 (6) 给幅度平方 \(\le K_D |E|/B^2\le A^{-.001686+o(1)}\)。对于**整个四角色空间**内、可依 \(\chi_M\) 任挑的散集，用 (2) 的四矩 Cauchy 得 \(K_D (|E_{\rm all}|/\varphi(J))^{1/2}\)：宽 D 取占比 \(A^{-.045}\) 也有负幂。故真内表可按其峰自行选，但大多数通常大小的真实 \(\widehat H_J Q_J\) 仍须有号相消。本结果不宣称旧五差/六斜率或固定实 n 洞与此金字塔式条件能量共存，不将新尺度的付项暗加到旧窄 Fejér 的等号中。

---

## 第一盒：真实有理双线的短高度族

### 任意非零 p 斜率的原双 g 进程；两个分母均可变的真 CRT 矩形支付

在 (411′) 的同一真三坐标上。这一页有两个层次：§1 对**所有** \(\theta(p)^*,m,m'(w)^*\) 给原核的进程点态界；§§2–3 另在 \(\theta=a/b(p),\ m=(a/b)m'(w)\) 的实际 CRT 子族上支付原合模预算。前者并不单独支付所有 \(m,m'\)。

#### 1. 无需 w 同斜率的统一 p 投影界

给定真 \(\theta\in\mathbb F_p^*\)。指数 p 的二维格 \(\{(a,b):a=\theta b(p)\}\) 在边长 \(O(\sqrt p)\) 的原点方盒有非零整数点；可用二维 Minkowski 或抽屉。两坐标皆非零且小于 p，约去公因子不改变命中。取任意这样一个有向本原代表，\(T=\max(|a|,|b|)\lesssim\sqrt p\)；也可取其中最短者。若另知有本原同余代表且 \(T\ll D/G^2\)，以下证明也适用该代表，无须它最短。

真 j 行的 \(b j'-a j=k p\)，\(|k|\lesssim T D/p\)。每个整数 k 在 \(|j|,|j'|\lesssim D\) 的解沿
\[
 j=j_0+b n,\qquad j'=j'_0+a n,\qquad n\in I_k,\quad
             |I_k|\lesssim 1+D/T .
\]
平行线的方向来自 \((a,b)=1\)；选定一条线上的真代表，使 \(I_k\) 内的归一 \(j/D,j'/D\) 有界。原 b 系数记 \(B(j)=b_{u,c}(j)\)，免与分母 b 混淆。对任一原步 \(e=a\) 或 b、相应移位 \(j_*\)，沿这条线的真实二范数有
\[
 \sum_{n\in I_k}|B(j_*+e n)|^2
         \lesssim (D/T+G^2)/G .                                   \tag{429′}
\]
先在非负二矩放开 p,w 单位及不规则支持；在仍有 \(|j_*+en|\lesssim D\) 的公共整数区间内，将各 \(\widehat w_1((j_*+en)N/(gc))\) 按 \(g/G\) 作光滑 Fourier 分离。各模式系数可依 n，但对 n 一致快衰；对固定模式在输出 n 的二范数取这个一致包络，再合模式，不能把实帽硬认作不依 n。原位移相位 \(e_g(j_*\bar u)\) 及原 g 尖截留作输入系数。模频 \(e\bar u_g/g\) 约分后的既约分母是 \(g/(g,e)\)；两不同既约频距离 \(\gg G^{-2}\)。同一个频的每个 g 等于该共同分母乘 \((g,e)\)，因而至多 \(\tau(|e|)\) 个 g，包含频率零的 \(g\mid e\) 情形。对每簇取 Cauchy 后输入平方总和 \(\lesssim G^{-1}\tau(|e|)\)，标准加性大筛对长度 \(O(1+D/T)\) 的任意平移整数窗即 (429′)。在共同 n 实变量中，帽尺度至少 \(D/|e|\ge D/T\)；上面的实模式不需要跨真实类外另借均方。(429′) 是从有号原 g 后所得的正二矩，并非把 \(|B_j|\) 当作常数权。原整 Schwartz 尾仍以稍大有效 D 窗和预定小幂处理。

最坏也有 \(\log_A(D/\sqrt p)\ge .246975-.260050/2=.116950>
2(.047760)=.095520\)，故 \(T\lesssim\sqrt p\) 时 \(D/T\gg G^2\) 有固定幂。两进程的 Cauchy 与真实 Kl 的 Weil 常数给每条 k 线 \(O(R/T)\)，合 k 后
\[
  |K_c(\theta;m,m')|\ \lesssim\
   \sum_{j'=\theta j(p)} |B(j) B(j')|
     \ \lesssim\ R\,(T^{-1}+D/p).                                 \tag{430′}
\]
第一不等式允许原 Kl 的绝对常数。此处不需 \(m/m'\equiv a/b(w)\)。高度 \(T\gg p/D\) 的普通 p 斜率得到共同 \(O(RD/p)\)；当 \(\theta=1,T=1\) 没有凭空索取 \(D/p\)，与 (405′),(420′) 一致。这是用于后续有号比较的点态输入，不是 (389′) 或其一般三坐标余项的整估计。

#### 2. 一般小有理数的真实非零 p 平移

这部分要求 \(\sigma=a/b\) 同时表示真 p 斜率和 w 输入比 \(m/m'\)。为免重复用 \(b>0,\ a\ne0,\ (a,b)=1\)。每个 k 的真实线同 §1。若 \(k\ne0\) 且 \(|k|<\min(\xi,u)\)，两 Kl 在 n 变量的局部仿射自变量为
\[
    a_0m(j_0+b n),\qquad a_0m'(j'_0+a n).
\]
在 \(\lambda\mid w\) 处斜率相同，但截距差等于非零真数
\(a_0m' (b j'_0-a j_0)/b=a_0m' k p/b\bmod\lambda\)（符号由先后次序定）。所以是两个不同的 PGL₂ 元，各单现。在整数高度范围下 \(a,b\) 都为 \(\lambda\) 单位。真实 w 单位门仅删除这两个线性式的当地零点，p 单位在原 \(|j|,|j'|\ll p\) 窗中如 (424′)。开两份 g 互反，n 扭转模 u 为 \(-b\bar g+a\bar g'\)，原公共实窗 \(D/T\) 的归一固定阶导数一致，因 \(|a|,b\le T\)。因此与 (424′) 同样的 FKM 完整普通相关及 Poisson 每个非零 k 给 \(O(\sqrt w)\)，且不要求 \(j'/j=\sigma\) 为实数等式。另一方面 (429′) 每线还给 \(O(R/T)\)（本页只在 \(T\lesssim\sqrt p\) 用这一项）。\(k=0\) 才是实际 \(j=d b,j'=da\)，用 (397′) 的 \(\sqrt w+R/T^2\)，也可用 (429′) 的 \(R/T\)。所以在 \(T D/p\ll\min(\xi,u)\) 时有
\[
 |K_c(a/b(p);(a/b)m',m')|\lesssim
 \min(R/T,\sqrt w+R/T^2)
       + (T D/p)\min(R/T,\sqrt w).                                  \tag{431′}
\]
非零 k 个数是 \(O(TD/p)\) 而非 \(O(1+TD/p)\)；当窗口过短，本项即空。这一区别使最短真有理类的 \(R/T^2\) 可保留。

#### 3. 真两轴共变与全尺寸原 W 整差

在 \(\max(|a|,b)\asymp T,\ \min(|a|,b)\asymp S,\ S\le T\) 的 dyad 至多 \(O(S T)\) 个真本原分数。用 \(K\cdot P_\theta^\perp N\) 的放置，**先在完整 θ 表减均值**，再作所选 CRT 点的掩膜；这样无需额外对每分数付不依 T 的 \(\overline K\)。在一固定 \(\sigma=a/b\) 上，真命中若
\(b W_2W'_1-a W_1W'_2\ne0\)，取 w 从第一真实非零差，固定 W₂ 后由 \(W'_2/Q'=(b/a)W_2/Q(w)\) 取 \(O(1+V/w)\) 个 W₂′，然后真第二非零差才予 p。若这个整数恰为零，不读 p，(427′) 的本原方向映射改为 \([r:r']\mapsto[a r:b r']\)；它仍为有理射影线的双射，配对的两 dyad 中至多 \(\min(Z^2,Z'^2)\) 个方向，故其固定分数成本仍 \(O(YR^4 V^2)\)。第三份 \(K\overline N\) 只有 w 指定比，从第一实差得 w 后合 \(O(H^2(1+V/w))\) 个 W₂,W₂′，此时只合 \(\sum_{p\asymp Y}1/(p-1)\)，无第二个 p 除数。因所列点的有理高度远低于 \(\sqrt c\)，不同既约分数不会是同一双 CRT 坐标。故 (427′) 的两个 W 代价均可沿用，合各点真实 \(|K|\) 的 **无均值附加项** 包络。以 R 为单位，每个 \(S,T\) 框的一个方便上界是
\[
 \min\left[
 S(1+TD/Y),\
        {\sqrt{W_0}\over R}ST(1+TD/Y)+S/T
       \right]A^{o(1)}.                                             \tag{432′}
\]
两项来自分别选用 (430′) 或 (431′) 较简便的一致上界，亦可逐 \(k=0,k\ne0\) 混用得更优。并集用不交 dyad，不对 (431′) 的 n 有号和任删点。

因此在包括任意 \(\Omega,\Lambda,M\) 的上述原四异远比较，以下额外实用范围均有统一负幂：
* **两边分子分母都可变：** \(1\le|a|,b\lesssim A^{.0185}\) 的全部既约有理数（不只整数与倒数）。用 (432′) 第二项、最坏 \(S=T=A^{.0185}\)，高平移项的总上指数
\(-.020345+3(.0185)+.175055+.247820-.259950-.199815=-.001735\)；
无平移的 \(\sqrt{W_0} ST/R\) 及 \(S/T\) 更小。这里原 \(\Omega\) 与第二真实整差的**上端不截断**。
* **较长整数轴：** \(1\le|n|\lesssim A^{.031}\) 的所有 \(n,1/n\)，用 (432′) 第一项、\(S\asymp1\)。最坏 \(-.020345+.031+.247820-.259950=-.001475\)。这是由 (429′) 进程真 g 平均推进的轴，比只取 \(|n|\lesssim L\) 宽；和 (428′) 的重叠点只计一次。
* **不对称矩形：** (432′) 任何一项的上指数严格小于 .020345 的整段都可付；必须仍有 \(T\lesssim\sqrt p,\ TD/p\ll\min(\xi,u)\) 以使用所述相应证明。

这两条明示范围均可保守留 .001 的原合模余量，因 (427′) 的第二个 W 代价原本比第一个更小。一般 \(m/m'\) 与 p 斜率没有这些真实小有理 CRT 共同表示时，只有 (430′) 的通用点态输入，不能据此把整个 (389′) 当成已估。

---

## 第一盒：真实短格的两次位移

### 一般 p 斜率的两坐标真实移位：任意两 Kl 输入均比原 b 密度省固定幂

仍记 \(K_c(\theta;m,m')\) 为 (411′) 真表，不假设 \(m/m'\) 有短 CRT 提升。写 \(p\asymp Y,\ w=\xi u,\ N_0=D^2/p,\ H_0=D^2/(pu)\)；\(N_0\) 不是原大轴 N。对每个 \(\theta(p)^*\)，记 \(T_\theta\) 为 \(\{(v,t)\in\mathbb Z^2:t=\theta v(p)\}\) 非零点的最小无穷范数。称斜率普通，如：
1. \(T_\theta\gtrsim D/\xi\)，阈值取一个固定正常数；
2. 不存在非零整数 \(v,t\)，\(|v|\lesssim D/u,\ |t|\lesssim D/\xi\)，使 \(\theta=\xi t/(u v)\bmod p\)，亦不存在其倒数。可在此处取足够大的固定伸缩，使以下移位差全部覆盖。

找短本原对及枚举非零 \(v,t\) 给每个 c 的不普通斜率数
\[
                 \lesssim (D/\xi)^2+D^2/w
                        \le A^{.195740+o(1)}.                       \tag{433′}
\]
这里 \(2(.247820-.149950)=.195740\)，另一项至多 .145875；\(p\ge A^{.259950-o(1)}\)。要用稍宽 \(A^\varepsilon\) 的光滑主窗时将相应斜率例外也略扩，仍保定幂密度。

**结论。** 对每个普通 \(\theta\) 及任意真实单位 \(m,m'\)（包括任一局部相同或不同），
\[
 |K_c(\theta;m,m')|\ \lesssim\ \frac{N_0}{G}\,A^{-.005191+o(1)}
         \asymp \frac{RD}{p}\,A^{-.005191+o(1)} .                   \tag{434′}
\]
这是在 (430′) 已有真实 g 密度 \(N_0/G\) 以外再获的有号幂省，不要求整数小斜率。它本身尚不是对全 W 配对的付款。

#### 1. 原 g 帽保为模 u 的有号表，空间窗口保持可分离

对 (411′) 的两份 \(b_j\) 先作原互反
\(e_g(j\bar u)=e_u(-j\bar g)e(j/(gu))\)。在 \(g/G,j/D\) 的归一变量作光滑分离，因 \(D\asymp Gu,\ c\asymp NR\)，实帽的统一固定阶导数有界。可将原 \(b\) 写为衰减可和的实模态，固定一项为 \(f_1(j/D)B_1(j)\)，其中
\[
 B_1(x)=\sum_{g\sim G} c_g g^{-1}e_u(-x\bar g),\qquad |c_g|\lesssim1,
\]
是真正 u 周期表；另一份同理，记 \(f_2,B_2\)。平滑 j 帽及各实模式的导数增长由足够高阶的系数衰减吸收，真正原 g 不被替换为任意模 u 权。\(f_i\) 可取固定紧主窗；整 Schwartz 补尾按 dyad 或原允许预定小幂处理，以下边界与各窗变大固定常数不变。通过 CRT，将 j 一侧上的 \({\rm Kl}_u\) 以及真实 u 单位门合到 \(B_1\) 中称 \(U_1(j)\)（带原单位伸缩），\(U_2(j')\) 同理含其共轭。剩 \(X_1(j),X_2(j')\) 为各自模 ξ 的归一 Kl 真函数乘其 ξ 单位门。两 \(U_i\) 是模 u 的周期函数；两 \(X_i\) 是模 ξ 的周期函数。原真 \(|j|,|j'|\lesssim D\ll p\)，唯一可能 p 非单位是双方均 0，已由 u、ξ 单位门置零。

从而每个实模式原和是
\[
 S=\sum_{x=(x_1,x_2)\in\Gamma}
      f_1(x_1/D)f_2(x_2/D)
        U_1(x_1) U_2(x_2) X_1(x_1)X_2(x_2),\qquad
             \Gamma=\{(x_1,x_2):x_2=\theta x_1(p)\}.               \tag{435′}
\]
普通 \(\theta\) 使 \(T=T_\theta\) 在 \(D/\xi\lesssim T\lesssim\sqrt p\) 内，且 \(T\gg p/D\)。沿 (429′) 的 \(O(TD/p)\) 条真线，每条 \(d\) 窗 \(O(D/T)\)，于是 \(\#(\Gamma\cap[-C D,C D]^2)\lesssim N_0\)，并有
\[
 \sum_{x\in\Gamma\cap[-C D,C D]^2}|U_i(x_i)|^2\lesssim N_0/G .
\]
对纯周期 \(B_i\) 应用 (429′) 时可写回
\(e_u(-x\bar g)=e_g(x\bar u)e(-x/(gu))\)，后者在这固定大盒中仍是有界导数实帽，故不同既约频分离与每频除数重数仍成立。对任一 \(|t|\lesssim D\) 的平移相同上界也成立：沿原线把 \(x_i+t\) 作输出移位即可。这里没有直接用 \(\|U_i\|_\infty\) 代替其真实二矩。

还须一个较粗的**真四矩**：在任意长度 \(O(D)\) 的整数区间有 \(\sum_x|U_i(x)|^4\lesssim D/G^2\)。事实上 \(D\gg u\) 可按完整 u 周期合；(288′) 的四矩证明对任意上述有界 \(c_g\) 仍适用，因 \(G^3\ll u\) 使 \(\bar g_1+\bar g_2=\bar g_3+\bar g_4(u)\) 强迫对应有理等号，组数 \(O(G^{2+o(1)})\)。\({\rm Kl}_u\) 的 Weil 常数不损幂。相应地，对一真移位 \(h\in\Gamma,\ |h|\lesssim D\)，在 (435′) 外扩盒内
\[
 \sum_{x\in\Gamma\cap[-C D,C D]^2}
       |U_2(x_2+h_2)U_2(x_2)|^2\lesssim D/G^2.                    \tag{436′}
\]
用两四矩 Cauchy；对每个 \(x_2\) 原 \(x_1\) 至多 O(1) 个，因为 \(D\ll p\)。这里**付的是 D，不是 \(N_0\)**；这一真实亏因在最后第四根计入。

#### 2. 两次不同坐标的 u 移位；所有非对角都是真的 ξ 普通

令 \({\mathscr H}_1=\{h\in\Gamma:u\mid h_1,\ \|h\|_\infty\le c_1D\}\)，\({\mathscr H}_2\) 则 \(u\mid h_2\)，\(c_1>0\) 固定足够小。两者都至少 \(\gg H_0\) 个。各自格指数 \(pu\)，在更小半盒的 \(O(pu)\) 个陪集中取点最多的一类，再减同一固定点便在原中心盒得 \(\gg D^2/(pu)\) 个互异移位；未假设该小盒必已含两个格基。数值 \(\log_A H_0\ge2(.246975)-.260050-.200060=.033840\)。

对 \({\mathscr H}_1\) 的不同 h,h′，记 \(\delta=h-h'\)，则 \(\xi\nmid\delta_1,\xi\nmid\delta_2\)。第一断言因 \(u\mid\delta_1,\ |\delta_1|\ll D<w\)，若 ξ 又整除即 \(\delta_1=0\)；p 格和 \(D<p\) 使另坐标亦 0。第二断言否则写 \(\delta_1=u v,\delta_2=\xi t\)，两数皆非零、在 (433′) 的真短范围，违背普通性。对 \({\mathscr H}_2\) 的不同 \(k,k'\)，\(\epsilon=k-k'\) 同样两坐标均为 ξ 单位，使用倒数例外。无需 \(\delta\ne\pm\epsilon\) 的额外假设。

利用 \(\Gamma\) 的平移，对每个 h 将 (435′) 求和变量整体换为 \(x+h\)，平均 \({\mathscr H}_1\)。因为 \(U_1(x_1+h_1)=U_1(x_1)\)，对整个 (435′) 取 Cauchy，第一份正平方由 §1 给 \(N_0/G\)。另一份展开两 h 的平均。若 \(h=h'\)，其和只剩有界 ξ 帽及 \(|U_2(x_2+h_2)|^2\)，成本 \(O(N_0/G)\)。若 \(h\ne h'\)，可平移消掉后一 h′，被估的和为
\[
  S_\delta=\sum_{x\in\Gamma} f_\delta(x)
      U_2(x_2+\delta_2)\overline{U_2(x_2)}
      \prod_{i=1,2}X_i(x_i+\delta_i)\overline{X_i(x_i)} .
\]
\(f_\delta\) 是两坐标各自原平滑帽与其实际平移的乘积；支只在较大固定盒，统一导数有界。第一 Cauchy 中只用该盒限制 \(U_1\) 的二范数；展开另一份时保留 \(f_\delta\) 不给原相位乘一个突然截断的盒指示。若采用原非紧尾则同一平滑主窗与尾分开。

对 \(S_\delta\) 用 \({\mathscr H}_2\) 同样整体换元；被提出的恰是模 u 周期的 \(U_2(x_2+\delta_2)\overline{U_2(x_2)}\)，其正平方为 (436′)。第二次平均中 \(k=k'\) 的成本只是原盒的真实格点数 \(O(N_0)\)。对于 \(k\ne k'\)，在两个 ξ 轴各得四个 Kl 的真实有号相关，平移集合
\(\{0,\delta_i,\epsilon_i,\delta_i+\epsilon_i\}\)。它在奇素数 ξ 上总有一元奇重：\(\delta_i,\epsilon_i\ne0\)；若两者相同或相反也只形成 \(1,2,1\) 型，仍有单现。由于 \(X_i\) 是单位伸缩 Kl₂（实自对偶），FKM Cor. 3.3 在每轴给出所有完整加性 Fourier 系数 \(O(\sqrt\xi)\)，含零频；至多四个真实 ξ 非单位点删除各只改常数。各轴的 m,m′ 不必彼此相异，因这一步算的是分属于两个坐标的两张完整 Fourier，未把它们合为同一四元组。

#### 3. 最后一份 ξ 双 Fourier 与全部归一

在第二次非对角中仅余 \(\Gamma\) 的真 p 关系及上述两轴 ξ 迹。平滑实帽仍是两轴乘积，若写成有限或连续共同模式则逐模后合。用 \(p^{-1}\sum_{\nu(p)}e_p(\nu(x_2-\theta x_1))\) 打开 p 格，再分别沿 \(x_i\) 模 ξ Poisson。单轴的上界是 \(O_B(D/\sqrt\xi)\) 乘一个距 \(\nu\xi\bmod p\) 为零、宽 \(P_0=p\xi/D\) 的任意高阶衰减帽，另一轴以 \(-\theta\nu\xi\) 代 \(\nu\xi\)；整 ξ 频的低窗以外尾有任意负幂。两帽共同主窗就是一张指数 p 的二维格，最短向量高度为 \(T_\theta\)（符号和互换等无影响）。中心盒 \(O(P_0)\) 内的点数
\[
 \lesssim 1+P_0^2/p+P_0/T_\theta\lesssim P_0^2/p .
\]
若有两独立格点用面积商，若无则一线点数按最短步长计；\(T_\theta\gtrsim D/\xi=p/P_0\) 及 \(p\xi^2/D^2\gg1\) 同时保证最后式。对稍长倍段按同一式与高阶衰减合，重合的 \(\nu=0\) 不丢。全双轴和至多
\(p^{-1}(D/\sqrt\xi)^2(P_0^2/p)\asymp \xi\)。

因此上述两个 Cauchy 和对角准确给
\[
 |S|^2\lesssim \frac{N_0}{G}
       \left\{\frac{N_0}{G|{\mathscr H}_1|}
       + \left[\frac{D}{G^2}
              \left(\frac{N_0}{|{\mathscr H}_2|}+\xi\right)\right]^{1/2}\right\}.
\]
开根并除 \(N_0/G\) 后的三项分别
\[
         H_0^{-1/2},\qquad (p^2u/D^3)^{1/4},\qquad
           (p^2\xi/D^3)^{1/4}.                                    \tag{437′}
\]
用全角点，第一项至多 \(A^{-.016920+o(1)}\)，后两项分别至多
\(A^{(2(.260050)+.200060-3(.246975))/4+o(1)}
=A^{-.00519125+o(1)}\) 及 \(A^{-.01769375+o(1)}\)。合所有原实模式，证 (434′)，可保守留 .005。例外斜率仍可用 (430′)，但不把其稀疏性自动乘给 W 表。四异大 Ω 的全部实际 W/θ 耦合没有由一个逐 θ 核界直接支付。

---

## 第一盒：全斜率的真实符号节省，仍未达到原预算

### 真实普通与例外 θ 一起回原 W 表：整个四异远交叉先合 j 确有幂级相消

沿 (389′),(411′)，完整 θ 及原 j 窗，真有号余件（先作用 \(P_\theta^\perp K\)，后按 W 行求和）是
\(\sum_{c,v}d_v(P_\theta^\perp K_c)(\rho(v)_p;m(v),m'(v))\)，其中 s,t,s′,t′ 全异、第一 \(|\Omega|>A^{.112}\)，\(\rho(v)=W_2W'_1/(W_1W'_2)\) 是既约后的 w 单位。仍用 \(\mathcal L=G R^6H^8\) 与 \(\mathcal B=Y^3W_0^2R^3\)。不对 (434′) 的例外 θ 所占**原 W 权**用其单纯相对基数；本页将两类例外分别按真实整差读回。一切 j 筛只来自原始定义，不在 (434′) 内再掐 \(\Lambda\) 或 \(M\)。

#### 1. θ 均值，及全部普通 θ 的实际费用

固定 \(m,m'\) 取完整 θ 均值时，(433′) 的真**未加权平均**才可直接用不普通类个数，因这里所有 θ 等权。总有 \(|K|\lesssim R\)（两个真实 j 各在 p 类不重，Cauchy 及 (288′)），故
\[
 |\overline K_c(m,m')|
 \lesssim RD/p\ A^{-.005191+o(1)}
             +R\{(D/\xi)^2+D^2/w\}/p
 \lesssim RD/p\ A^{-.005191+o(1)}.                                \tag{438′}
\]
第二项相对 \(RD/p\) 为 \(D/\xi^2+D/w\)，两者具固定大于 .0052 的负幂。与 (434′) 合，普通 \(P_\theta^\perp K\) 也有该量级。任意位置的 \(\overline K\) 按此一致上界估，不向其索取 W 行真实第二差的 p 除数。

每给定两有序积及真 \(W_1,W'_1\)，\(0\ne W_1Q'-W'_1Q\) 真除数给 w；另两 W 各 \(O(H^2)\)，全原四 W 上界为 \(R^4H^8 A^{o(1)}\)。普通支对真实 p 粗合 O(Y) 个；(438′) 的整个均值也可以在所有行同样粗合所有 p。于是这两者总费用
\[
 \lesssim Y R^4H^8(RD/Y)A^{-.005191+o(1)}
       =\mathcal L A^{-.005191+o(1)},                               \tag{439′}
\]
因 \(D=GR\)。这一步在每行**有号合完真实双 g/Kl 的全部 j 配对以后**，才对所有 W 行逐项取绝对。

#### 2. 短本原方向例外：真正的整等与非等分开

若 \(T_\theta\ll B_1=D/\xi\)，便有真本原 \((a,b)\)，\(b>0,\ a\ne0\)，\(\max(|a|,b)\asymp T\le O(B_1)\)，使 \(\theta=a/b(p)\)。该集合可按全部这样的方向覆盖取上界，不需要各 p 上的字典采用同一最短代表选择。设 \(\rho=\alpha/\beta\) 既约，\(\beta>0\)。对给定 \(v,w,a,b\)，若 \(a/b\ne\rho\) 为实不等，则 \(p\mid a\beta-b\alpha\ne0\)，只许除数级真实 p。这项没有假装 \(\rho=m/m'\bmod w\) 就自动等于所给 \(a/b\bmod w\)。由 (430′)，在这个实际方向上 \(|K|\lesssim R(T^{-1}+D/Y)\)，它事实上也控制逐 j 双 b 的绝对和、两 Kl 以 Weil 常数处理。方向数 \(O(T^2)\)，遍历 dyad，故这部分相对原真绝对规模
\[
  \frac{R^5H^8(B_1+B_1^2D/Y)}{\mathcal L}
       = B_1/D+B_1^2/Y
       \lesssim A^{-.06420+o(1)}.                                  \tag{440′}
\]
用了 \((D/\xi)^2/Y\) 上指数 \(.195740-.259950=-.064210\)，另一项 \(1/\xi\) 更小。

若 \(a/b=\rho\) 真整比相同，则不读 p，且因真实 W 单位，此时 \(a/b=m/m'(w)\) 自动成立。对每个固定 a/b 按 (427′),(432′) 的实等部分：固定 w,q 与本原 \([r:r']=[W_1:W'_1]\)，第二对真 W 的本原方向为 \([ar:br']\)。此变换在有理射影线双向单射，两高度 \(Z,Z'\) 的配对数 \(\ll\min(Z^2,Z'^2)\) 抵消两原倍率 \(V^2/(ZZ')\)；\(Q'=Qr'/r(w)\) 只许 \(O(1+R^2/w)\) 个真积。全模每个固定 a/b 的 W 行数至多 \(Y R^4V^2 A^{o(1)}\)。此后原 \((430′)\) 合全部本原候选。相对 \(\mathcal B\) 费用上指数至多
\[
 -.073870+\max\bigl(.247820-.149950,\
             2(.247820-.149950)+.247820-.259950\bigr)
       =.109740 .                                                   \tag{441′}
\]
这不是支付到 \(\mathcal B\)，却比 \(\mathcal L/\mathcal B\ge A^{.541310-o(1)}\) 小超过 .43 幂。若只求 (439′) 的实际量纲，已足够。

#### 3. 异坐标 u,ξ 位移例外，真 W 单位禁止实际整比例

余 (433′) 的 \(\theta=\xi t/(u r)(p)\) 或其倒数，真实 \(0<|t|\lesssim D/\xi,\ 0<|r|\lesssim D/u\)；每个固定 w 的候选有 \(O(D^2/w)\) 个。注意 \(\rho=\alpha/\beta\) 是 w 单位有理数，而 \(|t|\ll u,\ |r|\ll \xi\)，所以 \(\xi t/(u r)\) 的约分前后的 u 进赋值为 \(-1\)，倒数为 \(+1\)。它们**不可能**与真实 \(\rho\) 为同一有理数。p 的模命中因而总从非零交叉乘积的真除数读回；不给该候选再合所有 p。用 \(|K|\lesssim R\) 及第一差的独立 w 除数，费用相对 \(\mathcal L\) 至多
\[
    R^5H^8(D^2/W_0)/\mathcal L=D/W_0
                   \le A^{-.101945+o(1)}.                          \tag{442′}
\]
(440′),(441′),(442′) 均可对真实未聚合 j 的绝对量作同样上界，因为只用了绝对双 b 进程界或 \(O(R)\) 的 Cauchy；无需给某个已选除数模 p 使用独立平均。

#### 4. 全 θ 的准确结果与其缺口

综上，真正所有 θ、所有当地是否相等及任意 W 原复权下，
\[
 \sum_{c}\sum_{v\ {\rm four\ distinct},\,|\Omega|>A^{.112}}
 |d_v|\ \big|(P_\theta^\perp K_c)(\rho(v)_p;m,m')\big|
                \lesssim G R^6H^8 A^{-.005191+o(1)}.               \tag{443′}
\]
真有号全部四异远交叉的绝对值当然也小于此数，且 (443′) 允许在已经聚合的原 W 行施任何不依 j 的子筛。它不能在 (434′) 的两次移位之前任删 j 相关的 \(M,\Lambda\) 掩膜。若另取 (405′) 的非退化实际输入，(407′)–(410′) 表明真逐 j 绝对质量 \(\gtrsim\mathcal L A^{-o(1)}\)，即便要求 W 侧 \(|\Omega|>A^{.350}\) 且两实商极大等。由 (440′)–(442′) 这些绝对例外上界，不普通 θ 不足以承载该规模。于是聚合**原 j 的真实符号**在整个四异远比较上确实至少比盲绝对策略改善一个可验证的幂级，非虚拟的“随机相消”。这仍远非目标负幂：在本框
\[
 {\mathcal L\over \mathcal B}={G R^3H^8\over Y^3W_0^2}
 \le A^{.047760+3(.200060)+8(.172660)-3(.259950)-2(.349765)+o(1)}
 =A^{.549840+o(1)}.
\]
故本路线的全域**上界**相对 \(\mathcal B\) 仍至多 \(A^{+.544649+o(1)}\)，不是原有号下界，不是过线，也不是声称优于其他正规母比较的所有旧上界。仍须让真正 W 表与已保的 g/Kl 相位联合相消；单个普通 θ 的 .005 不会直接变成原目标的 .005。

---

## 第一盒：在完整原平方中剥离单侧短向量共线

### 原四异有号母比较可进一步只留两侧真实短 h 行各自满秩

本页改在 (385′) 的**完整**非主标签正平方内先作一次分离，再恢复 (389′) 的已付共享和小 Ω 反馈。各有序 \(q=(s,t)\) 的原坐标 \(W_i=t h_i-s k_i\)，非零 \(|h_i|,|k_i|\lesssim H\)，固定 q,W 表示唯一。凡一个内表的 \((h_1,k_1),(h_2,k_2)\) 在实平面共线，称该节点 R；否则 D。这里的秩是**同一个真 q 的两份 h**，不是 (417′)–(422′) 两个不同 q 的 \((W_1,W'_1),(W_2,W'_2)\) 的共线条件。没有按小 \(\Omega,\Lambda,M\) 预截，不要求任何 w/p 谱坐标相等。

#### 1. R 节点全行的绝对真能量

定义实际 q,W₁ 顶点 \(i\) 于 \(\ell=W_1/Q(w)\)。其原未中心的 \(\lambda\) 振幅为
\[
        \bar a_q(W_1)\sum_{jW_2=\lambda W_1(p)}^*
              b_j a_q(W_2){\rm Kl}_w(a_0jW_2/Q).
\]
只把内层 R 节点保留，逐单项取绝对，记 \(R_i^+(\lambda)\ge0\)；原整个非主中心真顶点称 \(X_i\)，原 R 部分在相同完整 \(\lambda\) 空间去均值后记 \(R_i\)，令 \(D_i=X_i-R_i\)。秩筛不依 \(\lambda\)，可以先分真实行再对每 i 在**原全** \(\lambda\) 作减均值。外第一 W 的两个单位门与原 j,W₂ 全保。

R 节点若比率 \((h_2,k_2)/(h_1,k_1)=a/b\) 既约，\(b>0,\ a\ne0,\ T=\max(|a|,b)\)，则
\[
 (h_1,k_1)=b(h,k),\quad (h_2,k_2)=a(h,k),\quad
            |h|,|k|\lesssim H/T=:B,\qquad
      W_2/W_1=a/b .
\]
这里基础 \((h,k)\) 可非本原；反之给定该基础与 a/b 即得原两个实际位置。必有 \((ab,w p)=1\)。固定 \(\ell,q,a/b\) 时 \(W_1/Q=\ell,\ W_2/Q=(a/b)\ell(w)\)，而 \(\lambda=j a/b(p)\)。因 \(D\ll p\)，对 \(\lambda\) 合整平方时每个 j 至多一次，\(\| b_j{\rm Kl}_w(a_0j(a/b)\ell)\|_{\ell^2(\lambda)}\lesssim\sqrt R\) 一致于 \(\ell,a/b\)。因此若 \(n_\ell(T)\) 为高度 \(\asymp T\) 的上述真 q,h,k,a/b 行总数，可在此正范数内对 a/b 用三角，得
\[
     Y_R:=\sum_{\ell,\lambda}\left|\sum_{i:\ell_i=\ell}R_i(\lambda)\right|^2
 \le\sum_{\ell,\lambda}\left|\sum_{i:\ell_i=\ell}R_i^+(\lambda)\right|^2
 \lesssim R\sum_T (\log A)^{O(1)}\sum_\ell n_\ell(T)^2.            \tag{444′}
\]
第一步先在完整 λ 上用去均值的收缩，再用正的逐项包络。每段 \(\sum_\ell n_\ell(T)\lesssim T^2 R^2 B^2\asymp R^2H^2\)，因为有 \(O(T^2)\) 个有理方向、两个真实素数、两个基础短整数。

#### 2. 两种原真素数/小整数计数在 \(T=H(R/w)^{1/3}\) 交接

对每个单独 \(a/b\)，必要的第一模行是 \(h/s-k/t=\beta(w)\)，其中 \(\beta=\ell/b\) 真单位。给定 \(s,h\)，\((k,t)\) 是本原整数对（\(k\ne0, |k|\ll R,\ t\) 素），在指数 w 的格和 \(O(B)\times O(R)\) 的盒内。若两独立方向则点数 \(\ll1+BR/w\)，否则本原点至多正负；得到
\[
              n_\ell(T)\lesssim RHT+R^2H^2/w .                     \tag{445′}
\]
对 \(T\ge H(R/w)^{1/3}\)，另有均匀的整双曲线计数。此时 \(B\lesssim(w/R)^{1/3}\ll\xi,u\)，所以非零 h,k 均为 w 单位。对于每固定 h,k，真方程
\[
                      \beta st=h t-k s\bmod w
\]
在 \(s,t\asymp R\) 的真数至多
\[
             \lesssim 1+R^{3/2}\sqrt{B/w}.                           \tag{446′}
\]
取 \(Q_*\asymp\sqrt{Rw/B}\)，有 \(1\ll Q_*\ll w\)。Dirichlet 抽屉给 \(1\le d\lesssim Q_*\)、非零整数 \(e=\beta d(w)\) 的最小代表，\(|e|\lesssim w/Q_*\)；因 \(\beta\) 单位且 \(0<d<w\)，e 不可能为零。于是整数
\(e st-d h t+d k s=w n\)，有 \(|n|\lesssim R^2/Q_*+Q_*BR/w\)。每个 n 给
\[
                    (e s-dh)(e t+dk)=e w n-d^2 h k .
\]
右端非零时只有除数级真有序对；若右端为零则由 \(e\ne0\) 固定 s 或固定 t。回到原模 w 方程：固定 s 后 \(k/t=h/s-\beta(w)\)，k 与 t 单位，若有解则 t 是唯一单位类；\(R\ll w\) 给 O(1) 个实际 t；固定 t 同理用 h 单位。这处理了真零因子端，不要求 \(d\) 可模 w 求逆。优化 \(Q_*\) 即 (446′)，亦适用复合 w。它是对全部整数解的抬升上界，未将整数等号误作模逆元互换。

将 (446′) 乘 \(O(T^2B^2)\) 得 \(n_\ell(T)\lesssim H^2(1+R^{3/2}\sqrt{B/w})\)。对 \(T\le H(R/w)^{1/3}\) 用 (445′)，对其余用 \(B\lesssim(w/R)^{1/3}\) 代入新界。两者均
\[
         n_\ell(T)\lesssim R H^2(R/w)^{1/3} .
\]
结合 (444′) 的总数，逐真 c 得
\[
     Y_R\lesssim R^4 H^4(R/w)^{1/3}
       \lesssim p^2 w R^3\, A^{-.028866+o(1)} .                    \tag{447′}
\]
原逐 c 标尺上的严格上指数为
\(\tfrac43(.200060)+4(.172660)-2(.259950)-\tfrac43(.349765)
=-.028866666\ldots\)。这里支付整张 R 子表在原 \(Y_\perp\) 的正行范数，不把有号全四异交叉中“至少一侧 R”的非正和直接当作该范数。

#### 3. 回母正平方：恢复原共享及小 Ω 图的交叠

另需 R 的真实逐顶点能量
\[
              E_R=\sum_{i,\lambda}|R_i(\lambda)|^2
                     \lesssim R^3 H^3 .                            \tag{448′}
\]
确实每 q、固定 \((h_1,k_1)=d v\) 的本原方向高度 \(Z\) 时 R 只允许 \(O(1+H/Z)\) 个不同真第二径向整数。对 \(\lambda\) 每个这样的整数的 j 平方和 \(\lesssim R\)，故该顶点的真二范数平方 \(\lesssim R(H/Z)^2\)。合 \(O(Z^2)\) 个本原方向、\(O(H/Z)\) 个 d、\(O(R^2)\) 个 q 得 \(O(R^3H^3/Z)\) 每 dyad；合回 (448′)。仍可先去均值再用绝对包络。旧全顶点 \(E_X\lesssim H^2P_\perp\) 来自 (385′) 的同一母有效率，不是 R 或 D 的新假设。

以 C 图表示原共享全部 Ω，加四异且 \(|\Omega|\le A^{.112}\) 的不交并，其余 F 图为四异远。每 \(\ell\) 的 C 图双度
\[
 B_* \lesssim 1+A^{.112}+H(1+V/w)\le A^{.195615+o(1)} .
\]
在原 \(X\) 上，\(|Y_C^X|\lesssim\{pH+(1+A^{.112})H^2\}P_\perp=:C_*P_\perp\)，由 (388′) 的整共享并和 (382′) 的原小图得，未宣称它对不可分的 \(D_i\) 仍原样成立。相反对同一邻接算子展开 \(D=X-R\)，C 图上两交项按真正行列 Schur（绝对值），得到
\[
 Y_C^D\le C_*P_\perp+
   O\bigl(B_* \sqrt{R^3H^5 P_\perp}+B_*R^3H^3\bigr).
\]
恰因先有强的 (448′)，没有给交项付 \(B_*H^2P_\perp\) 的过大系数。

由完整 \(\ell,\lambda\) 正范数的三角，
\(Y_X\le2Y_R+2Y_D=2Y_R+2Y_C^D+2Y_F^D\)。这里 \(Y_F^D\) 的 W 行权仍为原 \(d_v\)，只要求两边两短 h 各自**整数行列式不为零**，在真正非主 λ 情形再照 (411′) 使用完整 θ 投影；其掩膜不依 j。把此式代 \(P_\perp^2\le\varphi(w){\cal B}_c Y_X\lesssim wR\,Y_X\)。若 \(x=P_\perp/(p w R^2)\)，\(F_D=Y_F^D/(p^2 w R^3)\)，则
\[
 x^2\lesssim A^{-.028866}+A^{-.002445}x+
        A^{-.037450}\sqrt x+A^{-.156070}+ \max(F_D,0)              \tag{449′}
\]
（各项含原规定软损）。其中两新反馈系数分别为
\(B_* H^{5/2}/(p^{3/2}\sqrt{wR})\) 与 \(B_*H^3/(p^2w)\)，端点用 \(B_*\le A^{.195615}\) 算得；(383′) 与 (388′) 如旧。可用 Young 把前三项吸收到同一母正平方（如 \(A^{-.037450}\sqrt x\le \varepsilon x^2+O_\varepsilon(A^{-(4/3).037450})\)），或按原带权合 c 后 Cauchy/Young，因此一旦真正双满秩 \(F_D\) 有负幂即可回母量。若需仅依赖全模有号和而非逐 c 正部，则在 (385′) 保精确正外因子，先按 c 之和合并上述同一不等式再取正部，不把变动外因从非正余项中凭空删掉。

这在原非主真假标签比较中，合法剥去**任何一侧**同 q 两个真 h 整方向共线造成的峰与交项；例如 \(W_2=W_1\) 的 (417′) 正质量来源已不在 \(F_D\)，但 \(m=m',\theta=1\) 的其他实际行不必因此消失。其意义不限于 (423′) 的小有理斜率，且不限制实际第二差、j 方向或两个当地 Kl 是否相同。它是新的原正比较还原，不等于声称任一有号子图单独绝对支付；所有真近/共享掩膜恢复后，双满秩一般有号 \(F_D\) 依然未证。


**原零轴和 (444′) 的一致性。** (377′) 所定义的原 \(a_q(W)\) 仅取两原非零 \(h_i\)。若从含零平滑帽重建，先在 (279′) 的原正量付 (282′) 两坐标轴：任一单零行 \(W=t h\) 或 \(W=-s k\)，\(0<|h|,|k|\lesssim H\)，定 \(\gamma\) 只要求 \(jh=\pm\gamma/\text{unit}\bmod p\)。非零整 \(jh\) 的真除数重与该模类占位 \(\lesssim1+DH/p\)，合 \(\sum_j|b_j|^2\lesssim R\) 和真实 \(O(H)\) 个 h，给每个 q 的 \((1+DH/p)RH\ll pw\)；双零 \(W=0\) 被单位门排除。不得把已打开的 (386′) 强制补回零轴。定 \((\ell,a/b)\) 后，\(\lambda=j a/b(p)\) 是真 j 类的置换；\(2D\ll p,\ (ab,pw)=1\)，使各 j 唯一，两个素数的 Weil 界给 \(\sup_j |{\rm Kl}_w(a_0j(a/b)\ell)|\le4\)。故该列二范数严格 \(\le4(\sum_{j\ {\rm original}}|b_{u,c}(j)|^2)^{1/2}\lesssim\sqrt R\)；(288′) 首行逐真 \(u,c\) 的二矩，不需平均或随 \(q,\ell,a/b\) 重做一次筛。

---

## 第一盒：真射影自相关进一步剥离小高度满秩方向

### 真满秩 W 方向上的有号线自相关、两当地完整迹与回母正量

在 (385′) 完整非主母正量上，继 (444′)–(449′) 的 R 行（同一 q 的两原 h 行整共线）之后，进一步剥离同一 q 中
\[
 W_1=d v_1,\quad W_2=d v_2,\qquad (v_1,v_2)=1,\ v_1>0,\quad
       Z=\max(v_1,|v_2|)\le Z_0=A^{.1035}
\]
的所有真满秩节点。此处 \(d\) 可有符号，\(v_2\ne0\)，是**一侧**的真 W 方向，不是两个 q 间的 \(\rho\)、j 方向或 (400′) 的约化分母。以下先估“两侧皆小”的整 \(\ell,\lambda\) 正范数，再回母完整正平方才能把最终目标缩成“两侧皆大”。全程原短 h 为非零、真有序 \(q=(s,t),Q=st\)，两枚不同真素且与 c 互素，\(p=y,w=\xi u,c=pw\)。

#### 1. 一条真射影直线上的同素点表

按原 \(W_i=t h_i-s k_i\)，令 \(\delta=h_1 k_2-k_1 h_2\ne0\)。于是
\[
 v_1 h_2-v_2 h_1=s e,\qquad v_1 k_2-v_2 k_1=t e,\qquad e=\delta/d\in\mathbb Z\setminus\{0\}.       \tag{450′}
\]
实为 \(d(v_1h_2-v_2h_1)=s\delta,\ d(v_1 k_2-v_2k_1)=t\delta\)，而 \(s,t\) 互素。故 \(Z\gtrsim R/H=L,\ 0<|e|\lesssim ZH/R,\ |d|\lesssim V/Z\lesssim H^2\ll w\)。原单位门强制 \((v_1v_2,c)=1\)，以及 \((d,c)=1\)。

对固定 v 和**同一**非零 e，以
\[
 {\cal L}_{v,e}=\{(s,h_1,h_2):v_1h_2-v_2h_1=s e,\ s\ {\rm true},\ (s,c)=1,\
                    0<|h_i|\lesssim H\}
\]
为一个真正单素点表。点 \(a\) 的位置为 \(x_a=h_1/s\bmod c\)，其复权为
\(f_a=\bar\psi(h_1/H)\psi(h_2/H)\)，后者仍为生于 (377′) 的两真帽；若两槽的分离帽略异，就分别用两表及 Cauchy，不挪一个共同 q 依赖权。第二素 t 的点 \(b\) 取 \(\bar f_b\)。对每个有序点对，有
\(h_2/s-k_2/t=(v_2/v_1)(h_1/s-k_1/t)\) **作为真实分数**，且 \(\ell=x_a-x_b\bmod w\)。反过来，任何满足原可用门的两个点 \(s\ne t\)，给出本原方向 v；若 \(W_1=0\)，短非零 h 和不同素数使 \(h_1/s=k_1/t\) 不可能。因此 \(d=W_1/v_1\) 为非零整数，真实 \(\delta=d e\) 不为零。没有对两边独立选择 e。

在每个活跃 (v,e) 表上，\(a\mapsto x_a\bmod w\) **注入**。两点同位时，给出 \(w\mid t h_1-s k_1\)；(450′) 的线恒等式及 \(v_1\) 单位亦给 \(w\mid t h_2-s k_2\)。两个整数差为一个共同整倍数 \(d(v_1,v_2)\)，这是两向量有理同向及 v 本原所致，不要求两个素数一定不同。\(w\mid d,\ |d|\lesssim V/Z\lesssim H^2\ll w\)，故 \(d=0\)。两真分数均相同；\(0<|h_1|,|k_1|<s,t\) 迫分母同素、分子相同，继而第二坐标相同。这里使用真实的 \(H^2/w\) 负幂，不能换成一般高度的模点注入。

记 \(C_{v,e}(\ell)=\sum f_a\bar f_b\)，条件为 \(x_a-x_b=\ell(w),\ s_a\ne s_b,\ x_{a,p}\ne x_{b,p}\)。这是两 W 的 p 单位条件，因为 \(v_1,v_2\) 均 p 单位；w 单位留在外层 \(\ell\) 上。用有限容斥：全点自相关，减同 s 子表自相关，减同 \(x_p\) 子表自相关，加同二者。完整 w 加性归一傅里叶帽 \(\widehat C(n)=w^{-1}\sum_\ell C(\ell)e_w(-n\ell)\)。每个自相关的对偶为非负平方除 w，按 Parseval 和上面的注入，其 \(\ell^1_n\) 至多原点实际平方能量。子表按其标签分划故总费不放大。设 \(C_v=\sum_{e\ne0}C_{v,e}\)，则
\[
  \|\widehat C_v\|_1\lesssim \sum_{e}\#{\cal L}_{v,e}
            \lesssim H^2 A^{o(1)}.                                  \tag{451′}
\]
末步是指定真 \((h_1,h_2)\) 后，非零整数 \(v_1h_2-v_2h_1\) 的实际素除数 s 只有除数多个，之后 e 确定。这个界在任意 \(Z\lesssim V\) 都成立。不估 \(f_a\bar f_b\) 的逐 W 绝对总和后再声称有 (451′)。这保留了真实 W 相位及其同 e 线结构。

#### 2. 两边小的整正范数：普通、单处真同位及整相等

令 \(S_i(\lambda)\) 为真顶点 \(i=(q,W_1)\) 中仅满秩和 \(Z\le Z_0\) 的内项，按完整 \(\lambda(p)^*\) 减均值；\(Y_S=\sum_{\ell,\lambda}|\sum_{i:\ell_i=\ell}S_i(\lambda)|^2\)。先在此完整正范数解除 \(\lambda\) 减均值（收缩），不是先开有号 F 图。定 v 后 \(\lambda=j v_2/v_1(p)\)，当地 Kl 输入为 \(a_0 j (v_2/v_1)\ell\bmod w\)，\(a_0=A/p^2\bmod w\)。因此 (451′) 是这个**原未中心命中**的确切两 W 系数，不依 j。展开正平方时两份 v,v′ 给
\[
 \Delta=jv_2 v'_1-j'v'_2 v_1,\quad p\mid\Delta,\qquad
 \sum_{\ell(w)^*} C_v(\ell)\bar C_{v'}(\ell)\,
                  {\rm Kl}_w(a_0j(v_2/v_1)\ell)
           \overline{{\rm Kl}_w(a_0j'(v'_2/v'_1)\ell)} .           \tag{452′}
\]
两 v 及 j,j′ 全在真实单位门内。所有 ℓ 原样使用，包括权的共轭。

若 \(\Delta=0\) 为真整数等号，即 \(jW_2/W_1=j'W'_2/W'_1\) 在有理数中相同，直接用 (393′),(394′) 原始逐项**绝对**真完整表界 \(\lesssim p^2wR^3 A^{-.101+o(1)}\)。它先扩大到所有实际有序 q 对，故这里无需四异、Ω 远，也可限于当前子表。余 \(\Delta\ne0\) 时，展开 (451′) 两个可和傅里叶表。由 [Fouvry–Kowalski–Michel, Corollary 3.3](https://arxiv.org/pdf/1405.2293)（偶秩 2），任一加性扭的两条当地单位伸缩若不同，两图在 \({\rm PGL}_2\) 各单现，费用 \(O(\sqrt\lambda)\)；该素若同伸缩则用 \(O(\lambda)\)。砍到单位 ℓ 只移去单一当地零点，CRT 的公共归一单位不改相等判据。故 (452′) 内和绝对值
\[
              \lesssim H^4\sqrt{\,w(w,\Delta)\,}.                   \tag{453′}
\]
整 \(\ell\) 相消是先做的；原 \(C_v\bar C_{v'}\) 不需同号。此处可用 \((w,\Delta)\) 的最坏扭而不用对每个 n 猜非零。两地都同意味着 \(c\mid\Delta\)，而在**两侧均小**的当前正范数中
\(0<|\Delta|\lesssim D Z_0^2,\ .247820+2(.1035)=.454820<.609715\)，故不能。没有把它用于一侧大的配对。

普通两地皆不同的 \(\Delta\ne0\)：固定真 w 时用 (401′) 的共同于 p 的 \(\mathfrak b_w(j)\)（逐真 w 平方和 \(\lesssim R\)），再按该非零整数分别读回 p 至除数重；\(\sum_{j,j'}\mathfrak b_w(j)\mathfrak b_w(j')\lesssim D R\)。\(O(Z_0^2)\) 种真本原 v，两个方向合 \(O(Z_0^4)\)。因此普通合 c 费用
\[
       \lesssim W_0^{3/2} H^4 Z_0^4 D R .                           \tag{454′}
\]
若恰一处 \(\lambda\in\{\xi,u\}\) 也整除 \(\Delta\)，在 (453′) 已合完整真实 ℓ 后才以逐 j 真 \(|b_{u,c}(j)|\lesssim1\) 上界。对每组 \(j,j',v,v'\)，p 与 \(\lambda\) 都由 **同一真非零** \(\Delta\) 的两个素因子读回，各为除数级；另一 w 素数只有 \(O(W_0/\lambda)\) 个选项。两种先后付 \(O(W_0^{3/2} H^4 Z_0^4 D^2/\sqrt X)\)，相对 (454′) 仅 \(D/(R\sqrt X)\le A^{-.02697+o(1)}\)。并未在这条上把跨 w 的 b 二矩假作共同包络。所得是完整
\[
 \frac{\sum_c Y_S}{Y^3 W_0^2 R^3}
 \lesssim A^{-.101+o(1)}
       +\frac{H^4 Z_0^4 D}{Y^3\sqrt{W_0}R^2} A^{o(1)}
 \ \le A^{-.0019025+o(1)} .                                       \tag{455′}
\]
保守可留 .0015。普通的严格上指数为
\(4(.1035)+4(.172660)+.247820-3(.259950)-.349765/2-2(.199815)=-.0019025\)。
这是合真 c 的改进，非逐 c 的相同指数。两边真实 h 权是在 (451′) 内成有号自相关，不是曾经的全 (405′) 绝对方法。

#### 3. 在完整母量中去掉任一侧的小方向，但不向独立有号子图转移

固定顶点 \(i=(q,W_1)\)，小 v 的 \(d\mid W_1\) 至除数重，给定 d 后 \(v_1=W_1/d\)，\(0<|v_2|\le Z_0\) 给 \(O(Z_0)\) 个真实 \(W_2=dv_2\)。每个 \(W_2\) 的整 \(\lambda\) 内 j 表平方范数 \(\lesssim R\)（\(j\mapsto j W_2/W_1(p)\) 单射、Kl 绝对有界）。完整去均值为收缩，故按顶点三角再合 q,W₁，
\[
 E_S=\sum_{i,\lambda}|S_i|^2 \lesssim R^3 H^2 Z_0^2 .              \tag{456′}
\]
定义 \(N_i=R_i+S_i\)，其中 \(R_i\) 是 (444′) 的全部共线子表，两者在未中心输入上不交；余 \(T_i=X_i-N_i\) 是同 q 满秩且 \(Z>Z_0\) 的真实中心顶点。\(Y_N\le2(Y_R+Y_S),\ E_N\le2(E_R+E_S)\lesssim R^3H^2 Z_0^2\) 因 \(Z_0^2\gg H\)。沿 (449′) 的同一原图 \(C\)（全部共享或四异且近 Ω，**只看 q,W₁，不依 j,W₂**），有
\[
 Y_X\le 2Y_N+2Y_C^T+2Y_F^T,\qquad
 Y_C^T\le C_*P_\perp+ O(B_*\sqrt{E_X E_N}+B_*E_N).
\]
这里 \(Y_C^X\) 的原主反馈仍作用于原整个 X，未假设同样的非主共同素算子自动适用于 S 或 T。\(E_X\lesssim H^2 P_\perp,\ B_*\le A^{.195615+o(1)}\) 如旧。以 \(x=P_\perp/(pwR^2)\) 归一，则新两附加逐 c 费用相对 \(p^2w R^3\) 至多
\[
 \frac{B_* H^2 Z_0}{p^{3/2}\sqrt{wR}}\sqrt x+
 \frac{B_* H^2 Z_0^2}{p^2w}
 \le A^{-.02027+o(1)}\sqrt x+A^{-.12172+o(1)}.                    \tag{457′}
\]
两个原 C 反馈继续为 \(O(A^{-.002445+o(1)}x)\)。在 (385′) 保原正外因 \(\varphi(w){\cal B}_c\)，先合 c，再用 (447′),(455′) 的整正量估计、Cauchy/Young 吸收这些反馈；不能从可能非正的 \(Y_F^T\) 里径直去掉随 c 变化的外因。等价地写无量纲外因 \(\omega_c=\varphi(w){\cal B}_c/(wR)\lesssim A^{o(1)}\)，合 \(\omega_cY_N\) 仅借正性。最终仍需的是同一带权**四个不同实际内素，\(|\Omega|>A^{.112}\)** 的 \(Y_F^T\)：两边各自满秩、各自 \(Z>A^{.1035}\)，无任何附加 j、M、当地 η、两侧间 \(\rho\) 条件。结论是这条母比较的正性约化，不是任意有号真子边只要一侧小就可绝对支付。大方向的真有号相消仍待解决。

---

## 第一盒：所有真方向的空间均值与新的非恒频目标

### 所有真实 W 方向的空间均值在原母正量中可付：全导子大筛与真模 𝑔 类

这是一条从 (385′) 完整正比较另作的 W 相位分离。所有 \(j,W_1,W_2\) 都是 c 单位，\(c=pw,\ p=y,\ w=\xi u,\ Q=st\) 仍按原标签；不截自身斜率、j 比率、\(\Omega\) 或 \(\Lambda\)。对每个真实节点 \((q,W_1,W_2)\) 记 \(\gamma=W_2/W_1\bmod c\)，写 \(\gamma_p,\gamma_w\) 为其当地像、\(\ell_i=W_1/Q(w)\)，\(d_i=\bar a_q(W_1)a_q(W_2)\)。此 \(\gamma\) 是全模有限乘法方向，不要求有短实表示。取
\[
 C_\gamma(\ell)=\sum_{\gamma\ {\rm fixed},\ \ell_i=\ell}d_i,\qquad
 \mu_\gamma=\frac1{\varphi(w)}\sum_{\ell(w)^*} C_\gamma(\ell)
           =\frac1{\varphi(w)}\sum_{\gamma\ {\rm fixed}}d_i .
\]
在完整 \(\ell,\lambda\) 正量的根号内，原输入精确为
\[
 P_\lambda^\perp\sum_{\gamma} C_\gamma(\ell)
    \sum_{j:\ j\gamma_p=\lambda(p)} b_{u,c}(j)
                            {\rm Kl}_w(a_0j\gamma_w\ell),\quad
                              a_0=A/p^2(w).                         \tag{458′}
\]
取 \(C_\gamma=\mu_\gamma+(C_\gamma-\mu_\gamma)\)。\(Y_{\rm mean}\) 是 (458′) 中第一份整个正范数，\(Y_{\rm osc}\) 是第二份；因 Kl 随 ℓ 变，二者在外 \(\ell\) 上**不先假定正交**。确有 \(Y_X\le2Y_{\rm mean}+2Y_{\rm osc}\)。新输入允许同一真 W 节点在其原 \(\ell_i\) 以外的**虚拟** \(\ell\) 出现，旧 (389′),(449′) 的有号掩膜不能原样搬来。

#### 1. 常 W 行的两个真正 Mellin 变换

对真 \(\chi\bmod p,\ \chi\ne1\) 及 \(\eta\bmod w\)，写 \(\psi=\chi\eta\bmod c\)，一律在非单位补零。取
\[
 B_{u,c}(\psi)=\sum_j b_{u,c}(j)\psi(j),\quad
 A_q(\psi)=\sum_W a_q(W)\psi(W),\qquad
 U_c(\psi)=\sum_{q:(Q,c)=1}|A_q(\psi)|^2 .
\]
是原同 q 两个 W 的共轭次序，故
\(\sum_\gamma\mu_\gamma\psi(\gamma)=U_c(\psi)/\varphi(w)\) **非负**。λ 变换排掉恰好 \(\chi=1\)。单位 ℓ 变换的 Kl 乘子绝对值为 \(|\tau_w(\eta)|^2/\sqrt w\)，其余只有单位相位或共轭指标，这是 (412′) 的同一真实全表 Mellin。可取 \(\bar\eta\) 作 ℓ 变换以使 j 与 \(\gamma\) 皆带 \(\eta\)。若 \(\eta\) 的导子为 \(w/d,\ d\mid w\)，由于 w 为两枚不同真素，CRT 上主角的 Gauss 为 −1，本原非主角为 \(\sqrt{\lambda}\)；故 \(|\tau_w(\eta)|^4=w^2/d^2\)。由两坐标 Parseval 得精确的正谱账
\[
 Y_{\rm mean,c}=
 \frac{w}{(p-1)\varphi(w)^3}
 \sum_{\chi\ne1(p)}\sum_{\eta(w)}
       \frac{|B_{u,c}(\chi\eta)|^2\, U_c(\chi\eta)^2}{d(\eta)^2}.
                                                                    \tag{459′}
\]
这里是平方后的 \(d^{-2}\)，而非额外节省两个导子。尤其 \(d=1\) 且 p 非主使 \(\psi\) 在**整个** c 上本原，每个 \(\psi\) 对应该 c 的一组本地角色。

#### 2. 保非单位与真正的 g 帽合全导子

当 \(d>1\) 时不用把不本原 \(\psi\) 塞进本原大筛。逐 c 有 \(U_c\lesssim R^2H^4\)。而完整角色正交给
\[
 \frac1{\varphi(c)}\sum_{\psi(c)} |B_{u,c}(\psi)|^2 U_c(\psi)
 \lesssim (1+DV/c)\,R^3H^2 .
\]
确实定真 q，非零整数 \(jW\) 支于 \(\lesssim D V\)；其表示除数级、其合系数平方和 \(\lesssim R H^2\) 用原 (288′) 二矩。每个 c 单位类有至多 \(O(1+DV/c)\) 个有符号 \(jW\)，这正是 (280′) 的完整乘积轴计数，保每个原单位。因 \(d\ge X\)，该部分除逐 c \(p^2wR^3\) 标尺最多
\[
         (1+DV/c)\,R^2H^6/(X^2 c^2)\le A^{-.06+o(1)} .            \tag{460′}
\]
例如通过独立最坏上端 \(\log_A(DV/c)\le.010825\) 已足。主、单局部缺失以及两个都缺失均包括；不需将其未知有号子片独立正扩。

当 \(d=1\) 在原 (459′) 每一非负 \((c,\psi)\) 项用
\(U_c^2\lesssim R^2\sum_q|A_q(\psi)|^4\)。真实 \((Q,c)=1\) 可只在右侧非负 q 和放宽；每个真 q 的原短 h 支、帽和 (377′) 的唯一表示继续保留。原共同实模式下 \(a_q(W)\) 不依 c（见 (276′)–(279′) 中 \(c/C,s/R,h/H\) 的实分离），不把任意随 c 改变的稀表用于大筛；原来若有共同平滑帽，可按紧实变量作一致傅里叶分离，在平方根内 Minkowski 合回。写真
\[
 b_{u,c}(j)=\sum_{g\sim G,(u,g)=1}g^{-1} e_g(j\bar u)
                         \widehat w_1(jN/(gc)),\qquad |j|\lesssim D .
\]
\(g<G\,O(1)<u,p,\xi\)，若 g 有原固定支或有界 g 权可保留。Cauchy 按 \(1/g\) 权（其和 \(O(1)\)）。固定 g，用 \(r=\bar u\bmod g\) 分至多 g 个真实类，不同 r 不共用其加性相位。对 \(\widehat w_1(jN/(gc))\) 将 \(c/C\) 在定长紧区间作 Fourier 分离，j 在有效长 D 上的系数统一快衰、依 g,j 可有不同实系数而不依 c；充分光滑尾同前。于是每一 g,r,共模式、每一 q 的完整乘法大筛输入为真正一个
\[
       n=j W\widetilde W\ne0,\quad |n|\lesssim D V^2,\qquad
       d_n=\sum_{jW\widetilde W=n}
          e_g(jr)\,w_g(j)\,a_q(W)a_q(\widetilde W).
\]
两 W 在这里是 \(A_q(\psi)^2\) 的两个同符号积分变量，其模方正给 \(|A_q|^4\)，不是把它们约为分数；所有整数符号给定号分拆或用 \(\psi(-1)\) 展开。真 \(a_q\) 可以复数，Cauchy 对非零整数的带符号三约数与 \( \sum_W|a_q(W)|^2\lesssim H^2\) 给 \(\sum_n|d_n|^2\lesssim D H^4\)。在原及扩大后的 \(\psi\bmod c\) 上，\(\psi(n)=0\) 自动留下所有 j,W 的 c 非单位排除，不需外加随 c 的系数掩膜。此处分 g 确实把 j 平方范数由 R 增至 D，不能取两个好处。

用经典乘法大筛
\(\sum_{c\le O(C)}(c/\varphi(c))\sum_{\psi(c)}^{*}|\sum_{|n|\lesssim N_*}d_n\psi(n)|^2\lesssim(C^2+N_*)\sum|d_n|^2\)；它亦由本原 Gauss 变换、完全加性字符 Parseval 及间距 \(\gg C^{-2}\) 的 Farey 加性大筛直接得。真实三素的段分离，给同一 c 至多除数重标签；对每次固定 g,r,q 只在正平方扩到所有本原 c。\(N_*=D V^2\ll C^2\)（.993260 对 1.219430）。合 g、r 的真实代价 \(\sum_{g\sim G} (1/g)g\ll G\)，并有 \(O(R^2)\) 真 q 和上一 Cauchy 的 \(R^2\)。故
\[
   \sum_{c}\sum_{\psi(c)}^{\rm actual\ primitive}
           |B_{u,c}(\psi)|^2 U_c(\psi)^2
                  \lesssim G C^2 D R^4 H^4 .                        \tag{461′}
\]
在 (459′) 此部实际前因 \(\asymp1/(Y W_0^2)\)。除合 c 标尺
\[
 \frac{\sum_c Y_{{\rm mean},c}}{Y^3W_0^2R^3}
 \lesssim \frac{G D R H^4}{Y^2W_0^2} A^{o(1)}+A^{-.06+o(1)}
 \le A^{-.03315+o(1)}.                                             \tag{462′}
\]
展示可保守取 .032。这里估计所有真实 (W₁,W₂) 方向与所有 j 尺度，不对 p 的高阶矩作逐 p 假设。

#### 3. 虚拟输出能重付何种共享、何种小图

写 \(\widetilde M_i(\ell,\lambda)\) 为顶点 \(i=(q,W_1)\) 在输出行 \(\ell\) 上的均值份：对真正节点内 \(\gamma=W_2/W_1\)，把 \(1_{\ell=\ell_i}\) 换为 \(1/\varphi(w)\)，**仍用** \({\rm Kl}_w(a_0 j\gamma_w\ell)\)，然后作同一完整 λ 减均值。原行写 \(X'_i(\ell,\lambda)=1_{\ell=\ell_i}X_i(\lambda)\)，实际空间起伏 \(T_i=X'_i-\widetilde M_i\)。因在本位恰有 \(\widetilde M_i(\ell_i,\cdot)=X_i/\varphi(w)\)，旧真小图并非全然丢失，但需以下重新估计。

先正恢复全部共有一个素因子的 q,q′（包括相同积的交叠）。对所有包含给定 s 的 q 组成组 \({\cal I}_s\)，
\[
   \sum_s\Big\|\sum_{i:q\in{\cal I}_s}\widetilde M_i\Big\|^2
                         \le 2Y_{\rm mean,c}.
\]
在 (459′) 同一个 \((\chi,\eta)\) 上组能量以 \(U_s=\sum_{q\in{\cal I}_s}|A_q(\psi)|^2\ge0\) 代 U，而 \(\sum_s U_s=2U,\ \sum_s U_s^2\le 2U^2\)。在 X′ 的原组平方合则由 (387′),(388′) 的非主真算子 \(\lesssim pH P_\perp\)。所以原组同标签的有号并集在 T 上重新上界为
\[
   Y_{\rm shared}^T\le
       \sum_s\Big\|\sum_{i:q\in{\cal I}_s}T_i\Big\|^2
              \lesssim pH P_\perp+Y_{\rm mean,c}.                   \tag{463′}
\]
减去相同积的双计原非负范数只使上界下降。新的共享图允许不同本位 \(\ell_i\ne\ell_{i'}\) 而在共同虚拟输出配对，故此步不是直接调用原 signed 结论。

小图只在四异且两本位**确实相同**、\(|(W_1Q'-W'_1Q)/w|\le A^{.112}\) 的有序顶点对上取。它不依 j，双度 \(\lesssim1+A^{.112}\) 如 (382′)。真实 X′–X′ 支如旧；两个交叉因本位同，都准确是原支的 \(1/\varphi(w)\) 倍（保实际共轭符号）。剩均值–均值可用同一固定邻接于每个**虚拟**输出后 Schur。其单顶点能量
\[
 \sum_{i,\ell,\lambda}|\widetilde M_i|^2
              \lesssim (1+DV/c)\, R^3H^4/w .                        \tag{464′}
\]
为证先在整 λ 放开减均值。定 \(q,W_1,\lambda\)，按 \(jW_2\bmod w\) 合真实 \(b_j a_q(W_2)\) 再用完整单位 ℓ 的 Kl 伸缩矩阵平方范数 \(\le w\)。这是 (412′) 的单算子；固定 W₁ 的单位伸缩不改。合 λ 给精确的 \(jW_2\bmod c\) 类，非零乘积的二矩 \(\lesssim(1+DV/c)R H^2\) 如 (280′)。乘原 \(|a_q(W_1)|^2/\varphi(w)^2\) 并合其余 q,W₁，正好 (464′)。故小图付 \(\lesssim (1+A^{.112})H^2P_\perp+(1+A^{.112})E_{\rm mean}\)；新末项除逐 c 预算 \(\lesssim(1+A^{.112})(1+DV/c)H^4/c^2\ll A^{-.40}\)。

总之可以从 \(P_\perp^2\le\varphi(w){\cal B}_c\, Y_X\)，依 (458′) 的完整正范数三角及 (462′)–(464′) 后按 c 合 Young，留下
\[
 \sum_{\ell,\lambda}\sum_{\substack{i,i' : (Q,Q')=1\\
      \text{并非两个本位同位且小 }\Omega}}
      T_i(\ell,\lambda)\overline{T_{i'}(\ell,\lambda)} .             \tag{465′}
\]
切记这是**另一**四真内素有号目标，其每个真实 W 行在新 ℓ 输出乘
\(1_{\ell=\ell_i}-1/\varphi(w)\)，并用随该输出而变的 Kl 伸缩。两本位不同的行可在 (465′) 共同出现，此时无整数 \(\Omega\) 可读；两本位相同者才承上大 \(\Omega\) 条件。合 c 时仍保 (385′) 精确正外因，不从有号余件中抹掉它。没有从 (465′) 直接删去 (449′),(457′) 的真实自身方向，也没有将 (462′) 宣称成对旧原四异大 \(\Omega\) 中任意子边的一侧绝对付款。全尺寸、真正利用 W 符号的空间均值已付，均值以外的空间起伏尚开。

### 与并行分支对齐

已核对[并行分支 `8a472ff`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8a472ff4b564f38c28683d70ce137406234c38a7)：其真实右主素数 Type I 比较已付奇异右三次曲线，通常非奇异椭圆迹仍开；中央 t-new 和合表第二矩也继续用其各自母比较。本稿不把对方奇异枝、短 CRT 差或 #478 分支的付款移入 31.16 跨水平或第一盒同 \(y\) 的 \(W\) 比较。
