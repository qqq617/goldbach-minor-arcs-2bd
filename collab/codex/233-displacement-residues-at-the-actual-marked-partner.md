# 在原孤立配对中按未命中端的因子检验位移

固定 [232 式 (6)](232-translates-along-the-actual-pair-displacement.md) 的一个充分大偶数 \(A\)，沿用原 Dirichlet GRH。写 \(L=\log(2A),\ \ell=\log L,\ J>0,\ B>J+6\)。用 \(v\) 表示源端左商，\(v'=v+j=rsu\) 表示未命中端。\(r,s\) 是 231 的两个真素因子，\(u>1\) 与 \(rs\) 互素。以下先保留 232 实际使用的配对。

固定 \(\varepsilon>0\)。每个接收端可任取
\[
        q=q(a,K,\sigma,v')\mid v',\qquad q\le W_a A^{-\varepsilon},
        \qquad W_a=H_a/a .
\]
令 \(F_{aK\sigma v'}\) 为模 \(q\) 的任一复函数，\(|F|\le1\)，\(\bar F=q^{-1}\sum_{c\bmod q}F(c)\)。函数可看见整个 \(rsu\)、右母整数 \(A-av'\) 和源端符号，选模与选函数均在读出源端 \(v\) 之前进行。对每个符号分别有
\[
 \left|\sum_{\substack{E\in\mathcal E_*\\\sigma_E=\sigma}}
        b_E V(v)\big(F_{aK\sigma v'}(j)-\bar F_{aK\sigma v'}\big)\right|
 \ll_{\varepsilon,J,B} A\ell^{-J}+AL^{1-B}.                         \tag{1}
\]
可将均值改为单位类的均值。特别地，原配对总可取 \(q=rs\)（例如取 \(\varepsilon=.001\)）。当 \(u\) 有素因子 \(t\le W_a A^{-\varepsilon}/(rs)\) 时，还能在这些原行取 \(q=rst\)，其余行的测试函数置零。于是对这三枚素数上任取的非主乘积特征，乘上任意有界的接收端权，所得两族带符号和在每个例外 \(A\) 上都是 \(o(A)\)。

## 接收端给每个约分后分母的质量

先在 231 保留格内还原其式 (2) 的所有配对。就命中质量而言，恢复 231 的位移删项和 232 的孤立性删项，对每族的损失为 \(O_{J,B}(A\ell^{-J}+AL^{1-B})\)。固定 \(a,K,\sigma\)，置
\[
 f(v)=w_{a,K}G^\sigma(A-av){\bf1}_X(v)V(v),\qquad
 \lambda(v')=G^{-\sigma}(A-av'){\bf1}_Y(v')/Y^{-\sigma}_{aK}.
\]
两者只在该格使用。这里 \(\sum\lambda=1,\ 0\le f\le L^2\)，\(v,v'\) 各在长度至多 \(W=W_a\) 的区间内。由 231 的 \(Y^{-\sigma}_{aK}\gg W/(L\ell^{J+4})\)，对 \(1<g\le W A^{-\varepsilon}\) 有
\[
 \sum_{v':\,g\mid q(v')}\lambda(v')
       \ll {L^2\ell^{J+4}\over W}(1+W/g)
       \ll L^2\ell^{J+4}/g .                                        \tag{2}
\]
这里利用了 \(g\mid v'\)，没有对某个接收端假定素因子随机分布。又因 \(P^-(v')>A^\theta\)，每个这样的 \(g\) 都大于 \(A^\theta\)。

写 \(D_q(c)=\sum_{v\equiv c\bmod q}f(v)-q^{-1}\sum f\)，\(\widehat f(\alpha)=\sum_v f(v)\exp(2\pi i v\alpha)\)。因 \(j\equiv-v\bmod q\)，每个接收端的中心化测试由 \(\sum_c|D_q(c)|\) 控制。Cauchy 与有限 Parseval 给
\[
 \left(\sum_{v'}\lambda(v')\sum_c |D_{q(v')}(c)|\right)^2
 \le \sum_{v'}\lambda(v')\sum_{h=1}^{q(v')-1}
                            |\widehat f(h/q(v'))|^2.                 \tag{3}
\]
将 \(h/q\) 约分为 \(b/g\)，每个 \(g\mid q\) 的既约频率只计一次。在 \(G<g\le2G\) 上频率间距 \(\ge1/(4G^2)\)，加性大筛给平方和 \(\ll (W+G^2)\sum|f|^2\)。这个界对任意平移的整数区间成立。[Montgomery 与 Vaughan，定理 1](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=1)

按 (2) 合计二进带，用 \(\sum|f|^2\ll WL^4\)。式 (3) 开方后至多
\[
   O\!\left(W L^3\ell^{(J+4)/2}
                  (A^{-\theta/2}+A^{-\varepsilon/2})\right).
\]
确实，各带上的 \(W/G+G\) 之和由首、末两带控制。按 \(a,K\) 有 \(\sum W_a\ll A\)，因为每个 \(a\) 至多有 \(O(1+A/H_a)\) 个格且 \(\sum_a1/a\ll1\)。恢复删项即得 (1)。\(q\mid v'\) 平方自由且素因子都大于 \(A^\theta\)，所以非单位类比例 \(\ll_\theta A^{-\theta}\)。全部命中质量 \(\ll AL^2\)，更换均值也可支付。

式 (1) 允许在同一批接收端上同时比较任意剩余类集合及其补集。取 \(F\equiv1\) 时中心化测试恒为零，原两族质量之差仍须另行估计。
