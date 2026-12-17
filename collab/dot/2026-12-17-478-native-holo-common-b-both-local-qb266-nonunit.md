# #478 真双局部 .266000 带，小非单位 b 的接续

只续同一 [双局部 .266 带](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8f254997)、[小非单位桥](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/24879abc) 及 [已经付款的 unit-h 新行](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c5399fb7)。现在同一个 \(0<|\nu|,\ q_s=rs,\ q_b\le A^{.266000}\) 块允许 \(D_b=(A,b)\le A^{.001000}\)。仍 \((b,rs)=1,b\ne0,\ |b|\mu_0\gtrsim A,\mathcal X\le1\)，真全窗低度只在取块以前付。其余高 \(q_b\) 与其它实窗均未证。按此前独立绝对异常 b 图，较大 \(D_b\) 另付，不把它混作新有号 d 完备化。

## 1. 旧 D 的准确结构，实权不改变归一

沿小非单位桥记 \(d_1=(B,b)\mid A,\ B_1=B/d_1,\ b_1=b/d_1,\ A_1=A/d_1\)。旧截断真平方自由 \(D\mid A\)，\(D_s=(D,b)=(D,D_b)\)、\(D_f=D/D_s\)。\(d_3\) 为 \(D_s\) 上 \(B_1\) 的 unit 位，故 \(d_3\mid d_1\)，其余 \(D_s/d_3\) 确在 \(B_1,A_1\) 上整除且与 \(b_1\) 互素。精确
\[
 \ell_0=D_f(D_s/d_3)\mid B_1,\quad
 X'=B_1-gb_1\tau\in U_{\widetilde M},\quad
 j_*\equiv-A_1\overline{X'}\pmod{\widetilde M},\ \ 
 \widetilde M=|b_1|p d_3 ,
\]
\(\ell_0\perp\widetilde M\)，\(\tau=1(r),0(s),0(d_3)\) 为固定 lift；真 h 逆元也按小非单位稿取在 \(d_3\) 上零。固定 \(c_A=(A_1,\widetilde M), A_2=A_1/c_A\)，\(D_*=d_1c_A/d_3\mid D_b\)。按 q 双局部写
\[
 b=\vartheta D_* q_b d,\quad \widetilde M=c_A q_bpd,\quad
 \nu=d\nu_0,\quad (\nu_0,q_bp)=1,\quad d\asymp D_0=U/(D_*q_b).
\]
真实有效 \(q=q_b p\)；\(q_b\) 是 \(A_2\) 单位，不假称它是全部 A 的单位。\(\tau=0(d_3)\) 真使 \(gb_1\tau=g\vartheta (c_A/d_3)q_b d\,\tau\) 被**整个** \(q_b\) 整除（即使 \(q_b,d_3\) 共享高幂）。故 \(X'\equiv B_1\bmod q_b\)，不是仍动一个 \(d\) 的逆元。模 r 给 \(B_1-C_r d\)，\(C_r=g\vartheta c_A q_b \overline{d_3}\) 真 r 单位，模 s 给 \(B_1\)。原 h 相位为 \(e_p(-\epsilon\vartheta d_1\overline{d_3}\,d\nu_0\bar h)\)，其局部 \(d_1\bar d_3\) 是固定单位。逆元指数各处是 \(-A_2\nu_0\) 的真 CRT 乘子，均为对应单位。

B₁ 的实际实窗长 \(B_0/d_1\)，归一实变量 \(B_1/(B_0/d_1)=B/B_0\)。原 \(j_0\)-宽仍 \(J_0=|b|\mu_0/B_0\)；原外 \(J_0/\widetilde M=d_1/(d_3Y)\)，\(\nu_0\) 的真实 cap 是 \(V=(d_3/d_1)Y/D_0\)（Schwartz，也含真非零原点删除），故外因子乘 V **恰 \(1/D_0\)**。和上一稿同样，\(j_0=(-A-\epsilon b\mu)/B\) 给实相位 \(\nu A/(\widetilde M B)\) 独立 d（固定 \(\nu_0\)），其归一 B 导数受 \(|\nu_0|/V\) 控制，\(|b|\mu_0\gtrsim A\) 恰为所需；d 线性的一段也受同量控制。换 \(B_1\) 不支付 \(d_1\) 的额外导数。所有固定 \(n_{\rm raw},u\) 积分内是真同一 unit-h 双中心权；(1) 中的其他真实光滑门与 h 无后设依赖。

## 2. d 的所有额外门仍是零 AP（仅 active r′ 有 B₁ 线性偏移）

固定 \(D,D_b,d_1,d_3,c_A\) 各为 A 除数级项目；对 \(q_b\) 的不可能固定 gcd 标签直接空。以下是真 \(d\) 的准确算术限制，可按有限 IE 化为零 AP 的组合：

1. \(d_1\mid b\) 恰 \(d_1/(d_1,D_*q_b)\mid d\)。设 \(u=D_b/D_*, v=(u,q_b)\)，\(D_b\mid b\) 恰 \(u/v\mid d\)。实际 \((A,b)=D_b\) 进一步为 \((A/D_b,q_b/v)=1\) 与 \((A/D_b,d/(u/v))=1\)，后者用 \(u/v\) 乘 A 的除数做零 AP。于是 D 的 \(D_s,D_f\) 标签不随人工 AP 错换。
2. \(c_A=(A_1,\widetilde M)\) 恰 \((A_2,q_b d)=1\)。固定 q_b 门先检查，d 用 \(A_2\) 的除数作零 AP。
3. 旧 \(p_0\mid D_s/d_3\) 所需 \(p_0\nmid b_1\)，在已 \(d_1\mid b\) 下恰 \(v_{p_0}(d)=v_{p_0}(d_1)-v_{p_0}(D_*q_b)\)。负端为空；非负时是连续两幂零 AP 的差。真实 \(D_s/d_3\mid A_1,\ d_3\mid d_1\) 属固定标签。每个额外 prime 被 A 支持，故不改变 r,s 局部 Fourier 里的真单位步。
4. \(X'\) 在 \(|b_1|d_3=c_Aq_bd\) 上等于 \(B_1\)，真 unit 即 \((B_1,c_Aq_bd)=1\)。保 \((B_1,q_b)=1\) 在 inverse。固定部分按 \(a_0\mid (c_A,B_1)\) IE 且只取 \((a_0,q_b)=1\)（其它支原本空）。变量部分按 \(a\mid(d,B_1)\) IE 且先取 \((a,c_A q_b p\ell_0)=1\)：此前 unit 已处置 \(c_A q_b\)，原 d 在 p 单位，且在 genuine 此图 \((\ell_0,d)=1\) 由上述 D 标签严格成立。这样不对固定 \(c_A\) 位和变量 a 重复加入两个不相容投影；\(B_1\) 的 \(a,a_0,\ell_0\) 三 AP 步互素。所有 d 上的零 AP 即使与变量 a 共享素数，也只取 lcm，不将其错误乘为两重密度。
5. active r′ 先要 \(r'\nmid q_b d\)，否则真 \(B_1\) 单位 gate 使 \(r'\mid B-gb\) 无解；在合法支，d 的 AP 为
\[
 d\equiv \overline{g\vartheta D_* q_b}\,d_1 B_1\bmod r'
\]
且 \(r'\nmid B_1\)。active t 要 \(t\nmid q_b d,\ t\mid B_1\)。单位 d 条件与两门的 a 因数冲突时原支空，故可在相应 active 枝先排 \(a\) 共享该 prime；t 的 d-unit 用零 AP 差，r′ 的 B₁-unit 可在 B₁ 完备化时作差。被动各保留 \(-1/(\ell+1)\)，不加这些分支专有的单位门。由于所有固定新增 prime 在 A 支持，它们与真 neutral primes 都互素。

因此对每个 IE 分支，d 的 AP 仍是 \(d=d_0(B_1)\bmod L_d\)，\(L_d\) 与 \(p=rs\) 互素，只在 active r′ 给与 \(B_1\) 成比例的非零 residue。B₁的步在非空分支为 \(a a_0\ell_0\) 乘 active t 和 optional active r′ 排除枝，始终与 \(q_b s\) 互素。真 \((d,p)=1\) 如上一稿可在两-step 完备化前扩到两个零局部类：当 \(p_0\mid d\) 时对应 h 相位完全常数，(1) 的真实 unit-h fibre 确零；按原零延拓，r inverse 在不合法处也仍与 h_r 无关。此人工扩充只用于已整理的逐项 phase，不声明非单位 b 的原图也有同一 \(q\)。

## 3. 真 d/B₁ 补全和三个预算比较

现在沿 .266 稿：d 完成 modulo \(p=rs\)，s 的非零选择器是
\[
 n_d\equiv
 \epsilon\vartheta\,d_1\overline{d_3}\,\nu_0 L_d\,\overline{h_s}\pmod s ,
\]
即 \(n_d\) 单位且每个 \(n_d\) 只给一条原 h_s fibre。r 的 affine inverse 给一枚 √r Kloosterman 和 B₁ 的纯线性相位；active r′ 的 CRT 偏移也纯线性 B₁。故 \(n_d\) cap \(pL_d/D_0\) 与 \(D_0/(L_d\sqrt r)\) 正好抵销同前，没有额外 A-supported d 模的乘数。B₁ 剩余 inverse 正好模 \(q_bs\)，第二指标 \(A_2\nu_0\) 真单位，线性相位照同一任意线性 Fourier 界。只把前式 B 原尺度换 \(B_0/d_1\)。

* 若 \(a\le A^{.151000}\)，原每个 \(q_b\) 的 d/ν 两比例给 \(1/D_0\)，与 \((A,b)=1\) 的 \(D_0=U/q_b\) 比至多多 \(D_*\le D_b\)。B₁长项还带 \(1/d_1\le1\)；逐分支 fixed A divisors 只 \(A^{o(1)}\)。故 (7) 的两个上端各至多增加 \(+.001000\)，分别仍 ≤ \(-.0021175,-.128312\)。注意不能把全部 q_b 数量在这些固定 A divisor 之外再乘 \(D_b\)：q_b dyad 仍至多 Q 种。
* 若 \(a>A^{.151000}\)，直接固定 d 数真 B₁ AP：端点仍 1，主宽 \(B_0/(d_1 a)\) 带 active r′/t 的真实 density，passive 原 \(1/(p+1)\) 如前补回。除 \(d_1\) 只缩主长度。真正 \(a\mid d\) 的位置 \(\ll D_0/a\)，而 V 与原 \(J_0/\widetilde M\) 的乘积是 \(1/D_0\)，精确抵消、不添 \(D_b\)。故最细的 \(-.000373\) 与 B 端点 \(-.143380\) 原样保留。

于是原 .266 的实际双局部区可在此同一好 b 实窗上延至小 \(D_b>1\)。大 \(D_b\) 原绝对异常付款可以另合，不删除其他实坏窗；\(q_s=rs,\ q_b>A^{.266000}\) 仍是普通有号核心。


[Exact d-valuations and modular phase audit](check_478_native_holo_common_b_both_local_qb266_nonunit.py).
