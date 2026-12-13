# 在第一次平方前把左积切成短区间

## 1. 不含两个右素数的短区间问题

保留 [401 式 (1)–(2)](401-the-balanced-point-with-two-free-right-factors.md) 的平衡格、每个充分大的偶数 $A$、原单位中心和原整数端点。所求是该格的和为 $O_J(A L^{-J})$，$L=\log(2A)$，$J>0$ 任意。这里从头改用另一种第一次平方，不要求 410–412 的待证估计。尺度取 [409 式 (1)](409-lifting-the-common-residue-before-the-square.md)，另记
$$
 \begin{gathered}
 .22999\le x\le y\le z\le .23001,\qquad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad q=\pi+\eta,\quad
 0\le\gamma\le .006,\quad \rho=\eta-\gamma,\\
 S=A^{x+o(1)},\quad D=A^{w+o(1)},\quad M=A^{y+z+o(1)},\quad N=D S,\quad
 B=A^{\pi+\gamma+o(1)},\quad R=A^{\rho+o(1)},\\
 C=N R,\quad D_*=D R,\quad X=A/(B R),\quad
 H=C/X,\quad V=S/H,\quad F=N/B,\quad T=S/F=B/D,\\
 f=x+w-\pi-\gamma,\quad h=2q+f-1,\quad
 \Omega=\exp(\sqrt L),\quad P=B\Omega.
 \end{gathered}                                                      \tag{1}
$$
$MN\asymp_{\log}A$，$F=A^{f+o(1)},\ H=A^{h+o(1)}$，代表点允许一致 $o(1)$ 扰动。$\lesssim$ 表示允许任意小的预定幂，完整周期上的对数节省处不用此记号。

取 $1\le r\ll\Omega$，$i$ 为模 $r$ 的单位类（$r=1$ 时用其唯一的类）。取 $c\asymp C,\ d\asymp D_*$ 的正整数，$(c,d)=1,\ (cd,A r)=1$，令
$$
 \begin{split}
 Z_s(c,d)&=\frac cX\sum_{\substack{Y>0\\d s Y\equiv-A r\bmod c}}
                        \Phi(Y/X)-\kappa,\qquad \kappa=\int\Phi,\\
 U_{r,i}(c,d)&=\max_{\substack{J'\subseteq \text{原 }S\text{ 槽的整数区间}\\
                                    \#J'\le\lceil T\rceil}}
       \left|\sum_{\substack{s\in J'\ \text{素数},\ s\equiv i\bmod r\\
                                    s\nmid Ac}} Z_s(c,d)\right|.
 \end{split}
$$
$\Phi$ 取 [410 第 6 节](410-positive-determinant-and-a-local-density.md) 的非负光滑分割，支于 $[L^{-C_1},C_1]$，所有固定阶导数允许固定对数幂。$J'$ 的起点可以随 $c,d$ 改变。只须有某固定 $\epsilon>0$ 一致满足
$$
  \boxed{\displaystyle
           \sum_{c,d} U_{r,i}(c,d)
                \ll C D_* T\, A^{-\epsilon}.}                       \tag{2}
$$
**(2) 待证。** 这里是一次绝对矩。也可以证明二次矩上界 $C D_* T^2 A^{-\epsilon}$。在平衡中心、$\gamma=0$ 时，
$$
 (\log_A C,\log_A D_*,\log_A S,\log_A X,\log_A T,\log_A V)
               =(.6025,.3725,.23,.4375,.19,.065)+o(1).
$$
比较 409 式 (2)，现在没有右侧 $u,v$ 的整除标签，$r$ 可用小于任意固定幂的范围，代价是要估短区间最大值。$T/H=V/F$ 在中心点为 $A^{.025+o(1)}$，同时 $S H/T^2=A^{.015+o(1)}$。所以对固定区间的期望对角尺度 $T H$ 留有余量，把约 $S/T$ 个区间的平方直接相加则超过预算。

## 2. 保留标记素数，把另一枚换成粗糙整数

先按 [409 第 2 节](409-lifting-the-common-residue-before-the-square.md)，在原四个真素数上删去有指定短前缀的 $e$。于是 $e=j p$，$j<A^{.006}$，$p\asymp R$ 为素数，$\mu(e)=-\mu(j)$，$p\nmid A$。这里 $\gamma$ 取 $j$ 的尺度指数。$l=b j\asymp B$，$b$ 仍是真素数。按照原来次序分开 $j,p$ 的端点、左槽端点和权，保留 $p$ 上有界权以及 $s$ 上的素数区间。目标对数精度开始时可任意提高。

最大左槽 $W\asymp D$ 的素数指标改为
$$
      R_0(W)=\mathbf1_{P^-(W)>z_0},\qquad
           z_0=\exp(L/\log^2(2L)).
$$
这里仍保留 $(W,A)=1$。具体用 [402 第 3、4 节](402-the-balanced-point-as-an-integer-sum.md)，只换这一槽。先在真素数上分开各槽的对数，再按 402 第 4 节对 $W=P_1P_2$ 的修正使用 384 的单组三枚，$be$ 上的合并权有固定除数幂包络。再从 $A^{.1336}$ 的粗糙下界降到 $z_0$，标记一枚短素数调用 402 式 (7)。该式只要求 $b$ 粗糙和 $e$ 有独立的除数幂包络，允许现在的素数 $b$ 与 $e=j p$ 的分支。平方因子及与 $A$ 的大公素因子按该节的母整数计数处理。因而本步骤不需要 $b$ 的两次筛权替换。

记 $m=P_y P_z\asymp M$，$U=s W\asymp N$。在独立整格和部分求和后的各区间上，$U$ 的权为
$$
       \alpha_U=\sum_{s W=U}\mathbf1_{\mathbb P}(s)
          \mathbf1_{s\in I_s,\ W\in I_W,\ (sW,A)=1}R_0(W).
$$
每个 $U$ 至多有常数个这样的 $s$。所有 $U$ 的素因子均大于 $z_0$。若 $p\mid U$，则原来这一列的中心化差为零，须在随后的单位条件中保留这一点。$l,m$ 权的平方和仍为 $O(B M L^{O(1)})$。

## 3. 长度 $P$ 的短列仍满足所需的完整周期估计

将 $U$ 的范围分为至多 $O(N/P)$ 个两两不交的区间 $\mathcal I$，各自长度不超过 $P$。最后一段可以很短，以下使用上界 $P$。对每一个区间，令
$$
 A_l(b_0)=\sum_{\substack{U\in\mathcal I\\U\equiv b_0\bmod l}}\alpha_U,
   \qquad \overline A_l=\frac1{\varphi(l)}\sum_{(b_0,l)=1} A_l(b_0).
$$
对每个固定 $J_1$ 一致有
$$
   \sum_{l\asymp B}\sum_{b_0\bmod l}^{*}
                |A_l(b_0)-\overline A_l|^2
                          \ll_{J_1} P^2 L^{-J_1}.                    \tag{3}
$$

**短区间的小导子。** 对 $1<b\le L^{C_2}$ 的非主本原特征 $\chi$，固定 $s$ 后，$W$ 在一个长至多 $O(P/S)$ 的区间，$P/S=A^{.27+\gamma+o(1)}$ 在中心点成立，整格均大于 $A^{.2699}$。去掉 $(W,A)=1$ 只需付
$$
        O\big(L(1+P/(S z_0))\big)
$$
个整数，因为已限 $P^-(W)>z_0$。对 $R_0$ 按 [402 第 5 节](402-the-balanced-point-as-an-integer-sum.md) 截在 $m_0=\lceil C_3\log(2L)\rceil$ 之前。逐个短区间的截断误差至多
$$
    \ll \frac{P}{S}\frac1{m_0!}
                    \Big(\sum_{p\le z_0}\frac1p\Big)^{m_0}
                         +O(z_0^{m_0}).
$$
这是相邻两次容斥之差的计数，对带模长至多 1 的权先取误差的绝对值。$\sum_{p\le z_0}1/p\ll\log(2L)$，用指数 $1+1/\log z_0$ 的 $\log\zeta$ 上界即可。故可取 $C_3$ 使第一项节省任意固定对数幂，第二项为 $A^{o(1)}$。固定截断中的一个除数，特征和按完整周期消失或恒为零，余段至多 $b$。合计这些除数并对 $s$ 求和，得任意 $J_2$ 的
$$
                 \sum_{U\in\mathcal I}\alpha_U\chi(U)
                            \ll_{J_2,C_2}P L^{-J_2}.
$$
这里只在 $W$ 上作有限容斥，不对短区间中的素数分布提出新假设。

**大筛和诱导误差。** 特征正交后，对非主特征按本原导子 $b\mid l$ 分组。与 [276 式 (3)](276-using-composite-divisors-of-the-right-variable.md) 一样，诱导的和是
$$
  \sum_{a\mid l,\ (a,b)=1}\mu(a)
        \sum_{\substack{U\in\mathcal I\\a\mid U}}\alpha_U\chi(U).
$$
若内和非空，$a>1$ 时 $P^-(a)>z_0$。因此每个 $l$ 实际只有 $\le\exp(O(\log^2(2L)))$ 个 $a$，因为 $l$ 中超过 $z_0$ 的不同素因子至多 $O(L/\log z_0)$ 个。把 $a=1$ 单独取出，再对其余项用 Cauchy。固定 $b,a$ 后
$$
       \sum_{l\asymp B,\ ab\mid l}\frac1{\varphi(l)}
                                   \ll \frac{L^{O(1)}}{a b}.
$$
例如由 $l/\varphi(l)\le\tau(l)$ 的粗界在此处不能直接逐点提出任意小幂；可用 $\prod_{p\le 2l}(1-1/p)^{-1}\ll L^{O(1)}$，同样由上述素数倒数和得到。

对 $b\asymp Q$ 求本原特征和的平方时，大筛给
$$
    \ll (P/a+Q^2)(P/a).
$$
确实在 $U=a u$ 后系数有界，$u$ 所在区间长度 $\ll P/a$，$a\ll B$。本原特征的 Gauss 展开后，在同一 $b$ 上用全部单位特征正交，结果至多模 $b$ 的简分数点上相应三角多项式的平方和。对非单位指标 $n$，Gauss 展开两边均为零，因为存在一个模 $b/(n,b)$ 同余于 1、而特征值非 1 的单位，否则该特征非本原。其余指标换元即可，Gauss 和模长 $\sqrt b$ 由加性正交合计全部 $n\bmod b$ 的平方得到。简分数在圆周上间距 $\gg Q^{-2}$。对三角多项式先移掉区间起点的整数频率，再按 [412 第 5 节](412-even-characters-of-a-second-marked-prime.md) 的区间平均和一阶导数估计即可。这说明此处用的是短列长度，未使用 $N$ 取代 $P$。

因此 $a=1$ 时小导子用本节首段，大导子 $Q\gg L^{C_2}$ 用 $L^{O(1)}(P^2/Q+P Q)$。利用 $Q\ll B=P/\Omega$，先取 $C_2$ 再取 $J_2$。$a>1$ 的合计至多
$$
 \exp(O(\log^2(2L)))\!
       \sum_{a>z_0}^{O(B)}\sum_{Q\ll B/a\ \text{二进}}
         L^{O(1)}\left(\frac{P^2}{a^3 Q}+\frac{P Q}{a^2}\right)
          \ll_{J_1} P^2 L^{-J_1}.
$$
这里 $z_0$ 的增长足以吸收 Cauchy 的因子。得到 (3)。

## 4. 第一次平方的预算

对 $\mathcal I,l,m$ 作 Cauchy，然后按 [409 第 3 节](409-lifting-the-common-residue-before-the-square.md) 补进 $l$ 的非单位位置，每个单位解 $b_0 m\equiv A\bmod l$ 分开平方，定义 $D^*_{l,p,b_0}$ 同该节。具体地，使用 $w(l/B),\psi(m/M)$ 的非负光滑大权，只须
$$
 \begin{split}
  \mathcal V_P
   &=\sum_{\mathcal I}\sum_l w(l/B)\sum_m\psi(m/M)
      \sum_{b_0\in\mathscr B_l(m)}
       \left|\sum_{U\in\mathcal I,\ p}
                 \alpha_U\beta_p D^*_{l,p,b_0}(U,m)\right|^2\\
   &\ll_{J_3} M N \Omega L^{-J_3}
                         \qquad\text{对任意固定 }J_3.              \tag{4}
 \end{split}
$$
$\psi$ 的支撑保证 $A-U m>0$，与 409 相同。因为第一次 Cauchy 的外费用平方为 $\ll (N/P)BM L^{O(1)}$，而 $(N/P)BM\cdot MN\Omega=M^2N^2$，这正是新的预算。特别是以前有 $1/F$ 节省的项目未必允许继续付任意小幂。

**两份右素数相同。** 直接在 (4) 的展开中合计 $p_1=p_2$ 部分，对每个 $p$ 的真项和中心分别取平方上界。真项中 $l p\mid U_1-U_2$，由 409 式 (5) 的共同单位标签得到。因 $P/(B R)=\Omega/R=o(1)$，必有 $U_1=U_2$。即使两份 $U$ 相同而 $p_1\ne p_2$，真乘积也可同算。固定 $m,U$，大权支撑上 $A-mU\ne0$，$l,p_1,p_2$ 按其除数选择，真项标签唯一，$U$ 只属一块。于是至多
$$
        \ll\sum_{m,U}\tau(A-mU)^3\ll M N L^{O(1)} .
$$
最后按 $mU$ 的除数计，应用普通除数矩及 Cauchy。该界按 (4) 有任意对数节省。$p_1=p_2$ 的中心平方至多
$$
  \lesssim \frac NP\,M R\left(\frac{P}{B R}\right)^2
                 \sum_{l\asymp B}(l,A)
       \lesssim M N\Omega/R .
$$
因每个 $l,m$ 有至多 $(l,A)$ 个共同标签。这一项允许付小幂。

**两份右素数不同。** 完整周期仍按 409 式 (5)。两组类向量应分别去掉 $p_i\mid U_i$ 的位置。在每一块一共至多删 $O(P/R+1)$ 个整数，给定一份 $U$ 时，另一份同类的整数至多 $O(P/B)$ 个。故真均值和中心均值的这种改动合计 $\lesssim M N\Omega/R$；其中用到中心向量的总量 $O(P)$ 和 $1/\varphi(l)\lesssim 1/B$。去掉这项限制后，剩下的完整周期正好是 (3) 的方差，乘 $M/(l p_1p_2)$ 和共同的积分。$p_1,p_2$ 的倒数和有常数界。因此其总费用
$$
     \ll_{J_1} (N/P)(M/B)P^2 L^{-J_1}=M N\Omega\,O_{J_1}(L^{-J_1}).
$$
$U_1=U_2$ 对应的真周期至多 $\ll M N$，和前段的实际真乘积一并去掉。

混合项和双中心的非周期误差用 409 第 4 节。那里固定 $U_1,U_2,p_1,p_2$ 后才补全 $l$，本处只少了跨块的位置，$U_1$ 可为粗糙合数。被要求的 $(l,U_1U_2)=1$ 和 $(U_i,p_i)=1$ 不变。若第一份为真，补全前的 $m$ 容斥因子 $t\mid p_2$ 可能与 $U_1$ 不互素，但 $p_1\ne p_2$，$(p_1,U_1t)=(A,U_1t)=1$，足以使用原倒数相位和 Weil 界。费用除以 $MN\Omega$ 后
$$
 \lesssim \frac F\Omega
             \left(\frac{R\sqrt{N R}}M+\frac1M\right)
              \ll A^{-.055},
$$
因为 $f+1.5(q+f)-1<-.056$，且 $f-y-z<-.41$。所以取 (3) 的任意对数精度后，(4) 只剩不同 $U_i$、不同 $p_i$ 的真乘积减真周期。

## 5. 相邻的左积与短区间最大值

取 $U_1=c_0>U_2=d_0s$，$u=p_1,\ v=p_2$。另一方向交换两份。$c_0,d_0 s$ 在同一块，故
$$
           c_0-d_0s=l r,\qquad 1\le r\ll\Omega .                    \tag{5}
$$
两份的公素因子与 $l$ 互素，应整除 $r$。但它大于 $z_0$，故 $(c_0,d_0s)=1$。再用 $(c_0,u)=(d_0 s,v)=1$，得
$$
       c=c_0 v,\qquad d=d_0 u,\qquad
                  (c,d s)=1,\qquad (cd,A r)=1 .
$$
这里 $r$ 小于 $u,v$。反过来，原本就在 $c_0,d_0$ 上的粗糙与单位条件保留，$(c,d s)=1$ 和 (5) 给 $(l,U_1U_2)=1$ 及两份自身右素数条件。于是 [409 式 (6)](409-lifting-the-common-residue-before-the-square.md) 的换元仍逐项成立，测试为
$$
        W_s(y)=w(l/B)\,\psi((A-luX y)/(c_0 M)),\qquad
                       l=(c_0-d_0s)/r .
$$
将它按该文式 (7) 离散化。取 $T_0=L^{B_0}$，每个命中或积分的误差 $O(L^{C_3}/T_0)$，按所求精度最后选择 $B_0$。

这里也须按短块复核绝对值和。对每个固定 $r,c_0,d_0,u,v$，$l\asymp B$ 和 $s$ 的类给至多 $O(1+B/D)=O(T)$ 个 $s$。积分部分的总绝对量至多
$$
       \ll L^{O(1)}\frac X C\,\Omega C D_* T
                   =L^{O(1)}\Omega A
                   \ll L^{O(1)}\Omega M N.                         \tag{6}
$$
求和误差的每次命中还原整数 $m$，$|m|\ll M L^{O(1)}$，$|A-mU_i|>0$，若 $m=0$ 另算。与 409 第 6 节一样，两份右素数标签可用两份除数平方和覆盖，固定一份 $m,U_i$ 后按 $A-mU_i$ 的除数选 $l$。另一份 $U$ 必在同一块且同类，所以只有 $O(P/B)=O(\Omega)$ 种，不能在此用 $O(F)$。总数
$$
       \ll \Omega \sum_{m,U}\tau(|A-mU|)^3\ll \Omega M N L^{O(1)}.
$$
$m=0$ 只需 $N\tau(A)^3\lesssim N\ll M N A^{-.4}$ 的量级。截断误差因而能做到 (4) 的精度。

固定每一帽，$W_s(\nu/T_0)$ 在 $s$ 上大小及总变差至多对数幂，由 $l/B$ 的单调性得到。$c_0$ 确定所属的唯一短块。$d_0s$ 在同一块、$l\asymp B$ 及原槽条件把 $s$ 限在长 $O(r T)$ 的一个区间内；给定 $r$ 的类为 $s\equiv c_0\overline{d_0}\bmod r$。将区间分成 $O(r+1)$ 段，分部求和后只需第 1 节的最大值。此时 $c_0,d_0,u,v$ 上的全部剩余权有界或只损对数幂。

于是带绝对值合并 $c=c_0v,\ d=d_0u$，每个 $c,d$ 至多有除数个分解。把随分解而变的 $i$ 放宽为全部单位类之和。对 $r$、区间分段及 $i$ 的费用至多 $O(\Omega^3)=A^{o(1)}$。这一处已有 (2) 的固定幂节省，所以允许这种放宽。由 (2) 与 (6)，余项至多
$$
     \lesssim \frac X C\ C D_* T\, A^{-\epsilon}
                          = A^{1-\epsilon} .
$$
取小幂远小于 $\epsilon$，即得 (4)。这里的 $\Omega$ 可以用于完整周期的任意对数节省，但从未将 $1/\Omega$ 视为固定幂。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_413.py`。[程序](check_413.py) 在 35 个不交短块上核对 840 个单位类方差、630 次诱导特征展开，其中 88 个非平凡校正项非零。另核对 146 次正差商、397 个局部区间与 32 个有理端点。混合项的顶点最大指数为 $-.05619$。

[LocalProductBlocks.lean](LocalProductBlocks.lean) 的 9 条局部引理在锁定的 Lean 4.36.0 下通过。内容为两次归一化、短差商、公因子、相同右素数时的相等、局部区间、诱导项和尺度。公理只含 `propext`、`Classical.choice`、`Quot.sound`。短列大筛、支撑替换和所有引用的解析估计仍须书面复核。以上不证明 (2)。
