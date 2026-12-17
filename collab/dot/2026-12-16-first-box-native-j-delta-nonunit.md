# 第一盒原 J：三重不等 Gram 的非单位物理位移

接 [同标记 p 及双局部类](2026-12-16-first-box-native-j-p-intersections.md)。使用发布的双中心系数 \(B_{c,p}=P_uP_r\mathcal A_{c,p}\)，并带每个真 p 自己的 \(1_{p\nmid\nu}\)。原 Gram 只在 \((\nu,c)=1\)，目标是实际 \(p\ne p',\lambda\ne\lambda',\gamma\ne\gamma'\) 的有号项。记 \(q,q'\) 为任一排序的 \(u,r\)，\(q\asymp Q_1,q'\asymp Q_2,\ C_0=NV_b,\ J=C_0/P_l,\ \mathscr D=V^3H/B\)，原平方尺度 \(\mathcal E_*=C_0^3R V^2H^2\)。以下从真单位 \(\nu\) 三重不等项，与**只改为所有 \(\nu\)** 的同一个三重不等项，作带误差的精确比较；绝非把原有号掩码按正性放大。

## 1. 两条 \(\nu\) 轴上的全部八个有限容斥组

由于每个 p 项含 \(p\nmid\nu\)，\(\nu=0\) 完全无项；其它两轴 \(q\mid\nu,\ q'\nmid\nu\) 互斥。对每条轴，三重不等是同 p、同 q 有效类、同 \(q'\) 有效类的事件容斥；八个组（含零个事件的正平方）都是先按各自指定的标签分组再取每组平方。用以下统一上界估计这八组，不假定其中任一组可以从完整平方按单调性取得。

固定 p 后以 \((\lambda,\gamma)\mapsto(p\lambda,p\gamma)\) 置换变成无 p 基表。这只用于**固定 p 的范数**，跨 p 的事件始终按原有效类定义。在 \(\nu_q=0\) 处左局部因子 \(S_q(A\lambda\overline{q'},0)=q\,1_{\lambda=0}-1\)。若组不固定 \(\lambda\)，由每个 p 已作的 \(P_q\) 得真和恰缩为 q 倍 \(\lambda=0\) 行（p 筛独立于 \(\lambda\)）；若组固定 \(\lambda\)，拆零行及其余各行，因子分别至多 q 和 1。在指定同 p 的组直接固定 p 后计算范数；在未指定同 p 的组只在正平方中先对 p Cauchy，连 p 合计至多 \(R^2\)。取成固定 p 的正范数后才允许删掉 \(p\nmid\nu\)。

先计非零差。置 \(B_c=P_qP_{q'}\mathcal A_c\) 为基表。需要的完整系数范数与零行范数分别是
\[
 \sum_c\|B_c\|_2^2\ll_* C_0 V^2H^2,\qquad
 \sum_c\|B_c(0,\cdot)\|_2^2
 \ll_* V^2H^2\left(\frac{Q_2^2+\mathscr D/Q_1}{Q_2}
                   +\frac{Q_2^2+\mathscr D}{Q_1Q_2}\right).
\]
第一式是双加性 Parseval，只在模 q、\(q'\) 均非零的 Fourier 坐标保留原表，用 #578 的完整加性范数除以 c；\(\mathscr D\ll C_0^2\)。第二式拆
\(P_{q'}\mathcal A_c(0,\cdot)-(1/q)\sum_\lambda P_{q'}\mathcal A_c(\lambda,\cdot)\)。
在第一项只收 \(q\mid k\ne0\)，固定 q 后 \(|(k/q)/Q|\) 的真孔径除 q，#578 先在 \(q'\) 上用，Parseval 权 \(1/q'\)，再由非零 k 的除数级合计 q；在第二项固定 q 后没有分子限制，原孔径不缩，Parseval 权 \(1/(q^2 q')\) 且至多 \(O(Q_1)\) 个 q。原 I(7) 权及原两层单位条件依旧按固定模式处理。

若不指定 \(\gamma\)（其它局部类），完成 \(\nu/q\bmod q'\) 的正范数，每类帽权 \(O(1)\)（\(J/q\ll q'\)）；Kloosterman 两次加性 Fourier 给 \(\sum_n|\sum_\gamma a_\gamma S_{q'}(\gamma,n)|^2\le(q')^2\sum_\gamma|a_\gamma|^2\)。若指定同 \(\gamma\)，用真 \(\nu_{q'}\ne0\) 上统一 Weil，\(\ll q'\cdot(J/q)\le O((q')^2)\)，得到相同预算。由此非零差八组全部相对
\[
 \ll_* R/Q_1 + R\mathscr D/C_0^2+ R/Q_1^2 .
\]
暂复零差的个 p 基系数为 \(O_*(BVH)\)，中心后因式恰 \((\mathbf1_{\lambda=0}-1/q)(\mathbf1_{\gamma=0}-1/q')\)。第一个因式乘左 Kloosterman，完整和的模或逐类平方和开根都 \(O(q)\)。第二个在 \(\nu_{q'}\ne0\) 的完整和为 −1；逐类平方和也 \(O(1)\)，因为 \(\gamma=0\) 为 −1、其余统一 Weil 且系数 \(1/q'\)。直接数 \(O(J/q)\) 个真 \(\nu\) 后，相对 \(\ll_* RB^2/(Q_2P_l)\)，同样适用八组。两个方向的轴最坏平方指数 −.02934 左右（精确结果见附复验），足够付第一容量。

故先在两轴上对八组逐项有界再有限加减，才可把**这一个**三重不等有号余项改用全 \(\nu\)，附已付误差。这一步不适用于任意其它旧掩码。

## 2. p,p′ 真不等的 Ramanujan–Poisson 式

令 \(P=pp'\)。在每一对 p,p′ 和原有效 λ,γ 标签上，用完整 Kloosterman 逆元变量 \(X,X'\in(\mathbb Z/c\mathbb Z)^\times\)。取 \(s\equiv P(X-X')\pmod c\) 的任一整数代表；\((P,c)=1\) 且 p 与 p′ 不同，所以真实 \(p,p'\nmid\nu\) 等价 \((\nu,P)=1\)。由互反律及每个单位 \(\bmod P\) 的一维 Poisson，
\[
 \sum_{(\nu,P)=1}\eta(\nu/J)e_c(-\nu s\bar P)
   = \frac{J}{P}\sum_{\substack{\delta\in\mathbb Z\\\delta\equiv s\ (c)}}
          c_P(\delta)\widehat\eta\!\left(\frac{J\delta}{Pc}\right).
\]
确切地，互反得 \(e_P(\nu s\bar c)e(-\nu s/(Pc))\)；Poisson 索引 k 给 \(c_P(k+s\bar c)=c_P(kc+s)\)，\(\delta=kc+s\)。真固定 \(\eta\) 是原非负 Schwartz Cauchy 帽。两侧仍是原有效类比较，未施作跨 p 的标签置换。现在只估 \((\delta,c)>1\) 的部分。

## 3. 恰一个 q 整除 \(\delta\)：完整 q 类上的中心收缩

若 \(q\mid\delta,\ q'\nmid\delta\)，原局部逆元变量在模 q 相等，故左局部完整和 \(c_q(A(\lambda-\lambda')\overline{q'})\) 在真实 \(\lambda\ne\lambda'\) 上恰为 −1。对每一对 \(\gamma,\gamma'\)，两个 p 表各自在**完整加性 \(\lambda\bmod q\) 坐标**中心化。于是
\[
 -\sum_{\lambda\ne\lambda'}B_{c,p}(\lambda,\gamma)
                         \overline{B_{c,p'}(\lambda',\gamma')}
   =\sum_\lambda B_{c,p}(\lambda,\gamma)
                         \overline{B_{c,p'}(\lambda,\gamma')}.
\]
这一步在 q 完整坐标发生，不是把不等 r 类丢掉。另一个局部关于 \((\gamma,\gamma')\) 的矩阵来自 \(X-X'=\delta/P\pmod{q'}\) 的**部分置换**（要求两个局部 x 单位），两边各乘一张未归一加性 Fourier 矩阵；因此其 \(\ell^2\) 算子范数 \(\le q'\)。仅保留真实 \(\gamma\ne\gamma'\) 是扣除矩阵对角，其算子范数至多 \(2q'\)（每个对角元绝对值至多原算子范数）。所以经过**两个不等限制**后，配对绝对值至多 \(2q'\|B_{c,p}\|_2\|B_{c,p'}\|_2\)。并非断言任意 entry mask 为收缩。

对非零 \(\delta\) 的这一子集，按 \(c_P(\delta)=\sum_{d\mid(P,\delta)} d\mu(P/d)\) 取绝对值，\(q\) 与 P 互素。用 \(\sum_{m\ne0}(1+|m|/Z)^{-K}\ll_K Z\) 对任意 \(Z>0\)，得
\[
  \frac{J}{P}\sum_{0\ne\delta:\ q\mid\delta}
   |c_P(\delta)\widehat\eta(J\delta/(Pc))|\ll_*c/q.
\]
固定 p 的完整系数范数（包括暂复零差，以投影收缩）\(\sum_c\|B_{c,p}\|_2^2\ll_* C_0 B^2 V^2H^2\)；乘 p,p′ 计数并 Cauchy 后，这个相对 \(\mathcal E_*\) 至多 \(RB^2/Q_1^2\)。对调 q,q′ 给另一条。**没有**新结论在 \(\delta\) 为双单位时成立。

## 4. \(\delta=0\) 与其余 \(c\mid\delta\)

这里两边都是 −1（真实两个有效局部标签不同）；先后在完整 \(\lambda\) 和完整 \(\gamma\) 坐标中心两次，恰保留同 \((\lambda,\gamma)\) 的系数内积，不再出现任何局部维数因子。零位移权 \(Jc_P(0)/P\le J\)，所以单独相对 \(RB^2/(C_0P_l)\)。其余 \(\delta\ne0,\ c\mid\delta\) 的权和照上节取 q=c 给 \(O(1)\)，相同内积预算，支出再除 J。需要区别这个 **p-单位 Poisson 后的 \(\delta=0\)** 与旧未筛 \(\nu\) 的 t=0 或另外一个 Cauchy 的物理 l 对角。

综上，真正 \(\nu\)-单位、三重不等的条件可转为上述**全 \(\nu\) Ramanujan 式中 \((\delta,c)=1\) 的有号余项**，误差已经逐项付；不把 \(\nu\)-单位视作可对有号项单调放大。真 \(\delta\) 单位的 \(|\delta|\lesssim pp' P_l\) 余项仍无所需符号节省。


[有限复验](check_first_box_native_j_delta_nonunit.py) 检查有号容斥、精确中心化和尺度；未形式化。