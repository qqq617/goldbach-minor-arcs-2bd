# 在同一个偶数上合计左余因子或右素数的整段尺度

固定左余因子 \(a\) 的一个二进区间，研究台未证子题 a19f 的原和可以合计右素数至 \(A^{15/32-\eta}\)，\(a\) 保留全部整数。若 \(P^-(a)>A^\sigma\)，则可一直合计到 \(\sqrt A\)。反过来，固定中段右素数的一个二进区间，可以合计原范围内全部 \(a\)。在粗糙 \(a\) 的中段还可先把左侧 \(\Lambda\) 展开，合计一个固定阶 Heath–Brown 项的所有因子尺度，保留临界除数的移动下限。以下局部估计无条件。第 184 篇用于从全题规约到中段、高段的 Dirichlet GRH 输入仍按原文使用。[研究台子题的完整算术和](https://www.movan.tech/goldbach/api/task?lemma=L-goldbach-cut-a19faddad0588bddb9af2f0e) · [184 式 (3)](184-compensating-the-prime-rows-at-the-original-even-shift.md) · [257 的固定尺度结果](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

## 逐偶数估计

设 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor\)，\(M_R(t)=\sum_{d\mid t,\,d\le R}\mu(d)\)，\(M_0=0\)。取固定 \(0<\sigma<1/16\)。保留原中央开区间 \(I_A\)、\(U<a\le X,\ P^-(a)>A^\sigma,\ v>U,\ n=av\in I_A\)，以及真素数 \(b\nmid A,\ \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor\)。写 \(A-n=bc\)。用 \((D,2D],(B,2B]\) 分别切 \(a,b\)，允许与原范围取交。令
\[
 \delta_0=1-\frac{1+\log\log 2}{\log 2},\qquad d_0=\delta_0/2=0.043035\ldots .
\]

**一、原权重。** 每对尺度上有
\[
 \sum_{a,v,b,c}^{*}|M_U(a)|\,\Lambda(v)\log b\,|M_U(c)|
       \ll_\sigma A L^{-1-d_0}\ell^{O_\sigma(1)}.                    \tag{1}
\]
星号表示上述条件和原方程。右侧完整的短除数已在 \(M_U(c)\) 内求和。此式对每个原偶数成立，包含右素数的平方根端点，也容许对算术行再取子集。对真素数 \(v\) 且 \((n,A)=1\) 的行，还可在下述中段使用移动的 \(J(a,b)\)，在整个右窗使用正幂长固定端点的除数区间。

在 \(b\le A^{15/32-\eta}\) 的子引理 a19f 中，可去掉 \(P^-(a)>A^\sigma\)。此时对真实左权保留内和的符号，有
\[
 \sum_{b\sim B\ {\rm prime},\ b\nmid A}\log b
 \left|\sum_{\substack{a\sim D,\ U<a\le X,\ v>U,\ av\in I_A\\
                        av+bc=A,\ c\ge1}}
            M_U(a)\Lambda(v)M_U(c)\right|
        \ll_{\eta,\varepsilon} A L^{-1-d_0+\varepsilon}.              \tag{1a}
\]
式 (1a) 允许 \(a,c\) 与 \(A\) 共享素因子，保留左素数幂及完整的 \(1\le e\le U\)。第 183 篇式 (4) 曾在 GRH 下处理完整左区间与短右窗。这里在任意选定的 \((D,B)\) 对上给出可求和的无条件界。[183 的原估计](183-removing-left-prime-factors-through-the-mobius-cutoff.md)

**二、展开左侧。** 固定 \(\eta>0,\ b\le A^{15/32-\eta}\)。令 \(v=x_1\cdots x_h\)，\(h\) 固定，系数是各槽的 \(1,\mu(x_i)\) 或 \(\log x_i\) 之积，至多一个对数。各槽的固定上限、等于 1 的槽、左侧父区间及 \((n,A)=1\) 都可保留。令 \(\mathcal I\) 遍历这些槽的一套二进分割，可保留任意部分盒子。\(a\) 的权重可取任意 \(|g(a)|\le C_\sigma\)，包括 \(M_U(a)\) 和第 184 篇的分组权。给每个盒子和每枚 \(b\) 写
\[
 S_{\mathcal I,b}=\sum_{\substack{a,\boldsymbol{x}\in\text{上述范围}\\
                      \boldsymbol{x}\in\mathcal I,\ b\mid A-n}}
       g(a)\prod_i w_i(x_i)\,M_{J(a,b)}((A-n)/b),
 \quad M_{J}(c)=\sum_{e\mid c,\,e\in J}\mu(e).
\]
这里 \(J=(0,U]\)，或取第 185 篇的
\[
 J=(\max(F_b,W_b(P^-(a))),U].
\]
两者都可再与一个固定的除数区间相交，其非零端点介于 \(A^{c_0}\) 和 \(U\) 之间，\(c_0>0\) 固定，允许空交集。对任意固定 \(\varepsilon>0\)，
\[
 \sum_{\mathcal I}\sum_{b\sim B\ {\rm prime}}\log b\,|S_{\mathcal I,b}|
       \ll_{\sigma,\eta,h,c_0,\varepsilon} A L^{-1-d_0+\varepsilon}. \tag{2}
\]
所有原区间均按实际整数端点截断。第 185 篇的固定截断参数也可进入常数。这里保留的是右侧真素数权。[185 的下限定义](185-a-moving-upper-limit-for-critical-divisors.md)

**尺度加总。** 对任意选定的至多 \(O(L^{1+\beta})\) 对 \((D,B)\)，其中 \(0\le\beta<d_0\)，相应的 (1)、(1a) 或 (2) 合计为 \(O_\varepsilon(A L^{-d_0+\beta+\varepsilon})=o(A)\)，末式取 \(\varepsilon<d_0-\beta\)。例如，只固定 \(B\)，则 \(U<a\le X\) 中所有允许的 \(a\) 共有 \(O(L)\) 个二进尺度。也可在每个 \(B\) 上保留至多 \(O(L^\beta)\) 个随 \(B\) 移动的 \(a\) 尺度。选 \(\sigma\le 1/24\) 时，184 两个中段的最小素因子条件均在本估计内。取 \(b\sim A^{.46}\) 且原中段包含这一盒时，(1a) 涵盖a19f 的整个左权，(2) 涵盖粗糙 \(a\) 上左侧三个光滑因子的所有尺度、右侧真素数以及 \(e\) 在 \(U\) 附近的区间，\(be\) 可达 \(A^{.5225+o(1)}\)。在高段，(1) 用于完整的 \(M_U(c)\)。

例如在 \(A^{.46}<b\le 2A^{.46}\) 上，子引理 a19f 的全部 \(a,v,c\) 和完整右截断合计为 \(O(A/L^{1/25})\)，可以逐 \(b\) 取内和的绝对值。这里取 \(0<\eta<15/32-.46\)，固定 \(\varepsilon<d_0-1/25\)。这个数值余量也可用有理数校验。令 \(t=\log2\)，有 \(t<347/500\)，因为 \(\exp(347/500)\) 的四阶 Taylor 下界已超过 2。于是
\[
 t-1-\log t\ \ge (1-t)^2/2+(1-t)^3/3\ >\ 2t/25 ,
\]
故 \(d_0=(t-1-\log t)/(2t)>1/25\)。

## 两枚线性式与移动端点

对 \(C\asymp A/B\)、\(A^{c_1}\le R\le U\)（\(c_1>0\) 固定）有
\[
 \sum_{c\le C}|M_R(c)|\ll_{c_1} C L^{-d_0}.                         \tag{3}
\]
截短 Möbius 和的二阶矩为 \(O(C)\)，非零支撑的大小为 \(O(C(\log R)^{-\delta_0})\)，由 Cauchy 即得。这里 \(C\gg\sqrt A\gg U^4\)，满足原文的尺度条件。另有
\(\sum_{a\sim D,\,P^-(a)>A^\sigma}1/a\ll_\sigma L^{-1}\) 及 \(|M_U(a)|\le\tau(a)\ll_\sigma1\)。确实，将 \(a>1\) 写成一个 \(p>A^\sigma\) 乘 \(u\)，用 \(\pi(2D/u)\ll_\sigma D/(uL)\) 以及 \(\sum_{u\le 2A,\ P^-(u)>A^\sigma}1/u\ll_\sigma1\)。后一式由素数倒数的 Euler 乘积给出。[de la Bretèche–Dress–Tenenbaum，式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1) · [Granville–Koukoulopoulos–Maynard，式 (1.4)](https://dms.umontreal.ca/~koukoulo/documents/publications/sieveweights.pdf#page=4)

先证明一个同时用于 (1)、(2) 的上界。令 \(v=s w,\ s\le A^{.01}\)，固定 \(a,s,c\)，假设 \((as,c)=1\)。令 \(w\) 没有 \(\le Y=A^\lambda\) 的素因子，\(\lambda>0\) 固定。对 \(b\) 尺度内一段长至多 \(\Delta B\) 的区间，取 \(\Delta=L^{-2}\)。由 \(asw+cb=A\)，两个变量沿
\[
       b=b_0+as\,k,\qquad w=w_0-c k
\]
变化，参数区间长至多 \(H+1,\ H=\Delta B/(as)\gg A^{.16}\)。取固定 \(0<\zeta<\min(\lambda,.01)\)。对 \(\ell_0\le A^\zeta,\ \ell_0\nmid 2Aasc\) 的素数，要求 \(b\) 为真素数、\(P^-(w)>Y\) 排除两个不同的 \(k\) 剩余类。两线性式的斜率均非零，共同的根会给 \(\ell_0\mid A\)。避开剩余类的大筛给
\[
        \#\{k\}\ll_\lambda \frac{\Delta B}{as}\frac{\ell^{O(1)}}{L^2}. \tag{4}
\]
具体地，大筛分子 \(H+A^{2\zeta}\ll H\)。分母由平方自由 \(j\le A^\zeta,\ (j,2Aasc)=1\) 的 \(\prod_{p\mid j}2/(p-2)\) 之和给出。对 \(p\le A^{\zeta/10}\) 的全积按权归一化，随机乘积的对数期望至多 \(2\sum_{p\le A^{\zeta/10}}(\log p)/p\)，故有固定比例的质量在 \(j\le A^\zeta\)。删去 \(2Aasc\) 的素因子只损 \(\ell^{O(1)}\)。两枚原对数各至多 \(L\)，可由 (4) 的分母支付。[053 的双素数上界筛](053-prime-pair-sieve-on-completed-boxes.md)

用至多 \(O(\Delta^{-1})\) 段覆盖 \(b\sim B\)。固定 \(a\) 和一段的左端 \(b_0'\)，将 \(J(a,b)\) 的每个端点先在 \(b_0'\) 处计算。原 \(F_b\) 未取整时正比 \(b^{-1}\)，\(W_b(P^-(a))\) 未封顶时正比 \(b^{-7/8}\)。封顶、两端取交、取整后，活动的非零端点 \(R\) 与参照端点 \(R_0\) 满足 \(|R-R_0|\ll 1+\Delta R_0\)。常数端点保持原值。在 (2) 的临界窗口中 \(F_b\gg A^{1/32}/L^{O(1)}\)，如有需要可把下端先截到上端，从而空区间的两前缀相同。故所有非零参照端点都超过某个固定幂 \(A^{c_1}\)。完整下端 0 的前缀为零。对 \(C=A/B\)，
\[
 \sum_{c\le C}\sum_{\substack{j\mid c\\|j-R_0|\ll1+\Delta R_0}}1
       \ll C(\Delta+1/R_0).
\]
这是先固定 \(j\) 再计其倍数。于是对每段，\(\sum_{c\le C}\sup_{b\ \rm 在段内}|M_{J(a,b)}(c)|\ll C L^{-d_0}\)，使用 (3) 于两个固定端点即可。与 (4) 相乘后，\(\Delta\) 正好支付区间个数。固定 \(a,s\) 所得含两个对数的总上界为
\[
                 \ll \frac{A}{as} L^{-d_0}\ell^{O(1)}.               \tag{5}
\]

在 (1) 中，高次素数幂 \(v\) 的全部费用 \(\ll A^{3/4+o(1)}\)，因为 \(a\le A^{1/4}\)，可能的高次幂有 \(O(\sqrt A L)\) 个，其余标签由移位除数函数控制。真素数 \(v>U\) 时可取 \(s=1,\ Y<A^{1/16}/2\)。若 \((n,A)>1\)，某个整除 \(A\) 且大于 \(\min(A^\sigma,U)\) 的素数整除 \(n\)，这些行合计 \(\ll A^{1-\min(\sigma,1/16)+o(1)}\)。余下 \((a,c)=1\)。由 (5) 与上面的 \(a\) 调和和即得 (1)。这里完整的 \(M_U(c)\) 可直接用 (3)，不需要移动端点。

## 展开项中的短素因子

先只留 \(A/L^{T_1}\le n\le A-A/L^{T_0}\)，依所需精度取固定 \(T_0,T_1\) 足够大。在 \(n,A-n\ge1\) 上标签的绝对包络为 \(L^{O_h(1)}\tau(n)^{O_h(1)}\tau(A-n)^{O_h(1)}\)，其平方和 \(\ll A L^{O_h(1)}\)，故端带成本可取 \(O_K(AL^{-K})\)。真素数幂的替换和互素删项可在原 \(\Lambda\) 上先做，再对 \((n,A)=1\) 的部分展开。

取 \(\lambda=\min(\eta/100,1/1000),\ Y=A^\lambda,\ Z=\exp(L^\kappa)\)，其中 \(0<\kappa<\min(1/4,\varepsilon/(2h+2))\)。若 \(v\) 有 \(Z<p\le Y\) 的素因子，选第一个含这种素因子的槽 \(x_i\)。在该槽写 \(x_i=p u\)，每个标记给权 \(1/(1+\omega_{(Z,Y]}(u))\)，\(\omega\) 数不同素因子。某个标记素数的平方整除 \(n\) 的母整数至多 \(O(A/Z)\)，上述矩可使其费用为任意负对数幂。单位中心同样只多固定对数幂。其余标记权之和为 1。若本槽带 \(\mu\)，用 \(\mu(pu)=-\mu(u)\)。若带对数，用 \(\log(pu)=\log p+\log u\)。较早槽的避素条件、指定的 \(a\) 及 \(g(a)\) 均放在长列 \(m=n/p\)。长列系数在除去至多一个对数后由固定阶除数函数控制。[257 的标记与边界估计](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

在各二进盒用第 182 篇的小 \(N\) 色散证明，对 \(q=be\) 的两因子各保留独立权。记 \(x=MN\asymp_{\log} A,\ N\asymp p,\ R\asymp b,\ S\asymp e\)。当 \(e=1\) 可取 \(S=1/2\)。相对于方差主尺度，两项非零频损失为
\[
              (NR^2S/x)^{1/2},\qquad N^{3/2}R^{7/4}S^2/x .
\]
第一项平方的分子指数至多 \(1-2\eta+\lambda+o(1)\)，第二项分子指数至多 \(121/128+3\lambda/2+o(1)\)。均有固定幂余量。\(R>2\max(S,N),\ RS\ll M A^{-c}\) 也有固定余量。182 的小 \(N\) 证明只在小公因子 \(\delta\le L^{D_1}\) 的完整周期平均处使用短素数的进程估计。这里 \(N\gg\exp(L^\kappa)/2\)，所以 \(L^{D_1}\le(\log N)^{O_{\kappa,D_1}(1)}\)，在子区间两端用无条件 Siegel–Walfisz 即可，删除整除 \(Aq_i\) 的素数仅花 \(O(L)\)。大公因子、对角、CRT 和 Weil 完成和均照该篇小 \(N\) 的证明。定理中预留的幂损失取小于上述余量。[182 小 \(N\) 部分及式 (4)](182-dispersion-with-the-two-original-modulus-factors.md) · [Fouvry，完成和所用的引理 3](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=8)

为保持两列独立，给每个左盒的每枚 \(b\) 任取单位相位。临界条件在 \(e\le U\) 下等价于 \(be>\sqrt A/L^{D_*}\) 及 \(b^7e^8P^-(a)^5>A^{4-\xi}\)，\(D_*,\xi\) 取 185 中的值。整数乘积可在半整数端点施用截断 Perron，积分代价为固定对数幂，分别给 \(b,e,P^-(a)\) 乘单变量相位。\(P^-(a)\) 留在长列，短素数 \(p\) 上没有虚移。取高度 \(A^{100}\) 即可使截断费用为负幂小。其余 \(p u\) 的槽端点与 \(pm\) 的中央端点按 257 取相对宽 \(L^{-C_1}\) 的格，若另给 \(v\) 父窗则加 \(a\) 的格以处理 \(pm/a\)。边界只涉及 \(n\) 或一个尺度 \(V\gg Z\) 的除数落入相对宽 \(O(L^{-C_1})\) 的端带，母整数数目 \(\ll A(L^{-C_1}+1/V)+1\)。若活动槽的子区间本身短于端带，同样按此上界支付。盒数、格数、Perron 及 \(\log p\) 分部求和的损失全是固定对数幂，色散精度可最后取足。[185 的整数端点分离](185-a-moving-upper-limit-for-critical-divisors.md) · [254 的单位中心估计](254-two-smooth-factors-at-the-original-even-shift.md)

所得单位中心按原端点还原。固定 \(n,a,b\)，若 \(b\mid n\) 则中心为零，否则中心中的除数和为
\[
  \frac{1}{b-1}\sum_{\substack{e\in J(a,b)\\(e,An)=1}}
                      \frac{\mu(e)}{\varphi(e)} .
\]
因 \(e\le U<b\)，此式无共享素因子修正。254 式 (6a) 给每个正幂长前缀任意负对数幂，空前缀为零。合计标签及 \(\sum_{b\sim B}\log b/(b-1)\) 后仍有同样精度。故全部带标记部分在 (2) 的绝对值次序下贡献 \(O_K(AL^{-K})\)。

若所有槽均无标记，令 \(s\) 为 \(v\) 的全部 \(\le Z\) 素因子幂之积，于是 \(P^-(w)>Y\)，\(v=sw,\ (s,w)=1\)。有这样的 \(s>A^{.01}\) 整除 \(n\le A\) 的整数至多
\[
   A\,A^{-.01/\log Z}\prod_{p\le Z}(1-p^{-1+1/\log Z})^{-1}
       \ll A\,A^{-.01/\log Z}(\log Z)^{O(1)} .
\]
除数矩支付该尾。其余 \(s,w\) 对应的跨所有左盒标签数至多
\(\tau_h(sw)=\tau_h(s)\tau_h(w)\ll_{\lambda,h}\tau_h(s)\)，因为 \(w\le A\) 的素因子总数连同重数有统一上界。只需再计一个左对数。\((n,A)=1\) 保证 \((as,c)=1\)。现在直接对已完成的 \(M_{J(a,b)}(c)\) 用 (5) 并求和，
\[
 \sum_{a\sim D,\ P^-(a)>A^\sigma}\frac1a\ll_\sigma L^{-1},\qquad
 \sum_{P^+(s)\le Z}\frac{\tau_h(s)}s
          =\prod_{p\le Z}(1-1/p)^{-h}\ll_h(\log Z)^h .
\]
\((\log Z)^h\ell^{O(1)}\ll_{\varepsilon,h}L^\varepsilon\)，即得 (2)。先合并同一个 \(c\) 的除数再用 (3)，使左整数的所有因子区间可以同时相加。

## 在 a19f 中移去左余因子的粗糙条件

证明 (1a)。仍取上述 \(\lambda\)，取 \(0<\kappa<\min(1/4,\varepsilon/6)\)。高次素数幂及中央端带按前文估计，以下 \(v>U\) 是真素数，\(a\) 取遍原区间。

若 \(r\mid a,\ Z<r\le Y\) 为素数，按不同标记等分权重。对 \(e\mid c,\ e\le U\) 展开并置 \(g=(e,A),\ e=g j\)。当 \(\mu(e)\ne0\) 时，\(g\mid n\)，\(g\le U<v\) 且 \(v\) 为素数，所以 \(g\mid a\)。精确条件成为
\[
       (j,A)=1,\quad j\le U/g,\quad n/g\equiv A/g\bmod b j ,
       \qquad \mu(e)=\mu(g)\mu(j).
\]
可删去 \(r^2\mid n\) 或 \(r\mid(A,n)\) 的行。还可只留 \(g\le W=\exp(C_K\ell^2)\)。确实 \(g\mid(A,n)\)，而
\(\sum_{g\mid A,g>W}1/g\le W^{-1/\ell}\prod_{p\mid A}(1-p^{-1+1/\ell})^{-1}\ll L^{-C_K}\ell^{O(1)}\)。
用移位除数矩，选 \(C_K\) 足够大，所有这些费用为 \(O_K(AL^{-K})\)。取 \(a=g r u,\ r\nmid gu\)。标记权只依赖 \(gu\)，而 \(M_U(a)=M_U(gu)-M_{U/r}(gu)\)。按 183 的短区间法冻结 \(U/r\) 及 \(a\) 的端点。有变化时 \(n\) 有一个因子落在 \(U,D,2D,X\) 的相对窄带中。每个端点只计一次并集。短列为真素数 \(r\nmid A\) 的区间指标，长列 \(uv\) 的系数受 \(L\tau(g)\tau(uv)^{O(1)}\) 控制。

对平移 \(A/g\) 用前节第 182 篇的小 \(N\) 估计。此时 \(x\asymp_{\log}A/g,\ S\ll U/g,\ g=A^{o(1)}\)，\(NR^2S/x\) 的 \(g\) 因子相消，第二个非零频比值还多一个 \(1/g\)。完整周期的小模数平均仍由无条件 Siegel–Walfisz 给出。各格的界取 \(O_K((A/g)\tau(g)^{O(1)}L^{-K})\)，按 \(g\mid A\) 求和只损固定对数幂。单位中心在 \(b\nmid n\) 时为 \(\mu(g)M_\varphi(U/g;An)/(b-1)\)。此处 \(U/g\gg A^{.05}\)，\((j,n/g)=1\) 与 \((j,n)=1\) 在 \((j,A)=1\) 时等价。由 254 式 (6a)，全部标记贡献达任意负对数精度。[183 的公因子和标记分解](183-removing-left-prime-factors-through-the-mobius-cutoff.md) · [180 对乘积截止的冻结](180-the-original-primitive-rows-with-a-short-prime-in-the-left-cofactor.md)

其余 \(a=s u\) 中 \(s\) 收取全部 \(\le Z\) 的素因子幂，\(P^-(u)>Y\)。仍可只留 \(s\le A^{.01}\)。写 \(h=(a,c)\mid A\)。\(h>W\) 的行及 \(h\) 含 \(>Y\) 素因子的行分别按上述 Rankin 尾及 \(O(AL/Y)\) 个母整数处理。故只需 \(h\mid s,\ h\le W\)。固定 \(a,c\) 后，\(b,v\) 两线性式的公差为 \(a/h,-c/h\)，好筛素数上的行列式为 \(A/h\)，在长度 \(O(Bh/a+1)\) 的区间使用 (4) 的论证。这时两个对数付回后的上界为 \(O((Bh/a)\ell^{O(1)})\)。

任意 \(h\mid A,\ h\le W,\ C=A/B\) 一致有
\[
       \sum_{\substack{c\le C\\h\mid c}} |M_U(c)|
            \ll (C/h)\tau(h)\ell^{O(1)}L^{-d_0}.                     \tag{6}
\]
写 \(c=t z,\ h\mid t,\ t\mid h^\infty,\ (z,h)=1\)，则 \(M_U(c)=\sum_{i\mid{\rm rad}(h)}\mu(i)M_{U/i}(z)\)。当 \(t\le A^{.01}\) 时 \(C/t\gg(U/i)^4,\ U/i\gg A^{.05}\)，使用 (3) 的相同矩界。余下用无节省的一阶均值和
\(\sum_{t>A^{.01},\,h\mid t,\,t\mid h^\infty}1/t\ll h^{-1}(A^{.01}/h)^{-1/\ell}\ell^{O(1)}\)。这给出 (6)。主段的全部 \(t\) 调和和为 \(h^{-1}h/\varphi(h)\)。[053 的指定倍数分解](053-prime-pair-sieve-on-completed-boxes.md)

因 \(D/s\gg A^{1/16-.01}\)，粗糙 \(u\) 在该二进区间的调和和为 \(O_\lambda(1/L)\)，且 \(|M_U(su)|\le \tau(s)\tau(u)\ll_\lambda\tau(s)\)。故
\[
 \sum_{\substack{a\sim D\ \rm 无标记\\h\mid s,\ s\le A^{.01}}}
       \frac{|M_U(a)|}a
 \ll_\lambda \frac1L\sum_{\substack{h\mid s\\P^+(s)\le Z}}\frac{\tau(s)}s
 \ll_\lambda \frac{\tau(h)(\log Z)^2}{hL}.
\]
乘上述双素数界和 (6)，再用 \(\sum_{h\mid A}\tau(h)^2/h\ll\ell^{O(1)}\)，得到 \(O(A L^{-1-d_0+2\kappa}\ell^{O(1)})\)。加回有标记部分即得 (1a)。

原窗口有 \(O(L^2)\) 对 \((D,B)\)。当前总界对 \(O(L^{1+\beta})\) 对有效。全参数求和还缺抵消。高段保留全部左余因子时的相应界也仍待证明。[原权重和量词](../../docs/statement.md) · [184 的高段](184-compensating-the-prime-rows-at-the-original-even-shift.md)

## 复核

在仓库根目录运行 `python -B collab/codex/check_258.py`。小整数模型用素数标签精确保留两枚对数，核对 979 组原算术系数、14,080 个移动截断、1,265 组筛素数的两根和 1,592 个缩模同余，其中 267 次真解在短除数与原偶数间有公共素因子。另核对 5,183 个指定倍数的截断分解及 645 个标记素数引起的截止差。[有限复算](check_258.py)

在锁定的 Lean 4.36.0 和 Mathlib 下，从 lean 目录运行 `lake env lean ../collab/codex/RoughCofactorWindows.lean`。七条引理检查大素数与短除数、原指示与平均项的差、公因子约去、线性式、两个禁余类、短素数参数及尺度求和。公理输出均在 propext、Classical.choice 和 Quot.sound 之内。式 (1)、(1a)、(2) 的渐近界为上文的书面证明。[Lean 文件](RoughCofactorWindows.lean) · [复验环境](../../docs/reproduce.md)
