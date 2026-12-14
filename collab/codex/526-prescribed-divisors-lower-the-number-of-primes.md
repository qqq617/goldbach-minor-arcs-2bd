# 固定一个真除数后减少素因子数

## 1. 归纳所需的估计

沿用 [525](525-large-divisors-on-primitive-rays.md) 的 $Y,L,K,k,S,H,V,z_s,\mathcal B_T$ 及 [524](524-six-mobius-factors-in-a-fourth-power.md) 的 $Z_r,N_d,B$。为在换长时留出余地，定义高度区间
$$
       \mathcal I_j=[Y^{-10(K-j+1)},Y^{10(K-j+1)}],
                  \qquad 0\le j\le K .
$$
对 $j$ 定义断言 $\mathsf P(j)$，对每份满足 525 第 1 节条件、每个 $s$ 至多有 $j$ 枚素因子的表，及每个 $T\in\mathcal I_j$，
$$
              \|Z_1\|_{T,4}\le M_j\mathcal B_T^{1/4}.               \tag{1}
$$
可取 $M_0=1$，因 $s=1$ 时内和为空。只看 $M_j\ge1$。

取 $1\le k\le K$，假设 $\mathsf P(k-1)$。现在每个 $s$ 至多有 $k$ 枚素因子。允许 $T$ 在 $\mathcal I_k$ 两端各向外放宽 $Y^6$ 倍，记放宽的区间为 $\mathcal I_k^+$。则
$$
 \boxed{\begin{aligned}
    \|B^{1/2}\|_{T,4}&\ll L^{O(K)}M_{k-1}\mathcal B_T^{1/4},\\
    \|N_d\|_{T/d,4}&\ll L^{O(K)}M_{k-1}\mathcal B_T^{1/4}/d
                                             \qquad(1<d\le V).
 \end{aligned}}                                                      \tag{2}
$$
注意 $N_d$ 的求和指标是 $r$ 的所有 $d$ 倍数。两式可分别用于四列的不同标量权，只要归一后的 $\phi_s$ 满足 525 的导数条件。证明中归纳常数只出现一次。

## 2. 模 $r$ 的选择和新的纵横比

固定 $1<r\le V$，估计 $Z_r$。可假定有 $r\mid s$，均写 $s=r m$，$(r,m)=1$，$\omega(m)\le k-1$。取 $U\in\mathcal I_{k-1}$。有
$$
 \boxed{\displaystyle
  \|Z_r\|_{U,4}^4
       \ll L^{O(K)}M_{k-1}^4
              \left(U^2 V+\frac{S^4}{r^3}\right)
                          \left(\frac{SH}{r}\right)^2 .}             \tag{3}
$$
在 $(r,c)=1$ 的方向上唯一写
$$
             x=i c+r y,\qquad 0\le i<r .
$$
这是按 $x\bar c\bmod r$ 选择 $i$。$(c,x)=1$ 给 $(c,y)=1$。固定 $i$，用 $\sum_{a\mid(h,r)}\mu(a)$ 展开 $(h,r)=1$，只须 $a\le H$。令 $h=a h'$。因 $(a,m)=1$，剩下 $(h',m)=1$，且
$$
          \mathrm e_{r m}(-h x\bar c)
           =\mathrm e\!\left(-\frac{h i}{r m}\right)
                          \mathrm e_m(-h' a y\bar c).               \tag{4}
$$
新的帽为 $\phi_{rm}(u)\mathrm e(-u H i/(rm))$，$u=h'/(H/a)$。$H i/(rm)\le Hr/S\le1$，其零至八阶导数只需乘一个绝对常数恢复归一。

将 $(c,x)$ 换成 $(c,a y)$，仍有 $(c,a y)=1$，固定 $i,a$ 后为单射。此时
$$
    S'=S/r,\qquad H'=H/a,\qquad V'=S'/H'=Va/r,\qquad
                \frac{a y}{V'}=\frac{x-i c}{V}.
$$
因 $r\le V$，$1\le H'\le S'$ 且 $i/V\le1$。所以新旧两个半径在绝对常数倍内等价，用 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md) 比较 $P$ 权。放到全部本原方向后可以使用 $\mathsf P(k-1)$。对每个 $i$ 的 $a$ 求和用四次范数的三角不等式，只花 $\tau(r)\le 2^k$。对 $i$ 则是**第四次方直接相加**，因每个原方向只在一个 $i$ 上。所需的体积等式为
$$
   r\big(U^2 V'+(S')^4\big)(S'H')^2
      =\left(\frac{U^2 V}a+\frac{S^4}{r^3 a^2}\right)
                                                  (SH/r)^2 .
$$
这证明 (3)。若不同时将 $y$ 换成 $a y$，(4) 中出现的频率限制就与 (1) 的输入不一致。

## 3. 对 $r$ 求和

统一取 $1\le d\le V$，$d=1$ 时只求 $r>1$。设 $U=T/d$，有 $U\in\mathcal I_{k-1}$。$r>V$ 的部分已经由 525 式 (1) 给出。对 $1<r\le V,\ d\mid r$，有
$$
      U^2 V+S^4/r^3\le (T^2 V+S^4)/d^2 .
$$
对平方和用二次范数的三角不等式和 (3)，得
$$
 \begin{aligned}
 \left\|\left(\sum_{\substack{1<r\le V\\d\mid r}}
             |Z_r|^2\right)^{1/2}\right\|_{T/d,4}^{\,2}
     &\le\sum_{\substack{1<r\le V\\d\mid r}}\|Z_r\|_{T/d,4}^{\,2}\\
     &\ll L^{O(K)}M_{k-1}^2
         \frac{(T^2 V+S^4)^{1/2} SH}{d}
                   \sum_{\substack{r\le V\\d\mid r}}\frac1r
      \ll L^{O(K)} M_{k-1}^2\mathcal B_T^{1/2}/d^2 .
 \end{aligned}
$$
开方即得 (2)。

## 4. 复验

[程序](check_526.py) 核 17,074 次坐标分拆、55,952 个本原像、167,856 个相位及 4,230 组有理体积不等式。[ShortDivisorsReduceTheOrder.lean](ShortDivisorsReduceTheOrder.lean) 的 8 条定理核整除、坐标、纵横比和归一化等局部代数。运行 `python -B -X utf8 collab/codex/check_526.py`。归纳的解析部分未形式化。
