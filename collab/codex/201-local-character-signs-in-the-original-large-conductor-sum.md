# 第 199 篇的大导子和按局部特征分组后的逐偶数公式

取 [200](200-the-diagonal-in-complete-sums-at-every-exceptional-shift.md) 的 \(A,L,\ell,R_A\)。仍在 Dirichlet GRH 下，固定 199 的 \(0<\lambda<1/10\)、筛精度和模数权。对每个 \(q\in\mathcal G\)，在单位群 \(U_q\) 任取子群 \(H_q\)，使其元素均满足 \(t^{m_0}=1\)，其中 \(m_0\) 为固定正整数。记 \(\widehat H_q\) 为该群的特征群。对 \(\theta\in\widehat H_q\)，令
\[
 S_{q,\theta}=b_q\!\!\sum_{\substack{(\chi,\eta)\in\mathcal E_q\\
                         (\chi\eta)|_{H_q}=\theta}}
   a_{q,\chi} b'_{q,\eta}\,\mathcal G_q(\chi\eta;-A),\qquad
 \mathcal G_q(\rho;-A)=\sum_{h\in U_q}\rho(h){\rm e}_q(-Ah).
\]
这里沿用 199 式 (2) 的原始归一化和全部大导子条件。定义概率
\[
 \pi_{q,A}(\theta)=\frac{1}{\varphi(q)^2}
       \sum_{\substack{\rho\in\widehat U_q\\\rho|_{H_q}=\theta}}
                |\mathcal G_q(\rho;-A)|^2 .
\]
对每个固定 \(D>0\)，取足整盒精度，有
\[
 \boxed{\displaystyle
 \sum_{q\in\mathcal G}\sum_{\theta\in\widehat H_q}
 \left|S_{q,\theta}-b_q\varphi(q)\pi_{q,A}(\theta)R_A(A)\right|
       \ll_{m_0,D,\lambda,J,K,W} NL^{-D}.}                         \tag{1}
\]
式 (1) 容许同时观察全部模数和全部局部类别，且对每个例外偶数仍成立。因此，只要逐模选择的有界类别权在 \(\pi_{q,A}\) 下均值为零，它在 199 式 (2) 中的带符号总贡献便为 \(O_D(NL^{-D})\)。

## 单位群上的平移与高导子截断

先补回左右主特征和全部其他特征。在特征和中插入 \(\chi(t)\eta(t)\)，两边的加性和便在 \(th/q\) 取值。以 \(h\leftarrow t^{-1}h\) 换元，得到
\[
       b_q\sum_B R_A(B)c_q(B-A t^{-1}).
\]
200 式 (1) 允许对所有 \(t\in H_q\) 取最大值，逐模合计后只有 \(B=A\) 的一项需要保留。其系数为 \(b_q c_q(A(1-t^{-1}))\)。

将同一平移用于高导子截断，删项的界也对 \(t\) 一致。具体地，\(q>X=N\exp(-L^{1/10})=N^{1-o(1)}\)。主特征均值满足 \(|P_F|+|P_G|\ll N^{1+o(1)}/q\)，左右非主系数的 \(\ell^2\) 范数均至多 \(N^{1/2+o(1)}\)。单位群上加性相位矩阵的范数为 \(\varphi(q)\)，故单均值和双均值两类乘回 \(b_q\) 后，逐模绝对合计至多 \(N^{1/2+o(1)}\)。193 式 (4) 的单侧投影再配 Cauchy，实特征及任一单边小导子的费用为 \(N^{1-\lambda/2+o(1)}\)。对两边非主且 \({\rm cond}(\chi\eta)\le qN^{-\lambda}\) 的部分，用 198 式 (4) 的单位类投影及除数反演，费用为 \(N^{1-\lambda+o(1)}\)。平移在两侧系数上只乘单位模复数，亦可将相位中的 \(A\) 换成 \(At^{-1}\)。后一写法的每个 \((At^{-1},q/d)\) 都等于 \((A,q/d)\)。这三个界均在每模先取上界，容许 \(t=t_q\) 逐模选择。[193 的单侧投影](193-large-conductors-and-the-smaller-exceptional-set.md) · [198 的乘积导子投影](198-a-complete-numerator-formula-at-a-free-modulus-scale.md)

由单位群正交，
\[
 \frac{c_q(A(1-t^{-1}))}{\varphi(q)}
  = \sum_{\rho\in\widehat U_q}
        \rho(t)\frac{|\mathcal G_q(\rho;-A)|^2}{\varphi(q)^2}
  = \sum_{\theta\in\widehat H_q}\theta(t)\pi_{q,A}(\theta).        \tag{2}
\]
事实上，展开绝对平方并求 \(\rho\) 强制两个单位变量满足 \(y=tx\)，所得 Ramanujan 和为 \(c_q(A(t-1))\)，与左边的分子相同。在 \(t=1\) 处可见这些非负权之和为 1。对 \(t\) 作有限傅里叶反演，每个类别的误差至多是该模数上最大的平移误差。奇素数幂的单位群循环，二的幂至多多出一个循环因子，故 \(|H_q|\le m_0^{\omega(q)+1}\)。199 保留的 \(\omega(q)<5\ell\) 使反演后对全部类别求和只损失一个固定的 \(L\) 幂。在 200 式 (1) 预留这项精度便得 (1)。

## 在每个素数幂上独立取反射

令 \(\mathcal P(q,A)=\{p:p\mid q,\ p\nmid 2A\}\)。对于每个 \(p^\nu\parallel q,\ p\in\mathcal P(q,A)\)，在这一素数幂上取 \(-1\)，其他素数幂上取 \(1\)，得到单位 \(t_p\)。取这些 \(t_p\) 生成的子群。此时 \(\theta\) 可写成一串符号 \(\epsilon_p=\theta(t_p)=(\chi_p\eta_p)(-1)\)。中国剩余定理和 (2) 给出
\[
 \pi_{q,A}(\boldsymbol\epsilon)=
   \prod_{p\in\mathcal P(q,A)}\frac{1+\epsilon_p\kappa_p}{2},
 \qquad
 \kappa_p=\frac{c_{p^\nu}(2A)}{\varphi(p^\nu)}
       =\begin{cases}-1/(p-1),&\nu=1,\\0,&\nu\ge2.\end{cases}      \tag{3}
\]
各素数的局部均值直接由 \(c_{p^\nu}(x)=p^\nu{\bf1}_{p^\nu\mid x}-p^{\nu-1}{\bf1}_{p^{\nu-1}\mid x}\) 算出。原有算术符号 \(\sigma(e)\) 始终在 \(g_m\) 中，式 (3) 的符号来自乘积特征。

还有一个不依赖模数分解方式的推论。直接在每模取 \(t=-1\)，将 \((\chi\eta)(-1)=+1\) 与 \(-1\) 两组之和分别记为 \(S_q^+,S_q^-\)。对角权为 \(b_q c_q(2A)\)，其绝对总和 \(\ll L\tau(2A)/N\)，按 \(d\mid 2A,\ q=dj\) 即得。故
\[
                \sum_{q\in\mathcal G}|S_q^+-S_q^-|\ll_D NL^{-D}.   \tag{4}
\]
这给出了两组大导子配对在同一 \(A\) 上的带符号差。两组的和保留 \(R_A(A)\)。
