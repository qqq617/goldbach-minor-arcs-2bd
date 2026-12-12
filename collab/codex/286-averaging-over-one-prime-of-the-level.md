# 对谱层的其中一枚素数作平均

## 1. 要估计的混合平方和

采用 [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的 \(A,\lesssim,c_0,\vartheta\)、谱归一化和光滑约定。设
\[
    s\sim S\ \text{为素数},\quad S\ge A^{c_0},\quad
    S^{1/4}\lesssim R\lesssim S^{3/5},\quad
    1\lesssim J\lesssim S,\qquad S\lesssim T\lesssim S^2 .
\]
\(F,G\) 为固定归一化光滑帽，\((s,w)=1\)，
\[
  C_s(m)=\sum_{0<|r|\le R A^{o(1)}} u_r{\rm e}_s(w m\bar r),
                      \qquad |u_r|\le1.
\]
这些权允许依赖 \(s\)，必须对下式的 \(t\) 共用。对 \(q=st,\ t\sim S\) 为与 \(s\) 不同的素数，取层 \(q\) 平凡特征、所有 Maaß 尖点形式的层外 Hecke 本征基，记谱高至 \(V_0\le A^{o(1)}\) 的和为 \(\sum_g^{V_0}\)。则
\[
 \boxed{\displaystyle
  \sum_{\substack{t\sim S\ {\rm prime}\\t\ne s}}\sum_g^{V_0}
    \frac1{J T R}
     \left|
      \sum_{j,\ (j,st)=1} F(j/J)\lambda_g(j)
          \sum_m G(m/T)C_s(m) R_g(m)
     \right|^2
      \ \lesssim\ S\left(1+S^{1/4}\frac{T}{S^2}\right).}             \tag{1}
\]
\(R_g\) 可同时换成 \(R_{g|W}\)，其中每层选一个 Atkin–Lehner 算子。因为算子酉且与层外 Hecke 算子交换，完备的平方和不变。负指标可用反射。这里并未假定 \(m\) 与层互素。

## 2. 移走层的依赖

由 [moments/001 式 (3)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)，内乘积可写为
\[
    \sum_{(j,st)=1}\sum_m F(j/J)G(m/T)C_s(m)
                      \sum_{d\mid(j,m)} R_g(jm/d^2).
\]
把 \((j,st)=1\) 去掉，**仍用最后这个形式和**。新加的 \(j\) 只有 \(O(J/S)\) 个。按 285 式 (5) 前的系数二范数计算，任意两列 \(a_j,b_m\) 给出的形式系数
\(\sum_{jm/d^2=n,\ d\mid(j,m)}a_j b_m\)
的二范数 \(\lesssim\|a\|_2\|b\|_2\)，即使把 \(d\) 限制在任意集合。因为 \(T\gtrsim S\)，用完整加性正交有 \(\sum_{m\sim T}|C_s(m)|^2\lesssim TR\)。故新加项在每个层用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4) 后，平方和除以 \(JTR\) 至多
\[
                       \lesssim S^{-1}(1+JT/S^2)\lesssim1 .
\]
同样的二范数计算给出 \(d\ge\sqrt{JT}/S\) 的部分逐层费用 \(\lesssim1\)，因合并后的指标至多 \(O(S^2)\)。这里先合并所有大 \(d\) 再用一次大筛。

对 \(d<\sqrt{JT}/S\) 逐个处理。此时 \(d\lesssim S^{1/2}<s,\ X=J/d\lesssim S,\ Y=T/d\gtrsim S\)。没有整数 \(j/d\) 的列略去。换 \(j,m\) 为 \(d\) 的倍数后，得到 [285 式 (2)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的 \(c_n\)，扭转单位是 \(w d\)，线性式外有 \(1/d\)。只需证明
\[
   \sum_{t\sim S}\sum_g^{V_0}\left|\sum_n c_n R_g^{(s t)}(n)\right|^2
      \lesssim S+\frac{XY}{S^2} S^{1/4}(1+S/X)(1+SR/Y),               \tag{2}
\]
左边 \(t\) 已可为任意正整数。确实 \(X\lesssim S\)，右边除以 \(S\) 至多
\(A^{o(1)}(1+ S^{1/4} T/(d S^2)+ S^{1/4} R/S)\)，其中 \(S^{1/4} R/S\lesssim1\)。在二范数中对 \(d\) 用三角不等式及 \(\sum 1/d\ll\log(2A)\) 即得 (1)。

## 3. 层 \(s t\) 与 \(s l\) 的交换

以下令 \(N=XY,\ Q_0=N/S^2>1\)。由除数界及 \(Y\gtrsim S\) 的完整加性正交有 \(\|c\|_2^2\lesssim1,\ n\asymp N\)。采用 [moments/005c 式 (1)–(3)](moments/005c-a-test-function-for-switching.md) 的同号 Kuznetsov 测试函数与有限截断，和 [moments/005 第 3 节](moments/005-level-average-of-a-smooth-hecke-polynomial.md) 的交换。为明确保留公因子 \(s\) 时的误差，下文给出细节。

取非负光滑 \(W\) 覆盖 \(t/S\) 的固定紧区间。原谱测试函数
\[
 h(v)=e^{-(v/V_0)^2}\prod_{j=0}^{B}\left(1+\frac{v^2}{(j+1/2)^2}\right)
\]
在所需的 Maaß 谱上非负且有固定正下界。令 \(\Phi_Z\) 为 005c 的几何测试函数分至尺度 \(Z\) 的块。对 \(Z\) 遍历上下端足够宽的固定幂之间的二进尺度，由 005c 第 3 节，原谱在每层的有限截断费用 \(\lesssim1\)。全纯端完整变换为零。Maaß 及连续谱完整变换为同一整体常数乘 \(h\)。对两层的任一谱变换 \(\mathcal B_v\)，还允许在 \(\Phi_Z\) 上乘归一化光滑帽或 \((x/Z)^{i\xi}\)，\(|\xi|\le A^{o(1)}\)，有
\[
  |\mathcal B_v|\lesssim
  \begin{cases}
     Z^{10}(1+|v|)^{-D},& Z\le1,\\
     Z^{-1}(1+v^2/Z)^{-D},& Z\ge1.
  \end{cases}                                                       \tag{3}
\]
这里 \(|v|\) 表示谱参数绝对值或全纯权减一，\(D\) 可预定得很大，取 \(B\) 足够大。小 \(Z\) 的指数也可加大。这些断言只依赖 005c 对变换及截断的推导。

记
\[
 \mathcal G_Z=\sum_t W(t/S)
 \sum_{m,n}\overline{c_m}c_n
   \sum_{s t\mid c}\frac{S(m,n;c)}c
                   \Phi_Z(4\pi\sqrt{mn}/c).
\]
取出原层内源自平凡特征对且 \(|v|\le A^\delta\) 的连续谱量 \(\mathcal P_Z\)，其中 \(\delta\) 如 285。用 [Pascadi 命题 E](https://arxiv.org/html/2404.04239#S3.SS3)，先合计各个 \(Z\) 再用正性。这里 \(\mathcal P_Z\) 包含与 \(\mathcal G_Z\) 对应的实际谱公式常数和符号。按 005c 反演后，扣去它的完整变换仍留下非负的其余连续谱和全体 Maaß 谱，至多相差共同符号。有限截断在扣去的子谱上一样适用，因为截断误差是用全谱平方和的上界控制的。故 (2) 左边至多
\[
               \lesssim S+\sum_Z|\mathcal G_Z-\mathcal P_Z| .         \tag{4}
\]
换 \(c=s t l\)，将 \(t,l\) 的求和次序调换，不要求 \((t,l)=1\)。新层为 \(P=s l,\ l\asymp L_Z=N/(s S Z)\asymp Q_0/Z\)，新几何权为
\[
        \Phi_Z(x) W\!\left(\frac{4\pi\sqrt{mn}}{x s S l}\right).       \tag{5}
\]
再用同一同号公式，记对应的平凡低谱高部分为 \(\mathcal P'_Z\)。两次谱公式都只用于有限个光滑紧支块。

## 4. 平凡来源的低谱高

在 [moments/005a 式 (2)–(3)](moments/005a-principal-eisenstein-mean.md) 中取 \(q=s t\)。用其记号
\[
   s t\,\mathcal E_{s t}(m,n;v)
      = |C(v)|^2 \sum_{d\mid s t} B_d,\qquad
     \sum_d |B_d|d^{-\epsilon}\lesssim_\epsilon (m,n) .
\]
这里最后一式表示对每个固定小 \(\epsilon>0\) 均只损可任意小幂。\(d\mid s t\) 等价于 \(d/(d,s)\mid t\)。因此对任意尺度 \(U>0\)，包括 \(U<1\)，用 005a 第 3 节的离散积分比较，
\[
 \sum_t W(t/U)\mathcal E_{s t}(m,n;v)
   =P_s(m,n;v)\int W(u)\frac{du}u
      +O\!\left(A^{o(1)}\|W\|_{1,\infty}\frac{(m,n)}{s U}\right),
 \quad
       P_s=\frac{|C(v)|^2}{s}\sum_d\frac{B_d}{d/(d,s)} .              \tag{6}
\]
\(\|W\|_{1,\infty}\) 取函数与一阶导数上界之和。具体地，写 \(a=d/(d,s)\)，则 \(t=aj\)。乘回 \(1/(sa)\) 后，求和与积分的差为 \(O(\|W\|_{1,\infty}\min(1,U/a)/(sU))\)。对 \(0<\eta<1\) 用 \(\min(1,U/a)\le(sU/d)^\eta\)，再用 005a 式 (3)，即得 (6)。特别是在 \(s\mid t\) 的位置没有漏项。

第一层用 \(U=S\) 与 \(W\) 乘 \(\mathcal B_v(\Phi_Z)\)，第二层用 \(U=L_Z\) 与
\[
    W_*(u)=\mathcal B_v\left(\Phi_Z(x)
                        W\left(\frac{4\pi\sqrt{mn}}{x s S L_Z u}\right)\right).
\]
在 \(du/u\) 积分内换元可得两项主值完全相同。\(W_*\) 及一阶导数均满足 (3) 的低频上界 \(A^{o(1)}H_Z\)，其中 \(H_Z=\min(Z^{10},Z^{-1})\)。注意这里的 \(c_n\) 不必逐点 \(O(1/\sqrt N)\)。由 Cauchy 与除数界，
\[
 \sum_{m,n}|c_m c_n|(m,n)
 \le\sum_{d\ll N} d\left(\sum_{d\mid n}|c_n|\right)^2
 \lesssim N\|c\|_2^2\lesssim N .
\]
于是扣除主值后的费用至多
\[
        |\mathcal P_Z-\mathcal P'_Z|
           \lesssim H_Z N\left(\frac1{s S}+\frac1{s L_Z}\right)
                  \lesssim H_Z(Q_0+S Z)\lesssim S,                   \tag{7}
\]
其中 \(Q_0\lesssim S\)。低谱高积分的 \(A^\delta\) 损失按约定取任意小幂。

## 5. 新层的其余部分

在 (5) 的支撑上先限 \(l\asymp L_Z\)，再对 \(W\) 作实部 0 的 Mellin 反演。每个模式在两列上分别产生 \(m^{i\xi/2}, n^{i\xi/2}\)，在几何函数上乘 \((x/Z)^{-i\xi}\)，其余因子模长为 1。两列的幂同号，对相应谱线性式分别用 Cauchy 和 (3)。由于 \(W\) 固定光滑，\(|\xi|\) 可截到远小于 \(A^\delta\) 的固定小幂。精确地，按 005c 的算子分部积分，(3) 对 \(|\xi|>1\) 最多多出 \((1+|\xi|)^{O_D(1)}\)，乘一般谱大筛和 \(\widehat W_{\rm Mel}\) 的任意次衰减足够。在 \(n=jm\) 分解中 \(n^{i\xi/2}\) 可直接分到 (2) 的两个原始列，不对已经缩放的 Hecke 系数作错误的乘性分离。

对于 \(s\nmid l\)，新层上应用 [285 式 (3)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)，那里的 \(Z\) 参数与这里的 \(Z\) 相差有界倍。乘 (3) 后，若 \(Z\ge1\)，对每层、每个 \(V\) 块的费用至多为
\[
   \lesssim (1+V^2/Z)^{-D}\left(1+V^2/Z+V^4/Z^2\right)
                       S^{1/4}(1+S/X)(1+SR/Y).
\]
低处只需对数多个块，高处取 \(D\) 足够大。\(Z\le1\) 时，合计谱高后相应上界为 \(A^{o(1)} Z^9\) 乘同一尺度。故所有这样的 \(l,Z\) 合计至多
\[
        \lesssim Q_0 S^{1/4}(1+S/X)(1+SR/Y).                         \tag{8}
\]
实际上每个块的层数 \(\ll L_Z\asymp Q_0/Z\)，没有整数时本项为零。

若 \(s\mid l\)，不对其使用 285。每块至多有 \(O(L_Z/s)\) 个这样的整数。对 (5) 作相同的 Mellin 分离，用一般谱大筛给出 \(V^2+N/(s l)\ll V^2+ S Z\)。乘 (3) 后合计所有谱高，每层至多付 \(A^{o(1)} S\min(1,Z^{10})\)，总计 \(\lesssim Q_0\)。这也说明原层 \(t\) 扩大后不需要另行排除 \(s^2\mid s t\)。

合并 (4)、(7)、(8) 得到 (2)，从而得到 (1)。换层只在固定 \(s\) 后对共用的光滑权进行。若应用中不同 \(t\) 给出不同光滑函数，可以在归一化变量上先展开共用的 Fourier 基，对每一模式单独用 (1)。对任意依赖 \(t\) 的无光滑性系数，本文没有给出 (1)。

## 6. 复核

[复算程序](check_286.py) 将两次几何求和的 46,280 个 Kloosterman 相位按模数与剩余类核对，其中 16,320 个含 \(s\mid l\)。对 273 组局部 Gram 矩阵用有理数消元，与 005a 的正交递推比较。合成后检验了 3,888 个连续谱核、432 个离散带权和及 546 个换元积分。这里去掉共同的 \(|C(v)|^2\)，局部迹取测试值。积分取 \(W(u)=u(u-1)^2(2-u)^2\mathbf1_{[1,2]}(u)\)，直接比较 \(W(u)\) 和 \(W(k/u)\) 对 \(du/u\) 的积分。

[局部 Lean](OnePrimeLevelAverage.lean) 的 10 条引理覆盖换层模数、(6) 的整除条件、长短除数和 (7)–(8) 的指数计算。谱反演和连续谱估计仍为书面推导。
