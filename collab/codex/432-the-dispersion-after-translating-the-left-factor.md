# 变动左因子后的第一次色散

## 1. 单个带符号和的充分性

在 [431](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 的整盒内取 $P=A^{.016}$，$a\in\mathcal A$，$1\le z\le L^{B_1}$。固定 $B_1>0$，$A$ 为充分大偶数。用 $B'=BP,\ F'=N/B',\ H'=B'R^2/M$，以及 $S=P_x$ 的尺度、$D=W$ 的尺度，$N\asymp DS,\ NM\asymp_{\log}A$。由 [419 式 (1)](419-the-sector-selected-by-the-two-right-primes.md)，
$$
 \begin{aligned}
 .01886+o(1)&\le\log_A F'\le .02403+o(1),\\
 .1758+o(1)&\le\log_A H'\le .18103+o(1),\qquad
                     \log_A R\ge .05739+o(1).
 \end{aligned}                                                      \tag{1}
$$
取独立区间中两枚真素数 $U=sW$ 的标签数 $\alpha_U$，$(U,A)=1$，以及尺度 $R$ 上的素数 $p\nmid A$ 的有界权 $\beta_p$。$U$ 的两枚素数分别在 $.23$ 和 $.31$ 附近，$\alpha_U\le1$。用非负紧支光滑大权 $w(l/B),\psi(m/M)$，均支于固定正紧区间，覆盖外列，$\psi$ 为二阶 Gevrey。$\widehat\psi$ 取负号 Fourier 变换。令 $\sum^\dagger$ 遍历
$$
 \begin{gathered}
  a\in\mathcal A,\quad u\ne v\text{ 为上述 }p\text{ 的两份},\qquad
             U_1=c_0>U_2=d_0s,\quad \alpha_{U_1}\alpha_{U_2}\ne0,\\
  c_0-d_0s=l a g,\qquad l,g\in\mathbb N,\quad \mathcal L=l a,\qquad
           (\mathcal L,c_0d_0s u v)=1,\qquad c=c_0v.
 \end{gathered}
$$
$l$ 取**全部整数**，允许 $(l,A)>1$、$a\mid l$，$g\ll F'$。两份 $U_i$ 互素，因公素因子与 $\mathcal L$ 互素且大于 $g$。对足够大的固定 $C_2$，记
$$
 \begin{aligned}
 \mathcal E(z)={}&\sum\nolimits^\dagger
   \alpha_{U_1}\overline{\alpha_{U_2}}\beta_u\overline{\beta_v}
      w(l/B)\frac{M}{\mathcal L u v}\\
 &{}\cdot\sum_{0<|j|\le H'L^{C_2}}
  \widehat\psi\left(\frac{j M}{\mathcal L u v}\right)
  \mathrm e\left(\frac{A j}{c_0\mathcal L u v}\right)
  \mathrm e_c(A g j\overline{d_0s u})\
  \mathrm e_a(-z j\overline{uv}).
 \end{aligned}                                                      \tag{2}
$$
在 [417](417-a-marked-prime-in-any-short-product.md) 所用的完整周期大筛及混合项补全输入下，[431 式 (4)](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 只需对 $K>0$ 证
$$
       \boxed{\displaystyle
           \operatorname{Re}\mathcal E(z)
                   \ll_K M N^2(B')^{-1} L^{-K}.}                   \tag{3}
$$
**(3) 待证。** 可以只对 $1\le z\le L^{B_1}$ 平均，前提是 $B_1$ 按 431 第 1 节所需取足。也可以将 (3) 改为对 $\mathcal E(z)-\mathcal E(0)$ 的同一上界，见第 5 节。

## 2. 方差和完整周期

在原位置把 $l=bj_0$ 合成一列。左标签上的对数先按 [419 第 2 节](419-the-sector-selected-by-the-two-right-primes.md) 拆开并分部求和。余下外权 $\lambda_{l,m}$ 有固定次除数幂和对数幂包络。改用 431 第 2 节末的中心，固定 $z$ 的误差为 $\ll A P^{-1} L^{O(1)}$。对 $l,a,m$ 用 Cauchy，定义
$$
 \begin{aligned}
 \mathcal V(z)=\sum_{a\in\mathcal A,l,m}w(l/B)\psi(m/M)
   \sum_{b_1\in\mathscr B_{\mathcal L,z}(m)}
 \left|\sum_{\substack{U,p\\(U,\mathcal L p)=1,\ p\nmid\mathcal L}}
    \alpha_U\beta_p\left(
       \mathbf1_{U\equiv b_1\bmod\mathcal L}
                 \mathbf1_{m U\equiv A\bmod p}
                 -\frac{\mathbf1_{(m,p)=1}}{\varphi(\mathcal L p)}
            \right)\right|^2 .
 \end{aligned}                                                      \tag{4}
$$
$\mathscr B_{\mathcal L,z}(m)$ 按 [431 第 3 节](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 定义，先在原位置取唯一的单位解，若没有则原项为零。平方后补入其余位置。外权的平方和 $\ll M B' L^{O(1)}$。所以按任意对数精度只须使 (4) 相对于 $\mathcal D=MN^2/B'$ 省任意固定对数幂。

展开平方。$p_1=p_2$ 的部分先按真行和中心各自取平方上界。真行有 $\mathcal Lp_1\mid U_1-U_2$，故 $U_1=U_2$，因为 $F'\ll R A^{-.03}$。其余 $U_1=U_2$ 的真乘积也可合计。给定 $m,U$ 后 $A-mU\ne0$，$l,u,v$ 均从其除数中选。再有
$$
                       a\mid A-(m+l z)U .
$$
右端非零，因为 $U>1$ 且 $(U,A)=1$，绝对值至多 $A^{O(1)}$。故 $a$ 只有常数种选择。总费用 $\ll MN L^{O(1)}$，使用 [417 第 3 节](417-a-marked-prime-in-any-short-product.md) 的移位除数矩。相等 $p$ 的中心平方，上界为
$$
  \lesssim \sum_{a,l} M(l,A) R
                        \frac{N^2}{(B'R)^2}\lesssim\mathcal D/R ,
$$
因为 $a\nmid A$，每个 $m$ 的单位解至多 $(\mathcal L,A)=(l,A)$。这里 $\lesssim$ 只在已有固定幂节省时允许任意小幂。

对 $u\ne v$ 用 [430 式 (7)](430-small-translates-of-the-right-cofactor.md) 的周期均值。两份自身 $(U,p)=1$ 自动成立。真周期中相同 $U$ 的费用 $\ll MN L^{O(1)}$。完整有符号均值是模 $\mathcal L$ 的单位类方差乘以
$$
      \frac{M\int\psi}{\mathcal L u v}\,\beta_u\overline{\beta_v}.
$$
求 $u,v$ 后绝对值只花固定对数幂。每个整数 $\mathcal L\asymp B'$ 可作 $\mathcal L=l a$ 的方法至多为常数，因为 $a>P$。故按 [417 第 2 节](417-a-marked-prime-in-any-short-product.md) 的大筛及 Siegel–Walfisz，合计为 $\ll_K\mathcal D L^{-K}$。这一步用 $B'/N=1/F'$，不付 $P$ 倍。后面只须估 $u\ne v$ 时双中心、两个混合积和不同 $U$ 的真乘积各自减周期。

## 3. 双中心与混合积

令 $h_l=(A,l)$。双中心中，$(m+l z,\mathcal L)=h_l$ 时单位类数为
$$
           z_l=\varphi(\mathcal L)/\varphi(\mathcal L/h_l)
                    \le h_l ,
$$
否则为零。对 $h_l\mid m+l z$、$((m+l z)/h_l,\mathcal L/h_l)=1$ 和 $(m,u v)=1$ 容斥。每个非空同余的光滑计数误差为 $O(1)$。于是每对的双中心误差 $\lesssim h_l/((B')^2 R^2)$，合计 $\lesssim N^2/B'$，用 $\sum_{l\asymp B}(l,A)\lesssim B$。

混合积以 $U_1,u$ 为真。模 $\mathcal L$ 的类只能是 $U_1$ 的类。写 $m=T m'$，$T\mid v$，带 $\mu(T)$。由 [431 式 (7) 后](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 的校正和逆元互反，除去标签及 $\mu(T)$，非零频部分为
$$
 \begin{aligned}
 \frac{M w(l/B)}{T\mathcal L u\varphi(\mathcal L v)}
 \sum_{j\ne0}
  \widehat\psi\left(\frac{j M}{T\mathcal L u}\right)
  \mathrm e\left(\frac{A j}{U_1 T\mathcal L u}\right)
  \mathrm e_{U_1 T}(-A j\overline{\mathcal L u})
  \mathrm e_a(-z j\overline{T u}).
 \end{aligned}                                                      \tag{5}
$$
固定 $a,u,v,T,j$，末相位不含 $l$。在 $|j|\le J=L^{C_2}T B'R/M$ 内，两个光滑因子及实相位对 $l/B$ 的总变差只花对数幂。尾部按二阶 Gevrey 衰减，取 $C_2$ 足够大使总费用为 $O(A^{-10})$。写
$$
 \frac{\mathcal L v}{\varphi(\mathcal L v)}
 =\frac a{a-1}\frac v{v-1}
       \sum_{\substack{d\mid l\\(d,av)=1}}\frac{\mu^2(d)}{\varphi(d)} .
$$
以容斥展开 $(l,U_2 u v)=1$，保留 $(l,U_1 T)=1$。可用倍数列的步长与 $U_1 T$ 互素，长度 $O(B)<U_1 T$。又 $(A a u,U_1 T)=1$。如 [417 第 3 节](417-a-marked-prime-in-any-short-product.md) 补全 $l$，Weil 界给 $\lesssim\sqrt{NT}(j,U_1 T)^{1/2}$。步长展开的系数绝对和 $\lesssim1$，按除数求和有 $\sum_{1\le j\le J}(j,U_1 T)^{1/2}\lesssim J$。因而两种混合积相对 $\mathcal D$ 的误差至多
$$
 \lesssim
  \frac{N^2 R^2 P}{\mathcal D}
  \frac{M}{T (B')^2 R^2}\cdot\frac{T B'R}M\sqrt{NR}
 =\frac{P R\sqrt{NR}}M
 \le A^{-.080+o(1)}.                                                \tag{6}
$$
这里按 $T=1,v$ 分别使用上式。指数等于 $.016+1.5\log_A(NR)-1+o(1)$，$\log_A(NR)\le .60253+o(1)$。固定 $a$ 的代价已计入。

## 4. 真乘积

剩余部分交换副本后只算 $U_1>U_2$。必须有 $U_1\equiv U_2\bmod\mathcal L$，此时一个单位类、一个模 $\mathcal L u v$ 的 $m$ 类，正是 [431 第 3 节](431-a-translate-that-removes-the-outer-modulus-from-the-phase.md) 给出的代表。Poisson 的零频等于相应真周期，非零频由 431 式 (7) 给出 (2)，截断同 (5)。在前述输入下，对任何 $K>0$ 一致地有
$$
       \boxed{\mathcal V(z)=2\operatorname{Re}\mathcal E(z)
                           +O_K(\mathcal D L^{-K}).}                \tag{7}
$$
因此只需**单侧**上界。由 Cauchy 先对平均的绝对值平方再取 $z$ 平均也行。给定最终的对数精度，先定 431 式 (3) 的 $H_0=L^{B_1}$（取整），再取 (7) 内的精度。平均中的 $1/H_0$ 不损失，$1/V$ 只花一次对数。

## 5. 零平移可以整体扣去

当 $z=0$ 时，(4) 的内平方只依赖 $\mathcal L$，同一 $\mathcal L$ 至多常数个 $a$。先给内和补上 $p\mid\mathcal L$ 的项，真项用 $\mathcal L p\mid A-mU$ 并保留 $U\equiv b_1\bmod\mathcal L$，中心也按 $\varphi(\mathcal Lp)$。用 $|a_1-a_2|^2\le2|a_1|^2+2|a_2|^2$，补后整平方由 [417 第 2–6 节](417-a-marked-prime-in-any-short-product.md) 在 $q'=\log_A(B'R)$、$f'=\log_A F'$ 的正平方估计控制。取覆盖所有 $\mathcal L$ 的光滑大权即可，适用性见 (1) 和 [416](416-cofactor-divisor-scale-check.md)。这里使用的是 417 的**平方估计**，单引其式 (1) 不够。

补入部分每个 $\mathcal L$ 只有常数个 $p$。单个 $p$ 的真行在同一类中至多命中一个 $U$，因 $mU\equiv A\bmod\mathcal Lp$ 与 $p\nmid A$、$U_1\equiv U_2\bmod\mathcal L$ 还不足以在 $(m,\mathcal L)>1$ 时直接约去 $m$，须另用 $p\nmid m$ 和 $p\mid\mathcal L$。写 $U_1-U_2=\mathcal L b$，则 $p\mid mb$，故 $p\mid b$，但 $|b|\ll F'<p$。按 $|A-mU|$ 的除数合计，费用 $\ll MN L^{O(1)}$。补入中心按第 2 节的绝对上界仅需 $\lesssim\mathcal D/R^2$。故
$$
          \mathcal V(0)\ll_K\mathcal D L^{-K},\qquad
          |\operatorname{Re}\mathcal E(0)|\ll_K\mathcal D L^{-K}.
$$
可将 (2) 末相位换为
$$
             \mathrm e_a(-z j\overline{uv})-1                      \tag{8}
$$
而不改 (3) 的充分性。特别地 $a\mid j$ 全部消失。**余下 $a\nmid j$ 的和仍待估计。** 在按差式解出 $l$ 后，$a$ 是 $c_0-d_0s$ 的因子。对任意 $u,v$ 逐对使用 $|(8)|\le2$ 会丢失在 417 第二次平方之前合并因子标记的理由。

## 6. 复验

[有限复验](check_432.py) 逐一检查 32 组有序端点、724 个中心（含 56 个多单位解）、20,208 个重素数差式。另以有限 Fourier 反演数值核对 24 个平移差，共 67,028 个非零频率，含 13,468 个 (8) 为零的频率，绝对误差阈值 $10^{-6}$。[局部形式化](ShiftedDispersion.lean) 证明 7 条差式、尺度和单侧比较，锁定 Lean 4.36.0 下通过，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。未形式化 (7)，未证明 (3)。
