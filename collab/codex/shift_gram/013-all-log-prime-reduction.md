# 每个目标上任意负对数幂精度的左素数规约

这一篇把 [266 式 (12)](../266-both-marked-primes-in-the-endpoint-dispersion.md) 的短标记和 [moments/002 式 (2)](../moments/002-reducing-the-left-cofactor-to-one-prime.md) 的两种分组用于**同一批原行**。在标记素数从 \(\exp(\sqrt L)\) 到 \(A^{.127}\) 的整个区间上，不先要求 \(a\) 没有更小的素因子。这样在无标记行上有一次完整的 Möbius 消去。所得误差可取任意负对数幂，精度高于 moments/002 式 (3) 中沿用的 \(A L^{-1/64}\)。以下均为书面推导，不假设 GRH。

## 1. 精确结果及用途

取 \(A\) 为任意充分大的整数，\(L=\log(2A),\ U=\lfloor A^{1/16}\rfloor,\ D=\lfloor A^{1/4}\rfloor\)。取 [005](005-exceptions.md) 的 \(I_A,\mathcal B_A\)。在
\[
       av+bc=A,\quad av\in I_A,\quad U<a\le D,\quad v>U,\quad
             b\in\mathcal B_A,\quad c\ge1                          \tag{1}
\]
上可另取 \(a,v,av,b\) 各自的一个整数区间，任何开闭方式均可。记这些条件合起来为 \(\mathcal D\)。固定 \(0<\rho<1/16\)，允许两个任意实端点 \(A^\rho\le R_1,R_2\le U\)。置
\[
 \begin{split}
 S(\mathcal E)&=\sum_{\mathcal D,\ \mathcal E}
       M_{R_1}(a)\Lambda(v)(\log b)M_{R_2}(c),\\
 \mathcal P&=\{p\in\mathbb P:\exp(\sqrt L)<p\le A^{127/1000}\},\qquad
 \omega_{\mathcal P}(a)=\#\{p\mid a:p\in\mathcal P\},\\
 P_A(\mathcal D;R_2)&=
     \sum_{\substack{\mathcal D,\ a,v\ {\rm prime}\\
                    a>A^{127/1000},\ (av,A)=1}}
        (\log v)(\log b)M_{R_2}(c).
 \end{split}
\]
这里 \(M_t(w)=\sum_{i\mid w,\ i\le t}\mu(i)\)。对任意固定 \(J_*>0\)，在上述全部端点上一致有
\[
 \boxed{\begin{split}
 |S(\omega_{\mathcal P}(a)>0)|&\ll_{\rho,J_*} A L^{-J_*},\\
 S(1)&=P_A(\mathcal D;R_2)+O_{\rho,J_*}(A L^{-J_*}).
 \end{split}}                                                       \tag{2}
\]
特别地，\(R_1\) 可在整个正幂区间改变而只影响误差。取原窗及 \(R_1=R_2=U\) 时，\(S(1)=\mathcal T_A\)，且
\[
               \mathcal I_A=P_A(\mathcal D;U)+O_{J_*}(A L^{-J_*}). \tag{3}
\]
此处 \(\mathcal I_A\) 是 [2bd154 的复次弧积分](../../../docs/statement.md)。由 [005 式 (4)](005-exceptions.md) 比较主弧，再用 [006 式 (6)](006-simultaneous-windows.md) 扣短中心即得 (3)。中央开区间中 \(v>A^{.70}\) 自动满足 006 的长变量下限，高次素数幂的费用为 \(O(A^{3/4+o(1)})\)。第 2–6 节只证第一行，第二行的独立算术步骤在第 7 节。

## 2. 分出非单位部分和权重

下文凡指数用到 \(A^{o(1)}\)，均可取任意小的固定幂损失。只有另有固定幂余量时才这样做。特别地，短标记 \(N\) 的下端不允许用 \(A^{o(1)}\) 支付对角。

令 \(n=av\)。原权、下文插入的整除条件及其截断改动，对每个 \(n\) 计入全部真行后的绝对值均受 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 控制，平方和 \(O(AL^{O(1)})\) 由 Cauchy 和固定阶除数矩给出。先删高次素数幂 \(v\)，再限 \(n\ge A/L^{C_0}\)，\(C_0\) 取决于所需精度。第一步只动 \(O(A^{3/4}L)\) 个标签，第二步用上述平方矩。若 \(n\) 被某个 \(p\in\mathcal P,\ p\mid A\) 或某个 \(p^2,\ p\in\mathcal P\) 整除，同样删去。相应的母整数总数至多
\(O(AL\exp(-\sqrt L))\)。也可删 \(v\mid A\)，因 \(v>A^{.70}\)。

在有标记的行等分选一枚 \(p\mid a,\ p\in\mathcal P\)，写 \(a=p a_1\)。当 \(p\nmid a_1\) 时，连同等分权在内，左系数为
\[
   \frac{\log v}{1+\omega_{\mathcal P}(a_1)}
       \sum_{\substack{i\mid a_1\\R_1/p<i\le R_1}}\mu(i).           \tag{4}
\]
这是将含 \(p\) 与不含 \(p\) 的除数相减。即使 \(a_1\) 有许多极小素因子，(4) 仍然准确。后续可去掉对 \(p\nmid a_1\) 等的要求，并恢复被删的非合格母整数，只保留 \(p\nmid A\) 及 \(v\) 为真素数。用新权计入的改动仍由上述平方矩控制。

在右列写 \(e\mid c,\ e\le R_2\)，非零权时 \(e\) 平方自由。取
\[
 g=(e,A),\qquad e=g l j_0,\qquad (l j_0,A)=1,\qquad
            W=\exp(C_1(\log L)^2).
\]
\(l,j_0\) 的一项将恒等于 1。若 \(g>W\)，则 \(g\mid n,A\)。由 [012 式 (7) 后的 Euler 乘积](012-two-divisor-windows.md)，
\(\sum_{g\mid A,\ g>W}1/g\ll L^{60-C_1}\)。
先取 \(C_1\) 足够大，删去这些真行。固定余下的平方自由 \(g\mid A\)。由 \(p\nmid A,\ v\nmid A\) 得 \(g\mid a_1\)。将
\[
      x=A/g,\qquad m=(a_1/g)v,\qquad
      q=b l j_0
\]
代入，\(be\mid A-n\) 正好变成 \(q\mid x-pm\)，且 \((q,x)=1\)。在原行上 \(c=(A-n)/b>0\) 自动成立。若恢复 \(v\mid A\) 的标签，保留 \(g\mid a_1\)，只触及前述已付误差。不能直接令 \(g=1\)。

取 \(p\asymp N,\ m\asymp M,\ b\asymp B,\ e/g\asymp F\) 的倍区间，\(1\) 允许单独成段，\(MN\asymp_{\log}x\) 表示相差至多固定对数幂。对应 \(l,j_0\) 的尺度为 \(P,J\)。取
\[
 \begin{array}{c|cc|cc}
    &l& j_0 &(P,J)&T=NJ\\ \hline
     p\le A^{.064}&1&e/g&(1,F)&NF\\
     p>A^{.064}&e/g&1&(F,1)&N
 \end{array}
 \qquad
    T\ll A^{.127},\quad F\ll A^{1/16}/g,\quad P/N\ll_H L^{-H}
                                                                    \tag{5}
\]
对任意固定 \(H>0\) 成立。第一行用 \(.064+1/16=.1265\)，第二行有 \(.064-1/16=.0015\)。

在 \(p,a_1,i,v\) 各自的倍区间上再作相对宽度 \(L^{-C_2}\) 的小格，单变量窗口精确保留。也可把 \(m\) 的倍区间直接作为长列条件。只取 \(pa_1,pi,p a_1v\) 的端点条件均完整满足的格。碰到这些端点的真行，其某个母除数 \(d=pa_1\) 或 \(pi\) 落在尺度 \(Z\ge A^\rho/2\) 的相对 \(O(L^{-C_2})\) 端带内，或 \(n\) 本身落入这样的端带。前者按倍数至多涉及 \(O(A(L^{-C_2}+1/Z))\) 个 \(n\)，后者至多 \(O(AL^{-C_2}+1)\) 个。对所有 \(g\) 合起来使用同一端带并集，再用平方矩，故不需为每个 \(g\) 再付一次真行费用。无 \(g\) 依赖的单变量截断 \(b\) 与 \(l j_0\le R_2/g\) 仍保持精确。这里格子选择不依赖 \(l,j_0\) 的数值。

于是短列 \(\alpha_p\) 是单个区间上的素数指标，限 \(p\nmid A\)，列 \(m\) 含余下的全部左权。固定 \(m\) 后，分解 \(m=(a_1/g)v\) 和 \(i\mid a_1\) 的总权至多 \(L^{O(1)}\tau(g)^{O(1)}\tau(m)^{O(1)}\)。故在 \(l,m\) 上，含 \(\mu(l)\) 的外权平方和至多 \(PM L^{O(1)}\tau(g)^{O(1)}\)。

## 3. 单位中心与完整周期

写
\[
 D_q(t)=\mathbf1_{t\equiv x\bmod q}-\mathbf1_{(t,q)=1}/\varphi(q).
\]
取 \(\beta_b\) 含原区间素数指标、\(b\nmid A\) 及 \(\log b\)，\(\gamma_{j_0}\) 含短区间、\((j_0,A)=1\) 及 \(\mu(j_0)\)。采用 [266 式 (5)](../266-both-marked-primes-in-the-endpoint-dispersion.md) 的非负光滑大权 \(\psi\)，在 \([1,2]\) 至少为 1，紧支于正轴，Fourier 衰减 \(\ll\exp(-c\sqrt{|t|})\)。所需方差为
\[
 V=\sum_{\substack{l\asymp P\\(l,A)=1}}\sum_m\psi(m/M)
        \left|\sum_{p,b,j_0}\alpha_p\beta_b\gamma_{j_0}
                   D_{lbj_0}(pm)\right|^2
       \ll_{D_*} M N^2 P^{-1} L^{-D_*}                             \tag{6}
\]
对任意固定 \(D_*>0\)。若 \(l\) 或 \(j_0\) 恒为 1，相应的和取单项。(6) 与 [moments/002 式 (5)](../moments/002-reducing-the-left-cofactor-to-one-prime.md) 同形，这里还要对 \(N\) 下端、\(g\) 及实际左权一致。以下给出所需验证。

展开平方，写 \(k_i=b_i j_{0,i},\ \delta=(k_1,k_2),\ d=l\delta,\ q_i=l k_i,\ \mathcal L=[q_1,q_2]\)。两项均只需 \((p_i,q_i)=1\)。中心化乘积的完整周期均值为
\[
        \mathcal L^{-1}
              (\mathbf1_{p_1\equiv p_2\bmod d}-1/\varphi(d)).
\]
这是因为每份真同余的 \(m\) 是单位类，两份相容的条件为 \(p_1\equiv p_2\bmod d\)。真与中心、中心与真、两中心的无符号周期平均皆为 \(1/(\mathcal L\varphi(d))\)。在这三项中以光滑完整周期均值替换真计数，展开单位指示后每个进程的误差为 \(O(1)\)，总费用
\(\ll A^{o(1)} N^2 BJ\)，相对 (6) 的尺度仅 \(A^{o(1)} BF/M\ll A^{-.30}\)。

取 \(\Delta=L^{C_3}\)。在 \(\delta\le\Delta\) 的完整周期中，写 \(V_d\) 为短素数在模 \(d\) 各单位类的计数减其单位平均后的平方和。因为 \(Q_0=2P\Delta<N/2\) 对充分大 \(A\) 成立，每个 \(p\) 均与 \(d\) 互素。各列分别再删 \(p_i\mid k_i\) 只动 \(O(L)\) 项，故两个中心化计数向量的内积至多 \(O(V_d+L^2)\)。需要
\[
                \sum_{d\le Q_0}V_d\ll_H N^2 L^{-H} .               \tag{7}
\]
第一行分组 \(P=1\)，有 \(\log N\gg\sqrt L\)，故 \(Q_0\ll(\log N)^{2C_3+1}\)。在各个端点用 [Siegel–Walfisz 定理](https://kskedlaya.org/ant/chapter-11.html) 并去掉 \(p\mid A\) 的 \(O(L)\) 项即得。第二行 \(\log N\asymp L\)。由特征正交，将非主特征按本原导子 \(h>1\) 分组，因 \(p>Q_0\) 无诱导误差，所附权至多
\(\sum_{h\mid d,\ d\le Q_0}1/\varphi(d)\ll L^2/\varphi(h)\)。这是用 \(\varphi(hj)\ge\varphi(h)\varphi(j)\) 得到的。对 \(h\le L^{C_4}\) 仍用上述素数定理，对 \(h\asymp R>L^{C_4}/2\) 用 [乘性大筛](https://kskedlaya.org/ant/chap-largesieve2.html)，费用为
\(O(L^2(N^2/R+NR))\)。由于 \(Q_0/N\ll A^{-.0014}\)，取 \(C_4\) 足够大即得 (7)。模 1 的方差为零。固定 \(l,\delta\) 时
\(\sum_{(k_1,k_2)=\delta}1/\mathcal L\ll 1/(l\delta)\)，由放宽至尺度 \(BJ\) 的所有整数得到，\(b_i>j_{0,i}\) 使每个原标签唯一。对固定 \(\delta\) 用 \(l\asymp P\) 和 (7)，即可合计全部小公因子均值。

对于 \(\delta>\Delta\)，完整周期用 \(O(N^2/d+N)\) 个相容对和 \(O(N^2/\varphi(d))\) 的中心项，再用上述倒周期和，费用
\[
                  \ll L^{O(1)}(MN^2/(P\Delta)+MN).
\]
真乘积也有同样上界。对 \(X_i=|x-p_i m|>0\) 用 \(\tau(X_1)^2+\tau(X_2)^2\) 控制标签数，正性由 \(p_i\nmid A\) 得到。前一项先固定 \(p_1,m\)，从 \(X_1\) 的除数选 \(l,\delta\)，再按同余条件计数 \(p_2\)，至多 \(O(1+N/(P\Delta))\) 种。所需的固定阶 \(\tau(X_1)\) 矩对 \(p_1,m\) 求和为 \(O(MN L^{O(1)})\)，由 \(p_1m\) 的除数重数、Cauchy 和 \(MN\asymp_{\log}x\) 得到。另一项对称。对 \(p_1=p_2\) 的真乘积和相应真均值，按同一除数计数及倒周期和仅费 \(O(MN L^{O(1)})\)。先在完整周期里作完中心相消，再从真乘积减真均值的差里删去相等素数。取 \(C_3\) 足够大并用 (5)，这些误差皆满足 (6)。

## 4. 非零频率和不损小标记的对角

固定 \(\delta\le\Delta\)，此时 \(\delta\mid j_{0,i}\)，因为 \(b_i\) 是远大于 \(J,\Delta\) 的素数。置
\[
 j_i=j_{0,i}/\delta,\qquad f=\frac{p_1-p_2}{l\delta}\ne0,\qquad
 R=p_2 j_1,\quad S=p_1 j_2,\quad X'=RS .
\]
单位条件及精确公因子条件合为
\((Rb_1,Sb_2)=1,\ (p_1p_2,l\delta)=1\)。写 \(mp_i=x+l\delta b_i j_i t_i\)，消去 \(m\) 给
\(p_2b_1j_1t_1-x f=p_1 b_2j_2t_2\)。
于是对 \(m\) 作 Poisson，真计数减真均值恰为非零频率和，各项为
\[
 \frac M{\mathcal L}\widehat\psi(h M/\mathcal L)
       {\rm e}\!\left(\frac{x h}{p_1\mathcal L}\right)
       {\rm e}\!\left(\frac{x f h\,\overline{Rb_1}}{S b_2}\right),
 \qquad \mathcal L=l\delta b_1 j_1 b_2 j_2 .                        \tag{8}
\]
置
\[
 E=B^2/A\ll1,\qquad H=L^4 P B^2 J^2/M,\quad
 Z=(NJ/\delta)^2,\quad Y=NH/P,\quad K_0=Y Z .
\]
可截至 \(0<|h|\le H\)，尾项合计 \(O(A^{-10})\)。若 \(H<1\) 即结束。这里 \(H\asymp_{\log}g E T F,\ Y/Z\ll L^{O(1)}g E,\ K_0\ll L^{O(1)}g E T^4\)。特别地，在接下来的实相位求导中使用的是 \(x\)，有
\(xH/(N\mathcal L)\ll L^{O(1)}\)，因为 \(MN\asymp_{\log}x\)。在 \(b_1/B,b_2/B\) 上作矩形分部求和，提出 \(M/(P B^2 J^2)\)，只损固定对数幂。两条 \(b_i\) 列的剩余光滑实权分离后，内权至多 \(L^{O(1)}\)。这一步可写成对矩形前缀的积分，按混合导数的一致包络提出，积分参数固定时所有 \(b_i\) 窗口不依赖内标签。

如 [266 式 (6)](../266-both-marked-primes-in-the-endpoint-dispersion.md)，把每个素数独立等概率染红或蓝，要求 \(R\) 的素因子全红、\(S\) 的素因子全蓝，乘 \(2^{\omega(R)+\omega(S)}\) 取平均，恰恢复 \((R,S)=1\)。对固定染色只在 \(b_1,b_2\) 上作 Cauchy，去掉两列素数权，用非负光滑大权扩大所得的平方和。两份内标签用下标 \(i=1,2\)，各自含原来的两枚素数、\(l,j_1,j_2,h\)。写
\[
 r=R_1'R_2',\quad s=S_1'S_2',\quad X_i'=R_i'S_i',\qquad
 y=f_1 h_1 X_2'-f_2 h_2 X_1' .
\]
撇号在这里区分两份的 \(R,S\) 与定理中的截断。所有 \(R_i',S_j'\) 互素，\((rs,x)=1\)，但同色双方不必互素。合并逆元相位后，按每对标签求的几何和为
\[
       \sum_{\substack{k,t\ge1\\(rk,st)=1}}
         w_1(k/B)w_2(t/B)
                  {\rm e}\!\left(\frac{x y\overline{r k}}{s t}\right).
                                                                        \tag{9}
\]
\(k,t\) 是放宽后的 \(b_1,b_2\)。权 \(w_1,w_2\) 可取固定紧支光滑函数，分别在原尺度上至少为 1。全部 (9) 乘内权后的和记为 \(\mathcal W\)。这一部分方差至多 \(L^{O(1)}(M/(P B^2J^2))B\sqrt{\mathcal W}\)，故只需
\[
         \mathcal W\ll_{D_1} \mathcal D_0 L^{-D_1}
             \quad\text{对任意固定 }D_1>0,\qquad
                         \mathcal D_0=B^2 T^4 .                       \tag{10}
\]
(10) 右端的对数次数与频率上限无关。

**\(y=0\)**。对一份标签，令 \(G=(|f|,X'),\ b_*=X'/G,\ a_*=f/G\)。由于 \(p_1,p_2\) 不同且 \((p_1p_2,f)=1\)，有 \(p_1p_2\mid b_*\)。给定 \(b_*\)，选 \(p_1,p_2\) 至多 \(\tau(b_*)^2\) 种，选 \(l\mid p_1-p_2\) 至多 \(O_\epsilon(N^\epsilon)\) 种，随即确定 \(f\)。选 \(G\mid f\) 仍只有 \(O_\epsilon(N^\epsilon)\) 种，恢复 \(j_1 j_2=b_*G/(p_1p_2)\) 后分解数至多 \(\tau(b_*)\tau(G)\)。染色乘数至多 \(\tau(X')\)（这里 \((R,S)=1\)），也只需 \(\tau(b_*)\tau(G)\)。所以固定一个分母时，不计频率的绝对权总数为
\[
                    O_\epsilon(L^{O(1)}N^\epsilon\tau(b_*)^{4})
\]
（先将各处的 \(\epsilon\) 缩小）。这保留了大分母上的除数矩，并未对 \(A\) 取任意小幂的包络。

若两个约分分数乘频率相等，分母 \(u,v\) 给 \(u/(u,v)\mid h_1,\ v/(u,v)\mid h_2\)，一个频率确定另一个。非零频率对数至多 \(2H(u,v)/\max(u,v)\)。对所有 \(u,v\ll T^2\)，
\[
     \sum_{u,v\ll T^2}\tau(u)^4\tau(v)^4
                          \frac{(u,v)}{\max(u,v)}
                            \ll T^2 L^{O(1)}.
\]
事实上写 \(u=d u',v=d v'\)，分出公因子 \(d\) 后放宽余下互素性，用 \(\tau(d)^8\) 及
\(\sum_{u',v'\le W'}\tau(u')^4\tau(v')^4/\max(u',v')\ll W'L^{O(1)}\)，末式按最大值的倍区间用固定阶除数矩。于是
\[
        |\mathcal W_0|/\mathcal D_0
          \ll_\epsilon L^{O(1)} N^\epsilon H/T^2
          \ll_\epsilon L^{O(1)} N^\epsilon g P/N .                  \tag{11}
\]
第一行 (5) 有 \(g\le W\le N^{1/8}\)，第二行有 \(gP\ll A^{1/16},\ N\gg A^{.064}\)。取 \(\epsilon=1/1000\)，均足以省任意固定对数幂。这里直接在分母上求矩，避免在着色之前再按大除数个数截断。

## 5. 非零差值和两尖点的谱界

以下各处都有固定幂余量，故 \(g\le W=A^{o(1)}\) 的损失可合进小幂。对 \(y\ne0\) 分符号并按 \(r,s,y\) 合并内权为 \(c_{r,s,y}\)。若 \(1/2\le K\ll K_0\)，则
\[
        \sum_{r,s}\sum_{|y|\asymp K}|c_{r,s,y}|^2
            \ll A^{o(1)} (HZ)^2\left(\frac1H+\frac{K}{K_0}\right).
                                                                        \tag{12}
\]
这里 \(r,s,X_i'\asymp Z\)。固定 \(r,s\) 时，由 \(rs=X_1'X_2'\) 拆回所有非频率标签只费除数重数，特别 \(l\mid p_1-p_2\ne0\)。固定两组标签写 \(d'=(X_1',X_2')\)。按 \(f_i h_i\) 两个未知量，给定 \(y\) 时解数至多 \(O(1+Yd'/Z)\)，由线性方程的步长得到。固定第二份后，上界对第一份全部非频率标签之和为 \(O(A^{o(1)}Z)\)，因
\(\sum_{X_1'\ll Z}(X_1',X_2')\ll Z\tau(X_2')\) 且 \(Y/Z\ll A^{o(1)}\)。另一方面，固定 \(h_1\) 后 \(h_2\) 至多 \(O(1+K/(|f_2|Z))\) 种。第二份所有非频率标签的 \(1/|f_2|\) 总和至多
\[
        A^{o(1)}(J/\delta)^2
           \sum_{p_1\ne p_2\asymp N}\frac{P\delta}{|p_1-p_2|}
                  \ll A^{o(1)} ZP/N .
\]
这是整数差的调和和，\(l\) 的可能数已用除数界。总重数乘最大重数，再计 \(O(H)\) 个 \(h_1\)，即得 (12)。

对 (9) 的 \(k\) 作 Poisson，得到
\[
  \sum_{(t,r)=1}w_2(t/B)\frac B{st}
      \sum_{j\in\mathbb Z}\widehat w_1(j B/(st)) S(x y\bar r,j;st).
\]
\(j=0\) 时用 Ramanujan 和界及
\(\sum_{t\asymp B}(t,xy)/t\ll\tau(|xy|)\)，每份标签对的费用 \(\ll A^{o(1)}B\)。相对 (10) 至多 \(A^{o(1)} H^2/B\)，指数不超过
\(2(.127+1/16)-111/256<-.054\)。

在 \(j\ne0,\ |j|\asymp D'\ll A^\xi s\) 时取任意小的 \(\xi>0\)，高于该范围的总费用由快速衰减可忽略。用 [274 式 (3)](../274-the-third-and-fifth-orders-after-the-fourth-moment.md) 的两尖点谱估计，层 \(q=rs\)，固定指标取 \(x\)，满足 \((x,q)=1\)。该估计由 [moments/001](../moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 给出。其固定指标和四阶矩证明同 [001 第 3 节](001-weighted-fixed-index.md) 在 \(B_{\rm sp}=1\) 时的证明，第二列换到 Atkin–Lehner 尖点。具体的 Kloosterman 和为 [Pascadi 的引理 B 式 (3.12)](https://arxiv.org/html/2404.04239#S3)，模数为 \(s\sqrt r\,t\)。该尖点的 Fourier 列由酉 Atkin–Lehner 变换给出，它与层外 Hecke 算子交换，故同样用固定指标二阶矩及短列四阶矩。小 Bessel 参数另付其 \(-2\vartheta\) 次幂，\(\vartheta=7/64\)。没有使用高于四阶的矩或次凸性假设。

提出 \(B\sqrt r\)。在 \(j/D',|y|/K\) 上作 [002 第 4 节](002-inverse-sum.md) 的光滑 Fourier 分离，余下 Bessel 窗尺度
\[
   Z_{\rm sp}=\frac{4\pi\sqrt{x K D'}}{s\sqrt r B}
            \asymp_{\log}\sqrt{\frac K{K_0}\frac{D'}s}.
\]
这里用 \(xH\asymp_{\log}N P B^2 J^2,\ Z\asymp T^2/\delta^2\) 及 \(\delta\le L^{C_3}\)。归一化导数可直接用 \(u^a\widehat w_1^{(a)}(u)\) 的有界性，固定的 \(r,s\) 不必共用 Fourier 系数。有
\((D')^2/q,\ K/q\ll A^{O(\xi)+o(1)}\)。故对固定 \(r,s,D',K\) 的费用至多
\[
 A^{O(\xi)+o(1)} B\sqrt{rD'}\,
 A^{\vartheta/2}(1+\sqrt A/T^4)^{1/4}
 \left(1+\left(\frac{K_0 s}{K D'}\right)^\vartheta\right)
                                      \|c_{r,s,\cdot}\|_{2,K}.
\]
在 \(D'\) 上因 \(\vartheta<1/2\) 可用 \(s\) 作上界，付 \(A^{O(\xi)}\) 即可。对 \(O(Z^2)\) 对 \(r,s\) 用 Cauchy 和 (12)，注意
\((1+(K_0/K)^{2\vartheta})(1/H+K/K_0)\ll 1+K_0^{2\vartheta}/H\)。
除以 (10) 的尺度平方后，全部非零部分给
\[
\begin{split}
 \frac{|\mathcal W_*|^2}{\mathcal D_0^2}
 &\ll A^{\vartheta+O(\xi)+o(1)}
   (1+\sqrt A/T^4)^{1/2}\frac{T^4H^2}{B^2}
                      (1+K_0^{2\vartheta}/H)\\
 &\ll A^{-1+\vartheta+O(\xi)+o(1)}
       T^6 F^2(1+\sqrt A/T^4)^{1/2}
             (E+ E^{2\vartheta}T^{8\vartheta-1}/F).                 \tag{13}
\end{split}
\]
因 \(8\vartheta-1=-1/8,\ E\ll1,\ T,F\gg1\)，最后括号有界。写 \(t_0=\log_A T\)，则幂指数除小损失外至多
\[
     -1+7/64+6t_0+1/8+\max(0,1/4-2t_0)
       \le\begin{cases}
                -1/64 & (t_0\le1/8),\\
                -29/8000 & (1/8<t_0\le.127).
            \end{cases}
\]
尺度中的常数倍只损 \(A^{o(1)}\)。先缩小 \(\xi\) 和各处任意小幂，合并 (11)–(13) 得 (10)，从而证得 (6)。

## 6. 合计 \(g\) 与还原完整的右侧前缀

对每个物理格先在 \(l,m\) 上作 Cauchy。由 (6) 与第 2 节的外权平方和，把真指示换成单位中心，误差至多
\[
                 \frac A g \tau(g)^{C} L^{-D_*/2+O(1)}
\]
对某个固定 \(C\)。已固定的物理格数、倍区间数均至多为固定对数幂。先依 \(J_*\) 选取 \(C_0,C_1,C_2\)，再给 (6) 选择足够大的 \(D_*\)，该证明中的 \(C_3,C_4\) 最后确定。用 \(\sum_{g\le U}\tau(g)^C/g\ll L^{O_C(1)}\) 合计，因此不需要 \(\#\{g\mid A\}\) 的多对数上界。

恢复所有 \(l,j_0\) 段，固定一个左标签、\(b,g\)。若 \((pm,b)>1\) 则中心为零，否则完整中心为
\[
       \frac{\mu(g)}{b-1}
          \sum_{\substack{u\le R_2/g\\(u,Apm)=1}}
                       \frac{\mu(u)}{\varphi(u)}
                    \ll_{\rho,H} \frac{L^{-H}}{b-1}.                \tag{14}
\]
此处 \(u=l j_0\)，仅有一种写法。因为 \(b>U\)，故与 \(u\) 互素。重要的是 \(R_2/g\ge A^{\rho/2}\) 且物理格不另切 \(u\)。

为说明一致性，令 \(D'=Apm\)，则 \(\mu(u)\mathbf1_{(u,D')=1}/\varphi(u)\) 是 \(\mu(j)/j\) 与乘性函数 \(w\) 的卷积，其中 \(w(p^k)=p^{-k}\) 若 \(p\mid D'\)，否则 \(w(p^k)=-p^{-k}/(p-1)\)，\(k\ge1\)。取 \(\theta=1/\log L\)，分 \(p\le L^2\) 及其余素数，如 [012 第 3 节](012-two-divisor-windows.md) 得
\(\sum_d |w(d)|d^\theta\ll L^{O(1)}\)，用到 \(D'\ll A^{O(1)}\)。在 \(d\le\sqrt{R_2/g}\) 部分对 \(\mu(j)/j\) 用 [无条件 Mertens 界](https://arxiv.org/abs/2208.06141) 分部求和，在其余部分用上述绝对矩，即为 (14)。最后 \(\sum_b(\log b)/(b-1)\ll L^2\)，左标签总重数用第 2 节的长列包络及 \(MN\ll A/g\) 合计。故 (14) 给任意所需精度。还原第 2 节各项删改，证得 (2) 第一行。

## 7. 无标记行上何时权重精确为零

设 \(z=\exp(\sqrt L)\)，无标记的 \(a\) 分解成 \(a=w r\)，\(w\) 的所有素因子 \(\le z\)，\(r\) 的所有素因子 \(>A^{.127}\)。因为 \(2\cdot .127>.25\)，\(r=1\) 或 \(r\) 为单枚素数，计重数亦然。无论哪种情形，
\[
                 M_{R_1}(a)=M_{R_1}(w).
\]
若 \(w\le R_1\)，右端等于 \(\mathbf1_{w=1}\)。当 \(w=1\) 时必有 \(a=r>U\)，故恰为 (2) 的素数行。这里 \(R_1\) 的下端为正幂十分重要。

若 \(w>R_1\)，令 \(\theta=1/\sqrt L\)。这些母整数 \(n\) 均有一个这样的光滑除数，故其数目至多
\[
  A\sum_{\substack{w>R_1\\P^+(w)\le z}}\frac1w
    \le A R_1^{-\theta}\prod_{p\le z}(1-p^{-1+\theta})^{-1}
    \ll A L^{O(1)}\exp(-\tfrac12\rho\sqrt L).
\]
因 \(p^\theta\le\exp(1)\)，且 \(\sum_{p\le z}1/p\ll\log\log(3z)\) 由 Chebyshev 界分部求和即可。由平方矩这段绝对费用小于任意负对数幂乘 \(A\)。最后去掉 \(v\) 为高次素数幂或 \((av,A)>1\) 的素数行，因 \(a>A^{.127}, v>A^{.70}\)，涉及 \(O(A^{1-.127}L+A^{3/4}L)\) 个母整数。上述步骤证明 (2) 第二行及 (3)。

**剩余问题。** 仍须在原全窗 \(\mathcal D\) 对每个充分大的偶数 \(A\) 证明
\[
 \sum_{\substack{av+bc=A,\ av\in I_A,\ c\ge1,\ (av,A)=1\\
            A^{.127}<a\le D,\ v>U,\ a,v\ {\rm prime},\
                 b\in\mathcal B_A}}
             (\log v)(\log b)M_U(c)=o(A).
\]
(3) 只将真实左列缩到这一列，并未证明这个估计。这里的新用途是能在固定任意 \(K\) 的 \(A L^{-K}\) 阈值上使用该列，而不受 \(K<1/64\) 的比较误差限制。
