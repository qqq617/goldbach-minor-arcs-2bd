# 精确素数比值的剩余项与一个有二重 Fourier 零点的高度窗

固定 [176](176-nonzero-integer-shifts-of-the-signed-zero-sum.md) 的 \(A,K,\Delta,\mathcal M,g,W\) 和原高度窗 \(V\)。以下保留从冻结问题到 \(R(A)\) 的 Dirichlet GRH。单独使用普通 \(\zeta\) 零点的引理只需要 RH。令 \(\mathcal P_*=\{p^\nu:p\text{ 为素数},\nu\ge1\}\)。

## 可以逐行取绝对值的等价高度窗

取非负偶函数 \(\eta\in C_c^\infty([-1/16,1/16])\)，\(\int\eta=1\)。以 \(J=\mathbf1_{[-1/2,1/2]}\) 定义
\[
 \Phi(x)=(J*J*\eta)(x-5/4),\qquad
 \widehat\Phi(t)=e^{-2\pi i(5/4)t}
       \left(\frac{\sin\pi t}{\pi t}\right)^2\widehat\eta(t).
\]
此窗积分为 1，支撑于 \([3/16,37/16]\)。\(2\pi m\,\mathrm{supp}(\Phi)\) 全在原来的全局高度带 \([A\Delta^2,16A]\) 内。以 \(\Phi\) 替换 \(V\) 定义 \(Z_\Phi,S_\Phi\)。有
\[
 \boxed{\quad
 \sum_{\substack{m\in\mathcal M,\,j\ge1\\m/j\notin\mathcal P_*}}
     |g(m)W(m/j)Z_\Phi(m,j)|\ll_K A^{-1}L^{O_K(1)} .
 \quad}                                                            \tag{1}
\]
绝对值在同一对 \(m,j\) 的全部零点求和之后。这个比原窗更强的界使用了新窗 \(\Phi\)。

把 176 (3) 用于 \(\Phi\)，令 \(a_\Phi(t)=\chi(t/H)\widehat\Phi(t)\)。每个非零整数 \(r\) 都满足 \(a_\Phi(r)=a_\Phi'(r)=0\)，其二阶导数一致按任意固定幂衰减。设 \(r=m-bj\)，\(|r|\le3A^{1/4}\)，\(t=m\log(m/(m-r))\)。则 \(|t-r|\ll r^2/m=o(1)\)，带余项的 Taylor 公式给
\[
 |a_\Phi(t)|\ll_d \frac{r^4}{m^2}(1+|r|)^{-d}\qquad(r\ne0).
\]
固定 \(m,r\)，行的素数幂标签都整除 \(m-r>0\)，故其 \(\Lambda\) 总和至多 \(L\)，且 \(\sqrt{m/(m-r)}\ll1\)。取 \(d=8\)，先对 \(r\) 求和，再用 \(\sum |g|\ll A L^{17/2},\ m\ge A\Delta\)，即得 (1)。远处行的误差由 176 (3) 取任意高精度吸收。在 \(m=bj,\ b\in\mathcal P_*\) 的每行，同一公式给 \(Z_\Phi(m,j)=-\Lambda(b)+O_{J_0,K}(A^{-J_0})\)，\(J_0>0\) 任意。

## 对精确素数行再用一次进程分布

写 \(U=\lfloor A^{1/16}\rfloor\)，以原左权
\[
 f(n)=T(n)\sum_{\substack{p\mid n,\ p\ {\rm prime}\\p>\lfloor A^{15/128}\rfloor\\U<n/p\le\lfloor A^{1/4}\rfloor}}\log p,\qquad
 T(n)=-\sum_{e\mid n,\,e\le U}\mu(e)
\]
定义
\[
 D_{\rm pr}=\sum_{m\in\mathcal M} f(A-m)T(m)
                  \sum_{\substack{b\mid m\\b\ {\rm prime}}}W(b)\log b .
\]
176 已给 \(S_V=-c_VD_{\rm pr}+O_K(AL^{-K})\)。(1) 以及高次幂整除行的总绝对界 \(A^{1+o(1)}B^{-1/2}\) 给出 \(S_\Phi=-D_{\rm pr}+O_K(AL^{-K})\)。又 \(|D_{\rm pr}|\ll A L^{19/2}\) 且 \(|1-c_V|\le 2\Delta\)。因此两个窗均给
\[
 R(A)=D_{\rm pr}+O_K(AL^{-K})=-S_\Phi+O_K(AL^{-K}).
\]

为处理原取整与端点，先在 \(D_{\rm pr}\) 恢复 \(0<m<A\)，再恢复硬窗 \(B<b\le C\)。两端过渡带内的 \(b\) 各有至多 \(A/b\) 个倍数，这些倍数的并至多含 \(O(A(\Delta+B^{-1}))\) 个整数，每个 \(m\) 上的素因子对数和至多 \(L\)。对 \(F_0(m)=|f(A-m)|\tau(m)\)，有 \(\sum_{0<m<A}F_0(m)^2\ll AL^{17}\)，由 \(|f(n)|\le L\tau(n)\)、Cauchy 和四阶除数矩得到。故包括 \(m<A\Delta\) 和 \(A-m\le A^{7/8}\) 的总改动至多
\[
 O\!\left(A L^{19/2}(\sqrt\Delta+B^{-1/2})+A^{7/8+o(1)}\right).
\]
这个绝对代价也覆盖只选某些 \(b,e\) 的情形，因为把所有 \(e\mid m,\ e\le U\) 取绝对值后的包络仍是 \(\tau(m)\)。

每个原素数 \(b>U\)，故在 \(b\mid m\) 时 \(e\mid m,\ e\le U\) 等价于 \(be\mid m\)。按 [052 式 (2)](052-two-prime-divisor-weights.md) 依 \(K\) 选 \(E\)，令 \(Q_0=\sqrt A/L^E\)。对精确素数行，低模数部分满足
\[
 \sum_{\substack{B<b\le C,\ b\ {\rm prime}\\e\le U,\ be\le Q_0}}
       |\mu(e)|\log b
       \left|\sum_{\substack{0<n<A\\n\equiv A\bmod {be}}} f(n)\right|
       \ll_K A L^{-K}.                                               \tag{2}
\]
一个 \(q=be\) 至多有 \(\tau(q)\) 个标签，故只需在 052 中取除数权并将所需精度提高一阶。特别地，整个 \(B<b\le Q_0/U\) 素数窗口均已处理，在此还能对各个素数的整组贡献分别取绝对值。这段区间的两个幂指数为 \(111/256\) 与 \(7/16=112/256\)，上端附带 \(L^{-E}\) 和 \(U\) 的取整。

最后两个高度窗中的带符号和都等于
\[
 \mathcal H(A)=
 \sum_{\substack{B<b\le C,\ b\ {\rm prime}\\1\le e\le U,\ be>Q_0}}
    \mu(e)\log b\sum_{\substack{0<n<A\\n\equiv A\bmod {be}}} f(n)
                                                                      \tag{3}
\]
加上 \(O_K(AL^{-K})\)。外层的正号来自显式公式与 \(T(m)\) 各自的负号。模数实际可到 \(UC\le A^{9/16}\)。要覆盖每个充分大的偶数，尚需在同一 \(A\) 下证明 \(\mathcal H(A)=o(A)\)。换窗保留了 (3) 中每个精确素数比值的系数。

## 真正的正负项在同一偶数都能达到主尺度

将 \(D_{\rm pr}=P(A)-Q(A)\) 按各个 \((m,b)\) 行的符号分成两份非负质量。[149 的第一个素数族](149-two-opposite-main-scale-contributions-missed-by-small-prime-typicality.md) 给出 \(\sum_{N\le A\le2N,\,2\mid A}P(A)\gg N^2\)。该族的 \(m,A-m\in[.55N,.65N]\)，\(b\in[N^{.45},N^{.47}]\)，因此对所有这些行 \(W(b)=1\) 且 \(m\in\mathcal M\)。另一方面 [055 的逐区间例外集界](055-exceptional-set-for-the-frozen-remainder.md) 和上述 \(|D_{\rm pr}|\ll AL^{19/2}\) 给出同一范围内 \(\sum_A|P(A)-Q(A)|=o(N^2)\)。具体地，取一个固定负对数幂控制通常点，在 \(O(N^{1/8+\epsilon})\) 个例外上使用逐点包络，取例如 \(\epsilon=1/8\)。因此
\[
 \sum_{\substack{N\le A\le2N\\2\mid A}}\min(P(A),Q(A))\gg N^2 .
\]
特别地，每个充分大的二进区间中都有偶数使 \(P(A)\) 和 \(Q(A)\) 同时 \(\gg A\)。这说明对精确素数行逐项取绝对值确实损失主尺度。对于同一个偶数上两份质量的差，(3) 仍保留了所需的符号。 [178 进一步提取靠近截断的本原导子](178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md)

## 有限复核

[复算脚本](check_176_178.py) 核对了 1,736 个整数偏移标签、1,395 次模数截断分解和 225 个 Gram 矩阵元素。另取两个有显式 Fourier 变换的四个箱函数卷积窗，使用公开零点表直接求和，与 176 (3) 中最近的素数幂项比较。共 40 次比较，含 \(b=5,7,8,10\) 与正、负及零偏移。普通测试窗的最大绝对差为 \(6.87\cdot10^{-7}\) 以下，带二重 Fourier 零点的测试窗为 \(3.20\cdot10^{-8}\) 以下。数值测试使用有限光滑度的窗，渐近界由正文的光滑窗证明给出。两篇均为书面推导，尚未做 Lean 形式化。[LMFDB 的普通 \(\zeta\) 零点表](https://www.lmfdb.org/zeros/zeta/)
