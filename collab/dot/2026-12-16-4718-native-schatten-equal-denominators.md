# 47.18 原真样本：Schatten-4 与重复整分母的矩形付款

承接[原谱振幅](2026-12-16-4718-native-sample-chi-amplitudes.md)和[全部部分导子](2026-12-16-4718-native-sample-partial-conductors.md)的同一单位物理样本 \(X=Ag/d\)、同一对合法共帽及真实互素内半素数分母 \(s,t\)。角色展开不额外乘 \(A\)。本稿给一条**独立的整本原谱充分条件**，可在四次矩展开中排掉重复整分母 \(Q=st\) 的项（并非物理 J 的两外行 Gram）。**四个整分母不同的有号矩形没有估定**；部分素因子交叠而整分母不同，仍属余项。

## 1. 精确矩阵与真实样本秩

记 \(C=NS,\ \eta=\kappa/Q=(at-bs)/(st)\)，已留 \(Q\) 内本原、\(\kappa\ne0\)，双帽系数 \(C_\eta\) 有 \(\sum_\eta |C_\eta|^2\ll A^\epsilon(SH)^2\)。固定 \(Q,\kappa\) 仅常数种原有序分法；\(|\kappa|\ll SH A^\epsilon<c/2\)。在 \(U_u\times U_r\) 的有理数残余矩阵 \(M_c(a,b)=\sum_{\eta\bmod(u,r)=(a,b)}C_\eta\) 中，只有单位分母、分子；这等价于下述本原角色上原非单位补零，不扩大原系数族。设 \(P_u=I-J_u\)，\(P_r=(I-J_{v_0})\otimes(I-J_{p_0})\)，其中 \(J\) 为局部单位群均值投影。令 \(M'=P_uM_cP_r\)，归一单位群 Fourier \(F_u,F_r\) 给（按特征取正号）
\[
       D=\sqrt{\varphi(c)}F_uM'F_r^{\mathsf T}.
\]
\(D\) 是原分子乘 \(\overline{\chi(Q)}\) 的本原系数矩阵，非本原位置填零。对物理加性表 \(e_c(\eta X)\)，另有可按 \(u,r\) 分开的 Gauss 相位与 CRT 单位因子，其模积为 \(\sqrt c\)；不插额外的 \(\chi(A)\)。

真实样本矩阵 \(\widehat E_c\) 至多秩 \(L A^\epsilon\)：每个实际 \(\ell\) 只给一个左向量，因为 \(X\bmod u=-A/\ell\) 与 \(g\) 无关；剩余的带权 \(g\) 合入右向量。原合法模式外权可以同时依赖 \(\ell,g\)；按 \(\ell\) 分组不改秩。局部本原投影及单位 Gauss 相因子不改变这个上界。**不在矩阵上加逐元素振幅掩码**（会破坏秩），已经付款的谱振幅段只可在原标量配对中另计。也不加入物理整数峰掩码。

Schatten Hölder 给 \(|\langle D,E\rangle|\le\|D\|_{S_4}\|E\|_{S_{4/3}}\le A^\epsilon L^{1/4}\|D\|_{S_4}\|E\|_F\)。用原 Gauss 前因 \(C^{-1/2}\)、\(\sum_c\|E\|_F^2\ll A^\epsilon C^2N\) 和 \(\#c\ll C\)，得原 W 的一条充分条件：对于固定 \(\delta>0\)，
\[
      \sum_c\operatorname{tr}((DD^*)^2)
      \ll C^3(SH)^4 L^{-1} A^{-2m-\delta},
      \qquad m=\log_A(H^2/S).
\]
归一到 \(N^2S^3\) 即省 \(A^{-\delta/4+\epsilon}\)。下面只支付该 trace 的重复整分母扇区。

## 2. 同一 c 上的分母块与联合短向量

固定原有序互素 \(s,t\)。每种模 \(q=u,r\)，令 \(\lambda_q\) 为格 \(at-bs\equiv0\pmod q\) 的最短非零向量尺度，\(\lambda_q\ll\sqrt q\)。尺度 \(H\) 的任一仿射类有至多
\[
             L_q\ll 1+H^2/q+H/\lambda_q
\]
个点：沿平行于最短向量的行，每行步长 \(\lambda_q\)，相邻行的垂距 \(q/\lambda_q\)。若第二最小尺度大于 \(H\)，该式仍只用 \(O(1+H/\lambda_q)\)，不假装有体积平均。故此块按行列绝对和的积给算子范数平方 \(\ll A^\epsilon L_u L_r\)，单位坐标滤除和两边的正交投影不会加大此预算。

若 \(\lambda_u\le D_1\ll\sqrt u\)，\(\lambda_r\le D_2\ll\sqrt r\)，择两个非零短向量。在 \(u\) 上两坐标均为单位；在 \(r=v_0p_0\) 向量两坐标均为 \(v_0\) 的单位，因为 \(D_2\ll\sqrt r\ll v_0\)。它们或者都为 \(p_0\) 单位，或者都被 \(p_0\) 整除，因 \(s,t\) 为单位。第一情形 CRT 固定 \(t/s\bmod c\)。第二情形只固定到 \(c/p_0\)，但非零短向量候选从 \(O(D_2^2)\) 降为 \(O(D_2^2/p_0^2)\)，\(D_2<p_0\) 即空。对任何给定斜率格模 \(M=c\) 或 \(c/p_0\)，原 \((s,t)=1\)，盒 \(S\) 的本原整数向量至多 \(O(1+S^2/M)\)：若第二格最小尺度超过盒长的固定倍，仅一条过原点的方向有点，最多两个本原符号；否则按两个 successive minima 计体积。原 \(S^2\gg c\)。所以联合计数 \(\ll S^2D_1^2D_2^2/c\)，单模同理 \(\ll S^2D_i^2/q\)。按倍区间求和得到 \(\sum 1/(\lambda_u\lambda_r)\ll S^2/\sqrt c\) 和 \(\sum1/\lambda_q\ll S^2/\sqrt q\)（固定对数因子吸收）。因 \(H>\sqrt N\)、\(r\asymp S\)，
\[
       \sum_{s,t} L_u L_r\ll (SH)^2/N\,(1+H^2/S) A^\epsilon .
\]

写 \(X_Q=P_u M_{c,Q}P_r,\ M'=\sum_Q X_Q\)，同 \(Q\) 的有限原有序分法用固定次 Cauchy。记 \(A_c=\sum_Q\|X_Q\|_{\rm op}^2\)，则 \(A_c\ll (SH)^2/N(1+H^2/S)A^\epsilon\)。固定 \(Q\) 的不同 \(\kappa\) 在完整 CRT 单位格中不碰撞；投影压缩 Frobenius，故 \(B_c=\sum_Q\|X_Q\|_F^2\ll (SH)^2A^\epsilon\)。由 [#578 §1](../codex/578-rational-differences-in-primitive-characters.md) 和精确 Fourier 正规化，\(\sum_c\|M'\|_F^2\ll C(SH)^2A^\epsilon\)。这里 #578 仍用原共同系数，而不是随 \(c\) 变的任意新筛。

## 3. 全部重复整分母的有号容斥

四个顶点的任一 \(Q_i=Q_j\) 事件并集用六边精确容斥。求每个子式时，其余未限制标签重新合为 \(M'\)，不先取绝对掩掉符号。下列矩阵范数界覆盖每个非空等号图：
- 单相邻等号给正锚 \(\sum_Q X_Q X_Q^*\) 或反向锚与 \(M'M'^*\) 配对；界 \(A_c\|M'\|_F^2\)。单对角等号以 \(|\operatorname{tr}((X_Q M'^*)^2)|\le\|X_QM'^*\|_F^2\) 给同界。
- 两组相邻等号是锚平方，界 \(A_c B_c\)。两组交叉等号用 \(\sum_{Q,T}|\operatorname{tr}((X_Q X_T^*)^2)|\le\sum_{Q,T}\|X_Q X_T^*\|_F^2\le A_cB_c\)。
- 三个相同与一个自由的配对至多 \(A_c\sqrt{B_c}\|M'\|_F\)。四个相同至多 \(A_c B_c\)。

所以整重复并集的有号子和的绝对值 \(\ll A_c(B_c+\|M'\|_F^2)\)。乘 \(\varphi(c)^2\) 并合原 \(c\)，付
\[
        C^3(SH)^4/N\,(1+H^2/S) A^\epsilon .
\]
相对所需 trace 尺度，其指数 \(2m+\max(0,m)-\log_A(N/L)\le-.043711\)，原 W 的四次根指数至多 \(-.01092775\)。这包含全有理数标签相等，也包含整分母相同但分子不同；不包含只共享某枚右素数或只碰巧矩阵坐标等同的分母不同项。余下同一个真实 \(c\) 上的四分母有号矩形仍未控制。[有限核查](check_4718_native_schatten_equal_denominators.py)验证联合斜率、矩阵容斥和独立角点。
