# 八素数短对偶：同一个整数提升的角可以支付

沿 [完整中心短对偶表](2026-12-16-first-box-physical-schatten-dual-table.md)（4039c9a5 / 48bb5f68）
及 [七素数吸收](2026-12-16-first-box-physical-schatten-seven-absorption.md) §5。
仍用原 \(\mathcal R_G\) 层已付低频后的确定高帽、两尺度 \(H,H_0=HA^{-.0027}\)。
在八枚互异右素数的有号迹中，支付**至少一个角的两个短对偶分子
对应同一个整数提升**的全部并集。使用原项目同一 Dirichlet GRH。
余下四个角的整数行列式均非零，仍未证；不是八素数闭合。

## 1. 单角同提升表

固定一个角，两枚不同的右素数记 \(p,q\)，其实际相位正负
吸收到带符号的整数分子/Schwartz 变换里。两个完整 Poisson 槽
对应的整数 \(h_p,h_q\) 满足
\[
                         p h_p\equiv q h_q\equiv X\bmod c ,
 \qquad X\ \text{单位},\quad p,q\nmid c .
\]
本角的带符号整数行列式为 \(p h_p-q h_q=c d\)。
若 \(d=0\)，因 \((p,q)=1\)，有唯一 \(m\in\mathbb Z\)
使 \(h_p=q m,\ h_q=p m\)，且
\[
                           (m,c)=1,\qquad pq\,m\equiv X\bmod c .
\]
先对每槽取一个尺度 \(L_p,L_q\in\{H,H_0\}\)，\(L=\max(L_p,L_q)\)，
\(T=C/(SL)\)（未用 \(T\) 表示原右表）。本角同提升物理表为
\[
   B_c(X)=L_p L_q
        \sum_{\substack{p,q\ {\rm 色类}\\p\ne q,\ pq\ {\rm 与}\ c\ {\rm 互素}}}
          \ \sum_{\substack{m\in\mathbb Z\\m\equiv X\overline{pq}\bmod c}}
                                      W_{p,q,c}(m/T).          \tag{1}
\]
其中 \(W_{p,q,c}\) 是带原帽方向/权的两个 Schwartz 因子积，参数尺度
分别为 \( (L_p/L)(q/S)(C/c)t\) 和 \( (L_q/L)(p/S)(C/c)t\)，
可能加负号和复共轭。一个倍率与 1 同阶，另一倍率 \(O(1)\)，
由乘法求导，\(W_{p,q,c}\) 在实变量 \(t\) 的每个固定 Schwartz
半范数一致有界，允许项目中的小幂。
此处 \(p,q\) 可有任意有界色权，不要求其依赖 \(p,q\) 光滑。
先定义 \(d=0\) 在**完整**整数提升内，再由 Schwartz 非短提升任意负幂；
因此不会在 (1) 或 GRH 估计中偷偷引入依赖 \(p,q\) 的锐截止。
若用短图的最短分子定义，本式与之仅差已付尾：在
\(|h_i|\le c A^{.001}/H_0<c/2\) 内两种定义一一一致。

## 2. 乘法投影与完整同余均方

在 \(t\) 上作固定光滑 dyadic 分割（零附近一块、\(|t|\asymp R\)
的 \(R=2^j\) 块），把每块写成共同紧支 Schwartz 模式
\(\kappa(t/R)e(\nu t/(C_0R))\) 的绝对和，系数
\(b_{p,q,c,R,\nu}\ll_B(1+R)^{-B}(1+|\nu|)^{-B}\)。
例如把重标块在固定长区间作 Fourier 级数，再乘共同截断。
权可依赖整个 \(p,q,c\)，无需分离两枚右素数。
Poisson \(m\) 给该模式
\[
 \frac{L_pL_q TR}{c}
  \sum_{p,q} b_{p,q,c,R,\nu}
            \sum_{k\in\mathbb Z}
                \widehat\kappa\!\left(\frac{k}{K}-\frac{\nu}{C_0}\right)
                                e_c(k X\overline{p q}),
                   \qquad K=\frac c{TR}\asymp\frac{LS}{R}.     \tag{2}
\]
这里 \(R\) 很大可先付任意负幂尾（也可用 \(\nu\) 多项式统一处理），
保留 \(K\gg1\)。固定两侧物理单位常数投影恰保留非主的两枚局部乘法
特征；其积 \(\chi\bmod c\) 是本原特征，且标准 Gauss 公式包括
\(k=0\) 及 \(k\) 非单位（输出零）。即
\[
  \sum_{X\bmod c}^*\bar\chi(X)e_c(kX\overline{p q})
       =\tau(\bar\chi)\chi(k)\bar\chi(pq),
                        \qquad |\tau(\bar\chi)|^2=c .
\]
若原角 \(X=A x_c\)，另有统一相位 \(\chi(A)\)，模长 1。
归一物理 Frobenius 用计数测度，故 multiplicative Parseval 分母
是 \(\varphi(c)\)，不是 \(c^2\)。

Dirichlet GRH 的一致 Lindelöf 界给任一平滑 Schwartz 帽
\[
     \left|\sum_{k\in\mathbb Z}
                   \widehat\kappa(k/K-\nu/C_0)\chi(k)\right|
         \ll_\varepsilon K^{1/2}(cK)^\varepsilon(1+|\nu|)^{O(1)}.
                                                                    \tag{3}
\]
可从正负 \(k\) 的 Mellin 反演移到 \(\Re s=1/2+\varepsilon\)：
原函数靠近零无奇点，其 Mellin 在 \(\Re s>0\) 以重复积分分部得快衰减，
\(\nu\) 只带多项式；本原非主 \(L(s,\chi)\) 无极点。
例如 [Gao–Zhao, Shifted moments of cubic and quartic Dirichlet L-functions,
Lemma 2.8](https://link.springer.com/article/10.1007/s00605-026-02207-0)
给 \(\log |L|\) 的 GRH 上界；取 \(x\) 为导子高度对数固定小次幂并绝对估计
有限素数项即给 \((c(2+|t|))^\varepsilon\)。不使用任意加权素数的 GRH 和。

把 (2) 的首和按 \(D=p q\) 合并，一 \(D\) 至多两种有序分解，
且 \(D\asymp S^2\) 在固定模 \(c\) 单位类至多 \(O(S^2/c+1)\ll S/N\)。
全特征 Parseval 给
\[
 \frac1{\varphi(c)}\sum_{\chi\bmod c}\left|
                \sum_D b_D\bar\chi(D)\right|^2
    =\sum_{\lambda\bmod c}^*\left|\sum_{D\equiv\lambda}b_D\right|^2
    \lesssim \frac{S^3}{N}
             (1+R)^{-2B}(1+|\nu|)^{-2B}.                     \tag{4}
\]
即便参数权 \(b_D\) 随 \(c\) 变化也逐 \(c\) 成立，不在本式错误地把同
余桶当注入。由 (2)–(4)、对投影 Frobenius 的三角和模式衰减，
\[
   \left\|\Pi_u B_c \Pi_r\right\|_F^2
       \lesssim C \left(\frac{L_{\min}}S\right)^2
                      (LS)\frac{S^3}{N}
       \lesssim \frac{CS^2 H^3}{N}.                          \tag{5}
\]
确实每模式中 \(TR/c\asymp R/(L S)\)，平方再乘 \(K\) 只多一次 \(R\)，
可由系数衰减合计。可直接对各有限尺度拆分再三角。
故同提升单角四次预算
\[
 \sum_c\|\Pi_u B_c\Pi_r\|_{S_4}^4
     \le\sum_c\|\Pi_u B_c\Pi_r\|_F^4
     \lesssim \frac{C^3 S^4H^6}{N^2}
     =\mathcal V_4\,\frac{H^2}{N},
           \qquad 2h-z\le.01542 <.016 .                     \tag{6}
\]
这是中心化估计；不能把主特征也用 (3) 或忽略单位行列。

## 3. 从已付角到八素数剩余

对任意至少一个指定角要求 \(d=0\) 的八素数项，用同一个八色划分
精确保持八枚右素数互异，再取着色期望乘 \(8^8\)。
每个指定角是 (1) 的投影表；其余角为原高帽的自由错位单位中心
表。四角 Schatten Hölder 后，(6) 给指定角的四次预算。
自由角的原权随机着色噪声仍由 [七素数吸收](2026-12-16-first-box-physical-schatten-seven-absorption.md)
§5 支付：只将 \(1/7\) 换成 \(1/8\)，每个误差四次的至少四个标记
仍消去 \(j\ge7\)，低重数使用混合尺度预算 \(\mathcal V_4 A^{.0054+o(1)}\)。
即使同提升指定角和自由角有相关颜色，也可用 (6) 的一致界
及着色概率 Hölder 控复合式。

若指定 \(m\) 个角，净界
\(\lesssim L_0^{m/4}(M+L_{\rm mix})^{1-m/4}\)，其中
\(L_0=\mathcal V_4 A^{.01542+o(1)}\)，\(M\) 是原高帽全四次。
Young 可对有限各项任给小的 \(M\) 系数，乘颜色常数后统一吸收。
取四个角事件并集作有限包含排除，所有指定交项皆按同样证法控制；
不需把「其他角不满足」的标签相依掩码放进 (1)。
于是只剩四个 \(d_j\ne0\) 的原高帽有号八素数迹，
若这一项满足 \(A^{.016}\mathcal V_4\) 门槛才得原 Schatten 充分条件。
本节不估计那一项。短表上此时每个 \(d_j\) 还有
\(0<|d_j|\ll A^{.001}S/H_0\ll\min(u,r,p,q)\)，故它对四枚轴/右素数均为单位。

有限核查 `check_first_box_physical_schatten_same_lift.py` 核精确同提升
匹配、乘法 Parseval 桶、Gauss 单位轴与角落指数。

