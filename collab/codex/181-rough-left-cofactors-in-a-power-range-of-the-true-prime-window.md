# 一个固定幂宽的真素数窗内只剩大素因子组成的左余因子

对充分大的偶数 \(A\) 和 [180](180-the-original-primitive-rows-with-a-short-prime-in-the-left-cofactor.md) 的 \(U,X,V,B,C,L,\theta,\kappa,H\)，置 \(\ell=\log L,\ y=L^H,\ z=A^\kappa\)。所有标签 \(p,b\) 均为真素数。对固定 \(a,c\) 的原权为 \(T(a)T(c)\log p\log b\)，其中
\[
              ap+bc=A,\quad U<a\le X,\quad p>V,\quad B<b\le C.
\]
这是 [052](052-two-prime-divisor-weights.md) 的精确素数行，因为 \(p,b>U\)。定义 \(P^-(a)\) 为最小素因子，取 \(P^-(1)=+\infty\)。记
\[
 \delta_0=1-\frac{1+\log\log2}{\log2}>0 .
\]

**定理（全余因子区间的绝对估计）。** 在原来整个 \(B<b\le C\) 上，把左余因子限制为 \(a\) 有一个 \(\le y\) 的素因子，且没有位于 \((y,z]\) 的素因子。则
\[
 \sum_{\substack{ap+bc=A\ {\rm 如上}\\
                 P^-(a)\le y,\ \omega_{(y,z]}(a)=0}}
 |T(a)T(c)|\log p\log b
 \ll_{\kappa,H} A L^{-\delta_0/2}\ell^{O_{\kappa,H}(1)}=o(A).       \tag{1}
\]
这里 \(\omega_{(y,z]}\) 只数素因子。若改为在右余因子 \(c\) 上要求 \(P^-(c)\le y,\ \omega_{(y,z]}(c)=0\)，让左余因子 \(a\) 走遍原区间，则在同一个完整 \(b\) 窗口仍有 (1) 的绝对上界。特别地，利用 180 (3) 并保留题设 Dirichlet GRH，有
\[
 \boxed{\quad
 \sum_{\substack{B<b\le\min(C,A^\theta/U)\\b\ {\rm prime}}}
  \log b\left|
    \sum_{\substack{ap+bc=A\\U<a\le X,\ p>V\ {\rm prime}\\P^-(a)\le z}}
                     T(a)T(c)\log p\right|=o_{\theta,\kappa}(A).
 \quad}                                                             \tag{2}
\]
取一个固定精度（例如 \(K=2\)）选择 180 的 \(H\)，即得 (2)。这个素数窗内所余的实际行均满足 \(P^-(a)>A^\kappa\)。特别可取 \(\theta=51/100,\ \kappa=1/300\)。式 (1) 的全窗绝对估计是在右侧全部短 Möbius 除数合成 \(T(c)\) 以后作出的。

## 小素因子迫使一个大因子接近 \(U\)

将 \(a=s t\)，其中 \(s\) 含 \(a\) 中全部 \(\le y\) 的素因子及其重数。在 (1) 的族上 \(s>1,(s,t)=1,P^-(t)>z\)。可只留 \(s\le W=\exp(C_1\ell^2)\)。事实上对 \(n=ap\le A\)，若有 \(s>W\) 且 \(P^+(s)\le y\) 整除 \(n\)，所有这类 \(n\) 的个数至多
\[
 A W^{-\sigma}\prod_{p\le y}(1-p^{-1+\sigma})^{-1},
                    \qquad \sigma=1/\log y=1/(H\ell).
\]
该积为 \(\ell^{O_H(1)}\)，用 \(p^\sigma\le e\) 与素数倒数和即可。类似地 \(h=(a,c)\) 必须整除 \(A,n\)。用 \(\sigma'=1/\ell\) 得 \(\sum_{h\mid A,\,h>W}1/h\ll W^{-\sigma'}\ell^{O(1)}\)，见 046 的 Euler 积界。增大 \(C_1\)，以上两种例外以及 \(A-n<A/L^{T_0}\) 的反射端点（\(T_0\) 足够大）均可按原整数的固定阶除数矩支付 \(O_K(AL^{-K})\)。于是 \(h\le W<z\)，从 \(h\mid a\) 得 \(h\mid s\)。

由于 \(s>1\)，把短 Möbius 和按整除 \(t\) 的部分展开得
\[
 -T(st)=\sum_{\substack{d\mid t\\U/s<d\le U}}\mu(d)
               \sum_{\substack{j\mid s\\j\le U/d}}\mu(j).           \tag{3}
\]
当 \(d\le U/s\) 时内和取遍 \(s\) 的所有除数而为零。故任何非零行均有 \(U/W<d\le U,\ P^-(d)>z\)。另外 \(t\le X\) 及 \(P^-(t)>A^\kappa\) 给 \(\tau(t)\ll_\kappa1\)，于是 \(|T(a)|\ll_\kappa\tau(s)\)。[165 中的小因子配对](165-a-fixed-size-rough-divisor-from-the-original-cutoff.md)

这里需在全体 \(a\) 上使用这个额外区间的宽度。对 \(z=A^\kappa\) 和 \(z\le x\le 2A\)，有
\[
 \#\{1<v\le x:P^-(v)>z\}\ll_\kappa x/L,\qquad
 \sum_{\substack{w\le 2A\\P^-(w)>z}}1/w\ll_\kappa1 .
\]
第二式用 \(z<p\le2A\) 的 Euler 积和 Mertens 乘积。第一式为每个 \(v>1\) 取一个 \(p>z\) 写 \(v=pw\)，用 \(\pi(x/w)\ll (x/w)/\log z\)，再用第二式。因 \(U/W>z\)，按二进区间得到
\[
 \sum_{\substack{U/W<d\le U\\P^-(d)>z}}\frac1d
             \ll_\kappa (1+\log W)/L .
\]
令 \(\mathcal A\) 为 (1) 中 \(1<s\le W\) 的左余因子集合。在 \(T(a)\ne0\) 时选择 (3) 的一个 \(d\)，再把 \(t=d w\) 放宽为全部 \(z\) 粗糙的 \(w\)。由
\(\sum_{P^+(s)\le y,\ h\mid s}\tau(s)/s\ll_H \tau(h)\ell^{O(1)}/h\)，得到
\[
 \sum_{\substack{a\in\mathcal A\\h\mid a}}\frac{|T(a)|}{a}
     \ll_{\kappa,H}\frac{\tau(h)}h\frac{\ell^{O_{\kappa,H}(1)}}{L}
             \qquad(h\mid A,\ h\le W).                              \tag{4}
\]
左边包含整个 \(U<a\le X\)。同样的粗糙数计数给每个 \(D\ge U/2,\ D\le X\) 有 \(\#\{D<a\le2D:P^-(a)>z\}\ll_\kappa D/L\)。

## 两个真素数的上界与右余因子均值

给定 \(a,c,\ h=(a,c)\mid A\)，两个素数沿 \(p=p_0+(c/h)k,\ b=b_0-(a/h)k\) 变化，正解落在长度 \(O(Ah/(ac))\) 的区间。由 \(a\le X,\ c<A/B\)，此长度的尺度 \(Ah/(ac)\gg A^{0.18}\)。两枚素数均超过 \(A^{0.1}\)。对 \(\ell_0\nmid 2Aac\) 的筛素数，这两条线性式排除两个不同类。[053 的双素数大筛计算](053-prime-pair-sieve-on-completed-boxes.md) 因而给出统一上界
\[
 \sum_{\substack{ap+bc=A\\p,b\ {\rm 在原窗内为素数}}}\log p\log b
               \ll \frac{Ah}{ac}\,\ell^{O(1)}
\]
（此式中 \(a,c\) 已固定）。

删去反射端点后 \(c\gg A^{1/2}/L^{T_0}\)，故可用 \(O(L)\) 个 \(C_0\ge A^{0.48}\) 的二进区间覆盖全部 \(c\)。对 \(h\mid A,\ h\le W\)，053 的指定倍数界在每个这样的区间上给
\[
 \sum_{\substack{c\asymp C_0\\h\mid c}}\frac{|T(c)|}{c}
 \ll \frac{\tau(h)}h \ell^{O(1)}L^{-\delta_0/2}.                    \tag{5}
\]
其证明所用两项分别是截短 Möbius 除数和的一致二阶矩，以及在 \(x\ge R^4\) 时其非零支撑的 \(O(x(\log R)^{-\delta_0})\) 界。把 \(c=v c'\) 中的 \(v\) 取为所有 \(p\mid h\) 的素因子部分。对 \(v\le A^{1/64}\)，053 中的 \(R=U/i,\ i\mid\operatorname{rad}(h)\) 满足 \(R\gg A^{3/64}\) 且 \(C_0/v\gg R^4\)。其余尾部满足
\[
 \sum_{\substack{h\mid v,\ v\mid h^\infty\\v>A^{1/64}}}1/v
 \le h^{-1}(A^{1/64}/h)^{-1/\ell}
     \prod_{p\mid A}(1-p^{-1+1/\ell})^{-1}\ll_K h^{-1}L^{-K}
\]
因 \(h\le W\)。[de la Bretèche、Dress、Tenenbaum 的式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1) · [Granville、Koukoulopoulos、Maynard 的式 (1.4)](https://dms.umontreal.ca/~koukoulo/documents/publications/sieveweights.pdf#page=4)

以固定最大公因子 \(h\) 分组，在非负上界内放宽为 \(h\mid a,c\)。合计 \(c\) 的 \(O(L)\) 个区间、(4)、(5) 和双素数上界，再用 \(\sum_{h\mid A}\tau(h)^2/h\ll\ell^{O(1)}\)（053），即得 (1)。其中 \(c\) 的区间数恰由 (4) 中的 \(1/L\) 支付。每个 \(P^-(a)\le z\) 的行要么被 180 的标记选中，要么属于 (1)，故 (2) 成立。

对于 \(P^-(c)\le y,\ \omega_{(y,z]}(c)=0\) 的右侧版本，在 \(m=A-n=bc\) 上删去小素因子部分 \(s>W\) 的代价相同。仍删去 \(h>W\)。将 (3) 用于 \(c=st\)，现在 \(t\le A/B\)，故 \(\tau(t)\ll_\kappa1\)。估计 (4) 中的两个粗糙数调和和原已覆盖至 \(2A\)，从而在所有此类 \(c\) 上有
\[
 \sum_{c:\,h\mid c}\frac{|T(c)|}{c}
 \ll_{\kappa,H}\frac{\tau(h)}{hL}\ell^{O_{\kappa,H}(1)} .
\]
在 \(U<a\le X\) 上，[083 式 (4)](083-original-corner-with-a-rough-free-quotient.md) 给出
\[
 \sum_{h\mid A}\tau(h)\sum_{\substack{U<a\le X\\h\mid a}}
       \frac{|T(a)|}{a}\ll L^{1-\delta_0/2}\ell^{O(1)} .
\]
将这两式与固定 \(a,c\) 的双素数上界相乘求和，即得右侧版本。由此，在 (2) 的 \(b\) 区间内，余下行可同时要求 \(P^-(a)>z\)，且 \(c\) 或者有 \((y,z]\) 内的素因子，或者满足 \(P^-(c)>z\)。

为写明对零点和的结论，记 \(\mathcal E=\{v:P^-(v)\le y,\ \omega_{(y,z]}(v)=0\}\)。用 [177 的符号和低模数删除](177-the-exact-prime-ratios-and-a-double-zero-height-window.md) 定义 \(B_0=\max(B,Q_0/U),\ Q_0=\sqrt A/L^{E}\)，其中 \(E\) 按 177 的精度 \(K=2\) 选取。则对于每个充分大的原偶数，
\[
 S_V(A)=-
 \sum_{\substack{ap+bc=A,\ \ U<a\le X,\ p>V\\
           B_0<b\le C,\ b\nmid A,\ p,b\ {\rm prime}\\
           a,c\notin\mathcal E\\
           b>A^\theta/U\ \text{或}\ P^-(a)>z}}
      T(a)T(c)\log p\log b+o_{\theta,\kappa}(A).                     \tag{6}
\]
先依 (2) 删低段的左行，再用 (1) 删余下的两侧例外即可。(1) 的绝对上界对任一子集都成立，故交叠不影响误差。(2) 和 (6) 中的 \(o(A)\) 均可取 \(O_{\theta,\kappa}(A L^{-\delta_0/2}\ell^{O_{\theta,\kappa}(1)})\)。目标是 (6) 右侧的带符号和对所有充分大的偶数为 \(o(A)\)。

在 (6) 中还可删去某枚素数 \(r>z\) 的平方整除 \(n=ap\) 或 \(m=bc\) 的行，以及 \(r\mid A\) 且 \(r\mid n\) 的行，合计绝对费用为 \(A^{1-\kappa+o(1)}\)。前者的母整数个数至多 \(2A\sum_{r>z}r^{-2}\)，后者至多 \(A\sum_{r\mid A,\,r>z}r^{-1}\ll AL/z\)（仅数素数）。每一母整数的全部权重至多 \(A^{o(1)}\)。于是低段的 \(a\) 可唯一写为
\[
  a=r_1\cdots r_j,\qquad A^\kappa<r_1<\cdots<r_j,\qquad
 1\le j<1/(4\kappa),\qquad (a,Abcp)=1 .
\]
每个 \(r_i\) 是素数。令 \(s=\prod_{r_i\le U}r_i\)。若 \(1<s\le U\)，则 \(-T(a)=\sum_{d\mid s}\mu(d)=0\)。低段因而只余两种可能。\(s=1\) 时 \(T(a)=-1\)。\(s>U\) 时，其系数是 \(-\sum_{S:\,\prod_{i\in S}r_i\le U}(-1)^{|S|}\)，这里 \(S\subseteq\{1,\ldots,j\}\)。例如 \(\kappa=1/300\) 时只需 \(j\le74\)，保留每个子集的原截止。

## 尚余真实的主尺度子族

以 \(\theta=51/100,\ \kappa=1/300\) 为例，在每个充分大的 \([N,2N]\) 中，粗糙左余因子子和的绝对质量可以达到原尺度。取 \(a,p,b,c\) 均为奇素数，\(N^{.12}<a\le N^{.20},\,N^{.440}<b\le N^{.445}\)，再要求 \(ap,bc\in[.55N,.65N]\)。则 \(A=ap+bc\) 自动是区间中的偶数，\(a,c>A^{1/300}\)，\(B_0<b\le A^{51/100}/U\)，\(T(a)=T(c)=-1\)。由三枚素数 \(a,p,b\) 的大小范围互不相交，\(b\nmid ap\)，故 \(b\nmid A\)。这些行在 (6) 的算术和中均贡献 \(+\log p\log b\)。对 \(A\) 相加后，和分成两个独立因子，用素数定理及分部求和得到
\[
 \left(0.1^2\log(.20/.12)\log(.560/.555)+o(1)\right)N^2 .
\]
具体地，固定 \(a\) 后左侧的加权素数和为 \((0.1+o(1))N/a\)，固定 \(b\) 后右侧的 \(c\) 计数为 \((0.1+o(1))N/(b\log(N/b))\)。两份误差在所取固定幂区间内一致。[149 对类似真实素数族的计数](149-two-opposite-main-scale-contributions-missed-by-small-prime-typicality.md)

因此 (2) 虽把这一段缩到每个二进区间内只有 \(O_\kappa(D/L)\) 个候选 \(a\)，仍需估计它们在**同一** \(A\) 的带符号总和。对于 \(A^\theta/U<b\le C\)，(1) 仍可用，(2) 的完整结论尚未推出。

[有限复算脚本](check_179_181.py) 核对了 3,946 个完整周期协方差、2,008 个 Poisson 相位（含 1,176 个交叉整除情形）、5,737 个本原核展开及 4,332 个单位中心。短素因子拆分中有 570 个多重标记例子。另有 12,319 个截断因子恒等式，和 2,178 行按 \((b,p)\) 保留系数的原方程比较，覆盖两侧共九种因子组合。渐近误差来自上述解析推导，尚未 Lean 形式化。
