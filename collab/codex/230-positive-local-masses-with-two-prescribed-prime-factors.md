# 固定偶数的短格中有多少带指定素因子的未命中端

保留 [227](227-rough-partners-and-the-diagonals-of-the-semiprime-rows.md) 的 Dirichlet GRH、原偶数 \(A\)、所有标记窗及右侧 \(Q'/Q>A^\Delta\) 的限制。目标是在配对时给未命中端加上**固定正幂**的最小素因子下界，并在它的分解中指定两枚素数。以下估计分别使用真实的非负 \(G^+,G^-\)。

记 \(E=A^{.001}\)，取物理格长 \(H_a=\lceil a^2E^2L^{C_B}\rceil\)，\(B>0\) 为所需精度，\(C_B\) 可取充分大。一个格 \(K\) 内只取 \(m\equiv A\bmod a\)，令 \(v=(A-m)/a\)。以下 \(a\) 只取原窗口内不整除 \(A\) 的素数。取两个互不相交的素数窗
\[
   \mathcal R=(A^{.00010},A^{.00015}]\cap\mathbb P,\qquad
   \mathcal S=(A^{.00020},A^{.00025}]\cap\mathbb P.                 \tag{1}
\]
存在固定常数 \(0<\theta<\eta<.00010\)。写 \(z=A^\theta,\ z_1=A^\eta\)，定义同一格中的两类左商
\[
 \begin{split}
 X&=\{v:P^-(v)>z_1,\ v\text{ 无 }\mathcal R\text{ 中的素因子}\},\\
 Y&=\{v:P^-(v)>z,\ v\text{ 平方自由，且在 }\mathcal R,\mathcal S
                         \text{ 中各有素因子}\}.
 \end{split}
\]
两类互斥，227 的每个左命中属于 \(X\)，\(Y\) 中每个整数都未命中。令 \(X^\pm_{aK},Y^\pm_{aK}\) 为两类上各自的 \(G^\pm\) 质量。

用 \(\Gamma_0\) 表示右侧每一族在 \(m\) 轴上的原连续测度，即每枚素数槽用 \(du/\log u\)，保留原对数权和截断。两族的 \(\Gamma_0\) 相同，由 [224 式 (4)](224-the-two-semiprime-quotients-on-the-middle-rows.md) 给出。令
\[
  \Pi_A(x)=\prod_{\substack{r\le x,\ r\ {\rm prime}\\r\nmid A}}
                       (1-1/(r-1)),\qquad
  D_{aK}=\Gamma_0(K)/\varphi(a).
\]
存在绝对 \(c_*>0\) 及 \(e_{aK}\ge0,\ \sum_{a,K}e_{aK}\ll_B AL^{-B}\)，其中 \(I,\Delta\) 的区间端点容许移动，使两族同时满足
\[
 \boxed{\quad X^\pm_{aK}\le (c_*/4)\Pi_A(z)D_{aK}+e_{aK},\qquad
                Y^\pm_{aK}\ge c_*\Pi_A(z)D_{aK}-e_{aK}.\quad}       \tag{2}
\]
因此只要一个格的误差相对于其主项够小，每一符号的 \(X\) 质量都能由相反符号的 \(Y\) 质量承接。

## 逐族恢复短除数检验的连续项

若 \(|\lambda_{a,d}|\le1,\ \lambda_{a,d}=0\) 对 \(d>E\) 成立，则
\[
 \sum_{a,K}\left|
 \sum_{\substack{m\in K,\ m\equiv A\bmod a}}G^\pm(m)
        \sum_{d\mid v}\lambda_{a,d}
 -\Gamma_0(K)\sum_{\substack{d\le E\\(d,A)=1}}
                           \frac{\lambda_{a,d}}{\varphi(ad)}
                 \right|\ll_B AL^{-B}.                             \tag{3}
\]
说明如何从 225 的带符号版本取回这里的主项。对一族单独作光滑矩形分解，连续测度与 \(\Gamma_0\) 的总变差误差可取 \(O_D(AL^{-D})\)。对模 \(q=ad\) 的指定单位类，扣去该族的光滑连续测度除以 \(\varphi(q)\)。这时 225 式 (3) 的变换界逐族成立。非主特征对每个素数槽给平方根界，主特征的小频率项是离散乘积减其自身连续乘积。非本原特征只须扣除整除模数的素数。这里用题设 GRH 的光滑素数显式公式。[225 式 (3)–(5)](225-local-balance-of-the-two-marker-families.md) · [Helfgott，§4.1 的显式公式](https://arxiv.org/pdf/1305.2897#page=31)

对 \((ad,A)>1\) 的模数，真实质量为零。在其余模数上用 225 式 (5)，取 \(h_*=a^2E^2L^{M}\)。对 \(a,d\) 合计，平方根项至多 \(AL^{O_D(1)-M/2}\sum_a1/a\)，低频误差只乘 \(\sum_{a,d}1/\varphi(ad)\ll L^{O(1)}\)。还原真实整数权时重数至多 \(14\tau(A-m)\)，由 Cauchy、除数二阶矩及逐点 \(O(L)\) 的权上界支付。

每个物理端点切到的细格只含 \(O(1+h_*/(ad))\) 个该类整数。连续项在同一细格上的质量为 \(O(h_*/\varphi(ad))\)。确实，若有 \(k\) 个连续槽，固定前 \(k-1\) 个，以 \(m\) 替换最后一槽，Jacobian 给出 \(\prod_{i<k}dx_i/x_i\)。其积分至多 \(O(L^{k-1})\)，各素数槽的对数分母乘积 \(\gg L^k\)，原右权 \(\le L\)，故 \(\Gamma_0\) 在物理轴上的密度有一致常数上界。端点数为 \(O(1+A/H_a)\)。合计连续端点时有 \(\sum_{a,d}1/\varphi(ad)\ll L^{O(1)}\)。依次取 \(D,M,C_B\) 足够大，即得 (3)，包括非常窄或空的右窗。[227 对模 \(ad\) 的端点预算](227-rough-partners-and-the-diagonals-of-the-semiprime-rows.md)

## 固定幂的上、下筛与真正有标记的行

对 \(x=z,z_1\) 作分带筛。第 \(i\) 带为 \((x^{2^{-i-1}},x^{2^{-i}}]\)，取 \(k_i=2(k_0+i)\) 阶上界 \(U_i\)，令 \(B_i(v)=\binom{\omega_i(v)}{k_i+1}\)，其中 \(\omega_i\) 只数该带内的不同素因子。置 \(U=\prod_i U_i\)。则
\[
    U-\sum_i B_i\prod_{t\ne i}U_t\ \le\
               {\bf1}_{P^-(v)>x}\ \le\ U .                        \tag{4}
\]
两边都是短除数和，各系数绝对值至多 1。因为在带 \(i\) 取 \(k_i+1\) 枚素数的项只会出现于对应的 \(B_i\) 项，且不同带的分解唯一。全部除数至多 \(x^{4k_0+6}\)。取固定大 \(k_0\)，再取足够小的固定 \(\eta\) 使 \((4k_0+6)\eta<.0005\)。

在 (3) 的中心，筛素数都小于 \(a\)，各素数的局部除尽概率为 \(1/(r-1)\)（当 \(r\nmid A\)）或 0（当 \(r\mid A\)）。因 \(A\) 偶，最大的非零概率至多 \(1/2\)。各带的概率和有绝对上界 \(C_0\)，存活概率有绝对正下界。单带上筛的相对误差以及 \(B_i\) 的期望除以带存活概率都至多 \(O(C_1^{k_i+1}/(k_i+1)!)\)。取 \(k_0\) 使这列误差之和充分小，再用各带独立性，(4) 的下、上中心分别至少为 \(\Pi_A(x)/2\)、至多为 \(2\Pi_A(x)\)，另乘 \(D_{aK}\)。这只要求固定的相对精度。

对 \(Y\) 的下界，先在 \(P^-(v)>z\) 上数 \(r\mid v,s\mid v\)，\(r\in\mathcal R,s\in\mathcal S\)。以 (4) 下界乘这两个整除指标。所有 \(d r s\le A^{.0005+.00015+.00025}<E\)，各部分素因子窗互斥，合并后系数仍合乎 (3)。每个整数的 \((r,s)\) 选择数至多 \(N_0=10^8\)，按 \(\log v/\log\min\mathcal R\) 及 \(\log v/\log\min\mathcal S\) 分别计数即可。中心另乘
\[
 \sum_{\substack{r\in\mathcal R\\r\nmid A}}\frac1{r-1}
 \sum_{\substack{s\in\mathcal S\\s\nmid A}}\frac1{s-1}
                 =\log(3/2)\log(5/4)+o(1).
\]
这是两个固定正幂区间的素数倒数和，窗口中整除 \(A\) 的素数个数有绝对上界。除以 \(N_0\) 得指定素因子确实存在的整数质量下界。若还须去平方因子，则 \(q^2\mid A-m\) 对某个素数 \(q>z\) 成立，所有格、标记上的损失仅 \(O(AL/z)\)，可并入误差。可取 \(c_*=\log(3/2)\log(5/4)/(4N_0)\)。

对 \(X\) 使用 \(x=z_1\) 的上界即可。均匀于原偶数，有 \(\Pi_A(z_1)/\Pi_A(z)=(1+o(1))\theta/\eta\)。这是在 \((A^\theta,A^\eta]\) 取 Mertens 乘积，删除整除 \(A\) 的大素数只改动 \(1+o(1)\) 的因子。固定 \(\theta=\eta c_*/40\)，即有 \(2\Pi_A(z_1)\le(c_*/4)\Pi_A(z)\)。将有限个 (3) 的格误差绝对值相加，得到 (2)。
