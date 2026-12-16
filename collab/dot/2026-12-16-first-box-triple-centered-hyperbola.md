# 第一盒 primitive 二阶核的双加法变换：三个独立中心化的整除条件

沿用 [两阶 primitive 核](2026-12-16-first-box-double-rank-two-core.md) 的 $Q=d s t$、$B=s t$，和 [双补全](2026-12-16-first-box-double-reciprocal-completion.md) 中共同分离的 $u$、$r$ 帽 $\nu,\omega$。这里给出精确式，不作任何独立性假设。

## 1. 素数上的中心化双曲线

设 $p$ 是素数、$\mu$ 是单位。对 $h,n\bmod p$ 令
$$
 \mathcal F_{\mu,p}(h,n)=
       \mathbf1_{hn\ne0}\bigl(\operatorname{Kl}_{2,p}(\mu h n)-1/(p-1)\bigr),
 \qquad \operatorname{Kl}_{2,p}(w)=\sum_{v\bmod p}^*\mathrm e_p(v+w\bar v).
$$
加法变换取正号、无归一化，则
$$
 \boxed{\displaystyle
 \sum_{h,n\bmod p}\mathcal F_{\mu,p}(h,n)\mathrm e_p(a h+b n)
   =p^2\mathbf1_{a b\ne0}
               \left(\mathbf1_{a b=\mu}-\frac1{p-1}\right).}       \tag{1}
$$
先不开单位掩码，也不减常数。开 $v$ 后 $h,n$ 正交，原双变换为 $p(p\,1_{ab=\mu}-1)$；在 $v\ne0$ 的完整和中，$ab=\mu$ 才令一次系数为零。然后去掉 $h=0$、$n=0$（同一个 $(0,0)$ 加回一次），用 $\operatorname{Kl}_{2,p}(0)=-1$。再扣去 $(p-1)^{-1}$ 乘两份单位 Ramanujan 和。四种 $a,b$ 零/非零组合代入，得到 (1)。

## 2. CRT、符号以及双补全的逆向

在全局取 $x\bmod Q$ 单位，$q_p=Q/p$。局部参数 $\mu_p=A\bar x\bar q_p^{\,2}$，明确把 $h,n$ 的单位指示放在 (1) 内。因 Fourier 逆变换的负号，给每个 $p$ 代 $a=-v\bar q_p,\ b=-w\bar q_p$。于是对所有整数 $h,n$（单位外补零）有
$$
 \mathbf1_{(hn,Q)=1}\operatorname{Kl}_{2,Q}^{\rm prim}(A h n\bar x)
 =\sum_{v,w\bmod Q}^* \mathrm e_Q(hv+nw)
       \prod_{p\mid Q}
          \left(\mathbf1_{x v w\equiv A\bmod p}-\frac1{p-1}\right). \tag{2}
$$
每个 $p^2$ 已由 Fourier 逆变换消去；没有漏乘 $Q$，也没有负 $A$ 的歧义。这里 $+A$ 来自原三阶核 $-A(a t-b s)$ 打开后设置 $x=A h n/(v r)$，如二阶稿。两条内频率的 Poisson 权仍是 $H^2W_s(x)W_t(x)$。

现在在 (2) 上乘双补全原权
$$
   \frac{NR}{gQ^2}\widehat\nu(Nh/(gQ))\widehat\omega(Rn/Q)\mathrm e_g(h\bar B)
$$
并对整数 $h,n$ 完整求和。用
$$
 \mathrm e_g(h\bar B)
    =\mathrm e(hd/(gQ))\,\mathrm e_Q(-h d\bar g).
$$
$h$ 的逆 Poisson 精确选 $u\equiv d\bmod g,\ u\equiv g v\bmod Q$，并给 $\nu(u/N)$；$n$ 精确选 $r\equiv w\bmod Q$，给 $\omega(r/R)$。故 primitive 双对偶余式等于物理有符号量
$$
 \boxed{\displaystyle
 H^2\!\sum_{d,g,s\ne t}
 \sum_{\substack{u\equiv d\bmod g,\ r\in\mathbb Z\\(ur,Q)=1}}
 \sum_{x\bmod Q}^{*}
    \nu(u/N)\omega(r/R)W_s(x)W_t(x)
       \prod_{p\mid Q}
        \left(\mathbf1_{p\mid xur-Ag}-\frac1{p-1}\right).}         \tag{3}
$$
仅剩固定模式的外系数可以原样乘回；所有分母因子已在逆 Poisson 对消。带负 $r$ 的长举也用同一式。严格说 (3) 是式 (1) 所定义的两条单位指示、加上 Mellin 保留 primitive 的同一个余式，而非把单位项和未单位项硬做正交。

## 3. 兼容哪些掩码

* $x$ 的单位代表可按依 $d,g,s,t,x$、但不依 $h,n,u,r$ 的掩码筛选：该权在 (2) 外，可一直带到 (3)。因此 [稀疏 $x$ 剪裁](2026-12-16-first-box-double-rank-two-sparse-x.md) 可直接用 (3) 的 $2^3$ 项展开再证：固定 $x,u,r,g$ 后，每个未付 $1/(p-1)$ 的素数必须整除同一 $xur-Ag$，若其非零则由除数界确定；其他素数的自由长度被 $1/(p-1)$ 抵销。
* 兼容短差商高公因子删除。设 $\gamma_g(m)=\sum_{j\mid m,\ j\ge L_*}\mu(m/j)$。保留 $(h,g)<L_*$ 时，对第一个外同余改用带权叠加
$$
 \sum_{m\mid g}\frac{\mathbf1_{m=1}-\gamma_g(m)}m
       \sum_{u\equiv d\bmod g/m}\nu(u/N)(\cdots),
$$
如 [短差商投影](2026-12-16-first-box-double-gcd-projection-strengthened.md)。它来自 $m\mid h$ 的精确逆 Poisson，与 (2) 的局部选择可交换。不可把所有新 $u$ 合计直接当作非负量。
* 在上述精确式使用前不硬截 $h,n$；Schwartz 尾可在合适位置用任意精度误差删。若剪裁依具体 $h,n$ 而非这类可投影掩码，不能直接把 (3) 当作保留的物理式。

式 (3) 清楚区分了纯计数与需要的取消：三条件都取真项时，固定 $x,u,r,g$ 用除数界无独立性假设；但达到原第一盒要的是三个中心化因子的**有符号**加总。单个局部上的完整均值为零不等价于被同一整数 $xur-Ag$、共同 $x$-盒及 $u\equiv d$ 约束后的独立性。

