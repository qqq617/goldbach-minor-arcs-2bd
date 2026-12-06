# 让正负两族共用未命中端的三枚素因子

在 [232 式 (6)](232-translates-along-the-actual-pair-displacement.md) 中固定 \(A\)，保留 Dirichlet GRH、231 的格、\(X\)、两个素数窗 \(\mathcal R,\mathcal S\)、原右权及两侧的硬截断。加入素数窗 \(\mathcal T=(A^{.000050},A^{.000055}]\cap\mathbb P\)。记 \(\mathcal Q_A\) 为 \(q=rst\) 的集合，其中 \(r\in\mathcal R,\ s\in\mathcal S,\ t\in\mathcal T,\ (q,A)=1\)。\(q\) 唯一确定这三个标签。取
\[
        g_q=1/\varphi(q),\qquad Z_A=\sum_{q\in\mathcal Q_A}g_q,
        \qquad \beta_q=g_q/Z_A .                                    \tag{1}
\]
则 \(Z_A\to\log(3/2)\log(5/4)\log(11/10)>.005\)，一致于偶数 \(A\)。每窗的素数倒数和用 Mertens 公式，整除 \(A\) 的素数在各窗内仅有常数个。

可以在同一个 \(A,a,K\) 内重新选择对端，令 \(q\mid v'\)，使**每个源端、每种符号**都按同一个 (1) 分配质量，合计损失 \(O_B(AL^{1-B})\)（已乘左权）。每个接收端使用的质量至多为其真实右权。再加上 231 的位移条件和 232 的孤立条件，则每族孤立命中质量与 232 的原值相差 \(O_{J,B}(A\ell^{-J}+AL^{1-B})\)。这时 \(v'=rst\,u_1\) 平方自由，且 \(u_1>1\)，所以未命中端至少有四枚不同的素因子。

## 每组三枚标签的可用质量

记 \(c=(a,K),\ \lambda_c=\Pi_A(A^\theta)\Gamma_0(K)/\varphi(a)\)，\(\mathcal U=\mathcal R\cup\mathcal S\cup\mathcal T\)，\(N_*=16^3\)。接收端 \(v'\) 若平方自由、\(P^-(v')>A^\theta\)、\(\omega_{\mathcal U}(v')\le15\)，则给每个 \(q\in\mathcal Q_A,\ q\mid v'\) 分配至多 \(G^\tau(A-av')/N_*\) 的容量，记为 \(C_c^\tau(v';q)\)。其余容量置零。按 \(q\) 的容量总和至多是真实权。令 \(C_c^\tau(q)=\sum_{v'}C_c^\tau(v';q)\)，则
\[
 C_c^\tau(q)\ge\kappa\lambda_c g_q-e_{c,q},\qquad
 \kappa=1/(4N_*),\qquad \sum_{c,q}e_{c,q}\ll_B AL^{-B} .           \tag{2}
\]
两族可用同一组非负误差。

说明所需的合计精度。写 \(R^\tau_{c,d}\) 为格中 \(m\equiv A\bmod ad\) 的真实 \(G^\tau\) 质量减去 \( {\bf1}_{(ad,A)=1}\Gamma_0(K)/\varphi(ad)\)。[230 式 (3) 的证明](230-positive-local-masses-with-two-prescribed-prime-factors.md) 实际给出 \(\sum_c\sum_{d\le A^{.001}}|R^\tau_{c,d}|\ll_B AL^{-B}\)。其中先对每个 \(a,d\) 估计所有细格误差的绝对值和，然后才合计 \(a,d\)。用 \(h_*=a^2 A^{.002}L^M\)，平方根项的合计为 \(O(AL^{C-M/2}\sum_a1/a)\)，主特征低频误差乘 \(\sum_{a,d}1/\varphi(ad)\)。还原硬截断的离散误差按 \(14\tau(A-m)\) 支付，物理格边界按 230 的整数和连续端点界支付。这一绝对值次序在分别保留各组 \(r,s,t\) 时需要。

对 \(P^-(v')>A^\theta\) 用 230 式 (4) 的下、上筛 \(L_z,U_z\)。每个除数标签小于 \(A^{.0001}\)，因为原来 \((4k_0+6)\eta<.0005,\ \theta=\eta c_*/40\)。真密度模型中其中心分别至少为 \(\Pi_A(z)/2\)、至多为 \(2\Pi_A(z)\)，\(z=A^\theta\)。固定 \(q\mid v'\)，以
\[
          L_z(v')-\frac{U_z(v')}{12}
                 \sum_{\substack{l\in\mathcal U\\l\nmid q}}{\bf1}_{l\mid v'}
\]
下估粗糙且 \(\omega_{\mathcal U}(v')\le15\) 的指标。额外素数超过 12 枚时此式非正，其余情形由上下筛夹逼。所有进程标签至多 \(A^{.0001+.000455+.00025}<A^{.001}\)。在 \(d q l\) 中，粗糙筛标签 \(d\) 可唯一读出，额外素数 \(l\) 至多有两种指定方式。故上段的绝对值和只须支付常数次。中心另乘 \(g_q\)，额外素数的概率和至多 \(\log(3/2)+\log(5/4)+\log(11/10)+o(1)<.75\)。从而下界常数至少为 \(1/2-2(.75)/12>1/4\)。在有至多 15 个标记素因子的真实行上再去平方因子，按 \(q\) 除以 \(N_*\) 后合计损失至多 \(O(AL/A^\theta)\)，见 230 的平方计数。这证明 (2)。

## 真实配对与孤立性

只取 231 已保留的格。各源质量 \(X_c^\sigma\le 3c_*\lambda_c/8\)，其中 \(c_*=\log(3/2)\log(5/4)/(4\cdot10^8)\)，故 \(3c_*/8<\kappa Z_A/2\)。仅使用 \(C_c^\pm(q)\ge\kappa\lambda_c g_q/2\) 同时成立的标签。对没通过的 \(c,q\)，由 (2) 有 \(\lambda_c g_q\ll e_{c,q}\)，故未分配的 \(\sum_{c,q}X_c^\sigma\beta_q\ll_B AL^{-B}\)。对通过的 \(c,q\)，取
\[
 b_{E,q}=w_{a,K}\,\beta_q G^\sigma(x)
                    {C_c^{-\sigma}(v';q)\over C_c^{-\sigma}(q)},
 \qquad x=A-av,\quad x'=A-av',\quad v\in X .                      \tag{3}
\]
固定 \(x,q\) 对接收端求和严格给 \(w_{a,K}G^\sigma(x)\beta_q\)。固定 \(v',q\) 时，由 \(X_c^\sigma\beta_q\le C_c^{-\sigma}(q)\)，所用右容量也不超预算。

对同一物理对 \(x,x'\) 合计 (3) 的所有标签，因 \(\sum_q C_c^{-\sigma}(v';q)\le G^{-\sigma}(x')\) 且 \(\beta_q/C_c^{-\sigma}(q)\ll1/\lambda_c\)，仍有
\[
               \sum_q b_{E,q}\ll_{J,B} L^4\ell^{J+4}/W_a .          \tag{4}
\]
两端分别属于 231 原有的 \(X,Y\)。于是 [231 式 (3)、(4)](231-single-hits-with-two-marked-factors-at-the-other-end.md) 的四条线性式仍能删去稀少位移，[232 式 (1)–(4)](232-translates-along-the-actual-pair-displacement.md) 的第五条线性式仍能删去未孤立的命中。两处计数都只用了 (4)、端点的真实粗糙性以及每个 \(a,v,j\) 确定一对物理端点。新边中保留所有通过这些条件的 \(X\) 端，包括 \(V(v)=0\) 的行。\(p,P\) 自身的平移检验只对真命中施加。记所得集合为 \(\mathcal I_q\)，\(M^\sigma\) 为 231 保留格中所有 \(X\) 源的 \(wG^\sigma V\) 质量。逐族有
\[
  \sum_{q\in\mathcal Q_A}\left|
    \sum_{\substack{E\in\mathcal I_q\\\sigma_E=\sigma}} b_{E,q}V(v)
                        -\beta_q M^\sigma\right|
           \ll_{J,B} A\ell^{-J}+AL^{1-B}.                           \tag{5}
\]
在恢复删项前，每项均以 \(\beta_q M^\sigma\) 为上界，故按标签取绝对值并不增加损失。\(M^+-M^-\) 与 232 式 (6) 的剩余差相差同阶。这里比较的是两个配法的源端质量，个别接收端和位移可以改变。
