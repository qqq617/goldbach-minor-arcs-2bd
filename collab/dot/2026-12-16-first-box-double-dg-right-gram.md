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

## 4. 改进：先合并 \(M=nk\)，再作 h 补全；右端用**逐点固定**的混合相关

这一节使用 A 线算出的右素数局部精确式。它是上面固定 \(n,k\) 的一般右 Gram 的**另一种**合法排序：先在各项上分别完成 \(h\) 后，两个右 \(w,w'\) 坐标都被钉住；此处绝不能再用第 1 节对公共 \(w\) 的完整相关 \(C_{d,d'}(j)\)。

固定[短差商投影稿](2026-12-16-first-box-double-gcd-projection.md)所述的共同分离模式（同时分离实相位中的 \(d/N,g/G\)，使内 \(a,b\) 帽与两者无关）、右对 \(B=st\) 和 \(g\asymp G\)。第一个原帽已在 \(h/X\) 尺度光滑。把第二个原帽 \(\widehat\omega(Rn/(dB))\) 在 \(d/N\) 上作光滑 Fourier 分离，频率系数对 \(n/Y\) 有一致 Schwartz 界，固定模态的绝对和可吸收。这样每份系数把 \(n\) 依赖留在 \(b_n\)，\(d\) 依赖留在外行 \(a_{d,g}\)。固定 \(B\) 后 \(k=at-bs\ne0\)，模 \(s,t\) 各恢复一个短频率，故该表的频率系数 \(c_k\) 满足 \(\sum_k|c_k|^2\lesssim H^2\)。在整数 \(M=nk\ne0\) 上设 \(b^*_M=\sum_{nk=M}b_n c_k\)。每个非零 \(M\) 的整数分解只至多除数级，故
\[
 \sum_M |b^*_M|^2\lesssim Y H^2,\qquad
 P_M:=Y S H\asymp N S^3 H/R
\]
是允许放大的整数 \(M\) 窗长。实际右单位条件保留作 \((M,B)=1\)；\(d\) 的单位条件另处理。后面用 \(P_M\gg N^2 S,\ P_M\gg N B,\ P_M\ll N^2 B\)，三者都有固定余量。

### 4.1 左右 Fourier 坐标和 \(h\) 的两个独立锁

左 \(d\) 局部在 \(hM\) 为单位上可写为
\[
 \operatorname{Kl}_{3,d}(c h M)
  =\sum_{v,\lambda\bmod d}^{*}
        e_d(h v+M\lambda+c\overline{v\lambda}),\qquad c=-A\bar B^3 .
\]
若将变量 \(v\) 换成 \(v\bar B\)，恰与上面 \(\theta_i\) 的记号一致。左系数现在是单位相位，不用固定 \(n\) 时的 \(d^{1/2}\) 上界。一枚素数 \(p\mid B\) 上的右 \(h\)-Fourier 输入用
\[
 U_{a,p}(w,M)=
 \begin{cases}
  \operatorname{Kl}_{2,p}(a M/w)& w\ne0,\\
  1/(p-1)& w=0
 \end{cases}
\]
表示 primitive 扩零坐标。这里 \(a=-A\bar d^3\,\overline{B/p}^{\,2}\) 为单位，不依赖 \(M\)。正文刻意把这个输入定义在所有 \(M\) 剩余类，以便平方放宽；原表只在 \(M\) 为单位位置使用。

固定 \(d,g,v,w\)，对整数 \(h\) 作光滑补全。因 \(\theta_i+w/B\) 是全 \(h\) 频率，只有 \(\|\theta_i+w/B\|\lesssim A^\epsilon/X\) 留下，每份 \(h\)-补全除以 \(g\) 后权 \(\lesssim X/G\)。乘 \(B\) 得必要条件 \(\|B\theta_i\|\lesssim A^\epsilon/G\)，因此每个 \(d,g\) 只留 \(O(A^\epsilon N/G)\) 个左 \(v\)，每个 \(v\) 只留 \(O(A^\epsilon)\) 个右 \(w\)。这里是**各自**补全后权重，不是差频 \(w-w'\) 的单一锁。

### 4.2 A 线的固定右坐标局部式

设 \(w,w'\ne0\)，把 \(a/w,b/w'\) 写成 \(\alpha,\beta\)。对 \(\Omega\ne0\) 的无归一化完整变换，
\[
\begin{split}
 D_p(w,w';\Omega)
  &:=\sum_{M\bmod p}e_p(\Omega M)
           U_{a,p}(w,M)\overline{U_{b,p}(w',M)}\\
  &=p\left(e_p\!\left(-\frac{\alpha+\beta}{\Omega}\right)
             \operatorname{Kl}_{2,p}\!\left(\frac{\alpha\beta}{\Omega^2}\right)-1\right)
   \ll p^{3/2}.
\end{split}
\]
证明：开两次 \(\operatorname{Kl}_2\)，写开和变量 \(x,y\)；\(M\) 正交强制 \(y=\beta x/(\alpha+\Omega x)\)。置 \(z=x+\alpha/\Omega\)，则 \(x-y=z-(\alpha+\beta)/\Omega+\alpha\beta/(\Omega^2 z)\)。除了 \(z=0\) 还遗漏 \(z=\alpha/\Omega\)，该点相位为零，故正好多 \(-1\)。若仅一边 \(w=0\)，补的是 \(1/(p-1)\) 乘一次普通 \(\operatorname{Kl}_2\) Fourier（其绝对值至多 \(p\)）；若两边均零，则非零扭转下完全消失。

\(\Omega=0\) 时，若 \(w,w'\ne0\)，完整 Gram 是 \(p^2\mathbf1_{\alpha=\beta}-p\)，包括 \(M=0\) 项。若仅一边 \(w=0\)，普通 \(\operatorname{Kl}_2\) 在全 \(M\) 的均值为零，故相关为零；两边均零的值 \(p/(p-1)^2\)。因此在同一 \(d\) 时，零扭转的完整相关只有 \(w=w'\bmod p\) 才可能达到 \(O(p^2)\)，其余均为 \(O(p)\)。这些是固定 \(w,w'\) 的有限恒等式，并未把两者合并成一个平移差相关。

### 4.3 m 短标签计数及归一

对 \(M\) 作 Cauchy 时，用 \(\|b^*\|_2\lesssim H\sqrt Y\)，另一范数以 \(P_M\) 长的光滑非负帽放宽（可以在平方里放掉 \((M,B)=1\)）。固定两个左模式的 \(\lambda,\lambda'\)，设 \(\phi=\lambda/d-\lambda'/d'\)。右 \(M\)-补全给尺度 \(P_M/B\)，至多一个满足 \(\|\phi+\Omega/B\|\lesssim A^\epsilon/P_M\) 的 \(\Omega\bmod B\)。

* \(d\ne d'\) 时，\(\phi\) 在步长 \(1/(dd')\) 的网格上且 \((\lambda,\lambda')\) 注入。满足 \(\|B\phi\|\lesssim A^\epsilon B/P_M\) 的对数 \(\lesssim A^\epsilon N^2B/P_M\)。若 \(\Omega\) 可被任一右素数 \(p\) 整除，必要条件改为 \(\|q\phi\|\lesssim A^\epsilon q/P_M\)（\(q=B/p\)）。因为 \(P_M\gg N^2S\)，在该网格上只能恰为零，又因 \(d,d'\) 不同、\(\lambda,\lambda'\) 单位且 \(q\) 互素，这不可能。故 \(\Omega\) 在两枚右素数上都非零，CRT 完整相关 \(\lesssim B^{3/2}\)。独立 \(h\) 锁的标签对总量 \(\lesssim N^4\)，得到 \(M\) 平方范数
\[
 \lesssim (X/G)^2(P_M/B) \,(N^2B/P_M)\,N^4 B^{3/2}
   = X^2 N^6 B^{3/2}/G^2.
\]
* \(d=d'\) 时，\(\|B\phi\|\lesssim B/P_M\ll1/N\) 强制 \(\lambda=\lambda'\) 和 \(\Omega=0\)。两个右坐标都不同（对两枚右素数而言）的情况有 \(\lesssim N^4\) 个标签乘积、相关 \(\lesssim B\)。恰一右坐标相等时，差频条件使 \(\|q(\theta_i-\theta_{i'})\|\lesssim A^\epsilon/(pG)\)，固定 \(d,g,g'\) 至多一个除小幂外的 \(v-v'\bmod d\)；各 \(h\) 锁只余 \(N/G\) 个 \(v\)，故含 \(\lambda\) 的总量 \(\lesssim N^3G\)，相关 \(\lesssim B^{3/2}\)。两个都相等时，原左频率间距（同 \(d\)）强制 \(g=g',v=v'\)，总量 \(\lesssim N^3\)，相关 \(\lesssim B^2\)。这三个贡献乘 \((X/G)^2(P_M/B)\) 后皆由最后一项 \(X^2P_M N^3 B/G^2\) 控制，因 \(N/B\ll1,\ G/\sqrt B\ll1\)。

单位 \(h\) 不能在 \(h\)-Poisson 前硬丢。右边的补零条件用 \(P_0\mid h,\ P_0\mid B\) 容斥。若 \(P_0>1\)，在这些素数上 \(M\) 是单位，局部三阶扩展为 \(1+1/(p-1)\) 常数；只余右调和模 \(B'=B/P_0\)。新 \(h\) 窗 \(X/P_0\)，乘 \(B'\) 后仍是同一个 \(B\theta_i\) 锁。\(P_M\gg N^2B'\) 已强制异 \(d,d'\) 的 \(M\)-配对不存在，同 \(d\) 用粗上界 \(X^2P_M N^4 B'/(P_0^2G^2)\)，是前一对角 \(O(N/P_0^3)\) 倍。左条件 \(d\mid h\) 或 \(d\mid M\) 用独立绝对校正：左开式在两者之一为零、另一个非零时值为 1；两者同时为零时值为 \(-(d-1)\)。若 \(d\mid M\ne0\) 而 \(h\) 任意，只有除数级个 \(d\)，每个差商只留 \(O(1)\) 个右 \(w\)，右系数 \(O(S)\)；归一 \(\lesssim G H^2/N^2\)。若 \(d\mid h\)，在 \(h=di\) 上补全，右 \(w\) 至多 \(O(d/G)\) 个，补全因子 \(X/(dG)\)；在同时 \(d\mid M\) 的例外，虽左可达 \(d\)，仍只有除数级个 \(d\)。二者归一都 \(\lesssim H^2/N\)。左 primitive 常数加项也按前一单位量级支付。这些论证允许 \(h,n\) 的 Schwartz 尾，但不把其他任意硬掩码带入补全。

取两个 \(M\) 平方范数的平方根，乘 \(H\sqrt Y\)、补全前因 \(R/(NB^2)\)，总计 \(O(B)\) 个有序右对，除 \(\mathcal D=N^2S^3\)，得此固定模式下
\[
 \boxed{\displaystyle
 H\sqrt{NR/S}\ +\ H\sqrt{SH/N}\ +\ (G H^2/N^2+H^2/N).}
\]
当 \(R=A^{.303}\)，前两项最坏指数 \(+.2991675,+.2341700\)（分别是 \(h+(z+.303-\sigma)/2\) 与 \(3h/2+\sigma/2-z/2\)）。第一项较固定模 Mellin 的 \(H\sqrt R\) 小 \(\sqrt{N/S}\le A^{-.00492+o(1)}\)，是此处实际的幂改进。它仍是正幂，不证明第一盒；不声称在不同 \(B\) 的右对之间获得联合消去。需要时，短差商高公因子的完整 signed 删选可按原独立投影链处理；此节先处理完整允许的单位和，不把该硬掩码塞进逐项 \(h\)-Poisson。
