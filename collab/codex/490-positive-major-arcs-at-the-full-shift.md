# 逐层的主弧正定式与输出变量上的投影

## 1. 实频率与同余的同一归一化

沿用 [489 式 (1)](489-minor-arcs-with-width-depending-on-both-labels.md)，$T=L^B,\ D=A/Y$。本篇的 $D$ 始终指输出尺度，辅助槽已去掉。写
$$
    y=A-x,\quad w=A-z,\quad
    \Delta=by-aw,\quad h_x=y/a,\quad h_z=w/b .
$$
$h_x,h_z$ 可以是非整数。定义 $\mathcal H_d$ 为模 $Ad$ 的复函数空间，函数在 $(y,A)>1$ 处取零，内积用 $1/(Ad)$ 乘计数。不同模数的函数拉回共同周期作内积。令 $P_d$ 为投影到 $\mathcal H_d$ 的正交投影，在 $(u v,A)=1$ 的点上核为
$$
      K_d(u,v)=Ad\,\mathbf1_{Ad\mid u-v}.
$$
令 $P_d^\circ=\sum_{r\mid d}\mu(d/r)P_r$，下节证明这是正交投影。取其像空间的标准正交基 $\mathcal B_d$，每个元素属于单位群乘法的一条特征空间。取
$$
 \begin{split}
   \Phi&=\coprod_{1\le d\le T}\mathcal B_d,\qquad
                     \phi(u v)=\chi_\phi(u)\phi(v)\quad((u,Ad)=1),\\
   U_\phi(\xi)&=\sum_a\frac{w_a}a
         \sum_{0<x<A} F(x)\phi\big(\bar a(A-x)\big)
                 \mathrm e\left(-\xi\,\frac{A-x}{aD}\right)
                   \qquad(\phi\in\mathcal B_d).
 \end{split}
$$
这里 $\bar a$ 是模 $Ad$ 的乘法逆元。各标签没有 $A$ 的素因子，且其素因子大于 $T$。$\overline{w_a}$ 则是复共轭。主弧精确等于
$$
  \boxed{\displaystyle
        \mathcal M=\frac1D\int_{\mathbb R}\Omega(\xi/T)
                         \sum_{\phi\in\Phi}|U_\phi(\xi)|^2\,d\xi .}     \tag{1}
$$
特别地，每个分母分别给非负贡献。式 (1) 的推导不需要对主弧作误差估计。

**证明。** 只计 $A\mid\Delta$。旧整数 $v-b+a=-\Delta/A$。写 $\theta=c/k+\lambda/Y$，再令 $\xi=\lambda ab/Y^2$。实相位与测度变为
$$
      \mathrm e\left(-\xi\,\frac{h_x-h_z}D\right),\qquad
                   \frac{d\lambda}Y=\frac{Y}{ab}\,d\xi .
$$
乘子恰为 $\Omega(\xi/T)$，不再依赖 $a,b$。有理部分由有限几何和给出
$$
 \begin{split}
 \mathbf1_{A\mid\Delta}
     \sum_{(c,k)=1\bmod k}\mathrm e\left(\frac{-c\Delta}{Ak}\right)
   &=\sum_{r\mid k}\mu(k/r)\,r\,\mathbf1_{Ar\mid\Delta}\\
   &=\frac1A\sum_{r\mid k}\mu(k/r) K_r(\bar a y,\bar b w).
 \end{split}                                                        \tag{2}
$$
第一式在 $A\nmid\Delta$ 时两边均为零，其他情形在 $c$ 上容斥。第二式因 $y,w$ 均为模 $A$ 的单位，同时 $Ar\mid by-aw$ 等价于 $\bar a y\equiv\bar b w\bmod Ar$。不需 $(k,A)=1$。将最后一个核和换为 $P_k^\circ$ 的核 $\sum_{\phi\in\mathcal B_k}\phi(\bar a y)\overline{\phi(\bar b w)}$。测度因子 $Y/(Aab)=1/(Dab)$ 给出 (1)。

## 2. 不同层的正交性与特征基

在共同周期 $A\,{\rm lcm}(1,\ldots,\lfloor T\rfloor)$ 上，$P_d$ 就是同一模 $Ad$ 的类内平均。在 $A$ 处的单位条件对每个类恒定。连续做两次平均有
$$
          P_dP_e=P_{(d,e)} .
$$
这是两次分别加上独立均匀的 $Ad,Ae$ 的倍数，合起来在 $A(d,e)$ 的倍数上均匀。于是
$$
    P_d^\circ=P_d\prod_{p\mid d}(1-P_{d/p})
$$
为可交换的正交投影的积。若 $d\nmid e$，取 $p$ 使 $v_p(d)>v_p(e)$，则 $P_d P_e$ 的像在 $\mathcal H_{d/p}$ 内，$P_d^\circ P_e=0$。故不同 $d$ 的新层互相正交，且 $P_d=\sum_{r\mid d}P_r^\circ$。共同周期只作有限代数用途，下文误差不依赖它的大小。

$\mathcal H_d$ 上先按 $g=(y,Ad)$ 取标准正交基
$$
   \phi_{d,g,\chi}(y)=
      \left(\frac{Ad}{\varphi(Q)}\right)^{1/2}
        \mathbf1_{g\mid y}\chi(y/g),
  \quad Q=Ad/g,\quad g\mid d,\quad(g,A)=1,\quad\chi\bmod Q .           \tag{3}
$$
非单位处特征延拓为零。因 $(y,A)=1$，$g$ 无 $A$ 的素因子。$g\mid y$ 时特征的支撑恰使 $(y,Ad)=g$，在该支撑上 $y/g$ 遍历模 $Q$ 的单位。由此得到正交性、完备性和归一化。在模 $Ad$ 的单位群作用下它的特征由 $\chi$ 诱导。所有 $P_r,\ r\mid d$ 都与单位作用交换，故在每个特征空间内分别取 $\mathcal B_d$。具有同一本原特征的 (3) 至多有 $\tau(d)$ 个，每个 $\phi\in\mathcal B_d$ 只用这些同特征的向量作二范数为 1 的组合。特别地，$\|\phi\|_\infty\le L^{O_B(1)}$。

这里必须包括 $g>1$。例如 $A=8,d=3,y=3$ 时 $x=5$ 是模 $Ad$ 的单位，$y$ 却不能由模 24 的单位特征非零地读出。式 (3) 在 $g=3$ 上用模 8 特征保留它。

## 3. 短标签只留下少量特征

固定 $B,K$。对任给 $J_1>0$，存在 $\Phi_*\subset\Phi$，满足
$$
   |\Phi_*|=A^{o(1)},\qquad
    \sup_{|\xi|\le64T}\sum_{\phi\notin\Phi_*}|U_\phi(\xi)|^2
                         \ll A^2 L^{-J_1}.                           \tag{4}
$$
该集合可以按每个 $d$ 上的完整乘法特征空间选取。

取足够大的固定 $H_1$。若 $\chi\bmod Ad$ 满足
$$
      \max_{Y\le t\le4Y}
          \left|\sum_{Y\le a\le t}w_a\overline{\chi(a)}\right|
                         > Y L^{-H_1},                              \tag{5}
$$
则保留它在 $\mathcal B_d$ 中的全部元素。按 [426 第 3 节](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 的高次矩法，取 $r=\lceil\log(AT)/\log Y\rceil\ll L^{.9}$。一个 $r$ 重积的有序表示至多 $(r!)^K$ 种，因为每段内至多有 $r!$ 种分配。故多项式的 $r$ 次幂的系数平方和至多 $(r!)^K(C_K Y)^r$。对固定 $t$ 的特征正交和同类长度上界给出超过阈值者至多
$$
    \frac{(Ad+(4Y)^r)(r!)^K(C_K Y)^r}{(Y L^{-H_1})^{2r}}
                \le\exp(O_{K,H_1}(L^{.9}\log L))=A^{o(1)} .
$$
再乘 $O(Y)$ 个前缀、$T$ 个模数和每特征空间的维数，仍为 $A^{o(1)}$。

其余特征用 (5) 的反面。设
$$
       B_\phi(t)=\sum_x F(x)\phi(A-x)
                    \mathrm e\left(-t\frac{A-x}A\right).
$$
由 (3) 的全基或投影收缩性，每个实 $t$ 均有
$$
      \sum_{\phi\in\Phi}(|B_\phi(t)|^2+|B'_\phi(t)|^2)
              \ll\sum_{d\le T}Ad\sum_x|F(x)|^2
              \ll A^2 T^2 L^{4C+3}.
$$
使用了 $0<x<A$，同模 $Ad$ 的 $x$ 至多一个。对每个未保留的 $\phi$，$U_\phi$ 是 (5) 中的系数配 $B_\phi(\xi Y/a)/a$ 的和。按 $a$ 分部求和，再在 $\phi$ 上取二范数，以前缀最大值乘
$$
   \frac{\|B(\xi/4)\|_2}{4Y}
      +\int_Y^{4Y}\frac{\|B(\xi Y/t)\|_2+
                     (|\xi|Y/t)\|B'(\xi Y/t)\|_2}{t^2}\,dt .
$$
因此取 $H_1>J_1+3B+4C+10$ 足够。估计本身不乘前缀的个数。

## 4. 实际输出区间上的内积

对任意 $\phi,\phi'\in\Phi$ 及实 $0\le H\le D$，有
$$
    \sum_{1\le h\le H}\phi(h)\overline{\phi'(h)}
      =H\mathbf1_{\phi=\phi'}+O(A^{1/2+o(1)}).                      \tag{6}
$$
先对 (3) 的两项相乘。令 $l=[g,g']$，支在 $h=lm$。乘积除去归一化后是固定常数（可能为零）乘 $\chi(m)\overline{\chi'(m)}$，后者的模数 $[Q,Q']\mid A[d,d']$，故 $\le AT^2$。主特征由除数容斥给密度及除数级误差。非主特征用 Pólya–Vinogradov 界。为明确一致性，本原非主特征模 $r$ 的离散 Fourier 和在非单位频率为零，在单位频率模长相同，Parseval 给模长 $\sqrt r$。第一点因为若在公因子 $p$ 的频率不为零，对所有 $1\bmod r/p$ 的单位伸缩都将保持特征，违背本原性。有限区间的 Fourier 系数绝对和在归一化后 $\ll\log(2r)$，按几何和即可。诱导特征排除的额外素数用容斥，损失至多 $\tau([Q,Q'])$。所以误差在合成 $\phi,\phi'$ 后仍为 $A^{1/2+o(1)}$。主项系数就是两个周期函数的共同周期均值，由第 2 节为指定的 Kronecker 符号。

对支在 $[-64T,64T]$ 的复函数 $u_\phi\in L^2$，$\phi\in\Phi_*$，写
$$
       H_u(h)=\frac1D\sum_{\phi\in\Phi_*}\overline{\phi(h)}
                   \int u_\phi(\xi)\,\mathrm e(\xi h/D)\,d\xi
                       \quad(1\le h\le D).
$$
那么
$$
     \boxed{\displaystyle
         \sum_{1\le h\le D}|H_u(h)|^2
            \le\frac{1+A^{-1/2+o(1)}}D
                   \sum_{\phi\in\Phi_*}\int|u_\phi(\xi)|^2\,d\xi .}    \tag{7}
$$
确实用 (6) 作 Stieltjes 分部求和，两个频率的内积换成
$\mathbf1_{\phi=\phi'}D\int_0^1\mathrm e((\xi-\xi')s)\,ds$，
误差 $O((1+T)A^{1/2+o(1)})$。主项把 $s$ 积分放大到实线，用 Plancherel。误差乘 $D^{-2}(\sum\int|u_\phi|)^2$，由 Cauchy 和 $T|\Phi_*|=A^{o(1)},\ D=A^{1-o(1)}$ 得 (7)。即使 $D$ 非整数也成立。关键是主系数为 $1+o(1)$ 且误差省固定幂。

## 5. 需要核对的系数

定义
$$
       V_\phi(\xi)=\sum_{1\le h\le D} C_F(h)\phi(h)\mathrm e(-\xi h/D).
$$
在 [489 式 (1)](489-minor-arcs-with-width-depending-on-both-labels.md) 的精度 $J$ 下，若对第 3 节所选 $\Phi_*$ 有
$$
          \sup_{|\xi|\le64T}
            \sum_{\phi\in\Phi_*}|V_\phi(\xi)-U_\phi(\xi)|^2
                            \ll A^2 L^{-J_2}                         \tag{8}
$$
且 $J_1,J_2$ 在 $B,K$ 之后可任取充分大，则
$$
     \boxed{\displaystyle
       \sum_{1\le h\le D}|C_F(h)-H_u(h)|^2\ll A Y L^{-J},
             \qquad u_\phi(\xi)=\Omega(\xi/T)U_\phi(\xi).}            \tag{9}
$$
确实 (1) 和 (4) 表明保留项能量为 $\mathcal M+O(AY L^{B-J_1})$。第 489 篇第 2 节给 $\mathcal M\ll_K A Y L^{O_C(1)+3B}$，也可由原平方及替换得到。按 (7) 与 $0\le\Omega^2\le\Omega$，$\|H_u\|_2^2\le\mathcal M+O(AY L^{-J})$。同时
$$
      \sum_{1\le h\le D} C_F(h)\overline{H_u(h)}
       =D^{-1}\int\Omega(\xi/T)\sum_{\phi\in\Phi_*}
                        V_\phi(\xi)\overline{U_\phi(\xi)}\,d\xi
       =\mathcal M+O(AY L^{-J}),
$$
第二个等号由 (8) 和 Cauchy。展开差平方，用 489 式 (1) 即得 (9)。

式 (8) 是下一步的任务。$V_\phi$ 可视作将 $U_\phi$ 中的 $1/a$ 换成 $\mathbf1_{x\equiv A\bmod a}$，其他因子不变。由于 $\Phi_*$ 的个数可以超过任何固定对数幂，单个特征的任意负对数幂误差还不够。

## 6. 复验

`python -B -X utf8 collab/codex/check_490.py`。[程序](check_490.py) 对混合或相同层查 13,473 个核卷积，对 231 个最大公因子层查 12,240 个剩余类，另查 6,324 个有理投影和 25 个取样频率的平方和重组。前三类中卷积和分层用整数，指数和用复浮点数。[ExactShiftLevels.lean](ExactShiftLevels.lean) 的 9 条局部定理验证同余换元、环中的投影乘积、有限 Gram 重排和误差代数。锁定 Lean 4.36.0 和 Mathlib 通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。解析界及 (9) 没有形式化。
