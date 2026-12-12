# 消去整段两长变量，保留右素数和完整的右权

对 [003 式 (1)](003-an-integer-expansion-through-six-factors.md) 的有序和，主张对每个充分大的偶数 \(A\) 及每个固定 \(J>0\) 有
\[
                  \boxed{|\mathcal T_2(z)|\ll_J AL^{-J}.}           \tag{1}
\]
解析输入为 [005 的层平均](005-level-average-of-a-smooth-hecke-polynomial.md)。005 原证使用 [Yang 预印本 v2 定理 B](https://arxiv.org/html/2607.04476v2) 的次凸性界，[010](010-a-second-level-switch-without-subconvexity.md) 的另一条证明只用凸性。未假设 GRH。以下保持 003 的 \(b\) 真素数和 \(e\le U\) 全窗。结合已写出的 002–004，a19f 尚需证明
\[
       \boxed{\displaystyle
        \tfrac13\mathcal T_3(z)-\tfrac14\mathcal T_4(z)
        +\tfrac15\mathcal T_5(z)-\tfrac16\mathcal T_6(z)=o(A)}        \tag{2}
\]
对每个充分大的偶数成立。允许在各项中去掉 004 第 1 节的盒。这里还没有控制剩余的均衡盒。

## 1. 适用范围

沿用 [004](004-the-long-integer-factor.md) 的记号。取 \(u=a\) 为素数，\(x\) 为 \(x_1,x_2\) 中二进尺度更长的一枚，等长时选 \(x_1\)。由 003 及 004 第 5 节，可先在完整 \(e\) 上选 \(R_R(a)\)、\(R_z(x)\) 并去掉通过 004 判据的整盒。其余只需
\[
 \begin{gathered}
 .231\le\nu\le.25,\qquad .375\le\eta\le.422,\qquad
 \omega\le9/16,\\
 u\asymp N=A^{\nu+o(1)},\quad x=\sigma y,\quad y\asymp Y=A^{\eta+o(1)},\\
 n=u d y,\quad d\asymp D,\quad NDY\asymp_{\log} A,\qquad
 w=be\asymp W=A^{\omega+o(1)} .
 \end{gathered}                                                       \tag{3}
\]
允许各端点一致 \(o(1)\) 的扰动。此处不必先扣掉 004 的 \(e\) 前缀。只取 \(J_0=1\)，短标签 \(T=N\)。前面第一轮 Poisson、零频、一次 Cauchy、对角和低频界均沿用 004。\(H=L^{C_3}W/Y\ge1\) 时
\[
     H/N\le A^{.5625-.375-.231+o(1)},\quad
     ND/W\ge A^{1-.422-.5625+o(1)} .
\]
故第二轮选互反后对 \(d\) 补全，\(r_0=u_1u_2=q,\ s_0=1,\ (q,A)=1\)。零频相对费用 \(\ll A^{o(1)}H^2/W\)。最重要的是
\[
   M_*=\frac WD=A^{\nu+\eta+\omega-1+o(1)}
        \le N A^{-.0155+o(1)} .                                       \tag{4}
\]
因而在 \(m\ll L^{O(1)}M_*\) 上，**所有整数 \(m\) 都与所有实际层 \(q\) 互素**。允许 \(u_1=u_2\)。截断若低于 1 则没有非零 \(m\)。

## 2. 合并频率及共用的光滑权

令 \(K_*=NH\)，用 \(z'\) 表示 004 式 (7) 的非零差值。按 \(q,z'\) 合并，再切分正负号。004 式 (8) 给
\[
  \sum_q\sum_{|z'|\asymp K}|c_{z',q}|^2
     \ll A^{o(1)}N^2H^2(1/N+K/K_*).                                  \tag{5}
\]
给定 \(q\) 的素因子对至多两个次序。倒数相位里的实因子
\({\rm e}(A z'/(qwd))\) 在固定 \(q,z'\) 下对 \(w/W,d/D\) 的归一化导数只损对数幂。可先将这个因子按两列 Fourier 分离，各个模式的有界系数乘入 \(c_{z',q}\)，在 (5) 中只需其上界。保留两列上的光滑帽。按 004 式 (10) 补全，抽出 \(D\sqrt q\)。对 \(m\) 必须采用光滑的二进分割，不能把硬切后的 \(m\) 权直接送入 005。

具体地，设 \(m\asymp M,\ |z'|\asymp K,\ q\asymp N^2,\ w\asymp W\)。让
\[
     X'=\frac{4\pi\sqrt{A|z'| m}}{\sqrt q\,w},\qquad
     Z=\frac{4\pi\sqrt{AKM}}{N W}
               \asymp_{\log}\sqrt{\frac{KM}{K_*M_*}} .
\]
\(w/W=\sqrt{(|z'|/K)(m/M)/(q/N^2)}/(X'/Z)\)。所以 004 式 (10) 的光滑权只需在
\((m/M,|z'|/K,q/N^2,X'/Z)\) 的固定紧区域内考虑。对前三坐标作 Fourier 展开，保留 \(X'/Z\) 上的 Bessel 窗。每个模式都可写成
\(F(m/M)\beta_{z',q}\Phi(X')\)，其中 \(F\) 是各层共用的光滑函数，\(\beta\) 满足 (5)。\(D\sqrt q\) 在 \(DN\) 之外的比例也可并入 \(\beta\)。每个固定阶导数代价只损对数幂及 Fourier 频率的固定次幂。用任意有限阶分部积分，可先把所有 Fourier 频率截在 \(A^\xi\)，然后按 005 允许的尺度选 \(\xi\) 充分小；尾对原有限和用任意负幂。为了控制 \(m\) 尾，可在实因子的 Fourier 分离前直接用 Gevrey 光滑帽，或先在原 Fourier 模式处把频率和 \(M/M_*\) 都截在充分小的正幂，以下固定余量能吸收这些损失。

## 3. 一份固定指标的高阶矩

取 \(k=3,4\)，\(b_3=29/20,\ b_4=19/10\)，\(\vartheta=7/64\)。令
\[
 \mathcal L_k^2=
 A^{2\vartheta/k}(1+\sqrt A/N^2)^{1-1/k}
          \left(1+\frac{(M_*^k/N^2)^{b_k}}{N^2}\right)^{1/k}.
                                                                         \tag{6}
\]
对实际层 \(q\) 先作同一或异号 Kuznetsov，再在所有层合计。大指标 \(A |z'|\) 在 \(\infty\) 尖点，\(m\) 在 \(1\) 尖点。按 001 式 (7) 分出 \(d_1\mid(A,|z'|)\)，余下的 \(|z'|/d_1\) 列由一般谱大筛控制，因为 \(K\ll_{\log}N^2\)。把 \(\lambda_f(A/d_1)\) 放到 \(m\) 列。设 \(a_0=A/d_1\)，Maaß 谱上写
\[
       w_f=|R_{f,\mathfrak b_q}(1)|^2,\qquad
       P_f=M^{-1/2}\sum_m F(m/M)\lambda_f(m).
\]
由 (4) 实际短和就是 \(\sqrt M R_{f,\mathfrak b_q}(1)P_f\)。在 005 允许的小幂谱高内，Hölder 给
\[
 \begin{split}
 \sum_{q,f}w_f|\lambda_f(a_0)|^2 |P_f|^2
 &\le \sup_{q,f}|\lambda_f(a_0)|^{2/k}
 \left(\sum_{q,f} w_f|\lambda_f(a_0)|^2\right)^{1-1/k}
 \left(\sum_{q,f} w_f|P_f|^{2k}\right)^{1/k}\\
 &\ll A^{o(1)} N^2 \mathcal L_k^2 .                                   \tag{7}
 \end{split}
\]
第一处用 Kim–Sarnak，第二处由 \((a_0,q)=1\) 及 001 式 (2) 的单指标界，第三处由 005 式 (1)，层长 \(Q=N^2\)，\(M\ll_{\log} M_*\)。若尺度需常数倍，可用有限个 \(q\) 区间。全纯和连续谱用 \(|\lambda_f(a_0)|\le\tau(a_0)\) 和一般谱大筛即可。高谱尾在用到 005 之前便可删去，由任意阶光滑 Bessel 衰减及 001 的逐层估计。确切地说，先固定 005 可用的谱高 \(A^{\delta_*}\)，再令分离频率的指数 \(\xi\) 及其他辅助指数远小于 \(\delta_*\)。对 \(X'\asymp Z\) 的紧支光滑权，用 [005c 第 2 节](005c-a-test-function-for-switching.md) 的 Bessel 微分算子多次分部积分，每次损失至多 \(A^{O(\xi)}\) 而取得 \(v^{-2}\)。这适用于 \(Z\ll A^{O(\xi)}\)，小 \(Z\) 只需容许对数因子及例外谱的 \(Z^{-2\vartheta}\)。

两列在所有 \(q,f\) 上作 Cauchy，并加回 \(d_1\mid A\) 的和。由 (7)，一个 \(M,K\) 块对 004 式 (6) 的总贡献至多
\[
 A^{o(1)} DN\sqrt M\, N\,\mathcal L_k
 \left(1+(K_*M_*/(KM))^\vartheta\right)
                \left(\sum_{q,z'\asymp K}|\beta_{z',q}|^2\right)^{1/2}.
\]
按正负号分开理解最后一个和。与 004 一样，\(M\) 的上界可用 \(M_*\)，小 \(K\) 的代价由 (5) 的 \(1/N\) 吸收。利用 \(D\sqrt{M_*}=\sqrt{DW}\)，除以 \(\mathcal D=DWN^2\) 的平方后，非零频率满足
\[
     \frac{|V_*|^2}{\mathcal D^2}\ll A^{o(1)}
                  \mathcal L_k^2\,\frac{N^2 H^2}{DW}.                  \tag{8}
\]

## 4. 两个区间的余量

记 \(d_*=\nu+\eta+\omega-1\)。由 (6)、(8) 相对平方指数至多
\[
 E_k=\frac{2\vartheta}k+\left(1-\frac1k\right)(1/2-2\nu)
 +3\nu+\omega-\eta-1+
        \frac1k\max\{0,b_k(kd_*-2\nu)-2\nu\}+o(1).                  \tag{9}
\]
取 \(\omega=9/16\) 使上界最坏。

* 当 \(\eta\ge31/80\) 用 \(k=3\)。\(3d_*-2\nu\le .25+3(.422)-21/16=.2035\)，故即使用 \(b_3=3/2\)，最大值项也为零。于是
\[
           E_3\le -1/32+5\nu/3-\eta+o(1)\le-1/480+o(1).
\]
* 当 \(\eta\le31/80\) 用 \(k=4\)，得
\[
 \begin{split}
 E_4&\le\max\left\{
   -1/128+3\nu/2-\eta,\
       -537/640+39\nu/20+9\eta/10\right\}+o(1)\\
    &\le\max\{-1/128,-9/3200\}+o(1).
 \end{split}
\]
两段的余量都指 004 方差中非零频率除以 \(\mathcal D\) 后的**平方**，不代表原和有相同的节省。按 004 的对角、零频及 003 的物理端点和粗糙替换合回即得 (1)。没有截窄 \(b\) 窗，也未丢掉 \(e\) 与 \(A\) 的互素条件。

### 依赖及边界

若只交换一次层且不使用 005b 式 (4) 的次凸性输入，仍可在 (9) 用 \(b_3=3/2,\ b_4=2\)。此时对于 \(\nu=.25,\omega=9/16\) 的最坏情形，会在约 \(.38281\le\eta\le.38542\) 留下缺口。该缺口由 005b 式 (4) 或 [010](010-a-second-level-switch-without-subconvexity.md) 的第二次换层补上。004 的结论不需要这两项输入。以上层平均和解析估计均为研究草稿。
