# #478 共同 B：小而非平凡 \((A,b)\) 的真单位桥

续同一 \(\mathcal X\le1\) 的 \(I_r I_s E_{r'}E_t\) geometry，采用真正 full-window 次数 ≤3 付款、原小单位容斥和相同 Fourier 帽。此稿只扩展前面 [低阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6c8f2c5b)、[含 r/s 中阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/f71096d1)、[无 r/s 局部阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/da79a7be) 的好 b 条件：现在允许 \(D_b=(A,b)\le A^{.001000}\)，仍保留 \((b,rs)=1,\,b\ne0,\,|b|\mu_0\gtrsim A\)。较大 \(D_b\) 有另一个真绝对估计；不用将本桥套到普通高阶。真实 \(\psi_1(0)=0\) 的要求仅在无 r/s 高阶支上同原证明出现。

## 1. 不遗漏原 \(D\mid B,\mu\)：共享素数组的精确分支

固定真正 \(r,r',s,t,g,h\)，\(h\) 仍单位于四个真素数；\(\mathcal M=|b|rs\)。沿原严格 \(D\mid A,\ D\le A^{.001000}\) 的截断 \(\mu_{\mathrm{Mob}}(D)\) 项，故 D 平方自由，且与 r,s,r′,t 全互素。不将此处原 D 当作新 \(D_b\)。记
\[
 d_1=(B,b),\quad B_1=B/d_1,\quad b_1=b/d_1,\quad A_1=A/d_1 .
\]
由 \(\epsilon b\mu+Bj_0=-A\) 得 \(d_1\mid A\)，\((B_1,b_1)=1\)；\(B_1>0\)，\(b_1\) 可负。真条件 \(\mu\in\mathbb Z\) 已表示为 \(B_1j_0\equiv-A_1\bmod|b_1|\)。将 D 拆为 \(D_s=(D,b),\,D_f=D/D_s\)。在 \(D_f\) 上，\(D_f\mid B\) 恰 \(D_f\mid B_1\)，此时 \(D_f\mid A_1\) 且 \(b_1\) 单位，故 D_f 的 \(\mu\) 条件自动。

在真 \(p\mid D_s\) 上，按 \(p\mid B_1\) 与否划分，令
\(d_3=\prod_{p\mid D_s,\ p\nmid B_1}p\)。
原 \(p\mid B\) 迫使 \(d_3\mid d_1\)。若 \(p\mid D_s/d_3\)，则 \(p\mid B_1\) 且由 \((B_1,b_1)=1\) 迫 \(p\nmid b_1\)；这一支要 \(p\mid A_1\)，否则 \(\mu\) 不可能 p 整除。若该整除成立，\(\mu\) 条件自动且只留下 \(p\mid B_1\)。若 \(p\mid d_3\)，则 \(B_1\) 是 p 单位，\(\epsilon b_1\mu=-A_1-B_1j_0\) 中再要求 \(p\mid\mu\)，精确把模 \(|b_1|\) 的真同余加强到模 \(|b_1|p\) 的这一 p 次幂；这对 \(p\mid b_1\) 与 \(p\nmid b_1\) 两种都成立。故所有 active \(p\) 一并是 \(B_1j_0\equiv-A_1\bmod |b_1|d_3\)，并要求 \(B_1\) 在 \(d_3\) 上单位。

令 \(\tau=1(r),0(s),0(d_3)\)，取 \(h^\sharp=\bar h\bmod rs\) 的整数提升且 \(h^\sharp=0(d_3)\)（CRT 合法）。设
\[
 \widetilde M=|b_1|rs\,d_3,\quad
 X'=B_1-gb_1\tau,\quad j_*=j_0+\epsilon b h^\sharp .
\]
原 r/s 两线精确是 \(X'j_*\equiv-A_1\) 模 r/s：在旧 (1) 的 \(x=B-gb\tau\) 处两边整除 d₁，d₁ 在 rs 上单位。在 \(|b_1|d_3\) 上，\(X'\equiv B_1\) 且 \(j_*\equiv j_0\)，由两升位的 \(d_3=0\)；故全部条件恰合为
\[
 (X',\widetilde M)=1,\quad
 j_*\equiv-A_1\overline{X'}\bmod\widetilde M,\quad
 B_1\equiv0\bmod \ell_0,\qquad \ell_0=D_f(D_s/d_3).
\tag{1}
\]
这里需在入图时满足 \(d_3\mid d_1\)、\(D_s/d_3\mid A_1\)、\((D_s/d_3,b_1)=1\)，和原固定 \(d_1\mid b,A\)，否则该图空。反向检验：\((X',\widetilde M)=1\) 恢复 \((B_1,b_1)=1\) 和 p∣d₃ 的真正单位，故从 \(B=d_1B_1\) 读出的确是同一个 d₁、从 D_s 上 B₁ 读出的确是同一个 d₃；(1) 给 \(\mu\in\mathbb Z,D\mid B,\mu\) 和两个真实 \(I_r,I_s\)。\((\ell_0,\widetilde M)=1\) 由上述 inactive 声明，不能对所有 \(D_s\) 凭空假定。两中性位仍按真 \(r'\mid d_1B_1-gb\), \(t\mid d_1 B_1\) 表示。

## 2. \(B_1\) 完备化、本原阶与局部 h 相位

保持 \(B=d_1B_1\) 的真实形状尺度；索引 \(B_1\) 的 dyad 宽 \(B_0/d_1\)，归一 \(B_1/(B_0/d_1)=B/B_0\)，故原相同两中性 signed 权和实际 Fourier 帽未改导数。原 \(j_0\)-宽仍 \(J_0=|b|\mu_0/B_0\)，且 \(|b|\mu_0\gtrsim A\) 控制同一 \(e(\nu A/(\widetilde M B))\) 导数。只对 (1) 的 j 做 Poisson，其归一真为 \(J_0/\widetilde M\)。相位为
\[
 e_{\widetilde M}(-A_1\nu\overline{X'})
      \ e_{rs}(-\epsilon\operatorname{sgn}(b)d_1\overline{d_3}\,\nu\,\bar h).
\tag{2}
\]
因为 \(h^\sharp/d_3\equiv\overline{d_3}\bar h\bmod rs\)，这不是额外相位。令
\[
 c_A=(A_1,\widetilde M),\quad
 D_*=\frac{d_1 c_A}{d_3},\quad M_2=\frac{\widetilde M}{c_A}
       =\frac{|b|}{D_*}rs .
\]
\(d_3\mid d_1\) 使 D_* 为整数，且 \(D_*\mid D_b\)：对每素数，\(v_p(c_A)=\min(v_p(A_1),v_p(|b_1|)+v_p(d_3))\)；\(v_p(d_3)\le v_p(d_1)\le v_p(D_b)\) 且活跃 d₃ 素数在 b 中，合成 \(v_p(D_*)\le v_p(D_b)\)，对 r,s 处是零。\(A_2=A_1/c_A\) 在 \(M_2\) 为单位。真正本原阶是 \(q=M_2/(\nu,M_2)\)，而**不是** \(\widetilde M/(\nu,\widetilde M)\)；\(\nu=(M_2/q)\nu_0\) 给 \(e_q(-A_2\nu_0\overline{X'})\)，第二指标是 q 单位。

在 \(B_1\) 上仅对 q 外的单位素因子做 IE；其步 \(\ell_0\) 与这些素数及 q 都互素。neutral \(p_*\in\{r',t\}\) 若整除 b，则 \(p_*\nmid A,d_1\)，仍整除 \(b_1\)，且 \(X'\equiv B_1\bmod p_*\) 取单位；两个 active 门各自即严格无解，先转为原 \(-1/(p_*+1)\)，固定 b 只有除数级这些素数。neutral \(p_*\nmid b\) 与所有上述步及 q 互素，active 在 \(B_1\) 上仍一个实际 AP（\(d_1\) 可逆），故其 signed 主密度仍严格为 \(1/p_*-1/(p_*+1)\) 乘同一几何积分。两个都 marked、一个 marked、都不 marked 的 B 零 Fourier 预算仍是 \(O_*((B_0/d_1)/(q S^2))\)。非零 B 模仍用 unit 第二指标的 √q，步长不再乘入估计。原真 \(D_s/d_3\) 不进入 \(\Phi_\nu\) 的任何新增 Fourier phase。真 \(\nu=0\) 对应 q=1，仍单独保留，不数作非零。

## 3. 去掉表面上 \(c_A\) 的频率损失

\(D,d_1,d_3,c_A\) 先固定，只取 A 的除数级选择；此后 D_* 固定，真实 b 是 D_* 倍数。非零 q 模的 Schwartz 总计不超过 \(c_A q/J_0\)，因为 \(\nu_0\ne0\)，没有额外常数项。故
\[
 (J_0/\widetilde M)(c_A q/J_0)=\frac{D_* q}{|b|rs}.
\]
在 \(|b|\asymp U\) 合 b 用 \(\#b\ll U/D_*\)（非空档 \(D_*\le2U\)），真抵消 \(D_*\)。因此前证全部低 q、无 h 局部的 q_s=1 延长（仍需真零值帽）和 B 零 Fourier 界不损幂；无局部阶时 \(q\mid |b|/D_*\le |b|\) 如前适用 \(B_*/\mathcal X\) 罩。真 \(\nu=0\) 只用 \(J_0/\widetilde M\)，在同一 b 密度相对旧等式多 \(d_1/(d_3 D_*)=1/c_A\) 不坏。

对 \(q_s=(q,rs)>1\)，固定真四 prime 和 raw \(n,u\) 使实际 h 帽共用，如中阶稿。令 \(q=q_bq_s,\ |b|=D_*q_b d,\ \nu=d(rs/q_s)\nu_0\)。由 (2) h 因子为 \(e_{q_s}(-\epsilon\operatorname{sgn}(b)d_1\overline{d_3}d\nu_0\bar h)\)，\(d_1\overline{d_3}\) 是固定 \(q_s\) 单位。一个 \(\nu_0\) 外 dyad \(V\ge1\) 的真实乘积 \(\eta=d\nu_0\ne0\) 长至多
\[
 (U/(D_*q_b))\, V(c_A q/J_0)
   = V (d_3/d_1) q_s Y/(rs).
\]
原 \(Y/(rs)\gtrsim_*A^{.144000}\)，且 \(d_1/d_3\le D_b\le A^{.001000}\)， 真实完整 \(q_s\) 周期仍长出固定幂；除数级乘积纤维和中阶 h-Parseval 可用。乘 \(\widetilde M^{-1}J_0\) 后再次严格消掉 \(d_3/d_1\)，每 \(q_b\) 留 \(q_s/(rs)\) 的原系数；合 \(q_b\asymp Q_b\) 上端仍是 \(Q_b\) 种。较短第一数字时如采用伴稿的 \(H_1/H\)，亦用 \((H_1/H)^2R_1(1+R_1/q_s)\ll_*R\) 平衡实 h 重数，未把长 h 自动当作单射。零 B 模先按真实符号单付，不暗换为这条 h 均方根。

因此三条已证 q 范围完全相同，且它们可在同一个固定原 \(D\) 的真实共同 B 尺度对小 \(D_b>1\) 实施。大 \(D_b\) 可用另证绝对异常 b 图。普通 \(q_s>1,q>A^{.518000}\) 仍是同一个真实签名余件；没有从本桥抹平它，也不从本桥推出完整 #478。


[Exact modular equivalence, gcd and phase audit](check_478_native_holo_common_b_small_nonunit.py).
