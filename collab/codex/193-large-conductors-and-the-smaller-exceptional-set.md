# 平方根分母上剩下的大导子，以及例外偶数的个数

沿用 [192 式 (2)、(5)–(7)](192-the-square-root-denominators-in-the-four-factor-integral.md) 的假设和记号，特别是 Dirichlet GRH。\(Q=N^{1/2-\varepsilon}\)，\(H=\lceil N/Q\rceil\)，\(0<\varepsilon<1/10\)。对 \(\alpha\in\mathcal C_Q\)，在满足
\[
  (h,q)=1,\quad q\le H,\quad |\beta|=|\alpha-h/q|\le Q/(qN)
\]
的既约分数中选分母最小者，用模 1 的有符号差作 \(\beta\)。这给可测的分割，且总有 \(q>Q\)。此处的 \(s=N|\beta|\) 至多为 1。

固定 \(0<\lambda<1/10\)。对 192 中四因子变换的整盒近似 \(S^\square\)，将各 \(g=(n,q)\) 的单位群函数展开为模 \(r=q/g\) 的特征。只保留**非实且本原诱导特征的导子 \(f>qN^{-\lambda}\)** 的分量，再在原来的 \(h/q+\beta\) 处合成加性和，记为 \(E_S^*(\alpha)\)。具体地，若 \(u_n\) 为该近似的系数，则
\[
 E_S^*(\alpha)=\sum_{g\mid q}\frac1{\varphi(r)}
   \sum_{\substack{\chi\bmod r,\ \chi\ne\bar\chi\\
                    {\rm cond}(\chi)>qN^{-\lambda}}}
     \left(\sum_{(n,q)=g}u_n\chi(n/g){\rm e}(\beta n)\right)
     \left(\sum_{j\bmod r}^{*}\bar\chi(j){\rm e}(hj/r)\right).
                                                                    \tag{1}
\]
对每个充分大的原偶数及每个固定 \(J,K\)，有
\[
 \int_{\mathfrak m_N}F_A G_A\,{\rm e}(-A\alpha)\,d\alpha
   =\int_{\mathcal C_Q} E_{F^{(4)}_A}^*(\alpha)
            E_{G^{(4)}_A}^*(\alpha){\rm e}(-A\alpha)\,d\alpha
       +O_{\varepsilon,\lambda,J,K}(A\ell^{-J}),\qquad
 \ell=\log\log(2A).                                                \tag{2}
\]
且 (1) 中自动有 \(g<N^\lambda\)。另有例外数的改进。对每个固定 \(\eta,K>0\)，
\[
 \#\left\{N\le A\le2N:\ A\ {\rm even},\
  \left|\int_{\mathfrak m_N}F_A G_A{\rm e}(-A\alpha)\,d\alpha\right|
                  > A/\log^K(2A)\right\}
        \ll_{\eta,K} N^{1/2+\eta}.                                 \tag{3}
\]
两个结论的量词不同。式 (2) 给指定频率的余项，即使该频率属于 (3) 左边的集合也成立。

## 逐点去掉单位群均值与低导子

先以 192 (4) 将右边的四因子和换为整盒近似，所需的固定对数精度可任取。在选定弧写 \(S^\square=P_S+E_S\) 如 192 (5)。因 \(s\le1\)，有 \(|P_S|\le N^{1+o(1)}/q\)。由 192 (6)，任一混合项对整个分割的绝对积分至多
\[
  N^{1/2+o(1)}Q\sum_{Q<q\le H}\frac1q
       \ll N^{1-\varepsilon+o(1)}.
\]
这里把每个选定弧放宽为该分数的整个邻域，再对 \(h\) 用 Cauchy。

两个均值相乘要保留 \(h\) 的相位。\(q\le H/3\) 的完整邻域两两不交，因为 \(Q(q+q')<N\)。因此 \(Q<q\le H/3\) 的完整邻域全部属于这个最小分母分割。可直接合计 \(h\) 得 \(c_q(A)\)，对该段积分至多
\[
  N^{1+o(1)}\sum_{q>Q}|c_q(A)|/q^2
      \ll N^{1+o(1)}Q^{-1/2}.
\]
当 \(q>H/3\) 时，改对 \(h\) 和 \(\beta\) 取绝对值，所费至多
\(N^{1+o(1)}Q\sum_{H/3<q\le H}q^{-2}\ll N^{o(1)}Q^2\)。
这就处理了分割边界随分子变动的情形。

令 \(D_S\) 为 \(E_S\) 中需要删除的特征分量。导子整除 \(r\)，每个 \(f\mid r\) 至多诱导 \(\varphi(f)\) 个模 \(r\) 的特征。因此导子 \(\le qN^{-\lambda}\) 的特征至多 \(qN^{-\lambda}\tau(r)\) 个。另外实特征数至多 \(2^{1+\omega(r)}\)，由素数幂单位群分解得出。在 192 的加性 Parseval 证明中只对这批非主特征投影，使用 192 (7)，可得
\[
 \sum_{h\bmod q}^*|D_S(h,q,\beta)|^2
 \ll qN^{1+o(1)}\sum_{g\mid q}\frac1g
       \min\!\left(1,\frac{qN^{-\lambda}\tau(r)+2^{1+\omega(r)}}
                              {\varphi(r)}\right)
 \ll qN^{1-\lambda+o(1)}.                                         \tag{4}
\]
末步用 \(r=q/g,\ q>Q>N^\lambda\)。保留下的特征有 \(f\le q/g\)，故 \(g<N^\lambda\)。在含至少一个 \(D_S\) 的乘积上，对 \(h\) 用 (4)、192 (6) 和 Cauchy，再对每个分母用弧宽 \(2Q/(qN)\)，绝对积分总计
\[
  \ll QH\,N^{-\lambda/2+o(1)}\ll N^{1-\lambda/2+o(1)} .
\]
结合 192 (2) 得 (2)。例如模数中有很大的公因子 \(g=(n,q)\) 时，其全部特征均已由这个估计支付。

## 对固定弧集重做 191 式 (5)

为证 (3)，直接用 191 的真素数和 \(F_A,G_A\)。对不随 \(A\) 改变的弧集 \(\mathcal C_Q\)，有
\[
 \sum_{N\le A\le2N}\left|\int_{\mathcal C_Q}F_A G_A
                  {\rm e}(-A\alpha)\,d\alpha\right|^2
       \ll_{\varepsilon} N^{5/2+\varepsilon+o(1)} .                \tag{5}
\]
用 191 的半整数 Perron 将 \(a,b,e,ap\) 的移动整数端点分离。左边每个二进盒中 \(a\asymp X,\ p\asymp Y,\ XY\asymp N\)，且 \(a,p\) 的尺度不交。分离出来的两列真素数仅带单变量虚移、对数及有界的实幂归一化。固定这组参数 \(\tau\) 后，得到独立于 \(A\) 的 \(F_\tau,G_\tau\)。注意只须估计 \(F_\tau\) 的上确界，\(G_\tau\) 可保留整个双素数的比例条件。

对 \(F_\tau\) 直接在这个两素数盒用 192 (5) 的分解。因为 \(a\ne p\)，平方自由已自动满足，无需网格近似。固定 \(g\) 后，非主特征的 Mellin 估计仍给 192 (7)，虚移的高度至多 \(N^{O(1)}\)，光滑函数可在整个二进盒的积范围取 1。均值项直接数 \(g\) 的倍数，得 \(\ll N^{1+o(1)}/q\)。对 \(\alpha\in\mathcal C_Q\)，由 192 (6) 对单个 \(h\) 取界，
\[
 |F_\tau(\alpha)|\ll N^{o(1)}(N/q+\sqrt{qN})
                   \ll N^{3/4+\varepsilon/2+o(1)}.
\]
又由右列的固定阶除数包络，\(\int|G_\tau|^2\ll NL^{O(1)}\)。对不依赖 \(A\) 的 \({\bf1}_{\mathcal C_Q}F_\tau G_\tau\) 用 Bessel，再用 Minkowski 积回所有参数；半整数 Perron 核的绝对质量及盒数共为 \(L^{O(1)}\)。这给出 (5)。[191 对移动区间的分离](191-the-exceptional-even-shifts-for-the-matched-pair.md)

对每个 \(A\)，192 (1) 把原次弧与 \(\mathcal C_Q\) 上真素数积分之差控制在 \(O_{\varepsilon,K}(A L^{-K-1})\)。对 (5) 用平方切比雪夫，取 \(\varepsilon<\min(1/10,\eta/2)\) 即证 (3)。因此 187 的精度按需预留后，其配对的 \(D_{\rm PP},D_{\rm CC}\) 也在至多 \(O_{\eta,K}(N^{1/2+\eta})\) 个偶数以外达到 \(O_K(AL^{-K})\)。

在 (2) 剩下的两个高导子和上，仅用 192 (6) 及 Cauchy 给出的绝对积分界是 \(N^{o(1)}QH=N^{1+o(1)}\)。式 (5) 也允许某个指定频率的系数有 \(A\) 量级。每个例外偶数的 \(o(A)\) 仍要求对 (2) 右侧带相位的乘积取得额外抵消。
