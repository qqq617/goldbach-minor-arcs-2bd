# 47.18 原行：中心条件 Gram 的全部长素数重合

沿[原行条件 Gram](2026-12-16-4718-original-conditional-overlaps.md)的尺度和单位中心；这里另取**完整** \(|T|^4\) 的充分准则，所有短素数标签始终不加互异限制。付掉 Gram 八个内槽里任一长素数重合（包括仅一处跨四元组共享）；保留八个长素数全部互异但短素数任意的**有符号**余项。所得是中心条件 Gram 的归约，不是整个 47.18 的点态界，也不把物理行上一个四元组内已付的小素数项当成两个四元组之间已经付过。

## 1. 表、归一化与三条矩输入

记 \(c=ur\), \(u\asymp N\) 真素数、\(r=V'P'\asymp S\) 真素数积。\(x\bmod u,y\bmod r\) 均为单位 CRT 坐标，写 \(x_c\bmod c\) 为其合成。取与[原行条件 Gram §1–2](2026-12-16-4718-original-conditional-overlaps.md)相同的帽和有界分离模式：
\[
 Z_{vp}(c,x_c)=\sum_{\substack{0<|a|\ll H A^\epsilon\\(a,vp)=1}}
     \beta_{vp,a}\,e_c(a\overline{vp}\,x_c),\qquad
 T=\sum_{vp} Z_{vp},\qquad U_v=\sum_p Z_{vp}.
\]
分母 \(vp\) 必须与 c 互素；外侧删分母或删真内长素数均保留这个要求。帽尾可取任意幂小。有界分离可用原稿逐模式处理，不能把依赖于采样点 x 的选择塞入系数。下文只用同一原正规表和按 v 削去任意子集的表；这些组成封闭的类 \(\mathcal T\)，从任一类成员再取长颜色子集仍在类中。若以有限个正规表的共同有界线性组合处理混合四次积，可把这些线性组合及其所有长子表纳入 \(\mathcal T\)（统一范数常数）；不任意修改帽以求点值包络。

设 \(\omega_r=S/r\)，以及
\[
 J_T(u,x)=\sum_{r,y}^{*}\omega_r |T(u,r;x,y)|^4,\qquad
 D_T(u,x)=\sum_{r,y}^{*}\omega_r |T(u,r;x,y)|^2 .
\]
星只表示原 r 和其 y 单位。记 \(\bar J_T(u)=(u-1)^{-1}\sum_x^*J_T(u,x)\)，\(\Pi_u=I-\operatorname{avg}_{x\in U_u}\)，用计数测度范数 \(\|B\|_2^2=\sum_{u,x}^*|B(u,x)|^2\)，并置
\[
       Z_*=\sup_{T\in\mathcal T}\|\Pi J_T\|_2^2,\qquad
       \mathcal M_{\rm cond}=N^2 S^{10}F .
\]
\(Z_*\ll\mathcal M_{\rm cond}A^{-\delta}\) 是原行条件 Gram 充分准则 (1) 的未归一版本；完整 \(|T|^4\) 直接使用该准则，不需先删任何短素数重合。

一致地，在任意可吸收 \(A^\epsilon\) 损失意义下：
\[
\begin{aligned}
 P_V(u,r;x,y)=\sum_v|U_v|^2&\ll SH,\\
 \sum_{u,r,x,y}^{*}|T|^4&\ll (NS)^2(SH)^2,\\
 \sum_{x\in U_u}D_T(u,x)&\ll N S^3H \qquad(\text{逐 }u).
\end{aligned} \tag{1}
\]
前两式沿[原行条件 Gram §2](2026-12-16-4718-original-conditional-overlaps.md)的短峰计数和 [#573 式 (1)](../codex/573-even-moments-for-integer-denominators.md) \(m=2\)（现在的分母尺度 S，体积 \(S^3H\ll C^2,\ C=NS\)）。短峰计数需短素数在帽长以下，且 \(\sum_v O(R)^2\ll SH\)；对自身 p 倍频按帽长 \(H/p\) 在分母 v 上减去，对所有选定 v 仍一致。若某正规分离模式改变帽至常数倍尺寸，只改变常数或允许的小幂。

第三式是新的用法，**不**用 \(u\) 平均的大筛代替逐 \(u\) 界。固定 \(u,r\) 后，平方非负，可在两个 CRT 坐标都补全。正交要求 \(a t-a's\equiv0\pmod {ur}\)，但 \(|a t-a's|\ll H S A^\epsilon<ur\)，故是整数等式。原表在此已经删非本原 a：\(a\ne0, |a|<V\) 自动删自身 v 倍频，自身 p 倍频精确扣掉，故 \((a,s)=1\)。又长短素数范围互不相交，\(s=vp\) 只有一个这样的分解。于是等式等价于 \(s=t,a=a'\)，本原支撑上的 Parseval 给 \(ur\sum_{s,a}|\beta_{s,a}|^2\ll (NS)(SH)\)。不把单独的自身 p 扣项冒充本原表：若在两张表正交前不合并，\(a/s\) 的降分母碰撞当然可能。加至多 \(O(S)\) 个 r，权 \(\omega_r=O(1)\)，即得 (1)。此论证允许各 r 具有不同的合法支撑，但其同一频率表不随 x,y 改变。

由 Cauchy 和 (1)，
\[
 \|D_T\|_2^2\ll S^2\sum_{u,r,x,y}^{*}|T|^4\ll N^2S^6H^2,\quad
 \sum_u\bar J_T(u)\ll N S^4H^2,\quad
 \sum_{u,x}^*D_T(u,x)\ll N^2 S^3H.                          \tag{2}
\]

## 2. 四元组内部长重合与颜色

对 \(|T|^4\) 按四个长标签展开。任一指定内部长相等形状用有限容斥写成若干“至少相等”块。块大小 m≥2 的绝对幅度至多 \(P_V^{m/2}\)，单块大小 1 仍是 T 或共轭，不逐个 v 绝对求和。因此内部有长重合的整项点值
\[
        \ll P_V |T|^2+P_V^{3/2}|T|+P_V^2
        \ll (SH)|T|^2+(SH)^2 .
\]
聚合 r,y 后用 \(\Pi\) 的收缩性及 (2)，其能量 \(\ll N^2 S^8 H^4\)。全程未把任何短标签分块；p 重复照旧保留。

给所有长素数独立均匀四着色，要求槽 i 的 v 色为 i，令 \(T_i\) 为相应子表。长互异展开为 \(4^4\) 倍的颜色平均 \(T_1\bar T_2 T_3\bar T_4\)。先在 r,y 汇总并取 \(\Pi\) 再用 Jensen。对每个固定颜色，在两份四元组之间长标签只能在**同一槽**重合。每个指定“至少共享槽集合” \(J\) 的贡献是
\[
 \mathcal E_J=\sum_{(v_i:i\in J)}
  \Big\|\Pi\sum_{r,y}^*\omega_r
      \prod_{i=1}^4 B_i^{[i]}(u,r;x,y)\Big\|_2^2,
 \quad
 B_i=\begin{cases}U_{v_i}&i\in J,\\T_i&i\notin J,\end{cases}  \tag{3}
\]
上标表示固定的共轭位置。等号也包括两中心交叉项：固定共享标签在两边一致，投影在每一边分别作；不在投影后插入依赖于 x 的掩码。完全长不共享项以相同展开权、中心和原 r 保留，不为其取绝对值逐对求和。若同时希望只留 \(r\ne r'\)，此前先单独付 \(r=r'\)：逐个 r、必要时逐个固定共享标签用收缩和 Cauchy，再用 \(\sup|T|\ll S\)、(1)；对整个固定颜色 Gram 的上界是 \(N^2S^9H^2\)。对含至少一个指定长重合的部分直接用下节的 (3)，不需要在该式先删 r 对角。

## 3. 一处长重合也可吸收：均值只乘二次矩

假设 \(J=\{1\}\)，重编号对任意槽相同。先用 \(\Pi\) 收缩；固定 u,x,v 在右坐标上 Cauchy 并对 v 求和：
\[
 \mathcal E_{\{1\}}\le
 \sum_{u,x}^{*}
     \left(\sum_{r,y}^{*}\omega_r P_{V,1}|T_2|^2\right)
     \left(\sum_{r,y}^{*}\omega_r |T_3T_4|^2\right)
 \ll SH\sum_{u,x}^{*}D_{T_2}\frac{J_{T_3}+J_{T_4}}2.       \tag{4}
\]
最后一个总和中先拆 \(J=\Pi J+\bar J\)。均值本身可能集中在某些 u，所以**不**假设 \(\sum_u u|\bar J(u)|^2\) 小。所需的只有乘二次矩的均值交叉项：
\[
 SH\sum_u\bar J_{T_i}(u)\sum_{x}^{*}D_{T_2}(u,x)
 \ll SH\,(NS^4H^2)(NS^3H)=N^2S^8H^4
\]
（此处 \(i=3,4\)，用 (1) 的逐 u 项）。中心项才 Cauchy：
\[
 SH\Big|\sum_{u,x}^{*}D_{T_2}\Pi J_{T_i}\Big|
 \ll NS^4H^2 \sqrt{Z_*}
 \le \tau Z_*+O_\tau(N^2 S^8H^4).                         \tag{5}
\]
可任取固定 \(\tau>0\)；小幂损失进 \(O_\tau\) 的第二项，不能放大 \(\tau Z_*\)。这不同于以未中心能量代替 \(Z_*\) 的更强准则。

至少两处长重合，用 (3) 的 \(\Pi\) 收缩及对共享标签向量 Minkowski。固定 u,x 时，令 \(k=|J|\)，所得平方至多
\[
 (SH)^k\left(\sum_{r,y}^*\omega_r\prod_{i\notin J}|T_i|\right)^2.
\]
\(k=2\) 时最后平方 \(\le D_{T_i}D_{T_j}\)；\(k=3\) 时 \(\ll S^2D_{T_i}\)；\(k=4\) 时 \(\ll S^4\)。均由 (2) 给 \(N^2 S^8 H^4\)。这些式子均不需要任何短标签互异。

对于固定颜色定义 \(\mathcal E_{\rm long\text{-}disj}\) 为展开 (3) 的空集全项时，**保留**两份四元组不共有长素数的那部分，中心两边均按原式，短素数条件不变。有限容斥准确地给
\[
 \mathcal E_\varnothing = \mathcal E_{\rm long\text{-}disj}
   +\sum_{\varnothing\ne J\subset[4]}(-1)^{|J|+1}\mathcal E_J .
\]
代入四次方的内部重合拆分、Jensen 和 (4)–(5)。先固定 \(\tau\) 足够小，使有限常数乘 \(\tau\) 不超过 1/2，然后对 \(\mathcal T\) 取上确界。得到
\[
 Z_*\ll \sup_{T,\ {\rm color}}\max(0,\mathcal E_{\rm long\text{-}disj})
                 +O_\epsilon(N^2S^8H^4 A^\epsilon).
\]
可再用原 r 对角付款只留不同 r；只需为有符号余项证**上界**。一致外框内 \(H^4/(F S^2)\) 最坏 \(A^{-.047700}\)，而 r 对角 \(H^2/(FS)\) 最坏 \(A^{-.051689}\)，所以这些报酬都是真小幂。剩下两个长互异四元组之间共享短素数与完全不共享短素数，且四元组内部短素数任意；没有用物理行的短共享付款跳过该范数问题。见[有限恒等式/角点审查](check_4718_original_centered_long_overlap.py)。

