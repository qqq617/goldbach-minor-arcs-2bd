# 真倒数行的角窗一色矩：短双分子与剪切射影大筛

这是 [长代表的真实加权一色平方](2026-12-16-first-box-physical-inverse-row-long-rep-weighted-m1.md)
的顶部一色强化。固定 \(D\asymp HS^2,\ k\asymp1\)，
\(X\asymp NSV,\ V=S/H,\ \beta\asymp S\)。
原 \(u\) 为真素数，\(u<S\)，\(u\nmid A g n k\)；
再令 \((u,\beta)=1\)，旧 thin-\(\beta\) 支单独支付 \(u\mid\beta\)。
负 β 变号可同理。定义
\[
 R_u(\alpha)=\sum_{\ell\ne0}\nu_\ell 1_{\ell\alpha\equiv A\eta gn/k\ (u)},\qquad
 F_u(\alpha)=R_u(\alpha)-1_{u\nmid\alpha}P_\nu/(u-1),\quad
 P_\nu=\sum_\ell\nu_\ell\ll P.
\]
真短 \(\ell\) 互异非零模 u，\(\nu_\ell\ge0\) 为共同有界权。
一色表
\[
 Z_i(u,\alpha,\beta)=
 \sum_{\substack{p\asymp S\\p\nmid u\beta}}\;\sum_{0<|a|\ll H}
 b_{p,a}\,e_p(a\alpha\overline{u\beta})
\]
仍使用原的共同分离模式，与 \(u,\alpha,\beta\) 无关，允许各真素数单独权。
只要求短支持及有界包络；真原双 Schwartz 尺度尾可按上一注留任意负幂。

## 1. 结论

令 \(\mathcal J\) 为任意 \((u,\beta)\) 子集，\(\rho=\#\mathcal J/(NS)\)。
每一对允许独立选实中心 \(t_{u,\beta}=O(X)\) 与角中心
\(\theta_{u,\beta}\in\mathbb R/\mathbb Z\)。
用共同固定非负紧支光滑 α 帽 \(W\)，宽 \(X\Delta\)，
\(\Delta\ge A^{-.14}\)；角周期帽
\[
 L_{\delta,\theta}(z)=\sum_{j\in\mathbb Z}
                L\big((z+j-\theta)/\delta\big),\qquad
 L\in C_c^\infty,\quad L\ge0,\quad A^{-.20}\le\delta\le1 .
\]
\(\Delta,\delta\le1\)。则真实一色平方满足
\[
 \begin{split}
 &\frac{1}{N X\Delta S^2 H}
 \sum_{\substack{(u,\beta)\in\mathcal J\\\alpha\in\mathbb Z}}
 W\left(\frac{\alpha-t_{u,\beta}}{X\Delta}\right)
 L_{\delta,\theta_{u,\beta}}\left(\frac{\alpha}{u\beta}\right)
 R_u(\alpha)\,|Z_i(u,\alpha,\beta)|^2\\
 &\qquad\lesssim
       \delta\rho \frac PN
       +\sqrt\rho\left(\sqrt{\frac{H S P}{N^3}}
                          +\sqrt{\frac{P}{NS}}\right)
       +\frac{P H}{N^2}
       + O(A^{-B_1}) .                                         \tag{1}
 \end{split}
\]
真实平方可再附 \((\alpha,\beta)=1\)；因非负，证明先放去此门，
**再**拆成同权均值与有号中心。
这是宽至 .14 的任意 α 实窗与周期内任意 .20 角窗的共同界；
正误差是绝对实归一量，不声称所有极窄角窗都有理想相对密度。
主要误差指数 \((\sigma+2q-1-2z)/2\le-.0773575\)。
见 §5 的限度，不是有号四色结论。

## 2. α 完成后的整数剪切

角帽有 Fourier 系数
\(\delta\,\widehat L(\delta j)e(-j\theta_{u,\beta})\)，
\(\ell^1=O(1)\)，到 \(|j|\le A^\epsilon/\delta\ll N,S\)
以外的尾任意小。固定 β 与整数角号 j。
平方中不同两素数 \(p,q\) 给 \(Q=pq,\ B=a q-a'p\)；
相同素数给 \(Q=p,\ B=a-a'\)。两类均 \(|B/Q|\ll1/V\)，
第一类 \((B,Q)=1,\ B\ne0\)。
取 \(b_0\equiv B\overline{u\beta}\ (Q)\)，令 \(w=(u\beta b_0-B)/Q\in\mathbb Z\)。
乘角模后相位为
\[
 e_Q(b_0\alpha)e\!\left(j\alpha/(u\beta)\right)
       =e\!\left(\frac{B\alpha}{u\beta Q}
                       +\frac{(w+j)\alpha}{u\beta}\right).       \tag{2}
\]
若 α 只跑真单位类 \(\alpha_0(u)\)，对步长 u 作 Poisson。
因 \(X\Delta/(u\beta)\asymp\Delta V\gg A^{.007}\)，
非 \(\beta\mid w+j\) 的项（及其他 Fourier 提升）全为任意幂小尾；
等价于严格 \(\beta\mid B-jQ\)。记
\(\nu=(B-jQ)/\beta\)，则
\((w+j)/\beta\equiv-\nu\bar Q\pmod u\)。
真中心 \(\alpha_0=A\eta gn/(k\ell)(u)\) 的组合精确给
\[
 \frac{X\Delta}{u}\,
   \widehat W\!\left(-\frac{X\Delta B}{u\beta Q}\right)
   e\!\left(\frac{t_{u,\beta}B}{u\beta Q}\right)
   \Psi_u(\nu\bar Q),
 \quad
 \Psi_u(t)=\sum_{\ell}\nu_\ell
    \left(e_u(-\alpha_0t)-\frac1{u-1}\sum_{v(u)}^*e_u(-v t)\right).
                                                                    \tag{3}
\]
Fourier 约定 \(\widehat W(z)=\int W(x)e(-xz)\,dx\)。
给 \(\Psi_u\) 在射影无穷远补 0。有限斜率的完整和恰为零
（每个 \(\alpha_0\) 真单位），\(\Psi_u(0)=0\)，
\(E_u(\Psi_u)\ll P\) 由同权单位 Parseval。
**这是在 \((Q,\nu)\) 的有限斜率上的本原分量，
不是对任意频率窗宣称 CRT 零均值。**

(3) 实权以 \(s=XB/(N\beta Q)=O(1)\)，
而不是虚宽 Poisson 变量，统一分离。
提出 \(X\Delta/N\)，写 \(\eta_0=N/u,\ t_0=t_{u,\beta}/X\)；
固定紧支 \(s\) 权乘
\(\eta_0\widehat W(-\eta_0\Delta s)e(\eta_0 t_0s)\)。
在真实 \(s\) 支权恒 1，全部阶数导数一致， Fourier 模衰减任意阶，
**不会损任何 \(\Delta^{-1}\)**。
对固定实模式和 j，α窗中心、角中心只作为逐 u 标量权进入 #567。
右戏中的 \(|\nu+(j/\beta)Q|=|B|/\beta\) 也仍由真短频率而非
虚 Poisson 支决定。

## 3. 中心由共同剪切 #567

**异 p,q。** 在 Q 和 ν 已知时 \(B=jQ+\beta\nu\) 已知，
于是有序 p,q 与短 a,a' 至多常数种。
每固定 \(\beta,j\)，给定 \(p,a\)，
\(\beta\mid(a-j p)q-a'p\)；
令 \(d=(a-jp,\beta)\)，因 \(p\nmid\beta\)，必须 \(d\mid a'\)。
若有真 \(a'\ne0\)，\(d\ll H\)；每个 \(a'\) 给
唯一 q 模 \(\beta/d\) 类，在 q 窗有 \(O(d)\) 个整数代表，
故 \(\ell^1\) 标签数 \(\ll S H^2\)，右 \(\ell^2\ll \sqrt S H\)。
由 \((\nu,Q)=1\) 可在 \((Q,\nu)\) 直接用本原 #567。
公共剪切 \((Q,\nu)\mapsto(Q,\nu+(j/\beta)Q)\) 保行列式，
与行列式 1 的各向缩放配合，半径平方 \(O(S^2 H)\)，
大于左素数筛 \(N^2\)。
固定 β 允许 \(U_\beta\) 枚 u，左 \(\ell^2\ll S\sqrt{H U_\beta P}\)。
乘右范数及 \(X\Delta/N\)，合 β 用
\(\sum_\beta\sqrt{U_\beta}\ll S\sqrt{\rho N}\)，得 (1) 的第一误差。
没有把随 u 的非齐次剪切塞进射影大筛：j、β 先固定，
角中心随 u 只乘事先分离的单位标量。

**同 p。** \(Q=p,\ B=a-a'\)，\(|B|\ll H<\beta\)。
j=0 时只 B=0，中心 \(\Psi_u(0)=0\)；j 非零且 \(|j|\ll\beta\)
时 B=0 不可（p 是 β 单位）。每 p,j 只有 \(O(1)\) 个 B，
每个有 \(O(H)\) 个短频对。故右 \(\ell^2\ll \sqrt S H\)，
\((\nu,Q)=1\)，共同剪切面积 \(O(S H/\beta)=O(H)\)。
左 Bessel 只由 \(N^2\) 层决定：\(N\sqrt{U_\beta P}\)。
同样合计给 (1) 的第二误差。

## 4. 正均值

均值来自 \(1_{u\nmid\alpha}P_\nu/(u-1)\)。
因两个窗与原平方均非负，先可放去 \(u\nmid\alpha\)，
**再**用角帽 Fourier 及整个整数 α 的 Poisson。
以 (2) 计算，此次需要 \(u\beta\mid w+j\)，也即
\(\beta\mid B-jQ,\ u\mid\nu\)。相同实帽前因 XΔ。
j=0，异 p,q 有 \(\nu\ne0,\ |\nu|\ll H<u\)，不能出现；
同 p 真对角 \(B=\nu=0\)，正好支付 \(\widehat L(0)\delta\) 倍均匀量。
j≠0，同 p 有 \(\nu\ne0,\ |\nu|\ll |j|+1<u\)，仍无。
异 p,q 也 \(\nu\ne0\)（\(B=jQ\) 不可），
每固定 \((Q,B,\beta,j)\) 只有除数级多个 u 可满足 \(u\mid\nu\)；
不需 prime distribution，照样可在任意适用的 \((u,\beta)\) 掩码下取界。
用 §3 每 β,j 的 \(S H^2\) 计数，得到绝对归一 \(P H/N^2\)。
这项未声称任意纤维掩码的精确 \(\rho\) 因子。
所有 j 模以原 \(\ell^1=O(1)\) 包络合回；
无任意硬 α 点掩码、右标签或未知高幅点挑选。

## 5. 与真正稠密支的关系

这不是 weighted L4，也没有证明高值点能由少量上述角窗覆盖。
一个所需的后续例子：在四个同级幅度 \(K\) 的点上，若能证明它们
集中于总角窗宽 \(\delta\) 的低复杂度族，则 \(K^2\) 乘 (1)
可能付掉一类；但右 Fourier 帽在每个完整模 c 周期内可迅速振荡，
不能凭实光滑性断言这样的集中或低复杂度。
真正本原 β、小 k、四异 0M 的有号相关与 D8 均未推出。


见[有限剪切与相位核查](check_first_box_inverse_row_angular_m1.py)。
