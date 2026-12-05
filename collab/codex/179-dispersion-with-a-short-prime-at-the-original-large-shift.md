# 短素因子与平方自由模数的大平移色散估计

本引理用于 [178 式 (1)](178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md) 中真实的指定剩余类。允许平移与乘积尺度相当，也允许短素因子从对数幂起步。以下使用 Dirichlet GRH。

**引理（带大平移的短素数卷积）。** 写 \(Z=MN,\ L=\log(2Z)\)。固定 \(\lambda>0,\ \vartheta>1/2\)，满足
\[
 33\vartheta+36\lambda<17,\qquad 15\vartheta+15\lambda<8.       \tag{1}
\]
给定 \(J,C,t>0\)，存在 \(H=H(J,C,t,\lambda,\vartheta)\)。设 \(a,v\) 为整数，\(Q>0\)，并且
\[
 L^H\le N\le Z^\lambda,\quad Q\le Z^\vartheta,\quad
 0<|a|\le ZL^C,\quad 1\le v\le Z^C .
\]
长系数 \(\alpha_m\) 支撑在 \(M<m\le2M\)，\(|\alpha_m|\le\tau(m)^t\)。短系数 \(\beta_u\) 是任意一个子区间 \(I\subset(N,2N]\) 中满足 \(u\nmid av\) 的素数指标。记
\[
 E(q)=\sum_{m,u}\alpha_m\beta_u
 \left(\mathbf1_{mu\equiv a\bmod q}
       -\mathbf1_{(mu,q)=1}/\varphi(q)\right).
\]
则
\[
 \boxed{\displaystyle
 \sum_{\substack{Q<q\le2Q\\q\ {\rm squarefree}\\(q,a)=1}}
                       |E(q)|\ll_{J,C,t,\lambda,\vartheta} Z L^{-J}.} \tag{2}
\]
可在模数上任意筛选。对数幂下端依所需精度选择，短区间无需长度下界。下证采用 Fouvry–Radziwiłł 的色散分解，在本题的平方自由模数与素数短变量上重新估计对角、公因子和大平移。其原定理 1.1 的平移范围是 \(|a|\le MN/3\)。[Fouvry–Radziwiłł，定理 1.1 及第 6 节](https://arxiv.org/pdf/1811.08672#page=7)

## 方差与完整周期平均

任取 \(|c_q|\le1\)，支撑在上述模数上。选固定非负 \(\psi\in C_c^\infty((1/2,3))\)，在 \([1,2]\) 上大于等于 1。Cauchy 给
\[
 |\sum_q c_q E(q)|^2\le \|\alpha\|_2^2\,{\cal V},\qquad
 {\cal V}=\sum_m\psi(m/M)
  \left|\sum_{q,u}c_q\beta_u
   \left(\mathbf1_{mu\equiv a\bmod q}
          -\mathbf1_{(mu,q)=1}/\varphi(q)\right)\right|^2 .
\]
有 \(\|\alpha\|_2^2\ll_t M L^{O_t(1)}\)，故只需证 \({\cal V}\ll MN^2L^{-J_1}\)，其中 \(J_1\) 可预先取得任意大。

展开平方。每对标签均可要求 \((u_i,q_i)=1\)，否则该标签恒为零。记 \(\delta=(q_1,q_2), k_i=q_i/\delta,\ l=[q_1,q_2]=\delta k_1k_2\)。\(\delta,k_1,k_2\) 两两互素。若以模 \(l\) 的均匀分布平均 \(m\)，两份中心化指标的乘积均值是
\[
 \frac1l\left(\mathbf1_{u_1\equiv u_2\bmod\delta}
                         -\frac1{\varphi(\delta)}\right).             \tag{3}
\]
真指标的乘积由 CRT 给出，两个混合项和两个单位指标的乘积各自的平均均为 \(1/(l\varphi(\delta))\)。含至少一个单位指标的三项，实际光滑和相对 \(M\widehat\psi(0)\) 乘周期平均的总误差为 \(O(N^2 Q L^{O(1)})\)。例如展开第二个单位指标后，单个混合项的误差为 \(O(\tau(q_2)/\varphi(q_2))\)，因为任一进程的光滑格点和与其积分相差 \(O_\psi(1)\)。双单位项同理由 \(\tau(l)/(\varphi(q_1)\varphi(q_2))\) 控制。这里 \(Q/M\) 有固定幂节省。

取 \(D=L^{D_0}\)。对 \(\delta\le D\)，令 \(B_i(t)\) 为满足 \(\beta_u=1,(u,q_i)=1,\ u\equiv t\bmod\delta\) 的素数个数。对单位类 \(t\)，其与全部单位类的均值之差为 \(O(\sqrt N L^{O(1)})\)，由 Dirichlet GRH 下的素数进程公式在 \(I\) 的两个端点相减得到。删去整除 \(avq_i\) 的素数只改动 \(O_C(L)\) 个。把 (3) 先对 \(u_1,u_2\) 求和得到两组居中计数的内积，故其绝对值在乘 \(1/l\) 前至多 \(\varphi(\delta)N L^{O(1)}\)。固定 \(\delta\)，有 \(\sum_{q_1,q_2:(q_1,q_2)=\delta}1/l\ll1/\delta\)，因为各个 \(k_i\) 的二进调和和有界。于是小 \(\delta\) 的全部周期项为 \(O(MND L^{O(1)})\)。[GRH 素数和的输入，127 式 (3) 及其证明](127-square-root-bounds-for-every-multiplicative-character.md)

对 \(\delta>D\)，两个不同的 \(u_i\) 若同余，则 \(\delta<N\)，计数至多 \(O(N^2/\delta)\)。相同 \(u_i\) 至多 \(O(N)\) 个。因 \(\sum_{\delta>D}1/(\delta\varphi(\delta))\ll L^{O(1)}/D\)，这一段 (3) 的总绝对成本为
\(O(MN^2L^{O(1)}/D+MN L)\)。全部 \(\delta\) 的真指标周期主项中，仅 \(u_1=u_2\) 的成本也至多 \(O(MNL)\)。

## 真指标的对角及大公因子

在 \(\psi\) 的支撑上 \(y=mu\ll Z\)。每个 \(u\) 为素数且不整除 \(a\)，故 \(y\ne a\)，包括在扩大的 \(m\) 区间上。任一固定 \(s\ge1\) 都有
\[
 \sum_{m,u:\,\beta_u=1}\mathbf1_{\mathrm{supp}(\psi)}(m/M)
     \tau(|mu-a|)^s\ll_{s,C} Z L^{O_{s,C}(1)} .                     \tag{4}
\]
每个 \(y\) 至多有 \(\tau(y)\) 个分解。对 \(\tau(y)\tau(|y-a|)^s\) 用 Cauchy 和通常除数矩，且 \(|y-a|\ll ZL^C\)，即得 (4)。因此实际真指标的 \(u_1=u_2\) 部分至多 \(MN L^{O(1)}\)。

对剩余的不同素数，若真条件成立且 \(\delta>D\)，则 \(\delta\mid u_1-u_2,\ \delta\mid mu_1-a,\ (u_1,\delta)=1\)。存在此种 \(\delta\) 的三元组 \((m,u_1,u_2)\) 至多 \(O(MN^2/D)\)。事实上 \(D<\delta<N\)，固定 \(\delta,u_1\) 后分别有 \(O(N/\delta)\) 与 \(O(M/\delta)\) 个 \(u_2,m\)。每组三元组至多贡献 \(\tau(|mu_1-a|)\tau(|mu_2-a|)\) 对模数。这个乘积在所有三元组上的平方和由 (4) 和 \(2xy\le x^2+y^2\) 控制为 \(MN^2 L^{O(1)}\)。所以实际真指标的大公因子部分为 \(O(MN^2D^{-1/2}L^{O(1)})\)。

## 非零 Poisson 频率

只余不同素数 \(u_1,u_2\) 与 \(\delta\le D,\ u_1\equiv u_2\bmod\delta\)。记 \(m_0\) 为真条件指定的模 \(l\) 剩余类。对 \(m\) 作 Poisson，非零项为
\[
 \frac M l\sum_{h\ne0}\widehat\psi(hM/l)e(hm_0/l),\qquad
 e(x)=\exp(2\pi i x).
\]
取足够小的固定 \(\xi>0\)。若 \(Q^2/M<Z^{-\xi}\)，快速衰减使全部非零项为任意负幂小。否则可截到 \(0<|h|\le H_1=Z^{2\xi}Q^2/M\)，其余项同样可忽略。以下的 \(Z^{O(\xi)}\) 指绝对固定倍数的指数，另有 Bettin–Chandee 定理中可任取的小损失。

由 \(m_0u_1=a+\delta k_1t\) 定义整数 \(t\)。因 \(m_0u_2\equiv a\bmod\delta k_2\)，相乘并消去 \(\delta\) 给
\[
 u_2k_1t\equiv a(u_1-u_2)/\delta\pmod{u_1k_2}.
\]
这里 \((\delta u_2 k_1,u_1k_2)=1\)，且 \(m_0/l=a/(\delta u_1k_1k_2)+t/(u_1k_2)\)。因此
\[
 e(hm_0/l)
  = e\!\left(\frac{ah}{\delta u_1 k_1k_2}\right)
    e\!\left(\frac{a(u_1-u_2)h\,\overline{\delta u_2 k_1}}{u_1 k_2}\right). \tag{5}
\]
逆元在模 \(u_1k_2\) 中计算。这一推导也覆盖 \(u_1\mid k_2\) 或 \(u_2\mid k_1\)。

固定 \(u_1,u_2,\delta\)，将正、负 \(h\) 分开并作二进分段。第一指数的大小由
\(|a|H_1/(\delta N (Q/\delta)^2)\ll D Z^{2\xi}L^C\) 控制。因而前置实相位、\(M/l\) 和 \(\widehat\psi(hM/l)\) 经三变量部分求和后，除 \(M/Q^2\) 外只损 \(D^{O(1)}Z^{O(\xi)}L^{O_C(1)}\)。具体可取每变量至多一阶的混合导数，以所在盒的边长尺度化，每一阶只增加上述相位大小或 \(O(DZ^{2\xi})\)。剩下的 \(c_{\delta k_i}\)、单变量范围和各自的互素条件均可放入对应系数。

对 (5) 的末项用 Bettin–Chandee 三线性界。其整数参数是非零的 \(a(u_1-u_2)\)，两列整数是 \(m'=\delta u_2 k_1,\ n'=u_1 k_2\)，互素条件正由该定理保留。两列的二范数各为 \(O(\sqrt Q)\)，频率列为 \(O(\sqrt {H_1})\)。尺度满足 \(m'\asymp NQ,\ n'\asymp NQ/\delta\)。定理中的因子 \((1+|a(u_1-u_2)|H_1/(M'N'))^{1/2}\ll D^{1/2} Z^{O(\xi)}L^{O_C(1)}\)，其中 \(M',N'\) 是两列尺度。将 \(\delta\le D\) 及至多 \(O(N^2)\) 个 \(u_1,u_2\) 合计，得到非零部分的上界
\[
 \ll D^{O(1)}Z^{O(\xi)+\varepsilon}L^{O_C(1)}
 \frac{MN^2}{Q}\sqrt {H_1}
 \left[(H_1N^2Q^2)^{7/20}(NQ)^{1/4}
       +(H_1N^2Q^2)^{3/8}(H_1NQ)^{1/8}\right].
\]
[原三线性定理，Bettin–Chandee 定理 1](https://arxiv.org/pdf/1502.00769#page=2) · [Fouvry–Radziwiłł 对相同两项的核算，第 6.5 节](https://arxiv.org/pdf/1811.08672#page=20)

代 \(H_1=Z^{2\xi}Q^2/M\)，除上述小损失外，两项分别是
\[
 M^{3/20}N^{59/20}Q^{33/20},\qquad N^{23/8}Q^{15/8}.              \tag{6}
\]
相对 \(MN^2\)，其 20 次方与 8 次方的比值分别为 \(Q^{33}N^{36}/Z^{17}\)、\(Q^{15}N^{15}/Z^8\)。按 (1) 的固定严格余量选 \(\xi,\varepsilon\)，(6) 有固定幂节省。最后先取 \(D_0\) 使 \(D^{-1/2}\) 支付所需精度，再选 \(H\) 使 \(D/N\) 与对角项有足够对数节省。这证明 (2)，包括任意选择的模数相位与原尺度的指定平移。

同样可将 (2) 的括号换为平方自由模 \(q>1\) 的归一化本原特征核。写 \(q=kr\)，展开每个素因子的本原核后，得到
\[
 {\cal K}^{a}_q(z)=\sum_{kr=q}\frac{\mu(k)}{\varphi(k)}
 \mathbf1_{(z,k)=1}
 \left(\mathbf1_{z\equiv a\bmod r}
                    -\frac{\mathbf1_{(z,r)=1}}{\varphi(r)}\right).  \tag{7}
\]
加上的单位中心之和等于 \(\mathbf1_{(z,q)=1}\sum_{k\mid q}\mu(k)/\varphi(q)=0\)。对每个 \(k\) 将 \((u,k)=1\) 与 \((m,k)=1\) 分入两列，应用 (2) 并以 \(\sum_{k\le 2Q}1/\varphi(k)\ll L\) 收尾。这个证明还允许在更大的 \(q\) 上，只估计 (7) 中 \(r\) 处于 (2) 范围的部分。
