# 孤立命中的大素因子与真实标记 \(e\) 的联合剩余类

沿用 [234 式 (1)、(3)、(5)](234-three-prime-labels-with-the-same-weights-for-both-signs.md)，固定原偶数 \(A\) 及 Dirichlet GRH。在每个命中上写
\[
       v=pP,\quad p<P,\qquad x=beQQ',\quad Q<Q',\qquad av+x=A .
\]
\(b,e\) 及两枚右素数的无序对由 \(x\) 唯一决定，原 \(h\) 窗的对数权包含在 \(G^\sigma\) 中。正族的 \(e\) 是素数，负族的 \(e\) 是两枚指定素数的乘积。[224 的因子与权](224-the-two-semiprime-quotients-on-the-middle-rows.md)

对实际接收端的三素数标签 \(q=rst\)，令 \(U_q=(\mathbb Z/q\mathbb Z)^\times\)，设
\[
 \mathcal D_q=\{(\alpha,\epsilon,\gamma,\nu)\in U_q^4:
                                       A-\alpha\nu\in U_q\},\qquad
 \mathcal H_q=\mathcal D_q\times U_q .                              \tag{1}
\]
前四个坐标是 \(a,e,Q,v\bmod q\)。选第五坐标 \(z=p\bmod q\) 时，可读出 \(P=\nu/z\bmod q\)。选 \(z=b\bmod q\) 时，可读出 \(Q'=(A-\alpha\nu)/(\epsilon\gamma z)\bmod q\)。两种记录都包含 \(j=-\nu\bmod q\)。写 \(m^\sigma_q(d,z)\) 为 [234](234-three-prime-labels-with-the-same-weights-for-both-signs.md) 的保留孤立命中在该记录上的总质量。对两种记录、两种真实符号分别有
\[
 \sum_{q\in\mathcal Q_A}\ \sum_{(d,z)\in\mathcal H_q}
   \left|m^\sigma_q(d,z)-{\beta_q M^\sigma\over|\mathcal H_q|}\right|
                  \ll_{J,B} A\ell^{-J}+AL^{1-B}.                   \tag{2}
\]
因此凡是在 (1) 上均值为零的有界测试，逐偶数都给 \(o(A)\)，函数可以随 \(A,q\) 选择。例如可在原权上再乘
\[
                   \left(\frac p r\right)
                   \left(\frac e s\right)
                   \left(\frac{bQ'}t\right) .                       \tag{3}
\]
这是命中端真因子、决定符号的真标记与接收端三枚素因子的共同检验。给定 \(d\) 后，第一枚 Legendre 符号在 \(z=p\in U_q\) 上的均值为零。

## 带三枚标签的加性大筛

先恢复 234 式 (3) 的未删源边际，给每个源分配全部 \(\beta_q\)。对只依赖源端与标签的测试，这一替换按标签及记录的总变差至多为 234 式 (5) 的损失，因为各处只去掉非负命中质量。

设 \(q_{\max}=A^{.000455},\ t_0=A^{.000050}\)。对 \(1<g\mid q\) 有 \(g>t_0\)，并且 \(\sum_{q:g\mid q}\beta_q\ll1/g\)。后式把 \(g\) 中已确定的素数剥出，其余各窗用有界的素数倒数和。取 \(k\) 维整数盒，边长 \(N_i\ge 2q_{\max}^2\)，体积 \(V_0=\prod_i N_i\)。对盒中任意系数 \(f\)，有
\[
 \sum_q\beta_q\sum_{\mathbf c\bmod q}
   \left|\sum_{\mathbf n\equiv\mathbf c\bmod q} f(\mathbf n)
                    -q^{-k}\sum f\right|
                \ll_k t_0^{-1/2} V_0\|f\|_\infty .                 \tag{4}
\]
用每个 \(q\) 上的 Cauchy、Parseval 后，平方上界中的频率是 \(\mathbf h/q\ne\mathbf0\bmod1\)。把它们按最小公共分母 \(g\) 合并，权重至多为 \(O(1/t_0)\)。每个坐标都在分母不超过 \(q_{\max}\) 的既约分数集内，按坐标依次用一维加性大筛得 \(\ll_k\prod_i(N_i+q_{\max}^2)\sum|f|^2\)。每个有理频率向量按最小公共分母只出现一次。开方给 (4)。证明同样适用于平移的盒及有孔的支撑。[233 式 (3) 的一维估计](233-displacement-residues-at-the-actual-marked-partner.md) · [Montgomery 与 Vaughan](https://doi.org/10.1112/S0025579300004708)

## 左因子与右因子的两种记录

先固定 \(a,p,e,Q\)。真实单位条件给 \((ap,eQ)=1\)，因而 \(P\) 在模 \(eQ\) 的唯一剩余类上。写 \(P=P_0+neQ\)，\(n\) 的区间长度至多 \(O(U)\)，其中
\[
 U=A/(ap eQ)\ge A^{.157},\qquad
 p\le A^{.4635},\quad e\le A^{.059},\quad Q\le A^{.2465}.
\]
可用长度 \(O(U)\) 且 \(\ge U\) 的盒补零。每个 \(n\) 上的源权至多 \(L^2\)，因为 \(P\) 决定 \(x\) 和剩下的真因子。所有 \(q\) 都与 \(eQ\) 互素，故 (4) 在该片上可把 \(P\bmod q\) 换为均匀变量，总变差 \(\ll t_0^{-1/2}UL^2\)。对 \(a,p,e,Q\) 合计 \(U\) 至多 \(O(A)\)，各窗的素数倒数和有界，负族的 \(1/e\) 可由其两枚素因子的倒数积合计。

再对 \((a,p,e,Q)\) 的边际作二进分盒。每坐标均大于 \(A^{.05}\)。在体积为 \(V_0\) 的盒内，上段的进程计数给每组坐标的权至多 \(O(AL^2/V_0)\)。用四维 (4)，再对 \(O(L^4)\) 个盒合计。因此，在两次替换后，\((a,p,e,Q,P)\) 的五个模 \(q\) 坐标可取独立均匀变量，乘总质量 \(M^\sigma\)，平均总变差为 \(O(A L^6 t_0^{-1/2})\)。

对 \(z=b\) 的另一种记录，固定 \(a,e,Q,Q'\)，沿 \(b\equiv A/(eQQ')\bmod a\) 计数，空片略去。在非空片上 \(U'=A/(aeQQ')\gg A^{.449-.074}\)。每个 \(b\) 确定 \(v\) 和命中时的 \(p,P\)。先对该进程的整数下标用 (4)，再对 \((a,e,Q,Q')\) 的边际用四维 (4)。这里 \((q,a)=1,\ \sum_{a,e,Q,Q'} U'\ll A\)，每个二进盒内的边际仍至多为 \(O(AL^2/V_0)\)。所得五个均匀变量是 \((a,e,Q,Q',b)\)。

最后恢复单位条件。在两种五元均匀模型中，任一坐标非单位，或互补母整数在某个标签素数处为零，其概率合计 \(O(1/t_0)\)。例如在右侧模型中须有 \(A-beQQ'\) 为单位。因 \((q,A)=1\)，固定其余单位坐标，每枚标签素数只排除一个剩余类。真质量 \(\ll AL^2\)，条件化的费用可支付。条件化后，两种记录都与 (1) 一一对应，\(|\mathcal H_q|=\varphi(q)^4\prod_{l\mid q,\ l\ {\rm prime}}(l-2)\)。这证明 (2)。

这两种记录分别给出一个边际分布。对于常函数，(2) 中模型的带符号质量是 \(M^+-M^-\)，其大小仍待估计。[236](236-three-short-frequency-intervals-for-the-isolated-hit-difference.md) 将这项总差写成三枚标签素数上的短频率和。
