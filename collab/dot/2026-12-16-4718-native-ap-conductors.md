# 47.18 真样本的第二导子：提前支付低 AP 导子

承接[原真样本振幅稿](2026-12-16-4718-native-sample-chi-amplitudes.md) §§1–2 和[外模真约导子付款](2026-12-16-4718-native-sample-partial-conductors.md)的**原 W**。先照旧支付原内因子共享以及外 \(\chi\bmod c\) 的真约导子；下文只处理原本原外角色配对。在这同一配对中，把 \(d\equiv u\bmod g\) 另作一次单位群展开。由原样本的二次质量直接付掉 \(g\)-进展式角色的低导子，包括主角色；不新增 GRH 输入。不同时选双坐标或其他带号峰掩码，也不把下面的新样本幅度自动代入旧常规带掩码。

## 1. 真 AP 与任意有界延拓

原尺度 \(c=u v_0p_0\asymp C=NS\)，\(g\asymp G\ll F\ll R\)、\(u,d\asymp N\) 为真实素数，\((A d,c)=1\)，且真实位置有 \(d=u-\ell g,\ \ell\asymp L\)。固定原合法内外模式及 \(g\) 的 dyadic 块。用 \(\omega_c(g,d)\) 表示在**原 AP**上的同一合法外权及原样本门（不符合原 \(\ell\)、区间或任何额外过滤者权为零）；对其余真 \(d,g\) 可作任一有界延拓。只要求在真实 AP 上逐位置一致，且 \(\sup|\omega_c|\ll_*1\)。例如定义为零总合法；如要利用下述剩余角色的结构，应选独立于 AP 截断的实际解析延拓另核。本定理既不声称任意延拓都平滑，也不需要改动已证明的外真约导子或共享项。

因为 \(d,u\) 真素数均大于 \(g\)，\((d,g)=(u,g)=1\)，且 \((g,c)=1\)。所以原条件精确为
\[
 1_{d\equiv u(g)}=\frac1{\varphi(g)}
        \sum_{\xi\bmod g}\overline{\xi(u)}\,\xi(d).
\]
给定阈值 \(Q_*\ge1\) 写
\[
 L^{\rm AP}_{g,u}(d)=\frac1{\varphi(g)}
   \sum_{\substack{\xi\bmod g\\\operatorname{cond}(\xi)\le Q_*}}
        \overline{\xi(u)}\,\xi(d).
\]
另一项是同一式中 \(\operatorname{cond}(\xi)>Q_*\)。原样本让每个实际 \((g,d)\) 把 \(\omega_c(g,d)\) 放在 \(X=Ag\bar d\bmod c\)；新低样本在**整个延拓的**真 \(g,d\) 表上把 \(\omega_c(g,d)L^{\rm AP}_{g,u}(d)\) 放到同一 \(X\)，另取高样本。两份在每个 \(X\) 的合成精确恢复原真 AP 样本。离开 AP 不再使用 \(X\bmod u=-A/\ell\) 或 \(\ell\) 是整数。

## 2. 低 AP 导子的样本二次质量

然而离开 AP 仍有更直接的单射：若 \(Ag\bar d\equiv Ag'\overline{d'}\bmod c\)，则 \(c\mid g d'-g'd\)。其高度 \(\ll G N\ll C\)（\(G/S\) 为真负幂），只能为零。由真素数 \(d,d'\gg G\)，确切等式强制先 \(d=d'\) 再 \(g=g'\)；这一步**不**把 d 换成一般整数，亦不借 \(\ell\) 整数。故把新低样本记 \(E_c^{\rm low}\)，
\[
 \sum_X|E_c^{\rm low}(X)|^2
     \ll_* \sum_{g\asymp G}\ \sum_{\substack{d\asymp N\\d\ {\rm prime}}}
                              |L^{\rm AP}_{g,u}(d)|^2 .
\]
对固定 \(g,u\)，完整单位 d 剩余类正交给
\[
  \sum_{z\bmod g}^{*}|L^{\rm AP}_{g,u}(z)|^2
    =\frac{\#\{\xi\bmod g:\operatorname{cond}\xi\le Q_*\}}{\varphi(g)} .
\]
每个 d 剩余类在真倍区内出现至多 \(O(1+N/g)=O(N/G)\) 次（按整数点上界，绝不假设短进展式里的真素数均匀）。每个 \(q\mid g\) 的 primitive 角色向模 g 诱导唯一，故低导子角色数至多 \(\sum_{q\mid g,q\le Q_*}\varphi(q)\ll_* Q_*\)。再用 \(\varphi(g)\gg_*G\) 和 \(O(G)\) 个 g，得到
\[
                 \sum_X|E_c^{\rm low}(X)|^2 \ll_* N Q_*/G.       \tag{1}
\]
\(g=1\) 用平凡单位群直接成立。\(Q_*<1\) 时低集空；后用阈值取整不改变上界。

## 3. 原本原 \(\chi\) 的绝对付款

模 c 的乘法 Parseval，即使只保留本原 χ，给
\[
  \sum_{c,\chi\ {\rm prim}}|\widehat E_c^{\rm low}(\chi)|^2
                    \ll_* C^2 N Q_*/G .
\]
内侧仍是原[有理数大筛 #578](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/578-rational-differences-in-primitive-characters.md)的 \(D_c(\chi)\)，并未放入 AP 剪裁：\(\sum |D_c|^2\ll_* C^2(SH)^2\)，因为 \(S^3H/C^2\le A^{-.008839+o(1)}\)。原本原 Gauss 因子 \(|\tau_c(\bar\chi)|/\varphi(c)\asymp C^{-1/2}\)。Cauchy 后新低样本的原 W 费用相对 \(N^2S^3\) 至多
\[
                     \ll_* \frac{H}{\sqrt S}\sqrt{Q_*/G}.
\]
取 \(Q_*=G A^{-.01}\)，低部分绝对支付，最坏平方相对指数 \(\max(2h-\sigma)-.01=-.006011\)。只余由真本原 \(\xi_q\bmod q\) 诱导且 \(q\mid g,\ q>G A^{-.01}\) 的项，故 \(g/q\ll A^{.01}\)。原 \(d,u\) 都仍真素数，AP 相位包括 \(\overline{\xi_q(u)}\xi_q(d)\)。本稿不控制这些大 AP 导子，不构成 47.18 闭合。见[有限单位正交、诱导计数、离 AP 单射与端点复验](check_4718_native_ap_conductors.py)。
