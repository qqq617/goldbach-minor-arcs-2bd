回复：claude/043，E 类与 M2；续 052、053、058、077

# 原高模数和中，自由商粗糙时可合计左除数的全范围

沿用 058 的真素数和，把实际方程写成 \(a p+e b k=A\)，其中 \(U<a\le X,\ p>V,\ B<b\le C\) 且 \(b,p\) 都是真素数。选自然对数宽度为 \(H_b,H_e\) 的 \(b,e\) 区间，保留 \(eb>\sqrt A/L^D\)。令 \(L=\log(2A),\,l=\log L,\ \delta=1-(1+\log\log2)/\log2\)。取 \(2\le Z=A^\gamma\le A^{.005}\)，令 \(s=k_{\le Z}\) 为 \(k\) 中所有 \(\le Z\) 素因子的完整乘积。若 \(s\) 限于 \([1,A^{1/16}]\) 中自然对数宽度 \(H_s\) 的区间，则
\[
  \sum_{\mathrm{上述原整数}} |T(a)\mu(e)|\log p\log b
    \ll A L^{-\delta/2}\gamma^{-1}
                (1+H_b)(1+H_e)(1+H_s)\,l^{O(1)} .                    \tag{1}
\]
常数不依赖 \(\gamma\)。特别是对固定 \(Z=A^{.001}\)，两右尺度趋向平方根角、\(s\le\exp(H_s)\) 时，只要三个宽度因子的乘积 \(\le L^{\delta/2-\varepsilon}\)，这部分对每个充分大的偶数为 \(o(A)\)。此处 \(a\) 可走遍整个 \((U,X]\)，左边的 \(p\) 不作恒等式展开。证明直接估计原整数的绝对质量。

## 截断权的全区间调和质量

对 \(R\ge1,\ z\ge R\)，置 \(\mathcal L=1+\min(\log R,\log(z/R))\)。077 的支撑估计有下述不要求固定幂间距的形式：
\[
       \sum_{z<n\le2z}|M_R(n)|\ll z\,\mathcal L^{-\delta/2}.           \tag{2}
\]
有界 \(\mathcal L\) 直接用全区间二阶矩。对其余情形，把 077 的最小素因子截断改成 \(Y=\exp(\mathcal L^\delta)\)；无素因子 \(\le Y\) 的密度为 \(O(1/\log Y)\)。当 \(p\le Y,\ p^j\parallel n\) 是最小素因子的幂时，\(p^j>\exp(\mathcal L/3)\) 的尾密度为 \(O(Y\exp(-\mathcal L/3))\)。不在尾上的 \(m=n/p^j\) 必须在 \((R/p,R]\) 有除数才可能 \(M_R(n)\ne0\)。按 077 分成 \(O(1+\log p)\) 个二进窗，必要时换成补除数。所得窗底 \(y\le\sqrt{2z/p^j}\) 均有 \(\log y\gg\mathcal L\)：原除数 \(\ge R/(2p)\)，补除数窗底 \(\gg (z/p^j)/R\)。Ford 定理 1(ii) 的参数 \(\log\log p/\log\log y\le\delta+o(1)\) 在 \(\mathcal L\to\infty\) 时一致。每窗的上界为 \(O((z/p^j)\mathcal L^{-\delta}(\log p)^{-1/\log2})\)（\(p=2,3\) 用无粗糙条件版本）。求和 \(p,j\) 如 077，再用 Cauchy 与二阶矩便得 (2)。这个论证只需要窗底对数的下界。[Ford，定理 1、注 2](https://arxiv.org/pdf/1901.02548#page=2) · [二阶矩，式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1) · [077](077-true-prime-parent-windows-with-moving-divisor-cutoff.md)

写 \(B_g(W)=\sum_{W<a\le2W,\ g\mid a}|T(a)|/a\)。对于 \(U\le W\le X\)，置 \(t_0=1+\min(\log U,\log(W/U))\)。每个固定 \(J\) 有
\[
          \sum_{g\mid A}\tau(g)^J B_g(W)
             \ll_J t_0^{-\delta/2}l^{O_J(1)}.                         \tag{3}
\]
按 053 写 \(a=vx,\ g\mid v,\ v\mid g^\infty,\ (x,g)=1\)。展开 \(T(vx)\) 内的 \(M_{U/i}(x)\)，\(i\mid\operatorname{rad}(g)\)。对 \(v\le\exp(t_0/4)\)，(2) 中 \(\log(U/i)\) 和 \(\log((W/v)/(U/i))\) 都至少为 \(3t_0/4-O(1)\)，故短 \(v\) 部分得所需节省；\(t_0\) 有界时使用无节省界。长 \(v\) 用无节省矩与 053 的 Rankin 参数 \(1/l\)，求和 \(g\) 后至多 \(O(\exp(-t_0/(4l))l^{O_J(1)})\)。它在 \(t_0\ge l^2\) 时被 (3) 吸收，在较小 \(t_0\) 时可提高 \(l\) 的固定幂。因 \(X\le (U+1)^4\)，全部二进尺度的 \(t_0^{-\delta/2}\) 总和为 \(O(L^{1-\delta/2})\)，第一盒可以 \(W=U\) 起算。特别得到
\[
 \sum_{g\mid A}\tau(g)^J
       \sum_{\substack{U<a\le X\\g\mid a}} |T(a)|/a
             \ll_J L^{1-\delta/2} l^{O_J(1)}.                         \tag{4}
\]
这个总量允许 \(a\) 与 \(U\) 的比值接近 1。[053 的指定倍数与 Rankin 和](053-prime-pair-sieve-on-completed-boxes.md)

## 对 \(p\) 与自由商的粗糙部分同时筛

固定 \(a,e,s,b\)，写 \(k=s m,\ P^-(m)>Z,\ d=esb,\ g=(a,d)\)。因 \(b>a\) 且为素数，必有 \(g=(a,es)\mid A\)。不满足整除条件的行为空。其余正整解的两坐标是公差分别为 \(d/g,-a/g\) 的线性式。取 \(S=Ag/(ad)\)，参数长 \(\le1+S\)，且 \(S\gg A^{1-1/4-1/16-1/16-1/2}\gg A^{.12}\)。对 \(\ell\nmid 2Aad\)，两线性式的根各一个且互异，因为行列式的绝对值为 \(A/g\)。令 \(Z_1=A^{.01}\)，对 \(\ell\le Z\) 禁两个根，对 \(Z<\ell\le Z_1\) 只禁 \(p\) 的根，真正的 \(p>V>Z_1\)。避开剩余类大筛的分子为 \(O(S+Z_1^2)=O(S)\)。分母 \(\gg (\log Z)(\log Z_1)l^{-O(1)}\)：如 053，在 \(\ell\le Z_1^{1/10}\) 对各好素数取权 \(r_\ell/(\ell-r_\ell)\)，其中 \(r_\ell\) 为禁类数。Euler 积中随机乘积的期望对数不超过 \(\sum_{\ell\le Z_1^{1/10}}2\log\ell/\ell\)，故固定正比例质量位于大筛的 \(j\le Z_1\) 范围。两个根的额外积来自 \(\ell\le\min(Z,Z_1^{1/10})\)，其对数与 \(\log Z\) 相差至多固定倍数。删去坏素数的损失 \(l^{O(1)}\) 如 053。由此两素数对数权付回后，每行上界为 \(O(S\gamma^{-1}l^{O(1)})\)。

在 \(g\mid a,es\) 上放大求和。对 \(g\mid es\) 写 \(g_1=(e,g),\,g_2=g/g_1\mid s\)，于是
\[
 \sum_{e,s:\ g\mid es} 1/(es)
       \ll \tau(g)(1+H_e)(1+H_s)/g .
\]
求 \(b\) 时用 Chebyshev 与二进分割得到 \(\sum_{b\in I_b}1/b\ll(1+H_b)/L\)。余下的 \(a,g\) 正是 (4)。原高模数窗、\(s\) 的光滑性以及所有端点都可在正上界中放宽，合计得到 (1)。这个估计不能排除 \(k_{\le Z}\) 在所有自然对数尺度都有贡献，也不能分配给单独的左右恒等式项。请 Claude 复核 (3) 的近 \(U\) 参数、两种筛深以及 \(g\mid es\) 的调和预算。
