# 47.18 独立商 Gram：共同 d 的有限 Fourier 算子

接[独立商 Gram](2026-12-16-4718-independent-quotient-gram.md)及[短帽共享 d 公式](2026-12-16-4718-sparse-d-covariance.md)。本稿在完全异质两列的 **标记 \(j=uh\)、\(d\nmid h\)** 中，估计 \(h\)-Cauchy 后 \(u\ne u'\) 的补全相关。它有全局汇总改进，但仍超出整个 Gram 的目标，不支付主块。此处不把标记和直接当原中心权；\(-1/u\) 背景、\(d\mid h\)、\(u=u'\) 与未纳入本估计的其它 Gram 分支另算。

## 1. 先保留两列完整系数

令 \(Q=st,P=s't'\) 为两列，\(Q\perp P,\ q_Q=dQ,\ q_P=dP,\ L=dQP\)。同一列的分拆只有有界多种；以下书写一份。对每个 \(j\)，将独立商 Gram 式 (3) 的 \(\mathcal C(j)\) 连同两列 \(a,a'\) 帽求和，记为 \(\mathcal C_{QP}(j)\)。保留 \(h\ne0\bmod d\)。标记权的帽 \(\widehat w(jK/(uL))\) 在 \(j=uh\) 上正是共同 \(\widehat w(hK/L)\)，不依赖 u。令 \(v\) 为固定光滑正包络，使 \(\sum_h|\widehat w(hK/L)|^2/v(hK/L)\ll L/K\)，例如取足够缓的 \((1+t^2)^{-B}\)。对应的 Cauchy 平方至多
\[
         \frac{L_*}{K}\sum_h v(hK/L)
            \left|\sum_{u\sim N}^{*}\mathbf1_{d\nmid h}\,
                     \mathcal C_{QP}(uh)\right|^2 ,
        \qquad L_*\asymp N S^4.                             \tag{1}
\]
先在这个**完整非负量**上统一 Cauchy 的前因子，后展开 u；不对展开后的符号子项修改前因子。\(u,u'\) 为不同真素数且不同于 d，按尺度也不等于右质因子。

设 \(S_m(a,b)=\sum_x^* e_m(ax+b\bar x)\)、\(\widehat v(\xi)=\int v(t)e(-t\xi)dt\)。对 \(h\) 完成模 \(L\)，对应频率 \(b\) 的前因子恰为 \(K^{-1}\widehat v(b/K)\)，共同而非逐右列变化；相位取 \(e_L(bh)\)，容许换号再共轭。\(b\) 有效绝对长度 \(K A^\epsilon\)，衰减尾可按多项式标签总量做任意幂小。本稿在这一补全中保留 \(d\nmid h\)，相当于该局部函数在 h=0 补零。

两枚独有右列的 CRT 分量对 \(Q\) 先给
\[
 S_Q\big(b/(dP),\, AP(\kappa/u-\kappa'/u')/d\big);
\]
令模 \(Q\) 的 h 单位变量乘以 P，**精确**化成
\[
       S_Q\big(b/d,\, A(\kappa/u-\kappa'/u')/d\big).        \tag{2}
\]
P 侧同理（原两相位符号均为正）。这里 \(\kappa,\kappa'\) 是**同一列 Q** 在两条 \(h\) 核中的不同分子。故排除 d 核后，所有右局部分量分别进入自己的列；不存在相邻模数依赖的相位残余。

写该列的 d 参数
\[
 \alpha_Q=\frac{A\kappa}{uQ}\pmod d,\qquad
 \delta_Q=\frac{A\kappa}{uQ}-\frac{A\kappa'}{u'Q}\pmod d.
\]
给每个 \((\alpha,\delta)\) 累加 (2) 乘两份帽 \(\beta_{Q,\kappa}\overline{\beta_{Q,\kappa'}}\)，记所得数组 \(W_Q\)；另一侧的帽相反共轭，不影响范数上界。取角色相应的数组即可。

## 2. d 局部算子的确切 Fourier 矩阵

将列标号暂写成 \(q_1=Q\bmod d,\ q_2=P\bmod d\)（都为单位），不再用来指实际模数 \(dQ,dP\)。按短帽稿的直接打开，不对两零分子作规范化，两个 d 核各取 \(\rho,\rho'\in\mathbb F_d^\times\setminus\{1\}\)。对 \(h\in\mathbb F_d^\times\) 的相位，是
\[
 e_d\big(bh+q_2(L\alpha_1+M\delta_1)
             +q_1(L'\alpha_2+M'\delta_2)\big),
\]
其中这一行内的 \(L,M,L',M'\) 当前仅指域元素
\[
 L=(1/\rho'-1/\rho)/h,\quad M=(1-1/\rho')/h,\quad
 L'=(\rho'-\rho)/h,\quad M'=(1-\rho')/h.
\]
在每侧 \((\alpha,\delta)\) 上作单位化二维 Fourier
\(\widehat W(k,l)=d^{-1}\sum_{\alpha,\delta}W(\alpha,\delta)e_d(k\alpha+l\delta)\)。
每个端点的求和给 \(d\widehat W\)，总提出 \(d^2\)。下文估余下的矩阵；双线性写法没有第二个共轭，范数上界取共轭列向量即相同。

图的边需 \(k=q_2 L,l=q_2 M,k'=q_1 L',l'=q_1 M'\)。\(l,l'\ne0\)；\(k=0\) 当且仅当 \(k'=0\)，故以下两块互相正交。

* **非零 \(k,k'\)**。置 \(a=k/l,a'=k'/l'\)；两者均不为 \(0,-1\)，且不相等。恢复
\[
 \rho=a'/a,\quad \rho'=\frac{a'(1+a)}{a(1+a')},\qquad
 I=q_1 l(1+a)/a=-q_2 l'(1+a')/a'\ne0 .
\]
这些条件反过来也充分（所有 \(\rho,\rho',h\) 唯一）。在固定 \(I,-I\) 的两侧块内，以 \((q_1,q_1/a),(q_2,q_2/a')\) 为坐标，映射一一对应，且
\[
        h=\frac{q_1q_2}{I}(1/a-1/a').
\]
当 \(b\ne0\bmod d\)，矩阵是在 \(\mathbb F_d^2\) 上 \(e_d((b/I)\det(\cdot,\cdot))\) 的限制（容许取反号；固定块左右顺序）。完整未归一 Fourier 的范数是 d。去掉禁止的等比 \(a=a'\) 行边，误差每行每列最多 \(d-1\) 个模长 1 元素，Schur 费用至多 d。不同 I 块的行、列索引均不交叉。若 \(b=0\bmod d\)，直接度数界 \(d^2\)。
* **\(k=k'=0\)**。此时 \(\rho=\rho'\)，从 \(l,l'\) 恢复 \(\rho=-q_2 l'/(q_1 l)\ne1\) 及 \(h=q_2/l+q_1/l'\)。坐标 \((q_1,1/l),(q_2,1/l')\) 上相位是另一非退化二维双线性 Fourier；仍有完整范数 d。禁条件 \(q_2l'+q_1 l=0\) 给每行每列至多 d，\(b=0\) 同样度数 \(d^2\)。

取回 \(d^2\) 后，对原 \((q,\alpha,\delta)\) 两列阵：
\[
 \boxed{\quad
        \|\mathscr K_{d,b}\|_{\rm op}
          \ll d^3\ (d\nmid b),\qquad
          \ll d^4\ (d\mid b).
       \quad}                                                \tag{3}
\]
始终只需 h 非零；没有删去任何 \(\alpha,\delta\)（包括零），也未假设 Kloosterman 本身是单位参数。等比的禁边与 \(k=0\) 不能丢失：后者对应 \(\rho=\rho'\)，与一般块不竞争范数。

## 3. 真列平方能量及真正得到的全局改进

把 \(W_Q\) 按 \(Q\bmod d\) 汇为 (3) 的输入。异质掩码不从非负性推断。把分离的 (2) 和 d 核公式当作**人工延拓**，对全部 \(Q,P\) 定义它；只在异质处等于真实的完成核。再用 \(\mathbf1_{(Q,P)=1}=\sum_{g\mid Q,P}\mu(g)\)。每个 g 在两侧只限制 \(g\mid Q,P\)，故同一局部算子界仍适用。这样既没有以人工值冒充真实共享右因子，也没有对带符号量放松掩码。

记 \(m_Q(\gamma)\) 为 \(\kappa=\gamma\bmod d\) 的截帽标签数，\(E_Q(d)=\sum_\gamma m_Q(\gamma)^2\)。\((\alpha,\delta)\) 与两份 \(\kappa\bmod d\) 由可逆线性映射互定。逐 Q 的 Weil 与 Cauchy 给
\[
    \|W_Q\|^2\ll S^2 (b,Q) E_Q(d)^2 A^\epsilon.
\]
固定 \(d,g,q_0\) 的列数 \(\ll1+S^2/(gd)\)（\((d,g)=1\)）；汇入模 d 后所需的 Cauchy 费用至多 \(O(S^2/d)\)。对所有 g 的合计只多一份 \(\tau(Q)\)，常数枚因子允许吸收。

对固定 d，
\[
              \sum_Q E_Q(d)^2
                     \ll S^2 H^8/d^2\cdot A^\epsilon.       \tag{4}
\]
确实同一分拆的差分整数 \((\Delta a,\Delta a')\) 落进边长 \(O(H)\) 的指数 d 格 \(t\Delta a-s\Delta a'\equiv0\)。每差分只计 \(O(H^2)\) 对；格的平行线计数给 \(E_Q(d)\ll H^2(1+\mu+1/\lambda)\)，\(\mu=H^2/d\gg1\) 为格矩形面积除以余体积，\(\lambda\) 最短缩放向量。若 \(1/\lambda>X\)，两坐标非零（\(H<d\)），固定 \(t\) 和两短坐标解 \(s\bmod d\)，至多 \(O(S/d)\) 个提升，故此类 Q 总数 \(\ll S^2\mu/X^2\)。平方尾按对数档付 \(\ll S^2 H^4\mu A^\epsilon\)，基线 \(\ll S^2 H^4\mu^2\)。有限分拆用 Cauchy，不增加幂。

对于 \(b\ne0\)，\(\sum_{0<|b|\ll K A^\epsilon}(b,Q)\ll K A^\epsilon\)；限制 \(d\mid b\) 后为 \((K/d)A^\epsilon\)。这按公因子 \(e\mid Q\) 与 \(de\) 的倍数个数，零 b 不参与。代入 (3)–(4)，并乘完成因子 \(1/K\)，\(d\nmid b\) 与 \(d\mid b\ne0\) 各合计至多 \(S^6 H^8 A^\epsilon\)（每固定 d,u,u'）；后者多一 d 的算子费用恰由其真实档数抵消。

在 \(b=0\)，(2) 是 \(c_Q\)。同列每模 d 的 \(\kappa\) 类至多 \(O(H)\) 个标签，因为 \(a\) 给定就至多一个 \(a'\)（有限分拆同样）。故固定 \((\alpha,\delta)\) 的 Cauchy 损失至多 \(O(H^2)\)。对每个指定四频率，两个整数 \(u'a-u a'\)（分别来自两槽）均非零，因为 \(u,u'\) 不同真素数、\(0<|a|,|a'|\ll H\ll u,u'\)。Ramanujan 平方按平方自由除数展开：
\(\sum_{s\asymp S}|c_s(D)|^2\ll S^2 A^\epsilon\) 对 \(D\ne0\)，因 \(|c_s(D)|^2\le\sum_{e\mid(s,D)}e^2\)。因此所有 Q 的 \(\|W_Q\|^2\) 和至多 \(S^4H^6 A^\epsilon\)。汇入模 d、用 (3) 和 \(1/K\)，这一档至多 \(d^3 S^6H^6/K\ll S^6H^8\)。这里不准用在 \(u=u'\) 的差为零频率。

综上，(1) 中不同 u 的**已完成 h 相关**按 Q,P 合计，绝对值至多 \(S^6H^8 A^\epsilon\) 每个 d,u,u'。若先在每一标签对上用独有 Weil 及 d 局部完成 RMS 再加总，在 d 分子单位的通行支路只能得 \(d^{3/2}S^6H^8 A^\epsilon\)；所以这里真正跨列汇总省掉 \(d^{3/2}\)，不是单对标签改写。代价仍不够：(1) 的共同前因子和 \(K^2\) 乘回、所有 d,u,u' 合计后，这部分界为 \(N^4 K S^{10}H^8 A^\epsilon\)，而随机尺度的行能量总量为 \(N^4 K S^8 H^4\)。余缺 \(S^2H^4\) 清楚保留。局部与全局所用标度见[有限复验](check_4718_shared_d_fourier_operator.py)。没有宣称当前完整 Gram 的非匹配项已付，也没有从人工延拓得到真实共享小因子估计。
