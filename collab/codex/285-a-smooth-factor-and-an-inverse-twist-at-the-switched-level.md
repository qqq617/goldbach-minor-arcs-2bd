# 换层后的光滑列与逆元扭转列

## 1. 目标

[283 式 (7)](283-voronoi-on-the-difference-of-two-frequencies.md) 中非零模式的实际长度是 \(s q/Y\)。要利用相位中消去的那枚素数，需要在它所对应的层上求和。本文给出交换层之后使用的逐层平方界。这里用 \(X,Y\) 表示**换层后**两列的长度。

设 \(A\ge2\)，以下 \(U_1\lesssim U_2\) 表示允许 \(A^\epsilon\) 损失，对任意固定 \(\epsilon>0\) 成立。全部尺度、倒数和整数指标以 \(A\) 的固定幂为界。取
\[
 \begin{gathered}
  s\sim S\ \text{为素数},\quad S\ge A^{c_0},\quad
  1\lesssim X\lesssim S,\qquad S\lesssim Y\lesssim S^2,\qquad
   S^{1/4}\lesssim R\lesssim S^{3/5},\\
  P=s l,\qquad l\ge1,\quad s\nmid l,\qquad
  Z=\frac{XY}{S^2 l},\qquad
  \mathcal U=1+S/X,\quad \mathcal V=1+SR/Y .
 \end{gathered}                                                       \tag{1}
\]
\(c_0>0\) 固定。设 \((w,s)=1\)，\(|u_r|\le1,\ 0<|r|\le R A^{o(1)}\)，用 \({\rm e}_s(x)=\exp(2\pi i x/s)\)，定义
\[
 c_n=\frac1{\sqrt{XYR}}\sum_{jm=n}F(j/X)G(m/Y)
                        \sum_r u_r\,{\rm e}_s(w m\bar r).
                                                                         \tag{2}
\]
\(F,G\) 光滑支于固定正紧区间，归一化导数至多为固定对数幂。也可允许本文所需的有限阶导数为充分小的固定幂。式 (2) 无任何层外指标要求。乘 \(n^{i\xi}\) 的情形等价于给两个光滑权分别乘相应的复幂。

按 283 的归一化，在层 \(P\) 平凡特征的全纯谱、Maaß 尖点谱及连续谱，取高度 \(1+|t_g|\sim V\) 或全纯权 \(\asymp V\)，低处允许 \(V=1\)。在连续谱中只扣去两个本原来源特征都平凡且 \(|t_g|\le A^\delta\) 的部分，用星号表示。取 \(\delta>0\) 充分小，任何附加 Mellin 频率及光滑导数的尺度再取得远小于 \(A^\delta\)。例如对任意所需固定阶 \(i\)，允许 \(O_i(A^{(1+i)\delta'})\)，\(\delta'\) 可在 \(\delta\) 之后任意减小。置 \(\Omega=V^2/Z\)。则
\[
 \boxed{\displaystyle
    \sum_g^{V,*}\left|\sum_n c_n R_g(n)\right|^2
       \lesssim V^2(1+\Omega+\Omega^{-1})\, S^{1/4}\mathcal U\mathcal V .}       \tag{3}
\]
该式不要求 \(V^2\ge Z\)。低谱高的代价 \(V^2/\Omega=Z\) 在换层时由外层的 Bessel 权支付。

## 2. 两个初等平方和

**分数的重数。** \(a\sim U\) 为正整数，\(r\) 如 (2)，二者都与 \(s\) 互素。\(a\bar r\bmod s\) 的碰撞数及 \(r\bar a\bmod s\) 的碰撞数均
\[
       \lesssim U R(1+UR/S).
\]
因为 \(ar'\equiv a'r\bmod s\)，固定 \(a,r'\) 后选 \(a'r\) 再按除数拆分即可，负号不影响。故对任意单位 \(w_0\bmod s\)，任一类相位，有
\[
   \sum_{m\sim B}\left|\sum_{a,r} u_{a,r}{\rm e}_s(w_0 m a\bar r)\right|^2
        \lesssim (B+S) U R(1+UR/S),\quad |u_{a,r}|\le1 ,             \tag{4}
\]
取 \(r\bar a\) 亦然。用完整周期覆盖再正交。\(a\) 的范围可以任意删减。

**两列谱系数。** 令 \(\pi\) 为本原层 \(C\) 的表示，本原对连续谱也包括在内。记 \(w_\pi=|R_\pi(1)|^2\)，\(\lambda_\pi(m)\) 为中心 \(1/2\) 的本原系数。记 \(\vartheta=7/64\)。对任意两列 \(b_j,d_m\) 支于 \(j\ll I,\ m\ll T\)，
\[
 \sum_{\pi\ {\rm prim.}\ C}^{V} w_\pi
     \left|\sum_j b_j\lambda_\pi(j)\sum_m d_m\lambda_\pi(m)\right|^2
       \lesssim (V^2+IT/C)\|b\|_2^2\|d\|_2^2 .                        \tag{5}
\]
确实 \(\lambda_\pi(j)\lambda_\pi(m)=\sum_{h\mid(j,m),(h,C)=1}\lambda_\pi(jm/h^2)\)。固定 \(h\) 后合并指标的二范数至多为 \(A^{o(1)}\) 乘两列在 \(h\) 倍数上的二范数之积，由每个乘积的除数界得到。合计 \(h\) 用 Cauchy 与除数界，再用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)。这里对本原表示使用 \(R_\pi(n)=R_\pi(1)\lambda_\pi(n)\)，只限于本原层，不对一般旧形式这样写。负指标在 Maaß 情形只带奇偶因子，连续谱同样可分开。两种标量权均允许按 \(\pi\) 取模长不超过 1 的系数放在整个乘积之外。

## 3. 将旧形式缩放精确展开

用 [Assing–Blomer–Li 第 3 节式 (3.3) 及连续谱部分](https://arxiv.org/html/2005.13915#S3)、[Young 第 8、10 节](https://arxiv.org/pdf/1710.03624#page=19) 的正交分解。也可对照 [moments/010 式 (11)](moments/010-a-second-level-switch-without-subconvexity.md)。写 \(C\mid P,\ D_0=P/C\)。对层 \(C\) 的每个本原表示，其在层 \(P\) 的全部贡献以 \(A^{o(1)}\) 乘下式为界
\[
   w_\pi\sum_{D\mid D_0}\frac D{D_0}
         \left|\sum_{D\mid n} c_n\lambda_\pi(n/D)\right|^2.           \tag{6}
\]
从 \(C\) 到 \(P\) 的范数平方倍率是 \([\Gamma_0(C):\Gamma_0(P)]\ge D_0\)。缩放 \(g(Dz)\) 给出 \(\sqrt D\) 倍的归一化系数，全纯提升另含 \(D^{\kappa/2}\)，归一化后也是 \(\sqrt D\)。正交基变换的系数及个数至多 \(A^{o(1)}\)，故 (6) 由 Cauchy 即得。连续谱使用同一个层指数倍率，其理由是形式内积取自各尖点 \(y^{1/2+it}\) 项的平方和。提升到子群时按尖点宽度的相对倍数相加，即给总指数。归一化提升间的 Gram 矩阵与层外系数的正交化见上述两处。上下层归一化均用同一谱测度。

以下固定 \(C,D\)。置 \(h_i(X_1,X_2)=\sum_{j=0}^i X_1^j X_2^{i-j}\)，\(i<0\) 时为零。对 \(p^\alpha\Vert D\)，\(\alpha\ge1\)，令 \(\epsilon_p=\mathbf1_{p\nmid C}\)，\(\lambda=\lambda_\pi(p)\)，\(L_p(Z_1)=(1-\lambda Z_1+\epsilon_p Z_1^2)^{-1}\)。有形式恒等式
\[
 \frac{\sum_{i+j\ge\alpha}\lambda_\pi(p^{i+j-\alpha})X_1^i X_2^j}
      {L_p(X_1)L_p(X_2)}
     =h_\alpha-\lambda X_1 X_2 h_{\alpha-1}
                         +\epsilon_p X_1^2 X_2^2 h_{\alpha-2}.         \tag{7}
\]
因为分子等于
\((X_1^{\alpha+1}L_p(X_1)-X_2^{\alpha+1}L_p(X_2))/(X_1-X_2)\)。对 \(p\nmid D\)，相应右端是 \(1-\epsilon_p X_1 X_2\)。此处用到本原层坏素数的局部因子，其二次项为零。

相乘以后，来自 \(D\) 的选项用 \(b_1,b_2,k,k_2\) 记录，令 \(B=b_1 b_2\)，则
\[
    b_1,b_2\mid D,\quad B=D k k_2^2,\qquad
          k\mid(b_1,b_2),\qquad |\lambda_\pi(k)|\lesssim k^\vartheta.           \tag{8}
\]
\(k\) 来自第二项的那些素数，\(k_2\) 来自第三项，二者平方自由且互素。固定 \(D\) 时这样的选择数为 \(A^{o(1)}\)。其余素数给出一列 \(\mu(a), (a,CD)=1\)。于是 (6) 中的内和是下式的线性组合，系数为带符号的 \(\lambda_\pi(k)\)
\[
 \frac1{\sqrt{XYR}}
 \sum_{\substack{a\ge1\\ (a,CD)=1}}\mu(a)
  \sum_{j,m} F(b_1 a j/X)G(b_2 a m/Y)
       \lambda_\pi(j)\lambda_\pi(m)
       \sum_r u_r\,{\rm e}_s(w b_2 a m\bar r).                         \tag{9}
\]
这里形式乘法在整数 \(jm\) 上还原后，第二个原始槽位确为 \(b_2 a m\)，所以扭转必须含 \(b_2 a\)。

以下按 \(a\sim U\) 切块，\(U\gg1\)。设
\[
     I=X/(b_1U),\quad T=Y/(b_2U),\qquad
     Z_0=\frac{D k^{2\vartheta}}{D_0 B}\le \frac1{D_0}.
\]
若 \(I,T\) 小于固定正常数可直接略去。下文所有平方费用 \(E\) 均已包含 (6) 的 \(D/D_0\)、(8) 的 \(k^{2\vartheta}\)，以及 (9) 的归一化，并且除以 \(V^2\)。只需逐组证明 \(E\lesssim(1+\Omega+\Omega^{-1})S^{1/4}\mathcal U\mathcal V\)。

## 4. 较大的取出公因子

设 \(U\ge S^{1/4}\)。先限 \(s\nmid b_2 a\)。在 \(j/I,m/T,a/U\) 的归一化紧矩形用固定光滑帽及 Fourier 展开分离 \(F,G\)。每个模式都能把 \(j\) 列提出，剩余的 \(m\) 列正可使用 (4)。故 (5) 给
\[
   E\lesssim\frac{Z_0}U
       \left(1+\frac{S D_0}{\Omega B U^2}\right)
       \left(1+\frac{S b_2 U}{Y}\right)
       \left(1+\frac{UR}{S}\right).                                 \tag{10}
\]
实际 \(IT/(CV^2)\asymp S D_0/(\Omega B U^2)\)，二范数之积的平方以 \(I(T+S)UR(1+UR/S)\) 乘 \(A^{o(1)}\) 为界。这里在使用正交前合计了同一块的 \(a\)。

令 \(v_0=Y/S\gtrsim1\)。式 (10) 去掉 \(\Omega^{-1}\) 项后，用 \(b_2\le D_0,\ U\ll X\lesssim S\)，得到
\[
 \lesssim 1+1/v_0+R/S+ U R/(S v_0)\lesssim\mathcal V .
\]
余下乘上 \(\Omega\) 后，由 \(B\ge b_2,\ Z_0D_0\le1\) 得
\[
   \lesssim S/U^3+S/(v_0U^2)+R/U^2+R/(v_0U).                       \tag{11}
\]
第一项至多 \(S^{1/4}\)，第三项至多 \(S^{1/10+o(1)}\)。第二项需保留 \(v_0\)。由 (1) 的 \(S^{1/4}\lesssim R\)，第二项至多 \(S^{1/2}/v_0\lesssim S^{1/4}\mathcal V\)。第四项由 \(\mathcal V\) 控制。

若 \(s\mid b_2 a\)，按 \(a\) 单独用 (5)，对 \(r\) 用平凡界，再按三角不等式合计 \(U\) 个 \(a\) 得
\[
       E\lesssim R\left(\frac1{D_0}+\frac S{\Omega B U^2}\right).
\]
此时 \(s\mid D_0\)，因为 \(s\mid b_2\) 强迫 \(s\mid D\)，而 \(s\mid a\) 则有 \(s\nmid C\)。前一种情形 \(B\ge s\)，后一种情形 \(U\gg s\)，均符合所需界。

## 5. 较小的取出公因子

设 \(U\le S^{1/4}\)，于是 \(s\nmid a\)，且 \(UR/S\lesssim1\)。先限于 \(s\nmid b_2\)。对 (9) 中的 \(j,m\) 两列分别用 [283 式 (2)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md)。令
\[
   \kappa_0=\begin{cases}1&s\mid C,\\ s&s\nmid C,\end{cases}
       \qquad D_*=D_0/\kappa_0,\qquad W_C=C/(C,s) .
\]
因为 \(s\nmid l\)，\(s^2\nmid C\)，两列的变换导子分别为 \(C,\ s^2 W_C=s\kappa_0 C\)。各本原尖点形式在本原层为 Atkin–Lehner 本征形式。平凡特征下各相位只依赖于形式、矩阵和指标符号，不依赖于 \(a,r\)。连续谱本原对在 \(s\nmid C\) 时也由 283 第 3 节得到同样的对偶系数。只有平凡来源会产生极点，已在 (3) 中扣除其低谱高部分。保留的高谱高极点项由 283 第 3 节给出任意负幂，所有原始列和几何尺度为固定幂，故可合计。

准确地说，对每一个保留的本原表示，两个变换都可在约去第一系数后作用于 \(\lambda_\pi\) 列。第一列无扭转，第二列的对偶扭转变成
\[
        {\rm e}_s(\pm \overline{w b_2 W_C}\, r\bar a\, m').
\]
在新指标上得到的系数仍为 \(\lambda_\pi(j')\lambda_\pi(m')\)，即使指标与 \(C\) 不互素也成立。两变换的长度为
\[
      I_*=\frac{C V^2}I,\qquad T_*=\frac{s\kappa_0 C V^2}T,
      \qquad
      \frac{I_*T_*}{C V^2}\asymp\frac{\Omega B U^2}{D_*},\qquad
      \frac S{T_*}\asymp\frac{D_* S}{X b_2 U\Omega}.                 \tag{12}
\]
归一化前因子为 \(O(\sqrt{IT/(I_*T_*)})\)。实际 \(a\) 与 \(U\) 的比值在固定紧区间，故常数倍尺度变化可保留在归一化权里。

在 \(j'\asymp I_1,\ m'\asymp T_1\) 上置 \(\alpha=I_1/I_*,\ \beta=T_1/T_*\)，只需 \(\alpha,\beta\lesssim1\)。按 283 式 (6) 的变换界，各归一化导数的平方至多为 \(A^{o(1)}(\alpha\beta)^{-2\vartheta}\)。这里包括 \(a/U\) 的导数，因为 (5) 的积分中可把缩放 \(a/U\) 放在原来的光滑权中。对 \(j'/I_1,m'/T_1,a/U\) 做 Fourier 分离，每一模式的形式依赖仅在提出的有界系数中。于是 (4) 取 \(r\bar a\) 而 (5) 取 \(I_1,T_1\)，得到
\[
 \begin{split}
 E &\lesssim \frac{Z_0}U
     \left(1+\frac{\Omega B U^2}{D_*}\alpha\beta\right)
     (\alpha\beta)^{-2\vartheta}\alpha
                         \left(\beta+\frac S{T_*}\right).             \tag{13}
 \end{split}
\]
该式包含每个非空小频块的费用。为核对第二项的规范化，(4) 的平方和为 \(\lesssim(T_1+S)UR\)，另一列范数平方为 \(O(I_1)\)。二者乘 \(IT/(I_*T_*)\)，再除以 \(XYR\)，即得 (13) 中去掉谱长度项和两项系数权后的尺度。

式 (13) 中含 \(\Omega B U^2/D_*\) 的部分可直接用 \(\alpha,\beta\lesssim1\) 和 \(2\vartheta<1\)，上界为
\[
     \lesssim
        \Omega U\frac{D k^{2\vartheta}}{D_0 D_*}
            +\frac S X\frac{D k^{2\vartheta}}{D_0 b_2}
                \le \Omega U+ S/X
\]
在固定倍数内成立。因为 \(k\mid b_2,\ s\nmid b_2\)，有 \(k\mid D_*\) 且 \(k^{2\vartheta}\le b_2\)。对其余部分，\(\beta^{1-2\vartheta}\lesssim1\)，而 \(T_1\gg1\) 给出
\[
       \beta^{-2\vartheta}\frac S{T_*}
          \ll S^{2\vartheta}\left(\frac S{T_*}\right)^{1-2\vartheta}
          \ll S^{2\vartheta}\left(1+\frac S{T_*}\right).
\]
乘回 \(Z_0/U\le1/(D_0 U)\)，由 (12) 得费用至多 \(A^{o(1)} S^{2\vartheta}(1+S/(X\Omega))\)。这里 \(2\vartheta=7/32<1/4\)。

若 \(s\mid b_2\)，两列都无扭转，导子同为 \(C\)。只须对 \(r\) 用平凡界并逐 \(a\) 处理。由两次无扭转变换和 (5)，有
\[
  E\lesssim R Z_0\left(1+\frac{\Omega B U^2}{S D_0}\right)
    \lesssim R/D_0+\frac{R\Omega U^2}{S D_0^{1-2\vartheta}} .
\]
这里 \(D_0\ge s\)，故在 (1) 的范围足够。对小频率的节省来自两列的 \(\alpha^{1-2\vartheta}\beta^{1-2\vartheta}\)，此处没有加性正交中的 \(S\) 项。

两段在 \(U=S^{1/4}\) 交接。所有 \(D_0,D,b_1,b_2,k,k_2\) 选择、二进块及 Fourier 分离仅花 \(A^{o(1)}\)。合计得到 (3)。

## 6. 复核

[复算程序](check_285.py) 把 (7) 的 6,776 项系数与递推逐项比较，另对 86,247 组 \((C,D,j,m)\) 比较 (6) 与 (9) 的算术系数和扭转指标。模型包括 \(p\mid(C,D)\)、\(k_2>1\) 及零系数。还核对了 48 组分数碰撞、17,928 个对偶扭转和 15,660 组直接、对偶长度。测试使用满足局部递推的人工参数。

[局部 Lean](SwitchedInverseTwist.lean) 的 12 条引理覆盖生成函数分子、分数行列式、两套长度、大小公因子的分界及小指标幂次。谱大筛与各谱的变换仍为书面推导。
