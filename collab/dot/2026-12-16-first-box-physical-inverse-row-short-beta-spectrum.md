# 顶部真倒数行：右双谱在 β 上的窄剩余类块

沿 [长代表真行](2026-12-16-first-box-physical-inverse-row-ramanujan-long-rep.md)、
[剪切射影 m1](2026-12-16-first-box-physical-inverse-row-angular-m1.md)。
这里支付真实四表积的一项**窄 β-谱投影**：
至少一边右素数对的有理谱在 \(\beta\) 上留不超过 \(A^{.115}\)
个任选单位或非单位剩余类；同一组可随 β 选，不随 \(u\) 或 α 选。
不是任意频率掩码，未付整个稠密低 k 余项或 D8。

取同一顶部 \(D\asymp H S^2,k\asymp1,X\asymp NSV,\ \beta\asymp S,\ V=S/H\)。
\(u\asymp N\) 真素数，\((u,\beta)=1,\ u\nmid A g n k\)；
旧 thin-β 单独支付 \(u\mid\beta\)。负 β 变号即可。
同权 \(R_u,F_u,P_\nu\) 及实际左锁同上一注，令 \(\rho_L=P/N\)。
以下一切估计先保留各角真系数和右单位 \(p\nmid u\beta\)。
四色有号四异直接以互斥色分组、固定次颜色期望恢复；对两表的
平方也可用互斥两色处理有 \(p\ne q\) 的原对表。
有理标签共用次数有界，任意实际模式和帽的完整 tails 原样支付。

## 1. 物理周期表、窄投影及精确中心

对 \(c=u\beta\) 的完整物理剩余类 x，取两个不同色的配对逆元表
\[
 Z_{12}(c,x)=\sum_{\xi=a/p\pm a'/q} b_\xi\,e_c(x\,\xi).
\]
取符号按原每角共轭；
\(\xi=B/Q,\ Q=pq,\ B=a q\pm a'p\ne0,\ (B,Q)=1\)。
\(e_c(x\,\xi)\) 指 \(e_c(x B\bar Q)\)；\(p,q\) 不整除 c。
设 \(\Omega_\beta\subset\mathbb Z/\beta\) 与 \(u,x\) 无关，
\(M_\beta=\#\Omega_\beta\le M\)。
记 \(Z_{12}^\Omega\) 为原有理标签只留 \(\xi\bmod\beta\in\Omega_\beta\)。
若 x 的 CRT 坐标为 \(x_u,y\)，这是对 \(y\) 的加性 Fourier
投影（实际频率 \(\bar u\,(\xi\bmod\beta)\)）。
\[
 W_{\beta,R}^\Omega=
 \sum_{u}\sum_{x\bmod u\beta} R_u(x_u)|Z_{12}^\Omega(c,x)|^2,
 \qquad
 W_{\beta,0}^\Omega=
 \sum_{u}\sum_{\substack{x\bmod u\beta\\u\nmid x}}
                                      |Z_{12}^\Omega(c,x)|^2.
\]
此处 y 在**非负平方**已扩大到整个整数模 β；仍保留 \(x_u\ne0\)。

对 \(\gamma\in\Omega_\beta\) 选真实整数代表。记
\[
        \nu=(B-\gamma Q)/\beta,\qquad
 T_{u,\gamma}(v)=\sum_{\xi\bmod\beta=\gamma}
                          b_\xi e_u(v\,\nu\bar Q).
\]
\(e_u(v\,\gamma\bar\beta)\) 每块共同相位在平方中抵消，
故 beta-Parseval 给
\[
  W_{\beta,R}^\Omega=\beta\sum_{u,\gamma}\sum_{v\bmod u}
                                   R_u(v)|T_{u,\gamma}(v)|^2 .
\]
用 \(f_u(v)=R_u(v)-1_{v\ne0}P_\nu/(u-1)\)，
\(\Psi_u(t)=\sum_v f_u(v)e_u(v t)\)。
对每 \(u,\gamma\) 定义有限斜率
\[
     J_{u,\gamma}(t)=
       \sum_{\xi'\bmod\beta=\gamma}\overline b_{\xi'}
                        \Psi_u(t-\nu'\overline{Q'}).
\]
在无穷远补零；因 \(f_u(0)=0\)，这些是完整投影线的真正零均值。
中心准确等于
\[
      \beta\sum_{\gamma}\sum_{\xi\bmod\beta=\gamma} b_\xi
                             \sum_u J_{u,\gamma}(\nu\bar Q).
                                                                  \tag{1}
\]
关键不逐 \(\xi'\) 取绝对。固定 u,γ 的有限 Parseval
\[
 E_u(J_{u,\gamma})=\frac{u}{u+1}
                   \sum_{v\bmod u}|f_u(v)|^2 |T_{u,\gamma}(v)|^2.
\]
真短 \(\ell\) 逐单位 v 至多一像，\(R_u(v)\ll1\)，所以
\[
 \sum_{u,\gamma}E_u(J_{u,\gamma})
    \lesssim \beta^{-1}\bigl(W_{\beta,R}^\Omega
                             +\rho_L^2 W_{\beta,0}^\Omega\bigr).   \tag{2}
\]
因 \(f_u(0)=0\)，后一主项不补进去原完整物理零类。

## 2. 右计数、剪切及 Young 回收

每 γ，\((Q,\nu)\) 本原，且共同比例内
\(Q\asymp S^2,\ |\nu+(\gamma/\beta)Q|\ll H\)。
右有限系数 \(\ell^\infty\ll1\)（有理谱唯一回收 \(a,a'\)、
及至多两个右素数顺序）。固定 p,a，按
\(\beta\mid (a-\gamma p)q\pm a'p\)；
\(d=(a-\gamma p,\beta)\) 必整除非零 \(a'\)，
其 \(O(H/d)\) 个值各固定 q 模 \(\beta/d\) 余类，窗口至多 \(O(d)\) 个。
故右 \(\ell^2\lesssim\sqrt S H\)，一致于任意 γ。
同上注在 \((Q,\nu)\) 作共同 SL2 剪切及各向缩放，
射影面积 \(O(S^2H)\gg N^2\)；#567 给每 γ 左 \(\ell^2
\lesssim S\sqrt H(\sum_u E_u(J_{u,\gamma}))^{1/2}\)。
在 (1) 对每块 Cauchy，再按 γ Cauchy，结合 (2)，得
\[
  |\mathrm{center}|\lesssim
      \sqrt{\beta M_\beta}\, S^{3/2} H^{3/2}
        (W_{\beta,R}^\Omega+\rho_L^2 W_{\beta,0}^\Omega)^{1/2}.
\]
真非负平方拆去主均值，其大小 \(\lesssim \rho_L W_{\beta,0}^\Omega\)。
Young 在**同一** \(W_{\beta,R}^\Omega\) 上吸收（不设上下界），故
\[
          W_{\beta,R}^\Omega
                \lesssim \rho_L W_{\beta,0}^\Omega
                               +\beta S^3 H^3 M_\beta .          \tag{3}
\]
本式也允许 \(R\) 换为 \(|F_u|\) 的上界：\(|F_u|\le R+\rho_L 1_{u\nmid v}\)。

## 3. 总归一与转回真正长窗

在 \(W_{\beta,0}^\Omega\) 上先保留完整 y，再以 beta-Parseval
加回其余谱（正扩）。仍 \(u\nmid x\) 因而 \(x\ne0\bmod c\)；
对 c 的 \(u,\beta\) 分解只有除数级重数。
#585 m=2 给
\(\sum_\beta W_{\beta,0}^\Omega\lesssim C^2(1+S/N)(SH)^2\)，
\(C=NS\)。于是不加权物理四次标尺 \(N^2 S^4H^2\) 中，
(3) 的两个相对成本
\[
                   \frac{P S}{N^2}\quad\text{和}\quad
                   \frac{M S H}{N^2}.                            \tag{4}
\]
首指数 \(q-2z\le-.0174\)；
\(M\le A^{.115}\) 时次指数 \( .115+\sigma+h-2z\le-.01198\)。
若两边都使用窄投影，则 \(M\le A^{.120}\) 时次指数也至多 \(-.00698\)。

原顶部真 \(\alpha\) 实窗用实际互反：
\(e_p(a\alpha\overline{u\beta})
=e_{u\beta}(-a\alpha\bar p)e(a\alpha/(u\beta p))\)。
在 \(\alpha/(u\beta V)\) 上共同 Fourier 分离最后一项，
原每槽 \(aV/p=O(1)\)，可积包络一致。此操作
**不改变原配对标签的 \(\gamma=B/Q\bmod\beta\)**，
符号翻转则对应把 \(\Omega_\beta\) 取负集。
实外权经原 log 模整理后取正共同包络，选真单位
\((\alpha,u\beta)=1\)，\(\alpha\) 每个物理类有 \(O(V)\) 个代表。
外双线性要估
\(\sum F_u(\alpha) Z_{12}^\Omega\overline{Z_{34}}\)
（四个角号依原卷积），以 \(|F_u|\le R+\rho_L1_{u\nmid\alpha}\)
作真正正 Cauchy。只在投影份的**非负平方**放去 y 单位以用 (3)。
未经投影的一边保留真实物理单位，用 #573 m=2 和
\(R+\rho_L\ll1\)，其归一上界为 1（因 \(S^3H/C^2\ll1\)）。
每边代表因子 O(V) 一致，原外 prefactor 对应顶部剩余 \(H^2/S\)。
故一边 \(M\le A^{.115}\) 时 (4) 开根，最大指数 \(-.00599\)
足够超过 \(2h-\sigma\le .005285\)。
若两边均窄，则两份均以 (4)，不需在其中一份保留 y 单位。
实模式的 \(\alpha\) 快尾使用原 dyadic 包络，固定次数导数的多项式由
足够高阶衰减付，不改变 \(\Omega_\beta\) 对 u 的独立性。

这个支付针对**显式线性投影替换**：
\(Z=Z^\Omega+Z^{\Omega^c}\) 后含任一窄谱份的有号积。
不是声称能直接在未拆的真实单位 y 方展开中强行 γ 等值；
也不准先把所有不同 β-残余分块为窄集并在其和上漏掉代价。
原 dense β 上仍有两边都在宽 \(\Omega_\beta^c\) 的实际签名记账，
未估此项、第一盒整体或 D8。


例如可取 \(\Omega_\beta\) 为所有既约导子 \(\beta/(\beta,\gamma)\le A^{.1149}\) 的剩余类。其个数至多 \(\sum_{d\mid\beta,\ d\le A^{.1149}}\varphi(d)\le A^{.1149+o(1)}\)，符合窄条件，零类也在此。例如这支付实际低 β 导子的投影腿，不是完成所有高导子间的协方差。

见[有限相位与中心 Parseval 核查](check_first_box_inverse_row_short_beta_spectrum.py)。
