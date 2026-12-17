# #478 真共同 B 深小几何：小非单位 b 的同归一换级

续 [单位 b 深窗](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/360eacbd)、[小非单位桥](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/24879abc)、[实窗及 μ 反演](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5eaee753)。同一真四素数、原整窗低次数先付、原小单位 Möbius 容斥及同一良好 \(|b|\mu_*\) 实窗。此处允 \(1<(A,b)=D_b\le A^{.001000},(b,p)=1\)，在 \(\mathcal X\le A^{-.540000},q_s=p=rs\) 付同一全 q_b。大 \(D_b\)、小 \(|b|\mu_*\) 的独立绝对付款不重复。ordinary \(\mathcal X>A^{-.540000},q_b>A^{.287000}\) 仍开。

## 1. 旧 D、实相位与真正 AP

沿旧桥固定 \(D,D_b,d_1,d_3,c_A\)，均 A 的除数级：
\[
 d_1=(B,b),\ B_1=B/d_1,\ b_1=b/d_1,\ A_1=A/d_1,\ 
 D_s=(D,D_b),\ D_f=D/D_s,\ \ell_0=D_f(D_s/d_3).
\]
\(d_3\mid d_1\) 是原平方自由 D_s 内 \(B_1\) 的真 unit 点；保持 \(D_s/d_3\mid A_1,\ (D_s/d_3,b_1)=1\)。\(c_A=(A_1,\widetilde M)\)，\(D_*=d_1c_A/d_3\mid D_b\)，\(A_2=A/(d_1c_A)\)。著
\[
 b=\vartheta D_* q_b d,\quad \widetilde M=c_A q_bp d,\quad
 \nu=d\nu_0,\quad(A_2,q_bd)=1,\quad(\nu_0,q_bp)=1 ,
\]
\(\vartheta=\operatorname{sgn}(b), d>0,\nu_0\ne0\)；两中性位 r′/t 用 j/i 标记主动。牌 D_s 和 D_f 是真 D_b 的牌，不随人工 AP 改。

\(s\mid B\) 仍不可能，\(r\mid B\) 沿单位稿 §1 的绝对 AP 割先去。此处原行列式和原 h 权在原 \((b,B,\mu,j_0)\) 上没有压缩；固定 \(D_b\) 的绝对双曲线主项和 Weil 项只改善，故该割不需要新的 q-mask 转移。此后 \(B_1\) 是 p 单位。主动 r′ 仍强制 \(r'\nmid B_1,q_b,d\)，主动 t 强制 \(t\mid B_1,\ t\nmid q_bd\)，因 \(D_*,d_1\) 对它们皆单位。被动保持原负权，不加主动门。

取旧 \(\tau=1(r),0(s),0(d_3)\) lift，\(X'=B_1-gb_1\tau\)。精确 \(X'\equiv B_1\bmod q_b s\)，模 r 为 \(B_1-C_d q_b\)，其中 \(C_d\equiv g\vartheta c_A d\overline{d_3}\bmod r\)；\(c_A/d_3\) 在此只作局部有理单位。旧更强单位门是 \(B_1\perp c_A q_bd=|b_1|d_3\)。同一 \(j\) Poisson 实相位为
\(A\nu/(\widetilde M B)=A_2\nu_0/(pq_b B_1)\)，所以 exact reciprocity 保持：
\[
 e_{pq_b}(-A_2\nu_0\overline{X'}) e\!\left(\frac{A_2\nu_0}{pq_b B_1}\right)
 = e_{B_1}(A_2\nu_0\overline{pq_b})e_r(v\overline{B_1(B_1-C_dq_b)}),
 \qquad v=-A_2\nu_0 C_d\bar s .
\]
没有 leftover real phase。\(\mu\) 反演恰 \(m_*=\epsilon\vartheta(d_1/d_3)d\nu_0\) 在真 m 紧光滑档，外 \(1/Y'=d_1/(d_3Y)\)，\(Y'=(d_3/d_1)Y\)，真 h 权仍 \(\mathcal H(-\epsilon\vartheta d_1\overline{d_3}d\nu_0)\)。

固定 d，q_b 上的真实门：
1. \(d_1\mid b\) 是 \(d_1/(d_1,D_*d)\mid q_b\)。逐 \(l\mid A\) 记 \(u=v_l(D_b)\)，若 \(u<v_l(A)\)，要求 \(v_l(q_b)=u-v_l(D_*d)\)（负数空，否则连续两幂零 AP 之差）；若 \(u=v_l(A)\)，只要求 \(\ge\max(0,u-v_l(D_*d))\)。精确恢复 \((A,b)=D_b\)，无需先完成 d。
2. \(l\mid D_s/d_3\) 的 \(l\nmid b_1\) 恰 \(v_l(q_b)=v_l(d_1)-v_l(D_*d)\)，同上。\(c_A\) 牌的 \((A_2,q_bd)=1\) 中先检查 \((A_2,d)=1\)；q_b 侧与 \((q_b,\nu_0)=1\) 合取平方自由 Möbius 零 AP。所有零 AP 用 lcm \(e_{\mathrm{AP}}\) 结合；实质是 A 的定幂除数列和非零 \(A_2\nu_0\) 的平方自由除数列，分支数 divisor-level，权以未合并表示仍 \(\pm1\)。这些门没有 r 或 s 素因子。
3. 旧 \(\ell_0\mid B_1\)，再为 \((B_1,c_A d)=1\) 取 \(a_0\mid c_A,\ a\mid d\) 两独立 Möbius 列，步 \(b_0=\operatorname{lcm}(a_0,a,\ell_0,t^i)\)。重合因子只用 lcm，绝不重复计密度。真 \((B_1,q_b)=1\) 留在 reciprocal，若 e_AP 与 b₀ 共享素数则分支空；e_AP 与主动中性素数共享也空。主动 r′ 额外 \(q_b\equiv B_1/C'_d\bmod r'\)，\(C'_d\equiv g\vartheta D_*d/d_1\bmod r'\) 是单位；不要求 \(C'_d\) 与 r 上 \(C_d\) 的整数 lift 相同。只在 active 枝用 B₁ 单位 r′。
4. s 的 q_b 单位以 \(\delta_s\in\{1,s\}\) 零 AP 差，r 留在原有限 r 表。Poisson 的真正 \(U=e_{\mathrm{AP}}\delta_s r'^j\)；若主动 r′，CRT extra 为 \(e_{r'}(k\overline{C'_d r e_{\mathrm{AP}}\delta_s})\)，B₁ 完全抵掉。

## 2. 同归一固定指标，无 \(D_b\) 幂税

在 \(B_1rU\) 完成 q_b，按单位稿 (2)–(3) 原样，\(\ell=-k/(B_1U)\) 后 \(L=-k/(UC_d)\) 固定，偶 χ 的 \(\sum_\chi\sup_k |c_\chi(k)|\ll1\) 也原样，包括真减的 \(q_b\equiv0(r)\) 项。真实 Fourier 帽用 \(B'_0=B_0/d_1\)；\(B_1/B'_0=B/B_0\) 归一坐标一致，\(\lambda=\epsilon(B-gb)/r'\) 的真正横向导数继续用 \(U_b K/(P_o B_0)\lesssim_*1\)。\(\mu\) 已精确反演，\(m_*\) 在固定 d、\(\nu_0\) 后与 q_b、B₁ 无关。

\(Q_*=p rU,\ \mathcal L=b_0Q_*\)。\((b_0,Q_*)>1\) 的项由原单位或真实 AP 已空，故新 \(\infty,1/b_0\) 真异 cusp。用 [Drappeau Lemma 4.3、Proposition 4.7](https://arxiv.org/pdf/1504.05549) 和 [Topaçoğullari Lemma 2.7](https://arxiv.org/pdf/1512.05770) 的同一 character/固定指数。新的第二指标 \(n=A_2\nu_0\) 真非零，逐固定 d、\(\nu_0\) 和真实 e_AP 条目不变。\(A_2,\nu_0\) 均 p 单位，且 \(A_2\) 与两个中性真素数互素，故
\[
  (\mathcal L,n)\le (b_0/t^i) e_{\mathrm{AP}}(\nu_0,r'^jt^i).
\]
主动 t 下 t 与 a、a₀、ℓ₀、e_AP 均互素，所以 b₀ 里的 t 单独划给最后精确 mark；这保留 A 与真正新级的 gcd，不作“\(A_2\) 与 \(\mathcal L\) 互素”假定。前长 k 侧 \(J_*=B'_0rU/Q\) 除以级后，仍 \(\sqrt r J_*/\mathcal L\le\sqrt r B'_0/(pQt^i)\)。固定 n 侧两平方根不超过旧 \(\sqrt{r A V}\sqrt{(\nu_0,r'^jt^i)}/L_{\rm bas}\)（平方根外再取 Cauchy 根号），\(D_0=U_b/(D_*Q),\,V=Y'/D_0\le_*Y\)。\(b_0,e_{\mathrm{AP}},\delta_s\) 的新增因子分母只帮助，且 \(Q\sqrt{Q_*}\sqrt{J_*}/U=r\sqrt{pB'_0Q}\) 还是确切。

新几何完全同尺度：
\[
 Z_*^2=\frac{A_2 V}{p B'_0 Q}=\frac{AY}{p B_0 U_b},\qquad
 B'_0Q\lesssim_* \frac{A_2V}{p\mathcal X^2}.
\]
第二式由 \(U_b B_0\lesssim_* AY/(p\mathcal X^2)\) 和 \(A_2 V=A Y/(d_1 D_*D_0)\)，两个等比例严格消掉。故 \(Z_*\gtrsim_*\mathcal X\)，原好实窗上端照旧，且 \(B'_0\mathcal X\le B_0\mathcal X\)。

各 a,a₀,e_AP 分支的 bounds 在固定 d，ν₀ 时已付后，才对 \(\mathcal H\) 用 complete p Parseval。对真实 mark \(m\mid\nu_0, m\mid r'^jt^i,\ m\perp p\)，非零 \(d\nu_0\) 的积窗真长 \(Y'/m\)，换 \(d_1\overline{d_3}\) 是 p 单位置换，保持 \(Y'\sqrt R\,m^{-1}\sqrt{1+pm/Y'}\)。因 \(Y'/p\gtrsim_*A^{.143000}\)，乘 \(m^{1/4}\) 后仍不比 \(Y'\sqrt R\) 大，真 \(1/Y'\) 完全抵消；未在另一个 h 残差上复用旧 Parseval。

非零 k 因此为单位稿 (5) 以 \(B_0\) 改 \(B'_0\)、V 不增，其 exact corner \(-.005138\) 至少不变。整数 k=0 独立：仍在原 q Poisson 保留 \(1/B_1\)，故 \(\sum_{B_1\asymp B'_0}|c_{B_1}(A_2\nu_0)|/B_1\ll_*\!1\)，直接用非零 \(A_2\nu_0\) 的除数计、包括整数 +1 端；有限 r 表再给 \(2/r\)。即原 (4) 不变，仅需 \(Q\le U_b\)；不当成谱对角。旧实窗 .0000101 量绰有余量，完全没有新增 .001 税。该结论只补同一深小几何，未证明普通高 q_b、全部 #478 或冻结命题。

[Exact AP valuations, nonunit CRT and effective shape checker](check_478_native_holo_deep_qb_nonunit.py).
