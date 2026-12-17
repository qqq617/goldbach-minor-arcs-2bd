# #478 真保留右谱：低本原 AP 导子和双本原 β 的长带

沿 [真实 AP 主投影长带](2026-12-16-478-retained-r-long-m-full-ap-principal.md) 的真实 #478 高左低 D 六坐标框与同一有号谱式。这里 **非主** AP 本原导子 \(1<d\le A^{.010000}\)，包括诱导到所有实际 \(g\) 的贡献，以及 \((k,g)>1\) 在该导子投影内的真部分。在真 \(L=rr'st\) 四右皆新、源层 \(C_0=cL,\ c|a\)（\(a\) 仍为平方自由 AP 容斥除数）、非零 β 扭转、真 k/m 右单位、β 双本原前提，付相同的更长对偶带 \( |m|\lesssim S^2 A^{.100000}\)，Maaß 与全纯含权二。此前 .060 已付处不用重复计；主投影另见 [真实 AP 主投影长带](2026-12-16-478-retained-r-long-m-full-ap-principal.md)。未处理高 AP 导子、该低导子再往上的长带或整个 #478。

## 1. 实际一条原本原特征的重组，包括非单位 k

对每个真 \(g\) 的单位 \(P_o=rr'\)，其逆元 AP 傅里叶展开的一个模 g 特征系数为
\[
 \frac{1}{\varphi(g)}\sum_{x\bmod g}^*e_g(kx)\overline{\chi_g(x)}
 \quad\text{外乘 }\overline{\chi_g(P_o)}.
\]
令 \(\chi\) 模 d 本原并诱导 \(\chi_g\)。先以 \(1_{(x,g)=1}\) 容斥；若提出 \(e|g,\ (e,d)=1\)，则写 \(g=e b d\)。内全周期在 \(b\mid k\) 时严格等于 \(b\,\tau_d(\bar\chi)\chi(k/b)\)，其余为零。没有假设原 \(k\) 在 \(g\) 为单位。原 \(1/g\)、真实 \(a|g\) 和同真实 Fourier/Mellin 分离后的固定有界 \(W(g)\) 全保留。故在固定 \(a,d,\chi\) 时可写
\[
 \overline{\chi(P_o)}\psi(k/K)\sum_{b|k} A_{\chi,b}^{(a)}\chi(k/b),
 \quad
 A_{\chi,b}^{(a)}
 =\tau_d(\bar\chi)b\!\sum_{\substack{c_b=bde\asymp G\\(e,d)=1,\ a|c_b}}
        \frac{\mu(e)\overline{\chi(e)}W(c_b)}{c_b\varphi(c_b)} . \tag{1}
\]
这里 \(b\ll G/d\)；\(c_b\) 仅是原 g，不是源层因子 c。真 \(\chi(P_o)\) 单位因子在正 Cauchy 后按模提出，不共轭错向，也不把其不同右素数上的相位猜成一样。

因 \(e\) 是 \(a/(a,bd)\) 的倍数，在非空支撑用 \(|\tau_d(\bar\chi)|=\sqrt d\)，得
\[
 |A_{\chi,b}^{(a)}|\ll_*\frac{(a,bd)}{aG\sqrt d},\qquad
 \sum_{b\asymp D}|A_{\chi,b}^{(a)}|^2\ll_*
        \frac{D (a,d)}{a G^2 d}. \tag{2}
\]
平方自由 a 给 \((a,bd)=(a,d)(a/(a,d),b)\)，用 [真实 AP 主投影长带 §1](2026-12-16-478-retained-r-long-m-full-ap-principal.md) 的同一整数平方计数。于是完整 k 二范数平方 \(\ll_*K(a,d)/(a G^2 d)\)。真实右移动单位门按照 [真实 AP 主投影长带 §3](2026-12-16-478-retained-r-long-m-full-ap-principal.md) 的同一首个标记、真 Steinberg \(p_0^{-1/2}\) 和可能 \(1+G A^y/S\) 产品税分别支付；\(\chi\) 模 d 与真右 \(p_0\) 互素，无新增掩码。这时系数上的真 a 支撑仍未放宽。下文只对补门后的正联合平方扩可变 \(p'=r't\)。

## 2. 同一双 Hecke 合并；规则谱的真正长度

照 [真实 AP 主投影长带 §2](2026-12-16-478-retained-r-long-m-full-ap-principal.md)，写 \(k=bj,\ b\sim D\le G/d,\ X\le K/D\)，固定真旧 \(D_i|a/c\)、原 Hecke 除数、b 上有限 gcd 和 c-local 标记。第一列是共用 \(F(j/X)\chi(j)\)：任一实际整数压缩 \(j\mapsto M_j j_0\) 对 \(\chi\) 只给固定 \(\chi(M_j)\) 或严格零；各 c-unit 容斥仍只是有限的压缩，不产生任意 j 权。b 短列系数记为 \(a_n\)，是 (2) 的固定子列/有界实模式。第二原 β 为 \(\beta_{D_2 m}\)，其真单位投影和 h 帽保持。右层外固定 A 项用原 G，在真 \(p'\) 层上取定点范数；不对放宽层改变该条件。

先合并 b 与 β：共同 Hecke 除数 v 固定后系数
\[
 C_z=\sum_{xy=z} a_{v x}\beta_{D_2 v y}. \tag{3}
\]
接着合并共用 j 与 (3) 时再固定 Hecke 除数 u，留下第一长 \(X'=X/u\) 与第二 \(C_{u\bullet}\)。两处本原 Hecke 公式的层外条件都只在固定该除数后于正谱平方扩大。常规系数二范数合计按 [真实 AP 主投影长带 §2](2026-12-16-478-retained-r-long-m-full-ap-principal.md)，\(D_2\) 范数抵消 \(\sqrt{D_2}\) 旧升，合计原 \(\sqrt X\) 得 \(\sqrt K\sqrt{(a,d)/a}/(G\sqrt d)\) 乘原 β 的 \(\sqrt{YR}\)。固定 \(p=rs\)、可变 \(p'\)，用 [e5648379/1889d962] 的 #345 乘法扭转版，原固定层因子 \(q_0=cp,\ U_0\asymp S^2,\ \mathcal Q=q_0 U_0\)。第一列单 primitive 导子 d，第二有效 \(Y_2\le DY\)。因 \(dD\ll G\)，换层后的**规则**相对项
\[
 L_0/U_0+d^2 Y_2^2/(\mathcal Q U_0)
 \ \lesssim\ G A^y/S^2+(G A^y/S)^2,\qquad L_0=X'Y_2/\mathcal Q .
\]
不把卷积的 β 当作还能直接 Voronoi；规则估计只看其二范数。

## 3. 保留实际 β 的交换极点，不给任意卷积无极点结论

只有 primitive Eisenstein \((\bar\chi,\chi)\) 能给第一列真 pole，源层 \(d^2\)，固定 harmonic 权 \(\ll_*d^{-2}\)，第一原归一列极点 \(\ll_*\sqrt{I}\)，并在 \(P=c p l,\ l\asymp L_0/Z\) 需 \(d^2/(c,d)\mid l\)。平凡低来源的两层扣项照既有交换，**不**扣掉本节真正 d>1 极点。第二列需对新旧缩放/共同除数乘子 \(w\) 估
\(\mathcal M_\pi(w)=\sum_{n\ge1} C_{u w n}\lambda_\pi(n)\)，允许共同 Mellin 实幂乘子分到 (3) 两列。这里直接展开 (3)，不是对 \(C_{u\bullet}\) 以点态除数权替代其谱值。

置 \(B=u w\)。对 \(B|xy\) 固定 \(B_x=(x,B),B_y=B/B_x\) 后写 \(x=B_x x', y=B_y y'\)，保留 \((x',B_y)=1\)；这是只在 x 上的真条件。用逆向本原 Hecke 关系
\(\lambda(x'y')=\sum_{t|(x',y'),(t,d)=1}\mu(t)\lambda(x'/t)\lambda(y'/t)\)。
换 \(x'=t x'',y'=t y''\) 后，x 和 y 的系数真正分开。前者 Cauchy（该 Eisenstein \(|\lambda(n)|\le\tau(n)\)）为
\[
 \ll_* \sqrt{D/(v B_x t)}\,\|a_{v B_x t\bullet}\|_2 .
\]
原 b 已压缩时只是更短，空下端略去。第二者保持原 β、真实有效旧乘子 \(w_\beta=D_2 v B_y t\)；若 p 共享乘子则真 β 单位延零，否则由 [1889d962 §2] 的真正第二次 Voronoi、α 的平方自由 a 及无绕回证明，付
\[
 \left|\sum_{y''}\beta_{w_\beta y''}\lambda_\pi(y'')\right|
       \ll_*\min(YR/w_\beta,\ p d a_0),
 \qquad a_0=a/(a,d).
\]
该调用只需 \(Y/(pR)\ll A^{-.047153+o(1)}\)（在本注 .100 截止逐真角验证）；\(a_0n'\equiv w_\beta d^2/(a,d)\,j_0\bmod p\) 的整数等式仍冻结同一个 \(a\)。无绕回时 \(d\) 的每个素因子仍真整除左侧新 n′，故源两 primitive Dirichlet 因子的卷积严格零，不依赖乘子 \(t,B_y,v\) 是否在 d 单位；上述较大绕回范围及 h=0/低模投影仍用原有绝对 \(pd a_0\)。该 y 列没有进入 x 的 \((x',B_y)\) 条件。两列分离中共同 Mellin 模式的实幂按 \(n=x''y''\) 各附在真实自己的列；h 权未改变，且真 \(m=w_\beta y''\) 光滑 dyad 可进入原 Voronoi。

取几何平均支付 min、乘 \(\sqrt{u w}=\sqrt{B_xB_y}\)，再对 \(t\) 调和、\(B_x|uw\) 除数计数，得
\[
 \boxed{\quad w|\mathcal M_\pi(w)|^2\ll_*
        \frac{D}{u v^2}\,(Y/D_2)R\,p d a_0\,
          \|a_{v\bullet}\|_2^2 .\quad} \tag{4}
\]
无额外 \(u,w\) 数或 β 上错误乘性假设。兹将 (4) 当成新 \(B_{\rm pole}^2\)，置 \(X'=X/u\)。交换层上的 \(d^2/P\) 旧权和 \(d^{-2}\) 真极点源权抵消，\(l\) 的真实密度 \((c,d)/d²\) 与 [1889d962 §2] 相同，故合计平方极点为 \(O_*(X' B_{\rm pole}^2(c,d)/(c p d²))\)。原第一列再乘 \(\sqrt{X'}\) 后，除以 \(\sqrt{X}\sqrt{U_0}\sqrt{(Y/D_2)R}\) 得
\[
  \ll_*\frac{\|a_{v\bullet}\|_2}{v\,u^{3/2}}\,
           \sqrt{\frac{K}{U_0}\frac{a_0(c,d)}{c d}} .
\]
用 \(X D\le K\)，u 对 \(u^{-3/2}\) 可和，v 对 \(1/v\) 调和；二者支撑原参数固定 A 幂内。乘原旧 \((c/a)\sqrt{D_1}\le\sqrt{c/a}\) 后，\(a_0(c,d)\le a\)，极点相对代价至多 \(\sqrt{1+G/d}\)。完整权的原低平凡来源仍按既有误差处理，不将真正 primitive d pole 当成已扣来源。全纯的大 Z pole 仍只乘小 Z 的 \(Z^{25/32}\) 或大 Z 衰减（这部分无新的 \(Z^{-7/32}\)），原测试权二同已发表分法。

## 4. 真原数值及归一

绝对 \(Y\le S^2A^y\) 的真 β 前因子/小端照 [真实 AP 主投影长带 §4](2026-12-16-478-retained-r-long-m-full-ap-principal.md) 留 \(a^{-1/2+\theta}\)，加 (2) 留 \(\sqrt{(a,d)}\,a^{-1+\theta}\)。先固定 d 再按 \((a,d)\) 整除上界求和：
\[
 \sum_{a\ll G} a^{-1+\theta}\sqrt{(a,d)}
 \ \ll_* G^\theta \sum_{j|d}j^{-1/2}\ll_*G^\theta .
\]
这同时覆盖 a 较大与 \((a,d)>1\)，没有重排后逐 g 使用除数数目。对每个 d 的至多 d 个 primitive χ，绝对幅度共计 \(\ll_* \sqrt K/\sqrt G\)，因 \((\sqrt d/G)\sqrt{1+G/d}\ll1/\sqrt G\)（仅非空 \(d\ll G\)）。d 数至多 \(A^{.010}\)。原物理归一余因子同 [真实 AP 主投影长带](2026-12-16-478-retained-r-long-m-full-ap-principal.md)，令 \(g_{\rm sc}=\log_A G,\ y=.100,\theta=7/64,\ r_0=2\sigma-h\)。指数
\[
 h+2\sigma-\nu+\theta f+.010+(1/2-\theta)(y-r_0)
   +\max(0,g_{\rm sc}+y-\sigma+\theta \Lambda).
\]
Maaß \(\Lambda=0\)；全纯 \(Z_*=A^{-.185}\) 即 \(\Lambda=.185\)，其原层小 \(Z\) 由 \(Z_*^{25/32}(1+L_0)\) 付，最大 \(-.01628025\)。大几何块的原、换层低平凡项对同样测试配对，如 [c2ab7e6a]；\(L_0/U_0\) 在双方有严格余量。按原 64 角与 \(g_{\rm sc}=0,f\) 检验，Maaß 最大 \(-154386/(64\cdot10^6)\)，全纯最大 \(-102522/(64\cdot10^6)\)；移动门再有强负余量。该窗口付的是实际 **低本原非主导子** 在同一真正四右有号谱分解中的部分，不意味着高导子或更长带有估计。


[Exact induced AP rows, true polar convolution joins and cutoff checker](check_478_retained_r_long_m_low_ap_conductor.py).
