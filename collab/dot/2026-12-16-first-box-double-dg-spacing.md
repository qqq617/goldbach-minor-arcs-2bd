# 第一盒双对偶：短差商和左素数的加性近正交

固定右模数 $B=s t\asymp S^2$，$g\asymp G$，$d\asymp N$ 保留为素数。真实尺度满足 $G^2\ll N$、$N^2\ll B$（都有固定幂余量）。令 $X=BG$。此文只估双补全的 **$d$ 局部因子与差商相位**，不是整个右配对。

## 1. 稀少的近频碰撞

取每个 $d,g$ 的所有单位 $v\bmod d$。频率
$$
 \theta_{d,g,v}
       =\frac{v\bar B\bmod d}{d}+\frac{\bar B\bmod g}{g}\pmod1 .
$$
在模 1 距离 $\ll A^\delta/X$ 的有序碰撞中，除同一个标签外，数量
$$
                         \lesssim A^{O(\delta)}\,N^4G/B .
$$
取 $\delta$ 充分小。若 $g=g'$，不同单位分母 $d,d'$（或同分母异分子）相距至少 $1/O(N^2)$，因此没有非对角。若 $g\ne g'$，第二分量的差为非整数既约分数 $a/m$，$m\le O(G^2)$，由两个分数各自既约且分母不同。若 $d=d'$，总差的正距离至少 $1/(md)$，且不能恰零，因为 $d$ 素数、大于 $m$。因此只需 $d\ne d'$。写第一侧两个分子为 $v_1,v_2$，圆周区间的碰撞强制整数
$$
             \Delta=m(v_1 d'-v_2 d)+a d d' \pmod{m d d'}
\qquad
             |\Delta|\ll A^\delta m N^2/(B G).
$$
$\Delta=0$ 不可能，因为 $m>1$、$(a,m)=1$、两个素数都大于 $m$。给定 $d,\Delta$，由 $a d d'\equiv\Delta\bmod m$ 固定 $d'$ 的一个模 $m$ 类，只有 $O(N/m)$ 个。再分别模 $d,d'$ 恢复唯一分子。因此每个 $(g,g')$ 只付 $\lesssim A^\delta N^4/(BG)$，合计即得。即使 $\Delta$ 上端小于 1 也合法，因为此时没有非零整数。主对角数量 $\asymp N^2G$，故非对角有 $N^2/B\le A^{-.01968}$ 的比例节省（允许小幂）。

## 2. 到真实的 d 局部核

设 $h$ 带 $X$ 长的共同 Schwartz 帽（允许有限光滑分离模式），$n,k$ 固定。$d$ 局部三阶核展开为
$$
 \sum_{v\bmod d}^{*}\mathrm e_d(h v\bar B)
       K_d(n\bar B,\ A k\,\overline{Bv}) ,
$$
其中符号按 $K_p(n,z)=\sum_r^*\mathrm e_p(nr-z\bar r)$；原完整相位取 $-Ak$。若 $(n k,d)=1$，局部系数用素模 Weil 界 $\lesssim\sqrt N$。外差商权有 $1/g$，还允许任意依 $d,g,n,k$ 及固定模式的单位权（如 $\chi_B(d^3)$）；并允许各 $d,g$ 在 $h/X$ 上不同的统一光滑乘子，导数仅损固定对数幂。工作先在没有 $h$ 的 CRT/公因子硬掩码的量上。Poisson 后 h-核至多 $X(1+X\|\theta-\theta'\|)^{-D}$；以 $A^\delta$ 倍带截断，尾从多项式界任意删掉。上节计数给
$$
 \boxed{\displaystyle
 \sum_h\left|\sum_{d,g}\frac{1}{g}a_{d,g}(h/X)
           \mathrm e_g(h\bar B)
            \sum_{v\bmod d}^*\mathrm e_d(hv\bar B)
                    K_d(n\bar B,Ak\overline{Bv})\right|^2
             \lesssim X N^3/G .}                                 \tag{1}
$$
这里交叉计数乘最大的平方权 $N/G^2$ 后确实比同标签主项小。单位 $h\bmod d$ 可加回：若 $d\mid h$、$n,k$ 都为单位，整个 $d$ 局部核恰为 $1$；固定 $h\ne0$ 原来遗漏的 $d$ 个数只有除数级。$h=0$ 单点粗界仍低于 (1)。

若采用 $R=A^{.303}$、保留 $(h,g)<L_*=A^{.016}$，(1) 仍成立。在 $h\ne0$ 时，坏 $g$ 至多 $\lesssim A^\epsilon G/L_*$ 个，因为存在 $m\mid g,h,\ m\ge L_*$。先对这些 $g$ 作 Cauchy。固定 $g,m$ 上，$h=m i$ 的长窗为 $X/m\ge B\gg N^2$，在不同 $d,v$ 的频率 $m v\bar B/d$（模 $d$ 仍单位且单射）用通常加法大筛，给 $\lesssim (X/m)N^3$。合计上述 Cauchy 因子、$g^{-2}$、$O(G)$ 个 $g$ 和除数级多个 $m$，坏块平方至多 $\lesssim X N^3/L_*^2$。因 $L_*^2\gg G$，小于 (1) 预算。$h=0$ 按单点处理。这一部分大筛允许光滑尾与 $d,g$ 的平滑乘子；也可先统一分成 Fourier 模式。

## 3. 暂不能乘回右侧核

式 (1) 中 $B$ 固定时剩余的右因子为 $\operatorname{Kl}_{3,B}(-A h n k\bar d^3)$，它随 $d$ 变，不能乘一个点态上界后交换到 $d$ 和之外。先作右 Mellin 分离会使 $\chi_B(d^3)$ 成为允许的权，但按绝对值合计右 Mellin 谱多 $\sqrt B$，比这一局部增益大。进一步打开右核，其 $h,n$ 加性坐标必须一起配对；仅对齐 $h$ 的频率并不足以估完第一盒。这是一份独立的近正交估计和可用范围，不是全核界。

