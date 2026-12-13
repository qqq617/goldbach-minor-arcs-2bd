# 把每次命中分别摊到一组短整数平移上

## 1. 只需估到差商接近 $G$ 的位置

逐个充分大的偶数 $A$，保留 [409 式 (1)–(3)](409-lifting-the-common-residue-before-the-square.md) 的整个平衡格、原单位中心和四枚左真素数。用 [410 第 1、6 节](410-positive-determinant-and-a-local-density.md) 的记号
$$
 \begin{gathered}
 .22999\le x\le y\le z\le.23001,\qquad w=1-x-y-z,\quad
 .49999\le\pi\le .5,\qquad .06249\le\eta\le .0625,\\
 0\le\gamma\le.006,\quad q=\pi+\eta,\quad
 f=x+w-\pi-\gamma,\quad h=2q+f-1,\quad
 S=A^{x+o(1)},\quad H=A^{h+o(1)},\quad V=S/H,\quad F=A^{f+o(1)},\\
 1\le G\ll F,\qquad G^2H>S A^{-.0005},\qquad
    \mathcal D_G=C D_* S^2/G .
 \end{gathered}
$$
较小的 $G$ 在 410 第 6 节已有书面估计。对 $r\asymp G$，$u,v$ 是不同的 $\asymp R=A^{\eta-\gamma+o(1)}$ 的素数，$(uv,A)=1$。$c=v c_0,\ d=u d_0,\ (c,d)=1$，$C=N R,\ D_*=D R,\ C=D_* S,\ X=C/H$。外位置 $\omega=(r,u,v,c_0,d_0)$，光滑大权 $w_\omega=w_1(c_0/N)w_2(d_0/D)$，区间组 $\mathscr I$ 两两不交。每个 $I$ 内只取指定类
$$
          s\in\mathcal S_{\omega,I}
       \quad\Longleftrightarrow\quad
  s\in I\text{ 是素数},\quad s\nmid Ac,\quad d_0s\equiv c_0\bmod r .
$$
$H_c=c/X$。$\Phi$ 取 410 第 6 节的非负光滑分割，$\kappa=\int\Phi$。记
$$
    b_s(a)=\frac S s\Phi(S a/s),\qquad
    \mathcal I(s,t)=\int_{\mathbb R} b_s(a)b_t(a)\,da
            =\frac S t\int_{\mathbb R}\Phi(y)\Phi(s y/t)\,dy.
$$
用 410 的 $\mathcal L$，即 $r,u,v,I,s,t$，其中 $s,t$ 是 $I$ 内不整除 $A$ 的相异素数且 $r\mid s-t$。新的比较量为
$$
 \mathcal B_G^{\,*}=
    \frac{N D\,\mathfrak w}{\zeta(2)}
       \sum_{\mathcal L}\frac{\sigma_0(r)}{r}\,\mathcal I(s,t),
       \qquad \sigma_0(r)=\prod_{p\mid r}\frac{p}{p+1},\qquad
       \mathfrak w=\int w_1\int w_2 .                                 \tag{1}
$$

取 $E=\lceil G A^{.0006}\rceil$。按 410 式 (1) 数正整数 $Y_1,Y_2,L_1,L_2$，**替换**该式最后的两个差商条件。具体要求
$$
 \begin{gathered}
 B_1=sY_1-tY_2>0,\quad B_2=L_1-L_2>0,\qquad
 k=(B_1,B_2),\quad c=B_1/k=v c_0,\quad d=B_2/k=u d_0,\\
  sY_1 L_2-tY_2 L_1=A r k,\qquad
 (c,st)=1,\quad c_0\equiv d_0s\bmod r,\qquad
                         A^{.0001}< k<E .
 \end{gathered}                                                       \tag{2}
$$
以下单侧上界足以推出 409 式 (2)，进而得到原格任意对数精度。对某个固定 $\epsilon>0$，要求
$$
 \boxed{\displaystyle
  2\sum_{\mathcal L}\sum_{\text{(2)}}
       w_\omega\,\frac{S H_c}{E}
        \left(1-\frac{k}{E}\right)\Phi(Y_1/X)\Phi(Y_2/X)
        \ \le\ \mathcal B_G^{\,*}+O(\mathcal D_G A^{-\epsilon}).}    \tag{3}
$$
**(3) 待证。** 在中心点、$\gamma=0$、$G\asymp F$ 时，410 需要达到 $k\asymp A^{.065}$，这里上端为 $A^{.0406+o(1)}$，代价是允许下端更小，且单对的权增大。若要让 $k$ 有指定大小的因子，另有第 5 节的版本。不同版本各自充分。

## 2. 离散平移与连续比较函数

固定 $\omega,I$，简记 $\sum_s$ 为对指定类求和。一次命中 $P=(s,Y)$ 指 $Y>0$，$\Phi(Y/X)\ne0$ 且
$$
                   d sY+A r=c L_s,\qquad L_s\in\mathbb Z_{>0}.
$$
令
$$
       a_P=\frac{sY}{S X},\qquad \Delta_c=\frac{c}{S X}=\frac{H_c}S,
       \qquad x_P=H_c\Phi(Y/X),\qquad B(a)=\sum_s b_s(a).
$$
所有命中位于同一等距点列。确实 $(d,c)=1$，故 $(a_P-a_{P'})/\Delta_c=(sY-tY')/c$ 是整数，允许为零。$\int B=\kappa n$，其中 $n=\#\mathcal S_{\omega,I}$。

给每次命中一个有限概率分布 $\alpha_P(j)$，可以依赖整组算术数据，只须
$$
   0\le j\le V A^{-.001},\qquad
   0\le \alpha_P(j)\le E^{-1},\qquad
                      \sum_{j\in\mathbb Z}\alpha_P(j)=1 .            \tag{4}
$$
区间外取零。定义阶梯函数
$$
  T(a)=\sum_P \frac{x_P}{\Delta_c}\sum_j\alpha_P(j)
            \mathbf1_{[a_P+j\Delta_c,\ a_P+(j+1)\Delta_c)}(a).
$$
$T,B$ 都支在一个长度有绝对上界的区间内，因为 $s\asymp S$ 且 $\Phi$ 的支撑有统一上界。于是
$$
 \left|\sum_s Z_s\right|^2
     =\left|\int(T-B)\right|^2\ll\int_{\mathbb R}|T-B|^2 .           \tag{5}
$$
$\alpha_P$ 可以不光滑。只对 $B$ 用中值定理。每个 $b_s$ 的固定阶导数大小为固定对数幂，$n\ll S/G$。因 $\Delta_c\asymp1/V$，有
$$
   \int T B=\sum_P x_P B(a_P)
          +O\left(A^{-.001}L^{O(1)}(S/G)\sum_P x_P\right).            \tag{6}
$$
沿用 410 的 $\sum^w$，对所有 $\omega,I$ 带 $w_\omega$ 求和。410 第 4 节给出
$\sum^w\sum_P x_P\lesssim (G/S)\mathcal D_G$。所以 (6) 中的误差合计仍有幂节省。这里的 $L=\log(2A)$，$\lesssim$ 如 410 允许任意小的固定幂。

## 3. 混合项为何不损失窗口长度

对每个指定类的 $s$，把 $B$ 中的条件 $t\nmid c$ 暂去掉。即取
$$
     B_s'(a)=\sum_{\substack{t\in I\ \text{素数}\\t\nmid A,\ t\equiv s\bmod r}}
                  b_t(a),\qquad
     \Psi_s(y)=\frac GS\,\Phi(y) B_s'(s y/S).
$$
$B_s'$ 与 $B$ 相差至多 $O(1)$ 份光滑权，故在 $\sum^w\sum_P x_P B(a_P)$ 中代替的误差为 $\lesssim(G/S)\mathcal D_G$。在 $\sum^w\int B^2$ 中同理，因为 $\sum^w n\lesssim(G/S)\mathcal D_G$。现在 $\Psi_s$ 在 $c_0,d_0$ 上共用，且有至多对数幂的统一导数界。于是
$$
 \frac S G
 \left|\sum\nolimits^w\sum_s
      \left(H_c\sum_{d s Y\equiv-A r\bmod c}\Psi_s(Y/X)
                             -\int\Psi_s\right)\right|
              \lesssim \mathcal D_G A^{-.0011}.                     \tag{7}
$$
求和中 $\Psi_s$ 的支撑自动要求 $Y>0$。

明确核对 (7) 与 [410 式 (5) 首行](410-positive-determinant-and-a-local-density.md) 的差别。$\Psi_s$ 是至多 $O(S/G)$ 个两帽乘积的和乘 $G/S$。两帽的输入均为 $T_0$ 乘有界斜率的仿射函数，$T_0=L^{B_0}$。由 Leibniz 公式和 410 第 6 节，其 $j$ 阶导数有统一的 $C^{j+1}T_0^j(j!)^2$ 界，故 Poisson 仍截在 $|\ell|\ll_{\log}H$。逐个 $r,u,v,I,s$ 固定后，补全 $d_0$ 的公式完全相同。$\widehat{\Psi_s}(\ell X/c)$ 对 $c/C$ 的各固定阶导数有统一对数幂界，可在每个 $s$ 上分别 Fourier 分离。410 第 3 节对不同 $s$ 是求绝对值之和，不要求这列在 $s$ 之间共用。因而频率列的二范数仍是 $\lesssim\sqrt K$，这里 $K$ 是 410 中 $|\ell|$ 的二进尺度。没有对阶梯函数 $T$ 作 Poisson 或分部积分。

由换元 $(S/G)\int\Psi_s=\int b_s B_s'$，把前述两次替换还原，结合 (6) 得
$$
        \sum\nolimits^w \int T B
              =\sum\nolimits^w \int B^2
                             +O(\mathcal D_G A^{-.0009}).           \tag{8}
$$
$\sum^w\int B^2$ 中的 $s=t$ 部分至多 $\lesssim(G/S)\mathcal D_G$。其余固定 $\mathcal L$ 后，$\mathcal I(s,t)$ 不依赖 $c_0,d_0$，且为对数幂大小。原样使用 410 第 5 节在这一对坐标上的 Möbius 计数，有
$$
              \sum\nolimits^w\int B^2
           =\mathcal B_G^{\,*}+O(\mathcal D_G A^{-.01}).            \tag{9}
$$
这里保留 $r$ 的全部局部因子，尤其未对 $s,t$ 作同余类均匀性假设。

## 4. 平移重合的精确权

对有序命中 $P=(s,Y_1),P'=(t,Y_2)$，设 $k=(a_P-a_{P'})/\Delta_c$，暂时允许任意符号。由于长度都是 $\Delta_c$，两个平移后的小区间除去端点，要么重合，要么不交。记
$$
     \Gamma_{P,P'}(k)=\sum_j\alpha_P(j)\alpha_{P'}(j+k).
$$
于是
$$
   \int T^2=\frac1{\Delta_c}\sum_{P,P'} x_P x_{P'}\Gamma_{P,P'}(k),
       \qquad 0\le\Gamma_{P,P'}(k)\le E^{-1}.                       \tag{10}
$$
给定 $P$ 和 $k$ 后，$tY_2=sY_1-kc$ 必须为正，至多有除数个 $P'$。故每个 $P$ 可任意去掉 $O(A^{.0001})$ 个 $k$，其在 $\sum^w\int T^2$ 中的总费用至多
$$
        \lesssim (G/S)\mathcal D_G\,
                    \frac{S}{H_c}\,H_c\,\frac{A^{.0001}}{E}
         \le\mathcal D_G A^{-.0005}.                               \tag{11}
$$
两个 $H_c$ 是同一位置的因子，先约掉再求和。特别地去掉 $|k|\le A^{.0001}$，包括命中自身和 $s\ne t$ 的零差商。$s=t$ 时 $s\mid k$，由 (4) 和 $V=o(S)$ 只能有 $k=0$。而 $k>0$ 时，$L_1-L_2=kd$，由 410 第 4 节的双向代回，恰好得到 (2) 中的行列式、最大公因子和指定类条件。交换 $P,P'$ 后 $k$ 变号，权不变。

因此，令 $\mathcal P_G(\alpha)$ 表示对 (2) 中除差商上下限外的条件取 $k>A^{.0001}$，用
$$
      2 w_\omega S H_c\,\Gamma_{P,P'}(k)\,\Phi(Y_1/X)\Phi(Y_2/X)
$$
求和。由 (8)–(11)，一致地有
$$
 \boxed{\displaystyle
   \sum\nolimits^w\int |T-B|^2
       = \mathcal P_G(\alpha)-\mathcal B_G^{\,*}
                        +O(\mathcal D_G A^{-.0004}).}               \tag{12}
$$
(5) 表明只需**找到一种**满足 (4) 的选法，使右边有固定幂节省。用所有命中共用的均匀分布 $0\le j<E$ 即给 (3)，因为此时
$\Gamma_{P,P'}(k)=E^{-1}(1-|k|/E)_+$。该选择符合 (4)，由 410 中 $f+h-x\le-.02493$ 即可。

## 5. 可以指定一个因子或一个余类

以下仍取同一个 $E$。任取整数 $1\le a\le A^{.023}$，甚至允许 $a$ 随 $\omega,I$ 而变。给每次命中任取 $0\le b_P<a$ 的整数。令
$$
     \alpha_P(j)=\frac1E
           \mathbf1_{\{b_P,b_P+a,\ldots,b_P+(E-1)a\}}(j).
$$
有 $a E/V\le A^{-.00133+o(1)}$，故 (4) 成立。此时
$$
   \Gamma_{P,P'}(k)=
       \frac{\mathbf1_{a\mid k+b_P-b_{P'}}}{E}
          \left(1-\frac{|k+b_P-b_{P'}|}{a E}\right)_+ .             \tag{13}
$$
因此可以强制 $a\mid k$，此时只需比较 $k=a k'$，$A^{.0001}<k'<E$，权为 $E^{-1}(1-k'/E)$。删掉 $|k'|\le A^{.0001}$ 用 (11)，因同一个 $P$ 只有一份 $a$。也可令 $b_P$ 取 $\lambda (s-i)/r$ 模 $a$ 的最小非负代表，$i$ 是本组共同的模 $r$ 代表，得到 $a\mid k+\lambda(s-t)/r$，仍用 (13) 的原权。两种选择都不要求 $(a,A r u v)=1$，也不要求 $a$ 为素数。任取这些比较的不依赖命中对的概率平均同样充分。

(12) 还给出上述各种计数的反向不等式。它不表明短区间中的上界已成立。从 (3) 换到 (13) 时不能再沿用 $k<E$，应按 (13) 的支撑逐对取值。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_411.py`。[程序](check_411.py) 在 96 组小尺度上取分段线性帽，用全部端点逐段作有理积分，独立比较质量、Cauchy、(6)、(10) 和 (13)。共 708 次命中、5,988 个有序对、351 个有正权的正差商碰撞。若把 (13) 的平移偏移取反，有 576 对权会算错。还检查 32 组代表指数端点。

[ShortHitTranslate.lean](ShortHitTranslate.lean) 的 8 条局部定理通过锁定的 Lean 4.36.0，包括离散质量、小区间重合、同余偏移的符号、相关权上界、展开及尺度代数。公理仅有 `propext`、`Classical.choice`、`Quot.sound`。积分的一般情形、第 3 节及引用的解析论证须书面复核。复验不涉及 (3) 的渐近成立性。
