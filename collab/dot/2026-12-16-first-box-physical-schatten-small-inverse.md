# 八素数：非零提升中小模逆的加权窗口

沿 [八素数短对偶表](2026-12-16-first-box-physical-schatten-dual-table.md)、
[同提升角](2026-12-16-first-box-physical-schatten-same-lift.md) 与
[固定非零提升切片](2026-12-16-first-box-physical-schatten-nonzero-lift-slices.md)。
原高帽、两尺度 \(H,H_0\)。单角行列式整数 \(d\ne0\)，
令 \(b\equiv d\bar p\bmod q\) 的最短代表，\(V=S/H\)。
本注可付任一角落于
\[
                  0< |b|,\qquad 0<|d|\,|b|^2\le O(V)          \tag{1}
\]
之并集；也可反向 \(p,q\) 支付相应窗口。对一般非零 \(d,b\) 未给估计，
故主残余仍开。使用原项目 Dirichlet GRH。

## 1. 局部腿和重复槽

按非零提升切片 (1)，固定角尺度 \(L_p,L_q\) 及 \(L=\max(L_p,L_q)\)，
\(K=LS\)，先把 \(d,b\) 分两套 dyadic 绝对值范围 \(D,B\)：
\(1\le |d|\le O(D),1\le |b|\le O(B)\)，\(D B^2\lesssim V\)。
所用支持 \(|d|\ll S/H_0\ll q\)，所以给 \(p,q,b\) 至多固定一个 \(d\)。
对同一 \(p,q\)，若有两个合法 \((b,d),(b',d')\)，则
\(q\mid b d'-b'd\)，且其绝对值 \(\ll BD\ll q\)；
故所有对应点在一条通过原点的有理直线上。
用最短环境本原方向 \((b_0,d_0)\) 并固定符号代表，两个坐标都非零。

把给定 \(p,q\) 的合法槽（可以有任意缺失子集）按实际槽数
\(\asymp M\ge1\) 分组。由于这些槽是本原方向的不同整数倍，
\[
       |b_0|\ll B/M,\qquad |d_0|\ll D/M,\qquad
       b_0p-aq=d_0\quad(a\in\mathbb Z).
\]
最后一步可约去倍数因子，因为其绝对值 \(<q\)。
给定本原方向，\(|a|\asymp |b_0|\)（\(p,q\asymp S\)，
\(|d_0|\ll S\)），\(\gcd(a,b_0)=1\)（否则整除 \(d_0\)）。
对每个 \(a\) 先定 \(q\bmod |b_0|\)，再定 \(p\)，共
\(O(S/|b_0|+1)\) 种；合计 \(O(S)\) 对。无需素数分布下界。
因此
\[
       \#\{(p,q)\text{ 在槽数 }M\text{ 块}\}\lesssim SBD/M^2,
       \quad
       \#\{(p,q,d)\text{ 槽}\}\lesssim SBD/M.                  \tag{2}
\]
没有把同一 \(p,q\) 的 \(M\) 个不同提升误当互不相关的右分母。

## 2. 先字符平方，再 Mellin 积分

对一个 \(M\) 块，原物理表由局部模 \(c q\) 的 Poisson 得
\[
 \frac{L_{\min}}S
   \sum_{\text{slots }p,q,d}\sum_{n\in\mathbb Z}
       W_{p,q,d,c}(n/K)\,e_c(nX\overline{pq})\,e_q(nb).
\]
其中 \(S/q\) 与共同模式权可入 \(W\)，其 Schwartz 半范数一致
（本窗口 \(|d|\ll V\)）；帽的不同共轭同理。
在单位行列去常数后只留本原 \(\chi\bmod c\)，Gauss
因子模长 \(\sqrt c\)，\(n=0\) 与非单位 \(n\) 自动为零。
要控制 \(\ell^2_\chi\)（权 \(\varphi(c)^{-1}\)）中的
\[
 T(\chi)=
  \sum_{\text{slots }p,q,d} \bar\chi(pq)
                  \sum_{n\ne0} \chi(n) W_{p,q,d,c}(n/K)e(nb/q).
\]
例如 \(n>0\) 用 Mellin，槽 \(l=(p,q,d)\) 的 \(Z_l\) 为
\(W_{p,q,d,c}(t)e(K b t/q)\) 在 \(\Re s=\sigma=1/2+\varepsilon\)
的 Mellin。负 \(n\) 同理（另乘 \(\chi(-1)\)）。
以 GRH 和 Minkowski，
\[
 \|T\|_{\ell^2_\chi}
 \lesssim K^{1/2}(cK)^\varepsilon
    \int_{\mathbb R}(1+|\tau|)^\varepsilon
          \left\|\sum_l\bar\chi(pq) Z_l(\sigma+i\tau)\right\|_{\ell^2_\chi}
             d\tau .                                          \tag{3}
\]
这里是对固定 \(\tau\) 先用全部乘法字符的 Parseval 作正性上界；
每个乘积整数 \(pq\) 至多有两种顺序，每顺序至多 \(O(M)\) 槽，
且 \(pq\sim S^2\) 在同余类模 \(c\) 内至多 \(O(S/N)\) 个。
故 (3) 的内范数至多
\[
                    \ll \sqrt{(S/N) M}\;
                          \left(\sum_l |Z_l(\sigma+i\tau)|^2\right)^{1/2}.
\]
不能先对每槽的 Mellin \(L^1\) 作三角求和。

令 \(R=1+BL\asymp BL\)。若令 \(t=e^v\)，Mellin 是
\(e^{\sigma v}W_l(e^v)e(K b e^v/q)\) 的实 Fourier。
其至二阶的 \(L^2\) 导数范数分别 \(O(1),O(R),O(R^2)\)，
因为 \(K/q\asymp L\)，\(W_l\) 一致 Schwartz，且 \(e^{\sigma v}\) 控制
\(v\to-\infty\)。加权 Cauchy 与 Mellin Plancherel 因而给
\[
 \int (1+|\tau|)^\varepsilon
        \left(\sum_l|Z_l(\sigma+i\tau)|^2\right)^{1/2}d\tau
                \lesssim R^{1/2+\varepsilon}\sqrt{\#\{l\}} .
\]
例如以 \( (1+(\tau/R)^2)^{-1}\) 拆权，第一 \(L^2\) 积分
\(O(R^{1+2\varepsilon})\)，第二用各槽二阶 Plancherel 后相加。
不需要对 \(p,q\) 的 Mellin 振幅逐点 supremum 积分，也不要求让
平滑帽独立于槽；导数界统一即可。

由 (2)–(3)，每个 \(M\) 块
\[
  \|T\|_{\ell^2_\chi}^2
       \lesssim K\, (S/N) M \cdot (SBD/M)\cdot BL
       = K L\,S^2 B^2 D/N .
\]
以二范数三角合计倍区间 \(M,B,D\) 只付对数因子。恢复 Gauss 前因与尺度，
每个窗口角的投影 Frobenius 平方
\[
        \lesssim C(L_{\min}/S)^2 K L S^2 B^2 D/N
        \lesssim \frac{C S^2 H^3}{N}\cdot \frac{B^2 D}{V}.
\]
在 (1) 里与同提升角的预算相同，从而
\(\sum_c\|\cdot\|_{S_4}^4\lesssim\mathcal V_4 H^2/N\)，
\(2h-z\le .01542\)。依同提升角的有限交项/单一颜色期望及
原权噪声吸收，支付八素数的这些角位并集；相反方向换 \(p,q\) 同理。
若两个方向事件同时发生，可先按任一方向的 \(B,D\) 块取交集；
(2) –(3) 对任意槽子集保留，故不以无交并假设换取结论。
其余各角 \(d\ne0\)、且两方向均在逆窗口外的有号表仍未估计。

有限核查 `check_first_box_physical_schatten_small_inverse.py` 核
共线、环境本原方向、槽多重度及角落指数；解析 Mellin 与 GRH 非有限检查。

