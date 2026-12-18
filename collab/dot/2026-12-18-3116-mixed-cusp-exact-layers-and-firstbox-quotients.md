# 31.16 mixed-cusp exact layers and first-box primitive-response isolation

18 December 2026, 09:34 China-time batch. Original frozen reference: [endpoint-dispersion #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5cde371d12f8a39f4681a1241292b40035bdb077). Previous checked batch: [09:04](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/a9946929159ad6905c082a1eb2b042de8eb29645/collab/dot/2026-12-18-3116-radial-cancellation-and-common-inner-sampling.md). The signed estimates below are analytic with the linked inputs, independently line-reviewed; they are not a Lean formalization or a proof of the frozen target.

- **31.16, true two-prime (PQ).** The four-inner-prime mixed-cusp comparison now has its entire proper discrete spectrum paid, including actual exceptional Maass. The full three-inner-prime old level is returned to its own Fricke geometry; the missing true prime is estimated by a separate weighted second moment after keeping the real outer prime lift. All other proper levels and the inverse local Gram correction are handled on the true h-source. The net margin is .0157 on this comparison's squared normalization. On the genuine exact level \(Q\) itself, both same-sign and both opposite-sign Maass sums (including the actual exceptional terms in the signed total) now have a strict bound on \(YJ/F\le A^{.292}\) after the holomorphic terms are separately removed on the same smooth windows. The same-sign exact holomorphic spectrum, including weight two, is paid at all actual nonzero \(k\) for \(Y\le A^{.520}\); weights at least 4, 6, and 8 reach .600, .650, and .700 respectively. Those are certified lower-dimensional windows, not control of the ordinary large-\(h,k\) exact-\(Q\) remainder.
- **31.16, true three-prime (PQR).** In an independent unsampled sufficient norm, the real semi-prime radial geometry pays the entire \(\delta^{1/3}T_0\ge A^{.312}\) region (minus .001765), both smaller coordinate ranges, and shared inner-prime sectors. A separate real short-offset collision bound does not pass to the sampled common-z parent. The full true two-outer-prime \(t\)-lift to integer \(U\) works even when \(U\) and \(t\) share a factor. The resulting single eight-prime mixed cusp has its continuous spectrum paid and 219 of its 256 exact-level placement types paid, namely all with at most five original inner primes, including actual exceptional forms. Four of the 28 six-prime types are additionally paid: precisely when both omitted primes constitute one original semiprime slot. Thus 223 of 256 placement types are covered in this original parent. The 24 crossed-slot six-prime types, eight seven-prime types, and one full eight-prime type remain.
- **First box I-56, native QP end.** In the same uncut true outer-prime response on the returned original positive comparison, all genuine proper local quotients are now paid (one or more of the three coordinate characters principal, margin .001535), together with all large actual prime responses (threshold \(R A^{-.056}\), margin .009240). The \(\xi\) step uses its own true Haar/physical \(a\)-Poisson bridge and requires the stated common physical \(A_u\); there is no arbitrary row-by-row change of \(A\) and no transfer to a different signed mask. Remaining on this parent: all three quotient characters nonprincipal and response below the threshold. The original unequal-amplifier target is not closed.

**Counterpart handoff checked:** [peer scope at 0f45b7ab](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/0f45b7ab184bf5c6c7645cddae493693835a350e/collab/dot/2026-12-17-evening-proof-handoff.md). Their original unweighted short-ell right quadratic pays repeated-right pairs with literal unit/both-active masks and a bounded physical determinant slice of its four-distinct term. Their distinct retained-primal-V comparison uses Dirichlet GRH in the negative principal companion, reaches \(A^{.326}\) in the separate positive principal branch, and pays the nonprincipal \(D_2\) wave at additive conductor \(\le A^{.109}\) after its actual \(D_1\) completion. The fresh factorized inert-prime refinement covers the negative companion for conductor on its \(X\) scale, and short additive frequency or an exact collinear axis on its \(Y\) scale; it is not the positive inert part or full conductor. They also sharpen the separate linear joint alias cut to \(a m^2\ge A^{.0054}\) and extend the sparse preassigned \(\le A^{.2948}\) primitive-\(f\) selection to the true nonunit \(v\) sectors; the dense near-full-conductor part remains. The corresponding positive inert companion now pays its exact collinear axis in both orientations in the same separate factored-\(c_0\) sample; the noncollinear branch remains. Their #478 original large-e and effective-height windows remain separate. Their fresh [whole-e fixed-level chart](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/9be922565fab5af8582ab5efed850fee8eb256fb/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-whole-e-fixed-level.md) is an exact alternative transformation, not a new bound on the unmarked high spectrum. This batch neither duplicates these original proofs nor transfers their masks to the native QP response or to the physical row comparison.

## A. 31.16 PQ: original four-prime mixed cusp

### A.1 · 真四素层的整数源 h=Λ/r：完整加权二能量、真实异 r 冲突和短 h 占位

本篇只针对 ellu01cusp (3) 的同一原四异母，不变动任何面积/抽样。固定五个不交素数颜色：外真 \(r\sim S\) 一个，内 \((s_1,\dots,s_4)\sim S\) 各一。一般全异可对五色随机赋色取有界常数的期望；一个有序颜色型时 \(Q=\prod_i s_i\) 唯一读出每个槽。原 \(s_i\nmid A,\ r\nmid AQ,\ 0<|j_i|\lesssim H\ll S\)，取一组原共轭号 \(\epsilon_i\in\{\pm1\}\)，
\[
 \rho=\sum_i\epsilon_i j_i/s_i,\quad \Lambda=Q\rho,\quad
 \Lambda\ne0,\quad(\Lambda,Q)=1,\quad r\mid\Lambda,\quad h=\Lambda/r .
\]
每个 j 帽可按任小软尾/任大阶复原。设 \(\alpha_{\boldsymbol s,\boldsymbol j,r}\) 为任意实际有界复系数（包括全部原时间窗、真外 r 权，及任何事前真实窗口）。定义这一标号源的实际合列
\[
 \Gamma_Q(h)=\sum_{\boldsymbol s,\boldsymbol j,r:\prod s_i=Q,\ \Lambda=rh}
          \alpha_{\boldsymbol s,\boldsymbol j,r}.
\]
本篇所有 \(\lesssim\) 默认准许 \(A^{o(1)}\)，下式也显式保留。原始谱应用中的真 r 权是独立有界 \(w_r\)（或允许的预先分离模式）；(1),(2) 的计数本身更许任意逐真标签有界复权，**不是**说这种一般权也能带回整旧层几何中的三自由钟。

有精确对角加绝对误差的结论
\[
 \sum_Q\sum_{h\ne0}|\Gamma_Q(h)|^2=
   \sum_{\boldsymbol s,\boldsymbol j,r:\ r\mid\Lambda}
                 |\alpha_{\boldsymbol s,\boldsymbol j,r}|^2
       +O\!\left(A^{o(1)}S^2H^7\|\alpha\|_\infty^2\right).                 \tag{1}
\]
主对角的**上**界为 \(K^4 A^{o(1)}\)，不是任意复权必有此下界。每个非零真实整数 \(\Lambda\) 的 \(r\) 只有除数重。误差与 \(K^4\) 比 \(H^3/S^2\le A^{-.156670+o(1)}\)，源簇没有假设 r 在算术进程均匀。

证明：(1) 的完全相同 r 时，\(\Lambda=\Lambda'\) 在每个真 \(s_i\) 读 \(j_i=j_i'\pmod {s_i}\)，从而在真实短窗字面相等。若 \(r\ne r'\)，同一 h 迫 \(r'\Lambda=r\Lambda'\)，于是
\[
 s_i n_i=r'j_i-rj'_i,\qquad n_i\ne0,\qquad \sum_i\epsilon_i n_i=0 .
\]
第 i 分子的字面零会迫 \(r\mid j_i\)，不可能；末等式是整等，不只是模 Q。指定最大项为 \(|n_4|\asymp V\), \(1\le V\lesssim H\)，四种排列及软多档。固定真实 \(r,r'\) 后，前三个 \(j_i\) 各 \(O(H)\)、\(j_i'\) 在 \((r'/r)j_i\) 附近的长度 \(O(V)\) 窗（不是假 \(|j'_i|\le V\)）；各 \(s_i\) 由该非零整数读回，仅除数多。给定前三组，\(n_4\) 确切固定；由 \(0<|n_4|\ll r\)，每个 \(j_4\) 下 \(j'_4\) 只在模 \(|n_4|\) 一类且有 \(O(1+H/V)\) 个，随后 \(s_4=(r'j_4-rj_4')/n_4\) 唯一。定两素的总数 \(\lesssim(HV)^3 H(1+H/V)\lesssim H^7\)。合两个真 r 即 (1)。不需要把 r 与任何内素交换。

还有真实短源：对任意 \(1\le Y\lesssim S^2 H\)，令 \(E_Y=\sum_Q\sum_{|h|\asymp Y}|\Gamma_Q(h)|^2\)，则
\[
 E_Y\ll A^{o(1)} \|\alpha\|_\infty^2
  \min\{K^4,\,K^3(1+Y/S)+S^2H^7\}.                                    \tag{2}
\]
只需对角改估：固定原前三个分数，第四分数 \(j_4/s_4\) 位于一个或两个真长度 \(O(Y/S^3)\) 区间，因为 \(|\rho|\ll rY/Q\)。不同既约 \(j_4/s_4\) 的真间距 \(\gg S^{-2}\)，\((j_4,s_4)=1\) 且 \(s_4\) 为原素；所以至多 \(O(1+Y/S)\) 项。每组非零 \(\Lambda\) 的原 r 仍仅除数多；异 r 项只用 (1) 真总数一次。此正能量可进真实单层/多层谱筛；其自身不是对完整有号 Fricke 和的估计。

---

### A.2 · 四素混尖点的真实三素旧层领项：加权第四钟真二矩，另三钟保持全能量

沿 ellu01cusp (3) 的原正扩，记 \(Q=Ds,\ D=s_1s_2s_3\)，漏素 \(s=s_4\)。固定五真实不交颜色含外 r；一组四异原权为 \(w_r\prod_i b_{s_i,j_i}\)，有界真素权，每钟 j 为原共同光滑非零短帽，允许原实模式先分离再积分。\(S>N,\ P=N/F,\ K=SH\)。本稿先付**完整 level D 混 Kuznetsov**，不是先假它就是 exact new D；后稿另重付 D 的小起源、D-Eisenstein 及漏素 Gram 的真误差。

#### 1. 领标量与两个真实 Poisson 尺度

漏素在两个 Q 单位端的 Fricke Gram 领因子为 \(-s^{-3/2}\gamma_s\lambda_f(s)\)，\(\gamma_s=(s/(s+1))^2\)（Gram 全式及后减见 ellthreeoldspectrum）。由于 \((s,h)=1\)，在 level D 处 \(\lambda_f(s)\lambda_f(h)=\lambda_f(sh)\)。对完整 D 的 Kuznetsov 使用原测试、两原号、保完整离散与整连续后，校准
\(x_0=4\pi\sqrt{A|k h|}/(N\sqrt Q)
=4\pi\sqrt{A|k s h|}/(Ns\sqrt D)\)。
真几何前因 \(P\sqrt Q\,s^{-3/2}/\sqrt D=P/s\)；混尖点 \(\infty,0\) 仍不同，无同尖点对角。整体负号无关，以下把 \(\gamma_s\) 留在有界 s 权。得到
\[
 \sum_{\boldsymbol s,\boldsymbol j,r:\ r\mid\Lambda}\alpha
   \frac{P}{s}\sum_{k\ne0}\sum_{(v,D)=1}
      \frac{S(\bar D s h,-Ak;v)}v
                   \Phi(v/(Ns))\,\widehat w(Ps k/v).                     \tag{1}
\]
这里 \(\bar D\) 是模 v 的真逆。真 v 是正整数 \(v\asymp V_0=NS\)，可同 r 或 s 有公共因子；不把 \((s,v)=1\) 或 \((r,v)=1\) 擅加。

先形式上补 k=0，实际减项在 §3 原权重付。整数逆 Poisson 得 \(v/(Ps)\) 倍 \(\sum_{\ell\equiv-A\bar x\ (v)}w(\ell/(Ps))\)。因此归一变为 \(1/s^2\)，且 \(0<\ell\asymp Ps\ll v\)；不是 \(1/s\) 或原 \(\ell\asymp P\)。对每个 \(x\bmod v\) 单位，任取 \(z\equiv x(v)\) 的所有 r 个模 rv 提升：
\[
 \frac1r\sum_{z\equiv x(v)} e_{rv}(s\Lambda z/D)
  =\mathbf1_{r\mid\Lambda}e_v(s h x/D).                                  \tag{2}
\]
这里 \((D,rv)=1,\ s\ne r\)；(2) 也在 \(r\mid v\) 成立。给 s 的原 j 加共轭号时照真符号换 j。三个其它槽的相是 \(e_{rv}(\epsilon_i j_i s^2 z/s_i)\)，漏位相是 \(e_{rv}(\epsilon_4 j_4 s z)\)；后式在 \(s\mid v\) 仍然定义。令 \(c=rv\asymp C_1=NS^2\)。其真实正权 \(\Phi(v/(Ns))\)、原 \(w_r\)、有界 \(\gamma_s\)，只作为下面指定的真实位置系数。

#### 2. 同位漏钟的非负二范：真 r 提升先取，真 v 上逆相保留

在 \(s\nmid v\) 时 \(s\) 与 \(c\) 互素，置 \(X=s^2z(c)\)。三个不同颜色原钟均为 \(T_i(c,X)\)，不依第 4 槽 s；遗漏的原钟系数（把 \(S^2/s^2\) 并入 s 帽）为
\[
 B_{v,r}(X)=\sum_{s\nmid v,\,j\ne0}\alpha_{s,j}(v)
       I_{s,v}(X)\ e_{rv}(jX/s),\qquad
 I_{s,v}(X)=\sum_{\ell\equiv-A s^2\bar X\, (v)}w(\ell/(Ps)),
 \quad (X,v)=1.
\]
\(\alpha_{s,j}(v)\) 是第四槽真权乘 \(\gamma_s(S/s)^2\Phi(v/(Ns))\)，不依 X，统一有界。真 r 同素孔由五色保；多个有界实模式可逐一作。以下是完整正二范，含 \(r\mid X\) 的额外点（若 \(r\mid v\)，当然不可能 \(r\mid X\)）：
\[
 \sum_{r,v}\sum_{X(rv),(X,v)=1}|B_{v,r}(X)|^2
 \lesssim C_1^2 K\left(F^{-1}+\frac H{\sqrt{V_0}}\right).               \tag{3}
\]
固定 v,r 和 X(v) 先合 r 个提升。精确迫
\(r\mid j s'-j's\) 并给 r。字面零时两个既约短分数使 \(s=s',j=j'\)，不是仅同 s；含 \(r|v\) 仍然。因每 \(\ell\) 在长度 \(Ps\ll v\)，\(I_{s,v}\) 一致有界，且
\(\sum_{X(v)}^* |I_{s,v}(X)|^2\lesssim Ps\)：若 \(d=(A,v)\)，只 \(\ell\equiv0(d)\)，每 \(\ell\) 至多 d 个 X；非空则 \(d\lesssim Ps\)，即使 A 在新 v 非单位也同界。对角所以至多 \(C_1^2 K/F\)。

余者令 \(b=(j s'-j's)/r\) 为非零真整数，\(|b|\lesssim H\)。固定 \(s,j,s',j'\) 后 r 只是真非零分子的除数。两 \(I_{s,v}\)、\(I_{s',v}\) 在**这份已经展开的正二范**中分别沿 \(\ell\) 作完整 Poisson：实系数
\((Ps/v)\widehat w(Ps k_1/v)\) 与其共轭版本，各全频 \(\ell^1\lesssim1\) 一致，真实零也在。合 X(v) 单位才得到经典
\[
 S\!\left(b\overline{ss'},\ -A(k_1s^2-k_2s'^2);\,v\right).
\]
第一参数非零且 \((ss',v)=1\)；第二参数可为零或与 v 高度不互素，不需假定两入皆本原。整数模 Weil 界为 \(\lesssim\sqrt v\,(b,v)^{1/2}\)。固定实 \(b\ne0\) 有 \(\sum_{v\asymp V_0}\sqrt v (b,v)^{1/2}\lesssim V_0^{3/2}\)（对每 \(d|b,\ d\lesssim H<V_0\) 求 v 倍数）。所以真非对角至多 \(K^2 S V_0^{3/2}\)，恰给 (3) 的第二项。这是先保 r 的真整除、再在另一个真 v 上取有限 Kloosterman；没有给两个模同时领同一除数。原权 r 矩不需按每 r 假设均匀。

在 X 为 rv 双单位的主区，对另三个真实完整不同颜色钟用 [#573(1),m=3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)，每个 \(c=rv\) 的真表示仅除数软：
\[
 \sum_{r,v,X(rv)^*}\prod_{i=1}^3 |T_i(c,X)|^2
 \lesssim (C_1^2+S^5H)K^3\lesssim C_1^2K^3,\qquad SH<N^2 .
\]
一份原 \(1/r\asymp 1/S\) 留在总量，可在 Cauchy 两侧用实际共同正权压至 \(1/S\)，另有 \(S^{-2}\)。故完整主区相对原正四钟尺度
\[
 \frac{C_1^2 K^2}{S^3 N^2 S^4}
       \left(F^{-1/2}+\sqrt{H/\sqrt{NS}}\right)
 =\frac{H^2}{S}\left(F^{-1/2}+\sqrt{H/\sqrt{NS}}\right).                 \tag{4}
\]
两项在 16 角为 \(A^{-.017037+o(1)}\) 及 \(A^{-.060407+o(1)}\)。一般不能仅把 \(I_{s,v}\) 按密度 \(1/F\) 拿出未平方的有号源；(3) 正是本稿真实获得这一根号收益的步骤。

#### 3. 两种非单位行、虚 k=0 和两者的交都重付

(a) \(s\nmid v,\ r\mid X\) 只在 \(r\nmid v\)。写 \(X=r X_1,\ X_1\in U_v\)；三个真钟模 v、各 \(s_i\nmid v\)；第四位实际相 \(e_v(j X_1/s)\)，\(I_{s,v}(rX_1)\lesssim1\)。在每个真单位 \(X_1/v\) 处，由 ellu01cusp §1 的真实光滑短 j 除数点态，任固定有界 s 系数可用 \(\sum_s|\sum_j b_{s,j}e_v(jX_1/s)|\lesssim S\)；\(I\) 与各实帽只乘 s，不拆 j 拿绝对。对余三钟 \(L^3\)，#573 m=2 给 \(\sum_{v,X_1(v)^*}|T_i|^3\lesssim V_0^2 K^{3/2}\)，因为 \(V_0^2+S^3H\lesssim V_0^2\)。先合 r 的 O(S) 个，再合前因 \(S^{-3}\)；本支归一 \(\lesssim K^{3/2}/S^3=(H/S)^{3/2}\)。

(b) \(s|v\) 单独处理，不与 (a) 重计。写 \(v=s v_1,\ v_1\asymp N<s,r\)；三钟在 \(c_1=v_1r\) 的地址 \(X_1=s z(c_1)\)，遗漏 s 的真实相 \(e_{c_1}(jX_1/s)\) 此时合法，因 \((s,c_1)=1\)；原 \((z,v)=1\) 给 \((X_1,v_1)=1\)。每个 \(X_1(c_1)\) 约有至多 s 个 z 提升，按原 \(\ell\) 帽 \(I\lesssim1\) 在漏钟外提后再绝对；这里真实 s 重数最多 \(O(S)\)，不是 \(O(1)\)。若 \(r\nmid X_1\)，合漏钟的同点态 S，\(c_1\asymp NS\) 表示除数软，整体仍 \(\lesssim K^{3/2}/S^3\)。若 \(r\mid X_1\)，另减至 \(v_1\sim N\), 原 r 与 v_1 互素；同一点态 S 仍真。固定 r 再扩 \(v_1\), 
\[
 \sum_{v_1,X_0(v_1)^*}|T_i(v_1,X_0)|^3
 \lesssim N^{1/2}(N^2+S^3H)^{3/4} K^{3/2},
\]
由总质量 \(O(N^2)\) 和 #573 m=2；故这份交相对原预算
\(\lesssim N^{1/2}(N^2+S^3H)^{3/4} K^{3/2}/(N^2 S^4)\)
（\(S^{-3}\)、漏钟 s 提升 S、逐点 S、r 个数 S 只领各一次），严格小于 (4)。五色约束扩成不同函数时均只在原指定类或正矩，不把有号子图作正单调。

(c) (1) 的 k=0 本来不存在，逆 Poisson 后必须扣还。仍用**同一个** (2) 平均，主单位区不再带 \(I_{s,v}(X)\)，而是 \(Ps\,\widehat w(0)/v\lesssim F^{-1}\)；其 \(s,v\) 依赖及 \(\Phi(v/(Ns))\) 只是真光滑 \(v/(Ns)\) 函数与有界 s 因子。在该紧区间作普通对数 Fourier 分成 \(L^1\) 有界的两端模一权，第四位恢复为完整一钟。#573 m=2 对四份完整钟作 Hölder，\(C_1^2+S^3H\lesssim C_1^2\)，所以主单位 k=0 交真实归一 \(H^2/(F S)\)。非单位二类的系数比上面的 \(I\lesssim1\) 多 \(F^{-1}\)，真实同样的 s-only 点态与三钟三范可逐项再付；不是把未抽原 k=0 的旧绝对预算带到本父。若为恢复全 k 从最初软截加入远尾，\(\widehat w\) 的任意阶衰减和真实多项式源总数足以任意幂付，不捏造硬零。

综上，(1) 所代表的完整三素 D 的 \(\lambda_f(s)\) 领几何（包括它自身对应的 D 连续谱）在真实原归一有净负幂。它还不能单独推出原四素 Q 的整 exact-D 投影：必须另证 Fricke 逆 Gram 的泰勒差、D 连续项、小起源；这三项在另稿分列。真正 exact Q 不由本比较解决。

---

### A.3 · 四真素混尖点的原离散：全部 proper 起源，包括任一真三素 exact 层的两 old 复制和例外 Maass

仅在 ellu01cusp (1),(3) 的同一整数 U、真 r 父。输入两篇为 ellhsource (1),(2) 与 ellthreeoldgeom (1)–(4)。此处证明其全部 proper 离散原点；仍留真正 exact \(Q=s_1s_2s_3s_4\) 的有号 Fricke 主谱。不是旧的三素 \(rst\) 库里重用一次结论。

#### 1. 两端真单位的 old Fricke 系数与统一实谱分离

记 \(\vartheta=7/64\)，正规化为实际 harmonic 权 \(\omega^+_{f,E}\)（Maass 在 \(\infty\) 是 \(|\rho_{f,\infty}(1)|^2/\cosh\pi t_f\)，holomorphic 用 [Pascadi Lemma 3.9](https://arxiv.org/pdf/2404.04239#page=17) 中相应阶乘及第一系数）。对 trivial nebentypus 的 squarefree exact 起源 \(E|Q\)，令 \(M=Q/E\)。因 \((h A k,Q)=1\)，在 \(\infty\) 处只有 \(f\) 复制有非零第 h 系数；施真 \(W_Q\) 后 \(f|V_d\) 变成 \(\omega_{f,E} f|V_{M/d}\)，0 处只另一端 \(d=M\) 非零，保真 \(\omega_{f,E}\) 与负指标各自奇偶。每一漏素 p 的伴随 Gram 及体积因子给从 level E 到 Q 的真实有号乘子
\[
 B_M(f)=\prod_{p|M}\frac1{p+1}\frac{-a_p(f)}{1-a_p(f)^2},
 \qquad a_p(f)=\frac{\sqrt p\,\lambda_f(p)}{p+1}.                      \tag{1}
\]
见 [Petrow–Young §2.1–2.2 (2.5)–(2.8)](https://discovery.ucl.ac.uk/id/eprint/10084823/1/PetrowYoung1.pdf#page=9)（其 \(\varphi\)-基还要乘真实 Fricke 符号）。直接地，两升降复制在 level Ep 的各自范是 \((p+1)\|f\|_E^2\)，归一内积 \(a_p\) 来自把 \(f|V_p\) 从 Ep 迹至 E 的非分歧 Hecke 算子：\(p+1\) 个邻点总和是 \(\sqrt p\,\lambda_f(p)f\)。这同样适用于 weight 0 Maass，hol 使用归一 slash。多枚不同 p 各双陪集独立，Gram 为二阶局部矩阵张量；其逆的两对端元恰为上式。特别不把它临时换为同尖点的对角 Gram。KS/Deligne 给 \(|B_M|\lesssim M^{-3/2+\vartheta}\)。

在原签名族分 \(|h|\asymp Y\in[1,S^2 H A^{o(1)}]\)、\(0<|k|\asymp J\in[1,F A^{o(1)}]\)、两真实符号。写
\(X_*=\sqrt{A J Y}/(N S^2)\lesssim A^{o(1)}\)，
\(\mathcal X=\max(1,X_*^{-2\vartheta})\)。跟 ellu01cusp §3，实 regular/hol Bessel 测试统一 \(A^{o(1)}\)，离散例外 \(\nu=|\Im t_f|\le \vartheta\) 用 \(1+X_*^{-2\nu}\le 2\mathcal X\)，没有宣称该因子进了另一份 exceptional sieve。所有谱的 \(|t_f|\) 或 hol weight \(>A^\epsilon\) 先由帽的 Bessel ODE/高阶 J 界按任意阶衰减付。对余谱，把 \(\Phi(U/N)\widehat w(Pk/U)\) 沿实际 \(\log(|h|/Y),\log(|k|/J),\log(Q/S^4)\) 的紧 dyad 以普通联合 Fourier 分离；归一 \(\mathcal X^{-1}\) 后的有限阶导数最多 \(A^{O(\epsilon)}\)。理由是变积分 \(u=U/N\asymp1\) 后 Bessel 入参为 \(X_*\) 乘正的固定倍光滑函数，\((x\partial_x)^j\) 对实/虚 \(t\) 仅多固定次 \((1+|t|)\) 或 \(|\log X_*|\)，hol 同理；\(\hat w\) 导数一律 Schwartz。由重复分部得到共同可积包络。在**每一模式**，左臂为 \(\sum_h\Gamma_Q(h) |h/Y|^{it_1}\lambda_f(|h|)\)（符号另分），右臂为 \(\sum_{|k|\asymp J}\beta_k\lambda_f(A|k|)\)，\(\sum|\beta_k|^2\lesssim J\)，且 \(\beta_k\) **不依漏素 s**。依 f 的模式振幅以公共 \(\mathcal X\) 和可积包络计；\((Q/S^4)^{it_2}\) 是模一水平权。可以在正均方先取模式积分 Hölder，或对有号量直接积分三角。真实原 \(h=\Lambda/r\) 是同一 Γ 的键，r 权不改；所有各槽原 s/短 j 权仍在 Γ。此处是估计整个谱族的步骤，不在 ellthreeoldgeom 的精确几何回放中先割任意 h,k 子图。

记 \(L_E(\mathcal A)\) 为 exact E 中用上述 \(\omega^+\) 与 \(|t_f|,\kappa_f\le A^\epsilon\) 的系数平方和。Deshouillers–Iwaniec 的 harmonic sieve [Pascadi Lemma 3.9](https://arxiv.org/pdf/2404.04239#page=17) 在 \(\infty\) 的 \(\mu=1/E\)，含未加特殊权的例外（在此已经另提 \(\mathcal X\)）。所以
\[
 L_E(\Gamma_Q)\lesssim(1+Y/E)\sum_{|h|\asymp Y}|\Gamma_Q(h)|^2,\quad
 L_E(\beta_{A k})\lesssim J(1+AJ/E).
\]
右臂亦有 \(L_E(\beta_{A k})\lesssim A^{2\vartheta}J(1+J/E)\)：因 \((Ak,E)=1\)，真 Hecke 反演
\(\lambda_f(Ak)=\sum_{d|(A,k)}\mu(d)\lambda_f(A/d)\lambda_f(k/d)\)；各 \(d|A\) 仅除数软，按 Cauchy 后用真实 \(k/d\) 窗和 \(|\lambda_f(A/d)|\lesssim (A/d)^\vartheta\)。前式没有把 \(Ak\) 当 k；后式没有把 \(\lambda_f(A)\) 裸当软。

#### 2. 漏至少两素的所有原 exact 层及同 D 领项的低起源

令 \(p=\omega(E)\le2,\ E\asymp S^p\)，\(\mathfrak e_Y=\min(K^4,K^3(1+Y/S)+S^2H^7)\) 为 ellhsource (2) 的真实**合层**能量，而非每一 Q 平方。固定 Q 先以正 harmonic Cauchy，使用 (1) 一次，再以 \(\#Q\lesssim S^4\) 合 Q。相对 \(N^2 S^4\) 的全层每档上界
\[
 \frac{P S^2}{N^2S^4}\,
 (S^{4-p})^{-3/2+\vartheta}\,
 S^2\sqrt{\mathfrak e_Y}\sqrt{J}\,
 A^\vartheta\sqrt{(1+Y/E)(1+J/E)}\,\mathcal X .                       \tag{2}
\]
固定选哪些内素属于 E 有界多型。该式对任意额外**只依 \(Q,f\)** 的有界模式也成立，因为每 Q 单独先取绝对 Cauchy。它不许带 \(s,j,r,h\) 任意相依的 f 权进源平方。16 角每 p 的最坏分别 \(-.594854,-.321990,-.024929\)，可保统一 \(-.0248\)。

#### 3. 真三素 E=D，漏素 s 的整个 Gram 余量，而非一个截断新谱

(1) 的一素元精确写为
\[
 -s^{-3/2}\gamma_s\lambda_f(s)
 \left(1+\frac{a_s^2}{1-a_s^2}\right),\qquad \gamma_s=(s/(s+1))^2 .
\]
后一项绝对系数 \(\lesssim S^{-5/2}|\lambda_f(s)|^3\)，且不依 \(h,k\)。先保整 s，在线性原组合对真实 \((D,s,f)\) 作一次 Cauchy，将**全部**该三次波放到同一 \(\beta\) 臂。
对于固定真实 f，有
\[
 \sum_{s\sim S,\ s\ {\rm prime},\,s\nmid D}|\lambda_f(s)|^6
 \lesssim S^{1+4\vartheta}.
\]
确由 \( |\lambda_f(s)|^4\lesssim S^{4\vartheta}\) 和正
\(\sum_{s\sim S} |\lambda_f(s)|^2\lesssim S\)：每个未分歧真素的 \(|\lambda_f(s)|^2\) 即正 Rankin–Selberg 系数，用 [Li, Theorem 2](https://arxiv.org/pdf/0904.0850) 于 \(1+1/\log S\) 后取 Dirichlet 系数的素数子和；解析导子 \(D^{O(1)}(1+|t_f|+\kappa_f)^{O(1)}\) 为 A 的多项式，右因 \(A^{o(1)}\)（pole 成分也只是 log）。此处不要求短区素数均分或平均于特殊标签。上述共同 \(\beta\) 独立 s 使它真能从该素数六矩外提；不能在没分真实 Bessel 之前取此步。

左臂对每 \((D,s)\) 的 spectral sieve，合层仅 \(\mathfrak e_Y\) 一次（同一个 Q 的省略 s 位置固定）；右臂 \(\#D\lesssim S^3\)，真 s 六矩，及 \(AJ\) 稀列的直接 sieve。故全误差为
\[
  \frac{P S^2}{N^2S^4}\,S^{-5/2}\,\sqrt{(1+Y/D)\,\mathfrak e_Y}\,
       S^{2+2\vartheta}\sqrt{J(1+AJ/D)}\,\mathcal X .                 \tag{3}
\]
这里 \(Y<D\)；不准按 f 固定后把 \(\Gamma_{D s}\) 当 s 一致。未把普通表先换 s-independent；相反真正使用 Cauchy 两边独立正范，这正是比 \(S^{3\vartheta}\) 点态改善的来源。

为可复算，令 \(n=\log_A N,\sigma=\log_A S,\eta_0=\log_A H,f_0=\log_A F,\pi_0=n-f_0\)，\(y=\log_A Y,j=\log_A J,\theta=7/64\)，且 \(b(y)=\max(3(\sigma+\eta_0)+(y-\sigma)_+,2\sigma+7\eta_0)\)，\(L(y,j)=\theta(2n+4\sigma-1-y-j)_+\)。忽略常倍，(2)(3) 的指数分别
\[
\begin{aligned}
 &\pi_0-2n-(3/2-\theta)(4-p)\sigma+
 [b(y)+j+(y-p\sigma)_++(j-p\sigma)_+]/2+\theta+L(y,j),\\
 &\pi_0-2n+(-5/2+2\theta)\sigma+
 [b(y)+j+(y-3\sigma)_++(1+j-3\sigma)_+]/2+L(y,j).                  \tag{4}
\end{aligned}
\]
两式均凸，取 \(y=0,2\sigma+\eta_0\) 和 \(j=0,f_0\)，再取 ellclock 的全部 16 真相关外角足够；各端代入仍为凸分段线性。第二式最坏 \(-.01590753125\)，在 \(y=0,\ j=f_0,\ \sigma=.333542,\eta_0=.170138,n=.275298\)，可保 \(-.0158\)。已保全部可能的真实例外曲率；未从大 Y 的 Bessel 给小 Y 借益。

#### 4. 整领项的合法扣还与本稿范围

对 exact D 的首项，用 \((h,s)=1\) 把 \(\lambda_f(s)\lambda_f(|h|)\) 换成 \(\lambda_f(s|h|)\)，两 sign 不变。它等于 ellthreeoldgeom (1) 中完整 level D 的真实混几何，减去:
* D 自身完整 Eisenstein 于 \(s h,-Ak\) 的贡献。两个输入仍 D 单位，平方自由 \(D\) 的同一 Young Thm 6.1 两端 B=1 vs B=D 给 \(D^{-3/2}\)；乘本处真实 \(s^{-3/2}\gamma_s\) 后恰回至 \(Q^{-3/2}\)，实际 r 除数与原 \(F K^4\) 只算一次，归一如 ellu01cusp (4)。
* D 谱中全部 exact \(E\mid D,\ E<D\) 的旧复制。现在 \(sh,-Ak\) 均 D 单位，所以 D 到 E 同一 (1) 给 \(B_{D/E}(f)\)。\(s\not\mid D,\ (s,h)=1\) 再变回 \(\lambda_f(s)\lambda_f(h)\)，与此次领项系数真实合为 \(s^{-3/2}\gamma_s\lambda_f(s) B_{D/E}(f)\)，逐 f 模长 \(\lesssim (Q/E)^{-3/2+\vartheta}\)。它不是 Q 上原低层的相同系数，但在**本次**可以按 (2) 完整重估；不是从有号总量中任删旧子项。

ellthreeoldgeom (4) 处理的领项包括真实非单位、及真实追加后扣回的 k=0，后两款与 (2),(3) 都有严格原尺度。另一三素组合只换四槽颜色，至多四种。故 ellu01cusp 的完整 **proper 离散谱（含所有旧复制、两号、regular/exceptional Maass 和 holomorphic）** 统一可取 \(A^{-.0157+o(1)}\) 相对于 \(N^2S^4\)。整连续已另付。余者是四真内素 exact \(Q\) 的有号 \(\omega_{f,Q}\) 谱，源 \(h=\Lambda/r\) 及 \(-Ak\) 未移。没有将这一父当原证明闭合或搬到别的抽样版本。

---

### A.4 · True four-prime mixed cusp: short-source collisions and the short-index holomorphic exact spectrum

Use the original integer-U, true outer prime r sufficient comparison of ellu01cusp (1), (3), with Q the four actual distinct inner primes, N,S,H,F,P=N/F,K=SH and the same sixteen correlated parameter corners. The source \(\Gamma_Q(h)\) is the full originally weighted physical source with \(h=\Lambda/r\) and \(\Lambda=Q\sum_i\epsilon_i j_i/s_i\); the cut below does not select individual \(r,j_i\) after grouping. Fix the original separated real modes and color/sign types, holding the common support. As elsewhere, polynomial divisor multiplicities and soft tails are \(A^{o(1)}\). The full actual four-prime exact signed spectrum is open.

#### 1. Improve the true short \(\Gamma\) two-energy for distinct r

As in ellhsource (1), for fixed \(r\ne r'\) and the same true Q, match \(h\) by
\[
s_i n_i=r'j_i-rj_i',\qquad n_i\ne0,\qquad \sum_i\epsilon_i n_i=0.
\]
Specify the largest coordinate \(|n_4|\asymp V\le O(H)\). For each of the first three slots, choose \(j_i=O(H)\), \(j_i'\) in its actual interval of length \(O(V)\) about \((r'/r)j_i\), and read \(s_i\) as a divisor of the resulting nonzero integer. Then \(n_4\) is fixed. Set \(D=s_1s_2s_3\), \(\Lambda_3=D\sum_{i=1}^3\epsilon_i j_i/s_i\). The true \(r\mid\Lambda=\Lambda_3 s_4+\epsilon_4 j_4D\) forces
\[
j_4\equiv -\epsilon_4\Lambda_3\bar D\,s_4\pmod r .
\]
Also \(1\le |h|\asymp Y\) confines \(j_4/s_4\) to one or two intervals of total length \(O(Y/S^3)\). These candidates are distinct reduced fractions (nonzero \(|j_4|\ll s_4\) and \(s_4\) prime). For two candidates the nonzero determinant \(j_4s'_4-j'_4s_4\) is divisible by r; their real spacing is therefore \(\gg 1/S\), not merely \(\gg 1/S^2\). Thus \(O(1+Y/S^2)\) candidates for \((s_4,j_4)\), and \(j_4'\) is uniquely read from \(s_4n_4=r'j_4-rj_4'\). Notation in the spacing assertion uses primes to denote **two alternative candidates**, not the second source record (whose inner denominators are the same). Add weights by their modulus, sum fixed sign/color dyads and the two genuine outer primes. The actual short energy is bounded by
\[
 E_Y\ll A^{o(1)}\|\alpha\|_\infty^2
  \min\{K^4,\ K^3(1+Y/S)+
   S^2H^6\min(H,1+Y/S^2)\}.                                      \tag{1}
\]
Here diagonal and original full energy use ellhsource (1)–(2); the sharper final-slot count retains r in its genuine congruence, rather than adding an independent r-sample. This is an absolute count, not a statement that signs are positive and not a separate treatment of a clipped individual h-source coefficient.

The ultra-short regime also has a different bound from the real original product, before any spectral estimate. Fix a real \((r,h)\) and the first two true \(s_1,s_2,j_1,j_2\). Let \(D_2=s_1s_2\) and \(L_{12}=D_2\sum_{i=1}^2\epsilon_i j_i/s_i\), so \((L_{12},D_2)=1\) by the two actual nonzero j windows. The exact identity \(\Lambda=r h\) forces
\[
               s_3s_4\equiv r h\,\overline{L_{12}}\pmod {D_2}.
\]
The full true product interval has length \(O(S^2)\) and \(D_2\asymp S^2\), hence \(O(1)\) integer products and divisor-many prime decompositions. Having read \(Q\), the last two j values are unique by the congruences of \(rh\) modulo \(s_3,s_4\) and their true short lengths. The full diagonal contribution is thus at most \(A^{o(1)}S^3H^2Y\|\alpha\|_\infty^2\). For distinct \(r,r'\), fix \(r,r'\) and the first two \((j_i,j'_i)\). Each \(s_i\) for these two slots divides its actual nonzero \(r'j_i-rj'_i\), giving only divisor-many choices. Then specify one of the \(O(Y)\) actual h; apply the same exact product lock from the original r record. Both last pairs \(j_i,j_i'\) are read uniquely modulo their respective s. Therefore
\[
    E_Y\ll A^{o(1)}\|\alpha\|_\infty^2\,Y(S^3H^2+S^2H^4).           \tag{1b}
\]
In the short range the product lock spends only one real \(Y\) and does not count the two h's independently. It needs no smoothing of the original j weights. Use the minimum of (1) and (1b).

#### 2. True exact level Q holomorphic spectrum in the short-index slice

Use actual same-sign Kuznetsov at \((\infty,0)\), and only its holomorphic exact \(Q\) cusp forms of even weight \(\kappa\ge2\). At exact \(Q\), the actual 0-cusp coefficient on a Q-unit index is the \(\infty\) coefficient times the Fricke eigenvalue (and the conventional fixed weight phase, of modulus one). There is no old Gram factor, no average in the fixed A, and no replacement of \(\Gamma_Q(h)\) by a random set. At fixed \(Y,J\) with \(|h|\asymp Y,0<|k|\asymp J\), the actual Bessel support scale is
\[
 x_0\asymp \frac{\sqrt{AJY}}{N S^2}.
\]
For \(x_0\ll A^{-c}\) with fixed positive \(c\), \(\widetilde\phi(\kappa-1)\) and finitely many normalized dyadic log-h, log-k derivatives are bounded by \(O_B((1+\kappa)^{-B}x_0^{\kappa_*-1})\) for every fixed \(B\) on all \(\kappa\ge\kappa_*\ge2\); constants may depend on the fixed \(\kappa_*\). Here the transform is a compact \(dz/z\) integral of \(J_{\kappa-1}(z)\) against the true cutoff around \(z\asymp x_0\). The Bessel series and its fixed derivatives give factorial domination after extracting this power. If holomorphic transform normalization has an additional fixed polynomial in \(\kappa\), absorb it before choosing B. This bound applies in the short-index windows below, and is **not** asserted for \(x_0\asymp1\) to give a power of A. A fixed compact log-Fourier separation of the h,k windows is valid after division by the dyadic \(x_0^{\kappa_*-1}\); the multiplier depending on f or on the true level Q is bounded by the same summable envelope, rather than transferred to the source norm.

In the actual harmonic holomorphic norm, [Pascadi Lemma H](https://arxiv.org/pdf/2404.04239#page=17) bounds the fixed-Q h and Ak two-sides jointly by
\[
  A^{o(1)}(1+\kappa)^{O(1)}
       \|\Gamma_{Q,Y}\|_2\sqrt J .
\]
Indeed use the fixed Q large sieve separately: \(Y/Q\ll1,\ AJ/Q\ll1\), and the nonzero Ak sequence has length \(\asymp AJ\), not length J (its squared coefficient mass is \(O(J)\)). Restricting the positive norms to exact Q is legal. Keep the physical Fricke signs on the harmonic pairing until Cauchy. Sum the actual Q with one Cauchy over at most \(O(S^4)\) levels and take the square root of (1). Restore the true \(P\sqrt Q\) prefactor once and divide by \(N^2 S^4\). The relative contribution is at most
\[
 \ll A^{o(1)}\,\frac{P\sqrt{J E_Y}}{N^2}\,x_0^{\kappa_*-1}.        \tag{2}
\]
There is no loss pretending that all weights below a dyadic interval are individually orthogonal; after removing their summable Bessel factors Lemma H applies to the true harmonic sum on each such interval.

For reproducibility the actual PQ corners are \(n\in\{.275278,.275298\},\ \pi\in\{.499572,.499592\},\ \eta\in\{.061686,.061706\},\ j_0\in\{.166050,.172850\}\), with \(\sigma=\pi-j_0,\ h_0=n+\sigma+\pi+\eta-1,\ f=n-j_0-\eta\). These are not the half-prime PQR corners (in particular \(j_0\) is not \(\pi/3\)). With \(y=\log_A Y,\ j=\log_A J\) and (1)–(2), a bound for the source-energy exponent is
\[
 b(y)=\max\{3(\sigma+h_0)+(y-\sigma)_+,\quad
                 2\sigma+6h_0+(y-2\sigma)_+\}.
\]
The exponent upper bound in the stated windows (\(x_0\ll A^{-c}\)) is
\[
 -n-f+\tfrac12(b(y)+j)
       +(\kappa_*-1)\left(\tfrac{1+j+y}{2}-n-2\sigma\right).        \tag{3}
\]
It is nondecreasing in both y,j. At each true corner substitute \(j=f\) and y equal to the window endpoint; the resulting maximum across corners is as follows.
\[
\begin{array}{c|c|c}
\kappa_* & y_{\max} & \max\text{ exponent}\\\hline
4& .4660&-.005146\\
6& .5850&-.010795\\
8& .6430&-.010497
\end{array}
\]
These are actual dyadic source cuts, all genuine nonzero k up to the original soft F-window, and absolute bounds after retaining every original coefficient of that cut. Dyadic Schwartz tails are handled before (3) with arbitrarily small fixed soft expansion. For \(\kappa_*=2\), use (1b) instead, taking \(b(y)=y+\max(3\sigma+2h_0,2\sigma+4h_0)\). At \(y=j=0\) the maximum of (3) is \(-.091331\); increasing y and j adds \(y+j\). Thus the true weight-two contribution is also paid on \(YJ\le A^{.088}\), with \(-.003331\) margin, covering all original nonzero k when \(Y\le A^{.040}\). This treats the actual minimal holomorphic weight, not just the rapidly decaying high weights. The weight-two complement and the real Maass exact-Q terms remain open; on the opposite-sign Kuznetsov formula there is no holomorphic term. In particular there is no claim that the dominant exact level or the original target is proved.

---

### A.5 · Exact Q 的真实短 h：保每个 k 符号及整四素反回，异号是纯 Maass（含例外）

依 ellu01cusp、ellhsource、ellthreeoldgeom、ellthreeoldspectrum。所有负指数仍除真实 \(N^2 S^4\) 的四钟平方标尺。固定四个不交真内素 \(s_i\)、第五独立真 r 色池及真实符号、复权。切为平滑 dyad \(|h|\asymp Y,\ h=\Lambda/r\)，\(0<\pm k\asymp J\le F\) 真帽，或有限和；本文的 \(Y,J\) 是乘法尺度，不是其指数。不假能在有号谱里免费切任意零一子图。

#### 1. 短真实线性源的正一范

令 \(\eta=Y/S^3\)，对每个 \(r|\Lambda\) 的短 h 有 \(|\rho|=|rh|/Q\lesssim\eta\)。任一个有界复原四帽可在**正计数**里用包络 1，非负共同光滑短 j 帽覆盖，保持真实 j 非零、真实 \(s,j\) 地址既约。对任一固定实中心 \(\xi_0\)，计单个窗口 \(|\rho-\xi_0|\le c\eta\) 的原 \((\boldsymbol s,\boldsymbol j,r)\) 数：
\[
 L(\eta)\ \lesssim\ \min\{K^4,\ \eta V K^4+
                 S^2 K(1+\eta S^2)\},\qquad V=S/H .                     \tag{1}
\]
每真非零整数 \(\Lambda\) 只给除数多 r；不用 \(r\mid\Lambda\) 的独立随机假设。去四色可只增正计数，不在新增的 \(\Lambda=0\) 行上再数 r。证 (1) 用共同非负时窗（不在单个有号钟改帽）；以 Fourier 非负且在目标窗 ≥1 的 Fejér 正核上包，再在实频取模，得到 \(\eta\int_{|\theta|\lesssim1/\eta}|F(\theta)|^4d\theta\)，各槽可用同一正帽扩大，其中 \(F(\theta)=\sum_{s,j\ne0} w_0(j/H)e(\theta j/s)\)。原两种 \(\epsilon_i\) 及 \(\xi_0\) 位相模长 1。低 \(|\theta|\le V A^\tau\) 用 K，固定 \(\tau>0\) 任小；在高端域每 s 的完整 j-Poisson 再扣 j=0，可能大的项迫 \(s|n,\ |n-\theta|\lesssim V A^{\tau/2}\)。此处真 n 非零；按真实整数除数读取 s、各 j 峰高度 H，给 \(|F|\lesssim S\)（远尾以共同光滑帽任意阶付）。能量方面 \((j,s)=1,\ 0<|j|<s\)、各真 \(j/s\) 间距 \(\gg S^{-2}\)，故实加性大筛
\(\int_{|\theta|\lesssim1/\eta}|F(\theta)|^2\lesssim (\eta^{-1}+S^2)K\)；不给被扣出的多个 j=0 假称 Farey 单射。这样即得 (1)。软截时减小 \(\tau\) 后取终局统一余量。
在中央短 h 档，(1) 的第二上界为 \(Y S^2 H^3+S^3 H(1+Y/S)\)。

ellu01cusp (3) 的**完整原 raw 四素混尖点**在上述真实 (h,k) 两符号、两 dyad 上，逐 \(U\asymp N\) 的整模 Weil，\((Q,U)=1\), \(h\ne0\)，且 \(\sum_{U\asymp N}(h,U)^{1/2}\lesssim N\)，即使 \((A,U)>1\) 也成立。故绝对开各原记录、其模数和后，真实相对量
\[
 \lesssim\frac{PJ}{N^{3/2}S^4} L(\eta)
 \lesssim \frac JF\left(\frac{Y H^3}{\sqrt N S^2}
                 +\frac H{S\sqrt N}(1+Y/S)\right).                   \tag{2}
\]
这是原 signed raw 可用的真上界，暂不分不同谱。PQ 的 16 角给
\(\min(2\sigma+\nu/2-3h_0)=.294319\)，
\(\max(h_0-\nu/2-\sigma)=-.301053\)，故所有 \(YJ/F\le A^{.2920}\)（且 \(1\le J\lesssim F\)）获净增益，最坏主项 \(-.002319\)。第二项中 \(YJ/F\) 也由同门限制而不是用 \(Y\ll S\)，最坏仍远负。一个**固定**实中心的 (1) 与 (2) 第一项严格意义是宽 \(\eta\) 的原 \(\rho\) 窗；中央 \(Y\) 场景才可把它写成源高度。不能把大量平移窗口免费拼成高 h 全带。

#### 2. 如何重付同一 h 门与任一真 k 符号下的全部 proper

真 h 帽 \(\psi(h/Y)\) 不是仅凭 \(|\rho|\lesssim \eta\) 随意删已有估计：写 \(h/Y=(Q/S^4)/(r/S)\cdot\rho/\eta\)。在实际紧比值 \(w=(Q/S^4)/(r/S)>0\)，
\(\psi(w\rho/\eta)=\int w^{-1}\widehat\psi(\theta/w)e(\theta\rho/\eta)d\theta\)；
对 \(w^{-1}\widehat\psi(\theta/w)\) 在 \(\log w\) 作共同可积实 Fourier（对 \(\theta\) 任意阶衰减）。其模一权可分别放入四个 s 与真 r，\(e(\theta\rho/\eta)\) 只平移四个独立 j 钟的真实 \(\theta_i\)。故有**实际** \(h/Y\) 的正或负平滑短窗，包括原 r,Q 的伸缩；不把 \(h\) 随 Q,r 的门错误当作固定 \(\rho\) 区间的等式。也可单取远的原 \(\psi((\rho-\xi_0)/\eta)\)，直接相同。所有 \(\theta_i\) 在截软尾后仅多项式大小，ellthreeoldgeom 中一次保模单位 \(X'\) 时 \(s_i|X'+l c'\) 的整载体永非零；Poisson 的 \(l\) 中心虽移，长度仍 \(S/H\)。所以真正点态与 #573 仍对这种共帽成立。谱侧的 h 二能量仍按删除/调制后的真实 bounded 表直接用 ellhsource 的**计数**，而非把原有号范按子集递减。低起源、Taylor、D 自身连续、原 Q 连续均可原法重估。

需要额外证明的是：ellthreeoldgeom §2 的完整 D 领几何不应先验对单侧 k 有同界。取 \(0<\pm k\asymp J\) 的真实固定光滑 dyad \(\psi_\pm\)。该稿 (1),(2) 仍是同一真 r 提升；不用虚补 k=0，漏钟的权改为
\[
 W_{s,v}(X)=\frac{Ps}{v}\sum_k\psi_\pm(k/J)\widehat w(Ps k/v)
                                e_v(-A s^2 k/X),\quad v\asymp V_0=NS .
\]
这是真正由原 U 切 k 后的权，不声称单侧逆变换还有原紧支的 \(\ell\)。有限 Fourier 绝对质量 \(\lesssim J/F\)，普通平滑 Poisson 或反复求和给
\[
 |W_{s,v}(X)|\lesssim_B (J/F)
       \big(1+J\,\|A s^2\bar X/v\|_{\mathbb R/\mathbb Z}\big)^{-B}.
\]
单侧真 dyad 包括 \(J\asymp1\)；有限尾 \(J\gg F\) 的原 \(\widehat w\) 仍可任意幂缩。若 \(d=(A,v)<v,\ q=v/d,\ (s,v)=1\)，被测 \(y=(A/d)s^2\bar X(q)\) 是单位，每 y 至多 d 个原 X。用
\(\sum_{y(q)^*}(1+J\|y/q\|)^{-2B}\lesssim q/J\)：\(J\le q\) 按等距整数求和；\(J>q\) 由于 q>1 的真单位不能是 0，各正距离的和 \(\ll(q/J)^{2B}\ll q/J\)。故定 v 的 X 单位均方 \(\lesssim v J/F^2\)。若 \(d=v\) 只能用 \(O(vJ^2/F^2)\)，但真 \(v|A,\ v\sim V_0\) 只有除数多个，合 v 后已被 \(V_0^2 J/F^2\) 吸收，**没有**宣称每 v 此时也省 J。异 (s,j) 项在真 \(\frac1r(js'-j's)\ne0\) 时按该稿 (3) Weil，两帽的 \(\ell^1\) 只损 \((J/F)^2\)。故 (3) 的括号可改为
\[
                 J/F^2 +(J/F)^2 H/\sqrt{V_0}.                         \tag{3}
\]
其它 \(s|v\)、\(r|X\) 及其交最先在实际 \((s,z)\) 的 W 上用 \(|W|\lesssim J/F\)；这是漏位 j 以外的系数，照原三个真降模及 short j 光滑点态，原预算仍严格。此版无需再补虚 k=0。这样真正逐 \(\pm h,\pm k\) 与平滑门，原 full spectrum 的 proper signed 部分均在**同一门**重付，未减旧未切有号量。

从 (2) 及带门的完整连续/proper 实付可得：整个四真内素 **exact Q** 的真实离散 signed 谱在 \(YJ/F\le A^{.2920}\) 统一严格过线（各父的最坏取安全 \(-.0022\)）。Pascadi \((\infty,0)\) 负号在 \(h(-Ak)<0\) 只有能出现的 Maass（包含所有实 t 及可能的例外），所以这是真正的全 Maass 子层，不添 hol。同号在这一步只证明 hol+Maass 整 signed 合；想把两类单独拆开须如下游 ellshortpetersson 对该物理窗再独立付整 hol。此门不是一般 \(Y\asymp S^2H, J\asymp F\) 的宽主层。

---

### A.6 · 真四素的全同号 holomorphic：混 Petersson 再回几何，含 weight 2；同号 exact Maass 因而能与 hol 分开

承接 ellu01cusp (3)、ellhsource (2)、ellthreeoldspectrum (1) 和 ellfullshortmaass (1)–(3)。本文所有指数是原四钟正比较的**平方**尺度 \(N^2 S^4\)。\(\sigma=\log_A S,\nu=\log_A N,h_0=\log_A H,f=\log_A F\)，测 \(|h|\asymp Y,\ |k|\asymp J\)（\(\Lambda=rh\) 的 h 带实际号），小到 \(Y,J\asymp1\)，大至 \(Y\lesssim S^2H,J\lesssim F\)。设 \(\eta=Y/S^3\)，
\[
 x_*=\sqrt{AJY}/(NS^2),\qquad L(\eta)=\min\{K^4,\ YS^2H^3+S^3H(1+Y/S)\}.
\]
真实四色标签的正一范 \(\sum|\alpha_{s,j,r}|\lesssim L(\eta)\) 已按 ellfullshortmaass (1) 的中央窗先用每个非零 \(\Lambda\) 真 \(r\) 除数，再用原四短钟的 Fejér，绝非外谱的正密度假设。这里 \(\lesssim\) 含 \(A^{o(1)}\)。\(h\) 与 \(-Ak\) 的两种**同号**放置都在，几何和同时反号可用 \(x\mapsto-x\)；两种异号本来就没有 hol。真 \(Q=s_1s_2s_3s_4\)，四枚皆真素、互异、\((hAk,Q)=1\)。所有原权收在真实 \(\alpha_{s,j,r}\) 和光滑帽；只要逐 Q 取谱筛时，才对真实率 \((Q/S^4)/(r/S)\) 做 ellfullshortmaass §2 的可积实分离。绝对几何界不换其权。

#### 1. 固定 hol weight 的两次真实 Bessel

沿用原 \(\sigma_0=W_Q\) 和 \(\sigma_\infty=1\)，令 \(m=|h|,\ n=A|k|,\ M=4\pi\sqrt{mn/Q}\asymp Nx_*\)，\(\phi\) 即 ellu01cusp §3 由原 \(U\sim N\) 帽产生的测试，支撑 \(x\asymp M/N\)。对全 level Q 的每个偶数 \(\kappa\ge2\)，混尖点 Petersson 给
\[
 \frac{\Gamma(\kappa-1)}{(4\pi\sqrt{mn})^{\kappa-1}}
 \sum_{g\ {\rm ON\ basis}\ S_\kappa(Q)}
     \overline{a_{g,\infty}(m)}\,a_{g,0}(n)
 =
 2\pi i^{-\kappa}\!\sum_{\substack{v\ge1\\(v,Q)=1}}
  \frac{S(\bar Q m,n;v)}{v\sqrt Q}\,J_{\kappa-1}(M/v).                \tag{1}
\]
\(a\) 是未除 \(n^{(\kappa-1)/2}\) 的宽一尖点 Fourier 系数。无 Kronecker 对角，因为 \(\infty,0\) 不等价；同样 \(|h|<A|k|\)。不是在某个 exact/projected basis 硬用完整恒等。weight 2 端点有直接 primary 校准：[Le Fourn, Prop. 1.3 / §5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/466FB90976F1F9FCB4ECB1BB92CDE4D2/S000843950002292Xa.pdf#page=2)，取该处 \(N=Q\)，两种 Fricke 本征符号的真投影相减正是 (1)（其 \(S(m,n\bar Q;v)\) 由单位缩放等于 \(S(\bar Q m,n;v)\)，\(i^{-2}=-1\)）。\(\kappa>2\) 由在 0 尖点展开绝对收敛的 \(\infty\) 全 level weight-\(\kappa\) Poincaré 级数；同一分解的双陪集分母为 \(v\sqrt Q\)，\((v,Q)=1\)，其上角/下角按 [Andersen–Kıral §3](https://arxiv.org/pdf/1801.06089#page=5) 即给 (1) 的和；沿标准水平周期的 Fourier–Bessel 积分给 \(2\pi i^{-\kappa}J_{\kappa-1}\)，展开内积是 \(\Gamma(\kappa-1)/(4\pi m)^{\kappa-1}\)。因 Fourier 系数的 Fricke 符号为实，两端共轭次序在此不影响值。

对照 [Pascadi Prop. E (3.25)](https://arxiv.org/pdf/2404.04239#page=16)，原第 \(\kappa\) 层在该 Petersson 左边外恰有 \(i^\kappa(\kappa-1)\widetilde{\mathcal B}\phi(\kappa-1)/(2\pi)\)；所以乘回 (1) 后相位 \(i^\kappa i^{-\kappa}=1\)。原 \(P\sqrt Q\) 与 (1) 的 \(\sqrt Q\) 还各一次。对固定偶数 \(\kappa_*\ge2\)，在 \(x_*\lesssim1\) 的原物理档，
\[
 |(\kappa-1)\,\widetilde{\mathcal B}\phi(\kappa-1)|
 \ll_{\kappa_*,B}(1+\kappa)^{-B} x_*^{\kappa_*-1},\qquad \kappa\ge\kappa_* .
\]
这是 \(J_{\kappa-1}\) 在 \(x\asymp x_*\) 的幂级数/阶乘，从实际帽 \(\int\phi(x)J_{\kappa-1}(x)dx/x\) 得；不把另一 Bessel 的参数误作同一个小 \(x_*\)。若原 \(k\) 的 Schwartz 软尾越过 \(F\)，以原 \(\widehat w\) 的充分多阶吸收；本稿量化的四个区域实际 \(x_*\) 一致负幂。对 (1) 内 Bessel 在**所有实参数** \(t>0\)，只用统一 \(|J_j(t)|\ll\min(1,t)\), 整数 \(j\ge1\)（\(t\ge1\) 用圆积分，\(t<1\) 用级数）。真 \(m=|h|>0\)，不要求 \((h,v)=1\)，当 \(Z\ge1\) 时
\(\sum_{Z\le v<2Z}(h,v)^{1/2}\ll Z\tau(|h|)\)，因为每个实际公因子 \(d\mid h,\ d\le2Z\) 的倍数至多 \(2Z/d\)。Weil 后按真实 \(v\asymp Z\) 的贡献（不含 \(1/\sqrt Q\)）为
\(O_\epsilon(|h|^\epsilon Z^{1/2+\epsilon}\min(1,M/Z))\)；到无穷的 tail 确有衰减。当 \(M\ge1\) 在 \(Z=M\) 分两侧得 \(\lesssim\sqrt M\)，\(M<1\) 只有小 Bessel 支，得 \(\lesssim M\le\sqrt M\)。所以相对量
\[
 |\text{整 level Q 的所有 \(\kappa\ge\kappa_*\) 真 hol}|
     \ \lesssim\ \frac{J}{F}\frac{L(\eta)}{\sqrt N\,S^4}
                        \,x_*^{\kappa_*-1/2}.                           \tag{2}
\]
式中已除 \(N^2S^4\) 并合所有原 Q、h、k 及真 r；也可取任意固定权子段。\(x_*^{1/2}\) 确来自第二次几何的真 \(v\) 求和，不是凭一份原 Bessel 获两次同一小参。此步甚至允许每个实际标签的有界额外系数，不把这一量词延及下一节的 spectral 大筛。

#### 2. 单独重付同一窗的全部 proper hol

不能从已知 hol+Maass 的有号母随意减 hol。令 \(E\mid Q,\, p=\omega(E)\le3\) 是真实 exact 起源，与 ellthreeoldspectrum (1) 相同的两端元；Deligne 在 hol 给 \(B_{Q/E}(g)\lesssim (S^{4-p})^{-3/2}\)。因 \((Ak,E)=1\)，Hecke 除数展开 \(\lambda_g(A|k|)=\sum_{d\mid(A,k)}\mu(d)\lambda_g(A/d)\lambda_g(|k|/d)\)，此处 \(|\lambda_g(A/d)|\lesssim1\) 真实成立（Deligne，不是为 Maass 用 Ramanujan 猜想）。对每 Q 的两臂用 [Pascadi Lemma H](https://arxiv.org/pdf/2404.04239#page=17) 的 hol harmonic 谱筛，各自花 \(1+Y/E,\ 1+J/E\)，留 j,k 原谱权；前述 Bessel 的 \(x_*^{\kappa_*-1}\) 与任意多项式 \(\kappa\)-衰减保在外。先以 \(\log(|h|/Y),\log(|k|/J),\log(Q/S^4)\) 对真紧窗的归一测试作共同可积 Fourier，参数/阶数的有限个导数只损 \((1+\kappa)^{O(1)}\)，从 J 幂级数仍可吸回；故没有把两个耦合实帽简化成逐行 sup 再谎称使用谱筛。

总 Q 只有 \(O(S^4)\)，对应的真实合层平方和
\(\mathfrak e_Y=\min\{K^4, K^3(1+Y/S)+S^2H^7\}\)（ellhsource (2)）。用实际每原记录的复 \(\Gamma_Q\) 后在 Q 作一次 Cauchy，和原 \(P\sqrt Q/(N^2 S^4)\) 合。每个 p 的真相对上界为
\[
   \frac{P}{N^2}(S^{4-p})^{-3/2}
    \big[\mathfrak e_Y J(1+Y/S^p)(1+J/S^p)\big]^{1/2}
                             x_*^{\kappa_*-1}.                         \tag{3}
\]
此处可直接付 \(p=3\)，不用借先前领几何的 particular 有号合。没有将同号 exact Maass 与 hol 混作可单调的谱。

#### 3. 真参数角及结论

记 \(y=\log_A Y,\ j=\log_A J,\ X=(1+j+y)/2-\nu-2\sigma\)，
\(b_1=\min\{4(\sigma+h_0),\max(y+2\sigma+3h_0,\,3\sigma+h_0+(y-\sigma)_+)\}\)，
\(b_2=\min\{4(\sigma+h_0),\max(3(\sigma+h_0)+(y-\sigma)_+,2\sigma+7h_0)\}\)。
(2) 指数为 \(j-f-\nu/2-4\sigma+b_1+(\kappa_*-1/2)X\)，(3) 为
\(-\nu-f-\tfrac32(4-p)\sigma +[b_2+j+(y-p\sigma)_++(j-p\sigma)_+]/2+(\kappa_*-1)X\)。
二者单调于 \(y,j\)。在下表区间相应 min 分支可分别直接用未取 min 的 Fejér 与短能量上界评估（亦按 \(K^4\) 验算）；代入真 PQ 的 \(\nu=.275278/.275298,\ \pi=.499572/.499592,\ \eta_0=.061686/.061706,\ j_0=.166050/.172850,\ \sigma=\pi-j_0,\ h_0=\nu+\sigma+\pi+\eta_0-1,\ f=\nu-j_0-\eta_0\)，核全 16 角、\(j=f\) 的最大值如下。表列四个 proper 中的最大；四行都在 \(p=3\)。

| \(\kappa_*\) | \(y\) 上限 | 完整混 hol (2) | 最坏 proper (3) |
|---|---:|---:|---:|
| 2 | .520 | −.0037355 | −.028968 |
| 4 | .600 | −.0804975 | −.212590 |
| 6 | .650 | −.1097345 | −.304332 |
| 8 | .700 | −.0389415 | −.272580 |

故在这些中央真 dyad，**exact 四素 Q 的全部 \(\kappa\ge\kappa_*\) hol** 已获明确负幂，包括真正的 weight 2；它们只出现在同号谱。在 \(YJ/F\le A^{.2920}\)，因 \(J\ge1,F\le A^{.047562+o(1)}\)，有 \(Y\le A^{.340+o(1)}\)，两种同号 exact 离散由 ellfullshortmaass 减去本文同门全 hol 即得**纯 Maass 总和**。两异号本已纯 Maass。四种真符号各自仍可保 \(A^{-.0022+o(1)}\) 的原平方预算，保所有真实 regular 和可能的 exceptional 项的有号合，**不**称单个谱、regular/exceptional 的任意子集或一般大 \(YJ/F\) 均已付。全层大 \(h,k\) 尤其是真正未解的部分。

## B. 31.16 PQR: distinct original sufficient comparisons

### B.1 · PQR 原四钟：完整 t 迹中，四个真短整数位的碰撞全部支付

取 **determinantcolumnop §4 (4) 的未抽、未加权完整比较**（不附 $\gamma_A$ 或内层另择谱）；仍是四个独立颜色的真半素 $s_i=p_iq_i$，八枚内素互异，均与真 $c=ut,\ t=rb\asymp S$ 互素。整真 $u\asymp N$ 为素。预算 $\mathfrak B=N^2S^5,\ P=N/F,\ E_-=A^{.166050}$；八枚素各自的书面 dyad 在 $[E_-,A^{.167492}]$ 常倍内；这篇选定每个槽的一个位置为 $p_i\asymp P_i$，另一实际素 $q_i\asymp B_i=S/P_i$。$0<|j_i|\ll J_i\lesssim H$，四个原光滑帽可以不同；共同可积实模式先固定，符号 $\epsilon_i=\pm1$ 不限。证明不需要假定 $(j_i,s_i)=1$；另行指定全本原帽时下面逐槽估计亦成立。

#### 1. 被估的确切母与真正的一槽点界

令 $e_m(x)=e^{2\pi i x/m}$，分母出现在下标为模数的指数内时取模逆元。$U_i(c,X;q)=\sum_{p,j}b_{i,pq}(j)e_c(jX/(pq))$，其中 $b_{i,s}(j)=\beta_{i,s}\psi_{i,s}(j/J_i)e(\theta_i j/s)$；$\beta$ 有界，$\psi$ 有共同所需光滑包，$\theta_i$ 可固定任一真实原多项式大小模式。对负号取整个真钟的相应共轭。原短行与参照的实际差为
\[
 \Phi_u(x)=\sum_{\ell:x=-A/\ell(u)}w(\ell/P)-\frac{P_w}{u-1},
 \quad x\in\mathbb F_u^\times,\quad P_w=\sum_\ell w(\ell/P).
\]
$\sum_{x\ne0}|\Phi_u(x)|\lesssim P$，即使短帽与均匀参照先分开也同界。定 $(t,\mathbf q)$ 后，原带号幅的相应份额是
\[
 \frac S t\,\omega_t\sum_u\sum_{X(c):X_u\ne0}
     \Phi_u(X_u)\prod_{i=1}^4 U_i^{[\epsilon_i]}(c,X;q_i). \tag{1}
\]
$X_t$ 在这里是**满圈**；从原物理单位表到 (1) 用 columnop §4 在未加任何局部取样的整父中重付两个缺素与交。原 $\omega_t$ 有界（或先分离软代价真实模式）。固定 $q_i=q$ 时
\[
 \sup_{u\nmid X}\sum_{p\text{ 原色}}\left|\sum_jb_{i,pq}(j)e_c(jX/(pq))\right|\lesssim H.                 \tag{2}
\]
证：先对不附 $j$ 单位孔的一整个光滑帽 Poisson。每个有效 $n\equiv X/(pq)\pmod c$ 有整数 $v$ 使 $pqn=X+cv$；真频的实衰减是 $J_i(1+J_i|v+\theta_i+X/c|/(pq))^{-B}$。固定 $q$ 时 $v$ 限模 $q$ 的一类，每个非零的 $X+cv$ 只给除数多个 $p$，而整零不可能，因 $u\nmid X$。分实壳（可在多项式范围截任意阶软尾）即 $\lesssim J_i+S/q\lesssim H$。这里 $S/q$ 是另一枚真内素的尺度，PQR 实际 $h\ge .169584>.167492$。如附 $(j,pq)=1$，真实 $p\mid j$ 的非零孔逐 $p$ 仅 $O(J_i/p)$，故合计 $\lesssim J_i$；$q\mid j$ 以短 $j'=j/q$ 对剩余分母 $p$ 同样 Poisson，幅 $J_i/q$、$v$ 的原尺度 $S/J_i$，由 $p\mid X+cv$ 得 $\lesssim J_i/q+S/q$。当 $J_i/q<1$ 亦可直接计非零倍数为空或常数个；原 $j=0$ 若单独补，其所有 $p$ 至多 $O(S/q)$。故 (2) 未靠 $X_t$ 是单位，亦未把未求和的任意真 $j$ 符号当光滑。

#### 2. 四位不交失败的整列，而非两个已抽帽的偶然交

选 $D_i<q_i$（在整 dyad 取统一上界即可）。记 $\mathcal E$ 为存在有号真整数 $d_i$，不全零，$|d_i|\le D_i$，且
\[
             \sum_i \epsilon_i d_i/q_i=0\pmod t .                     \tag{3}
\]
式 (3) 只依 $t,\mathbf q$，不依 $p_i,j_i,u,X$。固定 $\mathbf q,\mathbf d$，$G=\sum_i\epsilon_i d_i \prod_{k\ne i}q_k$ 为多项式大小的非零整数：任选一非零 $d_i$ 在其真 $q_i$ 上读回，另外三素与 $q_i$ 互素且 $0<|d_i|<q_i$。因此 $t\mid G$ 只给软个真实有序 $(r,b)$，即使其中一边由另色互换亦仅常数；并非每个位置各给一次均布概率。用真实 $\mathbf q,\mathbf d$ 目录与 (1),(2) 逐列，归一**合完各钟内的 $p,j$ 后再取绝对**，得
\[
 \frac1{\mathfrak B}\sum_{(t,\mathbf q)\in\mathcal E}
 \frac S t|\omega_t|\sum_{u,X}|\Phi_u(X_u)|\prod_i|U_i(c,X;q_i)|
 \ \lesssim\ \frac{H^4}{F S^4}\prod_i B_i(1+D_i).                     \tag{4}
\]
实际每个 $t$ 的外行总质量只 $O(NPS)$，不是再对四钟付四次。若 $D_i\asymp H/P_i$（常数足盖所有真短帽差），(4) 是 $H^8/(F E_-^8)\lesssim A^{-.014838+o(1)}$。也可统一扩大至 $D_i=A^{.0075}$，得 $H^4(1+A^{.0075})^4/(F E_-^4)\lesssim A^{-.001190+o(1)}$。此时真 $H/P_i$ 上端至多 $A^{.004088+o(1)}$，故有实际余地。两数均由 PQR 十六共角 $\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\ j_0=.166050$ 或 $\pi/3$，$\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta$ 联合所得。软损及固定常数不影响严格负幂。

#### 3. 回真正的 $t\mid\Lambda$ 而非另作单位圈正交

在 (1) 的非异常真列，尚未选取任何 $z$。固定实际 $p_i,q_i$ 与四个任意残数 $m_i(p_i)$，写
\[
 j_i=m_iq_i+p_i k_i,\qquad
 \sum_i\epsilon_i k_i/q_i=-\sum_i\epsilon_i m_i/p_i \pmod t .           \tag{5}
\]
各 $m_i$ 的整代表可任选；$k_i$ 各在平移的 $O(J_i/P_i)$ 窗，有符号/分解成两真短 dyad 均只改常数。若 (5) 有两个不同的真 $k$ 向量，其差符合 (3)，矛盾。故每组真 $(t,\mathbf p,\mathbf q,\mathbf m)$ 的整个 $t\mid\Lambda$ 至多有一个真实四元方向；$\Lambda=\sum_i\epsilon_i j_i L/s_i,\ L=\prod s_i$，包括 $u\mid\Lambda/t$ 时原短 $\ell$ 与参照准确抵消。这里是由原满 $X_t$ 恢复的精确 (5)，前因 $S$ 和原 $u$ 位置的 $\sum_\ell w\,e_u(-A(\Lambda/t)/(\ell L))-P_wc_u(\Lambda/t)/(u-1)$ 都还在。另对任意真联合系数 $a_{\mathbf k}$，满 $X_t$ 上的 $t^{-1}\sum_{x(t)}|\sum_{\mathbf k}a_{\mathbf k}e_t((x/u)\sum\epsilon_i k_i/q_i)|^2=\sum_{\mathbf k}|a_{\mathbf k}|^2$；只取 $x\in U_t$ 时，至多在这个正平方上用满圈上包，不能说异项的带号和也为零。

因此先 (4) 扣原整异常，再在余列按所有真实 $\mathbf m$ 分解，是同一未抽原母的合法精确归约；并未证明唯一真项的全部 $u,\mathbf p,\mathbf m$ 合计小。若先依 innercommon 抽一个共同 $z$ 后乘 $p_1p_2p_3p_4$，非异常列的“至多一解”仍是代数事实；(4) **不**付该放大后的异常部分。点态 (2) 用到了每固定 $q$ 的完整原 $j$ 帽，不可对自选 $m_i=z(p_i)$ 原封搬用。

---

### B.2 · PQR 的全原本原四钟径：共享任一内小素的真实整支、八素 Möbius、和全部长径二维区

独立选 determinantellmean §2 的**未抽**完整正四范作为原问题的充分父。不是在 innercommon 的固定 z 后忘掉四份 p，也不是在 commonoutput 的已选方向后换 t。与 PQ 的 prime_full_native_ellradial 思路相邻，但本稿每个 s 是两枚小素；只剥其中一枚后仍有真实 χ(q)，下文尤其处理这一新块。使用 frozen [#573(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md#L5-L18) 等的原书面输入，未形式化。沿用 PQR 的真实十六角 ν=.275278/.275298, π=.499572/.499592, η=.061686/.061706, j₀=.166050 或 π/3，σ=π−j₀, h=ν+σ+π+η−1, f=ν−j₀−η。N,S,H,F 为对应幂，P=N/F、V=S/H、K=SH、C=NS、正四钟预算 𝔅=N²S⁵。每 s=pq∼S 是两个不同真小素，颜色有序，各在 [E₋,E₊]=[A^.166050,A^.167492] 的常倍；单端真帽 b_{sj}=β_s ψ_s(j/J)e(θ j/s)，0<|j|∼J，H A^−.008≲J≲H。ψ_s 具公共光滑包、可带原先统一分离的实模式。各槽可用不同真实 θ（至多多项式）。不包括任随外行改变的 β_s。软尾按任意阶先付。下面负幂均相对这一 𝔅。

#### 1. 先在能放宽的父换真半素 t；新父内共享哪怕一枚小素也重付

原正四范是真 u∼N、t=rb∼S、c=ut、外 (S/t) 有界、X(c) 单位与 X=−A/ℓ(u)，原 ℓ 短于 u。原整非本原 j 先按 innerslope (1),(5) 于**未抽原根范**支付，真有号四槽可先完整 Hölder 得四个这样的正父。现在只在每个完整 \(|U|^4\) 用 x=uz+y、y=−A/ℓ(u) 的 V 个真代表：原实互反项按 x/(cV) 在紧支上可积 Fourier，保持各 j 帽光滑。再将真 t 正扩到所有 R∼S、z 到整数，先保真实门 (x,R)=1。以固定非负光滑 Φ₁(R/S)Φ₂((z+y/u)/(SV)) 覆原正表，ℓ 用真实光滑正上包 w(ℓ/P)，正预算可等价写为
\[
 \frac{1}{N^2S^4}\sum_{u,y} I_u(y) E_u(y),\quad I_u(y)=\sum_{\ell:y=-A/\ell(u)}w(\ell/P),
 \quad E_u(y)=\frac1{SV}\sum_{R,z}\Phi_1\Phi_2{\bf1}_{(x,R)=1}
       \left|\sum_s f_s(R,z+y/u)\right|^4.                    \tag{1}
\]
其中 \(f_s={\bf1}_{(R,s)=1}\sum_{(j,s)=1}b_{sj}e_s(-j x/(uR))\)，原 (u,s)=1 真实，因单内素 <u 自动；有限除法与 Φ₂ 内的实 y/u 不同。可用原 ellmean 的略宽不平移光滑正帽支配 (1) 内的正二范；原 𝔅 变为 N²S⁴ 仅因将同一 S 除出。分 \(I_u=L_u+1_{y\ne0}P_w/(u-1)\)，\(P_w=\sum w\asymp P\)，\(L_u(0)=0,\ \sum_y L_u(y)=0\)。在单位 X 的均匀参照上，真每 c′=uR 只有除数多 u，每完整单位位置有 O(V) 代表，逆互反后 #573 的完整四范，参照相对 \(\lesssim H^2/(SF)\)。不借外模非单位的有号别图。

下面两条均在每个实际 (u,R,x)，u∤x 的全本原真帽成立：
\[
  \sum_{s=pq}|f_s|\lesssim S,\qquad
  \max_p\sum_{q:s=pq}|f_{pq}|\lesssim H.                      \tag{2}
\]
第二式对 p、q 交换亦成立。证：先补全光滑 j，再由两个真实单素孔及交恢复 (j,pq)=1；零处每槽 O(1)，非零 j 同整 p q 不可能，Schwartz 远尾可任意阶。完整 j-Poisson 由 \(s\mid x-uRn\)，带 \(O(J)(1+|n-\theta|J/S)^{-B}\)；x−uRn 永非零，真 s 是除数级。固定 p 时 n 还在唯一模 p 类，实际合计 \(\lesssim J+S/p\lesssim H\)，即使 J 较低而 S/(pJ)>1 仍成立。全 s 则 \(J+S\lesssim S\)。对 j=p m 的孔，真正 Poisson 留 q|x−uRn，同样 n 尺 S/J、系数 J/p；固定 p 时只需读 q，合所有 p 时 \(\sum_{p\text{ in dyad}}1/p\lesssim1\)。另一个 j=q m 的孔固定 p 时可直接数非零 m，\(\sum_q J/q\lesssim H\)，或者交换上述除数读法。零项对固定 p 仅 O(S/p)，对整个表 O(S)。实帽有任意阶衰减，一切点态对共同多项式 θ 一致，除数只在真非零整数上用。

在 (1) **展开后的同一父**，对四实际槽之间任何一枚真实小素重复作有限容斥。每个等号图的一个槽连通分量大小 k≥2，在一给定点上，先以 (2) 的全行 S 选根，沿真生成树每个子槽已钉一真实小素，从 (2) 得 H，故其真实绝对总额 ≤S H^{k−1}；有额外等号只更小。未参加任何等号的槽仍保持完整有号单钟，不要求其它不等式，这是有限容斥之所以必须先用整分支。当组成 2+1+1 时，余两完整钟用 ellmean §2–3 同正扩父的真实二矩 \(\lesssim NPSK\)（在 (1) 的 1/(SV) 约定）；2+2 用总质量 \(\lesssim NPS\)；3+1 用同质量与一真二矩 Cauchy；4 连通只用总质量。故四种相对费用依次
\[
 \frac{H^2}{S F},\quad\frac{H^2}{S F},\quad
 \frac{H^{5/2}}{S^{3/2}F},\quad\frac{H^3}{S^2 F} .             \tag{3}
\]
均 \(\lesssim A^{-.0408+o(1)}\)。均匀参照相同：每真单钟以 #573 m=1 的完整二矩乘 P/(u−1), 得到同阶真二矩。也可先对整均匀参照独立付款，再四色/八色分离其四异表并用同 #573 m=2；莫把未截完整表有号小当已截子图也小。四异两素/槽的总和用真实八枚内素随机八色的有限独立正权表示（对八个位置给不同指定色时每个八异真标签占 8^−8，其余零），之后各槽可再有事前真有界 β_s。最后恢复常数倍色平均。

#### 2. 八素两维变换、短 j 孔与原非主全宽 Mellin

固定上述原有号四槽、符号 ε_i 及共同实模式。写 \(Q=\prod_{i=1}^4 s_i\asymp S^4\)，八枚真实内素全不同。按物理门 \(\sum_{\delta\mid x,R}\mu(\delta)\)（1≤δ≲S，(uQ,δ)=1），设 \(x/\delta=uz'+y',\ R=\delta R',\ y'=y/\delta(u)\)。在 (R′,z′) 对 Q 做共同 Poisson。在 s_i 处完整 z′ 强制 \(h R'=\epsilon_i j_i(Q/s_i)\pmod {s_i}\)；j_i、R′ 在**两个内素上**均为单位，故 h 全 Q 本原且每位置一类 R′。实 y′/u 平移恰抵原有限 y′/u 的互反实相，原归一化为
\[
 \sum_{\delta,u,\mathbf s}\mu(\delta)\frac{S}{\delta^2 Q}
 \sum_{h,k\in\mathbb Z}\widehat\Phi_1(Sk/(\delta Q))\widehat\Phi_2(SVh/(\delta Q))
 \prod_i B_{s_i}(h,k)^{[\epsilon_i]}\,
 \widehat L_u(h/(\delta Q)),
 \qquad
 B_s={\bf1}_{(h,s)=1}\sum_{(j,s)=1} b_{sj}e_s(kj/h).             \tag{4}
\]
式 (4) 未除 N²S⁴，故每 δ,Q 的总归一前系数上包为 \(1/(N² S^7\delta²)\)。h=0 已零；u|h 还由真实中心 \(\widehat L_u(0)=0\) 精确为零。写 \(h=w v,\ k=w a,\ v>0,\ (a,v)=1,\ w\ne0\)。包括 a=0,v=1；\((uQ,v)=1\)，\((Q,w)=1\)。不割单个 w 时两实帽沿本整径为共同 Schwartz \(W(w/T)\)，
\[
 T=\delta T_0,\qquad T_0=\min(S^3/|a|,S^2H/v).
\]
a=0 取第一项 ∞。具有任意阶共同衰减和实 log(Q/S⁴), log(e/E) 导数，后文可分到单槽/外 u。完整时 \(\widehat L_u(0)=0\)，故可在 w=e n 后补 n=0。有限 Fourier 取正号，(4) 的最后因子在 h 单位时严格是
\[
 (u-1)^{-1}\sum_{\chi(u),\,\chi\ne1}\tau_u(\chi)\,
             \bar\chi(-A w v)\chi(\delta Q)W_u(\chi),\qquad
              W_u(\chi)=\sum_{\ell} w(\ell/P)\chi(\ell).            \tag{5}
\]
原 \(\ell\) 与均匀参照共同使主角消失。对每个真实 δ,Q，(w,Q)=1 是整体 \(\sum_{e\mid(w,Q)}\mu(e)\)，不是对四个 s 各选径向整数。

设每槽 \(b_s=B_s(v,a)\) 已保 (s,δv)=1、原 j 孔、真色、可积分离帽。若 v>1，或 v=1 但对各真实 θ_i 有 \(|a+\theta_i|>(S/J_i) A^\tau\)，则真有
\[
 \sum_{p,q}|b_{pq}|\lesssim S,\qquad
  \sup_q \sum_{p}|b_{pq}|\lesssim H,\qquad \sum_s|b_s|^2\lesssim K. \tag{6}
\]
如 (2)，用 \(s\mid a-vn\)，因 (a,v)=1 且 v>1 不得字面零；v=1 的 n=a 若在远尾，\(A^\tau\) 取固定任小、再取充分多光滑导数，特殊常数损任意小。固定 q 时 n 只一 q 类，保两个真 p|j、q|j 孔与 j=0 的恒定项，分别如 (2)。尤其若仅从 Q 的 χ 中删一真 p，幸存的 q-表 \(c_q=\sum_p b_{pq}\) 并非无角色；(6) 给 \(\|c\|_1\lesssim S,\ \sum_q|c_q|^2\lesssim HS=K\)。实分离及事前逐槽 β_{pq} 均不改变这些上包，不需要假设 β_{pq} 在 p,q 可乘。

v=1 的实际相移峰并集至多 \(O(V A^{.008+\tau})\) 个有号 a。对每个 e|Q，用 (3) 式意义的径向 Poisson（和 PQ ellradial 同一非零/零机制）
\[
 \sum_{n} W(en/T)\widehat L_u(n e v/(\delta Q))
      =(T/e)\sum_{l\ne0\bmod u}\widehat W(lT/(eu))L_u(l\delta Q/(ev)).
\]
这里 l∈ℤ，u∤l；除真 (h,Q) 门已用 e 分解外不再按 n 切。因 \(L_u(0)=0,\ |L_u|\lesssim1\)，此式对所有 T/e 为 O(u)。使用实际峰位 ∑|b|≤SH 的四次，故整峰相对 \(\lesssim A^{.008+\tau}H^3/S^2\le A^{-.1486+O(\tau)}\)；原 \(1/(\delta^2 Q)\) 未丢。其它真非峰平方、四次等均可用 (6)。

#### 3. 真 u 集合上的 6、8、22 矩与三种真实约分槽

以下记 \(\int_\chi G=\sum_{u\sim N,\ u\ {\rm 真素}}(u-1)^{-1}\sum_{\chi(u),\chi\ne1}G\)。对任一固定非零整数表 \(\gamma_m\) 支在 \(|m|\lesssim X\)，不依真 u，Gauss 变为本原 \(a/u\) 的通常加性大筛给
\[
       \int_\chi\left|\sum_m\gamma_m\chi(m)\right|^2
          \lesssim (N+X/N)\sum_m|\gamma_m|^2.                       \tag{7}
\]
确切地以 \(\tau(\bar\chi)^{-1}\sum_{a(u)^*}\bar\chi(a)e_u(am)\) 展开，角色正交使每真 u 留 \(u^{-1}\sum_{a(u)^*}|\cdots|^2\)，分数间距 \(\gg1/N²\)。依 u/N 的可积实模式先分开；\(\chi(u)=0\) 的非单位自动在原本原 Gauss 中成立。r 阶乘积的能量至多各二能量积的软倍，因非零整数积只有除数级有号表示。由此及一个朴素但有用的源矩：

* 对一完整半素槽的 \(F_s(\chi)=\sum_s b_s\chi(s)\)，以及只剩 q 的 \(F_q=\sum_q c_q\chi(q)\)，在 (6) 下 \(\|F_s\|_{r},\|F_q\|_{r}\lesssim S\) 对全 r≥4，范取本节实际 \(\int_\chi\)。四矩对乘积的整等用 τ 级真原像、非等用 \(u\mid s_1s_2-s_3s_4\) 的除数上界，故 \(\lesssim NK²+S^4\lesssim S^4\)；可在这一非负矩单独补主角。更高 r 用 \(\|F\|_\infty\le S\)。对于**只剩一个伴素**的槽有更强的 \(\|F_q\|_6\lesssim N^{1/6}\sqrt K\)：用 (7) 的三 q 整乘积，\(E_+^3<N^2\)。若该槽整个 s|e，则无 F_q，只用 S。
* 实 \(\ell\) 原表的 \(\|W_u(\chi)\|_{22}\lesssim\sqrt P\,N^{1/22}\)。真实 \(\ell\)-Poisson 给 \(W_u=(P/u)\tau_u(\chi)\sum_{k\ne0}\bar\chi(k)\widehat w(kP/u)\)，u|k 真延零。其有效长度 F，合真 11 个有号非零整数成一列，用 (7) 的 \(N+F^{11}/N\lesssim N\)；\(11 f-2\nu\le-.027414\)。由于 \(\widehat w\) 依 u/N，要先在该归一实尺度以 Mellin/实 Fourier 和软尾分离，真 \(P/\sqrt u\) 在范外有界。绝非说十一重乘积小于**单个 u**。本稿不用事后高角色删减。
* 真 n 径表 \(N_M(\chi)=\sum_n\bar\chi(n)W(n/M)\) 对 \(r=2,4,8\) 满足 \(\|N_M\|_r\lesssim \sqrt M\,N^{1/r}\)，M=T/E，\(e\asymp E\) 由真实位置确定；同样先将 \(W(e n/T)\) 及 Q/S⁴、e/E 在共同紧 dyad 作可积实分离，保留 n/M 的 Schwartz 衰减。若 M≤√N，用原非零 n 及 (7) 的 \(M^{r/2}\le N²\) 作用于 r/2 重积；M<1 的真非零项为任意阶小。若 M>√N，模真素 u Poisson 成 \((M/u)\tau(\bar\chi)\) 乘另一非零真 \(\chi\) 表，长度 \(u/M\lesssim\sqrt N\)，按 u/N 分离后同样用 (7)；\((M/\sqrt N)\sqrt{N/M}=\sqrt M\)，大于 u 的 M 也由真实非零对偶软尾覆盖。这里每个真实 χ 都非主，不能把本原 Gauss 照用其主角。

于是开 \(w=e n\) 后，真实 \(\chi(Q)\bar\chi(w)=\chi(Q/e)\bar\chi(n)\)，χ(δ),χ(v),χ(−A) 皆为模一或真门。若 e 正好只含某一 s=pq 的 p，归一前每一整径的 u/χ/四槽/n 和绝对值由一次 Hölder 给
\[
 \sqrt{NP}\,N^{a_0}\,S^3\sqrt{K\,T/E_-},
       \qquad a_0=1/22+1/6+1/8 .                                    \tag{8}
\]
确为原 \(\sqrt u\) Gauss、\(W_u\) 的 22 范、幸存 q 的 6 范、n 的 8 范；另三真实带 χ 的槽合用三份 \(r=3/(1-a_0)>4\) 范，每份 ≤S。若 e 含多枚小素而各 s 仍有一枚活着，择一真部分槽作 6 范，其它三槽沿用 ≥4 范，且 e≥E₋。若 e 含恰一个整 s（其它位可部分被删），该整槽只取 \(\ell^1\le S\)；其余三活槽付 ≥4 范，n 用 4 范，因 \(1/4+1/22>1/4\) 可合法填满所有 Hölder 指数。与 (8) 的比至多 \(\sqrt{E_-/H}\,N^{-1/24}<1\)，因真 e≥S。若两整槽被删，取 n 的 2 范、余二活槽的 ≥4 范，相同比至多 \(N^{5/24}\sqrt{E_-/(SH)}<1\)。三/四整槽均删则可更粗：\(e\gtrsim S^3\)，各槽先以 S，n 的非零数用 \(O(T/e)\)，\(\int_\chi|W_u|\lesssim N\sqrt P\) 由真实短 \(\ell\) 单周期 Parseval 给。各种 e 位置只是 255 个常数方案，每种对真实 Q 内按槽固定因子；非周期实帽已先分离，绝无把部分 p 误当整 s 的 \(\mu(s)\)。

#### 4. 可以真同时支付的域，及剩余整个满本原二维相干

(8) 中按 \(T_0\asymp T_*\)，实际整数斜率 \((a,v)\) 的总数 \(\lesssim S^5H/T_*^2\)。分 \(\delta\asymp D_0\)，将 (8) 乘 \(D_0\) 个 δ 和前述逐 δ 的原系数；e≥1 且至少一枚删素的最坏项为
\[
 \frac{1}{D_0^{1/2} T_*^{3/2}}\,
   \frac{S H\,\sqrt{P K/E_-}}{N^{\,3/2-a_0}} .                       \tag{9}
\]
指数 \( \max[\sigma+h+(\nu-f+\sigma+h-.166050)/2-(3/2-a_0)\nu]
     =.46623479546\ldots\)，除以 3/2 为 .31082319697。故整个
\[
                \delta^{1/3}T_0\ \ge A^{.3120}                     \tag{10}
\]
都已付，最坏 \(-.00176520\ldots\)，安全保 \(-.0017\)。当 e=1 真完整径向 Poisson 有 T/u≥A^{.3120-.275298}，\(L_u(0)=0\) 使所有非零对偶任意阶小。三/四整槽的粗项 (合 δ 倍段后) 为 \(\sqrt P S^2H/(N^{1/2}S^3 T_*)\)：分母未计 \(T_*\) 的共同指数已 ≤−.186934；(10) 且 δ≲S 强 \(T_*\gtrsim A^{.2008}\)。dyad 常倍不影响。上述 e=1 使用真实整条 w 和共帽，不是本原 k=0 周期常数。

另在不沿 w 拆 e 之前，对每个非峰完整 \((h,k)\)，(5) 的真 \(\tau W\) 和各带 χ 的整槽可用 \(22\) 与四份 \(4/(1-1/22)>4\) 的 Hölder，规模 \(\lesssim\sqrt{NP}N^{1/22}S^4\)。给定 k≠0 的 w|k 软多，\(k\ll\delta S^3\)，于是所有 \(v\le A^{.2855}\) 相对 ≤\(N^{1/22}A^{.2855}/(N\sqrt F)\le A^{-.0007860}\)；k=0 时 v=1,a=0，若不在峰则 h 的原长 \(\ll\delta S^2H\) 也付。给定 h≠0 的 w|h 软多、\(h\ll\delta S^2H\)，所有 \(|a|\le A^{.4480}\) 相对 ≤\(N^{1/22}H A^{.4480}/(SN\sqrt F)\le A^{-.0017100}\)。每档合 \(1/\delta\) 仅软。两个条连 (10) 都按完整真实 (δ,a,v) 划分，交仍分别用同一个有号父/同一根包；可将固定实 \(\sum_i\epsilon_i j_i/s_i\) 窗在所有真有理值之间光滑 Fourier 遮罩（相距 \(\gtrsim S^{-8}\)，\(L^1=O(\log A)\)），其交只平移各个 \(\theta_i\)，真整行峰已按这些实际移位分别付。

最终真正未付的是这个同一母 \(\delta^{1/3}T_0<A^{.3120},\ v>A^{.2855},\ |a|>A^{.4480}\) 的全本原八色普通**带号**短径。原 \(u,\ell\) 的真非主 \(W_u(\chi)\)，共同 w、八处秩和所有三/四真槽相干都在；(9) 未对整个短径分布或之前另选 z 的 \(\prod p_i\) 放大幅给出负幂。

---

### B.3 · PQR 两外小素全匹配：不假新 (U,t)=1 的整提升，八素级单一混尖点

从 determinantellmean 的**未抽原物理正四次**重新作充分比较，非 shortoffsets 已扣异常的有号子图。真 t=rb∼S 的两色小素保留，原外 u∼N 是素；P=N/F、V=S/H、K=SH，原四钟量除去一份物理 S 后的预算为 N²S⁴。真半素 s=pq∼S，其两枚内素介于 E₋=A^.166050、E₊=A^.167492 的定常倍之间。各槽 b_{s,j}=β_s ψ_s(j/J)e(θj/s) 为独立于外行的一份真实可积模式（原 J≲H，θ 可不同），不许在扩大后加入任何依新 U 的算术系数。本文**不需**固定 A 为素。以下“支付”均对此正四次预算，非 Lean 证明。

#### 1. 事前本原内槽与新的整个正父

在原 u 为素、X 的两个小坐标仍单位的每个单钟完整四范，按 determinantinnerslope (1)–(5) 先付非本原 j。若内 p|A：每固定实际 p 的整钟逐点 ≤H（固定小素的短 j Poisson，因为 u∤X，载体 X+cv 非零，v 限模 p 一类；真 p 或 q 的两个 j 孔分别缩模，与 shortoffsets (2) 同证）。固定 A 的这种 p 只有除数软；原质量 C²/F、C=NS，故其四次除原 N²S⁵ 至多 H⁴/(FS³)。按四范的根三角，此步可事前令所有真正 (j,s)=(s,A)=1。原短钟为复杂积时先对原各完整四范用 Hölder；这只给充分父，不把下文八素表误写为旧未取正比较的确切等式。原单位均匀参照已可独立用 #573(1), m=2 给 H²/(SF)。

在每个这样的完整正四范保真正 (s,t)=1，把 u 扩至固定光滑非负整数 U∼N，并把 x≡y(U) 的原单位 t 地址扩作**全部 t 个整提升**。可以保真实 t 盒与其有界非负权 ω_t；定义
\[
 \mathcal Y_j=\sum_{U,t}\frac{\Phi(U/N)\omega_t}{t}
        \sum_{\substack{x\bmod Ut\\(x,U)=1}}
             I_U(x\bmod U)|T(Ut,x)|^j,\qquad
 I_U(y)=\sum_{\ell\equiv-A\bar y\ (U)}w(\ell/P),\quad
 T(c,x)=\sum_{(s,c)=1}\sum_{(j,s)=1}b_{s,j}e_c(jx/s).               \tag{1}
\]
w≥0 is an actual fixed smooth integer short-window upper envelope, Φ covers the true U window; t still consists of the actual two distinct primes, (t,A)=1. 在真正 u 行每份原位置都在 (1)，且新位置均非负。**不约束 (U,t)=1**。若新增 U 含 r 或 b，x=y+Ua, a(t) 仍是互异 t 个模 Ut 的类；不是把两个不互素局部类冒充 CRT。保 (s,U)=1，因为新增 U 可以有某枚内素因子。置 d=(U,A), U₁=U/d。I_U 从模 U₁ 的单位群拉回，其中 ℓ=dℓ₁，ℓ₁≡−(A/d)/y(U₁)，(A/d,U₁)=1；纤维最多 d，若有样本则 d≲P，故逐 U 有 ∑_{y(U)^*}I_U(y)≲P。总质量 \(\mathcal Y_0\lesssim NPS\)。

#### 2. 在新父而非原素 u 父重付一切共享内素与低频

这里足用如下二矩（允许 H/E₋ 的小损）：
\[
 \mathcal Y_2\lesssim NPSK(1+H/E_-)+NK^2.                              \tag{2}
\]
证明：仅在该**完整正**二矩中以 x=y+Uz、长 SV 的真 V 个代表，将 t 暂扩成全部 R∼S；各 s 仍有 (s,U)=1，且对 (s,R)>1 的新行按槽补零。互反的实相先按公共 x/(URV) 模式分离，取不负平滑 Φ₁(R/S)Φ₂((z+y/U)/(SV)) 上包。原 (1) 在此仅用到每个 (U,t,y) 的 t 个整数 lift，根本不需互素；归一为 1/(SV)。同 s 用 z 周期 Parseval 给 NPSK。

若 s=pq,s′=pq′ 只共 p，γ=jq′−j′q 非零，因 j 和 j′ 均本原，q,q′ 不同。与 determinantellmean §2 同，真 z 频为 γ/([s,s′]R)+k/R，k≡−γ/[s,s′](R)，R 要与两真分母互素。若 R∤γ，则离整数 ≳1/S，长 SV 给任意幂软尾；若 R|γ，则 R 为实际非零整数的除数，直接按 ∑I_U≤P 付，不用复合 U 的素模 Weil。真 (s,s′) 数 ≲S²/E₋，得 NPK²/E₋，即 (2) 内 H/E₋ 项。

若 (s,s′)=1，两位合 Poisson 如 determinantellmean §3，m=ss′ 的局部正交给 m e_m(−hy/U) B_s(h,k) overline{B_{s′}(h,k)}，真 (h,m)=1、|k|≲S、0<|h|≲H，B_s=∑_j b_{sj}e_s(kj/h)；注意 e_m 里的 y/U 为有限逆数。因 Φ₂ 用真实平移，对应的实移相恰消其互反实项，留下 e_U(hy/m)。先按真实 log(m/S²) 分离两个伸缩实帽，L¹ 包有任意阶尾，且真归一 S²V/m≍V。定 U,h 两个 s 单位轴上的乘积矩阵，其谱范按乘法 Fourier 恰为 \(\max_\chi|\tau_U(\chi,h)\widehat I_U(\chi)|\)。对非主导子 e，拉回使 e|U₁；缩短 ℓ₁ 帽的本原区间字符和（另按各与 e 互素的单位孔 Möbius）与真 d 纤维给 \(|\widehat I_U(\chi)|\lesssim d\sqrt e\)。额外缺素用真正诱导 Gauss 得 \(|\tau_U(\chi,h)|\lesssim\sqrt e\,(h,U/e)\)：每个与 e 互素的额外因子 a|U/e 的项在 U/(ae)|h 才以 U/(ae) 倍本原 Gauss 出现。本原角总 ≤U(h,d)，主角另为 ≤P(h,U)。这亦即同母类型 prime_full_native_ellu01cusp (2)，但此处要保复半素行的 (s,U)=1 及 (s,s′)=1。两侧实际同余位置仅一次 S/U 提升；在后一门做 \(\sum_{d'|s,s'}\mu(d')\)，所有 d′ 的两侧平方量之和只做一次 ≤4 倍计重，因为每个真 s 有四个因子。定 h 有 \(\sum_{k,s}|B_s|²\lesssim S²H\)；\(\sum_{0<|h|\lesssim H}(h,z)\lesssim H\)（软）。恢复 1/(SV) 后得 NK²。至此新 (2) 证完，不用在旧核先开 (U,t)>1 的有号项。

回 (1) 的原真 t，逐 U,x 固定一个内素 p 时及不固定时，另一位置的整个有号 j 帽的绝对和分别 ≲H、≲S：沿 x+cℓ₀≠0 的整载体读除数；真 (x,U)=1 足以保证非零，哪怕 x 不为 Ut 单位。两个真实 j 孔按 shortoffsets (2) 的缩模法。于是展开新四次后的任何共享小素连通组有 k 个钟时沿真树计 S H^{k−1}。一对共享、另两钟自由时，以 SH 乘这两个真正整钟的 (2) 并 Cauchy；两对及四连通用总质量 NPS，三连通加一整钟用其 (2) 和质量。按有限等号图交精确容斥，故全部重复支归一至多
\[
 \frac{H^2}{FS}\big(1+H/E_-+H/P\big)
 \lesssim A^{-.0367+o(1)}.                                            \tag{3}
\]
余表为四槽八枚不同小素。可用八个独立颜色/有限随机分色的期望实现（原随机权独立 U,t,y）；真四槽速率不要求对同一次先前取样自适应。

#### 3. 真 t 整迹与一次唯一混尖点

在八异表，L=∏s_i≈S⁴，λ=∑ε_i j_i L/s_i 为非零真实整数且 (λ,L)=1；λ/t 用于下文时是**整数**。先在 x=y+Ua, a(t) 的整圈求和；所有 (Ut,L)=1 存留。归一 1/t 恰给 t|λ；若有该条件，则 $e_{Ut}(y\lambda/L)=e_U(y(\lambda/t)/L)$，即使新增 (t,U)>1 也真，绝不在模 U 随便除 t。另在真正原短 w 上有
\[
 I_U(y)=\frac{P}{U}\sum_{k\in\mathbb Z}\widehat w(Pk/U)e_U(-A k/y).
\]
k=0 的整项对应均匀正表 Pŵ(0)/U，不用 (U,A)=1。满 x 的单位区用 [#573(1),m=2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md#L5-L18)，每 c=Ut 的真实表示次数软，得 H²/(FS)。若只 r|x、b∤x，则 r∤U，取 c′=Ub,x′=x/r 模 c′ 为单位；原真实 r 的槽门可在固定 r 后先保。(U,b) 仍仅软次表示 c′，(U,b)>1 不妨。两钟逐点 S、余两真二矩用 m=1 于 c′，真实均匀权 O(P/(NS))、r 个数 R 后得 H/(FR)；换 r,b 得 H/(FB)。双零只 c′=U 单位，四钟逐点 S、合 ∑1/t，得 1/F。可于先分八色后用四个整钟的原 Hölder，在全真实 k=0 单独重付；负号原参照没有被偷放入已证明的非零频。

故除任意阶 |k|>FA^ε 的 Schwartz 尾，原 (1) 的未付部分是下面的**一个真实全 t 正交后的带号幅**，以 N²S⁴ 为预算：
\[
 P\sum_{\substack{L,h\ne0}}\rho_{L,h}
 \sum_{0<|k|\lesssim F}\ \sum_{U\ge1:(U,L)=1}
   \frac1U S(h\bar L,-Ak;U)\Phi(U/N)\widehat w(Pk/U),
 \quad \rho_{L,h}=\sum_{\substack{\mathbf s,\mathbf j,t:\\
              L=\prod s_i,\;\lambda=t h}}
      \omega_t\prod_i b_{i,s_i}^{[\epsilon_i]}(j_i).                  \tag{4}
\]
所有原外两枚素处仅共同的 t=rb 真除数读一次；不用假定 U 为素、(U,t)=1、(U,A)=1 或 (U,kh)=1。各原内小素和 A 互素且大于真非零 k，故 \((hAk,L)=1\)。四钟权按真实可分实模式固定，绝无另一个样本反密度。真实 |h|≤X₀≈S²H。固定 L 后其有色分解只有常数多。点态 (4) 无固定 h 的伪独立素平均。

由 [Andersen–Kıral §3](https://arxiv.org/pdf/1801.06089#page=5) 的 Fricke 缩放，经典和是 $\Gamma_0(L)$ 的 $(\infty,0)$ 混尖点和 $S_{\infty,0}(h,-Ak;U\sqrt L)$，不需给级别再乘 t。恢复几何 1/(U√L) 一次乘 P√L。取 $x_0=4\pi\sqrt{|A k h|}/(N\sqrt L)$，真 $\phi(z)=\Phi(x_0/z)\widehat w((Pk/N)z/x_0)$ 支在 z≈x₀，尺度 \(x_0^2\lesssim1\) 至软（真实 \(AF X_0\asymp N²L\)）。按 [Pascadi Proposition E (3.18),(3.24)–(3.27)](https://arxiv.org/pdf/2404.04239#page=15) 分符号；同号有 holomorphic 与 Maass，异号只 Maass，真实 Fricke 和奇偶相均保留，无同尖点几何对角。连续谱：由 [Young Theorem 6.1](https://arxiv.org/pdf/1710.03624#page=12)，在每个真 cusp 1/f, f|L 处，∞ 的 unit index h 只容 level-one dilation B=1，0 的 unit index Ak 由 Fricke 互换只容另一臂原 B=L；两系数乘积稀释 \(L^{-1} f^{-1/2}(L/f)^{-1/2}=L^{-3/2}\)，其余 Euler 因子有界，除数/ζ(1+2iτ) 的软量含 τ=0 极限。真核的实谱参数高端由 Bessel 方程分部与原帽对数导数可任意阶截，低实端至多软 log。总标签含 k 至多 FK⁴ 次（每个非零 λ 给 t 除数），故全连续相对
\[
  \lesssim \frac{P\sqrt L}{N²S⁴}\,L^{-3/2} F K⁴
        \lesssim \frac{H⁴}{N S⁴}\le A^{-.928914+o(1)}.               \tag{5}
\]
仍需估 (4) 的**全**离散谱（下一稿直接支付低/中 exact level）；这里是用完整正比较打开的同一个宽核，非从 fullonearm 等的抽后子图搬得。

---

### B.4 · 八素混尖点的真离散谱：exact level 不超过五个实际内素的整 219 层

接 determinantucusp (1)–(5) 的同一个**未抽满 t integer-U 正比较**，不向既有稀坐标或另一几何父加谱门。L=∏s_i≈S⁴ 是八个真内素的无平方因子乘积；$(A k h,L)=1$；$h=\sum_i\epsilon_i j_i L/(t s_i)$ 出自真正 t=rb 行，$0<|h|\lesssim X=S²H,\ 0<|k|\lesssim F$（软尾按任意阶）。预算 N²S⁴，PF=N，$A F X\asymp N²L$。前稿全连续已付。本文针对其**含原 Fricke、符号、旧空间和真例外谱**的离散项，而非一张把原 h 通通换为独立随机点的表。

#### 1. 真实 h 源二次，及与另一端未合 k 的独立性

固定本稿的可积实权、颜色、两端符号。$\rho_{L,h}$ 是前稿 (4) 的真实四个短帽及真实外 t 的权；它不依 k、U 或谱形 f。有
\[
       \sum_{L,h}|\rho_{L,h}|²\lesssim K⁴,\qquad
       \sum_L\left(\sum_{|h|\sim Y}|\rho_{L,h}|²\right)^{1/2}
              \lesssim S²K²\quad(1\le Y\lesssim X).                  \tag{1}
\]
第二步只在约 $S⁴$ 个真实 L 上 Cauchy。第一步是 native_sourceenergy (2)–(5) **全 good 的绝对表示数版**，可以带原本稿独立的有界真色权，因上界数的是所有对而非一项特定符号。为自检：同 L 的八色给常数个原有序 s_i；同 t、同 h 以 $t h\bmod s_i$ 读每个 $j_i$，真实非零 λ 再读 t，贡献 K⁴。若 $t=g v,\ t'=g v'$、不同 t，则
$s_i\mid\Delta_i=j_i v'-j'_i v$，且 $\sum_i\epsilon_i\Delta_i/s_i=0$。非比例时任留一非零末槽，前三槽非零直接读 s_i 除数各 ≤H²；零槽若可能则 $g>1$ 且 $j_i=v w,j'_i=v'w$ 给 $O(SH/v)\lesssim H²$，因真外小素 $g\lesssim H$。最后非零 $\Delta_4/s_4=c$ 已定，由 $s_4 c\equiv j_4 v'\pmod v$，约公因子后真实升举与非零的 j_4 倍数相消，给 $O(HS/v)$；g=1 时此为 H。两档原 t,t′ 数量是 $S²$ 或 $S v$，所以非比例交至多 $S² H⁷$。若各槽都比例，$g>1$ 的值是 $\sum\epsilon_i w_i L/s_i\ne0$ 的真除数，$v,v'$ 都有真外素尺度，得 $K⁴/E_{o,\min}²$。这也说明即使仅用绝对源二次，仍利用了同一真实两素 t 而非虚构一份自相关。这些数不需要 U 为素：$\rho$ 本身没有 U。

#### 2. 真旧空间 Gram 两个端点，放大 Hecke 索引而非用松的点态

令 $D\mid L$ 为**单个精确 new level**，$M=L/D$。对任一在 D 归一的本征新形式 f（平凡 nebentypus），在 L 的旧空间用全组 $f|_b,\ b|M$，其中 holomorphic 用 $b^{\kappa/2} f(bz)$，Maass 用 $f(bz)$。在 L 的真 Petersson 计数测度中，矩阵是
\[
  \nu(M)\,\bigotimes_{p|M}\begin{pmatrix}1&a_p\\a_p&1\end{pmatrix},
  \qquad \nu(M)=\prod_{p|M}(p+1),\quad
  a_p=\frac{\sqrt p\,\lambda_f(p)}{p+1}.                               \tag{2}
\]
见 [Blomer–Milićević §3, p.59，含 Maass 情形](https://pure.mpg.de/pubman/item/item_3119993_2/component/file_3451134/Blomer-Milicevic_Kloosterman%2Bsums%2Bin%2Bresidue%2Bclasses_2015.pdf#page=9) 或 [Petrow–Young §2](https://arxiv.org/pdf/1608.06854#page=9)。这份 \(\nu(M)\) 来自改变积分区域，非随意选的谱权。由原两个 index 都与 L 互素，∞ 端真 Fourier 系数仅 b=1 有；Fricke 的 $W_L$ 使 $f|_b\mapsto \omega_{f,D} f|_{M/b}$，故 0 端仅 b=M 有。Gram 逆的恰当非对角元，而非两个独立对角，是
\[
 \nu(M)^{-1}\prod_{p|M}\frac{-a_p}{1-a_p²}
   =(-1)^{\omega(M)}\,M^{-3/2}\lambda_f(M)\,
         \prod_{p|M}(1+p^{-1})^{-2}(1-a_p²)^{-1}.                    \tag{3}
\]
各 p 均大，用已知 \(|\lambda_f(p)|\le p^{7/64}+p^{-7/64}\)（holomorphic 更强），末乘积一致有界。Fricke、负指标奇偶、holomorphic 相位均可在两个**正谱范**配对前作有界乘子，但 (3) 的 $\lambda_f(M)$ **不**按 $M^{7/64}$ 取逐形式绝对。它在真实 $(M,Ak)=1$ 下恰转成另一端的 \(\lambda_f(M)\lambda_f(A|k|)=\lambda_f(A M|k|)\)。故在 D 级原谱范的固定指标为 $n=A M|k|$，$(n,D)=1$；两个调和系数使用 D 级归一的 $\rho_f(1)$ 各一次（Maass 用 \(\sqrt y K_{it}\) 约定，holomorphic 用 $n^{-(\kappa-1)/2}$ 归一）。不把原来 (3) 中的 $M^{-3/2}$ 稀度算两次。

#### 3. 同一真 Y 窗、真实小 x₀ 与整个例外族

定真实 L,D 和一枚真 k，另在 $Y\le |h|<2Y,\ |k|\sim W$ 分号。$1\le W\lesssim F$，预算允许按 W 共 O(W) 个 k 绝对合，**已经在该步不依赖 k 符号抵消**。写 $\vartheta_f=|\Im t_f|\le7/64$ 对例外 Maass，否则取 0。前稿的真实 Bessel 测试
\(\Phi(x_0/z)\widehat w((Pk/N)z/x_0),\ x_0\asymp \sqrt{AWY}/(N\sqrt L)\)
是支在 $z\asymp x_0$ 的光滑函数，不假 x₀ 有正下界。对 $|h|/Y$ 的对数导数各次有同样的尺度界：在变换中只对这两份真实帽和伸缩参数微分，紧支支持仍 $z\asymp x_0$；$\widehat w$ 及其导数有共同 Schwartz 包。故乘在 $[1,2]$ 为 1 的定长紧对数切后对 $\log(|h|/Y)$ 作 Fourier，谱系数模至多
\[
  A^{o(1)}(1+|\xi|)^{-3}
       [\max(1,N²L/(A W Y))]^{\vartheta_f}. 
\]
对 \(|t_f|>A^\epsilon\) 或 \(\kappa>A^\epsilon\) 可在实际 Bessel 方程的光滑帽任意阶分部或 holomorphic 级数给任意软截（原谱系数仅多项式增）；先固定所需 ε 再留余量。可引用 [Pascadi Lemma D / Proposition E](https://arxiv.org/pdf/2404.04239#page=15) 的真实核、低端 log 和区分正负号。此时包含 $f$ 的积分乘子在 Cauchy 外受上述统一包；h 端只有原系数乘 $e^{i\xi\log(|h|/Y)}$。没有假设 $k,h$ 测试已是常数。

真级 D、尖点 ∞ 的 $\mu(\infty)=1/D$。由 [Pascadi Lemmas G,H and Corollary I, pp.17–18](https://arxiv.org/pdf/2404.04239#page=17)，截谱内真调和范：固定的 $n=A M|k|$ 给
\[
   \Big(\sum_f^{\rm har}|\lambda_f(A M|k|)|²\Big)^{1/2}
      \lesssim (1+\sqrt{A M W}/D)^{1/2}.
\]
这是 n 端未经加重的和，含例外；合法从 full D 级正范减到 exact new 基。h 端一般大筛给 $\lesssim(1+Y/D)^{1/2}\|\rho_{L,\cdot}\|_2$。对于**例外** h 臂，另外能无额外费用同时加入 $X_L^{\vartheta_f},\ X_L\asymp\max(1,D/Y)$：若 $D/Y$ 有界则直接 Lemma H；否则取小常数 $\epsilon_0 D/Y$，选择 Corollary I 的一个**固定真紧支**非负辅助函数 $\Phi_0\in C_c^\infty([1,2])$，$\int\Phi_0>0$。对该推论 (3.29) 的所有实 $m,n\in[Y,2Y]$ 和 $c\in\mathcal C_{\infty,\infty}=D\mathbb N$，有 $\sqrt{mn}\,(\epsilon_0 D/Y)/c<1$（例如 $\epsilon_0=1/10$），故完整几何边**逐项严格为零**。不是把原 $\widehat w$ 的长尾说成紧支；此处用的是另一个既有谱不等式的真辅助试验。故 (3.29) 给上述加权二维正范，系数平方上的 \(X_L^{2\vartheta_f}\) 只在取根后抵一个 \(X_L^{\vartheta_f}\)。固定可积 Fourier 调制及正负 h 两组均可以该同一界处理。

于是单档所有残余变换涨幅至多 \(\max(1,N²L/(A W\max(Y,D)))^\vartheta,\ \vartheta=7/64\)。连同 h 端大筛和真 k 个数 W 有数值不等式
\[
 W(1+Y/D)^{1/2}\max(1,N²L/(A W\max(Y,D)))^\vartheta
      \lesssim F(1+X/D)^{1/2},\quad X=S² H,                         \tag{4}
\]
因为 AF X≍N²L；先用 $W(F/W)^\vartheta\le F$。若 $Y\le D$，余率 \(\max(1,X/D)^\vartheta\le (1+X/D)^{1/2}\)；若 $D<Y\le X$ 则 \((Y/D)^{1/2}(X/Y)^\vartheta\le(X/D)^{1/2}\)。常倍端点与任意阶真尾只软。正谱参数与 holomorphic 直接令 \(\vartheta=0\)；这里所有例外都已算，非仅“可能没有例外”的假设。

#### 4. 对整个 h 箱和全 k 的真合计

在每个原 L 的真实旧块，用前因 $P\sqrt L$, (3)、两真调和范与 (4)，最后才以 (1) 跨 L Cauchy（同一位置类型的 D 是从每个 L 真读出的 D(L)，不是固定一个 D 却仍假有独立的并计数）。除原 N²S⁴ 并用 $PF=N$，每个固定 exact-level **位置类型**在真实倍尺度 $D_*$ 下至多
\[
 \boxed{\quad
 \frac{H²D_*^{3/2}}{N L_*}
       \left(1+\frac{S² H}{D_*}\right)^{1/2}
       \left(1+\frac{\sqrt{A F L_*/D_*}}{D_*}\right)^{1/2}
       \quad} ,\qquad L_*\asymp S⁴ .                                \tag{5}
\]
两种 c/θ、Y,W 实模式有界积分或软数 dyad 都还原。这个估计已经合完每个 h 的原所有 $\mathbf j,t$ 的有号源，右臂保真正 $A$（未平均 A），不是把一个不存在的外样本当均匀。对任意 $D_*$，(5) 的幂随 $D_*$ 增加：两个括号最坏共扣 \(D_*^{1/2+3/4}\)，仍余 \(D_*^{1/4}\)。

在 $\nu=.275278/.275298,\ \pi=.499572/.499592,\ \eta=.061686/.061706,\ j_0=.166050$ 或 $\pi/3$， $\sigma=\pi-j_0,\ h_0=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta$ 的十六共角，代 $\delta=i(.167492)$ 为 i 枚真内素的保守上端，(5) 指数为
\[
 2h_0+\tfrac32\delta-\nu-4\sigma+
 \tfrac12(2\sigma+h_0-\delta)_++
 \tfrac12\big((1+4\sigma-\delta+f)/2-\delta\big)_+.
\]
$i=0,1,2,3,4,5$ 的最大值依次是
\(-.2551515,\ -.2132785,\ -.1714055,\ -.1295325,\ -.0876595,\ -.0120386666\ldots\)。
故在此原八素混尖点上，exact $D$ 至多有五个内素时，**整个普通/例外 Maass 与所有 holomorphic** 的真实有号和均已支付，可安全留 $A^{-.011+o(1)}$。共有 $\sum_{i=0}^5\binom8i=219$ 个位置类型，而非 219 个数值模数。其余 37 类（六枚、七枚、八枚）仍是实际离散主核，不靠连续谱已小或稀计数声称全题证毕。

---

### B.5 · 原八素混尖点：六素 exact 起源中整漏一个真实半素槽的四个全谱型

无新取样。沿 determinantucusp (4) 的整个有号整数 \(U\) 母及 determinantucuspfive (1)–(5) 的真正 \(\rho_{L,h}\) 与谱归一。记 \(\mathcal B_4=N^2S^4,\ K=SH,\ P=N/F\)，每个内半素有两个第一因子，均 \(\asymp[A^{.166050},A^{.167492}]\) 意即其真实指数在该区间（容定常倍）。固定原八个不同的颜色及外 \(t=rb\sim S\) 两色，无交。此处只取 exact 起源 \(D=L/s\)，其中 **\(s=pq\) 是整个第四槽**，\(D=s_1s_2s_3\asymp S^3\)。可换任一槽，共四型；不包含漏出的两枚素分属不同槽的另 24 个六素型。真实平滑权、共轭号与 \(\omega_t\) 如母稿。证明借鉴另一 PQ 父的 trueclock_prime_full_native_ellthreeoldgeom/ellthreeoldspectrum 的领几何回放，但下列复半素非单位、两素外 \(t\) 与两枚漏素的一次梯度都在本父重证。

#### 1. 完整 \(D\) 领几何回放与两种不同的原二矩

母稿 old Gram 两个对端元包含
\[
 s^{-3/2}\gamma_s\lambda_f(s)(1-a_p^2)^{-1}(1-a_q^2)^{-1},\quad
 a_p=\sqrt p\,\lambda_f(p)/(p+1),\quad
 \gamma_s=\prod_{p'|s}(1+1/p')^{-2}.
\]
本式只有两枚漏素，故 \((-1)^2=1\)；Fricke 与符号系数保持。先取末两逆因子的领标量 1。把 \(\lambda_f(s)\lambda_f(h)=\lambda_f(s|h|)\) 放入同一 \(D\) 级 \((\infty,0)\) Kuznetsov；这一步先加全 \(D\) 谱，§4 再扣。原真实测试参数 \(4\pi\sqrt{|Akh|}/(N\sqrt L)\) 正是新指标的 \(4\pi\sqrt{|A k s h|}/(Ns\sqrt D)\)。真实几何量为
\[
 \sum_{\boldsymbol s,\boldsymbol j,t:\ t|\Lambda}
 b_{\mathrm{orig}}\gamma_s\ \frac{P}{s}
 \sum_{k\ne0}\sum_{\substack{v\sim Ns\\(v,D)=1}}
 \frac{S(s h\bar D,-A k;v)}{v}\,
 \Phi(v/(Ns))\widehat w(Ps k/v).                                      \tag{1}
\]
这里及下文 \(\lesssim\) 带原软损；\(h=\Lambda/t\), \(\Lambda=\sum\epsilon_i j_iL/s_i\ne0\)。逆 Poisson 暂补 k=0（§3 退还）后前因 \(1/s^2\)、真帽 \(\ell\asymp P s\)，对 \(x(v)^*\) 要求 \(\ell\equiv -A\bar x\bmod v\)。真实 \(t\) 门作
\[
 t^{-1}\sum_{z=x\bmod v}^{\,z\bmod tv}e_{tv}(s\Lambda z/D)
 ={\bf1}_{t|\Lambda}e_v(s h x/D),
\]
其中 \((sD,t)=1\)，不需 \((t,v)=1\)。故三未漏槽相位是 \(e_{tv}(\epsilon_i j_i s^2 z/s_i)\)，漏槽是 \(e_{tv}(\epsilon_4 j_4 s z)\)，就算 \(p|v\) 也有意义。

取 \(V_0=NS,\ C_1=S V_0\)。先在 \((s,v)=1\) 置 \(X=s^2z\bmod tv\)，三未漏钟是完整 \(T_i(tv,X)\)，漏槽为
\[
 B_{v,t}(X)=\sum_{s=pq:(s,v)=1}\alpha_s(v)
    I_{s,v}(X)\sum_{(j,s)=1}b_{s,j}e_{tv}(\epsilon_4 jX/s),\quad
 I_{s,v}(X)=\sum_{\ell\equiv-A s^2/\!X(v)}w(\ell/(Ps)),
 \qquad (X,v)=1 .
\]
\(\alpha_s(v)\) 含原 \(\gamma_s(S/s)^2\Phi(v/(Ns))\)、有界色权，独立 \(j,X\)。按真实顺序有
\[
 \sum_{v,t}\sum_{X(tv),(X,v)=1}|B_{v,t}(X)|^2
 \lesssim C_1^2 K (1/F+ H/\sqrt{V_0}).                              \tag{2}
\]
固定 \(v,t,X(v)\) 合所有 \(t\) 个 \(X\) 提升，精确迫 \(t\mid j s'-j's\) 且带 \(t\)。整等时两分数均已本原、短 \(j\) 非零，只会同 \(s,j\)，同槽因子排列常数。真 \(Ps\ll v\)，\(I\ll1,\ \sum_{X(v)^*}|I_{s,v}(X)|^2\lesssim Ps\)：即使 \(d=(A,v)>1\)，只 \(\ell=0(d)\) 且每 \(\ell\) 至多 d 个解，有解 \(d\lesssim Ps\)。非整等时，先以真非零整数从两端 \(s,j,s',j'\) 读原 \(t\) 的除数（本有序 \(r,b\) 至多常数种），\(b_0=(js'-j's)/t\ne0,\ |b_0|\lesssim H\)。两 \(\ell\) 帽各自 Poisson 的真系数为 \((Ps/v)\widehat w(Ps k/v)\)，全 \(k\) 的绝对和一致有界；\(X(v)^*\) 的整和是 \(S(b_0/\!(ss'),-A(k s^2-k's'^2);v)\) 至两原符号。不要求第二参数本原，真 Weil \(\lesssim\sqrt v(b_0,v)^{1/2}\)；合 \(v\asymp V_0\) 为 \(\lesssim V_0^{3/2}\)，因 \(|b_0|\ll V_0\) 且除数软。真非对角 \(\lesssim K^2 S V_0^{3/2}\)，即 (2)。

\(X(tv)^*\) 时另三未截钟的联合平方以 Hölder 和母稿 pinned [#573(1), \(m=3\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md#L5-L18) 给 \(\lesssim(C_1^2+S^5H)K^3\lesssim C_1^2K^3\)：真 \(c=tv\) 的表示仅除数重，\(SH<N^2\)。按 (2) 与此同一 \(v,t,X\) 的正范 Cauchy，真 \(1/(t s^2)\asymp S^{-3}\)，全单位主区相对 \(\mathcal B_4\) 为
\[
 \frac{H^2}{S}\left(F^{-1/2}+\sqrt{H/\sqrt{NS}}\right)
 \le A^{-.017036+o(1)}.                                               \tag{3}
\]
两个角最坏分别 −.017037 及 −.060407。这里单位限制在 (2) 只于取正后扩大，不把 \(I\) 的 \(1/F\) 当作任意有号子表密度。

#### 2. 全部真实复合非单位，包括 \(p^2|v\) 和 \(r,b\mid X\)

从 z 未换元的全式分层，取 \(g=(s^2,v),\ E=\mathrm{rad}(g),\ v=g v_0\)，\(Y=(s^2/g)z\bmod t v_0\)。\((s^2/g,t v_0)=1\)，\((Y,v_0)=1\)，最多 g 个 z 原像。再令 \(\delta=(Y,t)\mid t,\ (\delta,v_0)=1,\ Y=\delta Y_1\)，则 \(Y_1\) 是真模 \(c_2=t v_0/\delta\) 的单位，所有三未漏钟变成原 \(T_i(c_2,Y_1)\)。从模被除掉的 \(g,\delta\) 的原色都与三钟互异，所以未漏钟的所有原 \((s_i, tv)=1\) 门和 \((s_i,c_2)=1\) 一致，不产生其外隐藏的非单位筛。对每类素幂型，写 \(G\asymp g,\ B_0\asymp\delta,\ \mathcal X=G B_0,\ C_2=C_1/\mathcal X\)；每个 g 的底素都已指定在 \(s\) 中，故该 dyad 的真 g 数 \(\lesssim E\)（此处 E 也指其固定倍尺度）。每个真 g 的 \(\#s\lesssim S/E\)，\(\#\delta\lesssim B_0\)。固定 \(g,\delta\) 后 \(c_2=(t/\delta)v_0\) 仍仅除数多表示；\(\delta=1\) 和 \(\delta=t\) 含于内。

对 \(g\delta>1\) 先取 \(I\ll1\)。不等同所有分母时，漏钟及 g 个原像的最粗代价 \(\lesssim g K/E\)，其中对每个 z 仍保短 \(j\) 真实长度 H，无 (s,v)=1 假设。其它三个钟以各自 #573 \(m=2\) 和总质量得三次矩上包 \(C_2^{1/2}(C_2^2+S^3H)^{3/4}K^{3/2}\)，或用逐点 \(S^3 C_2^2\)。逐点 S 的原整数除数来自 \(Y_1+c_2 n\) 非零（\(c_2>1\)：\(g|s^2\)、\(g\le O(NS)\) 使 g 至多三枚带重内素，故 \(v_0\gg A^{\nu+\sigma-3(.167492)}\)）。合前述真计数后，原归一上包为两者小值
\[
 \min\left\{\frac{H^{5/2}}{\sqrt S\,\mathcal X}
 \left(1+\frac{H\mathcal X^2}{N^2 S}\right)^{3/4},\
             \frac{SH}{\mathcal X}\right\}.                           \tag{4}
\]
注意 \(p^2|v,\ p|s\) 时 \(g\nmid s\)，未曾将漏钟伪换为模 \(c_2\) 的 \(jY_1/s\)；(4) 用真实 g 个原像点态 H 正可覆盖。真 \(\mathcal X\) 含带重两枚/三枚素时，首项的十六共角分别不超过 \(A^{-.073526+o(1)}, A^{-.025688+o(1)}\)。四枚以上用次项不超过 \(A^{-.160519+o(1)}\)。

仅一枚时强化漏钟，解释为何可用在原帽。若 \(g=1,\delta\) 一枚，仅在真 \((s,v)=1\) 分支，漏钟系数 \(I_{s,v}(\delta Y_1)\) 独立 \(j\)、至多常数，其相为 \(e_{c_2}(jY_1/s)\)。逐 \(c_2,Y_1\) 先在每 s 合完整 \(j\) 后才在 s 上取绝对，所有 s 的此项 \(\lesssim S\)（故比原 K 省 H）。若 \(g=p,\delta=1\)，\(v_p(v)=1\)，而 \(q\nmid v\)；于是 \((s,c_2)=1,\ s^2/g\) 在 \(c_2\) 单位，漏钟相 \(e_{tv}(j s z)=e_{c_2}(jY_1/s)\) 在全部 g 个原像相同，尽管其 \(I\) 可不同仍独立 j。固定真 p 在 \(s=pq\) 时，完整 \(j\) 合后 \(\sum_q|\sum_j b_{pq,j}e_{c_2}(jY_1/(pq))|\lesssim H\)，比粗 \(K/p\) 省 \(S/p\)。直接核：原未补孔 j 帽的整除载体 \(Y_1+c_2 n\ne0\)，真 n 在公共长 \(S/J\) 窗，若固定 p 则其中只一模 p 类，每非零载体只除数重。若 \(p|j\) 的原修补，剩 q 分母并合 \(O(S/J)\) 个 n，每个付 \(J/p\)，得 \(S/p\)；若 \(q|j\)，固定 p 后逐 q 的 \(J/q\) 总 \(\lesssim J\)；两者交无非零 j。原可积分实模式及 \(\theta j/s\) 的公共真平移只移 n 窗。同理无固定 p 时的整表 \(S\)（两个孔各合 \(\sum 1/p\)），不对任意随 j 变的 I 作点态。在 (4) 第一式分摊这份 \(H\) 或 \(S/p\) 后，一枚类最坏 \(\le A^{-.073526+o(1)}\)。这一节原量各交由真正 \(g,\delta\) 互不交分层，未把已知全单位的 signed 付款借给任意四钟掩码。

#### 3. 真正的虚补 \(k=0\)

刚才的几何包括 k=0，(1) 要单独扣回。维持同一整 t 平均和各 \(g,\delta\)，短样权替为 \(Ps\widehat w(0)/v\ll1/F\)。在 \(g=\delta=1\) 时，这是固定紧窗内的 \(s,v\) 光滑比权；连 \(\Phi(v/(Ns))\) 先按 \(\log(v/(Ns))\) 作可积模式分离，才四槽均为完整钟，\((s,v)=1\) 是其原非单位门。#573 \(m=2\) 的真 \(C_1^2\) 主尺度恢复 \(\lesssim H^2/(FS)\) 相对费用。其余各类按 §2 原方法（本系数不依 j 且更小）。因此 (3),(4) 给出的真领几何连去零的完整关系成立。

#### 4. 谱本身的全部补偿：两枚漏素的一次 Taylor 必须按另一枚真素合

令 \(\vartheta=7/64\)。\((1-a_p^2)^{-1}(1-a_q^2)^{-1}=1+a_p^2+a_q^2+O(E_-^{-2+4\vartheta})\) 一致成立。余因取绝对只在每个真实 \(L,f\) 的完整谱 Cauchy：原 \(\lambda_f(s)\) 仍能移到 \(A|k|\)，乘母稿 ucuspfive (5) 的 \(D\asymp S^3\) 界（此处 \(X=S^2H<D,\ \sqrt{AFs}<D\)），得 \(H^2\sqrt S\,E_-^{-2+4\vartheta}/N\le A^{-.027704+o(1)}\)。它不将 Taylor 尾的 f 依赖放进下述合 q 的源。

一次 \(a_p^2\) 的权为 \(\ll p^{-1}\) 光滑单质因子乘 \(\lambda_f(p)^3\lambda_f(q)\)，因 \(\gamma_s\) 完全乘积、同一 q 颜色。先对原 Bessel 在真正 \(\log(q/Q_0)\)、\(\log(|h|/Y)\) 及真 \(k\) dyad 作公共 Fourier（与 ucuspfive §3 同一紧帽/导数，允许模式依 f 而有共同 \(A^{o(1)}\max(1,N^2L/(AWY))^{|\Im t_f|}\) 包；\(Q_0\asymp q,\ W\asymp |k|\)）。此后固定 \(D,p,k\) 和该模式，\(\lambda_f(q)\lambda_f(h)=\lambda_f(q|h|)\)，把所有 q **真实合入同一 h 臂**；整数 \(h'=q|h|\) 每个仅除数多 q。故 \(\sum_{D,p}\|b_{D,p}(h')\|_2^2\lesssim K^4\)，用的是 ucuspfive (1) 中所有真 L 的同一正表示数二能量，所有 q 复相及光滑因子仅有界；\(\#(D,p)\lesssim S^3 P_0,\ P_0\asymp p\)。另一臂 \(\lambda_f(p)^3=\lambda_f(p^3)+2\lambda_f(p)\)，且 \((A k,p)=1\)，故固定索引 \(n=A|k|p^j,\ j=1,3\)。Pascadi Lemma G 在真 D 的 \((1+\sqrt{A F p^3}/D)^{1/2}\) 是常软，非裸给 \(\lambda_f(p)\ll1\)。

\(h'\) 臂长度 \(Q_0Y\)；例外加权与母稿 ucuspfive §3 的**另一紧支空几何试验**完全同理，将 \(D/Y\) 替为 \(D/(Q_0Y)\)，从而 W 个真 k 和剩测试至多 \(F(1+Q_0X/D)^{1/2}\)。合 \(D,p\) 的根范先付 \(\sqrt{S^3P_0}K^2\)，恢复制式 \(P\sqrt L\,s^{-3/2}p^{-1}\)、除原 \(\mathcal B_4\) 得
\[
 \frac{H^2}{N\sqrt{P_0}}\sqrt{1+H/P_0}
     \le A^{-.016002+o(1)} .                                          \tag{5}
\]
同理 \(a_q^2\)。不可先对每个 q 分开取整体 Cauchy，否则少不了 \(\sqrt{Q_0}\)。所有实号和 holomorphic/regular/exceptional 均在本步算过。

最后从 §1 完整 D 几何扣 D 的连续谱（两个单位指标 \(s h,A k\) 仍然本原到 D，其 \(D^{-3/2}s^{-3/2}=L^{-3/2}\) 与 ucusp (5) 同）；扣所有 exact \(E|D,\ E<D\) 的 D-old 与 Fricke，真实系数为 \(s^{-3/2}\gamma_s\lambda_f(s)B_{D/E}(f)\)。因 \((s,D)=1\)，其中 Hecke 因子仍恰 \(\lambda_f(L/E)\)，除 \((L/E)^{-3/2}\) 以外的各乘子一致有界并只依 \(f,L\)，所以按 ucuspfive (1)–(5) 在此真实新权上逐 \(L\) **重新**估，\(\Omega(E)\le5\) 最坏 −.01203866，不从之前原低层 signed 数值直接相减。因此四个指定的全 exact 六素型各保 \(A^{-.011+o(1)}\) 原预算，含两个端点 old 列、两号、全部离散例外。高层中另 24 个跨槽的六素型、全部七素与八素型均未由本稿解决。

## C. I-56 actual QP response: real restrictions and intersections

### C.1 · 原双除数中一整个 u 本征标签：对其余 ξ 两端完全相干的任意整块图

这是 (885′),(890′) 的**同一个真正双中心正父**，先从 (863′) 未截、非零短 e、真实 \(j(w)^*,\ 0<|j|\lesssim D<p<w\) 作原物理 \(A_u\) 的单位 Haar。不同于 (890′) 的稀 η 标签图：本稿可留整层 ξ×ξ 有号交，但不许截断层内任一子图。\(s,t\asymp R,\ u\asymp R,\ p\asymp P,\ B\asymp B_\star=c/H,\ Z_0=RB_\star,\ J_0=BL/R\)，归一与 (886′) 相同。

#### 1. 未截物理 Haar 的负背景是一张完整负平方

固定任意允许的真实 \(A_\xi\in U_\xi\)（可随实际外 c；内 \(s,t,\kappa\) 上共同）。取 \(A_u\) 遍历 \(U_u\)，与 \(A_\xi\) CRT 成 \(A(w)^*\)。先对原 \(D_tP_s\) 的**整平方**作平均，再以 (862′) 的真 \(\chi(p)\) 全和读两端 \(j/x=j'/x'(p)\)，其中 \(z=t x,\ z'=t x'\)，原 \(x=\alpha e(s),\ x'=\alpha e'(s),\ \alpha=c/t(s)\)。真 \(x,x'\in U_c\)；e,e′ 均非零且为 s 单位，故 \(s\nmid x x'\)（这里仅用 \(|e|,|e'|\ll s\)）。相位 \(e_w(-A j/(ptx))\) 的 u 平均在打开的**整个**原行内给
\[
 {u{\bf1}_{j/x=j'/x'(u)}-1\over u-1}.                              \tag{891′}
\]
原真 \((p t\xi,u)=1\)，故 local 比共相系数是单位。减的 \(-1/(u-1)\) 在同一个 \(\kappa(p)\) 正直接和中，正好是去掉 u 相位、仍保全 \(\xi\) 相、\(j,x,e,s,t\) 实帽及真孔的完整负平方；只在做 Haar 的**一侧上界**时丢去它，不声称其在任何有号截子中仍非正。余项取绝对可保真实的同余
\[
    p u\mid\Delta,\qquad \Delta=j x'-j'x ,
\]
其中 \(u\) 与 \(p\) 互素；并且不是合成 c(pξu) 的同余。以下估计的正或绝对表不再需 \(\xi\) 的实际相位。

定 u 后确有真共同包 \(b^*_u(j)\ge\sup_{p,\xi}|b_{u,p\xi u}(j)|\)，带共同 dyad 和原实模式积分时 \(\sum_j|b^*_u(j)|^2\lesssim R\)，同 (622′),(820′)。简核：只在真实共同算术 \(\gamma_g\) 的 (593′) 取 \(y=c/C\) 光滑 Sobolev，上包每 j 的 \(\sup_y\) 后再 \(\sum_j\)；\(g\) 算术窗在所有已选 p,ξ 相同（\(g<\min(p,\xi,u)\)），微分仅打实帽。各定 y 的 (594′) Farey 二范及 y 导数二范同 \(\lesssim R\)，实模式按绝对可积包合。j 的 \(\xi,u\) 单位门可以在这张正包中舍去；真正的原 \(x,x'\) 仍在 u 单位才允许下一步读 \(j'\)。不能用 \(\sup_c\sum_j|b_{u,c}(j)|^2\) 冒充该逐 j 包。原 p/ξ/u 的真 \(h_c p N^2=c\) 只按同 dyad 的正外预算计一次。

#### 2. 非零 Δ 严格保一份原 b 二范

先固定真 \(u,\xi\)，放 \(\alpha(c,t)\) 至**全部**同一个真 s 的单位类；因此 \((s,\alpha)\) 共 \(O(R^2)\)。把 B、L 的实支持取该真 dyad 包。每个 \(\alpha,s\) 的 \((x,e)\) 有 \(O(J_0)\) 个（含符号；给 x 确定真短 e），两端皆在同类门。用 \(|b_j b_{j'}|\le(|b^*_u(j)|^2+|b^*_u(j')|^2)/2\) 分两项，对称只写前者。给 \(j,x,x'\)，\(x\) 在 u 单位，真 \(u\mid\Delta\) 迫 \(j'=j x'/x(u)\)，其非零有号窗内最多 \(O(1+D/u)\lesssim D/u\) 个。每个 \(j'\) 后 \(\Delta\ne0\) 已为固定有号整数，\(p\mid\Delta\) 只读除数多个实际 p。于是 c 已定；最后 \(t=c/\alpha(s)\) 在真同 s 尺的窗只 \(O(1)\)。先读 p 以后决不再次合全 \(O(R)\) 个 t，也不要求素等分布。最后合 j 的真实包平方只 R。

固定外 \((u,\xi)\) 的上述总计为 \(\lesssim R^2 J_0^2 R(D/u)\)。因此在完整外 p 归一 \(P^{1-o(1)}\) 与原 \(s,t\) 份额下，这个原匹配的非零真差部分相对
\[
   \lesssim {\mu_0\over BL R^2 P}\, R^2 J_0^2 R(D/u)
      ={\mu_0 B L D\over P u R}
      \le A^{-.009950+o(1)}.                                        \tag{892′}
\]
用 \(-.064335+.438245+.027900+.247820-.259950-.199815-.199815=-.009950\)。合实际 \(\xi,u\) 不再收新密度；固定的是所有同类 p 的原物理上包，非逐 p 界，也未以任意自适应 p 表占位。该数是平方归一。

#### 3. 整等不能用 p 的除数回读

若 \(\Delta=0\)，固定 \(j,j'\) 取有号本原 \(v=j/g,v'=j'/g,\ g=(|j|,|j'|)\)，\(J=\max(|v|,|v'|)\)，则 \((x,x')=d(v,v')\)，\(0<|d|\lesssim B/J\)。\(s\nmid v v'd\)，真 \(s\mid v e'-v'e\)：
* 若 \(v e'=v'e\) 字面成立，则 \(e=f v,\ e'=f v'\)，真实 \(0<|f|\lesssim L/J\)，特别 \(J\lesssim L\)。每个已选真 \(c,s,t,f\) 决 \(d=c f/t(s)\)，有效 \(1+B/(sJ)\lesssim B/(sJ)\) 因 \(B/(RL)\gg1\)。故真 \((d,f)\) 只 \(O(BL/(sJ^2))\)。按 (870′) 的 \(1/J=\gcd/\max\) 两向 Schur，\(1/J^2\le1/J\)，合两 b 给每真 q \(\lesssim (BL/R)R=BL\)。
* 若 \(v e'-v'e\ne0\)，每 \(j,j',e,e'\) 后 s 只有除数重。此时**不**读 p；每个实际 c,t,s 固定后，d 在 \(d=ce/(tv)(s)\) 一个真类，数至多 \(1+B/(sJ)\)。合全 t 成本 \(O(R)\)，非零 e,e′ 的上包 \(L^2\)。用 \(\sum |b_j b_{j'}|\lesssim DR\) 于常数 1，第二项用 \(1/J\) 的 Schur 与原二范 R。故每 c 的全 q 总计 \(\lesssim R L^2(DR+B)\)，回原归一 \(\lesssim\mu_0 (D L/B+L/R)\)。

两支总相对 \(\lesssim\mu_0\)。连 (891′),(892′)，得原未切 \(D_tP_s\) 在整个非零 e 父的 \(A_u\) 单位 Haar 相对正平方 \(\lesssim A^{-.009950+o(1)}\)。若选择 (870′) 的全 e 父，e=0 的另付本身对任何 \(A(w)^*\) 一致，可在这个真正平均内用根范三角补入；不在该额外 e=0 支强用 \(s\nmid x\)。

#### 4. 回到同一真 Y，而非偷接任意 ξ 子边

为保 (885′) 的普通端，先从原 \(X_\chi\) 整 Haar 正父去 (865′) 的两个单门及其交：这些完整根范估计对各实际 \(A_u\) 一致，故同一个完整 Haar 在双中心算子 \(\mathcal T^\circ\) 内保持上述界。若原输入实帽需先分离，固定有序共同模式再以可积包络根范合回。原 \(A\) 只进 \(h\mapsto A h\) 的共同乘法旋转，**X、Y、坏 \(\chi\) 行与 \(\eta\) 目录一律不依 \(A_u\)**，保证这是单一物理平均。

在 (884′),(885′) 中整删掉的坏或低阶 \(\chi\) 行本来就是这个 Haar 正直接和的部分；去掉只能减小它，不须误用那一份仅 \(-.002290\) 的全定点误差限制此处 Haar。对剩余 \(\chi\)，谱剪差只有 (883′) 的三份：高 η、预定本原目录、全非本原。由 (873′) 其根范改变量对每个 \(A_u\in U_u\) 的相对平方均 \(\lesssim A^{-.06210+o(1)}\)（高为 \(-.08722\)，\(H M/w\le-.062105\)）。旋转后 \(Y_\chi\) 在 \(\eta\) 坐标只多 \(\eta_u(A_u)\)。因此同一个新父在该完整 Haar 上的正平方，即
\[
  \sum_{\text{原外 }c,q,\chi}^{\rm norm}
       \sum_{\alpha\in\widehat U_u}
       \left|\sum_{\eta:\eta_u=\alpha}
              {\widetilde Y_\chi(\eta)\over\sqrt{n_w}}\,
                 \eta(-A/p)\,V_{\chi\eta}(q)\right|^2
       \ \lesssim A^{-.009950+o(1)} .                               \tag{893′}
\]
这里 \(\sum^{\rm norm}\) 含原 \(h_c,1/(p-1),\mu_0/(BLR^2)\) 一次；保任何一个允许的另一坐标 \(A_\xi\)，原 \(A_u\) 在固定 \(\alpha\) 的整平方只是一颗模一相。式 (893′) 内的平方包括所有真实 \(\eta_\xi,\eta'_\xi\) 和两端完整整数 x 表，而不是 η 单谱对角。

更一般，对各真实 \(c,s,t,\chi\) 给一个 \(u\)-标签有向图（可依这些真实外标签和有序实模式），最大入/出度皆 \(\le M\)，每边必须取**整两端的 ξ 自由求和**。按其行真块振幅做双向 Schur 后，这整带号图相对 \(\lesssim M A^{-.009950+o(1)}\)；\(M\le A^{.008}\) 给 \(-.001950+o(1)\)。一块中真 ξ 邻居可有 \(\asymp\xi\)，原 η 粗总度可约 \(A^{.158}\)；不允许同结果用于任意稀剪 ξ 子边、也不把全部不同 u 标签自动当作这类低块度。与 (890′) 的两种图若要并用，交须按本身结构重付。本稿并未消除一般不同 u 的稠密主项。

---

### C.2 · 真大素标签 η_u、η′_u 完全自由：沿外真 t 的整块范与共同 D 四矩

承 (862′)–(867′),(883′)–(890′)。本文的 B 在每个已定 c 一律取与待完成 t 无关的 B_*=c/H（或同一事前 dyad 参照）；把原 ct/K 等真实比值全留在共同实 Fourier 模式里。因此 (895′) 的 D_{ψ,λ}(B) 及其中每个 W₁(x/B) 不随随后完成的 t 改变。本稿不是在 (893′) 已切有号图中“交换两个素”，而是先将**同一实际端** \(Y_\chi\) 在整正根范还原到真 \(D_tP_s\)，再对原 \(s\) 点位作乘法展开。\(s,t,u\asymp R,\ w=\xi u,\ c=pw,\ B\asymp c/H,\ Z_0\asymp RB,\ L=R/H\)。仍在非零短 \(e\) 的原比较；\(s,t,p,\xi,u\) 各处原规定的互素、真 \(h_c pN^2=c\) 与定点 \(A\in U_w\) 均保。符号 \(\lesssim\) 只含已注明实模式可积质量及任意小软损。

#### 1. 在整正范还两个真门，且原谱裁剪不被放大

记 \(\mathcal T^0Y,\mathcal T^\circ Y\) 分别为 (863′) 原双门和双加性中心的整振幅（\(Y_\chi(-A/(pz))\) 配 \({\bf1}_{(z,c)=1}\bar\chi(z)\)），两者使用同一端。其差精确为两线性算子 \((E/s)D_t+P_s^\circ/t\)。后者一整范平方由 (866′) 的 \(d=1\)、真实 \(1/t^2\) 给 (873′) 的普通界。前者置 \(z=tx\)：对任意共同输入 \(U_\chi\)，在每原 \(c,s,t,\chi\)，
\[
 \left|\sum_{|x|\lesssim B} W(tx/Z_0)\bar\chi(tx)
                 U_\chi(-A/(ptx)){\bf1}_{(x,c)=1}\right|^2
       \ \lesssim {B^2\over w}\sum_{h\in U_w}|U_\chi(h)|^2.
\]
这是 Cauchy 后每个反比有限 \(h\) 的 \(O(1+B/w)\lesssim B/w\) 个真实 x，不是对逐谱有号子图作上包。乘 \(|E/s|^2\lesssim L^2/R^2\)，合真 s,t 再乘原标准，得
\[
 \|(\mathcal T^0-\mathcal T^\circ)U\|_{\rm orig}^2
 \ \lesssim\ {\rm Avg}_c \;L\,{\mu_0 B\over p w R^2}
                                \sum_{\chi,h}|U_\chi(h)|^2.          \tag{894′}
\]
对 (885′) 的 \(Y\)，先只保最终存活的整 \(\chi\) 行。原未改 \(X\) 在这部分行的两个单门/双常误差由 (865′) 的完整正和缩小，数值 \(-.076465\)。这些行中的 \(U=Y-X\) 只含 (883′) 三份真端改，其同一能量相对平方 \(\lesssim A^{-.06210+o(1)}\)，(894′) 至多额外 \(L\le A^{.027900}\)。坏/低阶 \(\chi\) 行在两个 \(Y\) 表均严格为零，故不把 (884′) 或 .085 低阶的较弱成本乘 L。于是两个 \(Y\) 整正振幅之差的相对平方 \(\lesssim A^{-.03420+o(1)}\)，它们是对原任务等价的两份充分正界（仍加 (885′) 原已经证明的根误差）。这不是对 \(\mathcal T^\circ\) 已切出的某张有号图还门。

#### 2. 真实 \(\lambda(s)\) 乘法展开；先保模一因子后才完成 t

在 \(\mathcal T^0\) 置 \(z=t x\)。非零真 \(|e|\lesssim L\ll s,t\) 强制 \((x,s)=1\)，否则 \(tx=ce(s)\) 不成立。定义 \(\lambda(s)\) 所有乘法角色在非单位延零，
\[
 P_s(tx)=\frac1{s-1}\sum_{\lambda(s)}
          E_s(\lambda)\lambda(tx/c),\qquad
 E_s(\lambda)=\sum_{e\ne0}V(e/L)\bar\lambda(e).
\]
左、右对 \(s|x\) 都严格零；右式不能用于含 \(e=0\) 的未修补版本。由 \(\bar\chi(tx)\) 与 \(Y_\chi\) 的真乘法反演（同 (886′)），每个固定 \(i=(\eta_\xi,\lambda)\) 的**整**块为
\[
 F_i(t)=\frac{E_s(\lambda)}{(s-1)\sqrt{n_w}}\,
    \lambda(c^{-1})\lambda(t)\overline{\chi\eta_\xi}(t)\!
    \sum_{\eta_u}
       \widetilde Y_\chi(\eta_\xi\eta_u)
       (\eta_\xi\eta_u)(-A/p)\overline{\eta_u}(t)
       D_{\chi\eta_\xi\eta_u,\lambda}(B),
 \quad D_{\psi,\lambda}(B)=\sum_x W_1(x/B)\bar\psi(x)\lambda(x).
                                                                        \tag{895′}
\]
此处只省原整幅外模一 \(\chi(s)\) 及一份实模式外有界系数。用 \(W(tx/Z_0)\) 时 \(t/R\) 在真定比紧档，\(x/B\) 有共同有号 Schwartz 帽；例如在 \(t/R\) 作紧支 Fourier（\(W(tx/Z_0)\) 的各阶导数在 \(x/B\) 仍 Schwartz），即得 \(W_1(x/B)\) 和 t 的**外**系数，有公共可积的模式-导数包。原 \(e\) 帽及 \(b_{u,c}(j)\) 的模式同 (862′),(885′)；\(\widetilde Y\) 的实际端门不依 \(s,t,A\)。任意外 s,t 的原有界正权只在已取块范/已作图 Cauchy 时上包，不声称原有号量素可任换整数。不同两端实模式各用本身正范，之后才按可积包合。\(\chi\) 与两地 \(\eta\) 在留存端正好给 c 本原的 \(\psi\)。

固定真实 \(c,s,\chi,\eta_\xi,\lambda\) 后，真实 t 对内和的唯一算术依赖是 \(\bar\eta_u(t)\)。在 \(\sum_{t{\rm\ true}}|F_i(t)|^2\) 先将外各模一角色/有界实系数按实际单位取掉；然后才将**这个完整正平方的 t** 从原素档放至其同档全部 \(u\)-单位整数。每个 \(t(u)\) 仅 \(O(1+R/u)=O(1)\) 个；\(t=u\) 原已排，真进角色零，若放别的 p,s,ξ 孔亦仅在这一步作非负上包。完整乘法 Parseval 给右端 \(\varphi(u)\sum_{\eta_u}|\widetilde Y_\chi(\eta)D_{\chi\eta,\lambda}(B)|^2\)，仍乘 \(|E_s(\lambda)|^2/[(s-1)^2n_w]\)。因 \(\varphi(u)\asymp R\)，比**一个**真 t 的总质量只付常软倍；不逐 η_u 收入同一个 R，也没有把每个素 t 事实上均匀化。

#### 3. 新的长 x 原 \(\psi,\lambda\) 四矩：本原 cs 与 s 主角分开

对每个真 \(c,s\)，\(\lambda\ne1(s)\) 时 \(\bar\psi\lambda\) 全 \(cs\) 本原。Poisson 在该真模给前因 \(B/\sqrt{cs}\) 与真双长度 \(Y=cs/B\asymp Hs\)；其剩余角色为 \(\psi\bar\lambda(n)\)，其余公共 Gauss 模一。实际 \(B>\sqrt{cs}\) 且 \(Y^2\ll cs\)，因为 \(H^2s/c\le A^{-.064335+o(1)}\)。故真实软窗内两非零有号 \(n\) 的乘积同模 \(cs\) 就是字面相等，零频真无；先于四次非负和扩大到全 \(cs\) 角色，在实际非零乘积上只除数重。带两端光滑帽及其可积模式均有 \(\sum_n|\widehat W_1(n/Y)|^2\lesssim Y\)。这给 \((B/\sqrt{cs})^4\varphi(cs)Y^2\lesssim cs B^2\)。

若 \(\lambda=1(s)\)，真实 s 非单位孔是
\(D_\psi(B)-\bar\psi(s)D_\psi(B/s)\)，两份仍使用实际 x 帽的缩放；不得将 \(\psi\lambda\) 当全 cs 本原。主份用 c 本原 Poisson，真 \(c/B\asymp H,\ H^2\ll c\)，四次总 \(\lesssim c B^2\)。次份原长 \(B/s\)，其平方严格小于 c（保守 \(2(.438245-.199815)<.609715\)），故直接谐和正交给 \(\lesssim c(B/s)^2\)。包含与不包含该孔的两份先作四次根三角。综上，加 (875′) 及短 \(E_s\) 的真正四次：
\[
 \sum_{\substack{\psi(c)\ {\rm primitive}\\ \lambda(s)}}|D_{\psi,\lambda}(B)|^4
        \lesssim cs B^2,\qquad
 \sum_{\chi,\eta}|\widetilde Y_\chi(\eta)|^4\lesssim cR^2,\qquad
 \sum_{\lambda(s)} |E_s(\lambda)|^4\lesssim s L^2.                  \tag{896′}
\]
最后一个因 \(L^2\ll s\)，真 e 均非零，短窗有号乘积与整除数；不是取 \(\|E_s\|_\infty=L\) 也不是假设真 e 的随机相。用 \(\psi=\chi\eta\) 同标签 Cauchy，逐真实 \(c,s\)
\[
 \sum_{\chi,\eta,\lambda}|E_s(\lambda)|^2|\widetilde Y_\chi(\eta)|^2
             |D_{\chi\eta,\lambda}(B)|^2
 \lesssim (cR^2\cdot sL^2)^{1/2}(cs B^2)^{1/2}
 \lesssim csBRL.
\]
这里 \(\lambda\) 在第一张矩中独立于 \(\chi,\eta\) 才可分乘；第二张是原 \(\psi\) 与同一个 \(\lambda\) 的联合矩。用于 Y 的不等式成立因其只是原谱系数原位或零，并非一般补偿投影。

#### 4. 整个不同 u 有号块和仍未付的外两标签

在 (895′) 的同一无中心真父，把上述正块范按每个 c 合 \(\sim R\) 个真 s、按真实 \(\varphi(u)\sim R\) 份 t-范、除 \((s-1)^2\)。这时未除 \(n_w\) 的总量为 \(\lesssim c BLR^2\)。原 \(1/[(p-1)n_w]=1/\varphi(c)\asymp1/c\) 及同 c 真 \(\mu_0/(BLR^2)\) 各只一次，原 \(h_c pN^2=c\) 的完整外 c 份额再按原比较合，不需另读素除数。于是连同所有实际 \(\eta_u,\eta'_u\) 的 signed 交，
\[
 \sum_{c,s,t,\chi}^{\rm orig}\sum_{i=(\eta_\xi,\lambda_s)} |F_i(t)|^2
       \lesssim\mu_0\le A^{-.064335+o(1)}.                          \tag{897′}
\]
这里 \(\sum^{\rm orig}\) **已**含原 \(1/(p-1)\) 与同 c \(\mu_0/(BLR^2)\)，\(n_w,(s-1)^2\) 在 \(F_i\) 内，不再外除。每个原 \((c,s,t,\chi)\) 可取真实 \(i\to i'\) 有向图（也可依该外参数与有序实模式），若两向度至多 \(M\)，且每条边合的是两端**完整的** \(\eta_u\times\eta'_u\)，用图上 Cauchy 后费用至多 \(M\) 倍两侧 (897′) 的几何平均；\(M\le A^{.063}\) 得 \(-.001335+o(1)\) 的归一平方账。单边内部 \(\eta_u\) 可有 \(\asymp u\) 个甚至两侧全异，未要求同大素谱。这与 (893′) 的同大素标签、ξ 全相干不同，也不直接将两个在不同正父中切过的有号图作减法。不同 \((\eta_\xi,\lambda_s)\) 的稠密全图仍无估计；(897′) 不是原双除数主项全过。

---

### C.3 · 两个 w 地方的全部异谱与全部整数 x 只分一个外素 λ：整高端的原幅、余低端的乘法大筛和真正加权块图

承同一 (894′) 真实双门正父，\(A\in U_w\) 固定，\(Y_\chi\) 是 (885′) 的原位谱删幅，并非一般二范表；\(\widetilde Y\) 与 \(s,t\) 的算术标签无关。仍保原非零短 \(e\)、真完整 \(s,t,\chi,p,\xi,u\) 及外 \(h_c pN^2=c\)，不可把本稿结论挪入任何先切了内部 \(\eta,\eta'\) 的有号子图。在 (895′) 把每个 \(\lambda(s)\) 内全部 \(\eta_\xi,\eta_u\) 真相干合成一个块 \(G_\lambda(t)=\sum_{\eta_\xi}F_{(\eta_\xi,\lambda)}(t)\)。本稿的每条边**两边均须保这整个 w 谱**。

选定原正 dyad；\(B\) 是不随待完成 \(t,s\) 改变的 \(c/H\) 或其真正共同 dyad 参照。在必须合 c 的步骤，把 \(B(c)/B_0\)、\(t/R,s/R,c/C\) 以及 \(L(c)/L_0\) 一次作原真实光滑实模式分离，取 \(B_0\asymp C/H,\ L_0\asymp R/H\) 的共同参照，下记 B,L。可用 Fourier/Mellin 及共同 Schwartz 包处理符号与零的邻域；例如对 \(W(\alpha x/B_0)\) 在真实 \(\alpha\asymp1\) 处先 Fourier，全部 \(x/B_0\) 导数有同样可积实模包。于是对固定允许的 e 模式，\(E_s(\lambda)=\sum_{0<|e|\lesssim L}V(e/L)\bar\lambda(e)\) **不依 c,t**，且 \(|E_s|\lesssim L\)；模式外依原 \(c,s,t\) 的有界系数只在正平方后上包。若多个帽有关联，则对每个有序两模式用对应完整正范的 Cauchy 并按可积质量合，不能对每个 c 另造任意真实 e 序列、却用下面跨 c 的高集合上界。高低裁剪在已分离的同一模式端作；原整幅由正根范积分。

#### 1. 真大响应的 λ 端**整幅**可去，保两地 w 的任意原交

取 \(\delta=.0025\)，
\[
 \mathcal H_s=\{1_s\}\ \cup\
       \{\lambda(s):|E_s(\lambda)|>L A^{-\delta}\},\qquad
                      |\mathcal H_s|\lesssim A^{16\delta}.            \tag{898′}
\]
对归一后的真模式写阈值，其原可积常数在外恢复。真实 \(L^8>s\)（保守 \(8(.027155)>.200060\)），但不硬说八乘积在每个 s 字面唯一。16 次正交把两非零有号八乘积限制为同一个模 s 类，原整窗每类 \(O(1+L^8/s)\) 个**整数乘积**，每非零积只有除数重，整系数二范 \(\lesssim L^8\)。所以 \(\sum_\lambda|E_s(\lambda)|^{16}\lesssim s L^8(1+L^8/s)\lesssim L^{16}\)，得 (898′)。同时总纳真 \(\lambda_0\)，即使某模式 \(E_s(\lambda_0)\) 很小；普通大筛不误用不同 s 的主角。对不同 s 集合可不同，但同一 s 必不依 c。

实际 \(G_\lambda(t)\) 在 \(\lambda(t)\bar\chi(t)\) 之外是 (895′) 的
\[
 {E_s(\lambda)\lambda(c^{-1})\over(s-1)\sqrt{n_w}}
 \sum_{\eta(w)}\widetilde Y_\chi(\eta)\eta(-A/p)
           D_{\chi\eta,\lambda}(B)\bar\eta(t),\qquad n_w=\varphi(w).
\]
原 t 在 \(w\) 单位；若额外补它的 p,s 孔，仅发生在正范上。**先**对整高振幅 \(\big|\sum_{\lambda\in\mathcal H_s}G_\lambda(t)\big|^2\) Cauchy，付一次 \(m_s=|\mathcal H_s|\)。再固定 \(c,s,\chi,\lambda\)，原真实 \(t\asymp R\ll w\) 在 \(U_w\) 只常数重，整高正平方可放至全群；乘法 Parseval 的 \(n_w\) 与前面的 \(1/n_w\) 精确抵消。此一步不能留一张任意有号的 \(\eta,\eta'\) 掩码。因而固定 \(s,\lambda\) 只需估
\(\sum_{c,\chi,\eta}|\widetilde Y_\chi(\eta)|^2 |D_{\chi\eta,\lambda}(B)|^2\)。

固定该真 \(s,\lambda\)（包括主角）后，在 \(D_{\psi,\lambda}=\sum_x W_1(x/B)\lambda(x)\bar\psi(x)\) 的**原 x 方**做真正跨 c 的本原乘法大筛。输入 \(\lambda(x)W_1(x/B)\) 不依待筛 c，s 主角的 \(s\nmid x\) 孔仍是固定真实系数，零 x 直接不取。将平方写在真整数积 \(m=x_1x_2\ne0\) 上，其带权系数二范 \(\lesssim B^2\)，长度 \(O(B^2 A^{o(1)})\ll C^2\)，其中 \(2(.438245)<2(.609715)\)。原 \(\psi=\chi\eta\) 只全 c 本原，正和放至所有 \(c\asymp C\) 及其全本原角色（每个原有序 \(p,\xi,u\) 分解只除数重），故
\[
 \sum_{c,\psi\ {\rm primitive}(c)}|D_{\psi,\lambda}(B)|^4
          \lesssim (C^2+B^2) B^2\lesssim C^2 B^2,\quad
 \sum_{c,\chi,\eta}|\widetilde Y_\chi(\eta)|^4
          \lesssim C^2 R^2.                                          \tag{899′}
\]
此处没有将 \(B^2>c\) 的可能情形误认为逐 c 整等，亦没有假定 \(\psi\lambda\) 对于 \(\lambda=1\) 时是 \(cs\) 本原。后一式是 (875′) 真实直接矩和 (885′) 只删原谱。两张真矩的同 \(\psi=\chi\eta\) Cauchy 至多 \(C^2 B R\)。

恢复真外标：\(1/[(p-1)n_w]\) 中的 \(n_w\) **已由**上述全 t 群上包抵掉；原完整 c 族平均另除 \(C^{1-o(1)}\)，且 \(\varphi(p)\asymp P\)。对每个 s 的高标签另有实际至多 \(m_s\) 份 (899′)，不是同一次平方 Cauchy；真实 s 有 \(O(R)\) 个。因此原高端的**完整振幅**，含一切大 \(u,\xi\) 的有号交，归一平方
\[
 \begin{split}
 {\cal P}_{\rm hi}
 &\lesssim {\mu_0\over P C B L R^2}\,
         R\, A^{32\delta}\,{L^2\over R^2}\, C^2 B R\\
 &\asymp {H\over P}\, A^{32\delta}
      \le A^{-.007290+o(1)}.                                        \tag{900′}
 \end{split}
\]
其中 \(H/P\le A^{.172660-.259950}=A^{-.087290}\)，\(C=pw,\ \mu_0=H^2R/C,\ L=R/H\) 用的是原关联尺度，绝无第二次应用 c 的平均。这是可在同一 \(\mathcal T^0Y\) 整根范三角中删掉的高端，不只“高端与高端”的一个图；不单独宣称其与旧未付低端的有号混项绝对小。

#### 2. 其余每个 λ 留两个 w 地方和所有 x；跨 s 的同一列

现在每真 \(s\) 只留 \(\lambda\notin\mathcal H_s\)，故都本原模素 s，且 \(|E_s(\lambda)|\le L A^{-\delta}\)。将整个 η 和**真正合回**：
\[
 G_\lambda(t)=
 {E_s(\lambda)\lambda(t/c)\bar\chi(t)\over s-1}
 \sum_{\substack{x\ne0\\(x,c)=1}}
        W_1(x/B)\bar\chi(x)Y_\chi\!\left(\frac{-A}{ptx}\bmod w\right)
           \lambda(x).
                                                                         \tag{901′}
\]
实外系数见首段。固定 \(c,t,\chi\) 的这一**整 x 列完全不随待筛 s 变化**。这是合全 \(\eta\) 的确切逆 Fourier 恒等式，不是将 (885′) 当作每个 h 均有任一 j 级真系数。外 \(\lambda(t/c),\bar\chi(t)\) 只在允许的整正范中取模。跨真实 \(s,\lambda\) 的低端块平方，用本原乘法大筛 \(R^2+B\lesssim B\)（\(2(.200060)<.437055\)）。真 \(s=t\) 或 \(s|c\) 的孔只在已用真实 \(\lambda(t/c)\) 的原平方上取掉，再**在大筛的正系数表**补至一致所有 s；不对非单位定义 \(c^{-1}(s)\)。固定 t，其本来在 w 单位，真实 \(x\mapsto -A/(p t x)\) 每单位类至多 \(O(1+B/w)\lesssim B/w\) 次。留存表是正交删谱或整 \(\chi\) 删除，逐 \(c,\chi\) 有 \(\sum_h|Y_\chi(h)|^2\le\sum_h|X_\chi(h)|^2\lesssim wR\)。最终计原 \(O(R)\) 个 t、原 \(\sum_\chi1\asymp p\)，
\[
 \sum_{c,s,t,\chi}^{\rm orig}
      \sum_{\lambda\notin \mathcal H_s}|G_\lambda(t)|^2
 \lesssim {\mu_0\over p B L R^2}
     {L^2 A^{-2\delta}\over R^2}\,
              B\cdot R\,{B\over w}\cdot p wR
 \asymp {\mu_0 B L\over R^2}A^{-2\delta}
 \asymp A^{-.005000+o(1)}.                                           \tag{902′}
\]
此处 \(\mu_0 B L/R^2\asymp1\) 是同一真实档关联恒等式，不能用各坐标不关联的极值虚造正幂。原 c 份额如 (897′)；(902′) 的单 c 上包甚至不必再读外 p/ξ/u 除数。本估计实际是真 \(\lambda\)-块范，内部 \(w\times w\) 角色完全不等、完全相等与所有整数 x 皆一并保留。

因而任何在每个实际 \(c,s,t,\chi\) 有向的**整 \(\lambda_s\) 块**图，若两向度都不超 \(A^{.0040}\)，则低端的这份有号图用一次真 Schur 相对 \(\lesssim A^{-.001000+o(1)}\)。尺度更一般：若两端分别 \( |E_s(\lambda)|\le L_1,\ |E_s(\lambda')|\le L_2\)，且预给图各度 \(\le M\)，同样的正票给 \(O(M L_1 L_2/L^2)\)；例如典型 \(L_1,L_2\lesssim\sqrt L\) 的层可容 \(M\ll L A^{-\epsilon}\)，但不假所有真实普通 λ 都在这一层。每个完整块内两处 \(\eta_\xi,\eta_u\) 同时完全自由，所以这不仅是 (897′) 的一枚 w 素自由。高端 (900′) 先在整父删幅、再据 (902′) 付低端的整对角及有限度交，不能移动到事后逐 \(\eta,\eta'\) 裁过的任意子图。普通不同 \(\lambda_s\) 的实际宽图仍留有号。

---

### C.4 · 原全三角色商的宽高响应：不问度，先合真外素 t，再按实际导子合十阶真乘积

本稿走 (894′) 的 \(\mathcal T^0Y\) 充分正父。先如 (898′)–(900′) 在整根范扣实际高 \(E_s\) 及真 \(\lambda_0\) 的完整端，余 \(\lambda(s)\) 普通非主；也可对保全 \(\lambda\) 的整父使用本稿。不同于 (902′) 先做整 \(\lambda\) 块图，本稿先**不切任何依 t 的边**。原 p,ξ,u,s,t 各真素、\(\xi,u,s\) 两两不等；\(R\asymp s,u,t,\ w=\xi u,\ C\asymp p w,\ M_0\asymp s w\)。这里 \(M_0\) 专指这三位置合模的真实尺度，不是响应或图度。

#### 1. 为何外 t 在这张新足够正父中真的只见一个三位商

保 (862′),(895′) 整正平方的读序：先按正根范/Minkowski 分离原有界 \(c/C,s/R,t/R,x/B,e/L\) 实帽，\(B\) 用共同 dyad 或 \(B_\star=c/H\) 并在需合 c 时再实分离。每个真模式的 (885′) \(Y\) 行、(898′) 的普通 \(\lambda\) 选择均与待合 t 无关。如原外 \(a(c,s,t)\) 是不可分有界权，**只在尚未展开的整正父**以其有界包络上盖，保原 h_c 的 dyad 标尺；不能对已经依 t 剪出的有号量这么做。以同一常比真素 t 档的共同有界非负帽 \(\Phi(t/R)\) 罩全部允许的 t；可加大固定常数保其下界。外约束只留原 \(t\ne s,u,\ (t,c)=1\)；p 与 ξ 尺度与 t 不交，若原色盒另稀选 t 在此正处扩大。这是原完整度量的**足够正上界**，不是任意 t-变有号权的等式。对固定的有序实模式也可用其预定的共同有界 t 标量乘积，取各自正范后作图 Cauchy；未分离的任意外权不能混入下述固定公共序列。共同模式积分先取真可积包络后合回，不要求同一个坏谱清单对所有人工模式一致。

令顶点 \(i=(\eta_\xi,\eta_u,\lambda_s)\)，角 \(\chi(p)\) 两侧是同一句原 κ 正交，\(\psi=\chi\eta\) 全 c 本原。写系数（无任何 t 算术依赖）
\[
 D_i=\frac{E_s(\lambda)\lambda(c^{-1})\,\widetilde Y_\chi(\eta)
               \eta(-A/p)\,D_{\chi\eta,\lambda}(B)}
               {(s-1)\sqrt{\varphi(w)}} .
\]
原每行 \(\big|\sum_i D_i \lambda(t)\bar\eta(t)\big|^2\)，公共 \(\bar\chi(t)\chi(s)\) 模一且真 \(p\nmid st\)。于同一真实父未截 t 地合全，得每条谱边的实际响应
\[
  P_{s,w}(\Gamma)=
     \sum_{\substack{t\ {\rm prime}\\t\ne s,u}}
          \Phi(t/R)\,\Gamma(t),\qquad
   \Gamma=(\lambda/\lambda')_s\,(\eta'/\eta)_\xi\,(\eta'/\eta)_u
                  \quad\bmod sw.                                    \tag{903′}
\]
\(\Gamma\) 的三个坐标独立定义在相应真素；在 sw 非单位延零。这里物理 t 仍是真素，不换成稠密整数的虚假相消。若 \(i\) 与 \(\Gamma\) 固定，\(i'\) 三处**各自唯一**；反方向同理，且所有端门仍能限制掉某些实际顶点。无须跨不同 \(\chi\) 寻一个角。由 (896′) 真四矩及 \(s\asymp R\),
\[
 \sum_{\chi,i}|D_i|^2\lesssim
 \frac{c s B R L}{(s-1)^2\varphi(w)}
 \lesssim p B L,\qquad\text{逐每个实际 }c,s.                        \tag{904′}
\]
这个逐层结论至关重要；不能以某个只合 c 的二范乘一个跨 \(s,w\) 的平均度。外原 \(\mu_0/[(p-1)B L R^2]\) 与完整 c 的份额不变。若一档 \(|P|\lesssim R A^{-d}\) 且允许商的数目为 \(m_{s,w}\)，先在上述唯一匹配图对真实系数作双向 Schur。该档相对上界为 \(\lesssim \mu_0 A^{-d}\) 乘**真实 s,w 完整盒平均的** \(m_{s,w}\)：每 s 的 \(p B L\) 在合真 p 并归 (904′) 时刚好只花一次，由 \(R/R^2=1/R\) 得原 s 平均。可留原 w 各允许单位 A；A 在端上模一，不进 t 响应。任何与 t 无关的边子集亦有此绝对上界（绝对的是**整 t 合回**后的边值，不是对逐 t 的项取绝对）。

#### 2. 三地方各真导子大小；绝不要求某个模上所有高响应少

设 \(q=\operatorname{cond}(\Gamma)\)，固定三个位置中哪些非主，故 \(q\) 是它们的**精确平方自由乘积**。若 \(q=1\) 仅 \(\Gamma=1\) 一种，(904′) 即给 \(\mu_0\)。否则记其档 \(Q\)。固定 \(q\) 后原有向的真素分解只除数重；未参与 q 的 \(s,\xi,u\) 共有 \(\lesssim M_0/Q\) 个候选。原 \(s,w\) 完整同 dyad 数量为 \(M_0^{1-o(1)}\)，如原正票只给稀子集，在开谱之前已按完整真盒上盖，不除以稀集大小。该 \(\Gamma\) 的本原诱导角 \(\Gamma^*(q)\) 唯一；反向指定 q 位置和本原角，向 sw 加平凡局部角色亦唯一。对每个 \(\Gamma^*\) 写共同真素序列 \(a_t=1_{t\ {\rm prime}}\Phi(t/R)\)。回到 (903′) 的删孔至多去 t=s,u 两个真素；t=ξ,p 已不在此原 t 档，缺某被测素时基角本身还可能把该孔给零。故
\[
  \left|P_{s,w}(\Gamma)-\sum_t a_t\Gamma^*(t)\right|\lesssim 1 .
\]
门槛 \(R A^{-.056}\gg1\)，可据此将任何高档计数上包于同一本原角大值条件，不需在不完整 t 内假等分布，更不引入未证明的素数分布抵消。

任取下表中的正整数 \(k\)。真 \(k\) 个 t 乘积 \(n>0\) 的有权卷积长度 \(\lesssim R^k\)、每非零 n 只有除数级表示，二范平方 \(\lesssim R^k\)。这些系数是**同一**真 t 列，不依 q、\(\chi\) 或 \(\eta\)。对所有 \(q\asymp Q\) 的本原角色作通常乘法大筛（不扩至非本原重复）：
\[
 \sum_{q\sim Q}\sum_{\gamma(q)\ {\rm prim}}
       \left|\sum_t a_t\gamma(t)\right|^{2k}
       \lesssim (Q^2+R^k)\,R^k .
\]
这里可以有 \(R^k>q\)，绝不把乘积同余升成整相等。将真实分拆与未测素数取回，仅对真 \(s,w\) 合后，响应档 \(|P|\asymp R A^{-d}\) 每行平均候选数
\[
 \operatorname{Avg}_{s,w} m_{s,w}(d,q)
       \lesssim \left(\frac{Q}{R^k}+\frac1Q\right) A^{2k d+o(1)}.   \tag{905′}
\]
在允许的原范围 q 若少于所有整数，以上仍是正确的原完整盒非负上界；不是逐 q、逐 w 或对任意事后稀选 q 的条件概率。关键的 \(A^{-d}\) 是 (903′) 当档的**实际归一响应**，不是从平均数里再索一次概率。于是该档任意真实 t-无关子图相对至多 \(\mu_0(Q/R^k+Q^{-1})A^{(2k-1)d+o(1)}\)。

取 \(0\le d\le .056\)（常数倍边界由 \(o(1)\) 记）。保守角 \(R_-=.199815,\ R_+=.200060,\ \Xi_-=.149950,\ \Xi_+=.150050\)；\(Q_\pm\) 表各自导子档指数的代数和。各非平凡导子在 \(d=.056\) 时的最坏**相对平方**如下（其余 \(d\) 更小）：
\[
\begin{array}{c|c|r|r}
q & k & \max(\log_A Q_+-k R_-,-\log_A Q_-) &
          -.064335+\max(\cdot)+(2k-1)\,.056\\\hline
s\xi u&5&-.448905&-.009240\\
su&4&-.399140&-.071475\\
s\xi\text{ 或 }u\xi&3&-.249335&-.033670\\
s\text{ 或 }u&2&-.199570&-.095905\\
\xi&2&-.149950&-.046285 .
\end{array}                                                        \tag{906′}
\]
上表的 \(R_\pm,\Xi_\pm\) 是指数数值；如仅用尺度符号，第三列即 \(\log_A\max(Q_{\rm max}/R_{\rm min}^k,1/Q_{\rm min})\)。全同导子 1 没有 \(M_0/Q\) 的虚增度。合有限导子形与软数个 dyad（幅值从 O(R) 降至阈），得到**所有** \(|P_{s,w}(\Gamma)|\ge R A^{-.056}\) 的实际有号图无须任何度假设，相对 \(\lesssim A^{-.009240+o(1)}\)，可保 .009。它可以含大量原本不同的 \(\lambda,\eta_\xi,\eta_u\)，不是只取三角自配。没有声称该区每个模都必有非平凡角；结论是在真实原父中统一控制所有这样的商及其中任意 t-无关子边。

#### 3. 低响应的真实图大于旧单端度量，但普通满图仍开

低响应处每一真实边都有 \(|P|/R\le A^{-.056}\)。若每个 \(c,s,\chi\) 上给定一个**不依单个 t**的 \(i\to i'\) 图，入出度均 \(\le A^{.118}\)，直接用 (904′) 的图 Schur，再按原真 c,s 归一，低部 \(\lesssim A^{-.064335-.056+.118+o(1)}=A^{-.002335+o(1)}\)；其与所有高响应的交可由 (905′) 的同一绝对谱边上界支付。所以这张**全响应**稀图也可以和完整高响应图在这一父取并，不套在别的已切 t 样本上。更一般可用真实响应权的双向行/列和代替裸双度。若结合 (902′) 在本父先预定的低度整 \(\lambda\) 块，须该块图不依实际单个 t，才可用本稿重付与高响应的交；(902′) 仍须每条自身合全 w 谱，不拿其结果支付任意 w 子图。在通用有界外 t 权/整帽先正放宽的情况下，新父只提供原目标的充分上界。尚缺的是 \(|P|\le R A^{-.056}\) 的一般普通大度交真正的整合有号抵消；不能用这个逐响应小界直接乘所有 \(sw\) 个邻居而称过线。

---

### C.5 · 同一原素数响应中所有非满导子边：整 ξ 相同、而 λ 与 u 两端完全自由；最后只余三地商均非主的小真响应

从 (862′),(863′) 的**未截完整 X 双除数正父**开始，原 \(j(w)^*\)、实际 \(b_{u,c}(j)\) 如 (593′)，真非零短 e，\(\kappa(p)^*\) 整行。之后严格回到 (903′) 同一 \(\mathcal T^0Y\) 未切 t 的正父，不在已剪的任何有号子图倒 Poisson。原公共单位 \(A(w)\) 可取原题的共同整数；下述 Pick 估计要求：固定真实 \(u,s,t,\tau=p\xi\bmod u\) 后，\(A_u\) 不再随 \(p,\xi\) 的其余算术变化（共同定点显然满足）。不对按每个 \(p,\xi\) 任拣不同 \(A_u\) 的族作此新承诺。真实 \(h_c pN^2=c\) 与原素数、dyad 常比、外实权读序同 (903′)；不按事后低密盒除以其自己计数。

#### 1. 为什么在这张新正父上可以对 ξ 作真正的 Haar

固定全部外实模式，含 (895′) 已把 \(W(tx/Z_0)\) 按 \(t/R,x/B_\star\) 分开的情形；记本行实帽 \(W(z/Z')V(e/L)\)，可取 \(Z'=Z_0=cL\)，也可为 \(Z'=tB_\star\) 或 \(t\) 乘共同 x 尺度，均 \(\asymp cL\)。另有相互独立的共同归一实比时按原导数包分离。不改变 \(b_{u,c}\) 的真实 g 表。令 \(\sigma=p\xi\)，\(z=s a+c e=t x\)，实际 \(a\in U_{ct}\)，\(a s=-ce(t)\)。在原 X 全谱、真 \(\chi(p)\) 正 Plancherel下，完整单位 \(A_\xi\) 平均产生
\((\xi{\bf1}_{j/a=j'/a'(\xi)}-1)/(\xi-1)\)。这里仍有同 \(\kappa=j/a(p)\)，因为同一行的 \(z=s a(p)\) 且 \(s\) 单位。负项是同一 \(\kappa\) 中真带 \(u\) 相的整负平方，对**此一侧正上界**可丢。故所需相对上界不超过
\[
 { \mu_0\over B_\star L R^2}\ {\rm Avg}_{c}
 \sum_{s,t\ {\rm true}}{\xi\over \xi-1}\sum_{r\in U_\sigma}|S_r|^2,\qquad
 S_r=\!\!\sum_{\substack{j,e,a:\,a=j/r(\sigma),\,
                  a=-ce/s(t),\ (a,u)=1}}\!
  b_jV(e/L)W((s a+c e)/Z') e_u(-A_u j/(\sigma s a)).
 \tag{907′}
\]
\(1/(p-1)\) 已与原 \(\chi\) sum 精确做完正交，不再收第二个 p。真 \(j(w)^*\)、\(j\ne0\)、\(0<|e|\lesssim L<t\) 排尽另外的单位孔；符号保真实。\(r\) 在 \(\sigma\) 单位，不是先验去掉的某些低加频。分离后的公共模式可由正根 Minkowski 合回。此处不能把各 \(\chi\) 截行后的 \(X\) 当完整 p 正交，故先估全原表。

定真 \(r,j,e,s,t,c\)，在 \(a\bmod ct=\sigma u t\) 按全孔 Poisson (\(\widehat W(y)=\int W(v)e(-y v)dv\))。令 \(K'=sct/Z'\asymp K_0=RH\)，\(\lambda=(rut)^{-1}\bmod\sigma\)，则
\[
 S_r={\sqrt u\over K'}\sum_{j,k\in\mathbb Z,e}
 b_j V(e/L)\widehat W(k/K')\,e(ke/(st))\,
 e_t(-ke/s)\,e_\sigma(\lambda jk)
 {\rm Kl}_u\!\left(\frac{-A_u jk}{\sigma^2st}\right).
 \tag{908′}
\]
事实上 a 的 Fourier 帽是 \((Z'/s)e(ke/(st))\widehat W(k/K')\)。在两端指定的实际类给 \(e_\sigma(kj/(rut))e_t(-ke/s)\)，余 u 完整和为 \(S_u(k/(\sigma t),-A_u j/(\sigma s))\)。当 \(u\nmid k\) 变量代换就是式中 \(\sqrt u\,{\rm Kl}_u\)；当 \(u\mid k\)，第二输入为单位而前为零，原和恰 \(-1\)，故仍与 \(S_u(1,0)\) 同，并非悄悄置零。\(K'L/(st)\asymp1\)，连真实双线性实相 \(e(ke/(st))\) 在 \(k/K_0,e/L\) 及 \(s/R,t/R,c/C\) 上具共同 Schwartz 帽和可积 Fourier 包；原乘积光滑软截外任意阶。固定实模式可写为一份 k 列乘一份非零 e 列，外部只保原逐行有界实系数，不让改变后的 \(b_{u,c}\) 在算术 g 上随 \(p,\xi\) 换窗。符号 \(-e\) 对任意原滑帽可反取并保该帽，不假 e 权偶。\(K'^{-1}\) 与下文共同 \(K_0^{-1}\) 只差一份已保的紧实比。

#### 2. 真实 \(\sigma=p\xi\) 谱单点族：三种单位门、两个零不能混

\(r\mapsto\lambda\) 是整个 \(U_\sigma\) 上置换，故在其正范可扩至所有 \(\lambda(\sigma)\)。取实际平方的 \(\sigma\) 分子，原
\[
       {\sigma u\over K_0^2 B_\star L}\asymp R^{-3}
\]
（\(K_0L=R^2,\ B_\star=c/H\)）；余 \(\sigma^{-1}\sum_\lambda\) 及 \({\rm Avg}_c R^{-2}\sum_{s,t}\) 正是 (745′) 的真实份额而非给每个 \(\sigma\) 再付 \(\xi\) 或 p。固定 u、\(\sigma\) 的原 \(1/(P\Xi)\) 真合模计一次。只在这个没切任何谱边的**正直接和**作以下拆分。

* \(u\mid k\) 且 \(k\ne0\)：令 \(k=u k_1\)。本地归一 Kl 是 \(-1/\sqrt u\)。在完整 \(\lambda\) 上 Parseval，\(n_1=j k_1\ne0\) 的每个真有号乘积只有除数级选择，每个 \(\sigma\) 类容量 \(1+DK_0/(u\sigma)\)。因 \(u\ne t\) 且真实 e 极短，\(\sum_{k_1}|W_1(uk_1/K_0)\sum_e V_e e_t(-uk_1 e/s)|^2\lesssim(K_0/u+t)L\)（允许 \(K_0/u<t\)，所以保 \(+t\)）。该支相对
\[
    \lesssim \frac{\mu_0}{u R^3}\,(1+DK_0/c)\,R(K_0/u+t)L .
\]
字面 \(k=0\) 独算，不能用 n 的除数：相对 \(\lesssim\mu_0 L^2 D R/(u R^3)\)。两项严格小于 \(A^{-.30+o(1)}\)。这些只在整根范按三角处理；不从连续 \(W(0)\) 推离散样本缺失。
* 余 \(u\nmid k\)，在整 \(\lambda(\sigma)\) 的正 Parseval 按物理 \(m=jk(\sigma)\) 分类。这些 m 也含 \(p\mid m\)，不拿零加频与 m=0 混。若 \(\xi\nmid m\)，则真实 \(j,k\) 自动在 \(\xi\) 单位，故逐 m 可移除 j 的 \(\xi\) 门，**之后**在这样的正完整 m 表扩大至全部 m。这才给固定真 u 的 j 列（真 \(e_g(j\bar u)\)，在 \(c/C\) 实分离）不依剩余 \(p,\xi\) 算术，且 \(\sum |b_j|^2\lesssim R\)。内 Kl 的参数仅依 \(\sigma\bmod u,s,t,u,A_u\)。现在就是 (745′) 全表，含 \(\lambda=0\) 与非本原样本的原重数，实际 \(\lambda/\sigma\) 在每个 \(\sigma(u)\) 类的低样本数与 Pick 高弧由 (746′)–(749′) 合 \(p,\xi,s\) 支付。允许的任意分离实帽正是 (745′) 的共同 \(W_1(k/K_0),V_e\)，且真实 \(-A_u\) 仍单位。原三个保守相对平方为 \(-.001535,-.059020,-.026110\)，不是逐 c 的结论。
* 原 \(\xi\mid m\) 时 \(j\) 真 \(\xi\) 单位，故 \(k=\xi k_0\)，\(k_0\ne0\) 因 \(u\nmid k\)。\(K_0/\xi\gg t\)，所以 k 的真二范 \(\lesssim (K_0/\xi+t)L\lesssim K_0L/\xi\)；同 (762′) 的原 \(n_0=j k_0\) 除数重与每个 p 类 \(1+DK_0/(p\xi)\)。余 Kl 仅用 \(|{\rm Kl}_u|\le2\)。相对平方 \(\lesssim\mu_0(1+DK_0/(p\xi))/\xi\le A^{-.003645+o(1)}\)。

所以 (907′) 的**整个 ξ-Haar**在原未截 \(D_tP_sX\) 正父相对平方 \(\lesssim A^{-.001535+o(1)}\)。本桥没有用“原 n 轴小所以任何 η 轴也小”的虚假蕴涵；实际直接用 (908′) 连回该正范，两个新增 u 根、原 j 的 ξ 孔与所有顺序均已计。

#### 3. 回同一留存端和同一真正三角谱；所有 proper quotient 可同时去

回到 (885′) 的真实 \(Y\)。原整个坏/低阶 \(\chi\) 行先在上述正和缩小；不要在 p 正交之前就假其余仍读同 r。对保留 χ 行中的真实余改 \(\Delta=Y-X\)，(883′),(873′) 及 (894′) 的旧中心和两个平均误差分别给原 \(\mathcal T^0\) 根差，其平方 \(\lesssim(1+L)A^{-.06210+o(1)}\lesssim A^{-.03420+o(1)}\)，一致于各实际 \(A\) 的旋转。\(Y\) 与已删目录不依 \(A_\xi,A_u\)。在采用 (898′) 的普通 \(\lambda\) 母时，(900′) 的整个高 \(\lambda\) 端同样对每个共同 \(A\) 旋转一致（该证明在全 w 正 Parseval 中除去 \(A\) 模一相）。同一 Haar 可把它以正根范三角扣回，平方成本 \(-.007290\)。这一过程对分离后的完整 x 实模式也成立：固定独立的 \(W_1(x/B)\) 在 (907′) 取 \(Z'=tB\)，并不以原未切帽有号小控制任意派生子模。于是以 (903′) 的 \(D_i\)，实际
\[
 \sum_{c,s,t,\chi}^{\rm orig}\ \sum_{\eta_\xi}
 \left|\sum_{\eta_u,\lambda\ {\rm kept}}
         D_{(\eta_\xi,\eta_u,\lambda)}\lambda(t)\bar\eta(t)\right|^2
 \lesssim A^{-.001535+o(1)}.                                        \tag{909′}
\]
包含所有内部真 \(u\times\lambda\) 两端自由。给 \(\eta_\xi\)-标签入出度 M 的有向图，若每边均保完整两端内部谱，则同实际块振幅 Schur 只付 M；但本稿主要关心整同位，绝不对任意稀剪内部音称 (909′) 成立。

同一普通端 \(\mathcal T^0Y\) 的 \(A_u\) Haar 由 (893′) 经 (894′) 与一致 (900′) 按同法补回，保守相对 \(\lesssim A^{-.007290+o(1)}\)（若未去 λ 高端，整 u 同位为 \(-.009950\)）。(902′) 的同 \(\lambda\) 正块允许两个 w 谱全自由，已为 \(-.005\)。这三份均是恢复到 (903′) **同一个**真实未切 t 正父的各单坐标同位。

交也要付：固定任两坐标相同后，余 \(\rho=\xi,u,s\) 中的一坐标自由。定其它两个标签与 c,s,χ，补原 t 只在单端**整平方**；其它两 t 角模一。在 \(U_\rho\) 每类有 \(O(1+R/\rho)\lesssim R/\rho\) 个真 t，完整乘法 Parseval 乘 \(\varphi(\rho)\) 正好 \(O(R)\sum_i |D_i|^2\)。此处 \(\rho=s\) 包括仅 λ 自由，\(\rho=\xi\) 的重复 \(R/\xi\) 不遗漏；原真 \(t=s,u\) 孔只在此正步放。由 (904′) 逐 c,s 的 \(pBL\) 得每个双交原相对 \(\lesssim\mu_0\)，三重交是同 i 亦同标尺。如果两已付单标签分别预先指定图度 \(M_1,M_2\)，双交在余标签完整时按原 t 上 \((i_1,i_2)\) 块的双向 Schur 只付 \(M_1M_2\) 后同一自由坐标正范；三图交同 i 小图度取实际乘积。不以任意有号图单调。取三单同位的真正有限容斥后，\(\Gamma\) 在 \(s,\xi,u\) 中至少一坐标主的**整并集**相对 \(\lesssim A^{-.001535+o(1)}\)，可守 .0015。

再依 (903′)–(906′)，在同一已正罩公共素 t 帽的该父，真正三本原 \(\Gamma\) 而 \(|P_{s,w}(\Gamma)|\ge R A^{-.056}\) 的谱边已在整合 t 后逐绝对付；因此可不交地继续去之。本新父的精确通常余项只有
\[
  \Gamma_s\ne1,\quad\Gamma_\xi\ne1,\quad\Gamma_u\ne1,\qquad
  {\rm cond}(\Gamma)=s\xi u,\qquad |P_{s,w}(\Gamma)|< R A^{-.056}.
  \tag{910′}
\]
这是整真实素响应上**所有 proper quotient 都已估**，不是复制 (761′) 的某个有号掩膜，也不是三处均活跃的原主项已经小。外 \(t\) 预定权须如 (903′) 真可共同地先正罩；任何逐 t 自适应边不会自动保 \(P_{s,w}\)。若不用响应阈，仅前三个非主限制同样在完整正块容斥后成立。
