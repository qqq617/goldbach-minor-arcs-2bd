# 第一盒原 J：同右双列的匹配真实双峰，四类标记位移

接 [真单位位移](2026-12-16-first-box-native-j-delta-nonunit.md)、[局部去简](2026-12-16-first-box-native-j-delta-unit-local.md) 和 [同原 b 的原双列](2026-12-16-first-box-native-j-matched-raw.md)。这是原 \(\delta\)-**单位**、\(p\ne p'\)、两个有效类均不同的余项内一个新但很窄的切片：两份 **有序原右双列** \((v,w)\) 恰相同，v,w 有不同的原长素数；b 与 b′ **可任意不同**。完成两个短数字后，只取如下 §1 定义的**同一个真正整数双峰差** \(\tilde h\)，不是相同 \((Q,k)\)、相同原 b 或对先前 Gram 的自动付款。沿 \(s=(v,w)\lesssim A^a\)（a 是小尾的指数）、\(c=ur\asymp C_0=NV_b,\ J=C_0/P_l,\ R\asymp p\asymp p',\ V=S/R,\ b,b'\asymp B,\ P=pp'\)。二次量基准 \(\mathcal E_*=C_0^3 R V^2H^2\)。

## 1. 先定义真实峰表，再匹配

两份真正短数字先分别在 \(1\le H_i\lesssim H\) 的非零平滑倍段上处理，窗和实模式如同原稿，不把 a=0 平白放回。固定一份真 \(v,w,b,c,p\)，令 \(M=cb\)，原 b-lift 后的物理坐标 \(X\) 是模 c 单位，\(\xi\bmod M\) 满足 \(\xi\equiv A\overline{pX}\pmod c\)。短数字 Poisson 得 \(v y\equiv w z\equiv\xi\pmod M\)，整数 \(|y|\lesssim M/H_1,\ |z|\lesssim M/H_2\)，权有统一 Schwartz 包络；相位或帽不取正。定义真实整数
\[
       \tilde h=(v y-w z)/c ,
       \qquad b\mid\tilde h,\quad s\mid\tilde h .
\]
固定 \(\tilde h\)，先**沿真实单位 X** 定义物理块 \(L_{p,\tilde h}(X)\)：所有 b 和两峰的对应有号贡献加起来，非单位 X 补零。然后把这一个物理块作模 u,r 的双加性 Fourier 得 \(B_{p,\tilde h}(\lambda,\gamma)\)。它已经在两局部完整有效类上中心化（物理零坐标为零）；\(\sum_{\tilde h}B_{p,\tilde h}\) 精确还原原中心后的右双列表。因此可在这个展开中匹配两份的 \(\tilde h\)，并保留此前比较的**实际有效类** \(\lambda\ne\lambda',\gamma\ne\gamma'\)。不是在先冻结原 \(k\) 的分解后随意删峰；这一定义也不要求峰表的单个 Fourier 系数再属于原 k 区间。原 \(\Delta=0\) 在这里不可能，因真非零短数字及 \(Hs\ll V\)。

每份令 \(H_-=\min(H_1,H_2),H_+=\max(H_1,H_2)\)。对所需精度截真快速尾至各窗的 \(A^\varepsilon\) 倍，任意固定小 \(\varepsilon\) 足够；下式统一吸收这些小幂。由原方程 \(v y-w z=c\tilde h\)，给定 \(\tilde h\) 的 y 落在同一个步长 \(w/s\) 的整格区间（第二份同样的步长、区间可不同），长度参数
\[
     Z=\frac{s C_0 B}{V H_+}.
\]
每峰权 \(O_*(H_+H_-/B)\)。真 \(\tilde h\ne0\) 时，\(b\mid \tilde h\) 只除数级。两个 \(\tilde h\) 匹配时可选 \(\tilde h\) 数至多 \(O_*(B V/(s\max(H_{-,1},H_{-,2})))\)，因为每份原范围 \(|\tilde h|\lesssim B V/H_-\)，且为 s 倍数。这就允许两份尺度完全不对称。所有格计数的 \(+1\) 可用闭框 \(sB/V\ll1,\ C_0B/(VH)\gg1,\ V/(sH)\gg1\) 及非零倍数计数处理。

## 2. 完整局部 Gram：四类 \((\delta,P)\)

先看**不加有效类相等或不等**的完整位移矩阵（仍 p 真不等且 \((\delta,c)=1\)）；本节是配对绝对值，不假定峰窗符号。对实际物理 X,X′，\(\delta\) 模 c 由 \(X'-X=\delta/P\pmod c\) 唯一决定；原 Schwartz 帽在这一类绝和 \(O(1)\)（\(P P_l\ll c\)）。按上面 \(\tilde h\ne0\) 格数，两份绝权的所有匹配峰对合计至多
\[
 \frac{H_{+,1}H_{-,1}H_{+,2}H_{-,2}}{B^2}
 \cdot Z_1 Z_2\ \frac{B V}{s\max(H_{-,1},H_{-,2})}
 \ll_* \frac{s C_0^2 B}{V}\min(H_{-,1},H_{-,2})
 \ll_* s C_0^2 B H/V .                                            \tag{1}
\]
若 \((\delta,P)=1\)，权 prefactor \(J/P\)；若恰 \(p\mid\delta,\ p'\nmid\delta\)，额外 \(|c_P(\delta)|\le p\ll R\)；若恰 \(p'\mid\delta,\ p\nmid\delta\) 同样。代入 c、真 p,p′ 与原共同 v,w 的计数，三支相对
\[
        s J B/(R H V),\qquad s J B/(H V),\qquad s J B/(H V).
\]

最后 \(P\mid\delta\)，令真整数 \(t=\delta/P\)（仍 \(t\) 模 c 单位）。prefactor 现在至多 J，t 的 Schwartz 质量 \(O(P_l)\)。这是不能简单在 (1) 乘 \(P\) 的一支，改用下面的真实匹配格。由共同 v 和 \(X=A/(p v y),\ X'=A/(p' v y')\) 有精确
\[
       (t p v y+A)(t p'v y'-A)\equiv -A^2\pmod c .
\]
两个 y 参数分别在 §1 的整数仿射格、步长 \(w/s\)；模 c 两个步长和两个线性首项都是单位，故化为两个**可任意平移**的整数区间上的 \((i+L)(j+L')\equiv K_0\pmod c,\ (K_0,c)=1\)。

用 \(X_0=c^{1/4-.001}\) 分片，每对片有 \(O_*(1)\) 个解。证明这个方框界：把两区间平移至 \(|i|,|j|\le X_0+1\)，同时逼近 \(L/c,L'/c\)。取 \(T=\lfloor c^{1/4}\rfloor\)，将 \(0,\dots,T^2\) 的两维分数部放进 \(T^2\) 个盒，得到 \(1\le d_0\le T^2<c\)，使 \(A_0=d_0 L,\ B_0=d_0 L'\bmod c\) 的中心代表皆 \(\ll c/T\)。于是 \(d_0 i j+A_0 j+B_0 i\) 的真实范围 \(\ll d_0 X_0^2+c X_0/T=o(c)\)；同余精确限定 \(O(1)\) 个整数值 \(m_0\)。每个化为
\((d_0 i+A_0)(d_0 j+B_0)=A_0 B_0+d_0 m_0\)。右端 \(\equiv d_0^2 K_0\pmod c\) 非零，因为 c 平方自由、 \(d_0<c\)、\(K_0\) 单位；它的整数大小多项式有界，因子个数除数级。无需 \(d_0\) 模 c 为单位。

故固定 t、\(\tilde h\) 的两格峰对至多
\(O_*((1+Z_1/X_0)(1+Z_2/X_0))\)。
设 \(L_*=C_0B/(V H)\)。真实 \(Z_i\gtrsim L_*\)，且闭框 \(L_*<X_0\)（\(\log_A L_*-\tfrac14\log_A C_0\le-.00225\)）。所以和 \(Z_1 Z_2\) 的全对计数相比，连 \(O(P_l)\) 个 t 只付 \(O_*(P_l/L_*^2)\)。这在两份数字不对称或有很短的 H_i 时也成立。代回 (1)，该支相对平方为
\[
    \frac{s J R B}{H V}\,\frac{P_l}{L_*^2}
         =\frac{s R H V}{C_0 B},
\]
指数正好 \(\log_A s+h-\log_A N\)，严格负。

**单独的 \(\tilde h=0\)。** b 不再有除数锁，照实允许 B 个。每份绝一范数至多
\((H_+ H_-/B)\cdot B\cdot Z\ll_*s C_0 B H/V\)。
用最坏的 Ramanujan prefactor J 和每对真正物理点的 \(\delta\bmod c\) 唯一（Schwartz 绝权 \(O(1)\)），四类一起相对平方至多 \(s^2 J R B^2/V^2\)。这里未把 \(\tilde h=0\) 混入有 b 除数级的 (1)。

## 3. 实际两个有效不等的交集及普通 S 首项

必须独立支付同 \(\lambda\)、同 \(\gamma\) 及同时相同。对每 c,p,原 v,w，完整双加性 Parseval 与上面真峰格给
\[
 \sum_{\tilde h}\|B_{p,\tilde h}\|_2^2\ll_*H^2,\qquad
 \sum_{\tilde h}\|B_{p,\tilde h}(0,\cdot)\|_2^2\ll_*H^2/u
\]
及交换 u,r 的式。核查：格中样本 y→\(X=A/(pv y)\) 模 c 的重数 \(O(1+Z/c)=O(1)\)。\(\tilde h\ne0\) 的完整式除以 c 后至多 \(H_+H_-\)，\(\tilde h=0\) 至多 \(sB H_+H_-^2/V\)（b 的 B 个已算）。真 \(X\bmod q'\) 重数 \(O(1+Z/q')\)，因为步长 \(w/s\) 模 \(q'\) 单位；因此零 q 行的二范数以部分 Fourier Cauchy 为完整计数乘 \(O((1+Z/q')/q)\)。在非零 \(\tilde h\) 的额外项化为 \(sB H_-/V\ll H²/q\)；零 \(\tilde h\) 的额外项化为 \((s B H_-/V)^2\ll H²/q\)。这是真中心后现有物理峰的行界，不借原 k 频率窄性。

真 t 单位时，同 q 类非零用局部 Weil \(\sqrt q\)，同类零输入用 \(q\) 乘上述零行范数，另一局部矩阵范数至多 \(q'\)。若同时规定另一类也相同，使用其对角矩阵同样至多 \(q'\)。于是每对 c,p,p′,δ,原 v,w 的 \(\tilde h\)-匹配和在所有这些同类交集内至多 \(O_*(q'\sqrt q\,H^2)\)；两边不同窗用二范数 Cauchy。真 Ramanujan 绝权 \(O(C_0)\) 合计，相对归一为 \(O_*(R/\sqrt q)\)。换另一边一致；有限加减后可施加两个**原有效类不同**。由完整局部矩阵换到普通 S 首项时，任一遗漏的 −1 仍在**每块完整 q 中心**上把 q 的相异类缩成同类；另一首项或完整矩阵算子范数 \(O(q')\)，这些遗漏相对 \(O_*(R/q)\)。所以实际剩余夹的两个相同事件并没有通过正性不当放大。

真四个 \((\delta,pp')\) 情形在本匹配峰块均有固定负 W 指数。该块要求右双列相同且真实 \(\tilde h\) 相同；其它右双列、其它峰差和一般 \(\delta\) 单位的有号和仍开放。


[整数双峰双曲线、除数和有理角点复验](check_first_box_native_j_matched_dual_peak.py)。
