# 第一盒四活跃：双 Poisson 的全单位、分离斜率余项

这是[近斜率裁剪](2026-12-16-first-box-near-slopes-four-active.md)的换边补充。
给出一个没有右局部非单位轴的**确切新余项**。它仍包含真正的短 \(\ell\) 相位，
没有给出满足四次矩目标的全单位估计。

用此前的 \(D=\prod_{i=1}^4p_i,\ C=NS,\ V=S/H,\ L=CV,\ K=HS^2\)，四色保证四素数互异。
只在原正性处扩大到整数 \(u,r\)；保留 \(u\asymp N<p_i\)、\((u,A)=1\) 和短
\(\ell Z\equiv-A\bmod u\)。按近斜率稿 §1，先付低频原表和已聚合的乘性中心修正，
再对各槽用**两套帽的完整高通差**定义
\[
 B_{p,i}(v)=\theta_{p,i}\frac S p\left[
              \widehat\psi_{p,i}(Hv/p)
            - \frac{H_0}H\widehat\phi_{p,i}(H_0v/p)\right].
\]
允许固定模式 \(\theta_{p,i}\)，但下面在取全平均时*不能*先把两套帽各自的平均宣称为零。
整数 Poisson 给
\[
             \sum_{v\in\mathbb Z} B_{p,i}(v)=0.                  \tag{1}
\]
确实该求和回到 \((S/H)\sum_{a\equiv0\ (p)}\psi^{\rm hi}_{p,i}(a)\)，
整个 \(a\) 支撑短于 \(p\)，而 \(\psi^{\rm hi}_{p,i}(0)=0\)。

## 1. 直接对 \(r,Z\) 双补全

在峰值图中可先去掉 \(p_i\nmid r\) 限制，误差有固定幂余量：
任一新加的项有 \(p\mid r,\ p\mid Z\)（该峰的锁是 \(p\mid Z-u r v\)）。
固定 \(u,r,\ell\)，约 \(S\) 的 \(r\) 仅除数级个候选 \(p\)，且
\(Z\equiv Z_0\bmod u,\ Z\equiv0\bmod p\) 在 \(L\) 窗内给 \(O(V A^\epsilon)\)
个 \(Z\)。因此此支撑至多 \(\lesssim NP S V\)；逐峰锁
\(Z-u r v\ne0\) 仍然成立，四色的峰值绝对和逐表都 \(\lesssim V\)。
相对 \(C^2V^3\) 的绝对代价仅 \(V^2/(FS)\le A^{-.03203}\)（见角点复算）。
不需要 \(r\) 为素数或 \((u,r)=1\)；\(p_i\nmid A\) 仍保留。
这个放宽只在局部 Fourier 改写后的峰值图中作，不会在对 \(r\) 取逆时越过非单位。

固定 \(u,\ell,D,\mathbf v\)，取 \(Z_0\equiv-A\bar\ell\bmod u\)，
\(v_D\equiv v_i\bmod p_i\)。设 \(W(r,Z)\) 为剩余共同光滑权，可以依赖已固定的
\(u,\ell,D\)，在 \(r\) 尺度 \(S\) 和 \(Z\) 尺度 \(L\) 有快衰减。
取标准负号 Fourier 约定。**精确**双 Poisson：
\[
 \boxed{\ 
 \sum_{\substack{r,Z\in\mathbb Z\\ Z\equiv Z_0\ (u)\\
          Z\equiv u r v_i\ (p_i)\ \forall i}}W(r,Z)
   =\frac1{uD}\sum_{\substack{J,y\in\mathbb Z\\ J\equiv y v_i\ (p_i)\ \forall i}}
          \widehat W\left(\frac JD,-\frac{y}{uD}\right)
          e_u\left(Ay\,\overline{\ell D}\right).\ }                \tag{2}
\]
证明：\(Z=Z_0+u t\)，故 \(t\equiv r v_D-Z_0\bar u\bmod D\)。
对 \(t\) 以频率 \(-y\) 作分模 Poisson，给系数 \(1/(uD)\) 和相位
\(e_D(y Z_0\bar u)e(-y Z_0/(uD))e_D(-yr v_D)\)。
前两项由加性互反恰为 \(e_u(-yZ_0\bar D)\)。最后对完整整数 \(r\) 作 Poisson，
只取 \(J\equiv y v_D\) 并得到 (2)。这里没有残余实相位。
例如在所选光滑整数 \(r\) 大帽上，若 \(\partial_r^a\partial_Z^b W\ll_{a,b,B}
M S^{-a}L^{-b}(1+|Z|/L)^{-B}\)，其中 \(r\asymp S\)、\(M\) 包括外 \(r\) 权等的上界，
分部积分给
\[
|\widehat W(\xi,\eta)|\ll_B M S L (1+S|\xi|)^{-B}(1+L|\eta|)^{-B}.
\]
此尺度兼容原帽 \(\widehat\kappa(-KZ/(uD))\)（\(KL\asymp uD\)），也兼容
\(Z/(urV)\) 的共同光滑因子：\(urV\asymp L\)，对 \(r\) 求导产生的多项式增长由
\(Z\) 尾吸收。在有 Mellin 外模式时沿用可积的模式包络。
所以有效 \(J\ll D/S\asymp S^3\)，\(y\ll uD/L\asymp K\)，可按 Schwartz 尾伸缩。
若直接用 \(W(r,Z)=w(r/S)\widehat\kappa(-KZ/(uD))\)（共同的 \(r\) 权照常加入），
则 \(\widehat W(J/D,-y/(uD))=S(uD/K)\widehat w(JS/D)\kappa(-y/K)\)。
故从 Fourier 次序看，这也是撤回外 \(k\)-Poisson、改作 \(r\)-Poisson；
不能单凭改换次序声称产生新的幂节省。

## 2. 精确消去四个局部公共轴，再裁掉近斜率

把四槽的完整峰值乘入 (2)。若任一 \(p_i\mid y\)，则 \(p_i\mid J\)，
其 \(v_i\) 不受任何局部限制，故由 (1) 整项**精确为零**，
包括 \(J=y=0\)。这一步在全 \(v_i\) 求和上做，不能在截尾后声称精确为零。
等价地，在原图定义
\[
 Q_i:\quad \mathbf1_{p_i\mid Z-u r v_i}\ \mapsto\
                 \mathbf1_{p_i\mid Z-u r v_i}-1/p_i .
\]
右式删掉该素数的**零加性频率**。四个 \(Q_i\) 同时作用于原完整求和不改变结果，
而在 (2) 的右边正好选择 \((y,D)=1\)。

现在可以在四个 \(Q_i\) **仍在场**时删近斜率和小斜率，代价与原短掩码的裁剪相同。
为估误差，先按 \(\log D\) 分离原侧共同帽，使各右表系数独立（不要求把双 Poisson 后
的模 \(u\) 相位作这种分离）。对任一限制边 \(|v_i-v_j|\le\Delta\) 的容斥图，展开各
\(Q_i\)。凡把一个未受限制的孤立槽投到 \(1/p_i\)，其峰值全和为零。
对一个两点连通分量，有三种：
* 两边都是真锁：对固定的 \(p_i,p_j,v_i,v_j\) 用模 \(p_i p_j\) 的占位。
* 一边真锁、一边 \(1/p\)：对真锁的 \(p\) 用单素数占位 \(O(NPSV)\)，另色
  \(\sum_p1/p\ll1\)；真锁色有 \(O(S)\) 个候选，并有加权 \(O(V\Delta)\) 对斜率。
* 两边都是 \(1/p\)：两色的素数和均 \(O(1)\)，用原掩码总容量 \(O(C^2V/F)\)，
  仍有加权 \(O(V\Delta)\) 对斜率。

全部三种的 \(L^\infty\lesssim V\Delta\)、掩码 \(L^1\lesssim C^2V^2\Delta/F\)，故掩码
\(L^2\) 平方 \(\lesssim C^2V^3\Delta^2/F\)。两条不交边即使都含一个或两个投均值槽，
仍用两个这样的掩码 \(L^2\)；三、四点分量按最窄尺度和生成树计数，
每投均值的槽以 \(\sum_p1/p\ll1\) 替代非零锁的除数界，其余与[近斜率裁剪](2026-12-16-first-box-near-slopes-four-active.md)同。
选 \(\Delta=A^{.0025}\)，所有图均付得起，最坏仍为 \(-.0062\)。

单槽 \(|v_i|\le\Delta\) 的有约束表，无论是真锁还是 \(\sum_p1/p\) 的均值，
点态均 \(\lesssim\Delta\)。乘剩余三表的 \(L^{2},L^{4},L^{4}\) 可直接支付，
相对 \(\Delta V^{-1/2}(1+S/N)^{1/2}\)；若小斜率和近斜率限制同时出现，
只需按先后一重容斥：近边连通分量里的小斜率指示在绝对计数中删掉，
孤立小斜率顶点保留此 \(\Delta\) 上界。具体地，一个边分量外有一个小顶点，用边的掩码
\(L^2\)、小顶点的 \(L^\infty\) 和余槽完整 \(L^2\)，归一
\(\Delta^2/\sqrt{F V}\)；两个小顶点则用边的 \(L^1\)，归一
\(\Delta^3/(FV)\)。三点分量外再有一个小顶点，乘总容量也仅 \(\Delta^3/(F V)\)。
两不交边及四点分量，小顶点全在已有绝对计数内，无新增费用。
因此同一个投影后的余式可同时要求
\[
       |v_i|>\Delta,\quad |v_i-v_j|>\Delta\ (i\ne j).
\]
全局投影先于任何裁剪；投影后的裁剪项已按上述规则支付。

## 3. 真正余式

在 (2) 的右侧，所有 \(v_i\) 有 Schwartz 尾。截到
\(|v_i|\le(S/H_0)A^\epsilon\ll p_i/2\) 的误差可任意小。
于是 \((y,D)=1\) 以后每槽只有唯一可用的整数 \(v_i\equiv J\bar y\bmod p_i\)；
小斜率裁剪进一步给 \((J,D)=1\)。若 \(J=yv_i\) 作为**整数**成立，则
\(v_j\equiv v_i\bmod p_j\) 对每个 \(j\) 成立，在有效窗内即 \(v_j=v_i\)，
与疏离限制矛盾。所以每条整数锁 \(J-y v_i\) 在真正余项里非零，没有例外零除数轴。

剩余是四素数全异、\((Jy,D)=1\)、各右 \(v_i\) 非零且相互疏离的
**有 \(e_u(Ay\overline{\ell D})\) 的共同 \(J/y\) 比值和**，其中 \(|J|\ll S^3, |y|\ll K\)。
射影范数在物理模数 \(y\) 上变得平滑，但该模 \(u\) 相位仍依赖整个 \(D\)。
不能一面把各右素数的有号和先汇合，一面把此剩余相位当成位置无关的权。
本稿对其无幂节省，不关闭第一盒。

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_symmetric_separated_dual.py}\)
核 CRT、互反相位、Gaussian 双 Poisson 及中心投影；解析估计仍须书面检查。
