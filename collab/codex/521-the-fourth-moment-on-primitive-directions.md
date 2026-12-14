# 本原方向上的射影第四矩

## 1. 双边形式

在 [515 第 2 节](515-a-fourth-moment-for-projective-prime-sums.md) 取 $[S,2S]$ 内至多 $M$ 枚素数，设
$$
     1\le H\le M\le S,\qquad H\le S^{1-\epsilon_0},\quad V=S/H,\quad
                         SH\le C\le S^2 ,
$$
$\epsilon_0>0$ 固定。每枚素数的 $\phi_s$ 取共同紧支、固定各阶导数一致有界的光滑函数。写
$$
 \begin{aligned}
 z_s(c,x)&=\mathbf1_{s\nmid c}\sum_{h\ne0}
                   \phi_s(h/H)\mathrm e_s(-h x\bar c),\\
 Z(c,x)&=\sum_s z_s(c,x),\qquad B(c,x)=\sum_s |z_s(c,x)|^2,\qquad
                 E_0=(MH)^2+S^2 .
 \end{aligned}
$$
这里和以下有 $s\mid c$ 时该项定义成零。用 [520](520-a-fourier-sign-with-positive-ray-sums.md) 的 $P,R_C,\sum^*$。逐个 $C$ 有
$$
 \boxed{\displaystyle
       \sum_{c,x}^* P(R_C(c,x))\,|Z(c,x)|^4
                        \lesssim (C^2 V+S^4) E_0 .}                 \tag{1}
$$
$\lesssim$ 可损任意小幂 $S^\epsilon$。特别地，当 $M=S$ 且 $C^2 V\ge S^4$，上界是体积 $C^2 V$ 乘 $(SH)^2$ 再乘任意小幂。这里**只对本原方向**估计，恰是下一步所需的范围。

## 2. 两个正误差

取 $SH\le T\le 16 S^2$，对两个矩形统一证明
$$
 \begin{aligned}
     \sum^* P(R_T)\, B^2 &\lesssim T^2 V(MH)^2,\\
     \sum^* (1+S R_T)^{-12}
                  \left(\sum_s |z_s|\right)^4&\lesssim T^2 V E_0 .
 \end{aligned}                                                       \tag{2}
$$
先看首行。$(c,x)$ 可放宽到 $1\le c\le Y,\ |x|\le Y V$，其中 $Y=2^jT,\ j\ge0$，按环带付 $O(2^{-12j})$。$YV\ge S^2$，在 $x$ 上放长到 $s,t$ 的完整周期。$s\ne t$ 时平方乘积平均 $\ll H^2$，$s=t$ 时 $\ll H^3$，正如 515 第 3 节。合计 $M^2 H^2+M H^3\le2M^2 H^2$。

次行用 $Y=2^j T/S$，这次 $Y\ge H\ge1$。先补 $h=0$ 再作 Poisson，任取固定 $K>2$ 有
$$
 |z_s|\ll_K 1+
       H\sum_{\substack{b\in\mathbb Z\\s\mid x-bc}}
                                    (1+|b|/V)^{-K}.
$$
对 $x-bc\ne0$，这样的 $s$ 至多 $O(\log(2+|x-bc|)/\log S)$ 枚。合计为 $O((1+j)S)$，因为 $HV=S$，而 $YV\le 16\cdot 2^j S^2$。若 $x=bc$，本原性强制 $c=1,\ b=x$。这一项至多 $O_K(MH(1+|x|/V)^{-K})$。所以每个矩形只付
$$
  \ll (1+j)^4Y^2 V S^4+V(MH)^4 .
$$
乘 $O(2^{-12j})$ 求和，用 $T\ge SH\ge MH$ 即得次行。这里包括全部 $c=1$ 的方向，没有将 $x-bc=0$ 按普通除数计。

## 3. 不同素数的四元组

先分实部和虚部。因换 $h$ 为 $-h$ 后仍有同样的光滑表示，可设 $z_s$ 全为实数。把 $[S,2S]$ 切成固定多个 $\log(s/S_0)\in[0,\delta]$ 的区间，$S\le S_0\le2S$，$\delta>0$ 在第 4 节固定。对每个区间只须证明 (1)，最后用四次范数三角不等式。以下固定一区间，允许给每个 $z_s$ 再乘共同的实标量列 $\lambda_s,\ |\lambda_s|\le1$。写
$$
  Q_T(\lambda)=\sum^* P(R_T)\left|\sum_s\lambda_s z_s\right|^4,\qquad
                     Q_T^*=\sup_\lambda Q_T(\lambda).
$$
有限性由 $P$ 的衰减得到。$\mathcal E_4(\lambda z)$ 表示 [515 式 (3)](515-a-fourth-moment-for-projective-prime-sums.md) 的有序互异四元组和，记 $\mathcal E_T(\lambda)=\sum^*P(R_T)\mathcal E_4(\lambda z)$。有
$$
 \begin{aligned}
 Q_T(\lambda)&\le2\mathcal E_T(\lambda)+86\sum^*P(R_T) B^2,\\
 \sum^*P(R_T)|\mathcal E_4(\zeta z)|
      &\le20Q_T^*+21\sum^*P(R_T) B^2
                  \qquad(\zeta_s\in\mathbb C,\ |\zeta_s|\le1).
 \end{aligned}                                                       \tag{3}
$$
后式用 $|a+ib|^4\le2(a^4+b^4)$，以及实部和虚部各自属于允许的系数。

对互异四元组取 $m=s_1s_2s_3s_4$。各 $z_s$ 的斜率平均严格为零，因支持中 $0<|h|<s$。故可逐组用 [520 式 (3)](520-a-fourier-sign-with-positive-ray-sums.md)。置
$$
     D=\frac{S_0^4}{CV},\qquad u=m/S_0^4,\qquad
            D_m=uD,\qquad SH\le D\le16 S^2 .
$$
把等式两边各处的 $P_m$ 换成 $P$，由 520 式 (4) 和本篇 (2) 次行，总误差
$$
     \lesssim \mathcal B,\qquad
     \mathcal B=(C^2 V+(C/D)D^2 V) E_0=(C^2 V+S_0^4)E_0 .
$$
这是先对误差取绝对值，$u$ 在固定紧区间中，每个点上的互异项由 $(\sum |z_s|)^4$ 控制。对偶权提出 $C/D$ 后为 $u^{-1}P(R_D/u)$。因此
$$
       \left|\mathcal E_C(\lambda)+\frac C D\mathcal E_D(\lambda)\right|
               \le\frac C D|\mathcal L(\lambda)|+O_\epsilon(S^\epsilon\mathcal B).
                                                                         \tag{4}
$$
$\mathcal L$ 表示对本原方向、互异四元组求和，单项权为
$\prod_i\lambda_{s_i}z_{s_i}$ 乘 $u^{-1}P(R_D/u)-P(R_D)$。不能对这个差逐项取绝对值再求和。

## 4. 用对偶侧本身吸收变化的尺度

设 $r>0$，取固定光滑帽 $\chi$ 支于 $[-1,5]$，在 $[0,4]$ 等于 1。令
$$
        G_r(v)=\chi(v)\left(
              \frac{e^{-\delta v}P(r e^{-\delta v})}{P(r)}-1\right).
$$
由 520 式 (2)，对 $0<\delta\le 1/10$ 有
$$
    \sup_{r>0}\|G_r^{(j)}\|_\infty\ll_j\delta
             \quad (j=0,1,2),\qquad
    |\widehat G_r(\xi)|\ll\delta(1+|\xi|)^{-2}.
$$
零阶用均值定理，正阶用链式法则。取 $v=\delta^{-1}\log u$，Fourier 反演给
$$
  \frac1u P(r/u)-P(r)
    =P(r)\int_{\mathbb R}\widehat G_r(\xi)
             \prod_{i=1}^4 \mathrm e\!\left(
                     \xi\frac{\log(s_i/S_0)}{\delta}\right)d\xi .
$$
对每个 $\xi$，四个标量可并入同一复数列 $\zeta_s$。虽然 $\widehat G_{R_D}(\xi)$ 依赖方向，它在四元组和之外。因此先对四元组求和，再用 (3) 次行和 (2) 首行，得
$$
     |\mathcal L(\lambda)|\le
             K_1\delta Q_D^*+O_\epsilon(S^\epsilon D^2 V E_0)
$$
其中 $K_1$ 为固定常数，不含 $S^\epsilon$，也不依赖帽 $\phi_s$。代回 (4) 和 (3) 首行，
$$
     Q_C(\lambda)+\frac C D Q_D(\lambda)
            \le 2K_1\delta\frac C D Q_D^*
                          +O_\epsilon(S^\epsilon\mathcal B).
$$
左边对同一个 $\lambda$ 取上确界，至少为 $(C/D)Q_D^*$，也至少为 $Q_C^*$。先固定 $\delta$ 使 $2K_1\delta\le1/2$，右侧第一项至多是该上确界的一半。吸收后即得 (1)。

正是 520 的反号使这一步可行。如果对偶主项本身也只用三角不等式，右侧 $Q_D^*$ 的系数不会随 $\delta$ 趋于零。

## 5. 复验

[程序](check_521.py) 用四枚素数、12 组矩形的 278,100 个本原方向核含 Möbius 修正的高斯换长。有限截断的最大残差小于 $2.3\cdot10^{-15}$，省去修正时最大残差大于 7，方向权可为负。另核 4,608 个有限 Fourier 模式分解恒等式。[PrimitiveProjectiveRadialBounds.lean](PrimitiveProjectiveRadialBounds.lean) 的 8 条定理核小方向、重复项、实虚部、吸收及两个体积的局部代数。运行 `python -B -X utf8 collab/codex/check_521.py`。未形式化 (1) 的解析推导。
