# 31.16：真二素双同余与真三素 Farey 四迹

接 [上一批的真长素数平移](./2026-12-17-3116-local-projections.md)。本稿分别缩小几份原位比较的重复项；这些结论不叠加为原有符号主项的节省。

- **短预置素数 \(p\asymp A^{.060}\)：**在未经去均值的完整 \(h\) 联动平方中，四个位置中任一同右标记的整个并集可付，这一比较的归一平方留 \(A^{-.008}\)。此处保留 \(p\mid b\) 的情形，完成靠原 \(b\mid D\) 后再合 \(p\) 频率；仍缺四枚右素数全异的有符号项。
- **长预置素数 \(p\asymp A^{.326}\)：**在其单独的未中心化完整 \(h\) 平方中，两条记录的右素数无序对相同可付。对其已中心化的另一公式，则每个真实模数可事后选择一个共同的稀疏 \(h\) 包；这不是对整个频谱的净节省。

- **不预置素数的原双同余。** 同一平方的十二类重复标签事件可统一按真实标记矩阵合计（包括混合、交换及交集）。目前只需八枚真素数全异、且四个频率绝对值全异的原有符号和。复用并集相对平方留约 A^−.008 的节省；全异项还没有界。

- **真三素真实 Farey 投影。** 在整段真实左权的另一充分四迹中，吸收所有时间或右素数复用，误差 \(A^{-.079}\) 仅在四迹层。剩下四个时间、八个右素数都相异的有符号迹，尚未估。与本批二素数的八异是不同的标签和不同的正平方。
- **同行分工。** 已阅对端 `f87e2f4e`：#478 的真高 G、原差较大、低 AP 导子 Maaß 切片报告付清完整对偶 m 带；其他谱源、导子和实际长带由对端继续，不作 #478 全局闭合解读。本稿不重复该线或原 J。

---

# 31.16 真二素：不预置素数的双同余平方，只余八枚相异真素数与四个相异频率绝对值

**范围。** 仍从《保留真 Y 的精确分母式，零轴与双非零斜率》（D）§1 的同一原同类正方差开始；沿《未除 g 的精确分母与长素数上的联动平移》（长素数稿）的物理检测顺序，但本次完全不预置额外素数。和它的条件均值平移及《短预置素数的完整联动平方》的全 h 展开都是替代关系。新平方在两份记录上各有一条完整 q 同余。证明其中所有标签复用事件的并集已付，含同向、交换及混合交集；全异项的联合幂省仍未得。

## 1. 未除 g，未预置，原权与零轴

真素数 \(u,d\sim N,\ s,t\sim S\) 都不整除 A。以 D (2) 的 \(u>d,\ u\equiv d(g)\) 及 \(dY-uY'=Ag\) 为准，\((d,g)=1\) 在等号处已迫使 \(Y\equiv Y'(g)\)，故在放入精确符号前可先去掉这条冗余同余。保留 D 的 \(W_g,w_2\)，每 g 目标相对 A。沿用
\[
 C=NS,\quad F=N/P,\quad R=A/P,\quad H=C^2/(A F),\quad
 F A^{-\kappa}\le g\ll F,\quad G=Ag,\quad Q_0=g A^{.665}.
\]
指数 \(\nu,\pi,\eta\) 各在 \(.275288,.499582,.061696\) 的 \(\pm.000010\)，\(.166050<j_0<.172850\)，\(\sigma=\pi-j_0,\ f=\nu-j_0-\eta,\ c=\nu+\sigma\) 对应 S,F,C。故 \(c-f=\pi+\eta,\ f\le.047562,\ \sigma\le.333542,\ c\le.608840\)。\(\lesssim\) 可吸收任意小预定幂和 \(A^{O(\epsilon+\kappa)}\)，截尾等阶数固定后再取 \(\epsilon\) 和更小的 \(\kappa\)，下列端点总损失取低于 .0002。

写 \(b_*=dY-uY'-G,\ x=q/Q_0,\ \tau=G/Q_0^2\)，直接用《把精确除数参数取为 A^.664》§1 的除数恒等式，但将输入、尺度改为此处的 \(b_*,G,Q_0\)。即 \(w\) 非负光滑、支于 (1,2)、积分为一，\(c_*=Q_0/\sum_{r\ge1}w(r/Q_0)\asymp1\)，
\[
 \begin{split}
 \mathbf1_{b_*=0}
 &=\frac{c_*}{Q_0}\sum_{r>0:\,r\mid b_*}
      \{w(r/Q_0)-w(|b_*|/(rQ_0))\}\\
 &=\frac{c_*}G\sum_q\sum_{a(q)}^* e_q(a b_*)
                  \int e(v b_*/G)\,\Omega_q(v)\,dv,\\
 \Omega_q(v)&=\int \Phi(y/B_*)\tau
      \sum_{j\ge1}\frac{w(xj)-w(|\tau y|/(xj))}{xj}\,e(-v y)\,dy .
 \end{split}
\]
这里 \(1\le B_*\lesssim A^{O(\kappa)}\) 上界 \(|b_*|/G\)，光滑 \(\Phi=1\) 于 \([-1,1]\)、支于 \([-2,2]\)。仍是所有 \(r=j q\) 一并约分。按长素数稿 (3) 的 Poisson 步骤，记第二频为 m（不是 D 的原物理 m），有
\[
 \begin{aligned}
 n&\equiv a d s+b_1 q\bmod qs,\quad 0<b_1<s,\\
 m&\equiv a u t+b_2 q\bmod qt,\quad 0<b_2<t,\\
 \mathcal W&=\alpha_u\bar\alpha_d\beta_s\bar\beta_t
    \frac{S^2}{st}w_2((u-d)/(gP))
      \widehat W_g\left(-\frac{nR}{q s}-\frac{v dR}G,
                            \frac{mR}{q t}+\frac{v uR}G\right).
 \end{aligned}                                                       \tag{1}
\]
相位 \(e_q(-G a)e(-v)\)，标量 \(c_*\Omega_q(v)\)，相对前因子 \(1/(gP^2 S^2)\)。记 \(q\asymp Q,\ 1+|v|\asymp V\)，\(|v|\le A^\epsilon\) 合为窄带 \(V=1\)。则 \(|n|,|m|\lesssim S Q V/R\)，小幂中保留帽中心的 \(F/g\)。

若 \(x\le2 B_*\tau\)，上引除数稿 §1 的积分分部给 \(QV\lesssim G/Q_0=A^{.335}\) 和 \(\int|\Omega_q|\lesssim G/(Q_0 q)\)。\(\tau/x<1\) 时的固定阶损失 \((1+2 B_*)^i\) 仍入小幂。两频长度指数至多 \(-.103702\)，故均为零。由 \(b_1\ne0\) 知 \(s\mid q\) 且 \(q\mid ds\)，即 \(q=s\) 或 \(q=d s\)。后者超出本段。另一端同理，故 \(q=s=t\)，两个 \(b_i\) 分别为 \(-ad\bmod s,-au\bmod s\)，都非零，帽不依赖 a。单位分子和为 \(c_q(G)=-1\)。合至多 \(\lesssim N^2/g\) 对左标签和 \(O(S)\) 个 q，相对费用 \(\lesssim(F/g)^2 A^{.335}/S^2\lesssim A^{-.318444}\)。

若 \(x>2B_*\tau\)，第二除数项为空，原标量为
\[
   \Omega_q(v)=\frac G{Q_0 q}\left(\sum_{j\ge1}\frac{w(qj/Q_0)}j\right)
                    \widehat{\Phi(\cdot/B_*)}(v).
\]
所以 \(Q\ll Q_0\)，只需窄带，
\[
        B=S Q/R=C Q/(A F),\qquad
        \log_A(B/N)\le\sigma+.665-1\le-.001458
\]
至小幂。若 \(n=0\)，必 \(q=d s\)，因为 \(q=s\) 一律在前段。此时 \(b_1\equiv-a(s)\)，第二端不可能也为零，因 \(u\ne d\) 且 N,S 两窗严格分开。若 \(t=s\) 则 \(s\mid m\)，矛盾，故 \((ut,q)=1\)。此段 \(|m|\lesssim H\)，每个非零 m 至多一个 \(a\equiv m\overline{ut}(q)\)。合 \(N^2/g,\ S^2,\ H\) 个标签，相对费
\[
 \lesssim \frac1{gP^2S^2}\frac{N^2}g S^2 H \frac{G}{Q_0 C}
 \lesssim H A^{.335}/C\lesssim A^{-.103702}.
\]
交换两端同理。若两频都非零，\((q,dsn u t m)=1\)：否则 q 的因子 d 或 s 将整除 n，均不可能，故 \((q,ds)=1\)，再由 \((q,a)=1\) 得 \((q,n)=1\)，另一端同证。反向 \(b_i\) 由 (1) 唯一恢复且非零，因 \(0<|n|<s,\ 0<|m|<t\)。于是留下
\[
       q\mid n u t-m d s,\qquad e_q(-G m\overline{ut}) .            \tag{2}
\]
无 \((q,g)=1\) 或 \((q,A)=1\) 要求。

## 2. 共同列、整带和有符号双同余

沿长素数稿 §§2–4 先将真 d,u 切在不交子窗，使 \(u>d\) 恒真，因 \(u-d\asymp gP\gtrsim N A^{-\kappa}\) 只需小幂个；再分离 (1) 的实帽与列内光滑因子。固定一个共同模式，第一列为 \(a_1(d,s,n)=\alpha_1(d)\beta_1(s)w_1^*(n/B)\)，第二列为 \(a_2(u,t,m)\) 的共轭，保留两侧全部原标签权。二者可不同。真实 q,v 模式和上式约分标量提出 \(G/(Q_0 Q)\) 及共同可积包络，余外权记为 \(\omega_q\)，有界至小幂，保留所有 q 门。记
\[
 U_{1,q}(d_0,z)=\sum_{\substack{d\equiv d_0(g),\,d,s,n,\ 0<|n|\lesssim B\\
                    (dsn,q)=1,\ n\equiv z d s(q)}} a_1(d,s,n),
 \qquad d_0(g)^*,\quad z(q)^*,
 \qquad
 \mathfrak N_i=\sum_{q\asymp Q,d_0,z}|U_{i,q}(d_0,z)|^2 .
\]
第二列同样用 \(u,t,m\)。这是未移位列的正平方，不含 \(\omega_q\)。

长素数稿 (5)–(6) 的窄带步骤不需要预置素数；它在完整的 q 集上给，记 \(\rho=\log_A Q,\ K\) 为乘 \(e_q(-G z)\) 之前的乘法特征本原导子倍段，
\[
 \frac{G}{g P^2 S^2 Q_0 Q}\,\mathfrak N_i
 \lesssim \max_{K\ll Q}\frac G{Q_0 Q}
     \min\{1+K^2/S,\quad g K B/C+g B^2/K\}
 \lesssim A^{\max\{.335-\rho,\ \rho-.665,\
             .335+(4\nu+3\sigma-2f-4+\rho)/3\}} .                  \tag{3}
\]
这里模 g 类仍在，Parseval 前因子为 \(1/(gP^2S^2\varphi(q))\lesssim g/(C^2 Q)\)。第一界用非主 n 列 Pólya–Vinogradov、主列原整帽零积分与 Euler 比较、s 单列大筛；第二界用三列同向合乘。主特征所需的零积分要在真整帽或保留零积分的分离模式上用，不能先切半轴。由 \(1+f-c\le\rho\le.665+f\) 至小幂，第一、三指数至多 \(-.103702,-.091908\)。故 \(Q\le A^{.662}\) 的两列配对按 Cauchy 全付，余下
\[
    A^{.662}<Q\ll Q_0,\qquad
    \mathfrak N_i\lesssim gP^2 S^2 Q^2/A\lesssim Q C B .            \tag{4}
\]
末步用 \(g/F\ll1\)。只在正平方内放宽 q。

令 \(v=(d,s,n;u,t,m)\) 代表实际窗口内两端记录（此处 v 改作记录名，实偏移已分离），
\(a_v=a_1(d,s,n)\overline{a_2(u,t,m)}\)，
\(X=n/(ds),\ Y=m/(ut),\ D=X-Y\) 为有理数，分母均为模 q 单位。写 \(q\mid D\) 表示清分母的 (2)，所有和仍有 \(d\equiv u(g)\)。定义
\[
 W_q=\sum_{v:\ q\mid D} a_v e_q(-G Y),\qquad T=C B/F.
\]
相对剩余原和为 \(G/(gP^2 S^2 Q_0 Q)\sum_q\omega_q W_q\)。由 \(\sum_q|\omega_q|^2\lesssim Q\) 且该前因子乘 \(Q T\) 恰为 \(Q/Q_0\)，充分输入为
\[
 \begin{split}
 \mathcal H&=\sum_{q\asymp Q}|W_q|^2
   =\sum_{q\asymp Q}\sum_{v,v':\,q\mid D,\,q\mid D'}
                  a_v\bar a_{v'} e_q(-G(Y-Y'))\\
  &\lesssim Q T^2 (Q_0/Q)^2 A^{-\delta},\qquad \delta>0 .           \tag{5}
 \end{split}
\]
这是原负号的两条完整同余，不是短预置素数稿的 \(b\mid D,\ b\mid D',\ q\mid D-D'\)，也不是只对 \(q\mid D-D'\) 求和。平方余量在原 Cauchy 后只取一半。

## 3. 任意固定标签包的统一矩阵界

在 (4) 有 \(C,N B,S B\ll Q\)，都带严格幂差：\(C/Q\) 指数至多 \(-.053160\)，\(N B/Q=N C/(A F)\)，\(S B/Q=S C/(A F)\)。每条 (2) 内部 \(d\ne u\)；也有 \(s\ne t\)，否则 \(q\mid n u-m d\) 强制 \(n u=m d\)，与 \(0<|n|<d\) 矛盾。还必有 \(|n|\ne |m|\)，否则 \(q\mid u t\mp d s\) 强制 \(u t=\pm d s\)，负号因正性不可能，正号由两素数尺度严格分开强制 \(d=u\)。因此无需在下列矩阵乘积另删这些对角。频率绝对值均小于任一真素数，三类标签跨尺度互不相等。

取 \(I\subseteq\{d,s,|n|\}\)，矩阵 \(\mathsf A_I\) 的行是 I 指定的标签值元组，列是 \((d_0,z)\in(\mathbb Z/g)^*\times(\mathbb Z/q)^*\)。格内合计组成 \(U_{1,q}(d_0,z)\) 且 I 标签正好取该行值的全部 \(a_1(d,s,n)\)。\(\mathsf B_J\) 同理由 \(J\subseteq\{u,t,|m|\}\) 和第二列构成。即使 d 已标记也不消去列中的 \(d_0\)，即使 s 已标记也保留 \(\beta_1\)，所有 \(\alpha_i,\beta_i,w_i^*\) 在矩阵内。空集是单行 \(U_{i,q}\)，按 (4) 有 \(\sum_q\|\mathsf A_\varnothing\|_{\rm HS}^2,\sum_q\|\mathsf B_\varnothing\|_{\rm HS}^2\lesssim Q C B\)。

对每个非空 I，一致有
\[
 \|\mathsf A_I\|_{\rm HS}^2\lesssim C B,\qquad
 \|\mathsf A_I\|_{\rm op}^2\lesssim R_*:=C^2 B/Q .                  \tag{6}
\]
非空 J 同理。为证明，比较同侧、同列两份 \((d,s,n),(\tilde d,\tilde s,\tilde n)\)，必有
\[
              n\tilde d\tilde s\equiv\tilde n d s\bmod q .
\]
若同 s，用 \(NB\ll Q\) 得 \(n\tilde d=\tilde n d\)，真素性和频率非零且小于真素数，故完全相同。若同 d，用 \(SB\ll Q\) 同证。若同 \(|n|\)，先保留正负两支，因 n 是单位，\(C\ll Q\) 强制 \(\tilde d\tilde s=\pm d s\)，负支为空，正支完全读回。故非空标记每格最多一项，且每标签记录只进一格，得 HS 界。

再固定 \(\mathsf A_I\mathsf A_I^*\) 的一行，将各另行与列展开逐项取绝对值。每对记录至多决定一个共同 \((d_0,z)\) 和一个另行标签元组。只在这个绝对上界丢掉 \(\tilde d\equiv d(g)\)。任取 I 中的一枚标记：
* 固定 s，选 \(d,\tilde n\) 共 \(\lesssim N B\) 种；\(n\tilde d\tilde s\) 是一类中的非零整数，长度 \(\lesssim C B\)，故至多 \(\lesssim C B/Q\) 种，每个按除数界恢复三枚因子。
* 固定 d，选 \(s,\tilde n\) 共 \(\lesssim S B\) 种，仍读 \(n\tilde d\tilde s\)。
* 固定 \(|n|\)，分 n 的两个符号，选 \(\tilde d,\tilde s\) 共 \(\lesssim C\) 种，改读 \(\tilde n d s\)。

三种中 \(C B/Q=H\gg1\)，且 \(N B,S B\ll C\)。额外标记只限制固定行的记录，另行对每条记录唯一，不增加行和。故绝对行和 \(\lesssim C^2 B/Q\)，由 Hermitian 对称和 Schur 界得 (6)。

## 4. 混合交换交集与全异剩余

每个不全空的 \(I,J\) 给一个张量，先按两端标签展平为矩阵
\[
          M_{I,J}=\mathsf A_I\,{\rm diag}_{d_0,z}(e_q(-G z))\,
                                    \mathsf B_J^* .
\]
每个元素恰是 \(W_q\) 在所标值上的完整合计。若 \(I\ne\varnothing\)，用 \(\mathsf A_I\) 的算子范数乘 \(\mathsf B_J\) 的 HS 范数；若 \(I=\varnothing\) 则反向。空集 HS 界只在合 q 后取 (4)。统一得到
\[
                 \sum_q\|M_{I,J}\|_{\rm HS}^2
                           \lesssim Q R_* C B .                     \tag{7}
\]

在 (5) 的两条记录间考虑三类位置等式：\(\{d,u\}\) 与 \(\{d',u'\}\)，\(\{s,t\}\) 与 \(\{s',t'\}\)，\(\{|n|,|m|\}\) 与 \(\{|n'|,|m'|\}\)。每类四种方向，共十二个事件。任意非空事件组的交集中，每一类等式要么互相矛盾，要么是一组部分匹配，因为同一记录内部每类的两个值不同。取匹配确定的第一条记录标记 \(I,J\) 及第二条的 \(I',J'\)。按匹配边给共同指标排序，两个 \(M_{I,J},M_{I',J'}\) 只需分别置换张量坐标并对不在本侧窗内的值补零。其 HS 内积恰是该交集的贡献，因为未标的值仍自由，允许自然发生别的重合。混合的左右复用、交换次序均如此，不要求某一单项为正；Cauchy 对共同指标及 q 取两个 (7) 的几何平均。最后对十二个事件作有限容斥，故复用并集有符号合计的绝对值 \(\lesssim Q R_* C B\)。

比较 (5)：
\[
 \frac{R_* C B}{T^2}\left(\frac Q{Q_0}\right)^2
   =\frac{F^2 C}Q\left(\frac Q{Q_0}\right)^2
   \lesssim \frac{F^2 C}{Q_0}
   \lesssim A^{f+c-.665}
   \le A^{-.008598}
\]
至上述小幂，保守可取 \(-.008\)。这里保留了 \(Q/Q_0\) 的实际尺度，并未把 Q 下端当作 \(Q_0\)。

**剩余目标。** 只需在 (5) 原两条 q 同余、两个模 g 同类及原相位下，控制八枚真素数两两不同、四个非零频率绝对值两两不同的合计，要求其实部上界为 (5) 右侧某个固定负幂节省。每条记录 \(n u t-m d s=q k\)，\(0<|k|\lesssim H\)，\((k,dust)=1\)，由逐个真素数模去可见；特别 \(D-D'\) 不可能有理为零，因模 d 第一分子 \(n u t\) 非零、第二分母与 d 互素。**这些非退化条件不直接给有符号幂省。**

---

# 31.16 真二素：短预置素数的完整联动平方，只余四枚相异右标记

**结论范围。** 沿《未除 g 的精确分母与长素数上的联动平移》（长素数稿）的 (1)–(4) 物理检测，但把预置素数改为 \(p\asymp A^{.060}\)。与其 \(p\asymp A^{.326}\) 的展开是替代关系；不沿用该稿的 \(p>N F\)、\(p>B\)、\(d\mapsto h\bar d\) 单射、去 p 均值或任何 h 选包。本稿在新的**全 h 联动平方**内支付两条记录的右标记任有一枚相同的所有项。余下的四枚相异右素数配对仍是未证条件。

## 1. 原检测的四种分支

沿 D《保留真 Y 的精确分母式，零轴与双非零斜率》§1，从逐类正平方取得 \(u>d,\ d\equiv u(g),\ dY-uY'=Ag\)，并用后两条件及 \((d,g)=1\) 在精确等号处去掉冗余的 \(Y\equiv Y'(g)\)。保留原 \(W_g,w_2\)，所有 \(u,d\sim N,\ s,t\sim S\) 都是真素数且不整除 A。仍用
\[
 C=NS,\quad F=N/P,\quad R=A/P,\quad H=C^2/(A F),\quad
 F A^{-\kappa}\le g\ll F,\quad G=Ag,\quad Q_0=g A^{.665}.
\]
指数 \(\nu,\pi,\eta\) 各在 \(.275288,.499582,.061696\) 的 \(\pm.000010\)，\(.166050<j_0<.172850\)，
\(\sigma=\pi-j_0,\ f=\nu-j_0-\eta,\ c=\nu+\sigma\) 对应 S,F,C。由此 \(c-f=\pi+\eta,\ f\le.047562,\ \sigma\le.333542\)。\(\lesssim\) 允许任意小预定幂及 \(A^{O(\epsilon+\kappa)}\)；全部固定阶选择后再取 \(\epsilon,\kappa\) 足够小，以下小幂总损失取低于 .0002。

改取 \(U=A^{.060},\ \mathcal P=\{p\in[U,2U]\text{ 真素数}:p\nmid A\}\)，均匀平均。故 \(g<p<d,u,s,t,\ \#\mathcal P\gtrsim U\)。长素数稿 (1) 对 \(b_*=dY-uY'-G\) 仍逐 p 严格成立，记 \(x=q/Q_0\) 于 \(p\mid q\)，\(x=pq/Q_0\) 于 \(p\nmid q\)，\(\tau=pG/Q_0^2\)。Poisson 后的实际条件、实帽及相位为
\[
 \begin{aligned}
  n&\equiv a d s+b_1 q\bmod qs,\quad 0<b_1<s,\quad (a,q)=1,\\
  m&\equiv a u t+b_2 q\bmod qt,\quad 0<b_2<t,\\
  \mathcal W&=\alpha_u\bar\alpha_d\beta_s\bar\beta_t
    \frac{S^2}{st}w_2((u-d)/(gP))
      \widehat W_g\left(-\frac{nR}{q s}-\frac{v dR}G,
                            \frac{mR}{q t}+\frac{v uR}G\right),
            \qquad {\rm e}_q(-G a){\rm e}(-v) .
 \end{aligned}                                                       \tag{1}
\]
这里 m 改记长素数稿的 \(n'\)，非原物理 m。相对逐 g 的 A 基准，前因子为 \(1/(gP^2 S^2)\)。令 \(q\asymp Q,\ 1+|v|\asymp V\)，窄带 \(|v|\le A^\epsilon\) 取 \(V=1\)。则 \(|n|,|m|\lesssim S Q V/R\)，含真实中心 \(F/g\) 的伸缩。

* 小 x 即 \(x\le2 B_*\tau\)（\(B_*\) 为长素数稿的物理帽上界），长素数稿 §1 的积分分部给 \(QV\lesssim G/Q_0=A^{.335}\) 于 \(p\nmid q\)，\(QV\lesssim pG/Q_0\lesssim A^{.395}\) 于 \(p\mid q\)。故两频长度指数分别至多 \(-.103702,-.043702\)，必同为零。第一同余迫使 \(s\mid q,\ q\mid ds\)，第二同理，故 \(q=s=t\)。有 \(p\nmid q\)，两 \(b_i\) 唯一且非零，单位分子合得 \(c_q(G)=-1\)。按 \(\int|\Omega_{p,q}|\lesssim G/(Q_0 q)\) 计，相对费用 \(\lesssim (F/g)^2 A^{.335}/S^2\lesssim A^{-.318444}\)。小 x 中含 p 支为空。
* 大 x 即 \(x>2B_*\tau\)，实偏移为窄带，记
\[
 B=\frac{S Q}R=\frac{C Q}{A F},\qquad
 (\log_A B)-\nu \le \sigma+.665-1\le-.001458
\]
至小幂。若 \(p\nmid q\) 则 \(Q\ll Q_0/U\)，若 \(p\mid q\) 则 \(Q\ll Q_0\)。两支各自合预置 p 后的共同标量绝对值 \(\lesssim G/(Q_0 Q)\)：缺 p 时来自
\((G/(Q_0 q))\sum_{j\ge1}w(p q j/Q_0)/j\)；含 p 时来自
\((pG/(Q_0 q))\sum_{j\ge1}w(qj/Q_0)/j\)，但每 q 至多常数个 p，已除 \(\#\mathcal P\)。两式都还带 \(c_p\widehat{\Phi(\cdot/B_*)}(v)\)。
* 大 x 若 \(n=0\)，则 \(q=s\) 或 \(ds\)。前者必在小 x（\(p\ne s,\ \sigma<.335\)）。后者 \(p\nmid q,\ b_1\equiv-a\bmod s\)，\(m=0\) 不可能，由 \(u\ne d\) 与两素数尺度分开。且 \(t=s\) 会迫使 \(s\mid m\)，也不可能。故 \((u t,q)=1\)，\(|m|\lesssim C^2/(A F)=H\)，每个非零 m 至多一个 \(a\equiv m\overline{ut}\bmod q\)。按 \(N^2/g,\ S^2,\ H\) 计标签，费用至多 \(\lesssim H A^{.335}/C\lesssim A^{-.103702}\)。反向相同。
* 两频非零时，若 d 或 s 整除 q 则它也整除 n，矛盾；故 \((d s,q)=1\)，从而 \((n,q)=1\)。另一端同理。特别 \(p\mid q\) 时**仍要保留** \((p,nm)=1\) 的门，不能从 \(p>B\) 推出。反向 \(b_i\) 由 (1) 唯一恢复，非零因 \(0<|n|,|m|<s,t\)。把 a 合回，仍有 \(q\mid n u t-m d s\) 与 \({\rm e}_q(-G n\overline{ds})\)。

## 2. 整带和未移位列的精确预算

在上述窄带上，按长素数稿 §§2–4 先分离实窗，保留不交真 d,u 子窗和 \(u>d\)，再分离列内光滑帽。固定一个共同模式，第一端标签权写 \(\alpha_1(d)\beta_1(s)w_1(n/B)\)，另一端写相应的共轭。各权有界至小幂，\(w_i\) 截尾、变差及近零完整积分沿长素数稿；外部 q,v 模式及原约分权仍有共同可积包络。记
\[
 U_{1,q}(d_0,z)=\sum_{\substack{d\equiv d_0(g),\, d,s,n\\
                   0<|n|\lesssim B,\ (dsn,q)=1\\ n\equiv z d s(q)}}
                  \alpha_1(d)\beta_1(s) w_1(n/B),\qquad z(q)^* .
\]
第二列 \(U_{2,q}\) 同样用 \(u,t,m\)。记 \(\mathfrak N_i=\sum_{q\asymp Q,d_0,z(q)^*}|U_{i,q}(d_0,z)|^2\)。这是正平方，允许在各自能用同一系数的 q 上放宽。

长素数稿 (5)–(6) 的窄带证明只用真 d、s 的长度、n 的变差与零积分、模 g 类及 q 的单位门，不需要 p 的大小。具体地，\(\rho=\log_A Q\)，分原乘法导子 \(k\asymp K,\ \xi=\log_A K\)，有
\[
 \frac{G}{g P^2 S^2 Q_0 Q}\,\mathfrak N_i
 \ \lesssim\ \max_{K\ll Q}
    \frac{G}{Q_0 Q}\min\left\{1+K^2/S,\quad
                              g K B/C+g B^2/K\right\}
 \ \lesssim\ A^{\,\max\{.335-\rho,\ \rho-.665,\
                .335+(4\nu+3\sigma-2f-4+\rho)/3\}} .                \tag{2}
\]
第一步是单位 Parseval（前因子 \(1/(gP^2 S^2\varphi(q))\lesssim g/(C^2 Q)\)）后，非主 n 列取 Pólya–Vinogradov、主列取原实帽 Euler 比较、s 单列大筛，或把共轭 n 合向 d,s 同一乘积后用三列大筛。第一、三指数不超过 \(-.103702,-.091908\)，因 \(1+f-c\le\rho\le.665+f\) 至小幂。

于是 \(p\nmid q\) 的大 x 双非零全部支付，因 \(\rho-.665\le f-.060\le-.012438\)。含 p 支的 \(Q\le A^{.662}\) 亦付，费用 \(\lesssim A^{-.003}\)。剩余只在
\[
        q=p b,\quad A^{.662}<Q\ll Q_0,\quad
        b\asymp L=Q/U,\qquad L\ge A^{.602}.                         \tag{3}
\]
不删 \(p\mid b\)。此时 (2) 最坏项为 \(A^{\rho-.665}=Q/A^{.665}\)，去掉前因子有
\[
             \mathfrak N_i\lesssim
           \frac{g P^2 S^2 Q^2}{A}\lesssim Q C B .                  \tag{4}
\]
末步用 \(B=C Q/(A F)\) 和 \(g/F\ll1\)。对每 q 若按其预置 p 重复计数只增加常数。

## 3. 全 h 与同一个矩阵的两个方向

在 (3) 且两频非零处，完整 \(q\mid n u t-m d s\) 下没有 \(s=t\)，因为否则 \(q\mid n u-m d\) 而 \(0<|n u-m d|\lesssim N B\ll Q\)。非零由真 \(u\ne d\)、\(0<|n|<d\) 强制。故可在联动**之前**选择只保留不同 s,t。下文矩阵乘积先包括对角 s=t，再在原和处把它置零。

固定 \(p,b\) 和 \(h=0,\ldots,p-1\)。两矩阵的行都是右素数，按各自真实区间支集补零到统一集合；列是 \((d_0\bmod g,r\bmod b)\) 的单位类对，\((g,b)\) 不受限制。定义
\[
 \begin{split}
 \mathsf A_h(s;d_0,r)
   &=\sum_{\substack{d\equiv d_0(g),\,0<|n|\lesssim B\\
        (dsn,q)=1,\ n\equiv r d s(b)}}\alpha_1(d) w_1(n/B)
                        {\rm e}_q(h n\overline{ds}),\\
 \mathsf B_j(t;d_0,r)
   &=\sum_{\substack{u\equiv d_0(g),\,0<|m|\lesssim B\\
        (utm,q)=1,\ m\equiv r u t(b)}}\alpha_2(u) w_2(m/B)
                        {\rm e}_q(j m\overline{ut}).
 \end{split}                                                        \tag{5}
\]
右素数的系数 \(\beta_i\) 暂不放进矩阵。写
\[
 M_h=\mathsf A_h\mathsf B_{h+G}^*,\quad
 L_h(s,t)=\mathbf1_{s\ne t}\beta_1(s)\overline{\beta_2(t)} M_h(s,t),
                \qquad W_h=\sum_{s,t} L_h(s,t).
\]
这里 \(h+G\) 先取该整数值。h 增加 p 时，(5) 两矩阵的同列均乘 \({\rm e}_b(r)\)，所以 \(M_h\) 是严格 p 周期的，单矩阵本身未必是。下文 \(\mathbb S\) 记 \(\sum_{(p,b)\text{ 如 (3)}}p^{-1}\sum_{h(p)}\)，不含 \(\omega_{p,b}\)；\(\omega_{p,b}\) 为长素数稿 §4 的剩余真实外权，含 \(\sum_j w(qj/Q_0)/j\)，但 p 的大小已换过，按新值提出 \(G/(Q_0 Q)\) 后仍为有界至小幂。

用 \(X=n/(ds),\ Y=m/(ut),\ D=X-Y\) 表示单位分母的有理数，模数整除均指清分母后的整数分子。每条记录在 (5) 要求 \(b\mid D\)。因此
\[
 \frac1p\sum_{h(p)}{\rm e}_q(hD-GY)
                  =\mathbf1_{q\mid D}\,{\rm e}_q(-G X).
\]
确实若 \(n u t-m d s=b k\)，则 h 相位为 \({\rm e}_p(h k\overline{d u s t})\)。即使 \(p\mid b\) 也完全等价于 \(p b\mid n u t-m d s\)，不是同时要求模 p 与模 b 两条同余。于是 \(\mathbb S(\omega_{p,b} W_h)\) 正是剩余配对。按原权 Cauchy 及 \(\mathbb S|\omega_{p,b}|^2\lesssim Q\)，设
\[
         T=C B/F,\qquad \mathcal H=\mathbb S|W_h|^2 .
\]
充分目标为
\[
                        \mathcal H\lesssim Q T^2 A^{-\delta}.        \tag{6}
\]
确实原前因子乘 \(Q T\) 为
\(G Q T/(gP^2 S^2 Q_0 Q)=Q/Q_0\ll1\)。对应 (6) 的原线性余量只取半指数。

令 \(a_v\) 为包含对应 \(\alpha_i,\beta_i,w_i\) 的一条记录 \(v=(d,u,s,t,n,m)\) 的真实权，且 \(s\ne t\)。对另一条记录加撇。展开 (6)，仍精确保留
\[
 \mathcal H=
   \sum_{p,b}\sum_{\substack{v,v':\,b\mid D,\ b\mid D'\\q\mid D-D'}}
         a_v\overline{a_{v'}}{\rm e}_q(-G(Y-Y')).                    \tag{7}
\]
不能同时把 \(q\mid D,\ q\mid D'\) 各自加回，也没有在 h 上删去 \(0,-G\) 两个端点。

## 4. 逐个 h 控制 Gram 的绝对行和

记 \(R_*=N^2 B^2 S/L\)。则一致有
\[
 \|\mathsf A_h\|_{\rm op}^2,\ \|\mathsf B_{h+G}\|_{\rm op}^2
             \lesssim R_*,\qquad
 \|\mathsf A_h\|_{\rm HS}^2,\ \|\mathsf B_{h+G}\|_{\rm HS}^2
             \lesssim C B .                                         \tag{8}
\]
先固定第一侧 Gram \(\mathsf A_h\mathsf A_h^*\) 的行 s，对另行 t 和同列 \((d_0,r)\) 的展开逐项取绝对值。两份同侧记录记 \(d,n\) 和 \(u,m\)，此处 u 与 d 都取第一侧窗，允许相等，亦允许 s=t。给定所有标签时 \(d_0,r\) 至多一种；必有
\[
                      n u t\equiv m d s\bmod b .
\]
固定 d 和**第二份的 m**，选择数 \(\lesssim N B\)。只为求正上界，放弃 \(u\equiv d(g)\)。非零整数 \(n u t\) 在长 \(\lesssim N B S\) 的窗内落在一类，至多
\(O(1+ A^{O(\epsilon+\kappa)} N B S/b)\) 种。每个的 n,u,t 分解只费除数界。这里
\[
 \frac{N B S}{b}\asymp\frac{C^2 U}{A F}=U H\gg1,\qquad
 \frac{N B}b\asymp \frac{N C U}{A F}\ll1 .
\]
故每行绝对和 \(\lesssim R_*\)，Hermitian 对称及 Schur 界给第一式。第二侧同证。对于 HS 界，固定 s 和列后，若两份 \(d,n\) 与 \(u,m\) 给出相同记录位置，必有 \(b\mid n u-m d\)。因 \(N B/b\ll1\)，故 \(n u=m d\)。真素数 \(d,u\) 均大于两频，迫使 \(d=u,\ n=m\)。每格至多一条，每个 \(d,s,n\) 又至多一格，故 HS 界成立。未把不同列当成随机独立。

写 \(v_1\) 为列向量取值 \(\overline{\beta_1(s)}\)，\(v_2\) 取 \(\overline{\beta_2(t)}\)。由全 h 正交，
\[
 \mathbb S\|\mathsf A_h^*v_1\|_2^2,\quad
 \mathbb S\|\mathsf B_{h+G}^*v_2\|_2^2
                      \lesssim Q C B .                             \tag{9}
\]
第一式在每个 \((d_0,r)\) 先展开，h 令两条 \(X\equiv X'\bmod q\)，合 r 后正是 (4) 的 \(U_{1,q}\) 平方。第二式同理，因为 \(Y\equiv Y'\bmod q\) 时额外的 G 相位为 1。每 q 按允许的 p 除数计费。这一步仍保留完整的原 \(\beta_i\) 真列，不用 \(\|\beta_i\|_2^2\) 再付 S。

## 5. 四个复用位置和两个交集

对固定 h 写 \(x_s=\sum_t L_h(s,t),\ y_t=\sum_s L_h(s,t)\)。先不去对角，则两向量范数分别至多
\(\lesssim\|\mathsf A_h\|_{\rm op}\|\mathsf B_{h+G}^*v_2\|_2\) 及
\(\lesssim\|\mathsf B_{h+G}\|_{\rm op}\|\mathsf A_h^*v_1\|_2\)；第二个可先取共轭。实际去掉的对角，其平方范数至多 \(\lesssim\|M_h\|_{\rm HS}^2\)，且逐点
\[
         \|M_h\|_{\rm HS}^2
            \le \|\mathsf A_h\|_{\rm op}^2\|\mathsf B_{h+G}\|_{\rm HS}^2
            \lesssim R_* C B .
\]
由 (8)(9) 及平方三角界，
\[
        \mathbb S\left(\|x\|_2^2+\|y\|_2^2+\|L_h\|_{\rm HS}^2\right)
                         \lesssim Q R_* C B .                       \tag{10}
\]
现在在 (7) 的全 h 平方里取所有 \(\{s,t\}\cap\{s',t'\}\ne\varnothing\) 的记录。相同方向 \(s=s'\) 与 \(t=t'\) 各给 \(\|x\|_2^2,\|y\|_2^2\)；反向 \(s=t'\) 与 \(t=s'\) 各给 \(\sum_s x_s\overline{y_s}\) 和其共轭，后两者并非分别正量。因每条记录内部两枚相异，四个事件的非空二重交只有
\((s,t)=(s',t')\) 和 \((s,t)=(t',s')\)。前者为 \(\|L_h\|_{\rm HS}^2\)，后者为 \(\sum_{s,t} L_h(s,t)\overline{L_h(t,s)}\)，没有三重交。因此并集按四项加、两项减，取总绝对值由 (10) 控制。

由 \(L=Q/U,\ B=CQ/(A F)\)，除以 (6) 目标尺度得
\[
 \frac{R_* C B}{T^2}=\frac{F^2 N B}{L}
      =\frac{F N^2 S U}{A},\qquad
 f+2\nu+\sigma+.060-1
       \le .047562+.550596+.333542+.060-1=-.008300 .
\]
故 (7) 的右标记任有复用之完整并集 \(\ll Q T^2 A^{-.008}\)。这里用同一 Q 带的真 b 长度，不把不同带的 N B 上界与 b 下界拼接。未对有符号和中的个别物理交叉逐项删去，也未假设复用以外的记录逐项为正。

**还缺的输入。** 在 (7) 的相同权、全部单位门和同一 \(b\mid D,\ b\mid D',\ q\mid D-D'\) 下，只余 \(s,t,s',t'\) 两两不同的合计，需要其实部 \(\lesssim Q T^2 A^{-\delta}\) 对某固定 \(\delta>0\) 成立。两枚左标记在两条记录间可以复用。此时 \(D-D'\) 不会为有理零：每条 D 已既约，模 s 时第一分子 \(n u t\not\equiv0\)，另条分母与 s 互素。本稿**不**给出这个四异项的联合估计。

---

# 31.16 真二素：长素数上联动平方中的双右标记复用

沿《未除 g 的精确分母与长素数上的联动平移》（长素数稿）(4) 的**整带**，即去除两侧单位均值之前。下文从 (4) 直接取全 h 联动平方，另与该稿 (8) 的挖孔 Fourier 口径区别。只证明此平方中两份右素数的无序对相同的全部项可付；还须估无序对不同的部分。

## 1. 实际双非零和与一个充分平方

保留原 \(G=Ag,\ C=NS,\ F=N/P,\ F A^{-\kappa}\le g\ll F\)，独立素数 \(p\in\mathcal P\subset[U,2U],\ U=A^{.326},\ p\nmid A\)，以及
\[
 Q_0=g A^{.665},\quad A^{.662}<Q\ll Q_0,\quad q=p b\asymp Q,\quad
 (p,b)=1,\quad b\asymp L=Q/U,\quad B=S Q/R=C Q/(A F).
\]
所有位置、物理截帽和 \(e(-v)\) 如长素数稿；这里 \(V=1\) 至小幂。固定该稿 §4 的模式，真实剩余系数仍为 \(\omega_{p,b}\)，含约分和及 q 模式。以 \(\lesssim\) 记任意小固定幂、对数幂和所有 \(A^{O(\kappa+\epsilon)}\) 成本，选参数使以下**总平方指数**的附加损失小于 .000208。这里使用真素数的 .000722 窗口间隔，不为这些原倍段另作有固定幂的伸缩。

在 (4) 中先去 \(s=t\)。若相同，因 \((q,s)=1\)，必 \(q\mid n u-n'd\)；非零整数 \(n u-n'd\) 的绝对值 \(\lesssim B N\ll Q\)，矛盾。其非零由 \(d\ne u,\ 0<|n|<d\) 得到。只在这个整带的完整同余上先删，不能在没有同余的正平方里后删。

以 \(v_1=(d,u,s,t,n,m)\) 为一条记录，m 代表 (4) 的 \(n'\)，与原物理 m 无关。设
\[
 X=\frac n{d s},\qquad Y=\frac m{u t},\qquad
 D=X-Y=\frac{n u t-m d s}{d u s t}.
\]
其中 \(d,u\sim N,\ s,t\sim S\) 均为真素数，\(u>d,\ d\equiv u(g)\)，d,u 在不交窗内，\(s\ne t\)。还有
\(0<|n|,|m|\lesssim B<d,u,s,t\)（含帽伸缩仍小于真素数），\((d u s t n m,b)=1\)。真实 p 自动与各标签互素。写 \(b\mid D\) 意味着 b 整除上述**整数分子**，等价于 \(X\equiv Y\bmod b\)。若 l 与分母互素，\({\rm e}_l(X)\) 一律按分母的模 l 逆元定义。每条记录的两列真实系数记 \(a_{v_1}\)，由原帽分离只取 \(|a_{v_1}|\lesssim1\)。

定义
\[
 W_{p,b}(h)=\sum_{v_1:\ b\mid D} a_{v_1}
               {\rm e}_{p b}\!\big(h X-(h+G)Y\big),\qquad h\bmod p . \tag{1}
\]
此式定义无歧义：h 增加 p 时相位所多为 \({\rm e}_b(D)=1\)。若 \(D_1=(n u t-m d s)/b\)，则 \({\rm e}_{p b}(hD)={\rm e}_p(hD_1\overline{d u s t})\)。所以
\[
 p^{-1}\sum_{h(p)} W_{p,b}(h)
       =\sum_{v_1:\ q\mid D} a_{v_1}{\rm e}_{q}(-G X).
\]
\({\rm e}_q(-G Y)\) 在 \(q\mid D\) 时才换成 \({\rm e}_q(-G X)\)。这正是长素数稿 (4) 的双非零内和，而非其低导子扣除后的 (8)；h 遍历全部 p 个值，未在 (1) 内声称 \(0,-G\) 两项为零。

设 \(T=N S B/F\)。由长素数稿 (9) 的同一归一，尚需
\[
 \left|\sum_{b,p}\omega_{p,b}p^{-1}\sum_h W_{p,b}(h)\right|
             \lesssim Q T (Q_0/Q) A^{-\delta}.
\]
在原位 Cauchy，因 \(\sum_{p,b}|\omega_{p,b}|^2\lesssim Q\)，一个**尚待证明**的充分目标为
\[
 \mathcal H:=\sum_{p,b} \frac1p\sum_{h(p)} |W_{p,b}(h)|^2
                  \lesssim Q T^2 A^{-\delta_1}.                      \tag{2}
\]
此处只把 \(Q_0/Q\gtrsim1\) 的余量放弃。\(\mathcal H\) 仍取上述真实 p,b，总体非负。

## 2. 保留相位的展开及完全有理对角

给另一条记录加星号。按 (1) 的有限正交精确有
\[
 \mathcal H=\sum_{p,b}
   \sum_{\substack{v_1,v_1^*:\ b\mid D,\ b\mid D^*\\q\mid D-D^*}}
       a_{v_1}\overline{a_{v_1^*}}\,
            {\rm e}_q\big(-G(Y-Y^*)\big).                            \tag{3}
\]
这里 \(q\mid D-D^*\) 仍指整除交叉相乘后的整数分子，因两分母都是单位。先有两条模 b 同余，所以 h 的模 p 正交等价于 \(p\mid (D-D^*)/b\)，清分母后正是所写的 q 同余。特别 \(q\mid D\) 和 \(q\mid D^*\) 不再各自要求，也不删除 \(G\) 的常数相位。

D 是非零既约实分数。模 d 或 s 时，分子等于 \(n u t\ne0\)（相应模下）；模 u 或 t 时，分子等于 \(-m d s\ne0\)。因此实有理数 \(D=D^*\) 迫使分母的四枚真素数完全相同；N,S 两段分开且 \(u>d,\ u^*>d^*\)，必有
\(d=d^*,\ u=u^*,\ \{s,t\}=\{s^*,t^*\}\)。固定第一条记录及第二对右素数的次序后，模 d 读 \(n^*\)，模 u 读 \(m^*\)，两非零短窗的直径均小于对应模数，故只有有界重数。**不要求**两对右素数的次序相同。

## 3. 固定 s,t 的真同类计数

对固定 b 和有序 \(s,t\) 且 \((s t,b)=1\)，记 \(\mathscr N_b(s,t)\) 为 (1) 中这对标记的记录数。因 \(b\gtrsim A^{.336}>N\)，有
\[
        \mathscr N_b(s,t)\lesssim
            \frac{N^2 B^2}{g b}+N b
          \lesssim \frac{N^2 B^2}{g b}.                             \tag{4}
\]
证明时才在单一计数中去掉合成权、两窗端点和素性，保留 \(d\equiv u(g)\)，取 d,u 分别落在长 \(O(N)\) 的固定正区间，n,m 在 \(0<|n|,|m|\lesssim B\) 的整区间，全部与 b 互素。此放大不改变 (3) 对实际行列式的单位要求。

用模 b 的单位群特征 \(\chi\)（非单位置零）检测 \(n u t\equiv m d s(b)\)。主特征给 (4) 首项，因为 \(\varphi(b)\gtrsim b\)，同类 d,u 至多 \(O(N^2/g)\)。每个非主特征的 n,m 两和各 \(\lesssim\sqrt b\)：设导子 \(r>1\) 和本原诱导 \(\chi_*\)，按
\[
 \chi(n)=\chi_*(n)\sum_{\delta\mid(n,b/r)}\mu(\delta)
\]
容斥，\((\delta,r)>1\) 时该子列为零，否则提出 \(\chi_*(\delta)\) 后对整数区间用 Pólya–Vinogradov。负 n 同理。d,u 按 \(d_0(g)\) 分开，求和 \(\chi\) 和 \(d_0\) 用 Cauchy；每端因 \(N\ll b\) 有
\[
 \frac1{\varphi(b)}\sum_{\chi(b)}\sum_{d_0(g)}
    \left|\sum_{d\equiv d_0(g)}\chi(d)\right|^2\ll N .
\]
确实模 b 的相同值已迫使整数相等；不把 \((b,g)=1\) 当作条件。故非主合计只费 \(N b\)。用
\[
 \log_A\frac{N b}{N^2 B^2/(g b)}
   \le f-\nu-2(c+.326-1-f)+o(1)
   =1.348-j_0-2\pi-3\eta+o(1)\le-.002252+o(1)
\]
得 (4)。此处 \(c=\nu+\sigma,\ f=\nu-j_0-\eta,\ \sigma=\pi-j_0\)，\(B/b\asymp C U/(A F)\)。

## 4. 两标记复用预算与未证余项

在 (3) 取 \(\{s,t\}=\{s^*,t^*\}\) 的所有项，记作 \(\mathcal H_2\)。令 \(R_1=S B\)。完全有理相等者由 §2 的有界重数及 (4) 得到
\[
 \lesssim Q\frac{N^2 R_1^2}{g L},
 \qquad\text{除 }Q T^2\text{ 后 }\lesssim\frac{F^2}{g L}
                   \lesssim A^{-.288438}.
\]
若 \(D-D^*\ne0\) 为实有理数，则先固定 b 和两条真实记录，p 必整除非零交叉分子，后者大小至多 A 的固定次幂，故满足要求的 p 至多常数个。这里先用共同的外窗 \(0<|n|,|m|\lesssim B\) 枚举，再按真实标签恢复 p；不同 p 的模式权不相加作无权替代。于是此部的绝对上界为
\[
 \lesssim L S^2\left(\frac{N^2 B^2}{g L}\right)^2,
 \qquad\text{除 }Q T^2\text{ 后 }\lesssim
        (F/g)^2\frac{N^2 B^2}{L^2 U}.
\]
最后的指数至多
\[
       2\nu+2(c+.326-1-f)-.326
          =2\nu+2(\pi+\eta)-2+.326\le -.000808 .
\]
端点取 \(\nu=.275298,\ \pi=.499592,\ \eta=.061706\)；并非固定 g 与 F 相等，额外 \(A^{2\kappa}\) 已计入小损失。故
\[
                      |\mathcal H_2|\ll Q T^2 A^{-.000600}.          \tag{5}
\]
剩余的是 (3) 中 \(\{s,t\}\ne\{s^*,t^*\}\) 的有符号合计，须有 \(O(Q T^2 A^{-\delta_1})\) 的实部上界；包含仅共享一枚右素数及四枚全异，也包含不同的左复用情形。这里 (5) 是对一个充分平方的子项费用；不把剩余当任意逐项非负，不宣称它由 (5) 或单 h 的边际范数自动控制。

---

# 31.16 真二素：长素数联动平移中事后选取的 h 包

这里**只对**《未除 g 的精确分母与长素数上的联动平移》（长素数稿）(8) 的同一带、同一对挖孔后去均值表使用。与《长素数上联动平方中的双右标记复用》从 (4) 另取的全 h 平方不作删项叠加。沿长素数稿
\[
 G=Ag,\qquad q=p b,\quad p\asymp U=A^{.326},\quad
 A^{.662}<Q\ll Q_0=g A^{.665},\quad p\nmid b,\quad b\asymp L=Q/U,
 \quad B=C Q/(A F),\qquad J=S B/L .
\]
固定长素数稿 §4 中共同于 p,b 的真实列与实模式，保留 \(\omega_{p,b}\)。允许每个 p,b（及模式）在看到两列后取任意 \(\mathcal H_{p,b}\subset\mathbb F_p\)，令 \(\#\mathcal H_{p,b}\le H_0\)。在 (8) 只取这些 h，但保 \(h\leftrightarrow h+G\)、两边同一 \(d_0\) 和 \(r\)，所得记作 \(\Gamma_{p,b}(\mathcal H)\)。以下证明
\[
 \left|\sum_{p,b}\omega_{p,b}\Gamma_{p,b}(\mathcal H)\right|
 \lesssim \frac{Q C B}{F}\ H_0 A^{-.050702}.                        \tag{1}
\]
故 \(H_0\le A^{.050}\) 整包过线。结论**不适用**逐 d、r 单独不同的选集，不是对所有 h 的联合节省。\(\lesssim\) 损任意小预定幂，总损失可先取小于 .0003。

## 1. 固定 b 后合 z 取一张共同差表

由长素数稿 (7) 暂去挖孔常数，记
\[
   P_z(x)=
       \sum_{\substack{s,n:\ 0<|n|\lesssim B,\ (sn,b)=1\\n\equiv z s(b)}}
         \beta_s w(n/B)\,{\rm e}_p(x n\overline{b s}),
       \qquad z\in(\mathbb Z/b)^\times ,
\]
其中 w 为本列实帽。p 与 s,n,b 均互素。非零 x 时 \(F_z(x)=P_z(x)+P_z(0)/(p-1)\)。以下先证任意事后每 p 选一个非零 \(a_p\bmod p\)，
\[
 \sum_{p}\sum_{d}\sum_{z(b)}^* |F_z(a_p\bar d)|^2
     \lesssim U^2 S B
          \left(\frac N U+
             \sqrt{\frac{N}{U L}\left(1+\frac{S^2 J}{U^2}\right)}\right).
                                                                        \tag{2}
\]
d 取这一列全部真素数原窗，仍可保 \((d,b)=1\)。拘束 \(p b\asymp Q\) 等 p 门在正量上可放宽，n 截尾、w、\(\beta_s\) 对全部 p 共同。

固定非零 x，展开 \(\sum_z |P_z(x)|^2\)。每个 s 只有一个满足 \(n\equiv z s(b)\) 的短窗 n，因 \(B/b\lesssim A^{-.112702}\)。故同 s 项至多 \(\lesssim S B\)。异 s,t 项用 \(n\equiv z s(b),\ n'\equiv z t(b)\)，给
\[
       \delta=\frac{n t-n's}{b},\qquad
       0<|\delta|\lesssim J,\qquad (\delta,st)=1,\qquad
       {\rm e}_p(x\delta\overline{st}).
\]
整数差非零且与 st 互素来自 \(0<|n|,|n'|<s,t\) 和 s,t 真素。固定 \(st,\delta\) 后，至多两个有序素数对，模 s,t 分别读出 n 和 \(n'\)，短窗直径严格小于对应模数，z 随之确定。差表
\[
              \mathcal D_p(x)=
        \sum_{st,\delta} c_{st,\delta}\,{\rm e}_p(x\delta\overline{st})
\]
因而重数有界，\(\sum|c_{st,\delta}|^2\lesssim S B J\)：合全部 \(n,t\) 共 \(\lesssim S B\) 对，固定后 \(n's\equiv nt(b)\) 的整数乘积在长 \(\lesssim S B\) 区间至多 \(O(1+S B/b)\lesssim J\) 种，各乘积的表示用除数界。所有 c 与 p 无关，除 \((st,p)=1\) 自动满足外，没有额外的 p 门。

用 #578 §1 中**进入乘法变换以前**的加性大筛。分母为至多两枚真素数的乘积，\(\log_A J\le .220840\)，宽度 \(\lesssim J/S^2\)。因此
\[
       \sum_p\sum_{x(p)}^*|\mathcal D_p(x)|^2
                   \lesssim (U^2+S^2 J) S B J .
\]
真 d 的长度小于 p，故 \(d\mapsto a_p\bar d\) 单射。按 p,d 先 Cauchy 再补全部 x，异项合计至多
\(\lesssim (U N)^{1/2}[(U^2+S^2 J) S B J]^{1/2}\)。除以 \(U^2 S B\) 正是 (2) 根式。挖孔项按刚才的全部同类对数有 \(\sum_z|P_z(0)|^2\lesssim S B J\)，除 \((p-1)^2\) 后更小，故用平方的三角上界即得 (2)。

## 2. 回同一有符号配对

在 (8) 的两列均已减去本 \(\Lambda\) 上均值。按挖孔零补的定义，第一列 \(h=0\) 和第二列 \(h+G=0\) 均为零，故只需非零两频。先每 p,b 选一个这样的 h。保留 \({\rm e}_b(-G\bar p r)\) 至 Cauchy，按 p、\(d_0,r\) 对原配对用二范数；每列内再对 \(d\equiv d_0(g)\) 作 Cauchy，至多 \(O(N/g)\) 个 d。因 \((d,b)=1\)，固定 d 时 \(z=rd\) 走完单位类。于是固定 b，任一侧的平方（含 \(1/p\)）至多
\[
       \lesssim \frac{N}{g U}
              \sum_p\sum_d\sum_{z(b)}^* |F_z(a_p\bar d)|^2,
\]
其中首侧 \(a_p=h\)，另侧 \(a_p=h+G\)，均可按实际选集取值。由 (2) 得括号外归一 \(U C B/g\)；合 b 共 \(O(Q/U)\) 种，再用 \(F/g\le A^\kappa\)。两项的指数依次至多
\[
 .275298-.326=-.050702,\qquad
   \tfrac12(.275298-.326-.336+
                   \max(0,2(.333542)+.220840-.652))=-.075389 .
\]
这证明单 h 的 (1)。对同一 \(\mathcal H_{p,b}\) 任意排序，缺项补零，逐序号应用单 h 结论后付 \(H_0\) 即得 (1)。没有把逐包三角费用当作全部 h 的正交。

---

# 31.16 真三素，整段 Farey 投影：四迹中全部时间和右标记复用

**范围。** 从《31.16 真三素 XY：把原 e 变成同一个短 Farey 投影》（投影稿）(1)–(3)，沿《模 t 真进程的六矩和一段原带权上界》（六矩稿）§1。这里保留同一首平方的原 \(\rho_{m_i}\)，取整段 \(d\ll E\)；也可直接在所需的任一 d 子集上做。本稿不要求已有的短分母节省。结果是**充分条件，还没有给出八异项的界**。下文 \(\lesssim\) 容许任意小幂；所有窗长可含固定对数幂。

## 1. 先保持同一个带权平方

记 \(\ell=\ell_0\sim L=L_0,\ F=N/L,\ J=M/L,\ K=J/T\)，其中
\(N=XY,\ M=ZW,\ t\sim T\) 为最小右真素数，\(\ell\) 为其余两枚之积。
\(c=c_0+\ell g\asymp N,\ (c_0,\ell)=1,\ 1\le c_0\le\ell,\ g\ll F\)。
\(m_0\equiv A\bar c_0(\ell)\) 取标准代表，
\[
 m_i=m_0+\ell i,\qquad Z_{g,i}=(c m_i-A)/\ell,\qquad
 b_i=\rho_{m_i},\quad X_{gi}=\psi(i/J_1) B_g(i),\quad
 B_g(i)=\sum_{t\sim T}\gamma_t\, D_{g,t}(i),\quad
 D_{g,t}(i)=\mathbf1_{t\mid Z_{g,i}}-1/t .
\]
\(I=\{i:|i|\le2J_1\},\ J_1\asymp_{\log}J\)；\(\psi\) 为六矩稿的实帽，在 b 的真支为 1。仍保留 \(t\nmid A\ell\)，\(|\gamma_t|\lesssim1\)，且 \(F<T<J<T^2,\ E<T\)。沿六矩稿可先付 \(c\mid A\) 和 \((c,A)>F\) 的行，相对投影稿 (3) 的费用 \(\lesssim N^{-1}+F^{-1}\)。以下扩大的 I 上 \(Z_{g,i}\ne0\)。记 \(u_{g,t}(i)=|D_{g,t}(i)|\)。逐点和逐列有
\[
 \sum_t u_{g,t}(i)\lesssim 1,\qquad
 \sum_{i\in I}u_{g,t}(i)\lesssim K.                                \tag{1}
\]
第一式真命中数用 \(Z_{g,i}\) 的除数界，均值另外用 \(\sum_t1/t\ll1\)，并不把均值也限在命中支。第二式真命中在 \(t\nmid c\) 时是一条模 t 进程，在 \(t\mid c\) 时为空；均值另付 \(O(J_1/t)\)。

令 \(\Theta\) 为投影稿 (3) 所留的共同既约 Farey 频率（\(d=1\) 取 0），\(n=\#\Theta\ll E^2\)，\(f_i=({\rm e}(\theta i))_{\theta\in\Theta},\ P_i=f_i f_i^*\)。在每组 \((\ell,c_0)\) 定义映射
\[
       (Yb)_{g,\theta}=\sum_{i\in I}X_{gi}b_i{\rm e}(\theta i).
\]
该组正平方是 \(\|Yb\|_2^2\)，同一 b 用在全部 g 和 \(\theta\)，\(\|b\|_2^2\lesssim J\)。\(Y Y^*\) 的同 g 块 \(\sum_i|X_{gi}|^2P_i\) 由加性大筛及 \(E^2<J\) 有算子范数 \(\lesssim J\)，整条块对角取最大值。

对 \(g\ne g'\)，置 \(c'=c_0+\ell g'\)。由
\(c' Z_{g,i}-c Z_{g',i}=A(g-g')\)，同一 t 在这对位置不能双真命中。因此在 \(X_{gi}\overline{X_{g'i}}\) 中删掉同一 t 的两中心积，逐 i 只差 \(\lesssim1/T\)：单真与均值用 (1)，双均值用 \(\sum_t t^{-2}\ll 1/T\)。由同一个大筛或极化，该差给每个非对角块的算子范数 \(\lesssim J/T\)。剩余块和正量记为
\[
 \begin{split}
 W&=\sum_i C_i P_i,\qquad C_i=\sum_{\lambda=(s,t),\,s\ne t} c_i(\lambda),
 \qquad c_i(s,t)=|\psi(i/J_1)|^2\gamma_s\bar\gamma_t D_{g,s}(i)D_{g',t}(i),\\
 \mathcal Z&=J^{-4}\operatorname{tr}((W W^*)^2),\qquad
 \langle \mathcal Z\rangle=(L^2 F^2)^{-1}
     \sum_{\ell,c_0}\sum_{g\ne g'}\mathcal Z .
 \end{split}                                                       \tag{2}
\]
对任意向量按 g 分块取二范数以非负矩阵 \((\|W_{gg'}\|_{\rm op})\) 控制，再取该矩阵的 Hilbert–Schmidt 范数，可得组内非对角算子范数
\(\lesssim F J/T + J F^{1/2}(\sum_{g\ne g'}\mathcal Z)^{1/4}\)。
合组用 Hölder，按 \(\mathcal U_{\rm tar}=L^2 F J^2\) 归一，
\[
 \frac{\mathcal U}{\mathcal U_{\rm tar}}
   \lesssim N^{-1}+F^{-1}+T^{-1}+\langle\mathcal Z\rangle^{1/4}.     \tag{3}
\]
真实 b 只在此步取二范数，以下不再用它充当共同光滑帽。

## 2. 真实模 t 进程上的同一个频率框

在 (2) 的四迹中，位置 \(r=1,2,3,4\) 的记录为 \((i_r,\lambda_r=(s_r,t_r))\)，\(s_r\ne t_r\)。令 \(i_5=i_1\)。未限制的四迹为
\[
 J^{-4}\sum_{i_1,\ldots,i_4;\,\lambda_1,\ldots,\lambda_4}
 c_{i_1}(\lambda_1)\overline{c_{i_2}(\lambda_2)}
 c_{i_3}(\lambda_3)\overline{c_{i_4}(\lambda_4)}
          \prod_{r=1}^4 (f_{i_r}^* f_{i_{r+1}}).                    \tag{4}
\]
对六个无序位置对 \(\{a,b\}\) 定义一个坏事件
\[
 i_a=i_b\quad\text{或}\quad
                 \{s_a,t_a\}\cap\{s_b,t_b\}\ne\varnothing .
\]
\(\mathcal R\) 专指 (4) 中无坏事件的有符号和，含 \(J^{-4}\)。使用按这**六个事件**的完整容斥，一条边内两枚都复用也只作一次并集。以下估非空边集的贡献。

任意向量 \(v\in\mathbb C^n\)，任一允许行 \(r=g,g'\) 和素数 t，有
\[
 \sum_{j\in I} u_{r,t}(j)|f_j^*v|^2\lesssim (K+E^2)\|v\|_2^2 .      \tag{5}
\]
真命中在 \(j=j_0+t a\) 上，a 长 \(O(K)\)。\(t>E\) 及各 d 的尺度余量保证乘 t 保持每个既约分母，频率 \(t\theta\) 仍以 \(\gg E^{-2}\) 分离，故加性大筛给出 (5)。无命中时这一项为零。均值用全框加性大筛除以 t，费用 \(\lesssim (J+E^2)/T\lesssim K\)。同 j 单点费用 \(\le n\|v\|^2\)。

若容斥只指定一条边，按其两端分别为 i,j 记
\[
 R_{ij}=\sum_{\lambda,\lambda'} c_i^{[a]}(\lambda)c_j^{[b]}(\lambda')
          \mathbf1_{\{i=j\ \mathrm{or}\ \lambda\cap\lambda'\ne\emptyset\}},
\]
其中 \(c^{[a]}\) 指 a 偶时取共轭、奇时不取，交集指忽略顺序的素数集合交。\(R_{ij}\) 本身有符号。由 (1) 先合两端未指定的标记，
\[
 |R_{ij}|\lesssim\mathbf1_{i=j}+
        \sum_{r,r'\in\{g,g'\}}\sum_p u_{r,p}(i)u_{r',p}(j).
\]
此处 p 遍历同一右素数表，是某一重合的标记。于是 (5)、(1) 给出两个方向共同的 Bessel 界
\[
 \sup_i\sum_j|R_{ij}|\,|f_j^* v|^2,\quad
 \sup_j\sum_i|R_{ij}|\,|f_i^* v|^2
        \ \lesssim\ B_0\|v\|^2,\qquad B_0=K+E^2 .                  \tag{6}
\]
这一步仅对**单条边**用 \(R\)，不以多个 \(R\) 的乘积代替共享标签的集体权。

## 3. 单边吸收及全部交集

单边若为相邻两位置，其余两位置求和后给 \(U=W W^*\) 或 \(W^*W\)。未归一化总绝对值至多
\[
 \begin{split}
 \sum_{i,j}|R_{ij}|\,|f_i^*f_j|\,|f_j^*U f_i|
 &\le \Big(\sum_{i,j}|R_{ij}|\,|f_i^*f_j|^2\Big)^{1/2}
      \Big(\sum_{i,j}|R_{ij}|\,|f_j^* U f_i|^2\Big)^{1/2}\\
 &\lesssim (B_0 J n)^{1/2}\big(B_0 J\operatorname{tr}(U^*U)\big)^{1/2}
     = B_0 J^3\sqrt n\,\sqrt{\mathcal Z}.
 \end{split}
\]
第二行先用 (6)，再用 \(\sum_i P_i\lesssim J\,\mathrm{Id}\)。若为相对两位置，其余两位置都合为同一个 \(V=W\) 或 \(W^*\)。未归一化上界改为
\[
 \sum_{i,j}|R_{ij}|\,|f_i^* V f_j|\,|f_j^* V f_i|
     \lesssim B_0 J\operatorname{tr}(V^*V)
     \le B_0 J^3\sqrt n\,\sqrt{\mathcal Z},
\]
由两个方向的 (6)、Cauchy 和特征值平方和。两者归一化后都是 \(\lesssim B_0\sqrt n\,\sqrt{\mathcal Z}/J\)。

指定**至少两条不同边**，以下均可取绝对值。令 \(\mathcal P_{ij}=f_i^* f_j\)，则 \(\mathcal P_{ii}=n\)，而 \(i\ne j\) 时 \(|\mathcal P_{ij}|\lesssim E\)，由投影稿 (4) 的完整本原 r 和。以互异时间数分四类。

* 四个时间全异。任取两条指定边，均须复用标记；其余边的限制可在非负计数中放开。两边若相交，先选中心点的整个 \((i,\lambda)\)，总权 \(\lesssim J\) 由 (1)。每个叶端须复用这两枚已定标记之一，选定标记和所在槽后，先合叶端另一枚标记，再合叶端 i，(1) 给 \(\lesssim K\)。**即使两个叶端复用同一枚**，它已在中心确定，只有两个独立叶和 \(K^2\)，没有另乘 T。剩余孤点费 \(\lesssim J\)。若两边不相交则每条先选一端再合另一端，各费 \(\lesssim JK\)。这也覆盖三角形、四边环及其余所有含至少两条边的图。归一化后费用 \(\lesssim E^4/T^2\)。
* 恰三个时间。唯一同时间对以外至少有一条指定边跨时间，须复用一枚标记。选该边一端的整个记录再合另一端，费用 \(\lesssim JK\)；另一独立时间费 \(\lesssim J\)，同时间的额外记录由 (1) 只费除数级。环乘积至多 \(\lesssim n E^3\)，归一化费用 \(\lesssim E^5/(JT)\)。
* 恰两个时间。包括三加一与两加两两种。环至少有两条边跨时间，环乘积至多 \(\lesssim E^6\)。所有标记用 (1) 逐点合计，归一化费用 \(\lesssim E^6/J^2\)。
* 全部同时间。环乘积为 \(n^4\)，费用 \(\lesssim E^8/J^3\)。

于是由容斥和 \(2ab\le a^2+b^2\) 吸收单边（小幂在平方后重新选），
\[
 \mathcal Z \le 2\Re\mathcal R+
       O_\epsilon\left(A^\epsilon
       \left\{\frac{E^2(K+E^2)^2}{J^2}
                       +\frac{E^4}{T^2}+\frac{E^5}{JT}
                       +\frac{E^6}{J^2}+\frac{E^8}{J^3}\right\}\right). \tag{7}
\]
若以 \(2\Re\mathcal R\) 写右端，(4) 的各相位和窗口在定义 \(\mathcal R\) 时必须原样保留；并未对四异时间的总和作逐项正性断言。

## 4. 端点和剩余输入

投影稿 §4 的 32 角点，单位 \(10^{-6}\)，\(j=\log_A J,\ \eta=\log_A E,\ a=\log_A T\)。\(K\ll E^2\) 一致成立。下列各行取最大值：
\[
 \begin{array}{c|r}
 3\eta-j&-39934\\
 4\eta-2a&-85276\\
 5\eta-j-a&-82572\\
 6\eta-2j&-79868\\
 8\eta-3j&-181508
 \end{array}
\]
所以 (7) 的误差可保守取 \(O(A^{-.079})\)。相应的**充分输入**是在同一真实行组上
\[
               \Re\langle\mathcal R\rangle\lesssim A^{-\delta}
            \qquad(\delta>0\text{ 固定}) .                          \tag{8}
\]
按 (3) 只取四分之一次幂，再由投影稿 (3) 回到线性和还须开平方。这里是整段投影的替代充分条件，而非异时间、八枚互异真素数的 (8) 已有证明。