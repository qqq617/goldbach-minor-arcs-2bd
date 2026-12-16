# 第一盒四活跃对偶：大公因子 \(\gcd(J,y)\) 可支付

沿用[对称全单位对偶](2026-12-16-first-box-symmetric-separated-dual.md)的实际余式；
这不是物理侧的 \(\gcd(Z,r)\) 裁剪。这里在**同一短 \(\ell\) 相位**下去掉
\(\gcd(J,y)\gtrsim A^{.29010}\) 的光滑倍区间。小公因子、四斜率疏离的有号余项仍未估。

## 1. 精确约分、帽与尺度

置 \(K=HS^2,\ V=S/H,\ L=NSV,\ F=N/P\)。采用对称双 Poisson 的符号
\(e_u(Ay\,\overline{\ell D})\)，其中 \(D=\prod p_i\)（固定四色），保留
\((u,A\ell)=1,\ u<p_i,\ p_i\nmid A,\ (Jy,D)=1\)。原扩大仍允许整数 \(u\)。
右局部峰值 \(B_{p,i}(v)\) 是上稿的两套高通峰之差；有限尾取
\(|v_i|\ll V_0 A^\epsilon\ll p_i/2,\ V_0=S/H_0\)，尾可任意小。仍要求
\(\lvert v_i\rvert>\Delta,\ \lvert v_i-v_j\rvert>\Delta,\ \Delta=A^{.0025}\)。

写 \(g=(J,y)>0,\ y=g d,\ J=g a,\ (a,d)=1\)，使用 \(g\asymp G\) 的光滑倍区间。
此处原右锁变为 \(p_i\mid a-dv_i\)，正因为真项有 \((g,D)=1\)。
保持 \((ad,D)=1\)；\(v_i\equiv a\bar d\bmod p_i\) 与 \(g\) 无关。
整个位置矩形只有
\[
        |d|\ll K/G,\qquad |a|\ll S^3/G                         \tag{1}
\]
（Schwartz 截尾损任意小幂）。没有假定在较小的 \(y\) 壳只用 \(V\) 个 \(a\) 代表。
全部真项上 \(a-dv_i\ne0\)：若某一槽为零，其余槽由 \((d,D)=1\) 及短代表同时等于
该 \(v_i\)，与疏离矛盾。对固定 \((d,a,v_i)\)，每个 \(p_i\) 的非零因数选择至多
除数级，且按单槽峰衰减计 \(v_i\) 的带权总和 \(\lesssim V\)（两个帽尺度分别为
\(V_i=S/H_i\) 和振幅 \(H_i/H\)）。所有被除数均为固定幂高度。

\[
 \mathcal A_D(J,y)=\frac{K L}{uD}\,
     \widehat\Phi_D\!\left(\frac{J S}{D},-\frac{y L}{uD}\right)
\]
表示吸收公共 \(S^2(H/S)^4\) 后的对偶光滑帽。这里原 \(r\) 权为 \(O(S)\)，
\(\Phi_D\) 是按 \(r/S,Z/L\) 缩放的共同帽，可以有可积外模式，剥掉其包络后同样保留
光滑导数。在紧区间 \(\log(D/S^4)\) 对任意固定阶导数有同样 Schwartz 控制；
原 \(\widehat\kappa(-KZ/(uD))\) 满足此条件，若还有 \(Z/(urV)\) 的光滑因子，
因 \(urV\asymp L\) 也不改变条件。对分离 \(r,Z\) 的原大帽，可直接用等价的
\(\widehat w(JS/D)\kappa(-y/K)\)，此时 \(w\) 含尺度 \(S\) 后的 \(r\) 权。
因此下面被估的未正规化和的目标尺度为
\[
          T_0=\frac{N^2 S^4 H^2}{S^2(H/S)^4}
              =N^2 S^4 V^2.                                  \tag{2}
\]

为下面的两次有号汇合，记录一个方差界。固定 \(g\) 或固定 Mellin 模式后，一个完整右色表
\(U(d,a)\) 在每个 \(p\) 是 \(B_p(v)\) 在 \(v\equiv a\bar d\bmod p\) 上的周期化，
乘有界系数；在无穷远点补零。因原右频率非零且短于 \(p\)，这是
[571](../codex/571-primitive-components-at-prime-powers.md) 的本原分量，
有限斜率均值为零；Parseval 给每个分量平方均值 \(\ll 1/H\)，总能量 \(\lesssim V\)。
在 \((d,a)=1,\ |d|\ll D_0,\ |a|\ll A_0\) 的矩形，用行列式为一的长宽形变，
\[
             \sum |U(d,a)|^2\lesssim (D_0 A_0+ S^2)V.           \tag{3}
\]
这是本原射影平方和，直接包括所有整数 \(a\)，不需要先取余数后把实际提升数误算成 \(V\)。
当 \(D_0 A_0\gg S^2\)，Cauchy 给 \(L^1\lesssim D_0 A_0\sqrt V\)。
有限尾截断可在此完整周期化表后做，改动任意小。

## 2. \(u\nmid d\)：光滑 \(g\) 补全和恢复右素数单位条件

固定 \(u,\ell,d,a,\mathbf p,\mathbf v\) 后，移去 \((g,D)=1\) 的**人工延拓和**有相位
\(e_u(A d g\,\overline{\ell D})\)。这里从未在真非单位点给 \(y\) 或 \(g\) 求逆：
延拓中始终使用已经固定的、只依赖 \(a/d\) 的峰值和近斜率掩码，
并且保持 \((ad,D)=1\) 及 \(p_i\nmid A\)。由于 \(u\nmid d\)，模 \(u\) 频率非零；
光滑 \(g/G\) 权连同 \(\mathcal A_D(ga,gd)\) 有 \(G\)-尺度导数（在 (1) 及其 Schwartz
尾上），所以整数 Poisson 以 \(G/u\gg A^{.00005+o(1)}\) 给任意小幂误差。
整个困难是恢复 \((g,D)=1\) 所删的范围。

若 \(G\ge A^{.427}\)，任一 \(p_i\mid g\) 的 \(g\) 候选只有 \(O(G/S)\)（并集用绝对值）。
原右掩码下四枚素数逐 \(v_i\) 以除数界计。原 \(u,\ell\) 取 \(NP\)，由 (1) 得绝对费用
\[
       \lesssim NP\,\frac G S\,\frac{K S^3}{G^2}\,V^4,
       \qquad
       \frac{\text{费用}}{T_0}\lesssim \frac{S^2}{F H G}.
\]
指数 \(2\sigma-f-h-\log_A G=1-2z-\log_A G\le-.0069\)。

若 \(A^{.29010}\lesssim G<A^{.427}\)，则 \(g\asymp G\ll S^2\)，没有两枚不同右素数
同时整除 \(g\)。在 \(G\ll S\) 且壳不及最小右素数时，根本不必补回此差。对删去的 \(p_i\mid g\) 块置 \(g=p_i m,\ D=p_i D_*\)，
\(m\asymp G/S\)。两个连续 Fourier 参数和模 \(u\) 相位都**精确消掉了 \(p_i\)**：
\[
 \frac{J S}D=\frac{m a S}{D_*},\qquad
 \frac{y L}{uD}=\frac{m d L}{uD_*},\qquad
 e_u(A g d\,\overline{\ell D})=e_u(A m d\,\overline{\ell D_*}).
\]
这只是对上面人工延拓中的**被扣差块**作计算。剩下的 \(\Phi_D\) 显含 \(D\) 的光滑依赖、
前因子 \(KL/(uD)\) 及支撑 \(\omega(p_i m/G)\)，在紧区间 \(\log(p_i/S)\)
Fourier 分离。若用分离权，也只需额外分离 \(\kappa(-p_i m d/K)\)。
系数包络可积且统一：\(m\asymp G/S,\ |d|\ll K/G\)，原各帽在相应归一尺度上统一光滑。
它们允许依赖其他已固定变量，不依赖要汇合的 \(p_i\)；固定模式只在该右色加有界系数。

于是对这一色保留有号和，另三色按非零除数锁及峰值绝对和仅付 \(V^3\)。
为保持疏离，在有号色 \(i\) 从完整表剔除围住 \(0\) 与另三个 \(v_j\) 的四个长度
\(O(\Delta)\) 区间；每一删除在点态只付 \(O(\Delta A^\epsilon)\)，由非零除数锁给出。
若 \(|d|=1\) 且 \(|a|\) 在所有短代表共同截尾窗内，则所有合法 \(v_i=a/d\)，没有疏离真项；
在窗外时所有被用于上述截断的 \(a-dv\) 非零。所以此处使用完整周期化表再剔除小区间
不引入未控制的零除数项。尾仍任意小。因 \(\Delta\ll\sqrt V\)，对该色用 (3)，在
\(D_0=K/G,\ A_0=S^3/G,\ D_0 A_0\gg S^2\) 上得 \(L^1\lesssim D_0 A_0\sqrt V\)。

此时可另外在 \(\ell\) 上取真正的完成节省，因为取消了有号色的 \(p_i\) 后，
\(\ell\)-相位不再依赖要汇合的素数。所取共同 \(\ell\) 权是在**原非负四次矩**处
选定的一套短整数光滑大帽，保留 \((\ell,u)=1\)；不是对任意已展开的有号 \(\ell\)
权作点态放大。耦合的共同光滑帽先在 \(\log(p_i/S)\) 反演。具体地，令
\(x=\log(p_i/S),\,t=\ell/P\)。在 \(x\) 的固定紧区间取截断，标量对
\(\partial_x^j\partial_t^k\) 的任意固定阶导数一致有界：如
\(p_i m/G\asymp1\)、\(|p_i m d/K|\ll1\)，归一的双 Fourier 参数已经取消了 \(p_i\)；
若 \(\Phi_D\) 显含 \(t\)，使用共同光滑帽的统一 \(t\) 导数。
在 \(x\) 分部积分后，第 \(\xi\) 模系数的各阶 \(t\) 导数都
\(O_{k,B}((1+|\xi|)^{-B})\)，故 \(\ell\) 完成包络一致。对固定
\(m,a,d,\mathbf p_*,\mathbf v_*,\xi\)，已汇合色的表只依赖这些量而**不依赖**
\(u,\ell\)；在此层级上先估 \(\ell\) 完成，再对 \(u\) 取绝对值的平均。
因此不会把任意 \(d,a\) 依赖的 \(K_u\) 当成独立同权扔到 \(d,a\) 和外。
对 \(b\equiv A m d\,\overline{D_*}\pmod u\)，
带此类权的完成是
\[
 \frac P u\sum_{j\in\mathbb Z}\widehat w(jP/u)\operatorname{Kl}_u(j,b).
\]
用一般整数模的 Weil 界
\(\operatorname{Kl}_u(j,b)\ll\tau(u)\sqrt{u}\sqrt{(j,b,u)}\)。
在 \(j\ne0\) 时，\(\sum |\widehat w(jP/u)|\sqrt{(j,b,u)}\lesssim u/P\)：
按 \(t\mid (j,u)\) 放大，任一窗 \(0<|j|\ll T u/P\) 中
\(t\mid j\) 候选为 \(O(Tu/(Pt))\)，没有整数原点的额外 \(1\)，合计
\(\sum_{t\mid u}t^{-1/2}\) 及 Schwartz 尾。非零频总费用 \(\lesssim \sqrt N\)。
\(j=0\) 的 Ramanujan 费用 \(\lesssim (P/u)(u,b)=(P/u)(u,md)\)；
固定非零 \(md\) 后 \(\sum_{u\asymp N}(u,md)\lesssim N\) 由逐 \(t\mid md\) 的倍数计数，
故这一零频在所有 \(u\) 上费用 \(\lesssim P\)。这里 \((u,A D_*)=1\)，
所以即使 \(u\) 为整数也不需要 \(u\) 的素性或 \((u,md)=1\)。

两个左变量总费用因此为 \(\lesssim N^{3/2}\)，替代 \(NP\)，而有号色系数仍独立于
\(u,\ell\)（尺度均一的完成包络放在外面）。最终
\[
 \lesssim N^{3/2}\,\frac G S\,\frac{K S^3}{G^2}\,V^{7/2},
 \qquad
 \frac{\text{费用}}{T_0}\lesssim\frac{H V^{3/2}}{\sqrt N\,G}.
\]
指数 \(\tfrac12-z+\sigma-q/2-\log_A G\le-.061065\)。
没有把依赖其他三枚右素数的 \(\ell\)-相位挪入已汇合的有号色。

## 3. \(u\mid d\)：真正的同相位轴

此轴模 \(u\) 频率为零，不准用上一节的振荡。非零 \(d\) 固定后 \(u\mid d\) 是除数级，
\(\ell\) 权 \(\lesssim P\)，仍保留 \(g\) 的单位条件（它在每个右色内表现为
\(p_i\nmid g\)）。有 \(D_0=K/G\gtrsim N\) 才有此轴，因而
\(A_0=S^3/G=V D_0\gtrsim N V\)，\(D_0 A_0\gtrsim N^2V\gg S^2\)。
这对包含任何小 \(y\) 壳的整个矩形均成立，且实际 \(d\) 至少 \(u>1\)。
按 \(\log D\) 分离共同光滑帽。包络中的模态系数可以依赖 \(u,\ell,g,d,a\)，
但统一有界可积。在固定 \(g\) 与模式后，色表中的 \(\theta_p\) 只由该模式、
共同右帽及 \(p\nmid gA\) 给出，**不含 \(u,\ell\)**；因为 \(p>u\)，无需放入
额外 \(p\nmid u\) 权。这样 \(u\mid d\) 的因数级重数可放到 (3) 外，绝不先取
随 \(u\) 变化的右谱绝对和。

对六条近边与四个小斜率作有限容斥。无任何边及小顶点时，用任意两色完整有号表
的 (3) 与 Cauchy，另两色逐非零锁付 \(V^2\)，得 \(D_0 A_0 V^3\)。
有一个两点连通分量时，其表点态至多 \(V\Delta\)，余两色若孤立无约束则保留有号
平方和，得 \(D_0 A_0 V^2\Delta\)；若孤立顶点受小斜率约束，其点态 \(\Delta\)
也满足同样或更好的 \(L^2\) 费用。两不交边点态 \(V^2\Delta^2\)；
三点连通分量点态 \(V\Delta^2\)，孤立槽 \(L^1\) 以 \(\sqrt V\) 支付；
四点连通分量点态 \(V\Delta^3\)。连通分量内的小斜率额外指示可在绝对计数中丢掉。
若只有小顶点无边，则仍在最多两个孤立色上用 (3)（小顶点点态 \(\Delta\le\sqrt V\)），
不增无约束费用。因 \(\Delta^2\ll V\)，各图合计仍 \(\lesssim D_0 A_0 V^3\)。
所以同相位轴费用
\[
 \lesssim P G\,\frac{K S^3}{G^2}\,V^3,\qquad
 \frac{\text{费用}}{T_0}\lesssim \frac{P S^2}{N^2 G}.
\]
最坏指数 \(\sigma-2z+q-\log_A G\le-.007315\)。
在 \(\log_A G\ge .29010\) 的各壳把上述三类合并，仍有严格强于 \(A^{-.006}\)
的余量。取光滑分割得到大公共因子裁剪；没有声称在小公共因子上已有足够估计。

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_large_common_factor_dual.py}\)
核右锁、人工延拓的指标还原、模相位消因子、连续两参数代数及闭框指数。
