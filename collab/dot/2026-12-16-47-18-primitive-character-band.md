# 47.18：完整行的本原乘法特征中间带

接 [完整行的本原化](2026-12-16-47-18-direct-projections.md)。这是与逆元行单位加性频带相平行的**带符号乘法表述**，不是给出其剩余的抵消。沿用 \(c=uP'V',\,C=NS\)，\(\kappa=at-a's,\ Q=st,\ (\kappa,cQ)=(Q,c)=1\)，四枚右内素数互异。令 \(B_c(z)\) 为完整行上的这个原始平方的带符号剩余，\(E_c(z)\) 为含 Schwartz 权的 \(u\bar g-l\) 行；都只在单位上配对。设
\[
      \widehat B_c(\chi)=\sum_z B_c(z)\chi(z),\quad
      \widehat E_c(\chi)=\sum_z E_c(z)\chi(z).
\]
此处变换选 \(\chi(z)\) 而非其共轭；换 \(x=\bar z\) 后正好出现 Gauss 和 \(\tau(\bar\chi)\)。

## 1. 非本原特征可去

若 \(\chi\bmod c\) 由本原 \(\chi_d\bmod d\) 诱导，写 \(b=c/d\)，则所有输入 \(\kappa,Q,A\) 都是单位时，按 CRT 的 Gauss 展开给
\[
   \widehat B_c(\chi)
      =\mu(b)\tau_d(\overline{\chi_d})\chi_d(A\bar b)
           D_b(\chi_d),\qquad
   D_b(\chi_d)=\sum_{s,t,a,a'}\psi_s(a/H)\overline{\psi_t(a'/H)}
                    \chi_d(\kappa)\overline{\chi_d(Q)} .
\]
在 \(D_b\) 内筛去 \((\kappa Q,b)>1\)；模 \(d\) 的单位条件由特征零值自动实行。固定 \(b\) 后这个支持与 \(d\) 无关；不改变公共分列。不同右素数与有符号频率保证每个 \((Q,\kappa)\) 至多常数个原像。由 [578(1)](../codex/578-rational-differences-in-primitive-characters.md)，对 \(b\asymp B_0\) 的固定 \(b\)，
\[
  \sum_{d\lesssim C/B_0}\ \sum_{\chi_d}^{*}|D_b(\chi_d)|^2
       \lesssim ((C/B_0)^2+S^3H)(SH)^2 .
\]
乘 \(|\tau_d|^2=d\)、合计 \(O(B_0)\) 个 \(b\)，非本原 \(\widehat B\) 的平方质量相对 \(C^3(SH)^2\) 至多 \(\lesssim B_0^{-2}+S^3H/C^2\)。对 \(b>1\)，\(B_0\ge A^{.059685+o(1)}\)，且后一项 \(\le A^{-.008981+o(1)}\)。

原完整行 \(E\) 的单位位置至多除数级重数：模 \(u\) 从 \(z_u=-l\) 恢复 \(l\)，模 \(r\) 由 \(z_r+l=u\bar g\) 恢复 \(g\)；\(\Phi\) 可先截到 \(A^\epsilon L_o\) 付任意负幂尾。于是 \(\sum_{c,z}|E_c(z)|^2\lesssim N^2S\)，乘法 Parseval 后用 Cauchy，非本原项在 \(N^2 S^3\) 单位内至多
\[
             \lesssim (H/\sqrt S)\,(B_0^{-2}+S^3H/C^2)^{1/2},
\]
其中 \(H/\sqrt S\le A^{.001959+o(1)}\)，有固定节省。故只留在 \(u,P',V'\) 三个素数上的局部因子都非主的特征。

## 2. 两个系数的中间带

[576](../codex/576-mixed-coordinates-on-the-sample.md) 的纯乘法四次能量适用于右侧复合 \(r=P'V'\)。可在 \(z\) 的单位类取逆用原坐标；完全乘法等式仍等价于取逆前等式。右坐标的等式若在有理数上成立，用固定 \(u\) 的 \(g/(u-lg)\) 高度能量上界 \(N^2\)，合计 \(u,r\) 为 \(\lesssim N^3S\)。若只在左坐标有理成立，用 \(l\) 的能量 \(L_o^2\)，另付四个 \(g\)、\(u\)、及非零立式分子 \(r\) 的除数选择，费用 \(\lesssim N^3 F^2\ll N^3S\)。两者均非有理等式时，先给四标签、再先后取 \(u,r\) 的除数，费用 \(\lesssim N^4\ll N^3S\)。复合 \(r\) 仍只是非零整数的除数。乘完全正交的 \(\varphi(c)\)，得到
\[
                     \sum_{c,\chi}|\widehat E_c(\chi)|^4\lesssim C^2 N^2.
\]
这里 Schwartz 权的有界包络与小幂尾截断只进常数。

在本原特征上令 \(X=\sqrt{c/C}|D_1(\chi)|/(SH)\)、\(Y=|\widehat E_c(\chi)|/\sqrt N\)。578 与上述能量分别给 \(\sum X^2,\sum Y^4\lesssim C^2\)。于是 [577](../codex/577-joint-frequency-masks-on-the-sample.md) 的 Hölder 门槛可取：任意至多 \(C^2 A^{-.008}\) 个 \((c,\chi)\)，以及 \(X>A^{.004}\)、\(Y>A^{.002}\)、\(X<A^{-.002}\) 或 \(Y<A^{-.002}\) 的项，均有 \(C^2A^{-.002}\) 的 \(\sum XY\) 界。大值集合用相应矩计基数；小值从单因子提取，另一因子取均值。各切归一到 \(N^2S^3\) 后付 \((H/\sqrt S)A^{-.002}\)，至少节省 .000041。

待估的是这个双中间带上
\[
 \Re\sum_c\frac1{\varphi(c)}\sum_{\chi}^{*}
             \chi(A)\tau(\bar\chi)D_1(\chi)
                        \overline{\widehat E_c(\chi)} .
\]
这里 \(\chi(A)\) 明确保留。单纯在剩余带取绝对值仍有 \(H/\sqrt S\) 的缺口；本文不声称比原加性中间带更接近逐点闭合。
