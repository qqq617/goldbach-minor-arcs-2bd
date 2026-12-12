# 右侧两素数时的完整 \(e\) 窗

## 结论

在 [274 式 (1)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 右边保留合数 \(b\) 的表示。本文继续使用同一谱四阶矩引理。记 \(\mathcal B\) 为
\[
  b=T_1T_2,\quad T_i\ {\rm prime},\quad
  \log_A T_1\in[.229,.231],\quad \log_A T_2\in[.249,.251],
       \qquad \log_A b\in[.479,.481].
\]
这里 \(C_F(b)=1\)。沿用 \(p_1<\cdots<p_k\) 为平方自由 \(v\) 的素因子，\(p_1>A^{.134}\)，\(p_k<\sqrt v\)。定义 \(\mathcal R_k(\mathcal E)\) 为
\[
 \sum_{\substack{av+bc=A,\ av\in I_A,\ v>U,\ c\ge1\\
   (av,A)=(b,A)=1,\ b\in\mathcal B,\ a\in[A^{.199},A^{.201}]\ {\rm prime}\\
   v\ {\rm squarefree},\ \omega(v)=k,\ A^{.134}<p_1,\ p_k<\sqrt v,\ \mathcal E}}
 (\log v)(\log b)\sum_{\substack{e\mid c\\A^{.059}\le e\le A^{.061}}}\mu(e).
\]
\(I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\)，\(U=\lfloor A^{1/16}\rfloor\)。对每个充分大的偶数 \(A\) 及任意固定 \(J>0\)，有
\[
 \boxed{
   |\mathcal R_5(1)|
   +|\mathcal R_3(p_3\le A^{.384}\ \text{或}\ p_1\le A^{.183})|
       \ll_J A(\log(2A))^{-J}.}                                      \tag{1}
\]
特别地三枚指数均在 \([.265,.268]\) 时已包含**所有 \(e\)**，无需 273 的素因子标记。这里的 \(\mathcal B\) 是右侧替换后的一族，不能用 (1) 单独推出原素数 \(b\) 的结论。

证明借用 [Lichtman 引理 5.1 的第二次 Cauchy](https://arxiv.org/pdf/2309.08522v1#page=17)，在第二次平方后用 [moments/001 的固定指标四阶矩](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 代替一般五变量界。以下给出本处的全部分组和范数计算。

## 短变量选择

设 \(L=\log(2A)\)。先舍去 \(av<A/L^{C_0}\) 的行，用 270 的移位约数矩支付，故 \(A^{.799}/L^{C_0}\le v<A^{.801}\)。按下表选 \(u\)，写 \(av=um\)。

| 情形 | \(u\) | \(\log_A u\) 的范围 |
|---|---|---|
| \(k=5\) | \(p_1p_2\) | \((.268,.3204)\) |
| \(k=3,\ p_3\le A^{.384}\) | \(p_3\) | \([.266,.384]\) |
| \(k=3,\ p_3>A^{.384},\ p_1\le A^{.183}\) | \(a p_1\) | \((.333,.384]\) |

第一行用两枚最小素数的平均指数不超过五枚的平均，且 \(\log_A p_2\le(.801-.134)/4=.16675\)。第二行用 \(p_3\ge v^{1/3}\)。第三行 \(p_1<a\)。两种乘积短列中，每枚素数均小于 \(A^{.202}\)，大于 \(A^{.134}\)。

按 273 的物理格分离素数次序、父区间和 \(p_3^2<v\)（五素数时自动满足），并在 \(u=A^{.317}\) 处分段。穿过最后一个端点的 \(n=av\) 有除数落在该端点的相对宽 \(O(L^{-C_1})\) 邻域，费用亦由约数矩支付。由 \((n,A)=1\) 可限制 \((be,A)=1\)。将 \(\log v,\log b\) 分至各列并用分部求和。短列为素数或两素数区间乘积指标，皆与 \(A\) 互素，长列由 \(m\) 自身的标签组成，有约数幂界。格数只有固定对数幂。真项是 \(um\equiv A\bmod be\)，在全部格和模数块中减去单位中心 \(\mathbf1_{(um,be)=1}/\varphi(be)\)。合并 \(e\) 块后由 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md) 控制中心。两种模数分配均只按 \(u\) 选择，无 \(e\) 的附加筛选。

## 两次平方

记 \(u,m\) 的尺度为 \(N,M\)，\(MN\asymp_{\log} A\)。写 \(be=l r_0 s_0\)，用 \(P,R,S\) 表示各自的尺度。
\[
\begin{array}{c|ccc|c}
   & l & r_0 & s_0 & \log_A(NR)\\ \hline
 u\le A^{.317} &T_2 & e & T_1 & [.325,.378]\\
 u>A^{.317} &T_2 e & 1 & T_1 & [.317,.384]
\end{array}
\]
尺度容许常数倍和对数次幂调整。第二行 \(l\) 中 \(T_2\) 唯一，故合并权仍有固定对数幂界。置
\[
 B=NR,\quad C=BS,\quad
 .317\le\beta=\log_A B\le.384,\quad
 .308\le\pi=\log_A(PR)\le.312,\quad
 .229\le\sigma=\log_A S\le.231                                        \tag{2}
\]
（端点容许 \(o(1)\)）。有 \(P/N\ll A^{-.005+o(1)}\)，\(PRS/M\ll A^{-.074+o(1)}\)。

先对 \(l,m\) 用 Cauchy，如 [272 式 (2)](272-short-primes-and-pairs-in-the-odd-remainder.md) 需要方差 \(\ll_G MN^2 L^{-G}/P\)。记两副本中 \(\delta=(r_{0,1}s_{0,1},r_{0,2}s_{0,2})\)。大于 \(L^{C_2}\) 的 \(\delta\)、相等短变量和两个短乘积共用一枚素数的真乘积及真周期，按 272 的除数计数删除。共用一枚 \(p\) 时固定 \(u_1,l,\delta\) 后第二份须同时为 \(p\) 的倍数和模 \(l\delta\) 的指定单位类，仍只有 \(O(1+N/(P A^{.134}))\) 种。混合项和双中心项用均值代替的误差 \(\ll N^2 R S A^{o(1)}\) 也足够。

这里小 \(\delta\) 的完整周期均方需稍加说明。短变量均与 \(l\delta\) 和各自的 \(r_0 s_0\) 自动互素，因为单素数短列大于 \(T_1,T_2,e,\delta\)，乘积短列两素因子都严格介于 \(e,\delta\) 和 \(T_1,T_2\) 之间。先仅对实际出现的 \(l\delta\) 作正交，换成本原特征没有任何遗漏。然后在非负的本原平方和上扩大模数范围到 \(O(PL^{C_2})\)，由 270 式 (5) 的乘性大筛和小导子 Siegel–Walfisz 界（乘积列对一个素数槽使用）得到任意负对数幂。不能先把模数扩大为任意整数后再断言自动互素。

剩下 \(\delta\le L^{C_2},\ (u_1,u_2)=1,\ u_1-u_2=l\delta f\ne0\)。因 \(s_{0,i}\) 为大素数，\(\delta\mid r_{0,i}\)。置 \(r_i=r_{0,i}/\delta,\ s_i=s_{0,i}\)，有 \(r_i\asymp_{\log} R\)。设
\[
          F_1=O(N/P),\qquad H=L^4 P R^2 S^2/M ,
\]
其中 \(F_1\) 取 \(N/P\) 的充分大固定倍数。由 (2)，\(A^{.083-o(1)}\le H\le A^{.158+o(1)}\)，故 \(2H<\min s_i\)。与 272 式 (3) 一样，Poisson 截在 \(0<|h|\le H\)，提出 \(M/(PR^2 S^2)\)，在 \(s_1\) 上分部求和去掉实相位与傅里叶权，只费固定对数幂。归一化导数由 \(|Ah/(u_1 l\delta r_1 s_1 r_2 s_2)|\ll L^{O(1)}\) 与 \(|hM/(l\delta r_1 s_1 r_2 s_2)|\ll L^{O(1)}\) 保证。剩下相位和单位条件为
\[
        {\rm e}\left(\frac{A f h\,\overline{u_2r_1s_1}}{u_1r_2s_2}\right),
                         \qquad (u_2r_1s_1,u_1r_2s_2)=1.              \tag{3}
\]
在固定 \(\delta\) 下，把 \(f,u_1,u_2,r_1,r_2,s_2\) 放在 Cauchy 外列，内列只剩 \(s_1,h\)。\(l\) 已由非零差和 \(f\) 唯一确定。外列标签数至多 \(A^{o(1)}N^2 R^2 S\)，因为 \(f\mid u_1-u_2\)。在所得非负平方和中去掉短变量差的限制，按
\(d=u_2 r_1,\ c=u_1 r_2 s_2\)
合并；每个 \(d,c\) 仅有 \(A^{o(1)}\) 种分解。式 (3) 正好只要求 \((d,c)=1,\ (s_1,c)=1\)。内列的区间和权不依赖原外标签，\((s_1,A)=1\) 放在内权。扩大到固定光滑大权，需估计
\[
 \mathcal W=\sum_{0<|f|\le F_1}\sum_{(d,c)=1}w_1(d/B')w_2(c/C')
 \left|\sum_{\substack{s\asymp S\ {\rm prime}\\(s,c)=1}}
   \lambda_s\sum_{0<|h|\le H}
         {\rm e}\left(\frac{A f h\,\overline{d s}}c\right)\right|^2,    \tag{4}
\]
其中 \(B'\asymp_{\log}B,\ C'\asymp_{\log}C,\ |\lambda_s|\ll L^{O(1)},\ (s,A)=1\)。由
\[
    \frac M{P R^2 S^2}(N^2 R^2 S)^{1/2}\mathcal W^{1/2}
\]
乘 \(A^{o(1)}\) 即为剩余方差的界，只需证 \(\mathcal W\) 相对 \(\mathcal D=N^2R^2S^3=B^2S^3\) 有固定幂节省。

## 低频与四阶矩

展开 (4)，两枚内素数记为 \(s,s'\)，设
\[
 z_1=ss',\quad y=f(hs'-h's),\quad K_0=4 F_1 H S\asymp_{\log} B^2 S^3/A .
\]
合并相位为 \({\rm e}(Ay\overline{d z_1}/c)\)，单位条件 \((d z_1,c)=1\)。若 \(y=0\)，因 \(2H<\min(s,s')\)，必有 \(s=s',\ h=h'\)。该部分除以 \(\mathcal D\) 至多
\[
       L^{O(1)}F_1H/S\ll L^{O(1)} B^2S/A\le A^{-.001+o(1)}.           \tag{5}
\]
在这一步允许 \(s,s'\) 相等，非零差值中同样要处理相等的素数。

对 \(0<|y|\asymp K\ll K_0\) 按符号及 \((|y|,z_1)\) 合并系数 \(b_{|y|,z_1}\)。有
\[
     \sum_{z_1,\,|y|\asymp K}|b_{|y|,z_1}|^2
         \ll A^{o(1)}F_1 S^2 H^2(1/H+K/K_0).                         \tag{6}
\]
当 \(s\ne s'\)，给定 \(z_1,y\) 后，先分解 \(ss'\) 和 \(f\mid y\)，再由模 \(s\) 的余类唯一确定 \(h\)，故重数至多 \(A^{o(1)}\)。对固定的 \(f,s,s',h\)，\(h'\) 仅有 \(O(1+K/(|f|S))\) 种选择。对 \(f\) 调和求和即得 (6)。当 \(s=s'\)，重数至多 \(H A^{o(1)}\)，但素数对只剩 \(O(S)\) 种，费用比刚才的界至多再乘 \(O(H/S)\)。

对光滑 \(d\) 列补全。固定 \(z_1,y\) 的和成为
\[
   \sum_{(c,z_1)=1}w_2(c/C')\frac{B'}c
      \sum_{m'\in\mathbb Z}\widehat w_1(m'B'/c)\,
                    S(Ay\overline{z_1},m';c).                          \tag{7}
\]
零频率用 \(\sum_{c\asymp C'}(Ay,c)/c\le A^{o(1)}\)，合计除以 \(\mathcal D\) 至多为
\[
        A^{o(1)}B F_1 S^2 H^2/\mathcal D
           =A^{o(1)} F_1 H^2/(B S)\ll A^{-.1}.
\]
最后用 \(F_1\ll A^{.076+o(1)}\)（第一行至多 \(.317-.249=.068\)，第二行至多 \(.384-.308=.076\)）和 (2)。非零频率用快速衰减的光滑大权，仅须取 \(1\le |m'|\ll_{\log} S\)。

在 [274 式 (3)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 中取 \(r=z_1,\ s_{\rm sp}=1,\ q=z_1\asymp S^2\)。这里 \(q\) 即使为素数平方仍与 \(A\) 互素。第二尖点为 \(1/1\)；广义模数为 \(\sqrt{z_1}\,c\)，故 (7) 中 \(B'/c\) 对应外乘 \(B'\sqrt{z_1}\)。短对偶变量 \(|m'|\asymp D\ll_{\log}S\)，长指标为 \(A|y|\)。有
\[
     K_0/q\asymp_{\log}B^2 S/A\ll1,\qquad
     X=\frac{4\pi\sqrt{AKD}}{\sqrt{z_1}C'}
             \asymp_{\log}\sqrt{(K/K_0)(D/S)} .
\]
照 274 式 (6) 后的归一化 Fourier 分离，可将 \(w_2,\widehat w_1\) 放进 (3)。按 \(z_1\) 用 Cauchy，只有 \(O(S^2)\) 个位置。令 \(\vartheta=7/64\)，固定 \(D,K\) 时所得平方上界为
\[
 \ll_\varepsilon A^{\vartheta+\varepsilon}(1+\sqrt A/S^2)^{1/2}
      (B^2 S^2) D\, S^2
       F_1 S^2 H^2(1/H+K/K_0)
       \left(1+(K_0/K)^{2\vartheta}(S/D)^{2\vartheta}\right).           \tag{8}
\]
由于 \(2\vartheta<1\)，含 \(D\) 的部分可按 \(D=S\) 控制，损失对数幂。并且
\[
 \log_A(K_0^{2\vartheta}/H)
    \le (7/32)(2\beta+3(.231)-1)-(\beta-.234)+o(1)
    \le -.01146875+o(1)
\]
（取 \(\beta=.317\)）。故小 \(K\) 的变换损失由 (6) 吸收。合计所有二进块，非零部分满足
\[
 \begin{split}
 \frac{|\mathcal W_*|^2}{\mathcal D^2}
   &\ll_\varepsilon A^{\vartheta+\varepsilon}(1+\sqrt A/S^2)^{1/2}
                         \frac{F_1 H^2 S}{B^2}\\
   &\ll_\varepsilon A^{-2+\vartheta+\varepsilon}
              (1+\sqrt A/S^2)^{1/2} N P R^2 S^5 .                    \tag{9}
 \end{split}
\]
由 \(\sigma<.25\)，在任意小幂损失前的最坏指数是
\[
 -2+7/64+1/4+\beta+\pi+4\sigma
                 \le -2+7/64+1/4+.384+.312+4(.231)=-.020625.
\]
与 (5) 合计即得固定幂节省。恢复第一次平方、单位中心和原窗口即得 (1)。

## 本支撑的剩余式

在 274 式 (1) 的合数 \(b\) 表示中，所有 \(b\in\mathcal B\) 的贡献已缩为
\[
             -2\,\mathcal R_3(p_3>A^{.384},\ p_1>A^{.183})
                         +O_J(AL^{-J}).                               \tag{10}
\]
其中 \(\log_A p_3<.4005\)，\(\log_A p_2<.801-.384-.183=.234\)。例如 \(a,p_1,p_2,p_3\) 指数量级 \(.200,.200,.205,.395\) 符合这些尺度限制。仍需对 (10) 的带符号和取得逐偶数 \(o(A)\)，且 (10) 不包含 \(b\notin\mathcal B\) 的其他合数形状。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_275.py</code>。复算 496 个有限 Fourier 补全（344 个平方层）、6,400 个相位、4,480 个低频区间、8 个尺度角点和 26,599 个三素数指数格点。低频指数同时取同一个 \(\sigma\) 时最大为 \(-409/32000\)，正文分别放宽分子、分母给出 \(-367/32000\)。按[锁定环境](../../docs/reproduce.md)以 Lean 4.36.0 编译 <code>FullWindowTwoRightPrimes.lean</code>。七条局部引理通过，公理只涉及 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。谱公式及渐近推导未形式化。[复算](check_275.py) · [Lean](FullWindowTwoRightPrimes.lean)
