# 第一盒真两标记均方与 31.16 三素双锁

接 [19:34 的真匹配核](./2026-12-17-3116-matched-kernels.md)，但这不是其中 (269′) 的全库四次长频。沿实际一倍窗在选类之前另取正比较，真实 \(c=X_{\rm tag}Y_{\rm tag}u\) 和两枚右标记保持不变。先把原线性目标归约为真两标记同模均方；全模的同积已付。进一步固定 \(p=Y_{\rm tag}u\)，在每个 \(jW\bmod p\) 的完整正平方中，允许两边模 \(c\) 不同，得到保守相对指数 \(-.0015\)。另在 \(p=X_{\rm tag}Y_{\rm tag}\) 的真实同类上保共同真 \(g\) 权，合 \(u\) 的八矩把第二种投影也压到 \(-.0013\)。两种投影交集恰为全模同余；两种部分模都不同的有号和仍未估，不能称第一盒或冻结引理已闭合。也不移用对端的原真素数六环范数。

真三素另从原全逆频比较按 \(\alpha,\lambda\) 同类重做正量，已付真实外稀疏交；两个模 \(t\) 相位在双锁下精确抵消。余下 \(r\) 与真实两列的有号关联仍开，未声称减少原 \(.006734\) 的全段缺额；不与旧行列式比较相加。

**20:04 分支对齐。** 已对照 [对端交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/023b8df7b15a9147f2719d2edbdfc03ca56d8596)：其原真素数六环用 PSD 精化排除任一有理右分母消失的并集，不支付三个有理分母都存的真六环，也不排任意模零轴。Native J 在真 \(P_0\) 的主乘法模式只属原 \(R=1\) 提升，不支付其双异非主余项；两者与本页部分模均方和三素双锁不重叠。

---

# 真一倍窗在扩 r 之前：两枚标记的同表均方及逆频乘积

仍取 (245′)–(269′) 的真 56。这里**不是**把 (269′) 的全库长频换成两标签；是在通向 (259′) 的路上保留活跃类，另取一次 Cauchy。按这个次序，(150′) 有一条只需控制两枚真标记的均方准则。最后的非同余部分未证。$G\asymp_{\log} F$ 取主倍段，$\lesssim$ 含预定小幂。

## 1. 分岔点、实际 c 和短窗

按 (245′) 记号 $n>d$，$n-d=g\ell$，$d,n$ 是两份真 XY，$u b=z$，$d z-n y=A g$，故
\[
 c=d u,\qquad c b-n y=A g,\qquad
 n\equiv d\bmod g,\quad (\!n,c\!)=(c,A g)=1.                   \tag{276'}
\]
本页 d 是 (150′) 那里的 n，n 是该处扩张的 d；由交换先后，正负号可由共轭调回。$u$ 是原右 D 段真素数，$c$ 的三枚素数分居 X、Y、D 段，因而标记唯一；除数级表示权照旧。$(n,d)=1$ 也由 (245′) 和真筛得到。

固定 (258′) 的共同实模式，代 $b=(ny+A g)/c$。按 (263′) 前的分离，$r=u\bmod g$、$k_u=(u-r)/g$ 等依赖可留在有界外行里，内形为
\[
 \sum_{y\equiv -A g\bar n(c)}\Phi(y/Z)
     \sum_{s\sim R}\overline{\beta_s}(1_{s\mid y}-1/s),
 \qquad Z=C L,\quad C=N R,\quad L=R/H.
\]
此处仍在真支上，$b=0$ 或 $y=0$ 均不可能，$s\mid c$ 仅有 $s=u$ 的减项，量 $\lesssim L/R$。可沿 (263′) 先作整轴 Poisson，或直接沿 (150′) 的整轴帽。提出 $1/H$，对 $c/C,s/R,h/H$ 作实模式分离，取共同光滑整轴帽 $\psi$，可统一至 $|h|\ll_{\log}H$，$\psi(0)$ 不预置为零；实相位的负号可换 $h\mapsto-h$。写
\[
 M_s(c,k)=1_{s\nmid c}\sum_{h\ne0}\psi(h/H)
             {\rm e}_c(A h\overline{s k}),\qquad k=n\bar g\bmod c.
\]
所有 s 都是真右 D 素数且 $s\nmid A$；$M_s$ 只在单位 k 上使用。

这时才对 $c,n,g$ 整个外行作一次 Cauchy。左两份 $\alpha_n,\alpha_d$、真实 u 权及 $n-d=g\ell$ 的外筛都在第一份，有界权平方和 $\lesssim C G B\lesssim C N$。第二份非负平方把 n 依 (150′) 扩到
\[
 \mathcal I_{c,g}=\{n\in\mathbb Z:n\equiv d(g),\ (n,c)=1\},
 \qquad w(n/N)\ge0,
\]
其中 w 在正紧段，盖住实际支；$d,u,c$ 仍真。没有把 $\alpha_n$ 直接从原有号项中拿掉。这条路线不先作 (256′) 的按 $\mu$ 最大值，也不取 (261′) 所有 r。故 (269′) 中的 $c$ 可与 $Ag$ 不互素，这里则原来就有 $(c,A g)=1$。需要
\[
 \mathcal S_*=\sum_{c,g}\sum_{n\in\mathcal I_{c,g}}w(n/N)
       \left|\sum_s \beta'_s M_s(c,n\bar g)\right|^2
          \ \lesssim C N R^2 A^{-\epsilon}.                        \tag{277'}
\]
确实 $H^{-1}\sqrt{C N}\sqrt{C N R^2}=C N L=N Z$，即 (245′) 的原预算。各共同模式的实变量费用至多小幂。若直接从 (150′) 起，则没有前面的 $1/H$，目标是 $C^2$。

每 c 的 k 在所有 g、n 上不重。因为 $(n,g)=1$ 由 $n\equiv d(g)$ 和真 d 的素因子都大于 g 得到；若 $n\bar g\equiv n'\bar g'(c)$，则 $|n g'-n'g|\lesssim NG<c$，既约即给 $n=n',g=g'$。每个 g 的 k 是一个中心位移加上 $\lesssim N/G\asymp_{\log} B$ 长的整数窗，再限单位；合 g 有 $\lesssim N$ 个位置。不同 c 不要求同一位移。

## 2. 同表两标记，不在四次中重新选位置

置
\[
 K_c(s,t)=\sum_g\sum_{n\in\mathcal I_{c,g}}w(n/N)
                      M_s(c,n\bar g)\overline{M_t(c,n\bar g)} .
\]
按 (151′) 或 (263′) 前后同 s 的整轴 Poisson，在每个单位 k 上 $\sum_s|M_s(c,k)|^2\lesssim R H$。因此 (277′) 的 $s=t$ 部分 $\lesssim C N R H$。其余用 Hilbert–Schmidt：
\[
 \left|\sum_{c,s\ne t}\beta'_s\overline{\beta'_t}K_c(s,t)\right|^2
       \lesssim C R^2\sum_{c,s\ne t}|K_c(s,t)|^2 .
\]
所以一条充分条件是
\[
             \sum_{c,s\ne t}|K_c(s,t)|^2
                     \ \lesssim C R^2 N^2 A^{-\epsilon}.           \tag{278'}
\]
$N^2$ 是以 $C R^2$ 为标尺的**每 $(c,s,t)$ 均方**，不是真总预算。乘开后左右是两个实际行位置，但共用完全相同的 $s,t$，并不含四枚互异的素数。相同行（等价于相同 k）在 (278′) 只付
\[
 \lesssim C N (R H)^2,\qquad
       H^2/N\le A^{-.064580+o(1)} .
\]
若改为按每 g 的列先分开，单 g 行长 $N/G$，相同行的比为 $G H^2/N\le A^{-.016820+o(1)}$。两项都只是相应上界中行重复的支付，不说明异行均方达到同阶。

## 3. 同一支上的逆频形式

为继续估计也可不要求整个 (278′)，在它之前先从 (277′) 真实线性式按 (200′)、(203′)–(210′) 支付 $u\mid W$、$(j,c)>1$、$(W,c)>1$ 的投影。**这是原和里的支付，不是说这些投影在 (278′) 的范数内已经付清。** 以下保所有单位 j，包括短段；也可照 (205′) 切掉短段。

令 $q=s t,\ W=h t-h's,\ D=G R,\ V=R H$，以及
\[
 a_{st}(W)=\sum_{ht-h's=W,\ h h'\ne0}\psi(h/H)\overline{\psi(h'/H)},
\quad
 b_{u,c}(j)=\sum_{g\sim G}\frac1g
         \widehat w(jN/(gc))\,{\rm e}_g(j\bar u).
\]
和式中 $s,t\nmid c$，两枚不同；$0<|W|\lesssim V$，由 $h,h'$ 真短窗，固定 W 后至多一对。$|j|\lesssim D$。记 $\operatorname{Kl}_c(a)=c^{-1/2}S(1,a;c)$，定义
\[
 \mathcal U_c(s,t)=
   \sum_{\substack{j,W\\(jW,c)=1}} b_{u,c}(j)a_{st}(W)
                          \operatorname{Kl}_c(A j W\bar q).
\]
对 n 的模 $g$ 类作 Poisson 正是 (202′)：$k=d\bar g+\ell$，$n=d+g\ell$，移位给 $\mathrm e_g(j\bar u)$。单位 j 使 $S(j,AW\bar q;c)=\sqrt c\,\operatorname{Kl}_c(AjW\bar q)$。故 (277′) 在上述线性支付之后的每对核为 $N\mathcal U_c(s,t)/\sqrt c$。用同一个 Hilbert–Schmidt 即只需
\[
 \boxed{\quad
       \sum_{c,s\ne t}|\mathcal U_c(s,t)|^2
                \lesssim C^2 R^2 A^{-\epsilon}.\quad}              \tag{279'}
\]
这里 j 是 (202′) 的频率，不是 (269′) 的频率。不能先把 (275′) 的短带从 (279′) 扣走。

按 (204′) 有 $\sum_j |b_{u,c}(j)|^2\lesssim R$，而 $\sum_W|a_{st}(W)|^2\lesssim H^2$。在 (279′) 每位置的平方展开中，
\[
                       j W\equiv j' W'\pmod c                      \tag{280'}
\]
的全部费用 $\lesssim(1+D V/C)R H^2$。确实，把非零整数 $m=jW$ 合并，除数重数给总二范数平方 $\lesssim R H^2$，每模 c 类有 $\lesssim1+D V/C$ 个 m，再用单位平方自由 Weil 界 $|\operatorname{Kl}_c(A m\bar q)|\lesssim1$。对 (279′) 的相对指数至多
\[
     2(.172660)-.409900+
        (.047760+.200060+.172660-.409900)_+
                       =-.054000 .
\]
这个投影只用真实两标签表的乘积。非同余对的有号合计仍需证明 (279′) 的单侧界。按框端 $D V/C\lesssim A^{.01058+o(1)}$，而 (279′) 容许相对 $C R^2\cdot R H^2$ 至多 $N/H^2$ 再省定幂。若把每个 u 先孤立后要求在所有长度 $D V$ 系数上有这一级别的大筛，则 u 固定仅余 $\lesssim N$ 个模数，且实际 $b_{u,c}$ 随 u 变化；本稿没有这种全系数算子界。

---

# 两标记同模均方：留 Yu 同类、跨 X 标签的真非同余轴

接 (276′)–(280′)，$c=d u,\ d=X_{\rm tag}Y_{\rm tag}$，三枚不同真素数，仍只看 $s,t\sim R$ 真素数、互异且均不整除 c。把 X 槽的素数记为 $\xi\sim X$，置
\[
      p=c/\xi=Y_{\rm tag}u\asymp P=Y R,\quad
      q=st,\quad D=G R,\quad V=R H,\quad L=R/H .
\]
$D$ 在本稿只指 j 长度。$C=N R,\ N=XY,\ G\asymp_{\log}F$。本页给的是**同一 (279′) 内**的一个正投影估计，不从平方展开后的有号子和去掉单枚 Kloosterman 因子。仍用 (204′) 的共同 g 窗，$\lesssim$ 允许任意小的固定幂。除已列输入，只需素数模 Weil 界、加性大筛及初等格计数。

## 1. 目标与 CRT 顺序

$m=jW$，保留 $(m,c)=1$。固定真 c，定义
\[
 \mathcal P_c=
   \sum_{s\ne t}\sum_{\lambda(p)}^*
   \left|
     \sum_{\substack{j,W:\ jW\equiv\lambda(p)\\(jW,c)=1}}
       b_{u,c}(j)a_{st}(W)\operatorname{Kl}_c(AjW\bar q)
   \right|^2 .
\]
这里 $(s t,c)=1$；外端原 s,t 位置及任意共同有界权可在这份正量内删去或保留。将证
\[
                 \mathcal P_c\lesssim R^2 C A^{-.001735}.           \tag{281'}
\]
故此式合 c 后，在 (279′) 展开中 $m\equiv m'(p)$ 且 $m\not\equiv m'(c)$ 的有号贡献亦受同界：先用 (281′)，再减 (280′) 的**全模**同类平方。此减项本身非负且相对至多 $A^{-.054}$。本稿不对 (277′) 原线性式按 m 切出一个非同余子和。

CRT 给
\[
 \operatorname{Kl}_c(A m\bar q)
   =\operatorname{Kl}_p(A\lambda\overline{\xi^2 q})\,
       \operatorname{Kl}_{\xi}(A m\overline{p^2 q}).
\]
因为 p 上的因子在整个 $\lambda$ 类中相同，先取该类的模平方，再用 Weil 把此因子以常数上界替代。现在余下的 $\xi$ 因子仍然同时依赖 $m$ 和 $s t\bmod \xi$；后面始终保留 $(m,\xi)=1$。记 $a=A\overline{p^2}\bmod\xi$。固定 c 省略下标，写 $b_j=b_{u,c}(j)$；(204′) 给
\[
      |b_j|\lesssim1,\quad \sum_j|b_j|^2\lesssim R,\quad
      |j|\lesssim D .
\]
注意 $b_j$ 在当前 c 下不随 s,t 改变。真实 n 的两份进程是同一 (277′) 矩阵两行，不另外修改 g。

## 2. 在各 $\lambda$ 类内作 W 的平移变换

将 $\psi$ 截在 $|h|\lesssim H$ 的共同光滑大帽，可取任意足够小幂伸缩、损失最后统一吸收；负频和跨零的整帽都要保留。若沿 Gevrey 模式则伸缩只需对数。先在 $a_{st}(W)$ 内补 $h=0$ 或 $h'=0$。两者同零不必补，因 $W\ne0$。每一轴的 W 分别为 $-s h'$ 或 $t h$，于是同 p 类强制两个 $j h'$（或两个 $j h$）整数相等，因 $D H\ll P$ 有固定幂余量。按除数重数和 Weil，轴上各自的 $\lambda$ 平方和对每 s,t 至多 $\lesssim R H$。这项是按正量三角支付的，非单删一份交叉。

在补两轴后的系数中取 $h\equiv W\bar t(s)$，$h'=(h t-W)/s$。用负号 Fourier 变换，Poisson 得
\[
 \begin{split}
 a^+_{st}(W)
 &=\frac Hs\sum_{\ell\in\mathbb Z}{\rm e}_s(\ell W\bar t)
        \int_{\mathbb R}\psi(v)
              \overline{\psi((t/s)v-W/(Hs))}
                           {\rm e}(-\ell H v/s)\,dv .             \tag{282'}
 \end{split}
\]
因此 $|W|\lesssim V,\ |\ell|\lesssim L$。$\ell$ 这里是新整频，非 (276′) 的外标签。对 $s/R,t/R,W/V,\ell/L$ 的共同实模式分离，在**整个** $(s,t,\lambda)$ 二范数用三角，费用至多小幂。每一项变为 $L^{-1}$ 乘 $\sum_\ell \omega_\ell {\rm e}_s(\ell W\bar t)$，另乘有界的 W 权及 s,t 外权。W 权可与 $b_j$ 一起放入系数，但不允许它随 s,t 换表；$\ell$ 的有界权同理。这样得到的有界 s,t 权可在正量中扩大到所有相应互异素数的完整 s,t 段，必要时仅保 $(st,c)=1$。下文保 $\ell,\ell'$ 两个不同的求和标签，不先按 $\ell$ 逐个三角。

$\ell=0$ 用独立正平方。此时 s,t 仅在 $\xi$ 模的 $st$ 中出现，任意单位类 $a\overline{st}$ 计重至多 $\lesssim R^2/\xi$，因 $R\gg X$，固定 s 后直接扩 t 为整数。用
\[
  \sum_{\nu(\xi)}^*\left|\sum_{\kappa(\xi)}^* z_\kappa
                   \operatorname{Kl}_\xi(\nu\kappa)\right|^2
                      \le \xi\sum_\kappa |z_\kappa|^2               \tag{283'}
\]
即得 $\ell=0$ 对 (281′) 的费用 $\lesssim R^2 L^{-2}(1+D V/C)R V$。事实上 $\lambda$ 固定，再固定 $m\bmod\xi$ 就是固定 $m\bmod c$，按 (280′) 的非零整数乘积重数计，此处 W 用整个 V 段。因 $V=L H^2$，这比 (280′) 还省一个 L。(283′) 可直接将 $\nu$ 先补所有类，再开 Kloosterman 和
$\xi^{-1/2}\sum_{x\ne0}{\rm e}_\xi(x+\nu\kappa/x)$；对 $\nu$ 正交后换元 $r=\kappa/x$，再用一次 Parseval。即使写成全类变换，输入 $\kappa=0$ 始终置零。

## 3. 非零两频、两次完整正交与 Farey 间距

保留 $\ell,\ell'\ne0$。展开每个 $\lambda$ 正平方，记
\[
           \Delta=\ell W-\ell'W',\qquad
             \kappa=jW\bmod\xi,\quad \kappa'=j'W'\bmod\xi,
             \qquad jW\equiv j'W'\pmod p .
\]
有 $|\Delta|\lesssim L V=R^2$。$\Delta=0$ 时，
$j\ell'\equiv j'\ell(p)$，因 $W,W'$ 在 p 上均为单位；$D L\ll P$ 给整数等式，故 $jW=j'W'$。即使用每对 $j,W,j',W'$ 都付 $\lesssim L^2$ 个 $\ell,\ell'$，也只需 $\lesssim R^2 R V$，因 $L^{-2}$ 抵消这两频，整数相等用除数界和 Cauchy。$R V/C=V/N\lesssim A^{-.03718+o(1)}$。

对 $\Delta\ne0$，所需 s,t 和记为
\[
 \mathcal A_\Delta(\kappa,\kappa')=
 \sum_{s\ne t}\gamma_{s,t}{\rm e}_s(\Delta\bar t)
     \operatorname{Kl}_\xi(a\kappa\overline{st})\,
     \overline{\operatorname{Kl}_\xi(a\kappa'\overline{st})}.
\]
$\gamma_{s,t}$ 可为模长至多一的共同外权，独立于 $\Delta,\kappa,\kappa'$。断言
\[
 \sum_{|\Delta|\lesssim R^2}\sum_{\kappa,\kappa'(\xi)}^*
                 |\mathcal A_\Delta(\kappa,\kappa')|^2
                              \lesssim \xi^2 R^4 .                 \tag{284'}
\]
固定 $\Delta$，按 $\nu=a\overline{st}\bmod\xi$ 合 s,t。对 $\kappa,\kappa'$ 两维各用一次 (283′)，等价于把 $\nu$ 的对角系数矩阵左右各乘 Kloosterman 矩阵，Hilbert–Schmidt 范数平方至多乘 $\xi^2$。剩下
$\sum_\nu|\sum_{a\overline{st}=\nu}\gamma_{s,t}{\rm e}(\Delta\bar t/s)|^2$。
每个 $\nu$ 内各既约分数 $\bar t/s$ 不同值的间距 $\gtrsim R^{-2}$，同值重数至多对数伸缩，因 s 唯一、t 固定模 s 的一类。对 $\Delta$ 作普通加性大筛再合 $\nu$，给 (284′)。未让 $a\overline{st}$ 与 $\bar t/s$ 独立。

## 4. 同 p 类的计重

记 $\mathscr T$ 为所有非零 $\Delta$ 的六元组 $j,j',W,W',\ell,\ell'$，带上面的单位门和同 p 类。两条界为
\[
 \begin{split}
  \sum_{\mathscr T}|b_j b_{j'}|^2
      &\lesssim L^2 V^2 R^2/P,\\
 \max_{\Delta\ne0,\kappa,\kappa'}
   \#\{\mathscr T\text{ 落在此三元组}\}
      &\lesssim L D(1+D V/C).                                      \tag{285'}
 \end{split}
\]

第一条固定 $j,j'$。$jW\equiv j'W'(p)$ 是指数 p 的二维整数格，$j,j'$ 都在 p 可逆。$|W|,|W'|\lesssim V$ 内若有两独立向量，格点数 $\lesssim V^2/P$（取含原框的固定对称方框，按逐次极小值计）；否则全在 $(j',j)$ 方向，因为这个向量也在扩大后的框内，$D\ll V$。后者点数 $\lesssim 1+V(j,j')/\max(|j|,|j'|)$，括号中为最大公因子。对每个非零 j，
$\sum_{0<|j'|\lesssim D}(j,j')/\max(|j|,|j'|)\lesssim1$，按 j 的各除数及调和级数即可。因此合 $|b_j b_{j'}|^2$，两方向项花 $\lesssim V^2 R^2/P$，另一项至多 $\lesssim R^2+V R$，由 $V^2>P,\ V R>P$ 吸收。乘回 $\lesssim L^2$ 得第一条。

第二条令 $k=(jW-j'W')/p$，则 $k\equiv(\kappa-\kappa')\bar p(\xi)$，故 $|k|\lesssim D V/P$ 的选项至多 $\lesssim1+D V/C$，**包括 k 为零**。再定非零 $j',\ell'$。从
\[
           (j\ell'-j'\ell)\,W=k p\ell'-j'\Delta
\]
恢复 W 于除数种选择中。右端非零，因为否则 $p\mid\Delta$，而 $0<|\Delta|\lesssim R^2\ll P$。对每个 W，$\ell W\equiv\Delta(\ell')$ 给 $\lesssim 1+L(W,\ell')/|\ell'|$ 种 $\ell$。有解时 $(W,\ell')\mid\Delta$，所以即使 W 随 $\ell'$ 改变，对非零 $|\ell'|\lesssim L$ 合计也只付
\[
   \lesssim \sum_{0<|\ell'|\lesssim L}
              (1+L(\Delta,\ell')/|\ell'|)\lesssim L .
\]
最后 $W'$ 由 $\Delta$ 恢复，j 由 k 恢复。这就是必须保留两份非零频而非先付一个 L 的地方。

## 5. 归一

非零两频且 $\Delta\ne0$ 的部分对 (281′)，用 Cauchy、(285′) 和 (284′)，除以 $C R^2$ 后至多
\[
 \frac1{L^2 C R^2}\frac{L V R}{\sqrt P}
          \sqrt{L D(1+D V/C)}\, X R^2
       =\frac{V R X}{C\sqrt{P L}}\sqrt{D(1+D V/C)} .                \tag{286'}
\]
写 $\rho,h,f,x,y$ 为 $R,H,G,X,Y$ 的对数指数。不取 $D V/C$ 时上端至多
$.372720+.200060+.150050-.609715-(.459765+.027155)/2+.247820/2
=-.006435$。取该项时指数
\[
          \rho+2h+f-x/2-2y
      \ \le\ .200060+2(.172660)+.047760-.149950/2-2(.259950)
                =-.001735 .
\]
这是小幂损失前的数值；总软损可取小于 $.0002$，留下 $.0015$。相应短实窗及变换尾亦按此选定。合 §2–3 其余费用，即得 (281′)。

**所余。** 仍只在 (279′) 的两标记均方内：$j W\not\equiv j'W'\pmod{Y_{\rm tag}u}$ 的整体有号贡献待估。没有将这里的估计移用到 (269′) 的长 j、对端的第六迹，或 (277′) 本身的线性频率分拆。

---

# 两真标记 (279′) 的另一同模投影：保 XY，跨真 u，用共同 g 帽的八矩

这里 $X_{\rm tag},Y_{\rm tag}$ 分属 X,Y 槽真素数，$p=d=X_{\rm tag}Y_{\rm tag}\asymp P=N=XY$，$c=p u$，$u\asymp R$ 仍真素数。只在本稿改 p，记 $C=N R,\ D=G R,\ L=R/H,\ V=R H$，$G\asymp_{\log} F$ 为 (279′) 的主倍段，$m=jW$。证明
\[
\begin{split}
 \mathcal P_p&=\sum_{u}\sum_{\substack{s\ne t\\ (st,c)=1}}
       \sum_{\lambda(p)}^*
      \left|\sum_{\substack{jW\equiv\lambda(p)\\(jW,c)=1}}
         b_{u,c}(j) a_{st}(W)\operatorname{Kl}_c(AjW\overline{st})
      \right|^2\\
 &\lesssim R^3 C A^{-.0015925} .                                   \tag{287'}
\end{split}
\]
固定 p，u,s,t 各自仍只在原段里。余量写于软损前，可保留 $.0013$。与 (281′) 的 $Y_{\rm tag}u$ 同类**交集恰是** (280′)：$(p,Y_{\rm tag}u)=Y_{\rm tag}$，两者最小公倍数为 c。故 (287′) 减去 (280′) 给 (279′) 中同 XY 而**不同** $Y_{\rm tag}u$ 的有号项。这不是任意不同 $Y_{\rm tag}u$ 的估计。

## 1. 真 g 帽的三条矩

对每个固定 p，记 $b_u(j)=b_{u,c}(j)$，有
\[
 \sum_j |b_u(j)|^2\lesssim D/G,\qquad
 \sum_j |b_u(j)|^4\lesssim D/G^2,\qquad
 \sum_{u}\sum_j |b_u(j)|^8\lesssim R D/G^4.                          \tag{288'}
\]
均为原 (279′) 的 b；允许外层限制任意 j 子集，包括短块及单位筛。事实上，取这些非负矩时补回**全部整数 j**、整条 $\widehat w$ 帽。互反给
\[
 b_u(j)=\sum_{g\sim G}g^{-1}\widehat w(jN/(g p u))\,
                 {\rm e}(j/(g u))\,{\rm e}_u(-j\bar g).
\]
$g<u$，$\bar g$ 为模 u 逆元；$j/(gu)$ 是 $j/D$ 量级的实变量。在 $2a$ 次矩中，固定 $g_1,\ldots,g_{2a}$，沿 j 用整轴 Poisson，唯一例外是
\[
                 \sum_{i\le a}\bar g_i-\sum_{i>a}\bar g_i=0\bmod u.
\]
确实，留出的实帽在 $j/D$ 尺度为共同快速衰减帽，有界任意固定阶派生范数（允许 (279′) 的对数伸缩或预定足够小幂）。任一非零模 u 频离整轴频至少 $1/u$，故总和 $\ll_J D(1+D/u)^{-J}$，因 $D/u\asymp G$ 有固定幂，J 可取足够大。实相位也在此帽内，未将小 j 截断边缘当作快速衰减。例外每组只取 $O(D)$ 上界再乘 $\prod_i 1/g_i$。

若 $\sum_{i\le a}1/g_i-\sum_{i>a}1/g_i$ 作为有理数为零，则每个出现的素数，其分母中最大幂至少达到两次，否则在该素数进赋值中唯一最小项不能抵消。因此 $\prod g_i$ 每个素因子幂次至少二。这些整数 $\lesssim G^{2a}$ 个数 $\lesssim G^a$（写成平方乘立方），每个整数至多除数级表示。若有理数非零，乘全分母后非零分子 $\ll G^{2a-1}$。对于 $a=1,2$，$G^3\ll R$，该非零分子不被 u 整除；对 $a=4$，每组至多除数级 u 可整除它。故八次例外组总数 $\lesssim R G^4+G^8\lesssim R G^4$，这里真用
\[
      4\log_A G\le 4(.047760)+o(1)=.191040+o(1)
                         <.199815\le\log_A R .
\]
于是 (288′) 全部成立。特别无需假定逐 u 有最优八矩。

## 2. 去 p 局部、两轴和零差

先按 (281′) 同样次序取每个 $\lambda$ 的正平方，再由 CRT 和 Weil 将 $\operatorname{Kl}_p(A\lambda\overline{u^2 st})$ 以上界常数替代；余 $\operatorname{Kl}_u(A m\overline{p^2 st})$ 不动。在各 $\lambda$ 内补 $h=0$、$h'=0$。此时不能用 $DH<P$，但对每 s,t，每一轴的平方和
\[
                       \lesssim (1+D H/P) R H
\]
足够：同 p 类固定非零整数 $jh$ 或 $jh'$ 在 p 的剩余类，依 (288′) 和除数计数。相对 C 的指数至多 $.172660-.409900+(.247820+.172660-.409900)_+<0$。两轴交点为 $m=0$，本来不在单位支。沿 (282′) 等式和其后的实模式联合分离，仍保 $\ell,\ell'$，各取出 $1/L$。$\ell=0$ 自己的正平方，使用 (283′) 模 u 及 $a\overline{st}$ 的重数 $\lesssim R^2/u$（固定 s，t 扩整数），依原证每 u 至多
$\lesssim R^2 L^{-2}(1+D V/C)R V$。

余下 $\ell,\ell'\ne0$，置
\[
 \Delta=\ell W-\ell'W',\quad k=(jW-j'W')/p,\quad
 m=jW,\quad m'=j'W',\quad
 \kappa=m\bmod u,\quad \kappa'=m'\bmod u .
\]
因 $DL\ll P$，$\Delta=0$ 仍强制 $m=m'$，即 $k=0$。整个 $k=0$（包括 $\Delta\ne0$）在当前去 p 局部、补两轴且两频非零的平方展开中，以每 u 的 $\lesssim R^2 R V$ 支付，用整数乘积重数及 $\lesssim L^2$ 个 $\ell,\ell'$ 抵消前面 $L^{-2}$。这是**去局部后**的整数同积项，和 (287′) 之后在真实原式减去的**全 c 同余**不是同一笔。以下 $k,\Delta\ne0$。

## 3. 两张表示表，固定 k 后给 u 的除数约束

按 (284′) 对每 u 用 $\mathcal A_{u,\Delta}(\kappa,\kappa')$，真实两枚素数 s,t 的表可依 u；对给定 u，它不得依赖 $\Delta,\kappa,\kappa'$。故
\[
              \sum_{u,\Delta,\kappa,\kappa'}
                  |\mathcal A_{u,\Delta}(\kappa,\kappa')|^2
                     \lesssim R^7 .
\]
记 $T=(j,j',W,W',\ell,\ell')$ 是给定 $k,\Delta$ 的表示，带上述单位门，$|j|,|j'|\lesssim D,\ |W|,|W'|\lesssim V,\ 0<|\ell|,|\ell'|\lesssim L$。用 Cauchy 还只须估计
\[
 \mathcal E=\sum_{u,\Delta,\kappa,\kappa'}
       \left(\sum_{T\to\Delta,\kappa,\kappa'}|b_u(j)b_u(j')|\right)^2.
\]
其预算为 $L^4 C^2/R$，因为 $L^{-2}\sqrt{R^7\mathcal E}$ 要与 $R^3 C$ 比较。固定 $\kappa,\kappa'$ 时，$k\equiv(\kappa-\kappa')\bar p\bmod u$，先以 Cauchy 逐 k 切分，损失
$T_* = 1+D V/C$。余两份表示 $T,\widetilde T$ 满足
\[
          k=\widetilde k,\qquad\Delta=\widetilde\Delta,\qquad
                       u\mid m-\widetilde m.                        \tag{289'}
\]
最后一条和第一条自动给 $u\mid m'-\widetilde m'$。

若 $m=\widetilde m$，每张 T 只有 $\lesssim L$ 张对应 $\widetilde T$，因另一份 $m'$ 也固定，整数乘积只除数级分解，定 $\widetilde\ell$ 后 $\widetilde\ell'$ 就确定。由对称及 (285′) 首行，给 $\mathcal E$ 的此项
\[
                     \lesssim T_*\,R L^3 V^2 R^2/P .                 \tag{290'}
\]

若 $m\ne\widetilde m$，定义 $\mathcal B$ 为 (289′) 的全部三元组 $(u,T,\widetilde T)$。先记两个**不含权的**计数。

1. 一份 T 若固定 $j,j'$，则 $\lesssim L^2 V^2/P$ 种。此处 $k\ne0$，即 $(W,W')$ 不是 $(j',j)$ 的倍向量；二者同在指数 p 的格内，且 $D\ll V$，所以只需 (285′) 的二维项。
2. 固定 T 后，若再固定 $\widetilde j'$，则 $\widetilde T$ 至多 $\lesssim L$ 种。正是 (285′) 次行的定 k 证明：
\[
 (\widetilde j\widetilde\ell'-\widetilde j'\widetilde\ell)\,\widetilde W
       = k p\widetilde\ell'-\widetilde j'\Delta\ne0;
\]
因 $0<|\Delta|\lesssim R^2\ll P$ 且 $\widetilde j'$ 是 p 单位。合 $\widetilde\ell'$ 时用 $(\widetilde W,\widetilde\ell')\mid\Delta$。若固定 $\widetilde j$ 而非 $\widetilde j'$，交换左右两列即可。

对每对不同 m 的表，u 只有除数级可能；在这个计数里可先丢 u 单位门，仍留 p 单位门。因此
\[
                    \#\mathcal B\lesssim L^3 V^2 D^3/P .           \tag{291'}
\]
另一方面**先定 u**，四枚 $j,j',\widetilde j,\widetilde j'$ 中任选三枚给定，剩余表示连同第四枚共 $\lesssim L^3 V^2/P$ 种。因为总有一份表给定两枚，另一份给定一枚，适用上两条。记这四枚为 $j_i$，由 (288′) 可得
\[
 \begin{split}
 \sum_{\mathcal B}\prod_{i=1}^4|b_u(j_i)|^4
 &\lesssim \frac{L^3 V^2}{P}
        \sum_u\Big(\sum_j|b_u(j)|^8\Big)
                    \Big(\sum_j|b_u(j)|^4\Big)^2\\
 &\lesssim\frac{L^3 V^2 D^3}{P}\frac{R}{G^8}.
 \end{split}
\]
首行只用了两枚的乘积 $x^4 y^4\le(x^8+y^8)/2$，所以任取三枚权即可，**未**在 u 已由除数选定时对某个仍固定的 j 作独立平均。再以 (291′) 用 Hölder，得到不同 m 对 $\mathcal E$ 的总费用
\[
               \lesssim T_*\,\frac{L^3 V^2 D^3}{P}
                                             (R/G^8)^{1/4}.        \tag{292'}
\]

## 4. 同一均方的归一

把 (290′)、(292′) 除以 $L^4 C^2/R$，依次得
\[
        T_*\,R^3 H^3/N^3,\qquad
        T_*\,G H^3 R^{13/4}/N^3 .
\]
前项指数至多 $-.100960$，后项至多
\[
 .010580+.047760+3(.172660)+\tfrac{13}{4}(.200060)-3(.409900)
                  =-.003185 .
\]
在 (287′) 取一次平方根，即 $-.0015925$，大于所列其余误差项；选总软损小于 $.00029$ 可留 $.0013$。合 p 后，(279′) 的同 XY 投影得证。与 (281′) 联用只支付两张同余投影的并，仍需控制在 $XY$ 和 $Y_{\rm tag}u$ 两层**同时不同**的有号贡献，且没有给 (269′) 的长频任何额外预算。

---

# 31.16 真三素：把两行锁在同一射影坐标与同一约分频率，消掉 t 上的相位

沿《全逆频匹配平方的八枚素标记复用》（八标记稿）。这是从其 (3) 出发的**另一正比较**，不是在《行列式 h、非单位 h 和全部缺轴》上转用旧的坏 h 估计。新比较先付 t 倍的 Cauchy，故恰需在 t 整除行列式的段上重新取省。以下给出相应双锁与剩余目标，未得全段净负幂。$\lesssim$ 允许预定任意小幂，所有真窗、标记和实模式沿原稿。

## 1. 真表和双锁

写 $N,P,F=N/P,S,C=NS,H$ 如八标记稿，记 $D=SH,\ K=NP/S$；$u\sim N$ 真素数，$t\sim S$ 两枚不同真素数之积，每枚均在 $[T_-,T_+]=[A^{.166050},A^{.167492}]$ 至伸缩，$(ut,A)=1$。$c=ut$，$w_\ell=w(\ell/P)$ 是同一正紧支光滑权，$0<\ell<u$。写
\[
 i=(s_1,k_1,s_2,k_2),\quad b_i=s_1s_2,\quad n_i=k_1s_2-k_2s_1,
 \quad z_i=n_i/b_i,\quad B_i=b_{s_1,k_1}\overline{b_{s_2,k_2}}.
\]
$s_1,s_2$ 各为有序的两枚不同真素数积，每个 $0<|k_j|\lesssim H,(k_j,s_j)=1$；先取 $(s_1,s_2)=1$，故 $(n_i,b_i)=1$，$0<|n_i|\lesssim D$，保 $(b_i,c)=1$。模内有理数均按分母取逆。令 $V_c(x)=\sum_i B_i e_c(z_i x)$，$e_m(a)=\exp(2\pi i a/m)$。本节开始先**不要求** $(n_i,c)=1$。两份 $k$ 共用原来整条光滑帽，作与八标记稿 §1 一致的光滑截尾 $|k|\le H A^\xi$ 后，均只去零频和与各自 $s_j$ 不互素的频率。$\xi>0$ 预先取得充分小。八标记稿 (7)–(9) 与 (5) 给
\[
 \mathcal Q(U)\le 2\mathcal Q(V)+O_\epsilon(A^\epsilon\mathcal Q_0/F),
 \qquad \mathcal Q_0=NF C^3D^2 .
\]
此前在原 $\mathcal R$ 里去掉 $(k_j,s_j)>1$ 的六次量仍单列。

用八标记稿 (4) 的物理正平方：
\[
 \mathcal Q(V)=\sum_t\frac{C^2}{P^2 t}
       \sum_{v(t)}\left|
       \sum_{u,\ell:\ (uv-\ell,t)=1} w_\ell\,
           V_c(A\overline{uv-\ell})\right|^2.                       \tag{1}
\]
先去 $(\ell,t)>1$ 的行。对每个 u 至多 $\lesssim P/T_-$ 个这样的 $\ell$，故相对八标记稿 (5) 的 Cauchy 少 $1/T_-$；仍有同一全点二范数上界，按平方三角付该项 $\lesssim\mathcal Q_0/T_-$。余下 $\alpha=\ell/u\bmod t$ 为单位。固定 $t,\alpha$，记
\[
 \mathcal L(t,\alpha)=\{(u,\ell):\ell/u\equiv\alpha(t),\ w_\ell\ne0\},
\quad
 E_{u,\ell,t}(\lambda)=
 \sum_{i:\ z_i\equiv \lambda u^2(t)}B_i e_u(-A z_i/(t\ell)).
\]
$\mathcal L$ 始终保 u 的全部真门；先允许 $\lambda$ 取全模。对每个 v 在 $\alpha$ 上取 Cauchy，费用至多 t。固定 $\alpha$ 后，$A/(v-\alpha)$ 恰在模 t 单位上跑一遍，非单位处补全模方，再作 Parseval。确实 (1) 中的 t 分量为 $e_t(A z_i/(u^2(v-\alpha)))$。于是
\[
 \mathcal B=\sum_{t,\alpha}^{*}\sum_{\lambda(t)}
       \left|\sum_{(u,\ell)\in\mathcal L(t,\alpha)}w_\ell
                       E_{u,\ell,t}(\lambda)\right|^2,\qquad
 \frac{\mathcal Q(U)}{\mathcal Q_0}
 \lesssim F^{-1}+T_-^{-1}+
             \frac{\mathcal B}{N^3P D^2}.                            \tag{2}
\]
星号仅约定 $\alpha$ 为单位。后项的系数来自 $C^2 t/P^2$ 除以 $\mathcal Q_0$。这一步将**完全同 $\alpha$** 的行留下；不能把原平方中 $t\mid h$ 的小度再充作新节省。

## 2. 整表与非单位投影的二范数

有
\[
 \#\mathcal L(t,\alpha)\lesssim K,\quad
 \sum_{t,\alpha}^{*}\sum_{\mathcal L,\lambda}
            |E_{u,\ell,t}(\lambda)|^2\lesssim C^2 D^2/S,\qquad
          K C^2/S=N^3 P .                                          \tag{3}
\]
第一式因 $\ell/u$ 既约，不同真行分数在长 $O(P/N)$ 范围内相距 $\gg t/N^2$。同一个整数 u 若有等价标签，始终只计其除数重数。第二式中，对每个 $u,t,\ell$，
\[
 \sum_{\lambda(t)}|E_{u,\ell,t}(\lambda)|^2
   =\frac1t\sum_{\substack{x(ut)\\x\equiv -A/\ell\ (u)}} |V_c(x)|^2.
                                                                    \tag{4}
\]
因为 $x_t/u$ 及 $u x_t$ 都跑全模，u 部分固定。每个 $x$ 读回 $\ell$ 至多一次。这批 x 连**非单位**在内至多 $\lesssim C^2/F$ 个。单位点按八标记稿 (2) 和逐点的内部复用界 $D$。以下补非单位点。

若 $D'=(x,t)>1,\ D'\asymp L$，写 $c_1=c/D',\ \xi=x/D'$，则 $(\xi,c_1)=1,\ D'\ell\xi\equiv-A(u)$。给定 $c_1,\xi$，u 由除数恢复，$D'\ell$ 在固定模 u 类中，故至多 $\lesssim1+LP/N\lesssim L/F$ 个表示（再按除数读回）。此时 $T(c,x)$ 等于模 $c_1$ 的同表 $T^0(c_1,\xi)$ 再去掉 $s$ 含 $D'$ 素因子的部分。$c_1\gtrsim N>H$，八标记稿 (7) 的整数换轴给 $|T^0|\lesssim S$，每枚去项 $\lesssim H$。同一证明还给所有这类 x 上 $|V_c(x)-|T(c,x)|^2|\lesssim D$。用 #573 (1) 的 $m=1$ 在 $c_1$ 的单位点上，连同 $SH\lesssim N^2$，有
\[
 \sum_{x:\,(x,t)\asymp L,\ (x,t)>1}|T(c,x)|^4
 \lesssim S^2\frac L F (C/L)^2 D+\frac{C^2}{F} H^4
 \lesssim C^2D^2\left(\frac{S}{F L H}+\frac1F\frac{H^2}{S^2}\right).
                                                                    \tag{5}
\]
左侧包括全部实际 t,u,$\ell$ 的计重。这里没把 $u\mid x$ 加进来。由 (4)–(5) 得 (3)。

可将 $\lambda$ 限单位，费用另计。取 $V^{\rm bad}$ 表示 $t$ 与 $n_i$ 有公因子的部分。在单位 x 上，差能量稿 (2) 用 $d\mid t$ 的容斥给二范数平方 $\lesssim C^2D^2(T_-^{-1}+D/N^2)$。下述做法避免把这个单位点结论直接套到 (4) 的非单位点：回到 (1) **先**对 $V^{\rm bad}$ 用八标记稿 (5)，在 (2) 的正比较之前付掉。故在 (2) 右边另加 $T_-^{-1}+D/N^2$，此后 $\mathcal B$ 只取 $\lambda$ 单位；(3) 为完整 $\lambda$ 的界，所以仍适用。另若要剥去 $u\mid n_i$，也只能先在 (1) 做，本稿不作此步。

## 3. 在新的平方中重做稀疏交

将 (2) 的单位 $\lambda$ 平方乘开，左右行分别 $(u,\ell),(u',\ell')$。若 u 相等，必 $\ell=\ell'$，(3) 付相对 $1/K$。其余真行有
\[
    u\ell'-u'\ell=t m,\qquad 0<|m|\lesssim K,\qquad
    \frac{z_i}{\ell^2}\equiv \frac{z_{i'}}{\ell'^2}\pmod t.         \tag{6}
\]
第二个同余是 $\lambda$ 相等和 $\alpha$ 相等的合取在已有第一式下的等价表达式。固定 $t,u,\ell,m$ 由 $u'\equiv-tm/\ell\bmod u$ 读回 $O(1)$ 个 $u'$，再读 $\ell'$。反向成立。于是任一事件
\[
     |m|\le K A^{-.008},\qquad (m,t)>1,\qquad
                     (\ell,\ell')>A^{.008}
\]
的两向度均 $\lesssim K A^{-.008}$。最后一项用 $(\ell,\ell')\mid m$ 及固定 $\ell$ 的大除数（因为 $(\ell,t)=1$）；$K>T_+$ 有固定余量，亦可用非零 m 的整倍数直接计。由 (3) 和 Cauchy，整个并集相对 $N^3 P D^2$ 至多 $\lesssim A^{-.008}$。这并未单独约分 $m$ 上的两个真标签。

还可在余下配对上扣掉以下任一事件的并集：
\[
                  (b_i b_{i'},\ell\ell' m)>1
                 \quad\text{或}\quad (b_i,b_{i'})>1.               \tag{7}
\]
这些不是逐标记取绝对值。说明其正性账。每个固定行对，$\ell\ell'm$ 的真素标记候选数 $\lesssim1$。若一侧的一个或多个位置被固定为其中的值，在这条边上给定这些值后仍保留 $\lambda$ 上整表；对每个 x 有固定位置的子表模长 $\lesssim D$，因为一因子固定非空位置时由 (7) 的换轴（此处指八标记稿）至多 H，另一因子至多 S，内部互异限制可直接在绝对和上保留。故固定任一位置的表在这条边上的 $\lambda$ 平方和 $\lesssim D^2$，由 (4)；另一表若也有同种固定位置可同样估，否则用 (3)。总行数 $\lesssim C P$，每行至多 $\lesssim K$ 条边，$C P D^2\lesssim(C^2D^2/S)/F$。因此该类交按 Cauchy 相对至多 $1/\sqrt F$。

若还要求跨两侧某些位置相同，每个非空匹配按公共标记向量作直和。不相容的交为空。无边上固定位置的一侧，由八标记稿 (9)，在 (4) 含非单位 x 时也有
\[
       \sum_{\mathbf p}|V_{I,\mathbf p}(c,x)|^2
                 \lesssim D |T(c,x)|^2+D^2 .
\]
(5)、全单位四矩和总点数给 $\sum|T|^2\lesssim C^2D/\sqrt F$，故此直和版 (3) 多省 $1/\sqrt F$。有边上固定位置的一侧，全部再细分的分组绝对和之和仍至多 D，故平方和仍至多 $D^2$。各交两端用同一公共向量，固定位置与之冲突的组置零；在没有固定位置的一侧仅放大直和的平方，不作单项放大。依上述次序，可先扣纯行事件，再对余边上的 (7) 作有限容斥，其总相对费用 $\lesssim F^{-1/2}$。这说明当前**新平方**中只需八枚全异，不借用旧平方的有号减项。

## 4. 两份 t 相位的精确抵消

记 $\mathfrak D$ 为以下有号和：按 (2) 乘开并以原实窗 $w_\ell w_{\ell'}$ 和 $B_i\overline{B_{i'}}$ 合计，取 (6)、$(\lambda,t)=1$、$(t,\ell\ell')=1$ 和上节各删限的补集。每个允许行、标签保留一次；$\alpha,\lambda$ 由它们唯一恢复。有限因子由互反和 CRT 精确写为
\[
\begin{split}
 & e_u(-A z_i/(t\ell))e_{u'}(A z_{i'}/(t\ell'))\\
 ={}& e\!\left(\frac{A z_{i'}}{u' t\ell'}-\frac{A z_i}{u t\ell}\right)
 e_{b_i}(A n_i/(u t\ell))e_{b_{i'}}(-A n_{i'}/(u't\ell'))\\
 &\quad{}\times e_\ell(A z_i/(t u))e_{\ell'}(-A z_{i'}/(t u')) .    \tag{8}
\end{split}
\]
对应的模 t 乘积为 1，因为 $z_i/(u\ell)=\lambda/\alpha=z_{i'}/(u'\ell')$。本式实相位中的 $z_i$ 是普通有理数；$AH/(NP S^2)\asymp_{\log}1$，无需丢帽。这里 $(b_i,t\ell)=(b_{i'},t\ell')=1$ 来自现付的真门；u 与所有右真素数分离，$\ell,\ell'<u,u'$，$u\mid n_i$ 也不影响公式。

固定 $\ell,\ell',t,m$，设 $d=(\ell,\ell')\le A^{.008}$。若有解，全部整数解在一条步长 $(\ell/d,\ell'/d)$ 的直线上；分 d 条子进程
\[
               u=u_0+r\ell,\qquad u'=u'_0+r\ell',\qquad
                             |r|\lesssim F                                      \tag{9}
\]
（基点可在原尺度内选）。保持 u、$u'$ 的真素性及 $(u u',A)=1$。$\alpha,\lambda$ 的**数值**一般随 r 变，但 (6) 及两锁同类在每个允许 r 上完全等价。(8) 末行在每条子进程上常数。若 $d=1$，因 $u\ell'-u'\ell=tm$，$(m,\ell\ell')=1$，末行更是
\[
                  e_\ell(A z_i\ell'/(t^2m))\,
                  e_{\ell'}(A z_{i'}\ell/(t^2m)).                  \tag{10}
\]
两号都为正。若 $1<d\le A^{.008}$，仍保留 (8) 的原末行，不以 (10) 代换。(9) 只是精确分组，没有将 d 的代价从后续估计里抹去。实相位、两条模 $b_i,b_{i'}$ 的相位及实际 u 素性都随 r 走；不能把它们作独立短帽。

## 5. 归一与尚待估计的整段

汇总 (1)–(8)，原全逆频比较的一个**充分条件**只有
\[
 \boxed{\qquad
        \frac{H^2}{S N^3P D^2}\Re\mathfrak D\ \lesssim A^{-\delta}
             \quad\text{对某个 }\delta>0 .\qquad}                    \tag{11}
\]
具体地，在逆频稿原先的 $\mathcal W$ 平方尺度、八标记稿 (3) 下，右边可用
\[
 \lesssim\frac{H^2}S
 \left[
 F^{-1}+T_-^{-1}+\frac{D}{N^2}+K^{-1}
       +A^{-.008}+F^{-1/2}
       +\frac{\max(0,\Re\mathfrak D)}{N^3P D^2}
 \right].
\]
这里 $\mathcal W$ 的含义是同一真实帽经八标记稿 §1 的原先六矩删除之后；该删除代价已在线性层另列。由各正平方三角，前几项均未以不同比较的交叉抵扣。只用 (3) 和 Cauchy 仍在 $H^2/S$ 的正指数，所以上述变换**不宣称**已给 (11) 净节省。

用 $10^{-6}$ 为单位，沿原 16 顶点：

~~~js
let V=[];
for(let n of [275278,275298]) for(let p of [499572,499592])
for(let e of [61686,61706]) for(let a of [166050,166531]){
 let s=p-a,l=a+e,f=n-l,h=n+s+p+e-1e6,k=n+l-s,z=2*h-s;
 V.push([k,k-167492,z,z-k,z-f,z+s+h-2*n,z-166050,
         z-8000,z-f/2,z+s-f-166050-h]);
}
console.log(V[0].map((_,i)=>[Math.min(...V.map(z=>z[i])),Math.max(...V.map(z=>z[i]))]));
~~~

依次为
~~~
[169472,170494], [1980,3002], [6113,6734],
[-164341,-162778], [-40948,-40808], [-41825,-40182], [-159937,-159316],
[-1887,-1266], [-17417.5,-17037], [-43534,-43454].
~~~
最后一项为 (5) 的特殊点校准。软损先取小于 $.0002$，仅已付的诸项可合称负 $.001$。未付的 (11) 不能用它们的余量抵扣。
