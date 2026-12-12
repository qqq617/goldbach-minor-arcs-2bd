# a19f 两个除数端点之差在三个完整指数窗上的估计

取 \(A\) 为偶数，\(J_a=[A^{.199},A^{.201}],\ J_b=[A^{.479},A^{.481}],\ J_e=[A^{.059},A^{.061}]\)，各窗独立。沿用 \(I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor),\ U=\lfloor A^{1/16}\rfloor\)。令
\[
 W(c)=\sum_{e\mid c,\ e\in J_e}\mu(e),\qquad
 S(A)=\sum_{\substack{av+bc=A,\ av\in I_A,\ v>U,\ c\ge1\\
                 a\in J_a,\ b\in J_b\ {\rm both\ prime},\ b\nmid A}}
                   \Lambda(v)\log b\, W(c).
\]
记 \(R_-=\lceil A^{.059}\rceil-1,\ R_+=\lfloor A^{.061}\rfloor\)。268 式 (7) 给 \(T(R_+)-T(R_-)=S(A)+O_J(A(\log A)^{-J})\)。以下三个结论均无条件，使用完整的 \(J_a,J_b,J_e\)。[268 的原权与本原特征和](268-the-prime-pair-and-the-short-mobius-divisor.md)

* 对每个充分大的 \(A\)，其加法傅里叶表示中，分母至 \(Q=A^{.458}/(\log(2A))^{C_J}\)、半宽 \(Q/(qA)\) 的全部既约有理数邻域合计为 \(O_J(A(\log A)^{-J})\)。余下的频率都可由分母介于 \(Q\) 和 \(\lceil A/Q\rceil\) 之间的分数逼近。
* 对任何固定 \(J,\varepsilon>0\)，在 \([X,2X]\) 中，至多 \(O_{J,\varepsilon}(X^{21/250+\varepsilon})\) 个偶数有 \(|S(A)|>X(\log(2X))^{-J}\)。\(21/250=0.084\)。同一例外数界适用于上述端点之差。每个 \(A\) 取自己的三个窗口和中央开区间。
* 对每个充分大的偶数还可换掉长素数 \(v\)。取任意固定 \(0<\eta\le .001\)，令 \(B=2^{\lfloor\log_2 b\rfloor}\)，\(D=\lfloor A^{1-\eta}/(aB)\rfloor\)，\(z=\exp(\log(2A)/(\log(2\log(2A)))^2)\)。记 \(M_D(v)=\sum_{d\mid v,d\le D}\mu(d)\)。则
\[
 S(A)=-\!\!\sum_{\substack{\text{同一方程、窗口及 }a,b\text{ 素数}\\
        (av,A)=1,\ v\ {\rm composite},\ P^-(v)>z,\ P^+(v)<v/D}}
        (\log v)(\log b)M_D(v)W(c)+O_{\eta,J}(A(\log A)^{-J}).          \tag{1}
\]
这里 \(v/D\le2bA^\eta\)。若 \(v=pr,\ p\le r\) 为两枚素数，留下的行满足 \(D<p\le r<v/D\)，此时 \(M_D(v)=1\)。目前仍须在每个充分大的偶数上估计 (1) 的合数和，或等价地估计第一条所余的加法傅里叶积分。

## 逐偶数去掉分母至 \(Q\) 的有理数邻域

可统一取 \(X\le A\le2X,\ L=\log(2X),\ Y=2X\)。写 \({\rm e}(u)=\exp(2\pi i u)\)。先删去 \(v\) 的高次素数幂，逐偶数绝对费用为 \(O(X^{3/4})\)，见 268。真素数行有 \(a<b<v\)，因为 \(av>\lfloor A^{63/64}\rfloor\)。若 \(b\mid A\) 且 \(b\mid A-av\)，则 \(b\mid av\)，故可在傅里叶系数中让 \(b\) 遍历窗口内全部素数。置
\[
 F(\alpha)=\sum_{\substack{a\in J_a,\ av\in I_A,\ v>U\\a,v\ {\rm prime}}}
       (\log v){\rm e}(av\alpha),\qquad
 G(\alpha)=\sum_{\substack{b\in J_b\\b\ {\rm prime}}}\log b
       \sum_{e\in J_e}\mu(e)\sum_{1\le t\le Y/(be)}{\rm e}(bet\alpha).
\]
原真素数和等于 \(F G\) 的第 \(A\) 个傅里叶系数，因为 \(c=et\)。一个 \(n=av\) 的小、大素数次序唯一，故 \(\|F\|_2^2\ll XL^2\)，积分使用单位圆的归一化测度。

取 \(Q=X^{229/500}L^{-C_J}\)，写 \(\mathfrak M(Q)\) 为所有 \(q\le Q,\ (r,q)=1,\ |\alpha-r/q|\le Q/(qX)\) 的圆上区间的并。它们互不相交，总长 \(\ll Q^2/X\)。在任一弧上写 \(\xi=\alpha-r/q\)，并置
\[
 I_Y(\xi)=\int_0^Y{\rm e}(\xi y)\,dy,\quad
 B_0=\sum_{\substack{b\in J_b\\ b\ {\rm prime}}}\frac{\log b}{b},\quad
 C_q=\sum_{\substack{e\in J_e\\q\mid e}}\frac{\mu(e)}e .
\]
有一致展开
\[
 G(r/q+\xi)=B_0 C_q I_Y(\xi)+O(X^{271/500}L^{O(1)}).                 \tag{2}
\]
确实 \(q<b\)，故 \(q\mid be\) 等价于 \(q\mid e\)。且 \(|\xi|be\le 1/(2q)\)，因为 \(be\ll X^{271/500}\)。在 \(q\mid e\) 时，有限等比和与 \(I_Y(\xi)/(be)\) 相差 \(O(1)\)，对 \(\xi=0\) 也成立。这可由等比公式及 \(1/({\rm e}(w)-1)-1/(2\pi i w)=O(1)\)（\(|w|\le1/2\)）得到，末端取整的贡献至多 1。

若 \(q\nmid e\)，令 \(s=q/(q,e)>1\)。对单位类 \(b\bmod s\)，几何和绝对值 \(\ll\|rbe/q\|^{-1}\)，因为未扰动的距离至少为 \(1/q\)。按 \(b\bmod s\) 求和，乘 \(r e/(q,e)\) 置换单位类。各非零余类的倒距离和 \(\ll s\log(2s)\)，每个余类至多有 \(O(1+X^{.481}/s)\) 个候选 \(b\)，且 \(s\le Q<\inf J_b\)。因此对每个 \(e\)，所有这类 \(b\) 的费用 \(\ll X^{.481}L^{O(1)}\)。再计 \(e\ll X^{.061}\) 即得 (2)。在 \(\mathfrak M(Q)\) 上，(2) 的误差的 \(L^2\) 范数至多为 \(X^{1/2}L^{-C_J+O(1)}\)。与 \(F\) 配对可取任意负对数幂。

对主项有 \(B_0\ll L,\ |C_q|\ll L/q\) 且 \(C_q=0\) 除非 \(q\le\sup J_e\)。在 \(|\xi|>L^K/X\) 上，\(\int |I_Y(\xi)|^2d\xi\ll X L^{-K}\)。由 \(\sum_{q\le\sup J_e}\varphi(q)/q^2\ll L\)，舍去各弧这段主项与 \(F\) 的配对，费用为 \(O_J(XL^{-J})\)，其中 \(K\) 随 \(J\) 选择。所有主项的其余部分拥有同一个积分区间 \(|\xi|\le L^K/X\)，因为 \(Q/\sup J_e\gg L^K\)。

此时先求和所有既约分子。记 \(c_q(m)=\sum_{r\bmod q}^*{\rm e}(rm/q)\)。恒等式
\[
          \sum_{q\le \sup J_e}C_q c_q(n-A)
            =\sum_{\substack{e\in J_e\\e\mid A-n}}\mu(e)              \tag{3}
\]
直接来自 \(\sum_{q\mid e}c_q(m)=e\mathbf1_{e\mid m}\)。故内层成为
\[
 \sum_{a,v}^{*}\log v\,{\rm e}(\xi av)
                 \sum_{e\in J_e,\ e\mid A-av}\mu(e).
\]
对每枚 \(a\)，若内层有解则 \((e,A)=1\)，且 \(v\equiv A\bar a\bmod e\)。Bombieri–Vinogradov 的最大端点形式适用于全部 \(e\ll X^{.061}\)，因为 \(2X/a\gg X^{.799}\)。分部求和允许插入 \({\rm e}(\xi av)\)，费用因子为 \(O(1+|\xi|X)\)。主项中出现 \(\sum_{e\in J_e,(e,A)=1}\mu(e)/\varphi(e)\)，由 268 式 (8) 在两端取差可取任意负对数幂。合计 \(a\) 后，上式 \(\ll_H XL^{-H}(1+|\xi|X)\)，任取固定 \(H\)。乘回 \(B_0 I_Y(\xi){\rm e}(-A\xi)\) 并积分即得
\[
     \left|\int_{\mathfrak M(Q)}F(\alpha)G(\alpha){\rm e}(-A\alpha)\,d\alpha
                   \right|\ll_J X L^{-J}.                            \tag{4}
\]
该证明也允许 \(I_A,J_a,J_b,J_e\) 固定为同一 \([X,2X]\) 内另一参数的相应区间，前提是保持 \(a<b<v\)。[Vaughan，Bombieri–Vinogradov 定理](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=1) · [268 的短前缀估计](268-the-prime-pair-and-the-short-mobius-divisor.md)

## 余弧和例外偶数的个数

余弧中的每个 \(\alpha\) 由 Dirichlet 逼近给出既约 \(r/s\)，其中 \(Q<s\le\lceil X/Q\rceil,\ |\alpha-r/s|\le1/s^2\)。在 \(j=be\) 的一个二进块 \(D<j\le2D\) 内，每个 \(j\) 最多有一个 \(b\)，因为两枚这样的不同素数之积超过 \(2D\)。合并后的系数绝对值至多 \(O(L)\)。取 \(T=Y/D\)。在长度至多 \(s/2\) 的每个整数段中，不同的 \(j\alpha\bmod1\) 距离至少 \(1/(2s)\)，因为 \(r\) 可逆且逼近误差至多 \(1/s^2\)。故
\[
 \sum_{j\sim D}\min(T,\|j\alpha\|^{-1})
     \ll (D/s+1)(T+s\log(2s)).
\]
这里 \(D\ll X^{.542},\ T\ll X^{.462},\ DT=Y,\ X/s,\ s\ll X^{.542}L^{C_J}\)。合计 \(O(L)\) 块得到
\[
                \sup_{\alpha\notin\mathfrak M(Q)} |G(\alpha)|
                      \ll_J X^{271/500} L^{O_J(1)}.                   \tag{5}
\]
对一组固定系数，Parseval 因而给出
\[
 \sum_{h\in\mathbb Z}\left|\int_{\mathfrak M(Q)^c}FG\,{\rm e}(-h\alpha)\,d\alpha\right|^2
       \le \|F\|_2^2\sup_{\mathfrak M(Q)^c}|G|^2
       \ll_J X^{\,1+2(271/500)}L^{O_J(1)}.                            \tag{6}
\]

为处理每个偶数自己的窗口，用相对宽度 \(L^{-H}\) 的 \(O(L^H)\) 段覆盖 \([X,2X]\)。在每段用左端的全部整数窗口构造 \(F_i,G_i\)，保持 \(Y=2X\)，傅里叶系数仍取实际的 \(A\)。若一个 \(a,b,e\) 因端点变化而增删，则 \(n\) 或 \(A-n\) 有除数落在相应端点 \(D\) 的宽 \(O(DL^{-H}+1)\) 邻域，涉及的母整数至多 \(O(X(L^{-H}+D^{-1}))\)。中央区间的两个端点共涉及 \(O(XL^{-H}+1)\) 个整数。单个母整数上的绝对权至多 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\)，由固定阶约数矩和 Cauchy，这些变化在每个 \(A\) 上合计为 \(O_J(X L^{-J-2})\)，只需先取充分大的 \(H=H(J)\)。\(v>U\) 在各中央区间自动满足。于是可对各段使用 (4)、(6)，精度取 \(J+2\)。每个超过 \(XL^{-J}\) 的例外消耗 \(\gg X^2L^{-2J}\) 的平方质量，分段数只带来固定对数次幂，故
\[
 \#\{A\in[X,2X]\cap2\mathbb Z:|S(A)|>X L^{-J}\}
          \ll_J X^{\,2(271/500)-1}L^{O_J(1)}.                        \tag{7}
\]
估计 (4) 对所有偶数成立。(7) 还容许例外随 \(X\) 移动。单独取一个傅里叶系数时，由 (5) 和 \(\|F\|_1\le\|F\|_2\) 只得到 \(X^{1.042}L^{O_J(1)}\)。要从这条路证明逐点 \(o(X)\)，仍需利用余弧内的相位抵消。

## 在同一个偶数上改用左边的合数

下文取 \(X=A,\ L=\log(2A),\ \ell=\log(2L)\)，并固定 \(\nu=\eta/20\)。在真素数行上可取 \((av,A)=1\)。否则 \(n=av\) 被 \(A\) 的一个 \(\ge A^{.199}\) 的素因子整除，有 \(O(A^{.801}L)\) 个候选 \(n\)，绝对费用为 \(A^{.801+o(1)}\)。令 \(v\) 暂取正整数。我们证明
\[
 \sum_{\substack{av+bet=A,\ (av,A)=1\\
        \text{原窗口及 }a,b\ {\rm prime}\\ P^-(v)>z}}
       (\log v)(\log b)\,\mu(e)\,M_D(v)\ll_{\eta,J} A L^{-J}.         \tag{8}
\]
在真素数 \(v\) 上 \(M_D(v)=1\)。若合数 \(v=P w,\ P=P^+(v)\)，且 \(P\ge v/D\)，则 \(1<w\le D<P\)。最后一个不等式因原窗中 \(v>D^2\) 而成立。于是 \(M_D(v)=\sum_{d\mid w}\mu(d)=0\)。将 (8) 分成素数和合数，恢复高次幂的既有误差，即得 (1)。

先去掉 \(\min(av,bet)<A/L^{C}\) 的行。取 \(C=C(J)\) 足够大，费用 \(O_J(AL^{-J})\)，由母整数的固定阶约数矩得到。以 \(k=\lceil C'_J\ell\rceil\) 截断小素数容斥，在 (8) 中把粗糙指标换成
\[
 \sum_{\substack{h\mid v,\ h\ {\rm squarefree}\\
                 p\mid h\Rightarrow p\le z,\ \omega(h)<k}}\mu(h).
\]
当 \(\omega(v)<k\) 时恒等，其他行上误差至多 \(1+\tau(v)\)。由 \(\sum_{n\le A}2^{\omega(n)}\ll AL\)，有 \(\omega(n)\ge k\) 的母整数至多 \(O(AL2^{-k})\)。再用约数矩即可支付尾项。所有 \(h\le z^k\le A^\nu\) 对充分大的 \(A\) 成立。

展开 \(d\le D,\ d\mid v\)。给定 \(a,d,h\) 的模数是 \(q=a[d,h]\)，方程变为 \(bet\equiv A\bmod q\)，且 \((q,A)=1\)。反向由正整数 \(v=(A-bet)/a\) 还原 \(d,h\mid v\)。条件 \((av,A)=1\) 在右边正好是 \((bet,A)=1\)，故可将 \((b,A)=(e,A)=1\) 放入各自的列。展开 \(\mathbf1_{(t,A)=1}=\sum_{g\mid(t,A)}\mu(g)\)，舍去 \(g>A^\nu\) 的绝对费用为 \(A^{1-\nu+o(1)}\)，因为这时 \(g\mid av,A\)，至多 \(A^{1-\nu+o(1)}\) 个母整数，每个母整数的所有标签及对数权为 \(A^{o(1)}\)。写 \(t=g u,\ (g,q)=1\)。在非零行还要求 \((be,q)=1\)，故
\[
              u\equiv A\bar g\,\overline{be}\pmod q,\qquad
              q\le A^{1-\eta+\nu}/B .                                 \tag{9}
\]

以下使用 \(b,e,t\) 的二进尺度 \(B,E,V\)。每个尺度可再切成相对宽 \(L^{-C_1}\) 的物理区间，因而只需固定次幂个对数块。\(e,t\) 取各自的完整标签。若块穿过 \(bet=A-n_0\) 的父端点，只涉及该端点 \(O(AL^{-C_1})\) 邻域内的母整数。其余块中 \(\log v=\log(A-bet)-\log a\)，第一对数可冻结，误差 \(O(L^{C-C_1})\)。给 \(t\) 子区间的指示作光滑逼近，仅在两个端点宽 \(V L^{-C_2}\) 内改变，归一化导数为固定的对数幂。每个这样的端带使 \(bet\le A\) 有一个除数 \(t\) 落入其中，涉及 \(O(A(L^{-C_2}+1/V))\) 个母整数。这里先按真实的 \(t\) 处理端带，随后才拆成 \(g u\)，所以已展开的 \(g\) 标签至多多付 \(\tau(bet)\)。依次取 \(C_1,C_2\) 充分大，约数矩支付这些误差，合计 \(O_{\eta,J}(AL^{-J})\)。原 \(D\) 在每个 \(a,B\) 取精确的整数值。对于左端恰为二次幂的整数，\(b>2\) 为素数保证 \(B\) 唯一。

记 \(T=V/g\)，则 \(BET\ll A/g,\ T\gg A/(gBEL^C)\)。在一个块内对 \(u\) 的光滑权 \(\psi(u/T)\) 作 Poisson。置 \(H=A^\nu q/T\)，非零频率截在 \(0<|j|\le H\)，归一化傅里叶系数为 \(O(L^{O(1)})\)。频率尾由任意固定阶分部积分取为 \(O(A^{-10})\)（阶数可依 \(\eta\)），包括 \(H<1\) 时的全部非零频。零频是 \(T\widehat\psi(0)/q\) 乘上 \(b,e\) 的系数和。

对于零频中的 \(e\) 有一致估计
\[
 \sum_{\substack{e\ \mathrm{in\ the\ block}\\ \gcd(e,Aq)=1}}\mu(e)
                         \ll_K E L^{-K} \qquad(K>0).                  \tag{10}
\]
确实 \(\mu(n)\mathbf1_{(n,m)=1}=\mu*\mathbf1_{r\mid m^\infty}(n)\)，卷积第二项指支集只含 \(m\) 的素因子的整数。对 \(m=Aq\le A^2\)，有 \(\sum_{r\mid m^\infty}r^{-1+1/\ell}\ll\ell^{O(1)}\)，对 \(p\mid m\) 按 \(p\le L^2\) 分开取 Euler 乘积即可。在不超过 \(y\) 的前缀中，对 \(r\le\sqrt y\) 用 \(\sum_{k\le y/r}\mu(k)\ll(y/r)\exp(-c\sqrt{\log(y/r)})\)，对其余 \(r\) 用绝对值。两端点均与 \(E\gg A^{.059}\) 相差至多固定倍数，故得 (10)。这里用到的无条件 Mertens 函数界也见 268 式 (8) 的证明。[Lee–Leong，无条件 Mertens 函数界](https://arxiv.org/abs/2208.06141)

给出非零频的固定模数估计。令 \(\gamma_b,\beta_e,\lambda_j\) 为上述各列的系数，绝对值至多固定对数幂，\(\gamma_b,\beta_e\) 均仅支于模 \(q\) 的单位。由 \(g\le A^\nu\) 及 (9)，\(H/E\ll A^{-\eta+3\nu}L^C\le A^{-\eta/2}\)。若 \(H\ge1\)，置 \(u_0=A\bar g\bmod q\)，对 \(b\) 用 Cauchy，有
\[
 \frac{1}{(BE)^2}
 \left|\sum_{b,e,\ 0<|j|\le H}\gamma_b\beta_e\lambda_j
                       {\rm e}(u_0 j\bar e\bar b/q)\right|^2
    \ll A^{o(1)}
          \left(\frac HE+\frac{H^2\sqrt q}{B}(1+B/q)\right).          \tag{11}
\]
平方后让 \(b\) 遍历其块中所有单位。对 \(\Delta=j_1e_2-j_2e_1=0\) 的标签至多 \(HE A^{o(1)}\) 组，因为 \(j_1e_2=j_2e_1\) 的非零乘积有 \(O(HE)\) 个取值和 \(A^{o(1)}\) 种分解。每组 \(b\) 和至多 \(O(B)\)。对于 \(\Delta\ne0\)，按模 \(q\) 补全 \(b\) 上的倒数和，再用经典 Kloosterman 和的 Weil 界，得
\[
 \ll (1+B/q)\,q^{1/2+o(1)}(\Delta,q)^{1/2}.
\]
频率中的其他反元素和 \(u_0\) 都是单位。对任意 \(\lambda\mid q,\ \lambda\mid\Delta\ne0\)，两个不同的整数 \(j_1e_2,j_2e_1\) 在 \([-2HE,2HE]\) 内模 \(\lambda\) 同余。这样的有序数对至多 \(O((HE)^2/\lambda)\)，且每对的标签数 \(A^{o(1)}\)。按 \(\lambda\mid q\) 求和给 \(\sum_{\Delta\ne0}(\Delta,q)^{1/2}\ll (HE)^2A^{o(1)}\)。连同外层 Cauchy 的 \(BL^{O(1)}\) 即得 (11)。[Pascadi，引理 3.9 及其前的完备 Kloosterman 界](https://doi.org/10.1112/S0010437X2500747X)

非空频率范围满足 \(A^{.45}<q<A^{.522}\)，前者由 \(q\ge T A^{-\nu}\) 得到。又 \(B>A^{.478},\ H\le E\le A^{.062}\)。因此 (11) 的第二项至多为常数乘
\[
                 A^{.124+.261-.478}+A^{.124-.225}\ll A^{-.09}.
\]
乘回 \(T/q\) 后，每个 \(q,g\) 的非零频误差 \(\ll_\eta (BET/q)A^{-\eta/5}\)。零频用 (10) 给 \(\ll_K(BET/q)L^{-K+O(1)}\)。每个 \(q\) 的 \((a,d,h)\) 标签至多 \(\tau(q)^3\)，因为三者均整除 \(q\)。最后用 \(\sum_{q\le A}\tau(q)^3/q\ll L^{O(1)}\) 及 \(\sum_{g\mid A}1/g\ll L\)，把全部小块、所有原素数尺度与两枚对数合计，得到 (8)。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_269.py</code>。复算通过 338 个非零对数标签的卷积系数、804 组 (3) 的恒等式、6,102 组有理数扰动、52,201 个合数支撑检验和 38,320 个缩模同余检验。(11) 的计数另覆盖 700 组零行列式和 25,284 组非零行列式。第 268 篇的复算也已通过。在锁定的 Lean 4.36.0 环境中，从 lean 目录运行 <code>lake env lean ../collab/codex/FullPrimeWindowEndpoints.lean</code>。七条局部引理编译通过，公理输出只涉及 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。解析不等式及逐偶数的规约见上文书面推导。[整数复算](check_269.py) · [Lean 引理](FullPrimeWindowEndpoints.lean) · [锁定环境](../../docs/reproduce.md)
