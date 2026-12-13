# 固定一个平移尖点，改为对特征取平均

## 1. 能保留哪些局部条件

以下要处理 [354 式 (7)](354-a-determinant-after-two-fourier-transforms.md) 中 $(c,g)>1$ 留下的条件。先把 [356 式 (3)](356-the-coprime-geometric-moduli-of-the-periodic-fourth-moment.md) 推到允许非单位指标的形式。记
$$
       g\mid B_0,\quad L=g B_0,\quad \theta=7/64 .
$$
这里 $B_0,g$ 是正整数。用 [355](355-averaging-the-translated-cusps.md) 的 $U_x,R_f$ 及不除面积的内积。对绝对值主要在 $N$ 的非零同号指标，固定任意 $x\bmod g$，有
$$
 \boxed{\displaystyle
     \frac1{\varphi(g)}\sum_{\chi\bmod g}
       \sum_{f,\chi}^{T}\left|\sum_n a_n R_{f|U_x}(n)\right|^2
       \lesssim(1+T)^{C_1}(1+N/L)\|a\|_2^2 .}                      \tag{1}
$$
权、谱高和连续谱仍与 355 一致。这里的 $a_n$ 不依赖 $\chi$，乘一个随 $\chi$ 变动、模长不超过 1 的共同标量无妨。$n$ 不必与 $L$ 互素。

**证明。** 在 355 第 3 节的共同 Hilbert 空间内，对固定权把允许的 $\chi$ 空间取正交直和。其等价描述是在 $\Gamma_0(L)$ 中 $d\equiv1\bmod g$ 的子群下不变的空间；这一商群是模 $g$ 的单位群。该子群被每个 $U_x$ 正规化。直接地，若 $\gamma$ 在此子群中，则 $a,d\equiv1\bmod g$，
$$
 (U_x\gamma U_x^{-1})_{21}
     =c+B_0 x(a-d)-B_0^2 x^2 b,\qquad
 (U_x\gamma U_x^{-1})_{22}=d+B_0 x b .
$$
故 $U_x$ 在整个直和上酉，亦保持所取的谱截断。左边按每个权看，是一个线性泛函的对偶范数平方除以 $\varphi(g)$。换基后可把 $x$ 直接换成 0。连续谱用 355 第 3 节的谱波包论证，平移保持每个谱参数。于是 355 式 (4) 逐个特征相加即证 (1)。这里不需要对单个 $\chi$ 在非标准尖点使用带导子幂的估计。

## 2. 固定内部单位类后的双线性估计

设 $j_*$ 为模 $g$ 单位，$r$ 为任意模 $g$ 的类。记
$$
 S_{j_*}(\ell,a;c)=
     \sum_{\substack{j\bmod c\\(j,c)=1\\j\equiv j_*\bmod g}}
                       \mathrm e_c(\ell j+a\bar j),\qquad g\mid c .
$$
取 $B>0,\ (B,L)=1$。令 $\ell,u,v$ 的绝对值分别在 $J,U,V$ 的倍区间，均不取 0，$v>0$ 固定在一个模 $g$ 的单位类且 $(v,L)=1$。$\ell,u$ 可有任意公因子，亦可与 $L$ 不互素。设 $I\asymp\mathcal I$ 为正整数，$W$ 为共用光滑帽，
$$
       \Xi^2=\frac{B J U V}{B_0^2\mathcal I^2}\lesssim1 .
$$
则
$$
 \boxed{\begin{aligned}
 &\left|\sum_{\ell,u,v} a_\ell b_u d_v
          \sum_{I\equiv r\bmod g}
          \frac{S_{j_*}(\ell,B u v;B_0 I)}{B_0 I}
          W\left(\frac I{\mathcal I},\frac\ell J,\frac uU,\frac vV\right)
                  \right|\\
 &\hspace{8mm}\lesssim B^\theta(1+\Xi^{-2\theta})
       (1+U/L)^{1/2}(1+JV/L)^{1/2}\|a\|_2\|b\|_2\|d\|_2 .
 \end{aligned}}                                                       \tag{2}
$$
各列可依赖固定的 $r,j_*$。$u$ 可由若干非零因子的乘积构成，若各因子还有任意耦合的复系数，先按除数界合并即可。帽也可分别依赖这些因子的归一化变量，先光滑分离。

由 355 式 (7) 的证明，对固定 $r$ 只需一个尖点 $x=r\bar j_*\bmod g$，有
$$
   \mathbf1_{I\equiv r\bmod g} S_{j_*}(\ell,Bu v;B_0 I)
     =\frac1{\varphi(g)}\sum_{\chi\bmod g}\chi(j_*)
                          S^\chi_{1,U_x}(Bu v,\ell;B_0 I).
$$
先分离符号，需要时把两指标同时改号并相应改变 $j_*,x$，使 $u>0$。如 356 第 2 节，以 $4\pi\sqrt{B|\ell|u v}/(B_0 I)$ 换去 $I$，用同一 Kuznetsov 公式与光滑分离。谱变换只费 $(1+\Xi^{-2\theta})$ 及可和的谱高权。剩下两列是 $\overline{R_f(Bu v)}$ 和 $R_{f|U_x}(\ell)$。

## 3. 只移动层外因子

在层外本征基上，355 第 4 节的行 Hermite 等式在任意非零指标 $m$ 给出
$$
       \lambda_f(t)R_{f|U_x}(m)=
         \sum_{a\mid(t,m)}\chi(a)
              R_{f|U_{t x/a^2}}(tm/a^2),\qquad(t,L)=1 .             \tag{3}
$$
的确，取 $a'd'=t$ 的一项，和过 $b'$ 后，留下 $d'$ 的倍数。再取指标 $m$ 时要求 $a'\mid m$，相应输入指标为 $d'm/a'$，系数 $d'/\sqrt t$ 与 $R$ 中的平方根比相消。下标的除法均在模 $g$ 的单位群中进行。取 $x=0$ 并作 Möbius 反演即得
$$
       R_f(tm)=\sum_{a\mid(t,m)}
                      \mu(a)\chi(a)\lambda_f(t/a)R_f(m/a).          \tag{4}
$$
两式都不需要 $m$ 与 $L$ 互素。

在第一列先以 $t=B,\ m=u v$ 用 (4)。固定 $e\mid B$，取 $e_1=(e,u),\ e_2=e/e_1$，于是 $u=e_1 u_1,\ (u_1,e_2)=1,\ v=e_2 v_1$。本征值 $\lambda_f(B/e)$ 按 [356 第 2 节](356-the-coprime-geometric-moduli-of-the-periodic-fourth-moment.md) 只费 $\lesssim B^\theta$。再以 $t=v_1,\ m=u_1$ 用 (4)，记本次除数为 $h$，得 $u_1=h u_2,\ v_1=h v_2$。故只余
$$
       \overline{R_f(u_2)}\cdot
                   \overline{\lambda_f(v_2)}R_{f|U_x}(\ell).
$$
层外有 $\overline{\lambda_f(v_2)}=\overline{\chi(v_2)}\lambda_f(v_2)$。用 (3) 展开，固定 $a\mid(v_2,\ell)$ 后，平移下标为 $v_2 x/a^2$。由于 $v$ 固定在同一单位类中，$v_2$ 在固定 $e_2,h$ 后亦如此，故平移下标不动，所有 $\chi$ 值都是整列的共同标量。这正是 (1) 可用的情形。

两列用 Cauchy 并用 (1)，第一列长度至多 $U$，第二列至多 $JV$。固定 $e,e_1,h,a$ 时，第二列合并到一个指标，二范数至多
$$
   \lesssim
       \left(\sum_{a\mid\ell}|a_\ell|^2\right)^{1/2}
       \left(\sum_{e_2 h a\mid v}|d_v|^2\right)^{1/2}
$$
由对 $(\ell/a)(v_2/a)$ 的除数界成立。先对 $a$ 用 Cauchy 和除数界，得到 $\lesssim\|a\|_2(\sum_{e_2 h\mid v}|d_v|^2)^{1/2}$。再乘 $(\sum_{e_1h\mid u}|b_u|^2)^{1/2}$ 后以同样办法和过 $h$。其余标签只有除数个选择，得到 (2)。

(2) 换掉了 356 中先把所有指标都提出为本征值的步骤。即使 $u$ 或 $\ell$ 含有高次层内素因子也能保留。若只知道 $I$ 的某个局部权，逐类应用 (2) 最多付 $g$。下一步需要控制的是内部单位类和各列余类的实际个数，以及不适用 (2) 的零指标。
