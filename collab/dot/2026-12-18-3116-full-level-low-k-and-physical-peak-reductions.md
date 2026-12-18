# 31.16 full-level low-frequency splits and genuine physical peak reductions

18 December 2026, 10:34 China-time batch. Frozen reference: [endpoint-dispersion #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5cde371d12f8a39f4681a1241292b40035bdb077). Previous checked batch: [10:04](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/03c30b9181fdabcefa1ffbe44bbe04d044e293a5). Results below are independently verified analytic estimates with the stated written inputs, not a Lean formalization or a proof of the frozen target.

- **PQ / two-prime 31.16.** In the original physical \(r\)-trace, including top \(h,k\), the ordinary part of each real Fourier direction is now paid. What remains at each true point is the same \(y,v\) at which all four clocks are large on both of their own lines; separate degree restrictions do not multiply. A second, exact reduction chooses one real integer parameter globally by a variance bound and retains the complete short-inverse table and its true weights. This is a quantitative reduction, not a bound on that remaining table or on an arbitrary exact spectral projection.
- **PQR / three-prime 31.16.** The genuine two-outer-prime lift gives a full-level signed bound for all actual \(h\) at \(J/F\le A^{-.0075}\), even when the expanded \(U\) shares a prime with the outer product. A separate true second-Petersson-Bessel average pays the full-level holomorphic term, and so on this low-\(k\) window the two same-sign holomorphic and Maass sums can actually be stated separately. For the highest isolated exact \(L\), the low-\(k\) full-level estimate only descends after all same-window proper terms are separately paid, as in §B.1. No general highest exact mixed-spectrum claim. 
- **First box / native QP.** The enlarged positive physical comparison has genuine output-ratio bounds (short coordinate or short product), with the true long ratio still open. In a separate native inverse-clock table, the true \(t\)-output equality (and the specified entire sparse \(t\)-graphs) have been repaid from the original Gauss source and genuine unweighted averages, with same-\(\xi/u\) intersections handled separately. It is not a transfer of the earlier prime-response graph or of a cut on both old \(h,k\) clocks. 

**Counterpart coordination:** [reviewed peer handoff at 236be742](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/236be7426b18f8ab584aeab8b7c3368feb2b0a0c/collab/dot/2026-12-17-evening-proof-handoff.md). The independent retained-primal maximum-additive complete \(S_c\) chart now pays the specified large mark-gcd and top-\(G\) auxiliary factors, with the two \(p\mid\ell\) choices requiring different \(e_0\) thresholds, .226 and .347. Neither is the genuine low auxiliary or generic small-gcd signed term. On #478's clean restored holomorphic same-cusp chart, the shared moduli, lower transported dual, small nonleading terms and deep \(X\le A^{-.116}\) weight-two leading term are paid in their stated scopes; the ordinary intermediate/transition and other spectra remain. The sampled primitive fourth moment on the separate factored-ell linear chart is a conditional target, not a new proved moment. The peer now pays its actual repeated-right and complete \(n=0\) parts on that particular enlarged positive sampled-fourth comparison; the four-distinct nonzero opposite-cusp family remains unresolved. Their new local frequency-axis estimate applies on the clean, coprime-\(u\) same-cusp transition geometry itself; the generic four-unit transition remains open. None is transferred to the physical or spectral comparisons below.

## A. PQ double-peak reduction and common integer sampling

### A.1 · 真顶 k、全 h：四个真实 r 短钟桶的整正二能量；原普通 Fourier 输出全付，稠密大峰仍开

接 ellu01cusp (1)–(4)、ellfullshortmaass §2、ellwidek (1)–(4)，同一固定大偶数 A 及 16 个 PQ 关联角。本稿仅用原 U 正扩后仍为真素的 r；不换成均匀假 r，不再抽样。$U\asymp N$ 为光滑正父的整数，$r,s_i\asymp S$ 真素，$Q=\prod s_i$、$0<|j_i|\lesssim H$、$K=SH,\ P=N/F,\ \mathcal B=N^2S^4$。四色内素可各取不同颜色，第五色的 r 与之相异；全异用原有限颜色平均。$\lesssim$ 容任意足小的软幂。本稿涉及的相对预算皆为这个四钟平方量。

#### 1. 未改的真实 $r|\Lambda$ 和一层完整 Fourier

取原一份固定 $\pm k\asymp J$, $1\le J\lesssim F$ 及任意真实 $h=\Lambda/r$ 符号或 dyad $|h|\asymp Y\le S^2H$；可不截 h，亦含此前未付的 $J\sim F,Y\sim S^2H$。按 ellwidek §1 的精确实分解：在 $r|\Lambda$ 以外也以光滑 $\Psi(\Lambda/(rY))$ 定义，紧比 $(Q/S^4)/(r/S)$ 先 log-Fourier，$\rho=\Lambda/Q$ 的实 Fourier 只在单 s,j 钟添 $e(\theta j/(\eta s))$, $\eta=Y/S^3$。各固定模式的真实 $b^i_{s,j}$ 有界、独立 $U,r,y$；对 $s=r$ 的真孔原位保留。可有可积实包、原素 s 的算术有色权、原 r 的独立有界权；物理单钟点态需原 j 的光滑共同帽。以下先逐同一共同模式，再以绝对可积上界还原。符号调换可共轭或把 j 换为 $-j$，以下记总条件为 $\eta_1+\eta_2=\eta_3+\eta_4$。

在每个真 $y\bmod U$ 单位和每个 $\alpha\in\mathbb F_r$ 定义
\[
 B_i(\alpha)=\sum_{s,j:\ j/s=\alpha\ (r)} b^i_{s,j}\,e_U(yj/(rs)),
 \quad L_i(v)=\sum_\alpha B_i(\alpha)e_r(v\alpha),\quad
 E_i=\sum_\alpha |B_i(\alpha)|^2={1\over r}\sum_{v(r)}|L_i(v)|^2.       \tag{1}
\]
所有 $s$ 在 $Ur$ 处单位，$0<|j|<r$，所以 $B_i(0)=0$，但 $L_i(0)$ **未**擅删。$W=W_{U,J}(y)=(P/U)\sum_{k}\psi_\pm(k/J)\widehat w(Pk/U)e_U(-Ak/y)$，真 $|W|\lesssim J/F$。由 additive 正交，ellu01cusp (3) 在这份 h,k 帽的真实几何精确写为
\[
 \sum_{U,r,y} W\ {1\over r}\sum_{v(r)}
       L_1(v)L_2(v)\overline{L_3(v)L_4(v)}.                             \tag{2}
\]
已约去的实模式外标量各有真有界权；$y$ 只取 U 单位。$v=0$ 正是有限位全聚合 $r|\Lambda$ 的 $1/r$ 参考，不声称全采样都是 (Ur) 单位。记 $d\mu=\sum_{U,r,y}|W|$（同一固定帽的外有界权取正包）。ellwidek §1–2 在这个正权下已给每个完整单钟
\[
 {1\over\mathcal B}\int {1\over r}\sum_v|L_i(v)|^4\,d\mu
 \ \lesssim\ (J/F)(H^2/S+H^3/N^2)+1/F+1/N\ \lesssim A^{.006734+o(1)} .
\]
具体 $v\ne0$ 为原 $Ur$ 单位正四范 #573(m=2)，$v=0$ 逐原光滑 j 的真非零除数读 s 给 $O(S)$，$\sum_y^*|W|\lesssim P$ 在 $U\nmid A$，$U|A$ 另仅除数多个各 $O(PJ)$。这并非由仅完整 signed (2) 的标量界导出绝对四范。

#### 2. 真每一行的 r 均方再作一次平方

有这份更小的**正**量，适用于全部真 J,Y：
\[
 \boxed{\quad {1\over\mathcal B}\int E_i^2\,d\mu
 \lesssim {H^2\over FS}(1+J/N)
        +{J\over F}\left({H^2\over S^2}+{H^3\over N^2}\right)
 \ \lesssim A^{-.040182+o(1)} .\quad}                                   \tag{3}
\]
证：开 $E_i$ 只在 (1) 的相同 $\alpha$。真 $s=t$ 时 $j=k$，整同位为 $\sum|b_{s,j}|^2\lesssim K$；它不是逐 $(r,U,y)$ 另给一个 $1/F$。其平方按刚才 $\sum_y|W|$ 和真实 r 个数合：$(NP+PJ)S K^2/\mathcal B$ 恰 (3) 首项。异 $s,t$ 时
\[
 m=st,\quad n=jt-ks\ne0,\quad r|n,\quad z=n/r,\quad
 (z,m)=1,\quad 0<|z|\lesssim H,\qquad
 e_U\!\left({yn\over rm}\right)=e_U(yz/m).
\]
$n=0$ 会迫大真素 $s|j$，不可能；$s,t,r$ 两两不同，模 s,t 的 $n$ 各真单位。固定 $r,m,z$，$st=m$ 有至多两种顺序，$j(t)$、$k(s)$ 的读法准确为 $jt=n\bmod s,\ -ks=n\bmod t$；原短窗唯一。故合列 $\gamma_{r,m,z}$ 的平方不超过常数乘实际系数二能量；合所有 $r,m,z$ 时，给定 $(s,t,j,k)$ 的非零整数 n 仅容除数多个 r，得 $\sum_{r,m,z}|\gamma_{r,m,z}|^2\lesssim K^2$。这是同一出现 r 的整票，不给每个固定 r 一张 $K^2$ 后再合 S。

固定 r 的异位部分是 $\sum_{m,z}\gamma_{r,m,z}e_U(yz/m)$。只对其**完整正平方**先包 $|W|\lesssim J/F$。取 $V'=S^2/H$：每真 $y(U)^*$ 有 $\gg V'$ 个整数代表 $y'=y+Ub,\ 0\le b\le V'$；$\gcd(U,y')=1$。用
$e_U(y'z/m)=e_m(-y'z/U)e((V'z/m)y'/(UV'))$，$|V'z/m|\lesssim1$，$0\le y'/(UV')\ll1$，按共同后一实变量 Fourier 得可积包，行实模一在整平方外，内 $\gamma$ 只乘统一有界的 $m,z$ 帽。对于 $m=st$ 在有限直线的 $f_m([U:y'])=\sum_z\gamma_{r,m,z}e_m(-zy'/U)$，任地非有限补零（$m$ 位不适用的行原为空）；$z$ 在两处真单位使每个有限坐标含附无穷点在内的和都零。每个 m 的 $z$ 互异模 m，故 $E_m(f_m)\le\sum_z|\gamma_{r,m,z}|^2$。对原始整数方向 $(U,y')$、形变 $\operatorname{diag}(\sqrt{V'},1/\sqrt{V'})$、半径 $O(N\sqrt{V'})$ 用 [#571(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md#L35-L45)（球内原正射线权有常下界）。除去真实代表重数 $V'$ 给 $(N^2+S^4/V')\sum_{m,z}|\gamma|^2$。此处 **m 只有两枚素数**，$\tau(m)^2D_{\omega(m)}$ 软；不对所有整数 U 的对偶范误称阶乘逐 U 一致软。因原相位求和先对每真 r 自身，r 可有真颜色和固定标量。合回得 (3) 次项，整 $E_i^2$ 用 $|D+O|^2\le2|D|^2+2|O|^2$，不从有号四迹任删交。$3h_0-2\nu\le-.040182$，$2h_0-\sigma-f\le-.040808$。

一般单侧判据（不需下节）：常见限制是第一对的 $n/m=j/s\pm k/t\pmod r$ 落在某个 $\lambda(r)$（$n=jt\pm ks,\ m=st$），其系数另乘 $M_{r,s,j,t,k}$，每固定真标签至多 $L$ 个 r 非零（或总二能量 $\lesssim L K^2$）。这不要求固定 $\lambda$；对每 $r,\lambda$，$z=(n-\lambda m)/r$ 整且在 m 本原，$z/m+\lambda/r=n/(rm)=O(H/S^2)$。联相中的 $\lambda$ 是此真格的固定整数代表，先提出两份全行纯相 $e_U(y\lambda/r)$ 以及互反后的 $e(-y'\lambda/(Ur))$，其余实因子仍能以上述 $V'$ 和共同 Fourier 包分离；每 m 的所有 z 在长 $O(H)$ 的窗内并不碰模 m。合 $r,\lambda$ 的整侧能量即至多 $L (J/F)(N^2+S^2H)K^2$。与另一对用 (1) 的完整原四范 Cauchy，单侧 $L\le A^{.032}$ 有净省。例 $r|a jt-b k s$、非零 $a,b$ 不含任一真 s,t 且高度远小于 s,t，字面载体非零。这一扩展只容限制依第一对及固定的共同外标记，不把依另一侧未知真标签的掩膜塞进第一侧读除数。

#### 3. 直接作用于全部原 r 输出，而非仅一条差为零

任一时刻 $(U,r,y)$、总 $\lambda(r)$，把 (2) 的局部对阵写为 $(a,\lambda-a)$ 对 $(b,\lambda-b)$。令任意复矩阵 $M_{U,r,y,\lambda}(a,b)$ 在这些**真余类**间作用；可依当前整行及 $\lambda$，但同一余类中不再依选择了哪一组 $(s,j)$。以下是该完整新有号项本身的充分界：
\[
 {1\over\mathcal B}\left|\sum_{U,r,y}W\sum_{\lambda,a,b}
   B_1(a)B_2(\lambda-a)M_{U,r,y,\lambda}(a,b)
    \overline{B_3(b) B_4(\lambda-b)}\right|
 \ \lesssim A^{-.040182+o(1)}\sup\|M_{U,r,y,\lambda}\|_{\rm op}.          \tag{4}
\]
定时刻对 $\lambda$ 的两边 Cauchy：$\sum_{\lambda,a}|B_1(a)B_2(\lambda-a)|^2=E_1 E_2$；再对原 $d\mu$ 用四份 (3) 的 Hölder。故任一双向度 $A^{.039}$ 的有界同余图都可实际付。特别任两槽指定（即使真 r 各异）至多 $A^{.039}$ 个非零乘法比，只需重排/改号使两槽分别在两端；每个比行列度 1。其它**仅依四余类**的有界限制不增这两向度，故有限六选对与其交可用同一支逐项容斥；不能接外部真标签筛破坏桶内系数。未加图的原 $M=\boldsymbol1\boldsymbol1^*$ 有范 r，本式本身不付它。

更直接的原无图结论：对任 $\theta>0$、每实际 (U,r,y)，在 $|L_i(v)|\le A^\theta\sqrt{E_i}$ 的全部真 v，有
\[
 {1\over r}\sum_{\text{该区}} |L_i(v)|^4\le A^{2\theta} E_i^2.
\]
乘原 $|W|$，将另三份完整正四范连同共同实模式做 Hölder。因此 (2) 中**任一**真实钟是该处普通响应的整个并集（有限分区写成四张不交区；绝对值时可忽略额外条件）相对至多
\[
 A^{(2\theta-.040182+3(.006734))/4+o(1)}.                              \tag{5}
\]
取 $\theta=.009$ 得 $-.000495$，可守 .00045。剩项必须是**同一个真实 $v\in\mathbb F_r$** 同时使四个原物理钟各自超过其本行 r-均方根的 $A^{.009}$ 倍；逐时刻每个这样的输出集至多 $r A^{-.018}$ 个，由精确 Parseval，不乘四次密度。$E_i=0$ 的整行正好零。若原同一未分色未切 h 的正单钟四次方，不需其余三份正四范，单门可用 $\theta=.019$；不是在不同色的 h 实模式上也给 .019。

可选另一个有序版本：每时刻每个 $B_i$ 预删任意不超过 $A^{.018}$ 个原输入 $\alpha$（可事后选本行最大的），其 Fourier 四范的局部上界仍是 $A^{.018} E_i^2$：真峰至多 $A^{.009}\sqrt{E_i}$ 且 Parseval 不增。由同一 (3) 与四范三角，逐钟望远镜替换，费用同 (5)；换后再在其自身的真单钟 Fourier 上切普通响应，仍用原 $E_i$ 作参照，无假相互独立。这可使余输入每标号不超过 $A^{-.009}\sqrt{E_i}$ 且余输出仍要同 v 同时大；删输入之前/之后的输出不能混读。

(3)–(5) 只在当前原 $r|\Lambda$ 的未换模几何表示及其原实帽下成立；把 (2) 替为这张全真同时高峰余量后，完整连续、proper exact 层可按 ellwidek 在**未再切 r 余类或 v**的同一最初 h,k 帽上作原有扣还。不是把非谱对角选择偷当成一个已经逐 exact 分级的 n/k 投影。没有排掉 $rA^{-.018}$ 的顶峰：其剩余实际振幅、有号方向与原 $\mathcal B$ 因子全在，未证它们总小。

---

### A.2 · 同一完整原时刻的两向真钟峰：单位 $y$ 的真权与复合 $U$ 的整 Fourier 延拓分开

承 ellrenergy (1)–(5)，保持同一正扩的 $U\asymp N$ 整数、$r,s\asymp S$ 真素及实际 $r\ne s$ 门，$0<|j|\lesssim H$, $F=N/P$, $K=SH$, $\mathcal B=N^2S^4$。仍可用任意实际原 $k\asymp \pm J$（$J\lesssim F$）、$h=\Lambda/r$ 的光滑符号或倍段，特别包括两者全顶端。先如 ellwidek 把同一 $\Psi(\Lambda/(rY))$ 精确分出实模式与有界外标量，再逐模式取下列正范；不对一项 h-谱子空间强行施加物理筛。本稿**不先施** ellrenergy 的可选 r-输入删减。$\lesssim$ 容任意足小软幂。

#### 1. 反向的整物理二次均值

每个真钟（先省 $i$）于 $y\bmod U,\ v\bmod r$ 定义
\[
 L(y,v)=\sum_{s,j} b_{s,j}e_U(yj/(rs))e_r(v j/s),\qquad
 E_r(y)=r^{-1}\sum_v|L(y,v)|^2,\quad E_U(v)=U^{-1}\sum_y|L(y,v)|^2.       \tag{1}
\]
权 $b_{s,j}$ 有原真实帽和有限颜色；可有真 s 素算术权，j 仍有 ellrenergy 所用的共同光滑原帽。在全异的原有限颜色平均内令 r 取独立的第五色，与四内钟分开；若直接在此一钟不着色，其 $r=s$ 孔也正是下述射影函数某处分母非单位而取零。除这些真素门和可提出的有界外标量外，每个固定实模式的 $b$ 不依 $r,U,y,v$。右边的全 $y$ 仅以此式延拓有限 Fourier：原和与原 $W=W_{U,J}(y)$ 始终仅在 $y\in(\mathbb Z/U)^*$ 上，$U$ 可合数，不删非单位的输入 $j/s\bmod U$。$v=0$ 在本稿先按实际上一步的 $S$ 点态及 $1/r$ 归一整支绝对付：归一费 $\lesssim1/F+1/N$。后保 $v\ne0$，同时 $E_r$ 的定义仍含 0。

定 $U,r$，由全 $y$ 正交，$E_U(v)$ 中 $jt-ks=0\bmod U$。$s=t$ 强制 $j=k$，用到 $H\ll U$；令 $D_i=\sum_{s,j}|b^i_{s,j}|^2\lesssim K$（可含原 $s\ne r$），$O_i=E_{U,i}-D_i$。异素 $s\ne t$ 时
\[
        m=st,\qquad n=jt-ks\ne0,\quad U\mid n,\quad z=n/U,\quad
        0<|z|\lesssim SH/N,\quad (z,m)=1 .
\]
字面 $n=0$ 不可能，因 $s\nmid jt$。固定 $U,m,z$ 只有两种素顺序，$jt=Uz\bmod s$, $-ks=Uz\bmod t$ 在真实短窗中各唯一。故合入真实有号 $\gamma_{U,m,z}$ 后，$\sum_{U,m,z}|\gamma_{U,m,z}|^2\lesssim K^2$：各原 $(s,j,t,k)$ 的非零 n 只容除数多个整数 U，即便 U 合数亦然。这个总票不再乘 N。每 $r$ 须 $(r,m)=1$；$v'=Uv\bmod r$ 真置换单位，因为 $U<r$。从而
\[
 \boxed{\ \sum_{U,r}\sum_{v(r)^*}|O_i(U,r,v)|^2
       \ \lesssim\big(S^2+S^3H/N\big)K^2 .\ }                          \tag{2}
\]
证明：对定 U 的真异位正平方用
$O_i=\sum_{m,z:(m,r)=1}\gamma_{U,m,z}e_r(v'z/m)$。
取 $V''=NS/H$，每单位 $v'$ 有 $\gg V''$ 个整数代表 $b=v'+lr,\ 0\le l\le V''$；$\gcd(r,b)=1$。互反 $e_r(bz/m)=e_m(-bz/r)e((V''z/m)b/(rV''))$，两实变量实际有界，按第二变量 Fourier 分离带一致可积包。正扩方向 $(r,b)$，形变 $\operatorname{diag}(\sqrt{V''},1/\sqrt{V''})$、半径 $O(S\sqrt{V''})$。对每个 $m=st$ 的真有限坐标 $[r:b]$ 放 $\sum_z\gamma_{U,m,z} e_m(-bz/r)$，任一非有限处取零。$z$ 在两个真素均单位，故逐地连零补的无穷在内的和均零；所有 $z$ 互异模 m，真概率能量不大于 $\sum_z|\gamma|^2$（实模式后同理）。[原 #571(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md#L35-L45) 给 $(S^2V''+S^4)\sum_{m,z}|\gamma|^2$；除实际代表 $V''$ 再合 U 得 (2)。无穷补零保 $r=s$ 或 $t$ 原孔；不是将未着色依赖 $r$ 的其它权放进 #571 模函数。为恢复原模式只需可积实包和有界标量。

#### 2. 双方向真实普通幅，分别在正确的一边用原权

写 $d\mu=\sum_{U,r,y(U)^*}|W(y)|$；$|W|\lesssim J/F$，且 $\sum_y^*|W|\lesssim P$ 若 $U\nmid A$，否则 $\lesssim PJ$ 且这种 U 除数少。ellrenergy (3) 已在此同一张真实正表证明
\[
 \mathcal B^{-1}\int K^2\,d\mu\lesssim A^{-.040808+o(1)},\qquad
 \mathcal B^{-1}\int(E_{r,i})^2\,d\mu\lesssim A^{-.040182+o(1)}.          \tag{3}
\]
完整原四矩在 $\mu\,dv/r$ 下归一至多 $A^{.006734+o(1)}$。定 $\theta>0$，称单钟为 U-普通若 $|L_i(y,v)|\le A^\theta\sqrt{E_{U,i}(v)}$。其每行高低分别如下，不能对整个 U-均值套一份真 $y$ 稀度。

* 若 $E_{U,i}\le 2D_i$，则 U-普通钟的四次方 $\lesssim A^{2\theta}K |L_i|^2$。其原加权和先放大到完整 v，给 $A^{2\theta}K\int E_{r,i}\,d\mu$，由 (3) 的 Cauchy 得相对 $A^{2\theta-.040495+o(1)}$。
* 若 $E_{U,i}>2D_i$，则 $E_{U,i}\le2|O_i|$。此时才可将 $|W|$ 上包 $J/F$，把另一份 $|L_i|^2$ 加到全 y 并用 $U E_{U,i}$。因此真 U-普通钟的正四矩在这些 $(U,r,v\ne0)$ 上，由 (2) 相对不超过
\[
 A^{2\theta}\frac{J}{F}\,\frac{N}{S\mathcal B}
               (S^2+S^3H/N)K^2
       = A^{2\theta}\frac{J}{F}\left(\frac{H^2}{NS}+\frac{H^3}{N^2}\right).
                                                                            \tag{4}
\]
大括号十六角最坏 $-.040182$。两支合计，U-普通的一份正四范与 r-普通的一份正四范同预算。每个 $E_{U,i}$ 或 $E_{r,i}$ 为零的行（或列）本来全零。

由同一物理四钟的 Hölder，八种普通条件的并集相对原 $\mathcal B$ 至多
\[
        A^{(2\theta-.040182+3(.006734))/4+o(1)}.                         \tag{5}
\]
定 $\theta=.009$，最坏 $-.000495$。真 $v=0$ 已独付。**剩下的同一 $(y,v)$** 在每份原时刻 $(U,r)$ 中须同时满足四份
\[
 |L_i(y,v)|>A^{.009}\max\{\sqrt{E_{r,i}(y)},\sqrt{E_{U,i}(v)}\},
 \qquad i=1,2,3,4 .                                                       \tag{6}
\]
依各自精确 Parseval，此共同图逐真 y 至多 $r A^{-.018}$ 个 v，逐真 v 至多 $U A^{-.018}$ 个 y。不能乘这两个比例，也不能按四钟再乘；此处无任意输入端删后仍保反向射影计数的断言。这是未换模原有号几何在**同一张**未抽真表的归约。原 proper 与连续若需扣除，仍只在原未按 (6) 切的 h,k 光滑门上完成；(6) 本身不是 spectral projector。实际双向大峰图的有号贡献和原权尚未付。

---

### A.3 · 真 $r$ 输出均值：一个全局整数把原短 $\ell$ 同时送进 $U,r$ 两位

承 ellu01cusp (1),(3)、ellwidek (1)–(4)、ellrenergy 及 ellbipeaks。真 $r,s\asymp S$ 为各自原色素数，$U\asymp N<r,s$；$K=SH,\ P=N/F,\ \mathcal B=N^2S^4$。本文不是用一次抽样的误差支付抽后的有号主和。先给最贴近 #517 的原物理版本，再给**原来的全整数 $U$、实际 $h,k$ 原帽**的版本；后者不能只用素 $u$ 版本替代。以下 $\lesssim$ 含任意足小幂。

#### 1. 从哪一份原正范或原 $W$ 开始

在原 $\mathcal Y_4$ 的真正素 $u\sim N,\ u\nmid A$ 上，短 $\ell\asymp P$ 整数，原非负光滑帽 $w(\ell/P)$ 填的是 $x\equiv -A/\ell\bmod u$ 的一个 $u$ 位。真实 $r$ 位单位与整圈的差是 $v=0$；此一参考按 ellu01cusp §2 的 $S$ 点界、$\sum_\ell w\lesssim P$，相对 $\lesssim 1/F$。在完整真 $r$ 圈，四钟可带各自原可分权、固定有限素色和共同实参数，尤可都取同一正四次方。仍令
\[
 L_i(y,v)=\sum_{s,j}b^i_{s,j}e_U(yj/(rs))e_r(vj/s),\qquad
 x\equiv y\pmod U,\quad x\equiv Uv\pmod r .
\]
物理 $T_i(Ur,x)=L_i(y,v)$。真单位 $y$、$v\ne0$ 时以及 $v=0$ 降到 $U$ 后，原光滑 $j$ 钟均 $\lesssim S$；按 ellwidek §2 的非零整载体数 s 的除数，窗中心可由共同实 Fourier 模式移动，实际宽度不变。对 $\Lambda/r$ 的任一符号 dyad 先作 ellwidek §1 的同一实 Fourier 解耦，再用本稿；并非在各自选好的 $a$ 上交换这些模式。

一般 $U$ 父若固定一个非零原有号 $k\asymp\pm J$, $1\lesssim J\lesssim F$，$y$ 权不能擅换为非负初始 $w$。精确反 Poisson，记
\[
 v_{U,J}(l)=\frac{PJ}{U}\int_{\mathbb R}\psi_\pm(t)\widehat w(PJt/U)e(lJt/U)\,dt,\quad
 W_{U,J}(y)=\sum_{l\equiv-A/y(U)} v_{U,J}(l),\quad
 |v_{U,J}(l)|\lesssim_B (J/F)(1+J|l|/U)^{-B}.                         \tag{1}
\]
这里 $l$ 是有号整数，符号由原 Fourier 约定直接来自在 $l\equiv -A/y$ 的格上 Poisson。可限 $|l|\le (U/J) A^\epsilon<r$，其余按原标签多项式计数和任意 Schwartz 阶尾可忽略。$U\nmid A$ 时 $l\ne0$；令 $D=(U,A)$，则 $(l,U)=D$ 且 $l=Dl'$, $U=DU'$, $A=DA'$。每 $l'$ 最多 D 个单位 $y$；对 $l'\ne0$ 用 $\sum_{l'\ne0}(1+DJ|l'|/U)^{-B}\ll U/(DJ)$，所以逐 U 的整绝对 $\sum_{y,l}|v_{U,J}(l)|\lesssim P$。**每一**真 $y$ 的和也 $\lesssim J/F$，因余类中 $l$ 隔 U。若 $U\mid A$，原 (1) 在所有 $y$ 都是同一常数；将该真常数合为一个标签 $l=U$，从而 $(l,U)=D=U$、$l'=1,\ U'=1$，既不除零也不把这层的 $y$ 当稀，整层质量 $\lesssim PJ$；仅除数多个此 U。以下统一以 $\omega_{U,l}$ 表 (1) 的实权或 §1 首段的原 $w$，物理可算的 $\mu^+(U,y)=\sum_l|\omega_{U,l}|$ 正包；总 $(U,y,l)$ 质量 $\lesssim NP+PJ$。首段真实 $u,\ell$ 时 $\mu^+\ll1$ 和总量 $\lesssim NP$，即下式按 $J=F$ 的上界。

#### 2. 同一整数参数：先选真 $r$ 的移位，再取均方

对每个真 $U,r,l,y$，以 $a(r)$ 重新参数化完整的 $r$ 圈，取
\[
 v=\frac{a-A/U}{l}\pmod r,\qquad
 x\equiv y\pmod U,\quad l x\equiv Ua-A\pmod r .                         \tag{2}
\]
这是确切置换，$U,l$ 在 r 均真单位。取四个实际 $L_i$ 的原有号乘积（原共轭不变），乘 $\omega_{U,l}$ 及其它真实共同标量，合所有 $U,y,l$ 称 $Z_r(a)$；$Z_r$ 是一个真实 $r$ 周期复函数。未抽原量是 $\sum_r\overline Z_r$, $\overline Z_r=r^{-1}\sum_{a(r)} Z_r(a)$（横线在此只表均值）。原 $r|\Lambda$ 标量中没有下一步再除 r。各固定实模式下令
\[
 \Gamma=(J/F)(H^2/S+H^3/N^2)+1/F+1/N .
\]
以 $\mu^+$ 取的每一个**完整**单钟四范在原 $dv/r$ 下 $\lesssim\mathcal B\Gamma$：$v\ne0$ 用 $\mu^+(U,y)\lesssim J/F$、原完整 $Ur$ 的 #573(1) $m=2$ 和除数重；$v=0$ 用刚算的真实 $\mu^+$ 质量和四个 $S$。故
\[
 \sum_r\frac1r\sum_{a(r)} |Z_r(a)-\overline Z_r|^2
 \ \lesssim\ (NP+PJ)\,S^4\,\mathcal B\,\Gamma .                         \tag{3}
\]
在每个 r 的整行先用 $(U,y,l)$ 的加权 Cauchy，给总质量 $NP+PJ$；一份四钟乘积在每个真 $a$ 逐点 $\lesssim S^4$，另一份在各自 (2) 的实际置换后按四份完整正四范 Hölder。移位与斜率依 $U,l$ 完全允许，不能先把相同频率 $n/r$ 的每个 $U,l$ 复制当正交；(3) 本身已经把**同 r 同频**的所有实系数合入同一周期函数再用 Parseval。它也适用于前时刻删后仍逐点在这份绝对包内的原物理乘积，如八个真实大峰的共同指标。

将 $Z_r-\overline Z_r$ 在该真 r 周期作归一 Fourier，只余 $0<n<r$。不同 $(r,n)$ 的 $n/r$ 间距 $\gg S^{-2}$；对这些已聚合的频率用通常加性大筛的对偶式，得任一实际长度 $T$ 的整数区间
\[
 \frac1T\sum_{a\in I_T}
 \left|\frac1{\mathcal B}\sum_r(Z_r(a)-\overline Z_r)\right|^2
 \ \lesssim\ (1+S^2/T)(1/F+J/(NF))\,\Gamma .                          \tag{4}
\]
这只是样本方差上界，不对每个 $a$ 声称相应的逐点相消。取 $I_T=[S^2,2S^2]$，在 16 个真实 PQ 角，最坏主因子 $H^2/(FS)\le A^{-.040808}$，其它项更小，故可令所有需要的实际有限/对数个门及两端原正票在**同一个** $a$ 逼近于 $O(\mathcal B A^{-.016})$（坏比例 $O(A^{-.0088+o(1)})$）。共同实模式的实际带号量在 (4) 以积分 Minkowski 统一合，再选整数；不是逐模式选。若需要，此 $a$ 可取真素且 $a\nmid A$：区间内素数比例 $\gg1/\log A$，比坏集大，$a\mid A$ 只有除数多个；亦可不限制素性。采用之前已付的互斥物理低峰集合，可以先在其正包以同样的 (4) 或 Markov 重付，不能将别的父的条件高峰或误差自动移到样本上。

#### 3. 该整数实际使两位共用一条短逆源

对真正素 $u\nmid A$ 与原 $\ell\asymp P$，(2) 等价于
\[
                x=(ua-A)/\ell\pmod{ur}.                                \tag{5}
\]
分子仅依同一 $a$ 与真 $u$，不再依 $r,\ell,s,j$。$ua<A$ 有固定幂余量（$\nu+2\sigma<1$），故本分子总非零；若 $r\mid ua-A$，每 u 只除数多个此真素。其 $v=0$ 处四个原钟只剩 U 单位点，费用 $\lesssim (NP+PJ)S^4/\mathcal B\lesssim1/F+1/N$，可在选后实际原样本上删，不能只借未采样的负参照。其余 $x$ 在两处真单位，全原正母已可约到一份**相同短逆源 $\ell$** 的表
\[
 \sum_{u,r,\ell}^{r\nmid ua-A}
 w(\ell/P)\left|\sum_{s\nmid ur}\sum_{j\ne0}b_{s,j}\,
                       e_{ur}((ua-A)j/(\ell s))\right|^4 .              \tag{6}
\]
这份 (6) 没有 $1/r$，也没有补一个 $S$；其系数是均值采样后的原一份量级。原 $\ell$ 为真实短正窗时实互反因子的幅参量 $|(ua-A)j|/(ur\ell s)\ll1$（允许原对数软）；$ua-A$ 为真负整数而非仅模零。若由 signed $k$ 帽反演的 $l$ 出发，$l$ 可很小，不能把此实界原封不动用于所有这样的 $l$。

更一般的全 $U,h,k$ 原式中，所选样本仍可精确写为
\[
        x\equiv (U'a-A')/l'\pmod{U'r},\qquad (x,U)=1,                  \tag{7}
\]
遍历该类在 $Ur$ 的**所有**原真单位 $U$ 提升；$l'$ 在 $U'r$ 的确单位，但不要求在 $U$ 处单位。给定 $l$, 原 $y$ 的条件正好是 $l'y=-A'(U')$，从 $x$ 取 $x(U)=y$ 就双向恢复；$U'=1$ 的已合常数标签如 §1。$r|(Ua-A)$ 的账同上，因为在每 $U$ 的全部短权质量已在 (1) 算过。$l'$ 的绝对有效窗为 $\lesssim (U/(DJ))A^\epsilon$，不伪造 $k$ 帽下仍必须 $l\asymp P$。

所以顶 $h,k$ 原支也可从自身 Fourier 帽得到同一个全局整数在各 $U,r$ 处的真实提升，并可同时选择 (6) 的原素 u 和原短窗版本。这里没有证明 (6) 或 (7) 的一般有号总量已付；同一 $r$ 处的短逆各 $\ell$ 并不独立，原几何权及四钟仍须估。

## B. PQR whole-level low-k and independently separated holomorphic spectrum

### B.1 · PQR 原混尖点（未拆 exact level）：所有 h 的低 k 整有号幅

只在 determinantucusp (1),(4) 的这个原完整正比较/带号再几何上。全球 L 级的完整混尖点不是单 exact L：下文并无任何 \(\mu(D/E)\) 门；所获小不能任切同一个谱里的各 D。此是受 PQ ellwidek 的方法启发，但 \(t=rb\) 仍为两枚不同小素，并容许新增复合 \(U\asymp N\) 与 t 共一素。

取一份真有号 dyad \(0<\pm k\asymp J\lesssim F\) 的固定光滑帽。令
\[
 W_{U,J}(y)=\frac PU\sum_k\psi_\pm(k/J)\widehat w(Pk/U)e_U(-Ak/y),
 \qquad |W_{U,J}(y)|\lesssim J/F,\quad y(U)^*.                       \tag{1}
\]
这在每个真实 \(U\)（甚至 \(U|A\)）都只是短 k 的绝对界。若要分 h 符号、或加 \(\Psi(\Lambda/(tY))\)，先在**所有整数** \(\Lambda=L\sum\epsilon_i j_i/s_i\) 上实延拓原固定光滑 h 帽。取 \(z=(L/S^4)/(t/S)\) 在固定紧正窗、\(\eta=Y/S^3\)，用
\(\Psi(z\rho/\eta)=\int z^{-1}\widehat\Psi(\theta/z)e(\theta\rho/\eta)\,d\theta,\ \rho=\sum\epsilon_i j_i/s_i\)。
第一项按 \(\log z\) 再共同可积 Fourier，后项在各个真实短 j 钟只改原公共实移。对 \(\theta\) 可任意阶软截，真短钟点态的整数中心可以多项式大但实际宽度不变，#573 只看有界 \(s,j\) 权独立 \(c,x\)。因此在以下取绝前，确仍为原 \(\Psi(h/Y)\) 和共同 \(W_{U,J}\) 的整 t 提升，而非把 \(|\rho|\) 的条件套在已经放松的谱上；也可不分 Y。

对每个 \(y(U)^*\) 用整 \(x=y+Uz,\ z(t)\)，模 Ut 不需 CRT。真内槽 \((s_i,Ut)=1\)，故 \(t^{-1}\sum_{z(t)}\) 恰探测 \(t|\Lambda\)，删 \(k=0\) 完成后的 (1) 在给定 \(\delta=(x,t)\) 的真表示中有 \(y=x\bmod U\)。\(\delta|t\) 且 \((\delta,U)=1\)；写 \(t' = t/\delta,\ c'=Ut',\ x' = x/\delta\bmod c'\)。则 \(x'(c')^*\) 与有此 \(\delta\) 的原 \(x(Ut)\) 严格一一对应：因 t 平方自由，\((\delta,t')=1\)，纵使 \((U,t')>1\) 仍成立。此支四个钟皆 \(T_i(c',x')\) 留 \((s_i,\delta)=1\)，行权 \(W_{U,J}(\delta x'(U))\)。以下用 (1) 后始取各整钟的绝对。真八色分解（有限随机色期望）及原 \(\Phi(U/N)\omega_t/t\) 均保，商父为 \(N^2S^4\)。令 \(r\asymp R,\ b\asymp B,\ RB\asymp S,\ C=NS\)。

* \(\delta=1\)：每 \(c=Ut\asymp C\) 的原表示数至多除数软，不用 \((U,t)=1\)。完整单位四钟 Hölder 和 [#573(1), \(m=2\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md#L5-L18) 得相对 \((J/F)(H^2/S+H^3/N^2)\)。
* \(\delta=r\)：先定真实 r，保 \((s_i,r)=1\) 的行色；则 \(c'=Ub\asymp NB,\ x'\) 单位，\(c'\) 真实表示数软。两完整钟在同 \(c',x'\) 逐点 \(\lesssim S\)，依 ucusp §2：实载体 \(x'+c'n\ne0\)，真 s 的整帽分母只读其除数，两个原短 j 孔各留一个伴素，仍 \(\lesssim S\)。余两个整钟用 #573 的 \(m=1\)；可先在正 Cauchy 上包中放松真实 \(U\) 素因子门。合所有原 r（只 O(R)）及 \(1/t\) 得相对
\[
 \lesssim \frac{J}{F}\frac{R}{S}\frac{S^2((NB)^2+SH)K}{N^2S^4}
 \ \lesssim\frac{J}{F}\frac{H}{R}.                                      \tag{2}
\]
这里 \(SH\ll (NB)^2\) 有大余量。换 r,b 得另一个孔 \(O((J/F) H/B)\)。特别这不是从 PQ 的单一 \(-1/r\) 参照上直接照搬。
* \(\delta=t\)：在 \(c'=U\) 四完整钟均逐点 S，用 \(\# U\lesssim N,\ \#x'(U)^*\le O(N),\ \sum_{t}\!1/t\lesssim 1\)，原 \((s_i,t)=1\) 仍在点界，得相对 \(O(J/F)\)。无须以单模 q=1 的虚拟本原零相消，也不把 \(t|(U,x)\) 当物理点。

所以在上述完整 t、四钟、各符号与任意原包 \(Y\lesssim S^2H\)（包括最大 \(Y\)），全再几何除预算严格有
\[
 \frac{|\mathcal G_{Y,J}|}{N^2S^4}
 \lesssim \frac JF\big(H^2/S+H^3/N^2+H/R+H/B+1\big).
                                                                         \tag{3}
\]
真连续在同 h,k 截可直接用 ucusp(5) 的逐标签估和，\(\lesssim A^{-.9289+o(1)}\)。十六 PQR 共角给 \(2h_0-\sigma\le .006734,\ 3h_0-2\nu\le-.040182,\ h_0-\min(\log_A R,\log_A B)\le .004088\)（外小素皆 \(\ge A^{.166050}\)）。故 \(J/F\le A^{-.0075}\) 时 (3) 与完整 L 级离散同门相对 \(\ll A^{-.000766+o(1)}\)。异号是完整 Maass（带真实 Fricke、含例外），同号只是 hol+Maass 整合。与 projectiveaggregate/hol 的七/六 exact 位置型是**不同陈述**：只有 (3) 不需预设 h 小，但它不单证任一 exact D 的所有高 h。余 \(J/F>A^{-.0075}\)、\(Y\sim S^2H\) 的真正固定 A 宽四钟有号核未得净省。

#### 同一实窗的回代：何时的确能隔出最高 exact L

令 \(z=\log_A(YJ/F)\)，仍须**真实** \(J/F\le A^{-.0075}\)。若同时
\[
          \log_A Y\le .5400\quad\hbox{或}\quad z\le .5170,              \tag{4}
\]
则 projectiveaggregate (6) 的每个七素原谱层在同一 \(Y,J\)、同一实 \(\Phi,\Psi,\widehat w\) 等门已付；同稿所有六素档更宽。至多五素则 ucuspfive (1)–(5) 直接用**同一有界 h 真分档的计数二能**、真实 k 支和 \(\log(h/Y)\) 可积权的原两臂大筛，不由一个未切的有号上界推出；各层含其自身在 L 旧空间的真正逆 Gram、Fricke 和混尖点权。因 (3) 的同一整 L 级正是这 256 个 exact-origin 位置型在 L 的有号和（有限常数个原始子集，非 256 个任意层模数），相减其余 255 个低起源在**同一权**的已付幅，才得到 \(\boldsymbol{D=L}\) 自身的真最高八素整离散也 \(\lesssim A^{-.0007+o(1)}\) 于上面交域。此前 exactinversion 的八素仅 \(z\le .2920\)；此处到 .5170 的新部有不可去掉的 \(J/F\le A^{-.0075}\)。若在 (4) 以外不能隔层，(3) 的所有 h 仍只说 full level。
同号若又需将最高层 hol 与 Maass 分开，至少可取 \(\log_A Y\le .5280\)（projectivehol (4) 的八素第一行，低 k 亦适用）；异号本来即纯 Maass。不得对未重付的谱形子集、不同 \(Y\) 帽、或某一项中另行选 k 符号如此回代。

---

### B.2 · PQR 原 full L 的 hol：把第二 Bessel 自带的一段实频直接并入真整数模格

取 determinantucusp (1),(4) 的八色、八异、四个真实本原 $j_i/s_i$ 表；$t=rb\asymp S,\ (L,tAk)=1,\ L=\prod_i s_i,\ \rho=\sum\epsilon_i j_i/s_i,\ \Lambda=L\rho=t h,\ 0<|h|\asymp Y\lesssim X=S^2H,\ 0<|k|\asymp J\lesssim F$。各源是原有界的 $\beta_{i,s_i}$ 乘真正的 $j_i$ 光滑短帽及 $e(\theta_i j_i/s_i)$，各 $|\theta_i|\le H A^{.0006+\epsilon}$ 之外的原可积尾任意小，见 clockfarey §1。本稿是**未作任何 exact-origin 反演**的全 $L$ 级同号 Petersson；分母预算 $\mathcal B=N^2 S^4,\ P=N/F,\ K=SH,\ AFX\asymp N^2 S^4$。结论不从一个已小的 hol+Maass 差中直接取子集。下文 $\lesssim$ 含软幂，所有真正的固定位置、实模式、符号先固定最后按其共同可积包合。

#### 1. 第二 Bessel 的普通实频包，而非两次独立的 Mellin 绝对

依 exactinversion §4 的完整混 Petersson（权二可用 [Le Fourn, Prop. 1.3](https://doi.org/10.4153/CMB-2016-085-6) 两 Fricke 符号相减除 2），这次 **E=L, M=1**，没有旧包与 $\ell$。原谱变换保 [Pascadi Prop. E (3.25)](https://arxiv.org/pdf/2404.04239#page=15) 的 $(\kappa-1)\widetilde{\mathcal B}\phi(\kappa-1)$。两不同尖点故无 Kronecker。把真实 $t\mid\Lambda$ 后的 Kloosterman 整个还原：在每个 $(v,L)=1$、每个 $y(v)^*$，写 $x=y+vz$，整 $z(t)$，真正
\[
 {1\over t}\sum_{z(t)}\prod_i e_{vt}\!\left({\epsilon_i j_i(y+vz)\over s_i}\right)
   =1_{t\mid\Lambda}\,e_v\!\left({(\Lambda/t)y\over L}\right).
\]
无需 $(v,t)=1$。另一臂仍为 $e_v(\pm A|k|\bar y)$，前因仅 $P/v$。$\omega_t$ 及真 $(s_i,tv)=1$ 保。定义 $x_*=\sqrt{AJY}/(NS^2)\lesssim1,\ \eta=Y/S^3,\ U_0=\operatorname{sgn}(\rho)\rho/\eta$，固定 $h$ 一符；$U_0$ 在一固定紧正区间。关键是
\[
 x_0={4\pi\sqrt{A|k|\,|\rho|/t}\over N},\qquad
 {4\pi\sqrt{|h| A|k|/L}\over v}={N x_0\over v}.                  \tag{1}
\]
这两个真参数在完成 $h=L\rho/t$ 代入后对各 $s_i$ 只通过一份 $\rho$，故**不要**先把第二 Bessel 作关于 $\log|h|$ 的任意高频 Mellin 再估其真实四钟。实际 $h$ 帽仍在：设 $z_0=(L/S^4)/(t/S)\asymp1$，将 $\Psi(z_0 U_0)$ 仅在 $\log z_0$ 作光滑 Fourier（在实际 $z_0$ 支取固定 plateau）。每个实模式 $\xi$ 给 $\prod_i(s_i/S)^{i\xi}$ 与 $(t/S)^{-i\xi}$；余 $U_0$ 系数的任意定阶导数 $\ll_B(1+|\xi|)^{-B}$。这一步可在 $\Lambda$ 整除检测还原前作共同实延拓，故不插入别的有号截。

定 $v\asymp V,\ V\ge1$，$T=Nx_*/V,\ B_T=\max(1,T)$。$\kappa\ge\kappa_*\ge2$ 均为偶数，$\kappa_*$ 固定。作为 $U_0$ 的函数，(1) 的两 Bessel 带上全部原实权之后，普通 Fourier 变量 $\vartheta$ 的**共同逐点包**为
\[
 \ll_{D,B}(1+\kappa+|\xi|)^{-B}x_*^{\kappa_*-1}
 {\min(1,T)\over B_T}\left(1+{|\vartheta|\over B_T}\right)^{-D}.
                                                                       \tag{2}
\]
原 $P|k|/N$ 有界；首 Bessel 在紧 $z\asymp x_*$ 的级数（先按 $z/x_0$ 换元）给 $x_*^{\kappa_*-1}(1+\kappa)^{-B'}$，任意固定阶 $U_0$ 导数同界，含原 $\widehat w((Pk/N)z/x_0)$ 与 $\Phi(x_0/z)$。第二 Bessel 为 $J_{\kappa-1}(aT\sqrt{U_0})$，$a$ 在固定正紧区间，可依 $t,k,v$ 不依标签。$T<1$ 用级数。$1\le T\lesssim(1+\kappa)^2$ 用 [DLMF 10.9.2](https://dlmf.nist.gov/10.9#E2) 的整数阶积分及定阶导数，损 $(1+\kappa)^{O_D(1)}$ 仍由首因子抵。$T\gg (1+\kappa)^2$ 时相为
$aT\sqrt{U_0}\sin\varphi-(\kappa-1)\varphi-2\pi\vartheta U_0$。
在 $|\cos\varphi|\ge1/4$ 部分 $\varphi$ 非驻；其余两弧以 $U_0,\varphi$ 的 Hessian 行列式 $a^2T^2(\sin^2\varphi-\cos^2\varphi)/(4U_0)$ 绝对 $\gg T^2$，有限小片的二维非退化 stationary phase 给 $O(T^{-1})$，一致于线性项。亦可先沿 $\varphi$ 一维驻相，两临界 $\cos\varphi=(\kappa-1)/(aT\sqrt{U_0})$ 的主振幅均 $O(T^{-1/2})$，对 $U_0$ 定次导数同阶，所得相在 $U_0$ 的二阶导（Hessian 的 Schur 补）$\gg T$，再一次二阶检验；非驻余可展开任意阶。$|\vartheta|\gg T$ 时沿 $U_0$ 分部，$|\vartheta|\ll T$ 时在临界弧沿 $U_0$、其余沿 $\varphi$ 分部；故 $|\vartheta|\not\asymp T$（取适当常倍）实际上有任意阶尾，低频端尤为 $O_B(T^{-B})$。以上须对全部 $v,k,t$ 取同一包，不是每行各自的 Fourier 一范后假装可交换第三个求和。

#### 2. 平均实斜频确实增加整数举数

真一般单位支 $\delta=(x,t)=1$ 有 $c=vt\asymp C=VS,\ x(c)^*$。在 (2) 普通反演的 $\lambda=\operatorname{sgn}(\rho)\vartheta/\eta$ 处，对四有号钟按原两个异色一组作 Cauchy；符号可并回各 $j$，实际 $|\prod_iT_i|$ 而非抽后新权。每对有真两异色半素 $s_1,s_2$、共同 $T_0=s_1s_2\asymp S^2,\ \beta=\epsilon_1j_1 s_2+\epsilon_2j_2 s_1,\ (\beta,T_0)=1$。$(T_0,\beta)$ 读回四真素的有色分解且各 $j_i$ 在模 $s_i$ 真实短段，至多常数个原像；尤其绝对平方能 $\lesssim K^2$，不从含同素的有号端偷取对角。记合系数 $b(T_0,\beta)$。对任 $D_0\ge1$ 有
\[
 {1\over D_0}\int_{|\lambda|\le D_0}
 \sum_{c\asymp C}\sum_{x(c)^*}
 \left|\sum_{\substack{T_0,\beta\\ (T_0,c)=1}}b(T_0,\beta)
 e_c(x\beta/T_0)e(\lambda\beta/T_0)\right|^2\,d\lambda
 \ \lesssim\ (C^2+S^4/D_0)K^2.                                      \tag{3}
\]
证明取 $0\le x<c,\ \lambda=n+\alpha,\ 0\le\alpha<1,\ y=x-nc$。精确互反给 $e_{T_0}(-\beta y/c)\,e((x/c+\alpha)\beta/T_0)$，不再有 $n$ 在后一实相。$x/c+\alpha$ 在 $[0,2]$，$\beta/T_0=O(H/S)$；经固定 plateau 的 Fourier，在正根范先提出共同可积包，余每个 $b$ 只受有界的独立于 $(c,y)$ 的乘子。给定 $\alpha$，每个 $(c,y)$ 真本原、至多一个 $x,n$，在 $|c|\ll C, |y|\ll CD_0$ 的行列式一椭圆内。定 $T_0$ 的有限函数在 $c$ 单位点是 $\sum_\beta b(T_0,\beta)e_{T_0}(-\beta y/c)$，非有限斜率补零；四真素上每个加性频都是本原，$\tau(T_0)^2D_{\omega(T_0)}$ 只有软量。$\beta$ 属 $|\beta|\ll SH\ll T_0$，完整 Parseval 的均方是 $\lesssim\sum_\beta|b|^2$。直接用 [#571(2) 原侧](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md#L23-L34) 于 $(c,y)$、半径平方 $O(C^2D_0)$，再除 $D_0$ 得 (3)。无关于真正一般 $v$ 有多少素因子的单模假设；先在每个正根范对实际 $c=vt$ 合表示数至多除数软，不能对原有号幅先数出一个对角就删。

此处 $D_0=B_T/\eta\gtrsim S/H\ge1$；真 $(2)$ 的全尾按 $|\lambda|\ll2^aD_0$ 的区间上包用 (3) 后可合。从 $P/v$、$\sum_{|k|\sim J}1\ll J$、真正单个 $1/t\asymp1/S$、$\mathcal B=N^2S^4$，每 V 的单位部分相对至多
\[
 {J\over F} x_*^{\kappa_*-1}\min(1,Nx_*/V)
 \left({V\over N}{H^2\over S}+{S H^2\over N V D_0}\right)
 \lesssim
 x_*^{\kappa_*}\left({J\over F}{H^2\over S}+{H^3\over N^2}\right).
                                                                       \tag{4}
\]
最后用了 $VD_0=\max(V,Nx_*)S^3/Y$ 和 $x_*^2\asymp (J/F)(Y/X)$。若先把整实频逐点抹掉，原 #573 的 $H^3/(NV)$ 在 $V\asymp H$ 会虚留 $H^2/N$；(3) 正是消除这份损失的地方。

#### 3. 剩余三条真 $t$ 单位孔，尤其模 1

按 wholelowk §2 的确切 $\delta\mid t,\ (\delta,v)=1$ 变元，$c'=v t/\delta,\ x'=x/\delta\bmod c'$ 全单位、$\bar y$ 原权只有模长一。$\delta=r$ 时先固定真 $r$，让四槽保 $(s_i,r)=1$、以固定 $\lambda$ 在 $c'=vb>1$ 按另两张完整钟逐点 $S$（$x'+c'n\ne0$），剩两张 (各一钟) [#573(1), m=1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md#L5-L18)。真实 $\asymp R$ 个被固定 r 支与均匀 $1/t$ 给
\[
 {J\over F}x_*^{\kappa_*-1}\min(1,Nx_*/V)
 \left({V H\over N R}+{R H^2\over N V S}\right)
 \lesssim {J\over F}\left(x_*^{\kappa_*}{H\over R}
                    +x_*^{\kappa_*-1}{H^2\over N B}\right).          \tag{5}
\]
$b$ 单孔交换；当 $\delta=t,v\ge2$，四钟皆点态 $S$，$\sum_t1/t\lesssim1$ 得 $(J/F)x_*^{\kappa_*}$。这些是真正对每个 $\lambda$ 的整钟比较，故 (2) 的共同可积包在 Cauchy 后才放宽，且 $|\lambda|$ 若超过任意大多项式可按 Schwartz 尾截除。整 $v>A^{40}$ 的无限 dyad 用 projectivehol §3 的原逐记录 Weil 和第二 Bessel $\ll_\kappa Nx_*/v$ 加够衰减；$E=L$ 没有 $\ell$ 因子。

$\delta=t,\ v=1$ 则 $c'=1$，$x'=0$，不能以 $x'+c'n\ne0$ 当理由。$\log_A Y\le .500$ 时，不再按 $\delta$ 切这一模：原 $t\mid\Lambda$ 只在 $t$ 整举后出现，不可把它用于单个 $x=0$。具体在此小 Y 直接另证**整个 $v=1$**：在未进行 t 提升的原 Petersson 用 exactinversion(1) 的真实一能 $B(Y)\lesssim Y S^2H^3+S^3H(1+Y/S)$，只 $S(\cdot,\cdot;1)=1$，故全 v=1 相对至多 $(J/F)x_*^{\kappa_*-1} B(Y)/(NS^4)$，即最多 $A^{-.100338+o(1)}$（先不提 $\delta$，对 $v\ge2$ 单独用 (4),(5)）。不称每一个 $x\bmod t$ 单独有此界。

若 $\log_A Y\ge .500$，$T(v=1)=Nx_*\ge A^{.082915+o(1)}$。截去 $(1+\kappa)>A^{.01}$ 只损任意负幂，因首 Bessel 任意阶衰减；故非 $|\vartheta|\asymp T$ 的频段任意负幂，按 (2) 的非驻论证和真标签多项式粗界即可。亮带
\[
 |\lambda|=|\vartheta|/\eta\asymp{\sqrt{AJ}\,S\over\sqrt Y}
             \gg A^{.41492}\gg S+\max_i|\theta_i|
\]
（$Y\lesssim S^2H,\ J\gtrsim1$）。因此即使 $c'=1$，每真正单钟在此 $\lambda$ 也 $\lesssim S$：先全 $j$ Poisson 后，整数 $n s$ 须落在以 $\pm\lambda+\theta_i$ 为心、宽 $\lesssim (S/J_i) A^\epsilon$ 的壳层，$n s=0$ 的尾任意小；每个非零整数 $n s$ 给除数次数，合得 $O(S A^{O(\epsilon)})$。若 $p\mid j$，只留伴素 $q=s/p$，输入 $j=p j'$ 真长 $J_i/p$，频 $\pm\lambda+\theta_i$ 不变，宽仍 $S/J_i$；对每固定 p 读 $nq$ 再合 $\sum_p 1/p\lesssim1$。若 $J_i/p<1$，真实非零倍数为空或只在 $J_i\asymp p$ 的常倍边，或先单列 $j=0$ 的至多 S；双孔 $s\mid j$ 同。真实可分模一 $s$ 权不碍此逐实频估。$\delta=t,v=1$ 此时至多 $(J/F)x_*^{\kappa_*-1}/N \ll (J/F)x_*^{\kappa_*}$。

#### 4. 实际范围（非所有八素 exact）

综上，对整个 full L 级的同号 hol（也可任何预先指定的偶权集合 $\kappa\ge\kappa_*$，不取 eigenform 自适应子集），有
\[
 R_{\rm full\ L}^{\rm hol}(Y,J)\ \lesssim\
 x_*^{\kappa_*}\left[
 {J\over F}\left({H^2\over S}+{H\over R}+{H\over B}+1\right)
                  +{H^3\over N^2}\right]+O(A^{-.099+o(1)}).         \tag{6}
\]
十六真 PQR 共角 $2h_0-\sigma\le .006734,\ 3h_0-2\nu\le-.040182,\ h_0-\min(\log_A R,\log_A B)\le .004088$，(5) 的另一项 $2h_0-\nu-.166050\le-.101071$。例如 
\[
   (J/F)\left({YJ\over XF}\right)^{\kappa_*/2}\le A^{-.0070}
        \quad\Longrightarrow\quad R_{\rm full\ L}^{\rm hol}
                                  \lesssim A^{-.000266+o(1)} .
\]
取 $\kappa_*=2$ 足以覆盖**所有真实 h**、$J/F\le A^{-.0035}$，或**所有真实 k**、$Y\le X A^{-.0070}$；不是说其余 ordinary 最大双档已过。结合 wholelowk(3)，在 $J/F\le A^{-.0075}$ 时全 $Y$ 的同号 **full L 的全 hol、纯 Maass (含例外) 分别已付**，异号原本纯 Maass。若需最高 exact $D=L$，在所有 J 上 $\log_A Y\le .6390$ 时 projectivehol(4) 的七级/六级所有其余真 hol 份额已付，至多五级以 ucuspfive 的正谱臂估在同一固定 hol 集合上单独付，才能从 (6) 得此区间的 **exact 八级 hol**（非整离散）。再与 wholelowk(4) 取同一实窗交时，最高 exact L 的同号 pure Maass 亦才可相减得到。真正 $Y\asymp X,\ J\asymp F$ 的单位四钟有号幅、最高 exact 八素的整大带及冻结目标均未由本稿证明。

## C. First-box output ratios and the native third clock

### C.1 · 两个真实短钟合成的有理数：整高 j 比下，真 n/n′ 的短乘积与单短坐标带

只在 (924′) 开平方以前保 \((s,t)=1\) 的共同充分正父；\(s\asymp R\) 已扩整数，\(t\asymp R\) 保真素，\((st,c)=1,\ c=pw,\ w=\xi u\)。用 (929′)–(941′) 同一权/正账，以下**不是**把 n 比的掩膜任意移入 (926′) 的 s 有号迹。原 \(n=th+sk,\ n'=th'+sk'\) 来自四个真实非零短钟，\(0<|n|,|n'|\lesssim K=RH\)，同 \(m=jn=j'n'(p)\ne0\)。\(j,j'\) 在 w 单位、非零、\(<p\)，j 权为真实 (593′),(594′) 的原 g 表。\(h_cpN^2=c\) 的真 dyad 归一及软帽照 (924′)。在这一完整父中先不加 \(w|XY\)、j 比或两 p 坐标的筛，只加真的输入双异位 \((jn-j'n',w)=1\)；其补整并由 (937′),(940′) 和三地交 paid。末节在同一个原普通余件 (935′),(941′) 验交。

#### 1. 两个整行列式和先于真 p 的有理差

令 \(d>0,e\ne0,(d,e)=1,\ n=d l,\ n'=e l\)；\(l\ne0\) 带号，故 \(d,e\) 可以相反符号，无不合法正半轴的光滑假定。设 \(D_1\asymp|d|,D_2\asymp|e|,\ T=\max(D_1,D_2),T_-=\min(D_1,D_2)\)。真实 \(\ll\) 中的定常倍与软截按各 dyad 归位，不决定硬数值边界。p 单位迫 \(d,e,l\in U_p\)、  
\[
       p\mid D_0=jd-j'e,\qquad jn-j'n'=lD_0,\qquad
       e h-d h'=s r,\quad e k-d k'=-t r,\quad J_0=l r.               \tag{942′}
\]
后两式由 \(e n-d n'=0\) 和 \((s,t)=1\) 在整数上精确解得，最后一式代入 \(J_0=hk'-h'k\) 即见。若 \(D_0=0\)，物理整乘积严格相等（故在 (941′) 已空）。即使不预筛，每一 \(q=(s,t)\) 与 \(jn\ne0\) 只有除数多 j 及一组实际短 h,k（\(h\equiv n/t(s),\ H\ll s\)），故此整支按原 b 二范的逐项绝对相对 \(\lesssim RH^2/C=\mu\)。

今 \(D_0\ne0\)。整 \(w\) 双异位精确地分为标号门 \((D_0,w)=1\) 和真正 l 上 \((l,w)=1\)。对固定真实 \(w\) 与 \(d,e,j,j'\)，\(D_0\) 是预先确定的有号非零整数；原 \(p\mid D_0\) 只允许除数级个 p，乃至 \(T\) 很大也一样。此时 b 真随 p 而变，不从每 p 的二范假推出公共表：(622′),(820′) 固定 \(u,\xi\) 的逐 j 实 Sobolev 给
\[
   \sum_{0<|j|\lesssim D,\,(j,w)=1}
        \sup_{p\text{ 真同档}}\ |b_{u,pw}(j)|^2\lesssim R .
\]
原 \(g\asymp D/R\ll\min(p,\xi,u)\) 的算术频 \(e_g(j\bar u)\) 及 \(\gamma_g\)（真实 g 门、权）在固定 u 不依 p；对 \(p/P\) 只微分真实 \(jN/(g c)\) 光滑帽与可积实模式，逐 j 先 Sobolev 再用 \(g^{-2}\) 分离真 Farey 二范，不是 \(\sup_p\sum|b_j|²\) 的错误替代。给定 w 的 \(\sum_{j,j'}\sup_p |b_{u,pw}(j)b_{u,pw}(j')|\lesssim DR\)。原则上先对给定 p、q、j、j′、d、e 的**全部真正 l** 证明下节界；只在此后取其模，才用这个共同包络并对实际除数 p 计数。\(h_cp N^2=c\asymp C\) 使真实合 p 的 \(P^{-1}\) 份额只用一次，没有新增 q 条件下再领一次 \(1/p\)。d,e 两个整短箱至多 \(O(D_1D_2)\) 个本原对；各 s,t 在 \(R^{-2}\sum_{s,t}\) 只作原尺度的上界。

不做任何 l 相消时 \(0<|l|\lesssim K/T\) 真个数 \(O(K/T)\)，**没有**因极大 d 或 e 随手加 1（无整非零就空）。每个 l 的两端短表示各至多常数；包括原任意有界行权。因此这块甚至在进一步任意有界掩膜下，原相对平方基准为
\[
     \frac{D R}{C P}\cdot D_1D_2\frac K{T}
         \ll\frac{D R K}{CP}\,T_- .
\]
若 \(T_-\le A^{.048}\) 则 \(\le A^{-.001065+o(1)}\)，另一个坐标可至全 \(K\)（\(.247820+.200060+.372720-.609715-.259950+.048=-.001065\)）。这支按原各离散包逐项绝对处理，原 t 真实、原 \(a_{st}\) 也无换到别的 q。                                           \(\tag{943′}\)

#### 2. 两端原 h 帽同时保住，单一 l 上两地非同伸缩完成

只须另处置 \(T_->A^{.048}, D_1D_2\le A^{.245}\)，此时 \(T\le A^{.197+o(1)}\)，尤其 \(K/(T w)\ll A^{-.024+o(1)}\)。对给定真 q 和带号 \((d,e)\)，将两个原 \(U(h/H,k/H)\) 帽分别在 \((n/K,h/H)\)、\((n'/K,h'/H)\) 重作实模式分离，因 \(k/H=(R/s)(n/K)-(t/s)(h/H)\)，正反变换紧，原 Schwartz 帽及两边导数一致；这些模式本身不许在算术上依另端或 q 的同余。于是每端可以写作 \(W(n/K)V(h/H)\) 的整叠（夹有界外实标量），先扩 h/k 为无零孔的全部整数。对定 n，\((s,t)=1\) 给真实
\[
       \sum_{h=n/t(s)} V(h/H)
          ={H\over s}\sum_{\nu\in\mathbb Z}
               \widehat V(H\nu/s)e_s(\nu n/t).
\]
复合 s 无碍；这一挂实际 Fourier 系数的绝对和 \(O(1)\)，含 \(\nu=0\)。保两边共同 l 时其相是 \(e_s((\nu d-\nu' e)l/t)\)（若帽并非共轭同型，各自真实系数并保），只有**一个**真实线性调制，不要求 \(\nu,\nu'\) 独立分布。其余实帽 \(W(dl/K)\overline{W'(el/K)}\) 每阶导数在 \(K/T\) 尺上统一；若短端碰零或不对称也不缩掉长端的约束。软尾在下面点计数前按原任意阶衰减付。

对同一 l，真核两个输入为 \(B_\rho jd\,l,\,B_\rho j'e\,l\)（\(\rho=\xi,u,\ B_\rho=-A/[p^2st(w/\rho)^2]\)）。单位 \(B_\rho\) 与 \(\rho\nmid D_0\) 使两伸缩系数确实不同；若一方零则该因子是真实常数 \(-1/\sqrt\rho\)，另一方非恒。否则两个不同的线性伸缩是两个不同的 \({\rm PGL}_2\) 元，即使共同零点仍为 normal；归一偶秩的 [FKM Cor. 3.3](https://arxiv.org/pdf/1405.2293#page=18) 给当地全加频连零频的完整和 \(O(\sqrt{\rho})\)。外门 \(\rho\nmid l\) 就在**各当地函数**中删去 \(l=0\) 这个点（无独立假均值）；两地 CRT 的完整 Fourier 和 \(\ll\sqrt w\)。因此对任何上述真线性调制，整 l 的不完全有号和
\[
      \ll\sqrt w\Big(1+\frac K{T w}\Big)\ll\sqrt w.                  \tag{944′}
\]
例如真调制平移 Fourier 窗，长 \(K/T\) 的 Poisson 给 \((K/(Tw)) \sum_v |\widehat W_\mathrm{eff}((v/w-\alpha)K/T)|\lesssim 1+K/(Tw)\)。不是把一端权截完后声称另一端仍可同样完成。

原 \(h,k,h',k'\ne0\) 的有限修复仍须在该给定 \((q,j,j',d,e)\) 的 l 线上重新计：原 h=0 迫 \(s\mid d l\)，仅 \(O(1+(K/T)(s,d)/s)\le O(1+H)\) 个 l；原 h′=0 换 e，同样 \((s,e)\le T\) 不假 s 素。k=0 或 k′=0 对 t 同理。每 l 的另一端整短帽至多 \(O(1)\)，因为 h 或 h′ 的物理进程步 s 且 \(H\ll s\)，加减多个轴时同用其并的绝对界。真实 \(p\nmid l\) 孔去 \(O(1+K/(Tp))\) 个；\(l=0\) 早被 w 单位滤掉，亦不以零去读除数。两类均 \(\ll\sqrt w\)（\(H\le A^{.172660}<\sqrt w,\ K/p<A^{.113}\)），所以 (944′) 有号界仍为 (924′) 的**原真实双轴非零**短钟，不是新的去孔近似。在这个需用 Fourier 的段 \(T<p\)，(942′) 地方真实 p 单位自动保；全长 (943′) 仍按原 \(d,e\) 单位门。由前段唯一真实除数份额，恢复
\[
      \frac{D R}{CP}D_1D_2\sqrt w
        \le A^{.247820+.200060-.609715-.259950+.245+.350110/2+o(1)}
        =A^{-.001730+o(1)}.                                         \tag{945′}
\]
这份界对任何仅依真实 \(c,j,j',d,e,q\) 的有界外标量均可，**不**对沿 l 自适应改真帽/插任意有号筛。这里只取整个域，不多索下文的交。

#### 3. 回到 (935′),(941′) 的前置真有号图

(943′) 是逐项绝对，可保任何已付交。需 (944′) 有号完成的段 \(T\le A^{.197+o(1)}\)：若 \(X=Y=0(p)\)，由 \(p|D_0,\ j',d\) 在 p 单位，(942′) 给 \(p|r\)。而 \(|r|\lesssim TH/R\ll p\)，故 r 字面零，\(J_0=l r=0\)。因此**只在此真实低乘积段**与双 p 同位的实际交全在 (925′) 逐项绝对的共线区；不需要也没有将依 s,t 的 n 比插到 (927′) 的有号 s 迹。若真 \(j/j'\) 本原高 \(\max(|j|,|j'|)/(|j|,|j'|)\le A^{.049}\)，则 \(p\mid [(j/g_j)d-(j'/g_j)e]\) 而其绝对值 \(\ll A^{.246+o(1)}<p\)；故 \(D_0=0\)，在新双异位支空。与普通 \(w|XY\) 的交在 (930′) 已获逐项绝对估计，允许再限实际 d,e；如同时取曾经的双 p 同位，只归前述 p 共线绝对交。新付后为同一正上界的真正带号残件，除 (935′),(941′) 外，还可要求
\[
  \min(|n|,|n'|)/(|n|,|n'|)>A^{.048},\qquad
       |n n'|/(|n|,|n'|)^2>A^{.245}.                                 \tag{946′}
\]
真较大的双向既约坐标、两地实际 Kl 均异，仍未得整段相消。(942′) 同时给 \((n,n')=|l|\mid J_0\)，以及普通 p 的 \(r,l\) 均单位；这些只作真实整约束，不已经自动减少一般有号上界。

---

### C.2 · 真素 t 的反向短钟：整数 s 的同一个正母内，整个第三输出 en(t) 同位及二地 Kl 与之的交

式 (924′),(929′) 的未切充分父，\((s,wt)=1,\ s\asymp R\) 已在完整正行扩为普通正整数，\(t\asymp R\) 是真素，\(c=pw=p\xi u,\ (t,c)=1,\ m=jn(p)\in U_p\)。不动真正 \(b_{u,c}(j)\) 的 (593′) g 表与其中的 \(\widehat f,e_g(j\bar u)\)，\((j,w)=1,\ 0<|j|\lesssim D<p\)。\(A\) 是同 c、同全部 s,t 的真 w 单位；一般 \(\mathrm{Avg}_c\) 为原盒的正合模份额（\(h_c pN^2=c\asymp C\)，原真 c 软个数 \(C^{1-o(1)}\)），不声称逐 c 或可改任意稀 c 归一。\(K=RH,\ L=R/H,\ N\asymp p\xi,\ Z=N/w,\ X_0=c/H,\ \mu=RH^2/C\)。以下均为相对原标尺的**平方**；根范相应开根。这里换的是 \(k=n\bar s(t)\) 的真素钟，与 (936′) 的合数 s 钟不同。

#### 1. 在真正非负 m 行先清孔，再作反向 Poisson

在 (924′) 的 \(n=th+sk\) 物理父，不先任切 h,k、n 比或谱边。对每个 \(\rho=\xi,u\)，\(n=0(\rho)\) 的整端是 (937′),(940′) 那个正直和的 \(m_\rho=jn=0(\rho)\) 分栏，故它在原 \(m(p)\) 范的平方已付。两者相交是 \(n=w v\ne0,\ {\rm Kl}_w(0)=1/\sqrt w\)；给定 n 原短 (h,k) 唯一，\(jv\) 非零整数、每 p 类容量 \(1+DK/c\)，故此整端平方 \(\lesssim RK(1+DK/c)/(Cw^2)\)。用根范容斥，现可在整正父保 \(n(w)^*\)；不是说此前正分栏的任意有号子集也小。\(t\nmid n\) 对原非零 k 来自 \(H\ll t,\ (s,t)=1\)；它与 \(p\nmid n\) 都一直保。填满下述实帽所需的 \(h=0\) 或 \(k=0\) 轴，在每真 m 由非零短 \(jk\) 或 \(jh\) 除数数，平方 \(\lesssim RH(1+DH/p)/C\le A^{-.076465+o(1)}\)；本稿在填帽时保 \(t\nmid n\)，所以 \(k=0\) 实际是空。双零被 \(m(p)^*\) 精确排除。大软尾取任意阶。

在真 \((n/K,k/H)\) 坐标，\(h/H=(R/t)n/K-(s/t)k/H\)，原两钟真实光滑帽与 s/R,t/R 的有界尺度先作共同可积实分离。在全正根范先 Minkowski，固定模式为 \(W(n/K)V_0(k/H)\)，其系数可依真实行但与内整标签无算术联动。对原 \(k=n\bar s(t)\) 的整进程真 Poisson：
\[
 \sum_{k=n\bar s(t)}V_0(k/H)=\frac Ht\sum_{e\in\mathbb Z}\widehat V_0(He/t)e_t(e n\bar s).
\]
将 \(He/t\) 的 \(t/R\) 比例再共模分开，\(H/t\asymp L^{-1}\)，其中有真实 \(e=0\)。这份 0 不借原 (870′) 的相反方向 e=0。先在这整端根范暂填 \(t\mid n\)，另扣 \(n=t b\ne0,\ |b|\lesssim K/t\asymp H\) 的原正平方 \(O(RH(1+DH/p)/(CL^2))\)，不把 t 步视独立随机。所余 n(w,p) 单位不依 t。给定 \(Q=st(w)\) 的真 (s,t) 标签数 \(\lesssim(1+R^2/w)\tau_{\rm soft}\lesssim R^2/w\)，因 \(R^2\gg w\)，且实际非零 \(st\asymp R^2\) 的因子分法仅除数重。只在此整正平方，把 Q 扩到 \(U_w\)；归一 Kl 乘法卷积 op² \(\le w\)，因各角色的 Mellin 为 \(\tau_w(\bar\beta)^2/\sqrt w\)。每 \(m(p)\) 固定的 \(jn(w)\) 列合成 c 类，实际非零整数积容量 \(1+DK/c\)。故 e=0 整端平方
\[
  \lesssim \frac{RK}{CL^2}(1+DK/c)
             +\frac{RH}{CL^2}(1+DH/p)\ \le A^{-.080+o(1)} .
\]
一切复合 s 的孔只在这类非负处放宽；未用合数 s 上的本原 Gauss，也没有删除一个旧复制主值来顶替此费。由此明确的新母为
\[
 {\cal P}=\frac1{CL^2}\mathrm{Avg}_c\frac1{R^2}\sum_{s,t}\sum_{m\in U_p}
 \left|\sum_{\substack{jn=m(p)\\(jn,w)=1,\ t\nmid n\\0<|e|\lesssim L}}
 b_j W(n/K)V(e/L)\,e_t(en/s)
 {\rm Kl}_w\!\left(-Ajn/(p^2st)\right)\right|^2 .                     \tag{947′}
\]
所有端真实，\(n\ne0\)，只有 s 被事前扩整数；原 \(\chi_0(p)\) 真 Gauss 在 (924′) 之前已付，这里的 \(m\in U_p\) 包含新补的同模长人工主角但不含 \(m=0\)。

#### 2. 整 \(r=en(t)\) 分栏：真 t-Haar、人工 p 槽、两处非本原

在 (947′) 每个 \(m(p)\) 行以 \(r=en(t)\in U_t\) 分栏，记其整平方和为 \(\mathcal H_t\)。因为同 r 的 \(e_t(r/s)\) 是一真公共模一因子可消；这恰是将 \(e_t(en/s)\) 换 \(e_t(\zeta en/s)\) 后在全部 \(\zeta\in\mathbb F_t\) 的完整加性正平均。此处不把 \(\zeta=0\) 当 \(m=0(p)\)，无用任何复合 s 的单位旋转黑箱。也可用 \(U_t\) 的**乘法** Mellin 对 r 正交。对 m 同时用 \(U_p\) Mellin。以同一 \(1/[(p-1)(t-1)]\) 求所有 \(\chi(p),\eta(t)\)，令 \(E_t(\eta)=\sum_{e\ne0} V(e/L)\eta(e)\)。得到 \(|E_t(\eta)|^2\) 乘下式的模方（共轭角色全体重命名不改）：
\[
 \sum_{j,n} b_jW(n/K)\chi(jn)\eta(n)
               {\rm Kl}_w(-Ajn/(p^2st)),\qquad (jn,w)=1,\quad (n,pt)=1 .
                                                                         \tag{948′}
\]
真实 \(\chi=1\) 槽单付：先回本节的全加性 \(\zeta\)，每 j,e 定 \(\alpha=\zeta e\bar s/t\)。\(\mathbf1_{(n,w)=1}{\rm Kl}_w(Bj n)\)，\(Bj\) 单位，在每地完成 Fourier 系数 \(\ll1/\sqrt\rho\)（完整 Kl 的系数在零频为 0，删去 \(n=0(\rho)\) 的修补为 \(O(\rho^{-3/2})\)）；CRT 全模系数 \(\ll1/\sqrt w\)。故在 \(K>w\) 完真光滑 n 和 \(\ll K/\sqrt w\)，一致任意实 \(\alpha\)；再扣 \(p\mid n,t\mid n\) 只费 \(O(1+K/p+K/t)\ll K/\sqrt w\)。仍在原 \(j\ne0,(j,w)=1\) 上用 \(\sum|b_j|\lesssim\sqrt{DR}\)。除独立一份 \(p-1\)，整槽平方相对 \(\lesssim DRK^2/(p C w)\le A^{-.026110+o(1)}\)。此界对每 \(\zeta\) 成立，非主 \(\chi\) 可在同一确定正分栏中继续。

单位 y 上精确
\[
  {\rm Kl}_w(y)=\frac1{\sqrt w\,\phi(w)}
                     \sum_{\beta(w)}\tau_w(\bar\beta)^2\beta(y).
\]
若 \(\beta_\rho=1\)，此处精确的主投影常数为 \(1/((\rho-1)\sqrt\rho)\)，同另一地的 CRT 缩放不改其大小；剩余地全 Kl 或扣一个这样的主常数皆点态有界。因此缺任一地的**整个实端振幅**，在所有 \(\chi\) 的正交或原正 \(m\) 后、每 \(\zeta\) 任取，平方 \(\lesssim \rho^{-3} RK (1+DK/p)/C\le A^{-.125+o(1)}\)；用非零真 \(jn\) 的除数重与每 p 类的真实整数占位，\(\sum_e|V_e|\lesssim L\) 正好抵 \(L^{-1}\)。用容斥重付双缺和根三角，现只需处理两地本原 \(\beta\) 与真非主 \(\chi\)，故 \(\psi=\chi\beta\) 确在 c 全本原。不是从商角色全本原推各端。

#### 3. 低 t 谱先由真实 ct-Poisson 回同源；高 t 谱走相反次序

固定 \(\epsilon_0=.0048\)。对真非主 \(\eta(t)\) 且 \(|E_t(\eta)|\le L A^{-\epsilon_0}\)，做原短 n 帽 Poisson：
\[
 \sum_n W(n/K)(\psi\eta)(n)
  =\frac K{ct}\psi(t)\eta(c)\tau_c(\psi)\tau_t(\eta)
       \sum_v\widehat W(v/X)\bar\psi(v)\bar\eta(v),\qquad X=ct/K\asymp X_0 .
\]
\(v\) 真在 \((ct)^*\)；非主本原没有 n=0 的新增项。此时原 \(\beta(-A/(p^2st))\) 中的 \(\beta(t)^{-1}\) 与 \(\psi(t)\) 中的 \(\beta(t)\) 抵掉，\(\chi(t)\eta(c)\) 只为外相。对每一全本原 \(\beta,\chi\)，真 CRT 给
\[
 \frac{\tau_w(\bar\beta)^2}{\sqrt w}\,\tau_c(\chi\beta)
 =\sqrt w\,\beta(-p^2)\,\chi(w)^2
       \frac{\tau_p(\chi)}{\tau_p(\bar\chi)}\,\tau_c(\bar\chi\bar\beta).
\]
这里 \(\tau_w(\beta)\tau_w(\bar\beta)=\beta(-1)w\)。故内 \(\beta\) 依赖正好是 \(\beta(A/(s v))\,G_c(\bar\chi\bar\beta)\)，因为**原** (593′) 给 \(\tau_c(\bar\psi)\sum_j b_{u,c}(j)\psi(j)=(c/N)G_c(\bar\psi)\)；不可换任意二范 j 表，不附 q 依赖的源孔。余外公因是 \((K/(ct))\sqrt{wt}\,(c/N)\)，以及与 \(\beta,\eta,v\) 无关的单位相（\(\bar\chi(v)\) 留真实列，\(\tau_t(\eta)/\sqrt t\) 是模一）。只在此处把 \(X/X_0=t/R\) 的真正实比例另作可积 Fourier 分离，不在用 t 大筛时保一套随 t 改换算术源的 \(\widehat W\)。

设
\[
 B_{s,\chi}(v)=\frac{\bar\chi(v)}{\phi(w)}
       \sum_{\beta(w)\ {\rm primitive}}\beta(A/(s v))\,G_c(\bar\chi\bar\beta),
 \qquad (v,c)=1 .
\]
它不随 t 改。若 \(\beta\) 全合，固定 \(s,v\) 的 w 正交只保真源 \(x=n_0/g\) 满足 \(svx=A(w)\)、\((n_0,c)=1,\ n_0=p\xi(g)\)；每个 m(p) 再定 \(x(p)\)，因为 \(NG\ll c\) 且 \((g,n_0)=1\)，同一 c 类至多一有理源。每 g 由 \(n_0=p\xi(g)\) 和所定 w 类的真实 CRT 计 \(1+N/(gw)\)；合真实 g 后 \(\ll G+Z\ll Z\)。于是 \( (p-1)^{-1}\sum_{\chi\ne1}|B_{s,\chi}(v)|^2\lesssim Z\)：先在去主后正扩全 \(\chi\)，再用上述不重的 p 纤维。只保本原 \(\beta\) 时将两地缺主写作对共同 \(A_\rho\) 的有限 Haar，\(I-H_\xi-H_u+H_{\xi,u}\) 施于**全合**函数；由各真实 \(A_\rho\) 的一致正界、Jensen 和根三角仍 \(\lesssim Z\)。原真 \(\gamma_g,f\) 及其统一实尾均保。低非主 \(\eta\) 的和在这个未切 r 正交中作；去低谱上限后全真 t 的本原乘法大筛给 \(R^2+X_0\ll X_0\)，列 \(B\) 与 s 不随 t 改；\(s\) 合 \(O(R)\)，非单位 \(s(c)\) 不加入（t=s 或 t|s 可在非负 t 筛上放松）。故低支平方相对
\[
 \frac1{C L^2R^2}\,
 \frac{L^2 A^{-2\epsilon_0}K^2 w}{N^2R^2}\,
     X_0(R X_0 Z)
 \lesssim \frac{K^2 w X_0^2 Z}{C R^3 N^2} A^{-2\epsilon_0}
 \asymp A^{-.009600+o(1)}.                                            \tag{949′}
\]
分母第二份 \(t\asymp R\) 来自真 \(1/(t-1)\) 与 \(|\tau_t|^2=t\) 合 \(t^{-2}\)，\(\chi\) 归一已经在 B 的能量而不再除一次 p。前因 \(c/(RN)\asymp u/R\)。

反向：将 \(\eta=1\)（不论 \(E_t(1)\) 大小）和极高 \(|E_t(\eta)|>L A^{-\epsilon_0}\) 放一池。每 t 的完整 16 矩由八个真非零有号短 e 的乘积同类；整数乘积表示数除数软，每 t 类最多 \(O(1+L^8/t)\) 个真实整数，故 \(\sum_\eta |E_t|^{16}\lesssim(t+L^8)L^8\lesssim L^{16}\)，用真实全角 \(L^8\gg t\)，不假八积模同就整同。极高池加主槽共 \(O(A^{16\epsilon_0+o(1)})\)，固定 e 实模式后只依真 t，不随 c,s 变。此处**不**先 ct-Poisson，先在 (948′) 的正 s 二范把真 \(s(w)\) 补为 \(U_w\)（\(R<w\) 注入，每 s 外实系数取统一上包）。得每 t,η 在原 \((p-1)^{-1}\) 下的界
\[
 \frac w{\phi(c)}
 \sum_{\substack{\psi=\chi\beta\\{\rm primitive}\ (c)}}
       \left|\sum_j b_{u,c}(j)\psi(j)\right|^2
       \left|\sum_n W(n/K)\psi(n)\eta(n)\right|^2 .
\]
这次 t 在 u,w 等处为单位，\(\beta(t)^{-1}\) 是 s 完成后的无害常相；\(\eta=1\) 的 \(t\mid n\) 孔依旧由延零保。模 c 的本原长列只作原盒合 c：第一列真 (595′) 六矩 \(C^2R^3\)；第二列固定 t,η 后二/四矩为 \(C^2K,C^2K^2\)，由 \(K^2<C^2\)、有号 \(n\ne0\) 真二乘积除数与本原大筛（算术孔 t 固定，所有实尺度先分离）。其三矩 \(C^2K^{3/2}\)，Hölder 后上述合 c 除原盒 c 数 \(\lesssim wRK\)。没有先把一个合 c 二范硬分到每个实际 c 或取 \(\sup_\eta\) 后逐 c 套 (595′)。故总高支
\[
 \lesssim \frac{R}{C L^2R^2}\frac{L^2}{R}
              A^{16\epsilon_0}\,w R K
 \asymp \frac Hp A^{.076800}\le A^{-.010490+o(1)} .
\]
结合 (948′) 的补项得到完整第三同位正范
\[
              {\cal H}_t\lesssim A^{-.009600+o(1)} .                 \tag{950′}
\]
这在新整数 s 正父中重新证明；不依旧 (587′) 素 s 父的定理已扩张，更不把单一 \(\zeta=1\) 自动换作平均。

#### 4. 和两 w 地同位的真交，及精确剩余

在 (947′) 定点，对各 \(\rho\mid w\) 的整 \(jn(\rho)\) 同位，先保未旋转的**完整** e 和（含 0），反 Poisson 回同一 \((m(p\rho),p\nmid m)\) 行的真实 n,k 帽；即使固定已分离的一个 e 实模式，严格有 \(L^{-1}\sum_e V(e/L)e_t(en/s)=\sum_{k=n/s(t)}\check V(Lk/t)\)，新的 \(t/L\asymp H\) 仍是 (936′) 允许的共同实软帽，故用 (937′),(940′) 对应的正界。对在 §1 引入的 \(n(w)^*\) 假有单调性会出错：\(n(\rho)\) 的新孔只删该分栏的一块，另一地 \(\rho'\mid n\) 则当前 Kl_{\rho'} 的真值是 \(-1/\sqrt{\rho'}\)。在原 h,k 的整轴上由 \(n=\rho' n_1\ne0\)、给定 n 有有界个短表示、\(jn_1(p\rho)\) 的真占位 \(1+DK/c\)，该去掉的单位修补平方 \(\lesssim RK(1+DK/c)/(C(\rho')^2)\)；交两孔不更坏。填 h,k 单零同 (936′) 或本稿 §1 并保原 t 单位。新逆方向 e=0 在该分栏内亦重新付：真 \(q_0=p\rho\) 固 \(m\)，去其固定有界当地 Kl 后，固定 t 的 \(s\mapsto-A/((p\rho)^2s t)\bmod\rho'\) 有 \(O(1+R/\rho')\) 重；\((n,w)=1\) 已存，模 \(\rho'\) 完整伸缩算子平方 \(\le\rho'\)，另一地同 c 的实际 \(jn\) 占位给 \(O(RK(1+DK/c)/(CL^2))\)。这里固定 t，不用给每 q 假造 \(R^2/w\) 密度。两 w 地全同位的交在真 c 类中直接按非零整数 \(jn\) 除数计；未旋转整 e 同原物理、或以每 \(t,n\) 的整 e 短和算 \(\sum_n|W(n/K)\Lambda(n)|^2\lesssim K L\)（\(K\gg t,\ u,\xi\)，各 e 在 t 上互异），故费用 \(\lesssim \mu(1+DK/c)\)。

更一般，给定每 \(c,s,t,m(p)\) 的一张有向图 \(\mathcal G\subset U_t\times U_t\)，双向度皆 \(\le M\)；一边必须保对应真实 \(en=r,e'n'=r'\) 的**整端**及它们的真实 \(e_t((r-r')/s)\)。在每真 \(m(p)\) 界 Schur 一次（出入度几何平均），整图 \(|\cdot|\le M\mathcal H_t\)。图与 \(\rho\) 整同位交时先在 \(m(p\rho)\) 单栏作同一 Schur，再对其非负 r 平方完成剩余 \(\rho'\) 处的 s 伸缩。\(e_t(r/s)\) 在同 r 的平方消，\(s(w)\) 不再在两份原 t 相里各取一次；每 \((jn\bmod c,r\bmod t)\) 按实际有号 \(jn\ne0\) 及其 j 因子读真实 n，后由 \(n(t)^*\)、\(L\ll t\) 唯一读 e；总二能 \(\lesssim RK L\)。故每个交的费用以及三地全交费用至多
\[
       M\,\frac{(1+\rho'/R) RK L}{C L^2}\,(1+DK/c)
                \lesssim M\mu(1+DK/c) .                              \tag{951′}
\]
两 w 地都同位时不用 s 算子。单地只因此时 \(1+R/\rho'\) 的真重数乘 \(\rho'/R\asymp1+\rho'/R\)（界到常倍）。这些都是在原 w 投影后重付的交，不是任意截取一个有号 FKM 图。取 \(M\le A^{.008}\)，故在新 e 表 (947′) 可同时去两处 Kl 输入相同，以及如上的整 t 图（自然包括对角），其 t 图自身平方标尺 \(\le A^{-.001600+o(1)}\)。余两真实 w 输入各异、r,r′ 不落给定 t 图的有号和未估；(924′) 中依 h,k 的 double-p、XY 图没有搬到这个 e 表上。
