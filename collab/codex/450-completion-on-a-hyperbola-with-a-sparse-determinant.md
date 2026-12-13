# 对稀疏行列式补全两列

## 1. 一个可直接加权的估计

沿用 [449 第 1 节](449-multiplicative-energy-of-rounded-inverses.md) 的尺度、小幂截断及 $p,v,R,X=vR$。写 $\mathrm e(x)=\exp(2\pi i x)$，$\mathrm e_m(x)=\mathrm e(x/m)$。令 $1\le B\le C$ 为整数，$T\ge1$，$\kappa,\sigma$ 为非零整数，
$$
      1\le U\lesssim T/C,\qquad |\kappa|T\lesssim pX,\qquad
      \rho=\frac{\max((p,\kappa B),(p,\kappa C))}{p}.
$$
给定 $W$ 为四元紧支光滑权，所有所需有限阶导数 $\lesssim1$。允许固定权 $z_{j,r}$ 满足 $|z_{j,r}|\lesssim1$，设
$$
 \begin{aligned}
 C_j(m)&=\sum_{0<|r|\lesssim R,\ (vr,p)=1}
                  z_{j,r}\,\mathrm e_p(\kappa m\overline{vr}),\\
 \mathcal P&=\frac1{T^2R}\sum_n c_n\sum_{u\asymp U}
       \sum_{\substack{i,k,w\in\mathbb Z\\u w-i k=\sigma n}}
 W\left(\frac{Bi}T,\frac{Ck}T,\frac{Bw}T,\frac{Cu}T\right)
                      C_1(Bi)\overline{C_2(Ck)}.                    \tag{1}
 \end{aligned}
$$
$u>0$，负号可用 $(-u,-w)$。$c_n$ 是支于 $|n|\lesssim N$ 至多 $\lesssim M$ 个整数的任意系数，模长 $\lesssim1$，$M,N\ge1$。权 $W,z_{j,r}$ 须对所有 $n$ 共用。将 (1) 按 449 的截断分为两项，允许任意负幂误差，则
$$
 \boxed{\begin{aligned}
 |\mathcal P_{\rm small}|&\lesssim
 \frac{\sqrt{(M+U)M}}{B T}
    \sqrt{ U(1+X/R^2+\rho X)+X^2R^2},\\
 |\mathcal P_{\rm large}|&\lesssim
              \frac{\sqrt M}{B T R}\big(U+p\sqrt N\big).
 \end{aligned}}                                                      \tag{2}
$$
第二行可按任意一组 $c_n$ 的子集分别使用。特别地，若 $n=t n'$，可把 $t$ 吸收到 $\sigma$ 中，$N$ 随之改为 $n'$ 的长度。$\sigma$ 与补全模数之间不作互素假设。

## 2. 依赖行列式的光滑权

固定 $u$，以 $u\mid ik+\sigma n$ 消去 $w$，令
$$
    \delta=Cu/T,\quad \omega=\sigma n B C/T^2,\quad
    x=B i/T,\quad y=C k/T .
$$
第三个权坐标为 $(xy+\omega)/\delta$。对 $i,k$ 在模 $u$ 的各类上用 Poisson。取
$$
  t_1\equiv\kappa B\overline{vr},\quad
  t_2\equiv-\kappa C\overline{vr'}\pmod p .
$$
当两个整数频率为 $a,b$，积分为
$$
 \begin{aligned}
  I(\omega)&=\int W(x,y,(xy+\omega)/\delta,\delta)
                    \mathrm e(-\alpha x-\beta y)\,dx\,dy,\\
  \alpha&=\frac{T}{uB}(a-u t_1/p),\qquad
  \beta=\frac{T}{uC}(b-u t_2/p).
 \end{aligned}
$$
系数为 $T^2/(BCu^2)$，另乘第 3 节的有限和。只需
$$
             |a-u t_1/p|,\ |b-u t_2/p|\lesssim1.                   \tag{3}
$$
事实上 $x,y$ 导数至多各花 $O(1+1/\delta)$，而 $\delta T/(u B)=C/B\ge1$ 且 $\delta T/(u C)=1$。当 $\delta$ 稍大于 1 时所需的伸缩也只是小幂。按所取截断分部积分到足够多次，总尾为任意负幂。这里先将较大的 $C$ 放到 $u$ 所在的一列。

仅有 (3) 尚不能对 $n$ 用正交。对 $\omega$ 再取实 Fourier 变换，改用 $z=(xy+\omega)/\delta$，精确地
$$
 \widehat I(\xi)=\delta\int W(x,y,z,\delta)
    \mathrm e(-\xi\delta z+\xi xy-\alpha x-\beta y)\,dx\,dy\,dz.
$$
对 $z$ 和 $y$ 分部积分分别得 $(1+\delta|\xi|)^{-D}$、$(1+|\xi x-\beta|)^{-2}$。取 $x$ 的积分后
$$
          |\widehat I(\xi)|\lesssim_D
       \frac{\delta}{1+|\xi|}(1+\delta|\xi|)^{-D}.                  \tag{4}
$$
故除去 $\delta$ 后，整个 $u\asymp U$ 上有共同的可积包络，积分 $\lesssim1$。反演后只有模长 1 的 $\mathrm e(\xi\sigma n B C/T^2)$ 并入 $c_n$。因而在同一 $\xi$ 下，留在频率端的系数可以依赖 $u,r,r',a,b$，与 $n$ 无关。若省去 $\xi xy$ 对 $x,y$ 的振荡，只用绝对积分，则会多付 $1/\delta$。

## 3. 不可逆的情形

模 $u$ 的完整和是
$$
 \begin{aligned}
 &\sum_{\substack{x,y\bmod u\\xy\equiv-\sigma n\bmod u}}
           \mathrm e_u(a x+b y)\\
 &\quad=\sum_{\substack{d L=u\\d\mid a,\ d\mid b}}
      d\sum_{h\bmod L}^*
       \mathrm e_L\left(h\sigma n-\bar h(a/d)(b/d)\right).           \tag{5}
 \end{aligned}
$$
插入模 $u$ 的加法正交，乘子写成 $d h$，$(h,L)=1$。先按模 $L$ 的类求和，强迫 $d\mid a,b$，产生 $d^2/u$。余下的 $x,y\bmod L$ 和给 $L$ 倍所列相位。$L=1$ 时单位和约定仅有相位 1，包含零乘子。结合 (4) 后每项的系数是
$$
    \frac1{T^2 R}\frac{T^2}{BCu^2}\,\delta d=\frac1{B T R L}.
$$

对于小 $d$，令 $\lambda$ 遍历满足 (3)、$d\mid a,b$ 的全部 $(r,r',a,b)$ 标签，写 $P_\lambda=(a/d)(b/d)$，$w_\lambda$ 为上节除去可积包络后的权。由两次离散正交
$$
 \begin{aligned}
 H_{u,d}(j)&=\frac1L\sum_{h\bmod L}^*
      \mathrm e_L(hj)\sum_\lambda w_\lambda\mathrm e_L(-\bar hP_\lambda),\\
 \sum_{j\bmod u}|H_{u,d}(j)|^2
 &=\frac dL\sum_{h\bmod L}^*
      \left|\sum_\lambda w_\lambda\mathrm e_L(-\bar hP_\lambda)\right|^2
       \lesssim d E(u,d).
 \end{aligned}                                                        \tag{6}
$$
最后先把 $\bar h$ 放宽至全体余数，再用 [449 式 (1)](449-multiplicative-energy-of-rounded-inverses.md) 的标签。另一方面
$$
 \sum_{u\asymp U}\sum_{j\bmod u}\left|\sum_{\sigma n\equiv j\bmod u}c_n\right|^2
                          \lesssim UM+M^2 .
$$
异项用 $u\mid\sigma(n-n')$ 的除数界。按 $(u,j)$ 用 Cauchy，同一 $u$ 内至多除数个 $d$，(6) 和 449 式 (2) 证明 (2) 第一行。

## 4. 共振项只用一次加法大筛

大 $d$ 时由 449 式 (8)–(9)，每个 $L$ 的标签对只有 $\lesssim1$ 个，且 $U\lesssim p L$。令 $L\asymp V$。按 $u$ 是 $L$ 的倍数、最多 $O(U/V)$ 种来计，(5) 给出
$$
   |\mathcal P_{\rm large}(V)|\lesssim
      \frac{U}{B T R V^2}
      \sum_{L\asymp V}\sum_{h\bmod L}^*|S(\sigma h/L)|,\qquad
                    S(x)=\sum_n c_n\mathrm e(nx).
$$
固定 $g=(\sigma,L)$，有除数个 $g$。约分后分母 $\asymp V/g$，每个既约类的重数至多 $g$，不同点在单位圆相距 $\gg(g/V)^2$。在间距 $\delta_0$ 的点集上，
$$
       \sum_j |S(x_j)|^2\lesssim(\delta_0^{-1}+N) M.
$$
取互不相交、长度 $\asymp\delta_0$ 的小区间，用区间平均加 $\int 2|S S'|$，再由 Parseval 和 Cauchy 即得。故每组绝对值和至多
$$
      \lesssim g\,\frac Vg\sqrt{((V/g)^2+N)M}
                      \le V(V+\sqrt N)\sqrt M.
$$
代回并用 $U/V\lesssim p$ 得 (2) 第二行。即使 $\sigma$ 很大，这里也只花除数幂。

## 5. 复验

[CompletedHyperbolas.lean](CompletedHyperbolas.lean) 的五条局部定理核对配方、尺度、取整宽度、前因子及最后一次实数估计。依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[程序](check_450.py) 以分圆多项式作整数除法，对 (5) 逐项比较 3,927 组，其中 1,519 组右端不是单位，另对 $u\le10$ 穷举 3,025 组，核对 123 组 (6) 放宽后的 Parseval 等式。光滑性、Poisson、(4) 与求和估计均为书面推导。
