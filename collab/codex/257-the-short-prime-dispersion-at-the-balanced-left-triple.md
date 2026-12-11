# 三个等长左因子在右侧 \(0.05,0.40\) 边界及真素数父项上的估计

第 256 篇的第一模数条件在 \(t=.05\) 到达等号。这里在三个左因子中寻找一枚小素数，对带标记的部分在全部模数上作色散，对其余部分用一个非负乘法函数的进程上界。对于右侧原本的 Heath–Brown 二进项，\(t=.05\) 得到逐偶数的 \(O_\epsilon(A/(\log A)^{1-\epsilon})\)。对展开前的右侧真素数，还可以合计原临界 \(e\) 的整个区间。以下局部估计均无条件。[256 的边界与任意对数精度范围](256-the-balanced-left-triple-and-two-right-groups.md) · [184 的式 (3)](184-compensating-the-prime-rows-at-the-original-even-shift.md)

## 估计的对象和精度

令 \(L=\log(2A)\)，\(A\) 为充分大的偶数，\(\mathcal J=[A/L^{T_1},A-A/L^{T_0}]\)，其中 \(T_0,T_1>0\) 固定。\(a\) 为真素数，\(x_1,x_2,x_3\) 为整数，分别位于固定二进区间或其子区间，尺度为 \(P,X_1,X_2,X_3\)。\(\log_A P\in[.099,.101]\)，\(\log_A X_i\in[.299,.301]\)。记 \(n=a x_1x_2x_3\)，保留 \(n\in\mathcal J,\ (n,A)=1\)，也允许给 \(x_1x_2x_3\) 一个父区间。\(b\) 在一个尺度指数属于 \([.448,.452]\) 的二进区间或常数个这样的区间内，\((b,A)=1\)。所有原区间的开闭端点照用。

给每个 \(b\) 一个区间 \(J_b=(E_0(b),E_1(b)]\)，允许空区间，非空时 \(A^{.03}\le E_0(b)\le E_1(b)\le\lfloor A^{1/16}\rfloor\)。设
\[
 S_b=\sum_{a,x_1,x_2,x_3}^{*}\log x_1
          \sum_{\substack{e\in J_b\\be\mid A-n}}\mu(e),\qquad
 \mathcal H=\sum_b\frac{|w_b|}{b}\sum_{e\in J_b}\frac1e ,
\]
星号表示上面的左侧全部条件。对任何 \(|w_b|\le L^C\tau(b)^C\)、固定 \(K>0,\ 0<\epsilon<1\)，有
\[
 \boxed{\displaystyle
 \sum_b |w_b|\,|S_b|
 \ll_{K,C,T_0,T_1,\epsilon} A L^{-K}
                         + A L^{-2+\epsilon}\mathcal H .}                \tag{1}
\]

* 在 \(v\asymp A^{.05},\ y\asymp A^{.40},\ b=vy,\ e\asymp A^{.06}\) 的实际 Heath–Brown 项中，把右侧每个原子限制在自己的二进区间。各原子的系数绝对值至多 1，另有一枚原子带对数。取 \(w_b\) 为右侧所有标签绝对权之和，每枚原子的二进调和和都是 \(O(1)\)，唯一的对数至多 \(O(L)\)，于是 \(\mathcal H\ll_h L\)。式 (1) 给 \(O_{h,\epsilon}(A L^{-1+\epsilon})\)，也容许对每对 \((v,y)\) 的完整内和取绝对值。此论证仅用 \(b\) 和 \(be\) 的总尺度，同样适用于其他右拆分。对只给了固定阶除数上界的任意右权，精度由 (1) 中的实际调和质量决定。
* 直接取 \(w_b=\mathbf1_{b\ {\rm prime}}\log b\)。在一个 \(b\) 二进区间内，\(\sum |w_b|/b\ll1\)。固定一个 \(e\) 二进区间时，(1) 给 \(O_\epsilon(A L^{-2+\epsilon})\)。也可取 **整个原临界区间** \(J_b=(F_b,\lfloor A^{1/16}\rfloor]\)，此时 \(\mathcal H\ll L\)，得到 \(O_\epsilon(A L^{-1+\epsilon})\)。确实，写 \(b=A^{s},a=A^\alpha\)，常数端点造成 \(o(1)\) 扰动，两个下限的指数差为 \((1/2-s)-(4-7s-5\alpha)/8=(5\alpha-s)/8\)，大于固定正常数，故 \(W_b(a)<F_b=\lfloor\sqrt A/(bL^D)\rfloor\)，且 \(F_b\ge A^{.03}\)。原 \(k(a)-1=-1\)，自由右商由整除条件和 \(n<A\) 确定。[185 的移动端点](185-a-moving-upper-limit-for-critical-divisors.md)

上述两条按固定的左侧二进区间陈述。第二条已经合计右素数和原区间内全部带符号的 \(e\)。上游冻结命题的其他左侧尺度及其求和仍见原规约。[冻结命题](../../docs/statement.md) · [规约的范围](../../docs/research-status.md)

## 含重复素因子的模数与短素数色散

写 \(X=MN,\ \mathcal L=\log(2X)\)。固定 \(\gamma>0\)，取 \(\exp((\log X)^\gamma)\le N\le X^\lambda,\ Q\le X^\vartheta\)，其中
\[
                 33\vartheta+36\lambda<17,\qquad
                 15\vartheta+15\lambda<8 .                              \tag{2}
\]
以下取 \(\vartheta=2573/5000,\lambda=1/4000\)。设 \(0<|A_0|\le X\mathcal L^C\)，\(\beta_p\) 为 \((N,2N]\) 任一子区间的素数指标，去掉 \(p\mid A_0\)。给 \(m\asymp M\) 任意 \(|\alpha_m|\le\mathcal L^C\tau(m)^C\)，给 \((q,A_0)=1,\ q\asymp Q\) 任意 \(|c_q|\le1\)。记
\[
 D_q(z)=\mathbf1_{z\equiv A_0\bmod q}-\mathbf1_{(z,q)=1}/\varphi(q).
\]
则对任意 \(J>0\)，
\[
                \left|\sum_q c_q\sum_{m,p}\alpha_m\beta_p D_q(mp)\right|
                   \ll_{C,\gamma,J} X\mathcal L^{-J}.                   \tag{3}
\]
证明沿用第 179 篇的色散平方。以下给出取消模数平方自由条件、以及在此短长度上取得无条件性所用的步骤。Bettin–Chandee 定理中的整数乘子可变，这一点在本处平移 \(A_0=A\) 时必需。[179 的式 (3)–(6)](179-dispersion-with-a-short-prime-at-the-original-large-shift.md) · [Bettin–Chandee，定理 1](https://arxiv.org/pdf/1502.00769#page=2) · [Fouvry–Radziwiłł 的色散方法](https://arxiv.org/pdf/1811.08672#page=7)

对长列用 Cauchy 及固定的非负光滑大权 \(\psi(m/M)\)。所需方差为 \(O_J(MN^2\mathcal L^{-J})\)，因为 \(\sum|\alpha_m|^2\ll M\mathcal L^{O_C(1)}\)。两副本中令 \(\delta=(q_1,q_2),\ k_i=q_i/\delta,\ l=[q_1,q_2]=\delta k_1k_2\)。\(p_i\) 与各自的 \(q_i\) 互素，其他标签的核为零。两个中心化指示的完整周期均值为
\[
            \frac1l\left(\mathbf1_{p_1\equiv p_2\bmod\delta}
                                  -\frac1{\varphi(\delta)}\right).      \tag{4}
\]
真指示的乘积由普通 CRT 给出，其余三个周期均值各为 \(1/(l\varphi(\delta))\)。这是因为 \(\varphi(q_1)\varphi(q_2)=\varphi(l)\varphi(\delta)\)，单位类在约化时有等大的纤维。这些恒等式允许任意素数幂。把含单位指示的三项以周期均值代替，其总误差为 \(O(N^2 Q\mathcal L^{O(1)})\)。例如在一个混合项中展开单位指示，每个除数对应的光滑格点和相对积分误差 \(O(1)\)，给 \(O(\tau(q_2)/\varphi(q_2))\)。此处 \(Q/M\) 有固定幂节省。

取 \(D=\mathcal L^{D_1}\)。在 \(\delta\le D\) 时，对允许的 \(p_i\) 按 \(\delta\) 的单位类计数。每类与均值之差均为 \(O_B(N\mathcal L^{-B})\)，因为 \(\log N\gg\mathcal L^\gamma\)，故固定幂的 \(\mathcal L\) 仍是 \(\log N\) 的固定幂，经典 Siegel–Walfisz 素数定理可在区间两端应用。额外去掉 \(p\mid A_0q_i\) 至多动 \(O_C(\mathcal L)\) 个素数。式 (4) 的素数和是两组居中计数的内积除以 \(l\)，而每个 \(\delta\) 上 \(\sum_{(q_1,q_2)=\delta}1/l\ll1/\delta\)。选 \(B\) 足够大即可。在 \(\delta>D\) 时，单位均值用 \(\sum_{\delta>D}1/(\delta\varphi(\delta))\ll\mathcal L^{O(1)}/D\)。不同素数在同一类时 \(\delta<2N\)，同类素数对数至多 \(O(N^2/\delta)\)，相等的对数至多 \(O(N)\)。这些给完整周期尾 \(O(MN^2\mathcal L^{O(1)}/D+MN\mathcal L)\)。

实际真指示平方中的 \(p_1=p_2\) 花 \(O(MN\mathcal L^{O(1)})\)。因 \(p\nmid A_0\)，在扩大的 \(m\) 区间上也有 \(mp\ne A_0\)。每个 \(mp\) 的重数至多 \(\tau(mp)\)，固定阶的 \(\tau(|mp-A_0|)\) 矩由平移后的单变量除数矩与 Cauchy 控制。在 \(p_1\ne p_2,\delta>D\) 时，\(\delta\mid p_1-p_2\)，且 \(mp_1\equiv A_0\bmod\delta\)。先合计 \(\delta,p_1\)，可能的 \((m,p_1,p_2)\) 至多 \(O(MN^2/D)\)；对每个三元组的模数对数用 \(\tau(|mp_1-A_0|)\tau(|mp_2-A_0|)\) 及 Cauchy，得到 \(O(MN^2D^{-1/2}\mathcal L^{O(1)})\)。因此仅余 \(\delta\le D,\ p_1\ne p_2,\ \delta\mid p_1-p_2\) 的非零 Poisson 频率。

令 \(m_0\) 为合并后的真剩余类，写 \(m_0p_1=A_0+\delta k_1 t\)，\(f=(p_1-p_2)/\delta\in\mathbb Z\)。第二同余给
\[
 p_2 k_1t\equiv A_0 f\pmod{p_1k_2},\qquad (p_2k_1,p_1k_2)=1.
\]
互素性只用 \(p_1\ne p_2,\ (p_i,q_i)=1,\ (k_1,k_2)=1\)。于是
\[
 \frac{hm_0}{l}\equiv
 \frac{A_0 h}{\delta p_1 k_1 k_2}
 +\frac{A_0 f h\,\overline{p_2 k_1}}{p_1 k_2}\pmod 1 .                \tag{5}
\]
整数差先除以 \(\delta\)，所以即使 \((\delta,k_2)>1\)，式 (5) 中的逆元仍然存在。例如 \(A_0=1282,\ q_1=9,\ q_2=27,\ p_1=5,\ p_2=23\) 时，\(\delta=9,\ f=-2,\ m_0=17\bmod27\)。所需逆元是 \(23^{-1}=2\bmod15\)，而 \(\delta\) 与 15 有公因子 3。

Poisson 的前因子为 \(M/l\)，权为 \(\widehat\psi(hM/l)\)。固定小 \(\xi>0\)。若 \(Q^2/M<X^{-\xi}\)，非零项快速衰减，否则截在 \(0<|h|\le H=X^{2\xi}Q^2/M\)。固定 \(p_1,p_2,\delta\)，分符号和二进频段。第一实相位大小及其固定阶尺度化导数由 \(D^{O(1)}X^{O(\xi)}\mathcal L^{O_C(1)}\) 控制，这是 \( |A_0|H\delta/(NQ^2)\ll D X^{2\xi}\mathcal L^{C}\) 的结果。对 \(k_1,k_2,h\) 分部求和，保留各自区间的单列系数和互素条件。对第二相位用 Bettin–Chandee 定理 1，整数乘子为 \(A_0 f\ne0\)，两列变量为 \(p_2 k_1,p_1 k_2\)，二者尺度 \(\asymp NQ/\delta\)、二范数均为 \(O(\sqrt Q)\)。定理保留这两列的互素，且 \(|A_0f|H/(NQ/\delta)^2\ll D X^{2\xi}\mathcal L^C\)。\(h\) 列的二范数为 \(O(\sqrt H)\)。连同 \(O(N^2)\) 对素数、\(\delta\le D\) 及 \(M/l\)，忽略 \(D^{O(1)}X^{O(\xi)+o(1)}\mathcal L^{O_C(1)}\) 的损失，上界为
\[
 \frac{MN^2}{Q}\sqrt H
 \left((HN^2Q^2)^{7/20}(NQ)^{1/4}
      +(HN^2Q^2)^{3/8}(HNQ)^{1/8}\right).
\]
代入 \(H\) 后，两项除以 \(MN^2\) 分别给 \((Q^{33}N^{36}/X^{17})^{1/20}\)、\((Q^{15}N^{15}/X^8)^{1/8}\)，仍允许上述小损失。(2) 的两个数值为 \(16.9908<17,\ 7.72275<8\)。先选 \(D_1,B\) 支付所需对数精度，取足够小的 \(\xi\) 和定理中的指数损失，得 (3)。

## 标记第一个含小素因子的左槽

取 \(\kappa=\epsilon/10,\ Z=\exp(L^\kappa),\ Y=A^{1/5000}\)，令 \(\mathcal P\) 为 \(Z<p\le Y\) 的素数。若有左槽含 \(\mathcal P\) 中的素因子，按 \(x_1,x_2,x_3\) 的次序取第一个这样的 \(x_i\)。对该槽写 \(x_i=p u\)，给每个 \(p\in\mathcal P\) 因子分配权 \(1/(1+\omega_{\mathcal P}(u))\)，其中 \(\omega_{\mathcal P}\) 数不同素因子。若整除该槽的每枚 \(\mathcal P\) 素数都只出现一次，所有标记权之和恰为 1。误差仅支于某个 \(p>Z\) 满足 \(p^2\mid n\) 的母整数，数目至多 \(A\sum_{p>Z}p^{-2}\ll A/Z\)。原真项在每个 \(n\) 上的绝对标签权至多 \(L^{O_C(1)}\tau(n)^{O(1)}\tau(A-n)^{O_C(1)}\)，其平方和为 \(O(AL^{O_C(1)})\)。单位中心在每个 \(n\) 上的模数绝对调和和也只有固定对数幂。因此平方因子带来的总误差对任意 \(K\) 为 \(O_K(AL^{-K})\)。

在标记后的行取短列 \(p\)，长列 \(m=n/p=a u\prod_{j\ne i}x_j\)。前面的槽均不含 \(\mathcal P\) 素数，所有这些限制及标记分母都在长列内。将 \((n,A)=1\) 分到长短两列。若 \(i=1\)，用 \(\log x_1=\log p+\log u\)，短列上的 \(\log p\) 由区间指标的分部求和支付一个 \(O(L)\) 因子。合并后的长权至多 \(L\tau(m)^{O(1)}\)。给各 \(b\) 选任意模长 1 的相位 \(\zeta_b\)，模数 \(q=be\) 的合并权为
\[
 c(q)=\mathbf1_{(q,A)=1}
       \sum_{\substack{be=q\\e\in J_b}}\zeta_b|w_b|\mu(e),
 \qquad |c(q)|\le L^C\tau(q)^{C+1}.
\]
真项已有 \((q,A)=1\)。可以先在真项及相应单位中心中截去 \(\tau(q)>L^H\) 的部分。真项用 \(q\mid A-n\)，中心用 \(\sum_{q\ll A}\tau(q)^j/\varphi(q)\ll_j L^{O_j(1)}\)，多插入一次 \(\tau(q)L^{-H}\) 即得任意对数精度。余下的模数列除以固定对数幂以应用 (3)。

硬区间的细节如下。将 \(p,u,m\) 及有需要时的 \(a\) 放入相对宽度 \(\Delta=L^{-B_0}\) 的格，仅保留完全满足 \(p u\in I_{x_i},\ pm\in\mathcal J\) 及可选 \(pm/a\) 父窗的格。各自的二进尺度也预先固定。被遗漏的原标签有 \(n\) 或其一个尺度为 \(S\) 的除数在端点带里，后者只涉及 \(S=X_i\) 或 \(S\asymp X_1X_2X_3\)。这样的 \(n\) 分别至多 \(O(\Delta A+1)\) 或 \(O(A(\Delta+1/S))\)，真项用上述移位矩，中心另乘模数的绝对调和和。故所有交界格的并集可付 \(O_K(AL^{-K})\)。\(J_b\) 的原端点已完整收入 \(c(q)\)。非空的内部格中 \(A/L^{T_1}\ll X=MN\ll A\)，因此 \(0<A\ll X(\log X)^{O(1)}\)。\(p\le Y\) 给 \(N\le X^{1/4000}\)，\(p>Z\) 给 \(N\ge\exp((\log X)^{\kappa/2})\)，模数 \(q\le A^{.452+1/16+o(1)}\) 给 \(Q\le X^{2573/5000}\)。所有格子及二进区间共有固定对数幂个，(3) 的精度可在最后选定。[256 的乘积端点估计](256-the-balanced-left-triple-and-two-right-groups.md)

回到原格，固定带标记的左标签和 \(b\)。若 \((n,b)=1\)，单位中心在提出 \(1/\varphi(b)\) 后，其至 \(E\) 的 \(e\) 前缀为
\[
 \sum_{\substack{s\mid\operatorname{rad}(b)\\s\le E,\ (s,An)=1}}
        \frac{\mu(s)}{s}\,M_\varphi(E/s;Anb),\qquad
 M_\varphi(V;d)=\sum_{\substack{j\le V\\(j,d)=1}}\frac{\mu(j)}{\varphi(j)}.
\]
若 \((n,b)>1\) 则中心为零。分解 \(s=(e,\operatorname{rad}(b))\) 给此式，允许 \((b,e)>1\)。两个端点 \(E\ge A^{.03}\)，\(s\le\sqrt E\) 时用第 254 篇无条件的 (6a)，\(s>\sqrt E\) 的尾为 \(O(\tau(b)L^{O(1)}/\sqrt E)\)。所以先对原 \(e\) 作有符号求和，再合计全部左标签和 \(b\)，原单位中心也是 \(O_K(AL^{-K})\)。至此第一个含 \(\mathcal P\) 因子的槽无论在哪个位置，其真项都已达到 (1) 的第一项精度。[254 的式 (6a)、(7)](254-two-smooth-factors-at-the-original-even-shift.md)

## 三个左槽均避开 \(\mathcal P\) 的质量

剩下的真项用绝对值。令 \(W=X_1X_2,\ w=x_1x_2\)。固定 \(q=be,\ a,x_3\) 后，有解的行满足 \((a x_3,q)=1\)，\(w\) 位于模 \(q\) 的指定单位类。其表示数至多
\[
            f(w)=\tau(w)\mathbf1_{\ p\mid w\Rightarrow p\notin\mathcal P}.
\]
这是非负乘法函数，素数幂上至多 \(2^j\)，且 \(f(w)\ll_\delta w^\delta\) 对每个 \(\delta>0\) 一致成立。\(q\le A^{.5145+o(1)}<W^{9/10}\)。对 \(w\asymp W\) 的常数个二进区间用 Shiu 定理，由 \(\sum_{Y<p\le4W}1/p=O(1)\) 和 Mertens 素数倒数和，得
\[
       \sum_{\substack{w\asymp W\\w\equiv A\overline{a x_3}\bmod q}} f(w)
       \ll \frac{W}{\varphi(q)L}(\log Z)^2.
\]
对 \(x_3\) 用相同定理、模数 1、去掉 \(\tau\) 因子，给 \(O(X_3\log Z/L)\) 个整数。真素数 \(a\) 只有 \(O(P/L)\) 个。乘上 \(\log x_1\ll L\)，且非空原盒有 \(P X_3 W\ll A\)。因此每个 \(q\) 的左绝对质量至多
\[
                         \frac{A(\log Z)^3}{\varphi(q)L^2}.
\]
最后用 \(q/\varphi(q)\ll\log L\)，合计 \(|w_b|\) 与 \(|\mu(e)|\le1\)。因 \((\log Z)^3\log L=L^{3\kappa}\log L\ll_\epsilon L^\epsilon\)，这正给出 (1) 的第二项。三个对数分母分别来自 \(x_1x_2\) 的指定进程、第三个左槽和原真素数 \(a\)。[Shiu，定理 1](https://doi.org/10.1515/crll.1980.313.161) · [Nair–Tenenbaum 第 1 页的进程界及一致范围](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=1)

## 复核

从仓库根目录运行 `python -B collab/codex/check_257.py`。精确核对 4,616 个完整周期和 2,370 个 CRT 相位。其中 868 个相位有 \((\delta,k_1k_2)>1\)，662 个有 \(p_1\mid k_2\) 或 \(p_2\mid k_1\)。另复算 788 个左母整数上的标记分解、600 个非零平方修正标签，以及 28 个保留各自 \(e\) 窗口的有符号右行。[复算脚本](check_257.py)

在项目锁定的 Lean 环境，从 `lean` 目录运行 `lake env lean ../collab/codex/MarkedPrimeDispersion.lean`。七个引理检查标记权、CRT 差商和相位、两项方差指数及原窗口的严格余量。七条 `#print axioms` 仅列 `propext`、`Classical.choice`、`Quot.sound`。渐近色散估计和剩余质量上界由本文书面推导给出。[Lean 核验](MarkedPrimeDispersion.lean) · [复验环境](../../docs/reproduce.md)
