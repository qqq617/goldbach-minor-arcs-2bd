# 任意固定次数的对数节省

令 \(\ell(x)=1+\log(x+2)\)。在[第五篇](05-ordinary-target.md)的证明中保留精度参数 \(A\)，目标是无条件证明
\[
 \forall A\in\mathbb N,\quad\exists C_A\ge0,\quad\forall x\in\mathbb N,\ x\ge1,\qquad
 \left|\sum_{j\le x}\mu(j)\right|\ell(x)^A\le C_Ax.                 \tag{19}
\]
据此将[第四篇](04-remove-modulus.md)的 (12) 和[第六篇](06-absolute-rows.md)的 (17) 同时推广为，对每个固定 \(J\in\mathbb N\) 存在 \(N_0(J)\)，使所有自然数 \(N\ge N_0(J)\) 均满足
\[
 \left|\sum_{\substack{j\le y\\ (j,D)=1}}\mu(j)/j\right|\le\ell(N)^{-J}
 \quad(1\le D\le N,\ N^{1/40}\le y\le N,\ D,y\in\mathbb N),
 \qquad
 \sum_{b\in\mathcal B}|J_b-T_b|\le N\ell(N)^{-J}.                    \tag{20}
\]
这里 \(J_b\) 保留原次弧和闭开端点。该结论不会把 \(J_b\) 或 \(T_b\) 各自的大小限制为误差项。

## 解析参数

取 \(T=\log x\)，其余记号沿用第五篇。将五个次数同时选为
\[
 h=A+9,\qquad m=3A+49,\qquad f=m+1,\qquad
 K=4A+108,\qquad c=12A+836.
\]
使用 \(\rho=T^{-h},\ M=\lfloor T^m\rfloor,\ |t|\le T^f,\ Y=\lfloor T^c\rfloor\)。
当 \(A=101\) 时恢复第五篇的所有参数。证明只用到以下不等式
\[
 4+3h\le m,\qquad m+1+h\le K,\qquad f+1+2K\le c,\qquad A+1\le h .
\]
它们依次控制插值误差、频率合计、近似式余项的逐次差分和最终恢复。有限差分中涉及的 \(R=1+\log Y\) 满足 \(R\le(c+1)\log T\) 对充分大的 \(T\) 成立。所有增长比较都先固定 \(A\)，不会把常数宣称为关于 \(A\) 一致。

[ZetaScale.lean](ZetaScale.lean) 给出这些次数。[MertensTheorem.lean](MertensTheorem.lean) 的 `ordinary_mertens_all` 证明 (19)。已用 `python -B verify.py --mertens` 自 Mathlib 单独复验，158 条本地定理均只依赖 Lean 标准公理。

## 传递次数

| 所需结论 | 足够的上一步次数 |
|---|---|
| 普通倒数加权 Möbius 和节省 \(j\) 次对数 | (19) 取 \(A=j+1\) |
| 带互素限制的倒数加权和节省 \(s\) 次对数 | 普通倒数加权和取 \(j=2(s+2)\) |
| 第三篇二阶矩乘 \(\ell^k\) 后至多 \(4N^2\) | 带互素限制的估计取 \(s=k+37\) |
| \(\lvert\mathcal C_N\rvert\ell^r\le2N\) | 二阶矩取 \(k=2r+3\) |
| \(\lvert H\mathcal C_N\rvert\ell^u\le2N\) | 上行取 \(r=u+2\) |
| (20) 第二式 | 上行取 \(u=J+1\) |

第一行用[第四篇](04-remove-modulus.md)的双曲线恒等式。在第二行中，平滑除数的第 \(j\) 个对数矩至多 \(O_j(\ell^{1+j/2})\)。乘上普通倒数权的节省后，得到
\(O_j(\ell^{1-j/2})=O_j(\ell^{-s-1})\)，多出的一次对数可吸收常数。

第三行中，投影小公因子项是 \(2N^2\ell^{32-s}\)。另两个误差有固定幂次余量，即使 \(k\) 很大也足够。具体地，将
\(K N^p (D N^t)^a\ell^b\) 先写成 \(K D^a N^q\ell^b\)，其中 \(q=p+ta<1\)，
再取 \(u=(1-q)/(b+1)>0\)。用 \(\ell\le N^u\) 后 \(q+ub<1\)。这一步允许保留同一个除数函数界 \(D N^{1/4096}\)。

最后两行分别用 \(H\le\ell^2\) 以及 \(N^{9/10}\ell^J\le N/2,\ \ell\ge4\) 最终成立。对固定 \(B,J\ge0\) 还可允许依赖于 \(N\) 的任意复权 \(|w_b|\le\ell^B\)，取 (20) 第二式中的次数为 \(B+J\) 即有
\[
 \left|\sum_{b\in\mathcal B}w_b J_b-\sum_{b\in\mathcal B}w_b T_b\right|
 \le N/\ell^J .
\]
