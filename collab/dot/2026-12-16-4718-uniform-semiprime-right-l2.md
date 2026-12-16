# 47.18: 固定左位置的原半素数表二次矩

延伸[固定左位置的长素数表](2026-12-16-4718-uniform-right-l2.md)。同一真 \(u,r=V'P'\)、单位左位置 \(x\bmod u\)，内表的 \(s=vp\) 是原两真素数积，\(S=VR\)。对原共同帽及有界 \(\beta_s\)（可取固定合法子表，不许任意 r,y 依赖），结论
\[
 \boxed{\quad \sum_r\frac{S}{r}\sum_{y\in U_r}|T(u,r;x,y)|^2
                  \ll_\epsilon S^3 H A^\epsilon \quad}   \tag{1}
\]
在扩大 47.18 外框逐 \(u,x\) 一致。这里 T 还包含原 \(p\mid a\) 倍频删项，不是条件四次矩，也不支付完全异质 Gram。

## 1. 真表与三条约分带

先不扣自身 \(p\mid a\) 的非零频；\(v\mid a\) 自动无。令 \(x_{ur}=x+uz\) 作为右位置参考。只对真合法 \(s\) 有 Poisson 左右等式；仿前稿令
\[
 C_{r,\mathcal S}(z)=H\!\!\sum_{M\equiv z(r)}
       \sum_{\substack{s\in\mathcal S\\s\mid x+uM}}
         \beta_s\phi(H(M+x/u)/(rs))-\psi(0)\sum_{s\in\mathcal S}\beta_s,
 \qquad \phi=\widehat\psi(-\,\cdot).
\]
先在这个**右表达式**构造人工全支撑 \(C_{r,\rm all}\)。原合法表取
\[
 C_{r,\rm good}=C_{r,\rm all}-C_{r,v=V'}-C_{r,p=P'}
                                      +C_{r,v=V',\,p=P'} .
\]
没有给坏 s 定义逆元。\(x+uM\ne0\)，且 v,p 尺度不交并与 u 不同；每条模 s AP 完整和的主项确切消掉扣项。对 \(C_{r,\rm good}\) 的零 \(z\)-频如此直接付，无需任何人工项对消。在 \(b/r\) 约分分母 \(P'\) 的带上，也**直接**对合法 s 的 AP 作 Poisson；因 \((s,P')=1\)，有
\[
       |j/s-a/P'|\ge1/(sP'),\qquad (a,P')=1.
\]
乘 \(rs/H\) 后最小振荡 \(\asymp V/H\) 是固定正幂，其余振荡步长 \(\asymp r/H\)，Schwartz 给任意幂小。这是合法 s 自己的估计，不使用人工 \(p=P'\) 带上的大均值对消。

只在另两条约分带 \(r,V'\) 用全表减人工项。全人工表长度 \(B_0=S^2/H\)，系数除数级；沿前稿同一光滑 \(r/S\) Fourier 分离、r 与 \(V'\) 两带大筛以 \(1/r\) 权得因子 \(\ll S A^\epsilon\)，因此 \(\|C_{r,\rm all}\|^2\) 在这两带聚合 \(\ll H^2 S B_0 A^\epsilon=S^3H A^\epsilon\)。用 \(B_0<V^2\)，独立角点余量 .048124。max \(H/V\) 指数 −.110594，最小振荡确为固定正幂。

## 2. 人工 v 坏项及人工 p 坏项

\(v=V'\) 的非零峰锁在 \(z\equiv -x\bar u\bmod V'\) 的格上（\(O(R)\) 个 z）。固定这样的 z，\(M=z+kr\) 的有效 k 长 \(O(S/H)\)；每个 M 的合法 p 是非零整数的因子，故峰幅总 \(\ll S A^\epsilon\)（尾由 Schwartz）。背景幅至多 \(O(R)\)，所以这份完整平方和 \(\ll(S^3R+S^2R^2) A^\epsilon\ll S^3H A^\epsilon\)。同时 \(v=V',p=P'\) 的交集有同一直接上界。由完整平方正性可以限制到两条所需频带。

对 \(p=P'=p_0\) 不能直接逐格用幅度 S。选 \(m_0\in[0,p_0)\) 使 \(p_0\mid x+um_0\)。峰只在 \(z=m_0+p_0 z'\) 的格上，写 \(M=m_0+p_0 n\) 后，\(n\equiv z'\bmod V'\)，合格 v 满足
\[
 v\mid \frac{x+um_0}{p_0}+u n ;
\]
右边对任意整数 n 非零（模 u 是单位）。帽参数等于
\[
 H(n+\gamma)/(p_0 V'v),\qquad \gamma=(m_0+x/u)/p_0 .
\]
固定 \(p_0\)，新整数长度 \(B'_0\asymp SV/H\ll V^2\)，仍除数级。先在这个 \(V'\)-格上减去格均值；其补回函数, 即常数乘 \({\bf1}_{z\equiv m_0(p_0)}\)，在模 r Fourier 只支持约分分母 1 或 \(p_0\)。原常数背景也只支持 1。因此在所需的 \(r,V'\) 带，人工 p 项的平方范数不超过去格均值后在完整格的平方范数。这里不需要估计人工格均值本身。

对固定 \(p_0\) 用前稿的光滑 \(V'/V\) 分离，格上非零频约分分母均为真素数 \(V'\)，以 \(1/V'\) 权的大筛因子 \(\ll V A^\epsilon\)。故固定 \(p_0\) 的人工非主格能量 \(\ll H^2 V B'_0 A^\epsilon=S V^2H A^\epsilon\)。再加所有 \(O(R)\) 个 \(p_0\) 得到 \(\ll S^2 V H A^\epsilon\le S^3H A^\epsilon\)。与全人工表、人工 v 和交集用平方三角，付完 \(r,V'\) 带。所有估计都允许在最后限制到实际 y 单位并乘 \(S/r\asymp1\)。

## 3. 原自身短素数倍频

对固定 p 的自身倍频，降内分母为 v、帽长 \(H/p\)，单位 r 筛中仍排除 \(p=P'\)。该排除在此固定 p 项的非负平方和上可放松；其 v 排除完全是[长素数表](2026-12-16-4718-uniform-right-l2.md)的同一项。该项的 \((r,y)\) 范数平方 \(\ll S^2 V (H/p) A^\epsilon\)。用右坐标范数的 Minkowski 或 \((\sum_p a_p)^2\le R\sum_p a_p^2\)，所有 p 的扣项总能量 \(\ll R S^2 V H A^\epsilon=S^3H A^\epsilon\)。扣掉即得真正本原 T 的 (1)。

作为用法，(1) 的逐位四次量仍只有 \(\int_{r,y}|T|^4\ll S^5H A^\epsilon\)（以 \(\sup|T|\ll S\)），不足以关闭[同一原行的带权全互异余项](2026-12-16-4718-original-adaptive-weighted-overlaps.md)。没有把二次付款或 p 格均值消除当成该开项的符号节省。见[有限格和约分带检查](check_4718_uniform_semiprime_right_l2.py)。

