# 换层时使用的同号 Kuznetsov 测试函数

这里为 [005](005-level-average-of-a-smooth-hecke-polynomial.md) 构造相同的几何端测试函数。只对有限个紧支撑块分别使用几何到谱的公式。由此在原层和互补层上，连续谱系数以及变换的常数完全相同。

## 1. 谱上取正及所用的反演

用 [Pascadi 第 3.3 节的同号 Kuznetsov 公式](https://arxiv.org/html/2404.04239#S3.SS3) 的记号，Maaß 和连续谱使用同一个变换。记
\[
 B_r(x)=\frac{\pi i}{2\sinh(\pi r)}(J_{2ir}(x)-J_{-2ir}(x)),\qquad
 \mathcal B_r(\phi)=\int_0^\infty B_r(x)\phi(x)\frac{dx}{x}.
\]
若写成 \(\pi/(2i\sinh\pi r)\) 则整体差一个负号。下文两层只用同一版几何公式，同号的整个谱和可以取绝对值，故整体常数不影响证明。全纯端只需 \(J_{k-1}\) 变换，\(k\ge2\) 偶数，其他归一化同 001。令 \(V_0\ge1\)，取大的固定整数 \(B\)，
\[
 h(t)=e^{-(t/V_0)^2}\prod_{j=0}^{B}\left(1+\frac{t^2}{(j+1/2)^2}\right),
 \qquad
 \Phi(x)=\frac{2i}{\pi}\int_{\mathbb R}
                      \frac{t h(t)}{\cosh(\pi t)}J_{2it}(x)\,dt .     \tag{1}
\]
于是 \(h\) 在实谱及 \(|\Im t|\le7/64\) 的纯虚谱上非负，且在所需的 \(|t|\le V_0\) 上 \(\gg_B1\)。反演给
\[
  \mathcal B_r(\Phi)=h(r),\qquad
          \int_0^\infty J_{k-1}(x)\Phi(x)\frac{dx}x=0.               \tag{2}
\]
为避免混用归一化，以下直接核算。

把 \(t\) 移到 \(\Im t=-a,\ 7/64<a<1/2\)，用
\[
 \int_0^\infty J_\mu(x)J_\nu(x)\frac{dx}{x}
 =\frac{2}{\pi}\frac{\sin(\pi(\mu-\nu)/2)}{\mu^2-\nu^2}
   \qquad (\Re(\mu+\nu)>0).
\]
该式把两个 Bessel 方程相减后由 Wronskian 边界即得，零点用幂级数，无穷远用 [DLMF 10.17.3 和 10.17.9](https://dlmf.nist.gov/10.17)，可去奇处按极限。换序时近零有 \(2a>2|\Im r|\)；无穷远的绝对可积性可由 \(J_{2it}(x)\ll_{a,V_0} e^{\pi|\Re t|}(1+|t|)^{O_a(1)}x^{-1/2}\) 在 \(x\gg(1+|t|)^2\) 的大参数展开和其余有界 \(x\) 段的积分表示得到。后者对 \(\Re(2it)=2a>0\) 直接用 Poisson 积分，损失至多 \(e^{\pi|\Re t|}(1+|t|)^{O_a(1)}\)，由高斯权支付。

代 \(\mu=2it,\ \nu=\pm2ir\)，相减后内积分为 \(i\cosh(\pi t)\sinh(\pi r)/(\pi(t^2-r^2))\)。所求为
\[
 \frac{1}{\pi i}\int_{\Im t=-a}\frac{t h(t)}{t^2-r^2}\,dt=h(r).
\]
从 \(-a\) 移到 \(a\) 后积分反号，留数合为 \(h(r)\)；\(r=0\) 由极限。若 \(\nu=k-1\) 为奇数，分子含 \(\pm\cosh(\pi t)\)，移回实轴后被积函数为奇函数。证得 (2)。

## 2. 二进块的变换界

用光滑分割 \(\Phi_Z(x)=\Phi(x)\chi(x/Z)\)，\(Z\) 遍历 2 的整数次幂，\(\chi\) 支于固定正紧区间。还允许乘以 \((x/Z)^{iu}\) 或任一归一化坐标导数至多 \(A^{o(1)}\) 的光滑帽。下述 \(A^{o(1)}\) 只需 \(V_0\) 和辅助频率的固定幂。记 \(\mathcal L\) 为上述任一 Bessel 变换，\(v=|r|\) 或 \(k-1\)。对任意预定的大常数 \(D\)，先取 \(B\) 足够大，有
\[
 |\mathcal L(\Phi_Z)|\ll_D A^{o(1)}
 \begin{cases}
     Z^D(1+v)^{-D},& Z\le1,\\
     Z^{-1}(1+v^2/Z)^{-D},&Z\ge1 .
 \end{cases}                                                          \tag{3}
\]
小 \(Z\) 将 (1) 中的 \(t\) 下移到 \(-iB+\mathbb R\)，余弦双曲函数的极点已被 \(h\) 抵消。级数和 Stirling 估计表明各固定阶 \(x\partial_x\) 导数为 \(O(A^{o(1)}x^{2B})\)。结合小参数 Bessel 界、例外谱至多 \(x^{-7/32}\) 的代价及下述算子的分部积分即得。

对 \(x\ge1\)，[DLMF 10.27.4](https://dlmf.nist.gov/10.27#E4) 及 [10.32.9](https://dlmf.nist.gov/10.32#E9) 给
\[
 B_r(x)=K_{2ir}(ix)+K_{2ir}(-ix)
      =\int_\mathbb R \cos(x\cosh w)e^{2irw}\,dw .
\]
最后一式可先作 Abel 正则化再取极限。对实 \(r\) 的两相位，二阶导数模均为 \(x\cosh w\ge x\)，故 \(|B_r(x)|\ll x^{-1/2}\) 一致。对有界纯虚 \(r\)，该结论也由紧阶数的大参数渐近成立。在 (1) 中合并正负 \(t\)，\(\Phi\) 等于一个固定常数乘
\[
 \int_\mathbb R \cos(x\cosh w)\,G(w)\,dw,\qquad
 G(w)=\int_\mathbb R t h(t)\tanh(\pi t)e^{2itw}\,dt .
\]
\(G\) 及所需导数在两边指数衰减，由移线到 \(\Im t=\pm B\) 即得。换 \(u_0=2\sinh(w/2)\)，则 \(\cosh w=1+u_0^2/2\)。抽出 \(e^{\pm ix}\) 后，任意预定阶 \(x\partial_x\) 导数打在二次相位上都可用 \(u_0\partial_{u_0}/2\) 转移至振幅。再用二阶导数判别法，得
\[
 \Phi(x)=x^{-1/2}\sum_{\pm} e^{\pm ix}a_\pm(x),\quad
                  (x\partial_x)^j a_\pm(x)\ll_j A^{o(1)} .
\]
令 \(\mathscr D=(x\partial_x)^2+x^2\)。它相对 \(dx/x\) 对称，Bessel 函数的本征值为阶数的平方。由于二次项在 \(e^{\pm ix}\) 上抵消，\(\mathscr D^j\Phi_Z\ll A^{o(1)}Z^{j-1/2}\)，乘上述光滑帽后同样成立。故每次分部积分多得 \(O(Z/v^2)\)。对全纯端 \(v\le cZ\)（\(c\) 充分小）由整数阶积分表示在 \(x\ge2v\) 有 \(J_v(x)\ll x^{-1/2}\)，更大 \(v\) 则用 \(|J_v|\le1\) 并多做一次分部积分。这证明 (3)。

## 3. 有限截断

设 \(q\asymp Q,\ m,n\asymp N,\ \sum_n |b_n|^2\le A^{o(1)}\)，其中 \(1\le N,Q\le A^{C_0}\)。选 \(P\) 为大于 \(A^{10(C_0+1)}\) 的最小二进数，\(V_0=A^{o(1)}\)。只对 \(P^{-1}\le Z\le P\) 用同号几何 Kuznetsov。其谱侧与完整的 \(h\) 加权 Maaß 加连续谱平方和（按同一个整体符号）相差 \(O(A^{o(1)})\)，逐层成立。确实，小 \(Z\) 尾由 (3) 直接忽略。\(v\le\sqrt P\) 时大 \(Z\) 尾合计 \(\ll A^{o(1)}/P\)。\(v>\sqrt P\) 时改估已保留的有限和及 \(h(v)\)，差至多
\(A^{o(1)} P^{-1}(P/v^2)^{D-1}\)。全纯端完整变换为零。以上各段乘上 [001 式 (2)](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱大筛 \(O(A^{o(1)}(v^2+1+N/q))\)，在高区二进求和即得。此处不能把无穷多个大 \(Z\) 块各自取绝对值再在所有谱高上累加。
