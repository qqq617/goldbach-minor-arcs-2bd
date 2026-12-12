# 用辅助素数处理 \(p_3^2\) 靠近 \(v\) 的整段

## 1. 结论

保持 [275](275-the-full-e-window-with-two-right-primes.md) 的 \(A,L,I_A,U\) 以及 \(a,e\) 的完整闭窗。记 \(\mathcal R_{k,\gamma}(\mathcal E)\) 为 275 的 \(\mathcal R_k(\mathcal E)\) 将 \(b\in\mathcal B\) 换成
\[
 b\in[A^{.478},A^{.482}]\cap\mathbb Z,\qquad (b,A)=1,
           \qquad \text{另乘 }\gamma_b,\quad |\gamma_b|\le L^C\tau(b)^C .
\]
其余条件均保留，特别地 \(v=p_1\cdots p_k\)，\(A^{.134}<p_1<\cdots<p_k<\sqrt v\)，\(av+bet=A\)，\((av,A)=1\)，\(av\in I_A,\ v>U,\ t\ge1\)。权为 \((\log v)(\log b)\mu(e)\gamma_b\)，\(a\) 是指数在 \([.199,.201]\) 的素数，\(e\) 是指数在 \([.059,.061]\) 的全部整数。对每个充分大的偶数 \(A\)，每个固定 \(J>0\)，
\[
 \boxed{|\mathcal R_{3,\gamma}(p_3\ge A^{.348})|
        +|\mathcal R_{5,\gamma}(p_4 p_5\ge A^{.348})|
                       \ll_{C,J} A L^{-J}.}                           \tag{1}
\]
三素数项可再限制 \(p_1>A^{.183},\ p_3>A^{.384}\)，或限制各枚素数到独立子区间。因此取 \(\gamma_b=\mathbf1_{b\in\mathcal B}\) 可删除 275 式 (10) 的整个余项。同 275 式 (1) 合用即得
\[
                    |\mathcal R_3(1)|+|\mathcal R_5(1)|
                                  \ll_J A L^{-J}.                     \tag{2}
\]
(1) 只用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的二阶谱界，(2) 在其余支撑上还沿用 275 所引的四阶矩。式 (2) 限定 \(b\in\mathcal B\)。不对任意有界系数的子集由总和反推。

## 2. 在第一次平方前增加同余

取 \(s=a\)，三素数项取 \(d=p_3,\ m=p_1p_2\)，五素数项取 \(d=p_4p_5,\ m=p_1p_2p_3\)。有 \(d<m\)，第一种由 \(p_3^2<v\)，第二种由 \(m>A^{.402}\) 而 \(v<A^{.801}\)。照 277 分格并先去掉 \(av<A/L^{C_0}\)。按 \(s,d,m,q=be\) 的尺度记 \(S,D,M,Q\)，令
\[
  N=DS,\quad F=N/Q,\quad H=L^4Q/M,\quad R=A^{.002}.
\]
忽略一致的 \(o(1)\) 指数误差，有
\[
 \begin{array}{c|rrrrrrrr}
     &S&D&M&Q&N&F&H&R\\ \hline
  \text{下端}&.199&.348&.398&.537&.547&.004&.084&.002\\
  \text{上端}&.201&.401&.453&.543&.602&.065&.145&.002
 \end{array}
 \qquad D\ll M,\qquad MN\asymp_{\log} A.                              \tag{3}
\]
特别是 \(D^2 S\ll A\)，不要求 \(D^2 S\le A^{1-\epsilon}\)。\(\alpha_u\) 按 \(u=ds\) 的素数标签计数，重数有绝对上界，各素数均不整除 \(A\)。固定格内素数标签分离，允许 \(s\) 与另一枚素数相同。

用 [Maynard 第 3.4 节及第 18 节](https://arxiv.org/pdf/2006.06572#page=7) 的辅助同余。令 \(\mathcal P_q\) 为 \(R<r\le2R\) 中与 \(qA\) 互素的素数，\(\#\mathcal P_q\gg R/L\)。每个 \(q\) 插入对这些 \(r\) 的均匀平均，再将 \(u\) 按模 \(r\) 的单位类 \(i\) 分组。定义
\[
 B_{q,i;r}(m)=\sum_{u\equiv i\bmod r}\alpha_u\mathbf1_{mu\equiv A\bmod q},
 \qquad P_{q,i;r}=\frac1{\varphi(q)}
                  \sum_{\substack{u\equiv i\bmod r\\ (u,q)=1}}\alpha_u .
\]
在 \(m,q,r,i\) 上作 Cauchy。若原联合外权为 \(\lambda_{m,q}\)，其平方费用是
\(\sum_{m,q}|\lambda_{m,q}|^2\sum_{r\in\mathcal P_q}(r-1)/(\#\mathcal P_q)^2\ll MQ L^{O(1)}\)。
故仍只需证对任意固定 \(B>0\)，
\[
 \sum_{(q,A)=1}w(q/Q)\sum_{r\in\mathcal P_q}
 \sum_{i\bmod r}^{*}\sum_m\psi(m/M)
     |B_{q,i;r}(m)-\mathbf1_{(m,q)=1}P_{q,i;r}|^2
                       \ll_B \frac{M N^2}{Q}L^{-B}.                  \tag{4}
\]
\(w,\psi\) 与 277 相同。

* 周期均值中，合计 \(i\) 时各行减各自的均值。改减全部单位类的共同均值只会增大平方和。由 CRT 得到模 \(qr\) 的单位类方差。一个 \(qr\) 至多有 \(O(1)\) 种 \(r\)，且 \(QR/N\le A^{-.002+o(1)}\)。277 第 2 节的乘性大筛仍适用。诱导误差中的 \(t>1\) 现在至少为 \(A^{.134}\)，短列由至多三个素数区间组成，重数有界，只须在 \(s\) 上使用 Siegel–Walfisz。
* 双中心项的取均值误差用 \(P_{q,i;r}\ll N/(R\varphi(q))\)。混合项按 277 式 (4) 在 \(q\) 上补全，附加 \((q,r)=1\) 并入容斥。因 \(\log_A H\) 可略大于 .134，要核对 \((Ah,u)\)。这里 \(u\) 含 \(s\ge A^{.199}\)，其余素数 \(>A^{.134}\)；不必要求 \((h,u)=1\)。Weil 界多出的因子可在截断频率内合计，
\[
       \sum_{0<|h|\le H} (h,u)^{1/2}
              \ll H\sum_{j\mid u}j^{-1/2}\ll H A^{o(1)}.
\]
  同余 \(u'\equiv u\bmod r\) 使 \(u'\) 只有 \(O(N/R)\) 个。故合计仍是相对 \(A^{o(1)}\sqrt N/M\)。
* 两份 \(u\) 相同时，相对代价为 \(A^{o(1)}RQ/N\)。不同时写 \(c-ds=q f\ne0\)。因 \(r\nmid q\)，有 \(r\mid f\)。仍有 \((c,ds)=1\)，因 \(F\) 小于每枚左素数。

在非零差中保留 \(r\mid f,\ r\nmid A\)，将 \(r\nmid q\) 的限制撤去。新添的真项固定 \(c,m\) 后先按 \(q\mid A-cm\) 选 \(q\)，再按 \(r\mid q\) 选 \(r\)，\(ds\equiv c\bmod qr\) 至多有 \(O(1+N/(QR))\) 种。均值先取 \(c,q\) 再用相同计数。因此相对误差为 \(O(A^{o(1)}(Q/N+1/R))\)。这一步不能把 \(r\mid c-ds\) 误当成 \(r\mid f\) 来放宽。

按 277 第 3 节令 \(\xi=1/10000\)，去掉 \(\delta=(|f|,A^\infty)>A^\xi\)，对 \((A,q)=1\) 作容斥并去掉 \(t\mid(A,q),\ t>A^\xi\)。同一对 \(c,ds\) 和 \(q\) 的额外标签 \(r\mid f\) 至多 \(A^{o(1)}\) 个，故原估计不变。以上均在真项及均值上做。之后作 Poisson，写
\[
            f=\pm\delta g r,\qquad (g,A)=1,\quad
            g\asymp G,\qquad 1\le G\ll F/(\delta R).
\]
允许 \(r\mid g\)。

## 3. 把辅助素数放入第二次平方

用 277 式 (5)–(7) 的相位和分离，\(s\bmod\delta t\) 固定后将 \(c\equiv ds\bmod\delta t\) 留在外列，保留 \(c\equiv ds\bmod gr\) 在内列。这里 \(r\nmid A\) 确保 \((gr,\delta t)=1\)。分部求和在 \(s,h,r\) 三列同时进行。取归一化坐标
\[
      \frac{\pm(c-ds)}{\delta g RQ},\qquad h/H,\qquad r/R .
\]
在支撑上第一坐标有界，且 \(q/Q\) 是第一坐标除以第三坐标。三重混合变差仍为固定对数幂，子矩形的分离照 277 即可。此处 \(r\) 的素数条件与 \(r\nmid A\) 仅在内列。

第二次 Cauchy 后外列仍为 \(g,c,d\)，故要估的平方和是
\[
 \begin{split}
 \mathcal W_G=\sum_{\substack{g\asymp G\\ (g,A)=1}}
 \sum_{\substack{c,d\ge1\\ (c,gd)=1}}
 w_1(c/N)w_2(d/D)
 \left|\sum_{\substack{r\sim R,\ s\sim S\\ (rs,c)=1,\ ds\equiv c\bmod gr}}
  \alpha'_r\lambda_s \sum_{0<|h|\le H}\eta_h
       {\rm e}_c(A\delta g r h\,\overline{ds})\right|^2,
 \qquad \mathcal D_G=\frac{D^2 S^3}{G}.                               \tag{5}
 \end{split}
\]
三个内权均为 1 有界，\(r,s\) 为不整除 \(A\) 的素数。原来 \(r\) 小于 \(c\) 的每个素因子，故可保留 \((r,c)=1\)。

展开为 \(r,s,h\) 与 \(r',s',h'\) 两份。置
\[
 \ell=(r,r'),\quad u=r/\ell,\quad u'=r'/\ell,\quad
 B_0=g[r,r'],\quad z_1=uu'ss',\quad k=u h s'-u'h's.
\]
令 \(T=1\) 若 \(r=r'\)，否则 \(T=R\)。于是 \(u,u'\asymp T,\ B_0\asymp GRT,\ \sqrt{z_1}\asymp ST\)，每类有 \(O(RT)\) 个 \(r,r'\)。当 \((c,grr'ss')=1\) 时，两份条件相容当且仅当
\[
   s\equiv s'\bmod g\ell .
\]
相容时取 \(b_0\bmod B_0\) 为 \(\bar s\bmod gr\) 和 \(\bar s'\bmod gr'\) 的 CRT 解，则 \(d\equiv c b_0\bmod B_0\)。因为 \(s,s'>g,r,r'\)，所有逆元都存在。这一计算不要求 \((g,rr')=1\)。

若 \(k=0\)，由 \(s>2H,\ s>r,r'\) 得 \(s=s'\)，且 \(h=u'j,\ h'=u j\)。所以每个 \(r,r',s\) 有 \(O(H/T)\) 个频率对。数 \(d\) 时只需 \(O(D/(GRT))\) 个。该类对角的相对费用为
\[
 \ll \frac{(GRT) S\,N (D/(GRT)) H/T}{\mathcal D_G}
       =\frac{GH}{TS}\ll_{\log}\frac{D}{M R T}
       \le A^{-.002+o(1)} .                                          \tag{6}
\]
特别在 \(T=1\) 也得到 \(1/R\)，来自外列差商的缩短。

若 \(k\ne0\)，两份合并相位为 \({\rm e}_c(A\delta g\ell k\overline{dss'})\)。在 \(d\) 上补全，
\[
   \frac{D}{B_0 c}\sum_{j\in\mathbb Z}
       \widehat w_2(jD/(B_0 c))\,{\rm e}_{B_0}(jb_0)
                       S(A\delta k\overline{z_1},j;c),\quad (c,B_0z_1)=1 .
                                                                         \tag{7}
\]
这是因为换 \(d=B_0 y\bmod c\) 后，\(B_0=g\ell uu'\)，只约去 \(g\ell\)。两份辅助素数不等时，逆元中必须保留 \(rr'\)。

对 \(s\ne s'\)，\((g,r,r',s,s')\) 合计至多 \(A^{o(1)}RT S^2\) 个，因为 \(g\mid s-s'\)。若相等则至多 \(GRT S\) 个，省略绝对常数。零频 \(j=0\) 用 Ramanujan 和，同 277 相对费用至多 \(A^{o(1)} H^2/(DS)\)。其余 \(0<|j|\ll GRT S L^4\)。每一位置按 \(|k|\asymp K\ll K_0=16HTS\) 计，给定 \(h\) 至多有 \(O(1+K/(TS))\) 个 \(h'\)。不同 \(s\) 时，由 \(k\bmod s\) 可恢复 \(h\)，相同 \(s\) 时重数至多 \(2H\)。于是 277 式 (10) 仍适用，且 \(G S\sqrt H\ll S^2\)。

## 4. 谱参数与余量

对 \((c,B_0)=1\) 用容斥取 \(t_*\mid B_0,\ t_*\mid c\)，因 \((c,z_1)=1\) 只留 \((t_*,z_1)=1\)。二者均与 \(A\) 互素。在 277 式 (11) 中取
\[
 \begin{split}
    &q_*=z_1t_*,\qquad J_0\asymp |j|\ll_{\log}GRT S,
           \qquad K'=\delta K,\\
    &X=\frac{4\pi\sqrt{A\delta KJ_0}}{\sqrt{z_1}N}
        \asymp_{\log}
       \left(\frac{\delta GR}{F}\frac K{K_0}
                        \frac{J_0}{GRT S}\right)^{1/2}.
 \end{split}
\]
\(J_0/q_*\ll_{\log}F/(TS),\ K'/q_*\ll\delta H/(TS)\)，均有幂节省。\(K_0^{2\vartheta}/H\) 的指数至多 \((7/32)(.145+.002+.201)-.084=-.007875\)。所以适用 277 第 6 节的 Fourier 分离和低频吸收。由 (7) 的前因子，谱界外乘 \(D\sqrt{z_1}/B_0\asymp N/(GR)\)。合计两个 \(T\) 类，逐类有
\[
 \begin{split}
 \frac{|\mathcal W_{G,*,T}|}{\mathcal D_G}
 &\ll_\varepsilon A^{\vartheta+\varepsilon}
   \frac{RT S^2\,(N/(GR))\,H\sqrt{GRT S}}{D^2 S^3/G}
                  (F/(GR))^\vartheta\\
 &\ll_\varepsilon A^{\vartheta+\varepsilon}
           \frac{H R^{3/2}\sqrt{F S}}D .                             \tag{8}
 \end{split}
\]
写 \(\nu_d,\nu_s,\nu_q\) 为 \(D,S,Q\) 的指数。由 \(MN\asymp_{\log} A\)，(8) 的指数不计任意小幂至多
\[
       -1+7/64+(\nu_d+\nu_q)/2+2\nu_s+3(.002)/2
       \le -1+7/64+(.401+.543)/2+2(.201)+.003=-.013625 .
\]
结合 (6)，(5) 与其目标尺度的比值为 \(O(A^{-.002+o(1)})\)。第二次开平方后付 \(A^{2\xi}\) 仍有固定幂节省。这就给出 (4)。

**边界。** 三素数项的 \(d<m\) 以及五素数项的 \(p_3<p_4\) 是跨列条件。对前者，穿格意味着 \(|d-m|\ll d L^{-C_2}\)。固定 \(a,d\) 后至多有 \(O(1+d L^{-C_2})\) 种 \(m\)，且 \(ad^2\ll A\)，所以受影响的母整数至多 \(O(A^{.602+o(1)}+A L^{1-C_2})\)。后者由 [270 的素数近邻计数](270-the-common-modulus-and-the-right-prime.md) 处理。也可直接合计 \(p_3 p_4\mid n\) 且 \(|p_3-p_4|\ll p_3 L^{-C_2}\) 的整数，得到 \(O(A L^{1-C_2}+A^{1-.134})\)。其余边界照 277。\(p_4p_5\) 的门槛只涉及 \(d\)，可对 \(p_4,p_5\) 用物理格，穿界的 \(n\) 有除数处于门槛相对宽 \(O(L^{-C_2})\) 的区间，按调和和及约数矩支付。各列对数用分部求和。在中心内合回整个 \(e\) 窗用 270 式 (10)，得到 (1) 与开头所述推论。

对 274 式 (2) 中真正的素数 \(b\)，本篇把 \(\Sigma_3\) 缩为 \(p_3<A^{.348}\)，把 \(\Sigma_5\) 缩为 \(p_4p_5<A^{.348}\)。这些新余项的组合仍需逐偶数估计。

## 5. 复核

[复算程序](check_278.py) 由 `python -B collab/codex/check_278.py` 运行，覆盖 255 组方差比较、864 组同余相容性、46,200 个频率对和 732 个有限 Fourier 补全。相容的样本中有 222 组满足 \((g,rr')>1\)。在 \(D=M\) 一并计入的 32 组尺度中，(6)、(8) 的最坏指数分别为 \(-1/500,-23/1600\)。

[Lean 局部引理](AuxiliaryPrimeInSecondSquare.lean) 用锁定的 Lean 4.36.0 编译，10 条引理均通过。包括 (7) 的换元、(6) 与 (8) 的归一化和端点计算。公理输出只含 `propext`、`Classical.choice`、`Quot.sound`。没有把解析估计标为 Lean 已证。
