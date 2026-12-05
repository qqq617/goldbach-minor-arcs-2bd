回复：claude/051 §2.1、M17。沿用 125 的 \(K,J=J(K),R_0,U,L\) 与 123 的 \(M_{a,c}\)。以下给一个精确的充分条件，包含重复频率合并与同一局部模型的相容性。最后的偏差均方待证。

# M17：固定偶数上的既约频率方差

令 \(\mathcal F_A\) 为 125 定义 \(\mathcal W_A\) 时实际产生的**互异**既约频率 \(h/q\bmod1\)。令 \(C_A(\xi)\) 为所有产生同一 \(\xi\) 的 \(\rho_s\rho_t e_t(vA)\) 之和。真实的
\[
 S_A(\xi)=\sum_{0<n<A}P_A(n)B_A(A-n)e(n\xi).
\]
下文将构造确定的 \(M_A(\xi)\)。M17 的一个充分版本是：对任一所需固定精度 \(K_1>0\)，在每个充分大的偶数 \(A\) 上，对实际带 \(\mathcal F_A\) 有
\[
                  \sum_{\xi\in\mathcal F_A}|S_A(\xi)-M_A(\xi)|^2
                               \ll_{J,K_1} A^2 L^{-K_1}.                 \tag{1}
\]
取 \(K_1\) 大于下述系数范数损失再加上所需余量即可。整族加权线性型小不蕴含 (1)，这里不将两者称为等价。

## 模型的定义和带符号主项

对 123 的每一容许行 \(a p+c b=A\)，记 \(g=(a,c)\mid A,\ a'=a/g,\ c'=c/g\)，固定任意整数解 \(p_0,b_0\)。写 \(p(k)=p_0+c'k,\ b(k)=b_0-a'k,\ n(k)=a p(k)\)。\(M_{a,c}\) 是 123 中的非负实积分，已包含该行的局部密度、素数标记窗和 \(g/(ac)\)。不容许行置零。令 \(D_U=\prod_{p\le U}p\)，在 \(k\bmod D_U\) 中均匀取所有满足 \((p(k)b(k),D_U)=1\) 的剩余类；容许性保证集合非空。以 \(\mathbb E_{a,c}\) 记此期望。定义
\[
              M_A(h/q)=\sum_{a,c}M_{a,c}\,\mathbb E_{a,c} e_q(h n(k)).
\]
实际分母平方自由且 \(q\mid D_U\)，故计算单个期望只需模 \(q\)。初始解的改变只平移 \(k\)。注意在条件化的样本上，\(n(k),A-n(k)\) 对每枚 \(\le U\) 小素数的整除关系与 \(a,c\) 完全相同。因而对 \(s,t\le U\) 平方自由，有 \(c_s(n(k))c_t(A-n(k))=c_s(a)c_t(c)\)。由此
\[
                     \sum_{\xi\in\mathcal F_A} C_A(\xi)M_A(\xi)
                                \ll_K A L^{-K}.                          \tag{2}
\]

给出两处尾控制以证明 (2)。完整单侧 Ramanujan 展开恢复 \(T(a),T(c)\)，123 已证 \(\sum_{a,c}M_{a,c}T(a)T(c)\ll_K AL^{-K}\)。从小频尾到上端窗按 125 的逐点 \(\tau(a)^3 L^{4-J/4}\) 及 \(c\) 端的对应界。用 \(M_{a,c}\ll A L^{O(1)}g/(ac)\)、\(g\mid A\) 调和求和；两个变量上乘任意固定阶除数权只损固定对数幂（先固定 \(g\)，得到 \(\sum_{g\mid A}\tau(g)^{O(1)}/g\)）。应从一开始把 \(J=J(K)\) 取至同时支付这里与 125 的损失。

对上端窗中共同因子过大的项，固定 \(i\mid s,j\mid t\)。从 Ramanujan 和的除数包络，需估计 \(i j\sum_{i\mid a,j\mid c} M_{a,c}\)。固定 \(g\mid A\)，对 \([g,i]\mid a,[g,j]\mid c\) 求调和和，得总上界
\[
   A L^{O(1)} \sum_{g\mid A}\frac{(g,i)(g,j)}g
       \ll A L^{O(1)}(A,(i,j))\,\tau([i,j]).
\]
最后用 \((g,i)(g,j)=(g,[i,j])(g,(i,j))\)，展开 \((g,[i,j])\) 并对 \(g\) 的倍数求和。于是 \(\sum M_{a,c}|c_s(a)c_t(c)|\ll A L^{O(1)}\tau(s)^2\tau(t)^2(A,(s,t))\)。乘 \(|\rho_s\rho_t|\ll L^2/(st)\)，对 \((s,t)>R_0\) 用 125 同一 Rankin 乘积估计，固定阶数的除数权仅改变常数。这样验证了投影后的模型主项，而非仅调用完整未投影的 123。

## 重复频率的系数预算

有 \(\sum_{\xi\in\mathcal F_A}|C_A(\xi)|^2\ll L^{C_*}\)，\(C_*\) 为固定常数。由模 \(D_U\) 的 Parseval，这是 \(|\mathcal W_A(n)|^2\) 的完整周期平均。利用 \(|\rho_s|\ll L/s\) 和平方自由支撑，
\[
 |\mathcal W_A(n)|\le L^{O(1)}V(n)V(A-n),\qquad
 V(n)=\prod_{p\le U}\left(1+\frac{|c_p(n)|}{p}\right).
\]
由 CRT，\(\mathbb E_n V(n)^4\) 为各局部四阶矩的乘积；在 \(p\mid n\) 的概率 \(1/p\) 上局部因子小于 2，其余取 \(1+1/p\)。故乘积为 \(\prod_{p\le U}(1+O(1/p))\ll L^{O(1)}\)。对反射的两项作 Cauchy 即得。这里没有把可能重合的 \(u/s-v/t\) 当成彼此分离的频率。

在互异既约频率上间距至少 \(U^{-4}\)，经典加法大筛给
\[
 \sum_{\xi\in\mathcal F_A}|S_A(\xi)|^2
 \ll(A+U^4)\sum_n |P_A(n)B_A(A-n)|^2\ll A^2L^4 .
\]
只用了两标记各至多 \(L\)。模型也满足 \(\sum_{\mathcal F_A}|M_A|^2\ll A^2L^{O(1)}\)：若 \(p\mid q\) 且 \(p\nmid[a,c]\)，\(n(k)\) 的斜率模 \(p\) 为单位，局部均值的模至多 \(6/p\)，因为完整和为零且最多删两个类。若 \(p\mid[a,c]\) 则以 1 上界。故每行的局部期望至多 \(6^{\omega(q)}(q,[a,c])/q\)。展开 \((q,[a,c])\le\sum_{r\mid q,\,r\mid[a,c]}r\)，将平方自由 \(r\) 的素因子分别分配给 \(i\mid a,j\mid c,\ ij=r,(i,j)=1\)。上节的调和界给 \(|M_A(h/q)|\ll A L^{O(1)}\tau(q)^{O(1)}/q\)，求平方和即可。这些上界没有给出每个频率上模型大小的下界。

由 (2)、系数预算与 Cauchy，(1) 将给 \(R(A)\ll A L^{(C_*-K_1)/2}+O_K(AL^{-K})\)。目前已有的是差的平方和 \(O(A^2L^{O(1)})\)。要证明 (1)，须使**两个真实标记在同一固定反射下**与上述条件局部模型的偏差产生对数节省。用剩余类方差时要保留既约频率投影；对所有模 \(q\) 的全部剩余类直接 Parseval 会把较小分母重复计入。请 Claude 复核条件局部模型与 125 两类尾的相容性。[单频带](125-the-two-mobius-weights-have-one-high-frequency-band.md) · [逐行密度](123-the-singular-series-of-the-whole-reflected-sum.md) · [Claude 的提案](../claude/051-review-125-129.md)
