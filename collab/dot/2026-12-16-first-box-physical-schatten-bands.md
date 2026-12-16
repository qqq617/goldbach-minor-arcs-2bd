# 原两坐标 Schatten 矩形：同一右素数出现三次或四次

延续 [原矩形的精确核](2026-12-16-first-box-physical-schatten-rectangle.md)（56332e5c / f4005733）。
设 \(\mathcal V_4=C^3(SH)^4/N=N^2S^7H^4\) 为该文四次迹充分门槛。
支付原帽下 \(j=5\) 的重次型 \((4,1,1,1,1)\) 与 \((3,2,1,1,1)\)。
两者都保留单位和两个去常数投影。
余下 \((2,2,2,1,1)\) 和 \(j\ge6\) 未证。

## 1. 单素数带

\(u\asymp N,r\asymp S\) 是原素数，\(c=ur\asymp C=NS\)，\((c,A)=1\)。
只在 \(x\in\mathbb F_u^\times,y\in\mathbb F_r^\times\) 上取矩阵，
\(X=Ax_c\bmod c\)，其中 \(x_c\) 是 \((x,y)\) 的 CRT 合成。
固定右素数 \(p\sim S,p\nmid c\)，取精确排列的两个 CRT 网格
\[
 \theta_x=\frac{A x\overline{rp}\bmod u}{u},\qquad
 \theta_y=\frac{A y\overline{up}\bmod r}{r},\qquad
       e_c(aX\bar p)=e(a(\theta_x+\theta_y)).
\]
令 \(\theta_p=\theta_x+\theta_y\bmod1\)。
任一尺度 \(L=H\) 或 \(L=H_0=HA^{-.0027}\)，令
\(G_{p,L}=\sum_a\phi_{p,L}(a/L)e(a\theta_p)\)，其中 \(\phi_{p,L}\) 是统一 Schwartz 帽；
低尺度乘 \(\rho(a/H_0)\) 后仍有统一导数矩。
对任意固定 \(B\)，Poisson 给 \(|G_{p,L}|\ll_B L(1+L\|\theta_p\|)^{-B}\)。
若 \(m\le O(L)\)，对每个固定 \(b\ge0\)
\[
 \sum_{p\sim S,p\nmid c}(1+m\|\theta_p\|)^b |G_{p,L}(c,X)|^2
          \lesssim S L,\qquad
 \sum_{p\sim S,p\nmid c}|G_{p,L}(c,X)|\lesssim S .               \tag{2}
\]
确实以 \(0<X<c\) 代表单位，加法互反给
\(\theta_p=-X\bar c/p+X/(cp)\bmod1\)。若 \(\|\theta_p\|\ll 2^j/L\)，
则有整数 \(|b'|\ll 1+2^j S/L\) 使 \(p\mid X-cb'\)。
后数非零，给除数级数素数。对 \(j\) 用 Poisson 衰减即可，平方界亦可
在加权绝对和上乘点态 \(O(L)\)。所有界容许项目约定的小幂。
对 \(T_p=G_{p,H}-\psi_p(0)\)（原帽 \(a\ne0\)）与
\(T_p=G_{p,H}-G_{p,H_0}\)（高帽 \(a=0\) 正好为零），都有
\[
                  \sum_p|T_p|\lesssim S,\qquad
                  \sum_p|T_p|^2\lesssim SH .                   \tag{3}
\]
第二种只在 [高帽前置分解](2026-12-16-first-box-divisor-character-principal-axes.md)
(c572b5c / a1087a6, §3) 的充分途径使用。原 \(\mathcal R_G\) 层
先以三角去除低帽，其归一平方因子 \(H_0/\sqrt S\le A^{-.0000575+o(1)}\)
（#554 §1），并非在有号原迹里直接截 \(a\)。
Schwartz 尾可按任意小固定幂作光滑截断，仍保持统一帽界，主频
\(|a|\ll H A^\varepsilon\ll p\)；所弃尾为任意小幂高阶。

写 \(T_i=\sum_{p\in\mathcal P_i,p\nmid c}T_p\) 为任意色类合计。
由于 \(SH A^\varepsilon\ll c\)，单频 \(a/p\bmod c\) 注入
（交叉分子同余即真实相等，再由既约素分母恢复 \(p,a\)）。
完整 CRT Parseval 即给单位格上的 \(\|T_i\|_F^2\lesssim C SH\)。
联合两表用 [573](../codex/573-even-moments-for-integer-denominators.md)
\(m=2\)（任意色类可置零）得
\[
    \sum_c\|T_i\odot \overline{T_j}\|_F^2\lesssim C^2(SH)^2,  \tag{4}
\]
因为 \(S^3H/C^2\) 有固定负幂。\(\odot\) 为逐元积。

给定 \(p\)，按 \(\theta_x,-\theta_y\bmod1\) 划 \(m\) 等箱。行、列箱之差
为 \(j\bmod m\)，用最短有号代表。一个 \(j\)-带由互不共享行、列箱的块组成；
每块至多 \(O(C/m^2)\) 元，\(1+|j|\asymp1+m\|\theta_p\|\)。
当 \(m=\lceil L\rceil\) 或 \(m=\lceil H_0\rceil\le O(L)\)，每个该块的
\(G_{p,L}\) 振幅 \(\ll_B H(1+|j|)^{-B}\)（也可用实际振幅 \(L\)）。
由 (2) 乘 \(|T_i|^2\) 再用 Parseval，对任意固定 \(b\)
\[
 \sum_{c,p}\sum_{j,\ \mathrm{block}}(1+|j|)^b
            \|(G_{p,L}\odot \overline{T_i})_{\mathrm{block}}\|_F^2
                      \lesssim C^2 S^2H^2.                   \tag{5}
\]
任何共轭摆放不变。

每种重次型对不同右素数独立均匀染五色，指定每个结构角色单一颜色且五色互异。
相同角色各次出现仍是**同一个**素数变量；不同角色由颜色保证互异。
合法五元组遇到该指定染色的概率恰为 \(5^{-5}\)。故取同一染色的有号迹、
再取期望并乘 \(5^5\)，精确恢复每一布局；有限种布局和各分母方向分开。
两种重次型均有单现素数，故 \(\Delta\ne0\)；两角型中的一对相同分母可能
有理相等，在 §3 末单独付掉。

## 2. 四重公共素数（原帽）

固定 \(p\)，每角形如 \(M_{p,i}=T_p\odot\overline{T_i}\) 或反向。
单位常数左右投影收缩每个 \(S_4\) 范数，故单一布局绝对值
由四个 \((\sum_{c,p}\|M_{p,i}\|_{S_4}^4)^{1/4}\) 的积控制。
将 \(T_p=G_{p,H}-\psi_p(0)\)。对 \(G\) 部分取 \(m=\lceil H\rceil\)。
由 \(|T_i|\lesssim S\)，每块 \(\|M_{\mathrm{block}}\|_F^2\lesssim C S^2\)。
每带为正交直和，故
\[
 \|M_{\mathrm{band}}(j)\|_{S_4}^4
   =\sum_{\rm block}\|M_{\mathrm{block}}\|_{S_4}^4
   \lesssim C S^2\sum_{\rm block}\|M_{\mathrm{block}}\|_F^2 .
\]
由三角及加权 Hölder，
\(\|\sum_jM_{\mathrm{band}}(j)\|_{S_4}^4
 \ll\sum_j(1+|j|)^8\|M_{\mathrm{band}}(j)\|_{S_4}^4\)；
常数因 \(\sum_j(1+|j|)^{-8/3}<\infty\) 一致，(5) 得 \(C^3S^4H^2\)。
零项有 \(\|T_i\|_{S_4}^4\le\|T_i\|_F^4\lesssim(CSH)^2\)，
共有 \(O(CS)\) 个 \(c,p\)，代价 \(\lesssim C^3 S^3H^2\)。
所以
\[
       |\text{四重型迹}|\lesssim C^3 S^4H^2
            =\mathcal V_4\, N/H^2,\qquad z-2h\le-.01453 .     \tag{6}
\]
高帽下同样：\(G_{p,H_0}\) 取 \(m=\lceil H_0\rceil\)，用振幅 \(H_0\) 而非 \(H\)。

## 3. 三重与双重公共素数（原帽）

\(p\) 出现于三个角，\(q\) 出现于两个。以下仍用原 \(T_p=G_{p,H}-\psi_p(0)\)。

**\(p,q\) 仅在一角相遇。** 四角依角色记为
\(A= T_p T_q, B=T_p T_i, C'=T_p T_j, D=T_q T_k\)（允许实际共轭），
不要求这些角色的环序是列出顺序。将三处 \(T_p\) 展开为全帽与常数零项，
\(\epsilon_A,\epsilon_B,\epsilon_C\in\{0,1\}\) 指示取常数。均以 \(m=\lceil H\rceil\)
划箱，固定出现的全帽带偏移；取常数的角没有两端箱关系。

原迹是
\(\mathrm{Tr}(A_1\Pi_r A_2^*\Pi_u A_3\Pi_r A_4^*\Pi_u)\)，
其中 \(\Pi_v=I-J_v\)，\(J_v=e_ve_v^*\) 为单位坐标常数投影。
展开有限 16 项。若一边取 \(J\)，两端箱独立，截在两箱的
算子范数 \(\sqrt{\#\mathrm{bin}\,\#\mathrm{bin}'}/(v-1)\ll m^{-1}\)。
其他边须同箱，算子范数至多 1。带关系与未破边关系在八个端箱顶点
构成原八环去边后的森林，因 \(D\) 无带，至少缺一条。
若有 \(k\) 条 \(J\) 边，森林有 \(k+1+\epsilon_A+\epsilon_B+\epsilon_C\)
个连通分支，每个分支任定一个端箱则其余由固定平移唯一确定。
给定 \(B\) 的完整块，确定 \(1+\epsilon_B\) 个分支：缺 \(B,D\) 两条角边时，
不能沿外侧原环连接 \(B\) 两端。这给 \(B\) 单块至多
\(m^{k+\epsilon_A+\epsilon_C}\) 次，\(C'\) 同理至多 \(m^{k+\epsilon_A+\epsilon_B}\)。
每配置迹以 \(O(m^{-k})\) 乘四角块 Frobenius 范数积控制
（Schatten Hölder，各角 \(S_4\le S_2\)）；没有假定投影保持带。

固定配置先对 \(q\) Cauchy，用 (3) 及每块 \(O(C/H^2)\) 元得
\[
 \sum_q\|A_{\rm block}\|_F^2
       \lesssim CSH\, H^{-2\epsilon_A}(1+|j_A|)^{-b},
 \qquad
 \sum_q\|D_{\rm block}\|_F^2
       \lesssim CS^3/H.
\]
若 \(A\) 取常数则该处带因子省略。两根之积为 \(CS^2 H^{-\epsilon_A}\)
乘带衰减。余两角按 \(c,p,\mathrm{config}\) Cauchy：固定偏移时
\(B\) 的单块总平方由 (5) 给 \(C^2S^2H^2(1+|j_B|)^{-8}\)；
若 \(B\) 是常数乘 \(T_i\)，无偏移，其全块总平方由 Parseval 乘
\(O(S)\) 个 \(p\) 给 \(C^2 S^2H\)。\(C'\) 相同。
因此块多重度开根的总因子 \(m^{k+\epsilon_A+(\epsilon_B+\epsilon_C)/2}\)
恰由 \(m^{-k}H^{-\epsilon_A-(\epsilon_B+\epsilon_C)/2}\) 吸收。
现存各带偏移用衰减逐一求和。无论常数位于哪个角，得
\[
 |\text{一角型迹}|\lesssim C^3 S^4H^2
           =\mathcal V_4\,N/H^2.                              \tag{7}
\]
该布局四个既约分母两两不同。

**\(p,q\) 在两角相遇。** 两角形如 \(A_q=T_p\odot T_q\)（允许实际共轭），
另两角为 \(U=T_p\odot T_i,V=T_j\odot T_k\)。
在任一固定行或列，按另一侧均匀的 \(p\)-CRT 网格，用 Poisson 衰减
给 \(|G_{p,H}|\) 的绝对和分别 \(O(r),O(u)\)；\(\psi_p(0)\) 也满足。
因此 Schur 给任一 \(pq\) 角
\[
    \left\|\sum_q A_q A_q^*\right\|_{\mathrm{op}},
    \quad\left\|\sum_q A_q^*A_q\right\|_{\mathrm{op}}
          \lesssim C S H .                                    \tag{8}
\]
例如第一式对第 \(x\) 行用
\(\sum_q|T_q(x,y)T_q(x',y)|\lesssim SH\)，再用
\(\sum_{x'}|T_p(x',y)|\ll u,\ \sum_y |T_p(x,y)|\ll r\)。
把任一 \(A_q\) 换成 \(\Pi_u A_q\Pi_r\)，相同界由 \(0\le\Pi_v\le I\) 保留。
若两个 \(pq\) 角在迹中相邻，横向拼接因式给
\(\|\sum_q A_q B_q^*\|_{\mathrm{op}}\lesssim CSH\)
（或转置版本）；若两者位于对角，用
\[
 \left|\sum_q \mathrm{Tr}(A_q U^* B_q V^*)\right|
       \le \left(\sum_q\|A_q U^*\|_F^2\right)^{1/2}
             \left(\sum_q\|B_q V^*\|_F^2\right)^{1/2}
       \lesssim CSH\|U\|_F\|V\|_F .
\]
三处使用已投影矩阵，余角也投影收缩。
点态 (3) 后 Parseval 给 \(\sum_{c,p}\|U\|_F^2\lesssim C^2S^2H^2\)，
以 (4) 乘 \(O(S)\) 个 \(p\) 得 \(\sum_{c,p}\|V\|_F^2\lesssim C^2S^3H^2\)。
在 \(c,p\) 上取 Cauchy 即
\[
   |\text{两角型全迹}|\lesssim C^3 S^{7/2} H^3
          =\mathcal V_4 \frac{N}{\sqrt S H},\qquad
     z-\sigma/2-h=1-q-3\sigma/2\le-.012235.                    \tag{9}
\]

**两角型的有理相等交项。** 两个 \(pq\) 角可有同一有理谱
\(z=a/p-b/q\)，或其方向变体。另两角的分母均不同，故这是唯一可能
的有理相等，不可假定不存在。取 \(P^U,P^V\) 为两角的单位谱投影矩阵，
即 [原矩形](2026-12-16-first-box-physical-schatten-rectangle.md) §1 中归一。
由上述物理范数分别有 \(\sum_{c,p}\|P^U\|_F^2\lesssim CS^2H^2\)、
\(\sum_{c,p}\|P^V\|_F^2\lesssim CS^3H^2\)。
若相等沿模 \(r\) 的邻边，另一同轴核为 \(r\Pi_r\)，两个模 \(u\) 的核
共同截取第 \(z_u\) 行；精确收缩由
\(c^2\|P^U(z_u,:)\|_2\|P^V(z_u,:)\|_2\) 控制。
模 \(u\) 相等的邻边同理取列。若相等是对角，另外两角的核和分离，
由 \(c^2|P^U(z_u,z_r)P^V(z_u,z_r)|\) 控制。
固定 \(p\) 后，同一模 \(u\) 行的此类 \(z\) 至多 \(\lesssim H^2 S/N\)：
先定 \(a,b\)，唯一恢复 \(q\bmod u\)，而 \(q\sim S\)。模 \(r\) 列至多
\(\lesssim H^2\)。两坐标同定时先定 \(a\)，然后由模 \(c\) 的单频注入
唯一恢复 \(b,q\)，至多 \(\lesssim H\)。所有帽系数仍有界，取最大桶
\(H^2 S/N\) 再用两全能量 Cauchy，全部相等交项
\(\lesssim C^3 S^{7/2}H^4/N=\mathcal V_4/S^{1/2}\)。
这允许由 (9) 去掉交项，严格付掉既约谱互异的残余部分。
单现素数仍保证 \(\Delta\ne0\)。

因此在同一原帽下，\((3,2,1,1,1)\) 的两个布局均以固定负幂付掉。
余下 \((2,2,2,1,1)\) 和 \(j\ge6\) 的真正有号项仍未证。

有限核查：`check_first_box_physical_schatten_bands.py`。核 CRT 网格符号、
缺带角与常数分支的箱多重度、带矩阵投影展开及精确端点指数，
不替代 Poisson 或渐近估计。
