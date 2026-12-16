# 47.18 真样本：对 r 合计的最优量级四次矩

这里改进 [原 W 真样本振幅稿](2026-12-16-4718-native-sample-chi-amplitudes.md) 的 (2) 在求和 over c 后的损失。保持该稿实际 \(X=Ag\bar d\bmod c\)、两实帽共同系数、真 \(u,d\) 与互素内对的顺序，既不作整数峰掩码，也不替换成整数 d。只改标量振幅带；并不证明其中的有符号和，也不把谱剪裁后的表送入 Schatten 秩论证。

## 1. 对外 r 合计，而非逐 c 使用提升次数

记 \(C=NS,\ u,d\asymp N,\ c=ur,\ r=v_0p_0\asymp S,\ l\asymp L,\ u-d=lg>0,\ g\asymp G\lesssim F=N/L\)。以 \(\ll_*\) 表示对每个固定 \(\epsilon>0\) 可乘 \(A^\epsilon\)。保留原来的单位筛、区间与 dyadic g 块。每个外权 \(\omega_c(l,g)\) 有统一 \(\ll_*1\) 包络，可随 c 改变；四次矩放绝对值之前无需白化或同权。定义
\[
\widehat E_c(\chi)=\sum_{(l,g)\ \mathrm{retained}}\omega_c(l,g)
 \overline{\chi(Ag/d)}.
\]
其中 \(X\) 是真单位，\((A,c)=1\)；这里不再次乘 A。则
\[
\boxed{\ \sum_{c}\sum_{\chi\bmod c}|\widehat E_c(\chi)|^4
                \ll_* C^2 N^2.\ }                                      \tag{1}
\]
具体地，证明给
\[
\ll_* C N \bigl[S(LG)^2+G^4L^2(1+L^2/N)\bigr].                         \tag{2}
\]

每个 c 以**所有**乘法特征正交后取绝对权，系数 \(\varphi(c)\le O(C)\)，所数四元组满足
\[
\Delta=G_1D_2-G_2D_1\equiv0\pmod{ur},\quad
G_1=g_1g_2,\quad G_2=g_3g_4,\quad D_1=d_1d_2,\quad D_2=d_3d_4 .
\]
权和支持可以在此非负计数中统一上界：只要求四份各自为真 d 素数，给定 u 后 \(u-d_i=l_i g_i\) 且各自在原尺度区间。不会把分量移到同一个假测度下。

* 若 \(\Delta=0\)，真 d 尺度远大于 g，故 \((D_i,G_i)=1\) 并有 \(D_1=D_2,G_1=G_2\)。固定第一对，第二对由真素数分解 D 和至多除数级分解 G 得到，每个 \(l_i\) 由 \(u-d_i=l_i g_i\) 恢复。每 u、r 共 \(\ll_*(LG)^2\)。再数 \(O(S)\) 个 r。
* 若 \(\Delta\ne0\)，给定 u 和四元组，所需 r 均是 \(|\Delta|\ll G^2N^2\) 的因子，至多除数级；在实际分离尺度中 r 的 \(v_0,p_0\) 标签重数有界。先数模 u 必要碰撞：\(g_i\ll G\ll u\) 是单位且 \(d_i\equiv-l_i g_i\bmod u\)，所以
\[
l_1l_2\equiv l_3l_4\pmod u .
\]
两乘积长 \(O(L^2)\)，每个值至多除数级表示，因而共有 \(\ll_* L^2(1+L^2/N)\) 个 l 四元组；再放开 G 长的四 g。该数法在逐 r 过滤移除之后仍是上界，不把原标签的有符号系数放在除数定理中。

最后有 \(O(N)\) 个 u，正交因子 \(\ll C\)，得到 (2)。对角用 \(LG\lesssim N\)；副项除以 \(S N^2\)，至多 \(\ll G^2/S+N/S\)（使用 \(LG\lesssim N\)）。独立放宽角点两者指数分别 \(\le-.237119,-.075331\)。不依赖逐 c 提升 \((1+G^2N/S)\)，也没有声称逐 c 能去掉它。前述同一帽分离的统一可和包络和 g 分块对数照旧；\(i,j\) 混合帽若使用不同 \(\omega\)，各自照 (1)。

## 2. 更窄的本原振幅带

原稿式 (4) 即 [#578 §1](../codex/578-rational-differences-in-primitive-characters.md) 对所用未逐标签剪切的互素内表仍给
\(\sum_{c,\chi\ {\rm prim}}|D_c(\chi)|^2\ll_* C^2(SH)^2\)。
原稿式 (1) 则给 \(\sum_{c,\chi}|\widehat E_c(\chi)|^2\ll_* C^2N\)。
本原 Gauss 正规化 \(\sqrt c/\varphi(c)\asymp C^{-1/2}\)，基本 Cauchy 归一到 \(N^2S^3\) 后为 \(H/\sqrt S=A^{m/2}\)；独立角点 \(m/2\le .0019945\)。

1. \(|\widehat E|>\sqrt N A^{.0021}\)：由 (1) 阈值化的样本平方和 \(\ll_*C^2N A^{-.0042}\)，用 D 原平方和，归一指数 \(\le-.0001055\)。
2. 在剩下的样本幅度上，\(|D|>SH A^{.0042}\)：D 的一范数以 D 原平方和除门限，乘 \(\sqrt N A^{.0021}\)，同一指数。
3. \(|D|\le SH A^{-.0021}\) 或 \(|\widehat E|\le\sqrt N A^{-.0021}\)：弱侧逐点乘 \(O(C^2)\) 测度及另一侧平方和，也得同一指数。
4. 可不作矩形剪切，另用联合带。由 (1) 和 D 平方和，对 \((\widehat E/\sqrt N)(D/(SH))\) 在 \(C^{-2}\) 计数测度上作 \(L^{4/3}\)，故 \(|D\widehat E|>SH\sqrt N A^{.0061}\) 的尾用门限的 \(-1/3\) 次方付款，指数 \(\le-.0000388333\)。低于 \(SH\sqrt N A^{-.0021}\) 也绝对付清，直接用测度。若同时使用矩形和联合带，逐次删去余集，不需要新矩。

所以可只留下
\[
 A^{-.0021}<|\widehat E|/\sqrt N\le A^{.0021},
 \qquad
 A^{-.0021}<|D|/(SH)\le A^{.0042}
\]
内的原 Gauss 配对。支付量在真正 W 标度统一为固定负幂，可在 \(\ll_*\) 中选相应小 \(\epsilon\)。这不是幅度近 1 时的相关性估计，也不以闭合自居。原假设、真分支及 Lean 冻结命题均不改变。见[有限碰撞与独立角点复算](check_4718_native_sample_aggregate_fourth.py)。
