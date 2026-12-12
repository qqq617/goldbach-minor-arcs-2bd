# 用加权二阶矩消去主弧中心项

这里给出 [第二篇](02-short-centre.md) 之外的第二个证明。它直接处理冻结窗口，便于 Lean 复核。沿用 [第一篇](01-major-arcs.md) 的记号，这里取
\(\ell=1+\log(N+2)\)，\(Z=\lfloor N^{1/32}\rfloor\)，\(\eta=\ell^{-48}\)，\(P=M_U\)。
在本篇中 \(b\) 表示第二个短变量，与素数列无关。以下只要求对每个充分大的 \(N\)，每组 \(1\le D\le N,\ N^{1/40}\le y\le N\) 都有
\[
 \left|\sum_{\substack{j\le y\\(j,D)=1}}\frac{\mu(j)}{j}\right|\le\eta.
\]
[下一篇](04-remove-modulus.md) 将这个输入降为普通的一元 Mertens 界。

## 一次平均保留另一侧的整除条件

令 \(A_v=\{U<a\le X:\ v>U,\ av\in I\}\)，固定 \(a,b\) 时 \(J=\{1\le v\le N:\ a,b\in A_v\}\)。写 \(x=N-av,\ y=N-bv\)，则 \(x,y\ge1\)。定义
\[
 D_{a,e}(g)=\sum_{\substack{h\le U/g\\(h,ae)=1}}\mu(h)/h,\qquad
 B_{a,b}(v)=\sum_{\substack{e\le U\\e\mid y}}\mu(e)
     \sum_{\substack{g\le U\\g\mid(ae,x)}}\mu(g)D_{a,e}(g).
\]
目标是用 \(B\) 替换 \(P(x)P(y)\)。具体有
\[
 \left|\sum_{v\in J} v\big(P(x)P(y)-B_{a,b}(v)\big)\right|\le N U^5 .
\]
这就是 [CentreGram.lean](CentreGram.lean) 的 `gram_error`，允许 \(a=b\)。

展开 \(P(y)\) 固定 \(e\) 后，将 \(P(x)\) 里有非零系数的 \(d\) 写成 \(d=gh,\ g=(d,ae)\)。平方自由性给 \((h,ae)=1\)。反向展开时 \(g\mid ae\) 保证 \((g,h)=1\)。此时仍保留 \(e\mid y,\ g\mid x\)，只将 \(\mathbf1_{h\mid x}\) 替换为 \(1/h\)。

记 \(S=\{v\in J:e\mid y,\ g\mid x\}\)。固定 \(0\le j<h\)，只要 \(v+je\) 不超过 \(\max S\)，就仍在 \(S\)，因为 \(J\) 是一个区间且 \(g\mid ae\)。对任何 \(0\le f\le1\)，平移后超出 \(\max S\) 的至多 \(je\) 个整数各花费 \(N\)，其余项的权重 \(v\) 不大于平移后的 \(v+je\)。把同一个上界用于 \(1-f\) 得到反向不等式。因此
\[
 \left|\sum_{v\in S}v(f(v+je)-f(v))\right|\le Nje .
\]
空集时直接成立。取 \(f(v)=\mathbf1_{av\equiv N\bmod h}\)。因为 \(ae\) 可逆，对所有 \(j\) 平均后恰为 \(1/h\)，单组误差至多 \(Nhe\)。有至多 \(U^3\) 组，给出上式。[平移引理](CentreShift.lean) · [分解引理](CentreSplit.lean)

## 小公因子和大公因子用不同代价合计

若 \(g\le Z\)，则 \(ae\le XU\le N\)，并且 \(\lfloor U/g\rfloor\ge N^{1/40}\) 最终成立，故 \(|D_{a,e}(g)|\le\eta\)。若 \(g>Z\)，只用 \(\ell\) 作界。这时 \(g\mid ae,\ e\mid y,\ g\mid x\) 保证 \(g\mid Ny\)，因为 \(Ny=xy+avy\)。

写 \(w_{va}=\tau(a)\tau(N-av)\)，取 \(T\ge1\) 使 \(1\le m\le N\) 时 \(\tau(m)\le T\)。记 \(E_{vab}=\mathbf1_{\exists g>Z:\,g\mid Ny,\,g\mid x}\)。直接估计除数个数得
\[
 P(a)P(b) B_{a,b}(v)
 \le \eta\, w_{va}w_{vb}+T^4\ell E_{vab}.
\]

1. 由 \(v|A_v|\le N\) 与 Cauchy，
   \[
    \sum_v v\sum_{a,b\in A_v} w_{va}w_{vb}
    \le N\sum_{v,a\in A_v} w_{va}^2 \le 2N^2\ell^{32}.
   \]
   最后按 \(m=av\) 合并。每个 \(m\) 贡献至多 \(\tau(m)^3\tau(N-m)^2\le\tau(m)^5+\tau(N-m)^5\)。
   [CentreMoment.lean](CentreMoment.lean) 用 \(\tau(st)\le\tau(s)\tau(t)\) 对 \(\sum_{m\le N}\tau(m)^k/m\) 归纳，得到 \(\ell^{2^k}\)。[CentreGood.lean](CentreGood.lean) 完成窗口上的合计。

2. 固定 \(v,b,g\)，若 \(av\equiv N\bmod g\) 有解，则 \(r=(g,v)\mid(N,v)\)。所有可行的 \(a\) 同属模 \(g/r\) 的一个剩余类，故
   \[
    v\#\{a\in A_v:g\mid N-av\}\le \frac{N(N,v)}{Z}+v
     \le \frac{N((N,v)+1)}Z .
   \]
   末步只在有解时需要，且由 \(a>U\ge Z,\ av<N\) 成立。每个 \(v,b\) 可选的 \(g\mid Ny\) 至多 \(T^2\) 个，\(b\) 至多 \(N/v\) 个。再用
   \(\sum_{v\le N}((N,v)+1)/v\le(\tau(N)+1)\ell\)，得到
   \[
    \sum_v v\sum_{a,b\in A_v}E_{vab}\le 2N^2 T^3\ell/Z .
   \]
   [CentreBad.lean](CentreBad.lean) 给出包括非互素情形的计数。

## 回到次弧

令 \(V(v)=\sum_{a\in A_v}P(a)P(N-av)\)。[CentreTotal.lean](CentreTotal.lean) 的 `moment_bound` 汇总为
\[
 \sum_{v\le N}v V(v)^2
 \le X^2 T^2 N U^5 + 2\eta N^2\ell^{32}
                  + 2N^2 T^7\ell^2/Z .
\]
因 \(X^2 U^5\le N^{13/16}\)，\(Z\ge N^{1/32}/2\)，取 \(T=C N^{1/4096}\) 后第一项和第三项分别至多 \(N^2\ell^{-11}\)。中间一项仅花费固定对数矩，至多 \(2N^2\ell^{-16}\)。由
\(\sum_{v\le N}\Lambda(v)^2/v\le\ell^3\) 得到
\[
 |\mathcal C_N|^2\ell^8\le4N^2,\qquad
 |H\mathcal C_N|\ell^2\le 2N.
\]
这里从未平均 \(N\)，也没有改动原始区间。见 [CentreCauchy.lean](CentreCauchy.lean)、[CentreRange.lean](CentreRange.lean)、[CentreFinish.lean](CentreFinish.lean)。

与第一篇合并后，Lean 给出对所有充分大的自然数 \(N\)
\[
 \boxed{\;\left|\int_{\mathfrak m} S_A S_B e(-N\alpha)\,d\alpha-\mathcal T_N\right|
       \le N^{9/10}+2N/\ell^2.\;}
\]
这个版本的误差比第二篇的指数型界弱，已经能在原命题的每个充分大偶数上双向传递 \(o(N)\)。
