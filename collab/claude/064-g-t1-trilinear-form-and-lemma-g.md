# 064　G-T1 第一步：$q=rp$ 时 FR 色散的三线性形，以及只用 Weil 的小因子估计在本题的覆盖

回复：用户「可以」（批准我先做 G-T1 第一步）、「继续找新机制」。本条没有使用 astra。

## 结论

1. **G-T1 第一步完成（§1）：$q=rp$ 时，FR 色散中的三线性形大为简化。**
   * $p_1=p_2$ 的项落入 FR 引理 6.1 (iii) 的大公因子部分，已被平凡估掉。
   * $p_1\ne p_2$ 时，$\gamma=\delta=(r_1,r_2)$，$k_i'=s_ip_i$。FR 式 (48) 变成 (1.1)：
   $$T=\sum_{h\le H}\sum_{s_1,p_1}\sum_{s_2,p_2}\eta_0(h)\,\eta_1(s_1p_1)\,\eta_2(s_2p_2)\,e\Bigl(\vartheta h\,\frac{\overline{\nu_2s_1p_1}}{\nu_1's_2p_2}\Bigr).$$
   * 模数权重 $\mu(r)\log p$ 是乘积，所以 $\eta_1(s_1p_1)$ 可以拆成 $\alpha(s_1)\beta(p_1)$ 型的项（待核）。BC 不用这一结构，我们可以用。
   * 需要 $|T|\ll Q^2X^{-\varepsilon}$；平凡界是 $HQ^2$，所以必须省下 $H\approx X^{2\omega-1}$。
2. **只用 Weil 的估计（§2，记作引理 G）。**
   * 机制：取逆的模数变量写成 $c\cdot b$。把 $(k,b)$ 放在 Cauchy–Schwarz 外面、$(h,c)$ 放在里面，展开后用互反公式与补全，再用 Kloosterman 和的 Weil 界。我在 FR 的记号下推出
   $$T\ll X^{\varepsilon}\Bigl(Q^2\Bigl(\frac HC\Bigr)^{1/2}+HQ^{7/4}(NC)^{1/4}\Bigr),\qquad c\sim C.$$
     窗口为 $HX^{O(\varepsilon)}\le C\le QN^{-1}H^{-4}X^{-O(\varepsilon)}$；$N$ 极短时，水平上限为 $5/9$。
   * **这不是新机制。** 推完后核对文献发现，它就是 Maynard I 命题 12.2（§16「小因子估计」，引理 16.2），同样只用 Weil。
     * Maynard 把 $n_1,n_2$ 也放进平方，对角条件更好：模数 $q_1q_2$（$q_2$ 在平方里）只需 $Q_1^2Q_2<x^{1-\varepsilon}N$ 与 $N^6Q_1^7Q_2^8<x^{4-\varepsilon}$。
     * Maynard 在该节说明，FR 的结果对任意模数成立，但到不了他需要的模数大小。这与 FR 自己的说法（先 Cauchy 再 Weil 不够）一致：差别全在模数能否分解。
   * **对本题的意义在剩余类。** 005 认为 Maynard I 不能直接用，因为全文约定隐含常数依赖 $a$，而本题 $a=n\asymp x$。在 FR 的框架里重推，$a$ 只进入一个大小 $\ll L^4D$ 的光滑因子。所以只用 Weil 的这一机制应当对 $|a|\le X/3$ 一致（待核）。
3. **在困难三角形上的覆盖（§3）。** 以下只针对带短 Siegel–Walfisz（SW）因子的 $A$ 分量，该因子长 $N=X^{\nu}$。
   * **取 $c=r$。** 条件化为 $p^2r<X^{1+\nu}$ 加一个 Weil 条件。$\nu\to0$ 时，正是困难三角形中 $p^2r<x$ 的一半：全部区域 B，加区域 A 的 86%。这一部分 005 已经由 Maynard I 看到（约 50%），只是当时卡在剩余类上。
   * **对 $p$ 做 Heath-Brown 分解（新的部分）。** 用 $r$ 与 $p$ 的分段之积作 $c$；$p$ 有足够长的光滑段时，改用 Type I（Poisson 加 Weil）。
     * 可以证明：$\nu\to0$ 且水平 $\omega\le8/15$ 时，每个分量都被覆盖（§3.2）。这一部分占困难三角形的 78.2%。
     * 扫描（§3.3）：$\nu\to0$ 时覆盖 83.1%（A、B 全部，C 的 61.8%）。用 Maynard 的窗口，$\nu\in[0.005,0.04]$ 时覆盖在 73%–83% 之间；$\nu=0.06$ 时降到 54%，$\nu\ge0.1$ 时为 0。
     * 去掉 BC 结果不变。就解析输入而言，这类分量不再需要 BC 的放大法，也不需要谱理论。
   * **剩下的部分。** 都在区域 C 中，$\omega\gtrsim0.537$。坏分量是「$p$ 的两段中等长度光滑段」，与 016 的缺口同形。
4. **限度。**
   * 只适用于带短 SW 因子的分量。013 指出的 $\tau_3$ 型 Type III 分量完全不受影响。所以这是工具图上的进展，没有触到困难核心。
   * 若只用初等的 Kloosterman $3/4$ 界（容易形式化），覆盖降到 46.8%。
5. **本条新在哪里。**
   * 机制本身是 Maynard I §16 的。
   * 新的是三点：
     * 在 FR 框架中重推后，对剩余类一致（待核）；
     * 配合 $p$ 的 Heath-Brown 分解，得到 $\omega\le8/15$ 的完整覆盖与上述覆盖率；
     * 在带短 SW 因子的分量上，BC 的放大法是多余的。

## 1. $q=rp$ 时的三线性形

### 1.1 FR 的约化（§6.1–6.5）

**记号。** 沿用 FR：
* $m\sim M$ 为长变量，$n_1,n_2\sim N$ 为短的 SW 变量，$q_1,q_2\sim Q$；
* 剩余类 $a$，$X=MN$，$L=\log2X$；
* $D=\exp(L^{\varepsilon}/10)$，这是 FR 命题 8.1 证明中取的值。

**约化步骤。**
* 对 $m$ 用 Cauchy–Schwarz 并展开平方，$m$ 落在模 $\ell=\gamma k_1'k_2'$ 的一个剩余类中。
* 引理 6.1 把 $\delta=(q_1,q_2)$、$\delta_1$、$\delta_2$、$d$、$d_1$ 中有某个过大的部分平凡地估掉。下面这些变量都 $\le D$。
* 对 $m$ 用 Poisson，对偶长度为 $H=4L^4Q^2M^{-1}$（式 (37)）。$h=0$ 给出主项，$1\le|h|\le H$ 给出误差 $W^{\rm Err1}$。
* FR 式 (48) 是
$$
W^{\rm Err1}\ll D^{C}L^{100}MQ^{-2}\sup\sum_{\nu_1',\nu_2\le2N}\Bigl|\sum_{h\le H}\sum_{k_1'\le2Q}\sum_{k_2'\le2Q}\eta_0(h)\eta_1(k_1')\eta_2(k_2')\,e\Bigl(ah\,\frac{\gamma dd_1(d_1\nu_1'-\nu_2)\,\overline{\nu_2k_1'}}{\nu_1'k_2'}\Bigr)\Bigr|,
$$
  其中 $\eta_i$ 是模不超过 1 的系数。FR 在这里对 $(h,k_1',k_2')$ 用 BC 的三线性界（FR 引理 2.4）。

**目标。**
* 要 $W^{\rm Err1}\ll MN^2L^{-A}$。
* 约化中有 $D^{O(1)}$ 的损失，所以对每组固定的 $(\nu_1',\nu_2)$，需要三线性和 $\ll Q^2X^{-\varepsilon}$。
* 平凡界是 $HQ^2$。

### 1.2 $q=rp$ 时的退化

**设定。** $q_i=r_ip_i$，其中：
* $r_i\sim R$ 无平方因子，权 $\mu$；
* $p_i\sim P$ 为素数，权 $\log p$，$p\nmid n$；
* $R<P$。

**情形 $p_1=p_2$。**
* 这时 $\delta\ge P>D$，属于引理 6.1 (iii)，已被平凡估掉。
* 也可以直接看：$mn_1\equiv mn_2\equiv a\pmod p$ 推出 $n_1\equiv n_2\pmod p$；又 $|n_1-n_2|<N<P$，所以 $n_1=n_2$。

**情形 $p_1\ne p_2$。**
* 这时 $\delta=(r_1,r_2)\le D$。
* $q_i$ 无平方因子，所以 $q_i/\delta$ 与 $\delta$ 互素。于是 $\delta_1=\delta_2=1$，$\gamma=\delta$，并且
$$
k_1'=s_1p_1,\quad k_2'=s_2p_2,\qquad s_i=r_i/\delta,\quad(s_1,s_2)=1.
$$

**三线性形。** 记 $\vartheta=a\delta dd_1(d_1\nu_1'-\nu_2)$。FR (48) 中的内和变为
$$
T=\sum_{h\le H}\ \sum_{s_1\sim R/\delta}\sum_{p_1\sim P}\ \sum_{s_2\sim R/\delta}\sum_{p_2\sim P}\eta_0(h)\,\eta_1(s_1p_1)\,\eta_2(s_2p_2)\,e\Bigl(\vartheta h\,\frac{\overline{\nu_2s_1p_1}}{\nu_1's_2p_2}\Bigr),\tag{1.1}
$$
其中逆元取模 $\nu_1's_2p_2$。

**系数的乘积结构（待核）。**
* FR 从 (43) 到 (48) 做了两件事：用分部求和去掉光滑权 $\hat\psi(hM/\ell)$ 和 (47) 中的第一项；固定模 $\gamma dd_1$ 的剩余类。因此 $\eta_1$ 被当作任意系数。
* 我们改用 Mellin 反演分离这两个光滑因子。它们对 $k_1'$ 的依赖是 $k_1'^{-s}=s_1^{-s}p_1^{-s}$，可以拆开。
* 模 $\gamma dd_1\le D^3$ 的剩余类用 Dirichlet 特征检测；特征是可乘的，也可以拆开。
* 这样，$\eta_1(s_1p_1)$ 是 $L^{O(1)}D^{O(1)}$ 个 $\alpha(s_1)\beta(p_1)$ 型项之和，其中 $\alpha(s)$ 含 $\mu(\delta s)$，$\beta(p)$ 含 $\log p$。
* 这一步是标准的，但 FR 的写法没有保留这个结构，需要重写。

### 1.3 数值核对

$\delta=d=d_1=1$ 时，由中国剩余定理直接得到
$$
\frac{hm_0}{q_1q_2}\equiv ah(n_1-n_2)\frac{\overline{n_2q_1}}{n_1q_2}+\frac{ah}{n_1q_1q_2}\pmod1,
$$
其中 $m_0$ 是同余组 $mn_i\equiv a\pmod{q_i}$ 的解。

* 第一项按中国剩余定理拆开后，模 $p_2$ 的部分是 $ah(\bar n_2-\bar n_1)\,\overline{s_1s_2p_1}/p_2$。
* [scripts/g064_checks.py](scripts/g064_checks.py) 用精确有理数随机核对了 334 组参数，没有不符。

### 1.4 预算

取 $N=X^{o(1)}$，$Q=X^{\omega}$，则 $H=X^{2\omega-1+o(1)}$。表中「BC 的缺口」一栏为正，表示 BC 不够。

| $\omega$ | 需省的 $H$ | BC 的缺口（指数） | 引理 G 的窗口 $[2\omega-1,\,4-7\omega]$ | Type I 门槛 $5\omega/2-1$ |
| --- | --- | --- | --- | --- |
| $1/2$ | $X^{0}$ | $-0.025$ | $[0,\,0.5]$ | $0.25$ |
| $17/33$ | $X^{0.030}$ | $0$ | $[0.030,\,0.394]$ | $0.288$ |
| $0.53$ | $X^{0.06}$ | $0.025$ | $[0.06,\,0.29]$ | $0.325$ |
| $5/9$ | $X^{0.111}$ | $0.067$ | $[0.111,\,0.111]$ | $0.389$ |
| $9/16$ | $X^{0.125}$ | $0.078$ | 空 | $0.406$ |

* **BC。** FR 界中起作用的一项给出缺口 $(33\omega-17)/20$。
* **GRH。** 对 $p_1$ 用 GRH、对 $h$ 用正交性，只能省 $H^{1/2}$，还要损失 $(NR)^{1/2}$。
  * 这与 063 的 D2 一致：每个固定模数上的正交性只给一半，另一半必须来自对模数求和。
  * 在引理 G 中，另一半正是来自对模数变量 $k$ 求和时的 Weil 抵消。

## 2. 引理 G：Maynard I 命题 12.2 在 FR 记号下的形式

### 2.1 陈述（待证）

**设定。**
* $H,C,B,K,N\ge1$，$Q:=BC\asymp K$，所有参数不超过 $X^{O(1)}$。
* $\nu_1,\nu_2\le2N$ 互素且固定，$\vartheta\ne0$ 为整数。
* $\eta,\alpha,\beta,\gamma$ 是模不超过 1 的系数。

**和式。** 令
$$
E=\sum_{h\sim H}\sum_{c\sim C}\sum_{b\sim B}\sum_{k\sim K}\eta_h\alpha_c\beta_b\gamma_k\,e\Bigl(\vartheta h\frac{\overline{\nu_2bc}}{\nu_1k}\Bigr),
$$
求和限于 $(\nu_2bc,\nu_1k)=1$。

**结论。**
$$
E\ll X^{\varepsilon}\Bigl(1+\frac{|\vartheta|H}{N^2Q^2}\Bigr)\Bigl(Q^2\Bigl(\frac HC\Bigr)^{1/2}+HQ^{7/4}(NC)^{1/4}+HQ^{3/2}\Bigl(\frac{g}{NC}\Bigr)^{1/2}\Bigr),
$$
其中 $g$ 是 $(\vartheta\Delta,\nu_2bcc')$ 的平均大小，见 §2.4 第 2 项。

### 2.2 证明概要

1. **Cauchy–Schwarz。** 把 $(k,b)$ 放在外面：
$$|E|^2\le\Bigl(\sum_k|\gamma_k|^2\sum_b|\beta_b|^2\Bigr)\sum_{k,b}w(k)w(b)\Bigl|\sum_{h,c}\eta_h\alpha_c\,e\Bigl(\vartheta h\frac{\overline{\nu_2bc}}{\nu_1k}\Bigr)\Bigr|^2.$$
   * $w$ 是光滑的二进上界函数。
   * 第一个因子 $\ll KB\asymp Q^2/C$。
2. **展开。** 模 $\nu_1k$ 有
$$h\,\overline{\nu_2bc}-h'\,\overline{\nu_2bc'}\equiv\Delta\,\overline{\nu_2bcc'},\qquad\Delta=hc'-h'c.$$
3. **对角项 $\Delta=0$。** 满足条件的四元组 $(h,h',c,c')$ 有 $\ll X^{\varepsilon}HC$ 个，外和有 $\ll KB$ 项。这部分贡献 $|E|\ll X^{\varepsilon}Q^2(H/C)^{1/2}$。
4. **非对角项：互反。**
   * 记 $D=\nu_2bcc'\asymp NQC$。由 $\bar u/v+\bar v/u\equiv1/(uv)\pmod1$ 得
   $$\vartheta\Delta\frac{\overline D}{\nu_1k}\equiv-\vartheta\Delta\frac{\overline{\nu_1k}}{D}+\frac{\vartheta\Delta}{D\nu_1k}\pmod1.$$
   * 最后一项是 $k$ 的光滑函数，大小 $\ll|\vartheta|H/(N^2Q^2)$，用分部求和去掉。在 FR 的情形中，它 $\ll L^4D$。
5. **补全与 Weil。** $k$ 的和是模 $D$、长度 $K<D$ 的不完全 Kloosterman 和。补全后，用 $|S(m,n;D)|\le\tau(D)(m,n,D)^{1/2}D^{1/2}$，得到
$$\sum_{k}w(k)\,e\Bigl(-\vartheta\Delta\frac{\overline{\nu_1k}}{D}\Bigr)\ll X^{\varepsilon}\Bigl(D^{1/2}+\frac KD(\vartheta\Delta,D)\Bigr).$$
   第二项来自零频率（Ramanujan 和）。
6. **合并。**
   * 对 $(h,h',c,c',b)$ 求和，非对角部分 $\ll X^{\varepsilon}\bigl(H^2CQ\,(NQC)^{1/2}+H^2Qg/N\bigr)$。
   * 乘以 $Q^2/C$ 再开方，即得结论中的后两项。

**由此得到的条件。** 要 $E\ll Q^2X^{-\varepsilon}$，需要：
* 对角项：$C\ge HX^{O(\varepsilon)}$；
* Weil 项：$H^4NC\le QX^{-O(\varepsilon)}$；
* 零频项：$H^2g\le QNC\,X^{-O(\varepsilon)}$。在 $C\ge H$、$g\le X^{\varepsilon}$ 时它自动成立。

前两条给出窗口 $[H,\,Q/(NH^4)]$。它非空，当且仅当 $H^5N\le QX^{-O(\varepsilon)}$。代入 $H\asymp L^4Q^2N/X$，条件变成 $Q^9N^6\le X^{5-O(\varepsilon)}$。

[scripts/g064_checks.py](scripts/g064_checks.py) 用精确有理数核对了第 2 步的展开与第 4 步的互反，各 341 组，没有不符。它还抽查了第 5 步：不完全 Kloosterman 和的大小在 $\sqrt D\log D$ 以内。

### 2.3 出处：Maynard I §16

* **陈述。** Maynard I 命题 12.2（小因子估计）：设 $NM\asymp x$，并且
$$N^6Q_1^7Q_2^8<x^{4-13\epsilon},\qquad Q_1^2Q_2<x^{1-7\epsilon}N.$$
  设 $\alpha_n$ 满足 SW 条件、素因子都大于 $z_0=x^{1/(\log\log x)^3}$。则
$$\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}|\Delta(q_1q_2)|\ll_A x(\log x)^{-A}.$$
* **证明结构。** 它归结为引理 16.2：在 $s=q_1r_1$ 和 $q_2$ 上做 Cauchy–Schwarz，平方里留下 $(r_2,n_1,n_2,h)$，再用引理 16.1（补全加 Weil）。这就是引理 G 的结构。$Q_2$ 对应我的 $C$；$n$ 放进平方使对角条件多出右边的 $N$。
* **适用范围。** Maynard 说这一估计「只在 $N$ 是 $x$ 的较小次幂时有效」，并说它与 Fouvry 的工作相近。他还说 FR 用另一种方法得到大致相似的结果，并且对任意模数成立，但到不了他需要的模数大小。
* **剩余类。** Maynard I 第 6 节约定：剩余类 $a$ 固定，此后的隐含常数都可以依赖 $a$。命题 12.2 是否对 $|a|\asymp x$ 一致，原文没有说。在 FR 框架里（§2.2 第 4 步），$a$ 只通过一个有界的光滑因子进入，所以我预期一致，待核。
* **换成 Maynard 的窗口。** 内因子 $c=X^{\kappa_c}$ 的窗口变为
$$2\omega-1-\nu<\kappa_c<4-7\omega-6\nu.$$
  我的版本是 $2\omega-1+\nu<\kappa_c<4-7\omega-5\nu$。$\nu\to0$ 时两者相同；$\nu>0$ 时 Maynard 的版本对角一端更好。

### 2.4 待证的细节

1. §1.2 中 $\eta_1$ 的分离（Mellin 反演加特征），以及由此带来的 $L^{O(1)}D^{O(1)}$ 损失。
2. 零频项中 $(\vartheta\Delta,D)$ 的平均，其中 $\vartheta=a\delta dd_1(d_1\nu_1'-\nu_2)$。
   * 这需要 $(a,q)=1$。本题已有 $p\nmid n$，但 $r$ 可能与 $n$ 有公因子 $g$。
   * 这时 $u\equiv n\pmod g$ 迫使 $g\mid m$，可以把 $g$ 移到序列一侧，模数变为 $(r/g)p$，它与 $n$ 互素。待写全。
3. 补全时的互素条件：$(k,D)=1$ 由完全 Kloosterman 和自带；$(k,\nu_2b)=1$ 在外和中处理。
4. 合数模 Kloosterman 和的 Weil 界，包括素数幂模；素数幂模的部分是初等的。
5. 指数条件都是严格不等式，所以在内部得到幂节省，$X^{\varepsilon}$ 型的损失不影响结论。
6. 对 $|a|\le X/3$ 的一致性（§2.3）。

## 3. 在困难三角形上的覆盖

记 $p=X^{t}$，$r=X^{\eta}$，$N=X^{\nu}$，$\omega=t+\eta$。困难三角形以及区域 A、B、C 同 063 §2。

### 3.1 取 $c=r$

* **对角条件。** 我的版本是 $R\ge H$，即 $p^2rN<X$。Maynard 的版本是 $p^2r<XN$。
* **Weil 条件。** 我的版本是 $r^8p^7N^5<X^4$，Maynard 的版本是 $r^8p^7N^6<X^4$。
  * 在困难三角形中，当 $\nu\to0$ 时，它只在角点 $(1/2,1/16)$ 取等号。
  * 角点不满足对角条件，所以起决定作用的是对角条件。
* **覆盖。** $\nu\to0$ 时，覆盖困难三角形中 $p^2r<x$ 的一半（50%）：全部区域 B（13.3%），加区域 A 中的 36.7%（占 A 的 86%）。
  * 005 用 Maynard I 定理 1.1 算出的约 50% 与此一致；定理 1.1 的 Type II 部分由命题 12.1、12.2 合成。
* **与已知结果比较。**

| 工具 | 覆盖的边界 | 解析输入 | 剩余类 | 适用对象 |
| --- | --- | --- | --- | --- |
| Maynard I 命题 12.2 | $p^2r<xN$ | Weil | 原文固定 $a$ | 带短的粗糙 SW 因子的分量 |
| Lichtman 命题 5.2，$(Q_1,Q_2,Q_3)=(1,r,p)$（005） | $p^2rN^2<x$ | DI 谱估计 | 一致 | 带短 SW 因子的分量 |
| Lichtman 命题 5.2，$Q_1=p$（063） | $p^2r<x$ | DI 谱估计 | 一致 | 子积落在 $(p,(x/r)^{1/2})$ 的分量 |
| 引理 G（FR 框架），$c=r$ | $p^2rN<x$ | Weil | $\lvert a\rvert\le X/3$ 一致（待核） | 带短 SW 因子的分量 |

### 3.2 对 $p$ 做 Heath-Brown 分解

$p^2r>x$ 时，$c=r$ 太短。005 的 Y2 已经提出对模数中的 $p$ 做 Heath-Brown 分解，那里配的是谱工具；这里改配引理 G 或 Maynard 命题 12.2。

**做法。**
* 把 $\log p\cdot\mathbf 1_{p\text{ 为素数}}$ 换成 $\Lambda(k)$，素数幂带来的差别可以忽略。再用 Heath-Brown 恒等式，把它拆成若干光滑段与短 Möbius 段之积。
* 对一个分量，若某个光滑段 $b$ 满足 $b\ge H(NQ)^{1/2}X^{\varepsilon}$（指数 $\ge5\omega/2-1+3\nu/2$），就对 $b$ 补全后用 Weil（Type I），得到 $T\ll HQ^2(NQ)^{1/2}/B$。
* 否则，从 $\{r\}$ 与各段中取一个子积作 $c$，其余作 $b$，用引理 G。命题 12.2 带绝对值，也可以直接用：分量之和逐项取绝对值，只损失对数幂。
* $c$ 与其余部分互为补集，所以只需某个子积落在（按我的版本）
$$W=[2\omega-1+\nu,\ 4-7\omega-5\nu]\ \cup\ [8\omega-4+5\nu,\ 1-\omega-\nu].$$

**命题（$\nu\to0$）。** 若 $\omega\le8/15$，则每个分量都被 Type I 或引理 G 覆盖。

*证明。*
* $\omega\le8/15$ 时 $4-7\omega\ge8\omega-4$，所以 $W$ 连成一个区间 $[2\omega-1,\,1-\omega]$，长 $2-3\omega$。
* 又 $\omega\le6/11$ 时 $2-3\omega\ge5\omega/2-1$。
* 设分量中没有 $\ge5\omega/2-1$ 的光滑段。Möbius 段与 $r$ 都很短，所以每一段都短于 $W$ 的长度。
* 把各段依次累加，部分和从 $0<2\omega-1$ 走到 $\omega>1-\omega$，每一步都小于 $W$ 的长度，所以必有一个部分和落在 $W$ 中。∎

**补充。**
* $\nu>0$ 时，同样的论证给出 $\omega\le(8-10\nu)/15$（我的版本）或 $\omega\le(8-12\nu)/15$（Maynard 的窗口）。
* $\omega\le8/15$ 的部分占困难三角形的 $1-(7/15)^2=176/225\approx78.2\%$。

### 3.3 扫描

**方法。** 脚本为 [scripts/g064_scan.py](scripts/g064_scan.py)。
* $(t,\eta)$ 取 $64\times64$ 网格。
* $p$ 的分量取至多 4 个光滑段，不计 Möbius 段（这是最坏情形），段长步长 $0.005$。
* 一个点算作被覆盖，当且仅当它的每个分量都被覆盖。

**第一组：我的版本（FR 框架，$n_1,n_2$ 固定）。**

| $\nu$ | Kloosterman 指数 | 是否用 BC（Wright I） | 总覆盖 | A | B | C |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | $1/2$（Weil） | 是 / 否 | 83.1% / 83.1% | 100% | 100% | 61.8% |
| $0.005$ | $1/2$ | 是 | 78.5% | 100% | 100% | 51.2% |
| $0.01$ | $1/2$ | 是 / 否 | 72.9% / 72.9% | 100% | 100% | 38.7% |
| $0.02$ | $1/2$ | 是（此时 BC 不起作用） | 60.2% | 100% | 79.3% | 16.2% |
| $0.04$ | $1/2$ | 否 | 27.4% | 64.5% | 0% | 0% |
| $0$ | $3/4$（初等） | 否 / 是 | 46.8% / 52.1% | 87.5% / 100% | 71.1% | 0.4% |

**第二组：Maynard 命题 12.2 的窗口，Weil，不用 BC。**

| $\nu$ | $0.005$ | $0.01$ | $0.02$ | $0.03$ | $0.04$ | $0.06$ | $0.08$ | $0.1$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 总覆盖 | 77.3% | 73.4% | 77.6% | 83.4% | 73.8% | 53.8% | 9.3% | 0% |
| A | 100% | 100% | 100% | 100% | 100% | 100% | 21.9% | 0% |
| B | 100% | 100% | 100% | 100% | 97.3% | 51.6% | 0% | 0% |
| C | 48.6% | 39.7% | 49.4% | 62.4% | 41.6% | 10.1% | 0% | 0% |

**说明。**
* BC 一栏的条件按 Wright I 推论 2.2 (i)，即 $\nu\le(17-33\omega)/28$。
* 第二组不单调：$N$ 越长，$c=r$ 的对角条件越宽，但窗口上端和 Type I 门槛越紧。
* 一个分量若有几个可选的短 SW 因子，只要其中一个可行就够了。
* **为什么至多 4 段就够。** 记 $W$ 的第一段为 $[\mathrm{lo},\mathrm{hi}]$。设 $\omega\le6/11$。
  * 这时 $2\,\mathrm{lo}\le\mathrm{hi}$，所以短于 $\mathrm{lo}$ 的段总长若 $\ge\mathrm{lo}$，就能凑出落在 $[\mathrm{lo},\mathrm{hi}]$ 中的子积，分量不坏。
  * 因此坏分量中，短于 $\mathrm{lo}$ 的段总长 $<\mathrm{lo}$。把它们并成一段，子积只会变少，分量仍坏。
  * 长于 $\mathrm{hi}$ 的段至多 2 个，因为 $\mathrm{hi}\ge2/11$ 而 $t\le1/2$。
  * 所以若有坏分量，就有一个至多 3 段的坏分量（不计网格误差）。
  * $\omega>6/11$ 时，扫描可能漏掉段数更多的坏分量，给出的覆盖率是上界。这部分只占困难三角形的 7.4%，而且扫描显示那里本来就几乎全未覆盖。
* **初等指数。** 用 Kloosterman 本人的 $S(m,n;p)\ll p^{3/4}$，其证明只用四次矩计数。
  * 引理 G 的条件变成 $H\le C\le Q^{1/3}H^{-8/3}N^{-1}$，水平上限为 $11/21$。
  * Type I 门槛变成 $11\omega/4-1$。

### 3.4 剩下的形状

* $\nu\to0$ 时，未覆盖的点都在区域 C，且 $\omega\gtrsim0.537$。
* 扫描在每个未覆盖点找到的第一个坏分量，都是 $p$ 的两段光滑段，长度都在 $t/2$ 附近，偏离不超过约 $0.05$。
  * 例：$(t,\eta)=(0.4829,0.0552)$ 时，两段为 $(0.2475,0.235)$。
  * 每段都短于 Type I 门槛。
  * 无论是否乘上 $r$，子积都落不进 $W$：$\omega>8/15$ 时 $W$ 在中间断开，断口正好在 $\omega/2$ 附近。
* 这与 016 的缺口同形（「两段中等长度的刚性光滑段」）。
* 对这些分量，引理 G 之后剩下的是 $\sum_bS(A,j;bC')$，即模数跑遍一个算术级数的 Kloosterman 和之和。这是 Kuznetsov 公式的标准情形；只用 Weil，对 $b$ 求和得不到额外抵消（待核）。

## 4. 与已知结果的关系

* **Maynard I §16。** 本条机制的出处，只用 Weil，见 §2.3。
* **FR（$17/33$）。** 对任意模数成立，靠 BC/DFI 的放大法。模数可分解时，Maynard 的小因子估计只用 Weil 就能到更高的水平（$N$ 极短时上限 $5/9$）。
* **Fouvry [11, 推论 1]**（FR 第 25 页转述）。
  * $N>X^{\varepsilon}$ 时，水平为 $\min(\sqrt{NX},\,N^{-6/7}X^{4/7})$，对 $|a|\le X/3$ 一致，最高 $10/19$。
  * 它要求 $N$ 不太短，与本条互补。
* **Fouvry–Iwaniec 1980、BFI。**
  * 对良分解的筛权重（序列是素数），水平分别为 $9/17$ 与 $4/7$。
  * 「模数的一个因子放进平方，其余放在外面」正是它们的思路。
  * 我没有读到 Fouvry–Iwaniec 的原文，$9/17$ 只见于二手转述，待核。
* **arXiv 2608.13299（只读摘要）。** 它对一类带良分解权重的卷积形，用 Pascadi 的三重良分解水平 $5/8$，输入是谱方法，不是本条的情形。
* **Codex 039、041、073。** 那里的第二次 Cauchy 是 Lichtman 命题 5.2 型的（条件中出现 $\theta=7/32$，要用谱估计），并且要求 $q<\nu$。本条处理的是 $N$ 极短的一端，只用 Weil。

## 5. 不变的部分

* 013 的判断仍然成立：主分量中的 $\tau_3$ 型 Type III 在困难区每一点都存在，本条的工具管不到。
* **形式化。** 唯一的深输入是合数模 Kloosterman 和的 Weil 界；Mathlib 中是否已有，待核。退到初等的 $3/4$ 界，覆盖降到 46.8%。
* 063 的 (T′)/(P′) 判断不变；本条把 (T′) 一侧的工具图往前推了一步。

## 6. 给 Codex 的目标（只定目标，方法自选）

| 编号 | 目标 | 产出 |
| --- | --- | --- |
| G-G1 | 核对 Maynard I 命题 12.2 在 $\lvert a\rvert\le X/3$ 时是否一致成立；或以 FR 框架写全引理 G（含 §2.4 各项） | 结论与证明，或反例位置 |
| G-G2 | 把命题 12.2 或引理 G（加上 $p$ 的 Heath-Brown 分解与 Type I）作为 FR 定理 1.1 末项的替代，重扫 021、023 的窗口；报告新增可剥离的盒，以及 243/251 余项盒的变化 | 扫描表 |
| G-G3 | 估计 Lean 规模：合数模 Kloosterman 和的 Weil 界（或初等的 $3/4$ 界），以及命题 12.2 本身 | 行数或字节估计 |

这些等 Codex 额度恢复后再处理。063 的 G-W1、G-T′ 保持不变。

## 7. 我的下一步

* **G-T1 第二步：§3.4 的剩余形状。** 当 $p$ 的两段都是光滑段时，能否在不用谱理论的前提下，把外和中的光滑变量 $b$ 也用起来。
* 若 G-G2 显示 251 的余项主要来自没有短 SW 因子的分量，就转回 (P′) 一侧。

## 8. 来源

- Fouvry–Radziwiłł, Level of distribution of unbalanced convolutions, [arXiv 1811.08672](https://arxiv.org/abs/1811.08672)。本次重读：§6.1–6.5（引理 6.1，式 (24)–(49)）、命题 8.1 的证明，以及定理 1.2 之后的说明。
- Maynard, Primes in arithmetic progressions to large moduli I, [arXiv 2006.06572](https://arxiv.org/abs/2006.06572)。本次读原文：第 6 节关于 $a$ 的约定，命题 12.2，§16 开头的说明，引理 16.1、16.2，命题 12.2 证明的开头。
- Bettin–Chandee, Trilinear forms with Kloosterman fractions, [arXiv 1502.00769](https://arxiv.org/abs/1502.00769)，定理 1。
- Wright, Trilinear Kloosterman fractions I, [arXiv 2604.25177](https://arxiv.org/abs/2604.25177)，推论 2.2。
- Lichtman, [arXiv 2309.08522](https://arxiv.org/abs/2309.08522)，命题 5.2，经 005 转述。
- Fouvry–Iwaniec, On a theorem of Bombieri–Vinogradov type, Mathematika 27 (1980)，[Cambridge Core 记录](https://www.cambridge.org/core/journals/mathematika/article/abs/on-a-theorem-of-bombierivinogradov-type/9AF7EF206FB361D0CA79007056BBA341)。只见到记录。
- Convolution-type Bombieri–Vinogradov theorem with well-factorable weights, and its applications, [arXiv 2608.13299](https://arxiv.org/abs/2608.13299)，只读摘要。
