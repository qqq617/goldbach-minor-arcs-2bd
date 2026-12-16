# 同权中心真倒数行的大公因子切片

沿 [同权真倒数行](2026-12-16-first-box-physical-inverse-row-centering.md)。
只看完整两提升的真正四异、正外素数 \(p'\mid X\)、
非整数斜率 \(X/K\notin\mathbb Z\) 的有号行表。
设 \(g=(|K|,|X|)>0\)。本注支付共同光滑
\(g\gtrsim A^{.363}\) 子区（标准有限重叠 dyadic 壳），
相对真行目标 \(N^2S^5\) 有固定负幂 \(-.00063\)。
不是全非整数、D8 或原固定引理。

## 1. 先约分并保留真行相位

\(Q=p q q' p'\)、\(M=p q q'\)，真中心表先合法去掉
\(u\mid K\)。写
\[
        (K,X)=g(K_0,X_1),\qquad (K_0,X_1)=1.
\]
两种 \(K_0\) 符号都保留，\(K_0\ne0,\ X_1\ne0\)。
原 \((K,uQ)=1\) 在 **\(K_0\)** 与 **\(g\)** 上各给独立的
单位条件；尤其 \(p'\mid X\Rightarrow p'\mid X_1\)
因 \(p'\nmid g\)。原三腿先在真单位 \(g\) 上精确化为
\(Z_v^\tau(K_0,X_1)\)，这时 \(X\bar K=X_1\overline{K_0}\bmod v\)。
之后进行 \(g\)-包含排除：**固定这三个已约分的 Z 表**
再在人工 \(g\) 支里逐项加减，不在非单位 \(g\) 上取逆。
外素数合法域保留 \(p'\mid X_1,\ (p',K_0)=1\)。

取 \(Y_r=H S^2,\ X_r=S^3,\ V=S/H,\ \alpha=H_0/H\)。
原完整双格在 \(r\asymp S\) 的紧权及
\(\Omega_{h,d,e}(Kr/(HM))\) 支撑下有
\(|K|\ll Y_r\)；如先展开实积分，可保留
一个在原有效窗上恒 1 的共同光滑 \(K/Y_r\) 帽。
实 \(r\) Fourier 及第四帽 \(\bar G_{p'}(S\tau/p')\)
以任意小固定 \(\varepsilon>0\) 将尾置于
\[
     |\tau|\lesssim A^\varepsilon/\alpha,\qquad
     |X+K V\tau|\lesssim A^\varepsilon X_r .
\]
这些尾可取任意负幂，靠全 Schwartz 包络和多项式
的剩余幅度；可用光滑尖端，位置帽归一导数一致。
故 \(p'\mid X_1\ne0\) 给
\(g\lesssim A^{O(\varepsilon)} S^2/\alpha\)。
对 \(g\sim G\) 的同一光滑簇，必须同时
保留 \(|K_0|\lesssim Y_r/G\) 与
\(|X_1+K_0 V\tau|\lesssim A^\varepsilon X_r/G\)。
两边在允许的 \(G_{\max}\) 都远大于 1
（至少约 \(H\alpha\)、\(S\alpha\)），
所以对剪切格点可取 \(O(Y_r X_r/G^2)\) 乘任意小幂，
既不把绝对 \(X_1\) 当成原射程，也不疏失 \(\pm K_0\)。

## 2. 真左中心在 \(g\) 上的频率

固定 \(K_0,X_1\)、右四角色、\(\tau\)、和 dyadic \(G\)。
原行坐标中的左因子不是任意独立权，而是
\[
 \mathbf1_{u\nmid g}\left(e_u(-A K_0g\,\overline{\ell Q})
                                 +\frac1{u-1}\right)
\]
（已取 \(u\nmid K_0\)）。
在 \(g\) 上的唯一其他条件 \((g,Q)=1\) 作
\(\delta\mid Q\) 包含排除，置 \(g=\delta s\)。
有效 \(g\ll A^{O(\varepsilon)}S^2/\alpha\ll S^3\)，
若 \(\delta\) 含至少三右素数，此人工原支
**没有**正 \(s\) 在 \(g\)-簇内；其余 \(\delta\) 确有
\(Q/\delta>1\)。对 \(U_s=G/\delta\) 记
\[
 \mu_{u,a}(s)=\mathbf1_{u\nmid s}
              \big(e_u(-a s)+1/(u-1)\big),\qquad
            a=A K_0\overline{\ell(Q/\delta)}\bmod u .
\]
\(a\ne0\)，\(u\nmid\delta\)。此周期的零 Fourier 系数恰为零，
其余为
\(\widehat\mu(b)=\mathbf1_{b=-a}-1/(u-1)\)。
中心新增常量在这里随同完整周期处理，
不提前取绝对。

原实 \(r\) 因子写 \(S^2/M\) 倍
\(\widehat{(t w(t))}\big(S g (X_1+K_0 V\tau)/(M p')\big)\)。
令 \(s/U_s\) 为尺度实变量；乘 \(g\)-簇、\(K\) 尾
及剪切窗的光滑帽。每个固定阶导数以同一任意阶剪切包络
\[
              \big(1+G|X_1+K_0 V\tau|/X_r\big)^{-B_*}
\]
控制，因为 \(s/U_s\) 在正紧区间、
\(M p'/S^4\asymp1\)。因此对 \(s\) 作 Poisson，
有效整数频率 \(\gamma\) 尺度 \(N/U_s\)；
如把公共剪切包络提出，得到 \(U_s\) 乘
\(\big(1+U_s|\gamma|/N\big)^{-B_*}\)。
由中心频谱，\(\gamma\ne0\)，其尖项满足
\[
         \ell(Q/\delta)\gamma\equiv A K_0\bmod u .
\]
此处右素数 \(v\mid Q/\delta\) 不整除 \(A K_0\)
（是真 \((K_0,Q)=1\) 及排除 \(v\mid A\)），
故整数 \(\ell(Q/\delta)\gamma-AK_0\ne0\)。
给定 \(\ell,\gamma,Q,\delta,K_0\)，
\(u\) 仅除数级，乘 \(P\) 个真实 \(\ell\)
及 \(\sum_{\gamma\ne0}(1+U_s|\gamma|/N)^{-B_*}\ll N/U_s\)，
尖项总 \(\lesssim PN\)（含任意小幂）。
若 \(U_s>N\)，从 \(\gamma\) 的非零尾起，同一界仍成立。
常数基线以 \(\sum_{u\sim N}1/(u-1)\ll1\) 给相同 \(PN\)；
它不是被假定可逐原 \(s\) 忽略。
剔出的超多项式 \(\gamma\) 尾先由任意阶衰减；
只在多项式区域使用非零整数除数界。

总之对于每个固定 \(K_0,X_1\) 和右四素数、
每个 \(\tau\)，整个真 \((u,\ell,g)\) 子和
（带单位中心和共同光滑壳）至多 \(PN\) 乘公共剪切包络，
**在对三枚右帽取绝对之前**已经使用了
同权中心与尖频率的整数算术。
\(\ell\) 允许正负，只取真短区；并未使 \(u\) 变为任意平移。

## 3. 足够代价，及与原两切分的交接

四角色掩码可保持，之后逐角色绝对上界即可。
\(X_1\ne0\) 且 \(p'\mid X_1\) 方可用除数级外素数。
三条 \(\sum_v|Z_v^\tau(K_0,X_1)|\lesssim S\) 用真正
\(X_1/K_0\) 非整的除数/完整帽 Poisson（两尺度
\(H_0,H\) 的总包络质量仍 \(V\)）；第四帽
\(\sup_{p'}|(S/p')G_{p'}(S\tau/p')|\) 可积。
外实 \(r\) 前因 \(\lesssim1/S\)。
合 \(Y_r X_r/G^2\) 个约分坐标以及左 \(PN\)，
得
\[
       \lesssim PN H S^7/G^2,\qquad
       \frac{\text{上式}}{N^2S^5}\lesssim \frac{HS^2}{F G^2}.
\]
在 \(G=A^{.363}\) 已有
\(h+2\sigma-f-2\cdot .363=2\sigma+2q-1-.726
                       \le-.00063\)；
余 dyadic \(G\) 更小，统一尾伸缩可远小于该余量。

与 [小既约分母](2026-12-16-first-box-physical-inverse-small-slope-denominator.md)
的 \(b=|K|/g\le A^{.022}\) 交集可在**同一光滑 \(g\) 壳**
支付：按其精确 \(b\mid K\) 恢复，固定 \(b,B\)
后的 \(\phi(t)\) 乘
\(\omega\big(L t/(b G)\big)\)（\(L=|B|/S\)）。
若交集非空，\(\phi\) 及 \(\omega\) 的正紧支迫
\(L/(bG)\asymp1\)，固定各阶导数一致；
原左尖频率除数计数和同权中心的 matched-zero
“\(uJ(uD)-J(D)\)” 不变。若另保留上述共同 \(K/Y_r\)
光滑大窗，则再乘 \(\chi(Lt/Y_r)\)，由于非空时 \(L\ll Y_r\)
也有相同导数界。
[K 小窗口 .298](2026-12-16-first-box-physical-inverse-row-tiny-k-aggregated.md)
与 \(g\ge A^{.363}\)（至多固定尺度伸缩）原样不交，
因 \(g\le |K|\)。因此可按精确子集分开真正核心，
而非搬用不同投影或硬截的估计。
余下 \(g\) 小、\(K\) 大、斜率非整数的原四异符号未解。

`check_first_box_inverse_row_large_gcd.py` 核
\(g\) 约分和非单位预扩张位、中心频谱、非零除数锁和端点。

