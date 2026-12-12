# 均衡差值的谱界

## 1. 陈述

本篇把 [283 式 (7)](283-voronoi-on-the-difference-of-two-frequencies.md) 的非零模式接到 [286 式 (1)](286-averaging-over-one-prime-of-the-level.md)。先作尖点变换，随后对层的第二枚素数求平均。这个顺序使用了算出的 \(sq/Y\) 长度。

取 \(A\ge2,\ L=\log(2A),\ \vartheta=7/64\)。下文 \(\lesssim\) 允许 \(A^\epsilon\) 损失，对任意固定 \(\epsilon>0\) 成立。各尺度及其倒数以 \(A\) 的固定幂为界。假设
\[
 \begin{gathered}
     S\ge A^{c_0},\quad 1\le G\ll F\le S A^{-c_0},\qquad
     S^{1/3}\lesssim R=S/H\lesssim S^{3/5},\qquad K_0=C_0 HS,\\
     1/2\le J\ll_{\log} S,\qquad 1/2\le K\le K_0 .
 \end{gathered}
\]
\(c_0,C_0>0\) 固定。令 \(\mathcal P\) 为下列三元组的任意子集
\[
   f\sim G,\quad f>0,\quad s,s'\sim S\ \text{为不同素数},
    \qquad (ss',A)=1,\qquad f\mid s-s'.
\]
两区间允许有固定支撑倍数。取 \(q=ss',\ B=A f,\ \iota=\pm1\)，
\[
 \begin{split}
 X&\asymp_{\log}
       \left(\frac G F\frac K{K_0}\frac J S\right)^{1/2},
 \qquad D_K=K_0/K,\qquad
 \mathfrak L=\left(1+\frac{\sqrt{A F}}{S^2}\right)^{1/2},\\
 a_j&=W(j/J),\qquad
 b_k=\chi(k/K)\!\!\sum_{\substack{h,h'\ne0\\ hs'-h's=\iota k}}
                         \psi_1(h/H)\psi_2(h'/H),\qquad j,k\ge1.
 \end{split}                                                         \tag{1}
\]
\(\asymp_{\log}\) 表示比值及倒数至多为固定对数幂。\(W,\chi\) 光滑支于固定正紧区间，\(\psi_i\) 光滑支于固定实紧区间。取 \(\Phi\) 光滑支于 \(x\asymp X\)。权和符号可以随位置改变，所有权的归一化导数须一致地至多为固定对数幂。定义
\[
 \mathcal K_{f,s,s'}=
 \sum_{j,k}a_j b_k
 \sum_{\substack{c\ge1\\ (c,q)=1}}
   \frac{S(B k\bar q,\pm j;c)}{\sqrt q\,c}
   \Phi\!\left(\frac{4\pi\sqrt{Bkj}}{\sqrt q\,c}\right),\qquad
 S(u,v;c)=\sum_{y\bmod c}^{*}{\rm e}_c(u\bar y+v y).
\]
则
\[
 \boxed{\displaystyle
 \sum_{\mathcal P}|\mathcal K_{f,s,s'}|
 \lesssim S^2\mathfrak L\sqrt J\,H
   \left(1+\left(\frac F G D_K\frac S J\right)^\vartheta\right)
   \left(\frac1H+\frac1{D_K}+
              \frac{S^{1/4}}H\min(G,H/D_K)\right)^{1/2}.}             \tag{2}
\]
这里 \(J\) 列也需要光滑，所有位置的 \(W\) 经共用 Fourier 基分离后再求和。不在任意粗糙的 \(j\) 列上使用 (2)。

## 2. 大指标只保留在单项上

用 [Pascadi 第 3 节引理 B、D、G、H 及命题 E](https://arxiv.org/html/2404.04239#S3) 作同号或异号 Kuznetsov 展开。两尖点为 \(\infty,1\)，后者等价于 0，取式 (3.12) 的 \(r=q,\ s_{\rm cusp}=1\)，对应 Fricke 矩阵 \(W_q\)。归一化沿 283，层外 Hecke 关系及连续谱换基沿 [moments/001 第 2 节](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)。\(B\) 与 \(q\) 互素，因为 \(f\ll F\) 比两枚素数短。由合并重数和计数，
\[
     \#\mathcal P\lesssim S^2,\qquad
               \|b\|_2\lesssim H(1/H+1/D_K)^{1/2}.                  \tag{3}
\]
前者对每对不同素数按 \(f\mid s-s'\) 取除数。后者用 \(k\bmod s\) 唯一确定 \(h\) 再确定 \(h'\)，且给定 \(h\) 只有 \(O(1+K/S)\) 种 \(h'\)。

引理 D 使外部 Bessel 权至多付 (2) 中 \(1+(\cdots)^\vartheta\) 一项和对数幂。可限制谱高 \(V_0\le A^{o(1)}\)。确实 \(X\ll L^{O(1)}\)，由 Bessel 方程以 \((x\partial_x)^2\) 加相应符号的 \(x^2\) 对 \(dx/x\) 作分部积分，可再得任意高次的谱高衰减。对截断外用原始两列的普通谱大筛即可。各次截断的次序如下。先固定目标损失 \(A^\epsilon\) 和 286 式 (3) 需要的固定衰减阶数，再选平凡来源的低谱高界 \(A^\delta\) 使 286 式 (7) 的积分损失在预算内。原谱高 \(V_0\) 与辅助 Fourier、Mellin 模式的截断幂均在此之后选取，远小于 \(\delta\)，最后把各尾项的分部积分次数取到足够大。这样 285 的高谱高留数估计适用于所有保留模式。

对大指标一侧用
\[
              R_g(Bk)=\sum_{v\mid(B,k)}
                          \mu(v)\lambda_g(B/v)R_g(k/v).              \tag{4}
\]
**连续谱与全纯谱。** 在两尖点分别取二范数，连续谱可只在 \(\infty\) 的平方和中换到层外本征基。两种谱都有 \(|\lambda_g(B/v)|\le\tau(B/v)\)，分别由局部参数和 Deligne 界给出。由于 \(K\ll HS\ll q,\ J\ll q\)，(3)–(4) 和引理 H 已得 (2)。
**Maaß 谱中 \((j,q)>1\)。** 这部分的 \(j\) 数量为 \(O(J/S)\)。用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的证明，平移取 \(B\)，实际两列长度为 \(J,K\)。因为
\[
       \sqrt S\,\mathfrak L\ge\max(\sqrt S,(A F)^{1/4}/\sqrt S)
                        \ge (AF)^{1/8}\gg B^\vartheta ,
\]
这部分也符合 (2)。

对其余 Maaß 项，\(R_{g|W_q}(j)=\lambda_g(j)R_{g|W_q}(1)\)。把 (4) 中 \(\lambda_g(B/v)\) 和 \(R_{g|W_q}(1)\) 相乘得到 \(R_{g|W_q}(B/v)\)。因层外本征值为实数，出现共轭时可相应共轭权或整个因子。先对各位置、\(v\mid B\) 和谱取绝对值，Cauchy 分出的第一个平方和由引理 G 满足
\[
        \sum_{\mathcal P}\sum_{v\mid B}\sum_g^{V_0}
              |R_{g|W_q}(B/v)|^2
          \lesssim \sum_{\mathcal P}\sum_{v\mid B}
                   (1+\sqrt{B/v}/q)\lesssim S^2\mathfrak L^2 .        \tag{5}
\]
因此余下只须证
\[
 \sum_{\mathcal P}\sum_{v\mid B}\sum_g^{V_0}
    \left|\sum_{(j,q)=1} a_j\lambda_g(j)
                         \sum_n b_{vn} R_g(n)\right|^2
   \lesssim S^2 J H^2
       \left(\frac1H+\frac1{D_K}+\frac{S^{1/4}}H\min(G,H/D_K)\right).          \tag{6}
\]
这一步没有除以某个 Fourier 系数，不要求旧形式的第一系数非零。

## 3. 短列与两条轴

写 \(Y=K/v\)。把 (6) 中的第二列换成 \(\sum_{m\sim T}c_m R_{g|W}(\pm m)\) 时，固定位置和 \(v\) 的谱平方和至多
\[
                    \lesssim J(1+JT/q)\|c\|_2^2 .                    \tag{7}
\]
原因是对层外 \(j\) 有 \(\lambda_g(j)R_{g|W}(m)=\sum_{d\mid(j,m)}R_{g|W}(jm/d^2)\)，用 286 第 2 节的合并二范数及引理 H。若 \(Y\le S\)，用 (7) 取 \(T=Y\) 及 (3) 就足够。

设 \(Y>S\)，临时将 \(b_{vn}\) 补入 \(h=0\) 或 \(h'=0\) 项。每条轴有 \(O(Y/S)\) 个位置，因为 \(v\) 与 \(q\) 互素。用 (7) 直接处理，单位置费用除以 \(J\) 后至多
\[
                \lesssim (1+Y/S)(Y/S)\lesssim H^2/D_K .
\]
由 (3) 和 \(\tau(B)\lesssim1\) 合计后已符合 (6)。

## 4. 长列与共用 Fourier 基

令 \(\beta=v D_K\)，则
\[
 1\le\beta\ll H,\qquad
        M_*=\frac{S^3}Y\asymp S R\beta,\qquad
        S R\ll M_*\ll S^2 .                                          \tag{8}
\]
将 [283 式 (7)](283-voronoi-on-the-difference-of-two-frequencies.md) 应用于补轴后的 \(b_{vn}\)。其中 \(\chi\) 直接并入 \(W\)。下文 \(T\) 表示对偶 \(m\) 的二进块。

**零模式。** 变换长度 \(\asymp M_*/S\) 乘允许的小幂，前因子 \(O(H S/M_*)\)。由 283 式 (6)，权还可能有 \(\max(1,M_*/(S T))^\vartheta\) 的费用。因 \(M_*/S\ll S\)，由 (7) 和 \(2\vartheta<1\)，合计 \(T\) 后每个位置、\(v\) 的平方费用至多
\[
          \lesssim J(H S/M_*)^2 M_*/S\lesssim J H^2/(R\beta).
\]

**非零模式。** 此时长度 \(\lesssim M_*\)，前因子 \(O(H\sqrt S/M_*)\)。按 283 式 (6) 对每个块另付 \(\max(1,M_*/T)^\vartheta\)。在 \(j/J,\ m/T,\ r/R\) 上作共用的 Fourier 分离。为说清可交换性，在每一列先加固定光滑帽，若 \(r\) 的截断区较长，可先按 \(|r|/R\) 做二进分割。小 \(|r|/R\) 可作为一个整块，分离后从整数列中去掉 0。大 \(|r|/R\) 由 283 式 (1) 的快速衰减支付。每个固定 Fourier 模式留下的表达式为
\[
   \sum_{(j,q)=1}F_1(j/J)\lambda_g(j)
    \sum_m G_1(m/T) R_{g|W_{s'}}(\pm m)
                      \sum_{0<|r|\le R A^{o(1)}} u_r\,{\rm e}_s(w m\bar r),
                \qquad w\equiv\pm\bar v\bmod s .                     \tag{9}
\]
在固定 \(s,v\) 后，\(F_1,G_1,u_r\) 对所有 \(s',f,g\) 共用。事实上 (7) 的尖点相位中 \(s'\) 已消去，变换核的其余位置依赖只进入可提出的 Fourier 系数。各归一化导数界一致，除去上列的例外谱费用后，模式系数具有任意次衰减。需要有限阶导数的 286 可先截在充分小的固定幂内，再用高阶导数处理尾。低模式所需的导数增长是频率的固定次幂，也可先按该次幂归一化，再用更高阶衰减直接求和。\(W_{s'}\) 的作用由 286 式 (1) 后的酉性处理。没有将依赖 \(s'\) 的任意系数放到换层过程中。

若 \(T<S\)，则 \(m\) 列中加性和的二范数平方 \(\lesssim SR\)，由模 \(s\) 完整加性正交即可。由 (7)，含前因子和例外谱费用的每个位置、\(v\) 的平方贡献除以 \(J H^2\) 后至多
\[
   \lesssim (S/M_*^2)\,SR\, M_*^{2\vartheta}
       \ll \frac1\beta \frac{S^{2\vartheta}}{(R\beta)^{1-2\vartheta}}
       \lesssim \frac1\beta,                                         \tag{10}
\]
因为 \(R\gtrsim S^{1/3}\) 且 \(2\vartheta=7/32<1/4\)。以上零模式及短 \(T\) 都可按每个位置的 \(v\mid B\) 单独合计，得到 (6) 中 \(1/D_K\) 的费用。

若 \(S\le T\lesssim M_*\)，对固定 \(s,v\) 及符号，要合计 \(s',f,g\)。对于给定 \(s,s'\)，\(f\mid s-s'\) 的重数为 \(A^{o(1)}\)。由于 (9) 的平方非负，可去掉依赖于 \(f\) 的限制并扩到全部允许的素数 \(s'\)。这里 \(s'\nmid v\) 在变换前成立，变换后可直接用 (9) 的形式和扩展，所需的逆元仅模 \(s\)。应用 286 式 (1)，并记 \(u=T/M_*\)，得到此固定 \(s,v\) 的平方和除以 \(S J H^2\) 的上界
\[
 \begin{split}
  &\lesssim \frac S{M_*^2}\,T R
       \left(1+S^{1/4}\frac{T}{S^2}\right)
                          \max(1,M_*/T)^{2\vartheta}\\
  &\lesssim \frac{u^{1-2\vartheta}}{\beta}
                \left(1+S^{1/4}\frac{u\beta}H\right)
      \lesssim \frac1{v D_K}+\frac{S^{1/4}}H .                         \tag{11}
 \end{split}
\]
在 (11) 中 \(u\lesssim1\)。还有至多 \(O(S)\) 个 \(s\)。

**对 \(v\) 的费用。** 此处不可以把所有 \(v\) 的个数估成 \(\tau(B)\)，因为 \(f\) 已变化。对实际出现的 \(v\mid A f\)，写 \(v=v_1 v_2\)，\(v_1=(v,A)\mid A,\ v_2\mid f\)。因此 \(v_2\ll\min(G,H/D_K)\)，第一项用调和和，第二项用个数，
\[
  \sum_{v\ {\rm possible}}\left(\frac1{vD_K}+\frac{S^{1/4}}H\right)
       \lesssim \frac1{D_K}+\frac{S^{1/4}}H\min(G,H/D_K) .
\]
即使 \(v_1,v_2\) 有公因子，\(v_2\mid f\) 仍成立。合计所有块，得到 (6) 和 (2)。

## 5. 吸收小频率

若 \(K_0^{2\vartheta}\ll_{\log}H\)，(2) 在所有 \(J,K\) 二进块上合计后至多
\[
 \boxed{\displaystyle
   \lesssim S^2\sqrt S\,H (F/G)^\vartheta
          \left(1+\frac{\sqrt{A F}}{S^2}\right)^{1/2}
          \left(1+S^{1/4}(G/H)^{1-2\vartheta}\right)^{1/2}.}           \tag{12}
\]
确实，平方后 \(J(S/J)^{2\vartheta}\ll_{\log} S\)，
\(D_K^{2\vartheta}(1/H+1/D_K)\ll_{\log}1\)，而
\[
       D_K^{2\vartheta}\min(G,H/D_K)
                     \le G^{1-2\vartheta}H^{2\vartheta}.
\]
最后一式就是两项的加权几何平均。式 (12) 的最后一个括号记录了正确的非零模式长度所需付出的额外费用。这里对 \(s'\) 做层平均，未对 \(A\) 做任何平均。

## 6. 复核

[复算程序](check_287.py) 检验了 1,200 个非零差值、9,760 个带平移的旧形式系数、408 次有限加性正交及 23,048 个不含第二枚素数的对偶相位。另在 240 组变化的 \(f\) 区间上核对 18,269 个除数标签，含 3,427 个 \((v_1,v_2)>1\) 的情形。20,592 组有理数尺度核对了 (10)–(12)。

[局部 Lean](BalancedDifferenceSpectrum.lean) 的 11 条引理覆盖 (8) 的长度、(5) 的单指标费用、两条轴、零模式、两种对偶块和最后的几何平均。与 [284](284-the-balanced-three-prime-window.md) 合用时，谱分析部分仍需按正文审阅。
