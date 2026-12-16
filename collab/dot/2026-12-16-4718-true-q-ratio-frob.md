# 真 Q 互素 Gram：乘法射线上的远差 Frobenius 支

沿[真 Q 互素 Gram](2026-12-16-4718-true-q-coprime-gram.md)式 (4) 及[近差 Frobenius 稿](2026-12-16-4718-true-q-near-frob.md) §2 的**完全外活跃 \(d=e=1\)**。付款的是该正 Frobenius 平方展开中的一批乘法近射线；这些对可有很大的加性差，也无须标任何共同内素数。一般远对仍开。

## 1. 乘法兼容的同一真样本

沿原符号，\(n=cc'\)，\((c,c')=1\)，每个 \((c,c')\) 核的 \(m\equiv X c'-X' c\bmod n\)；另一份使用 \(m'\) 与 \(\widetilde X,\widetilde X'\)。两个 m 都是 n 的单位，因而非零。唯一写
\[
      m=a\lambda,\qquad m'=b\lambda,\qquad
      a>0,\ b\ne0,\ (a,b)=1,\quad \lambda\in\mathbb Z\setminus\{0\}.
\]
这里 \(\lambda\) 是**带符号**的 \(\pm\gcd(|m|,|m'|)\)（与 m 同号）；\(a,b,\lambda\) 皆为 n 的单位。记 \(J\) 为 \(\max(a,|b|)\) 的 dyadic 尺度。真实兼容条件
\[
         \widetilde X/X\equiv b/a\pmod c,\qquad
         \widetilde X'/X'\equiv b/a\pmod {c'}                     \tag{1}
\]
是两份样本的 CRT 充要条件，因各素轴上共同乘子 \(c'\) 或 \(-c\) 可约。给定这些兼容样本及 \(a,b\)，\(\lambda\) 在模 n 的**一类**中。两 m 的原 Schwartz 帽至少一份将 \(\lambda\) 尺度限为 \(O(n K/J)\)，\(K=S/H\)，所以该 progression 的权面积 \(\ll 1+K/J\)。每个固定非零 \((m,m')\) 的内 \(Q,Q'\) 和各按活跃除数与背景调和权，统一 \(A^{o(1)}\) 次；多项式高度外预先用原 Schwartz 衰减支付。这一步无需要求两份真实 Q 共素因子或重数。

设 \(M_c(z)=\#\{(\widetilde X,X)\in\mathcal X_c^2:\widetilde X/X=z\bmod c\}\)。取[真样本乘法聚合四次矩式 (1)](2026-12-16-4718-native-sample-aggregate-fourth.md)中允许的同一真样本无权帽。乘法正交和 \(\varphi(c)\asymp C\) 给
\[
                          \sum_c\sum_{z\in U_c} M_c(z)^2
                                     \ll_* C N^2 .               \tag{2}
\]
这是乘法而非加性碰撞；真 d 仍不放宽。在原实际有界外权的绝对上界中可以用这个无权计数。

## 2. 本原方向纤维与预算

固定 c 以及一个单位斜率 \(z\bmod c\)。满足 \(b/a\equiv z\bmod c\) 的本原方向 \((a,b)\)，\(a>0\)、\(\max(a,|b|)\ll J\)，共有 \(O(1+J^2/c)\) 个。确证：不同方向的行列式是非零的 c 倍数；在半圆辐角中相邻排序，半径都为 \(O(J)\)，故相邻夹角 \(\gtrsim c/J^2\)，再作总角长度计数。此证明也涵盖 b 为负，且没有要求 c 是素数。

因此在选定的 dyadic J 上，对 c,c′ 作 Cauchy（只在取绝对值之后放开互素条件），兼容样本总数至多
\[
 \sum_{a,b} \sum_{(c,c')=1} M_c(b/a)\,M_{c'}(b/a)
  \ll C\sum_c\sum_{a,b}M_c(b/a)^2
  \ll_* C^2 N^2(1+J^2/C).                                       \tag{3}
\]
采用单位 \((a,c)=1=(b,c)\)；否则对应行没有实际样本。沿用原每对的 \(Y/N\) 系数，(3) 及 \(\lambda\) progression 给该 dyadic J 的 Frobenius 平方**绝对**贡献
\[
                       \ll_* C^2Y^2(1+J^2/C)(1+K/J).             \tag{4}
\]
在 \(1\le J\le\sqrt{CK}\) 上，因 \(K\ll C\)，乘积 \(\ll K\)：展开是 \(1+K/J+J^2/C+KJ/C\)，分别可见。少数边缘常倍/取整不改预算。所有这些 dyadic J 合计 \(\ll_* C^2 Y^2 K\)。继而外两模数 Cauchy 给原充分 \(C^3\) 规格下相对 \(\sqrt{SH}/N\le A^{-.0044195}\)（Y 帽幂及对数取足够小），与 \(.003989\) 差 .0004305。

这是对 \(\max(|m|,|m'|)/\gcd(|m|,|m'|)\lesssim\sqrt{CK}\) 的确定支付；可以限制到任何想隔开的**原物理**远差区间，因为 (4) 是绝对值界。若与整数近差、循环近差同用，只在同一 Frobenius 展开里按交叠绝对界去项。备用角近是不同扩张，不能据此直接合并。\(J>\sqrt{CK}\) 的真正通用远对仍待有号估计。见[有限倍率、方向纤维与端点检查](check_4718_true_q_ratio_frob.py)。

