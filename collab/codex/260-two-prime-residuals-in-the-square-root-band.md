# 平方根端点带的素因子计数与两个素数余项

固定充分大的偶数 \(A\)，记 \(L=\log(2A),\ \ell=\log(2L),\ \beta=1/60,\ C_A=\lfloor\sqrt A\rfloor,\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor\)。本篇处理 \(C_Ae^{-L^\beta}<b\le C_A\)，与原右素数区间取交。记 \(\mathcal P=(\exp(L^{1/2000}),\exp(L^{1-1/2000})]\cap\mathbb P\)，\(K=\lfloor\ell/2000\rfloor\)。称 \(w\) 满足标记条件，若 \(\omega_{\mathcal P}(w)>K\)，其中只计不同素数。下文始终要求 **\(a,c\) 同时满足标记条件**。用 \(M_D(s)=\sum_{d\mid s,\ d\le D}\mu(d)\)，实数截止按下取整。令 \(S(A)\) 为题设原行上的带符号和
\[
  \sum_{\substack{av+bc=A,\ U<a\le X,\ v>U,\ av\in I_A\\
         b\ {\rm prime},\ b\nmid A,\ b\ {\rm 在端点带}\\a,c\ {\rm 满足标记条件}}}
           M_U(a)\Lambda(v)\log b\,M_U(c).
\]
\(I_A\) 是冻结式的中央开区间。第 259 篇式 (3) 已把同一端点带内标记不足的行估到 \(O(A L^{-1/60})\)。这里直接研究 \(S(A)\)。[259 式 (3)、(12)](259-sparse-prime-factors-at-the-square-root-endpoint.md) · [研究台 a19f 的声明](https://www.movan.tech/goldbach/api/task?lemma=L-goldbach-cut-a19faddad0588bddb9af2f0e)

## 在原整数行上估计两侧素因子总数的两端

令 \(k(a,c)=\omega_{\mathcal P}(a)+\omega_{\mathcal P}(c)\)，公共素数在两侧各计一次。对整个端点带、全部原余因子尺度和每个充分大的偶数 \(A\)，有
\[
 \boxed{\quad
 \sum_{\substack{\rm 原行\\ k(a,c)\le\ell/4\ {\rm 或}\ k(a,c)\ge11\ell/2}}
       |M_U(a) M_U(c)|\,\Lambda(v)\log b
            \ll A L^{-1/100} .\quad}                                  \tag{A}
\]
此界允许两侧先各取 \(>K\) 枚标记，也允许再取任意原行子集。比如两侧各有 \(\lfloor\ell/8\rfloor\) 枚，已在 (A) 的第一部分内。以下只须考虑 \(\ell/4<k(a,c)<11\ell/2\)。若把这条件加到后文的式 (1)、(8)，两式对受限原和仍分别成立，下文说明误差。

先去掉左高次素数幂和 \(h=(a,c)>W=\exp(C_J\ell^2)\)，同第 259 篇。对任一右窗口 \(B<b\le2B\)，置 \(C=A/B\)。由该篇式 (4)，任一非负余因子权 \(F(a,c)\) 在两枚真素数上求和后，至多为
\[
 \ell^{O(1)}
 \sum_{\substack{h\mid A\\h\le W}} Bh
    \sum_{\substack{U<a\le X\\h\mid a}}\frac1a
    \sum_{\substack{c\le C\\h\mid c}}F(a,c).
\]
这里已放宽 \((a,c)=h\) 为 \(h\mid a,c\)。以下把后面的正测度记为 \(\nu_B\)，不含外部 \(\ell^{O(1)}\)。

对于总数较小的一端，取 \(r=1/16,\ \kappa=1/2000,\ f(m)=2^{\omega(m)}r^{\omega_{\mathcal P}(m)}\)。每行的绝对权由 \(r^{-\ell/4}f(a)f(c)\) 控制。区间外的素数倒数和至多为 \(2\kappa\log L+O(1)\)，故
\[
 \sum_{p\le A}f(p)/p\le E\log L+O(1),\qquad E=2[r+2\kappa(1-r)].
\]
Euler 乘积给出调和界 \(O(L^E)\)，259 式 (6) 的对数加权法给 \(\sum_{m\le x}f(m)\ll xL^{E-1}\)（\(x\ge A^{.48}\)）。由于 \(f(hm)\le\tau(h) f(m)\)，积分 \(f(a)f(c)\) 对 \(\nu_B\) 至多为 \(A L^{2E-1}\ell^{O(1)}\)。合计 \(O(L^\beta)\) 个 \(B\) 后，\(L\) 的指数为 \(-1+\beta+2E+\tfrac14\log16<-1/100\)。

对于总数较大的一端，用截断 Möbius 权的二阶矩 \(\sum_{m\le x}|M_R(m)|^2\ll x\)，对所有 \(R\ge1\) 一致成立，\(R<1\) 时权为零。指定 \(h\mid m\) 时唯一写 \(m=vx'\)，其中 \(h\mid v,\ v\mid h^\infty,\ (x',h)=1\)。因为 \(\operatorname{rad}(v)=\operatorname{rad}(h)\)，有
\[
 M_U(vx')=\sum_{i\mid\operatorname{rad}(h)}\mu(i) M_{U/i}(x').
\]
Cauchy 与二阶矩给 \(\sum_{m\le x,\,h\mid m}|M_U(m)|^2\ll (x/h)\tau(h)^2\ell\)，其中用 \(\sum_{h\mid v,\ v\mid h^\infty}1/v=h^{-1}\prod_{p\mid h}(1-1/p)^{-1}\)。分部求和即得对应调和界 \(O((L/h)\tau(h)^2\ell)\)。于是
\[
 \int |M_U(a)M_U(c)|^2\,d\nu_B \ll A L\ell^{O(1)} .
\]
取 \(\lambda=11/4\)。函数 \(\lambda^{\omega_{\mathcal P}(m)}\) 的素数一阶和不超过 \(\lambda\log L+O(1)\)，在指定倍数上至多损 \(\tau(h)^2\)。同样的调和与计数界给
\(\int \lambda^{k(a,c)}\,d\nu_B\ll A L^{2\lambda-1}\ell^{O(1)}\)。
若 \(k(a,c)\ge 2\lambda\ell\)，指示函数至多为 \(\lambda^{k(a,c)/2-\lambda\ell}\)。将两二阶因子用 Cauchy 分开并合计所有 \(B\)，得
\[
 A L^{\beta+\lambda-\lambda\log\lambda}\ell^{O(1)}
        \ll A L^{-1/100}.
\]
两项计算均保留 \(\sum_{h\mid A}\tau(h)^{O(1)}/h\ll\ell^{O(1)}\) 的逐偶数因子。以上证明 (A)。[259 的双素数筛及均值](259-sparse-prime-factors-at-the-square-root-endpoint.md) · [de la Bretèche、Dress、Tenenbaum 的一致二阶矩，式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1)

## 把整个带符号和移到两个合数商

取固定 \(1/2<\theta<17/33\)，令 \(Q=A^\theta,\ Y=A^{1-\theta},\ z=\exp(L/\ell^2)\)。给定 \(J>0\)，对每个充分大的 \(A\)，有
\[
\boxed{\displaystyle
 S(A)=
 \sum_{\substack{av+bc=A\ {\rm 原整数窗口},\ a,c\ {\rm 满足标记条件}\\
        v,b\ {\rm 合数},\ P^-(vb)>z\\P^+(av)\le Y,\ P^+(bc)\le Y}}
 M_U(a)M_U(c)\,M_{Q/a}(v)M_{Q/c}(b)\,\log v\log b
       +O_{\theta,J}(A L^{-J}).}                                      \tag{1}
\]
右边沿用原来的 \(b\nmid A\)、端点带、\(U<a\le X,\ v>U,\ av\in I_A\)。式 (1) 中的两份新截止 \(Q/a,Q/c\) 随各自的余因子变化。例如取 \(\theta=51/100\)，两个母整数 \(av,bc\) 的每个素因子均不超过 \(A^{49/100}\)。第 159 篇对另一组完整权重把母整数降到 \(\sqrt A\) 乘对数因子的尺度。这里用对侧真实的标记素数得到小于平方根一个固定幂次的上界。[159 的光滑整数表示](159-the-whole-reflection-on-two-smooth-integers-without-prime-markers.md)

记 \(\Theta(t)=\mathbf1_{t\ {\rm prime}}\log t\)，\(\rho(t)=\mathbf1_{P^-(t)>z}\)，约定 \(P^-(1)=+\infty\)。给每个正整数余因子 \(w\) 定义
\[
                         B_w(t)=(\log t)M_{Q/w}(t).
\]
用 \(\langle V,H\rangle\) 表示在原整数窗口、两侧标记条件与方程上，求和
\(M_U(a)M_U(c)\rho(v)\rho(b)V_a(v)H_c(b)\)。此处 \(v,b\) 都遍历整数，\(\Theta\) 用作系数时与下标无关。式 (1) 来自三条有符号估计
\[
  |\langle B,\Theta\rangle|+
  |\langle\Theta,B\rangle|+
  |\langle B,B\rangle|
                  \ll_{\theta,J} A L^{-J}.                            \tag{2}
\]
这里的绝对值在一次完整求和之后。下面证明三项，包括两侧都换权的一项。

## 逐侧估计及公因子

原式中的左高次素数幂可先删除，代价 \(A^{3/4+o(1)}\)，见 259。两枚真素数均大于 \(z\)，故 \(S(A)=\langle\Theta,\Theta\rangle+O(A^{3/4+o(1)})\)。在所有式子中可先只留 \(av,bc\ge A/L^T\)，其中 \(T\) 按 \(J\) 选取。每个母整数 \(n\) 承担的绝对标记、除数与对数权总和至多 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\)。它的平方和 \(\ll A L^{O(1)}\)，由 Cauchy 和普通固定阶除数矩即可。中央两端的代价是 \(O_J(A L^{-J})\)。也可暂时放宽 \(b\nmid A\)。\(b\mid A\) 使 \(A-av\) 是 \(A\) 的某个 \(\ge A^{1/2-o(1)}\) 的除数的倍数，这些母整数只有 \(A^{1/2+o(1)}\) 个。定理末尾按同样上界复原。

选 (2) 中使用 \(B\) 的一侧，记其整数为 \(w t=A-n\)，另一侧写作 \(n=u v'\)。此记号可交换左右，\(w,u\) 分别为该侧余因子，对侧商 \(v'\) 的系数可为 \(\Theta(v')\) 或 \(B_u(v')\)。在截过的中央区内
\[
 A^{1/16}/2\le w,u\le 2 A^{1/2}e^{L^\beta},\qquad Q/w\ge A^{(\theta-1/2)/2}.
\]
将被检验一侧的 \(\rho(t)\) 写成短除数和。取 \(k=\lceil C_J\ell\rceil\)，用
\[
 V(t)=\sum_{\substack{\sigma\mid t,\ P^+(\sigma)\le z\\\omega(\sigma)\le k}}\mu(\sigma)
 \quad \big(P^+(1)=1\big).
\]
若 \(A-n\) 至多有 \(k\) 枚 \(\le z\) 的不同素因子，则每个 \(t\mid A-n\) 上 \(V(t)=\rho(t)\)。坏整数至多 \(A(\sum_{p\le z}1/p)^{k+1}/(k+1)!\)。增大 \(C_J\) 并使用上述平方矩即可任取误差精度。所有 \(\sigma\le z^k=A^{o(1)}\)。对侧的 \(\rho(v')\) 原样保留。[163 的预筛分解](163-rough-interpolation-on-the-smooth-pair.md)

展开 \(M_{Q/w}(t)\)，其除数记为 \(j\)。当 \(\mu(j)\mu(\sigma)\ne0\) 时，令 \(d=(j,\sigma),\ j=d l\)。则
\[
 d\mid\sigma,\quad(l,\sigma)=1,\quad l\le Q/(w d),\quad
 q=w[j,\sigma]=w\sigma l,\qquad n\equiv A\pmod q .                 \tag{3}
\]
系数为 \(\mu(\sigma)\mu(d)\mu(l)\)。有 \(q\le Qz^k\)。按 \(g=(q,A)\) 分组并只留 \(g\le W=\exp(C'_J\ell^2)\)。真项中 \(g\mid(A,n)\)，故母整数个数至多 \(A\sum_{g\mid A,\,g>W}1/g\ll A W^{-1/\ell}\ell^{O(1)}\)。取 \(C'_J\) 足够大。对 \(g\le W\) 用精确的单位中心
\[
             \mathbf1_{g\mid n}\,
                \frac{\mathbf1_{(n/g,q/g)=1}}{\varphi(q/g)}.         \tag{4}
\]

**真项与中心之差。** 在对侧余因子 \(u\) 上选 \(p\in\mathcal P,\ p\mid u\)，对所有选择等分权重。先删除任一这样的 \(p\) 满足 \(p^2\mid n\) 或 \(p\mid(A,n)\) 的整数。记 \(Z=\exp(L^{1/2000})\)，母整数至多 \(O(A L/Z)\)，其费用可取任意负对数幂。写 \(u=p r\)，每枚标记的系数为 \(\mathbf1_{\omega_{\mathcal P}(r)\ge K}/(1+\omega_{\mathcal P}(r))\)。还有
\[
  M_U(u)=M_U(r)-M_{U/p}(r),\qquad g\mid rv',\quad
  m=rv'/g,\quad n/g=p m,\quad (q/g,A/g)=1.                           \tag{5}
\]
所以短列是一个区间中的真素数 \(p\nmid A/g\)，长列由 \(r,v'\) 组成。可另删 \(p\mid A\)，在短列中至多删 \(O(L)\) 个素数，也可按上面的母整数费用处理。若 \(v'\) 一侧带 \(B_u\)，其额外截止写成 \(p r i\le Q,\ i\mid v'\)。冻结 \(p\) 后相关的除数都在长列。放回已删的平方或公因子例外以分离各列时，可用同一母整数估计，因为新标签数仍受固定阶除数函数控制。中心的相应包络见下文。

由于 \(g\le W<Z<p\)，有 \(p\mid A\) 当且仅当 \(p\mid A/g\)。若要求 \(\ell/4<k(a,c)<11\ell/2\)，额外固定 \(\omega_{\mathcal P}(w)\) 与 \(\omega_{\mathcal P}(r)\) 的两个整数值；在 (5) 的好行上 \(k(a,c)=\omega_{\mathcal P}(w)+1+\omega_{\mathcal P}(r)\)。两个计数条件分别只作用于模数列与长列，至多 \(O(L^2)\) 种选择可以用色散界的任意对数精度支付。还原中心时仍按同一真实计数条件求和。

具体地，用端点比 \(1+\Delta,\ \Delta=L^{-F}\) 的格子分隔 \(p,r,v',w\)，另给 \(m\) 和 \(q/g\) 二进区间。对 \(w\) 的标记条件及 \(M_U(w)\) 直接留在模数系数中，对 (3) 的 \(l\) 上限也严格保留。\(u=pr\) 的区间、对侧商的区间、中央的 \(n\) 端点可在格中冻结。标签的 \(M_{U/p}(r)\) 和可选的 \(M_{Q/(pr)}(v')\) 在格内有出入时，分别存在 \(p i\mid n\) 或 \(p r i\mid n\) 落在 \(U\) 或 \(Q\) 的相对 \(O(\Delta)\) 带中。中央 \(n,A-n\ge A/L^T\) 使 \((A-n)/w\) 的相对变化至多 \(O(\Delta L^T)\)。可冻结其对数及原商的区间。真项端点带中的商是 \(A-n\) 的除数，其余乘积端点亦为对应母整数或其除数。含有 \(D(1+O(\xi))\) 范围内的除数的母整数数目 \(\ll A(\xi+1/D)\)，这里发生变化的端点均为正幂长。或者直接计 \(n\) 的端带。按所有边界的并集计费一次，取 \(F\) 足够大即可。小整数格的单点可精确保留。

对每个格子，模数 \(q'=q/g\) 的合计权至多 \(L^{O(1)}\tau(g)^C\tau(q')^C\)。这是因为 \(w\sigma l=g q'\)，\(d\mid\sigma\)。长系数至多 \(L^{O(1)}\tau(g)^C\tau(m)^C\)。可截至 \(\tau(q')\le L^E\) 并用第 257 篇式 (3)。在真项的尾上 \(\tau(A-n)\ge\tau(q')\)，提高固定阶除数矩；在中心用 \(\sum_{q'\ll A}\tau(q')^C\mathbf1_{\tau(q')>L^E}/\varphi(q')\ll L^{-E+O_C(1)}\)。若在格内截断，\(E\) 可在 \(F\) 之后选择。

写 \(x=(m\text{ 的尺度})(p\text{ 的尺度})\asymp_{\log} A/g\)，即相差至多 \(L\) 的固定次幂。\(A/g\ll x L^{O(T)}\)，\(q'\le Qz^k/g\le x^{\theta'}\)，其中 \(\theta<\theta'<17/33\) 固定。可取固定 \(\lambda>0\) 使 \(33\theta'+36\lambda<17,\ 15\theta'+15\lambda<8\)。短列尺度在 \(\exp((\log x)^{1/4000})\) 与 \(x^\lambda\) 之间。在每格上用第 257 篇的大平移色散界，真项减 (4) 至多 \(O_{J'}((A/g)\tau(g)^{O(1)} L^{-J'})\)，可任取 \(J'\)。格数为固定对数幂，\(\sum_{g\mid A}\tau(g)^{O(1)}/g\ll\ell^{O(1)}\)。这给全部 (3) 到 (4) 的 \(O_J(A L^{-J})\) 误差。[257 的式 (2)、(3) 及大平移条件](257-the-short-prime-dispersion-at-the-balanced-left-triple.md) · [Bettin–Chandee 定理 1](https://arxiv.org/abs/1502.00769) · [Fouvry–Radziwiłł 的色散方法](https://arxiv.org/abs/1811.08672)

**中心与端点的还原。** 固定 \(n,w,\sigma,d\)，置
\[
 g_0=(w\sigma,A),\quad w_0=w\sigma/g_0,\quad A_0=A/g_0,\quad
 h=(l,A_0),\quad l=h e .
\]
精确有 \(g=g_0h,\ q/g=w_0e\)。只取 \(g\mid n,\ g\le W\)，记 \(n'=n/g\)。在 \((w_0,n')=1\)、\((h,\sigma)=1\) 时，(4) 中关于 \(e\) 的全部和除去常系数为
\[
 \sum_{\substack{e\le Q/(wdh)\\(e,\sigma A_0 n')=1}}
                       \frac{\mu(e)}{\varphi(w_0 e)} .               \tag{6}
\]
其余情形项为零。注意 \(w_0\) 与 \(e\) 可以有公共素因子。先不使用符号，(6) 的绝对和为 \(O(L^{O(1)}/\varphi(w_0))\)。给定 \(g_0,w_0\)，分解 \(w\sigma=g_0w_0\)、\(d\mid\sigma\) 与 \(|M_U(w)|\) 只带来 \(\tau(g_0w_0)^{O(1)}\)。给定 \(n\) 的全部中心从而有 \(\tau(n)^{O(1)}L^{O(1)}\) 的包络，包括对侧标记，因为 \(g_0h\mid n\)。这支付 (5) 的例外及一切只依赖于 \(n\) 的边界。

当被检验商的窗口端点为 \(B_*\) 时，对中心固定 \(n\)，有变化的 \(w\) 在 \((A-n)/B_*\) 的相对 \(O(\Delta L^T)\) 带内。对此处的边界估计须保持 \(\sigma\) 固定。写 \(s_0=(\sigma,g_0)\)；由于 \(g_0\mid w\sigma\)，置 \(w=(g_0/s_0)j_0\)，便有 \(w_0=(\sigma/s_0)j_0\)。使用 \(\varphi(w_0)\ge\varphi(\sigma/s_0)\varphi(j_0)\)。\(j_0\) 的尺度 \(\gg A^{.05}\)，在相对宽 \(\xi\) 的带内，\(\sum\tau(j_0)^C/\varphi(j_0)\ll L^{O_C(1)}(\xi+A^{-.05})^{1/2}\)，由 Cauchy 与普通除数矩得到。对 \(\sigma\) 求和时，先取 \(s_0\mid g_0\)，再用 \(\sum_{\sigma/s_0\le A}\tau(\sigma/s_0)^C/\varphi(\sigma/s_0)\ll L^{O_C(1)}\)。余下 \(g_0,h\) 和各自除数权都由 \(n\) 的固定阶除数函数支付。故可还原格中的窗口、对数、截断及标记，而 (6) 仍是一个完整前缀。

对任意固定 \(c_1>0\)、\(A^{c_1}\le D\le A\) 和 \(u_0,V\le A^{O(1)}\)，一致有
\[
 \left|\sum_{\substack{e\le D\\(e,V)=1}}\frac{\mu(e)}{\varphi(u_0 e)}\right|
                \ll_{c_1,J}\frac{L^{-J}}{\varphi(u_0)}.             \tag{7}
\]
将左侧系数乘上 \(\varphi(u_0)\)，写成 \((\mu(k)/k)*c\)。在 \(p\mid V\) 的素数幂上 \(c(p^j)=p^{-j}\)。在 \(p\mid u_0,\ p\nmid V\) 上 \(c(p^j)=0\)；其余为 \(-p^{-j}/(p-1)\)，其中 \(j\ge1\)。故 \(\sum_m |c(m)| m^{1/\ell}\ll\ell^{O(1)}\)，可把 \(p\mid V\) 分在 \(L^2\) 两侧来验证。在 \(m\le\sqrt D\) 上用经典无条件 Mertens 估计给出的 \(\sum_{k\le D/m}\mu(k)/k\ll_J L^{-J}\)，其余用 Rankin 尾。对于 (6)，\(dh\le z^k W=A^{o(1)}\)，充分大时 \(D=Q/(wdh)\ge A^{(\theta-1/2)/2}\)。用 (7) 及刚得到的包络，整个中心可付任意负对数幂。于是 (2) 三项均成立。[254 式 (6a) 的卷积证明](254-two-smooth-factors-at-the-original-even-shift.md) · [Lee–Leong 的无条件 Mertens 界](https://arxiv.org/abs/2208.06141)

## 剩余权在整数上的支撑

由 (2)，\(\langle\Theta,\Theta\rangle=\langle\Theta-B,\Theta-B\rangle+O_{\theta,J}(A L^{-J})\)。对 \(wt=av\) 或 \(bc\) 写 \(D=Q/w\)。在上述中央区 \(t>D\)，且 \(D<Y\)，因为 \(w>U\) 且 \(2\theta<1+1/16\)。对素数 \(t\)，有 \(M_D(t)=1\)，余项严格为零。如果 \(t=p u'\) 含一枚素数 \(p>Y\)，则 \(u'\le A/(wp)<D<p\)，故
\[
          M_D(t)=\sum_{j\mid u'}\mu(j)=\mathbf1_{u'=1}.
\]
这一行的余项同样为零。其余有贡献的 \(t\) 是 \(Y\)-光滑合数，每侧的余项为 \(-(\log t)M_D(t)\)。原左余因子 \(a\le X<Y\)。若 \(P^+(c)>Y\)，去掉该素数后的因子至多 \(2A^{\theta-1/2}e^{L^\beta}<U\)，又因 \(c\) 满足标记条件而大于 1。于是 \(M_U(c)=0\)。故两个母整数的全部素因子均 \(\le Y\)。加回中央端带的误差即可得到 (1)。

取 \(\theta=.51\)，去掉同样的中央端带后，\(v\ge A^{3/4}/L^T\)，从而 \(P^+(v)\le v^{2/3}\)。可将 \(v=v_1v_2\) 分成两因子，均在 \([v^{1/3},v^{2/3}]\)。若有素因子落在此窗，直接取它；否则连乘小于 \(v^{1/3}\) 的素因子直到首次越过下端。右商 \(b\) 的两因子也都可取 \(\ge A^\eta\)，对每个固定 \(\eta<1/100,\ \eta>0\) 成立，因为 \(P^+(b)\le A^{.49}<b/A^\eta\) 且 \(A^{3\eta}<b\)。这些分解只说明非零支撑，式 (1) 对每条整数行仅计一次。

左商还有一族可以直接辨认。若 \(P^-(v)>D=Q/a\)，则 \(M_D(v)=1\)。由于 \(D^3/v=Q^3/(a^2 av)\ge A^{3\theta-3/2}>1\)，(1) 中此处的合数 \(v\) 恰为两枚素数之积，计重数。若右商也是两枚素数之积且 \(P^-(b)>Q/c\)，两个新短权同时为 1，这些行仍保留原来的 \(M_U(a)M_U(c)\) 符号。

## 原素数和中可估到 \(o(A)\) 的频率

在原方程的双侧多标记行上，保留真素数 \(v,b\)。写 \(x_0=U+1/2,\ s(t)=1/L+it,\ D_m(s)=\prod_{p\mid m}(1-p^{-s})\) 和 \(H(t)=1+L|t|\)。对可测集 \(\Omega\subset[-L,L]^2\) 定义
\[
 \mathcal I(\Omega)=\frac1{(2\pi)^2}\iint_\Omega
 \frac{x_0^{s(t)+s(u)}}{s(t)s(u)}
 \sum_{\substack{av+bc=A\ {\rm 原窗口及双侧标记}\\v,b\ {\rm prime}}}
           (\log v)(\log b)\,D_a(s(t))D_c(s(u))\,dt\,du .
\]
由第 259 篇式 (11) 的逐行绝对误差，\(S(A)-\mathcal I([-L,L]^2)\ll A L^{\beta-d_0}\ell^{O(1)}\)，其中 \(d_0=0.043035\ldots\)。在整个端点带内有
\[
 \begin{aligned}
 \Omega_0&=\{(t,u):H(t)H(u)\le4L^{3/4}\},\\
 \Omega_*&=\{(t,u)\in[-L,L]^2:
   |t|,|u|>L^{-1+1/64},\ H(t)H(u)>4L^{3/4}\},\\
 \boxed{\quad S(A)&=\mathcal I(\Omega_*)+O(A L^{-1/200}).\quad}      \tag{8}
 \end{aligned}
\]
这给出两种可合计的区域。整个 \(\Omega_0\) 在对被积函数取绝对值后也只有 \(O(A L^{-1/50})\)，包括 \(|t|,|u|\le L^{-5/8}\) 的正方形。任一坐标满足 \(|t|\le L^{-1+1/64}\) 的全长条带，在保留另一坐标积分的符号后为 \(O(A L^{-1/200})\)。

为证 (8)，先对 \(|t|\le1/\ell\) 估计单个频率的乘性函数 \(G_t(m)=|D_m(s(t))|\)。有
\[
        \sum_{p\le A}\frac{G_t(p)}p
             \le \frac4\pi\log (1+L|t|)+O(1).                         \tag{9}
\]
将 \(p^{-1/L}\) 改为 1，误差至多 \(\sum_{p\le A}\log(p)/(pL)\ll1\)。记 \(f(y)=2|\sin(y/2)|\)。Mertens 公式
\(\sum_{\log p\le x}1/p=\log x+C+O(1/x)\)（\(x\ge1\)）与分部求和给出
\[
 \sum_{p\le A}\frac{f(t\log p)}p
  =\int_1^{\log A}\frac{f(tx)}x\,dx + O(1+|t|\ell).
\]
这里 \(f\) 是 Lipschitz 函数。其均值为 \(4/\pi\)，零均值部分有有界原函数。在 \(|t|x\le1\) 用 \(f(tx)\le|t|x\)，其余部分分部积分即得 (9)，包括 \(t=0\)。所用 Mertens 余项也可直接由 \(\sum_{p\le y}\log(p)/p=\log y+O(1)\) 再作一次分部求和得到。

在 \(h\le W,\ h\mid A,\ C=A/B\) 下，\(G_t(hm)\le\tau(h)G_t(m)\)，每个素数幂的权不超过 2。由 (9) 的 Euler 乘积和 259 式 (6) 的对数加权均值法，
\[
 \sum_{\substack{m\le A\\h\mid m}}\frac{G_t(m)}m
   \ll\frac{\tau(h)}h H(t)^{4/\pi},\qquad
 \sum_{\substack{m\le C\\h\mid m}}G_t(m)
   \ll\frac{C\tau(h)}{hL} H(t)^{4/\pi}.                              \tag{10}
\]
确实，对 \(x=C/h\ge A^{.48}\)，按 \(p^\nu\parallel m\) 展开 \(\log m\)，得到
\(\sum_{m\le x}G_t(m)\log m\ll x\sum_{m\le x}G_t(m)/m\)，因为 \(\sum_{p^\nu\le y}\nu\log(p)G_t(p^\nu)\ll y\)。\(m\le\sqrt{x}\) 的部分用 \(G_t(m)\le\tau(m)\) 即可。

先取 \((t,u)\in\Omega_0\)。两坐标均有绝对值 \(\le4L^{-1/4}<1/\ell\)。每个 \(b\) 的二进窗口用 259 式 (4) 的双素数上界筛。对 \(a\) 用 (10) 的调和界，对 \(c\) 用其计数界；\(h=(a,c)\mid A\) 的求和付出 \(\sum_{h\mid A}\tau(h)^2/h\ll\ell^{O(1)}\)。大公因子用原母整数的除数矩截去，精度任意。合计 \(O(L^\beta)\) 个窗口，并用 \(\int_{-L}^L |s(t)|^{-1}dt\ll\ell\)，得到绝对积分
\[
               \ll A L^{-1+\beta+3/\pi}\ell^{O(1)}
               \ll A L^{-1/50}.                                       \tag{11}
\]

再取 \(|t|\le L^{-1+1/64}\)，先对另一坐标的整个区间积分，得到 259 的 \(P_L(c)\)。由其式 (5)、(14)，在 \(c\) 的计数中可用
\[
 \sum_{\substack{c\le C\\h\mid c}} |P_L(c)|
  \ll \sum_{\substack{c\le C\\h\mid c}} (|M_U(c)|+E_L(c))
  \ll (C/h)\tau(h)L^{-d_0}\ell^{O(1)} .
\]
对 \(a\) 用 (10) 的调和界，于是整个条带为
\[
          \ll A L^{-d_0+\beta+1/(16\pi)}\ell^{O(1)}
          \ll A L^{-1/200}.                                           \tag{12}
\]
反向条带先积分 \(t\) 得 \(P_L(a)\)。259 式 (5)、(14) 给
\(\sum_{h\mid A,\,h\le W}\tau(h)\sum_{h\mid a,\,U<a\le X}|P_L(a)|/a
 \ll L^{1-d_0}\ell^{O(1)}\)；对 \(c\) 用 (10) 的计数界，再得 (12)。两条带的交集以及各自与 \(\Omega_0\) 的交叠均由 (11) 的绝对积分控制。由 \(d_0-1/60-1/(16\pi)>1/200,\ 1-1/60-3/\pi>1/50\)，这证明 (8)。[259 的双素数筛、余因子均值和 Perron 误差](259-sparse-prime-factors-at-the-square-root-endpoint.md)

式 (1) 和 (8) 分别给出同一原和的合数表示与频率表示。(8) 的两项估计也允许先在方程行上取任意子集，故 (A) 的中间范围可以一直保留。对所有充分大的偶数，仍须证明该范围内 (1) 中四份短 Möbius 权的相关为 \(o(A)\)，等价地证明相同行上 (8) 的 \(\mathcal I(\Omega_*)=o(A)\)。

若在中间素因子数范围内直接展开原右权，259 式 (10) 的非零差分要求去掉标记后的除数 \(d>U/\prod_{p\in S_c}p=A^{1/16-o(1)}\)。补回任意选中的标记后，实际短除数 \(e\) 满足 \(d\le e\le U\)。整个端点带上 \(b=A^{1/2+o(1)}\)，因而对应模数 \(be=A^{9/16+o(1)}\)。删去大公因子后，其指数仍比 (2) 所用单枚短素数色散允许的上限 \(17/33\) 多 \(25/528\)。这说明直接对这段原除数使用同一色散估计，尚缺一段固定的模数范围。

## 复核

在仓库根目录运行 `python -B collab/codex/check_260.py`。有限模型在 2,562 条整数方程行上逐项检查双侧替换恒等式，其中 1,177 条的两侧各有至少两枚标记。非零合数余项含 35 条正权和 50 条负权。另用有理数比较 6,020 组单位中心的两种求和次序，覆盖非互素模数、\(j,\sigma\) 有公共素因子以及 \(w_0,e\) 有公共素因子的情形。对指定倍数的 Möbius 分解核对 21,207 次。(A)、(11)、(12) 的数值余量通过有理数上下界验证。[有限复算](check_260.py)

在锁定的 Lean 4.36.0 环境中，从 lean 目录运行 `lake env lean ../collab/codex/EndpointPrimeResiduals.lean`。六条局部引理均已编译，涉及完整 Möbius 前缀、剥离大素因子、素数余项的零支撑、整除截止、双侧符号恒等式和一组色散参数。所列公理仅有 propext、Classical.choice、Quot.sound。大平移色散、素因子计数界及积分估计使用本文的书面推导。[Lean 引理](EndpointPrimeResiduals.lean) · [复验环境](../../docs/reproduce.md)
