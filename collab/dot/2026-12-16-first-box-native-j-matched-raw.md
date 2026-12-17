# 第一盒原 J：互素位移上同一原始 b 与同一右双列

接 [单位位移的局部去简](2026-12-16-first-box-native-j-delta-unit-local.md) 和 [真 \(\nu\) 单位转移](2026-12-16-first-box-native-j-delta-nonunit.md)。沿真 \(U=Y,l=D,p=P_0,b=e\) 支，\(c=ur,\ C_0=NV_b,\ J=C_0/P_l,\ V=S/R,\ F=N/P_l,\ K=HV/B\)。本稿只付纯普通 Kloosterman **三重不等**中的如下真子项：
\[
   p\ne p',\quad (\delta,c pp')=1,\quad
   (b,v,w)=(b',v',w').
\]
最后等号是两份 **原双列**的 label 等号（固定有序，若使用无序表只多固定次置换），并要求 v,w 的两枚真长素数不同；它们只可能共有各自小因子，因此 \(s=(v,w)\lesssim A^{.00262}\)。这与从既约 \((Q,k)\) 定义的对角不相同。其它 c、真实单位掩码及 p 依赖筛仍是此前同一个 \(p\)-Ramanujan 展开。保持同一真 \(\beta\) 模式（短数字在原帽上可平滑分倍段）；本稿不声称任意非光滑双系数也有物理 Poisson 界。

## 1. 完整局部矩阵、真 raw block 和共同峰

以 \(\iota=(b,v,w)\) 记这个原 block。先保留同一真实非零差表，\(0<|a_1|,|a_2|\lesssim H\)，\(\Delta=a_1w-a_2 v,\ b\mid\Delta\)。因为 \(H s\ll V\)，\(a_1w=a_2 v\) 不可能（需 \(v/s\mid a_1\) 及 \(w/s\mid a_2\)），所以这 **一个** block 不含曾暂复的零差，打开 b 提升时无须暗中删掉一项。固定 p 后中心化的有效类表记 \(B_{c,p,\iota}\)。双加性 Fourier 的真正单位物理坐标不受两投影影响。对 \(X\in(\mathbb Z/c\mathbb Z)^\times\)，其物理函数原样等于
\[
 {\cal F}_{c,p,\iota}(X)
   =\frac{w_p}{B}
     \sum_{\substack{\xi\bmod M\\ \xi\equiv A\overline{pX}\,(c)}}
           T_v(M,\xi)\overline{T_w(M,\xi)},\qquad M=cb ,
\]
其中 \(T_v(M,\xi)=\sum_{a\ne0}z_{v,a}e_M(a\xi\bar v)\)，w 侧同理。这个式子由 b 个 lift 的原正交直接给出，精确地生成 \(b\,1_{b\mid\Delta}\)；\(b/B\) 是原 block 权。原 \((v w,M)=1\) 始终保留，b 合数无障碍。每个单位 \(\xi\bmod c\) 只对应一个 X。

分别取真实平滑短数字倍段 \(H_i\lesssim H\)（非零数字可用避开 0 的帽），通常 Poisson 不改符号地留下绝权 \(H_1H_2\) 及 \(v y_1\equiv w y_2\equiv\xi\ (M)\)。二变量帽可能变号或含实模式相位，以下全部以统一 Schwartz 包络取绝对值。倍尾 \(|y_i|\ll 2^{j_i}M/H_i\) 时，
\[
 v y_1-w y_2=M h,\qquad s\mid h .
\]
因 \(s\) 是模 M 单位，第二式无条件由第一式推出。可选 h 数 \(\ll (V/s)\max_i(2^{j_i}/H_i)\)。逐固定 h，在较短 y 区间里是一条步长 \(\asymp V/s\) 的原整格，故点数 \(\ll (M s/V)\min_i(2^{j_i}/H_i)\)。两处的 +1 都由真尺度吸收（\(V/(sH)\gg1,\ M/(VH)\gg1\)）。乘积 \(\ll M 2^{j_1+j_2}/(H_1H_2)\)；Schwartz 尾合计。于是整个 b-block 的真实物理一范数
\[
                      \sum_{X\bmod c}^*|{\cal F}_{c,p,\iota}(X)|
                             \ll_* M/B\asymp c .                    \tag{1}
\]
这不是用点态正值替换两份有号帽；在 (1) 中只取绝权作真实计数。

## 2. 先给无有效类排除的匹配 block 界

在 \((\delta,P)=1\) 上 Ramanujan 因子恰为 1。对固定 c,p,p′,b,v,w 和两个物理坐标 \(X,X'\)，真实位移只能取
\(\delta\equiv\pm P(X-X')\pmod c\)（符号按前稿的整体反射）。Schwartz 权在这一剩余类的绝和 \(\ll1\)，因为 \(P P_l\ll c\)，同一坐标至多一个主位移。故在完整局部矩阵（尚未排除有效类相等）上，由 (1) 两次得到每 block 绝对界 \((J/P)C_0^2\)。求和 c,p,p′ 和真实共同 \((b,v,w)\)（至多 \(O_*(B V^2)\) 个）：
\[
          \mathcal E_{\rm matched,full}\ll_*J C_0^3 B V^2,\qquad
          \frac{\mathcal E_{\rm matched,full}}{\mathcal E_*}
                        \ll_*\frac{JB}{R H^2}.
\]
同时用同一个角的第一容量，W 指数**恰**是
\(\tfrac12(\log_A F-\log_A B)\)，最大 −.0011075。不得先取两个不相干的最大角再相加。这里是 \((\delta,P)=1\) 真实部分；若换成 \(\delta\) 被 p 或 p′ 整除，则不再有这个权界。

## 3. 真实不等掩码的全部交集及首项遗漏

必须把同 \(\lambda\)、同 \(\gamma\) 及二者同逐项补算，不能把 §2 的完整有号界视为对这些掩码单调。对固定 block，\(k=(a_1 w-a_2 v)/b\) 在本长度 \(|k|\lesssim K<c\)，逐 k 真实记录数 \(O(1)\)：差坐标步长 \(\gg V/s\gg H\)。总记录数 \(\ll H^2/B\)，固定一个数字并按另一个数字的真正模 b 同余计（短段也可用 \(H(1+H/B)\ll H^2/B\)）。令 \(L_0=H^2/B,\ M_q=1+K/q\)。对每 p 的系数组，原 map \(k/(p v w)\bmod c\) 注入，双中心后有：
* 总绝和 \(O_*(L_0)\)，逐 q 行绝和 \(O_*(M_q)\)，逐 \((\lambda,\gamma)\) 元素 \(O_*(1)\)；
* 原 \((0,0)\) 无非零 k，中心后该元素 \(O_*(K/c)\)：两个行列均值至多 \(M_u/r+M_r/u\)，总均值至多 \(L_0/c\)。真实 \(K\gg u,r\)，所以这里的 \(+1\) 也已支付。

对同 q 类掩码，在 \((\delta,c)=1\) 上，除恰两输入都为零外，局部完整位移矩阵有 Weil \(O(\sqrt q)\)；两个零输入时 \(q-2\)。因此对单个 block、p,p′ 与位移，以下四种互斥格子依次给上界
\[
 \sqrt c\, L_0 M_q,\quad
 q\sqrt{q'}\, M_q^2,\quad
 \sqrt q\,q' M_{q'},\quad
 c(K/c)^2 .
\]
第一项两局部均不是双零；第二项本 q 类双零、另一局部非双零；第三项相反（逐 \(\lambda\) 用元素上界乘固定零列的 \(\ell^1\)）；末项是真两个局部同时双零。这里已逐项取绝，所以保持另一个真实同类约束只会减少各格子，不需要把有号和强行放大。对调 q,q′ 同理。权绝和 \(O(C_0)\)、p 对 \(O(R²)\) 及 c、block 数合计后，相对 \(\mathcal E_*\) 分别为这些四个量乘 \(R/(C_0 L_0)\)，均严格付。

最后由完整双位移矩阵回到纯普通 S_c：其中任一 \(-1\) 项在完整 q 加性坐标的 \(\lambda\ne\lambda'\) 下用双中心收缩到同 q 类，另一局部不等矩阵范数 \(O(q')\)；同一真实 block 无碍。双中心收缩且 \(\|A_{c,p,\iota}\|_2^2\ll_*L_0\)（真实 k 注入、记录数有界）。权和、c、p、block 合计，单边遗漏相对 \(R/q\)，两边 \(R/C_0\)。如还需跟前稿的小 \(\delta\) 或低度图分开，前者是相同 §2 的绝和子集，后者在固定**此 block** 的真矩阵用同一 Schur 范数（再用这条原 \(L_0\) 范数），并非旧有号遮罩自动转移。

于是这一个真实匹配 block 且 \((\delta,pp')=1\) 可从剩余纯普通 S_c 三重不等项删除。b 或右双列不匹配、或 \(\delta\) 与 pp′ 有公因子的单位位移没有由本文支付。原第一盒未闭。


[原 b 提升、峰格、位移与角点复验](check_first_box_native_j_matched_raw.py)。
