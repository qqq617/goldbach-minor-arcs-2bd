# 47.18：独立差商放大及其保号商 Gram

此为 [47.18 短对偶窗](2026-12-16-47-18-short-dual-lift.md) 的**独立充分目标**，不是原逆元行的再次删频。此稿不声称不同分母积的带符号相关有固定幂节省，也未闭原盒。记 \(N,L_o,F=N/L_o,V,R,S=VR,H\) 如原 34；以下取 \(\Lambda\asymp S\)，未用 \(.402\) 的长外窗。\(M=NS^2/\Lambda\asymp NS\)，\(\mathcal D=N^2S^3\)。

## 1. 放大顺序、原前因子和零项

沿原第一次方差，外标 \(u,d\) 为不同的真素数且 \((ud,A)=1\)，\(u-d=l g\)，小 g 已按既有界支付后只看一个 \(g\asymp G\ll F\) 倍区间；下文记 \(F\) 是上界，指数最坏为 \(G\asymp F\)。大右列先按既有方法在原未展开的平方上放至 \(r\) 的非负紧支光滑覆盖 \(r\asymp\Lambda\)，除去 \(d\mid r\)，两内列共享一个质因子的旧误差仍按短对偶窗 §1 支付。取
\[
 K_q(n,z)=\sum_{x\bmod q}^{*}e_q(n x-z\bar x),\quad
 Q=st,\quad q=dQ,\quad\kappa=at-a's .
\]
先按固定模式分离原实相位 \(e(Ag a/(urds))\)，尺度 \(A F H/(N^2S^2)\asymp_{\log}1\)。所有跨列大小比较、实际切点及 \(l=Dj\) 的依赖已在第一次方差外或固定模式系数中分离；外权只依赖 \(u,d,g\) 或作为有界共同系数。内核仍保留原真素数、同份左右两质因子均互异、正负非零频率的帽。剩余模条件是 \((r,dst)=1,\ (u,dst)=1\)，其中后者对原尺度及 \(u\ne d\) 自动成立。尤其没有把随 \(l\) 改变的内列掩码留在下面需要展开的正平方；若某原项的掩码尚未分离，本稿不适用于它。

固定模式互反后外 r 的 Poisson 因子是 \((\Lambda/q)\widehat\omega(n\Lambda/q)\)。写 \(q\asymp\Lambda M\)，在 \(q/(\Lambda M)\) 的固定紧区间作 Fourier 分离，共同 \(n/M\) 帽一致可和，乘积 \(d s t\) 的模式分别投入 d 与内两列。实际带符号式保留 **\(1/M\)** 前因子、\(\lesssim N^2\) 个原外标签，然后才作 Cauchy；不能在此之前扩大 g。

\(n=0\) 单独付：\(K_q(0,z)=c_q(z)\)。长右因子 \(v>H A^\epsilon\)，故各自 Ramanujan 值绝对为 1；两枚短右因子及 d 即使均不本原，粗界 \(N R^2\) 足够。归一费用 \(R^2 H^2/S^2=H^2/V^2\)。不要求短右自己的非本原频率已经删去。

也可在**带符号式**先单独付 \(0\ne n=u m\)。变换 K 的单位变量得 \(K_q(u m,Ag\kappa\bar u)=K_q(m,Ag\kappa)\)。原权 \((\Lambda/q)\widehat\omega(u m\Lambda/q)\) 逆 Poisson 恰给
\[
  \frac1u\sum_{r'\bmod q\ {\rm unit},\ r'\in\mathbb Z}
             \omega(r'/(\Lambda u))\,e_q(\pm A g\kappa\bar r').
\]
这里写作在整数 \(r'\) 上遍历所有单位代表；零 m 可以补回并用上一段再减掉。由于原 \(\omega\) 可取非负正轴紧支，\(r'\asymp NS=C\)。另一次互反到模 \(r'\)，实相位 \(A F H/(C N S)\asymp_{\log}1\)，再次分离。对固定 \(d,g\)，原 \(u-d=lg\) 使 \(\sum_u1/u\ll1/g\)。故本段可用 \(G^{-1}\sum_{r',d,g}|B(r',A g\bar d)|\) 的非负包络支付，保留 \((d,r')=1\)。

若 \(r'\mid Ag\)，每个 g 只有除数级 r'，粗界 \((SH)^2\) 后的归一费用 \(H^2/(NS)\)。若 \(x=A g\bar d\ne0\bmod r'\) 但 \(b=(r',Ag)>A^{.005}\)，对每个 g 的大除数按 \(C/b\) 数模，点值 \(|B|\lesssim S^2\) 给 \(A^{-.005+\epsilon}\)。其余小 b：固定 \(r',x\) 后，取 \(b_A=(r',A)\le A^{.005}\)，同余反推 \(g/d\) 模 \(r'/b_A\)。两候选差的清分母分子 \(\ll NG\ll r'/b_A\)，故既约分数相同；\(g<d\) 且 d 真素数保证原 \((d,g)\) 唯一。对每个 b，按 \(r'=b c_0,\ x=b x_0\) 约分，\((s,b)=1\) 是固定支集，#573 的完整四次矩体积 \((C/b)^2+S^3H\)；合计 \(b\le A^{.005}\) 仍 \(\lesssim C^2\)，因 \(S^3H/C^2\le A^{-.008839}\)。\(|B|\) 的共享包络用固定 p 降分母 v 后 Minkowski，亦有同阶全 L²。样本总数 \(O(CNG)\)，Cauchy 的归一费用 \(H/\sqrt{S G}\)；可先截 \(G\ge F A^{-\epsilon_0}\)（更小 g 旧界已付），取足够小的固定 \(\epsilon_0\) 仍有余量。因此 n 是 u 倍数的签名部分已在扩大差商**之前**独立付，不可违反下面保留的 \(u\nmid k\)。

## 2. 正平方内拉平 g

剩 \(u\nmid n\)。按原 \(\lesssim N^2A^\epsilon\) 个外标签作 Cauchy，所需正 Gram 的尺度为 \(M N^2S^6\)，而原和的平方由 \(N^2/M\) 乘该 Gram 控制。此后方可扩大到独立的 \(g\asymp G\) 和 u、d 两素数，保持 \(u\ne d\)。\(g<R,V,d,u\) 固定幂分离，故 \((g,dst)=1\)，有无 n 单位条件均可用精确恒等式
\[
                  K_q(n,Ag\kappa\bar u)=K_q(gn,A\kappa\bar u).
\]
取 \(k=gn\) 之后 \(k\ne0\)，且 \(u\nmid k\) 等价 \(u\nmid n\)。每个固定 k 按除数级原像计，放至 \(|k|\ll K=F M A^\epsilon\) 的共同非负平滑大窗 \(w(k/K)\)；n 帽在此正上界中可去掉，不把原前因子 \(1/M\) 改成 \(1/K\)。得到一条充分条件
\[
 \sum_{u,d\sim N,\ u\ne d\ {\rm primes}}\sum_{k:\,u\nmid k}
  w(k/K)\left|\sum_{(s,t)=1}\sum_{a,a'\ne0}
                \beta_\zeta K_{dst}(k,A\kappa\bar u)\right|^2
          \ \ll\ M N^2 S^6 A^{-\delta}.                  \tag{1}
\]

相同积 \(st\) 的估计是 [第一盒限制二次矩 §§2–3](2026-12-16-first-box-reciprocity-unit-diagonal.md) 和 [31.16 复合内列 §2](2026-12-16-31-16-reciprocity-diagonal.md) 的同一计数，细节如下。展开 K 并补进 \(a,a'=0\)，在模 \(ds,dt\) 上有两个一致模 d 的居中逆坐标 \(y_1,y_2\)，\(y_i\equiv A\overline{u x}\)，有效长度 \(O(N\mathcal V A^\epsilon)\)，\(\mathcal V=S/H\)，双帽幅度 \(O(H^2)\)。\(k\) 窗给 \(|\Delta=x-x'|\ll(q/K) A^\epsilon\ll S A^\epsilon\)。设 \(B_i=u\Delta y_i y_i'-A(y_i'-y_i)\)。需 \(ds\mid B_1,dt\mid B_2\)；由 \(d\nmid A y_1\)，固定 \(u,d,\Delta,y_1\) 时模 d 恢复 \(y'_1\) 唯一或无解，故 \(y'_1\) 仅 \(\lesssim\mathcal V\) 个候选；写 \(y_2=y_1+d b,\ y'_2=y'_1+d b'\)，两短差商也各 \(\lesssim\mathcal V\) 种。\(B_i\ne0\) 由除数级整除恢复内列；\(B_i=0,\Delta\ne0\) 时 \((u\Delta y_i-A)(u\Delta y_i'+A)=-A^2\)。据此外 \(N^2\)、内位置数在 \(\Delta=0\)、双非零、一零、双零四情形依次至多 \(N^3 S^2\mathcal V^2,\ N^3 S\mathcal V^4,\ N^2 S^2\mathcal V^2,\ N^2S^3\)（容许小幂）。双帽乘 \(KH^4\)；两个单帽分别如同原计数，只确定一个内列时另一内列、以及另一个模坐标各放 \(O(S)\)，得 \(\lesssim N^3S^3\mathcal V^2+N^2S^4+N^3S^3\mathcal V\)，乘 \(K H^2\)；两帽均常数至多 \(N^3S^5\) 位置，乘 \(K\)。这些合计给 \(K N^3 S^4 H^2\max(1,S/H^2)\)。全程不借用 \(u-d=l g\) 或 g 标签计数。同一积的有限拆法合并。相对 (1) 的上界至多 \(\max(FNH^2/S^2,FN/S)\)，独立角点最大 \(-.022035,-.025620\)（先不计预留小幂）。对于**指定** \(q=d s t\)，由 \(KN/q\ll NF/S\ll A^{-.0256}\) 可知 \((u,k)\mapsto k\bar u\bmod q\) 的碰撞满足整数 \(u'k=uk'\)；在真素数且 \(u\nmid k\) 下就是同一对。这不是在不同 q 上把两张表联合正交。

## 3. 异质两积的准确有符号样本

只说明完全不共右因子的两积 \(Q_1,Q_2\) 的局部恒等式，不声称其它不同积分项已经在 (1) 全付。令 \(\mathcal L=dQ_1Q_2,\ q_i=dQ_i,\ z_i=A\kappa_i\)。取 \(\beta_1\bar\beta_2\) 在一侧固定，不把不同列权拿绝对值。对共同整数系数定义
\[
 \mathcal C(j)=\frac1{\mathcal L}\sum_{x\bmod\mathcal L}
    K_{q_1}(x,z_1)\overline{K_{q_2}(x,z_2)}e_{\mathcal L}(jx).
\]
对全 k 作 Poisson，再对删掉的 \(k=u m\) 作连续同一算式，恰有
\[
 \sum_{u\sim N}^*\sum_{k:u\nmid k} w(k/K)
    K_{q_1}(k\bar u,z_1)\overline{K_{q_2}(k\bar u,z_2)}
  =K\sum_{j\in\mathbb Z}\mathcal C(j)
      \sum_{u\sim N}^* \widehat w(j K/(u\mathcal L))
                    \big(\mathbf1_{u\mid j}-1/u\big).
                                                        \tag{2}
\]
星号指真素数且与 \(\mathcal L\) 互素。全 k 的 Fourier 指标 \(h\) 产生 \(j=hu\)；\(k=u m\) 的较短 Poisson 给同一 j 和 \(1/u\)。特别 j 的尺度 \(\mathcal L N/K\) 不是原 k 窗。式 (2) 的 **中心化 prime-divisor 权**不可将两项各取主项或把 u 当随机变量。若只对固定 d 周期试函数，\(J\gg dN^2\) 的 CRT 完成可支付交叉；但此处 Q 部分也随 j，不能据此消去。

开两个 K，\(Q_1,Q_2\) 各自坐标迫使 \(j\) 与 \(Q_1Q_2\) 互素（否则恰为零）。其余
\[
 \mathcal C(j)=
 e_{Q_1}(z_1 Q_2/(d j))\,e_{Q_2}(z_2 Q_1/(d j))
 \sum_{t,t+j\not\equiv0\ (d)} e_d(-\nu_1/t+\nu_2/(t+j)),
 \quad
 \nu_1=z_1 Q_2/Q_1,\quad \nu_2=z_2 Q_1/Q_2\pmod d.        \tag{3}
\]
两外相位符号都正（第二个原 K 取共轭）。\(d\mid j\) 时内和即 \(c_d(\nu_2-\nu_1)\)。若 \(d\nmid j\)，作 \(y=t/(t+j)\)，其内和为
\(e_d((\nu_1+\nu_2)/j) K_d(-\nu_2/j,\nu_1/j)-1\)。
该式包括单个 \(\nu_i=0\) 时 K 值为 \(-1\)，及两零时 K 值 \(d-1\)（此时相关和 \(d-2\)）。取 \(j>0\) 写法，负号情形直接用有符号真分数或翻转指数。置 \(\Gamma=z_1 Q_2^2+z_2 Q_1^2\)，互反两外相位得到
\[
  e_j(-\Gamma/(d Q_1 Q_2))\, e(\Gamma/(d j Q_1 Q_2))
       \left[
           K_d(-\nu_2/j,\nu_1/j)
             -e_d(-(\nu_1+\nu_2)/j)
       \right].                                             \tag{4}
\]
当 \(\nu_2\) 为单位，主 K 精确规范成 \(K_d(1,-z_1z_2/j^2)\)，其中完全不含 Q 的商；\(\nu_1\) 单位亦可交换 K 指标后规范。极小 j 时不假定实相位导数有界；在自然 j 倍区间，其实尺度 \(A F H/(N^2 S^2)\) 有界。完整式仍依赖 j、\(Q_1,Q_2\)；不能分开对中心化 prime-divisor 权及局部相关取模。把位置上的 \((Q_1,Q_2)\) 混合协方差做小，仍为 (1) 未解部分。

## 4. 两个不足以直接给节省的归一

一，\(J=\mathcal L N/K\gg d N^2\)。对固定 d 周期试函数，可按 \(\bmod du\) 完成 (2) 的均匀减项；对 \(j\equiv a\bmod d\) 的二次矩，不同真素数 u,v 的中心主项也在 CRT 周期 \(duv\) 上严格零。这最多给 \(O((J/d)\sum_{u\sim N}1/u)\) 级平方质量，不是对 (3) 的攻击。若在 j 上展开周期 \(\mathcal L\) 的全谱，\(m\) 是 u 倍数的谐波恰被减项抵消，其余共振 \(a/\mathcal L\) 到 \(m/u\) 的距离 \(\lesssim A^\epsilon/J\)。因 \(J\gg N^2\)，每个频率至多匹配一个这样的素数 u，合计约 \(N K\) 个频率；但 \(a u-m\mathcal L\) 恰是短 k 位置。这是原商样本的另一表达，不推出 \(\mathcal C\) 的相关界。

二，若先合法扩大原整数 u 的**非负** Gram，再尝试 #520 / #521 射影反号，完全异质时每个独有质因子的局部 Kl 在有限斜率上严格均值为 0，且无穷方向为 0。共同 d 分量拆去 \(\mathbb P^1(\mathbb F_d)\) 均值（均值为 \(d\,c_d(\nu_2-\nu_1)/(d+1)\)），中心化的周期为 \(\mathcal L=dQ_1Q_2\)。纵横比 \(Z=K/N\) 保持不变，反号的对偶横尺度 \(D=\mathcal L/K\)。若仍以通常完整的内积对角密度 \(N S^4H^2\) 直接支付对偶重合，所得基本预算
\[
       (N/D)\,D^2 Z\,N S^4H^2 / (M N S^6)
                   \asymp S H^2
\]
比原损失更大（要计入全部约 \(S^2\) 个列的对角密度，不能把单列密度代入）。仅固定 d 局部斜率是在指数 d 的格上用变换；二维直角旋转的对偶格为原格的 \(1/d\) 倍，仍产生有效尺度 \(dQ_1Q_2/K\)，不是 \(Q_1Q_2/K\)。这仅说明上述对偶全量对角绝对支付远超预算；不是对任何有符号改良的阻碍定理。

有限复算见[配套脚本](check_4718_independent_quotient_gram.py)：CRT、Kl 符号和 d 中心公式均按分圆指数的整数模数核对；不验证解析平均。
