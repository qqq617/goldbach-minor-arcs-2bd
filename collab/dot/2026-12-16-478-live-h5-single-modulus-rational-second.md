# #478 低 D：原生二次矩化到无模数遮罩的标准 level Q

同[低 D 真样本](2026-12-16-478-live-h5-low-j-unit-fejer.md)的真实五素数修正小框，保持共同光滑真素数表 \(T(c,X)=\sum_s z_s(c,X)\)、非零短数字 \(a\)，原 \(c=ur\)、\(C=NS\)。此法另选**二次矩**与正比较，未使用先前单边、双边 Fejér 的有号遮罩。

实际 \(X=Ag\bar d_0\bmod c,\ (g,d_0)=1,\ g\le G\ll_*F,\ d_0\asymp N\)。在同一真 c，\(FN\ll c\) 使相同 X 的交叉乘积严格等于零，从既约分数恢复 \(g,d_0\)；再恢复 \(\ell=(u-d_0)/g\)，而 c 由尺度识别真 u,r。外位置数 \(O_*(N^2S)\)，因固定 \(u,d_0,r\) 后 g 整除非零 \(u-d_0\)。在真实位置作 Cauchy，二次矩的归一分母为 \(N^2S^3\)。只在正平方插入
\[
 W_c(X)=\sum_{g\le G,d\in\mathbb Z}w(d/N)\mathbf1_{d\equiv Ag\bar X\ (c)}
\]
（w 为正轴上的非负光滑帽，在实际 d 区域至少 1），再把 c 以同样的非负光滑 \(w_0(c/C)\) 放到**所有** \(c\asymp C\)，X 仍取单位。不要求 \((A,c)=1\)；不存在把原注入扩大后的主张。固定 g，令 \(b=(Ag,c)\)，允许的 d 是 b 的倍数，在真正支撑有 \(O(N/b)\) 个（过大则无）；每 d 的单位逆元至多 b 个，故 \(\sum_X^*W_c\ll FN\)。

原帽的 Poisson 除数计数在所有单位 X 上给 \(\sum_s|z_s|\ll_*S,\ B_2=\sum_s|z_s|^2\ll_*SH\)。其关键非零整数是 \(X+\kappa c\)，每个只有除数级的 s，\(\kappa\) 的 Schwartz 尺度为 \(S/H\)；删除数字零另付 S。故重复对角的归一费用 \(FH/S\)。无权一槽总二次矩至多 \(O_*(C^2SH)\)：只在非负平方把 X 补全后正交，真正不同 \(a/s\) 的交叉整数绝对值 \(O(H_*S)<c\) 不会命中。这里 \(H_*=HA^{.000020}\) 为可付任意负幂的光滑尾截。

## 非零异对的付费段

对 \(U=|T|^2-B_2\)，置真异 \(s,t,\ Q=st,\ n=at-bs\ne0,\ (n,Q)=1\)。直接在 d 上 Poisson：
\[
 W_c(X)=\sum_k\omega_c(k)e_c(Ak\bar X),\qquad
 \omega_c(k)=\frac N c\sum_{g\le G,\,g\mid k}\widehat w(kN/(gc)).
\]
\(k=gj\)，右端 \(\omega_c(0)=NG\widehat w(0)/c\)。在共同 \(j/(S A^{.000020})\) 上选固定光滑紧支截断，原外 \(w_0\) 支持的 c 全部一致可付 Schwartz 尾；绝不对 c 用移动硬切点。真 \(|k|\ll_*FS A^{.000020}\ll c/2\)，非零 \(\omega_c(k)\ll_*1/S\)，固定 g,k 的 c 权在 \(c/C\) 变元平滑。

- k=0 只给 Ramanujan 和。因 \(n\ne0,\ |n|<c\)，\(\sum_{c\asymp C}|c_c(n)|\ll_* C\)（按 n 的除数 b 计倍数），故归一为 \(FH^2/(NS)\)。
- 用 #578 的异对加性能量得全单位 \(\sum|U|\ll_* C^2SH\)。删一个**共同**的 \(O(A^{.174000})\) 个非零 k（例如同样大小的中心带），费用归一 \(A^{.174000}H/S\)。共同取集以维持剩余 c 的光滑权。
- \(s\mid k=gj\ne0\) 强制 \(s\mid j\)，因 \(G\ll s\)。固定 s,c，\(\sum_{s\mid k\ne0}|\omega_c(k)|\ll_*F/S\)（\(sN/c\asymp1\)）。在异对中保留与之配对的 \(\overline{T-z_s}\) 整和再取绝对值；用 \(\sum_s|z_s|\ll_*S\)、\(\sum|T|\ll_*C^2\sqrt{SH}\)，得 \(F\sqrt{H/S}+FH/S\)。两个不同 s,t 同时整除 k 为空，因真 \(|k|\ll_*FS A^{.000020}\ll S^2\)。

真实 16 角点依次给重复、零 k、短非零 k、s 整除 k 费用指数 \(-.118965,-.207468,-.001294,-.031313\)（小幂前）。不声称其余 k 已付。

## 剩余严格标准 level

取 \(\mathrm{Kl}_d(a,b)=\sum_x^*e_d(a\bar x+bx)\)。当 \((c,Q)=1\)，CRT 给
\[
 \mathrm{Kl}_{cQ}(AkQ,n)
 =\mathrm{Kl}_{c}(Ak,n\bar Q)\,\mathrm{Kl}_{Q}(0,n\bar c)
 =\mu(Q)\mathrm{Kl}_{c}(Ak,n\bar Q).
\]
若 \(p\mid(c,Q)\)，在 \(cQ\) 的 p 部分指数 \(a\ge2\)，第一参数 p 非单位且第二参数 p 单位。单位 \(x=x_0+p^{a-1}t\) 上的内完整 t 和由第二参数给非平凡加性字符，故严格为零。于是原 \((c,Q)=1\) 条件可在 **level Q 的 \(cQ\) 核**中完全移除；原模 c 的逆元表达不在非单位处解释。对每个真实 Q,k,n 保留同一个光滑 c 权；这是标准同 cusp 的 level-Q 模数和，内标签也未被假装独立。真过渡尺度 \(AFH\asymp_{\log}C^2\) 只说明自然参数位置，不给谱节省。完整有号 Q 平均仍待估，未形式化。
