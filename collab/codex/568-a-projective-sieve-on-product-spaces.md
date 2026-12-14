# 两枚素数上的任意联合函数

## 1. 射影大筛

用 [567 第 1 节](567-primitive-directions-at-prime-level.md) 的 $\mathcal U,B,P_M,\mathcal L_q,J_q,E_q$，特别是 $\det B=1$。$S\ge2$，模数 $q=st$ 过 $S\le s<t\le2S$ 的素数对的任意子集。每个 $f_q$ 在 $\mathcal L_s\times\mathcal L_t$ 上为任意复函数，只要求每行、每列的和均为零。则对每个 $M>0$，
$$
 \boxed{\displaystyle
   \sum_{u\in\mathcal U}P_M(u)\left|\sum_q f_q(u)\right|^2
                   \ll (M^2+S^4)\sum_q E_q(f_q).}                    \tag{1}
$$
隐常数绝对。每一对素数可用不同的函数，秩不受限制。把有限斜率上的逐坐标零均值函数在任一斜率为无穷远时补零即可使用 (1)，此时 $E_q$ 是有限斜率平方均值的 $q/J_q$ 倍。

## 2. 共用一枚素数

先证
$$
   \sum_s\sum_{\mathcal U}P_M
          \left|\sum_{q:s\mid q} f_q\right|^2
                     \ll (M^2+S^3)\sum_q E_q(f_q) .                  \tag{2}
$$
这里 $s$ 可为 $q$ 中的任意一个因子。固定 $s$ 和一条直线 $\lambda\in\mathcal L_s$。模 $s$ 落在这条直线上的整数向量形成指数 $s$ 的格，基矩阵可取
$$
 L_\lambda=\begin{pmatrix}1&0\\z&s\end{pmatrix}
        \quad(\lambda=[1:z]),\qquad
 L_\infty=\begin{pmatrix}0&s\\-1&0\end{pmatrix}.
$$
每个本原 $u$ 且 $[u]_s=\lambda$ 唯一写为 $u=L_\lambda v$，$v$ 也本原，因为同时整除 $v$ 两坐标的数也整除 $u$ 两坐标。反向包含可能失败。在正权乘平方上把 $v$ 扩为全部本原方向即可，此时把第一个坐标冻结为 $\lambda$，包括新增向量在模 $s$ 下为零的情况。

对 $q=st$，在 $t$ 坐标上以 $L_\lambda$ 诱导的置换拉回 $f_q(\lambda,\cdot)$，若 $t<s$ 则先交换记号。所得函数 $g_t$ 的和仍为零。设 $B'=B L_\lambda/\sqrt s$，则 $\det B'=1$，$P_M(L_\lambda v)=P(|B'v|/(M/\sqrt s))$。用 [567 第 4 节](567-primitive-directions-at-prime-level.md)，固定 $(s,\lambda)$ 的贡献至多
$$
               \ll (M^2/s+S^2)\sum_t E_t(g_t).
$$
对 $\lambda$ 求和时 $\sum_\lambda E_t(g_t)=(s+1)E_{st}(f_{st})$。由 $(s+1)(M^2/s+S^2)\ll M^2+S^3$，且每个 $q$ 恰好出现两次，得到 (2)。全程只对单枚素数使用过大筛，没有对矩阵施行秩分解。

## 3. 互素部分及结论

在 567 式 (5) 取 $Q=S^2,K=4,H=1$。共因子项逐点等于
$$
  \mathcal C(f,g)=\sum_s
       \left(\sum_{q:s\mid q}f_q\right)\overline{\left(\sum_{h:s\mid h}g_h\right)}
                          -\sum_q f_q\overline{g_q}.
$$
同一模数在第一项出现两次，其余非互素对恰好一次。因此用 (2)、567 式 (2) 及 Cauchy 即得第一条。对互素 $q,h$，$qh$ 只有 15 个大于 1 的除数，且每个至少为 $S$。于是第二条中的总和以常数为代价至多为
$$
         \sum_{\mathcal U} P_{M/S}
                          \left(\sum_q |f_q|\right)\left(\sum_h|g_h|\right).
$$
模数数目 $\ll S^2$ 且 $J_q\ll q$。对每一边用 Cauchy 和 567 式 (2)，在两组总能量均不超过 1 时，得到
$$
                  \ll S^2\big((M/S)^2+S^2\big)=M^2+S^4 .
$$
567 第 3 节给出 (1)。

## 4. 对偶、椭圆与有限斜率频率

取 $\alpha_u$ 支持于 $|Bu|\le M$，记 $N_q(\lambda)=\sum_{[u]_q=\lambda}\alpha_u$。令 $\Pi_q$ 在两个坐标各减一次均值，等于原表减行均值减列均值加总均值。则
$$
      \boxed{\displaystyle
         \sum_q J_q\sum_{\lambda\in\mathcal L_q}
                   |(\Pi_q N_q)(\lambda)|^2
               \ll (M^2+S^4)\sum_{u\in\mathcal U}|\alpha_u|^2.}       \tag{3}
$$
因 $P$ 在 $[0,1]$ 有正下界，(1) 可以限制到该椭圆并删去权。对其和式与 $\alpha$ 作内积，代入 $f_q=J_q\Pi_q N_q$，由正交投影，内积和总能量都是 (3) 左端。用 Cauchy 后约去公共因子即可。

取 $B={\rm diag}(\sqrt V,1/\sqrt V)$，$M=C\sqrt V$，$C,V>0$。对每个 $s<t$ 任给复数 $b_{st}(j,k)$，其中 $j\in\mathbb F_s^\times,k\in\mathbb F_t^\times$。在有限斜率上作加性展开，无穷远处延拓为零。由 (1) 和 Parseval，
$$
 \sum_{\substack{1\le c\le C,\ |x|\le CV\\(c,x)=1}}
 \left|\sum_{\substack{s<t\\ (c,st)=1}}\sum_{j,k}
       b_{st}(j,k)\,\mathrm e_s(jx\bar c)\,\mathrm e_t(kx\bar c)\right|^2
                  \ll (C^2 V+S^4)\sum_{s<t}\sum_{j,k}|b_{st}(j,k)|^2 . \tag{4}
$$
矩形在半径 $\sqrt2 M$ 内。因 $q/J_q\le1$，有限频率平方和已够。这里无帽长、光滑性或 $C$ 范围限制。用有序对时将两个方向合并，至多增加常数 2。对 [534](534-the-unique-short-direction-in-the-first-box.md) 的样本，(4) 允许把依赖 $(s,t,j,k)$ 的选择直接放进系数，但仍须解决只在特殊余类上取值的代价。

## 5. 复验

[程序](check_568.py) 取 6 张非秩一的逐坐标零均值表，整数运算核对 90 个直线置换、855 个方向的子格提升和共因子等式，以及 6 个投影配对。[AProjectiveSieveOnProductSpaces.lean](AProjectiveSieveOnProductSpaces.lean) 有 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_568.py`。大筛和对偶的解析证明尚待独立复核。
