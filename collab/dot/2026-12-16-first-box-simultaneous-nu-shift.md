# 固定右对 m-Gram 的同步 ν、ℓ 移位：准确的未估计量

此补注只给 [h-first 固定右对 Gram](2026-12-16-first-box-double-dg-right-gram.md) 的非同 $d,d'$ 局部一个新的**待证**有号输入。保留 $R=A^{.303}$，$Q=d s t,\ Q'=d' s t$，共有右模数 $B=st$。$G$ 在典型长差商块（$G\ge F A^{-\epsilon}$），$P=N/G$。$m$ 完成后的非零 $\nu$ 作正负、倍区间分格，典型 $L=|\nu|\asymp N R/(S H)$。截到的小频率仍可单独分格，本文不把典型结论外推。

归一左单因子在 $d,d'$ 上的主相位分别形如 $e_d(C/\rho)$、$e_{d'}(C'/\rho')$，其中
\[
  u=d+g\ell,\quad u'=d'+g'\ell',\qquad
  \rho=\nu\ell\bmod d,\quad\rho'=\nu\ell'\bmod d'.
\]
系数 $C,C'$ 对当前固定 $d,d',g,g',B$ 为单位常数。每枚右素数上的主核为正规化
\[
  \mathcal K_p(y,z)=e_p(-c/y-c'/z)\,
                    \mathrm{Kl}_{2,p}(cc'/(yz))/\sqrt p,
  \quad y=\nu u,\ z=\nu u',\quad c,c'\ne0 .
\]
它来自固定右坐标的精确 (4)；右端还有 $-1/\sqrt p$ 和中心调整，观察本主核不等于估计完整 Gram。两左单因子各含 $O(1/d)$ 的正规化修正。所有公式要求单位，物理非单位补零。

**精确同步移位。** 先固定 $\rho,\rho'$，从而冻结左相位，随后仅在共同整数 $\nu$ 上做 van der Corput，取
$1\le\delta\le J\asymp L/G$（负支同理选避零同号倍区间）。记 $\nu_1=\nu+\delta$，则可重叠的位置满足
\[
 \nu\ell-\nu_1\ell_1=d e,\qquad
 \nu\ell'-\nu_1\ell_1'=d'e',\qquad
 |e|,|e'|\lesssim L/G .
\]
设 $a_0=(\nu,\delta)$。由 $a_0<d,d'$，$a_0\mid e,e'$。固定 $e$ 后，$\ell$ 落在唯一的模 $\nu_1/a_0$ 类（或没有解），每个类上的 $\ell_1$ 唯一。故单侧重叠数至多
\[
 O\big((1+L/(G a_0))(1+P a_0/L)\big)=O(P/G)
\]
因 $1\le a_0\le J\lesssim L/G$ 且 $P\gg L$。右物理分母则精确改变
\[
       \nu_1 u_1-\nu u=d(\delta-g e),\qquad
       \nu_1 u'_1-\nu u'=d'(\delta-g'e').
\]
除 $g\mid\delta$ 或 $g'\mid\delta$ 的 $O(J/G)$ 个移位外，两差在每个右素数上都非零：整数差商 $\delta-ge,\delta-g'e'$ 大小 $O(L)\ll S$。被排出的异常移位仍只用上面的重叠计数，故无符号归一损失 $O(1/G)$。

**确切平方量纲。** 设 $T$ 是固定外标签上、对 $\nu,\ell,\ell'$ 取真正相位的和（行权一致有界、原光滑帽保留）。先对 $N^2$ 个 $(\rho,\rho')$ Cauchy，接着对每格的 $\nu$ 做上述差分，得到
\[
 |T|^2\lesssim N^2\frac{L}{J}
      \big(LP^2 + \mathfrak C\big),
\]
$\mathfrak C$ 是 $1\le\delta\le J$ 的真实、有三角差分权的右核相关总和。对角相比 $(LP^2)^2$ 至多 $G^2/J\asymp G^3/L$；在第一盒闭框其指数至多 $-.056725$。正常移位若取绝对值，$\mathfrak C$ 只得到 $O(JL P^2/G^2)$，恰好临界；因此所缺的精确输入是在这个尺度上对 **带行权的右核相关** 给正幂节省。若得到 $A^{-\eta}$，在该典型固定右对非对角主项中两次平方根最多贡献 $A^{-\eta/4}$（另受上述对角及异常移位的余量限制）。不同右对最后必须联合估，不能拿这条条件作为已经保留其所有符号。

**为什么局部 Weil 不够。** 固定 $\nu,\delta,e,e'$ 后，两侧各是步长 $|\nu_1|/a_0$ 的短进程；自由参数长 $P a_0/L\le O(P/G)$。在任一右素数上，固定第二坐标后两条被相关的第一坐标二阶核有不同的有限分歧点，完整随机加性频率可获平方根相关（与已证的 rank-two pullback 相关同理）。但直接对这一短进程模 $B$ 补全，其 $\sqrt B\asymp S$ 费用已大于 $P/G$，不构成所需节省。需要对 $e,e',\nu,\delta$ 或右对一起做平均；不能把固定 $(\rho,\rho')$ 后的右核当作不依 $\nu$ 的表。有限测试只验证重叠恢复、分母差、异常整数条件和角点。
