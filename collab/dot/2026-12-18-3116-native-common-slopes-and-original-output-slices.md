# 31.16 的原共同斜率、真短比与第一盒整输出切面

固定上游 [Codex #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，续 [07:34 的整导子与端点图](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/04acfadaebd16c2054807ec2e1071a668202eb51/collab/dot/2026-12-18-3116-companion-sieves-and-signed-endpoint-shifts.md)。下文每一条都保该比较的原符号、真权与反密度；不同取样入口不能相乘。

- **二素 31.16。** 在不同原正比较中，分别对外 \(r\) 和两真外素 \(ur\) 取共同斜率，两种取样不能叠用。真 \(ur\) 双中心可用更短斜率，把整余因子缩到 \(O(SH)\)，保原反密度并补回三个局部均值；平方近似误差保 −.040182。去掉两个源大小的偏离区后，余下的典型有号相关最坏仍差 \(+.003367\)，不是过线。
- **三素 31.16。** 在未先抽取任何内素或 \(u\) 的原完整 \(t\) 图中，取得统一真实斜率，误差 \(A^{-.0065}\)。在这一份带真实 \(J_t\) 的图中，按原短 \(\ell\) 先取有号和，真正两整数余因子相等或最简正比高度至 \(A^{.030}\) 的整个范围已付；一般宽比仍开。 另在原供应权可分、完整有号合并后付指定高响应尾；一般中段没有线性节省。
- **第一盒。** 在原完整未移双源中控制真实 \(n\bmod u\) 同位的所有有理输出差，保守平方节省 .014，涵盖较窄的 \(n\bmod w\) 同位。按原未切 \(j\) 的完整 \(p\) 方差，所有多命中短包均落在已控制的近比图，保守平方节省 .0040。真正未付的是异位每包对零或一次实际命中与完整负均值的有号差。

冻结引理未证。这里是独立复核后的书面局部估计，不是 Lean 验证。

## 分支对齐

已复核对端 `73ab670` 的[原交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-16-parallel-proof-handoff.md)和[晚间交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-17-evening-proof-handoff.md)。其 [#478 原短 \(h\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-neutral-zero-digit-mass.md)、[第一盒原耦合商](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-17-first-box-reciprocal-coupled-aperture.md)、[真 \(\ell\) 单位导子](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/FirstBoxFactoredEllUnitConductor.md)保持各自实际比较；不移到本批的伴随模、输出筛或短移位。两边各写自己的分支。

## 二素 31.16：原外素输出的两条共同斜率

### 原完整两钟共用一个真实 r 输出：先在模 U 的短分母保留下取真实 g 的正交，再得到整幅单条有理线

这份证明在 **prime_r_linear_g §1 的未抽、未开任何导子门的 raw 正父**。保真外素 \(r\asymp S,\ r\nmid A\)，正 \(U,d=U-g\ell\asymp N\) 在那份正比较可为整数，\((U,\ell)=(d,\ell)=1,\ 0<g\asymp G\lesssim F=N/P,\ \ell\asymp P\)。继续只取两内真不同素 \(s,t\asymp S,\ s,t\nmid A,\ r\notin\{s,t\}\)，\(0<|j|,|k|\lesssim H\)；真 Schwartz 帽的软尾照原裁，规范 \(K=SH,\ \mathcal R=N^2 S^3\)。原 same-\(s\) 两支已在这同一父的 [HS 与正扩](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md#L89-L121) 付款，亦可从未正扩的原 \(U,d\) 真素父直接开始。不是给此前选定 \(q,\Lambda\) 的 \(M\) 个标签叠第三次取样，不对 exact \(rst\) 单独谱投影作抽样。本稿与 Verify 的 PQR 原两钟 t 输出思路相关；此处的 \(U\) 可合成、真实几何的 \(g\) 正交及真实指标是不同的。

令 \(\delta_{st}=jt-ks\), \(m=st\), 真实钟权 \(c_{s,j;t,k}\) 及外权 \(w_{U,r,\ell,g}\) 有界，取原可积实模式后两类权分离。外权不依正在求方差的 r 输出；包括真正的 \(d,\ U=d+g\ell\) 窗及原辅助素门。令 \(Y_0\) 是原确切单位地址，满足 \(Y_0=-1/\ell(U),\ Y_0=g/d(r)\)，即使 \((d,U)>1\) 也成立。完整未抽不同内素项
\[
 Z=\sum_{r}\sum_{\substack{s,j,t,k:\ (m,r)=1\\s\ne t}} c_{s,j;t,k}
     \sum_{U,\ell,g}w_{U,r,\ell,g}\ e_{Ur}\big(A Y_0\,\delta_{st}/m\big).
\]
若外真 \(\varpi_r\) 有界可置 \(w\)。\(r\mid\delta_{st}\) 可在本稿原始 Z 保留，不需先从别的有号比较删去。以下 \(\lesssim\) 均容任意小的固定幂；不假任一素数余类等分布。

#### 1. 定实际差位后的真方向和每胞真标签数

对 \(\kappa\in\mathbb F_r\) 取整代表 \(0\le\kappa<r\)，定义 \(Z_r(\kappa)\) 为上述 \(r\) 行中恰 \(\delta_{st}=\kappa m(r)\) 的原完整单元。每个固定 \(s,j,k\) 只给 \(O(1)\) 个真 \(t\)：由 \(t(j-\kappa s)=ks(r)\)，右边非零（\(0<|k|<r,\ r\ne s\)），故有解时括号为单位、\(t\) 在模 \(r\) 的一个类，其真实窗尺度 \(S\asymp r\)。因而每胞原有序钟对数至多 \(SH^2 A^{o(1)}\)。\(\kappa=0\) 同理，未把它冒作单位。每个实际标签置
\[
           v_\kappa=(\delta_{st}-\kappa m)/r,\qquad m=st.
\]
\((m,\delta_{st})=1\) 用真互异素 \(s,t>|j|,|k|\)；\(r\) 是 m 单位，故 \((m,v_\kappa)=1\)。给定 \(m,v_\kappa,r,\kappa\)，从 m 读两真素至多换序，再由模 \(s,t\) 的原短 \(j,k\) 读其唯一或常数多个带号代表。分母 \(m>0\) 排除方向的正负重；即便 \(v_\kappa=0\) 的形式位置也不人为增添原点。整数本原方向 \((m,v_\kappa)\) 的实剪切 \((m,v_\kappa+\kappa m/r)=(m,\delta_{st}/r)\) 在 \(O(S^2)\times O(H)\) 盒，行列式一再反比例缩放给真实平方半径 \(J\ll S^2H\)。此处不是将 \(|v_\kappa|\) 自身当作 \(H\)。

#### 2. 先在同 ℓ 的完整 g 列按真实 r 输出正交，合数 U 的缩模和 ℓ 别名不漏

定 \(r,\kappa,z=(A,U)|A,\ u_0=U/z\)，\((A/z,u_0)=1\)，\(\ell\) 于 \(u_0\) 为单位。原有限相分为
\[
 e_{Ur}(A\kappa Y_0)\,
 e_{u_0}\!\left(-{(A/z)v_\kappa\over\ell m}\right).
                                                                    \tag{1}
\]
定 \(U,r,\ell\) 以 \(L_{U,r,\ell}(\kappa)=\sum_g w_{U,r,\ell,g}e_{Ur}(A\kappa Y_0)\) 聚原 \(g\)。不同 \(g,g'\) 给同一 U 位 \(-1/\ell\)；在 r 位其差为 \(g/d-g'/d'=U(g-g')/(d d')\)。\(r>\max(U,d,d',2G)\)、\(r\nmid A\) 保 \(g\ne g'\) 时真非零。因此 (1) 首因在 \(g,g'\) 的商恰是 \(e_r(A\kappa(g-g')/(dd'))\)，绝非常相。由 r 完整加性正交精确
\[
       \sum_{\kappa(r)}|L_{U,r,\ell}(\kappa)|^2
                 =r\sum_g|w_{U,r,\ell,g}|^2 .                        \tag{2}
\]
这步只对相同的一份真正 \(\ell\) 帽及预先的原外权，不对任意随差位更换的行掩码成立。它使后面的方差没有多余 \(G\)。

定 \(r,\kappa,z\) 在 \(\mathcal L_{u_0}\) 的有限指向 \((1,y)\) 置
\[
 f_{u_0}(1,y)=\sum_\ell L_{U,r,\ell}(\kappa)\ e_{u_0}\big(-(A/z)y/\ell\big),
 \qquad U=z u_0;
\]
在任一素处无限的图补零。每个有贡献的输出在所有 \(p\mid u_0\) 均为单位，故素幂末纤维的加性和真为零，在非有限图的纤维也零；\(u_0=1\) 为单常分量，由 [#571 §1、§3(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 正允许。在任一真 \(m\) 上实际 \(s,t>U\)，所以有限图保全部真输入。有限 FFT 的概率能量用 \(u_0/J_{u_0}\le1\)；\(\ell\sim P\) 每个 \(u_0\) 类的真提升数 \(\ll1+P/u_0\ll1+z/F\)，因 \(\ell\) 皆为单位，倒数地址的重复也是同一界。在固定 \(r,U\) 先合 \(\kappa\) 使用 (2)，得
\[
 \sum_{\kappa(r)} E_{u_0}(f_{u_0})
       \lesssim r P G(1+z/F).
\]
\(u_0=1\) 时这只是把**全部** \(\ell\) 合在一个格所用的 \(1+P\asymp1+z/F\) 界，不能说其常模有零均值。

对 \(u_0\asymp N/z\) 合有平方的层权 \(\tau(u_0)^2D_{\omega(u_0)}\)，用原 integerrpoisson (2) 的整平均而非逐点软：\(D_j=C_0 j!(C_1(1+\sum_{p\le A^{O(1)}}p^{-1}))^j\)，\(\#\{k\le X:\omega(k)=j\}\le X(\sum_{p\le X}p^{-1})^j/j!\)，且 \(j=O(\log A/\log\log A)\)，给 \(\sum_{k\le X}\tau(k)^{O(1)}D_{\omega(k)}\lesssim X+1\) 亦对短非空档有效。故
\[
 \sum_{r,\kappa,u_0}\tau(u_0)^2D_{\omega(u_0)} E_{u_0}(f_{u_0})
    \lesssim S^2 N^2(G/F)(1/z+1/F).                                \tag{3}
\]
原每个固定 z 的 \(u_0=1\)（若存在则 \(z\asymp N\)）在右边仍留完整 \(O(S^2P^2G)\)，除同一 \(S^2N^2 G/F\) 为 \(O(1/F)\)，没有少算这一常数谱。r 实际真素不要求等分布，仅在 \(r\asymp S,\ \#r\ll S\) 合 (2)。

#### 3. 完整原振幅的可审方差、小有理斜率选取及其准确放大

用 \(Z_{r,z}(\kappa)\) 表示单元中该 z。仅在每胞对原钟标签 Cauchy，应用 §1 的真计数、真方向多重及 #571(2) 于 \(\sum_{u_0} f_{u_0}(m,v_\kappa)\) 的**整个非负平方**。每固定 \(r,\kappa,z\) 的真实实形变可变，因为 #571 的常数独立于行列式一形变；方向并未混用。\(J+(N/z)^2\lesssim S^2H\)（真 \(N^2<S^2H\) 留固定余量）。再用 (3) 得
\[
 \begin{split}
 \sum_r(r+1)\sum_{\kappa(r)}|Z_{r,z}(\kappa)|^2
 &\lesssim S\,(S H^2)\,(S^2 H)\ S^2 N^2(G/F)(1/z+1/F),\\
 \frac1{\mathcal R^2}\sum_r(r+1)\sum_{\kappa(r)}|Z_r(\kappa)|^2
 &\lesssim \frac{H^3}{N^2}\,\frac GF .
 \end{split}                                                          \tag{4}
\]
最后在同原 \((r,\kappa)\) 范内对 \(z|A\) 根三角，\(\sum_{z|A}\sqrt{1/z+1/F}\lesssim1\) 容除数软损。整个估计在未加任何新反密度前；\(\sum_{r,\kappa} Z_r(\kappa)=Z\)。真 16 角 \(\nu=.275278/.275298,\ \pi=.499572/.499592,\ \eta=.061686/.061706,\ j_0=.166050/.172850,\ \sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ p=j_0+\eta,\ f=\nu-p\)，给 \(3h-2\nu\le-.040182\)。

选两个分开的真素 \(a_0,b_0\) 于固定正倍区间，尺度
\[
 a_0\asymp\sqrt{SH}\,A^{-.0125},\qquad
 b_0\asymp S\sqrt{S/H}\,A^{-.0125},\qquad
 \mathcal V\asymp a_0 b_0\asymp S^2 A^{-.025}.
\]
常倍使 \(a_0/b_0>2\max|\delta_{st}/m|\)；若钟取 Fourier 软尾 \(|j|,|k|\le H A^\tau\)，先在给定的真实 j,k dyad 或整体给 \(a_0\) 多 \(A^{2\tau}\) 以覆盖所有真尾，损失在严格余量内。最小 \(\log_A(b_0/S)\ge.0692019\)，最大 \(\log_A a_0<.239341<\min\nu\)，故 \(b_0\) 为大于所有 \(U,d,r,s,t,\ell\) 的真素，确在每个 \(Ur,m\) 单位；\(a_0<r\) 保每个 r 输出非零，但无须把 \(a_0\) 在所有合数 U 假作单位。可去任何 \(A\) 的素除数，数目仅软。正既约方向 \((b_0,a_0)\) 两素池数 \(\gtrsim\mathcal V A^{-o(1)}\)，经恒定反比例形变其平方半径 \(O(\mathcal V)\)。

在 \(\mathbb P^1(\mathbb F_r)\) 取真函数 \(F_r(1,\kappa)=(r+1)Z_r(\kappa)\)，无穷远补零；减去含无穷的全概率均值 \(\sum_\kappa Z_r(\kappa)\) 后能量 \(\le(r+1)\sum |Z_r|^2\)。[素模射影大筛 #567 §§3–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md) 在该真有理探针池的正包给
\[
 \mathcal R^{-2}\ \mathbb E_{a_0,b_0}
      \left|Z-\sum_{r}(r+1)Z_r(a_0/b_0\bmod r)\right|^2
 \lesssim (1+S^2/\mathcal V)(H^3/N^2)(G/F)
 \le A^{-.015182+o(1)}.                                               \tag{5}
\]
同一 \(a_0,b_0\) 可取整幅差 \(\ll\mathcal R A^{-.0074}\)，并与有限个事前原真帽测试共选。原可积模式若多，先对概率二范作积分三角再选，不能逐模式自行换样本。另由 #567(1) 的单类方向占位，任意 \(r,\kappa\) 有 \(\Pr[a_0/b_0=\kappa(r)]\lesssim 1/r\)（\(\mathcal V\gg r\)）。因此在同一试验可同时取一张正票
\[
 \sum_{U,\ell,r}
 \left|\sum_g w_{U,r,\ell,g}e_{Ur}(A a_0Y_0/b_0)\right|^2
               \lesssim S N PG
\]
（用 (2) 后 Markov，亦可保 (3) 单 z 版的软权）；\(\kappa\) 的整数 representative 与 \(a_0/b_0\) 所差在 \(r\) 整除，于是两相之间的商在固定 \(U,\ell\) 不依 g。这给实际已选图上的整 g 正范，而不是逐 r/每个实际标签的平方根相消。

#### 4. 真整除共载体和新的未估普通核

令 \(p=a_0,\ q=b_0\) 只在本节简写。样本的**全部原放大 \(r+1\)**仍在；不是把 (5) 的负量当作放大项估计。对入图的每个 \(r,s,j,t,k\)，有
\[
           r\, v=p m-q\delta_{st}>0,\quad
       (v,mq)=1,\qquad
 e_{Ur}(A Y_0\delta_{st}/m)
   = e_{Ur}(A pY_0/q)\ e_U\!\left({A v\over q\,\ell m}\right).
                                                                         \tag{6}
\]
因 \(pm-q\delta_{st}>0\) 且原非零 \(j,k\) 保 \((m,\delta_{st})=1\)，\(q>\max(s,t)\) 保 \((q,m)=1\)；模 q 有 \(rv=pm\ne0\)，模 m 有 \(rv=-q\delta_{st}\) 单位。这既证 \((m,v)\) 是真的本原方向，也证由固定 \(m,v\) 的模 q 得唯一的真实 \(r<q\)（若有解）；再读 \(\delta_{st}\) 与其常数多个真钟标签。反过来在每个确定的真钟标签中，r 仅能是一个字面非零、固定幂大的整数 \(pm-q\delta_{st}\) 的约数，所以全图 r 次数只软多，从未要求任意两 r 试验独立。第二相的正号来自 \(\delta_{st}/m=p/q-rv/(qm)\) 和 \(Y_0=-1/\ell(U)\)，已消去 r 的显式模但保真实整余因子 \(v\)；首相完全与钟标签无关。所有 \(U\) 含原真短测度而非任意均匀全场。此时仍须估两端同真 \(r\) 的有号配对，连全部 \(r+1\)；尤其不得把正票中 G 的效果或真除数个 r 直接再次从整振幅领取。本结果不是把 raw \(d\) 改为某个 spectral \(rst\) 子投影，也不能将两套不同的 \(q,\Lambda\) 采样误差互叠。

### 两个真外素上的整幅共同斜率：两个未抽本原钟的实际分式与同一完整 ur 源

本稿从 [#517 §2(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的**未抽原真素** \(u\asymp N,r\asymp S\) 开始。几何行 \(d=u-g\ell\asymp N>0,\ 0<g\lesssim F,\ \ell\asymp P,\ FP=N,\ (A,ur)=1\)。可保原素 d 及有界原行门；也可只在原完整正平方的 d 上盖整帽后用 addfourierbridge §1 的正父。下述证明只用真 u、r 与正 d，不把可合成 U 的其他正父逐项换回来，不是 exact-rst 谱单投影。取 \(c=ur,\ C=NS,\ K=SH,\ \mathcal R=N^2S^3\)。\(u<r,\ FN<r\) 均有固定幂隙，后者最坏指数 \(\nu+f-\sigma=-.010662\)。每个 c 最多一对真 u,r，亦可允许固定多个相同尺度分块；两真素不可互换。下式 \(\lesssim\) 容 \(A^{o(1)}\)。文中以真实非零 \(0<|j|,|k|\lesssim H\) 的帽写，Schwartz 帽可先截 \(HA^\epsilon\)，所需处损失固定倍 \(\epsilon\)；最后取足够小。原 two-clock 首先在同一本父支付同 s 的字面及非字面两支（见 [已审 same-s 的原比较](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md#L89-L121)）；余 s,t 为不同内真素 \(\asymp S\)，\((st,c)=1\)。保持原双钟复权 \(b_{s,j;t,k}\)、原几何复权 \(w_{u,r,g,\ell}\)，包括允许的实窗分离模式，皆有共同可积界；只要求钟权在固定 s,t,j,k 后不随尚待大筛的另一外素改换，原 \(r\notin\{s,t\}\) 真孔仍保。记
\[
 m=st,\quad \Delta=jt-ks,\quad
 \mathcal C_c(y)=\sum_{(m,c)=1,\ \Delta=y m(c)} b_{s,j;t,k},\qquad
 G_c(y)=\sum_{g,\ell}w_{u,r,g,\ell}\ e_c(A(g/d)\,y).
\]
凡原内标签均 \(m>0,\ (\Delta,m)=1,\ \Delta\ne0\)：由 \(s\ne t\) 真素且 \(|j|,|k|<\min(s,t)\)；对负号相同。真 \(d\) 于 r 为单位，亦于 u 为单位因 \(0<g,\ell<u\)。令 \(Z_c(y)=G_c(y)\mathcal C_c(y)\)，整幅 \(Z=\sum_c\sum_{y(c)}Z_c(y)\)。这仍是原有号两钟，没有预设其余输出单位，也不裁 \(u|\Delta,\ r|\Delta\)。\(\mathcal N_c(y)\) 是相同有限胞的实际标签数，或其统一有界正帽，故 \(|\mathcal C_c|\lesssim\mathcal N_c\)。

#### 1. 全几何四矩、整钟二矩、单位胞中真实双曲线的三分之一次方节省

使用原真几何的**整输出**四矩，包括直流：
\[
 \sum_c\frac1c\sum_{y(c)}|G_c(y)|^4\lesssim CN^2,\qquad
 \sum_{c,y(c)}\mathcal N_c(y)^2\lesssim K^4+C K^2\lesssim K^4. \tag{1}
\]
为便复核，第一项在每真实 c 完整加性正交后先上有界计数。定真 u，设四行 \(i\)，整分子
\(T=g_1d_2d_3d_4+g_2d_1d_3d_4-g_3d_1d_2d_4-g_4d_1d_2d_3\)。
若 \(T=0\)，可交换两对使 \((d_1,d_2)\ge (d_3,d_4)=h\)。每真 \(d_i\) 的 \(g_i|u-d_i\ne0\) 仅除数多。写 \(d_3=h a,d_4=h b,\ (a,b)=1\)，正和 \((g_3 b+g_4 a)/(h ab)\) 的分子与 \(ab\) 互素，因 \((g_i,d_i)=(g_i,u)=1\)。故 ab 整除已给首对的真既约正分母，包括 h 与 a,b 有共因时。定首对后 \(a,b\) 除数多、\(h\le(d_1,d_2)\)；全整等每 u \(\lesssim N^2\)，乘真 r 数 \(O(S)\)。
若 \(T\ne0\)，先模 u 约去 g 得 \(\bar\ell_1+\bar\ell_2=\bar\ell_3+\bar\ell_4\)。完整加性正交及真短倒数在非零频的完成界 \(\lesssim\sqrt u\)（完整非零反比例 Kloosterman，k=0 另给直流）、Parseval 给 \(\lesssim F^4(P^4/u+uP)\lesssim N^3+N^2F^3\lesssim N^3\) 候选。其真实非零整 T 读 r 只有除数多个，故总非整等 \(\lesssim N^4\ll CN^2\)。此回证只在非负展开后放行门，不假带号系数有同一 Weil 完成。原正二范另有 \(\sum_{y(c)}|G_c(y)|^2\lesssim cN\)：\(g/d\) 在整 c 乃至 r 射入，因 \(g d'-g'd=O(FN)<r,\ (g,d)=1,\ d>0,\ \ell=(u-d)/g\)。

第二项：真 \(\Delta/m\) 已既约且常数多个有序原像；读 m 得 \(s,t\) 至多换序，再模 s,t 在真短窗读唯一 \(j,k\)。故字面 \(\Delta/m=\Delta'/m'\) 付 \(CK^2\)，其余 \(c|\Delta m'-\Delta'm\ne0\) 只除数多，付 \(K^4\)；真正 \(C<K^2\)。

若 \(y\) 在两素处皆单位，有
\[
  \mathcal N_c(y)\ \lesssim\ B_{\rm cell}:= H^2(1+S^{4/3}c^{-1/3})
                    \asymp H^2(1+S/N^{1/3}).                         \tag{2}
\]
定两个带号非零 \(j,k\)，入胞的实际模条件是
\((s+\alpha)(t+\beta)=\gamma(c)\)，其中
\(\alpha=-j/y,\ \beta=k/y,\ \gamma=-jk/y^2\)；\(\gamma\) 是完整模 c 的单位。取整数 \(T_0\asymp(c/S)^{1/3}\)，对 \((t\alpha/c,t\beta/c)\) 的 \(0\le t\le T_0^2\) 用二维鸽巢（角距取模 1）。有 \(1\le n\le T_0^2\) 和 \(a=n\alpha(c), b=n\beta(c)\) 的整代表 \(|a|,|b|\ll c/T_0\)。于是
\(L=nst+b s+a t=n(\gamma-\alpha\beta)(c)\) 只有
\(O(1+T_0^2 S^2/c+S/T_0)\) 个真整数举，不要求其有给定符号。逐 L，
\((ns+a)(nt+b)=nL+ab\equiv n^2\gamma(c)\)；
\(0<n\ll(c/S)^{2/3}\ll r\) 且 \(\gamma(r)\ne0\)，故右边绝非字面零。它绝对值为 A 的固定幂以内，每真有序因子分解含正负只除数重，各因子唯一读 s 或 t。两个 j,k 窗共 \(O(H^2)\) 份，得 (2)。未将 Dirichlet 的 n 跨 y 当相同或假设某个极小格点为单位。

由 (1),(2) 在有限单位 y 做一次 Cauchy、
\(\sum \mathcal N^4\le B_{\rm cell}^2\sum\mathcal N^2\)，及 \(J_c=(u+1)(r+1)\asymp C\)，有
\[
 \mathcal R^{-2}\sum_c J_c\sum_{y(c)^*}|Z_c(y)|^2
 \lesssim \frac{C^2N B_{\rm cell}K^2}{\mathcal R^2}
 \lesssim \frac{H^4}{NS^2}+\frac{H^4}{N^{4/3}S}.
                                                                          \tag{3}
\]
在非单位 y 不能套 (2)。若 \(u|y\)，定第一标签则 \(u|\Delta\ne0\) 至多软多；第二标签要 \(u|\Delta'\)，定 \(s',j',k'\) 后 \(t'\equiv k's'/j'(u)\)，真提升 \(O(1+S/u)\)。非整等的二标签再以 \(r|\Delta m'-\Delta'm\ne0\) 读 r，整等则 r 是 \(O(S)\) 个。故 \(\sum_{c,u|y}\mathcal N_c(y)^2\lesssim K^4/N+SK^2\lesssim K^4/N\)。互换外素同理 \(\sum_{c,r|y}\mathcal N_c(y)^2\lesssim K^4/S+NK^2\lesssim K^4/S\)，此时定真 r 后 t′ 的窗仅 \(O(1)\) 个。二者交若非空可直接以上界覆盖；实有 \(|\Delta|\ll SH<c\) 且 \(\Delta\ne0\)。用 \(\|G_c\|_\infty\lesssim N\) 这两个正代价分别
\[
 \mathcal R^{-2}\sum_{c,u|y} J_c |Z_c(y)|^2\lesssim H^4/(N^2S),
 \qquad
 \mathcal R^{-2}\sum_{c,r|y} J_c |Z_c(y)|^2\lesssim H^4/(NS^2).
                                                                          \tag{4}
\]

#### 2. 两种单坐标都须先合真正另一外素，再取模方

记 \(Z^{(p)}_p(\kappa)=\sum_{c:\,p|c}\sum_{y(c):\,y=\kappa(p)} Z_c(y)\)；根据两档 p 可唯一识别所留外素。则
\[
  \mathcal R^{-2}\sum_{p\sim N\ {\rm or}\ p\sim S}(p+1)
                     \sum_{\kappa(p)} |Z^{(p)}_p(\kappa)|^2
        \lesssim H^3/N^2.                                                \tag{5}
\]
详列各方向，防止用全层二范误代先合余素的真方差。若 \(p=r\)，定真 r 与 \(\kappa\)，胞原钟数 \(\ll SH^2\)：\(t(j-\kappa s)=ks(r)\)，有解时括号及右边皆单位。置 \(v=(\Delta-\kappa m)/r\)；\((m,v)=1\)，每真 \((m,v)\) 仍常数原像。实剪切 \((m,v+\kappa m/r)=(m,\Delta/r)\) 后反比例缩放得真实平方半径 \(J\ll S^2H\)。相位分为 \(e_{ur}(A\kappa g/d)e_u(-Av/(\ell m))\)。对固定 \(u,r,\ell\) 合 \(g\) 得 \(L_{u,r,\ell}(\kappa)=\sum_gw_i e_{ur}(A\kappa g/d)\)。两 \(g/d\) 模 u 同为 \(-1/\ell\)，在 r 上除去 u 后的差是 \((g-g')/(dd')\)，故确切
\(\sum_{\kappa(r)}|L_{u,r,\ell}(\kappa)|^2=r\sum_g|w_i|^2\)。这在原真帽成立，不对任意 κ-依赖行权成立。在 \(\mathbb P^1(\mathbb F_u)\) 定 \(f_u(1,x)=\sum_\ell L_{u,r,\ell}(\kappa)e_u(-Ax/\ell)\)、无穷远零，因 \(\ell<u,\ A,u\) 互素，有限全加性与无限点合真零；每 \(\kappa\) 的 \(E_u(f_u)\le\sum_\ell|L|^2\) 用 \(\ell<u\) 的真倒数射入。合 \(r,\kappa,u\) 的能量 \(\lesssim S^2 N^2\)（\(PG\le O(N)\)）。钟标签 Cauchy 和 [#567 §§3–4 的素水平合筛](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md) 给
\(S\,(SH^2)(J+N^2)S^2N^2/\mathcal R^2\lesssim H^3/N^2\)；这亦是本父的 native_r_output (4)。

若 \(p=u\)，同式 \(t(j-\kappa s)=ks(u)\) 给胞数 \(\ll K^2/N\)，真 \(v=(\Delta-\kappa m)/u\)；\((m,v)=1\)，剪切平方半径 \(J'\ll S^3H/N\)。本次相位
\(e_{ur}(A\kappa g/d)e_r(A(g/d)v/m)\)。定 \(u,\kappa\)，令
\(f_r(1,x)=\sum_{g,\ell}w_i e_{ur}(A\kappa g/d)e_r(A (g/d)x)\)，无穷远为零。未知 \(r=s,t\) 的原孔恰是 \([m,v]_r=\infty\)，因为每真 \((m,v)=1\)；因此 Cauchy 外的钟表可取不依 r 的真实 \((m,v)\)，不偷去 r 孔。其余 r 的有限加性均值零因 \(Ag/d(r)\ne0\)。每 \((u,\kappa,r)\) 的 \(E_r(f_r)\lesssim N\) 用 \(FN<r\) 的真实 \(g/d\) 单射，含有限/无限的概率归一 \(r/(r+1)\le1\)。合前述三个标 \(\lesssim N^3 S\)。用同一真素合筛、\(J'+S^2\lesssim S^3H/N\)，总账
\(N\,(K^2/N)(J'+S^2)N^3 S/\mathcal R^2\lesssim H^3/N^2\)。在这两种证明中原钟系数的有界权仅在 Cauchy 后以实际非负帽放宽，可依尚固定的原标签但不依待合的另一外素；几何帽可依所有其自身原标。两种真实 \(\kappa=0\) 皆保。

#### 3. 全射影概率中的三块及同一个正有理样本

取两个分开的真素 \(a,b\)，在正的固定倍区间，尺度
\[
 a\asymp C\sqrt{H/S}\,A^{-.005},\quad
 b\asymp C\sqrt{S/H}\,A^{-.005},\quad
 \mathcal V= ab\asymp C^2 A^{-.010}.
\]
常数令 \(a/b>2\max|\Delta/m|\)；若保全软尾则例如将 a 扩 \(A^{2\epsilon}\)，\(A^{O(\epsilon)}\) 后取回严格余量。任真实档 \(a/S\) 最小指数 .188546，\(b/C\) 最小指数 .076702；所以两素不等，均大于任外/内真素，b 尤大于任完整 c。可去 A 的所有素因子。由定比例素区间下界，此真既约方向池 \((b,a)\) 数 \(\gtrsim\mathcal V A^{-o(1)}\)，在 determinant-one 反比例形变下平方半径 \(O(\mathcal V)\)。[#567 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md) 对每个真全 c 射线占位至多 \(O(1+\mathcal V/c)\)，故任真有限 y 命中概率 \(\lesssim1/c\)。均方主结论不假该池不同素地址彼此独立。

在真 \(\mathcal L_c=\mathbb P_u^1\times\mathbb P_r^1\) 以有限点 \((1,y)\) 定 \(F_c(1,y)=J_c Z_c(y)\)，任一含无穷点处补 0。令 \(A_p\) 表示第 p 位含无穷的全均匀 Haar，\(I_p=I-A_p\)。均值 \(A_u A_r F_c=\sum_{y(c)} Z_c(y)\)；依照 \(I_uI_r,I_u A_r,A_u I_r\) 做精确望远镜。第一块的能量和 \(\sum_c E_c(I_uI_rF_c)\le\sum_{c,y}J_c |Z_c(y)|^2\)，由 (3),(4)；每个末纤维的全均值真零。第二块**先合所有 r**，所得单 u 函数正是 \(I_u[(u+1) Z_u^{(u)}(\cdot)]\)，其未中心基函数有无穷补零；另单 r 同理，(5) 正付二者，没有把 c 两处 Haar 的概率各少归一次。应用 [#571(2) 完整复合射影大筛](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 在真样本的正平方上放宽；\(c=ur\) 恒仅两素，所有水平权软，两个已合单素分别用最大水平 N 或 S。得
\[
 \begin{split}
 \frac1{\mathcal R^2}\mathbb E_{a,b}
 \left|Z-\sum_{u,r}J_c\,G_c(a/b)\mathcal C_c(a/b)\right|^2
 \lesssim{}&(1+C^2/\mathcal V)
 \left(\frac{H^4}{N^{4/3}S}+\frac{H^4}{N^2S}+\frac{H^4}{NS^2}\right)\\
 &+(1+(N^2+S^2)/\mathcal V)H^3/N^2
 \le A^{-.010054+o(1)}.                                                \tag{6}
 \end{split}
\]
十六真角 \(\nu=.275278/.275298,\pi=.499572/.499592,\eta=.061686/.061706,\ j_0=.166050/.172850,\ \sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta\)。三双地项的原平方指数最坏 \(-.020054,-.203586,-.261830\)，单地 \(-.040182\)。在同一固定 (a,b) 保**整个原幅**误差 \(\lesssim\mathcal R A^{-.0048}\)；原归一可积模式先用概率 \(L^2\) 积分三角后合选，不逐模式换样本。用单类真实占位与 (1)、真几何二范，可共选两张正票
\[
       \sum_c |G_c(a/b)|^2\lesssim CN,\qquad
       \sum_c |G_c(a/b)|^4\lesssim CN^2 .
\]
对固定数目额外真帽亦可共选，或对正可积模式先积分；不把正票误移为每个 c 的相消。

#### 4. 剩余真图，原两重逆密度均保

所选样本的有号宽核**恰**为
\[
 \boxed{\quad
 \sum_{u,r}(u+1)(r+1)\,G_{ur}(a/b\bmod ur)
 \sum_{\substack{s\ne t,\ r\nmid st,\ j,k\ne0\\
                  ur\,\mid\,a st-b(jt-ks)}} b_{s,j;t,k}\quad .}          \tag{7}
\]
这里 \(v=(a m-b\Delta)/(ur)>0\)，\((v,mb)=1\) 因 m、b 及 c 的原单位，且 \((m,\Delta)=1\)。每个真钟标签只容固定非零整数 \(a m-b\Delta\) 的除数软多完整 c，含全部正负 j,k；给定 \(m,v\)，由 \(c=a m/v(b)\) 且 \(0<c<b\) 得唯一 c，继而复原 \(\Delta\) 与 O(1) 真原像。若供方的 r 原门保留在 \(G_c\)，原真 \(s,t\ne r\) 在有限胞亦照常。\(G_c(a/b)\) 已不再依任何钟标签（含两处的原加性符号），但其对各 c 的有号互抵尚待估，\(\mathcal C_c(a/b)\) 仍是全真双钟复权。**不是** (7) 已付，更不能把本父 (6) 与另一个 r-only 图或旧双内素采样的误差和反密度拼接。

### 真两外素上一条短的整幅输出、两重真实去均值和临界的同模相干

续 native_ur_output 的**未抽真素** \(u,r\) 父，记号不变。没有将整数 U 父或某个已抽 \(q,\Lambda\) 入图。此处仍可保原真素 d；在整行正比较事前延 d 的版本亦同。原 \(G_c(\alpha)=\sum_{g,\ell}w_i e_{ur}(A(g/d)y)\) 于任何无限坐标取零，其相只在真有限 \(\alpha=(1,y)\)；\((Ag/d,c)=1\) 故**对每个固定另一坐标**、在整 \(\mathbb P_p^1\) 上零均。真实钟样本取所有 \(s\ne t,j,k\ne0\)，不先对此 \(c=ur\) 删 \(r=s,t\)；这些标签在 r 的图坐标是无穷，因真正 \((st,\Delta)=1\)，故与 \(G_c\) 的乘积仍严格回原孔。真复钟系数 \(b_{s,j;t,k}\) 如原稿在每个固定公共实模式独立于 c，几何权可依原全部几何标签；颜色等在原入口固定。设 \(x=(m,\Delta)=(st,jt-ks)\)，将同一 x 的常数多个真系数**有号相加**为 \(b_x\)，\(\sum_x |b_x|^2\lesssim K^2\)。记 \(\alpha_c(x)=[m:\Delta]_c\)，在概率射影 \({\cal L}_c={\mathbb P}^1_u\times{\mathbb P}^1_r\) 定
\[
 B_c(\alpha)=\sum_{x:\alpha_c(x)=\alpha} b_x,\quad
 D_c=(I-A_u)(I-A_r)B_c,\quad J_c=(u+1)(r+1).
\]
\(A_p\) 是含当地无穷的一整位概率均值。由于 \(G_c\) 的两个真当地零均，整幅 **未抽**的恒等式为
\[
 Z=\sum_c\sum_{\alpha\in{\cal L}_c}G_c(\alpha)B_c(\alpha)
  =\sum_c\sum_\alpha G_c(\alpha)D_c(\alpha).                      \tag{1}
\]
即使 \(D_c(\infty,\cdot)\) 或 \(D_c(\cdot,\infty)\) 非零，(1) 仍真；在未抽父上为零的两个 proper 钟平均，不能据此说在所选某个样本上逐项为零，§2 单独重付。

#### 1. 实际两个未抽钟的对偶正矩、各真均值与单位双曲线

对真源整数既约方向的逐平方半径 \(T^2\ll S^3H\)，在行列式一的反比例变换把 \(m\asymp S^2,|\Delta|\lesssim SH\) 化为等边盒。正面积 \(S^3H<C^2\) 有固定幂隙（\(SH<N^2\)）。每个 c 的**原始子空间**指两个地方完整射影零均。给此空间真复测试 \(f_c\)，有 \(\sum_\alpha D_c(\alpha)\overline{f_c(\alpha)}=\sum_x b_x\overline{f_c(\alpha_c(x))}\)。对 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 取正规对偶（在覆盖区的正径向帽有常数下界），每 c 输出是 **\(J_cD_c\)**，其概率二范才为 \(J_c\sum_\alpha|D_c(\alpha)|^2\)。限半素数 c=ur 由给测试补其他水平零，固定两素的权仅软。于是
\[
 \sum_c J_c\sum_\alpha|D_c(\alpha)|^2
      \lesssim (S^3H+C^2)\sum_x|b_x|^2\lesssim C^2K^2,
 \qquad \sum_{c,\alpha}|D_c(\alpha)|^2\lesssim CK^2 .              \tag{2}
\]
右端用同一整表的复系数，不是给任意 c-adaptive selection 的事后界。

有限真 \(\alpha\) 上，\(A_u B_c=(u+1)^{-1}\sum_{x:\,[x]_r=\alpha_r}b_x\) 与 \(A_r B_c=(r+1)^{-1}\sum_{x:\,[x]_u=\alpha_u}b_x\)。两处均 \(O(K^2/C)\)：有限给定 \(\kappa(p)\) 时 \(t(j-\kappa s)=ks(p)\) 使每 \(s,j,k\) 的 t 只 \(O(1+S/p)\) 个真候选；若 \(p=r=s\) 或 t 则射影不是有限，原等式没有这类解。\(A_uA_r B_c=J_c^{-1}\sum b_x\) 同样。故对**两个地方都单位**的有限 y，
\[
 |D_c(y)|\lesssim H^2(1+S/N^{1/3})+K^2/C
                   \lesssim H^2(1+S/N^{1/3})=:{\cal B}.             \tag{3}
\]
第一项是 native_ur_output (2) 的真实双偏移双曲线，而非假定中心化为点态收缩。在 \(p|y\) 的有限非单位轴，使用该前稿 (4) 所用的真实 \(\sum\mathcal N_c^2\lesssim K^4/p_{\rm size}\)，并加上述三个均值平方。每 c 的这种有限点数正好 \(c/p\)，均值平方总量只 \(O(K^4/p_{\rm size})\)，所以依然有同一界。无限点不需估 sup，因 \(G_c\) 在那里真零。

#### 2. 全本原与两单素的实际重付：把 b 缩至 C，剩下真 v 短至 SH

在全有限页令 \(F_c=J_c G_cD_c\)，无限取零。其双本原能量用前稿的 \(\sum_{c,y}|G_c|^4\lesssim C^2N^2\)、(2),(3) 与非单位真预算：
\[
 \begin{split}
 \mathcal R^{-2}\sum_c E_c((I-A_u)(I-A_r)F_c)
 &\lesssim\frac{H^4}{N^{4/3}S}\frac{\sqrt C}{K}
        +\frac{H^4}{NS^2}\frac{\sqrt C}{K}
        +\frac{H^4}{N^2S}+\frac{H^4}{NS^2}.
                                                                    \tag{4}
 \end{split}
\]
具体单位胞的原分子为 \(C\,(C^2N^2)^{1/2}\,{\cal B}(C K^2)^{1/2}\)；非单位只对 \(\|G\|_\infty\le N A^{o(1)}\) 后用 §1 的两种全真轴。若以 \(F_c=J_cG_c M_c\) 对任一 \(M_c=A_p B_c\) 或 \(A_uA_r B_c\)，则由有限页 \(M_c\lesssim K^2/C\)、真 \(\sum_{c,y}|G_c|^2\lesssim C^2N\) 得相应双本原项只 \(\lesssim H^4/(N^2 S)\)。这是抽后仍需的一项，并非声称 proper 单元没有方差。

对于当地**单** u/r 的实际有号聚合：\(G B_c\) 已由 native_ur_output (5) 两单独给足 \(H^3/N^2\)，下面对 proper 的真实三种乘积重付，遂得到 \(G D_c\) 的同尺度。
- 对 \(M=A_u A_r B\)，或 \(M=A_p B\) 且投影所留的是另一位 \(p'\)，\(A_p(GM)=M\, A_p G=0\) 是完整真恒等。
- 对 \(M=A_u B\) 仅随 r 的档，所留 u 的单位置 \(\kappa(u)\) 的未中心输出，在除 \(u+1\) 的概率正交记号前，为
\[
 \sum_r\frac1{u+1}\sum_{x=(m,\Delta):\,r\nmid m} b_x
       \sum_i w_i\,e_u(A\kappa\,g/(r d))\
                    e_r(A(g/d)\Delta/(u m)).
\]
现**无** \(\Delta=\kappa m(u)\) 门，故全 \(K^2\) 个双钟端而非 \(K^2/N\)。这正由真实 \(1/(u+1)\) 平方抵。固定 u,κ 后，定每 r 的真有限输出 \(z\mapsto\sum_i w_i e_u(A\kappa g/(r d))e_r(A(g/d)z/u)\)，∞取零；r 位平均精确 0，\(FN<r\) 与原 \(g/d\) 整注入给 \(E_r\lesssim N\)。Cauchy 于全钟后，用真方向 \((m,\Delta)\) 的 \([m:\Delta]_r\) 的素大筛，平方半径 \(\ll S^3H\)，无限点恰还 \(r\mid m\) 孔。其单地方差除 \(\mathcal R^2\)
\[
 \lesssim N\,N^{-2}\,K^2(S^3H+S^2)\,N^3S/\mathcal R^2
 \lesssim H^3/N^2 .
\]
- 对 \(M=A_r B\) 同理，所留 r 的 \(\kappa(r)\) 给 \(1/(r+1)\sum_x b_x\)，固定 \(u,r,\ell\) 的真 \(g\) 输出 \(L(\kappa)=\sum_gw_i e_r(A\kappa g/(u d))\)，\(\sum_{\kappa(r)} |L|^2=r\sum_g|w_i|^2\)，无跨 g 的人为独立。另一 u 位用 \(e_u(-A z/(r\ell))\) 的真实零均、倒数 \(\ell<u\) 单射，合 \(u,r,\kappa\) 得能量 \(\lesssim S^2N^2\)。这一次包括过去被 r 孔排除的 x，因为 \(A_r B\) 在整个 r 射影取均值；正是它的定义，不是更换权。全钟/原方向与 \(S^3H\) 的实半径给
\(S\,S^{-2}K^2(S^3H+N^2)S^2N^2/\mathcal R^2\lesssim H^3/N^2\)。
以上的实际初始均值 \(\sum G M=0\)，所以抽后这些确实是**相对零**的有号估计。两单的未中心输出都在 \(J_p=p+1\) 的概率二范中乘 p 一次，未重复领取另一处的 J。

在正的分开真素区间选 \(a\asymp C H/S,\ b\asymp C\)，常数固定令 \(b>\max c,\ a/b>2\max|\Delta/m|\)，两者大于所有 u,r,s,t，\(a\simeq NH\) 的最小指数近 .438，并非强迫 a 短于某真实外素。两素方向池面积
\(\mathcal V\asymp C^2 H/S\)，在任 c 的射影单类概率 \(\lesssim1/c\)；软尾令 a 稍扩 \(A^{2\epsilon}\)，不影响严格余量。按 native_ur_output (6) 的三个正射影块，在 (4) 乘 \(1+C^2/\mathcal V\lesssim S/H\)，两单项乘 \(1+(S^2+N^2)/\mathcal V\lesssim1\)，得
\[
 \begin{split}
 \mathcal R^{-2}{\mathbb E}\left|
   Z-\sum_c J_c G_c(a/b)\,D_c(a/b)\right|^2 &\lesssim A^{-.040182+o(1)},\\
 \mathcal R^{-2}{\mathbb E}\left|
       \sum_c J_c G_c(a/b)\,M_c(a/b)\right|^2&\lesssim A^{-.040182+o(1)}
 \quad(M=A_uB,A_rB,A_uA_rB).                                      \tag{5}
 \end{split}
\]
其中 (4) 的第一项乘 \(S/H\) 后 worst \(-.055910\)，非单位 u 轴及 proper 双档乘同量后是 \(H^3/N^2\) 的 \(-.040182\)，另一轴 \(-.098426\)。由此**同一** \(a,b\) 既保原 raw 图中真实 \(J_c1_{c|a m-b\Delta}\)，也允许用 \(D_c\) 替换到下面同一图，三次补偿各有真实均方。当前 \(|v|=(a m-b\Delta)/c\lesssim SH=K\) 且 \(v>0,\ c\equiv am/v(b),\ c<b\)；每一个真钟只给除数软多个完整 c，每给 \(m,v\) 唯一读 c。所有式只在此独立权父，未与前稿用更长 b 的已选个案叠用。可取共用线性安全误差 \(A^{-.019}\)。

#### 3. 同一条真实斜率上的双典型有号核

单类占位、两矩 (2) 与几何的真实全二/四正矩给同一样本可与 (5) 联选的正票
\[
  \sum_c|D_c(a/b)|^2\lesssim K^2,\quad
  \sum_c|G_c(a/b)|^2\lesssim CN,\quad
  \sum_c|G_c(a/b)|^4\lesssim CN^2 .
\]
如需也可加 raw 占位二票 \(\sum_c{\cal N}_c(a/b)^2\lesssim K^4/C\)。概率从真实 (a,b) 池取，固定数目或共同可积实模式可由积分二范三角与相应正票 Markov 共选；若模式不止一个，高低标签可逐模式依实际输入标注，不给任意样本后改变的原系数授予这些矩。完整中心有号的 Cauchy 基线已为
\[
 \frac{1}{\mathcal R}\sum_c J_c |G_c(a/b)D_c(a/b)|
        \ \lesssim\ \frac{H}{\sqrt S}\le A^{.003367+o(1)}.           \tag{6}
\]
不把正比量夸报为普遍负幂。以 \(G_*=\sqrt N,\ D_*=K/\sqrt C,\ L=A^{.008}\)，在同一真正选中的 c 表内，去掉 \(|G_c|\notin[G_*/L,G_*L]\) 或 \(|D_c|\notin[D_*/L,D_*L]\) 的并，只按选择后的这三份**真实正票**付绝对额。G 的低、高分别由点态及四矩给该支持的 \(\sum|G|^2\lesssim CN/L^2\)；D 低给支持 D 平方 \(\lesssim K^2/L^2\)，D 高则支持条数 \(\lesssim C/L^2\)，该支持 G 平方由原四矩 Cauchy \(\lesssim CN/L\)。于是去掉的总线性费用
\(\lesssim (H/\sqrt S)L^{-1/2}\le A^{-.000633+o(1)}\)，更安全可记 \(-.0005\)。只剩**同一实际外水平**上二者各在八千分之一指数内的有号交。在该短 b 样本上它有唯一无模糊的实整除写法
\[
 J_cD_c(a/b)=\sum_{x=(m,\Delta)} b_x
       \big[(u+1)1_{u|a m-b\Delta}-1\big]\,
       \big[(r+1)1_{r|a m-b\Delta}-1\big].                          \tag{7}
\]
含 \(r=s,t\) 者的 \(\alpha_r(x)=\infty\) 与所选有限单位不相等，故其第二括号恰是 \(-1\)，并未偷偷乘 0。\(G_c(a/b)\) 是原 \(Ag/d\) 的完整有号来源。真正未界的是这两个实际表在 (7) 的带号相干，**不是**原二/四正票本身，也不是每个 c 减去主值便会独立。没有据 (5),(6) 输出完整 31.16 结论。


## 三素 31.16：共斜率后保真实反密度的余因子

### 整个真实 t 匹配的一条共同有理斜率：不抽 u 或任何一端半素，异对的两整数余因子同用真实短 ℓ

从 determinantcolumnop §4 **已付原整数孔并取得整 $X_t$ 的未抽完整父**开始。用 determinantlocaloutputs (1)–(4) 已核的真局部射影大筛和零坐标支付；不先抽 determinantsourceline 的 $(u,s)$ 或 threepins 的 $p$，本稿反密度只有 $J_t=(r+1)(b+1)$，物理 $S$ 另计。此为另一份对原全幅的带号近似，不是将前者的两次反密度再叠上去。$t=rb\asymp S,\ r\asymp R,\ b\asymp B,\ C=NS,\ K=SH,\ \mathfrak B=N^2S^5$，真 $u,r,b$ 与内素各固定颜色如上篇。保完整原 $\Phi_u(x)$（包括均匀参照）、$w(\ell/P)$、四个真正 $j_i,\theta_i$、$\omega_t$ 与可积实模式。钉住书面输入 [#567(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md)、[#571(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md)、[#573(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)，非 Lean 闭合。

#### 1. 真实双钟固定一个完整 t 输出的正量；短 j 在 t 的非单位不误设为空

令两端的有向有理数为 $z_1=\alpha=\epsilon_1j_1/s_1+\epsilon_2j_2/s_2$ 和 $z_2=-\xi=-\epsilon_3j_3/s_3-\epsilon_4j_4/s_4$。真二者在 t 相等而在 u 的相位是其**差**。给定真 $u,t,x=X(u)\ne0$，用各自有号系数 $w_\lambda$ 记端表
\[
 V_i(u,t,x,a)=\sum_{\lambda\text{ 真标签}:z_i=a(t)}
                  w_\lambda\,e_u(\sigma_i xz_i/t),\quad
              a\in\mathbb Z/t,\quad \sigma_1=1,\quad\sigma_2=-1.
\]
原每胞的真复数是 $Z_t(a)=S\omega_t\sum_{u,x\ne0}\Phi_u(x)V_1(u,t,x,a)V_2(u,t,x,a)$；因此 $Z=\sum_{t,a}Z_t(a)$ 恰为原四钟带号幅。下文平方范用 $\Omega_+$ 代 $|\Phi_u|$，它在每 $x$ 的值有界，$S$ 包含在正量 $\mathcal E_i(t,a)=S\sum_{u,x\ne0}\Omega_+(x)|V_i(u,t,x,a)|^2$ 内。真全圈与实际非单位支由 twopairbridge (2) 给 $\sum_{t,a}{\cal E}_i(t,a)\lesssim C^2K^2$：这里各 $V$ 的离散 Fourier 范按 $t$ 归一，故 $S$ 正对应原 $S/t$ 的整 $X_t$。真 $t$ 因子对如由不同实 dyad 或次序给软重，按原色有序地分开；固定一个 $r,b$ 池时无重。

对每个实际 $(t,a)$ 有
\[
 \frac{{\cal E}_i(t,a)}{C^2 K^2/t}
        \lesssim \frac{SH}{N^2}+\frac1{E_{\min}},
                \qquad E_{\min}=A^{.166050}.                           \tag{1}
\]
证：如 localoutputs §2 按两真 $(s_i,j_i)$ 的公因子 $a_i$ 单独根范分拆，$g=a_ia_j$；写 $v_i=s_i/a_i,\ k_i=j_i/a_i$，得 $T=v_iv_j,\ \beta=\pm k_i v_j\pm k_jv_i$，$(T,\beta)=1,\ \beta\neq0$。原与 t 不交的颜色真实保。$\beta=aT(t)$ 后本原正第一坐标点 $(T,(\beta-aT)/t)$ 经实剪切的平方半径 $O(S^3H/(tg^2))$，读取 $\beta,T$ 以及两真有序短标签至多除数多（固定 $a_i,a_j$）。定 $v_j,k_j$ 和另一有号 $k_i$，置 $e=(|k_i|,t)$。实际有限同余为 $v_i(a v_j\mp k_j)=\pm k_i v_j(t)$；因 $v_i,v_j$ 是 t 单位，若有解则左括号的真公因数恰 e。因此 $v_i$ 落在模 $t/e$ 的一类，有 $O(1+(S/a_i)e/t)$ 个整数升举。该 $e|t$ 对应的实际非零 $k_i$ 至多 $O(H/(a_i e))$，无加一：有倍数时右方有常下界，无非零倍数时为空。这同时处理 $r|j_i,\ b|j_i$（非零 j 严格短于 t），不把真实双钟假作 t-本原。选择较长 $v_i$ 作未知，记其尺度 $V_*=\max(S/a_i,S/a_j)$。故总原表示、亦即整数点合并后的真平方能量至多
\[
                     \frac{K^2}{g^2t}\left(1+\frac{t}{V_*}\right)A^{o(1)} .
\]
固定 $t,a$ 时对真 u 用 #571(2) 素模对偶（也可用 #567）。有限 u 去均值可补零到无穷点，原 $x\ne0$ 完整 Parseval 正是此有限去均值；$z_i$ 与新斜率之间只是乘 t 加 a 的仿射双射。每个 u 的未归一 squared mass 对偶需除 $u+1\asymp N$；$\Omega_+$ 此处上包常数，实际物理和的 Parseval 再乘 $S u$。归一后固定 $a_i,a_j$ 的平方至多
\[
 \frac1{g^2}\left(1+\frac{t}{V_*}\right)
           \left(\frac1S+\frac{SH}{N^2g^2}\right).
\]
一枚 $a_i=1$ 时 $V_*\asymp S$。两枚均大时，各为真小素，$g\gg E_{\min}^2,\ V_*\gg E_{\min}$，故第二项的额外 $t/V_*$ 由 $g^2$ 吸收，第一项 $\ll1/E_{\min}$。对所有 $a_i,a_j$ 按根范合，仅 $\sum1/g$ 的软损。这是每一真 $(t,a)$ 的一致界，不假原 $\beta/T$ 在模 t 均布。

#### 2. 两小素的有限输出均值、三张真实幅度能量与同一原始标签

在每个 $u,t,x$ 各端的**有限 $a(t)$** 表作 $\widetilde V_i=(1-P_r)(1-P_b)V_i$，$P_r,P_b$ 各为其有限坐标的完整算术均值。物理 $z(r)=0,z(b)=0$ 正是相应均值。用 $\widetilde V$ 在定义中替 $V$ 得 $\widetilde Z_t(a)$。各 $P$ 的行 $\ell^1=1$，故逐 t 用 (1) 对**所有 a 同一上包**及根范三角，$\widetilde V$ 的每一单元也有 (1)。完备总谱正范仍收缩。原真端表与此新端表差的全正能量，按 localoutputs §3 的原短 $\ell$、真 $b\ell/r\ell/t\ell$ 整数读回及参照分别支付，至多
\[
                   C^2K^2\left(\frac{R+B}{FH}+\frac1{FH}\right).
\]
这里是**实际短权**下的和，$P_r,P_b$ 在每个固定 x 的整 t 二范正交，无需把已去掉的时刻标签再放入 #573 的新系数表。展开一侧差、另一侧原或投后表，先在每个 $(t,a)$ 内对真实 $u,x$ 作带 $\Omega_+$ 的 Cauchy，再跨 $t,a$ 作一次。得到真正的绝对缺陷和及原全绝对规模
\[
 \frac{\sum_{t,a}|Z_t(a)-\widetilde Z_t(a)|}{\mathfrak B}
 \lesssim \frac{H^2}{S}\sqrt{(R+B+1)/(FH)}
 \le A^{-.018360+o(1)},\qquad
 \sum_{t,a}(|Z_t(a)|+|\widetilde Z_t(a)|)\lesssim C^2K^2.              \tag{2}
\]
各 $(t,a)$ **先保所有内系数的符号、实际 $\ell$、$\omega_t$**；(2) 的全绝对是对这些复单元的和，不是对所有原标签取绝对。

写 $Z^r_r(a_r)=\sum_b\sum_{a_b(b)}\widetilde Z_{rb}(a_r,a_b)$，即真的在所有共 r 的 t 合成**一张 r 表**；同定义 $Z^b_b$。对每个真实 $r,a_r$，localoutputs §2 取这一固定 r 与单一 a 的 (2),(3) 逐项证明，用 $(T,(\beta-aT)/r)$ 及 $ub$ 两地的真本原对偶，给每端在 $z(b)\ne0$ 上
\[
 \sum_{b,a_b} {\cal E}_i\big(rb,(a_r,a_b);\ (1-P_b)V_i\big)
 \lesssim \frac{C^2 K^2}{R}\ (1+R/E_{\min})
                   \left(\frac1R+\frac{SH}{N^2}\right).
\]
先额外取 $1-P_r$ 亦保持（固定 $a_r$ 的减均值按真实全 $a_r'$ 的一致上界与 Jensen；不误说单胞必正收缩）。对两端 Cauchy 后即得 $|Z^r_r(a_r)|$ 同上界；互换 r,b 亦同。**这是先移除真实物理 b 零后的单元**；未去零的低导子不能套这份含 $1/R$ 的逐 r 引理。按 (2) 全绝对再乘单胞上确界一次得到
\[
 \begin{array}{ll}
 \mathfrak B^{-2}\sum_tJ_t\sum_{a(t)}|\widetilde Z_t(a)|^2
    \lesssim (H^2/S)^2(SH/N^2+1/E_{\min})
      \le A^{-.033448+o(1)},\\
 \mathfrak B^{-2}\sum_r(r+1)\sum_{a(r)}|Z^r_r(a)|^2,\
 \mathfrak B^{-2}\sum_b(b+1)\sum_{a(b)}|Z^b_b(a)|^2
    \lesssim (H^2/S)^2 A^{.001442}(A^{-.166050}+SH/N^2)
      \le A^{-.032006+o(1)} .
 \end{array}                                                            \tag{3}
\]
$1/R$、$1/t$（及互换后的 $1/B$）分别与真正 $J_r,J_t,J_b$ 只抵一次。全 c 数位并非按每个 t、每个 a 都有全真素等分布。(1)–(3) 数字使用 localoutputs 的同一 PQR 十六角；如有共同可积分实模式，先在相应正范作积分三角，再作下一节选择，不令样本依单个模式改动。

#### 3. 共同实素分数，不对所有 t 取独立种子

取两组定常数倍原正素数区间
\[
  m_0\asymp \sqrt{SH}\,A^{-.010},\qquad
  d_0\asymp S\sqrt{S/H}\,A^{-.010},\qquad
                    {\cal V}\asymp m_0d_0\asymp S^2 A^{-.020}.
\]
采用固定常数使 $m_0/d_0$ 超过所有真实 $\lvert z_i\rvert$ 的两倍（上界 $O(H/S)$）。实际 $d_0>\max(u,t,\ell,s_i)$、$m_0>\max(r,b,\ell,\text{各枚内小素})$、$m_0<u$，两素不同；可去除 $A$ 的素除数，只损软因子。对两个素区间独立均匀取样，正既约 $(d_0,m_0)$ 各自给不同真整数射线，族大小 $\gg {\cal V} A^{-o(1)}$。整个矩形经面积一伸缩落在平方半径 $O({\cal V})$ 的椭圆内。虽都是素，未向有限类索取素数等分布。尤其对每个固定真实 t,a，由 #567(1) 的单个射影类方向计数，因 $\mathcal V\gg t$，
\[
            \Pr[m_0/d_0=a(t)]\lesssim (1+{\cal V}/t)/{\cal V}
                                      \lesssim 1/t.                    \tag{4}
\]
软损照旧；不要求不同 t 的事件独立，更不称分数池在每模精确均匀。

为控制**有号原总和**的近似而非无符号量，定义在完整 $\mathcal L_t=\mathbb P^1(\mathbb F_r)\times\mathbb P^1(\mathbb F_b)$ 上 $f_t(a)=J_t\widetilde Z_t(a)$（两地有限时），任一无穷点给零。其全概率均值是 $\sum_{a(t)}\widetilde Z_t(a)$。现在的 $\mathsf A_r,\mathsf A_b$ 是分别含**无穷点**的全射影均值，与 §2 的有限 $P$ 不同。精确分解
\[
 f_t-\mathsf A_r\mathsf A_b f_t
   =(1-\mathsf A_r)(1-\mathsf A_b)f_t
        +(1-\mathsf A_r)\mathsf A_b f_t+(1-\mathsf A_b)\mathsf A_r f_t .
\]
第一份是模 t 双地本原，概率平方均值至多 $J_t\sum_a|\widetilde Z_t(a)|^2$。第二份须**先对所有 b 合**，于是为 $(1-\mathsf A_r)$ 作用于有限点 $(r+1)Z^r_r(a_r)$、无穷点零；概率平方均值不超 $(r+1)\sum|Z^r_r|^2$。第三份同理。真实调制与 $\omega_{rb}$ 都在 $Z$ 之内，不把各不同 t 的低导子函数假当正交。

由 #571(2) 在上述实椭圆的正射线权（真盒上有下界），分别施于真双素 t、真单素 r、真单素 b 三族后除以实际两素池数目。三族各自的系数为 $O(1+S^2/{\cal V})$、$O(1+R^2/{\cal V})$、$O(1+B^2/{\cal V})$；两小档后两项均 $O(1)$。结合 (3) 与三项根三角，围绕未抽中心的复平方
\[
 \mathfrak B^{-2}\mathbf E\left|
  \sum_tJ_t\widetilde Z_t(m_0/d_0\bmod t)-\sum_{t,a}\widetilde Z_t(a)
                         \right|^2
       \lesssim A^{-.013448+o(1)}+A^{-.032006+o(1)} .                  \tag{5}
\]
不是把两素池的条件均值强写为原中心。原标签必须在选择之后恢复；由 (2),(4)，真正 $\mathfrak B^{-1}\mathbf E\sum_tJ_t\big|Z_t(m_0/d_0)-\widetilde Z_t(m_0/d_0)\big|\lesssim A^{-.018360+o(1)}$。可对 (5) 和这一**一次幂的正误差**及有限个事前原测试共同 Markov。于是存在同一对真素使
\[
 \left|Z-\sum_t(r+1)(b+1)\, Z_t(m_0/d_0\bmod t)\right|
                   \lesssim\mathfrak B A^{-.0065+o(1)} .               \tag{6}
\]
(6) 全部是未去有限均值的原标签，$J_t$ 只在实际样本乘一次，不把概率 $1/t$ 当新净节省。同一真分数适用于所有 $u,r,b$；相邻 t 有共素也已由上述两个一素合表实付。

#### 4. 真正成对的共同余因子与有号余项

在 (6) 的原两端分别写 $z_i=\beta_i/T_i$ 为实际既约有理数（有向，故第二端已经取负）。对每宗真实标签，$0<m_0T_i-d_0\beta_i\asymp m_0T_i$ 的常数门由第 3 节事前选择保证；所选真胞恰给
\[
  t\,y_i=m_0T_i-d_0\beta_i,\qquad y_i>0,\quad (y_i,T_i d_0)=1,
            \qquad \frac{\alpha+\xi}{t}
                 =\frac{y_2/T_2-y_1/T_1}{d_0}.                       \tag{7}
\]
$(y_i,T_i)=1$ 用 $(T_i,\beta_i)=1$ 及 $d_0,t$ 均为其真单位；模 $d_0$ 有 $ty_i=m_0T_i$，所以 $y_i$ 在 $d_0$ 单位。反过来若给定真 $(T_i,y_i)$，$t=m_0T_i/y_i(d_0)$ 且原正 $t<d_0$，全图 t 唯一；继而 $\beta_i$ 唯一。未把不同公因子拆分的原标签数假作 1。给定原标签 $(s,j;s',j')$，其可用的所有真实 t 又只是同一个非零整数 $m_0T_i-d_0\beta_i$ 的除数，总软多；给每个真实 t 未约掉的原双钟标签总数亦 $O(K^2/t) A^{o(1)}$，证法是在原 $s_i,s_j\asymp S$、$j_i$ 尺 $H$ 直接用 §1 的 $e=(j_i,t)$ 恰好补回的整类读数。两侧的 $T_i$ 互素且 $T_i>1$（每个非零 $j_i<s_i$ 至少留一枚内素），因而 $y_1/T_1=y_2/T_2$ 的有理字面真等并不发生，但模 u 相等仍可发生，此时 $\mathcal K_u(0)=0$。

(6) 的难项准确是物理 $S$ 乘 $\sum_{u,t} J_t\omega_t$ 和这两宗真实短标签、真实 $\mathcal K_u((y_2/T_2-y_1/T_1)/d_0)$；原 $\ell$ 短帽与减去的均匀项都保。**t 已从这个 u 倒数的分母消去，外面仍有完整 $J_t$。** 两标签的 (7) 是同一 $m_0,d_0$ 下的两真整除条件，而非把原只有 $t|(\alpha+\xi)$ 的一般标签拆成两份互相独立的同余。选中的有号和本身尚无全量负幂；不将 .0065 的近似误差当作原全目标的省量。

### 同一外有理分数的两个真正余因子：整相等与整短既约比，实际 ℓ 带号在放大图内支付

只接 determinantcommonoutput (1)–(7) 未再作两端标签取样的同一比较。沿用该稿已双审的原物理 \(S\)、完整 \(\Phi_u\)、两真素池 \(m\asymp M_0=\sqrt{SH}\,A^{-.010},\ d\asymp D_0=S\sqrt{S/H}\,A^{-.010}\) 及唯一反密度 \(J_t=(r+1)(b+1)\asymp S\)；\(t=rb,\ K=SH,\ \mathfrak B=N^2S^5\)。\(d\) 比所有真 \(s_i,t,u\) 大，\(m<u\) 且比任一内小素及真实 \(\ell\) 大，两素不同。素池大小 \(\gtrsim M_0D_0 A^{-o(1)}\) 即足，不假模上素数等分布。这里证明的不是另一份无号稀化：是在同一真正放大的有号表中付**两个整数余因子本身**相等或短正比的量。一般高分母比仍开。

#### 1. 既约的真实整数与单一 t 回读

令原真 \(0<|j_i|\lesssim H,\ s_i\asymp S\) 为各有两枚真内素的分色半素，八枚互不相同。令 \(g_i=(s_i,|j_i|),\ v_i=s_i/g_i,\ h_i=j_i/g_i\)。每个 \(g_i=1\) 或等于该槽一枚真小素（\(0<|j_i|<s_i\)），每个 \(v_i>1\)、\((v_i,h_i)=1\)。在实际有向号下写两端 \(z_i=\beta_i/T_i\)，\(T_1=v_1v_2,T_2=v_3v_4,\ \beta_1=\pm h_1v_2\pm h_2v_1,\ \beta_2=\pm h_3v_4\pm h_4v_3\)，\(z_2\) 已含相反号。各自 \((\beta_i,T_i)=1\)，且 \((T_1,T_2)=1\)。每个 \(T_i\) 至少仍有两枚不同的实际内素。保按原 \(s_i,j_i\) 给的系数，不把不同 \(g_i\) 的原标签误合成一个。

被选的原真胞满足
\[
  t y_i=mT_i-d\beta_i,\quad y_i>0,\quad y_i\asymp M_0 T_i/S,\quad
   (y_i,d T_i)=1,\qquad \frac{z_1-z_2}{t}=\frac{a}{D},\
   D=T_1T_2,\quad a=\frac{\beta_1 T_2-\beta_2T_1}{t}\ne0.             \tag{1}
\]
这里选 \(m/d\) 的实常数超过全部 \(|z_i|\) 的两倍，故 \(0<y_i<T_i\)；\(t,d,m,T_i\) 在必要处的单位性来自真外色、\(m,d\) 素且分尺度。尤 \((a,D)=1\)，因为任一 \(p|T_1\) 余下 \(\beta_1T_2\) 单位，另一端同理。每个给定左原标签在固定 \(m,d\) 时可能的真 \(t=rb\) 只是非零整数 \(mT_1-d\beta_1\) 的软多真除数分解。

还可从一个真约分输出 \(a/D\) 读回图：固定有序分拆 \(T_1 T_2=D\) 后，
\[
 y_1=[-d a/T_2]_{T_1}\in(0,T_1),\qquad
 y_2=(d a+T_2 y_1)/T_1,\qquad
 t\equiv mT_1/y_1\pmod d.                                               \tag{2}
\]
取最小非负代表，零不发生；真实 \(0<t<d\) 故唯一。这里 \(t y_1=mT_1(d)\) 的三数 \(t,m,T_1\) 都在 d 单位，因此 \(y_1\) 也为单位，未扣一份坏样本。两个 \(\beta_i\) 随后唯一。定四个**实际** \(g_i\) 时，每 \(T_i\) 的有序分解只有除数多，各 \(h_i\) 短于自己的 \(v_i\)，从 \(\beta_i(v_i)\) 与真实符号至多常数个升举，故始终是此固定层的软重，而非跨所有 \(g_i\) 声称无重。后面的计数直接按原已分色标签，不需要这句的跨层延伸。

#### 2. 两真余因子相等的格计数；同一证明给完整短比

设 \(1\le Z\le A^{.030}\)，为所有互素真正整数 \(1\le b_1,b_2\le Z\) 取原事件 \(b_1 y_1=b_2 y_2\)。每个实际有序正比只有一对这样的最简系数；\(Z=1\) 即整 \(y_1=y_2\)。由 (1) 得
\[
  b_1T_1-b_2T_2=d k,\qquad b_1\beta_1-b_2\beta_2=m k,                \tag{3}
\]
其中 \(k\) 有号且非零：若第一差为零，则 \(T_1|b_2\)，但每枚幸存内素均 \(>Z\) 且 \((T_1,T_2)=1\)。因 \((m,d)=1\) 得真实同一整数 k。进一步 \((k,b_1 b_2 T_1T_2)=1\)：若 \(p|k,T_1\)，从第一差知 \(p|b_2T_2\)，而 \(T_2\) 与 \(T_1\) 互素、\(p>Z\ge b_2\)；若 \(p|k,b_1\)，由 \((b_1,b_2)=1\) 得 \(p|T_2\)，又 \(p\le Z\) 与每枚幸存内素矛盾。换边相同。这逐素证法不要求 k 本身平方自由或为素。

先在四个 \(g_i=1\) 的真实层，故 \(v_i\asymp S,\ 0<|h_i|\lesssim H\)。此时 (1) 给 \(b_1\asymp b_2\)，即使原两端常数窗口不相同也只改变比较常数。固定这对比和真实 \(v_1,v_2,h_1,h_2\) 后，
\[
  1\le |k|\lesssim ZS^2/D_0\ll\min(S,H^2),\qquad
 b_2 S\ll D_0 .
\]
固定 k 与 \(v=v_3\)（它已在模 \(|k|\) 单位），\(v_4\equiv C/\!v\ (|k|)\)，其中 \(C=b_1T_1/b_2\) 是单位。真素 d 窗使
\(\lvert b_1 T_1-b_2 v v_4\rvert\lesssim |k|D_0\)；故 \(v_4\) 只在长度 \(O(|k|D_0/(b_2S))\) 的一段内，有 \(O(1+D_0/(b_2S))\ll D_0/(b_2S)\) 个整数升举。固定其一后 d 已唯一。第二个式的必要条件为
\[
      \pm h_3 C/\!v \ \pm h_4 v= b_1\beta_1/b_2\pmod{|k|}.             \tag{4}
\]
这里右方可为任意真实一类；原真 \(m=(b_1\beta_1-b_2\beta_2)/k\) 若不在素池则没有样本。只为正计数上包时可对每满足 (4) 的原四标签计一候选 m。

说明 (4) 的两个短坐标不会因特殊斜率普遍损一整个 H。对模 \(K'=|k|\) 每个单位 v 的齐次格的无穷范首极小记 \(\lambda_v\)。任何平移在真实 \(O(H)\) 方盒中的格点数
\[
                   \ll 1+H^2/K'+H/\lambda_v .
\]
证明可取该格的最短向量（在格内本原），平行格线间的欧氏距 \(\asymp K'/\lambda_v\)，沿线间距 \(\asymp\lambda_v\)；用 \(\lambda_v\ll\sqrt{K'}\) 把乘积展开的另一项吸入。对 \(L<K'\)，若 \(\lambda_v\le L\)，存在两个都非零的整数 \(i,j,\ |i|,|j|\le L\) 使 \(i v^2=\pm Cj(K')\)。任一坐标为零会因 \(C,v\) 单位迫另一个是 \(K'\) 倍。令 \(e=(i,K')=(j,K')\le L\)。约去 e 后，在 \(K'/e\) 的单位群求平方根；任意奇素幂至多两个、2 幂至多四个，因此全模至多 \(A^{o(1)}\) 根，回 \(K'\) 至多 e 次升举。故满足的 v 类数至多
\[
 A^{o(1)}\sum_{e|K',\ e\le L}e(L/e)^2\lesssim L^2 .
\]
按 \(L\le O(\sqrt{K'})\) 倍段合给 \(\sum_{v(K')^*}1/\lambda_v\lesssim\sqrt{K'}\)；有界 \(K'\)（含 1）直接计。实际 \(v_3\asymp S\gg K'\) 至多 \(O(S/K')\) 个每类升举；\(H^2\gg K'\) 后，所有这些 v 合计，(4) 的任意陪集点数总和 \(\lesssim S H^2/K'\)。该估计只在正数账里扩大 v 的真半素支，未称个别 v 的格点均匀。

因此对一对规定的比，真实“原四标签与 \(m,d\) 试验”总次数上界为
\[
  (S^2 H^2)\sum_{1\le |k|\lesssim Z S^2/D_0}
      \frac {D_0}{b_2S}\frac {S H^2}{|k|}
       \ \lesssim\ \frac {D_0 S^2H^4}{b_2}.                            \tag{5}
\]
对每次再读可用的 \(t\) 只有非零 \(mT_1-d\beta_1\) 的软多除数。除以真实独立两素池的大小，并合 \(b_1\asymp b_2\)：每个 \(b_2\) 只 \(O(b_2)\) 个正 \(b_1\)，恰消 (5) 的 \(1/b_2\)，不是给全部 \(Z^2\) 对同价。全本原层期望标签数（已含所有真 t）故 \(\lesssim Z\,S^2H^4/M_0\)。

#### 3. 原每槽 j 的非本原分支；真正有号 ℓ 成本

一般 \(T_i\asymp S^2/\prod_{\text{该端}}g_j\)。因 \(y_1/y_2\asymp T_1/T_2\)，而每枚非平凡 \(g_j\) 的指数在 \([.166050,.167492]\)，短比 \(b_1,b_2\le A^{.030}\) 强迫两端消掉的实际素数个数相同。确从零到一的最小比为 \(A^{.166050}\)，从一到二至少 \(A^{2(.166050)-.167492}\)，均严格大于 \(Z\)（真 dyad 常数无碍）。故非本原层至少两个原槽有 \(g_j>1\)，不是从另一个比较借来的已付有号子集。

对任一这样的槽，原标签总数 \(\lesssim K/E_{\min}\), \(E_{\min}=A^{.166050}\)：按真 \(p=g_j\) 数 \(q\lesssim S/p\)、非零 \(h_j\lesssim H/p\) 无加一（太短就空），再合 \(\sum_{p\ge E_{\min}}p^{-2}\lesssim1/E_{\min}\)。另两槽至多各 K；故全四标签 \(\lesssim K^4/E_{\min}^2\)。对每个标签与每个互素比，(3) 第一差非零，故约分 \((b_1\beta_1-b_2\beta_2)/(b_1T_1-b_2T_2)\) 强迫唯一有序正素对 \(m,d\)，不作“素数在进程均匀”假设；符号、范围或其他真实门不合就没有命中。在这固定真分数下 t 仍只除数多。此层所有比的期望标签数至多 \(Z^2 K^4/(E_{\min}^2 M_0D_0)\)。

回原带号式：每组真实标签、t 和样本先合整原 \(\ell\) 帽及其均匀参照，不在此前取模。\(u|a\) 时 \(\mathcal K_u(a/D)=0\) 精确；其余 \((AuD,a)\) 不必为一，但 \(u\nmid Aa/D\)，真 \(D\) 在 u 单位。对数目 \(O(N)\) 的真实素 \(u\)，每个非零输入用
\[
 \frac{P}{u}\sum_{h\in\Bbb Z}\widehat w(hP/u)\,
   S(h,-Aa/D;u)-\frac{P_w}{u-1}c_u(a)
      \ll\sqrt N .
\]
\(S(0,\cdot;u)=-1\)，非零用经典素模 Kloosterman 界；\(P<u\) 且真实帽使 \((P/u)\sum|\widehat w|\ll1\)。这正是 (1) 的 z 差及未抽 \(\Phi_u\)，不是把 \(\ell\) 改为不相关的自由相位。原所有 \(j,\theta\)、\(\omega_t\) 和行权只在此后按其一致模界用。若带另外的实模式，只取原共同可积且对 \(\ell/P\) 有所需一致导数包的模式再积分；不许事后按 \(\ell\) 改真实内标签掩码。可同时保任意一致有界的条件，前提是其对每个真 \(u,t,m,d,\{s_i,j_i\}\) 已定、**不依** \(\ell\) 或均匀参照的物理 \(x\)，两项用同一乘子。

每个标签的绝对（仅指**完整有号 ℓ** 之后）至多 \(O(N^{3/2})\)，还要乘真正物理 \(S\) 和 \(J_t\ll S\)。对所有实际短比与真分支包一起得
\[
 \frac{\mathbf E\,|\text{(6) 的样本幅中上述原比之和}|}{\mathfrak B}
 \ \lesssim\
 Z\frac{H^4}{S M_0\sqrt N}
 + Z^2\frac{S H^4}{\sqrt N\,E_{\min}^2 M_0D_0}.                       \tag{6}
\]
左边的 (6) 指前稿共同抽样式；这里甚至可在完整 ℓ 之后先对四标签、比及 u 取模再合。角为 \(\nu=.275278/.275298,\pi=.499572/.499592,\eta=.061686/.061706,j_0=.166050\) 或 \(\pi/3,\ \sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1\)。十六共角中第一项 \(Z=1\) 最高 \(-.032479\)；第二项 \(Z=1\) 最高 \(-.102739\)。\(Z=A^{.030}\) 仍分别 \(-.002479,-.042739\)，且 \(ZS^2/(D_0\min(S,H^2))\le A^{-.041702}\)、\(ZS/D_0\le A^{-.041702}\) 证第 2 节真长度。余量可保 .0320 / .0022。与前稿 (5) 复平方及真实缺陷一次幂一起作有限次 Markov，故**同一**对真实 \(m,d\) 仍给原有号全幅的 \(-.0065\) 近似，且样本里全部 \(y_1=y_2\) 及全部短比（分别作为正票）达到上述线性界。没有再除 \(J_t\) 或给放大后的整个样本配一个虚构的正均值。

**未付者**是两个真正余因子的既约正比高度大于 \(A^{.030}\) 的有号补部；既约正输出的注入 (2) 未估它与真实短 \(\ell,u\) 矩阵的相消。此稿不把原 unweighted 冻结引理称为已证。

### 同一共同余因子图上的真完整 u、ℓ 响应：全宽二矩、原槽测试及高响应整尾

此稿在 determinantcommonoutput (6),(7) 和 determinantnumeratorratio (1),(2) 的原图内。给定该真正素池内任一 \(m,d\)，不再抽取内外变量。原目标仍是有号线性和，而非下面的二矩。沿原 \(S,\ J_t=(r+1)(b+1)\asymp S,\ \mathfrak B=N^2S^5,\ K=SH,\ P=N/F\)。外 u 是真素，\(u\perp Atd\) 及各内模，\(x\in\mathbb F_u^*\)，保原真实短 \(w(\ell/P)\) 与均匀减项
\[
 \Phi_u(x)=\sum_{\ell:\ x=-A/\ell(u)} w(\ell/P)-P_w/(u-1),
 \qquad K_u(v)=\sum_{x\ne0}\Phi_u(x)e_u(xv).
\]
真 \(\ell\) 短于 u 因而 \(\|\Phi_u\|_\infty\lesssim1,\ \sum_x|\Phi_u(x)|^2\lesssim P\)（含均匀参照），\(K_u(0)=0,\ |K_u(v)|\lesssim\sqrt N\)；最后只用原短帽完整 Poisson/Weil。实模式须先按原统一可积光滑包络分离，各数值按模式根范/绝对积分恢复，不许任依内标签改真 u 供应权。

#### 1. 真复方向，两端真实标签平方能量

对每个真 \(t=rb\) 的选定有限输出 \(\alpha_t=m/d(t)\)，令 \({\cal L}_{i,t}\) 是原第 i 端的所有实际两钟标签，含 \(g_j=(s_j,|j_j|)\) 的各可能层。每记录的有向约分 \(z_\lambda=\beta/T\) 的 \(\beta,T\) 和各原槽如前文，故 \(z_\lambda=\alpha_t(t)\)（第二端已整体取反）。令
\[
 \Psi_t(\lambda,\mu)=\sum_{u\asymp N\ {\rm true}}\gamma_{u,t}
       K_u((z_\lambda-z_\mu)/t).
\]
以下 (1)–(3) 对任意真 \(|\gamma_{u,t}|\le1\) 成立，不能依 \(\lambda,\mu,x,\ell\)；实际可取原 \(\gamma_u\) 或 1，\(\omega_t\) 在原样本线性和外。每个有号或非负的原标签权 \(\lambda\mapsto A_{t,\lambda},\ \mu\mapsto B_{t,\mu}\) 可分别有界，允许取原 \(j,\theta,s\) 权，也可依当前真 t 和选定 \(m,d\)，但与 \(u,x\) 无关。以下的全图二矩还允许两侧乘不同的复权；点态模上界只在 Cauchy 后使用。

记 \(L_{i,t}=\# {\cal L}_{i,t}\)。原未约分四标签的真 t−类计数（commonoutput §1、§4）及每个原标签只出现在 \(mT-d\beta\ne0\) 的除数多个 t，给
\[
 \max_t L_{i,t}\lesssim K^2/S,\qquad \sum_t L_{i,t}\lesssim K^2,\qquad
                  {\cal N}_*:=\sum_t L_{1,t}L_{2,t}\lesssim K^4/S.
\]
不同 t 没有被当成两次独立采样。给每个 t 取 \(\alpha_t\) 的一个固定整代表。对 (T,β) 取
\(q_\lambda=(\beta-\alpha_t T)/t\)；\((T,q_\lambda)=1\)，而 \(z_\lambda/t=q_\lambda/T+\alpha_t/t\)。每 t 的全部 \((T,q_\lambda)\) 经同一行列式 1 的实剪切、伸缩，在平方半径 \(O(S^2H)\) 椭圆（因 T≤O(S²)、原 \(|\beta|\lesssim SH\)、指数 t 的射影格）。固定每槽公因子**大小层** \(g_j\asymp E_j\) 或 \(g_j=1\)，记 \(G=E_1E_2\)，则面积实际至多 \(O(S^2H/G^2)\)；\(g_j\) 仅 1 或内小素。给真实方向和各 \(g_j\) 的**值**，按 T 的有限分色因子分拆，\(\beta\) 读回每个真实 \(j_j/g_j\bmod s_j/g_j\)，短于模，所以只除数多原像。允许大小层的全部实际 \(g_j\) 只增 \(O(G)\) 最大重数。另一方面，原每槽 \(s_j=g_j v_j,\ j_j=g_jh_j\) 的总记录数 \(\lesssim K/E_j\)（非零倍数支与 \(\sum_{p\sim E_j}1/p^2\lesssim1/E_j\)）；合所有 t 不增过软重。因此对合成的真方向系数 \(c_{i,t}(v)\)，无论有号或用绝对原权，
\[
  \sum_t\sum_{v=(T,q_\lambda)\ {\rm primitive}} |c_{i,t}(v)|^2
     \lesssim G(K^2/G)\lesssim K^2.                                     \tag{1}
\]
依各层和各符号最终用软数个 Hilbert 三角，不借只对一个 \(g_j\) 成立的假统一。注意各端本原方向是真不同正有理数，不是所有 \(\gcd(s,j)>1\) 也自动无重。

#### 2. 真平方的三个部分；对原内侧权的整幅协方差

对 \(Q=u\) 或 \(Q=u u'\)（不同真素），各固定 t 作 \(F_{i,t,Q}(h)=\sum_v c_{i,t}(v)e_Q(h v_2/v_1)\)，绝不合不同 t 的格。由 [#571(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md#L42-L57) 的对偶，有
\[
 \sum_{t}\ \sum_{Q}\ \sum_{h(Q)^*}|F_{i,t,Q}(h)|^2
       \lesssim (Q_{\max}^2+S^2H)K^2.
\]
确切归一：将固定 t 的真实本原方向合成各有限斜率的未归一表 \(A_Q\)，在无穷点补零。完整本原加性频 \(h\) 的平方和是 \(Q\sum_z |P_{\rm fin}A_Q(z)|^2\)，其中 \(P_{\rm fin}\) 在每个素坐标取有限去均值。零延拓后其像属于完整射影逐素零均空间，有限子空间范不超全射影投影范；#571 对偶的权是 \(J_Q\ge Q\)，真方向每一个在正实射线范中有下界。先给各 t 及实际大小层用该式，后合 (1)。\(h\) 在两处任一为零时**不**可这样套双素本原筛。

令 \(\Delta_t=\sum_u|\gamma_{u,t}|^2\sum_{x(u)^*}|\Phi_u(x)|^2\lesssim NP\)。则原两端任意上述真复权均有
\[
 \begin{split}
 \bigg|\sum_t\sum_{\lambda,\mu}A_{t,\lambda}B_{t,\mu}
                   (|\Psi_t(\lambda,\mu)|^2-\Delta_t)\bigg|
 &\lesssim K^2\{N^4+S^2H+P(N^2+S^2H)\}\\
 &\le A^{-.074572+o(1)}\,NP K^4/S.                                    \tag{2}
 \end{split}
\]
证明：把 \(K_u\) 的**真中心化有限谱**打开。这是一个局部二矩的审计，不是已完成的有号线性结论。
* 若 \(u\ne u'\)，两个非零 \(x,x'\) 合成模 \(Q=u u'\) 的 \(h=xu'-x'u\)，在两处均为单位且 (x,x′) 到这些 h 双射。两侧的共同仿射 \(\alpha_t/t\) 相互抵消，原两个端表仅各取 \(F_{i,t,Q}(\pm h)\)，不将 t 在一端换掉。真实 \(\gamma_{u,t}\bar\gamma_{u',t}\Phi_u(x)\overline{\Phi_{u'}(x')}\) 在逐个 t 的有界系数可于端表 Cauchy 前取模。双素按有序原素至多两次，先在同 t 后合 t，仅一次上述 \(Q_{\max}\lesssim N^2\)。
* 若 \(u=u', x\ne x'\)，真频 \(h=x-x'\ne0\)；同 u 的系数是完整相关 \(\sum_x\Phi_u(x)\overline{\Phi_u(x-h)}\)，在零点两端原来都补零。其模由 Cauchy 至多 \(O(P)\)，不是擅称独立率 \(P^2/u\)。只于是实际素 u 的非零加性频才用 \(Q_{\max}\asymp N\)。此项相对于 \(NP K^4/S\) 的 16 角最坏 \(-.111814\)。
* 恰 \(u=u', x=x'\) 的一整支是 \(\Delta_t\) 乘两表原复质量的乘积；没有把这项取为另一个 \(\ell\) 概率、再次除 u，或用值 1 代 \(\sum|\Phi_u|^2\)。

全表真实非负记录下，特别
\[
 \sum_{t,\lambda,\mu}|\Psi_t(\lambda,\mu)|^2
       =\sum_t \Delta_t L_{1,t}L_{2,t}
                +O\!\left(A^{-.074572+o(1)}NP K^4/S\right).            \tag{3}
\]
这里是原标签整高/低 y 比都在的测度，不是所有有理射线的均匀测度；若只取宽比，取非负量子集仅能说 (3) 给上界，不能把 (2) 的相对点误差套任意跨两端掩膜。可使两次 supplier 分别用不同事前 \(\gamma,\Phi\) 与共轭，其对角是相应真实相关、其余同证。原始 \(S J_t\) 回线性预算须再 Cauchy；即使在 (3) 的实际整表上，
\[
 \frac{S^2}{\mathfrak B}\sum_{t,\lambda,\mu}|\Psi_t|
   \ \lesssim\ \frac{H^4\sqrt{NP}}{N^2}
                  \le A^{+.381483+o(1)},                               \tag{4}
\]
虽优于逐标签 \(N\sqrt N\) 的 \(+.542903\)，仍非过线，也不优于对原两包一起保符号的既有正母尺度。真正缺的是内侧原系数与 \(\Psi_t\) 的线性相关。

#### 3. 全高响应的真实线性支付：需要原 u 供应权与 t 分离

现在加强量词的**假设**而不是从 (2) 中删掉 t：取 \(\gamma_{u,t}=\gamma_u\)（或已事先把有界 \(\rho_t\) 放在原 \(t\) 权）。原无测试四钟有此情形，\(\gamma_u=1\) 即可。若原实因子是 \(\gamma_u(\theta)\rho_t(\theta)\) 的共同可积叠加，按每个真实已分离模式独立定义下述高响应并最后按同一可积包络合；这不给任意事后依 t 改整个 \(\gamma\) 向量的门。此时 \(\Psi_t(\lambda,\mu)=\Psi(a/D)\)，其中 \(a/D=(z_\lambda-z_\mu)/t\) 的两个原整数由 numeratorratio (1) 给，\(a\ne0,D>0,(a,D)=1\)。\(t\) 只通过这个真实方向进入 supplier，不再直接进 \(\Psi\) 的系数。

给所有真实素 \(u\asymp N\) 的完整独立射影概率空间各令 \(Y_u(z)=\gamma_u K_u(z)\) 在有限点按原值，在无穷补零。局部均值严格零：有限 \(z\) 合时每个真 \(x\ne0\) 的完整频均值为零；局部平方均值 \(\lesssim P\)，局部上确界 \(\lesssim\sqrt N\)。这是构造 #571 的系数，不假原 a/D 实际命中彼此独立。固定整数 \(k\ge1\)。将 \(F=(\sum_uY_u)^k\) 在这整个直积上**准确**按局部均值及其正交补分成 \(F=\sum_Q f_Q\)，具体为每个子集 \(I\) 取
\[
  f_{\prod_{u\in I}u}
   = \prod_{u\in I}(1-\mathbb E_u)\prod_{u\notin I}\mathbb E_u\,F .
\]
因为每一原单项至多依 k 个不同素，非零的 \(I\) 有 \(\# I\le k\)，\(Q\ll N^k\)；空集给 \(f_1=\mathbb EF\)，不能丢。有公共/重复 u 的局部高次会同时进入本原和低导子部分。完整直积的正交等式给
\[
 \sum_Q E_Q(f_Q)=\mathbb E|\sum_uY_u|^{2k}\lesssim_k (NP)^k.
\]
确实展开 \(2k\) 个真实因子（含共轭），只出现一次的局部均值为零；某实际 u 有重数 \(h\ge2\) 时其局部绝对矩 \(\lesssim P N^{(h-2)/2}\)。含 \(b\le k\) 个不同实际 u 的项至多 \(O_k(N^b)\)，总 \(\lesssim N^kP^b\)，故上式成立。写在积分概率范里是为了**完整合回**所有 lower-conductor 的真实均值，不是只留 k 枚互异素一项。\(f_Q\) 各地本原，\(Q=1\) 的真常量按 #571 的常数模照计。

现固定四个 \(g_i\) 的**大小层**，\(G=\prod_{i=1}^4 E_i\)，并把符号/实 dyad 固定。原记录的约分 \((D,a)\) 在 \(D\lesssim S^4/G,\ |a|\lesssim S^2H/G\)，可置平方半径 \(O(S^6H/G^2)\) 的面积 1 形变椭圆。由 #571(2) 对上述 \(f_Q\)（含 1）得
\[
 \sum_{\substack{D>0,\ |a|\lesssim S^2H/G\\D\lesssim S^4/G,\ (D,a)=1}}
         |\Psi(a/D)|^{2k}
 \ \lesssim_k (S^6H/G^2+N^{2k})(NP)^k .                               \tag{5}
\]
这里对新出现 \(u|D\) 的一般本原方向在该地取上面定义的无穷点，真实原 \(D\) 不含 u。这一次才在正矩放宽到整个真实高度盒，不施于原线性和。共素 \(Q\) 之间的交早由 #571 的完整本原输入和 ANOVA 处理；没有假称原真实素 \(u\) 在短 \(\ell\) 或在每个 \(a,D\) 上独立。

另一方面，在这**同一**所选 \(m,d\) 上，每个实际有向约分 \((D,a)\) 的全部原四钟实现（含 t）至多 \(G A^{o(1)}\)。关键不是只报 \(D\) 的除数多：先取 \(T_1T_2=D\) 的有序真分拆，再用 numeratorratio (2) 的 \(0<y_1<T_1,\ 0<y_2<T_2\) 实回读，\(t=mT_1/y_1\bmod d,\ 0<t<d\) 真唯一；然后两 \(\beta_i\) 及全部缩小的 \(v_i,h_i\) 只有除数多。最后真实取消的素 \(g_i\) 可各在已给大小层选，全部最多 \(O(G)\)，并按每个原标签付实际权。**若不用这份共同的数论回读而逐 t 另读，(5) 的高值付款会虚少一份 S。**

因此即使保任意事后高 y 比或其它内标签的子集（但须在全体 u、ℓ 已合到同一 \(\Psi(a/D)\) 之后作；不得对不同 u 分别切），真实线性幅中整个 \(|\Psi(a/D)|\ge\Lambda\) 之绝对代价有
\[
  \frac{S^2}{\mathfrak B}\sum_{\substack{\mathrm{真四钟标签}\\
                  |\Psi(a/D)|\ge \Lambda}} |\Psi(a/D)|
   \lesssim_k
   \frac{G\,(S^6H/G^2+N^{2k})(NP)^k}
            {N^2 S^3\,\Lambda^{2k-1}} .                                \tag{6}
\]
\(S^2\) 真来自物理 \(S\) 和 \(J_t\ll S\)，未取第二个样本平均或另加 \(1/t\)。尤其适用于任何一次已选的 m,d，包括与 numeratorratio 的真短比付款共同选的那一对；故先付短比后，宽比之内的这个高响应部分也有真实原权上界。对剩余低、中响应没有类似结论。

例如按被消去的真实内素槽数 \(r_0=0,1,2,3,4\)，分别可取以下 \((k,\log_A\Lambda,\text{相对上界指数})\)：
\[
 (4,.382,-.007244),\quad(3,.394,-.005278),\quad
 (3,.391,-.007384),\quad(2,.379,-.004548),\quad(2,.411,-.004524).
\]
这是对 commonoutput 原 PQR 十六角逐角计算，保守同用
\(G\le A^{.167492r_0+o(1)},\ G^{-2}\le A^{-.332100r_0+o(1)}\)，纯幂公式为
\[
 .167492 r_0 + \max(6\sigma+h-.332100r_0,2k\nu)
       +k(2\nu-f)-2\nu-3\sigma-(2k-1)\log_A\Lambda .
\]
四阶、六阶、八阶都是原整个 u 供应量的矩；给定这些阈值时实际左项是**全外真 u 及原短 ℓ 已有号合成后的线性高尾**，不是把 \((NP)^k\) 本身当作原幅省量。全宽二矩 (2),(3) 与本节分离高尾 (5),(6) 的量词不同。尚未控制位于实际中段的带号四钟配对，也未证明冻结目标。


## 第一盒：未切双源的原同位与 p 方差

### 未移整物理源：真实 n 的模 w 整同位、完整 θ=0 与未切 j 的 p 均值

在 (835′)–(838′) 的**未移版** \(T=1\) 上，不是把另一份 \(T^3\) 的正上界免单。不限制有理输出 \(X=a n/g\) 与 \(X'=a'n'/g'\) 的差、高度或图度。本稿支付一份不同的完整实图：\(\alpha=n\bmod w\) 相同（通常 \(n/g\) 未必相同），以及整个真实双 Poisson 频 \(\theta=0\)。最后单列不以逐端非零 j 倍段开时的精确 p 方差；物理有号真余项没有因此全部过线。

#### 1. 整 p 零样本不索取 n 的 p 单位

仍沿 (807′),(835′) 在原完整正范先补 j 的两处 w 孔，a 保 \(ct\) 单位，实际 \(s,t,u\asymp R\) 互异，\(A\in U_w\)，每个 \(j\ne0,\ |j|\lesssim D<p\)。开完整 p 表时 \(\kappa\ne0\) 由 \(a,j\) 单位保证。\(\theta=0\) 是 (835′) 真加性求和中的一个样本，并非把原 \(\kappa=0\) 或 j=0 选进来。取非零平滑实际倍段 \(J\)；T=1 的每个单端 Poisson 实系数的绝对值 \(\ll J\) 且支于 \(|n|\lesssim g c/J\)（快衰、软尾约定同前）。仍真 \(n=p\xi(g),\ s a n/g=-A(w),\ a n/g=w\theta(p)\)，以及 \(as=-ce(t),\ 0<|e|\lesssim L\)。记 \(F^J_{s,\theta,\alpha}\) 为这些实际全实现取 \(1/g\) 正包（暂不含 \(J\)），\(\alpha=n(w)\) 在 \(U_w\)；原函数每个有序模式的复系数由 \(J F^J\) 上包。

当 \(\theta=0\) 时实际 \(n=p n_0,\ n_0=\xi(g),\ |n_0|\lesssim g w/J\)。每 g 直接 \(O(1+w/J)\) 个 \(n_0\)：即便粗窗口包含形式的 \(n_0=\xi\)，也没有对 \(n_0-\xi=0\) 读除数。只在真实有解的 \(n_0\) 上，\(s a p n_0/g=-A(w)\) 强 \(n_0\) 在 w 单位；特别本单位定点的形式例 \(n_0=\xi\) 无解。有解后定 e 以此真 w 类及原 \(a=-ce/s(t)\) 给 a 唯一 mod \(wt\)，因 \(B\ll wt\) 至多常数点。无需 θ 给 a 的 p 类。按真 \(g\sim G_0\) 的 \(\sum1/g\) 合，\(w/J\gg1\)，故
\[
    \sum_{\alpha}F^J_{s,0,\alpha}\lesssim Lw/J .
\]
这对每个 s 成立且不要求零样本的两端 \(\alpha\) 匹配。两端独有 \(J,J'\)，开 p 正交的一份 \(1/p\) 及完整 \(O(R)\) 个真 s 合回
\[
  \frac{\mu_0 JJ'}{pBLR}\sum_s
      \left(\sum_\alpha F^J_{s,0,\alpha}\right)
      \left(\sum_{\alpha'} F^{J'}_{s,0,\alpha'}\right)
  \lesssim \frac{\mu_0 Lw^2}{pB}
     \asymp \frac{H^2R^2}{p^3}\le A^{-.034410+o(1)}.                \tag{839′}
\]
是整有号图区的逐绝对上界，包括任意与下节的交；并非假设 θ=0 贡献字面为 0。

#### 2. 整个不同有理 X 也可同一原 n(w)

对 \(\theta\ne0\)，(836′) 中 p 真单位迫 \(p\nmid n\)，从而 \(n-p\xi\ne0\)。固定 \(c,t,s,\theta,\alpha\)：每个实际 \(\alpha\) 的整数 \(n\) 在 \(|n|\lesssim G_0 c/J\) 只有 \(O(1+G_0p/J)=O(G_0 p/J)\) 个。每个 n 之后，\(g\mid n-p\xi\ne0\) **确只除数多**，不是再为不同 \(c,s\) 猜一份平均。定 \(n,g\) 后，因为 p 与 w 都是真单位，(836′) 唯一决定 a 在 c 的类：
\[
 a=gw\theta/n(p),\qquad a=-Ag/(sn)(w).
\]
\(B\ll c\)，每个类原有界整数窗只常数个 a；每个又只常数个真 e。因此
\[
                F^J_{s,\theta,\alpha}\lesssim p/J .
\]
这一步实用每 g 的 \(1/g\lesssim1/G_0\)，不以 \(\alpha\) 的个数换密度。另一方面按所有 \(\theta,\alpha\) 的总正质量，从 \(s,e\) 的至多 \(O(B/t)\) 真 a 出发、每 g 的 n 为一个 gw 类，只有 \(O(1+p/J)=O(p/J)\) 个；每 n 钉 \(\theta,\alpha\)。因而
\[
   \sum_{s,\theta\ne0,\alpha}\big(J F^J_{s,\theta,\alpha}\big)^2
       \lesssim (RLB/t)\,p^2 .                                      \tag{840′}
\]
真实端上 \(\alpha=n(w)=-Ag/(sa)(w)\)；故**固定同一 c,t,s** 时 \(n=n'(w)\) 与 \(a/g=a'/g'(w)\) 等价，正用 \(s,A,a,g,n\) 和另一端在 w 的单位。未将它误作 \(n/g=n'/g'(w)\) 或总有理 \(X=X'\)。\(\theta\ne0\) 的整个这一同位，在原相对平方标尺用两端 (840′) 一次 Cauchy，
\[
     \frac{\mu_0}{pBLR}(RLB/t)p^2
       \asymp \mu_0\,p/t\asymp H^2/W
       \le A^{-.004445+o(1)}.                                      \tag{841′}
\]
本界按实际端的逐项绝对成立：先按 \((s,\theta,\alpha)\) 叠真所有 \(a,e,n,g,X\) 正包。零频与该同位并集可先 (839′)、后 (841′)，不把先前低 X 图的有号块任取交。若要更一般，事前每 \((c,t,s,\theta\ne0)\) 在真实单位 \(\alpha,\alpha'\) 上给一有向图（模式/有序 dyad 可先定，不能依每宗源分解更换图），出入度均 \(\le M\)。度界相同的两端矩阵 Schur 只乘一 \(M\)；把 \(\mu_0p/t\) 乘 \(M\le A^{.003}\) 仍 \(\le A^{-.001445+o(1)}\)，任一条准边的真实 X 跨度不限。核心陈述是整同位 \(M=1\)。一般未移双源仍有 \(\theta\ne0,\ n\ne n'(w)\) 的实际大图，不保证相消。

#### 3. 未切 j 的原 p 均值究竟扣什么

(835′) 的非零倍段是在变换前保持真实 \(j\ne0\)；每个完整的倍段单端在所有 \(\theta\) 上均值为零（由 \(p\nmid j\)），但在它已限制 n 的某个 \(\alpha\) 或 X 子列中未必如此。另一种等价的无倍段方式如下，不能交叉扣两次。

固定原 \(c,t,s\)，把原真实 \(\gamma_g\) 与两帽平滑延伸至 \(j=0\)，其余所有原门（包括 a 在 \(ct\) 的单位及 \(as=-ce(t)\)）保留。在所有 j 的真 \(|j|<p\) 处无另一 p 倍，必要时在 \(|j|\ge p/2\) 平滑截原任意阶小尾。令 \(A_\kappa\) 表按 \(j/a=\kappa(p)\) 聚的复振幅。取整
\[
 U_\theta=\sum_{\kappa(p)} A_\kappa e_p(\theta\kappa),\qquad
 \bar U=\frac1p\sum_\theta U_\theta=A_0.
\]
真实无倍段 j 母就是
\[
 \sum_{\kappa\ne0}|A_\kappa|^2
    =\frac1p\sum_\theta |U_\theta-\bar U|^2
    =\frac1p\sum_{\theta}|U_\theta|^2-|\bar U|^2 .                  \tag{842′}
\]
\(A_0\) 仅为实际新增的 \(j=0\) 系数 \(b_{u,c}(0)\) 乘该 s 列的真实 \(a,e\) 帽和；它不是 (839′) 的 \(\theta=0\)。无倍段的 \(U_\theta\) 同样以真实 n 源 Poisson，通常 \(|Y|\lesssim c/D\)（若原还有低 j 尺平滑可按其尺度分别保）。若每宗实现的完整频号为 \(\Theta_E=X/w(p)\)，固定同一 s 的输出开平方实际核是
\[
     p^{-1}\bigl({\bf1}_{\Theta_E=\Theta_{E'}}-p^{-1}\bigr).
\]
负常量不需要 p 命中；两边都保 \(sX=sX'=-A(w)\)，其余原实帽不变。对于同 \(\alpha\) 的正直接和，\(\Pi^\perp_\theta\) 去均值可逐 \(\alpha\) 真收缩，(840′),(841′) 连 (839′) 足以支付此无剪版本的同位；不把任意已依 \(\theta,X\) 的有号删项直接搬到负背景。如果另单列中心化后的物理 \(\theta=0\) 一槽，\(|A_0|\lesssim BL/t\) 由原 \(b(0)\ll1\)、逐 e 的 \(B/t\) 真 a，故该槽的附加 \(p^{-1}\sum_s|A_0|^2\) 回原比仅 \(\mu_0 BL/(pt^2)\asymp1/p\)。要同时声称与同 \(\alpha\) 的并集，交由同 \(\alpha\) 完整正直接和的一槽独付。上述仅指定原方差在两源中的严格位置；没有从一个下界或一个假定的随机均匀性扣掉原稠密交。

### 未移整双源的模 u 全同位：在真 \(a\ell\) 的一条 p 格上计密行

从 (835′),(836′) 的**完整未移**真实父出发，保真实 \(\zeta=1,A\in U_w,\ p,\xi,u,s,t\) 的原权与互异常规，以及 \(j\) 的两处 \(w\) 孔在原正范内的修补。此稿在双源形成后估整个 \(n=n'\pmod u\)，不要求 \(n=n'\pmod\xi\)、\(X=a n/g\) 与 \(X'=a'n'/g'\) 有理相等，也不要求真 \(e,e'\) 相近。用原完整的每端非零 j 倍段及全 \(\theta(p)\)，不在任意早期已切的有号 j 对上作 g-Cauchy。以下的所有指数是原**二范平方**标尺。

#### 1. 原同位是正直接和；固定同 g 是上包而非等价

仍记 \(q_0=p\xi,\ c=u q_0,\ B=ct/K,\ K\asymp RH,\ L\asymp R/H,\ G_0\asymp D/R,\ \mu_0=H^2R/C\)。真 \(0<|e|\lesssim L,\ |a|\lesssim B,\ (a,ct)=1,\ as=-ce(t)\)，\(1\le J\lesssim D<p\) 是该端实际 j 窗长；\(g\asymp G_0,\ (g,c)=1\)。每份真实双源的 \(n=q_0+g\ell\) 给 \(\ell\in\mathbb Z\)，且在原 Poisson 快衰上包
\[
 |\ell|\lesssim c/J,\qquad s a\ell=-A(\xi),\qquad
 s a(q_0+g\ell)=-Ag(u),\qquad a\ell=w\theta(p),\qquad
 \alpha=n\bmod u=-Ag/(sa)(u).                                    \tag{843′}
\]
其中 \(q_0/g\lesssim c/D\)；\(\ell\) 没有被假定居中均匀。两端真实 \(\alpha=\alpha'\) 是在 \((c,t,s,\theta)\) 不动下的单位标签直接和，亦等价 \(a/g=a'/g'(u)\)。暂先 \(\theta\ne0\)；则 \(a,\ell\) 均在 \(p,\xi\) 单位，特别 \(\ell=0\) 真不出现。整个零样本（包括其与本支的交）另由 (839′) 的原逐 g 正上包支付，绝不读 \(n-q_0=0\) 的除数。

具体取 \(F^J_{s,\theta,\alpha}=\sum_g g^{-1}U^J_{g;s,\theta,\alpha}\) 为实际所有 \(e,a,\ell\) 的正绝对上包，其中 \(U_g\) 是固定 g 的命中数，含 (843′) 各原门；有界 \(\gamma_{u,g}\)、实帽的一致可积包可置于外，\(J\) 为真实单端 Fourier 上界。先在**每个完整的端平方**用
\[
 |F^J_{s,\theta,\alpha}|^2
  \le\Big(\sum_{g\sim G_0}g^{-1}\Big)
        \sum_{g\sim G_0}g^{-1}|U^J_{g;s,\theta,\alpha}|^2
  \lesssim \sum_{g\sim G_0}g^{-1}|U^J_{g;s,\theta,\alpha}|^2 .     \tag{844′}
\]
因此右侧有一份 \(1/g\)，不是 \(1/g^2\)。两端 \(J,J'\) 不同或原有序实模式不同，用 \(\sum_{s,\theta,\alpha}(J F^J)(J'F^{J'})\) 两个真正平方 Cauchy，各自做 (844′)；不把小窗一侧强改长窗，也不须估跨不同 g 之有号相消。每固定 \(c,t\)，单平方需估
\[
        {\mu_0 J^2\over p B L R}
        \sum_{s\ {\rm true},\theta\ne0,\alpha}
              \sum_g g^{-1} (U^J_{g;s,\theta,\alpha})^2 .          \tag{845′}
\]
真 \(h_c pN^2=c\)，分母 \(R\) 是真实 s 算术盒份额，t 暂固定；最后合原 \(c,t\) 不增。以下只对 (844′) **后的同-g**平方计数。对 \(1/g\) 正表的二范不是原带号任意边筛的“同 g 化”。

在同一真实 g、\(\alpha\) 中，\(a'=a+u l,\ \ell'=\ell+u d\) 都为真整数，记 \(k=e'-e\)。取 \(L_1=B/u,\ D_1=q_0/J,\ H_\ell=c/J\)。有 \(|l|\lesssim L_1,\ |d|\lesssim D_1,\ |k|\lesssim L\)。两地 \(p,\xi\) 同 \(a\ell=a'\ell'\) 与 t 的原门恰给
\[
           l\ell+d a'=0(q_0),\qquad s l=-q_0 k(t).                 \tag{846′}
\]
第一式由减后**仅除单位 u**；不将 \(q_0=p\xi\) 当域。给定 \(s,a,\ell\) 时，真实 u 门是
\(g(A+s a\ell)=-q_0 s a(u)\)。右非零，故有解时左系数必单位，\(g\asymp G_0\ll u\) 只余常数个真实整数，各有 \(1/g\lesssim1/G_0\)。这一步不要求 l 或 d 在 u 单位，也不要求 d 在 t 单位。有效的 \(\alpha,\theta\) 由该实现唯一决定；不能再乘 \(u,p\)。

#### 2. 真零、缺局部与全短 J

若 \(l=0\)，则 \(a'=a,e'=e\)，(846′) 迫 \(q_0\mid d\)。即 \(\ell'=\ell+c h,\ |h|\lesssim 1/J\)：每真第一端只有 \(O(1+1/J)\) 候选，在可积快衰/软截解释下为软常数，**不是**断言最短窗所有 \(h\ne0\) 都空。固定 \(s,e,a,g\) 时，\(\ell\) 由 (843′) 的 \(\xi,u\) 两真单位门定一 \(w\) 类，长 \(c/J\) 至多 \(O(1+p/J)\lesssim p/J\)；每 \(\ell\) 定 \(\theta,\alpha\)。真实 \(s,e,a\) 计 \(\ll R L B/t\)，再合 \(\sum 1/g\)，得到 (845′) 的
\[
               \mu_0 J/t\le A^{-.016330+o(1)} .
\]
若 \(d=0\) 而 \(l\ne0\)，则 \(\ell\in U_{q_0}\) 迫 \(q_0\mid l\)，与 \(0<|l|\lesssim B/u\ll p\) 矛盾。所以其余 \(l d\ne0\)，\(p\nmid l d\)（由 (846′) 与 \(a',\ell\) 的 p 单位），且 \(\xi\mid l\) 当且仅当 \(\xi\mid d\)。

若 \(t\nmid l\)，给定 \(l,k\) 后真实 \(s=-q_0 k/l(t)\) 只常数个（\(s\asymp t\)）；\(k=0\) 与 s 单位不相容。若另 \(\xi\nmid l\)，有 \(\xi\nmid d\)，先由 (846′) 在 \(\xi\) 消 \(\ell\)，再用 \(s a\ell=-A(\xi)\) 得
\[
       s d\,a(a+u l)=A l\pmod\xi .                                \tag{847′}
\]
首项系数单位，故至多两个 a 类（不要求根互异）。结合 \(as=-ce(t)\)，每个 \(e\) 给至多两个 \(a\bmod t\xi\) 的类。每个确切 a 后 \(\ell\) 在一个 \(q_0\) 类，由 (846′)；其量至多 \(O(1+u/J)\)。长 \(B\gg t\xi,\ |l|,|d|\neq0\) 的真实选择不超过 \(L_1D_1\)。先定 \(k,e\) 各 \(O(L)\)，真 s 常数个，并用 §1 一次 u 门读 g，故粗计为
\[
 {1\over G_0}{B\over u}{q_0\over J}L^2\,{B\over t\xi}(1+u/J).
\]
乘 (845′) 前因，先得
\(\mu_0 J B L/(R G_0ut)\,(1+u/J)\asymp_{\rm soft}(J+u)/D\)（用 \(c\asymp C,t,u\asymp R\)）。故 \(J\le D A^{-.015}\) 时整支已付，因 \(u/D\le A^{-.046915+o(1)}\)。这只用粗格，无小窗误判。

若 \(\xi\mid l\)，则 \(l,d\ne0\) 各为 \(\xi\) 倍，选择至多 \(O(L_1D_1/\xi^2)\)（实际非零倍数，空即空）。又 \(L_1\ll t\xi\)，所以 \(t\nmid l\)，s 仍由 \(l,k\) 唯一类。此处**不**用 (847′) 给 a 根，a 只按原 t 类取 \(O(B/t)\)；在 \(\xi\) 由原 \(s a\ell=-A\) 直接定 \(\ell\)，在 p 由 (846′) 定它，仍限 \(O(1+u/J)\)。所以仅比上段粗表另乘 \(1/\xi\)。若 \(t\mid l\ne0\)，则 \(k=0\) 给 \(e'=e\)（e 小于 t），且 \(\xi\nmid l\)。取实际 t 倍 l 省 \(1/t\)，不再读 s 而合 \(O(R)\) 个真 s；e 只一份 L；(847′)、两 \(\ell\) 模及单 g 均不变。费用只是普通粗表的 \(O(R/(tL))\lesssim1/L\)。这些结论含 \(t\mid d\)、\(u\mid l\) 或 \(u\mid d\) 的所有相交，无一处用其逆。\(J+u\lesssim D\)，故全 J 的这两个例外也都过线。

#### 3. 普通长窗：剩余 p 格的真差秩，而非假设短盒占位均匀

现 \(J>D A^{-.015}\)，\(t\xi p\nmid l\) 具体指 \((l,t\xi p)=1\)，且 \((d,p\xi)=1\)。每个实际 \(e,k,l,d,s\) 和 (847′) 的一个根，写
\(a=a_0+t\xi x,\ \ell=\ell_0+\xi y\)，其中 \(\ell_0=-d(a_0+ul)/l(\xi)\)。\(x,y\) 落在某真实平移短区间，长各为常数倍
\[
        X_0=B/(t\xi),\qquad Y_0=pu/J .
\]
这两个区间中心可任依全部真外量；不用两者独立随机。剩下 (846′) 的 p 位是
\[
                  d t x+l y=b_0\pmod p,                            \tag{848′}
\]
给定根后 \(b_0\) 固定。长窗全角 \(1\ll X_0\ll Y_0\ll p,\ 1\ll D_1<p,\ L_1<p\)，严格余量见下。若盒内真点差有两个实线性无关，指数-p 的整格 \(\{dtx+ly=0(p)\}\) 在两倍差盒有两独立点，第二逐次极小 \(\ll1\)；二维极小积和基本格计数给点数 \(\ll X_0Y_0/p\)（或将差集平移到原点后用同一矩形缩放）。若没有两独立差，真点全在一条仿射线，含 0/1 个也无碍。若总数 \(>X_0 A^{-.015}\)（乘一足够大常数），线上任一侧真实点数迫有整数原始线向量 \((r,b)\) 两端都非零，并且
\[
 0<|r|\ll A^{.015},\quad
 0<|b|\ll (Y_0/X_0) A^{.015},\quad d t r+l b=0(p).
\]
证明：逐点参数皆不同整数，极值差至少人数减一；任一真实非零差为整数倍的该本原向量，因 \(X_0,Y_0<p\) 严格，倍数在 p 单位。任一轴纯向量不可能满足 (848′) 的齐次式且坐标短于 p。特别 \(r,b\) 均为 p 单位。可疑斜率 \(-b/r(p)\) 至多 \(O((Y_0/X_0)A^{.030})\) 个，完全与截距、实际 \(s,e,k\) 无关。对每个真实 d 和斜率，\(l(p)\) 只一个，因 \(L_1<p\) 只常数个真 l。于是坏 \((l,d)\) 对，较 \(O(L_1D_1)\) 总预算的比例最多
\[
         A^{.030}\,{Y_0/X_0\over L_1}.
\]
坏对用整份 §2 粗界即可；**不是**假定真稠权在斜率上均布：对每个固定 \((l,d)\) 其余 \(k,e\)、根、真实候选 g 等都已有同一上包，普通与坏斜率分层只在 (845′) 的正表中。其它对真实格盒点数以 \(X_0Y_0/p+X_0 A^{-.015}\) 代替粗 \(O(X_0)\)（此时 \(u/J\ll1\)）。按 (845′) 原 \(J/D\) 标尺得额外 \(u/J+A^{-.015}\)。这是实际在整个 n(u) 中处理了 \(a\not=a',\ell\not=\ell'\) 的密集有号原图的逐绝对上界，未使用任何未证格分布。

全角保守取 \(X_0\ge A^{.086945},\ Y_0\le A^{.228135},\
 L_1\ge A^{.236995},\ D_1\le A^{.178125}\)；同时 \(X_0\le A^{.088480},Y_0\ge A^{.211945},L_1\le A^{.238430},\ p\ge A^{.259950}\)。故坏比例至多 \(A^{-.065805+o(1)}\)，\(u/J\le A^{-.031915+o(1)}\)。并同 §2、(839′) 得
\[
 \frac{\mu_0}{pBLR}\sum_{s,\theta,\alpha}
         (J F^J_{s,\theta,\alpha})^2
     \ \ll\ A^{-.015+o(1)},\qquad \alpha=n\bmod u .                \tag{849′}
\]
实际用保守 \(-.014\)。两端不同 \(J,J'\) 的原图先用 (844′) 前述 Cauchy；对真实全部 \((c,t,s,\theta)\) 中给定双度 \(M\) 的 \(\alpha,\alpha'\) 图，在 (849′) 上一次双向 Schur，**平方**费用 \(M A^{-.015+o(1)}\)，如 \(M\le A^{.013}\) 有严格余量。若真图还依内部 \(g,a\) 实现，只有当包含于这样有度界的 \(\alpha\)-图才可用。未切 j 的真正 p 方差 (842′) 只对整同 \(\alpha\) 的正直接和逐 \(\alpha\) 收缩；不把可依 \(\theta\) 的图搬至负均值。未移普通源现在在这条充分比较中仍有 \(\theta\ne0,\ n\ne n'(u)\) 的实际全大图；没有借此断言所有异位有号相消或三移位父同样过线。

### 原 p 仿射短包的所有多命中：保实际步 a 与完整均值，余每一包对零或一次命中

只从 (835′),(836′) 的**未移、两处 j 孔已在原正范补回、未作 j/a 的任何算术频筛**之物理父出发。区分两种合法用法。其一是同 (842′) 的**原 (593′) 未切完整光滑 j 列**，其 Fourier 尺为整 \(D\)，可真实插回 \(j=0\) 后用唯一 p 方差去均值，以下对这一完整父证明“每个剩余包对至多一个 p 命中”。其二是本来就使用避开 0 的非零真实 j 倍段 \((J,J')\)；同样结论对 **两端均满足** \(J,J'\ge p A^{-.031}\)（.032 门限留软尾余量）成立。一端更短不如此声称。二者并非用前一方案给任意已切 j 子图转移抵消。本稿**未**证明剩余的单命中与真正的均值差总有负幂。

#### 1. 何为一个原仿射包、均值及实窗

保真固定 \(p,\xi,u,s,t\)、原有界外权、共同 \(A\in U_w\) 与完整 \(1/p\)，且 \(q_0=p\xi,\ c=q_0 u=pw,\ w=\xi u,\ K=RH,\ B=ct/K,\ L=R/H\)，其余记号同 (835′),(843′)。一个**完整包** \(\nu=(a,e,g)\) 保整实际标签与其原帽；\(a\) 在 \(ct\) 单位、\(0<|a|\lesssim B,\ as=-ce(t),0<|e|\lesssim L,\ g\asymp G_0=D/R,\ (g,c)=1\)。同一 \(s\) 的两个包才配对。原未切帽的真实 j 列是 (593′) 的
\(\gamma_g g^{-1}\widehat f(jN/(gc))e_g(j\bar u)\)，乘共同 \(e_p(\theta j/a)e_w(-Aj/(psa))\,V(e/L)\widehat W(a/B)\)；没有事后加一份随 j 换的算术测试。真实 \(g c/N\asymp D\)，整实帽及可积分离的平滑调制均在此 \(D\) 尺。原 \(p\nmid j\) 在 \(|j|<p\) 仅排原点，允许填入真实 \(j=0\) 的一项而在整 θ 去均值；可以先作平滑 \(|j|<p/2\) 截，因 \(p/D\ge A^{.012130}\)，实际 \(\widehat f\) 的任意阶衰减令丢弃尾及由截产生的 Poisson 尾在任何多项式真计数后任意小。逐式看 (599′),(600′),(601′)：\(v\) 窗、\(E_t(\eta)\) 与 \(k/(tH),e/L\) 的实帽都在另一变换上；源端惟一的 j 列是 (593′)，其 \(e_g(j\bar u)\) 是保在完整 Poisson 的算术相，绝不把它误作 D 尺光滑权。再到 (641′),(750′),(751′) 未切整行，\(W(k/K_0)V(e/L)\) 与 j 无关；(755′) 真 k-Poisson 后由 \(\widehat W(a/B)\) 保留其所有实相，仍不依 j。其它两处加性相分别放在 (835′) 的 \(b_\theta(a)\) 与 \(r=\bar u_g\) 中。固定全部原外实模式后，对任意固定阶 \(m\)，\(D^m\partial_j^m\widehat f(jN/(gc))=(DN/(gc))^m\widehat f^{(m)}(jN/(gc))\)，因 \(N\asymp p\xi,\ g\asymp G_0,\ D=G_0R,\ u\asymp R\) 有一致 Schwartz 包；倘共同实模式含 \(e(\lambda j/D)\)，导数损 \((1+|\lambda|)^m\) 由原任意阶可积模式包吸收，或先截 \(|\lambda|\le A^\tau\)。所以不须在此**原条件**再假设 j 有任何隐藏的低端 dyad。亦可保全部 \(j\)，再按完整均值删 \(p|j\)，非零 p 倍同属此任意小尾。由 (593′) 直接单端 Poisson 时为原实 \(f(n/N)\) 的伸缩/实调制；不需用短 j 子段的范替代此**整实 D 尺**。

在每包的 Poisson 端以 \(P_\nu(\theta)\) 记真实复单元（包含原 \(1/g\)、实帽、原 Fourier 尺 D 或 J）。按 (836′)，\(n=q_0+g\ell,\ s a n=-Ag(w),\ a\ell=w\theta(p)\)，\(\ell\) 的真 \(\xi,u\) 类唯一，写 \(\ell=\ell_0+w v\)。因此
\[
 \theta=\theta_\nu +a v(p),\qquad
       \theta_\nu=a\ell_0/w(p),\qquad
       v\ \text{在同一个实际平移窗，长度}\ \lesssim p/J.              \tag{850′}
\]
整帽用 \(J=D\)，别的实际非零 j 段才取本段 J。中心可依 \(s,a,e,g,p,w\)，不假各包同中心；保原衰减，下面所有包数判断在截至 \(A^\tau p/J\) 的实际窗内，足够小 \(\tau>0\)，远尾由原任意阶统一导数/紧端付。若原输出 \(f\) 紧支可直接取常倍。变换前做的真实外系数实模式分离应在完整根范合，不能依这次短包命中改变输入。

当使用完整帽时 (842′) 为 \(\frac1p\sum_\theta|U_\theta-\bar U|^2,\ U_\theta=\sum_\nu P_\nu(\theta)\)，\(\bar U=p^{-1}\sum_\theta U_\theta\) 为原真正 \(j=0\) 系数和（以及可忽略的其它 p 倍）。这与某一 \(\theta=0\) 样本不同。在同一母先建立这一次整表去均值，再线性开包：若图独立 \(\theta,\theta'\)，其负项为
\[
    -p^{-2}\sum_{(\nu,\nu')\in\mathcal G}
         \sum_{\theta,\theta'}P_\nu(\theta)\overline{P_{\nu'}(\theta')}.
                                                                    \tag{851′}
\]
不要求负项两源同 \(\theta\)，也不以“每宗预期 \(1/p\)”替真实帽的乘积。完整非零 j 倍段可直接用 (835′) 的整 \(\theta\) 命中；如对该段另写方差，对未切的**整个包**其 \(\theta\) 均值因 \(p\nmid j\) 而零，不从事后再选的 n 或某个命中点扣同一次均值。

#### 2. 多命中包必在一个实短比；上包图有真正一次的正 Gram

给每个实际端尺 \(J\ge A^{.139}\) 取
\(S_J=\min(A^{.032},\,C_\tau A^{2\tau}p/J)\)，取整，预留足够常倍覆盖第 1 节实际截窗。两包若有**两个不同**的真 \(\theta\) 命中，则有各自不同的 \(v_1,v_2\) 与 \(v_1',v_2'\)，于是
\(a (v_1-v_2)=a'(v_1'-v_2')(p)\)；两个差均非零、于 p 单位（窗远短于 p）。当 \(A^\tau p/J,A^\tau p/J'\) 落在 .032 距内，这种实际包对必在
\[
  \mathcal G_{J,J'}:\quad
  b a=b'a'(p)\text{ for some }0<|b|\le S_J,\quad
                              0<|b'|\le S_{J'}.                      \tag{852′}
\]
其选择只看原包的 \(a,a'\) 和端尺，**不看所要估的实际 \(\theta\)**。此图是多命中包的可靠上包，不要求 (852′) 充分产生两个命中。当取整帽 \(J=J'=D\)，\(p/D\le A^{.013075}\)；因此包含整原物理父的所有多命中包，包括任意不同 g、不同 \(e,e'\) 或 \(n\ne n'(u)\)。若仅有很短的独立 j 段，获 (852′) 图本身的界，但不擅称其囊括该段的所有多命中。

对每个真 \(s,c,t\)，\(F^J_{\nu,\theta}\) 为原包的**非负** \(1/g\) 实现数上包，不含 J（故 \(|P_\nu(\theta)|\ll JF^J_{\nu,\theta}\)）。按 \(\beta\in U_p\) 设
\[
 \mathcal B_{J,\beta,\theta}
  =J\sum_{0<|b|\le S_J}
          \sum_{\nu:\,ba=\beta(p)} F^J_{\nu,\theta}.
\]
原命中项对 (852′) 的**逐绝对**上包是
\(\frac1p\sum_{s,\beta,\theta}\mathcal B_{J,\beta,\theta}
                    \mathcal B'_{J',\beta,\theta}\)，用两端 Dirichlet Cauchy；一对原包可能获多个 b，但全为正上包。对真正负背景 (851′)，先对每个 \((s,\beta)\) 合齐**所有**真实 \(\theta,\theta'\)，上包
\(\sum_{s,\beta}(\frac1p\sum_\theta\mathcal B_J)
                  (\frac1p\sum_{\theta'}\mathcal B'_{J'})\)；
逐端 Jensen 与同一两个完整正二范控制。故只须自身
\[
 \frac{\mu_0}{pBLR}\sum_{s,\beta,\theta}\mathcal B_{J,\beta,\theta}^2 .
                                                                    \tag{853′}
\]
原 \(h_cpN^2=c\) 与 (845′) 完全相同。这里**包括 \(\theta=0\)**；此稿的零样本在后面同一有界正表计，不把全 #839 的绝对额放大 \(S_J^2\)。对每 \((s,\beta,\theta)\) 的完整正平方，先作 (844′) 的 \(\sum_g1/g\) Cauchy，改为同 g 的平方、只带一份 \(1/g\)。这不是将原边算术上的不同 g 强行相等；其应用位置是 (853′)。这也是自配复用数为 \(O(S_J)\) 而非上来就用至多 \(O(S_J^2)\) 度的关键。

#### 3. 异 b 实计：两个真实地方的二次根与原 t,s

以下固定 \(c,t,J\)，置 \(S=S_J\)，同 g 后 \(b,b'\) 均 \(0<|b|,|b'|\le S\ll G_0,\xi,u,t,p\)。定义**整数**而非在单个地方挑小代表
\[
       p l=b'a'-ba,\qquad p d=b n'-b'n .
\]
前者因 (852′)；后者因同 \(\theta\) 的 \(a n=a' n'(p)\)（固定同 g）及 \(a,a',b,b'\) 单位。这对 \(\theta=0\) 仍真，因为此时 \(p\mid n,n'\)；无需在 p 除以 n。现在
\[
 s l=-w(b'e'-b e)(t),\quad
 l n+d a'=0(w),\quad
 d=(b-b')\xi(g),\quad |l|\lesssim S B/p,\quad
 |d|\lesssim S G_0 w/J .                                           \tag{854′}
\]
第二式来自 \(a'n'=a n(w)\)，且 \(b(a'n'-an)=p(l n+d a')\)；第三式来自**原** \(n,n'\equiv p\xi(g)\) 且 \(p\) 是 g 单位。总有 \(n,n'\) 在 w 单位；没有投影丢真实零源。全角 \(|l|\lesssim A^{.210295+o(1)}\ll\min(w,t\xi,tu)\)，\(|d|\lesssim A^{.290870+o(1)}\ll w\)（本节 \(J\ge A^{.139}\)）。因此 \(l=0\) 与 \(d=0\) 等价，若任一不为零则每个 \(\rho\mid w\) 有 \(\rho\mid l\) 当且仅当 \(\rho\mid d\)，不能两处均坏。

若 \(l d\ne0,\ (l,wt)=1\)，由真实 t 类在 \(e,e',b,b',l\) 后给 \(O(1)\) 个 \(s\sim t\)。每处 \(\rho=\xi,u\) 分别从 \(s a n=-Ag(w)\)、(854′) 与 \(b'a'=ba+p l\) 得
\[
                 s d\,a(ba+p l)=A l b' g(\rho).
\]
首项单位故各至多两根；两处 CRT 与 \(as=-ce(t)\) 后，\(a\) 至多四个 \(wt\) 类，真实 \(B<wt\) 故常数个。\(a'\) 由整数式唯一；与 t 门不符时根本无源。固定 \(a,s,g\)，真 \(n\) 在唯一 \(gw\) 类（\((g,w)=1\)）且 \(|n|\lesssim g c/J\)，故 \(O(1+p/J)\lesssim p/J\) 个；每个 \(n\) 读出 \(\theta,\beta,n'\) 唯一。\(l\) 数 \(\ll S B/p\)，每 \(b,b',g\) 的 d 在真 g 类，数 \(\ll 1+S w/J\ll S w/J\)。合 \(S^2 L^2\) 个两端 \(b,b',e,e'\)，\(\sum 1/g\ll1\)，再回 (853′)，得
\[
             \lesssim \mu_0\,\frac{w L}{p R}\, S^4 .                \tag{855′}
\]
这是已经包括两个实际 s,t 门、未漏 \(S^2\) 比数的值。\(t\mid l\ne0\) 时 \(b'e'=be(t)\) 因 \(|b'e'-be|\ll SL<t\) 升整等；每 \(b,b'\) 仅 \(O(L)\) 个 e 对。非零 l 取实际 t 倍的个数 \(\ll SB/(pt)\)，不需加 1；不读 s 而合原 \(O(R)\) 个，又 \((l,w)=1\) 由 \(|l|\ll t\xi\)。两地根等其余不变，所以较 (855′) 只乘 \(O(R/(tL))\)。

若 \(\rho\mid l\ne0\)（恰一 \(\rho\mid w\)），则 \(t\nmid l\)；\(\sigma=w/\rho\) 的二次根仍在，a 真实 \(t\sigma\) 类占位 \(\ll1+B/(t\sigma)\)。在 d 方向**先放掉** \(d=(b-b')\xi(g)\)，才以非零 \(\rho\) 倍的真数 \(O(S G_0 w/(J\rho))\) 计，并在 l 上也取实际非零 \(\rho\) 倍；没有以非零平移的模 \(g\rho\) 类盲付一个小于 1 的长度。因此此支较 (855′) 至多
\[
           \frac{G_0}{\rho^2}\bigl(1+B/(t\sigma)\bigr)\ll1.
\]
无需 \(d\) 在 t 单位或 \(l,d\) 在 p 单位。上述故兼容 \(p\mid n,n'\) 的真实零样本。

若 \(l=d=0\)，写 \(b=h r,b'=h r'\)，\(h>0,\ (|r|,|r'|)=1\)，保原有号。则 \(r' a'=r a,\ r n'=r'n\) 为整等。由 \(n\equiv n'\equiv p\xi(g)\) 真 g 单位，必有 \(g\mid r-r'\)。而 \(|r-r'|\le2S\ll\min g\)，故 \(r=r'\)，即 \(b=b'\)，恰 \(a=a',n=n',e=e'\)。这不是任意实线自配上界；是完整 β 正 Gram 真零差中原 g 类迫出的全部对角。计 \(O(S)\) 个 b，真 \(s,e,a\) 数 \(\ll R L B/t\)，每 g 后 n 真实 \(\ll p/J\)。回原 (853′) 为
\[
        \mu_0 J S/t\ \lesssim\ A^{2\tau+o(1)}\mu_0 p/t
                  \ \lesssim\ A^{-.004445+2\tau+o(1)} .             \tag{856′}
\]
每个真 \(a,b\) 对只有一 \(\beta\)，不额外再乘 p 或 R。另 (855′) 的保守指数
\(-.064335+.350110+.027900-.259950-.199815+4(.032)=-.018090\)；两坏位也如上。取充分小尾损，(853′)、(851′) 在整 (852′) 图的相对**平方标尺**可均保 \(-.0040\)。对两个不同长 J 及不相同原帽，回第 2 节两个单侧正票一次 Cauchy。

#### 4. 实际余下哪一个有号量

在 (842′) **原未切 D 尺**中，以上两份逐绝对上包均先在真包对上成立，允许从完整 p 方差按线性分解去 (852′)。其余每一包对若在两个实际截窗内有共同 \(\theta\)，恰仅一对 \((v,v')\)：每包的非零 a、短窗 \(A^\tau p/D<p\) 保注入。若无命中，原非负命中项没有贡献，但 (851′) 的真正平均仍在；若一命中，其实权只在那一对，而负项仍含两窗全部真实系数的乘积。不将其逐包当零或取随机数。也可先用 (849′) 付 \(n=n'(u)\)：该标签由 \((s,a,g)\) 原位决定、并不依 v；其命中和负项分别由整同 u 上包及逐同 u 的 Jensen 支付，和本稿交可用各自逐绝对上包。这些是不同真标签，不将同 \(n(w)\) 再算一份节省。现在真正难项为
\[
 \frac{\mu_0}{BLR}\sum_{s}\sum_{\substack{\nu,\nu'\ {\rm 真}\\
            n_\nu\ne n_{\nu'}(u),\,(\nu,\nu')\notin\mathcal G}}
 \left[\frac1p\sum_{\theta}P_\nu(\theta)\overline{P_{\nu'}(\theta)}
       -\left(\frac1p\sum_\theta P_\nu(\theta)\right)
        \overline{\left(\frac1p\sum_{\theta'}P_{\nu'}(\theta')\right)}
 \right] ,                                                         \tag{857′}
\]
外原 \(p,\xi,u,t\) 平均、\(h_c\) 仍在；记 \(n_\nu(u)=-Ag/(s a)\) 只为简记包标签。这确切是完整父的有号失配：命中项所取的两端真实 Fourier 形状与均值的独立双和不能拆作两个计数的商。单命中不证明 (857′) 很小。

如另走非零 j 独立倍段，只有当两端 \(J,J'\ge p A^{-.031}\)（或满足各自真截窗上界小于 \(A^{.032}\)）才有整 (857′) 的“一次”断言；不同 J 的 (852′) 仍由 (853′) 各自付。\(A^{.139}<J<pA^{-.031}\) 的一般更短包，在阈值外**不**因本稿自动只一次或都小。若想另对 \(J\le A^{.139}\) 剥去**原完整非零-j 子振幅**，每个 \((s,\kappa)\) 先正 Cauchy，因真 \(B<pt\) 每个 \(j,e\) 至多常数 a，原行占位 \(O(JL)\)；所有行能量 \(\ll R L(B/t)\sum_{j\in J}|b_j|^2\)。原 g 加性大筛 (594′) 在该真短窗长度 J 给 \(\sum_{j\in J}|b_j|^2\lesssim(J+G_0^2)/G_0\)：同一既约 \(\bar u/g\) 与共同可积实帽。回 (758′) 费用 \(\mu_0 (JL/t)(J+G_0^2)/G_0\)，全角 \(\le A^{-.005165+o(1)}\)。它仅是该完整原行的独立正根上界，不是已经开包之后任何小 J 有号子图均可删。
