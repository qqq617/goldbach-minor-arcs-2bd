# 31.16 顶频的移动圆周与第一盒双真整除
上游仍固定为 [#588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，此前真时钟、短外移位比较及第一盒原权见[22:04 核对稿](2026-12-17-3116-top-joint-windows.md)。

- **二素。** 同一真素 \(u,r\) 的高斯四异顶部，两边均可在原最高频。模 \(u\) 的实际差 \(|\kappa/q-\kappa'/q'|_u\le A^{.219}\) 无须任何实差限制（安全余量 .0018）。在这个有限差的真实远补部，也可付任一个预先固定中心处、半宽 \(A^{-.875}\) 的实差窗（.0017）。不能据此叠加出整条实差轴。另保每个完整 \(m\) 柱原值的中心化分解可付整圈差 \(\le A^{.296}\)（.0014），只留下该中心化全远核；未声称原未中心化整圈投影已付。
- **三素。** 在保两份真实外素 \(b,b'=b+a\) 的同一个 Fejér 原比较，前三道差都远时，移动 \(b\) 的规范化圆周差小于等于 \(A^{.1580}/B\) 仍可付；再在其真远补部，整模 \(c\) 圆周差小于等于 \(A^{.3255}/C\) 可付。两步各有安全余量 .0011，须真实恢复可能的零端点，再在同一比较中付任一外素的短斜率（六位置并集，阈值 A^.020），并将任一固定实差中心的窗扩大至 A^−.7080（安全余量 .0015，可保其他远差条件）。六外斜率都长、四道有限差及真实实差均远的交叉仍未证明。
- **第一盒。** 同 \(y\) 母正平方保住真实 \(g\) 号，改为两份不同 \(Q\) 的同一 \((\ell,\lambda)\) 方差；真实小行列式 \(|\Omega|\le A^{.112}\) 及共享任一右素数可在母不等式内反馈吸收。对剩下四异大 \(\Omega\)，主特征的恢复和两份真有理数完全相等另付。余为两条实际非零差分别受 \(w,p\) 整除的带权交叉。保留真实 \(g\) 与双 Kl 径向相关后，在**合模**预算中可付 \(M\le A^{.026}\)、实际第二非零整数商 \(|k|\le A^{.098}\) 的整块（.002）；另在全方向上，约去真实有理公因子后的第二非零商 \(|\Lambda|\le A^{.098}\) 也可付（.003）。两道约化差都大的有号主项仍未证。

各结果保留自己的实际正比较和书面分析输入。不声称冻结引理已证或整体已 Lean 形式化。

---

## 同 y 母正平方的一次有号 Gram：吸收所有等 Q 和两不同 Q 的近真整行列式

本页从 (279′) 的同 y **完整** p 类正比较重新起步，不从 (373′) 已删去 \(p\mid\det M_h\) 的普通斜率子部起步，也不使用另一套四循环的四个积 Q。条件 \((jW,c)=1\) 及 \(s,t\) 真不同素数、\((st,c)=1\) 全保。固定每个 c=pw，p=y，w=ξu，\(a=A\overline{p^2}\bmod w\)；已在原整单位 p 类内取模平方、用 Weil 去同类 Kl_p。定单位 \(\gamma(p)\)、有序 \(q=(s,t)\)，写 \(Q=st\)，原 \(a_q(W)=\sum_{t h_1-s h_2=W}\psi_{h_1}\bar\psi_{h_2}\) 仍只取非零真 h。定义
\[
 A_{q,\gamma}=\sum_{\substack{jW=\gamma(p)\\(jW,c)=1}}
     b_j\,a_q(W)\,{\rm Kl}_w(a jW\bar Q),\qquad
          P_c=\sum_{q,\gamma(p)^*}|A_{q,\gamma}|^2 .                 \tag{377′}
\]
每 c 目标为 \(P_c\lesssim C R^2 A^{-\epsilon}\)，\(C\asymp p w\)。支持 \(|W|\lesssim V,\ |h_i|\lesssim H\ll s,t\) 给每个 W 至多一对原 h，故 \(\sum_W|a_q(W)|^2\lesssim H^2\)；而
\[
                         (W,Q)=1                                     \tag{378′}
\]
是因为 \(W\equiv t h_1(s),\ W\equiv-s h_2(t)\)，两个 h 是真实非零小整数。不得把任意长度 V 的 W 权充当此处原标签。

### 1. 保住 (374′) 中 E 的符号：只开母正平方的一侧

记 \({\cal B}_c=\sum_{(j,c)=1}|b_j|^2\lesssim R\)。完整展开 (377′) 中第一个 A 的 Kl_w，变量由 \(z\in(\mathbb Z/w)^*\) 改 \(x=j/z\)；另一个 A 完整不动，得到精确式
\[
 P_c=w^{-1/2}\sum_{j,x(w)^*} b_j e_w(j\bar x)
   \sum_{q,W:(W,c)=1} a_q(W)\,e_w(a x W\bar Q)\,
                                 \overline{A_{q,jW(p)}} .
\]
此处 j 在原真帽和 c 单位门内，x 全部是单位。先对这整个 \((j,x)\) 作 Cauchy，第一因子平方正是 \(\varphi(w){\cal B}_c\)，不是早先绝对 \(\ell^1\) 的 \(p w^2\)。第二因子是非负整平方，**只在此刻**将 j 的 p 类补全至所有 \(\lambda\in(\mathbb Z/p)^*\)，并将 x 补全到全部加性模 w。因 \(|j|\lesssim D\ll p\)，原有号 j 在每个 p 类至多一个真实代表；有限伸缩使 D/p 的定幂余量不变。内表在 j 只依 \(j\bmod p\)，故两次补全合法。对 x 的 Parseval 给 w，恰抵消 Kl 的 \(w^{-1}\)。最终
\[
 \begin{split}
       P_c^2&\le\varphi(w){\cal B}_c\ {\cal Y}_c,\qquad
       {\cal Y}_c=\sum_{\lambda(p)^*,\,\ell(w)^*}
                   \left|\sum_q X_q(\ell,\lambda)\right|^2,\\
 X_q(\ell,\lambda)&=\sum_{\substack{(W,c)=1\\W/Q=\ell(w)}}
               \overline{a_q(W)}\, A_{q,\lambda W(p)} .              \tag{379′}
 \end{split}
\]
整体复共轭只为便于保 A 原定义；余下的第二个 Kl_w 的实参始终是 \(+a j'W_2/Q\)。\(\ell\) 是真实剩余列 \(W/Q\bmod w\)，不是 (357′) 的短整数 ℓ。没有对仍带相位的 x 或 y 各自作两次非正完成。等价地，若从 (374′) 看，先恢复所有 \(\theta=W_1/W_2(p)\) 的真实元，包括 det 支。令 \(d_\alpha(x)=b_{j_\alpha}e_w(j_\alpha\bar x)\)，其中 \(j_\alpha=\alpha(p)\) 若非原 j 则置零。矩阵
\[
 E_{\beta/\alpha}(x,y)=
        \sum_{\rho(p)^*}d_{\alpha\rho}(x)\overline{d_{\beta\rho}(y)}
\]
是提升到 \((\alpha,x),(\beta,y)\) 的正 Gram；每 θ 重复 \(\varphi(p)\) 次，故抬升双合系数是 \(1/[w\varphi(p)]\)。向量 Cauchy 的迹第一因子 \(\varphi(p)\varphi(w){\cal B}_c\)，另一因子在合 \((\alpha,\rho)\) 后每 \(\lambda=\alpha\rho\) 再重 \(\varphi(p)\) 次，这两份恰抵去前因子平方的 \(\varphi(p)^2\)。以整个另侧 A 保留的上面单 Kl 推导更直接，正是同一有号机制。若先把 E 换成逐点 \(|E|\)，不能得到 (379′)。

因此每 c 的充分平方预算为 \({\cal Y}_c\lesssim p^2 w R^3 A^{-\epsilon}\)。把 \(A_{q,\lambda W}\) 也展开时，完整同一六元组 \((q,h_1,h_2,h_3,h_4)\) 自配迫真 \(j=j'\)（D≪p）；它的费用至多 \(O(R^3 H^4)\)，相对 \(H^4/(p^2w)\) 约 −.18。这是新真实正量中自配的上界，非前稿 (376′) 中那个自配数字。

### 2. 等 Q 的整份反馈恰回母正量

对每 q 和固定 \(\ell\)，真 W 模 w 一类占位 \(\lesssim 1+V/w\)。固定 q,W 后，\(\lambda\mapsto\lambda W(p)\) 是单位群的置换。故
\[
 \sum_{\ell,\lambda}|X_q(\ell,\lambda)|^2
  \lesssim (1+V/w)\Big(\sum_W|a_q(W)|^2\Big)
                     \sum_\gamma |A_{q,\gamma}|^2 .
\]
相同无序积 \(Q=s t\) 至多两种有序真标签，按其两项 Cauchy（不要求两套帽相同），得到
\[
 {\cal Y}_{Q=Q'}\lesssim (1+V/w) H^2 P_c.                           \tag{380′}
\]
于是与 (379′) 搭配时，等 Q 的反馈系数相对母预算 \(p w R^2\) 是 \(H^2(1+V/w)/(pR)\)，上指数 \(.345320+(.372720-.349765)-.259950-.199815=-.091490\)。这一步用 (377′) 的**同一个** A；不是对切了 \(p\nmid\det M_h\) 或另一个径向条件的表声称有号单调性。

### 3. 保两次真实 Q：可同时吸收整个小整行列式图

将 (379′) 内未合 q 的顶点细化为 \(i=(q,W)\)，\(i'=(q',W')\)。共同外 \(\ell\) 真正给出
\(W/Q=W'/Q'(w)\)。令
\[
       g=(Q,Q'),\quad r=Q/g,\quad r'=Q'/g,\qquad
       \Omega(i,i')=(W r'-W'r)/w\in\mathbb Z .                     \tag{381′}
\]
因 \((Q Q',w)=1\)，g 可以在模 w 中消掉。不同 Q 可以共有恰一枚真素数；这时 g 是这枚真素数，Omega 的尺度不同于四素相异的 g=1，不删这部分。对任何给定 \(\ell\) 和一个真顶点 i，该图的
\[
           \#\{i':|\Omega(i,i')|\le U\}\lesssim 1+U .              \tag{382′}
\]
确实 g|Q 仅有限种。固定 g 和整数 Ω 后，(378′) 给 \(r'\equiv w\Omega\,\bar W(r)\)。因为 \(Q,Q'\asymp R^2\)，\(r'\asymp r\) 的整窗只有 O(1) 个候选，即便 r=1 也如此。每个 \(r'\) 唯定 \(Q'=g r'\)，取其至多两种有序真素数分解，再由 (381′) **唯一**读出 \(W'=(Wr'-w\Omega)/r\)；若不在真正 h 表中则没有边。反向同理。真实 W 可正可负；\(\Omega=0\) 的实等号只在 Q=Q′，因 \(W/Q,\ W'/Q'\) 均既约。反过来同 Q 全部顶点虽未必 Ω=0，却都有 \(|\Omega|\lesssim V/w\)。

对逐固定 \((\lambda,\ell)\) 的真顶点振幅 \(v_i=\bar a_q(W)A_{q,\lambda W}\)，仅在行列度 \(\lesssim1+U\) 的子图上用 \(2|v_i v_{i'}|\le |v_i|^2+|v_{i'}|^2\)；剩余边仍保完整符号。各 W 的局部单位使
\[
    \sum_{\ell,\lambda,i}|v_i|^2
       =\sum_{q}\sum_W |a_q(W)|^2\sum_\gamma |A_{q,\gamma}|^2
       \lesssim H^2 P_c .
\]
故该真实有号子图的绝对值 \(\lesssim (1+U) H^2 P_c\)，不另付刚才 (380′) 为合 W 才有的 \(1+V/w\)。取 \(U=A^{.112}\)，\(V/w\ll U\)，于是此子图一次涵盖 (380′) 及真实的部分不同 Q。由 (379′)，以 \(Y_{\rm far}\) 表 \(|\Omega|>U\) 的其余有号边，有
\[
  P_c^2\ \lesssim\
     wR H^2(1+U)\,P_c + wR\,\max(Y_{\rm far},0),\qquad
  \frac{H^2(1+U)}{pR}
          \le A^{.345320+.112-.259950-.199815+o(1)}
          =A^{-.002445+o(1)} .                                     \tag{383′}
\]
这给确切的 Young 反馈：若可证剩余一次上界
\(Y_{\rm far}\lesssim p^2 w R^3 A^{-\delta}\)，解真实二次不等式即得
\(P_c\lesssim p w R^2(A^{-.002445}+A^{-\delta/2})A^{o(1)}\)；也可首先合 c、以同一正量与相应权重 Cauchy/Young。**并没有**因为部分边可反馈而宣称母正量、或其任意线性子和、已支付。

### 4. 仍要证明什么

未证的是同一 \((\ell,\lambda)\) 上两枚不同真实积 \(Q\ne Q'\)、真 \(|\Omega|>A^{.112}\) 的有号交叉，\(A_{q,\lambda W}\) 与 \(A_{q',\lambda W'}\) 各自保 (377′) 原 g、真 h、Kl_w 及 p 类。由既约性，异 Q 必有 \(Wr'-W'r\ne0\)，可从其非零整数的除数读回 \(w=\xi u\)；这是后续算术限制，**不自动提供净节省**。本问题只有两个不同无序积且允许共有一枚素数，不是 (326′) 的四个不同积循环。

---

## 原两 Q 反馈：非主 λ 平移正交支付全部共一素数、包括真实的大 Ω

沿 (377′)–(383′) 同一个单 y 去 p 因子母正平方。本页把两份 Q 共一素数的**整个**有号交叉纳入同一正量反馈，不要求 Ω 小。先处理原 p 标签的主分量，使非主谱中的平移正交真实可用；此处 χ 是 p 单位标签 λ 的乘法角色，须以本页分解为准。

### 1. 原 p 标签的常数分量

记 \(P=p-1,\ \mu_q=P^{-1}\sum_{\gamma(p)^*}A_{q,\gamma}\)，以及
\[
       A^\perp_{q,\gamma}=A_{q,\gamma}-\mu_q,\qquad
       P_0=P^{-1}\sum_q\left|\sum_\gamma A_{q,\gamma}\right|^2,\quad
       P_\perp=\sum_{q,\gamma}|A^\perp_{q,\gamma}|^2,\quad
       P_c=P_0+P_\perp.                                             \tag{384′}
\]
固定 c，本节有 \(P_0\lesssim p w R^2 A^{-.12+o(1)}\)。先只为估 \(\sum_\gamma A_{q,\gamma}\) 把 \((W,c)=1\) 以有限 Möbius 项打开。d=1 的未筛整 W 项为
\[
 C_q=w^{-1/2}\sum_{x(w)^*}T(\bar x/w)\,
         U_s(x)\overline{U_t(x)},\qquad
 U_s(x)=\sum_{h\ne0}\psi(h/H)e_w(a x h\bar s),
\]
其中 \(T(\alpha)=\sum_{(j,c)=1}b_j e(j\alpha)\) 及 (316′) 的真实 g 帽不变。对每个 \(x(w)^*\) 一致有 \(\sum_s|U_s(x)|^2\lesssim R H\)。事实上给完整平滑 h 帽 Poisson，主窗要求 \(k\equiv ax\bar s(w),\ |k|\lesssim w/H\)；故 \(s k=(a x)_w+m w\) 只有 \(O(1+R/H)\) 个 m，右侧皆非零（ax 是单位），每个非零整数只有除数级 s。真实衰减尾用稍大倍段同计，原 h=0 的减项另花 O(R)。由 \(H\ll R\) 得 \(H^2(1+R/H)+R\lesssim R H\)。对全部有序真 q 的二范数用 Minkowski 保同一 x 的原真两帽：
\[
 \left(\sum_q|C_q|^2\right)^{1/2}
 \le w^{-1/2}\sum_{x(w)^*}|T(\bar x/w)|
         \left(\sum_{s\ne t}|U_s(x)|^2|U_t(x)|^2\right)^{1/2}
 \lesssim \sqrt w\,R H .
\]
乘 (384′) 的 \(1/P\) 后相对 \(pw R^2\) 费 \(H^2/p^2\)。

余 \(d\mid c,\ d>1\) 的每个实际 W 振幅用真 \(|a_q(W)|\lesssim1\)。没有 W=0（否则 \(t h_1=s h_2\) 与非零小 h、不同素数矛盾）；\(d\mid W\) 的非零 W 至多 \(O(V/d)\)。若 d 与 w 共素因子，则该处 \({\rm Kl}_\rho(0)=-1/\sqrt\rho\)，其余局部用 Weil O(1)。于是对每 q 振幅绝对值 \(\lesssim\sqrt{DR}\,(V/d)/\sqrt{(d,w)}\)。不同 d 在 q 的**正二范数**内作有限三角，已包括多素交集；除总预算后该 d 至多
\[
              \frac{DR(V/d)^2}{(d,w)\,p^2 w}.
\]
若 \(p\mid d\) 上指数 \(\le .247820+.200060+2(.372720)-4(.259950)-.349765<-.196\)；否则 \(d\mid w,\ d\gtrsim X\)，上指数 \(\le .247820+.200060+2(.372720)-3(.149950)-2(.259950)-.349765<-.126\)。无需声称原有号项被子筛单调压制。

### 2. 在同一母正量中真正移去 λ 的主角

由正交，\(P_\perp=\sum_{q,\gamma} A_{q,\gamma}\overline{A^\perp_{q,\gamma}}\)。在**未扣中心**的第一份 A 开 Kl、第二份保真 \(A^\perp\)，于是 (379′) 原样给
\[
 P_\perp^2\ \le\ \varphi(w){\cal B}_c\,Y_\perp,\quad
 Y_\perp=\sum_{\ell,\lambda}\left|\sum_q X^\perp_q(\ell,\lambda)\right|^2,\quad
 X^\perp_q=\sum_{W/Q=\ell(w)}\bar a_q(W)A^\perp_{q,\lambda W(p)}.   \tag{385′}
\]
所有 W 仍取原 c 单位。固定 q,W 的 λ 置换说明每个顶点平方的总能量仍 \(\lesssim H^2 P_\perp\)，因此 (382′) 的图度可以在此重用，反馈恰是 \(P_\perp\)，不是任意有号子部。以 \(\widehat A^\perp_q(\chi)=\sum_{\gamma(p)^*}\bar\chi(\gamma) A^\perp_{q,\gamma}\) 的非归一 Fourier 记号，有 \(\widehat A^\perp_q(1)=0\)，且
\[
 \sum_\lambda\bar\chi(\lambda)X^\perp_q(\ell,\lambda)
     = B_\chi(\ell,q)\widehat A^\perp_q(\chi),\qquad
 B_\chi(\ell,q)=\sum_{W/Q=\ell(w)}\bar a_q(W)\chi(W).               \tag{386′}
\]
p 的 W 单位通过 \(\chi(0)=0\) 保留，w 的单位即 \(\ell\in(\mathbb Z/w)^*\)。之后 Parseval 的因子正是 \(1/P\)。

### 3. 一个真正共同素数上的全非主算子

固定 s，把所有 \(q=(s,t)\) 且 \(t\ne s\) 的列同时保留。断言对每个非主 χ mod p，各真 c,s，及任意这些 t 上的复数 \(\alpha_t\)，
\[
 \sum_{\ell(w)^*}\left|\sum_{t\ne s}\alpha_t B_\chi(\ell;(s,t))\right|^2
                       \ \lesssim\ p H\sum_{t\ne s}|\alpha_t|^2 .   \tag{387′}
\]
在原表写 \(W=t h-s k\)，\(x=s\ell(w)\)，\(\zeta_{t,k}=s k/t\bmod c\)，其中 \(k\ne0,\ |k|\lesssim H\)。用真实 \(\bar a_q(W)\)，每对 \((t,k)\) 的输入系数是 \(\alpha_t\chi(t)\psi_k\)，剩下的 x 列
\[
 D(x;t,k)=\sum_{h\ne0}\bar\psi_h\,
          \chi(h-\zeta_{t,k,p})\,{\bf1}_{x=h-\zeta_{t,k,w}\ (w)} .
\]
只在外端非负平方才把 x 扩全部 \(\mathbb Z/w\)。将 x 的整数代表分成长 O(H) 的相邻区间 I，除至多一处边界外可取长度 \(\asymp H\)。在某 I，若该列可能有 \(|h|\lesssim H\) 的真项，选 \(\zeta^I_{t,k,w}\equiv \zeta_{t,k,w}(w)\) 唯一的整提升使 \(x+\zeta^I_{t,k,w}\) 落该原点小邻域对某 \(x\in I\) 成立。唯一性来自 \(H\ll w\)，且对固定列只有 O(1) 个活跃 I。在 I 上此列的角色为\(\chi(x+\beta_{t,k})\)，这里
\[
                  \beta_{t,k}=\zeta^I_{t,k,w}-\zeta_{t,k,p}
                          \pmod p .
\]

**真移位互异。** 同一个 I 的任何两活跃列若 \(\beta_{t,k}=\beta_{t',k'}\)，则 \(d=\zeta^I_{t,k,w}-\zeta^I_{t',k',w}\) 满足 \(|d|\lesssim H\)，且
\(\zeta_{t,k}-\zeta_{t',k'}=d\bmod p\) 和 mod w 同时成立。因此
\[
                c\ \mid\ s(kt'-k't)-d t t'.
\]
但整数右侧 \(\ll R^2 H\ll c\)，因为 \(2(.200060)+.172660=.572780<.609715\)，故真等于零。两个有理数 \(s k/t\) 与 \(s k'/t'\) 的差是真整数 d；由于 \(s\ne t,t'\)、非零 \(|k|,|k'|\ll H\ll t,t'\)，两分数均以其素数 t、t′ 为既约分母，故 \(t=t'\)。再得 \(t\mid k-k'\) 而 \(|k-k'|\ll H<t\)，所以 \(k=k'\)。这是覆盖所有大 Ω 的关键，与固定 w 不足以读回的一维同余不同。

非主 χ mod 素 p 满足全平移 Gram
\[
 \sum_{x(p)}\chi(x+\beta)\overline{\chi(x+\beta')}
              =p\,{\bf1}_{\beta=\beta'}-1 .
\]
在真 I 先以共同光滑 Fourier 积分分离
\(\bar\psi((x+\zeta^I_{t,k,w})/H)\)：实模态中 x 的相位模一，列相位仅依 \((t,k,I)\)，总绝对积分一致有界。因 \(|I|\lesssim H\ll p\)，在这个**非负平方**补全 x mod p，移位互异即给该 I 的算子平方范数 \(\lesssim p\)（任意共同光滑短窗亦同）。若先用了含 h=0 的平滑帽，原零点须扣：每列至多在一个 x 删除 h=0，固定 x 的活跃删除列数 ≤p（由 \(\beta\) 互异），故该单点矩阵的平方范数亦 ≤p；可先以两项三角。尾端按共同原截帽用稍大 H 倍数，保上述定幂余量。合各 I 每列只付常数次，得 \(\|D\|_{\rm op}^2\lesssim p\)。最后
\(\sum_{t,k}|\alpha_t\chi(t)\psi_k|^2\lesssim H\sum_t|\alpha_t|^2\)，完成 (387′)。没有假定 \(\chi(h-\zeta_p)\) 对每个短段点态抵消，也未把真实的 t 筛放到模 p 平均之外。

若共同 s 在另一槽，交换真 h、k 及 s,t，W 改号，q 的乘积仍是同一数；\(\ell\mapsto-\ell\) 是单位行置换，\(\chi(-1)\) 及两个帽的共轭对 (387′) 无影响。对于同一个共同素数，将两种方向的列先按两项 Cauchy 合并，算子平方范数只差常数。该估计不要求两种方向的系数相等。

### 4. 对大 Ω 无截断的真实反馈及所余

在 Y⊥ 中全合共同 \((\lambda,\ell)\) 的内积。两枚 Q 共享素数的整个有号并集精确为
\[
 Y_{\rm shared}
    =\sum_{s}\left\|\sum_{q:s\mid Q}X^\perp_q\right\|_2^2
         -\sum_Q\left\|\sum_{q:st=Q} X^\perp_q\right\|_2^2 .
\]
不同积至多共享一个因子，等积恰有两个，这个交集扣项是原非负平方。每个 s 的第一项先对真正 λ 作 (386′) 的 Parseval，所有 \(\chi=1\) 均为零；每个非主 χ 在**同一个** s 上使用 (387′) 于真实 \(\widehat A^\perp_q(\chi)\)。再合 s，每个有序 q 恰出现两次，故
\[
                       Y_{\rm shared}\lesssim p H\,P_\perp .        \tag{388′}
\]
若需其绝对值，第二个等 Q 正量已由 (380′) 重跑为 \((1+V/w)H^2P_\perp\ll p H P_\perp\)。所以 (388′) 不止在小 Ω，特别涵盖全部共享一个真实素数而 \(|\Omega|>A^{.112}\) 的**处理顺序**是先吸收整个共享并集，不从这个非正并集中任意单抽大 Ω；四素互异部分另作其小图，二者不交。若要单独只留下共享大 Ω 的有号界，可另扣共享小 Ω 子图的 (382′) 绝对界，并不声称同一个 \(pH\) 系数继续支配任意子图。

对真实 \((Q,Q')=1\) 的余项重作 (382′) 小图，\(\Omega=(WQ'-W'Q)/w\)。于是
\[
 P_\perp^2\lesssim wR\left[
     \{pH+(1+A^{.112})H^2\}P_\perp
       +\max(Y_{(Q,Q')=1,\,|\Omega|>A^{.112}},0)\right].            \tag{389′}
\]
两个反馈分别相对 \(pwR^2\) 费 \(H/R\le A^{-.027155+o(1)}\)，以及 (383′) 的 \(A^{-.002445+o(1)}\)。此次确实把两不同 Q **共享一枚素数的所有普通与巨大整行列式**从这个真有号二次反馈主问题中去掉；没有从原 P 的有号线性片中直接减任意子集。仍待证的是同一 \((\ell,\lambda)\) 上 \(s,t,s',t'\) **四枚全部不同**、\(|\Omega|>A^{.112}\) 的两 Q 交叉，两个原振幅均为 \(A^\perp\)，预算如 (383′)。不是 (326′) 的四个不同积，也未解决完整单 y 或首盒。

---

## 四异大 Ω：一次恢复真正 p 命中，所有整数比值同线均付

本页只接 (384′)–(389′) 的同 y 有号反馈。每个顶点 \(i=(q,W_1)\) 用 \(q=(s,t),Q=st\)，\(i'=(q',W'_1)\) 用 \(Q'=s't'\)，共用 \(\ell=W_1/Q=W'_1/Q'\bmod w\)。实际余边要求 \((Q,Q')=1\)、\(|\Omega|>U=A^{.112}\)。其中 \(\Omega=(W_1Q'-W'_1Q)/w\ne0\)。所有 W 是各自 q 原非零小 h 所给、且为 c 单位。按 (378′) 它们也分别与所属 Q 既约。以下进一步涉及 \(A_{q,\lambda W_1}\) 内的另一份真 W，记 \(W_2\)，以及 j。

### 1. 已付 p 常数标签如何恢复成这个真余项的无均值命中

对真顶点的任何对称有向边集 \({\mathscr E}\)（此处仅筛 \(q,W_1,q',W'_1\)，不依 λ），令 \(Y_{\mathscr E}^{\rm hit}\) 表未扣中心的 \(A_{q,\lambda W_1}\) 配对，\(Y_{\mathscr E}^{\perp}\) 为 \(A^\perp_{q,\lambda W_1}\) 配对。则由 \(\sum_\lambda A_{q,\lambda W_1}=P\mu_q,\ P=p-1\)，
\[
 Y_{\mathscr E}^{\perp}=Y_{\mathscr E}^{\rm hit}-Y_{\mathscr E}^{\mu},
 \qquad Y_{\mathscr E}^{\mu}
 =P\sum_{\ell}\sum_{(i,i')\in {\mathscr E}_\ell}
       \bar a_q(W_1) a_{q'}(W'_1)\mu_q\bar\mu_{q'} .                 \tag{390′}
\]
完整 \(Y_{\rm all}^{\mu}=P\sum_\ell|\sum_{i\mid\ell}\bar a_q(W_1)\mu_q|^2\ge0\)。故 (389′) 的真正**一侧**估计可去均值，代价只需恢复互不交的共享标签并集、以及四异而小 Ω 的 μ 图：
\[
 Y_{\rm disj,far}^{\perp}\le Y_{\rm disj,far}^{\rm hit}
                       +|Y_{\rm shared}^{\mu}|+|Y_{\rm disj,near}^{\mu}|.
\]
这里没有说任何一个被截开的 \(\mu\) 边和自身是正数。

小 Ω 图按 (382′) 行列度 \(\lesssim1+U\)。共享图的度数在每固定 \(\ell,i\) 上 \(\lesssim H(1+V/w)\)：任选 Q 的共同标记 s（两种），将另一真有序表必要时换序改号。对每个真实 \(|h'|\lesssim H\)，剩 \(k'/t'=h'/s\mp\ell(w)\)，其中 \(|k'|\lesssim H,t'\asymp R\) 且 \((k',t')=1\)，因为 \(0<|k'|\ll t'\) 且 t′ 是真素数。这是指数 w 的二元格在 \(O(H)\times O(R)\) 矩形内的本原方向数：若有两独立点，用二维格点乘积与逐次极小值给 \(O(1+HR/w)\)，否则仅正负。随后 W′ 唯定，t′ 的有序位置至多两种。这个度数是对 μ 图的绝对估计，不挪用只对非主 χ 成立的 (387′)。

总顶点 μ 能量为 \(P\sum_i |a_q(W_1)\mu_q|^2\lesssim H^2 P_0\)。逐点 Young 即知两项恢复合计
\[
 \lesssim H^2\{1+U+H(1+V/w)\}P_0
       \lesssim p^2 wR^3 A^{-.038+o(1)} .                          \tag{391′}
\]
用的正是 (384′) 对真 \(P_0\) 的 −.12；最紧指数为
\(3(.172660)+(.372720-.349765)-.259950-.199815-.12=-.038830\)。得到未扣中心的真 p 命中后，实际 p 门为
\[
            jW_2/W_1=j'W'_2/W'_1\bmod p .                          \tag{392′}
\]
没有遗漏 p 处非单位，因 j,W₁,W₂ 及带撇量本来都在 c 上是单位。

### 2. 两个真正整数分数相等的全部 (392′)，不局限短商

在 (392′) 上把真实有理数既约写成
\[
      \tau=jW_2/W_1=a/b,\qquad (a,b)=1,\quad a\ne0,\ b>0 .
\]
此 b 是分母，不是 j 帽 \(b_j\)。若 \(\tau=\tau'\) 作为**有理数**真等，对每 \((\ell,\tau)\) 计有序顶点 \(J=(q,W_1,W_2,j)\) 的占位 \(n_{\ell,\tau}\)。必要地 \(W_1=b z,\ jW_2=a z\)，z 为非零整数，\(|z|\lesssim V/b,\ (z,Q)=1,\ (b,w)=1\)。在共同 ℓ 类
\[
                 z/Q=\ell/b\bmod w .
\]
故真正本原点 \((z,Q)\) 在指数 w 的格和 \(O(V/b)\times O(R^2)\) 矩形内，数目 \(\lesssim1+V R^2/(b w)\)；同样的秩一情形只能正负。这只扩大到所有**本原**整数点来数重，不允许一有任意 Q 权就声称同样得到真 W 既约。每个 Q 至多两个有序素数分解；给定 z 与 τ 后 \(|a z|=|jW_2|\lesssim D V\)，故 j 是该已知非零整数的带符号除数，W₂ 随后唯一，再验是否真属 q 的原谱。由此
\[
                       n_{\ell,\tau}
             \lesssim 1+\frac{V R^2}{b w}.                         \tag{393′}
\]

在每个 \((\ell,\tau)\) 以绝对值 Cauchy/Young，其相等子图（可先指定四素全异且 \(|\Omega|>U\)，亦可直接放大到所有实际顶点对）的总费用至多
\[
 \sum_{q,W_1,W_2,j}
    |b_j|^2\,|a_q(W_1)a_q(W_2)|^2\,
     O\!\left(1+\frac{V R^2}{b w}\right).
\]
归一 Kl_w 各用常数 Weil 上界，\(\lambda=jW_2/W_1(p)\) 被每个顶点**唯一**决定，不乘 p。无 \(1/b\) 的真平方权支为 \(O(R^3 H^4)\)：Q 的有序数 O(R²)，真实 \(\sum_W|a_q(W)|^2\lesssim H^2\)，\(\sum_j|b_j|^2\lesssim R\)。对有 \(1/b\) 的一支，固定实际 q,W₂,j，由约分
\[
 \sum_{W_1}|a_q(W_1)|^2\, b^{-1}
 \lesssim\sum_{0<|W_1|\lesssim V}\frac{(|W_1|,|jW_2|)}{|W_1|}
 \lesssim d(|jW_2|)\log(2V).
\]
最后一步按 \(|jW_2|\) 的各真除数作调和和；这里 \(|a_q(W_1)|\lesssim1\) 来自原短 h 的唯一表示，非任意耦合素权。重新合剩余 q,W₂,j，得到全实相等绝对支
\[
       \lesssim R^3 H^4+\frac{R^5 H^2 V}{w}
                 \lesssim p^2 w R^3 A^{-.101+o(1)}.                \tag{394′}
\]
后项的严格角点为 \(2(.200060)+2(.172660)+.372720-2(.259950)-2(.349765)=-.101270\)；前项至多 \(4(.172660)-2(.259950)-.349765=-.179025\)。由于估计的是该集合的**绝对值总和**，确可在最后限制真正四异、真大 Ω；并非从一个有号相关任删边。

### 3. 明确余下的双真整除

故 (389′) 的硬件可进而只留未扣中心的真实配对
\[
 \begin{gathered}
      s,t,s',t'\ \text{四枚全异},\quad
       0\ne W_1 Q'-W'_1 Q=w\Omega,\quad |\Omega|>A^{.112},\\
      0\ne jW_2 W'_1-j'W'_2 W_1\equiv0\pmod p .
 \end{gathered}                                                     \tag{395′}
\]
两 Kl_w、两份真 \(b_j\)、四份真 W 系数，及其原 p,w 单位全部保留。对于非零整数两差确可分别据除数读回 w、p；这只是新联合约束，未给 (395′) 本身净省。\(P_c\)、全部不同放大素数和冻结引理仍未证。

---

## 四异大 Ω 的两真非零整除：保真实 g 的 Kl 径向相关及新合模负幂段

沿 (395′)。两条真实非零整数差分别是
\(w\Omega=W_1Q'-W'_1Q\)，\(|\Omega|>A^{.112}\)，以及
\(jW_2W'_1-j'W'_2W_1\)，后者为 p 的非零倍数。令
\[
 (j,j')=d(r,r'),\quad d=(|j|,|j'|)>0,\quad (r,r')=1,\quad
 d\asymp S,\ M\asymp\max(|r|,|r'|),\quad SM\lesssim D,
 \qquad k=\frac{rW_2W'_1-r'W'_2W_1}{p}\in\mathbb Z\setminus\{0\}.
\]
记号 \((j,j')=d(r,r')\) 在左侧指有序向量；右两坐标仍有符号。\(p\nmid d\) 因 \(D\ll p\)。本页所截 \(|k|\le U\) 是提出 d 后这个**实际整数商**，不把两侧 W 中的公因子再约去。它和第一条非零商 Ω、四枚真实标签、单位门及 w 两输入是否等均不依 d，因此能在位置正确处对 d 作真有号求和。本结论是合所有真 \(p,\xi,u\) 的原预算；未声称每 c 的这一支都达到点态负幂。

### 1. 全真实径向：两当地都不同，或只一处相同，都有 √w 误差

令 \(a_w=A\bar p^2(w)\)，\(m=a_w r W_2/Q,\ m'=a_w r'W'_2/Q'\bmod w\) 为真正单位。固定所有其余变量，在 d 上保原
\[
 {\cal D}=\sum_{\substack{d\sim S\\(d,w)=1}}
 f_0(d/S)\,b_{u,c}(dr)\overline{b_{u,c}(dr')}
       {\rm Kl}_w(d m)\overline{{\rm Kl}_w(d m')},                   \tag{396′}
\]
\(f_0\) 为共同平滑倍段，允许同样平滑的原 j 帽。若 S 小于 \(\sqrt w\)，直接 \({\cal D}\lesssim S\)，因 \(|b_j|\lesssim1\)，此处不需要深输入。以下给适用于 S 不小于 \(\sqrt w\) 的真误差及双重等模的主系数。

开 \(b_j\) 两份真 g 表，每个 \(g,g'\asymp G\) 带 \(O(1/(gg'))\) 权；加性互反
\[
 e_g(dr\bar u)=e_u(-d r\bar g)\,e(dr/(g u))
\]
及共轭式给 \(e_u(-d(r\bar g-r'\bar g'))\)。最后的实相位 \(e(d(r/(gu)-r'/(g'u)))\) 不删，留在光滑 d/S 帽中。连同 \(\widehat w(drN/(g c))\) 与共轭帽，固定阶导数一致，因为 \(SM/(gu)\asymp SM/D\lesssim1\) 且 \(SMN/(gc)\asymp SM/D\lesssim1\)。所有原单位 \((r r',c)=1\) 先保住；d 的 w 单位筛放进周期迹，p 单位自动。

在每个 \(\lambda\mid w\)，\(\mathbf1_{z\ne0}{\rm Kl}_\lambda(m_\lambda z)\overline{{\rm Kl}_\lambda(m'_\lambda z)}\) 的未归一完整加性 Fourier 系数，在加性频非零或 \(m_\lambda\ne m'_\lambda\) 时 \(O(\sqrt\lambda)\)。这是 [FKM, *A study in sums of products*, Corollary 3.3](https://arxiv.org/pdf/1405.2293) 的 r=2 情形：Kl₂ 实自对偶，不等的两个伸缩是不同 PGL₂ 变换、各单现，非零加性频则无需 normal 条件。当地 CRT 的另一素数逆平方对两个 m 同时伸缩，故判别就是 \(m=m'(\lambda)\)。同输入且零频时先用 \(O(\lambda)\)。

对 d 作模 w Poisson；对偶窗长度 \(\asymp w/S\)，中心可受真 \(g,g'\) 的模 u 频任意平移，归一因子 \(S/w\)。两处都非例外花 \(O(\sqrt w)\)。指定一处 \(\lambda\) 是零频且输入相同，其真实频必须在一个模 λ 剩余类，故该窗有 \(O(1+w/(S\lambda))\) 个，连同另一地的正常相关花至多
\[
  (S/w)\sqrt{w\lambda}\,(1+w/(S\lambda))
           \lesssim S\sqrt{\lambda/w}+\sqrt{w/\lambda}
           \lesssim\sqrt w .
\]
衰减尾用长倍窗逐段同计。严格地，较大的 \(\lambda=u\) 满足
\(\log_A(w/\sqrt u)\ge .149950+.199815/2=.2498575>.247820\ge\log_A D\)。故即便只有一处输入相同也不需要再付当地平方根。若 \(m=m'(w)\)，把完整周期函数的精确常数项
\(\mu_w=w^{-1}\sum_{z(w)^*}|{\rm Kl}_w(m z)|^2=O(1)\)
先扣掉，整个对偶零频类的系数即为零，其余仍按上式。这样每对 g,g′ 的误差 \(O(\sqrt w)\) 乘回 \(1/(gg')\) 后总仍 \(O(\sqrt w)\)；全同模时的常数项乘的是**完整整数 d** 的 g 帽协方差，因为 w 单位已放进被减均值的原周期函数。

### 2. 两地全同的真实 g 均值，不猜随机

真均值项中的 d 和先用普通一维 Poisson。记 \(\nu\) 为 \(r\bar g-r'\bar g'\bmod u\) 的最小整代表，给每对 g,g′
\(O_N(S(1+S|\nu|/u)^{-N})\)，包括连续实相位的共同平滑范数。在主对偶窗 \(|\nu|\lesssim u/S\)（准许任意小幂加宽）中有
\[
       r g'-r'g\equiv \nu g g'\pmod u .
\]
当 \(S\gtrsim\sqrt w\)，两边的绝对尺度 \(M G\lesssim D G/\sqrt w\) 与 \(u G^2/S\) 的上指数均 \(\le .120698\)，严格小于 \(\log_A u\ge .199815\)，所以这是实际整数等号。可以把窗先伸至 \(A^\varepsilon u/S\)，取 \(\varepsilon\) 远小于该余量，余部以任意高固定阶尾统一吸收，也可对衰减倍段求和。

非零 \(\nu\) 有整数分解
\((\nu g-r)(\nu g'+r')=-rr'\)。真 \(rr'\ne0\)，故每个给定 \(\nu\ne0\) 仅除数级选择；非零 \(\nu\) 数 \(O(A^\varepsilon u/S)\)（若上界小于 1 则无）。\(\nu=0\) 时 \(r g'=r'g\)，只有同号并以真本原 \((r,r')\) 的共同整数倍出现，计 \(O(G/M)\)。乘回 \(S/G^2\)，均值协方差至多 \(S/(G M)+u/G^2\)。后项小于 \(\sqrt w\)：即使仅用 \(\log_A G\ge .246975-.200060=.046915\)，上指数也不超过 .106230。

综上，在所有真实 d 倍段、两非零整数差都保留时有
\[
  |{\cal D}|\lesssim
       \min\left(S,\ \sqrt w+
                    {\bf1}_{m=m'(w)}\,\frac{R}{M^2}\right).         \tag{397′}
\]
用了 \(S/(GM)\lesssim D/(G M^2)\asymp R/M^2\)。在 \(m\ne m'(w)\) 时所有 M 均得 \(\sqrt w\)；即便 \(m=m'(w)\)，\(M\ge A^{.013}\) 时也有统一 \(\sqrt w\)，因 \(.200060-2(.013)<.349765/2\)。这是真 g 相位及真实双 Kl 的径向相关，不是把两列当独立随机量。

### 3. 接到四异大 Ω 真预算：第二真整数商不必等于零

现取一段 \(M\)、\(0<|k|\le U\)；全过程仍限四枚素数各异、\(|\Omega|>A^{.112}\)。对每固定 q,q′、W₁,W₁′，\(W_1Q'-W'_1Q\ne0\) 由 (378′) 既约，故从该真整数的除数至多读回 \(A^{o(1)}\) 个 w；每个 w 的 ξ,u 标记亦仅除数重。p 仍真实合至多 O(Y) 个，**不**在以下小 k 计数后再索取一次 p 因子。此时固定本原 \((r,r')\)，令 \(E=(rW'_1,r'W_1)>0\) 为绝对公因数。因为 \((p,r r'W_1W'_1)=1\)，原非零真 k 必有 \(E\mid k\)。故此 k 值至多 \(O(U/E)\)，不增不存在的零商。对每个 k，
\(r W'_1 W_2-r' W_1 W'_2=p k\) 在真实 \(O(V)\) 的 W₂、W₂′ 箱内有至多
\[
              O\left(1+\frac{V E}{\max(|rW'_1|,|r'W_1|)}\right)
\]
个整数解，沿本原步向即证。若某对不在实际 q,q′ 的唯一 h 表中就不取，\(|a|\lesssim1\)。合 k 后上界
\(O\big(U(1/E+V/\max(|rW'_1|,|r'W_1|))\big)\)。

合真实 W₁,W₁′ 时，第一项（用 \(1/E\le1\)）仅 \(O(H^4)\)；第二项选 \(|r|,|r'|\) 真实较大一侧，非零 W 的完整调和和次幂有界，另一 W 仅 \(O(H^2)\) 个，故合计
\[
                   \lesssim U\,(H^4+V H^2/M).
\]
这些都是在对 d 的完整有号和 (397′) 之后才取的绝对，Ω、小 k、m=m′ 模 w 等所有筛都不依 d；不是先丢 g 符号再借 FKM 。最后合 O(M²) 个真本原方向、O(R⁴) 个有序四异标记，得到合 c 的实际费用
\[
 \sum_{p,\xi,u}|Y_{{\rm real},c}^{M,U}|
   \lesssim Y R^4 U\,(H^4+V H^2/M)\,(\sqrt{W_0}M^2+R).             \tag{398′}
\]
这里 \(Y_{{\rm real},c}^{M,U}\) 是 (395′) 中这份允许的有号 d 配对；可以逐公共 S 倍段作同估计后合回。唯独当 \(m=m'(w)\) 才需最后的 R 项。

原合 c 的 (395′) 预算为 \(Y^3 W_0^2 R^3\)，等于 \(p^2 w R^3\) 的准尺度乘合模上界 \(Y W_0\)；不是在更少允许模数的子族上改称逐模结果。各项除这个标尺后，依序为
\[
 \frac{R H^4}{Y^2 W_0^{3/2}} U M^2,\quad
 \frac{R V H^2}{Y^2 W_0^{3/2}} U M,\quad
 \frac{R^2 H^4}{Y^2 W_0^2} U,\quad
 \frac{R^2 V H^2}{Y^2 W_0^2} U/M .
\]
取 \(U=A^{.098},\,1\le M\lesssim A^{.026}\)，四项最坏上指数分别为
−.0038475、−.0024475、−.030670、−.003270；最后一项取 M≈1。于是
\[
 \boxed{\ (Q,Q')=1,\ |\Omega|>A^{.112},\quad
   0<|(rW_2W'_1-r'W'_2W_1)/p|\le A^{.098},\quad
      \max(|r|,|r'|)\le A^{.026}\ }
                                                                         \tag{399′}
\]
的全部原有号贡献在合 c 的真预算内可付（可守留 .002 的软损前后量级，选择损失小于余量）。若同时保 \(m\ne m'(w)\)，只需前两项，\(U=A^{.111},\,M\le A^{.013}\) 亦有最紧第二项 \(−.0024475\)。两份有重叠时可以先付一份、第二份取其不交差，因 (398′) 的 d 外已有逐元绝对界且两者的掩膜都不依 d。所余包含典型大 M、第二真实大商及整个未证四素主相关；不把 (397′) 或这一合模支付称作首盒解。

---

## 两个真实非零整除：第二边先约去整个有理公因子的全方向短商

在 (395′) 的母比较内取四枚真实内素数全异，第一实差 \(W_1 Q'-W'_1Q=w\Omega\ne0,\ |\Omega|>A^{.112}\)，另一模 p 命中是
\(jW_2/W_1=j'W'_2/W'_1\bmod p\)。这是未扣中心的真实第二转移，所有原 \(W\) 及 \(j\) 皆为 \(c=pw\) 单位。把实际分数写成
\[
 \tau=\frac{jW_2}{W_1}=\frac{a}{b},\qquad
 \tau'=\frac{j'W'_2}{W'_1}=\frac{a'}{b'},\qquad
 (a,b)=(a',b')=1,\quad b,b'>0.
\]
其中 \(a,a'\ne0\)，\(ab,a'b'\) 与 p 互素，\(b,b'\lesssim V\)；以下 b 分母与 g 帽 \(b_{u,c}(j)\) 无关。实同分数支已由 (394′) 支付；在 \(\tau\ne\tau'\) 上有真正整数
\[
                  \Lambda=\frac{ab'-a'b}{p}\ne0 .                  \tag{400′}
\]
本页以绝对估计支付 \(0<|\Lambda|\le A^{.098}\)，不限制 \(M=\max(|j|,|j'|)/(|j|,|j'|)\)、任何一边的分母或第一商 \(\Omega\) 的上端。不同于 (399′) 的商 k：若 \(W_1=b z,\ jW_2=a z\) 与带撇式成立、\(d=(|j|,|j'|)>0\)，则 \(d k=z z'\Lambda\)；没有把两个筛混为一件，也不靠对径向有号和任删 d。

### 1. 一个真正对 p 同时有效的 j 平方包络

先在本页估绝对值。两归一化 \({\rm Kl}_w\) 分别用一致的 Weil 常数，\(a_q(W)\) 用原 \(W=t h_1-s h_2,\ 0<|h_i|\lesssim H\) 的支撑指示（乘共同常数），不移作任意长度 V 的权。每个真 q 的有向 W 仍有唯一小 h 对、\(O(H^2)\) 个 W 且 \((W,Q)=1\)。可取共同的 h 外窗；它也覆盖可能随 p 变化的平滑实权，真实非零门与 \(H\ll R\) 均保住。因 \(D\ll p,\ G\ll p\)，j、g 的 p 单位条件在非零小原窗自动。其余 p 单位门只在已经逐单项取绝对之后才放大；绝不改变 (400′) 原支在取绝对之前的定义。

对固定 \(w=\xi u\)，在紧的 \(t=p/Y\) 区间上写
\[
 b_t(j)=\sum_{g\sim G} g^{-1}\, e_g(j\bar u)\,
            \widehat f(jN/(g\,w Yt)).
\]
允许原 g 截断及有界独立系数、\((u,g)=1\)。在共同的 \(|j|\lesssim D\) 帽上存在非负 \(\mathfrak b_w(j)\) 满足
\[
 |b_{u,pw}(j)|\le\mathfrak b_w(j),\qquad
                 \sum_j\mathfrak b_w(j)^2\lesssim R .              \tag{401′}
\]
具体可取模的 t 上确界。一阶 Sobolev 将其平方点态控制于
\(\int(|b_t(j)|^2+|\partial_t b_t(j)|^2)\,dt\) 的常数倍。导数只打 \( \widehat f\) 的实自变量，并不改变 \(e_g(j\bar u)\) 或引入 p 的截断相位。对任一 t、原帽或 t 导数帽，在 \(g/G\) 的一段固定紧区间上光滑延拓、作 Fourier 展开。由于 \(jN/(G wY)\ll1\)，其模式系数对所有 j,t 一致地快衰；原尖 g 支撑可留在 g 系数上。对每个模式用加性大筛：各 \(\bar u/g\) 均既约（此处分子是 u 模 g 的逆），不同 g 的间距 \(\gg G^{-2}\)，故 j 二次范数平方 \(\lesssim(D+G^2)\sum_{g\sim G}g^{-2}\lesssim R\)。模式系数可随 j,t 变化，先取其一致快衰包络，再作二范数三角；t 积分不损幂。这说明 (401′) 确为对所有允许 p 的共同平方权，不是把每 p 的二范数当作上确界的二范数。原光滑尾可依既定 \(A^{o(1)}\) 截断和更高阶尾处理，余量见末段。

### 2. 旧第一模的真正分数类占位与短分母平方能量

固定 w，按 \(\ell=W_1/Q\bmod w\) 和实际有理数 \(\tau=a/b\) 合非负顶点振幅：
\[
 Z_{w,\ell}(\tau)=\sum_{\substack{q,W_1,W_2,j:\ W_1/Q=\ell(w)\\
                       jW_2/W_1=\tau}}
       \mathfrak b_w(j)\,{\bf1}_q(W_1){\bf1}_q(W_2).
\]
可保 w 的真实单位门；这里 \({\bf1}_q\) 正是上述有非零小 h 表示的整数 W 的指示。\(W_1=bz,\ jW_2=az\)，\(z\ne0,(z,Q)=1\)；在指数 w 的格中 \(z/Q=\ell/b(w)\)，\(|z|\lesssim V/b,\ Q\asymp R^2\)。按 (393′)，真正本原占位 \(\lesssim1+V R^2/(b w)\)：两独立向量时用逐次极小值，秩一时本原点只有正负；每个 Q 最多两种真有序分解，每个非零 \(az\) 仅除数级带符号 j。故对 \(b\asymp B\lesssim V\) 的一段，\(R^2\gg w\) 使占位中的 1 可吸收于 \(V R^2/(B w)\)。

对每个 \((w,\ell,\tau)\) 用 Cauchy，随后合 \(\ell,\tau\)。单项平方权之和除了 \(O(R^2)\) 个有序 q、每 q 的 \(O(H^2)\) 个 \(W_2\) 及 (401′) 外，固定 \(q,W_2,j\) 后 \(z\mid jW_2\)。因 \(W_1=bz,\ b\asymp B\)，可取的实际 \(W_1\) 至多 \(A^{o(1)}B\)，又不超过真正支撑 \(O(H^2)\)。以上各界都是同一张扩大后的非负真表示表，不要求任意耦合系数有除数级权。因此
\[
  \sum_{\ell,\,\tau:\ b\asymp B} Z_{w,\ell}(\tau)^2
   \lesssim {V R^2\over wB}\,R^3 H^2\,m_B,\qquad
                  m_B=\min(B,H^2).                                 \tag{402′}
\]

### 3. 合 p 的本原斜薄条及两边不均衡

对给定约分向量 \((a,b)\)，令候选 \((a',b')\) 落 \(b'\asymp B'\)，且被某真素数 \(p\asymp Y\) 以 \(0<|ab'-a'b|\le O(YU)\) 命中。这里 \(U\ge1\)。在所有 p 的并图里，候选本原点位于中心对称平行四边形
\[
     |b'|\ll B',\qquad |ab'-ba'|\ll YU ,
\]
面积 \(\ll YU B'/B\)，这是以 \(b\) 为行列式的实线性变换，不受 \(|a|\) 大小影响。任一中心对称二维平行四边形内的本原整数点数 \(\ll1+\mathrm{area}\)：若两独立逐次极小值均 \(\le1\)，标准格点乘积及二维格行列式给面积界；否则所有内点仅沿一整方向，而其本原点至多正负。对实际非零行列式 \(|ab'-a'b|\le A^{O(1)}\)，若一向量已定，能被读回的素数 p 仅除数级。零行列式已另付，此处不将其按除数读回。因此哪怕各边在不同 p 命中，合并的（含 p 次数）行度 \(\lesssim1+YU B'/B\)；列度反向 \(\lesssim1+YU B/B'\)。这不是逐 p 最大行度之和。

对每个 \(\ell,w\) 以这一个图作行列 Schur（可正扩大到所有 \(\tau,\tau'\)），其二范数至多
\[
   \lesssim Y\left(U+Y^{-1}+
         \sqrt{U/Y}\bigl(\sqrt{B'/B}+\sqrt{B/B'}\bigr)\right).       \tag{403′}
\]
按 \(\ell\) 作 Cauchy，两张 (402′) 的共同系数是 \((V R^2/w)R^3H^2\)，剩因子 \(\sqrt{m_B/B}\sqrt{m_{B'}/B'}\le1\)。与长短比相乘也有统一控制：例如 \(B'\ge B\)，放大的那项等于 \(\sqrt{m_Bm_{B'}}/B\le H/\sqrt B\le H\)，另一项 \(\le1\)。换序对称。原 \(\lambda=\tau\bmod p\) 皆由实际顶点决定，无额外 p 类数。

### 4. 真合模标尺、支付和剩余

最后合 \(O(W_0)\) 个真 w（\(\xi,u\) 是除数重，亦可按每对计），(402′) 的 \(1/w\) 只抵消一次该数目。没有从第一实差再读回一次 w；\(|\Omega|>A^{.112}\) 的四异真实子图可在逐单项取绝对以后任意限制，或正放大到本页所计的全部候选。除原合模 \({Y^3 W_0^2 R^3}\) 标尺，(400′) 短商子图最多花
\[
 \frac{R^2 V H^2}{Y^2 W_0^2}
        \left(U+Y^{-1}+H\sqrt{U/Y}\right) A^{o(1)}.                  \tag{404′}
\]
基本指数至多 \(2(.200060)+.372720+2(.172660)-2(.259950)-2(.349765)=-.101270\)。取 \(U=A^{.098}\)，首项 \(-.003270\)，长短比项 \(-.101270+.172660+(.098-.259950)/2=-.009585\)，\(Y^{-1}\) 更小；可保守留 .003 的负幂。此为全 M、全真分母长短配、允许很大第一商的原 **合 c** 支付，并非 \(P_c\) 本身或逐 c 结论。若和 (399′) 并用，可先按不依 d 的筛完整支付 (399′)，再对此后剩下的短 \(\Lambda\) 边用本页逐项绝对界；反序任删 (399′) 的 d 未获保证。四异大 \(\Omega\) 且 \(|\Lambda|>A^{.098}\) 的真实两相位交叉仍开。

---

## 四真内素的普通短 Kloosterman 输出：在共同外素 u 上同时正交，真实顶带不再要求实差短

使用 physical_shortb_fourwindow §1–2 的**同一个**保真素 u、外真素 r 的完整高斯比较，不更换权，也不从一个已付有号部分删去实频条件。四个内标签用该稿 \(4^4\) 倍的四独立颜色平均准确选出；因各色不交，每张 \((q,\kappa)\) 表仍是原两钟和真 \(1-\chi(\lambda/\lambda_0)\) 顶帽，\(\lambda=\kappa/q,\ q=s_1s_2\)，且能量统一 \(\Sigma_{\rm b}=S^2H^2\)。\(u,r\) 不整除 \(A\)，\(s_i>u,\ s_i\ne r\)，故实际两侧均有 \((q,ur)=1\)。令 \(m=m_u(\alpha)=\kappa\bar q\bmod u\)，现在不再把表按实窗 I 切开。任意共同模态 \(e(\theta\lambda)\) 是可吸入两真时钟的同一实移，以下所有界对多项式大小的 \(\theta\) 一致。记前稿 (1) 在整实表上的列为 \(F_m(c;b)\)，\(\mathscr D=N^3S^6\)。

### 1. 非零局部频率在同一个完整 CRT 几何上有 1/u

依前稿 (1),(2) 把 \(b=b_0+rj\)，\(|j-\text{中心}|\lesssim F\)，对 \(m\ne0\) 的 u 因子 Weil 平方合 j 只花 \(O(NF)\)（包括 \(b=0,\ u\mid b\)）。对 b₀ 完整 Parseval 后，再对 m 用正交：定 u,r 及 \(z\bmod r\) 单位，
\[
 \sum_{m(u)}\left|\sum_{\kappa\bar q=m(u)}
      \gamma_\alpha e_r(A\kappa\bar q\bar u z)\right|^2
 =\frac1u\sum_{h(u)}
      \left|\sum_{\alpha}\gamma_\alpha
             e_r(A\kappa\bar q\bar u z)e_u(h\kappa\bar q)\right|^2 .
                                                                    \tag{1}
\]
左端补 \(m=0\) **只在提走 u 核以后的正平方中**进行，绝不拿非零 m 的 Weil 界估真正的 Ramanujan 异常。给定 h,z，令 \(X\equiv A z\bmod r,\ X\equiv r h\bmod u\)；则右侧内相位恰等于 \(e_{ur}(\kappa X\bar q)\)。因 \(r\nmid A\)，\(z(r)^*,h(u)\) 到 \(\{X(ur):(X,r)=1\}\) 是双射。记真实有号表 \(T(c,X)=\sum_{\alpha:(q,c)=1}\gamma_\alpha e_c(\kappa X\bar q)\)。由 (1) 连同 r 个 b₀ 的 Parseval 归一，得到
\[
 \sum_{u,r,b}\sum_{m\ne0} w_b |F_m(c;b)|^2
 \lesssim S F\left\{
       \sum_{u,r,X(ur)^*} |T(ur,X)|^2
       +\sum_{u,r,x(r)^*} |T(r,x)|^2
                 \right\}.                                         \tag{2}
\]
第二项来自 \(h=0\)，即 \(X=u x\bmod c\)，其真输入原门分为 \((q,u)=1\) 与 \((q,r)=1\)。前者在每份原有色表皆自动（所有内真素均大于 u），后者仍保留；不把对原 \((q,c)=1\) 的条件丢掉。第一项只在正平方将 \(c=ur\) 放宽到 \(c\asymp C=NS\) 整数，带真实 \((q,c)=1\) 和单位 \(X\)；其除数重数至多软损。由 physical_ksieve (4) 给 \((C^2+S^3H)\Sigma_{\rm b}\)。

小导子第二项不能每个 u 重付 \(S^3H\) 的容量。固定四辅助颜色，任一顶窗共同实移 \(\vartheta\) 时，它恰是两张**不同色**真素单钟的乘积
\[
 T_{\vartheta}(r,x)=U_1(r,x;\vartheta)\,\overline{U_2(r,x;\vartheta)},
 \qquad U_j=\sum_{s\ {\rm 指定色},(s,r)=1} U_{s,\vartheta}(x).
\]
定 \(x(r)^*\)，真实 j-Poisson 的每束命中是整数 \(x+r w\ne0\) 的真素除子，故两表各自 \(\sum_s|U_{s,\vartheta}(x)|\lesssim S\)：包括非零整数的除数界、有界均值与 \(O(V)\) 个 w，每个命中 \(O(H)\)；实移只动中心。因第一二色已经不交，没有人为留下 \(s_1=s_2\) 的补偿项。由点态一钟上界及剩余**单钟**的 [#573 (1) \(m=1\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)，
\[
 \sum_{r\sim S\ {\rm true}}\sum_{x(r)^*}|T(r,x)|^2
       \lesssim S^2 (S^2+SH)SH=(S^2+SH)V\Sigma_{\rm b}.             \tag{3}
\]
这里单钟是 \(s\asymp S,\ 0<|j|\lesssim H,\ (j,s)=1\) 的完整真帽系数，每模的有界色权不影响 #573 的单位正范数，并在放宽 r 之处保 \((s,r)=1\)。按顶窗总变差只在平方根范数中合 \(\vartheta\)；(3) 不用于任意局部切过的 \((q,\kappa)\) 表。若有另一共实频差模式 \(\theta\)，可与 \(\vartheta\) 相加，仍仅移真实帽；高频尾按原多项式/任意阶处理。

在 (2) 第二项按 N 个 u 计算，故记 \(E_1\) 为其左端时
\[
 \frac{E_1}{\mathscr D}
 \lesssim {H^2\over P S}+{F H^3\over N^3}
              +{F H\over N^2}+{F H^2\over N^2 S}
 \ \lesssim A^{-.221022+o(1)}.                                     \tag{4}
\]
第一项正是原 \(H^2/S\) 除以 P，不是给每个 (u,m) 单独求容量时留下的 \(F H^3/N^2\)。后两项分别是 (3) 两个真实面积/容量入账。

### 2. 单独出现的 m=0 方差及它与非零 m 的实际交叉

对原 \(F_0\) 中的 u 因子仍是 \(c_u(-b\bar r)\)。给定 \(b_0(r)\) 后整个有效 j 串绝对平方 \(\lesssim N^2\)（\(F\ll N\)，高斯尾任意阶）。此时 \(u\mid\kappa\)，取真本原 \(k_\alpha=\kappa/u\)，\(|k_\alpha|\lesssim SH/u\)，有 \((k_\alpha,q)=1\)，且
\(\sum_u\sum_{\alpha:u\mid\kappa}|\gamma_\alpha|^2\lesssim\Sigma_{\rm b}\)
因原 \(\kappa\ne0\) 只有除数级的真素因子 u。对 r 的全 \(b_0\) Parseval 后，前稿 (3) 或 physical_ksieve (4) 在**此每个 u 的稀表**给 \((S^2+S^3H/u)\) 乘实际能量。故
\[
 \frac{E_0}{\mathscr D}:=\frac{1}{\mathscr D}
          \sum_{u,r,b}w_b |F_0(ur;b)|^2
 \lesssim {H^2\over N S}+{H^3\over N^2}
 \lesssim A^{-.040182+o(1)} .                                      \tag{5}
\]
此项预算不能乘整个 U，也不能以它的独立付款宣称已处理有号交叉。

现在在两份均高、四个真内素全异的原 (7) 中保
\[
        |m_u(\alpha)-m_u(\beta)|_u\le U,\qquad
                     U=A^{.219}.                                    \tag{6}
\]
全实差不加任何限制。恢复有号交项时，当两端都非零，按 \(m,m'\) 的定模邻接矩阵用 Schur，付 \((1+U)E_1\)（两表着色不同，用两侧相同上界）。两端都零仅花 \(E_0\)。若只有一端零，对每个实际 \(u,r,b\) 只有一行 (或一列) 与 \(\le2U+1\) 个非零邻居；先行内 Cauchy、再对 \(u,r,b\) 和高斯权 Cauchy，所费至多 \(O(\sqrt{(1+U)E_0E_1})\)。这直接界的是带两套真正复系数的零与非零交叉，不要求其为正。四独立颜色有限平均恢复**全部**实际四异事件，不需把过去同 q /共享素的支付移到有限窗中。于是对 (6) 的四异有号量 \(\mathcal M_{4;(6)}\)，
\[
 \frac{|\mathcal M_{4;(6)}|}{\mathscr D}
   \lesssim (1+U)A^{-.221022+o(1)}+A^{-.040182+o(1)}
                  +\sqrt{(1+U)A^{-.261204+o(1)}}
   \lesssim A^{-.0018}.                                             \tag{7}
\]
全部指数按 fourwindow §4 的同一原 PQ 十六角；例如两非零的最坏为 \(-.002022\)、一零交叉最坏 \(-.021102\)。只需支付 \(|\lambda-\lambda'|\) 的既定远部也可：用前稿精确有理间距平滑和共同 \(\theta\) 表示尖锐实窗/其补，(1)–(5) 在每个共同实模式上仍成立，合对数即可。同理任一给定的有限邻接（对每 u 固定、或在 \(u,r,b\) 层固定，独立于 \(\alpha,\beta\) 除了其 m 标记），只要行列度 \(O(1+U)\)，可用完全相同的估计。

(7) 是同一保真素 u 高斯比较的**全部实差**高高窗，有 \(|m-m'|_u> A^{.219}\) 的四异有号主核仍未证；更不能据此报告整个 31.16 或 frozen lemma 已闭。

---

## 同一高斯四异核的非零物理位移：全有限差上的真实两钟实频差带

仍用 physical_shortb_fouraxis 的真素 \(u\asymp N,r\asymp S,\ u,r\nmid A,\ c=ur,\ C=NS,\ B=FS=C/P,\ \widetilde B=B A^{2\tau}\) 及**相同**高斯 \(w_b=\exp(-\pi b^2/\widetilde B^2)\)。两张表均在原 \(1-\chi\) 真顶、原真两钟 Schwartz 帽；\(\alpha=(q,\kappa),\beta=(q',\kappa')\)，\(\lambda_\alpha=\kappa/q=j_1/s_1-j_2/s_2\)，q 是两枚不同内真素的积，\((\kappa,q)=1,\ \kappa\ne0\)，其余同理。\(\Sigma_{\rm b}=S^2H^2,\ \mathscr D=N^3 S^6\)。本页直接估**四个内素全部不同**的有号子项，因而 \(q\ne q'\)、\((q,q')=1\)，真实整数 \(\Delta=\kappa q'-\kappa' q\ne0\)。原共色门保证 \((u r, q q')=1\)。按真有序标签取和，或有限四色平均皆可。允许同时施任意依赖 \(u,r,\alpha,\beta\) 而**不依 b**的模长至多 1 的门，特别包含此前仍开的整个 \(|m_u(\alpha)-m_u(\beta)|_u>A^{.219}\)；不对依 b 的任意删项声称同一位移恒等式。给定任意共同实中心 \(\xi_0\)，证明
\[
       |\lambda_\alpha-\lambda_\beta-\xi_0|\le \eta_0,\qquad
                     \eta_0=A^{-.875}                                \tag{1}
\]
的全部上述有号子项相对 \(\mathscr D\) 为 \(\lesssim A^{-.0017}\)。中心 \(\xi_0\) 可非零，必须独立于具体外素对和内标签；实频差远离所有少数预选窗的一般主项未证。

### 1. 先合整短 b，再取标签绝对值

定一对原 \(\alpha,\beta\)，置
\[
 {\cal C}_{c}(\alpha,\beta)=\sum_{b\in\mathbb Z}w_b
       S(-b,A\kappa\bar q;c)\overline{S(-b,A\kappa'\overline{q'};c)} .
\]
原有号中没有移动它的高斯。以 \(h=t'-t\bmod c\) 展开，得到
\[
 {\cal C}_{c}(\alpha,\beta)=
 \sum_{h(c)}K_c(h)
 \prod_{p\in\{u,r\}}\ \sum_{t,\ t+h\in\mathbb F_p^\times}
       e_p\left(Z_p/t-Z'_p/(t+h)\right),\qquad
 Z_p=A\kappa\overline{q(c/p)}\bmod p,                               \tag{2}
\]
\(Z'_p\) 同理。这里 \(K_c\) 是原 (8) 的非负周期高斯，\(K_c(0)\lesssim B,\ \sum_h K_c(h)\lesssim c\)（软伸缩）。按最小绝对代表，只需 \(|h|\lesssim P\)；其余因高斯快速衰减并用全部余表的多项式平凡界任意阶付掉。\(P A^{O(\tau)}\ll u,r\) 皆有固定余量，所以每个留下的非零 h 在这两**实际素模**都可逆。未把一般合数 u 的非单位 h 偷删；素 u 是完整正比较一开始的真实选择。

\(h=0\) 时两份和均为 Ramanujan，积的绝对值 \(\le(u,\Delta)(r,\Delta)\)。\(h\ne0\) 开 \(v=(t+h)/t\)，原 t,t+h 单位给 \(v\in\mathbb F_p^\times\setminus\{1\}\) 的双射，局部和是
\[
 e_p\big(-(Z_p+Z'_p)\bar h\big)
 \sum_{v\ne0,1}e_p\big((Z_p\bar h)v+(Z'_p\bar h)\bar v\big).        \tag{3}
\]
共同因子在 (2) 的整符号中不能当作常量随处提出。此处**直到整个 b 已合为 (2)** 后只取每个 h 局部的绝对值。若 \(Z_p,Z'_p\) 非同时为零，完全素模 Weil（仅一项为零时用 Ramanujan）加上扣 \(v=1\)，给 \(O(\sqrt p)\)；两项均零则只用 \(O(p)\)。因 \(p\nmid A q q'\) 此例外恰在 \(p\mid(\kappa,\kappa')\)。于是
\[
 |{\cal C}_{c}(\alpha,\beta)|
 \lesssim B(u,\Delta)(r,\Delta)
       + C^{3/2}(u,\kappa,\kappa')^{1/2}(r,\kappa,\kappa')^{1/2}.
\]
定不同比较标签后，\(\Delta,\kappa,\kappa'\) 都是非零且多项式大。对 \(p\sim Q\) 之真素，\(\sum(p,d)\lesssim Q\)、\(\sum(p,d)^{1/2}\lesssim Q\)（\(d\ne0\)，其素除子只除数多个）。可把外素的其他条件在此非负界处放宽，故
\[
             \sum_{u,r}|{\cal C}_{ur}(\alpha,\beta)|
                      \lesssim BC+C^{5/2}.                           \tag{4}
\]
特别 (4) 可在这些标签上乘任何前述不依 b 的真门。未简单以 \(B c\) 逐 b 计，非零位移确实省了一份 \(B/\sqrt C\)；也没有假定 \(\kappa\) 在两个输出模均单位。

### 2. 实际单分数的可证平均间距，不用所有分母 \(S^2\) 的满表

有序 \(j_i,s_i\) 对，\(|j_i|\lesssim H,\ j_i\ne0,\ s_i\asymp S\) 真素，满足 (1) 的**总数**（可包括重复 \(s_i\)，仅在这份正计数允许）至多
\[
       \lesssim \Sigma_{\rm b}
                    \{\eta_0 S^3H+V(1+\eta_0 S^2)\},
                       \qquad V=S/H .                                \tag{5}
\]
它是整张真表的平均计数，不是对每 \(\alpha\) 宣称同一度数。证明：只在计数中将真实 j 帽用非负共同紧支光滑帽 \(\psi(j/H)\ge1\) 于所需区间支配；原 Schwartz 尾先软截，\(H A^\tau\) 的同一伸缩在下文只损任意小幂。取 \(\psi\) 尺度使全部非零 j 仍满足 \(|j|<s\)。置
\[
          Z(\theta)=\sum_{s\ {\rm true},s\asymp S}
                     \sum_{j\ne0}\psi(j/H)e(\theta j/s).
\]
选择非负的常倍伸缩 sinc² 实核在 \([-1,1]\) 上至少为 1，其 Fourier 有界且支在固定紧区间。四份的真实有号实位置和为 \(j_1/s_1-j_2/s_2-j_3/s_3+j_4/s_4\)。正计数先允许四份都用同一全素表，展开该实核、在积分中去掉 \(e(-\theta \xi_0)\) 的模一，故不超过
\[
              O\left(\eta_0\int_{|\theta|\ll1/\eta_0}
                                          |Z(\theta)|^4\,d\theta\right).
\]
不是在原有号短 b 表把多个模 t 的相位拆掉。

\(|\theta|\lesssim V\) 内用 \(|Z|\lesssim SH\)。在 \(V A^{O(\tau)}<|\theta|\ll\eta_0^{-1}\) 则 \(|Z(\theta)|\lesssim S\)：对每个 s 补回 j=0 作完整 j-Poisson，
\(\lesssim H\sum_n(1+H|n-\theta/s|)^{-M}\)。被检测的真整数 \(v=ns\) 位于 \(|v-\theta|\lesssim V\)，除去不可忽略的伸缩后非零；每个这样的整数至多除数级个 s。为严格处理零点，\(n=0\) 的项先用全部 s 的 \(S H(1+|\theta|/O(V))^{-M}\)，在上述稍大区外以任意阶付掉；对 \(ns\ne0\) 可按 \(|ns-\theta|/V\) 倍段用除数界和高阶衰减。最后扣回 j=0 各 s 仅 \(O(S)\)，得到所称点态界。所有 \(|\theta|,|v|\) 的多项式软截与 \(\tau\) 可预选，初段的 \(V A^{O(\tau)}\) 只付软损。

在任一 \(|\theta|\le L\) 区间有
\[
                \int_{-L}^{L}|Z(\theta)|^2d\theta
                               \lesssim (L+S^2)\,S H .
\]
因为真 \(j/s\) 为不同既约有理数（固定 s 的不同 j 各不同），最小实间距 \(\gg S^{-2}\)；开平方后按 \(\min(2L,1/|\lambda-\lambda'|)\) 逐行 Schur 即得（调和对数软损），系数能量 \(\lesssim SH\)。这里必须一直从 Z 排除 j=0，否则零分数的重数会毁掉二矩。于是上面四次积分乘 \(\eta_0\) 至多
\(\lesssim \eta_0 V(SH)^4 + S^2(1+\eta_0 S^2)SH\)，就是 (5)。它把单个 Farey 间隔的最粗选取 \(1+\eta_0 S^4\) 替换成真正频率表的较强平均结论；不需要证明任何素数分布定理。

### 3. 大有限差与普通非零输出的原归一

每个真实原 \((q,\kappa)\) 的次序和单钟频率重数为常数，每个系数模 \(\lesssim1\)；两张顶掩膜均在。对 (1) 的原四异、指定真实有限门，先合 b 后用 (4) 再 (5)。相对 (7) 的预算恰为
\[
 \frac{|\mathcal M_{4;(1)}|}{\mathscr D}
 \lesssim\left({H^2\over \sqrt N S^{3/2}}
                 +{F H^2\over N^2 S^2}\right)
              \{\eta_0 S^3 H+V(1+\eta_0 S^2)\}.                     \tag{6}
\]
在 PQ 真十六角
\(\max(3h+3\sigma/2-\nu/2)=.873078\)，
\(\max(h-(\nu+\sigma)/2)=-.134282\)，且 \(BC\ll C^{5/2}\) 有固定幂余。取 \(\eta_0=A^{-.875}\)，\(\eta_0S^2\ll1\)，故 (6) 最坏 \(-.001922\)，可留 \(-.0017\)。本页已估的是**同一高斯原四异**在任意所定实差中心的整条窄带，即使两局部 \(m\ne m'\) 相差超过 \(A^{.219}\)、两张 \(\kappa\) 都大，仍有证书。一般的真实大 \(\kappa\)、大有限差、实差远离这些窗且原系数符号耦合的主核仍开。

---

## 两枚外素的整圈中心化：同一四异、有限远差方差的精确再分解

接 physical_shortb_fouraxis (1)–(7) 与 fourshift (2),(3)。仅用选真素 \(u\asymp N,\ r\asymp S,\ (ur,A)=1\) 的同一完整高斯比较 (7)；\(u,r\) 不同。\(C=NS,\ B=C/P,\ V=S/H,\ \Sigma=S^2H^2,\ \mathscr D=N^3S^6\)。每端 \(\alpha=(q,\kappa)\) 是自己的两枚不同内真素、真实有号短频与原 \(1-\chi\) 顶帽。本页只对**四个内素不同**，用 fourwindow 的四位置独立辅助着色作有限平均，两端是各自真正有符号的不同色表。原 \((q,ur)=1\) 自动，两个缩模大筛的新增点仍带相应互素门。全部真 Fourier 系数均可同时乘共同实差窗/其补的一个实模式 \(e(\theta\kappa/q)\)，下文界一致于全部多项式实移。实窗本身详 fouraxis (7) 及 fourshift §2。无实窗时取 \(\theta=0\)。

### 1. 不动原来每个 u 坐标整组，再分整圈

定两端之一，写 \(c=ur,\ \omega_c(\alpha)=\kappa\bar q\bmod c\)，合其真实复系数
\[
 d_c(\omega)=\sum_{\alpha:\omega_c(\alpha)=\omega}\gamma_\alpha,\quad
 T(c,x)=\sum_\omega d_c(\omega)e_c(\omega x),\qquad
 d_c^\circ(\omega)=d_c(\omega)-T(c,0)/c .                           \tag{1}
\]
这里减的是整圈 d 的均值（消去物理整个零点），不是删掉某一非单位频率。记 \(K_b(\omega)=S(-b,A\omega;c)\)。对于任意 \(m\bmod u,\ b\in\mathbb Z\)，
\[
 \sum_{\omega=m(u)}K_b(\omega)=
   \sum_{t(c)^*}e_c(-bt)e_c(Am\bar t)\sum_{j(r)}e_r(Aj\bar t)=0,
 \quad
 F_m(c;b)=\sum_{\omega=m(u)}d_c^\circ(\omega)K_b(\omega)
         =\sum_{\omega=m(u)}d_c(\omega)K_b(\omega).                 \tag{2}
\]
\(\omega=m+uj\) 所用整数 m 任选；\(r\nmid A\bar t\) 对每个真实 t 均成立，包括 b=0。两张 \(d,d'\) 取各自 (1)，不假设零点系数同相。

所以固定原来的 \(|m-m'|_u>U,\ U=A^{.219}\) 或任何只依赖该对 m,m′ 与 \(u,r\) 的子部，**完整的** \(\sum_b w_b\sum F_m\overline {F'_{m'}}\) 在 (2) 之后逐 \(b,c,m,m'\) 等于中心化表的同一和。下面只对新的中心化表达式按
\[
       |\omega-\omega'|_c\le Z,\qquad Z=A^{.296}                    \tag{3}
\]
与补集精确分开，\(|\cdot|_c\) 是最小代表绝对值。此步骤不主张在 (3) 的较小组内两份常数都消失，因而**不把新近项当原谱标签 \(\omega_c(\alpha)-\omega_c(\beta)\) 的投影**。若有原实差门，先对其作共同实 Fourier，在固定模式内用 (1)–(3)，再积分；绝不为每个 \(\alpha,\beta\) 造独立随机频率。原有号未付差已经精确写成新的两项，不是更改了比较的权。

### 2. 两枚真素全部非零物理点的中心化能量

(1) 给
\[
 \sum_{u,r}\sum_{\omega(c)}|d_c^\circ(\omega)|^2=
 \sum_{u,r}c^{-1}\sum_{x(c):x\ne0(c)}|T(c,x)|^2\lesssim C\Sigma.   \tag{4}
\]
为证明，若 x 为单位，\(c\asymp C\) 有序因子除数重；按 physical_ksieve (4) 的真实能量 #571(2) 用于 \(K\sim S H\)，花 \(C^{-1}(C^2+S^3H)\Sigma\)。若 \((x,c)=u\)，则 \(x/u(r)\) 是单位，原 T 降为同张 r 模谱表，丢失 u 只许 \(\lesssim N\) 个选择；若 \((x,c)=r\) 同理，费用总共
\[
    \lesssim C^{-1}\{N(S^2+SH)+S(N^2+SH)\}\,V\Sigma .
\]
两份缩模不对任意 \(q,\kappa\) 掩膜套物理钟：顶侧平滑滤和所有实平移先同作可积模式，固定四色的表是一钟乘另一钟；非零点第一钟物理各列绝对和 \(\lesssim S\)，第二钟用 #573(1) 的 \(m=1\)，正是 fouraxis (3)。去掉的外素和原 q 互素由大小与原颜色保证。\(S^3H/C^2\le A^{-.046896+o(1)}\)；上面缩到 r、u 项在 \(C\Sigma\) 中分别不超 \(A^{-.111814+o(1)}, A^{-.163258+o(1)}\)，由 \(SH<N^2<S^2\)。c 平方自由无其他非零物理点。公共颜色和实扭均未破坏 #571 能量或 #573 真时钟物理界。另一端亦得 (4)。

### 3. 准许 u 有大差的整圈非零邻边

(3) 与 \(|m-m'|_u>U\) 同时成立时，写最小整代表 \(d=\omega-\omega'\)。它非零、\(u\nmid d\)；且 \(Z<r\) 有固定幂余，故 \(r\nmid d\)。在原权合整 b 之后，每边系数
\[
 {\cal C}_{c}(\omega,\omega')=\sum_b w_b K_b(\omega)\overline{K_b(\omega')}
        \quad\hbox{满足}\quad |{\cal C}_{c}|\lesssim B+C^{3/2}.       \tag{5}
\]
确由 fourshift (2),(3)；零物理位移两真 Ramanujan 均 \(-1\)，高斯 \(K_c(0)\lesssim B\)。非零位移 \(|h|\lesssim P\ll u,r\) 单位，大尾任意阶；模 u 与 r 两处的两输入均不可能同时为零，因为 \(\omega-\omega'\) 是单位，但一端在某处为零完全准许。故各处完全 Weil 至多常倍局部素数平方根，\(\sum_hK_c(h)\lesssim c\) 给 (5)。这里核的两端已是真 (1) 的整圈位置，不使用原 \(\kappa\) 非零除数平均。

每 \(\omega\) 的 (3) 邻居不超 \(2Z+1\)，列亦然，额外原 m 远门不增度。以 (5) 及非负边权的 Schur（两份不同真色表在平方根范数上 Cauchy）和 (4)，该**中心化近项**相对原高斯预算至多
\[
 \frac{|\mathcal M^\circ_{4;\,m{\rm\ far},(3)}|}{\mathscr D}
    \lesssim \frac{(1+Z)C^{5/2}\Sigma}{N^3S^6}
    \lesssim A^{.296}\frac{H^2}{\sqrt N\, S^{3/2}}
    \lesssim A^{-.0014}.                                            \tag{6}
\]
合四位置颜色的常数及实窗的对数无碍。PQ 十六角为
\(\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\
j_0\in\{.166050,.172850\}\)，\(\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1\)；
\(\max(.296+2h-\nu/2-3\sigma/2)=-.001686\)，角内同为仿射。\(Z/u\ge A^{.020702+o(1)}\)，(3) 不要求原 u 差仅在旧 A^.219 带，也绝不限制实差。综合 (2)–(6)，只要估**同一套中心化**表在 \(|m-m'|_u>U,\ |\omega-\omega'|_c>Z\) 的剩余，对应原四异 m 远完整交项即得。原未中心化 (3) 的单均值交项并未由 (6) 支付；大整圈差尚开。

---

## 移动真 b 素模的整圆周带：与真 ur 远、u 远、实差远在同一份三素顶交

这是从 semiclock 的**完整非负行平方**保留真实外 \(u,r,b\) 的比较。\(r\sim R,\ b\sim B,\ B\ge R,\ BR\asymp S,\ M=ur,\ c=Mb,\ X=Ag\bar d(c),\ u=d+g\ell,\ (d,Ag\ell)=1,\ (c,Agd)=1,\ d>1\)。内外真小素颜色仍不交。\(D=\lfloor A^{.008}\rfloor,\ X_1=N^2S,\ C=NS,\ V=S/H\)。每固定 \(d,\ell,g,r\) 在整个整数 b 轴上把原本非真素、颜色不对、各门不合及窗外的值全部置零。真 b 无须在任何短区间有分布；Fejér 的支撑上界仍 \(O(B+D)\)，仅在**两端都真实**才有 \(b'=b+a,\ 1\le a<D\)，故 \(b,b'\) 是不同真素。在本比较先提原外 \(\alpha_\nu\Gamma_{r,b}\)，再付单中心、同 p/q、本原真双钟与低 \(\kappa\)，如 semiclock 及 semiclock_sieve。给定 \(c,X\) 通过 \(t=rb\) 的除数选择及 \(FN<t\) 仍读回既约 \(g/d\)。原完整 Fejér 同 b 用 tshift (3)；近实差与单 u、联合 \(M=ur\) 的各已审界从各自两边正范数重新应用（仅在这些正范数处放宽 b），与本份真素零延拓相符，**不是**从已付的有号整数 b 子项删行。余交叉预算仍 \(D X_1 S^4\)。

记真实两钟 \(\alpha=(L,\kappa)\)、实际顶权 \(\gamma\)、\(\lambda=\kappa/L\)，以及
\[
 \mu_b=\kappa\overline{rbL}\pmod u,\quad
 \omega_b=\kappa\overline{bL}\pmod M,\quad
 \nu_b=\kappa\overline{M L}\pmod b.
\]
证明这次真正的**两个不同外模**圆周条件
\[
       \left\|\frac{\nu_b(\alpha)}b-
                    \frac{\nu_{b'}(\beta)}{b'}\right\|_{\mathbb R/\mathbb Z}
                   \le W/B,\qquad W=A^{.1580},                       \tag{1}
\]
在原八内素全异、各不整除 \(d\ell\) 的高高跨项相对预算有 \(\lesssim A^{-.0011}\) 的幂余。可以**同时**保留 \(|\lambda-\lambda'|>A^{-.871}\)、\(|\mu_b-\mu'_{b'}|_u>A^{.2675}\)、\(|\omega_b-\omega'_{b'}|_M>A^{.3255}\) 中任意组合。不是一般四远情形。

### 1. 原标签、三种实际平移及圆周端点

在原有号跨项中，用对各内真素独立有限着色精确检测八异。例如四个 p 位置指定依次为四种新色，四个 q 位置也如此；原 p/q 类不交，若重复就不可能中选，其余概率 \(4^{-8}\)。乘常数取平均；无需在新窗假设以前整块重复的付款可以相减。每一固定着色只在各自真钟保独立原内系数及其色，实际两钟顶表仍是两真钟乘积在 \(1-\chi(\lambda/\lambda_0)\) 的共同实模式上的有限变差积分。任何实差窗/补部依 tshift_near 的有理间距取 \(O(\log A)\) 共同实 Fourier，改变实帽而不改下述模门。令 \(T(c,x)\) 为相应顶表，可另含这一共同扭转。

真实 \(\mu\)、\(\omega\) 的差窗或补部在各自模上展开。固定其最小整数 Fourier 代表 \(h_u,h_M\) 后，在 b 端将原 \(X\) 换成
\[
 X^H_b=X+b[h_M\bar b]_M+rb[h_u\overline{rb}]_u\pmod {M b};
 \quad (X_u^H,X_r^H,X_b^H)
      = (Ag/d+h_M+h_u,\ Ag/d+h_M,\ Ag/d)_{u,r,b}.                  \tag{2}
\]
b′ 端用其自己的 b′、相同 \(h_M,h_u\)。模窗 Fourier 模式系数可依 M、u，但其绝对值有对固定倍窗一致的整数包络 \(O({\bf1}_{h=0}+(1+|h|)^{-1})\)，支持 \(|h|\ll M\) 或 \(u\)，总和 \(O(\log A)\)；故以下按每个固定整数移位求界是合法的。

(1) 本身是**一个共同实圆周**上的区间，不是两套独立有限 Fourier。所有实际差的圆周距离的分母 \(\ll B^2\)，两个不同可取距离至少 \(\gg B^{-4}\)。按含等号的原断点在其 \(O(A^{-3})\) 邻域选取离全部可取值 \(\gg A^{-4}\) 的切点，再在圆上以 \(A^{-4}\) 的紧支光滑单位质量帽卷积，使其在每个原值上精确。其展开 \(\sum_{k\in\mathbb Z}v_k e(k(\nu_b/b-\nu'_{b'}/b'))\)，\(\sum|v_k|\lesssim\log A\)，任意大多项式尾可任意阶支付。**只有这个 Fourier 系列**在不同素模中给同一个整数 \(k\)。每端再移 \(X^{H,k}_b=X^H_b+M[k\bar M]_b\bmod Mb\)：模 u,r 原样，模 b 等于 \(Ag/d+k\)。各窗同时出现时就是上述三种真实移位之和。

### 2. (2) 在 u,r 仍均单位时：真正的 b-投影二范数

先不施内素整除 \(d\ell\) 的行掩膜。将该行按 \(\nu_b\) 合为 \(T_n(c,X_b^H)\)。每个 b,b′ 的 (1) 邻接两圈，度均 \(O(1+W)\)；两圆不同，但 \(b,b'\asymp B\) 即够。Schur 后每个实际端点至多 D 次。有限 Parseval 准确给
\[
       \sum_{n(b)} |T_n(c,X^H_b)|^2
          ={1\over b}\sum_{k(b)}|T(c,X^{H,k}_b)|^2 .               \tag{3}
\]
右侧 k 此时只是**逐行正范数**的变量。若新点在 b 亦单位，给定 \(c,X_b^{H,k}\)，按 c 的除数恢复 \(u,r,b\) 后，由 (2) 在 M 摘去两个已知平移，得 \(Ag/d\bmod M\)。\(FN<M,\ (d,g)=1\)，因此这给唯一的实际 \(g,d\)，再给 \(\ell\) 和唯一 \(k\bmod b\)。没有再付 b 或 \(N/B\) 重数。于是 sparse_sieve (4) 给这些行的和 \(\lesssim B^{-1}(C^2+S^3H)S^2H^2\)。每个实际行仅一个 k 能在 b 非单位，原 u,r 两处均未归零，故此点（及任意实移）仍满足 \(|T|\lesssim S^2\)：所有检测 \(X_b^{H,k}+cw\ne0\)，逐钟列绝对和 \(\lesssim HV=S\)。该项只花 \(X_1 S^4/B\)。故 (1) 在 u,r 仍均单位时的相对费用为
\[
         \lesssim (1+W)\{H^2/(BS)+H^3/(BN^2)+1/B\}.                \tag{4}
\]
为恢复 \((d\ell,LL')=1\)，在这同一行支使用 §1 的**共同圆周 k**、原顶窗及实扭。所有点仍非零；指定一枚 \(d\ell\) 的内素除子，一枚真钟列绝对和 \(\lesssim H\)，其余真钟各 \(\lesssim S\)。并集或其容斥交均至多 \(\lesssim H S^3\) 每行对；余条件保留各钟选素门即可。相对另付 \(1/V\)。未把 \(d\ell\) 的行掩膜误塞入稀表大筛。

### 3. 缺某一共同坐标时：在跨项本身的共同 k 扭计数

以下先在 (1) 用 §1 的真正圆周 Fourier，不再以 \(1+W\) 乘任何异常点；\(h_M,h_u,k\) 均固定。原真钟仍可直接保留 \((d\ell,L L')=1\)：此门仅筛选各真小素，非零点处全列绝对和 \(\lesssim S\) 保持。若在模 \(c\) 整点归零，则即使实移任意也只用原谱绝对系数和 \(|T(c,0)|\lesssim S^2H^2\)。另端以同法，不假设两个物理位置互不相关。

* **仅缺 r。** \(r\mid Ag+h_M d\)，此整数绝不为零，因 \(d>1,\ (d,Ag)=1\)。固定 \(d,\ell,g\) 仅除数多种 r；\(b,b'=b+a\) 至多 \(O(BD)\) 对。u 坐标未亡，两个整点均非零；相对费用 \(\lesssim1/R\)。
* **仅缺 u。** 由 \(u=d+g\ell,\ (u,g)=1\) 得 \(u\mid A-(h_M+h_u)\ell\)，右侧非零，因为 \(|h_M|+|h_u|\ll NR\) 且 \(NRP\ll A\)。定 \(\ell,g\) 则 u 仅除数多种，d 确定；合 r,b,a。r 坐标未亡，故相对费用 \(\lesssim1/N\)。
* **u、r 均亡而不同时整零。** 合上述两次除数，定 \(\ell,g\) 先定 u，继定 \(d=u-g\ell\)，再按非零 \(Ag+h_M d\) 定 r，只有软损；行对至多 \(\lesssim PF B D\asymp N B D\)，即相对 \(D X_1\) 为 \(1/(NR)\)。若两端均非整零，费用就此；一端整零、另一端非整零时至多 \(H^2/(NR)\)。
* **两整点同为零。** 此时两个不同真素 \(b,b'\) 同除 \(Ag+kd\)。固定有向真素对 \(b,b'\) 与 \(k\) 后，\(A,d\) 在模 \(bb'\) 均为单位，故
\[
                    g/d\equiv -k/A\pmod {bb'} .
\]
两种原样本的 \(g_1d_2-g_2d_1\) 绝对值 \(\ll FN<bb'\) 有固定幂余，故该既约分数在原窗**最多一份** \(g,d\)；即使所定 k 为零，只是没有真行。再依 \(u\mid Ag+(h_M+h_u)d,\ r\mid Ag+h_M d\) 的两个非零整数除数恢复 \(u,r\)，并由 \(u-d=g\ell\) 恢复 \(\ell\)。因此每组共同模式最多 \(\lesssim BD\) 行对，不是 \(NBD\)；相对 \(D X_1\) 仅 \(1/(N^2 R)\)。两端即使用各自谱绝对上界，费用也只是
\[
                         H^4/(N^2 R).                               \tag{5}
\]
以上真实两端 b 素门及全部原外门都未摘，不把同 k 以两个独立移位代替。实帽及三种窗模式的对数总损可在各行估完后合。

三素角 \(r_*,b_*=\log_A(R,B)\ge.166050,\ 2h-\sigma\le.006734,\ \sigma\le.333542,\ \nu\ge.275278,\ 3h-2\nu\le-.040182\)。故 (4) 最坏 \(.1580+.006734-.166050=-.001316\)；单整零至多 \(.006734+.333542-.275278-.166050=-.101052\)，(5) 至多 \(2(.006734)+2(.333542)-2(.275278)-.166050=-.036054\)。其余各项均严格更低。软损之后安全保 \(-.0011\)。尚余两侧均真顶、实差与单 u 及联合 \(ur\) 差均远、(1) 的移动 b 圆周差亦远的非零移位主项。

---

## 真 c=urb 整模圆周：先精确剥空间零点，再控制所有真实窗交集的补偿

接 tshift_baxis 的**同一个**完整真素 b 零延拓、真 \(u,r\)、\(b'=b+a\) 跨表。仍是 \(\alpha=(L,\kappa),\ \xi_c(\alpha)=\kappa\bar L\bmod c,\ c=urb,\ c'=urb',\ C=NS,\ D=A^{.008}\)。这里 c′ 在 §1/§3 仅表示第二端模，以 \(c_*=c/\delta\) 表示缩模。给定一个共同圆周条件
\[
       \left\|\frac{\xi_c(\alpha)}c-
                  \frac{\xi_{c'}(\beta)}{c'}\right\|_{\mathbb R/\mathbb Z}
                   \le Z/C,\qquad Z=A^{.3255}.                      \tag{1}
\]
此原八异真高高跨项相对 \(D X_1 S^4\) 为 \(\lesssim A^{-.0011}\)。允许还**同时**保留：实差远、单 u 差远、联合 \(M=ur\) 差远、和两移动 b 模圆周差远，即前稿列出的所有补部。由 CRT，
\(\xi_c/c=\omega_b/M+\nu_b/b\bmod1\)。这是两种局部差可都很远、但其**和**接近整圈的条件；不是那两个局部差的各自短窗，也不是全五远区。

### 1. 同一真实有号窗口中，零点不能暗删

先用前稿的八素独立辅助着色准确检测八异，暂不加内素与 \(d\ell\) 的互素行门。原真外素 \(u,r,b\) 都不整除任何着色后的内 \(L\)，因为 u 大于全部小素、两种外角色与两种内角色色不交。对每个真实 c、每个共同实扭与顶帽，由原权合
\[
 t_n(c)=\sum_{\alpha:\,\xi_c(\alpha)=n}\gamma_\alpha,\qquad
 \mathcal T(c,x)=\sum_{n(c)}t_n(c)e_c(nx),\qquad
 t_n^\circ(c)=t_n(c)-\mathcal T(c,0)/c .                              \tag{2}
\]
\(\gamma\) 包括共同实相位，且对另端可为不同着色和真系数。完全正交给
\[
 \mathcal T^\circ(c,x)={\bf1}_{x\ne0(c)}\mathcal T(c,x),\qquad
 \sum_{n(c)}|t_n^\circ(c)|^2
            ={1\over c}\sum_{x(c),\ x\ne0(c)}|\mathcal T(c,x)|^2.    \tag{3}
\]
(3) 剥的是空间**整个零点**，不是每个非单位点，更非原频 \(n=0\)。在 (1) 的原跨项中，用 \(t^\circ\) 代 \(t\) **并非恒等**；§3 将准确处理差额。

先把所有已选旧实差补部及旧三种有限/圆周补部作各自共同 Fourier。固定整数模式 \(h_M,h_u,k_b\)，第一端的 x 三坐标为
\[
              (Ag/d+h_M+h_u,\ Ag/d+h_M,\ Ag/d+k_b)_{u,r,b},
                                                                    \tag{4}
\]
第二端在自己的 b′ 坐标上使用相同 \(k_b\)。这是前稿 (2) 的真实相加，并非假设两个小素模相同。新 (1) 对定 c,c′ 的两组 n 标签定义双边邻接，行列度 \(O(1+Z)\)。对 (2) 的两份**中心化频率系数**乘 (4) 的各自加性相位，在 (1) 用 Schur，再合原 Fejér 行/平移；各端点最多 D 次。所需的正量是所有原行的 (3) 之和，它根本不依 (4) 的移位。这一步没有给单个 \(\alpha\) 人为赋上一个独立、均匀的局部坐标。

### 2. 完成整个 c 后的实际原行数及全部非零导子

给定真 \(u,r,b\) 后，原行最多 \(O(PF)=O(N)\) 个 \((\ell,g)\)，\(d=u-g\ell\) 已定。只扩大这个非负二范数，原 \(1/c\) 乘行重数至多 \(N/C\asymp1/S\)，不能说为 \(1/C\)。若 \(\delta=(x,c)=1\)，真实 \(c\) 的有序分解只有除数重；以 semiclock_sieve (4) 的全长 \(K\sim SH\) 与 \(\Sigma=S^2H^2\) 得此行正量相对 \(X_1S^4\) 至多
\[
                   H^2/S^2+H^3/(N^2 S).                             \tag{5}
\]
若 \(1<\delta<c\)，\(\delta\) 是三枚互异真素中一枚或两枚的乘积，记尺度 \(\Delta\)，\(c_*=c/\delta\asymp C/\Delta>1,\ x_*=x/\delta\) 是单位。每个 \(c_*\) 的剩余真因子按除数恢复，消失的真因子一律用 \(\lesssim\Delta\) 个选择；\((L,\delta)=1\) 在原真色表自动，\((L,c_*)=1\) 在扩大正范数时仍保留。故合这一类仅以 \(\lesssim\Delta/S\) 乘全单位模 \(c_*\) 的实际表二范数。根据 uraxis (4) 的真实双色时钟论证，它是
\(\lesssim ((C/\Delta)^2+SH)V\Sigma\)。确因一个真钟在 \(x_*\ne0(c_*)\) 点的物理各列绝对和 \(\lesssim S\)，另一完整真钟保原本原 \((j,s)=1,\ |j|\lesssim H,\ s=pq\sim S\)，用 #573(1) 的 \(m=1\)；八色后各侧两钟不需引入同标签补偿。按原顶实滤与其后共同实扭在平方根范数中积分即可，不把任意局部硬切表误当物理真钟。该导子相对 \(X_1 S^4\) 至多
\[
                H/(S\Delta)+\Delta H^2/(N^2 S^2).                    \tag{6}
\]
这里至多六类，\(A^{.166050}\ll\Delta\ll N\max(B,R)\)，没有 \(\delta=c\) 项，正是 (3) 中**已明列待补**的空间零点。三素角 \(V\ge A^{.163404}\)，且 \(v=\log_A V\le.163464<.166050\)，故 (6) 第一项不大于 \(V^{-2}\)；第二项也严格更小，因为 \(\Delta\ll N\max(B,R)<N^2\)，且有固定幂余。(5) 的第二项同理用 \(SH<N^2\)。合 (5),(6) 后，(1) 的中心化有号部分相对 \(\lesssim (1+Z)/V^2\)。

### 3. 圆周补偿及原行掩膜必须在同一有号交叉支付

(1) 的两个实际归一频差分母 \(\ll C^2\)，不同可取圆周距离之间距 \(\gg C^{-4}\)。如前稿，选朝向正确含端点的 \(O(A^{-4})\) 间隙中切点，作 \(A^{-5}\) 级周期紧支卷积；在实际点上得原指示，Fourier 绝对和 \(O(\log A)\)，可截多项式大模式且任意精度。新模式 \(k_c\in\mathbb Z\) 为共同整数，在两端分别加到**本端整个模**的 x 上。结合 (4)，最终第一端三坐标为
\[
       \left(Ag/d+h_M+h_u+k_c,\
             Ag/d+h_M+k_c,\
             Ag/d+k_b+k_c\right)_{u,r,b},                            \tag{7}
\]
第二端末坐标以 b′ 取模，其余相同。对每个固定全套 Fourier 模式，原 \(t\) 乘积减去两份 \(t^\circ\) 的乘积，由 (3) 恰等于原两表在 (7) 的乘积乘**至少一端整点为零的指示**。此等式在整套模式内才用，不能把原窗内的零点径行删去。模窗系数随 u,M 的变化用前稿的可和整数包络，不影响以下有权计数。所有模式可取多项式大，原数论除数损仍为软损。

单端整零时先固定 \(g,d\)（\(\lesssim F N\) 个）。按 (7)，\(u,r,b\) 分别是
\(Ag+(h_M+h_u+k_c)d,\ Ag+(h_M+k_c)d,\ Ag+(k_b+k_c)d\)
的除数。每个整数**一定非零**，因 \(d>1,\ (d,Ag)=1\)，不依赖 \(k_c\) 的大小。故真 \(u,r,b\) 仅除数多种，\(\ell\) 由 u,d,g 唯定；\(b'\) 或反向邻居只以 D 计。若另端非整零，真钟点态 \(\lesssim S^2\)，整零端用 \(\sum_\alpha|\gamma_\alpha|\lesssim S^2H^2\)。相对 \(D X_1 S^4\) 总费 \(\lesssim F H^2/(N S)\)。

若两端均整零，则固定原真素对 \(b,b'=b+a,\ a<D\)。由 \(bb'\mid Ag+(k_b+k_c)d,\ FN<bb'\) 存在固定幂余，前稿 (5) 的既约分数恢复仍给唯一 \(g,d\)。再用前述两个非零整数的除数恢复 u,r、进而 \(\ell\)。每组模式仅 \(\lesssim B D\) 行对；两端都用 \(S^2H^2\) 后，费用 \(\lesssim H^4/(N^2 R)\)。因此 (2) 的全部均值补偿相对至多
\[
                  F H^2/(N S)+H^4/(N^2R).                           \tag{8}
\]

最后在**原未中心化、有所有真实窗**的跨项恢复 \((d\ell,L L')=1\)。按指定内素位置对 \(d\ell\) 除子作有限容斥。取上述每组共同模式，若 (7) 两端均非整零，指定钟的含固定素列 \(\lesssim H\)，其余钟各 \(\lesssim S\)，共付 \(1/V\)。若至少一端为整零，已在 (8) 的同样正计数内：非零端即使保其行筛，物理真列绝对和不增，整零端也只用原谱绝对质量。因此此处并没有给依行的 \((L,d\ell)\) 掩膜直接使用项目大筛。

最坏中心化项 \(Z/V^2\le A^{.3255-2(.163404)}=A^{-.001308}\)。单零 (8) 第一项 \(F=N/P\) 给 \(H^2/(P S)\le A^{.006734-.227736}\)；双零第二项至多 \(A^{-.036054}\)。软损后安全保 \(-.0011\)。本页所得是四个既有差均远时，仍可把**另一个整模真实方向**的连续带移出；未证明五者皆远的跨项，未闭整个 31.16。

---

## 五远三素真顶项：六个外素频率全本原且全离短整数带，整个并集的付款

使用 tshift_baxis/fullaxis 的**同一份**真 \(u,r,b,b'=b+a\) Fejér 比较，\(c=urb,\ c'=urb',\ 1\le a<D,\ D=A^{.008}\)。行数尺度 \(X_1=N^2S,\ S\asymp RB,\ C=NS,\ V=S/H,\ F=N/P,\ u=d+g\ell,\ (d,Ag)=1,\ d>1\)。两份真顶表 \(\alpha=(L,\kappa),\ \alpha'=(L',\kappa')\) 均保原小素、短有号 \(j_i\)、实帽及顶窗。各表 \(0<|\kappa|\lesssim SH\ll L\asymp S^2,\ (\kappa,L)=1\)，且内外素色不交。选出的新事件是**至少一个**如下六个条件成立：
\[
  |[\kappa\bar L]_e|_e\le W,\quad e=u,r,b;\qquad
  |[\kappa'\bar L']_{e'}|_{e'}\le W,\quad e'=u,r,b',
                  \qquad W=A^{.020}.                                 \tag{1}
\]
\([\ ]_e\) 是模真素 e 的类，\(|\cdot|_e\) 为最小代表绝对值；这不是 \(\kappa\bmod e\)，也不是两端局部差近。原 \(\kappa\) 在任一外素非单位恰落入其中的整数代表 0。本页将 (1) 的**整个有号并集**相对 \(D X_1 S^4\) 压到 \(\lesssim A^{-.0050}\)，允许同时留下前稿实、u、ur、移动 b、整 c 五差均远。没有任何一项要在两不同正比较之间相减。

在八内素全异的实际交叉先按 baxis §1 八位辅助着色，标记 \(I\subseteq\{u,r,b\}\)、\(J\subseteq\{u,r,b'\}\) 分别为两端要满足 (1) 的位置。用有限容斥精确给整个并集，故须估**每一个** \(I,J\) 不同时空的真实交，包括两端选中同一外 u 或 r，不假称两端除数条件独立。将五道旧差窗/补部作各自原共同 Fourier，含实模式。固定有限模式 \(h_M,h_u,k_b,k_c\)，按 fullaxis (7) 得本端各空间坐标
\[
 (Ag/d+s_u,\ Ag/d+s_r,\ Ag/d+s_b)_{u,r,b},\qquad
 (s_u,s_r,s_b)=(h_M+h_u+k_c,\ h_M+k_c,\ k_b+k_c).                \tag{2}
\]
另端用相同三个整数、自己的 b′。模窗系数的已证整数包络与两连续圆周 Fourier 各只有对数总损，因而可对每组真实移位统一估；不假定两个 \(\kappa/L\) 或两移位独立。以下暂不向正大筛塞入依 \(d\ell\) 的内素筛，末节再恢复。

### 1. 选定一端任意非空外素集：真实稀表重新缩模

对固定 I，写 \(\delta=\prod_{e\in I} e,\ c_0=c/\delta\)，尺度 \(\Delta,\ C_0=C/\Delta\)。对一天然整数向量 \(\mathbf m=(m_e)_{e\in I},\ |m_e|\le W\) 固定；对每个 \(\delta\) 按原角色拆分后， \(m=m(\mathbf m,\delta)\bmod\delta\) 为其 CRT 代表。实际
\[
 k=(\kappa-m L)/\delta\in\mathbb Z,\qquad
 e_c(\kappa X\bar L)=e_c(m X)\,e_{c_0}(kX\bar L),\qquad
 \frac{k}{L}=-\frac{m}{\delta}+\frac{\kappa/L}{\delta}.             \tag{3}
\]
若 \(c_0=1\) 末加性因子按 1 计。\(k\) 与 L 互素；各 \(e\in I\) 都是实际非零整数 \(\kappa-m_e L\) 的真素除子：\(m_e=0\) 时 \(\kappa\ne0\)，其余由 \(|\kappa|\ll L\) 不为零。因此**对每个固定 \(\mathbf m\)**，所有有序 \(\delta\) 表的真实系数平方能量之和 \(\lesssim\Sigma=S^2 H^2\)。这只用每份 \(\alpha\) 的除数上界，即使某些 \(m_e\) 相同也不增加，不是合所有 \(\mathbf m\) 后仍只有 \(\Sigma\)。同 \(L,\kappa\) 的原标签合并只有有界/除数级重数。

对 \(c_0>1\) 的正规单位空间样本，固定 \(\mathbf m,\delta\)，略去 (3) 中行共同模一 \(e_c(mX)\)。在 #571(2) 的项目大筛取真实 \(V_0\asymp\Delta V\) 个升举 \(y=x+j c_0\)。互反小实模的 \(k y/(L c_0)\) 先提出共同 \(-m y/(\delta c_0)\)，余下实斜率仅 \((\kappa/L)/\delta=O(1/(\Delta V))\)，故可积 Fourier 分离完全如 semiclock_sieve。每个原 L 的四小素有限方向仍本原（\((k,L)=1\)）；对固定 L 和 \(\mathbf m,\delta\)，若 \(k\equiv k'\pmod L\)，则 \(\kappa\equiv\kappa'\pmod L\)，而 \(|\kappa|,|\kappa'|\lesssim SH\ll L\)，故相同。完整 Parseval 保原稀能量。各 \((L,c_0)=1\) 门原样，\((L,\delta)=1\) 在实际真色自动。于是定 \(\delta\) 全单位平方范数
\[
        \lesssim (C_0^2+S^4/(\Delta V))\Sigma_{\delta,\mathbf m}
              =(C_0^2+S^3H/\Delta)\Sigma_{\delta,\mathbf m}.         \tag{4}
\]
给定 (2) 已移的 \(x\bmod c_0\)，所保外素坐标可先减去各自在 (2) 的已知模移，再恢复原 \(Ag/d\bmod c_0\)。不能把 \(e_c(mX)\) 当两端不同表的自动相消；它只在以下逐 \(\mathbf m,\delta\) 的单侧正平方中消掉。

### 2. 正规两端的全部基数，含三外素同时被选的真模 1

称固定 (2) 后两端每个外素坐标皆单位为正规行对。本节仅在两个真实端点的正范围用单侧平方，其他筛选与配对在两边 Cauchy 后放宽。每一端点最多出现 D 次。以 \(X_1S^4=N^2S^5\) 归一，每个固定 \(\mathbf m\) 的单位行平方界如下。

* \(|I|=1,\ \delta=e,\ E\asymp e\)：\(c_0=c/e\) 为其余两个真素的完整积，任何选择均有 \(FN<c_0\) 的严格余量（最小尺度 \(S\)）。由其两坐标的已知 \(g/d\) 模值读唯一既约 \(g,d\)，再恢复 \(\ell\)。给定 \(e,c_0,x\) 的原表示仅除数重。故 (4) 合 e 后费用
\[
                      H^2/(E^2 S)+H^3/(N^2 E).                       \tag{5}
\]
* \(|I|=2,\ \delta=rb,\ c_0=u\)：在定 \(\delta\) 的有序分解及真 u 后，真实未移 \(X_u=-A/\ell\)，且 \(\ell\asymp P\ll u\)，故 \(\ell\) 唯定，\(g\) 至多 F 选。以 F 乘 (4)，得 \(F H^2/S^3+F H^3/(N^2 S)\)。
* \(|I|=2,\ u\mid\delta,\ c_0=e_0\) 为另一小素、尺度 \(E_0\)：固定 \(\delta\) 已知 u，有序因子只除数多种。定原 \(x_0=Ag/d\bmod e_0\) 及 \(g\le F\)，\(\ell\equiv u/g-A/x_0\bmod e_0\)，给 \(F(1+P/E_0)\lesssim N/E_0\) 重数。以它乘 (4)，得 \(E_0 H^2/(N S^3)+H^3/(N^2 S)\)。
* \(|I|=3,\ \delta=c,\ c_0=1\)：这里不能用非零单位物理点，也不能宣称无项，不同 \(m_e\) 时确可有真同余。对每个固定 c、每个固定 L，CRT 只准 \(\kappa\equiv m L(c)\)；其真实全长 \(|\kappa|\lesssim SH\ll NS\asymp c\)，故至多一个 \(\kappa\)。每表最多 \(\lesssim S^2\) 个标签。在该表的绝对和上 Cauchy，平方 \(\lesssim S^2\Sigma_{c,\mathbf m}\)。固定 \(u,r,b\) 原行数至多 \(PF\asymp N\)；再按 §1 对固定 \(\mathbf m\) 的除数能量合原 c，得 \(H^2/(N S)\)。

未选的空侧 \(I=\varnothing\) 在所有单位点仅需原全长稀表，定 \(c,x\) 依 (2) 摘去三移后从全模读 \(g/d\)，无新样本重数，费用 \(H^2/S+H^3/N^2\)。对于非空的 \(|I|=j\) 个标记，须在每行合至多 \(O(W^j)\) 个真实 \(\mathbf m\)；先在此正平方 Cauchy，再合所有 \(\mathbf m\)，所以以上三类固定标记界要乘 **\(O(W^{2j})\)**，没有隐藏一份 m 数。按三素角 \(2h-\sigma\le.006734,\ 3h-2\nu\le-.040182,\ \nu\ge.275278,\ \sigma\ge.333041,\ E\ge A^{.166050},\ f\le.047562\)，相对指数空侧 \(\le.006734\)；非空一、二、三标记侧分别至多 \(-.206232+.040,\ -.325661+.080,\ -.268544+.120\)。两侧至少一个标记，故在同一 \(u,r,b,b'\) 的正规行对相对费 \(\le A^{-.0708+o(1)}\)。同一外 u/r 出现在两侧并不把能量再减；这里仅是两个正范数的 Cauchy，而非把素数选择当独立。

### 3. 非正规行：投影的唯一空间整零及其实际行数

用本节控制任一旧模态扭后 (2) 有任何坐标非单位的行对。记 \(C_I\) 为本端**不在 I 中的全部**素坐标在 (2) 均为零的事件（I 全时为空条件）。其余情况即至少有一枚未投影的单位坐标。对 I 中每个 \(e\)，积分其真实短整数斜率 \(\kappa/L\bmod e\) 的**有限**区间指示，归一 Fourier 系数绝对和 \(\lesssim\log A\)，每个值至多 \((2W+1)/e\)。模式 \(j_e\) 在物理 \(x_e\) 加 \((c/e)j_e\bmod e\)，不改任何别的坐标。两端若选同 e 各自真实区间属于各自表，不宣称给同一 \(j_e\) 或有独立稀性。定行以后由有限正交，遍历 I 的所有 \(j_e\) 时至多一个组合能把整个 c 点变零，且须先有 \(C_I\)。非零点的实际两钟表均 \(\lesssim S^2\)；整零点只用谱绝对质量 \(\lesssim S^2H^2\)。因此对非空 I 的真实标记表点态
\[
             |T_I(c,X)|\lesssim S^2\{1+
                 H^2 W^{|I|}/\Delta\ {\bf1}_{C_I}\}.                \tag{6}
\]
这里及下文 \(\lesssim\) 已含对数；空端点用 \(S^2(1+H^2{\bf1}_{X=0(c)})\)。逐钟选 \((d\ell,L)=1\) 的原素子表仍保这些物理点态，故本节可以直接带这些真门。

所有频率模式已固定。(2) 中任一坐标亡，即某真 \(u,r,b\)（或 b′）除 \(Ag+s_e d\)，该整数**绝非零**因 \(d>1,(d,Ag)=1\)。只用多项式范围整数的除数界。下列概率均指行对数除 \(D X_1\) 的上界；不需素数分布：

* 任一坐标亡，\(\lesssim F/N+1/R+1/B\)：u 亡先定 d,g 再以除数定 u、由 \(u=d+g\ell\) 定 \(\ell\)，合 r,b,a；r 亡或 b（b′）亡在原 \(d,\ell,g\) 后仅该素除数多种。任一端**整零**则先定 \(d,g\)，三真素均按三个非零载体作除数选择，另一移动 b 邻居至多 D 种；相对 \(\lesssim F/(N S)\)。此法也适用于 \(s_u\ell=A\) 的实端，不假设 \(A-s_u\ell\ne0\)。
* 单标记 \(I=\{u\}\) 的 \(C_I\) 迫真实 r,b 亡，定 \(d,\ell,g\) 两素皆除数重，概率 \(\lesssim1/S\)。若 \(I=\{r\}\) 或 \(\{b\}\)，\(C_I\) 迫 u 及另一个小素亡，先定 d,g，由非零载体读 u、得 \(\ell\)，再读该小素，余下一枚小素至多其全窗、邻居至多 D，概率 \(\lesssim F/(N\min(B,R))\)。任一单标记 \(C_I\) 的最坏概率因此 \(\lesssim A^{-.333041}\)。
* 两端都是各标一枚小素时，若 \(C_I,C_J\) 同时发生，**只使用其中一端**“u 与另一小素亡”的计数，概率仍 \(\lesssim F/(N\min(B,R))\)。这也包含两边恰为共同 r 或同一个 u 坐标亡，绝不将同一除数事件再乘一次。

逐 (6) 合回。为可核数，\(2h\le.340276,\ 4h\le.680552,\ E_{\min}\ge A^{.166050}\)，两个或更多标记的 (6) 额外因子的指数最多 \(.340276+.040-.332100=.048176\)（三标记更小）。在非正规支两个都多标记或无单标记奇点时，最粗整体 \(A^{-.166050+2(.048176)}\) 已足。一侧单标记自己的 \(C_I\) 才有额外 \(.340276+.020-.166050=.194226\)，若另一侧多标记，最坏 \(-.333041+.194226+.048176<-.0906\)。若别端**无标记**且整零，最多
\[
             {F H^2\over N S}
                \{1+ H^2 W/E_{\min}+A^{.048176}\}
                    \ \lesssim\ A^{-.026255+o(1)} .                 \tag{7}
\]
即便这时 (2) 两整点实际上都零，也适用，因至少一端的真实有限标记已经给 (6) 的 \(W/e\)（或更多因子），不必假造第二次 \(bb'\) 射入。

剩两端皆单标记且 \(C_I,C_J\) 同发生。若至少一个标记是 u，只取任一单标记事件的概率 \(A^{-.333041}\)，费用至多 \(-.333041+.680552+.040-.275278-.166050<-.0538\)。若两标记均为小素，用上列**不依赖两侧独立**的计数，最坏为
\[
 \frac{F}{N\min(B,R)}\,\frac{H^4 W^2}{e e'}
 \ \lesssim A^{.047562-.275278-.166050+
                     .680552+.040-2(.166050)+o(1)}
       =A^{-.005314+o(1)} .                                        \tag{8}
\]
如 \(e=e'=r\) 正是真同素两端，不再按两个独立除数计。只有一个 \(C\) 发生时由单标记的概率和以上较小费用即付。旧窗的有界对数总变差与标记区间的有限 Fourier 都按实际权保留，(6) 中没有多乘 \(W\) 的邻接度。

### 4. 恢复真内素门及原五远并集

正规点的正大筛没带依行的 \(d\ell\) 内掩膜。现在在原未缩模的有号跨项里精确扣任一内素整除 \(d\ell\) 的事件，按真位置容斥。每份标记投影按 §3 的同一真实有限 Fourier，在两端最终整点都不为零时，指定 \(d\ell\) 的一枚内素只有除数级选择，指定钟列总绝对值 \(\lesssim H\)，其余三钟各 \(\lesssim S\)，相对 \(\lesssim1/V\)。在正规点，若只选至多两外素，至少一个未动的旧单位坐标确保整点永不为零；只有选中三轴的端能在一个 \(j_u,j_r,j_b\) 组合整零，其在 (6) 的额外归一贡献 \(H^2 W^3/C\ll A^{-.20}\)。另一端在正规点的标记物理幅度（包括额外内筛）至多 \(S^2(1+H^2 W^3/C)\)，故该少数模式也付清。非正规行已可在 §3 直接保留行内选素门，不将任一带符号子和当正量。

上述对 63 个非空位置交均成立，取有限容斥后最坏仍 (8)，故保 \(-.0050\)。在剩余五远原项，两个谱点相对于各自 \(urb,urb'\) 处处本原，且六个未按 \(b,u,r\) 额外缩放的局部有理类的最小代表全部大于 \(A^{.020}\)。这是原外非本原等真实奇异支的共同剔除，不是全部一般本原交叉已经相消。

---

## 真三素非同 b：真实四张短分数的平均间距将尖锐实差窗扩大一个 V

仍用 tshift_baxis/fullaxis/outerprimitive 的同一 \(b'=b+a\) 真素零延拓，\(u,r,b,b'\) 及两端原单位门均保。沿前稿 \(S=BR,\ V=S/H,\ X_1=N^2 S,\ D=A^{.008}\)。四个真实单分数为 \(j_i/s_i,\ s_i=p_i q_i\asymp S,\ 0<|j_i|\lesssim H,\ (j_i,s_i)=1\)，每份两钟 \(\lambda=\kappa/L=j_1/s_1-j_2/s_2\)，另一份记 \(\lambda'\)。下述是比 tshift_near 的 \(A^{-.871}\) **整整宽约 \(A^{.163}\)** 的真窗：任一固定实中心 \(\xi_0\) 上，
\[
              |\lambda-\lambda'-\xi_0|\le\eta,\qquad
                              \eta=A^{-.7080}.                         \tag{1}
\]
可同步保旧四个有限/圆周差的远部、旧实差 \(|\lambda-\lambda'|>A^{-.871}\)、及 outerprimitive 的六外斜率皆大且本原，原八内素异并 \((LL',d\ell)=1\) 的有号交相对 \(D X_1 S^4\) 为 \(\lesssim A^{-.0015}\)。正中心 (1) 直接升级可删原点实带；平移中心用于指定窗口，不遍历全部中心后声称覆盖所有实差。用到 PQ physical_shortb_fourshift §2 的实四矩思想，但这里只在三素的原真样本、保证合分母合法时独立证明。

### 1. 原有号行如何交给两侧各自的正箱范数

如 baxis §1 八位辅助着色精确检测原八异。真实两张 \((L,\kappa)\) 顶表分别记 \(\gamma,\gamma'\)，每个合并系数模 \(\lesssim1\)（允许有界次序及软损）；\(\sum|\gamma|^2,\sum|\gamma'|^2\lesssim\Sigma=S^2H^2\)。先保下述任一四个旧有限/圆周差窗或其补，并暂不施依 \(d\ell\) 的内素行筛。用 fullaxis (7) 的真实共同 Fourier 将两端的空间点分别移为
\[
 (Ag/d+s_u,\ Ag/d+s_r,\ Ag/d+s_b)_{u,r,b}
   \quad\hbox{及}\quad(Ag/d+s_u,\ Ag/d+s_r,\ Ag/d+s_b)_{u,r,b'} ,
\]
其中 \(s_u=h_M+h_u+k_c,\ s_r=h_M+k_c,\ s_b=k_b+k_c\)。\(s_u,s_r,s_b\) 是每个共同模式内固定的整数，旧模系数在各固定倍窗的可和包络只付对数。旧实差/补部及新尖端 (1) 都能作共同实 Fourier：真实差的分母 \(\ll S^4\)，分界距各实际值 \(\gg A^{-4}\) 可由 \(S^{-8}\gg A^{-3}\) 选择；正负各端按是否含真等号选切点，卷积紧支帽，实 Fourier 总变差 \(O(\log A)\)，多项式大外尾任意阶。若 \(\xi_0\) 远到整个实际集合外则为空，反之各界一致。它们只给原系数共实扭，仍有上述真幅及能量，而非任意被实箱硬切后仍可当物理钟。

把两侧实轴各划相同宽度 \(\eta\) 的半开箱 \(I,I'\)（或给第二份平移整套分界）。能命中 (1) 的箱对每端度 \(O(1)\)；无边箱乘积被原指示真正杀掉。固定 (1) 的 Fourier 模式后只在这些候选箱对作两侧 Cauchy/Schur，端点每行在真实 \(b\mapsto b+a\) 中至多 D 次。因而相对预算只需分别在**两张自己的表**控制
\[
             {\cal E}=\sum_I\sum_{\rm actual\ rows}
                   |T_I(c,X^{\rm shifted})|^2 .                       \tag{2}
\]
每一侧 (2) 开出的两 \(\lambda\) 都属于该侧的**同一箱**，所以只需 \(|\lambda_\alpha-\lambda_\beta|\ll\eta\) 的一份总计数，不能将它当作每个 \(\alpha\) 的度，亦不在每个箱另付整张 \(\Sigma\)。第二份表虽可另色、另帽或箱起点不同，以下同一上界分别适用，最后两范数 Cauchy 合回。

### 2. 在移后的真实点保 u 坐标，再完成第二模 t=rb

给定 \(u,t,\ell\) 及 \(x=X^{\rm shifted}\bmod ut\)，先按 t 的除数选回 r,b，再在模 r、b 分别减回 \(s_r,s_b\)。真实 \(X/A=g/d\bmod t,\ FN<t,\ (g,d)=1\) 依旧给至多一组 \(g,d\)。此恢复对**移后 x 在 t 上非单位也成立**，不对该 x 求逆。其 u 坐标为 \(x\equiv-A\bar\ell+s_u\bmod u\)。因此只在逐箱正量 (2) 可放宽到整 \(u\asymp N,\ (u,A)=1;\ t\asymp S,\ (u,t)=1;\ \ell\asymp P,\ (\ell,u)=1\)，并完整遍历所有 \(x=x_0+uz,\ z\bmod t\)（t 的原分解只除数重）。新点按真实 \((L,ut)=1\) 定相位，保持各内模门；各单位原行皆可进此扩张，从未在原有号子部直接删素门。

展开 (2)，\(\Delta=\kappa L'-\kappa' L,\ Q=L L'\)，允许两张新箱内标签复用素。z 正交迫 \(t\mid\Delta\)。\(\Delta=0\) 由既约性仅真正同 \((L,\kappa)\)，正面积上界 \(N P S^2\Sigma\)。若 \(\Delta\ne0\)，仅除数多个 t，写 \(k=\Delta/t\)。每个 t 留下
\[
    t\,e_u(k s_u\bar Q)
          \sum_{\ell\asymp P,\ (\ell,u)=1}
                  e_u(-A k\,\overline{\ell Q}).                     \tag{3}
\]
额外模一项确实可依 \(u,t,\Delta,Q\)，但**不依 \(\ell\)**，故原 tshift_near 的整 \(\ell\) Weil 完成仍给 \(\lesssim\sqrt u (u,k)^{1/2}\)，着色/实扭均在表中且与 \(\ell\) 无关。合 u 时 \((u,A)=1,\ k\ne0\) 给 \(\lesssim N^{3/2}\)，每个不同标签对及其真系数至多 \(\lesssim S N^{3/2}\)。这里对整个同箱的各不同标签对只用 \(|\gamma_\alpha\gamma_\beta|\lesssim1\)，始终没有为宽带而假称每个标签行度变小。

### 3. 整数分母 \(s\sim S\) 的真实平均间距（处理约分重合）

在正计数中扩大至所有整数 \(s\asymp S\)、非零 \(j\)（取统一正光滑帽 \(\psi(j/H)\) 支配实际有效频；任意小软伸缩处理真 Schwartz 尾），无需将非本原 \(j\) 留在原有号和。真实半素数的有序分解只给软损。记
\[
 Z(v)=\sum_{s\asymp S}\sum_{j\ne0}\psi(j/H)e(vj/s).
\]
用在 \([-1,1]\) 至少为 1 的非负常倍 sinc² 核，其 Fourier 有紧支，对四个单分数 \(j_i/s_i\) 得任一固定共同差中心附近宽 \(\asymp\eta\) 的**总**真四元组数至多 \(\lesssim\eta\int_{|v|\lesssim1/\eta}|Z(v)|^4\,dv\)；实际 (2) 只需中心零。小 \(|v|\lesssim V A^\tau\) 用 \(|Z|\lesssim S H\)。更大多项式 \(|v|\) 时补回 \(j=0\) 做整 j-Poisson；每个有效非零整数 \(ns\) 在 \(|ns-v|\lesssim V A^\tau\) 内，可选 s 至多除数级，所有非零 n 合计 \(\lesssim HV=S\) 加软损。\(n=0\) 的共项至多 \(SH(1+|v|/O(V))^{-K}\)，在更大区取任意阶消掉；中间伸缩区放回小 v 部即可。撤去 \(j=0\) 每 s 仅常数。按倍段衰减处理所有尾，故大 v 点态为 \(\lesssim S\)。

二矩不能假定合数 s 上的 \(j/s\) 仍两两不同。把每个非零 \(j/s\) 约为 \(a/b\)，其可能的正整数缩放数记 M。若 \(K\le M<2K\)，必 \(b\ll S/K,\ 0<|a|\ll H/K\)；若 \(|a|<1\) 的上界则该层为空。故该层至多 \(O(SH/K^2)\) 个非零既约分数，每项合并系数模 \(\lesssim K\)。合倍段后真正的合并系数二能量 \(\lesssim SH\log A\)，没有使用任意大最大重数来乘整表。\(\psi\) 的固定软帽亦同。不同既约值间距 \(\gg S^{-2}\)，对开二矩后的 \(\min(2L,1/|\theta-\theta'|)\) 用调和行和，得
\[
                  \int_{-L}^L |Z(v)|^2dv\lesssim(L+S^2)S H.
\]
因此每侧 (2) 的全部同箱真实标签配对数（含同项也可）统一至多
\[
 {\cal N}(\eta)\lesssim
   \eta V(SH)^4+S^2(1+\eta S^2) S H
     =\Sigma\{\eta S^3H+V(1+\eta S^2)\}.                            \tag{4}
\]
(4) 的右边是对**全部**实箱一次估，不对每箱或每个 \(\alpha\) 独立使用。精确标签有序与已合并 \((L,\kappa)\) 的差只带有界/除数重。

### 4. 原预算及与六个外斜率门的真正交集

将原面积和 (3),(4) 还至 (2)，Schur/Cauchy 收回原 \(D X_1 S^4\) 预算的归一上界
\[
       H^2/(F S)+\frac{H^2}{\sqrt N S^2}
                       \{\eta S^3H+V(1+\eta S^2)\}.                 \tag{5}
\]
三素十六角 \(2h-\sigma-f\le-.040808\)，第二项三支的原指数分别是
\[
    \log_A\eta+3h+\sigma-\nu/2,\quad
    h-\sigma-\nu/2,\quad
    \log_A\eta+h+\sigma-\nu/2 .
\]
最大常数分别为 \(.706307,\ -.301053,\ .366031\)；例如首个最大在
\((\nu,\pi,\eta_{\rm box},j_0)=(.275298,.499592,.061706,.166050)\)。取 (1) 最坏 \(-.001693\)，足留 \(-.0015\)。

(5) 暂未向系数安依 \(d\ell\) 的任意掩膜。若只须八异且 \((d\ell,LL')=1\)，在尚未分箱的原真实窗逐个共同 Fourier 付交：定所有已选有限及圆周扭，若两物理点都非整零，指定内素除 \(d\ell\) 的真钟列绝对和 \(\lesssim H\)，其余三钟各 \(\lesssim S\)，共 \(1/V\)。可能至少一端整零时，照 fullaxis §3 固定 \(d,g\) 的三个非零整数除数和真 \(bb'>FN\) 的双端恢复，费用 \(F H^2/(NS)+H^4/(N^2R)\)。新实窗及旧实窗的共同实扭始终只移动帽，以上界对所有多项式实移一致。

若还留六个 \(|[\kappa/L]_e|>A^{.020}\)（含外本原），不能从一般的有号 (1) 直接任减。对其补即 outerprimitive 的 63 个非空选位交，**在本次新增的 (1) 下重新**作该篇 (2)–(8)：只须先将 (1) 按 §1 的尖端作一个额外共同实 Fourier，不分箱；每份真实 \(\gamma\) 乘 \(e(v\lambda)\)。缩模稀能量、实斜率提中心及 (3) 的可积互反分离均对这样的系数相位一致；物理点态仅将真实时钟帽平移、谱绝对量不变，数行及所有外 gcd 门全不变。于是该新实窗与六外短标记并的真实交仍付 \(\lesssim A^{-.0050}\)，包括行掩膜恢复。此时才从原 (1) 作确切有限容斥。仍未付的是四条有限/圆周原远门、六个真外长本原以及实差在所选 \(\eta=A^{-.7080}\) 窗之外的真正大有号相关。

---

## 分支交接

已核对[对端 22:30 交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/543aa3fec1420726c825a7860779c22938a58f1e/collab/dot/2026-12-17-evening-proof-handoff.md)。其第一盒合表四异原比较有两种独立结果：[预定 \(r\) 剩余类带](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/543aa3fec1420726c825a7860779c22938a58f1e/collab/dot/2026-12-17-first-box-pooled-right-r-cross-band.md) 和[真实四命中的短整数提升差](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/543aa3fec1420726c825a7860779c22938a58f1e/collab/dot/2026-12-17-first-box-pooled-right-physical-contrast.md)，不把两种掩码任意拼合；对端最新的 [mixed CRT 数值与代数检查](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/543aa3fec1420726c825a7860779c22938a58f1e/collab/dot/check-first-box-pooled-right-mixed-crt-band.py) 也不当作完整解析结论。[#478 的 raw-h 恢复](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/543aa3fec1420726c825a7860779c22938a58f1e/collab/dot/2026-12-17-478-native-holo-common-b-raw-h-means.md)保原单位 \(\nu_0\)，估掉真实均值修正，未宣称一般高导子已闭。本方继续同 \(y\) 原母平方、真二素高斯差频与真三素短外移位三路，不重做对端这些比较。