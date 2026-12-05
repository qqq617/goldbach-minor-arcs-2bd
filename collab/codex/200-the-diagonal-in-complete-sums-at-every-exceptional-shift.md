# 固定原偶数后，完整分子和的非零移位可以绝对合计

从 [199 式 (2)](199-removing-all-character-pairs-on-moduli-with-few-prime-factors.md) 出发，沿用 Dirichlet GRH 和 186 的配对子族。固定任一充分大的偶数 \(N\le A\le2N\)，记 \(L=\log(2A),\ \ell=\log L\)。令 \(f_n,g_m\) 为 192 中四因子和的整盒系数，记
\[
 R_A(B)=\sum_{n+m=B} f_n g_m,\qquad
 I(A)=\int_{\mathfrak m_N}F_A(\alpha)G_A(\alpha){\rm e}(-A\alpha)\,d\alpha .
\]
变动 \(B\) 时，所有素数窗口、互素条件和权始终取自这个 \(A\)。支撑在 \([2N/3,8N/3]\)。由 187、190–192，在筛精度 \(J,K\) 固定时，\(I(A)=R_A(A)+O_{J,K}(A\ell^{-J})\)。以下整盒的对数精度可按结论预留。

令 \(b_q\) 为 199 在 \(T=N\) 的非负权，\(c_q(x)=\sum_{h\bmod q}^{*}{\rm e}_q(hx)\)。给定固定整数 \(m_0\ge1\) 及 \(D>0\)，有
\[
 \boxed{\displaystyle
 \sum_{q<2N} b_q
 \max_{\substack{t\in(\mathbb Z/q)^*\\t^{m_0}=1}}
 \ \sum_{B\ne A}|R_A(B)|\sum_{d\mid(q,B-At)}d
 \ \ll_{m_0,D,J,K,W} NL^{-D}.}                                    \tag{1}
\]
因而即使在每个复合模数上分别选一个这样的 \(t\)，把完整分子和改成只取 \(n+m=A\)，全部误差在逐模取绝对值后仍满足 (1)。例如取 \(t=1\)，各模数的带符号贡献 \(C_q\) 满足
\[
        \sum_{q<2N}|C_q-b_q\varphi(q)R_A(A)|\ll_D NL^{-D}.         \tag{2}
\]
可任意限制模数，或在 Ramanujan 除数展开中再限制 \(d\)。后一种限制须同时用于相应的对角系数。

## 固定一对算术权后再改变频率

对每个固定 \(D_0,\eta>0\)，有
\[
 \#\{B\in[2N/3,8N/3]\cap\mathbb Z:\ |R_A(B)|>NL^{-D_0}\}
        \ll_{\eta,D_0,J,K} N^{1/2+\eta}.                           \tag{3}
\]
这里需要针对四因子权重新应用 Bessel。193 的例外数是原窗口和频率一起移动的结论，不能直接代入。取 \(0<\varepsilon<\min(1/10,\eta/2)\)，用 192 的 \(Q=N^{1/2-\varepsilon},\ H=\lceil N/Q\rceil,\ \mathcal C_Q\)。在 \(\mathcal C_Q\) 上取该篇的逼近，\(Q<q\le H,\ N|\beta|\le1\)。由其式 (5)–(6)，左整盒和满足
\[
 \sup_{\mathcal C_Q}|F^\square|\ll N^{o(1)}
               \max_{Q<q\le H}(N/q+\sqrt{qN})
            \ll N^{3/4+\varepsilon/2+o(1)} .
\]
由其式 (4)，\(\int|G^\square|^2\ll NL^{O(1)}\)。故 \({\bf1}_{\mathcal C_Q}F^\square G^\square\) 的**全部**整数傅里叶系数的平方和至多 \(N^{5/2+\varepsilon+o(1)}\)。

其余弧对每个支撑内的 \(B\) 贡献 \(O(NL^{-D_0-2})\)。小主弧对原四因子和由 192 式 (3) 绝对积分，再由式 (4) 和 Cauchy 换回整盒。中间弧用该篇最后一节的证明。至少一边取 \(W_S+E_S\) 的两类估计已取绝对值，因而对频率一致。两个平滑均值相乘时先求分子，得到 \(c_q(B)\)。对任意 \(0<B\le3N\) 一致有
\[
 \sum_q\frac{|c_q(B)|}{q^{3/2}}
 \le \sum_{d\mid B}\sum_{d\mid q}\frac{d}{q^{3/2}}
 \ll \tau(B)=N^{o(1)}.
\]
所以中间弧的固定幂节省也适用。取足整盒精度，平方切比雪夫给出 (3)。[192 的整盒估计与中间弧](192-the-square-root-denominators-in-the-four-factor-integral.md) · [193 的平方根分母与二阶矩](193-large-conductors-and-the-smaller-exceptional-set.md)

## 逐模任取局部单位根

对每个 \(q\) 固定取得 (1) 最大值的 \(t_q\)。先看 (3) 集合以外的移位。对给定 \(d\mid q\)，区间内有 \(O(1+N/d)\) 个 \(B\equiv At_q\bmod d\)。由 \(b_q\ll1/(qN)\)、\(d\le 2N\) 及 \(\sum_{q<2N}\tau(q)/q\ll L^2\)，这部分合计为 \(O(NL^{2-D_0})\)。

再固定 (3) 集合内的 \(B\ne A\)。若 \(d\mid(q,B-At_q)\)，则
\[
                   d\mid B^{m_0}-A^{m_0}\ne0.                      \tag{4}
\]
最后的不等式用到 \(A,B\) 都是正整数。于是同一 \(B\) 在所有分母上的绝对核权至多
\[
 \sum_{d\mid |B^{m_0}-A^{m_0}|}
        \sum_{j<2N/d} b_{dj}d
 \ll \frac{L}{N}\tau(|B^{m_0}-A^{m_0}|)=N^{-1+o(1)}.
\]
这里 \(m_0\) 固定，整数大小为 \(O_{m_0}(N^{m_0})\)。199 式 (4) 给 \(|R_A(B)|\ll N\ell^{C}\)。以 (3) 合计，费用为 \(N^{1/2+\eta+o(1)}\)。取例如 \(\eta=1/16,\ D_0>D+3\) 即证 (1)。最后将 \(c_q(x)=\sum_{d\mid(q,x)}d\mu(q/d)\) 代回得 (2)。这一估计保留了每个 \(R_A(B)\) 内部的算术符号。

在 \(B=A,t=1\) 处，每个 \(d\mid q\) 都通过整除检验，且 \(c_q(0)=\varphi(q)\)。199 已证 \(\sum_{q\in\mathcal G} b_q\varphi(q)=1-o(1)\)。因而 (2) 同时给出了逐模误差的上界和原频率保留的确切系数。下一篇使用 \(t\ne1\) 的式 (1) 分辨大导子配对。
