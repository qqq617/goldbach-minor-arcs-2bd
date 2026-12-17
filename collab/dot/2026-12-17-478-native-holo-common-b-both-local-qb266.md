# #478 共同 B 真双局部阶：先补 d，再补 B 的 .266000 带

续 [真 unit-h 双中心](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c5399fb7)、[共同 B 低阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6c8f2c5b) 的同一个真全纯重 Petersson，并保留全窗次数 ≤3 subtraction 后的 \(I_rI_s E_{r'}E_t\)。本稿仅处理：
\[
 (A,b)=(b,rs)=1,\quad b\ne0,\quad |b|\mu_0\gtrsim A,\quad
 \mathcal X\le1,\quad q_s=(q,rs)=rs,\quad
 q_b=q/(rs)\le A^{.266000}.
\]
仍保留旧完整真 \(D\mid A\) 小容斥、真实 \(\epsilon\) 和四右素数。新的收益是处理原 \(q>.518000\) 的一段**双**局部有效阶（\(q=q_brs\)），绝不转移到小非单位 \(b\) 或更高 \(q_b\)。proper-local 阶已由真 W° 完全中心解决，此稿不使用那些逐 \(h\) 平均结果。

## 1. 同一\(j_0\)-Poisson 核在 d 变量的重排

记真 \(p=rs,P_o=rr',Q_1=r's\)，\(B=C/r>0,\ B\asymp B_0,\ \mu_0=B_0p/Y\)，取 \(|b|\asymp U,\ b=\vartheta q_b d\) (\(\vartheta=\pm1,d>0\))，\(d\asymp D_0=U/q_b\)。这里 \(D_0\) 只是实尺度，不是旧单位 Möbius 的 D。因为 \(M=|b|p,\ q=q_bp,\ q_s=p\)，真正 \(\nu=d\nu_0\) 且 \((\nu_0,q_bp)=1\)。按同一 B/j 局部真 Poisson，
\[
 \nu/M=\nu_0/(q_bp),\qquad J_0/M=\mu_0/(B_0p)=1/Y,\qquad
 |\nu_0|\lesssim_*Y/D_0 .
\tag{1}
\]
使用原未硬切的 Schwartz 权亦同，无 \(\nu_0=0\) 附赠。新的 raw \(u,n\) 积分、\(g,r,r',s,t\) 真标签先固定，真实 \(W^\circ(h_r,h_s)\) 均为 literal 旧 β 位置权，和 \(B,d,\nu_0\) 无关。

展开 \(j_*:=j_0+\epsilon b\bar h\)、\(x=B-gb\tau\)，\(\tau=1(r),0(s)\)。前稿的相位 \(e_q(-A\nu_0\bar x)e_p(-\epsilon\vartheta d\nu_0\bar h)\) 的三个局部准确为
\[
 \begin{aligned}
 &e_{q_b}(-A\nu_0\bar p\,\overline B),\\
 &e_r(v_r\,\overline{B-g\vartheta q_b d}+u_r(h)d),\\
 &e_s(v_s\,\overline B+u_s(h)d),\\
 v_r&=-A\nu_0\overline{s q_b},\quad
 v_s=-A\nu_0\overline{r q_b},\quad
 u_r=-\epsilon\vartheta\nu_0\overline{s h_r},\quad
 u_s=-\epsilon\vartheta\nu_0\overline{r h_s}.
 \end{aligned}
\tag{2}
\]
各指数在相应素数上；\(v_r,v_s\) 真单位。在 r/s 的 inverse 无单位处可按零延拓。

同一真实 smooth 剩下的 \(B,d\) 权记 \(\Psi_{\nu_0}(B,d)\)；归一外面还带 \(\sqrt{KY/A}\mathcal X^2\)。保持 \(B/B_0,d/D_0\) 的两个 dyad 以及旧 arch 的有限 real modes。核中
\[
 \lambda=\epsilon(B-g\vartheta q_b d)/r',\qquad
 j_0=(-A-\epsilon b\mu)/B .
\]
实相位的 \(\nu A/(MB)=\nu_0 A/(q_bpB)\) 不含 d，归一 B 导数 \(\ll |\nu_0|D_0/Y\) 因本图 \(U\mu_0\gtrsim A\)；\(\nu b\mu/(MB)\) 对 d 的归一导数同量。真实 \(\lambda K/(rBg)\) 对归一 d 的导数 \(\ll_*1\) 在实际 \(|b|\lesssim_*B_*/\mathcal X\) 大罩内（原 Schwartz 尾可先付），归一 B 导数可以交给同一个 \(\lambda\)-Schwartz。故用固定数量 \(B,d\) 导数后，\(\Psi_{\nu_0}\) 仍有任意固定阶的 \((1+|\nu_0|D_0/Y)^{-L}\) 界；再对 d Fourier 时可以同时给任意固定阶的对偶尾。这不是拆掉 \(\nu_0\) 与 b 的实际原关系，而是在此关系下正确的归一尺度。

## 2. 原单位 AP，先补 d，留下一个 s 选择器

保留旧 \(D\mid A,B\) 小容斥；这里 \((A,b)=1\) 使 \(D\mid B\) 自动给原 \(D\mid\mu\)。固定 \(q_b\) 需它与 A,p 互素。剩下 \((d,A)=1\) 按 \(a_A\mid(d,A)\) 作 IE；\((B,q_b)=1\) 保留在 (2) 的 inverse，\((B,d)=1\) 的其余素数按 \(a\mid(B,d)\) IE，取 \((a,A q_bp)=1\)。原 d 在 p 单位上时此限制无损。若临时把 \(r\mid d\) 或 \(s\mid d\) 的 d 加到这一 fixed-IE 分支，另一权及所有 AP 不依赖 h；(2) 在对应 h 坐标立即为常数，真 \(W^\circ\) 在该单位坐标均值严格为零，故这些新 d 位置**恰零**。两个坐标各自如此，相交亦零。不是把 x 的 inverse 在非单位上猜为平均；其零延拓也与相应 h 坐标无关。

只对 \(E_{r'},E_t\) 四个原有号支路逐支开。同一 active prime 若整除 \(q_b\) 即不可能；若整除 d 也不可能（真 B 单位于 b）。active r′ 时
\(d\equiv \overline{g\vartheta q_b}B\bmod r'\)，另保留 \(r'\nmid B\)（等价于 d 在 r′ 单位），故可以先限制 \(a\) 与 active r′ 互素；此 B-unit 稍后可按 \(1-1_{r'\mid B}\) 展开。active t 保 \(t\mid B\) 且 \(t\nmid d\)，事先也可限制 a 与 active t 互素；用 \(1-1_{t\mid d}\) 作为 d AP 的两个枝。被动 r′/t 仅有原 \((r'+1)^{-1},(t+1)^{-1}\)，不另加它们的单位门。故对每个支路与 \(a_A,a\)，真正 d 位点是
\[
 d\equiv d_0(B)\bmod L_d,\qquad
 L_d=a\,a_A\,t_{\rm exc}\,(r'\ \text{if active, else }1),
\]
\(t_{\rm exc}=1\) 或 t（只在 active t 的减枝有 t）。除 active r′ 外每个投影是零类；active r′ 的偏移是固定单位乘 B。因此可取 \(d_0(B)=c_0 B\bmod L_d\) 由真实 CRT，\(L_d\) 与 p 互素；\(a_A\mid A\)，a 已与 A 互素。所有真实 prime 位点与刚才表明的 active a 排除一致。

按 d 的 AP 索引完成模 p，变换有因子
\[
 \frac{D_0}{pL_d}\sum_{n_d\in\mathbb Z}
   \widehat\Psi_{\nu_0}\!\left(B,\frac{D_0 n_d}{pL_d}\right)
   e_{L_d}(n_d\bar p\,d_0(B)) .
\]
内有限和按 r,s CRT。真 s 因子严格选择
\[
 n_d\equiv \epsilon\vartheta\nu_0 L_d\,\overline{h_s}\pmod s
\tag{3}
\]
并乘 s；因 \(\nu_0,L_d\) 都是 s 单位，\(n_d=0\) 不出现且每个 \(n_d\) 只给一条 h_s fibre。r 因子令 \(\alpha_r=u_r(h)+n_d\overline{s L_d}\)；通过 \(x_r=B-g\vartheta q_b d\)，它等于
\[
 e_r(\alpha_r\,\overline{g\vartheta q_b}\,B)\,
 \operatorname{Kl}_r(-\alpha_r\overline{g\vartheta q_b},v_r).
\tag{4}
\]
第二指标真单位，故 \(\ll\sqrt r\)。r 与 r′ AP 留下的 B 相位都只是线性，尽管 r 的斜率实际依赖 h_r,n_d；这两者先固定再做 B。对应 (3) 的真实 \(\sum_{h_r}|W^\circ(h_r,h_s)|\ll_*1\)（若使用长数字新 dyad，加 \(H_1/H\) 的前因子给同一界），没有重新付真实 h 的总 R。非零 \(n_d\) 的 Schwartz 计数 \(\ll_*p L_d/D_0\) 即使期待跨度 <1 也不多加一个 \(n_d=0\)。故 (3),(4) 和 d 的真外尺度一并给每个 \(a,a_A\) 支的 \(O_*(p/\sqrt r)\) 倍 B 界，\(L_d,D_0\) 严格正常化，没有再除一次 \(L_d\)。

## 3. 小 a 的 B 完备化与大 a 的直接真 AP

小 \(a\le A^{.151000}\) 时，用上述先补 d 的公式。B 的剩余 inverse 只有 q_b 与 s；从 (2) 合并成模 \(Q_B=q_b s\) 的 unit second numerator \((q_b,s)=1\)。B 的线性相位来自 r 与上面的 \(e_{L_d}\)，可保持任意实斜率。B 的 AP 步至少 \(a(t\ \text{if active, else }1)\)，包括原 \(D\mid B\)、active t 以及 active r′ 排除的减枝；这些所有步均与 \(q_b s\) 互素，正用 active prime 是 q_b 单位及 \(D\mid A,(q_b,A)=1\)。q_b 或 s 的 inverse 仍保持真正 unit 位置。固定其余标签，mod \(Q_B\) 的 complete inverse Fourier 系数逐个 \(\ll_* Q_B^{-1/2}\)，由 unit 第二指标的 Weil（含 composite q_b）得到。任意线性斜率平移频网；一个长 \(U_B\) 的平滑 AP 的 Fourier \(\ell^1\) 上界 \(O_*(U_B+Q_B)\)。因此
\[
 \left|\sum_B(\mathrm{real\ hat})\,e_{Q_B}(v\bar B)e(\gamma B)\right|
 \ll_*\sqrt{q_b S}+\frac{B_0}{a(t\ {\rm if\ active})\sqrt{q_b S}} .
\tag{5}
\]
所有 (4) 的 \(h_r,n_d\) 依赖线性斜率都允许，未在 B 变换前把它们丢掉。passive t 的 \(1/(t+1)\) 对第二项恢复相同 \(1/S\)，第一项更小；passive r′ 只缩总体。小 a 在第一项最多 \(A^{.151000}\) 种，第二项按 \(1/a\) 只调和损失。除数级的 \(a_A,D\) 只花任意小幂。

大 \(a>A^{.151000}\) 不用 d 完备化。固定 d，真实 \(a\mid B,d\)，若 r′ active 则 B 在一个 mod r′ 类，且 \(a,r'\) 互素；若 t active 则 B 还为 t 的倍数，且 \(a,t\) 互素。两个都 active 的 B 个数 \(\ll 1+B_0/(a r't)\)，其它有号支路的 passive 系数补回 B 主长度中恰少的 \(1/r'\) 或 \(1/t\)；端点乘子最多 1。真正 \(d\asymp D_0\) 且 \(a\mid d\) 的数 \(\ll D_0/a\)（非空即 \(a\ll D_0\)）。原 \(\nu_0\ne0,\ |\nu_0|\lesssim_* Y/D_0\) 权与 \(1/Y\) 抵消，取 \(\|W^\circ\|_1\ll_*R\)，且保留各步 coprimality 再放宽其它非负筛。故合 q_b dyad \(q_b\asymp Q\)、四真素数与大 a 的贡献在共同外尺度前为
\[
 O_*\big(Q R S^4 + Q R S^2 B_0 A^{-.151000}\big).
\tag{6}
\]
这一步不在原 additive h、q 方向再声明新的中心；用的只是正上界 AP 端点及 \(\sum_{a>A^{.151000}}a^{-2}\)。

## 4. 实际幂与范围

小 a 的 (1),(3)–(5)，再合 q_b dyad 至多 Q 种、四真素数、\(\sum_g1/g\ll1\)，给共同 \(\sqrt{KY/A}\mathcal X^2\) 前
\[
 O_*\!\left(\frac{Q^{3/2} S^6 A^{.151000}}{D_0}
           +\frac{Q^{1/2}S^4 B_0}{D_0}\right).
\tag{7}
\]
不把 \(R\) 当 S 并忽略 \(H/S\) 的窄幂；统一真目标相对的是 \(RA\sqrt{KY/A}\)（原顶带外剩 \(\ll_*zK/(FS^2)\)）。令 \(\gamma=\log_A Q,\ \iota=\log_A R=2\sigma-h_0,\ \beta_*=\log_A B_*\)，\(B_*=\sqrt{AY/K}\)。好 b 实下端 \(U\mu_0\gtrsim A\) 给 \(U\gtrsim_*B_*\mathcal X\)，\(\beta_*\ge(1+.144000-f)/2\)。且 \(B_0\mathcal X/B_*\asymp_*K/S^2\le A^{f+o(1)}\)，\(B_0\mathcal X^2\le A^{1-\pi-\eta+\sigma+.001600+o(1)}\)（真 ζ 上端 .003200，\(\mathcal X\le1\)）。用 \(D_0=U/Q\)，(7) 短误差、(7) 长误差、(6) B 主长度、(6) B 端点的同一最大数字分别是（分母 \(2\cdot10^6\)，真实独立 64 角，\(\gamma\le.266000\)）：
\[
 -6235,\quad -258624,\quad -746,\quad -286760 .
\]
即最细门槛仍严格给 \(-.000373\)，所有 dyad/除数阶按足够小固定幂。该门槛只针对真 \((A,b)=1,\ q_s=rs,\ q_b\le A^{.266000}\) 及此几何实窗。没有把旧小非单位桥自动用于新的 d AP，可以只在此前已付的 q 范围用它；普通高 \(q_b\)、小非单位超过先前 q 范围、其它实窗和整个冻结目标均未闭。


[Exact local d-AP, selector and endpoint audit](check_478_native_holo_common_b_both_local_qb266.py).
