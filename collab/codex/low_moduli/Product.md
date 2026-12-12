# 统一三个分母截点的目标

**已暂停，以下是尚未完成的尝试。** 可直接使用的成果见 [已核验的规约](README.md)。本文的统一截点估计没有列入复验记录。

沿用 [实数和](Ramanujan.md) 的记号。令 $F'=T^8 L^7$，
$$
 V'=\max(P_{511/1024},\lfloor\sqrt n/F'\rfloor),\qquad
 D=\lfloor V'/F'\rfloor,\qquad G=\lfloor T^6 L^7\rfloor.
$$
以 $\mathcal H'$ 表示 `retainedLongPrimeShiftItems` 中 $v=bd>V',\ (v,n)\le G$ 的所有行。在 $\mathcal H'$ 内，按原来的 $U<a\le P_{1/4}$、$(n,d)\mid a$、$c$ 无平方因子、$(n,ac)\le P_{1/4096}$、$F_i<ac\le Y$、$acv>K$、$1\le acj<n$ 求和。希望彻底删去对 $b\mid ac$ 的单独测试。

目标为用同一个只依赖 $t=n-acj$ 的核
$$
 B_D(i,t)=(\mathbf 1_{b\mid t}-1/b)
 \sum_{\substack{\ell\mid d\\\ell\mid t}}\frac{\ell}{d}
 \sum_{\substack{u\mid d/\ell\\ b\ell u>D}}\mu(u)
$$
替换原同余核。令 $p_n(i)$ 为保留权重 $\lambda_i C(a)\gamma(c)$，换用 $B_D$ 的行和，在 $\mathcal H'$ 外取零。要证明
$$
 \forall\varepsilon>0\ \exists N\in\mathbb N\ \forall n\ge N,\qquad
 \sum_{i\in\mathrm{longPrimeShiftWideItems}(n)} |r_n(i)-p_n(i)|\le\varepsilon n .
$$
其中 $r_n(i)$ 为原宽集合的完整行。该目标没有偶数或 GRH 假设。实际需要证明的最后一步仍为 $\left|\sum_i p_n(i)\right|=o(n)$ 沿所有充分大偶数成立。

对 $D=0$，内层 Möbius 和只保留 $\ell=d$。对 $D>0$，令 $q=b\ell u$，上式等于 $\frac1v\sum_{q\mid v,\ b\mid q,\ q>D} c_q(t)$。实际证明拟先对 $b\ell u\le D$ 的补集做有限傅里叶展开，每行最多有 $T^2$ 个 $(\ell,u)$。列变量 $x$ 与三个指数变量的选择只在证明低分母上界时使用。
