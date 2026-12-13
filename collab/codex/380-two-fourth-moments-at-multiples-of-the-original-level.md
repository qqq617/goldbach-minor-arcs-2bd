# 两个第四矩在倍数层上的用法

## 1. 加性分母可与多出的层因子重合

为 [379 式 (5)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 准备。保持 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的旧空间、谱权和记号 $\mathscr A_\pi,\langle\,\rangle_Q$。本篇只取低谱高 Maaß 尖点谱，平凡中心特征。$\lesssim$ 吸收任意预定的 $A^\epsilon$，固定个数的尺度均为 $A$ 的有界幂，谱高和光滑帽导数可取充分小的幂。先取
$$
        Q_0\mid Q,\quad (g,Q_0)=(g,\lambda)=1,\quad
        a_j=F(j/J)\mathrm e_g(\lambda j),\quad
                       1/2\le J\lesssim g\sqrt{Q_0}.
$$
采用 [359 式 (5)](359-the-periodic-fourth-moment-at-one-level.md) 的光滑性。在这些条件下有
$$
 \boxed{\displaystyle
   \langle\mathscr A_\pi(a;J)^4\rangle_Q
          \lesssim 1+\min(J^2/Q,\ g^3 Q_0^{-25/64}) .}              \tag{1}
$$
特别是 $g$ 和 $Q/Q_0$ 可以有公因子。右边的第二项使用 $Q_0$，不能由这一步将它换成 $Q$。

第一界用 [285 式 (5)–(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)。第二界按 359 第 5 节取 $C\mid Q,\ D\mid Q/C$，对两条同样的归一化列先在本原层用 Hecke 乘法，再将每个来源的未缩放向量提升到 $Q$。得到 359 式 (1) 那样的平方和，分母为 $g_1=g/(g,D h_1)$，长度 $X=J/(D h_1)\lesssim g_1\sqrt{Q_0}$，$h_1$ 是 Hecke 公因子。对 $h_1$ 在二范数中付调和和。固定 $D,h_1$，此时确实在层 $Q$ 上，有 $(g_1,Q_0)=1$。

用 359 第 1 节的正谱权。对角和 $X\lesssim\sqrt{Q_0}$ 时的普通谱大筛均合格。在几何项中写 $c=Q_0 v_{\rm out}$，给 $v_{\rm out}$ 加权 $\mathbf1_{Q/Q_0\mid v_{\rm out}}$。代入 [354 式 (1)](354-a-determinant-after-two-fourier-transforms.md) 没有任何层体积因子，因为几何归一化是 $1/c$。359 第 2 节三个非零频率的证明允许任意模长至多 1 的 $v_{\rm out}$ 权，分解 $v_{\rm out}=h P_0 H v'$ 后固定 $h,P_0,H$ 就是 $v'$ 的单列权。零行列式及两轴在 359 第 3–4 节已可逐 $c$ 处理。因此将这些几何估计中的 $Q$ 全换成 $Q_0$，得到 $1+g_1^3 Q_0^{-25/64}$。这一步只是给几何模数加上整除条件，在谱侧没有将层 $Q$ 的新形式视为来自 $Q_0$。恢复式 (1)。

## 2. 逆元模数缩小，层不变

设 $d,v$ 为互素的平方自由正整数，$V=d v$。固定 $d,v$，考虑
$$
  s\asymp S,\quad t\asymp dS,\quad (st,V)=(s,t)=1,\quad
  s,t\text{ 平方自由},\qquad Q=s d t .
$$
令
$$
 \begin{gathered}
  S^{1/7}\lesssim R\lesssim S^{1/2},\quad X=V R\lesssim S,\quad
          S\lesssim T\lesssim S X,\quad
          W=\max(SV^2,S^{5/17}X^2),\\
  c_m=H(m/T)\sum_{0<|r|\lesssim R,\ (r,s)=1}
                 z_r\,\mathrm e_s(\pm m\overline{V r}),\qquad |z_r|\le1 .
 \end{gathered}
$$
$H,z_r$ 对各个 $s,t$ 共用。对任意这样的层对集合有
$$
 \boxed{\displaystyle
 \sum_{s,t}\langle\mathscr A_\pi(c;T R)^4\rangle_{s d t}
         \lesssim d S (W+S^2 R/T).}                                  \tag{2}
$$
$Q$ 比逆元模数的平方多出 $d^2$，但是 $d$ 也出现在分母 $V r$ 中。不能把 $d t$ 当作一个与 $V$ 互素、长度 $S$ 的标签套入 [368 式 (1)](368-averaging-the-inverse-column-over-both-level-factors.md)。

取本原层 $C\mid Q$，旧空间的缩放 $D\mid Q/C$，卷积公因子 $h_0$，$d_*=D h_0$。在 [352 第 4 节](352-the-common-factor-in-inverse-frequencies.md) 的原层估计中将 $v$ 换成 $V$。该节 $T/D\le S$ 的界只需 $Q\gtrsim S^2$，计完整周期只涉及 $(s,V)=1$。当 $T/D>S$，有 $D\lesssim X$，$N_D\lesssim1+RD/S\lesssim V$。把 $T/(D h_0)\le S$ 的短卷积合成一列用大筛，平方费用 $\lesssim V^2$。余下 $Y=T/d_*>S$ 而 $d_*>R$ 的各项仍以
$$
           h_0^{-1}(1+R d_*/S)(1+X/d_*)\lesssim V/h_0
$$
在二范数中合计。这里使用普通谱大筛和本原权，层中新增的因子只会减小长度代价。每层这些项至多 $\lesssim V^2+S R/T$，层对数为 $O(dS^2)$，给出 (2) 的相应部分。

其余 $d_*\lesssim R,\ Y>S$。作唯一的分解
$$
         D=D_s b_0 b_1,\quad D_s\mid s,\quad b_0\mid t,\quad b_1\mid d .
$$
先逐原层用除数界分开 $D$，在二范数中保留 $1/h_0$。固定 $D_s,b_0,b_1,h_0$，将未缩放的本原向量提升回 $Q$，保留 $D_s\mid s,\ b_0\mid t$。所需系数恰为 352 式 (2) 之前的 $B_n$，其中 $d_*=D_s b_0 b_1 h_0$。同一 $s$ 下它不依赖 $t$。

关键是把 $s b_0$ 看作不动部分。层的另一因子为 $d t/b_0\asymp d^2 S/b_0$，**不将 $b_1$ 放入不动部分**。因 $W\ge S V^2\ge d^2 S$，照 [349 第 2 节](349-inverse-twists-with-a-squarefree-modulus.md) 另乘长度 $\asymp W/(d^2 S)$ 的提升因子。该长度在常数范围时可取 1。对提升后的完整层作 Bessel 不等式，原向量范数平方增加至多提升因子的 $1+o(1)$ 次幂，按其倒数合计有常数下界。同一完整层的分解数为除数级。于是要估计的量由
$$
  \sum_{s:D_s\mid s}\sum_{u\asymp W/b_0}\sum_f
             \left|\sum_n B_n R_f^{(s b_0 u)}(n)\right|^2             \tag{3}
$$
控制，省略任意小幂。放宽 $u$ 在提升之后进行，$b_0$ 和 $s V$ 互素，$b_1$ 只在 $d_*$ 中出现。

当 $R\lesssim S^{2/7}$，有 $W=S V^2$（允许任意小幂），由 352 式 (2) 的**提升后**证明，固定 $s$ 的 (3) 内层 $\lesssim W/b_0$。当 $S^{2/7}\lesssim R$，(3) 正是 368 式 (2) 的提升后求和，取该处的公因子参数为 $b_1 h_0$。两者都得
$$
                          (3)\lesssim S W/(D_s b_0).
$$
具体地，第一轮几何长度 $L_0=Y^2/(S W)$ 没有 $d$ 的额外倍数，换层后为 $s b_0 l$。两篇在此之后只用 $D_s b_0\mid d_*$、$d_*\lesssim R$ 及 $b_0$ 的平方自由与互素性，未要求 $d_*/(D_s b_0)$ 同 $V$ 互素。极点按 [363](363-poles-with-a-required-denominator.md) 的修正。恢复时的范数系数仍是 $1/h_0$，没有多取 $1/b_1$。最后合计 $h_0,D_s,b_0$ 的调和和与 $b_1\mid d$ 的除数个选择，得到 $\lesssim S W$，已足够。由此证得 (2)。

## 3. 合计从频率中取出的因子

将第 2 节用于两枚平方自由标签 $s_1,t\asymp S_1$，$(s_1,t)=1,\ (v,s_1t)=1$。取 $d\mid s_1,\ d\asymp D_1$，写 $s=s_1/d$，仍在层 $s_1t$。设 $R_1^2\lesssim S_1$，并令
$$
 S=S_1/d,\quad R=R_1/d,\quad V=d v,\quad X=v R_1,\quad
          \gamma=d T/(S_1 v R_1)\lesssim1 .
$$
要求 $R\gtrsim S^{1/7},\ T\gtrsim S,\ X\lesssim S$。$c$ 取第 2 节的系数，同一 $d$ 下共用各权即可。对实际位置求和，允许每个 $s_1,t,d$ 对应除数个位置。若 $\gamma\asymp\gamma_0$，有
$$
 \boxed{\displaystyle
 \frac{\gamma_0^{1/2-\theta}}{\sqrt{D_1 v}}\!
  \left(\frac1{S_1^2}
        \sum_{\rm 位置}\langle\mathscr A_\pi(c;T R)^4\rangle_{s_1 t}
  \right)^{1/4}
     \lesssim 1+\left(\frac{R_1}{S_1^{6/17}}\right)^{1/2},
                     \qquad\theta=7/64 .}                           \tag{4}
$$
确实，固定 $d$，由 (2) 除以 $S_1^2$ 后得到
$$
 \lesssim \frac1d\left\{
    (dv)^2\max\left(1,\frac{(R_1/d)^2}{(S_1/d)^{12/17}}\right)
                     +\frac1{\gamma d v}\right\}.
$$
在 $d\asymp D_1$ 合计 $\sum 1/d\ll1$。开四次方后首项的 $\sqrt{D_1v}$ 恰被消去，且 $d^{-1+6/17}\le1$。末项用 $1/2-\theta>1/4$。这保留了因子数的全部代价，未把随 $s_1$ 改变的 $d$ 当作只有固定个选择。
