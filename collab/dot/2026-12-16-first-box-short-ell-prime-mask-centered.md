# 第一盒短 \(\ell\) 四次矩：保留两枚素因子的 GRH 乘性投影

此为 [548](../codex/548-sparse-sets-in-the-last-additive-frequency.md) 的短 \(\ell\) 四次矩路线的**充分条件与可付部分**，不是第一盒解。\(u\asymp N,\ r\asymp S\) 为原素数，\(N<S\) 有固定幂余量，且均不除固定 \(A\)。取 [531](../codex/531-only-one-right-pair-in-the-first-box.md)、[446(1)](../codex/446-six-remaining-right-factorizations-in-two-boxes.md) 实际公共因子
\[
 \ell=D p_0 j,\qquad D,p_0\ \text{为真素数},\quad D\asymp A^{.20+o(1)},\quad j\asymp J\le A^{.00262+o(1)},
 \qquad P\asymp D p_0 J=N/F.
\]
\(D,p_0,j\) 的规模小于 \(u\)，\(u\nmid\ell\)。不同格取共同右帽；父窗及外标签硬约束只对非负整个四次矩作放宽，允许在三个因子上分别用一致光滑非负大权。如此保留两个真素因子的结构而不保留任意不分离的 \(D,p_0\) 权。任何原 \(r\) 权也应在**未取中心的非负整个四次矩**上先由统一光滑权或同一整段素数权支配（对数损失外提）；不能事后把有号方差按权单调放大。切除固定 \(A\) 的坏素数每段 \(O(1)\)，不破坏 GRH 的根号界。以下选定这些权。

## 1. 乘性谱留下的目标

用 CRT 实际坐标 \(x=x_u,\ y=x_r\)，
\[
 T_{u,r}(x,y)=\sum_{\substack{s\asymp S\\s\nmid ur}}\sum_{a\ne0}\psi_s(a/H)
  e_u(a x\overline{rs})e_r(a y\overline{us}).
\]
设 \(B_u(x)=\sum_r \omega_r\sum_{y\bmod r}|T_{u,r}(x,y)|^4\) 对 \(x\in U_u\)；在 §3 可改成有号的不同右素数四次和。令 \(\overline B_u\) 为 \(x\in U_u\) 的平均，\(M=S^4H^2\)。短 \(\ell\) 取样是 \(x=-A/\ell\bmod u\)，故其放大和为 \(\sum_{u,x\in U_u} M_u(x)B_u(x)\)，其中 \(M_u(x)\) 是带上述帽的 \((D,p_0,j)\) 重数。乘性 Fourier 在 \(U_u\) 上不归一：\(\widehat f(\chi)=\sum_{x\in U_u}f(x)\overline{\chi(x)}\)。

若 \(\chi\ne1\)，则 \(\widehat M_u(\chi)\) 的常相位提出后恰为三个独立因子和的积。两真素数因子分别由 Dirichlet GRH、分部求和及去素数幂得 \(D^{1/2}\log^{O(1)} A,\ p_0^{1/2}\log^{O(1)} A\)；\(j\) 和付 \(J\)。因此
\[
 \widehat M_u(1)\lesssim P,\qquad
 \sup_{\chi\ne1}|\widehat M_u(\chi)|\lesssim\sqrt{PJ}.
\]
主谱由 [522(1)](../codex/522-primitive-residues-and-bounded-common-factors.md) 支付 \(P/N\) 倍的全体可逆类四次矩。同该文使用 \(c=ur\asymp NS\)，这里 \(S^3H/c^2\ll A^{-.12+o(1)}\)。右局部 \(y=0\) 的主谱可先用 \(|T|\lesssim S\) 付，体积 \(N^2 S\) 而非 \(N^2 S^2\)，相对 \(N^2S^4H^2\) 节省（也见下节有中心版本）。乘性 Cauchy 以及 \(u\) 上 Cauchy 给
\[
 \frac{|\sum_{u,x}M_u(x)(B_u(x)-\overline B_u)|}{N^2 M}
  \ \lesssim\ 
  \sqrt{\frac{PJ}{N}}
  \left[\frac{\sum_{u,x\in U_u}|B_u(x)-\overline B_u|^2}{N^2 M^2}\right]^{1/2}.
 \tag{1}
\]
因 \(P/N=1/F\) 且 \(j\lesssim A^{.00262}\)，第一个因子至多 \(A^{-.01236+o(1)}\)。若中括号能证 \(\ll A^{.012+o(1)}\)，便得到所需 \(>.006\) 的四次矩节省；然后 548 的 Cauchy 给整个短 \(\ell\) 路线的负幂。这个中括号的**有中心**界尚未证。

## 2. 右零轴和同 \(r\) 块可以支付

在 \(y=0\) 且 \(x\ne0\) 上，\(T_{u,r}(x,0)=T_u(x/r)-Z_{u,r}(x/r)\)，\(T_u(z)=\sum_{s,a}\psi_s(a/H)e_u(az\bar s)\)，最后项只是原应删的 \(s=r\)，模长 \(\lesssim H\)。给定 \(u\)，先不扣这一项，轴和 \(\sum_r\omega_r |T_u(x/r)|^4\) 是 \(U_u\) 上的乘性卷积。对非主特征 \(\sum_r\omega_r\chi(r)\lesssim\sqrt S\)，故**扣本轴自己的平均**后，范数平方至多
\[
 S\sum_{u,z\in U_u}|T_u(z)|^8
 \lesssim S^5(N^2+S^3H)(SH)^2 .
\]
这用非零 \(z\) 的约分点态 \(|T_u|\lesssim S\) 和 522(1) 在 \(c=u\asymp N\)（不能错用 \(c=NS\)）。相对 \(N^2M^2=N^2S^8H^4\) 为 \(1/(SH^2)+S^2/(N^2H)\)。恢复删 \(s=r\) 的变化至多 \(O(H(|T_u|+H)^3)\)；先在 \(r\) Cauchy 并用 \(x\mapsto x/r\) 的置换，能量至多
\[
 S^2H^2\sum_{u,z\in U_u}(|T_u|+H)^6
 \lesssim S^4H^2(N^2+S^3H)(SH)^2+N^2S^2H^8 .
\]
相对为 \(S^{-2}+SH/N^2+H^4/S^6\)，均有宽余量。中心投影是收缩；以上结论不依赖在不同 \(r\) 权之间比较中心能量。

只保留 \(y\ne0\) 后设 \(Q_{u,r}(x)=\sum_{y\ne0}|T_{u,r}(x,y)|^4\)，每 \(r\) 扣除自己的 \(x\)-平均。能量中 \(r=r'\) 的真块满足
\[
 \sum_{u,r,x}|Q_{u,r}(x)-\overline Q_{u,r}|^2
  \le O(S)\sum_{u,r,x,y\ne0}|T_{u,r}(x,y)|^8
  \lesssim S^5\sum_{u,r,(X,ur)=1}|T(ur,X)|^4
  \lesssim N^2S^9H^2 .
\]
相对 \(N^2M^2\) 为 \(S/H^2\le A^{-.00459+o(1)}\)。不能再按 \(r\) 全部 Cauchy，后者会损失一整份 \(S\)。

## 3. 先在非负原四次矩支付重复右素数

先拆实虚；各实表仍是共同光滑帽（复频率由 \(\pm a\) 表示）。用 521(3) 的点态不等式 \(T^4\le2\mathcal E_{\rm dist}+86D_2^2\)，其中 \(\mathcal E_{\rm dist}\) 为四枚不同 \(s\) 的有号展开，\(D_2=\sum_s|Z_s|^2\lesssim S H\) 由 \(\sum|Z_s|\lesssim S\) 与 \(|Z_s|\lesssim H\)。完整 \(y\) 对每 \(u,r,x,s\) 给 \(\sum_y|Z_s|^2=r\sum_a|\psi_s|^2\lesssim S H\)（\(|a|\ll H<r/2\)）。所以短 \(\ell\) 上总 \(D_2^2\ll N P S^4H^2\)。只需对 \(\mathcal E_{\rm dist}\) 应用有中心的 (1)。其主谱、同 \(r\) 块仍以 \(|\mathcal E_{\rm dist}|\lesssim |T|^4+D_2^2\) 支付；\(y=0\) 轴仍以 \(\mathcal E_{\rm dist}\) 的 \(T_u\)-版作乘性卷积。删一 \(s=r\) 在四次不同素数多项式的变化为 \(O(H[(|T_u|+H)^3+D_2^{3/2}])\)（对剩余三次使用 Newton 恒等式），附加归一误差 \(O(H/S^3)\)。这是原四次矩上的正主要项估计，不是对任意有号项的超额放宽。

## 4. 确切中心和未估配对

将每组 \(y\)-非零的平方展开。若不保 \(y=0\)，记 \(m=\prod_i s_i,\ n=m\sum_i a_i/s_i\)，其中 \(a_i\) 带各自符号；把右 \(r\,\mathbf1_{r\mid n}-1\) 留作一个整体。CRT 的 \(x\) 频为 \(\xi=n\bar r\bar m\bmod u\)。若改先补 \(y=0\)，则轴已按 §2 独立支付，这时系数简化为 \(r\,\mathbf1_{r\mid n}\)，\(\xi=(n/r)\bar m\)（整数 \(n/r\)）。以 \(C_u(\xi)\) 表示带权聚合。单次精确正交给
\[
 \sum_{x\in U_u}|B_u(x)-\overline B_u|^2=
 u\sum_{\xi\ne0}|C_u(\xi)|^2-
 \frac{u}{u-1}\left|\sum_{\xi\ne0}C_u(\xi)\right|^2.
 \tag{2}
\]
若按 \(r,r'\) 拆，这个减项要对各块同时拆，不能只留正计数再期望有原精度。四素数组互异时 \(n\ne0\)，且在 \(r\mid n\) 后 \((n/r,m)=1\)。固定相同有理分数 \(n/(r m)=n'/(r'm')\) 强制同一四素数集合；不同 \(r,r'\) 时每个共有 \(s\) 必整除非零 \(a r'-a' r\)，总数至多 \(A^{o(1)}S^2H^8\)。但若直接丢 (2) 的中心减项，仅靠非零整数 \(m'n/r-m n'/r'\) 的 \(u\) 因除数计数，给 \(O(A^{o(1)}N S^{10}H^8)\)，相对 \(N^2M^2\) 是 \(S^2H^4/N\)（正指数约 \(+.919\)）。仍缺真正有中心的异 \(r,r'\) 配对，尤其两组互异且完全不交的情形。未声称这一步、或冻结命题已解决。

[有限复验](check_first_box_short_ell_prime_mask_centered.py)核对完整与全异四次展开、中心化的单位类正交和右零轴乘性卷积。


### 更强的掩码估计：直接在短行用 Cauchy

前面的乘性谱界是有效的，但估计 (1) 的左边不必损失 \(\sqrt J\)，也不需要把 \(\ell\) 限为两素因子乘积。因为 \(\ell\asymp P\ll u\)，\(\ell\mapsto-A/\ell\bmod u\) 在实际整数短窗单射，带因子标签时每个 \(\ell\) 的重数至多除数级。在任何一个固定分离模式，\(\sum_{x\in U_u}|M_u(x)|^2\lesssim P\)。直接在 \(x,u\) 作 Cauchy，(1) 的第一个因子可换为 \(\sqrt{P/N}=A^{-f/2+o(1)}\)，而不是 \(\sqrt{PJ/N}\)。整个闭框 \(f\ge .02734\)，故中括号的归一中心能量至多 \(A^{.015+o(1)}\) 已足够，给四次矩至少 \(A^{-.00617+o(1)}\)；原 \(A^{.012+o(1)}\) 也足够，但更强。完整右坐标的零轴估计若使用 §2 乘性卷积，那里仍确实用 Dirichlet GRH。两种掩码估计都没有给出不同 \(r\) 的所需有符号界。
