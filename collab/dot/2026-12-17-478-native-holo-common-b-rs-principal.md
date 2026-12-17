# #478 共同 B：\(rs\mid \nu\) 的完整有效阶，真零值数字帽

续 [普通低阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6c8f2c5b) 和 [含 r/s 的中阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/f71096d1)。保留同一个真全纯重 Petersson、全窗低度 subtraction、真 \(D\) unit-IE 和双中性中心，\(\mathcal X\le1,\ (A,b)=(b,rs)=1,\ |b|\mu_0\gtrsim A\)。本段只做 \(0<|\nu|,\ q=M/(\nu,M),\ q_s=(q,rs)=1\)（等价于 \(rs\mid\nu\)）；它与含 r/s 的 Parseval 延长互不代用。先对一个真正 \(\psi_1(0)=0\) 的第一数字帽作证；对原非零 at zero 帽的接入依赖[分开的短数字与较长 h 接口](2026-12-17-478-native-holo-short-raw-digit.md)，不能用本稿倒推那个付款。

## 1. 字面 h 和在 \(\nu\) 模式上精确只剩极小的单位差

设真第一数字长度 \(H_1\)，第二数字仍 H，原带 \(n_{\rm raw}=a_1p'-a_2p\ne0\) 的实帽
\[
 F_n(v)=\psi_1(v)\overline{\psi_2((H_1 v p'-n)/(Hp))}.
\]
原数字 Poisson 的真实 h 因子 \((H_1/p)\widehat F_n(h/R_1)\)，\(R_1=p/H_1\)；单位 h 的 Voronoi 只把加性字符改成 \(e_p(-m\bar h)\)（若选另一真实符号，反射 h 的实帽），真 \(W_{p'}\) 和原 \(n\) 积分保留。沿中阶稿 §1 先固定原 \(u,n\) 和 true primes，在任何 real mode separation 之前保留这条 literal h 和，不允许在 h 上额外随 \((b,\nu,B)\) 挑样本。对原 H 或伴稿核对的 \(H A^{-.008000}\lesssim H_1\lesssim H\)，已付 h=0、非单位 h/右旧轴，留适用于共同 B 的真整数 h。其余帽与原 \(Y\) 窗固定。

在共同 B 的准确移位 \(xj_*\equiv-A\bmod M\) 里，
\[
 e_M(\nu j_0)=e_M(-A\nu\bar x)\,e_{rs}(-\epsilon\operatorname{sgn}(b)\nu\bar h).
\]
\(rs\mid\nu\) 时第二因子严格为 1；第一因子、\(x\) 单位和 \(D\mid B\) 均与 h 无关（模 b 投影 \(x\equiv B\)，但 \(r,s\) 的 \(x\) 单位条件仍保留）。真实谱轴恢复后的 \(\lambda,\mu,B\) 实帽也与 h 无关，因其全部真实依赖就是移入整数线的 \(e_p(-m\bar h)\) 和这里保留的 \(F_n\)。于是可直接在原 \(n\) 积分内，按真正物理 h 位置求有号和。真正完整复帽的 Poisson 给
\[
 \sum_{h\in\mathbb Z}\widehat F_n(h/R_1)
  = R_1\sum_{k\in\mathbb Z}F_n(R_1 k)
  =R_1 F_n(0)=0.
\tag{1}
\]
\(R_1\gg A^{.14}\) 且 \(F_n\) 的 v 支撑固定紧，只有 \(k=0\)。这条精确零既不是 m 平均也不是用 h 权的绝对值。保留真 h≠0 和四素单位、以及原 Schwartz 短尾后，差至多
\[
 O_*(1+R_1/S).
\tag{2}
\]
确切来源为原 h=0 处一个有界值、真 \(r,r',s,t\) 的倍数各 \(\ll_*(1+R_1/S)\)、和以原任意固定阶光滑衰减截掉的远尾。若 \(H_1=H\)，所有这些非零倍数均已在严格幂隔离的尾里；若补写较长 \(R_1\)，伴稿给真非单位谱付款，但此处 (2) 仅是为了用 (1) 对 literal 数值和作差，**没有**把非单位 h 加回 Petersson 频率或恢复误匹配的尖点。固定 r′,t 等真实 prime 权到此仍不动。

## 2. 无需限制 \(q\) 小于先前的绝对 cutoff

共同 B 的非零 B Fourier 误差、零模完全中心化、单位 IE、\((A,b)=(b,rs)=1\)、和 \(\nu\) Schwartz 预算依原低阶证明逐 \(b,r,s,r',t,D\) 不变；只是将真 h 的绝对 \(R\) 换为 (2)，以及保留真实原 \((H_1/H)\) 前因子。相对原 R 这一变化是
\[
 \frac{H_1}{H}\frac{1+R_1/S}{R}\ll_*R^{-1}+S^{-1},
\]
此处 \(R_1=(H/H_1)p/H\asymp (H/H_1)R\)。零 B 模原已小且其计法无 q 上界，不能与真实 \(\nu=0\) 混同。对真正非零 \(\nu\) 仍有同一个 q|M 的无原点预算 \(q/J_0\)；因 \(q_s=1\) 和 \((b,rs)=1\)，这里确 \(q\mid |b|\)。

真 \(|b|\)-罩来自原 \(\lambda\) 的 Fourier 尾、同一个 \(B\)-dyad 和 \(K\lesssim_*GP_o\)，整理为
\[
 |b|\lesssim_* B_*/\mathcal X,\qquad B_*=\sqrt{A Y/K}.
\]
在任何过大 b 的全部 Schwartz 远尾后使用这一上端，和低阶稿同样无硬移位窗口。于是对于所有可能的 q（**不**只到 .468/.518），
\[
 \mathcal X^2 q^{3/2}\lesssim_* \mathcal X^{1/2} B_*^{3/2}
       \le B_*^{3/2}.
\]
原真顶带 [重 Petersson 的 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0a47b0d4) 已以严格 64 角给
\(B_*^{3/2}\lesssim_* (A/S)A^{-.008301}\)，保留原 \(\zeta+(f-g_*)/2+\Delta_K\le.003200+o(1)\)，故新相对预算
\[
 \ll_*(R^{-1}+S^{-1})\,\mathcal X^2 S^2 q^{3/2}/A
 \ll_* A^{-.008301}(1+S/R)
 \ll_* A^{-.007809}
\]
（真最大 \(h_0-\sigma=.000492\)）。原 \(zK/(F S^2)\) 的上端仍是同一个有界真尺度，未重复算 Bessel 的 \(\mathcal X^2\)，h 的新和也未假用全谱正交。

因此：在所述原好 b 与 \(|b|\mu_0\) 实窗、真实零值数字帽下，所有非零 \(rs\mid \nu\) 均付；若同时接入独立真实短数字及其余长 dyad 的接口复核，则这些零值帽精确覆盖扣掉短数字的实际原数字列。\(q_s>1,q>A^{.518000}\)、异常 b 图、以及整个原固定 A 问题都不从此推出。


[Exact conductor, packet and Poisson audit](check_478_native_holo_short_raw_digit.py).
