# 第一盒单素数模短程与 31.16 的真实导子及四环

接 [20:34 的部分模同余交接](./2026-12-17-3116-native-lowpass.md)。保持同一个比较内的真实窗口；不同正量的节省不相加。

- **第一盒。** 另取单素数 \(y=Y_{\rm tag}\) 的完整正投影。主字符以及仅一个互补局部字符坐标改变的部分有界；在 \(|j|\le A^{.130}\) 的短帽，双本原部分也进入预算，整个单 \(y\) 短振幅有保守余量 \(.0012\)。另在单 \(y\) 长帽的双本原真四次比较中，所有重复半素数 \(Q\) 的吸收项已估，保守预算余量 \(.0007\)；四个不同 \(Q\)（可能共享素因子）的真有号循环仍开。未估单 \(y\) 的长帽整体或完全异类的部分。
- **31.16 真三素。** 由原物理线保留整个真实命中矩阵，两个均值及复用并集可付，另由原四中心的共同 Fourier 模式合回全部标签和真增量，\(0<|k|\le A^{.0032}\) 的完整低频段取得保守 \(A^{-.0001}\)；长公共频率的四异时间、八异标记有号环仍是主目标。不是先前逆频低通或行列式 Gram。
- **31.16 真二素。** 在原有理高通完整正平方中，输出导子 \(q\le A^{.4380}\) 的整段有负幂，保守余量 \(.0010\)；高导子上可付中心项，但非零短移的双窗仍未估。这里保留所有实际 \(s\) 的混合，不是把低导子当作原 \(r\) 和的逐项筛掉。

**21:04 分支对齐。** 对端 [晚间交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/a2f86894881c7489eb38772dc225e4024de7a0a4/collab/dot/2026-12-17-evening-proof-handoff.md)：可在原第一正方差保留 \(\ell\) 的真实右素因子，但这不估全段有号项；不将其反推到本页已扩的两标记比较。#478 共同 B 的新实窗拼合不提高既有导子范围，普通高双局部阶仍开。双方不混用这些正量与局部余量。

---

# 31.16 真三素：在一条真实物理线上留下四个中心的有号环

从《全 g 斜率分片及无绕回的双中心矩形》（旧矩形稿）(2) 重启，采用《保留 g 的逆频 Gram》§1 的真实窗口，以及其所列的 Codex (5cde371d12f8a39f4681a1241292b40035bdb077) #306、#417、#517 的书面输入。本稿只在原非零频**线性和**作分解，随后每个分量单独作正比较；不复用《外素坐标的部分提升》的正平方或逆频 Gram 已删的任何频带。下文给出一个原权充分条件，不宣称全异有号环已获节省。

## 1. 同一条物理线，先不去 k 的非单位

固定原格
\[
 (x,y,z,\pi,\eta)=(.166098,.275288,.275554,.499582,.061696)
                  \quad\text{各}\ \pm .000010.
\]
令 \(N=A^y,\ \ell=p_0e\sim P,\ p_0<p_1<p_2\) 为右端无尾支的三枚真素数，\(S\sim p_1p_2,\ F=N/P,\ H\asymp_{\log}NPS^2/A\)。在原第一方差放开 \(\ell\) 后，记
\[
 \begin{gathered}
 u>d=u-g\ell\sim N,\quad 0<g\lesssim F,\quad
 p,b\sim B,\quad q,r\sim R,\quad B\ge R,\quad BR\asymp_{\log}S,\\
 V=S/H,\qquad J=B V,\qquad c_0=ur,\qquad C_0=NR,\qquad X_0=N^2 R.
 \end{gathered}
\]
这里 \(p,b\) 取两份右列中的较大素数，\(q,r\) 取较小素数；V 与 J 为**本稿**的两种物理长度。每行 \(\nu=(u,d,g,r)\)，\(\ell=(u-d)/g\) 已定。行数 \(\lesssim X_0\)，因为 \(u-d\ne0\) 只给除数个 g。\(u,d\) 均为真素数，\(p,b,q,r\) 是四色互异的真素数，所有六枚都不整除 A；四枚右标记的异素门如旧矩形稿在第一方差分开后用独立染色，固定一色模式后按角色取不交素数表，再乘 \(4^4\) 取期望。两份同向差已在原第一方差按共轭交换；不从 g 为负时另行改变标签约束。固定一项实分离模式，需估
\[
 {\cal T}=\sum_{\nu,p,q,b}\alpha_\nu\beta_p\gamma_q\Gamma_{r,b}
       \sum_{k\ne0}\psi(k/H)\,{\rm e}_{c_0 b}(A g k/(d p q))
      \ \ll N^2S^2 A^{-\epsilon}
         \asymp_{\log} H X_0 B V A^{-\epsilon}.                 \tag{1}
\]
各权有界至任意小幂；\(\Gamma_{r,b}\) 可以联合，但不随 \((u,d,g,p,q)\) 变，\(\gamma_q\) 为共同权。这里保留完整紧支光滑帽（可以有对数伸缩），没有删 \(p\mid k\) 或 \(q\mid k\)。记 \(\lesssim\) 允许任意小固定正幂。

取
\[
 0<Y<c_0,\quad Y\equiv A g/d\pmod{c_0},\quad Z=(A g-dY)/c_0,\qquad
 X_j=Y+c_0j,\quad Z_j=Z-dj,\quad dX_j+c_0Z_j=A g .
\]
\(X_j\) 与 \(Z_j\) 均非零，前者由 \((A g,c_0)=1\)，后者由 \((d,A g)=1\)。写 \(D_m(L)={\bf1}_{m\mid L}-1/m\)。加回 \(k=0\) 后 Poisson 给 \(H\sum_{j:p q\mid X_j,\, b\mid Z_j}\widehat\psi(-H X_j/(p q c_0 b))\)，由 \(X_j/(p q)\) 是模 \(b c_0\) 的指定类。若将 \(b\mid Z_j\) 换成 \(1/b\)，恰得 \(\sum_{k':\,\mathrm{all}}\psi(bk'/H){\rm e}_{c_0}(A g k'/(d p q))\)。该式**不是**只含零频：零频抵掉上一处所加的 \(\psi(0)\)，另有 \(k=bk'\ne0\)。

这最后一项对每 b 固定，\((c_0,Y)\) 的真实样本至多 \(X_0\)，重数至多除数级：固定 \(u,r\)，相同样本给 \(g_1d_2\equiv g_2d_1\pmod{c_0}\)，由 \(F N\ll C_0\) 及既约性可读回两者。先在样本 Cauchy，再用 #573 (1) 的 \(m=1,\ s=pq\sim S,\ 0<|k'|\lesssim H/B\)，固定 b 后系数与样本无关；\((s,c_0)=1\) 已由染色及尺度保证。合 b 取三角，相对 (1) 的无省尺度的平方界为
\[
 \lesssim \frac{B^2 X_0(C_0^2+S H/B) S H/B}{N^4 S^4}
       \lesssim \frac{H}{B^2}.                                      \tag{2}
\]
于是只需在原线性式估
\[
 H\sum_{\nu,p,q,b}\alpha_\nu\beta_p\gamma_q\Gamma_{r,b}
     \sum_{j:p\mid X_j}\phi(j/J)\, D_b(Z_j){\bf1}_{q\mid X_j}.          \tag{3}
\]
这里以及下文，原 \(\widehat\psi\) 的实权在 \(j/J,Y/c_0,p/B,q/R,b/B\) 上 Fourier 分离：先取 \(|j|\le J A^\tau\)（固定 \(\tau>0\) 可任意小，尾由快速衰减付任意负幂），各变量光滑，归一化导数只损 \(A^{O(\tau)}\) 及对数伸缩，双侧实轴在零处亦光滑。固定模式提取有界 \(\phi\)，其余各自进入对应权，仍用原记号。可取光滑截尾，涉及 \(\phi\) 求导的地方用有限阶加权包络或先对其它实坐标分离，统一保留 \(A^{O(\tau)}\) 小损。以下在同一 \(\nu,j\) 上保留两次射影，不假定两端独立。

## 2. 在原线性式分别付两个均值

保持 \(p\mid X_j\) 不作中心化。在 (3) 先写 \({\bf1}_{q\mid X_j}=D_q(X_j)+1/q\)，只对含 \(D_q\) 的项再写 \(D_b={\bf1}_{b\mid Z_j}-1/b\)。因 \(\sum_q|\gamma_q|/q,\ \sum_b|\Gamma_{r,b}|/b\lesssim1\)，需处理两类**不同**的单中心，不能把各自的正平方混用。

固定 \(\nu,p\)，令 \(0<U<c_0,\ U\equiv A g/(d p)\bmod c_0,\ W=(A g-d p U)/c_0\)。在 \(p\mid X_j\) 的整条进程上
\[
 X_j=p(U+c_0 i),\quad Z_j=W-dp i,\quad
 j=p i+\Delta,\quad \Delta=(pU-Y)/c_0\in[0,p).
\]
有 \((W,dp)=1,\ (U,c_0)=1,\ |W|\lesssim dp V\)；最后用 \(A F/(N^2 S)\asymp_{\log}V\)。实帽 \(\phi((p i+\Delta)/J)\) 先按 \(p/B,\Delta/p\) 分离，i 方向长度 V，外系数可随 \(\nu,p\) 变化。

**q 均值。** \(D_b(W-dp i)\) 是 \(i\equiv W/(dp)\bmod b\) 的中心。对 i 作 Poisson，零项扣消（整 i 轴的均值项其它频率由快速衰减任付），其余在提取 V 后为 \(1/b\) 乘一张 \(0<|h|\lesssim B/V\) 的表。有限相位为
\[
    {\rm e}_b(h W/(d p))=
       {\rm e}_{dp}(-h W/b)\,
       {\rm e}\!\left(\frac{h W}{b d p}\right).
\]
末因子归一化 \(hV/B,W/(d p V),b/B\) 后实分离，保留 \(-W\) 这一模 \(dp\) 单位样本。固定 r 以保护 \(\Gamma_{r,b}\)；同一模点先按 d,p 的除数分解，再给定 \(g\lesssim F\)，由 \(W u r\equiv A g\bmod dp\) 限定 \(u\bmod dp\) 唯一，所以重数 \(\lesssim F\)。每 r 的 \((u,d,g,p)\) 总数 \(\lesssim N^2 B\)。在该样本集四次 Hölder 后，#573 (1) 取 \(m=2,\ c=dp\sim N B,\ s=b\sim B,\ H'=B/V\)，两份表先在原有限相位中均去零；合 r 只作三角，整个 q 均值相对 (1) 无省尺度的四次方至多
\[
  \lesssim
  \frac{F((N B)^2+B^4/V)}{N^2 B}
           \left(\frac{B(B/V)}{B^2}\right)^2
   \lesssim \frac{F B}{V^2}.                                         \tag{4}
\]

**b 均值。** \(q\ne p\) 故 \(D_q(X_j)=D_q(U+c_0 i)\)。同样提取 V，短表频长 \(\lesssim R/V\)，因子 \(1/q\)，采用
\[
 {\rm e}_q(-h U/c_0)={\rm e}_{c_0}(h U/q)\,
                 {\rm e}\!\left(-\frac{h U}{q c_0}\right).
\]
这次用共同 q 表合 p 和 r。样本 \((c_0,U)\) 至多 \(X_0 B\) 个（计重）；给定 \(u,r,g\) 后 \(d p\equiv A g/U\bmod c_0\)，所以重数 \(\lesssim F(1+B/R)\)。Cauchy 后 #573 (1) 取 \(m=1,\ c=c_0\sim N R,\ s=q\sim R,\ H'=R/V\)，相对平方费用
\[
 \lesssim \frac{F(1+B/R)((N R)^2+R^2/V)}{N^2 R B}
               \frac{R(R/V)}{R^2}
       \lesssim \frac F V.                                          \tag{5}
\]
行权和 \(\beta_p\) 仅在外层 Hölder；(4)(5) 互不引用。两次的实分离都允许同一固定方向 \(\phi\) 分成新的可积模式，但只在**所估均值**内使用，不改变下节真命中矩阵的权。

## 3. 每行的真命中矩阵与全部复用

以下回到 (3) 的同一实模式。固定 \(\nu\)，把满足 \(p\mid X_j,\ b\mid Z_j,\ |j|\le J A^\tau\) 的点记为 \(j_{bp}\)。因 \(2 J A^\tau<bp\) 且两模互素，每个 \(b,p\) 至多一点，无点时下式全置零。有点时令
\[
 M_q(b,p)=\phi(j_{bp}/J)\gamma_q D_q(X_{j_{bp}}),\qquad
 M=\sum_q M_q .
\]
**同一 \(j_{bp}\)** 先由 p、b 两端确定，q 只对这个点的 X 测试；它依赖 \(u,d,g,r\)，不把不同 r 的测试交换。每个固定 p 的 \(p\mid X_j\) 至多 \(\lesssim V\) 点，每点的 b 是非零 \(Z_j\) 的素因子，选择数 \(\lesssim1\)；互换方向同理。每点 \(\sum_q|\gamma_q D_q(X_j)|\lesssim1\) 由非零 \(X_j\) 的除数和调和界得到。故 \(\|M\|_{\rm HS}^2\lesssim B V\)。固定 q 的真命中 \({\bf1}_{q\mid X_j}\) 在固定 p 或 b 时，由 \(2J A^\tau<\min(pq,bq)\) 至多一点，另一标记只有除数级选择；其均值 \(1/q\) 部分每行列和 \(\lesssim V/R\)。由 Schur：
\[
                     \|M_q\|_{\rm op}\lesssim 1.                    \tag{6}
\]
这不是对合 q 后的 M 的同一结论。

两边真实系数向量范数乘积 \(\lesssim B\)，所以 (1) 的余项绝对值
\[
 \lesssim H B\sum_\nu\|M\|_{\rm op}
 \lesssim H B X_0^{3/4}\left[\sum_\nu
                   {\rm tr}(MM^*MM^*)\right]^{1/4}.                 \tag{7}
\]
现在对**同一迹**展开，四个位置依次是
\((b_1,p_1),(b_2,p_1),(b_2,p_2),(b_1,p_2)\)，第二、四位置取共轭，分别带 \(j_i,q_i\)。

先不限制 q，删 \(b_1=b_2\)、\(p_1=p_2\) 或任意两时间相同的并集。若某个 b 或 p 重复，由行列度至多 \(\lesssim B V^2\) 个矩形。若两相邻时间相同，给定第一条命中边，其同一时间上的新标记只有除数级选择，再取剩余顶点用一次度界；对顶同时间则其两标记都由该点的两整数给出。故该并集对**每行**贡献绝对值 \(\lesssim B V^2\)，对 q 施加任何额外相等或不等事件仍成立，因每个位置的 q 绝对权和 \(\lesssim1\)。

对 q 重复事件可先在未删 b、p、j 的完整迹上作容斥，再扣与上一并集的交；上段已控制所有这些交集。不论相邻或对顶，只固定一对相等的 q 位置，其余两位置合为 \(M\) 或 \(M^*\)，由四矩阵迹的 \((\infty,\infty,2,2)\) Schatten Hölder 和 (6)，合计 \(\lesssim R B V\)。任两条**不同**相等边的交或更高交，至多有两个自由 q 标签；每种固定标签用四个 (6) 及行数 B，得 \(\lesssim B R^2\)。以上是恒定多个事件的精确并集，不独立乘各事件上界。总误差为
\[
                     \lesssim X_0(B V^2+R B V+B R^2).               \tag{8}
\]

## 4. 全异四中心仍需有号估计

因此充分条件为
\[
 \boxed{\displaystyle
 \left|\sum_\nu\sum_{\substack{b_1\ne b_2,\ p_1\ne p_2\\
                          j_1,j_2,j_3,j_4\ \text{存在且互异}}}
   \sum_{q_1,q_2,q_3,q_4\ \mathrm{互异}}
      \prod_{i=1}^4
       {\mathcal C}^{\,i-1}
          \Big(\phi(j_i/J)\gamma_{q_i} D_{q_i}(X_{j_i})\Big)\right|
      \ll X_0 V^4 A^{-\epsilon}.}                                   \tag{9}
\]
\({\mathcal C}\) 表共轭。此处四个 q 加两 p 和两 b 为八枚互异标记；r 是**同一行**的第九枚，不能按边独立。硬约束为
\[
 j_1-j_2=p_1 a,\qquad j_3-j_4=p_2 a',\qquad
 j_2-j_3=b_2 c,\qquad j_4-j_1=b_1 c', \qquad
 p_1a+p_2a'+b_2c+b_1c'=0,
\]
四个商都非零、绝对值 \(\lesssim V\)，并保留 \(p_i\mid X,\ b_i\mid Z\) 的原共类。**最大度没有给 (9)**：若把全部中心取绝对值，逐边只得 \(B V^3\) 一类上界；甚至准均匀密度 \(V/B\) 在四环数上也只给临界 \(V^4\)。

百万分子核算如下，保守让两素数尺度独立取端点；(5) 另用 \(B\ge R\)：
~~~js
let G=[];
for(let n of [275278,275298])for(let pi of [499572,499592])
for(let e of [61686,61706])for(let a of [166050,166531])
for(let b of [166050,167492])for(let r of [166050,167492]){
 let s=pi-a,f=n-a-e,h=n+s+pi+e-1e6,v=s-h;
 G.push([v-Math.min(b,r), h-2*b, f+b-2*v, f-v,
         b-2*v,r+b-3*v,2*r+b-4*v,4*b-v-2*(n+b),2*r-v-2*(n+r)]);
}
console.log(G[0].map((_,j)=>Math.max(...G.map(w=>w[j]))));
~~~
最坏依次
~~~
-2586, -161962, -111774, -115862,
-159316, -155228, -151140, -378996, -713980.
~~~
最后两项检查 (4)(5) 容量；(2) 的 \(S H/B=R H\ll C_0^2\) 直接成立。各截断小幂可先按首项留出余量。这里的结论是 (2)、(4)、(5)、(8) 及充分条件 (9)，不是 (9) 本身。

---

# 第一盒 (279′) 的单 y 投影：真短 j、单局部特征变化与双本原余项

本页只在 (279′) 的同一矩阵上另取 p=y 的整份正投影，不把它与 (269′) 的 j 混合。记 y~Y，w=ξu~W₀=XR，c=pw~C，D=GR，V=RH，K=C/V=N/H，L=R/H，B=KL。q=(s,t) 是有序对，在字符参数中 q 表示 st。所有三枚模素数分居不同段，s,t 为不同真素数且原有 (st,c)=1。以下的原班输入是 (281′)–(292′)、(298′)、(304′)–(313′)、真第 578 篇式 (1)。设 b_j=b_{u,c}(j)。除整帽外，也可取 b_j 乘一个共同光滑短帽，支在 |j|≤2J，在 |j|≤J 等于 1；记这一份 b_j^J。D 仍是整窗，绝不将 (288′) 右边的 D 擅自换成 J。

**结论。** 对任意这样一份真帽，单 y 变换内的 χ_y 主特征，以及 ψ_{ξu} 对中任一局部坐标保持不变的整个有号并集，都可付。对 J=A^.130 的短帽，两坐标都改变的真本原 η 项也可付；合起来，同 y 的整份短振幅正平方满足
\[
 \sum_{\xi,p,u,s\ne t}\sum_{\lambda(p)}^*
 \left|\sum_{\substack{jW\equiv\lambda(p)\\(jW,c)=1}}
 b_j^J a_{st}(W)\operatorname{Kl}_c(AjW\bar q)\right|^2
         \lesssim C^2 R^2 A^{-.0012}.                         \tag{314′}
\]
这里 .0012 保守地兼顾旧 (287′) 的余量；新的双本原核心本身为 −.002016 的软损前上界。原同 y 正范数可按三角转向互补光滑长帽，该帽 |j|≤A^.130 时消失。没有删掉全 (279′) 中的短 j，也没有证明同 y 的长 j。

## 1. 单 y 的同表变换和主 χ

在 λ 单位的正平方中才能用 Weil 去掉同类上的 Kl_p(Aλ/ (w²q))，保留 Kl_w(AjW/(p²q))。沿 (282′) 在各正平方内补两坐标轴，每轴费用每对 s,t 至多 (1+DH/p) R H≪C。先在单位 W 上单取 ℓ=0；(283′) 的算子范数对 w 由两个真素数的 CRT 张量积得到，q 的每个 w 单位类有至多 ≲R²/w 个有序表示（整数 st 及除数界）。和旧证明同得每 c 费用 ≲R² L⁻²(1+DV/C)R V。对 ℓ≠0 的整表除 1/L 后记 U(α)=∑_{ℓ≠0} ω_ℓ e(ℓα)。先在 λ 单位内补 (W,w)>1，W≠0：若 r|w 为素且 r|W，则 Kl_w 的平方 ≲1/r，按非零 j(W/r) 的除数重数、其一个模 p 类的占位，该段每对 ≲r⁻¹(1+DV/(p r))R V/r；已用 |U|≲L 抵销 1/L。这些均比 C 小固定幂。再只在此正量中补 λ=0，W 可为任意整数，本来 (j,c)=1 不变。共同模式分离、整 W Poisson 和 r 的 Parseval 与 (298′) 完全同序，结果 V²/(cL²) 乘
\[
 \sum_{r(p)}\left|\sum_{\substack{(j,c)=1,\ h(c),\,(h,w)=1\\
                          h\equiv w r j\ (p)}}
   b_j F_q(h)\,{\rm e}_w(Aj\overline{p q h})\right|^2,\qquad
 F_q(h)=\sum_{\ell\ne0}\omega_\ell\sum_{a\in\mathbb Z}
              f(V(h/c+a+\ell\bar t_s/s)).                         \tag{315′}
\]
只在各个 ℓ 的真升窗 |h+cℓβ|≲K 使用长度 K，β=bar t_s/s，K≪p,w。r=0 每 ℓ 至多一个 h，费用 ≲L²DR，相对 B² 至多 −.0265。r≠0 使 h 在 c 上为单位。用全 χ(p),ψ(w) 的 Dirichlet 变换，记
\[
 A_{\chi,\psi}=\sum_{(j,c)=1}b_j\chi(j)\psi(j),\quad
 a_{\chi,\psi}=w^{-1/2}\tau_w(\bar\psi)\psi(A\bar p)A_{\chi,\psi},
 \quad Z_{\chi,\psi}(q)=\psi(q)\sum_{h(c)}^*\chi(h)\psi(h)\bar F_q(h).
\]
精确单位 r 正量为 w/[φ(w)²φ(p)]·∑χ |∑ψ a_{χ,ψ} overline{Z_{χ,ψ}(q)}|²；对本原或非本原 ψ 都由单位群 Fourier 得，无须假定 Gauss 模长相同。

χ=1 可直接从 (315′) 的单位 r 平均取主列。令 T(z)=∑_{(j,c)=1}b_j e_w(jz)。利用原 g 帽而非任意 b，有
\[
                   \sum_{z(w)}|T(z)|\lesssim w+D\lesssim w.       \tag{316′}
\]
事实上对 d|c 作 Möbius 后写 j=d k。固定 g 的帽为共同光滑函数在 k/M 上取值，M≈min(J,D)/d，整帽取 D/d；余实参在紧段，Schwartz 常数一致。平移频率是 d bar u_g/g + d z/w。Poisson 后任一固定高阶绝对包络为 O(M) 乘 ∑_m (1+M|m-d bar u_g/g-dz/w|)^−a。z 与 m 一起是间距 (d,w)/w 的整格、重 (d,w)，故合 z 至多 O(w+M(d,w))，M<1 时也成立。总合 g⁻¹ 仅常数级，d|c 仅有限项；从而 (316′)。各 ℓ 的 h 真窗长度 K<w，在 w 上不重，h↦A/(p q h) 在单位群为置换。故 χ=1 的每对正平方 ≤L²(w+D)²/φ(p)，与 B² 相比至多 2(.150050+.200060)−.259950−2(.409900−.172660)=−.034210。没有给非主 χ 使用此逐行结论。

## 2. 共同局部特征坐标怎样转回已估的正量

取 w0=ξ 或 u、v=w/w0，写 ψ=αβ，α mod w0，β mod v。在 χ、α、q 各自固定时，保留 β 的整份有号和。令 p′=p w0，χ′=χα；以上式在 (p′,v) 的相应定义加上撇。Gauss 的 CRT 精确给
\[
 a_{\chi,\alpha\beta}
 =\frac{\tau_{w0}(\bar\alpha)}{\sqrt{w0}}\,
   \alpha(A\overline{p v})\,a'_{\chi',\beta},\qquad
 Z_{\chi,\alpha\beta}(q)=\alpha(q)Z'_{\chi',\beta}(q).              \tag{317′}
\]
因为 τ_w(bar α bar β)=bar α(v)bar β(w0)τ_{w0}(bar α)τ_v(bar β)，即使 α 或 β 主也正确。未加 Gauss 因子的归一 w/[φ(w)²φ(p)] 除以 v/[φ(v)²φ(p′)] 恰为 w0/φ(w0)。故合 χ、α 后，整块正量是 (p′,v) 同一 (315′) 的单位 r′ 正量（按每个 χ′ 的谱分量乘 |τ_{w0}(bar α)|²/w0≤1 及共同比 w0/φ(w0)）。若只留 χ≠1，仍可在这些整块正量中补全 χ。这里原 q 始终要求 (q,c)=1，不能用 Kl_{p′} 可能很小的原投影直接除法。

为证明该 **去掉 Kl_{p′} 的完整正量** 已估，逐项核对 (281′) 及 (287′) 证明。当 ℓ≠0 的共同实帽 w₁(W/V)U(Wβ)/L 固定时，那两篇在去掉 Kl_{p′} 后的各节确实还对 (W,c)=1、λ∈(Z/p′)× 给了该幅度的界；(287′) 沿原固定 ξp 对 u 平均，(281′) 逐 c。两篇对 j 的外筛和共同短帽也适用；(288′) 用整个真帽上界。现在要回到我们从 *全* λ,W Poisson 所得的单位 r′，还不可直接借此界，须另补非单位输入。若 r|p′ 是素且 r|W，W≠0，可取 W=rk，λ/r 限 j k 的一个模 p′/r 的类。除数合并及 Cauchy 后，任何允许的这一支，合 s,t 并除 R² 的费用至多
\[
             \lesssim (1+DV/p′)\,\frac{R V}{rL}.                   \tag{318′}
\]
理由是非零整数 jk 在上述类占位 ≤1+DV/p′；逐 j 的平方权合 ≲R，余为 L⁻²∑_{0<|W|≲V,r|W}|U(Wβ)|²。在非负式补全 t 后，固定非零 W 且 s∤W 时，bar t_s 是模 s 完整逆元、重 O(1)，故合 t 花 O(s L)；s|W 仅除数个真 s，各粗花 O(R L²)。合 s 总 ≲R² L。这只给一次 1/L，不把两频拆开后再索取平均。最紧 p′=ξp,r=ξ 的 (318′) 除 C 指数不超过 (.247820+.372720−.409900)+.200060+.372720−.149950−.027155−.609715=−.003400。另一 p′ 或较大 r 更小。若 (W,p′)=1 但 v|W，则 |Kl_v(0)|²=1/v，类中占位 ≤1+DV/(p′v)，同法更强（即使用 |U|≤L 亦足）；W=0 的 λ=0 列费用 ≲DR/v，亦足。交叠按正量的有限三角处理。因此全 λ,W 的正量有同阶界，做 Poisson、只留单位 r′ 为下降，再用 (317′)。这补足两个先前原投影不直接包含的非单位输入。

从而在 (315′) 的单位谱平方展开中，χ≠1 且 ψ,ψ′ 的 α 相等那一整和是已付的正量。对另一因子同理。两种相等的交是 ψ=ψ′ 的正对角，不是双主特征。这个对角本身 ≤任一上述整块的界并非自动成立，须另估：|a|≤|A|，添全 χ，乘法正交后限制 jh≡j′h′(c)，每 j,j′ 及两 ℓ 的 h、h′ 窗中至多 ≲1+K(j,j′)/max(|j|,|j′|) 对，因 DK≪C。按 (300′) 的同一调和除数和，费用 ≲L²R(D+K)，适用于合成 w。于是两局部相等的有号并为两整块之和减此同一对角，可绝对控制。还剩 η=ψ bar ψ′ 在 ξ,u 均非主，即 η 本原 mod w。

## 3. 双本原 η 的真实二次 Gram，及短 j 的增益

只在 χ≠1、η 本原的区域记
\[
 {\cal G}_c=\frac1{\varphi(p)}\sum_{\chi\ne1}\sum_{\psi,\psi':\,\psi\bar\psi'\ {\rm primitive}(w)}
    \left|\sum_q Z_{\chi,\psi}(q)\overline{Z_{\chi,\psi'}(q)}\right|^2 .
\]
这里 q 可取完整原素数对；若 u|q，所有 Z 都按 Dirichlet 单位延拓为零，p,ξ 与 s,t 在不同段。光滑实模式的外权已在正平方阶段扩大到完整原段，未从有号子和内删去任意 q 权。断言
\[
             \sum_{\xi,p,u}{\cal G}_c
                \lesssim Y W_0\cdot W_0^2 R^2 B^2 .                 \tag{319′}
\]
沿 (307′) 令 z=h/h′，C_η(z)=∑_{q,v(c)}^*η(qzv)overline{F_q(zv)}F_q(v)；平方和精确等于 φ(w)∑_{η primitive}∑_{z(c)}^*|P_p C_η(z)|²。P_p 在固定 z_w 后减 z_p 的单位均值。这正是公共 χ 的正交，不能提前拿掉。双 Fourier 如 (308′)，得
\[
 C_\eta(z)=p\tau_w(\eta)\eta(zp)V^{-2}
   \sum_{n,m}\Lambda_\eta(n,m)\bar\eta(nz+m)
                             (1_{p\mid nz+m}-1/p),
\]
其中 Λ_η 完全照 (308′) 定义，保 η(st) 与两个共用的 U。因为 η 在 w 两地均本原，|τ_w(η)|²=w，即使 nz+m 非单位也按 bar η=0 精确成立。

写 (n,m)=b v，v 为有向本原整数对，不再包括 (0,0)。记 T_{d,η}(v)=∑_{b≥1} bar η(db)Λ_η(dbv)，E_{d,η}=∑_v|T_{d,η}(v)|²。P_p 杀掉所有与 z_p 无关之项；当 p|b 时整局部因子 1−1/p 为常数，余只留 (T_{1,η}−T_{p,η})(v) bar η(n₀z+m₀)D_p(z,v)，D_p 是 (309′) 的射影去均值核，再施 P_p。η(zp) 不依 z_p。各自平方可用三角。扩两枚 w 素数的 z 到射影线，每地非主字符在两个不同比例线性式上的列正交（见 (310′) 前的换元），故费用 w，按同一射影类 [v]_w 分组。每类在指数 w 的整数格内；固定 w,η，合 p 层对 d=1 的项用 (310′) 的一素数版本、把固定类的 η 比例吸入系数，V²/w≪Y²，给 ≲Y E_{1,η}。d=p 时 |v|≲V/p，(V/p)²≪w，故每个 [v]_w 类同向最多正负二项；固定 p 后 D_p 列在全射影线的平方范数 ≤1，不花 p，给 ≲E_{p,η}。型如 P_p 的收缩始终先用在单位群内再扩方范数表达的各行。综上：除去前因子 pτ/V² 后，合 p,z 的内平方和 ≤w(Y E_{1,η}+∑_{p~Y} E_{p,η})。

最后固定 d=1 或 d=p，按 (312′),(313′) 径向法对 w=ξu、η 本原共同施第 578 篇式 (1)。每个 w 至多一种原分解；Λ,T 除字符外不依 w，故可正扩大为全部模 ≤O(W₀) 的本原特征。对 b~T,Z≈V/(dT)，(b,st)=1 用既约 b/(st)，大筛常数 W₀²+R²T，系数平方和 ≲T R²L²(Z+L)²；同一 q 的两种次序按两项 Cauchy。W₀²≫R² L² 且 V/d≫L²，对所有 T 的比 (1/T+R²/W₀²)(1+L/Z)²≲1。同 s|b 或 t|b 时仍如 (312′) 合被约去的一枚素数，损失 L²/T≪1。得到 ∑_{w,η} E_{d,η}≲W₀²(V/d)²R² L²。p 的 d⁻² 足以合 p。再乘 φ(w)(p√w/V²)² 及上述 wY 得 (319′)。没有声称 w/B≤1，整 j 窗由此仍差约 +.085。

对于短帽，D<w，乘法正交给每 χ 的 ∑ψ|a_{χ,ψ}|²≤φ(w) S_{u,J}，S_{u,J}=∑_{|j|≤2J}|b_{u,c}(j)|²。先在同 χ 的真实 Gram 作 Hilbert–Schmidt，再合 χ，以 (319′) 和外 c 的 Cauchy 得双本原总费用 ≤(∑_c S_{u,J}²)^½(∑_c G_c)^½（绝对常数）。对每个固定原 d₀=ξp，J 只用于支撑基数，Hölder 两次：
\[
 \sum_{u\sim R} S_{u,J}^2
 \lesssim J^{3/2}R^{1/2}
          \Big(\sum_{u\sim R}\sum_j |b_{u,c}(j)|^8\Big)^{1/2}
 \lesssim R\, (D/G)^2(J/D)^{3/2}.
\]
最后是 (288′) 对整 D 的原法，D/G≈R；没有主张短窗八矩本身多省 J/D。合 d₀，整 (315′) 的双本原费用相对 YW₀ R² B² 至多
\[
               \frac{W_0}{B}(J/D)^{3/4}.                            \tag{320′}
\]
D≥A^{.047160+.199815+o(1)}（(275′) 的原主倍段；log 伸缩可入软损），W₀/B 的上指数 ≤.150050+.200060−(.409900−.172660)−.027155=.085715。代 J=A^.130 得 .085715+.75(.130−.246975)=−.00201625。合 (316′)–(318′) 及 (287′) 的余量，取总软损足够小即 (314′)。

长帽仍有两个局部比率同时非主的真实有号项；要用四阶必须估同一 χ 的 Schur 掩膜自伴矩阵在 q 上的四次迹，不能把两个模素数各自独立四次后相乘。本页不对该四阶作闭合主张。

数值出处说明：(275′) 后对 G 的实际下端为 .047215，.047160 原是另一个 U 的下端；本页 (320′) 只用了较松且由 .047215 立即推出的 G≥A^{.047160+o(1)}，未用 U 代替 G。用较强端点会再多省 .00004125。

---

# 单 y、双本原 η 的真四次：所有重复半素数 Q 的闭合账

沿 (314′)–(320′)，p=y~Y，w=ξu~W₀=XR，c=pw，B=KL，q=(s,t) 是有序的原相异素数对，Q=st 是其无序半素数积。仍只论 (315′) 的 χ(p) 非主、ψ/ψ′ 在 ξ,u 两地同时非主的有号项；此前已付的单坐标正块与此相加。以下允许全 j 或其长帽，但绝不改成 (269′)。写
\[
 \langle T\rangle=C^{-1}\sum_{\xi,p,u}\varphi(p)^{-1}\sum_{\chi\ne1} T(c,\chi).
\]
令 v_q=(Z_{χ,ψ}(q))_{ψ(w)}，P_q=v_qv_q^*；Δ_ξ,Δ_u 分别是按 ψ_ξ、ψ_u 相等保留块的压缩，Δ=Δ_ξΔ_u 为对角。A_q=(I−Δ_ξ)(I−Δ_u)P_q 是自伴，不要求半正定。Γ=∑_q A_q，A_Q=∑_{q:st=Q}A_q，两序最多。我们证明真实的重复行估计，并由此把真四次的充分条件改成 **四个不同的半素数积 Q**、但共用一个 χ 的有号循环。没有假设不同 Q 的八枚素数都不同。

## 1. 真实 q 行标记的字符四次

有
\[
             \big\langle\sum_{q,\psi}|Z_{\chi,\psi}(q)|^4\big\rangle
                          \lesssim W_0 R^2 B^2 .                      \tag{321′}
\]
正扩至全 χ、ψ，即全模 c 的字符，去 q 相位不影响。对每个 ℓ 真窗，F_q(h)≠0 意味存在整数升，使
\[
      n=s(h+ac)+c\ell\bar t_s,\qquad
      |n|\lesssim sK,\quad t n\equiv c\ell\pmod s,\quad
           n\equiv s h\pmod c,\quad (n,c)=1 .
\]
在 (321′) 原有 (st,c)=1，s 为单位。因 sK<c、L<s 皆有定幂余量，n 决定 h 模 c，也由 t n/c 模 s 唯一决定短 ℓ；反过来一份非忽略的 h 至多一个 n（不同真实 ℓ 的中心在模 c 上相距至少 c/s≫K）。n=0 不出现。每份系数模长 ≲1；可对 Schwartz 尾用预定小幂伸缩后统一吸收。K=c/V 在 (315′) 的真窗可用整倍段的统一上界 ≲C/V，这里只做非负**计数**，绝不把它替进相位；ω_ℓ 也只取其统一模长上界。

全字符正交给 c|Dₙ=n₁n₂−n₃n₄。若 Dₙ=0，在每个固定 c,s,t 的原 n 表（大小 ≲B）内，非零整乘积的除数重数给 ≲B²；这部分不以 c 的除数数目计。若 Dₙ≠0，先定 s 及 λ=t/c 模 s 的非零类。把每份 n 扩为共同表
\[
            0<|n|\lesssim R K,\qquad
     \lambda n\bmod s\text{ 有一个 }0<|\ell|\lesssim L\text{ 的代表}.
\]
此表至多 O((1+K)L)≲B，与 t、c 无关。四份 n 定后，c|Dₙ 只给除数个 c，因非零整数 Dₙ≪(RK)²，每个 c 因不同尺度下的真素数分解唯一；此刻 t≡cλ(s) 只有 O(1) 个可能。合 s、λ、四个 n 即 ≲R² B⁴；比 C R² B² 的预算少 B²/C≪1。这是同时用 λ 的原真 q 计重，不按每个 c 任取残余小窗。恢复 χ、ψ 的归一留下一个 W₀，即 (321′)。

## 2. 同一 χ 的二次、包括非本原的非对角

记 P=∑_q P_q，Off(P)=P−ΔP。我们需要全非对角的界（尽管 Γ 的掩膜只保双本原），而不能拿 (319′) 直接当作全非对角：
\[
                     \langle\|{\rm Off}(P)\|_{\rm HS}^2\rangle
                           \lesssim W_0^2 R^2 B^2 .                 \tag{322′}
\]
双本原 η 由 (319′)。若只有 v∈{ξ,u} 侧比率非主，另一素数 w₀=w/v 上的 α 相同，p′=p w₀。Z_{χ,αβ}=α(q)Z′_{χα,β}，在原 q 单位集里公共相位消失。χ,α 合为 χ′ mod p′ 且 χ′非主；从原 1/φ(p) 化为平均 χ′ 时多 φ(w₀)≲w₀。以下数值中的 v,w₀ 也表其各自尺度。在 β≠β′的方差中可先把 q 写成全不同素数对减去原排除的，而不是从有号 Gram 中单调扩大。v=u 时新增 q 含 v 自动给零；v=ξ,w₀=u 时要处理 u|st 的 O(R) 个例外。

对于暂时的全 q，在余模 v 的非主 η 上用 (306′)–(313′) 的原证明，p′ 有两枚真素数 p,w₀，得到每 c 平均 χ′非主的总 HS² 在合 c 后除 C 至多
\[
          \lesssim v^2 R^2 B^2\,\big(1+R^2 L^2/v^2\big).
\]
说明参数变化：固定 v 与 η 后，V²/v≪(Yw₀)²。若仅剩一枚层 T∈{Y,w₀}，另一 T′ 满足 1+V²/(vT²)≪(T′)³；若径向 d 为一枚 p′ 素数且余层未取，(V/d)²≪(p′/d)³。两枚都整除径向 b 不出现，因 p′≫V。故 (310′),(311′) 的层账不变。合真 v 的本原字符时对 b~T、Z≈V/(dT)，(312′) 的比率 (1/T+R²/v²)(1+L/Z)²≲1+R²L²/v²，因 d=1,p,w₀ 时 L²≪V/d。被约去 s 或 t 的非互素 b 项，比率 ≲(1+T/v²)L²/T≪1（T≳R）。这是实际损失而非沿用 v²≫R²L² 的旧参数。T_{d,η} 确实在固定 v 时与两个 p′ 素数无关。故乘 w₀ 后的相对 (322′) 费用 ≲v/W₀+R²L²/(vW₀)≲1，后项最紧 v=ξ，仍有约 .045 的指数余量。

例外 q 只在 v=ξ、w₀=u 的全 q 比较中；其 z′_q=(Z′_{χ′,β}(q))_β 取同一个 F_q，哪怕 s=u 也有每个 h 至多一个 ℓ 窗、∑_h |F_q(h)|²≲B（这点不需要 s 在 c 为单位）。每 ℓ 窗长 K>v，同一 v 单位类的 h 有 ≲LK/v 个，于是 ∥z′_q∥²≲B²。另一面全 χ′、β 正交给 avg_{χ′}∥z′_q∥²≲v B。故
\[
 {\rm avg}_{\chi'}\left\|\sum_{q\ {\rm exc}}z′_q(z′_q)^*\right\|_{\rm HS}^2
 \le O(R)\sum_{q\ {\rm exc}} {\rm avg}_{\chi'}\|z′_q\|^4
                      \lesssim R^2 v B^3 .
\]
此处可扩全 χ′，不从小的原 Kl 除法。归一再乘 w₀ 后相对 (322′) 为 B/W₀≪1。以上分别估同一频对的绝对平方，全 q 减例外只需两项不等式，即 (322′)。

## 3. 行内自碰及真正的非交换二次方差

由 ψ 正交，∥v_q∥²≲W₀ B m_q，其中可取
\[
 m_q=1+\#\{0<|d|\lesssim L:\ \|d p\bar t_s/s\|\lesssim K/w\},
 \quad m_q\lesssim L,\qquad
 \sum_q m_q^4\lesssim R^2 E,\quad E=1+L^4(K/W₀+1/R).              \tag{323′}
\]
确实每对 ℓ,ℓ′ 的 h,h′ 窗若在 w 模上相交，则其中心差除 w 后的距整数值如式；每 ℓ 窗小于 w，合计至多 O(K) 对。给定 s,d，合 t 的剩余类至多 O(1+sK/w)，因为 p,d 均为 s 单位；用计数的四次 ≤O(L³) 乘一次，再合 s 即得。K 是统一尺度，常数及尾照前。没有把 β 当作与 q 独立的随机角。

令 T=∑_q m_qP_q，T₂=∑_q m_q²P_q。利用 <v_q,v_q′> 的绝对平方非负及 2m_q m_q′≤m_q²+m_q′²，
\[
 \|T\|_{\rm HS}^2\le {\rm tr}(T_2 P)
 \le \|\Delta T_2\|_{\rm HS}\|\Delta P\|_{\rm HS}
                   +O(L)\|T\|_{\rm HS}\|{\rm Off}(P)\|_{\rm HS}.
\]
最后因 0≤T₂≤O(L)T 在半正定序中，故 ∥T₂∥_{HS}≤O(L)∥T∥_{HS}。对角项逐 ψ 在同一 q 行 Cauchy：∥ΔT₂∥_{HS}²≤(∑m_q⁴)∑_{q,ψ}|Z|⁴，∥ΔP∥_{HS}²≤O(R²)∑_{q,ψ}|Z|⁴。由 (321′),(322′)，Young 吸收后
\[
 \langle\|T\|_{\rm HS}^2\rangle
     \lesssim W₀ R^4 B^2\sqrt E+L^2 W₀^2 R^2 B^2 .
\]

不要求 A_q≥0。因 A_q=P_q−Δ_ξP_q−Δ_uP_q+ΔP_q，任意向量的四项 Cauchy 与各投影块半正定给
\[
 \sum_q A_q^2\ \preccurlyeq O(W₀ B)
       (I+\Delta_\xi+\Delta_u+\Delta)T .
\]
每块正阵的平方 ≤∥v_q∥² 乘该块，∥v_q∥² 用 (323′)。每个 Δ 都是 HS 收缩。又每 Q ≤2 个 q，使 ∑_Q A_Q²≼2∑_q A_q²。记 S=tr((∑_Q A_Q²)²)，半正定序的 HS 单调性给
\[
                   \langle S\rangle
       \lesssim W₀^3R^4 B^4\big(\sqrt E+W₀L^2/R^2\big).             \tag{324′}
\]
这是同一 χ 的真实非交换二次方差，不是把两个局部素数各平均后相乘。

## 4. 四个不同 Q 以外可吸收，不把售出的轴误算成四次整体

写 T₄=tr Γ⁴≥0，定义真实有号和
\[
 D_4={\rm Re}\sum_{\substack{Q_1,Q_2,Q_3,Q_4\\{\rm pairwise\ distinct}}}
     {\rm tr}(A_{Q_1}A_{Q_2}A_{Q_3}A_{Q_4}).
\]
整个和按反序共轭，取实部仅表明单侧。分划格容斥（或对六条相等事件有限次容斥）给
\[
              |T_4-D_4|\lesssim (S T_4)^{1/2}
                                      +S^{3/4}T_4^{1/4}+S .         \tag{325′}
\]
其中每项都是强制若干相等、其余自由求和后的整字，不能对未知的四个不同 Q 先取绝对值。若仅强制一双邻边相等，就是 tr((∑A_Q²)Γ²)≤√(S T₄)；对边相等时用 |tr(A_QΓ A_QΓ)|≤tr(A_Q²Γ²) 后同理。两双配对也分别直接或用 |tr(A_Q A_Q′ A_Q A_Q′)|≤tr(A_Q²A_Q′²)，总 ≤S。四重相等有 ∑tr A_Q⁴≤S。三重与一自由为 ∑tr A_Q³Γ；以 (A_Q²)_Q 和 (A_QΓ)_Q 在 HS 直和作 Cauchy，得 ≤(∑tr A_Q⁴)^½[tr((∑A_Q²)Γ²)]^½≤S^{3/4}T₄^{1/4}。反复相等按上述分划计，不把任何交叉重复当独立符号。

所以 T₄≤2D₄+O(S)（Young 使右边涉及 T₄ 的项总系数 <1/2）。当前剩余的严格充分条件为
\[
             \langle D_4\rangle \ \lesssim\
                   W₀^3 R^4 B^4\big(\sqrt E+W₀ L^2/R^2\big).        \tag{326′}
\]
只需总体有号上界，不要求各 c,χ 的绝对值。若有 (326′)，(324′),(325′) 即给相同的 ⟨T₄⟩。回 (315′)，∑ψ|a|²≤φ(w)R，谱算子范数 ≤T₄^{1/4}，跨 c、χ 用 Hölder，双本原项相对总预算 ≤R⟨T₄⟩^{1/4}/(R² B²)。式 (324′) 的两个归一因子分别是
\[
           \frac{W₀^{3/4}}B E^{1/8},\qquad
           \frac{W₀}B\sqrt{L/R}=\frac{H^{3/2}}Y .
\]
W₀^{3/4}/B 指数 ≤−.0018125；以 (272′) 用过的松上端 log_A L≤.02790，故 log_A K≤.410100−(.199815−.02790)=.238185，W₀≥A^{.349765}，从而 E≤A^{.000020+o(1)}。第二项 ≤1.5·.172660−.259950=−.000960。选择总软损足够小时两者均可留 .0007。这个净余量属于已控制的同 χ 重复 Q **吸收项**及 (326′) 的预算，不是四个不同 Q 已获此界；真双本原四循环、整个长同 y 和第一盒均未闭合。

---

# 31.16 真二素：有理高通的全低输出导子与同平方双短窗

沿二素 d-Poisson 高通稿 (2)–(7)，不改第一次方差、不移用其它比较的对角。用 $c\asymp C=NS$、$N=PF$、$J=aFS=aC/P$、$AFH\asymp_{\log} C^2$、$B=A^{.015}$。$a\le A^{\epsilon+o(1)}$ 且 $(c,Aa)=1$；并不要求 $(a,A)=1$。$e_m(z)=e^{2\pi i z/m}$。下文所有 $\lesssim$ 可损充分小的固定幂；先固定净余量，再选各伸缩及 $\epsilon$。真大素数 $s\asymp S$ 不整除 $Ac$，$\beta_s$ 是原共同权，$|\beta_s|\lesssim1$，$H\ll S$ 有固定幂间隔，$\psi$ 是原分离 Schwartz 帽。$M_B$ 和高通稿中已付的线性、第一次方差步骤不变。

## 1. (4) 的真有理窗，一开始保留 $p\nmid c$

为吸收原来的 $\bar a$，将原高通稿 (2) 变换后的 $L_c(x)$ 写作
\[
 L_c(x)=\sum_s\beta_s\sum_{k\ne0}\psi(k/H)
       S_c(A k\,\overline{a s},x),\qquad
 S_c(b,x)=\sum_{v(c)}^* e_c(b\bar v+xv).
\]
这相当于在原 $L^{\rm old}_c(x\bar a)$ 中换 $v_{\rm old}=a v$，不是置换取样点改变其真窗。以 $x$ 的任意整数代表定义
\[
 W_c^-(x)=\sum_{\substack{p\in\mathcal P\\p\nmid c}}
       \sum_{1\le\lambda<p}\sum_{j\in\mathbb Z}
                    w((x+c\lambda/p+cj)/J).
\]
原 (4) 就是 $\mathcal E^-=\sum_{c,x(c)}W_c^-(x)|L_c(x)|^2$；因为 $p\nmid c$ 时原整频 $m=px+c\lambda+pcj$ 与 $p\nmid m$ 的实窗一一对应。$W_c^+$ 用全部 $p$ 的同一公式，仅指高通稿 (6),(7) 的完整非负扩张 $\mathcal E^+$。两者的比较基数都是 $a C^2 N S^2$。本节以后的低导子估计对 $\mathcal E^-$ 本身成立；单独指出也对 $\mathcal E^+$ 成立，绝不在孤立 $r\ne0$ 或 $s\ne t$ 上扩 p 表。

所有真分数 $\lambda/p$ 既约；不同者在圆上间距 $\gg B^{-2}$，对于同一 $p$ 也成立。$J A^\epsilon/c\ll B^{-2}$，故任意 $c,x$ 同时至多命中一个 $(p,\lambda,j)$ 的有效窗。此论不需 $p\nmid c$，只用圆上**实**有理数间距，不用在模 $c$ 取 $\bar p$。截外依 Schwartz 衰减及所有量的固定多项式界可取任意负幂，故 $0\le W_c^\pm(x)\lesssim1$，且 $W_c^\pm(0)$ 可忽略。若事先使用允许的紧支大帽，必要的小幂直接留在宽度内。

## 2. 真 Kloosterman 行的导子分拆

令 $q=c/(x,c)$，$d=c/q$，$x=d y$、$y\bmod q$ 为单位。先设 $q>1$。写 $d=d_0d_1$，$d_0$ 含 $d$ 中所有其素基整除 $q$ 的完整素幂，$(d_1,d_0q)=1$。取 $a_*=A\overline{as}$，为模 $c$ 单位。由 CRT
\[
 S_c(a_* k,d y)=c_{d_1}(k)\ S_{d_0q}(a_*k\bar d_1,d_0y).
\]
这里 $c_m(n)$ 是 Ramanujan 和，与单位乘子无关。后一个和若 $d_0\nmid k$ 则为零：逐个 $\ell^b\Vert d_0,\ \ell^t\Vert q$ 有 $b,t\ge1$，若 $v_\ell(k)=i<b$，取出 $\ell^i$ 后剩余模幂 $\ell^{b+t-i}$ 至少平方，逆相位的系数是单位，线性相位的系数被 $\ell$ 整除。将单位变量按模低一阶的彼此平移求和即为零。若 $d_0\mid k$，两参数都可除 $d_0$，模 $d_0q$ 单位降至模 $q$ 的每个单位有恰 $d_0$ 个原像（$d_0$ 的每个素基在 $q$ 已有），得到 $d_0 S_q(a_* (k/d_0)\bar d_1,y)$。展开
\[
 c_{d_1}(k/d_0)=\sum_{e\mid(d_1,k/d_0)} e\,\mu(d_1/e).
\]
注意 $e$ 本身**不必平方自由**；在 $\ell^\nu\Vert d_1$ 上非零项要求 $v_\ell(e)=\nu$ 或 $\nu-1$，相应 $v_\ell(d_1/e)=0$ 或 1。令 $h=d_0e,\ v=d_1/e=d/h$，故 $(v,q)=1$ 且 $k=h k'$. 得到原行的等式
\[
 L_c(dy)=\sum_{e\mid d_1}h\mu(v)
   \sum_s \beta_s\sum_{k'\ne0}\psi(h k'/H)\,
        S_q(A k'\overline{a s v},y).                       \tag{1}
\]
$s$ 的 $(s,Ac)=1$ 未变，不要求原 $k$、$k'$ 或 $d$ 与 $q$ 互素。$q=1$ 即 $x=0$，在本高通窗无贡献至任意尾精度，亦无需把 $y=0$ 叫作单位。沿原帽截 $|k|\le H A^{\epsilon'}$，故 $h>H A^{\epsilon'}$ 无项至任意负幂；当 $H/h<1$ 但仍在截内，用 $1+H A^{\epsilon'}/h\ll H A^{\epsilon'}/h$，并非硬设至少有一个非零 $k'$。可保完整 Schwartz 帽，用衰减合回截外。

## 3. 不在 $s$ 上 Cauchy 的双 Parseval

固定 $c,q,h,v$。在 (1) 的 $e$ 上仅付 $\tau(d)$. 对一个 $h$，先在 $y\bmod q$ 单位上以完整 $y$ 的非负平方控制，**延拓的是 (1) 该项的右式，不主张左式分拆对非单位 $y$ 仍用同一导子**。先后在 $y$、再在 $z^{-1}\bmod q$ 做加性 Parseval；第二次把 $z$ 单位放至所有模点，此处 $(Aav,q)=1$。得到
\[
 \begin{split}
 &\sum_{y(q)}
  \left|\,h\sum_{s,k'\ne0}\beta_s\psi(h k'/H)\,
                       S_q(A k'\overline{a s v},y)\right|^2\\
 &\ \le h^2 q^2\sum_{\theta(q)}
        \left|\sum_{k'/s\equiv\theta(q)}
                 \beta_s\psi(h k'/H)\right|^2
 \ \lesssim h q^2 S H+q S^2 H^2.                           \tag{2}
 \end{split}
\]
末步保留真素数 $s>|k'|$，故 $k'/s$ 非零、既约，不同标签给不同实有理数（包含负 $k'$）。同一模像的两个不同真分数相距至少 $\gg q/S^2$，因为 $q\mid k's'-k''s$。实范围长 $\lesssim H/(hS)$，每像重数 $\lesssim1+HS/(h q)$，标签平方和 $\lesssim SH/h$。这证明 (2)，一步未付整个 $S$ 的 Cauchy，也没强加 $(k',q)=1$。

记 $\mathcal E^\pm_{\le Q}$ 为同一完整正比较的 $q\le Q$ 部分。$W_c^\pm\lesssim1$，固定 $q$ 后 $d\asymp C/q$。对于 $h$ 的第一项，忽略 $d_0,d_1$ 限制只保 $h\mid d,\ h\lesssim H$；逐 $h\le \min(O(C/q),H A^{\epsilon'})$ 计 $d$ 的倍数，给
$\sum_{d\asymp C/q}\sum_{h\mid d,\ h\lesssim H}h\lesssim(C/q)\min(C/q,H)$。
第二项仅需除数计数。因此
\[
 \mathcal E^\pm_{\le Q}\lesssim
 C S H\sum_{q\le Q}q\min(H,C/q)+C Q S^2 H^2.
\]
特别 $Q\le C/H$ 时
\[
  \frac{\mathcal E^\pm_{\le Q}}{a C^2 N S^2}
   \lesssim \frac{H^2Q^2}{C^2}+\frac{QH^2}{C N}.           \tag{3}
\]
已用 $a\ge1$。取 $Q=A^{.4380}$；$\log_A(C/H)=1-\pi-\eta+o(1)\ge.438702+o(1)$。十六角点上右式两项最坏指数分别 $-.001404,-.105862$（未计允许的小幂），故留 $-.0010$ 有余。这是**整个真二素高通 (4) 的低输出导子投影**，包含同模不同 $s$ 的混合，但不是在高通 (10) 按 $r$ 或 $s$ 的逐项删除，亦未证明全高通或整个 31.16。

## 4. 大导子可把同一 $k=0$ 中心付掉，再对两份真 $k$ 同时 Poisson

$q>Q$ 时让 $F_c$ 对应把 $k$ 在原 $L_c$ 里暂时补为全整数，$L_c^F-L_c=\psi(0)(\sum_s\beta_s)c_c(x)$。不以 $(a,A)=1$ 或全部 $x$ 为单位为凭。分 $c=dq, x=dy, (y,q)=1$，有 $|c_c(x)|\le d$。对于固定 $q\mid c,p$，圆上 $\|y/q+\lambda/p\|\lesssim J/c$ 的非精确标签数 $\lesssim p q J/c$：若 $(p,q)=1$，分子 $p y+\lambda q\bmod pq$ 的每个值至多一对；若 $p\mid q$，约掉 $p$ 后每个非零分子至多 $p$ 对，真分数有效整数窗长 $O(q J/c)$。非精确时分子非零，若窗长不足 1 就没有该标签。精确相等只可能 $q=p$（既约），与 $q>Q\gg B$ 矛盾。故对 $\mathcal E^-$ 原 $p\nmid c$ 以及 $\mathcal E^+$ 的补表分别成立
\[
 \begin{split}
 \mathcal E^\pm_{0,>Q}
 &:=\sum_c\sum_{\substack{x(c)\\q>Q}}W_c^\pm(x)
       \left|\psi(0)\sum_s\beta_s\,c_c(x)\right|^2\\
 &\lesssim S^2 B^2\,\frac JC
         \sum_{q>Q}q\sum_{d\asymp C/q} d^2
   \lesssim S^2 B^2 J C^2/Q,\qquad
 \frac{\mathcal E^\pm_{0,>Q}}{a C^2 N S^2}
       \lesssim\frac{B^2 S}{P Q}\le A^{-.302194+o(1)}.      \tag{4}
 \end{split}
\]
三角不等式仅在带 $W^\pm$ 的完整高导子平方根范数用。补了 $p\mid c$ 的整平方**不允许不分导子便弃** $k=0$；$q=p$ 精确点就是障碍。(3) 先在真正 $k\ne0$ 的行上付低导子，(4) 才在高导子上补中心。若只保原 (4) 的 $p\nmid c$（不补表），真频 $m$ 非零，另有全导子
$\mathcal E^-_0\lesssim S^2 C \sum_p(pJ)^2\lesssim S^2 C B^3 J^2$
（$\sum_{c\asymp C}\sum_{0<|m|\lesssim pJ}(c,m)^2\lesssim C(pJ)^2$），相对最坏指数 $-.076930+O(\epsilon)$，非本稿所需。

以 $\widehat\psi(\xi)=\int \psi(t)e(-\xi t)\,dt$、$L_c^F(x)=\sum_v F_c(v)e_c(xv)$ 得完整短窗
\[
 F_c(v)=
 \begin{cases}
 H\displaystyle\sum_s\beta_s\!\!
   \sum_{\substack{m\in\mathbb Z\\a v s m\equiv A(c)}}
               \widehat\psi(-Hm/c), &(v,c)=1,\\
 0,& (v,c)>1 .
 \end{cases}                                                \tag{5}
\]
符号由 $m\equiv A\overline{avs}(c)$ 及 $H\sum_n\widehat\psi(H(n-A\overline{avs}/c))$ 给出。两份 $m,m'$ 都是真 Schwartz 窗 $|m|,|m'|\lesssim C/H$，原 $\beta_s$、$Ac$ 门均在。对 $\mathcal E^+_{>Q}(F)$ 记 $\Pi_{c,>Q}$ 为加性 Fourier 支持 $c/(x,c)>Q$ 的正交投影，不是物理变量 $v$ 的筛。高通稿 (5)–(7) 的精确公式变为
\[
 J\sum_{(c,Aa)=1,\ c\asymp C}\sum_{r\in\mathbb Z}
  \widehat w(rJ/c)\, C_B(r)
   \sum_{v(c)}(\Pi_{c,>Q}F_c)(v)
          \overline{(\Pi_{c,>Q}F_c)(v+r)}.                  \tag{6}
\]
$\Pi$ 与平移可交换，可写为 $F$ 的全相关减对应低导子投影相关；投影后的函数勿在非单位 $v$ 私自清零。原 (4) 的同样表达把 $C_B(r)$ 换为 $\sum_{p\nmid c}(p{\bf1}_{p\mid r}-1)$；用全表 (6) 时仅在完整非负比较使用原先的 $\mathcal E^-\le\mathcal E^+$。两式皆不排除 $(r,c)>1$。(3)–(4) 表明证明 (6) 在 $a C^2NS^2$ 上有幂省，足以处理该高通比较；并不主张其 $r=0$ 或 $s=t$ 分项可直接套未经投影的支付。真大导子的双窗、实 $C_B(r)$ 和反演短移仍有待估计。

---

# 31.16 真三素：四中心同一频率上的 g 联合抵消；全模式重合未证

承接 physical_cycle (1)–(9)，原参数、真素标签、实分离模式及颜色不变。这是同一四中心、同一真实四增量的有限 Fourier 估计，不把逐模式省量误当作整个 (9) 的省量。以下 \(\lesssim\) 吞任意小幂。\(B\ge R,\ V=S/H,\ J=BV,\ X_0=N^2R,\ F=N/P,\ N=A^y\)。

## 1. 先扩正迹，再保固定行列式 A

只在 physical_cycle (7) 的完整非负 \({\rm tr}((MM^*)^2)\) 按行扩大：\(r\) 仍是真色素数，\(d\sim N,\ \ell\sim P\) 放到整数区间，保留 \((d,A r\ell)=1\)，\(1\le g\le F_1\lesssim F,\ u=d+g\ell\)。可选包含原窗的固定 \(d,\ell,g\) 区间；总数 \(\lesssim NPRF=X_0\)，且 \(u\asymp_{\log}N\)。这里不在已删的有号 (9) 里作扩大，也不再要求重建每个扩大行上的旧 \(A g/d\bmod ur\) 这个逆。

确实，原真行 \((d,g)=1\) 给 \(g\mid x+r z\)，因为 \(d(x+r z)+g\ell r z=A g\)。写 \(K=(x+r z)/g\)，恰有 \(dK+r\ell z=A\)。所有原点以及选定的扩大行均由以下同一整数直线给出：
\[
 0\le z_0<d,\quad r\ell z_0\equiv A\pmod d,\quad
 K_0=(A-r\ell z_0)/d,\quad Z(w)=z_0-dw,\quad K(w)=K_0+r\ell w,\quad
 X_g(w)=gK(w)-rZ(w).
\]
因 \(dK(w)+r\ell Z(w)=A\)，\(Z(w)=0\) 不可能；\(d X_g(w)\equiv A g\bmod r\) 且 \(0<g<r,\ r\nmid A d\)，所以 \(X_g(w)\ne0\)。令
\[
 f_d(g)=\frac{gK_0-rz_0}{r(d+g\ell)},\quad
 X_g(w)=r u(w+f_d(g)),\quad j=w+\lfloor f_d(g)\rfloor .
\]
在原行取 \(Y=X_g(0)-ru\lfloor f_d(g)\rfloor\)，即是旧稿的 \(Y\)；因此真物理帽与原点一一对应。扩大行直接由上式定义矩阵。四角 \(w_i\) 有
\[
 K(w_i)Z(w_j)-K(w_j)Z(w_i)=A(w_i-w_j).
\]
\(b\mid d\) 时 \(r\ell Z\equiv A\bmod b\) 使 b 门空；\(p\mid u\) 时 \(d\) 必为模 p 单位（否则 \(p\mid\ell,d\)），故 \(dX\equiv A g\bmod p\) 使 p 门空。\(q\mid u\) 时同理 \(D_q(X)=-1/q\)，不是零。在其余标签上 \(p\mid X,b\mid Z\) 均各给 \(w\) 一个剩余类。故每一对 b,p 至多一点，每固定 b 或 p 的度 \(\lesssim V\)（按另一侧非零整数取除数）；每固定 q 真命中时，\(pq,bq>2JA^\tau\) 仍给每行列除数级度，均值行列和 \(V/R\lesssim1\)。若 \(q\mid u\) 则只剩均值。于是 \(\|M\|_{\rm HS}^2\lesssim BV,\ \|M_q\|_{\rm op}\lesssim1\) 在所有这些整数行仍成立。沿旧稿 (8) 的同一迹容斥，重复 b、p、时间、q 的并集仍 \(\lesssim X_0(BV^2+RBV+BR^2)\)；这不是使用真实素数 u,d 才有的模点逆元单射。随后在全异部分排除任何 \(q_i\mid u\)：每行任一角的此类 q 总绝对权 \(\lesssim 1/T_-\)，其它三角各自 q 绝对和 \(\lesssim1\)，几何环数 \(\lesssim BV^3\)，所以代价 \(\lesssim X_0 BV^3/T_-\)。同一几何界允许将四帽的 \(\lfloor f_d(g)\rfloor\) 换成 \(f_d(g)\)，总误差 \(\lesssim X_0 BV^3/J\)，因为帽的归一导数受控。这两项相对 \(X_0V^4\) 均有大余量。截尾按原稿取固定任意小正 \(\tau\)，误差含 \(A^{O(\tau)}\)。真 p,b 门仍在，不能将 g 或 w 独立补满。

## 2. 固定真增量后的 CRT 和共同 g 相位

令 \(w_i=w+\tau_i,\ \tau_1=0\)，先固定四个真整数增量，保留旧稿四个非零商的圈等式及四时间互异。再固定八个不同真实素标记，令
\[
 P_2=p_1p_2,\quad B_2=b_1b_2,\quad Q=q_1q_2q_3q_4,\quad L=P_2 Q,\quad M_0=L B_2.
\]
\(\alpha\bmod L\) 在每个 \(p,q\) 上取所属角的 \(-\tau_i\)，\(\beta\bmod B_2\) 在每个 b 上同取 \(-\tau_i\)。一枚轴标记的两个角给同一类，正由真实增量关系保证。写 \(\Phi(s)=\prod_{i=1}^4\mathcal C^{\,i-1}\phi(s+\tau_i/J)\)，四枚 \(\gamma_{q_i}\) 及其共轭仍在外面。仅 \((d,B_2)=1,\ (u,L)=1\) 的行保留；上一节说明其余为何空或已付。对 w 的完整整轴 Poisson 给出精确四中心表
\[
 \frac{J}{M_0}\sum_{\substack{k\in\mathbb Z\\(k,Q)=1}}
     \widehat\Phi(kJ/M_0)\,
     {\rm e}_{B_2}\big(k(\beta+z_0/d)\overline L\big)
     {\rm e}_{L}\big(k(\alpha-f_d(g))\overline {B_2}\big)
     {\rm e}\big(k f_d(g)/M_0\big).                                      \tag{1}
\]
\(\widehat\Phi(\xi)=\int\Phi(s){\rm e}(-s\xi)\,ds\)；有限分量的分数都用所在模的逆。四个 \(D_{q_i}\) 精确去掉各自的零 Fourier 坐标，因此四处必须同时 \(q_i\nmid k\)，两 p、两 b 不受此频率限制。非空主要带 \(|k|\lesssim M_0/J\)。这不是把面积或模类密度直接乘入原行数。

固定 \(\ell,r\)、八标记、增量、k。在 g 方向，b 因子、\(\alpha\) 和 \(\widehat\Phi\) 均不动。同一 \(f_d\) 在实数及模 L 各单位支上都有
\[
             f_d(g)-f_d(g')
              =\frac{A(g-g')}{r(d+g\ell)(d+g'\ell)} .                    \tag{2}
\]
当 \(\ell\) 含某个 q 时仍成立，不在模 L 取 \(1/\ell\)。

## 3. 六质因子模数上的逐步平移

取任一 \(G\le F_1\) 宽的 g 窗 \(\mathcal I\subset [1,F_1]\)，任意 \(|a_g|\le1\) 不随 d 变。令
\[
 E_d(k)=\sum_{\substack{g\in\mathcal I\\(d+g\ell,L)=1}}
     a_g\,{\rm e}_L(-k\overline {B_2} f_d(g))\,{\rm e}(k f_d(g)/M_0).
\]
原允许整数行上有效的逐模式界为
\[
 \boxed{\quad \frac1{N G^2}\sum_{\substack{d\asymp N\\(d,A r\ell B_2)=1}}
           |E_d(k)|^2
   \lesssim G^{-1}+(T_+/N)^{1/16},\qquad
           (k,Q)=1,\quad |k|\le A^\tau M_0/J. \quad}                     \tag{3}
\]
(3) 准许 \(A^{O(\tau)}\)。先在 d 的**正平方**中放掉互素门。为在新增行定义同一个平方，若 \((d,\ell,L)>1\)，所有 g 均无单位支，置零。否则模 L 任选 \(dK_d+r\ell z_d=A\bmod L\) 的一组解定义有限 \(f_d\)，(2) 不变。在实因子把 \(f_d(g)\) 换成 \(A g/[r d(d+g\ell)]\)，两者差 \(-z_0/d\) 与 g 无关；在旧行只乘一个单位常数，新增行也定义良好。由此没有从 \(d\) 的短区间有号和里任意抹掉筛权。

展开平方，同 g 项 \(\lesssim NG\)。固定 \(g\ne g'\)，因 \(0<|g-g'|<T_-\)，每个真 q 上分子 \(kA(g-g')\) 非零。d 的实差因子是
\({\rm e}\{k A(g-g')/[M_0 r(d+g\ell)(d+g'\ell)]\}\)，其总变差在 \(d\asymp N\) 为 \(O(A^{O(\tau)})\)，因为 \(AF/(rN^2)\asymp_{\log}J\)；分部求和后只需任一子区间。有限相位按 L 的六素数分离，每个因子有界 1，极点先置零。任选两枚真 q 留到最后，另四枚逐个剥去。若一枚 p 整除 k，该处仍可作为被剥的有界周期因子；不把它当作有振荡的 q。

一步取已剥素数 \(\lambda\)，固定 d mod \(\lambda\) 再 Cauchy。对长度不超过 N 的任意区间和 S，其余周期表记 T，得
\[
 (|S|/N)^2\ \ll\ \lambda/N+
   \frac{\lambda}{N^2}
     \sum_{1\le v\ll N/\lambda}
      \left|\sum_{d\in I_v} T(d+\lambda v)\overline{T(d)}\right| .
\]
\(I_v\) 是相交真区间。这一步不需保留任何已剥的局部绝对值因子。每个非零平移在未剥的任一素数 \(\rho\) 上均非零：\(v\ll N/T_-<T_-\) 且 \(\lambda\ne\rho\)。末两枚真 q 的初始有理函数是 \({\rm const}/[(d+g\ell)(d+g'\ell)]\)，必有一个真双极或两个真单极。每次非零平移差仍有极：若全部有限极消失，则原函数的非空有限极集在模 q 的非零平移下不变，此集必须含整个 q 元轨道，矛盾。四次差后极集至多 32 个，极的阶不超过 2；故不是 Artin–Schreier 加常数。对终端两个素数各自的完全和（可叠任何线性 Fourier 扭）用有理加性和的 Weil 界 \(O(\sqrt q)\)，原置零点与实际余极的差只是 \(O(1)\) 个点。两枚 CRT 完成和为 \(O(\sqrt{q_i q_j})\)；区间长 \(\le N<q_i q_j\)，完成真区间花对数。回代四次，每一步 \(\lambda/N\le T_+/N\)，终端 \(\sqrt{q_iq_j}/N\le T_+/N\)，故每个 \(g\ne g'\) 的 d 和 \(\lesssim N (T_+/N)^{1/16}\)。合并即 (3)。

最坏百万分子是 \((275278-167492)/16=6736.625\)，因此 (3) 上整 g 带 \(G\asymp F\) 的平方均值联合省 \(A^{-.006736625+o(1)}\)，一次均值省其一半。这里是六个确切素数（四 q 均非零频）的同一相位估计，而不是分别将四个局部均匀度相乘。

## 4. 没有越过的步骤

(3) 是 (1) 中每一个共同 k 的实估计；还没有控制原先在 \(\alpha,\beta,\tau_i,p,b,q_i\) 上带权合起来的 \(\asymp M_0/J\) 个模式。最坏 \(M_0/J\) 的指数约 1，逐 k 取绝对值无法由 .006736625 的逐模式平方省补回这一损失。也不能把这个省直接从另一套 detaxis 正平方的 \(+.006734\) 扣除。全异四中心的 (9) 仍未证。

### 可在原八标记上合回的非零低共同频段

(3) 实际能支付 (1) 合回全部真标记、真增量后的短共同频段。四个非零整数差的绝对值皆 \(\lesssim J\)，总和为零；任选前三个即定第四个。每个差的真素数轴标记及非零商只给除数级表示，故**合全部两 p、两 b** 的形状数 \(\lesssim J^3\)，不对每组标签假定格点均匀。随后四 q 总数 \(\lesssim R^4\)，而 \(M_0\asymp_{\log}B^4R^4\)；\(\widehat\Phi\) 一致有界。因此所有形状与标签系数的逐 k 绝对预算是
\[
                  J^3 R^4\,J/(B^4 R^4)=V^4 .
\]
用 (3) 对固定 \(\ell,r,k,\) 八标记、形状先在 d 求一次 Cauchy，取完整 \(1\le g\le F_1\asymp_{\log}F\)，再合 \(\ell,r\) 和上述全部标签（\((d,B_2)=1\) 的外系数和真实相位模为一）。于是对 \(K_1\ge1\)
\[
 \left|\text{(1) 合回的 }0<|k|\le K_1\text{ 部分}\right|
 \lesssim X_0V^4\,K_1\big(F^{-1/2}+(T_+/N)^{1/32}\big).
\]
具体 \(K_1=A^{.0032}\) 给 \(-.0001683125\) 加任意小损，可安全保留 \(-.0001\)。若原行上限仅知 \(F_1\lesssim F\)，扩完整正迹时直接取一个 \(\asymp_{\log} F\) 的共同上限包住原行即可。此处是扩大后同一完整正迹的真全异四中心余项内，一个已经合回所有标签和增量的非零低共同频段；并非原全段 (9)。尤其余下 \(A^{.0032}<|k|\lesssim M_0/J\) 仍有大的系数合并困难。
原行复权 \(\alpha_\nu\) 已在 physical_cycle (7) 进入完整非负迹前由绝对值及四次 Hölder 提走；这里不对任意仍依赖 \(d,g\) 的有号行权声称 (3)。对每固定 k、增量和八素数组，\(\Phi\) 的有限阶归一 Schwartz 界由原共同帽一致控制，外面的四个 \(\gamma_q\) 只损任意小幂。所有截尾、真窗的对数伸缩、除数界及上述有限次求和/分部积分合计的指数误差可预先取小于 .000060；因此报告的总低段 −.0001 留有净余量。
