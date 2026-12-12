# a19f 中两个素数余因子和一个短 Möbius 除数

在 267 式 (3) 的正左权项中，设 \(a,b\) 为素数，\(a\asymp A^{.20},\ b\asymp A^{.48}\)。若 \(e\mid c,\ e\asymp A^{.06}\)，对每个充分大的偶数 \(A\)，**逐个除数取绝对值**的总和为 \(O(A/\log A)\)。这里的 \(\asymp\) 允许上下端为任意固定正倍数。若先把同一个 \(c\) 的带符号除数相加，两个素数仍取上述固定倍数时，整个 \(A^{.059}\le e\le A^{.061}\) 上可得 \(O(A/(\log A)^{26/25})\)。[267 的原剩余式](267-rough-left-cofactors-below-the-square-root-band.md)

## 精确范围

写 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor\)，
\(I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\)。令 \(J_a,J_b,J_e\) 为实区间，分别包含在
\[
 [A^{.199},A^{.201}],\qquad [A^{.479},A^{.481}],\qquad
 [A^{.059},A^{.061}].                                                   \tag{1}
\]
写 \(\sum^*\) 表示对 \(av+bc=A,\ c\ge1,\ av\in I_A,\ v>U\)，素数 \(a\in J_a,\ b\in J_b,\ b\nmid A\) 的行求和。置
\[
 W(c)=\sum_{e\mid c,\ e\in J_e}\mu(e),\qquad
 S=\sum\nolimits^* \Lambda(v)(\log b)W(c).
\]
令 \(K_a,K_b,K_e\) 为各区间碰到的二进块 \((2^j,2^{j+1}]\) 数目（可只计含有整数的交集）。各 \(K\ll1+\log(\sup J/\inf J)\)。对非空区间同时有
\[
 \begin{split}
 |S|&\le \sum\nolimits^* \Lambda(v)(\log b)
                    \sum_{e\mid c,\ e\in J_e}|\mu(e)|
      \ll A K_aK_bK_e/L+A^{3/4},                                      \tag{2}\\
 |S|&\le \sum\nolimits^* \Lambda(v)(\log b)|W(c)|
      \ll A K_aK_b L^{-1-d_0}\ell^{C_0}+A^{5/6},                       \tag{3}\\
 d_0&=\tfrac12\big(1-(1+\log\log 2)/\log 2\big)=0.0430356\ldots .
 \end{split}
\]
这里 \(C_0\) 为绝对常数。(2) 对 \(J_e\) 的任意子集同样成立。(3) 中 \(J_e\) 是一个可依赖 \(A\) 的区间，两端均可开或闭。

验证原截断。素数 \(a>U\) 给 \(M_U(a)=1\) 且 \(a\le \lfloor A^{1/4}\rfloor\)。所有这些 \(b\) 都大于 \(A^{15/32}\) 和 \(A^{7/16}\exp(L^{1/60})\)，小于 \(\lfloor\sqrt A\rfloor\exp(-L^{1/60})\)。对 267 的 \(B_0=2^{\lfloor\log_2 b\rfloor}\) 及 \(V_0=\exp(L^{1/120})\)，
\[
 F_0(B_0)=\min\!\left(U,\left\lfloor\frac{\sqrt A}{2B_0V_0}\right\rfloor\right)
 \le\frac{\sqrt A}{b}\le A^{.021}< e\le U .
\]
所以在 (1) 内，原移动下限和整个 \(J_e\) 的交集恰为 \(J_e\)。任意固定倍数的中心窗口最终都包含在 (1) 内。

## 固定 \(a,b,e\) 后筛 \(v\)

先界定两式共用的素数幂误差。\(v=p^j\le A,\ j\ge2\) 的可能值有 \(O(\sqrt A L)\) 个，\(a\) 的选择不超过 \(A^{.201}\) 个。固定 \(a,v\)，若 \(m=A-av>0\)，至多有 \(\tau(m)^2\) 对 \((b,e)\)，因为 \(b\mid m,\ e\mid m/b\)。两枚对数的乘积至多为 \(L^2\)。由逐点约数界，整个 (1) 上的绝对费用为 \(A^{.701+o(1)}\ll A^{3/4}\)。以下先取 \(v\) 为素数。

因 \(e<a<b\) 且 \(a,b\) 为互异素数，\((a,be)=(b,e)=1\)。整数 \(c\) 存在且 \(e\mid c\) 的同余条件是 \(av\equiv A\bmod be\)。在每个有真解的标签上 \((be,A)=1\)，因为 \(b\nmid A\)，而若素数 \(p\mid(e,A)\)，便有 \(p\mid v\)，与 \(v>U\ge e\) 矛盾。因此 \(v\) 落在单位类 \(A\bar a\bmod be\)。令 \(X=A/a,\ q=be\)，则
\[
 X/q\ge A^{1-.201-.481-.061}=A^{.257}.
\]
Brun–Titchmarsh 不等式给 \(\pi(X;q,A\bar a)\ll X/(\varphi(q)\log(X/q))\)。乘以 \(\log X\) 支付 \(\log v\) 后，所得上界为 \(O(A/(a\varphi(be)))\)，对 \(A\) 和单位类一致。放宽 \(I_A\) 只用于非负上界。每个 \(v\) 唯一决定 \(c\)，且 \(\varphi(be)=(b-1)\varphi(e)\)。故待界的真素数质量至多为常数乘以
\[
 A\sum_{\substack{a\in J_a\\ a\ {\rm prime}}}\frac1a\
   \sum_{\substack{b\in J_b\\ b\ {\rm prime}}}\frac{\log b}{b-1}\
   \sum_{e\in J_e}\frac{|\mu(e)|}{\varphi(e)}.                        \tag{4}
\]
在各自一个二进块中，前两和由切比雪夫上界分别为 \(O(L^{-1})\)、\(O(1)\)。第三和为 \(O(1)\)，因为
\[
 \sum_{n\le x}\frac n{\varphi(n)}
 =\sum_{d\le x}\frac{\mu^2(d)}{\varphi(d)}\lfloor x/d\rfloor
 \le x\prod_p\left(1+\frac1{p(p-1)}\right)\ll x.
\]
代入 (4) 即得 (2)。[Montgomery–Vaughan，《The large sieve》，定理 2](https://doi.org/10.1112/S0025579300004708)

## 先按 \(c\) 合并可放宽两个窗口

令 \(R_-,R_+\) 为整数端点，使 \(J_e\cap\mathbb N=(R_-,R_+]\cap\mathbb N\)。对非空交集取其最小整数减一及最大整数即可。记 \(M_R(c)=\sum_{e\mid c,e\le R}\mu(e)\)，则 \(W(c)=M_{R_+}(c)-M_{R_-}(c)\)。两端的对数均与 \(L\) 同阶。

固定 \(b\) 的一个二进块 \((B,2B]\)，置 \(C=A/B\)，则 \(c<C\) 且 \(C\ge A^{.519}\)。任一上述端点 \(R\) 满足 \(R^4<C\)。文献的二阶矩 \(\sum_{c\le C}|M_R(c)|^2\ll C\) 和支撑界 \(\#\{c\le C:M_R(c)\ne0\}\ll C(\log R)^{-2d_0}\)（后者只要求 \(C\ge R^{5/2}\)），经 Cauchy 不等式和两个端点的三角不等式给出
\[
 \sum_{c\le C}|W(c)|\ll C L^{-d_0}.                                  \tag{5}
\]
这个界与 \(J_e\) 中的二进块数无关。[de la Bretèche–Dress–Tenenbaum，式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1) · [Granville–Koukoulopoulos–Maynard，式 (1.4)](https://dms.umontreal.ca/~koukoulo/documents/publications/sieveweights.pdf#page=4)

先去掉 \(a\mid A\) 的行。对每个这样的素数 \(a\)，至多有 \(A/a\) 个 \(v\)，对每个 \(v\) 用上面的 \(\tau(A-av)^2 L^2\) 界。在整个 (1) 中至多 \(\log_2 A\) 个这样的 \(a\)，总代价 \(A^{.801+o(1)}\ll A^{5/6}\)。这和高次幂的误差都在分块前只计一次。

对余下的真素数行，固定 \(a,c\) 时有 \((a,c)=1\)。若 \(a\mid c\)，原方程便给 \(a\mid A\)。沿一组解 \((b_*,v_*)\) 参数化为
\[
 b=b_*+ak,\qquad v=v_*-ck.
\]
两个素数对数的总和满足
\[
 \sum_{\substack{B<b\le2B,\ av+bc=A\\ b,v\ {\rm prime},\ v>U}}
            (\log b)(\log v)\ll (B/a)\ell^{C_0}.                      \tag{6}
\]
为看出对 \(A\) 的一致性，可直接用 258 式 (4) 的双线性式上界筛。参数 \(k\) 取一段长 \(O(H+1)\) 的区间，\(H=B/a\gg A^{.278}\)。取 \(Z=A^{.01}\)，则 \(Z^2\ll H,\ b,v>Z\)。每个 \(p\le Z,\ p\nmid 2Aac\) 排除两个不同的余类，同根将迫使 \(p\mid av+bc=A\)。剩余类大筛给存活数
\[
 \ll\frac{H+Z^2}{G(Z)},\qquad
 G(Z)=\sum_{\substack{d\le Z\\ (d,2Aac)=1}}\mu^2(d)
                  \prod_{p\mid d}\frac2{p-2}
       \gg L^2\ell^{-C_0}.
\]
最后一个下界可将 Euler 乘积限制到好素数 \(p\le Z^{1/10}\)。按该乘积归一化后，\(\log d\) 的期望至多 \(\sum_{p\le Z^{1/10}}(2/p)\log p=(1/5+o(1))\log Z\)，故 \(d\le Z\) 保留至少一半质量。完整奇素数乘积 \(\prod_{2<p\le Z^{1/10}}(1-2/p)^{-1}\asymp L^2\)。剔除 \(p\mid 2Aac\ll A^{O(1)}\) 的代价至多 \(\ell^{O(1)}\)，由 Mertens 乘积和 \(n/\varphi(n)\ll\log\log(3n)\) 即得。乘回两个对数给出 (6)。[258 的两根筛界](258-summing-rough-cofactor-and-prime-windows.md)

给 (6) 乘 \(|W(c)|\)，用 (5) 对 \(c\le C\) 求和，得每个固定 \(a\) 和 \(b\) 块的上界 \(O((A/a)L^{-d_0}\ell^{C_0})\)。每个 \(a\) 块的素数倒数和为 \(O(1/L)\)。合计 \(K_aK_b\) 对块，得 (3)。

在同样的 \(J_a,J_b\) 上，(3) 也覆盖 267 的整段 \(F_0(D(b))<e\le U\)。每个 \((B,2B]\) 中的素数 \(b>2\) 都有 \(D(b)=B\)，且 \(A^{.018}\le F_0(B)\le A^{.021}\) 对大 \(A\) 一致成立。下界用 \(2B\le 2A^{.481}\) 和 \(\exp(L^{1/120})=A^{o(1)}\)。在 (5) 中用 \(F_0(B),U\) 作两端，两者的对数仍与 \(L\) 同阶，且 \(U^4\le A^{1/4}<C\)。前面两个例外集的约数计数也覆盖全部 \(e\le U\)。

由于 \(d_0>1/25\)，(3) 还给出两种逐偶数结论。两个素数都在固定倍数窗口时，\(J_e\) 可取 (1) 的整段，界为 \(O(A L^{-26/25})\)。仅固定一个素数的倍数窗口时，另一枚素数与 \(e\) 可以同时取 (1) 的各自整段，界为 \(O(A L^{-1/25})\)。更一般地，\(K_aK_b\le L^{1+d_0-\varepsilon}\) 对任意固定 \(\varepsilon>0\) 都足够。若两枚素数都各自放宽到完整的 \(\pm .001\) 指数窗，块对数为 \(\asymp L^2\)。在这个范围可以进一步定位剩下的和。[258 中 \(d_0>1/25\) 的有理数校验](258-summing-rough-cofactor-and-prime-windows.md)

全 \(e\) 指数窗的无权一阶绝对矩本身有一个下界。取 \(C=A/B\) 如上，令 \(c=qr\)，其中 \(q\in[A^{.059},A^{.061}]\) 为素数，\(r\in(C/q,2C/q]\) 也为素数。此时 \(r>A^{.061}\)，每个 \(c\) 只计一次，且 \(W(c)=-1\)。素数定理给这批 \(c\) 的个数 \(\gg (C/L)\sum_q1/q\gg C/L\)，其中 \(\sum_q1/q=\log(.061/.059)+o(1)\)。因此单靠改进 (5) 的无权均值无法得到 \(o(C/L)\)。这说明继续合计全部素数尺度时为何值得保留符号。

## 三个指数都放宽时的两段本原导子

这里保留 (1) 中三个区间的全部尺度。记 \({\cal B}=\{b\in J_b:b\ {\rm prime},\ b\nmid A\}\)，
\[
 P_A(n)=\sum_{\substack{a\in J_a,\ av=n\\a,v\ {\rm prime},\ v>U}}\log v
 \quad(n\in I_A),\qquad m=A-n .
\]
对 \((p,A)=1\) 的素数，令 \(k_p(n)=\mathbf1_{p\mid m}-1/(p-1)\)。写 \({\cal K}_q(n)=\prod_{p\mid q}k_p(n)\) 用于下列平方自由 \(q\)，并置 \({\cal K}_1=1\)。在 \(P_A(n)\ne0\) 的行上，\(a,b,v\) 的大小满足 \(R_+<a<b<v\)。最后一个不等式来自 \(av>\lfloor A^{63/64}\rfloor\)。因此所有用到的 \(q=bd\) 均与 \(n\) 互素，且
\[
 {\cal K}_q(n)=\frac1{\varphi(q)}
       \sum_{\chi\bmod q}^{\mathrm{primitive}}\overline{\chi(A)}\chi(n).
\]
这是各素数上非主特征的正交关系。置 \(M_\varphi(z;t)=\sum_{h\le z,\,(h,t)=1}\mu(h)/\varphi(h)\)。对每个固定 \(J>0\)，可以取常数 \(C_J\) 及 \(Y=\exp(C_J\ell^2)\)，使
\[
 \begin{split}
 S&=T(R_+)-T(R_-)+O_J(A L^{-J}),\\
 T(R)&=\sum_{n\in I_A\cap\mathbb N}P_A(n)\sum_{b\in{\cal B}}\log b
  \sum_{\substack{R/Y<d\le R,\ (d,A)=1\\ d\ {\rm squarefree}}}
   \mu(d){\cal K}_{bd}(n)\, M_\varphi(R/d;Ad).                        \tag{7}
 \end{split}
\]
这里保留两个端点的符号。全窗内只需估计 \(bd\) 上的本原特征，短导子 \(d\) 分处 \(R_-\) 和 \(R_+\) 之下的两个乘法区间，其对数宽度均为 \(C_J\ell^2\)。此处对素数 \(a\) 与 \(v\) 的使用使整个规约无条件。[178 的素数局部核与导子分解](178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md)

先记录端点所需的一致界。对任意固定 \(H>0\)，当 \(1\le t\le A^3,\ \exp(C_H\ell^2)\le z\le A\) 时有
\[
             |M_\varphi(z;t)|\ll_H L^{-H}.                             \tag{8}
\]
沿用 254 式 (6a) 的卷积，将被求和函数写为 \((\mu(k)/k)*c_t\)，其中 \(c_t(p^j)=p^{-j}\) 若 \(p\mid t\)，其余为 \(-p^{-j}/(p-1)\)，\(j\ge1\)。取 \(\sigma=1/\ell\)。对 \(p\nmid t\) 的绝对值乘积一致有界，对 \(p\mid t,\ p\le L^2\) 可用 \(p^\sigma\le e^2\) 和 Mertens 素数倒数界，其余 \(p\mid t\) 至多 \(O(L)\) 枚且 \(p^{-1+\sigma}\ll L^{-2}\)。三者相乘给出 \(\sum_r |c_t(r)|r^\sigma\ll\ell^{O(1)}\)。经典无零区给 \(\sum_{k\le u}\mu(k)/k\ll\exp(-c\sqrt{\log u})\)（\(u\ge2\)，由 Mertens 函数界分部求和）。卷积按 \(r\le\sqrt z\) 分开，于是
\[
 |M_\varphi(z;t)|\ll\ell^{O(1)}
       \left(\exp(-c'\sqrt{\log z})+z^{-1/(2\ell)}\right).
\]
取 \(C_H\) 足够大即得 (8)。[254 的 Euler 因子](254-two-smooth-factors-at-the-original-even-shift.md) · [Lee–Leong，无条件 Mertens 函数界](https://arxiv.org/abs/2208.06141)

分别处理 \(R_+,R_-\) 两个前缀。高次素数幂的误差已在 (2) 中计入。在真素数行上 \(b>e\)，因而 \(b\mid m\) 时 \(e\mid c\) 等价于 \(e\mid m\)。又因 \(a,v>R\)，\(e\mid m\) 蕴含 \((e,A)=1\)。将 \(\mathbf1_{b\mid m}\) 换成 \(k_b(n)\) 的误差等于 \(\sum_{b\in{\cal B}}\log b/(b-1)\) 乘以
\[
 \sum_{\substack{a\in J_a\\ a\ {\rm prime}}}
 \sum_{\substack{e\le R\\(e,A)=1}}\mu(e)
 \sum_{\substack{v\in V_a,\ v\ {\rm prime}\\v\equiv A\bar a\bmod e}}\log v ,
 \qquad V_a=\{v\in\mathbb N:v>U,\ av\in I_A\}.
\]
对每个 \(a\) 取 \(X=A/a\)。因 \(R\le A^{.061}\) 而 \(X\ge A^{.799}\)，Bombieri–Vinogradov 的最大端点形式容许合计所有 \(e\le R\)。最后两和为 \(\# V_a\,M_\varphi(R;A)+O_H(X L^{-H})\)，包含整数区间的两端。由 (8)、\(\sum_a1/a\ll1\) 及 \(\sum_b(\log b)/(b-1)\ll L\)，替换总误差可取 \(O_J(AL^{-J})\)。[Vaughan，《The Bombieri–Vinogradov theorem》，第 1 节](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=1)

对每个平方自由 \(e\) 展开 \(\prod_{p\mid e}(k_p(n)+1/(p-1))\)，合回 \(e=dh\)。每个 \(n\) 的短前缀准确等于
\[
 \sum_{\substack{d\le R,\ (d,A)=1\\d\ {\rm squarefree}}}
     \mu(d){\cal K}_d(n)M_\varphi(R/d;Ad).
\]
若 \(d\le R/Y\)，由 (8) 可将最后因子界为 \(O_H(L^{-H})\)。用 \(|k_p(n)|\le\mathbf1_{p\mid m}+1/(p-1)\) 展开，得 \(\sum_{d\le R}^{\rm squarefree}|{\cal K}_d(n)|\ll\tau(m)\sum_{h\le R}1/\varphi(h)\ll\tau(m)L\)（只取与 \(A\) 互素的 \(d\)）。又 \(\sum_b(\log b)|k_b(n)|\le\log m+O(L)\)，且 \(P_A(n)\ll L\)，因为 \(n\le A\) 至多有五枚 \(\ge A^{.199}\) 的不同素因子。由 \(\sum_{m\le A}\tau(m)\ll AL\)，充分大的 \(H\) 支付这些损失。余项中 \(k_b{\cal K}_d={\cal K}_{bd}\)，故得 (7)。当 \(J_a,J_b\) 同取 (1) 的整段时，两个 \(T(R)\) 之差在每个充分大的偶数上是否为 \(o(A)\) 仍待证明。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_268.py</code>。小整数窗口中，原方程的 2,419 个非零除数标签按剩余类和按 \(c\) 合并的两种计数完全一致，保留了两枚对数的素数标签。另有 2,315 组双根和 2,304 组有理数本原导子分解通过复算。254、258、267 的脚本也已通过。在锁定的 Lean 4.36.0 环境中，从 lean 目录运行 <code>lake env lean ../collab/codex/PrimePairMobiusWindow.lean</code>。七条局部恒等式和指数引理通过编译，公理输出只涉及 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。式 (2)、(3)、(7) 的渐近界由上文的书面证明给出。[复算脚本](check_268.py) · [Lean 引理](PrimePairMobiusWindow.lean) · [复验环境](../../docs/reproduce.md)
