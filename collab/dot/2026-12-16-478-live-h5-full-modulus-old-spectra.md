# #478 整模数标准 level Q：连续谱和导子一旧形式

沿[真二次矩的同尖点 level-Q 核](2026-12-16-478-live-h5-single-modulus-rational-second.md)。本稿只估**全连续谱**和**基级一的尖点旧形式**。\(Q=st\) 是两枚不同真素数，\((Akn,Q)=1\)，\(m=|AkQ|\) 在每个 \(p\mid Q\) 的赋值严格为一，\(n\) 在这些素数上是单位。保留共同的 k 支集，与 c 无关。先按符号分解（异号 Maaß 系数的符号为奇偶因子）。

按 [#001 §2,4](../codex/moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的 \(R_f\) 归一，在 \(\infty\) 用标准同尖点 Kuznetsov。原光滑权 \(w_0(c/C)(N/c)\widehat w(kN/(gc))\) 乘分母 \(cQ\) 后给外因子 \(NQ\)。在 \(|k|\asymp K,\ |n|\asymp M,\ g\asymp G\) 的各块，Bessel 参数尺度 \(Z=\sqrt{AKM}/(C\sqrt Q)\)，\(Z^2\asymp_{\log}(K/(FS))(M/(HS))\)。将 \(c/C\) 写成归一 \(k,n\) 的平方根除以归一 Bessel 变量，用固定紧支 Fourier 分离这些归一变量和 \(g/G\)。原 \(\widehat w\) 的 Schwartz 包络控制各阶归一导数（含 \(K/(GS)\) 很大时）；分离模式的多项式成本可由快衰减合计。再求 \(g\mid k\) 只付除数级。按 [#295](../codex/295-two-cusp-product.md) 与 #001 的谱高度分块，测试函数作用在 \(V^2\) 能量上的成本为 \(O_*(1+Z+Z^{-2\theta})\)，\(\theta=7/64\)；这里 \(Z\le A^{O(\delta)}\) 以及测试的尾参数 \(\delta\) 可在固定阶导数后取任意小。对应同号中的同指标项为空（\(|AkQ|>|n|\)）。没有用跨尖点评价来改变本题的标度。

## 局部旧空间乘积，先算抵消再取绝对值

如 [#285 §3](../codex/285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 所用 Assing–Blomer–Li §3 的旧空间归一，对基级不含 p 的形式，\(f(z),f(pz)\) 的共同范数随升层乘 \(p+1\)。归一后的 Gram 矩阵为 \(\bigl(\begin{smallmatrix}1&g_p\\g_p&1\end{smallmatrix}\bigr)\)，\(g_p=\sqrt p\,\lambda_f(p)/(p+1)\)。可直接用 \(p+1\) 个陪集的退化迹核对：\(f(pz)\) 的迹为 \(\sqrt p\,T_pf\)，而 \(T_p\) 按归一化 Hecke 算子取值。本处局部 Fourier 向量分别为 \((\lambda_f(p),\sqrt p)\)、\((1,0)\)（原 m 的 p 赋值恰一）。包括范数因子后逆 Gram 收缩精确为
\[
 \frac{\lambda_f(p)-\sqrt p\,g_p}{(p+1)(1-g_p^2)}
       =\frac{\lambda_f(p)}{(p+1)^2(1-g_p^2)}.
\]
不同缺失素数的升层迹与 Hecke 可交换，局部矩阵张量合成。连续谱的同一归一与张量公式直接见 [005a §2](../codex/moments/005a-principal-eisenstein-mean.md)（据 Young §8,10）。平凡中心特征且 Q 平方自由，连续来源的本原特征导子平方整除 Q，故连续部分全是基级一的平凡来源。局部因子两侧皆在缺失素数升层：连续为 \(O_*(Q^{-2})\)，基级一 Maaß 用 Kim–Sarnak 得 \(O_*(Q^{-2+\theta})\)（全纯更强）。这是**和完旧空间**的抵消，不是逐向量 Cauchy。

## 实际费用与尚未估完的谱

NQ 的几何因子、\(O(S^2)\) 个 Q、每 Q 至多 \(O_*(FS)\) 个 k 和 \(O_*(H^2)\) 个真数字对，乘两个局部旧因子。连续的 \(C(t)\) 是 005a 的正常谱系数，成本高度任意小幂；级一尖点的 \(\sum_{|t|\le V}|R_f(1)|^2\ll_*V^2\)（全纯相应）由 #001(2)。故除原 \(N^2S^3\) 后，连续基准 \(FH^2/(NS^2)\)，基级一另付 \(Q^\theta(A\cdot FS\cdot HS)^\theta\)。在最小 K,M 上以 \(Z^{-2\theta}\) 作统一保守界；真实 16 角点，连续基准最坏 \(-.559007\)，基级一在测试损失之前 \(-.27039590625\)，含这项保守损失仍 \(-.16805896875\)。连续即便也付同一个测试损失仍为负。固定小幂和 Schwartz 尾可在这些余量内选取。

**尚未核准：** 基级恰为 s 或 t 的尖点旧形式，以及 Q 新形式。以上不按项外推到缺一个素数的谱，不是完整算术余式或冻结命题的证明；未形式化。
