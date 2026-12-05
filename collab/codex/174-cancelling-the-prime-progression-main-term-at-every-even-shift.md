# 在每个原偶数上估计整个素数进程的连续主项

固定 \(0<\theta<1/2\)。在 172 (9) 采用 \(D_b=\lfloor b^\theta\rfloor\)，沿用其 \(A,L,Y,I,Q_0,J_b,f,K_J\)。这里使用 (9) 中 \(dk,d'k'\ge b/Y\) 的完整窗口。写 \(m=A-n>0\)。对每个固定 \(K>0\)，把所有真实素数进程 \(\sum_{p\equiv r\bmod d}(\log p)\delta_p\) 换成标准连续项 \(dy/\varphi(d)\)，所得整份带符号主项 \(M_\theta(A)\) 满足
\[
                 |M_\theta(A)|\ll_{\theta,K,\varepsilon}
                             A^{1/2+\theta+\varepsilon}
                 \qquad (\varepsilon>0).                              \tag{1}
\]
特别是选 \(\theta=1/3\) 时得到 \(A^{5/6+\varepsilon}\)。这是在 (9) 确切的振荡权重上求出的主项界。调用冻结余项的等价表示时沿用 Dirichlet GRH，估计 (1) 的积分是初等的。[172 的公式 (7)–(9)](172-prime-grid-large-sieve-and-farey-coordinates.md)

## 等差数列与实数区间

将 \((B,C]\) 切成 \(O(L)\) 个形如 \((P,2P]\cap(B,C]\) 的不交区间。固定 \(d,d',k\ge1\)，其中 \((d,d')=(d,k)=1\)。用 172 (7) 的同一 \(\ell\) 并取 \(r=d'k\bmod d\)。在 \(d=1\) 时按模 1 的唯一类及 \(\varphi(1)=1\) 理解。令 \(J_y=\{1\le s\le U:sy>Q_0\}\)。定义 \(\mathcal I=\mathcal I(P,d,d',k)\) 为此实数区间内所有满足
\[
 \max(d,d')\le y^\theta<d+d',\quad
 y>d'k,\quad y\le Y d k,\quad (Yd'-d)y\ge Yd'^2 k                  \tag{2}
\]
的 \(y\)。它是一个区间，端点的严格性如式所示。当 \(y=b\) 是模 \(d\) 的 \(r\) 类素数时，\(k'=(b-d'k)/d\) 为正整数，(2) 就是 (9) 的原窗口。反过来，(9) 中的每个元组都满足这些条件。区间为单点时保留可能出现的离散原子，其连续积分为零。

记这条进程的有符号测度为
\[
 d\nu_{d,r}(y)=
 \sum_{p\equiv r\bmod d,\ p\ {\rm prime}}(\log p)\,\delta_p(dy)
                      -\frac{dy}{\varphi(d)}.
\]
由 (1)，冻结余项的算术目标精确到 \(O_K(AL^{-K})\) 等于
\[
 \sum_{P}\sum_{d,d',k}\sum_{n\in I\cap\mathbb Z}
 f(n)\mathrm e(-m\ell/d)
 \int_{\mathcal I(P,d,d',k)}
       K_{J_y}(m)\,\mathrm e\!\left(-\frac{mk}{dy}\right)
       \frac{d\nu_{d,r}(y)}{y}.                                      \tag{3}
\]
三个正整数的限制包括上述两个互素条件，只须计非空的 \(\mathcal I\)。取 \(\varepsilon<1/2-\theta\) 使 (1) 有固定幂余量。在 (2) 中出现的 \(y\) 依赖只涉及真实大小，故可以先对连续项积分再求和。

## 带移动小因子截断的积分界

对 \(\mathcal I\) 的任何子区间 \(J\) 和任意 \(m\ge1\)，
\[
 \left|\int_J \mathrm e\!\left(-\frac{mk}{dy}\right)\frac{dy}{y}\right|
          \ll \frac{dP}{mk}.                                          \tag{4}
\]
换元 \(t=1/y\) 后，积分变成 \(\mathrm e(-mkt/d)\,dt/t\) 在 \(t\asymp1/P\) 上的区间积分。相位导数常数，分部积分一次，\(1/t\) 的最大值和总变差均为 \(O(P)\)。由于 \(J_y\) 随 \(y\) 单调，逐个 \(s\) 插入条件 \(y>Q_0/s\) 仍只切一个区间。由 172 §2 的 \(\sum_s|k_s c_s(m)|\ll L^2\tau(m)\)，在 (4) 的被积函数中乘 \(K_{J_y}(m)\) 最多再付 \(O(L^2\tau(m))\)。没有用素数分布误差去估计这个连续项。

置 \(D=P^\theta\)。对 (2) 中任何实数 \(y\) 写 \(k'=(y-d'k)/d>0\)。172 (8) 的大小推导只用了正性和 (2)，所以在这里也有 \(d,d'\ll D\)、\(P/(O(Y)D)\le k\ll YP/D\)。在主项中对固定 \(P,d,d',k\) 先作积分，再取绝对值，由 \(d/\varphi(d)\ll A^{o(1)}\)，总量至多
\[
 A^{o(1)}\sum_{n\in I}\frac{|f(n)|\tau(m)}m\,
       P\sum_{d,d'\ll D}\ \sum_{1\le k\ll YP/D}\frac1k
       \ll A^{o(1)} P D^2 .                                          \tag{5}
\]
第三个和是调和和。第一个和也至多 \(A^{o(1)}\)，因为 \(|f(n)|\le L\tau(n)\)、\(1\le m<A\) 且固定阶除数函数逐点为 \(A^{o(1)}\)。所有 \(A^{o(1)}\) 均可被任意固定正幂吸收，常数可依赖 \(K,\theta\)。用 \(P\le C\le\sqrt A\) 合计各尺度，证得 (1)。

**留下的具体估计。** 取 \(\theta=1/3\)，(3) 中的模数 \(d\) 在 \(P^{1/3}\) 乘除对数幂的范围内。所需的是这整个素数进程偏差在每个充分大的偶数上为 \(o(A)\)。即使模数低于 \(\sqrt P\) 一个固定幂，振荡参数 \(mk/(dP)\) 在 \(m\asymp A,\ d\asymp P^{1/3},\ k\asymp P^{2/3}\) 时仍为 \(A/P^{2/3}\)。直接将被积权作全变差、逐进程套 GRH 的 \(O(\sqrt P\log^2 A)\) 素数计数误差，无法从 (5) 的积分抵消取得同一节省。
