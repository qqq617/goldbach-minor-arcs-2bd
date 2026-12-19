# Goldbach minor arcs: fixed-target Fricke tests and native four-wave estimates (2026-12-19)

Continuation of [the native mixed cusps and upper quotient comparisons](2026-12-19-native-mixed-cusp-and-upper-quotient-comparisons.md). These notes concern the specified fixed $A$ and its original weights. They do not prove the frozen lemma or give a Lean formalization.

- **Three right primes, zero shift:** a joint short cutoff gives an eight-integer representation and bounds selected full-conductor four-wave regions and finite product-class tests. Separately, a distinct mixed-cusp representation keeping all three actual right primes and two actual left primes pays all 31 nonconstant five-sign tests. The 30-test version below supplies the geometric proof for the enlarged-cutoff version. The zero-shift original constant mode is not estimated. Another real first-moment representation keeps six true primes and has a single geometric modulus; its complete low band and specified nonunit channels can be paid, not its general primitive two-wave term.
- **Two right primes:** the enlarged short convolution gives exact physical Möbius cancellations in additional Fricke directions. Only the two stated small-prime-switched directions can remain in this representation; the original direction on the full window is not shown small. A separate complementary-scale result opens one complete right column in every actual cell, and both in the overlap, with estimates on parts of the actual mixed-cusp spectrum. On each of those respective source cells, all seven nonconstant tests in the three genuine signs can be paid while retaining the complete original $e$ weight.
- **First box:** in the confirmed mixed-cusp geometry at fixed actual $e$ and stationary right column, one can impose local signs on genuine exact factor blocks, with independently paid alternate geometries and existing low spectra. This compares complete high outputs and is not a bound on the surviving joint sign branch. A wider cutoff on the original smaller right prime gives exact Möbius zeros for further switch geometries while keeping the larger right prime and original $e$.
- **Parallel scope:** [peer checkpoint](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/b79bade3c6b2d7c5dce1fd74fa6ee2d09508037e) develops the #478 compact outgoing/neutral reductions and separate first-box physical-variance and ordered product projections. Their still-open two-high kernel is not identified with any remaining spectral sum below.

## PQR 的零移真一阶：一个短整积的八个自由槽及满导四波的两处有号估计

固定充分大偶数 \(A\)、\(L=\log(2A)\)。取[真实 31.16 格第二支](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5069-L5082)、[#400 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/400-analytic-inputs-for-the-four-prime-remainder.md)，四左真素 \(X,Y,Z,W\)、右真 \(T_1<T_2<T_3,\ b=T_1T_2T_3,\ Q=be,\ e\sim E\) 的整个原 \(-(\log(YZW))(\log b)\mu(e)D_Q(XYZW)\)。\(D_Q(n)=1_{Q|A-n}-1_{(Q,n)=1}/\phi(Q)\)；用 sevenfree（06:05:58.158599Z）首段的同一 \((x,y,z,w,\pi,\eta,q)\)、物理排序、互素门和全部硬端。写 \(O_*=O_K(A L^{-K})\) 对每个固定 \(K\)。以下**是实际零移的结构化原权**，不对一般事前任给的联合 \(\beta_{T_2,T_3}\) 做右槽换权，也不由强平移二矩插值到零移。用书面 [#417(1),(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)、[#484(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 和 [Lichtman Prop. 5.2](https://arxiv.org/pdf/2309.08522#page=20)，未形式化。[#447](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/447-ordered-integer-slots-with-one-joint-cutoff.md)、[#479–480](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/480-the-entire-remainder-with-free-integer-factors.md) 已有别格/原单右素的联合截法；不当成本篇新一般原理。这次保 31.16 的三个指定且有真序的右槽、无需双左修正；下面在同一剩余上再估其**全导子 \(f=Q\) 也在内**的真实有号四波。

### 1. 真 \(\mu(e)\) 与三个右素的联合短截，必须在四左仍真时付掉同时越界

令 \(\nu=z+w=1-x-y,\ \kappa=q-\nu+.00017,\ K_0=\lfloor A^\kappa\rfloor,\ B_0=\lfloor A^{.0030}\rfloor\)，截点依原格代表固定。\( .002794\le\kappa\le.002874\)。原首量为
\[
 \sum_{\substack{a,d_1,d_2,d_3\ge1\\ a d_1d_2d_3\le K_0}}
       (\mu*\mu)(a)\prod_i\mu(d_i)
 \sum_{\boldsymbol\ell} \prod_{j=1}^4 c_{\ell_j}
 \sum_{\boldsymbol u,\, v,\, \boldsymbol m}
       (\log(YZW))(\log b)\,D_Q(XYZW)+O_* ,                           \tag{1}
\]
其中 \(e=av,\ T_i=d_i m_i,\ (X,Y,Z,W)=(\ell_j u_j)_{j=1}^4\)，八个 \(u_j,v,m_i\) 全是正整数。\((Q,A)=1\)、\(e,T_i,b,n,YZW\) 的真实硬窗、原 \(T_1<T_2<T_3,\ \lfloor A^{63/64}\rfloor<n<A-\lfloor A^{63/64}\rfloor\) 不变。不增加任一对槽的互素假设。\(c_\ell=\mu(\ell)1_{P^+(\ell)\le z_0,\ \omega(\ell)<K_s}, c_1=1,\ z_0=\exp(L/\log^2(2L)), K_s=\lceil C_K'\log(2L)\rceil\)（阶数常数依所求精度取足）。\(\ell_j\le A^{o(1)}\)。四个右长整数的真乘积 \(\ge Q/K_0=A^{\nu-.00017+o(1)}\)，联合短账不是七长稿的 .001337 再加一个 .0030。外正号来自原整支负号与 \(\mu(e)\) 的负替代，不是改变单位参照的符号。

为完整换原 \(e\)，写 \(\mu_B=\mu\,1_{[1,B_0]}, J_B=\mu-\mu_B\)。在 \(e\sim A^\eta\) 用字面恒等式
\[
 \mu(e)+\sum_{a|e,\ a\le B_0}(\mu*\mu)(a)
 = \sum_{\substack{ijk=e\\i,j>B_0}}\mu(i)\mu(j)
   -\sum_{\substack{ijk=e\\i,j\le B_0,\ ij>B_0}}\mu(i)\mu(j).          \tag{2}
\]
因 \(J_B*J_B*1=\mu-2\mu_B+\mu_B*\mu_B*1\)。在第一项取 \(i,jk\)，第二项取 \(ij,k\)（\(E/B_0^2\gg B_0\)）；以较小的真因子为 \(t\)，较大者并入 \(l=b(e/t)\)。因此 \(.0030+o(1)\le\log_A t\le .030853+o(1)\)，不要求 \(t\perp l\)。真实 \(i,j\) 的阈值只作用在其本列或用大小比较分离。\(t\) 至 .018 取 \(U=ZW\) 标 \(Z\)，其后取 \(U=YZ\) 标 \(Y\)，用 PQ originallargeprimecusp（06:26:09.132174Z）(3) 的同一 #417 检验；具体至 .0326 的两行，\(f\ge.000296/.007524\)，\(2f+h-\sigma\le-.106900/-.086170,\ q+1.25f+\sigma/2\le.718260/.726662,\ q+f+1.5\sigma\le.989980/.996409\)。三枚具名右素仍全在 \(l\) 的同一除数表，故 (2) 两整次均付，剩的是 \(-\sum_{a|e,\ a\le B_0}(\mu*\mu)(a)\)。并未预设 \(e=jP\) 而漏掉其余 \(\mu(e)\)。

左仍为四真素。按 threephysicalrough（05:56:34.357726Z）(4),(5) 在三右素依次用 \(M_{B_0}(T_i)=\sum_{d|T_i,d\le B_0}\mu(d)\)。该四行的唯一可变下界是第一行 \(g>U_i\) 使 \(T_i/g<N_X A^{-\delta}\)；现在 \(B_0>N_X^{-1}S_i A^{3\delta}\)，而 \(B_0^3\ll S_i\)，故两个 Vaughan 差项的两真因子皆 \(>B_0\) 仍在原四行。包括 \(S_1<X A^{-\delta}\) 的窄格也可直接这样变换，不在其中仅归零原左边再补一个未经估的自由和。新 \(e\) 权是一张单独除数表；另两槽可各自有前次 \(M_{B_0}\)。真实三个 \(T_i\) 的严格序和 \(b,e,Q\) 端点在首次范之前按整数比较分离，少数重素与幂素的税按 threephysicalrough §2 在原完整中心与命中分别还。

此时还未移动左列。若短整积 \(t=a d_1d_2d_3>K_0\)，在 \(l=v m_1m_2m_3\) 对 #417 再用 \(U=ZW\)、标 \(Z\)。短项、长项内部各自不拆；原 \(av,d_i m_i\) 的窗/原序用有限 Fourier 一范分开，所有标签重至多固定次除数幂。现在 \(f=\nu+\log_A t-q\in[.00017,.00938]+o(1)\)，因为 \(t\le B_0^4\)。故 \(2f+h-\sigma<-.12,\ q+1.25f+\sigma/2<.712,\ q+f+1.5\sigma<.985\)，首端 .00017 严过 .00015。整个超过的真集合已付，余下的联合截点使四个单截 \(B_0\) 自动。这样不需让任意粗左数充当 #417 的标记素。

再将真实四左改为 (1)。共同短乘积的唯一门 \(a d_1d_2d_3\le K_0\) 可在真实整数积上用半整数阈与 #306 §4 的有界对数 Fourier 一范分离，原右表在每个模式成为 \(e\) 一表、\(T_1,T_2,T_3\) 各一表，含原 \((\mu*\mu)(a),\mu(d_i)\)，不枚 \(A^\kappa\) 次。按 sevenfree §1 先换 \(W,Y,Z\) 为 \(A^{.1336}\)-粗数（\(X\) 本即此粗指示）。\(W=gh\) 的差用 \(gY\) 中的真 \(Y\) 及内右 \(T_1\) 的一般整数权，另外两差的真 \(gZ\) 或 \(gY\) 用 Lichtman 原三个整数模；其中最后粗 \(Y\) 与单真 \(g\) 组合的 S–W 与真实端带照旧，右模未要求真素。随后降低四槽粗阈：这里 \(b\) 可能非粗，故用 **#484(1) 的第一行**，而非径直调用要求粗 \(b\) 的 #402(7)。四次在本槽标 \(z_0<p\le A^{.1336}\) 时，三个 \(T_i\) 归作 \(b\) 的一张除数表、\(e\) 仍另列；原跨槽实端在原整数上预先分离。合有限比较的实际对数一范后仍可任意负对数。仅在真粗源上去额外 \((n,A)=1\)（大素交的移位矩/中心调和矩），最后作四次有限容斥与原实肩恢复。余权保 (1) 字面值。

### 2. 同一真实 \(Q\) 的四个非零频段：消除不平衡的两两积别名税

沿 sevenfree(4)–(6) 的顺序在 (1) 的新母作。真实端带先按整数/调和高矩付 \(O_*\)，以相对负对数宽的原独立物理格光滑化；主项取导数对数幂的真紧帽，\(\log(YZW)\) 分到相应槽。每个右/左短记录固定后，\(\Delta=\prod\ell_j,\ L_i\asymp (X,Y,Z,W)_i/\ell_i,\ \mathcal V=\prod L_i=A^{1+o(1)}\)，\((Q,\Delta)>1\) 的行两项皆零。下文相对该行自然量 \(\mathcal V/Q\) 报界。\(f>1,f|Q\) 表乘法字符的精确本原导子，原单位常项已减；\(c=Q/f,\ c_\perp=\prod_{p|Q,\ p\nmid f}p\)。每张实际 Gauss 因子按 \(d_i'|c_\perp,\ g_i=c/d_i'\) 展开，若 \(g_i\nmid h_i\) 或 \((h_i/g_i,f)>1\) 则该项为0。丢 \(c_\perp\) 或假 \(c\perp f\) 都会错。原左物理 Fourier 选**光滑双倍段** \(0<|h_i|\asymp H_i\lesssim Q/L_i\)（软尾允许）；各档权与原帽共同。在每个 \(f\) 可对 \(\chi_f\) 另乘任意 \(|w_{\chi_f}|\le1\)（不许再随每个 \(h_i\) 选）。那么这一整档相对界为
\[
 \lesssim \frac{ f^3\sqrt{\prod_i g_i}\sqrt{\prod_i H_i}}{Q^4}
 \ \le\ \frac{f\sqrt{\prod_i H_i}}{Q^2}.                                \tag{3}
\]
也可合回四套 \(d_i'\)，只有除数软重。相较 sevenfree(7)，即使四张原 Fourier 带高低很不均也没有两个 \(1+fH_iH_j/Q^2\) 的别名税。于是可删全部满足 \(\prod H_i\le Q^4 f^{-2}A^{-.00040}\) 的实际倍档，合全 \(f|Q\) 后仍省 .00020 减软量，既不需某指定两对的积都短，也不需 \(f<Q\)。例如在 \(f=Q\) 时 \((.390,.245,.240,.240)\) 的四波都在原全长内，(3) 的最坏指数 \(1.115/2-.561258=-.003758\)，之前两对必须至少一对长，最优旧上包仍为正。

实证：写 \(h_i=g_i n_i,\ K_i=H_i/g_i\)；没有非零整数的档空。在 #7free(5) 的 \(\chi_f\) 上每张和是 \(\sum_{|n_i|\asymp K_i}\bar\chi_f(n_i)V_i(n_i/K_i)\)，\(V_i\) 的实际固定阶导数只损 \(A^{o(1)}\)（可用原 Gevrey 帽先截至固定对数幂，分正负号）。当 \(K_i>\sqrt f\)，**在已选真实频带上**再作本原 Gauss–Poisson，前因模长 \(K_i/\sqrt f\)，新非零长 \(f/K_i\) 至软尾；零频因非主本原而消。其余不反。若 \(K_i/f\) 超过软量，非零余全可反复分部截；只需 \(f\ge A^{.49990}\) 时本来 \(K_i<f\)，较小 \(f\) 可主张未剪四波的 sevenfree(4) 或按同一真尾处理。各端取短后 \(k_i=\min(K_i,f/K_i)\le\sqrt f\)，每端模长乘 \(\sqrt{K_i/k_i}\)。在每个角色的**绝对值内**可以共轭整个一端连其系数，使配对两和同向；任一对的非零整数积只有 \(\lesssim f\)，每个本原剩余只有软多个表示。用全 \(f\) 角色正交及一次 Cauchy，即
\(\phi(f)^{-1}\sum_{\chi_f}^*|\prod_i ( \sum \bar\chi_f(n_i)V_i)|\lesssim\sqrt{\prod K_i}\)。这一步不把可能与 \(Q\) 共有素的缺位假作独立。乘回
\(\phi(f) f^2\prod g_i/[Q^3\phi(Q)]\lesssim f^3\prod g_i/Q^4\) 得 (3)。对短侧、原物理侧的非软界不得与 (1) 的截断误差互换；只在新未裁物理母上再作裁剪。

### 3. 真自然顶部也可逐 \(f\) 处理：四真分子的乘积落在后选的哪些单位类

这里让 (3) 的任意 \(w_\chi\) **回到原值 1**，不能给 Deligne 和另添任意角色系数。对每张固定 \(Q,f,\boldsymbol g,\Delta\) 和真四带，其中心的 Gauss–Mellin 因子明确为
\[
 K_f(y)=\frac1{\phi(f)}
   \sum_{\chi\bmod f}^{*}\left(\frac{\tau_f(\chi)}{\sqrt f}\right)^4
      \bar\chi(y),\qquad
 y= (A\bar\Delta)\,\frac{\prod_i (h_i/g_i)}{\prod_i d_i'}\pmod f .       \tag{4}
\]
所有分母为 \(f\) 单位；\(\tau_f(\chi)=\sum_x\chi(x)e_f(x)\)，物理傅里叶用 \(\widehat F(t)=\int F(v)e(-tv)\,dv\)，故列和为 \(\chi_f(d_i')\bar\chi_f(h_i/g_i)\tau_f(\chi_f)\)，中心外 \(\bar\chi_f(A\bar\Delta)\)。常数符号 \(\prod\mu(d_i')\) 仍在。\(f=Q\) 时这是同一真实满导子而非仿造的本原标记。对真实奇 \(f\) 及 \(y\) 单位有
\[
                          |K_f(y)|\le 5^{\omega(f)} f^{-1/2}.            \tag{5}
\]
在 \(p\) 上全字符 Mellin 正交将四 Gauss 的逆变换化为 \(p^{-2}\sum_{x_1x_2x_3x_4=y}e_p(x_1+x_2+x_3+x_4)\)，[Deligne 的本原域秩四 Kloosterman 界，Kowalski–Michel–Sawin §1](https://arxiv.org/abs/1511.01636) 给 \(4/\sqrt p\)，补掉主角色只 \(1/[p^2(p-1)]\)。在 \(p^\alpha,\alpha\ge2\) 每个非本原 Gauss 在单位加性频都恰零，故不另补。为免假方免，消去 \(x_4\) 后相为 \(F=x_1+x_2+x_3+y/(x_1x_2x_3)\)。若 \(\alpha=2u\)，后三个上 \(u\) 位正交只留 \(x_1=x_2=x_3=s,\ s^4=y\pmod {p^u}\)，至多四个；乘 \(p^{3u}\)。若 \(\alpha=2u+1\ge3\)，先以最高 \(u\) 位得同样的下 \(u\) 位门，再在每个根上算三个中间位；Hessian 模 \(p\) 为 \(s^{-1}(I+\mathbf1\mathbf1^{\mathsf t})\)，行列式 \(4/s^3\) 非零，故有界为 \(p^{3u}p^{3/2}\)。\(Q\) 与偶 \(A\) 互素，没有 \(p=2\) 的假非退化。CRT 的乘性扭只将每处 \(y\) 换为单位倍，证明 (5)。

设每个实际 \(Q,f,\boldsymbol g,\Delta\) 都允许指定**不同**的 \(M\) 个单位乘积类，可以看整个模数与四个频段；合留这些 \(y\) 的原项可任乘 \(|w_{\mathbf h}|\le1\)，只施在角色和已聚为 (4) 之后。四非零整数 \(n_i=h_i/g_i\) 的有号乘积属于一个长 \(\ll\prod H_i/\prod g_i\) 的整数窗，每一非零乘积只有除数软重。因此每个 (4) 类的原四元组至多 \(\lesssim 1+\prod H_i/(f\prod g_i)\)。连回同一物理前因及 (5)，所选贡献相对
\[
 \lesssim M\,\frac{ f^{5/2}\prod g_i}{Q^4}
        \left(1+\frac{\prod H_i}{f\prod g_i}\right)
 \ \lesssim M \left(f^{-3/2}+\frac {f^{3/2}}{\mathcal V}\right) .       \tag{6}
\]
末用 \(\prod H_i\lesssim Q^4/\mathcal V\) 及各 \(g_i\le Q/f\)，包括四频都到自然顶的档。在 \(f>A^{.49990}\)，\(M\le A^{.15780}\) 时真第二项最紧为 \(.15780+\tfrac32(.561298)-1=-.000253\)，第一项更小。合原所有 \(f,d_i'\) 的软多、\(\boldsymbol\ell\) 的原倒数和、右系数按 \(Q\) 的真实除数重及 \(\sum_{Q}\tau(Q)^C/Q\)，总相对 \(A\) 有同一固定幂省。若与 (3) 的删除合用：先按完整 \(f\) 和完整四带择分 (3) 所付，只有其余带才读 (4) 的目录；不把任意逐 \(h\) 的权搬进反 Poisson 或 \(w_\chi\)。频率零坐标、各精确质数幂支撑与未截低 \(f\) 均仍按 sevenfree(4)–(6) 在 (1) 这份源重新应用。

特别 (6) 推出必要条件：若某真格的未扭最高有号量仍相对其自然量大，在排除 (3) 的区域后，不能由任何 \(A^{.15780}\) 个共同真乘积类负担；若测试点达到此数且仍集中须用新的取消。这不是原余量非零的下界。未选的密集实际 \(y\)、长四非零档和无导子缺损的 \(f=Q\) 仍在；(1) 的八整数不是最终估计，(3),(6) 不等于冻结命题。

---

## 31.16 原未平方大素整列：两个换尖态因完整 Möbius 表严格消失，一种复合内列过关，余两种互换小素的原符号

在 originalfrickeswitch（FS，06:41:33.644731Z）与 originallargeprimecusp（CH，06:26:09.132174Z）的**同一个真实未平方起点**另选一次整系数表。不是在旧 FS 的每个 \(a\le A^{.003}\) 谱形式上添删。记 \(L=\log(2A),\,O_*=O_K(AL^{-K})\) 对各固定 \(K\)；\(p,s,X,Z\) 的命名、两粗槽及 \(n,A-n\) 硬窗同 CH。下面 \(\mathcal S_V\) 总指本稿新表的整双非零频，初始真实一次量为 \(\mathcal S_{XZ}+O_*\)。下文的“态”指同一级用**相同实试验**的一个 \(W_{\delta V}\) 总谱几何，不指数值较低的新起源。

### 1. 坚持原先的小 \(j\)，只移动第二重 Möbius 的截点

由 CH(3) 首行先在原首量去 \(j>J_0=\lfloor A^{.0030}\rfloor\)。这一步只用真实 \(e=j\rho\) 与原四个左素。令 \(B_+=\lfloor A^{.0110}\rfloor\)，在**保 \(j\le J_0\)** 的首量以
\[
  a=jc\le B_+,\quad r\in\mathbb N,\quad e=ar,\qquad -\mu(j)\mu(c)        \tag{1}
\]
换原大素。取 \(U_j=\lfloor B_+/j\rfloor\)，\(U_j^4/\rho\ll A^{.044-\eta+o(1)}/j^3\)。CH(2) 两真余卷的较小因子 \(g>U_j\)，故 \(.0110+o(1)\le\log_A(jg)\le(\eta+.0030)/2+o(1)\le.032353+o(1)\)，仍完整落入 CH(3) 两行，保 \(\rho=cr\) 的原真档和 \((psar,A)=1\)。原去素幂、两左粗化及短筛照 CH；\(a\) 较大仅改变辅助小级人口，并未超出 (3) 真双卷的允许范围。这里**不引用** CH(7) 对旧 \(a\) 立的谱费。可把 (1) 的光滑右窗直接写作原 \(e,\rho=e/j,ps,pse\) 的帽，绝不在 \(r\) 或 \(c\) 留一张独立硬窗。若分析中另分 \(r\) 的倍块，须先以原 \(e\)-倍块分，或把完整分割全合回。右肩按 CH 在真正 \(r\asymp E/a\gg A^{.0506}\) 的整命中和中心支付。左正源与真对数原样。

依 FS(2)–(5) 对任一 \(V|\mathcal B=psXZ\) 换尖；新 \(k=ar'\asymp A^{e'_V}\)，\(e'_V=\eta-(x+z-\log_A V)/2\)，新真模 \((\mathcal B/V)k\)，且 \((A,\mathcal B k)=1\)。在本稿需用的全部非空态，\(T_i'\gg A^{.02548-o(1)}\)；\(a\le A^{.0110}\) 对补轴 (FS3) 只入实际 \(\sum_a\tau(a)^C/a\)，不增幂，\(h|A\) 的延回仍先在各自物理差；小 \(h\) 与 \(a,\delta_i\) 的原共因门收回，而不是换掉未完成的存疑频率。各态现在多一个**真实的**完整系数
\[
 \sum_{\substack{j|k,\ j\le J_0}}\!\!-\mu(j)\,
        W_j(k)\!\!\sum_{\substack{c|(k/j)\\ jc\le B_+}}\mu(c).
                                                                         \tag{2}
\]
\(W_j(k)\) 在固定四大素与左右粗整数后是原实帽在 \(e=\Delta k,\rho=\Delta k/j\) 的值，\(\Delta=\sqrt{XZ/V}\)；其余两帽在 \(Y'/\Delta,W'/\Delta\)。即使 \(\Delta\) 非整数也没有任何 \(c\) 依赖。此式须在补回 \(h> A^{.00010}\)、真实单位及自身 DC、两粗槽之后使用；在一个留有 \(\mu(h)\) 或不完整谱窗的形式上不能把它当作完整除数和。

若 \(V=s\) 或 \(V=pX\)，则各自全窗满足
\[
  .004211\le e'_s\le.007661,\qquad
  .006929\le e'_{pX}\le.010359.                                          \tag{3}
\]
因 \(J_0<k<B_+\)（固定余量能吸收双侧实帽常数和对数扰动），每个实际 \(j|k,\ j\le J_0\) 都有 \(k/j>1\) 且 \(jc\le B_+\) 对 \(c|k/j\) 全部成立。因此 (2) 的内和**逐 \(j,k\) 字面为零**，即使 \(k\) 非方免或 \((j,c)>1\)。并非 \(v\) 无整数、并非把一个条件均值近似为素数分布；在原 Kloosterman 谱上要归还各自端页的 \(O_*\)。这些是同一新母独立的两个非空几何删项。

四个真空 \(1,p,X,Z\) 仍由 \(\eta-u<0\) 得。FS(6) 六个低模在恢复 (2) 后仍有 \(\tau(k)^{O(1)}\) 的真右系数、原 \(Y'\) 的真实 S–W；如果 \(j\) 格另分，只能按 (FS §2) 的少数实帽和 \(jc\le B_+\) 联合在 \(k\) 的除数标签合，不能逐 \(c\) 损软幂。\(V=ps\) 的 FS(8),(9) 原两段也不变：右第三槽或内 \(r_0\) 真为 \(k=ar'\) 而非 \(r'\) 单独，故大表不改变该行尺寸及其内共模处理。这里的三位投影如 FS 可用 \(X,Z,s\) 各自的独立号；下面加强为四位时仅让 \(X,Z\) 两列任意，其余用固定号。

### 2. 第十四个态与最后两张互换小素的几何

对 \(V=sX\)，模为 \(p Z k\)，左为 \(s X Y'W'\)。选 \(U=s\) 为唯一真短素，公共模 \(l=Z,\ r_0=1,\ s_0=pk\)；**先合 \(pk\) 作一张真实复合内列**，不能分别以 \(p,k\) 的长度套同一行。给 \(s_0\) 真 \(p\) 名数有界、(2) 的 \(j,c\) 仅除数重；开该列时不假 \(k\) 方免，也不用 \(s_0\) 是素数。令 \(\nu=\pi-\iota,\ \sigma=\iota+e'_{sX},\ q'=\pi+\eta+(z-\nu)/2,\ \beta=\nu\)。在 [#307(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 的实际两次平方有
\[
 \begin{gathered}
 .051158\le f_*=\nu-z\le.057998,\qquad
 .122516\le h_*=\beta+\sigma+q'-1\le.122596,\\
 \nu+q'\le.865851,\quad 2\beta+\sigma\le.923839,\quad
 2\beta+q'+2\sigma\le1.712893,\quad
 \beta+q'+4\sigma+7/96\le1.975978,\quad 1.5(\beta+\sigma)\le.885446 .     \tag{4}
 \end{gathered}
\]
\(\sigma>1/4\)。真 \(s\) 不带任意符号、有原 \(A\) 单位孔及可分部的低模式；完整模用 \(N/l\sim A^{f_*}\)，混合用最后一项。原 \(Z\) 与 \(p\) 尺度不等，\(k<Z\)；\(p\) 与左 \(X\) 若同值，(5) 的两项本已同零，也可给 \(p,X\) 两池染色（不动 \(s\)）。小两内公因先保 \((s_{0,1}/\delta,s_{0,2}/\delta)=1\)，大公因/同短素、\(j=0\) 的 true/proper 原中心照 [#276](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/276-using-composite-divisors-of-the-right-variable.md) 与 #307 §2，非零按其 (2) 一般合数重数；不向合成 \(pk\) 要求 Hadamard 型素数前提。右 \(Z,p\) 与另外左 \(X\) 可以各带独立有界表，(4) 确给 \(\mathcal S_{sX}=O_*\)。

余 \(V=XZ,pZ\)。在原倍区间尺度有足够实际分离时，**两张有且只有较大一枚小素在短左边的那张**可直接按 [#417 §§2–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 估，不承诺相反那张一定不小。精确地，每 \(K\) 有 \(B_K\)，令 \(\mathscr D_-\) 是事前所选的原 \(p,X\) 尺度格，使 \(X_{\rm sc}/p_{\rm sc}\ge L^{B_K}\)，\(\mathscr D_+\) 类似取倒比 \(p_{\rm sc}/X_{\rm sc}\ge L^{B_K}\)。可取满足的全体倍格；留边处容任固定倍常数；不对格内按原谱参数重排。则
\[
  \mathcal S_{XZ}(\mathscr D_-)=O_*,
            \qquad  \mathcal S_{pZ}(\mathscr D_+)=O_* .                  \tag{5}
\]
前者是原未平方大素首量在这些真实 \(p,X\) 格本身的净估计。它也可在 CH 初始四左真素上一开始用同法，后者用 FS 返回的新两粗槽。于 \(\mathscr D_-\)，\(U=X,l=p,t=s k,\ q'=q=\pi+\eta,\ \sigma=x,\ f=x-\iota\)；于 \(\mathscr D_+\)，\(U=p,l=X,t=s k,\ q'=q+(x-\iota)/2,\ \sigma=\iota,\ f=\iota-x\)。\(k=ar'\) 在后一取向是交换后的真实右因子。给定 \(t\)，与原 \(s\) 的分解只除数重（\(k\ll s\)），另一端 \(Z,Y',W'\) 含全部原单位/标签，在 \(\lambda_{m,l}\) 容许范围。较大的标记小素必须是其真实 S–W 表；\(\mathscr D_-\) 的结论取原 \(X\) 无任意调制，\(\mathscr D_+\) 在 \(X\) 可有任意有界表，\(p\) 无任意调制。

这里不能直接引用 #417(2) 的印刷下界 \(f\ge.00015\)。核其原证明的全端点：\(h=2q'+f-1\in[.122516,.122654]\)，\(\sigma\in[.16605,.17285]\)，\(F=U_{\rm sc}/l_{\rm sc}\ge L^{B_K}\)。依次列出混合、非零真素对角、补全零频、同内素谱、异内素谱的相对幂（符号/实截与 #417 相同）：
\[
\begin{array}{c|rrrrr}
 &1.5(q'+f)-1&2f+h-\sigma&2h-q'&
 3q'+3.25f-1.75-\sigma/2 &\text{式 (4) 的完整上包}\\\hline
 \mathscr D_-&-.157966&-.043338&-.315990&-.148971&-.105575\\
 \mathscr D_+&-.152981&-.036730&-.312725&-.140697&-.097205
\end{array}                                                             \tag{6}
\]
这些是真四素盒与 \(\iota\le x,\iota\ge x\) 分别端点，含 \(f=0\) 处的封闭上界。\(H,F<S A^{-\epsilon}\)，\(U\) 为一枚真标记素，除大公因或同 \(U\) 时不可能另有真左共享素。完整单位方差里 \(j_0=l\delta,\delta\le L^{C_3}\) 的大导子项是 \(N^2 L^{O(1)}(L^{-C_4}+P L^{C_3}/N)\)，\(P=l_{\rm sc}\)；小导子在真未调标记素用 S–W、与 \(A,t\) 的孔按原证。真积与真周期的同 \(U\) 及大 \(\delta\) 是 \(L^{O(1)}(F^{-1}+L^{-C_3})\)，两混合与双中心则在此前整付。逐原精度先定截权及 \(C_3,C_4\)，最后取 \(B_K\) 大于这些固定对数税；不以 \(A^{o(1)}\) 乘 \(F^{-1}\)。其余 #417 §4–5 的 \(|g|\le O(F),\ g\ne0\) 诸倍档含有真标素 \(>F\)；在真二次谱上 \(1\le G\le F\) 时的坏端 \((F/G)^{7/64}\) 已在该文同/异内素上包中，不要求 \(F\gg A^\epsilon\)。对它们可以使用软幂，因为 (6) 有统一幂余。原硬的 \(p,X\) dyad 为两独立单列，故合所选倍格只损固定对数幂。若不愿取随 \(K\) 的阈，仅取任 \(\epsilon>0\) 的固定幂比分离，结论同样成立。中间窄比绝不据此声称取消。

### 3. 同一母在真正最高四处符号上的剩余

全窗内 \(16\) 枚命名几何现在只可能余 \(XZ,pZ\) 两枚，即便不在 \(\mathscr D_\pm\)。取任意 \(\epsilon_p,\epsilon_s\in\{\pm1\}\) 常数、任意两枚单栏号 \(\epsilon_X(X),\epsilon_Z(Z)\)。以 \(\mathcal P=\prod_{\ell=p,s,X,Z}1_{\{w_\ell=\epsilon_\ell\}}\) 记本稿同级同原全部频谱的投影；\(\mathcal S_{pZ}[\epsilon_p\epsilon_X]\) 此处表示乘**原两素标签系数**、非另外的谱投影。逐项展开得
\[
 16\,\mathcal S_{XZ}[\mathcal P]
      =\mathcal S_{XZ}+\mathcal S_{pZ}[\epsilon_p\epsilon_X]+O_*,
 \qquad
 \mathcal S_{XZ}(\mathscr D_+)
      =16\,\mathcal S_{XZ}[\mathcal P](\mathscr D_+)+O_* .                \tag{7}
\]
因为把 \(XZ\) 改为 \(pZ\) 正是多乘 \(W_XW_p\)；其余十四个在需要的 \(X,Z\) 标签符号下仍付，\(s\) 上没改 S–W。在 \(\mathscr D_+\) 最后 \(pZ\) 已由 (5) 同权付。这里的最高四个**当地号**是整个原级所有旧/新/连续上的共同 involution，本式不是只投四素本原 Maaß，亦没有把 CH(7) 的小级预算搬到新的 \(a\le A^{.011}\) 父。原未扭全窗仍可能非零；尤其 \(p\) 与 \(X\) 接近时的两枚真实波及正序分离时的 \(\mathcal S_{XZ}\) 本身仍待估。

---

## I‑56：真 \(e\) 的 \(P\) 与静止右因子各个整包的 Fricke 号，可在同一原首谱同时指定

沿 nativephysicaldualstationary（06:43:49.373677Z，(1890′)–(1898′)）的原未平方 #531(1) 固定偶数、四/五真素模型、实窗、\(\log(n/a_{\rm left})\log(DV)\) 与真 \(e=jP,\ j<A^{.00262+o(1)}\)。下文 \(O_*=O_C(A\log^{-C}(2A))\)。对每一种移动 \(\mathsf K'=D\) 或 \(V\)，静止的 \(\mathsf K\) 既可如上稿为整个 \(M_B(\mathsf K)\) 的合数列（\(B=A^{.00040}\)），**也可保其原真素**：V 单独变是 (1856′)，D 单独变由 (1864′) 用实际真 V 表；只变 \(Y,Z\) 的 (1890′) 证明不需把静止一侧放成整表。以上各自回原都在同一真实 \(e\) 下给 \(\ell^1_e\)，不能把 \(\mathsf K\) 两种父的子谱逐形相交。继续保真 \(C_b=XT,\ C=\delta C_b,\ a|\mathsf K',a\le B,\ r=\mathsf K'/a=hR,\ Q_0=e a h\mathsf K\)。原混尖为该级的 \(W_C\)。只动完整谱的部分 Fricke，沿 PQ originalfrickeswitch（06:41:33.644731Z）§1 的明确换格；本稿原 \(P\) 不换、两列 \(Y',Z'\) 与真移动因素不同，估计不用该文七个短模结论。

### 1. 可选的符号和真实量词

按 (1890′)–(1892′) 先去 \(P|\mathsf K\) 的未切整行，及重复的大左素；谢绝在已切的谱表里援引这个物理重复价。给每个真实 \((e,\mathsf K)\)，除了必列的 \(P\)，可挑任意一组两两互素的**整块** \(L_i|\mathsf K\)，满足
\[
 (L_i,\mathsf K/L_i)=1,\qquad P^-(L_i)>A^{.00270},\qquad L_i\ge A^{.0580}.
                                                                         \tag{1899′}
\]
可按行选或不选，至多五块；一个整素幂可全部纳入，不强迫 \(\mathsf K\) 方免。每个 \(L_i\) 与 \(j,a,h,\delta\) 都互素：前两者是真短因子，\(h|A,(\mathsf K,A)=1\)，\(\delta\) 的素因子都 \(\le z_0\)。在原单位行还与 \(C_b\) 互素，故是整实际级的精确 Atkin–Lehner 因子。给每块及原 \(P\) 预定各自符号 \(\epsilon_H(e,\mathsf K)=\pm1\)，可以在看这行的两个真整数后定，不看 \(h,a,\alpha,\beta\)、谱形式或 \(Y,Z,T\)。对 \(\mathsf K\) 本来真素，可总取 \(L_1=\mathsf K\)：这是同时指定**原两个右素 \(P,\mathsf K\)**，不是改写一个整数的伪素标签。

记 \(\Sigma_{\mathsf K'}(e,\mathsf K)\) 为 (1892′) 对双非零两波、所有 \(a,h,\delta\) 与实际左标签的完整有号 cusp/连续谱，包含真实 \(W_C\)、静止列权和所有原实帽。记 \(m=1+\#\{L_i\}\)（本稿的 \(m\) 仅在下式作位数），\(\Pi\) 为本级 \(W_P,W_{L_i}\) 共本征值等于各指定位的联合投影。平凡中心角色下精确互素的这些算子为交换酉对合。把每个实际级旧空间的表投到指定符号，而不是把 \(W_{L_i}\) 的旧复制误作一个新形式常数。则
\[
 \sum_{e,\mathsf K}\big|\Sigma_{\mathsf K'}(e,\mathsf K)
             -2^m\,\Sigma_{\mathsf K'}(e,\mathsf K;\Pi)\big|=O_* .       \tag{1900′}
\]
两边都能**同步去掉 (1897′) 的整个 hol、Maaß 低域及全连续**；不必拿全 \(+/-\) 的旧估当作任意子符号的界。于是每种移动的 \(2^m\Pi\) 所余高谱（\(m\) 逐真实行取，不可拿出总和）汇总，在真实 \(e\) 的一范中都与 \(F_{\rm prim}(e)\) 差 \(O_*\)。只有此际回原，未主张给原真 \(D,V\) 每一对同时上三处符号，亦非投影后的整高余已小。

### 2. 每个非平凡乘积的真整模回换、负项及原粗行

展开 \(2^m\Pi=\prod_{H=P,L_i}(1+\epsilon_H W_H)\)。固定一非空掩码（可按每行的命名编号，空缺的行记零），\(J=P^u J_K\) 为其中选取的精确因子积，\(u=0,1,\ J_K=\prod_{i\in I}L_i\)。块数有绝对上界。在任一真行
\[
     A^{.0580+o(1)}\le J\le P\mathsf K\le A^{.36269+o(1)} .           \tag{1901′}
\]
当只取 \(P\) 时 \(\log_A P\ge .06245-.00262+o(1)\)。各原相对格带对数幂常数时按 \(o(1)\) 计。已知 \(J\) 与原补级互素，故 \(W_CW_J=W_{CJ}\)。从原每个 \((A\beta,\alpha)\) 的**同一谱试验**回 [Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5) 新尖点。设 \(\Delta=J^{-1/2}\)，
\[
       C'=C J,\quad Q'_0=Q_0/J,\quad m'=Q'_0 v,\quad
       R_{\rm old}=\Delta v\ \text{只用于评价实帽},\quad
       T'_i=T_i/\sqrt J,\quad r'=hv .                                  \tag{1902′}
\]
新 \(v\) 遍**整数**，不要求原 \(R_{\rm old}\) 也是整数；新 \(m'\sqrt{C'}\) 等于旧实伸缩，\(T_i'/m'=T_i/(Q_0R_{\rm old})\)；\(T'_1T'_2/m'^2=T_1T_2/(Q_0R_{\rm old})^2\)。此处不同尖点 \(CJ>1\)，无同尖额外项。真实新几何只有 \((v,C')=1\)，\(v\) 与 \(Q'_0\) 可交。各真实系数 \(\mu(a),\mu(h)\) 与标号暂未剪。

在新行补正、负有限差与自己的两轴，按 (1891′),(1892′) 做，不从旧轴搬价。核是
\[
 S(A\beta\overline{C'},\alpha;m')-c_{m'}(\alpha)c_{m'}(\beta)/\phi(m').
\]
\(\beta=0\) 真差为零；人工 \(\alpha=0,\ \beta\ne0\) 给 \(c_{m'}(A\beta)-c_{m'}(\beta)\)。定真实标签后 \((A,m')\le h(A,v)\)，在真 \(v\) 范围合 \(1/v\) 时 \(\sum_{v\sim V_0}(A,v)/v\ll\tau(A)\)。此处 \(T'_1\ge A^{.0785-o(1)},T'_2\ge A^{.1085-o(1)}\)；每新行负项/非单位零轴预算为 \(T'_1T'_2/m'\) 乘 \(A^{o(1)}\{1/(T'_1T'_2)+(A,m')/T'_2\}\)。注意原标签不在 \(J\) 上二次计费：
\[
        T'_1T'_2\asymp_{\log} A/(\delta C_b J),\qquad
        m'=(e\mathsf K/J)a h v.
\]
故原 \(e\mathsf K C_b\) 的调和权仍恰在各自位置（所选块已由实际 \(\mathsf K,e\) 决定）。\(h\le A^{10^{-6}}\) 的整条补账有真正幂余。将原 Gevrey 双频尾补满时比值 \(T'_i/m'=T_i/(Q_0R_{\rm old})\) 不变，两套真实帽在各自几何上均有任意幂下降。

两实钟整反变得到 \(n'=C_b JY'Z'\)，其中 \(Y'=\delta_1 y'_1,\ Z'=\delta_2 y'_2\)，真实尺度 \(Y_{\rm sc}/\sqrt J,\ Z_{\rm sc}/\sqrt J\)。在人工 \(m'\) 的单位原像上真命中仍要求 \(m'|A-n'\)。延回所有 \(h|A\) 时 \(h>A^\epsilon\) 又有 \(h|n'\)；\(n'\ne A\) 因 \(X|n',\ X\nmid A\)，也由原 \(A-n'\) 窗保证。\(\mathsf K,e\) 的各部分分别从 \(n'\) 和 \(A-n'\) 的除数读回，可有的 \(J|n'\)，而 \(e\mathsf K/J|A-n'\)；小 \(a,v,h,\delta_i\) 与有序标签也仅固定除数幂。中心独按原 \(1/(e\mathsf K C_b a)\) 与大 \(h\) 的倒数付。\(v\) 的新门合成 \((CJ,m')=1\)，立原 \(r'=hv\) 后不再看 \(h\)，故恢复 \((r',A)=1\)。原 \((J,\delta)=1\) 对所许大块自动，不会在 \(Y',Z'\) 上留“略去 \(J\)-素数”的假粗筛。恢复 \(Y',Z'\) 的两个原粗函数时，容斥尾就在真实 \(n',A-n'\) 上取固定阶移位除数矩与 \(\omega_{\le z_0}(n')\) 的 Bonferroni 尾，中心亦取实际单位和调和权；不能逐 \(\delta_i\) 用亚幂吞对数。新模型若 \(J\) 与本来同侧的 \(C_b\) 共真素，原来其实未出现；在放行标记时可先按 \(p^2|n'\) 且 \(p>A^{.1393}\) 的真/参照总量付掉，禁止向随机谱行转移这份省。原 \(P\nmid\mathsf K\) 及各包执照只看 \((e,\mathsf K)\) 或已自动受真实模单位约束。需要 \(U\) 的原 \(A\) 单位孔时，在实际粗源上先对 \(p|A,p>z_0\) 用两移位除数矩恢复；不是说任意 \(\delta_i\)-单项都能恢复。

### 3. 任意行标所在的地方；整级费用而非只列较小模

把全部实际标签写作
\[
 \begin{split}
 U=T Z',\quad s=T,\quad d_0=Z',\qquad m_1=X Y' J,\\
 l=(e/P^u)(\mathsf K/J_K)\,a r',\qquad
 (U m_1,l)\text{ 的核为 }
       1_{l|A-m_1 U}-1_{(m_1U,l)=1}/\phi(l).                          \tag{1903′}
 \end{split}
\]
\(m_1U=n'\) 还原原 \(C_b(Y'\sqrt J)(Z'\sqrt J)=n'\)，原移动槽在 \(\mathsf K'=a r'/\sqrt J\) 的实点评价。给真 \((m_1,l)\) 后，枚举 \(J=P^uJ_K\)、\(e/P^u,\mathsf K/J_K,a,r',X,Y'\) 等有界次除数标签，即可检验一整套**原** \(e=jP,\mathsf K\) 与选包、符号、\(|u(e,\mathsf K)|\le1\) 权；特别 \(P\) 移到 \(m_1\) 时，\(j\) 留在 \(l\)，严禁假设 \(u(jP)\) 乘性分离。它们仅构成 (1883′) 外部允许的联合 \(\lambda_{m_1,l}\)，不看 \(T,Z'\)。跨列的实帽原来是固定数目实幂积的 Gevrey 紧权；在实际倍档对归一对数变量作光滑分离，固定阶导数仍仅 \(L^{O(1)}\)，高于适当 \(L^{C'}\) 的尾由原新物理绝对总量 \(\ll A L^{O(1)}\) 先付；低 Mellin 频于 \(Z'\) 上分部只损对数幂。无须把因 \(J\) 每行不同的裸硬窗视为与 \(U\) 无关。\(T\) 保单素或原两素，此处**不**需要有权任意真素 \(P\) 作 S–W。\(Z'\) 是完整的未扭短粗整数区间，按 (1877′) 前的粗 SW（含额外单位孔）和低实调制即可。\(U\) 所有素因子 \(>z_0\)，标记 \(T\) 为真粗乘积，允许不素。将 \(e\) 除去 \(P\) 导致的模 \(l\) 数目不在 (1903′) 的外 Cauchy 前另收一次；重复标签全为给定 \(m_1,l\) 的除数幂。

具体设 \(\gamma=\log_A J\in[.0580,.36269]+o(1)\)；\(\nu=z+t-\gamma/2,\ q'=q-\gamma/2,\ f=\nu-q'=z+t-q\in[.02740,.02770]\)，标记指数 \(\sigma=t\)；\(H_{\rm eff}=L^{C'}\max(1,A^{\nu+q'-1})\)。在 (1877′)–(1879′) 取**内右列为 1** 的真正完整方差。若原 Poisson 非零窗短于 1，以 \(H_{\rm eff}\) 上包即可，或在有固定余量时直接无非零频；不把 (1883′) 的 \(H\ge1\) 用在负指数上。\(N< A^{.56111}, F_0=N/l_{\rm sc}\ll T A^{-\varepsilon}\)，定每个真平方后的 \(g\) 仍是原的进程类，\(d_0=Z'\)，无需 \(T\) 内两素与 \(g\) 各自互素。四次方相对指数的两项，令 \(h_*=\max(0,\nu+q'-1)\)，是
\[
      4f+2h_* - t,\qquad
      4f+3h_*+2t-2\nu .                                                  \tag{1904′}
\]
在 \((z,t)=(.290,.300)\pm .00005,\ .56240\le q\le.56250\) 的所有端点与 \(.0580\le\gamma\le.36300\)，它们分别至多 \(-.000250,-.106300\)（第二条亦可用宽到 .364 的 \(-.105300\)）。每个在 \(\gamma\) 上是两仿射式之大，端点即可；混合 \(1.5\nu-1\le-.15835\)。\(H_{\rm eff}\ll T A^{-\varepsilon}\)，小共素物理肩先给 \(L^C/F_0+L^C/z_0\)。由原 #417 的首个 Cauchy 与项目书面 [#573(1), m=2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 才归一次量。所有非空换尖项为 \(O_*\)，连任意真 \((e,\mathsf K)\) 行标；有限掩码相加、每行用一枚共轭相，得 (1900′)。

### 4. 这确实是同一未估高谱的一条结论

给每个实际 \(J\)，在原谱展开、尚未反变时，任意 \(W_{J_K}\) 只在 (1893′) 的 \(m_0\) 部旧层作酉变换。无论该部包含素幂或其某真精确新子级，此变换保每个本原表示的旧空间；(1895′),(1896′) 已允许该层两个独立旧复制。若 \(P\) 未在 \(T_b\) 领新导子而此处翻转 \(P\)，(1894′) 的大复制因子须用 \(P C_f\) 取代 \(C_f\)：额外 \(P^{-1/2}\) 比可能新增的 \(P^\theta\) 或 \(P^{1/4}\) 都大。在 \(T_b\) 已保 \(P\) 的情形仅一枚真符号。故 (1897′) 的原低域与全部连续对**每个**换尖项仍付；对完整投影的低域按有限展开另付，未把交换大左素旧基取得的 \(C_f^{-1/2}\) 随意移给其它投影。由此，上稿 (1898′) 两个 \(H_{\mathsf K'}\) 都能用对应的 \(2^m\Pi\) 真高余替换；每个移动中，含所有大左素的全高、即使指定这些右号，仍是实际未估有号首量。

---

## 31.16 真三右素的整零移首量：五个原大素在同一个混尖父只有两个 Walsh 系数未定

固定每个充分大偶数 \(A\)，\(L=\log(2A)\)，\(O_*=O_K(AL^{-K})\)（任意固定 \(K\)）。原首量 \(\mathcal T\) 是[真实 31.16 的第二支](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5069-L5082)：\(b=t_1t_2t_3,\ t_1<t_2<t_3\) 真素，四左 \(X,Y,Z,W\) 也都原真，\(n=XYZW,\ h_0<n<A-h_0,\ h_0=\lfloor A^{63/64}\rfloor\)。保 \((nbe,A)=1\)、真实槽/排序/积窗、\(-(\log(YZW))(\log b)\mu(e)D_{be}(n)\)，其中 \(D_m(n)=1_{m|A-n}-1_{(m,n)=1}/\phi(m)\)。\(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\ w=1-x-y-z,\ q=\pi+\eta,\ \sigma_i=\log_A t_i\in[.166050,.167492]+o(1)\)。与原八整数稿不同：这里**整 \(e\) 但不改三枚右真素，保真 \(Z,W\)，只松两个左槽 \(X,Y\)**。下文涉及完整离散（两号的 Maaß 及同号的 hol）和连续，不作任何本征值窗口剪切，也不对某个形/某个 \(\alpha,\beta\) 取定点上界。用 [#417(1),(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)、[#402(7)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/402-the-balanced-point-as-an-integer-sum.md)、[Lichtman Prop. 5.2/Def. 2.1](https://arxiv.org/pdf/2309.08522#page=20)，以及 [Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5) 和 [Pascadi Prop. E](https://arxiv.org/pdf/2404.04239#page=14)。这是以这些书面输入为前提的解析论证，非形式化证明。

### 1. 给所有 \(e\) 造真正的 Möbius 帽，而非先猜 \(e=jP\)

令 \(B=\lfloor A^{.0098}\rfloor,\ J=\lfloor A^{.0030}\rfloor,\ C=ZW,\ \mathcal B=b C\)。在全原首量中用
\[
 -\mu(e)\quad\leadsto\quad \sum_{\substack{jc|e\\ jc\le B,\ j\le J}}\mu(j)\mu(c),\qquad e=a r,\quad a=jc.                            \tag{1}
\]
误 \(O_*\)。这里 \(j,c\) 有序，任意真实公共素幂不自动禁止。证明：在四左仍为真时用 eightjoint (2) 的恒等式，把 \(-\mu(e)\) 换成 \(\sum_{jc\mid e,\ jc\le B}\mu(j)\mu(c)\)。两差的真实中分子分别来自 \(i,kb\ (i,k>B)\) 或 \(ik,b\ (i,k\le B,ik>B)\)，\(B^3\ll e\)。较小因子在 \([B,\sqrt{2E}]\)，其余与三枚 \(t_i\) 进入同一右外列。保原格时 #417 用 \(ZW\) 标 \(Z\) 至 .018，其后用 \(YZ\) 标 \(Y\) 至 \(\eta/2+o(1)\le.030853+o(1)\)。去掉 \(j>J\) 另以 \(t=j\), \(l=bcr\) 用首行（\(.0030\le\log_Aj\le.0098+o(1)\)）。完整两行可复用 PQ originallargeprimecusp 06:26:09.132174Z (3)：最小 \(f=.000296,.007524\)，最紧末两谱项 \(.718260/.726662,\ .989980/.996409\)。\(jc\le B\) 和物理窗均在实际标签初次用范前按 #306 §4 的整比较分离，不枚 \(J\) 次；重数界为固定除数幂。原真 \((be,A)=1\) 保留。此步从来没有要求 \(e/j\) 真素，亦没有把原 \(\mu(e)\) 赋值搬到别的模。

仅将 \(X,Y\) 变成 \(z_0=\exp(L/\log^2(2L))\) 粗的正整数。\(X\) 的原素指示已等于 \(A^{.1336}\)-粗。\(Y=v_1v_2,\ A^{.1336}<v_1\le v_2\) 的真中段修正用 sevenfree 06:05:58.158599Z (3) 第一行 \(N=v_1 Z,\ M=Xv_2W,\ Q_1=t_2t_3 e,\ Q_2=t_1,\ Q_3=1\)。原真 \(v_1\) 或 \(Z\) 给短列表 S–W，四个严格数 \(-.013896,.992956667,1.859383667,1.748557188\) 仍足；原 \(e\) 表现在是 (1) 的除数权。因 \(b\) **始终**是三真素积，按 #402(7)/#480 §5 在 \(X,Y\) 各一次降粗并去两槽的 \((XY,A)=1\) 粗人口 \(O_*\)。\(Z,W,t_i\) 的原素门和 \(A\) 单位门不动；由原尺度与严格排序，这是五个相异奇素。

在这份整比较才作容斥 \(X=\delta_1 x_1,\ Y=\delta_2 x_2,\ \delta=\delta_1\delta_2\le A^{o(1)}\)，两短系数如 sevenfree(1)。原 \(e\) 及 \(b e,n,YZW\) 等真正实肩先在原物理量分整段/夹紧，每个右肩在固定 \(a,b\) 后是 \(r\asymp E/a\) 的区间，调和边界 \(L^{-C}+a/E\)，正项用 \(m|A-n\ne0\) 的整数人口与两移位的除数高矩，中心用调和矩；\(n\) 两端按 #400 的内档先付。保原五素本身的硬整门。剩紧帽用归一积变量的对数 Fourier 分开（有限个槽，固定阶导数损固定对数幂），涉及真 S–W 的仅在对数精度的物理格/低模式；用任意多阶处理其尾。上述替代只用原整数比较，勿把证明 (1) 所用高实模式留入接下来的模数帽。尤其在主表示里，\(j,c\) **仅有** (1) 的短门、系数、\((ar,A)\) 及 \(e=ar\) 原真物理窗；大素角色的外号只在谱端根据下节加入。

### 2. 完整两频的五真素 Fricke 伙伴，以及一个短于 1 的真左槽

设 \(D=\delta C,\ (a b,D)=1\)。在 \((r,A)=1\) 处原差可延为
\(1_{(m,D)=1}[1_{(x_1,m)=1}1_{x_2=A\overline{Dx_1}(m)}-1_{(x_1 x_2,m)=1}/\phi(m)]\)，\(m=abr\)。用 \(\sum_{h|(r,A)}\mu(h)\) 恢复单位；\(h>A^{.00010}\) 在这张完整物理行先付：命中迫 \(h|n,\ m|A-n\ne0\)，负背景另有同一 \(h|r\) 的实际逆密。余 \(r=h R,\ m=ab h R,\ (R,D)=1\)，不要求 \(R\perp abh\)。按 PQ CH 06:26:09.132174Z (5),(6) 的两个 Poisson，模 \(m\) 上真核 \(S(A\beta\bar D,\alpha;m)-c_m(\alpha)c_m(\beta)/\phi(m)\)，两帽 \(F_i\) 对应长度 \(L_1\asymp X_{\rm sc}/\delta_1,\ L_2\asymp Y_{\rm sc}/\delta_2\)。\(\beta=0\) 整轴零，人工 \(\alpha=0\) 用 \((A,m)\le h(A,R)\) 及真实非零倍数均值 \(\sum_{R\sim H}(A,R)/R\ll\tau(A)\) 付；非零双频中的负项用 \(\sum_{0<|n|\le K}|c_m(n)|\le 2K\tau(m)\)。于是 \(\mathcal T=\mathcal T_C+O_*\)，其中 \(\mathcal T_C\) 是级 \(ah\delta\mathcal B\) 的 \(\infty,1/(abh)\) 两尖点、正核的完整同号/异号双非零谱和。其谱上相邻尖点作用即 \(W_{\delta C}\)。硬的 \(j,c\) 截仍在全外标签，只在归回物理后才有 (4)。

每个命名子积 \(V|\mathcal B\) 定义 \(\mathcal T_V[\gamma]\)：在**同一份两频、同一实 Bessel 试验及同一级**中仅换 \(W_{\delta C}\mapsto W_{\delta V}\)，可再乘各五枚真素独立的单位有界外权之积 \(\gamma\)。省略 \(\gamma\) 即 1。沿 PQ originalfrickeswitch 06:41:33.644731Z (2)，置
\[
  d_V=(\log_A C-\log_A V)/2,\quad \Delta_V=\sqrt{C/V},\quad
  m'=(\mathcal B/V)\,a h v,\quad L_i'=\Delta_V L_i,\quad
  r'=hv,\quad e'=a r',\quad q'=q+d_V,\quad \eta'=\eta-d_V .           \tag{2}
\]
\(\ v\) 遍正整数且 \((m',\delta V)=1\)。试验将原 \(R\) 帽在真 \(\Delta_Vv\) 上取值；没有两个整数网格的双射。\(m'\sqrt{\delta V}=m\sqrt{\delta C}\) 在该实变元成立，故 \(1/(m'\sqrt{\delta V})\) 乘原实前因归为 \(L_1'L_2'/m'^2\)，两帽参数精确为 \(\alpha L_1'/m',\beta L_2'/m'\)。若同尖，截 \(|\alpha|,|\beta|\le A^{.41}\) 后无 \(A\beta=\alpha\ne0\)；两变换都在原频带实尾，恢复误可取任小幂。因此若 \(\eta'<0\) 有固定余量则 \(v<1\)，整伙伴几何真空。

非空时反两频不能照搬两左尺度均长的写法：在全标 \(V=\mathcal B\)，新 \(X'\asymp\Delta_V X_{\rm sc}\) 本身趋零。在每个 \(m'\) 把正双非零核写为**全正命中，减整个 \(\beta=0\) 轴（含双零），再减 \(\alpha=0,\beta\ne0\)**。第一轴在原 \(x_1'\) 整数上严格等于
\[
 \sum_{(x_1',m')=1} F_1(x_1'/L_1')\,
                 (L_2'/m')\widehat F_2(0).                              \tag{3}
\]
真的 \(\#\{0<x_1'\asymp L'_1\}\ll L'_1\) 对任意正尺度成立（小于固定支持的倒数就空）。在 (3) 的每个**真 \(x'_1\)** 上，用其单位参照 \(\phi(m')^{-1}\sum_{(x'_2,m')=1}F_2(x'_2/L'_2)\) 代替 \(L'_2\widehat F_2(0)/m'\)，逐行误 \(\ll L_1'\tau(m') L^{O(1)}/\phi(m')\)，由单位容斥及有界变差。在另一轴 \(c_{m'}(A\beta)\) 上按非零 \(\beta\) 得误 \(\lesssim L_1'(A,m')/m'\)。共同自然量 \(L_1'L_2'/m'\) 下总税只是一份 \((1+h(A,v))/L'_2\)，绝不白付 \(1/(L'_1L'_2)\) 或把有大均值的两份 \(\beta=0\) 拆开取绝。所有 \(V\) 均有 \(\log_A(\Delta_VY_{\rm sc})\ge y-\pi/2\ge .025482\)；初始和换尖处分开用 \(h|A\) 及上述真 gcd 调和均值。五枚大素和 \(a\) 及两 \(\delta_i\) 的原自然逆数总和只有对数幂或在此幂预算下的软损，故两轴修补 \(O(A^{1-.0254+o(1)})\)。

依次在已恢复的完整物理差加回 \(h>A^{.00010}\)（\(h|A, h|n',\ m'|A-n'\ne0,\ n'=V X'Y'\)，中心另还 \(h|r'\)），在 \((m',\delta V)=1\) 合 \(\sum_{h|(r',A)}\mu(h)\)。若 \((m',\delta V)>1\) 且 \(m'\) 已在 \(A\) 单位，则两项真为零。才还完整 \(\delta_1,\delta_2\) 得 \(R_{z_0}(X'),R_{z_0}(Y')\)，尾按原 \(n'\) 的小素因子高矩、及不为零的 \(A-n'\) 的除数矩，中心独立按 \(1/\phi(m')\) 与真实粗尾；非空伙伴 \(V>1,\ (V,A)=1\)。所得每个 \(V\) 上是
\[
 D_{(\mathcal B/V)e'}(V X'Y'),\quad
 e'=jc r',\quad (e'\mathcal B,A)=1,\quad
 j\le J,\quad jc\le B,\quad \mu(j)\mu(c),                              \tag{4}
\]
有原实帽在 \((X'/\Delta_V,Y'/\Delta_V,\Delta_V e')\) 及原五真素、原 \(\gamma\) 的值。特别 \(C(X'/\Delta_V)(Y'/\Delta_V)=V X'Y'\)，且此完整窗及 (4) 对同一 \(j,e'\) **不再看 \(c\)**。这仍是同一未剪谱父的伙伴几何，不把别的源所得有号界相交。

### 3. 在实体的三十二种换尖中支付三十种

以 \(i=\#(\{Z,W\}\cap\mathrm{supp}(V))\) 表示被选入 \(V\) 的两大素数目，\(s\) 表示三个 \(t_a\) 中被选入数目。在任一相应真实五素 dyad：
\[
\begin{array}{c|c|c|l}
 i&s&\# V& \text{整个有号 }\mathcal T_V[\gamma]\\ \hline
 0&0,1,2&7&\text{真空，}\ \eta'\le-.050820+o(1)\\
 1&0&2&\text{真空，}\ \eta'\le-.076066+o(1)\\
 1&1&6&.003166\le\eta'\le.007680,\ \text{物理 Möbius 精确抵消}\\
 1&2&6&.532269\le q'\le.536793,\ \text{Lichtman 两真组}\\
 1&3&2&q'\le.453047,\ \text{普通大筛}\\
 2&1,2,3&7&q'\le.478273,\ \text{普通大筛}\\ \hline
 2&0&1&V=C=ZW,\quad q'=q\quad\text{原伙伴}\\
 0&3&1&V=b=t_1t_2t_3,\quad .590769\le q'\le.590819\quad\text{全大素翻转}
\end{array}                                                            \tag{5}
\]
对 \(i=s=1\)，\(\eta'=\eta-(\log_A L_{\rm other}-\log_A t)/2\)，其中 \(t\) 是所选小素，\(L_{\rm other}\) 是未选大素。真实下端以 \(w_{\max}=.283090,\ t_{\min}=.166050\) 给 .003166，上端以 \(z_{\min}=.275544,\ t_{\max}=.167492\) 给 .007680。故 \(J<e'<B\) 有固定余量，所有 \(j|e', j\le J\) 均有 \(e'/j>1\)。在 (4) 原同一实体标、原真两轴补完之后
\[
          \sum_{c|e'/j,\ jc\le B}\mu(c)=0.                              \tag{6}
\]
这是对整一阶的六种非空伙伴，不是“单独一个谱系数为零”。

\(q'<.5\) 两行由 \(N=Y'_{\rm sc}\) 上的真粗表、\(M\) 上的 \(V X'\) 用普通乘性大筛；\(N\ge A^{.025482-o(1)}\)，\(M\asymp_{\log}A/N\) 也有固定正幂长。给 \(m'\) 或 \(V X'\) 的标签数为除数幂，所含原单列 \(\gamma\) 不落在 \(Y'\) 的粗 S–W 上，\(X'\) 的物理空窗直接为零。原硬积比较照 §2 的实分离，真 \(j,c\) 在 \(e'\) 合成一张除数表。给 \(b_0,f\) 使 \(m'=b_0 f,\ f\) 本原导子，保两表各自 \((\cdot,b_0)=1\)。大 \(f\sim F\) 费用相对 \(A\) 为 \(L^{O(1)}\phi(b_0)^{-1}(F^{-1}+N^{-1/2}+M^{-1/2}+F/\sqrt{A})\)；先在真项移位矩和中心谐矩去额外大除数权至对数幂。小导子在原 \(Y'\) 上用粗 S–W（给对数小测试模先有限容斥和 \(\sum_{d|b_0}\mu(d)\) 再数真整进程；精度可在真粗指示的未分布整数尾上任取，\(z_0^{O(\log L)}=A^{o(1)}\)）。故整行 \(O_*\)。

\(i=1,\ s=2\) 设未选大素为 \(L_0\)、未选小素为 \(t_k\)，任取一枚已选小素 \(t_a\)，记 \(u=(\log_A L_0-\pi+\sigma_k)/2\)。在 (4) 真实短列 \(N=t_a X'\)，另一列为另一已选小素、已选大素与 \(Y'\) 乘积；右模 \(Q_1=L_0,\ Q_2=t_k,\ Q_3=e'\)。以 \(\xi=\sigma_a+x+u,\ E'=\eta-u\)，Lichtman Prop. 5.2 的四个指数（第二式比 1，第三、四式比 2）为
\[
 \sup(\log_A L_0-\xi,\quad
         2\xi+\sigma_k+2E',\quad
         \xi+q'+4\sigma_k+E'+7/32,\quad
         \xi+q'+4\sigma_k+E'+(7/16)(\xi+E'-\sigma_k))
 \le(-.023822,\ .958104,\ 1.820807,\ 1.701726).                        \tag{7}
\]
这里逐项取上包；仅用真实盒的 32 个角及 \(\sigma_a,\sigma_k\in[.166050,.167492]\) 即可，从未要求两枚同值。粗 \(X'\) 长 \(\ge A^{.137089-o(1)}\)，在 \(t_a\) 固住（可带任意自身号）后给 S–W；遇 \(t_a|dq\) 正、负单位项同零。整 \(t_a X'\) 各值只有常数多个命名 \(t_a\)（皆大真素），粗支持过原文 \(\mathsf x^{1/(\log\log\mathsf x)^3}\)。大测试模由每个真 \(n\) 的常数重与一类整数人口；小测试模用如上粗容斥、真实各区间。故 (7) 对保留的五份独立素权均成立，包括真实 \(e'\) 的 (4) 表、原左右各正负比较及 \(\log(YZW)\) 的可分实权。不能让 \(\gamma\) 后选当前 \(X'\) 值。

### 4. 真正取得的固定 \(A\) 有号结论

五素在级中恰一次，彼此不交且与 \(ah\delta\) 互素。\(W_{t_1},W_{t_2},W_{t_3},W_Z,W_W\) 是同一级上的可交换酉对合；旧层取其真实矩阵，连续在固定谱参数的尖点空间用原酉归一，不把它们简作新形式的点态号。设 \(w_\ell\) 为共同本征值。对五个角色中**任选四个** \(I\)，每个给定号 \(\epsilon_\ell=\epsilon_\ell(\ell)\) 只依该枚真素，可为指定 \(A\) 后选。则
\[
              \mathcal T=16\,\mathcal T_C[\,w_\ell=\epsilon_\ell
                                  \ (\ell\in I)\,]+O_* .                \tag{8}
\]
给全部五号时，写 \(\epsilon_*=\prod_{\ell|\mathcal B}\epsilon_\ell(\ell)\)，则
\[
       32\,\mathcal T_C[\,w_\ell=\epsilon_\ell\ \text{五位全吻合}\,]
           =\mathcal T_C+\mathcal T_b[\epsilon_*]+O_* .                  \tag{9}
\]
展开 \(2\,1_{\{w_\ell=\epsilon_\ell\}}=1+\epsilon_\ell w_\ell\)，任意被翻转子集 \(E_0\) 将 \(\mathcal T_C\) 送至 \(\mathcal T_{C\triangle E_0}\)（对称差按素集合记）；除空与全五素以外，其余 **30** 个带给定单列号的原换尖首量都已由 (5) 付。特别对固定常号，这给原完整谱中的同全五位乘积号的任两配置之差 \(O_*\)。不能把 (9) 当作两个未知首量相等；\(\mathcal T_C,\mathcal T_b\) 分别仍有原密集有号项，亦非对手头别的部分谱或另一正父逐形投影。未证明冻结命题。

---

## 31.16 固定真三右素：同一整首量在五处所有非平凡 Fricke–Walsh 测试上的消去

固定任意充分大偶数 \(A\)，沿 fivefrickewalsh exact 06:51:55.254028Z（下称 FW）中的原 31.16 第二支、全部硬门、\(b=t_1t_2t_3,\ C=ZW,\ \mathcal B=bC\) 及 \(O_*=O_K(A\log^{-K}(2A))\)。原标量为 \(\mathcal T\)，没有平均 \(A\)、也没有平移目标。此处先在真正原算术表扩大短 Möbius 帽，随后才建完整谱父 \(\mathcal U\)。**本父五个原大素的 31 个非平凡符号系数全为 \(O_*\)**，包括原来开着的全五素翻转。它们是同一实际初始一阶量的有号测试，不是逐 Maaß/hol/连续分支的绝对界；常模式（未扭首量）仍开。论证以 FW 明列的 #417(1),(2)、#402(7)、Lichtman 5.2 等书面输入为前提。

### 1. 先在四枚真左素处增加短帽，不能直接把大帽代进旧恒等式

令 \(E\asymp A^\eta,\ \eta\in[.061686,.061706]\)，\(B_0=\lfloor A^{.0098}\rfloor,\ B_+=\lfloor A^{.0400}\rfloor,\ J=\lfloor A^{.0030}\rfloor\)。完整 \(-\mu(e)\) 在原未裁首量中仍可替为
\[
  w_+(e)=\sum_{\substack{j c r=e\\j\le J,\ jc\le B_+}}\mu(j)\mu(c) .       \tag{1}
\]
证明是两次不同的真实比较。先取 FW §1 已证 \(B_0\) 并保 \(j\le J\)。再在真左四素均未改变时，加入 \(B_0<a=jc\le B_+\)，其整行权为真实
\[
   \xi(a)=\sum_{j|a,\ j\le J}\mu(j)\mu(a/j),\qquad r=e/a,\quad
   A^{.0098+o(1)}\le t=\min(a,r)\le A^{.030853+o(1)} .                \tag{2}
\]
下端对 \(r\) 用 \(\eta_{\min}-.0400=.021686\)；上端用 \(\sqrt{2E}\)。若 \(t=a\) 则 \(\xi\) 在真短列，若 \(t=r\) 则它在 \(l=ba\) 的长列；分别把另一因子携原三个右素并成 \(l\)，整数标签至多原除数幂。原 \(e\) 位的范围与 \(a\le r\) 或 \(r<a\) 且 \(B_0<a\le B_+\) 都是在原整数上的比较，照 #306 §4 分离，不枚举 \(a,j\)。#417(2) 用 \(ZW\) 标真 \(Z\) 到 \(\log_A t=.018\)，再用 \(YZ\) 标真 \(Y\) 到 .030853，完全落在 FW §1 的同两行数值内。两行允许真 \(t,l\) 共因；不去原 \((nbe,A)=1\)。故这**整份增加**为 \(O_*\)。未用 \(B_+^3\ll E\)（它是假的），也未给原 \(\mu(e)\) 预设大素因子。其后同 FW §1 仅把 \(X,Y\) 改为粗真整列；\(w_+\) 是除数有界的原 \(e\) 表，不污染短列 S–W。

### 2. 新级与真复原，及原未能消掉的第 31 个系数

用 (1) 原模作 FW §§1–2 的两次非零频 Poisson 和实际 Kıral–Young 混尖构造。\(a=jc,\ h|A,\ \delta=\delta_1\delta_2\) 同前，真实级 \(ah\delta\mathcal B\)。记 \(\mathcal U_V\) 为在这一个新双频父切换 \(W_{\delta C}\mapsto W_{\delta V}\) 的完整有号首量。原 \(\mathcal T=\mathcal U_C+O_*\)。转移中允许 \(a\) 达 \(B_+\)：原肩的真 \(r\asymp E/a\gg A^{.021686+o(1)}\)，故肩误 \(a/E\) 有固定幂余；约数 \(a,j\) 的重数在同一整数 \(e\) 上为除数幂。每个新非空几何仍在同一实际 \(m'=(\mathcal B/V)ahv,\ (m',\delta V)=1\) 上，若 \(v\) 无正整数就是空；不能为了还 \(h\) 先丢这个真门。FW (3) 把 \(\beta=0\) 连同双零以同一真 \(x'_1\) 的单位圆恢复，因此即 \(X'_{\rm sc}<1\) 亦不增 \(1/(X'_{\rm sc}Y'_{\rm sc})\)。另一轴用真实 \(\sum_{v\sim H}(A,v)/v\ll\tau(A)\)，与 \(h|A\)；每个非空档 \(H\gg1\)。总轴误仍只带 \(\sum_{j,c}1/(jc)\) 的软重和 \((1+h)/Y'_{\rm sc}\)，\(Y'_{\rm sc}\ge A^{.025482-o(1)}\)。大 \(h\) 在恢复的真物理差付，命中 \(h|n',\,m'|A-n'\ne0\)；负端另用 \(h|r'\)。原窗 \(A^{63/64}<n'<A-A^{63/64}\) 保持。按实际 \(n',A-n'\) 的因子重数处理短粗尾，绝无 \(B_+\) 个独立原模。

因此原 \(V\) 各实项在 \(\Delta=\sqrt{C/V},\ e'=jcr'\)，\(\log_Ae'=\eta'=\eta-(\log_A C-\log_A V)/2+o(1)\) 处恢复为 FW(4)，唯一变化 \(jc\le B_+\)。两原实尺度送料、两轴、\(\delta\) 与 \(h\) 全部还原后，同一 \(e',j\) 的两钟和实际单位参照**都不看 \(c\)**。FW(5) 原 30 个非原非全翻状态全部支付：空的九项仍空，六个 \(\eta'\in[.003166,.007680]+o(1)\) 的全 \(c\) 和仍零，另十五项的常规大筛/Lichtman 用同一 \(e'\) 除数权，它们不要求 \(a\le B_0\)。每次可乘五个大素各自的任意有界一变量外权。

剩下全翻 \(V=b\)。记 \(\nu=z+w=1-x-y\)，\(\pi=\log_A b+o(1)\)。在同一实际五素上
\[
 \log_A e'=\eta+(\pi-\nu)/2+o(1)\in[.032155,.032205]+o(1).
                                                                         \tag{3}
\]
故 \(J<e'<B_+\) 有固定幂裕量；对每 \(j|e', j\le J\)，\(e'/j>1\)，且它的每个除数 \(c\) 自动满足 \(jc\le B_+\)。恢复完整物理后，正命中和它自己的负参照各有
\[
                       \sum_{c|e'/j}\mu(c)=0.                           \tag{4}
\]
这在原 \(q'\simeq .5908\) 的真右模上发生，不用把它硬放进任何“半平方根”估计。零的是完整修正后的物理比较，单独留下的光谱主核只断言 \(O_*\)。不是把 \(B_0\) 旧父的第 31 项宣称已经支付。

### 3. 整个测试空间与不能推出的结论

取五个真实大素的任意预给号 \(\epsilon_\ell(\ell)=\pm1\)，每一号可依 \(A\) 与自己的真素，不能依另外的真素/形/频。对任意固定五元符号函数 \(F:\{\pm1\}^5\to\mathbb C\)，记 \(\overline F=2^{-5}\sum_x F(x)\)。在共同可交换的 Fricke 对合的真实联合谱空间（旧层矩阵、连续尖点空间均保）有
\[
 \mathcal U_C\!\left[F((\epsilon_\ell(\ell)w_\ell)_\ell)\right]
       =\overline F\,\mathcal T+O_{*,F},\qquad
                 |O_{*,F}|\ll_K A L^{-K}\|F\|_\infty .                  \tag{5}
\]
确实每非空 Walsh 单项把 \(\mathcal U_C\) 带往 \(V\ne C\) 并乘对应一变量外权之积，已在本父 (2)–(4) 全付；\(\sum_{S\ne\varnothing}|\hat F(S)|\le\sqrt{31}\|F\|_\infty\)。特别
\[
     \mathcal T=32\,\mathcal U_C[\,w_\ell=\epsilon_\ell(\ell)
                         \text{ 对全部五枚真素}\,]+O_* .               \tag{6}
\]
这既是全部 31 个非平凡测试的真实有号消去，也是所有预给五号格的相对等权律。不能由它得 \(\mathcal T=O_*\)：32 格各含相同的非零质量即满足 (5)。在原状态 \(V=C\) 中实际 \(e\asymp A^{.061696}>B_+\)，素 \(e\) 的 \(w_+(e)=1\) 并非局部零。若单纯再将短帽扩到全 \(e\)，新增 (2) 有 \(a=e,r=1\)，无 #417 所需短模余量。此例仅定位该办法的障碍，不是原 \(\mathcal T\) 的下界，亦不把一个中央低谱与另一父交。

---

## I‑56：原小右素的长 Möbius 截、同一混尖的十六/三十二个实际几何；两大槽的互换

固定 #531(1) 一张原整数格、原充分大偶数 \(A\)，沿 nativephysicaldualstationary (1890′) 与 stationarysigns (1900′) 的指定左槽、\(\log(n/a_{\rm left})\log(DV)\)、真实位置和单位条件。小右素 \(D\)、大右素 \(V\) 的代表为 \(d\in(.199815,.20006),\ v=\pi-d\)，**这次始终保真 \(V\)、真 \(e=jP\) 和其原 \(\mu(e)=-\mu(j)\)**。\(C_b=XT,\ T\) 为一枚真素，或为原两枚 \(T_1T_2\)，不另将 \(T\) 看作可任意拆的整数。\(P\) 指数为 \(\eta-\log_A j,\ 0\le\log_A j\le.00262+o(1)\)。写 \(L=\log(2A), O_*=O_K(AL^{-K})\) 对每个固定 \(K\)。用 #531 原输入、(1883′) 所列书面 #573(1), \(m=2\)，及 [Lichtman Prop. 5.2/Def. 2.1](https://arxiv.org/pdf/2309.08522#page=20)、[Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5)。不是更换另一条研究线路已经裁过的原右素标签。

### 1. 在真 \(D\) 的**整个原首量内**，把截推过 \(\sqrt D\)

实际取 \(B=\lfloor A^{.1900}\rfloor\)，\(M_B(D)=\sum_{a|D,\,a\le B}\mu(a)\)。则
\[
 \sum_{e=jP}\big|\mathcal T_{\mathrm{true}}(e)
       -\mathcal T_{X,T,V\ {\rm true};\ Y,Z\ {\rm rough};\,D:M_B}(e)\big|=O_* . \tag{1905′}
\]
关键不是将 (1897′) 的小辅助级公式平移到较宽表。先在全部四/五左真素上，沿 (1863′),(1864′) 的同一个**小**选因子门 \(U_0=\lfloor A^{.00040}\rfloor\)，不是用 \(B\) 来挑 \(g\)。付掉某 \(\ell^a>U_0,\ a\ge2,\ \ell^a|D\) 的项，仍是在真 \(A-n\) 的大素幂和真实参照的倒数上，一份固定除数幂包足够，适用于 \(M_B(D)\)。有 \(U_0<g\le A^{.10100}\) 真素时取最小一枚。否则至多一枚大素 \(p>A^{.10100}\)，余整小部 \(m\) 的每个整素幂都至多 \(U_0\)。若 \(m>U_0\)，仍取首次超 \(U_0\) 的整素幂前缀，\(U_0<g\le U_0^2\)。若 \(m\le U_0\)，则唯一大素必有 \(p=D/m\gg A^{.199415-o(1)}>B\)，而 \(m<B\)：因此 \(M_B(D)=\sum_{a|m}\mu(a)=1_{\{m=1\}}\)，正好是原素指示。没有大素则 \(m=D>U_0\)。

两有标支仍是 \(D=g h,\ (g,h)=1\)，完整权现在是 \(\sum_{a_1|g,a_2|h,\ a_1a_2\le B}\mu(a_1)\mu(a_2)\)。新的上限只在两个真正除数间作一次 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的整比较分离，不枚 \(B\) 次；(1864′) 七行的 \(g\) 范围、右内真素要求、真实未调 S–W 左槽全部不动。故先只换 \(D\)，允许预乘原单表 \(u(e)\)。随后按 (1890′) 只换 \(Y,Z\)：两素修正时 \(D:M_B\) 仍是一张整内右除数表，不分 \(a\) 后逐个使用方差。原右肩 \(a/D_{\rm sc}\ll A^{-.00981}\) 仍有幂隙，原 \(e,\ D,V,DV,eDV\) 与左硬端均先在真物理上作对数精度的肩；打开 \(D=ar\) 时各实帽只看 \(ar\) 等原变量，不留独立于 \(D\) 的 \(a\) 或 \(r\) 附帽。原左真实粗 \(R_{z_0}\)、两钟容斥 \(\delta_i\)、\(r=hR,\ h|A\) 及轴/真负端同 (1890′)–(1892′)。尤其 (1905′) 仍是原 \(e\) 的一范；下文全取向合并只称原有号 \(\mu(e)\) 或可分的 \(j,P\) 单列测试。

### 2. 同一个未裁谱上全换真大素；哪些新整窗真空、哪些有整数但完全抵消

令 \(\mathcal B=P V C_b\) 的真大素全部互异（原左右相撞时真差零；左重及右重用真实大平方），有四或五位。在初始 \(D=ar\) 的展开中须先去 \(P|a\)：真非零 \(A-n\) 多一份 \(P^2\)，参照也有同一 \(P^{-2}\) 和；\(V>a\)。\(a\) 若含原 \(X\) 或 \(T\) 的一素，其行原互素差直接为零。于是 \(M_s=j a h\delta\) 与 \(\mathcal B\) 互素，\(\delta=\delta_1\delta_2\)，各大素在实际级 \(M_s\mathcal B\) 恰一次。令 \(\mathcal S_H[\gamma]\), \(H|\mathcal B\)，为原谱 \(W_{\delta C_b}\) 仅换作 \(W_{\delta H}\)，同一真实两次 Poisson 双非零频、同一实 Bessel 试验，连 hol/Maaß（各号实际有的谱）与连续；\(\gamma\) 可为分别给各大素的单列表之积。单位、\(a,h,\delta_i\) 仍作原完整外合。原有号首量 \(\mathcal T=\mathcal S_{C_b}+O_*\)。为简明省去单位有界矩阵前的独立标量号。

设 \(\Delta=\sqrt{C_b/H}\)。依 (1902′)、PQ originalfrickeswitch §1 的真实混尖模数，恢复整数 \(u\) 上的新模 \((\mathcal B/H) j a h u,\ (u,\delta H)=1\)，原 \(R\) 帽在 \(\Delta u\) 上评价，不假设 \(\Delta u\) 取整。两左帽长皆乘 \(\Delta\)，前系数恰是原归一所需的 \(T'_1 T'_2/(m')^2\)。补自身两轴/参照，延回 \(h|A\) 和两个原粗筛后，本取向是对
\[
 k=a h u,\quad Y'_{{\rm sc}}\asymp_{\log}\Delta Y_{\rm sc},\quad
 Z'_{{\rm sc}}\asymp_{\log}\Delta Z_{\rm sc},\quad
 k_{\rm sc}\asymp_{\log}D_{\rm sc}/\Delta,\qquad
 D_{(\mathcal B/H) j k}(H Y' Z')\, M_B(k) .                         \tag{1906′}
\]
这里 \(Y',Z'\) 是两个实际 \(z_0\)-粗正整数；原实权在 \((Y'/\Delta,Z'/\Delta,\Delta k)\) 及原其余大素、\(e=jP\) 的值，故 \(C_b(Y'/\Delta)(Z'/\Delta)=H Y'Z'\)。固定这些标签和 \(k\)，物理权再不看 \(a|k\)。在同尖 \(H=1,\delta=1\) 情形，原频帽 \(|\alpha|\lesssim A^{.303},\,|\beta|\lesssim A^{.274}\) 中 \(A\beta=\pm\alpha\ne0\) 不可能，尾用原 Gevrey 估计。

归还细节不可省：(i) 每个真有整数的 \(u\)-倍段以 \(\sum (A,u)/u\ll\tau(A)L^{O(1)}\) 独付人工零轴；所有取向下 \(\log_A Y'_{\rm sc}\ge .07860,\ \log_A Z'_{\rm sc}\ge.10860\) 至 \(o(1)\)，不靠 \(\Delta u\) 的整性；\(a\) 仅进入调和列，若 \(a h\) 比 \(k\) 大至于无正 \(u\) 则直接空。非零双频负项付各自的两 Ramanujan 非零和。(ii) 截出的 \(h>A^{.000001}\) 回真实 \(h|H Y'Z'\)、\((\mathcal B/H)jk|A-HY'Z'\ne0\) 与中心的 \(h|hu\) 倒数；\(H>1\) 是 \(A\) 的单位，\(H=1\) 则新整数窗本空。(iii) 原禁止的大素与 \(a\) 相撞，在新左侧的仍使真、负均零；移到右侧就要用实际 \(\rho^2|A-HY'Z'\) 及参照的倒数平方，所有 \(\rho\gg A^{.0598}\)。原不同大素之间的分离如在新几何中不自动，则两左/两右各以本端大平方另付。因而可恢复完整 \(a|k\) 的表，不能仅删掉 \(P|a\) 后直接写 \(M_B(k)\)。小 \(\delta\) 仍在左部，\((m',\delta)=1\) 是单位差的自动条件；只在整差上再还两真粗函数。原肩至少有已述幂隙，换尖后只在整数模列与原紧帽上还，没给空窗添虚拟 \(+1\)。

写 \(\kappa_H=d+\tfrac12(\log_A H-x-t)\)，\(q_H=q-\tfrac12(\log_A H-x-t)\)。四真大素时，以下分类恰为 \(16\)（“\(XT\)”按这一列写为原本取向）：
\[
\begin{array}{c|l}
 1&\kappa_1\le-.024890:\ {\rm 真空}\\
 P,X,PX,T,PT,V,PV& 0<\kappa_H<.1900:\ {\rm 完整}\ M_B(k)=0\\
 VT,PVT,VXT,PVXT&q_H<.5:\ {\rm 整模大筛}\\
 PXT,\ PVX&\text{下节原短积四矩}\\
 XT,\ VX&\text{原取向与一枚真正互换}
\end{array}                                                            \tag{1907′}
\]
五真大素时令 \(\mathcal D=\{X,T_1,T_2\}\)，\(i=\#(\mathcal D\cap H)\)，\(v_H=1_{V|H}\)。有
\[
\begin{array}{c|r|l}
 (v_H,i)&\#H&\text{几何}\\ \hline
 (0,\le2),(1,0)&16&1\ \text{真空，余15 全}\ M_B(k)=0\\
 (1,\ge2)&8&q_H\le.492865,\ \text{整模大筛}\\
 (0,3)&2&C_b\ \text{原取向、}\ P C_b\ \text{已付}\\
 (1,1)&6& P V w\ (w\in\mathcal D)\ \text{三项已付，}\ Vw\ \text{三项余}
\end{array}                                                            \tag{1908′}
\]
两表非空零的全窗 \(.004680\le\kappa_H\le.161620\)，真有 \(1<k<B\)，逐个整数的 \(\sum_{a|k}\mu(a)=0\)，不要求方免。这里是在整双频都反变后抵消，而非各尺实波/各新级单独为零。\(q_H<.5\) 的诸行取 \(N=Z'\) 真粗 S–W、\(M=H Y'\)，给左右实际积后除数软多。先以两移位固定阶矩支付粗容斥尾/除数权超大端；小导子用真粗 S–W，余导子 \(f\sim F\)，模 \(b_0f\)，大筛相对费用 \(L^{O(1)}\phi(b_0)^{-1}(F^{-1}+N^{-1/2}+M^{-1/2}+F A^{-1/2})\)。此处原 \(j,P\) 的权可分，若 \(P\) 与 \(j\) 在两边，**不**任取 \(\omega(jP)\)；原实积窗在真肩后以独立正规对数低模式分离，不能向 S–W 槽任加一份未估高模式。

### 3. 真 \(P V w\) 三取向与互换临界

\(P C_b\) 有 \(\gamma=\log_A P\)，仍用 (1903′),(1904′) 的 \(U=T Z'\) 标 \(T\)，其余所有真实右记录收入共同模；新 \(M_B(k)\) 已是一张除数表。四位的 \(PVX\) 取 \(U=V Z'\) 标真 \(V\)，\(\gamma=\log_A(PV/T)\)；依真 \(Z'\) 给 S–W，另侧 \(X Y' P\)、公共模 \(T j k\)。定 \(\nu=v+z-\gamma/2,\ f=v+z-q,\ h_*=\max(0,\nu+q_H-1)\)。两次第四幂 \(4f+2h_*-v,\ 4f+3h_*+2v-2\nu\) 至多 \(-.003605,-.130835\)；\(PC_b\) 对两种素槽都至多 \(-.003910,-.131460\)。方差去真单位、保 \(g\ne0\) 与首根恢复用 (1883′)–(1885′) 原式。

五位的 \(PVw\) 不能把余二素当一枚短素。设 \(b_2\ge b_1\) 为 \(\mathcal D\setminus\{w\}\) 的两个真素（整格/固定原次序），取
\[
 N=Z',\quad M=P V wY',\quad Q_1=k,\quad Q_2=b_2,\quad Q_3=j b_1 .
\]
\(N\) 始终是同一实际粗表。写 \(\nu=z-\tfrac12\log_A(PVw/C_b),\ e_i=\log_A Q_i\)。[Prop. 5.2](https://arxiv.org/pdf/2309.08522#page=20) 四门的逐项上界为
\[
 e_1-\nu\le-.016780,\quad 2\nu+e_2+2e_3\le.997110,\quad
 \nu+q_H+4e_2+e_3+7/32\le1.817550,\quad
 \nu+q_H+4e_2+e_3+\tfrac7{16}(\nu+e_3-e_2)\le1.711479 .             \tag{1909′}
\]
复算用 \(t_1+t_2=t,\ t_i\ge.13938,\ t_i\le.16067\)，排序后在两小素交换次序的端点（含 \(t_1=t_2,x,t-x\)）计算非空倍格，\(\nu\in[.2532725,.265550]\)。\(M_B(k)\)、\(b_i,j\) 各原标签按其本列合，先截除数权至对数幂、两个端的真母整数和谐和矩付尾。\(j b_1\) 只是复合模列，允许与 \(k\) 有交；\(N\) 的 \(P^->z_0\)、逐真实 \((b_0,A)\) 的粗 S–W 与实肩同 (1856′) 和 PQ/PQR 换尖说明；无首因子矩理论可代替的假独立素数。本文允许每个真实大素带各自一栏的 \(\gamma_\rho(\rho)\)，不是联合 \(j,P\) 模式。

给任一余 \(Vw\)，令 \(L_w=C_b/w\)；四位只取 \(w=X\)，五位取全部三枚。对任意指定精度存在 \(D_K\)，在原**事前的真实尺度整格**
\[
  (L_w)_{\rm sc}/V_{\rm sc}\ge L^{D_K}\ \Longrightarrow\ 
             \mathcal T_{\rm true}=O_*;\qquad
  V_{\rm sc}/(L_w)_{\rm sc}\ge L^{D_K}\ \Longrightarrow\
             \mathcal S_{Vw}[\gamma]=O_* .                               \tag{1910′}
\]
后一式令 \(U=V,\ l=L_w,\) **仅一张**内列 \(t'=e k\)，用 (1883′) 标 \(s=V,\ d_0=1\)；须 \(\gamma_V\) 为常数（或有单独真实 S–W 的权），其余大素各栏可任选。\(f=\log_A(V_{\rm sc}/(L_w)_{\rm sc}),\ \nu=v,\ q'=q-f/2,\ w_0=q+f/2\)。在 \(0\le f\le.010855+o(1)\) 的联合端角，(1884′) 两指数 \(4q+4f-2-v,\ 4q+3f-3+2v\) 分别 \(\le-.006765,-.117065\)。左式在**原真素父**用 \(U=L_w,\ l=V,\ t'=eD\)，标整个 \(L_w\)；一素或两真素的 \(U\) 至少一枚现场无调制素给 S–W。若 \(0\le f_0=\log_A((L_w)_{\rm sc}/V_{\rm sc})\le .005\)，两指数 \(4q+6 f_0-2-\log_A L_w,\ 4q+5 f_0-3+2\log_A L_w\) 均 \(\le-.0093,-.1134\)（第一项可直接用 \(\log_A L_w\ge.28933\)，第二项用 \(\log_A L_w=v+f_0,\ v\le.300185\)）；若 \(f_0>.005\)，改 [#307(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 的真原列 \(U=L_w,l=V,r_0=e,s_0=D\)，同 #531 §3 许可；四上界 \(.873220,.946500,1.709060,1.875464\)。

近 \(f=0\) 不盲用 (1883′) 的固定正幂版本。回该式第一次平方：\(\Delta\le L^{C_2}\) 的完整单位方差、除高导次数的相对非幂项为 \(L^{O(1)}(L^{-C_4}+L^{C_2}/(N/P_0))\)，小导子用上述真素 S–W；大 \(\Delta\)、真相同 \(U\) 及共享大素的整个物理和完整周期是 \(L^{O(1)}(L^{-C_2}+P_0/N+z_0^{-1})\)，按两移位除数矩，不能以亚幂代固定对数。由此先定所有内部精度再取 \(D_K\)，两式都过；余 \(H,F\ll S A^{-c}\)、\(w_0<2/3-c\) 以及上述两第四幂有固定隙，\(|g|\le O(N/P_0)\) 的非零各块照旧只对幂余用 \(A^{o(1)}\)。原独立 dyad 可以按 \(V,L_w\) 的实尺度选，合所选实际格还固定对数幂。未称对所有近 \(1\) 比或反向的小波成立。

### 4. 可同时指定哪些真 Fricke 号

对 \(\mathcal B\) 所有命名素给任意各自单栏 \(\epsilon_\rho(\rho)=\pm1\)，\(\Pi_I=\prod_{\rho\in I}1_{\{W_\rho=\epsilon_\rho\}}\) 是同级真对合的联合投影。记 \(\epsilon_E=\prod_{\rho\in E}\epsilon_\rho\)。按 (1907′),(1908′) 逐项在**同一完整谱**展开，
\[
 2^{|I|}\mathcal S_{C_b}[\Pi_I]=\mathcal T+
       \sum_{\substack{w\ {\rm 为相应余标签}\\ E_w\subset I}}
           \mathcal S_{Vw}[\epsilon_{E_w}]+O_*,
 \qquad E_w=\{V\}\ \cup\ \{\rho:\rho|L_w\}.                            \tag{1911′}
\]
四位时可同时任给 \(P,X,T\) 或 \(P,X,V\) 三个一栏号；五位时可同时任给 \(P,X,T_1,T_2\) 四个一栏号。更一般，只要 \(I\) 不包含任何 \(E_w\) 就只剩原 \(\mathcal T\)，反之保所列有号轨。尤其所有 \(V/(L_w)\) 均超 (1910′) 的对数阈时，在 \(\epsilon_V\) 固定的前提下可同时指定全部四/五位，而存在任一 \((L_w)/V\) 超该阈时直接是原物理有号首量小。这些是对真实未扭量的带号比较，不能把尚未估的 \(\mathcal T\) 当零。

若需报告在同一母上的低层，重走 (1893′)–(1896′)：将**真素** \(V\) 也列进 \(\mathcal B\)，小部只有 \(M_s=j a h\delta\)。对任一真实保留的大素集 \(T_b|\mathcal B\)、\(t_0|M_s,\ L_f=t_0T_b\)，用 \(C_f'=H/(H,T_b)\) 而非旧 \(C_f\)；已去掉的各 \(\rho|a\) 不能计作方免旧基。原试验归一仍是 \(\mathcal Q\sqrt{C_b}/A\)。给 \(Z_0\asymp\mathfrak L/T_b\)，\(\sum_{t_0|M_s,\,t_0\asymp Z_0}t_0/M_s\ll A^{o(1)}Z_0/M_s\)；不为真 \(V\) 同时取独立合数人口。于是 (1894′) 的 \(\sqrt{C_f}\) 分母和括号内的 \(C_f\) 都换成 \(C_f'\)。最坏 \(C_f'=1\)，故对所有取向同时可去全部 \(\ell=\log_A\mathfrak L\le .2122\) 的 hol、\(\ell\le.1028\) 的 Maaß（含互补；用 \(7/64\)），另全连续因本原平方导子不含任一大素且 \(t_0|M_s\ll A^{.19263+o(1)}\)。小 \(h\) 的 \(A^{2\cdot10^{-6}}\) 尚有余。不将旧窄 \(a\) 版本的全部 proper 起源免费搬过来。(1911′) 的未估各项各减其自身这份有号低部后也成立。仍未证明一般指定 \(A\) 的密集剩余或冻结命题。

---

## 31.16 原两右素的完整整轴：交错移动两条真素列，及原 e 不动时完整混尖的实际新级
固定每个充分大的偶数 \(A\)，记 \(L=\log(2A)\)，\(O_*=O_K(AL^{-K})\)（每个固定 \(K\)）。起点是[真实的双右素位置](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5073-L5080) 与 [#400 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/400-analytic-inputs-for-the-four-prime-remainder.md)：\(X,Y,Z,W,p,s\) 原来都是真素，\(p<s,\ n=XYZW,\ b=ps,\ Q=be,\ (Qn,A)=1\)。写 \(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm .000010,\ w=1-x-y-z,\ q=\pi+\eta,\ i=\log_A p\in[.166050,.172850]\) 为原独立格的尺度，容原来一致的 \(o(1)\)。\(D_Q(n)=1_{Q|A-n}-1_{(n,Q)=1}/\phi(Q)\)。取全部原 \(e\) 而非预设 \(e=jP\)，保 \(\lfloor A^{63/64}\rfloor<n<A-\lfloor A^{63/64}\rfloor\)、原各积端点、左指定槽及 \(-(\log(YZW))\log(ps)\mu(e)\)。下文是有明示书面输入的解析论证；未宣称形式化。与只保真 \(p,s\) 而开左四槽的 originalfourfree（06:01:30.835550Z），及三枚近似同尺度右素的 PQR eightjoint（06:45:30.429819Z）均不同。

### 1. 真正原 p、s 在什么整窗可换
令 \(B=\lfloor A^{.0030}\rfloor,\ M_B(t)=\sum_{a|t,\ a\le B}\mu(a)\)。在每个原格以 \(F(e)\) 记不含原 \(e\) 系数的有号一次量。以下在 \(\sum_e|\text{误}(e)|=O_*\) 意义成立；允许不动的一枚右槽带自身预定的任意固定除数/对数幂系数：
\[
 \begin{array}{c|c}
 i\le .16778 &1_{\mathbb P}(p)\longmapsto M_B(p)\\
 i\ge .16760 &1_{\mathbb P}(s)\longmapsto M_B(s).
 \end{array}                                                            \tag{1}
\]
从而每格至少换一枚，在真交窗 \([.16760,.16778]\) 两枚可依次换，保完整另列，不将两个误项相乘。本量不是在已对 \(e\) 作 Vaughan 分解后才将含 \(e\) 的高频系数取绝对；只在 (1) 的完整实际 \(e\) 处用任一 \(|u(e)|\le1\)。

对所换真素 \(K'\) 作 \(\Lambda(K')/\log K'\) 校准，高次素幂的真项以 \(K'|A-n\ne0\) 及其余标签除数矩，中心以 \(\sum_{r^v\sim K',v\ge2}r^{-v}\ll (K')^{-1/2+o(1)}\) 支付。确切说，真项先数 \(A-n\) 为该素幂倍数的整 \(n\)，再还 \(\tau(n)\tau(A-n)\) 的固定次幂；不可只数素幂标签。沿 originallargeprimecusp（下称 CH，06:26:09.132174Z）(2)，
\[
 \Lambda(k)-(\log k)M_B(k)=
 -\sum_{h_1h_2r=k;\ h_1,h_2\le B,\ h_1h_2>B}\mu(h_1)\Lambda(h_2)
 +\sum_{h_1h_2r=k;\ h_1,h_2>B}\mu(h_1)\Lambda(h_2).
\]
第一项取 \(h_1h_2,r\)，另一项取 \(h_1,h_2r\)。两整数都 \(>B\)，因 \(K'\gg B^3\)。较小者为 \(g\)，另一为 \(g'\)，\(\tau=\log_A g\in[.0030,\log_A K'/2]+o(1)\)。依 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 在首次取范前对原右实窗、两个位置的大小比较、\(1/\log(gg')\) 分离。真 \(h_1,h_2,r\) 及外槽在其所属合列中只给除数幂权。\(e\) 总是完整送入一列，因此恰可带 \(u(e)\)；不会把高 Fourier 模式放在左 S–W 素上。原左的次序/积窗按 originalfourfree §1 真整数边带及低模式处理。若 \(i\) 横跨常数分界，把真实 \(p\) 区间在那里截断；左右端均有余量。

给出覆盖全部 \(\tau\) 的完整数证。由低到高各位，左 mask 指 \((X,Y,Z,W)\)，右 mask 指 \((K,g,g',e)\)，其中 \(K\) 是不动右槽。\(n_U\) 为所取左积的对数尺度。两种充分判据：

* \(A(m,k,r)\)：左取 mask \(m\)，标左下标 \(k=0,1,2,3\) 的真素，长模为右 mask \(r\) 的补，内模取 \(r\)。写 \(\sigma\) 为标素的对数，\(v=n_U+\log_A t,\ f=v-q,\ h=v+q-1\)。以下各数全严格负：
\[
 -f,\ 2f+h-\sigma,\ 2h-q,\ 3q+13f/4-7/4-\sigma/2,\
 v+3\sigma/2-1+(.25+f/4-\sigma)_+
       +\max(0,(10\sigma-27h)/134,(20\sigma-67h)/134),\
 1.5v-1,\ -h,\ h-\sigma,\ f-\sigma,\ \sigma-.314 .                  \tag{2}
\]
这是 [#417 §§2–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 实际四项与混合项，并非擦去 (2) 处印出的 .0002 保险数。小 \((t_1,t_2)\) 要 \(P/N\ll A^{-\delta}\) 及左真的 S–W；大公因/同积要 \(F^{-1}\)，并用原非零 \(A-mU\) 的移位除数矩，不在负对数的项损 \(A^\epsilon\)。放大时的 \((l,A)\) 和 \((U,t_i)\) 依其 (3) 真补；标记同素、异素的非零频分别为上表第四、五个指数。所有使用的 A 格 \(f\le.025724+o(1)\)，短积的所有素（非仅标记）均 \(\gg A^{.16608}\)，故第二平方的差商处没有共享左素，取逆合法。

* \(D(m,l,r,s_0)\)：左 \(m\) 是一枚原真素，右 \(l,r,s_0\) 是不交并遍四槽的三个 mask。记 \(\lambda,\rho,\sigma\) 为其尺度，\(v=n_U+\rho,\ f_D=n_U-\lambda,\ h_D=v+\sigma+q-1\)。用 [#307(2),(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 的一般整数内因子（取第二 \(\Delta\) 分支），另验混合与短窗：
\[
 -f_D,\ n_U+q-1,\ 2v+\sigma-1,\ 2v+q+2\sigma-2,\
 v+q+4\sigma+7/96+\tfrac43(.25-\sigma)_+-2,\
 1.5(v+\sigma)-1,\ -h_D,\ h_D-\sigma .                                 \tag{3}
\]
并非从 #307 的第三节容器直接外推。具体用 [#532 §3 第二种移动](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 的证明：合右内整数 \(r_i s_i\)，先按 #417 单位解扩首平方并还真完整周期，在原左素位用 S–W、\(P/N=A^{-f_D}\)；\(1.5(v+\sigma)-1\) 付混合。保 \(\Delta=(r_1s_1,r_2s_2)\le L^{C}\) 时，定 \(e_i=(s_i,\Delta)\)，\(e_i|s_i,\ \Delta/e_i|r_i\)，在系数保 \((s_i/e_i,\Delta/e_i)=1\)。除 \(\Delta\) 后两实内列的互素条件仍由原取逆处保留。左 \(U_1,U_2\) 是两枚真素，\(U_1-U_2=l\Delta g\ne0\)（同一先还）。用 [#276 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/276-using-composite-divisors-of-the-right-variable.md)、#307(2) 对 \(s,s'\) 的大/小公因分计；\(FH/S\)、补全零频和非零频依 (3) 第三至五项。无需让 \(r,s_0\) 方免、也不要求它们互素。

换 \(p\) 时六个相接 \(\tau\) 档，其 (2) 全部分量暨所有 \(x,y,z,\pi,\eta,i\) 的同角最大值依次为
\[
\begin{array}{c|c|r}
[.003,.018]& A(12,2,2)&-.000296\\
[.018,.034]& A(6,1,2)&-.002191\\
[.034,.045]& A(3,1,4)&-.001118\\
[.045,.0525]& A(9,0,4)&-.001390\\
[.0525,.0605]& A(9,0,10)&-.002046\\
[.0605,.08389]& A(3,1,10)&-.000051
\end{array} .
\]
换 \(s\) 用 \((i,\tau)\in[.16760,.17285]\times[.003,.166]\)，含全部真实 \(\tau\le(\pi-i)/2+o(1)\)。给可复验的有限证书，以下按次序是九个候选：
\[
 A(12,2,2), A(2,1,4), A(4,2,4), A(8,3,4), A(8,3,11),
 D(8,4,10,1), D(8,4,2,9), D(2,9,2,4), D(1,2,4,9).
\]
对每个长方形，令 \(B_O\) 为某一候选 (2) 或 (3) 的各分量在 \(x,y,z,\pi,\eta,i,\tau\) 的 \(2^7\) 顶点上的最大值，\(w=1-x-y-z,\ (\log_AK,\log_A g,\log_A g')=(i,\tau,\pi-i-\tau)\)。所有函数皆仿射或仿射加线性正部、最大值，故逐候选该上包罩内点。若 \(\min B_O\le-.00005\)，取最小的候选；否则在 \(i\) 宽 \(\ge .9\tau\) 宽时等分 \(i\)，其余等分 \(\tau\)，两子矩形各做同一检验。起自上述全矩形，结束时各候选的叶数是 \((1,1,2,6,2,3,1,2,2)\)，共 20 叶，最紧 \(B_O=-.000088\)。这些检验可完全用有理数，按相同角算 \(q,\sigma,v\)，不任放同变量。特别最终 \(D(1,2,4,9)\) 取真 \(X\)，\(l=g,\ r_0=g',\ s_0=Ke\)；\(X\) 真比 \(l\) 大固定幂。所有门选在开整段而非平方后，完成 (1)。

### 2. 全左同换；可选的七槽表示与其真实联合截点
仍允许 (1) 的整 \(e\) 测试。可将左四槽同时改成 \(R_{z_0}\), \(R_z(v)=1_{P^-(v)>z},\ z_0=\exp(L/\log^2(2L))\)，误仍 \(O_*\)。先如 originalfourfree §1 依次 \(W,Z,Y\) 从真素改成 \(R_{A^{.1336}}\)，\(X\) 在原格本即如此。每次多出的真实 \(W=u v,\ Z=u v,\ Y=u v\) 两素均大于 \(A^{.1336}\)，取 \(u\le v\)。前两次用 \(XYu\) 标 \(Y\)；第三次仅在修正中把 \(R_{A^{.1336}}(Z)\) 还为真 \(Z\) 加其半素修正，真 \(Z\) 支以 \(XZu\) 标 \(Z\)。均 \(t=1,l=Q\)，已换者全在补列，最紧三谱值为 .995878/.992135/.992667。双修正 \(Y=u v,\ Z=u'v'\) 的 \(N=uvu',\ M=XW v',\ Q_1=se,\ Q_2=p,\ Q_3=1\) 照 [Lichtman, Prop. 5.2/Def. 2.1](https://arxiv.org/pdf/2309.08522#page=20)；真短列仍是三枚大素而非任意实调相，原 S–W 不变。模表不再有“\(se\) 的 \(s\) 是唯一长素”假设：给 \(se\) 是除数幂个真标签；在原正项的 \(n,A-n\ne0\) 移位矩及中心的调和矩用任意高的除数矩先将三张物理权截在 \(L^{C_K}\)，除回这些对数幂才进原有界权定理。四个尺度上界仍 \(-.013630,.999010,1.884528,1.770879\)。原 \((n,A)=1\) 及真假修正同窗。现在将四槽粗界在一份真标 \(z_0<\varpi\le A^{.1336}\) 上逐次下降；\(b=ps\) 可能非粗、非方免，用 [#484(1) 首行](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md)。\(p,s\) 的卷是一份 \(\beta_b\)，\(u(e)\) 另一份。不可调用限定 \(b\) 粗的 #402(7) 来跳过此步。只在粗表上去 \((n,A)=1\)，用 \(\varpi|A,\ \varpi>z_0,\ \varpi|n\) 的人口及真/中心两矩。最后四份真实有限容斥如 originalfourfree：
\[
 X_j=\delta_j u_j,\quad
 c(\delta)=\mu(\delta)1_{\{P^+(\delta)\le z_0,\ \omega(\delta)<\lceil C_K\log(2L)\rceil\}},
 \qquad u_j\text{ 取自由正整数}.                                      \tag{4}
\]
只有 \(\delta_j=A^{o(1)}\)，\(Q\) 的单位门始终保留。

另外若用原**未调** \(-\mu(e)\)，在四左、两右仍真时先换成 \(B_B(e)=\sum_{a_e|e,\ a_e\le B}(\mu*\mu)(a_e)\)（此句非 \(\ell^1_e\)；不能再乘任意 \(u(e)\)）。其证是 PQR eightjoint (2) 的字面 \((\mu-\mu_{\le B})^{*2}*1\) 恒等式，真中分子分别择 \(h_1,h_2r\ (h_1,h_2>B)\) 或 \(h_1h_2,r\ (h_i\le B,\ h_1h_2>B)\)，都在 \(g=\min\in[B,\sqrt{2E}]\) 以 CH(3) 两行 \(ZW/Z,\ YZ/Y\) 支付；右真 \(ps\) 完整入长列。随后应用 (1)，该独立 \(e\) 权如超对数阈同在物理真/负两项先截去。在仍是四左素的地方，记被换右槽的真短数 \(d_p,d_s\le B\)（未换者置 1）；若 \(t=a_e d_pd_s>A^{.00290}\)，此整个整数作内列，\(l=(pse)/t,\ U=ZW\)，标 \(Z\)。因 \(t\le B^3\)，\(f=\log_A(ZW)+\log_A t-q\) 至少 \(.558594+.00290-.561298=.000196\)，不超过 .0064，故 #417(2) 的其余三行有固定幂余。各原槽 \(a_e v,d_p v_p,d_s v_s\) 的积窗及比较在合列前分离。所得是同一个真短积门
\[
                   a_e d_p d_s\le \lfloor A^{.00290}\rfloor .            \tag{5}
\]
外系数正是 \((\mu*\mu)(a_e)\prod_{\rm moved}\mu(d_i)\)，未换右位是真素指示。对 (5) 余项再换左，如本节开头；要给 #484 的两张右表，先把 \(a_e\le\lfloor A^{.00290}/(d_p d_s)\rfloor\) 以无绕圈整格的离散 Fourier 阶跃分开：固定公共周期大于两实整数范围之和的两倍，锯齿阶跃的系数一范 \(O(\log A)\)，第一相只见 \(a_e\)，第二相只见真实 \(d_pd_s\)。这样在固定 \(b=ps\) 合 \(p,s\) 的标签后恰是一份 \(\beta_b\)，对 Lichtman 所需的 \(p\) 与 \(se\) 分开时另按 #306 §4 用 \(\log a_e+\log d_p+\log d_s\) 的单一联合整数积半格阈/Mellin 模式（三个短标签各自一相），总一范为固定对数幂。各模式结束再还 (5)，不加 \(A^{.00290}\) 次损失。结果是原指定 \(A\) 的**至少六个自由正整数槽**：四个 \(u_j\)、\(v=e/a_e\) 及原被换的 \(p/d_p\) 或 \(s/d_s\)；交窗内为七个。各短因子只受原单位、系数与 (5)，没有添加彼此或与本槽长因子的互素。外有原实对数与原 \(D_Q\) 全中心；此表示本身不表示余项小。

### 3. 同一原 e 的谱输出：不靠短谱窗，完整两波
另取 (1) 的**一枚** \(K'\) 移动、\(K\) 保原真素，仍让任意完整 \(|u(e)|\le1\) 留在原 \(e\) 上。此节不用 (5)，也不先将 \(e\) 换成 \(B_B\)。四左只改 \(W,Y\) 为 \(R_{z_0}\)，即 \(W\) 修正真 \(XYu\)、\(Y\) 修正真 \(XZu\)，用 #484 第一行降两粗；保真 \(X,Z\)。这时 \(p'=K'=a r,\ a\le B,\ \mu(a)\)，原尺度下 \(e< X,Z,K\)，且后述 \(a,h,\delta\) 的素因子亦均很小。若 \(K\) 与 \(X,Z\) 重合，原 \((Q,A)=1\) 时 \(D_Q(n)\) 两项皆零；只在原物理和先去。\(X,Z\) 自身不同。令 \(C_b=XZ,\ C=C_b\delta,\ \delta=\delta_1\delta_2,\ Y=\delta_1 y_1,\ W=\delta_2 y_2,\ T_j\asymp_{\log}(Y_{\rm sc}/\delta_1,W_{\rm sc}/\delta_2)_j\)。左 \(n,A-n\) 的真肩在移位矩先还，右端固定 \(e,K,a\) 后以长度 \({K'}_{\rm sc}/a\) 的真 \(r\) 进程磨肩，调和误 \(L^{-C_K}+a/{K'}_{\rm sc}\)，再于真实 \(A-n\ne0\) 与 \(n\) 的两除数矩合。绝不在模数帽里留 (1) 证明时的硬比较高振荡；\(K'\) 是实际原自由整槽。

给 \(m=e a K r\) 在原 \((r,A)=1\) 上延拓为
\(1_{(C,m)=1}\{1_{(y_1,m)=1}1_{y_2=A/(C y_1)\bmod m}-1_{(y_1y_2,m)=1}/\phi(m)\}\)，其中只在单位页取逆。写 \(1_{(r,A)=1}=\sum_{h|(r,A)}\mu(h)\)。\(h>A^\epsilon,\ \epsilon=10^{-6}\) 的正项迫 \(h|n,\ m|A-n\ne0\)，中心则 \(h|r\)，按实际标签及两母可付 \(A^{1-\epsilon+o(1)}\)。其余 \(r=hR,\ Q_0=e a K h,\ m=Q_0R,\ (Q_0 R,C)=1\)，不添 \((Q_0,R)=1\)。两正整数槽 Poisson 如 CH(5),(6)；实前因为 \(T_1T_2/m^2\)，核
\[
 S(A\beta\bar C,\alpha;m)-c_m(\alpha)c_m(\beta)/\phi(m).
\]
\(\beta=0\) 整轴严格消；\(\alpha=0,\beta\ne0\) 为 \(c_m(A\beta)-c_m(\beta)\)，\(K'=s\) 长于 \(W\) 时亦不用 \(s/W\) 的粗估。定 \(e,K,a,h\)，用 \((A,m)\le h(A,R)\) 与 \(\sum_{R\sim R_0}(A,R)/R\ll\tau(A)\)（仅非零整倍数），原谐和后税 \(\lesssim A^\epsilon/T_2\)。双非零负核税 \(\lesssim1/(T_1T_2)\) 由 \(\sum_{0<|j|\le H}|c_m(j)|\le2H\tau(m)\)。两帽保实 Fourier；标准 [Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5) 给 \(\infty,1/Q_0\) 的真模 \(Q_0R\sqrt C\)、水平试验前因 \(T_1T_2\sqrt C/\mathcal Q\)（\(\mathcal Q\asymp_{\log} A^q\)），级 \(Q_0 C\)。不是 CH 原来移动 \(e/j\) 的那个级。在 [Pascadi Prop. E、Lemmas D,G](https://arxiv.org/pdf/2404.04239#page=14) 的混合谱式中，两频尺度 \(H_1,H_2\ge1,\ X_*=\sqrt{A H_1H_2}/(\mathcal Q\sqrt C)\)；\(H_1H_2\lesssim\mathcal Q^2/(T_1T_2)\)，\(CT_1T_2\asymp_{\log} A\)。\(H_1H_2(1+X_*^{-2|\Im t_f|})\) 随乘积单调，故自然双高顶也在预算内。以下 \(\lesssim\) 吸任意小幂，均只在严格节省处。

写 \(\mathcal B=KXZ,\ M_s=a h\delta,\ m_s=e M_s,\ Q_0 C=\mathcal B m_s\)。三枚大素方免且与 \(m_s\) 互素，**\(e\) 不必方免或与 \(M_s\) 互素**。取真原级 \(L_f=Tt_0,\ T|\mathcal B,\ t_0|m_s,\ L_f\asymp\mathfrak L=A^\ell\)，记 \(C_f=XZ/(T,XZ),\ b_*=\log_A(T,XZ),\ d=x+z\)。此整壳两真输入/出端的绝对谱费，相对 \(A\) 为
\[
 \lesssim A^{2\epsilon}\frac{\mathcal Q\sqrt{XZ}}{A}
 \frac{\mathfrak L}{\sqrt {C_f}}
 \min\!\left\{(A C_f)^\theta,\
       (1+\sqrt A/\mathfrak L)^{1/2}(1+\sqrt {C_f}/\mathfrak L)^{1/2}\right\}. \tag{6}
\]
\(\theta=0\) 对 hol，\(7/64\) 对 Maaß（包括互补）；连续取 \(T=1,\theta=0\)。给出此处真正不同的人口与衔接：沿 I‑56 dualstationary（06:43:49.373677Z）(1893′)–(1896′) 的通用旧类证明，真实整级容积因子 \(t_0/m_s\)，不论 \(t_0\) 与余商相交。小层旧复制 \(b_1,b_2|m_s/t_0\) 按 [Young §8.5](https://arxiv.org/pdf/1710.03624#page=26) 正交，\(W_\delta\) 在该空间酉；\(b_1|A\beta_1,\ b_2|\alpha_1\) 后真缩档抵抬升，只损 \((b_1,A)/\sqrt{b_1b_2}\le\sqrt{h\delta}\)。未保大素 \(p_0\) 的两复制 Gram 非对角为 \(\sqrt{p_0}\lambda_f(p_0)/(p_0+1)\) 倍对角；在 \(p_0|C_f\) 才交换，两个倍数孔一起合得 \((\mathcal B/T)^{-1}C_f^{-1/2}O_0^{-1}|\lambda_f(O)|\)，\(O\) 是所有异位 Gram 素之积，\(O_0=O/(O,C_f)\)。非零倍频的两个剩余完整长和用 [Assing–Blomer–Li §7.2](https://arxiv.org/pdf/2005.13915) 的新形式均方和 \(\lambda_f(A_1k)=\sum_{v|(A_1,k),(v,L_f)=1}\mu(v)\lambda_f(A_1/v)\lambda_f(k/v)\)，\(A_1=A/(b_1,A)\)。在该真实新级，\((A_1/v,L_f)\le h\delta,\ (O,L_f)=1\)，同谐测度对两固定指标用 Lemma G 或逐点 Ramanujan/Kim–Sarnak；多的 \(O_0^{1/4}\) 由 \(O_0^{-1}\) 吸收。连续平凡中心特征的真实新诱导级是 \(q_\chi^2|m_s\)，三枚一次的大素必是未分歧旧类；同原酉换尖、真 Fourier 倍数与联合连续测度归一，不能作为三个分裂的新 cusp 另加。

关键改为在原 \(e\sim E\) 整合，不是借 I‑56 自由长模的人口。对实际 \(K,X,Z,a,h,\delta,T\) 固定，\(Z_0=\mathfrak L/T\)，由于正 \(e\) 总在原整数窗且 \(|u(e)|\le1\)，不管与短数的共幂，
\[
 \sum_{e\sim E}|u(e)|\!\!\sum_{t_0|M_s e,\ t_0\asymp Z_0}
          \frac{t_0}{M_s e}
 \lesssim \frac1{M_s}\sum_{t_0\ll Z_0}(t_0,M_s)
 \lesssim Z_0/M_s.                                                      \tag{7}
\]
因为 \(t_0/(t_0,M_s)|e\)，正倍数数目若非零至多 \(O(E(t_0,M_s)/t_0)\)，无虚 \(+1\)。大素人口至多 \((KXZ)_{\rm sc}\)，原大复制除去 \(\mathcal B/T\) 后的 \(T\) 与 \(Z_0\) 合成恰好 \(\mathfrak L\)；\(1/M_s\) 含 \(1/a\) 只合谐和，非 \(B\) 次。\(\delta_i\) 的有限容斥、\(h|A\) 只软多。还原真正 \(T_1T_2\sqrt C/\mathcal Q\)、双频自然顶及一次量 \(A^{-1}\)，得 (6)。若整 \(e\) 上系数有固定除数幂，在这些幂界中可软吸收。

故 **hol** 在 \(\ell+b_*/2\le .43850\) 整付；**两号 Maaß 含互补**在 \(\ell+b_*\le .3770\) 整付，且完整实连续全付。前者 \(q-1+\ell+b_*/2\le-.000202\)；后者在 \(2\ell\ge d-b_*\) 用第二界给 \(q-.75+(\ell+b_*)/2\le-.000202\)，否则上界 \(q-.75+(d+b_*)/4\)，\(b_*\le\min(\ell,.1885),\ d\le .441672\)，更小。数值均留够 \(2\epsilon+o(1)\)。移动长 \(s\) 的整区中，\(T\) 不含任何 \(X,Z\) 时连 \(K=p\) 及 \(e a h\delta\) 的全部新级均已过：\(\ell\le .172850+.061706+.0030+\epsilon+o(1)<.23757\)。移动短 \(p\) 的整区中，无左素的 hol 也全过，Maaß 仍依上列 .3770 判据。特别整个原 \(e\) 而非素 \(\rho\) 上，在自然最高双频同样去掉这些实际普通/互补谱来源；不是仅仅将变量整数化。交窗可在两个各自未裁的物理父上分别选一种移动，所得整未估谱与原 \(F(e)\) 的差都在 \(\ell^1_e\) 为 \(O_*\)，并非在同一形上挑两个判据的较强者。含剩余左素的高新级、未估全宽有号一次量及冻结命题仍开。


---

## 真 31.16 未扭首量：保六枚原素的单模双波，以及两个真频率的联合去孔

固定充分大偶数 \(A\)，取 sevenfree（06:05:58.158599Z）首段和 fivefrickefull（06:56:16.763421Z，简称 FF）的**零移真三右素首量** \(\mathcal T\)。不平均目标、频率或原素权。记 \(X,Y,Z,W\) 为四个原左素，右素为 \(t_1<t_2<t_3,\ b=t_1t_2t_3\)，\(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\ w=1-x-y-z,\ q=\pi+\eta,\ L=\log(2A)\)。其中 \(Y_0,E,Q_0\) 表示 \(Y,e,be\) 的实际盒尺度；六枚保留的真素是 \(X,Z,W,t_1,t_2,t_3\)。本篇不在 FF 的五素谱上继续剪。本篇在同一原一阶量只解开一个左槽和一个模数槽，**实际几何指标 \(v=1\)**。其余普通六素相尚未付；本篇给的是这张新表中完整低频和若干全进程的有号实际付款。在外层的换权沿 FF §§1–2 的书面 #417(1),(2)、#402(7)、Lichtman 5.2；§2 的幂估计另以书面 [#573(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 为输入。§3 的整 \(k\)-进程付款不用射影大筛。原对数精度 \(O_*=O_K(AL^{-K})\) 与换帽后精确模型内的固定幂余分开；以下 \(A^{o(1)}\) 仅用于有固定幂余量之处。

### 1. 只松一枚左素，两次真 Poisson 给一个显式整数几何模

四左仍真时照 FF (1) 以 \(\sum_{j c r=e,\ j\le A^{.003},\,a=jc\le A^{.040}}\mu(j)\mu(c)\) 代替 \(-\mu(e)\)。现在只把 \(Y\) 换成 \(z_0=\exp(L/\log^2(2L))\)-粗：其有序两真中素修正正是 sevenfree (3) 首行，\(N=y_1 Z,M=X y_2 W,\ q_1=t_2t_3 e,q_2=t_1,q_3=1\)，\(W\) 仍真，比对 \(-.013896,.992956667,1.859383667,1.748557188\)。#402(7)/#480 §5 仍在 \(b\) 真三素时降粗，去 \(Y\) 与 \(A\) 的相交粗素，再以原有限容斥 \(Y=\delta u,\ \delta\le A^{o(1)}\)；\(X,Z,W,b\) 都保原 \(A\)-单位。若 \(X=t_i\) 则原正负两项同零，故预先排去；另六对（Z、W 各与三枚右素）由原真尺度排除。硬的 \(n=XYZW\ne A, be,e,v\) 各窗、\(\log(YZW)\log b\)、\(j,c\) 的精确门在此按 FF §1：先在未扩物理量付原 \(n,A-n\) 的共同肩和 \(r\) 肩 \(L^{-B}+a/E\)，以真 \(m|A-n\) 及移位约数高矩、中心的真调和矩计，不在 Fourier 末端按每一频重付肩。剩有限个槽的光滑实帽可按相对紧的对数参数分离，任指定阶导数的损失均为固定对数幂；所需素数 S–W 只用于此前真实未扭素段。真素的硬区间和彼此次序可在整数上保留；三枚右素的排序只在外标签。

置 \(C_0=XZW,\ C=\delta C_0,\ T=Y_0/\delta\)。当 \((r,A)=1\) 时，\(m=ab r\)，实际第 \(u\) 行为
\[
  1_{(C,m)=1}\sum_u F(u/T)
       \left(1_{u=A\bar C\bmod m}-1_{(u,m)=1}/\phi(m)\right).       \tag{1}
\]
此式亦定义在人工的 \(r\) 非单位上。用 \(\sum_{h|(r,A)}\mu(h)\) 返权：在 (1) **还未剪任何频率**时付 \(h>A^{.00010}\)，正项有 \(h|Cu,\ m|A-Cu\ne0\)，按 \(h|A\) 及整 \(Cu\) 的真倍数、除数计，负中心另以 \(h|r\) 的逆密付。写 \(r=hR,\ D=abh,\ m=DR,\ R_0=E/(ah)\ge A^{.021586-o(1)}\)。\(D,C\) 互素，但绝不要求 \(R,D\) 互素。真 Poisson 在 (1) 的零频恰为零；所有非零频负 Ramanujan 项相对自然 \(T/m\) 至多 \(A^{o(1)}/T\)，用 \(\sum_{0<|n|\le H}|c_m(n)|\le2H\tau(m)\) 及 \(H\asymp Q_0/T\)。正频与负频均保。互反、再在 \(R\) 的真 \(C\)-单位类 Poisson，原余量为下表之和加 \(O_*\)：
\[
 {\cal G}=\frac{T}{DC}\sum_{\alpha\ne0}\sum_{k\in\mathbb Z}
 \widehat\Psi_\alpha(kR_0/C)\,S(-A\alpha\bar D,k;C),\quad
 \Psi_\alpha(v)=\frac{W(v)}v\widehat F\left(\frac{\alpha T}{DR_0v}\right)
                    e\left(\frac{A\alpha}{CDR_0v}\right).              \tag{2}
\]
外面仍合所有真实六素、\(\delta,j,c,h\) 与各自原权。变换号约定 \(\widehat F(\xi)=\int F(t)e(-t\xi)dt\)，第一互反的有限号负、实号正。\(CT\asymp_{\log} A\)，故在自然带 \(|\alpha|\le (Q_0/T)A^{o(1)}, |k|\le(C/R_0)A^{o(1)}\) 尾快速，\(\log_A(Q_0/T)\le.286020+o(1)\)；用任小固定幂截尾及足够阶分部亦可。\(k=0\) 的 \(c_C(A\alpha)\) 按 \((A,C)\le\delta\) 和上述真倍数平均，相对 \(T/D\) 仅 \(A^{q-1+o(1)}\le A^{-.438702+o(1)}\)，允许先限 \(\alpha\) 任子集。

就 Kıral–Young Prop. 2.6 的两尖点而言，这是级 \(DC=abh\delta\,t_1t_2t_3 XZW\) 在 \(\infty,1/C\) 的一枚真模 \(C\sqrt D\)；例如取固定 \(w_*\in C_c^\infty((1/2,3/2)),w_*(1)=1\)，写 \(S(-A\alpha\bar D,k;C)=\sum_{(v,D)=1}w_*(v)S(-A\alpha\bar D,k;Cv)\)。这里 \(\bar D\) 随各自模取逆，唯一实际项为 \(v=1\)。标准几何的 \(1/(Cv\sqrt D)\) 以相同 \(Cv\sqrt D\) 乘回，Bessel 自变量为 \(4\pi\sqrt{|A\alpha k|}/(Cv\sqrt D)\)；完整 Kuznetsov 的试验仍含 (2) 的真 \(\widehat\Psi_\alpha\)。这是明确几何识别，下述估计不靠把稀 \(v\) 捏作长模区。

### 2. 整 \(k\) 圈后，完整低 \(\alpha\) 以及六枚真实大素各自的 \(\alpha\)-进程

令 \(H_0=A^{.2220}\)，取偶 \(C_c^\infty\) 的 \(\omega\)，在 \([-1,1]\) 为一、支撑 \([-2,2]\)。暂把 (2) 反到第一 Poisson、保原整 \(R\)；此时唯一有限相是 \(e_m(A\alpha\bar C)\)。先付 \(\omega(\alpha/H_0)\) 的全部 \(\alpha\ne0\)。继付 \(\rho|\alpha\) 的完整剩高带 \(1-\omega\)，其中 \(\rho\in\{X,Z,W\}\)；真自然带上没有两枚相交。固定 \(\delta\) 以及被消掉的真 \(\rho\)，令 \(g=(A,m)\mid A,\ g|r,\ m'=m/g\sim M=Q_0/g\)。单位端写 \(C/\rho=\delta d s\)（无 \(\rho\) 时用 \(C\)），真实 \(x_0=(A/g)\overline{\delta d}(m')\) 是单位；各 \(d\) 的积长 \(D_0<m'\)，所以固定真 \(m',g\) 后 \(d\mapsto x_0\) 注入、素标签只有除数软重。原每个 \(m\) 的所有 \(a,b,h,R\) 标签也是 \(A^{o(1)}\)。这里 \(g\le e,\ M\ge A^{\pi-o(1)}\)。\((s,A)=1\) 还原所有 \(s\) 与 \(g\) 处的真单位孔；其它 \(s\) 的模孔就是 \((s,m')=1\)。\(X\) 在 \(d\) 或被固定的 \(\rho\)，可能与外小素相等的门就在外端；其余原左右尺度严格分离。原可分实帽在 \(m/Q_0\) 和 \(n'/H'\) 取共同 Fourier 分离，在低帽或 dyadic \(n'\) 上用导数的对数幂界，故
\(\sum_{s,n'} b(s,n')e_{m'}(n' x_0\bar s)\) 的一张列不依 \(m',x_0\)；并非给每个采样点另挑有利表。\(n'=\alpha/\rho\) 或 \(\alpha\)，\(s\sim S,\ |n'|\lesssim H'<S\)。

#573(1) 的 \(m=2\)（阶数，与物理模 \(m\) 不同）及最多 \(M D_0\) 个样本给重复四范 \((M^2+S^3H')(SH')^2 A^{o(1)}\)。对固定被消的素，和自然 \(T D_0 S\) 比，原 \(T/m\) 前因及采样三四次方共同给
\[
 \frac1g\left(\frac{M (H')^2}{D_0 S^2}
                 +\frac{S(H')^3}{D_0 M}\right)^{1/4} A^{o(1)}
 \le\left(\frac{Q_0 (H')^2}{D_0 S^2}
                 +\frac{S(H')^3}{D_0 Q_0}\right)^{1/4} A^{o(1)}.       \tag{3}
\]
若已固定 \(\rho\) 再合真实 \(\rho\)-人口，\(\rho T D_0 S\asymp_{\log}A/\delta\)。\(g|A,h|A,\delta,j,c\) 的损失均已按实际整量软重；没有 \(A^{.04}\) 枚 \(a\) 再乘。两项在开根前的独立真实角，列为
\[
\begin{array}{c|cc|c|rr}
 &d&s&\log_A H'&1&2\\\hline
 \text{整低频}&XZ&W&.2220&-.002434&-.053800\\
 \rho=X&Z&W&q-y-x&-.040542&-.193956\\
 \rho=Z&X&W&q-y-z&-.149998&-.412868\\
 \rho=W&X&Z&q-y-w&-.149998&-.442932
\end{array} .                                                        \tag{4}
\]
每处用同一 \(w=1-x-y-z\)。当 \(d\) 或 \(s\) 是两素积可并同值，界为除数软重。

再付 \(\ell=t_i|\alpha\) 的整高带。固定该枚真 \(\ell\)，实际模改为 \(m_1=m/\ell\)，\(\ell\nmid m_1\) 因三右素互异且 \(e<\ell\)。\(Q_1=Q_0/\ell,\ g=(A,m_1)\mid e,\ M=Q_1/g\ge A^{.332080-o(1)}\)。这次取 \(d=X,\ s=ZW,\ H'=Q_0/(T\ell)\)，\(d<M\)。\((X,\ell)=1\) 仍在外，\(Z,W\) 尺度不触 \(\ell\)。同样真样本，用 #573(1) **阶数 1**，相对于每固定 \(\ell\) 的自然 \(T X(ZW)/\ell\) 的平方，比至多
\[
  A^{o(1)}\left(\frac{Q_1 H'}{X(ZW)}+
                       \frac{(H')^2}{X Q_1}\right),
  \qquad\log_A\text{两项}\le-.209504,\;-.321396+o(1).                 \tag{5}
\]
\(g\) 的两项分别从 \(M=Q_1/g\) 带 \(g^{-2}\) 得。求 \(\ell\sim S_i\) 的 \(1/\ell\) 仅调和。无两枚保留大素的积可除自然带非零 \(\alpha\)，因为最小积 \(>A^{.3320}\)；如保无限 Fourier 尾，先在 \(|\alpha|>A^{.30}\) 用形状的快速衰减，代两份全光滑式的尾同样任小。故 (4),(5) 共同付的是一张表，所有交（含低帽）不靠删子图单调。取 \(-.00055\) 是这些实际模型首量的共同幂余。

### 3. 在同一高 \(\alpha\) 且六地单位的剩表上，还三枚左大素的全 \(k\)-进程

给任一非空命名子积 \(P|C_0\)，令 \(C'=C/P\)。\(P\) 方免，\((C',P)=1\)（\(\delta\) 不含大素），\(P|k,\ k=P k'\)。在 \((\alpha,C_0)=1\) 上真实局部 CRT 为
\[
 S(-A\alpha\bar D,Pk';C)
   =\mu(P)\,S(-A\alpha\overline{DP},k';C').
\]
对全 \(k'\) 反 Poisson，得新增真 \(1/P\)，实相仍为 \(+A\alpha/(Cm)\)，同有限负倒数合成 \(e_{Pm}(A\alpha\overline{C'})\)。只有 \((R,C')=1\)；被约掉的 \(P\) 从不碰 \(R\)（\(R\le 2E\)）。此后才展开 \((\alpha,C_0)=1\) 为 \(d|\alpha,C_0\) 上的 \(\mu(d)\)，\(d=d_c d_p,\ d_c|C_0/P,\ d_p|P\)。在高带上 \((\alpha,b)=1\) 可精确到任意小尾写成 \(1-\sum_{\ell|b,\ \ell\ {\rm prime}}1_{\ell|\alpha}\)；记 \(d_b=1\) 或选中的一枚 \(\ell\)，真实 \(m_b=m/d_b\)，不要求 \(a,r\) 互素。置
\[
 \alpha=d\,d_b\, n',\quad
 m^\sharp=(P/d_p)m_b,\quad C^\sharp=C/(P d_c),\quad T^\sharp=P d_c T .
                                                                         \tag{6}
\]
有限相严格是 \(e_{m^\sharp}(A n'\overline{C^\sharp})\)。比较 (2) 当下的 \(T/(P m)\) 和 \(T^\sharp/m^\sharp\)：反 \(n'\)-Poisson 的完整**物理**样本只有 \(1/(P d\,d_b)\) 份，而非仅 \(1/P\)。为付高帽 \(1-\omega(d d_b n'/H_0)\) 分开两份完整 Fourier 级数；各自 \(n'=0\) 可原样随入（相减正好零），若单付每条仅 \(T/(P m)|\widehat F(0)|\)。\(\sum_{d|C_0,d_b|b}1\) 有界，按原 \(P\) 的真素调和计是自然 \(O(A^{1-.16605+o(1)})\)。

无帽的样本是原 \(F(u^\sharp/T^\sharp)\)，有低帽的是它和真平滑核在长度 \(d d_b m^\sharp/H_0\) 的卷积，两者上确界皆 \(L^{O(1)}\)。给 \(N'=C^\sharp u^\sharp\)，\(C^\sharp T^\sharp=CT\)，且 \(C^\sharp d d_b m^\sharp=Cm\)。由 \(\max(q-y-.2220)=.064020\) 可在共同
\[
             |N'|\le A^{1+.0650},\qquad
              N'= A\pmod{(P/d_p)m_b}                                  \tag{7}
\]
外付任意小尾（导数够多）。先枚 \(P,d_p,d_c,d_b\) 的真实素标签，若 \(N'\ne0,A\)，余左真素从 \(N'\) 的整除数读，余右真素、\(a,h,R\) 从 \(A-N'\) 的整除数读；正负 \(N'\) 均可。按 \(N'=A(P/d_p)\) 的整数数目 \(O(A^{1+.0650}/(P/d_p))\)，包括端点而无有效裸 \(+1\)，因 \(P\le C_0\ll A^{.725}\)。乘 (6) 的实权即 \(O(A^{1+.0650}/(P^2 d_c d_b))\)；\(\sum_{P\ne1}P^{-2}\ll A^{-.16605+o(1)}\)，另两命名子积的倒数各只调和。不能在先前的单个 \(\alpha\) 上声称此省。\(N'=0\) 强迫 \(b/d_b|A\)，余至少两枚原右素，故空；\(N'=A\) 则 \(C^\sharp|A\)，凡未约的左真素皆禁，余大左标签已由 \(1/(P d_c)\) 调和付，右模及原整数标签至多 \(Q_0 A^{o(1)}\)，亦足。取各非空 \(P\) 的整容斥、减自身 \(k=0\)（§1），得到三处全 \(k\) 进程合在同一 \(\alpha\) 剩表上为 \(O(A^{1-.100+o(1)})\)。

综上，\(\mathcal T\) 与 (2) 上的 \(k\ne0,\ (\alpha,bC_0)=1,\ (k,C_0)=1\) 及真实平滑高带 \(1-\omega(\alpha/H_0)\) 的**单一有号总和**相差 \(O_*\)。这是四左/三右原真首量的同一具体六真素表示；没有估 \(k\) 在 \(b\) 上的高次或普通非零双边密集的一阶相，也没有逐本征态投影。

---

## 31.16 双右素：在完整原 e 上三个部分 Fricke 号的同母有号比较
固定充分大的偶数 \(A\)，\(L=\log(2A)\)，写 \(O_*=O_J(AL^{-J})\) 对每个固定 \(J\)。起点是 [原 PQ 两素与真硬窗](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5073-L5080) 和 originalalternatingright （AR，07:03:05.087582Z）(1)–(7)。\(X,Y,Z,W,p,s\) 为原真素，\(p<s,\ n=XYZW,\ Q=pse,\ (nQ,A)=1,\ A^{63/64}+O(1)<n<A-\lfloor A^{63/64}\rfloor\)。\(D_Q(n)=1_{Q|A-n}-1_{(Q,n)=1}/\phi(Q)\)，\(F(e)\) 是不含原 \(-\mu(e)\) 的原有号行；真 \(\log(YZW)\log(ps)\)、所有原标签、窗及端点仍在。独立原格
\[
 (x,y,z,\pi,\eta)=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\quad
 w=1-x-y-z,\quad q=\pi+\eta,\quad i=\log_A p\in[.166050,.172850]
\]
用尺度代表，可有一致 \(o(1)\)。本稿不把 \(e\) 写成小整乘大素，不用全轴之外的任意试验。书面输入为 AR、originalfrickeswitch（FS，06:41:33.644731Z）所引精确谱式和 [#417](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)、[#307](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 的书面分析结果，并非 Lean 定理。

### 1. 新的同一原 e 的父与确切结论
在 \(i\le.16778\) 可选 \((K',K)=(p,s)\)；在 \(i\ge.16760\) 可选 \((s,p)\)。覆盖原全宽；例如在 .16770 拼接。交窗为两种各自完整的选择，**不在一个谱和上任取两种**。\(K'\) 是唯一将移动的原真右素，\(K\) 仍为真实素。令 \(B_+=\lfloor A^{.1625}\rfloor\)（移动 \(p\)）或 \(\lfloor A^{.3233}\rfloor\)（移动 \(s\)），\(M_+(k)=\sum_{a|k,\,a\le B_+}\mu(a)\)。在 AR(1) 的同一个 \(\ell^1_e\) 误差下可把 \(K'\) 换成 \(M_+(K')\)：只需补 \(A^{.0030}<a\le B_+\)。此时 \(r=K'/a\ge A^{.003422-o(1)}\)（短 \(p\) 情形更是 \(.003550-o(1)\)），所以 \(g=\min(a,r)\) 的**每个**真实档都在 AR §1 的原 (2),(3) 证书内。先按 \(a\) 的实际大小选明两列及 \(\mu(a)\) 所在列，照该处在开正平方前分离积窗、次序；\(e\) 只进一列。这不是把需要 \(K'\gg B^3\) 的 Vaughan 恒等式直接拿到 \(B_+\)。

保真 \(X,Z\)，令 \(Y,W\) 如 AR §3 先各由真素改为 \(z_0\)-粗数（\(z_0=\exp(L/\log^2(2L))\)）；保两个原粗表的容斥短积 \(\delta_1,\delta_2,\delta=\delta_1\delta_2=A^{o(1)}\)。写
\[
 C=XZ,\quad \mathcal B=KXZ,\quad K'=ar,\quad
 r=hR,\quad h|A,\ h\le A^\epsilon,\quad \epsilon=10^{-6},\quad
 \mathcal N=\mathcal B\,e a h\delta .
\]
各真素原根在不同尺度：保 \(s\) 时 \(s>Z\)，保 \(p\) 时 \(p>X\) 有固定幂。现在 \(a\) 不再自动与 \(\mathcal B\) 互素；先在原完整物理差去 \((a,\mathcal B)>1\)。若 \(\varpi|a,\ \varpi|C\)，两物理项皆零；若 \(\varpi=K|a\)，真模含 \(\varpi^2\)，正项在 \(0<A-n\ll A\) 先数 \(\varpi^2\) 的倍数再用两移位除数矩；中心有真 \(1/\varpi^2\) 调和税。合命名大素只损 \(O(A^{1-.1660+o(1)})\)。\(e\) 小于三素，**不要求 \((e,a)=1\)**。取如 AR 的 \(\mu(h)\) 扩张与两钟 Poisson，令 \(\mathcal T_C(e)\) 表示该级在 \(\infty,1/(Keah)\) 的两非零频 \((A\beta,\alpha)\) 与 \(W_{\delta C}\) 的完整混尖谱和。此处 \(a\) 走到新的 \(B_+\)，非 AR 原来短 \(B\) 的层族。右端的平滑选同一批原 \(K'=ar\) 的积函数，绝不留下依 \(a\) 所选的独立 \(r\) 子窗。每个 \(a\) 的端部整数误对原真 \(r\) 的一范给 \(L^{-C_J}+a/K'_{\rm sc}\)，\(\sum_{a\le B_+}1/a\) 谐和后留固定幂；同原 AR，先截物理两权的对数幂尾再估肩。左硬端在原 \(n<A-\lfloor A^{63/64}\rfloor\) 内作单侧平滑，故不引入 \(n=A\) 的新真命中。两端最终误在 \(\ell^1_e\) 中付。所有乘性短标的大小比较、硬模与完整 \(\mu(a)\) 和，都于把 \(a\) 合回时保真。

对任意给定的 \(\varepsilon_X(X),\varepsilon_Z(Z)\in\{\pm1\}\)，及常数 \(\varepsilon_K=\pm1\)，在同一级、同一频试验的三个**共同部分 Fricke 酉投影**中有
\[
 \sum_{e\ {\rm 原窗}}\left|F(e)-8\,\mathcal T_C(e)
 \big[\,w_X=\varepsilon_X(X),\ w_Z=\varepsilon_Z(Z),\
                             w_K=\varepsilon_K\,\big]\right|=O_* .        \tag{1}
\]
\(w_b\) 是原总级上的 \(W_b\) 号，旧空间不先误给为本原形的固定号；连续用其原酉重数空间。允许针对固定 \(A\) 选两张单素号表，不允许号表看 \(a,R,\alpha,\beta\) 或原任意另一槽。常数 \(\varepsilon_K\) 甚至可按 \(e\) 选，因为任一完整测试本身以 \(\ell^1_e\) 小；不宣称任意 \(\varepsilon_K(K)\)，部分几何要在 \(K\) 上用真正 S–W。(1) 含原未改的 \(-\mu(e)\) 及任一整体 \(e\) 测试。它没有把 \(F(e)\) 或最高新级本身断为小。

### 2. 八个实际几何，不在已绝对的频表上换符号
命名 \(H|\mathcal B\)。以 \(W_{\delta H}\) 代同一未裁谱试验的 \(W_{\delta C}\)，称 \(\mathcal T_H(e)\)。放 \(\Delta=\sqrt{C/H},\ u=\log_A\Delta,\ q_H=q+u,\ k_H=\log_A K'_{\rm sc}-u\)。精确换尖 [Kıral–Young Prop. 2.6, (2.13)–(2.14)](https://arxiv.org/pdf/1710.00914#page=5) 后
\[
 C'=\delta H,\quad Q'_0=(\mathcal B/H)eah,\quad
 m'=Q'_0v=m\Delta,\quad v=R/\Delta,\quad
 T'_i=\Delta T_i,\quad k=ahv .
                                                                        \tag{2}
\]
\(R/\Delta\) 只是试验的**实变量**，新几何另取全部合格正整数 \(v,\ (v,C')=1\)，不要求 \(v\) 与 \(Q'_0\) 互素。\(m'\sqrt{C'}=m\sqrt{\delta C}\)；标准 \(1/(m'\sqrt{C'})\) 的权还原为 \(T'_1T'_2/m'^2\) 及 \(\widehat F_i(\alpha_i T'_i/m')\)，俱无额外 \(\Delta\)。\(C'=1\) 若成为同尖也无新谱对角：在原共截的非零频表 \(0<|\alpha|,|\beta|<A^{.40}\) 上 \(\alpha\ne A\beta\)，两侧快降尾在各几何另还。

当 \(k_H<0\) 有固定余量，整个正 \(v\) 几何为空。其余一律先合该 \(H\) 的完整新几何、在**本格**重付 FS(3) 的两轴：\(\beta=0\) 恰零，\(\alpha=0,\beta\ne0\) 为 \(c_{m'}(A\beta)-c_{m'}(\beta)\)，负双非零均值也补。相对每行的 \(T'_1T'_2/m'\)，税 \(\lesssim (A,m')/T'_2+1/(T'_1T'_2)\)。这里 \((A,m')\le h(A,v)\)，非空整 \(v\) 倍档 \(\sum(A,v)/v\ll\tau(A)\)；\(\min T'_i\ge A^{.108507-o(1)}\)，\(1/e,1/a\) 及大素倒数和都真实。再还 \(h>A^\epsilon\)，命中须 \(h|n',\ m'|A-n'\ne0,\ n'=H Y'W'\)。包括 \(H=1\)，因原积帽 \(C(Y'/\Delta)(W'/\Delta)=n'<A\)；这时不靠 \(H\) 含任何素。中心有 \(h\) 的倒数，恢复 \((k,A)=1\)。已要求 \((a,\mathcal B)=1\) 的孔还在：恢复它时，\(\varpi|a,\varpi|H\) 的真和中心皆零；\(\varpi|a,\varpi|\mathcal B/H\) 仍在真实新模带来 \(\varpi^2|m'\)，按固定 \(n'\) 后 \(A-n'\ne0\) 的除数以及 \(1/\varpi^2\) 两票付。 \((a,\delta)=1\) 是 \((m',\delta H)=1\) 自然门；若不互素，原实单位差零。还容斥到两真 \(z_0\)-粗槽时，Bonferroni 余项在正/中心分别依真 \(\tau(n')^C,\tau(A-n')^C\) 高矩与多小素人口付，不能用点态的 \(A^\epsilon\) 去吞负对数。所需时还 \((n',A)=1\)：真实粗槽与 \(A\) 共大素 \(\varpi>z_0\) 的原一范/调和矩；命名真素一直与 \(A\) 互素。

所以在每个非空态上，可对原 \(a|k\) 完整求和，得到真正
\[
   M_+(k) R_{z_0}(Y')R_{z_0}(W')\
        D_{(\mathcal B/H)e k}(H Y'W'),\qquad
  Y'/\Delta,\ W'/\Delta,\ \Delta k\ \text{带原 }Y,W,K'\text{ 的积帽}.   \tag{3}
\]
\(e\) 的任意原系数**一动未动**。特别在给定 \(k,K,X,Z,e\) 后无其他 \(a\)-依赖；这是 \(1<k\le B_+\) 的有号整零、非逐小因子估计。原模总和与新项恢复都在完整 \(\mu(a)\) 上；高频/旧复制不能独立使用此零。

给出各真实 \(H\) 的上端核查（列按 \(1,K,X,KX,Z,KZ,XZ,KXZ\) 排）：
\[
\begin{array}{c|rrrrrrrr}
 K'=p:\ \sup k_H&-.053036&.112870&.030008&.195914&.084736&.250642&.167780&.333686\\
 \sup q_H&.782134&.616228&.699080&.533174&.644352&.478446&.561298&.395392\\
 K'=s:\ \sup k_H&.111176&.194976&.194220&.278020&.248948&.332748&.331992&.415792\\
 \sup q_H&.782134&.698334&.699080&.615280&.644352&.560552&.561298&.477498 .
\end{array}                                                           \tag{4}
\]
每个所用整零态 \(k_H\) 的**下**端在移动 \(p\) 时至少 .028268、移动 \(s\) 时至少 .105886。前者 \(H=1\) 真空，\(K,X,Z\) 三态整零；后者 \(1,K,X,KX,Z\) 五态整零。\(K'=p\) 时 \(KZ,KXZ\)，\(K'=s\) 时 \(KXZ\) 的 \(q_H\le.478446\)。在 (3) 上写非主单位角色的真导子 \(f\)，\(m'=bf\)；分 \(Y'\) 与 \(HW'\)。各自保 \((\cdot,b)=1\) 的完整列，真模右标签含 \(M_+(k)\) 的除数幂先于取范截去正/负两张尾。\(f>L^{C'}\) 乘法大筛为 FS(7)，关键 \(f/\sqrt{A}\) 小；小 \(f\) 仅用真粗 \(Y'\) 的有限容斥 S–W，带原外单位孔，见 FS §3。\(X,Z\) 的两张任意实符号只在命名素块上；此处不向粗槽加任意点权。

还各有**一个**非原态超过方根，均在同 (3) 直接付款。移动 \(p\) 时 \(H=KX,\ K=s\)；左短素 \(U=K\)，其余 \(XY'W'\)。右三列 \(l=Z,\ r_0=e,\ s_0=k\)，各可带各自完整权。置 \(\nu=\log_AK,\ \sigma=k_H,\ b=\nu+\eta,\ f=\nu-z,\ t=b+\sigma+q_H-1\)。AR(3) 的八个严格条件在本例的上端按该式次序为
\[
 -.056228,\quad -.134149,\quad -.014455,\quad -.287107,\quad
 -.14463066,\quad -.1145545,\quad -.122516,\quad -.072443 .            \tag{5}
\]
这里两次平方在 \(K\) 用真 SW，实际共因只按 \(\Delta|r_i s_i\) 归真整列；没有把 \(e\) 或 \(k\) 弄成素。高段移动 \(s\) 时 \(H=KZ,\ K=p\)；取真 \(U=K\)，其余 \(ZY'W'\)，右外 \(l=X\)，内合完整 \(ek\)，所以 \(f=i-x\in[.001492,.006762]\)，\(v=i+\eta+k_H,\ t=v+q_H-1=2q-1\)。AR(2) 十个真实上端为
\[
 -.001492,-.036730,-.312725,-.1406975,-.0972055,
 -.1529815,-.122516,-.045004,-.166088,-.141150 .                       \tag{6}
\]
也可在 [#417(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的原保守框内验。此时 (5),(6) 所需的 \(K\) 只带固定常号及可由分部求和去的实帽；积帽中的 \(\Delta\) 含 \(K\) 不妨碍此点，先用原对数厚肩作共同积坐标 Fourier 分离再限制到对数频，原真模中心与正项的绝对总量为 \(A L^{O(1)}\)。给 \(m'\) 后 \(k,e\) 的表示数只由除数矩吸收。表(4)–(6) 均在各原独立尺度的两端与对应 \(i\) 端按共同变量代入仿射/凸函数；所列末位按实际值，不依独立放大共变的 \(u,q_H,k_H\)。

至此除 \(H=C=XZ\) 以外的七个完整态均为 \(\ell^1_e\) 意义 \(O_*\)。逐共同级先展开 \(\prod_{\varpi=K,X,Z}(1+\varepsilon_\varpi W_\varpi)\)。每个非恒项在刚估过的相同完整物理态上只多给允许的三枚单素实号，且与 \(a,k\) 无关。故 (1) 成立。

### 3. 这一共同投影能保哪些真实完整谱来源
不能把 AR 在短 \(a\) 上和原 \(H=C\) 上的全部旧级界直接遗传给 (1)。逐个上面 8 种 \(H\)，先取真实新级 \(L_f=t_0T\asymp\mathfrak L=A^\ell,\ T|\mathcal B,\ t_0|e M_s,\ M_s=a h\delta\)。 \(H_f=H/(T,H)\)。AR(6),(7) 的同级旧复制与同谐测度证明现在用 \(W_{\delta H}\)：在 \(\varpi|H_f\) 才交换两复制；非大素用 [Young §8.5](https://arxiv.org/pdf/1710.03624#page=26) 的实际正交旧类、\(W_\delta\) 在它上酉，\((A,M_s)\le h\delta\)。原 \(a\) 变长也不多 \(B_+\)：给 \(a,h,\delta\) 先用 \(t_0/(eM_s)\) 的完整 \(e\) 和 AR(7)，再合 \(1/a\)。固定 \(H,T,L_f\) 档的**完整旧复制**估计仍为 AR(6)，把 \(C_f\) 换成 \(H_f\)，首项 \(\mathcal Q\sqrt C\) 不变，因 \(A^{q_H}\sqrt H=A^q\sqrt C\)（按同一真实新旧实尺度亦等）。所以在同一投影下，所有 \(\ell\le.21750\) 的 hol、所有 \(\ell\le.10820\) 的两号 Maaß（含互补）都付：第一项用 \(\theta=0\)，第二用 \(7/64\)，且 \(H_f^{\theta-1/2}\le1,\ q+(x+z)/2-1\le-.217866\)。取 \(A^{2\epsilon+o(1)}\) 仍有严格余量。在任一 \(H\) 上对该整族先估，再对八项作有界线性组合；不是向每个旧复制任加筛。

**连续全谱无需上面的高度截止。** 三枚一次真大素皆无真实连续新位；平凡中心角色迫新诱导级为 \(t_0=b^2\)（原始角色与其对偶实际同导子），\(T=1,\ b^2|eM_s\)；同一 \(b^2\) 内角色数已在该新级的联合连续谱测度 [Pascadi, Lemma G](https://arxiv.org/pdf/2404.04239#page=17) 与 AR(6) 中付，不重复数 \(\phi(b)\)。将 AR(7) 在此处单独重算：
\[
 \sum_{e\sim E}\sum_{\substack{b^2|M_s e\\b^2\asymp Z_0}}\frac{b^2}{eM_s}
 \lesssim \frac1{M_s}\sum_{b\ll\sqrt{Z_0}}(b^2,M_s)
 \lesssim \frac{\sqrt{Z_0}\ h\delta}{M_s}.                              \tag{7}
\]
首不等仍由真实 \(b^2/(b^2,M_s)|e\) 的非零倍数计数。对 \(d|M_s\)，写 \(c(d)=\prod_{\rho^\alpha\parallel d}\rho^{\lceil\alpha/2\rceil}\)，则 \(d|b^2\iff c(d)|b\)，相应 \(d\#b\ll\sqrt{Z_0}\,d/c(d)\)。因 \(\mu(a)\ne0\)，\(a\) 方免，每素赋值 \(v_\rho(M_s)\le 1+v_\rho(h\delta)\)，故 \(d/c(d)\le h\delta\)，即使 \(e,a\) 有共幂也有效。多的 \(h\delta\le A^{\epsilon+o(1)}\) 单付；不能对通常新级擅缩平方根。将该票用于完整连续 Ar(6) 的 \(\theta=0\) 支，用 \(Z_0=\mathfrak L,\ \ell\le\eta+.3233+\epsilon+o(1)\)，相对 \(A\) 的上包
\[
 q+(x+z)/2-1+\ell/2-\tfrac12\log_A H+3\epsilon+o(1)
 \le-.02535+o(1)
\]
在 \(H=1\) 也严格为负。因此 (1) 的同一原 \(e\) 有号比较可真正去除这些低原级与全部连续，并非把另一个父的已付部分与它求交。其余未受控的高新级、(1) 所选的普通未扭有号总值及冻结命题仍开。
