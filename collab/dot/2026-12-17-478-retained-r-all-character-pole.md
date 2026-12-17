# #478 真辅助极点的全 primitive AP 字符和：一般高 d 的 pole 与规则余项分开

沿 [真实 L 正比较](2026-12-17-478-retained-r-strong-left-poisson.md)、[极点只取非零绕回](2026-12-17-478-retained-r-maass-exact-pole-wraps.md)。在同一真 \(a=1\)、四右新、非零 h、右 k/m 单位、真实双本原 β 比较上，对固定 d 的**全部** primitive AP 字符（不施平方导子条件）估交换后第一列极点所乘的真实 β 范数。原例外/全纯权、低平凡源扣除和规则谱余项分别按旧；下面给真正一般高 d 的**pole 部分**付款，不能替作规则高 d 的估计，未给整个新 m、H5′ 或冻结命题结论。

## 1. 真连续系数的有限乘性二范数

固定正 \(T\ge1/2\)、任意复系数 \(\beta_n\) 支于 \(n\asymp T\)、模 d、实谱高 t；对所有 \(\chi\bmod d\) 定义有限式
\(\lambda_{\chi,t}(n)=\sum_{xy=n}\chi(x)\overline{\chi(y)}(x/y)^{it}\)。真正 primitive Eisenstein 的这一归一正是 [原连续源](2026-12-17-478-retained-r-holomorphic-double-dual-full-m.md) 所用；为了上界可以把人工诱导 χ 的同样有限式加入正平方，无须视作真实谱。有限乘性正交给
\[
 \sum_{\chi\ ({\rm mod}\ d)}\left|\sum_n\beta_n\lambda_{\chi,t}(n)\right|^2
      \ll_* (T+d\sqrt T)\|\beta\|_2^2 .
\tag{1}
\]
具体：先把正 x,y 按原长度作倍段，乘积上端 \(O(T)\)。再按 \(u=(x,y)\asymp U_c\) 切，令 \(x=u x_0,y=u y_0\)，\((x_0,y_0)=1\)。只取 d 单位，\(\chi(u)\overline{\chi(u)}=1\)，实相位 \((x/y)^{it}=(x_0/y_0)^{it}\) 与 u 无关。在每个真 primitive 方向 \((x_0,y_0)\) 先合计 u，其系数二范数平方 \(\ll_* U_c\|\beta\|_2^2\)：对 u 作 Cauchy，每个原 n 被 \(u^2x_0y_0=n\) 数到的次数仅除数级。不假设 \(\beta\) 光滑或非负。

在固定 \(\rho\bmod d\) 的单位射线上，同类两个不同 primitive 正方向的整数行列式非零且为 d 的倍数。若当格两边长 \(X_0,Y_0\)，真实分数间距至少 \(d/(C Y_0^2)\)，分数全在长 \(O(X_0/Y_0)\) 的区间；故同一类最多 \(O(1+X_0Y_0/d)=O(1+T/(U_c^2 d))\) 个。此是同一个模 d 的真有理射线，不把所有非原始的同射线副本混入计数。正交归一 \(\varphi(d)\)、Cauchy 此方向和及 \(U_c\le O(\sqrt T)\) 得 (1)：每块 \((dU_c+T/U_c)\|\beta\|_2^2\)，倍段数对数。对 t 完全均匀，任何固定有界 χ 单位根可放在各绝对平方外，未平均不存在的谱 t。

## 2. 真 β 的全部 χ 极点，保持同一个 w

设 \(p=rs,\ R=p/H\)，原真 smooth h 模式固定。对**同一个**真旧乘子 w，用
\(\mathcal M_\chi(w,t)=\sum_{m}\beta_{wm}\lambda_{\chi,t}(m)\)，真正 m 长 \(T=Y/w\)，保留原右 p 的双单位均值投影；\((w,p)>1\) 的确切 β 列为零。真实各 primitive \(\chi\) 用同一个 \(w\)、同一个 t 变量与同一个 beta 模式；不同源 \(\chi\leftrightarrow\bar\chi\) 只给常数个选择。所有 β 的角色是源 \(d^2\) 上真正的那个列，不另用乘积 Hecke 叠加的任意 β。

在全文的真尺度 \(d\le G\le F\)，有 \(d^3\ll R\) 且 \(d^2R\ll p\)：原 64 角 \(\max(3f-r_0)=-.062430\)，\(\max(2f-h)=-.091605\)，\(r_0=2\sigma-h\)。对所有真实 Y（含到 \(T_1\asymp S^4/(Hz)\) 的长 m 全支撑，\(Y\lesssim_*p^2\)）证明
\[
       \boxed{\ \sum_{\chi\ {\rm prim}\ d}
                       w|\mathcal M_\chi(w,t)|^2\ll_*Y p R.\ }
\tag{2}
\]

* 若 \(w\le Y/p\)，用 [真非零绕回式 (3)](2026-12-17-478-retained-r-maass-exact-pole-wraps.md) 中 \(a=1\) 的确切单 χ 界 \(O_*(p d)\)，包括 8 个低活动支、原 h=0 对偶恢复和真正 Schwartz 尾；不只全活动支。真实 low t 在任意小幂范围与该局部估计相符。至多 d 个 χ，故整个左端 \(\ll_*d(Y/p)(pd)^2 = Y p d^3\ll Y p R\)。
* 若 \(w>Y/p\)，\(T=Y/w<p\)。完整原 p 周期上的 β 单位组二范数平方 \(O_*(pR)\)：非零 h 的真短代表互异，乘 w 是 p 余类双射，真乘法 \(Q_rQ_s\) 为单位组正交投影（在乘回一个原共同 smooth 模式前）。直接点态 \(O_*(R)\)；所以实际 \(\|\beta_{w\bullet}\|^2_2\ll_*\min(pR, T R^2)\)。对实际 \(\mathcal M\) 用 (1)。若 \(T\ge d^2\)，\(T+d\sqrt T\le2T\)，乘 w 后给 \(YpR\)；若 \(T<d^2\)，用 \(T R^2\) 及 \(T+d\sqrt T\le2d^2\)，得 \(O_*(Yd^2R^2)\ll YpR\)。空 T 不作计数。上述两边不丢掉 β 的实际投影与 χ 的 p 单位。

每个真 t 下 (2) 均成立；小谱高积分用一致上界，不从另一 t 的 χ 平方范数调数据。真实第一极点的高 t 已按原第一 smooth Mellin 帽快速付。若使用原换层的额外 Mellin \(m^{i\xi}\) 模式，它仍与 χ 共用、绝对模 1；β 本身没有在 (2) 按 χ 更换权。

## 3. 与原短 b/谱源的精确重组

真实第一 primitive-χ 规则/极点分开以后，唯一非平凡 pole 源 \(C=d^2\) 为 \((\chi,\bar\chi)\) 或反序，谐权 \(O_*(d^{-2})\)，真第一归一列极点 \(O_*(\sqrt I)\)，其中 \(I=X/(b_1 v)\)。层 \(P=pl,\ d^2\mid l\)，原旧外系数平方 \(Z_0 b_2/v,\ Z_0\le d^2/P,\ w=b_2v\)（若已先有真实公共压缩 \(Y'\) 则把此处 Y 读作已缩实际长；所有乘子 \(w\) 在 χ 和 t 取平方时固定）。所以同一个旧标签的源合计至多
\[
  O_*\left(\frac{X}{P b_1 v^3}\sum_\chi w|\mathcal M_\chi(w,t)|^2\right).
\]
在此处先用 (2)。\(d^2/P\) 与 \(d^{-2}\) 的抵消仅因真实源 \(C=d^2\)，不对其它源误用。\(v^{-3}\) 在二范数中可和，\(b_i\) 原算术局部选择除数级，\(\sum_{l\asymp L_0/Z,d^2\mid l}1/l\ll 1/d^2\)（非空时真密度），故第二边按全部 \(\chi\) 合提后的真实非平凡 pole 平方至多 \(O_*(XYR/d^2)\)。原两层低位双平凡已经扣除；\(d=1\) 无这一项。

回原线性谱比较，对每个 d，将正第二 Cauchy 先按规则、pole 分开。对 pole 的 χ 合计再作 Cauchy。第一原真短 b 范数 \(U\|A_{\chi,b}\|^2\) 仍按原 Dirichlet GRH 的 **per-character 一致真系数界**，在 χ 上只加 \(\le d\) 个（没有在第二边用它改 β）。第二边用刚得的 \(XYR/d^2\)。相较旧 \(\sup_\chi\) 后绝对数 d 个，真实改善系数 \(d^{-1}\)：旧第二合计 \(d\cdot O_*(XYR/d)\)，新是 \(O_*(XYR/d^2)\)，开方。原真实 \(\overline{\chi(rr')}\) 只在原 Cauchy 已取大小，不用它装作变层共同系数；没有改变规则项或原右标记。

因此通用 all-χ Maaß 的 **pole** 指数从 [原绕回应有的 \(E_0\)](2026-12-17-478-retained-r-maass-exact-pole-wraps.md) 改为 \(E_0-\gamma\)；原全偶权的 pole 底式同样减 \(\gamma\)。示例：所有保留 \(g_*\ge.028\)、全部原 \(\zeta\in[0,.110]\)、\(d\le A^{.021500}\)，Maaß pole 最差 \(-38622/(128\cdot10^6)\)，全偶权为 \(-54720/(128\cdot10^6)\)。这是**仅 pole** 的真一般高导子支付；真规则 e.g. \(E_{\rm reg}\) 仍按原 \(3\gamma/2\) 家族税，不因 pole 消退得到该窗口，故不新增完整 m 的一般高导子闭合。轮到真正有号规则项。

[Exact primitive ray collisions and exponent checks](check_478_retained_r_all_character_pole.py).
