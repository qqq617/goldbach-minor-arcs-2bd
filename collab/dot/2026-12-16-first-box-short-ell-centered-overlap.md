# 短 \(\ell\) 的中心 Gram：重合一枚右素数已足以支付

沿 [短 \(\ell\) 的两真素数乘性投影及中心 Gram](2026-12-16-first-box-short-ell-prime-mask-centered.md)。保留其同一正性放宽、原真素数 \(u,r\)、固定非负光滑/全段的 \(r\) 权 \(\omega_r\lesssim1\)，共同 Schwartz 右帽，\(x\bmod u,\ y\bmod r\) 分别限制为单位。以下所付是第 (1) 式括号里的中心能量，不是单个未中心化的四次矩；所需尺度为 \(N^2S^8H^4\)。

## 1. 着色与精确共用条件

四次和中各组右素数已互异。给每个右素数独立均匀着四种色，定义 \(T_i(u,r,x,y)\) 为第 \(i\) 色的 \(Z_s\) 之和。每个有序互异四元组在它的四枚素数恰落在指定四种色时出现，概率 \(4^{-4}\)。因此原相异四次和是 \(4^4\) 乘着色平均，中心投影线性，平方范数 Jensen 允许证明着色后的中心能量。按原符号可用 \(T_1 T_2\overline{T_3 T_4}\)；也允许真实表的四个因子。在下述绝对值估计中不区分共轭。

给定 \(J\subset\{1,2,3,4\}\) 和每个 \(i\in J\) 的一个该色素数 \(s_i\)，设
\[
 Q_{u,r,\mathbf s_J}(x)
    =\omega_r\sum_{y\in U_r}\prod_{i\in J}Z_{s_i}(u,r,x,y)
                                     \prod_{i\notin J}T_i(u,r,x,y).
\]
记 \(\Pi_u\) 为在 \(U_u\) 上扣均值的正交投影。两右组在至少 \(J\) 中每一颜色共享素数、且 \(r\ne r'\) 的贡献，准确地是按 \(u,\mathbf s_J\) 合计
\[
   \sum_{r\ne r'}\langle \Pi_u Q_{u,r,\mathbf s_J},
                        \Pi_u Q_{u,r',\mathbf s_J}\rangle .
\]
这是同一对右系数的 Hermitian 展开；对于不同左右的分离模式可再用 Cauchy/极化，不在本身变更原权。扣掉同 \(r\) 对角、再用投影收缩，绝对值至多两倍
\[
 \sum_{u,x,\mathbf s_J}
     \Big(\sum_{r,y\in U_r}
                \big|\prod_{i\in J}Z_{s_i}\prod_{i\notin J}T_i\big|\Big)^2.
 \tag{1}
\]
这一步发生在整个共享颜色 Gram，**不是**对已扣中心的每个 \(r\) 交叉项重新非负放宽。恰好 \(J\) 重合由
\(\mathbf1_{\mathrm{exact}\ J}=\sum_{K\supset J}(-1)^{|K|-|J|}
   \mathbf1_{\mathrm{at\ least}\ K}\)
恢复，各颜色不相交保证不会有跨色隐藏重合。

## 2. 至少两枚重合

在 (1) 展开平方后逐一对共享素数用 Cauchy，并用
\(\sum_s |Z_s|^2\lesssim SH\)（逐点 \(\sum_s|Z_s|\lesssim S\)、\(\sup_s|Z_s|\lesssim H\)）。每 \(J\) 的上界为
\[
 (SH)^{|J|}S^2\sum_{u,r,x,y}\prod_{i\notin J}|T_i(u,r,x,y)|^2 .
 \tag{2}
\]
\(S^2\) 是固定 \(u,x\) 处 \((r,y)\) 的体积。若 \(|J|\ge2\)，余下因子数 \(k=4-|J|\le2\)。空积累计 \(O(N^2S^2)\)。一个因子由完整 CRT 正交给 \(O(N^2S^2 SH)\)：除数 \(s\) 标签是独立的，\(0<|a|\ll H\) 截尾后 \(a/s\bmod ur\) 注入（非零整数 \(at-bs\) 小于 \(ur\)，且有理分数只能同标签相等）。两因子经 Cauchy 与 [522(1)](../codex/522-primitive-residues-and-bounded-common-factors.md) 为 \(O(N^2S^2(SH)^2)\)。故 (2) 都 \(\lesssim N^2S^8H^4\)。

## 3. 恰一枚重合：权放在 Cauchy 的两边

对固定 \(u,x,s\)，有更强的
\[
 \sum_{r,y\in U_r}|Z_s(u,r,x,y)|\lesssim S^2 .
 \tag{3}
\]
事实上固定 \(r\ne s\) 后，频率相位为 \(e(a(\theta+j/r))\)，其中 \(\theta\) 是固定的模 \(u\) 相位，\(j=y\overline{us}\) 取全网格的子集。补 \(a=0\) 后 Poisson：对任意实 \(\theta\)，
\(\sum_{j\bmod r} H\sum_{n\in\mathbb Z} (1+H|\theta+j/r+n|)^{-2}\ll r+H\ll r\)；
扣 \(a=0\) 再付 \(O(r)\)。汇总 \(r\asymp S\) 即 (3)。

先在 (1) 对每个固定 \(u,x,s\) **带权** Cauchy：
\[
 \left(\sum_{r,y}|Z_s|\prod_{i\ne i_0}|T_i|\right)^2
    \le \left(\sum_{r,y}|Z_s|\right)
         \sum_{r,y}|Z_s|\prod_{i\ne i_0}|T_i|^2 .
\]
再求和共享 \(s\)，用 (3) 和 \(\sum_s|Z_s|\lesssim S\)。由任取三余因子之一用逐点 \(|T_i|\lesssim S\)，另两因子用上述混合四次矩，得到
\[
 (1)\ \lesssim S^3 S^2\,N^2S^2(SH)^2=N^2S^9H^2 .
\]
正规化为 \(S/H^2\le A^{-.00459+o(1)}\)。恰一重合同至少两重合的容斥项合计仍 \(\lesssim N^2S^8H^4\)，足够接短行的单射 Cauchy。现在只余 \(r\ne r'\) 且两组右素数完全不交的真正中心协方差，未给它负幂。

有限容斥与同一单位横坐标中心的检查见 [配套检查](check_first_box_short_ell_centered_overlap.py)。

## 4. 对方的外素数也可去重（与重合颜色条件同时保留）

还可删 \(r=s'_i\) 或 \(r'=s_j\)。以下按**至少共享 \(J\)** 的条件在整个 Gram 中固定 \(\mathbf s_J\)，不由未条件化的交叉估计推论条件子和。

* 若 \(r=s'_i\) 且 \(i\in J\)，则 \(r=s_i\) 已由本侧 \(s_i\nmid ur\) 排除。否则按 \(u,r,\mathbf s_J\) Cauchy：左范数平方是同 \(r\) 的中心行（若 \(J=\varnothing\) 用上一稿同 \(r\) 界；否则由 (1) 的相应共享标签估计控制）。右范数平方则固定 \(J\) 的标签再固定第 \(i\) 色的 \(s'_i=r\)，在 \(r'\) 上相加。按 \(\mathbf s_J,s'_i\) 求和，恰为 (1)–(3) 上界中的共享 \(J\cup\{i\}\) 的范数。
* \(r'=s_j\) 单独成立时交换两侧。
* 同时 \(r=s'_i\) 与 \(r'=s_j\) 时，两色必均不在 \(J\)。在 \((u,r,r',\mathbf s_J)\) Cauchy 后，左侧固定 \(s_j=r'\) 和 \(\mathbf s_J\)；按 \(r\) 求真块中心平方和，先用投影收缩，再由 \(\sum_r|Q_r(x)|^2\le(\sum_r|Q_r(x)|)^2\) 放到 (1) 对应 \(J\cup\{j\}\) 的界。右侧对称，固定 \(s'_i=r\) 和 \(\mathbf s_J\) 后按 \(r'\) 求和。

所以这三个上界对每个 \(J\) 均成立，不会引入未估算的重合交集。在四染色下，同一个 \(r\) 至多等于对组一枚 \(s'_i\)，各 \(i\) 事件互斥；对 \(r'\) 同理。上述有限容斥及 §1 的共享集合容斥允许也令 \(r,r'\) 与八枚右素数两两不同；\(u\) 与它们尺度分离。这一节与仅共享右素数的 §§1–3 可独立使用。

## 5. 剩余的精确有中心条件

这是**单一同色表 Jensen 后的充分条件**，并不是把未着色原八标签能量恒等成一个颜色的八标签和。固定任一四染色表，选两份有序右四元组 \(\mathbf s,\mathbf s'\) 分别按色取样，且所有右素数与 \(r,r'\) 均互异。令 \(m=\prod_i s_i,\ n=m\sum_i a_i/s_i,\ \xi=n\bar r\bar m\bmod u\)，\(a_i\) 已含左组符号；另一组 \(m',n',\xi'\) 同理。令每组的共同帽积为 \(b_{\mathbf s,\mathbf a}\)，配对用 \(b_{\mathbf s,\mathbf a}\overline{b_{\mathbf s',\mathbf a'}}\)。设
\[
  \mathcal V_r(n)=r\mathbf1_{r\mid n}-1,\qquad
  \mathcal K_u(\xi,\xi')
    =\mathbf1_{\xi,\xi'\ne0}
       \left(u\mathbf1_{\xi=\xi'}-\frac{u}{u-1}\right).
\]
\(\mathcal V\) 来自 \(y\in U_r\)，\(\mathcal K\) 是在 \(x\in U_u\) 投影中心后两指数的精确内积。只剩在上述互异条件下估计
\[
 \sum_{u,r,r',\mathbf s,\mathbf s',\mathbf a,\mathbf a'}
  \omega_r\omega_{r'}\,b_{\mathbf s,\mathbf a}\overline{b_{\mathbf s',\mathbf a'}}
    \mathcal V_r(n)\mathcal V_{r'}(n')\mathcal K_u(\xi,\xi')
       \ \lesssim\ N^2S^8H^4 A^{.015+o(1)} .
\]
也可以先一致采用全 \(y\) 并依上一稿把零轴的中心范数支付，再走 §§1–4，届时 \(\mathcal V_r(n)\) 统一换成 \(r\mathbf1_{r\mid n}\)。不能只在本双交叉中择机舍掉 \(-1\) 或 \(\mathcal K_u\) 的常数减项。这里没有给出剩余估计。
