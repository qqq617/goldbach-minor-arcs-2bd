# Local roles and complete opposite-arm comparisons

Fixed target even A, using the actual original sources at Codex baseline `5cde371d`. Compare the preceding [auxiliary origins](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f22ce0728fb8484c69090ca40eb099f1d78e6291/collab/dot/2026-12-19-fixed-target-clocks-and-auxiliary-origins.md) and [dominant-factor and endpoint notes](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4201ad25e1bc3a0c4e58ae3a9622ba0aff3ee92f/collab/dot/2026-12-19-dominant-factors-and-true-endpoint-progressions.md). The estimates below were independently checked in their stated domains.

- Actual mixed mark full local CRT and specified operator-bounded role pairings; full-support nonconstant sign can be small with all actual roles, true all-ones original pair still open.
- Fixed A ordinary central min(C,T)≥A^.4380, real Farey nearby endpoints and half-wave retaining either authentic one-prime phase (or none) paired with complete other arm. General coupled four nontrivial factors remain.
- Exact balanced two-prime highest conductor cylinder one whole original local arm with at most A^.1620 chosen actual residues on opposite arm; intersection also bounded, not full unrestricted k.
- True sparse positive companion, complete same-level spectral +1, actual dense sample versus matching DC; residual exact highest even positive same-role signs. Independent .5400 and conditional #573(1) .3500 comparisons.
- Same fixed target two mixed marks, each full one-role local phase versus original complete opposite arm including true s|g, −.00088. Ordinary each arm ≥2 centered factors remains exact.

The different positive upper comparisons do not intersect. No bound on the general coherent two-arm remainder is claimed; the frozen theorem and its Lean proof remain open.

## I‑56 两个真实混标的复合地方 Fourier 表：原单位元上的双臂 Gram、一个含全部角色对的有号比较

固定实际目标偶数 \(A\)，回 (1568′),(1576′),(1577′) 原八异池的两个有向混标及真实 \(v=R\asymp S,\lambda=|l|\asymp S,\epsilon=\pm1\)；不是 mixedfareyarch 的无标实波，不从另一个 Haar 结论取点值。每臂 \(U=px,D=p_1x_1\asymp N,\ M=N^2,\ (U,D)=(D,v)=(\lambda,Uv)=1\)；\(p,p_1\asymp P,\ x,x_1\asymp X_b\)，\(P\gg S,\ X_b^2\gg S,FJ\)。允许 \(A,v\) 共因，亦允许 \(x\mid v,x_1\mid\lambda\)。沿用 \(u-d=g\ell>0,\ 0<|\ell|\ll N/F,\ g\asymp G\le F,\ h=(g/s)k,\ s|g,\ 0<|k|\lesssim sJ\) 与原每列 \(|a_\gamma|\lesssim1/s\)。\(a_\gamma\) 保原素权、\(g,\ell\)、同一 \(\eta,z_F\) 的实相，不依 \(v,\lambda\)。\(s=1,k=j\) 即原钟。也容 (1577′) 合法的真实 \((g,n)\) 完整除数测试，特别最普通的 \(1\)。一切平方指 \(M^{-2}S^{-2}\sum_{v,\lambda}\int |W_{v,\lambda}|\)，各真实 \(Y,z\) 先共用才以 \(\int W^*\lesssim1\) 积回。八异的有限着色恒等在开新正方以前做，所有恢复均按同一个物理测度。

本稿展开的是 **\(Uv\) 中由 \(U\) 的真实两素支撑的全部素幂**，另一部分保在原位置。可付的两端矩阵不限导子，允许在两边的两个小素上都保完整相干和、在两个大素间横跨所有实际字符做有界度配对；在 \(U,D\) 各为一枚原半素的那个混标，另能把每个对端真角色送至一个实际单位、同其原 Fourier 系数做满秩的整表有号比较。尤其覆盖一个在**每对真字符**上均模 1 的比较，不要求源小或角色小。但其号非恒定，绝不由此声称未扭的整和小。

### 1. 四个真实变量中的完整地方展开；小素撞在 \(v\) 上不丢其平方幂

写
\[
 c_U=(v,U)\in\{1,x\},\qquad U_*=U c_U,\quad v_*=v/c_U,\quad
        (U_*,v_*)=1,\quad U_*v_*=Uv.
\]
因 \(p>v,\ x^2>v\)，若 \(x|v\) 则确有 \(x^2\Vert U_*\)，而 \(v_*\perp x\)。对同一个真实记录
\[
 e_{Uv}(\epsilon Ah/(D\lambda))
   =e_{U_*}(b_\gamma/\lambda)e_{v_*}(b'_\gamma/\lambda),
 \quad b_\gamma=\epsilon Ah/(D v_*)\ (U_*),\quad
 b'_\gamma=\epsilon Ah/(D U_*)\ (v_*).                                  \tag{1607′}
\]
不用 \(h\) 在任何一侧单位。对 \(m=U_*\)、\(z(m)\) 定义
\[
 c_m(\chi;z)=\phi(m)^{-1}\!\sum_{a(m)^*}
                     e_m(az)\overline{\chi(a)} .
\]
定 \(U,v,\lambda\) 的真实数组
\[
 V_{U,\chi}=
 {\bf1}_{(\lambda,Uv)=1}\chi(\bar\lambda)
 \sum_{\gamma:U,\ (D_\gamma,v)=1}
      a_\gamma c_{U_*}(\chi;b_\gamma)e_{v_*}(b'_\gamma/\lambda).
                                                                         \tag{1608′}
\]
在已给 \((U,v,\lambda)\) 上合**全部**字符，精确返回原求和，不是期望。即使 \(b_\gamma=0(x)\) 导致某些 Fourier 系数为零也照原值；绝不拿所有 \(\chi\) 当本原。\(v_*=1\) 的唯一项照常。往返两端各自在同一实际 \(\bar\lambda(U_*)\) 上。

在每个 \(v,\lambda,\eta,z_F\)、每对真实 \(U,U'\) 上，可把双臂 \(\sum_{\chi,\chi'}V_{U,\chi}\overline{V'_{U',\chi'}}\) 乘任意矩阵 \(\Gamma_{U,U'}[\chi,\chi']\)；矩阵可见上述外变量与 \(A\)，不得看固定 \(U,U'\) 后内端的 \(D,g,s,k\)。记其在两套实际**计数** \(\ell^2\) 上的算子范满足
\[
              \|\Gamma_{U,U'}\|\le K\sqrt{c_U c_{U'}} .
                                                                         \tag{1609′}
\]
若全角都合，原 point 对应的是全 1 矩阵，其范约 \(N\sqrt{c_Uc_{U'}}\)，**不是** \(1\)。

### 2. 地方核的一次正 Parseval 和确切整数 \(\Delta\)

在一臂设
\[
 {\cal E}=(M^2 S^2)^{-1}\sum_{v,\lambda}\int |W|
             \left(\sum_U\sqrt{c_U}\,\|V_U\|_2\right)^2 .
\]
固定实际 \(v\) 时 \(\sum_U c_U\lesssim N\)：未撞者有 \(O(N)\) 个；撞者 \(x|v\) 只有约数软多，对各 \(x\) 仅 \(O(P)\) 个真 \(p\)，且 \(xP\asymp N\)。这样恢复 \(x^2\) 时的外归一没有另收整个小素。作一次 Cauchy 后只须按 \(N/(M^2S^2)\) 收 \(\sum_{v,\lambda,U}\int |W|\sum_\chi |V_{U,\chi}|^2\)。

对每个 \(U,v\) 用整 \(U_*\) 单位群的概率 Parseval；\(\chi(\bar\lambda)\) 在这一正范中才舍。再将整非负平方的单位页上包到全部加性 \(a(U_*)\)，系数 \(U_*/\phi(U_*)\) 仅软。按 \(b_\gamma(U_*)\) 得同栏真实平方，因 \((A v_* D,U_*)=1\)（这里的逆是 \(A,v_*,D\)，非 \(h\)），其同栏等价 \(U_*|h_1D_2-h_2D_1\)。在每栏的正平方中，\(\lambda\) 只作 \(b'_\gamma/\lambda(v_*)\)；原 \(\lambda\perp Uv\) 是这一整栏共同门。先取 \(|W|\le W^*\)，每个 \(\bar\lambda(v_*)\) 原像数 \(\ll S/v_*\)（\(v_*\le O(S)\)），再把相应非负页扩到全加性群，恰收 \(O(S)\)，**不是** \(O(Sv_*)\)。\((D_\gamma,v)=1\) 在各列从头保存，到开此范后才能为上包丢去。最终自碰必要条件
\[
 \Delta=h_1D_2-h_2D_1,\qquad U_*\mid\Delta,\qquad
                v_*\mid A\Delta .                                        \tag{1610′}
\]
\((A,v)>1\) 时不将末条件强换为 \(v\mid\Delta\)。同一原列两端的绝对权 \(1/(s_1s_2)\) 仍可用于整计数。

若 \(\Delta\ne0\)，先给两个对半素 \(D_1,D_2\) 及两非零整 \(h_1,h_2\)，真 \(U\) 是该非零整数的除数，\(v=c_Uv_*\) 亦只软多（\(c_U|U,\ v_*|A\Delta\)）。每 \(U,D,h\) 只有软多原记录：\(U,D\) 的真实有向分拆固定了原 \(u,d\)，即使交叉标也从非零 \(u-d\) 读 \(g\)；给 \(s|g\) 即读 \(k\)。故非等支人口 \(\lesssim M(GJ)^2\)。

若 \(\Delta=0\)，分数 \(h_i/D_i\) 字面相同。真 \(g/s\) 小于一切左素，\(|h_i|\ll FJ<P_{\min},X_{\min}^2\)。若有一份 \(h_i\perp D_i\)，两份皆本原，真 \(D_1=D_2,h_1=h_2\)，每给第一列第二只软多；\(\sum 1/s\lesssim MJ\)。否则两边各恰约去自己的小素 \(x_i'|D_i\)，大素相同，且 \(h_1/x_1'=h_2/x_2'\)。对给定第一列及 \(U\)，至多 \(O(X_b)\) 个真第二小素，给其值后第二 \(D,h\) 已定只软多；而首端 \(x_1'|k\) 是非零真整倍数，\(\sum_{s|g}s^{-1}\#\{0<|k|\lesssim sJ,\ x_1'|k\}\lesssim J/X_b\)，没有 \(+1\)。两端同一支的额外 \(X_b\) 正抵。所有字面等的加权人口合自由 \(v\) 至多 \(\lesssim S M J\)。不从真零 \(\Delta\) 读 \(U\) 或 \(v\)；根本没把原八异跨臂与临时开平方的同臂重素对相混。于是两混合标均有
\[
 {\cal E}\lesssim E_{\rm gen}:=\frac{J}{N}+\frac{(GJ)^2}{NS}
        \lesssim A^{-.168875+o(1)} .                                    \tag{1611′}
\]

### 3. 真同原半素的那个混标：先于两 \(g\) 回读 \(U\)

只在 \(U,D\) 各是一整个原半素时，同臂的每个 \(D_i=U\pm g_i\ell_i\)（在当前向同号）。由于 \(U\) 在 \(g_i,s_i\) 上单位，(1610′) 的 \(U|\Delta\) 蕴含
\[
             U\mid Z=s_2 k_1\ell_2-s_1 k_2\ell_1 .                       \tag{1612′}
\]
若 \(Z\ne0\)，先枚举真实 \(g_i,\ell_i,s_i|g_i, k_i\)；再读 \(U|Z\)，两实际 \(D_i\) 都由原差给出。当 \(\Delta\ne0\) 时再读 \(v_*\)；两 \(1/s_i\) 抵两真 \(s_i J\) 窗。这部分人口 \(\lesssim (G\, N J/F)^2\)，没有先把待求大、小素都枚举了。

若 \(Z=0\) 而 \(\Delta\ne0\)，两边 \(k_i/(s_i\ell_i)\) 是同一真有理数。对固定 \(s_1,s_2\)，按其有理值 Cauchy；自等 \(k/(s\ell)=\tilde k/(s\tilde\ell)\) 的票仅 \(\lesssim sJ(N/F)\)，因 \(k\tilde\ell=\tilde k\ell\) 为一非零整数，每个乘积软多分解且 \(|k\tilde\ell|\lesssim sJN/F\)。故两臂等比数乘 \(1/(s_1s_2)\) 至多 \(\lesssim JN/F\)。两 \(g_i\) 只此时付 \(G^2\)，自由 \(U\) 至多 \(O(N)\)，给定后能从真 \(\Delta\ne0\) 读 \(v_*\)。\(\Delta=0\) 一律用 §2 自己的 \(SMJ\)，不二算。这给
\[
 {\cal E}\lesssim E_{\rm align}:=
 \frac{J}{N}+\frac{(G/F)^2 J^2+(G^2/F)J}{NS}
 \lesssim A^{-.237240+o(1)} .                                           \tag{1613′}
\]
\(\log_A[(GJ)^2/(NS)]\le.440840-.609715=-.168875\)；(1613′) 后两项最坏 \(-.264395,-.389295\)。不为另一混标捏造 \(U-D_i=\pm g_i\ell_i\)。

### 4. 原有限点的具体整簇、全支持的带号换点，以及一步仍缺什么

(1609′) 及两端同一 \(v,\lambda,\eta,z_F\) 的 Cauchy 给
\[
 |{\cal B}[\Gamma]|\ \lesssim\
              K\sqrt{E_{\rm left}E_{\rm right}},                          \tag{1614′}
\]
用各自真实 (1611′) 或 (1613′)。取 \(K\le A^{.1670}\) 即两混标均负；两臂均属同原半素时可至 \(K\le A^{.2350}\)。其中每个 \(V\) 仍在原 \(\bar\lambda\) 点，不是把真实点换成随机 \(m\) 后称全谱已付。

* 两大素间允许任意计数范 \(\le A^{.0170}\) 的真角色对应（例如任一匹配及该数量的偏移；各 \(p,p'\) 的角色群不必同阶），对各自小素不作限制：小素的全一矩阵范 \(\le\sqrt{x c_U x' c_{U'}}\lesssim X_b\sqrt{c_Uc_{U'}}\)。故 \(K\lesssim A^{.167050}\)，实际仍有 \(-.001825\)；这里用精确 \(.168875\)，不是先截 \(.1670\) 再外推。不论 \(p\)-角色是否本原、\(x\)-角色是否到了 \(x^2\) 都保。两端角色矩阵若随真实行变，只有其统一计数范在此起作用。
* 一端在每个真实 \((U,v,\lambda,\eta,z_F)\) 选最多 \(c_U L_0\) 个完整 \(U_*\) 角色、逐个权模 \(\le1\)，其正范平方至多 \(L_0{\cal E}\)。另一端保持**原未剪钟**（或 (1577′) 处原平滑父的有界除数测试）用 (1570′),(1572′) 的两真大素门包 \({\cal H}({\cal F}')\lesssim G'A^{.004240}\le A^{.052000}\)。故一般 \(L_0=A^{.1150}\) 时整线性交平方标尺 \(-.0009375\)；同原半素的 \(L_0=A^{.1830}\) 给 \(-.001120\)。特别后者可只在一实际大素处取 \(A^{.0320}\) 个任意完整高/低角色、该臂整个小素及**另一端一切角色**不动，因为真小素地方的字符总数 \(\le x c_U\)；按 \(.150050+.0320\) 给 \(-.001595\)。名单不得回到同一 \(U\) 栏内另看 \(D,j,g\)。若两个这样的菜单要合并，其交在同父可用真张量直积范 \(\sqrt{L_0L'_0c_Uc_{U'}}\) 另付，不说一般有号子图单调。
* 同原半素的两臂还能做一次**满支持的真实局部换点**。对于右端的每个真 \(\chi'\bmod U'_*\)，指定一个真 \(t(\chi')\in(\mathbb Z/U_*)^*\)，使同一单位的原像数 \(\le C(1+\phi(U'_*)/\phi(U_*))\)，固定 \(C\) 或软因均可（枚举两真群均匀循环分配即有）。将左端的地方评价从 \(\bar\lambda\) 改到 \(t(\chi')\bar\lambda\)，右端原点评价；左右原 \(h,g,D\) 及整个 \(v_*\)-相未改。相应矩阵 \(\Gamma_{\chi,\chi'}=\chi(t(\chi'))\) **所有项均模1**。由完整单位群的字符正交，其计数范 \(\ll\sqrt{\max(\phi(U_*),\phi(U'_*))}\lesssim\sqrt{N c_U c_{U'}}\)，所以整个有号值 \(\lesssim A^{-.032190+o(1)}\)。这不是删一小片角色的叙述；是真单位上按对端角色作不同的置换，抵消的是这个满支持调制本身。反过来把 \(t(\chi')\) 对所有角色都取 1，会在一个单位上堆 \(\phi(U'_*)\) 个真实原像；(1609′) 此时费用 \(K\asymp N\)，不在结论内。也可用次幂 2 的真实两表等距编码所给的未归一 Walsh 符号作两半之差，尺寸取到两真实阶之大者，计数范相同；两半**和**没因此取得任何负幂。

与 (1605′) 的实波对照：那项可在未剪的 signed 余中减掉，这里在 (1607′) 的明确完整角色表上作 (1614′) 的测试；二者不是两个独立条件可以任意交剪。真正指定 \(A\) 的两个混标，在同一物理点让两真实地方表均全相干时，仍是尚未估出的普通宽有号项。

---

## 四素中央的双 Farey 端：保一枚完整原局部相仍可与未切另一臂相乘

固定充分大的偶数 \(A\)。只回 FS=centralfourprimesphere **22:20:34.711612Z** 与 EP=centralfourprimeendpoint **22:37:59.977985Z** 的普通 \(Q=p_1p_2,\ D=v_1v_2\) 整轴几何，保自己的两个充分水平参照。不是给 centralfourprimeprogressions 的某一模 \(p\) 整进程再截几何。记 \(a>0,\ b\ne0,\ (a,b)=1,\ a\asymp C,\ |b|\asymp T,\ CT\asymp B_0=N^2S,\ X\asymp1\)。本稿的数值在原来最平衡的普通带：
\[
                        \min(C,T)\ge A^{.4380}.                          \tag{1}
\]
不要求原真实 \(G\le F,\ J_i\le H\) 有任何缩短，允许 \(p_i\mid a,\ v_i\mid b\) 及 \(A\) 与两个外整数有公因。原 \(s_i=p_i v_i\sim S,\ p_i\sim P,\ v_i\sim R,\ PR\asymp S,\ (Ak j_i,s_i)=1\)，四色先在原四异有号和作真实恒等再固定；本臂的 \(p\) 色与 \(v\) 色也不相交。真实共同 \(k\sim G,Y',z\) 和原复输入全保。平方标尺 \({\cal N}=(G/F)/(N^2S^3)\)。本地恒等受 I-56 sourcei56mixedfareyarch (1599′),(1600′) 的启发，下面从本父重证，实际外分母与频箱库存完全不同。

结论：每一端若只把其中**一枚**原素处的有限相改为 1（另一枚全相），或把两枚均改为1，所得实际比较波与**另一个完全未剪的原臂**的整有号交，在 (1) 的原标尺均 \(\lesssim A^{-.00130+o(1)}\)。两端对称。因此在同一个实际 \(k,a,b,Y',z\) 表，原四异物理量等于两端各自保实波、把自己的两个有限因子各减 1 后再相乘的四因子有号量，加同一负幂误差。这不是说原全部四个有限因子的核心已小，也不把减 1 误作其 Haar 均值。

### 1. 物理原式和一个完整地方的精确压缩

定符号、真 \(k,Y',z\)，按 EP §2 的 \(x=x_++Y'z/(L B_0)\) 坐标，第一臂有限相是 \(e_{ap}(d j\,\overline{b v})\)，\(d=-\epsilon A k\)；另一臂用自身原共轭。公共实权为 EP 的 \(\Phi_{a,Y',z}(b/T)\)，在两正范中可由共同包罩，其真实 \(dz\,dY'/Y'\) 质量软。源 \(\alpha_{pvj}\) 包含 \(\beta_{pv}, f(j/J), e((\Theta+dY'z/B_0)j/(pv))\)，不依 \(a,b\)。两端各只带自己真门 \((a,v)=(b,p)=1\)，连同全局 \((a,b)=1\)。先取 \(b>0\)；\(b<0\) 用带号分母，同式或整体共轭。取 \(0\le u<a,\ ub=1+c a,\ \alpha=u/a,\ \alpha_-=c/b=\alpha-1/(ab)\)，并置
\[
 x=\frac{dj}{pv},\quad r_p=dj\,\bar v(p),\quad r_v=dj\,\bar p(v),\qquad
 L_p=e_p(-r_p c\bar b),\quad L_v=e_v(-r_v u\bar a).
\]
实际恒等与两个单相的特简形为
\[
 \begin{split}
 e_{ap}(dj\,\overline{b v})&=e(\alpha x)L_p L_v,\\
 e(\alpha x)L_v&=e_{ap}(u\,m),\qquad m\equiv dj\bar v\pmod {ap},\\
 e(\alpha x)L_p&=e(x/(ab))\,e_{b v}(c\,m'),\qquad m'\equiv dj\bar p\pmod {bv}.
 \end{split}                                                            \tag{2}
\]
确取 \(\ell\equiv-r_p c\bar b(p)\) 的指数或直接以 \(\bar b_{ap}=u+a t,\ t\equiv-c\bar b(p)\) 代入；\(L_p\) 正好是把 \(u\) 换为真逆的差。第二个式子把 \(r_v\bar a(v)=q\) 换为整数，则 \(m=(dj-a p q)/v\)；第三个式子同理以 \(\alpha_-\) 代 \(\alpha\)，且 \(c\equiv-\bar a(b)\)。不在 \(a\) 处逆 \(p\)，也不在 \(b\) 处逆 \(v\)。第三式的 \(e(x/(ab))\) 不可直接删：但 \(|x|\lesssim A GJ/S\lesssim B_0\)，故 \(x/B_0\) 与 \(B_0/(ab)\) 两个真有界量的指数可按幂级以一致绝对可和系数分离。第三式因而可在**同一**正范用下面的互换端估计；不以对端重选实坐标。

### 2. 真近频只有一个模素余类，字面零只能是本原对角

以 \(F_v\) 表示保 \(L_v\) 的真钟。其正方允许每个 \(a,k,Y',z,p,v,j\) 的任意有界系数，**不必对不同 \(a\) 相同**；它不能逐 \(b\) 改列权。对真 \(a\)，\(b\) 在长度 \(O(T)\) 的段，\((a,b)=1\)，故 \(u=\bar b(a)\in[0,a)\) 的每值 \(O(1+T/C)\) 重。维持 \(v\nmid a\) 的列限制。另一个门 \(p\nmid b\) 不可在原有号输入上直接删：用 \(1-1_{p|b}\)；在后一项固定 \(b\)，其可见 \(p\) 仅除数软多个，Cauchy 后按已定 \(p\) 分开正方再去 \(p\mid b\) 限制。该分块只保相同 \(p\) 的自对，绝不额乘 \(P\)。故只需控制全表（或各 \(p\) 分表）的 \(u\)-整数段 Fourier。

在长度 \(O(a)\) 的光滑大于1的正帽上，用普通 Poisson 或显式快降的 Dirichlet 包，得到 \(O(a)\) 倍同一 \(a\) 中真实频率对的 \((1+a\|\xi-\xi'\|)^{-C_1}\) 和，\(\xi=m/(ap),\ \xi'=m'/(ap')\)。这里 \(m'\) 暂记同一臂另一原柱（非 (2) 的反端指标）。置 \(P_*=[p,p'],\,t_1=P_*/p,\,t_2=P_*/p'\)，允许 \(p=p'\)。在宽 \(R_1/a,\ R_1\ge1\) 的频差内，取居中整数 \(l\bmod aP_*\)，则 \(|l|\lesssim R_1P_*\)，并有
\[
 aP_* \ \bigm|\ d(t_1 jv'-t_2j'v)-l vv'.                              \tag{3}
\]
对给定真实两源，\(v v'\) 与 \(P_*\) 互素；故 \(l\) 在模 \(P_*\) 一类，仅 \(O(1+R_1)\) 个候选，与 \(a\) 的数目无关。若 (3) 的整数非零则读出整个 \(a\)，即使 \((a,P_*d)>1\) 仍只除数软重。若为零，\((d,vv')=1\) 迫 \(d\mid l\)，而居中代表实际满足 \(|l|\le a P_*/2\ll A\le|d|\)；此用 (1) 的 \(a\lesssim B_0A^{-.4380}\) 与 \(P_*\le O(P^2)\)，即使两端互换也成立。因此只可 \(l=0\)，再有 \(j/(pv)=j'/(p'v')\)。原 \(j\perp pv,\ j'\perp p'v'\)，故字面仅同 \(s,j\)；两色不同唯一给同 \(p,v\)。这处理了同 \(v\)、同 \(p\) 和全异，不用对某个复合 \(a\) 假均布。先按 \(R_1\) 远环快速求和，后合所有真实 \(a\)，得到碰撞库存 \(\lesssim (S J)^2+C S J\)。原未截 \(u\) 的规范正范（含本来的 \(k,Y',z\) 及归一）遂为
\[
 {\cal H}(F_v)\lesssim (G/F)\,G(1+C/T)
          \left\{\frac J S+\frac{J^2}{C}\right\}.                       \tag{4}
\]
若用 (2) 第三式，固定 \(b\) 时 \(|c|\lesssim |b|,\ c\equiv-\bar a(b)\)，每个 \(c\) 至多 \(O(1+C/T)\) 重；\(p\nmid b\) 是固定的列门，\(v\mid a\) 缺口依该真实整数所含 \(v\) 的软数同样先分表。故 \({\cal H}(F_p)\) 有 (4) 对调 \(C,T\)、素角色亦互换的上界，包含前述实相分离。这个固定 \(b\) 的票允许列系数依 \(b\)，但不能另看 \(a\)。任意两端在最终有号比较时仍共享同一个 \(a,b\)。

若两地方相都替成1，波为 \(F_0=\sum\alpha_{pvj} e(\alpha x)\)。所有既约 \(\alpha\) 的真间距 \(\gg C^{-2}\)，每个 \(\alpha\) 的原 \(b\) 有界于 \(1+T/C\) 重。此处原列权须不依 \(a,b\)。在这份真普通源中，每给 \(k\)，\(x=dj/(pv)\) 的不同值至少相距 \(\gg |d|/S^2\gg1\)；真本原字面同位只同一列。将 \(x=\lfloor x\rfloor+\{x\}\) 的有界剩项在 \(e(\alpha\{x\})\) 以绝对级数分离，整数大筛长 \(B_0+C^2\)。两原素孔用有限容斥，若强制 \(p\mid b\) 或 \(v\mid a\)，固定真行后允许的标签只有真实整数的除数软数，分表正筛且各列只进自己的表。因此
\[
        {\cal H}(F_0)\lesssim (G/F)\,G(J/S)(1+C/T)(1+T/C).             \tag{5}
\]
该无标实波没有代入原水平 DC。

### 3. 同未切原端合出真有号四差

原另一端（未改任何 \(L_p,L_v\)）的正范有
\[
        {\cal H}(F)\lesssim(G/F)\,G
                    \{1+J^2(C^{-1}+T^{-1})\}\lesssim(G/F)G .          \tag{6}
\]
在 \(a\nmid d,\ b\nmid d\) 的真物理行，FO §1 的整 \(j\)-Poisson 读取两个非零整数后 \(\sum_{p,v}|F_{pv}|\lesssim S\)（非人工极行不需 \(1+J/E_-\)）；此处可另带任意逐行逐 \(p,v\) 且不看 \(j\) 的有界系数。每个固定 \(k\) 的异常 \(a\mid d\) 或 \(b\mid d\) 仅 \(O((C+T)A^{o(1)})\) 对，整钟直接 \(\lesssim SJ\) 已够得 (6)，(1) 强于 \(C,T\gg J^2\)。未将此上确还给 (4) 中任意逐 \(j\) 的修改。对共同 Fermi 实核不要求正号，只在这些正方使用切实的公共一范；两个严格水平密度的对应分割照 EP §1 还，各 \(\lesssim(G/F)GJ_1J_2/(\min(P,R)^2\min(C,T))\)，在 (1) 远为负。

记 \({\cal B}\) 为原 \(\mathcal N\) 乘完整 \(k,a,b,Y',z\) 的两个钟双线性。各自按 (2) 写
\[
 F_*=\sum_{p,v,j}\alpha_{pvj}\ e(\alpha x)(L_p-1)(L_v-1).
\]
两份原孔在各子项逐列照留。由 \(F-F_*=F_p+F_v-F_0\) 及 (4)–(6) 在**同一个**有号父回扣，
\[
                     {\cal B}(F,F')={\cal B}(F_*,F'_*)
                             +O(A^{-.00130+o(1)}).                     \tag{7}
\]
尤其每一个 \(F_p,F_v,F_0\) 单独与全未剪另臂的整交也有相同负余；首两项的强形式还允许 (4) 指定的任意列相位，例如为每个 \(a,p,v,j\) 选相位最大化在其后原 \(b\) 和的实部。不能因此用原 \(b\)-依赖的 \(L_p\) 作为已付列权。反射到另一端的同类叙述要交换哪一个整数先固定。

十六 PQR 真角，设 \(B=\min(C,T)\ge A^{.4380}\)，则 (4) 的非字面项共同可界 \((G/F)G J^2\,O(1/B)\)，自身最坏幂 \(-.050182\)；与 (6) 开根同乘后看 **同一参数角的** \(f+h-\tfrac12\log_A B\le-.001320\)。两个对角或 (5) 与 (6) 的交均 \(\le-.030081\)，因为 \(\max/\min\lesssim B_0/B^2\)。各单范、实分离与原两 DC 均有正余，留上式所标值。本稿估的是每个固定 \(A\)、全 \(G,J\) 在普通最平衡几何里的这些有号项；保两个有限相全交互的 (7) 右端仍是实际难项，不能按 (4) 的正范再删剩余某个高整数波。

---

## 两枚实际平衡素的 Salié：一个全位、另一个长柱；单局部二次号

固定充分大的原偶数 \(A\)、\(A_0=A/2\)，matchedcentral 的 A 档。用 midpointroots **21:25:38.666982Z**（MR）(1)–(6)、centralgeodesic（CG）(2),(5)、saliewholegram **22:32:09.232661Z**（WG）(3),(4)、saliefulltwist **22:39:35.084378Z**（FT）(8) 的计数 Fourier 约定。\(W=S^2,\ \mathcal D=N^4W\)。在完整原乘积档里取实际有序**两互异奇素** \(w=P Q,\ P\asymp P_0,\ Q\asymp Q_0,\ P_0Q_0\asymp W\)，\(P,Q\) 都大于全部四个左素且 \(P_0,Q_0\ll N^2\)。可指定次序/去重或乘任一有界 \(w,P,Q\) 权。保真正最高 Jacobi 壳 \(\kappa=w\)，也就是 \((w,A_0 E)=1\)；\(w\) 与左模 \(L\) 自动互素。原两向有限相、真实 \(s,z\) 实波、四素配色在有号和的回收、两个非零 \(j_i\) 帽和实际共权都不变。只对所有原互素分解已合成的 \(w\) 作这次 Salié 分析，不把 \(v,|l|\) 单独裁后再说仍有同一个 \(k\)。

**原支持的结论。** 若 \(P_0,Q_0\asymp S\)，每个真实 \((P,Q)\) 可选 \(\le A^{.1620}\) 个任意 \(k\bmod P\) 的真单位值；在这些类上保**整个** \(k\bmod Q\) 单位表，取原 \((k/w)\) 和原相位，无额外扭曲。得到的实际有号量 \(\lesssim A^{-.00139+o(1)}\)，允许全部 \(G_i\le F,J_i\le H\)。还可在同一行加上反面 \(\le A^{.1620}\) 类模 \(Q\) 和整模 \(P\) 所成的并：交部另付、只计一次。同一实际 \(w\) 一个这样填满的柱有 \(\asymp Q A^{.1620}\) 个单位 \(k\)，而不是仅 \(\le A^{.1620}\) 个全模点。\((P,Q)\) 可在同一个常数倍 \(S\) 档，比如取两段不交正宽素池；这确是含平衡分解的整 \(w\) 族，不是大主因子的小余数族。**一般满 \(k\) 仍开。**

### 1. 完整被保留的一位给两条线，不丢真实单位门

写 \(B_i=p_i d_i,\ h_i=g_i j_i,\ E=h_1B_2-h_2B_1,\ L=B_1B_2\)；暂定各臂两处互反号 \(R_i(B_i)\)，即 \(+1\) 在其一、\(-1\) 在另一。用 WG(2),(3) 的真 \(w_L=1\)，本臂有 \(e_{B_i}(A_0 h_iR_i/\!w)\) 与 \(y_i=A_0 h_i/B_i(w)\)。实权含 \(e(Ah_i s z/(B_iW))\)，不依 \(P,Q\)；共用正径 \(d\mu_w\) 的普通档由同一个 \(B_*(s,z)dz\,ds/s\) 罩、质量软。确这里 \(Xs(1+z^2)-1/(4Xs),X=w/W\asymp1\)，\(X\) 一阶对数导数以 \(1+|P_{\rm geom}|\) 罩，再由 CG(2)、FT §2 的稍宽 \(X\) 段真径一导上包取上确。绝不把原 \(s,z\) 的两相分别换到不同点。

记 \(x=y_1-y_2\)。以每 \(w\) 的任意函数 \(\omega_{P,Q}(k\bmod P)\) 乘原真 Salié 项，模 \(Q\) 无权。由 FT(8) 的完整奇页核 \(D^{(P)}\)，令
\[
 M_{P,Q}=\max_{\xi(P)}
 \left|\sum_{a(P)^*}\omega_{P,Q}(Qa)\,e_P(a(\xi^2-1))\right|\le K .       \tag{1}
\]
\(P,Q\) 两位的真 \(k\) 分别取作 \(a=k/Q(P),\,a'=k/P(Q)\)。因 \(g(1;PQ)=(Q/P)(P/Q)g(1;P)g(1;Q)\)（\(g\) 在此是二次 Gauss），真实的 \((k/PQ)\) 换标又给同两因子，它们恰抵。故在真双单位 \(x\) 上原核严格等于
\[
 D^{(P)}_{\omega(Q\cdot)}(x/\!Q)\,
     \{e_Q(x/\!P)+e_Q(-x/\!P)\}.                                        \tag{2}
\]
\(P\)-卷积在计数 \(\ell^2(P)\) 上范 \(M_{P,Q}\)，乘输入表 \(1_{P\nmid x}\) 只是减去点对点对角块，范至多 \(2K\)；乘 \(Q^{-1}(P)\) 所致表的变换只是共同置换。\(Q\nmid x\) **不能**靠在非单位点使用 (2) 的双根公式：原最高壳在那里为零。我们暂对全部 \(x(Q)\) 用两个完整线性波，再扣 \(y_1=y_2(Q)\) 的原补页。后者在每个同 \(Q\) 类上是同一 \(P\)-矩阵的直和，每个共实点范 \(\le4K\)。用 WG(4)（此处 \(k_1=k_2=0\) 表共左素数目）及 Cauchy，此价至多 \(K\sqrt{D_1D_2}\)，其中
\[
                 D_i=J_i/N^2+J_i^2/W.                                  \tag{3}
\]
(3) 也可直接对原几何同 \(y\pmod {PQ}\) 的有理差计数：字面相同仅 \(O(N^2 J_i A^{o(1)})\) 对，不同有理数则 \(PQ\) 是固定非零 \(A_0 E_{bb'}\) 的除数，有序实际分解只软多。不能对 \(P\mid A_0\) 或 \(Q\mid A_0\) 的行无条件说双根；它们无原 \(\kappa=w\) 支，先剔这两个共同行条件。原真 \(h_i\) 在 \(P,Q\) 确为单位，因为 \(0<|h_i|<N_{\min}<P,Q\)。

### 2. 原 \(Q\) 端互反只去一枚左素，相同 \(y(P)\) 才能去掉另一相

取 (2) 的一个号 \(\epsilon=\pm1\)。在同一 \(P\)-坐标 \(y\) 合原臂并带上 \(Q\)-线性波。对每原记录作真互反
\[
 e_{B_i}(A_0h_iR_i/(P Q)) e_Q(\epsilon A_0 h_i/(P B_i))
 =
 e_P(-\epsilon y/Q)\ e_{B_i}\big(A_0h_i(R_i-\epsilon)/(P Q)\big)\
 e\big(\epsilon A_0h_i/(P B_i Q)\big).                                  \tag{4}
\]
第一个相只在固定 \(P,Q,y\) 的 \(|\cdot|^2\) 外去掉；绝不在完整有号总和中把它设为1。两左素反号使 \(R_i-\epsilon\) 在其一为0，在另一枚 \(\pi\asymp N\) 为 \(-2\epsilon\)。记另枚左素 \(d\)，(4) 中仍活的有限相恰 \(e_\pi(-\epsilon A h_i/(dP Q))\)。末端真 Arch 相不删除：在两个紧实变量 \(A_0 h_i/(P B_i Q_0)\) 与 \(Q_0/Q\) 用指数的绝对幂级或光滑双 Fourier；有界性因 \(A F H/(N^2 W)\lesssim1\)，各分离项的总有界权只软。故在完整正范中可用三角/加权 Cauchy，固定共同模式后本臂余系数 \(\alpha_i\) 可依 \(P,y,s,z,\pi,d,g_i,j_i\) 而**不依 \(Q\)**；纯 \(Q\) 的因子只在正方作共同界。原配色、两实帽与素孔均还在，没有在原和让输入随 \(k\) 改号。

固定 \(P,y,s,z\)。在同一个正方、同一 \(y=A_0h_i/B_i(P)\) 坐标上取完整 \(Q\) 和；只有先用 (1) 的算子界与两臂 Cauchy 后，才把 \(Q\asymp Q_0\) 的素表扩至全整数 \(n\)。在 \(\pi\mid n\) 处将该 \(\pi\) 表定为零，别的 \(\pi\) 仍在；因 (4) 第一个相已在同 \(y\) 的正方取掉，不需要对 \(n\) 添装 \(P\)-逆或 \((n,d)=1\)。真实 \(P,Q\) 大于全体 \(\pi,d\)，所以这种延拓不改任何原项；不声称 \(Q\) 的真素均匀。记 \(G=G_i,J=J_i\)，本臂 \(g\asymp G,\,\ell\asymp N/F\)，如下均以 \(\mathcal D\) 归一。

对模各真 \(\pi\) 的零延拓函数作概率加性 Fourier。常数是 \(-\pi^{-1}\sum_{i:\pi_i=\pi,\,y_i=y}\alpha_i\)，因 \(A h_i/(dP)\) 真单位。在整个 \(P,Q,y\) 上这部分的总平方
\[
                  \lesssim J/N^4+Q_0 J^2/(N^2W) .                       \tag{5}
\]
确每 \(y\) 的全常项绝对值以该 \(y\) 记录数除 \(N\) 罩；再合 \(P\)，字面等 \(h_i/B_i=h_{i'}/B_{i'}\) 者 \(O(N^2J)\) 对、各见 \(O(P_0)\) 个 \(P\)；非等者 \(P\mid E_{ii'}\ne0\) 只有软多 \(P\)，至多 \(N^4J^2\) 对。最后 \(Q_0\) 个整数、除 \(N^2\mathcal D\)，即 (5)；不能给各 \(y\) 人为均匀度。

所有非零 \(\pi\) 频的真实分数跨各 \(\pi\) 间隔 \(\gg N^{-2}\)。长度 \(O(Q_0)\) 的普通加性大筛给 \(O(Q_0+N^2)\) 乘全 Fourier 系数平方。每 \(\pi\) 的 \(n\mapsto\bar n(\pi)\) 在单位页一一，概率 Parseval 后正扩一个全页再作加性 Parseval，总平方系数由在同 \(P,y,\pi\) 具有同 \(h_i/d(\pi)\) 的记录对数罩，没有多一份 \(\pi\)。所以合全 \(P,y,\pi\) 的碰撞必须同时满足
\[
 \pi\mid j_1\ell_2-j_2\ell_1,\qquad
 P\mid h_1d_2-h_2d_1 .                                                    \tag{6}
\]
后一式因同 \(y\) 且 \(P\nmid A_0\)，前一式由同一臂真定向 \(\pi-d=\pm g\ell\)；素 \(P\) 可大于真 \(\pi\)，这里没有按原 CG 的 \(v<N\) 延用任何逆元假设。第一整数非零时先枚举六个短数 \(g_i,\ell_i,j_i\)、读真 \(\pi\)，然后 \(d_i=\pi\mp g_i\ell_i\)。若第二整数为零，\(d_i\) 真素且 \(|h_i|<d_i\)，故 \(d_1=d_2,\ h_1=h_2\)，结合 \(g_1\ell_1=g_2\ell_2\) 便推出第一整数亦零；矛盾。因此随后只软多 \(P\)。第一为零、第二非零时 \((j_1,\ell_1,j_2,\ell_2)\) 仅 \((N/F)J A^{o(1)}\) 组，再给真 \(\pi,g_1,g_2\)，仍从第二非零整数读 \(P\)。都零时真记录只 \(\lesssim N(N/F)G J\) 对：定 \(\pi,d,h\) 后 \(g|\,\pi-d\ne0\) 只有软多个，首条人口用 \(\pi,g,\ell,j\) 计；此时才真有 \(P_0\) 个 \(P\)。由 \(Q_0\ll N^2\) 与原归一，非零频一端总二能至多
\[
  U_i=\frac1W
   \left\{ (G_i/F)^2J_i^2 + (G_i^2/F)J_i
                       +P_0(G_i/F)J_i\right\}.                           \tag{7}
\]
其价格与整 \(P y\) 投影吻合，不取逐 \(P\) 大筛再假其它库存独立。

### 3. 完整原柱与一个地方的全二次号

置 \(V_i=U_i+J_i/N^4+Q_0J_i^2/(N^2W)\)；(2) 两真实号各在同一个 \(P,Q,s,z\) 应用 (1)，再用 (5)–(7)，故原有号总量
\[
                         \lesssim K(\sqrt{V_1 V_2}+\sqrt{D_1D_2}).        \tag{8}
\]
对任意 \(\le K\) 个原 \(k(P)\) 类、类间可赋任意有界权，(1) 自动成立；整个 \(k(Q)\) 都保留其真 Jacobi 和原有限相。\(P_0,Q_0\asymp S,\ K=A^{.1620}\) 时，(7) 字面同位最紧上界 \(.1620+h-\sigma\le-.001404\)，非同位与 (3) 至多 \(.1620+2h-2\sigma\le-.164808\)。反面同样；若两方向各有 \(K\) 类，交部仅 \(K^2\) 个全模 \(k\)，其完整卷积范 \(\le K^2\)（FT(8)）、两处 \(x\) 缺单位各为同类直和收缩，故价 \(\lesssim K^2\sqrt{D_1D_2}\le A^{-.002808+o(1)}\)。真实并集用两柱减交部。未把两个各自正范的有号省两次相乘。

另可取整个单当地 \(\omega_{P,Q}(k)=(k/P)\)。此时 (1) 由完整素 Gauss 给 \(K=\sqrt{O(P_0)}\)，含真 \(1-\xi^2=0\) 时零而非假非零。若 \(P_0\asymp S A^{-.0030}\)（\(Q_0\asymp S A^{.0030}\)），即使 \(G_i=F,J_i=H\)，(7) 付款中最紧的 \(P_0^{3/2}H/W\) 指数 \(h-\sigma/2-.0045\le-.001133\)；其余真预算有更大余量。若 \(P_0,Q_0\asymp S\)，在两臂各满足 \((G_i/F)J_i\le H A^{-.0045}\) 下同价。后情形可互换 \(P,Q\)：两个各自一次额外地方 Jacobi 的整差均 \(\lesssim A^{-.00112+o(1)}\)。FT 的全 \((k/w)\) 额外扭差在同一行族、\(\kappa=w\) 仍 \(\lesssim A^{-.00074+o(1)}\)（FT 在完整正 Gram 先剔源无关的 \(w\) 集、再正扩）。因此在此受限实钟区四对实际 \(((k/P),(k/Q))\) 符号象限各为该同父原总量的四分之一，加 \(O(A^{-.00074+o(1)})\)。这是三个真实有号差推得的平衡，**不是原四分之一的共同值小**。在全 \(G=F,J=H,\ P,Q\asymp S\) 时 (8) 对此单二次签名的字面项还差 \(+.003367\)，不在结论内。

---

## 给四素低中央添一张真实非密正伴：两枚同角色 Fricke 号必须相等

固定任意充分大偶数 \(A\)，真正保留 FO=centralfourprimeorigins **22:13:00.103117Z** (1),(2) 的有界输入和 \(X\asymp1,\ \max(C,T)\le A^{.4750},\ B_0=CT\asymp N^2S\)。两边均可取满 \(G=F,\ J=H\)。这次回到 FS=centralfourprimesphere **22:20:34.711612Z** (1)–(7) 的原正上包入口，**在开谱以前**添一个非负项。不是对既有的低谱有号迹删一半再声称它本来就小。灵感来自 I‑56 sourcei56rolecompanions (1506′)–(1511′)，但此处半素分子为 \(j/s\)，外整数尺度 \(N^2S\) 不同；用下述真实单位页与有理频的两个独立同表估计，无需把原来可能很大的公共实相从 \(j/s\) 剥掉。

同一新充分正父只余 \(E=L=p_1p_2v_1v_2\) 的反射偶、全 Fricke 正的未扭中央首矩，在这个首矩中还必须
\[
              w_{p_1}(f)=w_{p_2}(f),\qquad w_{v_1}(f)=w_{v_2}(f).       \tag{1}
\]
这是固定四真素上八种全正积的**形式符号**只留四种，不是新形式人数减半，也不表示其中任何一个未扭有号谱项已经付掉。有两套**各自完整**的估计：
* 不用项目射影大筛，只剩实 \(|\tau|<.5400\) 或可能的互补，并满足 (1)。归一平方余量可留 \(-.0021\)。
* 若用 [#573 (1) \(m=1\) 的书面分析输入](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)，可用 **FS 原来的 .3500 径核**，只剩 \(|\tau|<.3500\) 或互补且满足 (1)，平方余量可留 \(-.0015\)。不把该书面输入称作 Lean 已证，第一条独立于它；两结论都不在特定真谱位置把早先未改父的一个子迹置零。

### 1. 原钟和第三尖点：只加稀格，绝不硬加整个无标 DC

沿 FS 的 \(\mathcal N=(G/F)/(N^2S^3)\asymp(G/F)/(B_0S^2)\)、\(s=pv\asymp S,\ (j,s)=1,\ 0<|j|\lesssim J\)。同样的原矩形逆实相分离模式、\(a_*=.5400,\ R_*=.2650\log A\) 或 FS 原 \(.3500,.4050\log A\) 的正径 \(\nu\)，同一份 \(k\asymp G\) 的原外正包与 \(d=-\epsilon Ak\)。定它们和每个共同实输入，记
\(b_{s,j}=\beta_s f(j/J)e(\Theta j/s)1_{(j,s)=1}\)，包含 FS 允许的公共紧模。可以让 \(\Theta\) 原样任意，不为其大小计 Mellin 损，小 \(j\) 的真实平滑性只用于共享行的 Poisson。FS 原正父 (3) 全部保留，故仍上包 FO 原已扩矩形。

另用一张真 \(d_{\rm local}=1\) 钟的正方（不改原表）：
\[
 \mathcal N\sum_{k} b_k\int d\nu(W)\int_0^\infty \!
 \sum_{\substack{a\ge1,\ b\in\mathbb Z,\ (a,b)=1\\ {\rm keep}}}
 w_0^2\!\left({|b+a yW|^2\over B_0 yY}\right)
 \left|\sum_{s,j:\,(a,s)=1} b_{s,j}\,
    e_a(dj\,\overline{bs})\
    e\!\left(-{dj\over s}\Re{1\over a(b+a yW)}\right)\right|^2{dy\over y},
       \qquad W=\xi+iY .                                                    \tag{2}
\]
模 1 是唯一类；真 \(b=0\) 仅 \(a=1\)，可以照留，或按一份接触单还。给两个不同钟帽，先按原 FO 正父各自处理，非对角色项再用双线性。四异开式给与 FS **完全同一个** \(L,n=d\Delta,\ \Delta=j_1s_2-j_2s_1,\ (n,L)=1\) 的 \(P_{n,L}\circ W_L(i y)\) 真球卷积（\(Q=1,D=L\)）；FS 的每状态在完整轴的 \(dy/y\) 可照其原式缩放，不能在 (2) 剪过之后作此缩放以伪称谱恒等。把 (2) 暂补完整，随后显式减掉实际未添的样本。真实附记本来是 \(w_L(f)=1\)（全轴先杀 \(w_L=-1\)），不是任意形式处的一个新假正号。

设 \(a_0=(a,d),\ c=a/a_0,\ \varpi=a\sqrt{yY/B_0},\ Z=\sqrt{B_0 yY}=B_0\varpi/a,\ \Lambda=|d|J/(SB_0)\lesssim1,\ K=1+\Lambda/\varpi\)。原帽使 \(0<\varpi\ll1\)。在 \((a_0,a\asymp V,\varpi\asymp\varpi_0)\) 的共同倍档用其代表 \(C_0=V/a_0,\ K_0=1+\Lambda/\varpi_0,\ Z_0=B_0\varpi_0/V\)。**keep** 取非密格 \(C_0K_0>Z_0\)；这是物理外取样的真限制，不依任一内半素、频率或颜色。可在下列极低带全留（其实没有样本）。允许 \(a\) 与 \(d\) 有任意完全公因，\(a_0,c\) 可相交。

### 2. 共享的实样本、完整四异参考及小高度

只针对 (2) 自己的新增样本，不能从 FS 原 \(X_p\) 的局部因子直接搬价。若 \(a\nmid d\)，令 \(y_a=d\bar b(a)\in[0,a)\)。互反后只有一个真实非零载体 \(y_a+a i\)，需 \(s\mid y_a+a i\)。整 \(j\)-Poisson 的 \(i\) 窗为长 \(O(S/J)\) 及平滑尾，中心含上述共同实相及 \(y_a/a\)。固定指定 \(p\) 则 \(i\) 在一个 \(p\) 类再从非零载体读 \(v\)；去 \(p|j\) 的原倍数只留 \(v\)，去 \(v|j\) 只留 \(p\)，各自真实 \(J/p,J/v\) 与释放的那一个素相抵，双孔空。于是所有标签一范 \(\lesssim S(1+J/E_-)\)，指定任一 \(\rho|s\) 的一范 \(\lesssim(J+S/\rho)(1+J/E_-)\)，\(E_-=A^{.166050}\)。这容大的实中心，无需原 \(a,d\) 互素。每个 \(W,y\) 的原本原椭圆点数 \(\lesssim B_0\)，非零格的有效 \(\log y\) 区间软，故所有共享（含相同 \(s\) 以及其实际零 \(\Delta\)）按实际真块相交整付，如 FS(4)。

若 \(a\mid d\)，不对字面零载体读素。此时 \(c=1\)，只在 keep 区，故 \(Z\lesssim1+\Lambda/\varpi\)，即 \(Z\lesssim1+\sqrt{B_0/a}\)。每个 \(W,y,a\) 的真 \(b\) 只在长度 \(O(Z)\) 的一段；\(a|d\) 只有软多，支撑内 \(\log y\) 仍软。对共有一个或两个素的真实两标签，直接用 \(\lesssim S^2J^2/E_-\) 个带权真项。所有新增共享原样本的总费不超过
\[
 {G\over F}GM_\nu\!
   \left\{ {J+P+R\over S}(1+J/E_-)^2
                   +{J^2\over E_-\sqrt{B_0}}\right\},\qquad M_\nu=\int d\nu .
                                                                            \tag{3}
\]
不是把整张含 \(a=1\) 的未经剪切附加方当小。四异使用先在原有号和上的有限四色恒等，或对两个相同角色用随机正负号取期望及容斥后分别极化。后面的正范可各自包含真实相同 \(s,j\) 的自对角。

对四异，全轴的 q=1 真物理加项要配自己真实 q=1 的完整水平均值 \({\rm DC}_1\)；要付的是 **该完整均值减未添的实际密格样本**。另一折 \(q=L\) 的完整水平按 FS(5) 独付 \(\lesssim (G/F)G M_\nu J^2/S^2\)，因为 \((n,L)=1,\ |c_{L b}(n)|\le(b,n)\)，相交高次处为零。两折把各自水平均值伸至整轴的短端误差各 \(\lesssim N\) 每对，非零连续同价，仍按 FS §3，不能将两折参照等同。若 \(y<c_1Y'/B_0,\ Y'=\Im(-1/W)\)，每个 \(b\ne0\) 有 \(|b+a yW|^2/(yY)\ge b^2Y'/y\)，故样本全空；\(a=1,b=0\) 亦因 \(y/Y'\asymp B_0\) 才有支而空。这个低带中真 \({\rm DC}_1\) 不为空；其逐对绝对值在固定 \(W,y\) 为 \(\lesssim\sqrt{B_0yY}\sum_{a\ll\sqrt{B_0/(yY)}}(a,n)/a\)。定非零 \(n\) 用除数和后，积至 \(c_1Y'/B_0\) 每对 \(\lesssim1\) 因 \(YY'\le1\)。归一 \(\lesssim (G/F)G M_\nu J^2/B_0\)。高带各实际 \(a,y,\varpi\) 只在多项式范围内，真倍档软多。

### 3. 真实水平差的两套同表上包

对每定 \(a_0|d\) 和真实 \(c\asymp C_0\)，\(d/a_0\) 在 \(c\) 单位（不必 \(a_0\perp c\)）。有限样本按 \(b(c)^*\) 枚举，保 \((b,a)=1\)；在长度 \(|I|\) 的任一区间，每类的计数等 \(\rho |I|/c+O(\tau(a))\)，\(\rho=\prod_{\ell|a,\ \ell\nmid c}(1-1/\ell)\)。该密度正是同一真实下行全部 \(b(a)^*\) 的水平平均。定单位类后置 \(\eta=(b+a y\xi)/Z,\ x=(d/a_0)\bar b(c)^*\)，相位与实帽为
\[
 e_c(xj\bar s)\,e\!\left(-\operatorname{sgn}(d)\,{\Lambda\over\varpi}
              {jS\over Js}{\eta\over\eta^2+\varpi^2}\right),\quad
                w_0^2(\eta^2+\varpi^2),\qquad (s,a)=1.                  \tag{4}
\]
只有在真密格取 sample−DC 的一次分部，导数成本 \(O(K_0)\)；非密格只估其完整水平积分，成本 \(O(Z_0/c)\)。两臂同号或共轭均在共同的 \(\eta\) 先 Cauchy；导数落一臂只多 \((j/J)(S/s)\) 有界列因。故本档损失至多 \(\min(Z_0,C_0K_0)\) 乘每个正方的
\[
 {\cal I}=\sum_{c\asymp C_0}{1\over c}\sum_{x(c)^*}
          \int_{\rm real}\left|\sum_{\substack{s,j\\(s,a_0c)=1}}
                  b_{s,j} e_c(xj\bar s)e(\text{式 (4) 实相})\right|^2 .
\]
\(\rho\le1\) 只在这个正量后舍；所有 \(c\)-范围和 \((a_0c,d)=a_0\) 所给限制也只在此后放大。\(dy/y=2\,d\varpi/\varpi\) 使每真 \(\varpi\) 上的实相不再看 \(c\)。\(\eta,\varpi\) 积分用共同紧包：\(\varpi\) 小时帽令 \(|\eta|\asymp1\)，\(\eta/(\eta^2+\varpi^2)\) 在每个符号上是导数与逆导数有界的坐标，\(\varpi_0/\varpi\) 也在紧区间；开正方后受固定非负光滑平顶控制。\(\varpi\) 不小时 \(K_0=O(1)\)，直接取绝对。由真 \(c\) 单位页扩整加性正方，再开平方和、对实频差平滑积分，得
\[
 {\cal I}\lesssim C_0 SJ+{(SJ)^2\over K_0}.                             \tag{5a}
\]
确字面 \(j/s=j'/s'\) 由各原 \(j\perp s\) 只给同 \(s,j\)，因此保 \(C_0 SJ\)。否则 \(\Delta\ne0,\ c|\Delta\) 先读真实除数。不同既约 \(j/s\) 实间距 \(\gg S^{-2}\)，故每个实际柱在 \(|jS/(Js)-j'S/(Js')|\le T/K_0\) 中的伙伴 \(\ll1+TSJ/K_0\)。按平滑快尾求和，自身不含时多写的 \(1\) 已被首项覆盖。即使 \(\Theta\) 巨大也只是逐真列模一，不作导数。另若使用首段明列 #573(1)，则在同一真实 \(a_0,\eta,\varpi\) 直接对 \(c,x\) 原正表（不扩成非单位）得
\[
 {\cal I}\lesssim C_0 SJ+{(SJ)^2\over C_0}.                              \tag{5b}
\]
因 \(b_{s,j}1_{(s,a_0)=1}\) 连同 (4) 的实相与 \(c,x\) 无关，\(J\le S,\ m=1\)，原 \((s,c)=1\) 正是该输入的门。(5b) 不是为每个 \(c,x\) 任意择输入的估计，不在 (5a) 开出的去号子图中重领筛。

还有真实 \(C_0 Z_0\asymp B_0\varpi_0/a_0,\ K_0\varpi_0\lesssim1\)。因此对角用 \(C_0\min(Z_0,C_0K_0)\lesssim B_0\)；第二项在 (5a) 用 \(\min(C_0,Z_0/K_0)\lesssim\sqrt{B_0}\)。若可用两表择优，则
\(\min(C_0K_0,Z_0)/\max(C_0,K_0)\lesssim B_0^{1/4}\)，因为 \(Z_0\lesssim B_0/(C_0K_0)\)，且 \(\max(C_0,K_0)\ge\sqrt{C_0K_0}\)。在同一个原归一，合稠密差及非密均值的全价分别
\[
 {G\over F}GM_\nu
       \left\{{J\over S}+{J^2\over\sqrt{B_0}}\right\},
 \qquad
 {G\over F}GM_\nu
       \left\{{J\over S}+{J^2\over B_0^{3/4}}\right\}.                  \tag{6}
\]
**没有**断言非密区物理样本本身小；它被真实加入初始正父。把 (6) 当整个无标 spectral trace 的上界会丢掉这一页。

### 4. 当初的稀正伴如何实际筛出 (1)

按上节，新增稀方 = 四异的完整无标球尖点周期 + 自己的共享和 (3) + (6) 与两折/连续的有号已付误差。完整四异的非零 Poincaré 入种子及整轴的中央输出、原 \(\Delta,k,\Theta,j_i,s_i\) 与 FS **逐个相同**。在每个真 oldclass 全正线，附加的 \(W_L\) 号为 \(+1\)，故合谱标号恰 \(H_{s_1}(w)H_{s_2}(w)+1\)，不是把原 \(w_\Pi\) 当正数。十五个 proper 依 FS(6),(7) 各自重付：标号 \(1\) 对每个固定 \(E,f\) 不看被合的遗漏自由素；原单位 \(\Delta,L\)、同 \(k\Delta\) 的有号聚簇和球 seed 均未改。最高 \(E=L\) 时该标号与 \(1+w_{p_1}w_{p_2}\) 相差 \(\lesssim E_-^{-1}\)，按 FS 的同一个完整绝对 \(4,4,2\) 界乘这一份真小因后再扣。于是在 \(w_L=+\) 内只余 (1)，其系数为 **2**；不对 \(E=L\) 的四原素分别丢三份符号。

十六 PQR 真角。第一径 \(\mu=.051922717,\ h_\nu(i\theta)\) 的最高幂 \(+.002905836\)（小于 FS），高实抑制 \(-.143100\)。式 (3) 普通与极行 \(-.05576328,-.16837828\)；(6) 首列两项 \(-.06393928,-.00232828\)；反折全 \(q=L\) DC 与低空带 \(-.22734328,-.44439728\)。FS 重估后的真满级高实 \(-.00303050\)，最高低谱的 \(E_-^{-1}\) 修补 \(-.02307466\)；十五个旧层的互补税均不增。第二径 \(\mu=.105432752\)，(3) 为 \(-.00225324,-.11486824\)，(6) 第二列两项 \(-.01042924,-.16985274\)，反折及低空带 \(-.17383324,-.39088724\)，沿 FS 原高实 \(-.00168050\)、标号补差 \(-.01922031\)。故两条前述余量各足。它们都是原矩形经**不同的正上包**后，只需控制相应小谱的实际有号中央量；从第二条不能说未加正伴的 FS 各个 \(w_\Pi=-\) 的原项单独很小，仍没有全宽固定 \(A\) 的最终结论。

---

## 两混标，固定每个原偶数：指定一个真素的全有限相 × 完全未截另一臂

接 (1532′)–(1534′)、(1568′)–(1572′)、(1577′)、(1599′)–(1606′) 的同一原八异平衡 Fermi 父。源在 #551 §1 引 #517(3) 的第一有号平方，左右色先定，原 \(v=R,\lambda=|l|\asymp S\)、\((v,\lambda)=1\) 及真正实参数 \(\eta,z_F\) 均共用。每个端的符号 \(\epsilon\) 固定。本文给确定性结论，不平均目标、不更换真 \(A\) 对不同素的值。

记 \(\mathcal F\) 为 (1600′) 原有号端，\(\mathcal F_\rho\) 只保指定的**一个真素角色**（可为两大、两小中任一个，素值随记录），\(\mathcal F_0\) 只保原实波；三者均保所有原单位孔及完整实位。则对任一预定有界的本端 \((g,n)\) 除数权（尤其其精确等于1的指标），两端允许不同权，
\[
 |\mathcal B(\mathcal F_\rho,\mathcal F')|+
 |\mathcal B(\mathcal F,\mathcal F'_{\rho'})|
          \lesssim A^{-.00088+o(1)}.                                      \tag{1615′}
\]
这是**一端只留一处实际有限相，而对端四处全留**的原两混标完整交，两端钟、全部 \(v,\lambda\) 和全部真实 \(g,g'\) 均不取小。指定大素或本端 \(s=1\) 的未分解原 \(j\) 钟时，本方向可取 \(-.00357\)。下文不把 \(s=1\) 与 Poisson 后的 \((g,n)=1\) 混同。取 \(\mathcal B\) 为共同真实 \(W\) 的原双线性型，\(\mathcal H\) 为同归一 \((M^2 S^2)^{-1}\) 下 \(|W|\) 的臂平方，\(\lesssim\) 容固定软损。仍**没有**证明所有两处及以上同时活跃的普通主项。

### 1. 未截端：要在真实一份径积分中还大位移

真左半素 \(u,d\asymp N,\ u-d=g\ell\ne0,\ |\ell|\lesssim N/F,\ g\asymp G\le F\)，\(M=N^2\)；每端 \(U,D\) 是按对应混标重新配好的半素，\(B=UD=ud\)。不假 \(g\mid U-D\)。保持 \((D,v)=(U,\lambda)=1\)，\(A\) 在每个原素处是单位。本档 \(N=A^{[.40990,.41010]+o(1)},\,S=A^{[.199815,.200060]+o(1)},\, F\lesssim A^{.047760},\, J\lesssim A^{.172660},\ AFJ\lesssim MS^2\)。两臂 \(G,J\) 可各异。四大素尺度各 \(P=A^{[.25995,.26005]+o(1)}\)，四小素各 \(X=A^{[.14995,.15005]+o(1)}\)。

重估 (1570′) 的**两大素门完整保留的** \(\widehat f\) 绝对包。借用另一臂分析 ellrawleftpairedpeaks (1)–(3) 的实窗积分办法，但这里的两模为真实半素 \(U,D\)，整数频串用 (1569′) 的原进程。固定几何记录和 \(\eta\asymp1\)；其 \(j\)-Poisson 频 \(r\) 满足 \(r\equiv\epsilon Ag/(D\lambda)\pmod{Uv}\)，第 \(T=1,2,4,\ldots\) 个尾环只在
\[
 |r+Agv\eta z_F/(D S^2)|\ll T Uv/J,\quad
 w=\lambda r\equiv\epsilon Ag/D\pmod U,\quad
 |w|\lesssim (U S^2/J)(T+\Lambda Z),\quad
 \Lambda=AgJ/(UDS^2)>0,\quad 1+|z_F|\asymp Z                                 \tag{1616′}
\]
有贡献，带任意快降 \(T^{-C}\)；实钟取反号不改此实长度。实际 \(w\ne0,\ Dw-\epsilon Ag\ne0\)，由 \(U,D>1\) 且在 \(Ag\) 上单位。每个 \(w\) 通过 \(\lambda\mid w,\ v\mid(Dw-\epsilon Ag)/U\) 只软多原像，且每一原像在该 \(Z\) 档的实际长度 \(\ll\min(Z,T/\Lambda)\)。初档也取 \(Z=1\)。同一 (1533′) 真径核 \(|W|\lesssim Z^{-1}\)（\(\eta\) 的积分有界），所以总票是
\[
 J\,[1+(S^2/J)(T+\Lambda Z)]\min(1,T/(\Lambda Z))\ll J+T S^2.
\]
只软多径档、迅降频尾，故每个原记录的一范至多 \(S^2 A^{o(1)}\)，无须先取 \(A^\mu\) 的最坏位移。(1569′) 保两门的 \(n=n_0+pp'k_0\) 就是 (1616′) 的同一整 \(j\)-Poisson 串，实频移若差一个整数就整体重排；可对其中任何 \(n\) 乘模长 \(\le1\) 的真除数权。定共同行的另一票用 (1571′),(1572′) 的 \(\lesssim M G'\)：两个非零载体读两大素后才读原非零半素差的除数。不对任意逐 \(k\) 的新调制声称该票。原几何记录数 \(\lesssim M G'/F\)（定原 \(u,g',\ell'\) 后 \(d\) 定，素分解软多）。逐行最大绝对包乘真实一范，得到
\[
                   \mathcal H(\mathcal F')\lesssim (G')^2/F\le F.            \tag{1617′}
\]

### 2. 在同一实频箱成对，而不是对每个射影类取最坏占位

独立除数权按 (1577′) 写成 \(s|g,\ 0<|k|\lesssim sJ,\ h=(g/s)k\)，原列 \(\gamma=(u,d,g,\ell,s,k)\) 的权 \(|a_\gamma|\lesssim 1/s\)；固定真正的 \(\eta,z_F\) 后不看 \(v,\lambda\)，包含原实移相。原无除数权直接用 \(s=1\)。记 \(a\lambda-bv=1,\ \alpha=a/v,\ 0\le a<v\)。指定的素 \(q\asymp Q\) 及其码 \(c=\epsilon Ah/(B/q)\pmod q\) 固定后，余有限行乘子或为 \(e_q(-cb/\lambda)\)，或为 \(e_q(-ca/v)\)，取决于角色，模长至多1。在正平方内补到非单位行时取同一有界延拓。真实孔按 (1602′)：两大素均大过 \(v,\lambda\)，只需对 \(x\mid\lambda,x'\mid v\) 容斥。每个强制素先留为真标签，逐行只软多除数；再把对应行的正能放满，列仍按这些标签分开求和，每列只一次。不会为原两个小素洞的每个补项多付 \(X\)。

设 \(x_\gamma=\epsilon Ah/B\)，\(|x_\gamma|\lesssim S^2\)。不同 \(\alpha\) 的实际间距 \(\gg S^{-2}\)，相同值的 \(\lambda\) 有界重；分离 \(e(\alpha\{x_\gamma\})\) 的有界绝对幂级后，在整 \(\lfloor x_\gamma\rfloor\) 上用一维加性大筛。此处保**各箱实际二能**，不先取箱的最大值：
\[
 \mathcal H(\mathcal F_q)
 \lesssim {Q^2\over M^2}
  \sum_{\substack{\gamma_1,\gamma_2:\ q_1=q_2,\ c_1=c_2\\
                   |x_{\gamma_1}-x_{\gamma_2}|\le1}}
                        (s_1s_2)^{-1}.                                    \tag{1618′}
\]
\(Q^2\) 仅是同一行上把所有 \(q,c\) 组有号并回的 Cauchy 税；右边**仍合全部真实 \(q\)**，不是固定 \(q\) 后忘了乘料。强制小素相同的条件在这份正整数上包中可去。固定实点后才积分共用 \(W^*\)，其总一范软。若 \(c=0\)，该肩的行乘子在单位上本就是1；按相同真 \(q\mid h\) 列条件重做 (1602′)–(1604′) 的正加权占位（丢此列条件只增两正数），即有无标上界 (1604′)。乘 (1617′) 后开方，主项 \(J M/A\) 的一半幂 \(\le-.003570\)，另两项严优。以下在 \(q\nmid h_i\) 分支。

### 3. 两个真实原半素差给 \((q,\ell_1)\) 本原格，不从整零读除数

取两实际有向记录同 \(q,c\)。令 \(y_i\asymp Y=N/Q\) 为**在原半素 \(u_i,d_i\) 中和 \(q\) 配对的另一枚真素**，不按交叉后 \(U,D\) 编造原差。于是
\[
    n_i=B_i/q=y_i(qy_i+e g_i\ell_i),\qquad e\in\{\pm1\}
\]
固定取向可令 \(e\) 共同（亦可对两种 \(\ell\) 各自换号）。真 \(q\nmid \ell_i\) 因原另一半素与 \(q\) 互素。 \(q\nmid g_i y_i\)。实频差与共同局部码一起给整数
\[
 \omega=(h_1n_2-h_2n_1)/q,\qquad
 |\omega|\lesssim \Theta:=M^2/(A Q^2).
 \tag{1619′}
\]
不排 \(\omega=0\)。先给 \(g_i,s_i,k_i,y_i\)，\(q\) **未给**。令 \(a_1=h_1g_2 y_2,\ a_2=h_2 g_1 y_1,\ d_*=(|a_1|,|a_2|),\ C=h_1 y_2^2-h_2 y_1^2\)；两 \(a_i\) 真非零。展开 (1619′) 得 \(a_1\ell_2-a_2\ell_1=e q(\omega-C)\)。这里 \(q\perp d_*\)，故 \(\omega=C(d_*)\) 真至多 \(O(1+\Theta/d_*)\) 个。对每个值，\((q,\ell_1)\) 在
\[
 (a_2/d_*)\ell_1+e((\omega-C)/d_*)q=0\pmod{|a_1|/d_*}
\]
的齐次格；第一系数为单位，格指数正是 \(|a_1|/d_*\)，\((q,\ell_1)=1\) 真本原。正 \(q\lesssim Q,\ |\ell_1|\lesssim L=N/F\) 的过原点矩形，每个有向射线至多一个，任意相邻不同方向切出的三角面积至少半个格指数；所以人口 \(O(1+QL d_*/|a_1|)\)。即使 \(\omega=C\) 或 \(\omega=0\) 或格模为1，此论证均原样成立。 \(\ell_2\) 被原整式唯一确定。然后真正 \(qy_i+e g_i\ell_i\) 非零正整数，其分解为该端其余两素软多。没有借 \(q\) 的素数短进程均匀。

在真 dyad 上 \(|k_i|/s_i\asymp K\lesssim J\)，可小于1；两端的此数可比，因 \(A/M\gg1,\ |x_{\gamma_i}|\gg1\) 且 \(|x_1-x_2|\le1,\ g_i\asymp G\)。给 \(g_i,s_i\)，非零 \(k_i\) 只有 \(O(s_iK)\)，若太短则无解。取输入 \(s_i\le S_0\)。对上段所先给的所有量，真权 \((s_1s_2)^{-1}\) 总量 \(\lesssim G^2K^2Y^2\)，\(|a_1|\asymp G^2 K Y\)。又
\[
 d_*\ge g_1g_2/(s_1s_2),\qquad
 d_*\le g_1g_2(|k_1|y_2,|k_2|y_1).
\]
后一式因两个 \(a_i\) 分别整除 \(g_1g_2 k_i y_{3-i}\)。据前式 \(\sum(s_1s_2d_*)^{-1}\lesssim S_0^2K^2Y^2\)。据后式 \(\sum d_*/(s_1s_2)\lesssim G^4 K^2Y^2\)：固定 \(g_i,s_i\)，先合两非零整积 \(|k_1|y_2, |k_2|y_1\)，各值除数软重且上端 \(O(s_iKY)\)。两段 gcd 求和 \(\lesssim (s_1KY)(s_2KY)\) 是按真实正倍数之和，不计虚 \(+1\)。每 \(g_i\) 的 \(s_i\) 只有软多。

把 \((1+\Theta/d_*)(1+Q Ld_*/|a_1|)\) 四项按这些实际总量逐项合，在 (1618′) 的同一规范中得
\[
 \mathcal H(\mathcal F_{q,\,c\ne0,\,s\le S_0})
 \lesssim (GJ)^2/N^2
    +S_0^2 J^2 M/(A Q^2)
    +G^2JQ^2/(F N^2)
    +J M/(AF).                                                          \tag{1620′}
\]
最后项来自两几何面积相乘，\(QL\,\Theta/|a_1|\) 中 \(d_*\) 必须完全消掉；不是独立随机码的平均。

### 4. 同一个素码保住真正 \(s\) 分母，填满所有 Möbius 页

对 \(s>S_0\) 的源重做 (1602′),(1606′) 的扇形证明，用 \(d_\gamma=1/(s w_h),\ w_h=(|h|,B)\)。源能 \(\sum |a_\gamma|^2/d_\gamma\lesssim M J\)：\(g\perp B\)，在 \(0<|k|\ll sJ\) 的 \(\sum(k,B)/s\lesssim J\tau(B)\) 只用非零倍数，每给原四素后 \(g|u-d\ne0\)。给定 \(q,c\) 的 \((n,h)\) 满足 \(\epsilon Ah=c n(q)\)，指数 \(q\)，在同一个整频箱过原点扇形的面积 \(\ll M^2/(Aq)\)。本原点如上计；不本原时共同因子至多一枚真小素 \(x_0\perp q\)，因 \(|h|\ll FJ<P_{\min},X_{\min}^2\)。除其后格指标不变，\(1/w_h\le1/x_0\) 合所有候选仅软重。给 \(n,h,q\) 后 \(B=nq\)、有向四素和实际非零原半素差都已定至软重，\(g,s\) 只有真除数软重，所以这里的 \(1/s\le1/S_0\) **须保在箱人口中**，与先前源能各有各自权。四小素孔的原处理仍在。合真实各组得
\[
 \mathcal H(\mathcal F_{q,\,s>S_0})
 \lesssim J(Q^2+M^2/A)/(M S_0).                                       \tag{1621′}
\]
不以大小 \(s\) 切未经正化的对臂，也不声称丢其余频后原 \(j\)-Poisson 仍原封可用。

对大 \(q\) 取 \(S_0=F\)，真 \(s|g,\ g\le F\)（常数肩可取 \(O(F)\)）。(1620′) 首三项乘 \(F\) 均优于 \(A^{-.007140}\)，末项乘 \(F\) 恰 \(JM/A\lesssim A^{-.007140}\)。小 \(q\) 的 \(s=1\) 也如此。小 \(q\) 对一般 \(s|g\) 取 \(S_0=A^{.042400}\)；(1620′) 第二项最大 \(.084800+.345320+.820200-1-.299900=-.049580\)，(1621′) 较大项 \(.172660+.820200-1-.042400=-.049540\)。各自乘 \(\le A^{.047760}\) 后开根分别 \(-.000910,-.000890\)；(1620′) 其余三项仍严格够用。退化 \(c=0\) 须用 §2 的整无标上包。三支在同一个真实臂范三角合回即 (1615′)。

写 \(\mathcal F_{\ge2}=\mathcal F-\sum_{\rm four\ roles}\mathcal F_q+3\mathcal F_0\)，则
\[
 \mathcal B(\mathcal F,\mathcal F')
   =\mathcal B(\mathcal F_{\ge2},\mathcal F'_{\ge2})
                  +O(A^{-.00088+o(1)}).                                \tag{1622′}
\]
确所有被减臂与未截真端之交由上文；两比较臂的交用自己的 (1604′),(1620′),(1621′) 正范，均 \(\lesssim F\)，其中作为被减端的那个范与 \(F\) 的积已严格为负幂。单记录内 \(\prod L_\rho-\sum L_\rho+3=\sum_{|I|\ge2}\prod_{\rho\in I}(L_\rho-1)\) 是原四相因子的逐点恒等，**不是**逐素概率均值或断言真最高 Salié 项已付。保两处或更多有限相之全部稠密有号交仍在；不继承先前事后剪了 \(v,\lambda\) 或两整数频的任意双端图。
