# 两列的既约分母可以同时截断

## 1. 取共同的 Fourier 尺度

取 [554](554-completing-every-solution-of-the-congruence.md) 的 $G,K,D,Y,C,N,S,F,H$ 及紧支偶权 $f_0$。在本篇 $Z$ 专指
$$
           Z=D Y=C N/G,\qquad
      \operatorname{supp}f_0\subset\{t:1/U\le |t|\le U\}
$$
其中 $U>1$ 固定。把 554 的 $W$ 中的 $f_0(Yg'/c)$ 换成
$$
                      \frac D{d'}f_0\left(\frac{Zg'}{c d'}\right).
$$
按新常数选择帽。因 $d'\asymp D$，仍非负，在各份原位置上 $\gg1$，且 $|g'|\asymp KG$，所以 554 式 (1) 及同素数估计照旧。由 $g'$ 的 Poisson，每个 $d'$ 的前因子都是 $(D/d')/(Z/d')=1/Y$，而实变换取值在 $v/Z$，其中 $v=d'i$。

写 $u_c=(c/C)w_1(c/C),\ z_d=w_2(d/D)$，以下 $d$ 指新整数 $d'$。记 $\mathscr U(n)=\sum_{c\mid n}u_c,\ \mathscr L(n)=\sum_{d\mid n}z_d$，在零处所有正整数都作除数。固定 $s\ne t,\ Q=st,\ k=a t-b s$，定义
$$
     \mathcal B(Q,A k)=\sum_{v\in\mathbb Z}
          \widehat f_0(v/Z)\mathscr L(v)\mathscr U(Qv+A k).
$$
新的充分条件为
$$
 \boxed{\displaystyle
      \left|\sum_{s\ne t}\sum_{a,b\ne0}
       \psi_s(a/H)\overline{\psi_t(b/H)}\mathcal B(Q,A k)\right|
                   \lesssim F N^2 S^3 G^{-2} A^{-\epsilon}.}        \tag{1}
$$
这里将 $i=0$ 加了回来。只要用原权，它对 (1) 左边乘 $G^2/(F N^2 S^3)$ 后的费用是 $\lesssim K G^2 H^2/(F C)$。以下变更权时一律连同这一项一起变更。

## 2. 两次约分

对任意两列有限复权置
$$
          U_r=\sum_{r\mid c}u_c/c,\qquad L_p=\sum_{p\mid d}z_d/d.
$$
$r,p$ 是正整数，无素数限制。用 $e(x)=\exp(2\pi i x)$，$\sum^*$ 取既约分子，模 1 时取 0。则有精确的有限式
$$
 \boxed{\begin{aligned}
  \mathcal B(Q,A k)
   &=Z\sum_{r,p}U_r L_p\sum_{i\bmod r}^{*}\sum_{j\bmod p}^{*}
        e(A k i/r)\sum_{n\in\mathbb Z} f_0\left(\frac{Z B}{rp}\right),\\
  B&= Q i p+j r-n r p .
 \end{aligned}}                                                     \tag{2}
$$
事实上 $\mathbf1_{c\mid m}=c^{-1}\sum_{i\bmod c}e(m i/c)$。将 $i/c$ 约分到分母 $r$，得 $\mathscr U(m)=\sum_r U_r\sum_{i\bmod r}^*e(m i/r)$。同法用于 $\mathscr L$，最后在 $v$ 上 Poisson，采用 $\sum_v\widehat f_0(v/Z)e(v x)=Z\sum_n f_0(Z(x-n))$。这包括 $\mathscr L(0)$，不需要人为指定零处的 Ramanujan 平均。

## 3. 消失区域和余下的重数

每个非零项都满足
$$
 \boxed{\qquad
        1\le |B|\le U r p/Z,\quad (r,p)\mid B,\quad (r,Q)\mid B,
                         \qquad rp\ge Z/U .\qquad}                 \tag{3}
$$
这只用 $f_0(0)=0$、支集上端和 (2) 中的整系数。若 $u_c,z_d$ 分别支在 $c\le C_0,\ d\le D_0$，则在
$$
                 r< Z/(U D_0),\qquad p< Z/(U C_0)
$$
内的系数 $U_r,L_p$ 可以分别任意改变，两处可以同时改动。等价地，也能在这两个区间内改原始的 $u_c,z_d$，因为约分只减小分母。改动后仍以 $C_0,D_0$ 为支集上端。这个结论还允许将 $\mathscr U,\mathscr L$ 各减去其完整周期的平均，前提是两个下限均大于 1。对 (1) 的两列恰有此条件。去均值后也须用 (2) 的完整 $v$ 和。

具体 $C_0\asymp C,\ D_0\asymp D$ 时，
$$
            r\gg Y,\quad p\gg N/G,\quad |B|\ll KG,\qquad (r,Q)=1 .
$$
末式因为 $s,t\gg S$ 而 $K G/S\lesssim A^{-.154055}$。给定 $r,p,B$，可用的 $(i,j,n)$ 至多 $(r,p)$ 个。由 $Q i p\equiv B\bmod r$ 得 $i$ 的个数，$j\bmod p$ 由 $j\equiv(B-Q i p)/r\bmod p$ 确定，最后 $n$ 唯一。非互素情形仍要检查两份既约条件。取中心 $G=F,\ K=A^{.118}$ 时，两个分母的下端指数分别为 $.4445,.2625$。这两个下端不能同时达到，因为还须 $r p\gg A^{.8525}$。

## 4. 复验

[程序](check_555.py) 用偶三角帽分别在 $v=d i$ 后先变换和在两次约分后变换。共 1,608 个非零位置，含 272 个两分母不互素的位置，另核 15,280 个积过小位置和 456 个其余零行列式位置。两种结果的最大绝对差小于 $2\cdot10^{-12}$。[TwoSimultaneousDenominatorCutoffs.lean](TwoSimultaneousDenominatorCutoffs.lean) 的 8 条局部定理核 (2)、(3) 中的整除、实尺度和零频费用。运行 `python -B -X utf8 collab/codex/check_555.py`。没有证明 (1) 的非零部分有幂节省。
