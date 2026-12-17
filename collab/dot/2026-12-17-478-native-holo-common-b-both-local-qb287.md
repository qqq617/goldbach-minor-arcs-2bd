# #478 真双局部：大 a 部分保留 h Parseval，延长 \(q_b\) 至 .287000

续 [真双局部 .266](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8f254997)、[小非单位接续](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/ecdf5bfc)、[实窗和精确 m 反演](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5eaee753)。保留原同一谱的 \(W^\circ\)、完整几何低次数先付后才取共同 B 图。此处 \(q_s=rs,\ 0<|\nu|,\ q_b\le A^{.287000}\)，保留原好 \((b,rs)=1\)、原小 \(D_b=(A,b)\le A^{.001000}\)（大 \(D_b\) 另付）、原实 b 条件/处理及完整实窗桥。没有用新的 a 截点去估较高 \(q_b\)。两单位真中心 \(E_{r'},E_t\) 的分支和旧真实 D-AP 仍逐项固定。

## 1. 精确 B 主长度与 +1 的拆开

在原两步 d/B 补全中，令新的 variable-IE 截点 \(a_0=A^{.100000}\)。固定 \(Q\asymp q_b\) dyad、\(D_0\asymp d=|b|/(D_*q_b)\) dyad、真 \(r,r',s,t,g,D,n_{\rm raw},u\) 等及小非单位图的 \(d_1,d_3,c_A\)，取
\[
 |m_*|\asymp Y,\quad \nu=d\nu_0,\quad
 V=(d_3/d_1)Y/D_0,\quad 0<|\nu_0|\lesssim V .
\]
在 \((A,b)=1\) 的分支 \(d_1=d_3=1\)。所有 phase 的 h 部分严格为
\[
 {\cal H}(\eta)=\sum_{h\in U_{rs}}W_n^\circ(h)e_p(\eta\,\overline h),
 \quad \eta=-\epsilon\operatorname{sgn}(b)d_1\overline{d_3}\,d\nu_0
       \quad(p=rs).
\tag{1}
\]
这里先固定 literal raw n 积分及四素标签，\(W_n^\circ\) 与 \(d,\nu_0,B_1,a\) 独立。若用真实第一数字 \(H_1\)，写 \(\omega_1=H_1/H,\ R_1=p/H_1\)，则
\[
 \omega_1\|W_n^\circ\|_1\ll_*R,\qquad
 \omega_1^2\|W_n^\circ\|_2^2\ll_*R
\tag{2}
\]
（\(\omega_1 R_1\asymp R,\ \omega_1\le O(1)\)）。原 H 取 \(\omega_1=1\)。下文始终把真实新 prefactor \(\omega_1\) 与 h 权合计，不在已付 h 预算上重复节省。

在 \(a>a_0\) 不作 d 完备。变量 \(a\mid(B_1,d)\) 和原 active/passive neutral 支按此前合法分支：active r′ 使 B₁ 在一个 mod r′ 类（给定 d），active t 使 B₁ 为 t 倍数；这两个真素数均与原 active 的 a 互素。固定 d 后，B₁ 个数可先拆
\[
 \# B_1\ll 1+ \frac{B_0}{d_1 a \,(\prod p_*^{\rm active})}.
\tag{3}
\]
原旧 \(D\) AP、固定 \(a_0\mid c_A\) 的单位除数（符号用其它记号以免和本稿阈值混同）、真 q 与其它位置 restrictions 此处都可在**同一个绝对罩**内放宽；原 passive \((p_*+1)^{-1}\) 只补回长度项中未有的 \(1/p_*\)。+1 端点绝不借用那一长度。新做法只对 (3) 的**主长度项**留 (1) 的 \(d,\nu_0\) 公共 h 频谱；+1 仍逐 d,ν 以 (2) 的 R 罩，故不会在无分布的整数边界误乘 Parseval 或丢一个 AP 端点。

## 2. 真实 \(a\)-分层短乘积上的 h 均方根

固定 a 属原 variable IE，真 \((a,p)=1\)。置 \(d=a d'\)，真实 \(d'\) 长 \(D_0/a\)，\(\nu_0\) 为非零真档，故乘积 \(\eta'=d'\nu_0\ne0\) 规模至多
\[
 P_a \asymp (D_0/a)V=(d_3/d_1)Y/a .
\]
每个 \(\eta'\ne0\) 只有除数级表示，非空档端点各不多一个自由原点；若上端 < 一个固定常数则按空/有限实际整数处理，仍 \(\ll_* P_a\)。\(\gcd(\nu_0,q_b p)=1\)、先前 d 的实际零 AP gates 和旧 D 权都可在这一非负绝对罩中放宽，但不改变它们实际的 h phase（1）。\(d_1\bar d_3 a\) 为真 p 单位，故把长 \(O(P_a)\) 的整数 \(\eta'\) 分模 p 周期，再用完整 p-Parseval 和 Cauchy 给
\[
 \sum_{d=a d',\nu_0}\omega_1|{\cal H}(\eta)|
   \ll_* P_a\sqrt R\sqrt{1+p/P_a}.
\tag{4}
\]
这是真实同一 d/ν/h 表，不是对 \(P_a<p\) 的短乘积强作完整周期；这个不足恰保留在根号。\(H_1\) 若改变，(2) 仍给同一个 R，不会暗用旧短 h 在 residue 上一一对应。

原 j 外 \(J_0/\widetilde M=d_1/(d_3Y)\) 乘 \(P_a\) 恰为 \(1/a\)。故 (3) 的 B₁ 主长度项、合真 prime 四标签和 q_b dyad Q 后，在共同外尺度 \(\sqrt{KY/A}\mathcal X^2\) 前至多
\[
 O_*\left(Q S^2 \frac{B_0}{d_1}\sqrt R
       \sum_{a>A^{.100000}}a^{-2}\sqrt{1+\frac{p\,d_1\,a}{Yd_3}}\right).
\tag{5}
\]
因真实 \(Y/p\gtrsim_*A^{.144000}\) 与 \(d_1/d_3\le D_b\le A^{.001000}\)，尾和 \(\ll_* A^{-.100000}+A^{-.121500}\)。可以分大/小 \(P_a\)，也可直接用 \(\sqrt{1+x}\le1+\sqrt x\)；两者都不会将短支丢掉。原整数 +1 部分用 \(\omega_1\|W^\circ\|_1\ll_*R\)、\(\#d\ll D_0/a\)、非零 \(\nu_0\) cap 和真实 j prefactor，仍为 \(O_*(QRS^4)\)（调和步和），没有在端点收取 (5) 的好因子。固定旧 D 与小非单位额外除数列按以前除数级分支，**这里两项都不再乘 \(D_b\)**。

## 3. 真幂和接口

小 \(a\le A^{.100000}\) 延用完全相同的 d 选择器 \(n_d\not\equiv0\bmod s\)、r 的 Kloosterman 和保留的 B 线性相位，故原 .266 短误差中的 \(A^{.151000}\) 只改成 \(A^{.100000}\)，长误差的 \(1/a\) 仍调和。真正 \(\mathcal X\le1\) 时，按原共同尺度 \(R A\sqrt{KY/A}\) 相对地比较。令 \(\gamma=\log_A Q\), \(\iota=\log_A R\), \(\beta_{\rm tr}=\log_A(B_0\mathcal X)\)。大 a 主误差现为
\[
 \gamma+2\sigma+\beta_{\rm tr}-1-\iota/2-.100000,
\]
此前不变的 +1 端点是 \(\gamma+4\sigma-1\)。真 \(\beta_{\rm tr}\le 1-\pi-\eta+\sigma+.001600\)。连同小 a 两项，在 \(\gamma\le.287000\) 及真实 64 个独立角，最大分子依次为
\[
 -3235,\quad -195624,\quad -3929,\quad -244760
 \qquad (\text{分母 }2\cdot 10^6).
\]
小非单位只对前两个误差保留 \(D_*\le A^{.001000}\)；最窄仍 \(-.0006175\)，后两项原数字不改。实窗桥的固定导数余量至多 .0000101，于同实际小非单位余量后仍至少 .0006074 的严格负幂；极小实 b 的绝对瓦片早已独立处理。没有在原 \(\nu=0\) 或 later q masks 上使除数纤维有一个原点，本稿只含 \(q_s=rs\) 的真非零频率。

因此 .287000 是同一已证明整数/Fourier 几何的严格延长；\(q_b>.287000\)、较高阶的真实固定 A 符号相关与冻结命题仍不可由此得出。


[Exact product fibres and rational corner audit](check_478_native_holo_common_b_both_local_qb287.py).
