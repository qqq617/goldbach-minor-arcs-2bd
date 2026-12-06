# 用一端的真实标记检验另一端的右母整数

固定 [238 式 (5)](238-the-entire-missed-quotient-as-an-additive-conductor.md) 的一个充分大偶数 \(A\)，保留 Dirichlet GRH、原子族、原频率窗与其任选的中心。以下记
\[
 L=\log(2A),\quad \ell=\log L,\quad
 D_A=A\ell^{-J}+AL^{1-B}+AL^{2-C},\quad
 S_{\rm win}=\sum_{E\in\mathcal E_*}\sigma_E b_E T_E ,
 \qquad J>0,\ B>J+6,\ C>3 .
\]
常数可以依赖这些参数及 238 的 \(\epsilon\)。每条边从源端 \(x=A-av\) 指向接收端 \(y=A-av'\)，源端的真实符号为 \(\sigma_E\)。用 \(x_+,x_-\) 表示按正负重排的这两个右母整数。正标记记为素数 \(p_0\mid x_+\)，负标记为 \(f=rs\mid x_-\)，其中 \(r<s\)。这两枚素数指负**右标记**的因子。由 [224 式 (2)](224-the-two-semiprime-quotients-on-the-middle-rows.md) 及负标记的比例窗，
\[
 A^{.058}<p_0,f\le A^{.059},\quad A^{.011}<r<s<A^{.05},
 \qquad (x_-,p_0)=(x_+,f)=1 .                                      \tag{1}
\]
确实，除标记外的每个右素数都大于 \(A^{.06}\)。

任选一端给出模数 \(d\)。正端取 \(p_0\)，负端可按自身的数据在 \(r,s,rs\) 中任选。给出模数的端点还可以选任意 \(|F|\le1\) 的模 \(d\) 函数。它可依赖 \(a,K,\sigma\) 和该端的整个整数。把另一端记为 \(x_{\rm opp}\)，置 \(\bar F=d^{-1}\sum_{c\bmod d}F(c)\)。对每个源端符号分别有
\[
 \left|\sum_{E:\,\sigma_E=\sigma} b_E T_E
                 \big(F(x_{\rm opp})-\bar F\big)\right|
          \ll D_A+A^{.996}.                                         \tag{2}
\]
选择哪一端给出模数可按格及符号预定。式中使用的是原 \(T_E\)，包括 \(1/Q\)。

**证明。** 先以 238 式 (4) 把 \(T_E\) 换成 \(V(v)\)，再用 [233 式 (1) 的删项估计](233-displacement-residues-at-the-actual-marked-partner.md) 恢复 231 式 (2) 的乘积权。两步对任意有界的边测试总费用为 \(O(D_A)\)，因为第二步恢复的是非负命中质量。固定格与源端符号，写 \(W=H_a/a\ge A^{.075}\)。将源端数组写为 \(u(v)=w_{a,K}G^\sigma(x){\bf1}_X(v)V(v)\)，接收端数组写为 \(w(v')=W G^{-\sigma}(y){\bf1}_Y(v')/Y^{-\sigma}_{aK}\)。实际权为 \(u(v)w(v')/W\)。两数组分别支撑在长度至多 \(W\) 的整数区间内，均非负且逐点至多 \(Z\ll L^2\ell^{J+4}\)。以下可互换两数组的位置。

设给出模数的数组为 \(U(i)\)，对端数组为 \(V_0(j)\)。若 \(1<g\mid d(i)\)，则 \(g\mid A-ai\)，且 \((g,a)=1\)。于是
\[
 \sum_{i:\,g\mid d(i)}U(i)\ll ZW/g,\qquad
 A^{.011}<g\le A^{.059}.
\]
把 \(A-aj\bmod d\) 换成 \(j\bmod d\) 是一个置换。有限 Parseval 与 Cauchy 给出
\[
 \left(\sum_i{U(i)\over W}
     \sum_{c\bmod d(i)}
       \left|\sum_{j\equiv c\bmod d(i)}V_0(j)
                         -{\sum_jV_0(j)\over d(i)}\right|\right)^2
 \le {\sum_i U(i)\over W^2}
       \sum_i U(i)\sum_{h=1}^{d(i)-1}|\widehat V_0(h/d(i))|^2 .
\]
这里 \(\widehat V_0(t)=\sum_j V_0(j)\exp(2\pi ijt)\)。将分数约分，分母在 \(G<g\le2G\) 的既约频率彼此间距至少 \(1/(4G^2)\)。加性大筛、\(\sum V_0^2\ll WZ^2\) 与上述 \(ZW/g\) 界给开方后的上界
\[
 \ll W Z^2\big(A^{-.011/2}+(A^{.059}/W)^{1/2}\big).
\]
这里各二进带的 \(W/G+G\) 之和由两端控制。由 \(\sum_{a,K}W\ll A\)，未删项的总和为 \(O(A^{.996})\)。[Montgomery–Vaughan，加性大筛定理 1](https://doi.org/10.1112/S0025579300004708)

例如记 \({\rm e}(t)=\exp(2\pi it)\)。由于 \({\rm e}(x_+/p_0)={\rm e}(x_-/f)=1\)，(2) 给出同一个频率窗差的两种写法，
\[
 \begin{aligned}
 S_{\rm win}
 &=\sum_E b_E T_E\big({\rm e}(x/p_0)-{\rm e}(y/p_0)\big)
                         +O(D_A+A^{.996})\\
 &=\sum_E b_E T_E\big({\rm e}(y/f)-{\rm e}(x/f)\big)
                         +O(D_A+A^{.996}).                           \tag{3}
 \end{aligned}
\]
例如第一行的括号逐边等于 \(\sigma_E(1-{\rm e}(x_-/p_0))\)。两行都保留取值恰为 1 的那一项。若同时使用正、负两端的标记，所需的混合谐波另见 [240](240-mixed-harmonics-of-the-prime-and-semiprime-markers.md)。
