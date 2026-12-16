# 四互异右素数全提升二次：一条可付的对偶素因子支

在 [固定非零提升全模数平均](2026-12-16-first-box-physical-schatten-nonzero-lift-aggregate.md)
的单角式之后，现一次保留**完整整数**的两提升 \(d,e\)：
不是把固定 \(d\) 的上界相加。这里只估计四互异右素数加性二次展开
中的对偶支 \(p'\mid k\)，相对 \(C^2(SH)^2\) 有固定幂节省。
它不是全体四素数协方差、原线性配对或八素数 D8 的界。

## 1. 保留三个完整提升的双对偶式

仍取原 \(\mathcal R_G\) 层已负幂支付后的高帽
\(\Phi_v(z)=\psi_v(z)(1-\rho(Hz/H_0))\)，\(H_0=H A^{-.0027}\)。
令 \(G_v(t)=\widehat\Phi_v(-t)\)，故
\[
 T_v(c,X)=H\sum_{h_v\equiv X\bar v(c)}G_v(Hh_v/c).
\]
用 \(D=pq,\ D'=p'q'\)，\(M=p q q'\)。以下先展开放大后的
**完整物理** \(\sum_c w(c/C)\sum_{X\bmod c}|U_c(X)|^2\)，
\(w\) 是共同正 Schwartz 截断；原目标的物理 \(X=0\) 必须在成式后
另精确扣除，不能以加性频率零桶代替。固定四枚互异右素数，
要求 \(c\) 与四枚互素。对于二角各自的完整整数提升
\(p h_p-qh_q=cd,\ p'h_{p'}-q'h_{q'}=ce\)，如固定提升表但不截 \(d,e\)，
第一次 Poisson
\[
 \frac Hq\sum_n W_d\!\left(\frac n{Hq}\right)
       e_c(nX\bar D)e_q(nd\bar p),\qquad
 W_d(s)=\int G_p(t)\overline{G_q((p/q)t-Hd/q)}\,e(-st)\,dt .
\]
在 \(nD'-n'D=ca\) 后，按 \(n\bmod D\) 再 Poisson，频率记 \(h\)，
写
\[
 \Omega_{h,d,e}(w_1)=\int W_d(s)\,
 \overline{W'_e((p'/p)s-w_1)}\,e(-hH s/p)\,ds .
\]
三局部 \(R=(h,h+d,e)\) 由 CRT 取在 \(p,q,q'\)；不要求
\(R\) 为单位。因 \(a\) 用尺度 \(A_1=HM/c\)，选 \(\nu\) 的符号使
\[
 \sum_a \Omega_{h,d,e}(a/A_1)\,e_M(caR\bar p')
    = A_1\sum_{\nu\equiv cR\bar p'(M)}
                 \widehat\Omega_{h,d,e}(-H\nu/c).
\]
物理 X 完成外因 \(c H^2/(q q')\)，再乘 \(H/p\) 与 \(A_1\) 正好 \(H^4\)。
此处所有尺度的 \(\Phi_v\) 作为**一个**高帽，不逐个尺度截 \(h,d,e\)。

扩大 \(c\) 是在非负完整和上，分解时同样保留 \(c\) 与右素数互素。
\(C\ll S^2\) 故包含排除的有效支只有 \(\epsilon=1,p,q,p',q'\)。
令 \(g=(\epsilon,M)\), \(\epsilon_1=\epsilon/g\)，\(c=\epsilon c_0,\ \nu=g\nu_0\)。
在二维格 \(\nu_0\equiv c_0\epsilon_1 R\bar p'\pmod{M/g}\) Poisson。
先积分 \(\nu_0\)，得 \(\Omega_{h,d,e}(k c/(H M))\)
与 \(c/(Hg)\) 的积分因子（格指数 \(1/(M/g)\) 抵消 \(g\)），剩下对 \(c\) 光滑积分；
也可用第 [固定提升式](2026-12-16-first-box-physical-schatten-nonzero-lift-aggregate.md) 的
标准双对偶尺度 \(k\ll A^\varepsilon HM/C\)（对任意支 \(k\) 的尺度相同）。
将 \(W_d,W'_e\) 的实变换展开，利用积分 \(s\) 的 Fourier 配对
强制 \(t=(p'/p)t'-Hh/p\)。因此三个腿分别为
\[
 G_p\!\left(\frac{p't'-Hh}{p}\right),\qquad
 \overline{G_q\!\left(\frac{p't'-H(h+d)}q\right)},\qquad
 G_{q'}\!\left(\frac{p't'-H e}{q'}\right),
\]
另一因子为 \(\overline{G_{p'}(t')}\)；余实相位在
\(\epsilon=1,p'\) 两支统一为 \(e(-c[X/p'+k t'/H]/M)\)，
其中 \(X=p'j/\epsilon\)，\(j\) 是 \(c\) 对偶整数（符号与上式一致）。
有效尺度下 \(k\) 约 \(Y=H S^2/N\)，\(X\) 区间长
\(X_0=S^3/N\) 且中心 \(-k p't'/H\)。

三个短提升变量应改为**完整** \(\ell=(h,h+d,e)\)。
若某个 \(\epsilon\mid M\) 去掉一条局部 congruence，对应 \(\ell\) 自由，
其完整和为零：\(\sum_\ell G_v((p't'-H\ell)/v)\)
的 Fourier 侧仅 \(a\) 为 \(v\) 的倍数，非零倍数出紧帽，\(a=0\) 因
\(\Phi_v(0)=0\) 为零。若 \(v\mid k\)，局部 congruence 不可行或也自由，
同样消去。这一步在截轮廓前，不能在 \(\ell\) 单独取绝对。
在余下 \(\epsilon=1,p'\) 和 \(k\) 为 \(M\) 单位时，三个局部锁
\(X+\ell k\equiv0\bmod v\) 分别 Poisson 精确给 \(H^{-1}\) 倍
\[
 Z_v^\tau(k,X)=\sum_a \Phi_v(a/H)
                   e_v(a X\bar k)\, e(a S\tau/(Hv)),\qquad
                         \tau=p't'/S .
\]
共轭腿仍取共轭。对一般 \(k\) 以 \(v\mid k\) 时为 0 延伸。
因此三次 \(H^{-1}\) 吸掉余下 \(H^3\) 因子，得到在实 \(t'\) 积分前的表
\[
 \frac{1}{M}\sum_{k,X}
 \left(\mathbf1_{p'\mid X}-\frac1{p'}\right)
       Z_p^\tau(k,X)\overline{Z_q^\tau(k,X)}Z_{q'}^\tau(k,X)
       \overline{G_{p'}(t')}
       \int c w(c/C)e\!\left(-\tfrac cM(\tfrac X{p'}+\tfrac{k t'}H)\right)dc .
                                                               \tag{1}
\]
这只对应固定四互异组的**完整物理**二次展开。
\(k=0\) 时没有可行且非零的局部腿。上面的 Poisson 转换可先有限 Schwartz
截尾再极限；\(d,e,h\) 仍在脱开 \(\ell\) 前完整。\(k\) 长度可从
\(\Omega_h(kc/(HM))\) 的紧支取到 \(O(Y)\)；
若不取紧支则用任意幂尾。

在 (1) 中按四个右角色统一独立染四个颜色，每角色固定不同颜色；取同一染色内的
有号和再取期望乘 \(4^4\) 精确恢复互异列。三表求和只在固定染色的各个支集内
因式分解，因此未去掉任何带符号的右素数互异掩码。原帽及原共同系数始终保留；
辅助权只是合法的颜色、实模式和投影，不是在不同物理位置改帽。

具体把 \(m_0=M/S^3\)（在固定正紧区间）与
\(v_0=(X+kS\tau/H)/X_0\) 分开，\(X_0=S^3/N\)。
实积分与 \(M^{-1}\) 之积恰为
\[
   (C^2/S^3)\,m_0^{-1}\,
       \widehat{(t w(t))}\big((S/p')\,v_0/m_0\big).
\]
在 \(\log m_0\) 乘共同紧截断并 Fourier 反演；各固定阶导数有对 \(v_0\)
任意阶 Schwartz 衰减（\(p'/S\) 在固定正紧区间），故系数有一致
\((1+|\xi|)^{-B}(1+|v_0|)^{-L}\) 包络。每个模式
\(m_0^{i\xi}=(p/S)^{i\xi}(q/S)^{i\xi}(q'/S)^{i\xi}\)
进三表，仍在共同模式内**先取三表各自有号和**，后施行绝对矩界。
这不是在逐右素数项取绝对、丢掉三腿中心；\(p'\) 先固定只对它使用
本节相应的短尺度计数。
 
## 2. \(p'\mid k\) 的两支

下文只限制 \(p'\mid k\) 在**合成后**的 (1)。
对于斜率 \(X=m k\)（\(m\in\mathbb Z\)），此支允许所有 \(m\)，
包括前一个 \(\mathbf1_{p'\mid X}\) 和后一个 \(-1/p'\)。
设 \(\widetilde t=t'+H m/p'\)。三腿与实积分相位的 \(m\)
全部消去：相位仅 \(k\widetilde t/H\)，三腿仅留 \(p'\widetilde t/H\)；
剩余 \(\overline{G_{p'}(\widetilde t-Hm/p')}\) 的完整 \(m\)-和
精确为零，如上 \(\Phi_{p'}(0)=0\)。
故本支不含整斜率（包括 \(X=0\)）；没有把它们当成逐项小量。
物理 \(X=0\) 的上游标量另行扣回，不属于这个零和支。

在非整斜率，置 \(k=p'\kappa\)，\(|\kappa|\lesssim H S/N\)。
实积分强衰减于
\(|X+kS\tau/H|/X_0\)；变量 \(\tau\) 变换后
\(\sup_{p'} |G_{p'}(S\tau/p')|\) 的 \(L^1\) 一致有限（一窄一宽
Schwartz 包络，宽者振幅为 \(H_0/H\)）。
在 \(\tau\) 固定时取 shear 坐标 \((\kappa,\,X+\kappa p' S\tau/H)\)
或 \(X=p'j\) 时的 \((\kappa,j+\kappa S\tau/H)\)，
面积不变；#572 容许该实行列式 1 形变。
共同 \(p/S,q/S,q'/S\) 的光滑比率可 Fourier 分离，
外因 \(\ll C^2/S^3\)；制导腿只有统一相位
\(e(a S\tau/(H v))\)，故能量 \(\lesssim H\) 与 \(\tau\) 无关。
点态 \(\sum_v |Z_v^\tau|\lesssim S\) 用两尺度 Poisson：
每槽从移后整数窗口 \(b\) 数 \(v\mid X-bk\)，
在非整斜率总非零，窗口实际宽 \(S/L\)，每尺度幅度 \(L\)。

* **\(X=p'j\) 主支。** \(j+\kappa S\tau/H\) 宽
  \(J=S^2/N\)。取 \(g=(\kappa,j)\)，约分到本原 \(\kappa_0,j_0\)。
  对 p 的 inverse 互反，
  \[
     e_v(a j_0\bar\kappa_0)e(a S\tau/(Hv))
        =e\!\left(\frac a{\kappa_0}
                [-j_0\bar v+(j_0+\kappa_0 S\tau/H)/v]\right).
  \]
  若 \(g\gg A^\varepsilon (H/H_0) S/N\)（计入实积分 Schwartz 壳的
  固定伸缩），括号的实移项 \(<1/2\)，
  且 \(\kappa_0\ll H_0 A^{-\varepsilon}\)。
  非整斜率给 \(|\kappa_0|>1\)，本原使 \(-j_0\bar v\) 不为零类；
  各腿 Poisson 遂超小。余 \(g\) 个数
  \(\lesssim (H/H_0)S/N\)（小幂容许）。
  给定 \(g,p'\)，本原盒面积 \(\lesssim (HS/N)(S²/N)\ll S²\)，
  #572 m=1 给各腿二次 \(\lesssim S^3H\)；乘第三腿点态 \(S\)
  给三次 \(\lesssim S^4H\)。
  合计 \(O(S)\) 个 \(p'\)，乘 \(C^2/S^3\)，得
  \(\lesssim (H/H_0)N S^5H\)。
* **\(-1/p'\) 支。** \(X\) 不限为 \(p'\) 倍数。
  固定 \(p'\) 在 \(v\) 模下可把 \(\bar p'\) 乘到局部斜率，
  局部能量不变。约 \(g=(\kappa,X)\) 时另丢去 \(v\mid g\)，仍本原。
  未约形变面积 \(\mathfrak A=(HS/N)(S^3/N)=H S^4/N^2\)。
  \(g\sim B\) 时用 #572 的 m=1,2，对三表作 \(L^2\) 与 \(L^4,L^4\)
  Cauchy。在 \(\mathfrak A/B^2\ge S^2\) 时，单 gcd 界
  \(\lesssim (\sqrt{\mathfrak A}/B) S^2 (SH)^{3/2}\)，合计 \(O(B)\) 个 gcd。
  反之用一表点态 \(S\) 与 m=1，并有 \(B\lesssim HS/N\)，
  得 \( \lesssim B S^4H\le \sqrt{\mathfrak A}S^2 (SH)^{3/2}\)。
  乘 \(\sum_{p'}1/p'\lesssim1\) 和 \(C^2/S^3\)，得 \(N S^{9/2}H^2\)。

据此 \(p'\mid k\) 两支均相对 \(C^2(SH)^2\) 有固定幂，
比率分别 \(\lesssim S/(N H_0)\) 和 \(S^{1/2}/N\)，最坏指数
\(-.1396\)。\(p'\nmid k\) 的 \(p'\mid X\) 支没有类似减去大多数 gcd 的
机制；真正正负波动还是开放。尤其本注没将物理 \(X=0\) 标量
与 \(p'\nmid k\) 的整数斜率别名相比，未给全四异展开上界，
更不涉及八素数 D8。


有限核查 `check_first_box_physical_nonzero_lift_triple_divisible.py` 核双对偶局部锁、整斜率实相位和两个精确指数。
