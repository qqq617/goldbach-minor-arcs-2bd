# 31.16 的共素数短表与第一盒真实异谱比较

固定上游 [Codex #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，续 [04:04 的有理剪切和谱相干](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/251f07810e04fd5cf2f3bcb121f26805213b6145/collab/dot/2026-12-18-3116-rational-shear-and-spectral-coherence.md)。各节均保其原正比较或有号父；独立比较的筛选不能叠加。

- **二素 31.16。** 对同一大共同素数的真实右钟支付全同位和规定度数的图，并把有号幅归约到一个共同仿射窗。另在未抽的原 #517 两钟中，耦合商方向与共同桶得到全局至多 \(A^{.009+o(1)}\) 个真正有序钟对，所有对共享一个短整关系；原几何和反密度仍在，宽有号残项未估。
- **三素 31.16。** 分别支付真同标签与实际大素数上的完整模共振（含非字面零）。另在原未抽四钟上构造双表或一条合频线；后一方案把真实双钟标签压到 \(A^{.016468+o(1)}\)，在保反密度和两整钟下估完整共振及预定的真模响应。一般非共振不由此得界。
- **第一盒。** 在同一扩大满层比较中，真旧层、连续和例外及完整同 \(x\) 已支付。对既约比 \(a/d=x/x'\)，在实际 \(h\) 支上用真 Ramanujan 核得到不限制谱度的全部 \(0<|a-d|\le A^{3.734}\) 异 \(x\) 项，严格余量 .001620。更大差另有实际 Hecke 加权谱对界；完整稠密图仍开。

冻结引理未证；此提交不是整体 Lean 形式化。

## 分支对齐

核对了[对端同一提交的交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/47fb5e3922ea80c6bd3b56e570cd1db593219ee6/collab/dot/2026-12-17-evening-proof-handoff.md)、[真实移动尖点联合范数](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/47fb5e3922ea80c6bd3b56e570cd1db593219ee6/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-induced-packet.md)、[原左 \(X\) 的规范因子归约](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/47fb5e3922ea80c6bd3b56e570cd1db593219ee6/collab/dot/2026-12-17-first-box-low-left-canonical-return.md)和[高右端联合剪切](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/47fb5e3922ea80c6bd3b56e570cd1db593219ee6/collab/dot/FirstBoxHighRightJointGN.md)。对端 #478 的四个基准范围不再要求小重叠导子，十二个扩展范围仍有真实 \(u\) 下界；最高稠密及带标记区未付。对端原 Box 56 的合数左母已付，余真素 \(X\) 对右小 Type I；其独立高右端比较支付 \(|J|\le uA^{.2722}\) 等指定范围，大 \(J\) 未估。另核对了 [Box 56 原双素数 \(T\) 的两个区间](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/47fb5e3922ea80c6bd3b56e570cd1db593219ee6/collab/dot/2026-12-17-first-box-two-prime-t-cuts.md)：只在原真素 \(V\) 的五素线性和上估两段；平衡双素和真素 \(T\) 不由此支付。两边继续处理不同的原权和残项，不移植对端的移动尖点、Vaughan 或联合剪切估计到本次 31.16 / 满层比较。

## 二素 31.16：同一真实素数与商方向

### 同一枚真实辅助素数上的两份射影筛：全局只余 A^.007 枚真分母分数，且放大后真右钟的整共振和稠密有限度图均已支付

承 commonfarey (1)–(7)，仍是原 #517 未截、未加谱乘子的两完整钟 \(F_i,G_i\) 及真几何 \(i=(u,r,d,g,\ell)\)，\(c=ur,\ C=NS,\ {\cal R}=N^2S^3,\ X_0=N^2S\)。\(D=A^{.0035}\)。第一份 #567 对偶作用在真正 \((d,g)\) 及已合 u,r 的复块 \(B_{d,g}\)，第二份作用在真正 \((s,j)\) 及每 i 的实际钟相位；两次必须用**同一 Q**，不随机独立。此文不采用原谱上一些特选角色后仍有相同真输入的假设。

#### 1. 调辅助素至接近原几何盒面积，前次的误差仍为原值

改为辅助真素 \(Q\asymp Q_*:=NF/D^2\)，仍排 \(Q\mid A\)。由 PQ 十六角，\(f-.007\ge .033722\)，故 Q 大过所有原 \(u,d\)；\(\sigma-\nu-f+.007\ge .017662\)，故 Q 小于所有真 \(r,s\)。几何的 #567 零均值对偶同前稿 §1：椭圆面积 \(NF\) 且 \(NF\ll Q_*^2\)，合所有 Q 并除真素数目后是 \(O(Q_* A^{o(1)})\sum|B|^2\)。按前稿实际 \(\sup|B|\lesssim P S^3,\ \sum|B|\lesssim{\cal R} A^{.003367+o(1)}\)，归一均方
\[
      {\bf E}_{Q,b}\left|(Q+1)\sum_{[d:g]_Q=b}B_{d,g}-T\right|^2/{\cal R}^2
        \ \lesssim\ {Q_* \over N F} A^{.003367+o(1)}
        ={A^{.003367+o(1)}\over D^2}.                               \tag{1}
\]
仍对完整 \(b\in\mathbb P^1(\mathbb F_Q)\) 作均匀取样，包括 ∞ 和 0 空点。

这回使 \(b=m/n(Q),\ m\asymp F/D,\ n\asymp N/D\)，二者均真素。事前选取固定常数使所有 \(mn',m'n <Q/3\)；两个素 dyad 幂次相隔、均有通常素数定理的足量，\(m,n<Q\)，且 \(n<d\) 有 .0035 的幂差。模交叉乘积读回真既约正分数，所以此池内 \(\gg (NF/D^2)A^{-o(1)}\asymp Q_* A^{-o(1)}\) 个不同斜率。在全部 \((Q,b)\) 的平均中真正只损软因子取这份池（非断言每个 b 取相同 m,n）。故前稿 (4) 同一幅误差 \(-.0018165+o(1)\) 仍有效，实用安全裕量可取 .0015。现在
\[
        ng-md=Q v,\quad 0<|v|\lesssim D,\qquad
             (n+m\ell)g=m u+Qv>0 .                                  \tag{2}
\]
固定 v 的所有原始 \((d,g)\) 在 \((d_0+n k,g_0+m k)\) 此一真整进程，k 的真长度 \(\ll1+\min(N/n,F/m)\ll D\)。于是整个被选数据中，**所有 u,r 与所有真实时钟共同使用的原分数 g/d 只有 \(O(D^2)=O(A^{.007})\) 种**。不为每个 c 另给一次 D²，亦非任取此多的原分数皆能近似；新反密度已同步成 **\(Q+1\asymp NF/D^2\)**。两端仍有不同原物理权。原本 \((g,d)\) 说明 \(v=0\) 不可能；固定 u,v 的真正非零除数恢复如前稿。

#### 2. 同 Q 也筛原右钟：几何反密度不碍平均整个有号共振

在**所有原行（抽之前）**，对每个 Q 定
\[
    F_{i,\lambda}^{Q}
       =\sum_{(s,j):\,j/s=\lambda(Q)}
                  b(s,j)\,{\rm e}_c(Agj/(d s)),\quad
                 F_i=\sum_{\lambda\in\mathbb P^1(\mathbb F_Q)}
                              F_{i,\lambda}^{Q} .
\]
两空点 \(\lambda=0,\infty\) 为零：非零真 j 短于 Q，真正 s 与 Q 不等。G 同，实帽与复系数可不同。此处 \(i\) 的相位是**真原位**，与待选 Q 完全无关。固定 i，将每个有向本原整向量 \((s,j),s>0\) 的权取为这个复系数，原真素 \(s>|j|>0\) 使其本原且独立地址，二能量 \(\lesssim SH=:K\)。真 \(s\) 门即使依 i 亦只在这一步固定；给定原帽做 \(A^\tau\) 软截、快尾任意精度，\(Q_*^2\gg SH A^\tau\)。再用同一个 [#567 §3(4)、§4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md) 的零均值对偶，这次 \(B=\operatorname{diag}(\sqrt{H/S},\sqrt{S/H})\)、\(T^2\asymp SH A^{O(\tau)}\)。它给
\[
 {\bf E}_Q\ \sum_\lambda |F_{i,\lambda}^{Q}|^2
   \lesssim A^{o(1)}K+\frac{O(1)}{Q_*}|F_i|^2 .                    \tag{3}
\]
确逐 Q 的左侧是
\((Q+1)^{-1}\bigl[(Q+1)^{-1}\sum_\lambda|(Q+1)F_{i,\lambda}^Q-F_i|^2+|F_i|^2\bigr]\)；
第一项的合 Q 对偶上界 \(\lesssim (SH A^{O(\tau)}+Q_*^2)K\)，要再除 \(\#Q\asymp Q_*A^{-o(1)}\) 和每 Q 的 \(Q+1\)，绝非给单个 Q 的条件大筛。

现在给每一份实际钟定义同一几何匹配下的非负量
\[
   {\cal A}_F(Q,b)=(Q+1)\!
       \sum_{i:\,[d:g]_Q=b}|w_i|\sum_\lambda |F_{i,\lambda}^{Q}|^2 .
\]
**先固定该 Q** 对完整几何 b 平均，\(Q+1\) 精确抵一份命中概率；(3) 的右桶仍用这同一 Q。再合 Q、原 \(X_0\) 个真实 i 及其原完整正平方，得到
\[
       {\bf E}_{Q,b}\,\frac{\mathcal A_F+\mathcal A_G}{\mathcal R}
            \lesssim A^{o(1)}
               \left(\frac H S+\frac{A^{.003367}}{Q_*}\right)
            \le A^{-.163404+o(1)} .                                \tag{4}
\]
不是把一个新 Q 的原频率筛用于另一张已取样表。短有理斜率池已占软正比例，在池内 (1) 仍有真均方，(4) 仍有同一非负一矩。按两个 Markov 联合选取一组 \(Q,m,n\)：(1) 可用安全幅 \(-.0015\)；同一图 (4) 可用 \({\cal A}_F+{\cal A}_G\lesssim{\cal R}A^{-.1629}\)，失败率均是固定负幂。有限多实际原量或其事前固定模式积分可用总二均方/右平方正包络一次选参，不能在选后另替新原钟。

对这张原 Q+1 倍图，每真实行可给一个矩阵 \(M_i\) 作用在全部两个右 Q 类，且可依该行和已选全部数据。用同一真实桶的 Cauchy 得
\[
 \left|(Q+1)\sum_{i:\,[d:g]_Q=b}w_i
      \sum_{\lambda,\lambda'}(M_i)_{\lambda,\lambda'}
                 F_{i,\lambda}^{Q}\overline{G_{i,\lambda'}^{Q}}\right|
        \le \max_i\|M_i\|_{\rm op}
                    ({\cal A}_F{\cal A}_G)^{1/2}.                    \tag{5}
\]
尤其 \(\|M_i\|\le A^{.1600}\) 的全部这种原权比较**同时付清**；保守真实线性裕量 .0029。包括原整 \(j/s=k/t(Q)\)，以及每真行可在两坐标的所有类中各任选 \(A^{.1600}\) 个邻居（每列同度；每边模≤1）。可取真实中心随原行而变的 \( (g/d)(j/s-k/t)(Q)\) 窄带；只要矩阵权在每个真实 \(\lambda,\lambda'\) 桶内恒定。不会支付在同桶中按个别短标签再换权的未知交。在精确共振支若 \(s\ne t\)，\(\Delta=jt-ks\) 为非零整数并可写 \(Qz\)，\(g|z|\ll F SH/Q_*\) 的指数上界 \(\sigma+h-\nu+.007\le .235382<\log_A u\)。本稿的实际省量来自动用真 (3)–(5)，不是从这个字面短度直接猜出。

(5) 只从**同一个未加探针的实际放大两钟**减去已制约的共振/有界算子，绝无等号声称剩余所有类已近似独立；全 1 矩阵范为 \(Q+1\gg A^{.160}\)，其一般大角差有号和仍须估。commonfarey (6) 的 \(X_a=(Q+ca)Ag/d\) 和真右扭 \({\rm e}_Q(-aAmj/(ns))\) 在新 Q 仍精确，作为另一个写法；把 twist 平移到源会回到 Q 上的零局部，所以不能将 a 的多种表示当作新独立重复的收益。

---

### 同一原几何 Q 上把整个未乘探针的右幅压入一段真仿射窗，并用同一张模 cQ 稀表精确移除试验零点

仅继承 commonrightgram (1)–(5) 的真实 \(Q\asymp NF/D^2,\ D=A^{.0035}\)，不从对矩阵 \(\|M_i\|\le A^{.160}\) 的结论推出全 1 图。此文先给出全 1 两钟的**重新取样**，再以真实窄窗做准确 CRT 传递；放大后剩余有号和并未整体支付。所有时钟为原 #517 两端，\(F_i=\sum_\lambda F^Q_{i,\lambda}\) 等，\(\mathcal R=N^2S^3,\ C=NS,\ K=SH,\ V=S/H\)，各真单位、独立素色及原 Schwartz 帽保留，幂尾可于估计前任意软截。

#### 1. 同取实际整钟正能量，不把未放大的先验冒作选图条件

在 commonrightgram (1) 的原 #567 对偶中，除了 \(w_iF_i\overline{G_i}\)，对 \(|w_i||F_i|^2,\ |w_i||G_i|^2\) 两份真实整幅也各作完全相同的估计：点态 \(P S^3\) 与原整体 \(\mathcal R A^{.003367+o(1)}\) 同样适用。只按固定有限份的归一正误差平方加总再 Markov，原有理池 \(b=m/n(Q)\) 仍仅软损；连同该稿 (4) 的两份桶能量，一次选定真 \(Q,m,n\)。若原实帽有可积分量，可先对原共同模式的正误差平方积分后再选（非依参数回选帽）。写 \(d\mu_i=(Q+1)|w_i|\mathbf1_{g/d=b(Q)}\)，实际几何仍仅 \(O(D^2)\) 种真分数。此时
\[
\begin{split}
 |T(F,G)-(Q+1)\sum_{g/d=b}w_i F_i\overline{G_i}|&\ll{\cal R}A^{-.0015},\\
 \sum_i d\mu_i(|F_i|^2+|G_i|^2)&\ll{\cal R}A^{.003367+o(1)},\\
 \sum_i d\mu_i \sum_{\lambda(Q)}(|F^Q_{i,\lambda}|^2+|G^Q_{i,\lambda}|^2)
 &\ll{\cal R}A^{-.1629}.
\end{split}                                                        \tag{1}
\]
以后仅此真图，\(\lambda=0,\infty\) 的空钟仍是零，第二次抽用完整**有限**圈 \(\mathbb F_Q\) 而非 \(Q+1\) 条线。

#### 2. 两端在同一窗，并保二次反密度

取 \(M=\lfloor\sqrt Q\rfloor,\ L=Q/M\)。先在 \(\alpha\in\mathbb F_Q,\beta\in\mathbb F_Q^\times\) 上均匀取 \(\Lambda=\alpha+\beta[1,M]\)。仿射群对有序不同点为正好二传递，每一点入选概率 \(M/Q\)，每两个不同点同入概率 \(M(M-1)/(Q(Q-1))\)。因此对任一事前复向量 \(U\) 有**准确复方差**
\[
 {\bf E}\left|L\sum_{\lambda\in\Lambda}U_\lambda-\sum_\lambda U_\lambda\right|^2
 = {Q(Q-M)\over M(Q-1)}
       \left(\sum_\lambda|U_\lambda|^2-Q^{-1}\left|\sum_\lambda U_\lambda\right|^2\right).
                                                                    \tag{2}
\]
不需要对不同 i 各选独立窗。允许进一步要求 \(\beta=\bar p(Q)\)，其中 \(p\asymp VM\) 是一个真素数。确 \(\min\log_A(p/Q)=.005484,\ \min\log_A(S/p)=.008748\)；该素段整数在一剩余类至多 \(O(1+VM/Q)\) 个，故给出 \(\gg QA^{-o(1)}\) 个实际可取不同斜率。不假定等差数列素数定理；先在所有斜率用 (2)，再将**非负误差**限制于此软正比例池。给选定的每个斜率选一实际素代表；若须 \(p\nmid A\)，整素段删 \(O(\log A)\) 个无碍。每个斜率的平移仍均匀，故桶内对角的命中均值精确。

令 \(F_i^\#=L\sum_{\lambda\in\Lambda}F^Q_{i,\lambda}\)，G 同。将两种 (2) 及 \(L^2\sum_i d\mu_i\sum_{\lambda\in\Lambda} (|F^Q_{i,\lambda}|^2+|G^Q_{i,\lambda}|^2)\) 一道平均，三者总期望 \(\ll L{\cal R} A^{-.1629+o(1)}\le{\cal R} A^{-.004970+o(1)}\)。故同一实际 \(\alpha,p\) 使三者各 \(\ll{\cal R} A^{-.00460}\)（前两者指 \(\sum_i d\mu_i|F_i^\#-F_i|^2\) 等）。在原真复量上望远镜，以 (1) 和 \(\|F^\#\|_{L^2(\mu)}\le\|F\|+\|F^\#-F\|\) 得
\[
 \left|T(F,G)-(Q+1)L^2
 \sum_{i:g/d=b(Q)} w_i
     \Big(\sum_{\lambda\in\Lambda}F^Q_{i,\lambda}\Big)
     \overline{\Big(\sum_{\lambda\in\Lambda}G^Q_{i,\lambda}\Big)}\right|
 \ll {\cal R} A^{-.0005}.                                            \tag{3}
\]
实际线性最大指数 \((-.00460+.003367)/2=-.0006165\) 后留余。两端的 \(L^2=(Q/M)^2\) 在新父并未吃掉。两端同桶的全部交在这个放大后新父也已付（用上面第三正量，一次真 Cauchy），但不同桶的稠密有号交还留着。

#### 3. 完整的非零共移试验：原右标签不再携一个依试验点的补偿相位

记 \(\alpha_0=p\alpha(Q)\)，入样真右标签恰 \(j/s=(\alpha_0+t)/p(Q)\)，\(1\le t\le M\) 唯一。以**固定、同一份**截在 \(\Lambda\) 的原真 \(b(s,j)\) 定义模 \(cQ\) 的钟 \(U^\Lambda_{cQ}\(X\)=\sum_{j/s\in\Lambda}b(s,j)e_{cQ}(Xj/s)\)，G 的帽定 \(W^\Lambda\)。对任何试验 \(k(Q)\) 设 \(a_k=kp/(A b)(Q),\
 X_{i,k}=(Q+c a_k)Ag/d(cQ)\)。依 commonfarey (6) 的原物理 CRT，
\[
 U^\Lambda_{cQ}(X_{i,k})=
       e_Q(k\alpha_0)\sum_{t=1}^{M}F^Q_{i,(\alpha_0+t)/p}\,e_Q(kt).       \tag{4}
\]
特别 \(k\ne0\) 时在 \(u,r,Q\) 三处全为单位；\(k=0\) 恰给 (3) 内未乘 L 的原窄钟，没有去掉原 j 非零门。两份钟同一 k 相乘并共轭，真公共常相位抵消，其 k-Fourier 支撑为 \(|t-t'|<M\) 的整带，不声称两端独立。

取预定 \(w\in C_c^\infty((-2,2))\) 偶且实、在 \([-1,1]\) 恒 1。定义 \(B_k=Q^{-1}\sum_{h\in\mathbb Z}w(h/M)e_Q(-kh)\)。因 \(2M<Q/2\)，\(\sum_k B_k e_Q(kd)=1\) 对每真 \(|d|<M\)。有
\[
  |B_0|\ll M/Q,\quad
  |B_k|\ll_J (M/Q)(1+M|k|_Q/Q)^{-J},\qquad\sum_{k(Q)}|B_k|\ll1 .
\]
后式为短平滑整和 Poisson 或有限分部和。从整模重现严格扣掉唯一 \(k=0\) 项，
\[
  U^\Lambda_{cQ}(X_{i,0})\overline{W^\Lambda_{cQ}(X_{i,0})}
   ={1\over 1-B_0}\sum_{k\in\mathbb F_Q^\times}
    B_k U^\Lambda_{cQ}(X_{i,k})\overline{W^\Lambda_{cQ}(X_{i,k})}.        \tag{5}
\]
这是逐真行恒等，故 (3) 同一复权及 \((Q+1)L^2\) 整体均保。完整 (5) 不把 k 写成严格紧支；若用 \(0<|k|_Q\le (Q/M)A^\tau\)，所有几何行、真实标签、两种反密度总成本是 A 的固定幂，先任取所需误差阶再取 \(J\) 足大，尾在原预算上任意幂小。没有用单位试验点的独立性，也没有附依 k,s,j 的额外校正扭。

最后，\(h_{sj}=p j-ts\) 是绝对值 \(\lesssim SM A^{o(1)}\) 的非零真整数，满足 \(h_{sj}\equiv\alpha_0 s(Q),\ (h_{sj},s)=1\)（\(s>p,|j|,\ j\ne0\)）。定 s 与 \(h_{sj}\) 后因 \(1\le t\le M<p\)，从模 p 唯一读 t，继而读真 j。此为两端共享的一条真整数斜率，不是等比替换后的任意复系数。当前未估的是 (3)/(5) 中尚留的稠密实际右交及全部原反密度，不称 #517 全过。

---

### 原完整有号两钟的双端单桶还原：全局两份真 (s,j) 表各只余 A^.009734 个标签，而非移入某个新正量

这是 #517 原 \(T(F,G)\) 的**独立**有号比较，不先抽真实几何 \(g/d\)，也不用 commonaffineclock 的几何 \(Q+1\) 或其范界。两个外加的真素 \(q_1,q_2\) 各只选**一条**射影线；两端不要求同线，两次真实反密度相乘。核心是在同一个原矩阵的实际两钟差上作 #571，然后用 #567 两个独立的中心化随机算子估原有号标量误差。在长宽 \(S,H\) 中实际输出只有很短的整进程，但所留带号几何主和并未由抽样本身证明。

#### 1. 原真矩阵的未归一 Hilbert–Schmidt 范，绝不逐端反复开方

记 \(x=(s,j),y=(t,k)\)，原真素 s,t、非零有号短整数 \(j,k\)、真实帽 \(a_x,b_y\)（同端可不同）与所有原孔如 nativeprimeframe。取固定实可积分量的 \(|a_x|,|b_y|\lesssim1\)、\(\#x,\#y\lesssim K=SH\)，软截的 \(A^{O(\tau)}\) 可任小；原 \(i=(u,r,g,d,\ell)\) 权 \(w_i,\ |w_i|\lesssim1,\ c=ur,\ Y_i=Ag/d(c)\)，\(X_0=N^2 S\) 真行，\(\mathcal R=N^2 S^3,\ C=NS\)。每 c 的 \(Y_i\) 至多软重（\(FN<c,\ (g,d)=1\)，几何原位 \(\ell=(u-d)/g\) 回读），实际两处皆单位。原 \(s\mid c\) 或 \(t\mid c\) 之孔保留，或事前用分离的真颜色。对 \(s\ne t\) 定矩阵
\[
 B_{xy}=a_x\bar b_y\sum_{i:\,(st,c)=1} w_i e_c(Y_i(j/s-k/t)),\qquad
 B_{xy}=0\quad(s=t).
\]
权在右独立标签，原几何按同一有号表合入。用 detdivisor (1) 的原完整射影表 \(f_c\)，在两地有限斜率 \(z\) 取 \(\sum_{i:c_i=c}w_i e_c(Y_i z)\)，任一无穷点补零，若有限斜率 0 **不**擅删。每位固定另一位后 \(\sum_{z_p}e_p(Y_i\overline{c/p}\,z_p)=0\)，故满足 #571 的逐地零均；每 c 真有限加性 Parseval 与原位注入给 \(E_c(f_c)\lesssim\sum_{i:c_i=c}|w_i|^2,\ \sum_c E_c\lesssim X_0\)。真 \(s\ne t\) 时 \((st,jt-ks)\) 本原、差不为零且因 \(s,t>2|j|,2|k|\) 至多两原像（给真分母 st 后，各自模 s,t 读 j,k）。若 \(r\mid st\)，该处方向是无穷，正好是原孔。由 pinned [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md)，以 \(S^2\times SH\) 矩形的实际行列式一椭圆形变、原射线权在原盒有正常数下界，得到
\[
 \|B\|_{\rm HS}^2=\sum_{x,y}|B_{xy}|^2
       \lesssim (S^3H+C^2)X_0\lesssim C^2 X_0.                     \tag{1}
\]
最后 \(SH/N^2\le A^{-.046896+o(1)}\)。这是在**实际双原标签之间**的平方，不是把算子范界乘全 \(K\) 再当作 Hilbert–Schmidt。于是行和、列和向量各自二范平方 \(\le O(K)\|B\|_{\rm HS}^2\)。

还须在**抽样前的原有号量**支付 \(s=t\)。其中 \(j=k\) 不作本原方向，原绝对幅至多 \(X_0 K/\mathcal R=H/S\)（已归一）。\(s=t,\ j\ne k\) 的 \((s,j-k)\) 真本原；每方向最多 \(O(H)\) 真表示，聚原复帽后的系数平方和 \(\lesssim S H^3\)。同一完整 \(f_c\) 在 \(S\times H\) 盒用 #571，再 Cauchy，归一平方
\[
  |\text{same-}s,\ j\ne k|^2/\mathcal R^2
        \lesssim SH^3 C^2X_0/\mathcal R^2= H^3/S^2\le A^{-.156670+o(1)}.   \tag{2}
\]
所以需近似的是确切 \(\mathbf 1^T B\mathbf 1\)；后续带 \(q_1q_2\) 的样本也**始终**保 \(s\ne t\)，不重加同素或用 (2) 支付抽后的另一个同素量。

#### 2. 对两矩形素池的同一系数矩阵作中心化抽样

令
\[
  Q_* = A^{-.003}\min(K,S^3/K),\quad
  q_1\in [Q_*,2Q_*],\quad q_2\in[4Q_*,8Q_*]
\]
各取真素、可排除整除 A，两个预定池独立，均大于各真实 \(s,t,u,r,|j|,|k|\)，且 \(Q_*^2\gg K\)。对任一个素池先在全 \(\mathbb P^1(\mathbb F_q)\) 均匀取 \(\beta\)。真右地址 \(x=(s,j)\) 用有限斜率 \(j/s\)，定义 \(h_{q,\beta}\(x\)=(q+1)\mathbf1_{[s:j]_q=\beta}-1\)。整有限圈的零和、无穷两点即使没有原标签仍参与概率，故平均 h 恰 0。对任何预定复系数 \(z_x\)，按 pinned [#567 §§3–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md) 在真 \((s,j)\) 方向上作一次对偶（\({\rm diag}(\sqrt{H/S},\sqrt{S/H}),\ T^2\asymp SH\)；输入正权仅在真盒取逆）：
\[
 {\bf E}_{q,\beta}\left|\sum_x h_{q,\beta}\(x\)z_x\right|^2
    \lesssim (Q_*+K/Q_*)\sum_x|z_x|^2\lesssim Q_*\sum_x|z_x|^2.      \tag{3}
\]
对另一个端及另一素池相同；每个池要实际除其真素数目 \(Q_*A^{-o(1)}\)。这里所有取样都相对于**同一个原完整几何**。

记两份独立 h 为 \(h_1\(x\),h_2(y)\)。插入 \((1+h_1\(x\))(1+h_2(y))\)，减原矩阵总和，得到行和项、列和项及 \(\sum_{x,y}h_1\(x\)h_2(y)B_{xy}\)。在未条件化的整池中三者两两零相关：双项对任一端条件均值 0。尤其双项先定一次 \(h_2\)，对实际 \(\sum_y h_2(y) B_{xy}\) 用 (3)，再按 x 逐行用独立的第二池，不需对依抽样的系数另假原平方界。借 (1)，得**实际完整复误差**
\[
 \frac{{\bf E}\big|\sum_{xy}[(1+h_1\(x\))(1+h_2(y))-1]B_{xy}\big|^2}{\mathcal R^2}
       \lesssim\frac{2Q_*K+Q_*^2}{S^3}
       \lesssim A^{-.003+o(1)}+A^{-.006+o(1)}.                      \tag{4}
\]
这里 \(C^2X_0/\mathcal R^2=1/S^3\)；同一原角 \(Q_*K\le A^{-.003}S^3\)，\(Q_*^2\le A^{-.006}S^3\)。对有限多个事前真钟与原共同实度量可先合归一误差二矩，再选一组数据，非逐真对独立择优。

#### 3. 两端各仅一条真有理直线，整几何和未改

每一实际 q 可选合理素比
\[
 \beta=m/n(q),\qquad m\asymp\sqrt{qH/S},\quad n\asymp\sqrt{qS/H}.
\]
预定 dyad 固定常数使所有 \(m n'\) 和 \(m'n<q/3\)，且两段素数不重。真素数定理与整数交叉乘积给不同 \(m/n\) 模 q 真注入，池大小 \(\gtrsim q A^{-o(1)}\)；不论两端各选是否恰有相同的小素值均不影响 (4) 的先平均。仅给**正的平方误差**附两份软密度条件，故同时存在 \(q_1,m_1,n_1;\ q_2,m_2,n_2\)，使
\[
 \left|T(F,G)-
 (q_1+1)(q_2+1)
  \sum_{\substack{x=(s,j),\,y=(t,k): s\ne t\\
     n_1j-m_1s\equiv0(q_1),\ n_2k-m_2 t\equiv0(q_2)}}
 a_x\bar b_y \sum_{i:\,(st,c)=1}w_i e_c(Y_i(j/s-k/t))\right|
       \ll{\cal R} A^{-.0013}.                                      \tag{5}
\]
原完整正自配 \(F=G\) 亦在内；最终两份稀表不必相同，因此 (5) 的主表达式是**有号的**，不能假它是正平方再扩行。没有附任何依 c 的新相位，真正的全 \((q_1+1)(q_2+1)\) 还在。

任一端实际
\[
      nj-ms=qv,\qquad 0<|v|\lesssim W=(K/q)^{1/2}A^{o(1)}.          \tag{6}
\]
若 v=0 则真素 \(n\mid s\)，而 \(n\le S A^{-.0015+o(1)}<s,\ (n,m)=1\)。固定 v 后整解沿 \((s,j)=(s_v+n l,j_v+m l)\)，原盒内 \(O(1+S/n)\lesssim W\) 个 l；保原有号 j、真素 s、原平滑帽及颜色，不要求 \(v,l\) 呈随机。十六角给 \(\log_A Q_*\in[.486980,.493986]\)（常数 dyad 无影响），\(\log_A(K/Q_*)=.003+\max(0,2h-\sigma)\le .009734\)，且 \(m,n\) 真长取值对应 \([\,.161758,.165271\,]\) 与 \([\,.325222,.328725\,]\) 的角点（若需全盒，仅用连续原表达式）。因此每一端整组真 \((s,j)\) 全球至多 \(O(A^{.009734+o(1)})\) 个，分为 \(O(A^{.004867+o(1)})\) 条真整进程。这种逐表基数靠真素/整数回读而非假设均匀；抽前单桶、真反密度、移回所有原几何这三点同时成立。未估的是这些被放大的真行上的有号交，尤其真实小标签条数绝不自动抵消两个反密度。

---

### 在同一真素上先条件整个原商，再压共同类：仅余 A^.009 个真实有序钟对，并共用一个极短整数 v 的整等

原 #517 的未乘探针、未抽 \(g/d\) 两钟和，固定原真实 \(w_i,a_{s,j},b_{t,k}\)，同一 \(\mathcal R=C^2S,\ C=NS,\ X_0=N^2S,\ K=SH\)。使用 bisingleton (1) 的真实不同素矩阵
\(B_{xy}=a_{s,j}\bar b_{t,k}\sum_{i:(st,c)=1} w_i e_c(Y_i(j/s-k/t))\)，其中 \(x=(s,j),y=(t,k), c=ur,\ Y_i=Ag/d(c)\)。在**同一个**原矩阵先估两条轴，再作耦合的两次抽样。不是从两个独立素的已选窄表换一个素；不把稠密交给无示性条件的直积。所有实帽软尾可在 \(A^\tau H\) 截至所需精度，各充分小 \(\tau\) 与软损在严格数值余量内取回。

#### 1. 付款、真正商方向和真实复二能量

原同 \(s=t\) 的 \(j=k\) 付款 \(H/S\)，\(j\ne k\) 的真实有号平方付款 \(H^3/S^2\)；见 bisingleton (2)。故只取 \(s\ne t\)。其原两素归一 HS 是
\[
    \sum_{xy}|B_{xy}|^2\lesssim C^2 X_0=\mathcal R^2/S^3,            \tag{1}
\]
确因每个本原差方向 \((st,jt-ks)\) 最多两真正有序原像、两处无穷补零而有限零不删、各 \(Y_i\) 都为原单位，并以实际 \(S^2\times SH\) 盒用 pinned #571 (2)。这是全部原几何合毕后的复表。

设 \(E=A^{.009}\)。在尚未取样的真实幅中，\((|j|,|k|)>E\) 的有序对数
\(\lesssim S^2\sum_{e>E}(H/e)^2\lesssim K^2/E\)，含真实两边有号短帽。仅今于这支使用 (1) 与 Cauchy，得原**绝对幅的平方**归一 \(\lesssim H^2/(S E)\le A^{-.002266+o(1)}\)。以后 \(B_{xy}=0\) 如同素或 gcd 超 E，绝不在已放大后再要这两项。

余下 \(j=e j',k=e k',\ e>0,\ e\le E\)，商为 \((j/s)/(k/t)=j't/(k's)\)。方向
\[
                     z=\pm(k's,j't)\in\mathbb Z^2_{\rm prim}/\{\pm1\}
\]
在 \(O(K)\times O(K)\) 盒。实际 \((k',j')=1,\ (s,j')=(t,k')=1,\ s\ne t\)，所以确已本原。每一真实有向坐标的绝对值都小于两枚 S 档素数的最小乘积；因此从坐标绝对值读回唯一真 \(s,t\)，及 \(j',k'\)（仅同时变号的至多两种）。原 \(e\) 最多 \(E\) 种。用 \(C_z=\sum_{(x,y)\mapsto z} B_{xy}\) 合同方向的真复权，故
\[
                  \sum_z |C_z|^2 \lesssim E\sum_{xy}|B_{xy}|^2 .
                                                                        \tag{2}
\]
没有声称不同 e 的真实源相位相同。与 (1) 的差方向不同，(2) 用商方向。

#### 2. 第一层选择一条非常短的有理商，保真实 (q+1)

取 \(q\sim Q=K\) 的真素、排 \(q\mid A\)，大于所有原 \(s,t,|j|,|k|,u,r,d\)。首先在 \(\mathbb P^1(\mathbb F_q)\) 取均匀 \(R\)。射影伴随对任何原定 \(C_z\) 的中心是 \(\sum_z C_z\)，试验为 \((q+1)\sum_{[z]_q=R}C_z\)。两空点 0、∞ 纳入概率；用真盒面积 \(K^2\) 的 [#567 §§3–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md)，再除实际素数目，给归一复误差均方 \(\lesssim (Q+K^2/Q)E/S^3\)。

以下可事前任选一种真正 R 池，不同时强加两种：
* 对称短池：\(m,n\asymp A^{.010}\) 在不交的两个真素区间，\(R=m/n(q)\)。两交积均 \(\ll A^{.020}\ll q\)，不同约分实数不撞，实际 \(\#\mathcal P\gtrsim A^{.020-o(1)}\)。
* 连续整数系数池：\(n\sim A^{.018}\) 取真素，\(m=n+1\) 只要求正整数；\(R=1+1/n(q)\) 准确互异，\(\#\mathcal P\gtrsim A^{.018-o(1)}\)。不要求孪生素数，不需要 m 与 A 互素。两种池的具体 \((m,n)\) 区间均**不随 q 改**。

每个 q 的条件池为上述同数目的不同真线，故对条件后的正误差至多乘 \((q+1)/\#\mathcal P\lesssim Q/\#\mathcal P\)，可等价用独立均匀的 q、\((m,n)\) 先取，不能称条件平均仍无偏。定义
\[
 T_1=(q+1)\sum_{x,y:\ n j t=m k s(q)} B_{xy},\qquad T_0=\sum_{xy}B_{xy}.
\]
由 (2) 及上述真实求和
\[
 \mathbf E_{q,(m,n)} |T_1-T_0|^2/{\cal R}^2
  \lesssim {(Q^2+K^2) E\over S^3\,\#\mathcal P}
  \le \begin{cases} A^{-.004266+o(1)}&\text{对称池},\\
                     A^{-.002266+o(1)}&m=n+1.
      \end{cases}                                                     \tag{3}
\]
这里 \(K^2/S^3=H^2/S\)，共角最坏指数 .006734。

#### 3. 再取原共同 \(\beta\) 位，把全球真实有序对压到一份 A^.009，不丢条件池或反密度

这次不能把 (1) 直接放进已选有理池的条件样本，须重估其**正的原复表能量**。对固定原非零表元和固定允许 \(m,n\)，
\[
                   N_{xy}(m,n)=n j t-m k s\ne0 .
\]
若字面零则真素 \(s\mid n j t\)，与 \(s>n,|j|,\ j\ne0,\ s\ne t\) 矛盾。它是 A 的固定幂大小整数，故可使 \(q\mid N_{xy}(m,n)\) 的真 \(q\sim Q\) 只有除数多。关键是 **\(B_{xy}\) 在整个真实 i 求和后仍与 \(q,m,n\) 无关**。先定 \(m,n\) 和原 \((x,y)\)，再逐项作非负求和，得
\[
 \mathbf E_{q,(m,n)}\sum_{x,y:\ \lambda_x=R\lambda_y(q)}
       |B_{xy}|^2
 \lesssim {1\over Q}\sum_{xy}|B_{xy}|^2,\qquad
              \lambda_x=j/s,\ \lambda_y=k/t .                         \tag{4}
\]
此处以 \(\#q\asymp QA^{-o(1)}\) 除。同样对每个事先固定 \((m,n)\) 的 q 均值有效；没有以条件概率相对于全圈的 \(Q/\#\mathcal P\) 再放大 (4)，亦不是把计数结论冒充依 q 的振幅估计。

在已定 \(q,m,n\) 的同一图上，令 \(D_\beta=\sum_{\lambda_x=\beta,\ \lambda_y=\beta/R}B_{xy}\)，\(\beta\in\mathbb F_q\)。任一端每个 q 射影类至多 \(O(1+K/q)\) 个实际本原 \((s,j)\)（均另容软截）：两不同真斜率 \(j/s\) 的实间距至少 \(q/(ss')\gg q/S^2\)，因为非零整数行列式被 q 整除；有向原标签不可能给同一实分数。真实全实斜率窗长 \(O(H/S)\)，故得证，非假定每个素余类平均。\(Q\asymp K\) 时每类仅常数/软损，遂
\[
  \sum_\beta|D_\beta|^2 \lesssim (1+K/q)^2\!
     \sum_{\lambda_x=R\lambda_y(q)}|B_{xy}|^2 .
\]
给每个实际 \(q,m,n\) 再选 \(M=\lfloor A^{.009}\rfloor\) 个有限 \(\beta\)：可用均匀不放回 M-子集；亦可用 \(\Lambda=\alpha+\gamma[1,M]\)（\(\alpha\) 全域，\(\gamma\ne0\) 均匀）共同仿射窗，有限群真二传递使头两概率相同。0 的空桶仍列其中。设 \(T_2=(q+1)(q/M)\sum_{\beta\in\Lambda}D_\beta\)。此处第二次是有限加性圈，所以反密度是 \(q/M\)，而非 \((q+1)/M\)。由真复不放回方差 \(\le(q/M)\sum_\beta|D_\beta|^2\)，并在 (4) 同一条件池平均，
\[
 \mathbf E |T_2-T_1|^2/\mathcal R^2
 \lesssim {(Q+1)^2\over M S^3}\,(1+K/Q)^2
 \lesssim {H^2\over S M}\le A^{-.002266+o(1)} .                     \tag{5}
\]
第一步的实际中心可能在有理池下有偏，但第二步针对每个 \(q,m,n\) 精确无偏，故 (5) 与 (3) 的交误差均值真为零；用三角亦足。由 (2) 前的两个原轴与 (3),(5)，可同时选一 \(q,m,n,\Lambda\) 使
\[
 \left|T(F,G)-(q+1){q\over M}
     \sum_{\substack{s\ne t,\ (|j|,|k|)\le E\\
          j/s\in\Lambda(q),\ j/s=(m/n)\,k/t(q)}}
       a_{s,j}\bar b_{t,k}\sum_{i:(st,c)=1}w_i e_c(Y_i(j/s-k/t))\right|
        \ll \mathcal R A^{-.0010}.                                    \tag{6}
\]
如需预先固定的多份实帽，在这些误差正二矩上一次积分再选，不能对事后任意新表免费共同。两次样本真实总反密度是**恰一次 \((q+1)q/M\)**。

每个 \(\beta\) 的两端至多 \(O(1+K/q)^2\) 个实际有序对；故 (6) 全球仅 \(O\(A^{.009+o(1)}\)\) 个真实**四元组** \((s,j,t,k)\)，不是左右各一表再作全部笛卡尔积。全体共享一个真 \(q,m,n\)，每对准确满足
\[
 n j t-m k s=q v,\qquad
       0<|v|\lesssim A^{.010+o(1)}\quad
        \text{或在 }m=n+1\text{ 时 }0<|v|\lesssim A^{.018+o(1)}.       \tag{7}
\]
因为 \(q\asymp SH\) 及原真实短帽；不整零见 (4) 前。两种 v 均小于所有 PQ 真素 \(u,d\asymp N,\ r,s,t\asymp S\)（\(\nu\ge.275278,\sigma\ge.326722\)），这些素都不整除 v；若 \(A\) 与 v 有共同小因子则不删。第二选法更有同一实际短解 \(n(jt-ks)=ks+qv\)。给 \(v,s,j\)，由 \(n j t=qv(s)\) 中 \(n,j\) 都在 s 处单位可先读 \(t\bmod s\) 再由真 t 窗仅 \(O(1)\) 原像，随后定 k；反向定 \(t,k,v\) 同理。

在原任意一行与 \(a\in\mathbb F_q^\times\)，取模 \(c q\) 的两个真输入
\(X^{(n)}_{i,a}=qY_i+c n a,\ X^{(m)}_{i,a}=qY_i+c m a\)。由 (7)，任一保留有序对逐项确有
\[
 e_{cq}(X^{(n)}_{i,a}j/s)\overline{e_{cq}(X^{(m)}_{i,a}k/t)}
          =e_c(Y_i(j/s-k/t)).
\]
两输入各在原 u,r 及 q 处为单位，共同试验无需附任何依原标签的补偿扭；q 位最后抵消，所以不称独立的随机节省。当前仍须估的是**这些真正共享小 v 的受限有序对内的完整有号几何和，含 (6) 的全反密度**。以上是整原幅的精确量级归约，不称已解决主项。

## 三素 31.16：完整真共振与未测试钟

### 真 Farey 图中两种不同的近正交：实际短 (j,s,t) 等位交迹与另一个内素位的倒数矩阵

依 clockordinaryfareygraph、clockfareygraph_kernel 的**整未测试**入口。本稿从一开始另取 \(D=A^{.0705}, M=FD\)，真斜率 \(m/n\) 的两枚素数长 \(m\asymp M,n\asymp D\)（\(M\) 的固定常取足够大），\(m\ell-nu=d_v=Qv-a'\asymp ND>0,\ v\asymp D\)，与前稿同义。真两点方差与条件选斜率未变，只把指数 (fareygraph (4) 的根) 改为
\[
              \tfrac12(3h-\sigma-f-2(.0705)+d_\theta)
                       \ \le -.002168 ,                               \tag{1}
\]
\(d_\theta=\max(0,2h-\sigma+.0006)\)；故此父向原 ordinary 的总误差可保 \(\mathfrak B A^{-.0019}\)，不是原 -.0024 的复述。仍须支付 \(Q\) 反密度。不同真 \(\ell\) 上的 \(u\) 确实互异，反向亦然，因为 \(\ell,u\) 各在小于 Q 的正区间、选中斜率非零。前稿已在这个 Q 倍父里重付全 \(X_t\) 单位孔和 \((s,\ell)\) 孔，可直接用固定 v 内真实 \(t,s,j\) 表、真 \((j,t)=1\)、且可留 \((s,d_v A)=1\)。以下不把两个不同的矩阵互相代换。

#### 1. 同 v 的整个实际短 (j,s,t) 等位核，非把单素当整个时钟

定一个 v 以及其中所有真实图行 \(i=(u_i,\ell_i)\)：真大素 \(u_i\) 互异、各与 A 互素，同一模 m 类且 \(\ell_i\) 同一模 n 类，故实际行数 \(\ll Z:=P/D\)。两原区间/真帽与原素门可任取子集；本节不把 \(u_i\) 补到合数。对每个 t 和每行，令 \(Y=X_t/u_i\bmod t\)。此处全 \(X_t\) 求和，变元 \(Y\) 亦跑整 t；不以非单位小坐标作暗门。对一个实际单钟，按 \(e_{u_i t}(jX/s)=e_t(Yj/s)e_{u_i}(\alpha_i j)\) 写
\[
                \alpha_i=( -A\,\overline{\ell_i t s})\bmod u_i ,
 \qquad K^{=}_{i i'}=
    \sum_{\substack{t,s\ \rm 真;\\(s,t)=1}}
       w_{t,s}\sum_{j:\,(j,t)=1}
          |\psi_{s}(j/J)|^2
          \,\mathrm e\!\left[j
              \left({\alpha_i\over u_i}-{\alpha_{i'}\over u_{i'}}\right)\right]. \tag{2}
\]
真非负有界 \(w_{t,s}\) 可含 \(|a_s|^2\)、原 \(S/t\)、两色及固定 v 门；不限由其得正下界。两边是**同一个**单钟同一实 \(\theta\)：其 \(e(\theta j/s)\) 正确抵消。为何为真 Gram 的等位部分：在
\(\sum_t t^{-1}\sum_{Y(t)} U( u_i t;Y,x_i)\overline{U( u_{i'}t;Y,x_{i'})}\)
中只标真同 \(s=s'\)，小模正交强迫 \(j=j'(t)\)，短帽使之为整等。故 (2) 是这个确切标记项（也可视为按 \((t,s,j)\) 留标签的原矩阵之 Gram）；**异 s 不会因此凭空消失**。各行若乘事先的 \(\sqrt{w(\ell_i/P)}\) 等有界数，可在该 Gram 两端乘对角收缩。放大图的 \(Q\) 并不因此被约掉；此节是物理交迹的归一 \(t^{-1}\) 格式，未宣称它就是此前主式 (5)。

两行 \(i\ne i'\)。取 \(a_i=[\alpha_i]_{u_i}\)，\(H_{ii'}=a_i u_{i'}-a_{i'}u_i\bmod U,\ U=u_i u_{i'}\asymp N^2\)。两个 CRT 地合给
\[
 H_{ii'}\, t s=K_0\bmod U,\qquad
 K_0=-A u_{i'}\bar\ell_i\bmod u_i,\qquad
 K_0=+A u_i\bar\ell_{i'}\bmod u_{i'} .                                \tag{3}
\]
两处 \(K_0\) 都是单位：\(u_i,u_{i'}\) 不同真素、各不除 A，且各自正 \(\ell\ll u\) 是单位（没有借 \(d_v\) 在别的 v 的单位门）。给任何**事先固定**圆弧长 \(\delta\)，欲 \({a_i}/{u_i}-{a_{i'}}/{u_{i'}}\) 命中它，\(H_{ii'}\) 的有号类仅 \(O(1+\delta U)\)，含跨零时分两实际弧。每个可用 H 为单位，(3) 使正整数 \(t s\) 必在一个模 U 类；其范围 \(O(S^2)\)，故至多 \(O(1+S^2/U)\) 个整数，每个的 \(r,b,s_1,s_2\) 真标签除数级。可保原色/任意共同标签子表，因为这里只数实际非负出现。结论
\[
   \#\{(t,s): a_i/u_i-a_{i'}/u_{i'}\in I\bmod1\}
        \lesssim (1+N^2\delta)(1+S^2/N^2).                            \tag{4}
\]
不是单 \(t\) 的均匀性，亦不是对每 s 自己移动不同的弧。因 \(\psi_s\) 的真实归一导数一致，先补全部 j，短 Fourier 和 \(\ll_B J(1+J\|a_i/u_i-a_{i'}/u_{i'}\|)^{-B}\)，在同 s 同 \(\theta\) 的原对比上成立。弧按 \(2^k/J\) 分层再用 (4)，\(N^2\gg J,\ S^2\gg N^2\)，故
\[
 \sum_{t,s}\left|\sum_{j}|\psi_s(j/J)|^2
              e(j(a_i/u_i-a_{i'}/u_{i'}))\right|
       \lesssim S^2  \qquad(i\ne i').                                \tag{5}
\]
此处绝对在**每个真实短 j 整和后**，然后对 t,s 合；若把每一个 j 的模先取，(5) 不成立。对实际 \(r\mid j\) 或 \(b\mid j\) 的原孔，直接用每份 \(O(1+J/r+J/b)\)，即每条异 i 边另至多 \(S^2(1+J/E_-)\)，\(E_-=A^{.166050}\)。对角保真实 (2) 的精确短正和（可因原 s 稀色或零权小，归一只用天然标尺 \(S^2J\) 而不称相对某个稀表的真实对角）。真正同 v 的所有异行同时 Schur 得
\[
 \frac{\|K^{=}-\operatorname{diag}K^{=}\|_{\rm op}}{S^2J}
       \lesssim Z/J+Z/E_-\ \le A^{-.003874+o(1)}.                    \tag{6}
\]
因为 16 共角 \(Z=A^{j_0+\eta-.0705}\)，\(\max(\log_A Z-h+.008)=-.003874,\ \max(\log_A Z-.166050)=-.00831333\)。可接同一矩阵左右任意真实 **u 行向量**或任意有界单边真实行权。它未估不同真实 s 的 Gram，也未以 (6) 直接支付整个 Q 倍、带其它三钟的四乘积。

#### 2. 真单内素位与 Jacobi 图的二维整参数：仅为另一种明确的算子界

取 \(0<a<m\) 为 \(na=-Q\bmod m\) 的最小正代表；它非零因 \(m<Q\) 且 Q 素。取 \(u_*\in[0,m)\) 满足 \(nu_*=a'\bmod m\)，令 \(\ell_*=(nu_*-a')/m,\ b=(na+Q)/m\) 为整数。于是对全部 v 用**同一套**线性参数
\[
     u=u_*+a v+m z,\quad \ell=\ell_*+b v+n z,\qquad mb-na=Q .
                                                                         \tag{7}
\]
正图真窗在 \(|v|\ll D,\ |z|\ll N/m=Z\) 的共同矩形。也可在 z 的任一共同区间 \(|I|\asymp Z\) 证明下式；如欲用实际 \(\ell,u\) 的 dyad 行端点，不许先当它们不随 v。对每一行区间 \(I_v\subset I\)，在两行内积里真的相交 \(I_v\cap I_{v'}\) 仍是一个区间，完整后统一只损对数；固定光滑真行 \(w\) 或原实 dyad 帽可用一次部分求和，因在 \(z/Z\) 归一坐标的变差一致（\(mZ/N,nZ/P\asymp1\)）。真素 \(u\) 掩膜不保证有此平滑性。

对一原内素 \(p\mid s_i,\ p\nmid A j_i\)，固定其余使真实 (clockfareygraph_kernel (6)) 在这一站给
\[
          K_p(v,z)=\mathrm e_p\!\left({c_v\over z+c_0(v)}\right),
 \quad c_0(v)=(u_*+a v)/m\bmod p,\quad
 c_v={\varepsilon_i A j_i\over (s_i/p) d_v t}\bmod p\ne0 .           \tag{8}
\]
在 \(z=-c_0(v)\) 补零；确用 \(p\nmid d_v,t,m,s_i/p\)、\(p\) 为八异内素。若 \(p\mid j_i\) 则该站不活跃，不将常数行套下式；但每个非零短 \(j_i<s_i\) 至少在其两素之一非零，故每一存在的真内标签都可先定一个活跃站。原合 \(\Gamma\) 若尚未开真实 \(s_i,j_i\) 不任意规定这个站。因 \(0<a<m<p,\ 0<|v-v'|\ll D<p\)，两行极点 \( -c_0(v),-c_0(v')\) 必不同。其积带上任意线性完成模式为两处真正不同、非零系数的简单极点的加性有理和；经典 Weil 界为 \(O(\sqrt p)\)（非 Artin–Schreier 型由简单极点，其它线性项不消去这两极点）。区间 Fourier 完成只损 \(O(\log p)\)。对角精确保留实际共同帽的平方数；删极点至多 1（\(Z<p\) 有固定差）。若 \(I_v\) 恰只一个短端，仍按绝对天然尺度 Z，不从实际很小的对角量取得相对省。Schur 遂给同时全 v
\[
 \|K_pK_p^*-\operatorname{diag}(K_pK_p^*)\|_{\rm op}
      \lesssim D\sqrt p\,A^{o(1)}
      \ \le Z A^{-.002990+o(1)} .                                   \tag{9}
\]
最坏 \(2(.0705)+.167492/2-(j_0+\eta)=-.002990\)。在 (9) 的实际矩阵中，除 (8) 允许的短区间或一致有界总变差行帽外，还可任意乘可分离的行/列收缩来**用**该算子范（\(K\) 上的任意列乘子不能原封不动宣称 Gram 非对角仍享 (9)；用 \(\|K D_{\rm col}\|\le\|K\|\) 足够）。一项若余权为 \(\sum_l f_l(v)g_l(z)\)，真实双线性和 \(\le O(\sqrt Z) \sum_l\|f_l\|_2\|g_l\|_2\)，也可对同一余权取核范数。总核范必须真实核定，非任何有界余权都可免成本分离。**其它原七素、\(d_v\) 处的相位以及 \(u_*+a v+m z\) 为素的真判别仍在完整问题里**；它们若同时依 v,z，不能从这个有号单素 Gram 删除。 (6) 在实际真素行上无此删除，是不同的 \((j,s,t)\) 标签自配论证；两个节省不是可相加的整体幅度。

---

### 直接在原真 (u,ℓ) 本原方向抽样：一个比整半素大的共同 Q、全图原倒数地址注入与跨 v 的真实同标签 Gram

接 clockordinaryfareygraph §§1–2、clockfareygraph_kernel 和 clockfarey_nativegram §1；其原无测试 ordinary 整幅、真内色、PQR dyad、\(\mathfrak B=N^2S^5,\ \mathcal E=C^2(SH)^2,\ C=NS,\ P=N/F,\ t=rb\asymp S,\ c=ut\) 不动。这次是**另选**随机比较，不将旧仿射图的任何已选参数转移。思路来自 PQ commonfarey 的素数射影采样；PQR 的方向是实际 \((u,\ell)\) 而非 PQ 的 \((d,g)\)。使用钉住 5cde371 的 #567 §3(4)、§4 的书面素数射影大筛与上游 #573；不作 Lean 或全目标闭合声明。

#### 1. 同一未抽原整幅、所有真素 Q 上的全射影方差

先在原未放大比较付 clockordinaryfareygraph §1 逐个 ordinary→raw、\(I^*\) 及得 \(U_i^\natural\) 的真实四范/整数除数误差。此后固定这张**真实**未切的表，在每个 \(u,\ell\) 把全部真 \(t=rb\)、其两小素真单位坐标、四个原有号时钟及 \(w(\ell/P)S/t\) 合成该稿 (2) 的 \(B_{u\ell}\)。它不依未来要选的 \(Q,b\)。原同一角有
\[
 \|B\|_\infty\lesssim S^5H A^{d_\theta+O(\tau)},\quad
 \|B\|_1\lesssim\mathcal E,\qquad d_\theta=\max(0,2h-\sigma+.0006).
\]
第二式是聚合前全四范后归的真实总体，不是上确界乘行数。每一真实 \(u\) 为素、\(0<\ell<u\)（**不**要求 \(\ell\) 素），故 \((u,\ell)\) 是整个正象限的本原整数方向，正号使不同真行绝不代表同一有理方向。

取 \(Q_0=A^{.3500}\)，仅用 \([Q_0,2Q_0]\) 中 \(Q\nmid A\) 的真素。其数 \(\gtrsim Q_0/\log A\)，均大于所有真实 \(u,\ell,s,t\)。对每素在 \(\mathbb P^1(\mathbb F_Q)\) 的**全** \(Q+1\) 条直线上均匀取 \(\beta\)，令
\[
 \mathcal S_{Q,\beta}=(Q+1)\sum_{[u:\ell]_Q=\beta}B_{u\ell},\qquad
 T=\sum_{u,\ell}B_{u\ell}. 
\]
归一均值正是 \(T\)；无穷远线即使没有原行亦不能从均值去掉。给 #567 的行列式 1 实形变 \({\rm diag}(\sqrt{P/N},\sqrt{N/P})\) 与半径 \(T_{\rm ray}\asymp\sqrt{NP}\)，取足常数使原整体正盒位于权 \(P_{T_{\rm ray}}\gg1\) 的中心区；任意 dyad 端与真素掩码只需对偶端以零系数补齐。#567 §3(4)、§4 对每真素**全射影零均值**测试函数，用各 \(L^2\) 概率范数作 Hilbert 对偶，具体其伴随平均是 \((Q+1)\sum_{[u:\ell]_Q=\beta}B_{u\ell}\) 减该素的整均值 \(T\)，输入二范 \(\sum |B_{u\ell}|^2/P_{T_{\rm ray}}(u,\ell)\ll\sum |B|^2\)。因而
\[
 \sum_Q {1\over Q+1}\sum_\beta|\mathcal S_{Q,\beta}-T|^2
   \lesssim (NP+Q_0^2)\sum|B_{u\ell}|^2 .
\]
对真 \(Q\) 再取均值得
\[
 \mathfrak B^{-2}\mathbf E_{Q,\beta}|\mathcal S-T|^2
    \lesssim (Q_0+NP/Q_0){H^3\over N^2S}
               A^{d_\theta+O(\tau)+o(1)}.                              \tag{1}
\]
\(Q_0^2>NP\)。这里是合模均方，不要求固定任意 Q 后仍有同样界。

#### 2. 抵消增模的价：有理池扩大，误差仍 −.002168，且所有直线过原点

设 \(D=A^{.0705}\)。对每 Q 取预定两段**真正正素** \(n\asymp DQ_0/N,\ m\asymp FDQ_0/N\)；选择 m 的固定常倍足大，保 \(m\ell\ge 2 n u\) 对整个原盒都成立。两段的对数范围分别为 [.145202,.145222] 与 [.1922633,.192764]，所以 \(D\ll n<\min(p_i,q_i,r,b)<\max(p_i,q_i,r,b)<m<u<Q\) 按各真素分别理解；\((m,n)=1\)。每个 Q 的分数 \(\beta=n/m(Q)\) 两两不同：两交积之差绝对值 \(\ll F D^2 Q_0^2/N^2<Q\)（相对 Q 幂最多 −.012014），故真既约互异分数不会撞。真实池基数 \(\gg FD^2 Q_0^2/N^2 A^{-o(1)}\)。

在每一真 Q 的全 \(\beta\) 里条件于这个池，(1) 的非负**同一中心**误差至多乘 \(O(N^2/(F D^2 Q_0)) A^{o(1)}\)，然后仍在原素 Q 中取均值。因此同时存在真 \(Q,m,n\) 满足
\[
 {|\mathcal S_{Q,n/m}-T|\over\mathfrak B}
 \lesssim \left({H^3\over S F D^2}A^{d_\theta+O(\tau)+o(1)}\right)^{1/2}
             \le A^{-.002168+O(\tau)+o(1)}.                          \tag{2}
\]
\(O(\tau)\) 取足小，连原 ordinary→raw 付款，整线可报安全 \(-.0019\)。不假条件期望仍无偏。若有有限真两端及原实可积模式，先对各份平方误差合计/对本来的积分用 Minkowski，选取同一组参数；量词仅事前确定的这些表及有界总模式质量。

实际选择是 \(\ell/u=n/m(Q)\)，于是
\[
 m\ell-nu=Qv,\quad v\asymp D>0,\quad
    u=a v+m z,\quad \ell=b v+n z,\qquad mb-na=Q .                    \tag{3}
\]
其中 \(0<a<m,\ na=-Q(m)\) 唯一确定，\(b=(na+Q)/m\)。\(u,\ell\) 是原真素/真短整数行；\((v,z)=1\) 随本原 \((u,\ell)\) 成立，不额外以其密度付账。每个 v 上 \(u\) 在模 m 的一类，一条真实线至多 \(O(1+N/m)\) 个整数点；所有 v 合后
\[
 M_{\rm row}\ll D+DN/m\asymp NP/Q_0,\qquad
           (Q+1)M_{\rm row}\ll NP .                                  \tag{4}
\]
不同真行的 u 不同：取定 u 则 \(\ell=nu/m(Q)\) 在 \(0<\ell<Q\) 原盒中最多一，反向同理。原放大图孔不能直接借未放大的收据，但 clockfareygraph_kernel §§1–2 的证明各自仅需逐真 \((u,\ell)\) 的 t 二范和**反密度乘总行数**，所以在 (4) 同一比较上逐项重做：真 \(s\) 含任一指定内素列点态 \(H\)，另取一钟 \(S\)、两钟合全 \(t\) 之真实 \(S^3H A^{d_\theta}\)，统一付 \(H^2A^{d_\theta}/(SF)\) 每指定素；两坐标 \(X_r=0\) 或 \(X_b=0\) 及其交用固定另一小素的原 (3) 二范，仍是 \(H A^{d_\theta+d_*}/(F\min(R,B))\)。故可在此 \((Q+1)\) 倍图上恢复全部 \(X_t\) 和原 \((s,\ell)\) 孔、保或重付 \((s,A)=1\)，无额外 \(Q_0/N\) 损。新 \(d_v=Qv\) 与每个 \(t,L=\prod s_i\) **自动互素**：\(v\ll D<\) 全部内外小素，而 \(Q\) 足大且素。\(m>\) 全部内素，\((m,L)=1\)，又 \(v<m<Q\)；且原真 \(u\nmid Qv\)。当 \(A\) 偶或 \(v\) 有小因子时也不需 \((A,v)=1\)。

#### 3. 真同一 Q 地址，单射及其 Parseval 的精确边界

由此没有新依 \(z\) 或 \(v\) 的内素表。真实 \(L,\ \nu_0=L\sum_i\varepsilon_i j_i/s_i\ne0,\ t\mid\nu_0,\ b_0=\nu_0/t\ne0\) 与 \(\Gamma_t(L,b_0)\) 完全同 clockfareygraph_kernel §3，真 \((j_i,t)=1,\ (s_i,c)=1\)，实 \(\theta_i\) 和八色均未挪。仅原可分离的 \(w(\ell/P)S/t\) 模式可这样合：方差 (1) 并不自动分离任意别的外权。保整反密度的原有号主幅是
\[
 (Q+1) S\sum_{t,L,b_0}\Gamma_t(L,b_0)
       \sum_{v,z\ {\rm in}\ (3),\;u\ {\rm true}}w(\ell/P)\,
             \mathrm e_u\!\left(-{A m b_0\over QvL}\right).            \tag{5}
\]
选定的原 \((A,L)\) 门可仍在外层。固定真表示后，一次加性互反与 CRT 将末相位**精确**拆成
\[
 \mathrm e_Q\!\left({A m b_0\over uvL}\right)
 \mathrm e_v\!\left({A m b_0\over u QL}\right)
 \prod_i\mathrm e_{s_i}\!\left({\varepsilon_i A m j_i\over u Qv t}\right)
 \mathrm e\!\left(-{A m b_0\over u Qv L}\right).                     \tag{6}
\]
\(m/u=n/\ell(Q)\)，所以首因子也可写 \(\mathrm e_Q(A n b_0/(\ell v L))\)，是**同一个**相位，不是两个可各享的 Q 位。实相参数 \(O(1)\) 因 \(AH=NPS^2,\ Qv\asymp mP\) 与 \(b_0\ll S^2H,\ L\asymp S^4\)。 \(v>0\) 可以是合数，与 \(Q,L,u\) 均互素即充分；没有强加 \(b_0\) 单位。

在所有图行，\((v,z)\mapsto v u(Q)\) 为单射。确若 \(v u=v'u'(Q)\)，则由同一个 \(n/m\) 得 \(v\ell=v'\ell'(Q)\)；两边正且 \(O(DP)<Q\)（最坏相对 −.051263），故是**整数等**。将 (3) 乘 v，模真素 n 得 \(m v\ell=Qv^2(n)\)，故 \(v^2=v'^2(n)\)。由于 \(0<v,v'\ll D,\ v+v'<n\)，只能 \(v=v'\)，继而 \(\ell=\ell'\) 并由原直线得 \(u=u'\)。所有地址均为单位。对原实际每个固定 \(L\)，可得真共同 Q 局部的完整 Parseval：
\[
  \sum_{\gamma(Q)}
     \left|\sum_{v,z\ \mathrm{true}}c_{vz}
         \mathrm e_Q(\gamma A m/(v u L))\right|^2
       =Q\sum_{\rm true}|c_{vz}|^2 .                                  \tag{7}
\]
此处 \(c_{vz}\) 不能再依自由 \(\gamma\)；在 (5) 中其它地与 \(\Gamma_t\) 皆还带真 \(b_0\) 约束，**不**由 (7) 把原 \(b_0\) 放满、也不称稠密余项已省。

#### 4. 整张选中图（不限同 v）的真实同 s 物理 Gram 近正交

回到 (5) 之前已重付的实际全 \(X_t(t)\) 单钟，对同一真正 \(\theta,s,\psi\)，以 \(Y=X_t/u(t)\) 逐行识别原空间。clockfarey_nativegram (2) 的同 \(s=s'\) 标记 Gram 仍恰有 \(j=j'\)，因为真 \(t\mid j-j'\) 与短 \(|j-j'|<t\)。这不是把原异 s 默认为零。此时真实 (s,Qv)=1 自动成立、(s,ℓ) 已补回，故可在**所有不同 v** 之间使用同一张 t,s 帽；独立原色和（若选）\(s\perp A\) 仍保。任意两真不同行 \(I,I'\) 给不同的素 \(u,u'\)。即使 \(v\ne v'\)，用 \(\alpha=-A/(\ell t s)\(u\),\alpha'=-A/(\ell'ts)(u')\) 取实际整数代表，真实有号 \(H_0=\alpha u'-\alpha'u\bmod uu'\) 满足
\[
 ts H_0=K\bmod uu',\quad
 K=-A u'/\ell\pmod u,\qquad K= A u/\ell'\pmod{u'} .
\]
\(K\) 两处都是单位，**仅**用各自行的 \(0<\ell<u,\ 0<\ell'<u'\)、两真素不同且都不除 A；不要求另行的 \(\ell\) 与本 u 额外互逆。于是任何固定圆弧长 \(\delta\) 上，出现的真 \(t,s\) 不超过 \(A^{o(1)}(1+N^2\delta)(1+S^2/N^2)\)：先按 H₀ 类，再在唯一的 \(ts\bmod uu'\) 类中读正整数并取除数。真实 \(|\psi_s(j/J)|^2\) 的短 Fourier 与同 \(\theta\) 精确抵消给合 \(t,s\) 的每条异行边 \(O(S^2 A^{o(1)})\)（绝对只在每个真实 j 整和之后）。真正 \(r|j,b|j\) 的补偿每边为 \(O(S^2(1+J/E_-))\)，\(E_-=A^{.166050}\)。由 (4) 的真实整图行数与 Schur，
\[
 {\|K^{=}-{\rm diag}\,K^{=}\|_{\rm op}\over S^2J}
       \ \lesssim {NP\over Q_0}\,(J^{-1}+E_-^{-1})
       \ \le A^{-.008096+o(1)}.                                     \tag{8}
\]
此处 \(K^{=}\) 是 \(\sum_t t^{-1}\sum_Y U(u t)\overline{U(u't)}\) 展开后只保同一个 s 的精确 Gram，左、右可乘真有界行权；以天然真尺度 \(S^2J\) 归一，并**不**声称除实际稀表可能更小的对角量。16 角 \(\log_A NP/Q_0\in[.153014,.1535347]\)，与 \(h-.008\)、.166050 相减的最坏分别为 −.008096、−.0125153。所有角均为 \(\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\ j_0=.166050\) 或 \(\pi/3,\ \sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta\)。旧小 Q 的单内素双极点完整要求足长 z 窗且 \(0<a<m<p\)，**不能**同时搬到本大 Q 图；此稿 (8) 走的是实际整标签读回。真正异 s、同真 \(b_0\) 的其它局部相关、振荡相乘与 \((Q+1)S\) 仍在 (5)，未证整个普通项过线。

---

### 过原点真图的全四钟 Q 共振：aux Q 与右端第六矩同模，支付真正 Q∣b₀ 和有限输出类；仍留普通非共振

本稿从 clockordinaryfareygraph 的**未加任何测试**四钟重新选图，接 clockprojective_farey §§1–3 的射影方法，另选比该稿更大的半径 \(Q_*=NP/D^2,\ D=A^{.0705}\)。改变的是原有号四钟和它的正误差一起用的一套共同 \((Q,m,n)\)；不在任意已固定旧 Q 后再附称平均估计。尺度与颜色同前，\(t=rb\asymp S,\ u\asymp N\) 真素，\(\ell\asymp P=N/F,\ X_u=-A/\ell\(u\)\)，\(|w|\ll 1,\ S/t\asymp1\)，\(\mathfrak B=N^2 S^5,\ \mathcal E=C^2(SH)^2,\ C=NS\)。下用 frozen #567 的素数射影筛、#573(1) 原整数分母偶矩；均是书面分析输入。所有实 \(\theta_i,j/s\) 已固定在每个原 \(b_i(s,j)\) 内，可依 s,j 不依模；若需共同真模式积分，按原可积总质量合。不插入依几何的 native 同 s 标记或自适应 j 门。

#### 1. 径向池占软正比例，总图只有 \(O(D^2)\) 真实大素/短数对，保全部反密度

取真 \(Q\in[Q_*,2Q_*]\), \(Q\nmid A\)，\(m\asymp N/D,\ n\asymp P/D\) 均为素；这是 clockprojective_farey (1),(2) 用 \(Q_0=Q_*\) 的同一参数关系。取 n 的区间常数足小，m 的固定常数与之配合，同时令 \(m\ell\ge2nu\) 对整个原盒且任两份 \(mn'<Q_*/3\)。这样每 Q 的真正射影池 \(\beta=n/m(Q)=\ell/u(Q)\) 有 \(\gg Q_* A^{-o(1)}\) 个不同元素（交积真整数且两分数既约）。故以下任一非负统计从全 \(Q,\beta\in\mathbb P^1_Q\) 条件到此范围，只损软因子。所用 Q 素数目 \(\asymp Q_* A^{-o(1)}\)，排 \(Q|A\) 无碍。

(1) 的几何均方误差现为 \(H^3 A^{d_\theta+O(\tau)+o(1)}/(S F D^2)\)，其根 16 角至多 −.002168；还能取同一组保安全 −.0019。所有图行仍 \(m\ell-nu=Qv,\ v\asymp D>0,\ u=a v+m z,\ell=b v+n z,\ mb-na=Q\)。每 v 最多 \(O(D)\) 个真实 z，整图 \(O(D^2)\)，但 \((Q+1)D^2\asymp NP\) 一点未减。此时甚至 \(v u<Q\)（\(\log_A(ND/Q_*)\le-.016236\)）；本地 \(v u(Q)\) 单射亦可由整数等 \(vu=v'u'\) 及真大素 \(u,u'>v,v'\) 直接看出。\(Q\) 远大于原真 \(t,s,u,\ell\)，\(m\) 大于每个内素、\(n\) 小于每个内素且 \(n\gg D\)。原逐行物理补孔仍按 clockprojective_farey (4) 在**本套**反密度下重付。

为在选 \(Q\) 以前确定右表，也可以直接选取下面的同一物理父 \(T^\dagger\) 作几何抽样。它已经把 \((s,\ell)\) 孔补回并让所有 \(X_t\in\mathbb Z/t\)，原 \((s,A)\) 掩膜固定，且暂保 \((j,t)=1\) 的 \(U_i^\dagger\)。它与原未测试比较相差已付：clockfareygraph_kernel (2),(4) 的逐行证明在**原** \(NP\) 对 \((u,\ell)\)（不用 Q）上完全相同，\(\ell\) 依赖坏槽在前，\(X_r=0,X_b=0\) 及双零随后分别重付；原 ordinary 四范差与 \(I^*\) 先付。新 \(B^\dagger_{u\ell}\) 的上确界仍是两钟点态 S、另两钟合全部 t 的真二范 \(S^3 H A^{d_\theta+O(\tau)}\)。其次原整四钟**绝对**总量仍 \(\ll\mathcal E\)：在全单位点用既有完整四范，追加的 \(X_t\) 非单位是核稿 (3),(4) 同一逐槽绝对界（四槽也可全选同一钟）。故对这张原定表直接用 #567，再条件池，仍得 (2) 的同一负幂。如此不用将完整幅已付的帽交搬到下面任何有号 Q 子集。

今记 \(I=(u,\ell,t,X_t)\)，所有 \(X_t(t)\)，原物理 \(X=X(I)\pmod{c}\)。定 \(a\bmod Q\) 的原加性调制
\[
 V_i^a(I)=\sum_{\substack{s,j\ \rm real\\(j,t)=1}} b_i(s,j)\,
                {\rm e}_c(Xj/s)\,{\rm e}_Q(a j/s).
\]
所有相应 \((s,ut)=1\) 仍在；原色保证各内素与外 r,b 同时不交，且真 u 大于每内素。严格在 \(T^\dagger\) 可以使用的原可分离色表上取此式。令非负的**整四钟**统计
\[
 \mathcal H(Q,\beta)= {Q+1\over Q}
      \sum_{\substack{I\\[u:\ell]=\beta(Q)}} |w(\ell/P)|\,{S\over t}
          \sum_{\substack{a(Q)\\a\ne0}}\ \prod_i|V_i^a(I)| .           \tag{1}
\]
\(Q+1\) 是外几何图的真实补偿，\(1/Q\) 是内加性整群 Fourier 的归一，不是 \(1/(Q+1)\) 或第二次几何条件。在给定 Q 的全 \(\beta\) 上取**概率均值**，每个真实 \(I\) 只出现一次，故 \(Q+1\) 恰消，但 \(1/Q\) 保留。再对全部允许 Q 取均值，\((\#Q)^{-1}Q^{-1}\ll Q_*^{-2} A^{o(1)}\)。剩余为
\[
 \mathbf E_{Q,\beta}\mathcal H\ \lesssim\
   {A^{o(1)}\over Q_*^2}\sum_{Q,u,\ell,t,X_t,a\ne0}\prod_i|V_i^a(I)| . \tag{2}
\]
只在此处提原真有界行权的绝对，不能把抽样条件提前至 (2) 的内表上。

#### 2. 真 X 泽及六矩：额外 Q 是实际单位输出，不是以新模购买虚假稀性

每个 \(a\ne0\)，两有限相位合为模 \(cQ\) 的同一时钟，真实 CRT 坐标为
\[
 X'_u=-A Q/\ell\bmod u,\qquad X'_t=Q X_t\bmod t,\qquad X'_Q=c a\bmod Q .
                                                                        \tag{3}
\]
前后二者单位，\(a\mapsto X'_Q\) 完整扫过真非零类，\(X_t\) 完整扫 t。在 (2) 全体数据先用四槽 Hölder，将各槽降到其真实四范。固定 \(Q,u,\ell,t,a\) 后真 \((j,t)=1\) 对 \(X'_r,X'_b\) 正是两个完整加性投影 \((1-\mathbb E_r)(1-\mathbb E_b)\)；沿全部 \(X'_t\) 作四范 Jensen，每个 \(I-P\) 的范至多 2。这样才将真实加性单位频门去掉，得到 \(V_i^{a,\rm raw}=T_i(cQ,X')\) 的完整 \(X_t\) 四范；它的真实 \(b_i(s,j)\)（包括 \(e(\theta_i j/s)\)）不随 \(t,u,Q,X'\) 变。**先**求全 \(X_t\) 正四范作投影估计，**再**在 raw 四范里拆整除坐标；不从某个孤立零点对原投影借 Jensen。记 \(K=SH\)（原软帽 \(A^{O(\tau)}\) 另计）。

* 若 \((X'_t,t)=1\)，则 \(X'\in(\mathbb Z/(cQ))^*\)。在所有真 \(Q,u,t\) 和 \(X_t',X_Q'\) 中，实际 \(u\) 坐标 \(X'_u=-AQ/\ell\(u\)\) 仅 \(O(P)\) 种，\(\ell<u\) 且 \(Q,A\) 在 u 处单位，使每个给定 \(u,Q,X'_u\) 的 \(\ell\) **至多一个**。原带权样本个数
\[
        \#\{Q,u,t,\ell,X'_t,X'_Q\}
              \ll Q_*^2\,N P S^2
               =(C Q_*)^2/F.                                        \tag{4}
\]
每个固定整模 \(cQ\) 的 Q,u,r,b 标签可由除数级读回；各真 \(X'\) 的原像也就除数级，非 \(P\) 重数。对固定单槽用 #573(1) 的 \(m=3\)：
\(\sum_{n\ll C Q_*}\sum_{x(n)}^*|T_i(n,x)|^6\lesssim [(C Q_*)^2+S^5H]K^3\lesssim (C Q_*)^2K^3\)。
#573 的下端 \(0<|j|\) 等真帽全部可零延拓。将样本 (4) 以 Hölder 的 \(1/3\) 与这真实整六矩的 \(2/3\) 配，每槽第四次方总量 \(\ll (C Q_*)^2 K^2 F^{-1/3}\)。再合四槽、除 (2) 的 \(Q_*^2\mathfrak B\)，得
\[
               {H^2\over S F^{1/3}}\le A^{-.00911333+o(1)} .         \tag{5}
\]
不曾在同一根范同时收四份 \(F^{-1/3}\)。

* \(X'_r=0,\ X'_b\ne0\) 时，**先固定**被去掉的真实素 \(r\)，真模降为 \(u b Q\)，\(X''=X'/r\) 在此处为单位。因为 \(cQ=r(ubQ)\)，(3) 等价 \(X''_u=-AQ/(r\ell)\(u\)\)，\(X''_Q=(ub)a(Q)\)，\(X''_b\) 仍是全单位。给被去的单一 r，按原色（若原表另带与 r 互素的真门，也在固定 r 以后筛 \(b_i\)）使 \(j,\theta,s\) **同一张定表**可用 #573 \(m=2\)。真 \(\ell\) 仍单位点至多一次，其余 \((u,b,Q)\) 在同整数模仅除数多。因此这一支全单钟四范
\(\ll R[(C Q_*/R)^2+S^3 H]K^2\ll (C Q_*)^2K^2/R\)，\(X'_b=0,\ X'_r\ne0\) 对称给除 B。两零时固定两枚原小素及次序（至多 \(O(S A^{o(1)})\) 个原对）、在真 \(uQ\) 上 \(X''=X'/t\) 单位且 \(\ell\) 仍唯一；得到
\(\ll S[(u_{\rm scale} Q_*)^2+S^3H]K^2\ll(C Q_*)^2K^2/S\)，其中 \(u_{\rm scale}=N\)。固定被删标签后留下的 \((s,cQ)=1\) 与降模条件的差只涉及已定小素，不用随剩余模重新调系数。故在 (2) 归一后分别至多 \(H^2/(S R),H^2/(S B),H^2/S^2\)；原四范求和开四次根再相乘，只按总上包一次，不需要逐有号边删孔。16 角有
\[
 S^5H/(C Q_*)^2\le A^{-.103860},\quad
 S^3H/(N Q_*)^2\le A^{-.103860},\quad
 H^2/(S\min(B,R))\le A^{-.159316}.                                 \tag{6}
\]
后两种情况不得用六矩的体积门替原四矩。故 (5) 确控制 (2) 的整平均（软损如前）。

* \(a=0\) 没有任何 Q 导子，必须另算。用相同几何均值（每个 Q、每原行恰一 b）和原完整正四范（§1），
\[
 \mathbf E_{Q,\beta}{Q+1\over Q}
 \sum_{I\ {\rm selected}} |w|\,{S\over t}\prod |U_i^\dagger(I)|
      \ \lesssim \mathcal E/Q_* .
\]
归一指数 \(2h-\sigma-\log_A Q_*\le-.355320\)（精确上端 −.355319999…）。这与 (5) 使用的真 \(a\ne0\) 六矩互不替代。用同一非负统计，也可把这项与 (1) 合在一次 Markov。条件池损仅 \(A^{o(1)}\)，所以和原几何平方误差一次共同取样，可得 (1) 连 \(a=0\) 总包 \(\ll\mathfrak B A^{-.0089}\)（真可留任意 \(<.0091133\) 的固定净幂），以及原有号整幅与其 \((Q+1)\) 倍图差 \(\ll\mathfrak B A^{-.0019}\)。固定有限模式、多端仍先取对应的有限总正量/已有可积根，不能视为同时对一切未知新输入有效。

#### 3. 全四钟原非零整数 \(b_0\) 的共振和普通补部

在上述所选**同一**放大图中，对于每行预指定一集合 \(\mathcal G_{u\ell t}\subset\mathbb F_Q\)，\(\#\mathcal G\le M_0\)，以实际四钟和 \(y=\sum_i\varepsilon_i j_i/s_i\pmod Q\) 受 \(y/t\in\mathcal G\) 为门。可依 \((Q,m,n,u,\ell,t)\) 及已选图，但不可依四份内分解；允许这些集合在不同真实行完全不同。真实 Fourier 检测给
\[
 {\bf1}_{y/t\in\mathcal G}
      ={1\over Q}\sum_{a(Q)}{\rm e}_Q(a y)
                           \sum_{\gamma\in\mathcal G}{\rm e}_Q(-a t\gamma).
                                                                        \tag{7}
\]
因此这条真正原有号子和的绝对值至多 \(M_0\) 乘上 §2 共同正包（包括已分出的 \(a=0\)）；相位可随真实行变，因为只在**整钟相乘外**出现。这个正包已不依 \(\mathcal G\)，故单张已选图即对全部满足所述基数的外集合有效；不是全几何 T 在事后可同时重选令各门原来就过线。比如 \(M_0\le A^{.0085}\) 时，放大图内原绝对幅可保 \(\mathfrak B A^{-.0004}\)。如需原 ordinary 与删门放大图之差，原图近似误差另付一次，不把其均方乘 \(M_0\)。任意已经净除均值的行乘子 \(f_I(y)\) 若 \(\max_{a\ne0}|Q\widehat f_I(a)|\le M_0\) 也可用 (1)，原 DC 真实重保。这并未把 \(Q-1\) 个一般非零位置相加。

原 \(t\) 的全部 \(X_t\) 正交仍在 (7) 中严格给 \(t\mid\nu_0=L\sum_i\varepsilon_i j_i/s_i\) 及 \(b_0=\nu_0/t\ne0\)，因 \(\mathcal G\) 不依 \(X_t\)。故应用在 clockprojective_farey (5) 时就是
\[
                {b_0\over L}\pmod Q\ \in\mathcal G_{u\ell t}.
                                                                        \tag{8}
\]
特别**整个 \(Q\mid b_0\) 的四钟共振**均已付，含四真实半素数、任意原有号 \(j_i\) 及原所有 \(\ell,v,u,t\)，不要求任一对内标签同频；不凭空把 \(b_0\) 换成长整区间。若保一项依 \(X_t\) 的物理外权则 (7) 的正包适用（在其模 ≤1 时），但不可将它的 t 和仍解释成同一 \(\Gamma_t\) 的 (8)。此项去后真正普通 \((b_0,Q)=1\) 且 \(b_0/L(Q)\) 落在剩余大目录的带符号核、其它 \(v,s_i\) 局部与原 \((Q+1)S\) 反密度仍在；未闭合。

---

### 原普通四钟，直接只抽两个真实本原右槽：每槽全局 O(A^.016468) 对，另两完整钟、所有原短 ℓ 与原素几何均不动

此稿为从 clockordinarycharacters (7) 重开的另一份**未加任何探针**整幅比较；不附 clockprojective_farey 的几何 Q、其已划走的共振或任意已散切的角色图。与 PQ bisingleton 同用两次中心化射影对偶，但本稿有四钟、原真 \((u,\ell,r,b,X)\) 与半素内分母。用钉住 5cde371 的 #567 §3(4)、§4 与 #571(2)、#573(1) 的书面解析输入。非 frozen 目标的 Lean 证明。

原归一 \(\mathfrak B=N^2S^5,\ C=NS,\ t=rb,\ c=ut,\ P=N/F,\ K=SH,\ \mathcal E=C^2K^2\)。在**原整**样本，先按 clockordinarycharacters (1)–(6) 和 clockordinaryfareygraph §1 回填 actual raw，支付 \(\mathrm I^*\) 的 \(H^2/(S F)\) 与普通谱四范误差，故以下原时钟
\(U_i(c,X)=\sum_{s,j}b_i(s,j)e_c(Xj/s)\)
保完整非零有号 \(j\)、真八色 \(s_i=p_iq_i\asymp S\)、实际 \(e(\theta_i j/s_i)\)及原短窗；不再人工施 \((j,t)=1\)。\({\cal X}\) 为 \(u,r,b\) 原真素、\(X(c)^*\)、\(X_u=-A/\ell\(u\),\ \ell\asymp P<u\) 的真物理样本，原权 \(w_I=w(\ell/P)S/t\)（或原已核可保的有界权），\(\#\mathcal X\ll C^2/F\)，每 \(c,X\) 至多除数级原像，尤其真 \(\ell=-A/X\(u\)\) 唯一。其有号四乘积为 \(T=\sum_{I\in\mathcal X} w_I\prod U_i^{\epsilon_i}\)，\(\epsilon=(+,-,-,+)\) 依原取共轭。下面仅近似真实 \(T\)。

#### 1. 不能把半素数全当与 j 互素；真伪分支只付在抽样前

每一槽拆成 \(G_i+W_i,\ G_i:(j,s)=1,\ W_i:(j,s)>1\)。这些是真标签条件，不随 c 或模式外数据改变；所有 \(G_i,W_i,U_i\) 的原单位四矩 \(\lesssim\mathcal E\) 由 #573 \(m=2\)，因 \(S^3H<C^2\)。此外 clockfarey (2) 是对 **同一** \(\mathcal X\) 可用的稀八矩推四矩：固定 \(s=p e,\ p\sim B,\ e\sim R,\ p\mid j,\ j=pk\ne0\)。双素同除 j 因 \(|j|<s\) 不可能。固定真 p 后 \(e_c(Xj/s)=e_c(Xk/e)\)，原帽 \(b_i(pe,pk)\) 与 \(c,X\) 无关；先扩真实正范、用 #573 \(m=4,\ e\asymp R,\ |k|\ll H/B\)，\(R^7 H/B<C^2\)，再以 \(L^8\) 三角合 \(O(B)\) 个真实 p，得全真单位八次方和 \(\lesssim B^8 C^2(RH/B)^4=C^2 K^4\)。互换两小素同理；已固定 p 与扩大后 c 的额外门只在该固定 p 正范内删除。对原稀样本以 \((C^2/F)^{1/2}\) 得
\[
   \sum_{I\in\mathcal X}|W_i(I)|^4\lesssim \mathcal E/\sqrt F.        \tag{1}
\]
这是**第四次方之和**，不是四范又除 \(\sqrt F\)。在四槽的 16 个不交标签型内，如有 \(e\ge2\) 个坏槽，对这份真实有号贡献用同一物理 Hölder：
\[
 \mathfrak B^{-1}\sum_I\prod |U^{\rm type}_i(I)|
       \lesssim {H^2\over S}F^{-e/8}\le A^{-.005151+o(1)}.          \tag{2}
\]
只有一坏时此法不能付整块，下面确实保它。对剩余五型（无坏或恰一坏）事前依槽号指定头两个 good 槽为 A、B；其余 C、D 原钟保该型的真实系数，不投任何谱或另抽。取何种符号只改变以下 \(\beta\) 的 \(\pm\)。各真实非负处与相应原可积分实模式的软损如既有证明。

#### 2. 物理权已合两整钟的精确 Hilbert–Schmidt 界

定这一个真型，A,B 的标签 \(x=(s_1,j_1), y=(s_2,j_2)\) 都是真本原，\(s_1,s_2\) 各两互异真素并四素互不交。令
\[
  d=s_1s_2,\quad v=\epsilon_1 j_1 s_2+\epsilon_2 j_2 s_1,\qquad
  M_{xy}=b^{\epsilon_1}_1\(x\)b^{\epsilon_2}_2(y)
           \sum_{\mathcal X} w_I [U_3(I)]^{\epsilon_3}
                [U_4(I)]^{\epsilon_4}\,e_c(Xv/d).
\]
\(U_3,U_4\) 指未抽的原型整钟。对任意 \(p\mid s_1\)，\(v=\epsilon_1j_1s_2(p)\) 单位；\(s_2\) 端同理。故 \((d,v)=1,\ v\ne0\)。给本原正方向 \((d,v)\)，正 d 的四真实素定片色/次序至多常数，再模每个实际 \(s_i\) 积读真短 \(|j_i|<s_i/2\) 及符号，至多常数有序原像。所有 \(d,v\) 落在 \(O(S^2)\times O(SH)\) 的真整数矩形。

对 \(c\) 按实际 \(X(c)^*\) 合并其原像行：
\[
 A_{c,X}=\sum_{I:c_I=c,X_I=X}w_I U_3(I)^{\epsilon_3}U_4(I)^{\epsilon_4},\qquad
 f_c(z)=\sum_{X(c)^*}A_{c,X} e_c(Xz)
\]
在模 c 的三地有限斜率上取此值，任一地无穷补零，**不删有限零斜率**。真单位 \(X\) 保每坐标固定另外两地的均值为 0（含该地的无穷补零）。若外内颜色已分，\((d,c)=1\) 自动；否则该地 \(p|d,\ p\nmid v\) 为无穷的原零门。各真 \(\ell\) 由该 \(c,X\) 读取，原 u/r/b 次序由 c 的因数给除数级；完整有限加性 Parseval 于是给
\[
 \sum_c E_c(f_c)\ \lesssim \sum_I |U_3(I)U_4(I)|^2
 \ \lesssim\mathcal E .
\]
最后一次用实际两整钟在同一 \(\mathcal X\) 的原四矩 Hölder；若其一是 W 也只用其已证上界，不将后出的 q 掩码放回这个矩。#571(2) 用本原源 \((d,v)\)，行列式一形变 \(\mathrm{diag}(\sqrt{H/S},\sqrt{S/H})\) 的实际平方半径 \(O(S^3H)\)，\(c\le O(C)\) 为恰三个不同真素，零标签可忽略；#520 的正射线权在原盒取足常下界。真实 \(f_c\) 的 \(\tau(c)^2 D_{\omega(c)}\) 为软损。故
\[
       \|M\|_{\rm HS}^2
        \lesssim (C^2+S^3H)\mathcal E\lesssim C^2\mathcal E,\qquad
       {\|M\|_{\rm HS}^2\over\mathfrak B^2}\lesssim {H^2\over S^4}.
                                                                        \tag{3}
\]
\(S^3H/C^2=SH/N^2\le A^{-.046896}\)。这是整矩阵条目的能量，不是把单方向的上界按 \(K^2\) 真全长抄回。

#### 3. 两个互不依赖的素池，原未测试谱全宽保真

在不交真素池 \(q_1\in[q_*,2q_*], q_2\in[4q_*,8q_*]\) 独立选 q、其全 \(\mathbb P^1(\mathbb F_q)\) 上均匀 \(\gamma\)。设
\[
 q_*=A^{-.003}\min(K,S^3/H^3),\qquad
 h_i\(x\)=(q_i+1){\bf1}_{j/s=\gamma_i(q_i)}-1 .
\]
对在该型所有真本原 \((s,j)\) 上的任一系数 z，#567 §3(4),§4 的中心化对偶，形变 \({\rm diag}(\sqrt{H/S},\sqrt{S/H}), T_0^2\asymp SH\)，给 \(\mathbf E|\sum h z|^2\lesssim (q_*+K/q_*)\sum |z|^2\lesssim q_*\sum|z|^2\)。完整均值含无穷，未作仅定某个 q 的断言。把 \((1+h_1)(1+h_2)-1\) 三项在全独立池展开，均值零且两两正交；两个单项用行/列和平方 \(\le K\|M\|_{\rm HS}^2\)，双项先条件在另端、再用第二个对偶。原有号幅平方误差于是
\[
 {\mathbf E|\sum_{xy}((1+h_1\(x\))(1+h_2(y))-1)M_{xy}|^2\over\mathfrak B^2}
       \lesssim (2q_*K+q_*^2){H^2\over S^4}\lesssim A^{-.003+o(1)}.
                                                                        \tag{4}
\]
单项用 \(q_*\le A^{-.003} S^3/H^3\)；双项同时用 \(q_*\le A^{-.003}K\) 和前界，或用两平方所给 \(\min(H^4/S^2,S^2/H^4)\le1\)。可对五型与原固定实模式误差先作有限/可积正包，统一取两套参数；不同型依预定顺序将参数 1、2 放到各自头两个 good 槽，绝不把两个不同的真实合频父相加。

每一个 q 使 \(\gamma_i=m_i/n_i(q_i)\)，其中正素 \(m_i\sim \sqrt{q_*H/S},\,n_i\sim\sqrt{q_*S/H}\) 选固定常数使全交积 \(m_i n'_i<q_*/3\)。真既约分数模 q 不撞，池大小 \(\gg q_*A^{-o(1)}\)；只给非负误差附此软密度条件。\(q_*\) 大于每个原真 \(s,j\)； \(n_i\) 介于各内素与整半素之间，故不整除任何真 \(s_i\)。同一组使原幅与
\[
 (q_1+1)(q_2+1)\sum_{\substack{x,y:\jmath_1/s_1=m_1/n_1(q_1)\\
                                     \jmath_2/s_2=m_2/n_2(q_2)}} M_{xy} \tag{5}
\]
相差 \(O(\mathfrak B A^{-.0013})\)（\(\jmath_i\) 即真实有号 \(j_i\)，不是另换的整数）。各型先按 (2) 或 (5) 再合回。入样真实表逐端满足
\[
        n_i j_i-m_i s_i=q_i v_i,\quad
                0<|v_i|\ll W=(K/q_*)^{1/2}A^{o(1)} .
\]
\(v_i=0\) 将迫真 \(n_i\mid s_i\)，不可能。固定非零 v 后，\(s_i=s_0+n_i k,\ j_i=j_0+m_i k\)，两真窗给至多 \(O(W)\) 个整 k；原 s 的两枚内素、j 的符号、原色与实帽仍保。每个已抽槽的**全局**候选数 \(O(K/q_* A^{o(1)})\le A^{.016468+o(1)}\)，每个测试素只有一条线，不随任一几何行而变。十六角 \(\log_A q_*\in[.487212,.487392]\)，\(\log_A m_i\in[.161904,.161964],\ \log_A n_i\in[.325308,.325428]\)。原两钟和所有真几何未被这种真整数读码估掉；反密度 \((q_1+1)(q_2+1)\) 仍大。单个合频 q 的另稿不是 (5) 再加一次门。

---

### 只一枚大素、一次反密度，压的是两槽的整个真实有理差：全球 O(A^.016468+o(1)) 组有序双钟标签；配另一真实二钟的共振按同 q 十矩重付

本稿重取 clockright_twotables §§1–2 的原未测物理 \(T\)，绝不使用其 §3 的任何已经抽到的 \(q_1,q_2\)，也不先选过原点外几何 Q。\(N,S,H,F,P,C=NS,\ K=SH,\ \mathfrak B=N^2S^5,\ \mathcal E=C^2K^2\)，真原单位样本 \(I=(u,\ell,t=rb,X),\ X_u=-A/\ell\(u\)\)，\(|w_I|\lesssim1,\ \#I\ll C^2/F\)，(c,X) 的真实 \(\ell\) 至多一，原所有 \(u,\ell,r,b\) 保在。仍由真正未截 ordinary 四钟回原、对四槽按内 \((j,s)\) 真假分，至少两坏按前稿 (1),(2) 在**原**比较付，有一坏不冒称整项小。对余五型预定两个真本原 good 槽，另两整钟仍带各自该型原真系数，原 \(e(\theta_i j_i/s_i)\) 与共轭保留。下文先写其中一型，有限份可同取参数。本稿的书面输入是 pinned #567、#571、#573，非 Lean 全局结论。

#### 1. 作用于真正两钟合并方向的一次有号取样，地址数按原表示数而非整个矩形面积

对两个已定的本原槽
\[
       d=s_1s_2,\quad v=\epsilon_1 j_1s_2+\epsilon_2 j_2s_1,\qquad
       x=(d,v).
\]
每个 \(s_i\sim S\) 为两真内素，合四素颜色互异，\(\gcd(v,d)=1\) 在 d 的**每个**素上都由对应 \(j_i\) 真单位；\(v\ne0\)。给定 \((d,v)\)，定 d 的真因数次序再由模 \(s_i\) 恢复短 \(j_i\)，有界次原像。聚合矩阵 \(Z_x=\sum_{x_1,x_2:(s_1s_2,\epsilon_1j_1s_2+\epsilon_2j_2s_1)=x}M_{x_1,x_2}\)，其中 \(M\) 是前稿 §2 含另两真钟和所有原几何行的**确切**有号矩阵，绝不先逐内标签取绝对。计数及 #571 的真实 \(\mathbb E_c(f_c)\) 与固定 (c,X) 的 \(\ell\) 单射给
\[
  \sum_x|Z_x|^2\lesssim(C^2+S^3H)\mathcal E\lesssim C^2\mathcal E,\qquad
      \sum_x1\ \lesssim K^2.                                         \tag{1}
\]
若某 \(Z_x=0\)，后一个计数亦可把它原真实有序标签计入；关键是两实际钟各仅 \(O(K)\) 个，而非声称所有 \(d,v\) 在大矩形中只有这么多。

独立的**单一真素池** \(q\sim Q_0,\ Q_0=A^{-.003}S^4/H^2\)，去 \(q|A\) 亦可。每个 q 先在其全 \(\mathbb P^1(\mathbb F_q)\) 均匀选 \(\gamma\)。\((d,v)\) 全是正第一坐标的真本原方向，半径平方 \(O(S^3H)\) 的 det=1 形变同前。#567 真素对偶的均值归一（每处 \(q+1\)）与真 \(\#\{q\}\gtrsim Q_*/\log A\) 给
\[
 \frac1{\mathfrak B^2}\mathbf E_{q,\gamma}
 \left|(q+1)\sum_{v/d=\gamma(q)}Z_{(d,v)}-\sum_xZ_x\right|^2
       \lesssim
       \big(Q_0+S^3H/Q_0\big){H^2\over S^4}
       \lesssim A^{-.003+o(1)} .                                    \tag{2}
\]
上式 \(Q_*\) 在此即 \(Q_0\)。\(\log_A Q_0\in[.9899307,.990972]\)，大过每个真实 \(d,|v|,u,t\)。整面积 \(S^3H\) 只进 (2) 的对偶常数，并不作为现实标签数。对 \(N_{q,\gamma}=\#\{(s_1,j_1,s_2,j_2):v/d=\gamma(q)\ {\rm true}\}\) 另有精确非负均值 \(\mathbf E_{\gamma|q}N_{q,\gamma}\ll K^2/(q+1)\)。此数独立任何真实几何行。

取 \(\gamma=m/n(q)\)，原外比选的是正素 \(m\asymp\sqrt{Q_0 H/S},\ n\asymp\sqrt{Q_0 S/H}\)，固定小倍数使所有交积 <\(Q_0/3\)。两素段不重、既约整数分数真模注入，故每 q 的池 \(\gg Q_0 A^{-o(1)}\) 是软正比例。条件化 (2) 和 \(N_{q,\gamma}\) 的非负均值，可与 §2 的真能量/预定真图同时 Markov。适当固定同一个 \(q,m,n\) 后，相对根误差可保 −.0013，且被放大的母为
\[
 (q+1)\!\!\sum_{\substack{x_1,x_2\,{\rm true}\\
               j_1\epsilon_1/s_1+j_2\epsilon_2/s_2=m/n(q)}}\!\!
             M_{x_1,x_2},\qquad
 N_{q,\gamma}\ \ll\ (K^2/Q_0)A^{o(1)}
       \ \le A^{.016468+o(1)} .                                     \tag{3}
\]
这是**有序整组双钟**候选总数，非对两个槽各给 .016468 然后乘。取阈值为条件化非负均值的充分大常倍（有固定有限多型），故计数仅损软因子。不是逐任意 q,m,n 的矩形定理。同一组选比在五型可放到各型预定的两个 good 槽，真实标尺先分型后合；有限处原实模式用原共同可积包络，非对任意事后外权同时承诺。

有 \(n v-m d=q k\)，\(0<|k|\ll\sqrt{S^3H/Q_0}\)；若 \(k=0\)，真素 \(n\mid d=s_1s_2\)，而 \(n\) 比每个 \(s_i\) 还大，必不可能。\(\log_A n\in[.576667,.577218]\)，\(\log_A m\in[.413260,.413764]\)；候选按 k 的整线保真全部内素、短 \(j_i\) 及符号。确定性仅从矩形得到 \(O(S^3H/Q_0)\) 对整代表，**不是** (3) 的更强 K²/Q₀；后者只由选择时的真实占位数来。所有原 \(I\) 与两未抽整钟仍在 \(M\) 中，(3) 的反密度没有删掉。

#### 2. 同一枚近 A 的真素足以用第十矩：两侧实际成对桶与完整共振

对每行和 q 定
\[
 F_{I,\delta}^q=\!\!\sum_{\epsilon_1j_1/s_1+\epsilon_2j_2/s_2=\delta(q)}
       \prod_{i=1}^2\big[b_i(s_i,j_i)\,e_c(Xj_i/s_i)\big]^{\epsilon_i},
\quad
 G_{I,\delta'}^q=\!\!\sum_{\epsilon_3j_3/s_3+\epsilon_4j_4/s_4=\delta'(q)}
       \prod_{i=3}^4\big[b_i(s_i,j_i)\,e_c(Xj_i/s_i)\big]^{\epsilon_i}.
\]
未抽二钟这侧可有一个非本原内 j，(4) 下并不要求每个槽都本原；分母 \(s_i\) 在 q 都单位。在无穷处置零，不改抽取全射影的 \(q+1\)。记真正共移 \(V_i^a(I)=\sum b_i(s,j)e_c(Xj/s)e_q(aj/s)\)。初等**有限加法** Parseval 才有
\[
 \sum_{\delta(q)}|F_{I,\delta}^q|^2
     ={1\over q}\sum_{a(q)} |V_1^a(I)V_2^a(I)|^2 ,                 \tag{4}
\]
G 同；左方系真**双槽和**这个单一剩余类，非两个单槽各自独立残量。

\(a\ne0\) 时 \(V_i^a\) 恰为模 \(c q\) 的同一原固定表：\(X'=qX(c),\ X'=ca(q)\)，各处单位，故用 #573 的真**全**单位矩。与 clockprojective_resonance 不同，此稿几何从来在完整单位 \(X_t\in U_t\)，不必再在带 q 子集补非单位输入；没有依 t 的 \((j,t)\) 人工门。每个 \(q,c,X'\) 依 \(q\) 位/真素因数（\(q>c\)）读 q,u,r,b 次序至多常数；由 \(X'_u=-Aq/\ell\(u\)\) 唯一读真实短 \(\ell\)，a 也由真实 q 坐标唯一。总有效 \((q,I,a)\) 数 \(\ll (CQ_0)^2/F\)。#573(1) \(m=5\) 的体积门
\[
             S^9H/(CQ_0)^2\le A^{-.027448}. 
\]
因此每真实单钟的全十次方和 \(\ll (C Q_0)^2 K^5\)。稀样本上把第四次方以真实样本量的 \(3/5\) 配十次方的 \(2/5\)，得 \(\ll (C Q_0)^2K^2 F^{-3/5}\)。两个真钟 Cauchy 到 (4)。\(a=0\) 只用原整四矩 \(\mathcal E\) 并留 \(1/q\)；不把非单位 q 地当十矩单位。再除 q 的真实素数个数（及 (4) 原 \(1/q\)），得
\[
 \frac1{\mathfrak B}\mathbf E_q
      \sum_I |w_I|\sum_{\delta(q)}
                \left(|F_{I,\delta}^q|^2+|G_{I,\delta}^q|^2\right)
  \lesssim {H^2\over S}
        (F^{-3/5}+ Q_0^{-1}) A^{o(1)}
  \le A^{-.0217912+o(1)} .                                          \tag{5}
\]
十六真角数值按同一 \(\nu=.275288\pm.000010,\pi=.499582\pm.000010,\eta=.061696\pm.000010,j_0=.166050\) 或 \(\pi/3\)，\(\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ f=\nu-j_0-\eta\)。十矩用的是 q 相移后的真实**所有原** \(I\)，未把先抽 q 的稀表上原任意系数仍当与 q 无关。所用两次计数是 #真素 q 与完整加性 1/q 各一次。

从几何 \(\gamma\) 完整均值在 §1 一起选择，可以同时使
\((q+1)\sum_I |w_I|\,|F_{I,\gamma}^q|^2 \ll\mathfrak B A^{-.0216}\)
与 (3) 成立。更进一步，对每 I,q 可预定一张在完整 Q 圈的真双桶图 \(\mathfrak G_{I,q}\)（此处圈即模 q），行列度均 \(\le M_0\)，允许依整张真 F,G 或原外行、q，但不能事后只看到被选的 \(\gamma\) 再放弃其它行的列度。对实际给定 q 先平均全 \(\gamma\)，由 Schur/Cauchy
\[
 \mathbf E_{\gamma|q}
  (q+1)\sum_I |w_I|\,|F_{I,\gamma}^q|
     \sum_{\delta':(\gamma,\delta')\in\mathfrak G_{I,q}} |G_{I,\delta'}^q|
 \ \le M_0
  \Big(\sum_{I,\delta}|w_I||F_{I,\delta}^q|^2\Big)^{1/2}
  \Big(\sum_{I,\delta'}|w_I||G_{I,\delta'}^q|^2\Big)^{1/2}.          \tag{6}
\]
此处补无穷就是零；再合 q 的一次 Cauchy 用 (5)，与 (2)、真实候选数共同在软正比例池选一次。不声称对选完后任意指定的 \(\gamma'\) 自动通过。对 \(M_0\le A^{.0212}\) 的有限多预定真实图，可保 (3) 内的对应全有号子和 \(\ll\mathfrak B A^{-.0004}\)。特别每原行令 \(\delta'=-\gamma\) 是准确的**两真实合频相消**，即 modulo q 的整个四钟零差，并非只付两条单 j/s 相等。相反全图的第二组 \(\delta'\) 有 q 个而非 \(M_0\) 个；(3) 带完整 \((q+1)\)、所有真实未抽两钟与未估有号几何，不能由一张很小的目录或 (5) 的平均能量断言已付。

---

### 在放大的真双钟单线里直接估原未抽两钟：真短 ℓ/全单位 t 的有号核、大目录，以及新 n 位的成对响应

沿 clockright_pairline (1)–(6) 的独立 PQR 物理父。此处不是给任意外数据的结论：**限定原真外权** \(w(\ell/P)S/t\)（或在真实 \(u,t\) 上有界定权、对 \(\ell/P\) 有统一可积 Fourier/Sobolev 质量的已分离共同模式），不许另乘依 \(X_t\) 或粗糙 \(\ell\) 的任意 \(W\)。各槽 \(b_i(s,j)\) 仍可为原有界固定表。原 \(\ell\) 是 \(\asymp P<u\) 的全体整数加固定平滑帽，非该区间的素数子集；\(u,r,b\) 保真素，\((u,A)=1,\ t=rb\perp u\)，\(X_t\) 是全部真实单位。上一稿原比较的 ordinary→raw、\(I^*\) 与至少两坏的付款仍只在抽前；余下测试的两槽本原，未测试两槽至多一个在内 s 处非本原。两边/两右图的原实可积质量常数只按原规定使用。

#### 1. 实际二钟有理方向之间的完整原几何核，包含两小素 Ramanujan 的所有孔和交

对一个真实已测有序标签对固定 \(\alpha=v/d=\epsilon_1j_1/s_1+\epsilon_2j_2/s_2\)，其中 \(d=s_1s_2\)、\((v,d)=1\)；未测对固定 \(\xi=v'/d'=\epsilon_3j_3/s_3+\epsilon_4j_4/s_4\)，为清楚即使有一坏也暂写 \(d'=s_3s_4\)，可未约分。两对的原系数 \(\prod b_i^{\epsilon_i}\) 可先保，再于下述**原几何有号和之后**取绝对。八色原真内素互不交使
\[
       K_{\alpha,\xi}=v d'+v'd\ne0:
       \quad \text{对每 }p|d,\quad v d'\ne0(p).
\]
\(K_{\alpha,\xi}\) 为 A 的固定多项式高度。所有原外真素均与两个分母互素（各内外异色；大素 u 也与内素尺度分离）。按 CRT 在同一原父逐项，有
\[
 E(\alpha,\xi)=
  \sum_{u,t}\frac St\,c_t(K_{\alpha,\xi})\,
   \sum_{\ell\in\mathbb Z} w(\ell/P)
     e_u\!\left(-{A K_{\alpha,\xi}\over \ell\,t\, d d'}\right),
   \quad c_t(K)=\sum_{x(t)^*} e_t(Kx).                              \tag{1}
\]
真 \(X_t/u\) 变元仍为单位，\(d d'\) 在 t 内为单位，故 Ramanujan 和只依 K 与 t 的公因子。原真实 \(t=rb\) 两素不同，\(c_{rb}(K)=(r{\bf1}_{r|K}-1)(b{\bf1}_{b|K}-1)\)。给每个已定非零 K，合所有真实 t 的**有权绝对量** \(\sum_t (S/t)|c_t(K)|\lesssim S A^{o(1)}\)：无门至多 \(O(RB)\)，单 r 门先读 K 的除数再付 \(R B\)，单 b 同，双交先取两真因子再付 \(R B\) 亦然。若真 u,t 有原固定颜色/外整数限制，只于此真正正上包缩去；不把 \(r|K\) 与 \(b|K\) 默认为不发生。

对 \(u\nmid K\)，真 \(0<\ell<u\) 不删任何分母零点。Poisson 完成**原短平滑帽**保 \((P/u)\widehat w(hP/u)\)，完整和为
\(\sum_{x\(u\)^*} e_u(hx-AK/(t d d' x))\)。\(h=0\) 给 −1，\(h\ne0\(u\)\) 为一非零系数的经典素数 Kloosterman Weil 界 \(O(\sqrt u)\)，完整 h 包 \((P/u)\sum_h|\widehat w(hP/u)|=O_w(1)\)。这确为每真实 \(u,t\) 的 \(\sqrt N\)，没有把 \(\ell\) 换为可随内槽选择的不光滑权。若 \(u|K\)，按真正非零整数 K 的大素除数选 u，仅 \(A^{o(1)}\) 个，各自用原 \(O(P)\)。因此
\[
       |E(\alpha,\xi)|\lesssim S(N^{3/2}+P)A^{o(1)}
                         \lesssim N^{3/2}S A^{o(1)} .                \tag{2}
\]
(2) 是对真正**完整**几何，非对纤维任意子集的界；标签所附权和所有下面的检测都先于 \(u,\ell,t,X\) 固定。

设 \(q\sim Q_0=A^{-.003}S^4/H^2,\ \gamma=m/n(q)\) 已按前稿合法选取，\(D_\gamma\) 有 \(M_\gamma\ll K_0^2/Q_0\,A^{o(1)}\) 个真正有序测试标签，\(K_0=SH\)（勿与整差 K 混）。原父保 \(q+1\) 而非 1。对每份测试标签若在未测右侧指定一张**全局**有序标签表、长度 \(W\)，可依测试标签乃至已选参数但不依原几何，(2) 后的统一绝对包给
\[
  \frac{(q+1)M_\gamma W\,N^{3/2}S}{\mathfrak B}
      \lesssim W\,{H^2\over\sqrt N S^2} A^{o(1)}
      \le W A^{-.464457+o(1)}.                                      \tag{3}
\]
比如每测试对 \(W\le A^{.4640}\) 个真实右对，未要求它们在 q 同频，甚至可全是前稿未估的普通非共振。与任一 q 合频门的交若仍是这种**全局**标签条件，也由此正包；不将 (2) 应用于取决于 \(u,\ell\) 的 q 目录。

#### 2. 真 n 位与一条新精确互反；测试端自身确实近正交，却不代右端

\(nv-md=q k,\ 0<|k|\ll\sqrt{S^3H/Q_0}\le A^{.089936+o(1)}\)，故 \(q k/d=-m(n)\) 在 n 处是单一真非零模（n,m 真素不同）。对任意原整代表 \(\widetilde X=X+c z\)，\((n,c d)=1\)（n 的尺度 .5766 大于所有原外/内素），真恒等为
\[
 e_c(X v/d)=
    e\!\left({m\widetilde X\over c n}\right)
      e_{cn}\!\left({q\widetilde X\, k\over d}\right).               \tag{4}
\]
确 \(cn\) 的两处分别给 \(e_c(X q k/(n d))\) 与 \(e_n(-m\widetilde X/c)\)，再用 \(e_c(m\widetilde X/n)e_n(m\widetilde X/c)=e(m\widetilde X/(c n))\)。若 \(z\) 另增 1，前因多 \(e_n(m)\)，后因少同一相位；不能把它们当独立叠利。用 \(z=0,0<X<c\) 时首个实指数乘子本身模长是 1、与 1 的差才是 \(O(m/n)\)，但 \(n|X\) 时新空间 n 位可能为零，不套全单位输入。若给未测试另一真实 \(\xi\) 施普通 n Fourier 试验 \(e_n(h\xi)\)，其应匹配 (4) 的新输入 \(-m\) 的是 \(\xi=m(n)\)（尺度 \(1/c\) 可在同一 n 位单位变量中重标）；原两钟的 \(c\) 模相位仍在 (1)。下节直接在原真权上估这个检测与多位推广，**不**假未测试两钟已经无损换成 \(cn\) 的 n 单位原时钟。事实上由于 \(|v'|\ll SH<n,\ (d',n)=1,\ v'\ne0\)（互素 \(s_3,s_4\) 与 \(0<|j_i|<s_i\)），其原 \(\xi(n)\) 从不为零。

同一个 \(\gamma\) 内两个不同测试有理方向 \(v/d,\tilde v/\tilde d\) 的非零交积 \(L'=v\tilde d-\tilde v d=q k'\) 满足 \(0<|k'|\ll S^3H/Q_0\le A^{.179872+o(1)}<\min(u,t)\)。故所有这些方向在每个真 \(u\) 和**整个** \(t=rb\) 上逐个不同；可有单个 r 或 b 整除 \(k'\)，(1) 体现在完整真实单位的交核。特别对测试桶自身，归一正量 \((q+1)\sum_{\cal X}|w_I||F_{I,\gamma}^q|^2/\mathfrak B\lesssim H^2/(S F)\le A^{-.040808+o(1)}\)：同真有理方向先合有限重数，其余沿全 \(X_t\) Parseval 正上界 \(t\sum_{\alpha\in D_\gamma}|a_\alpha|^2\ll t M_\gamma\)，再合 \(O(NP)\) 原 \((u,\ell)\)、全部 \(O(S)\) 个真 t。对**带原 \(X_t^*\) 的精确值**，异方向交可另用 (1),(2) 的真实单孔/无孔与原短 \(\ell\)（此处 \(u\nmid k'\) 自动，双孔亦空），并非捏造局部 r,b 独立。未测试对全 q 外圈的相互作用仍需实估。

#### 3. 对同一选中 q 全宽的实际未测对，按新的 n 输出付款

原有理池可等价地这样选：先在真实 q 素 dyad 取 q，再独立于 q 在固定的 \(m\asymp \sqrt{Q_0 H/S},\ n\asymp N_1:=\sqrt{Q_0 S/H}\) 两个正素 dyad 内均匀取 m,n。各段固定常数保证 \(mn'<Q_0/3\)，原分数不撞，故每 q 的条件分布在该池是真均匀；它与 clockright_pairline 先全 \(\gamma\) 后条件的密度只差软因子。保所有上一稿要求的非负误差、原标签数、两端十矩/已规定 q 图。以下另加一个需要同选的真实正上包。

对于每个 \(m\) 和测试标签 \(\alpha\)，在**尚未抽 q,n 前**指定 \(W_1\) 个 A 固定多项式高度的有号**整数** \(\Theta(m,\alpha)\)，例如 \(m,-m\)、其固定平移或真整数倍。也可用有理 \(a/b\)，只在 \(n\nmid b\) 处检测并按下面真整等另算。这些数可依所写数据与原 dyad，不依几何、q,n 或未抽自由右标签。记 \(T_{qmn}\) 为真实有序测试/未测标签的命中总数，条件是
\[
     q\mid n v-m d,\qquad
     n\mid b v'-a d'\quad \text{for one }a/b\in\Theta(m,\alpha).
\]
固定 \(m,n,\alpha\) 时 \(nv-md\) 为非零真整数（n 素不整除 d）；合 q 最多其除数多枚，真 \(\#q\asymp Q_0A^{-o(1)}\)。这个步骤发生时右端 n 目标还**不涉及 q**，于是平均带的原 \(q+1\) 在此恰抵。下一步固定 \(m,\alpha,\xi,a/b\)，若 \(b v'-a d'\ne0\) 是真多项式高整数，合 n 又仅其除数多枚，须**再除真 \(\#n\asymp N_1 A^{-o(1)}\)**。任一整数目标均无真等，因为未测 pair 的至少一 good 槽上的真素保 \(\xi\) 为非整数。若允许有理目标恰为同一真实 \(\xi=a/b\)，给定它后右侧原标签重数 \(\ll E_+A^{o(1)}\)，\(E_+=A^{.167492}\)：两槽全 good 时其既约分母给四素、各短 j 逐模读；若一坏，先约掉其唯一共内素，剩余分母仍是三枚不同真素、约后短 \(j/e\) 逐模读回，丢去的那一枚真素有至多 \(O(E_+)\) 种。不能对这一真零载体声称 n 的除数节省。因每端原真有序标签总量 \(O(K_0^2 A^{o(1)})\)，由两次实际计数得到
\[
   \mathbf E_{q,m,n}\ [(q+1)T_{qmn}]
        \lesssim W_1 K_0^2 \big(K_0^2/N_1+E_+\big)A^{o(1)}.        \tag{5}
\]
这是实际正出现数，非取一条已调 n 线再假可平均 n。给定每份匹配的固定真标签，(1),(2) 后的几何**有号**上界可统一乘 (5)，故与前稿各正控制共同一次选取，使该已放大图中所有这些实际 n 响应的归一总上包
\[
 \lesssim W_1\left\{\frac{H^4}{\sqrt N\,N_1}
                  +\frac{E_+ H^2}{\sqrt N S^2}\right\}A^{o(1)}
      \le W_1\big(A^{-.034245}+A^{-.296965}\big)A^{o(1)}.           \tag{6}
\]
16 共角的第一项最大 \(-.034244999\ldots\)（严格可改报 \(-.03424\)），第二项由 (3) 真下端 .464457。因而可事前给例如 \(W_1\le A^{.0330}\)，给共同 Markov 与软损后仍可报 \(\mathfrak B A^{-.0010}\)。每张已选图**并非**对事后按 n 自适应的所有 \(\Theta\) 都享此计数。但对于已控制的正标签目录，它与其它不依几何的 q 频门之交直接是同一实际绝对子集，无需两处假独立；带行依赖的新条件则不能沿用 (2)。此真实 n 位输出可对应全部 q 上的普通非共振；本身没有把 \(\asymp n\) 个其余 n 位或全部 \(\asymp q\) 个 q 桶都支付。

## 第一盒：满层真实对角和异谱物理差

### 在新的乘积端正父内给原正行加真整数伸缩：先投几何好频，真实两维短矩阵达各 f 的整二矩

只从 (699′)–(702′) 的原物理单位 \(z=A,\zeta=1\) 父重取充分正上界。这里用 \(b\) 作**辅助整数伸缩**（非内素），\(S=A^{.2430}\)，遍 \(S<b\le2S,(b,w)=1\)。真 \(\gg S\) 个且全部 \(b<p\)。逐 \(b,q,w\) 选
\[
            Q_{b,q}\in[-2w,-w),\qquad b\,Q_{b,q}st=A(w).
\]
在 (701′) 以 \(S_{wr}(wh+bjk,Q_{b,q})\) 替代。真实 \(r=p\) 的 w 因不动，p 原 \(m\mapsto b m\) 是置换，(699′),(700′) 仍逐 q,b 成立。可在该比较上**事前**对 b 作 \(S^{-1}\) 正平均，不增加原零槽代价，也不要求其中某个 b 能同时保任意已截有号图。取 \(M=C_0P^2\) 如前；各端点
\[
    S D K_0< wM\,A^{-.0061+o(1)},\quad
    S K_0>wP\,A^{.0045+o(1)},\quad P/D>A^{.0121+o(1)}
                                                                        \tag{706′}
\]
（用 \(K_0=RH\) 的 .371730 下端及 .372720 上端；放宽软截仍严格）。故真实 \(x=wh+bjk\asymp wM\)，新 X 仍常尺度。以后若另选 \(Q\equiv Q_{b,q}(w), |Q|\asymp w U\)，(699′) 对每一任取的 p 右值都成立，新的经典 \(X\asymp\sqrt U\)，其余独立 b,h 尺未改；这是**另一张**父，多余谱块不能跨父相拼。

#### 1. 真几何分母使每一个左谱表可以先投同一组好 y

以固定非负 \(\Omega\in C_c^\infty((1/2,4))\)、在 \([1,3]\) 上 \(\Omega\ge1\) 大盖原 Fejér \(L_M\(h\)\)，真实几何比较写成 \(\ell^2_h\) 范数 \(\|\Omega(h/M) \mathcal A\(h\)\|_2^2/M\)。\(\mathcal A\) 中所有辅助 r（可以合数）所生 h 频只有单位 \(l/r\pmod1\)，\(r\asymp P\)，因为打开时 \(e_r(hx)\) 且 \((x,r)=1\)。故在 h 的整轴 Fourier 上先投至
\[
 {\cal Y}=\bigcup_{r,l} \{y:\|y-l/r\|\le A^\epsilon/M,\ (l,r)=1\}.
\]
渐近误差任意 A 幂：\(\widehat{\Omega_M}(y)\ll_B M(1+M\|y\|)^{-B}\)，所有真实几何项连 r, j,k,q,b 及 \(|Q|\) 等为固定多项式，\(\Omega_M\(h\)=\Omega(h/M)\)。先对**整个线性几何幅**作同一正交投影 \(P_{\cal Y}\)，再以同样的线性算子作用于它的 Kuznetsov 等式；不能假定单个新形式本身已支在 \({\cal Y}\)。此父的正上包在软尾内可以是投后整幅，无须估各谱振幅在坏 y 的范。

按 (702′) 的共同 Mellin（长右时提出 \(X^{-1}\)），真实 \(Q\) 实标量留在右端。每个固定谱形式/模式的左系数可写为整轴序列
\[
 F_f\(x\)={\bf1}_{x>0,(x,w)=1}\,\varphi(x/(wM))\,(x/(wM))^{-(1+i\tau)/2}\lambda_f\(x\)
\]
或相应连续序列，\(\varphi\) 固定紧支、在全部实际 \(h,j,k,b\) 的使用处等于 1。O(1) 实模式项的光滑外 f 因与 \(Q\) 无关；精确导子全层时确为真 Hecke \(\lambda_f\)，\(\sum_x|F_f\(x\)|^2\lesssim wM\) 由 (677′) 的 uniform RS，允许各固定多项式谱窗。原 \(k/(tH)\) 实依赖及 t 的外值按 (602′) 的共同实模式分离；此原单模的 \(V(e/L)\) 与 q 无关，原 \(s,t\) 真素和允许的外标量仍保。对每个真实 b,q 的 h 振幅先有 \(P_{\cal Y}(\Omega_M\(h\) B\(h\))\)；由频侧卷积和 \(\|\widehat{\Omega_M}\|_{L^1(\mathbb T)}\lesssim1\) 得
\[
     \|P_{\cal Y}(\Omega_M B)\|_2\lesssim
        \|\mathbf1_{{\cal Y}'}\widehat B\|_2+A^{-C_1}\|B\|_2 ,
\]
其中 \({\cal Y}'\) 仅把宽度改 \(2 A^\epsilon/M\)，\(C_1\) 任大。严格先把左 \(F_f\) 截在共同实 \(x/(wM)\) 盒，故 \(B\) 为有限 h 表；这一步只在去掉 h 平滑前取 \(F_f(wh+bjk)\)，不把其实际 h 窗生硬移进每一 j 不同的算术相位。若估完整异谱图，保原 \(P_{\cal Y}\) 和 \(\Omega_M\) 到边上，下面只在每侧所需正二范上用该不等式，绝非逐项替换有号交。

#### 2. 两次真正的加性大筛，\(\zeta=1\) 真 (602′) 比逐 e 多省 L

去右端 \(F_f(Q)\)（单态点态或下面同一真 q 的长右均值），令 \(Z_f(b,q,h)\) 为余下的左幅，包括 \(e,k,j\) 和同一 \(P_{\cal Y}\Omega_M\)，不含前乘 \(w\sqrt P/X\) 与 \(h_f\)。对任一 \(y\in{\cal Y}'\) 定 \(B_{b,k}(y)=\sum_j\alpha_j\sum_h F_f(wh+bkj)e(-hy)\)。在同一父和上面那一公共实模式中 \(g=e k\ne0\) 为有号整数，\(|g|\lesssim L K_0\asymp R^2\)。合系数 \(\gamma_g=\sum_{ek=g}V(e/L)\,W_1(k/K_0) B_{b,k}(y)\) 以真整数除数 Cauchy 得 \(\sum|\gamma_g|^2\lesssim L\sum_k |B_{b,k}(y)|^2\)；不需把 e 与 k 互素。各 \(\bar s/t\) 真实既约、两真分母混合间距 \(\gg R^{-2}\)；给定分数 t 可读、\(\bar s(t)\) 定 s 只有 O(1) 份。所以真 q 合仅
\[
 \frac1{R^2}\sum_q|\sum_{g}\gamma_g e_t(g\bar s)|^2
       \lesssim L\sum_k |B_{b,k}(y)|^2 .
\]
如实模式只给任意 \(V_{q,e}\) 而不具 (602′) 的共同表，则只能用 (703′) 的 \(L^2\)；本稿明确采用原 (600′)–(602′)。

对 \(m=b k\) 合正二范，仅除数多同一个非零 m 的表示。原 j 保 \((j,w)=1,0<|j|\lesssim D\)。在每个给定 y 的**恰** h Fourier（约定 \(\widehat F(\theta)=\sum_x F\(x\)e(-x\theta)\)），
\[
 B_{b,k}(y)=\frac1w\sum_{a(w)}\widehat F_f((a+y)/w)
                   \sum_j\alpha_j e(mj(a+y)/w).
\]
对于同 j、不同 a，两频间距至少 \(1/w\)；对不同 j,j′，若 \(|y-l/r|\le2 A^\epsilon/M\)，则 \(0<|j-j'|<r,(l,r)=1\) 使
\(\|(j-j')y\|\ge 1/r-O(D A^{O(\epsilon)}/M)\gg1/P\)。
因此**整整** \((j,a)\) 真实列的圆间距 \(\gg1/(wP)\)，无碰撞。用 \(|m|\lesssim S K_0\) 的实际足长整数二范及 (706′)，再在 y 积分：
\[
 \begin{aligned}
  \int_{{\cal Y}'}\sum_{b,k}|B_{b,k}(y)|^2dy
   &\lesssim \frac{S K_0+wP}{w^2}\|\alpha\|_2^2
       \int_0^1\sum_{a(w)}|\widehat F_f((a+y)/w)|^2dy\\
   &=O\big((S K_0/w) R\|F_f\|_2^2\big)
    \lesssim S K_0 R M .
 \end{aligned}
\]
合上真 \(L\)、\(L K_0=R^2\)、\(S\gg1\) 及 \(\#\{b:(b,w)=1\}\asymp S\)，得整幅无右因的
\[
       \frac1{S R^2 M}\sum_{b,q,h}|Z_f(b,q,h)|^2\lesssim R^3.       \tag{707′}
\]
这是对原每 f 的全部真 j,k 短表、两实素 \(s,t\) 的实际二次上界，不是给任意稠密谱态的相互独立性。谱尾、实帽外因及上述局部 Fourier 增宽在正范统一恢复；Cauchy/Parseval 任一步均未省第二个 w。

#### 3. 常窗能到哪里

在 (702′) 类型 \(U=1,X\asymp1,T=A^\epsilon\) 的**新伸缩父**，每个真满层 \(f\) 有 \(h_f\lesssim1/w,\ \sum h_f\lesssim A^{o(1)}\)；严格对每 \(b,q\) 的真实右系数 \(|\lambda_f(Q_{b,q})|\lesssim w^{7/64}\)。仅以绝对上界，整个 full-w 自配的原相对平方
\[
   \lesssim (H^2R/C)\,w^{14/64}\le A^{+.012252+o(1)}.             \tag{708′}
\]
所以常窗全自配**未**由此付；确可付每行 \( |\lambda_f(Q_{b,q})|\le A^{.031}\) 的自配正子表，原相对 \(\le A^{-.002335+o(1)}\)（先在正平方上放掉该掩码再用 (707′)）；或任意事前固定每 w 只取 \(\le A^{.166}\) 个完整真形式的**整个 signed 子振幅**：两份实际谐权、每 w 真全谱根三角上界取 \(M_f^2/w^2\)，相对 \(\le A^{.012252+2(.166)-.349765+o(1)}<A^{-.0055+o(1)}\)。没有把这种父说成任意依 q 变化的同人数谱池。右值平均、满层异谱须在同一父继续估。

---

### 双向不同长度的真父：合原真实 Q 进程的 Rankin 相关，付完整 shifted 全新谱自配与大度近谱异形图

接 (706′),(707′) 的辅助 \(b\sim S=A^{.243},(b,w)=1\) 和原 \(h\sim M=C_0P^2\) 真实好频投影。**另从同一物理正定点重开一父**：给每真 \(q=(s,t),b,w\) 与固定原右单位类 \(Q_*=-A/(bst)(w)\)，取所有正 \(Q\equiv Q_*(w), Q\asymp wU\)，Kloosterman 右输入为 \(-Q\)。\(U=A^{B_0}\) 为任意足够大的**固定幂**。给定光滑非负 \(W_Q(Q/(wU))\)（积分取 1、支于 \((1,2)\)），每一单位类总权 \(U+O_C(U^{-C})\)，故 \(U^{-1}\) 正平均在 (699′),(700′) 下可直接使用（可先逐类归一再放回，附加误差任意幂）。原 p、w 单位门、原 q,h,j,k 权未变。这个选法同 (668′) 的纯长右比较不同：这里左端真 \(x=wh+bjk\) 及好 h 频还在，且右端不含 k。

现在 \(\mathfrak X\asymp\sqrt U,\ T=A^\epsilon\sqrt U\)。取真实 \(\Re v=1\) Mellin 对各侧先提 \(1/\mathfrak X\)，其余为 \(Q/(wU)\) 和 \(x/(wM)\) 的**两个独立单边复幂**、单个有界谱乘子 \(m_f(v)\)，权的 L¹ 及任固定阶多项式加权 L¹ 有界。真实普通谱 \( |\kappa_f|\le T\)，外段由 ODE 任意幂小；\(\mathfrak X\gg1\) 时所有可能例外在这异号比较里 \(K_{2i\kappa}(x_0)\ll e^{-x_0/2}\) 于真测试 \(x_0\asymp\sqrt U\)。稠密自配/异谱结论只指各 \(L^2\) 归一的**exact level \(w\)、平凡中心特征**正交 Hecke 基。即使新父的低层另未报，下面全新谱块本身是该父的一项真实结果，不借旧状态称只余单项。

#### 1. 真单位进程的二次 Dirichlet 相关，对每个固定 \(b,q,w\) 一致

设 \(f,g\) 为两真形式，\(\Delta=|\kappa_f-\kappa_g|\)，谱参数取非负绝对值。给任两端 Mellin 实模式，\(Q\)-因合为光滑 \(W(Q/(wU))\) 乘相应复幂（同侧实部的有界 \(Q/(wU)\) 因也吸入 \(\operatorname{supp}W\subset(1,2)\)）；其 Mellin Sobolev 常数只增该两频的固定次多项式。令 \(Y=wU,\ (a,w)=1\)，
\[
 {\cal R}_{f,g}(a)=U^{-1}\!\!\sum_{\substack{Q\ge1\\Q\equiv a(w)}}
                 W(Q/Y)\lambda_f(Q)\overline{\lambda_g(Q)} .
\]
若 \(f=g\)，有 \(|{\cal R}_{f,f}(a)|\lesssim1\)。若 \(f\ne g\)，有
\[
 |{\cal R}_{f,g}(a)|
     \lesssim w^{C_1} U^{-1/4+\epsilon}(1+\Delta)^{1/2},            \tag{709′}
\]
\(C_1\) 为绝对固定常数（例如可宽取 12，或从下面各固定阶 conductor 界后再固定）。完全**逐单位 a、逐真 f,g**，不凭任何真 q 的均匀分布。允许上述两端实频的可积损。

证明：按 \(\varphi(w)^{-1}\sum_{\chi(w)}\bar\chi(a)\chi(Q)\) 展。每个 \(\chi\) 以本原导子 \(\chi^\#\mid w\) 对应。好素真 Euler 恒等
\[
 \sum_{(Q,w)=1} \lambda_f(Q)\overline{\lambda_g(Q)}\chi^\#(Q)Q^{-s}
 =
 \frac{L^{(w)}(s,\pi_f\times(\widetilde\pi_g\otimes\chi^\#))}
      {L^{(w)}(2s,(\chi^\#)^2)}.                                   \tag{710′}
\]
每个好素由两组 Satake 参数的 Cauchy 二变量恒等，或 \(\sum_{j\ge0}\lambda_f(\rho^j)\overline{\lambda_g(\rho^j)}x^j=(1-x^2)\prod_{\alpha,\beta}(1-\alpha\bar\beta x)^{-1}\)，取 \(x=\chi(\rho)\rho^{-s}\)。分母在 \(\Re s\ge1/2+\epsilon\) 的倒数绝对有界（\(\zeta(1+2\epsilon)\) 常数）；所有 \(\rho\mid w\) 的坏因子明确**在分子分母皆去掉**。完成分子时每个坏素的除 Euler 多项式以有限素局部参数/标准纯度弱界在此带 \(\ll w^{O(1)}\)（实谱原中心特征及方自由 Steinberg；也可按固定秩局部界留任一绝对层幂）。在 \(\Re s=1\) 的主极点处，去这些因子的损为软：真 \(\rho\) 的原自 Rankin Steinberg 因子各 Satake 特征模至多 1，\(\prod_{\rho\mid w}(1+1/\rho)^{4}\) 有界；分母同理。

由 [Humphries–Thorner，§3 尤其 (3.12) 及其后凸性](https://arxiv.org/pdf/2103.05634) 的 Rankin--Selberg 延拓、函数方程、极点与 convexity，\(\Re s=1/2+\epsilon\) 时分子经坏因修复后的大小为
\[
      \ll w^{O(1)}(1+|\Im s|)^{O(1)}
          (1+\kappa_f+\kappa_g)^{1/2+\epsilon}(1+\Delta)^{1/2+\epsilon}.
\]
这里**不能**对两份大实 Maass 参数各取一个盲乘导子：无穷处张量参数是四个 \(i(\pm\kappa_f\pm\kappa_g)\) 加有界奇偶常数；对偶共轭仅重排。故无穷 conductor 为
\(\ll (1+|\Im s|)^4(1+\kappa_f+\kappa_g)^2(1+\Delta)^2\)。有限 conductor 是 \(w^{O(1)}\)，全坏素只有 \(w=\xi u\) 的两枚大素，两个 Steinberg 的 Weil–Deligne 参数是非分歧扭转的 special，\(\chi^\#\) 在每个至多 tame conductor 一。取 Dirichlet Mellin 轮廓从右移到 \(1/2+\epsilon\)，吞 \(\widehat W\) 的衰减与平移，除 U 后价为 \(Y^{1/2+\epsilon}/U\) 乘上界，所以正得 (709′) 的 \(U^{-1/4+O(\epsilon)}\)；改记软 epsilon。各角色误差除 \(\varphi(w)\) 后合**只一次**。

真非平凡 \(\chi^\#\) 必在某一 \(\rho\mid w\) ramified。两份 exact 新形式在这素均为非分歧角色扭 Steinberg：平凡中心特征与局部导子指数 1 排除两个 ramified principal-series 字符或 supercuspidal。非平凡 ramified 角色扭后导子指数 2（special 的二维 Weil 限制在 inertia 非平凡，tame 时已无不动向量），不可能和另一份原导子 1 的表示同构。因此**没有**非平凡自扭或互扭极点。中心字符在正实标量归一，潜在 \(|\det|^{it_0}\) twist 的极点也只能 \(t_0=0\)。真 \(\chi=1\) 由强重数一和新基，只有 \(f=g\) 才有简单极点；不同独立形式虽可同 \(\kappa\) 仍无极。该单主角色残数 \(\ll A^{o(1)}\)（同上文 (3.12) 在 1 的自 RS 残数，含刚说明的坏因），故 \(Y/(U\varphi(w))\ll1\) 给 (709′) 前 self 界。取 \(B_0\) 大使 \(w^{C_1} U^{-1/4+\epsilon}\ll1\)；绝不把 \(\varphi(w)\) 再用于所有误差。

#### 2. 回同一个真实正母和不同形式的有号图

同 (706′),(707′)，先在**整几何振幅**投同一 \({\cal Y}\)。此后仍有真正 \(Q\) 平滑均值；\({\cal Y}\)、h 平滑及左来源井然独立于选择的 \(Q\)。单侧完整左幅记为 \(Z_{f,v}(b,q,h)\)（v 为 Mellin 模态，勿混真实 Q 枚举），按 (707′) 的合 \(b,q,h\) 平方每 f 一致 \(\lesssim R^3\)。有
\[
          \sum_{|\kappa_f|\le T}^{\rm exact\ w} h_f^2
                  \lesssim T^2/w
\]
（只用一次 (687′) 的逐 \(h_f\ll1/w\)，另为通常的标准初始谱密度二范）。在 signed 谱图中，**先**展开两端独立可积实模 \(v,v'\)，保 \(\overline{Z_{g,v'}}\) 与同 Q 乘积；对每真固定 \(b,q,h,w,v,v'\) 才用 (709′)。因真实右平滑 \(W(Q/Y)(Q/Y)^{i(\Im v'-\Im v)/2}\) 只增可积固定阶频权，没有对有号边和先用正范 Minkowski。图可按固定的 \(w,b,q,h\) 选而不能依 \(Q\)（亦可在做后续正二范 Cauchy 的实际 h Fourier坐标选择同一图，但不得移回称 h 物理图）。对每侧 \(\sum_{b,q,h,f}h_f^2|Z_{f,v}|^2\) 才使用正 (707′)；根范积分恢复共同外模。原谱乘子模 \(\lesssim1\)，包含 \(\kappa\) 与单 Mellin 变量，不含实际 Q。

于是原归一的整自配、及未含自配的任一实际异形式图 \(\mathfrak G\) 分别满足
\[
 \begin{aligned}
  \mathrm{self}/\mathcal B
      &\lesssim H^2R/C \ \le A^{-.064335+o(1)},\\
 |\mathrm{cross}(\mathfrak G)|/\mathcal B
      &\lesssim (H^2R/C)\,
        \deg(\mathfrak G)\,w^{C_1}U^{-1/4+\epsilon}
                (1+\Delta_{\max})^{1/2}.                            \tag{711′}
 \end{aligned}
\]
第二行双向度的最大值**仅一次**：边两端 \(h_f |Z_f|\) 与 \(h_g|Z'_g|\) 用 Schur/Cauchy；每个真实谱对在先做的同 \(Q\) 平滑均值具有相同的实际进程。第一行原 \(w^2P/\mathfrak X^2\) 乘 \(R^3T^2/w\lesssim R^3U/w\)，真 \(T^2/\mathfrak X^2\) 正抵**一次**，无完整谱多余一份 \(T^2\)。两者都在原完整真 \(\sum_c cR^2\) 标尺。特别 \(\Delta_{\max}\le U^{1/8}, \deg_{\rm in,out}\le U^{1/8}\) 时有 \(w^{C_1}U^{-1/16+O(\epsilon)}\) 的乘因；取固定 \(B_0\gg C_1\)（如 \(B_0>100(C_1+1)\)）即真负。可含任意相同特征值不同形式，或真实全度很大的异形式配对图，但**不**假全部宽 \(U^{1/8}\) 窗的真实邻数自动 \(\le U^{1/8}\)；一般高密度不同形式仍开。也没有把本稿长右父的付款搬回 (708′) 常窗。

---

### 新真实谱父：在 h 两端保同一大素的非零类，完整物理 x 等位全付；真正异比谱对只在实际整除的辅助素出现

只取 (699′)–(702′) 的共同真单位 \(z=A,\zeta=1\) 正物理定点，不沿用原 (698′) 的小乘积有号图。本稿另起同一原定点的充分上界。记 \(p\sim P,\ w=\xi u,\ q=(s,t)\) 真素，\(\mathcal B=\sum_{c=pw}cR^2\)，\(0<|j|\ll D,\ 0<|k|\ll K_0=RH,\ (jk,w)=1,\ L=R/H\)，\(\|\alpha\|_2^2\lesssim R,\ \|\beta_{q,\cdot}\|_2^2\lesssim R^2\) 为 (602′),(706′) 的**真原帽**。辅助 \(b\sim S=A^{.243},(b,w)=1\) 仍在。另引真素 \(\ell\in[B,2B]\)，例如 \(B=A^{.30}\)，更一般可取任何预定固定幂 \(B>P A^{.005}\)，且该档和 \(w=\xi u\) 两素分离；真素共有 \(\asymp B/\log B\) 个。两个辅助量不同，\(\ell\) 也绝不是 \(q,p,\xi,u\)。取共同 \(M\asymp C_0 BP^2\)、\(U=A^{B_0}\) 足够长；对每真 \(w,q,b,\ell\) 右端为所有正整数 \(Q\sim wU,\ Q\equiv -A/(\ell b st)\ (w)\)，作与 (709′) 相同的真实光滑正进程平均。谱式对应几何 \(S_{wr}(x,-Q),\ x=wh+\ell b j k\)。真 \(p\) 的 \(w\) 核保持，\(m\mapsto \ell b m\) 在 \(p\) 只是置换，无论 \(p\mid Q\) 与否均用 (699′)；\(p\mid k\) 的任意新增零槽由 (700′) 完整平方及原 \( |S_*|^2/(p-1)\) 一次补偿，并非新增 h 的 DC。照原窄 \(r/P\in[a,b_1]\), \(0<a<b_1<2a\)，覆盖每真实 p 档；允许复合 r 与 w 共因。所有 \(r\ll P<\ell\)。

#### 1. 分母、完整 \(\ell\)-周期 Fourier 投影和实际的 Bessel 尺

正整数 \(h\in[M/2,4M]\) 取 \(\Omega(h/M)\) 如 (706′)，并乘 \(\mathbf1_{\ell\nmid h}\)。打开几何 \(\sum_r g(r/P)(r/P)^{i\tau_0}S_{wr}(wh+\ell b jk,-Q)/\sqrt r\) 后，h 的原频均是 \(v/r\), \((v,r)=1\)，包括所有辅助合数。\(1_{\ell\nmid h}\) 的离散 Fourier 为 \(1-1/\ell\) 在零格，余 \(-1/\ell\)，总绝对和 \(\le2\)。所有真实新频
\[
             v/r+d/\ell\pmod 1,\quad d(\ell)
\]
在同 \(r\) 由 CRT 唯一读出两类，跨 \(r\) 则约分分母剥去可能的一份 \(\ell\) 恰为 \(r\)；相距 \(\gg1/(B P^2)\)，因为差的分母整除 \(\ell rr'\)，不是 \(\ell^2 rr'\)。故 \(M=C_0 BP^2\) 取绝对大常数后，离散 Fejér/行和下界 (666′)–(667′) 可逐 \(\tau_0\) 用在新频；每个原真 p 组的**整能量**只乘 \((1-1/\ell)^2+(\ell-1)/\ell^2=1-1/\ell\)。\((r/P)^{i\tau_0}\) 于每组同一模一因子，绝不调制原 \(j,k\)。故原物理父可由这个新增 \(\ell\) 正平均的父上包，常数一致。再像 (706′) 先在**整几何幅**投
\[
   {\cal Y}_\ell=\bigcup_{r,v,d}\{y:\|y-v/r-d/\ell\|\le A^\epsilon/M\}.       \tag{712′}
\]
\(\widehat\Omega_M\) 软尾与固定多项式总项数给任意小误差；全组 d 必留，所以 \(\mathbf1_{{\cal Y}_\ell}(y+1/\ell)=\mathbf1_{{\cal Y}_\ell}(y)\) 严格。再将**同一线性投影**作用于完整 Kuznetsov 等式，不说每一个 f 自身支在好频。对投后平方，下游准确的 h 核是
\[
 \Omega_h\overline{\Omega_{h'}}{\bf1}_{\ell\nmid hh'}
       \int_{{\cal Y}_\ell}e((h-h')y)\,dy,\qquad \ell\mid h-h';
                                                                        \tag{713′}
\]
最后条件在左边精确自带，否则积分为零；并非只限差小。 \(x>0,\ (x,w)=1,\ x\asymp wM\) 对所有 \(j,k\) 符号一致，因为 (706′) 的 \(SDK_0\ll wP^2 A^{-.0061}\)，乘 \(\ell\) 后仍成立。新 \(X=4\pi\sqrt{Qx}/(wP)\asymp\sqrt{BU}\)，\(T=A^\epsilon\sqrt{BU}\)。\(M\)、\(\sqrt{BU}\) 为跨 \(\ell\) 共同尺度而非逐 \(\ell\) 重配 f 基或图。

#### 2. 每个 \(\ell\)、每个满层普通 f 的真全左范一律 \(R^3\)

(707′) 继续成立，且没有每 \(\ell\) 盲乘 \(\ell\) 的税：频投前的 \(1_{\ell\nmid h}\) 与 \(P_{{\cal Y}_\ell}\) **交换**（平移 \(d/\ell\) 不改集合），故在所需正二范中可缩掉此门。频侧 \(\Omega\) 卷积仅将 (712′) 加倍加宽，L¹ 有界。固定 \(\ell\) 与可积实模式，真实 \(k/(tH)\) 分离如 (602′)，原 \(V(e/L)\) 共用，对 \(ek\) 除数和真 \(\bar s/t\) 做 (707′) 的第一大筛仅一份 \(L\)。在第二大筛前
\[
 \sum_{j,h}\alpha_j F_f(wh+\ell bkj)e(-hy)
 =w^{-1}\sum_{a(w),j}\widehat F_f((a+y)/w)\,\alpha_j\,
                         e\!\left(bk\,j(\ell a+\ell y)/w\right).
\]
\(\ell a\) 置换 \(\bmod w\)，但保 \(\widehat F_f\) 的原 a 型。对同 j 不同 a 圆距 \(\ge1/w\)，不同 j 以
\(\ell y=\ell v/r+d+O(\ell A^\epsilon/M)\)，\((\ell v,r)=1,\ 0<|j-j'|<r\)，
\(D\ell A^\epsilon/M\ll1/P\)，得圆距 \(\gg1/(wP)\)。对**同一个固定 y** 的 \(m=bk\), \(|m|\ll SK_0,\ SK_0>wP A^{.0045}\) 原大筛，最后在 y 积分仍 \(\int\sum_a|\widehat F_f((a+y)/w)|^2dy=w\|F_f\|_2^2\)，无 \(\ell\) 因。原 \(F_f\(x\)\) 含 x 真完备实窗及 \(x/(wM)\) 的单实复幂，RS 给 \(\|F_f\|_2^2\lesssim wM\)（谱、层、所有长度均为 A 的预定幂，如 (677′)）。令 \(Z_{f,\ell,v}\) 为左端投后的真实表，包括这个 mask、无右 Hecke 因，v 为实际 Mellin 模式，则
\[
        \frac{1}{S R^2 M}\sum_{b,q,h}|Z_{f,\ell,v}(b,q,h)|^2
                  \lesssim R^3.                                      \tag{714′}
\]
这里还可在 h 对偶坐标 y 上记相同的范。对每实频、每 f 与每 \(\ell\) 一致，不是先取 \(\ell\) 平均的抽样结论；也未取带号图的单侧 Minkowski。 \(\|\alpha\|_2^2\lesssim R\) 须是原真实 \(b_{u,rw}\) 于 (594′) 的共同可积实分离后使用到的 \(u\) 模式，不给随 \(q\) 任取的表。

#### 3. 真实 \(x=x'\) 在全谱上先整组逆回几何，净付；这是所有谱种的合计，不是把它们逐块点态压小

任一步都可在完整，暂未切出 exact 新谱的 Kuznetsov 往返中，将同一正平方里**两端实际的整数 x 相同**的总项，写成按 x 的正平方之和。精确地，对每个 \(w,\ell,b,q,Q,\tau_0\)，令
\[
 U_x\(h\)=\Omega_h{\bf1}_{\ell\nmid h}
    \sum_{j,k:\,wh+\ell bj k=x}\alpha_j\beta_{q,k}
    \sum_{r\ge1}\frac{g(r/P)(r/P)^{i\tau_0}}{\sqrt r}S_{wr}(x,-Q).
\]
这正是原完整谱表示的 x 单列逆变换；若原 \(b_{u,rw}(j)\) 的实模式未先分，各真 r 处用原 \(\alpha_{r,j}\) 并在相应定 r 步使用其二范。(713′) 所有 \(x=x'\) 的贡献恰是 \(\sum_x\|P_{{\cal Y}_\ell}U_x\|^2/M\)。对这些**完整正平方**缩掉投影和 \(\ell\nmid h\)，全 h Parseval 此时只取同 h；\(x\) 同且 h 同迫原真 \(n=jk=j'k'\)。每非零带号 n 只除数多 \((j,k)\)，不丢原 \(\beta_{q,k}\) 短 Fourier 和的二次。对同一真 \(\tau_0\) 作下节的 (691′) 正平均，\(r\ne r'\) 的 \(|\log r-\log r'|\gg1/P\) 故任意幂小（未截 \(\omega\) 时严格零），全几何项数预定多项式；这一步不依 \(H_0\) 增大而差。每一真实 \(x,Q\) 的剩余由经典 Weil
\[
   \sum_{r\asymp P}\frac{|S_{wr}(x,-Q)|^2}{r}
            \lesssim w\sum_{r\asymp P}(r,Q)\lesssim wP.
\]
\((xQ,w)=1\)，故局部 gcd 至多 \((r,Q)\)；给定 \(d\mid Q,\ d\le O(P)\)，\(d(1+P/d)\ll P\)，真 \(Q\) 非零且 \(\tau(Q)\lesssim1\)。若 \(\alpha_{r,j}\) 依 r，则在各真实 \(r\) 对 n 作除数 Cauchy、合 \(j,k\) 得 \(\|\alpha_r\|_2^2\|\beta_q\|_2^2\lesssim R^3\)，再合 \((r,Q)\)，完全同界。于是对原所有 \(q,c\) 和真正外权
\[
       \mathrm{whole\ spectral\ sum}(x=x')/\mathcal B
                       \ \lesssim H^2 R/C \le A^{-.064335+o(1)}.       \tag{715′}
\]
这里 \(wP R^3\) 是未乘 \(H^2/(wt^2)\) 和原比值前的每 \(w,q\) 真谱/几何标尺。该 (715′) 允许在整个新有号父中拿掉全部 x 对角；**它并不推出**任意已挑的谱图、甚至只取 exact f,g 的同 x 项有同一个上界。去掉 x 等位后只余全谱各交之 x 异位，下节在其真 ordinary exact–exact 部分给整图估计；并不据此前后两个不同正上界拼合全题。

#### 4. 独立 r 模相位：任一真实非一有理比只容素除数级 \(\ell\)，稠密边中的归一

取 \(H_0\gg(wM)^2 A^\epsilon\) 为预定幂，再取 \(B_0\) 大得 \(X\gg H_0^{12} A^2\)。用与 (691′) 完全相同的正 Schwartz 平均和软截归一。 (692′),(693′) 在这个真实 \(x,Q\)、测试 \(g(r/P)(r/P)^{i\tau_0}\) 上原样适用；极小实谱/例外 K 衰减，普通仅 \(c X<\kappa_f<T\)。整谱误差所需多项式总量可逐真实 \((x,Q)\) 用单系数谱大筛 \((T^2+x/w)^{1/2}(T^2+Q/w)^{1/2}\)，实际有限 \(\Omega\) 支、(713′) 的每个 Fourier 核绝对值又至多 1。选 Stirling 阶数后误差任意幂，亦足以给任一先验边选择；不在 h 无限软卷积下假紧支。两端主部相位在真正相同 Q，\(\ell,b,q,w\) 上给必要条件
\[
       \Big|\tfrac12\log(x/x')-\log(\kappa_f/\kappa_g)\Big|
                        \le H_0^{-1}. 
\]
原模权非依 \(\tau_0\)。因此对每真 \(w\) 的任意固定有序普通谱对 \((f,g)\)，\(x,x'\asymp wM\) 全共同区间内，至多一个既约正数 \(a/d\) 可解（两个比对数距 \(\gg(wM)^{-2}\)）。若无解则整边可忽略；若有 \(a/d\ne1\)，**整条边**在 (713′) 只可能有 \(\ell\mid a-d\)：真实 \(x\equiv wh\equiv wh'\equiv x'\ne0(\ell)\)，且 \(x/x'=a/d\) 使分子分母和真共同倍数全在 \(\ell\) 单位。\(a-d\) 是由共同尺度、w 和真 f,g 的谱比确定的非零多项式大小整数，**事前与实际抽的 \(\ell,b,q,Q,h\) 均无关**。真 \(\ell\) 的总数 \(\le\tau(|a-d|)\lesssim1\)，不是先验每个 \(\ell\) 候选谱的等密性。

设 \(\Gamma(w)\) 事前选的两向度至多 \(D_*\) 的有向谱图，不能随 \(\ell,b,q,Q,h,\tau_0\) 换图；先立图再取其实际真非一比（无解整边可略）。也可由预先给定的共同图作按 \(\ell\) 细化，只要边在兼容 \(\ell\) 上是**整边**，不依 \(h,Q\) 任切。对上述整边全谱式，在所有不兼容 \(\ell\) 上的有号 \(\tau_0\)-平均原样为任意小。对兼容 \(\ell\) 上则**不把**依 x 的比筛塞入任何大筛：该固定 \(f,g\) 的整边，事后用尚未项切的真正 Mellin 表估。固定 \(\tau_0\) 开左右独立实频 \(i v,i v'\) 后换两侧 \(v\mapsto v-\tau_0,\ v'\mapsto v'-\tau_0\)（同号平移），原 \(g\) 的可积包络不动；两端右 \(Q/Y\) 的合复幂只依 \(v-v'\)，没有 \(H_0^{C}\) 的 Rankin 凸性税。单侧 \(x/(wM)\) 带 \(v-\tau_0\) 的幂只进入 (714′) 的真实 \(F_f\) 二范。真 \(\Re=1\) Gamma 仍一致有界，每侧实际 \(1/X\)。对每固定 \(w,\ell,b,q\) 的同一真实进程在取 \(Q\) 的**有号边和后**用 (709′)，或右自配二矩的 Cauchy；现在 \(\kappa\sim\sqrt{BU}\)，故在 \(\Delta_{f,g}=|\kappa_f-\kappa_g|\) 时边核界是
\[
  F_*=\min\left(1,\ w^{C_1} B^{1/4} U^{-1/4+\epsilon}
                             (1+\Delta_{\max})^{1/2}\right).
\]
确切 finite-conductor、诱导角色、无非平凡互扭如 (710′)；自配取 1 的条件为 \(U\) 足够大吸掉 \(w^{C_1} B^{1/4}\)。两谱形式是 exact-level 平凡中心字符的 \(L^2\) 归一新基。每个固定 \(\ell,f,g\) 用 (714′) 两份在共同 \(b,q,h\) 上 Cauchy 得 \(O(R^3 h_fh_g)\)；因此合**每对真正除数个** \(\ell\) 后可逐对抽一次 \(1/\#\{\ell\}\lesssim B^{-1}\)。这不是从任意按 \(\ell\) 集中的平均能量按基数除 B。最后
\(\sum_{(f,g)\in\Gamma}h_fh_g\le D_*\sum_f h_f^2\lesssim D_* T^2/w\)，所有 \(\ell\) 共享同一 \(T\) 上包。用 \(w^2P/X^2\) 原外因，\(T^2/X^2\lesssim1\) **一次**，得
\[
 \frac{|\mathrm{cross}^{\rm exact}_{\Gamma,\ \text{unique }a/d\ne1}|}{\mathcal B}
       \ \lesssim\ \frac{H^2R}{C}\ \frac{D_*}{B}\ F_* .             \tag{716′}
\]
例 \(B=A^{.30}\)，完全不限制 \(\Delta\)，可付任何事前每端度 \(\le A^{.363}\) 的真图中全部非一比，原最坏 \(-.064335+.363-.300=-.001335\)，安全 .001；亦可用直接共同 \(h_fh_g\) 的有权边总数替度。这里是**这张**新父的 \(\ell\) 平均，未把旧短父故意改计谱数。真实满层谱大约有层与 \(BU\) 的额外规模，不能说全图低度。比例 1 的跨不同谱种已在 (715′) 以全谱合计，不获任意局部子图权；剩下的主问题仍为高密度不同本征态在真正异 x 处的有号交。

(715′) 的“完整谱”在本 ((x,-Q)) 异号 Kuznetsov 是所有 cusps 的连续 Eisenstein、所有离散旧升和满层（含可能例外）一道；没有同号公式才有的 holomorphic 一项。只有把这份完整谱合起来，才能按每个真实 x 逆回同一几何和。

---

### 同一 (712′) 父的两种范数：整连续与一层，另在 x 直接和中付两中间层并归回 exact 的整个同 x 平方

沿用 (712′)–(716′) **原先同一张** \(B=A^{.300}, M=C_0BP^2,\ X^2\asymp BU,\ T=A^\epsilon X\) 的父，实际 \(\ell,b,q=(s,t),Q,h,j,k,\tau_0\) 与 \(P_{{\cal Y}_\ell}\Omega_M{\bf1}_{\ell\nmid h}\) 均不改；真 \(\ell b st\,Q=-A(w),\ \zeta=1\)。从现在起“带 x 标签的范”是将每个实际整数 \(x=wh+\ell b j k\) 的列单独求同一投影后、在**另一个正交直接和** \(\sum_x\|\cdot\|^2\) 中求范；它不由未着色幅的范单调控制。

记 \(d\in\{1,\xi,u,w\},\ m=w/d\) 为真实新层及旧抬因子，\(h_f^{(d)}=|\rho_f(1)|^2/\cosh\pi\kappa_f\) 为 **d 层未除指标的 \(L^2\)** 归一。由于 \((xQ,w)=1\)，方自由旧包 (675′) 只用原 d 层系数 \(\lambda_f\(x\)\lambda_f(Q)\)，其标量 \(\nu(m)^{-1}\rho_f(m)^{-1}\ll d/w\) 可依 f 但不依 \(Q,h,q,x\)，可连真实奇偶相位、Mellin Gamma 权一起放在谱列中。以下数值均相对 \(\mathcal B\)。所有正范先用共同真实实包络；面对 \((r/P)^{i\tau_0}\) 的移频，把单实模 \(v+\tau_0\) 共同换元，\(Q/(wU)\)、\(x/(wM)\) 的实轴非平移模长有界，不需给谱大筛乘 \(\tau_0\)。ODE 任意幂尾仍因 \(|\tau_0|\ll X\) 且实际参数多项式有界。

#### 1. 不作 x 标记时，完整连续和整个 level 1

在每个 \(\ell,f\) 及所需可积实模式，(714′) 给**投后** \(Z_f\) 的共同 \(b,q,h\) 二矩 \(\lesssim R^3\)。真 Q 外因须另估。连续按 Young 的方自由 cusp 与 \(\infty\) 系数 (669′),(670′)：此正双单位输入只出 level-one 的 \(\tau_{i\kappa}\(x\),\tau_{i\kappa}(Q)\)，合每 cusp 的两端层权 \(O(A^{o(1)}/w)\)（真实 \(1/\zeta(1+2i\kappa)\) 与 \(\kappa=0\) 连续零皆保）。\(|\tau_{i\kappa}(Q)|\lesssim1\)，左短表可用 (714′)，因为 \(|\tau_{i\kappa}\(x\)|\lesssim1\)。真实连续参数长 \(O(T)\)，**整根三角**仅一份 \(T/w\)，平方含原 \(w^2P/X^2\)；故连续相对
\[
          \ll (H^2R/C)/w.                                             \tag{717′}
\]
所有真实例外 \(K_{2i\kappa}(x_0)\) 的几何实参数 \(x_0\asymp X\) 全支一起指数衰减；常数表示的非零 Fourier 系数为零。包括下文 x 着色时，对每个真 \(x,Q,j,k,h\) 点态任高幂取完再合所有多项式多个位置/截谱总量仍任高幂，不能自未着色范自动推来。

离散新层 d 先固定真实 \(b,q,\ell\)、对偶 h 的 y（或取它的正积分）。在长 Q 进程上作正平方，只在这时放到全部 \(Q\asymp wU\)，以 (675′) 的 [Pascadi Lemma 3.9 的 dyadic 对偶](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/large-sieve-inequalities-for-exceptional-maass-forms-and-the-greatest-prime-factor-of-n21/DC9B30CB4824955671C7B018C473863A)，费用 \(T^2+wU/d\)，右向量为
\(\sqrt{h_f^{(d)}} m_f Z_{f,\ell,v}\), \(|m_f|\lesssim1\)。只有一份谐权；(714′) 及 \(\sum_f h_f^{(d)}\lesssim T^2\)（同一大筛取单个 n=1）给
\[
   \frac{\|\mathrm{Old}_{w,d}\|^2}{\mathcal B}
     \ \lesssim\ \frac{H^2R}{C}\frac{d^2}{w}
                         \left(B+\frac wd\right).                     \tag{718′}
\]
确切原系数为 \(w^2P/X^2\) 乘 \((d/w)^2\)、\(R^3 T^2\)、\((T^2+wU/d)/U\)，再除理想 \(wP R^3\)、乘 \(H^2R/C\)。它在 \(d=1\) 真给整层相对 \(\le A^{-.064335+o(1)}\)（\(B<w\)），不是仅自配。两个中层的**未着色**全幅不由 (718′) 过。

#### 2. 同一父、不同范：真实固定 x 先恢复同 h，合 Q 桶中的真 q

固定一真实 \(x\)。单侧 Mellin 后 \(Q\) 的实因子仅为公共 \(Q/(wU)\) 有界复幂，\(x\) 的实因子仅为该固定整数的有界复幂；真正旧包系数归一如上。按正直接和，每一个 x 可放掉 \(P_{{\cal Y}_\ell}\)，全 y 的 Parseval 使 h 两侧确相等；因而 x 同且 h 同，实际 \(jk=j'k'\)。非零有号整数的有序因子数除数级。在这一步平方上包后只留 \(|\alpha_j|^2|\beta_{q,k}|^2\)，而谱和
\[
       W_d(x,Q)=\sum_{f:\ {\rm new}\ d}h_f^{(d)}m_f
                          \lambda_f\(x\)\lambda_f(Q)
\]
**原符号仍在**，该 \(W_d\) 与真实 \(q,b,\ell,h\) 无关（独立可积实模先固定，真实常值旧包的 f 依赖留 \(m_f\)；若有独立外标量仅用其界）。对每固定 \(\ell,b,Q\)，正积 \(st\asymp R^2\) 在模 w 的**一个真单位类**，故有 \(O(1+R^2/w)\lesssim R^2/w\) 对有序真 q（每整数积仅除数多；即使仅余原真色也可正放）。用原 \(|\beta_{q,k}|\lesssim L\) 给归一 \(L^2/w\)，并非假设 q 分布随机。对固定 \(x,b,j,\ell\)，真门
\[
         k\equiv x\,\overline{\ell b j}\pmod w
\]
因 \(j,\ell,b,x\) 在 w 全部单位才唯一，原 \(|k|\ll K_0,\ K_0>w A^{.021}\) 故 \(O(K_0/w)\) 个 k，每份 h 由 \(x=wh+\ell bjk\) 唯定。原 \(\sum_j|\alpha_j|^2\lesssim R\)，固定真外模式。\(\sum_b/S=O(1)\)。所以已乘完真实 q 桶和左标签后，退到全 \((x,Q)\) 正二范的系数为
\[
    \frac{L^2}{w}\,\frac{K_0 R}{w}\,\frac1{MU}
          \sum_{\substack{x\asymp wM\\Q\asymp wU}} |W_d(x,Q)|^2 .
\]
这里没有把同一 \(Q\) 同余的增益收两遍。先对 Q 用 \(T^2+wU/d\)，剩 \(\sum_f h_f^{(d)}\sum_x|\lambda_f\(x\)|^2\lesssim T^2 wM\) 用真全区间 Li/Rankin 二矩（x 可保 d 单位，或于此正和放大全单位列）。还原 \(K_0 L=R^2\) 与全部外权，得
\[
 \frac{\sum_x\|\mathrm{Old}_{w,d;x}\|^2}{\mathcal B}
    \ \lesssim\ \frac{H^2R}{C}\frac{d^2}{w}
          \left(B+\frac wd\right)\frac Lw .                           \tag{719′}
\]
\(d=1,\xi,u\) 都付，最紧 \(d=u\) 的 B 项上指数
\(-.064335+2(.200060)+.300+.027900-2(.349765)=-.035845\)，另一项 \(-.064335+.200060+.027900-.349765<-.186\)。此处只需剩每 f 的真实 q 无关谱系数，不在 q 内读 \(W_d\) 的不同两份。

连续的 x 着色无需从 (717′) 推：直接在这一正范内放全 y，定 x,h 得同 n，再用 \(\tau(|x|),\tau(|Q|)\lesssim1\)、原 \(\|\alpha\|_2^2 \|\beta_q\|_2^2\lesssim R^3\)，积分一次 \(T/w\)，得到相同 (717′) 上界。例外按 §1 真实指数尾逐格。综与原 (715′) 的全谱 x 正直接和，在**相同投影、原频移正平均和原 q,Q 权**上取根三角：
\[
 \frac{\sum_x\|\mathrm{exact}_{w;x}^{\rm tempered}\|^2}{\mathcal B}
                   \le A^{-.0358+o(1)} .                              \tag{720′}
\]
这里是固定真实 x 后把**所有**普通新形式先合的整平方，确包含不同 f,g、同 x 的全部相干项；不可据此取任意谱对有号子图。 (718′) 未给两个中间层的整未着色范，(720′) 也未付真正异 x 的高密度异谱交。

---

### 在同一真实 shifted 父上用 h 的本原分母反读整个 proper 谱：方自由旧包的真实 Hecke 幂、缺素平方零、截尾与完整 x 直接和

本稿另从真实定点 \(z=A(w),(A,w)=1,\ \zeta=1\) 正幅起步，用原两内素、全原 p 素档。这里**同一父**的所有窗共同选定，不从 (716′) 的 \(B=A^{.300}\) 或 (720′) 的较短 M 借一项谱付款。令
\[
 B=A^{.320},\quad \ell\in[B,2B]\ {\rm prime},\quad
 V_0=A^3,\quad
 L_M=M/P^2\asymp A^{.012}B\,A^{.350110} V_0,\qquad
 U=A^{B_0},\quad X^2\asymp L_M U,\quad T=A^\epsilon X,              \tag{721′}
\]
其中 \(B_0\) 是预取的充分大固定数。\(A^{.350110}\) 是所有 \(w=\xi u\) 的共同上界（固定 dyad 用其真实上界也可）；\(H_0\gg (wM)^2 A^\epsilon\) 后选 \(U\) 使 \(X\gg H_0^{12} A^2\)。Kuznetsov 的几何乘子 \(w\sqrt P\) 不因加长 h 支而变。仍用 \(b\sim S=A^{.243},(b,w)=1,\ q=(s,t)\)，所有 \(Q\asymp wU\) 在 \(\ell b stQ=-A(w)\) 的真单位进程，实平滑均值 \(1/U\)；\(x=wh+\ell bjk>0,\ (xQ,w)=1,\ x\asymp wM\)。真实 \(j,k,\alpha,\beta\)、半整数 dyad、\(h_c C_{ct}^2=H^2/(wt^2)\) 如 (714′)。令 \({\cal P}_\ell\) 为 h 乘 \(\Omega(h/M){\bf1}_{\ell\nmid h}\)，随即在 h 的整 Fourier 圆上投**所有本档真实 \(p\)** 的本原分母（而非全部整数 r）：
\[
 {\cal Y}_\ell^{\rm pr}
 =\{y:\ \|y-v/p-d/\ell\|\le A^\epsilon/M,\ p\ \mathrm{true},
        \ (v,p)=1,\ d(\ell)\}.
\]
各 d 必全，仍有 (713′) 的精确同类 h 核。从原几何的 \(\sum_{r\asymp P}\) 到此投影，若原频 \(v'/r+d'/\ell\) 同真 p 带完全相等，则 \(p\mid r,\ r=p\)（支比 <2）；其余距 \(\gg1/(\ell P^2)\)，远大于 \(A^\epsilon/M\)。在完整线性几何式 \(\widehat\Omega_M\) 的任高阶衰减，配全真有限几何项的预定多项式总量，故**除真 p 的所有 r 在此投影都任意幂小**，而全真 p 自身只失软尾；(699′),(700′) 原方差的下界未损。这里可对有限真正外素集选投影，因为在任何完整谱分拆前就作了同一线性操作。所有原 \(b_{u,rw}\) 的实 \(r/P,c/C\) 依赖按 (593′),(594′) 在正根范可积分离，固定模式的 \(\alpha_j\) 不依逆几何中的 \(r\) 算术。原物理下界用原真帽，正上包内逐真实模式循同一代数，最终以根三角合回。以下写出的模式可带对应的共同 \(g_1(r/P)\) 及有界实权；源真实 \(\sum_j|\alpha_j|^2\lesssim R\)，\(\beta_{q,k}\) 保原整个 e 和。

##### 母几何的真实粗上盖，不反用完成平方

令 \({\cal G}_w\) 表示投后的整几何幅（已含 \(w\sqrt P\)），范数均含原外正权、\(\ell,b,q,Q,h,\tau_0\) 的同一平均。去掉非真 p 的任高阶尾后，上界时可放全 y、缩掉 \(\ell\nmid h\)；\(\tau_0\) 的 (691′) 正均值杀不同 p，因为 \(|\log(p/p')|\gg1/P\)。每个固定真 p，长 h 帽各类至多 \(O(M/p)\) 次；(699′) 的**全** m Gram 为 \(I-11^*/p\preceq I\)，故上包至所有 \(m(p)\)（含 \(p\mid k\) 的真 m=0）的加性列平方。 \(\ell b\bar w\) 只是列的单位置换，\(S_w\) 由真 \(Q\ell b st=-A(w)\) 正是原定点 \(jk\) 的地方核；此时右端 \(Q\bmod p\) 可任取，(699′) 一致。直接重用 (641′),(642′) 的**已开全 m**证明：对每原 \(e\) 的实频 \(y_0=e\bar s(t)/t\)，用模 w 真实带 k 单位孔的整个局部 Fourier，再以全 \(\lambda(p)\) 的 \(d=ph-w\lambda j\) 真实格行列，得 \(\sum_{m(p)}|P_m(y_0)|^2\lesssim RDw^2\)。虽然 (642′) 的写出左端可只保单位，该式推导第一步已放入 \(p\mid k\) 且估计的确为全 \(\lambda\) 正 Parseval，包括 m=0；给这里的零槽不是由 (700′) 小亏量倒推。原 e 根范三角 L，恢复真 \(C_{ct},h_c\) 同 (643′) 逐行，实模式真 \(k/K_0\) Schwartz 窗的各 Sobolev 包络可积，故
\[
           \|{\cal G}_w\|^2/\mathcal B\ \lesssim DR/P
                       \ \le A^{+.187930+o(1)}.                       \tag{722′}
\]
此记号含原所有真 w 的加权二范；逐行版本先在真 \(p,q,w\) 的旧标尺上成立，故随后乘有界 w 标量亦可取其真上确界。 (722′) 不是所求负幂，作用是使下文 \(1/(w/d)\) 的反馈可**独立付清**。在 x 直接和中，(715′) 于当前新父也可独立重作：放全 y 令同 h,n，对 n 做真因子、\(\tau_0\) 杀不同 r、\(\sum_{r\asymp P}(r,Q)\lesssim P\)，费用 \(H^2R/C\)。各种实模按原 \(r\)-一致真二矩处理。

#### 1. 在每个真实低层先核尾：平方的指数是 \(2-4\theta\)，不会被加长 M 吃掉

对 \(d\in\{1,\xi,u\}\)，\(m=w/d\)，令 \({\cal D}_d\) 为 level d 的**完整离散谱**（包括其所有旧层），按一致 Atkin–Lehner 归一。真单位两端给 (675′) 旧包矩阵的 \(d'=1\) 项。对每个在 d 层出现的 Hecke 本征表示 \(\pi\)，所有 \(\rho\mid m\) 在 \(\pi\) 都是真好素。记
\[
    \nu(m)=\prod_{\rho\mid m}(\rho+1),\quad
    t_\rho=\rho/(\rho+1)^2,\quad
    E_m(\pi)=\prod_{\rho\mid m}(1-t_\rho\lambda_\pi(\rho)^2)^{-1}.
\]
权零平凡中心、有限好素 Hecke 特征实。把 \(\nu(m)^{-1} E_m(\pi)\) 施在整 \({\cal D}_d\) 的谱列上（真实旧层已按 d 层归一），所得 u,w 上的真实离散振幅记 \({\cal L}_d\)。真单位旧包的张量乘法严格给
\[
 {\cal L}_1={\rm Old}_{w,1},\qquad
 {\cal L}_d={\rm Old}_{w,d}+{\rm Old}_{w,1}\quad(d=\xi,u).
\]
当 \(d\) 是素，d 自身旧 1 的两端系数本已带 \(\nu(d)^{-1}E_d(\pi)\)，与新加的 \(\nu(m)^{-1}E_m\) 恰好等于 \(\nu(w)^{-1}E_w\)。负 Q 的反射奇偶保持；不以任意单个旧基行代替整正交旧包。 \({\cal D}_d\) 此处尚非完整 Kuz，倒回时必须另外加/扣 Eisenstein。

对 \(\theta=7/64\)，以真正 \(\prod_{\rho\mid m}\rho^{a_\rho}\le V_0\) 截多几何展开
\[
    E_m^{\le}(\pi)=
       \sum_{\prod\rho^{a_\rho}\le V_0}
                    \prod_{\rho\mid m} t_\rho^{a_\rho}
                               \lambda_\pi(\rho)^{2a_\rho}.
\]
每素 \(|t_\rho\lambda_\pi(\rho)^2|\le 4\rho^{-1+2\theta}\)，且只有两枚真大素，所以 \(E_m-E_m^{\le}\ll V_0^{-1+2\theta+o(1)}\) 一致：可先取任意 \(\varepsilon>0\) 以 \(\rho^\varepsilon\) 吸 \(4^{a_\rho}\)，用绝对收敛的两维几何尾（或 Rankin 乘 \((\prod\rho^{a_\rho}/V_0)^{1-2\theta-2\varepsilon}\)）。该尾是原谱上的单个有界 f 乘子，不是逐几何模数误差。

在当前 \(M,X,T\) 重新使用 (714′) 的两次实际大筛：真 p 好带保证 \(\ell y=\ell v/p+d+O(\ell A^\epsilon/M)\)，仍有 \(1/(wP)\) 的真频间距，\(SK_0>wP\)，\(\sum_{x\sim wM}|\lambda_f\(x\)|^2\lesssim wM\) 对多项式谱窗一致。真实 \((\ell,b)\) 总质量、两个 p/w 门、原同一 s,t 表仍在，**每 \(\ell,f\)** 左范 \(R^3\) 不随 \(M/P^2\) 上涨。对右 \(Q\) 的正长进程用 (718′) 的真实 d 层对偶大筛 \(T^2+wU/d\)（附 \(1/U\)），\(\sum h_f^{(d)}\lesssim T^2\)，两端 Mellin 各费用 \(1/X\) 后 \(T^2/X^2\) 只抵一次。即使 \(d\) 为素而含旧 1，可分成其真正新 d 与真 1 两份，后一份以更多的 \(1/d\) 另用 1 层大筛，归一至多下列 d 费用（\(1^2(L_M+w)\le d^2(L_M+w/d)\)）。所以整个 Taylor 尾的相对平方至多
\[
   \frac{H^2 R}{C}\frac{d^2}{w}(L_M+w/d)\,
                  V_0^{-2+4\theta+o(1)} \ \le A^{-1.01+o(1)}.       \tag{723′}
\]
真同时保守代入 \(-.064335+.050355+(.012+.320+.350110+3)-3(2-4(7/64))<-1.019\)。选择任意足小 \(\epsilon\) 吞固定 \(B_0\) 的软因。要在 x 正直接和估相同尾，可逐 x 放全 y，仍为同 h,n，直接重复 (719′) 的 q 桶及 \(x\equiv\ell b j k(w)\) 真 k 类、真全 x Rankin，得到 (723′) 还乘 \(L/w\)。不用未着色范推其 x 直接和。所有非普通例外对整真实 \(x,Q\) 窗以 K 的指数小、真实有限表及初等谱二矩按任高幂付，包括两个范。

#### 2. 每一有限 Hecke 幂确实可逆到 d 的完整几何；分母只有两种，非平凡幂在低素地消失或掉出真 p 带

好素 Hecke 的 \(2a\) 次多项式（Chebyshev 的 \(U_n\) 张量递推）给
\(\lambda_f(\rho)^{2a}=\sum_{i=0}^a c_{a,i}\lambda_f(\rho^{2i})\)，\(c_{a,i}\ge0,\ \sum_i c_{a,i}\le 2^{2a}\)（在 Satake \(1,1\) 取值为 \(\sum(2i+1)c_{a,i}=2^{2a}\) 即得）。故
\[
       E_m^{\le}(\pi)=\sum_{e\mid m^\infty,\ e\le V_0}
                             d_m(e)\lambda_\pi(e^2),\qquad
       d_m(e)\ge0,\quad \sum_e d_m(e)\le1+O(1/\min_{\rho\mid m}\rho).
\]
\(d_m(1)=1+O(1/\min\rho)\) 为确定数，不随 \(\pi,\ell,b,q,Q\) 或原实模式。 \((e,x)=1\) 是原 \(x(w)\) 真单位所给；故 \(\lambda_\pi(e^2)\lambda_\pi\(x\)=\lambda_\pi(e^2x)\) **无其它整除支**。

将 level d 的完整连续暂加入，再反向 Kuznetsov：虽实际第一 Fourier 指标改为 \(e^2x\)，**原 Bessel 变换仍取 \(4\pi\sqrt{xQ}/(wP)\)**。所以准确的几何为
\[
  w\sqrt P \sum_{r\ge1}\frac{S_{dr}(e^2x,-Q)}{dr}
       g_1\!\left(\frac{d r}{e w P}\right)
       \left(\frac{d r}{e w P}\right)^{i\tau_0},
       \qquad r\asymp e m P.                                       \tag{724′}
\]
这只有异号实/例外离散及所有 cusps 的连续，无 holomorphic 或对角 delta。真实 \(g_1\) 对应原 \(1/\sqrt r\) 的 smooth profile，绝不漏 \(e\) 于测试半径，也不在 \(w\sqrt P\) 外再乘 e。为补回这次加的连续，因 \((e^2 xQ,d)=1\) 且 \(e\perp x\)，(669′),(670′) 的 squarefree d 级 Young 真 cusp 公式给 \(\ll1/d\) 层权与 \(\tau_{i\kappa}(e^2)\tau_{i\kappa}\(x\)\tau_{i\kappa}(Q)\)，\(1/\zeta(1+2i\kappa)\) 原样；\(\tau(e^2)\lesssim1\) 对 \(e\le V_0\)。合有限 \(d_m(e)\)、外 \(1/\nu(m)\) 后权 \(\ll1/w\)。按当前 (717′) 证明逐 \(\kappa\) 得 \(R^3\) 及 \(T/w\) 的根范，因 \(T^2/X^2\lesssim1\)，故两种范皆 \(\ll\mathcal B (H^2 R/C)/w\)：未着色用 (714′)，x 着色用同 h,n 的真因子及 \(\|\alpha\|^2\|\beta_q\|^2\)。这是真正把所加的完整 d 级连续在**同一正根范**退掉，并非仅排除一个 cusp。

逐个 (724′) 真完整模。若 \(\rho\mid e,\ \rho^2\mid r\)，因 \(\rho\nmid d,\ (Q,\rho)=1\)，当地 Kl 的第一输入是 \(\rho\) 非单位、第二输入单位，且模 \(\rho^t,\ t\ge2\)：在单位 x 的 \(\rho^{t-1}\) 平移轨道上所得一阶系数模 \(\rho\) 非零，真和为零。CRT 的单位伸缩不改变这一判据。因此**非零**的 r 必有 \(g=(r, m e^2)\mid m\)，为该平方自由 m 的一个因子，即使 \(r\) 在某一 \(\rho\nmid e\) 有更高幂。打开剩余真实 \(S_{dr}\)，随着原 h 递增的加性字符为 \(\mathrm e_r(h\, m e^2 a)\)（\(a\bmod dr\) 单位），其准确本原分母为
\[
                    D_h=r/g\asymp e(m/g)P.
\]
两边 \(1/\ell\) 移后，形式 \(a_0/D_h+c/\ell\) 若与 \({\cal Y}^{\rm pr}_\ell\) 的中心 \(v/p+c'/\ell\) 等模 1，因 \(D_h\) 是真实约分分母、\(\ell>p\) 且两者为异素，\(a_0/D_h=v/p+(c'-c)/\ell\) 迫 \(D_h=p\) **或** \(D_h=\ell p\)。这直接排 \(\ell^2\mid D_h\) 和任何更高 \(\ell\)-次，不假 \((r,\ell)=1\)。若不等，真圆距 \(\gg1/(\ell pD_h)\gg1/(B P^2 A^{.350110} V_0)\)，由 (721′) 与卷积 Schwartz 任高阶尾在整个几何投影后删除（\(\epsilon\ll .012\)）。模总量、\(\ell\)-相位个数、所有固定长 \(U\) 和有限 e 模均为 A 的预定幂，故该线性范余可任意幂小。该筛在**未加 x 标签的整 h 表中**，每 \(j,k\) 固定并留原位；不可带已分散的 x 投影使用。

因 \(e(m/g)\) 只可能是 \(\xi^\alpha u^\beta,\ \alpha,\beta\ge0\) 整数，\(D_h=p\) 只容 \(e(m/g)=1\)，即 \(e=1,g=m\)。而 \(D_h=\ell p\) 需要 \(e(m/g)\asymp B\)，绝无：当 \(\alpha+\beta\ge3\) 幂指数 \(\ge .449850\)；总度 0,1 至多 \(.200060\)；总度 2 的三项指数分别 \([.299900,.300100],[.349765,.350110],[.399630,.400120]\)，都距 .320 至少 .019900。用的是**实际闭角**，固定 dyad 常倍或足小 \(A^\epsilon\) 不填空隙。于是剩余的 \(e=1,\ m\mid r,\ d r=w r_1\) 正是原几何 \({\cal G}_w\)：不论 \(m\) 和 \(r_1\) 是否共享，分母为 \(r_1\)，同一个 \(g_1(r_1/P)\)、\((r_1/P)^{i\tau_0}\)、同一 \(\ell,b,Q,h,j,k\) 外权。原几何自身的辅助非真 p 也在同投影下任意幂小，故逐 w 的线性范身份是
\[
   {\cal L}_d= \frac{d_m(1)}{\nu(m)}\,{\cal G}_w
                     +{\rm Err}_d,\qquad
   \|{\rm Err}_d\|^2/\mathcal B
        \lesssim A^{-1.01+o(1)}+(H^2R/C)/w .                         \tag{725′}
\]
若不使用 (722′)，这已经是小倍数反馈而非未验证的独立上界。实际 (722′) 现在给所有 \(d\in\{1,\xi,u\}\) 的绝对未着色付款：最紧 \(.187930-2(.149950)=-.111970\)，而 (725′) 的两项更小。经 \({\cal L}_\xi+{\cal L}_u-{\cal L}_1\) 只各一份真实旧包；每个单旧层本身亦由相同根三角付。取保守原相对平方 \(\ll A^{-.1119+o(1)}\)，实际 w 层连续另由同父 (717′) 重付，例外由真 K 尾。原本各父的工程性弱界或已付旧层没有被拼来。

#### 3. 在 x 着色范另行逆回，不借上节 h 的本原频；得到同父 exact 的全同 x、异 x 的真实剩件

当把 \(x=wh+\ell bjk\) 固定在一单独色格，(724′) 的几何恒等依旧逐 x 成立，但本原频论证不再合法。另对所有这些正色格放全 y、恢复同 h,n=jk，按每个非零 n 仅除数多 \((j,k)\)。对每个固定有限 \(e\le V_0,d\) 的真实 \(\tau_0\) 正平均，(724′) 内不同 r 的 \(|\log(r/r')|\gg1/(V_0 wP)\gg1/H_0\)，故 \(\omega\) 未软截时严格无交，软截尾任高幂。给每个真 x,Q，因 \((d,Q)=1\) 且 \(e\mid m^\infty\) 也和 Q 互素，Weil 后
\[
 \sum_{r\asymp e mP}\frac{|S_{dr}(e^2x,-Q)|^2}{(d r)^2}
   \ \lesssim\ \frac1d \sum_{r\asymp e mP}\frac{(r,Q)}r\lesssim 1/d .
\]
最后对 \(a\mid Q,\ a\ll e mP\) 的真倍数 \(r\) 计 \(O(1+emP/a)\)；\(Q\ne0\)。乘 \((w\sqrt P/\nu(m))^2\ll d^2P\)，付 \(O(dP)\)；复合原真实每 q 的 \(\|\alpha\|_2^2\|\beta_{q,\cdot}\|_2^2\lesssim R^3\)，再真合 \(x,h\) 无额外数。有限 e 在 x 正直接和的根范 Minkowski，\(\sum d_m(e)=O(1)\)。Taylor 尾的 x 范和加/扣的 d 级连续已各于前两节**独付**，故
\[
 \frac{\sum_x\|{\cal L}_{d;x}\|^2}{\mathcal B}
   \ \lesssim\ (H^2R/C)\,d/w+A^{-1.01+o(1)};
 \qquad
 \frac{\sum_x\|{\rm exact}^{\rm ordinary}_{w;x}\|^2}{\mathcal B}
   \ \lesssim\ H^2R/C\le A^{-.064335+o(1)} .                        \tag{726′}
\]
第二个式子由 (722′) 后所重付的 **full 谱 x 正直接和**，减同一范下各 proper、连续、例外得出；不是用未着色的 (725′) 控 x 着色。它是先合所有真实 full new 形式的一整份同 x 正平方，不是任意两谱截色的和。

至此 (721′) 这一充分正父的未着色连续、所有例外、全部 proper 离散和 exact full 的同 x 已在**同一张父**上各付。余只需 ordinary exact \(w\) 的 \(x\ne x'\) 有号交。同步重做 (716′) 时，把 \(\ell\) 遍 \(B=A^{.320}\)、\(M/P^2=L_M\)，实际 \(T^2/X^2\lesssim1\)，右 Rankin 的 \(B^{1/4}\) 改为 \(L_M^{1/4}\)、真 \(U\) 足够大；每 \(f,g\) 的共同 h 比中 \(wM\) 仍多项式且 \(H_0\gg(wM)^2\)。故对于这个真实余件，所有 \(\Delta\) 不限、两向度 \(\le A^{.383}\) 的**事前共同**谱图（比例非一）仍以 \( (H^2R/C)D_*/B\le A^{-.001335+o(1)}\) 独付；不可说高密度交或原 first box 已闭。

---

### 同一 full-w 稠密异 x 正负主谱：真实短 h 纤维的 Fourier 方差把整个有号小差提高至 A^3.734；大差另有真实 Hecke 能量权

只续 (721′)–(726′) 的同一原单位定点正父，\(B=A^{.320},V_0=A^3,M/P^2=L_M\asymp A^{3.682110}\)，而非前一 \(B=A^{.300}\) 版本。原 \(w=\xi u,\ell\sim B\) 真素，\(b\sim A^{.243},\ q=(s,t)\) 真内素，\(\mathcal B=\sum_c cR^2,\ C\asymp pw,\ H_0\gg(wM)^2,\ X^2\asymp L_M U\)。\(k\) 的完整物理窗记为 \(K_0=RH\)（角点 \(K_0\le A^{.372720}\)），\(D=GR\)。以下 all-x 的直接和和未着色原父是不同范数；本文所有有号图主结论都在**同一个**已经去完 proper、连续、例外后的普通 exact w 物理谱核中。

#### 1. 原逆公式真正已经付的是投影以前的 x 直接和

定真实 \(w,\ell,b,q,Q,\tau_0\) 及必要原实模式，对每一个整数 \(x\) 以 \({\cal A}_x\(h\)\) 记其真实普通 exact-w **全**谱振幅；含紧支 \(\Omega(h/M){\bf1}_{\ell\nmid h}\)、原 \(\alpha_j,\beta_{q,k}\) 与两端真实 \(x,Q\) Fourier 系数及核，只保 \(wh+\ell b j k=x\)，暂**不加**最后的 \(P_{{\cal Y}^{\rm pr}_\ell}\)。原满层谱父是 \(\|\sum_x P_{{\cal Y}^{\rm pr}_\ell}{\cal A}_x\|^2\) 的同一外部正平均，大 X 的极小误差允许按原证明统一恢复。用 \(\|\cdot\|_{\rm ext}^2\) 记合 \(w,\ell,b,q,Q,\tau_0\)、原 \(h_c\) 及 \(1/M\) 等正权后的 raw 范，不改任何行预算。

(726′) 的**源证明**实际给出
\[
   \frac{\sum_x\|\mathcal A_x\|_{\ell^2_h,{\rm ext}}^2}{\mathcal B}
                  \lesssim H^2R/C.                                    \tag{727′}
\]
为防误用投影反向，逐项说明。对完整 w 谱中每 x 逐点逆回几何，不用 (721′) 的真 p 筛：对 \(h\) 的原整轴正平方，真实 \(\tau_0\) 正均值杀不同 \(r\asymp P\)，同 h,x 必同 \(n=jk\ne0\)，原 divisor Cauchy 与 \(\sum_{r\asymp P}(r,Q)\lesssim P\)（\((Qx,w)=1\)）给 \(wP R^3\) raw、原比 \(H^2R/C\)。这里允许**所有**整数 r，绝非先据几何已投真 p 再倒推。对每个 \({\cal L}_{d;x}\) 的有限 e 逆几何也同样直接用 (724′) 的全部 \(r\asymp emP\)：在相同 h 只有同 n，\(\tau_0\) 杀不同 r 后 \(\sum_{r\asymp emP}|S_{dr}(e^2x,-Q)|^2/(dr)^2\lesssim1/d\)。乘 \(w^2P/\nu(m)^2\)，原比例就是 (726′) 的 \((H^2R/C) d/w\)。真正 Taylor 尾的未投影 x 范亦由 (723′) 后的独证：固定 x,h,n 先以真实 \(R^2/w\) 的 q 桶、\(1+K_0/w\) 的 k 类，再对 Q 用 d 层谱大筛、对真实 x 用全区间 RS；这与 (719′) 一开始就**没有** y 投影的正表相同，不需 (714′) 未着色投影左范来替。两种 w 层/各 d 层补回的连续在完整 x,h 范以同 h,n、两端 \(\tau_{i\kappa}\) 除数和 \(T/w\) 根范，\(\ll (H^2R/C)/w\)，无须假得每 \(\kappa\) 本身支在 \(\mathcal Y\)。全部例外和任高尾在每个真实 x,Q,h 的点态指数/ODE 估后按总项多项式级支付。以上都在同一个 \(\sum_x\sum_h\) Hilbert 空间、同一外部正权中取根三角，才得 (727′)；不是从已投范的 (726′) 文面不等式收回投影。

#### 2. 真实源分母投影的局部核和整数 x 的 h 支撑

 \( \eta=A^\epsilon/M\)。 (721′) 的每一个实际中心为 \(v/p+c/\ell\)（\(v(p)^*,c(\ell)\)），同 \(p\) 的 CRT 单射，跨 \(p\) 则约分分母剥 \(\ell\) 后读 p；两不同中心的圆距 \(\gg1/(B P^2)>2\eta\)。所以 \(P_{\cal Y}\) 真核**严格**为
\[
 k_\ell(e)= {\bf1}_{\ell\mid e}\,\ell
       \left(\int_{-\eta}^{\eta}\exp(2\pi i e t)\,dt\right)
       \sum_{p\ {\rm true\ in\ bin}}\big(p{\bf1}_{p\mid e}-1\big).
                                                                        \tag{728′}
\]
这里不需素在任意小区间的均匀性。\(e=0\) 时 \(|k_\ell(0)|\lesssim A^\epsilon B P^2/M\)。当真 \(0<|e|\ll M\) 时，一个非零多项式大整数只有 \(A^{o(1)}\) 个真素除子；再加全素数 \(-1\) 不超过 \(O(P)\)。于是 \(|k_\ell(e)|\le A^{\epsilon+o(1)}BP/M\)，不将非零 e 也估成 \(BP^2/M\)。括号两种符号全保；后续只在原正范上的实际行列 Schur 用绝对。

固定真正外 \(\ell,b,q,w,Q\) 及 x、帽模式，若 \(\mathcal A_x\(h\)\ne0\)，必有
\[
      n=jk\equiv x\overline{\ell b}\ (w),\quad 0<|n|\lesssim DK_0,
       \qquad h=(x-\ell b n)/w,\qquad \ell\nmid h .
\]
每个有号 n 给恰一个实际 h；同 n 的 \((j,k)\) 重数不影响 h 的支撑个数。故该单 x 的 h 支撑 \(N_h\lesssim1+DK_0/w\)，不是 \(M\) 长，且一定独立于 f、\(\tau_0\) 或 Q 的谱系数值。真实多项式 Schwartz 尾先截 \(A^\epsilon\) 再提高阶数、总软损任小。以 (728′) 的对角、非对角两数，仅在此真 h 支撑的正 Gram 行列应用 Schur，得
\[
 \frac{\sum_x\|P_{\cal Y}\mathcal A_x\|_{\ell^2_h,{\rm ext}}^2}{\mathcal B}
  \ \lesssim\ \frac{H^2R}{C}\,\frac{B P^2}{M}
                         \left(1+\frac{DK_0}{wP}\right).              \tag{729′}
\]
即真实最坏保守 \(-.064335+.320-3.682110
       +\max(0,.247820+.372720-.349765-.259950)=-3.415620\)。
各个 dyad 的**联合精确函数**始终是 (729′)（最后 \(\max\) 的原指数为 \(D+K_0-\log_A C\)），所列数仅用各软端点作上界，不假不同极值同处。它不依统计独立，亦非从 \(|\mathcal Y|\) 机械乘一份任意谱量。

#### 3. 真正全高度、无谱图度条件的整小差估计

令 \(x,x'>0,\ g=(x,x'),\ a=x/g,\ d=x'/g\)。对一条实际非零边，(728′) 先迫 \(h=h'(\ell)\)；两端 h 均在 \(\ell\) 单位，故 \(x\equiv x'\not\equiv0\pmod\ell\) 且 \(\ell\mid a-d\)。在 \(\mathcal Y\) 的同一 Hilbert 空间，对真实 x 图 \(\{0<|a-d|\le D_1\}\) 取 Schur：定 x 时分子 \(a\mid x\) 只有除数级，\(d=a+j\ell\) 的非零 j 至多 \(O(D_1/B)\)，每 d 给出唯一 \(x'=xd/a\)。反向交换同理。若 \(D_1<B\) 无非同位；不靠给每个空有界区间伪造整数命中。此图允许保任意依实际 \(w,\ell,x,x'\) 的有界边权（和另外已固定但不依 h Fourier 内变量的原外量），不能依谱 f,g 截子边。于是
\[
  \frac{|\text{ordinary exact }w\text{ 的整有号 }0<|a-d|\le D_1|}{\mathcal B}
 \lesssim \frac{H^2R}{C}\,\frac{P^2 D_1}{M}
                        \left(1+\frac{DK_0}{wP}\right).               \tag{730′}
\]
原全 x 同位已由 (729′) 支付。取 \(D_1=A^{3.734}\) 时保守联合上界 \(-3.415620+3.734-.320=-.001620\)，安全 .0015。**没有**对这批边的两端满层本征形式数取任何上界；本原高度 \(\max(a,d)\) 也可任意大，只限真分子分母差。真实剩余同时要求
\[
   |a-d|>A^{3.734},\qquad
   g=(x,x')\lesssim (wM)A^{-3.734}\le A^{.818320+o(1)} .            \tag{731′}
\]
若按参数而非保守统一界选切点，近阈值恰 \( (C/(H^2R))(M/P^2)/(1+DK_0/C)\)，对应 gcd 尺约 \(w P^2(H^2R/C)(1+DK_0/C)\)；选固定安全小幂损即可。特别 \(|\kappa_f-\kappa_g|/X\ll A^{3.734}/(wM)\) 的真正极近谱窗（含可能同本征值的不同形式）在 (693′) 的窄相干后已由同一完整物理小差支付；并非以 Weyl 平均主张每细窗谱稀。已付的是整此 x 图；若要改作 f,g 掩码须用下节真正唯一比/独立共同比来核交，不能从已算的有号图任择若干 f,g。

#### 4. 大差谱边不只是除数读 \(\ell\)：两端原 Hecke 进程的真实加权度

对每一 \(w\) 的实际 ordinary exact 谱对，在 \(\tau_0\) 平均及 (693′) 后，真有可能的既约 \(x/x'=a/d\) 仍至多一个。它在共同多项式窗中由 \(w,f,g\) 和已经固定的 \(H_0\) 决定，不随 \(\ell,q,Q,b,h,h'\) 选取。若它落于 (731′)，可在两端分别于真正 x 输入加 \(a\mid x,\ d\mid x'\)：在此单 \(f,g\) 完整边上，不符合任一门的项仍在同一个必要 \(\tau_0\) 频条件以外，原项级 Fourier 支确为零加任高统一误差。该事实在两端原几何 h 的公式上先证，不能用正性把有号边缩为两张任意新表。选好真的相干边后，再在**未展**的 Mellin 形式中应用两端单变量门；不在谱线中偷偷塞 \(x/a=x'/d\) 的耦合掩码。

下面给 (714′) 的限制版。若 \(a\) 如上才有 \((a,w)=1\)，\(\lambda_f(az)\) 的每一素幂可用真实好素 Hecke。在给定外 \(\ell,f,a\) 和共同实模式中将 (714′) 的整函数变成
\[
 F_f^{[a]}\(x\)={\bf1}_{a\mid x}\,{\bf1}_{(x,w)=1}\varphi(x/(wM))
      (x/(wM))^{-(1+i v)/2}\lambda_f\(x\).
\]
它从第一步就**不依 \(b,q,Q,j,k,h\)**。故 (602′) 的 \(ek\) 聚合后 s,t 加筛仍可做，\(bk\) 聚合并按完整原 \(\alpha_j\) 在 \(\ell y\) 好频上做第二加筛也可做；此时 \(\widehat F^{[a]}\) 本可极不光滑，只用真实全区间 Parseval，不对 \(a\mid x\) 微分。真实 h 帽仍先卷积再用 (712′) 的窄好带，因截 \(F_f^{[a]}\) 的整窗仍有限。对任何良好公因的好整数 \(a\le O(wM)\)，真实 Hecke 反公式和 Kim--Sarnak 逐好素幂、Li 的二矩给
\[
 \begin{aligned}
 \sum_{\substack{x\ll wM\\a\mid x,(x,w)=1}}|\lambda_f\(x\)|^2
 &\lesssim\sum_{z\ll wM/a}
       \left|\sum_{e\mid(a,z)}\mu(e)\lambda_f(a/e)\lambda_f(z/e)\right|^2\\
 &\lesssim (wM/a)\sum_{e\mid a}|\lambda_f(a/e)|^2/e
 \lesssim (wM)\,a^{-1+2\theta},\qquad \theta=7/64.
 \end{aligned}
\]
\(\sum_{z/e\ll wM/(ae)}|\lambda_f(z/e)|^2\lesssim wM/(ae)\) 只在该窗有正整数时才用；\(a\asymp wM\) 的末端无伪均匀假设。中间式可原样保真实有限素系数而不取 Kim 最坏。于是每一端的限制 \(Z_f^{[a]}\) 在 (714′) 原归一真实全 \(b,q,h\) 左方差至多 \(R^3 a^{-1+2\theta}\)，所有实模式积分和 p/w 单位都保。非一比的每个实际谱对又只能在整除 \(a-d\) 的 \(O(A^{o(1)})\) 个真 \(\ell\) 受理。回 (716′) 的 \(\sum h_f^2\lesssim T^2/w\)、共同真 \(\ell\) 平均和右 Rankin，得真实加权上界
\[
 \frac{|\mathrm{cross}_\Gamma|}{\mathcal B}
 \lesssim \frac{H^2R}{C B}\,
 \max_{\mathrm{in,out}, f}\ \sum_{g:\,(f,g)\in\Gamma_{\rm real}}
       (a_{fg} d_{fg})^{-(1-2\theta)/2}
       \min\{1,\ w^{C_1}L_M^{1/4} U^{-1/4+\epsilon}
                       (1+|\kappa_f-\kappa_g|)^{1/2}\}.              \tag{732′}
\]
\(\Gamma\) 是同一事前 w 图，不能随真 \(\ell,h,q,Q\) 临时替换；取其真实相干非一比且 \(|a_{fg}-d_{fg}|>A^{3.734}\)。全 x 大差与只按 \(f,g\) 的大差相同至任高误差：因每一对唯一比，远离的项可按其固定 x 掩码用 (693′) 再付。现在 (730′) 的低差是**全 f,g** 一起付，(732′) 只另处理高差剩余，不任意搬前一低差图内小片。 \(a,d\) 可比（两端 \(x\asymp wM\) 同 dyad，允许固定常数），故在本高差范围 \(a,d\gtrsim A^{3.734}\)，真实权至少比盲谱度省 \(3.734(1-14/64)=2.9171875\) 的幂。例无需小谱距、事前度 \(\le A^{3.300}\) 的真高差图归一 \(\le A^{-.064335-.320+3.300-2.9171875+o(1)}<A^{-.00152+o(1)}\)。这不是整个真实高差图低度的断言。完整图能否满足 (732′) 的实际加权行/列质量仍待估；剩的真正双形式有号交同时受 (731′)、同 g 的 \(x=a g,\ x'=d g\) 和真实 \(Q,\ell\) 约束。
