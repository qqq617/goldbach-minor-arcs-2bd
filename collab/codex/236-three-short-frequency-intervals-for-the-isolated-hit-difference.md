# 将孤立命中的总差转入三枚真实素因子的短频率区间

令 \(S(A)\) 为 [232 式 (6)](232-translates-along-the-actual-pair-displacement.md) 方框内两个显式和之差。固定同一个充分大偶数 \(A\)，保留 Dirichlet GRH 和 [234](234-three-prime-labels-with-the-same-weights-for-both-signs.md) 的三枚接收端标签 \(q=rst\)。以下结论直接用于 \(S(A)\)，包括常数测试留下的那项。

取
\[
 D=\left\lfloor(L/\ell^{J+5})^{1/3}\right\rfloor,\qquad
 H_d=\lfloor d/D\rfloor\quad(d=r,s,t).
\]
以下 \(D\ge4,\ H_d\ge2\)。每个 \(d\) 任取中心 \(c_d\bmod d\)，例如 \(c_d=\lfloor d/3\rfloor\)。在长 \(q\) 的整数块 \([nq,(n+1)q)\) 内对 229 的真实半素数指标 \(V\) 作有限傅里叶变换。只需保留满足
\[
   h\equiv\sum_{d=r,s,t} k_d(q/d)\pmod q,\qquad
                |k_d-c_d|_d<H_d \quad(d=r,s,t)                     \tag{1}
\]
的频率，其中 \(|\cdot|_d\) 为到最近 \(d\) 的倍数的距离。三个窗合计只占全部频率的 \(O(\ell^{J+5}/L)\)。按上述示例选择中心，每个保留频率都满足 \((h,q)=1\)。表示原总差时必须保留下述归一化。

## 先在真实源端估计任意非零平移

在 231 的保留格中，对每族有
\[
 \sum_{a,K,x} w_{a,K}G^\sigma(x){\bf1}_X(v)V(v+s_0)
            \ll_B A\ell^3/L,\qquad 0<|s_0|\le A^{.8}.              \tag{2}
\]
这里 \(x=A-av\)，平移后的指标用 229 的全局截断。若 \(v+s_0=pP\)，固定 \(a,p\) 后筛 \(P,\ pP-s_0,\ A+a s_0-apP\)。第二项是原 \(X\) 端，粗糙度已达固定幂 \(A^\eta\)，第三项是真右母整数。筛到足够小的固定幂时，坐标 \(pP\) 的三个根为 \(0,s_0,A/a+s_0\)。因 \(s_0\ne0,\ A+a s_0>A/2\)，重合素数的补因子至多为 \(O(\ell^3)\)。[228 式 (5)](228-four-linear-forms-at-a-short-single-hit-displacement.md) 给每组 \(O(A\ell^3/(apL^3)+A^{.001+o(1)})\) 个 \(P\)。乘回两份对数，用 229 的 \(a,p\) 倒数和及取整预算即得 (2)。这也涵盖物理块边上向任一方向平移的整数。[229 的原整数与全局截断](229-translating-the-semiprime-test-on-the-original-pairs.md)

## 三个归一化的 Fejér 核

写 \({\rm e}(u)=\exp(2\pi i u)\)，对 \(d=r,s,t\) 置
\[
 K_{d,c}(u)={\rm e}(cu/d)
           \left|H_d^{-1}\sum_{l=0}^{H_d-1}{\rm e}(lu/d)\right|^2,
 \qquad K_{\mathbf c}(u)=\prod_{d=r,s,t}K_{d,c_d}(u).
\]
\(K_{\mathbf c}(0)=1\)。由有限正交性和 CRT，
\[
  \sum_{u\bmod q}|K_{\mathbf c}(u)|=\prod_{d=r,s,t}d/H_d\ll D^3 .
                                                                        \tag{3}
\]
核的绝对值与中心无关。在 \(v=nq+i,\ 0\le i<q\) 上定义
\[
 (\mathcal T_{q,\mathbf c} V)(v)=
     \sum_{u\bmod q}K_{\mathbf c}(u)\,
                           V(nq+[i-u]_q),                            \tag{4}
\]
其中 \([\,]_q\in\{0,\ldots,q-1\}\)。若以 \(\widehat V_n(h)=\sum_{i<q,\ i\ge0}V(nq+i){\rm e}(-hi/q)\) 记块内变换，则 (4) 等于
\[
 {1\over q}\sum_{h\ {\rm 满足}\ (1)}
       \widehat V_n(h){\rm e}(hv/q)\,
       \prod_{d=r,s,t}{d\over H_d}
                 \left(1-{|k_d-c_d|_d\over H_d}\right).             \tag{5}
\]
这由各素数上的有限几何和相乘得到。特别是频率数目减少的同时，(5) 的乘子可以达到 \(\prod d/H_d\)。

对每一族，(4) 在全部保留边上与实际指标的加权绝对误差满足
\[
 \sum_q\sum_{\substack{E\in\mathcal I_q\\\sigma_E=\sigma}}
       b_{E,q}\,|(\mathcal T_{q,\mathbf c}V)(v)-V(v)|
              \ll_{J,B} D^3 A\ell^3/L \ll A\ell^{-J-2}.             \tag{6}
\]
确实，\(u=0\) 精确给回 \(V(v)\)。对 \(1\le u<q\)，(4) 的真实位置只能是 \(v-u\) 或 \(v+q-u\)，两种位移都非零。对绝对值使用同一中心无关的核包络，恢复全部 \(X\) 源。对每个源及固定标签，234 式 (3) 的边际至多是 \(\beta_q wG^\sigma\)。因此两个平移分别可用 (2)，再按 (3) 合计，最后用 \(\sum_q\beta_q=1\)。这是利用接收端标签与源的共同分配来处理随配对改变的平移。即使各中心按 \(a\)、块或接收端另选，(6) 仍成立。

## 每个例外偶数上余下的标量

令 \(C_A(q)=\sum_{E\in\mathcal I_q}\sigma_E b_{E,q}(\mathcal T_{q,\mathbf c}V)(v)\)。这里合计保留的全部 \(X\) 源，(5) 已含半素数检验。由 (6) 与 234 式 (5) 的逐族结论，
\[
 \boxed{\displaystyle
      \sum_{q\in\mathcal Q_A}\beta_q
             \left|\frac{C_A(q)}{\beta_q}-S(A)\right|
                  \ll_{J,B} A\ell^{-J}+AL^{1-B}.}                  \tag{7}
\]
所以对每个 \(A\) 至少有一组三素数 \(q=rst\) 可同时逼近两族各自的质量，再作差。具体地，按 \(\beta_q\) 平均两项绝对误差之和并选不超过其平均的一项即可。对误差大于 \(A\ell^{-J/2}\) 的标签，(7) 还给出 \(\beta\) 总重 \(O_{J,B}(\ell^{-J/2}+L^{1-B}\ell^{J/2})\)。

单靠频率窗所占的比例不能估计 (7) 中的归一化量。在任一完整块内，把三个中心遍历其全部剩余类，(4) 的平均严格等于 \(V(v)\)，因为非零 \(u\) 的相位平均为零。第 231 篇的内部素数窗还给出许多同一偶数上两份非负命中质量各自 \(\gg A\) 的实例，234 式 (5) 与本篇式 (6) 在这些例子上也成立。仍缺少的是对每个例外 \(A\) 控制两种右标记在 (5) 中的带符号差。由 (7)，\(\sum_q |C_A(q)|=o(A)\) 与 \(S(A)=o(A)\) 等价。[231 的同一偶数实例](231-single-hits-with-two-marked-factors-at-the-other-end.md) · [237 的实际等差数列](237-the-full-conductor-sum-along-each-isolated-pair.md)
