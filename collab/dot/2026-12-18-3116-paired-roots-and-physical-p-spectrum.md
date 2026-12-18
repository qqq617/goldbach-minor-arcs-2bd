# Fixed-input clock transport and physical p spectra

Status: partial estimates at the frozen Codex baseline `5cde371d`. PQ's fixed-input ordinary signed sum is transported to a single real CRT window, then to one true root without discarding its signed weight or the inverse sampling density. PQR's quadratic estimate covers the full stated original physical rows and the short-clock content gate; the constant direction is still open. The ordinary exact six-prime origin count remains 63/64, with the all-new E=L origin not paid.

The first-box estimates separately address literal rational labels and their independent negative means, whole physical p addresses, coherent inverse-phase subspaces, and the actual additive spectrum of each true physical p row. These comparisons are made in their specified parents. They do not fill the generic wide signed hard-p core or the frozen target.

Sibling coordination: reviewed [`baf89a20`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/baf89a202c0026a7a6410142ce559aa9fd71cca7) and the [normalization correction](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/baf89a202c0026a7a6410142ce559aa9fd71cca7/collab/dot/first-box-478-double-voronoi-normalization-correction.md). Peer explicitly withdrew the full-right holomorphic and Maaß double-Voronoi bounds and the resulting #531 fixed-a T56° closure: the admitted complete residue sum contributes the missing factor ℒ in Poisson, so T56° remains open. The independently proved narrower comparator pieces, its Dirichlet-GRH clean high-eta nonempty fixed-zero restoration ledger (including composite d at its stated aperture), and its distinct #478 nonprimitive left additive packet retain their own scopes. No estimate below uses the withdrawn work.

The hard-p second variance pays literal same-d and same-opposite-prime-product terms, plus specified mixed cofactor pieces, with the original variance scale before taking a root. It does not bound the remaining coupled Kloosterman sum. The frozen theorem remains unproved; these are written analytic estimates, not a Lean verification.


---

## ellrawlocalphysicalmenus

# 指定 A、原 ordinary 差的两张有限页：任意小份额目录、每行近整 r 弧，同一批真短钟可先取互素

回到 [#517 §2 (3),(4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的实际 \(u,d,r,s,t,g,\ell\)，\(u>d\asymp N,\ r,s,t\asymp S\) 为真素、\(u-d=g\ell,\ g\ll F,\ 1<\ell\asymp P=N/F<u<r,\ (A,urd\ell)=1\)；固定原偶数 \(A\)。\(C=NS,\ {\cal N}=N^2S,\ 0<|j|,|k|\ll J\le H\ll N<S\)。令两份原公共短列 \(a_{sj},b_{tk}\) 任意有界，可在 \(s\mid A,t\mid A\) 共同置零，且两份原素均不取 \(r\)。还可先乘一份公共有界的 \(\theta((|j|,|k|))\)，特别可令 \(\theta={\bf1}_{\{1\}}\)，即**真正互素的两短钟**。写 \(\rho=j/s-k/t,\ Y_w=Ag/d\pmod c,\ c=ur\)，下列量严格在原平方尺度：
\[
 {\cal Q}(\Phi)=\frac1{{\cal N}S^2}\sum_w
  \left|\sum_{s,t\ne r;\,j,k} a_{sj}\bar b_{tk}\theta((|j|,|k|))
             \Phi_w(\rho)\,e_c(Y_w\rho)\right| .                         \tag{1}
\]
不扩所截的有号原图，不换另一 \(A\)，不取核的绝对条目来代替其中完整真实相。

以下是**三个各自**可用的完整 ordinary 裁法；另外一页始终整开，不声称两个裁法相交后仍可借同一正范。设 \(0<\varepsilon\le1\)，均指相应每一实际整圈的份额；空集无费用。
* **单 \(u\) 页任意目录。** 每个实际行 \(w\) 可事后在 \(\mathbb F_u\) 任取 \(|E_w|\le \varepsilon u\)，及其上任意有界复权，\(\Phi_w\) 只依 \(\rho(u)\) 且支于此表，没有几何独立性要求。则
\[
       {\cal Q}\lesssim \frac J{\sqrt S}\,\varepsilon^{1/2}
               (1+S^3J/C^2)^{1/2}+\varepsilon\,J/N.                    \tag{2}
\]
* **单 \(r\) 页共同目录，表形任意。** 在每个真实 \((u,r,\ell)\) 后选任意 \(\mathbb F_r\) 子集 \(E\)（\(|E|\le\varepsilon r\)）、其上任意共同有界复权。各真 \(g\) 均可保整表，也可按该表事后指定的**一个共同次序**，每 \(g\) 各选自己的一个连续子段。此时
\[
       {\cal Q}\lesssim \frac J{\sqrt S}\,\varepsilon^{3/7}
                   (1+S^3J/C^2)^{1/2}+\varepsilon(J/S+J^2/S^2).         \tag{3}
\]
表和次序可随 \((u,r,\ell)\)，不许每个 \(g,v\) 各自把复权改成相消的反相。
* **单 \(r\) 页逐行整圆弧。** 另一种自由是每 \(w\) 可在整 \(\mathbb F_r\) 的自然循环次序上**各自任取**长至 \(\varepsilon r\) 的一弧（不必同组共一支撑），可在弧内乘变差和端点值 \(O(1)\) 的逐行权。任取 \(1\le K_0<\min(u,r)/4\)，则
\[
 {\cal Q}\lesssim \frac J{\sqrt S}(1+S^3J/C^2)^{1/2}
   \left(\sqrt{\varepsilon+K_0^{-1}}+
                   \sqrt{\varepsilon K_0F^2/S}\right)
          +\varepsilon(J/S+J^2/S^2).                                    \tag{4}
\]
故原十六角下 \(\varepsilon=A^{-.008}\) 时 (2),(4) 可各保 \(-.00060\)，(4) 取 \(K_0=A^{.008}\)；(3) 同一份额仍可保 \(-.00004\)，或 \(\varepsilon=A^{-.009}\) 时可保 \(-.00045\)。切 \(r\) 或 \(u\) 页的原模差是**周期性**整图，不是一段 \(c\)-圆弧。这些结果没有估全密度 \(\varepsilon=1\) 的普通有号总量，也不从两分别可选的视图推其乘积。

## 1. 真双有限变换及两个单零频的原价

写 \(D_c(v,z)\) 为 \(\rho(u)=v,\rho(r)=z\) 的真配对有号质量。两原 CRT 相分别是
\[
       x_\ell=-A/(r\ell)\pmod u,\qquad y_w=Ag/(ud)\pmod r .
\]
记 \(P_c(h,k)=\sum_{v,z}D_c(v,z)e_u(hv)e_r(kz)\)。将同一既约有理 \(\rho\) 先合，真异素分母读两序、短 \(j,k\) 各唯一；同素非零差至多 \(O(J)\) 重，字面零总重 \(O(SJ)\)。即有 \(\|\gamma\|^2\lesssim S^2J^2+SJ^3\)；有界的 \(\theta\) 不破此估计、无需把它误作正定核。以 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 在 \(S^2\times SJ\) 既约方向盒、真二素模对偶，两个地方都非零的**完整**有限 Fourier 测试杀掉两个 proper 部分，得到
\[
       \sum_{c,\ h\ne0(u),\,k\ne0(r)} |P_c(h,k)|^2
                       \lesssim (C^2+S^3J)S^2J^2=: W .                  \tag{5}
\]
非零 \(\rho\) 的错误 \(r\) 分母在 \(\infty\) 精确不入；虚加字面零 \(s=t=r,\ j=k\) 逐变换只 \(O(J)\)，合平方 \(O(C^2J^2)\) 可含入 (5)。非单位有限 \(v\) 或 \(z\) 并非错误，不从真实有限圈分布中删去。

分别先付两个**位于另一轴**的常分量。此步不给任意有界 \(a_{sj}\) 假设光滑帽才有的逐点界。写 \(\theta(n)=\sum_{b\mid n}c_b,\ c_b=(\mu*\theta)(b),\ |c_b|\le\tau(b)\)。在常分量展开 \(j=bi,k=bi'\) 后两臂为两个真实一钟，整数 \(b\ll J<\min(u,r)\)。对每份固定 \(b\) 的列 \(a_{s,bi}\)，\(|i|\ll M=J/b\)（末档 \(M\asymp1\)），方向 \([s:i]\) 本原且注入，能量 \(SM\)。单素 \(p\asymp T\) 全有限非零加频上用 #571，真实计数二范至多 \((T^2+SM)SM\)，分母 \(s=p\) 跑到 \(\infty\) 不入。两实际输入若不同用 \(2|xy|\le|x|^2+|y|^2\)。

定 \(c\)，\(w\mapsto y_w\ (r)\) 在**全部** \(g,\ell\) 上真单射：相等迫 \(r\mid gd'-g'd\)，而 \(FN<r\) 有固定幂差，故是真整等；两分数既约，真素 \(d>g\) 读回 \(d,g\) 继而 \(\ell\)。槽重软。故定 \(r,z=by_w\ne0\)，全部 \(u,w\) 至多 \(O(N)\) 份，\(r=s\) 本就由单素有限页杀。归一后
\[
 \frac1{{\cal N}S^2}\sum_w |P_c(0,y_w)|
 \lesssim \sum_{b\lesssim J}\tau(b)\frac{N(S^2+SM)SM}{{\cal N}S^2}
 \lesssim J/N.                                                          \tag{6a}
\]
另一边 \(x_\ell\ne0(u)\)，定 \(u,\ell, bx_\ell\) 只一 \(r(u)\) 类，真 \(\ell<u\)，故定 \(u,bx_\ell\) 合所有 \(r,\ell\) 至多 \(O(PS/N)\)。再留 \(O(F)\) 个 \(g\)，在两个正一钟上先补 \(s=r\)，其平方各行最多 \(O(M^2)\)；这与本来 \(u\)-一钟的真素孔不同。\(SJ<N^2\) 平方范、以及 \(FPS/N=S\)，给
\[
 \frac1{{\cal N}S^2}\sum_w |P_c(x_\ell,0)|
 \lesssim\sum_{b\lesssim J}\tau(b)
 \left\{\frac{(FPS/N)(N^2+SM)SM}{{\cal N}S^2}+\frac{M^2}{S^2}\right\}
 \lesssim J/S+J^2/S^2 .                                                 \tag{6b}
\]
两轴常分量在 (1) 每行遇到至多 \(\varepsilon p\) 个位置，原概率因子 \(1/p\) 准确，遂各付 \(\varepsilon\) 倍 (6a) 或 (6b)。没有把任一均值未经归一直接删去。

## 2. 先估 u 页；r 页的一个共同绝对十四矩，不按行假随机

对 \(u\) 页，先在 \(r\) 页以真实 \(y_w\) 作部分 Fourier，再将 \(u\)-页有限质量减该页均值。由上述逐 \(c\) 的 \(w\mapsto y_w\) 真单射、完整计数 Parseval 及 (5)，此中心质量跨 \(w\) 的总二能 \(\lesssim W/N\)。任意 \(E_w\) 上用 \(\sqrt{|E_w|}\) Cauchy，再按 \(\#w\lesssim{\cal N}\) 合，得 \(\sqrt{{\cal N}\,\varepsilon N W/N}/({\cal N}S^2)\)，即 (2) 的主项。这允许每行每个保留的 \(u\) 坐标单独选择复相位，因为另一页仍已按原权完整求和。

反向记 \(T_{c,\ell}(z)=\sum_v D_c(v,z)e_u(x_\ell v)-P_c(x_\ell,0)/r\)。定 \(c\) 时 \(x_\ell\) 由真 \(0<\ell<u\) 单射，故
\[
          \sum_{u,r,\ell}\sum_{z(r)} |T_{c,\ell}(z)|^2\lesssim W/S.       \tag{7}
\]
不乘 \(F\)；几何内的 \(g\) 尚未合。在 (1) 将每个真实行的绝对值线性化，以 \(|\xi_w|\le1\) 保所有原真条件。给定 \((u,r,\ell)\) 定 \(G(z)=\sum_{g:\,w\ {\rm true}}\xi_w e_r(y_w z)\)。有
\[
        \sum_{u,r,\ell}\sum_{z(r)} |G(z)|^{14}
                  \lesssim NSP\,\{S F^7+F^{14}\}\lesssim NSP\,S F^7.     \tag{8}
\]
这是对原素/整数表的**一份合计**，不称给每个 \(\ell\) 同一矩。逐组展开完整加性正交。两个七元 \(g\) 多重集完全相同者每组 \(O(F^7)\)，逐个至多 \(r\)。对两集合不同的一对七元，令 \(\lambda=u/\ell(r)\)，则
\[
     y_w=\frac{A}{u\ell}\left(\frac{\lambda}{\lambda-g}-1\right)(r).
\]
真 \(\lambda,\lambda-g\) 都为单位。在 \(\sum_+ y_w=\sum_-y_w\) 时，\(\lambda\) 必是 \(\sum_{i,+}1/(X-g_i)-\sum_{i,-}1/(X-g_i)=0\) 的根。不同 \(g\) 的真整数位 \(<r\) 不碰，每个极的合系数在 \([-7,7]\)，有非零一个则在此素域不可能化为恒零，故每 \(r\) 只 \(O(1)\) 个 \(\lambda\)。定 \(r,\lambda\)，不同真 \(u/\ell\) 都既约（\(u\) 素、\(\ell<u\)），不同有理数相隔 \(\gg r/P^2\)，因为交乘行列式是 \(r\) 的非零倍数；实比都在宽 \(O(N/P)\) 的区间。这给 **\(O(1+NP/r)\)** 对 \(u,\ell\)，不是给每个 \(\ell\) 再付一次。非字面贡献最多 \(O(F^{14} S^2(1+NP/S))\lesssim NSP F^{14}\)。最后用 \(NP\gg S\) 及 \(F^7\ll S\) 的原相关角。即使 \(\xi_w\) 依已知输入、高响应、真实 \(d\) 素门，仍是只依行的有界复数，展开后以真同余计数上包，并未把它当光滑权。

在每组的任意共同目录 \(E\) 用 Hölder，跨全表只用 (8) 一次：
\[
       \sum_{u,r,\ell}\sum_{z\in E}|G(z)|^2
                   \lesssim NSP\, S F\,\varepsilon^{6/7}
                   ={\cal N} S\,\varepsilon^{6/7}.
\]
与 (7) 一次 Cauchy 即得 (3)。若原各 \(g\) 从共同定序的 \(E\) 中各挑一段，按通常二分树把每段在一层拆至多两节点。定层每组的节点支撑 \(E_i\) 不交；节点只合选择它的 \(g\)。在该层把 (8) 左边的整 \(z\)-矩改成对所有节点各自 \(G_i\) 的同一总和：展开后任意一有序十四元在本组**至多进两份节点**（其首 \(g\) 即至多选两份），故 (8) 仍成立到常数。Hölder 的总支撑仍 \(\le NSP\varepsilon S\)，(7) 在不交支撑上只给一份。最后合对数层；不假设各 \(g\) 的任意子集都能如此。此证明也保真实 \(z=0\) 的有限值，根数论证所用的是完整加性正交，而非先把 \(z=0\) 人为删去。

## 3. 每个 g 各选一段完整 r-圆弧，不要求同一支撑

在同 \(c,\ell\)，若 \(y_w-y_{w'}=\kappa(r),\ 0<|\kappa|\le K_0\)，则
\[
          r\mid A(g-g')-\kappa d d',\qquad d=u-g\ell,\quad d'=u-g'\ell .
\]
真 \(g\ne g'\) 因同组真单射；真 \(\ell>0\) 使 \(d\ne d'\)，若 \(d=d'\) 就本来同 \(g\) 而 \(\kappa=0\)。整载体零会迫 \(d\mid g-g'\) 而 \(0<|g-g'|<d,\ (A,d)=1\)。先给 \(u,\ell,g,g'\)，再按真非零数读 \(r\)，固定 \(\kappa\) 的总量 \(\lesssim N P F^2\)。故有这样的邻点的整个行数至多 \({\cal N} K_0 F/S\) 的软倍。用 (7) 及一组至多 \(F\) 个真 \(g\)，坏行的中心部分逐行以 \(\sqrt{\varepsilon S}\) Cauchy 即给 (4) 第二根项；整常分量已由 (6b) 付款。没有将其它旧未截图的有号估计套给已筛坏行，也不假设任意 \(a_{sj}\) 的逐点和 \(\lesssim S\)。

好行在同一 \(c,\ell\) 的 \(y_w/r\) 圆距 \(>K_0/r\)。把 \(z(r)\) 的自然次序分为长度 \(L=\max(1,\lfloor\varepsilon r\rfloor)\) 的固定格，循环端分两段。每个原弧只穿 \(O(1)\) 格；每格内的最大子段用 dyadic 最大加性大筛，常数 \(\lesssim L+r/K_0\) 乘该格真实 \(T_{c,\ell}\) 计数二范。各格能量不交，不乘 \(r/L\)。用 (7)、\({\cal N}\) 行及 Abel 对真实 BV 权，正是 (4) 第一根项。极短且 \(\varepsilon r<1\) 则目录为空。

原角 \(\max(f+\nu-\sigma)=-.010662,\ \max(7f-\sigma)=-.000588,\ \max(h-\sigma/2)=.003367,\ \max(h+3\sigma-2\log_A C)=-.046896\)。\(K_0=A^{.008}\) 时 (4) 坏行根最坏 \(-.115862\)；同份额 (2),(4) 主根 \(-.000633\)，(3) 主根 \(-.0000615714\)。这些都是选定 \(A\) 的真正两钟、平方尺度的单套裁图。余下宽密目录及其原有号合计不曾从所列结果中推出。

---

## rawsixunmarkedphysicalparabola

# 满六级无标记的真实抛物相：整个互素短钟、带阶乘的十四矩与固定偶数的平方坐标窗

沿 rawsixunmarkedtwoprimeangular（12:05:22）(1)–(7) 的同一未抽生成几何；回 rawsixunmarkedoppositelines §1 及 rawsixcriticalstrip (2),(5) 的原普通有号两钟，不在任何已挑样本或任意谱子层后改相。固定原偶数 \(A\)，\(t=rb,\ s=pq,\ s'=p'q'\asymp S\) 六枚原小素分色互异、都不整除 \(A\)，\(c=tv\asymp V,\ (v,t)=1,\ a_0=(A,v)<A^{.006}\)，\(z_g=\ell-v[\bar g]_t\in U_c,\ X_g=-A/z_g(c)\)。\(R=V G L_\ell,\ L_\ell=V/D_0,\ G\asymp g\le O(F),\ G/F>A^{-.0001},\ Z^2>A^{-.00001},\ D_0/(S F),J/H\gtrsim A^{-.00001+o(1)}\)。mixed \(V\asymp C=NS\)，或原独立 hol 的 \(\lambda\le2,\ C A^{-.000005+o(1)}\lesssim V\le A^{.842}\)；\(0<|\ell|\lesssim L_\ell\)，真 Schwartz 余壳同前。所有下述估计均为**这个通常满级生成式的原平方标尺**，之后共用的真实模式至多 \(\Delta^{10}\le A^{.00010+o(1)}\)，物理前因至多 \((G/F)^2\)。

保两原内单位门 \((j,s)=(k,s')=1\)，两份真实 \(0<|j|,|k|\lesssim J\) 与任意共同于 \(w=(v,t,\ell,g)\) 的有界系数 \(a_{sj},b_{s'k}\)。原 smooth \(k_{\rm old}=js'-ks\) 窗若在，使用其原四变量共模分解，不给依 \((w,s,s',j,k)\) 的任意独立权。可另外保一份事前共同有界函数 \(\vartheta((|j|,|k|))\)，特别包括 \({\bf1}_{(|j|,|k|)=1}\)，不借别篇所付大公因子图与新相的交。以
\[
 D=j/s-k/s'\pmod c,\qquad
 y_g=X_g/v=Ag/[v(v-g\ell)]\pmod t,\quad
 {\cal U}_w(\Phi)=\sum_{(ss',c)=1;j,k}
             a_{sj}\bar b_{s'k}\,\vartheta((|j|,|k|))e_c(X_gD)\,\Phi_w(D\bmod t).
\]
\(D\) 在若干同余式中指该类，不是带宽 \(D_0\)。设 \(\alpha\in U_t,\ \eta,\theta\in\mathbf Z/t\) 任取，可对每个真实 \((t,v,\ell)\) 各自挑，不能按同组的每个 \(g\) 改它们。则对整个宽图的稠密相
\[
 \Phi_w(D)=e_t\!\left(\alpha y_gD^2+
                      [(\eta-1)y_g+\theta]D\right)
 \quad\Longrightarrow\quad
 {1\over RS^2}\sum_{t,v,\ell}\max_{\alpha,\eta,\theta}
                    \sum_{g:\,w\ {\rm true}}|{\cal U}_w(\Phi)|
              \lesssim A^{-.0142+o(1)}.                                  \tag{1}
\]
可逐行乘任意单位常数。\(\alpha=0\) 不在此式。特别的实际系数是**每个 \(g\) 自己的 \(X_g/v\)**，不是借别的模数的二次测试。原普通真幅由 (1) 迁入后选择的平方坐标窗，见 §4。

## 1. 真二次 Fourier 与克服单模平方根误差的跨真 t 十四矩

先取 \(\vartheta=1\)。固定真实 \((t,v,\ell)\)，在线性化绝对值后，所有真实 \(g\) 的原行门、单位 Gauss 常相、以及外权只生成 \(|\xi_g|\le1\)。各 \(s\) 的 \(v\) 相是 \(e_v(-A j/(t\ell s))\)，不依 \(g\)。令 \(B_i(n)\) 为该 \(v\) 相乘 \(e_t(nj/s)\) 的一端原钟。因两素奇且 \(\alpha y_g\in U_t\)，\(D\mapsto e_t(\alpha y_gD^2+(\eta y_g+\theta)D)\) 的每个加性 Fourier 系数模 \(t^{-1/2}\)，精确相至一 \(g\)-常数为
\[
                  e_t\!\left(-{(n-\theta-\eta y_g)^2\over4\alpha y_g}\right).
\]
包括 \(D=0\) 及只一素非单位的全部有限位置，不须除 \(D\)。有 \(1/y_g=(v^2/A)/g-v\ell/A\ (t)\)；展开平方，定 \(n\) 后第二项及 \(\eta(n-\theta)/(2\alpha)\) 为公共相，\(-\eta^2y_g/(4\alpha)\) 只改 \(\xi_g\)。故合 \(g\) 的真实式为 \(t^{-1/2}\sum_{n(t)} H(n)B_1(n)\bar B_2(n)\)（可吸公共单位相），其中
\[
  |H(n)|=\left|\sum_{g\ {\rm true}}\xi_g\,e_t(P_2(n)/g)\right|,
  \qquad P_2(n)=-{v^2(n-\theta)^2\over 4A\alpha}\pmod t.                 \tag{2}
\]
\(n\mapsto P_2(n)\) 在整个 \(r,b\) 圈上每个值至多四个真原像，包括值只在一素零，因 \(P_2\) 的二次系数在两素均单位。总量中的所有参数虽可按所允许的组而变，这个原像上界不变。

用冻结 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 的 \({\cal W}(m)=\tau(m)^2D_{\omega(m)}\)，及修订 rawsixinteger §3 的整平均 \(\sum_{m\le M}{\cal W}(m)\lesssim M\)。在高频用到的是**带此正权的总组矩**
\[
 \sum_{t,v,\ell}^{*}{\cal W}(tv/a_0)\sum_{n(t)}|H(n)|^{14}
             \lesssim V L_\ell\,(S G^7+G^{14})\lesssim V L_\ell S G^7 . \tag{3}
\]
原 \((v,t)=1,\ a_0\mid A,\ a_0=(A,v)\) 保在左；可合所有 \(a_0\)，至多软多除数。证明：按 (2) 补完整 \(u(t)\) 正十四矩后，有限正交只留七个 \(1/g_i\) 与另七个之和同模 \(t\)，完整因子 \(t\)。允许 \(\xi_g\) 随实际组任意，展开后以这张非负计数上包，再放回原有限范围的全部 \(g\)。两个真有理和若字面相等，则 \(\prod_{i\le14}g_i\) 不可能有一素的总指数为 1（清分母于该素只留一非零项）。故该正整数 powerful，\(\ll G^{14}\) 的个数 \(O(G^7)\)（写成 \(a^2 b^3\)），其十四有序拆分仅除数软多；每组这种元组可用全部 \(O(S)\) 个真 \(t\)。其余每元组的非零整分子 \(\ll G^{13}\)，包含重复 \(g\) 也无妨，实际 \(t=rb\) 必为其真除数，仅 \(A^{o(1)}\) 个。**不是对每个固定 \(t\) 声称十四矩都到平方根**。带权时先固定 \(v/a_0\)，因 \(t\) 只两素，\({\cal W}(tv/a_0)\le A^{o(1)}{\cal W}(v/a_0)\)，阶乘最多多两个真因子；剩余的 \(t\) 计数正是上述 \(S G^7+G^{14}\)，不能在所有复合模逐点去阶乘。\(v/a_0\lesssim V/(S a_0)\) 的整模平均、\(O(L_\ell)\) 个真 \(\ell\)、有限谱圈的 \(t\lesssim S\) 因子还原 (3)。若 \(\ell\) 用原可和长尾，先按壳截至 \(A^\epsilon L_\ell\)，成本由任高阶原壳还原。原真 PQR 角 \(7f-\sigma\le-.000588\)。亏损的 \(G/F>A^{-.0001}\) 在使用 \(1/G^7\) 时才实付。

## 2. 原完整宽谱怎样被 (3) 使用；三个 proper 的 n 并不送去非单位除法

先不加内容门。令 \(a_*=.01762\)，低 \(|H|\le G A^{-a_*}\) 用真实整 \(t\) 角能 \({\cal E}_t^+\)（twoprimeangular (4)），同一组两钟在完整 \(n\) 正范 Cauchy，成本 \(\lesssim A^{-a_*}\sqrt S\,{\cal E}_t^+\)。高集在 \(n\in U_t\) 令 \(X_1=-A/\ell(v),\ X_1=vn(t)\)。\(x=X_1/a_0\) 是 \(m=tv/a_0\) 的真实单位且 \(B_i(n)=C_m(x)\)。给 \((m,x,a_0)\) 后 \(t\mid m\) 除数软重，\(v\) 随定；\(x(v/a_0)\) 恢复短 \(\ell\)，再 \(x(t)\) 恢复 \(n\)，与 \(\eta,\theta,\alpha\) 无关。由 (3)，高集合乘 \({\cal W}(m)\) 的真实总次数
\[
          \lesssim V L_\ell U,\qquad U=(S/G^7)A^{14a_*}.
\]
用 twoprimeangular (5) 在第二方除 \({\cal W}(m)\)，两端各取正四范；第一方给上述**总**次数，根本没有将 (3) 假作逐行库存。还 \(|H|\lesssim G,\ 1/\sqrt t\) 与 \(RS^2\) 后，得
\[
                  \lesssim {J\sqrt{F U}\over S}
                          \sqrt{1+S^3J/V^2}.                              \tag{4}
\]
另外 \(e=(n,t)=r,b,t\) 三种完整支直接用 twoprimeangular §4 的真实孔范（无需 \(H\) 高或低）。固定 \(m=(t/e)v/a_0,\ t/e\mid m\) 后，真正单位 \(x=X_1/(e a_0)\) 在 \(v/a_0\) 保 \(e\ell x=-(A/a_0)\)。给该非零有号整数 \(e\ell\) 只除数软多 \(e\)；带权人口 \(\lesssim V L_\ell S/(a_0 e_*)\)，原像上界 \(\lesssim1+a_0e_*/F_0,\ F_0=D_0/S\)，\(e_*\asymp e\gg F\)。原价 \(\lesssim J/\sqrt S(1/(a_0 e_*)+\sqrt{S^3J}/V)\)，\(e=t\) 即 \(n=0\) 明收。若为数各支在低响应正方已经放全圈，重合只在正上包，原有号分支只计一次。

十六个共角 \(\nu\in\{.275278,.275298\},\pi\in\{.499572,.499592\},\eta_0\in\{.061686,.061706\},j_0\in\{.166050,\pi/3\}\)，\(\sigma=\pi-j_0,\ f=\nu-j_0-\eta_0,\ h=\nu+\sigma+\pi+\eta_0-1\)。低支对角 \(h-\sigma/2-a_*\le-.014253\)，其四异模数/面积项不大于 \(-.238955,-.095637\)；两个共内素校正仍各比对角小（见前稿 (4)）。高支 (4) 的主因 \(h+[f+\sigma-7(f-.0001)+14a_*]/2-\sigma\le-.01432733\)，保留 (3) 第二项时为 \(-.016293\)。面积 \(3\sigma+h-2\log_A V\le-.046886\)。三缺位的最坏面积 \(-.020086\)，模数 \(\le-.162683\)。因此 (1) 取保守 \(-.0142\)，还原 \(\Delta^{10}\) 后可保 \(-.0141+o(1)\)。

## 3. 两边真短整数同时限制共同内容，包括整个互素普通差

为避免从旧 clockdilation 的估计错误切截本二次相，直接在新母处理。\(\vartheta(n)=\sum_{d\mid n}u_d,\ |u_d|\le\tau(d)\)。固定真 \(d\lesssim J,\ d\mid j,k\)。令 \(M\asymp J/d\ge c_1>0\)（末段可取 \(M\asymp1\)）。两原内单位门确保每条非空双记录中 \(d\perp ss'\)。**仍用原 \(D=j/s-k/s'\) 和原 \(X_1,m,x\)**；绝不以 \(dX_1\) 冒作单位，也不假 \(d\perp t v\)。这一步同时覆盖 \(r\mid d\) 等真实边。以下每个原估计至少得到 \(M/J\lesssim1/d\)，面积一律保原尺度 \(J\) 不缩。

* 在低支完整 \({\cal E}_t^+\) 中，同 \(s\) 对角是 \(M/S\)。四异时给真 \((s,s',h_0=(js'-ks)/t,j)\) 仍以 \(t\equiv js'/h_0(s)\) 复现 \(O(1)\) 个 \(t\) 与唯一 \(k\)，每方向只 \(O(M)\) 候选；反向每非零差只真除数多个 \(t\)。故源平方 \(\lesssim S^2M^3\)。仅共享单 \(p\sim P_i,\ Q_i=S/P_i\) 时固定 \(p\)，给 \(j,q,q',h_0\) 允许 \(O(P_i)\) 个 \(t\)，给两短数仍是非零真差的除数，得到 \(P_i Q_i^2 M^3\)；几何面积分别保 \(S^2J,\ S^2J/P_i^3\)。在原 \(tv\) 正角先放 \((t,v)>1\) 后再消真实 \(t\) 的次序如前稿，不因 \(d\) 改动。
* 完整四范 (5) 对应 \(d\mid j\) 的一钟右端改为 \((m_*^2+S^3J)(S M)^2\)，这里只写模数尺度 \(m_*\)。四异方向有界原像；同 \(s\) 真零质量 \(SM\)，同 \(s\) 非零差原能 \(\lesssim SM^3\)。同 \(s=pq\) 若非零差再消 \(p\)，固定 \(p\) 后 \(d\mid(j-k)/p\)；给 \(q\) 只有 \(O(M/p)\) 个**非零**差值，若尺度过短则为空，每值至多 \(M\) 原像，平方合再于 \(p\) 取根三角可含在 \((SM)^2\)。只共 \(p\) 时，线 \(j q'-kq=\mathrm{const}\) 于 \(j,k\in d\mathbb Z\) 有 \(O(1+M/Q_i)\) 个原像；未消 \(p\) 的能量 \(\lesssim (S^2/P_i)M^2(1+M/Q_i)\)。消 \(p\) 时给 \(q,q',j/d\) 后 \(k/d\) 只有一 \(p\) 类，含 \(O(1+M/P_i)\) 个而不是无条件 \(M/P_i\)。固定 \(p\) 后正四范保 \(p\nmid m\)，源根再合 \(p\) 的平方
\[
       \lesssim P_i^2 Q_i^2 M(1+M/P_i)(1+M/Q_i)
                  \lesssim (S M)^2,                                      \tag{5}
\]
因为 \(M\gtrsim1,\ M\ll S=P_iQ_i\)。原先 \(j\) 自身的 \(p\mid j\) 不在本稿源；这不是对放开的非本原 \(j\) 声称同一 \(d\) 省。计数对偶的所有 \(m\) 仍带 \({\cal W}(m)^{-1}\)。高支及 n 缺位第一方没改，配这个真第二方即各省 \(M/J\)。
* 单独只在 \(\rho=r\) 或 \(b\) 的二次测试，下述 §4 用的是原 \({\cal E}_\rho\) 而不去另一素的原相。固定 \(\rho\) 的单素卷积核 \(e_\rho(A_2D^2+A_1D)\), \(A_2\ne0\)，在计数二范算子范 \(\sqrt\rho\)，即完整加性 Gauss；核全有限，**不需另一位作单位筛再扣**。前稿 §5 的同 \(s\) 成本 \(\lesssim M(1+J/\rho)/S\)；四异合真 \(\rho\) 的源平方 \(\lesssim S^2 M^2\)（每个非零原差只除数多 \(\rho\)），共享 \(p\) 保上述真实 \(1+M/Q_i\) 的线重。第一方仍在另一真素读 \(g\)、在 \(v/a_0\) 读 \(\ell\)。故 \(\sqrt\rho\,{\cal E}_\rho\lesssim d^{-1}A^{-.0199}\)。两个测试卷积在原有限圈内，\(D_\rho=0\) 亦保其真实值，不从正布剪零。
  
逐 \(d\) 后 \(\sum_{d\lesssim J}\tau(d)/d\) 仅软倍，得 (1) 连同原本可能完整存在的互素短钟。允许 \(\vartheta\) 是事前任何一个共同函数，未对每个事后 \(w\) 更换它。

## 4. 真实 ordinary 的抛物坐标和同一有限窗比较

对每组 \((t,v,\ell)\) 可取任意共同 \(\omega\in U_t\)、\(b_0,b_1\in\mathbb Z/t\)，定义逐行
\[
  \delta_g=b_0+b_1/y_g,\qquad
       Z_g(D)=\omega y_g(D-\delta_g)^2\pmod t.                            \tag{6}
\]
特别 \(\delta_g=z_g(t)\) 是实在的选择：\(y_g z_g=-A/v(t)\)。对每个原 \(w\) 独立选一段模 \(t\) 整圆弧 \(I_w\)，设 \(\mu_w=|I_w|/t\)。全有限 Fourier 的常量**精确为 \(\mu_w\)**。其余有符号频 \(h_1\), \(0<|h_1|\le t/2\) 的归一系数 \(\ll1/|h_1|\) 对任何弧心与长度均一致，可把振幅和端点相吸进允许依 \(g\) 的 \(\xi_g\)，然后以共同整数 \(h_1\) 合调和和。若 \((h_1,t)=1\)，\(\Phi=e_t(h_1Z_g)\) 是 (1) 的真式，因二次系数 \(h_1\omega y_g\)，新线性 \(-2h_1\omega b_0y_g-2h_1\omega b_1\)，常相只依行。若仅 \(\rho\) 活跃，同一式只在那一素是非零二次相，另素测试恰 1，故用 §3 最后一项；非零短 \(h_1\) 不会两素都缺。这样在**原普通未扭项**本身有
\[
 {1\over RS^2}\sum_w
 \left|{\cal U}_w({\bf1}_{Z_g(D)\in I_w})-\mu_w {\cal U}_w(1)\right|
              \lesssim A^{-.0142+o(1)}.                                   \tag{7}
\]
同样允许一段上的统一 BV 权，常量换真实有限平均。这里不是把 \(D\) 先看成均匀随机数再使用平方的期望；平方映射的真实零或双重原像均已在完整 Gauss 与 (2) 实计。(7) 迁移的是实际原带号普通幅：\(\inf\mu_w\ge A^{-.0134}\) 时，各行必须完整乘 \(1/\mu_w\)，还原共同实模式后可保 \(-.0006\)；若弧的权/位置要在实模式积分后解释为一道物理门，应在这些模式间取同一真实门。对所有完整 \(w\) 允许后选一个自然弧，不等于从一张已有的有限稀匹配里再选。它没有估 \(G\asymp F\) 时的原常方向，未添第六十四个全宽 exact 谱源。

---

## sourcepchirptaugraph

# 同一个固定 A 的 p 全非主谱：共同有理坐标、真实字面纤维与跨全部 g 的宽行列式图

在 (1276′)–(1278′) 的**同一双 Poisson 父**。先在原未截正根处理整个 \(p\mid A\) 子表、主角和两输入修补，随后才展开全部非主 \(\chi(p)\)。(1276′) 是根向量总误差，不是任意旧 \(h,k\) 边误差。记 \(w=u\xi,\ c=pw,\ \sigma=p\xi,\ D\asymp GR,\ KU\asymp c,\ T=p/D,\ KL\asymp R^2\)。外 \(p,\xi,u,s,t\) 各为 \(1/P,1/\Xi,1/R,1/R,1/R\) 的原 dyad 平均；\(p,\xi,u,t\) 都是真素，\(s\) 是原正父中许可的整数，\((s,tw)=1,\ 0<s<p,\ t<p,\ A\in U_c\)。以下匹配的计数前因是 (1278′) 的 \(D^2/(P U^2 L^2)\)，独立负背景的前因另除 \(p-1\)。两端各有独立而真实的 \(\gamma_g/g,V(E/L),\widehat W(-Ky/(ct)),\widehat f(-D(\sigma+g\ell)/(cg))\)，不用 \(g\)-Cauchy。不同实模式分别取原可积包；下文的 \(\lesssim\) 吸纳任意小幂，原 Schwartz 软尾先在完整的多项式长绝对和上截至任意幂，不能在未分离的截断后任换 \(p,t\) 的实帽。

## 1. 整换坐标：不必指定或同步两个 g

每一行的实际端 \(g,E,y,\ell\) 在 (1277′)，即 \(g\asymp G<\min(p,\xi,u,t),\ 0<|E|\lesssim L,\ 0<|y|\lesssim tU,\ (y,c)=1,\ sy\equiv-cE\bmod t,\ z=\sigma+g\ell,\ |z|\lesssim P\Xi,\ s y z\equiv Ag\bmod w\)。\(\ell\ne0\) 因若为零则 \(\xi\mid Ag\)；\(z\ne0\) 且 \((z,g)=1\)。特别 \(p\mid z\) 未被排除，\(p\mid \ell\) 也未被排除。取固定 \(w,s\) 共同且不看 \(p,t,g,E\) 的 \(C=[A/s]_w,\ 1\le C<w\)。取真正有号整数 \(h=(y z-gC)/w\)，并定义
\[
         \tau=h/g,\qquad a_*=(A-sC)/(sw)\pmod p,\qquad
         y\ell-A/s=w(\tau-a_*)\pmod p.                                \tag{1282′}
\]
在 \(a_*\) 中先作整除 \((A-sC)/w\)，再倒 \(s\)；在 \(\tau(p)\) 中倒 \(g\)。上式用 \(z=p\xi+g\ell\)，所以是模 \(p\) 的地址，不是两个有理数的字面相等。原 (1278′) 精确变成 \((p-1){\bf1}_{\tau=\tau'(p)}-1\)，仅限两端 \(\tau,\tau'\not\equiv a_*\pmod p\)，若任一为该类则零。实零 \(\tau=0\) 可在，不能用 \(a_*\) 或 \(\lambda=0\) 去代。原负号、\(p\mid y\) 真不在表、各真实 \(E,\ell\) 帽均未改。由 \(t\asymp u\)、\(w=u\xi\) 得 \(|h|\lesssim PU\)，故所有实 \(|\tau|\lesssim H:=P U/G\)。这是用同一 dyad 上包，不需要每个 \(p\) 的 \(U=c/K\) 完全相等。

一个有理标签写成 \(a/b\) 最简，\(b\ge1\)，零写 \(0/1\)。那么 \(g=bk,\ h=ak\)，取 \(y=kv\) 就有
\[
                  v z=bC+w a\ne0,\qquad g=bk\mid z-p\xi\ne0.            \tag{1283′}
\]
这里先由 \(y z=k(bC+wa)\) 和 \((z,k)=(p\xi,k)=1\) 得 \(k\mid y\)，不是把 \(g\) 当成无权的公因子。上述非零分别来自真实 \(y,z\ne0\) 及 \(\ell\ne0\)。因 \(|bC+wa|\) 与 \(|z-p\xi|\) 都在多项式大小内，给 \(w,s,a/b\) 后先读有号 \(v,z\) 为除数软多，给真 \(p\) 再读 \(g,k,y,\ell\) 亦仅除数软多。给真 \(t\) 后 \(E\equiv-sy/(pw)\pmod t\)，\(2L<t\) 保实际 \(E\) 至多一个（包括正负）。这给出**每个真行、每个字面有理标签、跨全部 \(g,E\)** 的软占位，每端每记录仍有 \(O(1/G)\) 的权。

## 2. 原谱中真正的字面对角，与同一行有界度

每真行的全原端数 \(\lesssim G L U T\)：给 \(g,E\) 后 \(|y|\lesssim tU\) 中一真 \(t\) 类；给 \(y\) 后 \(\ell\) 一真 \(w\) 类，在实窗有 \(O(T)\) 个。故将同一 \(\tau\) 的同端正范作直和，以 (1283′) 的软占位和两份原 \(1/g\) 得
\[
 {D^2\over P U^2 L^2}\sum_\tau
       \left(\sum_{\mathrm{end}:\,\tau}|\mathrm{wt}|\right)^2
   \lesssim {D^2\over P U^2 L^2}{LUT\over G}
   \asymp {R\over U L}\asymp\mu\lesssim A^{-.064335+o(1)} .            \tag{1284′}
\]
和中可保或弃掉 \(\tau=a_*(p)\) 原零端，只在正上界中如此做。(1284′) 对每个固定原行成立，因而在 (1278′) 中任何双向度 \(\le M_d\) 的**字面有理顶点图**，匹配与独立背景的整个绝对值都 \(\lesssim M_d\mu\)。测试可随 \(p,\xi,u,s,t\) 改，但不可在同 \(\chi\) 正交以前随其改变。这里对背景使用的是本背景自己的 \(1/(p-1)\)，不是声称图使 \(p\) 再有一份平均抵扣。此版即使固定各微端上的 \(|\mathrm{test}|\le1\)，绝对计数仍然支配；不许可一个实际顶点随微端分拆后再称原有向度不变。

## 3. 不限度、不限 y 的模比：事前给定整片真实有理边

每固定 A 及 \(s,u,\xi\)，预给一个有向图 \({\cal B}_{s,w}\) 在 \(|a/b|\lesssim H,\ 1\le b\lesssim G\) 的真正既约有理数上。它可以看 \(A,s,w\)、原共同光滑模式、全部 dyad，不看本行 \(p,t\)；有向非自边最多 \(M_e\)，字面对角可全取。图的行列度可以任意。每个非自边的
\(\Delta=a b'-a'b\ne0\) 具有多项式大小。真实匹配时 \(p\mid\Delta\)，故只 \(O(1)\) 个本 dyad 的真 \(p\)（也可仅用除数软界）。绝不要求 \(|\Delta|<P^2\)，也不以这种计数读 \(\Delta=0\)。固定上述真 \(p\) 后，先由 (1283′) 读两端 \(y,z,g,\ell\) 与 \(y',z',g',\ell'\)，未用 \(t\) 或两个 \(E\)。给一个实际首端 \(E\ne0\)，则 \(t\mid s y+pwE\ne0\)；若右端只有 \(E\) 的短 dyad 不重叠，计数只更小。非零性因 \(s,y\) 在 \(w\) 同时为单位。于是有软多真 \(t\)，再在其真实短 \(t\) 类读至多一个 \(E'\)。原素门 \(t\in U_w,\ t\ne p,\ (s,t)=1\) 保留，不虚补新素或假定素密度。

所以每一个非自边的匹配费用先有 \(L/G^2\) 的有权次数，再乘原外 \(1/(P R)\)；固定其他三外指标的平均以有界质量收回。对同边的 \(-1\) 背景不能要求 \(p\mid\Delta\)。让首个 \(p\) 遍整个真窗（至多 \(O(P)\)），对**该 \(p\)** 重做 (1283′) 和 \(t\)-除数计数；该背景自己的 \(1/(p-1)\) 恰抵此处一次自由 \(p\)，没有收第二个 \(p\)。合并旧真常数与原 \(D\asymp GR\)，得到整有理图及其任意微观子掩码（不看 \(\chi\)）的原平方绝对界
\[
        \lesssim \mu+{D^2 M_e\over P^2 R U^2 L G^2}
         \asymp \mu+{R M_e\over P^2 U^2 L}.                            \tag{1285′}
\]
例如 \(L\gtrsim A^{.025650+o(1)}\) 由 \(\mu\lesssim A^{-.064335+o(1)},\log_A R\ge.199815,\log_A U\le.238500\) 得；故 \(2\log_A P+2\log_A U+\log_A L-\log_A R\ge.819480+o(1)\)。\(M_e\le A^{.818}\) 给 \(\lesssim A^{-.001480+o(1)}\)，边可在普通高 \(y\) 比或远岔路上。此为总边数，不是每个端的可选数；若每 \(p,t\) 都另定一张同容图，只能按 (1284′) 的另一量词，不再有此 \(1/(PR)\)。

一个不依赖原顶点稠度的实例：每 \(s,w\) 任选**不超过 \(F\) 个有号整行列式非零值**，可分布于几乎最大的实高度。对每个 \(\Delta\)，给 \((b,b')\)，令 \(d=(b,b')\)。需 \(d\mid\Delta\)，整数方程 \(a b'-a'b=\Delta\) 在 \(|a/b|,|a'/b'|\lesssim H\) 内至多 \(O(1+H d)\)：其参数使 \(a/b\) 以 \(1/d\) 作步。双分母合计至多
\(\sum_{d\mid\Delta,\ d\lesssim G}(G/d)^2(1+Hd)\lesssim H G^2\)，在实际整数与非零范围因子软；无须假设 \(\Delta\) 的符号或素性。这同时得
\[
       M_e\lesssim G P U F,\qquad
       \mathrm{relative\ square}\lesssim \mu+{R G F\over P U L}.
                                                                         \tag{1286′}
\]
\(D=GR\lesssim A^{.248100},\ P\gtrsim A^{.259950},U\gtrsim A^{.236995}\)；\(F=A^{.2725}\) 仍给 \(.248100+.2725-.259950-.236995-.025650=-.001995\)。包括所有 \(0<|\Delta|\le A^{.2725}\)（取集合大小按常数倍），亦包括同样数目的任意多簇远整数。字面 \(\Delta=0\) 由 (1284′) 整付。这里没有把整个可能的 \(\asymp PUG\) 宽 \(\Delta\) 目录说成已付。

与 (1280′)–(1281′) 的交只动两臂各自记录，可用当下两份**逐对绝对界**之一，不收任何额外节省。如还从χ谱先删共同有限菜单 \(M_\chi\)，则其在本有理图交的角色核模至多 \(M_\chi\)；以 \(M_\chi\) 乘本图独立背景的原绝对计数重付，包括字面对角（该处另有 \(1/p\)）。例如 \(M_\chi\lesssim A^{.00040}\) 与 \(M_e\le A^{.818}\) 或 \(F\le A^{.2725}\) 可相容。未经整体合 \(\chi\) 的其他符号裁边、(1257′) 中的某一预选 \(d\) 皆不自动转来。本稿没有解决一般字面不等、模 \(p\) 命中的全厚差与相应独立负中心；(1282′) 是它们在同一套原权上的精确共同表示。

---

## sourcepchirpreducedgap

# 一个固定原 A 的完整 \(p\) 命中与独立负均值：真实 \(yz/g\) 比的约分差，原五标尺逐行的宽目录

本稿直接证明两个版本；左右各自保完整的真实端权，**不**由两父的总根接近推出各自裁边接近。第一个是 (1055′),(1058′),(1069′) 的原五标尺未抽、未切、物理 \(p\) 方差，第二个是 (1276′) 的整体正根修补后 (1277′),(1278′) 的整个非主 \(p\) 谱。两者在本段使用相同的真实算术记录，但实帽可不同、\(p\) 零位及均值归一也须分别写。

固定一个实际 \(i=(p,\xi,u,s,t)\)，\(p,\xi,u,t\) 不同真素，\(s\asymp t\asymp u\asymp R\) 是原先在正平方所许的整数，\((s,tw)=1,\ s<p,\ w=\xi u,\ c=pw,\ \sigma=p\xi\)，\(A\in U_w\)。用 \(Y,\ell,z,g,E\) 记端：
\[
  0<|Y|\lesssim tU,\quad (Y,c)=1,\quad sY=-c E(t),\quad
  0<|E|\lesssim L,\qquad z=\sigma+g\ell,\quad |z|\lesssim P\Xi,\quad
  sYz=A g(w),\quad 0<g\asymp G<\min(p,\xi,u,t).
                                                                       \tag{1287′}
\]
因此 \(Y(t),z(w),g(c)\) 都是单位，\(\ell\ne0\) 因 \(\xi\nmid A\)。不强求 \(z(p)\) 单位。软尾先按原足够高阶包在完整多项式长的正计数中付还。原物理版本取 \(Y=b=t k-c[\bar s]_t E,\ \ell=v,\ z=n\)，保 (1058′) 的 \(\widehat W(Y/(tU))V(E/L) f(z/N)\)、\(\gamma_g\)、\(\eta_i\)，且 \(k\) 真单位和 (1055′) 其他实门均不动；给定 (1287′) 时真实 \(k\) 无重。它的核是
\[
        {\eta_i\over p}\ z_r\bar z_{r'}
       \left({\bf1}_{Y\ell=Y'\ell'(p)}-1/p\right),
 \qquad |z_r|\lesssim \mu,\quad \mu\asymp R/(U L).                   
\]
第二版本先付原 \(p\mid A\) 全表与 (1276′)，取 \(Y=y,\ z=\sigma+g\ell\)，用 (1277′) 原两 Fourier 实帽和 \(V(E/L)\gamma_g/g\)；两端 \(Y\ell= A/s(p)\) 以外才有 (1278′) 的 \((p-1){\bf1}_{Y\ell=Y'\ell'(p)}-1\)。在其原外平均中匹配归一为 \(D^2/(P U^2L^2)\)，每份 \(1/g\) 已在，负背景再除 \(p-1\)。故两个版本在**各自真行**的真匹配前每对端的绝对权都 \(\lesssim\mu^2/p\)（除去外五窗份额），负岸 \(\lesssim\mu^2/p^2\)；\(\sum_i\eta_i\lesssim1\)，新父的五个 dyad 份额合也有界。此共同上包不是两原有号权相等的断言；特别物理 \(m=0\) 与新 \(\chi(0)=0\) 对应的 \(Y\ell=A/s(p)\) 绝不等同。

## 1. 真行地址、分母壳能量及没有 p 单位时的实际票

定义有号非零有理数 \(Z=Y z/g=a/b\)，取整数 \(b\ge1,\ (|a|,b)=1\)。有
\[
 b={g\over (|Y|,g)},\qquad Z=A/s(w),\qquad Z=Y\ell(p).
                                                                       \tag{1288′}
\]
第一式用 \((z,g)=(p\xi,g)=1\)。固定 \(Z=a/b\)，\(g=bk_0,\ Y=k_0 v,\ v z=a\ne0\)。先从 \(a\) 的真实有号因子读 \(v,z\)，再从 \(z-p\xi\ne0\) 的整除数读 \(g=bk_0\)，他的 \(\ell=(z-p\xi)/g,\ Y=k_0v\) 随定；最后由短 \(E\) 在 \(t\) 上的一类至多一个。故每个同一真行的任一字面 \(Z\) 的**整个跨 \(g,E\) 纤维**只除数软多。此论证不依 \(a/b\) 的负正，也不需要把 \(Y,z\) 在 \(p\) 一律扩成单位。

在一个 \(b\asymp B\le O(G)\) 的 dyad 壳，\((|Y|,g)=g/b\gtrsim G/B\)。对给定真 \(g,E\)，以所有 \(k_0\mid g,\ k_0\gtrsim G/B\) 的并上包；\(k_0\) 和 \(t\) 互素，因此 \(|Y|\lesssim tU,\ Y\equiv-cE/s(t), k_0\mid Y\) 仅有 \(O(1+U/k_0)\lesssim U B/G\) 个（\(U\gg G\) 留幂余量）。给 \(Y,g\)，原 \(\ell\) 在 \(w\) 只有一个真类且最多 \(O(T)\) 个，\(T=p/D,\ D\asymp GR\)。真实端总数 \(\lesssim L U T B\)。令 \(v_i(Z)\) 为该字面标签的**整端绝对权和**，权用 \(|z_r|\) 或在新父以 \(D/(U L)|\gamma_g/g|\) 乘两实帽及 \(V\)，两者皆 \(\lesssim\mu\)。则两边独立模式各有
\[
 {1\over p}\sum_{b(Z)\asymp B} v_i(Z)^2
     \ \lesssim\ {\mu^2 L U T B\over p}\asymp\mu\,{B\over G}.
                                                                       \tag{1289′}
\]
这里一个 \(k_0\) 是真实 gcd 的除数，不是推测两个不相干的 gcd 有所平均。软帽从各原端继承，若两臂函数不同，分别取其包。

真实 \(p\) 匹配而 \(Z=0(p)\) 时，两端 \(z,z'\) 都是 \(p\) 倍。写 \(z=p z_0\ne0,\ |z_0|\lesssim \Xi\)。不可能 \(z_0=\xi\)（否则 \(\ell=0\) 或 \(\xi\mid z\)）。\(g\mid z_0-\xi\ne0\)，故对每 \(z_0\) 只有软多真 \(g,\ell\)。给 \(E\)，由 \(sYz=Ag(w)\) 与 \(sY=-pwE(t)\) 锁 \(Y(wt)\)，而 \(tU\ll tw\)，成立时实 \(Y\) 唯一或仅常数个。于是逐行整个真实 \(p\) 零的正匹配、连其任意子掩码，绝对值
\[
                       \lesssim {\mu^2 L^2\Xi^2\over P}
                       \asymp {R^2\Xi^2\over P U^2}
                       \ll A^{-.03372+o(1)}.                          \tag{1290′}
\]
它不依整 \(s\) 的平均；独立负背景下文自有全 \(w\) 论证，不以此零对提供混合端的误差。新的非主谱禁栏也不会在证明中被填回有号主值。

## 2. 约分的分子减分母可从两个真壳互读，不虚乘 \(G\)

给两端 \(Z,Z'\ne0\) 的比写成 **真正既约且有方向的有理数** \(Z'/Z=\alpha/\beta,\ \beta>0\)，令 \(\delta=\alpha-\beta\)（允许大于 \(P\)、负号以及跨符号实帽）。固定 \(Z=a/b\) 及有号整数 \(\delta\)，若 \(Z'\) 的真分母 \(b'\asymp B'\)，则其可能的**不同有理数**至多
\[
                         \lesssim 1+B'/B,\qquad b\asymp B .           \tag{1291′}
\]
确实令 \(d=(\beta,|a|),\ e=\beta/d,\ f=(|\beta+\delta|,b)\)。由 \((\beta,\delta)=1\) 得 \((\beta+\delta,e)=1\)，且 \((a/d,be)=1\)，故 \(b'=be/f\) 为约分后的分母，\(d\mid |a|,\ f\mid b,\ (d,f)=1\)。整 \(e\equiv-\delta/d(f)\)，而 \(0<e\ll f B'/B\)；每 \((d,f)\) 至多 \(O(1+B'/B)\) 个真实选择，还原 \(\beta,\alpha,Z'\)。\(\delta=0\) 实际仅 \(\alpha=\beta=1\)。逆向的约分差为 \(-{\rm sgn}(\alpha)\delta\)，因此把正负两种差都给一侧只常倍，反度同理 \(\lesssim1+B/B'\)。无论 \(\delta,\alpha,\beta\) 比当前计数的周期大多少，均未从零求除数，所用真实 \(|a|,b\) 只有多项式大小。

两端在 \(w\) 都是同一真单位 \(A/s\)，故 \(\alpha,\beta\) 在 \(w\) 均为单位且 \(w\mid\delta\)。正匹配除去 (1290′) 后两端又同为一 \(p\) 单位，由真既约表示亦有 \(p\mid\delta\)，故 \(c\mid\delta\)。此处没有强求 \(p\mid A\) 或 \(Z(p)=A/s(p)\)。特别在独立负中心，不许要求 \(p\mid\delta\)。

## 3. 全宽目录的双岸界与真正尚缺的一块

每个真实 \(i\) 自选任意有号整集合 \(\mathscr D_i\)（确定同一个目录后用于该行所有微端），记 \(M_c=\#(\mathscr D_i\cap c\mathbb Z),\ M_w=\#(\mathscr D_i\cap w\mathbb Z)\)，只需数实际可达的有界总范围。选择可依整行、实模式及事后已知的绝对权，因为以下对所有集合同时成立；若需要在合 \(\chi\) 后用 (1278′)，该目录不可依还未合掉的 \(\chi\)。按 (1291′)，两个壳之间的 \(p\) 正匹配图双度分别至多 \(M_c(1+B'/B)\)、\(M_c(1+B/B')\) 乘软。直接在两份 \(v_i\) 作行列 Schur，乘 (1289′) 的两根；因
\[
 \sqrt{(1+B'/B)(1+B/B')\,BB'}/G=(B+B')/G=O(1),
\]
每对壳只付 \(\lesssim\mu M_c\)。独立负中心照同样步骤但只用 \(w\mid\delta\)，以其本来的 \(1/p\) 得 \(\lesssim\mu M_w/p\)。可分两边各自有号、分别取绝对，亦可在两岸加共同微端子掩码，只需其支确实在上述真总目录内。合对数多壳和 (1290′)，两个原版本各自有
\[
    |\text{该约分差集合的真实中心有号分量}|
       \lesssim A^{-.03372+o(1)}+\mu (M_c+M_w/p).                    \tag{1292′}
\]
特别可取逐真行 \(M_c\le A^{.063},\,M_w\le p A^{.063}\)，无论目录是否连续，原相对平方 \(\lesssim A^{-.001335+o(1)}\)。也可取**全部** \(|\alpha-\beta|\le A^{.6725}\)，不限制约分分子及分母的各自大小，更不限制两个原 \(Y,Y'\) 的比。甚至任意同长度的一个移动实区间都有相同 \(M_c,M_w\) 上包。这时 \(M_c+M_w/p\lesssim1+A^{.6725}/c\)，由 \(\log_A c\ge .259950+.149950+.199815=.609715\) 得
\[
                  \lesssim A^{-.001550+o(1)}.                         \tag{1293′}
\]
如已在新父先扣 (1275′) 的 \(M_\chi\le A^{.00040}\) 个共同非主方向，该谱/实图交的确切角色核点态至多 \(M_\chi\)，仅乘本图独立背景的那份 \(\mu M_w/p\) 另还；不能用单方向整幅小去删其任意子边。原 (1069′) 不需这些人工角色，也没有把上游 \(e_g\) 的实帽相位和另一父的实模式强行认同。两份实图均给逐绝对子掩码，所以可在**各自父内**合已付的物理子图、交只计一次。尚未估的是真实大约分差（或不在选中目录）的完整有号偏差；即使一行可自选最重的规定数量，不能把一般余图说成这一人口规模。

---

## sourcepchirppackets

# 固定原偶数：按每个真 (p,ξ,s) 任取 p 地址的整个逆相子空间

固定同一个原 \(A\)，令 \(i=(p,\xi,u,s,t),\ w=u\xi,\ \sigma=p\xi,\ c=pw\)。\(p\asymp P,\xi\asymp\Xi,u,s,t\asymp R\)，\(K U\asymp c,\ KL\asymp R^2,\ D\asymp GR,\ \mu=R/(UL)\)；\(A\in U_w,(s,wt)=1,\ s,t<p\)，真 \(t,u,\xi,p\) 为相应的不同素，\(s\) 可为原先准许的整行。以下所有预算是相对**平方**，\(\lesssim\) 允许除数和原光滑帽的任意小软幂。结论有两个不同的母式：先直接估 (1069′) 与 (1278′) 中完整的原物理 \(p\) 地址；再从 (1218′)–(1221′) 的原共同源，另证一族相干逆相向量的真实正投影。二者间不转运任何已剪行对的有号掩码。

## 1. 每固定 p,ξ,s 的两余素平均，无须一个跨 p 的短整代表

每个真实 \((p,\xi,s)\) 任给 \(q\in\mathbf F_p\)，包括 0；既不限制 \(q\) 的有理高度，也不要求不同 \((p,\xi,s)\) 共用同一个值。暂不准 \(q\) 随 \(u,t\) 再变。下述表既覆盖 (1069′) 的原 \(Y=tk-c[\bar s]_t E,\ z=n,\ell=(z-\sigma)/g\)，也覆盖 (1277′) 的两个实 Poisson 输出 \(Y,z,\ell\)。两个母各自保其完整实帽及算术 \(\gamma_g\)，只在做绝对上包时用下列共同的真条件：
\[
\begin{gathered}
 g\asymp G,\quad (g,c)=1,\quad 0<|E|\lesssim L,\quad (Y,c)=1,\quad |Y|\lesssim tU,\\
 z=\sigma+g\ell,\quad |z|\lesssim P\Xi,\quad |\ell|\lesssim P\Xi/G,\quad
 sY=-cE\ (t),\qquad sYz=Ag\ (w),\qquad sY\ell=q\ (p).
\end{gathered}                                                        \tag{1294′}
\]
这里 \(g<\min(p,\xi,u)\)、\((g,z)=1\)，且 \(Y,z,\ell\) 字面非零；最后一项因 \(\xi\mid\sigma\) 而 \(\xi\nmid z\)。没有另加 \(p\nmid z\)。定 \(g,E,Y,z\) 后原 \(k\) 唯一，或在 (1268′) 中原 \(x(c)^*\) 及两份整提升唯一；不能再加一次 Fourier 或 CRT 重数。令 \(S_i(q)\) 为这些记录的正绝对质量，包含原 \(\mu_i\asymp\mu\) 与有界实权。对新父将 \(D/(U L)\cdot|\gamma_g|/g\) 纳入同尺度 \(\lesssim\mu\)；实际可依真实 \(g/G,c/\widehat C\) 带有有界因子。所有门只要少了真记录仍由这一正包控制。可先在原 Schwartz 帽的任意小幂主窗内计数，外部以相应多阶包分层重付。

一方面逐固定 \(i,E,Y\) 时，\(z/g\) 在 \(w\) 的类是 \(A/(sY)\)，在 \(p\) 的类是 \(q/(sY)\)，因 \(z/g=\ell(p)\)。若两有号 \(z/g\) 同类，则 \(c\mid zg'-z'g\)，且 \(2(P\Xi)G\ll c\)，故字面相等；两分数都既约且 \(g,g'>0\)，真 \((g,z)\) 唯一。\(Y(t)\) 已定，原窗只 \(O(1+U)\) 个 \(Y\)。另一方面，下面这个一阶比逐行峰值小一整份 \(R\)：
\[
 \sup_i\sup_{q\in\mathbf F_p} S_i(q)\lesssim R,\qquad
 \sup_{p,\xi,s}\sup_{q\in\mathbf F_p}
       {1\over R^2}\sum_{u,t\text{ 实际行}}S_i(q)\ \lesssim 1 .
                                                                         \tag{1295′}
\]
前式即 \(\mu L U\asymp R\)，特别不是给每 \(g\) 留一份 \(R\)。

证后式。所有 \(s,p,\xi\) 已固定，不再由任何非零差反读这三个参数。由 \(\xi\mid\sigma\) 有 \(sY\ell=A(\xi)\) 且 \(\xi\nmid\ell\)。若 \(q\ne0(p)\)，还必有 \(p\nmid\ell\)，每个 \(\ell\) 使 \(Y\) 在 \(p\xi\) 只一类。共同实窗 \(|Y|\lesssim R U\) 真比 \(P\Xi\) 长：即使用独立角，\(.199815+.236995-.260050-.150050=.026710>0\)。因此所有 \((Y,\ell)\) 的数为 \(\lesssim(\sigma/G)(RU/\sigma)\lesssim RU/G\)。若 \(q=0\)，\(Y\in U_p\) 使 \(p\mid\ell\)，**非零** \(\ell\) 的计数 \(\lesssim\Xi/G\)；每个 \(\ell\) 只要求 \(Y\) 的一个 \(\xi\) 类，所得还是 \(\lesssim(\Xi/G)(RU/\Xi)\)。这不是假设长度小于 \(p\xi\) 的 \(\ell\) 模 \(p\xi\) 等分布。

然后给 \(g,E\) 只要 \(O(GL)\) 次。令
\[
       H=sY(\sigma+g\ell)-Ag .
\]
\(H\ne0\) 时 \(u\mid H\) 只软多枚真 \(u\)；再由 \(t\mid sY+p\xi uE\ne0\) 读真 \(t\)，非零因 \(u\nmid sY,\ u\mid p\xi uE\)。这里 \(Y\) 的窗早用共同 \(R U\)，真实缩窗/依行移相留在系数包，不用被回读的 \(t\) 第二次带来密度。故这种总数 \(\lesssim R U L\)。若 \(H=0\) 则 \((z,g)=1\) 给 \(sY=g v,\ vz=A\ne0\)。固定 \(p,\xi,s\) 后从 \(A\) 读 \(v,z\)，再从 \(z-\sigma\ne0\) 读 \(g\)（\(\xi\nmid z\)），即定 \(Y,\ell\)。自由 \(u\) 只 \(O(R)\) 个、\(E\) 至多 \(O(L)\)，真 \(t\) 仍由前一非零式读。此支至多 \(\lesssim RL\)。全数乘 \(\mu/R^2\) 即 (1295′)，没有为 \(H=0\) 枚举空除数。

## 2. 完整物理地址及其真正的独立负端

对每个真实 \(p,\xi,s\)，现在可任取不超过 \(M\) 个**相异 \(p\) 类**的集合 \(\mathcal Q_{p,\xi,s}\)，允许审视全部真行后作该选择，但必须给所有 \(u,t\) 用同一集合；(1295′) 是对迄于此的 \(\sup_q\) 一致式。按原五标尺 \(\eta_i\lesssim(P\Xi R^3)^{-1}\)，有
\[
 \sum_i {\eta_i\over p}\sum_{q\in\mathcal Q_{p,\xi,s}}S_i(q)^2
       \lesssim {MR\over P}.                                         \tag{1296′}
\]
在原 (1069′) 取 \(\Omega=Y\ell,\ \lambda_{\rm phys}=\Omega/(wt)(p)\)；上述**整地址**是 \(s\Omega\in\mathcal Q\)，不是切原 \(\lambda=0\) Fourier 帽。正命中只在两端同 \(q\) 时存在，逐绝对正由 (1296′)。独立负端若任一端落入菜单，用原全部地址 \(\sum_q S_i(q)\lesssim p\)（(1070′)，或 \(G L U(1+\sigma/(Gw))\mu\lesssim p\)）及 (1295′)，故整个带任一所列端的负项 \(\lesssim M/P\)。这包括 \(q=0\) 而不将它认成整 \(p\) 均值。新父 (1278′) 的独立副本究竟是 \(-1\)，其前因是正命中系数的 \(1/(p-1)\)，同样由该界；这里两臂均还要求 \(Y\ell-A/s\ne0(p)\)，不能把旧父的 \(q=A(p)\) 正栏硬搬入一个实际为空的新栏。若保两独立原实模式，各用其有界正包即可。这够付例如 \(M\le A^{.058}\) 个整个原地址，相对平方 \(\lesssim A^{-.001890+o(1)}\)，而非原方差对全部 \(p\) 个地址已小。

## 3. 不是形式上的换名：原共同源的相干逆相子空间

在未选 fixed-\(A\) 的 (1218′)–(1221′) 正母，同每个真 \(i\) 的 \(\lambda\in U_p\) 计数内积上，定义单位向量
\[
 B_{i,q}(\lambda)={1\over\sqrt{p-1}}e_p\!\left(-{q\over st w^2\lambda}\right).
                                                                        \tag{1297′}
\]
测试对象是原 \(v=T\Gamma\)，其中保整 \(h,k,E,g\) 与真实算术 \(e_g(h\bar u),e_t(-kE/s)\)；测 \({\cal U}v\) 时改用 \({\cal U}B_{i,q}=e_p((A-q)/(st w^2\lambda))/\sqrt{p-1}\)。因此 \(q=A(p)\) 是 (1267′) 那一个换相后的常向量；\(q=0(p)\) 是未经换相的常向量，不是人工 \(\lambda=0\)。原行标量要在等权 \(\lambda\) 的正父先分出，只以正有界包上估；绝不将不等权的 \(\lambda\) Gram 当作下述真 Gram。

为同时处理全部所列 \(q\)，先在完整 \(\lambda\) 向量上依 (1276′) 把两处 \(w\) 的一输入 Kl 换为两输入。该处只用原 \(|\mathcal U_\lambda|=1\) 与 \(\lambda\) 正 Parseval，故在本投影前可直接用其**一份**总平方误差 \(O(A^{-.14+o(1)})\)；依 \(q\) 取不同的 \(p\) 补值尚未发生。令 \(a_q\) 为模 \(c\) 的元素，其 \(w\) 处为 \(A/(st)\)，\(p\) 处为 \(q/(st)\)。对 \(0<|h|\lesssim D<p,\ k\ne0\)，在 \(\langle v,B_{i,q}\rangle=\sum_\lambda v_\lambda\overline{B_{i,q}(\lambda)}\) 的 \(p\) 和真换 \(x=w h\lambda\ (p)\)；于是
\[
 {1\over\sqrt p}\sum_{\lambda\ne0}e_p\!\left(\lambda h k+
                 {q\over st w^2\lambda}\right)
 ={1\over\sqrt p}\sum_{x(p)^*} e_p\!\left({kx+a_qh/x\over w}\right).
                                                                        \tag{1298′}
\]
**\(q=0\) 也真等**，因为换元只用 \(w,h\) 单位，并不以 \(q\) 倒置。两余处是相同的双输入 CRT，故仅余原 \(\sqrt{p/(p-1)}\) 和 \(c^{-1/2}\sum_{x(c)^*}e_c(kx+a_qh/x)\)。若前置另行支付 \(p\mid A\) 的完整真 \(p\) 块就仅对剩余行操作；本身 (1298′) 无须 \(A\in U_p\)。

为两次 Poisson 须补 \(h=0\) 或 \(k=0\)，这次不能以 \((q,p)=1\) 估第二轴。单零的真实 Ramanujan 为 \(c_c(k)/\sqrt c,c_c(a_qh)/\sqrt c\)；后一绝对至多 \(p\sum_{d|(w,h)}d/\sqrt c\)，因为 \(a_q\in U_w\)。真非零整数窗求和不添虚一，原 \(O(L)\) 个 \(E\) 连同 \(B_{u,c}(0)\) 的真实有界包。双零只一份 \(\varphi(c)/\sqrt c\)。因此单个 \(q\) 该填轴的原相对平方
\[
       \lesssim {1\over P}\left(1+{K^2+p^2D^2\over c\widehat C}\right)
       \lesssim 1/P ,
\]
用 \(c\asymp\widehat C,\ pD,K\ll c\)。合 \(M\) 测试最多 \(O(M/P)\)；并不假设 \(q=0\) 上的 \(p\) 局部乘子一般有 Weil 常数。真正源的孔费 (1219′) 若需回原根，照旧只在整根范回一次。

所填整行按 (1268′) 真 \(k,h\) 实 Poisson。\(Y=t(x-cm)-cE[\bar s]_t,\ z=g([a_q/x]_c-cm')+c[\bar u]_g\)，两实帽为相同的 \(\widehat W(-KY/(ct)),\widehat f(-Dz/(cg))\)。\(x=Y/t(c)\) 单位并由 \(Y\) 读回；\(a_q/x\) 的 \(p\) 处可为 0，绝不要求 \(z\in U_p\)。两个 CRT 条件正给 (1294′)：\(sYz=Ag(w),\ sYz=qg(p)\)，及 \(z=\sigma(g)\)、\(sY=-cE(t)\)。完整原系数前因 \(\sqrt{p/(p-1)}DK/\sqrt c\)，每条另有 \(\gamma_g/g\)，没有不随 \(g\) 的额外 \(\sqrt G\)。原 \(T\) 的 \((P\sqrt\Xi)^{-1}\)、外 \((\widehat C L^2)^{-1}R^{-3}\) 平方归一，合真 \(p,\xi\) 还五平均后为
\[
 {D^2\over P U^2L^2}\left|\sum_{g,E,Y,z}{\gamma_g\over g}\,
                 V(E/L)\widehat W\!\left(-{KY\over ct}\right)
                 \widehat f\!\left(-{Dz\over cg}\right)\right|^2
 \ \lesssim\ {S_i(q)^2\over P}                                       \tag{1299′}
\]
（此式表示五平均内的比较；\(\widehat C/c,\ p/P\) 的有界因子保在权中）。逐实际模式证明，再以原可积权/根范 Minkowski 合回。现在同一行不同 \(q\) 向量的有限 Gram 是 \((pI-\mathbf1\mathbf1^*)/(p-1)\)，只在所列相异 \(q\) 的子表使用；若 \(m_i=|\mathcal Q|<p\)，最小特征值为 \((p-m_i)/(p-1)\)。因此对本来 \(\lambda\) 向量投到这些方向的**线性张成空间**之正交投影 \(\Pi_{i,\mathcal Q}\)，有
\[
 {\cal H}(\Pi_{\mathcal Q} T\Gamma)
    \lesssim A^{-.14+o(1)}
       +{P\over P-O(M)}\,{M(R+1)\over P},\qquad 1\le M=o(P).
                                                                        \tag{1300′}
\]
已正投的向量允许在 \(i\) 上以任意相干系数组合，并不是每 \(q\) 另给一次相同的输入能量。上式涵盖真实 \(\lambda\in U_p\) 的**整体**正比较和这些真相位，未对原 \({\cal U}{\cal D}{\cal U}^*\) 的事后有号边声称一般投影单调。\(M=1\) 得原相对平方 \(\lesssim A^{-.059890+o(1)}\)；\(M\le A^{.058}\) 仍 \(\lesssim A^{-.001890+o(1)}\)。所列方向不得按 u,t 拆成新的独立地址；若填满 \(p\) 个 \(q\) 则下界特征值亦不再合用。完整高连接部分的原正命中与所有真负 DC 仍待比较。

---

## ellrawjointparabolictransport

# 指定偶数的 PQ：原互素双钟同时在两外素的有号抛物窗；一个真短整数及两个非零除数

从 [#517 §2 (3),(4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 未抽的原两钟来，不对上文已切过的有号目录重用正范。记原真素 \(u>d\asymp N,\ r,s,t\asymp S,\ u-d=g\ell,\ 1\le g\ll F,\ \ell\asymp P=N/F<u,\ (A,urd\ell)=1,\ c=ur,\ C=NS,\ {\cal N}=N^2S\)。各内素不除 \(A\)（可在共同列上置零）。以下两份公共有界复列 \(a_{sj},b_{tk}\)，真实 \(s,t\ne r,\ 0<|j|,|k|\ll J\le H<\min(u,r)\)；端点常数不越过素尺度。写
\[
 \rho=j/s-k/t,\quad v=\rho(u),\quad z=\rho(r),\quad
 x_\ell=-A/(r\ell)(u),\quad y_g=Ag/(ud)(r).
\]
对每行 \(w=(u,r,\ell,g)\)，原有号平方的线性版本为
\[
 T_w(\Phi)=\sum_{s,t,j,k}a_{sj}\bar b_{tk}\,
     \theta((|j|,|k|))\,e_u(x_\ell v)e_r(y_g z)\Phi_w(v,z),              \tag{1}
\]
\(\theta\) 为任一共同有界函数，尤其可直接取两真短钟互素。相同下标的真素孔在(1)不放；外层可对每行取绝对。此处 \(A\) 不做均值。借 PQR rawsixunmarkedphysicalparabola 的倒 \(g\) 恒等，但此处**同时调制整个大于小素的另一外页 \(u\)**，其真实角能、逐 \(r\) 源、两个新轴孔都须另作，非从两个单素试验相乘。

**定理。** 每个 \(c=ur\) 事后任选 \(q_c(u)\)；给每个 \((u,r,\ell)\) 另选 \(\alpha\in\mathbb F_r^\times,\eta,\zeta\in\mathbb F_r\)。三者可随这些真实组及固定输入而改，但不随同组的 \(g\) 改；\(q_c\) 不随 \(\ell,g,s,t,j,k\) 改。令
\[
 \Phi_w(v,z)=e_u(q_c v)\,
  e_r\{\alpha y_g z^2+[(\eta-1)y_g+\zeta]z\}.
 \qquad
 \frac1{{\cal N}S^2}\sum_w |T_w(\Phi)|\ll A^{-.0119}.                    \tag{2}
\]
相应选择在所列各自的层均可取最大；每行可另吸模一常相。不论 \(q_c\) 是否为零，证明均保完整 \(u\) 周期。把 (2) 用在任一 \(c\) 圆弧的各个真实频率，而不是只截一个 Fourier 小窗，见 §3。

## 1. 原抛物相的高低与加了任意 \(q_c\) 后的真正低端正能

先在共同内容展开 \(\theta(n)=\sum_{b\mid n}t_b,\ t_b=(\mu*\theta)(b),\ |t_b|\le\tau(b)\)，以下单做 \(b\mid j,k,\ M\asymp 1+J/b\lesssim J/b\)（非空的 \(b\ll J\)）。不改幂相中的原 \(\rho\)。定义
\[
 B_i(n)=\sum_{s\ne r,\,b\mid j}a^i_{sj}\,
       e_u((x_\ell+q_c)j/s)e_r(nj/s).
\]
真实 \(d\) 素门仍在 \(g\) 的原子表；只将外绝对线性化成每行 \(|\xi_w|\le1\)。完整奇素二次 Gauss 的概率归一系数模为 \(r^{-1/2}\)，相是 \(-(n-\zeta-\eta y_g)^2/(4\alpha y_g)\)。用
\(1/y_g=u^2/(Ag)-u\ell/A\pmod r\)，常相入 \(\xi_g\)、共同 \(n\) 相单留，故每组的有号贡献是 \(r^{-1/2}\sum_{n(r)} H(n) B_1(n)\bar B_2(n)\)，其中
\[
 |H(n)|=\left|\sum_{g\ {\rm true}}\xi'_g
      e_r\left(-\frac{u^2(n-\zeta)^2}{4A\alpha g}\right)\right|,
 \qquad |\xi'_g|\le1 .
\]
二次参数在 \(r\) 单位，每个值至多两原像，含 \(n=\zeta\)。令 \(a=.01572\)，高定义为 \(|H|>F A^{-a}\)。有**合组**的真实高位数
\[
 \sum_{u,r,\ell}\#\{n\text{ 高}\}\lesssim NSP\,U_a,\qquad
 U_a=(S/F^7+1)A^{14a}.                                                  \tag{3}
\]
确切说正十四矩不超过 \(O_\epsilon(A^\epsilon)NP(S^2 F^7+S F^{14})\)。先还每组完整 \(n\) 圈，至多二原像，整加性正交只保七倒数与七倒数的真实同余。若字面有理等，则十四个 \(g\) 的乘积是 powerful（有某素总指数为 1 时清分母模该素只存一项），至 \(O(F^{14})\) 的 powerful 数由平方乘立方计 \(O(F^7)\) 个，每积的有序分法只除数软多。其余由非零交乘整数读 \(r\) 真除数；先给十四 \(g\) 后才数 \(r\)，不假逐 \(r\) 有平方根。每个真实 \(u,\ell\) 用上限 \(NP\)，每个整加频和有 \(r\ll S\) 一份。原所选 \(\xi'_g\) 及三个组参数未要求彼此独立。

低支用 \(|H|\le F A^{-a}\)，两完整 \(B_i(n)\) 的正范。定义相对 \({\cal N}S^2\) 的 \({\cal E}_{r,q,b}^+\) 为：对真 \(u,r\)、原整 \(\ell\) 窗、各 \(\lambda(r)\)，将 \(B_i\) 去掉 \(e_r(nj/s)\) 后只留 \(j/s=\lambda\)，平方合，再乘 \(O(F)\) 覆盖原每组的 \(g\) 数。低支总价至多 \(A^{-a}\sqrt S\,{\cal E}_{r,q,b}^+\)。这里必须重付 \(q_c\)；不能把先前 \(q_c=0\) 时已合 \(r\) 的单张表照用。有
\[
 {\cal E}_{r,q,b}^+\lesssim
 \frac M S+\frac{M\sqrt F}{S^{3/2}}+
 \frac{M\sqrt{FJ}}{N\sqrt S}+\frac{F M^2}{NS}.                         \tag{4}
\]
证明：同内素且同角必真 \(j=k\)，只 \(SM\) 总重。异素 \(r h=jt-ks\ne0,\ |h|\ll J,\ (h,st)=1\)。这一次**每个真 \(r\) 各定一表** \(\gamma_{r,b}([st:h])\)：给 \(r,s,t,h\) 后两短位由各自模素唯一；反过来给两素两短位才按真非零差的除数读 \(r\)。因此 \(\sum_r\|\gamma_{r,b}\|_2^2\lesssim S^2M^2\) 且 \(\sum_r\|\gamma_{r,b}\|_1\lesssim S^2M^2\)。不是按每 \(r\) 付 \(S^2 M^2\)，亦不在 \(q_c\) 中偷掉 \(r\)。在 \(P_u^1\) 的真有限页测试为
\(H_{u,r}(z')=\sum_\ell e_u((r q_c-A/\ell)z')\)。至多一 \(\ell\) 使此频为零；直接用 \(F N\sum_r\|\gamma_{r,b}\|_1\)，归一是 (4) 末项。其余补 \(\infty=0\) 后全射影零均，各真 \(\ell<u\) 的频不同，所以 \(\sum_{r,u}\|H_{u,r}^{\rm nz}\|^2_{\rm prob}\lesssim S N P\)。按各 \(r\) 用 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 在 \(S^2\times J\) 的真本原方向，然后对 \(r\) Cauchy，一次开根 \(F\sqrt{N^2+S^2J}\,SM\sqrt{SNP}\)。除回 \({\cal N}S^2\) 是中两项。输入实帽可有界、共同即可；未按任意源在某一点猜测短和。

## 2. 高端真正双单位，以及新出现的 \(\ell\) 单孔

高端 \(|H|\ll F\)。给 \(c,h'=x_\ell+q_c,n\) 可唯一读真 \(\ell\)（\(0<\ell<u\)），\(g\) 已在 \(H\) 内。两非零位上对应整 CRT 单位 \(X/r=h'(u),\ X/u=n(r)\)。对各公共列在所有 \(c\) 和单位 \(X\) 上的四矩
\[
 \sum_{c,X\ {\rm unit}}\left|\sum_{s\ne r,b\mid j}a_{sj}e_c(Xj/s)\right|^4
       \lesssim (C^2+S^3J)\,S^2 M^2 .
\]
合真实 \(\rho=j/s-k/t\) 的平方能：异素只常数原像；同素非零差为 \(b\) 的非零倍数、每差 \(O(M)\) 重，给 \(SM^3\le S^2 M^2\)；真零 \(SM\)。在 \(S^2\times SJ\) 盒用 #571 双素计数对偶；全有限双单位加频分别杀掉全部 proper 项。任何含 \(s=r\) 的非零既约分母在无穷，字面零的唯一虚多同 \(s=t=r,j=k\) 每个 \(X\) 只 \(O(M)\) 并在上式内。由 (3)、正四矩和真实 \(1/\sqrt r\)，高双单位的归一价
\[
  \lesssim {M\sqrt{F U_a}\over S}\sqrt{1+S^3J/C^2}.                    \tag{5}
\]
没有按每组给一份高集 (3)。

三项缺位可先在完整 (2) 处理；低支的正上包若含这些点只是正范重叠，不在有号分解重复领省。若 \(h'=0,n\ne0\)，每 \(c\) 仅一 \(\ell\)，\(B_i(n)\) 为 \(r\) 一钟；给 \(r,n\) 最多 \(O(N)\) 个 \(u\)。单素非零加频正范 \((S^2+SJ)SM\)，在归一后成本 \(\lesssim F M/(N\sqrt S)\)。若 \(n=0,h'\ne0\)，每 \(u,h',r\) 至多一 \(\ell\)，故给 \(u,h'\) 的重 \(\lesssim S\)；先补 \(s=r\) 并用单素非零正范 \((N^2+SJ)SM\)，再把每行 \(O(M)\) 的人工钟还于平方，成本 \(\lesssim FM/S^{3/2}+M^2/S^{5/2}\)，这里 \(SJ\ll N^2\)。若 \(h'=n=0\)，只有 \(O(NS)\) 个组，真实两钟各 \(\lesssim SM\)，给 \(F M^2/(N\sqrt S)\) 而非将该点看成双单位。以上两次一钟大筛皆用 \([s:j]\) 有界原像，面积 \(SJ\)。各式至少省 \(M/J\lesssim 1/b\)；以 \(\sum_{b\ll J}\tau(b)/b\) 软费重合真正原 \(\theta\)。

十六 PQ 原角（\(\nu=.275278/.275298,\pi=.499572/.499592,\eta_0=.061686/.061706,j_0=.166050/.172850,\sigma=\pi-j_0,\ f=\nu-j_0-\eta_0,\ h=\nu+\sigma+\pi+\eta_0-1\)）。低端四项最坏 \(-.012353,-.155353,-.012040,-.069971\)，高端 \(S/F^7,1\) 各 \(-.012179,-.029593\)，且 \(S^3J/C^2\ll A^{-.046896}\)。两单零、双零的最坏上界依次为 \(-.224389,-.282633,-.054251\)（单 \(u\) 的补孔项 \(-.490179\)）。故 (2) 留 \(-.0119\)。

## 3. 原模差怎样真的搬进同一张二次图

取任意每 \(c\) 一枚 \(q_c(u)\)（可为零）；每 \((u,r,\ell)\) 取 \(\omega\in\mathbb F_r^\times,\ b_0,b_1\in\mathbb F_r\)，\(\delta_g=b_0+b_1/y_g\)。在**整个 \(c\) 圈**定义
\[
       Z_w=u\,\omega y_g(z-\delta_g)^2+r q_c v\pmod c .
\]
对每真行选任一整圆弧 \(I_w\)，把 \(\mu_w=|I_w|/c\) 作为一个真整圈密度，不乘两张轴各自的密度。则
\[
 {1\over{\cal N}S^2}\sum_w\big|T_w({\bf1}_{Z_w\in I_w})-\mu_w T_w(1)\big|
                        \ll A^{-.0119}.                                  \tag{6}
\]
证明：原指标在 \(c\) 的概率 Fourier 常项确是 \(\mu_w\)，其余有号最短代表 \(i\) 的系数 \(\ll1/|i|\)，行幅及弧心相入 \(\xi_g\)。若 \(r\nmid i\)，新增的 \(u\) 相是 \(i q_c\)（若 \(u\mid i\) 它恰是 0，不作非主处理）；\(r\) 二次系数 \(i\omega y_g\)，实际线性相的 \(\eta=1-2i\omega b_0,\ \zeta=-2i\omega b_1\)，常相只依行。用 (2) 并按共同 \(i\) 合调和级数。若 \(r\mid i\) 且 \(i\ne0\)，则 \(i=r m,\ 0<|m|\le u/2,\ u\nmid i\)，无 \(r\) 的二次试验，只剩原 \(r\) 相及新增 \(u\) 相 \(r m q_c\)。按共同的真 \(m\) 重排，各行系数 \(\ll1/(S|m|)\)。一个任意依 \(c\) 的纯 \(u\) 平移 \(q'_c\) 的整原 (1) 上界为 \(J/\sqrt S\,(1+S^3J/C^2)^{1/2}+J/N\)：固定 \(c\) 的 \(g/d(r)\) 跨全部 \(g,\ell\) 单射（\(FN<r\)、\(d\) 真素，分数既约），故真实 \((c,x_\ell+q'_c,y_g)\) 不重；双单位用 §2 同一四矩与 \(\#w\lesssim{\cal N}\) 一次 Cauchy。若 \(x_\ell+q'_c=0\)，该页去掉后，定 \(r,y_g\) 真重 \(\le N\)，还 \(r\)-单钟平方 \((S^2+SJ)SM\) 即 \(M/N\)。亦按同一 \(b\mid j,k\) 合 \(\sum\tau(b)/b\)。所以余下这些谐波总价 \(\lesssim S^{-1}(J/\sqrt S+J/N)\)，远小于 (6)。不对双零 \(i=0\) 错用此界。可把每行弧换成端点与变差 \(O(1)\) 的权，平均取其真实整圈平均。

一个对尚开 ordinary **实际适用**的写法：在 (6) 选 \(q_c=\bar r(u),\ \omega=1,\ b_0=b_1=0\)，每个 \(I_w\) 取以零为中心、\(\mu_w\asymp A^{-.0110}\) 的完整有号短代表。原逐行真有号两钟（包括 \(\theta={\bf1}_{\{1\}}\)）以各自 \(1/\mu_w\) 搬到同一个实际近整平面，误差在平方尺度 \(\ll A^{-.0008}\)。对每个有理差约成 \(\rho=H_0/Q\)，\(Q>0,\ (H_0,Q)=1\)，真 \(Q=s t\) 或 \(s\)，\(s\ne r\) 等原门不变。搬移后字面 \(m\in I_w,\ |m|\ll C A^{-.0110}\) 的两条件正是
\[
       u\mid Qm-H_0,\qquad r\mid d Q^2m-Ag H_0^2.                       \tag{7}
\]
反过来同一 \(c\) 的两个条件由 CRT 恰给 \(Z_w=m(c)\)，不是仅必要条件。对每个固定 \(w,m\)，第一位 \(v=m(u)\)，第二位 \(Ag z^2=dm(r)\) 至多两真根，要留原 \(e_u(x_\ell v)e_r(y_g z)\) 及两端真实系数，不能因读根而付其绝对量。非零差有 \(Q>1\)（所有短位比素短），\((Q,AgH_0)=1\)：因 \(s,t\) 不除 \(A\)、大于 \(g\) 且已约分。因此 (7) 两个**整**载体皆非零（任取 \(Q\) 的真素因子即可），即使 \(d\mid H_0\) 仍然如此。给真 \(H_0,Q,m,g,\ell\) 先读 \(u\)，再确定 \(d=u-g\ell\) 并读 \(r\)，都是软多个真实整除数。若 \(H_0=0\)，仅 \(s=t,j=k\)，原费用 \(\lesssim J/S\)，在窄图上带 \(1/\mu_w\) 也只 \(O(A^{.0110}J/S)\)。这确是完整指定 \(A\) 的低内容/互素主图的一条带实际两根的搬移，不是已给 (7) 计数后原普通相就小；\(\mu_w^{-1}\) 不可删，同图内的共同有号余量仍开。

---

## sourcepchirpweakfourier

# 原未抽 p 方差的逐整行弱谱：两支真实短格与 g 的倒数差，任意事后挑频而非指定低有理比

取 (1055′),(1069′) 的完整物理正父，\(i=(p,\xi,u,s,t)\)，\(\lambda_{\rm phys}=\Omega/(wt)\ (p)\)，\(w=u\xi\)，\(\Omega=(tk-c[\bar s]_tE)\ell\)，\(c=pw\)。记 \(Z_{i,\beta}=p^{-1}\sum_\lambda S_i(\lambda)e_p(-\beta\lambda)\)，\(\beta\in U_p\) 为**原 \(\lambda_{\rm phys}\) 的非零加频**。它不是 (1294′) 的某个选中原地址 \(s\Omega(q)\)，也不是 (1297′) 某个被测逆相向量。仍 \(U\asymp c/K,\ D\asymp G c/N\asymp Gu\asymp GR,\ N\asymp p\xi\)。本文所有新弱谱预算首先是**每个原固定 \(i\) 自身**的完整频谱平方，不靠对调 \(s\)、\(u\) 或真素平均。依 (1200′) 的真实 \(B_{u,c}\) 和原可积实模式；宽固定 dyad 的有界导数因子可放在对应的光滑包。小软幂以下均可任意小，并非一项固定的 \(0.001\) 损。

## 1. 从原 Fourier 系数到有真平移的一张格

在 (1200′) 的 \(m=\Omega(p)\) 测 \(\nu=\beta/(wt)\)，因 \(Y=tk-c[\bar s]_tE=tk(p)\)，其 \(h\) 条件成为 \(h=\beta k(p)\)，故原式为
\[
 Z_{i,\beta}={1\over UL}\sum_{E\ne0}V_i(E/L)
     \sum_{\substack{k\in U_c\ {\rm mod}\ c,\ h=\beta k(p)}}
       \widehat W_i\big((k-c[\bar s]_tE/t)/U\big)
       B_{u,c}(h)e_w(Ah/(pstk)),\qquad
 B_{u,c}(h)=\sum_g{\gamma_g\over g}\widehat f_i(Nh/(gc))e_g(h\bar u).
                                                                         \tag{1301′}
\]
中间是**全部整数** \(k,h\)，\(k\in U_c\ {\rm mod}\ c\) 表 \((k,c)=1\)；原 \(h\) 可软截至 \(O(D A^\epsilon)<p\)。在原非零 \(\beta\) 上 \(p\nmid k\) 故 \(h\ne0\)。公式来自完整 \(g w\) 进程的有号 Poisson，\(\mu_i N/(pw)=1/(UL)\)；若源选相反 Fourier 约定只同时改 \(\beta,h\) 的相，不改大小。下面仅在 Cauchy 后的正格点数中放开 \(k\) 的原单位门，绝不在 \(k=0(\rho)\) 评价旧逆相。

为一个 \(E\) 记真实中心 \(K_E=c[\bar s]_t E/t\)，不对其模 \(p\) 的分布作假设。先把原 \(h,k\) 的软尾截至共同 \(D_+=D A^{O(\epsilon)}, U_+=U A^{O(\epsilon)}\)，以光滑非负倍大帽 \(\Psi(h/D_+), W_+((k-K_E)/U_+)\) 盖住两窗，各自在更紧的实区间等于 1。真 \(\widehat f_i(Nh/(gc))\) 在各 \(g\) 依同一 \(D\) 导数尺度，\(D_+/D\) 的有限导数亏归入软幂；也可逐快速壳处理。任意预定多项式精度的远尾先在原全有限 \(p\) 范及原多项式数个记录中以任高阶付。定义同一实际格的计数 \(C_{\beta,E}=\sum'\Psi W_+\) 和 \(L_{\beta,E}=\sum'\Psi W_+|B_{u,c}(h)|^2\)，\(\sum'\) 只限 \(h=\beta k(p)\)。原 h/k 的各自有号系数仍在 (1301′)，Cauchy 后每 \(E\) 贡献的绝对平方才上包为 \(\lesssim C_{\beta,E}L_{\beta,E}\)。

取 \(K_*=A^{O(\epsilon)}p/U,\ H_*=A^{O(\epsilon)}p/D\)，并令
\[
 B_\beta=1+\#\{(\ell,j)\ne(0,0):0<|\ell|\le K_*,\
                0<|j|\le H_*,\quad \ell=\beta j(p)\}.
\]
实际 \(2H_*K_*<p,\ 2K_*<G\) 对所有角有固定幂余量；后一个用 \(\log(P/U)\le.023055<.047\)。\(B_\beta\) 不依 \(E\)、\(K_E\) 或 \(g\)。对这张格有
\[
 C_{\beta,E}\lesssim {UD\over p}B_\beta,\qquad
 L_{\beta,E}\lesssim {UD\over p G}B_\beta
 \quad\text{一致于每个真实行和每一个实中心。}                         \tag{1302′}
\]
第一式可按 Poisson 直接证：在 \(k=\bar\beta h(p)\) 的整进程上
\[
 \sum_k W_+((k-K_E)/U_+)= {U_+\over p}
     \sum_{\ell\in\mathbb Z}\widehat W_+(U_+\ell/p)
                      e(\ell(\bar\beta h-K_E)/p) .
\]
再对 \(h\) Poisson 仅有 \(\|\bar\beta\ell/p\|\le A^{O(\epsilon)}/D\) 的真 \(j\) 有限簇，余任意次幂；\(K_E\) 只乘单位相。等价地，两独立差存在时真实基本格指数为 \(p\)，缩放框的点数 \(\lesssim UD/p\)；仅一方向时不得硬用面积。本文计入了这种细格的全部有向整数倍。

## 2. 真实 g 频能在每个格内再省一整个 G

展开第二个计数的 \(|B(h)|^2\)。若 \(g\bar g_u=1\bmod u,\ u\bar u_g=1\bmod g\)，精确有
\(e_g(h\bar u_g)=e_u(-h\bar g_u)e(h/(gu))\)。后一实线性相在 \(h\) 原尺度的导数 \(D/(gu)=O(1)\)，产品的 \(g,g'\) 各自实帽连同两实相可用同一组 Fourier 快降包；无须假 \(\gamma_g\) 有平方根抵消，只用实际 \(|\gamma_g|\lesssim1\)。每个留下的 \(\ell\) 只许
\[
 \left\|{\bar\beta\ell\over p}-{\,\bar g_u-\bar g'_u\over u}\right\|
                               \ \le A^{O(\epsilon)}/D .                \tag{1303′}
\]
因 \(D/u\asymp G\) 有固定幂差，右侧区间里至多一个实际 \(x_\ell=\bar g_u-\bar g'_u\bmod u\)。若 \(x_\ell=0\)，\(g,g'\) 同处 \(O(G)\ll u\) 且在 \(u\) 单位，故字面 \(g=g'\)。此时 (1303′) 的 \(\ell\) 至多 \(B_\beta\) 个，真权为 \(\sum_g g^{-2}\lesssim1/G\)。

若 \(x_\ell\ne0\)，所有给该 \(u\) 类的 \(g,g'\) 有**相同的非零真有理倒数差**。两对 \(g,g'\) 与 \(r,r'\) 交乘后，\(u\) 整除
\((g'-g)rr'-(r'-r)gg'\)，真绝对值 \(\ll G^3<u\)。所以这是真整等，不需一般模双曲线猜测。该倒数差为 \(a/b\ne0\) 既约，\(1\le b\lesssim G^2\)，而
\[
           (a g-b)(a g'+b)=-b^2 .
\]
每个非零 \(x_\ell\) 只有除数软多有序 \((g,g')\)，实际权 \(\lesssim1/G^2\)。取全 \(|\ell|\le K_*\ll G\) 的软和只 \(\lesssim1/G\)，与零类的 \(B_\beta/G\) 一起乘 \(DU/p\) 即 (1302′)。各 \(g\) 远 Fourier 尾即使用成对绝对权和 \(\ll1\)，也可取足阶使其不越此界。这里没有给每个 \(\ell,g,g'\) 各选不同的实窗，比较同一 \(x_\ell\) 时固定的是真实 \(u\)。

## 3. 原任意一行的自选频率、高峰总量和限制

把 (1302′) 的两平方因子同时代回 (1301′)，用真 \(O(L)\) 个有号 \(E\) 与原 \(1/(UL)\)。在未作**任何外平均之前**，
\[
             |Z_{i,\beta}|^2
      \lesssim {D^2\over p^2 G} B_\beta^2
      \asymp {D R\over p^2} B_\beta^2,\qquad \beta\ne0(p).             \tag{1304′}
\]
这也可用在 (1301′) 的 \(E,k,h\) 子表，只要各 \(B_{u,c}(h)\) **仍是全一份真实 \(g\) 和**，并在这个已变换表以绝对模一有界乘子裁；不允许每个 \(h,k,g\) 各自反调 \(e_g(h\bar u)\)。不能由该能力倒推原 \(n,g\) 尺度的任意符号掩码。

所谓异常 \(\beta\) 定义为 \(B_\beta>1\)。同一 \(\beta\) 的所有非零短对 \((\ell,j)\) 两个坐标均真非零，行列式被 \(p\) 整除且绝对值 \(\le2H_*K_*<p\)，故共一有号本原直线，选 \(b>0,\ (a,b)=1,\ a\ne0\)。它实际满足 \(\beta=a/b(p)\)，高宽分别 \(|a|\le K_*, b\le H_*\)；不同 such \(\beta\) 不会复用同一有向原始线。整数倍的数
\(\lesssim\min(K_*/|a|,H_*/b)\)。对这一高度作倍区间，每档 \(n\ge1\) 只 \(O((K_*/n)(H_*/n))\) 个本原对，真两个非零坐标不生虚加的 1。故整张异常频圈逐行满足
\[
 \sum_{B_\beta>1}B_\beta^2\lesssim K_*H_*,\qquad
 \sum_{B_\beta>1}|Z_{i,\beta}|^2\lesssim R/U\le A^{-.036935+o(1)} .   \tag{1305′}
\]
此处允许把软窗取成共同真实整数尺度；\(\log A\) 吸在软幂。没有因 \(\beta=0\) 加入整条水平或竖直线，原独立均值 \(D_i=Z_{i,0}\) 不在 (1304′)–(1305′)。

对每个真实五元 \(i\)，令 \({\cal M}_i\subset U_p\) 任意、有至多 \(M\) 个元素，可看全部原实系数和整行后选（甚至选取本行模最大的 \(M\) 个真实频）。非异常的 \(B_\beta=1\)，故
\[
  \sum_{\beta\in{\cal M}_i}|Z_{i,\beta}|^2
                \lesssim {R\over U}+M{D R\over p^2}.
                                                                         \tag{1306′}
\]
取 \(M\le A^{.070}\)，独立安全角 \( .248100+.200060-2(.259950)=-.071740\)，故每行相对平方 \(\lesssim A^{-.001740+o(1)}\)。这不依赖 (1087′) 的外平均低比预算，亦不将 \(D/P\le A^{-.012130}\) 错由独立角推出。若先作若干可积实分离，则在原每一行用同一个菜单；上界一致，亦可先复合回原 \(f,V,W\) 后选最大谱。此结果是在未选真 \(p\) 父的 \(\ell^2(U_p)\) 座标削峰，不能据此给任意 \(M\) 维斜子空间相同上界。它说明若原方差确有可观量，不能靠某些行挑出 \(A^{.070}\) 个 Fourier 数字解释：其余宽频和需要沿实际 \(\beta,k,h\) 与 \(e_w(Ah/(p s t k))\) 联合估，而 \(\sum_{\beta\ne0}|Z_{i,\beta}|^2\) 仍未被本文估小。

---

## ellrawpairedroots

# 同一 \(c,m\) 的两条真根：一枚共同真素平衡其原有号差，进一根后还 \(2/\mu_w\)

承 ellrawjointparabolictransport (1)–(7) 原 PQ（[冻结 #517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md)）。原 \(A\) 逐个指定、\(c=ur,\ {\cal N}=N^2S,\ y_g=Ag/(ud)(r),\ x_\ell=-A/(r\ell)(u)\)，\(v=\rho(u),z=\rho(r),\rho=j/s-k/t\)。用前稿 (1) 的 \(T_w\)：两份共同原有界钟及 \(\theta((|j|,|k|))\)，特别可直接取互素图。令 \(Z=u y_g z^2+r\bar r_u v(c)\)，\(\bar r_u r=1(u)\)。同一个有号代表 \(m\in I_w\subset\mathbb Z/c\) 真固定 \(v=m(u)\)，另一页解
\[
                 Ag z^2=dm(r).                                           \tag{1}
\]
若 \(r\nmid m\) 并且有解，则两真根正是 \(z,-z\)。前稿只保两根的合计。现在可在同一选择中使**两根所携真实原列与相位的宽有号差**有幂省；不是给每个单独 \(m\) 猜对称，也未设 \(\rho\) 与含另一根的钟表等权。

对奇素 \(r\)，设 \(\sigma_r(z)=1\) 于最短有号代表 \(1,\ldots,(r-1)/2\)，\(-1\) 于其负半，\(0\) 于零。存在一枚**全原表共同的真素 \(B_*\asymp S\)，大于本档所有原素**（可要求 \(B_*\nmid A\)），使各行之后任选一真整圆弧 \(I_w\)，\(\mu_w=|I_w|/c\ge A^{-.0110}\)，有
\[
 \begin{split}
 &\frac1{{\cal N}S^2}\sum_w\left|
        \frac1{\mu_w}T_w\big({\bf1}_{Z\in I_w}\,\sigma_r(B_*z)\big)\right|
       \ll A^{-.0008},\\
 &\frac1{{\cal N}S^2}\sum_w\left| T_w(1)-
       \frac{2}{\mu_w}T_w\big({\bf1}_{Z\in I_w}\,{\bf1}_{[B_*z]_r>0}\big)
                                      \right|\ll A^{-.0008}.              \tag{2}
 \end{split}
\]
同一素也可取负根代正根。首式在每个 \(m\) **先**把两份原权（不存在的份额取零）按真实相 \(e_u(x_\ell m)e_r(\pm y_g z)\) 相减，再把所有 \(m\in I_w\) 合，才按原 \(w\) 取绝对；并非 \(\sum_m|\text{每个根差}|\) 小。叶子的 \(r\)-根若实为零，下面独付。同一 \(B_*\) 适用于固定共同列及有限或软多个预登记测试；不在取样后把两条原钟改成所选半区的反相。可让 \(I_w\) 在同样本后任取，因为所用宽弧比较是确定性的原行一致界。

## 1. 不先截 \(m\)：同一个整数的真实乘群选择

先要未截的 \(r\) 全非主差界（ellrawangularlargeprime (1)–(7)）在相同内容门下的精确版本：
\[
 \frac1{{\cal N}S^2}\sum_w\max_{\chi\bmod r,\ \chi\ne1}
                       |T_w(\chi(z))|\ll A^{-.0084}.                      \tag{3}
\]
核内容：写 \(\theta(n)=\sum_{b\mid n}t_b,\ |t_b|\le\tau(b)\)，两短钟 \(j=bi,k=bi'\)，长度 \(M\asymp1+J/b\lesssim J/b\)。真 \(b\ll J<d,u,r,s,t\)，故 \(\chi(b)\) 只进一行常相；\(\rho=b(i/s-i'/t)\)，两个几何坐标乘 \(b\)，不更换 Goldbach 偶数或原 \((A,\ell)=1\) 门。原八矩的只出现一次的 \(g\) 仍在互异的 \(b y_g\) 处给独根，低 \(|H|\le F A^{-.0119}\) 部的整 \(r\) 角能用 ellrawangularunitary §2：异素 \(rh=i t-i's\ne0\)，定 \(st,h,i\) 后 \(r\) 仅常数个、反向 \(r\) 是该非零整数真除数，源能为 \(S^2M^3\)；\(u\) 角的整 \(\ell\) 相 \(-bA/(\ell)\) 仍单位且单射，每 \(u\) 的概率能 \(\ll P\)。原真低端价为
\(A^{-.0119}\sqrt S\{M/S+M^2\sqrt F/(NS)+M^{3/2}\sqrt F/S^2\}\)。
高端四矩真单位的 \((c,X)\) 仍从 \(X/r=b x_\ell(u), X/u=n(r)\) 读 \(\ell,n\)，其面积至多 \(S^3J\)、源能 \(S^2M^2\)；单 \(n=0\) 仍按 \(u\) 上非零的 \(-bA/(r\ell)\) 付完整 \((N^2+SM)SM\) 与同钟 \(s=r\) 的 \(M^2\) 孔。于是前稿各项至少省 \(M/J\)，\(\sum\tau(b)/b\) 软合即 (3)。此证保先对每个原 \(w\) 选任意非主，再合原行；不将其改成单个全场 \(\chi\) 上界。

对每个 \(r\) 在实际乘群上 \(\sigma_r\) **恰为零均**，概率 Parseval \(\sum_\chi|\widehat\sigma_r(\chi)|^2=1\)，且主系数 0。全体非主测试在 \(z=0\) 都取零，与 \(\sigma_r(Bz)\) 一致。固定原 \(w\)，同一个 \(b_*(r)^\times\) 的有限平均给
\[
 \mathbb E_{b_*\in\mathbb F_r^\times}
       |T_w(\sigma_r(b_*z))|^2
   =\sum_{\chi\ne1}|\widehat\sigma_r(\chi)|^2|T_w(\chi(z))|^2
   \le\max_{\chi\ne1}|T_w(\chi(z))|^2.                                   \tag{4}
\]
现在取固定比例整数档 \([X,2X]\)，\(X\asymp S\) 且 \(X>\max(r,s,t,u,d)\)。每一真 \(r\) 的单位剩余在该档至多 \(1+X/r\) 次，非单位时定义 \(\sigma_r(0z)=0\)。故每行的**非负**整数平均模先由 (4) 开根再至多常数倍；不需要各 \(r\) 真独立。合 (3)，在完整整数档的原归一总绝对均值 \(\ll A^{-.0084}\)。素数定理给 \(\gg X/\log X\) 个素，剔除 \(A\) 的除数；在全部整数上用 Markov 和软余量选同一真 \(B_*\) 使未截真实行差 \(\ll A^{-.0083}\)。若是预登记的共同实模式积分，先在该份正均值下用原可积包，非事后重挑 \(\xi\)。没有要求真素在每个 \(r\) 内均匀分布。

## 2. 不改同一个原窗，在其上重新支付两根差

任取上述真 \(B_*\)，更一般先取任一在所有 \(r\) 单位的共同整数 \(B_*\)。有确定性估计
\[
 \frac1{{\cal N}S^2}\sum_w\left|
 T_w({\bf1}_{Z\in I_w}\,\sigma_r(B_*z))-
               \mu_w T_w(\sigma_r(B_*z))\right|\ll A^{-.0119}.            \tag{5}
\]
并非从无 \(\sigma\) 的旧 (6) 剪图。在 \(r\) 的**加性**圈上 \(\sigma_r\) 也恰为零均；在非零有号谐波 \(l,\ |l|\le r/2\) 上其概率 Fourier 系数 \(\ll1/|l|\)，因为是两条完整有限区间之差。取值 \(\sigma_r(B_*z)\) 后实际频是 \(lB_*(r)\)，但仍以原 \(l\) 的调和界求和。圆弧在 \(c\) 的原有号 Fourier 谐波 \(i\) 取其真实 \(O(1/|i|)\) 帽；\(i=0\) 正是 (5) 中的 \(\mu_w T_w(\sigma)\)。若 \(r\nmid i\)，新增 \(r\) 相的二次系数仍为 \(i y_g\)，新增的 \(lB_*\) 只把 jointparabolictransport (2) 的组线性参数 \(\zeta\) 改为 \(lB_*\)。 \(u\) 平移 \(i\bar r_u\) 只依 \(c\)，\(u\mid i\) 时恰零；两系数之有界调和包先外提，弧心或不同真实 \(r,c\) 的剩余幅均只进行权。两整 Fourier 均无输入行数损失。

余下 \(i=r a\ne0\)，\(|a|\le u/2\)，先固定 \(a,l\)，系数 \(\ll 1/(S|al|)\)。这次 \(u,r\) 都可能真的被平移，两个实际输出是 \(x_\ell+q'_c,\ y_g+k'_c\)，\(q'_c=ra\bar r_u(u),\,k'_c=lB_*(r)\)。二者在每整个 \(c\) 组共同；不要给各 \(g,\ell\) 另选。对任这种两平移的未切原表，按内容 \(b\mid j,k\) **不缩**原 \(\rho\)，以 \(M=O(J/b)\) 给原平方归一上界
\[
 \lesssim \frac M{\sqrt S}\sqrt{1+S^3J/C^2}
      +M/N+M/S+\frac{M^2}{NS^2}+\frac{M^2}{N}.                         \tag{6}
\]
因 \(y_g=Ag/(ud)(r)\) 对每固定 \(c\) 的全部 \(g,\ell\) 真单射（\(FN<r,d>g\) 真素），两平移后仍单射。双单位费来自前稿全双单位四矩，不因 \(k'_c\ne0\) 失效。小位为零、大位非零的，定 \(r,y_g+k'_c\) 至多 \(N\) 个真实 \(u,w\)，给 \(M/N\)。大位零、小位非零的每 \(c\) 至多一行；每 \(u,x_\ell+q'_c\) 至多 \(O(S)\) 个 \(r\) 且每个 \(r\) 至多一行。还原单 \(u\) 一钟时补 \(s=r\)，给 \(M/S+M^2/(NS^2)\)，用 \(SJ<N^2\)；两个不同钟各自用正方。双零也仅每 \(c\) 一行，实际每钟仍只能用 \(SM\)，给 \(M^2/N\)，不在此点假非零移相抵消。上述开平方中的真实单位输出容共同任意 \(a_{sj},b_{tk}\)；(6) 各项在按 \(b\) 合后只软损。于是 \(r\mid i\) 的全部经一次 \(1/S\) 后即远低于 (5)（最大可能双零为 \(J^2/(NS)\ll A^{-.26}\)）。源或外场实模式均同一实权，依 \(i,l,B_*\) 改动的只有显示的移位和线性参数。

对于 (2) 的单一零根，还需给真正 \(r\mid m\)（等价 \(z=0\)）的原窗价。在 \(z=0\) 时 \(Z=r\bar r_u v\pmod c\)；把 \(r\) 的倍数在 \(I_w\) 上的真短区间拉回 \(u\) 圈，得到至多两段（处理绕零）对 \(\bar r_u v(u)\) 的 BV 权。其加性 Fourier 一范有统一调和包；每谐波只加一个同 \(c\) 的 \(u\) 平移。原 \(z=0\) 令两个真实钟处于同一 \(r\)-角，故可按前稿 (4) 里的两份 \({\cal E}_{r,q,b}^+\) Cauchy（逐 \(b\mid j,k\) 后合），不在别的有号图强加这个门。四项未乘 \(A^{-a}\sqrt S\)，在最坏角合后 \(\ll A^{-.158}\)；例如第二面积项 \(J^{3/2}\sqrt F/(N\sqrt S)\) 最坏仍小于 \(A^{-.16}\)。乘真实 \(\mu_w^{-1}\) 也绰绰有余。单字面 \(H_0=0\) 亦在这份同 \(r\)-角正能。

最后 (4) 所选的同一 \(B_*\)、(5) 与 \(\mu_w^{-1}\le A^{.0110}\) 得 (2) 首行。再用前稿 (6) 的两根合、刚付的零根和恒等
\(2{\bf1}_{[B_*z]_r>0}=1+\sigma_r(B_*z)-{\bf1}_{z=0}\)，得第二行。在真实短整数窗里，给 \(w,m\)，先由 (1) 的两根中取 \([B_*z]_r>0\) 的**唯一一根**，再以 \(v=m(u)\) 复原 CRT；仍仅允许原两个有理素钟的方向以及 \(u\mid Qm-H_0,\ r\mid dQ^2m-AgH_0^2\) 的真整除数。两份原权并未因同一 \(m\) 而强行相等。这证明同一 \(c,m\) 双页的宽**差**，剩单根的普通有号总幅仍开。

---

## sourcemixedcofactor

# 真固定 A 的 (1258′) 第二次方差：整 d、整对端素积、约去全部公因子后的混合行列式

固定 (1252′)–(1258′) 的真 \(u,s,t,\omega\)，不动原 \(A\)、共同的 \(\Gamma(hk)\) 或 \(\lambda\ne0(p)\)。若用 (1265′)，先共同作同一酉换相，再将以下两端输入取为那份实际向量；不能把两端换为每个 \(d\) 各选的独立测试。记 \(q_{0j}=u\xi_0\xi_j\asymp Q_3=u\Xi^2,\ D_*:=P^2Q_3/X,\ \Sigma=P\Xi,\ W_*:=X/(P^2\Xi\sqrt{Q_3})\)，这里 \(W_*\) 只是 (1257′) 的点态前因，不是另一实源；\(X=X_+\) 的任意小软比下同。所有帽仍取 (1255′) 的实际 \(\widehat\Phi(Xd/(q_{0j}p_0p_j))\)。记原单源平方税 \(\mu=RK/(\widehat C L)\lesssim A^{-.064335}\)。实际角有 \(D_*/P\gg A^{.13}\)、\(D_*/u\gg A^{.19}\)、\(X/P^2\lesssim A^{.101265}\)、\(Q_3/(P\Xi)\lesssim A^{.090160}\)、\(X/(P^2\Xi)\lesssim A^{-.048685}\)；后三个只用 \(X/P^2\asymp DR\Xi/(PU)\)、\(u\Xi/P\) 及独立安全端点。软尾取任意高阶，普通 \(d\ne0\)、\((d,p_0p_jq_{0j})=1\) 不放孔。下文的行路均在这个原**充分行算子**上，不转入 (1069′) 已剪物理子图。

## 1. 原 Rayleigh 的真上界确实只须估这个二次式，不能从无矩形推完整符号

令 \(y=T\Gamma\)，\(\mathcal D=\sum_d M_d\) 为 (1257′) 的 Hermitian 普通块。可原封不动从 (1258′) 用一次 Cauchy：
\[
 \|T\Gamma\|^2/\|\Gamma\|^2
 \le O(A^{.025055+o(1)})
       +\sqrt{\|\mathcal D y\|^2/\|y\|^2}.                              \tag{1307′}
\]
若 \(y=0\) 无须除；按固定实模式应用再归原 \(u,s,t\) 权。第二项只在乘一份 \(\mu\) 后才是原正平方标尺。故以下为 \(\|\mathcal D y\|^2/\|y\|^2\) 所付的每份预算乘 **\(\mu^2\)** 后，再开一次根才能用于 (1307′)。写成 \(M_dM_{d'}^*\) 或相反次序无碍，但同一行路不能左右标号错换。

在 \(\|\mathcal D y\|^2\) 的一项，固定共同原行 \(i_0=(p_0,\xi_0,\lambda_0)\)，两端 \(i_j=(p_j,\xi_j,\lambda_j)\)，\(\sigma_j=p_j\xi_j,w_j=u\xi_j\)，真实有号 \(d_j\) 分别满足
\[
 d_j=-u\xi_0\lambda_0 \sigma_j\ (p_0),\qquad
 d_j=u\xi_j\lambda_j \sigma_0\ (p_j),\qquad
 p_j\ne p_0,\quad \xi_j\ne\xi_0 .                                      \tag{1308′}
\]
\(p_1,p_2\) 或 \(\xi_1,\xi_2\) 可以相同。固定两粗标号及 \(d_j\)，上述式**各读一个真单位**的 \(\lambda_0,\lambda_j\)，并不另有一个自由素剩余。给一端 \(i_1\) 与 \(d_1\)，至多 \(O(\Xi)\) 个 \(i_0\)：\(\sigma_0\) 在一个模 \(p_1\) 类、原短整窗 \(O(P\Xi)\) 内，真素分解在分离 dyad 唯一。或者先给 \(\sigma_0\) 再取 \(d_1\)，至多 \(O(1+D_*/P)\) 真 \(d_1\) 与对应唯一 \(\lambda_0\)。至多 \(A^\epsilon\) 的软放宽已包括。每条双行路系数绝对值 \(\lesssim W_*^2\)，不抹掉 (1307′) 最后剩余的有号相。

**整同 d。** \(|M_d|\) 的双向真度 \(\ll\Xi\)，所以 \(\sum_d\||M_d||y|\|_2^2\lesssim D_* W_*^2\Xi^2\|y\|^2=(X/P^2)\|y\|^2\)。对所有 \(d\) 自配，及任何双度 \(\le K_d\) 的真实有向 \(d_1,d_2\) 图，逐边取绝对再 Schur 的费用至多 \(K_d X/P^2\)，不是 \(K_d^2\)。因使用点态取模的整矩阵，该预算可再取任意真实子路。特别 \(K_d\le A^{.025}\) 后乘 \(\mu^2\) 为 \(A^{-.002405+o(1)}\)；整自配本身为 \(A^{-.027405+o(1)}\)。

**整同对端素积。** 固定 \(i_1\) 计所有 \(\sigma_2=\sigma_1\) 行路：\(\sigma_0\) 有 \(\lesssim P\Xi\) 种，\(d_1\) 有 \(\lesssim 1+D_*/P\) 种、由之定 \(\lambda_0\)；现已知 \(\sigma_2,\lambda_0\)，在真 \(p_0\) 类中 \(d_2\) 另 \(\lesssim1+D_*/P\) 种，\(\lambda_2\) 随之唯一。反向同算。故这一整个在 \(\lambda_1,\lambda_2\) 可不同、真实 \(d_1,d_2\) 完全未限制的块给
\[
 W_*^2(P\Xi)(1+D_*/P)^2\ \lesssim\ Q_3/(P\Xi).                         \tag{1309′}
\]
在 \(\mu^2\) 上为 \(A^{-.038510+o(1)}\)。若给粗 \(\sigma_1,\sigma_2\) 图双度 \(K_\sigma\)，这里也至多再乘一份 \(K_\sigma\)。以上两账都是完整绝对路票：先付真同 \(d\)（或其有限图），再仅付不在其中的同 \(\sigma\)，不会把同一方差作两份收益。

## 2. 混合非同 \(d,\sigma\) 的真本原余因子，取绝对的范围和界限

共同 \(\lambda_0\) 的**整**载体
\[
 C=\frac{d_1\sigma_2-d_2\sigma_1}{p_0}\in\mathbb Z,\qquad
 e_{w_0}\!\left(\frac{a C}{d_1d_2}\right)
 e_{w_1}\!\left(-\frac{a\sigma_0}{p_1d_1}\right)
 e_{w_2}\!\left(\frac{a\sigma_0}{p_2d_2}\right),\qquad a=A/(st).        \tag{1310′}
\]
这是同一 \(i_0\) 的两条 (1257′) 相乘的**全加性相**；还须乘两原 \({\rm Kl}_u(a^2/d_j^2)\)、两实帽、两端 \(y_{i_1}\bar y_{i_2}\)。\(p_0\) 在 \(w_0\) 为单位，但 \(C\) 已字面除去它，不出现第二个独立 \(1/P\)。若 \(C=0\)，由 \((d_j,\sigma_j)=1,\sigma_j>0\) 得 \((d_1,\sigma_1)=(d_2,\sigma_2)\)，再由 (1308′) 得同一 \(i_1=i_2\)，在上节已付。非零时不能将读到 \(p_0\mid d_1\sigma_2-d_2\sigma_1\) 当成整项的符号抵消；若先给 \(d_1,d_2,\sigma_1,\sigma_2\)，只可由该非零整数取软多实际 \(p_0\)。两个端素若异，各自给的 \(\sigma_0\) 同余在 \(P\Xi\ll P^2\) 中至多一解；若端素同，先给 \(p_0\) 后 \(\xi_0<p_1\) 在模 \(p_1\) 也至多一解。下面的估计不把这两种读数跟下一种读序重复相乘。

置 \(g=(|d_1|,|d_2|),\ d_j=g v_j,\ (v_1,v_2)=1,\ (g,p_0w_0)=1\)。\(g\mid C\)，\(c'=C/g=(v_1\sigma_2-v_2\sigma_1)/p_0\) 与 \(v_1v_2\) 互素：模任何一枚除 \(v_1\) 的素后留真单位 \(v_2\sigma_1\)，另一端对称。设 \(h=(g,|c'|)\)，则 (1310′) 第一相的真实有理参数 \(C/(d_1d_2)=c'/(g v_1 v_2)\) 最简后的**有号分子**（分母取正）为 \(\pm c'/h\)，其中符号只由 \(v_1v_2\) 的号决定。给定 \(i_1,d_1,i_0\)，每一个这样的有号分子 \(a_0\ne0\) 仅有除数软多真实第二端：先取 \(g\mid |d_1|,\ h\mid g\)，两个可能的符号和 \(c'=\pm h a_0\)，于是
\[
     v_1\sigma_2=p_0 c'+v_2\sigma_1 .
\]
因为 \((v_1,\sigma_1)=1\)，上式先给 \(\sigma_2\) 模**整个真实 \(\sigma_1\)** 的一个类；两粗端同 dyad 只 \(O(1)\) 个整数 \(\sigma_2\)，唯一分出 \(p_2,\xi_2\)，再读唯一有号 \(v_2,d_2,\lambda_2\)。这里不需要假设 \(p_1\ne p_2\) 或 \(\xi_1\ne\xi_2\)。反向 \(C\) 换号。故若每条原第一边 \((i_1,d_1,i_0)\) 所留混合行路的约分子数最多 \(J_0\)，反向也至多 \(J_0\)，真实点态 Schur 双向上界为
\[
 \lesssim W_*^2 (P\Xi)(1+D_*/P)\,J_0
 \ \lesssim \frac{X}{P^2\Xi}\,J_0.                                     \tag{1311′}
\]
可由同一事后选定路图校验这两个度，不能拿只有一端的名单据此称两端都小。整个 \(|\operatorname{num}(C/(d_1d_2))|\le A^{.175}\)（或两向各 \(\le A^{.175}\) 个任意分子）的方差路在 \(\mu^2\) 上 \(\lesssim A^{-.002355+o(1)}\)，既真正含不同 \(d\) 和不同的整个 \(\sigma\)，又未假低实分母。其与上节的所有交可按同一绝对包诚实扣除。

另一种原图的精确剪口：若 \(w_0\mid C\)，两端的 \(d_j/\sigma_j\) 在整个 \(c_0=p_0u\xi_0\) 同位，(1310′) 的第一相恰为 1。此时对每个 \(g\mid d_1\)，\(g\) 在 \(c_0\) 真单位，所有可能的 \((\sigma_2,v_2)\) 属一个过原点的指数 \(c_0\) 二维格，因为 \(v_2/\sigma_2=v_1/\sigma_1\ (c_0)\)。这里两端 \(p_j,\xi_j\) 与共同 \(p_0,\xi_0,u\) 全异是 (1257′) 原门。方向整本原因 \((v_2,\sigma_2)=1\)。原矩形两边 \(\asymp\Sigma,\ \lesssim D_*/g\)，其中本原点至多 \(O(1+\Sigma D_*/(g c_0))\)：一个独立方向时只有两个有号本原代表；有两个独立格点时作归一盒缩放，第二极小 \(\ll1\)，两极小乘积与行列式可比，计满盒即面积除指数。允许端点与正负 \(v_2\)，不靠 \(O(\text{长边})\) 补项。这给 (1311′) 同一前因下的第二端数 \(\lesssim1+D_*/(u g_{\min})\) 若 \(g\ge g_{\min}\ge1\)。特别在 \(g_{\min}=A^{.024}\) 后，方差乘 \(\mu^2\) 为
\[
 \lesssim\mu^2 X/(P^2\Xi)+\mu^2\Xi/g_{\min}
      \ \le A^{-.002620+o(1)} .                                        \tag{1312′}
\]
若不加 \(g\) 门，只得到 \(\mu^2\Xi\) 的上界（安全端点 \(+.021380\)），**不说整个三地方同位已付**。上述四种绝对预算的并在方差尺度取最大、只开一次根；取 \(K_d=A^{.025},J_0=A^{.175},g_{\min}=A^{.024},K_\sigma=1\)，保守回 (1307′) 的原平方代价 \(\lesssim A^{-.00117+o(1)}\)。之所以可开根，是完整方差 \(\|\mathcal D y\|^2\) 非负，并可用“已付路的绝对值 + 剩余真实路的实部正部”上包；不宣称剩余子和自己非负。核心余项仍是 (1310′) 的两枚真实 Kl、包含两不同外页与大约分子的相干和及真实 \(y=T\Gamma\)，没有从同 \(d\) 无四环推出结论。
