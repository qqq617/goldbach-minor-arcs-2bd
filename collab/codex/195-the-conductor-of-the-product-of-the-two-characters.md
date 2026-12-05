# 两侧特征乘积的小导子在每个偶数上也有抵消

沿用 [192 的四因子变换](192-the-square-root-denominators-in-the-four-factor-integral.md) 和 Dirichlet GRH。\(A\) 为 \([N,2N]\) 中任一偶数，\(Q=N^{1/2-\varepsilon},\ H=\lceil N/Q\rceil,\ 0<\varepsilon<1/10\)。本篇把 \(h/q\) 的弧端点取在 \(H\) 阶 Farey 相邻分数的中介分数处。记 \(\mathcal D\) 为这种划分中 \(Q<q\le H\) 的全部弧。对 193 式 (1) 两边的特征 \(\chi_i\bmod r_i,\ r_i=q/g_i\)，用 \(\chi_i^{[q]}\) 表示它在模 \(q\) 单位群上的提升。

固定 \(0<\lambda,\rho<1/10\)，取 \(D=\sqrt H\,N^{-\rho}\)。在 \(\mathcal D\) 上展开左右四因子和。记 \(U_A(\alpha)\) 为两边特征均非实且符合以下三个导子条件的乘积项之和。
\[
  {\rm cond}(\chi_1)>qN^{-\lambda},\qquad
  {\rm cond}(\chi_2)>qN^{-\lambda},\qquad
  {\rm cond}(\chi_1^{[q]}\chi_2^{[q]})>D.                         \tag{1}
\]
单边系数和共轭方向完全按 193 (1)，此处每个 \(\alpha\) 用它所在的 Farey 弧。则每个原偶数均有
\[
 \boxed{\displaystyle
   \int_{\mathfrak m_N} F_A G_A\,{\rm e}(-A\alpha)\,d\alpha
     =\int_{\mathcal D} U_A(\alpha)\,{\rm e}(-A\alpha)\,d\alpha
          +O_{\varepsilon,\lambda,\rho,J,K}(A\ell^{-J}).}          \tag{2}
\]
第三条可以排除两边各有大导子、乘积却有小导子的配对。更精确地，在该 Farey 划分上，对于任意 \(1\le D_0\le H\)，两边均为非主特征且乘积导子至多 \(D_0\) 的项，其**合计带相位积分**绝对值至多
\[
             N^{1+o(1)}D_0/\sqrt H .                               \tag{3}
\]
式 (3) 适用于 192 的整盒展开，也允许预先按 \(q,g_i,\chi_i\) 限制特征对。特别地，提升后互为逆特征的全部配对只给 \(N^{3/4-\varepsilon/2+o(1)}\)。以下证明包含 \((A,q)>1\) 和非本原特征。

## 换成 Farey 弧的费用

写 \(h/q\) 的相邻分母为 \(q_-,q_+\)。它们是 \((H-q,H]\) 中分别满足 \(h q_-\equiv 1,\ h q_+\equiv-1\bmod q\) 的整数。模 1 周期延拓涵盖端点 \(0/1\)。对应弧的左、右宽恰为 \(1/(q(q+q_-)),1/(q(q+q_+))\)。它们都不超过 \(1/(qH)\)。取半开弧可处理唯一性，有限个端点不影响积分。

小分母 \(q\le Q\) 的 Farey 弧含于 192 的 \(\mathcal A_Q\)。由 \(\mathcal C_Q\) 改到 \(\mathcal D\) 仅多出这些小分母的外圈，对每个 \(q,h\) 均包含于
\[
   \frac1{q(H+q)}\le|\beta|\le\frac{Q}{qN}.
\]
每侧宽 \(O(H^{-2})\)，且 \(N|\beta|\asymp Q/q\)。由 192 (6) 的 \(V_S,W_S,E_S\) 分解，在此范围 \(V_S\ll H N^{o(1)}\)，其余项的分子平方和 \(\ll qN^{1+o(1)}(1+Q/q)\)。应用 Cauchy 并积分，两个整盒和在这些外圈的绝对乘积积分至多
\[
  N^{o(1)}H^{-2}\sum_{q\le Q}\big(qH^2+N(q+Q)\big)
      \ll N^{o(1)}(Q^2+NQ^2/H^2).
\]
所以换弧有固定幂节省。将真和换成整盒和另用 192 (4)。

在 \(Q<q\le H\) 的 Farey 弧上 \(N|\beta|\le1\)。193 对均值乘非主项、实特征以及单边低导子的绝对积分估计仍适用，因为每个分母的弧宽至多 \(2/(qH)\)。两边都是均值时，先将各侧宽度补至 \(1/(qH)\)，每侧最多补 \(H^{-2}\)。由 192 (6)，所补绝对积分合计 \(\ll N^{2+o(1)}H^{-2}\sum_{q\le H}1/q\)。完整等宽邻域的均值乘积可以逐 \(q\) 先合计分子，得到 \(c_q(A)\)，其积分 \(\ll N^{1+o(1)}Q^{-1/2}\)，见 193。由此得到只保留 (1) 前两条和非实条件的 (2)。[193 的逐分母投影](193-large-conductors-and-the-smaller-exceptional-set.md)

## 固定离开弧心的距离，对乘积特征求和

固定 \(Q<q\le H,\ |\beta|\le1/(qH)\)。193 (1) 中的最后一个因子可写成 \(\chi_i(h)\tau(\bar\chi_i)\)。若 \(\chi\bmod r\) 由本原导子 \(f\) 诱导，则 \(|\tau(\chi)|\le\sqrt f\le\sqrt r\)。确实对非本原情形，在单位条件中对额外素数容斥，按模 \(f\) 分组得到 \(\tau_r(\chi)=\mu(r/f)\chi^*(r/f)\tau_f(\chi^*)\)，约定非单位处取零。结合 192 (7) 和 \(\varphi(r)\ge rN^{-o(1)}\)，每个单边特征在提出 \(\chi_i(h)\) 后的系数至多
\[
 N^{o(1)}\,\frac{\sqrt{N/g_i}}{\sqrt{r_i}}=N^{o(1)}\sqrt{N/q}.
\]
对固定 \(g_1,g_2\) 及乘积特征 \(\psi\bmod q\)，至多有 \(\varphi(q)\) 对特征诱导出这个乘积。因为指定左特征后，右特征在模 \(q\) 单位群上的值全部确定，提升是单射。合计 \(g_1,g_2\mid q\) 后，乘 \(\psi(h)\) 的系数绝对值 \(\ll N^{1+o(1)}\)，依赖于 \(q,\beta,\psi\) 而与 \(h\) 无关。

对给定的 \(\beta\) 符号，分子 \(h\) 入弧当且仅当 \(q_\pm\) 落在 \((H-q,H]\) 的一个子区间 \(I\) 中，因为端点条件为 \(|\beta|q(q+q_\pm)\le1\)。于是 \(h\equiv\pm\bar x\bmod q,\ x\in I,\ (x,q)=1\)。记
\[
 B_\psi=\sum_{\substack{h\bmod q\ {\rm reduced}\\
                 h/q+\beta\ {\rm in\ its\ Farey\ arc}}}
                 \psi(h){\rm e}(-Ah/q).
\]
对每个 \(f\mid q\)，有
\[
 \sum_{\substack{\psi\bmod q\\{\rm cond}(\psi)=f}} |B_\psi|
       \ll N^{o(1)} f\sqrt{q(A,q)}.                                \tag{4}
\]
为验证 (4)，令 \(c=q/f\)，将本原 \(\psi^*\bmod f\) 在 \(h\) 处用加性 Gauss 和展开。其系数为 \(\bar\psi^*(a)/\tau_f(\bar\psi^*)\)，\(a\) 取模 \(f\) 单位类。每个 \(a\) 的剩余和为
\[
 K_a=\sum_{x\in I,\ (x,q)=1}{\rm e}_q\big(\pm(ac-A)\bar x\big),
 \qquad |K_a|\ll N^{o(1)}\sqrt{q(ac-A,q)} .
\]
后式把长度至多 \(q\) 的区间作有限傅里叶展开，归一化系数绝对和 \(O(\log(2q))\)，再对每个完整 Kloosterman 和用 Weil 界。零频和 \(ac=A\) 也在该界内。[Fouvry，引理 3 的复合模数界，第 623 页](https://numdam.org/item/10.24033/asens.1547.pdf#page=8)

设 \(d=(c,A)\)，写 \(c=dc',\ A=dA'\)。由于 \((c',A')=1\)，
\[
 (ac-A,q)=d(ac'-A',f),\qquad
 \sum_{a\bmod f}(ac-A,q)\le d f\tau(f).
\]
对每个 \(j\mid f\)，同余 \(ac'\equiv A'\bmod j\) 要么无解，要么正好给 \(f/j\) 个 \(a\)，即得后一式。利用本原 Gauss 和模长为 \(\sqrt f\)，对模 \(f\) 的全部特征作正交上界，得到
\[
 \sum_{{\rm cond}(\psi)=f}|B_\psi|^2
     \le \frac{\varphi(f)}f\sum_{a\bmod f}^*|K_a|^2
     \ll N^{o(1)}q f(c,A).
\]
再用 Cauchy 即得 (4)。\(f=1\) 时同一公式按平凡特征和 \(\tau_1=1\) 解释。

现在合计 \(f\mid q,\ f\le D_0\)，有 \(\sum f\le D_0\tau(q)\)。乘回每个 \(\psi\) 的系数界及积分宽度 \(2/(qH)\)，总贡献至多
\[
 \frac{N^{1+o(1)}D_0}{H}\sum_{q\le H}\sqrt{(q,A)/q}
   \ll \frac{N^{1+o(1)}D_0}{\sqrt H}.
\]
末步按 \(d\mid(q,A)\) 放宽求和，所用的除数和只有 \(\sum_{d\mid A}d^{-1/2}\)。这证明 (3)。取 \(D_0=D\) 得 \(N^{1-\rho+o(1)}\)，从而证得 (2)。[194 的右侧短素因子分解](194-pairing-complementary-divisors-in-the-four-factor-sum.md) 也可先在整数端施行，再对两份分别用本篇。

对两侧大导子的完整乘积用单边平方和，再扣除 (3) 已估出的带相位积分，对 (1) 留下的带符号积分只得到 \(N^{1+o(1)}\) 的上界。把 \(D_0\) 放至全部导子会使 (3) 中的 \(D_0/\sqrt H\) 超出可节省的范围。对每个指定的例外偶数，尚缺的是 (2) 右侧这批乘积特征的带符号积分为 \(o(A)\)。

有限复算覆盖了 1,366 个 Farey 弧、15 个模数上的 Parseval 恒等式（包括非循环单位群和模 1）、660 次诱导特征的 Gauss 展开，以及 4,490 对提升后的特征乘积。除数配对另核对了 1,705 个中点权消失的合数和 3,388 个严格互补端点。[192–195 的复算](check_192_195.py)
