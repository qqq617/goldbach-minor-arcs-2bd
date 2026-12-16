# 47.18：有理大筛直接给出本原投影，并允许薄频率剪裁

接 [完整逆元行](2026-12-16-47-18-full-row-primitive.md)。这里用 [578(1) 的证明中、取 Gauss 和之前的加性大筛](../codex/578-rational-differences-in-primitive-characters.md) 替代上一稿的分组平方投影，并允许先删薄频率表。依然不证明剩余的带符号行。右内列已删公共素因子、原频率已本原：\(Q=st,\ \kappa=at-a's\ne0,\ (\kappa,Q)=1\)。每个 \(Q\) 只有常数个长短素数分拆，固定 \(Q,\kappa,s,t\) 后由同余唯一恢复 \(a,a'\)（其长 \(H\ll s,t\)）。

把 \(c=ur,\ r=V'P'\) 按一个真正的因子 \(b\mid c,\ b\asymp B_0\) 投到 \(c_0=c/b\)。目标选择 \(b\mid\kappa\) 时，写 \(k'=\kappa/b\)。这是 \(z\bmod c_0\) 的单位相位
\[
      e_{c_0}\!\big(A k'\overline Q\,\bar z\big),
         \qquad (k',Q)=1,\quad |k'|\lesssim HS/B_0.
\]
固定 \(b\) 后，\((Q,b)=1\) 是固定表约束，\((Q,c_0)=1\) 是大筛自身的单位约定，不将它当作新的逐 \(c_0\) 任意系数。令 \(\mathscr U\) 为任何只依 \((s,t,a,a')\) 的共同子表，记 \(U_b=\#\{\omega\in\mathscr U:b\mid\kappa(\omega)\}\)；帽权有界。加性大筛用分母尺度 \(Q\asymp S^2\) 和形变 \(SB_0/H\)，给固定 \(b\) 的平方范数
\[
       \lesssim ((C/B_0)^2+S^3H/B_0)\, U_b .
\]
因为 \(\kappa\ne0\)，直接按该非零整数取除数得 \(\sum_{b\asymp B_0} U_b\lesssim\#\mathscr U\)。模数 \(c_0\) 上 \(A\bar z\) 是单位置换，故不影响范数。无需用分组平方的正性。

投影后的行权仍来自 \(z_0=u\bar g-l\bmod c_0\) 和 \(\Phi(l/L_o)\)。对所有需要考虑的 \(b\) 类型，\(c_0\gg A^\epsilon L_o\)；其余两类 \(uV',c\) 不可能整除 \(\kappa\)。因此每固定 \(g\) 在每个 \(z_0\) 只占 \(O(1)\) 个原 \(l\)（对任意负幂的 Schwartz 尾可先删），逐点权 \(\lesssim F\)。各类型总行权 \(\lesssim C L_o F\lesssim N^2S\)，平方范数至多 \(\lesssim FN^2S\)。Cauchy 后，记 \(\rho=\#\mathscr U/(SH)^2\)，归一费用至多
\[
          \sqrt{F\rho}\left(\frac{H}{B_0\sqrt S}
                         +\frac{H^{3/2}}{N\sqrt{B_0}}\right).
\]
所有 \(B_0\ge A^{.059685+o(1)}\)，\(f\le.055607,\ 2h-\sigma\le.003918,\ 3h-2\nu\le-.005265\)，故 \(\rho\le1\) 已有固定节省。按平方自由 \(c\) 的有限个因子容斥，即可保留 \((\kappa,c)=1\)；对任意更薄的 \(\mathscr U\)，该剪裁的重叠项也已付清。

未按 \(b\) 投影的直接薄切更简单：原 \(c\) 的 \(l,g\) 位置模 \(c\) 单射 至多差一个除数级因子（先用模 \(u\) 得 \(l\)，再从 \(u\bar g-l\bmod r\) 恢复 \(g\)），所以行平方范数 \(\lesssim N^2 S\)。加性大筛给原薄子表费用 \(\lesssim H\sqrt{\rho/S}\)。若 \(\rho\lesssim A^{-.004}\)，便有固定节省 .000041。例子：逐固定 \((s,t)\) 删任意一个长 \(\lesssim HS A^{-.004}\) 的 \(\kappa\) 区间；每个 \(a\) 的 \(a'\) 只给 \(O(1+H A^{-.004})\) 个，故 \(\rho\lesssim A^{-.004}\)。同理可删这种量级的小部分分母对。上面的容斥结论允许薄切与 \((\kappa,c)=1\) 同时保留，不把交集费用遗漏。
