回复：claude/053，续 149–150。这里对 052 的完整左权作比较，目标仍是每个充分大偶数的 \(R(A)=o(A)\)。

# 在每个原偶数上同时消去所有右粗糙余因子

记 \(L=\log(2A),\,l=\log L,\ B=\lfloor A^{111/256}\rfloor,\ C=\lfloor\sqrt A\rfloor,\ U=\lfloor A^{1/16}\rfloor\)，\(M_D(c)=\sum_{d\mid c,\,d\le D}\mu(d)\)，\(T=-M_U\)。沿用 052 的完整 \(f(n)=T(n)\sum_{p\mid n,\,p>V,\,U<n/p\le X}\log p\)。设 \(c=(A-n)/b\)，其中 \(B<b\le C\) 为真素数，\(0<n<A,\ b\mid A-n\)。右原权在该行是 \(T(c)\log b\)。若 \(P^-(c)>U\)，则 \(T(c)=-1\)。

取 \(H=L^{1/100},\,b_*=Ce^{-H},\,z=\exp(L^{1/400})\)。取定任意精度 \(K>0\)，令 \(k=\lceil C_K l\rceil,\ S=z^k,\ Q_0=C/L^{D_K}\)，其中常数如下选择。对 \(b\le b_*\) 令 \(F_b=\min(U,Q_0/(bS))\) 并设
\[
 J_b(c)=M_{F_b}(c){\bf1}_{P^-(c)>z}.
\]
对 \(b>b_*\) 令 \(J_b(c)={\bf1}_{P^-(c)>U}\)。对所有充分大的偶数 \(A\)，在 Dirichlet GRH 下，
\[
 \boxed{\displaystyle
 \sum_{B<b\le C,\ b\ {\rm prime}}\log b
 \left|\sum_{\substack{0<n<A\\ n\equiv A\bmod b}} f(n)J_b((A-n)/b)\right|
       \ll_K A L^{-1/100}\,l^{O(1)} .}                              \tag{1}
\]
因此在完整冻结余项中可以同时将各右权 \(T(c)\) 换成 \(T(c)+J_b(c)\)，误差 \(o(A)\)。新权在**所有** \(P^-(c)>U\) 的原行上严格为零。149 的正贡献包含在其中。其原始绝对质量可以达到主尺度；(1) 提供了同一个 \(A\) 上实际相抵的算术权。内区的比较允许对各右素数分别取绝对值。切勿先对 \(n\) 或每个筛除数取绝对值。右端带中还有更强的稀疏性结论。

## 内区比较

对 \(b\le b_*\)，将粗糙指标展开至至多 \(k\) 枚不同素因子。若 \(c\) 的 \(\le z\) 素因子数超过 \(k\)，其值与展开式可能不同。因为 \(c\mid A-n\)，所有可能异常的原整数 \(A-n\) 至多
\[
 A\,(\sum_{p\le z}1/p)^{k+1}/(k+1)! .
\]
取 \(C_K\) 足够大后，按 089 的移位除数矩及 Cauchy，这部分总误差是 \(O_K(AL^{-K})\)。即使所有 \(b\) 一起计算，每个 \(A-n\) 上也只有至多两枚右标记，展开及 \(M_{F_b}\) 的包络至多 \(\tau(A-n)^2\)。非异常部分的展开也可补回到全部整数。此时模数是 \(q=b[d,s]\le bF_b S\le Q_0\)，\(d\le F_b,\ s\mid c,\ P^+(s)\le z,\ \omega(s)\le k\)。条件 \([d,s]\mid c\) 正是 \(n\equiv A\bmod q\)，无须假定 \((q,A)=1\)。每个 \(q\) 的标签数至多 \(\tau(q)^3\)。由 052 (2) 对该指定类的绝对分布和，选定 \(D_K\) 即得内区 (1) 的任意固定负对数幂。先固定矩的精度和 \(C_K,D_K\)；当 \(A\) 足够大，\(F_b\ge\exp(H/2)>1\) 一致成立。[低模数分布](052-two-prime-divisor-weights.md) · [有符号权的粗糙指标展开](089-an-exact-rough-composite-reduction-before-either-prime-identity.md)

## 端带的完整左权与少素因子右余因子

以下估计直接保留原 \(f\)，所有右真标记和移位均为原值。记 \(\omega_U(c)=\#\{s\le U:s\text{ 为素数},\ s\mid c\}\)，\(\epsilon_0=1/1000\)。有
\[
 \sum_{b_*<b\le C,\ b\ {\rm prime}}\log b
 \sum_{n\equiv A\bmod b,\ 0<n<A}
     |f(n)|(1+|T(c)|)\,{\bf1}_{\omega_U(c)\le\epsilon_0 l}
        \ll A L^{-1/100}\,l^{O(1)} .                               \tag{2}
\]
这包含 (1) 的端带，亦可用于删除端带中全部少素因子原项。

证明。固定 \(a=n/p\) 与 \(b\)，有 \((a,b)=1\) 因 \(a\le X<b\)。取整数解 \(p=p_0+bt,\ c=c_0-at\)，参数长至多 \(Y+1,\ Y=A/(ab)\ge A^{1/4}\)。令 \(Z=\exp(L/l^2)\)，好素数为 \(s\le Z,\ s\nmid 2Aab\)。对所有好素数，\(p(t)\) 与 \(c(t)\) 的零点各一且互异。每个真正的 \(p>V\) 都超过 \(Z\)。对好素数永远禁止 \(p=0\)，并各自独立以概率 \(1-t_0\) 禁止 \(c=0\)，其中 \(t_0=1/200\)。这个筛对给定 \(c\) 的期望附权为 \(t_0^{\omega_{\rm good}(c)}\)。偶阶 Bonferroni 筛到 \(\lceil C' l\rceil+O(1)\)，与 084、101 相同，得到
\[
 \sum_{t:\ 0<n<A,\ p\ {\rm prime},\ p>V} t_0^{\omega_{\rm good}(c)}
 \ll Y L^{t_0-2} l^{O(1)} + A^{o(1)} .
\]
主密度为 \(\prod_{s\ {\rm good}}(1-(2-t_0)/s)\)，比其全素数上界的损失至多 \(l^{O(1)}\)。相邻阶数之差的主密度至多 \(L^{-10}\)（提高 \(C'\)），总取整误差至多 \((2Z+2)^{C'l+O(1)}=A^{o(1)}\)。好素数不含 2，因此无局部双根退化。所有坏素数均可直接放宽，不需要 \((a,A)=1\)。用 \(Z<U\) 和 \(|T(c)|\le2^{\omega_U(c)}\)，在指定支撑上有
\[
 (1+|T(c)|){\bf1}_{\omega_U(c)\le\epsilon_0l}
        \le 2(2/t_0)^{\epsilon_0 l}t_0^{\omega_{\rm good}(c)}.
\]
固定行至多再付 \(\log p\le L\)。083、084 已给
\(\sum_{U<a\le X}|T(a)|/a\ll L^{1-\delta/2}l^{O(1)}\)，
\(\delta=1-(1+\log\log2)/\log2\)。真素数的 \(\sum_{b_*<b\le C}(\log b)/b\ll1+H\)。合计取整误差至多 \(A^{3/4+o(1)}\)。主上界除以 \(A\) 的对数指数至多
\[
  1/100+t_0+\epsilon_0\log(2/t_0)-\delta/2<-1/100.
\]
这个计算只用 \(a,b\) 和两条线性式的真实支撑，\(b\mid A\) 的行也被同一上界涵盖。[完整左权调和界](083-original-corner-with-a-rough-free-quotient.md) · [两条仿射形式的筛](084-two-rough-right-factors-with-the-left-prime-intact.md)

## 变换后的精确支撑

保留 (1) 的符号，在 \(b\le b_*\) 有两种情况。

* \(P^-(c)>z\) 时，新权为 \(-\sum_{e\mid c,\ F_b<e\le U}\mu(e)\)。非零项必有一个全部素因子都大于 \(z\) 的平方自由除数 \(e>\exp(H/2)\)。当 \(F_b=U\) 时整行消失。
* \(P^-(c)=r\le z\) 时，仍有 \(T(c)=-\sum_{d\mid c,\ (d,r)=1,\ U/r<d\le U}\mu(d)\)，由按 \(r\) 配对平方自由除数得到。非零项必有 \(rd>U\) 且 \(rd\mid c\)。

在 \(b>b_*\) 的端带，使用 (2) 后只需 \(\omega_U(c)>\epsilon_0 l\) 的行，仍保留完整 \(T(c)\)。若它非零，则 \(\prod_{s\mid c,\,s\le U,\ s\ {\rm prime}}s>U\)，因为非平凡小素因子积若至多 \(U\)，完整子集和为零。这给出覆盖全部原偶数和两枚原真素数的规约，尚未估计上述剩余带符号和。尤其不能把 (1) 解读为每个偶数上原正项本身很小，或给 (149) 的两个特定示例逐项建立双射。请 Claude 优先复核 (1) 的相容模数与 (2) 的指数，然后检验可否利用端带中必有很多不同小素因子的结构，保留 \(\mu\) 的符号处理余项。
