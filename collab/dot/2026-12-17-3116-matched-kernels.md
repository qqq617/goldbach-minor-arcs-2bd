# 第一盒短完成频率与 31.16 的真实匹配主核

接 [19:04 一倍窗交接](./2026-12-17-3116-one-wrap.md)。以下保持各自的真实正量；不同频率切法和不同平方不相加。

- **第一盒。** 合实际 \(g\) 的一倍窗整四次量，按真实 \(n\) 完成频率切开；短 \(|j|\le A^{.059}\) 的相对指数至多 \(+.005920\)，低于此充分比较的 \(+.0060\) 预算。长频未估，原四次目标仍开。
- **31.16 真二素。** 在线性层先更换 Y，保留真实同 \((t,s,b,j\bmod at)\) 的正平方。\(u=u',j=j'\) 的完整交对角已估，同 \(u\) 的全项仅在 \(j_0\ge .166300\) 有负幂；原底端和异 \(u\) 有号项未付。再在同一完整 \(z\) 平方按实际斜率，退化行列式轴（含异 \(u\)）也可付；非退化主核仍未估。不存在八矩分母多一个 \(S\) 的闭合。
- **31.16 真三素。** 原全逆频平方内，真实行列式 \(h\) 的非单位及所有缺轴已付，并保留了真实两素数模 \(t\) 的主 Kloosterman 核。核与 \(h\) 的稠密八异相关仍需平方节省 \(.006734\)。

**19:34 分支对齐。** 对端 [19:31 的交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9cbe897c02a6b45f343437e23b38a4b0291e08c1) 的第一盒原绝对 \(\mathcal R\) 六次范数仍余三真素数有号六环；只扩大外列的混合比较在同一正量内付窄和非单位行列式，余真实宽单位 \(W\) 及单位频率。这两支都不移到本页一倍窗四次。其 #478 全纯近积壳也不付通常非近积。对两素数 Gram 的后续试算只在核定不同正量后推进，避免重复对端已付边界。

---

# 一倍窗全库四次：合实际 g 后的短完成频率

沿 (255′)–(265′)，$G\asymp_{\log}F,\ g\sim G$，$Q=Ag$ 随 g 变化。使用同一批 Gevrey 实模式，$N,C=NR,Z=CL,H=R/L$；$NCL^2=NZL\asymp_{\log}AGL$。除 (259′) 及物理一倍窗外，本稿只用第 573 篇 (1)、第 295 篇 (3) 的书面输入。以下是**另一种整四次的频率切法**，不是对 (265′) 删去复用后的每一事件重作频率裁剪。

## 1. 合 g 的正量与原中心

先在每个固定共同模式上用 (259′)，再对 g 用 Hölder。于是
\[
 \sum_{g\sim G}|\mathcal R_g|
  \lesssim (G A/L)^{3/4}
    \left(\sum_{g\sim G}\sum_{\mu\in\mathcal S_g}
                   \sum_{0\le r<g}|\mathcal B_{\mu,r}|^4\right)^{1/4}.
                                                                    \tag{266'}
\]
右边四次正量的充分预算为
$\mathscr D A^{.0060}$，其中
$\mathscr D=G N C L^2\asymp_{\log} A G^2 L$。
回 (266′) 相对 $GA$ 指数至多 $(.047760+.0060-2\cdot.027155)/4=-.0001375$。
特别这是对**合 g** 的有号频率块给上界，并不由此推出每个 g 的绝对界。

按 (261′) 及 (263′) 之前的实分离，在整个四次范数上用模式三角。$r=c\bar n(g)$ 与 g 的独有依赖在外行有界权里，统一内帽为 $\Phi(y/Z)$。可取 $|y|\lesssim Z$ 的固定到对数倍大框；在该框选同一 Gevrey 截断和 Fourier 基，保 $\Phi,\beta_s$ 对所有 g 共同。$w_N,w_C$ 为非负紧支 Gevrey 大帽，在 n、c 的正归一尺度上选定。预算只须控制
\[
 \sum_{g\sim G}\sum_{\substack{n,c\\(n,cQ)=1}}
     w_N(n/N)w_C(c/C)
       \left|\sum_{\substack{y\equiv-Q\bar n(c)\\y\ne0}}
                         \Phi(y/Z)\overline{\gamma(y)}\right|^4 .
                                                                    \tag{267'}
\]
这里 $c b-n y=Q$ 恰恢复整数 b；$(n,Q)=1,n>1$ 排除 $b=0$。用正性可在 (267′) 取整个 g 倍段。

设 $\delta=(c,Q)$。即使 $c\mid Q$，每行亦只有 $\lesssim L$ 个非零 y，$\gamma(y)\lesssim1$。故 $\delta>A^{.050}$ 的原行总费用至多
\[
       \lesssim G N C L^4 A^{-.050}
        \lesssim\mathscr D A^{.00580},\qquad 2\log_A L\le .05580+o(1).
                                                                    \tag{268'}
\]
按 $g$ 先取 $\delta\mid Q$ 再计 $c$ 的倍数即可。余下 $\delta\le A^{.050}$，写
\[
 c=\delta c_0,\quad y=\delta z,\quad
 e=(\delta,A),\quad d=\delta/e,\quad g=d a,\quad A'=A/e,\quad
 Q_0=Q/\delta=A'a,\quad C_0=C/\delta,\quad Z_0=Z/\delta.
\]
因 $(A',d)=1$，$\delta\mid Ag$ 等价于 $d\mid g$。$(c_0,Q_0)=1$ 是精确 gcd 门；$c_0>1$，且 $x=z\bmod c_0=-Q_0\bar n\bmod c_0$ 为单位。每个 s 都不整除 Q，故 $\gamma(\delta z)=\gamma(z)$。先在正平方的平方中去掉 n 与 $Q\delta$ 的互素限制，仅保 $(n,c_0)=1$；这个扩大不再反用旧 b 的门。以
\[
 B_{c_0}(x)=\sum_{z\equiv x(c_0)}\Phi(z/Z_0)\overline{\gamma(z)}
\]
记公共表，删去其中 $s\mid c_0$ 的份额后称 $P_{c_0}(x)$。这些 s 只有减项，总量 $\lesssim L/R$，而两表在单位 x 上均 $\lesssim L$，故替换的四次差额全部 $\lesssim\mathscr D L^2/R$。新表没有 a 权，也不乘 $(c_0,A')=1$；后者是外部筛。

## 2. 真实 n 轴及完整单位矩

记 $G_0=G/d$，非空时 $G_0\gg1$。在上述 n 正扩大后，对 $n\equiv-Q_0\bar x(c_0)$ 作 Poisson，$\widehat w_N$ 采用负号 Fourier 变换。每个 $\delta$ 的四次和是
\[
 \mathscr M_\delta=
 \sum_{(c_0,A')=1}\frac N{c_0}w_C(c_0/C_0)
  \sum_{x(c_0)}^* |P_{c_0}(x)|^4
  \sum_{\substack{a\sim G_0\\(a,c_0)=1}}
       \sum_{j\in\mathbb Z}\widehat w_N(j N/c_0)
                    \mathrm e_{c_0}(-A' a j\bar x).                 \tag{269'}
\]
所以 j 的实际长为 $R/\delta$。此处 $j$ 是 n 完成频率，既非 (258′) 的位置，也不等同 (219′) 或 (202′) 中的完成频率。

按 (263′) 的整轴证明，$P_{c_0}(x)$ 是
\[
 \sum_{s\nmid c_0}\overline{\beta_s}\frac{Z_0}{c_0s}
  \sum_{h:\,s\nmid h}\widehat\Phi(h Z_0/(c_0s))
                        \mathrm e_{c_0}(h x\bar s).
\]
$h\ne0,\ |h|\ll_{\log}H$ 足够，$Z_0/(c_0 s)\asymp_{\log} H^{-1}$。把 c、s 尺度和 h 帽作统一实分离，应用第 573 篇 (1)，得
\[
 \sum_{c_0\asymp C_0}\sum_{x(c_0)}^* |P_{c_0}(x)|^{2m}
       \lesssim (C_0^2+R^{2m}/L)L^m,\qquad m=1,2,3 .                \tag{270'}
\]
特别 $m\le2$ 可只取 $C_0^2$；$m=3$ 有因子 $1+\delta^2/U$，其中
\[
 U=C^2 L/R^6\ge A^{.046225+o(1)} .
\]
(269′) 中 $j=0$ 的费用 $\lesssim N C_0 G_0 L^2=\mathscr D/(\delta d)$。合 $\delta$ 时 e 仅为 A 的除数，d 可取所有正整数，$\sum_d d^{-2}<\infty$。

## 3. 逆频小弧上的加权二阶

以下固定 $1\lesssim J\le A^{.059}$，整数 $1\le q\lesssim G_0$，设 $T=J G_0/q\gtrsim1$。固定对数伸缩或绝对常数均可吸收。关键输入为
\[
 \sum_{c_0\asymp C_0}\sum_{x(c_0)}^* |P_{c_0}(x)|^2
       \mathbf1_{\|A' q\bar x/c_0\|\lesssim 1/T}
             \lesssim C_0^2 L/T .                                  \tag{271'}
\]
这里 $\|\cdot\|$ 表示与最近整数的距离，不要求 $(A' q,c_0)=1$。若弧宽只有常数伸缩，可直接以非负光滑紧帽的周期化 $V_T(v)=\sum_{k\in\mathbb Z}v_0(T(v-k))$ 大于该指示；对数伸缩时同步放宽 T 至对数因子。取 $v_0$ 为固定 Gevrey-2 函数。其 Fourier 系数为 $T^{-1}\widehat v_0(h/T)$，仅需 $|h|\ll_{\log} T$。c 侧亦先以非负光滑帽扩大，(271′) 内不含任何模数单位筛。

提出 $H^{-2}$，同一 s 在每个单位 x 上的总平方 $\lesssim R H$，证明与 (263′) 后一样。对每个 c 的弧质量至多 $\lesssim C_0/T+(c_0,A' q)$；这是按 $\bar x$ 的整数倍剩余类计数。合 c 后 $\sum (c_0,A'q)\lesssim C_0$，$T\lesssim A^{.10676}\ll C_0$。故同 s 已够。

异 $s,t$，写 $p=st,\ \Delta=h_1 t-h_2 s$，仍为非零，固定 s,t 后每个 $\Delta$ 只来自有界个 $(h_1,h_2)$，因 $|h_i|\ll_{\log}H\ll R$。周期帽频率记为 h。合 x 后有限和为
\[
 S(A' q h,\Delta\bar p;c_0)=S(A' q h\bar p,\Delta;c_0),
 \qquad (p,c_0)=1 .
\]
换元只用 p 单位，不移置 $A'q$。$h=0$ 用 $\sum_{c_0}(c_0,\Delta)\lesssim C_0$（在本段 c 帽上），相对 $C_0^2 R H/T$ 的费用 $\lesssim R H/C_0$。

$h\ne0$ 按两符号和倍段，取 $|h|\asymp \sigma T,\ |\Delta|\asymp\tau R H$，$\sigma,\tau\lesssim1$。用第 295 篇 (3) 的 $r=p,\ s_{\rm cusp}=1,\ a_{\rm fixed}=A' q$，确有 $(A'q,p)=1$，因为 $q\ll R$ 有固定幂。**第一列 m 是 $\Delta$，用有界系数和整段 $\sqrt{\tau R H}$，不以稀疏二范数替代；第二列是 h。** 两列及 c 帽可先在归一 Bessel 变量上作实分离。Bessel 尺度平方为
\[
 \frac{A' q\cdot T R H}{R^2 C_0^2}\sigma\tau
                     \asymp_{\log} (J\delta/R)\sigma\tau ,
\]
因为 $q T=J G/d$，$C^2\asymp_{\log} A F H,\ G\asymp_{\log}F$。小块的 $\sqrt{\sigma\tau}$ 足以吸收 $(\sigma\tau)^{-\vartheta}$，$\vartheta=7/64$。乘回 $\sqrt p\,C_0/T$，合 $O(R^2)$ 对 s,t 后，相对 $C_0^2 R H/T$ 的费用
\[
 \lesssim \frac{R^2}{C_0}\sqrt{L T}\,
      (1+T/L)^{1/2}(1+\sqrt{A' q}/R^2)^{1/2}
                                      (R/(J\delta))^\vartheta .    \tag{272'}
\]
为核最坏端点，记小写 $\rho,\kappa,l,j,f_0,z,b,a_0$ 为
$R,C,L,J,G,\delta,d,q$ 各自的 $\log_A$。因 $\log_A e=z-b$，$t=\log_A T=j+f_0-b-a_0$，(272′) 的指数为
\[
  \rho-\kappa+z+\frac{1-z+b+a_0}4+
       \frac{t+\max(l,t)}2+\vartheta(\rho-j-z).
\]
此式随 b、$a_0$ 不增；随 $\rho,z,j,f_0,l$ 不减。因此用
$\rho=.200060,\kappa=.609715,z=.050,j=.059,f_0=.047760,l=.02790,b=a_0=0$
得 $-.0054353125$。这证 (271′)。

## 4. 合 g 的短块

对 (269′) 的 $j\ne0$ 取共同光滑二进窗 $|j|\asymp J$，只是按有号 Fourier 求和分拆。记其 a,j 和为 $K(\theta)$，$\theta=A'\bar x/c_0$，即频率 $a j$ 的原核（系数仍含 c 帽及 $(a,c_0)=1$）。仅在取模以后，对 j 作 Poisson 或分部，得
\[
 |K(\theta)|\lesssim J\sum_{a\asymp G_0}
                   \sum_{m\in\mathbb Z}(1+J|a\theta-m|)^{-D}.
\]
可在小幂截尾内分段。固定 $|a\theta-m|\ll D_1/J$（$D_1\ge1$），若有两独立点，则由逐次极小值点数 $\ll D_1 G_0/J$；若仅一方向，记本原方向为 $(q,b)$，$1\le q\lesssim G_0$，点数 $\lesssim G_0/q$，且 $\|\theta-b/q\|\lesssim D_1/(JG_0)$，因每个 a 均 $\asymp G_0$。平方后得到
\[
 |K(\theta)|^2\lesssim G_0^2+
 \sum_{q\lesssim G_0} (J G_0/q)^2
                   \mathbf1_{\|q\theta\|\lesssim q/(J G_0)}.       \tag{273'}
\]
可用 Gevrey 的 j 倍段帽把 $D_1$ 限于对数幂，在 (271′) 相应放宽弧宽；无须在任意小幂伸缩的实支持上改变 (272′) 的端点。对每个 q 用 (271′)，第一项用 (270′) 的 $m=1$，合调和级数得
\[
 \sum_{c_0,x} |P_{c_0}(x)|^2 |K(\theta)|^2
                  \lesssim C_0^2 L(G_0^2+J G_0).
\]
这里 $(c_0,A')=1$ 已可在非负上界中放开。用 (270′) 的六次与此式作 Cauchy，(269′) 的短块相对 $\mathscr D$ 至多
\[
 \lesssim \frac1{\delta d}\sqrt{1+\delta^2/U}\,
                                  (1+\sqrt{J d/G}).                \tag{274'}
\]
$\delta=e d$。对右边的 $1/\delta$ 部分，合 $e\mid A$ 及 d 时用 $\sum_d d^{-3/2}<\infty$。对 $U^{-1/2}$ 部分，第一项仅损调和级数，第二项若不进一步处理会多付 $\sqrt G$，不能按单个 $\delta$ 的最大值合计。

为去掉这个损失，对所有 $\delta$ 再按 d 的倍段 $d\asymp D$ 算。$U^{-1/2}$ 部分的相对费用为
\[
          \lesssim U^{-1/2}(1+\sqrt{J D/G}).
\]
此处 $D\lesssim G$。须保住 U 的**联合**端点而不是只用 (270′) 后的松界。由 $C=N R,\ L=A/(B N R)$，写 $q_{\rm right}=\log_A(BR)$，则
\[
 \log_A U=1+\log_A N-q_{\rm right}-4\log_A R
   \ge 1+.409900-.56250-4\cdot.200060+o(1)=.047160+o(1).
\]
故合全部 d 倍段、$e\mid A$ 及短 j 的二进块，相对 $\mathscr D$ 的费用至多
\[
  \lesssim 1+\sqrt{J_{\max}/G}+
                   (1+\sqrt{J_{\max}})/\sqrt U
      \lesssim A^{.005920},\qquad J_{\max}=A^{.059}.                \tag{275'}
\]
其中 $(.059-.047215)/2=.0058925,\ (.059-.047160)/2=.005920$。这里 $1\lesssim J\le J_{\max}$ 的短窗可取一个光滑截断等于 1 于 $|j|\le J_{\max}$、消失于 $|j|\ge2J_{\max}$，向下作二进分割。全部小幂统一取小于 $.00004$ 的总损失，(268′)、(275′) 均在 $.0060$ 内。

## 5. 精确余项

令 $\chi_{\rm short}$ 为上面这个实偶短窗，把 (269′) 的 j 和乘 $1-\chi_{\rm short}(j/J_{\max})$，记相应整式为 $\mathscr M_\delta^{\rm long}$（$\chi_{\rm short}$ 在归一变量上定义）。已有
\[
 \sum_{\delta\le A^{.050}}\mathscr M_\delta
 =\sum_{\delta\le A^{.050}}\mathscr M_\delta^{\rm long}
                  +O_\epsilon(\mathscr D A^{.005920+\epsilon}).
\]
原四次目标仍需对右边长频的**真实合计**作单侧 $\lesssim\mathscr D A^{.0060}$ 上界。$A^{.059}<|j|\lesssim R/\delta$，$c_0$ 与 $a=g/d$ 的单位门、$j a$ 的共同相位和 $P$ 的整表在 (269′) 中不变。这里只覆盖短频，未证明长频，也没有将 (265′) 的有号并集从这一新正四次的某段中再次删去。

---

# 31.16 真二素：左 Y 先自由、在同一 t 与 j 类上配对的真正正平方

**范围。** 替代方案，从无尾稿第一支的原线性和重新开始，未在别的正方差移入自由列。得到 (6) 的正平方，只把 \(u=u',\ j=j'\) 的交及合成同 u 的小范围估过；同类异行仍开。末节说明为什么一开始就对完整 j 作 Cauchy 的八矩设想不成立。

## 1. 在原线性和上更换 Y

沿无尾稿：\((x,y,z,\pi,\eta)=(.166098,.275288,.275554,.499582,.061696)\) 各 \(\pm.000010\)，\(w=1-x-y-z\)。左列 \(U=Y\sim N\) 原为真素数，余 m 是 \(X,Z,W\) 三枚真素数之积，\(m\sim M,\ MN\asymp_{\log}A\)。右 \(b=p_0 s\) 为两枚不同真素数，\(j_0=\log_A p_0\in(.166050,.172850)\)，\(s\sim S\) 大于全段的 Y。\(e\) 为原 \(\mu(e)\) 列，\(\ell=p_0 e\sim P\)。标度
\[
 C=NS,\quad F=N/P,\quad H\asymp_{\log}PS^2/M,\quad
 \nu=y,\quad \sigma=\pi-j_0,\quad f=\nu-j_0-\eta,\quad
 h=\nu+\sigma+\pi+\eta-1 .
\]
忽略固定对数伸缩时 \(AFH=C^2\)。前文给出的代表指数按无尾稿取 \(o(1)\) 伸缩，\(\lesssim\) 含预定任意小幂。保留所有独立物理端点、槽次序和原单位中心 \({\bf1}_{\ell s\mid A-mU}-{\bf1}_{(mU,\ell s)=1}/\varphi(\ell s)\)。

仅在线性层，把 Y 的素性换为
\[
 U\sim N,\qquad(U,A)=1,\qquad P^-(U)>z_0=\exp(\log A/\log^2(2\log A)).
                                                                    \tag{1}
\]
误差任意 \(O_J(A\log^{-J}(2A))\)。理由是多出的合数写 \(U=p v,\ p=P^-(U),\ p\le P^-(v)\)，故 \(z_0<p\le\sqrt U\)，代表指数至多 .137649。取 [#484 (1) 第一行](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 的短真素数 p，左余列 \(mv\) 按原标签合计，\((v,A)=1\) 留在此列；右 \(b=p_0 s\) 按标签合计，e 分列。仅用其 **分列** 版本，不需要对任意依 \(\ell,m\) 联合权作此替换；其右 b 为整数，原 b 上的截点和 \(\log b\) 仍在。这里 p 只用原素数或分部求和范围，不能让 p 的次幂级高频 Fourier 权进入。

具体端点做法：先用相对宽度 \(\log^{-D}(2A)\) 的物理网格切原有限乘积、比较及排序，Y 和新 p 的边条均可另取充分大的 D。在 \(p\le P^-(v),\,pv\in I_Y\) 的两项中固定 v，对 p 的界仍是区间，取 p 网格全含的部分；每个固定 v 产生有界个边缘小格。边条在本页均可在线性层用计数处理。确实固定 \(p,v,\ell,s\) 时 \(M/(\ell s)\gg A^{.16}\) 至固定伸缩，真同余在单位时 m 落一类，非单位时真项为空；中心同阶至对数幂。m 的原重数有界，故对 p 计数后有 \(\ll A\log^{-D+O(1)}(2A)\) 的全边误差（每个 v 另有 \(O(1)\) 个整点，因 \(p>z_0\) 可吸收）。原比较面同法，若比较是 Y 与左某一素数槽，亦可先按该槽、Y 独立小盒；沿原 #445 的独立格作切分。各 D 依目标精度依次选定，内点格只需固定次对数个。Y 的真实硬端点可另以足够窄的相对对数宽度光滑，代价同上；其对数分拆后导数只损固定对数幂。**后文要光滑的是替换后的 Y 权；没有把真素数指示当作光滑。**

## 2. 同一第一次方差与 d 一侧的短标签

(1) 后取 #417 §§2–4 的 \((m,\ell)\) 外 Cauchy，右 s 保持真素数。沿同文给 \(\ell,m\) 的所有单位解 \(b_0m\equiv A(\ell)\) 各一份非负平方。外权已花 \(MP\) 乘固定对数幂，需方差在 \(MNF=MN^2/P\) 上省任意对数幂。右方 \(\ell,m\) 是原非负光滑大权，可不再要求 \((A,\ell)=1\)。以下补充左列改动处。

* 右两份相同即大公因子，异份为真素数 \(s\ne t\)。完整周期仍为 #417 (3)。异份相对的模 \(\ell\) 去均值方差可以直接计：设 \(L=\log(2A),\ K_0=\lceil D\log L\rceil\)，用
\[
 R(U)=\sum_{\substack{a\mid U,\ P^+(a)\le z_0\\\omega(a)\le K_0}}\mu(a)
\]
（含 \(a=1\)）近似粗糙指示。误差 \(\le \tau(U)^2 L^{-D\log 2}\)，因为只在 \(\omega(U)>K_0\) 非零，且 \(2^{\omega(U)}\le\tau(U)\)。长度 \(a\le z_0^{K_0}=A^{o(1)}\)。加上 \((U,A)=1\) 的 \(h_0\mid A\) 容斥，任一模 \(\ell\) 单位类中每个 \([a,h_0]\) 倍数列或为空（与 \(\ell\) 不互素），或有独立于类的积分主项和固定对数幂的误差。因此每个单位类短表的去均值误差 \(\lesssim1\)，平方和 \(\lesssim P\ll NF A^{-2f+o(1)}\)。原粗糙尾每类用长度 \(O(F)\) Cauchy，再合 U 的固定除数矩，平方和 \(\ll FN L^{O(1)-2D\log2}\)。D 充分大即可。两份自身与内列的互素自动，因为 \(S>N\) 有固定幂间隔。混合项和双中心的周期替换只用 #417 §3 的单位条件、除数重数和 Weil；此处 \((U,A)=1\)，\(\ell\)-补全没有要求 U 素，\(\nu+\sigma<2/3\)。大公因子和相同 U 仍按该节的母整数移位矩，(1) 排除 \(A=mU\)。
* 另删异份中 \((u,d)>1\) 的真乘积及真周期。设 \(p\mid (u,d)\)，则 \(p>z_0,\ p\nmid\ell\)；真项或真周期本已有 \(u\equiv d(\ell)\)，给定 u、\(\ell\) 后 d 至多 \(O(1+F/z_0)\) 种每个 p。两侧对称，正如 #417 §3 大公因子：真项先以 \(\tau(|A-mu|)^2+\tau(|A-md|)^2\) 付 s,t 计数，交换副本后以 \(\ell\mid A-mu\) 及 \(p\mid u\) 计数，合 \(m,u\) 用移位除数矩，得 \(\ll MN(1+F/z_0)L^{O(1)}\)。真周期用同一个 d 计数、s,t 调和和与 \(\sum_{\ell\sim P}1/\ell\) 即可。相同 U 已扣，不再计算。
* 现在仅在剩下的真乘积减真周期中，把第二份 \(d\) 的粗糙指示换成 R(d)。仍保 \((u,d)=1,(A,d)=1\)，两份不是不同方差。上面的点态尾和原移位除数矩付得起：固定 \(m,u\) 读 \(\ell\mid A-mu\)，每类有 \(O(F)\) 个 d；对称的固定 \(m,d\) 读 \(\ell\mid A-md\)。两端的除数幂乘积可放大为各自更高次幂之和，保留 \(L^{-D\log 2}\)。真周期同法。再将 \(\mathbf1_{(A,d)=1}\) 展开，只保 \(h_0\mid A,\ h_0\le A^\epsilon\)，\(\epsilon>0\) 任意小。大 \(h_0\) 时正整数 d 至多 \(O(N/h_0)\)；对 \(A\ne md\) 按固定 \(m,d\) 从除数读回 \(\ell,t\)，至多 \(O(F)\) 个 u，s 再按除数读回，真周期也给 \(\lesssim MNF/h_0\)。此处可取总小幂远小于 \(\epsilon\)。若展开产生 \(A=md\)，则 \(d\mid A\)，每 d 仅一个 m，给 t 全 S 种，按 u 从 \(A-mu\ne0\) 的除数读回 \(\ell,s\)，总计 \(\lesssim NS\ll MNF\)。真周期无此例外。合 \(h_0\mid A\) 为除数级。为行文简洁，以下记合并标签 \([a,h_0]\) 为 a，故 \(a\le A^{\epsilon+o(1)}\)，总标签数及权可损 \(A^{O(\epsilon)+o(1)}\)；**仅用在后面的幂节省目标中**。

## 3. d-Poisson 给真正的 t 类

在剩余的 \(u>d\) 取 \(u-d=\ell g,\ g>0,\ g\ll F\)；另一半可在短展开前交换副本。由 \((u,d)=1\) 有 \((g,u d)=1\)，\((\ell,u d)=1\)。两内真素 \(s,t\) 大于全部 u,d，故 \(c=u t,\ (c,d s)=1\)，相当于 \(s\ne t\) 及 \((u,d)=1\)。#517 (3) 所需同余只用这些门，不需要 d 在 A 上可逆。m-Poisson 后以 \(k\ne0,\ |k|\lesssim H\) 为频，零恰是真周期，实相位与真帽为
\[
 {\rm e}(Ak/(u\ell st))\,\widehat\psi_0(k M/(\ell st))
\]
乘 \(\ell\) 及各变量的光滑权，公因子提出 \(M/(P S^2)\)，故目标为在 \(C^2\) 上省幂。先在 \(\ell/P,k/H,u/N,d/N,t/S,s/S\) 归一坐标上作一次光滑分离，保留整个 k 光滑帽、\(\ell/P\) 正紧支及 d 的光滑权，因 \(AH/(NP S^2)\ll_{\log}1\) 只损可积包络。典型模式的 d 列是
\[
 \sum_{\substack{a\mid d,\ d\equiv u(g)\\ (d,c)=1}}
     w_1((u-d)/(gP)) w_2(d/N)
           {\rm e}_c(A g k\overline{d s}) .                           \tag{2}
\]
这里 u 保 (1) 和 \((u,A)=1\)，**不**是假定它为素数。先保 \((g,u)=1\)，故 \((g,c)=1\)，因为 \(t\gg S>F\) 至固定倍数。若 \((a,u)>1\) 或 \((a,g)>1\)，(2) 空；另 \(a<t,s\)，所以 (2) 非空时 \((a,c g)=1\)。**不**以 \(a\) 与 A 或 \(\ell\) 的互素性为前提。由 d 与 u 的互素及差值，\(\ell\) 与 d 自动互素。

写 \(d=a v,\ v\equiv u\bar a(g)\)。先按 \(v\bmod gc\) 作 Poisson。取
\(S_c(B,j)=\sum_{v(c)}^*{\rm e}_c(B\bar v+j v)\)。
模 g 和模 c 的有限因子为
\[
     {\rm e}_g(j u\overline{ac})\, S_c(A g k\overline{a s},j\bar g)
       ={\rm e}_g(j\overline{a t})\, S_c(Ak\overline{a s},j).
\]
在实积分令 \(v=(u-gP z)/a\)，则 \(1/(gc)\) 合 Jacobian 给 \(P/(ac)\)，再以
\(
 {\rm e}_g(j\overline{a t}) {\rm e}(-j u/(agc))
    ={\rm e}_{at}(-j\bar g)
\)
合并实平移。故 (2) 等于
\[
 \frac P{a c}\sum_{j\in\mathbb Z}{\rm e}_{at}(-j\bar g)
 S_c(A k\overline{a s},j)\!
 \int_{\mathbb R}w_1(z)w_2((u-gP z)/N)
                           {\rm e}(jPz/(a c))\,dz .                  \tag{3}
\]
取 \(J=a F S=a C/P\)，有 \(|j|\lesssim J\)，零频也在。由积分分部得按 \(j/J\) 的任意阶衰减，归一导数只损可控对数；按 \(g/F,u/N,t/S,j/J\) 再共同 Fourier 分离。原模式频数的增长为固定阶多项式，由首次分离的高阶衰减预先支付。可取尾外任意负幂，再对有限阶导数以充分小幂截断；所有小幂须小于所声称的净余量。保留 \(G\le F\) 时无需将 g 放成固定实权。

## 4. 同一正平方的归一，及其同 u、同 j 部分

把 \(\mathbf1_{(u,g)=1}\) 展为 \(\sum_{b\mid u,\ b\mid g}\mu(b)\)。给定 a 及模式，记
\[
 B_{u,t,s}(j)=\sum_{0<|k|\lesssim H}\psi(k/H)S_{u t}(A k\overline{a s},j),
 \qquad
 W_{t,b}(z)=\sum_{\substack{1\le g\ll F,\ (g,a t)=1\\ b\mid g}}
                            \eta_g\,{\rm e}_{at}(-z\bar g).
\]
\(\eta_g\) 和下式各权模长至多小幂，\(\eta_g\) 不依赖 u,t,s。保留 \((a,u)=1,\ (u,A)=1\)、(1) 及 \(s\ne t\)。由 \(F\ll t\) 的固定幂间隔，g 在 \(at\) 上各有不同逆，完整 Parseval 给
\[
        \sum_{s,t,b,z(at)}|W_{t,b}(z)|^2\lesssim a S^3 F.            \tag{4}
\]
这里 b 先限 \(b\ll F\)，合计只付 \(\sum_g\tau(g)\)。合数 \(at\) 的非单位 z 同样在 (4) 内，无须删去。把 (3) 回原和，记 \(\mathcal T_a\) 为该模式含 \(P/(a C)\) 的未归一线性和，则
\[
 \mathcal T_a=\frac P{a C}\sum_{s,t,b,z(at)} \beta_s\gamma_t\mu(b)
 W_{t,b}(z)
    \sum_{\substack{u:\ b\mid u\\ j\equiv z(at)}}\alpha_u
                    \chi(j/J) B_{u,t,s}(j).                           \tag{5}
\]
这里 \(C/(ut)\) 已按 u,t 各自给到外权，\(\chi\) 为实频 j 上的光滑帽，非乘法特征。保 \(t,s,b,z\) 作 Cauchy，设
\[
 \begin{split}
 \mathcal Q_a&=\sum_{s,t,b,z(at)}
   \left|\sum_{\substack{u:\ b\mid u\\j\equiv z(at)}}\alpha_u
                    \chi(j/J) B_{u,t,s}(j)\right|^2 ,\\
 \frac{|\mathcal T_a|^2}{C^4}
    &\lesssim \frac{P^2 a S^3 F}{a^2 C^6}\mathcal Q_a
       =\frac{\mathcal Q_a}{a F N^4 S^3}.                            \tag{6}
 \end{split}
\]
可以仅取 (5) 原有的有界外权包络，不将原高秩交叉假设为正。在 (6) 内按**整数** \(u=u',j=j'\) 同时成立、\(u=u',j\ne j'\) 和 \(u\ne u'\) 三份互斥切分；第三份允许同 j。下述对角只在第一份上。

给定 \(c=ut\)，t 由 c 唯一恢复，因为 \(t\) 是一枚大于 u 的真素数，若有两枚可能，乘积至少为 \(\gg S^2\gg C\)；u 可合数。每 u 的 b 只付 \(\tau(u)\)，j 确定 z。令
\[
        K_c(x)=\sum_{0<|k|\lesssim H}\psi(k/H)S_c(A k\bar a,x).
\]
因 s 为 c 的单位，\(B_{u,t,s}(j)=K_c(j\bar s)\)。两次完整加性 Parseval 在任意这些 c 上给
\[
             \sum_{x(c)} |K_c(x)|^2\lesssim c^2 H .                   \tag{7}
\]
第一次在 x 上，余 \(\sum_{v(c)}^*|\sum_k\psi(k/H){\rm e}_c(A k\overline{a v})|^2\)，以 \((A a,c)=1\) 置换后扩至所有点。第二次用 k 互异模 c。没有要求 \((k,c)=1\)。

若 \(s\nmid j\)，是真既约 \(j/s\)。固定 \(x=j\bar s(c)\) 后，不同实斜率相差至少 \(\gg c/S^2\)，因为 \(c\mid j s'-j's\)。真既约保证每个斜率只计一次。实范围长度 \(\lesssim J/S\)，故重数 \(\lesssim 1+JS/c\lesssim a F S/N\)，最后因 \(f+\sigma-\nu>0\)。按 (7) 合 c 给第一份的此段至多
\[
           \lesssim C^2 S J H .
\]
若 \(s\mid j\)，含 \(j=0\)，写 \(j=s r\)，有 \(\lesssim J/S\) 个 r。Weil 界合
\(\sum_{0<|k|\lesssim H}(k,c)^{1/2}\lesssim H\)
给 \(|K_c(r)|\lesssim\sqrt c H\)，故此段 \(\lesssim C^2 J H^2\)。没有将重复斜率 0 计作一个既约样本。两项除以 (6) 的分母，分别是
\[
              SH/N^2,\qquad H^2/N^2 ,
\]
在原盒的最坏指数为 \(-.046896,-.210320\)。这是**完整交对角**。

同 u 的两份相加仍是完整正平方，用 \(j\equiv z(at)\) 至多 \(\lesssim F\) 个整数 j 的 Cauchy，得
\[
               \lesssim F S H/N^2 .                                \tag{8}
\]
在 \(j_0\ge .166300\) 的子段，(8) 的指数至多 \(-.000124\)，合计预选损失须小于 .00005；最底端 \(j_0=.166050\) 的全框上界仍 \(+.000626\)。这不是把 (8) 单独用作原二素格闭合。特别 (6) 中异 u、\(j-j'\in at\mathbb Z\) 的有号和**尚未估过**，须它与所有未付项合计在同一 \(a F N^4 S^3\) 上达到幂省。

## 5. 撤销在 j 上过早的 Cauchy

若 (5) 不先合 \(z\bmod at\) 而在每个整数 j 上先 Cauchy，(4) 右边须再乘 \(O(F)\)，且内侧不保 u 和 j 之间的配对时再乘 \(O(N)\)。相应的裸 \(\sum_{u,t,s,j}|B_{u,t,s}(j)|^2\) 目标是
\(a C^3\)，不是 \(a C^3S\)。对它作 j-Poisson，非零位移的平移矩纵然全部成立，也不能把分母凭空增大 S；典型零位移 \(C^2 S J H\) 对正确分母已是 \(S H/P\)，指数约 +.276。故此前八矩候选的闭合判断撤回，本页保留的是 (6) 的另一真正配对，未沿用那个候选。

---

# 31.16 真二素：匹配 (6) 全 z 的退化轴及完整异行列式目标

接《左 Y 先自由、在同一 t 与 j 类上配对的真正正平方》（匹配稿）。保留该稿 (1)–(6) 的全部条件，不接先 Cauchy 于每个 j 的错误归一。PQR 行列式轴稿的 (2) 有相同有限核；这里是单枚真素数 t、单一 s 和粗糙可合数 u 的实际二素方差，频率与所需预算不同。

## 1. 先在原 (5) 合整数 j

\(N=PF,\ C=NS,\ J=aFS\)，其中 \(a\le A^{\epsilon+o(1)}\)，且 \(b\mid u,\ (aA,u)=1\)，u 仍是匹配稿 (1) 的粗糙列。t 和 s 为两枚不同的真素数，均 \(\asymp S\)，不整除 A，且大于 u,a 和 \(0<|k|\lesssim H\)。\(\lesssim\) 准许充分小的幂损失，原真窗及光滑帽 \(\alpha_u,\chi,\beta_s,\gamma_t,\psi,\eta_g\) 不变。写 \(e(x)=\exp(2\pi i x)\)，\(\widehat\chi(v)=\int\chi(x)e(-vx)dx\)。对匹配稿 (5) 的每一份
\[
 B_{u,t,s}(j)=\sum_{0<|k|\lesssim H}\psi(k/H)
                 S_{ut}(Ak\overline{a s},j)
\]
仍取 \(S_m(B,j)=\sum_{x(m)}^*e_m(B\bar x+jx)\)。特别未要求 \((k,u)=1\)。先对各 \(x\bmod ut\) 用进程 Poisson：
\[
 \sum_{j\equiv z(at)}\chi(j/J)e_{ut}(jx)
       =F\sum_{n\in\mathbb Z}e_{at}(zn)
            \widehat\chi(F(n-ax/u)).
\]
设 \(r=un-ax,\ v=x\bmod t\)。因 \((a,u)=(u,t)=1\)，给定 r 的 \(x\bmod u\) 是 \(-r\bar a\)，而 \(v\) 任取模 t 单位，恰对应一组 \(x\bmod ut,n\in\mathbb Z\)，其中 \(n=(r+ax)/u\) 按选取的 x 代表读，换代表使 n 平移 at 的倍数，不影响配对。故 \((r,u)=1\)，特别 \(r\ne0\)，\(|r|\lesssim P\) 外的 \(\widehat\chi(Fr/u)\) 尾任意小。取 \(s,t,b,z\) 原窗，得到
\[
 \sum_{j\equiv z(at)}\chi(j/J)B_{u,t,s}(j)=
 F\!\!\sum_{\substack{r,k\\(r,u)=1}}
    \widehat\chi(Fr/u)\psi(k/H)
        e_u(-A k\overline{t s r})\,e_{at}(z\bar u r)
                    S_t(Ak\overline{a s u},z\bar u).                 \tag{1}
\]
这里和下文 k 仍非零，CRT 有
\(e_{ut}(Ak\overline{a s x})=e_u(-A k\overline{t s r})e_t(Ak\overline{a s u v})\)，
\(e_{at}(zn)=e_{at}(z\bar u r)e_t(z\bar u v)\)。
(1) 是在同一 (5) 中的等式，外侧仍乘 \(P/(aC)\) 及 \(\beta_s\gamma_t\mu(b)W_{t,b}(z)\)；不改变 s 的真素数窗或给它加本来没有的逆频帽。

## 2. 同一正平方的完整投影

按匹配稿 (4)–(6) 作同一次 Cauchy，需
\(\mathcal Q_a\ll a F N^4 S^3 A^{-\delta}\)。将 (1) 代入该 \(\mathcal Q_a\)。记
\[
 w=w_{u,r,k}=\alpha_u\widehat\chi(Fr/u)\psi(k/H),\qquad
 D=e_u(-A k\overline{t s r}),\qquad
 \lambda=r/u\bmod t,\quad \mu=Ak/(s u^2)\bmod t ,
\]
模内分数表示逆元。固定 \(s,t,b\)，让 \(U=(u,r,k)\) 遍历以上真实门，特别 \(b\mid u\)；第二条 \(U'=(u',r',k')\) 同样定义。模 a 的同余写 \(r/u\equiv r'/u'\ (a)\)（\(a=1\) 则自动）。完整 z 正交给
\[
 \mathcal Q_a=a F^2\sum_{s,t,b}t
      \sum_{\substack{U,U'\\r/u\equiv r'/u'\ (a)}}w\bar w'D\bar D'
     \sum_{\substack{y(t)\\ y\ne\lambda,\lambda'}}
      e_t\left(\frac{\mu}{y-\lambda}-\frac{\mu'}{y-\lambda'}\right).  \tag{2}
\]
确实 z 正交使 \((r+a v)/u\) 与 \((r'+a v')/u'\) 在模 at 下相同；模 a 的门如上，模 t 的公共值记 y，各 y 唯一给 \(v=(uy-r)/a,\ v'=(u'y-r')/a\)，两者非零就是所示孔点。因而有 **at** 而不是单 a 的正交因子，且 a 局部余类不丢。

若 \(\lambda=\lambda'\)，内和是 \(t{\bf1}_{\mu=\mu'}-1\)。否则令 \(\Delta=\lambda'-\lambda,\ Z=(y-\lambda')/(y-\lambda)\)，得到
\[
  \mathcal K_t-1,\qquad
  \mathcal K_t=e_t((\mu+\mu')/\Delta)\,
                     S_t(-\mu/\Delta,-\mu'/\Delta)
    =e_t((\mu+\mu')/\Delta)\,
                     S_t(1,A^2 k k'\overline{s^2(ur'-u'r)^2}).       \tag{3}
\]
此处 \(Z=1\) 的补点值恰 1。故所有 −1 合成一项
\[
    -aF^2 \sum_{s,t,b} t\sum_{\rho(a)}
                \left|\sum_{U:\ r/u\equiv\rho(a)} wD\right|^2\le0.  \tag{4}
\]
仅在 **取整个正平方上界** 时可舍 (4)。若单取异行列式部分而不恢复同轴，不能直接说其中的负一项非正。下节给完整退化轴的绝对上界，也覆盖其 −1。

## 3. 退化轴，包括复合 u

令 \(h_*=ur'-u'r\)，退化即 \(t\mid h_*\)。先作绝对上界，b 计 \(\tau(u)\)，模 a 门可去掉，s 保原真窗计 \(\ll S\)。若 \(h_*=0\)，因 \(r/u,r'/u'\) 既约且分母为正，必 \(u=u',r=r'\)。再 \(\mu=\mu'\) 等价 \(k=k'\)（\(|k|\lesssim H\ll t\)）。故此段
\[
    \lesssim a F^2 S^3 NP(H^2+S H),
 \qquad \frac{\text{此段}}{a F N^4 S^3}\lesssim SH/N^2.             \tag{5}
\]

对 \(h_*\ne0,\ t\mid h_*\)，固定 t 引入
\(x=u'/u=r'/r\pmod t\)；\(|r|,|r'|\lesssim P<t\) 且非零。设
\(\Lambda_x=\{(m,n)\in\mathbb Z^2:n\equiv xm(t)\}\) 的最短非零向量 \(\ell^\infty\) 长为 \(L_x\)，协体积 t。上式中 \((u,u'),(r,r')\) 线性独立，故最短向量与其中至少一条的行列式是 t 的非零倍数；于是 \(L_x\gg t/N\)（准许截尾小幂）。设
\(E_W(x)=\#\{(m,n)\in\Lambda_x:0<|m|,|n|\ll W\}\)。
逐个相对最短向量的行列式，值为 t 的倍数且大小 \(\ll W L_x\)，每值的格点在一条直线上且间距至少 \(L_x\)。因此
\[
 E_W(x)\ll(1+W L_x/t)(1+W/L_x)
           \ll W^2/t+W/L_x
\]
（若非空必 \(L_x\ll W\)，且抽屉原理给 \(L_x\ll\sqrt t\)，故 \(W L_x/t\ll W/L_x\)；空则平凡）。特别在本段 \(E_N(x)\lesssim N^2/t\)，不假定 u 或 \(u'\) 是素数。真标记的一个整数 u 在 (1) 只给一个 \(\alpha_u\)，无需另付其因式个数。

非共振的单位项计数逐 t 至多
\[
   \lesssim H^2\frac{N^2}{t}\sum_x E_P(x)
       \lesssim N^2P^2H^2/t.
\]
共振 \(\mu=\mu'\) 给 \(k'=x^2 k(t)\)。对全体 \(x\in\mathbb F_t^\times\)，按 \(L_x\) 的倍段，\(L_x\le M\) 的 x 有 \(O(M^2)\) 个（最短向量在 \(L_x<t\) 时即读出 x，且由抽屉原理 \(L_x\ll\sqrt t\)）。故
\(\sum_x L_x^{-2}\lesssim1\)， \(x\mapsto x^2\) 至多二对一。上面的格计数与 Cauchy 给
\[
   \sum_x E_P(x)E_H(x^2)
    \lesssim P^2H^2/t+PH\lesssim P^2H^2/t,                           \tag{6}
\]
其中取一份常数主界时用另一份的 \(\sum_x E_W(x)\ll W^2\) 或平方映射的二重界；取两份短向量项用 Cauchy。末步 \(PH\gg S\) 有固定幂间隔。故即乘共振代价 t，逐 t 仍只需
\[
    \lesssim t(N^2/t)(P^2H^2/t)=N^2P^2H^2/t .
\]
合回 (2)，得
\[
  \frac{|\text{非整数等号退化轴}|}{a F N^4 S^3}
    \lesssim \frac{F^2 S^3 N^2 P^2 H^2/S}{F N^4 S^3}
         =\frac{H^2}{FS}.                                          \tag{7}
\]
匹配稿 16 端点 (5)、(7) 分别至多 \(-.046896,-.040808\)，合计可保 \(-.040\)（所有伸缩总损失取小于 .0005）。

## 4. 仍需的有号整核

据 (2)–(7)，要上界匹配稿 (6)，一个充分输入是
\[
 \Re\sum_{s,t,b}t\!
   \sum_{\substack{U,U'\\ r/u\equiv r'/u'\ (a)\\t\nmid ur'-u'r}}
           w\bar w'D\bar D'\mathcal K_t
     \ll (N^4 S^3/F) A^{-\delta}.                                  \tag{8}
\]
这是同一正平方，未混用匹配稿的同 j 对角；保留同 u 异 r 与异 u 的交叉，保留 \(k,k'\) 的符号和真帽。对 \(h_*\) 不可自动在 u 或 \(u'\) 取逆：它们可能是有公共因子的粗糙合数。普遍合法的合相位是取
\[
 \xi\equiv-1/r\ (u),\quad \xi\equiv u'/h_*\ (t),\qquad
 \xi'\equiv1/r'\ (u'),\quad \xi'\equiv u/h_*\ (t).
\]
则 \(D\bar D'e_t((\mu+\mu')/\Delta)=e_{ut}(A k\xi\bar s)e_{u't}(A k'\xi'\bar s)\)，只要求原有单位门。若 \((u,u')=1\)，可再简为 \(\xi=u'/h_*\bmod ut,\ \xi'=u/h_*\bmod u't\)。**(8) 未估过。**

---

# 31.16 真三素：匹配平方的行列式 h、非单位 h 和全部缺轴；八异主相关未闭

沿《全逆频匹配平方的八枚素标记复用》（八标记稿）及《三素的原子差能量》（差能量稿），输入相同。取八标记稿 (3) 的**全 j、全 z** 平方，不移入逆频稿先切 \(\Omega\) 的结果。把真 t 的两枚素数上的完整 Kloosterman 主核分出；这里估掉的是其余轴，**没有估掉这个主核**。

## 1. 同一平方先只取 t 单位差

沿用 \(u,u'\sim N,\ \ell,\ell'\sim P,\ F=N/P,\ t\sim S,\ C=NS,\ H\)，
\(c=ut,\ c'=u't,\ D_* =SH,\ \mathcal Q_0=NF C^3D_*^2\)。w 取八标记稿的同一非负实窗，支于固定正紧区间，\(0<\ell,\ell'<\min(u,u')\)。t 是两枚不同的真素数，各在 \([T_-,T_+]=[A^{.166050},A^{.167492}]\) 至对数伸缩。

在八标记稿 (10) 的八异式上恢复整数 \(j=j'\) 的项，仍留 \(u\ne u'\)。具体用独立均匀 8 色，四个 \(s_i=p_i q_i\) 中的八个位置各指定不同颜色，最后取期望乘 \(8^8\)。固定颜色后两侧有完全分离的表，恢复同 j 及其与同 u 的交由八标记稿 (6)、(2) 各表 Cauchy 给 \(O_\epsilon(A^\epsilon\mathcal Q_0/F)\)。不需在物理形式中另猜 j 的位置。写第一表
\[
 b=s_1s_2,\quad n=k_1s_2-k_2s_1,\quad
 B=b_{s_1,k_1}\overline{b_{s_2,k_2}},\quad
 V_c(x)=\sum_{(b,c)=1,\ (n,t)=1} B\,{\rm e}_c(n x\bar b).
\]
每份 \(0<|k_i|\lesssim H,\ (k_i,s_i)=1\) 已按八标记稿 §1 处理，故 \((n,b)=1,\ n\ne0,\ |n|\lesssim D_*\)。第二表用 \(s_3,s_4,k_3,k_4\) 及 \(b',n',B',V'_{c'}\)，其在配对中整体取共轭。真有序标签及权保留至最后取色期望。

这里 **只** 删 \((n,t)>1\) 或 \((n',t)>1\)。差能量稿 (2) 中的 \(d\mid c\) 取 \(d\mid t\) 作容斥，固定 d 在非负和中扩到 \(d\mid c\) 即同一界；交项用两侧 Cauchy。用八标记稿 (5)(6)，含 \(u\ne u'\) 门亦可先计全项再减同 u。相对 \(\mathcal Q_0\) 误差
\(\lesssim (1/T_-+SH/N^2)^{1/2}\)。**仍允许 \(u\mid n\) 或 \(u'\mid n'\)**：没有对这些素数用 n 的逆元，且下面投影不应把 \(x\bmod u\) 平均至零。此时 V 在 c 的所有 x 上由上述有限式定义，不再局限于单位点。

由八标记稿 (4)–(5) 以前的 Parseval 等式，带色的物理配对是
\[
 \sum_{t}\frac{C^2}{P^2t}
 \sum_{u\ne u'}\sum_{\ell,\ell'}w(\ell/P)w(\ell'/P)
     \sum_{v\bmod t}^{\dagger}
          V_c(A\overline{uv-\ell})\,
                    \overline{V'_{c'}(A\overline{u'v-\ell'})}.                  \tag{1}
\]
\(\dagger\) 表示两逆在各自模数上成立。固定 \(t,u,\ell\)，其一侧只需 \(uv-\ell\) 是模 t 单位（模 u 自动），且 \(\ell,v\) 确定的 \(x=A\overline{uv-\ell}\) 无重复。反向给定
\(x\bmod u=-A\bar\ell\) 和任一 \(x\bmod t\) 单位，都唯一恢复 v。

写 \(h=u\ell'-u'\ell\)。若 \(h=0\)，则 \(u\mid\ell\) 矛盾；同 u 已另付。对任一 \(p\mid t\)，\(h\equiv0(p)\) 固定 \(u,\ell,u'\) 后使 \(\ell'\) 只有一类，反向亦然。故 \( (h,t)>1\) 的两向度均 \(\lesssim NP/T_-\)，因为 \(P\gg T_+\)。对每个 \(t,v\) 在这张二分图上 Cauchy，以八标记稿 (5) 的计重和差能量稿的全部单位点范数，得此并集相对 \(\mathcal Q_0\) 至多 \(\lesssim1/T_-\)；确实
\[
 \frac{C^2}{P^2 S}\,NP=NF C,
 \qquad \sum_{u,t,\ell,v}^{\dagger}|V_c(A\overline{uv-\ell})|^2
                     \lesssim C^2 D_*^2.
\]
没有要求相同 h 的两侧独立抽样。

## 2. 逐素数变换和完整主核

下恒定 \((h,t)=1\)，模 t 写
\[
 \lambda=A n\overline{b u^2},\quad
 \mu=A n'\overline{b'u'^2},\quad
 \Delta=\ell'/u'-\ell/u=h/(uu'),\quad
 \alpha=\ell/u,\quad\alpha'=\ell'/u'.
\]
均以模内逆读。CRT 在 u、\(u'\) 的两份常数相位是
\[
 E={\rm e}_u(-A n\overline{t b\ell})\,
       {\rm e}_{u'}(A n'\overline{t b'\ell'}).
\]
t 侧相位为 \({\rm e}_t(\lambda/(v-\alpha)-\mu/(v-\alpha'))\)。在任一 \(p\mid t\)，令 \(r=t/p,\ a_p=\bar r\bmod p\)，
\[
 z=\frac{v-\alpha'}{v-\alpha},\qquad
 v-\alpha=\frac{\Delta}{1-z},\qquad v-\alpha'=\frac{\Delta z}{1-z}.
\]
这在 \(v\ne\alpha,\alpha'\pmod p\) 与 \(z\ne0,1\pmod p\) 间双射，局部相位为
\[
 {\rm e}_p\left(a_p\,\frac{\lambda+\mu-\lambda z-\mu/z}{\Delta}\right).
\]
记 \(S_m(x,y)=\sum_{z(m)}^*{\rm e}_m(xz+y/z)\)。故局部和为
\[
             K_p-1,\qquad
 K_p={\rm e}_p(a_p(\lambda+\mu)/\Delta)
                 S_p(-a_p\lambda/\Delta,-a_p\mu/\Delta).                        \tag{2}
\]
减去的 1 是 z=1 的真值；零类不在单位逆元和内。这是逐素相乘，不是只从全 t 减去一个 1。完整乘积为
\[
 \prod_{p\mid t}K_p={\rm e}_t((\lambda+\mu)/\Delta)\,
                 S_t(1,A^2 n n'\overline{bb'h^2}).                               \tag{3}
\]
两参数的第一枚在 t 上可逆，故得第一参数 1。因为 \(h\equiv-u'\ell(u)\) 和 \(h\equiv u\ell'(u')\)，与 E 合并后，两实有限相位的号都为正：
\[
 E\,{\rm e}_t((\lambda+\mu)/\Delta)=
       {\rm e}_{ut}(A n u'\overline{b h})\,
       {\rm e}_{u't}(A n'u\overline{b' h}).                                       \tag{4}
\]
(4) 中的逆元只要求 \(b h\) 与 \(ut\) 互素、\(b'h\) 与 \(u't\) 互素，**不**要求 \((b,h)=1\) 或 \((b',h)=1\)。

## 3. 任一缺失坐标的物理范数

为估实际乘积与 (3) 的差，写
\[
   \prod_{p\mid t}(K_p-1)=\prod_{p\mid t}K_p
             -\sum_{1<D\mid t}\prod_{p\mid t/D}(K_p-1).                          \tag{5}
\]
即先把 \(K_p=1+(K_p-1)\) 乘开。每个右端被减项在 \(t_0=t/D\) 的各素数上仍用 (2) **未补点**的 v 和；D 上没有任何相位。因仍乘 E，合回时它恰是 (1) 中保留同一 \(u,\ell,u',\ell', t\)、把 v 改为模 \(t_0\)，而两侧的 x 均改成
\[
       x\equiv-A/\ell\pmod u,\qquad x\equiv0\pmod D,\qquad
       x\equiv A/(uv-\ell)\pmod {t_0},                                         \tag{6}
\]
另一侧对称。\(t_0=1\) 时只有一个 v；\(t_0>1\) 时逆仍要求 \(uv-\ell\) 为该模单位。原 \(1/t\) 前因子不变。特别 (6) **不是**把原 c 上全模的 \(A/y\) 求逆到零，也不是扩大成 \(p\) 个新点。

逐种缺轴，保留 \((h,t)=1\) 与 \(u\ne u'\) 时，两向度仍 \(\lesssim NP\)。由 Cauchy，只需在 (6) 单侧证明
\[
 \sum_{u,t,D>1,\ell,v}|V_c(x)|^2
        \lesssim C^2 D_*^2\left(\frac1{T_-}+\frac{S}{F T_- H}\right).            \tag{7}
\]
w 的有界权已省略，计重如 (6)；每个 t 仅三个 D。为此用该侧两个固定色组的共同表 \(T_1,T_2\)，正如八标记稿 §1 中的 T。因 \((b,c)=1\)，在所有 x 上有
\[
     V_c(x)=\sum_{r\mid t}\frac{\mu_{\rm Mob}(r)}r
          \sum_{a\bmod r} T_1(c,x+a c/r)
                       \overline{T_2(c,x+a c/r)} .                              \tag{8}
\]
有限平均精确检测 \(r\mid n\)。平方用有限 Cauchy 和 Jensen，再用 \(|T_1T_2|^2\le(|T_1|^4+|T_2|^4)/2\)，所以只需一次第四幂。x 的模 u 坐标绝不变。

局部计重：在 \(p\mid t/D\)，原 \(x_p\) 走每个单位一次；在 \(p\mid D\)，只取 0。若 \(p\mid r\)，则 (8) 将该处移为均匀平均，故每个新值的总权分别至多 1、\(1/p\)；若 \(p\nmid r\)，沿用原点。各处由 CRT 相乘。令新点为 \(x_1\)，分 \(D'=(x_1,t)\)。当 \(D'=1\)，D 的每个素因子都必须被移走，故每点权 \(\le1/D\)；\(\ell\) 从模 u 坐标唯一恢复，#573 (1) 的四次界给 (7) 的第一项。

当 \(D'>1\) 时，分段 \(D'\asymp L\)。写
\[
  c_1=c/D'=u(t/D')\asymp C/L,\qquad \xi=x_1/D',\quad (\xi,c_1)=1,\qquad
  D'\ell\,\xi\equiv-A\pmod u.
\]
若只缺一处，另一枚素数仍在 \(c_1\) 内；若全缺，\(c_1=u\)。原 T 在新点就是以模 \(c_1\) 取 \({\rm e}_{c_1}(k\xi\bar s)\)，**仍要求 \((s,c_1)=1\)**，另有 \((s,D')=1\)。后一道门可由固定素数价 \(O_\epsilon(A^\epsilon H)\) 逐点放回共同表 \(T_i^0(c_1,\xi)\)。连同 \(|T_i(c,x_1)|\lesssim S\)，理由与八标记稿 §3 相同：全 k 的 Poisson 代表 \(s r_1=\xi+c_1 j_1\ne0,\ |r_1|\lesssim c_1/H\) 给 \(\lesssim S/H\) 个 \(j_1\)，再读除数；固定 \(s=p q\) 的 p 时 \(q r_1\equiv \xi\bar p(c_1)\)，且 \(T_+c_1/H\ll c_1\)，仅常数个代表。去 \(k=0\) 和 \(p\mid k\)、\(q\mid k\) 用同稿 (7) 的换轴，仍分别给全表 \(\lesssim S\)、固定标记 \(\lesssim H\)。这里仅需 \(c_1\gtrsim N>H\)，不需 \(c_1>S\)。若 D' 两枚都被要求，交集直接逐 k 计。

给定 \(c_1,\xi\)，u 和 \(t/D'\) 由除数恢复；\(D'\ell\) 的模 u 类固定，故有 \(\lesssim1+LP/N\lesssim L/F\) 个整数，再以除数读回 \(D',\ell\) 及 t、\(x_1\)。这里用 \(L\gtrsim T_->F\)；前述局部计重在每标签至多 1，D、r 只常数个选择。于是两份用逐点界，另两份用 **#573 (1) 的 \(m=1\)** 在 \(c_1,\xi\) 的单位表（保留 u 和与 s 的单位门）：
\[
 \sum_{D'\asymp L}|T_i(c,x_1)|^4
 \lesssim S^2\frac L F
  \left[\big((C/L)^2+SH\big)SH+(C/L)^2H^2\right]
 \lesssim C^2 D_*^2\frac{S}{FLH}.
\]
左侧连同原样本标号和移位平均计。末步 \(C/L\gtrsim N,\ SH/N^2\lesssim A^{-.046896},\ H<S\)。合段得 (7)。整个证明先以两侧 Cauchy 处理同一支，再在单侧正平方用 (8)，没有把非单位平均与原八异表逐项取绝对值。

## 4. 尚需估计的精确相关

记 \(\mathfrak H\) 为 (1) 相同的外和及权，限 \((h,t)=1\)，将最内 v 和替换为
\[
 \sum_{s_i,k_i} B\overline{B'}\,
 {\rm e}_{ut}(A n u'\overline{b h})
 {\rm e}_{u't}(A n'u\overline{b' h})\,
 S_t(1,A^2 n n'\overline{bb'h^2}).
\]
保留 §1 两表的全部真实单位门、原帽和八标记全异；此处已作颜色期望、乘回 \(8^8\)。由 (1)–(8)，
\[
 \mathcal Q(U)=\Re\mathfrak H+
 O_\epsilon\left(A^\epsilon\mathcal Q_0
  \left[F^{-1/2}+(1/T_-+S H/N^2)^{1/2}+1/T_-+S/(F T_-H)\right]\right).
\]
在八标记稿的角点代码中，把数组行换成
~~~js
let z=2*h-s;
V.push([z-f/2,z+Math.max(-166050,s+h-2*n)/2,z-166050,z+s-f-166050-h,3*s-1000000]);
~~~
前四个相对指数上界依次为 −.017037、−.016724、−.159316、−.043454；第五项 \(SH/(NP)=S^3/A\) 的指数在 [−.000877,+.000626]，不能一律以 \(|h|>|n|\) 约分。实际 \(0<|h|\lesssim NP\)。目标
\[
       \frac{H^2}{S\mathcal Q_0}\Re\mathfrak H\lesssim A^{-\delta},\qquad\delta>0
\]
仍未证；全缺轴的支付不减少既有 +.006734 主段缺额。
