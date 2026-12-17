# #478 长对偶单位 m：严格两真素数单位均值与双本原剩项

只在相同 AP 正比较的最后 [真右旧源去除](2026-12-16-478-live-h5-retained-r-true-right-old-al.md) 之后：\(L=rr'st\mid C_0\mid aL=q_*\) 的源尖点谱、\(p=rs\) 的原定向、\(h_{\rm tw}\ne0\)、\(M\gtrsim HS^2A^{-.110}\)、\(T_1\asymp|m|\gtrsim S^2 A^{.043}\)、\((k m,L)=1\)。本稿估 β 在真 r 或真 s 的**乘法单位群**上主成分，剩两局部均非主。在谱迹里分前于 m 的公共帽/支撑乘法；不是改原真单位样本，也不要求最终三个贡献正交。

## 1. 精确正交分解

(a,L)=1，\(0<|h_{\rm tw}|\ll_*p/H<\min(r,s)\)，故各右素数上倒数均良好。固定已合法分离的谱外模式，略写 \(h_{\rm tw}=j\)、\(R=p/H\)、\(\epsilon=\pm1\)。第 [真对偶展开](2026-12-16-478-live-h5-retained-r-nonzero-twist-short-m.md) 对偶列在单位 m 上
\[
 C(m)=\sum_{0<|j|\ll_*R}u_j
       e_r(\epsilon m\overline{a j s})\, e_s(\epsilon m\overline{a j r}),
 \qquad |u_j|\ll_*1 .
\]
给每个 \(p_0\in\{r,s\}\) 在 \(\mathbb F_{p_0}^{\times}\) 取 \(P_{p_0}\) 为单位均值、\(Q_{p_0}=1-P_{p_0}\)。每个本地非零斜率的有限均值严格为 \(-1/(p_0-1)\)。因此在 m 真单位上四个互不重叠的乘法谱分支**精确**为 \(P_rP_s,\ P_rQ_s,\ Q_rP_s,\ Q_rQ_s\)（不是将两个交叠均值各扣一遍）。谱变换中每个 h 的共同模式帽允许不一致的 h 权；固定模式先作有限分解，再乘回 h、m 与原峰帽的权，绝对模总和按原实分离。保留 \((m,r't)=1\) 和长 m 的共同区间，仅用于上界时删从平方和的非负筛。不要把不同主分支当作在不完整 m 采样上仍然正交。

在一个完整的模 p 周期上的单位平方和：以 \(P_r Q_s\) 为例，r 因子平方范数 \(1/(r-1)\)。\(j\) 在 s 模上经倒数是注入（两个有号 j 的差也小于 s），故 s 因子可以先扩到 s 个加性余类 Parseval 再限单位并投影，平方和 \(\ll_*sR\)。对 \(Q_r P_s\) 镜像。两主项平方和 \(\ll_*R^2/p\ll_*pR/S^2\)。三个主分支于是各完整二范数平方 \(\ll_*pR/S^2\)。更明确的局部单位正交：若 \(B_s=\sum_j u_j e_s(c_j x)\) 且 \(c_j\) 非零互异，则
\[
       \sum_{x\bmod s}^* |Q_s B_s(x)|^2
           =s\sum_j |u_j|^2-\frac{s}{s-1}\left|\sum_j u_j\right|^2
           \le s \sum_j|u_j|^2.
\]
此处需要的注入对正负合起来成立，非零 j Schwartz 切尾的有限余量同 a595a68f。

## 2. 真实旧跨度上的完整周期与预算

因源 \(L\mid C_0\)，旧缩放 \(d'\mid q_*/C_0\) 必有 \(d'\mid a\)，故 \((d',p)=1\)。测 \(m=d'v\) 时，乘 d′ 是 p 余类的双射；实际 \(v\) 块给 \(O(1+T_1/(d'p))\) 个完整周期。在六坐标框 
\[
       T_1/(d'p)\gg_* A^{.043-f},\quad .043-f\ge .014749,
\]
所以每个主分支真实长 m 的 d′ 倍数二范数平方 \(\ll_* (T_1/d')R/S^2\)；**没有**用 \(T_1\) 代 \(T_1/d'\) 或把 \(p\)-周期推广到结构中真的短于周期的格。m 单位的其余右素数筛与任何公共同长 m 截止只缩小平方和。

估计同 a595a68f 的旧空间权 \((C_0/q_*)\sqrt{dd'}\)。\(Ak\) 与 L 互素，第一旧缩放 \(d\mid a\)，由真实 AP \(g\asymp G,\ a|g\) 的系数上界 \(O_*(1/a)\)，在旧 d 与 Hecke v 的倍数限制后能用 \(\sqrt{aK}/a\) 的第一列范数（令 \(d_A=(d,A),d_0=d/d_A\)，k 限 \(d_0|k\)，所以 \(\sqrt d\sqrt{K/d_0}\le\sqrt{aK}\)）。不必假设其对 \(g\) 的相位独立；这是付了 AP 系数后的较弱有效估计。余固定 A/坏素数/层外乘积按前文，\(C_0/q_*\) 抵两大筛通胀，第二列 \(\sqrt{d'}\) 被实际 \(T_1/d'\) 消去。共同 m 端 \(\sqrt{T_1}/S\) 与对偶 Bessel \((T/T_1)^\theta\) 合并可取 \(T_1\asymp T=p q_*/M\)，真实长尾任意次衰减。故乘 n-Voronoi prefactor \(HM/(p\sqrt{p q_*})\) 后第二列范数 
\[
        \ll_*\frac{H \sqrt{M R}}{p S}
          \asymp \frac{H}{S}\sqrt z,\qquad z=M/(H S^2).
\]
乘积长度税 \((1+K T/q_*)^{1/2}\ll_*(1+G(S^2/H)/z)^{1/2}\)。小 K、G 的 Bessel 次数以 \(\sqrt K\) 与 \(\sum_{a\le G}a^{-1/2}\ll\sqrt G\) 吸收。M 端乘 \(z^{-\theta}\)；不含 product 的分量由 \(z^{1/2-\theta}\) 吸收，含 product 的分量余额 \(z^{-\theta}\le A^{.110\theta}\)。所以原整体按 \(NS\) 外因子、\(S^4\) 四标签、\(N^2S^4\) 归一为
\[
             \ll_* \frac{H S F}{N}\left(1+\sqrt{F S^2/H}\,
                                              A^{.110\theta}\right).
\]
六坐标闭框 \(64\cdot 10^6\) 的两项最大指数 \(-7456064,-1072176\)；最坏约 \(-.01675275\)。这对三个支相同，无需从它们的叠加正性推符号。按原 dyad 和小 Fourier 模式合计仍有严格固定幂。

## 3. 剩余真双本原耦合

在 m 单位 p 上，令 \(\tau_{p_0}(\chi)=\sum_{x\bmod p_0}^*\chi(x)e_{p_0}(x)\)。双非主支严格写成
\[
 \frac{1}{(r-1)(s-1)}
 \sum_{\chi_r\ne1,\ \chi_s\ne1}
    \tau_r(\bar\chi_r)\tau_s(\bar\chi_s)
    \chi_r(\epsilon\overline{a s})\chi_s(\epsilon\overline{a r})
    (\chi_r\chi_s)(m)
         \sum_j u_j\,\overline{\chi_r\chi_s}(j).
\]
每个局部非主都是本原，乘积为模 p 的本原；这不是把两份特征分开估的许可。实际仍与原 a/g 短 AP 相位 \(e_g(k\overline{rr'})\)、\(L\mid C_0\) 的长 m 谱、新 AL 相位以及固定 \(A\) 一起耦合。乘法 Parseval 保留其原平方质量而不自动有符号省。只付三类真实主分支，不给双本原、整高左低 D 或冻结命题闭合。附有限检验与精确角点；无新公理，解析未形式化。


[有限单位投影、旧缩放与闭角复验](check_478_retained_r_long_beta_local_means.py)。
