# #478 共同 B 余项：异常 b 的真绝对付款

续 [共同 B 的新分解](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6c8f2c5b) 的**同一个**完整有号几何余项 \(I_r I_s E_{r'}E_t\)。原 ≤3 次项先在真正 full window 支付，再取这个余件；下文不在异常 b 上重新调用任何低次数或好 b/q 结论。保留同一真四右素数、真实 \(D\) 的小单位容斥以及原真正全纯 \(\mathcal X\le1\)；可用原 \(H\) 帽，也可用已审核的第一数字 \(H_1\) dyad。要付 \(b=0\)、\((b,rs)>1\)、\((A,b)\ge A^\delta\)、和 \(0<|b|\mu_0\le A^{1-\delta}\)（任意固定 \(\delta>0\)）。其它 \(b\) 位置不在本段结论，中阶/零 h 分解也不由本段推出。

## 1. 真符号与共同帽

沿 [精确载体](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/e2be4290)，用
\[
 B=\epsilon a+gb>0,\quad J=\epsilon\mu+g j_0,\quad
 Bj_0+\epsilon b\mu=-A,\quad bJ+\epsilon aj_0=-A,\quad BJ=a\mu-Ag.
\tag{1}
\]
\(I_r:\ r\mid Jh-a\)，\(I_s:\ s\mid h\mu-B\)。在这一同一余件只对两中性位打开符号：
\[
 E_{r'}=\mathbf1_{r'\mid a}-1/(r'+1),\qquad
 E_t=\mathbf1_{t\mid B}-1/(t+1).
\]
绝不在被动支上重新补 \((B,Q_1)=1\) 或 \(a/r'\in\mathbb Z\)。固定 r′ active 时 \(a=r'\lambda\) 且 \(r'\nmid b\)（由 (1) 及 \(r'\nmid A\)）；被动时 \(\lambda=a/r'\) 是原 smooth Fourier 参数，对整数 a 不加除法门。真实小 D、单位指示、其它有界系数在**绝对计数**中可放宽，至多余一个真 \(D\mid A\) 的除数级求和。

B 的真实 smooth dyad 为 \(B\asymp B_0\)，\(\mu_0\asymp B_0S^2/Y\)，\(B_*=\sqrt{AY/K}\)，统一 \(\mathcal X\asymp\sqrt{AKY}/(S^2B_0)\)。沿 [原几何正常化](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0a47b0d4)，\(\mathcal X\le1\) 时各 Fourier 项绝对外尺度 \(\sqrt{KY/A}\mathcal X^2\)。原完全平滑的 \(\lambda,\mu\) 尾先在固定多项式高度下按任意阶支走，故用可带任意小幂的 \(|\lambda|\lesssim_*\lambda_0\), \(|\mu|\lesssim_*\mu_0\)。真实 \(K\lesssim_* gP_o\) 给
\[
 |b|\lesssim_* B_*/\mathcal X,\qquad |b|\mu_0\lesssim_* A/\mathcal X^2,\qquad
 B_0\gtrsim_* A^{.584400}/\mathcal X .
\tag{2}
\]
各 r/s/r′ 比例只在 S 的常数倍内，可以先固定一个真实 \(B_0\) 档而用共同上端。真正顶带同一个角检查给 \(SB_*^{3/2}\lesssim_*A^{1-.008301}\)。逐 h 真实范围是 \(h\ne0,\ (h,rr'st)=1\)，Schwartz 宽 \(R_1\asymp S^2/H_1\)；原 H 时 \(R_1=R\)，较短帽要保留相对 \(H_1/H\) 尺度，故 \((H_1/H)R_1\asymp R\)。这里不调用需要 \(R_1<S\) 的结论。对于比较 (1) 的物理预算，\(R A\sqrt{KY/A}\) 是同上原 \(N^2S^4\) 的允许外尺度（实际再乘 \(\ll_*zK/(FS^2)\)）。

当 \(t\) active，固定非零 B 的真 \(t\mid B\) 只有除数级；被动则 \(\sum_{t\sim S}(t+1)^{-1}\ll1\)。若两 r/s 载体均非零，固定 \(b,g,a,j_0,h\) 时真 r,s 可分别从两整数的质因子读取，至多除数级；不额外乘 \(S^2\)。处理零载体见 §3。

## 2. 统一的 a,j 双曲线计数及三个异常范围

在 \(0<|b|\asymp U\)，固定 g、r′ 和其 active/passive 身份。若取 B 的区间子块长 \(L_B\)，active 时 \(\lambda=a/r'\) 在一个长 \(L_a\ll L_B/S\) 的区间；被动则整数 a 的区间长 \(O(L_B)\)。在任意 \(j_0\) 区间长度 \(L_j\) 中，用 \(\epsilon a j_0\equiv-A\bmod |b|\)。active 的 a 替换只额外乘真正单位 r′。设 \(d_1=(a,b)\)（active 时等于 \((\lambda,b)\)），\(d_2=(A/d_1,b/d_1)\)，则 \(D_b=d_1d_2=(A,b)\) 严格成立；\(d_i\mid A\)。将第一变量除 \(d_1\)、\(j_0\) 除 \(d_2\)，余模 \(|b|/D_b\) 为真单位双曲线。区间除约后计数
\[
 \ll_*\frac{(L_a+d_1)(L_j+d_2)}{U}
             +\sqrt{U/D_b}.
\tag{3}
\]
完整周期先各自按余模切开，一边完整周期中单位双曲线为置换，故主上界 \((\text{长}+1)(\text{长}+1)/(\text{模})\)。剩余两个不完整区间用有限 Fourier 完备化：零频为通常 \(\varphi(q)\) 主项；非零至少一腿可用 \(\sum_{0<|k|\le q/2}q\sqrt{(k,q)}/|k|\ll_*q\) 和另一腿 \(O(q\log(2q))\) 的 Fourier \(\ell^1\)。单位双曲线的含 prime powers Weil 界遂给 \(\sqrt q\)；\(q=1\) 直接计。式 (3) 对任意 B/a 子区间中心有效。

固定 \(D_b\) 只需 \(\ll U/D_b\) 个 b（若非空则 \(D_b\le2U\)，所以端点也被吸收），对 (3) 与其固定 \(d_1,d_2\) 除数列求和，得
\[
 O_*\big(L_aL_j/D_b+L_a+L_j+1+U^{3/2}/D_b^{3/2}\big).
\tag{4}
\]
注意 \(d_1d_2\) 始终是同一个真实 \(D_b\)，不把 gcd 缩模误作少掉总密度。再对真 r′ 合计：active 有 \(O(S)\) 种、每个 \(L_a\ll L_B/S\)；passive 虽 \(L_a\ll L_B\)，其 \((r'+1)^{-1}\) 求和只有 \(O(1)\)。两种一并由主项 \(L_B L_j/D_b\) 与误差 \(L_B+S L_j+S+S U^{3/2}/D_b^{3/2}\) 控。这就是在 r′ 指示被移除后仍保留正确原列的比较。

* **\(D_b=(A,b)\ge A^\delta\)。** 取 \(L_B\asymp B_0,\ L_j\ll (A+U\mu_0)/B_0=:J'_0\)。两非零载体先各作除数计，余 \(\sum_h\ll_* R_1\)。在 (4) 中真主项乘 \(\mathcal X^2/A\) 后 \(\ll_*D_b^{-1}\)，Weil 余项由 (2) 乘 \(D_b^{-3/2}\) 后更小；\(B_0,SJ'_0,S\) 项乘 \(\mathcal X^2/A\) 均远负（\(B_0\mathcal X^2\lesssim_* B_*(K/S^2)\mathcal X\lesssim_*A^{.589317}\)，\(\mathcal X^2 J'_0\lesssim_* A/B_0\)）。\(D_b\) 只取 A 的除数。这里无 \((A,b)=1\) 条件。
* **\(0<U\mu_0\lesssim A^{1-\delta}\)。** 段内设 \(\rho=U\mu_0/A\). 用长度 \(O(\rho B_0)\) 的 \(O(1/\rho)\) 个 B 子区间。由 \(j_0=-A/B-\epsilon b\mu/B\)，每个子区间的 \(j_0\) 真范围长 \(O(U\mu_0/B_0)\)，即使小于 1 也保留 (4) 线性和常数。用 (4) 不取 \(D_b\) 节省，全部子区间的界是
\[
 O_*\left(U\mu_0+B_0+SA/B_0+S/\rho+S U^{3/2}/\rho\right).
\]
前项乘 \(\mathcal X^2/A\) 省 \(A^{-\delta+o(1)}\)；\(S/\rho\) 得 \(\mathcal X^2 S/(U\mu_0)\ll A^{-c}\)（\(U\ge1,\ \mu_0\asymp B_0p/Y\) 的顶带下端远大于 S）。末项 \(U^{3/2}/\rho=\sqrt\rho(A/\mu_0)^{3/2}\)：真实 \(A/\mu_0\asymp B_*\mathcal X\)（常数比见 \(p,S^2,Q_1\)），所以仍由 \(SB_*^{3/2}\) 的固定余量付款。这正处理移动的 j 中心，不是把全窗 j 当窄。
* **\((b,rs)>1\)，载体均非零。** 两可能共享作有限并集。若真 \(r\mid b\)，先从固定 b 的除数选择该 r；(1) 与 \(r\nmid A\) 强制 \(a\) 为 r 单位，故 \(Jh\equiv a\bmod r\) 如有解就是 h 的一个类。若真 \(s\mid b\)，同一行列式强制 \(B\) 为 s 单位，故 \(h\mu\equiv B\bmod s\) 也为 h 的一个类。给定 \(b,g,a,j_0\) 后真 h 带 Schwartz 权的 AP 质量 \(\ll_*(1+R_1/S)\)，另一真素数仍用非零载体的除数计。两共享相交也在这个非负界内。再用 (4) 取整 B 窗、\(L_j=J'_0\)，不假定 \((A,b)=1\)。乘 \(\mathcal X^2\) 后其统一几何计数至多 \(O_*(A(1+R_1/S))\)。与普通 h 数量 R 相比，保留原 \(H_1/H\) 后，严格省 \((H_1/H)(1+R_1/S)/R\ll_*R^{-1}+S^{-1}\)。这次节省来自 h 的真实 AP，不是从 b 的 prime 密度多扣了一次。

其中 \(\mu_0=B_0p/Y\) 的最小指数可粗取 .43：\(\mu_0\asymp\sqrt{AK/Y}/\mathcal X\)；\(K\gtrsim_*A^{.028000-.003200}S^2,\ Y\lesssim_*A^{.003200}S^4/H\) 即给固定下端。以上误差估计使用同一原 g 的 \(\sum1/g\ll_*1\) 和真实 \(|h|\) 数量，不另重加一个 r′、t 或 Jacobian。

## 3. 两个真正人工零载体和 b=0

下列也是**同一个** \(I_r I_s E_{r'}E_t\) 真人几何余件，而不是只在 full four-active 图说明不相交。由 (1) 有精确
\[
 J(h\mu-B)=(Jh-a)\mu+Ag .
\tag{5}
\]
所以两载体不可同时为零。

若 \(h\mu=B\)，则 \(\mu\mid A,\ \mu\ne0,\ B=h\mu\)，且 \(b=-\epsilon(A/\mu+h j_0)\)。真 \(t\mid B\) 由于 \(t\nmid h,A\) 不可能，故只留下 t 被动均值。r 从 (5) 的非零 \(Jh-a\) 取除数；s 可有 \(O(S)\) 种。若 r′ active，则依赖 \(a\ne0\) 取除数，此非零是严格的：若 \(a=0\)，在 \(I_r\) 与 h 单位下 \(r\mid J\)，但 \(BJ=-Ag\) 和 \(r\nmid Ag\) 矛盾。若 r′ passive 则直接合 \(1/(r'+1)\)。固定 g,h,\(\mu\mid A\)，\(b\asymp U\) 在步 \(|h|\) 的一个 AP，给 \(O(U/|h|+1)\) 个；每个 b 确定 \(j_0,B,a,J\)。

若 \(Jh=a\)，则 \(J\mid A,\ J\ne0,\ b=-A/J-\epsilon h j_0,\ a=hJ\)。故在 \(r'\nmid h,A\) 时 r′ active 不可能，只留其被动均值。s 从 \(h\mu-B=Ag/J\ne0\) 选除数，r 自由 \(O(S)\)；t 若 active 从非零 B 取除数，否则照被动。固定 g,h,\(J\mid A\) 同样的 b AP，每个 b 确定余变量。

两支总计（原 g 权后）\(\ll_* S(U+R_1)\)，因为真实 \(\sum_{h\ne0} w_h/|h|\ll_*1\)；只用除数级 \(\mu,J\mid A\)。乘 \(\mathcal X^2(H_1/H)/(AR)\) 后分别由 (2) 和 \((H_1/H)R_1\asymp R\) 给远负。即使所估的 b 子族再叠 AP，不在两个自由素数上假定随机或独立。

若人工 \(b=0\)，则 \(\epsilon a j_0=-A,\ B=\epsilon a>0\)，\(a,j_0\) 都只有真除数级，且 r′ active 与 t active **都**不可能（素数不除 A），两被动权只合调和和。固定 g,h 后，\(\mu\) 逐点计：非零两载体选真 r,s 各除数级；每个载体是非零斜率的 \(\mu\)-affine 式，零仅至多一个整数值，至多两例各允许一个 S 因子。合 \(\ll_*R_1(\mu_0+S)\)，再按同一外尺度给 \(\mathcal X^2(\mu_0+S)/A\ll A^{-c}\)。该张人工图无需假设 \((b,A)=1\)。

因此上述异常 b (及两零载体) 在原同一双中性余件可分别绝对支付；它们的并集只用有限绝对覆盖。其它普通真 \((A,b)\) 小而非平凡的图、一般 \(q_s>1\) 高 q，以及全局冻结命题均仍开。
端点核对：细 B 瓦片用半开实区间，给每个真正整数 B 唯一编号；若 (\rho B_0<1)，空瓦不造成额外项，余瓦仍有 (3) 的 +1 端点。(B_0\mathcal X^2/A\) 的严格上端是 (-q+\sigma+.001600\le-.410683)；(\log_A\mu_0\ge .4371935-o(1))（\(\mathcal X\le1\)），故 (S/\mu_0\) 远负。检查脚本覆盖真复合 gcd 约化、两个人工零载体、(b=0) 及亚整数瓦片。

[Exact gcd, zero carriers, endpoint tiles and corner audit](check_478_native_holo_common_b_exceptional_b.py).
