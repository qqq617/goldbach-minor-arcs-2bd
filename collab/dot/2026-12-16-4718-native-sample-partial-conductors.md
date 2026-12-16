# 47.18 原真行：全部真约导子的带符号项绝对付清

承接[原真样本振幅稿](2026-12-16-4718-native-sample-chi-amplitudes.md) §§1–2 的**同一**互素内对、真实单位样本、双实帽共模式、外系数、原 \(N^2S^3\) 预算。这里只有真约导子（含全主 χ）付款，进而原 W 真谱只需看本原角色的常规振幅；没有估计这条剩余有符号主枝。仍不叠加另一个整数峰掩码。

## 1. 逐缺失因子的正交与有理数能量

固定 \(c=u v_0p_0=q d_*\) 的一个真约导子类型：q 由保留的原素数槽乘成，\(d_*\ne1\) 由缺失的槽乘成；\(D\) 为其尺度、\(C=NS,\ Q_0=C/D\) 为 q 的尺度。已经在原槽内倍区化 \(u,v_0,p_0\)；故每个缺失槽型、每个 b 槽型的 D,B 都由这些固定尺度的子乘积给出（至多七种真约导子及各自至多八个 b，若再作 dyadic 只多对数）。真实角色是 \(\chi_q\times 1_{U_{d_*}}\)，\(\chi_q\) 在 q 本原（q=1 为常数）。顺着上一稿 (3) 之后的精确公式，单位 Gauss 因子为
\[
 \tau_q(\bar\chi_q)\chi_q(A\kappa\,\overline{Qd_*})\,c_{d_*}(\kappa).
\]
这里 Q 仍是内分母 \(st\)，勿与尺度 \(Q_0\) 相混；\((Q,c)=1\) 保留。\(c_{d_*}(\kappa)=\sum_{b\mid d_*}\mu(d_*/b)\,b\,1_{b\mid\kappa}\)。对缺失槽中固定子集的 b（包括空集），记尺度 B。固定 \(d_*,b\) 后，将 \(\kappa=b\kappa'\)，则 \((\kappa',Q)=1\)、\(\kappa'\ne0\)，\(|\kappa'|\ll SH A^\epsilon/B\)，以及 \(\chi_q(\kappa\,\overline Q)=\chi_q(b)\chi_q(\kappa'\,\overline Q)\)；\((q,b)=1\)。\(\chi_q(Ab\overline {d_*})\) 和 \(\mu(d_*/b)\) 都是全外有界因子。未将真约导子的 Gauss 和换成本原 c 的公式。

对固定 \(d_*,b\)，令 \(b^{(d_*,b)}_{Q,\kappa'}=b_{Q,b\kappa'}1_{(Q,d_*)=1}\)，其中 \(b_{Q,\kappa}\) 为上一稿的**同一个**双帽系数，独立 q。q 部分的 \((Q,q)=1\) 由角色零值承担。调用 [#578 §1](../codex/578-rational-differences-in-primitive-characters.md) 的一般有理数帽（最大分母 \(S^2\)，相对长度 \(H/(SB)\)），其输出平方量 \(\ll A^\epsilon\bigl((C/D)^2+S^3H/B\bigr)\|b^{(d_*,b)}\|_2^2\)。这也包括 q=1（#578 §1 末明确纳入模 1：角色与 Gauss 因子皆取 1）；对数幂与可预留小幂同前。由于 \(D\ge B,\ D\gtrsim R\)，
\[
 \frac{S^3H/B}{(C/D)^2}=\frac{SH D^2}{N^2 B}
     \ \gtrsim\ \frac{RSH}{N^2}\ge A^{.037497-o(1)}.
\]
原零 \(\kappa\) 已在互素内对处精确不存在。给定任一个非零 \(\kappa\)，b 只须在其除数中选（含 b=1），而剩下 \(d_*/b\) 的真外标签个数 \(\lesssim D/B\)。于是
\[
 \sum_{d_*}\|b^{(d_*,b)}\|_2^2
    \ll (D/B)(SH)^2 A^\epsilon,\qquad
 \sum_{c,\chi_q}^{*}|D^{(d_*,b)}_q(\chi_q)|^2
    \ll \frac{D S^5 H^3}{B^2}\,A^\epsilon .                     \tag{1}
\]
在求和下标中 b 一直只有一个固定的槽型，随 \(d_*\) 取实际那一子除数。固定 \(d_*,b\) 后 q 的标签重数有界（原 u 和两个外因子在三个分离尺度），无需为每 q 再乘原大因子数；反过来，若不同 \(d_*\) 产生同一个 q，则按不同行 \(c=q d_*\) 分别计入 (1),(2)，不做去重。这一步不是点态 \(\#\{b|\kappa\}\ll1/B\) 的假设；\(D/B\) 是完成了日后的外标签计数，尤其 \(B>H\) 时也有效。

## 2. 真样本投影至 q 的重数和付款

仍在一份预先选的 \(g\asymp G\) 块、原真 \((l,g,d)\)，\(X=Ag/(u-lg)\)。投影到 \(U_q\) 的逐格重数至多 \(M_q A^\epsilon\)，其中尺度上可取
\[
 M_q\ \asymp\
 \begin{cases}
 1,&u\mid q,\ q>u,\\
 G,&q=u,\\
 G(1+L/q),&u\nmid q,\ q>1,\\
 LG,&q=1 .
 \end{cases}
\]
头两行由 mod u 恢复唯一 l；若 q 还保留一个外素数，g 的 Möbius 像在 \(g\ll F<R\) 上单射。第三行先固定 g，真实单位分母下 \(X\equiv Ag/(u-lg)\pmod q\) 给 l 一个类，因 \((Ag,q)=1\) 且 g,p 的尺度分离。q=1 直接用样本个数。原较完整的 d 真素数和 AP 过滤只会减少重数，权外包络照旧。真 \(\chi_q\) 在 c 的诱导角色的 \(\widehat E_c\) 就是该投影的乘法 Fourier；由 Cauchy 和 Parseval，
\[
 \sum_{\chi_q\bmod q}^{*}|\widehat E_c(\chi_q\times 1)|^2
      \ll q\, LG\, M_q A^\epsilon,\qquad
 \sum_{c,\chi_q}^{*}|\widehat E_c(\chi_q\times 1)|^2
      \ll C^2 N\,\frac{M_q}{D} A^\epsilon .                      \tag{2}
\]
这里 \(LG\ll N\)，c 标签数 \(\ll C\)；和中没有凭正确的 \(\#\chi_q\) 对真实样本随意套完整 q 的物理上界。归一 Gauss 系数 \(\frac{b\sqrt q}{\varphi(c)}\asymp B/\sqrt{CD}\)。结合 (1),(2) 一次 Cauchy 得
\[
 |W_{q\text{ 型},b\text{ 型}}|
   \ll N S^3 H^{3/2}\sqrt{M_q/D}\,A^\epsilon,\qquad
 \frac{|W_{q\text{ 型},b\text{ 型}}|}{N^2 S^3}
   \ll \frac{H^{3/2}}N\sqrt{M_q/D}\,A^\epsilon.                  \tag{3}
\]
所有 7 真约导子类型、每个 b 的 \(\mu\) 符号项都独立**绝对**付款；不用互相抵消，也不用 GRH 改进角色权。若物理原权未经同一共帽分离，须先用振幅稿 §1 的原有限/对数可和模式；每对双帽混合的外权都只在 (2) 用。

明确角点如下（右栏为 (3) 相对 \(N^2S^3\) 的最坏独立放宽指数；G≤F 作统一界）：

| q 保留素因子 | \(M_q/D\) 的尺度上界 | 最坏指数 |
| --- | --- | --- |
| \(u v_0\) | \(1/R\) | −.0334515 |
| \(u p_0\) | \(1/V\) | −.146040 |
| \(u\) | \(F/S\) | −.1491265 |
| \(v_0p_0\) | \(F/N\) | −.1082755 |
| \(v_0\) | \(F/(NR)\) | −.139201 |
| \(p_0\) | \(1/S\) | −.1769655 |
| 1 | \(1/S\) | −.1769655 |

因此原 W，在原绝对已付的分享内因子之后，**全部非本原角色都可去掉**；结合振幅稿的精确不相交谱段拆分，只剩原本原、两边振幅皆常规的有符号和。仍未付其主枝。见[角点、诱导重数与除数聚合检验](check_4718_native_sample_partial_conductors.py)。
