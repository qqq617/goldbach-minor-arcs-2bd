# 47.18：真实短帽的实桶占位与共同 d 完成

接[共享 d 的 Fourier 算子](2026-12-16-4718-shared-d-fourier-operator.md)及[端点短帽格](2026-12-16-4718-shared-d-window-norm.md)。仍只估完全异质、标记 \(j=uh\)、\(d\nmid h\)、\(u\ne u'\) 真素数的同一个已完成 \(h\)-相关。保留此前的 \(K^{-1}\widehat v(b/K)\) 与人工延拓容斥。本文在 \(b\) 和右端点全合计之后，使用实际窄实桶；再小一固定幂，但仍不是 Gram 主块的付款。

记 \(\xi=d/K,\ B=S/H_0,\ U_B=1+B^2/S,\ Z_*=S/(dF)\asymp S^2/K\)，取门槛 \(X=( (S/d) Z_* )^{1/3}\)。独立框上 \(1\ll Z_*\ll X\ll S/d\)，且 \(S/(dX)\ll F\ll R\)。以下所有截帽 \(A^\epsilon\) 只损一次可预留的小幂，故书写自然尺度。

## 1. 真活动端点的实角坏集

若一侧有限态为 \((q,a,I)\)（或 k=0 对应的 \((q,t)\)），则 \(Y_d,Y'_d\) 已定。右端点为 \(x\bmod Q,\ Q=st\)。在另一列的某槽 \(t\) 及短代表给定时，\(x_t\) 模 t 固定；若 \(x/(st)\) 落在包含 \(\theta\) 的 \(\xi\)-桶，必要
\[
      \|\theta s-x_t/t\|\ll \xi s\asymp1/F .
\]
若同时 \(s\bmod d\) 指定，这是长 \(S/d\) 的一条整数进程。尺度化整格的仿射矩形计数给 \(O(1+Z_*+\lambda_1^{-1})\)，其中 \(\lambda_1\) 是齐次格的短向量。故将 \(\theta\) 称为坏，若存在
\[
   1\le h_1\ll S/(dX),\qquad \|h_1d\theta\|\ll 1/(FX).       \tag{1}
\]
在不坏桶内用一个不坏点作参照，其余点偏移 \(\ll \xi\)，只改变进程误差的常数（在 (1) 中预先放大常数），所以任意偏移、指定余类的候选 s 至多 \(O(X)\)。同样适用 s,t 互换。短齐次向量不能只有竖坐标：缩放后一步长度 \(\asymp F\)。

关键是估**实际四帽活动位置**的坏点数，不是所有 x 的坏点比例。固定 \(d,u,u'\) 和 \(h_1\)，令 \(n=h_1d x\bmod Q\) 的居中整数，要求 \(|n|\ll Q/(FX)\)。因 \(h_1\ll F\ll R\) 且 d 不整除 Q，置换准确。原 \(d\)-FFT 打开的两份短代表，各以共同 \(Y\bmod d\) 写 \(y_i=Y+d j_i,\ i=s,t\)，条件
\[
    y_i\equiv Ah_1d/(u n)\pmod i
\]
（第二份换 \(u'\)、独立共同 \(Y'\)）。计数用正光滑帽 \(V_i((j_i+Y/d)/(i/H_0))\) 覆盖实际截尾（小幂伸缩可统一吸收）。对一个槽用模 i 的加性 Fourier：
\[
 \frac1i\sum_{\lambda\bmod i}
 e_i\!\left(\lambda\!\left(\frac{Ah_1d}{un}-Y\right)\right)
 \sum_j V_i((j+Y/d)H_0/i)e_i(-\lambda d j).
\]
内 Poisson 的 \(e_i(\lambda Y)\) 精确消去外端的 \(e_i(-\lambda Y)\)。置 \(a_i=m i+\lambda d\)，剩 \(\widehat V_i(a_i/H_0)e_d(mY)\) 和 \(e_i(Ah_1 a_i/(un))\)，因子 \(1/H_0\)。平移相位和正负号均按 \(\widehat V(\ast)=\int V(t)e(-t\ast)dt\)。所以第一份合计 Y 完全强制 \(a_s/s+a_t/t=0\bmod d\)，并乘 d；第二份同样。各 \(|a_i|,|a_i'|\ll H_0 A^\epsilon<d\)，衰减尾可取任意负幂。

完成 n 的逆相位模 Q，其参数为 \(Ah_1(u'(a_st+a_ts)+u(a_s't+a_t's))/(u u')\)。全零参数的频率四元组按所有 Q 合计 \(\ll S^2 A^\epsilon\)：除全零四元组外，\(D_i=u'a_i+ua_i'\) 两个整数都非零，因为左真素数大于帽尺度，且一个槽全零时两个 d 约束强制另一个槽全零。参数零要求 \(s\mid D_s,\ t\mid D_t\)，各除数级；所有短四元组数 \(H_0^4\ll S^2\)。故区间零参数费用为 \((d/H_0^2)^2 S^2 Q/(FX)\)。

非零参数用不完全逆和的通常 Fourier 完成与 Weil，费用 \(\ll S\sqrt{(D_s,s)(D_t,t)}A^\epsilon\)。两份 d 约束使
\(a_s a_t'-a_s'a_t=0\bmod d\)，至少一份不全零并固定 \(t/s\bmod d\)。可用频率四元组数 \(\ll H_0^4/d\)：按 \(a_s/a_t\bmod d\) 的矩形本原格计数，短向量阈值 \(T_0\) 的类数 \(\ll H_0^2/T_0^2\)，对第二矩分档；基线 \(H_0^2/d\gg1\)，一份零的 \(O(H_0^2)\) 也更小。对固定非零 \(D_s,D_t\)，展开根号 gcd 为其除数上的 \(\sqrt{g_i}\) 和。\(g_s,g_t\) 固定时，由 t 的 d-类或反向 s 的 d-类，带 \(\sqrt{g_sg_t}\) 的模数组数至多
\[
 \sqrt{g_sg_t}\min\left\{\frac{S}{g_s}\left(1+\frac{S}{d g_t}\right),
                          \frac{S}{g_t}\left(1+\frac{S}{d g_s}\right)\right\}
       \ll S^2/d+S\ll S^2/d .
\]
因此根号 gcd 的总合计 \(\ll S^2H_0^4/d^2\cdot A^\epsilon\)，净误差 \(\ll S^3 A^\epsilon\)。这一步绝不能把单一 Q 的相位误差对所有真上游标签逐个相乘。

每个 h₁ 的活动位置计数遂为
\(\ll d^2 S^4/(H_0^4 FX)+S^3\)。合计 (1)：
\[
 P_{\rm bad}\ \ll P_0\left(\frac{Z_*}{X^2}
                       +\frac{H_0^4}{d^3X}\right) A^\epsilon,\qquad
        P_0=\frac{d^2S^4}{H_0^4}\asymp d^2 S^2 U_B^2.        \tag{2}
\]
一般位置总数 \(\ll P_0 A^\epsilon\) 也直接来自前稿短交格 \(\sum_i L_i^2\)（两频率有 \(d^2\) 种）。四帽计数在同一 x 上；即使出现多个 d-状态也按位置重数保留，不要求所谓 good d 唯一性。

## 2. 完成 b 的真实配对：实桶与有限邻接同时保留

在前两稿的二维 d-Fourier 后打开 \(x_Q,x_P\)，暂不将第二侧反射：原右端相位因子为 \(e_Q(b x_Q/d)e_P(b x_P/d)\)，两侧帽一侧共轭，但上界只用模长。共同算子的未归一图给 \(e_d(bh)\)。两次 \(d^{-1}\) 帽展开与算子的 \(d^2\) 正好相消。由整数 b-Poisson 与加性互反，
\[
 \frac1K\sum_{b\in\mathbb Z}\widehat v(b/K)
      e\!\left(b\!\left[\frac{h}{d}+
                    \frac{x_Q\bar d}{Q}+\frac{x_P\bar d}{P}\right]\right)
  =\sum_{m\in\mathbb Z}\mathbf1_{h\equiv z+z'-m(d)}
        v\!\left(\frac Kd(\theta+\theta'-m)\right),          \tag{3}
\]
其中 \(\theta=x_Q/Q,\ \theta'=x_P/P\in[0,1)\)，
\(z=x_Q\bar Q\bmod d,\ z'=x_P\bar P\bmod d\)；对偶 Fourier 号若换，直接换 b 的整数遍历，v 取偶。因为 \(\bar d/Q\equiv-\bar Q/d+1/(dQ)\)，式 (3) 的 h 类符号可直接核对。仅 \(m=0,1,2\) 留中心贡献，余部由足够高阶 v 衰减；不把真实短 \(\theta\)-窗换成完整有限域平均。

在非零 k 的 I/−I 块，用该稿符号 \(q=Q\bmod d\)、\(a=k/l\)、\(R_1=q/a\)（这里 \(R_1\) 是域元素）：
\(h=(R_1 q'-q R'_1)/I\)。k=0 块以 \((q,1/l)\) 得另一非退化二维双线性形式，不需要 I。于是在每对相应实桶内，(3) 的有限邻接为
\(\mathbf1_{\mathfrak b(\mathbf x,\mathbf x')=z+z'-m}\)，\(\mathbf x\in\mathbb F_d^2\)。其**均值**是每项 \(1/d\)；在 z 的单位化加性 Fourier 中，所有非零模式的矩阵恰为二维有限 Fourier，范数 d（左右符号不重要）。这给真实实桶上的中心算子，而非对各点假设独立。当前求的是绝对上界，可在取帽模长后补齐非零 k 块原禁止的等比边和 k=0 块的 \(\rho=1\) 禁边，因 v 非负（不同 k 块仍分别计）。等价地，v 在一对实桶内可以用其光滑 Fourier 分离；其参数是两单侧桶坐标之和，固定偏移的积分 \(\ell^1\) 随桶距离任意多项式衰减。此处只需用同样衰减的非负上包络：对每个 \(m=0,1,2\)，相配桶权的行列和 \(O(1)\)；故两侧能量可在所有桶上作 Cauchy，不按桶数付费。

固定 I（或 k=0 块）、一个实桶、以及 \((q,a)\)（k=0 用 \((q,l)\)），两个 d 类 \(Y_d,Y'_d\) 已从 Fourier 图固定；**不限制 z** 来估顶点重数。每个槽的候选位置数至多 \(L_i\)，按档 \(L_s\asymp D_1,L_t\asymp D_2\)。低档 \(D_i\lesssim U_B\) 有至多 \(O(S)\) 个分母；高档有 \(\ll B^2/D_i^2\)，见端点短格稿。若有不坏点，取它为桶中心参照；从 t 的一个位置出发，至多 \(O(X)\) 个合适的 s 及每 s 至多 \(D_1\) 个位置。从 s 出发完全对称。右 \(x_Q\) 由两槽的 CRT 唯一恢复。故每一档的边数
\[
 \ll X D_1 D_2\min(\#s,\#t)\ll X S U_B^2.
\]
说明两个高/低情况：若较大 \(D_i\) 高，选其一侧作起点，\(D_1D_2\cdot B^2/(\max D_i)^2\le B^2\le SU_B^2\)（允许另一个是低档）；若两者低，直接 \(S U_B^2\)。同一式在坏类用 \(S/d\) 代替 X，因为其中一份分母已定时另一份只有固定余类 mod d。少量短档都并入 \(A^\epsilon\)。于是对每个对应实桶、有限 \((q,a)\)（不限制 z）的最大重数
\[
     m_{\rm good}\ll X S U_B^2,\qquad
     m_{\rm bad}\ll(S/d)S U_B^2.                           \tag{4}
\]

归一化帽幅度 \(H^4\) 后，以分到有限 \((q,a,z)\) 的位置数作非负向量。中心图的 d 范数乘两侧 \(\ell^2\)，按 (4) 有 \(\sum_{\rm bins}\|f\|_2^2\le m_{\rm type}P_{\rm type}\)。均值图的 \(1/d\) 乘两侧 \(\ell^1\)；虽然 z 有 d 类，**(4) 已经合计 z**，故每块的总质量至多 \(O(d^2 m_{\rm type})\)（只数 \(q,a\)），最终同样至多 d 倍两侧 \((m_{\rm type}P_{\rm type})^{1/2}\) 的乘积。这样 good–good、bad–bad、两个交叉各按同一有限反射（或未反射的 I/−I）图持有平方根预算，未以其中一边的好点代付另一边的坏点。人工延拓的异质容斥可逐公因子分组套用：每组位置向量是原集合的子集，(4) 不变，\(\sum_g P_{g,\rm type}\ll P_{\rm type}\) 因同一列只有有界多个指数因子；交叉在 g 上 Cauchy 即可。不把任何实际共享相位替换成这个人工值。

## 3. 账本

相对前稿同一完成相关的 \(d^2 S^4 H^8 U_B^4\)，两类平方费用分别乘 \(Xd/S\)、\(Z_*/X^2+H_0^4/(d^3 X)\)，交叉乘几何平均。选定 \(X=((S/d)Z_*)^{1/3}\) 使主要两项相等；后一个误差指数至多 \(-.151703666\ldots\)。主因子
\[
                 \frac{Xd}{S}
                    \asymp \left(\frac d{SF}\right)^{1/3}
                    \le A^{-.041680666\ldots}.
\]
这是使用真实 \(x_Q/Q\) 窄桶和带相位 b 的 Poisson 后得到的行长节省，优于只对 b 求边际。经前稿不变的 \(K^2(L_*/K)\) 及外 \((d,u,u')\) 总标签，随机尺度比较**仍超** \(A^{1.224473333\ldots+O(\epsilon)}\)。这不等于已付的原方差百分比；标记背景、同 u、d 轴与真正非配对主块仍需各自估计。[有限核对](check_4718_shared_d_real_bins.py)包含移位 Fourier 恒等式、实 CRT、有限域均值及全部所用顶点。
