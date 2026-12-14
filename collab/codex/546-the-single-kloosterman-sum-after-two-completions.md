# 两列补全后只用一个 Kloosterman 和

## 1. 从实际平方得到的式子

沿用 [544](544-smoothing-the-two-columns-on-the-determinant-line.md) 的光滑大权、$B=P S V L^{C_2}$、正和 $\mathcal U$ 及 [545](545-combining-the-two-prime-columns-at-one-modulus.md) 的
$$
       p=l r,\qquad Q=s t,\qquad k=h_1 t-h_2 s .
$$
两素数不整除 $Ar$ 且相异，$\lambda_s(h)=\phi_s(h/H)\mathbf1_{h\ne0}$。定义
$$
 \boxed{\begin{aligned}
 \mathcal K={}&\sum_{l,r}\sum_{s\ne t}
   \frac{F N B}{p}\sum_{h_1,h_2}
      \lambda_s(h_1)\overline{\lambda_t(h_2)}
        \widehat\Psi\!\left(\frac{B k}{pQ}\right)\\
  &\quad\cdot\sum_{i,j\in\mathbb Z}
          \widehat\psi\!\left(\frac{F i}{Q}\right)
          \widehat\Phi\!\left(\frac{N(ir+jQ)}{pQ}\right)
             \frac{S(ir+jQ,A k;pQ)}{pQ}.
 \end{aligned}}                                                     \tag{1}
$$
对 544 中同一套共同帽及 $l,r$ 权，逐充分大偶数 $A$，
$$
  \boxed{\displaystyle
       \mathcal U=\mathcal K+
                 O_\epsilon(A^{\epsilon-.01182}\Gamma_* F S^2).}   \tag{2}
$$
$\mathcal K$ 是实数。正和中的同素数项以外是等式，未删去异素数项中的 $i=0$ 或 $j=0$。特别地，$A$ 与 $p$ 可以有公因子。下文所有 Fourier 变换都在各自变量上取负号。

## 2. 两个方向上的 Poisson

按 544 式 (5) 去同素数项，由 [543 式 (3)](543-the-single-row-and-its-reduced-frequencies.md) 的周期分解以及 545 式 (1)–(2)，固定 $i,h_1,h_2,l,r,s,t$ 后，除去帽、$F/Q$ 和 $\widehat\psi$，剩下
$$
 S(i r\bar p,A k\bar p;Q)
 \sum_{(d,p)=1}\Phi(d/N)\,
        \mathrm e_p((i r d+A k\bar d)\bar Q)
        \mathrm e\!\left(-\frac{i r d}{pQ}\right)
 \sum_{b\equiv A\bar d\bmod p}
       \Psi(b/B)\mathrm e\!\left(-\frac{k b}{pQ}\right).
$$
这里 $\bar Q$ 及 $\bar d$ 都模 $p$。最后的和等于
$$
    \frac Bp\sum_{a\in\mathbb Z}
       \mathrm e_p(a A\bar d)
               \widehat\Psi\!\left(\frac Bp(a+k/Q)\right)
                  =\frac Bp\widehat\Psi\!\left(\frac{B k}{pQ}\right).
$$
理由是 $B/p>4,\ |k|/Q<1/4$ 且 $\widehat\Psi$ 支于 $[-1,1]$。这是完整模 $p$ 进程的 Poisson，不需人为给非零 $a$ 另留一项。

对 $d$ 先固定模 $p$ 的单位类，Poisson 后合成
$$
      \frac Np\sum_{j\in\mathbb Z}
           \widehat\Phi\!\left(\frac{N(i r+jQ)}{pQ}\right)
          S((i r+j Q)\bar Q,A k\bar Q;p).
$$
写 $J=i r+jQ$，中国剩余定理给
$$
    S(i r\bar p,A k\bar p;Q)\,
    S(J\bar Q,A k\bar Q;p)=S(J,A k;pQ).                             \tag{3}
$$
因为 $J\equiv i r\bmod Q$，且两个自变量都按同一个互补模数的逆元缩放。只要 $(p,Q)=1$，无须 $J,A k$ 为单位。总因子 $(F/Q)(B/p)(N/p)$ 就是 (1) 的 $F N B/p$ 乘 $1/(p Q)$。和式的实性也可由交换 $(s,h_1)$ 与 $(t,h_2)$ 并取 $(i,j)$ 的相反数看出。

## 3. 两个频率标签都能反求

充分大时有
$$
 \begin{aligned}
      & |i|\le Q/F,\quad |j|\ll S/F,\quad |J|\ll S^3/F,\\
      & 0<|h_1|,|h_2|\ll_{\log} H,\qquad
                  0<|k|\le pQ/B\ll_{\log} S H .
 \end{aligned}
$$
$|J|\le pQ/N$ 给第一行后两项。由 $(r,Q)=1$，同一个 $J$ 必使 $i$ 同余模 $Q$，且 $2Q/F<Q$，故 $i,j$ 唯一。$k$ 同样由模 $s,t$ 的两个同余和 $H<S$ 的固定幂余量唯一反求 $h_1,h_2$。$J=0$ 只在 $(i,j)=(0,0)$。在中心 $|i|,|j|,|J|,|k|$ 的上界指数依次为 $.5725,.2725,.8725,.4525$，$p Q$ 的指数为 $1.1625$。一般有
$$
         \frac{A|J k|}{(pQ)^2}\le \frac A{N B}\ll_{\log}1.
$$
因此这里的 Kloosterman 核在有界至对数的实参数上。这个尺度关系没有给出 (1) 所需的消去。

[复算](check_546.py) 对周期化后的权做两次有限求和，228 个 (3) 的核查包含 192 个非单位第一指标，另核对 1,317 个不同频率标签。[CompletingBothDeterminantVariables.lean](CompletingBothDeterminantVariables.lean) 的局部证明覆盖中国剩余、$b$ 零频、$J$ 的反演及归一化。运行 `python -B -X utf8 collab/codex/check_546.py`。
