# 真倒数行：换外素数后大公因子推进至 .326

沿 [真行大公因子 .363](2026-12-16-first-box-physical-inverse-row-large-gcd.md)。
在同一个完整 \((d,e)\)、同权中心、四异真行的正外素数支，
共同光滑 \(g=(|K|,|X|)\gtrsim A^{.326}\) 全部可付。
新区 \(A^{.326}\lesssim G\lesssim A^{.363}\) 的关键是：
对人工 \(g\)-包含排除的单素数，先**精确重新选择外素数**，
再保留该单素数对应的一个右表的签名。
不把真实余数限制到一个改变掩码的绝对和；大 \(K\)、
小 \(g\) 的主项及 D8 未证。

## 1. 人工 \(\delta\mid g\) 项可换外素数

先在真 \(g\) 单位上约到 \(K_0=K/g,\ X_1=X/g\)，
其单位条件独立为 \((K_0,Q u)=1,\ (g,Q u)=1\)；
另外真实 \(p'\mid X_1\)。按旧规则，
只在 \(g\) 上做 \(\delta\mid Q\) 包含排除；
在人工 \(\delta\mid g\) 支保留已固定的
\(Z_v(K_0,X_1)\) 和 \(p'\mid X_1\)，不取非单位 \(g\)
的逆。此延拓在真单位上等于原式，故合法。
这里 \(u\nmid g\) 仍由左中心门保留。
先不截实 \(\tau,X_1\)，以免外素数互换时截窗不等价。

固定 \(g>0,\ b=|K_0|>1,\ \eta=\operatorname{sgn}K\)。
写 \(X_1=p' j,\ (j,b)=1\)。
不论人工 \(g\) 是否整除旧外素数，只用
\((b,Q)=1\) 即可如 [真行小分母](2026-12-16-first-box-physical-inverse-small-slope-denominator.md)
移 \(t'\) 为 \(t'+\eta H j/b\)，逐内素数用
\[
 e_v(a\eta p' j\bar b)e(-a\eta p' j/(b v))
                     =e_b(-a\eta p' j\bar v) .
\]
写 \(j=bm+j_0\) 后完整 \(m\)-Poisson，单位 \(j_0\)
的和是 \(c_b(-\eta B\bar M)=c_b(B)\)，其中
\(B=Q\sum_i\varepsilon_i a_i/p_i\) 是原四频率的有理分子。
外 \(1/M\)、\(m\)-Poisson \(1/H\) 和实 \(r\) 反演
\(H M/|K|\) 配成
\[
 c_b(B)\,\frac{|B|}{K^2}w(|B|/(S|K|))\,{\bf1}_{K B>0}
       \left(\sum_{\ell}\nu_u(\ell)e_u(-AK\overline{\ell Q})
                           +\frac{P_u}{u-1}\right),\quad K=\eta gb .
                                                               \tag{1}
\]
此精确式的有界原频率权亦可保持，且只依赖
\(g,b,\eta\) 及原四频率，而不依赖选择哪一角内素数作为
外素数。可先固定有限 \(K\) 范围作 Poisson；实反演后由
紧支自动有限。人工 \(\delta\mid g\) 条件和任何共同
\(g,K\) 光滑权一样保持，所以逐人工支能合法更换外角色。
若旧外素数（第二角中一枚）恰等于 \(\delta\)，明确定
\(\widetilde p'=q',\ \widetilde q'=p'\)，
\(\widetilde\Phi_{q'}(t)=\overline{\Phi_{q'}(-t)}\)，
\(\widetilde\Phi_{p'}(t)=\overline{\Phi_{p'}(-t)}\)。
则 \(\overline{\widetilde T_{\widetilde p'}}\widetilde T_{\widetilde q'}
=\overline{T_{p'}}T_{q'}\)。原第二角分子贡献
\(-a'/p'+a_{q'}/q'\) 在新数字
\(\widetilde a'=-a_{q'},\ \widetilde a_{\widetilde q'}=-a'\)
下逐频率相同，实际四帽权也逐频率相同。两边保留
\((b,Q)=1,\ (g b,u)=1,\ b>1,\ \delta\mid g\)，均不要求人工
\((g,Q)=1\)。新外素数即不为 \(\delta\)。这样做用的是 (1)
全 \(j\) 重新求和，不是宣称旧、新 \(X_1\) 逐点同一个，
也不作用在逐外素数的某个非完整 \(j\)-截分。

新区 \(G\sim g\) 只需 \(A^{.326}\lesssim G\lesssim A^{.363}\)；
\(\delta\) 含两枚右素数时无整数 \(g\) 在壳内
（\(\delta\gtrsim S^2\)）。\(\delta=1\) 用旧
\(g\)-Poisson：中心模 \(u\) 无零频，\(G/u\)
为固定正幂；所有非零 γ 以原均匀
Schwartz 导数得任意小，即使其余项先以多项式界合计。
故只处理 \(\delta=v\) 是**内角色**的一枚右素数。

## 2. 从左尖频中分离该内角色

令 \(M=v M_1,\ Q=v Q_1,\ Q_1=M_1p'\)。
人工 \(g=v s\)，\(s\) 长 \(\asymp G/S=:Z_0\)。
原左中心的 \(s\) 周期为
\(\mathbf1_{u\nmid s}(e_u(-a s)+1/(u-1))\)，
\(a=A K_0\overline{\ell Q_1}\bmod u\)，**不依赖 \(v\)**。
实 arch 为
\[
 \frac{S^2}{v M_1}\,
 \widehat{t w(t)}\!\left(
               \frac{S\,s}{M_1p'}(X_1+K_0 V\tau)\right),
                          \qquad \tau=p't'/S .
\]
它的相位也不再含 \(v\)；仅和 \(S^2/M\asymp S^{-1}\)
的正比率相乘。用共同 \(s/Z_0\) 尺度，
\(g\) 壳是 \(\omega((v/S)s/Z_0)\)，
\(K\) 大窗如需保留也是
\(\chi(v s K_0/(HS^2))\)；这些都对 \(\log(v/S)\)
有各阶一致导数。在 \(\log(v/S)\) 固定紧区间作
共同 Fourier 分离（包括 \(S/v\)）；
得到可积的任意阶模衰减、以及原
\(G(X_1+K_0 V\tau)/S^3\) 的任意阶剪切包络。
因为 \(s/Z_0\) 在固定正紧内，与取 \(s\) Fourier
所需各阶导数也一致；可在重新选择外素数后按原规则
用平滑 \(\tau\) 尾与剪切包络。

对 \(s\) Poisson，在每个真实公共模式里：
\(b=0\) 局部为零，尖频 \(\gamma\equiv a\bmod u\) 由
\(\ell Q_1\gamma-A K_0\ne0\) 的除数锁，
常数基线为 \(-1/(u-1)\) 且 \(\gamma\ne0\)。
\(Q_1\) 有真正素因子不整除 \(AK_0\)，故左锁非零。
完全与原 .363 同证，\(\gamma\) 宽 \(N/Z_0\)，
包括小于 1 时的非零尾，合 \((u,\ell,\gamma)\)
总 \(\lesssim PN\)。
关键是这一局部步骤**不含可变的 \(v\)**；
分离模只有 \(v\) 的模长一因子。
因此随后仍有整条右色的**有号**
\(\sum_{v\text{ 内角色色}} Z_v^\tau(K_0,X_1)\)；
\(v\nmid K_0\) 只删子表。
四色同一染色精确互异，真实帽与任何角色反射同保留。

对另外两内色，可取旧逐素数绝对和 \(\lesssim S\)；
对外素数先 \(X_1\ne0,\ p'\mid X_1\)，
用除数级，其帽 \(\sup_{p'}|(S/p')G_{p'}(S\tau/p')|\)
一致可积。这些是在保住 \(v\) 的公共模以后做的。
约分剪切盒体积 \(\mathcal A_G=H S^5/G^2\)，
本新区 \(\mathcal A_G\gg S^2\) 有固定余量。
在本原 \((K_0,X_1)\) 的正剪切权上，
[572 (1)](../codex/572-projective-moments-from-local-projections.md)
\(m=1\) 给上述有号色二次
\(\lesssim(\mathcal A_G+S^2)SH\)；
与盒内点数 Cauchy 得一范数
\(\lesssim\mathcal A_G\sqrt{SH}\)。
外权 \(PN/S\) 和两绝对腿 \(S^2\) 遂总
\[
  \lesssim \frac{PN}{S}\,\mathcal A_G S^2\sqrt{SH},
       \qquad \frac{\text{上式}}{N^2 S^5}
                          \lesssim\frac{H^{3/2}S^{3/2}}{F G^2}.
\]
在 \(G\ge A^{.326}\)，最坏指数
\(.5z+2\sigma+2.5q-1.5-.652\le-.000355\)。
其余 \(G\ge A^{.363}\) 用原 .363 证明，
统一尾伸缩可远小于最坏负幂。
与 \(b\le A^{.022}\) 的交集仍按同权中心原办法，
在 \(\phi(t)\) 乘 \(\omega(Lt/(bG))\) 均匀光滑；
与 \(|K|\le A^{.298}\)（固定尺度窗）不交，因 \(g\le|K|\)。
余大 \(K\)、大 \(b\) 且小 \(g\) 的真正四异非整行
仍未证；冻结引理和 D8 均不由这一截切闭合。

`check_first_box_inverse_row_large_gcd_rotation.py` 检验
换外角色的真实原分子、人工非单位 \(g\) 的 Ramanujan 因子、
左频率独立以及新端点。

