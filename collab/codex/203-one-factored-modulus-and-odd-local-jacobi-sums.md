# 用一个可选择的复合模数表示每个例外偶数的余项

沿用 [200](200-the-diagonal-in-complete-sums-at-every-exceptional-shift.md) 的 Dirichlet GRH、原频率 \(A\)、整盒系数 \(f_n,g_m\) 和积分 \(I(A)\)。本篇在 199 保留的范围内选 \(q\asymp N\)，让 \(q\) 的所有素因子互异且与 \(A\) 互素。记
\[
 j=\lceil\ell\rceil,\qquad P=N^{1/(3j)},\qquad
 u=p_1\cdots p_j,\qquad q=ur,\qquad r\asymp N^{2/3}.
\]
各 \(p_i\) 在 \([P,(1+c/j)P]\) 内，\(c>0\) 固定。记 \(s=\omega(q)=j+1\)，\(\varphi=\varphi(q)\)，\(T_F(\chi)=\sum_n f_n\chi(n)\)，\(T_G(\eta)=\sum_m g_m\eta(m)\)，特征在非单位上延零。

对每个 \(p\mid q\)，任取局部特征对名单 \(\mathcal D_p\)，每行、每列均至多有 \(p^{1/2-\sigma}\) 项，其中 \(0<\sigma<1/2\) 固定。记 \(\mathcal H(q)\) 为满足以下全部条件的特征对集合
\[
  \forall\,p\mid q,\qquad
  \chi_p,\eta_p\ \text{均非实},\qquad
  (\chi_p\eta_p)(-1)=-1,\qquad (\chi_p,\eta_p)\notin\mathcal D_p .
\]
记 \(J_p(\alpha,\beta)=\sum_{x\bmod p}\alpha(x)\beta(1-x)\)。在下文给出的固定 \(r\) 窗口内，对每个 \(A\)，除至多 \(O(N^{13/24})\) 枚素数 \(r\) 外，其余每个 \(r\) 和**任意**一组上述 \(p_i\nmid A\) 都有
\[
 \boxed{\displaystyle
 I(A)=\frac{2^s}{\varphi^2}
 \sum_{(\chi,\eta)\in\mathcal H(q)}
     T_F(\chi)T_G(\eta)\overline{(\chi\eta)(A)}
                 \prod_{p\mid q}J_p(\bar\chi_p,\bar\eta_p)
       +O_{\sigma,J,K,W}(A\ell^{-J}).}                             \tag{1}
\]
特别是 \(\chi,\eta,\chi\eta\) 的导子在此都恰为 \(q\)。未决的充分条件是对每个例外 \(A\) 在至少一个这样的模数上把 (1) 的主和（包括前置系数）压到 \(o(A)\)。模数和名单可随 \(A\) 改变。

## 同一个大素因子同时排除全部非对角例外

在 199 的 \(W>0\) 内部选闭区间 \([a,b]\subset(1,2)\)，取 \(a<d_1<d_2<b\) 及足够小的 \(c>0\) 使 \(e^cd_2<b\)。取 \(d_1N^{2/3}\le r\le d_2N^{2/3}\)。于是 \(aN<q<bN\)，\(b_q\varphi\asymp1/N\)，\(q/P^+(q)=u\ge N^{1/3}\)，且 \(q\in\mathcal G\)。由普通素数定理在 RH 下的余项，在规定的相对宽度 \(c/j\) 内有 \(\gg P/(j\log P)\) 枚素数，大于 \(j+\omega(A)\)。例如用 \(\vartheta(x)=x+O(\sqrt x\log^2 x)\) 即可。大素数窗口中也有 \(\asymp N^{2/3}/L\) 枚素数。

取 200 式 (3) 的 \(\eta=1/24\)，把其中阈值 \(NL^{-D_0}\) 以上的频率记为 \(\mathcal B_A\)，其中 \(D_0\) 可预留。排除 \(r\mid A\)，并对每个 \(B\in\mathcal B_A,\ B\ne A\) 排除 \(r\mid B^2-A^2\)。每个这样的非零整数为 \(O(N^2)\)，故只有 \(O(1)\) 枚规定尺度的素因子。总共排除 \(O(N^{13/24})\) 枚，独立于 \(u\) 的选择。

对所有其余 \(r\)，任取 \(t^2=1\bmod q\)。定义单位群平均
\[
 D_q(t)=\frac1\varphi\sum_{h\in U_q}F^\square(th/q)G^\square(th/q)
                  {\rm e}_q(-Ah)
       =\frac1\varphi\sum_B R_A(B)c_q(B-At).
\]
先单独提出 \(B=A\)。在其余频率中，\(\mathcal B_A\) 以外的绝对贡献合计 \(\ll NL^{-D_0}\tau(q)\)，因为对每个 \(d\mid q\) 计数 \(O(1+N/d)\) 个 \(B\)，且 \(\varphi\asymp q\asymp N\)。在 \(\mathcal B_A\setminus\{A\}\) 中 \(r\nmid B-At\)，故 \(|c_r(B-At)|=1,\ |c_u(B-At)|\le\varphi(u)\)。由 199 式 (4)，这一部分合计
\[
      \ll N^{13/24}N\ell^{O(1)}/(r-1)=N^{7/8+o(1)} .
\]
因此，对每个固定 \(D>0\) 都有
\[
        D_q(t)=R_A(A)c_q(A(1-t))/\varphi+O_D(NL^{-D})             \tag{2}
\]
并且对全部局部反射同时一致。这里 \(\tau(q)=2^s\ll L^{O(1)}\)。

对 \(t\) 作 201 式 (2) 的傅里叶反演，选取每处 \((\chi_p\eta_p)(-1)=-1\) 的一个模式。其对角权精确等于
\[
             w(q)=\prod_{p\mid q}\frac{1+1/(p-1)}2
                         =\frac{q}{2^s\varphi}.                    \tag{3}
\]
这个模式在 (2) 的原归一化下贡献 \(w(q)R_A(A)+O_D(NL^{-D})\)。第 202 篇容许在原总和中删去这一模式。本篇用单模平均并显式除以 \(w(q)\)，它的倒数只增长为固定对数幂。

## 在每个素因子上同时删去实特征和稀疏配对

把 \(F^\square(h/q),G^\square(h/q)\) 在 \(U_q\) 上展开。包括常数在内的两列系数记为 \(\alpha_\chi,\beta_\eta\)。对任意预先固定的整盒精度，存在
\[
 H=L^{O_{D,J,K}(k+1)}\tau(q)^{O(1)}
 \quad\text{使得}\quad
 \|\alpha\|_\infty+\|\beta\|_\infty\ll H,\qquad
 \|\alpha\|_2+\|\beta\|_2\ll\sqrt N H .
\]
常数分量用 199 式 (3)。对每个 \(g=(n,q)\) 的非主特征，用 192 式 (7) 乘模 \(q/g\) 的单侧 Gauss 因子再除以 \(\varphi(q/g)\)，之后合并至多 \(\tau(q)\) 个提升。因 \(q\) 平方自由，各局部单侧 Gauss 因子的模至多为素数的平方根。所需的明确对数损失由 199 式 (3) 前后的盒数及素数槽估计给出。因 \(\log P=(\log N)/(3j)\)，对任意固定 \(\xi,D>0\) 均有 \(H^2s^2P^{-\xi}\ll_D L^{-D}\)。

归一化矩阵 \(K_q(\chi,\eta)=\varphi^{-1}\mathcal G_q(\chi\eta;-A)\) 是局部矩阵的张量积。每个局部矩阵是两个酉特征傅里叶矩阵夹一个模长为 1 的对角矩阵，范数为 1。局部奇模式投影相当于对矩阵 \(K_p\) 作 \((K_p-D_pK_pD_p)/2\)，其中 \(D_p(\chi_p,\chi_p)=\chi_p(-1)\)，所得矩阵范数至多 1。至少一处局部特征为实的单边系数，在两列中分别有 \(\ell^2\) 范数 \(\ll\sqrt N H(s/P)^{1/2}\)，因为模 \(p\) 只有两个实特征。可首先删掉这些行和列。

每个局部矩阵元的模至多 \(\sqrt p/(p-1)\)，这里 \(p\nmid A\)。由行列绝对和界，奇模式内落在 \(\mathcal D_p\) 上的子矩阵范数为 \(O(p^{-\sigma})\)。对 \(s\) 个因子作张量积，逐因子替换的总范数差至多 \(\exp(O(sP^{-\sigma}))-1\ll sP^{-\sigma}\)。故两种删项在原单模平均下的费用至多
\[
              O\!\left(NH^2\left((s/P)^{1/2}+sP^{-\sigma}\right)\right).
\]
此界在除以 \(w(q)\) 后仍小于任意固定的 \(NL^{-D}\)。

留下的每个单侧特征在所有 \(p\mid q\) 处非主，所以只有 \(g=1\) 的分量能够提升到它。左系数恰为 \(T_F(\chi)\tau_q(\bar\chi)/\varphi\)，右边同理，\(\tau_q(\rho)=\sum_{x\in U_q}\rho(x){\rm e}_q(x)\)。局部乘积特征为奇，因而也非主。使用
\[
 \tau_q(\bar\chi)\tau_q(\bar\eta)\mathcal G_q(\chi\eta;-A)
     =q\,\overline{(\chi\eta)(A)}\prod_{p\mid q}J_p(\bar\chi_p,\bar\eta_p).
\]
这是 Gauss–Jacobi 恒等式、\(\tau_q(\rho)\tau_q(\bar\rho)=q\rho(-1)\) 与 Jacobi 和的中国剩余分解。合并原有的 \(\varphi^{-3}\) 与 (3)，得到 (1) 中的 \(2^s/\varphi^2\)。从 \(R_A(A)\) 回到 \(I(A)\) 使用 200 开头的误差。[Gauss 与 Jacobi 恒等式，Conrad 定理 2.2、2.4、3.15](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf)

## 检验局部矩阵范数是否随因子个数下降

在 \(K_q\) 的两边都放同一单位向量 \(v_\chi=\overline{\chi(h_0)}/\sqrt\varphi\)。仅保留局部全奇模式时，双线性式的模等于
\[
 \prod_{p\mid q}
 \left|\sin\!\left(2\pi A h_0\,\overline{q/p}/p\right)\right| ,
\]
其中 \(\overline{q/p}\) 为模 \(p\) 的逆元。这由单位反射和特征正交直接算得。用中国剩余定理选单位 \(h_0\)，令各 \(Ah_0\overline{q/p}\bmod p\) 均为离 \(p/4\) 最近的整数。乘积为 \(1-O(s/P^2)\)。因向量各分量等模，去掉局部实特征及上述稀疏名单的损失为 \(O((s/P)^{1/2}+sP^{-\sigma})\)。故剩余归一化矩阵的算子范数至少为 \(1-o(1)\)。

这个下界也容许真实系数所满足的共轭对称性 \(F(-h)=\overline{F(h)}\)。把位于 \(h_0,-h_0\) 的两个正交单位向量记为 \(v^+,v^-\)，上文的 \(v=v^+\)。取 \((zv^++\bar z v^-)/\sqrt2\)，其中 \(|z|=1\)。加性分子函数只在 \(\pm h_0\) 非零，且两值互为共轭。在全奇模式的双线性式中，两点的交叉项为零，因为每次反射同时平移两个分子函数。记 \(v^+\) 的双线性式为 \(M\)，则新向量给 \({\rm Re}(z^2 M)\)，可取 \(z\) 使之等于 \(|M|\)。每个特征系数的模至多 \(\sqrt{2/\varphi}\)，故同一删项误差仍成立。式 (1) 的逐点 \(o(A)\) 还需要利用两列真实素数槽系数的算术结构。
