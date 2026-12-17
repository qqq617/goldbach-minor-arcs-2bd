# #478 低 D 的另一原分组：用物理双中心估真素数倍频

在 #478 已恢复原修正的同一高左、低 D 实际小框，改取真 \(U=P_aP_bP_c\sim N,\ l=V e,\ t=D\sim S,\ m_{\rm orig}=P_dP_k\)，右 \(D,V\) 为此处的真素数。仍在首次平方前分离 #306 的原端点、顺序与截权，保留原 \(\mu(e)\) 及修正的整体符号。相对中心 \((a,b,c,\pi,\eta,j_R)=(146161,147033,147325,499179,60769,147650)\cdot10^{-6}\) 各容许 \(5\cdot10^{-6}\)（并仍取真实源交集）。设 \(\nu=a+b+c,\ q=\pi+\eta,\sigma=j_R,\ f=\nu-q+\sigma,\ h=\nu+q+\sigma-1,\ \iota=2\sigma-h\)，以及 \(F=A^f,H\asymp_{\log}A^h,J=S^2/H\)。真实角点有 \(H>S\)，本稿**不**通过先扩大原 m 帽来改变它。

以 [#417 §§2–4](../codex/417-a-marked-prime-in-any-short-product.md) 及 [#476 §2](../codex/476-a-short-right-factor-beyond-the-old-diagonal.md) 到原线性非零频的书面输入为前提，不使用 #476 最终覆盖判据。\(P=l\) 的尺度严格小于 N，最小左素数指数大于 f，\(\nu+\sigma<2/3,\ 1.5(q+f)<1\)。两真右内素数同尺度，非相等时小公因子即一，相等者归原大公因子；真左右不同尺度，左右素数不混同。原 \(u,d\sim N,\ u-d=lg>0,\ g\le F\)，若共素因子需整除 g，故两份互素。原共同光滑模式的右系数 \(\lambda_r,\beta_s\) 保持，归一为 \(N^2S^2\)。本注只付该**原线性和**的 \(s\mid a_{\rm freq},\ a_{\rm freq}\ne0\) 支。

## 真倍频就是一侧物理均值

取 \(lY_0\equiv A\bmod d,\ 0\le Y_0<d,\ m_0=(A-lY_0)/d\)，令
\[
 Y_i=Y_0+di,\quad m_i=m_0-li,\quad Z_i=g m_i-Y_i=Z_0-ui .
\]
则 \(uY_i+dZ_i=Ag,\ um_i=A+lZ_i\)。对 r,s 原不同真右素数，\(r\mid Y_i,\ s\mid Z_i\) 定出一个真 \(i_0\bmod rs\)；\(dZ_{i_0}\equiv Ag\bmod ur\)，故 \(Z_{i_0}/s\equiv Ag\overline{ds}\bmod ur\)。由 Poisson（若采用相反变换符号，数字反射）原补零频率和恰由
\[
 H\sum_i\mathbf1_{r\mid Y_i}\mathbf1_{s\mid Z_i}\,
          \widehat\psi(H(i-Z_0/u)/(rs))
\]
得到。把 \(s\) 门换 \(1/s\) 恰取原 \(s\mid a_{\rm freq}\) 的频率；这是 i 的完整有限 CRT 投影，不是用平均猜相位。再写 \(\mathbf1_{r\mid Y_i}=1/r+D_r(Y_i)\)；两个常数的和精确为补入的 \(\psi(0)\)，因 \(rs/H\to\infty\) 且原 \(\psi\) 紧支，故原去零之后只剩 \(D_r(Y_i)/s\) 的单中心。

## 真单中心

取 \(M=JA^{.000025}\ll S\)，余尾在取符号前由 Schwartz 任意负幂支付。以 \(r/S,s/S,Z_0/(uJ),i/J\) 的真实实模式分离帽（\(Z_0\ll_*NJ\)，用 \(AF\asymp N^2J\)）；留固定 i 帽的总变差。非活跃 s 和 \(\sum_{s\ne r}\beta_s/s\) 由共同和减去其 \(r\) 项并回活跃系数，不误纳 \(r=s\)。第一投影为 \((d,Y_0)\) 的单位坐标：由 \(l\equiv A\bar Y_0\bmod d,\ P\ll N\) 恢复有限 l，余 g 至多 \(O_*(F)\) 重数。若用反向投影，则 \((u,Z_0\bmod u)\) 上 \(l\equiv-A\overline{Z_0}\bmod u\)，同理。原位置总数 \(O_*(N^2)\)，因非零差读出 g 为除数。投影轴不允许 \(Y_i=0\)（否则 \(d\mid A\)）。

沿[协作分支 31.16 双素 #4 的单中心法](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/bca48070133b07ac847576388794db30b33daf85/collab/dot/2026-12-16-first-box-handoff.md)，对真位移区 \(O(M)\) 最大区间：赋予 z 共 M 个代表 \(z+jn\)，在固定更宽窗口作二分。长度 V 的节点，每真右素数的斜率剖面在单位有限斜率上平均为零、二次均值 \(O(V/S)\)（全长 \(O(M)<r\)，无重复）；无穷点补零。用 #520(2) 与 #572(1) 在 \(\operatorname{diag}(\sqrt M,1/\sqrt M)\) 的 \(O(N\sqrt M)\) 半径，六次量 \(\ll_*(N^2M+S^6)V^3\ll_* N^2MV^3\)。每层 \(O(M/V)\) 个节点，再除 M 个代表，故对真 \((n,z)\) 的最大值六次和 \(\ll_*N^2M^3\)。以位置总数、真实 F 重数作 Hölder，原归一单中心 \(\ll_* F^{1/6}\sqrt M/J\)。64 角点给 \(f\in[.028191,.028251],\,h-\sigma\in[.000442,.000492],\,\iota\in[.147153,.147213]\)，\(2\nu+\iota-6\sigma\ge.142271\)，最紧指数 \(f/6-\iota/2+.000025/2=-.0688605\)。

所以本分组中的原真素数倍频确实可删（在上述书面输入下）。剩余为 s-本原数字的原线性和；**不**等于正二次矩的 B 对角已扣除，不能把异对的谱余量解释成完整低 D 修正闭合。未形式化。
