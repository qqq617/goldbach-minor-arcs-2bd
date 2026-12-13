# 右内列超过左素数时的两份投影

## 1. 放宽内列长度

在 [440 第 1 节](440-projecting-at-the-entire-right-modulus-before-dilation.md) 中仍取两枚或三枚不整除 $A$ 的左真素数作短积 $U=d_0s$，各枚指数至少 $\lambda>0$。右模数 $lt$ 与 $A$ 互素，内列 $t\asymp R$ 允许与某些左槽的素数有公因子。各权、区间、逐个充分大偶数 $A$ 和中心均不变。将 440 式 (1) 换成
$$
 \boxed{\quad .529\le q\le.5625,\qquad
     0<2\alpha<f<\lambda,\qquad 3\alpha<\lambda,\qquad
                     q+f+\alpha<2/3 .\quad}                         \tag{1}
$$
继续要求严格处有固定余量。则 440 式 (3) 仍能推出其式 (2)，即对任意固定 $J$ 有
$$
   \sum_{l,m,U,t}\lambda_{l,m}\alpha_U\beta_t D_{lt}(mU)
                       \ll_J A\log(2A)^{-J}.                         \tag{2}
$$
因此在 440 和 [470](470-the-refined-dilation-window-for-four-prime-cells.md) 的书面输入下，(1) 与 470 式 (1) 同时成立便可用 (2)。在 470 式 (3) 中只删去 $\rho-\lambda\le-m_0$，其中 $\rho=\log_A R$。以下给出改动，特别是完整周期不再直接等于 440 式 (7)。

## 2. 完整周期的内积

写 $B_j[\mathcal U]$ 为 440 第 2 节的向量 $B_j$，用 $\mathcal U$ 中的左标签并保留重数。若 $A_j[\mathcal U]$ 是模 $j$ 的单位类计数向量，则 $B_j$ 是其在导子 $>Z=A^{\alpha+\varepsilon_0}$ 的特征子空间上的正交投影。$\varepsilon_0>0$ 仍取充分小。所有左标签组成 $\mathcal U_0$。$j\mid j'$ 时有
$$
 \sum_{\substack{x\bmod j'\\(x,j')=1\\x\equiv y\bmod j}}
                   B_{j'}[\mathcal U_0] (x)
      =B_j[\{U\in\mathcal U_0:(U,j'/j)=1\}] (y),\qquad (y,j)=1.      \tag{3}
$$
事实上对任一模 $j$ 的特征取内积，左边是对它在模 $j'$ 上的诱导取内积。导子不变，删掉的恰是与新单位条件冲突的标签。由特征完备性得 (3)，无需 $j,j'/j$ 互素。

在 440 式 (6) 以前，原始模数及 $kt$ 的矫正、非主短导子、$a\nmid t$ 的重加权仍按该文第 2 节。确实唯一用到 (3) 的地方为 $j=lt,\ j'=alt$，每枚放大素数 $a$ 小于全部左素数。取 $t_1=\delta u,\ t_2=\delta v,\ (u,v)=1,\ j=k\delta,\ \mathcal L=j u v$。设
$$
    B=B_j[\mathcal U_0],\qquad
    E_w=B_j[\{U\in\mathcal U_0:(U,w)>1\}].
$$
本节用 $B_{\rm out}$ 表示 440 中外模数 $l$ 的尺度，以免同向量 $B$ 混淆。固定 $a,k,t_1,t_2$，单位类的拼接仍与 440 第 3 节相同。由 (3) 在 $j u$ 和 $j v$ 的提升各用一次，完整周期均值为
$$
      \frac1{\mathcal L}\langle B-E_u,B-E_v\rangle,\qquad
      |\langle B-E_u,B-E_v\rangle|
           \le 2\|B\|_2^2+\|E_u\|_2^2+\|E_v\|_2^2 .                 \tag{4}
$$
这也适用于 $t_1=t_2$ 及 $(aA,k)>1$。

第一项用 440 式 (8)。对于后两项，各 $w=u,v$ 固定时，实际被删的素因子都至少为 $A^{\lambda+o(1)}$。能整除 $w$ 的这类素数只有 $O_\lambda(1)$ 个。故被删标签至多 $\lesssim NA^{-\lambda}$，同一模 $j$ 单位类内至多 $\lesssim1+N/j$ 个，因为每个乘积至多有六种表示。投影收缩给出一致界
$$
                 \|E_w\|_2^2\lesssim N A^{-\lambda}(1+N/j).
$$
令 $P=A^\alpha,\ M_1=P M,\ B_1=P B_{\rm out},\ F=N/B_{\rm out}$。如 440，对 $\delta\asymp D$ 先定 $k,\delta$，合计 $1/\mathcal L$ 至多 $\lesssim1/(k\delta)$。再合并为 $j\asymp B_1D$，故 (4) 中两份删项相对 $\mathcal D_0=M N^2/B_{\rm out}$ 的贡献至多
$$
 \lesssim\frac{P M_1}{B_1D\mathcal D_0}
   (B_1D) N A^{-\lambda}(1+N/(B_1D))
       =A^{-\lambda}\left(\frac{P^2}{F}+\frac P D\right).
$$
由 (1) 有固定幂节省。这一步不要求对有额外删项的素数和重作 Siegel–Walfisz。

## 3. 非零频率的单位条件

双中心沿用 440 第 4 节。混合项中若第一份为真，$kt_1\mid aA-m'U$ 和 $(aA,t_1)=1$ 蕴含 $(U,t_1)=1$。在 $(m',t_2)=1$ 的容斥中，$t'\mid t_2$ 满足 $(t',kt_1 q_1)=1$，允许 $(t',U)>1$。仍有
$$
     (a A t_1,U t')=1,\qquad(q_1,U t')=1,\qquad (k,U t')=1 .
$$
其中 $q_1\le Z$，小于左槽。故 440 式 (9)–(10) 中的逆元、等差列步长及 Weil 界同前，见 [417 第 3 节](417-a-marked-prime-in-any-short-product.md)。式 (11) 的指数仍为 $1.5(q+f+\alpha+\varepsilon_0)-1+o(1)$。

真乘积中，大 $\delta$ 及相同左积的计数不变。对其余位置有 $U_1-U_2=k\delta g,\ U_1=c_0,\ U_2=d_0s$。两份自身单位条件下，$(U_1,U_2)=1$，因为共有素数只能整除 $g\ll F/P$。于是
$$
       (c_0 v,d_0 s u)=1
       \quad\Longleftrightarrow\quad
       (U_1,U_2)=(U_1,u)=(v,U_2)=(v,u)=1 .
$$
由差式向回还可推出 $(U_1 U_2,k\delta)=1$。这里没有 $(U_1,v)=1$ 或 $(U_2,u)=1$ 的要求。模 $c_0v$ 的逆元及 440 式 (12) 因而成立，$d_0$ 在模 $\delta g$ 下仍可逆。分离及 440 式 (13) 才将各分解按除数重数放宽。故得到相同的平方和目标和 (2)。

## 4. 局部核查

[程序](check_471.py) 对 1,440 个周期、252,693 个单位位置以分数复算 (3)–(4)。688 个周期中两份向量不同，556 个周期直接沿用原平方会算错。另核 1,518 个允许交叉重合的标签和 10,920 个 $(t',U)>1$ 的相位。[RestrictedProjection.lean](RestrictedProjection.lean) 检验实内积的逐项不等式、投影后的计数、合计尺度、严格节省与互素拆分。未形式化特征正交或谱估计。
