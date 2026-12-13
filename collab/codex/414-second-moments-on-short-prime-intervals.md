# 固定短区间内的最大二次矩

## 1. 可随样本移动到什么程度

保留 [413 式 (1)](413-localizing-the-left-product-before-dispersion.md) 的平衡格和 $A,L,\Omega,B,C,D_*,X,S,H,F,T,V$。依次有
$$
 \begin{gathered}
 C=D_* S,\quad X C=A F,\quad H=C/X,\quad T=S/F,\quad V=S/H,\\
 \log_A(S,D_*,H,F,T)=(x,d_*,h,f,t)+o(1),\\
 .22999\le x\le y\le z\le .23001,\quad .49999\le\pi\le.5,\quad
 .06249\le\eta\le.0625,\quad 0\le\gamma\le.006,\\
 d_*=1-x-y-z+\eta-\gamma,\qquad
 f=1-y-z-\pi-\gamma,\quad h=2(\pi+\eta)+f-1,\quad t=x-f.
 \end{gathered}
$$
以下大参数 $A$ 固定为充分大的偶数，$\lesssim$ 允许任意小的预定正幂。固定 $1\le r\ll\Omega=\exp(\sqrt L)$，并取 413 实际需要的非负二阶 Gevrey 小帽 $\Phi$，$\kappa=\int\Phi$。对 $c\asymp C,\ d\asymp D_*,\ (c,d)=1$，素数 $s\asymp S,\ s\nmid A$，令
$$
 Z_s^0(c,d)=\mathbf1_{s\nmid c}
       \left(\frac cX\sum_{\substack{Y>0\\d s Y\equiv-A r\bmod c}}
                     \Phi(Y/X)-\kappa\right).
$$
取任意固定素数表 $\mathcal P$，长度 $m\ll T$，可含指定的模 $r$ 的类限制，$|\lambda_s|\le1$ 任意但与 $c,d$ 无关。表中素数互异且不整除 $A$。我们证明
$$
 \boxed{\displaystyle
       \sum_{c,d}\max_{J\ \text{整数区间}}
         \left|\sum_{s\in\mathcal P\cap J}\lambda_s Z_s^0(c,d)\right|^2
                         \lesssim C D_* m H .}                       \tag{1}
$$
这一步使用 [286](286-averaging-over-one-prime-of-the-level.md) 的书面层平均。允许在左边加上 $(cd,A r)=1$。$m=0$ 时为空和。

因此 413 式 (2) 中若只在预先指定的至多 $A^{.0248}$ 个长 $O(T)$ 的区间中任选其一，再在其中任选子区间，所需的一次矩有固定幂节省。实际只需用 (1) 对这些区间相加，除以 $C D_* T^2$ 后至多为 $A^{.0248+o(1)}H/T$，而 $h-t\le-.02495$。一次矩再用 Cauchy。覆盖全槽则需约 $F$ 个区间，$\gamma=0$ 的中心点 $f+h-t=.015$，**尚未得到全槽上的 413 式 (2)**。

## 2. 只在层的第二枚素数上放宽取值

设 $\theta=7/64$，$H'=H L^{C_2}$，$C_2$ 固定且充分大。以 $s,s'$ 表示表中不同的两枚素数，$Q=ss'$，$a=A r$，$\mathfrak L_r=(1+\sqrt{a}/S^2)^{1/2}$。取
$$
 J_*=S,\quad K_*=C_3 H'S,\quad
 \tfrac12\le J\ll_{\log} S,\qquad \tfrac12\le K\le K_*,\quad
 \Delta=K_*/K,\quad V'=S/H' .
$$
常数 $C_3$ 足够大。取 [287 式 (1)](287-the-spectral-bound-for-the-balanced-difference.md) 的 $\mathcal K_{r,s,s'}$，第一指标为 $a k\overline{Q}$，第二指标 $\pm j$，分母 $\sqrt Q\,c$。两列为 $W(j/J)$ 和
$$
   \chi(k/K)\!\!\sum_{\ell,\ell'\ne0,\ \ell s'-\ell' s=\pm k}
                  \psi_1(\ell/H')\psi_2(\ell'/H'),
 \qquad j,k>0 .
$$
变换的自变量尺度平方 $\asymp_{\log}(r/F)(J/S)/\Delta$，各帽和导数与 287 相同。这里不要求 $r\mid s-s'$，也不要求 $V'\gtrsim S^{1/3}$。有
$$
 \boxed{\displaystyle
     \sum_{\substack{s,s'\in\mathcal P\\s\ne s'}}
                      |\mathcal K_{r,s,s'}|
          \lesssim m\sqrt{mS}\ \mathfrak L_r\sqrt S\,H F^\theta .}    \tag{2}
$$

具体说明 287 的各处改动。$a$ 固定，$(a,Q)=1$。每对素数只出现一次，所有 Hecke 除数 $v\mid a$ 可在开始时合计，故原先靠 $r\mid s-s'$ 的计数都不再需要。外部变换至多花 $\lesssim(F\Delta S/J)^\theta$。原式 (3) 的第二列平方范数 $\lesssim H^2(1/H+1/\Delta)$ 逐对成立。全纯谱、连续谱和 Maaß 谱中 $(j,Q)>1$ 的部分逐对用该范数及原第 2 节，因 $a^\theta\lesssim \sqrt S\,\mathfrak L_r$。合计只用 $m^2\ll m\sqrt{mS}$。

其余 Maaß 谱的第一个 Cauchy 因子平方由 287 式 (5) 及[固定指标界](https://arxiv.org/html/2404.04239#S3.SS4) 至多 $\lesssim m^2\mathfrak L_r^2$。另一个即 287 式 (6) 的左端，在本范围至多
$$
         \lesssim m S J H^2
           \left(\frac1H+\frac1\Delta+\frac{S^{1/4}}H\right).         \tag{3}
$$
为此固定 $v$，令 $Y_0=K/v$。$Y_0\le S$、两条轴及对偶零模式照 287 第 3–4 节按至多 $m^2$ 对合计，得到前两项。$Y_0>S$ 时令 $\beta=v\Delta$，$M_*=S^3/Y_0\asymp S V'\beta$。对偶非零模式的长度块记为 $U\lesssim M_*$，$u=U/M_*$。

* $U<S$ 时采用 [301 第 5 节](301-the-difference-with-variable-hecke-divisor.md) 的两界。模 $s$ 的非零逆元相位列在 $U$ 上的平方范数 $\lesssim\min(S V',U(V')^2)$。每对除以 $JH^2$ 后的费用为
$$
  \lesssim \frac S{M_*^2}u^{-2\theta}\min(SV',U(V')^2)
   \lesssim \frac{u^{-2\theta}}\beta
                       \min\{1/(V'\beta),u V'\}\lesssim 1/\beta .
$$
  末步取 $1-2\theta,2\theta$ 的加权几何平均。这里没有使用 287 的 $V'\gtrsim S^{1/3}$。
* $U\ge S$ 时**只固定第一枚素数 $s$ 和 $v$**。依 287 式 (9)，各列先作共用 Fourier 分离。加性相位为 $\mathrm e_s(\pm n\overline{v b})$，$0<|b|\lesssim V'$，其中 $n$ 是对偶整数。相位不含 $s'$。保留表内至多 $m$ 个 $s$，正的谱平方和在 $s'$ 上扩大到整槽。因 $S^{1/4}\lesssim V'\lesssim S^{3/5}$、$S\le U\lesssim S^2$，可用 [286 式 (1)](286-averaging-over-one-prime-of-the-level.md)。每个固定 $s,v$ 的费用除以 $S J H^2$ 后，按 287 式 (11) 至多
$$
      \lesssim \frac S{M_*^2}\,U V'
                      (1+S^{1/4} U/S^2)u^{-2\theta}
             \lesssim \frac1\beta+\frac{S^{1/4}}H .
$$
  这里用 $M_*=S^3/Y_0$，没有缩短尖点变换所得的长度。去掉表的限制发生在共用的非负平方和上。

合计 $v\mid a$ 即得 (3)。最后
$$
 J(S/J)^{2\theta}\lesssim S,\qquad
  \Delta^{2\theta}\left(\frac1H+\frac1\Delta+
                     \frac{S^{1/4}}H\right)\lesssim1 .
$$
事实上 $2\theta(x+h)-h<-.073$，而 $S^{1/4}/H$ 项只在 $Y_0>S$ 的长列出现，此时 $\Delta\ll H'$，$x/4-(1-2\theta)h<-.066$。若按全范围 $\Delta\ll K_*$ 估该项也成立，因为 $2\theta(x+h)-h+x/4<-.015$。这就得到 (2)。

## 3. 补全、对角和各项的比值

先不取最大值。用固定正光滑大权 $w_1(c/C)w_2(d/D_*)$ 覆盖二次矩的样本，仍要求 $(c,d)=1$。大权和 $\Phi$ 的截断沿 [410 第 6 节](410-positive-determinant-and-a-local-density.md)。在 $s\nmid c$ 时作 Poisson，得
$$
    Z_s^0=\sum_{\ell\ne0}\widehat\Phi(\ell X/c)
                      \mathrm e_c(-A r\ell\overline{d s}).
$$
按任意固定幂精度把 $|\ell|$ 截在 $H'$，可用平滑截断。对 $d$ 补全，$s,s'$ 和频率固定时出现
$$
 \frac{D_*}c\sum_{j\in\mathbb Z}
         \widehat w_2(jD_*/c)\, S(-A r k\overline Q,j;c),
 \qquad
 (Q,k)=
 \begin{cases}
   (ss',\ell s'-\ell's),&s\ne s',\\
   (s,\ell-\ell'),&s=s'.
 \end{cases}                                                        \tag{4}
$$
这里 $(c,Q)=1$，$S(a,b;c)=\sum_{u\bmod c}^{*}\mathrm e_c(a\bar u+b u)$。以下比值均除以 $C D_* m H$。

**对角。** $k=0$ 只在第二行且 $\ell=\ell'$ 发生，因为 $H'\ll S A^{-.06}$。在补全前直接计数至多 $\lesssim C D_* m H$。

**$k\ne0,\ j=0$。** 由 Ramanujan 和及 $\sum_{c\asymp C}(a k,c)/c\lesssim1$，合计比值 $\lesssim m H/C$，其指数不超过 $t+h-d_*-x<-.24$。

**$k j\ne0$，相同素数。** 用 [295 式 (3)](295-two-cusp-product.md)，层 $s$，固定指标 $a=A r$，有 $(a,s)=1$。$|j|\asymp J\ll_{\log}S,\ |k|\asymp K\ll_{\log}H$。差频率列二范数 $\lesssim H\sqrt K$，几何自变量平方 $\asymp (r/F)(J/S)(K/H)$。因 $\theta<1/2$，$\sqrt{JK}$ 支付小块损失。每个 $s$ 至多
$$
       \lesssim D_*\sqrt S\,\sqrt S H^{3/2} F^\theta
                (1+\sqrt a/S)^{1/2}(1+H)^{1/2}.
$$
所以合计比值 $\lesssim (H/D_*) F^\theta(1+\sqrt a/S)^{1/2}$，指数
$h-d_*+\theta f+1/4-x/2<-.068$。

**$k j\ne0$，不同素数。** (4) 的归一化前因子为 $D_*\sqrt Q\asymp D_* S$。分离光滑权后用 (2)，得合计比值
$$
       \lesssim \frac{\sqrt{m S}\sqrt S}{D_*}\,
                            \mathfrak L_r F^\theta
       \le A^{E+o(1)},\qquad
       E=x+t/2+(1/4-x)+\theta f-d_*<-.0147 .                         \tag{5}
$$
式中最后的尺度比较使用 $m\ll T$。分离时先在 $c/C$ 上展开 $\widehat\Phi(\ell X/c)$ 的两个因子，使 $\ell/H'$ 和 $\ell'/H'$ 各自只进入一列。再用 $|j|/J, |k|/K$ 和几何自变量的归一化比值恢复 $c/C$，在前两个变量上展开其余权，参见 [284 第 5 节](284-the-balanced-three-prime-window.md)。$\widehat w_2$ 在 $|j|\gg_{\log}S$ 以任意幂精度截断。各次归一化导数至多为固定对数幂，分离时每多需一个固定阶导数可提前增加 Fourier 衰减阶数。这样 (2) 的共用性要求一直成立。数值 $E$ 的余量使用了固定指标 $A r$，若把它放大到 $A F$，不能据此得到下节的 $-.008$。

把素数表按次序二分，末尾可补零至二的幂。每个区间交表在每层至多拆为两个节点。最大值平方用 Cauchy 至多为 $O(\log(2m))$ 乘全树所有节点的平方和。每层的表长之和仍是 $m$，故得到 (1)。包括树的开销，非对角项的合计上界仍为 $\lesssim C D_* m H A^{E}$。此处先对 $c,d$ 求和，再对非对角的总贡献作上界。

## 4. 全槽求和时的损失

把原槽按长 $\lceil T\rceil$ 的不交区间 $I$ 分开，末区间可短。取
$$
    B_I(c,d)=\max_{J\subseteq I}
       \left|\sum_{\substack{s\in J\ \text{素数},\ s\equiv i\bmod r\\
                                         s\nmid A}} Z_s^0(c,d)\right|,
$$
其中 $J$ 是整数区间。则
$$
    \frac1{C D_*}\sum_{c,d}\sum_I
                \mathbf1_{B_I(c,d)>T A^{-\delta}}
         \lesssim A^{2\delta} S H/T^2,\qquad \delta\ge0 .            \tag{6}
$$
这是 (1) 和平方上界。任一长度至多 $\lceil T\rceil$ 的移动区间至多碰到两个 $I$。若按第 3 节的二分树上界把所有 $I$ 的平方相加，非对角的总上界除以 $C D_* T^2$ 后至多
$$
              \lesssim A^{E+f+h-t}\ll A^{-.008},
$$
而对角给 $S H/T^2=A^{f+h-t+o(1)}$。上述指数是仿射式，取 $x,y,z$ 有序的四个端点组合和 $\pi,\eta,\gamma$ 各自两端，$E+f+h-t$ 最大为 $-.00809171875$，$f+h-t$ 最大为 $.01508$。例如 $\gamma\ge.0051$ 时 $f+h-t\le .01508-3(.0051)<-.0002$，整个槽已可求和。这个末段的尺度原有方法也能处理。

在中心点，(6) 说明坏区间的平均个数至多 $A^{.015+2\delta+o(1)}$。这个个数界允许每个样本都有坏区间。特别地，不能因为上面的非对角界已经足够小，就把树上界中的对角换成**只取被选区间**的对角。选择区间以后，对 $c,d$ 补全时的权也变了。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_414.py`。[程序](check_414.py) 核对 (4) 的 23,320 个相位，其中 10,004 个满足 $(A r,c)>1$。另检验 74 个零频和、3,654 个区间的二分重组及 32 个有理尺度端点。

[ShortPrimeTable.lean](ShortPrimeTable.lean) 的 8 条局部定理在锁定的 Lean 4.36.0 下通过。内容为逆元相位、零差值、两种短列尺度、两次归一化、二项上界和仿射范围。公理限于 `propext`、`Classical.choice`、`Quot.sound`。这些检查不包括第 2 节的谱输入或 (1) 的渐近估计。
