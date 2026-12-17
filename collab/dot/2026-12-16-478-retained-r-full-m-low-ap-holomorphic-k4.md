# #478 a=1 的权至少四全纯谱：低本原 AP 导子的完整长对偶带

承 [主 AP 长带](2026-12-16-478-retained-r-long-m-full-ap-principal.md)和[低 AP 导子](2026-12-16-478-retained-r-long-m-low-ap-conductor.md) 的同一原真 #478 高左低 D 框及保留右列正比较。这里限 \(a=1\)（故本原源恰 \(L=rr'st\)）、**全纯偶权 \(k_{\rm wt}\ge4\)**，真实 AP 本原导子 \(1\le d\le A^{.002200}\)；\(d=1\) 主投影也包含。仍取非零 \(h_{\mathrm{tw}}\)、四真右单位 k/m、双本原 β。付这个真实谱投影的**整个**实际长 m，直到（含）原光滑 Voronoi 上端 \(T\asymp S^4/(Hz)\)，\(z=M/(HS^2)\)，不另用 .100、.116 或 .130 窗。快速尾照原变换，不是从更宽未证函数移植。权二、Maaß、\(a>1\) 和高导子全部不由本注处理。

## 1. 原真实 AP 的 Möbius 和，而非任意 b 系数

使用 [237c75c7 式 (1)] 的准确诱导 Gauss 合并。固定 \(g\sim G\)、真本原 \(\chi\bmod d\)，在 \(b\asymp D\ll G/d\) 的实际列
\[
 A_{\chi,b}=\tau_d(\bar\chi)b
  \sum_{e:bde\asymp G,(e,d)=1}
     \frac{\mu(e)\bar\chi(e) W(bde)}{bde\,\varphi(bde)} .
\]
除 \(d=1\) 取 \(\tau=1\)，无变更。此处 W 是从原权合法分离后的**共同光滑** e/G 比例帽，允许已分离的小频率；不能套用到未知任意序列 \(W(e)\)。用已在 [Codex #208 式 (1)](../codex/208-dispersion-with-the-two-actual-mobius-divisors.md) 使用的 Dirichlet GRH 前提：模 d 的 \(\mu(j)\chi(j)j^{it}\) 任意子区间 \(\ll_*\sqrt{\text{长度尺度}}\)，也允许有限 Euler 因除去。具体地
\[
 \frac{bde}{\varphi(bde)}=\frac{bd}{\varphi(bd)}
      \sum_{\substack{u|e\\(u,bd)=1}}\frac{\mu(u)^2}{\varphi(u)} .
\]
固定 u 后 \(e=u m,\ (u,m)=1\) 才非零，允许同一 GRH 移线（新有限 Euler 因子的代价仅允许小幂）；\(\sqrt{(G/(bd))/u}\) 和 \(\sum_u 1/(\sqrt u\varphi(u))\ll1\) 可和。光滑分部求和支付 \(e^{-2}W(bde)\)，得到
\[
 |A_{\chi,b}|\ll_*\frac{\sqrt b}{G^{3/2}},\qquad
 \|A_{\chi,\bullet}\|_{b\sim D}\ll_*\frac{D}{G^{3/2}}.
 \tag{1}
\]
这是相对标准 \(\sqrt D/(G\sqrt d)\) 的真实因子 \(\sqrt{Dd/G}\)；包括 \(e\) 很短的非空端，空块略。全体 AP 非单位 k 仍按同一 \(b|k\) 精确分解。

## 2. Deligne 改变共同两列的摆法

原 signed 积含 \(\lambda(A b j)\) 与 β，先按原 fixed A 的 Hecke 反演及 \(b\) 和 j 共同除数 v 逐项，以 \(j\) 为真正共用 \(\chi(j)F(j/X)\) 列、\(X\le K/D\)。给定的 fixed A 除数用 \((A,L)=1\)，k 的移动真右门和 β 的移动 m 门同 [89153199 §3] 在实际真 L-new 源先标记计价；\((b,L)=1\) 因 b 短，\((d,L)=1\) 同理。b 列只受实际固定压缩/子列，任何原 j 属某固定层外索引的条件均由 Hecke 分解转成光滑缩放；\(\chi\) 同步给固定单位或零。原 \(\overline{\chi(P_o)}\) 在每真层的单位标量仍仅按模提出。

在**真实全纯新形式**上 \(|\lambda(A_0)|\ll_*\!1\)（Deligne），把 \(\lambda(A_0)\) 和整个 b 短列放进**同一** Cauchy 第一边。大筛 H 对短 b \((D\ll L)\) 给 \(\ll_* U_0\|A\|^2\) 的定点乘积平方合计，\(U_0\asymp S^2\) 为真 \(p'=r't\) 位置数，\(p=rs\) 固定。第二 Cauchy 边才按正性扩大层的 \(p'\)，且真正的两列是 **j 与 β**，不是 j 与 \(b\beta\)。因此 #345 乘法版的规则长度 \(Y_2\le Y\)（而非 \(DY\)），\(\mathcal Q=pU_0,\ L_0\lesssim(K/D)Y/\mathcal Q\)。原 j、b 的共同除数 v 与 j、β 的共同除数都在固定后再扩大正层子集；恢复平方根长度时调和/除数计数相和，例如 \(\sum_v v^{-1/2}\|A_{v\bullet}\|\ll_*\|A\|\)。本变法不能用一般 Maaß 逐点 \(A^\theta\) 代替 Deligne。

对真正 d>1 switched pole 仍用 [1889d962 §2] 实际 β。这里允许 \(Y/(pR)\) 不小：无绕回同时要求 \(w d^2 p/Y\ll A^{-\epsilon}\) 和 \(w d^2/R\ll A^{-\epsilon}\)，分别使两整数边都小于 p；原 no-wrap 等式令 n′ 的 Dirichlet 卷积零。其余情况由同一活跃余类数给 \(p d+Y/(w d)\ll_*p d(1+Y/(pR))\)。低模、h=0 项仍绝对 \(\ll_*p d\)，不存在随 j 的新任意帽。于是相对联合极点平方根成本至多
\[
 \left(1+\frac{X}{U_0 d}(1+Y/(pR))\right)^{1/2}
    \ll_*\left(1+\frac{G}{D d}(1+z^{-1})\right)^{1/2}.
\]
这次 X 真缩为 K/D；(1) 的 \(\sqrt{Dd/G}\) 乘回恰消其大项，只留 \(\ll_*1+z^{-1/2}\)。d=1 在两层扣平凡低来源，没有真正新增极点。各极点按 [1889d962] 的真实源 \(d^2\)、谐权 \(d^{-2}\)、\(d^2|l\) 密度；不删任意别的连续谱。

## 3. 原全纯权的额外真实小端与完整长带

真实前几何 Bessel 尺度 \(\mathsf Z\) 满足
\[
        \mathsf Z^2\asymp A K M/(N^2S^6)
                    \asymp z K/(F S^2),
\]
恒等 \(AFH\asymp N^2S^2\) 来自该真框定义。因本注明确 \(k_{\rm wt}\ge4\)，原 holomorphic 变换的 \(J_{k_{\rm wt}-1}\) 在此尺度有 \(\ll_*\mathsf Z^3\)；用原谱权截断及 #001 同一变换归一，光滑分离有限阶导数也只费允许小幂。这里不再用给 Maaß 的坏端 \(\mathsf Z^{-2\theta}\)。故原 β 前因子 \(H\sqrt z (Y/T)^{1/2-\theta}\) 与其相乘至少保留 \(z^2 (G/F)^{3/2}\)（小 K 因正幂可上提到 \(K\ll G S^2\)），保留 \(Y/T\lesssim_*1\) 到真实上端。此真小端付掉下述至多 \(z^{-1}\) 的任何费用，无需另限原 raw n 最顶或取新的 Y 绝对截止。

层交换采用 [c2ab7e6a] 的完整 \(2jJ_j\) 测试，**这里 \(j\ge3\)**。选新几何边界 \(Z_*=A^{-.049000}\) （这不是 \(\mathsf Z\)）。小于 \(Z_*\) 时原层正谱普通大筛，核有真实 \(Z^{3-2\theta}\) 衰减，相对平方成本 \(Z_*^{3-2\theta}(1+L_0)\)；原低平凡来源部分不在单块误称为零。其余几何块依原两层主积分匹配，规则平方项 \((L_0/U_0+d^2Y^2/(\mathcal Q U_0))Z_*^{-2\theta}\)，真正 d>1 pole 仍乘可和的原核不吃 \(Z_*^{-\theta}\)。\(Z\ge1\) 与两端无限尾均照前置完整测试费用。原 \(|\lambda(A_0)|\) 只在真实全纯谱第一边用；交换后的测试可包括全部三种谱及旧空间，不能也用 Deligne 假设 Maaß/连续权。

写 \(g_{\rm sc}=\log_A G,\ \delta=\log_A D,\ \gamma=\log_A d,\ r_0=2\sigma-h,\ \theta=7/64,\ \Lambda=.049\)。有 \(\delta+\gamma\le g_{\rm sc}+o(1)\)。各 d dyad 有 \(O(D_\chi^2)\) 个原 primitive \((d,\chi)\)（\(D_\chi=A^\gamma\)），因此相对真实归一的 α 因子给 \(G^{-1/2} A^{3\gamma/2}\sqrt{Dd/G}\)。取真尺度 \(Y\le T\asymp S^2A^{r_0}/z\)。小 Z 中可能增长的 \(L_0\) 因子在开方后与 \(\sqrt{Dd/G}\) 正好合并，最坏
\[
   \sqrt{Dd/G}
   \big(1+(G/D)A^{r_0}z^{-1}Z_*^{3-2\theta}\big)^{1/2}
   \ll_*\big(1+A^{\gamma+r_0-(3-2\theta)\Lambda}\big)^{1/2}(1+z^{-1/2}) .
\]
换层规则大项 \(dY/\sqrt{\mathcal Q U_0}\) 只付 \(A^{\gamma+r_0-\sigma+\theta\Lambda}(1+z^{-1})\)，无 D。移动真右标记另付 \(A^{-\sigma/2}(1+G z^{-1})^{1/2}\)，同原真实期货因子 \(z^2(G/F)^{3/2}\) 吸收（不把整个 spectral 冒补当原掩码已经去掉）。原外因子、四槽的位置计数和目标 \(N^2S^4\) 完全不变。

故相对最大规则指数
\[
 h+2\sigma-\nu-\tfrac12g_{\rm sc}
  +\tfrac32(g_{\rm sc}-f)+\tfrac32\gamma
  +\max\{0,(\gamma+r_0-(3-2\theta)\Lambda)/2,\ 
                         \gamma+r_0-\sigma+\theta\Lambda\}.
\]
极点型不需最后的 max，移动右标记按 \(-\sigma/2+g_{\rm sc}/2\) 代之。原 64 个真角点、\(g_{\rm sc}=0,f\) 与 \(\gamma=0,.0022\) 的严格上界分别为 \(-49928,-504160,-4326688\)，公分母 \(64\cdot10^6\)；换层 \(L_0/U_0\) Exponent 仍强负。以上只付款本注 a=1、权至少四原真右新、低 AP 导子的实际**整个**原长 m 投影。不对权二或高导子的通常双本原有号项作推断。


[Exact Euler expansions, polar no-wrap and all endpoint checks](check_478_retained_r_full_m_low_ap_holomorphic_k4.py).
