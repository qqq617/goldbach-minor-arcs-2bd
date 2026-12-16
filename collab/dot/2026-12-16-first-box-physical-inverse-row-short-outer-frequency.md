# 真倒数行的短外频：跨左素数的乘法 Bessel

沿 [真行双格](2026-12-16-first-box-physical-inverse-row-integer-slope.md) 与
[光滑同权左中心](2026-12-16-first-box-physical-inverse-row-large-gcd-grh.md)。
在已扣原整条外常数之后，只处理正支 \(X=p'j\) 的四异、
非整数斜率，\((K,uQ)=1\)。以下是**同一有号真行**
中的短外频支付，不是全短行二次矩、完全 \(X\) 的二次矩、
原线性 \(d\) 阈值或 D8。

设 \(Y=H S^2\)。更一般地，取原 \(|K|\lesssim L,\ 1\le L\le O(Y)\)
中一个所需窗。可加任何复乘子 \(m(K,p',t',j)\)，对 \(u\)
和三个内素数独立，且一致满足
\[
    \sum_{j\in\mathbb Z}|m(K,p',t',j)|\le J .
\]
乘子应放在原整个 \(t'\) 积分的自然共同 \(K\) 帽内。
已有共同 \(K,g,b\) 剩余窗可直接固进该乘子，因为
\(X=p'j,\ g=(|K|,|X|),\ b=|K|/g\) 不依赖三内素数；
原整数斜率仍另外剔除。所选有号项之和相对
真行二次阈值 \(N^2 S^5\) 至多
\[
 \boxed{\frac{LJ\sqrt{PH}}{N S^{5/2}} .}                         \tag{1}
\]
故贯穿 \(|K|\ll HS^2\) 的 \(0<|X/p'|\le A^{.079}\)
可付，最坏相对指数 \(-.0008825\)。例如每个
\((K,p',t')\) 上任意长度 \(\ll A^{.079}\) 的外频
\(j\) 区间亦可，中心可取 \(-K t'/H\)，不要求其
在原点附近。没有声称缩短剩下的整个 \(j\) 窗。

## 1. 原共同帽、同权左中心

用同一非负光滑 \(\nu(\ell/P)\) 覆盖原正行平方后，
同权扣掉 \(P_\nu/(u-1)\) 的真正完整单位行平均，
\(P_\nu=\sum_{\ell\ne 0}\nu(\ell/P)\)。
左 \(x=K/Q\bmod u\) 的单位权为
\[
 F_u(x)=
  \sum_{\ell\ne0}\nu(\ell/P)e_u(-A x\bar\ell)
            +P_\nu/(u-1),\qquad F_u(0)=0 .
\]
此式用真 \(u\nmid A\)，且 \(\nu\) 的短支撑中所有
非零 \(\ell\) 均为单位。完整单位均值恰为零。
令
\[
 c_{u,\chi}=\frac1{u-1}\sum_{x\bmod u}^{*}F_u(x)\bar\chi(x).
\]
则 \(c_{u,\mathbf1}=0\)，其余特征的精确 Gauss 公式是
\[
 c_{u,\chi}
  =\frac{\tau_u(\bar\chi)\chi(-A)}{u-1}
                           \sum_{\ell\ne0}\nu(\ell/P)\bar\chi(\ell),
 \qquad \tau_u(\bar\chi)=\sum_{x\bmod u}^{*}\bar\chi(x)e_u(x).
\]
因此由同一 Dirichlet GRH 的平滑整数和
（分别处理正负半轴，如
[光滑左帽](2026-12-16-first-box-physical-inverse-row-large-gcd-grh.md) §3）
\[
             |c_{u,\chi}|\lesssim \sqrt{P/N}.                  \tag{2}
\]
非主特征模真素数 \(u\) 本原，\(|\tau|=\sqrt u\)。
没有给右素数帽加 GRH 光滑性假设，也没有在左均值
和非主算子之间做不合法的绝对值拆分。

完成原三个短腿后，
对 \(M=p q q'\) 的唯一实积分外因是
\[
       \frac1M\int r w(r/S)
                    e\!\left(-\frac rM(j+K t'/H)\right)dr .
\]
只剪整个原表里的自然共同 \(K\) 帽：还原三个原频率
及 \(t'\) 积分得到第四原紧支撑帽；其自变量（整体符号
不重要）是
\[
       \frac{p'}H\left(\frac{a_p}p-\frac{a_q}q+
                          \frac{a_{q'}}{q'}\right)-\frac{rK}{HM}.
\]
第一项有界，且 \(r\asymp S,\ M\asymp S^3\)，故在
统一常数之外 \(|K|\gg HS^2\) 严格为空。
先给完整原表插入等于 1 于此范围的共同紧支撑 \(K/Y\) 帽，
**再**加可能依赖 \(t'\) 的薄切，不对切后单独
恢复第四帽或重新推其严格 \(K\) 支撑。

保持 \(r\) 正延拓权 \(w\) 与原 \(\overline{G_{p'}(t')}\)。
确切令 \(U=M/S^3,\ y=(j+K t'/H)/S^2\)，并令
\(\mathcal W(s)=s w(s)\)，则实积分是
\(S^{-1}U^{-1}\widehat{\mathcal W}(y/U)\)。
对 \(\log U\) 乘共同紧延拓后 Fourier 分离，
每个实模式给三内素数各一个模长 1 的权；其分离系数满足
\[
    \ll_B (1+|\xi|)^{-B}(1+|y|)^{-B}
\]
（两种衰减可同时取）。在 \(U\) 固定紧区间，
\(\log U\) 微分所得 \( (y/U)^k\widehat{\mathcal W}^{(k)}(y/U)\)
一致 Schwartz。**不**产生 \(t'\) 的幂损失。
外混合帽写为
\[
    G_{p'}(t')=
       \sum_{T\in\{H,H_0\}}\pm(T/H)
                          \widehat\phi_{p',T}(-T t'/H),
\]
其中各 \(\phi_{p',T}\) 的固定 Schwartz 半范数一致，
故 \(\int |G_{p'}(t')|\,dt'\ll1\)，
不因 \(H/H_0\) 增大而丢积分因子。
右局部实相位将 \(a\)-Poisson 的整数短窗平移
\(p't'/H\)，不改变短窗长度。
可先截 \(|t'|\le (H/H_0)A^\varepsilon,\ |y|\le A^\varepsilon\)，
因 \(G_{p'}\) 的各自自然尺度与实积分双 Schwartz，
对任意 \(J\) 个权重总量的掩码，远尾以单色平凡
\(\sum_v|a_v|\ll SH\) 及左权 \(\ll P\) 支付任意固定负幂。
在保留区间 \(j,t',K,X\) 全在 \(A\) 的固定有界幂内，
所以右端的非零整数除数界有原来的 \(A^\epsilon\) 常数。

## 2. 在左素数上先做乘法 Bessel

用一次四色染分给 \(p,q,q',p'\) 彼此不同的颜色，
取期望并乘固定选择常数，精确恢复四异项。
固定 \(K,X,p',t'\) 和共同实模式。
三个内表
\[
    S_i(u,\chi)=\sum_{v\in\mathcal P_i} a_v\chi(v)
\]
用原三个帽的 \(a_v=b_v Z_v(K,X,t')\)
（按角色取共轭），与 \(u\) 无关，\(v\mid K\) 定义为零。
在 \(X/K\notin\mathbb Z\) 中
\[
          \sum_v|a_v|\lesssim S,\qquad
          \sum_v|a_v|^2\lesssim SH.
\]
确实每帽 Poisson 的短窗长 \(\ll S/H\) 或 \(\ll S/H_0\)，
幅度分别 \(H,H_0\)；每个整数 \(b\) 的 \(X+Kb\) 非零，
原局部只数 \(v\mid X+Kb\) 的素因子。
\(t'\) 择一原帽窗口和实移位可移动 \(b\) 窗中心；
尾带自身衰减。另一端帽的复相位与实际权不变。
\(\max|a_v|\lesssim H\) 给二次界。

在完整乘法特征均值 \(\mathbb E_\chi\) 中，展开
\(S_1 S_2\) 的平方，得到模 \(u\) 的乘积同余。
若两乘积严格相等，因颜色分离，原有序两个素数
各相等，所有 \(u\) 合付 \(\lesssim N(SH)^2\)；
若乘积不同，非零差 \(v_1v_2-v'_1v'_2\) 只允许
除数级个 \(u\)，合绝对值付 \(\lesssim S^4\)。
所有内素数大于 \(u\)，无非单位误差。故
\[
 \sum_{u\sim N}\mathbb E_{\chi\bmod u}|S_1 S_2|^2
                  \lesssim N(SH)^2+S^4\lesssim S^4,
 \qquad
 \sum_{u\sim N}\mathbb E_{\chi\bmod u}|S_3|^2
                  \lesssim NSH+S^2\lesssim NSH.                \tag{3}
\]
后一式同理，等素数为对角，非等素数差钉住 \(u\)。
这些是跨真 \(u\) 的界，不是逐个 \(u\) 的假等分布。
少数 \(u\mid K\) 可在取绝对后扩大正二次和；
原 \(F_u(0)=0\)，不可把它们先加进有号原和。

角色的特征共轭因左自变量 \(K/Q\) 可统一为
\(\bar\chi(v)\)；表本身的符号仍原样。另 \(\chi(K)\)
及 \(\bar\chi(p')\) 模长至多 1。
以 (2) 取出均匀最大值，\((u-1)\asymp N\)，
在整个 \((u,\chi)\) 量度上一次 Cauchy 用 (3)，
得到真正有号 \((u,\ell,p,q,q')\) 块的绝对值至多
\[
 \sqrt{P/N}\,N
       \left(\sum_u\mathbb E_\chi |S_1S_2|^2\right)^{1/2}
       \left(\sum_u\mathbb E_\chi |S_3|^2\right)^{1/2}
       \lesssim N\sqrt{P}\,S^{5/2}\sqrt H .
\]
区别于先逐 \(u\) 的 Parseval：模 \(u\) 的不等乘积在
整段 \(u\) 上只付一次除数级，避免每个模各损一次
剩余桶。再乘外实因子 \(S^{-1}\)，合 \(O(L)\) 个
\(K\)、\(O(S)\) 个外 \(p'\)、每块 \(J\) 的外 \(j\)
及可积分实模式，除 \(N^2S^5\) 即 (1)。

用 \(P=A^{q-\sigma}\)、
\(H=A^{z+\sigma+q-1}\) 核角落：
\(N H^2/S^2\le A^{-.00485}\)，
\(S/(NH)\le A^{-.14230}\)。在 \(L=H S^2\) 时
(1) 指数为
\[
         \log_A J+\tfrac12 z+\tfrac12\sigma+2q-\tfrac32
               \le \log_A J-.0798825.
\]
所有除数、帽和尾可预选足够小的固定指数损失。
此处评估的是选出的短外 \(j\) 掩码；更大 \(j\)、
小 \(g\)、大 \(K\) 的真实有号余项仍开放。

[配套程序](check_first_box_inverse_row_short_outer_frequency.py)精确验证单位左权的乘法 Fourier 公式、
模 \(u\) 乘积桶正交、四色严格相等判别以及 8 个端点，
不代替 GRH 与实变换书面步骤。

