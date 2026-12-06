# 沿实际配对位移的三个整除条件与满导子和

固定 [232 式 (6)](232-translates-along-the-actual-pair-displacement.md) 的偶数 \(A\)，以 \(S(A)\) 表示那两个显式和之差。保留 Dirichlet GRH。使用 [234 式 (3)–(5)](234-three-prime-labels-with-the-same-weights-for-both-signs.md) 所得的真实配对、孤立条件与三个素因子 \(r,s,t\mid v+j\)。这一篇以配对自身的 \(j\) 为步长，检验整段长度为 \(q=rst\) 的等差数列。

对 \(h\bmod q\) 取中心代表 \(\tilde h\in[-(q-1)/2,(q-1)/2]\)。设
\[
 F_E(h)=V(v+\tilde h j),\qquad
 D_q(h)=\sum_{E\in\mathcal I_q}\sigma_E b_{E,q} F_E(h).
\]
只把这 \(q\) 个实际值作为有限表。记 \(M=\lfloor L/\ell^{2J+12}\rfloor\)，则每一条保留边都有
\[
 F_E(h)=0\quad\text{若 }0<|\tilde h|\le M
                      \quad\text{或}\quad (h-1,q)>1.                \tag{1}
\]
前一个零来自 232 的孤立性和 \(V(v+j)=0\)。后一个零在整条长数列上成立。确实，若 \(d\in\{r,s,t\},\ h\equiv1\bmod d\)，则 \(d\mid v+\tilde h j\)。而命中的两枚素因子都大于 \(A^{.4445}>d\)。两个条件在同一条真实配对上同时使用。

## 每个有理频率中出现三个素数坐标

取 CRT 单位元 \(u_d=(q/d)\overline{q/d}\)，逆元按模 \(d\) 取。对非空子集 \(T\subset\{r,s,t\}\)，\(h_T=\sum_{d\in T}u_d\) 在每个 \(d\in T\) 上等于 1，故 \(F_E(h_T)=0\)。因而有逐边精确的三重差分
\[
 F_E(0)=\sum_{T\subset\{r,s,t\}}(-1)^{|T|}F_E(h_T).               \tag{2}
\]
写 \({\rm e}(u)=\exp(2\pi i u)\)，令
\(\widehat D_q(\mathbf k)=\sum_{h\bmod q}D_q(h)
 {\rm e}(-\sum_d k_d h/d)\)。在任意起点 \(h_0\) 将所选坐标从 \(h_0\) 改为 1，即把 \(h_0\) 换为 \(h_0+(1-h_0)h_T\)。所有非空子集仍逐项给零。对 (2) 的这个版本作 CRT 反演，得到
\[
 D_q(h_0)=\frac1q
  \sum_{\substack{\mathbf k\bmod(r,s,t)\\ k_d\ne0\bmod d\ \forall d}}
       \widehat D_q(\mathbf k)
           \prod_{d=r,s,t}
                  \big({\rm e}(k_dh_0/d)-{\rm e}(k_d/d)\big).        \tag{3}
\]
在 \(h_0=0\) 时，(3) 用满加性导子 \(q\) 的频率精确表示目标标签质量。任何一个素数坐标为零，乘子就严格为零。对 \(0<|\tilde h_0|\le M\)，同一组系数满足左端为零的矩等式。

## 固定标签后的五条线性式

对每组 \(q\) 和 \(0<|\tilde h|\le(q-1)/2\)，即使把两个符号相加，也有
\[
          \sum_{E\in\mathcal I_q}b_{E,q}F_E(h)
                \ll_{J,B}\frac1q\left(\frac{A\ell^{J+9}}{L}
                                                    +A^{.08}\right). \tag{4}
\]
在 (1) 上直接为零。其余位置固定 \(a,j,q,h\)。保留 \(v\equiv-j\bmod q\)，以 \(n=(v+j)/q\) 为整数变量。须同时筛五个整数
\[
            v,\quad v+j,\quad A-av,\quad A-a(v+j),\quad v+\tilde h j .
\]
用 232 的 \(z_*=A^{\delta_*}\)，小于组成 \(q\) 的三枚素数。每个所筛素数上 \(n\mapsto v=qn-j\) 可逆，五根与 232 式 (2)、(3) 相同。因 \(\tilde h\ne0,1,\ j\ne0,\ a(q+1)|j|<A/2\)，它们作为有理数互异，局部补因子 \(\ll\ell^5\)。这次整数区间的长度是 \(O(A/(a q))\)。[228 的分带筛](228-four-linear-forms-at-a-short-single-hit-displacement.md) 因而给每组
\[
             O\!\left(\frac{A\ell^5}{a q L^5}\right)+A^{.001+o(1)}
\]
个候选。乘上 234 式 (4) 的单对权界，对 \(O(W_a)\) 个 \(j\) 再对 \(a\) 合计。取整费用为 \(A^{.075+o(1)}\)，小于 \(A^{.08}/q\)，这里 \(q\le A^{.000455}\)。这证明 (4)。因 \(\beta_q\asymp1/q\)，按标签归一化后此界仍一致。

## 三个短窗里的剩余差

还可以把 (3) 的满导子表示缩到三个短窗，代价为逐偶数 \(o(A)\)。取 \(D=\lfloor(L/\ell^{2J+12})^{1/3}\rfloor,\ H_d=\lfloor d/D\rfloor,\ c_d=\lfloor d/3\rfloor\)。用 [236 式 (3)](236-three-short-frequency-intervals-for-the-isolated-hit-difference.md) 中这些参数的核 \(K_{\mathbf c}\)，设
\[
 \begin{split}
 B_A(q)&=\sum_{h\bmod q}K_{\mathbf c}(h)\,D_q(-h)\\
 &=\frac1q\sum_{\substack{|k_d-c_d|_d<H_d\\ d=r,s,t}}
       \widehat D_q(\mathbf k)
       \prod_{d=r,s,t}\frac d{H_d}
                   \left(1-\frac{|k_d-c_d|_d}{H_d}\right).          \tag{5}
 \end{split}
\]
所有频率都仍有满导子，合计为 \(O(q\,\ell^{2J+12}/L)\) 个。核的零位移权为 1。由 (4) 及 \(\sum_{h\bmod q}|K_{\mathbf c}(h)|\ll D^3\)，逐标签有 \(|B_A(q)-D_q(0)|\ll_{J,B}\beta_q A\ell^{-J-3}\)。结合 234 式 (5) 及其与 \(S(A)\) 的关系，得到
\[
 \boxed{\displaystyle \sum_{q\in\mathcal Q_A}\beta_q
         \left|B_A(q)/\beta_q-S(A)\right|
              \ll_{J,B} A\ell^{-J}+AL^{1-B}.}                       \tag{6}
\]
所以在每个例外偶数 \(A\) 上，\(\sum_q|B_A(q)|=o(A)\) 与 \(S(A)=o(A)\) 等价。式 (5) 同时保留真实标记的符号、命中的孤立性和未命中端的三个整除条件。

目前 (1)、(3)、(4) 控制了非零位置、低导子在表示式中的贡献以及非零位置的若干满导子矩。它们还容许有限表 \(D_q(h)=c_q{\bf1}_{h=0}\)。这个例子对任意 \(c_q\) 都满足所有这些零条件，代入 (5) 恰得 \(B_A(q)=c_q\)。因此仍要估计实际两类 \(e\) 产生的中心值，才能得到逐例外偶数的 \(o(A)\)。[238 的整个未命中商](238-the-entire-missed-quotient-as-an-additive-conductor.md) · [有限复算](check_233_238.py)
