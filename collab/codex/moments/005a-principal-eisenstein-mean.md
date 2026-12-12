# 平凡来源 Eisenstein 项的层平均

[005](005-level-average-of-a-smooth-hecke-polynomial.md) 交换 \(c=q l\) 的两个因子时，低频的平凡来源连续谱在两次求和中都要保留。本篇证明其平均值与尺度无关，并给出误差。允许 \(m,n\) 含层内素因子。

## 1. 陈述

取层 \(q\) 平凡特征、尖点 \(\infty\)，在 [001](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的归一化下记
\[
 \mathcal E_q(m,n;t)=\sum_{f\in{\rm old}(1,1;t)}
                  \overline{R_f(m)}R_f(n)
\]
为连续谱中平凡特征对产生的总系数。与 \(q\) 无关的谱测度常数可同时并入所有层。求和取该空间的任意正交归一基。设 \(m,n,Q\) 在 \(A\) 的固定幂以内，\(m,n\ge1,\ Q>0\)，\(|t|\) 也在固定幂以内。取光滑函数 \(W\) 支于固定正紧区间，以 \(\|W\|_{1,\infty}=\sup|W|+\sup|W'|\) 计。则存在与 \(Q,W\) 无关的 \(P(m,n;t)\)，使
\[
 \boxed{\displaystyle
 \sum_{q\ge1}W(q/Q)\mathcal E_q(m,n;t)=
 P(m,n;t)\int_0^\infty W(x)\frac{dx}{x}
 +O_\epsilon\left(A^\epsilon\|W\|_{1,\infty}\frac{(m,n)}{Q}\right).} \tag{1}
\]
此结论也用于 \(Q<1\)。以下证明在个别退化谱参量处可按连续延拓理解，积分不受影响。

## 2. 为什么首项相同

取 \(s=1/2+it\)，\(\tau_t(n)=\sum_{ab=n}(a/b)^{it}\)。平凡来源由层一 Eisenstein 级数 \(E(dz,s),\,d\mid q\) 张成。若层一单位系数为 \(C(t)\)，则这组向量的正指标 Fourier 系数为
\[
         C(t)\sqrt d\,\mathbf1_{d\mid n}\tau_t(n/d).
\]
由层一展开，\(|C(t)|\ll_\epsilon(1+|t|)^\epsilon\)，只需经典的 \(1/\zeta(1+2it)\) 对数界。形式内积按 [Young 第 8 节和第 10 节](https://arxiv.org/pdf/1710.03624#page=19)，去掉对所有层共同的归一化常数。向量的共同范数平方为
\(\nu(q)=q\prod_{p\mid q}(1+1/p)\)。对 \(E(z,s)\) 直接计尖点的 \(y^s\) 系数，其模方就是各尖点宽度，宽度和为指数 \(\nu(q)\)。其余向量的相同范数及归一化 Gram 矩阵均见 [Young 引理 8.3，式 (8.11)–(8.12)](https://arxiv.org/pdf/1710.03624#page=22)。

具体地，去掉 \(\nu(q)\) 后的矩阵是对 \(p^a\Vert q\) 的张量积。局部行列指标 \(0\le i,j\le a\)，元为 \(\rho_{|i-j|}\)，其中
\[
 \rho_0=1,\qquad
 \rho_d=\frac{\tau_t(p^d)-p^{-1}\tau_t(p^{d-2})}
                    {p^{d/2}(1+p^{-1})}\quad(d\ge1),\qquad
 \tau_t(p^{-1})=0 .
\]
令 \(b=1/p,\ c=\tau_t(p)/\sqrt p,\ g=c/(1+b)\)。则 \(\rho_1=g,\ \rho_d=c\rho_{d-1}-b\rho_{d-2}\) 对 \(d\ge2\) 成立。对 \(v=v_p(n)\)，取
\[
 z_i(v)=p^{i/2}\mathbf1_{i\le v}\tau_t(p^{v-i}),\quad
 y_0=z_0,\quad y_1=\frac{z_1-g z_0}{\sqrt{1-g^2}},\quad
 y_j=\frac{z_j-c z_{j-1}+b z_{j-2}}{\sqrt{(1-b^2)(1-g^2)}}\ (j\ge2).
\]
局部向量按此三角变换正交归一。确实，递推式给出与旧行的正交性，最近一行用 \(g(1+b)=c\)。新行的范数平方为 \(1-cg+b\rho_2=(1-b^2)(1-g^2)\)。分母一致远离零，因为 \(|g|\le 2\sqrt p/(p+1)\le 2\sqrt 2/3\)。

写 \(u=v_p(m)\)。令
\[
 K_{p^a}=
 \begin{cases}
       y_0(u)y_0(v),&a=0,\\
       (1+b)^{-1}\displaystyle\sum_{i=0}^a y_i(u)y_i(v),&a\ge1.
 \end{cases}
\]
由张量积及 Fourier 系数的乘法性（\(\tau_t\) 为实数），
\[
          q\,\mathcal E_q(m,n;t)= |C(t)|^2 \prod_p K_{p^{v_p(q)}}.   \tag{2}
\]
特别要保留 \(a=0\) 项；它可能为零，不能用它作分母。

## 3. 局部一阶差分

令 \(\Delta_{p,0}=K_{p^0}\)，\(\Delta_{p,a}=K_{p^a}-K_{p^{a-1}}\) 对 \(a\ge1\) 成立，\(B_d=\prod_p\Delta_{p,v_p(d)}\)。对每个固定 \(\sigma>0\)，有
\[
      \sum_{d\ge1}|B_d|d^{-\sigma}
                    \ll_{\sigma,\epsilon} (mn)^\epsilon (m,n).        \tag{3}
\]
当 \(p\nmid mn\)，有 \(y_0=1,\ y_1=O(p^{-1/2}),\ y_2=O(p^{-1})\)，以后均为零。因此局部和是 \(1+O(p^{-1-\sigma})\)。当 \(p\mid mn\)，对所有 \(i\)
\[
 |y_i(v)|\ll(v+1)p^{i/2-\max(0,i-v)}\mathbf1_{i\le v+2}.
\]
乘积 \(y_i(u)y_i(v)\) 的 \(p\) 指数至多为 \(\min(u,v)\)。由局部有限和，(3) 只多出 \(\tau(mn)^{O(1)}\)。特别地未要求 \((mn,q)=1\)。

在 (2) 代入 \(\prod K=\sum_{d\mid q}B_d\)。若 \(Q\ge1\)，对 \(d\le Q\) 用一次离散积分比较
\[
 \sum_{j\ge1}\frac{W(dj/Q)}j
      =\int_0^\infty W(x)\frac{dx}x+O(\|W\|_{1,\infty}d/Q).
\]
当 \(d>Q\) 用误差 \(O(\|W\|_{1,\infty})\)。乘回 \(B_d/d\)，再用 (3) 中任意小的 \(\sigma\)，得 (1)，其中
\[
                  P(m,n;t)=|C(t)|^2\sum_{d\ge1}B_d/d .
\]
若 \(Q<1\)，同样的第二段估计已足够。最后，若 \(|a_n|\le A^{o(1)}/\sqrt N\) 且 \(n\asymp N\)，则
\[
 \sum_{m,n}|a_m a_n|(m,n)\ll A^{o(1)}N.                              \tag{4}
\]
这是因为 \(\sum_{m,n\ll N}(m,n)\le\sum_{d\ll N}d\,O((N/d)^2)\)。因此 (1) 的误差在乘回短和系数后仍保留了 \(1/Q\) 的因子。
