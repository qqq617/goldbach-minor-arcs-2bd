# #478 真 L 低第一频率，全 AP 的完整 m 支付

沿 [强左同余真 L 正比较](2026-12-17-478-retained-r-strong-left-poisson.md) 与相同 #478(4) 高左低 D 六角范围。以下针对真正四右新 \(L=rr'st\)、同一原 \(a=1\)、非零真实 k 与 β h、真右单位 k/m、实际双本原 β。**第一列不分任何 AP 本原导子**；\(\alpha(k)=\sum_{g\asymp G}\omega_g e_g(k\overline{rr'})/g\) 仍是真整个带号列。先按真实 \(|k|\asymp K\) 选区，再只对补区选择既有 χ 导子分解。这里在所列低 K 上付完整 m 和真实 raw/G 条件；不把本稿与同一旧切片相加算两次，也不称任何原全盒已闭。该 \(K\) 割本身不使用新的 GRH。

## 1. 任意实际归一系数的短列矩

在每个真源 \(q=L\)，\(A\) 与 q 互素。原固定 A 的 Möbius/Hecke 反演
\[
 R_f(Ak)=\sum_{v\mid(A,k)}\mu(v)\lambda_f(A/v)R_f(k/v)
\]
沿 [moments/001 式 (3),(7)](../codex/moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)。先取 k 正/负原块；反射只给基谱固定单位，放在 norm 外。固定实际 \(v\mid A\)，令 \(a_j=\alpha(vj)\) 乘真实 smooth k 帽及原许可 k 单位门；j 与 L 互素，长度 \(\ll K/v\)。\(R_f(j)=R_f(1)\lambda_f(j)\) 只在真源本原形式上使用。a_j 可为混合复符号及删减支集，并不取其绝对和。所有归一 smooth 实模式在原切分扣除以后逐个使用；原 β 列没有被挪入该第一范数。

若 a,b 是两列 q 单位整数上的系数，表示 \((a\star_H b)_n=\sum_{h}\sum_{xy=n}a_{hx}b_{hy}\) 来自真本原 Hecke 关系。固定 h 由乘积表示的除数 Cauchy 得
\(\|(\sum_{xy=n}a_{hx}b_{hy})_n\|_2\ll_*\|a_{h\bullet}\|_2\|b_{h\bullet}\|_2\)，再对 h 作 Cauchy，\(\sum_h\|a_{h\bullet}\|_2^2\ll_*\|a\|_2^2\) 等（每整数只有除数级 h）。故 \(\|a\star_H b\|_2\ll_*\|a\|_2\|b\|_2\)。迭代固定整数 \(j_0\ge2\)，得到 \((\sum a_j\lambda_f(j))^{j_0}\) 的真正 q 单位 Hecke 系数范数 \(\ll_*\|a\|_2^{j_0}\)，长度至多 \(K^{j_0}\)。这不是把 α 改成逐点包络再做矩。

Pascadi H 在真实原层给 \(2j_0\) 阶矩 \(\ll_*(1+K^{j_0}/L)\|a\|_2^{2j_0}\)。令 \(A_0=A/v\)。Pascadi G 以真 \(R_f(A_0)\) 给二次矩 \(O_*(1+\sqrt A/L)=O_*(1)\)（因 \(L\asymp S^4>\sqrt A\)）；另用 Kim–Sarnak \(|\lambda_f(A_0)|\ll_* A^\theta\)。真实谱高已截到小幂，\(\theta=7/64\)。同一原谱权的 Hölder 指数 \(j_0/(j_0-1),j_0\) 得
\[
 \left(\sum_{f}^{V,\mathrm{true}} |R_f(1)|^2
       \left|\lambda_f(A_0)\sum_j a_j\lambda_f(j)\right|^2\right)^{1/2}
 \ll_* A^{\theta/j_0}(1+K^{j_0}/L)^{1/(2j_0)}\|a\|_2 .
\tag{1}
\]
全纯则 Deligne 和 H 直接 \(\|a\|_2\)，不采用 Maaß 费用。任何原移动右单位门到这里都仍在真原层，绝不在新扩大层猜其共用性。

实列 α 的已证 AP 间距沿 [全 AP 全纯长带 §2](2026-12-16-478-retained-r-holomorphic-all-ap-144.md)：固定 \(\delta=(g,v)\mid v\)，既约分母 \(g/\delta\) 互异，圆距 \(\gg\delta/G^2\)，\(\sum_{g\sim G}|\omega_g/g|^2\ll_*1/G\)。故
\[
 \|a\|_2\ll_*\sqrt{K/G}+\sqrt G,\qquad
 \|a\|_2\ll_*\sqrt K .
\tag{2}
\]
第一个可因 v 缩短，无需再用。原 k 的真非单位删去只缩正平方。若 \(K\ge G^2\)，(2) 给 \(\sqrt{K/G}\)；若 \(K<G^2\) 用平凡 \(\sqrt K\) 而非独立地估 \(\sqrt G\) 与 K 的原 Bessel 小参数。

## 2. 真第二列、低 K 精确幂和互补余项

在原真实每层，第二 β 仍是同一个双本原 p 周期、真正 h 非零、实际 \(|m|\asymp Y\gtrsim_* S^2A^{.043}\) 的列；短 m 已有独立结果不在此重估。其 β 二范数 \(\ll_*\sqrt{Y R}\)，\(Y\lesssim_*T\asymp S^4/(Hz)<L A^{-\delta}\)，所以另用 H 不产生合并后的乘积长度税。保留真 AL 算子其模长/酉性及原相应符号。真实 β 的前因子和小端给 \(H\sqrt z(Y/T)^{1/2-\theta}\ll_* H\sqrt z\)，先在完整 β 核支付真正超顶尾。真实前 Kuz Maaß 权是 \((F S^2/K)^\theta z^{-\theta}\) 的普通上界。归一 \(N^2S^4\)、原外因子 \(NS\) 及四真右标签 \(S^4\) 给 Maaß 相对
\[
 \ll_*\frac{HS}{N}
  A^{\theta/j_0}(1+K^{j_0}/S^4)^{1/(2j_0)}
 (F S^2/K)^\theta z^{1/2-\theta}\min(\sqrt K,\sqrt{K/G}+\sqrt G).
\tag{3}
\]
没有把原 \(\lambda(A)\) 当短 α 权，也不靠任何 χ 相位抵消或限制原 primal conductor。对 \(K<G^2\) 可取 \(j_0=2\) 且 \(K^2\le F^4\ll S^4\)，由 \(\frac12>\theta\) 取 \(K=G^2\) 再取 G=F，最坏 −.0326017。其余令 \(\kappa=\log_A K,\ g_*=\log_A G,\ \zeta=-\log_A z\)，上界精确指数为
\[
 h+\sigma-\nu+\kappa/2-g_*/2+\theta(f+2\sigma-\kappa)
       +\theta/j_0+\max(0,j_0\kappa-4\sigma)/(2j_0)
                       -(1/2-\theta)\zeta.
\]
单调取列界 \(\kappa\le10^{-6}\kappa_{\max},\ g_*\ge10^{-6}g_{\min},\ \zeta\ge10^{-6}\zeta_{\min}\)，其余为真原 \(g_*\le f,\ \zeta\le.110\)。各行在原 64 角的确切最大分子、公分母 \(384\cdot10^6\) 如下。

| \(g_{\min}\) | \(\zeta_{\min}\) | \(\kappa_{\max}\) | \(j_0\) | 分子 |
|---:|---:|---:|---:|---:|
|0|0|185000|3|−238366|
|12000|0|198000|3|−376046|
|24000|0|205000|3|−286046|
|28000|0|207000|3|−370046|
|0|30000|204000|3|−520046|
|18000|60000|227000|3|−610046|
|28000|90000|264000|2|−264366|
|24000|108000|276000|2|−396366|
|0|90000|230000|3|−628046|

权二及全部更高全纯用真实第一 \(J_{k_{\rm wt}-1}\ll_*\mathsf Z\asymp\sqrt{zK/(F S^2)}\)，完全去除 \(\theta/j_0\) 与 \(K^{j_0}\) 费用。在 \(K\ge G^2\) 得精确相对指数，或等价界
\[
   \ll_*\frac{HS^2}{N}\,z\sqrt{G/F}\frac{K}{G S^2}.
\tag{4}
\]
\(K<G^2\) 平凡列给更强的 \(h-\nu+\tfrac32 f\) 负幂。由 \(\max(h+2\sigma-\nu)=.002923\)，特别所有 G/raw/d 在真实 \(K/(G S^2)\lesssim A^{-.003200}\) 均付全部 m；可用 (4) 更精确组合 raw 和 G。旧全 AP 全纯完整 m 的 \(z\sqrt{G/F}\) 条件只取 \(K/(GS^2)\lesssim_*1\)，本次保留真实 K 付款覆盖它未达的真小 K。例如原中心 G≈F、z 常量且 \(\log_A K=.320\) 属 (4)，仍可有 \(|m|\asymp S^2A^{.146}\)，高于旧权二绝对截止 .144；不用把旧已经付款的短 m 再计一次。

**明确剩余。** 先删表列 K 真区及 (4)，余 k 可在相同新 L 比较上再实施已证低 AP 导子/中间 m 与右单位剪裁；不声称本稿可在任意 χ 遮罩之后沿用全 \(\alpha\) 的 (2)。Maaß 实际 \(K\asymp G S^2\) 的普遍高导子仍在；全纯剩下最大 raw/G/K 同时达到、m 处在真顶部且导子不在旧低支时的有号项，亦未经证明。保留原非零 h、所需 m/右单位，冻结命题仍非结论。

[Exact powers and finite Hecke convolution audit](check_478_retained_r_all_ap_small_k.py).
