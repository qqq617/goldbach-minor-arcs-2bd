# 47.18：不对称双内列判据估完全 34 原盒

**结论。** 在 [甲乙组原盒规约 (4)](2026-12-16-complementary-coverage.md) 的同一 47.18 固定局部盒中，唯一剩余 \(\mathcal T_{34}\) 达到所需逐点对数精度。因而该局部盒不再只余一个有号目标；在原书面输入下整盒已覆盖。没有宣称其它诊断点、所用判据之外的邻域、冻结命题或 Lean 形式化闭合。

此处应用并独立核对了另一分支的[不对称判据 J（「两份内列不同比例」）及其输入 I](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md)。J 提供新的解析估计；此前本分支在 \(l=Dj\) 图上的短频、低导子和单位切除不和此结果累加。

## 1. 原权恰适用 J

原规约 (4) 给 \(\mathcal T=-\mathcal T_{34}+O_J(A(\log(2A))^{-J})\)。在 34 中 \(b_{\rm orig}=D V_0\) 为两个严格有序的真素数，\(D\) 在 3 号带，\(V_0\) 在 4 号带；截断 Möbius 和恰为 1。保留负号、\((n b_{\rm orig}e,A)=1\)、原单位中心、\(\log(DV_0)\) 和 \(\mu(e)\)。令
\[
 U=Y,\quad m=XZW,\quad l=D,\quad t=V_0 e,\quad
 B\asymp e,\quad R=1 .
\]
真实有限比较先按 #306 §4 分离，真项和中心用同一分离；\(\log(DV_0)=\log D+\log V_0\)。首份将整个 \(V_0e\) 作为不拆的内整数；第二份取 \(b=e,r=V_0\)，给出同一个权的真实标签，而非先相消后更换权。因为 \(e\ll A^{.062}\) 而 \(V_0\) 指数在 .28 以上，该标签有唯一大素数 \(V_0\)。不引入独立素数假设到 \(e\)，也不需要 §4 的 \(j<A^{.001964}\) 窄化。

沿 J 与 [#417 §§2–4](../codex/417-a-marked-prime-in-any-short-product.md)、[#476 §2](../codex/476-a-short-right-factor-beyond-the-old-diagonal.md) 的同一初次方差。小共享 \(\delta\ll(\log A)^C\) 全在 \(e\) 因子中；若共享真 \(V_0\) 则已经在原大 \(\delta\) 支支付。除掉 \(\delta\) 后 \(r=V_0\) 仍是真素数；只容许原有余尺度的对数变化。因 \(g\ll F\ll r\)，J 中 \((g,r)=1\)。设 \(N\asymp U\)、\(P\asymp l\)、\(M\asymp m\)、\(H=(\log(2A))^C PS^2/M\)，\(C=NS,\ C_0=NS/B\)。下用 \(\lesssim_*\) 表示可预留任意小幂的上界。

## 2. 审计 J 的两份不同表示

在固定共同模式，真实行 \(c=ur,\ x_0=Ag\bar d\bmod c\)（\(d\) 是另一左素数，不是表中的 \(D\)），\(u-d=l\delta g\)。各 \(c\) 读回 \(u,r\)；同一 \(x_0\) 的交叉乘积差 \(\ll FN<c\)，故恢复相同既约 \(g/d\)；\(\ell\) 随之确定。原选中的 \((c,x_0)\) 有 \(\lesssim_* C_0N\) 个，外位置再乘 \(B\)。保留内共同系数 \(z_{v,j}\) 与 \((v,cb)=1\)。先对原外位置 Cauchy，再把模 \(c\) 的真实 \(x_0\) 补满模 \(cb\) 的所有 \(b\) 个提升，只提高已经非负的平方 \(W\)。于是 \(|\mathcal R|^2\lesssim_* C_0 NB\,W\)，其中 \(\mathcal R\) 是 J 的原非零频率和，目标为相对 \(C^2\) 省幂。

展开提升和给精确因子
\[
 b\,\mathbf1_{b\mid j_1w-j_2v}\;
 \mathrm e_c\!\left(\frac{j_1w-j_2v}{b}\,x_0\,\overline{vw}\right).
\]
此处不用假设 \((b,c)=1\)。零差标签按 \((v,w)\) 合计至多 \(\lesssim_* SH\)：固定 \(v,w\) 的非零对数至多 \(O(H(v,w)/S)\)，若上界短于一个整数步则为空。故其 \(W\) 相对 \(C_0 N B S^2\) 的费用为 \(\lesssim_* BH/S\)。

非零差令 \(j_1=\alpha i,\ v=\alpha R_1s_1,\ j_2=\beta j,\ w=\beta R_1t_1\) 为真约分，\((s_1,t_1)=1\)， \(\Delta=i t_1-j s_1\ne0\)。保留 \((b,vw)=1\)，得到 \(b\mid\Delta\)。再令
\[
 d_0=(R_1,\Delta/b),\quad Q=(R_1/d_0)s_1t_1,\quad k=\Delta/(bd_0).
\]
则 \((k,Q)=1,\ 0<|k|/Q\lesssim H/(BS)\)；\((c,vw)=1\) **恰等价**为 \((c,Q)=(c,\alpha\beta d_0)=1\)。后一个门只在固定 \(d_0\) 的正二次矩里放去。因而可在同一 \(c\) 上形成共同的 \(k/Q\) 表，不需要假设完整真实行在模 \(b\) 上均匀。

## 3. 实际有理表的加权能量

核对 I(7) 在这里的尺度：固定 \(\alpha,\beta\)，对 \(R_1\sim R_*,d_0\sim D_*\) 分倍区间。对给定 \(Q\)，三因子 \((R_1/d_0,s_1,t_1)\) 的表示数仅除数级。固定三因子及 \(d_0,k\)，记录由 \((i,b)\) 唯一决定，满足 \(i t_1\equiv b d_0 k\bmod s_1\)。这是行列式 \(s_1\) 的齐次二维格。若有两个独立方向，\(|i|\lesssim H/\alpha,\ |b|\lesssim B\) 的实际格点数至多 \(O(B H R_*/S)\)：缩放成有界矩形，以第二逐次极小值在矩形内吸收加一项。对所有 \(d_0,k\) 的首记录至多 \(\lesssim_* H^2/(\alpha\beta)\)，因为非零 \(\Delta\) 已确定，\(b,d_0\) 都由其除数控制。

碰撞若共线，令 \(b_\nu=b_*m_\nu\) 并令 \((m_1,m_2)=1\)，整数 \(i_\nu=m_\nu I,\ j_\nu=m_\nu J\)；\(I t_1-J s_1=b_*d_0k\ne0\)。给定 \(I,J\) 仍只付除数级。\(b_*\sim T\) 时两对标签数至多 \(\lesssim_* (HT/(\alpha B))(HT/(\beta B))(B/T)^2=H^2/(\alpha\beta)\)。原 \(i,j\) 均非零，短到不足整数的区间为空。于是每个三因子对的总能量是 \(\lesssim_* H^2(1+BHR_*/S)/(\alpha\beta)\)。

\(Q\lesssim S^2/(\alpha\beta R_* D_*)\)；按 I 中同一有序素因子计数平均 #571 的阶乘权和固定除数幂，**不**逐点宣称阶乘为小幂。乘 \(d_0\) 之间 Cauchy 的 \(D_*\)，得到加权能量
\[
 \lesssim_* \frac{S^2H^2}{\alpha^2\beta^2}(1/R_*+BH/S)
 \lesssim_* \frac{S^2H^2}{\alpha^2\beta^2}.
\]
因此 [#578 §1 乘法特征变换之前的加性二次矩](../codex/578-rational-differences-in-primitive-characters.md) 以分母上界 \(O(S^2)\)、尺度比 \(BS/H\) 给
\(\sum_{c\sim C_0}\sum_{x\bmod c}^*|\mathcal L_c(x)|^2\lesssim_*(C_0^2+S^3H/B)S^2 H^2\)。\(\alpha,\beta\) 的范数三角仅付调和和。对实际行 Cauchy，乘回提出的 \(B\)，并加入零差：
\[
 \left|\frac{\mathcal R}{C^2}\right|^2
 \lesssim_* \frac{BH}{S}+\frac{H}{\sqrt{BS}}+\frac{H^{3/2}}N .
\]
这是独立的上游估计；没有导入后来高 AP 余项或其放宽后的权。

## 4. 闭框指数及回代

围住原 47.18 盒与整个 3 号带，按 \(10^{-6}\) 单位用
\[
 y\in[266975,267177],\quad \pi\in[498325,498527],\quad
 \eta\in[61649,61851],\quad d_D\in[211499,215501].
\]
设 \(q=\pi+\eta,\ f=y-d_D,\ \nu=y,\ \sigma=q-d_D,\ \lambda=\eta,\ h=2q+f-1\)，均还原为实际指数。16 个精确端点给
\[
 \begin{array}{c|r}
 \text{需为正的量}&\text{最小值}\\\hline
 f&.051474\\
 .1336-f&.077922\\
 2-3(\nu+\sigma)&.151832\\
 \sigma-h-\lambda&.110594\\
 \sigma+\lambda-2h&.057862\\
 2\nu-3h&.005052
 \end{array}
\]
且 \(.559974\le q\le .560378\)。上述三个平方项至多 \(A^{-.110594}, A^{-.028931}, A^{-.002526}\)（先不计预留小幂）。原 \(\mathcal R/C^2\) 指数至多 \(-.001263\)。选较小固定负幂支付模式、尺度、对数和尾。按原方差，\(m\)-Poisson 的因子 \(M/(PS^2)\) 把 \(C^2\) 换回 \(MN^2/P\)，再乘 Cauchy 的 \(MP\) 恢复方差尺度 \((MN)^2\)。故得到 34 原权的逐点 \(O_J(A(\log(2A))^{-J})\)。

[有限检查](check_4718_asymmetric_j_34.py)独立复跑 16 个端点、50,672 个提升格（其中 23,984 个 \((b,c)>1\)）和 7,047 个真约分例。它不替代 I/J、#417、#476 或 #578 的解析输入。这里关闭的是指定原局部盒的剩余形状，不是整个冻结命题。
