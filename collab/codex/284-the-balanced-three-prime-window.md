# 三枚左素数都在 \(4/15\) 附近的整窗

## 1. 逐偶数结论

令 \(A\) 为充分大的偶数，\(L=\log(2A)\)，\(U=\lfloor A^{1/16}\rfloor\)，\(I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\)。沿用 [280 式 (2)](280-removing-the-fifth-order-on-the-prime-window.md) 的条件。令 \(v=p_1p_2p_3,\ n=av\)，\(a,b,p_1,p_2,p_3\) 均为素数，固定以下三个闭窗
\[
     .199\le\log_A a\le.201,\qquad .479\le\log_A b\le.481,\qquad
                    .059\le\log_A e\le.061 .
\]
\(e\) 取全部整数，不加素因子限制。写 \(x=\log_A p_1,\ y=\log_A p_2,\ z=\log_A p_3\)。对每个固定 \(J_1>0\)，有
\[
 \boxed{\left|
 \sum_{\substack{av+bet=A,\ av\in I_A,\ v>U,\ t\ge1\\
           (av,A)=(b,A)=1,\ p_1<p_2<p_3<\sqrt v\\
           |x-4/15|,\, |y-4/15|,\, |z-4/15|\le .001\\
                        \text{上述素性及三个闭窗}}}
       (\log v)(\log b)\,\mu(e)\right|\ll_{J_1} A L^{-J_1}.}           \tag{1}
\]
事实上可把第三行换成
\[
                       .134<x<y<z<.283                               \tag{2}
\]
并对各素数附加任意独立子区间。\(b\) 还可换成原窗内的任意正整数，附加任意单列权 \(|\gamma_b|\le L^C\tau(b)^C\)，常数依赖于 \(C\)。在 [274](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 中 (1) 贡献的系数 2 不影响结论。证明 (1)–(2) 本身只用 [287 式 (12)](287-the-spectral-bound-for-the-balanced-difference.md) 的新谱估计及其 [283](283-voronoi-on-the-difference-of-two-frequencies.md)、[285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)、[286](286-averaging-over-one-prime-of-the-level.md) 的换层推导，以及标准二阶界，不必依赖旧的谱四阶矩引理或 GRH。

## 2. 两枚最小素数作内列

在 (2) 中取 \(s=p_1,\ d=p_2,\ m=a p_3,\ u=ds\)。先删去 \(av<A/L^{C_0}\)，成本为 \(O_{J_1}(AL^{-J_1})\)。这是因为每个 \(n\) 上的全体标签绝对值之和至多 \(L^{O_C(1)}(\tau(n)\tau(A-n))^{O_C(1)}\)，故可用 Cauchy 和固定阶约数矩。此后 \(v\ge A^{.799}/L^{C_0}\)，\(p_3^2<v\) 自动成立。

记 \(S,D,M,P,E\) 分别为 \(s,d,m,b,e\) 的二进尺度，\(N=DS,\ \nu=\log_A N\)。用 \(x,y\) 也表示相应尺度的指数，\(\pi=\log_A P,\ \epsilon_e=\log_A E\)。省略一致的 \(o(1)\) 指数误差，\(MN\asymp_{\log}A\)。由 \(x+y+z\in[.799-o(1),.801]\) 和 \(x\le y\le z\) 得
\[
 \begin{gathered}
     .516\le\nu\le.534,\qquad \nu-.283\le x\le\nu/2,\qquad
     .233\le x\le .267,\quad .258\le y\le .283,\\
     F=N/P,\qquad H=L^4 PE^2/M,\qquad
     .035\le\log_A F\le .055,\qquad .113\le\log_A H\le .137,\\
     .466\le\log_A M\le.484.
 \end{gathered}                                                       \tag{3}
\]
特别是 \(N>P\) 有固定幂余量。中心点 \(x=y=z=4/15\) 处，\(N\) 仍小于 \(PE\)，因此不直接固定完整的 \(be\)。把 \(b\) 和 \(m\) 放到第一次平方外，\(e\) 保留在里面。第二次平方后，两个短频率之差与一枚素数确定另一频率的余类。先利用这个余类作变换，才可对层中的另一枚素数求和。

取 \(l\) 表示 \(b\) 在第一次 Cauchy 后被放宽的整数。令 \(\alpha_u\) 为两个不整除 \(A\) 的素数子区间相乘的标签计数，两区间位置分开，故重数为 1。取任意 \(|\lambda_e|\le1\) 支于 \(e\sim E,\ (e,A)=1\)。设
\[
 D_q(n)=\mathbf1_{n\equiv A\bmod q}-\frac{\mathbf1_{(n,q)=1}}{\varphi(q)}.
\]
用 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的非负紧支光滑大权 \(w,\psi\) 覆盖 \(l,m\) 块，取 Fourier 衰减 \(O(\exp(-c\sqrt{|\xi|}))\)。对每个固定 \(B_1>0\) 我们证明
\[
   V=\sum_{(l,A)=1}w(l/P)\sum_m\psi(m/M)
       \left|\sum_{u,e}\alpha_u\lambda_e D_{le}(mu)\right|^2
             \ll_{B_1}\frac{MN^2}{P} L^{-B_1}.                         \tag{4}
\]

## 3. 第一次平方的各项

用 [281 第 2–3 节](281-a-left-prime-in-a-single-residue-class.md) 的展开。这里写出适用性以及需要保留的光滑性。取 \(\delta=(e_1,e_2),\ r_i=e_i/\delta\)，则 \((u_i,e_j)=1\)，但不能假定 \((u_i,l)=1\)。以 \(q_i=le_i,\ j_0=(q_1,q_2)=l\delta\) 记。若 \((u_i,l)>1\) 则该列的真项与中心都为零。否则一个完整周期内有
\[
 \frac{1}{[q_1,q_2]}\sum_{m\bmod [q_1,q_2]} D_{q_1}(mu_1)D_{q_2}(mu_2)
 =\frac{\mathbf1_{u_1\equiv u_2\bmod j_0}-1/\varphi(j_0)}
        {[q_1,q_2]} .
\]
真乘积在相容时有一个解。两个混合项各自的未除周期和、双中心的未除周期和皆为 \(1/\varphi(j_0)\)，由单位类向模 \(j_0\) 的约化得到。这里允许 \(l,e_1,e_2\) 相互含有相同素因子。

* 对 \(\delta\le L^{C_1}\)，完整周期项是模 \(l\delta\) 的单位类方差乘 \(M\int\psi/[le_1,le_2]\) 与两份权。对 \(e_1,e_2\) 求和时同一公因子的倒数最小公倍数之和为 \(O(1/(l\delta))\)。因 \(P L^{C_1}/N\le A^{-.035+o(1)}\)，用 277 第 2 节的本原特征大筛与 Siegel–Walfisz 即得任意负对数幂。诱导误差中任一非平凡短列除数至少为 \(A^{.233-o(1)}\)。
* \(\delta>L^{C_1}\) 的真乘积和对应的周期分别至多为目标 \(MN^2/P\) 乘 \(L^{O(1)}(P/N+L^{-C_1})\)。真项按 \(l,\delta\mid A-mu_1\) 取除数，第二份 \(u_2\equiv u_1\bmod l\delta\) 至多 \(O(1+N/(P L^{C_1}))\) 种。两份除数权先用 \(2ab\le a^2+b^2\) 并对称计数，固定阶移位矩支付对数幂。因 \(u_i>1,\ (u_i,A)=1\)，差 \(A-mu_i\) 不会为零。周期中直接数 \(O(N+N^2/(l\delta))\) 对。\(u_1=u_2\) 的真乘积和对应周期同理只费 \(MN L^{O(1)}\)。
* 双中心的取均值误差至多 \(A^{o(1)}N^2/P\)。混合项减其周期用 281 式 (4)，先在 \(m\) 上 Poisson，再对 \(l\) 在模 \(u_1 t_0\) 下补全，其中 \(t_0\mid e_2,\ (t_0,le_1)=1\)。有 \(P<u_1 t_0\)，且 \((A,u_1t_0)=1\)。Weil 界所带的 \((h,u_1t_0)^{1/2}\) 在 \(0<|h|\le L^4 t_0 PE/M\) 上的平均至多 \(A^{o(1)}\)。总相对费用至多
\[
            A^{o(1)} E\sqrt{NE}/M\le A^{.061+(.534+.061)/2-.466+o(1)}
                            = A^{-.1075+o(1)} .
\]
  上面两项均对全部 \(\delta\) 做。小公因子的完整周期是四项合并后的方差，大公因子的完整周期也由同一单位类方差及同余对数控制。取 \(C_1\) 足够大。

对余下真乘积减周期，写 \(c_0=u_1,\ ds=u_2\)，有
\[
 c_0-ds=l\delta f\ne0,\quad |f|\ll F/\delta,\quad
                  (ds r_1,c_0 r_2)=1 .
\]
因为共同左素因子与 \(l\delta\) 互素且大于 \(|f|\)，所以 \((c_0,ds)=1\)。反向差式及此互素性保证单位条件。和 281 一样，展开 \((l,A)=1\) 的容斥，在真计数和均值上删去 \(t\mid(l,A),\ t>A^{.0001}\)，相对费用为 \(A^{-.0001+o(1)}\)。这里及以下 \(t\) 是容斥除数，(1) 的正整数商已由同余处理。真项有 \(t\mid m\)，按除数取 \(l,e_1,\delta\)，再取 \(O(N/P)\) 种 \(u_2\) 和除数 \(e_2\)。均值有 \(O(P/t)\) 个 \(l\)。这一步在对频率取绝对值之前完成。其余固定 \(t,\delta\)，仍要求 \(l\delta\mid c_0-ds\)。即使放宽后 \(l\) 与 \(A\) 有公因子，两个真格点仍相容。

记 \(\mathcal L=l\delta r_1r_2\)，在 \(m\) 上 Poisson 的非零频相位是
\[
       {\rm e}(Ah/(c_0\mathcal L))\,
                     {\rm e}_{c_0r_2}(Af h\,\overline{ds r_1}).        \tag{5}
\]
例如取 \(i\,ds r_1\equiv1\bmod c_0r_2\)，则 \(m_0=A(1+l\delta f r_1 i)/c_0\) 是整数，且 \(c_0 m_0\equiv A\bmod le_1,\ ds m_0\equiv A\bmod le_2\)，(5) 即 \({\rm e}(hm_0/\mathcal L)\)。取出 \(M/(PE^2)\)，目标变成 \(N^2 E^2\) 乘一个节省因子。

## 4. 频率方向保持光滑

固定符号及 \(|f|\sim G\)，\(1\le G\ll F/\delta\)。给定 \(c_0,d,r_1,r_2,f\)，原 \(l=(c_0-ds)/(\delta f)\) 随 \(s\) 仿射变化。它为 \(t\) 的整数倍正好要求
\[
                 s\equiv c_0\bar d\bmod\delta |f|t,                   \tag{6}
\]
其中 \(d\) 是大于模数的素数。这里不能沿用把 \(\eta_h\) 当任意有界权的最后一步。取固定光滑帽 \(\chi_0\)，在 \([-1,1]\) 上为 1，支于 \([-2,2]\)，乘 \(\chi_0(h/H)\) 只产生 \(O(A^{-10})\) 尾项。在 (5) 中把实相位及光滑因子合成
\[
 w(l/P)\,\frac{PE^2}{\mathcal L}
    \widehat\psi(y_0 H M/\mathcal L)\,
                       {\rm e}(A y_0 H/(c_0\mathcal L)),\qquad y_0=h/H .
\]
在 \(l/P,y_0\) 的固定紧区间内，按 (3)、\(\delta\le L^{C_1}\) 与 \(MN\asymp_{\log}A\)，各固定阶导数均至多为对数幂。对 \(y_0\) 先乘在 \([-2,2]\) 为 1 的稍大光滑帽，作固定周期 Fourier 展开。第 \(j\) 个系数在 \(s\) 上的上界和总变差为 \(O_D(L^{C_D}(1+|j|)^{-D})\)，因为 \(l/P\) 关于 \(s\) 单调。对该系数用 \(s\) 上的分部求和和 [277 第 3 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的有限 Fourier 分离。于是只须处理固定的 \(|\lambda_s'|\le1\) 和光滑 \(\eta(h/H)=\chi_0(h/H){\rm e}(j h/(C'_{\rm per}H))\)，其中 \(C'_{\rm per}\) 为固定周期。所需有限阶导数的 \((1+|j|)\) 幂损失可由足够大的 \(D\) 支付。这也可以按每一 Fourier 模式先除去对应的导数上界再应用 287。

作第二次 Cauchy。置 \(C'=NE/\delta,\ D'=DE/\delta,\ c=c_0r_2,\ d'=d r_1\)。外列数至多 \(O(G C'D')\)。先用模 \(\delta |f| t\) 的所有余类平方和覆盖 (6) 指定的一个余类的平方，再合并 \(c,d'\) 并放宽为非负光滑大权。这样消去了 \(c_0,d\) 的拆分对余类的影响。每个位置的分解数至多 \(A^{o(1)}\)。负 \(f\) 可取共轭，下文只写正号。所得
\[
 \begin{split}
 \mathcal W_G={}&
   \sum_{f\sim G}\sum_{(c,d')=1} w_1(c/C')w_2(d'/D')
   \sum_{i\bmod\delta f t}
      \left|\sum_{\substack{s\sim S,\ (s,c)=1\\s\equiv i\bmod\delta f t}}
         \lambda'_s \sum_{h\ne0}\eta(h/H)\,
                   {\rm e}_c(A f h\overline{d's})\right|^2,\\
 \mathcal D_G={}&\frac{(C')^4}{G C'D'}=\frac{(D')^2 S^3}{G}.          \tag{7}
 \end{split}
\]
\(s\) 仍为不整除 \(A\) 的素数。要证 \(\mathcal W_G/\mathcal D_G\) 有固定幂节省即可，因为 \(C'\asymp_{\log}NE\)。

## 5. 对角、相同素数和不同素数

展开 (7)，有 \(s\equiv s'\bmod\delta ft\)。写 \(q=ss',\ k=hs'-h's\)。

**零差值。** 因 \(H\) 比 \(S\) 小固定幂，\(k=0\) 强迫 \(s=s', h=h'\)。相对费用至多
\[
      G^2 H/S\ll_{\log} F^2 H/S .
\]
指数至多
\[
    3\nu-\pi+2\epsilon_e-1-x
          \le 2(.534)-.479+2(.061)-1+.283=-.006 .                    \tag{8}
\]

**补全。** 若 \(k\ne0\)，在 \(d'\) 上补全给出
\[
       \frac{D'}c\sum_{j\in\mathbb Z}
        \widehat w_2(jD'/c)\,S(A f k\bar q,j;c),\qquad (q,c)=1 .
\]
不同素数时 \((f,s,s')\) 位置数至多 \(S^2 A^{o(1)}\)，相同素数时至多 \(O(GS)\)。由 Ramanujan 和与 \(\sum_{c\asymp C'}(Afk,c)/c\le A^{o(1)}\)，零频相对费用至多 \(A^{o(1)}G H^2/(D'S)\)，指数至多 \(.055+2(.137)-.516-.059=-.246\)。

其余 \(0<|j|\ll S L^4\)，按符号及 \(|j|\asymp J,\ |k|\asymp K\ll K_0=C_0' H S\) 分块。两列都用光滑分割，负 \(k\) 可同时变号。写 \(B=A f\)，则
\[
 X=\frac{4\pi\sqrt{B K J}}{\sqrt q\,C'}
      \asymp_{\log}
       \left(\frac G F\frac K{K_0}\frac J S\right)^{1/2}.              \tag{9}
\]
确实 \(A H\asymp_{\log}PE^2 N\) 且 \(C'\asymp_{\log}NE\)。对 \(j/J,|k|/K\) 作 277 第 6 节的光滑 Fourier 分离。此时 \(c/C'\) 是两个归一化频率乘积的平方根除以 Bessel 自变量与 \(X\) 的比值。给 \(j/J,|k|/K\) 各留一层光滑帽使 287 式 (1) 的 \(W,\chi\) 保持光滑，模式和导数照第 4 节绝对求和。谱界外的归一化前因子为 \(D'\sqrt q\asymp D'S\)。下文合计小频率用
\[
           (7/32)(.137+.267)-.113=-.024625<0,
               \qquad F H/S\le A^{.055+.137-.233+o(1)}\ll1 .
\]

**相同素数而差值非零。** 此处 \(q=s^2\)，直接用 277 式 (11)，固定指标为 \(A\)，把 \(f|k|\) 放在变动的列，其长度 \(\ll F H S\ll q\)。相同 \(k\) 重数至多 \(O(H)\)，故按 277 式 (10) 有二范数 \(\ll H^{3/2}\sqrt{1/H+K/K_0}\)。用 (9) 吸收小 \(K,J\) 后，这部分的比值至多
\[
 A^{\vartheta+o(1)}
    \frac{G S (D'S) \sqrt S\,H^{3/2}}{(D')^2 S^3/G}(F/G)^\vartheta
   \ll A^{o(1)}
       \frac{F H\sqrt S}{DE}
        \left(A^\vartheta\frac{F\sqrt H}S\right).
\]
括号中指数至多 \(\vartheta+y-\pi+.137/2\le 7/64+.283-.479+.0685=-.018125\)。

**不同素数。** 现在 \(f\mid s-s'\) 且 \(s,s'\) 不整除 \(A\)。余类条件有更强的 \(\delta ft\mid s-s'\)，可直接在 287 的集合 \(\mathcal P\) 中保留。\(R=S/H\) 满足 \(S^{1/3}\lesssim R\lesssim S^{3/5}\)，因为 \(.137<2(.233)/3,\ .113>2(.267)/5\)。应用 [287 式 (12)](287-the-spectral-bound-for-the-balanced-difference.md)，令
\[
  \mathfrak L=\left(1+\frac{\sqrt{A F}}{S^2}\right)^{1/2},\qquad
  \mathfrak B(G)=\left(1+S^{1/4}(G/H)^{1-2\vartheta}\right)^{1/2}.
\]
则
\[
 \begin{split}
 \frac{|\mathcal W_{G,*}^{\ne}|}{\mathcal D_G}
 &\ll A^{o(1)}\frac{ S^2(D'S)\sqrt S\,H}{(D')^2S^3/G}
             (F/G)^\vartheta\mathfrak L\mathfrak B(G)\\
 &\ll A^{o(1)}\frac{D E S^{5/2}}{A}\mathfrak L\mathfrak B(F).
 \end{split}                                                         \tag{10}
\]
第二行用了 \(G\ll F,\ \vartheta<1\) 及 \(F H\sqrt S/(DE)\asymp_{\log} D E S^{5/2}/A\)。这里 \(\mathfrak B\) 是按 [283 式 (8)](283-voronoi-on-the-difference-of-two-frequencies.md) 的实际对偶长度所付的费用，不能丢掉。初稿误把 \(s q/Y\) 当作 \(q/Y\)。更正后式 (10) 用 [286 式 (1)](286-averaging-over-one-prime-of-the-level.md) 在第二枚素数上先作层平均。

相对指数不计任意小幂时为
\[
  -1+\epsilon_e+\nu+\tfrac32 x+
       \max(0,\tfrac14+\tfrac14(\nu-\pi)-x)
       +\tfrac12\max(0,\tfrac14 x+\tfrac{25}{32}(1-2\pi-2\epsilon_e)).
\]
因 \(\log_A(F/H)=1-2\pi-2\epsilon_e+o(1)\)，最后括号中的 \(\epsilon_e\) 必须和前项取同一端点。展开后四条仿射式中 \(\epsilon_e\) 的系数为 1 或 \(7/32\)，\(x\) 的系数至少为 \(1/2\)，故上界都可取 \(\epsilon_e=.061,\ x=.267,\ \nu=.534,\ \pi=.479\)。这里是分支分别取上界，不要求这四个尺度在整数行中同时取等。先不取 \(\mathfrak B\) 的附加项，分别取 \(\mathfrak L\) 的两个分支，得到
\[
  -1+.061+.534+1.5(.267)=-.0045,\qquad
  -1+.061+.534+.5(.267)+.25+.25(.055)=-.00775 .
\]
另两条分别增加 \(\tfrac12(.267/4-(25/32)(.080))=.002125\)，得到 \(-.002375,-.005625\)。于是 (7) 的相对费用至多 \(A^{-.002375+o(1)}\)，足够第二次开平方并合计所有剩余除数、分解标签和二进块。上一步删去的 \(t>A^{.0001}\) 的费用在此开平方之前已单独估计。合回完整周期、混合和双中心即得 (4)。这些幂指数只记录各步余量，(4) 的完整周期用的是任意对数精度。

## 6. 恢复闭窗及未解部分

在 \(a,p_i\) 上取相对宽 \(L^{-C_2}\) 的物理格，只留严格满足次序、\(n\in I_A\) 与 \(n\ge A/L^{C_0}\) 的整格。穿 \(n\) 端点的行在 \(O(A L^{-C_2})\) 长的区间里。相邻素数的次序穿格时，有两个素因子 \(p,p'\) 满足 \(|p-p'|\ll p L^{-C_2}\)，合计 \(pp'\mid n\) 的整数个数至多 \(O(A L^{1-C_2}+A^{1-.134})\)，由先对 \(p'\) 数整数再对 \(p\) 作调和求和得到。用固定阶约数矩支付所有穿格费用。这里的计数按母整数合并，不乘总格数。只涉及一枚素数的硬端点直接截断。

在每个整格内拆 \(\log v=\log p_1+\log p_2+\log p_3\)，前两项分别在相应素数子区间上作分部求和，后一项由 \(m\) 的标签携带。因 \(n\in I_A\) 保证 \(A-n>0\)，原 \(t\) 的存在由同余恰好刻画。\((n,A)=1\) 强迫 \((be,A)=1\)。按 \(m,b,e\) 二进切块，取 \(\lambda_e=\mu(e)\mathbf1_{(e,A)=1}\)。用 (4) 在 \(m,b\) 上作 Cauchy，误差至多 \(L^{O_C(1)}\sqrt{MPV}\)。因 \(MN\asymp_{\log} A\)，先固定格数的对数幂，再取 \(B_1\) 充分大即可合计误差。

单位中心为 \(\mathbf1_{(n,be)=1}/\varphi(be)\)。固定 \(n,b\)，若 \((n,b)>1\) 则为零，否则合并所有 \(e\) 块后，由 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md) 有
\[
 \sum_{\substack{A^{.059}\le e\le A^{.061}\\ (e,An)=1}}
             \mu(e)\frac{\varphi(b)}{\varphi(be)}
                     \ll_{B_2}L^{-B_2}\qquad(B_2>0).
\]
另有 \(\sum_{b\le A}\tau(b)^C/\varphi(b)\ll L^{O_C(1)}\)。所以中心也有任意对数节省。原来的 \(e\) 窗没有按素因子拆去任何部分。这就证明了 (1) 和 (2)。

若把均衡窗的三枚素数改作有标签、无次序的独立求和，互异部分是 (1) 的六倍。有重复时 \(p^2\mid n\) 且 \(p>A^{.265}\)，这样的母整数至多 \(\sum_{p>A^{.265}}A/p^2\ll A^{.735}\)，按上述约数矩估计也有任意对数节省。

作为推论，在 [282 式 (2)](282-the-remaining-three-prime-windows.md) 中只须保留 \(z>.316\) 的真素数 \(b\) 行，即
\[
 \begin{gathered}
   T(R_+)-T(R_-)=2\Sigma_3(\mathcal R,\ z>.316)+O_{J_1}(AL^{-J_1}),\\
   .256<y<z<.344,\quad z>.316,\quad x,y\notin[.283,.316],\\
   y+z\in(.572,.586)\cup(.590,.606)\cup(.652,.667).
 \end{gathered}                                                       \tag{11}
\]
这里 \(\mathcal R\) 保留 282 的所有原始条件。由 \(y>.256\) 及 \(z>.316\) 得 \(y+z>.572\)，由 \(x>.134\) 及 \(v<A^{.801}\) 得上端严格小于 .667。(11) 依赖 282 的上游谱四阶矩步骤，(1) 本身不依赖这些步骤。这里只给出 (11) 的等式，没有用 (1) 宣称剩余三段已有估计。

## 7. 局部核验

[复算程序](check_284.py) 对 (1) 和 (2) 分别枚举闭包的 6 个顶点，并各自与 \(b,e\) 的端点组成 24 组。四个仿射上界依次是 \(-9/2000,-31/4000,-19/8000,-9/1600\)。另核了 720 个完整周期、3,294 个 (5) 的同余相位，其中 2,775 个有 \((l,A)>1\)，以及 3,640 个小整数模型中真项、中心与差项的重组。小整数模型只检验权与同余的等式。

[局部 Lean](BalancedThreePrimes.lean) 的 14 条引理覆盖 (5) 的整数恒等式、指数窗、各类误差和 (10) 的最大值。第 283–287 篇的 59 条局部引理均在锁定的 Lean 4.36.0 与 Mathlib 上编译通过，逐条打印的公理仅涉及 `propext`、`Classical.choice`、`Quot.sound`。谱公式、各次换序与估计、(1) 的全称渐近结论仍是书面证明。
