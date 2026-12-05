# 每个双长除数盒都能删去的一段非零频率

在 [207 式 (5)](207-joint-cancellation-for-the-two-long-divisors.md) 中保留实际的频率长度 \(G\)，并与 [209 式 (2)](209-reduced-denominators-of-the-nonzero-poisson-frequencies.md) 的两列非主特征和比较。沿用 Dirichlet GRH、原偶数 \(A\)、\(k\le A^\zeta,\ T=A/k\) 和原截断。对盒的上端定义
\[
 u=\log_A(2X),\quad v=\log_A(2Y),\quad s=\min(u,v),\quad
 z=\max(u,v),\quad \Delta=z-s .
\]
对任意固定 \(\rho>0,B>0\)，每个盒中
\[
                    0<|\nu|\le A^{s/19-\rho}                       \tag{1}
\]
的带权总和，在各盒内合计再取绝对值，全部为 \(O_{\rho,B}(AL^{-B})\)。原双长除数要求 \(ad>A^{.5175}\)、\(beh>A^{.5081}\)。因而所有非空盒都可以删去 \(0<|\nu|\le A^{.0267}\)。也可在每个二进段内截取任一子区间。正、负频率可分开估计。这里没有按 \(A\) 取平均。

## 尺度接近的两列

取正频或负频的二进段，令 \(g=\log_A G\)，首段取 \(g=0\)。分离实际 Poisson 权时用 209 的 \(t^{-100}/\log t\) 余项。两列的固定阶除数矩界仍为 \(\sqrt X L^{O(1)},\sqrt Y L^{O(1)}\)，频率列为 \(O(\sqrt G)\)。在 207 式 (5) 中只使用 \(G\ll A^\zeta XY/T\) 控制大平移因子，不把 \(G\) 在其余因子内换成上限。除以 \(A\) 后，两个指数分别至多为
\[
  -\tfrac3{20}(z+s)+\tfrac14z+\tfrac{17}{20}g
        =\tfrac{2\Delta-s+17g}{20},\qquad
  -\tfrac18(z+s)+\tfrac18z+g=g-s/8,                               \tag{2}
\]
再加 \(O(\zeta)+o(1)\)。这里用了 \(T\le A\)。因此若 \(2\Delta+17g<s,\ 8g<s\) 有固定余量，整段有幂节省。这一步用 Bettin–Chandee 对一般系数的三线性估计。[Bettin–Chandee，定理 1](https://arxiv.org/pdf/1502.00769#page=2)

## 尺度相差较大的两列

以较短列为模数 \(c\asymp C\)，较长列 \(w\asymp Z\) 放在分子。需要时使用 209 的互反式。对一个频率子区间 \(I\subset[G,2G]\) 和 \((T',c)=1,\ T'=\pm T\)，在单位剩余类上写
\[
 K_I(w)=\sum_{\nu\in I}{\rm e}_c(T'\nu\bar w)
       =\sum_{\chi\bmod c}b_\chi\chi(w).
\]
当 \(2G<c\) 时，把逆元换为单位类，随后把平方和放宽到模 \(c\) 的全部剩余类。加性正交和单位群 Parseval 给
\[
 \sum_\chi |b_\chi|
 \le \sqrt{\varphi(c)}\left(\frac1{\varphi(c)}
              \sum_{w\bmod c}^{*}|K_I(w)|^2\right)^{1/2}
 \ll \sqrt{cG}.                                                    \tag{3}
\]
主系数满足 \(|b_{\chi_0}|\le \varphi(c)^{-1}\sum_{1\le\nu\le2G}(c,\nu)\ll A^{o(1)}G/c\)，因为 \(\sum_{d\mid c,\,d\le2G}\varphi(d)\lfloor2G/d\rfloor\le2G\tau(c)\)。与 (1) 相交的段均有 \(2G<c\)。先用 (3) 与 209 式 (2)，再对模数侧合计。乘回 \(T/(ZC)\) 后，非主部分相对于 \(A\) 的上界是
\[
        A^{O(\zeta)+o(1)}\sqrt{CG/Z}
             =A^{(g-\Delta)/2+O(\zeta)+o(1)}.                      \tag{4}
\]
主部分由 209 式 (5) 的第二项支付。由于 (3)、(4) 对所有子区间一致，矩形部分求和可还原实际光滑权。

现在 \(g\le s/19-\rho+O(1/L)\)。若 \(\Delta>g+\rho\)，用 (4)。若 \(\Delta\le g+\rho\)，则 \(2\Delta+17g\le19g+2\rho\le s-17\rho+O(1/L)\)，且 \(8g<s\) 有固定余量，用 (2)。先定 \(\rho\) 再取足够小的 \(\zeta\)，即得 (1)。例如 \(.5081/19>.02674\)，故 \(.0267\) 可统一使用。

## 传回未覆盖的除数和

先按 [208 的范围 (i)](208-dispersion-with-the-two-actual-mobius-divisors.md) 删去完整矩形，再按 \(d,h\) 的两个固定上端把矩形外部分切成不交的区间盒。其余原权在每盒仍可用 (1)。在剩下的高频区间应用 209 式 (1)，可同时要求
\[
 |\nu|>A^{s/19-\rho},\qquad
 \frac{ad}{(ad,\nu)}> A^{1/2-\lambda},\qquad
 \frac{beh}{(beh,\nu)}> A^{1/2-\lambda},\qquad
 |\nu|\le A^\zeta XY/T .                                          \tag{5}
\]
其中 \(\rho,\lambda>0\) 固定且 \(\lambda<1/2\)。还可直接删去 207 已覆盖的整盒。208 关于带指定素因子子族的两项独立估计也成立。(5) 用的是原两列的特征和。

例如取允许的尺度 \(a,b,e,d,h\) 的指数依次为 \(.0735,.4495,.0585,.80,.36\)。有 \(u=.8735+o(1),v=.868+o(1)\)。\(k=1\) 时自然频率长度约 \(A^{.7415}\)。与 \(ad\,beh\) 互素的该尺度频率满足 (5) 的两个约分要求，207 的第一项也超过目标指数。这说明上述估计仍有未覆盖的参数，不给该盒任何非零下界。完整问题尚缺的是 (5) 内各盒高频项的带符号总和对**每个**例外偶数 \(A\) 为 \(o(A)\)。
