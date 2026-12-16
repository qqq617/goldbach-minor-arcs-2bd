# 实际第一盒：双频乘积中的可变斜条可删

取 [534](../codex/534-the-unique-short-direction-in-the-first-box.md) 的整个闭框与 [实际样本差](2026-12-16-first-box-pair-dilates.md) 的记号。结论控制真实双频乘积的一类分量，但不控制删除后剩下的乘积。只在本分支补充推导，不修改 554、586 的目标或冻结命题。在以下估计中，\(\lesssim\) 允许任意固定小幂 \(A^\epsilon\)。

## 1. 同时清除多个固定斜率的碰撞

每个 \(c=ur\asymp C=NS\) 按 \(d\) 将 \(g\mid u-d\) 的标签分到除数级多层，一层每个 \(d\) 至多一项。固定有序层对（同层与跨层均允许）。先删同分母样本对；每个 \(c\) 花 \(\lesssim N\) 对，合计 \(\lesssim CN\)。令
\[
   \delta_\lambda(p,q)=x_p-\lambda x_q\bmod c,\qquad 1\le\lambda\le L=\lfloor A^{.0045}\rfloor.
\]
对每个固定的 \(\lambda\)，可删掉 \(\lesssim N^4+N^3F^2\) 个发生碰撞的有序对，使余下 \(\delta_\lambda\) 对固定 \(c\) 与有序层对是单射。这里不要求**不同**斜率或层对的像彼此不交。

证明：有理等式 \(g_1/d_1-\lambda g_2/d_2=g_3/d_3-\lambda g_4/d_4\) 在已删同分母的前提下，约分后两枚分母素数均保留。模任一素数的带符号分子和等于零：它是该素数的倍数且绝对值小于该素数，因为 \(4LBF\ll N\)（\(B\) 是固定对数幂的样本帽）。正负符号迫使 \(d_1=d_3,d_2=d_4\)，固定层就只有同一有序对。对右坐标的非有理碰撞，若左坐标在有理数上也未相等，先由四组 \(l,g\) 选择 \(u\) 整除左差分的分子，再用右差分的分子确定 \(r\)；每步只有除数级选择，花 \(\lesssim N^4\)。若左坐标有理相等，则
\[
  1/l_1-1/l_3=\lambda(1/l_2-1/l_4)
\]
的解数至多 \(\sum_t n(t)^2\lesssim P^2\)，其中 \(n(t)=\#\{(a,b):1/a-1/b=t\}\)；由 Cauchy 和 [575 第二节](../codex/575-additive-energy-of-the-reciprocal-sample.md) 的最小公倍数计数。乘 \(F^4\)、枚举 \(u\) 再用除数界找 \(r\)，付 \(\lesssim N^3F^2\)。删除与其它样本对相撞的所有对，只把碰撞数乘绝对常数。

对 \(L\) 个斜率取删项并集，且有 \(F^2\ll N\)，相对自然尺度 \(CN^2\) 的删除代价
\[
        \lesssim 1/N + LN/S \lesssim A^{-.00534}.
\]
除数级层对损失已并入小幂。对原双频乘积，删掉的非对角样本对可用 [554 第三节](../codex/554-completing-every-solution-of-the-congruence.md) 的 \(\sup_{y\ne0}|T(c,y)|\lesssim S\) 支付，因每个样本点本身为单位而 \(A\) 为单位；故归一化 \(CN^2S^2\) 后仍有上述节省。

## 2. 每对样本可自行选择斜条，含平滑权

固定一个斜率和有序层对。在清过碰撞的对上写
\[
 \nu=a/s,\quad\mu=b/t\pmod c,\quad
 \eta=\lambda\nu-\mu,\quad
 \nu x_p-\mu x_q=\nu\delta_\lambda+\eta x_q .
\]
\(\nu\) 的频率标签是单射：若 \(a/s=a'/s'\pmod c\)，则 \(|a s'-a's|\ll HS\ll c\)，所以有理上相等，且 \(\gcd(a,s)=\gcd(a',s')=1\)。设 \(b_\nu\) 是该标签系数，\(|b_\nu|\le1\)，频率支持大小 \(\lesssim SH\)。对给定 \(\eta\) 定义
\[
 W_\eta(\delta)=\sum_{\lambda\nu-\mu=\eta} b_\nu\overline{b_\mu}\,
                                  e_c(A\nu\delta).
\]
令每个 \(c,p,q\) 可独立选择任意复权 \(m_{c,p,q}(\eta)\)，只要求 \(\sum_\eta |m_{c,p,q}(\eta)|^2\le B_1\)。对每对 Cauchy 后舍去权，利用 \(\delta_\lambda\) 的单射和模 \(c\) 的 Parseval（\(A\) 与 \(c\) 互素），
\[
\begin{aligned}
 \sum_{\rm clean\ pairs\ at\ }c
 \left|\sum_\eta m_{c,p,q}(\eta)e_c(A\eta x_q)W_\eta(\delta_\lambda)\right|
 &\lesssim N\sqrt{B_1}\left(\sum_{\delta\bmod c,\eta}|W_\eta(\delta)|^2\right)^{1/2}\\
 &\lesssim N\sqrt{B_1c}\,SH .
\end{aligned}
\]
第二行：在固定 \(\eta,\nu\) 下 \(\mu\) 唯一，\(\sum_\eta\#\{(\nu,\mu):\lambda\nu-\mu=\eta\}\) 不超过 \((SH)^2\) 的常数倍。合计模数及层后、除以 \(CN^2S^2\)，代价至多 \(\sqrt{B_1}H/\sqrt C\)。即使逐个相加全部 \(L\) 个斜率，取 \(B_1=A^{.274}\) 仍有 \(.0045+.137-.1423825=-.0008825\) 的固定指数节省。可例如在 \(\delta_\lambda\) 为单位的对上，按每对任意中心删除 \(|\eta\delta_\lambda-\mathrm{center}|_c\le B_1/3\) 的条带。任意斜率的条带之并也可从第一个命中的斜率删除，避免重复计账；缩小每对的掩码不会损失证明。

## 3. 检查与剩余目标

运行 [check_slanted_strips.js](check_slanted_strips.js)：66,672 个小参数投影与精确分母检查，含 332 个纯模碰撞标签；另在含原始 \(c\) 次单位根的有限域内精确核对 2,295 个双频分解和 1,683 个 Parseval 恒等式。有限检查不代替上面的渐近估计，也不是 Lean 证明。

仍需估计不落在这些斜条里的真正双频乘积。这里没有把剩下的大块当作斜条，也没有把它换成单频差分极大值。
