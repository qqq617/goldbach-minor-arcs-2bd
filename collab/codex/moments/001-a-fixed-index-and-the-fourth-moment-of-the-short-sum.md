# 一个固定 Hecke 指标与短和的四阶矩

目标是改进 [267 式 (8)](../267-rough-left-cofactors-below-the-square-root-band.md) 在 \(B\le\sqrt A,\ N,P\le A^{1/16}\) 的谱损失。这里仅证所需的谱引理。下篇的 \(q\asymp_{\log}(NP)^4,\ D\ll_{\log}(NP)^2,\ K\ll_{\log}q\)。最紧的 \(q\asymp\sqrt A\) 处，平方界中与大指标有关的损失可从 \(A^{7/32}\) 减至 \(A^{7/64}\)，另损任意小幂。没有对 \(A\) 求平均。

## 1. 精确陈述

取 \(A\ge2,\ q=rs,\ (r,s)=1,\ (q,A)=1\)，均为正整数。令
\[
 S(u,v;c)=\sum_{z\bmod c}^* {\rm e}((uz+v\bar z)/c),
 \qquad {\rm e}(x)=\exp(2\pi i x),\qquad \vartheta=7/64 .
\]
\(m\asymp D,\ n\asymp K\) 均取正整数，\(D,K\ge1/2\)，\(|\alpha_m|\le1\)，\(\beta_n\) 为任意复数。\(q,D,K,Z^{-1}\) 至多为 \(A\) 的固定幂。设 \(\Phi\) 光滑紧支于 \(x\asymp Z>0\)，\(\Phi^{(j)}(x)\ll_j Z^{-j}\)。对任一符号，定义
\[
 \mathcal K=\sum_{m,n}\alpha_m\beta_n
 \sum_{\substack{c\ge1\\(c,r)=1}}
 \frac{S(A n\bar r,\pm m;sc)}{s\sqrt r\,c}\,
 \Phi\left(\frac{4\pi\sqrt{A n m}}{s\sqrt r\,c}\right),
 \qquad \bar r=r^{-1}\bmod sc .
\]
对每个固定 \(\varepsilon>0\)，
\[
 \boxed{\quad
 |\mathcal K|\ll_\varepsilon
 A^\varepsilon(1+Z+Z^{-2\vartheta})
 \sqrt D\,\|\beta\|_2\,
 A^{\vartheta/2}(1+\sqrt A/q)^{1/4}
 (1+D^2/q)^{1/4}(1+K/q)^{1/2} .\quad}                           \tag{1}
\]
这里只需 \(Z\ll(\log(2A))^{O(1)}\)。所有常数可依固定的支撑倍数和导数界。若导数常数有多项式依赖于辅助频率，右边只用有限阶导数的界。下文的 \(A^\varepsilon\) 在各步可调整，最终可指定成任意小的正幂。

## 2. 尖点和归一化

按 [Pascadi 式 (3.9)、(3.12)、命题 E 及引理 G、H](https://arxiv.org/html/2404.04239#S3) 取 \(\Gamma_0(q)\)、平凡特征和两个尖点 \(\infty,\mathfrak b=1/s\)。选择整数 \(d,k\) 使 \(rd+sk=1\)。相应尺度矩阵为
\[
 W_r=r^{-1/2}\begin{pmatrix}r&-k\\q&rd\end{pmatrix}.
\]
于是 \(\mu(\infty)=\mu(\mathfrak b)=1/q\)，广义 Kloosterman 和正好是 (1) 左边所用的和。特别地，大指标 \(An\) 位于 \(\infty\)。在 \(\mathfrak b\) 处出现的系数是 \(f|W_r\) 在 \(\infty\) 的系数。换成同一尖点的别的缩放若产生只依 \(m\) 的单位相位，可以并入 \(\alpha_m\)。

把归一化系数记作 \(R_{f,\mathfrak c}(j)\)。Maaß 谱取 \(\rho_{f,\mathfrak c}(j)/\sqrt{\cosh(\pi t_f)}\)，全纯谱取 \(\sqrt{(k_f-1)!}(4\pi j)^{-(k_f-1)/2}\psi_{f,\mathfrak c}(j)\)。连续谱用命题 E 与引理 H 的 \(j^{it}\varphi_{\mathfrak a\mathfrak c}(j;1/2+it)\)，对来源尖点求和并积分。谱高 \(V\ge1\) 表示 \(|t|\le V\) 或全纯权 \(\le V\)。\(\sum_f^V\) 表示三种谱中相应的和或积分。引理 G、H 给出
\[
 \begin{split}
 \sum_f^V |R_{f,\mathfrak c}(j)|^2
 &\ll_\varepsilon (AV)^\varepsilon (V^2+(j,q)^{1/2}\sqrt j/q),\\
 \sum_f^V\left|\sum_{j\asymp J} a_j R_{f,\mathfrak c}(j)\right|^2
 &\ll_\varepsilon (AV)^\varepsilon(V^2+J/q)\sum_j|a_j|^2.              \tag{2}
 \end{split}
\]
指标均 \(\le A^{O(1)}\)。序列只有上界 \(j\ll J\) 时分二进区间即可。两式包含旧形式，另见 [Topaçoğulları 引理 2.8–2.9](https://arxiv.org/html/1506.02608v1#S2)。

### 只在层外使用 Hecke 关系

取对所有 \((u,q)=1\) 的归一化 \(T_u\) 同时对角化的尖点形式基，记本征值为 \(\lambda_f(u)\)。在两个尖点都有
\[
 \lambda_f(u)R_{f,\mathfrak c}(j)
    =\sum_{d\mid(u,j)}R_{f,\mathfrak c}(uj/d^2),
 \qquad |\lambda_f(u)|\le\tau(u)u^\vartheta.                         \tag{3}
\]
这是归一化 Hecke 算子的 Fourier 展开，第二式用 Kim–Sarnak 和全纯情形的 Deligne。对 \(\mathfrak b\) 可直接核对交换性。令 \(\Delta_u\) 为行列式 \(u\) 的整数矩阵且左下角被 \(q\) 整除。因 \((u,q)=1\)，左上角自动与 \(q\) 互素。\(W_r\) 共轭保持此集合。事实上在每个整除 \(s\) 的素数处 \(W_r\) 去掉标量后为行列式为单位的上三角模 \(s\) 矩阵；在整除 \(r\) 的素数处也可直接乘开。对 \(D_0=\left(\begin{smallmatrix}a&b\\qt&h\end{smallmatrix}\right)\)，
\[
 W_r^{-1}D_0W_r=
 \begin{pmatrix}
 d(ra+qb)+k(qt+sh)& -kda+rd^2b-k^2st+kdh\\
 q(-a-sb+rt+h)& ska-qd b-kqt+rdh
 \end{pmatrix}.
\]
各项均为整数，且 \(W_r^2\in\Gamma_0(q)\)，故共轭是双射，包括 \(u=1\)。这样 \(T_u\) 的左陪集和与 \(|W_r\) 交换。可把 (3) 在 \(\infty\) 的公式应用于 \(f|W_r\)，不用假设 \(f\) 为新形式或 \(R_f(1)\ne0\)。

连续谱只需在 \(\infty\) 对角化。对每个实谱参量可在 Eisenstein 系列的重数空间中作酉基变换，合并的平方范数不变。层外本征值是两个模长为一的局部参数的除数和，故可用 \(\tau(u)\)。参见 [Assing–Blomer–Li 第 3 节，尤其是连续谱的基](https://arxiv.org/html/2005.13915#S3) 及 [Young 第 4、8 节](https://arxiv.org/abs/1710.03624)。即使对异号项也可先对两个尖点分别取 Cauchy，随后只在 \(\infty\) 的平方范数中换基。以下四阶矩只用于离散谱。

## 3. 固定指标乘短和

令 \(a\mid A,\ (a,q)=1\)，对离散谱证明
\[
 \sum_f^V |\lambda_f(a)|^2
 \left|\sum_{m\asymp D}\alpha_m R_{f,\mathfrak b}(m)\right|^2
 \ll_\varepsilon (AV)^\varepsilon V^2 D\,A^\vartheta
 (1+\sqrt A/q)^{1/2}(1+D^2/q)^{1/2}.                                \tag{4}
\]

写 \(m=h t,\ h\mid q^\infty,\ (t,q)=1\)。\(h\mid q^\infty\) 指其所有素因子整除 \(q\)。可能的 \(h\ll D\) 有 \(A^{o(1)}\) 个，因为对任意固定 \(\eta>0\)，个数至多
\((C D)^\eta\prod_{p\mid q}(1-p^{-\eta})^{-1}\le A^{O(\eta)+o(1)}\)。
可先按 \(h\) 用 Cauchy。记 \(Y=D/h\gg1\)，设
\[
 w_f=|R_{f,\mathfrak b}(h)|^2,\qquad
 P_f=\sum_{\substack{t\asymp Y\\(t,q)=1}}\alpha_{ht}\lambda_f(t).
\]
此块的短和恰为 \(R_{f,\mathfrak b}(h)P_f\)。由于 \((h,a)=1\)，由 (2)–(3) 得
\[
 \sum_f^V w_f|\lambda_f(a)|^2
   =\sum_f^V|R_{f,\mathfrak b}(ha)|^2
   \ll_\varepsilon (AV)^\varepsilon(V^2+h\sqrt A/q).
                                                                         \tag{5}
\]
另一方面，将 \(P_f^2\) 按 Hecke 乘法展开为 \(\sum_{j\ll Y^2} c_j\lambda_f(j)\)。固定 \(j\) 后，每一对 \(t_1,t_2\) 及其被抽出的公因子 \(d_0\mid(t_1,t_2)\) 满足 \(t_1t_2=d_0^2j\)。故 \(d_0\ll Y/\sqrt j\)，并且 \((t_1/d_0)(t_2/d_0)=j\)，从而
\[
 |c_j|\ll \tau(j)Y/\sqrt j,\qquad \sum_j|c_j|^2\ll_\varepsilon A^\varepsilon Y^2 .
\]
所有 \(j\) 与 \(q\) 互素，第二次使用 (3) 可转回 \(R_{f,\mathfrak b}(hj)\)。这时最大实际指标为 \(O(hY^2)=O(D^2/h)\)。用 (2) 得
\[
 \sum_f^V w_f|P_f|^4
 \ll_\varepsilon (AV)^\varepsilon(V^2+D^2/(h q))Y^2 .                \tag{6}
\]
现在只对一份 \(\lambda_f(a)\) 用逐形式上界，另一份用 (5)，即
\[
 \sum_f^V w_f|\lambda_f(a)|^2|P_f|^2
 \le \sup_f|\lambda_f(a)|
 \left(\sum_f^V w_f|\lambda_f(a)|^2\right)^{1/2}
 \left(\sum_f^V w_f|P_f|^4\right)^{1/2}.
\]
由 \(Y\sqrt h=D/\sqrt h\le D\)，合计所有 \(h\) 便是 (4)。这也说明若 \(h>1\)，固定指标界中可能出现的公因子已有补偿。

## 4. 换回原始两指标

在命题 E 中用 (3) 的 Möbius 反演
\[
 R_{f,\infty}(A n)=
 \sum_{d\mid(A,n)}\mu(d)\lambda_f(A/d)R_{f,\infty}(n/d).
                                                                         \tag{7}
\]
将 (3) 代回并按两个除数的乘积求和即证，并不需要 \((n,A)=1\)。固定 \(d\mid A\) 后，\(n\) 列由 (2) 控制，长度 \(K/d\)，系数平方和不超过 \(\|\beta\|_2^2\)。对另一列使用 (4) 并开方。求和 \(d\mid A\) 损失 \(A^{o(1)}\)。故谱高 \(\le V\) 的离散谱两列乘积绝对和至多
\[
 (AV)^\varepsilon V^2\sqrt D\,\|\beta\|_2
 A^{\vartheta/2}(1+\sqrt A/q)^{1/4}
 (1+D^2/q)^{1/4}(1+K/q)^{1/2}.
\]
连续谱对 \(An\) 列单独用 (7) 及 \(|\lambda_f(A/d)|\le\tau(A)\)，另一列直接用 (2)，因为 \((1+D/q)^{1/2}\ll(1+D^2/q)^{1/4}\) 对 \(q\ge1\) 成立，也在此界之内。

由 [Pascadi 引理 D、定理 C](https://arxiv.org/html/2404.04239#S3.SS3)，例外谱的变换至多损失 \(O_\varepsilon(A^\varepsilon(1+Z^{-2\vartheta}))\)。常规谱的低区用 \(O((1+|\log Z|)/(1+Z))\)，高区按 \(V\) 二进分段用 \(O(V^{-5/2}+ZV^{-3})\)，与 \(V^{2+\varepsilon}\) 相乘后可和。这证明 (1)。所有谱参量界只需有限阶的光滑控制，亦可直接用 [Topaçoğulları 引理 2.5](https://arxiv.org/html/1506.02608v1#S2) 的有限阶版本。

## 复核重点

(1) 是使用文献定理的书面引理。请重点核对 \(1/s\) 尖点的尺度矩阵、坏素因子 \(h\) 的处理及 (4) 中的两个平方根。局部 Lean 文件与整数复算见 [本目录索引](README.md)。
