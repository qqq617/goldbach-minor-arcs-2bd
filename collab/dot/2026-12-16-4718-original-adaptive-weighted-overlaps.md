# 47.18 原行：以真实左采样加权，付全部素数重合

接[原行条件 Gram](2026-12-16-4718-original-conditional-overlaps.md)及[长重合中心归约](2026-12-16-4718-original-centered-long-overlap.md)。本稿换成**真实采样决定权重的未中心 Gram**，但原待估线性和仍取精确单位中心。依赖[真实行共享小素数付款](2026-12-16-4718-shared-small-grh-incidence.md)式 (4) 的 Dirichlet GRH 和 [#573 式 (1)](../codex/573-even-moments-for-integer-denominators.md)，不添加新的数论假设。所得剩余项是同一权下两份四元组的八个内长素数、八个内短素数分别全部互异的**带符号** Gram；不把它移植到未加权远行列式、独立商、或自由整数左槽。尚未估计这一有符号余项。

## 1. 样本与同一短共享表

只取既有原第一次 Poisson 后的一份共同帽/分离模式，完全沿[真实行共享小素数付款 §1](2026-12-16-4718-shared-small-grh-incidence.md) 的共同物理分解。其内表 \(Z_{vp}\) 用真 \(v,p\)、原本原 a 及 \((vp,ur)=1\)，单位 CRT 坐标 \(x\bmod u,y\bmod r\)，其中 r 是原真 \(V'P'\)。令
\[
 T=\sum_{v,p}Z_{vp},\quad P=\sum_p\Big|\sum_v Z_{vp}\Big|^2,
 \quad P_V=\sum_v\Big|\sum_p Z_{vp}\Big|^2,\quad P_1=\sum_{v,p}|Z_{vp}|^2 .
\]
在 \(z=(r,y)\) 上记 \(\int_z B=\sum_r(S/r)\sum_{y\in U_r}B\)，仍用相同的 r 标签、单位筛和左 l 帽，不将 r 或 y 换成完整加性坐标。体积 \(\int_z1\ll S^2\)。设 \(J(u,x)=\int_z|T|^4\)，\(K(u,x)=\int_zP^2\)。沿[真除数 §2](2026-12-16-4718-row-proper-divisors.md)及[原行条件 Gram §2](2026-12-16-4718-original-conditional-overlaps.md)，对同一表及合法长/短颜色子表，均有
\[
 \sum_s|Z_s|\ll S,\quad P_V+P_1\ll SH,\qquad
 \sum_{u,x}^{*} K\ll N^2S^4H^2 .
\]
逐点 \(P_1\) 可由 \(|Z_s|\ll H\)、\(\sum_s|Z_s|\ll S\) 得到。全局 K 用固定 p 的 #573 第四矩（分母 \(V\)、频长 \(H\)，\(V^3H\ll (NS)^2\)）、再用 \(P^2\le R\sum_p|\sum_v Z_{vp}|^4\)。所有有利的幂均约定容许可压任意小的 \(A^{O(\epsilon)}\)。

保留原样本 \(x_l=-A\bar l\bmod u\)，在单位类定义
\[
 m^\circ_u(x)=\sum_l w_l{\bf1}_{x_l=x}-\frac{\sum_l w_l}{u-1}.
\]
已用的短 l 逆元注入保证 \(|m^\circ_u(x)|^2\lesssim\sum_l w_l^+{\bf1}_{x_l=x}+(L/N)^2\)，其中 \(w_l^+\) 为同一有限 l 带的非负有界光滑主控（帽尾任意幂）。若 l 本身已有非负有界帽，可直接用该帽。在原真实行付款式 (4) 的 \(\mathscr I\) 中，\(w_l^+\) 就可取为同一短 l 带的上包络：其证明只用固定 c 权 \(\ll L\)、短逆元注入后单位位置权 \(\ll1/r\)、真实内 p 倍区间和上述共同模式。权为 \(1/r\)，而 \(K\) 用 \(S/r\)，故
\[
 \sum_{u,l} w_l^+ K(u,x_l)\lesssim S\,\mathscr I(P^2)
       \lesssim N^2 S^5 A^{-.014}.
\]
未将 (4) 套给任意 \((v,p)\) 系数表；它只施加于这份**原共同模式**的整表 P。下面正性扩张、分色和槽组范数使用这些原系数的合法子表；不再要求对子表重做 GRH 或另选权。涉及多个分离模式时，每份原模式有自己的同式 α；在原既有分离的估计顺序逐份支付，合计原可和包络，不在一个已经取平方的混合模式中任意替换 P。

令 \(F=N/L\)，
\[
 K_0=F S^5 A^{-.014}+F^{-1}S^4H^2,\qquad
 \alpha(u,x)=1+K(u,x)/K_0,\quad \nu(u,x)=1/\alpha(u,x).
\]
此权对下文所有颜色和子表固定；只由原 K 决定。利用上一个真实样本界和完整位置的 K 总和，
\[
 \sum_{u,x}^{*}\alpha(u,x)|m^\circ_u(x)|^2
  \lesssim NL+K_0^{-1}
     \{N^2S^5 A^{-.014}+(L/N)^2 N^2 S^4H^2\}
  \lesssim NL .                                           \tag{1}
\]
第二项 \( (L/N)^2 \) 专付精确单位补偿；不能把 α 的该部分当成仅出现于样本位置。用记号 \(\|B\|_\nu^2=\sum_{u,x}^*\nu|B|^2\)，采样不等式成为
\[
 \Big|\frac1S\sum_{u,x}^*m^\circ_u(x) J(u,x)\Big|
       \lesssim \frac{\sqrt{NL}}{S}\,\|J\|_\nu .             \tag{2}
\]
这是原精确中心差：**没有**宣称 \(\Pi_u\) 在此非均匀权范数里收缩；本节及下文根本不对 J 施加 \(\Pi_u\)。改以未中心的 J 作更直接的充分准则。沿原行预算，需 \(\|J\|_\nu^2\ll\mathcal M_c A^{-\delta}\)，\(\mathcal M_c=N^2 S^{10}F\)；(2) 遂给 \(N^2 S^4 A^{-\delta/2}\)。

定义支付量
\[
 \mathcal R:= \|K\|_\nu^2+N^2 S^8 H^4 .
\]
\(\nu K^2\le K_0 K\) 逐点。因此除以 \(\mathcal M_c\)，三项分别被
\[
 (H^2/S)A^{-.014},\quad H^4/(F^2S^2),\quad H^4/(F S^2)
\]
控制。独立放宽外框的最坏指数分别为 \(-.010011,-.103378,-.047700\)（见精确角点检查）；均有固定节省，容许前述小幂。无须另证明逐 \(u\) 的 \(J\) 均值的平方。

## 2. 同一权下随机颜色的八次包络

给各个长素数独立均匀四着色。固定槽 i 时先令 \(T_i^{(v)}\) 为只保留长色 i 的子表，\(P_i^{(v)}=\sum_p|\sum_{v:\chi(v)=i}Z_{vp}|^2\)。再给各短素数独立均匀四着色，\(T_i\) 同时只用长、短色 i；\(P_i\le P_i^{(v)}\)。在每个 \(u,r,x,y\)，用独立有界中心变量的 Hilbert 空间八次矩
\[
 {\mathbb E}\Big\|\sum_v({\bf1}_{\chi(v)=i}-1/4)
                       (Z_{vp})_p\Big\|_{\ell^2_p}^8
       \ll \Big(\sum_{v,p}|Z_{vp}|^2\Big)^4 .
\]
证明直接展开四个内积：有单现指标的和为零，剩余每个指标块大小至少 2；用内积 Cauchy 和 \(\ell^k\le\ell^2\) 对这些有限分块求和。于是 \({\mathbb E}(P_i^{(v)})^4\ll P^4+(SH)^4\)。标量用同一八次引理，\({\mathbb E}|T_i^{(v)}-T/4|^8\ll P_V^4\)。固定长着色后，\({\mathbb E}_{p\text{-色}}|T_i-T_i^{(v)}/4|^8\ll (P_i^{(v)})^4\)。因而
\[
 ({\mathbb E}|T_i|^8)^{1/2}\ll |T|^4+P^2+(SH)^2 .
\]
对只着了长色的 \(T_i^{(v)}\) 也有同式。关键次序是先在概率 \(L^2\) 中用 Minkowski 汇总 \(r,y\)，而不是先将其和平方用末端计数 Cauchy；例如
\[
 ({\mathbb E}|\int_z P_i^2|^2)^{1/2}
    \le \int_z({\mathbb E}P_i^4)^{1/2}
    \ll K+S^4H^2 .
\]
\(\nu\) 对颜色固定，故同框所需的总体估计为
\[
 \begin{aligned}
 {\mathbb E}\|\int_z P_i^2\|_\nu^2,\ 
 {\mathbb E}\|\int_z(P_i^{(v)})^2\|_\nu^2 &\ll \mathcal R,\\
 {\mathbb E}\|\int_z |T_i|^4\|_\nu^2,\
 {\mathbb E}\|\int_z|T_i^{(v)}|^4\|_\nu^2 &\ll \|J\|_\nu^2+\mathcal R.
 \end{aligned}                                             \tag{3}
\]
权并未随子表改变，右侧也是原表的**同一个**未知能量，而非对自适应权取上确界。

## 3. 内部、跨份重合与精确有符号余项

**内部长重合。** 把 \(|T|^4\) 展开并按「至少相等」块容斥；有长重合的部分点值 \(\ll P_V|T|^2+P_V^2\)。在右侧 Cauchy 后，由 \(\|\int_z P_V^2\|_\nu^2\le N^2S^8H^4\)，其范数平方 \(\le \tau\|J\|_\nu^2+O_\tau(\mathcal R)\)，任意固定 \(\tau>0\)。内部长互异部分是 \(4^4\) 倍长颜色平均的四次积。

**内部短重合。** 先固定长色，处理这个四次积内部 p 重合。对 p 等号逐有限容斥，任何至少相等块（大小 ≥2）以 p-Hölder 给点值 \(\ll\prod_{i\in{\rm block}}(P_i^{(v)})^{1/2}\)；大小 1 的槽仍取 \(|T_i^{(v)}|\)。因此这种画像的贡献被 \(\prod_i M_i^{1/2}\) 控制，其中至少两个 \(M_i=P_i^{(v)}\)，其余 \(M_i=|T_i^{(v)}|^2\)。右侧与 \(u,x\) 逐次 Hölder 给平方范数上界
\[
       \prod_{i=1}^4\big\|\int_z M_i^2\big\|_\nu^{1/2}.     \tag{4}
\]
在颜色概率空间再用 Hölder 和 (3)，得到 \(\tau\|J\|_\nu^2+O_\tau(\mathcal R)\)。这样无需一个既长又短的内部交集合有独立点值公式。剩余同时长短互异的累加为再乘 \(4^4\) 的短颜色平均；平方在右侧 z 聚合**以后** Jensen。

**两四元组间重合。** 现在长、短均着色；跨份相等只可能在同一个槽。对任一「至少」指定若干长/短共享槽的画像，先固定所有共同标签，各槽内表 \(B_i\) 为 \(T_i\)（无标签）、\(\sum_v Z_{vp}\)（短 p 固定）、\(\sum_p Z_{vp}\)（长 v 固定）、或 \(Z_{vp}\)（二者固定），共轭按槽保留。该画像的总贡献正是 \(\sum_{\rm labels}\|\int_z\prod_i B_i^{[i]}\|_\nu^2\)。对右和 Hölder 后，或先对固定 \(u,x\) 下标签向量用 Minkowski，再对右侧和 \(u,x\) Hölder，给上界 (4)。此时 \(M_i\) 为相应的 \(|B_i|^2\) 对本槽标签求和，依次为 \(|T_i|^2,P_i,P_{V,i},P_{1,i}\)。任何非空画像至少有一槽的平方范数由 (3) 或逐点 \(O(SH)\) 支付；所有槽等式仍指原固定色的同一支撑。概率 Hölder 再 Young，可使全体非空画像的颜色平均 \(\le\tau\|J\|_\nu^2+O_\tau(\mathcal R)\)，且 \(\tau\) 任意固定。

明确地，固定颜色的总 Gram 展开中，每个画像 \(\mathcal E_I\) 表示至少共享槽类型集合 \(I\subseteq[4]\times\{v,p\}\)，则
\[
 \mathcal E_\varnothing=\mathcal E_{\rm disj,\nu}
        +\sum_{I\ne\varnothing}(-1)^{|I|+1}\mathcal E_I .
\]
\(\mathcal E_{\rm disj,\nu}\) 保留原二份四因子、共同 \(\nu(u,x)\)，各自 z 和，且八 v、八 p 分别全部互异。用上述三段及有限次三角/Cauchy，先选 \(\tau>0\) 足够小，再把有限常数乘 \(\tau\|J\|_\nu^2\) 吸回左边。得到真正的单原表归约
\[
 \boxed{\quad \|J\|_\nu^2\ \ll\
          {\mathbb E}_{v,p\ {\rm 色}}\mathcal E_{\rm disj,\nu}
                   +O_\epsilon(\mathcal R A^\epsilon).\quad}
\]
也可取 \(\max(0,{\mathbb E}\mathcal E_{\rm disj,\nu})\) 为充分条件，颜色平均有符号而非对各对逐项绝对。

若需要，在**此权下**还可付 \(r=r'\)：对任何至少画像，固定 r 后的 y-Cauchy 给 \(S\sum_{u,r,x,y}^{*}\prod_i M_i\)，用 \(\nu\le1\)、两个 \(M_i\ll S^2\) 与余下两个的完整四次矩 \(O(N^2S^4H^2)\)，即 \(O(N^2S^9H^2)\)。这些四次矩分别由 #573、固定 p 的 #573 或 \(P_V+P_1\ll SH\) 得到；空画像同样。对恰好全互异画像用各至少画像容斥，故所付的确包括它的 \(r=r'\)，而不以总正性截走带符号子块。余下是 \(r\ne r'\) 时同权的原行完全异质 covariance。由于 α 依赖 x,u，在此仍未合法展开以前基于未加权补偿的远行列式/商移位付款。

