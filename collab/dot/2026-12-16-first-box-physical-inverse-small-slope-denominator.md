# 真倒数行：小既约斜率分母可支付

沿 [真倒数行及整数斜率](2026-12-16-first-box-physical-inverse-row-integer-slope.md)。
这不是完全 \(X\) 的小 \((K,X)\) 窗口，也不在硬切的 \(d,e\) 上
成立。仍只取完整两提升及四异真右分母条件。
在正外素数支 \(p'\mid X,\ (K,Q)=1\) 上，设
\[
         g=(|K|,|X|),\quad b=|K|/g .
\]
则四异真倒数行残差的 \(1\le b\le A^{.022}\) 子区
相对原目标平方尺度 \(N^2S^5\) 有固定负幂。
其中 \(b=1\) 是已付整数斜率；\(b>1\) 才是新切片。
整个其余 \(b\)、原线性目标或 D8 不由此闭合。

## 1. 保持真实低分母时的 Ramanujan 因子

固定 \(b\ge1\)，令 \(\eta=\operatorname{sgn}K\)，
\(K=\eta g b\)。因 \(p'\nmid K\)，精确有
\(X=p' g j\)、\((j,b)=1\)。\(b=1\) 允许 \(j=0\)；
\(b>1\) 无这一项。且 \((b,Q)=1\)。
作 \(\widetilde t'=t'+\eta H j/b\)，原实相位
\[
         e\left(-\frac rM\left(\frac X{p'}+\frac{K t'}H\right)\right)
\]
成为 \(e(-r K\widetilde t'/(HM))\)。
每个右素数腿则由互反
\(e_v(a_v\eta p'j\bar b)\,e(-\eta a_v p'j/(bv))
   =e_b(-\eta a_v p'j\bar v)\)
化为这个模 \(b\) 的因子乘原 \(a_v,\widetilde t'\) 因子。
第二腿的共轭一直保留。模 \(u\) 的
\(e_u(-A K\overline{\ell Q})\) 不动。

把 \(j=bm+j_0\)，对 \(m\) 完整 Poisson，正好恢复
第四帽频数 \(a'\)：
\[
 \sum_m\overline{G_{p'}(\widetilde t'-\eta H(m+j_0/b))}
     =\frac1H\sum_{a'}\overline{\Phi_{p'}(a'/H)}
          e(-a'\widetilde t'/H)\,e_b(\eta a' j_0).
\]
在模 \(b\) 的单位 \(j_0\) 上总和，即
\[
    c_b(B):=\sum_{j_0\bmod b}^{*}e_b(j_0B),\qquad
    B=Q(a_p/p-a_q/q+a_{q'}/q'-a'/p').
\]
理由是原系数 \(-\eta B\bar M\bmod b\) 与 \(B\) 的
Ramanujan 和相同（乘单位、换符号均不变）。
这是有号精确式，不能逐 \(j_0\) 用三条独立范数。
依旧 \(B\ne0,\ (B,Q)=1\)。
与原整数斜率相同的实 Fourier 反演，得每四频率因子
\[
 c_b(B)
 \sum_{\substack{K B>0,\ b\mid K\\(K,Q)=1}}
   \frac{|B|}{K^2} w(|B|/(S|K|))e_u(-A K\overline{\ell Q}).       \tag{1}
\]
这里取真倒数行的共同紧支 \(w(r/S)\)，不是完全
\(X\) 所用的非紧支权。任意有限 \(K\) 上可先恢复
这些 Fourier 级数，末尾由 \(w\) 紧支完成。
对 \(b=1\) 回到已付式；若把所有 \(b\mid |K|\)
合掉，则 \(\sum_{b\mid |K|}c_b(B)=|K|\mathbf1_{K\mid B}\)，
恰复原原除数展开，不能由此宣称对全余项有节省。

## 2. 小 \(b\) 的有号代价

在 (1) 对 \((K,Q)=1\) 作 \(\delta\mid Q\) 包含排除，
因 \((b,Q)=1\) 写 \(K=\operatorname{sgn}(B)b\delta j\)。
\(w\) 迫 \(|K|\ll HS^2\ll S^3\)，故含三枚右素数的
\(\delta\) 支原为空，特别 \(\delta\ne Q\)。
设 \(L=|B|/S\)，\(\phi(t)=t^{-2}w(1/t)\in C_c^\infty((0,\infty))\)。
整数 \(j\)-Poisson 给 \(S/(b\delta)\) 乘
\[
   \sum_{\substack{\gamma\in\mathbb Z\\
          \ell Q\gamma\equiv A\,\operatorname{sgn}(B)b\delta\ (u)}}
        \widehat\phi\!\left(\frac{L\gamma}{b\delta u}\right).
\]
在 \(b\le A^{.022}<u\) 中 \(\gamma=0\) 不可行。
给定 \(\ell,\gamma,Q,b,\delta\)，真 \(u\) 整除
\(\ell Q\gamma-A\,\operatorname{sgn}(B)b\delta\ne0\)；
非零由一枚 \(Q/\delta\) 的右素数不整除 \(bA\)。
一起数 \(u,\ell,\gamma\)（\(\ell\) 允许正负），
有效 \(\gamma\) 宽 \(G=N b\delta/L\)，有
\(\lesssim P G\) 个加权配置；当 \(G<1\) 由非零 Schwartz
尾同样成立。对过大 \(\gamma\) 用足够阶衰减，可在
多项式范围内才用除数界。
于是对固定原 \(B\) 和四素数，真实全行合计成本
\(\lesssim |c_b(B)|\,PN S^2/|B|\)，在 \(b\) 上不
额外多出从原 \(b\mid K\) 产生的窗损。

固定 \(B\) 时原四频率/素数构型 \(\ll S^2H^2\)：
定 \(D=pq\) 及它的两短频率，\(n\) 模 \(D\) 单位，
\(B\equiv n D'\bmod D\) 钉住 \(D'\asymp D\) 的有界个
代表，再恢复右有序素数和真实短频率。
\[
 \sum_{b\le B_0}|c_b(B)|
    \le\sum_{d\mid |B|} d\lfloor B_0/d\rfloor
    \le B_0\tau(|B|) .
\]
按 \(|B|\) 倍区间加总后，
\[
         \lesssim B_0 P N S^4 H^2,\qquad
    \frac{\text{上式}}{N^2S^5}
            \lesssim B_0 H^2/(S F).
\]
\(B_0=A^{.022}\) 的最坏指数
\(.022+z+3q-2=-.00045\)（在最大角取等），
可吸任意足够小的固定尾幂。在所有剩余大 \(b\) 上
对 \(c_b(B)\) 采取同样绝对界确实失去所需幂；
不声称这给核心协方差的估计。

`check_first_box_inverse_small_slope_denominator.py` 核互反及
Ramanujan 模因子、短分母真实条件、加权和与角落。

