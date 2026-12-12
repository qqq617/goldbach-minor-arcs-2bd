# 谱引理在非零小平移上的版本

本文把 [moments/001](../moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的四阶矩办法用于同一尖点的两个指标。目标是在原长度为 \(X\)、平移 \(1\le a\ll X\) 时控制 \(Z\asymp\sqrt{a/X}\) 乃至更小的 Bessel 参数。只用逐个例外特征值的界，再在原来四阶矩的右端乘 \(Z^{-2\vartheta}\)，在 \(a=1\) 时会损失太多。下面把一份例外谱权放进固定指标的二阶矩。

## 1. 估计

用 \({\rm e}(x)=\exp(2\pi i x)\)，写
\(S(m,n;c)=\sum_{z\bmod c}^{*}{\rm e}((mz+n\bar z)/c)\)，\(\vartheta=7/64\)。
令 \(a,q\ge1\) 是整数，\((a,q)=1\)，\(M,N\ge1/2\)，\(m\asymp M,n\asymp N\) 是正整数。各尺度以及 \(a,q,Z,Z^{-1}\) 至多为 \(X\) 的固定幂，\(X\ge2\)。令 \(\Phi\) 光滑紧支于 \(x\asymp Z>0\)，前两阶及零阶导数满足 \(|x^j\Phi^{(j)}(x)|\le1\)。设
\[
        B=\max(1,Z^{-2}),\qquad T=aB .
\]
则 \(|\alpha_m|\le1\)、任意复数 \(\beta_n\)、任一符号下有
\[
\begin{split}
 &\left|\sum_{m,n}\alpha_m\beta_n
     \sum_{q\mid c}\frac{S(an,\pm m;c)}{c}
               \Phi\left(\frac{4\pi\sqrt{anm}}c\right)\right|\\
 &\quad\ll_\epsilon X^\epsilon(1+Z)\sqrt M\,\|\beta\|_2\,
 T^{\vartheta/2}
 (1+\sqrt T/q)^{1/4}
 (1+M^2/q)^{1/4}(1+N/q)^{1/2}.                            \tag{1}
\end{split}
\]
这里 \(c\) 遍历正倍数。上界与 \(T\) 的关系在小平移时尤其有用。若 \(Z^2\asymp a/X,\ q\asymp\sqrt X,\ M\ll\sqrt q,\ N\ll q\)，平方后的固定指标损失只有 \(X^{7/64+\epsilon}\)，对 \(1\le a\le X\) 一致。下文的 \(X^\epsilon\) 可在每一步预先缩小。

## 2. 用到的谱事实

取 \(\Gamma_0(q)\)、平凡特征及尖点 \(\infty\)。按 [Pascadi §3 的命题 E、引理 G 和 H](https://arxiv.org/html/2404.04239#S3) 写 \(R_f(j)\) 为正指标的归一化系数。Maaß 形式为 \(\rho_f(j)/\sqrt{\cosh(\pi t_f)}\)，全纯权 \(\kappa\) 为
\(\sqrt{(\kappa-1)!}(4\pi j)^{-(\kappa-1)/2}\psi_f(j)\)。
连续谱列为 \(j^{it}\varphi_{\mathfrak c\infty}(j;1/2+it)\)。固定常数归一化不影响下文。异号时可取反射奇偶性及 Hecke 算子的共同本征基，负指标只多一个模长为 1 的因子。也可在迹公式中分别对两列作 Cauchy。令 \(\theta_f=\sqrt{1/4-\lambda_f^{\rm Lap}}\) 对例外 Maaß 形式成立，其余取 0。用 \(V\ge1\) 表示谱高或全纯权上界，\(\sum^V_f\) 含相应的离散和及连续积分。大筛给
\[
 \sum_f^V\left|\sum_{j\asymp J}z_jR_f(j)\right|^2
       \ll_\epsilon (XV)^\epsilon(V^2+J/q)\|z\|_2^2.                  \tag{2}
\]
固定指标还给出以下方便的形式，对所有 \(B\ge1\) 在上述范围内成立。
\[
 \sum_f^V B^{2\theta_f}|R_f(j)|^2
       \ll_\epsilon (XV)^\epsilon
       \big(V^2+(q,j)^{1/2}\sqrt{Bj}/q\big).                         \tag{3}
\]
确实，记 \(D=(q,j)^{1/2}\sqrt j/q\)。在 \(B_0=\max(1,D^{-2})\)，由引理 G 式 (3.28)，例外部分至多 \(X^\epsilon(1+D)\)。增大 \(B\) 时至多再乘 \(\max(1,B/B_0)^{2\vartheta}\)。当 \(D\le1\) 时用 \(2\vartheta<1/2\) 及 \(B/B_0=BD^2\)，当 \(D>1\) 时用 \(B_0=1\)，都得到 \(O(X^\epsilon(1+\sqrt B D))\)。其余谱直接用引理 G 第一式。这里要用的是引理 G 的固定指标估计。直接把推论 I 的序列取成单点时，其一般误差里还有 \(j/q\)，在 \(j\) 较大时不能用它替代 (3)。

### 对 (3) 的直接复核

也可以只用引理 G 的第一式、命题 E、引理 F 及实轴 Bessel 变换界验证 (3)。在两指标均为 \(j\) 的同号公式中取固定非负、非零的光滑函数 \(\varphi(By)\)，其中 \(\varphi\) 支于 \([\lambda,2\lambda]\)，\(\lambda>0\) 是充分小的绝对常数。几何侧 \(c\asymp Bj,\ q\mid c\)，由 Weil 界及正倍数个数 \(\ll Bj/q\)，合计
\[
          \ll X^\epsilon (q,j)^{1/2}\sqrt{Bj}/q .
\]
若支撑内无倍数，该和为零。常规谱（含全纯及连续谱）的绝对贡献为 \(O_\epsilon(X^\epsilon(1+D))\)。这是按谱高用引理 G 第一式及第 4 节的变换界，这里 \(Z\asymp 1/B\ll1\)，高谱的 \(V^{-5/2}\) 足以支付 \(V^2\)。

取 \(0<\theta\le 7/64\)。同号例外谱的核在这段上有共同符号，绝对值 \(\gg B^{2\theta}\)。具体地，由 [DLMF 10.2.2](https://dlmf.nist.gov/10.2#E2) 写
\[
 J_\nu(y)=(y/2)^\nu U_\nu(y),\qquad
 U_\nu(y)=1/\Gamma(1+\nu)+O(y^2),\qquad |\nu|\le 7/32.
\]
误差在 \(\nu\) 上求一次导数仍为 \(O(y^2)\)，由一致收敛的级数直接得出。故 \(U_\nu(y)\asymp1\) 且 \(|\partial_\nu\log U_\nu(y)|\ll1\)。当 \(y\le 2\lambda\) 时 \(\partial_\nu\log J_\nu(y)\le-1\)。于是
\[
 \frac{J_{-2\theta}(y)-J_{2\theta}(y)}{\sin(\pi\theta)}
 \gg J_{-2\theta}(y)\frac{1-\exp(-4\theta)}{\theta}
 \gg y^{-2\theta}.
\]
在 \(\varphi(By)\,dy/y\) 上积分即可。核的整体符号取决于变换记法，这里只用一切例外形式的符号相同。例外部分由几何侧和常规谱的上述上界控制，常规谱在 \(V\) 以下的未加权和再用引理 G 第一式处理，即得 (3)。

在层外取归一化 Hecke 算子的同时本征基。对 \((u,q)=1\) 有
\[
 \lambda_f(u)R_f(j)=\sum_{d\mid(u,j)}R_f(uj/d^2),
 \qquad |\lambda_f(u)|\le \tau(u)u^\vartheta .                      \tag{4}
\]
第一式来自通常的 Hecke 算子对 Fourier 展开的作用，包括旧形式，不需 \(R_f(1)\ne0\)。第二式使用 Kim–Sarnak 及全纯情形的 Deligne 界。连续谱在每个谱参数的重数空间可酉变换到层外 Hecke 基，本征值绝对值至多 \(\tau(u)\)。连续谱先在原基上把两列用 Cauchy 分开，再在各自的平方范数中作酉变换，故也覆盖异号迹公式中不带共轭的配对。详见 [Assing–Blomer–Li §3，特别是连续谱基](https://arxiv.org/html/2005.13915#S3)、[Young §4、§8](https://arxiv.org/abs/1710.03624) 及 [Kim–Sarnak 附录](https://doi.org/10.1090/S0894-0347-02-00410-1)。下文的四阶矩只用于离散谱。

## 3. 带权混合矩

固定 \(v\mid a\)。我们证明
\[
 \sum_{f\ {\rm 离散}}^V B^{2\theta_f}|\lambda_f(v)|^2
       \left|\sum_m\alpha_m R_f(m)\right|^2
 \ll_\epsilon (XV)^\epsilon V^2 M\,
 T^\vartheta(1+\sqrt T/q)^{1/2}(1+M^2/q)^{1/2}.                   \tag{5}
\]
按 \(m=h t\)、\(h\mid q^\infty\)、\((t,q)=1\) 唯一分组。约定 \(h\mid q^\infty\) 表示 \(h\) 的每个素因子均整除 \(q\)。对任意固定 \(\epsilon>0\)，\(h\le X^{O(1)}\) 的可能值有 \(O_\epsilon(X^\epsilon)\) 个。确实，对任意小的固定 \(\rho>0\) 用
\(X^{O(\rho)}\prod_{p\mid q}(1-p^{-\rho})^{-1}\) 及 \(\omega(q)=o(\log X)\) 即可。故可以在 \(h\) 上先用 Cauchy。

固定 \(h\)，置 \(Y=M/h,\ w_f=|R_f(h)|^2\)，\(P_f=\sum_{t\asymp Y,(t,q)=1}\alpha_{ht}\lambda_f(t)\)。在有项的情形 \(Y\gg1\)。不需要把 \(h\) 看成层外指标。由 \((h,v)=1\) 及 (3)、(4)，
\[
 \sum_f^V B^{2\theta_f} w_f|\lambda_f(v)|^2
 =\sum_f^V B^{2\theta_f}|R_f(hv)|^2
 \ll_\epsilon (XV)^\epsilon(V^2+h\sqrt T/q)                         \tag{6}
\]
（这里两侧同取离散谱）。另由层外 Hecke 乘法把 \(P_f^2\) 写成
\(\sum_{j\ll Y^2}c_j\lambda_f(j)\)。固定 \(j\) 时，两个原指标为 \(d t_1',d t_2'\)，有 \(t_1't_2'=j,\ d\ll Y/\sqrt j\)。于是
\[
 |c_j|\ll\tau(j)Y/\sqrt j,\qquad \sum_j|c_j|^2\ll_\epsilon Y^2 X^\epsilon.
\]
乘回 \(R_f(h)\) 后在 (2) 中的实际下标是 \(hj\ll M^2/h\)。按倍区间分开，得
\[
 \sum_f^V w_f|P_f|^4\ll_\epsilon (XV)^\epsilon
                  (V^2+M^2/(hq))Y^2.                                 \tag{7}
\]
由 (4) 和 \(\theta_f\le\vartheta\)，有
\(\sup_f B^{\theta_f}|\lambda_f(v)|\ll_\epsilon X^\epsilon T^\vartheta\)。
先提出这一份，再用 Cauchy，所余两个平方和恰为 (6) 和 (7)。因
\(Y\sqrt{1+h\sqrt T/q}\le M\sqrt{1+\sqrt T/q}\)，得 (5)。这也说明平移很小且 \(h>1\) 时仍有补偿。

## 4. 回到几何和

(4) 在整除格上反演得
\[
 R_f(an)=\sum_{d\mid (a,n)}\mu(d)\lambda_f(a/d)R_f(n/d).
\]
展开后按两层除数的乘积求和即得，允许 \(a,n\) 共享素因子。固定 \(d\) 后用 (2) 估计 \(n/d\) 列，长度至多 \(N/d\)，平方范数至多 \(\|\beta\|_2^2\)。把 \(B^{\theta_f}\) 和 \(\lambda_f(a/d)\) 放在 \(m\) 列上用 (5)。在 \(d\mid a\) 求和仅损 \(X^\epsilon\)。连续谱在反演后直接用两次 (2) 和 \(|\lambda_f(a/d)|\le\tau(a/d)\)，因为
\((1+M/q)^2\le2(1+M^2/q)\)。于是未加 Bessel 变换的谱乘积绝对和，给例外谱另乘 \(B^{\theta_f}\) 后，至多为 (1) 右端把 \(X^\epsilon(1+Z)\) 换成 \((XV)^\epsilon V^2\)。

对命题 E 应用 [Topaçoğulları 引理 2.5 式 (2.7)–(2.9)](https://arxiv.org/html/1506.02608v1#S2)（该文两尺度均取 \(Z\)）。若使用所有阶导数均一致有界的光滑帽，也可直接用 Pascadi 引理 D。例外部分只需上面已经放入的 \(B^{\theta_f}\)，可容许 \(1+|\log Z|\) 的损失。对这个对数损失有个直接的说明。若 \(Z\le1\)，上面的 \(J_\nu\) 级数及其阶数导数给出 \(|J_{-2\theta}(y)-J_{2\theta}(y)|/\sin(\pi\theta)\ll (1+|\log Z|)Z^{-2\theta}\)。对异号核用 [DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9) 的积分
\(\int_0^\infty \exp(-y\cosh t)\cosh(2\theta t)\,dt\)，在 \(t=\log(2/Z)\) 分开，同样得到这一界。因此不需要随 \(\theta\to0\) 发散的常数。实谱参数为 0 时用连续延拓。在 \(V\ll\max(1,Z)\) 上用 \(O((1+|\log Z|)/(1+Z))\)，在更高的倍区间用 \(O(V^{-5/2}+ZV^{-3})\)。乘 \(V^{2+\epsilon}\) 后总计 \(O_\epsilon(X^\epsilon(1+Z))\)。由此证得 (1)。该估计是引用上述谱定理的书面推导，未将 Kuznetsov 公式或这些谱定理形式化。
