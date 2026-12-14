# 只用奇频率的有限 Euler 积和

## 1. 原行不留除数端点

取 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的 $A,L,U,r,v,b,y$ 和完整窗口，$L=\log(2A),\ U=\lfloor A^{1/16}\rfloor$。在 $b\mid y$ 时记 $c=y/b$。由原端点，
$$
   \lfloor A^{63/64}\rfloor<y<A,\qquad
   \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\qquad
                        1<c<A^{145/256}.
$$
对实数 $t$ 记
$$
  f_t(c)=\prod_{p\mid c}(1-p^{-it}),\qquad
  B_A(t)=\sum_{rv+bc=A}(\log v)(\log b) f_t(c).
$$
积取不同素数，允许 $c$ 有重因子。求和始终用 493 的左右真素数与单位条件。这里不再对 $e$ 求和。

固定 $\sigma>0$，置 $M=\lceil L^{1+\sigma}\rceil$。对 $n\in\mathbb Z$ 取
$$
  u_j=(M-|j|)_+,\quad
   C_M=\sum_{j\in\mathbb Z}u_j^2=(2M^3+M)/3,\qquad
   \lambda_M(n)=\frac{\sum_j u_j u_{j+n}}{C_M},\qquad t_n=\frac{\pi n}L.
$$
在 [498 式 (1)](498-sifting-both-factors-at-a-moving-divisor-cutoff.md) 所用的书面输入下有
$$
 \boxed{\displaystyle
   P(A)=\frac2\pi\!\!
         \sum_{\substack{1\le n\le 2M-2\\ n\ {\rm 奇}}}
        \frac{\lambda_M(n)}n
          \Im\!\left(U^{it_n} B_A(t_n)\right)
                   +O_\sigma(A L^{-\sigma/2}).}                     \tag{1}
$$
所有频率 $|t_n|\ll L^\sigma$。等式允许在每个右素数 $b$ 前另乘同一行内固定的实权 $z_b\in[-1,1]$，两边一起乘。对复权可分别用实部和虚部。$B_A(t)$ 的定义没有 $e$ 上截点，因而通常也不宜在 (1) 中对各个频率先取绝对值。

## 2. 平移平均与整数等号

取周期 2 的函数 $\chi(w)$，在 $-1<w<1$ 时为 $\mathbf1_{w\ge0}$，并置 $\chi(1)=0$。用归一测度 $dw/2$。令
$$
 K_M(w)=\frac1{C_M}\left|\sum_{a=0}^{M-1}
                                      \exp(\pi i a w)\right|^4 .
$$
内和模方的 Fourier 系数为 $u_j$，由此 $K_M\ge0$，积分为 1，频率 $n$ 的系数为 $\lambda_M(n)$，非负且不超过 1，$|n|>2M-2$ 时为零。由几何和和 $\sin(\pi |w|/2)\ge |w|$ 有
$$
 K_M(w)\ll\min(M,M^{-3}|w|^{-4})\quad(0<|w|\le1),
 \qquad\int_{-1}^1|w|K_M(w)\,dw\ll M^{-1}.                           \tag{2}
$$

对于每个 $e\mid c$，写 $z_e=\log(U/e)/L$。充分大时 $-.57<z_e<.065$，$\chi(z_e)=\mathbf1_{e\le U}$，包含 $e=U$。用 $\chi*K_M$ 代替 $\chi$。当 $|w|\le1/40$ 时，
$$
   \chi(z_e-w)=\mathbf1_{e\le U\exp(-Lw)},\qquad
         \exp(\sqrt L)\le U\exp(-Lw)\le A^{1/10}.
$$
此处没有跨周期。先在全部 $e\mid c$ 上带符号求和，再按 $b$ 取绝对值。由 498 式 (1) 使用 $\eta=\sigma/4$，改动至多
$$
          O_\sigma(A L^{1+\sigma/4}|w|+A L^{-J}) .
$$
对 $K_M$ 积分得 $O_\sigma(A L^{-3\sigma/4}+A L^{-J})$。这一步同时控制了卷积在整数跳点的值，未假设 Fourier 级数在跳点等于右极限。

当 $|w|>1/40$，单行改动至多 $\tau(c)$。固定 $y$ 时，因 $v>r$，有至多一对 $r,v$，$b$ 有至多两种取值，因为 $3(111/256)>1$。因此连同两个对数的总费用在积分前为
$$
              \ll L^2\sum_{y<A}\tau(y)\ll A L^3 .
$$
由 (2) 乘上 $O(M^{-3})$ 即可。取 $J>\sigma$，全部平滑费用 $\ll A L^{-\sigma/2}$。

## 3. 不用无限级数的逐行公式

将 $K_M$ 的三角多项式代入卷积。均值为 $1/2$，对 $n>0$ 有
$$
    \frac12\int_0^1\exp(-\pi i n u)\,du
                            =\frac{1-(-1)^n}{2\pi i n}.
$$
正负频率配对，故精确地
$$
 (\chi*K_M)(z)=\tfrac12+\frac2\pi
     \sum_{\substack{1\le n\le 2M-2\\ n\ {\rm 奇}}}
              \frac{\lambda_M(n)}{n}\sin(\pi n z).
$$
对每个 $c>1$，
$$
   \sum_{e\mid c}\mu(e)=0,\qquad
   \sum_{e\mid c}\mu(e)\exp(\pi i n z_e)
                  =U^{it_n} f_{t_n}(c).
$$
两式都是按不同素因子的子集展开。第一式在每行精确消去零频，第二式给 (1)。这里必须对 $c$ 的**全部**正除数展开，不能在 Euler 积中保留 $e\le U$。

还有一个完全实值的写法。令 $d=\omega(c)$，$\operatorname{rad}(c)=\prod_{p\mid c}p$，则
$$
   \Im(U^{it} f_t(c))=
     \sin\!\left(t\log\frac{U}{\sqrt{\operatorname{rad}(c)}}+
                               \frac{\pi d}{2}\right)
                        \prod_{p\mid c}2\sin(t\log p/2).              \tag{3}
$$
这是 $1-\exp(-i u)=2i\exp(-iu/2)\sin(u/2)$ 的逐因子乘积。外面的相位不能把 $\operatorname{rad}(c)$ 无条件换成 $c$。

## 4. 与冻结目标的关系

写 $\mathcal J_\sigma(A)$ 为 (1) 的有限和，含 $2/\pi$。用 [493 式 (8) 前述的全窗比较](493-the-full-prime-row-with-prescribed-right-divisors.md)，也就是 [moments/002](moments/002-reducing-the-left-cofactor-to-one-prime.md) 和它所用的早期输入，取 $\sigma=1/32$ 得到
$$
                   I(A)=\mathcal J_{1/32}(A)+O(A L^{-1/64}).       \tag{4}
$$
因此按同一偶数和同一端点需证 $\mathcal J_{1/32}(A)=o(A)$。任意其他固定 $\sigma>0$ 也给相应等价，误差的指数取 $\min(\sigma/2,1/64)$。这里把端点控制转移到了整个有限和。未证任一非零频率上的抵消，也未证明 (4) 右边为小量。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_499.py`。[程序](check_499.py) 核对 4,247 个四次核的取样、1,600 行上的逐项积分和奇频和、9,607 个 Euler 积及 3,200 组指数。含 623 个有重因子的整数和 685 个整数跳点。整数计数与重叠系数用精确算术，三角函数用浮点数比较。[OddFrequenciesOfThePrefix.lean](OddFrequenciesOfThePrefix.lean) 的 9 条局部定理与 498 合计 18 条，在锁定 Lean 4.36.0 和 Mathlib 下通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。卷积误差与全窗比较未形式化。
