# 把指定偶数的余项化为完整分子和，模数尺度可以自由选择

沿用 [192](192-the-square-root-denominators-in-the-four-factor-integral.md) 的假设与记号。给定固定的 \(1/2<\theta<1\)，置 \(T=N^\theta,\ R=N/T\)。取非负的 \(W\in C_c^\infty((1,2))\)，积分为正，记
\[
  Z_T=\sum_{d\ge1}W(d/T),\qquad b_q=\frac1{qZ_T}
                  \sum_{j\ge1}\frac{W(qj/T)}j .
\]
于是 \(Z_T\asymp T,\ 0\le b_q\ll1/(qT)\)，且 \(q\ge2T\) 时 \(b_q=0\)。设 \(0<\lambda<\min(1/10,\,2\theta-1)\)。取 192 的四因子整盒近似，在 \(\beta=0\) 处按 193 (1) 展开，去掉两侧的主特征。把每边的系数提升并合并为模 \(q\) 的 \(a_{q,\chi}, b_{q,\eta}'\)，撇号区别于模数权 \(b_q\)。令 \(\mathcal E_q\) 中的两特征均非实，且
\[
 \operatorname{cond}(\chi),\ \operatorname{cond}(\eta),\
       \operatorname{cond}(\chi\eta)>qN^{-\lambda}.
\]
则在每个原偶数 \(A\in[N,2N]\) 上，
\[
 \boxed{\displaystyle
 \int_{\mathfrak m_N}F_A G_A\,{\rm e}(-A\alpha)\,d\alpha
  =\sum_{T N^{-\lambda}<q<2T} b_q
      \sum_{(\chi,\eta)\in\mathcal E_q} a_{q,\chi} b_{q,\eta}'
      \sum_{h\bmod q}^{*}\chi(h)\eta(h){\rm e}_q(-Ah)
       +O_{\theta,\lambda,J,K,W}(A\ell^{-J}).}                    \tag{1}
\]
右端只在弧心取值，且每次均对所有既约分子求和。例如 \(T=N^{3/4}\) 可直接使用。这是同一带符号系数的另一种表示。

对这次表示中两边非主的部分，单独取乘积导子 \(\le D\) 的项，任意 \(1\le D\le2T\)，其带符号贡献满足
\[
                  \ll N^{1+o(1)}D/T.                               \tag{2}
\]
若取 \(\operatorname{cond}(\chi\eta)\le q/M\)，上界为 \(N^{1+o(1)}/M\)。这些估计容许独立地选择左右特征，以及 196 的固定有限组幂关系导子条件。

## 光滑除数恒等式

对整数 \(z\) 有
\[
 {\bf1}_{z=0}=\frac1{Z_T}\sum_{d\mid z,\ d>0}
      \left(W(d/T)-W(|z|/(dT))\right).                             \tag{3}
\]
当 \(z\ne0\) 时按 \(d\leftrightarrow |z|/d\) 抵消。当 \(z=0\) 时第二项恒为零。取 \(z=n+m-A\)，在本题的支撑上 \(|z|\le 3N\)。先以 192 (4) 和 Parseval 在完整系数中替换左右近似，误差可取任意固定对数精度。再对 (3) 用模 \(d\) 的加性正交，按既约分母 \(q\) 重组。\(q>4R\) 时第二项始终为零，第一项恰给模数权 \(b_q\)。这里用到的是光滑 \(\delta\) 方法的初等除数恒等式。[Heath-Brown 的原文，定理 1 及其构造](https://ora.ox.ac.uk/objects/uuid%3Abbd3c62f-f010-44b5-8be5-87e903fb0084/files/m7ec02df6e1b8303a66e7a6015ecb6044)

对 \(q\le4R\) 记 \(C_W=\int_0^\infty W(x)\,dx/x\)，
\(V(u)=C_W-\sum_{j\ge1}W(|u|/j)/j\)。\(V\) 是 Schwartz 函数。它在原点附近为常数。对大 \(|u|\)，将第二项写成 \(|u|^{-1}\sum_j f(j/|u|)\)，\(f(t)=W(1/t)/t\) 在正半轴紧支并向其余处延零。Poisson 求和给常数 \(C_W\) 和任意阶快速衰减的余项，其导数同样可估。另有 \(\sum_{j\ge1}W(qj/T)/j=C_W+O_s((q/T)^s)\)，由同一求和公式作用在 \(W(t)/t\) 得出。因为 \(4R/T=4N^{1-2\theta}\) 有固定幂节省，取大 \(s\) 后，对全部标签和模数的这个误差可小于任意预定负幂。

因此小分母的核为 \((qZ_T)^{-1}V(z/(qT))\)。傅里叶反演给各邻域的有符号权 \((T/Z_T)\widehat V(qT\beta)\)，绝对值 \(\ll_s(1+qN|\beta|/R)^{-s}\)。可将积分按周期搬回 \([-1/2,1/2]\)，远处副本的费用为任意负幂。

## 小分母核对每个 \(A\) 的贡献

在 \(q\le N^\delta,\ |\beta|\le 2N^{-1+\delta}\) 内，权有界，且这些小主弧互不交叠。用 192 (3) 和 (4) 即得任意固定对数节省。对剩余部分将每边按 192 (6) 写成平滑均值 \(V_S\) 与其余项。设 \(s=N|\beta|\)。两边均取其余项时，对 \(h\) 用 Cauchy，连同弧权的绝对积分至多
\[
   N^{o(1)}\sum_{q\le4R} q\big(R/q+(R/q)^2\big)\ll N^{o(1)}R^2.
\]
一边取 \(V_S\) 时，用 \(\int_0^\infty(1+s)^{-1/2}(1+qs/R)^{-4}\,ds\ll\sqrt{R/q}\)，合计 \(\ll N^{1/2+o(1)}R\)。两边均取 \(V_S\) 时，权和积分区间与 \(h\) 无关。先求 \(h\) 得 \(c_q(A)\)，再用 192 的 \(\sum_q|c_q(A)|q^{-3/2}\ll N^{o(1)}\) 及 \((1+s)^{-2}\) 翼部界，得 \(O(N^{1-\delta/2+o(1)})\)。由 \(\theta>1/2\)，三项均有固定幂节省。由此完整四因子系数等于 \(q>4R\) 的完整分子和加任意固定对数精度的误差。该完整系数与原次弧系数的差由 187、190、191 控制。

192 (6)–(7) 在 \(\beta=0,\ q\le 2T\) 仍适用。其证明只用素数槽对多项式大小模数的 GRH 界、\(\tau(q)=N^{o(1)}\) 及自由因子之积 \(O(N/g)\)。在 \(q>4R\) 上，主特征的均值至多 \(N^{1+o(1)}/q\)。任一混合项以绝对值合计 \(\ll N^{3/2+o(1)}/T\)。双均值项至多
\[
 \frac{N^{2+o(1)}}T\sum_{q>4R}\frac{(A,q)}{q^3}
       \ll\frac{N^{2+o(1)}}{TR^2}=T N^{o(1)} .
\]
最后一步对每个 \(d\mid A\) 求 \(d\mid q\) 的尾和即可。两边非主时每个 \(q\) 的绝对贡献至多 \(N^{1+o(1)}/T\)，故还可舍去 \(q\le T N^{-\lambda}\)。在其余 \(q\) 上，193 (4) 对实特征及单侧小导子的平方和界，连同 \(b_q\ll 1/(qT)\)，给 \(O(N^{1-\lambda/2+o(1)})\) 的总费用。

## 对加性相位作单位群投影

对 \(d\mid q\) 写 \(c=q/d\)。令 \(\Pi_d\) 为在约化到同一个模 \(d\) 单位类的所有提升上取平均。对 \(h\in(\mathbb Z/q)^*\) 有
\[
 \left|\Pi_d{\rm e}_q(-A\,\cdot)(h)\right|
   =\frac{\varphi(d)}{\varphi(q)}
      \left|\sum_{\substack{x\bmod q\\x\equiv h\bmod d\\(x,q)=1}}
               {\rm e}_q(-Ax)\right|
   \ll N^{o(1)}(A,c)/c .                                           \tag{4}
\]
确实，写 \(x=h+dk,\ k\bmod c\)，用 Möbius 展开与 \(q\) 的互素条件。额外标签 \(j\mid c,\ (j,d)=1\) 只指定一个 \(k\bmod j\)。其余完整几何级数在 \(c/j\mid A\) 时模长为 \(c/j\)，否则为零。未归一化分子至多 \(\sum_{v\mid(A,c)}v\)。

当乘积特征的导子限制为整除 \(d\) 时，196 式 (4) 中 \(j=0\) 的完整矩阵等于将其加性相位换成 (4) 左侧对应的投影函数后得到的矩阵。这由单位群正交给出。其范数至多 \(\varphi(q)\|\Pi_d{\rm e}_q(-A\,\cdot)\|_\infty\)。对精确导子 \(d\) 作除数反演仍有相同上界乘 \(N^{o(1)}\)，因为若 \(c\mid c'\) 则 \((A,c')/c'\le(A,c)/c\)。额外的固定组导子条件可再按 196 (5) 收缩和反演。由 196 式 (3) 的左右系数平方和界，全部导子 \(d\le D\) 的费用为
\[
 \ll\frac{N^{1+o(1)}}T\sum_{d\le D}\sum_{c\le 2T/d}\frac{(A,c)}c
 \ll N^{1+o(1)}D/T .
\]
若只取 \(c\ge M\)，先数 \(d\le2T/c\)，所需上界变为 \(N^{1+o(1)}\sum_{c\ge M}(A,c)/c^2\ll N^{1+o(1)}/M\)，按 \(d'\mid (c,A)\) 估尾和即可。这证明 (2) 及 (1)。[196 的矩阵及投影](196-nearly-full-conductors-for-both-character-powers.md)

还有逐素数的精确零项。若 \(p^\nu\parallel q\)，乘积特征在该处的导子为 \(p^j,\ j>0\)，局部完整 Gauss 和只有在 \(v_p(A)=\nu-j\) 时才非零。按模 \(p^j\) 分组，先用几何级数，再用本原 Gauss 和在非单位频率为零即得。若 \(j=0\)，得到 \(c_{p^\nu}(A)\)，只可能在 \(v_p(A)\ge\nu-1\) 时非零。

例如取素数 \(p\nmid A\)。若 \(\chi,\eta,\chi\eta\) 均非主，记 \(T_F(\chi)=\sum_{(n,p)=1}f_n\chi(n)\)，\(T_G\) 同理，\(f_n,g_m\) 为整盒系数。把两边单侧 Gauss 因子乘回，(1) 在这个模数的贡献为
\[
 \frac{b_p p}{(p-1)^2}\sum_{(\chi,\eta)\in\mathcal E_p}
       T_F(\chi)T_G(\eta)\overline{\chi\eta}(A)\,
       J(\bar\chi,\bar\eta).
\]
这里 \(J(\bar\chi,\bar\eta)=\sum_{x\bmod p}\bar\chi(x)\bar\eta(1-x)\)，特征在零处延零。公式由 \(\tau(\bar\chi)\tau(\bar\eta)=J(\bar\chi,\bar\eta)\tau(\overline{\chi\eta})\) 得到。此时 \(|J|=\sqrt p\)。式 (1) 要达到整个 \(o(A)\)，仍须估计这些相位与真实左右素数槽特征系数的相关，以及复合模数的对应项。
