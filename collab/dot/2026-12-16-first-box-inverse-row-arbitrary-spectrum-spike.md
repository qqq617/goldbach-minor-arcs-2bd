# 短内除数与任意 u 谱 .1342：只替换双零边界

沿 [等差 u 谱的一体化](2026-12-16-first-box-inverse-row-integrated-ap-spectrum.md)
和 [物理 Fourier Gram](2026-12-16-first-box-inverse-row-u-spectrum-gram.md)。
等差版本 §1–2 的约分 CRT、正辅助平方和 §4 的同边包含排除
均保持不变：这些部分不使用 \(\Gamma_c\) 的等差性，且对
\(M_u\le A^{.1342}\) 已验。本注只替换该文 §3 的
\(e=1\) 输入双零泄漏，故可在同一个
\(d\le A^{.2972}\)、\(M_\beta\le A^{.115}\) 的实际一体化中
把 \(\Gamma_c\) 放宽为任意集合，\(M_u\le A^{.1342}\)。
不把短谱结论应用到不同对上；不估大 \(d\) 及宽谱余项。

## 1. 双零边界的精确有号有限和

在真单位纵轴展开后，先保留 \(x=b x'\)、约分
\(x'=h x''\)、\(\beta=e r\)；\(e=1\) 时 \(r=\beta\)。
原输入 \(v''=0,y''=0\) 的值是 \(Z(u\beta,0)\)，但
等式的最终 \(v''=v\ne0\) 仍是真单位。
此时 \(\xi\bmod u\) 投影的零输入核
\(u^{-1}\sum_{t\in\Gamma_{u,\beta}} e_u(tv)\)，
另一未投影对在原 \(x=\beta v\) 处确切降为
\(Z'^{(\beta)}(u,v)\)（保留 \(p\nmid\beta\)）。
所以双零贡献准确是
\[
 \sum_{u,\beta}\frac{w_{u,\beta}M_{1,\beta} Z(u\beta,0)}{u}
  \sum_{t\in\Gamma_{u,\beta}}\sum_{v\ne0}
   f_u(\beta v)\,\overline{Z'^{(\beta)}(u,v)} e_u(tv).           \tag{1}
\]
这里 \(M_{1,\beta}=\sum_{h\mid\beta,\ h\le A^{.2972}}\mu(\beta/h)\)
是同一截断的系数，\(|M_{1,\beta}|\le\tau(\beta)\)；
\(w_{u,\beta}\) 与 \(M_{1,\beta}\) 都独立于 \(v,t\)。
\(Z(u\beta,0)\lesssim(SH)^2\)，无需假设它实际为零。
\(\Gamma_{u,\beta}\) 可以随水平任意选，不得随 \(v\) 变化。
最关键的是先保留 (1) 的内 \(v\) 有号和，
不能先以其绝对权乘点态投影核。

## 2. 加性 Parseval 和实际 \(\beta\) 重数

先对 \(t\) Cauchy 再扩到完整 \(\mathbb F_u\) 用 Parseval，
然后以 \(O(NS)\) 个水平 Cauchy，(1) 至多
\[
 \frac{(SH)^2}{N}\sqrt{NS\,M_u\,N}
 \left(\sum_{u,\beta,v\ne0}
                  |f_u(\beta v)Z'^{(\beta)}(u,v)|^2\right)^{1/2}
                                                                  \tag{2}
\]
乘可任取小的额外幂。
完整 Parseval 的系数是 \(u\)（在 Cauchy 内），没有额外 \(u\) 份
或把谱集合平均成硬均匀分布。

固定 \(u,v\ne0\)，实际 \(\beta\asymp S\) 是整数，
每模 \(u\) 的剩余类至多 \(O(1+S/u)=O(S/N)\) 次；
删 \((u,\beta)>1\)、其它外掩码只能降低这个正上界。
\(\sum_{z\bmod u}|f_u(z)|^2\ll P\)，因短 \(\ell\) 唯一且同权基线，
故 \(\sum_\beta|f_u(\beta v)|^2\lesssim SP/N\)。

在右表暂回补 \(p\mid\beta\)。原单列在任意 \(v\ne0\bmod u\)
的合值 \(\lesssim S\)（短光滑帽 Poisson 后数
\(p\mid v-j u\ne0\) 的除数峰，详原单位纵轴注 §3）。
另一列以 [573 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)
的真正单位 \(m=1\)（此处 \(u\) 为素数且 \(v\ne0\)），
\(\sum_{u,v\ne0}|Z'(u,v)|^2\lesssim S^2\cdot(N^2+SH)SH
\lesssim N^2 S^3H\)，用 \(SH\ll N^2\)。
注意不在这真单位处用较弱的 #585 费用。由上段，(2) 的方括号内
\(\lesssim N P S^4H\)。

回补误差同样用正平方。因为 \(p\asymp S,\ p\mid\beta\asymp S\)，
\(\beta=p j,\ j=O(1)\)，至多一枚不同的右素数。
以 \(|Z'^{(\beta)}|^2\le2(|Z'|^2+|Z'_p|^2)\)
及 \(|f_u|\ll1\)。一个槽标记 \(p\)，
\(\sum_p|t_p(u,v)|^2\lesssim SH\)，另一槽用同一 #573，
故标签总额 \(\lesssim N^2 S^2H^2\ll NP S^4H\)。
这一路没有让右帽依赖 \(\beta\) 后才用 #573；
原删列先精确恢复成无标记及一个真列的正 Cauchy。
两槽颜色/标记和 \(j\) 只固定重数。

## 3. 归一和严格角落

代入 (2) 除以 \(\mathcal N=(NS)^2(SH)^2\)，
真实费用 \(\lesssim \sqrt{S M_u P H}/N^{3/2}\)，指数为
\[
             \tfrac12 m+\tfrac12\sigma+q-z-\tfrac12,
                          \qquad m=\log_A M_u .
\]
在 \(m=.1342\) 最大 \(-.0102575\)（对缺口的独立最大值
也有充分严格余量）。同角落与真实 \(2h-\sigma\) 的合并
最大 \(-.0050725\)。其余 \(E\) 壳仍由已载的
\(-.005745,-.0094225\) 支付，故这证明
**任意 \(\Gamma\) 的 .1342** 版：不再需要等差核，也没有把
已付的联合 β 投影与对面另一个投影混用。真实大 \(d\)
及该同一对的两边宽谱余项仍未估。

[精确有限复验](check_first_box_inverse_row_arbitrary_spectrum_spike.py)核 224 个有号 Parseval/双零抬升算例和原角点；不代替解析矩界。
