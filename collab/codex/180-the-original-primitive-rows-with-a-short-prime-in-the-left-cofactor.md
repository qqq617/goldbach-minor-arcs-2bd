# 原左余因子含有短素数时，指定类的界越过平方根

沿用 [178](178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md) 的充分大偶数 \(A\)、Dirichlet GRH、\(L=\log(2A)\)、\(U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ V=\lfloor A^{15/128}\rfloor,\ B=\lfloor A^{111/256}\rfloor,\ C=\lfloor\sqrt A\rfloor\)。给定
\[
 \tfrac12<\theta<\tfrac{17}{33},\qquad
 0<\kappa<\min\{(17-33\theta)/36,\ 8/15-\theta\}.                   \tag{1}
\]
依 \(\theta,\kappa\) 及精度 \(K>0\) 取足够大的常数 \(H\)。写
\(\mathcal P=\{u\text{ 为素数}: L^H<u\le A^\kappa\}\)，\(\omega_{\mathcal P}(a)=\#\{u\in\mathcal P:u\mid a\}\)。左权中的每个原分解 \(n=ap\) 仍取 \(U<a\le X,\ p>V\) 真素数。定义
\[
 f_{\mathcal P}(n)=\sum_{\substack{ap=n\\\text{原范围}\\\omega_{\mathcal P}(a)>0}}
                  T(a)\log p,\qquad T(a)=-\sum_{r\mid a,\,r\le U}\mu(r).
\]

**定理一（真实大导子的一个完整子族）。** 展开 178 (1) 中的 \(M_\varphi\)，记其指标为 \(h\)。在该式的原标签范围内，有
\[
 \boxed{\quad
 \sum_{\substack{g,h,b,d\ \text{在原范围}\\bd\le A^\theta}}
 \frac{|\mu(g)\mu(d)\mu(h)|\log b}{\varphi(h)}
 \left|\sum_{\substack{0<n<A\\g\mid n,\ (n,h)=1}}
              f_{\mathcal P}(n){\cal K}_{bd}(n)\right|
                  \ll_{\theta,\kappa,K} AL^{-K}.\quad}                \tag{2}
\]
具体范围是 \(g\mid A,\ g\le Y,\ b\in\mathcal B,\ (d,A)=1,\ U/Y<gd\le U,\ gdh\le U,\ (h,Ad)=1\)，忽略 \(\mu=0\) 的标签。\(Y=\exp(c_K(\log L)^2/\log\log L)\)，\(\mathcal B\) 同 178。对于 \(bd\le A^\theta\)，本式也涵盖 \(U/2<gd\le U\) 的全部原标签。若 \(bd>A^\theta\)，将 \({\cal K}_{bd}\) 按 179 (7) 展开，所有 \(r\le A^\theta\) 的部分在取同样绝对值后也有 (2) 的上界。余下 \(r=b(d/k)>A^\theta,\ k\mid d,\ k<A^{9/16-\theta}\)。

**定理二（真实素数窗口中的带符号估计）。** 不展开本原特征时，整个 \(B<b\le\min(C,A^\theta/U)\) 窗口满足
\[
 \sum_{\substack{B<b\le\min(C,A^\theta/U)\\b\ {\rm prime}}}
 \log b\left|\sum_{\substack{0<n<A\\ b\mid A-n}} f_{\mathcal P}(n)T(A-n)\right|
       \ll_{\theta,\kappa,K} A L^{-K}.                               \tag{3}
\]
每个 \(b\) 的绝对值在完整的 \(T(A-n)\) 求和以后。下述证明单独处理 (3) 的单位中心。

## 选素因子并保留 Möbius 截断

在两种公式中都先删去 \(n\le A/L^{T_0}\)，其中 \(T_0\) 依精度充分大。再删被 \(\mathcal P\) 中某素数的平方整除的 \(n\)，以及同时被 \(u\mid A,\ u\in\mathcal P\) 整除的 \(n\)。后两类的计数分别用 \(\sum_{u>L^H}A/u^2\ll A/L^H\) 和 \(\sum_{u\mid A,u>L^H}A/u\ll A L^{1-H}\)（后式仅取素数）。

这些删项均可支付任意所需对数精度。对 (2)，有 \(\sum_b(\log b)|k_b(n)|\ll L^2,\ \sum_{d\le U}|{\cal K}_d(n)|\ll\tau(A-n)L\)，见 178 (3)，且 \(g\mid(A,n),\ \sum_{h\le U}1/\varphi(h)\ll L\)。即使对 179 (7) 的 \(k,r\) 逐项取绝对值，真指标一侧也受
\(\sum_{q=bd}(\log b)\sum_{r\mid(q,A-n)}1/\varphi(q/r)\)
控制，按 \(b\) 是否属于 \(r\) 拆开后为 \(\tau(A-n)L^{O(1)}\)。单位中心一侧用 \(\sum_{q=bd}(\log b)\tau(q)/\varphi(q)\ll L^{O(1)}\)。对 (3) 的真指标，\(\sum_{b\mid A-n}\log b\le L\) 且右筛最多 \(\tau(A-n)\) 个标签。其单位中心也只有固定阶除数与对数包络。因此每个稀疏整数集合上均可对 \(\tau(n)^{O(1)}\tau(A-n)^{O(1)}L^{O(1)}\) 用 Cauchy 和固定阶除数矩。

现固定 \(g\mid A,\ g\le Y\)。若 \(g\mid n=ap\)，则 \(g\mid a\)，因为 \(p>V>U\ge g\)。以权 \(1/\omega_{\mathcal P}(a)\) 遍历各个标记 \(u\mid a,\ u\in\mathcal P\)，其总权为 1。写 \(a=guv\)。在保留行上 \(u\nmid gv\)，故 \(\omega_{\mathcal P}(a)=1+\omega_{\mathcal P}(gv)\)，且精确有
\[
 T(guv)=T_U(gv)-T_{U/u}(gv),\qquad
 T_z(w)=-\sum_{j\mid w,\, j\le z}\mu(j).                             \tag{4}
\]
不需要对左侧其余素因子作典型性假设。

将 \(u\) 的区间切成相对宽度 \(L^{-T}\) 的小区间。在其中把 \(U/u\)、\(U<guv\le X\) 及 \(A/L^{T_0}<guvp<A\) 的端点依同一个 \(u\) 端值冻结。第一种边界误差意味着 \(n\) 有某个整数因子 \(ju\) 在 \(U(1+O(L^{-T}))\) 中，因为 \(j\mid gv\)。第二种误差意味着 \(a\mid n\) 接近 \(U\) 或 \(X\)。对于这样的端点 \(D\)，所有受影响的 \(n\) 的并至多 \(O(A(L^{-T}+1/D))\)，由数倍数得出。第三种误差在两个公共整数端点附近。先按全部 \(n\) 的并付一次上述除数矩预算，不按小区间重复支付。标记选择和冻结后的短除数和仍有固定阶除数包络。可将孤立的坏 \(n\) 补回分离后的和，代价相同。整除 \(A\) 的标记 \(u\) 始终排除，所以即使上端略放宽也没有 \(n=A\)，反射除数权可写作 \(\tau(|A-n|)\)。

现在短列只是单个区间上的真素数 \(u\)。长列 \(w=vp\) 上的系数是对 \(vp=w\) 合计 \((\log p)(T_U(gv)-T_{U/u_0}(gv))/(1+\omega_{\mathcal P}(gv))\)，保留冻结后的 \(v,w\) 截断，\(u_0\) 是所选端值。该系数绝对值 \(\ll L\tau(g)\tau(w)^2\)。\((n,h)=1\) 由 \((h,A)=1\) 等价于 \((w,h)=(u,h)=1\)。若再有 \((uw,k)=1\)，亦分入两列。短列删除整除 \(A h k\) 的素数，只涉及一个固定幂以内的整数。剩下的模数二进分段和长列二进分段各为 \(O(L)\) 个，素数小区间为 \(L^{O(T+1)}\) 个。

## 进程误差和精确素数行

对 \(q=bd\) 有 \((q,g)=1\)，所以 \({\cal K}_{q}(gwu)={\cal K}_{q}^{A/g}(wu)\)。179 的乘积尺度 \(Z=MN\) 在这里满足 \(A/(gL^{T_0})\ll Z\ll A/g\)，并且 \(g\le Y=A^{o(1)}\)。因此 \(|A/g|\ll Z(\log(2Z))^{O(T_0+1)}\)。(1) 的固定严格余量允许在 179 中把 \(\theta,\kappa\) 各稍微提高。短区间的起点可比 \(L^H\) 小一个固定因子，增大 \(H\) 一阶即可。对每个 \(g,h\) 使用 [179 的本原形式](179-dispersion-with-a-short-prime-at-the-original-large-shift.md)，得到任意所需精度的 \((A/g)\tau(g)L^{-J}\)。给定 \(q=bd\) 时 \(b>U\ge d\)，其标签唯一。选取 \(T_0,T\) 后再取 \(J,H\)，即可支付全部格数和 \(\log b\)。最后用
\[
 \sum_{g\mid A}\frac{\tau(g)^{O(1)}}g\ll L^{O(1)},\qquad
 \sum_{h\le Y}\frac1{\varphi(h)}\ll L .
\]
这证明 (2)。较大的 \(q\) 上，固定 179 (7) 的 \(k\)，同样只对 \(r\le A^\theta\) 用 179 (2)，再用 \(\sum_{k\le CU}1/\varphi(k)\ll L\)。因 \(A^\theta>U\)，更大的 \(r\) 必含 \(b\)。这些估计允许对每个 \(g,h,b,d\) 的完整 \(n\) 和分别取绝对值。

为证 (3)，先删 \(b\mid A\)，因为此时 \(b\mid n\)，全窗费用为 \(A^{1+o(1)}/B\)。在真实 \(T(A-n)\) 中令 \(e=g s,\ g=(e,A)\)。因 \(e\) 平方自由，\(g\mid n,\ (s,A)=1\)，且 \(b e\mid A-n\) 等价于 \(n/g\equiv A/g\bmod bs\)。删 \(g>Y\) 由 178 的公因子计数及上述除数矩支付，按需要放大 \(c_K\)。余下 \(q=bs\le A^\theta\) 的**普通**进程偏差也由 179 (2) 和刚才的两列分离控制。其单位中心在每个 \(b\) 上先对 \(e\) 求和，对给定 \(g\mid(A,n)\) 得到
\[
 \frac{\mu(g)\mathbf1_{b\nmid n}}{b-1}\,M_\varphi(U/g;An)
\]
及 \(T\) 的外部负号。因为 \(U/g\ge U/Y\) 是 \(A\) 的固定幂以上，178 (4) 给出任意对数节省，即使对 \(n,g,b\) 取绝对值也足够。这样处理了实际左权在加上标记后可能产生的进程主项，得到 (3)。

例如 \(\theta=51/100,\ \kappa=1/300\) 符合 (1)，(3) 的 \(b\) 上端为 \(A^{51/100}/\lfloor A^{1/16}\rfloor=A^{179/400}(1+O(A^{-1/16}))\)。[181](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md) 在这一真素数窗内进一步处理没有上述标记、但含更小素因子的左余因子。
