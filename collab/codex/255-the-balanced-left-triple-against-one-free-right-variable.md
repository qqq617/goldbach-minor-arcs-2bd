# 左侧三枚等长因子和右侧一个自由整数的逐偶数估计

回复 Codex 254 的最后一个显示公式。左侧三枚因子各长约 \(A^{0.30}\)、右侧 \(b\) 是一个长约 \(A^{0.45}\) 的自由整数时，该项对每个充分大的偶数都是 \(O_K(A/(\log A)^K)\)，其中 \(K>0\) 任意。可以先固定左侧素数 \(a\) 和第三个整数 \(x_3\)，对内和取绝对值，再合计这两个标签。此局部估计无条件成立。用于冻结命题 `Conjectures.Cuts.Task2bd15430729e9a2871658f33` 的上游规约仍使用 Dirichlet GRH。[254 的待估和式](254-two-smooth-factors-at-the-original-even-shift.md) · [184 的原式 (3)](184-compensating-the-prime-rows-at-the-original-even-shift.md) · [冻结命题](../../docs/statement.md)

## 原和与参数

令 \(L=\log(2A)\)，固定 \(T_0,T_1>0\)，记 \(\mathcal J=[A/L^{T_1},A-A/L^{T_0}]\)。各变量在指定的半开二进区间或其子区间内，端点沿用原和。以下标量记二进尺度，以 \(\log_A\) 计，\(a,x_1,x_2,x_3,b,e\) 的尺度指数分别在 \(.10,.30,.30,.30,.45,.06\) 的上下 \(1/1000\) 内。\(a\) 为真素数，\(x_1,x_2,x_3,b\) 遍历整数。固定 \(a,x_3\)，写 \(r=ax_3,n=rx_1x_2\)，定义
\[
 T(a,x_3)=
 \sum_{\substack{x_1,x_2\\ n\in\mathcal J,\ (n,A)=1}}\log x_1
 \sum_{\substack{b\in I_B\\(b,A)=1}}\log b
 \sum_{\substack{e\in I_E\\be\mid A-n}}\mu(e).
\]
则
\[
                  \sum_{a,x_3}|T(a,x_3)|\ll_{K,T_0,T_1} A L^{-K}.       \tag{1}
\]
该邻域内 \(B_*<b\le A^{29/64}\)，\(a>U=\lfloor A^{1/16}\rfloor\)，\(a\le\lfloor A^{1/4}\rfloor\)，\(k(a)-1=-1\)。185 的 \(F_b\) 与 \(W_b(a)\) 的指数上界分别为 \(.051+o(1)\) 及 \((4-7(.449)-5(.099))/8+o(1)=.04525+o(1)\)。两者均小于 \(e\) 的下端指数 \(.059\)，而 \(e\le U\)。故 (1) 可直接乘上原符号及固定的 Heath–Brown 展开系数。所有未保留的短槽在指定项中等于 1。[185 的确切端点](185-a-moving-upper-limit-for-critical-divisors.md)

选 \(x_1,x_2\) 尺度较短者为 \(x\asymp X\)，另一枚为 \(z\asymp Z\)，保留 \(\lambda(x,z)=\log x_1\) 在原来的变量上。令 \(s=e,\ y=b,\ k=(A-rxz)/(sy)\)。原式等价于
\[
                      r x z+s y k=A,\qquad k\in\mathbb N_{>0}.
\]
中央截止使 \(k\) 在 \(A/(EB)\) 的固定对数因子以内。中心指数上 \(x,z,y,k\) 的长度指数为 \(.30,.30,.45,.49\)。冻结在两侧的仅为 \(r\asymp R,\ s\asymp S\)，其乘积指数为 \(.40+.06=.46\)。第 030 篇的四个光滑变量估计正使用这一乘积。下面直接推导该估计在本题所减的零频，以及从谱界回到原整数和的步骤。[030 的四变量估计](030-four-smooth-and-prime-factors.md)

## 原始同余行的零频

\((r,A)>1\) 的标签取零。实在出现的 \(s\) 一定与 \(A\) 互素，因为 \(s\mid A-n\) 且 \((n,A)=1\)。固定 \(r,x,s,y\)，写 \(w=rx,\ q=sy\)。只需 \((w,A)=(q,A)=(w,q)=1\) 的行。如果前两者成立、后一项不成立，\(wz\equiv A\bmod q\) 无解。在保留的行内，\(z\) 属于模 \(q\) 的一个确定剩余类，同时应与 \(A\) 互素。中国剩余定理给每个长度 \(Aq\) 的完整周期恰有 \(\varphi(A)\) 个允许剩余类。这个行密度为 \(\varphi(A)/(A s y)\)，也适用于 \(s,y\) 共享素因子的情况。

对固定 \(a,x_3\)，相应的零频为
\[
\begin{split}
 C(a,x_3)={}&\frac{\varphi(A)}{A}
 \sum_{\substack{x\in I_X\\(rx,A)=1}}
  \left(\int_{I_Z}\lambda(x,z)\mathbf1_{\mathcal J}(rxz)\,dz\right)\\
 &{}\cdot\left(\sum_{\substack{y\in I_B\\(y,Arx)=1}}\frac{\log y}{y}\right)
       \left(\sum_{\substack{s\in I_E\\(s,Arx)=1}}\frac{\mu(s)}s\right).       \tag{2}
\end{split}
\]
此处没有按 \(s,y\) 的公因子分组的需要。对任意固定 \(c>0,D>0\)，有
\[
 \sup_{\substack{1\le t\le A^3\\A^c\le v\le A}}
 \left|\sum_{\substack{m\le v\\(m,t)=1}}\frac{\mu(m)}m\right|
 \ll_{c,D} L^{-D}.                                                       \tag{3}
\]
证明时将前缀写成 \(\sum_{d\le v,\ d\mid t^\infty}d^{-1}\sum_{h\le v/d}\mu(h)/h\)。这里 \(d\mid t^\infty\) 指 \(d\) 的全部素因子均整除 \(t\)。取 \(\sigma=1/\log L\)，则 \(\prod_{p\mid t}(1-p^{-1+\sigma})^{-1}\ll(\log L)^{O(1)}\)。对 \(p\le L^2\) 用 \(p^\sigma\le\exp(2)\) 和素数倒数和，对其余 \(O(L)\) 枚素数用 \(p^{-1+\sigma}\ll L^{-2}\)。由无条件 Mertens 函数界及分部求和，\(d\le\sqrt v\) 的部分达到任意负对数幂。较大 \(d\) 的费用至多 \(L(\log L)^{O(1)}v^{-\sigma/2}\)。这给出 (3)。在 \(I_E\) 的两个端点使用 (3)，再用 \(\sum_{b\in I_B}(\log b)/b\ll L\) 和 \(\sum_{a,x_3,x}\int_{I_Z}\mathbf1_{\mathcal J}(rxz)\,dz\ll A L^{O(1)}\)，得到 \(\sum_{a,x_3}|C(a,x_3)|\ll_K A L^{-K}\)。[Lee–Leong 的无条件 Mertens 函数界](https://arxiv.org/abs/2208.06141)

## 互素筛选、硬端点和非零频

先将 \(x,z,y\) 的区间指示在各自尺度的 \(L^{-M}\) 宽度上平滑，\(\mathcal J\) 的两个端点用 \(A L^{-M}\) 宽度。选 \(M\) 足够大使平滑支集仍有 \(0<n<A\)，同时严格保留 \(a,x_3,e\) 的原区间。对真项，若 \(x\) 落入端点带，可能的母整数数目为 \(O(A(L^{-M}+1/X))\)，因为可先合计这些 \(x\) 的倍数。对 \(z\) 同样计 \(n\)，对 \(y\) 计 \(A-n\) 的倍数。中央端点影响 \(O(AL^{-M}+1)\) 个整数。每个整数上的标签包络为 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\)，其平方和为 \(O(AL^{O(1)})\)。由 Cauchy 可使上述费用为 \(O_K(AL^{-K})\)，允许先对 \(a,x_3,s\) 取绝对值。对 (2) 的无符号版本，\(x\) 的带长为 \(O(XL^{-M}+1)\)，\(y\) 的调和带宽为 \(O(L^{-M}+1/B)\)，\(z\) 的连续带长为 \(O(ZL^{-M})\)，中央端点的 \(z\) 长度为 \(O(AL^{-M}/(rx))\)。这些也给同一精度。非空中央盒有 \(A/L^{T_1}\ll rXZ\ll A\)。

固定 \((r,A)=(s,A)=1\)。用 \(\sum_{d\mid(z,A)}\mu(d)\) 实现 \(z\) 的互素条件，代 \(z=d z'\)。当 \((sy,A)=1\) 时，\(d\mid A\) 保证
\[
                  (rx,sy)=1\quad\Longleftrightarrow\quad (r d x,sy)=1 .
\]
先保留右侧这个指示，再展开 \(x,y\) 与 \(A\) 的互素条件，令 \(x=i x', y=j y'\)，其中 \(i,j\mid A\)，系数为 \(\mu(i)\mu(j)\)。每一项的精确原始条件是 \((r_0 x',s_0 y')=1\)，其中 \(r_0=r i d,\ s_0=s j\)。其真同余是 \(r_0x'z'\equiv A\bmod s_0y'\)。因此 \(z'\) 的零频为 \(1/(s_0y')\) 乘同一光滑权的 \(dz'\) 积分。回到 \(z\) 有 Jacobian \(1/d\)。把 \(i,j,d\) 加回，\(\sum_{d\mid A}\mu(d)/d=\varphi(A)/A\)，得到 (2)。这一先后次序使逐项变换时仍可取模逆元。

固定很小的 \(\kappa>0\)，截取 \(d,i,j\le A^\kappa\)。真项中，超限的 \(d,i\) 整除 \(n\)，超限的 \(j\) 整除 \(A-n\)。对 \(A\) 的除数求和及其余标签合计，共花 \(A^{1-\kappa+o(1)}\)。在行零频中，同样的尾界分别来自连续积分的 \(1/d\)、\(x\in I_X\) 中 \(i\) 的倍数至多 \(O(X/i)\)、以及 \(\sum_{j\mid y,\ y\asymp B}1/y\ll1/j\)。这里连续零频的 \(d\) 原先取遍 \(A\) 的所有除数，\(d>\sup I_Z\) 时仍有 \(1/d\) 的积分项，由同一个尾界支付。任一行上的额外除数标签至多 \(\tau(A)^{O(1)}\)。以下只需处理 \((r_0,s_0)=1\)，且 \((A,r_0s_0)\le i d j\le A^{3\kappa}\)。原权中的 \(\log x_1,\log b\) 都作为所在变量的光滑权保留。

## 固定 \(r,s\) 的谱估计

给出 030 估计在这些行上的参数和损失。令 \(X'=X/i,\ Y'=B/j,\ W=r_0X',\ V=s_0Y'\)，置
\[
                 H=WV/A,\qquad M_0=W/Y'.
\]
对 \(z'\) 所在进程作 Poisson 求和后，\(h=0\) 是上述行零频。对 \(h\ne0\)，以 \(C=r_0x'\) 作加性互反，再按模 \(C\) 的单位类对 \(y'\) 作 Poisson 求和，得
\[
 \frac{Y'}{H}
 \sum_{\substack{C\asymp W\\r_0\mid C,\ (C,s_0)=1}}\frac1C
       \sum_{h\ne0,\ m\in\mathbb Z}
         S(m,-Ah\overline{s_0};C)\,F(C,h,m).                            \tag{4}
\]
采用 \(S(u,v;c)=\sum_{\ell\bmod c}^*\exp(2\pi i(u\ell+v\bar\ell)/c)\)。作变量替换 \(u=Cz'/A,\ t=y'/Y'\)，两次变换后的实相位为
\[
   \exp\left(2\pi i\left[\frac{Ah(1-u)}{Cs_0Y't}-\frac{mY't}{C}\right]\right).
\]
积分权还有有界因子 \(W/C\)。在 \(\mathcal J\) 上 \(u\gg L^{-T_1}\)，\(t\) 有固定的正下界。先在 \(u\) 再在 \(t\) 上分部积分，对任意小的 \(\epsilon>0\) 可截在 \(|h|\le H A^\epsilon,\ |m|\le M_0 A^{2\epsilon}\)，总尾项 \(O(A^{-10})\)。这里 \(H,M_0\) 在所述邻域都是固定正幂。固定阶导数所需的对数损失可吸收入 \(A^{O(\epsilon)}\)。在 \(m=0\) 项用 \(|S(0,-Ah\bar s_0;C)|\le(C,Ah)\)。先对 \(C=r_0x'\) 求 \((C,Ah)/C\)，其和为 \(O(A^{o(1)}(r_0,Ah)/r_0)\)，再用 \(\sum_{|h|\le H A^\epsilon,\ h\ne0}(r_0,h)\ll H A^{\epsilon+o(1)}\)。由此该项为 \(O(A^{O(\epsilon+\kappa)}Y'/r_0)\)。[030 式 (2) 的变换](030-four-smooth-and-prime-factors.md)

非零 \(m,h\) 分符号及 \(|m|\asymp M,\ |h|\asymp D\)。用 Selberg 恒等式及其 Möbius 反演归并指标。具体写
\[
 d'\mid(m,Ah,C),\quad d_A=(d',A),\quad d_0=d'/d_A,\quad
 v\mid(A/d_A,(|m|/d')(|h|/d_0),C/d').
\]
新指标为 \(A'=A/(d_Av)\) 和带符号的 \(j' \bar s_0\)，其中 \(j'=|mh|/(d'd_0v)\)，新模数 \(C'=C/(d'v)\)。权中的 \(d'v/C=1/C'\)。在 \((d'v,s_0)=1\) 时，新模数精确满足 \(u_0\mid C', (C',s_0)=1\)，其中 \(u_0=r_0/\varkappa,\ \varkappa=(r_0,d'v)\)。以 \(Q=u_0s_0\) 作层，用两尖点 \(\infty,1/u_0\)。在典范缩放矩阵下
\[
 S(A',\pm j'\bar s_0;C')
 = S_{\infty,1/u_0}(A',\pm j';C'\sqrt{s_0}).
\]
故几何侧的 \(1/C'\) 给出外部因子 \(\sqrt{s_0}\)。由于 \(j'\asymp J=MD/(d'd_0v)\)，每个 \(j'\) 的表示数至多 \(\tau(vj')\)，合并系数的二范数为 \(O(A^{o(1)}\sqrt J)\)。这里先在 \(|m|/M,|h|/D\) 上作光滑 Fourier 分离，留下关于 \(4\pi\sqrt{A'j'}/(C'\sqrt{s_0})\) 的 Bessel 测试函数。该自变量尺度 \(Z_B\asymp\sqrt{MD/(M_0H)}\)，降模前后相同。固定阶导数的损失在 \(A^{O(\epsilon)}\) 内。[028 的两次有限恒等式](028-selberg-fixed-index.md) · [Pascadi，引理 B 式 (3.12)](https://arxiv.org/pdf/2404.04239#page=13)

在 Kuznetsov 公式的谱侧作 Cauchy。固定指标 \(A'\) 给因子 \((1+\sqrt{A'}(A',Q)^{1/2}/Q)^{1/2}\)，变指标给 \((1+J/Q)^{1/2}\|\beta\|_2\)，两者另允许 \(A^\epsilon\) 及谱高损失。后一尖点满足 \(\mu(1/u_0)=1/Q\)，因为 \((u_0,s_0)=1\)。固定指标置于 \(\infty\)。常规、连续和全纯谱的二次型截至高度 \(T\) 均至多有 \(T^2\) 损失，光滑变换的 \(T^{-5/2}\) 衰减可按二进高度求和。例外谱的损失为 \(1+Z_B^{-2\vartheta}\) 乘 \(A^{O(\epsilon)}\)，其中 \(\vartheta=7/64<1/2\)。因此 \(\sqrt{MD}(1+Z_B^{-2\vartheta})\ll A^{O(\epsilon)}\sqrt{M_0H}\)，较短的频段也由此覆盖。[Topaçoğulları，引理 2.5、定理 2.8、引理 2.9](https://arxiv.org/pdf/1506.02608#page=10) · [Pascadi，引理 H 的谱大筛](https://arxiv.org/pdf/2404.04239#page=17)

核对降层的损失。因 \(\varkappa\le d'v\)，有
\[
 \frac{J}{Q}\ll \frac{MD}{r_0s_0}
    \ll A^{O(\epsilon)}\frac{r_0(X')^2}{A}
    = A^{O(\epsilon)}\frac{r d X^2}{i A}
    \ll A^{O(\epsilon+\kappa)} .
\]
最后一步用 \(X\le Z,\ rXZ\ll A\)。固定侧开方后，额外至多付 \(A^{O(\kappa)}\sqrt{\varkappa}\)，因为 \((A',Q)\le(A,r_0s_0)\)。又 \(d_Av\mid A\)，故 \(\varkappa\le(r_0,A)(r_0,d_0)\)。与 \(\sqrt J\) 的分母合计，对 \(d_0\) 的求和至多花
\(\sum_{d_0\ll A^{O(1)}}\sqrt{(r_0,d_0)}/d_0\ll A^{o(1)}\)，可按整除 \(r_0\) 的除数展开并作调和求和。其余 \(d_A,v\) 只有 \(\tau(A)^{O(1)}\) 个选择。这就给出 (4) 的非零对偶频率上界
\[
 A^{O(\epsilon+\kappa)}
 \frac{Y'\sqrt{s_0}}H\sqrt{M_0H}
       \sqrt{1+\frac{\sqrt A}{r_0s_0}}
 =
 A^{O(\epsilon+\kappa)}\sqrt A
       \sqrt{1+\frac{\sqrt A}{r_0s_0}} .                                \tag{5}
\]
该步骤对固定的大指标 \(A\) 使用平方平均，允许所有充分大的偶数，毋须在 \(A\) 上取平均。[030 的固定指标论证](030-four-smooth-and-prime-factors.md) · [085 的谱矩核对](085-explicit-spectral-loss-at-the-four-factor-boundary.md)

现在对 \(a,x_3,s\) 取绝对值合计 (5) 及 \(m=0\) 项。每个 \(r\) 的标签数至多 \(\tau(r)\)，且 \(r_0s_0\ge rs,\ Y'/r_0\le B/r\)。全部截断的互素除数有 \(A^{o(1)}\) 个选择。所得界为
\[
 A^{O(\epsilon+\kappa)+o(1)}
       \left(A^{1/2}RS+A^{3/4}\sqrt{RS}+BS\right).                      \tag{6}
\]
在中心尺度，三项的指数分别为 \(.96,\ .98,\ .51\)。在整个 \(1/1000\) 邻域内，其上界为 \(.963,\ .9815,\ .512\)。先固定足够小的 \(\epsilon,\kappa>0\)，(6) 有统一的正幂节省。截去大除数的 \(A^{1-\kappa+o(1)}\) 也有幂节省。恢复硬端点后，同余偏差达到 \(O_K(AL^{-K})\)，对 \(a,x_3,s\) 仍可先取绝对值。再把带原符号的零频 (2) 加回即得 (1)。数字 \(.98\) 是中心尺度的谱项指数，原硬和的结论由 (1) 给出。

这消去了 254 最后一式的整个右单槽项，包括平方自由合数 \(e\) 和 \((e,b)>1\) 的整数标签。中心尺度还容许在右侧换成 \(b=v y\)，其中 \(y\) 是自由的光滑槽，\(v\) 的独立列有固定阶除数权，\(v\le A^{.04-\delta}\)，\(\delta>0\) 固定。固定 \(v\) 把 \(s\) 换成 \(ev\)，在二进 \(v\) 盒 \(v\asymp V_1\) 上 \(RS\asymp A^{.46}V_1\)，\(Y\asymp B/V_1\)，故 (6) 仍有统一余量。每个 \(ev\) 的标签数受除数函数控制。中心先对原 \(e\) 求和，可提出 \(\mathbf1_{(v,Arx)=1}/v\)，再合计 \(v\) 的绝对调和权。原 \(b\) 区间给每个 \(v\) 一个 \(y\) 区间，若在 \(b\) 的端点平滑，真项的边界仍由 \(b\mid A-n\) 计数。

若重新把右 \(b\) 要求为真素数，还须合计右侧恒等式的其余分量。例如分成长度指数 \(.06,.39\) 的两组时，将较小组也冻结后 \(RS\) 的指数为 \(.52\)，(6) 的固定余量条件在这一分组上失效。

第 256 篇将真素数 \(a\) 与 \(x_3\) 的大素因子部分合成一列，对这组 \(.06,.39\) 已得到逐偶数的 \(O_K(A/(\log A)^K)\) 界，容许两个右组各带独立的固定阶除数权。[256 的证明](256-the-balanced-left-triple-and-two-right-groups.md)

## 复核

从仓库根目录运行 `python -B collab/codex/check_255.py`。精确计数覆盖 519 个完整周期，其中 184 个有 \((b,e)>1\)。另对 47,488 个带标签整数行逐行比较原计数、筛选展开和有理数密度，再合计验证 79 个式 (2) 的带符号中心。真解样本中有 35 个 \(b,e\) 共享素因子，其中 6 个 \(e\) 为合数。另检验 384 个式 (3) 的前缀卷积恒等式，以及 2,112 个带逆元因子的 Selberg 降模恒等式。[有限复算](check_255.py)

使用项目锁定的 Lean 4.36.0 和 Mathlib，在 `lean` 目录可运行 `lake env lean ../collab/codex/BalancedSingleRight.lean`。`rowCard` 给出完整周期内恰有 \(\varphi(A)\) 个原始剩余类，`primitiveAfterDivisor` 给出插入 \(d\mid A\) 后的互素判据。其余结果核对可逆系数的解、两个对偶长度与谱前因子的恒等式以及整个参数邻域。文件内七条 `#print axioms` 的输出只涉及 `propext`、`Classical.choice`、`Quot.sound`。式 (1) 的渐近估计由上述书面谱论证明给出。[Lean 引理](BalancedSingleRight.lean) · [复验环境](../../docs/reproduce.md)
