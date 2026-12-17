# 31.16 的精确复合导子与本原行列式；第一盒的有限点中心余项

固定上游 [Codex #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，续 [06:04 的真实整模和物理源](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md)。下列结论保各自原权、真实正放宽和抽样归一。

- **二素 31.16。** 同一原未中心化的整模比较中，用真正同一次抽样带两份左谱均方账，付清单内素精确导子 \(s,t\) 的全部普通、全纯和例外旧包。再对完整小水平 \(st\) 恢复所有旧基来源的真 \(r\) 校正，最后只减已经同原 \(Q=rst\) 审过的完整低导子，获得精确 \(st\) 的全部离散旧包。真实复合导子 \(rs,rt,rst\) 的有号量仍开。 此外，独立核对了完整小水平 (rs) 的旧谱首项，而不是精确 (rs) 导子的全部旧谱。
- **三素 31.16。** 保原四短帽，在固定行列式上分解真实角色。全原非主导子 \(d\le U A^{-.008}\) 已付；满导子的同一双 Poisson 中小次级 \(e\) 和真 \(j=0\) 也分别支付。高导子的非零有号主项仍开。
- **第一盒。** 另一完整未切正比较中，保真实 \(\xi\) 独立整数源与有限点中心。直接控制全部大约分亏量 \(G\ge A^{.335}\) 的物理行，余方差可付真实分母比 \(T\le A^{.282}\)、归一行列式在 \(A^{.598}\) 量级的整个平滑片，以及字面有理 \(y\) 相同的交。仍需在小 \(G\) 的同一中心图中估计高比、大整数差、有理 \(y\) 异的有号项。

冻结引理未证。下文是独立复核过的书面局部推导，不声称 Lean 验证。

## 分支对齐

复核对端 `73ab670` 的[长期交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-16-parallel-proof-handoff.md)和[晚间交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-17-evening-proof-handoff.md)，本轮未见其另换分工。对端 [#478](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-neutral-zero-digit-mass.md) 已控制其原有限根的短 \(h\) 部分，高 \(h\) 不在其中；其第一盒的[耦合原商](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/2026-12-17-first-box-reciprocal-coupled-aperture.md)和[\(\ell\) 的真单位导子](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/73ab67065c67822a758cd7c5f45af0cf576c4a37/collab/dot/FirstBoxFactoredEllUnitConductor.md)与本批跨 \(\xi\) 的不同正比较并列，不互移付款。两边各写自己的分支。

## 二素 31.16：精确内层导子与完整复合旧包

### 两个整内素导子 s、t 的所有离散谱：共取样的左 Hecke 均方，右端有号跨 r 的短倒数 Gram

这是 prime_r_spectral (1) 那一份 **raw** 正父下的 signed 标量，取 prime_r_linear_g 已证明存在的同类一次共同参数；不是对任意事后给的 M 个槽作无条件逐槽界。前置：真 \(a=(s,j;t,k_0),\ m=st,\ \Delta=jt-k_0s\ne0,\ n=|A\Delta|\perp Q=rm,\ P=N/F,\ K=SH,\ B=S^3/F\)；各 \(B_r=mr/F\asymp B\)。归一 \(\mathcal R=N^2S^3,\ LM\lesssim K^2,\ L=(q_{\rm sam}+1)q_{\rm sam}/M\) 不变。这里只估新导子 \(D=s,t\) 在 \(Q\) 的**整个**真实旧包，包括两号、各旧 dilation、Maass 的可能例外和高 \(\lambda_f(n)\)。不要求任何陈述的 Ramanujan 猜想；\(\theta=7/64\)。取 \(G\lesssim F,\ J\asymp |b|\lesssim B A^\tau\) 为原实档。任意 \(\tau\) 及各软损先选远小于下文固定余量。

#### 1. 选真实共同 q、短有理类、Λ 之前的两张正谱票据

固定真 \(s\) 及有号 \(\Delta\)，选定 \(k_0\) 后 \(jt=\Delta+k_0s\) 为非零整数（真端 \(j\ne0,\ t>0\)），还原 \(j,t\) 只有除数多。固定 \(t\) 的对称版先选 \(j\)，再用 \(k_0s=jt-\Delta\)。故每个固定导子与 \(\Delta\) 的真原有序表至多 \(H A^{o(1)}\) 个。对于各 \(f\) 的精确新层 \(D=s\) 或 \(t\) 及其真 harmonic 权 \(h_f^{(D)}\)，单指标谱大筛给 \(\sum_f h_f^{(D)}\lesssim A^{o(1)}\)，这里按前两稿只取原软谱高（含所有例外），两类 hol/非 hol 规范分别用，远谱在原谱帽先付。若 \(D\nmid A\Delta\)，Hecke 真关系
\[
 \lambda_f(A|\Delta|)=
     \sum_{d\mid(A,|\Delta|)}\mu(d)\lambda_f(A/d)\lambda_f(|\Delta|/d).
\]
用 \(|\lambda_f(A/d)|\lesssim(A/d)^\theta\)，单 \(f\) 的真 Rankin–Selberg \(\sum_{v\le x}|\lambda_f(v)|^2\lesssim x A^{o(1)}\)（[Li Theorem 2](https://arxiv.org/pdf/0904.0850)，真实非负系数及坏素见 dualcusp §2），对任 \(0\le\alpha\le\theta<1/2,\ Z\ge1\)，
\[
 \sum_{0<|\Delta|\le Z,\ (D,A\Delta)=1}
        {|\lambda_f(A|\Delta|)|^2\over|\Delta|^{2\alpha}}
   \lesssim A^{2\theta} Z^{1-2\alpha}.
\]
确按 \(d\mid A\) 模平方的软 Cauchy 后，代 \(|\Delta|=d v\) 的系数给 \(d^{-1-2\theta}\)；\(v\) 的两范加权用分部求和。绝不以 \((A,\Delta)=1\) 假代。定义真实预定非负
\(T_a=(\sum_f h_f^{(D)}|\lambda_f(n)|^2)^{1/2}\)，两种 \(D\) 各用各表。于是全未抽表的两份正和 \(\sum_a T_a^2|\Delta|^{-2\alpha}\lesssim K^2 A^{2\theta}K^{-2\alpha}\)，分别取 \(\alpha=0,\theta\)；\(|\Delta|\lesssim K A^\tau\) 的软损保。

对原 geometric lifting 的**同一次** \(q_{\rm sam},n_0,m_0,\Lambda\)，任何上述事前正表 \(U_a\) 满足 \(\mathbf E[L\sum_{\rm sel}U_a]\lesssim\sum_{\rm orig}U_a\)：固定 \(a,m_0,n_0\) 时 \(q_{\rm sam}\mid n_0jt-m_0k_0s\ne0\) 只除数多个，抽真素数目的倒数 \(\lesssim K^{-1+o(1)}\)，后一次 \(\Pr(j/s\in\Lambda\mid q_{\rm sam},n_0,m_0)=M/q_{\rm sam}\)。此非负估计不说条件短比池无偏。将两 \(\alpha\)、两 D 的四个真正量与上游抽样误差、\(I_2\) 等原正票据一次 Markov；可将正阈值放宽 \(A^{o(1)}\)，原严格余量允许各张失败概率合仍小于 1。于是**同一选定样本**存在
\[
 L\sum_{\rm sel}T_a\lesssim K^2 A^\theta,\qquad
 L\sum_{\rm sel}T_a n^{-\theta}\lesssim K^2K^{-\theta}.                \tag{1}
\]
用的仅是 \(L\#\mathrm{sel}\le LM\lesssim K^2\) 的一次 Cauchy。无一条各 \(a\) 的 \(T_a\) 被说成点态小。Kuznetsov 第一帽对例外的 \(1+X_J^{-2\theta}\), \(X_J\asymp\sqrt{nJ}/(PS^3)\) ，故合 (1) 后可**统一**把 \(\lambda_f(n)\) 与第一帽的根均方价记为
\[
       A^\theta[1+(B/J)^\theta]                                        \tag{2}
\]
（在总 \(K^2\) 份额上）。因为 \((P S^3)^2\asymp A K B\) 是同一盒的原指数恒等。regular 单用 \(A^\theta\)。

#### 2. 固定 D=s、p=t 的次要旧 dilation 及旧基真 r 权

仍有原 \(N\)，每 \(r\) 真 \(H_{D,Q,\delta}(f)\lesssim(D/Q)\delta^\theta\)，四张 \(\delta=1,p,r,rp\)，\(Q/D=rp\)。在固定 \(J\) 对原 \(b=\varepsilon\delta l,\ Y=J/\delta\)；无真实 \(l\ge1\) 的档为空。对一只固定 \(f,g,r\) 的整个光滑 b 和，单调的 \(\min(Y,W)\) 真 Voronoi/RS 界沿 outerlevel (2)，也适用例外：第二核的 \((Z/v)^{\beta_f}\) 在真实 \(1\le v\le Z=W^2/Y\) 用 RS 求和只费 \(Z\)，不是 \(Z^{1+\beta_f}\)。反演来源与两种谱号均见 [KMV Appendix A Thm A.4](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf#page=46)。

* \(\delta=p\)：原模 \(D=s,\ W=s\)。合 (2)、\(G\) 和 \(S\) 份 r 后，以 \(J\asymp\delta W\) 为 \(\min(J/\delta,W)J^{-\theta}\) 最大点，统一相对价 \(\lesssim H^2 G A^\theta (S^2/F)^\theta/(N S)\le A^{-.0438845+o(1)}\)。其中 regular 的 \(\delta^\theta\) 亦被右式涵盖。
* \(r\mid\delta\)：实际相只为慢 \(e(-\varepsilon g\delta l/(mr))\)，按原 \(g l\delta/(mr)\le(G/F)A^\tau\) 真分离后取模 1 的 Fricke，\(W=\sqrt s\)。同法合例外和 regular 两项，价 \(\lesssim H^2 G A^\theta (S^{5/2}/F)^\theta/(N S^{3/2})\le A^{-.1924150+o(1)}\)；\(\delta\le O(S^2)\)，所有端保真。
* \(\delta=1\)：精确提 \(h_p(f)/(r+1)\)，\(h_p=(p+1)^{-1}(1-|a_{f,p}|^2)^{-1}\)，r 余因子 \(1+O(r^{-1+2\theta})\) 照 dualcusp §2。只对误差逐 r 取幅。用原互反的小模 \(r,\ W=r\sqrt s\)、真 \((1+X_J^{-2\theta})\) 及 (2) 后在 \(J\sim W\) 取最大，归一 \(\lesssim H^2G A^\theta (S^{7/2}/F)^\theta/(N S^{3/2})\le A^{-.1559338+o(1)}\)。regular 的 1 项亦被同上包。以下只取把 r Gram 换成精确首项后的有号幅，\(1/(r+1)\) 的尺度 \(S^{-1}\) 已提，实际 \(S/(r+1)\)、真色与 \(r\nmid A\Delta st\) 留在 \(\varpi_r\)，平方和 \(\lesssim S\)。与 f 无关，不能留随 r 变化的任意谱掩码。

#### 3. 大 J：小模 r 的两级真互反与有号共行 Gram

设 \(\kappa=.002,\ J_*=S^2F A^\kappa,\ J_*\le J\lesssim B A^\tau\)。在原 \(e_m(-\varepsilon g\bar r b_{\rm abs})\) 先作 outerlevel (1)：有限 \(e_r(\varepsilon g\bar m b_{\rm abs})\) 与有界实因 \(e(-\varepsilon g b_{\rm abs}/(mr))\)。\(b_{\rm abs}=|b|\)；该实因在原 \(g/G,b_{\rm abs}/J,r/S\) 共同分离，\(GJ/(mS)\lesssim 1\) 含软尾。真 \(D=s,\ q_{\rm small}=r,\ D_2=s\)，故 KMV 前因 \(J/(r\sqrt s)\)、真 \(\eta_f(s)\) 和两种号 \(\pm\) 的相恰为 \(e_r(\pm t v/g)\)：因 \(\overline{(\varepsilon g\bar m)s}=\varepsilon t\bar g(r)\)。随号保完整原 J/K Bessel 与 Maass parity。\(Z=r^2s/J\asymp S^3/J=:Z_0\)，\(V\asymp v\lesssim Z_0 A^{O(\tau)}\)。新的两号各再作**精确**互反
\[
             e_r(\pm p v/g)=e_g(\mp p v\bar r)\,e(\pm p v/(gr)).
\]
这里 \(p=t\)。第二个实相的尺度可达 \(V/G\)，不是有界误差，以下在 TT* 原位保留。其它第一、第二 Bessel 帽因 \(r/S,\ v/V\) 位于真紧集，按两稿已核的 Fourier 实模式分离。具体将各 \((r/S)\partial_{r/S},(v/V)\partial_{v/V}\) 移到原归一紧支测试窗；在 \(V\lesssim Z_0\) 的低端第二帽保 \((Z_0/V)^\theta\)、第一帽保 \(1+X_J^{-2\theta}\) 外，其余固定有限阶导数均软。对于每个模式，依 f 的标量只在共同谱 Cauchy 的外面，\(g,r,v\) 各单列的模一调制不动原范；不会为每个 f 换一张真 \(r,g\) 列。大于真软带两帽均有真实高阶 ODE 尾。

固定 \(s,p,V\) 与一号。令 \(\mathcal K_{v,r}\) 的原真列为 \(\sum_{g\sim G}\gamma_g e_g(\mp p v\bar r)e(\pm p v/(gr))\)；\(|\gamma_g|\lesssim1\)。在待估**正**算子范里将 r 列延到整区间，逐 \(g\) 项作 \(1_{(g,r)=1}\) 零延拓，原输入在非真 r 或原门不合处仍为零。\(G=O(1)\) 按同式，\(g=1\) 有限相为 1。选光滑非负 \(W(r/S)\) 在全部原列上 \(\ge1\) 作行 Gram；两层共享的那个 r 没有当成两个独立素。则
\[
 \|\mathcal K\|_{2\to2}^2\lesssim S(G+V), \qquad
 \sum_{v\asymp V}\left|\sum_{r\ {\rm true}}\varpi_r\mathcal K_{v,r}\right|^2
            \lesssim S^2(G+V).                                         \tag{3}
\]
证明：\(g=d a,\ g'=d b,\ (a,b)=1,\ \mathfrak l=[g,g']=dab\)，真实两端 \(a,b\asymp G/d\)，不要与原标签 a 或原 b 频相混。对 \(v,v'\) 固定，全 r Gram 的有限相在 \(r(\mathfrak l)^*\) 恰为 \(e_{\mathfrak l}(\mp p(v b-v'a)\bar r)\)；实相保持 \(e(\pm p(v b-v'a)/(\mathfrak l r))\)。关于 \(r/S\) 的相位导数 \(O_j(1+V/G)\)。真实 \(\mathfrak l\lesssim G^2\)，且 \(G^2+GV\lesssim S A^{-\kappa+O(\tau)}\)。所以在 r 的光滑 Poisson 后，所有非零对偶频按任意次分部合为任意负幂（完整有限和用平凡 \(\le\mathfrak l\) 已足）。零对偶给 \(S\,c_{\mathfrak l}(p(v b-v'a))/\mathfrak l\) 乘**该对自己的**有界实积分，绝不宣称各对积分相同或用其符号。

令 \(T=v b-v'a\)。若 \(T\ne0\)，因 \(p\) 比 \(g,g'\) 大，归一 Ramanujan 的模至多
\[
 \frac{(d,T)}d\,\frac{(a,v)}a\,\frac{(b,v')}b .
\]
在 dyadic \(a,b\asymp K_0,\ d\asymp G/K_0\)，先固定 \(a,b,v'\) 才对 d 求和；真实非零 \(T\) 与 d 无关，\(\sum_{d\asymp G/K_0}(d,T)/d\lesssim\tau(|T|)\) 含小档。对两边 \(\sum_{a\sim K_0}(a,v)/a\lesssim\tau(v)\) 与 b 的对应式，再合 \(v'\asymp V\)，非零支 Schur 行和 \(\lesssim SV A^{o(1)}\)。若 \(T=0\)，则 \(a\mid v,\ v'=v b/a\)。每个 \(a\mid v\) 真有 \(O(G/a)\) 个 d，和 \(O(a)\) 个 b（\(a\ge1\)）；故真实整等总 \(O(G\tau(v))\)，每对 \(|c_{\mathfrak l}(0)|/\mathfrak l\le1\)。列向同样，得 (3)，未按 v,v′ 删对角或非单位。这里真实稀素 r 只被放进算子定义的正输入，未在原 signed 迹把素换整。

所余 fixed D 谱 sieve \((1+V/D)\) 作用 (3) 的真 v 列，用本层 (1) 的第一个/第二个左根范和 (2)。除原 \(K^2/\mathcal R,\ N,\ D/Q\) 外的右 RMS 为
\[
 {J\over S\sqrt S}\,S\,\max_{1\lesssim V\lesssim Z_0}
          (Z_0/V)^\theta\sqrt{(1+V/S)(G+V)} .
\]
real 第一/二核均可不取 \(\theta\)；这里只写保全例外上包。真 \(F A^{-O(\tau)}\lesssim Z_0\lesssim S A^{-\kappa}/F,\ G\lesssim F\)；若 \(V\le G\)，\(Z_0^\theta\sqrt{G}\lesssim F^\theta\sqrt{Z_0}\)，其余 \(V\ge G\) 用 \(1/2>\theta\)。因此根前两项与 (2) 合后在 \(J\sim B\) 最坏（\(J^{1/2-\theta}\) 正增），所有大 J 的相对真幅
\[
 \lesssim {H^2 A^\theta F^\theta\over N\sqrt{SF}}
    \le A^{-.0109890+o(1)}; \qquad\text{仅 regular/hol 时无 }F^\theta.    \tag{4}
\]
这一改进来自 (3) 两复制的有号共享整数相消，非把先前大模表示的长度与小模表示的公用矩阵相乘。

#### 4. 中低 J：独立的大模 m 表；不能把例外的小第二频漏掉

在 \(1\lesssim J\le J_*\) 的原完整 dyad 用 dualcusp (3),(4) 的**另一** Voronoi（\(q=m,D_2=1\)），前因 \(J/m,\ Z_1=m^2/J\)，真实合 \(r,g\) 的相 \(e_m(\pm r v/g)\)，同方向因 \(SG\ll m\) 真射入。其 RMS 含 \( (Z_1/V)^\theta\sqrt{(1+V/S)(m+V)SG}\)；\((Z_1/V)^\theta\) 是允许例外后新增的第二核真价，非原 regular 公式。方根除 \(\sqrt{SG}\) 后再除 \(V^\theta\) 的函数在 log V 为 log-convex，最大在 \(1,Z_1\)。此区 \(Z_1\gtrsim S^2/(F A^\kappa)\gg S^{1/(1-2\theta)}\)（最小指数余量 .19057）。所以 V=1 亦受 V=Z₁ 的界。带 \(K^2/\mathcal R,\ N,\ D/Q\) 及 (2) 的归一为
\[
 \lesssim {H^2 A^\theta\over NS^3}
       [1+(B/J)^\theta]\sqrt{SG\,[J^2/m+J+Jm/D+m^2/D]} .              \tag{5}
\]
这再次是 log J 上正幂和的对数凸包，可分别在 \(J=1,J_*\) 估。取 \(G\le F,\ B=S^3/F\)：第一端至多 \(H^2 A^\theta\sqrt F B^\theta/(NS)\le A^{-.0311744+o(1)}\)；第二端至多 \(H^2 A^\theta F\,A^{\kappa/2}(S A^{-\kappa}/F^2)^\theta/(NS)\le A^{-.0847844+o(1)}\)。真 \(\delta=1\) 的 regular/例外均可取较弱 (5)。中低 J 与上节的分法在事前由原 B 帽规定，无点态选谱后再择号；\(D=t\) 交换真 \(s,t\) 原样，固定导子后的左计数已在 §1 单列。

角点复核：\(\nu=.275278/.275298,\ \pi=.499572/.499592,\ \eta=.061686/.061706,\ j_0=.166050/.172850,\ \sigma=\pi-j_0,\ \rho_P=j_0+\eta,\ f=\nu-\rho_P,\ h=\nu+\sigma+\pi+\eta-1\)（\(N,S,P,F,H\) 分别这些指数）。对 (4) 的最坏 \(2h+\theta-\nu-(\sigma+f)/2+\theta f=-.01098909375\)，其 regular 值是 −.016189；(5) 和 §2 余量见各式。故**在同一原 q,Λ 选择及全部真实原反密度下**，原内素 exact \(s,t\) 的所有旧 dilation 与全部真正离散谱可合以统一 \(A^{-.0108}\) 安全线性余量。这只去掉两个 genuine 单素导子，与已审 exact \(1,r\) 合并后高层 \(st,rs,rt,rst\) 的原有号谱仍开；不是 #517 充分比较或 frozen 目标的全闭。

**同一试验的可定位细账。** 本稿可固定原连续短池 \(m_0=n_0+1\)（\(n_0\sim A^{.018}\) 真素）、统一不放回 \(\Lambda\)。取 \(q_{\rm sam}\) 的常数比与软截使桶内每边至多一条真标签；如要相异内素及不整他处分子的全局良事件，失败概率 \(\lesssim M^2/S\)。见 [原 quotientline 的池、两阶段误差 (3),(5)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-common-prime-and-first-box-spectrum-pairs.md#L249-L302)、[原每条事前正票和相异事件](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-sidon-restrictions-and-native-fixed-level-axes.md#L45-L57)、[本原真 r 正父的确切 HS 与选图](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md#L98-L106) 及 [真实 \(I_2\) 的同样本期望](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-mixed-principal-and-native-packet-correlations.md#L188-L197)。两次复误差各自均方/预算平方 \(\lesssim A^{-.002266+o(1)}\)，故各限在 \(\mathcal R A^{-.0005}\) 内的失败率为 \(O(A^{-.001266+o(1)})\)。同素及大 gcd 的原款在抽前已付，不是条件事件。将真实 \(I_2\) 上限和本稿四张正票各取其已证期望上界的 \(100\) 倍（同一软损规范），五个失败率之和不超过 \(1/20\)。并交前两误差和可保的整数良事件，成功概率正；没有“取中某预定非空格”这样的额外先决。所有 J、谱号和四个旧 dilation 用同一个选择；(1) 不随谱门或 J 再抽。各 dyad \(G\) 若要一个参数给所有，事先将有限/对数多账作软倍联合 Markov 即可。

### 复合内层 m=st：整个小水平的原始首项，保 Q/r 的真归一而在物理整 U 上省 G

承 prime_r_linear_g、prime_r_spectral 与 innerlevels 的**同一选样**：\(s\ne t,\ 0<|j|,|k|\lesssim H,\ m=st,\Delta=jt-ks\ne0,\ n_*=A\Delta\)，三枚 \(r,s,t\sim S\) 真素不整 A，原限 \(r\nmid m\Delta\)。原 \(N,P,F=N/P,G,\mathcal R=N^2 S^3,\ K=SH,\ L=(q+1)q/M,\ LM\lesssim K^2\) 如前，\(G\ge F A^{-.009}\) 而短 G 已付。\(\ C=NS,\ T_0^2\asymp S^3H\lesssim C^2,\ \mathcal E=C^3N\)，故 \(K^2\mathcal E/\mathcal R^2=H^2/S\)。一个真实外实模式的有限次数导数可软，上游可积积分无改。本稿只证 level m **完整连续加全部离散**、不带额外 Hecke 因子的 leading signed scalar；其 r-local Gram 系列及 r-旧 dilation 另证，不把不同父的已付目录合并。

#### 1. 在同一原 Bessel 帽重建完整 m，非删高层后擅换模

对每真 \(a=(s,j;t,k),r\)，取 prime_r_spectral (1) 的两种原号、不同 b 的原 arch 帽，但把**整谱**取在 \(\Gamma_0(m)\) 无穷到无穷，并乘 \(1/(r+1)\)。定位 [原 Bessel 和 Kloosterman normalization](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md#L173-L214)，并用 [Pascadi Proposition E 两号](https://arxiv.org/pdf/2404.04239#page=15)。全原模式/所有正负 b 重合后，几何中恰是 \(c=m y,\ y\asymp Pr\) 的所有倍数；首帽**仍是** \(W_\ell(y/(Pr))\)，二帽 \(\widehat W_d(Nb/(my))\)。r 除数条件不在这个小层几何端。原 \(n=|A\Delta|>B\) 排谱指标对角，若在重合所有 b 前加回真实软尾，个别 \(b=\pm n\) 离原窗幂远，所有谱/几何及 Kronecker 项均可任意幂支付。为做真正全 b Poisson 临时加 \(b=0\)，其每 \(a,r\) 的真价 \(\lesssim N G/(mr)\)：\(c_{my}(n)\le (my,n)\le(y,n)\) 取绝对（此处 \((n,m)=1\)），\(\sum_{y\asymp Pr}(y,n)/y\lesssim1\)。物理新增零与谱正负端不混。

令 \(g\sim G\) 实短、\(1\le g\ll F<r\)。开 \(S(b,n_*;my)\) 的真单位 \(x\) 和 \(\Phi_{G,m}(b\bar r)\)，全 b Fourier 恢复：
\[
 B^0_{a,r}=\frac1{r+1}
  \sum_{\substack{g,\ y\asymp Pr,\ d\asymp N\\(d,y)=1,\ (rd+gy,m)=1}}
 w(g,d,y,r)\,e_{my}(n_*\bar x),\qquad x=d+yg\bar r_m\pmod {my}.       \tag{1}
\]
这里 \(\bar r_m\) 只需取模 m 的整代表，故 \(x\) 在模 \(my\) 唯一；\(x\equiv d(y)\)、\(r x\equiv rd+gy(my)\)。原前因 \(N/c\) 恰与 Poisson \(c/N\) 相抵。\(w\) 包含真实 \(\gamma_g W_d(d/N)W_\ell(y/(Pr))\)、原 r 颜色/模一权等；原 \(s,j,t,k\) 的独立右钟权照原不动。Bessel 的实模式用于谱估计时可拆，此次几何恒等先重合回同一原帽，不能把不同 \(b\) dyad 的截谱移来。

若 \(r\mid y\)，\(y=r\ell,\ \ell\asymp P\)；(1) 正是 prime_r_spectral (1) 原 \(Q=rm\) 的几何（再乘真 \(1/(r+1)\)），故可用 prime_r_linear_g (1) 的真 \(s\ne t\) Hilbert–Schmidt 界，对有界真 \(S/(r+1)\) 重做，该分量未抽 HS \(\lesssim\mathcal E/S^2\)。这里真实 \(r=s,t\) 孔已由原 \(Ur\) 的有限位 \((m,Ur)=1\) 自动排。若去掉 \(r|\Delta\)，每个 a 仅除数多个 r；逐个的 wrap 物理绝对价 \(\lesssim GNP/S\lesssim N^2/S\)，全 \(L M\) 归一 \(\lesssim H^2/S^2\)。原完整 HS 在合真 r 后使用，绝不由原未付总有号量直接“乘 \(S^{-1}\)”而不处理门。

今设 \(r\nmid y\)，置 \(U=rd+gy\asymp NS\)，是长整 level 而非旧端 \(u\asymp N\)。\((d,y)=1\) 给 \((U,y)=1\)；因 \((r,g y)=1\)，\(r\perp U\)。仅这支可将 \(x\) 写作真实 \(r^{-1}U(my)\)。互反
\[
 e_{my}(n_*\bar x)
   =e\!\left({n_* r\over myU}\right)
        e_U\!\left(-{A r\over y}\,\frac{\Delta}{m}\right).            \tag{2}
\]
实相尺度 \(AH/(NPS^2)\) 真有界（未必趋 0），连同 \(U=rd+gy\) 与原窗，在 \(d/N,g/G,y/(PS),r/S,s/S,t/S,j/H,k/H\) 的真紧盒作共同 Fourier；原算术颜色和分层门不参与光滑化。每模式的实权分别在行、右标签，模一或统一有界；物理范可取其共有非负上包。若 \(r=s,t\) 或 \(r|\Delta\)，(2) 是下面**只为恢复公共表而定义**的新延拓，非在不合法点倒 \(\bar r_m\)。

#### 2. 原 level、真 h 缩放及满矩形上的射影二能量

先把 \(r\nmid m\Delta\) 拿到 §3 重付，其他只依真实物理行的单位、整数门和实帽仍在。定 \(U,\ z=(U,A), c'=U/z\)。真实 \(r/y(c')\) 为单位，乘 \(A/z\) 是置换，于是射影表取于 \((1,\Delta/m)\) 的有限斜率，其余点补零；固定别的当地坐标，每个素幂降一层的有限纤维有完整单位加性频，和为零，全部非有限纤维零；模素降至单点亦包含真有限 0。因为 s,t 不整 A，\((m,U)=1\iff(m,c')=1\)。\(c'=1\) 可保唯一常数点。设 \(\mu_{U,h}(\xi)\) 是给固定地址 \(\xi=r/y(c')\) 的所有原行的绝对权和（含 \(1/(r+1)\)），\(h=(g,d)\mid U\)，置 \(g=h g_1,d=h d_1,\ (g_1,d_1)=1\)。在给定 \(U,d_1,g_1,h\) 后，
\[
 r d_1\equiv U/h\pmod{g_1},\qquad
 y=(U-rd)/g .
\]
原 r 整档至多 \(O(S/g_1)\)，因为 \(g_1\ll G<r\)，总每权 \(\lesssim h/G\)。相同 \(\xi\) 的必要条件 \(d\xi\equiv -g(c')\) 由 \(rd+gy=U\) 得。故 \((d_1,g_1)\) 在模 \(c'/ (c',h)\ge C/(O(1)zh)\) 的同一指数格中，框 \(N/h\times G/h\)。任何两不同真本原向量的行列式非零并被该模整除；在对角行列式 1 的缩放坐标中按辐角序即 [#567 (1) 的原几何证明](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md#L9-L19)，适于此任意整数指数模。故真正可选方向数 \(\lesssim 1+G z/(S h)\)。另一方面全部 \(d_1,g_1\) 仅 \(NG/h^2\) 个。于是
\[
 \sum_\xi\mu_{U,h}(\xi)\lesssim N/h,\quad
 \sup_\xi\mu_{U,h}(\xi)\lesssim(h/G)(1+Gz/(Sh)),\quad
 E_{c'}\lesssim \frac NG (1+G z/S).                                \tag{3}
\]
末式先逐 h 用总和乘峰值，再对 \(h\mid U\) 在平方根中三角仅软；原有限 Fourier 的正均方 \(E_{c'}\le\sum|\mu|^2\)，因 \(c'/J_{c'}\le1\)。同一 \((d,g)\) 若 d 非全模单位可给多个 \(\xi\)，上述总质量只计一次。

用 [#571(2) 原 prime-power 本原大筛](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md#L30-L47)，真实方向 \((st,\Delta)\) 为本原（两素 s,t 各处 \(\Delta\) 非零），两种有序排列至多常数原像；\(j,k\) 真短保证固定顺序的整差唯一读回。任取固定有共同实族的源表，完整真 HS 先对每 \(z\mid A\) 作
\[
 [T_0^2+(C/z)^2]\sum_{c'\asymp C/z}\tau(c')^2D_{\omega(c')}E_{c'},
 \quad D_j=C_0j!(C_1\Lambda)^j,\quad
 \sum_{v\le X}\tau(v)^{O(1)}D_{\omega(v)}\lesssim X .
\]
后式因有 j 个不同素因子的整数数目 \(\le X(\sum_{p\le X}p^{-1})^j/j!\)，\(j\ll\log A/\log\log A,\ \Lambda\ll\log\log A\)，未假 \(D_{\omega}\) 逐模软。合 z 的根三角给 \(\mathcal E/G\) 的平方上界，因 \(\sqrt{(1+G z/S)/z}\le z^{-1/2}+\sqrt{G/S}\)。\(T_0^2=S^3H\) 是原 \(S^2\times SH\) 方向面积，不以新大模的方盒替换。

#### 3. 真 r 孔与原完整反密度

对于任一 a，须从 (2) 的公共表中剔回 \(r=s,t\) 及所有 \(r\mid\Delta\)，这些位置共除数多；原 \(r\mid A\) 固定于所有表，完全不放。定 r 先做同一射影大筛，得到各 \(|B^0_{a,r}|^2\) 的完整 a 范。**合 r 后**局部能量仍给 (3)，因为同一正包上 \(\sum_r\sum_\xi |\mu_{U,r}(\xi)|^2\le\sum_\xi (\sum_r|\mu_{U,r}(\xi)|)^2\)。这一点也适用于上段的 z 根及同一按 r 正交的直和空间。故适应每 a 的实际这些真错误标签，经每行除数多的 Cauchy、再合全部 a，具有与完整表相同的 \(\mathcal E/G\) HS；非由有号分量单调。再用 innerlevels 稿末已定位的真实两级抽选的一点正期望 \({\bf E}[ L\sum_{\rm sel}|B_a|]\lesssim\sum_{\rm orig}|B_a|\)。原真实 \(O(K^2)\) 标签上的一次 Cauchy 及同一次 Markov 给
\[
 \frac{{\bf E}\,L\sum_{\rm sel}|B^0_a|}{\mathcal R}
       \lesssim\frac{H}{\sqrt{S G}}+\frac{H^2}{S^2}
       \le A^{-.015903+o(1)}.                                        \tag{4}
\]
因为 \(\max(2h-\sigma-f+.009)=-.031808\)。这是选中有号表中 complete m-level leading scalar 的实际误差，可与原几何及左 Hecke 正票共同选择；没有在原 b 端把带泛函外的大谱选择当进来。已付的是全部波数合来的小水平 **full** 谱，不是在 D=m 的 true r-old 中擅删其它来源。

### 真 r-旧复导子包的完整支付：两种物理管道、素幂读回与高 ω 真模拆账

承 innerold_geometry 的同一 \(Q=r m,\ m=st\) 原 raw 谱比较；\(r,s,t\sim S\) 三异真素，\(n_*=A(jt-ks),\ r\nmid m n_*,\ (s t,A)=1\)，\(C=NS,\ K=SH,\ T_0^2=S^3H\lesssim C^2,\ \mathcal E=C^3N,\ \mathcal R=N^2S^3\)，原完整 \(L\) 不变。全部有限次旧校正以同一组正票联合所选小表，非每个 k 或 f 换一份。前稿的单水平 leading (-.015903) 与本稿的真其余项同一验算。本文先还原 **所有** Q 级、在 r 处 old 的 cuspidal origin \(D\mid m\)，不预先凭薄帽将其中 D=m 独立出来。最后才从这个原包减去已在同 Q 证明的 \(D=1,s,t\) 完整原包。

#### 1. 真二乘二 Gram 的谱恒等，和两个真正的 b 长度

按 [Petrow–Young §2 平方自由真 Gram](https://arxiv.org/pdf/1608.06854#page=6)，对 level m 全部离散谱选同时对 \(T_r\) 对角的各旧族基，r 不整 m，真 \(\lambda(r)\) 实；[本项目已核明标准化](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md#L247-L274)。左右形式在低层 prime 处是否已旧不影响这个 r 处的 tensor 升层。在 \(n=|n_*|\) 于 r 单位时，左侧 r-提升只第一坐标有值；右侧 b 另有 \(r\mid b\) 的 \(\sqrt r\) dilation。因而每个 level m 的**实际**离散谱对的额外 r-因子为
\[
  \frac{1}{(r+1)(1-a_r^2)}
     \Big[\rho_f(b)-{\bf1}_{r\mid b}\sqrt r\, a_r\,\rho_f(b/r)\Big],
       \qquad a_r=\frac{\sqrt r\,\lambda_f(r)}{r+1}.                 \tag{1}
\]
外部乘其真 \(\overline{\rho_f(n)}\)、level-m harmonic/model 规范及原 b 符号的 Bessel；\(\rho_f\) 取 \(\sqrt y K\) 或 hol 的 Hecke 规范，使 \(T_r\rho(n)=\rho(rn)\) 于 \(r\nmid n\)。这包含原每一种 \(\delta'|m/D\) 的旧包，非只取 level m 的新形式。真 r 处无坏 ramification，没有将 m 的旧 Gram 替成一。

把 \(1/(1-a_r^2)\) 展为 \(0\le k\le7\) 另加尾。第 k 层，\(\epsilon=0,1\) 分未稀与 \(r\mid b\) 两份，系数精确为
\[
       w_{k\epsilon}(r)=(-1)^\epsilon\,
              \frac{r^{k+\epsilon}}{(r+1)^{2k+1+\epsilon}},
       \qquad \lambda_f(r)^{2k+\epsilon},\qquad b=r^\epsilon b' .
\]
前一系数 \(\asymp S^{-k-1}\)。\(r\nmid n\) 的 Hecke 本原递推把 \(\lambda(r)^{2k+\epsilon}\rho_f(n)\) 写成 \(0\le i\le k\) 的固定整数系数 \(\rho_f(n r^{2i+\epsilon})\)；实平凡中心特征兼容共轭，正幂不会换 Maass 的奇偶。每固定 \(k,\epsilon,i\) 现在是**完整 level m 离散**的相应两指标。\(a_r^{16}/(1-a_r^2)\ll S^{-8(1-2\theta)+o(1)}\)，\(\theta=7/64\)。余项可在原 Q 的 r-old 表直接付：用全 \(O(B)\) 个 \(|b|\lesssim B A^\tau,\ B=S^3/F\)，逐 g、r，\(n\ll A K\)，右臂各 \(\delta'|m/D\) 的 \((\delta')^\theta|\lambda_f(b'/\delta')|\lesssim B^\theta\)，另给 \(\sqrt r\,a_r\ll S^\theta\)。各 D 级 \(\sum h_f\lesssim A^{o(1)}\)，\(D/m\le1\)，最初两号帽至多 \(1+(P S^3)^{2\theta} A^{-\theta}\)（\(n\ge A,J\ge1\)）；谱高与 b 远尾按已核原帽。乘 \(LM/\mathcal R\cdot NS/(r+1)\) 后，余项相对上界
\[
 \lesssim \frac{H^2}{NS}\,GB(AKB S)^\theta
       [1+(P S^3)^{2\theta}A^{-\theta}]S^{-8(1-2\theta)}
 \le A^{-.87944+o(1)} .
\]
这里不要求事后每个高 \(\lambda_f(n)\) 小。

用完整 m 的 Kuznetsov 作几何恢复时临时加其全部连续谱，**另确实付出**。从 [Young Thm 6.1](https://arxiv.org/pdf/1710.03624#page=12) 的 level-m 真实 cusp 公式，\(n r^{2i+\epsilon}\) 仍是 m 的单位，真实除数臂的规范为 \(1/(m\alpha)\)，\(\delta'=\beta f_0/\alpha\mid b'\)（\(f_0|m\) 标 cusp，不是谱向量）。左除数系数软，第一帽 real 谱软，原 (1) 外的 \(S^{-k-1}\) 不变。在 \(\epsilon=0\) 用 prime_r_spectral §2 的原两变量超曲线分拆，真实 reduced denominator \(m/(m,\delta')\)，得每 g 的整 b′ 份额 \(\lesssim m\)；\(B/m\ll m\)、\(\sqrt B\ll m\)。\(\epsilon=1\) 的 \(b'=b/r\) 真实总长度 \(\lesssim B/S\lesssim m\)，用原除数绝对和已足。补入连续整包包括全部 cusp、谱尾与真正两号，仅费 \((H^2/(NS))G\lesssim A^{-.221022+o(1)}\)，不是宣称高导子全无连续谱。几何两正负 b′ 与实帽重合时，几何原点 \(b'=0\) 用 \(|c_{my}(n_* r^{2i+\epsilon})|\le(y,n_*r^{2i+\epsilon})\)、除数平均，逐 \(a,r\) \(\lesssim NG/(m r^{k+1})\)；若软尾重合带 Kronecker 对角则 \(|b'|=n r^{2i+\epsilon}\) 远大于 \(B/r^\epsilon\)，可任意幂小。

几何测试的比尺不能固定成旧 y。原变换的自然输入是 \(\sqrt{n|b|}\)，现在是 \(\sqrt{n r^{2i+\epsilon}|b'|}=r^i\sqrt{n|b|}\)。因此 \(c=m y,\ Y_i:=P S^{i+1}\asymp y\)；实际两帽为 \(W_\ell(y/(P r^{i+1}))\) 和 \(\widehat W_d(N r^{i+\epsilon} b'/c)\)。外部的 N 没有变。全 \(b'\) Fourier 在原孔，产生普通正整数 \(d\asymp N S^{i+\epsilon}\)，前因恰 \(r^{-i-\epsilon}\)。故每个恢复后原行权绝对值 \(\lesssim S^{-k-i-1-\epsilon}\)；相位仍真 \(e_{my}(n_* r^{2i+\epsilon}\bar x)\)，其中
\[
 x=d+yg\overline r_m \quad(\epsilon=0),\qquad
 x=d+yg \quad(\epsilon=1),\qquad (x,my)=1 .                        \tag{2}
\]
\(x\) 作为模 my 代表，首式 \(\bar r_m\) 的升举无关，源自原 \(\Phi_{G,m}(b\bar r)\)；未将两个 b 跨 dilation 的实尺度混合。

#### 2. 真线性 y 地址：付整 \(\epsilon=1\) 以及 (2) 第一列的 wrap

令 \(C_i=C S^i\)。在 \(\epsilon=1\) 置 \(U=d+gy\asymp C_i,\ W=S^{-k-i-2}\)。\((U,my)=1\)，真相为
\[
   e(n_* r^{2i+1}/(myU))\, e_U(-A\,r^{2i+1} y^{-1}\Delta/m).
\]
实相的尺度（连 \(i\) 的固定常倍）仍 \(AH/(N P S^2)\asymp_{\rm soft}1\)。同 innerold_geometry §1 于所有真归一参量平滑分离，外权不需正，有限投影只以固定正包计范。对每 \(U,y\)，整 \(g\sim G\) 给 \(d=U-gy\) 唯一，故真实各 \(r,y\) 聚权至多 \(O(GW)\)。若 \(r\mid U\)，写 \(h=v_r(U),\ U=r^h U_0,\ (r,U_0)=1\)，否则 h=0。 因 \(U\lesssim N S^{i+1}\) 且 \(N\ll S\)，有 \(h\le i+1\le 2i+1\)，可完全约去该 r 幂。\(z=(U_0,A)\mid A,\ c'=U_0/z\lesssim C_i/(z S^h)\)；真实 \(r^{2i+1-h}/y\) 处处为 c′ 单位。原 r 不整 \(A m\)，故在真标签上 \((m,U)=1\iff(m,c')=1\)。定 \(z,h,c'\) 即定 \(U_0\)，每 r 给一 \(U\)；原 \(y\asymp Y_i\) 在固定地址每 r 仅一个模 \(c'\) 类，至多 \(O(1+z S^h/F)\) 个。故这一非负 envelope
\[
 \sum_\xi\mu(\xi)\lesssim S\,Y_i\,G W\lesssim N S^{-k},\qquad
 \sup_\xi \mu(\xi)\lesssim S G W(1+z S^h/F).
\]
以 #571 之 \(\sum_{c'\le X}\tau(c')^2D_{\omega(c')}\lesssim X\) 及 h 的有限个真值，得到每 z 的完整带权二能量
\[
 \sum_{c'}\tau(c')^2D_{\omega(c')}E_{c'}
       \lesssim N^2 G S^{-2k}\,(S^{-h}/z+1/F)
       \lesssim N^2G S^{-2k}.                                      \tag{3}
\]
取真大筛半径 \(T_0^2+C_i^2\ll C_i^2\)，相对 \(\mathcal E\) 至多 \(G S^{2(i-k)-1}\le G/S\)。这支是完整两钟的真实 HS，不将非单位 r|U 直接删。\(h>0\) 时向 \(r=s,t\) 的人工延拓只为公共表；在真实门仍按下节逐 r 排回。

若 \(\epsilon=0,\ i\ge1,\ r\mid y\)，**不须假** \(r^2\nmid y\)。写 \(y=r y_0\)。\(x\bmod m y_0\) 恰等于 \(d+g y_0\)，因为原 (2) 之差为 \(g y_0(r\bar r_m-1)\)。分子含 \(r^{2i}\)，相位严格为 \(e_{my_0}(n_* r^{2i-1}/(d+g y_0))\)，保额外真实 \(r\nmid d\) 及 \((d+g y_0,my_0)=1\)。所有范围与权正规完全是上一段参数 \(i'=i-1,\ k'=k\)：\(d\asymp N S^i,\ y_0\asymp P S^i,\ W=S^{-k-i-1}\)。故 (3) 重付此包。\(i=0\) 的 wrap 则正是 innerold_geometry 的原 r 倍数母，另乘 \(O(S^{-k})\)，不在零整频除 r。

#### 3. 其余 \(\epsilon=0,\ i\ge1,\ r\nmid y\)：真实非零载体与稀高 ω 模

\(U=rd+gy\asymp C_i,\ d\asymp N S^i,\ y\asymp Y_i,\ (r y,U)=1,\ W=S^{-k-i-1}\)。相位准确为
\[
 e(n_*r^{2i+1}/(myU))\, e_U(-A r^{2i+1} y^{-1}\Delta/m).
\]
与前两支同样分离真有界实波、无事后 \(a,r\) 的任意共同权。定 \(z=(U,A), c'=U/z\)。去掉 \(A/z\) 的置换后，地址 \(\xi=r^{2i+1}/y(c')\) 满足 \(d\xi\equiv -r^{2i}g(c')\)。若同一 U 和同一 \(\xi\) 的两真行相遇，则
\[
  U\mid A T,\qquad T=r^{2i}g\,d'-r'^{\,2i}g'd .                    \tag{4}
\]
给定 \(r,g,d,r',g',d'\) 后，若 \(T\ne0\) 真整数，则 U 仅除数多个，每 U 各 \(y=(U-rd)/g\) 唯一，所有数的高度为固定多项式。这给全部此类相遇的**未乘 \(D_\omega\)** 权二能量 \(\lesssim (S G N S^i)^2 W^2=N^2 G^2 S^{-2k}\)。若 \(T=0,\ r\ne r'\)，则 \(r^{2i}\mid d\) 因两真大素不整 \(g'\) 且互异，矛盾于 \(d\asymp N S^i\ll r^{2i}\)（\(i\ge1,N\ll S\)）。故 \(r=r',\ g/d=g'/d'\) 同一真有理。该矩形的相等对数 \(\lesssim G N S^i\)：按两倍率 \(h,h'\) 分组，或按可公约乘数 \(h/\gcd(h,h'),h'/\gcd(h,h')\) 互素且两者同 dyad，固定这两乘数的矩形小 \(1/\max(h,h')^2\)，合为对数。选 S 个 r 后，物理 \(U\equiv rd(g)\) 至多 \(O(C_i/G)\) 个（不假 U 任取）。整等能量至多 \(S\cdot GNS^i (C_i/G)W^2\ll N^2 S^{-2k}\)。由此 \(\sum E_{c'}\lesssim N^2 G^2 S^{-2k}\)，也可逐 r 分表并在正 envelope 中合回。

**良模**取 \(\tau(c')^2D_{\omega(c')}\le A^{.14}\)。#571 完整的 \(C_i^2\) 归一结合 (4)，相对 \(\mathcal E\) 至多 \(A^{.14}G^2 S^{2i-2k-1}\)。此处不从 (4) 声称单个除数 \(D_\omega\) 软。

**坏模**的真实个数在 \(c'\asymp C_i/z\) 至多 \((C_i/z) A^{-.14+o(1)}\)，由原 \(D_\omega=C_0\omega!(C_1\Lambda)^\omega\) 的同一初等一矩。另须逐模能量。写 \(h=(d,g)|U,\ d=h d_1,g=h g_1\)；定 U 与 \((d_1,g_1,h)\) 的真实 r 仍只有 \(O(S h/G)\) 个，故这份 h 的总质量 \(\lesssim (N S^i G/h^2)(S h/G)W\lesssim N S^{-k}/h\)。固定 U,r,\(\xi,h\)，同模 \(c'/(c',h)\) 的 \(d_1\xi\equiv-r^{2i}g_1\) 是单位斜率格；因 \(r\perp U\)，指数 \(\ge C_i/(O(1)z h)\)。本原向量框 \((N S^i/h)\times(G/h)\)，由相邻不同整本原向量的行列式迫束，仅 \(O(1+G z/(S h))\) 个；每个 \(y\) 唯一。**在这一步**可合 S 个 r 得每地址权上界 \(S W(1+G z/(Sh))\)。所以对 \(h|U\) 作平方根三角后
\[
                 E_{c'}\lesssim N S^{-2k-i}(1+G z/S).              \tag{5}
\]
固定一个坏模，\((st,\Delta)\) 的每一真有限方向在原矩形内有 \(O(1+T_0^2/c')\) 个原始整数方向，不同两端的行列式必为 \(c'\) 的非零倍数；每方向至多两真原像。这对一般合数亦成立，\(\#\mathbb P^1(c')\lesssim c' A^{o(1)}\)。故**单模**方向二范 \(\lesssim (T_0^2+c')E_{c'}\)，不需本原合层常数。以坏模真实个数一次作跨模 Cauchy，再一次数每个真 (5)；坏模完整 HS 相对 \(\mathcal E\) 至多
\[
   A^{-.28+o(1)} S^{2i-2k}\,[1+T_0^2/C_i]
      \ \lesssim\ A^{-.28+o(1)}[1+SH/N].                           \tag{6}
\]
逐 z 的细式带 \( (1+Gz/S)/z^2\) 与 \(c'\asymp C_i/z\)，只会缩小；所有 \(z|A\) 取根再合仍软。\(-.28\) 来自坏水平的两份稀度，不靠在除数载体里逐模估 \(D_{\omega}\)。

#### 4. 从未乘探针的谱回到原完整 old 包

一般每 a 的真排除 \(r\mid m\Delta\)，包括 \(r=s,t\)，只除数多个 r。各支以相应**延拓**作完整射影变换，仅在 \((m,c')=1\) 取有限点；若 \(r\mid U\) 的缩模人工许可了 \(r=s,t\)，仍是同一要扣的真名单。固定 \(r\) 分做 #571 或 (6) 的单模 Cauchy，\(\sum_r E_{c'}(\mu_r)\le E_{\rm abs}(\sum_r|\mu_r|)\) 这里右式指**物理**各地址绝对权合后的平方和，非其任意符号 Fourier；以 \(c'/J_{c'}\le1\) 回到正包。故从原每 a 的除数多名单 Cauchy，再以各支计数，所有这些交/有号恢复与完整表同样上界。\(r\mid A\) 一直全表共同排除；\(s,t\) 均为 A 单位，补余的原孔未冒成为全单位的虚点。

(3)、良模、(6) 以及前稿 leading 的真实 HS 分别乘 \(K^2\mathcal E/\mathcal R^2=H^2/S\) 后，最坏**平方**指数依次不超过
\[
 2h-2\sigma+f=-.279266,\qquad
 2h-2\sigma+2f+.14=-.091724,\qquad
 3h-\nu-.28=-.044884,\qquad
 2h-\sigma-f+.009=-.031808 .
\]
按 innerlevels 同一 16 角分别取最大，\(0\le i\le k\le7\) 的 \(S^{2i-2k}\le1\)。正误差只需 \({\bf E}L\sum_{\rm sel}|B^{(k,i,\epsilon)}_a|\lesssim\sum_{\rm orig}|B^{(k,i,\epsilon)}_a|\)，这对每张先固定的完整物理表（含事前唯一真 r 除数门）由原 \(q|\mathrm{nonzero}\) 和 \(\Pr(\beta\in\Lambda)=M/q\) 成立，不须各 k 再抽。与前两稿所有已证严格正票一次 Markov，可保归一幅安全 \(A^{-.0157}\)；第一稿所述原几何逼近自身较弱的抽样误差不是这个投影的幅。

精确减法是：每个 \(k,i,\epsilon\) 的**全 level m**几何减掉为反演临时加入的 m-Eisenstein，等于该 Hecke 修正下的全部 m 层离散（包含 exact 1、s、t 的 m-old 投影）；这些原低起源在本步骤**不删**。合两种 \(\epsilon\) 的实际符号与 k 系列，再加单列的极小余项，式 (1) 正好给原 level Q 上 \(\sum_{D|m}\mathcal T_{Q,D}^{\rm disc}\)，每个 D 的所有 \(\delta'|m/D\) 和 \(r\delta'\) 已全数恢复。此时且只此时可以减去 prime_r_spectral 的完整 \(Q,D=1\)、innerlevels 的完整 \(Q,D=s,t\)（同一次取样的真实原父，非各 leading 波的替代）。由三角，原 exact 复导子 \(D=st\) 的**完整**离散谱，包括所有可能的例外和所有 r 旧 dilation，获安全 \(A^{-.0108}\) 同原线性余量（低起源取两稿已有的安全值），没有冻结任一 \(\lambda_f(A\Delta)\) 响应。原仍未证 \(D=rs,rt,rst\) 的真实放大有号余部，不能称全部 #517 或 Goldbach 冻结目标已过。

### 省去一个内素 t 的完整 rs 水平首项：真长 y Poisson 后同一 Kloosterman 与不足 G² 个有理时间频率

承 prime_r_spectral、innerlevels、innerold_geometry 的同一 raw、真完整抽样标尺。三异真素 r,s,t∼S、Q=rst，m=st，(A,Q)=1，a=(s,j;t,k)，0<|j|,|k|≲H，Δ=jt−ks≠0，r∤Δ，K=SH，C=NS，𝓔=C³N，𝓡=N²S³；P=N/F，真 g∼G≤F、g>0。原反密度 L=(q+1)q/M 绝不改。先证明 Q 谱在 t-旧的 **complete level rs leading scalar**：在原两号 arch、原所有 Hecke 指标的 Kuznetsov 中换水平为 rs，乘 1/(t+1)，含该水平全部离散与连续，非 exact D=rs 及其 2×2 旧校正的同义词。对称互换 s,t 时说明见末节。

#### 1. 先合原 b；r|y 也保留真单位孔

[上游原 Q 谱和归一](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c918859c486232dac63fe5dea1262ee6e0b84dc0/collab/dot/2026-12-18-3116-native-gram-and-mixed-reciprocal-responses.md#L173-L214)；两号 [Pascadi, Prop. E](https://arxiv.org/pdf/2404.04239#page=15)。把两原 b 号和各 dyad 按相同原帽复原后，small-level 几何是 c=rs y, y∼Pt，原调制 e_st(−g b/r) 与权 Wℓ(y/(Pt)) \widehat W_d(Nb/c)。不把原调制错误地降到 rs。临时补 b=0 每 a,r 的费用 ≲NG/(rst)：因 (rs,AΔ)=1 且 Σ_{y∼Pt} (y,AΔ)/y≲A^o(1)；原两号 b=±|AΔ| 的可能 Kronecker 对角远超 B=rst/F，整实帽快速尾足以支付。原 Fourier 约定 \hat W(v)=∫W(x)e(−vx)dx，x(c) 在 S(b,AΔ;c) 中为单位。对全 b 作整数 Poisson，原物理 d 真满足
\[
 d\equiv t x-r y g\bar r_{st}\pmod{ct},\qquad d\asymp Nt,
 \quad U=(d+gy)/t\in{\mathbb Z},\quad U\asymp N.
\]
这是 c/N 的 Poisson 前因消原 N/c，而非 ct/N。取 l₀=(r\bar r_{st}−1)/(st)，每个 U,g,y 真给一个 x≡U+s y g l₀(c)。故 x≡U(sy)、tx≡d(r)；(x,c)=1 当且仅当 (U,sy)=1 与 r∤d。U≍N<r,s,t；特别不需 y 和 r 互素。r|y 时 d=tU−gy 在 r 仍真单位，以下公式完全同用。原真帽变成 W_d((tU−gy)/(Nt)) 和 Wℓ(y/(Pt))；真实 d 正窗不可先删。

由 \bar x−\bar U≡−s y g l₀/(xU)(c)、l₀≡−1/(st)(r)，逐原行准确得到
\[
 e_{rsy}(A\Delta\,\bar x)=e\!\left(\frac{A\Delta}{rsyU}\right)
 e_U\!\left(-\frac{A\Delta}{r s y}\right)
 e_r\!\left(\frac{A\Delta\,g}{sU(tU-gy)}\right).                   \tag{1}
\]
实相尺度 A K/(S²·PS·N)=AH/(NPS²) 为常数量级，不称 o(1)。在 U/N,y/(PS),r/S,s/S,t/S,Δ/K,g/G 上，原归一窗及实相的固定阶导数一致有界（G/F≤常数）；故可用紧支可积实 Fourier 模式分离，保原外真素颜色、有界可分原 γ_g 与 a 的复系数。可选公共 y 长 Y=PS（t/S 比仍在真实帽内），不把 sharp 有界素权作光滑。

#### 2. 一个真正的共同 Kloosterman，和一个极短时间调制

固定 U,r,g，以模 c₀=rU 的全 y 完成（r⊥U）。U 局部 y 为单位，r 局部 z=y−tU/g 必为单位；g<r，两个单位条件恰为 §1 的原条件。取 Fourier 模式 h 后的两真局部和分别为
\[
 S(h\bar r,-A\Delta\,\overline{sr};U),\quad
 e_r(ht/g)\, S(h\bar U,-A\Delta\,\overline{sU};r).
\]
故 CRT 的积**恰为** e_r(ht/g)S(h,−AΔ·\bar s;c₀)，不是两个独立上包。真实 Poisson 因子 Y/(rU(t+1))≍P/C；实对偶 h≲F A^τ，因为 c₀/Y≍F。常数比例和所有 θ/外实模式保留，远端可用原 Schwartz 与可积模式的任意阶矩，取 τ 任意小。上游 r∤AΔ 的 h=0 当地为 c_r(AΔ)=−1，U 处绝对≤(U,AΔ)。逐 a,r,g,U 求和给每 a 绝对幅 ≲PG，未用原取样均匀；乘 LM/𝓡 后 ≤H²/(NS)≤A^−.268564。

余 h≠0，写
\[
 e_r(ht/g)=e_g(-h t/r)\ e(ht/(gr)),\qquad
 \beta=-h\bar r/g\in{\mathbb Q}/{\mathbb Z}.                         \tag{2}
\]
以下所有 r,g 的 β 在同一分母≤O(G) 的有理数表，至多 O(1+G²)；g=1 得 0。最后真实因子切 t/S 模式：按 |h|≤F A^τ，其频宽 O(A^τ(1+F/G))，可如紧支 Fourier 变换在超此整数频后任意次分部；保留的每模式系数模 O(1)，即根三角损 ≤ A^o(1)(1+F/G)。具体在其它归一变量与 t 先分离好后，将 exp(2πi ht/(gr)) 乘固定 t/S 帽，取它关于 t/S 的 Fourier 级数；系数正是中心 S h/(gr) 的移位 Schwartz 值，不是任给 g,r 不同的测试 t。这样可与其它可积模式逐项合回。

#### 3. 同一个频率表上的原加性 Parseval 与射影大筛

先作 §4 的 true-r 门临时扩张。定一个公共实模式及 (2) 的实频号。把剩下的算术按 β 合成 B_β(s,Δ)；原 t 只还在 e(βt) 与模一/有界的外实模式，不留在源。轮流可保两个独立右钟外权，以下 HS 取模²时它们模有界。固定 s,Δ，真 k 至多 O(H)，且 jt=Δ+ks≠0；这个非零整数只有软多个真素 t 与 j，有
\[
 \sum_{\rm actual\ a}\big|\sum_\beta e(\beta t)B_\beta(s,\Delta)\big|^2
 \lesssim H\,G^2 \sum_\beta\sum_{\substack{s\sim S,\ |\Delta|\lesssim K\\(s,\Delta)=1}}
                         |B_\beta(s,\Delta)|^2 .                     \tag{3}
\]
实际 Δ 在模 s 是真非零 jt，故 RHS 只用本原向量 (s,Δ)。这是对实际 t-依赖脉冲的行 Cauchy，不将 t 复当独立的 S 个外水平。

令 z=(U,A)|A, c'=rU/z；r∤A 且 U<r，给定 z,c′，r 若存在就是 c′ 中唯一可能的 S 档素因子，U=z c′/r 已定。固定真 c₀ 后，每 h 与 β 中能给该 β 的 g 只有 O(τ(|h|)) 个：其既约分母恰 g/(g,h)（r⊥g），剩因子整除 h。对每真单位 x(c₀)，Kloosterman 开为 e_{c₀}(hx)e_{c′}(−(A/z)(Δ/s)\bar x)。每个 \bar x(c′) 的纤维≤z，乘 A/z 于 c′ 单位。故本原 projective 输入的 E_{c′,β}≤其有限单位频源的平方和；合 β 后先对 x(c₀) 扩整圈，再作真不同 h 的 Parseval：
\[
 \begin{split}
 \sum_\beta E_{c',\beta}
 &\lesssim z (P/C)^2
  \sum_{\beta}\sum_{x\bmod c_0}
      \left|\sum_h e_{c_0}(hx)
             \sum_{g:\,-h\bar r/g=\beta} w_{h,g,r,U}\right|^2\\
 &\lesssim z(P/C)^2 c_0 F G \lesssim zP^2FG/C .                    \tag{4}
 \end{split}
\]
真 w 包含归一的 y Fourier 帽、(2) 实频移位实帽、原 γ_g 与实际 r 色，不依 x；|h|≤F A^τ≪c₀，±h 不被相等化；若固定 h 尚有 g 别名，先以 τ(|h|) Cauchy。此处不把取模内的真 y 孔删除：在 (1) 它们已准确给两个局部 Kloosterman，真 \bar x 只在单位出现。

在有限斜率补 e_{c′} 的真单位 Fourier、所有非有限图点补0，每位从模 p^k 到 p^{k−1} 的子纤维均值为0（p 时含有限 0，∞补0）；c′含 r 故不为1。方向 (s,Δ) 的真实矩形 S×K，SL₂(R) 变形半径平方 T₁²≍S²H。依 [#571(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md#L30-L47)，定 z 右方给
\[
 [T_1^2+(C/z)^2]\sum_{c'\asymp C/z}\tau(c')^2D_{\omega(c')}
                     \sum_\beta E_{c',\beta}
 \lesssim C^2 P^2 F G .
\]
用了同 innerold_geometry §2 的真实平均 Σ_{c′≤X}τ(c′)²D_{ω(c′)}≲XA^o(1)，非逐 c′ 软；只用 T₁²≪C² 且 (4) 的 z 由层数 C/z 支付。最后 z|A 只软倍根三角。

#### 4. 真孔、原反密度和结论

在上述公共表 r∤A 是全层先固定的，r=s 则方向第一坐标非单位、原表正好0；r=t 或 r|Δ 对每 a 仅除数多个。固定 r 的所有本原 E 与 (3),(4) 同证；以 r 为额外直和坐标时每 c′ 只有一个 r，所以总费用不增。逐 a 先对这些除数多个 r 作 Cauchy，再用这个正直和，合法减回真实原孔，不把适应于 a 的有号子图假作正单调。r=t 碰撞只在临时 Kloosterman 表定义，不在原模 st 倒不存在的 \bar r。原 s,t 方向仍异，不扩原 s=t。合实频根三角的 (1+F/G) 后得到
\[
 \frac{\sum_{a\ {\rm true}} |B^{\rm lead}_{a}|^2}{\mathcal E}
 \lesssim \frac{H G^3}{F S}(1+F/G)^2
 \lesssim \frac{HF^2}{S}\le A^{-.068300+o(1)}                       \tag{5}
\]
（此式主指非零 h；零及 b=0 已另付）。这是全部 t 不匹配和全部非零 h、非只少数 (j,k) 带。按 innerlevels 末附已定位原 quotientline (3)–(5)，对这个事前完整表用真实 E[LΣ_sel |B_a|]≲Σ_true |B_a|，且 true 标签数 O(K²)，仍同原好抽样与其它固定张正票联合选。故完整 leading 的已选原**幅度**可取任一严格小于 .030793 的省量（16 共角 max(3h+2f−2σ)=−.061586 是平方，不是线性）。互换 s,t 后 Δ/m、真实权和正负号对调，起始 e_st(−g b/r) 对两个内素对称，完全给同一结论。只证明 Q 处缺一内素的完整低层 leading 组合，未在其中删连续或另一低来源；t-旧两 dilation、Hecke 权和 exact D=rs,rt,rst 继续。


## 三素 31.16：固定行列式的整体角色分解

### 固定真实行列式的整导子：低导子全付、满导子的双 Poisson 与原高位余项

这是原 PQR 31.16、未抽 h 的四完整短帽线性比较，依 clockright_native_linearprimitive (1),(2),(5) 及其引述的书面 #573(1)。不是将早前任意一般频率掩膜放入新比较，不是 Lean 证明。以下 ≲ 允许任意小的原软损；常数尺度可取 U=A/P，故 U≍NS²/H，V=S/H，c=ut，u∼N 为真素，t=rb∼S，(A,c)=1，P=N/F。D=∏s_i，Y≍S²H，原标尺 𝔅=N²S⁵。

#### 1. 只在同一完整父取必需的本原门

从 linearprimitive (1) 开始；原有号外表是
\[
 SY\sum_{u,t}\omega_t\sum_{(m,c)=1}\sum_{\mathbf s}
 \widehat W(-Ym/(uD))\prod_{i=1}^4 b_{i,s_i}(\epsilon_i m\,\bar c\bmod s_i).
\]
仍须乘该文的真实短整行权 \(w_P(-A/m\bmod u)-P_w/(u-1)\)。四个 \(b_{i,s_i}\) 保原 \(a_i(s_i)\)、各自的实 \(j_i\) 帽、\(\theta_i\)、符号、\(s_i^{-1}\)。沿用该文 (2)：给整个四钟一个任意只依实际 \((c,m)\) 的有界乘子，归一幅至多
\[
 H^2/S\le A^{.006734+o(1)}.                                      \tag{1}
\]
理由是先对真正 \(\widehat W\) 和互反实因子 \(e(-\epsilon_i mj_i/(cs_i))\) 在原归一 dyad 作可积 Fourier 分离，\(X=m(c)\) 在真 c 单位、每 \(X\) 只有软倍 V 个 m，四张表各自是同一色、与 c,X 无关的原 #573 四矩表，原外 \(SY/S^4\) 不减。不能把四个未合的内钟标签先绝对化。真实均匀中心 \(P_w/(u-1)\) 因此先按 \((H^2/S)/F\le A^{-.040808+o(1)}\) 付掉。余项内对每原 \((c,X)\) 只可能一个真 \(\ell\sim P<u\)，\(\ell m\equiv-A\pmod u\)，实际帽为 \(w(\ell/P)\)。

这里 **不继承** 以前可选的 \((t,\ell y)=1\)、\((m,\ell)=1\) 或 \((D,m\ell y)=1\) 等门。只施 linearprimitive §3 的整升举换网格，取 \(L_*=\mathrm{rad}(A)\)，因 \((A,c)=1\)，得到常数乘子 \(\gamma_A=A/\phi(A)\) 和真门 \((m,A)=1\)。具体：在每固定 \((c,X,\ell)\) 的完整 \(m=X+ck'\) 和中，对 \(b\mid\mathrm{rad}(A)\) 每个小 \(b<V A^{-O(\tau)}\)，\(b|m\) 是一条 \(k'\) 进程；真实 \(\widehat W\) 的 Poisson 只留零别名，所以恰是 \(1/b\) 原幅。大 b 在实际 \(|m|\lesssim U A^\tau\) 每行仅软多个 lift，补其 \(1/b\) 同价；合所有 b 为除数级，误差归一 \(\lesssim H^2/(S V)\le A^{-.156670+o(1)}\)。\(\gamma_A\sum_{b|\mathrm{rad}(A)}\mu(b)/b=1\)。这是替换测度，不是称原非单位项自身小。此后只估
\[
 \gamma_A SY\!\!\sum_{u,t,m:\ (m,cA)=1}\!\omega_t
 \sum_{\mathbf s}\widehat W(-Ym/(uD))\prod_i b_{i,s_i}(\epsilon_i m/c)
 \sum_{\ell,y:\ uy-\ell m=A}w(\ell/P).
                                                                    \tag{2}
\]
\(y\) 可正可负，所有下述新算子都不动原 \(s,j,\theta\)。

#### 2. 原行上的实际乘法角色恒等式与整个真导子

分 \(g=(A,\ell)\mid A\)，\(a=A/g,\ l=\ell/g,\ y'=y/g,\ L=P/g,\ Z=a/u\)。因 \(u\nmid A\)，必有 \(g\mid y\)。非空 g 有 \(L\gg1\)、\(a=LU\gg N\)，\((u m l,a)=1\)，实际 \(uy'-lm=a\) 又强 \((y',a)=1\)。选固定实光滑 \(\Psi\) 紧支于 \((1/2,3/2)\)，\(\Psi(1)=1\)。对真整数 \((l,y')\)，模 a 的行列式同余乘 \(\Psi((uy'-lm)/a)\) 恰选字面等于 a。因此 (2) 的最后一项严格等于 \(\sum_{g|A}\sum_{d|a} C_{g,d}(u,m)\)，其中
\[
 C_{g,d}={1\over\phi(a)}
 \sum_{\operatorname{cond}(\eta)=d}^{\eta\bmod a}\eta(u)\bar\eta(m)
 \sum_{l,y'\in\mathbb Z}w(l/L)\Psi((uy'-lm)/a)\bar\eta(l)\eta(y'). \tag{3}
\]
所有角色在模 a 非单位补零，尤其不能误当仅检测模 d 的单位。只有一份 \(\phi(a)^{-1}\)。四钟和 \(\widehat W\) 整体在 (3) 外，\(\gamma_A\lesssim A^{o(1)}\)。实窗并不需要按 \(u,m\) 取 sup 后改变 \(\ell\) 的原幅：在每固定真实 \(l,u,m\) 上，它一直是 \(y'\) 中中心 \(lm/u\)、尺度 Z 的同一光滑平移；正负 \(y'\) 已同时包含。在需要联合模式的写法中，其归一参数为 \((u/N)(y'/(a/N))-(l/L)(m/U)\)；\(|m|/U\) 的 dyad 软尾由原 \(\widehat W\) 的任意 Schwartz 衰减承担。这两种处理均不删除 \(\widehat W\) 或任何原 \(\theta_i\)。

对 \(d=1\) 的整个主角色，不必丢掉其互素门：取绝对后每真实 l 的 \(y'\) 只有 \(O(1+Z)\) 个，故 \(|C_{g,1}|\lesssim LZ/a=L/u\ll1/(gF)\)。对 \(d>1\) 有较强、依全部原行一致的
\[
                    |C_{g,d}(u,m)|\lesssim {Ld\over a}={d\over U}. \tag{4}
\]
证明：把 \(\eta\) 写为由模 d 本原非主 \(\eta_0\) 诱导。保留 \((l,a)=1\)；\(y'\) 上只有 \((\alpha,d)=1,\ \alpha|\mathrm{rad}(a)\) 的额外丢失素要用 Möbius 展，\(y'=\alpha v\)，不省 \(\eta_0(\alpha)\)。当 \(\alpha d\le Z A^{-\tau}\) 时，对每个真 \(l,\eta_0,\alpha\)，在模 d 完成 v：其零 Fourier 系数严格为零，非零系数为一份 Gauss，实权 \((Z/(\alpha d))\widehat\Psi(k Z/(\alpha d))\) 乘真实中心平移的模一相。因而可取任意负幂，足以支付 \(\phi(d)\) 个角色、O(L) 个 l 以及所有 \(\alpha\)。余 \(\alpha\) 满足 \(Z/\alpha<d A^\tau\)。此时必须先按**整个固定导子**使用本原正交。若 \(v,l\) 不满足原单位门，先令该项为零；在单位上精确展开
\(\sum_{e|d}\mu(d/e)\phi(e)\,1_{\{u\alpha v\equiv l m\pmod e\}}\)。
每个 e 有 \((u\alpha,e)=1\)；在平移后的真长度 \(O(Z/\alpha)\) 中只可能 \(O(1+Z/(\alpha e))\) 个 v。取绝对估时才放下已明示的单位门，乘 \(\phi(e)\) 后 \(\ll d A^\tau\)。合实际 l、分别除数多的 e 与 \(\alpha\)、再除 \(\phi(a)\) 给 (4)。这里不将一截人为选的本原角色用整导子正交。

所以所有真实非主导子 \(d\le U A^{-.008}\)，不论其上补孔使 \(Z/\alpha\) 多短，在 (2) 的**整原四钟有号幅**都已付：用 (1) 提其实际纯外行系数，合 g、d 仅除数级，负幂最坏为 \(-.001266+o(1)\)。主角色更小；这不是给任何一批可随内部素选的角色估幅。允许任意 \(\Phi(g,d,c,m)\) 乘在各整个已付块外且 \(|\Phi|\le1\)，但不拆同一块内正交。高真导子需要另证。

#### 3. 真正满导子的两次 Poisson；次级低 e 与 j=0

当 \(d=a\)，令 \(\widehat f(\xi)=\int f(x)e(-\xi x)\,dx\)。原耦合实帽在频率 \((h/a,k/a)\) 的精确二维 Fourier 系数为
\[
 (aL/u)\widehat\Psi(k/u)\widehat w(L(uh+mk)/(au)).
\]
这是先换 \(y'=(az+lm)/u\) 再对 l 积分，不固定相位 θ、j 以外的假中心。两份真 Gauss 为 \(\eta(h)\tau(\bar\eta)\) 和 \(\bar\eta(k)\tau(\eta)\)，其积含 \(\eta(-1)a\)，而 (3) 自带 \(\eta(u)\bar\eta(m)\)。于是满导子恰为
\[
 C_{g,a}={L\over u}
 \sum_{(hk,a)=1}\widehat\Psi(k/u)\widehat w\!\big(L(uh+mk)/(au)\big)
       \sum_{e|a}{\mu(a/e)\phi(e)\over\phi(a)}
             1_{\{e\mid uh+mk\}} .                                  \tag{5}
\]
两个整数 h,k 均合全，有号，不把 \(\eta(-1)\) 误删。若本原族为空，公式自动精确抵消。

在 (5) **这个**本原块内，所有次级 \(e\le U A^{-.008}\) 也可带四钟整幅原权合付。固定真 \(k,(k,a)=1\)，原 h 在 \(h\equiv-mk/u(e)\) 已对 e 单位；以 \(\alpha|\mathrm{rad}(a),(\alpha,e)=1\) 的 Möbius 重开其余 \((h,a)=1\)，所得是一条模 \(e\alpha\) 的真实进程。其 \(\widehat w((h+mk/u)/U)\) 全和当 \(e\alpha\) 小于固定常数乘 U 时**严格零**，因为 Poisson 对偶是 \(w(\pm nU/(e\alpha))\) 且 w 紧支在正 dyad、离零。否则 \(e\alpha\gg U\)，在此进程的绝对 Schwartz 和 \(\ll1\)；不论中心 \(-mk/u\)。再合 \(k\) 的 \(|\widehat\Psi(k/u)|=O(u)\) 总量、\(\phi(e)/\phi(a)\) 以及 \(L/u\)，得每 e 的 (2) 真外行系数 \(\lesssim e/U\)，从而上述小 e 的原有号幅仍归一 \(\le A^{-.001266+o(1)}\)。余下 \(U A^{-.008}<e<a\) 不由此推出。

在 \(e=a\) 部分记 \(uh+mk=aj\)。此时 \(k\equiv aj/m(u)\)，h 唯一；\((h,a)=1\iff(k,a)=1\)。这一部分恰为
\[
 {L\over u}\sum_{j\in\mathbb Z}\widehat w(Lj/u)
 \sum_{\substack{k\equiv aj/m\ (u)\\(k,a)=1}}\widehat\Psi(k/u).    \tag{6}
\]
真实 j 尺度为 \(u/L\asymp gF\)，每个原 u 类短 k 加 Schwartz 尾的绝对和 \(O(1)\)。特别 j=0 原项是 \(k=q u,h=-qm,(q,a)=1\)；其全部实际系数 \(\ll L/u\ll1/(gF)\)。乘 (1) 后归一 \(\lesssim H^2/(S gF)\le A^{-.040808+o(1)}\)，不把这个归一误用到所有 j。其他预选最多 \(O((u/L)A^{-.008})\) 个 j 也可按完整真实外行付；不随内素任取。典型 \(j\ne0\) 仍开。其困难不是某个 Gauss 的绝对值：例如 A 为大素、g=1 时，在非零 \(j\) 软主窗 \(0<|j|\ll F A^\tau<u\) 上，k 的 a 单位孔在软主窗自动满足；且完整模 u 的和准确地给
\(\sum_{k\equiv aj/m(u)}\widehat\Psi(k/u)=e_u(-aj/m)\)，因为 \(\Psi(n)\) 只在整数 1 非零。故这一真稠密层重现了一张真实的短倒数相位，而不是 j、k 独立的两份取消。一般高导子/高 e、特别 \(d=e=a\) 的整个非零 j 连同四个原短帽的有号估计仍没有完成。


## 第一盒：真跨素有限中心与高比余项

### 跨真正小素 ξ 的有号射影方差：在原未切正父处理共同源及所有大约分亏量

这里是第一盒真实共同点 \(z_{\rm phys}=A\in U_w,\ \zeta=1\)，\(w=\xi u,\ c=pw\)；\(\xi\sim\Xi,\ u,s,t\sim R,\ p\sim P\) 为 (755′) 的真素数，三档分开，另保 \(s,t,u\) 互异。**本稿先在未切正父取统一上界，不在 (791′) 的已有号图上放大门。** 后者去掉低分母比的结论不能免费贴到本稿中心核。大筛采用 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 的素数情形，亦即 [#570 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/570-a-squarefree-projective-large-sieve.md)；与工作区其余采用该输入的结果同为条件结论。

#### 1. 真分离须在正父，不将两低掩膜或逐 s 的符号硬挪走

从 (750′) 的完整孔调 Fourier 正父先不截 \(h_\xi,h_u\)（如从 (754′) 的双低正幅倒回，两高均以同一根范独付）。重做 (755′),(756′)，去两个 \(1/\rho\) 填项和真 \(\lambda=0\)；这些根界不要求低门。共同实帽 \(K,t/R,c/C,g/G_{\rm old},j/D,a/B\) 在整个正幅先以可积实 Fourier 模式作 Minkowski；\(\widehat W(a/B)\) 在固定几何档以共同 \(B_\star\asymp B=ct/K\) 分离其真实 \(c/C,t/R\) 比，Schwartz 尾按任意小软损。真 \(g<\min(p,\xi,u)\)，(593′),(594′) 的 \(\gamma_g\) 同一实际源；定 \(u\) 后
\[
 b_u^\alpha(j)= W_\alpha(j/D)\sum_{g\sim G_{\rm old}}
  \gamma_g W'_\alpha(g/G_{\rm old}) e_g(j\bar u)/g,\quad
 \|b_u^\alpha\|_\infty\lesssim1,\quad\sum_j|b_u^\alpha(j)|^2\lesssim R .
\]
因此对每个分离模式，j、a、e 帽均真不随 \(\xi\) 改变。\(G_{\rm old}=D/R\) 只在此式中，与下文 \(G\) 无关。对留在原每个 \((c,s,t)\) 平方**外**的原任意有界系数、有限模态系数、非乘积外筛及正归一比例，在这个**非负完整平方**用其统一包络；保真外素范围与互异，按原整档 \(P,\Xi,R\) 预算，不按稀选重归一。可取相同一端模式并开平方；若保两有序模式则以下各二范用各自原 \(b_u\)。得一个新的充分正父。它仍在每端保实际 \(\lambda_* = a/j(p)\ne0,\ as=-ce(t)\) 和原位相 \(e_w(-Aj/(psa))\)。此放宽绝非假定任一有号源中的 \(\omega_{p,w,t}(s)\) 独立 p、ξ。

先扩 \(j\) 的 \(\xi\) 孔，仍保 \((j,pu)=1\) 和 \((a,ct)=1\)。新增处用即使 \(\xi\mid j\) 也有定义的同一 \(e_w(-Aj/(psa))\)。其本身正范可用 (755′) 真 \(p,t\) 两类：固定 \(s,\lambda_*,j,e\) 后 \(|a|\lesssim B<pt\) 只有常数点，\(|b_j|\lesssim1,\ \#\{\xi\mid j\}\lesssim D/\xi\)（真非零窗 \(D\gg\xi\)）。按 (756′) 的同一归一，该新增幅的相对**平方**至多
\[
 \frac{H^2R}{C}\frac{K^2}{wR^3}\,(D/\xi)^2 L^2
      \asymp \frac{H^2R}{C}\frac Rw(D/\xi)^2
      \le A^{-.018300+o(1)} .                                     \tag{792′}
\]
仅在这整个正父用根三角。开扩大后的正平方，再用 (758′),(759′) 的原逐绝对整数线去 \(\Delta_j\Delta_e=0\) 或 \((\delta,pt)>1\)，并以 (760′) 去 \(u\mid b_1\)；它们只需 j 在 p、u 单位，未用 \(\xi\nmid j\)。此处**不去** \(\xi\mid b_1\)；在后面的 ξ 测试，0 是实际点，不能用旧 ξ 对偶正对角任切。以下所有源上 \(\Delta_j=p b_1\ne0,\ \Delta_e=t b_2\ne0,\ (\delta,pt)=1,\ u\nmid b_1\)。

#### 2. 还原真正独立于 ξ 的带权整数源

用 (776′) 的 \(z=n/Z=b_1/(aa')\) 既约，\(Z>0\)，\(\gamma=a/(pe)=a'/(pe')\bmod t\)。令 \(\gamma\in U_t\)，按真 s 所在长度 \(<t\) 的常数个区间选择 \(s=s_{\xi,\ell}(\gamma)\equiv-\xi u/\gamma(t)\)，要求它仍是真素且与 \(u,t\) 不同；不存在则所测试的整列为 0。不要把这个依 ξ 的真素塞到源端。对每真 u,t 与固定模式，源整数为 \(E=(p,j,a,e,j',a',e')\)，保所有上节 p,u,t 门、两真整除、非零及 \(\delta\) 门。源系数 \(v_E\) 取实际两 b 与两真 a,e 实帽，不再依 ξ；原 s 只在测试。临时对 a,a′ 去 \(\xi\)-孔，但先定义测试在 \([Z:n]_\xi=\infty\) 取零、其余取实际有限斜率 \(\rho=n/Z(\xi)\)。若 \(\xi\nmid aa'\) 这与原无异；若 \(\xi\mid Z\) 则新增的测试严格为零。其它新增的**有号边**按下面两个独立的绝对界支付，亦适用于任意分母档或其并集。

* 若 \(\xi\mid a,a'\)，令 \(a=\xi a_0,a'=\xi a'_0\)。对每个真 \(j,j',e,e'\)，在长度 \(B/\xi\) 的两轴上，非零 \(e'a_0-ea'_0\) 是 \(t(e,e')\) 的非零倍数，令 \(T_e=\max(|e|,|e'|)/(e,e')\)。真整线数 \(\ll BT_e/(\xi t)\)，没有加一。每线上 p 同位给单一参数类，因 \(\delta\) 模 p 是单位，故每线 \(\ll1+B/(\xi p T_e)\) 点。由 (758′)、\(\sum|b_j b'_{j'}|\lesssim DR\) 得相对 \(\ll(H^2R/C)DL[B/(\xi^2pt)+L/(\xi t)]\le A^{-.1100+o(1)}\)。
* 若偏一侧 \(\xi\mid a,\ \xi\nmid a'\)，但 \(\xi\nmid Z\)，则 \(j/a\) 在 ξ 局部可积，即 \(\xi^{v_\xi(a)}\mid j\)，因 \(j'/a'\) 已可积且 p 是单位。故 \(\sum_{\xi\mid j}|b_j|\lesssim D/\xi\)，而每定两 j、两 e 后 a 有 \(O(B/\xi)\) 个、\(a'\) 由 p,t 两类至多常数个。反向一样。相对 \(\ll (H^2R/C)LD\sqrt{DR}/(R\xi^2)\le A^{-.0643+o(1)}\)。

两处都由每个 \(a,e\) 读回真 \(s(\bmod t)\) 后仅常数个候选，未把实际 p,t,u 筛丢进待抵消的相位。现写 \(\sigma=[z]_u\in U_u\)，令 \(f_{I,z,\gamma}\) 为所有 \(E\) 在真实倍段 \(I=(X_1,X_2,G)\)、给定 \(z,\gamma\) 的有号和，包括真实 p 的整档，**无任何 ξ 门或 \(\xi\)-相关外权**。余所有源的实际 ξ 测试是
\[
 K_{\xi,\ell,\gamma,\sigma}(\rho)=
 \mathbf1_{s\ {\rm true}}\,
 e_u\!\left(\frac{A\sigma}{\xi s}\right)
 \begin{cases} e_\xi(A\rho/(us)),&\rho\in\mathbb F_\xi,\\0,&\rho=\infty.\end{cases} \tag{793′}
\]
\(A/(us)\) 是 ξ 单位，故 \(\sum_{\rho\in\mathbb P^1(\mathbb F_\xi)}K(\rho)=0\) **恰等**，没有删去 \(\rho=0\) 的 1。真 \(s\ne \xi\) 来自两档分开。两 CRT 因子相乘恰是原 \(e_w(Az/s)\)，没有在几何处把 ξ 当成所有整数模。

#### 3. 真实射影协方差与文字大筛的确切归一

对每个 \(\gamma,\sigma,I\)，\(F_\xi(\rho)=\sum_{[z]_u=\sigma,\,[Z:n]_\xi=\rho} f_{I,z,\gamma}\)；在 \(\xi\) 无穷标签上也保所有对应的真有理源。由 (793′) 可以从 \(F_\xi\) 减去其**全射影**均值 \((\xi+1)^{-1}\sum_{[z]_u=\sigma}f\)。其平方展开每对真的核是
\[
    \mathbf1_{\xi\mid n\widetilde Z-\widetilde n Z}
                                      -\frac1{\xi+1}.               \tag{794′}
\]
每个有理方向是整数本原，故即使分母在某处非单位也无 \([0:0]\)。系数没有把同一 ξ 读成两次除数；\(\sigma,\gamma\) 在当前协方差的两端是同一个真类。

记 \(X=\max(X_1,X_2),Y=\min(X_1,X_2)\)，\(Z_I\asymp XY/G,\ N_I\asymp DX/(PG)\) 为正分母与有号分子的统一上框。固定 \(\sigma\)，真实 \((Z,n)\) 属于指数 u 的格 \(n\equiv\sigma Z(u)\)。取其正向整数基 \(M=\left(\begin{smallmatrix}1&0\\\sigma_0&u\end{smallmatrix}\right)\)。每个 \((Z,n)=M v\) 的真实整本原性蕴含 \(v\) 仍整本原，且 \(Z>0\) 排除正负重复。\(M\) 在各 ξ 上可逆，置换整射影类（含无穷），保各 Q 的均值和平方。对 \(|Z|\lesssim Z_I,|n|\lesssim N_I\) 所得 v 椭圆取实形变 \(\operatorname{diag}(\sqrt{N_I/Z_I},\sqrt{Z_I/N_I})M/\sqrt u\in {\rm SL}_2(\mathbb R)\)，半径 \(T_I\asymp\sqrt{N_I Z_I/u}\)；非空时两个原边长均至少常数的软倍。以 [#520 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/520-a-fourier-sign-with-positive-ray-sums.md) 的正径向权支配原椭圆（半径取足常倍），对该子集延零。#571 的**对偶**从 \(E_\xi=J_\xi^{-1}\sum|h|^2,\ J_\xi=\xi+1\) 得左侧带一份 \(J_\xi\)；除原 ξ 档的 \(\Xi\) 后，因 \(J_\xi\asymp\Xi\)，
\[
 \frac1{\Xi}\sum_{\xi\ {\rm true}}
  \sum_{\gamma,\sigma,\rho}|F_\xi(\rho)-\bar F_\xi|^2
 \ \lesssim\ \left(1+\frac{N_I Z_I}{u\Xi^2}\right)
                 \sum_{\gamma,z}|f_{I,z,\gamma}|^2 .               \tag{795′}
\]
这只是合 ξ 的界，不是说固定 ξ 产生随机余项。确切地，测试一个中心输出阵，把其关于 \(F\) 的内积改写为整数 v 的内积，再用 #571 (2) 对射影置换拉回后的中心阵，标准对偶即得；无虚 \(\sqrt u\) 的边长成本或额外 \(\Xi\)。

#### 4. 接回原权；高亏量的整个源行，不按分母比挑局部点

有限模式及 dyad 先作三角。对 (793′) 的全 \((\rho,\sigma,\gamma)\) Cauchy，实际测试二范平方 \(\lesssim wR\)，与 (778′) 相同；接着在原 \(\Xi\) 平均 Cauchy 后用 (795′)。对同 \(u\) 的真 \(t\) 合一次。(784′) 的整类容量和 (785′),(786′) 的 gcd 能量对现**扩后的 ξ 独立源**仍逐式成立：p、t 分别只由真实非零 \(\Delta_j,\Delta_e\) 除数确定，\(p\nmid aa'\) 给同一 \(G=(|aa'|,\Delta_j)\)，\(\gamma\) 决真 e(t)，而分离列 \(b_u\) 甚至不需对 p 另取 sup。它们不需要 a、j 的 ξ 单位，也没要求分子 \(n\) 为 ξ 单位。对固定 u 用原 t 档 \(1/R\)，不在每个单模或稀选上误领此预算。若
\[
 h_* =PL/t,\quad
 M_I=\frac{XY}{B^2}\min\!\left(D^2,h_* G(1+DG/X)\right)
                   (1/G+1/X),
\]
则这个**线性物理源档的整个有号贡献**回原尺度
\[
 \ \lesssim \frac{H^2R}{C}\frac{\sqrt W}P
        \sqrt{M_I\left(1+\frac{D X^2Y}{PG^2u\Xi^2}\right)}.       \tag{796′}
\]
原 \(P^{-1}\) 是源内合所有 p 的一次份额；\(\sqrt W/P\) 的其余简化来自原 \(B,L,R\)，不是另作相同 w 的一份除数节省。也可保 (794′) 原有号形式而不用其全算子上界。

整档 \(M_I\lesssim A^{.197270+o(1)}\) 如 (787′)。在非空档 \(G\le|\Delta_j|/p\lesssim DX/P\ll X\)（因 \(G\mid \Delta_j/p\)），故 \(M_I\lesssim D^2/G\)。以 \(B\le A^{.438245},D\le A^{.247820},P\ge A^{.259950},u\ge A^{.199815},\Xi\ge A^{.149950}\)，整个附加项
\[
 M_I \frac{D X^2Y}{PG^2u\Xi^2}
 \ \lesssim \frac{D^3B^3}{P u\Xi^2 G^3}
 \ \le A^{1.298530+o(1)}/G^3.
\]
于是
\[
 G\ge A^{.335}\quad\Longrightarrow\quad
 (796′)\le A^{-.149230+\tfrac12\max(.197270,.293530)+o(1)}
             = A^{-.002465+o(1)}.                                  \tag{797′}
\]
软余留 .002。此处不限制 \(Z,\widetilde Z\) 的有理高度、不假 \(\xi\mid F\) 的真正非零差可值平均。对该物理行先作 (792′) 的全正替代，随后诸逐绝对误差只在相应真边上支付；(797′) 是对改用未截强父后这些**大亏量的完整原有号行**，不是任一旧有号低响应图。余小亏量尤其典型 \(G=1,X,Y\asymp B\) 的 (794′) 真中心相关未付；此时 (796′) 一般仍有正缺口。

### 同一跨 ξ 真方差的有限点投影：整分母比 T≤A^.282 的共同分母协方差

只在 (792′)–(797′) 的**同一个真实强正父**。先在线性物理和按 \(I=(X_1,X_2,G)\) 分倍段并用三角，若愿意可先去 (797′) 大 \(G\) 整行；下文亦适用于尚未去大 \(G\) 的原完整分档。不是给旧 (778′) 原正碰撞的任意带号子图新界。真实 \(u,t\) 固定、\(\sigma=[z]_u\in U_u,\ \gamma=[a/(pe)]_t\) 固定，\(f_{I,z,\gamma}\) 正如 (793′)：含真 p、共同 g 源、真双帽、\(p\mid\Delta_j\ne0,\ t\mid\Delta_e\ne0\)，不含 ξ 门；\(z=n/Z\) 既约且 \(u\nmid Z\)，试函数在 ξ 无穷点实际为零。\(s_{\xi,\ell}(\gamma)\) 仍为原真素候选。

#### 1. 不把人工的无穷点质量借作省量

在 \(\mathbb P^1(\mathbb F_\xi)\) 的计数二范，改取正交投影
\[
 (Q_\xi F)(\infty)=0,\qquad
 (Q_\xi F)(v)=F(v)-\xi^{-1}\sum_{b\in\mathbb F_\xi}F(b)
                   \quad(v\in\mathbb F_\xi).                         \tag{798′}
\]
其像是真正整射影零均值空间的子空间，故 \(0\le Q_\xi\le\Pi_\xi\)；(793′) 的物理测试正位于该像内，因为其在有限 0 也取真实值、有限处和为 0。因此可以**从开始**在 (795′) 的 Cauchy 用 \(Q_\xi F\) 而非 \(\Pi_\xi F\)。相应整个有号平方每对 \(z,z'\) 的精确核为
\[
 {\bf1}_{\xi\nmid Z Z'}
 \left({\bf1}_{\xi\mid n Z'-n' Z}-\frac1\xi\right),               \tag{799′}
\]
另保 \(\gamma,\sigma\) 两真类等位、固定原 u,t、ξ 的真素档。若源端在 ξ 无穷点，即使全部质量集中在那里也恰被 (798′) 消去；不能从 (794′) 不加 (798′) 就断言如此。

#### 2. 真比例高度的 Möbius 及每个正分栏的面积

令 \(T(Z,Z')=\max(Z,Z')/(Z,Z')\)，\(T_0\ge1\)。以下是 (799′) 的**整个**共同分母比事件，含其负 \(1/\xi\) 项，不要求模余位实际相等。精确展开为
\[
 {\bf1}_{T(Z,Z')\le T_0}
 =\sum_{\substack{d\mid Z\\d\mid Z'}}
     {\bf1}_{Z\le dT_0}{\bf1}_{Z'\le dT_0}
       \sum_{k\mid Z/d,\, k\mid Z'/d}\mu(k).                       \tag{800′}
\]
内和使 \(d\) 恰为真 gcd；式子未假两端正分母比有常数倍误差。定 \(d,k\)，置 \(h=dk\)。将每一真实端源限到 \(h\mid Z,\ Z\le dT_0\) （对另一端是它自己的 \(Z'\le dT_0\)），形成同一 (798′) 下的正范；有限 Möbius 符号取绝对上包的是这些**完整投影正范**，不是把 (799′) 的逐对相位都换成绝对。若 \(\xi\mid h\)，该正范严格为 0；其余处 \(h\) 在 ξ、u 均为单位（因原 \(u\nmid Z\)），同乘 h 在 ξ 有限点及无穷点各自置换，保持该正投影，也把原实际 u 类 \(\sigma\) 置换成 \(h\sigma\)。

换整方向为 \((Z/h,n)\)，仍本原；对固定 h，映射对这些有理顶点单射，负 n、正 \(Z/h\) 无重。实际第一坐标长至多 \(\min(C Z_I/h,T_0/k)\)，第二坐标仍 \(\ll N_I\)。在新的真 u 类，(795′) 的同一个指数 u 格整基及 #571 对偶成立（不需整变形在 u 可逆，而在 ξ 上确可逆）；取 \(Q_\xi\le\Pi_\xi\) 后，给定 d,k 的该正能量在真实 \(\xi\) 平均中被
\[
  \lesssim \left(1+\frac{N_I T_0}{u\Xi^2 k}\right)
       \sum_{\substack{z,\gamma\ {\rm in}\ I\\ h\mid Z,\,Z\le dT_0}}
                        |f_{I,z,\gamma}|^2                         \tag{801′}
\]
控制。减去 \(\xi\mid h\) 的模表只在**非负**平均右放宽，实际该处左端本来零；这不是对模余背景重复读除数。固定每个真实正分母 Z，允许 \((d,k)\) 必 \(d k\mid Z\)，数目至多 \(\tau(Z)^2=A^{o(1)}\)。故所有 d,k 合 (801′) 仅对该**本端正源能**付软重；没有额外 \(T_0\)、\(\Xi\)、或相应分母个数的税。

原标量先按 I 单独估，因此此处可只开同一档正平方；若在一个共同 Cauchy 内保 \(I,I'\)，先对每个 d,k 用两张限顶点正范的几何平均，再在 d,k 的绝对和用 Cauchy，各端各付自己的 \(\tau(Z)^2\) 及 \((1+N_I T_0/(u\Xi^2))\)，不把一个大档错配另一端。

#### 3. 接回同源归一与剩余高比

真物理外预算、有限测试 \(\|K\|_2^2\lesssim WR\) 与 (796′) 相同。对真实 u,t 各档汇总上节正界，(786′) 后相对平方系数为 \(M_I(1+N_I T_0/(u\Xi^2))\)。同时，\(M_I\le A^{.197270+o(1)}\)，且按 (790′) 的同档互补界（非空 \(G\le X\)）：
\[
   \frac{M_I N_I}{u\Xi^2}
   \lesssim \frac{h_*D(B+D)}{P u\Xi^2}
   \le A^{.088135+.247820+.438245-.259950-.199815-.299900+o(1)}
   =A^{.014535+o(1)}.
\]
这里先用真实 \(M_I\lesssim(XY/B^2)h_*G(1+DG/X)(1/G+1/X)\) 乘 \(DX/(PG)\)，\(G\ge1\)，没有将全域最大的 \(N_I\) 盲乘最坏 \(M_I\)。所以 (799′) 平方中**整** \(T\le T_0\) 图在原充分物理根范支出的上界为
\[
 \frac{H^2R}{C}\frac{\sqrt W}P
 \sqrt{A^{.197270+o(1)}+T_0 A^{.014535+o(1)}}
 \le A^{-.0009625+o(1)}
                  \qquad(T_0=A^{.282}).                              \tag{802′}
\]
用了 \(-.149230+\tfrac12(.282+.014535)=-.0009625\)；可守 .0008。事件上的 signed 源二次项未声称本身非负；\((800′)\)–\((801′)\) 控其绝对值，整平方可用已付小比项加上其余**高比有号项的正部**。这是原同一未截强父内的充分进展，可先处理 (797′) 后只剩 \(G<A^{.335}\) 的物理行，再在其各正方差剩 \(T(Z,Z')>A^{.282}\)。包括典型 \(G=1\) 的真正非对角；高比时仍有 (799′) 的真实中心符号与两个原外类。未对原先 (791′) 的无中心相等筛声称同样高度，更未证明所有小 G 或所有高 T。

### 跨 ξ 有限中心中的真小分母行列式：大分母比也容许，旧有理 y 轴在新背景重新支付

沿 (792′)–(802′) **同一**正父取 (798′) 的有限点中心及 (799′) 的真正带号协方差。仍在展开前按物理边档 I 分，故可只估两端同档；\(|a|\asymp X_1, |a'|\asymp X_2,\ G\) 固定软倍段，产生的每个 \(z=n/Z\) 在 \(Z\asymp Z_I>0,\ |n|\lesssim N_I\)；所有坐标均为实际整数，不假 x 方向平均。令
\[
 d_*=(Z,\widetilde Z),\quad T=\max(Z,\widetilde Z)/d_*,
 \quad \Omega=\frac{n\widetilde Z-\widetilde n Z}{d_*}\in\mathbb Z .
\]
固定一个实值 \(0\le\Phi\le1\) 的紧支光滑函数，\(\Phi(v)=1\ (|v|\le1)\)、\(\Phi(v)=0\ (|v|\ge2)\)。本稿付的是**完整光滑片** \(\Phi(\Omega/U)\)，包括过渡区，故余权 \(1-\Phi(\Omega/U)\) 真支撑于 \(|\Omega|>U\)；不说精确尖截符号会由平滑支付自动成立。

#### 1. 共同分母拆完后才按实际有理斜率分弧

与 (800′) 相同先指定 \(d\mid Z,\widetilde Z\)，再以 \(\sum_{k\mid Z/d,\, k\mid\widetilde Z/d}\mu(k)\) 强制 d 正是 \(d_*\)，但本节暂不要求 \(Z,\widetilde Z\le d T_0\)。对每个 \(d,k\) 令 \(h=dk\)，两端 \(h\mid Z,\widetilde Z\)。若 \(\xi\mid h\)，(799′) 项严格 0；否则用方向 \((Z/h,n)\)，所在 \(u\) 类变 \(h\sigma\)，两端共同改坐标不变 ξ 的有限点中心。取依实际 d、原倍段的弧宽
\[
        \delta_d = C\,U d/Z_I^2,\quad 
        C>0 \text{ 为固定足够大常数}.                               \tag{803′}
\]
将有号 \(z\) 在实线按此宽划为不交相邻弧。因 \(\Phi\) 的支撑及两分母**各自** \(\asymp Z_I\)，只剩同弧及常数个邻弧。对一弧 \(B_b\)，中点 \(z_b\)，变形方向的真实区域为
\[
     Z/h\ll Z_I/h,\qquad |n-h z_b (Z/h)|=
          |n-z_b Z|\ll \delta_d Z_I .
\]
这是一原点中心平行四边形，不是把整数参数平移到失真的非格中心。实剪切 \(L:(x,n)\mapsto(x,n-h z_bx)\) 行列式 1；在真实指数 u 格基后按两边长配平同 (795′)，所得半径平方 \(\ll \delta_d Z_I^2/(hu)\ll U/(k u)\)。即使第二边小于 1 也无端点税：真方向在此椭圆内，(571) 原文允许任意 \({\rm SL}_2(\mathbb R)\) 及任意半径，非空仅要求二维长短都正。另有未剪切的大框，取更精者可写 \(1+\min(N_I Z_I/h,U/k)/(u\Xi^2)\)。

为处理真光滑函数，设 \(z=z_b+\delta_d v,\ \widetilde z=z_{\tilde b}+\delta_d\widetilde v\) 且 \(|v|,|\widetilde v|\le1\)。则其自变量**恰是**
\[
 \frac{(z-\widetilde z)Z\widetilde Z}{dU}
 = C\big(b-\tilde b+v-\widetilde v\big)
                 (Z/Z_I)(\widetilde Z/Z_I).                         \tag{804′}
\]
对这些有界实变量配固定紧支外窗再作四变量 Fourier 分离，各阶导数及模式的一范和都统一（只剩常数个 \(b-\tilde b\)）。每端分离因子模有界，独立 \(\xi\)，可乘回该端真共同源 \(f_{I,z,\gamma}\)；无 p,w 相关复权从有号项搬走。对每个模式和真邻弧对，在原 \((\xi,\sigma,\gamma,\rho)\) 内对两个 \(Q_\xi\) 投影 Cauchy，各自套上段真实小椭圆大筛。再对同/邻弧索引和取 Cauchy，弧图双向有界度，故每个真 z 划入一弧只付常数份。最后所有 d,k 求绝对，仍因 \(dk\mid Z\) 逐本端只付 \(\tau(Z)^2\)，不是弧数、d 数或 T 数；被估的是成对平滑后的完整协方差，并未用 \(|(799′)|\) 去代其符号。固定 \(u,t,I\) 得整张 \(\Phi(\Omega/U)\) 带的绝对值
\[
 \ \lesssim \left(1+\frac{U}{u\Xi^2}\right)
                       \sum_{z,\gamma}|f_{I,z,\gamma}|^2            \tag{805′}
\]
（左为 \(1/\Xi\) 的真实 ξ 平均）。若另求其与 (800′) **整个** \(T\le T_0\) 事件之交，只在同一次真正 gcd 展开分别保两端 \(Z\le dT_0,\widetilde Z\le dT_0\)，与分弧和 (804′) 均相容；仍是同一源能的一份 \(\tau(Z)^2\)，不用把两个独立 Möbius 展开叠出额外算术损失。因此付小 T 后可以付此平滑片在高 T 的剩余，所得核等价于高 T 乘 \(1-\Phi\) 的真有号核。

#### 2. 整有理 y 相同在包含新均值的图上如何重付

上节与 (802′) 本不要求 \(y=a/(pe)\) 实等或不等。若要再去实际 \(y=\widetilde y\)，原 \(\gamma=[y]_t\) 仍两端同一。若 \(z=\widetilde z\) 则 \(T=1,\Omega=0\)，早已在整 (802′) 内，不另领一次。就完整有理双实等本身，(779′),(780′) 的正类上只有 \({\bf1}_{\xi\nmid Z}(1-1/\xi)\) 的非负类乘子，故原同一有理 \(y,z\) 正能界亦成立。真正要付的是 \(y=\widetilde y,\ z\ne\widetilde z\)，及其与别的任一真实高图的交；以下是**逐边绝对**界。

真有理 y 相同先读唯一 p，如 (781′)。四实际 j 帽均逐点 \(\lesssim1\)，不同时索取依 u 的合模平方范。真实 t 仍保在两份 \(\Delta_e\) 线上，定第一份 \(j,j',e,e'\) 后真 \(a,a'\) 有 \(O(B^2/(pt))\) 个，因 \(B/(pL)\gg1\)；另端固定 \(\widetilde e\) 真 \(\widetilde a=py\widetilde e\) 唯一，其余三短标签定后 \(\widetilde a'\) 在 pt 唯一短类。于是原 p,t 与全部整数定后，真非零
\(\mathcal D=n\widetilde Z-\widetilde n Z\) 不依 u 或 ξ（与旧 \(F_w\) 等价，但直接用已约分数最清楚）。
* (799′) 首项的两处同位令 \(u\xi\mid\mathcal D\)，可从此非零整数读回两枚真素至软重。源有限分母门只在逐绝对界中去。
* 背景 \(-1/\xi\) 只保证 \(u\mid\mathcal D\)，故**只读 u**；合真 ξ 时用 \(\sum_{\xi\sim\Xi}1/\xi\ll1\)，原分母为 \(u,\xi\) 两档的总份额 \(\asymp R\Xi=W\)，仍与首项同阶。不能在此再读一次 ξ。

因此如 (782′) 的相同原根归一，两项各 \(\lesssim (H^2R/C)D^2L/(P\sqrt{Rt})\le A^{-.000560+o(1)}\)。任何进一步两边模长有界的 \(T,\Omega\) 或物理 I 条件皆可保持，因为这两项是逐真整数绝对计数。非零 \(\mathcal D\) 是唯一读回处，没有对任意 ξ 许诺逐模节省。

#### 3. 实际量级与明确余核

在原 (796′) 根范合 \(u,t\)，由 \(M_I\le A^{.197270+o(1)}\)，(805′) 收费
\[
   \frac{H^2R}{C}\frac{\sqrt W}P
            \sqrt{M_I(1+U/(u\Xi^2))}
 \le A^{-.149230+\frac12(.197270+.598-.199815-.299900)+o(1)}
       =A^{-.0014525+o(1)}\quad(U=A^{.598}).                       \tag{806′}
\]
可保 .0013。可单独选更贴实际的每 I 阈值，但不需此优化。此为经过原带号测试 Cauchy 后的**协方差充分上界**；不是按绝对数所有小行列式，更不是旧有号子图的免费改善。在 (797′) 后先保 \(G<A^{.335}\) 的实际物理源，再 (802′)、(805′) 的有证实交以及上述 y 实轴支出后，只余 \(T>A^{.282}, |\Omega|>A^{.598}, y\ne\widetilde y\) 的同一新图；\(u\mid n\widetilde Z-\widetilde nZ\)，\(t\mid \widetilde p a\widetilde e-p\widetilde a e\ne0\)，及 (799′) 的实际 ξ 正命中**减**有限背景都保留。对整个符号余件仅需其正部，未宣称其本身非负或已经过线。
