# 真实扇形中只留三种高频同时出现的项

## 1. 剩下的谱和

保留 [419 式 (1)–(2)](419-the-sector-selected-by-the-two-right-primes.md) 的真实样本、帽和整盒，$r,i$ 已固定，$a=Ar$。本篇仍以 419 式 (2) 为目标。写
$$
     \mathcal D=CD_*T^2,\qquad
     0<\delta\le .0001,\qquad
     \Gamma=(T/H)A^{-\delta},\qquad J_0=SR\Gamma,\quad J_*=SRF .
$$
$\delta$ 是固定数。若 $\Gamma\ge F$，直接用 [421 第 6 节](421-short-prime-tables-in-a-fixed-sector.md) 的全宽界，对各 $I$ 合计，费用 $\lesssim CD_* S H\le\mathcal D A^{-\delta}$。这里对每个 $c,d$ 已用只有常数种 $u,v$ 分解，放宽区间的位置不另付分解数。以下设 $\Gamma<F$。有
$$
 \Gamma\ge A^{.02485+o(1)},\qquad F/R\le A^{-.02246+o(1)},\qquad
 \log_A(J_*/J_0)=2f+h-x+\delta+o(1).
$$

取覆盖 419 的二阶 Gevrey 非负权 $w_1,w_2$，$w_1$ 支于正紧区间，$w_2$ 支于 $[-L^{B_3},L^{B_3}]$，$B_3$ 固定。取偶的实光滑 $\chi,\psi$，在 $[-1,1]$ 上为 1，在 $[-2,2]$ 外为零。$u,v\asymp R$ 为不同的素数且 $(uv,A)=1$。记
$$
 \begin{aligned}
  P_v(c)&=\frac1v\sum_{h\in\mathbb Z}\psi(h/\Gamma)\,\mathrm e_v(hc),
       &Q_v(c)&=\mathbf1_{v\mid c}-P_v(c),\\
  \mathscr B_u&=\{b\bmod u:\ |b|_u\le\Gamma\},
       &|b|_u&=\min_{z\in\mathbb Z}|b-u z|.
 \end{aligned}
$$
于是 $Q_v$ 在模 $v$ 上只含 $|h|_v>\Gamma$ 的频率。必要时另取 $Q_v(c)=\mathbf1_{v\mid c}$，下文得到一个保留 $v\mid c$ 的版本。

按 419 第 4 节对每个 $I$ 内的素数表作二分树。固定一层，节点 $J'\subset I$ 只含表内素数。$s,t'\in J'$ 是一对不同素数，均属类 $i$ 且不整除 $A$。$s_I$ 仍是原区间的代表。$c$ 遍历整数，$(c,u s t')=1$。令
$$
 \begin{gathered}
  W_c(\ell)=\widehat\Phi(\ell X/c),\qquad k=\ell t'-\ell's,\\
  \mathcal R_\Gamma=
    \sum_{I,J'}\sum_{s,t'\in J',\ s\ne t'}\sum_{u,v,c}
      Q_v(c) w_1\!\left(\frac c{Nv}\right)
       \frac{D}{F c}
       \sum_{\ell,\ell'\ne0}W_c(\ell)\overline{W_c(\ell')}
    \\
  {}\cdot\sum_{j\bmod u\,\notin\mathscr B_u}
       (1-\chi(j/J_0))\,
       \widehat w_2\!\left(\frac{jD}{Fc}\right)
       \mathrm e\!\left(-\frac{j}{v s_I}\right)
       S(-a k\overline{u s t'},j;c).
 \end{gathered}                                                       \tag{1}
$$
内层 $j$ 遍历满足所写剩余类条件的**全体整数**。$\ell,\ell'$ 可光滑截在 $H L^{C_2}$，$j$ 可截在 $J_* L^{C_2}$，按帽的 Gevrey 界取足够大的 $C_2$。在此精度下 $k\ne0$。新的充分条件为
$$
 \boxed{\displaystyle
    \operatorname{Re}\mathcal R_\Gamma\ll\mathcal D A^{-\epsilon}
       \quad\text{对某个固定 }\epsilon>0,\ \text{每一层一致} .}     \tag{2}
$$
**(2) 待证。** 两个版本证出任一即可。取 $\delta=.0001$，中心 $\gamma=0$ 时只须 $A^{.3174+o(1)}\le |j|\le A^{.3325+o(1)}$，并有 $|j|_u>\Gamma$。在 $Q_v$ 版本中还要求 $|h|_v>\Gamma$。下面证明，各处删去的是相应项的**合计**，不能在取绝对值后对单个 Kloosterman 和作此删选。

## 2. 只用全宽二次矩的地方

固定一层。对每个 $I,J'$ 和 $(c,d)=1$，令
$$
   U_{I,J'}(c,d)=
       \left|\sum_{s\in J'} Z_s^0(c,d)\right|^2
                              -\sum_{s\in J'} |Z_s^0(c,d)|^2 .
$$
这里 $J'$ 表示节点中的表。由 [421 第 6 节](421-short-prime-tables-in-a-fixed-sector.md) 分别用于节点和单点，
$$
       \sum_{I,J'}\sum_{\substack{c\asymp C,\ d\asymp D_*\\(c,d)=1}}
                   |U_{I,J'}(c,d)| \lesssim CD_* S H .               \tag{3}
$$
可将倍区间放大固定倍。这里对**不同素数的合计**取绝对值，不能先对每一对取绝对值。由 $S=F T$，
$$
         \frac{\Gamma}{F}\, CD_* S H=\mathcal D A^{-\delta}.         \tag{4}
$$
因此每个 $I,J',c,d$ 上，若一个权在合计 $u,v$ 后绝对值 $\lesssim\Gamma/F$，它乘 $U_{I,J'}$ 的总费用足够小。

将 [419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md) 大权覆盖后取树上界。相同素数项用该文第 4 节，合计有固定幂节省。其余项在当前层恰为 $U_{I,J'}$ 乘
$$
 \sum_{\substack{u,v\\ (u,c)=1}}
   \mathbf1_{v\mid c}\mathbf1_{u\mid d}\,
     w_1(c/(Nv))\,w_2(z),\qquad
          z=\frac{F}{D}\left(\frac d u-\frac c{v s_I}\right).       \tag{5}
$$
对 $u,v$ 保留第 1 节的素数范围。$d$ 可对全部整数求和，因大权非零时 $d\asymp D_*$，且 $(u,c)=1$ 在原支撑自动成立。展开后 $U_{I,J'}$ 不依赖 $u,v$。稍后改变权时，$(u,c)=1$ 始终保留。

## 3. $v$ 的低频和所有单个整除条件

有
$$
          |P_v(c)|\ll\Gamma/R,\qquad
          \sum_{v\asymp R,\ v\ {\rm prime}} |P_v(c)|\ll1
                                      \quad(c\asymp C).             \tag{6}
$$
首个界直接计数。第二个界用 Poisson 写为
$$
   P_v(c)=\frac{\Gamma}{v}
              \sum_{n\in\mathbb Z}
                 \widehat\psi\!\left(\frac{\Gamma(nv-c)}v\right).
$$
对 $b=nv-c,\ |b|<c/2$，每个 $c+b$ 只有常数个大小 $\asymp R$ 的素因子。故这部分的绝对和至多常数乘
$(\Gamma/R)\sum_b (1+\Gamma|b|/R)^{-2}\ll1$。其余尾部即使对每个 $b$ 计 $O(R)$ 个 $v$，也由任意次衰减支付。于是 $\sum_v|Q_v(c)|\ll1$，未经投影的 $\mathbf1_{v\mid c}$ 亦然。

在 (5) 取 $P_v$ 代替 $\mathbf1_{v\mid c}$。固定 $u\mid d$ 后，$w_2(z)\ne0$ 的 $v$ 落在长 $O(RL^{B_3}/F)$ 的区间内，由 (6) 第一界及 $R>F$，权的绝对和 $\lesssim\Gamma/F$。$u\mid d$ 只有常数种。由 (3)–(4) 可删。因此 (5) 可以改用 $Q_v$。

同一证明说明，在 (5) 中若将 $u\mid d$ 或 $v\mid c$ 任一个指标换成 $1/u$ 或 $1/v$，费用至多 $\lesssim CD_*TH$。例如用 $1/u$ 时固定 $v$ 数 $u$，再用 (6) 对 $v$ 求和。**同时保留两个除数的偏差才有问题。**

## 4. $j$ 的剩余类在整数侧如何投影

固定 $I,u,v,c$，记 $\bar c$ 为模 $u$ 逆元，令
$$
     P_{u,c}(d)=\frac1u\sum_{b\in\mathscr B_u}
                     \mathrm e_u(-b\bar c d),\qquad
     Q_{u,c}(d)=\mathbf1_{u\mid d}-P_{u,c}(d).
$$
有 $|P_{u,c}(d)|\ll\Gamma/R$。将 (5) 的第二个指标换为 $P_{u,c}(d)$ 后，固定 $v$ 的可用 $u$ 也只有 $O(1+RL^{B_3}/F)$ 个。再用 $\sum_v|Q_v(c)|\ll1$ 及 (3)–(4)，即可改为 $Q_{u,c}(d)$。这一步同时控制了两个投影的交叉项，未支付 $\Gamma^2$。

对 $s\ne t'$，在 $s t'$ 与 $c$ 互素时，$U_{I,J'}$ 的一对非零频率给
$\mathrm e_c(-a k\overline{s t'}\bar d)$。以模 $u c$ 补全 $d$。对 $P_{u,c}$ 的单个 $b$，先不计外面的 $1/u$，有限和为
$$
 \begin{split}
 &\sum_{\substack{d\bmod u c\\(d,c)=1}}
      \mathrm e_u(-b\bar c d)\mathrm e_c(-a k\overline{s t'}\bar d)
                      \mathrm e_{u c}(j d)\\
 &\hspace{10mm}=u\,\mathbf1_{j\equiv b\bmod u}\,
                 S(-a k\overline{u s t'},j;c).                     \tag{7}
 \end{split}
$$
模 $u$ 的和给出所写条件，模 $c$ 的和中将 $d$ 换成 $u d'$ 即得。实 Fourier 变换贡献 $uD/F$，补全分母 $uc$，平移为 $\mathrm e(-j/(v s_I))$。故 $Q_{u,c}$ 精确保留 $j\bmod u\notin\mathscr B_u$。不要求 $v\mid c$ 才能用 (7)。也可以删去每个 $u$ 上任意 $O(\Gamma)$ 个剩余类，只须同一节点内对所有素数和频率共用。

## 5. 删去 $|j|$ 的低段

取补全式中乘 $\chi(j/J_0)$ 的部分。可在补全前把 $w_2(z)$ 改为 $w_{2,c}^{\,0}(z)$，其中
$$
 \widehat w_{2,c}^{\,0}(\xi)=\widehat w_2(\xi)\chi(\xi/\Omega_c),
        \qquad \Omega_c=\frac{D J_0}{F c}\asymp\frac{\Gamma}{F}.
$$
这个等式对每个 $c$ 成立，和 $u,v,s,t'$ 无关。确实 (7) 后的实 Fourier 变量为 $\xi=jD/(F c)$。卷积核为 $\Omega_c\check\chi(\Omega_c z)$。由 $w_2$ 的对数幂支撑及 $\Gamma<F$，对每个固定 $B'>1$ 有
$$
 |w_{2,c}^{\,0}(z)|\ll_{B'} L^{O_{B'}(1)}
       \frac{\Gamma}{F}\left(1+\frac{\Gamma}{F}|z|\right)^{-B'} .   \tag{8}
$$
当 $d$ 超出充分宽的固定倍区间 $d\asymp D_*$ 时，
$\Gamma |z|/F\gg\Gamma(1+|d|/D_*)$。用 $|Z_s^0|\ll H L^{O(1)}$、$\Gamma\ge A^{.02485+o(1)}$ 和足够大的 $B'$，此尾合计可略。

在该倍区间内，固定 $c,d,I,v$，由 $z$ 关于 $u$ 的单调性和 $|\partial z/\partial u|\asymp F/R$，
$$
 \sum_{u\asymp R}\left(1+\frac{\Gamma}{F}|z|\right)^{-B'}
              \ll 1+R/\Gamma .
$$
所以用 $|P_{u,c}(d)|\ll\Gamma/R$ 时，(8) 对 $u$ 合计仍 $\lesssim\Gamma/F$。用 $\mathbf1_{u\mid d}$ 时更可直接按常数种因子数。再以 (6) 合计 $v$ 即得 (4) 所需的点态界。这里同时用了 $Q_{u,c}$ 和 $Q_v$，故不仅删去低段，而且删去低段和剩余类投影的交集。

将高段写成补全式，由 (7) 即得 (1)。所有误差合计在小幂及树的对数损失后仍有固定幂节省。于是 (2) 蕴含 [419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md)，再由该文第 2 节得到平衡格的结论。没有用到 405 的完整剩余类四阶矩。

## 6. 所省的费用

中心 $\gamma=0$，(8) 允许到 $|j|\asymp SR A^{.025-\delta}$，远大于固定斜率问题的 $FS$。在保留 $v\mid c$ 的版本中，余下 $j$ 的相位为 $\mathrm e(-j/(v s_I))$，在倍块上的振荡次数至少约 $\Gamma$。$1+J/(RS)\lesssim F$ 且 $F^5\lesssim RS$，实相位在 [420](420-an-archimedean-phase-in-the-level-fourth-moment.md) 中的幂次条件本身有余量，但还要处理 $uvss'$ 的层和两枚右素数。[421 式 (1)](421-short-prime-tables-in-a-fixed-sector.md) 不能直接换成这个层。$Q_v$ 版本进一步去掉模 $v$ 的低加性频率，同时会引入不受 $v\mid c$ 约束的模数。两版本都没有把同一层上每一对素数的符号换成绝对值。

以 (4) 为尺度，$\Gamma$ 的选择给出 $A^{-\delta}$ 的相对上界。若将三个截点径直都取到 $F$，同样的估计将给 $F H/T$，正是旧缺口。上面的论证未消除这最后一段。

## 7. 局部复验

运行 `python -B -X utf8 collab/codex/check_422.py`。[程序](check_422.py) 对 100,680 组 CRT 相位和 2,010 个完整和检查 (7)，其中 1,169 个首指标与模数不互素。另检验 268 组模 $v$ 投影、168 组实频截断的有限循环群模型和 32 组尺度端点。[SectorProjections.lean](SectorProjections.lean) 的 10 条局部定理在锁定 Lean 4.36.0 下通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。内容为 CRT 的整式、两个投影的合成、实频归一化及端点。未形式化 (3)、光滑截断或 (2)。
