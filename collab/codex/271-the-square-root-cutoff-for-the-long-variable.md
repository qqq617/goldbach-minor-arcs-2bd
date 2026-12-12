# 把长变量的 Möbius 截断推到自身的平方根

## 逐偶数规约

仍取 [270 的记号及三个独立闭窗](270-the-common-modulus-and-the-right-prime.md)，即 \(a\) 为指数在 \([.199,.201]\) 的素数，\(b,e\) 的指数分别在 \([.479,.481],[.059,.061]\)，\(e\mid c\)。对每个充分大的偶数 \(A\) 和任意固定 \(J>0\)，下文证明
\[
 \mathcal S\big(\mathbf1_{P^-(v)>z}M_{\lfloor\sqrt v\rfloor}(v),f\big)
      \ll_{C,J} A L^{-J}
          \qquad (|f(b)|\le L^C\tau(b)^C).                            \tag{1}
\]
这里 \(L=\log(2A),\ \ell=\log(2L),\ z=\exp(L/\ell^2)\)，\(M_D(v)=\sum_{d\mid v,d\le D}\mu(d)\)。按原定义，和中另有 \((\log v)(\log b)\sum_{e\mid c,\ e\in J_e}\mu(e)\)，
\(av+bc=A,\ av\in I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor),\ v>\lfloor A^{1/16}\rfloor,\ c\ge1,\ (av,A)=(b,A)=1\)。设
\[
 G(v)=M_{\lfloor\sqrt v\rfloor}(v)
  \mathbf1_{\substack{v\ {\rm squarefree},\ P^-(v)>z,\ P^+(v)<\sqrt v\\
             \omega(v)\ge3,\ \omega(v)\ {\rm odd}}}.
\]
则对 [268 式 (7)](268-the-prime-pair-and-the-short-mobius-divisor.md) 的端点差，有
\[
 \boxed{\quad T(R_+)-T(R_-)
       =-\mathcal S(G,\mathcal P)+O_J(AL^{-J})
       = \mathcal S(G,C_F)+O_J(AL^{-J}) .\quad}                        \tag{2}
\]
其中 \(R_-=\lceil A^{.059}\rceil-1,\ R_+=\lfloor A^{.061}\rfloor\)，\(Y\) 依 268 的精度选取。\(\mathcal P\) 为素数指标，\(C_F(b)\) 为 270 所得的平方自由粗糙合数权，\(F=\lfloor A^{.115}\rfloor\)。第一式独立于 270 的谱估计，第二式另用 270 式 (1)。

确实，粗糙 \(v\) 非平方自由时，可由 \(p^2\mid av,\ p>z\) 和固定阶约数矩以任意负对数幂删去。对平方自由 \(v>1\)，若 \(\omega(v)\) 为偶数，则 \(\mu(v/d)=\mu(d)\)。互补除数恰有一个小于 \(\sqrt v\)，故 \(2M_{\lfloor\sqrt v\rfloor}(v)=\sum_{d\mid v}\mu(d)=0\)。若 \(v\) 合成而有素因子 \(P>\sqrt v\)，短除数正好为 \(v/P>1\) 的所有除数，和也为零。素数的短权为 1。于是结合 [269 中高次素数幂及非单位行的估计](269-the-full-prime-windows-and-the-two-divisor-endpoints.md) 即得 (2)。这里共同改变了奇数、偶数个素因子的项，未断言旧截断中单独取出的半素数和很小。

## 先保留短素数，再对外面两列平方

核心是以下与 Möbius 权无关的估计。取 \(a\sim N\) 为素数且 \(a\nmid A\)，\(d\sim D,\ w\sim W\)，其中 \(\sim\) 指二进区间，\(D,W\) 也可乘固定常数。写
\[
   .199\le\log_A N\le.201,\quad .538\le\log_A W\le.542,\quad
   .25\le\log_A D\le.401,\qquad 1\le H\le \min(A^{.146},A^{.0005}NDW/A).                    \tag{3}
\]
前面三个范围允许一致的 \(o(1)\) 扰动。设 \(|u_{a,h}|\le1,\ 0<|h|\le H\)，外权 \(\sum_{d,w}|\beta_{d,w}|^2\le DW L^C\)。则对某绝对常数 \(\epsilon_1>0\) 有
\[
 \sum_{d,w}\beta_{d,w}
     \sum_{\substack{a,\ 0<|h|\le H\\ (w,ad)=1}} u_{a,h}\,
                  {\rm e}\left(\frac{Ah\overline w}{ad}\right)
        \ll_C DWN A^{-\epsilon_1}.                                    \tag{4}
\]
这里 \({\rm e}(x)=\exp(2\pi i x)\)。目标界没有 \(H\) 因子。逆元相位中的 \(d\) 与 \(w\) 允许任意联合外权，\(a\) 不能并入 \(d\) 后再用 Cauchy。

用 Cauchy 去掉 \(\beta\)，将 \(d,w\) 的平方和扩大到固定非负光滑大权覆盖的区间。按固定光滑分割可使各支撑位于尺度相当的开二进区间内。记所得平方和为 \(\mathcal V\)，目标尺度为 \(\mathcal D=DWN^2\)。若 \(\mathcal V/\mathcal D\) 有固定幂节省便得 (4)。两份标签为 \(a_i,h_i\)。当 \(a_1\ne a_2\) 时，合并相位及单位条件得到
\[
       s=a_1a_2,\quad y=h_1a_2-h_2a_1,\qquad
       {\rm e}\left(\frac{Ay\overline w}{s d}\right),\qquad (w,sd)=1.  \tag{5}
\]
这一步只用 \(a_i d\mid s d\)，即使 \(a_i\mid d\) 也无妨。两素数不同且 \(2H<\min a_i\)，故 \(y\ne0\)。给定 \(s\) 至多两种次序，对每种次序，\(y\bmod a_1\) 唯一确定 \(h_1\)，再确定 \(h_2\)。合并到 \((|y|,s)\) 的重数有绝对上界。

### 固定平移中的特殊除数

正负号分开，负号用共轭。记合并系数为 \(b_{y,s}\)，以下 \(y\) 取正，\(Y_1=8NH\) 为其上界。对每个 \(\lambda\mid A^\infty,\ \lambda\le2Y_1\) 都有
\[
    \sum_s\sum_{\lambda\mid y}|b_{y,s}|^2
           \ll A^{o(1)} N^2H^2\left(\lambda^{-1}+N^{-1}\right).         \tag{6}
\]
事实上 \(a_i\nmid A\) 使 \(a_i\) 都在模 \(\lambda\) 下可逆。若 \(\lambda\mid h_1a_2-h_2a_1\)，则 \((h_1,\lambda)=(h_2,\lambda)=g\)。给定 \(g\mid\lambda\)，两频率合有 \(O((H/g)^2)\) 种取法。固定 \(a_1\) 后 \(a_2\) 被限在模 \(\lambda/g\) 的一个类，有 \(O(1+Ng/\lambda)\) 种取法。求和即得 (6)。

令 \(\theta=7/32\)。因 \(\sum_{\lambda\mid A^\infty}\lambda^{-\sigma}=A^{o(1)}\) 对每个固定 \(\sigma>0\) 成立（Euler 乘积与 \(\omega(A)=o(\log A)\)），有
\[
   \sum_{\substack{\lambda\mid A^\infty\\\lambda\le 2Y_1}}
       \lambda^\theta\sum_s\sum_{\lambda\mid y}|b_{y,s}|^2
                     \ll A^{o(1)} N^2 H^2 .                            \tag{7}
\]
第一项取 \(\sigma=1-\theta\)，第二项用 \((2Y_1)^{\theta+.01}/N\ll1\)。不可直接按全部整数 \(\lambda\) 累加第二项。

### 谱界与相等素数

用 [Lichtman 定理 1.8，式 (1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)。为严格满足 \(r\in(R,2R],\ R\ge1\)，在展开平方**之前**把非负的 \(\mathcal V\) 以上界
\(\sum_{2\le r\le L^2,\ r\ {\rm prime}}\mathcal V_{(d,r)=1}\)
代替。每个 \(d\) 至少漏掉一枚这样的素数，因为它们的乘积超过 \(A\)。逐个固定 \(r\)，则 \(r<a_i\)，附加条件并入 \((rw,sd)=1\)，相位换成
\({\rm e}(rAy\overline{rw}/(sd))\)，值不变。(6)、(7) 对 \(\lambda\mid(rA)^\infty\) 的证明完全相同。取 \(q_0=1,\ R=r-1/2\)，整数乘子 \(rA\)，光滑列为该定理的 \(c=d,\ d_{\rm thm}=w\)，尺度 \(D,W\)。固定 \(r\) 的系数仅支于此一取值，全部这些修改只费对数幂。对仅有的常数个 \(s\) 二进块逐块用定理，\(S\asymp N^2,\ Y_1\asymp NH<S\)。辅助变量可乘等于 1 的光滑截断。对任意固定 \(\epsilon>0\)，定理中的小参数均可先取得充分小，连同 (7) 得到不同素数的贡献满足
\[
 |\mathcal V_{\ne}|^2\ll_\epsilon
   A^{\theta+\epsilon}N^2H^2
       \big(D W N^4 + A H N^3 + W^2 H N\big).                         \tag{8}
\]
这里 \(D\ll W\)，普通谱括号为 \(D S(Y_1+S)(D+W)+A Y_1 S\)。例外谱项
\(D S(DW)^{2\theta}(Y_1+S)^{1-\theta}(D+W)^{1-2\theta}\)
至多为 \(O(D W N^4(D^2/N^2)^\theta)\)，可由 (8) 覆盖。最后还有 \(W^2Y_1\)。

利用 (3) 中的条件
\[
                   H\le A^{.0005}N D W/A                              \tag{9}
\]
可验证余量。(8) 除以 \(\mathcal D^2\) 的三项，省去 \(A^\epsilon\)，依次为
\[
 A^\theta \frac{N^2 H^2}{D W},\qquad
 A^{1+\theta}\frac{N H^3}{D^2 W^2},\qquad
 A^\theta\frac{H^3}{D^2 N}.
\]
用 (9)，前两项分别不超过 \(A^{\theta-2+.001}N^4 DW\) 和 \(A^{\theta-2+.0015}N^4 DW\)，最坏指数分别为 \(-.03325+o(1),-.03275+o(1)\)。第三项直接用 (3)，最坏指数为 \(-.04225+o(1)\)。

若 \(a_1=a_2=a\)，先约去重复的 \(a\)，模数成为 \(a d\)，分子为 \(A(h_1-h_2)\)。相等频率的总贡献 \(\ll DWNH=\mathcal D H/N\)。对不等频率，再用同一定理，\(S\asymp N,\ Y_2=2H\)，每个位置重数 \(O(H)\)，故平方范数 \(\ll NH^3\)。特殊除数加权后至多再乘 \(A^{o(1)}(2H)^\theta\)，由对每个非零 \(y\) 求 \(\sum_{\lambda\mid y}\lambda^\theta\) 即得。因 \(H^{1+\theta}<N\)，此界不超过 (7) 的量级。谱括号各项关于 \(S,Y\) 都单调不减，可继续用 (8) 控制。两类合并后 \(\mathcal V/\mathcal D\) 有固定幂节省，得 (4)。

## 回到真实的平方根端点

现证 (1)。设 \(n=av\)，如 270 在 \(n,A-n\) 上用固定阶约数矩。先删去 \(\min(n,A-n)<A/L^{T_0}\) 的行。由 \((n,A)=1\) 可保留 \((a,A)=(be,A)=1\)。在 \(P^-(v)>z\) 上删去 \((v,A)=1\) 这一限制，误差 \(O_J(AL^{-J})\)，因为新行必有某个 \(p\mid A,\ p>z,\ p\mid n\)，涉及 \(O(AL/z)\) 个母整数。写 \(c=et,\ w=be\)，这时对 \(t\) 不再有与 \(A\) 互素的限制。

与 270 相同地，用 \(\omega(\sigma)<\lceil C'_J\ell\rceil\) 截断 \(P^-(v)>z\) 的容斥，\(\sigma\) 平方自由且只含不超过 \(z\) 的素因子，\(\sigma\le A^{o(1)}\)。令 \(d_0\mid v,\ d_0^2\le v\) 来自短权，置 \(d=[d_0,\sigma]\)。此处允许 \((d,A)>1\)。在 \((w,A)=1\) 下，\(a d\mid A-wt\) 已强迫 \((w,ad)=1\)，故精确的同余条件仍为
\[
          t\equiv A\overline w\bmod ad,\qquad (w,Aad)=1 .              \tag{10}
\]
反向由 \(v=(A-wt)/a\) 还原 \(d_0,\sigma\mid v\)，取 \(d_0^2\le v\) 保留了原取整。

### 硬区间及系数

对 \(a,b,e,t,d_0\) 先作二进切分，再用相对宽 \(\Delta=L^{-T_1}\) 的物理区间，只取完全满足父区间及 \(a d_0^2\le A-bet\) 的格。前一类穿界的母整数在固定端点的 \(O(A\Delta)\) 邻域。对后一类，\(d_0\mid v\) 且 \(|v-d_0^2|\ll v L^{T_0}\Delta\)。写 \(v=d_0 v_1\)，则 \(|v_1-d_0|\ll d_0 L^{T_0}\Delta\)。即使忽略素数限制，此类母整数也至多有
\[
 \ll \sum_{a\in J_a}\sum_{d_0\ll\sqrt{A/a}}(1+d_0L^{T_0}\Delta)
       \ll A^{.602}+A L^{T_0+1}\Delta .
\]
故可用约数矩舍去，涵盖恰好为平方的端点。格内 \(\log v=\log(A-bet)-\log a\)，第一个对数可冻结，误差 \(O(L^{T_0}\Delta)\)。将 \(t\) 支撑光滑化，在其二进尺度 \(T\) 上端带宽 \(T L^{-T_2}\)，各阶归一化导数为固定对数幂。因 \(t\mid A-n\)，每条端带至多涉及 \(O(A(L^{-T_2}+1/T))\) 个母整数。依次选 \(T_0,T_1,T_2\) 可以支付合计误差。所有跨列端点至此都已处理。

再将 \(d\) 切到二进尺度 \(D\)，若将 \(b,e\) 的二进尺度记为 \(B,E\)，取 \(W=BE\)，此时 \(w\asymp W\)。每个 \(d\) 有至多 \(\tau(d)^2\) 种 \((d_0,\sigma)\) 标签，每个 \(w\) 有至多 \(\tau(w)\) 种 \((b,e)\) 标签。每格
\[
 D\ll A^{(1-.199)/2+o(1)}\le A^{.401},\qquad
 A/L^{O(1)}\ll WT\ll A,\qquad N\asymp a .
\]
对 (10) 及光滑权 \(\psi(t/T)\) 用 Poisson，得到
\[
 \frac{T}{ad}\sum_{h\in\mathbb Z}
     \widehat\psi(hT/(ad))\,
              {\rm e}\left(\frac{Ah\overline w}{ad}\right).           \tag{11}
\]

### 零频与非零频

零频先固定 \(a,d,b\) 再对原格的 \(e\) 求和，不对 \(w\) 另施硬切分。由 [269 式 (10)](269-the-full-prime-windows-and-the-two-divisor-endpoints.md)，
\[
             \sum_{e\ {\rm in\ cell},\ (e,Aad)=1}\mu(e)
                        \ll_G E L^{-G}
\]
对每个固定 \(G>0\) 成立，因 \(Aad\ll A^2\)，两端均在 \(E\) 的常数倍内。此处 \(b,e\) 允许共因子。对 \(a,d\) 的调和权以及 \(b\) 权用约数矩，合计为 \(O_J(AL^{-J})\)。

在非零频率中取 \(H=A^{.00025}ND/T\)，由分部积分到充分高阶，舍去 \(|h|>H\) 的全部费用为 \(O(A^{-10})\)。若 \(H<1\) 即告完成。否则
\[
 H\le A^{.0005}NDW/A\le A^{.1445+o(1)},\qquad
 D\ge A^{1-.201-.542-.0005-o(1)}>A^{.25},
\]
正好在 (3)。提出 \(T/(ND)\)，将 \((ND/(ad))\widehat\psi(hT/(ad))\) 对 \(d/D\) 作一次分部求和即可分离。振幅及该归一化导数均为固定对数幂，因为 \(\widehat\psi(x), x\widehat\psi'(x)\) 在实轴上一致有此界。每次所得 \(d\) 子区间限制归于外权，剩余 \(a,h\) 权除以固定对数幂后有界。此时可合并 \(w=be\) 并切成常数个二进块，外权平方和由约数矩满足 (4) 的要求。因而每格的非零频率为
\[
                 \ll L^{O(1)}\frac T{ND}DWN A^{-\epsilon_1}
                     \ll A^{1-\epsilon_1}L^{O(1)} .
\]
计入所有格及尾项即证 (1)。

## 仍未估计的和

(2) 仍需在每个充分大的偶数上对 \(G\) 的奇数个素因子支撑取得 \(o(A)\)。最少有三枚。若 \(v=p_1p_2p_3\) 为三个不同的粗糙素数之积且各小于 \(\sqrt v\)，则每个二素数乘积都超过 \(\sqrt v\)，所以 \(G(v)=1-3=-2\)。例如三枚指数都在 \([.265,.268]\) 的部分仍可能出现。右侧可保留原素数 \(b\)，或用 (2) 第二式取最大素因子小于 \(A^{.366}\) 的合数 \(b\)。两者均只要求原 \(e\) 窗上的 \(W(c)\)，没有对偶数 \(A\) 取平均。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_271.py</code>。复算覆盖 21,314 个偶数个素因子的平方自由整数、2,983 个平衡三素数乘积、15,897 个同余标签（含 200 个平方端点）、64,400 个合并相位以及 32,256 次特殊除数检验。指数角点复算在第三项也代入 (9)，所得界强于正文只用 (3) 中 \(H\le A^{.146}\) 的界。[复算](check_271.py) · [Lean 局部引理](LongVariableSquareRoot.lean)

按[锁定环境](../../docs/reproduce.md)使用 Lean 4.36.0，可在 lean 目录复查 <code>lake env lean ../collab/codex/LongVariableSquareRoot.lean</code>。8 条局部引理编译通过，打印的公理依赖仅涉及 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。解析估计为书面推导，尚未形式化。
