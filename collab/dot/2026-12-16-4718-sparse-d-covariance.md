# 47.18 独立商 Gram：短帽内的共同 d 相关

接[独立差商放大及其保号商 Gram](2026-12-16-4718-independent-quotient-gram.md)。下文支付原低频帽，给出真正可用的一点 d 投影、以及其整数奇异式的删项。未对一般非零整数行列式的共同加权相关取得逐 \(A\) 固定幂节省。

## 1. 在原非负方差中先切低频，而不是补进人工零元

在原真实样本（尚未放宽 r）写 \(c=ur,\ x=A g\bar d\bmod c\)，\(N,L_o,F=N/L_o,V,R,S=VR,H\) 如其稿，\(\mathcal D=N^2S^3\)。按 [528 §2–3](../codex/528-arbitrary-right-integers-and-a-continuous-four-slot-region.md)、[517 §3](../codex/517-a-right-prime-and-the-actual-projective-sample.md) 的实际样本计算，外位置数 \(\lesssim N^2S\)，且单位 \((c,x)\) 原像除数级：固定 c 后 u、r 从因子恢复，\(g/d\) 既约，两个候选之差清分母后的非零分子至多 \(O(NF)\ll c\)。在 47.18 的确切真样本里 \(d\) 与 c 互素，\(A\) 与 c 互素，且 \(g\ll F\) 小于其各素因子；因此不能把合成 r 的一般非单位支撑代入此步。采用 [573 式 (1)](../codex/573-even-moments-for-integer-denominators.md) 的 \(m=2\)（原任意整数内分母），因 \(S^3H\ll C^2,\ C=NS\)。

在一个共同模式内，对每个 \(\psi_s(a/H)\) 取固定光滑非负切帽 \(\eta\)（在 \([-1,1]\) 等于 1，在 \([-2,2]\) 外为 0），置 \(H_0=H A^{-1/200}\)，分成
\[
 \psi_s^{\rm lo}(a)=\psi_s(a/H)\eta(a/H_0),\qquad
 \psi_s^{\rm hi}(a)=\psi_s(a/H)(1-\eta(a/H_0)).
\]
各帽允许已有对数半范数，低帽按 \(a/H_0\) 重新归一，仍维持固定阶对数半范数。未加任何依赖模 \(c\) 的新 a 权。对任一 \(D=H,H_0\) 的表 \(T_D\)，原真实样本（带有界外权、放宽成非负计数）有
\[
 \sum_{\rm positions}|T_D(c,x)|^2
   \lesssim (N^2S)^{1/2}\big((C^2+S^3D)(S D)^2\big)^{1/2}
   \lesssim\mathcal D\,D/\sqrt S .
\]
\(T_H=T_{H_0}+T_{\rm hi}\)。两非负平方之差按
\(|\,|T_H|^2-|T_{\rm hi}|^2\,|\le 2|T_H T_{H_0}|+|T_{H_0}|^2\)
及 Cauchy 支付，相对上界 \((H/\sqrt S)A^{-.0025}\)，在外框最坏 \(-.0005055\)（远小于其余预算，须先取固定小幂）。各模式先提出统一包络，常数余量后再合计。此步不依赖另一条已扩外列的平方估计。

然后才重做独立商 Gram 的非负 r 放大、第一轮相关付款及共同帽切换。高帽等于两张原有标度的平滑帽之差，\(R\ll H_0\le H\ll V\)，故原共享因子点值包络不变。高帽**在 a=0 恒为零**，可以把 a 求和扩成全部整数并准确 Poisson，而无需人工补入零元再另估一个单帽。其任意固定阶 Fourier 衰减可用
\[
 |\widehat{\psi^{\rm hi}_s}(\xi)|\lesssim_D H(1+H_0|\xi|)^{-D}
\]
（Fourier 对 a 实变量）。短峰坐标从 \(d S/H\) 放为 \(d S/H_0\)，峰值仍 \(\lesssim H\)。等积限制二次矩重算：以 \(\mathcal V_0=S/H_0\) 作两个坐标的 aperture 并保留 \(K H^4\) 峰乘子，原 \(N^3S^2\mathcal V_0^2\) 和 \(N^3S\mathcal V_0^4\) 两类碰撞给相对上界
\[
 \frac{FN H^4}{S^2 H_0^2}+\frac{FN H^4}{S H_0^4};
\]
其余零因式项仍更小。比原 Gram 的两个端点分别加 .010 和 .020，得最大 \(-.012035,-.005620\)。原 \(u\mid n\) 带符号付款与 \(n=0\) 支付同样可按高帽拆成低/原两张用旧界；没有把高帽的尺度误说为 \(H_0\)。

## 2. 共享 d 的准确稀疏 incidence

沿该 Gram (2)–(4)，\(Q_1,Q_2\) 完全异质，\(j\ne0,\ (j,dQ_1Q_2)=1\)。写 \(\kappa_i=a_i t_i-a_i's_i,\ z_i=A\kappa_i\)，\(\nu_1=z_1 Q_2/Q_1,\ \nu_2=z_2 Q_1/Q_2\bmod d\)。保留未规范化的
\[
 K_d(-\nu_2/j,\nu_1/j)=\sum_{\rho\bmod d}^{*}
              e_d(-\nu_2\rho/j-\nu_1/(j\rho)).
\]
此处不能当成 \(K_d(1,-z_1z_2/j^2)\) 而忘记 \(d\mid\kappa_1,\kappa_2\) 的双零补偿：双零时未规范化值 \(d-1\)，后者为 \(-1\)。直接打开上式，无需给分子的 d-非单位另作约分。令 \(\lambda_i\equiv -A Q_{\rm other}\overline{dQ_i}\pmod j\) 为任一整数代表，\(B_i=(dQ_i\lambda_i+A Q_{\rm other})/j\in\mathbb Z\)。模 j 项与实互反项合为 \(e(\kappa_i B_i/(dQ_i))\)。取
\[
   P_i(x)=\sum_{a_i,a_i'}\beta_{\zeta_i}\,
                          e_{d Q_i}(\kappa_i(B_i+x Q_i)).
\]
此处第二列的原共轭系数归 \(\beta_{\zeta_2}\)，不误改外相位的正负。在共同模 d，
\[
 x_1=-\frac{A Q_2}{j Q_1\rho},\qquad x_2=-\frac{A Q_1\rho}{j Q_2}.
\]
故主 K 部分准确是 \(\sum_{x_1 x_2=A^2/j^2}P_1(x_1)P_2(x_2)\)，再减 \(\rho=1\) 的同一项（该项正是原 \(t/(t+j)\) 不能取 1）。这个式子包括双零修正，d 坐标不再额外减 \(1/d\)。原 Gram (2) 的 u-素数除数中心 \(\mathbf1_{u\mid j}-1/u\) 则始终保留。\(\gcd(j,d)>1\) 是另一条带符号 Ramanujan 分量，本稿不声称已删；\(j\) 与任何独有右质因子非单位，在全加性 k-Poisson 局部已严格为零。

对 \(P_i(x)\) 分别在高帽 a、a' 作 Poisson，共同的整数短代表
\[
 y_{i,s}\equiv B_i+x Q_i\pmod{d s_i},\qquad
 y_{i,t}\equiv B_i+x Q_i\pmod{d t_i},
 \qquad |y_{i,s}|,|y_{i,t}|\ll d S A^\epsilon/H_0 .
\]
每模只取一个居中代表，双峰幅度 \(O(H^2)\)。尾按足够多固定阶导数可逐多项式总量取任意幂小；只在中央支撑应用以下唯一性。短代表共同模 d，记该值 \(Y_i=B_i+xQ_i\bmod d\)。换成实际整数代表后，正匹配的条件为
\[
             jY_1Y_2\equiv A(Q_1Y_1+Q_2Y_2)\pmod d .
\]
若一 \(Y_i\) 为零，该式迫使另一也零，且精确对应被减掉的 \(\rho=1\) 类；所以幸存正项 \(Y_1,Y_2\) 都是单位。

对同一列 \((s_i,t_i)\)，若两个不同 \(x,x'\) 都有双峰，令
\(b_s=(y_{i,s}-y'_{i,s})/s_i,\ b_t=(y_{i,t}-y'_{i,t})/t_i\)。
除法为整数，因为两相位的整数分子相差 \((x-x')Q_i\)；取居中代表的回绕不改变整除。有 \(0<|b_s|,|b_t|\ll NA^\epsilon/H_0\)，且 \(s_i b_s-t_i b_t\) 为 d 的非零倍数（零则由互素性迫使短 \(b_s,b_t\) 零）；两个 b 非零又因模 d 见到 \(t_i(x-x'),s_i(x-x')\)。于是固定列的例外 d 至多 \((N/H_0)^2 A^\epsilon\) 个。固定 d 时例外列数 \(\lesssim S^2(N/H_0)^2/N\)（固定 t 和两 b，解 s 模 d，再至多 \(O(S/N)\) 个整区间提升）。\(N/H_0^2\ll1\) 有固定幂。故**非例外列对任意 \(\phi_i\)、任意实际外标签**只剩一个 x 或全无。这里不把这项稀疏性误作已知的 d 平均节省；例外集的原 Gram 仍另行估计。

## 3. 整数等式项已付，但一般稀疏相关仍开着

取两列的一个实际短代表 \(y_i=y_{i,s}\)（另一个伙伴仍保留）。可删除真正的整数等式
\[
                    j y_1y_2=A(Q_1 y_1+Q_2 y_2).
\]
事实上
\((j y_1-A Q_2)(j y_2-A Q_1)=A^2Q_1Q_2\)。
固定 \(Q_1,Q_2\)，因数两者只有除数级选择；\(j\) 又整除至少一个非零 \(M_1+A Q_2\) 或 \(M_2+A Q_1\)（若各为零则 \(y_i=0\)，不满足独有右素因子上的 \(j y_i\equiv A Q_{\rm other}\)）。所以 \(j,y_1,y_2\) 总共除数级。对另一实际伙伴 \(y_{i,t}\)，固定 \(j,Q_1,Q_2\) 后 \(j y_{i,t}\equiv A Q_{\rm other}\bmod t_i\) 给 \(O(N A^\epsilon/H_0)\) 个整区间值。若任一个伙伴不等于 \(y_i\)，它和 \(y_i\) 的非零差确定 d 是除数；两个都相等则至多 O(N) 个 d。由于 \((N/H_0)^2\ll N\)，计数总计 \(\lesssim N A^\epsilon\) 每积对。原 (2) 的中心权逐点 \(\lesssim A^\epsilon\)（\(u\) 为非零 j 的素数除数或均值背景），Poisson 前因子 \(K\) 不变，每热点积 \(\lesssim H^4\)。以约 \(S^4\) 个积对作绝对合计，相对 Gram 量纲 \(M N^2 S^6\) 的费用为 \(F H^4/(N S^2)\)，在放宽角点最大指数为 -.203521。

真正未解的是非零整数
\(j y_1y_2-A(Q_1 y_1+Q_2 y_2)\) 被 d 整除时，同一 j 上真实中心除数权、两个独有右列与 d-相关的混合符号平均。整数等式付款**不**付 \(d\mid j\) 的另一个分支，也不推出任意例外列可直接删。点值唯一性没有控制这个混合平均。

### 附：\(d\mid j\) 的同标签公式（不是独立付款）

维持 \((j,Q_1Q_2)=1\)。仍以模 \(dj\) 互反独有两因子（\((dj,Q_1Q_2)=1\) 不需 \(d\nmid j\)）。这次令
\[
 \lambda'_i\equiv-AQ_{\rm other}\overline{Q_i}\pmod{dj},\qquad
 B'_i=(Q_i\lambda'_i+A Q_{\rm other})/(dj).
\]
独有指数与实相位的 \(\kappa_i\) 系数合为 \(B'_i/Q_i\)。共同 d 分量按原式是
\(c_d(\nu_2-\nu_1)=\sum_{\rho\bmod d}^{*}e_d(\rho(\nu_2-\nu_1))\)，直接产生
\[
 x_1=-A Q_2\rho/Q_1,\qquad x_2=A Q_1\rho/Q_2 \pmod d .
\]
故仍在模 \(d s_i,d t_i\) 的相同两个短帽上，整数分子换成 \(d B'_i+x_i Q_i\)；共同 \(Y_i=x_i Q_i\bmod d\)，必须二者均为单位且 \(Q_1Y_1+Q_2Y_2=0\bmod d\)。恰是原同一 incidence 在 \(j\equiv0\pmod d\) 的形式。此支不再减 \(\rho=1\)，不同于 \(d\nmid j\) 的比值换元。它包含 \(\nu_i=0\) 而不作规范化。真正加权余项仍须同时处理两支，此附录只给标签保真的重写。

配套有限脚本 [check_4718_sparse_d_covariance.py](check_4718_sparse_d_covariance.py) 核 1,986 个精确共同 d 相位（其中 198 个 \(d\mid j\)），含两 \(\kappa_i\) 同时为零模 d，另核 3,750 个回绕短帽位置及所有端点。检查不证明解析平均。
