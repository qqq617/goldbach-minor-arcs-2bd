# 整数 r 除数切换：四素数盒的本征谱平方和

这是 [整数 r 除数切换](2026-12-16-first-box-integer-r-divisor-switch.md)
中的一个真实系数范数，不是所需的有符号负主项。下面形式以四枚
不同右素数 \(s_i\asymp S\) 为准，\(D=\prod_{i=1}^4s_i\)；
\(0<|b_i|\lesssim H\ll S\)，
\(n(\mathbf b)=\sum_i\varepsilon_i b_i D/s_i\)，
\(\varepsilon=(1,1,-1,-1)\)。
给定 \(\mathbf s,k\ne0\)，令
\[
 A_{\mathbf s}(k)=\sum_{r\asymp S} r\omega(r/S)
            \sum_{\mathbf b:\,n(\mathbf b)=rk} c_{\mathbf s,\mathbf b}
\]
且 \(c,\omega\) 一致有界（允许共同小幂损失、任意有号系数）。
不必外添 \((r,D)=1\)，因 \(n\) 在每个 \(s_i\) 是单位。
有
\[
 \boxed{\qquad\sum_{\mathbf s,k\ne0}|A_{\mathbf s}(k)|^2
                          \lesssim S^6 H^4.\qquad}
\]
弥补了逐个右组粗糙地设定 k 支撑密度的缺陷；系数真正住在有理
分子方程给定的稀疏窗中，但尚未在各右组之间使用符号。

平方后固定有限解，写 \(r=d a,\ r'=d b,\ (a,b)=1\)，\(a,b\asymp M\)；
此处 \(d\) 是两 r 的 gcd，不是任务左素数。每对位置满足
\[
 b n(\mathbf b)=a n(\mathbf b'),\quad
 b b_i-a b_i'=s_i c_i,\quad \sum_i\varepsilon_i c_i=0 .
\]
中间式由第一式在 \(s_i\) 上取模并用右素数各异，最后一个式由除 \(D\)
得到。\(d\mid n\ne0\)，故对固定分解参数其重数至多除数级；
原两 r 权至多 \(O(S^2)\)。
若 \(c_i=0\)，则 \(b_i=a v_i,\ b_i'=b v_i\)，有 \(O(H/M)\) 个
非零 \(v_i\)，以及 \(O(S)\) 个 \(s_i\)；特别该分支要求 \(M\ll H\)。
若 \(c_i\ne0\)，直接有 \(O(H^2)\) 个两短标签，其非零差只给除数级
\(s_i\)。每个倍区间有 \(O(M^2)\) 个 \(a,b\)。

对 \(0,1,2,3\) 个非零 \(c_i\)，先不使用 \(\sum\varepsilon_i c_i=0\)，
上述计数分别至多
\[
 S^6H^4,\quad S^5H^5,\quad S^4H^6,\quad S^3H^8
\]
（负幂按最小倍区间，正幂按最大 \(M\ll H\)）。
它们都不超过所需主界。全四非零时，单独使用除数界会给
\(S^4H^8\)，其 \(H^4/S^2\) 因子在此闭盒**略为正幂**，不能删去。

为此固定 \(a,b\) 并设 \(C_M\asymp MH/S\) 为 \(|c_i|\) 的上界，
若 \(C_M<1\) 则该分支为空。令 \(W(c)\) 数
\(b x-a y=s c,\ x,y\asymp_{\rm abs}H,\ s\asymp S,\ c\ne0\) 的标签。
有
\[
 \sum_{c\ne0}W(c)\lesssim H^2,\quad
 W(c)\ll H^2/|c|+H,\quad
 \sum_{0<|c|\le T}W(c)\lesssim H(1+TS/M).
\]
第一及第三个界用非零差的除数计数、对每个 \(x\) 数落在长度
\(O(TS/M)\) 区间内的 \(y\)；第二个界设 \(e=(a,|c|)\)，
先钉 \(x\equiv0\bmod e\)，再为 \(y\) 固定模 \(|c|/e\) 的一类，
给 \((1+H/e)(1+He/|c|)\ll H^2/|c|+H\)。
给定 \(x,y,c\)，\(s\) 唯一。

在 \(\sum_i\varepsilon_i c_i=0\) 中取阈值 \(T=C_M^{4/5}\)。
如有较大的 \(|c_i|\)，另外三项固定后它唯一，故费用
\(\lesssim H^8/C_M^{4/5}+H^7\)。若全在短阈值内，第三个
界四次乘积给
\(H^8(T/C_M)^4=H^8/C_M^{4/5}\)（\(M\lesssim S\)）。
乘 \(O(M^2S^2)\)，在 \(M\) 的倍区间相加得
\(\lesssim S^4H^{36/5}+S^4H^7\)，也 \(\ll S^6H^4\)
（角点上 \(H^{16/5}\ll S^2, H^3\ll S^2\)）。
这支付全四非零分支。

**作用与限制。** 固定 \(\mathbf s\) 的双线性配对另一边为
\(G_D(k)=\sum_{u,\ell} w(\ell/P)e_u(-A k\overline{\ell D})\)；
在 \(|k|\lesssim H S^2\) 上确实可以对素分母 \(u\) 用普通加法大筛，
因频率 \(-A\overline{\ell D}/u\) 在各 \(u\) 及同一 \(u\) 的
\(\ell\) 范围内互异（\(u\nmid A D\)）。
但在 \(\mathbf s\) 空间先取 Cauchy 后，这个配对的规模
\(S^5 H^2\sqrt{(HS^2) NP}\) 比参考范数 \(N^2 S^4H^2\)
还大 \(A^{.37+o(1)}\)；不能把自然的系数平方和误报为对
\(\mathfrak D+\mathfrak M\) 的有符号节省。期待的抵消必须联合
使用不同右乘积 \(D\) 而不是逐个取模长；这里未建立该剩余。

[配套检查](check_first_box_divisor_switch_spectrum.py)核对有限除数配对、支撑约束和闭框指数。
