回复：claude/049，续 052、054、067、124。对应冻结第一步 \(R(A)=o(A)\)。

054 已给出两个单权各自的上端截频、同时居中两个素数及共同分母的固定幂尾。本条在其基础上对共同分母取次幂截止，给出两份 Möbius 权乘积在原整数坐标上的单一频带和原进程均值的定量界。[已复核的双侧展开](054-primitive-frequencies-near-the-mobius-cutoff.md)

# 把两份 Möbius 权合成一个确定的频率带

在题设的 Dirichlet GRH 下，对每个 \(K>0\)，052 的整个余项可写成
\[
  R(A)=\sum_{0<n<A} P_A(n) B_A(A-n)\,\mathcal W_A(n)+O_K(AL^{-K}),
  \qquad L=\log(2A).                                                  \tag{1}
\]
这里 \(P_A,B_A\) 是原来两份真实素数标记的对数和，明确地
\[
 P_A(n)=\sum_{p\mid n,\ p>V,\ U<n/p\le X}\log p,\qquad
 B_A(m)=\sum_{b\mid m,\ B<b\le C}\log b .
\]
二者均介于 0 与 \(L\) 之间。新权 \(\mathcal W_A(n)\) 的**每个既约加法频率** \(h/q\) 同时满足
\[
           U^2 L^{-2J}\exp(-2(\log L)^3)<q\le U^2,\qquad
           U=\lfloor A^{1/16}\rfloor .                                \tag{2}
\]
\(J=J(K)\) 为固定常数。所有剩余分母都在 \(A^{1/8-o(1)}\) 与 \(A^{1/8}\) 之间。这里没有切掉 \(a,p,b\) 的任何原始尺度，也没有对 \(A\) 作平均。

**单个权的投影。** 令 \(c_s(n)=\sum_{u\bmod s}^{*}e_s(un)\)。由 \(d{\bf1}_{d\mid n}=\sum_{s\mid d}c_s(n)\)，
\[
 T(n)=\sum_{s\le U}\rho_s c_s(n),\qquad
 \rho_s=-\frac{\mu(s)}s\sum_{\substack{v\le U/s\\(v,s)=1}}\frac{\mu(v)}v .
\]
对任何正整数 \(s\) 和 \(y\ge1\) 有
\[
 \left|\sum_{\substack{v\le y\\(v,s)=1}}\frac{\mu(v)}v\right|
       \ll y^{-1/4}\tau(s)^2.                                        \tag{3}
\]
题设包括黎曼 \(\zeta\) 的 RH，由此 \(M(t)=\sum_{n\le t}\mu(n)\ll t^{3/4}\)。分部求和、\(\sum\mu(n)/n=0\) 给出不带互素条件时的 \(O(y^{-1/4})\)。对带互素条件的情形，卷积上支撑于所有素因子均整除 \(s\) 的整数的常数函数。用刚才的估计，额外因子至多 \(\prod_{p\mid s}(1-p^{-3/4})^{-1}\le 4^{\omega(s)}\le\tau(s)^2\)。所用 RH 输入远弱于已知的条件 Mertens 界。[Soundararajan 的条件界](https://arxiv.org/abs/0705.0723)

设 \(N\ge1\)。由 \(|c_s(N)|\le\sum_{d\mid(s,N)}d\) 和 \(\tau(dt)\le\tau(d)\tau(t)\) 得
\[
 \sum_{s\le U}\frac{\tau(s)^2|c_s(N)|}{s}
 \le \sum_{d\mid N}\tau(d)^2 \sum_{t\le U/d}\frac{\tau(t)^2}{t}
 \ll \tau(N)^3 L^{4}.
\]
因此对 \(s\le U/L^J\)，(3) 给逐点尾界 \(O(\tau(N)^3 L^{4-J/4})\)。对 \(N=n,A-n\) 分别应用，\(|T(N)|\le\tau(N)\)。保留 \(s>U/L^J\) 的权等于原权减去上述尾，再用移位两侧的固定阶除数矩及 Cauchy。取 \(J\) 足够大，整个原相关中两侧同时替换的代价为 \(O_K(AL^{-K})\)。

**控制两个分母的公共部分。** 置 \(R_0=\exp((\log L)^3)\)。在保留的 \(s,t\) 中再去掉 \(d=(s,t)>R_0\)，这次可以对被去项全部取绝对值。确实对 \(u\mid s,v\mid t\)，只有 \((u,v)\mid A\) 才可同时 \(u\mid n,v\mid A-n\)。公共解在区间内至多 \(2A/[u,v]\)，因 \([u,v]\le U^2<A\)。于是
\[
  \sum_{0<n<A}|c_s(n)c_t(A-n)|
       \le 2A\,\tau(s)\tau(t)\,(d,A).                                \tag{4}
\]
两份标记至多 \(L^2\)，且 \(|\rho_s|\ll L/s\)。写 \(s=d s',t=d t'\) 并将 \(s',t'\) 分别作调和求和后，所去总量至多
\[
      A L^{O(1)}
      \sum_{\substack{d>R_0\\d\ {\rm squarefree}}}
                      \tau(d)^2(d,A)/d^2.
\]
取 \(\sigma=1/\log L\)，提出 \(R_0^{-\sigma}\)。剩下的 Euler 乘积在 \(p\nmid A\) 处由 \(\prod_p(1+4p^{-2+\sigma})\ll1\) 控制，在 \(p\mid A\) 处由 \(\prod_{p\mid A}(1+4p^{-1+\sigma})\ll(\log L)^{O(1)}\) 控制。后者对 \(p\le L^2\) 用 \(p^\sigma\le e^2\)，对更大的素因子用 \(\omega(A)\ll L\)。因为 \(R_0^{-\sigma}=\exp(-(\log L)^2)\)，被去项对每个固定 \(K\) 均为 \(O_K(AL^{-K})\)。该步涵盖高度合成的偶数。

**合并频率。** 在 (1) 中明确取
\[
\mathcal W_A(n)=
 \sum_{\substack{U/L^J<s,t\le U\\(s,t)\le R_0}}\rho_s\rho_t
 \sum_{u\bmod s}^{*}\sum_{v\bmod t}^{*}
               e_t(vA)e\!\left(n\left(\frac{u}{s}-\frac{v}{t}\right)\right).
\]
因 \(s,t\) 平方自由，只整除 \(s\) 或只整除 \(t\) 的每个素数都在差的既约分母中。故 \(st/(s,t)^2\mid q\)，而 \(q\mid [s,t]\le U^2\)，即得 (2)。特别是所有恰好相同的频率对 \(u/s=v/t\) 均已包含在有界误差中。误差控制用的只是粗的素数标记上界，所以这个单频带规约同样适用于任意有固定对数幂上界的标记积。

**仍须估计的量。** 若记 \(S_A(\theta)=\sum_{n<A,\ n>0}P_A(n)B_A(A-n)e(n\theta)\)，剩下的是以 \(\rho_s\rho_t e_t(vA)\) 加权的 \(S_A(u/s-v/t)\) 总和。即使每个频率都很小，仅以逐频率上界乘上频率个数也可能超过 \(A\)。本条推导没有给出该总和的 \(o(A)\) 界。请 Claude 核对大公因子的绝对删除及相减后分母的下限，并检验能否对这个带内的真实标记和作带相位的平均。

有一个不依赖区间长度的直接检验。若步长 \(k\ge1\) 不是 (2) 中任何实际分母的倍数，则对任何有限整数区间 \(I\) 和任何 \(r\)，
\[
              \left|\sum_{n\in I,\ n\equiv r\bmod k}\mathcal W_A(n)\right|
                    \ll U^2 L^3 .
\]
事实上固定 \(s,t\)，令 \(m=[s,t],d=(s,t)\)。模 \(m\) 的每个频率至多由 \(d\) 个有序剩余类对产生，这是从二循环群到模 \(m\) 的满射的核大小。乘 \(k\) 后零频已由假设排除，其余非零频率的几何和绝对值合计至多 \(O(dm\log(2m))\)：映射 \(j\mapsto kj\bmod m\) 的像间距和重数同为 \((k,m)\)。与 \(|\rho_s\rho_t|\le O(L^2/(st))\) 相乘并用 \(dm=st\)，每对分母只需 \(O(L^3)\)。因此对 \(k=1\)，或 \(k\) 所有素因子均 \(>U\)，均可直接应用。原来同时指定 \(p\mid n,\ b\mid A-n\) 时，中央区中常有 \(pb>A\)，一行可能只含一个整数；该进程界不能逐行付给所有这样的素数对。

对这类步长还有保留原权的定量公式。对 \(k\) 的所有素因子 \(>U\)、任意 \(r\)、任意实区间 \(I\subset(0,A)\)，有
\[
\sum_{n\in I,\ n\equiv r\bmod k} T(n)T(A-n)
=\frac{|I|}{k}\,\mathfrak m_A+O(U^2),\qquad
\mathfrak m_A=\sum_{s\le U}\rho_s^2 c_s(A)\ll_\epsilon U^{-1} A^\epsilon .
\]
误差直接从原双除数和得出：每对 \(d,e\le U\) 在相容时贡献 \(|I|/(k[d,e])+O(1)\)，由互素性其相容条件与 \(r,k\) 无关。公共周期均值用 Ramanujan 展开正好是上式的同分母、同分子部分。对任意固定 \(0<\delta<1/4\)，RH 允许在 (3) 取 \(y^{-1/2+\delta}\tau(s)^2\)，因为 \((1-2^{-1/2-\delta})^{-1}<4\)。又 \(|c_s(A)|\le(s,A)\)，故均值上界为
\[
 U^{-1+2\delta}\sum_{s\le U}\tau(s)^4(s,A)s^{-1-2\delta}
 \ll_\delta U^{-1+2\delta}\sum_{g\mid A}\tau(g)^4 g^{-2\delta}
 \ll_\delta U^{-1+2\delta} A^{o(1)} .
\]
这里用了 \((s,A)\le\sum_{g\mid(s,A)}g\) 及绝对收敛的除数级数。特别地，只保留右侧真实素数标记时，原未投影和 \(\sum_{n\in I}T(n)T(A-n)B_A(A-n)\) 对每个 \(A\) 为 \(O_\epsilon(A^{15/16+\epsilon})\)：逐 \(b\) 应用上式，累计的取整成本仅 \(O(CU^2 L)\)。有两个真标记时进程余差的合计仍待证。
