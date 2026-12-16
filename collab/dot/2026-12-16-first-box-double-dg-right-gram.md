# 第一盒双对偶：固定右对时，在短 h 窗接回整个右核

沿用 [左相位近正交](2026-12-16-first-box-double-dg-spacing.md) 的 \(B=st\asymp S^2,\ X=BG,\ G^2\ll N,\ N^2\ll B\) 及共同光滑分离，固定 \(n,k\)；只保留 \(d\) 与 \(A n k\) 互素的素数，且 \(n,k\) 在 \(B\) 上为单位。以下估计接回**同一固定右对**的 \(B\) 因子；没有估计不同 \(B\) 之间的联合符号和。

## 1. 右 Fourier 坐标的交叉项可以完整配对

写左局部开第一变量的标签 \(i=(d,g,v)\) 及频率
\[
 \theta_i=\frac{v\bar B\bmod d}{d}+\frac{\bar B\bmod g}{g},
 \qquad
 |c_i|\lesssim \sqrt N/G.
\]
左权允许原文列出的共同模式和各标签的光滑 \(h/X\) 乘子。开右核的第一变量，令 \(w\bmod B\) 是 \(h\) 的加法频率。右侧 Fourier 输入为
\[
 F_d(w)=\mathbf1_{(w,B)=1}
          \operatorname{Kl}_{2,B}(-Ank\,\overline{d^3w}).
\]
直接用 \(\operatorname{Kl}_3(z)=\sum_w^*e_B(z w)\operatorname{Kl}_2(\bar w)\) ，再令 \(w\) 乘上单位 \(-Ank\,\bar d^3\)，或用三阶完整核内的两个单位代换，即得这一式。

平方后在 \((i,i')\) 固定时，\(h\) 的 Poisson 因子只依赖于 \(j=w-w'\bmod B\)，而不再依 \(w\) 自身。因而**可以先把 \(w\) 完整配对**，得到
\[
 C_{d,d'}(j)=\sum_{w\bmod B}F_d(w)\overline{F_{d'}(w-j)} .
\]
这不把真实的 \(h\) 窗当完整周期，而是对原本完整的右 Fourier 坐标做相关。若 \(p\mid B\) 且 \(j\not\equiv0\bmod p\)，该局部是在不同极点处的两条逆变量 rank-two Kloosterman 的完整相关，绝对值 \(\ll p^{3/2}\)：对正规化核应用 [Fouvry–Kowalski–Michel, *A study in sums of products*, Corollary 3.3](https://arxiv.org/pdf/1405.2293)，两个分式为 \(w\mapsto c/w\) 与 \(w\mapsto c'/(w-j)\)，极点不同，故是不同的正规局部变换；零处沿原表补零。若 \(j\equiv0\bmod p\)，用 \(O(p^2)\) 即可。于是
\[
 |C_{d,d'}(j)|\lesssim
 \begin{cases}
 B^{3/2}&(j,B)=1,\\
 S^{7/2}&j\not\equiv0\bmod B,\ (j,B)>1,\\
 B^2&j=0\bmod B.
 \end{cases}
\]
更精确地，CRT 后 \(c_{d,p}=-Ank\,\bar d^3\,\overline{B/p}^{\,2}\)；局部 \(w\) 坐标以标准 CRT 剩余类取值，故 \(w'\) 的差就是 \(j\bmod p\)。当 \(j=0\bmod p\) 时，以单位换元 \(z=c_{d,p}/w\)，用完整 multiplicative Gram 得
\[
 C_p(0)=p^2\,\mathbf1_{c_{d,p}=c_{d',p}}-p-1 .
\]
当 \(j\ne0\bmod p\) 时两个单位洞正好在 \(0,j\)（不存在人为填入的零参数）。保留三阶 Mellin primitive 时，单位 \(h\) 上每个局部只加 \(1/(p-1)\)：其主特征完整和是 \(-1\)，除以 \(p-1\) 即为 \(-1/(p-1)\)。在 \(w\) 上只给 \(w=0\) 加坐标 \(1/(p-1)\)。若 \(j\ne0\)，至多两个交叉修正、各 \(\ll p^{-1/2}\)；若 \(j=0\)，精确多 \(1/(p-1)^2\)。故三种 CRT 类型及其上界不变。左 \(d\) 的加常数项可用其绝对值 \(\lesssim1/N\)，全部 \(d,g\) 合计再乘完整右核的点态界 \(O(B)\)，在 \(h\) 二范数中只付 \(O(X B^2)\)。

## 2. 三种频移的实际短窗计数

近频条件为 \(\|\theta_i-\theta_{i'}+j/B\|\lesssim A^\delta/X\)，远处由 Schwartz 衰减丢到任意精度。每对标签只有 \(O(A^\delta)\) 个可能的 \(j\)。

* 一般 \(j\)：必要条件 \(\|B(\theta_i-\theta_{i'})\|\lesssim A^\delta/G\)。固定 \(d,d',g,g'\)，若 \(d\ne d'\)，不同 \(v,v'\) 给间距 \(1/(dd')\) 的注入分数，因 \(B\) 在两模数上均可逆，故至多 \(O(1+A^\delta N^2/G)\) 个。若 \(d=d'\)，计分子差再乘 \(O(N)\)。合计 \(\lesssim A^{O(\delta)}N^4G\)。
* 恰右边一枚 \(p\mid j\)：写 \(q=B/p\)。必要条件 \(\|q(\theta_i-\theta_{i'})\|\lesssim A^\delta/(pG)\)，同样计数给 \(\lesssim A^{O(\delta)}(N^4G/S+N^2G^2)\lesssim A^{O(\delta)}N^4G/S\)。
* \(j=0\bmod B\)：直接用左相位近正交的原计数 \(O(N^2G+ A^{O(\delta)}N^4G/B)\)。

同上把 \(h\) 的 Schwartz Poisson 因子控在 \(O(X)\) 后，乘两份左系数的最大积 \(O(N/G^2)\)。结论是
\[
 \boxed{\displaystyle
 \sum_h\left|\sum_{d,g}\frac1g a_{d,g}(h/X)
  e_g(h\bar B)\,K_{3,d}(h,n,-Ak)\,K_{3,B}(-Ahnk\,\bar d^3)\right|^2
 \ \lesssim\ \frac{X}{G}\bigl(N^3 B^2+N^5 B^{3/2}\bigr).}
\]
\(K_{3,d}\) 使用双补全原 CRT 缩放。右 \(h\) 的单位条件与 \(d,g\) 无关，可在非负平方中移掉；左的 \(d\mid h\) 条件则独立纠正。对 \(h\ne0\)，遗漏的 \(d\) 只有除数级，且此时左非中心核为 1（加主特征扣项后仍有界），故乘上右核也只付 \(\lesssim X B^2\)。\(h=0\) 时每枚局部在 \(n,k\) 为单位下取低阶值 \(1\)（primitive 扣项后仍有界）。

若采用 \((h,g)<L_*=A^{.016}\)，错误行按左相位原稿先对每个 \(h\) 的至多 \(A^\epsilon G/L_*\) 个坏 \(g\) 作 Cauchy。固定 \(g,m\mid g\)、\(m\ge L_*\) 后上到 \(h=mi\)，光滑窗 \(X/m\ge B\)；所有频率乘 \(m\)，而 \(m\) 对两枚右素数和 \(d\) 都是单位。一般 \(j\) 的近频阈值改成 \(m/G\)，固定 \(g,m\) 的非对角标签数 \(\lesssim N^4m/G\)；恰一枚零再除 \(S\)，\(j=0\) 只留几何对角因为 \(X/m\ge B\gg N^2\)。因此坏块费用至多
\[
 \lesssim X\left(N^3B^2/L_*^2+N^5B^{3/2}/(G L_*)\right)
\]
（除数级损失照旧），不大于上述界。

## 3. 还原外尺度，和未证明的部分

在固定 \(B,n,k\) 用短 \(h\) 窗的 Cauchy 后，右边变为
\(XG^{-1/2}(N^{3/2} B+N^{5/2}B^{3/4})\)。
若接着逐个取绝对值数 \(Y=NB/R\) 个 \(n\)、\(O(H^2)\) 份 \(a,b\) 及 \(O(S^2)\) 个有序右对，再乘 \(R/(N B^2)\) 的补全尺度除以 \(\mathcal D=N^2 S^3\)，所得为
\[
  H^2\sqrt G\,S/\sqrt N\ +\ H^2\sqrt{NGS}.
\]
这是固定右对右核重新接回的短窗上界；第一项是对角代价，第二项来自完整的右逆元 Fourier 相关。两项最坏指数分别为 \(+.47449750,\ +.61445500\)。按原角点仍为正幂，且弱于其他路线的 \(H\sqrt R\)，不证明第一盒。可用之处在于它允许 \(d\) 与右核的真实相依，解决了左相位稿第 3 节“不能直接乘回”的局部问题，不是乘一个点态上界后把右核错误移出 \(d\) 和。

有限坐标、中心扣项和角点可运行 check_first_box_double_dg_right_gram.py；相关估计的平方根界仍依赖所引原始定理。
