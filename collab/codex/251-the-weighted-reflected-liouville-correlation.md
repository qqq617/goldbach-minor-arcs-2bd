# 第 250 篇式 (4) 与 Corrádi–Kátai 反射相关猜想

**结论。** 在原 Dirichlet GRH 和第 243–250 篇的估计下，250 式 (4) 中显式余项为 \(o(A)\)，严格等价于下文式 (2) 中带指定素因子窗口和对数权的 Liouville 反射相关估计。最接近的具名公开猜想是 Corrádi–Kátai 猜想。它控制无权全区间的和。下面给出两者的精度差异，以及单凭 Jacobi 核无法给出所需抵消的一个精确例子。没有建立与所比较的公开猜想的双向归约。

## 从真实系数得到等价命题

记 \(\lambda(n)=(-1)^{\Omega(n)}\)，素因子按重数计。为避免混淆，将 247 选取的小奇素数改记为 \(\rho\)。置 \(L=\log(2A),\ \ell=\log L,\ J_A=[A/3,2A/3]\)。令 \(R_{250}(A)\) 为 250 式 (4) 右边**含 \(L^2\) 和实部的显式和**。固定该文允许的参数及删项规则。下述渐近均可沿全体充分大的偶数，或沿同一个指定的例外偶数集合取极限。

用 243 中完整的窗口、互素条件和权定义
\[
 u_A(n)={\bf1}_{J_A}(n)\!\!\sum_{\substack{p\mid n\\p\ {\rm 合格}}} U_p(n/p),
 \qquad
 v_A(m)={\bf1}_{J_A}(m)\!\!\sum_{\substack{b\mid m\\b\ {\rm 合格}}}|W_b(m/b)| .
\]
两个权均在 \([0,1]\) 内。左侧 \(n=apP\) 的较小大素数 \(p\) 由排序确定，右侧 \(m=behu\) 的 \(b\) 是唯一最大素因子，\(e\) 由小素因子确定。两种有序的 \(h,u\) 若均合格，原 \(Y_I\) 中的两份互补对数权照计。对 \(n+m=A\)，若 \(p=b\) 则 \(p\mid A\)，已由互素条件排除。[第 241 篇的权](241-matching-the-markers-with-a-common-right-cofactor.md) · [第 243 篇式 (1)–(3)](243-the-progression-for-the-two-actual-large-primes.md)

在左侧支撑上 \(\Omega(n)=3\)。在右侧，正标记 \(e\) 为素数时 \(\Omega(m)=4\)，负标记 \(e=rs\) 时 \(\Omega(m)=5\)。因此 \(\lambda(n)=-1,\ \lambda(m)=\sigma(e)\)，右列取绝对值后恰可用 \(-\lambda(n)\lambda(m)\) 恢复原符号。由此逐项得到
\[
 L^2\sum_{p,b}\sum_{k<N_{p,b}}F_{p,b}(k)G_{p,b}(k)
   =-L^2\sum_{1\le n<A}u_A(n)v_A(A-n)\lambda(n)\lambda(A-n).        \tag{1}
\]
左边经 247 式 (1) 等于共同素数幂网格上的完整和。246 估去的原窗仅费 \(O(A^{1-c})\)，250 的特征删项费 \(O_{D,\epsilon}(AL^{-D})\)。故对原来的全部 \(p,b\)，(1) 的两边与 \(R_{250}(A)\) 之差均为 \(O_{D,\epsilon}(AL^{-D})\)，任取固定 \(D>0\)。若另外先删去了 243 末段的近邻素数对，再加 \(O_J(A\ell^{-J})\) 即可。除以 \(A\) 后这些误差均趋于零，从而在同一偶数集合上有双向等价
\[
 \boxed{\quad R_{250}(A)=o(A)\quad\Longleftrightarrow\quad
     \sum_{1\le n<A}u_A(n)v_A(A-n)\lambda(n)\lambda(A-n)
                           =o\!\left(\frac{A}{L^2}\right).\quad}     \tag{2}
\]
式 (2) 控制两族质量之差的绝对值，无须假定任一族有正的渐近密度。[第 247 篇式 (1)、(2)](247-reciprocal-phases-of-the-two-sampling-primes.md) · [第 250 篇式 (4)](250-the-dense-primitive-character-correlation.md)

## 无权猜想的精度能分辨什么

Corrádi–Kátai 猜想断言 \(C(A)=\sum_{1\le n<A}\lambda(n)\lambda(A-n)=o(A)\)，\(A\) 遍历正整数。它和 (2) 使用相同的反射 \(n\mapsto A-n\)。Mangerel 的论文明确写出了这个猜想，另证了大整数上的 \(|C(A)|<A-1\)。他在 Dirichlet GRH 下关于充分大偶数的结果保证存在 \((-1,-1)\) 的表示。Krishnamoorthy 的二元估计给出坏整数的个数上界。这些结论各有自己的量词和精度。[Corrádi–Kátai 原文（1969）](https://link.springer.com/article/10.1007/BF01898987) · [Mangerel，§1.1](https://arxiv.org/pdf/2404.12117#page=1) · [Mangerel，定理 1.2](https://arxiv.org/pdf/2412.17199#page=2) · [Krishnamoorthy，定理 2 与猜想 1](https://arxiv.org/pdf/2608.13266#page=2)

令 \(S_A=\{1\le n<A:u_A(n)v_A(A-n)>0\}\)。对 243 式 (4) 取全部素数对，两侧素数倒数和各为 \(O(1)\)，且 \(A/\varphi(A)\ll\ell\)。这给出
\[
  \sum_{n\in S_A}u_A(n)v_A(A-n)\ll \frac{A\ell}{L^2},
  \qquad |S_A|\ll \frac{A\ell}{L^2}.                                \tag{3}
\]
第二式也可直接由第一式得到。每次命中有 \(p,P>A^{.4445},\ b>A^{.449}\)，且在一个合格有序槽中 \(u>A^{.011},\ hu\le A\)。所以 \(\log(pP)/L,\ (\log b)/L,\ \log u/\log(hu)\) 均有固定正下界。于是沿同一批偶数
\[
 C(A)=\sum_{\substack{1\le n<A\\ n\notin S_A}}\lambda(n)\lambda(A-n)
                         +O(A\ell/L^2).
\]
删去本题的整个支撑，公开猜想在 \(o(A)\) 精度上的断言保持等价。反过来，(2) 只检验 \(S_A\) 内的一个加权和，对补集没有给出估计。这个计算排除了单靠取子和或补回窗口的归约。它没有排除将来利用 Liouville 函数的其他算术性质建立蕴含。

一个可以从公开猜想直接推出的限制是两端均为奇数。对偶数 \(A\)，偶数 \(n=2t\) 的子和恰为 \(C(A/2)\)，因为 \(\lambda(2)^2=1\)。因此奇数 \(n\) 的子和为 \(C(A)-C(A/2)=o(A)\)。这一步使用了标准猜想在 \(A\) 与 \(A/2\) 两个整数上的结论，所得精度仍是 \(o(A)\)。它保留的整数远多于式 (2) 指定的素因子窗口。

标准二点 Chowla 问题使用固定平移的线性式，Elliott 的相应形式对乘法函数另有假设。这里平移随 \(A\) 变化，\(u_A,v_A\) 还选择精确的素因子数和大小。二元 Hardy–Littlewood 猜想也有一个具体的适用障碍。若固定 \(a,p,b,e,h\)，余下两枚素数满足 \(M P+H u=A\)，其中 \(M=ap,\ H=beh\)。有解时 \((M,H)=1\)，因为两者都与 \(A\) 互素。因此 \(MP\) 以步长 \(MH\) 变化，而 \(MH>A^{.073+.4445+.449+.058}=A^{1.0245}\)。每个这样的切片在 \(J_A\) 里连整数候选都至多一个。固定系数、长区间中的素数对渐近不能逐切片代入这里。二元 Goldbach 自身计两枚素数之和，(1) 则只取了具有上述分解的两个合数。[Tao，二点 Chowla 与 Elliott 的陈述](https://arxiv.org/abs/1509.05422) · [Green–Tao，猜想 1.2、1.4](https://arxiv.org/pdf/math/0606088#page=4)

## Jacobi 核与真实系数的作用

令 \(q=\rho^m,\ m\ge2,\ (A,q)=1,\ \Phi=\varphi(q)\)。在 \(\psi,\omega,\psi\omega\) 均本原时，定义 \(J_q(\alpha,\beta)=\sum_{x\bmod q}\alpha(x)\beta(1-x)\)，特征在非单位上取零。第 250 篇式 (2) 的系数严格等于
\[
  C_q(\psi,\omega;A)=\frac{q}{\Phi^3}\,
                   \overline{\psi\omega}(A)\,J_q(\bar\psi,\bar\omega). \tag{4}
\]
将 \(J_q(\bar\psi,\bar\omega)=\tau(\bar\psi)\tau(\bar\omega)/\tau(\overline{\psi\omega})\) 及
\(\tau(\psi\omega)\tau(\overline{\psi\omega})=(\psi\omega)(-1)q\) 代入即得，负号的特征值相消。素数幂剩余环上的单个 Jacobi 和已有显式求值。Xi 的等分布定理研究有限域 \(\mathbb F_q\) 上的特征，使用特征集合上的平均。这里的群是 \((\mathbb Z/\rho^m\mathbb Z)^\times\)，其阶为 \(\Phi\)，而且 \(d^\sharp,g^\sharp\) 随 \(p,b,A\) 和素因子窗口变化。[Long–Pigno–Pinner，素数幂上的 Jacobi 和](https://arxiv.org/abs/1410.6179) · [Xi，有限域上的 Jacobi 和等分布](https://arxiv.org/abs/1809.04286)

还能直接检验一种可能的通用估计。对任意单位 \(x,y\bmod q\)，展开两个加性相位，再对单位分子求和，给出精确恒等式
\[
 \sum_{\psi,\omega,\psi\omega\ {\rm 本原}}
       C_q(\psi,\omega;A)\psi(x)\omega(y)
 =\frac1{\Phi}\sum_{v\bmod q}^{*}{\rm e}_q(v(x+y-A))
 =\frac{c_q(x+y-A)}{\Phi}.                                           \tag{5}
\]
取 \(x=y=A\bar2\bmod q\)，右边恰为 1。即使按 250 式 (1) 再删去每个顶点度数至多 \(q^{1/2-\epsilon}\) 的特征对，左边仍为 \(1+O(q^{-\epsilon})\)。被删的边数至多 \(\Phi q^{1/2-\epsilon}\)，每项模长为 \(q^{3/2}/\Phi^3\)。因此在 (5) 的归一化下，对**任意两组模长至多 1 的分离系数**都要求 \(o(1)\) 的局部估计是假的。若改为对 \(J_q/\sqrt q\) 乘同一组相位后以 \(\Phi^{-2}\) 取平均，由 (4) 算出的完整值是 \(\Phi/q^{3/2}\)，它已趋于零。这说明即使对同一例子，常见的一阶矩归一化与本题也能给出不同结论。这个反例只针对全称系数估计。250 式 (4) 的算术权另有素数分解约束，其逐偶数 \(o(A)\) 仍待证明。[真实权与 Jacobi 恒等式的有限复算](check_251.py)
