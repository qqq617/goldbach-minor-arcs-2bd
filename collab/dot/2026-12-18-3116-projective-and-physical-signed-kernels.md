# 31.16 的原行列式与共享外素；第一盒三处真加性有号核

固定上游 [Codex #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，续 [02:04 双典型与内素波](2026-12-18-3116-double-typical-and-inner-wave.md)。每节保自己的原权、实际色窗和合法投影次序。

- **二素 31.16。** 不抽样时，右两真钟挂真实局部谱并同左有序投影后留下 Jacobi 有号核；右完整响应又可回原整数行列式。在一次真实系数 Cauchy 后的射影正母内，任一共享外素的整族含真交均已付，剩四枚全异外素；在独立原本原版本的精确换长中，可付款给大部分除数型，其裸负对偶与两个单小素修正可进一步在未截乘性角的完整物理版本合入同一真整数载体。稀载体和极低 Mellin 频率过线；完整原有号组合中任何一地为主的全谱也过线，尚余四地全非主的普通宽频。
- **三素 31.16。** 整个短 ℓ 窗可沿一条真实仿射线抽样，原顶弧也保同一取样；进一步匹配实际整乘积，把三个内分母同时移出，得到带真外补偿的非奇异双线性核。完整输出的交叉矩有节省，但真实第二短包仍缺净抵消。
- **第一盒。** 在同一新正幅付人工 p 槽、真实加性零行和常值，再作三处全加性去均值；内素素数 (s) 保留真实倒数相位。所有高响应边及双 w 同位受控；两种真整数比可各自付，合 p 后可进一步放宽 k 比，还可去掉真实双长中共同模 p 比具有短代表的整族。另有同一真三波的两层抽样归约，将内素倒数移到外部素数门；稠密普通、有号且低响应的部分仍开。

冻结引理未证，未声称作过整体 Lean 形式化。

## 二素：原未抽两钟的真实 Jacobi 母核

### 未抽匹配的真两钟：右端两份真正乘积的 21/5 阶、全单位四范传输与三角色普通的有号 Jacobi 母核

这里不从 \(c\) 倍匹配表选子集。从 nativeaddgeom 的同一**未抽**完整正行比较起步：\(c=ur,\ C=NS,\ d=u-g\ell>0,\ Y_i=Ag/d(c)\) 单位；也可保持原 \(d\) 素。两端真有界素列及非零整数频，物理目标 \(\mathcal R=C^2 S\)。源 \(\mu_c=\sum_i w_i\mathbf1_{Y_i}\) 每 c 至多软 \(N\) 行；\(g/d\) 由完整 c 单射（重复槽先分），所以 \(\sum_c\|\mu_c\|_2^2\lesssim CN\)，物理变换全零轴以外皆按真单位。加性 \(G_c(\omega)\)、乘性 \(Q_c(\gamma)\)、左端两向阈值见 addfourierbridge。右端本稿能保若干**同时**普通的实际响应；最后宽 Jacobi 和仍未估。

#### 1. 从原完整单钟出发，先保同一 \(c,\chi\) 再量真正的乘积

原非零真钟取
\[
 U_c(y)=\sum_{s,j}b_s a_j e_c(yj\bar s),\qquad
 D_c(\chi)=\left(\sum_s b_s\bar\chi(s)\right)
           \left(\sum_{j\ne0} a_j\chi(j)\right),\quad
 \tau_c(\xi)=\sum_{z(c)^*}\xi(z)e_c(z).
\]
保 \(s\sim S\) 真素和原色、\(r\ne s\)，可由固定不交色实现；\(\beta_s\) 是原共同有界列、不可逐真实 c 重挑。两份真 Schwartz \(\psi_s(j/H)\) 可在 \(j/H\) 的单位紧段光滑分割、Fourier 反演，继而 \(b_s=b_s(\theta)\) 与一份共同平滑 \(a_j=a_\theta(j)\) 分离，有统一可积外包络。其它 \(s/S\) 帽同法或直接入 \(b_s\)。先固定模式，\(H A^\tau\ll u,r,s,t\) 的软尾可任意幂舍去，每个真实非零 j 均是 c 单位，且 \(HS A^\tau<c\)。原含整体实模式或两不同帽时，按原正平方 Cauchy/Minkowski，或对下述每一对有序模式积分；本稿无新随机参数，不必为不同模式选择不同一次实验。\(y\) 为单位时有全角色准确展开
\[
 U_c(y)=\varphi(c)^{-1}\sum_{\chi(c)}
              \tau_c(\bar\chi)D_c(\chi)\chi(y).                    \tag{1}
\]
因 \(\sum_{\chi(c)}\tau_c(\bar\chi)\chi(z)/\varphi(c)=e_c(z)\) 只在 \(z\) 单位使用；在本原时 \(|\tau_c(\bar\chi)|=\sqrt c\)，含真实两素 CRT 单位。

固定每 c，完整乘法 Parseval 有 \(\sum_\chi |D_c(\chi)|^2/\varphi(c)\lesssim SH\)：\(j/s=k/t(c)\) 时 \(jt=ks\) 为**真整等**，两不同素 \(s,t>|j|,|k|\) 且两频非零时不可能；相同则 \(j=k\)。这也允许实际不同时间帽在各自同一张表内取范。更有
\[
 \sum_{u,r}\ \sum_{\chi(c)\ {\rm primitive}} |D_c(\chi)|^{21/5}
                         \lesssim C^2 (SH)^{21/10}.                 \tag{2}
\]
对第一因子三份 s 乘积，在正六范扩大到经典本原乘法大筛，\(\sum_{c,\chi}|\sum b_s\bar\chi(s)|^6\lesssim (C^2+S^3)S^3\)。固定实际非零 s 乘积只有三除数级真原像，且有色真素只在正范放宽外模母集，真实 \(s\) 权可留原表。另一因子的七份非零有号 j 乘积同理，\(\sum_{c,\chi}|\sum a_j\chi(j)|^{14}\lesssim(C^2+H^7)H^7\)；正负可分，真 \(j=0\) 从未加回。两式仅对**全本原** \(\chi(c)\)；同一 c 的有序外真标签若重复至多除数重。16 角点 \(3\sigma-2(\nu+\sigma)\le-.217014,\ 7h-2(\nu+\sigma)\le-.026714\)，软截后两长积皆 \(<C^2\)。在实际 \((c,\chi)\) 的同一正表用 Hölder 指数 \(10/7,\ 10/3\) 即 (2)；没有将两个频响应视为概率独立。

#### 2. 真实源和两只原钟共同选好水平；高、低、诱导直接在完整物理单位四范支付

对一份有序两钟 \(D,D'\)，事前去掉下述真水平 c（先在原完整正比较去）：任一只 (2) 的实际逐 c 谱矩超过 \(c(SH)^{21/10}A^{.002}\)。若也需逐 c 关注左 \(Q\) 四矩，可同时去其 \(\sum_\gamma|Q_c|^4>cN^2 A^{.002}\) 的全部层；由 truegeometry_fourth 同有 \(\lesssim C A^{-.002+o(1)}\) 个。本稿后续主证甚至只须 Q 四矩合 c，故该可选正常门不担负额外独立省量。所有坏层总数由 Markov 及真 \(c\asymp C\) 为上述同阶。每个坏 c 的原完整幅 \(\left|\sum_y\mu_c U_c\overline{U'_c}\right|\lesssim N S^2\)：实际每个 \(Y_i\ne0\)，原短 j 钟 Poisson（准确扣零）给 \(\sum_s|K_i(s)|\lesssim S\)，依靠 \(s n=Y_i+hc\ne0\) 的真实整数除数而不依 \(A\) 处于平均意义。故整个坏层仅 \(\mathcal R A^{-.002+o(1)}\)。它在下面更换有号谱**前**就取走；好层的 \(\sum_c\|\cdot\|^2\) 及全单位正矩都可用完整层上界，不对已相减的有号量作层单调。

若 \(E\) 为任何固定 c 内的本原字符族，\(U_E\) 取 (1) 相应和。记 \(n_E=\#E,\ e_E=\sum_{\chi\in E}|D_c(\chi)|^2/(cSH)\)。单位群正交、无归一卷积 Young \(\|d*d\|_2\le\|d\|_{4/3}^2\)，给的是**未归一物理和**
\[
 \sum_{y(c)^*}|U_E(y)|^4
    \lesssim c^{-1}\left(\sum_{\chi\in E}|D_c(\chi)|^{4/3}\right)^3
    \ \le\ c^{-1}n_E\left(\sum_{\chi\in E}|D_c(\chi)|^2\right)^2.
                                                                    \tag{3}
\]
可令 \(d_\chi=\tau_c(\bar\chi)D_c(\chi)/\sqrt c\)，使 \(|d_\chi|=|D_c(\chi)|\)；精确首系数 \(c^2/\varphi(c)^3\asymp c^{-1}\)。最后式相对 \(c(SH)^2\) 为 \(n_E e_E^2\)，不是 \( (n_E/c)e_E^2\)。

* 高谱 \(E_+:|D|\ge\sqrt{SH}\,A^{.074}\)。好 \(c\) 上按 (2) 的实际逐层门，\(n_E/c\lesssim A^{.002-(21/5).074},\ e_E\lesssim A^{.002-(11/5).074}\)。故 (3) 相对 \(c(SH)^2\) 的上指数至多 \(\nu+\sigma+.006-(43/5).074\le-.021560\)。
* 低谱 \(E_-:|D|\le\sqrt{SH}\,A^{-.157}\)。这里无需高矩：\(n_E\le c,\ e_E\le A^{-.314}\)。相对四范（四次方）指数 \(\nu+\sigma-4(.157)\le-.019160\)。高低都在**原 D** 上决定，不在真双钟截后重测阈值。
* 真非本原：固定物理单位 \(y\)，(1) 的 u 当地主角是把 \(e_u((yj/s)\bar r)\) 替换为实际 \(-1/(u-1)\)，r 处同理。两者取并要扣一次双主真乘积。原 \(j,s,y\) 单位，故全并逐点 \(\ll SH/N\)，不把非本原 Gauss 当 \(\sqrt c\) 后再取最坏。其单位全四次和相对 \(c(SH)^2\) 为 \(\lesssim(SH/N^2)^2\le A^{-.093792+o(1)}\)。

合成总区分时，取所有好水平上 \(U_{\circ,c}\) 的谱为全本原、且
\(\sqrt{SH}\,A^{-.157}<|D_c(\chi)|<\sqrt{SH}\,A^{.074}\)。由 (3) 及三组补偿，无须先声称局部省量可相乘。原完整 \(U_c\) 的全单位四矩由 #573(1) 的 \(m=2\)，\(\sum_{u,r,y^*}|U_c(y)|^4\lesssim C^2(SH)^2\) （\(S^3H\ll C^2\)，保真实色和系数不依 c 一致）。因此两只截后钟也有**同一完整**四次上界；高、低、诱导各自另有以上额外负幂。不在单个 \(c\) 声称 #573 的合层分布，亦不用任何 U 的本原投影后旧逐行峰。

对任何固定的单位支物理 \(v_c\)，\(\sum_{c\ {\rm good}}\|v_c\|_2^2\lesssim CN\)，若一端是上三补之一、另一端是原钟或已保普通部，完整 Cauchy/Hölder 给
\[
 \frac{|\sum_{c,y^*} v_c(y)\,U_{E,c}(y)\overline{U'_{\circ,c}(y)}|}
          {\mathcal R}
 \lesssim (H/\sqrt S)\!
 \left(\frac{\sum_{c,y^*}|U_{E,c}|^4}{C^2(SH)^2}\right)^{1/4}.    \tag{4}
\]
用每一角自己的指数而非不同角负数相加；高、低、诱导三真幅指数分别 \(\le-.002023,-.001423,-.020091\)。由此可**先在 μ 的完整原幅更换两右钟**，交由实际两份已界全四范处理；也可在已证的单位左投影里按 (4) 重付。这里的传输是未抽物理表，绝不把 (2)、(3) 用到两整数 X,Y 选择过的匹配素表。

#### 3. 在同两只普通钟的同一物理和中应用左有序投影

取 addfourierbridge 的 \(A_0,M_0\)，其阈值分别由原加性 \(G_c\) 和原乘性 \(Q_c\) 事前选，\(A_0\) 保留 \(A^{.1335}<|G|< A^{.1420}\)，\(M_0\) 保留本原、\(A^{.1335}<|Q|<A^{.1420}\)（亦可单独先选少量欲排的合层谱，仍须旧的实际正二能量界）。物理 \( {\sf U}=1_{(y,c)=1}\)，\(\mu_*=M_0{\sf U}A_0\mu\)。先付好层上的 \(v_1={\sf U}A_{\rm bad}\mu,\ v_2=M_{\rm bad}\mu,\ v_3=M_{\rm bad}{\sf U}A_{\rm bad}\mu\)。确有 \(\mu-\mu_*=v_1+v_2-v_3\)，第三项只凭原正单位空间收缩，不交换两种 Fourier 投影。对任何这份 v，因两个**截后的**真钟已有上节全单位第四矩，其带号贡献平方仍至多 \(\mathcal R^2 H^2 C^{-2}\sum_c\|v_c\|_2^2\)。故左三项依 addfourierbridge (1)–(3) 原真实预算照付；最坏平方 \(-.001564\)（幅 \(-.000782\)）。两端相同或不同共同实模式都可用，普通右谱的选区可合该实际钟的全部复权，不能在单个 (s,j) 上拆成独立随机事件。

这里要回到原如有 \(s=t\) 的完整两钟，不从任意已剥对角的有号扩表起步。完整谱变换本来包含 \(s=t\)；若所需的正比较另只取不同素，该真实同素贡献先从**原全钟**用 \(\sum_s|K_i(s)K'_i(s)|\lesssim SH\) 支付，归一 \(H/S\) 有固定负幂。不同素的目标以整钟新核减已付原对角即可，毋须追索删过个别谱后的同素项。本稿写的是 $\mathcal R$ 尺度的原正平方充分量，而不是最终冻结引理的等价证明。

#### 4. 余下真正的六个当地非主，是 \(\chi,\chi',\gamma=\chi\bar\chi'\)，其中 \(\gamma\) 的本原性来自左门

在好真 \(c\)，置 \(\gamma=\chi\bar\chi'\)。先对完整 \(U_{\circ}\overline{U'_\circ}\) 用 (1)；物理 \(\mu_*\) 在此 \(\gamma\) 的 Fourier 系数，若 \(\gamma\notin M_0\) 为零。否则该系数恰为
\[
     \sum_{y^*}({\sf U}A_0\mu)(y)\gamma(y)
       =\frac{\gamma(-1)\tau_c(\gamma)}{c}
          \sum_{\omega\in A_0,\ (\omega,c)=1}
                          G_c(\omega)\bar\gamma(\omega) .           \tag{5}
\]
非单位 \(\omega\) 的一处非主局部和真为零。令 \(J_c(\alpha,\beta)=\sum_{z(c)}\alpha(z)\beta(1-z)\)，所有角色在非单位延零。由于 \(\bar\chi,\chi',\bar\gamma=\bar\chi\chi'\) 在两素都非主，逐真局部 Gauss–Jacobi 恒等式、CRT 给
\(\tau_c(\bar\chi)\tau_c(\chi')=J_c(\bar\chi,\chi')\tau_c(\bar\gamma)\)。
又 \(\overline{\tau_c(\bar\chi')}=\chi'(-1)\tau_c(\chi')\) 且
\(\tau_c(\gamma)\tau_c(\bar\gamma)=\gamma(-1)c\)。所以 (1) 的两右 Gauss 与 (5) 的左 Gauss、\(\gamma(-1)/c\) **一起**恰为 \(\chi'(-1)J_c(\bar\chi,\chi')\)，无翻置的共轭，\(|J_c|=\sqrt c\) 但不以模长替代。得到同一未抽母的剩核
\[
 \sum_{u,r\ {\rm good}}\frac1{\varphi(c)^2}
   \sum_{\substack{\chi\in{\cal D}_c,\ \chi'\in{\cal D}'_c\\
                    \gamma=\chi\bar\chi'\in M_{0,c}}}
   \chi'(-1)J_c(\bar\chi,\chi')\,D_c(\chi)\overline{D'_c(\chi')}\!
   \sum_{\substack{\omega\in A_{0,c}\\(\omega,c)=1}}
                         G_c(\omega)\bar\gamma(\omega).             \tag{6}
\]
\({\cal D},{\cal D}'\) 是两只**各自真完整** \(s,j\) 乘积的普通谱。原 \(\mu\) 比 (6) 的幅误差可保 \(O(\mathcal R A^{-.0007+o(1)})\)（合常数多项与可积实模式）。这是可直接回未抽原两钟的充分式；\(\varphi(c)^{-2}\) 是原两钟的归一，**没有 c 匹配反密度**。仅 \(\chi,\chi'\) 本原不推出它们之比本原，此处确是由原真左 \(M_0\) 再把 \(\gamma\) 的两个当地都留为非主。内加性 G 在原典型带，乘性门由原 Q 的典型带给，不声称 (5) 自身仍有同一点态支持。普通的 Jacobi–真素–真整数频联合相关没有在 (6) 中被估尽。

## 二素：完整右响应与原宽行列式

### 原普通 Jacobi 合回实际行列式：左、右两个真响应同时只余均方尺度

承 bothordinary 的**未抽**正两钟。\(c=ur,\ C=NS,\ {\cal R}=C^2S\)。先用原完整右钟 \(a(s,j)=b_s a_j,\ a'(t,k)=b'_t a'_k\)，可取两种不同可积分实模式、原 \(0<|j|,|k|\ll H A^\tau\)、原真素 \(s,t\asymp S\)。单位物理源与其加性、乘性变换仍为 \(\mu,G,Q\)。本页算清右两端在同一**真实比角色**的全部相干响应，不将旧 c 倍匹配或截后两端重新解释为未截卷积。

#### 1. 两种完整的有限计算给同一张右表

对每个真两地本原 \(\gamma(c)\)，定义
\[
 {\cal W}_c(\gamma)=\sum_{s,t,j,k} a(s,j)\overline{a'(t,k)}
                   \bar\gamma(st)\gamma(jt-ks).
                                                                    \tag{1}
\]
这是原真系数及有号整数行列式，非一个只由其整绝对值给的包络。等价地，\(x=j/s,\ x'=k/t(c)\) 都是单位，此式按每份原像合 \(\gamma(x-x')\)。\(x-x'\) 在任何一处非单位则 \(\gamma(x-x')=0\)，尤其 \(x=x'\)；两不同原素 \(s\ne t\) 时有 \(0<|jt-ks|\ll SH A^\tau<c\)，但在某一枚外素仍可被整除。\(s=t\) 时也按同一个实际行列式解释。

一方面
\[
 \sum_{y(c)^*}\bar\gamma(y) U_c(y)\overline{U'_c(y)}
     =\tau_c(\bar\gamma){\cal W}_c(\gamma).
\]
因此对单位 \(L^2\) 先用全乘法 Parseval 再正限本原，\(|\tau_c(\bar\gamma)|^2=c\)，以及 #573(1) 的两份**全右表**四矩给
\[
 \sum_c\frac1{\varphi(c)}\sum_{\gamma\ {\rm prim}}|{\cal W}_c(\gamma)|^2
  \ \le\ \sum_c\frac1c\sum_{y(c)^*}|U_c(y)U'_c(y)|^2
  \ \lesssim C (SH)^2.                                             \tag{2}
\]
特别没有把 \(y=0\) 的巨大直流花进来。若只用不同 \(s,t\)，相同 s 的真实乘积 \(y\) 函数逐点 \(\le SH\) 对 \(y\ne0\) 一致，故 (2) 仍可重证；为和 bothordinary 共一套两右谱，下节先用带 \(s=t\) 的原完整钟。

另一方面，(1) 也是三 Gauss 到 Jacobi 后，给定 \(\gamma\) 的整 \(\chi'\) 行精确正交所得：
\[
 \frac1{\varphi(c)}
 \sum_{\rho(c)}\rho(-1)J_c(\overline{\gamma\rho},\rho)\,
               D_c(\gamma\rho)\overline{D'_c(\rho)}
                        = {\cal W}_c(\gamma).
                                                                    \tag{3}
\]
令 \(\rho=\chi'\)。将 Jacobi 写成 \(z(c)^*,(1-z,c)=1\) 上的真有限和，连 \(\rho(-1)\) 在两真右地址 \(x,x'\) 上的 \(\rho\) 乘数是 \(\rho((x/x')(1-1/z))\)。**全部角色**正交迫 \(z=x/(x-x')\)：若 \((x-x',c)>1\)，任一退化地方无单位 z 解；否则解唯一，\(z-1=x'/(x-x')\) 也为单位。剩 \(\gamma(x/z)=\gamma(x-x')\)。此处只要求 \(\gamma\) 两地本原；上式中 \(\rho,\gamma\rho\) 可以局部诱导，Jacobi 求和本身仍定义于实际两个单位，不能因为 (3) 就在两端分别留着 \({\cal D},{\cal D}'\) 而仍称是同一个 W。

#### 2. 真大、小 W 在原 \(\tau Q{\cal W}\) 乘积中直接支付

母的 \(\gamma\) 角（先整右两钟）为
\(\varphi(c)^{-1}\tau_c(\bar\gamma)Q_c(\gamma){\cal W}_c(\gamma)\)。不本原 \(\gamma\) 直接由 nativemellin 的整源低密度物理投影付掉，而不在 (1) 伪用非本原 Gauss。所有真 c、\(\gamma(c)\) 用每层权 \(1/\varphi(c)\)，其总量 \(\lesssim C\)，真 \(\sum |Q|^4/\varphi\lesssim C N^2\)。原 Hölder 两份二能量给相对幅 \(H/\sqrt S\le A^{.003367+o(1)}\)，仍差一个小正幂，不算过线。

若 \(|{\cal W}|\ge SH A^{.010}\)，该族总谱质量由 (2) 为 \(\lesssim C A^{-.020}\)。用 \(Q\) 四矩、W 二矩、该族占位按 \(1/4,1/2,1/4\) 三因子，不需任何额外独立性。若 \(|{\cal W}|\le SH A^{-.006}\)，直接以该上界乘 \(\sum |Q|/\varphi\lesssim C\sqrt N\)。所以两真原段的**绝对系数和**除 \(\mathcal R\) 分别至多
\[
 \frac H{\sqrt S} A^{-.005}\le A^{-.001633+o(1)},\qquad
 \frac H{\sqrt S} A^{-.006}\le A^{-.002633+o(1)}.                 \tag{4}
\]
同一绝对估计容这些 \(\gamma\) 的任一子集，包括原 Q 普通门后的真实交。右母完整和、实帽及每份真权皆进入 W；没有把任何一端 \(D\) 的绝对大值直接与另一端的“典型概率”相乘。

令 \(M_W\) 为保留 \(SH A^{-.006}<|{\cal W}_c(\gamma)|<SH A^{.010}\) 的物理单位群乘法投影，由**原未截全右 W** 事前选；令 \(M_0,A_0,{\sf U}\) 为 bothordinary 中左真实投影。先在好层原全右付 (4) 和原 \(M_{\rm bad}\mu\)；再以 \(M_W M_0{\sf U} A_{\rm bad}\mu\) 的左物理二范不超 \(\|{\sf U}A_{\rm bad}\mu\|_2\)，按两完整右钟 #573 全四矩付款。这样剩
\[
                         v=M_W M_0{\sf U}A_0\mu .                   \tag{5}
\]
乘法投影间可交换，**与加性投影不假交换**。该 v 是实际单位支、\(\sum_c\|v_c\|_2^2\le CN\) 的事前固定测度。因此若要同时用 bothordinary 的两只普通 \({\cal D},{\cal D}'\)，在 (5) 上按该稿 (4) 对 (1) 原两右钟重付高/低/诱导替换，余下仍是其真实 (6)，再加 \(\gamma\in M_W\) 这一由原 W 决定的门。正确表述是该 \(\gamma\) 的**未截** W 属所列典型窗，不是截了 \(\chi,\chi'\) 后再称条件和等于 W。可以不截 D、保 (5) 的原四标签以恢复 (1) 的实际整数内容；这两种写法的改变由上述真实误差承担。也可不取任何左加性门，保 \(\tau Q{\cal W}\) 的原通常一维相关，两个乘性门在真实完整协方差中严格成立。宽普通 \(\tau Q{\cal W}\) 相关仍需新相消。

## 二素：真实射影格与全部共享外素交

### 宽行列式的一个真正四异外模问题：在实际原输入格作一次 Cauchy 后，每一共同外素连同交集都省幂

承 detresponse。这里选择**恢复完整右两钟**，以保真正 \((s,t,j,k)\) 输入，而非把右 \({\cal D},{\cal D}'\) 截后稠密的逆 Mellin 表叫作同一短有理地址。可保原左 Q 普通、右原 W 普通、左加性普通的**有序**源 \(v_c=M_W M_0{\sf U}A_0\mu_c\)，或只取本原投影等较宽版；各方案所用已付项按该稿次序。对任一采用的 v，都是与当前 (s,t,j,k) 无关的固定单位测度，其非零乘性谱仅在 u、r 两处同时本原，
\(\sum_c\|v_c\|_2^2\lesssim CN\)。各 c 的谱族可以依全部实际数据（含原完整 W、G、Q），但作为源一旦选定，不随正在评估的有理方向而换。原 \(\mu\) 的单射给每 c \(\|\mu_c\|_2^2\lesssim N\)，上述逐 c 投影也均为收缩。新上界是一个更强的**空间正平方的充分式**，不把其中外素重合的估计说成原线性和可无代价删某些单项。

#### 1. 真右标签的既约方向与真左本原分量

先记真的两不同内素 \(s,t\)，置
\[
          q=st,\qquad n=jt-ks,\qquad x=(q,n)\in\mathbb Z^2 .
\]
因 \(0<|j|,|k|\lesssim H A^\tau<\min(s,t)/2\)，\((n,q)=1,\ n\ne0,\ q\asymp S^2,\ |n|\lesssim SH A^\tau\)。给 \(q,n\)，有序素对至多两种；模 s 读唯一短有号 \(j\)、模 t 读唯一短有号 \(k\)。故以真复权 \(a_x=\sum_{(s,t,j,k)\mapsto(q,n)}a(s,j)\overline{a'(t,k)}\) 合并，\(\sum_x|a_x|^2\lesssim (SH)^2\)。原若含 \(s=t\) 不可在已投源的表把它无条件当原对角删：也可直接原样编入同一表。该部分 \(j=k\) 的真实零差对全本原 v 的 Fourier 输出为零；\(j\ne k\) 约为 \(x=(s,j-k)\)，仍本原，每方向至多 \(O(H A^\tau)\) 个原有序对，二范平方另 \(\lesssim S H^3\ll (SH)^2\)。这类方向仍在下述同一个扩盒中。所有场合都从原共同色表固定，\(r=s,t\) 可用不交颜色；真 \((q,c)>1\) 的输入本来为零。

以 \(V_c(\gamma)=\sum_{y(c)^*}v_c(y)\gamma(y)\)，定义 \({\cal L}_c=\mathbb P^1(\mathbb F_u)\times\mathbb P^1(\mathbb F_r)\) 的函数，在两处都为有限非零斜率 \(\zeta=n/q(c)\) 时为
\[
  f_c([q,n]_c)=\frac1{\varphi(c)}
            \sum_{\gamma\ {\rm prim}}\tau_c(\bar\gamma)V_c(\gamma)
                                                 \gamma(\zeta),
                                                                    \tag{1}
\]
任一处为零或无穷则 0。它在任一坐标固定另一坐标后均零均值，因为每个当地角色非主，零及无穷都为 0。故是真正 #567/#571 的本原分量，且
\[
 E_c(f_c):=\frac1{J_c}\sum_{\lambda\in{\cal L}_c}|f_c(\lambda)|^2
   =\frac c{J_c}\|v_c\|_2^2,\quad J_c=(u+1)(r+1),\qquad
                     E:=\sum_c E_c(f_c)\lesssim CN .              \tag{2}
\]
(1) 确是 \(\sum_y v_c(y)e_c(y n/q)\) 的真值，非单位 n 的 Gauss 由本原性自动零；q 非单位的表在该坐标补零。V 的典型标号不代表截后 V 的模长仍随原阈值，这里只用固定的原门与 (2)。每份可积模式分开有同样定量，再按原幅积分合回。

#### 2. 只一次实际系数 Cauchy；准确的形变和给固定 p 直线的真实底格

剩余原线性母为 \(\sum_x a_x\sum_c f_c([x]_c)\)。把 \(q>0\) 作为 \(\mathbb Z^2_{\rm prim}/\{\pm1\}\) 中的代表，在扩盒两边取 \(M_1\asymp S^2,\ M_2\asymp S H A^\tau,\ T\asymp\sqrt{M_1M_2}\)。具体
\[
 B={\rm diag}\big(\sqrt{M_2/M_1},\sqrt{M_1/M_2}\big),\quad
 T^2\asymp S^3 H A^\tau,\quad \det B=1 .
\]
原盒每个真实方向都满足 \(|Bx|=O(T)\)。用 [#520 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/520-a-fourier-sign-with-positive-ray-sums.md) 的正 \(P(t)\asymp(1+t)^{-12}\)，得
\[
 |\mathcal M[v]|^2\lesssim (SH)^2\,\mathscr S_T,\qquad
   \mathscr S_T=\sum_{x\in\mathcal U}P(|Bx|/T)
                                   \left|\sum_{u,r}f_{ur}([x]_{ur})\right|^2 .
                                                                    \tag{3}
\]
(3) 是带号母上一次实际 Cauchy 后的比较，不换两个真实 s,t 为随意权，不声称所有新增方向也有实际 \((q,n)\) 标签。干净预算 \(\mathfrak C:=\mathcal R^2/(SH)^2=C^4/H^2\)。直接 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 给 \((T^2+C^2)E/\mathfrak C\lesssim H^3/N^2+H^2/S\)，后者最坏仍 \(+.006734\)，**不**是本稿过线的项。

对一固定真正外素 p（u 或 r），对该坐标的每条线 \(\lambda\in\mathbb P^1(\mathbb F_p)\) 取一行列式 p 的整数矩阵 \(L_\lambda\)。有限斜率 z 可用 \(\bigl(\begin{smallmatrix}1&0\\ z&p\end{smallmatrix}\bigr)\)，无穷远可用 \({\rm diag}(p,1)\)；它们生成包括模 p 全零向量的相应整格，格指数 p。原本原 \(x\) 在该线则唯一写作 \(x=L_\lambda x'\)，新 \(x'\) 仍整数本原（公因子会传回两个原坐标）。改变真实椭圆的公式是**恒等式**
\[
              \frac{|Bx|}{T}
         =\frac{|B_\lambda x'|}{T/\sqrt p},\qquad
                   B_\lambda=B L_\lambda/\sqrt p\in{\rm SL}_2(\mathbb R).
\]
未声称拉回后是欧氏半径 \(T/\sqrt p\) 的圆。若用逐次极小量 \(\lambda_1,\lambda_2\) 描述 \(B L_\lambda\mathbb Z^2\)，其积 \(\asymp p\)，单个最小量可能特别短；归一格的两量是 \(\lambda_i/\sqrt p\)，畸变全保在 \(B_\lambda\) 中。本论证不靠 \(\lambda_i\asymp\sqrt p\) 或仅凭面积替换外半径；使用的是 [#567 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md) 对**任意 SL₂(R) 形变**的真素层大筛。若另需同 c 对角，可由该稿 (1) 的同行列式方向间距直接给出，不假格近方。

对每个 \(c=pv,\ v\) 为另一真素，\(L_\lambda\bmod v\) 可逆，故置换真实 \({\cal L}_v\)。以 \(g_{v,\lambda}([x']_v):=f_{pv}(\lambda,[L_\lambda x']_v)\) 表冻结坐标后再拉回。原位的有限单位/无穷/零门仍在该置换后的确切位置；它在 v 的均值为零，不要求换基后非单位门仍是同一个仿射坐标。只有在非负的 \(|\sum_vg_{v,\lambda}|^2\) 内才把 \(x'\) 扩到所有原始方向（含 \(L_\lambda x'\) 在 p 变零等原来不存在的情况），并保持冻结 p 值。素模大小 \(O(C/p)\)，半径和形变如上；所得每 \(\lambda\) 上界 \(\lesssim (T^2/p+C^2/p^2)\sum_v E_v(g_{v,\lambda})\)。真 \(\sum_\lambda E_v(g_{v,\lambda})=(p+1)E_{pv}(f_{pv})\)，所以
\[
 \sum_xP_T(x)\left|\sum_{c:\,p\mid c} f_c([x]_c)\right|^2
    \lesssim (1+1/p)\,(T^2+C^2/p)\sum_{c:\,p\mid c}E_c(f_c).
                                                                    \tag{4}
\]
这是 [#569 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/569-conditioning-on-common-projective-lines.md) 在这份真实形变下的实例，条件大筛未用外素独立、也未损任一连续极小量的比。不同倍区间以常数次拆分；真 u,r 量级分开，若有重复标签先聚合同 c 的 f 或分常数多次。

#### 3. 真实共享外素的整交及其有号补；不是把空间正量直接视为线性主项

在 (3) 的**同一** \((x,P_T)\) 求和中，把共享至少一枚真外素的有号展开写为
\[
 \sum_u\Big|\sum_r f_{ur}\Big|^2+
 \sum_r\Big|\sum_u f_{ur}\Big|^2-\sum_{u,r}|f_{ur}|^2 .
\]
因两尺度真不重，共两个素 iff 同一个 c，故最后项恰扣一次原对角。前两份各以 (4) 付；最后一份亦须独立付，不能将负号当绝对有利。由 #567 (2) 的单模真实方向数 \(\sum_xP_T |f_c|^2\ll J_c(1+T^2/c)E_c\lesssim (C+T^2)E_c\)，亦可固定双坐标按 #569 (2)。\(T^2\gg C\)。所以整个共享族的**有号绝对值**在 (3) 的平方预算中相对不超
\[
 \frac{(T^2+C^2/N)E}{\mathfrak C}
       \lesssim \frac{H^3}{N^2}+\frac{H^2}{NS}
       \le A^{-.040182+o(1)} .                                     \tag{5}
\]
两真 16 角分别 \(-.040182,-.268564\)，没有把同一真实几何误差乘两遍。因而足够对同一个 \(P_T,B\)、同一族真 \(f_c\) 证明
\[
  \sum_{x\in\mathcal U}P_T(x)
    \sum_{\substack{u\ne u',\,r\ne r'}} f_{ur}([x]_{ur})\,
                      \overline{f_{u'r'}([x]_{u'r'})}
                    \ll \mathfrak C A^{-\delta}.                    \tag{6}
\]
不要求逐 x 的绝对和成立。这里只降成四个外素全异的有号空间二矩；(6) 若成立，回原线性和开平方一次。原 \((q,n)\) 真实整数表及其 \(\ge0\) 的 Cauchy 正母与右端个体谱 \({\cal D}\) 的普通 Jacobi 写法可分别使用，但不能在 (3) 散图处分给并未重建成点地址的截后 D。

## 二素：真实四全异外模的有号换长

### 全异真实外模的有号换长：只剩负号裸对偶和两个原侧单小素层

沿 detprojective 的真两钟线性母 \(\mathcal M\)、\(c=ur\asymp C=NS,\ T^2\asymp S^3H,\ B\in{\rm SL}_2\)、平方预算 \(\mathfrak C=C^4/H^2\)。软截 \(A^\tau\) 与除数、可积模式的成本均计入 \(A^{o(1)}\)。本页特选**未切其他谱的原完整物理源** \(\mu_c\)，只按 nativemellin (1)–(3) 在原线性母去其局部主角色（该投影的维数只 \(O(u+r)\)，另见 detresponse §2）。两右时钟仍全长，各列颜色及单位孔如原；本页不对 \(M_WM_0{\sf U}A_0\mu_c\) 声称下述第四矩。

#### 1. 源的真实四次矩可在小半径用一次，但不能一般化到任意选角

实际两处都为有限单位斜率 \(z\) 时取
\[
 f_c(z)=(I-\mathbb E_{u^*})(I-\mathbb E_{r^*})G_c(z),
 \qquad G_c(z)=\sum_y\mu_c(y)e_c(yz).
\]
\(\mathbb E_{p^*}\) 对有限斜率的单位坐标平均，任一处为零或无穷则置 \(f_c=0\)。这是 detprojective (1) 仅留本原后的原函数：按单位角色展开 \(G_c|_{(\mathbb Z/c)^*}\) 即可，或用各真 Gauss。两个局部平均分别是四范收缩，中心化至多损 2，且与其他坐标的中心化可交换。因此由 addfourierbridge (1) 及原单位源真二范，
\[
 \sum_c\sum_{\lambda\in{\cal L}_c}|f_c(\lambda)|^4\lesssim C^2N^2,
 \qquad \sum_c E_c(f_c)\le E_*=O(CN).                              \tag{1}
\]
特指原所有有限斜率的第四矩；事前任意乘性谱子集并不必在四范收缩。按水平乘有界复数（可随全部数据固定）仍满足 (1)。

令 \(P_R(x)=P(|Bx|/R)\) 为 pinned #520 (2) 的正权。对任何 \(R>0\)、任何 \(|b_c|\le1\)，
\[
 \sum_{\mathcal U}P_R\left|\sum_cb_c f_c([x]_c)\right|^2
 \lesssim C^2 E_*\ \min\!\left(1+R^2/C^2,\
         \sqrt{\frac{1+R^2}{C}\left(1+\frac{R^2}{C}\right)}\right).
                                                                        \tag{2}
\]
第一界是 pinned #570 (1) 或 #571 (2)，至多软损。第二界不使用任意子谱大筛：按真正 \(O(C)\) 个外水平 Cauchy，再以 \(o_{c,\lambda}=\sum_{[x]_c=\lambda}P_R(x)\) 在 \((c,\lambda)\) 求 Cauchy。原本原方向的行列式间距 #567 (1)（对 \(c\) 及 1 两用，按 dyadic 尾合）给 \(\max_\lambda o_{c,\lambda}\lesssim1+R^2/C,\ \sum_\lambda o_{c,\lambda}\lesssim1+R^2\)，一致于任意形变 \(B\)；故右侧未归一至多 \(C\cdot C N\sqrt{C(1+R^2)(1+R^2/C)}\)。这里 \(E_*\) 表示指定统一上包 \(CN\)，不是宣称对任意很小的实际 E 还有同样强的相对界。

对两份可异的模水平有界调制 \(b_c,b'_{c'}\)，要估 \(\sum_xP_R|\sum_{u\ne u',r\ne r'} b_cf_c\,\overline{b'_{c'}f_{c'}}|\)。先写全外双和，再扣同 u、同 r 并补同 c。全项用两份 (2) 交叉 Cauchy；同 u、同 r 分别按真实固定坐标 Cauchy 与 detprojective (4)/#569 (2)（可在最外 \(x,p\) 取正范），同 c 用 #567 (2)，合额外
\[
              \lesssim (R^2+C^2/N)E_* .                              \tag{3}
\]
这一步可在合确切四异表后对每 \(x\) 取模；不是取单 \((c,c')\) 模后套大筛。(2),(3) 对任意各自的调制一致。

#### 2. 真四异的精确负换长及指定素型的有号统一账

令 \({\cal A}_R=\sum_{x}\sum_{u\ne u',r\ne r'} P_R(x)f_c([x]_c)\overline{f_{c'}([x]_{c'})}\)，所有和均真实外素。对每对 \(m=cc'\) 平方自由、有四枚不同外素；\(f_c\bar f_{c'}\) 是模 \(m\) 逐坐标零均（整个外素相同的项不满足此理由）。对照 pinned [#567 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md)：\(\sum_{e\mid m}\mu(e)\sum_xP_{T/e}f_c\bar f_{c'}=-(T^2/m)\sum_{e\mid m}\mu(e)\sum_xP_{m/(Te)}f_c\bar f_{c'}\)。两端用同一真实形变 B，所有 \(x\in{\cal U}\)，含无穷远方向；未把实际每对 \(m/T\) 擅换成常数。

实际每一个 \(e\mid m\) 分别由 \((u,r,u',r')\) 的**四位置子集**唯一指定。故固定一素型，按其原量级记 \(E_0=N^i S^j\ (i,j=0,1,2)\)，\(e/E_0\asymp1\)，这不是另行对许多自由除数求和。对偶记 \(D=C^2/T,\ m/C^2\asymp1\)。用 (2),(3) 时，原侧以共同 \(R=T/E_0\)，对偶以 \(R=D/E_0\) 并**仅一次**提出 \(T^2/C^2\)。以下是分离的细节：原侧 \(P_{T/e}/P_R=P(z e^w)/P(z)\)，\(z=|Bx|/R,\ w=\log(e/E_0)\)。对偶侧取 \(w=\log(e/E_0)-\log(m/C^2)\)，并保原幅 \(C^2/m\)（自身为两个有界水平因子）。固定紧支 \(\chi(w)=1\) 于实际区间；#520 (2) 的对数导数界给
\(\left|\widehat{\chi(w)P(ze^w)/P(z)}(\xi)\right|\ll(1+|\xi|)^{-2}\)，一致于 \(z\ge0\)。因 w 是一左一右水平函数之和（每一指定位置是否出现已固定），每个 \(\xi\) 的相位可拆作 \(b_c\overline{b'_{c'}}\)，实频系数仍可依 x；先合真正所有同一调制的外对，再按每 x 取模用 (2),(3) 即可。这保有真实素型、原复表、交集与 \(m\) 的尺度；不按每个 q 对先取绝对值。

* **对偶所有 \(e>1\)**：\(D/E_0\ll C\)，因 \(C/T\ll N\)（即 \(S H\gg1\)）。(2) 第一项及 (3) 给总量 \(\lesssim (T^2/C^2)\, C^2 E_*\)。除 \(\mathfrak C\) 恰为 \(H^3/N^2\le A^{-.040182+o(1)}\)。
* **原侧一切含 \(r\) 或 \(r'\)，及 \(e\) 至少有二素**：\(E_0\ge S\)（两小素 \(N^2>S\)），故 \(R^2\lesssim T^2/S^2=S H,\ R^2/C\lesssim H/N\ll1\)，且 \(SH\gg1\)。由 (2) 第二项及 (3)，在 \(\mathfrak C\) 的比例为
\[
   \lesssim \frac{H^2}{S}\sqrt{\frac HN}+
       \frac{(T^2/S^2+C^2/N)E_*}{\mathfrak C}
       \le A^{-.045845+o(1)} .                                      \tag{4}
\]
十六共角第一项最坏 \(-.045846\)；上式 \(R^2\ll1\) 的情形也由同一上包，不需假所有素型都有大量方向。两组 (2),(3) 可使用更强小半径，但不必叠加两种省量。

因此设 \({\cal P}_{u,T}\) 及 \({\cal P}_{u',T}\) 分别是同上四异有号双和仅将 \(P_T(x)\) 换成 \(P_{T/u}(x)\)、\(P_{T/u'}(x)\)；裸对偶定义 \({\cal D}_{T}=\sum_{x,c\perp c'}(T^2/(cc'))P_{cc'/T}(x)f_c([x]_c)\overline{f_{c'}([x]_{c'})}\)。有
\[
              {\cal A}_{T}
         ={\cal P}_{u,T}+{\cal P}_{u',T}-{\cal D}_T
                   +O(\mathfrak C A^{-.039+o(1)}).                 \tag{5}
\]
两个原侧加号源于单素 \(\mu(p)=-1\) 移项；对偶负号来自二维实 Fourier 的真实反本征权，不是正绝对值估计。存留的 \(T^2/(cc')\) 可显式看见。加上 detprojective (5) 已核共享族也在 (5) 误差以内。单小素原侧 \(R^2/C\asymp S^2H/N^3\) 在 16 角的对数范围 \([-.009172,+.011368]\)，所以不能按含大素的 (4) 整块支付。裸对偶只在四异上，若改成整个正平方，必须对新增的 **对偶尺度** 的真实共有素或同 c 另行补还；大半径的 \(D^2\) 体积乘回 \(T^2/C^2\) 正好 \(C^2\)，不能引用原半径的 (3) 已省结论来抹掉它。本页得到有号比较与上述真子层的负幂，未宣称 (5) 所剩三项（或其组合）已过线。

## 二素：三份残项的完整整数载体与 Mellin 双零

### 不截乘性角的原几何与三份裸残核的同一真整数载体：剩下是有号的短除数对称破缺

重做 detprojective / detpoisson 的真两素 \(c=ur\asymp C=NS\) 比较。本稿取 nativeaddgeom §1 原非负行上包处的实际有限测度
\(\mu_c(y)=\sum_{g,\ell,d:\ y=Ag/d(c)}w_{c,g,\ell,d}\)，可令 \(0\le w\lesssim1\)。若另用实际有界复行权，则下述等式相同，只在计数改用同一绝对包。原 \(\mu\) 与两右钟帽、原真素色、\(g\ell=u-d,\ g\le O(F),\ \ell\asymp P,\ d\asymp N\) 对应；整个比较正处可按前稿先把 d 扩成光滑整数，但以下不需对真实行权作实分离。仍以 \({\cal R}=C^2S,\ \mathfrak C=C^4/H^2\) 作线性和与空间平方标尺。这里不先切 W,Q,G 或右 D,D′，没有 \(c\) 倍仿射匹配。

#### 1. 完整加性输入已在两个射影处本原，不必先删单位主角色

给 \(x=(q,n)\) 直接定义
\[
 F_c([x]_c)=\begin{cases}
 G_c(n/q)=\sum_y\mu_c(y)e_c(yn/q),&(q,c)=1,\\
 0,&\text{任一坐标在无穷远。}
 \end{cases}                                                        \tag{1}
\]
在向全部整数向量延拓时，若某处向量两坐标都为零，则亦置 0。**有限斜率 0 不删除**，完整方向 \([1,0]\) 可给 \(G_c(0)\asymp N\)。固定另一有限坐标后，任一位 \(p=u,r\) 各实际 \(y_p\ne0\) 使 \(\sum_{\zeta\in\mathbb F_p} e_p(y_p\overline{c/p}\zeta)=0\)，补的无穷点为 0；另一位为无穷时全为 0。因此 (1) 是逐整个 \(\mathbb P^1\) 零均的原表，本原**射影**并不要求原 \(G\) 的每个乘性角色皆本原。完整加性 Parseval 给
\[
 E_c(F_c)=c\|\mu_c\|_2^2/J_c,\quad \sum_c E_c(F_c)\lesssim CN,\qquad
          \sum_{c,\lambda}|F_c(\lambda)|^4\lesssim C^2N^2,
\]
末式是 addfourierbridge (1) 的原第四矩。(1) 仍不满足“在当地 \(\zeta=0\) 必零”的另一个乘性本原断言。

不同真 \(s,t\) 仍给实际既约方向 \((st,jt-ks)\)。若原钟含 \(s=t,\ j\ne k\)，仍用 \((s,j-k)\) 的真权（额外系数二能量 \(O(SH^3)\)）；若 \(s=t,\ j=k\)，这是零差直流，原 sum 按每 c 的 \(O(N)\) 实际行、\(O(SH)\) 真实同标签计数直接付 \(O(CNSH)/{\cal R}=O(H/S)\)，不把 \((s,0)\) 当成有很多本原原像。于是 detprojective (3)–(6)、detpoisson (1)–(5) 的各小半径、共素和非平凡除数估计均对本整源独立重证，原公共权和实际输入不变。

固定实际矩形尺度 \(Q\asymp S^2,\ K\asymp SH,\ T^2=QK,\ V=Q/K\asymp S/H\)，取 \(B={\rm diag}(\sqrt{K/Q},\sqrt{Q/K})\)。真实软截以 \(A^\tau\) 记，可把它并入 K、任取足小，在下列严格余量统一取回。对 \(m=cc'\) 四异，\(P_{m,R}=\sum_{e\mid m}\mu(e)P_{R/e}\)；头两个小素 \(u=u(c),u'=u(c')\)。detpoisson (5) 的**两个**原侧 \(P_{T/u},P_{T/u'}\)，均可在同一四异有号双和真换成 \(P_{m,T/u},P_{m,T/u'}\)：其每新增项的素型为 \(u e\) 或 \(u'e,\ e\mid m,e>1\)，即便同 u 再出现，量级都 \(\ge N^2>S\)。按同稿 (2)–(4) 的真实原始方向占位/调制后完整再扣两种共素及同 c 重证，仍 \(\ll\mathfrak C A^{-.0458+o(1)}\)。裸负对偶可换回 \(- (T^2/m)P_{m,m/T}\)，因为**正是**该稿已付对偶全体 \(e>1\)，不是用正性扔掉对角。再逐对用 pinned #567 (3) 的反号**精确**将此项变成 \(+P_{m,T}\)。所以原 \(\mathscr S_T\) 到同一允许误差，仅余三份真四异加权
\[
 \sum_{c\perp c',x\in\mathcal U} F_c([x]_c)\overline{F_{c'}([x]_{c'})}
                   \sum_{e\in\{1,u,u'\}}P_{m,T/e}(x).              \tag{2}
\]
两小索引按有序槽各一次。这没有称负裸对偶本身非负；解开的是这个加权的**整格**
版本。detprojective 原共享部分另有 \(-.040182\) 的费用。

#### 2. 对三项只用一张带号的实际除数表，真实正源不使其有固定符号

用 [pinned #520 §§1–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/520-a-fourier-sign-with-positive-ray-sums.md) 的实 \(W\) 与沿射线的 \(P\)。三项每份的 \(P_{m,T/e}\) 可还原到 \(q>0,\ n\in\mathbb Z,\ (q,m)=1\) 的完整整格，权正是 \(W(e q/Q,e n/K)\)（这里写 \(W(x,y)=W(\sqrt{x^2+y^2})\)）。理由是沿本原方向取正倍数 \(a\) 时 (1) 的延拓在 \((a,m)=1\) 才给原 \(F_c\bar F_{c'}\)，故确得 \(P_{m,T/e}\)，不是在原有号方向任删 \((q,n)=1\)。无穷远 \(q=0\) 的原表全零，取 \(q>0\) 已计每个无向代表一次。

记 \(y=Y_i\bmod c,\ y'=Y_{i'}\bmod c'\)，\(m=cc'\) 与
\(\Xi=c'y-cy'\pmod m\)。它是 m 的单位，且**与 (2) 中 e 无关**。定 \((q,m)=1\)，n 位的相位 \(e_m(n\Xi\bar q)\)。按 n 实 Poisson，以
\[
 {\cal K}(x,b)=\int_{\mathbb R}W(x,v)e(-bv)\,dv
 =\sum_{j\ge0}2^{-11j}
 [K_0(2^{-j}x,2^j b)+K_0(2^j x,2^{-j}b)],\
 K_0(x,b)=2\pi(x^2-b^2)e^{-\pi(x^2+b^2)}
\]
为真部分变换。它在两变量分别偶，\({\cal K}(b,x)=-{\cal K}(x,b)\)，**不是非负核**。令 \(k\equiv \Xi\bar q\pmod m\)；Poisson 原号可给 \(-k\)，但部分变换在 k 偶，可按所示正号取。实际 \(k\) 及 \(z=qk\) 皆非零且为 m 单位；反过来任何因式 \(q\mid |z|\)、\(q>0,\ z\equiv\Xi(m)\) 已保 \((q,m)=1\)。故 (2) 的三项完全等于
\[
  K\sum_{\substack{c,c':\,u\ne u',\,r\ne r'\\ i\in c,\ i'\in c'}}
 w_i\bar w_{i'}\!
 \sum_{\substack{z\in\mathbb Z\\ z\equiv c'Y_i-cY_{i'}(m)}}
 \sum_{e\in\{1,u,u'\}}\frac1e
                  \sum_{d\mid |z|}{\cal K}\!\left(\frac{ed}{Q},
                                           \frac{K|z|}{em d}\right). \tag{3}
\]
这里 \(d\) 是 z 的**正除数**，与原几何 \(d_i=u-g_i\ell_i\) 区分。真正 \(K/e\) 是一维 Poisson 的因子，不是 \(K\) 或 \(m/K\)；三个 e 均不改变同一 \((i,i',m,z)\) 载体。每个单高斯均绝对收敛，dyadic 系数对各坐标的一阶尺度求和可合；也可先对每个固定有限 \(c,c'\)、取双高斯片，依移频后绝对界 \(\ll_{c,c',K,Q}(1+j)^O(1)2^{2j}\)，再合 \(2^{-11j}\)。\(|z|/(Vm)\) 大时包络指数快衰（见下）；不把两素孔、零 k 或 n=0 互相混同。

置 \(\lambda=|z|/(Vm)>0,\quad h_d=\log(d/\sqrt{|z|}),\quad
 \theta_e=\log(T/(e\sqrt m))\)。定义正偶函数
\[
 L_\lambda(h)=\sum_{j\ge0}2^{-11j}\!\sum_{\pm}
          \exp[-2\pi\lambda\cosh(2(h\pm j\log2))].
\]
直接一阶求导给 \({\cal K}(\sqrt\lambda e^h,\sqrt\lambda e^{-h})=-L_\lambda'(h)\)，(3) 内实际 \(x,b\) 正是这两个量取 \(h=h_d-\theta_e\)。因此每一份原除数和是
\[
 \partial_\theta \Big[\sum_{d\mid |z|}L_\lambda(h_d-\theta)\Big]_{\theta=\theta_e}.
                                                                    \tag{4}
\]
括号因 \(d\leftrightarrow |z|/d\) 严格为偶的非负函数；其导数虽是奇函数，却**不**在一般非零 \(\theta_e\) 保号。目标只需在 (3) 的真共表上控制这个有号导数；没有加性 Fourier 常数或乘性对数连续体的均值项。归一可以无歧义由 (3) 除 \(\mathfrak C\)。典型 \(|z|\asymp Vm\) 的全绝对除数上包依然约 \(C^4\)，比目标多 \(H^2\)，所以这不是已经省出所有带的证明。

#### 3. 原载体读回、共同 Mellin 零模式与严格可支付的部分

给任何固定 \(z\ne0\)，全有序 \((c,i;c',i')\) 的真实 \(\Xi=z(m)\) 至多 \(\lesssim CN\) 个：先固定 \((c,i)\)（共 \(\lesssim CN\) 个），则 \(c'=z/Y_i\bmod c\) 在同一 \(O(C)\) 真水平窗内仅 \(O(1)\) 个整数。每 c′ 的真两素分解有界，且 \(Y_{i'}=-z/c\bmod c'\) 逼定真行；原 \(g'/d_{i'}\) 的模 \(c'\) 注入由 \(FN<c'\)、\((g',d_{i'})=1\) 与 \(u'=d_{i'}+g'\ell'\)（所以没有额外 \(\ell'\)）得证。这里读一次完整 c′，不在每枚素重复省。任一事前真有号 z 目录，\(|z|\) 多项式大、总元素 \(\le A^{.699}\)，因此 (3) 中其所有真 e 与全部因数的绝对和除 \(\mathfrak C\) 至多
\[
 \lesssim K\,CN\, A^{.699} /\mathfrak C
            \asymp A^{.699}H^3/C^2
            \le A^{-.0082+o(1)} .                                  \tag{5}
\]
此角值的十六角最坏为 \(-.008266\)，按 \(3h-2(\nu+\sigma)+.699\) 得，不是把逐 z 的读回推广到全部 \(Vm\) 个整数。

还有 (3) 整个宽 \(|z|\) 上的一个实际谱消失：以 \(\widehat L_\lambda(\xi)=\int L_\lambda(v)e^{-i\xi v}dv\)，(4) 的除数配对只留
\(-\xi\sin(\xi\theta_e)\widehat L_\lambda(\xi)\sum_{d\mid |z|}\cos(\xi h_d)\) 的 Fourier 积分，系数 \(1/(2\pi)\)。确切零 \(\xi=0\) 不贡献；第一个零来自真 Gaussian 导数，第二个来自整数除数成对而非假估计。若 \(0<\lambda\le1\) 则 \(\|L_\lambda\|_1\ll1+|\log\lambda|\)，由 \(\lambda\cosh(2v)\) 的非衰段长度及尾积分；\(\lambda>1\) 则 \(\ll e^{-c_0\lambda}\)。每个 \((c,i;c',i')\) 上 z 的一个真剩余类，\(\sum_z\tau(|z|)\|L_\lambda\|_1\lesssim V A^{o(1)}\)（\(|z|\le A^{O(1)}\) 用除数界，余指数尾；至多 V 个核心提升）。又 \(|\theta_e|\ll\log A\)。故同一 (3) 有号分解中，全载体、全部四异外素的 \(|\xi|\le A^{-.115}\) 部分除 \(\mathfrak C\) 至多
\[
 \lesssim \frac{K(CN)^2 V}{\mathfrak C}
             \int_{|\xi|\le A^{-.115}} O_\tau(A^\tau\xi^2)\,d\xi
 \lesssim H^2 A^{-.345+o(1)}\le A^{-.0047+o(1)} .                  \tag{6}
\]
只对 (4) 这个**同一原载体的精确 Mellin 展开**；被扣的 \(\xi\) 小段可同时与前述稀 z 目录相交，因 (6) 用每个真实提升的绝对上界，故交集也同样支付。一般 \(|\xi|\asymp1\)、\(|z|\asymp Vm\)、\(\theta_e\ne0\) 的真四异有号导数尚开；真实固定源正绝不是 (3) 每个乘积有固定符号。

## 二素：真实单位纤维付完所有非本原宽谱

### 同一原 z 除数和的整四地本原谱：任一外素为主的全部宽支，以原几何真实单位纤维取得负幂

承 detdivisor (1)–(6) 的原正行比较，\(c=ur,\ c'=u'r',\ u\ne u',r\ne r',m=cc'\)，三份 \(e=1,u,u'\)，\(Q\asymp S^2,\ K\asymp SH,\ T^2=QK,\ V=Q/K,\ \mathfrak C=C^4/H^2\)。这里的乘性角色是对**整数 \(z\) 的真实剩余类**作检测，不是右钟 D 的谱、不是时间连续 Mellin 频率 \(\xi\)。本稿的整非本原分量上界各自作用于 detdivisor (3) 三份 e；没有假设其一般带的除数值无偏。

#### 1. 同一单位载体的真角色与原短行，含所有局部主项，不扩零载体

设 \(G_\mu\) 是 detdivisor (1)，并记 \(\widehat\mu_c(\chi)=\sum_{y(c)^*}\mu_c(y)\chi(y)\)。在原 (3) 的正整数 \(a\)（原 z 的正除数）及有号非零 \(b=z/a\) 上，精确以
\[
 1_{ab=c'y-cy'(m)}=
 \frac{1}{\varphi(c)\varphi(c')}
 \sum_{\chi(c),\chi'(c')}(\chi\chi')(ab)
      \bar\chi(c'y)\overline{\chi'(-c y')}.                         \tag{1}
\]
等号左侧指模 m 的实际同余；在 \(ab\) 非单位时右侧与左侧同为零，因为 \(\Xi=c'y-cy'\) 在 c、c′ 处都是单位，遂无 \(b=0\) 或 \(z=0\)。正交只取单位群，包括它的主角色且非单位零延拓。于是 (1) 的源因子为
\[
      \bar\chi(c')\,\overline{\chi'(-c)}\,
                 \widehat\mu_c(\bar\chi)\,
                      \overline{\widehat\mu_{c'}(\chi')}.            \tag{2}
\]
含物理复权时右边的复共轭不变。剩下的真实内表在每个 \((c,c',\chi,\chi',e)\) 上是
\[
 \frac{K}{e}\sum_{a\ge1,\ b\ne0}(\chi\chi')(a b)\,
               {\cal K}\!\left(\frac{ea}{Q},\frac{K b}{em}\right).
                                                                    \tag{3}
\]
它保同一组 \(w_i\)、\(\ell\) 实窗、两份短钟产生的矩形、原有序外素，两个输入角色不互相独立随机；(2) 不因选择真原素 \(c,c'\) 而变成两个裸模长。因 \({\cal K}\) 在第二变量偶，(3) 中 \(\chi(-1)\chi'(-1)=-1\) 的整份**准确为零**，只有剩的偶总奇偶可在 a 端也对称成两半整数 Gauss 窗。这个零不来自假定 \(\chi,\chi'\) 各自偶。

#### 2. 只留下四地全非主：真实物理 Haar 投影价，不对三个活动素逐模式取绝对

在模 \(c=ur\) 的物理单位群上令 \(H_p\) 为对第 p 个单位坐标的乘法 Haar 平均，\(I-H_p\) 为补。在零/非单位物理地址一律仍补零。每份 \(\mu_c^{J}=\prod_{p\in J}(I-H_p)\prod_{p\notin J}H_p\,\mu_c\) 的变换恰将 (2) 的 \(\chi\) 限为**指定的**非主当地集合 J（原真导子为 \(\prod_{p\in J}p\)），并保 (1) 的 \(\chi(-1)\) 符号。两端各四个这样的真实投影，只做有限次线性分解；不能替换成一般事后选出的角色池。原真实单位纤维给
\[
 \begin{split}
 \|H_u\mu_c\|_2^2&={1\over u-1}
      \sum_{y_r^*}\left|\sum_{y_u^*}\mu_c(y_u,y_r)\right|^2
                                     \lesssim N/u ,\\
 \|H_r\mu_c\|_2^2&={1\over r-1}
      \sum_{y_u^*}\left|\sum_{y_r^*}\mu_c(y_u,y_r)\right|^2
                                     \lesssim NF/r .                \tag{4}
 \end{split}
\]
第一式因为 \(r>FN A^{o(1)}\)（指数余量至少 .010662），\(Y_i=A g_i/d_i(r)\) 对原既约 \(g_i/d_i\) 注入，\(d_i=u-g_i\ell_i\) 回读原 \(\ell_i\)，故每固定 \(y_r\) 仅除数重、全行 \(\lesssim N\)。第二式 \(Y_{i,u}=-A/\ell_i\) 与 \(P<u\) 给唯一实际 \(\ell_i\)，该纤维至多 \(O(F)\) 个 g；不在此误取 r 处的单射。两地投影可交换，其他 Haar 或中心都是二范收缩。因此未缺素时 \(E_J:=\sum_c E_c(F_{\mu^J})\lesssim CN\)，缺当地 u 或 r 时分别 \(\lesssim CN/u_{\rm scale}\) 或 \(CN F/r_{\rm scale}\)，此处只用完整加性 Parseval 和剩余物理单位支，而非假设投影后仍在原 \(g/d\) 的短表。

对每一对 J,J′ 的 (2),(3)，先把字符**完整有号合回**，亦即直接以 \(\mu^J,\mu^{J'}\) 代入 detdivisor §2 的全整数 Poisson 等式。对每份 e 恰是先前的
\[
    \sum_{x,c\perp c'}P_{m,T/e}(x)\,
          F_{\mu^J_c}([x]_c)\overline{F_{\mu^{J'}_{c'}}([x]_{c'})}.
\]
此处两个投影的源在物理端仍支单位，所以各 \(F\) 在完整 \(\mathbb P^1\) 真零均；输入方向若 n 在某一素处为零仍按原完整加性值。展开 \(P_{m,T/e}\) 的实际 16 个四槽除数 \(D\)，对每型以 detpoisson §2 的 log Fourier 分离 \(P_{T/(eD)}/P_R\)，其中 \(R=T/(e_0 D_0)\lesssim T\)，\(e_0=1\) 或 N；即使 D 含 e 亦无妨，\(eD/(e_0D_0)\) 是真正两个水平的光滑相位乘积。每模式先合全 c,c′ 的两个正范，用 #570 (1)/#571 (2)；再按同 u、同 r 和同 c 分开，独立用 #569 (2)/#567 (2) 两端 Cauchy 重付，不能从完整有号交中直接删除。故每 e 三项**各自**的绝对值 \(\lesssim(T^2+C^2)\sqrt{E_J E_{J'}}\)。没有把这个结论声称为展开后逐个角色的绝对上界。

若 J,J′ 中任一缺一地，则这些全频、全幅、全 r,u 的真实整角组在 \(\mathfrak C\) 内的相对量不超过
\[
 \left(\frac{H^2}{S}+\frac{H^3}{N^2}\right)
           \max\!\left(N^{-1/2},\sqrt{F/S}\right)
                  \le A^{-.1309+o(1)}.                               \tag{5}
\]
两部分乘两根的真 16 角分别 \(-.130915,-.136266,-.177831,-.183182\)。这连**恰三枚外素非主、第四主**的普通全 z 全 \(\xi\) 谱也一并支付，不把任意有号子支当成含于已付正子集。纯主和两地以下已由同一个有限局部 Haar 法覆盖，不依赖更弱的“短 theta 和逐字符绝对值”备选法。本稿不用把最后四非主任何一项解释成独立平方根取消。

#### 3. 与 (5),(6) 的实际 z / 连续频率门兼容；新剩下的共同真谱

保 \(J=\{u,r\},\ J'=\{u',r'\}\) 的最后两源 \(\mu^J,\mu^{J'}\)。它们已偏离原短 \(i\)，一般不为非负；但这**特定**双 Haar 中心在 \(\ell^1,\ell^\infty\) 上各损至多 4，所以每 c \(\|\mu_c^J\|_1\lesssim N,\ \|\mu_c^J\|_\infty\lesssim1\)（除数软重同原，非单位仍零）；未用任意谱切四范。定任意 \(z\ne0\) 和 \((c,y)\) 槽，若 \((y,c)=1\)，\(c'=z/y\bmod c\) 在真 C 窗仍仅 \(O(1)\) 个候选，若 z 非单位同余原即不行。然后唯一 \(y'=-z/c(c')\) 的权绝对值由 \(\ell^\infty\) 而非新短源注入控制，第一槽用 \(\ell^1\)，总固定 z 的**加权**绝对质量仍 \(\lesssim CN\)。原 detdivisor (5) 因此对四地全非主的原算术载体亦真。对低连续 \(\xi\) 的 (6)，固定两单位物理槽后依旧一真 \(z(m)\)，所有有序端的绝对总质量 \(\lesssim(CN)^2\)；两高斯的真导数及除数配对完全未动，故同一 \(-.004724\)（平方标尺）也保持，包括与上述固定 z 目录的交。

在完整真字符版，剩 **两端各两地本原、合奇偶偶**，(2),(3) 含同一真实高斯有号乘子；在 (4) 的实际整数除数导数版，可以再取已付目录以外的 \(z\)、\(|\xi|>A^{-.115}\)，要用刚说的双中心物理源。若先切 z 但目录不关于 \(\pm z\) 对称，就不同时借“odd 总角为零”的 \(b\mapsto-b\) 推理；可选对称目录（例如整个 \(|z|\le A^{.699}\) 或任意相反数对的同量目录）以兼保这个确切奇偶，也可先在完整母用偶角，再按真实双中心的 \(z\)-整和记剩余。最终一般实宽、\(\xi\asymp1\) 的四本原有号关联仍未过线。

## 三素：跨整短 ℓ 的真仿射抽样

### 不切任何实际四钟频率：在同一个短 ℓ 窗沿一条真实仿射线，把两个小外素相位同时改成整多项式

从 clockfarey (1) 的独立原正比较、再到其修补后的四个高 j 真色钟重起，不先加外 Farey q 筛、实时间散图、乘法或加性角色截头。固定真实共同可积实模式与四份有界系数；可逐一有序八色再合色期望。\(t=rb\asymp S,\ c=ut\asymp C=NS,\ \ell\asymp P,\ F=N/P,\ X_u=-A/\ell(u),\ X_t=x\in(\mathbb Z/t)^*\)。\(\mathfrak B=N^2S^5\) 为原幅标尺，\(\beta,T,\beta',T'\) 是两份真实双钟的原整数，允许各 j 有号。\(L=TT'\)，\(n=\beta T'+\beta'T\)（原共轭负号吸入相应 j）。每端保实际整数 \(T,\beta\)，不把 n 模 t 简化为四个独立频率。以下是**全四钟不截普通频率的有号等价归约**；反密度 t 仍在，未证明母比较过线。非平凡输入是 clockfarey 中原 #573 的实钟设置及 clockouterwhole §3 的实际包占位/整 Gram，均为书面分析。

#### 1. 取得沿两个小素的真实整乘积边际；只要这个较粗的合 c 估计

对每个真实 \((c,\ell,x)\) 令 \(V_i(z)\) 为原四钟的和，限于整个 \(L=z\bmod t\)，\(i=(c,\ell,x)\)；可含与内标签无关的有界外 \(S/t,w(\ell/P)\)。因在 (4) 的逐实样本上各钟先合所有 j 再对 s 取绝对，\(\sum_z|V_i(z)|\lesssim S^4\)。外 q 若需同时作额外投影，其权不一定仅随此 z，因此本篇 **raw 指完整未预切 q 的原有号量**，并不擅自同某份既有有号截子叠用。

整 z 门用 \(1/\varphi(t)\sum_{\chi(t)}\bar\chi(z)\chi(L)\)。去掉各 \(i,z\) 的模一乘子后，用两钟包 Cauchy，再在正平方扩 \(x\) 到全 t、\(\ell\mapsto X_u=-A/\ell\) 的真注入到全 u。于是 clockouterwhole (6),(7) 的整矩 \(\lesssim CS[C+S(S+H^2)](SH)^2\) 给
\[
 \sum_i\max_{z(t)^*}|V_i(z)|\ \lesssim\ \mathfrak B \Lambda,\qquad
 \Lambda=\frac{H^2}{S}\left(1+\frac{S+H^2}{N}\right).               \tag{1}
\]
这里只除 \(\varphi(t)\asymp S\)：原正交是 \(T=T'(t)\) 和 \(\beta/T=\beta'/T'(c)\)。没有借该稿 (8) 专属 k 的 Ramanujan 系数或满 \(\chi(c)\) 正交。取模最大值只是有界外相位；里面的短 j 和标签权还是真表。

#### 2. 每一真行的抽样方差及共享素的真实相关图

先假定 \(y(t)\) 完全均匀（包括零与非单位），定义
\[
 U_{c,\ell}(y)=t\,1_{(y,t)=1}
          \sum_{x(t)^*}V_{c,\ell,x}(-x/y\bmod t).                  \tag{2}
\]
对全模取均值则**精确**回原该行 \(\sum_{x,z}V_{c,\ell,x}(z)\)，反密度是 t；若改均匀真单位才是 \(\varphi(t)\)。且
\[
 \frac1t\sum_{y(t)}|U_{c,\ell}(y)|^2
 \ \lesssim\ t^2 S^4\sum_{x(t)^*}\max_z|V_{c,\ell,x}(z)|.          \tag{3}
\]
确每个真 y 时先以 \(\sum_x\max_z|V_i(z)|\) 界一次；其余按所有单位 y 与 x 合则 \(\sum_{x,z}|V_i(z)|\lesssim t S^4\)。不对各真实 y 假单位样本平均或无符号均匀。

同一实际 c 的整个短窗现只用 \(y_{c,\ell}=Z_c+Y\ell\bmod t\)，同一个整数 Y 甚至可取大真素。理想分布使不同 c 的截距在所有共享小素处两两独立、各自对 t 均匀，且独立于共享斜率 Y。于是不同 c 的两行在固定 Y 后相互独立；同一 c 若 \((\ell-\ell',t)=1\)，则从 \((Z_c,Y)\) 到这两个 y 的行列式是 t 单位，所以亦独立。仅同 c 且 \(r\mid\ell-\ell'\) 或 \(b\mid\ell-\ell'\) 的边可能贡献协方差；含对角的每行度
\[
                     D_*=O(1+P/R+P/B).
\]
真正 ℓ 无需切碎。按每条未独立边以协方差的 Cauchy、再按两端度与 (3),(1)，原整有号量 \(\mathcal T=\sum_{i,z}V_i(z)\) 与抽后 \(\mathcal T_*=\sum_{c,\ell}U_{c,\ell}(y_{c,\ell})\) 满足
\[
 \frac{\mathbf E|\mathcal T_*-\mathcal T|^2}{\mathfrak B^2}
   \lesssim D_*\,\frac{S^6}{\mathfrak B}\Lambda
   =D_*\,\frac{H^2}{N^2}\left(1+\frac{S+H^2}{N}\right)
   \le A^{-.083636+o(1)} .                                         \tag{4}
\]
有序 r,b 如能交换则一个 c 至多常数个真实槽次序，先分或合并有界张真表；不改变最大度的量级。16 真角可直接用 \(P=A^{j_0+\eta}\)，两小真素均 \(\ge A^{.166050}\)；指数是
\(\max(0,j_0+\eta-.166050)+2h-2\nu+\max(0,\max(\sigma,2h)-\nu)\)。
在 \((.275298,.499592,.061706,.166050)\) 达所列最坏值。典型总幅误差可保 \(\mathfrak B A^{-.030}\)；不声称每个选参都获此误差。

真实有限整数选择并非对所有外素 CRT 同时完成。取 \(D=\lfloor A^{.1}\rfloor\)，把实际 \(c\le O(NS)\) 用不超过 7 个 D 进位数字 \(d_j(c)\) 编码。取 **相同**有限多个独立整数 \(U_0,U_1,\ldots,U_7,Y\) 于 \([A^{50},2A^{50}]\)，\(Z_c=U_0+\sum_{j=1}^7 U_j d_j(c)\)。对于每一行或有序两行，仅须比较这些整数在 \(t\) 或 \({\rm lcm}(t,t')\le O(S^2)\) 上与完整均匀：全变差 \(O(S^2/A^{50})\)（固定维数）。两个不同 c 的某一数字真不同且差小于所有外小素；所以每个共享 p 上 \((1,\mathbf d(c)),(1,\mathbf d(c'))\) 真秩二，其余 CRT 坐标独立。这恰验证上段所需的二行分布，不需全列独立。逐对误差乘 (2) 的粗界 \(O(t^2 S^4 A^{o(1)})\) 每振幅及 \(O((CP)^2 A^{o(1)})\) 实际行对，尚远小任一所标负幂。故 (4) 对此有限箱照真有效。Markov 可使总幅误差 \(\mathfrak B A^{-.030}\) 的坏比例为 \(O(A^{-.0236+o(1)})\)；区间中 Y 真素的比例 \(\gg1/\log A\)，故可同时取真素斜率，确保三个外素都不除 Y。有限色/表、可积真实实模式可在同一参数上对绝对误差用根二范积分三角后共同选择，不对任意无限多事后权声称统一。

#### 3. 满两个小外素的真实多项式相位与同一短 ℓ 倒数和

在 (2)，匹配限制是 \(L=-x/y(t)\)，故对每一具实际内输入**恰有一个**原 \(x=-yL(t)\)（y 非单位的整行原权为零）。原 \(X_u=-A/\ell\) 保留。外 \(w(\ell/P)S/t\) 及真实内帽和原实相位仍在正确一侧。因而抽后母量除共同的有界大小因子，是同模 c 的下列真实表之和：
\[
 t\sum_{\rm true\ 4\,packets}a_{\rm true}\ e_t(-Z_c n\bar u)
  \sum_{\ell}w(\ell/P)\,1_{(Z_c+Y\ell,t)=1}
     e_u(-A n\,\overline{tL}/\ell)\,e_t(-Y n\bar u\,\ell).         \tag{5}
\]
\(S/t\) 应按原 c 固定保在 t 外；“4 packets” 指四个单钟/两个双钟，\(n=\beta T'+\beta'T\)，\(L=TT'\)。两个小素原先的倒数 \(L^{-1}(r),L^{-1}(b)\) 在所有普通或非单位 n 上**确切消失**，而不损真大素 u 原倒数，也不在单个 ℓ 截一个附加子频。系数 \(a_{\rm true}\) 保四个原半素、j、符号与实帽且在这份比较中不随 ℓ 改；一般另依内标签与物理 x 的新掩码不能合到 (5)。

普通 \(u\nmid n\)：不计单位孔时，给原非零倒数相位的 ℓ 加任意真实线性调制，在模 u Poisson 得 \((P/u)\sum_h\hat w(P(h/u+Y n\bar u/t))S_u(h,-A n\overline{tL})\)（按 Fourier 约定改号无关）；倒数系数真单位，所有 h 的完成和 Weil 界 \(O(\sqrt u)\)，实平移后的 L¹ 包络一致，故整个真窗 \(\lesssim\sqrt N\)。\(Y\) 真素使两个排除孔各只有一类 \(\ell\bmod r,b\)，交在模 t，仅 \(O(1+P/R+P/B)\ll\sqrt N\) 个原整数，可在**逐个已合短 ℓ** 的绝对界中另付。\(u\mid n\) 则无此取消，未挖孔的主 Fourier 权是原短区间的线性变换，\(\ll_J P(1+P\|Y n\bar u/t\|)^{-J}\) 加任意幂尾；孔仍如上。特别 \(c\mid n\) 的真实直流可为 P，不默认消失。式 (5) 的所有有号 \(t\,e_t(-Z_c n\bar u)\)、u 相位、真实两个双钟及反密度仍须合，单个倒数界**不**表示 (5) 已小于 \(\mathfrak B\)，也不是原四钟/31.16 已关。


## 三素：整顶弧的物理仿射线和真实两步消去

### 同一条跨完整短 ℓ 的物理仿射线亦承载正密度尺度的真实顶 q 窗；三个真素的两步周期剥离

仅承 clockaffinephysical 的实际物理抽样；不是把此前由另一套正平方付过的 q 筛从有号式上任意挖掉。\(q\) 取 clockouterwhole (1)–(3) 的那份**事前固定**光滑 \(F_0(q/Q)\)、\({\rm supp}F_0\subset(1/3,.49)\)；真最小既约证人的 q 是唯一的，故其完整 \(z=-L/X\bmod c\) 乘数 \({\cal A}_c(z)\) 在单位群上一致有界。其三个单位坐标上的任一确定平均/均值差组合亦至多常数 8 倍。真实主系数可非零；下面不使用任意事后未知 Fourier 控制的 q 掩码。所有有色真实内半素与原复 j 帽均保。

#### 1. 抽样要重证同一原 q 乘数的逐行预算

用 \(V_i^{\cal A}(z_t)\) 记固定整乘积 \(L=z_t(t)\) 之后的带原 q 乘数子和，而不是把它当成常数：其 u 分量真为 \(\ell L/A(u)\)，小素分量是 \(-z_t/x(t)\)。对每 i 及每枚 \(z_t\)，在原 \({\cal A}_c\) 的 \(k\) 展开中，小素的两个指数/均值在这一行已是外标量。真实非零软截 \(0<|k|\lesssim K A^\tau<\min(r,b,u)\) 后，u 处的 \(e_u(k\ell L/(At))\) 对 \(L\bmod u\) 的归一乘法 Fourier 系数，主角绝对 \(1/(u-1)\)，每非主 \(\sqrt u/(u-1)\)。若 u 处先取均值或均值差，只是分别留下主或非主；不把 \(\ell\) 提去前后换了原相位。给 \(L\bmod t\) 用真正的 \(1/\varphi(t)\) 检测。于是全 \(\chi(c)\) 上各项外绝对系数 \(\lesssim 1/(\varphi(t)\sqrt u)\)，**先**去这些可依 \(c,x,\ell,z_t,\chi\) 的有界外因，才对两包作 Cauchy。此时每包正范数正是 clockouterfull_sparse (1) 的真正满 \(\chi(c)\) 且保原光滑短 ℓ 的 Gram；先恢复统一非负光滑帽，不带额外随 ℓ 调节的任意权去完成。以 clockouterwhole (3) 的逐 c 一致 \(M^{-1}\tau(|k|)(1+|k|/K)^{-J}\) 软包合 k 一次得
\[
 \sum_i\max_{z_t}|V_i^{\cal A}(z_t)|
       \lesssim \mathfrak B\left(\Lambda+
                        M\sqrt N\,\frac{H^2}{S F}\right)
                         =:\mathfrak B\Lambda_q .                    \tag{1}
\]
\(\Lambda=H^2(1+(S+H^2)/N)/S\) 只来自 \(k=0\)（真有界 DC 可依 c）；若任一真坐标取活动投影，此 DC 整项为零。比较原 full_sparse (3) 的 \(1/\varphi(c)\)：非零 k 的确贵 \(\sqrt N\)，不是白拿该文全部逐类增益。另一方面在逐行 \(\sum_{z_t}|V_i^{\cal A}(z_t)|\) 先就实际完整 \(L\) 分组，再以 \(\|{\cal A}_c\|_\infty=O(1)\) 及 clockfarey (4) 四槽真实绝对包给 \(O(S^4 A^{o(1)})\)；**不在这里再以 \(M\) 代替真整外权的无穷范**。各活动中心也需用这个有界完整物理函数，而非把 \(k\) 内有号差的每行当正项。

故 clockaffinephysical (2)–(4) 对这份**真完整顶 q 窗**重新成立，真抽样参数的相对误差平方
\[
 \frac{\mathbf E|\mathcal T_*^{\cal A}-\mathcal T^{\cal A}|^2}
      {\mathfrak B^2}
       \ \lesssim\ (1+P/R+P/B)\frac{S}{N^2}\Lambda_q
       \ \le A^{-.030568+o(1)} .                                    \tag{2}
\]
非零 k 的角点式为 \(\max(0,j_0+\eta-.166050)+\sigma-2\nu+
 [\nu-(\sigma+j_4)/2]+\nu/2+2h-\sigma-f\)，其中 \(j_4=\log_A J_4\in[h-.008,h]\)；16 共角及 J 两端最大 \(-.0305683333\)。DC 仍 \(-.083636\)。例如取 \(\mathfrak B A^{-.010}\) 幅误差，Markov 后有正幂小的坏比例，故原 raw、整个固定 \(F_0\) 及其有限个活动投影可用同一批 \(Z_c,Y\)，其中 Y 能取所述实际大真素。仅去方差，不声称该带原有号和本身已负幂。

#### 2. 全部三坐标都真的非平凡时：短 ℓ 的实际两步剥离

代 \(x=-(Z_c+Y\ell)L(t)\) 并还原非零 k 的真实 Fourier 项。除 \(\ell\) 外的共同 \(e_t(-Z_c n\bar u)\) 与各原权，短 ℓ 乘数为
\[
 \sum_\ell w(\ell/P)e_u\!\left(-\frac{A n}{tL\ell}+
                                      \frac{kL\ell}{At}\right)
       1_{(Z_c+Y\ell,t)=1}e_t\!\left(
                 -Y n\bar u\,\ell+\frac{k\bar u}{Z_c+Y\ell}\right).
                                                                    \tag{3}
\]
\(u,r,b\) 的 CRT 的“除”都指该地单位逆，最后真分母的两个小素不能删。母式前因 t 及其真有号 \(b_c(k)\) 均在。每个活动/均值分量也只是把某个当地原指数改为有界周期表之和；小素的两张表一般不为线性相位。在原满活动项，或 u 处取均值/中心常数组合，u 的剩余总是确切非零的 \(-A n/(tL\ell)\)（只要 \(u\nmid n\)），加至多一份线性相位。

一般引理：若 \(u\nmid n,\ |a_r|,|a_b|\le O(1)\) 是分别任意有界 r、b 周期函数（允许原单位孔及零延拓），则
\[
 \frac1P\left|\sum_{\ell}w(\ell/P)a_r(\ell)a_b(\ell)
                    e_u(d/\ell+v\ell)\right|
 \lesssim (R/P)^{1/2}+(B/P)^{1/4}+(\sqrt N/P)^{1/4}
 \le A^{-.015060+o(1)},\qquad d=-A n/(tL)\ne0(u).                 \tag{4}
\]
证明固定 \(H_r=\lfloor c_0 P/r\rfloor,\ H_b=\lfloor c_0P/b\rfloor\)（足小固定 \(c_0>0\)，两者均正幂大）。第一步令 \(F(\ell)=w(\ell/P)a_b(\ell)e_u(d/\ell+v\ell)\) 并按真实紧支零延拓。原和严格等于 \(H_r^{-1}\sum_{\ell\in I_*}a_r(\ell)\sum_{j=1}^{H_r}F(\ell+jr)\)，联支 \(I_*\) 长 \(O(P)\)。对这个公共 \(\ell\) 先 Cauchy，外因 \(\sum_{\ell\in I_*}|a_r(\ell)|^2=O(P)\)；**不是**在展开后的有号移位和内自由去掉 \(|a_r|^2\)。展开剩下的正平方，将对角付 \(O(P^2/H_r)\)，其余给 \(O(P/H_r)\sum_{0<d_1<H_r}|\sum_\ell F(\ell+d_1r)\bar F(\ell)|\)。每个内和的 \(a_b(\ell+d_1 r)\overline{a_b(\ell)}\) 确是同一真 b 周期，不依后续移位；重复刚才按 \(H_b\) 个倍 b 平移的 Cauchy，对角原价 \(O(P^2/H_b)\)。两步都用各自真实联支，并不要求 \(rb<P\)。

末次非零移 \(a=d_1r,\ a'=d_2 b\) 的大小皆 \(O(c_0P)<u/2\)，因而两者在 u 真非零。四个平滑帽连乘/共轭在长 \(O(P)\) 的同一实区间，按 \(\ell/P\) 的总变差一致；真实局部非单位最多四个 u 点按零延拓。线性相位两差成常数，剩 \(d\,\Delta_{a'}\Delta_a(1/\ell)\)。\(\Delta_a(1/\ell)\) 在 u 的函数域有两个真实简单极点。若下一非零平移将其减成无极点函数，则真实两点极集必须在 \(a'\ne0(u)\) 平移下不变，而全轨道长 u>2，矛盾。即使 \(a'=\pm a\bmod u\)，仍留至少一真简单极；补任一线性 Fourier 模也不抵。完成 u 后 Weil（如 [Polymath8, Lemma 4.2](https://msp.org/ant/2014/8-9/ant-v8-n9-p.pdf)）给 \(O(\sqrt u)\)，有限原孔及所乘的短平滑差帽只费常数或对数。分别把第二次与第一次 Cauchy 的根取回即 (4)。保守角值用两小素都 \(\le A^{.167492+o(1)}\)，\(P\ge A^{.227736+o(1)}\)，故最弱的第二零移指数为 \((.167492-.227736)/4=-.015061\)。这一幂省是**一次实际 k 模的同一真实 ℓ 和相对于 P**；不将 (2) 的方差幂与它相乘，也不把 \(\sum|b_c(k)|\lesssim M\) 的原合 k 费用抹去。\(u\mid n\) 的原 u 倒数退化，另留，不声称 (4)。真正的整 n、四钟原符号与 \(t e_t(-Z_c n\bar u)\) 的大合仍开。


## 三素：三个外素上的非奇异双线性归约

### 全部三个外素的倒数同时退出内表：整个真实 n 和任一预定真外 q 权到两份原双钟的非奇异加性双线性式

重起 clockfarey (1)、clockouterfull_sparse (1)–(3) 的实际四个高钟、原可积分实模式和真实独立色。\(c=ut,\ t=rb,\ C=NS,\ P=N/F,\ \mathfrak B=N^2S^5\)，\(X_u=-A/\ell,\ X_t=x\) 遍历 t 单位。原内输入确含四个 \(s_i,j_i\)，四钟贡献的真有号相位为 \(e_c(Xn/L)\)，\(T=s_1s_2,\ T'=s_3s_4,\ \beta=j_1s_2+j_2s_1,\ \beta'=j_3s_4+j_4s_3,\ L=TT',\ n=\beta T'+\beta'T\)，原共轭符号吸入每个 j。八素全异用原有限独立色分解，其他输入门同来源。本页给原带权有号量的**等价至小误差的整三轴新算子**，不声称该算子已过线，也不借一份另比较的正范随意删交。

#### 1. 外权能多宽

对每一实际 \(c,\ell,x\) 及整个乘积类 \(l=L(c)\in(\mathbb Z/c)^*\)，令 \(V_i(l)\) 为真四钟乘积在该类的有号贡献，\(i=(c,\ell,x)\)，含原有界 \(S/t,w(\ell/P)\)。允许再乘任一**事前已选定**的有界外标量 \(W(c,\ell,x,l)\)；不能在固定所有这些值后还依内 s,j 的未知分解。为得到第 3 节无额外内乘数的全双线性主核，重点取 \(W=W(c,\ell,b_*)\)，其中 \(b_*=-X/L(c)\) 是原真实单位，这允许任何给定的真最小既约分母 q 集、其真实 F 帽、全部原 q，以及实际 b* 与 q 的任意有界有号函数，均不要求平滑 k 短谱。依此次四表预选的 W 要在抽随机整数**之前**固定；可同时给有限份 W 选参，不给所有事后 W 一个统一参数。

给每个 \(i,l\)，W 是外量，故完整真 \(\chi(c)\) 检测后先取其模再按原满模稀 ℓ Gram (clockouterfull_sparse (1)–(3))，有
\[
 \sum_i\max_{l(c)^*}|V_i(l)|\lesssim
       \mathfrak B\,H^2/(SF),\qquad
 \sum_{l(c)^*}|V_i(l)|\lesssim S^4 .                                \tag{1}
\]
第一式可先在未乘 W 证明再用 \(|W|\le1\)，并不拿任意 ℓ 权去做 Kloosterman 完成。第二式由 clockfarey (4) 对各真实样本的原四个 j 钟先合、再各按 s 绝对求和；W 如依全部 \(l(c)\) 也不改这份上界。

#### 2. 每一 (c,ℓ) 匹配真实的整模 L，保一份实短 ℓ 和及两维共同整数参数

给每个真实 c 一个共同数位截距 \(Z_c\)（同 clockaffinephysical §2，7 个基 \(\lfloor A^{.1}\rfloor\) 的 c 数字），取独立公共整数 Y,V 与这些截距数位系数。写
\[
 J=\lfloor A^{.1000}\rfloor,\quad 1\le h\le J,\qquad
 z=z_{c,\ell,h}=Z_c+Y\ell+Vh\pmod c .
\]
这两个新整数索引 Y,V 不等于原 \(V_i=S/J_i\) 的短钟长。若 \(z\) 为单位，给每个 x 真实指定唯一完整单位类
\[
        l_z(x)= z\pmod u,\qquad l_z(x)=-x/z\pmod t.
\]
固定 \(c,\ell,x\)，\(z\mapsto l_z(x)\) 在整单位群确是双射（模 u 恒等，整个模 t 是单位反演乘 \(-x\)）。令
\[
 D_{c,\ell}(z)=c\,1_{(z,c)=1}\sum_{x(t)^*}V_{c,\ell,x}(l_z(x)),
 \qquad \mathcal T^\#=J^{-1}\sum_{c,\ell,h}D_{c,\ell}(z_{c,\ell,h}).
                                                                        \tag{2}
\]
故在均匀完整 \(z(c)\) 上其期望精确回到原 \((c,\ell)\) 的有号行，**用 c 而不是 \(\varphi(c)\)**，非单位抽层贡献为零。不将 \(x\) 与 L 分别独立挑。先用 \(\sup_z\sum_x |V_i(l_z(x))|\le\sum_x\max_l|V_i(l)|\) 一次，再用上述真双射及 (1) 第二式一次，有
\[
 \mathbf E_z |D_{c,\ell}(z)|^2
    \lesssim c\,t\,S^4\sum_{x(t)^*}\max_l|V_{c,\ell,x}(l)|.         \tag{3}
\]
这里 t 仅是剩下的 x 数，绝不再平方 c；原真实 ℓ 仍只数一次。

在理想两行完整 CRT 中，不同 c 在固定 Y,V 后由数位截距彼此双独立：对每个同时出现的 p，两组真实 c 的某一基数字之差小于 p 且非零，所以两个仿射系数向量在 p 线性独立。对相同 c，若 \(h\ne h'\)，则 \(0<|h-h'|<\min(u,r,b)\)，用 \(Z_c,V\) 的两个变量就使两个 z **对模整个 c 双独立**，不论 \(\ell-\ell'\) 是什么。仅同 h 需看真 ℓ 差：\((\ell-\ell',c)=1\) 时 \(Z_c,Y\) 仍给双独立；非等短 ℓ 差必小于 u，故坏对至多是 \(r\) 或 \(b\) 整除差（对角同计）。每真行的有序坏差度
\(D_*\lesssim1+P/R+P/B\)。协方差 Cauchy 和这个真实度给损一次；\(J\) 个同 h 块除 \(J^2\) 留 \(1/J\)。于是
\[
 \frac{\mathbf E|\mathcal T^\#-\mathcal T|^2}{\mathfrak B^2}
   \lesssim \frac{D_*}{J}\frac{C S^5}{\mathfrak B}\frac{H^2}{SF}
   =\frac{D_*}{J}\frac{H^2}{NF}
   \le A^{-.020857+o(1)}.                                            \tag{4}
\]
原 16 角上 \(\max(0,j_0+\eta-.166050)+2h_{\rm clk}-\nu-f\le .079142\)，\(h_{\rm clk}=\log_A H\) 不与整数 h 混用。有限箱实现可取所有共同随机整数于 \([A^{50},2A^{50}]\)；对每两行只比较 \({\rm lcm}(c,c')\lesssim C^2\)，固定个数坐标的全变差 \(O(C^2/A^{50})\)。即使逐对乘 (2) 粗界 \(O(c\,t\,S^4 A^{o(1)})\) 各一次及 \(O((C P J)^2 A^{o(1)})\) 个真实行对之和，误差也为任意所需当前负幂。绝不在所有 c 上同时 CRT 穷举。Markov 保例如 \(\mathfrak B A^{-.006}\) 幅且坏比例 \(O(A^{-.00885+o(1)})\)，可同时取 Y,V 为互异的大真素（密度 \(\gg(\log A)^{-2}\)）。不同色、有限外权及原共同可积实模式在根二范下先积分后选同一参数。

#### 3. 整个真 q 系数在外，两个真实双钟的三地矩阵无退化

给前述每个命中 z，在模 t 必 \(x=-zL\)，模 u 仍须 \(L=z\)。于是 \(b_*=-X/L\) 的两坐标为 \(A/(\ell z)\pmod u,\ z\pmod t\)，**均已由这份外 \((c,\ell,h)\) 确定**；令 \(\Gamma=-b_*\pmod c\)，三处全是单位。因而原整个 \(W(c,\ell,b_*)\) 可在合任何内四元组之前提出，包括原最小 q 选择与有界物理整 \(k\) 和；不把它按 \(\sum|b_c(k)|\) 付一遍。未命中 \(z\) 的真实局部零点只是 (2) 的外零权，不在非单位处虚构逆元。

仅对 \(L=z(u)\) 插 \(u^{-1}\sum_{v(u)}e_u(v(L-z))\)。\(x \in U_t\) 已按 \(x=-zL(t)\) 对每真正内 L **唯一**还原，不留第二个 t 门。于是 (2) 的全实际带权量成为
\[
 \sum_c \frac{t}{J}\sum_{\ell,h}w(\ell/P)\,\frac St\,
  1_{(z,c)=1}W(c,\ell,b_*)\!
  \sum_{v(u)}e_u(-v z)
  \sum_{\rm actual\ two\ double\ clocks}
        P_1(T,\beta)P_2(T',\beta')\,
             e_c\!\left(\Gamma(\beta T'+\beta'T)+t v TT'\right).
                                                                        \tag{5}
\]
两个 P 含原独立的真 s,j、实帽、\(\theta\) 与共轭方向；共同实变符号可积回。\(\Gamma\) 不依这两个输入。若另取起初允许的 \(|W(c,\ell,x,l)|\le1\) 但它并非上述 b* 外权，(4) 仍真，却须在 (5) 留下对 \(x=-zL(t)\) 或 \(L(t)\) 的真实依赖，不称一切 W 都成为外标量。式 (5) 原本的 \(c\) 反密度只由 u 加性检测抵去一份 u，剩 **t**；有号 \(e_u(-v z)\) 切勿遗漏。所有真实 n（包括任何外素处的零频）都在这个同一表上。矩阵为
\[
 (T,\beta)
     \begin{pmatrix}t v&\Gamma\\\Gamma&0\end{pmatrix}
     \binom{T'}{\beta'},\qquad \det=-\Gamma^2\in(\mathbb Z/c)^* .
\]
故三个外素同为真正非奇异的二维加性 Fourier 对，没有内 \(T,\beta\) 或 \(L\) 的倒数或剩下的 q 门。非奇异只给完整二维算子通常的范数 c，不给这些短且算术相关的真实 \(P_1,P_2\) 所需净幂省，也不取消反密度。(5) 是对任何指定外 q 族、包括原整个固定正宽顶带及其普通 n 主项的共同入口，而非全 q 或冻结目标的上界。


## 三素：完整输出 TT* 及实际第二包投影

### 真整三素双线性核的跨行签名：不同实际 ℓ 正交，同 ℓ 不同 h 的外 q 自相关及全普通行列式的联合净省

接 clockfullbilinear (1)–(5)，仍取其中 \(J=\lfloor A^{.1000}\rfloor,\ z=Z_c+Y\ell+Vh,\ \Gamma_u=-A/(\ell z),\Gamma_t=-z,\ b_*=-\Gamma\)。本篇外权 \(W=W(c,b_*)\) 任意事前有界，尤其含任一真外 q 清单、整个实际分母窗及其归一相位；它**不可另依 \(\ell\)**。\(w(\ell/P)\) 非负实短帽照原。有任何另加固定实模式，公共有界外相位可分别合回；不将会破坏下面短和的任意逐 ℓ 复系数硬带入。文末明确写回原尺度尚余的正指数。

#### 1. 不先对 v 取绝对；两真实输入包之间的 TT* 精确局部公式

将 (5) 的 v 有号合回真实 \(T T'=z(u)\)。对给定单端包 \(P(T,\beta)\)，把第二包暂视为完整输出 \(y'=(T',\beta')\in(\mathbb Z/c)^2\)。对 z 为单位的行，
\[
 (K_{\ell,z}P)(T',\beta')=
 \sum_{T,\beta} P(T,\beta)\,1_{TT'=z(u)}
                e_c\!\left(\Gamma(\beta T'+\beta'T)\right);
\]
其余 z 给零行。内包 \(T\) 仍是整个 c 的单位，\(\beta,T\) 都保真实整数及有界除数重。记
\[
 V_c=J^{-1}\sum_{\ell,h} w(\ell/P)\,
             1_{(z,c)=1}W(c,-\Gamma)K_{\ell,z}P .
\]
真实总幅取 \(\sum_c c(S/t)\sum_{y'} V_c(y')P'_c(y')\)，\(P'_c\) 按原真 \((T',\beta')\) 两钟聚合同余类；**c 的抽样反密度在此尚未计进 \(V_c\)**。

取两个原行和第一包内 \(T,\beta;\widetilde T,\widetilde\beta\)。在两个 K 乘积对全 \(T',\beta'\) 正交，\(\beta'(c)\) 先使 \(\widetilde T/T=\Gamma/\Gamma'\pmod c\)；两个 u 实门给 \(\widetilde T/T=z'/z(u)\)。结合 \(\Gamma_u z=-A/\ell\)，强迫 \(\ell=\ell'(u)\)，所以真实短区间上 **\(\ell=\ell'\) 字面等号**。此时 \(T'_u=z/T(u)\) 唯一；余下完整 \(T'_t\) 又迫 \(\widetilde\beta=(\Gamma/\Gamma')\beta(t)\)，无需 β 为单位。故净完整核等于
\[
 ct\ 1_{\ell=\ell'}\,1_{\widetilde T/T=\Gamma/\Gamma'(c)}
   1_{t\mid \Delta}\,
 e_u\!\left(-\frac{A}{t\ell}
              \left[\beta/T-\widetilde\beta/\widetilde T\right]\right),
 \quad \Delta=\beta\widetilde T-\widetilde\beta T.                   \tag{1}
\]
只有在此完整输出正范中才说两原 ℓ 正交；没有直接宣布原两份真实离散第二包也正交。T′ 在 t 的非单位亦属本正范，未以虚拟单位筛换成完整正交。

#### 2. 同 h 的真实稀 Gram 与不同 h 的真 q 自相关

主估计为
\[
 \frac{\mathbf E\sum_c\|V_c\|_{L^2((\mathbb Z/c)^2)}^2}
              {C^2 S P(SH)^2}
 \lesssim J^{-1}+C^{-1}+\frac{H^2}{N^2}+
                         \frac{H^2}{\sqrt N\,P}
 \le A^{-.025129+o(1)}.                                            \tag{2}
\]
同 h 的 \(K K^*\) 保留 \(T=\widetilde T(c),\ \beta=\widetilde\beta(t)\)。每个 \(c,\ell,h\) 的这个**尚未展开的行范**非负，其 \(1_{(z,c)=1}|W|^2\) 可在该正量上取统一上包；再按 \(|w|^2\) 的光滑正上帽合 \(\ell\)，才援引 clockouterfull_sparse (1)。具体除其 \(t\varphi(c)\) 完成系数后有真 \(\lesssim C P(SH)^2\) 的配对与短和，乘 (1) 的 \(ct\lesssim C S\)，\(\sum_h J^{-2}=J^{-1}\)。此处未对已展开的有号 ℓ 拿任意依 z 的权做倒数完成。

同 ℓ 不同 h 的 \(z,z'\) 在两行完整概率空间是均匀独立模 c（\(h-h'\) 是三个真素的单位）。给内数据定 \(\lambda=\widetilde T/T(c)\)，在 \(t\mid\Delta\) 后，若 z 是单位，则所需 \(z'_u=\lambda z_u,\ z'_t=z_t/\lambda\) 只有**一个**真 z′。且 \(b_* / b_*'=\Gamma/\Gamma'=\lambda\) 于完整 c。在固定 \(\ell\) 后 \(z\mapsto b_*=(A/(\ell z)(u),z(t))\) 为单位群上的双射。因此 (1) 的外概率权准确是
\[
  \frac{\varphi(c)}{c^2}\ \mathbf E_{b\in(\mathbb Z/c)^*}
                 W(c,b)\overline{W(c,b/\lambda)} .                  \tag{3}
\]
不把两个相关的 W 随便丢到已合 \(\ell\) 的外面。恰因 (3) 内相关只依 c、\(\lambda\)，不依 ℓ，所以其模最多 1 的部分可**在真实短 ℓ 已合后**使用。每份 \(\ell,\ell'\) 的外帽变为 \(|w(\ell/P)|^2\)，保同一真符号 (1)。

* \(\Delta\ne0,\ u\nmid\Delta\)：真 \(t=rb\mid\Delta\) 只给除数多模及常数多槽次序；u 可全 \(O(N)\) 个。真实倒数系数非零，短和 \(\left|\sum_\ell |w(\ell/P)|^2 e_u(-A\Delta/(t\ell T\widetilde T))\right|\lesssim\sqrt N\)，由光滑 Poisson 到 u 和真正一阶极点的 Weil 界。所有两份输入有 \(\lesssim(SH)^4\) 组。去掉公共 \(ct\) 后，合计至多 \(\lesssim N^{3/2}(SH)^4/C\)，相对于 \(C P(SH)^2\) 正是 \(H^2/(\sqrt N P)\)。
* \(\Delta\ne0,\ u\mid\Delta\)：现在 \(c\mid\Delta\) 读除数，只用原 \(P\)；同上相对 \(H^2/N^2\)。
* 真整 \(\Delta=0\)：每 c 的两包对 \(\lesssim(SH)^2\) 由 clockouterwhole §3 的真实 \(e=(\beta,T)=(j_1,s_1)(j_2,s_2)\) 平均。确 \(T_* =T/e\) 后 \(\widetilde T=T_*\tilde e,\tilde e\asymp e\) 至多 \(O(e)\) 选且给 \(\widetilde T,\widetilde\beta\) 真表示只有除数重；合第一包 e 用 \(\sum_j(j,s)\ll H\tau(s)\)。两频真实有号、\(\beta\ne0\)，不假所有 j 与 s 本原。此档相对于上述标尺为 \(1/C\)。

不同 h 共至多 \(J(J-1)\) 对，除 \(J^2\) 不再涨 J。\(2\log_A H-\nu/2-\log_A P\) 16 角最大 \(-.025129\)，其余三档更负。有限共同整数箱 \([A^{50},2A^{50}]\) 与理想两行的差逐对 \(O(C^2 A^{-50})\)；本式所有输入/行/输出及权的平凡上包均多项式大且总次数远小 50，照前稿即可。可同时选参数使 clockfullbilinear (4) 的原传输有小幅误差，并使本全输出平方范相对标尺 \(\le A^{-.020+o(1)}\)（Markov 坏比例保负幂），包括 Y,V 同取真素及原共同可积实模式。由 (2) 对真实允许的 W 的这种净省在整个普通频域，而不是人为只算若干 \(\Gamma\) 或 \(\lambda\)；但它是**完成输出范**内的净省。

#### 3. 真实第二包不能全扔：已有稀 ℓ 的输出投影及剩下的真实差距

完整 \(\mathcal V_c\) 在每个给定 \(T'(c)\) 及 \(\beta'_t\) 作为 \(\beta'_u\) 的函数，只含
\[
       e_u\!\left(-\frac{A\beta'}{t\,\ell T'}\right),\qquad
          \ell\in {\rm supp}\,w(\ell/P).
\]
这是从 \(TT'=z(u)\) 和 \(\Gamma_u z=-A/\ell\) 得出，即便 h 或 q 权全变亦真。每个真 \(T'_u\) 单位，短 ℓ 注入，所以只须把真实 \(P'_c\) 投到这些频率（按是否取 Hermitian 配对用共轭谱）。其能量恰为 \(u^{-1}\) 倍合这些 \(\ell,T'(c),\beta'_t\) 的真 \(\left|\sum_{\beta'_u}P'_c e_u(-A\beta'/(t\ell T'))\right|^2\)。可取光滑正罩帽在整原 ℓ 支为 1 后再用 clockouterfull_sparse (1)；这给
\[
        \sum_c\|\Pi P'_c\|_2^2\lesssim (P/N)\,C(SH)^2.             \tag{4}
\]
因此不能把 (2) 的负指数当作原 \(\mathfrak B\) 的负幅。从 (2),(4) 单纯跨 c、全输出 Cauchy，并保原 c 反密度，对归一 \(\mathfrak B\) 仅给基线
\(P H^2 [J^{-1}+C^{-1}+H^2/N^2+H^2/(\sqrt N P)]^{1/2}\)（在均方或取期望根意义；挑参数留余量只会稍差）。原 16 角最高仍为 \(+.555468\)。需要使用第二包比此 ℓ 频率投影更深的真实四素/双短 j 算术，或同时保持两张包的有号配对；完成范的净省不是 31.16 已过线。


## 第一盒：真实 p 主槽补偿与两处 w 同位

### 原双 Poisson 三差中的整个 p 负均值可消去；两处 w 同位的全部真边

本稿从 (599′)–(604′) 的同一纯 t 加性正振幅继续，没有先对稀疏谱图 (598′) 切边。\(c=pw,\ w=\xi u,\ K=tH,\ D=GR,\ L=R/H,\ X=c/H\)，真内素 \((s,t)\)。\(j,k\) 均 c 单位且 \(k,e\) t 单位，绝不强制 \(t\nmid j\)。原 \(1/\varphi(p)\) 在外、真 \(h_c\) 继续。

#### 1. 人工补一个 p 主槽，独立重付而非套用主 Gauss

(602′) 的每个真 \(\chi\ne1(p)\) 先将 \(\chi(stw^2)\tau_p(\chi)^2/p\) 这份模一数吸收到各 \((s,\chi)\) 分量的无影响相位；它与 \(\omega,z\) 无关，平方及各平均均不变。于是每槽真系数模长外因是
\[
       C_{c,t}=H^2 N Xp/(c^2t)=H Np/(ct).
\]
在这一正范**另添**一个同模长 \(C_{c,t}\) 的独立槽，里面 \(\bar\chi(jk)=1\)，但仍保 \(p\nmid jk\)。它不是 \(\tau_p(1)^2\)，也不是原源在 \(m=0\) 的一次重复计算。证明这个人工槽对每 \(\omega,z\) 已小后，才可在新比较用完整 \(\chi(p)\) 正交。

对给定真 \(j,s,t,z\)，令 \(b_0=p^2st/(zj)(w)\)。在 k 非单位按 0 延拓 \(F(k)=\mathcal K_w^{\rm pr}(b_0/k)\)。其标准加 Fourier 系数在单位 h 是
\[
  \frac1w\sum_{k(w)}F(k)e_w(-hk)
   =\frac1{\varphi(w)}\sum_{\beta\ {\rm pr}(w)}
                      \tau_w(\beta)\beta(b_0 h),                    \tag{605′}
\]
在任一当地 \(h=0(\rho)\) 则**精确为零**。理由是 \(\sum_k\bar\beta(k)e_w(-hk)=\beta(-h)\tau_w(\bar\beta)\)，本原复 Gauss 满足 \(\tau_w(\beta)^2\tau_w(\bar\beta)=\beta(-1)w\tau_w(\beta)\)。两地 CRT 的 \(\tau_w(\beta)\) 与 \(\beta(b_0h)\) 乘子保留；各单位 locals \((\rho-1)^{-1}\sum_{\beta_\rho\ne1}\tau_\rho(\beta_\rho)\beta_\rho(B)=e_\rho(\bar B)+1/(\rho-1)\)。故 (605′) 绝对一致为 \(O(1)\)，非 \(O(\sqrt w)\)。

固定每真 \(e\ne0\)。原 \(\hat W(k/K)\) 加性完成，在 h 位给 \(O(K(1+K\|h/w+e\overline{\omega s}/t\|)^{-2})\) 的周期尾；\(h/w\) 步 \(1/w\)，和 h 至多 \(O(K(1+w/K))\ll K\)。这里 \(K=tH\) 的下端 .371730 大于 w 的上端 .350110；所有真实实模式的 Schwartz 常数被同一可积包络承担。这个完成只先补 p、t 两孔，w 非单位依然是上述 F 自己零值。修回 \(p\mid k\) 或 \(t\mid k\) 的实际软窗和：逐点 \(|F(k)|\ll\sqrt w\) 由 (601′) 的两枚素 Weil，带衰减后孔至多 \(O(1+K/p+K/t)\) 权重，两商均 \(\gg1\)、\(\sqrt w\ll t,p\)，故这份也 \(\lesssim K\)。e 的列长度 L。真实 \(b_{u,c}\) 原二矩 (401′) 点态 \(\lesssim R\)，于是
\[
 \left|\sum_{j,k,e\ \rm true} b_{u,c}(j)\hat W(k/K)V(e/L)
          F(k)e_t(ke/(\omega s))\right|
       \lesssim K L \sqrt{DR}=K L R\sqrt G .                       \tag{606′}
\]
(605′) 的相位随 j 变，但 (606′) 在每 j 先得一致界，未共同选择某个 h，更未猜测真素 s 的相消。

给人工槽乘 \(C_{c,t}\)，平方外只除一个 \(p-1\)，再合 \(O(R^2)\) 真 q、除该 c 的原 \(pN^2R^2\) 标尺，得
\[
   \frac{O(R^2)}{p}\,
       \frac{(HNp/(ct))^2(KLR\sqrt G)^2}{p N^2 R^2}
      \lesssim \frac{G H^2 R^4}{c^2}
      \le A^{-.026110+o(1)} .                                     \tag{607′}
\]
指数 \( .047760+2(.172660)+4(.200060)-2(.609715)=-.026110\)。逐 c、每个 t 单独界，也对共同 \(z_c\) 及可逐 t 选的 \(\omega_t\) 一致，原 \(h_c\) 照加。人工槽与原 \(\chi\ne1\) 槽正交，是**正平方加项**。因此原定点及任何非空正平均上都至多加这同一软界，三差的有号改变量也由八份正上界付。把真槽与人工槽共同取完整正交后，由于所有 \(jk,j'k'\) 确为 p 单位，精确只剩
\[
         \frac1{p-1}\sum_{\chi(p)}\bar\chi(jk)\chi(j'k')
                ={\bf1}_{jk=j'k'\ (p)} .                           \tag{608′}
\]
不再有 \(-1/(p-1)\) 背景；这来自 (607′) 的实支付，而不是未经估计将从前的负标量猜作可删。t 核仍是 (604′)；w 两个中心依然在真正 Kl 产品上。

#### 2. 付两处 w 都同位的全部边，不称一处同位也消失

写 \(n=jk\ne0,\ n'=j'k'\ne0\)。若同时在 ξ、u 两处 \(n=n'(w)\)，加 (608′) 是 \(c\mid n-n'\)（含真整数 n=n′）。此筛只依整数 j,k,j′,k′、c，不依 e、ω 或共同 z。两地的实际 Kl 乘积及其均值的差均只需绝对 \(O(w)\) 合因；即使当地两输入相同，也不是将有波动的 \(S_\rho^2\) 误认常数。

最直接对 (604′) 的 t 核用 \(\le2\)、\(\ll L^2\) 个 e,e′。每有号 n 的 jk 表示至多除数级，\(Q_n=\sum_{jk=n}|b_j\hat W(k/K)|\) 的二范平方 \(\lesssim KR\)；每 c 类在真实长度 \(DK\) 的整 n 占位 \(\lesssim1+DK/c\)。经两端模式的 Cauchy，归一 \(\lesssim HR^2(1+DK/c)/c\le A^{-.026110+o(1)}\)。

还可保持同一 t 整平均，再多省一个 L。对实际固定 q、各单位 \(\omega\)，定义
\[
 \Lambda(k)=\sum_{e\ne0} V(e/L)e_t(ke/(\omega s)).
\]
\(K/t=H\gg1,\ L\ll t\)，每 t 周期完整 Parseval 恰付 \(O(tL)\)，故 \(\sum_k|\hat W(k/K)\Lambda(k)|^2\lesssim KL\)（有单位门时在非负平方外放大）。新 \(Q_n=\sum_{jk=n}|b_j\hat W(k/K)\Lambda(k)|\) 遂有 \(\sum_n Q_n^2\lesssim RKL\)。因为 \(c\mid n-n'\) 与 e 无关，可以先把整个 (604′) 合回原真实 \(\Lambda(k)\overline{\Lambda(k')}-H_t[\Lambda(k)\overline{\Lambda(k')}]\)，再对定点和平均分别用相同的二范；模 t 同位项在这差里本已为零，没在已切有号子和上额外放大。两个 w 差各一正平均与原项，有限项都保 \(O(w)\)。合真 q、以原 \(C_{c,t}^2w/(pN^2R^2)\asymp H^2/(cR^4)\) 归一后
\[
 \frac{|\,\text{两处 w 同位的整个新三差}\,|}{pN^2R^2}
   \lesssim {H^2\over cR^4}\,R^2(1+DK/c)RKL
   \asymp {H^2R\over c}(1+DK/c)
   \le A^{-.053510+o(1)}.                                         \tag{609′}
\]
为原每 c 实标尺，\(D K/c\) 最坏至 \(A^{.010825}\)。所得剩余可**同时**要求 \(0\ne jk-j'k'\in p\mathbb Z,\ w\nmid jk-j'k',\ t\nmid ke-k'e'\)，保真 s,t 与两地实际 Kl 中心、真实 t 加性波及 \(+1/(t-1)\)。至少一处 w 真不同，不要求两处都不同；尤其整单处碰撞及其余双异主交仍未估。不是把不同谱比较 (598′) 的高响应删筛生硬装到本物理筛内。

## 第一盒：三处全加性中心的真素倒数核

### 同一真实定点的三个全加性平均：消净 p/t 的常背景与 w 的地方常数，原内素只留一个真倒数相

从 (599′)–(608′) 的新完整正平方重来，不先截有号边。\(c=pw,\ w=\xi u,\ M=wt,\ X=c/H,\ K=tH,\ L=R/H,\ D=GR\)。\(\chi(p)\) 已包括 (607′) 已独立付的人工槽，故 \(p\mid n-n'\) 才有正交，\(n=jk\ne0\)。所有模糊的原非单位 j、k、e 项仍是零。

#### 1. 最后一枚 t 的非振荡背景来自何处，怎样消去

令 \(\zeta=\omega^{-1}\) 在 \(\mathbb F_t^\times\) 上，(602′),(603′) 之后只剩纯 \(e_t(\zeta ke/s)\)；用此同一公式在 \(\zeta=0\) 插入一份新振幅。暂保 (601′) 两个原本原 Kl 核与 \(z_\xi,z_u\) 单位。真 \(\chi\ne1\) 在新 \(\zeta=0\) 的振幅，**精确**是 (603′) 所估虚常量的 \(t-1\) 倍；全加性 Haar 中但占 \(1/t\)，平方相对付款
\[
  \frac{(t-1)^2}{t}\,\frac{O(1)}{t L Z}\ll (L Z)^{-1}
      \le A^{-.087045+o(1)} .                                      \tag{610′}
\]
是对每个 t 的原正权合 c 账，不声称原源六矩逐 c。人工 χ 槽 (605′),(606′) 对任意实加性移一致，包括零移，故 (607′) 在这一槽也可用。原 \(H_t^\times\) 与新的 \(H_t^+\) 作用于同一定点振幅延拓的平方，严格 \(H_t^+=(t-1)H_t^\times/t + [\zeta=0]/t\)。含 t 与任意其它正平均都因上述对真 \(z_c\) 的一致合 c 上界已付；不是从 (604′) 的已切有号边直接取消 \(1/(t-1)\)。

#### 2. 补两处 w 地方常数和全加性 z 零行：最紧单 ξ 零严格过线

当 z 单位时，(601′) 两因已可真写成
\[
 \prod_{\rho\mid w}
 \left[S_\rho\!\left(1,\frac{z_\rho n}{p^2 s t(w/\rho)^2}\right)
                                 -\frac1{\rho-1}\right].
\]
先在单位定点将每个地方括号换成**普通的** \(S_\rho\)，需整幅重付所补各 \((\rho-1)^{-1}\) 及交；接着才以上述普通 S 在 \(z_\rho=0\) 的值 \(-1\) 延拓，绝不把先前 b 的逆在零处硬算。设某非空缺素集的积 \(d\mid w,\ d>1\)。以下母估同时用于单位下补常数与在全加性 Haar 中多零的各交，在任意其余 z 下有效。缺素的常数乘积记作 \(a_d\)；其余短 Kl 乘积绝对值 \(\ll\sqrt{w/d}\)，真实外 s,t 未改。

固定 q 与各非零 \(\zeta\)，令 \(\Lambda_\zeta(k)=\sum_{0\ne e}V(e/L)e_t(\zeta ke/s)\)，由 \(K/t=H\gg1\) 有 \(\sum_k|\hat W(k/K)\Lambda_\zeta(k)|^2\lesssim KL\)。当 \(\zeta=0\) 时只给 \(KL^2\)，若在 \(H_t^+\) 中则乘 \(1/t\) 后 \(\ll KL\)。每 \(n=jk\ne0\) 的整有号除数给 \(Q_n=\sum_{jk=n}|b_j\hat W(k/K)\Lambda_\zeta(k)|\) 的 \(\sum_n Q_n^2\lesssim RKL\)（同样可按 \(H_t^+\) 平均）。**完整 p 正交先在该正幅使用**，模 p 每类原窗 \(\lesssim1+DK/p\)，缺 d 的其它系数在真取绝对后可放掉相位。用 (607′) 相同 \(C_{c,t}=HNp/(ct)\)、合 q 或逐 q 除 \(pN^2\)，得缺 d 比率
\[
    \lesssim \frac{H^2 R}{c}\left(1+\frac{DK}{p}\right)
                                      \frac{|a_d|^2}{d}.            \tag{611′}
\]
当 \(\zeta=0\) 固定未加权，上式须再付 L；不把这种逐零点上界误作同非零点，在它的 \(H_t^+\) 权 \(1/t\) 内足够。普通 Kl 的 Weil 在 \(z_\lambda=0\) 即 \(-1\) 也成立。

补常数时 \(|a_d|\lesssim1/d\)，最紧 \(d=\xi\) 的原平方收益 \(\le-.153595\)。全加性 z 坐标的零行中恰有 d 所含地方为零，此时 \(a_d=(-1)^{\nu(d)}\)，出现的真实权 \(\prod_{\rho\mid d}1/\rho=1/d\)，因此税只剩 \(1/d^2\)。数值
\[
  2h+r-\log_A c\le -.064335,\quad
  \log_A(DK/p)\le .360590,\quad
  -.064335+.360590-2(.149950)=-.003645.                            \tag{612′}
\]
其中 \(d=u\) 最多 \(-.103375\)，\(d=w\) 更小；多处零同时发生只用一次真实的 \(1/d\)。若还在 t 零行则上面注明的额外 \(L/t\ll1\)。补单或双地方常数在先前单位比较中取根三角后，再用正平均延拓。具体地，对任意非空加性平均子集 S，按 S 中每个 w 坐标为单位或零分解；全非零 part 是 (590′),(599′),(603′),(607′),(610′) 同对象且已重付常量的正比较，其余各行由 (611′),(612′) 按实际正权支付。在不含 t 的平均处 \(\zeta=1\)，含 t 时用 \(H_t^+\)。仍保 \(H_\xi\) 原固定 \(p,\xi\) 合 u 的规则和统一 \(h_c\)，不将原源六矩称逐 c。这样单位定点的充分条件可在三个**完整有限加性群**的同一新平方上写 \(\prod_{i=\xi,u,t}(I-H_i^+)L'\)。七个非空平均仍付；不将三差的任意子表称作正的。

#### 3. 真三地原始加性频和真实内素倒数和

在每个普通未归一 \(S_\rho\) 打开真正的 \(h_\rho,h'_\rho\in\mathbb F_\rho^\times\)；两端既保 \(e_\rho(h_\rho-h'_\rho)\)，且共同 z 位的核为
\[
 e_\rho\!\left(\frac{z_\rho}{s\,p^2t(w/\rho)^2}
            \left(\frac n{h_\rho}-\frac{n'}{h'_\rho}\right)\right).
\]
因此完整加性均值后，若 \(n/h_\rho=n'/h'_\rho(\rho)\) 就严格为零，否则仍是上式，**没有常背景**。t 位同样 \(ke=k'e'(t)\) 时为零，否则仅 \(e_t((ke-k'e')/s)\)（真 \(\zeta=1\)）。在这些三处非同支、原 z 单位定点上，s 的全部有限相精确合为
\[
     e_M(B\bar s),\qquad (B,M)=1,\quad
     B\bmod\rho=\frac{z_\rho}{p^2(w/\rho)}
                  \left(\frac{n}{h_\rho}-\frac{n'}{h'_\rho}\right),
       \quad B\bmod t=w(ke-k'e').                                  \tag{613′}
\]
因为 CRT 由当地 \(e_\rho(b_\rho\bar s)\) 合并时 \(B\bmod\rho=(M/\rho)b_\rho\)。外 \(e_\rho(h_\rho-h'_\rho)\)、真 \(b_{u,c}(j)\)、\(\hat W(k/K),V(e/L)\) 及两端共轭全保。按 (596′) 配对实帽后，真内素响应恰为
\(\sum_{s\ \rm true,\ s\ne t,\,(s,c)=1}a_{\alpha,c,t}(s)\overline{a_{\alpha',c,t}(s)} e_M(B\bar s)\)；权可依模和模式，不依 j,k,e,h。只有 p 完整输出给 \(p\mid n-n'\)。若要再去 \(w\mid n-n'\)，须在本新母重做 (609′)：该筛独立全部 z、ζ，普通 S 仍受同一个 \(O(\sqrt w)\)，完整 t 平均零行 \(KL^2/t\ll KL\)，所以同一 \(-.053510\) 正确。\(w\nmid n-n'\) 不等于每处 w 输入差都非零；原每处真强制的是 \(n/h_\rho\ne n'/h'_\rho\)。本稿给全真实三波的精确有号降式、没有给普通 \(B\) 之合过线。

## 第一盒：真实素倒数的高响应有号图

### 真三波素倒数响应的合模六矩与整个高响应物理图

用上一稿 (610′)–(613′) 的**同一**全加性正比较：完整 p 槽、普通两地 Kl、t 的单一纯加性核。此稿与 (598′) 的乘法角色商大响应不同；这里直接估实际频率 \(B\) 给出的内素倒数相。以下 \(\mathfrak M\asymp w t\asymp \xi R^2\) 为新公共模尺度，不是旧占位 \(c/H^2\)。三地真素均不同。以下比较在原足尺寸的合模软标尺，不给自选稀模集合相对它自己的总规模的逐模断言。

#### 1. 固定一个真 p 的所有三素模；真实素数是关键

固定任意一对共同可积的实模式 \(\alpha,\alpha'\)，及 p。真实有界 \(a_s=a_{\alpha,c,t}(s)\overline{a_{\alpha',c,t}(s)}\)（可含原外 s,t 权）准许随 \(\xi,u,t,p\) 和模式变化，不随真实 e,j,k,h、加性频 \(B\) 变化。记
\[
 P_{p,\xi,u,t}(B)=\sum_{\substack{s\asymp R\ \mathrm{true\ prime}\\
                           s\ne t,\ (s,c)=1}}a_s e_{\xi u t}(B\bar s).
\]
定 \(\xi,u,t\) 后在所有 \(B\bmod M,\ M=\xi u t\) 上用完整加性正交；只在正矩上放宽到含非单位 B。开六枚实际素数，非对角命中迫
\[
 M\mid T=\sum_{i=1}^6\epsilon_i\prod_{j\ne i}s_j,\qquad
        (\epsilon_i)=(1,1,1,-1,-1,-1).
\]
分母全 M 单位。\(T\ne0\) 时 \(|T|\ll R^5\)，给定真六元组只有除数级 M 能命中，M 的 \((\xi,u,t)\) 有序真分解亦至多除数级（u,t 可互换不偷分）。此计数没有假设不同 M 权一样，在各模正交展开后对系数只用同一 \(O(1)\) 包络。\(T=0\) 是六个真有理倒数的相等；将各**不同**素分母先合、再清不同素之积，模该素得它两侧的计数差须被它整除，所有真素 \(>3\)，因此两边三元素多集相同，仅 \(O(R^3)\) 个真六元。共有 \(\lesssim\mathfrak M\) 枚模标签，且 \(\mathfrak M\ll R^3\)。故
\[
  \sum_{\xi,u,t}\sum_{B(M)}|P_{p,\xi,u,t}(B)|^6
     \lesssim \mathfrak M(R^6+\mathfrak M R^3)\ll\mathfrak M R^6.
                                                                   \tag{614′}
\]
这是**合真正三个模素**的估计，不是定 \(M\) 的命中均匀性。若某个模因相位选择而具有极高响应，完全允许。设 \(D_{p,M}\) 为当前具体有序标签的真三地单位 \(B\) 中 \(|P|\ge R A^{-\delta}\) 的个数。则 \(\sum_{\xi,u,t}D_{p,M}\lesssim\mathfrak M A^{6\delta}\)，没有宣称逐 M 同上界。

#### 2. 每个真 c,t 的同频对角，以一枚 t 的正确份额支付

按 (602′),(608′),(613′)，先将 \(n=jk\) 的 p 剩余类记作 \(m_0\)（不要与原物理 m 时钟混淆）。这是完整 \(\chi(p)\) 正交的真实分色。对单个实模式定义加性的两 w 和一 t 源标签
\[
 \ell_\rho=\frac n{p^2 t(w/\rho)^2 h_\rho}\pmod\rho,\quad
 \ell_t=ke\pmod t,\qquad h_\rho\in\mathbb F_\rho^\times .
\]
\(\ell=(\ell_\xi,\ell_u,\ell_t)\)。将所有真实 \(j,k,e,h_\xi,h_u\) 按 \((m_0,\ell)\) 汇入 \(U_{m_0,\ell}\)，系数为 \(b_{u,c}(j)\hat W(k/K)V(e/L)e_\xi(h_\xi)e_u(h_u)\)，两端分开、原单位门与实帽全保。它独立内素 s；s 系数仅 \(a_{\alpha,c,t}(s)\)，s 位相仅在各局部输出坐标中同乘 \(\bar s\)。在完整三加性 Haar，固定任一真 s 的相乘都是置换，故该正幅的同频对象恰为 \(C_{c,t}^2\sum_{m_0,\ell}|U_{m_0,\ell}|^2\)，其中 \(C_{c,t}=HNp/(ct)\)。若需把双 w 同 \(n\) 的交独立重付，另将每向量按 \(v=n(w)\) 分成 \(U_{m_0,\ell,v}\)。

对任意当地单位输入 n,n′ 和同一非零倍数 b，普通未归一 Kl 在完整 \(z(\rho)\) 的真 Gram 是
\[
 \frac1\rho\sum_z S_\rho(1,z b n)\overline{S_\rho(1,z b n')}
 =\begin{cases}\rho-1&n=n'(\rho),\\-1&n\ne n'(\rho).\end{cases}
\]
确由 \(n/h=n'/h'\) 只剩一份单位 h，并在它上合 \(e_\rho(h-h')\)。按真正单位输入标签，这个矩阵是 \(\rho I-\mathbf1\mathbf1^*\)，正且 \(\preceq\rho I\)。两处矩阵的真正张量积 \(\preceq w I\)；先按 \(m_0\) 及 w 输入聚合再用，因此只要求 \(jk=j'k'(c)\) 的正类占位，不对单项有号负常量作单调。若按 v 分色，每 v 的同一上界仅涉及自己的那些 n，合 v 仍只算同一 \(n(c)\) 族一次。

在每真正固定 \(c,t\) 上，取一个 s 因子的上包 \(O(R)\)（并非所有 \(t,s\) 的 \(O(R^2)\)）。依上述 w Gram 后，给定 ζ 真实 t 波 \(\Lambda_\zeta(k)=\sum_e V(e/L)e_t(\zeta ke/s)\)，完整 ζ 平均让 \(\sum_k|\hat W(k/K)\Lambda_\zeta(k)|^2\lesssim KL\)（此语指先平均的非负和）。\(Q_n\) 的原二范、\(n(c)\) 的 \(1+DK/c\) 占位如 (609′)，正式得
\[
 \frac{R C_{c,t}^2}{R pN^2}
     \sum_{m_0,\ell}|U_{m_0,\ell}|^2
 \ \lesssim\ \frac{C_{c,t}^2}{pN^2}\,w(1+DK/c)RKL
 \ \asymp\ \frac{H^2 R}{c}(1+DK/c)\le A^{-.053510+o(1)}.          \tag{615′}
\]
同式若将左求和改成 \(\sum_{v,m_0,\ell}|U_{m_0,\ell,v}|^2\) 仍真。左右的 \(R pN^2\) 是**固定一枚 t** 的原账份；与先前 (597′) 合 c 本征对角不同，这个 \(-.053510\) 对每真正 \(c,t\) 一致。出现 \(e=0\) 或任意 k 非单位时都不得人为新补，ζ=0 只有经自己的 \(1/t\) 纳入。

#### 3. 实际高响应的图与同色交可兼付，低响应有号主和仍开

在给定 p 与有序 \(\xi,u,t\) 的实际单位定点，(613′) 的 CRT 标量 \(B\) 是 \(\ell-\ell'\) 经三个可逆定倍、CRT 得到。因此给 \(\ell,B\)，至多一个 \(\ell'\)；反向同样。另有同一 \(m_0\) 标签，真实 \(\gcd(B,M)=1\) 恰要求三处输出真差非零。于是全部高响应 \(B\) 给每个 \((m_0,\ell)\) 入/出度至多 \(D_{p,M}\) 的实际有向图。在它上对已合原 s 的系数用 \(|P|\lesssim R\)；这份 R 是替换 (615′) 的 \(R\)，不是再乘 R。边 Cauchy 只付一次入出度的几何平均；两实模式账用几何均值，完整单 t 的已计原比例为 \(\lesssim D_{p,M} A^{-.053510+o(1)}\)。如还须保 \(w\nmid n-n'\)，先算整个高图，再在每个真 \(v=n(w)\) 颜色上算该高图，后者由 (615′) 分色版同样支付；二者相减才得到异色上的高图。并非在非正子图上直接删 w 同位对。w 同位的所有边在当前普通 S 与三加 Haar 表先另由 (609′),(613′) 的原复算控制。

最后固定 p 合真 \(\xi,u,t\)，每项有**逐 \(c,t\)** 的 (615′)，故可以用 (614′) 的真实合度数；再合 p 及原 \(h_c\) 正外权。各真盒 \(RpN^2 h_c\) 同尺度，全模预算为 \(O(\#p\cdot\mathfrak M\cdot RpN^2 h_{\rm box})\)（真素标签对数稀度只进软损），即 (590′) 原 \(\sum_c cR^2\) 软尺度；若另外选极稀 c,t 子集不可改分母称逐稀集相对界。实模式对可在其共同可积包络下分别作此估计再积分。故在 \(\delta=.008\) 时
\[
  \frac{|\,\text{原三地活跃且全部真实大 }\ |P(B)|\ge R A^{-.008}
              \ \text{的有号部分}\,|}{\sum_c cR^2}
   \ \lesssim\ A^{-.053510+.048+o(1)}
   =A^{-.005510+o(1)} .                                           \tag{616′}
\]
亦可同时要求 \(w\nmid n-n'\)。真硬余件现在可取 \(0\ne n-n'\in p\mathbb Z,\ w\nmid n-n'\)，三处实际加性差都非零、每对共同实模式仍保 \(e_\xi(h_\xi-h'_\xi)e_u(h_u-h'_u)\) 等符号，且真实内素倒数响应 \(P_{p,\xi,u,t}(B)\) 在该模式上 \(<R A^{-.008}\)。这无条件付款的是所有大响应的**物理**子和，不是说对每一 B 的响应都有幂省，也不能据许多小响应的点态界宣布全有号主项过线。

## 第一盒：两种原整数短比

### 真三非零物理波：两侧任一原整比够短时全付，保原两个 g 帽和典型 w 异位

回到 (610′)–(613′) 全加性父；按 (609′) 在这一父再去 \(w\mid n-n'\)，其中 \(n=jk,\ n'=j'k'\)，已由人工 p 槽强迫 \(p\mid n-n'\)。以下全体估计在真正的 \(0\ne n-n'\) 和整 t 非同位上；不先施 (616′) 的高 B 边掩膜。本稿的实方向是原 j,j′ 或 k,k′ 的**整数约分比例**，不是有限群内另选的好近似。所有 s,t 为原真互异两内素，逐 q 亦允许估；z 为原单位定点，\(\zeta=1\)。不同的配对实模式两端分别取，其帽的共同有限 Sobolev 常数由原可积包络支付。

#### 1. 每个素上的真正中心 pair trace，含同输入与所有加 Fourier

在 (613′) 开 h 之前，取同一全 \(z_\rho\) 真均值，规范掉每处一份 \(\rho\)（两处总 w）。对于真单位输入 \(n,n'\)，当地是
\[
 F_\rho(v)=\frac{
 S_\rho(1,b_\rho n(v))\overline{S_\rho(1,b_\rho n'(v))}
          -\{\rho{\bf1}_{n(v)=n'(v)(\rho)}-1\}}{\rho},\qquad
 b_\rho=\frac{z_\rho}{p^2 st(w/\rho)^2}\ne0 .
\]
这里 \(v\) 将为同一真整线参数，两输入是同斜率、非零斜率的真仿射式；差在全 v 上固定。仅 k、k′（或 j,j′）各非零的 w 类保，给 \(F_\rho\) 乘这些至多两根的删除孔，之后按周期延拓。

所有加频 \(h\in\mathbb F_\rho\) 一致有
\[
    \left|\sum_{v(\rho)} F_\rho(v)e_\rho(hv)\right|\ll\sqrt\rho .
                                                                    \tag{617′}
\]
若两仿射式不同，两个 PGL₂ 元确不同（同非零一次斜率、截距不等，各自的零点也不同），各出现一次；偶秩 2 的归一 Kl₂ 实自对偶、二元组 normal。用 Fouvry–Kowalski–Michel, [A study in sums of products, Cor. 3.3](https://people.math.ethz.ch/~kowalski/sums-of-products.pdf)，对包括 0 的全部加频得上界。所减常数在此只是 \(-1/\rho\)，两个根删除和本地约定对零处的差每处 \(O(1)\)。若两输入模 \(\rho\) 全同，非零 h 仍由该推论的 **h 非零即可** 条件得到（减去的常量只在有限孔有 \(O(1)\)）；零 h 时不套 normal，而以 \(\sum_{x(\rho)}|S_\rho(1,x)|^2=\rho(\rho-1)\)、\(S_\rho(1,0)=-1\) 精算。在留下的单位 x 中，减 \((\rho-1)\) 后全和为 \(\rho-2\)，再除 \(\rho\) 是 \(O(1)\)。这一步依全加性 z Haar，不由以前单位主值冒充。两地 CRT 合的规范 Fourier 系数 \(\ll w^{-1/2}\) 对所有频成立，且 \(F_\xi F_u\) 自身有界。

同一直线上的实两帽均长于 1，公共有效长 U 可取较短一端；其余一端导数至多同阶。任意两个真窗中心均可，公共 \(L^1\) 导数估计及 Poisson 给第 h 模包络 \(O(U(1+U\|h/w+\theta\|)^{-2})\)，真额外线性扭 \(\theta\) 可任意。故
\[
    \left|\sum_v{\rm(weight)}\ F_\xi(v)F_u(v)e(\theta v)\right|
            \lesssim (U+w)/\sqrt w .                                \tag{618′}
\]
可软给实窗 \(K,D\) 少许膨胀，所有下列严格幂余允许；任意远尾由原 Schwartz 单独吸收。后面若真 p/t 根另需在 v 的有限同余类删除，不将该删筛暗置于 (618′) 的完整周期，而按每类 \(O(1+U/p)\) 或 \(O(1+U/t)\) 用有界核重付。

#### 2. 真 j/j′ 的短比：无需 k 方向短，也可两处 w 都不同

写 \(j=g_0 a,\ j'=g_0 b,\ (a,b)=1,\ T\le\max(|a|,|b|)<2T\)。\(g_0\) 只是整 gcd，与 \(b_{u,c}\) 内的原 g 不混。p,w 单位门使 \(g_0ab\) 在两处 w 和 p 都是单位。真实 \(p\mid n-n'\) 在该 pair 强迫
\[
              a k-b k'=p r,\qquad r\ne0,\quad |r|\lesssim KT/p .
\]
\(n-n'=g_0pr\) 固定，所以先前的 \(w\nmid n-n'\) 可先按这一个 r 判定，**不在 v 线上再动掩膜**。真非零 r 计数 \(O(KT/p)\)（不足一则空）。每个 r 是一条整仿射线 \(k=k_0+bv,\ k'=k'_0+av\)，真 U 为 \(K/T\)。在 (617′) 两处的斜率为 \(g_0ab\)、截距差 \(g_0pr\)。若 \(\xi\mid r\) 用该引理同输入支即可；亦可作较弱只付 \(\sqrt\xi\) 的估计，再以非零 r 的 \(\ll KT/(p\xi)\) 抵，且在此 T 上限下 \(KT/p<u\)。

固定真 e,e′，真实 t 核为 \(e_t((ke-k'e')/s)\) 且删 \(ke=k'e'(t)\)。在线上指数为相同 v 的线性扭；若 \(be-ae'\not=0(t)\) 只再删一模 t 类，若等于 0 则整条保留或整条为空，决不去掉一个随 v 变的任意集。\(t\mid k\) 或 \(t\mid k'\) 亦各删一类，因为在本 T 下 \(a,b\) 非零且 \(<t\)。p 的 k/k′ 单位至多两孔。这里 \(U=K/T\gg p,t\)，孔 \(O(1+U/p+U/t)\ll (U+w)/\sqrt w\)。合 \(O(L^2)\) 个真 e,e′，不将小 e 模型当成独立 ω 旋转。

对真 j,j′ 且给定 T 的这整个比族，固定 j 后 \(a\mid j\) 只除数级，各 b 至多 \(O(T)\)；反向同理。真图 Schur 和 (401′) 给 \(\sum|b_{u,c}(j)b_{u,c}(j')|\lesssim R T\)。故以 \(C_{c,t}^2w/(pN^2)\asymp H^2/(cR^2)\) 正规到每 c,q，(618′) 真账
\[
 \ll \frac{H^2}{cR^2}\,R T L^2 \frac{KT}{p}
                    \left(\frac{K/T+w}{\sqrt w}\right)
 \asymp \frac{HR^2}{c}
       \left(\frac{T K}{p\sqrt w}+\frac{T^2\sqrt w}{p}\right).
                                                                    \tag{619′}
\]
\(T\le A^{.060}\) 时第一项 \(\le A^{-.0390475+o(1)}\)，第二 \(\le A^{-.001830+o(1)}\)，可守 .0015。此结论涵盖 \(k/k'\) 很长、\(g_0pr\) 很大、两地 w 真不等且 t 非同位，不是只买 t 零项。

#### 3. 反向真 k/k′ 的短比：原 b_j 不能当平滑，改开原 g

写 \(k=f_0 a,\ k'=f_0 b,\ (a,b)=1,\ \max(|a|,|b|)\asymp T\)，在真整数 d 档可取 \(T\le\max<2T\)。\(f_0ab\) 为 p,w 单位，k,k′ 仍 t 单位。此时是
\[
 a j-b j'=p r,\quad r\ne0,\quad \#r\lesssim DT/p,\qquad
              j=j_0+bv,\quad j'=j'_0+av,\quad U=D/T .
\]
若 \(DT/p<1\)，非零 r 不能用虚 +1。这里 \(w\nmid n-n'\) 也由给定 r 判定。按 (593′) 将两份 \(b_{u,c}\) 的真 \(g_1,g_2\asymp G\)、\(\gamma_{g_i}/g_i\)、各 \(\hat f(j_iN/(g_i c))\) 明开；真实 \(e_{g_1}(j\bar u)\overline{e_{g_2}(j'\bar u)}\) 全是同 v 的线性扭，不能先对原乘积 \(b_j\) 任猜光滑性。每对 g 给 U 的共同 Schwartz 帽，\(\sum_{g_i}|\gamma_{g_i}|/g_i\lesssim1\)，所以统一 (618′) 可合。j 有 p,w 单位，w 根已在当地 (617′) 删除，p 孔 \(O(1+U/p)\ll(U+w)/\sqrt w\)；j 不必与 t 互素。

t 的全部 e,e′ 核与 v 无关。可先将其整体写回该同 k,k′ 的 \(\Lambda_\zeta(k)\overline{\Lambda_\zeta'(k')}-H_t^+[\Lambda_\zeta(k)\overline{\Lambda_\zeta'(k')}]\)，定点 \(\zeta=1\)，原 t 同位本在这完整差中为零。给每 k 的短 k 比图入/出度 \(\lesssim T\)；定点的 \(K\gg t\) 真周期二矩及完整 \(H_t^+\) 二矩均为 \(O(KL)\)，如 (609′),(611′)。按图两端 Cauchy 后，带两 k 实帽的 t 因子绝对和 \(\lesssim TKL\)，不是 \(TKL^2\)。k 比筛和 w 同位真差在每条 j 线上已保持独立于 e。于是
\[
 \ll\frac{H^2}{cR^2}\,T K L\,\frac{DT}{p}
                 \left(\frac{D/T+w}{\sqrt w}\right)
 \asymp \frac{H^2D}{cp}\,T
                 \left(\frac D{\sqrt w}+T\sqrt w\right).
                                                                    \tag{620′}
\]
在 T≤\(A^{.050}\) 第一项 \(\le A^{-.1535875+o(1)}\)，第二 \(\le A^{-.001470+o(1)}\)，可守 .001。该估计逐 c,q 控原系数子和，并未直接套 (595′) 的合 c 六矩。

#### 4. 两支可同时去；旧 B 高图若要兼用，必须另付交

若两份约分为 \(j/j'=a/b,\ k/k'=d/e\)，则 p 单位门与 \(p\mid n-n'\) 强迫 \(p\mid ad-be\)。非零 \(n-n'\) 迫 \(ad-be\ne0\)，故二高度实际相乘 \(\gg p\)。两份小比在上述端点下 \(A^{.060+.050}\ll p\)，因此**不交**，可在同一 (613′) 真三波父上全部扣掉。剩硬主项可强制两侧
\[
       {\rm ht}(j/j')>A^{.060},\quad {\rm ht}(k/k')>A^{.050},\quad
       {\rm ht}(j/j'){\rm ht}(k/k')\gg p,                          \tag{621′}
\]
另外 \(p\mid n-n'\ne0,\ w\nmid n-n'\)、t 真非同位，原两个 w 活跃中心均保。这里的 \(\mathrm{ht}\) 是约分后绝对分子分母的最大值，非事后任选的模 p 代表。\((616′)\) 的 B 高是另一个变量集合上的签名筛；本稿未默许即使先截它 (618′) 的完整 v 线仍可使用。

## 第一盒：合 p 后的长范围整 k 比

### 对偶的真 k 径向及非零 p 载体：整 k 比范围到 .122，而非逐 c 的好方向数

仍是 (610′)–(613′) 的未切真 B 三波父，已按本父重付 \(w\mid jk-j'k'\)。本稿改进 (620′)，只在真 p 合后给估计。在原 \(\zeta=1\)、单位 z、外 \((s,t)\) 两真素处工作。\(\hat W(k/K)\) 是 (600′) 的真实对偶 Schwartz 帽，\(K=tH\)；\(D=GR\)，\(c=pw\)。

#### 1. 不随 p 改的实际 b 上包

固定真 \(\xi,u\) 以及一个 p 大小档。原 \(\gamma_g\) 在 (401′),(461′),(593′) 已说明：\(g<\min(p,\xi,u)\)，固定的 g 截和有界权可留，不存在可任意随 p 选择的算术筛。用 \(y=c/C\asymp1\) 的一阶 Sobolev（或先分离到共同的完整可积实模式）作
\[
 {\mathfrak b}_{u}(j)=\sup_{y\asymp1}
 \left|\sum_{g\sim G}\frac{\gamma_g}{g}\,
       \widehat f\!\left(\frac{jN}{gC y}\right)e_g(j\bar u)\right|,
 \qquad
 |b_{u,c}(j)|\le {\mathfrak b}_{u}(j),\quad
 \sum_j {\mathfrak b}_{u}(j)^2\lesssim R.                          \tag{622′}
\]
具体地先在每 j 的 supremum 平方上用 \(\int(|b_y(j)|^2+|\partial_y b_y(j)|^2)\,dy\)。导数只击原实帽。固定 y（及实模式）在 \((j/D,g/G)\) 共同实分离，各 g 的既约 \(\bar u/g\) 相异、相隔 \(\gg G^{-2}\)，同 (594′) 的加性大筛给 \(O((D+G^2)/G)\)。尾按共同 Schwartz dyad，故这确为 \(\sum_j\sup_y\) 次序，不是 \(\sup_y\sum_j\)。有效 \(\sum_j\mathfrak b_u(j)\lesssim\sqrt{DR}\)。若另有可积分离的公共外帽模式，在根范或此次绝对和用其统一包络，不将无规则的逐 p 变表偷换成 (622′)。

#### 2. 固定真约分方向、回读真正的 p、在其真实公倍变量上用两地四频界

写 \(k=f a,\ k'=f b,\ (a,b)=1,\ f>0,\ U\le\max(|a|,|b|)<2U\)，符号留在 a,b。对于真 \(j,j',a,b\) 定义整数 \(D_0=ja-j'b\)。\(0\ne n-n'=fD_0\) 且 p,w 单位 f，故**只有** \(D_0\ne0,\ p\mid D_0,\ w\nmid D_0\)。先定 \(j,j',a,b,\xi,u,t,s\)，真实 p 只能来自这个非零整数的除数，标签数 \(\lesssim A^{o(1)}\)，不用每个 p 造一份 \(1+U^2/p\) 的虚方向。原二 b 系数在此由 (622′) 共同控制；\(|D_0|\ll DU\) 为真实多项式高度。真实 \(p\mid jab\) 或 \(p\mid j'\)、\((s t,c)>1\) 只排除相应外模，别错误扩大带号式。

在每个已允许 p、每个真实短 e,e′ 的公倍 f 线上，真 t 活跃当且仅当 \(a e-b e'\ne0(t)\)（因 \(f\) 为 t 单位）。若等则整线空，否则保原 \(e_t(f(ae-be')/s)\)，真正的线性调制。\(n=(ja)f,\ n'=(j'b)f\)，两地 w 处都是非零斜率的线性映射。即使它们有共同零点，若 \(D_0\ne0(\rho)\) 其两个斜率不同，PGL₂ 元就真的不同，各出现一次，(617′) 所用 FKM Cor. 3.3 对所有加频适用；不能把同零误认同映射。若 \(D_0=0(\rho)\)，正用 (617′) 的同输入支，零频由整单位归一残量 \((\rho-2)/\rho\) 支付。真实当地 \(f=0(\rho)\) 孔也已含在这两种界中。因此同 (618′)：
\[
 \left|\sum_{f\ {\rm true}}
     \hat W(fa/K)\overline{\hat W'(fb/K)}
    F_\xi(f)F_u(f)e_t(f(ae-be')/s)\right|
          \lesssim \frac{K/U+w}{\sqrt w}.                           \tag{623′}
\]
f 若先取所有有号整数，可把 f>0 改用固定的一边光滑 dyad 分档，或一维有界变差/区间部分和带对数；两端模式仍是同一个 f 上的共同真权。实际被删 \(p\mid f,t\mid f\) 在完整 w 估完后按 \(O(1+(K/U)/p+(K/U)/t)\) 个有界核另付，均由 (623′) 吸收。不声称 p>1 的虚整载体可以整除 0 读取。\(p\not\mid f\) 在选 p 前已用于推 \(p\mid D_0\)，在线中依旧保。

定 \(w,t,s\) 后，合 \(O(U^2)\) 个有号本原 a,b；真 \(j,j'\) 的两个共同一范乘积 \(\lesssim DR\)，真实 e,e′ 数 \(O(L^2)\)。对每份 j,j′,a,b 用上述 p 除数一次。因此**合 p**的比率，除其原 \(\asymp p\) 个真 p 标签的软标尺，且每 q 预算中 \(C_{c,t}^2 w/(pN^2)\asymp H^2/(cR^2)\)，为
\[
 \lesssim \frac{H^2}{cR^2}\frac{DR\,U^2 L^2}{p}
                         \left(\frac{K/U+w}{\sqrt w}\right)
 \asymp \frac{DR}{c}\frac{U^2}{p}
                         \left(\frac K{U\sqrt w}+\sqrt w\right).
                                                                    \tag{624′}
\]
p 在公式中表对应外大小档；\(h_c\) 同一软尺度正外权，合 \(\xi,u,s,t\) 时回原全模预算，没有重复 \(1/p\)、没有把固定 \(s,t\) 再额外算一次 s，亦不声称对任意很稀一撮 p 的自身预算有此比率。容许原有界素权及实调制；比较在 (622′) 的真实共表成立才可用。

在 \(U\le A^{.122}\)，(624′) 两项最坏指数为
\[
 .247820+.200060-.609715-\! .259950
       +.372720-.349765/2+.122=-.1019475,\qquad
 .247820+.200060-.609715-\! .259950+.350110/2+.244=-.002730.
\]
所以可保 .0025。不是逐 p 的 \(O(1+U^2/p)\) 本原格占位在 \(U^2<p\) 时擅删 1；恰是先读真实非零 \(ja-j'b\) 的 p 除数。

同 (621′)，若 \(j/j'\) 和 \(k/k'\) 两个小高度同时出现则其交积之差的绝对值 \(\ll A^{.182}\ll p\)，真实 \(p\mid n-n'\ne0\) 不允许，所以可无交地与 (619′) 合用。此同一充分比较余件可取
\[
 \operatorname{ht}(j/j')>A^{.060},\quad
 \operatorname{ht}(k/k')>A^{.122},\quad
 \operatorname{ht}(j/j')\,\operatorname{ht}(k/k')\gg p.            \tag{625′}
\]
仍有 \((613′)\) 所有真素权和三个真正活跃的有号差；不将 (616′) 依频响应的高图自动切入每一条 f 的完整 Fourier 估计。

## 第一盒：虚短实际双长的真模比

### 两份真实整比都长时仍可支付共同 p 位置的短有理表示

取 (625′) 的真双长、\(p\mid n-n'\ne0,\ w\nmid n-n'\)、原三活跃 (613′) 父，未增添 (616′) 的高倒数图。\(n=jk,\ n'=j'k'\)。新的 p 方向是**有限域**中的 \(\theta=j/j'=k'/k(p)\)，并不等同一边的整有理数。真实 j 窗长 D、k 窗长 K=tH，两个都保。

若存在本原 \((a,b)\in\mathbb Z^2,\ b>0,\ a\ne0,\ \max(|a|,|b|)\le T_*=A^{.044}\)，使 \(\theta=a/b(p)\)，则该有理数唯一：两个如此小的代表之交积差小于 p。定其 dyad \(T\le\max(|a|,|b|)<2T\)。在当前真双长父，
\[
       0\ne d_1=bj-a j'\in p\mathbb Z,\qquad
       0\ne d_2=a k-b k'\in p\mathbb Z.                             \tag{626′}
\]
反过来，只要这两真实差非零，工作于这个很短的有限域表示就**自动**保持真双长门：若 \({\rm ht}(j/j')\le A^{.060}\) 或 \({\rm ht}(k/k')\le A^{.122}\)，相应真整方向与给定 a/b（后者置换 k,k′）在模 p 相同，两个真实高度之积至多 \(A^{.104}\) 或 \(A^{.166}\)，有号交积差必字面零，分别强迫 \(d_1=0\) 或 \(d_2=0\)。因而不在下面的 k 平滑整线再施不可控的真 k 比掩膜。

先定真 \(w,t,s,j,j',a,b\)。\(p\) 仅从实际非零整数 \(d_1\) 中按除数读回；用 (622′) 的共同 \(\sum_j\mathfrak b_u(j)^2\lesssim R\)，故 j,j′ 两个一范乘积 \(\lesssim DR\)。这一取模上包只在每个 j,j′ 的内线已经另估后使用。剩下 \(d_2=pr,\ r\ne0,\ |r|\lesssim KT/p\)，无虚 +1。固定 r，真 \(k=k_0+bv,\ k'=k'_0+av\)，有效 U=K/T。这里 \(n(v)=j(k_0+bv),\,n'(v)=j'(k'_0+av)\)，两局部斜率为 \(jb,j'a\)，均为 w 单位但**未必相等**。

对每 \(\rho\mid w\)，两实际仿射若不相同，即使共享零点仍是不同 PGL₂ 元，(617′) 的偶秩 Kl₂ 正常元组给原两迹完整 Fourier \(O(\sqrt\rho)\)。若斜率不同，所减精确中心 \(\rho{\bf1}_{n(v)=n'(v)(\rho)}-1\)，除 \(\rho\) 后只是一点与 \(1/\rho\) 常数，完整各 Fourier 的贡献 \(O(1)\)；若斜率相同、截距不同则无那一点。若整局部两仿射相同，用 (617′) 的同输入——非零 Fourier 用 FKM，零 Fourier 剩 \((\rho-2)/\rho\)。真实 w 非单位删不超过两根再按有界迹偿付。

更须保先前 \(w\nmid n(v)-n'(v)\)：整线核取原局部乘积减下两处各自乘 \({\bf1}_{n(v)=n'(v)(\rho)}\) 的乘积。对每 \(\rho\) 此条件为空、全线、或单一点。三者完整归一系数分别为零、前项 \(O(\rho^{-1/2})\)、或因支一点仅 \(O(\rho^{-1})\)，所以这个**真实同位交**也可按同一 \((U+w)/\sqrt w\) 估，既不忽略 n=n′ 也不切任意有号子图。p 与 t 在 v 线上原门、\(t\nmid ke-k'e'\) 额外单根或整线去/留，同 (619′)；\(a,b<t,p\)，实窗 K/T 及两原 e 短帽、线性扭不变。

真实可选有号本原 \((a,b)\) 为 \(O(T^2)\)；这次是有限域替代，不偷套真 a|j 的 T 图度。固定大小档合全部真 p、除其软数量 p；只有同一 \(d_1\) 的一份除数增益，另 \(1/p\) 来自真实非零 \(d_2=pr\) 的 r 窗，而非再读一次除数。归一
\[
 \lesssim \frac{H^2}{cR^2}
     \frac{D R T^2}{p}\,L^2\frac{KT}{p}
               \left(\frac{K/T+w}{\sqrt w}\right)
 \asymp \frac{H R^2}{c}\frac{D T^2}{p}
               \left(\frac{K}{p\sqrt w}+\frac{T\sqrt w}{p}\right).  \tag{627′}
\]
第一项最坏指数 \(.172660+2(.200060)-.609715+.247820-2(.259950)+.372720-.349765/2+.088=-.0231775\)。第二项 \(.172660+2(.200060)-.609715+.247820-2(.259950)+.350110/2+.132=-.001960\)。可守 .0015，仍为合 p 非逐 c 结论。
因此本物理版本还可要求
\[
 \min_{\substack{(a,b)=1\\ bj=a j'(p)}}\max(|a|,|b|)>A^{.044}     \tag{628′}
\]
（b 非零，p 单位），同时保 (625′) 两份**整数**高比、非零 p 实差和完整三地相位。这份支付是在真双长交内的新有限域方向，不只改写已付实比，也没有证明任意普通 p 方向或全三波。

## 第一盒：整稠密物理三波的双层真实抽样

### 整个真实三波可按共同整数参数解耦内素倒数：保原反密度、真素门和两档抽样误差

这是一条不同于稀谱 (616′) 的**全稠密有号**归约。用 (610′)–(613′) 的全加性父，可取整个三活跃、\(p\mid n-n'\ne0,\ w\nmid n-n'\) 补，或再取 (625′),(628′) 的真正双长及普通 p 方向。\(c=p\xi u=pw,\ M=wt,\ s,t\asymp R\)。\(n=jk,\ n'=j'k'\)，保 \(t\nmid ke-k'e'\)。不插依赖展开后 \(h_\rho,h'_\rho,e,e'\) 的外 B 高响应掩码。证明的是**在同一原标尺误差内的严格等价**；新算子本身未获整体负幂。

#### 1. 预先固定哪张有号表及为何其点态原真费用足以作抽样

对每真 \(c,q=(s,t)\)，记 \(V_{c,s,t}\) 为上述已选三差的完整有号贡献，含原规范 \(C_{c,t}^2=(HNp/(ct))^2\)，但单列正外 \(h_c=(c/N)^2/(wp^2)\)；真 s,t 外有界系数、预定实模式/配对全部保。设 \(\mathcal B=\sum_c h_c pN^2R^2\asymp\sum_c cR^2\) 为原合模软标尺，\(T=\sum_c h_c\sum_{s,t}V_{c,s,t}\)。若用额外有界筛，它须在随机整数选取前已定；以下逐行绝对界对依 \(p,w,q,j,j',k,k'\) 的 0-1 筛也可用，但该筛不可依 e 或展开后 h，且需保同一真正 w 全中心/整 t 非同位核。特别 (625′),(628′) 与物理 w 同位合适，而 (616′) 的模态响应图不在此声称内。

由完整 p 正交、真实 \(\Lambda_\zeta(k)\) 定点与全 t 平均，(611′) 的 \(d=1\) 正包络同样给**每真 q** 的整个 signed 块
\[
 \frac{|V_{c,s,t}|}{pN^2}
 \lesssim \frac{H^2 R}{c}(1+DK/p)
           \le A^{.296255+o(1)}.                                   \tag{629′}
\]
理由需先合真正 e,e′ 到 \(\Lambda_1(k)\overline{\Lambda_1'(k')}
-H_t^+[\Lambda_\zeta(k)\overline{\Lambda_\zeta'(k')}]\)（相等处本零），其余所选整筛不破该合；不能逐项虚付 \(L^2\)。两处中心的真 Kl 产品均只以合 \(O(w)\) 上包，点态 p congruence 后 n 的 \(1+DK/p\) 真占位、每端 \(RK L\) 真二范按 (611′)。虽 (629′) 未过目标，但其指数足以在约 \(C=pw\) 份真实外模上的均方抽样。

#### 2. 第一哈希固定整 w，使两枚内素同时离开两处 w 核

取 \(Z_c\bmod w\) 对每 c 均匀含所有非单位；任两不同 c 的样本在整个各自模群上成对独立（有限共同整数实现见 §4）。只保
\[
                   p^2 s t Z_c=1\pmod w
\]
并乘反密度 w。记 \(T_1=\sum_c h_c w\sum_{p^2 s tZ_c=1(w)}V_{c,s,t}\)。每真 q 命中概率严格 \(1/w\)；若 Z 非单位则整行不命中，不用在零处求逆。固定 c，每个 Z 桶的真实素对数至多 \(A^{o(1)}(1+R^2/w)\)：指定 st(w) 后只在 \(O(R^2)\) 真整数窗，st 的分解除数级。这是**同一 c 的整个有序 s,t**，不可宣称每行都恰有平均个数。分桶 Cauchy 给
\[
 {\bf E}|T_1-T|^2\lesssim
   \sum_c h_c^2\, w(1+R^2/w)\sum_{s,t}|V_{c,s,t}|^2,\qquad
 \frac{{\bf E}|T_1-T|^2}{\mathcal B^2}
      \lesssim A^{.592510+o(1)}/C\le A^{-.017205+o(1)} .           \tag{630′}
\]
这里 \(w<R^2\) 且 \(\#c=C^{1-o(1)}\) 指真实固定相对大小素盒之软标尺；若人为再选极稀 c，不能对其自身更小分母重称此界。所有正外因在方差为其平方，软同档后上述比值方可用。

#### 3. 条件于真实 w 桶后，第二哈希把 s 在模 t 的真倒数也换成共同进程

取 \(J=\lfloor A^{.145}\rfloor<t\)，整数 \(Y_c,V\) 另组选择，V 对全表相同。\(1\le l\le J\)，在上面真实 w 命中条件外，再保
\[
                 s(Y_c+l V)=1\pmod t,
\]
乘 \(t/J\) 后合 l；\(T_2=\sum_c h_c\, w\sum_t (t/J)\sum_l
                   \sum_{s:\text{两门均中}} V_{c,s,t}\)。
条件于**全部 \(Z_c\)** 后，每 \(c,t\) 已至多有一真实 s：定 \(p^2 tZ_c(w)\) 是单位才可能，且 \(s\asymp R\ll w\)，同类至多一个。不同 \(c,t,l\) 的 \(Y_c+lV(t)\) 在需要的任意一对中独立均匀（§4），故条件期望 \(T_1\)，条件方差
\[
 {\bf E}(|T_2-T_1|^2\mid Z)\ \lesssim\
     \sum_c h_c^2 w^2\sum_{s,t:\,p^2stZ_c=1(w)}
                      \frac tJ |V_{c,s,t}|^2 .
\]
须在这个正和中再取第一抽的真实期望：**一份 \(1/w\)**，而非假设所有桶都只有固定 \(R^2/w\) 个 q。于是
\[
 \frac{{\bf E}|T_2-T_1|^2}{\mathcal B^2}
       \lesssim \frac{A^{.592510+o(1)}}{C}\frac{w t}{J R^2}
       \le A^{-.011665+o(1)} .                                    \tag{631′}
\]
最后以保守独立端点 \(.350110+.200060-.145-2(.199815)=.005540\)；同一尺度关联可更好。这里 t 表统一真外尺寸。两个误差均远小于原目标，不是丢弃整倍反密度。Markov 可同时保 \(|T_1-T|,|T_2-T_1|\lesssim\mathcal B A^{-.005}\)，坏比例 \(O(A^{-.0016+o(1)})\)，故对某一组共同真实整数参数有 \(|T_2-T|\lesssim\mathcal B A^{-.005}\)。用于实可积模式时先对模态误差取根二范积分再选参数，或先固定整有号求和 \(V_{c,s,t}\) 用相同一致上包；有限原色和有限预先指定表可同时选择，不能给任意事后新权同样承诺。

#### 4. 不对所有素同时 CRT 的有限整数实现，及新真算子

将 \(c\ll A^{.611}\) 按基 \(D_*=\lfloor A^{.1}\rfloor\) 写成至多七个整数位 \({\bf d}(c)\)。取两组互相独立的大整数 \(Z_0,\ldots,Z_7,Y_0,\ldots,Y_7\) 及另一个单独 \(V\)，皆匀取 \([A^{50},2A^{50}]\)，令
\[
 Z_c=Z_0+\sum_i Z_i d_i(c),\qquad
 Y_c=Y_0+\sum_i Y_i d_i(c).
\]
真 c 分解中 p、ξ、u 三区间不交，确定 c 即确定其标签；若另有有限有序色重只分几个真表再共同选参。理想双行：不同 c 在任一共享素处有某真数字差非零且绝对值小于该素，常数列 1 故秩二；其它素 CRT 独立。这给 §2 所需各 Z 在各自**完整 w** 上的成对独立。固定 Z 后，异 c 同 t 的 \(Y_c,Y_{c'}\) 独立，可先给定共同 V；同 c 不同 t 或不同 c 不同 t 则两模 t 各自 CRT。相同 c,t 而 \(l\ne l'\) 时 \(0<|l-l'|<t\)，系数 \((1,l),(1,l')\) 行列式为 t 单位，由 \(Y_c,V\) 双独立。不同家族即便一个 t 恰为别行 w 的素也不串用。每次只需对一、两行观察至多 \({\rm lcm}(wt,w't')\ll A^{1.2}\) 的有限箱分布，固定维总变差 \(O(A^{1.2-50})\)。用 \(\ll C R^2 J\) 行索引、粗 \(\ll h_c wt\,pN^2 A^{.30+o(1)}\) 值逐对乘，其归一影响远小于 (630′),(631′)；不声称在所有模的巨大乘积上同时均匀。坏比例严格小于 \(\gg1/\log A\) 的素密度，故 V 如愿可取与所有外模互素的真实大素；不是在一开始误把素参数当完全均匀。

在两门真实命中处，外 \(Z_c\) 单位且原 s 是唯一可能的实际真素，仍须检查大小、颜色、\(s\ne t,(st,c)=1\)、\(s(Y_c+lV)=1(t)\)，非命中项严格为空。原 (613′) 的三处局部中心现在**逐真实输入**变为
\[
 \begin{split}
 \prod_{\rho\mid w}\left[
 S_\rho\!\left(1,\frac{z_\rho n Z_c}{(w/\rho)^2}\right)
 \overline{S_\rho\!\left(1,\frac{z_\rho n' Z_c}{(w/\rho)^2}\right)}
                -(\rho{\bf1}_{n=n'(\rho)}-1)\right]
 \;\cdot\;
 {\bf1}_{t\nmid ke-k'e'}\,
 e_t\big((ke-k'e')(Y_c+lV)\big).                                  \tag{632′}
 \end{split}
\]
物理 p 匹配 \(p\mid n-n'\ne0\)、\(w\nmid n-n'\)、其余已预定的原 j/k 方向和真实 \(b_{u,c}(j)\) 等全部保。式中 \(z_\rho\) 为原单位定点；两地方 Kl 仍未作平方根归一，若开 h/h′ 仍须留真 \(e_\rho(h_\rho-h'_\rho)\) 与两处 \(n/h_\rho\ne n'/h'_\rho\)。\(C_{c,t}^2\)、实际 \(h_c\)、\(wt/J\) 和所有真实素/颜色/实模式权均在原处。现在 **整个 w 核不依 s,t**（仍依 c，即 p,ξ,u），t 内的真实内素 s 倒数也被同一 \(Y_c+lV\) 取代。原 s 只在外层唯一真素门与相应外权，未把它换成任意整数。此含稀外命中、反密度和完整短 \(k,K=tH\) 的新有号算子若能获净幂，即可由 (630′),(631′) 回原；本稿并未把随机稀化当作原有号相消证明。

## 02:34 同步：另一 Dot 的两份不同原比较

按 [对方交接 63b1056](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/63b1056d71fa3a9cf201a4ab0722022466c354a1/collab/dot/2026-12-17-evening-proof-handoff.md) 核对。其 [native smooth-p](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/63b1056d71fa3a9cf201a4ab0722022466c354a1/collab/dot/2026-12-18-first-box-native-smooth-p-nonprimitive-frequency.md) 在先于旧掩码的真宽相反素分支上，对原 p 完备化付 (u,r,r') 任一整除的全部非本原加性频率，单位频率未估。这不是本稿 31.16 的物理单位源乘性 Haar 角组，也不是第一盒内素倒数三波。[#478 双地址](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/63b1056d71fa3a9cf201a4ab0722022466c354a1/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-projective.md) 在自己的正扩窗、真实离交地址中付射影边际与单位门改正，保两份中性 prime 行的精确 Möbius 轨道乘积；原行列式和权下的有号本原轨道仍开。两边各保自己的目标与权，不把有限全模收缩当作另一比较的算术相消。
