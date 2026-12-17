# #478 真共同 B：普通高导子的 raw-h 还原

**独立结论。** 在同一 [unit-h 双中心](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c5399fb7) 与 [真 .3268 的 ν₀ Fourier 图](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9f5b8e92)，原真 \(I_rI_sE_{r'}E_t\)、\((b,p)=1,(A,b)\le A^{.001}\)、\(p=rs,q_s=p,\nu_0\ne0\)，原好 \(|b|\mu_*\) 及实际 \(\mathcal X\lesssim A^\omega\) 窗。把双中心 h 表中的三个真正均值修正在**已切 q_s=p 之后**独立估为严格负幂，包括 \(a=1\) 与高 q_b，不用 earlier 原谱上的 unmasked 小误差代替这个估计。普通余件于是可改为 **raw h 保留原 ν₀ p 单位**，且不改其余标签与权。余下 raw covariance、普通高导子及冻结命题不由此闭合。

## 1. 每个真均值的精确单位展开

固定 \(q_b,d,B_1,\nu_0\) 及真 AP 门，设 \(h\)-相位
\(e_p(\eta\bar h)\)，\(\eta=-\epsilon\vartheta d_1\bar d_3\,d\nu_0\)。
原 \(q_s=p\) 给 \((\nu_0,p)=1\)，与真 \(d\perp p\) 合成 \(\eta\perp p\)。
令 \(J\subseteq\{r,s\}\) 非空，为这一均值所消的坐标，\(E_J^U=\prod_{\ell\in J}E_\ell^U\)。单位逆元置换及
\((\ell-1)^{-1}\sum_{x\ne0}e_\ell(c x)=-1/(\ell-1)\)（c 单位）给
\[
 \sum_{h\in U_p}E_J^U W(h)e_p(\eta\bar h)=
 \prod_{\ell\in J}\frac{-1}{\ell-1}
 \sum_{h_0\in U_p}W(h_0)
 \prod_{\ell\notin J}e_\ell(\eta\,\overline{h_{0,\ell}}\overline{p/\ell}) .
\tag{1}
\]
均值 term 在 \(W^\circ\) 的系数本来 \((-1)^{|J|}\)，两个符号合成为正标量 \(\prod_{\ell\in J}(\ell-1)^{-1}\)；内 phase 仍复/有号。\(J=\{r\}\) 仅保 s-h phase；\(J=\{s\}\) 相反；\(J=\{r,s\}\) 完全去 h phase，但 raw h₀ 暂保留用于共同 envelope。每式的额外真成本 \(S^{-|J|}\) 在任何局部扩充前已固定。

不要在非 unit ν₀ 假称 (1) 仍是原均值恒等式。先在真实单位 ν₀ 上换 (1)，然后把**右边**作人工延拓并乘 \(1_{(\nu_0,p)=1}\) 的有限精确 IE：
\[
 1_{(\nu_0,p)=1}=\sum_{e_p\mid(p,\nu_0)}\mu(e_p),\qquad e_p=1,r,s,p.
\]
保留原另一个 \(E\mid(q_b,\nu_0)\) IE，二者真互素（q_b 单位 p），故 \(\nu_0=E e_p v\) 后四个 p-local 支路各自有真实 \(V/(E e_p)\) 和模 \(p(q_b/E)/e_p\)。频宽仍 \(p q_b/V\)，同一实移 \(A_2V/(p q_b B_1)\)，因为 Poisson 的缩放与约模完全抵消。若 \(e_p=1\)，两个局部 carrier 都保留；若 \(e_p=r\)，**仅** r 的 carrier 无须，直接让 r 自由但使用保留下来的 \(1/r\)；若 \(e_p=s\) 同理；若 \(e_p=p\)，两个 local carrier 都不使用，两个自由素数各以 \(1/(rs)\) 正常化。这与 \(J\) 各叉积恰是 3×4 个真实分支，不对“均值省去 h”与“IE 省去整个局部模数”作混同。特别即使某 prime 的 carrier 被 IE 去掉，也不删 (1) 已获得的 \(1/(\ell-1)\)。

## 2. 同一 q 恢复和所有 retained/dropped carrier

写 \(B_1=B/d_1,\ b=\vartheta D_*q_b d,\ q_1=q_b/E\)，沿真旧 \(A_2=A/(d_1c_A)\)。以 \(w\) 为 ν Poisson 真整数。对所有支，mod \(q_1\) 条件仍 \(q_1\mid wB_1-A_2\)，因为删 h 项只从 p 的局部相位产生，且原 \(X'\equiv B_1\bmod q_b\) 精确。若此整数非零，先枚举 E≤O(Q) 带真正 \(1/E\)（harmonic），固定 \(w,B_1,d,h_0\) 后读 \(q_1\) 除数并恢复整个 \(q_b=E q_1\)。在此以前没有将 E 当除数级。若 \(wB_1-A_2=0\)，B₁、w 是真 A₂ 的除数组，q_b 直接数、E 逐固定 q_b 当真除数级，不能读 0 的除数。

设 \(y_s=d_3B_1\), \(y_r=d_3B_1-g\vartheta c_A d q_b\)。对 \(\ell\in\{s,r\}\) 保留局部 \(\ell\nmid e_p\)：
* 若 \(\ell\notin J\)，载体是
\[
(d_3 h_0 w-\epsilon\vartheta d_1d q_b)y_\ell-d_3^2 A_2 h_0 .
\]
 h₀ 是同一原真短整数，从原共同 Schwartz majorant 先固定；没有 shifted h 剩余。
* 若 \(\ell\in J\)，h 相位已恰省去，载体变成 \(w y_\ell-d_3 A_2\)。这不是把旧 h 载体“仍强制非零”，而是从真实局部 reciprocal 完整乘单位 y 所得。
* 若 \(\ell\mid e_p\)，没有任何可恢复 carrier，按上节 1/ℓ 计自由 S。

在 \(wB_1-A_2\ne0\) 及全部 retained carriers 非零时，后两枚 local primes 顺序均可从上述真整数读（若 dropped 则如实代价 O(S)）；它们与 E_p 权准确匹配，没有额外秩假设。原 q_b、d 的 \((b,p)=1\) 及 c_A 分支仍作为选择 prime 后的真 gates。中性 r′/t active 仍由非零 \(B-gb\) 与 \(B>0\) 恢复（旧 \(X'\) 是真 p 单位仍保留，因此 r′ 的 B=gb 不因人工 ν extension 变得可行）；被动仍真实 \(−1/(r'+1),−1/(t+1)\)，不加新门。

若任一 **retained** local carrier 整数零，则固定 \(d,q_b,h_0\) 后：有 h 相位的零给 \(y_\ell\mid d_3^2 A_2 h_0\ne0\)，无 h 相位的零给 \(y_\ell\mid d_3 A_2\ne0\)。两者均 B₁ 除数级、w 唯一；既有完整载体单位要求不变。在这些零分支可提前放宽两个 local primes 均自由 S² 与所有 \(\mu(e_p)\) 的绝对值（丢 \(1/e_p\) 也安全），仍保 \(S^{-|J|}\)。若两 retained carriers 同时零，用两事件的有限并，相同 B₁,w 仅共计常数倍，不假定互斥（不同 J 时原无双零证明不一定适用）；若一 retained 零、另一 dropped 亦同。若与 \(wB_1=A_2\) 重合，则已经属于已估各自有限覆盖，不制造零除数。integer \(w=0\) 可真出现且由 \(1+\) 带保留，\(A_2\ne0\) 保证两个除数问题均有非零上端。

## 3. 原标尺与真大小

恢复顺序与 [.3268 ν 证明](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9f5b8e92) 同一，特别可保任意旧 \(a\mid B_1,d\) 但**不依赖 a 大**。generic 的总 bound 是其原比较前原相同计数多 \(S^{-|J|}\)（保留其实际 \(\sum_a a^{-2}\)，不人为从 a=1 求 \(\mathcal X\) 幂）。相对 \(RA\sqrt{KY/A}\) 得
\[
 O_*\!\left[S^{-|J|}
       \left(\frac{\mathcal X^2 B_0p U_b}{AYd_1c_A}
            +\frac{\mathcal X^2 B_0}{A d_1}\right)\right].
\]
大括号第一项 \(O_*(1)\)，第二项远小；仍原 \(1/Y'\times V=1/D_0\)，没有新增 .001 非单位税。所有零例外相对 \(O_*(S^{-|J|}\mathcal X^2Q S^2/A)\)，即使取实际 \(Q\lesssim_*B_*/\mathcal X\)，\(|J|\ge1\) 给 \(B_*S\mathcal X/A\) 严格负。原良好实窗 .0000101 ledger 仍宽；64 独立角对这三条（最弱取 |J|=1）最大分子是
\[
 (-295290,\,-1116676,\,-579077)/(2\cdot 10^6)
\]
（generic 主、generic +1、任意真 q_b 零端）。转回原物理比较因子 \(zK/(FS^2)\lesssim_*1\)。因此在原相同 conductor 截块，这三个真实均值 correction 都能从同一 W° 主图去掉；留下原 W 的真实单位 ν₀，不能把 (1) 的人工 IE 扩充顺手也用于 raw-h 主表。

[Exact local unit means, missing-prime carrier and corner audit](check_478_native_holo_common_b_raw_h_means.py).
