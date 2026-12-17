# #478 真共同 B：保留实际小几何幂，得到 .351 导子多边形

沿 [双局部 .287](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5602fccb)、[小非单位真实 AP](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/ecdf5bfc)、[真实窗及 μ 反演](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5eaee753)。同一真四素数、原 unit-h 双中心 W°、旧原 D、四个 \(E_{r'},E_t\) 有号枝、原 \(|b|\mu_*\) 良好窗先保留，不重做真整窗低次数。关于 \(q_s\ne rs\) 的精确零、异常 b、其它窗口均沿旧付款。真 \(q_s=rs\)、\(0<|\nu|\)、\((b,rs)=1\)、\((A,b)\le A^{.001000}\)；其余真导子条件不改。

令 \(\gamma=\log_A Q\) 为 \(q_b\) 的有效 dyad 指数，\(x=-\log_A\mathcal X\)。在固定倍数明细及任意足够小的 \(A^{o(1)}\) slack 意义下，新增覆盖
\[
 \gamma=.287000+\beta,\quad
 0\le\beta\le.064000,\qquad
 \tfrac74\beta\le x<.540000 .
\tag{1}
\]
故到 \(q_b\le A^{.351000}\) 时 \(x\ge.112000\) 足够。这与 .287 的旧左边及已独立换级的 [.540 深窗](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/ffa2e419) 相接，不把那条 trace 的内块混入此比较。几何与导子的 dyad 可在边缘用固定 smooth 交叠。为每块选原变量 IE 分界
\[
 \alpha=.100000-\tfrac34\beta\in[.052000,.100000],\qquad a_0=A^\alpha .
\]
只改变除数分类，不改变任一原 q/b 或两幅 Fourier 帽。

## 真四项保留原 \(\mathcal X\) 幂

固定原 \(U_b\asymp|b|\)，\(D_0=U_b/(D_*Q)\)。旧真实 \(U_b\gtrsim_* A^{-\delta-\omega}B_*\mathcal X\)、\(B_*=\sqrt{AY/K}\) 和 \(B_0\mathcal X\asymp_* (K/S^2)B_*\) 不变。参照原 \(RA\sqrt{KY/A}\) 预算（换回物理标尺额外 \(zK/(FS^2)\lesssim1\)）：
* 小 a 短 B 误差是 \(\mathcal X^2 Q^{3/2}S^6 A^\alpha/(D_0 RA)\)。代入真 U_b 下端后必须仍剩一个 \(\mathcal X\)。原 small-nonunit 最多 \(D_*\le A^{.001000}\)。
* 小 a 长 B 误差是 \(\mathcal X^2 Q^{1/2}S^4 B_0/(D_0 RA)\)。同一代入后 \(\mathcal X^2B_0/U_b\lesssim_*A^{\delta+\omega}K/S^2\)，此项**不**再有 x 收益。多非单位税仍至多 \(D_*\)。
* 大 a 只在真实 B 长度项用旧 h-Parseval。真实 \(\alpha\le.100000<.143000\le \log_A(Yd_3/(pd_1))\)，故 \(\sum_{a>A^\alpha}a^{-2}\sqrt{1+p d_1 a/(Yd_3)}\ll_*A^{-\alpha}\)。其原项 \(\mathcal X^2 Q S^2 B_0 A^{-\alpha}/(A\sqrt R)\) 保留一个 \(\mathcal X\) 而不增加任何 \(D_b\)。真 \(1/Y'\) 与短积长 \(Y'/a\) 的抵消仍严格。
* 大 a 的整数 \(+1\) 用旧 \(R\) 罩，绝不乘 h-Parseval，原式 \(\mathcal X^2 Q S^4/A\) 保留 \(\mathcal X^2\)。

把真 \(B_0\mathcal X\) 封 \(\beta_{\rm tr}=1-\pi-\eta+\sigma+.001600\)。相对于原 .287 的精确角四条预算（分母 \(2\cdot10^6\)，最大分子 \(-3235,-195624,-3929,-244760\)），各追加
\[
  (\tfrac74\beta-x,\quad\tfrac32\beta,\quad \tfrac74\beta-x,\quad \beta-2x).
\]
在 (1) 64 × 4 个顶点穷举，各最大分子为 \(-3235,-3624,-3929,-244760\)。这只是 affine 在同一真壳与多边形锐角取极值，不把未经证明的区域闭包当作全部覆盖。前两项才加 .001000 小非单位，四项（含真实 overlap smoothing）保守加原固定 .0000101 余量，最终最窄严格 \(-.0006074\)；可再扣足够小的固定幂。余下 ordinary high-q_b 仍未控制。

[Exact rational polygon corners](check_478_native_holo_common_b_qb351_horn.py).
