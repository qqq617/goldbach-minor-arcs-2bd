# 顶部真正单位长窗：融合射影变换与短 u-斜率项

沿 [长代表](2026-12-16-first-box-physical-inverse-row-ramanujan-long-rep.md)、
[窄 β 谱](2026-12-16-first-box-physical-inverse-row-short-beta-spectrum.md) 和
[实际单位纵轴](2026-12-16-first-box-inverse-row-unit-y-ramanujan-divisor.md)。
在同一顶壳正 Cauchy 的共同含窗、或按上一注第 4 节精确周期化的
有号真单位积中，支付一边右素数对的 \(\xi\bmod u\) 只在至多
\(A^{.016}\) 个任选有限斜率里的实际项。集合可随 \(u,\beta\) 变，
**不得随 β 斜率、物理位置或另一对标签变**。
这是 u-spectrum，不是原窄 β-spectrum，不是完整 dense 估计或 D8。

## 1. 真单位 Fourier 与本原融合

仍取 \(u\asymp N\) 真素数、\(\beta\asymp S\)、\((u,\beta)=1\),
\(C=NS\)，真实同权 \(f_u(v)=R_u(v)-\rho_u1_{v\ne0}\)，
\(\rho_u=P_\nu/(u-1)\ll\rho=P/N\)。\(R_u\ge0\)，
\(\sum_v R_u(v)=P_\nu\ll P\) 且 \(R_u(v)\ll1\)，因为短 \(\ell\)
给互异模 u 单位。\(u\mid\beta\) 未进入此 CRT 式；仍按上游另支。
真符号和有界 \(k\) 约分同原长代表图。

固定原实模式、左右各一对互异素数 \(Z,Z'\)；
对子 \(\xi=B/Q=a/p\pm b/q\)，\(Q=pq\asymp S^2\)，
\(|B|\ll HS,\ (B,Q)=1,\ B\ne0\)。系数 \(b_\xi\ll1\)，
有序重数固定有界。可在四异项先互斥四色再取共同着色期望，
常数至多 \(4^4\)，不删展开后的相依互异门。定义
\(x=\operatorname{CRT}_{u,\beta}(v,y)\)，令
\[
 J_c(t,\gamma)=\frac1\beta
  \sum_{v\ne0}\sum_{y\bmod\beta}^{*}
     f_u(v)\overline{Z'(c,x)}
           e_u(v\bar\beta\,t)e_\beta(y\bar u\,\gamma),
                      \qquad c=u\beta .
\]
于 \(u\) 或 β 的每个素因子的非有限斜率上补零。
这里 \(e_\beta\) 的频率都是单位，故 β 的各素数幂
\(p^a\parallel\beta\) 上，\(a=1\) 在全射影线上的和为零
（无穷远补零）；\(a>1\) 在有限斜率的每一组最后级提升上和为零，
非有限提升上原来全零。\(u\) 上同样因 \(v\ne0\) 而零均值。
因此 \(J_c\) 是恰当的本原分量。
原纵轴真实取单位，这一点不能先丢掉再宣称 β 分量本原。

若 \(w_{u,\beta}\) 是提出精确共同主因子 \(V\) 后由原实模来的外权，
与右标签无关且有界，同一中心积准确是
\[
      \sum_\xi b_\xi\sum_{u,\beta}
             w_{u,\beta}\beta\,J_c(\xi\bmod u,\xi\bmod\beta).
                                                               \tag{1}
\]
右 \(p,q\nmid c\) 门保留：它已在 \(Z'\) 中，对外层 \(\xi\) 的
\(p,q\mid c\) 恰由在该素数处的非有限斜率补零（因 \((B,Q)=1\)）实现。
实互反模式不会改变外层 \(\xi\) 的单位斜率投影。实窗若需作有号
回换，仍用上一注第 4 节的共同 Poisson 周期化，
不是把 \(O(V)\) 个代表当有号等式。

## 2. 真 u-谱截取及两个完整空间的能量

取 \(\Omega_c\subset\mathbb F_u\)，\(\#\Omega_c\le M\ll u\)。
设 \(L_c=1_{t\in\Omega_c}J_c\)。这是 (1) 中一边真实右对
的谱投影；它完全不依赖 \(\gamma\)，故所有 β-条件均值仍为零。
记 \(E_c\) 为完整射影线的均匀平均平方，分母严格为
\((u+1)J_\beta\)，其中 \(J_\beta=\beta\prod_{p\mid\beta}(1+1/p)\)。
记 \(W_{c,R}=\sum_{v\ne0,y^*}R_u(v)|Z'(c,x)|^2\)；
\(W_{c,0}\) 去掉 \(R_u\)。固定 \(t\) 在 \(\gamma\) 完整加性
Parseval 后，再对同权 \(R_u\) 与 \(\rho_u\) 分别 Cauchy，得到
\[
 \sum_{\gamma\bmod\beta}|J_c(t,\gamma)|^2
     \lesssim \beta^{-1}\bigl(P_\nu W_{c,R}
                                       +\rho_u^2u\,W_{c,0}\bigr).
\]
从而
\[
       \beta^2 E_c(L_c)\lesssim M(\rho W_{c,R}+\rho^2 W_{c,0}).
                                                               \tag{2}
\]
这不是对任意 \(t,\gamma\)-联合掩码声称本原性。
无须用任何单位 Fourier 上的伪 Parseval。

把 \(L_c\) 写成真正本原 \(L_c-\mathscr M_c\) 和
u-主分量 \(\mathscr M_c(\gamma)=(u+1)^{-1}\sum_{t\in\Omega_c}J_c(t,\gamma)\)。
在 u 坐标将 \(\mathscr M_c\) 延为全射影常数，包括无穷远。
正交投影给 \(E_c(L_c-\mathscr M_c)\le E_c(L_c)\)。
而 \(\beta\)-本原 \(\mathscr M_c\) 精确有
\[
        E_\beta(\mathscr M_c)\le \frac{M}{u+1}E_c(L_c).           \tag{3}
\]
外 \(\xi\) 的分母真为右素数 \(p,q\asymp S>N\)，
因此 \(p,q\ne u\)；主分量搬到仅 β 水平后并未错误恢复某枚 \(u=p,q\)。
若 β 有右素因子，则仍由 β 非有限斜率零值排除。
同样也可作保零的余项分拆：在 \(\Omega_c\) 上保留 \(J_c\)，
在有限补集加常数
\(-\sum_{\Omega_c}J_c/(u-|\Omega_c|)\)，在无穷远为零；此项本原，
能量不超过 \(\frac{u}{u-|\Omega_c|}E_c(L_c)\)，减去后余项在
\(\Omega_c\) 上严格为零且仍本原。后一分拆是
**已付的带补偿替换**，不是把无补偿 \(L_c\) 强说成本原。

## 3. 原归一及实际已付项

外有理标签为本原方向 \((Q,B)\)，形状面积
\(\mathcal T^2\asymp S^3 H\ll C^2\)；
\(\sum_\xi |b_\xi|^2\lesssim(SH)^2\)。
对 u-本原部分在水平 \(c=u\beta\) 用
[571 式 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md)。
同一 \(c\) 的分解数是除数级，先合函数再用 Cauchy；
该结论允许不同素数幂，不假设 β 平方自由。
Cauchy 后得到
\[
       \lesssim SH\, C\left(\sum_{u,\beta}\beta^2E_c(L_c)\right)^{1/2}.
\]
对 u-主部分先在每个 β 上合 \(u\)；(3) 和 \(O(N)\) 份 Cauchy 给
\(\sum_\beta E_\beta(\sum_u w_{u,\beta}\beta\mathscr M_c)
 \lesssim M\sum_{u,\beta}\beta^2E_c(L_c)\)。
再对仅 β 水平使用 571，得同一界另乘
\(\sqrt{M(\mathcal T^2+S^2)/C^2}\ll1\)。
注意不把 \(\Omega_c\) 在这个过程中冻结为与 c 无关；
每张表各按其真实 \(\Omega_c\) 作正交分拆即可。

由 [573 式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)
在真正单位 \(x\bmod c\) 上的两表矩，
\(\sum_c W_{c,R},\sum_c W_{c,0}\lesssim C^2(SH)^2\)，
因 \(R_u\ll1\), \(S^3 H/C^2=SH/N^2\ll1\)。
结合 (2)，实签 (1) 的被投影项相对 \(C^2(SH)^2\)
至多 \(\sqrt{M\rho}\)。\(M\le A^{.016},\rho\le A^{-.02734}\)
给 \(-.00567\)，压过 \(.005285\)（联合端点余量更大）。
这次没有把其他 \(\gamma\) 的真单位 y 放开。

本注只证明完整真单位原同权的有号中心项，
以及所写的能量受控本原补偿。整张宽谱、
不同水平的有号协方差、D8 均仍未付。

[有限复验](check_first_box_inverse_row_short_u_spectrum.py)核对 88 个 CRT、局部本原/补偿以及能量算例，并验全部精确角点；解析大筛不是有限检验的结论。
