# 31.16 的整有理剪切与真 Farey 图；第一盒满层相干谱

固定上游 [Codex #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，续 [03:34 的真低秩、普通谱与全 proper 层](2026-12-18-3116-coherence-and-first-box-proper-spectrum.md)。下列新比较各自在事前选权，不把不同正母或先前的谱掩膜直接拼合。

- **二素 31.16：** 有理剪切支付整个对偶整除列和不折回的新方向，留下原尺度别名。另在未加测试的原 #517 两钟可去真相干响应、得到实际素分母六矩；同一完整有号幅也可近似为一枚共同真素上的 Farey 图，仍保反密度，图上的宽有号和未估。
- **三素 31.16：** 三层有界矩阵测试的短行已付；对原**未加权**有号幅另作真实共斜率采样，在实际 Q 倍图内重付非单位孔、完整 t 正交，剩同一真实内有理差表作用在短素进程上的倒数和。并非从加权的短行测试推回原未加权净省。
- **第一盒：** 在原真实单位定点的同一长位移比较中，满层每两形式只剩至多一个精确短乘积比；短乘积相同、低高度以及整真同 k 的所有形式交可付，任意高比稠密异谱仍开。另给真实固定右端的常 Bessel 比较：原 p 孔通过完整正 Gram 的配方处理；这一新父只支付连续谱与 level-one，不能移用长位移父的其它旧层和异谱估计。

冻结引理未证；不声称整体 Lean 形式化。

## 二素：真正有理剪切的整宽对偶列

### 非整有理剪切在四地全活动的整 e=1 宽核中付掉一整个对偶方向，真正未付的是原时刻携带辅助素的分支

仍用 detgauss 的同一原未切两钟与双地物理 Haar 中心 \(\nu_c\)，\(U_c(b)=G_{\nu,c}(1/b)\) 于单位、其它有限地址与任一当地无穷处补 0，两地各自完整有限和为零。原 \(Q=S^2,\ K=SH,\ V=Q/K,\ T^2=QK,\ C=NS,\ c=ur,\ \mathfrak C=C^4/H^2\)。本稿新选正比较，不需先删任一有限秩；因而以下保整个普通高秩。归一是空间正平方，不是原一钟已有同等线性净省。

#### 1. 选择正父，不漏非整幺映射的全部原像和新孔

令 \(L=A^{.016}\)，任取一辅助素 \(p\in[L,2L]\)，与所有真外 \(u,r\)、真正内素 \(s,t\) 两两错开。亦可对所有这样的 p 作真平均（每 p 同价）。取 \(a\in\mathbb Z\) 的非负光滑概率权 \(w_p(a)=w(a/(pV))/\sum_{a'}w(a'/(pV))\)，其中非负固定 \(w\in C^\infty_c((1,2))\) 不全零；不要求 \((a,p)=1\)。对每个 p,a 将原本原方向 \((q_0,n_0)\) 送到
\[
  (q,n)=\mathrm{primitive}\,(p q_0-a n_0,\ p n_0),\qquad
                      q_0/n_0=q/n+a/p.                             \tag{1}
\]
原 \(q_0=st,n_0=jt-ks\)，或同素非零差 \(q_0=s,n_0=j-k\)，故 \((q_0,n_0)=1,\ p\nmid q_0\)。两坐标的公因数在 \(p^2\) 以内且无别的素，**不是处处等于 1**：\(p\nmid n_0\) 时为 1 或 p，\(p^2\mid n_0\) 时为 p；\(p\parallel n_0\) 时为 p 或 \(p^2\)，后者正当 \(q_0=a(n_0/p)\bmod p\)。固定 p,a 后是 \(\mathbb P^1(\mathbb Q)\) 的双射，按正负取原始整代表仍可唯一反推原方向，故无重复；两个原标签若在同一原有理地址的真实复权仍按原二范。丢去的公因数在每个真外素均单位。原 \(n_0=0,s=t\) 支独立照原 \(H/S\) 付，双中心本身在那里为 0。

取统一 \(Q'\asymp LQ,\ K'\asymp LK,\ T'^2=Q'K'\asymp L^2T^2\)，不用依 p 的盒；(1) 的真原像给 \(|q|\lesssim Q',|n|\lesssim K'\)。如前在正 #520 单高斯射线权 \(p_0\) 下，原 \((SH)^2+O(SH^3)\) 系数二范对每个 p,a 只作一次 Cauchy 后扩全本原整方向，再按 \(w_p\) 平均。真实投影表变为 \(U_c(b+a\bar p)\)，\(b=q/n\)，各地无穷不移、有限新孔 \(b=-a\bar p\)。完整逐地有限均值仍 0；未中心的物理缺素用 detprimitive (4) 和新标尺 \((L^2H^3/N^2+H^2/S)\max(N^{-1/2},\sqrt{F/S})\) 另付。新正母的共享 u/r/同 c 依 detprojective (4),(5) 在同一权重中独立回付，最坏 \(L^2H^3/N^2+H^2/(NS)\le A^{-.008182+o(1)}\)。所有含真 r 或两个小因子的 Möbius 型、以及单高斯改写前后的有限重合，依 detgauss §2 的真单素型 log 调制重付；完整有限第四矩由平移置换仍 \(\lesssim C^2N^2\)，小半径 \(R\lesssim T'/S\) 的容量为 \((H^2/S)\sqrt{L^2H/N}\le A^{-.029846+o(1)}\)。同一 m 的 \(m/T'^2\ge A^{.014896+o(1)}\)，取 .004 的短/长阈值仍有真唯一最短线及任意幂尾。于是新四异剩余是每 \(e=1,u,u'\) 的 \(p_{m,T'/e}\) 有号整和（等同最短线式），所有 a、所有 p 均用同一 \(Q',K'\) 及原 e 阈值。以下不把数值上稀薄的 η 掩膜直接当作算子范节省。

#### 2. 真有限 Fourier 及一个方向的实 Poisson；完整高秩的整除约束

写 \(U_c(b)=\sum_{\omega(c)} B_c(\omega)e_c(\omega b)\)，\(B_c(\omega)=c^{-1}\sum_bU_c(b)e_c(-\omega b)\)；完整有限逐地和为零故每个非零系数都在两地真单位，且 \(\sum_{c,\omega}|B_c(\omega)|^2\lesssim CN\)。四异 \(m=cc'\)，\(\eta=c'\omega-c\omega'\bmod m\) 为真正单位，故其对称代表 \(\eta_*\ne0\)。真实剪切乘子是 \(\sum_a w_p(a)e_m(a\bar p\eta)\)。展开同一 4 素 Möbius 伸缩沿本原射线涂回整格，依 detgauss 的逐地填孔和 \(\pm\) 两向，先按
\(q=bn(m)\) 合有限 b；若 n 在任何素处非单位则自由 b 的该处单位 \(\eta\) 给精确零（包括 n=0）。在 \((n,m)=1\) 的剩项对 q 作 Poisson。于是完整 e 份是
\[
 {Q'\over2e}\sum_{c\perp c'}\sum_{\omega,\omega'}
 B_c(\omega)\overline{B_{c'}(\omega')}\sum_a w_p(a)e_m(a\bar p\eta)
 \sum_{\substack{(n,m)=1,\ k n=\eta\ (m)}}
 {\cal K}_0\!\left({Q' k\over em},{e n\over K'}\right),\qquad
 {\cal K}_0(x,y)=2\pi(y^2-x^2)e^{-\pi(x^2+y^2)}.                   \tag{2}
\]
这里 \(Q'/(2e)\) 在真实 \(c,c'\) 双和内按该 e 取值。号为正的 \(kn=\eta\) 可取，因为一维 Fourier 的高斯多项式对 k 偶。k、n 是两个真正有号非零整数，非单位 k 亦不可能。高斯使 \(|kn|\le A^{o(1)}m K'/Q'\asymp A^{o(1)}m/V<m/2\) 外的整个绝对尾可取任意负幂（可具体软截 log 幂）；此时 \(kn=\eta_*\) 字面成立，而不是仅在 m 处整除。

如 \(p\nmid kn\)，因为 \(|kn|<m/2\)，\(\|\bar p kn/m\|\ge 1/(2p)\)：最短代表 k* 若满足 \(|k^*|<m/(2p)\)，则 \(pk^*=kn\) 字面，矛盾。光滑 a 的完整实 Poisson 给 \(\sum_a w_p(a)e_m(a\bar p\eta)\ll_B V^{-B}\) 任 B。因此在 (2) 中连同全部真实普通 \(B_c,B_{c'}\)，**整个不含 p 的谱阵**可任意幂删。若对 p 也平均，在 \(|\eta_*|\lesssim m/V\) 内每个真实外频对至多除数个 p 可命中（无共同中央 η=0）；这仅是精确支撑说明，不由此直接对旧任意有号大筛乘 \(1/L\)。

#### 3. 在未取绝对值的剩表内真正支付所有 \(p\mid k\)，及其与 \(p\mid n\) 的整个交

对 (2) 的高斯全长整和，记子表 \(g_n\mid n,\ g_k\mid k\)，其中这里 \((g_n,g_k)=(1,p),(p,p),(p,1)\)；固定 p 后都与 \(m\) 互素，\(g=g_ng_k\) 是 p 或 \(p^2\)。**先在原有号和**置 \(n=g_n n',\, k=g_k k'\)，在两个端点分别换真有限频 \(\omega=g\widetilde\omega\bmod c,\ \omega'=g\widetilde\omega'\bmod c'\)。于是原 \(B_c\) 变 \(B_c(g\widetilde\omega)\)，同一 \(w_p(a)\) 的调制变
\(e_m((a g/p)\widetilde\eta)\)， \(\widetilde\eta=c'\widetilde\omega-c\widetilde\omega'\)，同余完整变成 \(k'n'=\widetilde\eta(m)\)。令
\[
 Q''=g_k Q',\qquad K''=K'/g_n,\qquad
          U^{(g)}_c(b)=U_c(\bar g b).
\]
按 (2) 的逆 Poisson，这张精确子表等于
\[
 {1\over g_k}\sum_a w_p(a)\,
    {\mathscr L}_{e;Q'',K''}
       \big(U^{(g)}_c(\,\cdot+a g/p),\,U^{(g)}_{c'}(\,\cdot+a g/p)\big).
                                                                    \tag{3}
\]
这里 \(\mathscr L_{e;Q'',K''}\) 定义为 **\(p_{m,\sqrt{Q''K''}/e}\) 的原四异双线性和**，不同长宽的 SL₂ 形变照新 \(Q'',K''\)。当新半径超过自对偶时不必、也不称它仍是一根最短线；归约 (3) 只要求已证的完整 Poisson 与标准射影格。\(U_c^{(g)}\) 的真正 Fourier 证实为 \(B_c(g\widetilde\omega)\)；不依 \(a,c'\) 的置换及同一真整数移位均保逐地零均、位点的原孔、两地无穷零及完整二能量。实际个位相位与两份复权均同原；非单位样本没有先丢。

对 (3) 的每个真实 a（即使 \(ag/p\) 很大）在新形变按 detsheargram (5) 的 16 型 log 分离，先 #571，分别 #569 在同 u、同 r 和 #567 同 c 独立扣还。因为只估这张**同一有号子表**，a 的移位无需重新把原系数编入 \(Q'',K''\)，也绝不对每个 \(c,c'\) 先绝对。由 (3) 真前因，归一相对 \(\mathfrak C\) 至多
\[
  {1\over g_k}(C^2+Q''K'')\,CN/\mathfrak C
       \lesssim {H^2\over g_k S}+{L^2 H^3\over g_n N^2}.             \tag{4}
\]
故 \(p\mid k\) 的**整个**四异本原频普通块（无任何低秩或实 ξ 附加门）以及 \(p\mid k,\ p\mid n\) 的完整交，\(g_k=p\asymp A^{.016}\)，各得 \(A^{-.008182+o(1)}\)：两紧共角分别 \(2h-\sigma-.016=-.009266\)、\(3h-2\nu+.032=-.008182\)。逐真实 e 的界一致，适用于同 \(Q',K'\) 下的 e=1、u、u′，真主段 e=1 没退成仅小 D 或有限维。此前的非命中 p 尾以 log 幂截、还入这三张全长 Gaussian 子表亦只损任意幂，故精确有号容斥
\[
 \mathscr L'_{e}=\mathscr L'_{e,p\mid n}+\mathscr L'_{e,p\mid k}
                 -\mathscr L'_{e,p\mid n,\ p\mid k}
                    +O(A^{-\infty});
 \quad
 |\mathscr L'_e-\mathscr L'_{e,p\mid n}|
              \lesssim \mathfrak C\, A^{-.00818+o(1)}.             \tag{5}
\]
不声称所有 p 可固定不除每一个 \(\eta_*\)，也不借外谱事件的概率来付 (4)。

剩余 \(p\mid n\) 在 (3) 为 \(Q''=Q'\asymp LQ,\ K''=K'/p\asymp K\)，源 \(U_c((b+a)/p)\) 的真实完整有号四异核，并且 p 可按同一规则平均。此处 \(g_k=1\)，(4) 仍有 \(H^2/S\) 的正缺口；若再互换两个实对偶变量，旧容量会成为新对偶体积，不能藉对称性再取一次 \(1/p\)。此工作真的将未切高秩的整宽核限为时刻携带辅助素，无原冻结目标或其 e=1 余项已闭之说。

## 二素：保留辅助素的方向与折回别名

### \(p\mid n\) 存留列再分：所有保留辅助素编号的高秩方向实付，只有回到原大小的整数别名仍开

接 detrationalshear (5)，用原先就许可的**整辅助素平均** \(M^{-1}\sum_{p\in[L,2L]},\ L=A^{.016},\ M=L A^{o(1)}\)，以及每 p 的真概率 \(w_p(a),\ a\asymp p V\)。仍是每份四异真 \(e=1,u,u'\)，未截真实 \(U_c\) 的秩或宽频。不说原 \((s,t,j,k)\) 短表所有命中大都能由稀度付去。

#### 1. 先在真实 16 个本原射线伸缩中换变量，而不是给任意整倍一份大筛

前稿 (3) 取 \(g_n=p,g_k=1\)。设 \(d\mid m=cc'\) 为 4 个原外素 \(u,r,u',r'\) 的某一个指定子集（只在本稿写作 d，不是原物理素分母）。其有号项精确为
\[
 {1\over M}\sum_{p}\sum_a w_p(a)
 \sum_{\substack{x=(q,n_1)\in\mathcal U\\ c\perp c'}}\mu(d)\,
 p_0\!\left(ed\sqrt{(q/Q')^2+(p n_1/K')^2}\right)
 U_c\!\left({q+a n_1\over p n_1}\right)
 \overline{U_{c'}\!\left({q+a n_1\over p n_1}\right)}.             \tag{1}
\]
\(\mathcal U=\mathbb Z^2_{\rm prim}/\pm,\ Q'\asymp LQ,\ K'\asymp LK\) 同前稿。各处表达式均按射影计算，\(n_1=0\) 或任一端所需无穷远使该端为零，因此全局 \(n_1=0\) 可不计。式 (1) 沿本原射线合过所有整倍，故此刻没有未计的 \((q,n_1)>1\) 平行重数。不同 \(c,c'\) 的 \(d\) 及 e 未擅自固定成同整数。

记 \(q_*=q+a n_1\)。若 \(p\nmid q_*\)，则 \(Y=q_*,Z=p n_1\) 是**原始两坐标**，且对给定 \((Y,Z)\)、p、a，原唯一 \(n_1=Z/p,\ q=Y-aZ/p\)。反向条件刚好 \(p\mid Z\)（输入原始已保）。现在两真端的有号求值都为 \(U_c(Y/Z)\)；**不是**每个 p 带另一张任意源。对给定非零 Z，只除数多 p 可能；这一省出现在一张可真正移到正范外的公共物理权上，非在原频对的逐项上界上。

详细地按位置型 \(r_0=e_0d_0\) 表示固定的尺度，\(ed/r_0\asymp1\)；比较正权 \(P\) 取 #520 (2)。令
\[
 z=r_0\sqrt{(Y/Q')^2+(Z/K')^2},\quad
 z_{p,a}=r_0\sqrt{((Y-(a/p)Z)/Q')^2+(Z/K')^2}.
\]
\(a/p=O(V),\ Q'/K'\asymp V\)，所以 \(z_{p,a}\asymp z\) 一致，包括长椭圆的两端。取在实际 \(\log(ed/r_0)\) 范围为一的固定紧帽，将 \(p_0(e^w z_{p,a})/P(z)\) 在 w 展 Fourier，其 \(\xi\) 系数绝对值 \(\ll (1+|\xi|)^{-2}\)，与 p,a、\((Y,Z)\) 无关（单高斯射线权及其任意固定正 log 导数近零有界、远处任意快衰，且两半径可比）。此时 \(p\mid Z\) 与各 a 的实系数都在已经分成左右标量 \(e^{i\xi\log(ed/r_0)}\) 后的 **同一真实四异行和外**。合 \(\sum_a w_p(a)=1\) 与至多 \(\tau(|Z|)\) 个 p，得到外包络 \(A^{o(1)}P(z)(1+|\xi|)^{-2}/M\)。可先在 z 及 \(|Y|+|Z|\) 的多项式范围截 \(p_0\) 任意幂尾，不向非多项式 Z 无条件声明同样除数软界；延回正 P 时已不需其除数。

按 detpoisson (2),(3) 的**真实有号行**，在各 \((Y,Z),\xi\) 先合 c,c′ 后才取模：全平方两端 #571、同 u 或 r 的正范 #569 和同 c 的 #567 独立扣还。故每个伸缩型及合全部后的这个不别名块，以原 \(\mathfrak C\) 归一至多
\[
 {1\over M}(T'^2+C^2)\,CN/\mathfrak C
 \ \lesssim\ {H^2\over L S}+{L H^3\over N^2}
 \ \le A^{-.009266+o(1)} .                                         \tag{2}
\]
两紧共角 \(-.009266,-.024182\)。若 d 含若干真素当然半径更小，不需另加一份省。这是整个 \(p\mid n\) 余列的本原空间中 \(p\nmid q+a n_1\) 的真实全宽有号贡献，连同各实际层及实窗；不是在正母中对任意外权筛后的频谱说“多数 p 不整除”。

#### 2. 同一个真别名的精确折回及其无法免费取得的因子

若 \(p\mid q_*\)，因 \((q,n_1)=1\) 知 \(p\nmid n_1\)；唯一原始方向是 \(Y=q_*/p,\ Z=n_1\)。反向为 \(q=pY-aZ,\ n_1=Z\)，在给定原始 \((Y,Z)\) 下，恰当 \(p\nmid Z\) 才仍原始。两侧又是 \(U_c(Y/Z)\)。因此剩余 (1) 中实权为
\[
 {1\over M}\sum_{\substack{p\sim L\\p\nmid Z}}\sum_a w_p(a)
    p_0\!\left(ed\,p\sqrt{((Y-(a/p)Z)/Q')^2+(Z/K')^2}\right).     \tag{3}
\]
在每型中亦可将 (3) 补回全部 p：对被添 \(p\mid Z\) 用上面的同一真因子数论证，现在参考半径
\(r_0\sqrt{(Y/Q)^2+(Z/K)^2}\)，小 p 改成 \(p/L\asymp1\) 的统一光滑伸缩，费用 \((H^2/S+H^3/N^2)/M\le A^{-.009266+o(1)}\)。两种 p 条件绝非同一物理输入：式 (2) 的 \(Z=p n_1\)，(3) 的 \(Z=n_1\)。

这样 detrationalshear (5) 三份 e 的所有未付项，都只剩原普通 \(U_c(Y/Z)\overline{U_{c'}(Y/Z)}\) 对原大小 \(Q,K\) 的真实整数方向，在每个 \(d|m\) 乘 \(\mu(d)\) 和这一个共同的 sheared \(p_0\) 概率混合 (3)（也可按所证补除数孔）。非别名负幂并不是对这张主表的收益：若 \((Y,Z)\) 是一条真正原大小的方向，所有 \(p\nmid Z\) 与整段许多 a 都可产生其别名，因此 (3) 一般是常量尺度，不能再除 M。这既准确定位限制，也是避免将在扩盒内删掉大量新增方向误报成原宽有号主项已经支付。

## 二素：原真 #517 分母的无别名框架

### 原两钟的真素分母无别名框架：直接删原未加权幅的整端相干成员，并给两端大素指纹的实际分散度

这不是上一份扩盒/别名父，也不把不同充分比较互拼。直接取 pinned #517 §2 的 31.16 真素位置：\(c=ur\asymp C=NS,\ u,d\asymp N,\ r,s\asymp S,\ d=u-g\ell\) 真素，\(1\le g\lesssim F,\ell\asymp P,\ (g,d)=1,\ (A,c)=1\)。每 c 真行 \(i=(g,d,\ell)\) 满足原孔，\(Y_i\equiv Ag/d(c)\) 是单位，实际非负权 \(0\le w_i\lesssim1\)；全体 \(\ell,g\) 已至多 \(PF\lesssim N\) 行。先按原分离后一帽去外实模式，再以其可积分量恢复。原 p 与本文辅助素不混。粗规模记 \(K=SH,\ \mathcal R=C^2S\)。

#### 1. 真实两钟、原比较和任意数据固定的全阶探针

固定两份允许不同的原 \(s,j\) 平滑钟
\[
 F_c(x)=\sum_{\substack{s\ \mathrm{true}\\s\nmid c}}\sum_{j\ne0}
       \beta_s\psi_s(j/H)e_c(xj\bar s),\qquad G_c(x)\ \hbox{同类}.
\]
保所有真素/非零 j/原共同颜色；\(r=s\) 的原门可照既有不交颜色处理；原平滑尾按软帐。实际要估的正两钟 \(T(F)=\sum_{c,i}w_i|F_c(Y_i)|^2\) 的**尺度就是 \(\mathcal R\)**：再以 \(X_0=N^2S\) 个原行 Cauchy 回 #517 (4) 原绝对一钟的 \(C^2\) 尺度，因为 \(X_0\mathcal R=C^4\)。两份钟的物理有号配对记 \(T(F,G)\)。从未另裁的原完整 \(F\)，由 detprojective (3)/#571、真实同素/缺 Haar 轴按 detdivisor/primitive 的既有付款，有先验
\[
             T(F)/\mathcal R,\ T(G)/\mathcal R
             \lesssim (H^2/S+H^3/N^2)^{1/2}\le A^{.003367+o(1)} .   \tag{1}
\]
这个略超预算的上包只用在确切完整的原钟；不把乘性截后任意表当回原短 j/s。

在模 c 的完整单位群写 \(F_c(x)=\sum_{\chi(c)}a_{c,\chi}\chi(x)\)、\(G_c=\sum b_{c,\psi}\psi\)，系数按 \(\varphi(c)^{-1}\) 归一、允许局部非本原；物理未归一 \(\sum_{x^*}|F_c(x)|^2=\varphi(c)\sum_\chi |a_{c,\chi}|^2\)。不同真素 s、非零短 j 的 \(j/s(c)\) 相同会以 \(SH\ll c\) 升成整等，而 \(0<|j|<s\) 强读回 s,j。故实际每 c 的 \(\sum |a_{c,\chi}|^2,\sum |b_{c,\chi}|^2\lesssim K\)，原单位限制仅在非负范中扩大。记 \(\widehat\mu_c(\theta)=\sum_i w_i\theta(Y_i)\)，\(|\widehat\mu_c|\lesssim N\)。真实原幅即 \(\sum_{c,\chi,\psi} a_{c,\chi}\bar b_{c,\psi}\widehat\mu_c(\chi\bar\psi)\)；物理观察仍在原有序几何行。以下对这种有号表给新增结构而非预设系数随机。

令 \(L=A^{.270},\,\mathcal P=\{p\text{ 素}:L\le p\le2L\},\,M=\#\mathcal P=L A^{o(1)}\)。\(L<d,u,r,\ LF<S\) 俱有固定余量。最关键是**每 c 处的真映射**
\[
             (i,p)\longmapsto pY_i=Apg/d\pmod c
                         \quad\hbox{的纤维}\ll A^{o(1)}.           \tag{2}
\]
相等时消真实单位 A 得 \(p g d'=p' g'd(c)\)；整数绝对值均 \(\lesssim LFN\ll C\)，必字面相等。\(d\) 真素、大于 \(p,g\)，从而 \(pg/d\) 已既约，正分母 d 和整数分子 \(m=pg\) 同时读回。p 只可为同一 \(m\) 的素因子；给定 p 再得真 g 与 \(\ell=(u-d)/g\)。即使 p 整除 g，仍只除数重；没有类似短 \(\ell/p\) 的同素坏别名。各行原少量槽标重数依旧软。若把 d 先扩大为任意整数，不能照抄这一条。

在 p 空间 \(\mathbb C^M\) 令 \(z_\chi=M^{-1/2}(\bar\chi(p))_p\)。任一逐 c 选定的收缩 \(\mathsf D_c\) 可依实际全部数据，不得随每个正在评估的 \((i,\chi,\psi)\) 任意重选。把线性谱乘子 \(z_\chi^*\mathsf D_c z_\psi\) 放在上述原有号表。展开为按 \(p,p'\) 的真正 \(M^{-1}\mathsf D_{c,pp'}F_c(pY_i)\bar G_c(p'Y_i)\)；每真行用矩阵收缩、再合行 Cauchy 及 (2) 得
\[
 |T[z_\chi^*\mathsf D_c z_\psi]|
 \lesssim M^{-1}\sum_c\|F_c\|_{\ell^2(x^*)}\|G_c\|_{\ell^2(x^*)}
 \lesssim \mathcal R H/M\le \mathcal R A^{-.099862+o(1)}.            \tag{3}
\]
共轭/转置的矩阵按 Hermitian 配对改写而不改范。不同 c 可取与该处实际相关矩阵的极分解一致的探针，故 (3) 同时是实际跨角色矩阵的迹范和界；它本身**不是**无乘子 \(h=1\) 的估计。

#### 2. 真的 \(h\equiv1\) 衔接：一个端全部 \(E_c\) 与另一端任意原宽成员

每个 c 任给秩 \(\le J\) 的正交投影 \(\Pi_c\)（同样可按全部源选）。定义 \(E_c=\{\chi:\|\Pi_c z_\chi\|^2>\tau\}\)。这时完全不限制 E 的角色数。取真实正交基 \(v_l\) 并令 \(h_l(\chi)=z_\chi^*v_l\)，\(D_\chi=\sum_l|h_l(\chi)|^2\)。在 E 上用**精确重建**
\[
   F_{c,E}(x)=\sum_{l=1}^J M^{-1/2}\sum_{p\in\mathcal P} v_l(p)
                    F_{c,l}(p x),\qquad
   a_{c,l,\chi}=a_{c,\chi}{\bf1}_E\,\overline{h_l(\chi)}/D_\chi.     \tag{4}
\]
因 \(\sum_l\sum_\chi|a_{c,l,\chi}|^2\le\tau^{-1}\sum_\chi|a_{c,\chi}|^2\)，不必把除法分别付 J 次。每个 l 用 \(\|v_l\|=1\) 和 (2) 在完整行上给 \(M^{-1}\|F_{c,l}\|_{\ell^2(x^*)}^2\)，再对 l 作正平方 Cauchy 只付 J，故
\[
  T(F_E)/\mathcal R,\ T(G_E)/\mathcal R\ \lesssim\ HJ/(M\tau).
                                                                    \tag{5}
\]
现在选 \(J=\lfloor A^{.039}\rfloor,\ \tau=A^{-.039}\)，真最坏 \(h-.270+.078=-.021862\)。即便 (3) 未说明常数权，(4),(5) 确切支付**不附探针**的原幅中该端 \(E_c\) 的全部正平方。以 (1) 在原物理行 Cauchy，\(T(F_E,G)\)（或另一侧互换）的原有号幅归一 \(\le A^{(-.021862+.003367)/2+o(1)}\le A^{-.009247+o(1)}\)；若另一端已去 E，用物理根范三角 \(T(G-G_E)^{1/2}\le T(G)^{1/2}+T(G_E)^{1/2}\)。因此在**同一原两钟** \(h\equiv1\) 的两侧可各删这份 E 后再估原互补，完全没假设新补表的 j/s 稀结构仍在。

为使剩谱具有数据可检验的内在限制，对非零能量的两原钟设
\[
 \Sigma_A=\frac{\sum_\chi |a_{c,\chi}|^2 z_\chi z_\chi^*}{\sum_\chi|a_{c,\chi}|^2},
 \qquad \Sigma_B\ \hbox{同理}.
\]
取 \(\Pi_c\) 为 \(\Sigma_A+\Sigma_B\) 的最大 J 个本征向量张成的投影；零端无项。因为总迹 2，补处范 \(\le2/(J+1)\)，而对每个未删实际 \(\chi\)，投影处的平方质量 \(\le\tau\)。在一个真实正二范中把试验向量按 \(\Pi_c+(I-\Pi_c)\) 拆两块，得到
\[
 \left\|\frac{\sum_{\chi\notin E}|a_{c,\chi}|^2z_\chi z_\chi^*}{\sum_\chi|a_{c,\chi}|^2}\right\|_{\rm op},
 \quad
 \left\|\frac{\sum_{\psi\notin E}|b_{c,\psi}|^2z_\psi z_\psi^*}{\sum_\psi|b_{c,\psi}|^2}\right\|_{\rm op}
       \ll \tau+1/J\lesssim A^{-.039}.                              \tag{6}
\]
归一均相对于**未截各自总能量**，不将两向量解释为两个独立随机量。其对所有长辅助素的复线性组合同时成立，而非仅点名少数角色。相应两余谱下按 \(|a_\chi|^2|b_\psi|^2\) 加权的 \(|z_\chi^*z_\psi|^2\) 平均亦由正矩阵 trace 至多这同一幂（按原范归一）。

#### 3. 同父再付真实比值响应过大的全部边

每 c 定 \(\sigma(\theta)=M^{-1}\sum_{p\in\mathcal P}\theta(p)\)。因 \((2L)^2<c\)，完整单位角色的正交四矩只计 \(p_1p_2=p_3p_4\) 的**真整等号**，故 \(\sum_{\theta(c)}|\sigma(\theta)|^4\lesssim C/M^2\)，含主角和任何诱导角。取边图 \(|\sigma(\chi\bar\psi)|\ge A^{-.022}\)，固定 \(\chi\) 或 \(\psi\) 的另一端度都 \(\lesssim C M^{-2}A^{.088}\)。用 \(|\widehat\mu_c|\lesssim N\) 后原两向 Schur、逐 c 的真实两钟 Parseval，归一至多
\[
  (H/S)\,C M^{-2}A^{.088}
        = H N M^{-2}A^{.088}\le A^{-.006564+o(1)}.                  \tag{7}
\]
真实最坏 \(h+\nu-.540+.088=-.006564\)。可在 (4) 的删除之后依实际余端来用，因一侧掩膜的完整单位 Fourier 二范不增；并未在事先尚不知的双边图内再声称 (4) 可用。因此剩的是两侧同时满足 (6)、且每对真 \(|\sigma(\chi\bar\psi)|<A^{-.022}\) 的**原 \(\widehat\mu_c\) 有号和**。四地真本原、低幅高幅、其它正父等若另有掩膜不能自动叠接。

这份原始宽谱分散条件来自 \(d\) 真素且 \(LF<S\) 的硬算术，并给了无乘子原两钟的真负误差。仍要估这些低响应而大量的不同真角色在同一 \(\widehat\mu_c(\chi\bar\psi)\) 下是否抵消；(6),(7) 本身不证明全 31.16。

## 二素：原真分母的六矩和双钟真实响应

### 真分母 d 的原比角：把立方整积先按真实 u 行归类，再在所有真 r 上取本原大筛，得到对角级六矩及完整两钟上的逐 g 普通响应

直接从 pinned #517 §2 (3),(4) 的未抽两钟正处开始，记号同 nativeprimeframe。\(u,d\sim N,\ r,s\sim S\) 为真素，\(d=u-g\ell>0,\ g\lesssim F,\ \ell\asymp P=N/F,\ c=ur\sim C=NS,\ Y=Ag/d(c)\)；目标正幅 \(\mathcal R=C^2 S\)。原外复权在一钟绝对值或 Cauchy 处先提出，本稿**事前**在正比较取统一行权 \(w_i=1\)。保真 d 素及 \((d,A)=1\)、真 \(\ell\) 的独立范围/槽与符号方向。\(d,u\ll r,\ g<d,u,r\)，故 d 与外 r 的互素是自动的；原 r 与 s 不同取不交固定色，另有 r 的真实素窗和 \(r\nmid A\) 可保。由此固定 \(u,g\) 的集合
\[
 {\cal D}_{u,g}=\{d:\ d=u-g\ell\text{ 是原允许真素}\}
\]
**不随 r 换**。若原谱分离后含其它有界外位置权，它绝不能在下面的 r 大筛里逐 r 带入：从上述完整正比较挑行、或在第一次 Cauchy 提出才可。保留固定色，真实内钟的两个复系数及 Schwartz 模式并不随 \(u,r,g,d,\ell\) 改换。\(H=A^{h+o(1)}, F=A^{f+o(1)}, S=A^{\sigma+o(1)}\)。以下软因子统一。

#### 1. 两处真主角、各 g 的原复谱与正概率归一

记 \(\mu_{c,g}=\sum_{d\in{\cal D}_{u,g}}\delta_{Ag/d}\)，\(\mu_c=\sum_g\mu_{c,g}\)，此处物理范是对完整单位群**未归一**计数；真行数每 c 至多 \(FP\lesssim N\)。以 \(\hat\mu_c(\theta)=\sum_y\mu_c(y)\theta(y)\) 为约定，实际
\[
 \widehat{\mu}_{c,g}(\theta)=\theta(Ag)D_{ur,g}(\theta),\qquad
             D_{ur,g}(\theta)=\sum_{d\in{\cal D}_{u,g}}\bar\theta(d).
                                                                    \tag{1}
\]
相同 g 的不同真 d 不重，所有 g 的联合物理地址亦由 \(FN<c,(g,d)=1\) 单射，固定有序槽可先拆。每个真原两钟 \(U_c(y),V_c(y)\) 在 \(y^*\) 的乘法系数记 \(a_{c,\chi},b_{c,\psi}\)，则一条 \((\chi,\psi)\) 边中的比角**确切**是 \(\theta=\chi\bar\psi\)，不是两端独立的第三个角。本稿先不截任何内部角，之后可如 §3 恢复两份 ordinary。 

若 \(\theta_r=1\)，源是完整物理 Haar \(H_r\mu\)：定真实 \(y_u\)，原 \(y_u=-A/\ell(u)\) 在短 \(\ell<u\) 唯一，故这条纤维至多 \(O(F)\)，均值高度 \(\ll F/S\)。若 \(\theta_u=1\)，固定 \(y_r\) 由 \(FN<r\) 和既约 \(g/d\) 真整升读回唯一原行，均值高度 \(\ll1/N\)。两个 Haar 都是正；交是两次真均值，按两投影望远镜。仅用完整单位二范，若两端各已任作一侧 Fourier 收缩（无额外双端散图），则上述两有号支及交相对 \(\mathcal R\) 分别 \(\ll HF/S,\ H/N\)：每 c 的两端单位二范乘积 \(\ll cSH\)，只乘这段实际均值的 sup。也可在源的单位二范把两主正交去掉，再用下述全四范。以下 \(\theta_r\ne1\)，允许所有 \(\theta_u\) 求正矩；最终可取两地都非主。

#### 2. 真同余整数三积的大筛无需支付 \(P^6/(NS)\) 容量

对每 \(u,g\) 设 \(A_n=\#\{(d_1,d_2,d_3)\in{\cal D}_{u,g}^3: d_1d_2d_3=n\}\)。它在真 \(n\ll N^3\) 上，真素唯一分解给 \(A_n\le6\)，重复素亦包括，故 \(\sum_n A_n^2\ll P^3\)。若固定真有界独立系数可取其三重卷积用同一上包。展开立方、对 u 全角先作确切正交：
\[
 {1\over u-1}\sum_{\theta_u(u)}
 |D_{ur,g}(\theta_u\rho)|^6=
 \sum_{a(u)^*}\left|\sum_{n\equiv a(u)} A_n\bar\rho(n)\right|^2,
       \qquad\rho\bmod r.                                          \tag{2}
\]
有源 n 都与 u,r 互素。对每 a 写 \(n=a+u m\)。若 \(\rho\ne1\)，模素 r 本原的 Gauss 模长为 \(\sqrt r\)；将 \(r-1\) 单位角的精确正交用于这个**非负上界**（Gauss 已在本原 \(\rho\ne1\) 处提出）得
\[
 {1\over r-1}\sum_{\rho\ne1}
       \Big|\sum_{n\equiv a(u)}A_n\bar\rho(n)\Big|^2
 \le {1\over r}\sum_{b(r)^*}
       \Big|\sum_{m}A_{a+u m}\, e_r(bm)\Big|^2 .                  \tag{3}
\]
这里原 \(\mathrm e_r(b_0 a)\) 在正方内为公共模一；\(b=b_0 u(r)\) 真置换所有非零类。跨真 r 的 \(b/r\) 都既约、彼此 \(1/O(S^2)\) 分隔。对同一个 \(A_{a+um}\) 用普通加性大筛；m 真长度 \(O(N^3/u)=O(N^2)\ll S^2\)。故 (3) 合 r 仅费 \(S^{-1}(S^2+N^2)\ll S\) 乘 \(\sum_{n\equiv a}A_n^2\)。合 a、u、g 给真正对角阶
\[
 \boxed{\quad\sum_{c=ur}\sum_{g\lesssim F}
  {1\over\varphi(c)}\sum_{\theta:\theta_r\ne1}|D_{ur,g}(\theta)|^6
           \lesssim C F P^3 .\quad}                                \tag{4}
\]
不是把所需的有号幅做平方后正好剩对角；(4) 是对真源谱的正估计。单独固定每个 \(u,g\) 也有 \(S P^3\)。其中一次 r 均方确在 \(\rho\ne1\) 上；不先支付全主的 \(P^6/C\)，也不假本原角色在真 d 上有逐点方根消去。

#### 3. 在完整原右两钟回付每 g 的高低部分，不是只说为数稀少

令 \(U,V\) 是该同一留色父的真实完整钟，或 bothordinary (1)–(4) 从这两钟得到的各自普通投影。后者先对原 \(\mu\) 用该稿预算有序替换，然后在本稿新的源度量中仅调用已证两份普通钟的完整四范。真式均有
\(\sum_{c,y^*}|U_c|^4,\sum_{c,y^*}|V_c|^4\lesssim C^2(SH)^2\)；
**不是**任意依 c 的一侧 r/u 谱剪枝都自动有此四范。任一固定单位复源 \(v_c\) 的实际有号贡献因此满足
\[
        {|T_v(U,V)|^2\over\mathcal R^2}
         \lesssim {H^2\over C^2}\sum_c\|v_c\|_2^2.                  \tag{5}
\]
逐 \(c,g\) 以 (1) 的真**原** \(D_{ur,g}\) 给每个 \(\theta=\chi\bar\psi\) 打标签，取
\(T_+=\sqrt P A^{.0150},\ T_-=\sqrt P A^{-.0300}\)。
在 \(\theta_r\ne1\) 上分别令 \(\mu_{g,+},\mu_{g,-}\) 是真 \(\mu_{c,g}\) 在 \(|D|>T_+\)、\(|D|<T_-\) 的乘法 Fourier 正交投影；也可只保 \(\theta_u\ne1\)。在同一物理空间合 g 时诚实付一次 F：\(\|\sum_g\mu_{g,\pm}\|_2^2\lesssim F\sum_g\|\mu_{g,\pm}\|_2^2\)。高部用 (4) 除 \(T_+^4\)，低部用每相应角不超过 \(T_-\) 及完整角总数 \(\varphi(c)\)。所以
\[
 \sum_c\|\sum_g\mu_{g,+}\|_2^2\lesssim {C F^2P^3\over T_+^4},
 \qquad
 \sum_c\|\sum_g\mu_{g,-}\|_2^2\lesssim C F^2 T_-^2 .               \tag{6}
\]
(5),(6) 的两平方归一是
\[
 {H^2 F\over S}\,A^{-4(.0150)},\qquad
 {H^2 F\over S}\,A^{-2(.0300)}
  \ \le\ A^{-.005724+o(1)}.                                        \tag{7}
\]
PQ 共角 \(\nu=.275288\pm.000010,\pi=.499582\pm.000010,\eta=.061696\pm.000010,\ j_0=.166050\) 或 \(.172850,\ \sigma=\pi-j_0,\ f=\nu-j_0-\eta,\ h=\nu+\sigma+\pi+\eta-1\)；最坏 \(2h-\sigma+f=.054276\)。本稿真有号线性幅单独有 \(-.002862\)，不能拿平方数当线性节省。阈值在几何源而非左右钟，故任何**固定比角**掩膜可共同带入 (6)（相同 \(\theta\) 不随 g 换的掩膜还可在合 g 之后作收缩）。例如只在原 \(Q_c=\widehat\mu_c\) 典型处求和：原全源 Q 高低以其既证四矩/Parseval按 (5) 在该同一父先付，再在 \(\sum_g\mu_{g,\pm}\) 施该固定乘性投影。不在这里先换加性几何高低，也不把 nativeprimeframe 任意一侧投影后旧钟的全四范视作不变。

故原有号双钟可归至两个右真普通单钟、比角两地本原、且对每**当前真 g** 只有
\[
  \sqrt P A^{-.0300}\le
   \left|\sum_{d=u-g\ell\ {\rm true}}\bar\theta(d)\right|
              \le\sqrt P A^{.0150}                                  \tag{8}
\]
时才保留真实 \(\theta(Ag)D_{ur,g}(\theta)\)。各 g 的不同相位与掩膜均在原量，(8) 不假相互独立，不把逐 g 方根典型当作原全有号相消。原真正的普通段仍需证净幂。

## 二素：原未测试两钟的共同真实 Farey 采样

### 整个未加探针的两钟源共用一枚真外测试素数：按原 g/d 对偶去常数，逼入真正极短的整 Farey 行列式

直接取 pinned [#517 §2(3),(4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的真素 PQ 行，\(c=ur\asymp C=NS,\ d=u-g\ell\sim N\) 真素，\(1\le g\lesssim F,\ \ell\asymp P=N/F,\ s,r\sim S\) 真素，\(H\asymp_{\log}N P S^2/A\)，实际 \(0<|j|\ll H A^\tau\)。\(F_c,G_c\) 是原两份可不同的**完整**实模式钟，\(Y=Ag/d(c)\) 真单位，\(T=\sum_{u,r,g,d}w_{urgd}F_c(Y)\bar G_c(Y)\)，完整正幅标尺 \({\cal R}=N^2 S^3\)。不使用逐 c 的仿射匹配、不先剪角色，亦不把上份 denominatorgram 的普通谱经逆 Fourier 当这个原钟。可保真实 \(0\le w\lesssim1\) 或有统一界的原有号量（绝对总和以两正幅 Cauchy）。原 r,s 不同比色固定；其它物理门保。新取样作用于**完整有号两钟幅**，并不会使尚待估的整墙自动过线。

#### 1. 真整数分数的重量与 #567 对偶：既不任意选择每 c 的“好”行，也不忽略无穷远

令
\[
 B_{d,g}=\sum_{\substack{\ell,\ u=d+g\ell\ {\rm true}\\r\ {\rm true}}}
            w_{urgd} F_{ur}(Ag/d)\overline{G_{ur}(Ag/d)},\quad
                         T=\sum_{d,g} B_{d,g}.                        \tag{1}
\]
给定 \((d,g)\)，允许的 \(\ell\) 至多 \(O(P)\)、r 至多 \(O(S)\)。对真单位点，非零 j 的原 Schwartz 钟逐行 \(\lesssim S\)：可写满 j 的 Poisson 窗后除去 j=0，取 \(0<Y<c\) 代表、按 \(s\mid Y+k c\) 的非零真整数除数和 \(O(1+S/H)\) 个 k 计；单 \(s\) 的光滑尾统一。故 \(\sup|B|\lesssim P S^3\)。另一面**不是**此 sup 乘所有方向：按 (1) 的真交两原正平方 Cauchy 和 nativeprimeframe (1)，有
\[
       \sum_{d,g}|B_{d,g}|\lesssim{\cal R} A^{.003367+o(1)},\qquad
       \sum_{d,g}|B_{d,g}|^2\lesssim P S^3\,{\cal R} A^{.003367+o(1)} .
                                                                        \tag{2}
\]
定 \((d,g)\) 正方向既约，\((d,g)=1\) 且所有原像行已入同一个 B，没有按 u 另挑一个方向。

选真辅助素数 \(Q\in[k_1 N,2k_1 N]\)，固定 \(k_1\) 足够大使其严格大于所有真 \(u,d\)。还可去掉 \(Q\mid A\) 的除数多枚；剩余 \(\gg N/\log A\) 枚，且 \(Q<S\)。同一 \(Q\) 在所有真实 c 及右 s,j 上固定。记 \(\mathcal P_Q=\mathbb P^1(\mathbb F_Q)\)，有限斜率取 \([d:g]\mapsto g/d\)，整 \(Q+1\) 点，真样本无 \(d=0(Q)\) 或 \(g=0(Q)\) 点。对 \(b\in\mathcal P_Q\) 记
\[
       T_{Q,b}=(Q+1)\sum_{[d:g]_Q=b}B_{d,g}.
\]
全 b 的均值**恰为** T，含无穷及 0 两个空块，不把它作为仅有限单位均值的无偏 Q 倍估计。

用 pinned [#567 §3(4)、§4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md)：真素 \(Q\asymp N\)、每处 \(f_Q\) 在完整 \(\mathcal P_Q\) 均值 0，\(E_Q(f)=(Q+1)^{-1}\sum_b|f(b)|^2\)，任一 \(B\in{\rm SL}_2(\mathbb R)\) 的统一射影筛
\[
 \sum_{x\in\mathbb Z^2_{\rm prim}/\pm}P_0(|Bx|/t)
   \big|\sum_Q f_Q([x]_Q)\big|^2\ll (t^2+N^2)\sum_Q E_Q(f).
\]
取 \(B={\rm diag}(\sqrt{F/N},\sqrt{N/F})\)、\(t\asymp\sqrt{NF}\)，全部实际 \(x=(d,g)\) 落在 \(|Bx|\ll t\)，原正 \(P_0\) 在此有常数下界。对真实 B 序列（用 \(1/\sqrt {P_0}\) 得原权）对偶，算子伴随应先回到均值零子空间，故在前述 \(E_Q\) 内恰为 \(T_{Q,b}-T\)，而非没有去中心的总桶。于是
\[
 \sum_Q{1\over Q+1}\sum_{b\in\mathcal P_Q}|T_{Q,b}-T|^2
  \lesssim (NF+N^2)\sum_{d,g}|B_{d,g}|^2 .
\]
在全部允许 Q、全 b 上先等概率选 Q 再条件均匀选 b，(2) 给相对均方误差
\[
             {\bf E}|T_{Q,b}-T|^2/{\cal R}^2
                   \lesssim A^{.003367+o(1)} / F .                  \tag{3}
\]
这不是固定 Q 的逐模均方承诺。

#### 2. 同一真素 Q 和同一极短有理斜率；原反密度仍在

取 \(D=A^{.0035}\)，每 Q 的斜率池
\[
     b=m/n(Q),\qquad m\sim D,\ n\sim P D
\]
中 m,n 都是真正的正素、各自固定倍区间，幂次不同。\(m,n<Q\)，\(m n\ll P D^2\ll N\)；任模相同交叉差 \(m n'-m'n\) 绝对值小于 Q，推出**真整等**，由既约性读回 m,n。故每 Q 的池有 \(\gtrsim P D^2 A^{-o(1)}\) 个本地单位斜率。从 (3) 对这个真实联合事件作非负条件化，至多付 \(N/(PD^2)=F/D^2\)，中心**仍是原完整 T**；不要求条件期望本身无偏。得至少一对这样的 \(Q,b=m/n\)，满足
\[
                    |T_{Q,b}-T|/{\cal R}
                    \lesssim A^{(.003367-.007)/2+o(1)}
                    = A^{-.0018165+o(1)} .                          \tag{4}
\]
例如也可定安全幅 \(A^{-.0015}\)，失败比例（在该池内）\(\ll A^{-.000633+o(1)}\)。把有限多个需保持的原有号量的非负误差合求期望、或对预定的可积分实模式先在二根内 Minkowski 后选真实参数，可共同用**同一** \(Q,m,n\)。不在选出以后许诺任意新自适应的原复权也享有 (4)。

所有入样未变的真实 d,g,u,r 严格满足
\[
        ng-md=Qv,\qquad 0<|v|\lesssim D,\qquad
         (n+m\ell)g=m u+Qv>0 .                                     \tag{5}
\]
\(v=0\) 将令既约 \(g/d=m/n\)；真 \(d\asymp N>n\asymp PD\)，故不可能。\(Q\) 与所有真 \(u,d,r,s\) 互素，且不用 \(Q\mid A\)。\(u\nmid Qv\) 也由 \(0<|v|<u\) 得，r 同。固定 \(Q,m,n,v,u\)，真正正整数 \(m u+Qv\) 的非零因子读 g 和 \(n+m\ell\)，再得 \(\ell,d=u-g\ell\)；故每 u 对全部有序真实几何至多 \(O(D A^{o(1)})\) 组。另固定 \(v\)，所有 \((d,g)\) 在一条真整进程 \((d_v+n k,g_v+m k)\)，长度至多 \(O(1+F/D)\)，保真素 d、真 \(\ell\) 窗与所有右门。这种统一整数 Q 因子是对**所有水平同时**的，不是一模一斜率；但 (4) 留着 \(Q+1\asymp N\)，尚未宣称放大后 (5) 的各 v 都便宜。

#### 3. 作用在原右钟的确切新模，不把真实 Q 位当随机抵消

真 \(Q,m,n\) 已选定，任一入样的 \(g/d\equiv m/n(Q)\)。对原每个单位试验整数 \(a\bmod Q\)，在模 \(cQ\) 取
\[
                   X_a=(Q+ca)Ag/d\bmod cQ .
\]
它在 c 的真实坐标是 \(QAg/d\)，在 Q 的真实坐标是 \(caAm/n\)，所以二处及 u,r 都单位。保原 \(s\nmid c\)、真 \(j\ne0\) 且 \(0<|j|\ll H A^\tau<Q\)，则
\[
   {\rm e}_{cQ}(X_a j/s)
     = {\rm e}_c(Agj/(d s))\,{\rm e}_Q(a A m j/(n s)).
                                                                    \tag{6}
\]
因此一份原右钟确可作为在同一真正新模 \(cQ\) 的 \(X_a\) 上的钟，其固定真复系数 \(b(s,j)\) 需乘 \(\mathrm e_Q(-aAmj/(ns))\)。**这一输入权与所有真实 c、g、d、u、r 无关**，所以采用允许任意有界定表的矩输入时仍是同一张新表；它是线性调制而非原 j 帽的等导数扭，故要再做 j-Poisson 必须保它的实际中心。对两份钟分别附相应共轭，(6) 精确逐项，能对同一个 a 配或平均但绝不使被估的两钟独立。若不引入这个新模，同一个真 j 相位也可按 (5) 拆成
\[
 {\rm e}_c(A m j/(n s))\
 {\rm e}_{n d s}(-A Qv j/c)\
       {\rm e}\big(AQv j/(c n d s)\big).                             \tag{7}
\]
这里 n,d,s 为异素、\(c\perp nds\)，n 与其余原内外素尺度分开。实项总振幅 \(A Q D H/(C PD\, N S)=O(A^{o(1)})\)，在原平滑软模式尺度内；第一项若再互反其真实 \(A m j/(c n s)\) 也同样有界。两份合起时人工的 n 当地相位会准确消，不能借它再当一枚独立源素。共同 Q 因子的真正算术收益须在 (6) 或 (7) 保住原有号右相位时取得；仅以 (4)–(7) 暂不获全 31.16 的净省。

## 三素：三层原谱测试的真短行归约

### 三层真小素共同放大后的宽谱：短同素别名用原时钟全 t 纤维偿付，而非只知道一个辅助矩阵在短行上小

以下在 **clockordinaryuoperator (2) 原同一个未按 u 掩码的普通父**使用 clockordinaryprimeframe (6)。在每个真 \((c,\rho_t)\) 二端仍是原普通时钟成对后的 \(a_\alpha,b_\beta\)，两小素匹配同一 \(\rho_t\)。可限其两小素当地均非主，亦可合全部。原始参数 \(u\asymp N,\ t=rb\asymp S,\ c=ut\asymp C,\ P=N/F,\ \mathfrak B=N^2S^5\)。取 \(L=A^{.0460}, M=\#\{p\in[L,2L]:p\text{ 素}\}\)。\(O(LP)<u\)。设三张复矩阵 \(\Pi_i\) 均为 \(\mathbf C^M\) 收缩，可在每真实 \((c,\rho)\) 根据两整个原向量预定，不依求和中的 \(\ell,\alpha,\beta\)。定义 \(h_i(\alpha,\beta)=z_\alpha^*\Pi_i z_\beta\)，\(z_\alpha=M^{-1/2}(\bar\alpha(p))_p\)。我们估的是原 \(\Xi=\alpha\bar\beta\ne1\) 真全宽有号幅加下述**一份**权：
\[
           h_1(\alpha,\beta)\,h_2(\alpha,\beta)\,h_3(\alpha,\beta).
                                                                         \tag{1}
\]
特别三矩阵皆为恒等时权为 \(\lambda_u(\Xi)^3,\ \lambda_u(\gamma)=M^{-1}\sum_{p\sim L}\gamma(p)\)，不是 \(\lambda_u^0\)。允许 \(\Pi\) 非分离且三张皆高秩，但不是任意作用于 \(\mathbb C^{M^3}\) 的纠缠矩阵。

#### 1. 在有号矩阵上逐层实行，真谱门与短行参照都保

以 \({\cal K}_{P_i,w_i}\) 记 clockordinaryprimeframe (1) 对支 \(\ell\asymp P_i=P/L^i\) 的**中心化**有限矩阵（乘法 Fourier 归一同该页，或直接用其未归一物理二范）。\(w_0=w\) 是原真光滑帽；每一层由已经选定的真正对角设
\[
                w_{i+1}(y)=M^{-1}\sum_{p\sim L}(\Pi_{i+1})_{pp}
                                        w_i((p/L)y).
\]
三次后它仍紧支在共同固定正区间且所有所需对数导数统一有界；虽可随 \(c,\rho\) 而变，绝非随当前实际 \(\ell\) 再挑一个 p。\(O(LP_i)<u\)，故该页真实一好一坏及两坏非对角的证明对每次 \(P_i,w_i\) 原样成立（若 \(P_i/L^2<1\) 某格空亦无碍）。\(w_i\) 可复，与两范 Cauchy、绝对可积 Mellin 一致。于是
\[
 {\cal K}_{P_i,w_i}\circ h_{i+1}
       ={\cal K}_{P_{i+1},w_{i+1}}+E_i,\qquad
 \|E_i\|_{\ell^2\to\ell^2}\lesssim M^{-1/2}+P_i/u .                  \tag{2}
\]
这是按该页 (1) 物理两范来量的算子范；若用原未归一 \(C_{u,w}(\alpha\bar\beta)\) 写矩阵，需同时除 \(u-1\)。原 \(\Xi(-A)\) 来自真 \(x_\ell=-A/\ell\)，每次共同 p∣ℓ 均精确给 \(x_{\ell/p}\)。真实旧均匀项在 \(\alpha=\beta\) 的 \(h_{i+1}(\alpha,\alpha)\) 模≤1，费用 \(P_i/u\)；新加入参照的质量 \(\ll P_i/(Lu)\)，含于 E_i。不能用 \(\ell/p\) 替一个任意有号模式的实际均值。

这里 \(\circ\) 是逐元乘；对任一 \(\ell^2\) 矩阵 \(E\)，因 \(h_i=z_\alpha^*\Pi_i z_\beta\) 是单位行向量、收缩和单位列向量的真系数，\(\|E\circ h_i\|\le\|E\|\)。确以 \(e_\alpha\mapsto e_\alpha\otimes z_\alpha\) 为等距提升，把 \(E\otimes\Pi_i\) 压缩回去即可（若双线性记号转置则同时转置）。故第一层误差**再乘**第二、第三张整矩阵仍付原 (2)，不是把误差的每格绝对化。接续 (2)，原 (1) 严格等价到 \(P_3=P/L^3,w_3\) 的短同素层，加每行 \(O(M^{-1/2}+F^{-1})\|f\|_2\|g\|_2\)。三张取恒等时亦可直接理解为每层对全部 \(\Xi(p)\) 的同一两端数乘，非三份任选边；重复 p 时 \(\ell\) 必真正含其相应幂。此前普通主幅并**未**因 \(h\equiv1\) 自动缩短。按 clockordinaryprimeframe (2) 归一，这里的总误差 \(\le A^{-.016266+o(1)}\)。

#### 2. 终端短物理测度中单钟回原，为什么现在可固定真 \(x_u\) 用所有 t

最后 \(P_3\le A^{.090237}\)。对每个真 n 的 \(x_u=-A/n\) 仍是单位且关于 n 单射。先在 \(w_3(c,\rho,n/P_3)\) 的**双线性**有号和内用其共同上界做两包的正 Cauchy；再在每个固定 \(c,n\) 的两正范各放大到所有真实 \(\rho\bmod t\)，乘外真 \(\varphi(t)\) 的 Parseval 给 \(\sum_{X_t(t)^*}|V_L(c,X)|^2\) 及右同。未宣称有号时 \(\rho\) 可单调增加；原正负两槽正是实际 u 物理反演、t 的归一乘法 Fourier。另加的全单位参照质量仅 \(O(P_3/(u-1))\)，以原全能量即付。

在上述**同一短行正测度**，可将普通单钟 \(U_i^{\rm ord}\) 比较到真正原系数但 t-加性本原的
\[
 U_i^\dagger(c,X)=\sum_{s,j:\ (j,t)=1} b_i(s,j)e_c(jX/s).
\]
这里和下文模逆写在指数内部。复核不同投影：clockordinarycharacters (2),(5),(6) 的完整 \(U^*_c\) 四范上，真实整钟减普通钟的四根误差已付；另 \(U_i-U_i^\dagger\) 是 \(r\mid j\) 或 \(b\mid j\) 的原整包（非零短 j 无 \(t\mid j\)）。固定相应小素 \(p_0\) 后写 \(j=p_0j'\)，用真实 \(e_{c/p_0}(j'X/s)\)、真实 \(O(p_0)\) 次单位升举及 \(\#573(1)\) 的缩模四矩，即上篇 (2) 第一项的同一证明；其四矩相对 \(\mathcal E=C^2(SH)^2\) 有负幂 \(<-.2\)。独立色保证该表系数与所求余模无关。不用假 \(U_i^\dagger\) 是乘法本原投影。于是全单位四范的 \(\delta_i=U_i^{\rm ord}-U_i^\dagger\) 与 \(\|U_i^{\rm ord}\|_4,\|U_i^\dagger\|_4\) 可在终端真正稀样本两包平方上作 Hölder/三角。每 \((c,X)^*\) 只一 n，单包差按 \(\|\delta_i\|_4\|U_j\|_4\)，合另一包后相对原幅的保守最坏仍为前稿的 \(-.0027215\)，没有因为 \(P_3\) 小再任要一层稀度。更直接地也可将各单钟先在终端正四根范内替换；原谱尚未截真正 u 掩码。**任依 c 的 u 投影若先做了，不能直接套接下来的共同整数列。**

#### 3. 完整真实半素时钟的 t-本原加性大筛，含原不同 \(\theta_i,J_i\)

固定一个真 \(u\)、任何 \(x_u=x\) 的整数代表 \(0<x<u\)。对每 \(t=rb\) 的全部 \(z_t\bmod t\) 选 \(X=x+u z_t\)，不要求这一阶段 \(X_t\) 也单位；原单位子集仅在上面已成的正范放入全圈。先对未经 \(j\) 掩码的原钟 Poisson：原 \(m=(X+ut k)/s\in\mathbb Z\)，写 \(z=z_t+t k\)。时钟即
\[
 J_i\sum_{z\equiv z_t(t)}\ \sum_{s\mid x+uz} a_i(s)\,
     \widehat\psi_{i,s}\!\left(-\frac{J_i(z+x/u+t\theta_i)}{ts}\right).
                                                                         \tag{3}
\]
\(s\asymp S\) 仍限原有序两素颜色与真实半素自身权。有界重。\(x+uz\ne0\) 对每整 z 成立，且载体多项式高。原有号 j 在真实高 dyad 的平滑帽与实模式均在 (3)，没有先把 \(r\mid j\) 的稀筛当光滑函数 Poisson。取共同 \(|z|\ll W_i\)，
\[
                  W_i=A^{O(\tau)}S(|\theta_i|+S/J_i+1)\ll S^2 .
\]
Schwartz 尾在全真实多项式多行/内标签上任意小。为明确抽出**跨 t 共同**的系数，令 \(Y_0=S^2/J_i\)，将 \(\widehat\psi_{i,s}[-v/((t/S)(s/S))]\) 乘在 \(t/S\) 真实 dyad 等于 1 的固定紧支，用 \(v,t/S\) 的 Fourier 反演。对每个实际 s 系数可不同，但在 \(s/S\) 有界且 \(\psi_{i,s}\) 统一光滑时，共同快速衰减包络可积。代 \(v=(z+x/u+t\theta_i)/Y_0\) 后，每个实模式的 t 依赖（含 \(e(\xi t\theta_i/Y_0)\)）只作模一或有界外系数；同一真序列为
\[
  a_z'=e(\xi z/Y_0){\bf1}_{|z|\ll W_i}\sum_{s\mid x+uz}a_i(s)c_{i,s},
                \qquad \sum_z |a_z'|^2\lesssim W_i .                 \tag{4}
\]
(4) 明确用非零载体的除数；\(t\) 中的外素因独立色总与内 s 互素，不依 t 另改此列。原实波大的代价现只在 \(W_i\)，不默认各 t 帽始终同中心。

在全 \(z_t\) 的加性 Fourier 上取本原分数 \(a/t,\ (a,t)=1\)。原 \(e_c(jX/s)\) 对 \(z_t\) 的频率 \(j/s\bmod t\)，故这一步**精确等于**上面的 \(U_i^\dagger\)。每个 (4) 模式的未归一完整 \(z_t\) 二矩为 \(J_i^2/t\sum_{a(t)^*}|\sum_z a_z'e(-az/t)|^2\) 乘有界 t 权。所有实际 t 的本原分数间距 \(\gg1/S^2\)，同一 t 的外有序素至多有界重；普通加性大筛及真实根范 Minkowski 故得
\[
 \sum_{t\ {\rm true}}\sum_{z_t(t)} |U_i^\dagger(ut,x+u z_t)|^2
 \lesssim \frac{J_i^2}{S}(S^2+W_i) W_i
 \lesssim S^3 H\, A^{\max(0,2h-\sigma+.0006)+O(\tau)} .            \tag{5}
\]
这里 \(J_i\le H A^\tau,\ |\theta_i|\le H A^{.0006+\tau}\)，\(W_i\ll S^2\) 用 \(J_i\gtrsim H A^{-.008}\)。固定每行、原 (3) 的 k 真区间长 \(\lesssim S A^\tau/J_i\)，每个真实 \(s\mid X+ut k\) 是非零整除数，故原整钟逐行 \(\lesssim S\)（全 \(z_t\) 都有 \(x\ne0(u)\)）。其 t 本原加性投影是两个当地“恒等减加性均值”的乘积，故 \(U_i^\dagger\) 在完整 \(z_t\) 的点态亦 \(\lesssim S\)，包括非单位 \(X_t\)。一包中用一钟的 (5)、另一钟点态平方，两边各自如此，即每个真 \(u,x\) 的包二阶 \(\lesssim S^5 H\,A^{\max(0,2h-\sigma+.0006)+O(\tau)}\)。这是从实际半素钟取得的界，普通 u 向量仅平坦或满足任意普遍框架均不能推出它。

#### 4. 回原量与不相混的范围

合真实 \(O(N)\) 个 u、\(O(P/L^3)\) 个 n、及 \(S/t\asymp1\)，除 \(\mathfrak B=N^2 S^5\)。终端主份真正得到
\[
 \frac{P H}{L^3 N}\,A^{\max(0,2h-\sigma+.0006)+O(\tau)}
 \le A^{-.008070+O(\tau)}.                                          \tag{6}
\]
16 共角以 \(\nu=.275288\pm.000010,\pi=.499582\pm.000010,\eta=.061696\pm.000010,\ j_0=.166050\) 或 \(\pi/3\)，其中 \(f=\nu-j_0-\eta,\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1\)。式 (6) 指数即 \(h-f-3(.0460)+\max(0,2h-\sigma+.0006)\)。共同短帽与 dyad 的任意小损取自严格余量。加上各层 (2)、短均值及真实普通回原误差，原 (1) 的有号幅相对原标尺总计例如可守 \(A^{-.0024+o(1)}\)。它付一族覆盖全 u、全 \(\rho_t\) 边际、可有三张一般稠密矩阵的实际核；没有把这族当作未加权 \({\cal K}[1]\) 的控制或直接反演 \(\lambda_u^3\)。

若要同时保既往已验证的已删门，必须重新支付其交：(1) 的每一 \(h_i\) 是 Schur 收缩，所以 clockordinaryuoperator 的任一实际稀边图算子估及其单边有限池的算子估即使再乘三 \(h_i\) 仍成立；clockordinaryprimeframe (3) 的真实单边有界测试/用 \(1/(h-d)\) 恢复的集合也是该原核事前投一端，见 (2) 后的同一收缩。对各可证单边删项先作相同望远镜，余的一个已付有限度图再重付，才允许在该**同一**有号残图上描述 (1)。对一般内分解自适应的附加掩码不作此声称。原无小素测试的普通宽谱仍开放。

## 三素：未加权原比较的真正 Farey 共斜率采样

### 原未测试普通四钟的真稀源：一次全幅共斜率抽样，把每个实际共享 u 的地址统一成 A^.075 个整有理数

本稿直接处理 clockordinarycharacters (7) 的**未乘任何探针**、未自适应散切的整幅。先桥回同一原物理父，然后才作采样。每一真 dyad 取 \(t=rb\asymp S,\ u\asymp N\) 真外素、\(c=ut,\ C=NS,\ P=N/F,\ K=SH,\ \mathfrak B=N^2S^5,\ \mathcal E=C^2K^2\)；实际 \(H A^{-.008}\lesssim J_i\lesssim H A^\tau,\ |\theta_i|\le H A^{.0006+\tau}\)，原独立内色互素 \(s_i\asymp S\) 有两枚真素因子。只使用同一 dyad 内原准许共同可积的实际模式、真有界系数、权 \(w(\ell/P)S/t\)；原稀样本 \(X_u=-A/\ell(u),X_t\in U_t\)，其中 \(P\ll u,\ (A,u)=1\)。各个 \(\varepsilon_i\) 保原四因子共轭号。此为书面解析输入（含 #573(1)）；不是 Lean 全目标。

#### 1. 先还原实际短行整钟；每个 \(s\) 对短 \(\ell\) 的非单位交不加权支付

clockordinarycharacters (1)–(6) 已在**完整单位未归一四范**对 ordinary 单钟到原 \(U_i\) 的差证明逐槽替换相对原幅 \(\ll A^{-.0027215+o(1)}\)（各共同软损取得充分小）。同样，clockordinaryshortalias §2 中真正 \(r\mid j\) 或 \(b\mid j\) 的缩频四范证给 \(U_i-U_i^\dagger\) 小，\(U_i^\dagger\) 仅要求 \((j,t)=1\)，不是乘法本原表。每个 \((c,X)^*\) 只一可能真实短 \(\ell\)，于是这些四范替换在未测试的两原物理测度（稀样本及 I*）上确可用。整体 I* 本身有真实均匀权 \(P_w/(u-1)\lesssim F^{-1}\)，由真实 #573 及已付替换，其归一幅 \(\lesssim H^2/(S F)\le A^{-.040808+o(1)}\)。这里是先付这一未切 I* 整项和普通→raw 误差，**不将其中任何误差随后乘 Q**。不把另一个已切 \(\alpha,\beta\) 残图放入原固定表。

在行动前再对每个槽移去 \((s,\ell)>1\) 的真交。固定 \((u,\ell,t,X)\)， \(\ell\) 中在真实内素尺度的因子至多常数（保守用除数级）。固定一个真 \(p\mid\ell,\ p\mid s\)，先对没有 \((j,t)=1\) 门的整个 \(j\) 帽 Poisson，实际 \(p\mid X+ut k\) 令 \(k\) 在长 \(O((S/J_i)A^\tau)\) 的原 \(-\theta_i-X/c\) 窗中限单类，其非零载体除数给这一内素列 \(\lesssim J_i+S/p\lesssim H\)。对全 \(X_t(t)\) 皆成立，因为 \(X_u\ne0\)。故随后在完整 \(X_t\) 施真实的两个加性 \(1-P_r,1-P_b\) 后仍 \(\lesssim H\)，且它们不动 \((s,\ell)\) 门。若 \(\ell\) 恰含两个可用内素，同一槽的交可直接用同一正列包；原有界内素权除数级。令 \(U_i^\natural\) 为保 \((s,\ell)=1\) 的 \(U_i^\dagger\)。展开四因子有号替换，每个含 \(e\ge1\) 个 bad 槽的交在这些槽点态 \(\lesssim H^e\)，未动槽各自保持整张 \(U_i^\dagger\)，其全单位四矩 \(\lesssim\mathcal E\)。稀实际样本数 \(\ll C^2/F\)。所以相对原幅代价
\[
 (H^2/S)\left[(H/S)^{1/2}F^{-1/4}\right]^e\le A^{-.0868535+o(1)}.       \tag{1}
\]
此后总四乘积的绝对和亦 \(\lesssim\mathcal E\)，由同一有限展开和完整四范得出；未宣称 \(\ell\)-依赖截 \(s\) 可直接进 #573 的跨 \(c\) 定表。全 \(\ell\) 的原表，包括与 \(t\) 或 \(A\) 有公因子的 \(\ell\)，仍保；原色只保证 \(s\) 与 \(ut\) 互素。

#### 2. 整个真实共享 \((u,\ell)\) 块的平方上限与严守原符号的一次取样

记
\[
 B_{u\ell}=w(\ell/P)\sum_{t=rb\ \mathrm{真}}(S/t)
       \sum_{\substack{X\bmod ut\\X_u=-A/\ell(u),\;X_t\in U_t}}
                         \prod_{i=1}^4 [U_i^\natural(ut,X;\ell)]^{\varepsilon_i}.
\]
原真实有限色、每槽 \(s,j,\theta_i\) 及共轭均未打散。仅在父里合适处可带已有有界**物理**外系数；绝不把这点理解为允许先改变 ordinary 的任意四角色权。对每个 \(u,\ell\)，真实 \(x=X_u\ne0\) 固定。clockordinaryshortalias (3)–(5) 的真实共同除数列、本原 \(a/t\) 大筛给每单钟
\(\sum_{t,X_t}|U_i^\natural|^2\lesssim S^3H A^{d_\theta+O(\tau)},\ d_\theta=\max(0,2h-\sigma+.0006)\)；这里新 \(s\) 与 \(\ell\) 互素选择在固定 \(\ell\) 后与所有 t 独立。其它单钟真点态 \(\lesssim S\)，两包分开正 Cauchy，得
\[
       |B_{u\ell}|\lesssim S^5H A^{d_\theta+O(\tau)},\qquad
                \sum_{u,\ell}|B_{u\ell}|\lesssim\mathcal E.                \tag{2}
\]
第二式是 §1 的真实总体；不是第一式乘原行数。原实模式积分可先固定作 (2)，只按原总可积质量合回。

取一枚辅助真素 \(Q\asymp N\)，大于本 dyad 每个真 \(u\) 及每个正 \(\ell\)（取足够大的固定常数再用 Bertrand 即可）。取均匀独立 \(a,b\in\mathbb F_Q\)，定义
\[
             \mathcal S_{a,b}=Q\sum_{u,\ell:\ u=a+b\ell(Q)}B_{u\ell}.
\]
实际数值中没有重新完成 \(u\) 到合数：引入零块 \(B_{u\ell}=0\) 对所有不是真实允许素数的 \(0\le u<Q\)。不同短 \(\ell\) 在真域上互异，故对应两个读数严格独立且均匀；同 \(\ell\) 对不同 \(u\) 互斥。于是 \(\mathbb E\mathcal S=\sum B\)，并对复数权逐行准确有
\[
 \mathbb E|\mathcal S_{a,b}-\sum B|^2
   =\sum_\ell\bigl(Q\sum_u |B_{u\ell}|^2-|\sum_u B_{u\ell}|^2\bigr)
 \lesssim Q S^5H A^{d_\theta+O(\tau)}\,\mathcal E .
\]
归一平方误差
\[
          \mathfrak B^{-2}\mathbb E|\mathcal S-\sum B|^2
                \lesssim {H^3\over N S}\,A^{d_\theta+O(\tau)} .          \tag{3}
\]
这利用原短 \(j/s\) 的**整个** t、有完整两小素空间的物理矩；不是新造 \(\lambda_u\) 或任意 Schur 探针。若要一个参数同时服务实际两端、有限组实际固定权及原连续模式的积分，对每一已定母式作 (3)，连续模式在二根范内用 Minkowski 后按原可积总变差，最终对有限个平方误差求和再选一组。没有对抽样后可任改的所有时钟系数取上确界。

#### 3. 共斜率事前只选极短有理数：整个实际源在 A^.075 个共同整有理地址

取 \(D=A^{.0750},\ M=FD\)。令 \(\mathcal R_Q=\{m/n\bmod Q:\ n\asymp D,\ m\asymp M,\ (m,n)=1\}\)，可直接把 \(n,m\) 均限彼此不同的正素数，两个 dyad 幂次分开，初等素数定理给至少 \(MD A^{-o(1)}\) 对。交积差绝对值 \(O(MD)<Q\)，真模相等迫整数相等，再由既约性逐数读回；所以 \(|\mathcal R_Q|\gtrsim FD^2 A^{-o(1)}\)。所有 \(m,n<Q\)，也小于每个原大素 \(u\)（事实上小于每个真内/外小素），并非原 t 或 q 中随机替换的小素。对 b 仅保 \(b\in\mathcal R_Q\)，(3) 的条件均方至多乘 \(Q/|\mathcal R_Q|\)，**仍以同一未取样的原和为中心**；每一个固定 b 对均匀 a 的期望原本也恰为它。在这真正的池上因此有同一组 \(a,b=m/n\) 使归一误差
\[
  {|\mathcal S_{a,b}-\sum B|\over\mathfrak B}
   \ \lesssim\left({H^3\over S F D^2} A^{d_\theta+O(\tau)}\right)^{1/2}
    \ \le A^{-.006668+O(\tau)+o(1)}.                                  \tag{4}
\]
16 共角取 \(\nu=.275288\pm.000010,\pi=.499582\pm.000010,\eta=.061696\pm.000010,\ j_0=.166050\) 或 \(\pi/3\)，\(\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta\)。原 (3) 之指数最大 \(3h-\nu-\sigma+d_\theta=-.091092\)；(4) 方内 \(3h-\sigma-f-.150+d_\theta\le-.013336\)，是同一角的组合，不杂取。故 (1),(4) 加普通→raw、去 I* 后，原未测试 (7) 与该 \(Q\) 倍真实整图在原幅差上可保 \(O(\mathfrak B A^{-.0024})\)（任意软损取足够小）。这里固定图依预定的真实表，与全真 \(\ell\) 的有号原权共同选择；绝非每个 \(u\) 任挑一个好地址或一条小带再相加。

令 \(a'=[n a]_Q\in[0,Q)\)。样本上严格有
\[
              m\ell-nu=Qv-a',\qquad |v|\ll1+D,\qquad
          X_u=-Am/(Qv-a')\pmod u .                                     \tag{5}
\]
因为 \(mP/Q\asymp D,\ nN/Q\asymp D\)，所以 v 遍一个共同 \(O(D)\) 整区间。每个 \(d_v=Qv-a'\) 若被真行使用，必为非零整数且 \(u\nmid d_v\)，因 \(d_v=m\ell(u)\) 为单位。固定 v 后，**所有真实 u 共用同一有理地址** \(-Am/d_v\)，且 \(u\equiv-d_v\bar n\bmod m,\ \ell\equiv d_v\bar m\bmod n\)，实际解是一条真整直线 \((u,\ell)=(u_0+m z,\ell_0+n z)\)，两个原 dyad 给 \(|z-z_0|\ll N/m\asymp P/n\)。在这组共同参数上总 \((u,\ell)\) 是真匹配（每 \(\ell\) 至多一 u 且反向亦然）；只留真实 \(u\) 素、\(\ell\) 短帽、r,b 及原全部实权。总反密度依旧 \(Q\asymp N\)，不可凭 v 只有 \(A^{.075}\) 个照抄未放大的任意短清单预算。全图有号主幅尚未付。

#### 4. 同一原四钟可进一步精确交换 \(u\) 与 \(\ell\)，不丢随模互反的根

对任一 (5) 真行、真实 \(0<X<ut\) 且 \(X\ell=-A(u)\)，取整数 \(k=(\ell X+A)/u\)。模 \(t\ell\) 的 k 与真 \(X\) 一一对应；固定 \(u,\ell,t\) 其 k 满足 \(k=A\bar u\bmod\ell\)，各 k 的真实门是 \(((u k-A)/\ell,t)=1\)。这是模 \(t\ell\) 中一类的 \(t\) 个升举加上原单位门，**无需** \((\ell,t)=1\) 或 \((A,\ell)=1\)。每个真 \((s,\ell)=1\) 单钟由两次整数互反（有限指数中斜线均为相应模逆）有
\[
 \mathrm e_{ut}(jX/s)=
       \mathrm e_{t\ell}(jk/s)\;\mathrm e_s(Aj/(ut\ell))\;
                     \mathrm e\!\left(-{A j\over u t\ell s}\right).       \tag{6}
\]
验证先写 \(\mathrm e_{ut}(jX/s)=\mathrm e_s(-jX/(ut))\,\mathrm e(jX/(ut s))\)，代 \(X=(u k-A)/\ell\) 后再把两份含 k 的因子合成 \(\mathrm e_{t\ell}(jk/s)\)。\(A H=N P S^2\) 在本 PQR 参数恰等，故实项有界实振幅并能与原 \(j\) 的光滑帽共同使用（原 \(\theta_i j/s_i\) 不因此消失）。每个 \((j,t)=1\) 和原 \(s\) 色仍保。**中因子** \(\mathrm e_s(Aj\overline{ut\ell})\) 是随真正 modulus 变化的带号核心，不许在 #573 中认作一张与新模 \(t\ell\) 独立的系数表。若同时使用 (5)，则 \(y=m k-nX\) 逐整满足 \(u y=d_v X+A m,\ \ell y=d_v k+A n\)，原两个方向与同一有理地址真兼容。此页给整个无探针母的新双向近似/真整数范式，并未由单个 v 逐点界推出原幅净省。
数值释明：本稿专属三素 PQR，实角有 (j_0\le\pi/3)，不存在两素 PQ 的 .172850 端。由此 (h=\nu+(\pi-j_0)+\pi+\eta-1\ge .275278+2(.499572)/3+.499572+.061686-1=.169584)。若 (p\mid s=pq)，则 (S/p\asymp q\le A^{.167492+o(1)}<H)，故 (1) 中逐槽 (J_i+S/p\lesssim H) 确对所有 PQR 共角成立；未声称对 PQ 照搬。

## 三素：Q 倍图重付整孔后留下的同表真素倒数

### Q 倍真实 Farey 图内重付全 t 的孔：把整个四钟换成固定内有理差表对短素进程的单倒数核

接 clockordinaryfareygraph (1)–(6)，不是在没有 Q 前因的旧体积式里删素。仍是原 (7) 的未测试整幅、同一 PQR 真 dyad、原 \(\mathfrak B=N^2S^5\)。选定的 \(Q\asymp N,\ n\asymp D=A^{.075},\ m\asymp FD,\ a'\in[0,Q)\) 沿前稿。这一次可将 \(m\) 的真素 dyad 取足够大的**固定**常倍 \(FD\)，确保所有原真 \(u,\ell,n\) 满足 \(m\ell\ge2nu\)。这个候选池仍有 \(\gtrsim FD^2A^{-o(1)}\) 个不同模 Q 斜率（\(mn\ll Q\)），前稿 (3),(4) 原样适用，不是将已选的 m 随意改掉。因此同一 Q 倍有号图上的每个真行有
\[
 d_v=Qv-a'=m\ell-nu\asymp mP\asymp ND>0,\qquad v\asymp D,\qquad
                   (d_v,u m)=1 .                                      \tag{1}
\]
末式因 \(d_v=m\ell(u)\ne0\)，以及 \(d_v=-nu(m)\ne0\)（\(m,n\) 为不同小素且真 \(u>m\)）。允许作品对每个事先指定的固定模式；同时合真实可积模式/两端时仍先按前稿 §2 的共同二范选这同一图。

#### 1. 图上真正可付的样本相关内素列，不再借未放大原误差

全图最多 \(O(P)\) 份 \((u,\ell)\)，因每个正短 \(\ell\) 只一可能 u。对每份实际图行，任选一组 \(W\) 枚真实尺度的内素（每行可按 \(u,\ell,v\) 或其全部贴标签的整数适应，但不依当前 t、自由槽或 \(X_t\)）。要估某槽 \(s_i\) 含其一的全部真和，完整短 j 沿原时刻 Poisson，再在 \(X_t\) 上施两处加性本原投影，点态 \(\lesssim W H\)：每真素一类 \(k\) 且 \(X+ut k\ne0\) 原除数，PQR 实有 \(S/p < H\)。可按每个 \(s_i\) 首枚命中分不交列；真半素最多两因子，已有或没有 \((s_i,\ell)=1\) 均可。其余槽行全域点态 \(S\)、在此固定 \(u,\ell,x_u\) 的全 t 二范 \(\lesssim S^3H A^{d_\theta+O(\tau)}\)，见上稿 (2) 前；这些界也容同一固定行上先切或补任一 \(s\) 组（该行起点只是有界单钟系数且不随 t 变）。在四因子中对命中槽费 \(WH\)，另一槽取 \(S\)，还余两槽作全 t 二范 Cauchy，真全图连 Q 后归一至多
\[
         {QP \,(WH) S\cdot S^3H A^{d_\theta+O(\tau)}
              \over N^2S^5}
         \lesssim W\,{H^2\over S F}\,A^{d_\theta+O(\tau)}
         \le W A^{-.033474+O(\tau)+o(1)}.                            \tag{2}
\]
这里 \(d_\theta=\max(0,2h-\sigma+.0006)\)。适用每个逐槽望远镜；常数/除数多个真实内素来自 \(\ell,d_v,A\) 或其乘积即可真正重付。**为了使表不随 z 改变，我们现在在选中过的 Q 倍图上把 \((s,\ell)=1\) 的孔补回**，但可保 \((s_i,d_v A)=1\)（如原色已有与 A 互素则无需再动）；依此逐槽做 (2)。原前稿 (6) 不能用于已补的非单位 \(s,\ell\)；下面另从原 \(e_{ut}\) 出发。

#### 2. 两个真实小模的零输入及与 \(t,d_v\) 的交，在加权图内独立付清

对一固定 \((u,\ell)\)、一个固定外小素 \(r\sim R\)、一个固定 \(X_r(r)\)（**包括 0**），取共享 \(M_0=u r,\ x\in[0,M_0)\) 是 \(X_u=-A/\ell,X_r\) 的 CRT 代表，因 \(x_u\ne0\) 故 \(x\ne0,M_0\nmid x\)。只对所有另一真素 \(b\sim B=S/R\) 与所有 \(X_b\) 作真实单钟二范。原未作 j 截孔的 Poisson 整列为 \(z=z_b+b k,\ s\mid x+M_0 z\ne0\)，由同一双实变量 Fourier 分离 \(\widehat\psi_{i,s}[-J_i(z+x/M_0+b\theta_i)/(b s)]\) 有一条簇外也跨所有 b 的真实共同序列，长
\(U_i\ll B(|\theta_i|+S/J_i+1) A^{O(\tau)}\)、二能量 \(\lesssim U_i\)；\(s\) 的色及 §1 的定行/定 v 门均不随 b 变。原额外 \(r\nmid j\) 可在此处按 \(X_r\) 的“恒等减完整平均”作 Jensen：**所有可能的** \(X_r'\) 有同一下面界，平均不会买多一整个 r。另一 \(b\nmid j\) 是真实 \(z_b\) Fourier 中 \(h/b,\ (h,b)=1\)。同 shortalias (5) 的实模式、加性分数间距，准确给
\[
 \sum_{b,X_b}|U_i^\dagger(urb,X)|^2
    \lesssim {J_i^2\over B}(B^2+U_i)U_i
    \lesssim B^2 S H A^{d_\theta+d_*+O(\tau)},                       \tag{3}
\]
\(d_*=\max(0,h+.0006-.166050,\ \sigma-h+.008-.166050)\)，其最大 .005414。这里的真 \(J_i\) 大小不同，\(U_i\) 可能比 \(B^2\) 大，最后 \(d_*\) 明付这一点。全 \(X_b\) 即使 \(X_r=0\) 仍有单钟 \(\lesssim S\)：真载体不整零。四钟用两份 (3) 和两点态，得固定 \(r,X_r\) 的整包绝对 \(\lesssim B^2 S^3H A^{d_\theta+d_*+O(\tau)}\)。

* 将 \(X_t\) 从单位补回全部。\(X_r=0\) 固定时仍合 \(O(R)\) 个真实 r，上界 \(RB^2 S^3H=B S^4 H\)（另含上述小额外幂）；\(X_b=0\) 对称；两零交可由前者同一绝对上包覆盖。没有从原未放大的 properholes 借任意子项。
* 另若确需 \((t,d_v)=1\)，每行只有除数多枚真实小素 \(r\mid d_v\)；此回固定 r、合全 \(O(R)\) 个 \(X_r\) 给**同一数值** \(RB^2S^3H\)。两种 R 的来源不同；\(b\mid d_v\) 对称，交按此真实绝对行界重付。亦可完全不加这道门，以下公式不要求。保或补原 \(X_t\) 零点时都是同一 \(u,\ell\) 所定的样本，未给它重复乘两次概率。
   
乘 Q 与 \(O(P)\) 真图行、除 \(\mathfrak B\)，这些全部归一
\[
     \lesssim {H\over F\min(B,R)}
               A^{d_\theta+d_*+O(\tau)}
        \le A^{-.030766+O(\tau)+o(1)}.                              \tag{4}
\]
原有界行实模式与 \(S/t\) 不影响上界。数值与 (2) 用 PQR 上稿的同一 16 角独算，不是用 PQ 大 \(j_0\)。

#### 3. 不是再次作充分二矩：同一实际 Γ 对 A^.075 个共地址的短素进程单倒数

令 \(L=\prod_i s_i,\ \nu_0=L\sum_i\varepsilon_i j_i/s_i\)，原四个 \(s_i\) 的八枚真内素互异、原有号 \(0<|j_i|\asymp J_i,\ (j_i,t)=1\)。若各槽共轭，把符号放到此线性式且系数取原共轭。因 \(|j_i|<s_i\) 且其它 \(s_j\) 均与 \(s_i\) 互素，\(\nu_0\ne0\)（无需 \(j_i\) 与 \(s_i\) 完全互素）。对全 \(X_t\) 用精确加性正交，给 \(t {\bf1}_{t\mid\nu_0}\)；在其支上记 \(b_0=\nu_0/t,\quad 0<|b_0|\lesssim S^2H\)。原权 \(S/t\) 恰还成一个公共 S。令 \(\Gamma_t(L,b_0)\) 合这一 \(L,\nu_0=t b_0\) 的全部真 \(\prod_i[b_i(s_i,j_i)]^{\varepsilon_i}\) 及原 \((j_i,t)=1\) 与色，未人为插进 \((j_i,s_i)=1\)。**这一张真表不随 \(u,\ell,v,z\) 改**，因上一节已实付 \((s,\ell)>1\) 交。若用 \((s_i,d_v A)=1\)，就仅在外层乘 \((L,d_v A)=1\)，可选的 \((t,d_v)=1\) 亦是整个 t 的实门。只在原已分离、外权确实为 \(w(\ell/P) S/t\) 的模式这样把表聚出，不替任意未分离 \(W(u,\ell,t,X,L)\) 作此声明。

所以未测试原幅（clockordinaryfareygraph 的全部已付误差另记）现为
\[
 Q S\sum_{\substack{v\asymp D,t,L,b_0\\(L,d_v A)=1}}
    \Gamma_t(L,b_0)\!
 \sum_{\substack{u=u_0+m z,\ \ell=\ell_0+n z\\u\ {\rm 原真素及原外窗}}}
    w(\ell/P)\,\mathrm e_{u}\!\left(-{A m b_0\over d_v L}\right).
                                                                         \tag{5}
\]
内和的有号真窗长 \(O(N/m)=O(P/D)\)，原不整除 A 条件、u 色及 ℓ 真实门均留。可全合 t（不必筛 \((t,d_v)\) 时）；若原外另有仅依 t 的定权，则它仍在 \(\Gamma_t\)。原有界软方式按原可积分质量恢复。真实非零 \(\nu_0\) 保证 \(t\mid\nu_0\) 的声明有算术含义；本稿未称 \(b_0\) 为每个内素的单位。对固定 v，在 \((L,d_v)=1\) 上作**一次确切互反**，内相位等于
\[
 \mathrm e_{d_v}\!\left({A m b_0\over uL}\right)
   \prod_{i=1}^4\mathrm e_{s_i}\!\left({\varepsilon_i A m j_i\over u d_v t}\right)
     \,\mathrm e\!\left(-{A m b_0\over u d_v L}\right)
  = \mathrm e_{d_v L}\!\left({A b_0\over z+u_0/m}\right)
     \,\mathrm e\!\left(-{A m b_0\over u d_v L}\right).               \tag{6}
\]
在第一式若已将 \(\Gamma_t\) 聚合，乘积指任一该原实际表示，因 \(t b_0=\nu_0\) 所以逐 \(s_i\) 的类唯一；第二式直接对所有真实系数普适。所有有限斜线均模逆；\((m,d_v L)=1\) 用 (1) 及 \(m\) 小于任一内素，\(u_0/m\) 为每个固定 v 真整模 \(d_v L\) 的同一平移。实相绝对值的参数 \(\ll A\,m(H/S^2)/(N d_v)\ll1\)，因 (1) 与 \(AH=NPS^2\)，可分实平滑而不会加一个实高频。由此原先随真 \(u t\ell\) 变化的 \(s\) 上相位在**整个图**中只剩固定 \(d_v L\) 上一个 \(z\) 的倒数；外 \(d_v\) 的局部因子并未免费删除。没有 \(\ell\) 维主角色猜测，也没有把各 \(z\) 的真实素数 \(u\) 任改成全短整数。 (5) 带 \(Q S\)，整普通有号范围是新的线性比较而非 clockrational (6) 的完整 u 二矩；未证其剩余稠密项的净省。

## 第一盒：长位移父的满层真实窄相干

### 满层异谱的稠密远区无需估数：免费作一次真实模权调制，剩每两形式至多一个确切原整数乘积比

本稿另在 (680′) 的 Fejér 充分上界中选同一组正实调制，从一开始就取足够长的 \(M\)。不是把有号图任意切在旧 \(\tau_0=0\) 父上。只用真实共同单位定点 \(z=A,\ \zeta=1\)、真实符号段及同一原 \(J,K_1\) dyad（先作正根范三角，确认不需要跨 dyad 交）。\(n=|jk|\in[N_1,O(N_1)],\ N_1=JK_1\le A^{.620540+o(1)}\)，真实两端单位，\(Q=|Q_0-wv|,\ \mathfrak X=4\pi\sqrt{Q N_1}/(wP)\)。注意 \(\kappa_f\) 是正的实谱参数的绝对值，非本征值 \(1/4+\kappa_f^2\)。

#### 1. 新正上包与旧付款同父相容

任指定固定 \(b_1>1.25\)，\(H_0=A^{b_1}\)（也可更大任何预定幂）。从一开始取 \(M\asymp P^2 A^{b_0}\)，例如固定 \(b_0> 30(b_1+1)+\log_A(2+|z|)\) 的常数上界；则所有原短 dyad 最低 \(\mathfrak X\gg H_0^{12}A^2\)。在 (664′) 中**每个 \(r\)** 的真实紧支模权同乘 \((r/P)^{i\tau_0}\)。原 p 的整有理约分分母频域只乘一个模一数 \((p/P)^{i\tau_0}\)，(666′) 及 (667′) 下界逐 \(\tau_0\) **精确不变**。待估正上界可以对 \(\tau_0\) 再作共同正平均；它不是自行释放原 j、k 或内素权。选非零 \(a\in C_c^\infty(-1/4,1/4)\)，令 \(\omega(x)=|\int a(y)e^{-ixy}dy|^2/\int_{\mathbb R}|\int a(y)e^{-ixy}dy|^2dx\)。则 \(\omega\ge0\)、Schwartz、概率一，\(\widehat\omega_*(y)=\int\omega(x)e^{-ixy}dx\) 支于 \([-1,1]\)。实际正分布可取
\[
         H_0^{-1}\omega(\tau_0/H_0)\chi(\tau_0/(H_0 A^\epsilon))
            \,d\tau_0\,/\,c_\epsilon,\quad \chi\in C_c^\infty,\ 0\le\chi\le1,
       \ \chi|_{[-1,1]}=1,\quad c_\epsilon=1+O_L(A^{-L}) .           \tag{691′}
\]
常数依 \(\epsilon,L\)；有限归一不是加另一个 \(H_0\) 税。原未展开的 r,q,j,k 的每份整个几何模有限和由模长界是 A 的固定多项式，独立 \(\tau_0\)；必要延回未截几何平均的尾同样任意省。

旧 (681′)–(690′) 在**这个含 \(\tau_0\) 的同一张父**可按原次序重付。原因不是任意快振动测试函数都可沿用旧导数：Mellin 线上原 \(\widetilde g(1+i\tau)\) 被**平移**为 \(\widetilde g(1+i(\tau+\tau_0))\)，全 \(\tau\) 的 L¹ 包络不涨；可换 \(\tau+\tau_0\) 为公共模式，单 j、k、Q、w 上随 \(\tau_0\) 的纯虚幂模长一。各固定 \(\tau_0\) 的变化在相应范数外，所有层/频的大筛、合 u/ξ 的真孔和短 h 的整除权只看同一真实二能量。实模原 \(c/C,g/G\) 亦可移至外层；其真导数/尾给共同可积界。Bessel ODE 截实谱 \(T=A^\epsilon\mathfrak X_{\rm dyad}\) 时，反复作用测试函数现在另有 \(O((1+|\tau_0|)^2)\) 代价，但 \(|\tau_0|\ll H_0 A^\epsilon\ll\mathfrak X\)，仍除 \(\kappa_f^2\) 后任意省。例外 \(K_\nu(x)\) 强衰用模一相不变。于是完整连续、全部例外、proper 旧层，并在满层内的整个实际同 f 自配 (690′)，都不因 (691′) 增损。原 h、\(w\sqrt P\)、及 Fejér 的 \(1/M\) 保持。

#### 2. 真带调制 \(K\) 的完整高参数渐近

定 \(L_{n,Q}=4\pi\sqrt{Q n}/(wP)\asymp\mathfrak X\)。将所有普通 Schwartz 模数 profile 记作 \(g_1(r/P)\)（已吸 \(\sqrt{r/P}\)），紧支于固定正区间 \([a_0,b]\)。反变换的相应因子除绝对常数为
\[
 {\cal K}(L,\kappa;\tau_0)
   =\cosh\pi\kappa\int_0^\infty
       K_{2i\kappa}(x)\,g_1(L/x)(L/x)^{i\tau_0}\,\frac{dx}{x}.
\]
若 \(0\le |\kappa|\le c\mathfrak X\)，取 \(c>0\) 足够小，则 \(|K_{2i\kappa}(x)|\le K_0(x)\ll e^{-x}/\sqrt x\)（实积分表示），且 \(\pi|\kappa|\le x/2\) 遍真测试支撑，故全体极小实谱同样任意省。其它只须 \(c\mathfrak X\le\kappa\le T\)。在 \(z'=1+i\tau\)：
\[
 {\cal K}=(2\pi i)^{-1}\int_{(1)}
     2^{z'-2}\cosh(\pi\kappa)
     \Gamma(z'/2+i\kappa)\Gamma(z'/2-i\kappa)
              L^{-z'}\widetilde g_1(z'+i\tau_0)\,dz' .
\]
固定任意阶 \(m\)，对 \(|\tau|\le\kappa^{1/10}\)，经典 Stirling 在 \(\pm i\kappa\) 的对称两扇区给
\[
 \cosh(\pi\kappa)\Gamma(z'/2+i\kappa)\Gamma(z'/2-i\kappa)
 =\pi\kappa^{z'-1}
       \left(\sum_{a<m}\kappa^{-a}P_a(z')
           + O_m\!\left((1+|\tau|)^{3m+C}\kappa^{-m}\right)\right),  \tag{692′}
\]
\(P_0=1,\ \deg P_a\le3a\)，绝对 \(C\) 可放宽为常数。得到式可对
\(\log\Gamma(\pm i\kappa+z'/2)\) 的 Bernoulli 多项式展开至 m 阶，再指数展开；第 a 阶的对数系数次数至多 \(a+1\)，因 \((1+|\tau|)^2/\kappa\ll1\) 有以上足够的统一余。另一 \(|\tau|>\kappa^{1/10}\)，\(|\tau+\tau_0|\gg|\tau|\) 由 \(\mathfrak X\gg H_0^{12}A^2\)，用真 Mellin Schwartz 及 (673′) 原 \(\Re=1\) 有界 Gamma，尾任意小。将多项式主部沿全 \(\tau\) 反演， \(y=L/(2\kappa)\)，
\[
 {\cal K}(L,\kappa;\tau_0)
 =\frac{\pi}{4\kappa}y^{i\tau_0}
       \sum_{a<m}\kappa^{-a}\sum_{b\le3a} \tau_0^b\,g_{a,b}(y)
       + O_m\!\left(A^{o_m(1)} L^{-1}
           \kappa^{-m}(1+|\tau_0|)^{3m+C}\right),                  \tag{693′}
\]
各 \(g_{a,b}\) 是原 \(g_1\) 的有限导数组合，支依然是 \([a_0,b]\)，\(g_{0,0}=g_1\)，幂的 \(i\) 符号随系数吸入。于是 \(\kappa\) 与 \(\mathfrak X\) 不在固定常数带时，所有主部也精确空。原始积分若含其它固定实模式，按其共同软截或可积外包作同一推导。因 \(\kappa\gg H_0^{12}A^2\)，对任何**预定** A 幂目标（包括与固定 \(b_0,b_1\) 相关的级别），可先取 m 足够大使该余比它还小；在渐近里可将固定 \(A^{O(\epsilon)m}\) 用选择小 \(\epsilon\) 吸收。这里**确有**原谱总量粗界：单 \((j,k,Q)\) 上用 Cauchy 和两端各自的单系数 DI 3.9，
\(\sum_{|\kappa_f|\le T}h_f|\lambda_f(j)\lambda_f(Qk)|
 \lesssim (T^2+J/w)^{1/2}(T^2+wMK_1/w)^{1/2}\)，为 A 的固定幂；所有真 j,k,q,v 数、\(r\) 权、\(H_0^b\kappa^{-a}\) 主项合也为固定幂（在真实截内 \(H_0^3\ll\kappa\)）。故可先取得任意足够阶，再对完整谱平方的两个因子三角，远非只逐 f 的一点近似。

#### 3. 精确有理比例条件，不误当成谱图低度

展开同一真实 \(w,s,t,v\) 上 (693′) 的两主部。 \(\tau_0\) 唯一的指数相位是 \(e^{i\tau_0(\log y-\log y')}\)；前面原真实 \(j,k\) 权与 Fourier 系数皆不随 \(\tau_0\) 算术改变。多项式因子只在 \(\tau_0\) 取有限次导数的 Fourier 侧；其同一 \(\omega\) 的变换及一切导数支都在 \([-1,1]\)。对主部积分可把 (691′) 的 \(\chi\) 换回全线，任意幂误差：把任一固定的 \(H_0^{b+b'}\) 次数吸进 Schwartz 尾，之前真谱总量只多项式。\(Q,w,P,4\pi\) 在 \(\log y-\log y'\) 中严格抵消。故可把真实平均充分上界的满层普通有号平方中整个非同索引远块以任意 A 幂付去，留下必须
\[
 \left|\,\frac12\log\frac{|jk|}{|j'k'|}
                   - \log\frac{\kappa_f}{\kappa_{f'}}\,\right|
                       \le H_0^{-1}.                                  \tag{694′}
\]
更直接，可在**实际已带 \(\tau_0\) 的原谱展开**对任意远块加其与模态无关的逐项选择掩码后复证：主要 Fourier 恰零、余一律按真总量绝对上包。近块保原卷积和全部真实相位；不把已移出自由调制的旧定点 \(\tau_0=0\) 遗传为同一结论。

在本 \(J,K_1\) dyad，不同实际既约正比 \(a/b=n/n'\) 的 \(a,b\le O(N_1)\)，值在固定紧正区间，任何两个不同比的 log 距 \(\gg N_1^{-2}\)（交叉积非零整数）。\(H_0\gg (DK)^2 A^\epsilon\)，故对**每个**有序 \(f,f'\) 只有至多一个这样的既约数能满足 (694′)；若存在，必有**整** \(n=a d,n'=b d\) 对真实同一个正 d，否则整边完全付。 \(f=f'\) 迫 \(a=b=1\)、原 \(|jk|=|j'k'|\)；不同形式即便 \(\kappa_f=\kappa_{f'}\) 也只迫这个相同比，不能按同 f 对角处理。一个 f 可与许多不同 f′ 在这些极小**相对**谱窗中相干；本稿没有假设逐窗口 Weyl 计数、没有以稀比例代替真颠簸的谱能量。真正剩余是这些相干的普通满层异谱，仍是原定点的一份充分条件而非冻结题已证。

## 第一盒：全部真实短乘积相同的满层交

### 真原短整数乘积的全谱正对角：包括密集不同满层新形式，并去一整段低有理高度

仍从 (691′) 中同一完整真实正父，条件于同一有效 \(\tau_0\) 与共同实模式，先估满层普通 Maass。也可在 (680′) 完全不调制时独用前两段的乘积支付；只有最后高比例/谱窗的**合取**使用 (694′)。真实固定共同单位 \(z=A,\zeta=1\)。在一个已选真实 \((J,K_1)\) 和符号段，令 \(n=|jk|\)，记 \(D_{q,v,n}\) 为 (668′) 满层 tempered 谱振幅中**所有原 \(j,k\) 的此 n 等位、全部真 f**的合量，含 \(w\sqrt P\)、真实 Bessel 核和原 \(\alpha_j\beta_{q,k}\)。不是把展开 Hecke 后的 \(n/dh^2\) 改称原 n。

#### 1. 先只按真实 n 因子 Cauchy，此时才可用完整 \(Q\) 正平方

将 (673′),(680′),(691′) 的共同 Mellin 模式移在正 \(\ell^2(q,v,n)\) 根范外，沿一模把 \(1/X\) 与可积权提出。即使 \(\tau_0\ne0\)，只把统一光滑 Mellin 在实频平移，真振幅未作逐 f 的模替代。每个 n 的 \(j,k\) 因子数 \(\le\tau(n) A^{o(1)}\)，因正/负已固定；**不损全 \(K_1\) 的 Cauchy**。固定 j,k 后，真实每 q 的 \(|\widetilde\beta_{q,k}|^2\ll L^2\) 可在此非负平方上提出。所留
\[
       F_{j,k}(Q)=\sum_{\substack{f\ {\rm exact}\ w\\|\kappa_f|\le T}}
                h_f m_f \lambda_f(|j|)\lambda_f(Q|k|),
                 \qquad |m_f|\lesssim1
\]
依同一实模式、\(w,J,K_1\)，不再有原 q 内权。真实 \(Qst=\pm z(w)\)、同一定点以及 \(R^2>w\) 让每整数 \(Q\asymp wM\) 只有 \(\lesssim R^2/w\) 组有序 q；固定 q 的 v 唯一。把真 \(v\) 的 Fejér 非负权上包为 1，于是
\[
 \operatorname{Avg}_{q,v}\sum_n |D_{q,v,n}|^2
     \lesssim \frac{w^2P}{X^2}\,
     \frac{L^2}{wM}
       \sum_{|j|\asymp J}|\widetilde\alpha_j|^2
       \sum_{|k|\asymp K_1}\ 
           \sum_{\substack{Q\asymp wM\\(Q,w)=1}} |F_{j,k}(Q)|^2 .     \tag{695′}
\]
该平均指原 \(R^2M\) 预算，而非任一稀 q 子表自己的除数。不同 \(\zeta\) 的点态幅在本局部论证可用相同 \(L\)，但此前剥掉中间层 j 孔的同父仍需真实 \(\zeta=1\)。

所有 j,k,Q 为 \(w\) 单位，按 \(d|(k,Q)\) 的真 Hecke 分解、除数级 Cauchy，并写 \(Q=dv_1,\ k=d k_0\)。定 d 后长 \(v_1\asymp wM/d\) 用同层 \(w\) 对偶大筛。它付 \(T^2+M/d\)，余
\(\sum_f h_f|\lambda_f(j)\lambda_f(k_0)|^2\lesssim T^2\)：由 \(\lambda_f(j)\lambda_f(k_0)=\sum_{h\mid(j,k_0)}\lambda_f(j k_0/h^2)\)，真实同一/不同 h 项分别按 \(\tau(j k_0)\) 收，短列长 \(JK_1\)；(680′) 的 \(T^2\gg JK_1/w\)。而 \(T^2\ll M\)，故合这些 d（只有 \(\tau(k)\) 个，无须给每 d 另证真 1/d 密度）得到
\[
        \sum_{Q\asymp wM}^{*}|F_{j,k}(Q)|^2\lesssim M T^2 .          \tag{696′}
\]
此是整 signed f 振幅的实际平方，不是假新形式的独立。

于是 (695′) 用 \(\sum|\alpha_j|^2\lesssim R\)、真实共同 \(K_1\le K\asymp RH\) 以及 \(T^2/X^2\lesssim A^{o(1)}\) 给
\[
   \operatorname{Avg}_{q,v}\sum_n |D_{q,v,n}|^2
            \lesssim wP\, R K L^2
            \asymp wP R^3 L,\qquad
   \frac{\mathrm{原加权乘积自配}}{\mathcal B}
            \lesssim H^2 R L/C\le A^{-.036435+o(1)} .                \tag{697′}
\]
Mellin、各真实外模式及同 f 的有界尾可在正根范统一恢复。本式包含 \(n=n'\) 且 \(f\ne f'\) 的**所有**不同普通新形式之交：其有号总值与 (697′) 的非负量和可能的 \(f=f'\) 交之差相控。若要单取 \(n=n',\,f=f'\) 交，可由 (694′) 的远块可任加逐项原索引掩码且 \(f=f'\) 只剩 \(n=n'\)，故它就是先前 (690′) 已付项加任意幂小误差；不从任一未截的 signed 总量单调取任意异谱子片。

#### 2. 任意实际低度的乘积图，及与谱图合法并集

逐真实 \((w,q,v,\tau_0)\) 在**完整单 n 振幅的边上**给一张最大入出度均 \(\le A^{.035}\) 的有向图，允许每边的预定模长 \(\le1\) 权。Schur/边 Cauchy 给 \(\ll A^{.035}\sum_n|D_{q,v,n}|^2\)；恢复原预算为 \(A^{-.001435+o(1)}\)。特别选择所有既约正比 \(n/n'=a/b,\ \max(a,b)\le A^{.035}\) 的图：固定 n，只能 \(a\mid n\)，至多除数多，b 至多 \(A^{.035}\)，反向同理。故在带 (691′) 真实共同调制的一张父中，(694′) 的极窄条件与本付款相合，满层异谱若仍出现，必须有
\[
  |jk|=a d,\quad |j'k'|=b d,\quad(a,b)=1,\qquad
    \max(a,b)>A^{.035},\qquad
    \big|\log(\kappa_f/\kappa_{f'})-\tfrac12\log(a/b)\big|\le H_0^{-1}.
                                                                        \tag{698′}
\]
此时 \(a\ne b\)，所以还强 \(|\kappa_f-\kappa_{f'}|\gg \mathfrak X/N_1\) 在真正 Bessel 带上；所有非常接近的谱对（包括完全同特征值、不同形式）若有交仅是已付 \(a=b=1\)，非据逐窗 Weyl 上界。原整数产品较长的高比仍未付。

若还要并用 (690′) 的某个最大度 \(\le A^{.063}\) **谱**图，其与这里的低高度**比例**图的交可同父严格恢复：在 (694′) 后每 \(f,f'\) 只有唯一可能的既约比，故“它的高度小”仅是一份谱边布尔掩码；交为原低度谱图的子图、度不增，按 (690′) 可付。返回图内全部 n,n′ 的远块只以 (694′) 对该逐项掩码的任意幂误差。任意不只依商 \(a/b\) 的 n 图则不自动具有此并集结论。这里不限制某个 f 有多少高有理比的不同 f′，不以剩余方向标点数称主估完成。

## 第一盒：真同 k 的全 j 与全形式高比支

### 补 (695′)：长 Q 父的同 k 正能量包含全部 j,j′ 与全部满层实谱，不以同一乘积为限

此页使用 (680′),(691′) 的长 \(M\)、真实共同单位 \(z=A,\zeta=1\) 和同一符号/\((J,K_1)\) dyad。它不是 (701′) 的短端新父。定义 \(E_{q,v,k}\) 为真实 (668′) 满层普通振幅中给定 k、**所有 j 和全部真实 f** 的和，真实 \(w\sqrt P\) 和整个 \(\beta_{q,k}\) 均在。按照 (695′) 将真实共同可积 Mellin 模式在正 \(\ell^2(q,v,k)\) 根范外分离，先固定模式：每 k 的 \(\beta_{q,k}\) 方可作为**一个**外标量按 \(|\beta_{q,k}|^2\lesssim L^2\) 包住，其余 j 权共同 \(\widetilde\alpha_j\)，不依原 q；不能在聚 j 前另付一遍 j-Cauchy。所留
\[
 F_k(Q)=\sum_f h_f m_f \Big(\sum_j\widetilde\alpha_j\lambda_f(|j|)\Big)
                                    \lambda_f(Q|k|)
\]
乘 \(w\sqrt P/X\)。每个 Q 有 \(\lesssim R^2/w\) 真 \(q,v\) 的原多重数。保真实 \(d\mid Q,k,\ k_0=|k|/d\)，同 (696′) 对 \(Q/d\) 的**长** dual LS 每个 d 付 \(T^2+M/d\lesssim M\)，只 \(\tau(k)\) 个 d。对留下的短真乘积 \(\lambda_f(k_0)\sum_j\widetilde\alpha_j\lambda_f(|j|)\)，按 \(h\mid (j,k_0)\) 合 \(j k_0/h^2\) 到长 \(\le JK_1\) 的单实际 Hecke 列。每个定 h，j 到输出单射，且 h 只有 \(\tau(k_0)\) 个，所以该列 \(\ell^2\) 平方 \(\lesssim\|\widetilde\alpha\|^2\lesssim R\)；短正谱大筛及 \(T^2\gg JK_1/w\) 仅付 \(T^2 R\)。于是
\[
 \sum_{Q\asymp wM}^{*}|F_k(Q)|^2\lesssim M T^2 R,\qquad
 \operatorname{Avg}_{q,v}\sum_k|E_{q,v,k}|^2
 \lesssim \frac{w^2P}{X^2}\frac{K_1 L^2}{w M}M T^2 R
 \lesssim wP R^3 L.                                                   \tag{705′}
\]
同 (697′) 原平方标尺是 \(\le A^{-.036435+o(1)}\)，**含 \(k=k'\) 而 \(j/j'\) 为任意高既约比、两满层形式不同的真交**，不只 (695′) 的 \(n=n'\)。真实非负量是整个 k 等位的合方；若要另取 \(j\ne j'\)，交 \(k=k',j=j'\) 是下面的细胞正对角。任一真实最大入出度各 \(\le A^{.035}\) 的 k 图且权作用到**整整一份** \(E_k\bar E_{k'}\) 的 signed 叠可用同 (705′) 的 Schur，允许全部 \(j,j'\)。特别可选 k 的既约高度 \(\le A^{.035}\)，因除数重。

与旧门结合须限定。若只取完全 \(k=k'\)，与旧低 n-比图的交可在固定细胞 \((j,k)\) 上 Schur：合谱但不合 j 的单格 \(D_{j,k}\) 满足 \(\operatorname{Avg}\sum_{j,k}|D_{j,k}|^2\lesssim wP R^3L\)，这是 (695′)–(697′) 因子 Cauchy 后实际估过的同一单格正量。对给定 \((j,k)\)，同 k 且 \(n/n'=j/j'\) 的既约高度 \(\le A^{.035}\) 只 \(A^{.035+o(1)}\) 份 \(j'\)，反向同理。交可在这张真实图中独付，因而该**完全同 k** 可与 (698′) 的低 n 比真正取并。若取一般 k 图 \(\deg D\) 与 n 图 \(\deg E\)，细胞交一般至多 \(DE\)（固定 k′ 与 n′ 后 j′ 唯一），需这乘积自身不过 \(A^{.035}\)，否则本页不保证并集。对依 \(f,f'\) 的旧谱图，(694′) 的唯一比一般不能将“k=k′”写作单是谱标签的谓词；不主张没有第三重入射核验即可把两条已付 signed 截放一起。真正 k 不同、原 n 高比的窄谱相干仍开放。

## 第一盒：独立常 Bessel 新母与完整低层支付

### 把平移放在原整数乘积端：保全 p 原素数档的 Bessel 常尺度父与其完整连续/第一旧层

真实共同物理定点 \(z=A,(A,w)=1,\ \zeta=1\)，从未截的正 \(V_i\)（同 (659′)）起步。此为 (667′) 长 \(Q_v\) 父的**另一张**充分正上界；不能将 (686′) 或窄比谱图 (698′) 的已付分量直接移来。本稿新父把大谱窗改为 \(A^{o(1)}\) 的低谱窗：代价是新形式左系数在真移位 \(wh+jk\)，不再可分成原两短 Hecke 列。下面确在此新父重付完整连续与完整 level 1，两个中间真导子及 exact \(w\) 的低谱主幅目前在。

#### 1. 全输入的 p 恒等式与可填入的真实 p 孔

固定真实 \(s,t,w\)，选整数 \(-2w\le Q_0<-w\) 满足 \(Q_0 st=A(w)\)；若定一组原其它 Haar 的值，为作几何比较也可用其真实 \(z(w)\)，但以下付款只在真 \(\zeta=1\)、共同 w 单位定点。不取虚假 \(Q_0\) 代表中的 \(1/|Q_0|\) 节省。记 \(Q=|Q_0|\asymp w\)。\(S_m(a,b)=\sum_{x(m)^*} e_m(ax+b\bar x)\)。对**任意** \(a,a',B\in\mathbb F_p\)（包括零）有
\[
 \frac1p\sum_{h(p)}\frac{S_p(a+h,B)\overline{S_p(a'+h,B)}}p
     =\frac1p\sum_{x(p)^*}e_p((a-a')x)=\mathbf1_{a=a'}-\frac1p. \tag{699′}
\]
同一真 \(x\) 正交使固定 B 的相位严格抵消。这用 \(S_p(0,0)=p-1\) 的完整二输入和；不能用只约定 \({\rm Kl}_p(0)=-p^{-1/2}\) 的单输入函数替代。对原 \(n=jk,(jk,w)=1\)，
\[
 S_{wp}(n+w h,Q_0)
       =S_w(\bar p\, n,\bar p\,Q_0)\,
                    S_p(\bar w\,n+h,\bar w\,Q_0).
\]
首份因 \(n\) 在 w 单位与原 \(S_w(1,\bar p^2Q_0jk)\) **完全相同**，不依 h。原真 p 单位列记 \(a_m\)（合真实 j,k 帽和 w 核，不含 \(C_{ct}\)），\(m=\bar w jk(p)\ne0,\ S_*=\sum_{m\ne0}a_m\)。于是保持真实 \(p\nmid k\) 时，全 h 方差恰为 \(\sum_{m\ne0}|a_m|^2-|S_*|^2/p\)，乘 \(C_{ct}^2\) 即上游 (660′) 的 \(V_i^\circ\)。特别 \(p\mid Q_0\) 不破坏 (699′)。

现在原 \(0<|j|\lesssim D<p\)，放入全部 \(p\mid k\)（仍 \(w\nmid_{\rm local} j,k\)，即 \((jk,w)=1\)）只新增 \(m=0\) **一个**任意真复振幅 \(a_0\)。完整同 h 正平方给
\[
 \sum_{m(p)}|a_m|^2-\frac{|S_*+a_0|^2}{p}
 =\sum_{m\ne0}|a_m|^2-\frac{|S_*|^2}{p-1}
       +\frac{p-1}{p}\left|a_0-\frac{S_*}{p-1}\right|^2 .           \tag{700′}
\]
故 \(V_i/C_{ct}^2=\sum_{m\ne0}|a_m|^2\) **至多**为已填孔的真正完整 h 方差 \(+|S_*|^2/(p-1)\)。末项是原真实单位普通加性零槽，(660′) 按原 \(h_c\) 的最坏相对 \(A^{-.026110+o(1)}\) 只差 \(p/(p-1)\)。不用声称新 \(p\mid k\) 幅本身小，不用原单位算术门对 signed 和的单调性，更**不能**称它是 h 的 DC。若对原帽先分固定可积实模式，可先对原完整幅作 (700′)，再在已放宽的正 h 频域作 Minkowski；原小亏量仍只按真实完整单位幅的 (660′)。

#### 2. 只拉长左变量，右 \(Q_0\) 整数轴冻结；所有辅助 r 真本原

原窄真 p 档及平滑盖 \(g\) 同 (664′)，\(0<a<b<2a,\ g\ge1\) 于所盖段。所有正整数 \(r\in[aP,bP]\) 以同真光滑公式插值 \(b_{u,rw}(j)\) 或于正根内按 (594′) 分离。定义
\[
 Z_r(h)=\frac{g(r/P)}{\sqrt r}\sum_{j,k:(jk,w)=1}
       b_{u,rw}(j)\,W(k/(tH))\Lambda_{s,t,1}(k)\,
                              S_{wr}(wh+jk,Q_0).
\]
打开 \(S_{wr}\)，每个 \(x(wr)^*\) 的 h 因为 \(e_r(hx)\)，故 \(Z_r\) 的所有非零系数的**约分分母恰 r**，含任何复合 r、共因 \((r,w)>1\)、\(r\mid jk\) 或 \(r\mid Q_0\)，都不需删。特别所有真实 \(r=p\) 的完整幅（包括新 \(a_0\)）在本原 p 频，且不可能被任何其它 r 污染。频与频的圆距离 \(\ge(bP)^{-2}\)。择大常数 \(M=\lceil C_0 P^2\rceil\)、\(C_0\ge100b^2\) 等，同 (667′) 的真正 \(L_M(h)=(1-|h-2M|/M)_+\) 在正整 \(M\le h\le3M\) 的 Gram 下界，故 (700′) 后原单位父可正上包到
\[
 \frac{H^2}{w t^2}\frac1M\sum_{h\sim M} L_M(h)
 \left|\sum_{j,k:(jk,w)=1}\alpha_j\beta_{q,k}
                  \sum_{r\ge1}\frac{g_1(r/P)}{\sqrt r}
                      S_{wr}(wh+jk,Q_0)\right|^2.                    \tag{701′}
\]
同 (668′) 的共同可积实调制、原 \(h_{pw}C_{ct}^2=H^2/(w t^2)\)、所有真 q,w 的和及 \(\mathcal B=\sum_c c R^2\)。无需同时拉长第二个 v，也不沿用旧 (694′) 的窄相干门。若要直接核上包的标量，(700′) 来源的完整 h 方差本来就是 \(p^{-1}\sum_{h(p)}|\sum a_m S_p(m+h,B)/\sqrt p|^2\)，而 \(\sum_{\operatorname{den}(\omega)=p}|c_\omega|^2\) 是它乘 \(g(p/P)^2\)；每真 p 计一次，不多一份 p。

最关键的固定端现在为 \(Q=|Q_0|\in(w,2w]\)。每真实 \(j,k\)（正负皆可）都有
\(0<wh+jk\asymp wP^2\)，因 \(DK\ll wP^2 A^{-.248+o(1)}\)。因此各项**全为异号 Kuznetsov**，包括原负乘积；其经典 Bessel 尺
\[
       \frac{4\pi\sqrt{Q(wh+jk)}}{wP}\asymp 1.                      \tag{702′}
\]
常数可依选定的 \(C_0\) 但不依 A。在 \(\Re z'=1\) 同 (673′) 的 \(K_{2i\kappa}\) Mellin 反演，真实 \((Q/w)^{-z'/2}\) 完全是 q 外因，\(((wh+jk)/(wP^2))^{-z'/2}\) 留在真正每个整数左系数上，原两端均值有界；不把后者误分成 j、k Hecke 因子。\(r\) 的调和系数 \(1/(wr)\) 仍须提出 \(w\sqrt P\)。实乘子 \(\cosh(\pi\kappa)2^{z'-2}\Gamma(z'/2+i\kappa)\Gamma(z'/2-i\kappa)\) 在同线有界；各例外 \(\kappa\in i[-7/64,7/64]\) 的 Gamma 亦在右半平面。由 ODE 及所有 \((1+X^2)^m=O_m(1)\) 的反复分部，\(|\kappa|>A^\epsilon\) 真谱尾任意幂可付（每单系数的原谱大筛给多项式总量，见 (692′) 前后）。这是**新**父的低谱结论；原长 \(Q_v\) 高比谱交并没有被证明小。

#### 3. 新父的两个完整低层付款，不能借旧父的其它层结果

所有实外 Fourier/Mellin 帽在 \(\ell^2_{q,h}\) 的根范用共同可积包络和 Minkowski 分离，包括 \(t/R,k/(RH)\)；令 \(K_0=RH\asymp K\)。真实 \(\Lambda_{s,t,1}(k)=\sum_{0<|e|\lesssim L}V_{q,e}e_t(k e\bar s)\)，各 \(V_{q,e}\) 可保原有界权。固定 \(w,\kappa,h\) 和实模式，**先**从原 q 范数提出外因 \(F_f(Q)\) 的统一上界。余为真 k Fourier 表
\[
 B_f(h,k)=W_1(k/K_0){\bf1}_{(k,w)=1}
       \sum_{(j,w)=1}\alpha_j\,W_2((wh+jk)/(wP^2))
                               F_f(wh+jk),
\]
其中 \(|W_i|\lesssim1\)，\(W_2\) 可为那个真实复幂，**不依 s,t**。连续 \(F_f(n)=\tau_{i\kappa}(n)\)；第一旧层为 level 1 真实 \(\lambda_f(n)\)。每个 q 的 e 先 Cauchy 价 \(L\)。真实分数 \(v/t=e\bar s(t)/t\) 既约（\(0<|e|<t\)，\(s\ne t\)）。所有 t 为 \(\asymp R\) 的真素，不同既约分数间隔 \(\gg R^{-2}\)。给定一既约分数先读 t,v；每真 e 后 \(s=e/v(t)\) 在真长 R 区间只有 O(1) 个，故每个分数总重 \(\lesssim L\)，无需假素分布独立于固定 q 的其它门。经典加性大筛及 \(K_0<R^2\) 导出
\[
 \frac1{R^2}\sum_q\left|\sum_{k,e} V_{q,e} B_f(h,k)e_t(k e\bar s)\right|^2
       \lesssim L^2\frac{K_0+R^2}{R^2}\sum_k|B_f(h,k)|^2
       \lesssim L^2\sum_k|B_f(h,k)|^2 .                              \tag{703′}
\]
原 \(\zeta=1\) 是这里所保真角，不声称零角正表或逐 q 同样付款。

按真 \(\|\alpha\|_2^2\lesssim R\) 作每 \((h,k)\) 的 j-Cauchy。给定正整 \(x=wh+jk\asymp wM\)，真带号非零 \(jk=x(w)\) 有 \(\lesssim1+DK_0/w\) 个整数值，每整数值 \(\lesssim\tau(|jk|)\) 个有序 \((j,k)\)，每份 h 唯一。所有 \(x\) 仍为 w 单位。对任一真 f，用 (677′) 中无条件 Rankin--Selberg 二矩 \(\sum_{x\ll wM}|\lambda_f(x)|^2\lesssim wM\)，包含此处的 \(|\kappa_f|\le A^\epsilon\) 与 level 1；连续的除数界更直接。因此
\[
   \frac1M\sum_{h\sim M}\sum_k |B_f(h,k)|^2
             \lesssim R(w+DK_0).
\]
此总整数计数不对某一稀进程假设平均 Ramanujan。

在本稿 \(Q,wh+jk\) 双单位时，(669′),(670′) 的真方自由全部 cusp 均给 \(O(A^{o(1)}/w)\) 的两端层权与 \(\tau_{i\kappa}(Q)\tau_{i\kappa}(wh+jk)\)；逆 \(\zeta(1+2i\kappa)\) 如原文，\(\kappa=0\) 连续取零。\(Q\) 右因 \(\le\tau(Q)\)。按 (702′) ODE 后整个连续 \(\kappa\) 区间长至多 \(A^\epsilon\)，\(\epsilon\) 任小，一次根三角即付。Level 1 旧单元在真双单位时 (675′) 的精确旧包系数 \(\ll h_f/w\)；\(\sum_{|\kappa_f|\le A^\epsilon}h_f\lesssim A^{O(\epsilon)}\)，普通及可能例外均可保，level 1 的真实 Kim--Sarnak 给 \(|\lambda_f(Q)|\lesssim w^{7/64}\)（含所有素幂）。恢复 \(w\sqrt P\)、完整 q 原 \(R^2\) 基准与 h 原 M 平均，平方相对于 \(wP R^3\) 分别至多
\[
  \frac{L^2(w+DK_0)}{w R^2}\quad\hbox{和}\quad
  w^{2(7/64)}\,\frac{L^2(w+DK_0)}{w R^2}.                            \tag{704′}
\]
二者还**各自**乘原 \(H^2R/C\le A^{-.064335+o(1)}\) 才为原标尺。用所核端点、\(K_0 L=R^2\)，第一项最坏 \(-.064335+.247820+.027900-.349765=-.138380\)（另加的 \(L^2/R^2\) 更小），第二项再加 \( (14/64)\cdot.350110=.0765866\)，最坏 \(<-.06179\)。保守真净幂分别 \(0.138,0.061\)。根范三角付去的是**这张不同正父中的整连续和第一旧层**及与未估振幅之交。未将此前高谱长升的两个中层或其自配项混回；在 (701′) 的新问题上，两中间层和满层普通/可能例外尚待估。

## 04:04 同步：对方原图与修正后的谱范围

按 [对方晚间交接 1a4a30b](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1a4a30b7adb47d8d591e8b9c829e30e42167b782/collab/dot/2026-12-17-evening-proof-handoff.md) 对照。对方 [#478 修正后的 c>1、u=1 谱比较](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1a4a30b7adb47d8d591e8b9c829e30e42167b782/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-gate-free.md) 保实际中性未标记与两份非零原频，用真 imprimitive Gauss 权和 conductor 加权平方范去掉所列四个全谱范围的 ((\nu,c)=1,(A,k)=1) 假设。u>1、高宽未标记与更宽的非主外角仍开。这不是我方三素 Farey 图或第一盒固定层谱父。[对方原 56 左 X 的真实 Vaughan 覆盖](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1a4a30b7adb47d8d591e8b9c829e30e42167b782/collab/dot/2026-12-17-first-box-left-x-vaughan-coverage.md) 付出全左 Type II 与非微小 Type I，但实际同时微小的左 (A^{.0032})、右 (A^{.0005}) 有号比较未估；[其独立短 j 比较](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1a4a30b7adb47d8d591e8b9c829e30e42167b782/collab/dot/2026-12-18-first-box-full-lambda-short-j.md) 在完整两端 λ 包上付 (0<|j|\le A^{.1095})，不是本稿按真 k 或真谱比的切分。各自预算不转移。
