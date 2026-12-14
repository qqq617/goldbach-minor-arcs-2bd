# 先在同一个模数内合并两枚素数

## 1. 两个差同时出现

在 [544](544-smoothing-the-two-columns-on-the-determinant-line.md) 的 $(l,r,d,b)$ 上取 $s\ne t$ 两枚不整除 $Ar$ 的右内素数。置
$$
 p=l r,\quad Q=s t,\quad n=(d b-A)/p,\quad
 k=h_1t-h_2s,\quad
             \lambda_s(h)=\phi_s(h/H)\mathbf1_{h\ne0}.
$$
$s,t>l$，故 $(p,Q)=1$。两份 $\lambda$ 支上 $0<|h_i|<\min(s,t)$，所以 $(k,Q)=1$，尤其 $k\ne0$。用 [543](543-the-single-row-and-its-reduced-frequencies.md) 中正号的有限 Fourier 变换 $B_s$，写
$$
 S(a,b;q)=\sum_{x\bmod q}^*\mathrm e_q(a x+b\bar x).
$$
对任意整数 $i$，
$$
 \boxed{\begin{aligned}
 B_s(i\bar t)\,\overline{B_t(-i\bar s)}
    &=\sum_{h_1,h_2}\lambda_s(h_1)\overline{\lambda_t(h_2)}
       \mathrm e_Q(-(i r d+k b)\bar p)\,
                       S(i r\bar p,A k\bar p;Q).
 \end{aligned}}                                                      \tag{1}
$$
左边两个逆元分别模 $s,t$，右边 $\bar p$ 模 $Q$。式 (1) 不要求 $(i,Q)=1$。

逐份展开，按中国剩余定理把两份自变量合成 $g\bmod Q$。两枚素数的分母可逆性合成 $(d+g l,Q)=1$，且加法频率部分为 $\mathrm e_Q(i g)$，两份斜率部分为
$$
         \mathrm e_Q(-k(r n+g b)\overline{r(d+g l)}).
$$
这正是 543 式 (3) 中第二列内部取负的原因。令 $u=d+g l$，这是 $g\bmod Q$ 到 $u\bmod Q$ 的双射，且 $u b-l(rn+g b)=A$。于是
$$
     i g-k(r n+g b)\overline{r u}
         \equiv\bar p(i r u+A k\bar u-i r d-k b)\pmod Q.
$$
对 $u$ 求和得到 (1)。$g$ 只在这个完整周期内变化，$d,b,l,r$ 此时全都固定。

## 2. 将 $d,b$ 的慢变部分留下

整数 $i$ 不需较小，只需有 [543 式 (3)](543-the-single-row-and-its-reduced-frequencies.md) 的频率支时才估长度。取 $p y+Q z=1$，有 $y\equiv\bar p\bmod Q,\ z\equiv\bar Q\bmod p$，故
$$
 \begin{aligned}
   \mathrm e_Q(-(i r d+k b)\bar p)
       &=\mathrm e_p((i r d+k b)\bar Q)
                        \mathrm e\!\left(-\frac{i r d+k b}{pQ}\right)\\
       &=\mathrm e_p((i r d+A k\bar d)\bar Q)
                        \mathrm e\!\left(-\frac{i r d+k b}{pQ}\right).
 \end{aligned}                                                       \tag{2}
$$
第二行只在 544 式 (1) 的标号上使用，利用的是 $b\equiv A\bar d\bmod p$，未要求 $(A,p)=1$。

在 $|i|\le Q/F$ 及 $|k|\ll_{\log} S H$ 上，$i r N/(pQ)\ll1,\ |k| B/(pQ)\ll_{\log}1$。因此 $d/N,b/B$ 两个尺度化变换中的频移有界至对数幂。此处保留 (2) 的实指数，不能把最后的实相位删去。对 $b$ 作模 $p$ 的和时第二行的有限相位已不含 $b$，这将使下一步只有一个 $b$ 频率留下。

## 3. 复验

[程序](check_545.py) 用正负 $d$ 及含合数 $r$ 的标号直接比较两边，共 4,059 个模式，其中 819 个 $(i,Q)>1$，含 45 个零模式。最大数值残差小于 $5\cdot10^{-14}$。[TheTwoCompletedPrimeColumns.lean](TheTwoCompletedPrimeColumns.lean) 核对 7 个局部恒等式和单位条件。运行 `python -B -X utf8 collab/codex/check_545.py`。这里只合并相位，尚未对 $i$ 的和估计。
