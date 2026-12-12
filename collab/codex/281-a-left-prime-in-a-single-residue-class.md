# 第二次平方时保留一枚左素数的余类

## 1. 又一段完整的 \(e\) 窗

在 [280 式 (2)](280-removing-the-fifth-order-on-the-prime-window.md) 的真素数 \(b\) 余项中，记
\[
      \mathcal E=\{\exists i\in\{1,2,3\}:
                         A^{.283}\le p_i\le A^{.316}\}.
\]
对每个充分大的偶数 \(A\) 和任意固定 \(J>0\)，
\[
           \boxed{\Sigma_3(p_3<A^{.348},\ \mathcal E)\ll_J AL^{-J}.}   \tag{1}
\]
同一结论允许 \(b\) 为指数在 \([.479,.481]\) 的整数，带任意固定对数幂及约数幂以内的单列权，允许每个左素数取本身的子区间。仍用 \(a,e\) 的 \([.199,.201],[.059,.061]\) 两个完整窗。证明使用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的二阶谱大筛。

选下标最小的合格 \(p_i=d\)，置 \(s=a,\ u=ds,\ m=v/d\)，记各自尺度为 \(D,S,N=DS,M\)，用 \(P,E\) 表示 \(b,e\) 的尺度。照 277 限 \(MN\asymp_{\log} A\)，\(b\) 换成外层的 \(l\)。端点容许一致的 \(o(1)\)。有
\[
\begin{array}{c|rrrrrrrr}
        &D&S&N&M&P&E&F=N/P&H=L^4 PE^2/M\\ \hline
 \text{下端}&.283&.199&.482&.483&.479&.059&.001&.079\\
 \text{上端}&.316&.201&.517&.518&.481&.061&.038&.120
\end{array}                                                         \tag{2}
\]
\(N<PE\)，故 277 第一次平方固定整个 \(be\) 的做法在这里不能给出同样的估计。

## 2. 部分共用模数与混合项

令 \(D_q(t)=\mathbf1_{t\equiv A\bmod q}-\mathbf1_{(t,q)=1}/\varphi(q)\)，\(\alpha_u\) 为这两枚不整除 \(A\) 的素数区间乘积指标，\(\lambda_e\) 支于 \((e,A)=1\) 且绝对值至多 1。用与 277 相同的非负光滑大权。我们证明对任意 \(B>0\)
\[
 V=\sum_{(l,A)=1}w(l/P)\sum_m\psi(m/M)
     \left|\sum_{u,e}\alpha_u\lambda_e D_{le}(mu)\right|^2
                    \ll_B \frac{MN^2}{P} L^{-B}.                     \tag{3}
\]
设 \(\delta=(e_1,e_2)\)。因为 \(e_i\) 小于每枚左短素数，\((u_i,e_j)=1\)。\(l\) 可能含 \(s\) 或 \(d\) 的素因子，须以单位类处理。

完整周期的计算同 [270 式 (5)](270-the-common-modulus-and-the-right-prime.md)。令 \(j=l\delta\)，对固定 \(l,e_1,e_2\) 为模 \(j\) 的单位类方差乘 \(M\int\psi/[le_1,le_2]\)，再乘两份权。对 \(\delta\le L^{C_1}\) 用 \(\sum_{(e_1,e_2)=\delta}1/[le_1,le_2]\ll1/(l\delta)\) 和 277 的本原导子论证，因 \(P L^{C_1}/N\) 有幂节省。大 \(\delta\) 的完整周期及其真乘积按 [272 式 (2) 之后的计数](272-short-primes-and-pairs-in-the-odd-remainder.md) 处理。具体地，真项对 \(x_i=|A-u_i m|\ne0\) 用 \(\tau(x_1)\tau(x_2)\le(\tau(x_1)^2+\tau(x_2)^2)/2\)。第一项固定 \(u_1,m\) 按除数取 \(l,\delta\)，再有 \(O(1+N/(P L^{C_1}))\) 个 \(u_2\equiv u_1\bmod l\delta\)，另一项对称。固定阶移位约数矩只费对数幂。周期按 \(O(N+N^2/(l\delta))\) 个同余对计。两类费用相对目标至多 \(L^{O(1)}(P/N+L^{-C_1})\)，可取 \(C_1\) 足够大。双中心的取均值误差由容斥为 \(O(A^{o(1)}N^2/P)\)。

**混合项。** 由于 \(PE>M\)，仍要像 277 一样对光滑的 \(l\) 作补全。以第一列是真同余为例。在
\(m u_1\equiv A\bmod le_1\) 下，\((m,l)=1\)，另一中心的 \((m,le_2)=1\) 可用
\(\sum_{t\mid(e_2,m)}\mu(t)\) 展开，只留 \((t,le_1)=1\)。令 \(m=t m'\)，Poisson 的零频给该项的完整周期，非零频有
\[
 \frac{M}{t l e_1\varphi(le_2)}\,w(l/P)
 \widehat\psi\!\left(\frac{hM}{t l e_1}\right)
 {\rm e}\!\left(\frac{Ah}{u_1 t l e_1}\right)
 {\rm e}_{u_1t}(-Ah\overline{l e_1}),
       \qquad 0<|h|\le H_t= L^4 t PE/M .                             \tag{4}
\]
此处 \(e_1\) 与 \(u_1t\) 互素。保留 \((l,u_1t)=1\)，展开 \((l,Au_2)=1\) 和
\[
        \frac{le_2}{\varphi(le_2)}
         =\frac{e_2}{\varphi(e_2)}
           \sum_{j\mid l,\ (j,e_2)=1}\frac{\mu^2(j)}{\varphi(j)} .
\]
和 277 式 (4) 相同，提出 \(M/(tP^2E^2)\) 后，剩余光滑权的总变差只费对数幂。各倍数列长度 \(O(P)<u_1t\)。对 \(l\) 补全用 Weil 界，代价 \(\ll A^{o(1)}(Nt)^{1/2}(u_1t,h)^{1/2}\)，其中 \(A\) 与 \(u_1t\) 互素。频率求和用 \(\sum_{0<|h|\le H_t}(u_1t,h)^{1/2}\le A^{o(1)}H_t\)。\(t\) 为 \(e_2\) 的除数。故 (4) 总费用相对 \(MN^2/P\) 至多
\[
       A^{o(1)}\frac{E\sqrt{NE}}M
          \le A^{.061+(.517+.061)/2-.483+o(1)}=A^{-.133+o(1)} .
\]

## 3. 一个指定的余类

真乘积减周期部分，去掉 \(u_1=u_2\) 的总费用为 \(O(MN L^{O(1)})\)，同 272。其余写
\[
 c_0=u_1,\quad u_2=ds,\quad c_0-ds=l\delta f\ne0,\quad
 e_i=\delta r_i,\qquad \mathcal L=l\delta r_1 r_2.
\]
有 \(|f|\ll F/\delta\)，故 \((c_0,ds)=1\)，因为共同素因子与 \(l\delta\) 互素且大于 \(|f|\)。反向 \((c_0,ds)=1\) 与差式使两份左标签都与 \(l\) 互素。由 \(r_i\) 的大小，全部相位的单位条件正好是
\[
                         (ds r_1,c_0 r_2)=1 .                         \tag{5}
\]
\((l,A)=1\) 用 \(\sum_{t\mid(l,A)}\mu(t)\) 展开。先在真计数与真均值上删去 \(t>A^\xi,\ \xi=.0001\)。真计数有 \(t\mid m\)，固定 \(m,c_0\) 按除数取 \(l,e_1,\delta\)，再有 \(O(N/P)\) 个 \(u_2\)，按除数取 \(e_2\)。均值中用 \(O(P/t)\) 个 \(l\)，\(\delta\le L^{C_1}\) 及 \(O(N^2/P)\) 个左标签对。因此有相对 \(O(A^{-\xi+o(1)})\) 的节省。展开后 \(l\) 可与 \(A\) 不互素，在已保留的 \(l\delta\mid c_0-ds\) 子集内，两个格点仍然相容。

固定剩余的 \(t,\delta\)。由 270 式 (6) 的直接 CRT 计算，格点在 \(m\) 上 Poisson 后的非零频相位为
\[
       {\rm e}(Ah/(c_0\mathcal L))\,
              {\rm e}_{c_0r_2}(A f h\,\overline{ds r_1}),
                  \qquad 0<|h|\le H .
\]
提出 \(M/(PE^2)\)，故需将所余的和压到 \(N^2 E^2\) 乘节省因子。写 \(|f|\asymp G\ll F/\delta\) 并固定符号。对固定 \(c_0,d,r_1,r_2,f\)，\(l=(c_0-ds)/(\delta f)\) 只随 \(s\) 仿射变化。\(l\) 为 \(t\) 的整数倍恰要求
\[
                  s\equiv c_0\bar d\bmod \delta |f|t,                \tag{6}
\]
其中 \(d\) 是超过整个模数的素数。按 277 第 3 节对 \(s,h\) 作分部求和及有限 Fourier 分离，代价为对数幂。特别是去掉光滑权后，(6) 仍是一个确定的余类。

## 4. 上界取所有余类的平方和

置 \(D'=DE/\delta,\ C'=NE/\delta=D'S\)。Cauchy 的外列数至多 \(O(G C'D')\)。合并 \(c=c_0r_2,\ d'=dr_1\)，每个位置至多有 \(A^{o(1)}\) 个分解。**先用全部余类平方和控制指定余类的平方，再放宽两列**。这一步使 (6) 右端不再依赖 \(c,d'\) 的分解。只须估计
\[
\begin{split}
 \mathcal W_G={}&\sum_{f\asymp G}\sum_{(c,d')=1}
 w_1(c/C')w_2(d'/D')
 \sum_{j\bmod\delta f t}
 \left|\sum_{\substack{s\sim S,\ (s,c)=1\\s\equiv j\bmod\delta f t}}
        \lambda'_s\sum_{0<|h|\le H}\eta_h\,
             {\rm e}_c(A f h\,\overline{d's})\right|^2,\\
 \mathcal D_G={}&\frac{(C')^4}{G C'D'}=\frac{(D')^2 S^3}{G}.          \tag{7}
\end{split}
\]
负 \(f\) 用共轭，\(\lambda'_s,\eta_h\) 为 1 有界权，\(s\) 仍为原素数且不整除 \(A\)。此处只需获得相对 \(\mathcal D_G\) 的固定幂节省，因 \(C'\asymp_{\log}NE\)。

展开 (7)，仍有 \(s\equiv s'\bmod\delta f t\)，令 \(z_1=ss'\)，\(k=hs'-h's\)。\(k=0\) 只发生在 \(s=s',h=h'\)，其费用相对 \(\mathcal D_G\) 为
\[
       \ll G^2H/S\le A^{2(.038)+.120-.199+o(1)}
                          =A^{-.003+o(1)} .                           \tag{8}
\]
与 277 式 (8) 相比多一次 \(G\)。对 \(k\ne0\)，若 \(s\ne s'\)，因 \(f\mid s'-s\)，总位置 \((f,s,s')\) 至多 \(S^2 A^{o(1)}\)。若 \(s=s'\) 则只有 \(O(GS)\) 个位置。各位置按 \(|k|\asymp K\ll K_0=8HS\) 切分，用 277 式 (10) 归并到频率 \(f|k|\)，相等时多出的 \(\sqrt H\) 由 \(G\sqrt H/S\ll1\) 支付。

在 \(d'\) 上补全给
\[
        \frac{D'}c\sum_{j'\in\mathbb Z}
        \widehat w_2(j'D'/c)\ S(A f k\,\overline{z_1},j';c),
                          \qquad (c,z_1)=1.
\]
没有对 \(f\) 或 \(c\) 另加互素条件。零频相对费用为 \(\ll A^{o(1)}G H^2/(D'S)\)。其余用 277 式 (11)，\(r=z_1,\ t_*=1,\ q_*=z_1,\ J_0\asymp|j'|\ll_{\log}S,\ K'=fK\ll GHS\)。因为 \(GH/S\ll A^{-.041+o(1)}\)，\(K'\ll q_*\)。变换尺度
\[
       X=\frac{4\pi\sqrt{A f K J_0}}{\sqrt{z_1}C'}
            \asymp_{\log}
           \left(\frac{G}{F}\frac K{K_0}\frac{J_0}{S}\right)^{1/2}.
\]
\(K_0^{7/32}/H\ll A^{(7/32)(.120+.201)-.079+o(1)}\ll1\)。同 277 第 6 节分离光滑权并处理小频率，谱前因子为 \(D'\sqrt{z_1}\asymp D'S\)。全部非零项的比值为
\[
 \begin{split}
 \frac{|\mathcal W_{G,*}|}{\mathcal D_G}
 &\ll_\varepsilon A^{\vartheta+\varepsilon}
        \frac{S^2(D'S)\sqrt S\,H}{(D')^2 S^3/G}\,(F/G)^\vartheta\\
 &\ll_\varepsilon A^{\vartheta+2\varepsilon}
                      \frac{FH\sqrt S}{DE}
    \ll_\varepsilon A^{\vartheta-1+3\varepsilon} D E S^{5/2},
       \qquad \vartheta=7/64.                                       \tag{9}
 \end{split}
\]
最坏指数未计任意小幂时为 \(7/64-1+.316+.061+2.5(.201)=-.011125\)。
(8)–(9) 足以控制 (7)。所有 \(\delta,t\)、外列分解及二进切分只损 \(A^{o(1)}\)，故真项减去周期均值的非零部分有幂节省。合并各项即得 (3)。

对 (1) 的原和，先删去 \(av<A/L^{C_0}\)。三素数的 \(p_3<\sqrt v\) 在此范围 \(p_3<A^{.348}\) 自动成立，因 \(v\ge A^{.799}/L^{C_0}\)。选取下标只需独立区间，素数次序及母区间端点按 277–278 分格。每格用 (3) 在 \(l,m\) 上 Cauchy，合回 \(e\) 的各二进块后用 270 式 (10) 对带符号的中心求和。恢复区间即得 (1)。

因此在 280 式 (2) 中可增加限制
\[
         \log_A p_i\notin[.283,.316]\qquad (1\le i\le3).
\]
这一步不处理三枚指数均接近 \(4/15\) 的部分。

## 5. 复核

[复算程序](check_281.py) 用 `python -B collab/codex/check_281.py` 运行，覆盖 36 个混合周期、144 次带符号互反、128 组余类平方比较和 15,936 个展开相位。32 个指数角点中 (8)、(9) 的最坏值为 \(-.007,-.011125\)。[Lean 局部引理](LeftPrimeResidues.lean) 在锁定的 Lean 4.36.0 下编译通过，7 条引理核对指定余类的上界、消去模乘子及指数计算。公理输出只涉及 `propext`、`Classical.choice`、`Quot.sound`。解析估计仍是书面推导。
