# 在原整数频率上剔除分母接近四分之一次幂的有理邻域

沿用 [052](052-two-prime-divisor-weights.md) 的 \(A,U,X,V,B,C,T,f,h\) 及 Dirichlet GRH。写 \(L=\log(2A)\)、\(\mathrm e(t)=\exp(2\pi i t)\)，令 \(I=(A^{7/8},A)\)，并置
\[
 F(\theta)=\sum_{n\in I\cap\mathbb Z} f(n)\mathrm e(n\theta),\qquad
 k_s=\sum_{s\mid e,\ e\le U}\frac{\mu(e)}e,
 \qquad w_{bs}=-k_s\frac{\log b}{b}\quad(B<b\le C,\ b\text{ 素},\ s\le U).
\]
这里 \(q=bs\) 的分解唯一，因为 \(b>U\)。不同于 170，这里 Fourier 变量直接乘原整数 \(n\)，所有左标签 \(a\) 在同一个 \(F\) 中。以下并不声称两个坐标中的邻域存在包含关系。

**命题。** 固定 \(1/8\le\kappa<1/4\)，令 \(D=\lfloor A^\kappa\rfloor\)，并取 \(0<\epsilon<(1/2-2\kappa)/3\)。给定 \(K>0\)，可取常数 \(E\)，使冻结余项等于
\[
 \sum_{q>\sqrt A/L^E} w_q
 \sum_{\substack{h\bmod q,\ (h,q)=1\\h/q\notin\mathcal N_q}}
     \mathrm e(-Ah/q)F(h/q)+O_K(AL^{-K}).                       \tag{1}
\]
外和只含上述 \(q=bs\le UC\)。集合 \(\mathcal N_q\) 由所有满足下式的既约 \(h/q\) 构成：存在 \(1\le d\le D\)、\(\ell\in\mathbb Z\)、\((\ell,d)=1\)，使
\[
 1\le |dh-q\ell|\le H_q,\qquad
 H_q=\left\lfloor A^{-\epsilon}(q/D^2)^{1/3}\right\rfloor.       \tag{2}
\]
被 (2) 删除的项，即便先对每个 \(q,h\) 的贡献取绝对值，合计也是 \(O_{\kappa,\epsilon}(A^{1-\eta})\)，其中 \(\eta>0\)。所有保留的 \(q\) 均有 \(H_q\ge A^{(1/2-2\kappa)/3-\epsilon-o(1)}\)。例如 \(\kappa=15/64,\epsilon=1/192\) 时，最小宽度为 \(A^{1/192-o(1)}\)。

## 1. 精确频谱和低分母的删除

按 052 (1) 用 \(\sum f(n)h(A-n)\) 表示余项。由固定阶除数包络，限制到 \(n\in I\) 的代价为 \(A^{7/8+o(1)}\)。展开右素数整除式 \(\mathbf1_{b\mid m}=(1+c_b(m))/b\)，其中 \(c_j\) 是 Ramanujan 和。常数部分是 \(\sum_b(\log b)/b\) 乘 \(\sum f(n)T(A-n)\)，按 052 (2) 为任意对数精度小量。另由 \(\sum_{s\mid e}c_s(m)=e\mathbf1_{e\mid m}\) 得 \(T(m)=-\sum_s k_s c_s(m)\)。因 \(b>U\)，有 \(c_b(m)c_s(m)=c_{bs}(m)\)。这给出 (1) 的未删节版本，方向符号由 \(c_q(A-n)=\sum_{(h,q)=1}\mathrm e(h(n-A)/q)\) 给出。

令 \(Q_0=\sqrt A/L^E\)。低分母部分先还原成 \(\sum_{q\le Q_0}w_q c_q(A-n)\)。由 \(c_q(m)=\sum_{j\mid(q,m)}j\mu(q/j)\)，它是短除数和，模 \(j\) 的系数绝对值至多
\[
 j\sum_{j\mid q\le Q_0}|w_q|\ll L^3,
\]
因为 \(|w_q|\ll L^2/q\)。在全 \(0<n<A\) 上用 052 (2)，再凭 \(L^3\tau(A-n)\) 的包络减回 \(n\le A^{7/8}\) 的区间。提高起始精度即可删去所有 \(q\le Q_0\)。同理，\(\sum_q|w_q|\ll L^3\)。

## 2. 左权对一个邻域频率的界

设 \(h/q=\ell/d+\beta\)，\(k=dh-q\ell\ne0\)，故 \(|\beta|=|k|/(qd)\)。给定任意固定 \(\nu>0\)，下面的界一致成立：
\[
 |F(h/q)|\ll_\nu A^\nu\left[
 \frac{q}{|k|}+\sqrt{Ad}+\frac{\sqrt{AX}}d
 + A\sqrt{\frac{|k|}{q}}\left(1+\frac{\sqrt X}{d^{3/2}}\right)
 \right].                                                       \tag{3}
\]
在 \(n=ap\in I\) 中，\(p>A^{7/8}/X\ge A^{5/8}\)（严格下界由 \(n>A^{7/8}\) 给出），故 \(p>V,d\)。原 \(p>V\) 不再产生端点，而且 \((n,d)=(a,d)\)。按 \(g=(a,d)\) 分组，写 \(r=d/g, a=g a'\)。在模 \(r\) 的单位群上对 \(\mathrm e(\ell a'p/r)\) 展开乘法特征；系数绝对值之和 \(\le\sqrt{\varphi(r)}\)，主系数是 \(\mu(r)/\varphi(r)\)。这是 Parseval、Cauchy 和 Ramanujan 和在单位类上的精确值，兼顾 \(r=1\)。

**非主特征。** 对每个这样的 \(\chi\) 先应用 [127](127-square-root-bounds-for-every-multiplicative-character.md) (1) 的论证，保留额外扭转 \(n^{it}\)，区间取 \(I\) 的任一子区间，\(|t|\le A^{O(1)}\)。该论证给 \((A/g)^{1/2}A^{o(1)}\)（此处及下文 \(A^{o(1)}\) 表示对每个固定正幂均有相应上界）。具体而言，展开 \(T(ga')\) 得到三个槽，\(\mu(v)\chi(v)\mathbf1_{(v,g)=1}\)、\(\chi(j)\)、\(\chi(p)\log p\)（最后一槽只取素数）；外部有固定除数因子。一项乘积扭转只是在三个槽各加同一个 \(t\)。127 (3) 的 GRH 界本来就容许所有多项式高度。分离 \(U<ga'\le X\) 与子区间的两个乘积端点以后，各槽长度之积 \(\ll A/g\)。\((a',r)=1\) 由特征自动实施，且此处不必排除 \(p\mid A\)。

为加入 \(\mathrm e(\beta n)\)，在每个 \(n\asymp N\) 的段中切成 \(O(1+\sqrt{|\beta|N})\) 段。在中心 \(x_0\asymp N\) 用 \(t=2\pi\beta x_0\)，使 \(\mathrm e(\beta x)x^{-it}\) 的导数模长 \(O(|\beta|\,|x-x_0|/N)\)，故每小段总变差有界。分部求和只需刚才的子区间界。汇总特征和 \(g\mid d\) 后，非主贡献至多
\[
 A^{o(1)}\sum_{g\mid d}\sqrt{A/g}\sqrt{d/g}(1+\sqrt{A|\beta|})
 \ll A^{o(1)}\bigl(\sqrt{Ad}+A\sqrt{|k|/q}\bigr).
\]
这里利用的是原左权的乘积分解，未在每个 \(a\) 上分别支付一次素数平方根界。

**主特征。** 对每个 \(a\)，主特征素数和的连续项为 \(a^{-1}\int_I\mathrm e(\beta x)\,dx\)。它的误差在乘主系数之前是 \(A^{o(1)}\sqrt{A/a}(1+\sqrt{A|\beta|})\)。证明同上切成短段，但在素数变量 \(p\) 上实施；其总线性相位强度仍为 \(O(A|\beta|)\)。由 127 (3) 的同一 Perron 位移、保留主特征在 \(1+it\) 的留数，得到 \(\sum_{p\in J}(\log p)p^{it}=\int_J x^{it}dx+O(A^{o(1)}\sqrt{A/a})\)。高次素数幂成本 \(O(\sqrt{A/a}L^2)\)。模 \(r\) 的缺失素数都不在当前窗口。这里 Perron 中的对数导数可先扣去极点；其在 \(\Re s\ge 1/2+\delta\) 的界和非主情形一样，由对无零解析函数 \((s-1)\zeta(s)/s\) 使用 127 (3) 的圆盘估计得到（只需要 \(\Re s>1/2\) 的区域）。

主系数绝对值 \(\le A^{o(1)}(a,d)/d\)。用 \((a,d)\le\sum_{g\mid(a,d)}g\) 及固定阶除数的逐点 \(A^{o(1)}\) 包络，得到
\[
 \sum_{a\le X}\frac{|T(a)|(a,d)}a \ll A^{o(1)},\qquad
 \sum_{a\le X}\frac{|T(a)|(a,d)}{\sqrt a}\ll\sqrt X A^{o(1)}.
\]
例如第二式中每个 \(g\mid d\) 的贡献经 \(a=g j\) 至多 \(\ll\sqrt g\sqrt{X/g}=\sqrt X\)，第一式同理只付调和和。乘 \(\bigl|\int_I\mathrm e(\beta x)dx\bigr|\ll1/|\beta|\) 得 (3) 的第一项；平方根误差给第三项和最后的 \(\sqrt X/d^{3/2}\) 部分。此处不需要假设逐 \(d\) 的 Möbius 抵消。

## 3. 非互素分母的计数和总费用

固定 \(q,d\)，设 \(v=(q,d)\)。对每个有符号非零 \(k\)，同余 \(dh\equiv k\pmod q\) 无解或在 \(h\bmod q\) 中恰有 \(v\) 解，后者要求 \(v\mid k\)。因此对 \(0<|k|\le H=H_q\) 的候选对数至多 \(2H\)，其 \(1/|k|\) 权总和 \(\ll\log(2H)\)，\(\sqrt{|k|}\) 权总和 \(\ll H^{3/2}\)。再套互素条件只会减少它们。此处按邻域重复计数给正上界，不要求邻域不交。约分条件和 \(q>D\) 保证 \(k=0\) 不可能。

代 (3)、对 \(d\le D\) 求和，固定 \(q\) 的绝对费用（尚未乘 \(|w_q|\)）至多
\[
 A^{o(1)}\left[qD+\sqrt A D^{3/2}H+\sqrt{AX}H+
        \frac{A}{\sqrt q}(D+\sqrt X)H^{3/2}\right].               \tag{4}
\]
关键是主特征额外的 \(\sqrt X/d^{3/2}\) 可在 \(d\) 上求和，不必付 \(D\sqrt X\)。这里 \(D+\sqrt X\ll D\) 因为 \(\kappa\ge1/8\)。按 \(q\le A^{9/16}\) 和 (2)，(4) 四项的指数上界分别为
\[
 9/16+\kappa,\qquad 11/16+5\kappa/6-\epsilon,\qquad
 13/16-2\kappa/3-\epsilon,\qquad 1-3\epsilon/2.
\]
四个指数严格小于 1，可吸收全部 \(A^{o(1)}\) 和 \(\sum_q |w_q|\) 的对数费用。这证明了所述幂节省及 (1)。

## 4. 根据有理分母加宽邻域

同一个幂节省允许把 (2) 的宽度替换为
\[
 \widetilde H_{q,d}=\left\lfloor A^{-\epsilon}
 \left(\frac{q}{(d+\sqrt X/\sqrt d)^2}\right)^{1/3}\right\rfloor .   \tag{5}
\]
也可以取两种宽度的最大值，因为两组被删频率可分别作正上界。为证 (5)，只按 \(d\asymp M\) 分盒。令 \(J_M=M+\sqrt{X/M}\)，则盒内最大宽度 \(H\ll A^{-\epsilon}(q/J_M^2)^{1/3}\)。在这个盒上重复 (4)，但把 \(\sum d^{-3/2}\ll1\) 改成 \(\sum_{d\asymp M}d^{-3/2}\ll M^{-1/2}\)，得到
\[
 A^{o(1)}\left[qM+\sqrt A M^{3/2}H+\sqrt{AX}H+
                         A J_M H^{3/2}/\sqrt q\right].
\]
末项至多 \(O(A^{1-3\epsilon/2})\)。其余三项分别至多 \(A^{9/16+\kappa+o(1)}\)、\(A^{11/16+5\kappa/6-\epsilon+o(1)}\)、\(A^{13/16-\epsilon+o(1)}\)，其中第二项用 \(J_M\ge M\)，第三项只用 \(J_M\ge1\)。二进盒的数目由幂余量支付。举例说，在 \(d\asymp A^{1/12}\) 时，\(J_M\asymp A^{1/12}\)，即使 \(q\) 只在 \(Q_0\) 附近，(5) 的宽度也达到 \(A^{1/9-\epsilon-o(1)}\)。这在保留 \(D=A^{15/64+o(1)}\) 的同时，比统一宽度在这些小分母上大一个固定幂。

**仍待证明。** (1) 中余下的是高分母 \(q=bs\) 上对每个 \(d\le D\) 和既约 \(\ell/d\) 都避开上述有理邻域的实际带符号和。尚未证明该和对每个充分大的偶数为 \(o(A)\)，也没有解除 GRH 依赖。
