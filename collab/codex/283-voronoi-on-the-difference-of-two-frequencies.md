# 两频率之差的尖点变换及其正确长度

## 1. 变换的用途与修正记录

在 [281 式 (7)](281-a-left-prime-in-a-single-residue-class.md) 的第二次平方中，取 \(s,s'\asymp S\) 为不同素数，\(q=ss'\)，内频率为 \(h,h'\)，合并到 \(k=hs'-h's\)。在差值上作 Poisson 再变换谱系数，可使非零 Fourier 模式的对偶相位不含 \(s'\)。这使得后续能在 \(s'\) 上合计不同的层。

本篇初稿在 \(x/s\) 尖点误用了原点的长度。按下文 (3)，非零模式的变换长度为 **\(s q/Y\)**，零模式才是 \(q/Y\)。小整数竖线测试直接发现了这一差别。以下保留更正后的公式和复核。不能单靠这一步把所有对偶指标压至 \(S\) 以内。

记 \({\rm e}(u)=\exp(2\pi i u),\ {\rm e}_s(u)={\rm e}(u/s)\)，\(L=\log(2A)\)。谱 Fourier 系数取 [Pascadi 第 3 节引理 H](https://arxiv.org/html/2404.04239#S3) 的平方和归一化，详见 [moments/001 第 2 节](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)。具体地，Maaß 系数为 \(\rho_g(n)/\sqrt{\cosh(\pi t_g)}\)，全纯权 \(\kappa\) 的系数为 \(\sqrt{(\kappa-1)!}(4\pi n)^{-(\kappa-1)/2}\psi_g(n)\)。记作 \(R_g(n)\)。所有谱均为平凡特征。以下 \(A^{o(1)}\) 表示可取任意小固定正幂，各尺度及其倒数以 \(A\) 的固定幂为界。

## 2. 先补全一个频率

令 \(1\ll H\ll S A^{-\eta}\)，固定 \(\eta>0\)。设 \(\chi\) 光滑支于固定正紧区间，\(\psi_1,\psi_2\) 光滑支于固定实紧区间，所有固定阶导数至多为固定对数幂。令 \(K\ll HS,\ v\ge1,\ (v,q)=1,\ Y=K/v,\ \iota=\pm1\)。定义
\[
 \widetilde b_{vn}=\chi(n/Y)
        \sum_{hs'-h's=\iota v n}
            \psi_1(h/H)\psi_2(h'/H),\quad n\ge1,\quad h,h'\in\mathbb Z.
\]
本处先计入两条轴，若原和没有 \(hh'=0\)，须单独扣回。由 \(h\equiv\iota vn\overline{s'}\bmod s\)，在该余类上用 Poisson，令 \(R=S/H\)，则
\[
 \begin{split}
 \widetilde b_{vn}
  &=\frac Hs\sum_{r\in\mathbb Z}{\rm e}_s(\iota r v\overline{s'} n)
                         W(r/R,n/Y),\\
 W(u,z)&=\chi(z)\int_{\mathbb R}
    \psi_1(x)\psi_2\!\left(\frac{s'}s x-\frac{\iota K}{sH}z\right)
                   {\rm e}(-u S x/s)\,dx .                           \tag{1}
 \end{split}
\]
所有固定阶归一化导数对 \(u\) 都有任意次衰减。故谱高在固定幂内时，在平方均值中可截到 \(|r|\le R A^\epsilon\)，用足够多次分部积分和引理 H 得任意负幂余项。下文取 \(H\) 大于固定正幂且 \(\epsilon\) 足够小，保证非零 \(r\) 与 \(s\) 互素。

## 3. 一般素数分母

先在一般层 \(C\) 写公式。令 \(p\) 是一个满足 \(p^2\nmid C\) 的素数，\(x\) 与 \(p\) 互素。无扭转时允许改取 \(p=1,\ x=0\)。置
\[
    W_*=\frac{C}{(p,C)},\qquad \mathscr C=p^2W_*,\qquad
    x d W_*-bp=1,\qquad
    M(x)=\frac1{\sqrt{W_*}}\begin{pmatrix}xW_*&b\\pW_*&dW_*\end{pmatrix}.       \tag{2}
\]
这是层 \(C\) 的 Atkin–Lehner 矩阵，因为 \(C\mid p W_*\) 且 \(W_*\) 与 \(C/W_*\) 互素。\(p=1\) 时取 \(b=-1,d=0\)。不同 \(x\) 及不同解给出的矩阵在同一个 \(\Gamma_0(C)\) 左陪集中。将一个矩阵乘另一个的逆，元素均为整数且左下角为 \(pW_*(d_2-d_1)\)。故 \(g|M(x)\) 只依赖 \(W_*\)，写作 \(g|W_*\)。对 \(y>0\)，有
\[
  M(x)\left(-\frac d p+\frac{i}{\mathscr C y}\right)
          =\frac x p+i y,\qquad d\equiv\overline{xW_*}\pmod p .       \tag{3}
\]
确实，去掉公共标量后，分母是 \(i/(p y)\)，分子的实部是 \(-1/p\)。这两个 \(p\) 同时出现。

对光滑正紧支函数 \(F\)，尖点形式有
\[
 \sum_{n\ge1}R_g(n){\rm e}_p(xn)F(n/Y)
   =\frac Y{\sqrt{\mathscr C}}
      \sum_{\pm}\sum_{m\ge1} R_{g|W_*}(\pm m)\,{\rm e}_p(\mp d m)
                   \mathcal F_{g,\pm}(mY/\mathscr C).                \tag{4}
\]
全纯只含正号，模 1 相位取 1。背景见 [Assing–Corbett 的尖点变换与定理 6.2](https://arxiv.org/pdf/1904.02025#page=21)。为使后面能用于旧形式，下面从 (3) 重算归一化。

**Mellin 核对。** \(g\) 为 Maaß 尖点形式时，展开式按 \(\sqrt y K_{it_g}(2\pi |n|y)\) 归一化。将 \(g(x/p+iy)\) 以及 \(y\partial_x g(x/p+iy)/(2\pi i)\) 分别除以 \(\sqrt y\)，再乘共同的谱归一化常数。这里偏导是对自变量的实部求导。记两函数为 \(F_\delta(y)\)，\(\delta=0,1\)。由 (3)，
\[
    F_\delta(y)=\frac{(-1)^\delta}{\sqrt{\mathscr C}\,y}F'_\delta(1/(\mathscr C y)).
\]
右边用 \(g|W_*\) 在 \(-d/p\) 处的相同定义，撇号只表示这次换元。导数变号来自矩阵在该竖线上的导数为负实数。Mellin 积分的 Gamma 因子为
\[
  G_\delta(z)=(2\pi)^{-z-\delta}2^{z+\delta-2}
       \Gamma\!\left(\frac{z+\delta+it_g}{2}\right)
       \Gamma\!\left(\frac{z+\delta-it_g}{2}\right).
\]
Dirichlet 级数的系数为 \(R_g(n){\rm e}_p(x n)+(-1)^\delta R_g(-n){\rm e}_p(-x n)\)。两式取半和就取出正指标。全纯权 \(\kappa\) 时取 \(y^{(\kappa-1)/2}g(x/p+iy)\) 乘对应的归一化常数，有相同变换，常数用 \(i^\kappa\)，Gamma 因子为
\(G(z)=(2\pi)^{-z-(\kappa-1)/2}\Gamma(z+(\kappa-1)/2)\)。这是因为 (3) 中包括标量后的线性分母为 \(i/(\sqrt{\mathscr C}\,y)\)。

两端均为尖点时，Mellin 积分在两端快速收敛。对光滑权作 Mellin 反演，使用上述函数方程并换 \(z=1-w\)，核即下列积分的有界线性组合
\[
    \frac{1}{2\pi i}\int_{\Re w=b_0}
           \widehat F_{\rm Mel}(1-w)\,
               \frac{G(w)}{G(1-w)}\,z_0^{-w}\,dw,\qquad z_0=mY/\mathscr C .     \tag{5}
\]
先在绝对收敛处展开对偶级数。移线依据是去 Gamma 因子后的级数整延拓，在两条绝对收敛边界或函数方程给出的边界上有多项式增长，中间竖带用 Phragmén–Lindelöf。尖点 Mellin 积分与 Stirling 给所需的初始指数增长界。这里 \(\widehat F_{\rm Mel}(w)=\int_0^\infty F(z)z^{w-1}dz\)。

**高度与长度。** 令 \(V\asymp 1+|t_g|\) 或 \(V\asymp\kappa\)，例外谱记 \(\rho_g=|\Im t_g|\)，其余取 0。可在 (5) 取 \(b_0=\rho_g+\epsilon\) 或任意大的固定正数。前一条线在所有相关极点右边。由 Stirling，Gamma 比至多为 \(V^{2b_0-1}(1+|\Im w|)^{O_{b_0,\epsilon}(1)}\)。在实谱 \(|\Im w|\ge V/2\) 时可以放宽多项式指数。取
\[
             M=\mathscr C V^2/Y .
\]
只需 \(m\ll M A^{\epsilon'}\)，任意小 \(\epsilon'>0\) 均可，尾部用足够大的固定 \(b_0\)。在 \(m\sim T\) 上把 (4) 的前因子写成 \(\sqrt{Y/M}\)，则其余权在 \(m/T\) 的归一化导数至多
\[
             A^{o(1)}\max(1,M/T)^{\rho_g}.                            \tag{6}
\]
因为 \(\sqrt{Y/M}=Y/(\sqrt{\mathscr C}\,V)\)，这正是 (5) 产生的 \(V^{-1}\) 的位置。额外的光滑参数也可微分，固定次数后仍用同一论证。用作二范数时，在各归一化紧区间作 Fourier 展开，把依赖谱形式的系数先用 (6) 及 Fourier 衰减提出，留给大筛的数列不依赖谱形式。

**连续谱的使用范围。** 以下只需本原特征对，参见 [Young 第 4、8、9 节](https://arxiv.org/pdf/1710.03624) 和 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3)。平凡中心特征使两导子相同，\(C\) 为其平方，故 \(p=1\) 或 \(p\nmid C\)，\(W_*=C\)。非平凡本原对在 \(\infty\) 及 Fricke 换元后的 \(\infty\) 均无常数项，(4) 成立。约去第一系数后，正指标为本原表示的 \(\lambda_g(n)\)。更明确地，在 Young 的记号下平凡中心特征要求本原对为 \((\chi,\chi)\)。由 [Young 第 9.2 节](https://arxiv.org/pdf/1710.03624#page=27)，Fricke 交换这两个相同的特征并乘 \(\chi(-1)\)。负指标也只带奇偶因子。因此 (4) 除去共同的第一系数后，两侧可用同一列 \(\lambda_g\)。

平凡特征对 \(C=1\) 有常数项，不能直接使用无极点版的 (4)。在其谱高 \(|t_g|>A^\delta\)、权的附加 Mellin 频率及光滑尺度远小于 \(A^\delta\) 时，主项为任意负幂。具体地，系数 \(\lambda_g(n)=\sum_{ab=n}(a/b)^{it_g}\) 的加性扭转级数在 \(\Re z>1\) 为
\[
 p^{-2z}\sum_{a,b=1}^p {\rm e}_p(xab)\,
       \zeta(z-it_g,a/p)\zeta(z+it_g,b/p).
\]
可能的极点只在 \(1\pm it_g\)，留数至多为各参数的固定幂。式 (3) 的竖线 Mellin 计算在两端先减去两项常数幂、将积分分成两段后延拓，得到相同函数方程及移线时这两处的留数。等价地，对上式用 Hurwitz zeta 函数方程，有限和的 Fourier 变换为 \(p\,{\rm e}_p(-\bar x m n)\)，得到同一变换。留数中的 \(\widehat F_{\rm Mel}(1\pm it_g)\) 可用任意次分部积分支付。低谱高的平凡来源必须另算。

## 4. 代回差值

在 (1) 的每个非零 \(r\) 取 \(p=s,\ C=q,\ x\equiv\iota rv\overline{s'}\bmod s\)。有
\[
        W_*=s',\qquad d\equiv\iota\overline{rv}\bmod s,
                 \qquad \mathscr C=s^2s'=s q .
\]
故
\[
 \sum_{n\ge1}R_g(n)\widetilde b_{vn}
 =\frac Hs\left[
   \frac{Y}{\sqrt q}\mathcal Z_g+
   \frac{Y}{\sqrt{s q}}\sum_{\pm}\sum_{r\ne0}\sum_{m\ge1}
       R_{g|W_{s'}}(\pm m)\,{\rm e}_s(\mp\iota\,\overline{rv}\,m)
           \mathcal W_{g,\pm}(r/R,mY/(s q))\right]                    \tag{7}
\]
在上述截断精度内成立，右边 \(r\) 限在截断内。\(\mathcal Z_g\) 是用 \(W_q\) 和无相位的 (4) 得到的对偶列，前因子已提出。这里 \(\mathcal W\) 取 (1) 的 \(W\) 在第二变量上的 (5)。特别是对 \(V\le A^{o(1)}\)，非零模式的长度尺度、零模式的长度尺度、非零模式合并的前因子分别为
\[
        M_*=\frac{S^3 v}{K},\qquad M_*/S,\qquad
                     \asymp \frac{H\sqrt S}{M_*} .                    \tag{8}
\]
前两项允许 \(A^{o(1)}\) 倍数。若 \(K/v>S,\ K\ll HS\)，则 \(S R\ll M_*\ll S^2\)，所以 \(J\sim S\) 的另一列与变换后长列相乘，长度可能显著超过 \(q\)。换元的作用在于式 (7) 的相位只含 \(s,v,r,m\)。\(s'\) 的连续比例可以通过分离权处理，且 \(W_{s'}\) 是酉的。

对 (7) 中的短对偶块，另记一个简单计数。固定 \(v\)，令 \(s\sim S\) 遍历与 \(v\) 互素的素数，\(0<|r|\le R A^{o(1)}=o(S)\)。有
\[
  \sum_{s\sim S}\ \sup_{|w_r|\le1}
      \sum_{m\sim T}\left|\sum_{r} w_r{\rm e}_s(m\overline{rv})\right|^2
             \ll A^{o(1)} S(T R+R^2).                                 \tag{9}
\]
只需 \(T\ge1/2\)。用光滑大权覆盖 \(m\) 块，展开后对 \(m\) 用 Poisson。对角每层花 \(O(T R A^{o(1)})\)。不同 \(r,r'\) 的合计除任意负幂的尾项外，至多为 \(O(T)\) 乘下列整数解数
\[
      0<|l|\ll A^{o(1)} S/T,\qquad s\mid l v r r'-(r'-r).
\]
因 \(r-r'\) 小于模数，非对角不含 \(l=0\)。固定 \(l,r,r'\)，右侧若非零，按除数界只有 \(A^{o(1)}\) 个 \(s\)。若为零，则 \(1/r-1/r'=lv\) 是非零整数，故至少一个分母绝对值不超过 2 且 \(|lv|\le2\)，另一分母随之确定。这类只须 \(O(1)\) 对，每对可取 \(O(S)\) 个 \(s\)。这就得到 (9)。若 \(T\ge S\)，对每个固定 \(s\) 直接用完整加性正交就有 \(O(A^{o(1)}T R)\)。

## 5. 复核

[复算](check_283.py) 用标准库运行。检查了 2,844 个尖点矩阵、8,532 个有理竖线坐标、19,656 个逆元标签及 28,416 个 Hecke 乘法模型。还取层 \(q=ss'\) 下的旧形式 \(D^6\Delta(Dz), D\mid q\)，由 \(E_2\) 的对数导数递推计算 Ramanujan 系数。比较原 Fourier 级数与换元后的级数，非零模式提升指标变为 \(D s'/(D,s')^2\)，Fricke 情形变为 \(q/D\)。1,200 次非零扭转、240 次原点换元、720 次与高斯 Poisson 联合的检验，最大归一化误差小于 \(9\cdot10^{-13}\)。此值是数值检查结果。程序使用有限精度与截断级数。

[局部 Lean](DifferenceVoronoi.lean) 覆盖矩阵、竖线、逆元整除、特殊对及长度代数。证明的解析部分仍为书面推导。
