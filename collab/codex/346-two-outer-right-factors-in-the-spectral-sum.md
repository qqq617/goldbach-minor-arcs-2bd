# 两个外部右因子在谱层中的作用

## 1. 一份进入模数，一份用于平均

取 $A\ge2$，$s,t\asymp S$ 为不同素数，$v\asymp R,\ g\asymp G$ 为正整数。$u\asymp R$ 在任意子集取值。要求
$$
     (A,uvst)=1,\qquad (u st,v)=1,\qquad (g,stv)=1 .
$$
允许 $u$ 与 $st$ 有公因子。用正整数 $G$ 或实尺度 $G\ge1$ 均可。设 $H\ge1$、$H\ll S A^{-\epsilon_0}$，记
$$
 \begin{gathered}
  J_*=G S R,\quad K_*=H S,\quad Q=S^2R^2,\quad \theta=7/64,\\
  1/2\le J\lesssim J_*,\qquad 1/2\le K\ll K_*,\qquad
  \sqrt A\lesssim Q,\qquad (HS)^{2\theta}\lesssim H,\qquad
   \max\{J_*,K_*\}\lesssim Q.
 \end{gathered}                                                       \tag{1}
$$
各固定倍数及光滑性按 [345](345-a-periodic-column-and-an-arbitrary-column.md)。$j$ 列有 $a_j=F(j/J)\mathrm e_g(\lambda j)$，$\lambda$ 是任意整数。另一列为
$$
       b_k=W(k/K)\sum_{\substack{h_1,h_2\ne0\\h_1t-h_2s=\pm k}}
                      \psi_1(h_1/H)\psi_2(h_2/H),\qquad k>0 .
$$
取一符号，$F,W$ 支于固定正紧区间，$\psi_i$ 支于实紧区间。令
$$
  \mathcal K_u=\sum_{j,k>0}a_j b_k
      \sum_{\substack{v\mid c\\(c,u st)=1}}
       \frac{S(A k\overline{u st},\pm j;c)}{\sqrt{u st}\,c}
       \Phi\left(\frac{4\pi\sqrt{A k j}}{\sqrt{u st}\,c}\right) .
$$
$S(a,b;c)=\sum_{z\bmod c}^*\mathrm e_c(a\bar z+bz)$。设 $\Phi$ 支于 $Z\lesssim1$ 的尺度，归一化导数的费用 $\lesssim1$，$Z$ 和倒数至多为固定幂。$F,\psi_i,W,\lambda$ 对 $u$ 共用，$\Phi$ 可随 $u$ 变。按需要可在光滑帽上先作共用 Fourier 分离。

**估计。** 在所引书面输入下，令
$$
 \begin{gathered}
    \Delta=H^{-1}+K/K_* ,\\
    \mathcal L^2=1+\frac{GH}{R^2}
                    +\frac{G^2H^2}{R^3}
                    +\frac{G(H^2+S)}{SR}.
 \end{gathered}
$$
则
$$
 \boxed{\displaystyle
       \sum_{u\asymp R}|\mathcal K_u|
       \lesssim R\,\sqrt J\,H\sqrt\Delta\ \mathcal L
                     (1+Z^{-2\theta}) .}                             \tag{2}
$$
求和只取符合条件的子集。逐位置用 [295 式 (3)](295-two-cusp-product.md)，对应的长度代价在平方中可达到 $GH/R$。在 $H\le R,\ G^2H^2\le R^3,\ G(H^2+S)\lesssim SR$ 时，(2) 没有这一损失。

## 2. 两个范数

有
$$
 \begin{split}
  B^2=\sum_k|b_k|^2&\lesssim H^2\Delta,\\
  B_1^2=\sup_{d\ge1}d\left(\sum_{d\mid k}|b_k|\right)^2
                    &\lesssim H^2\Delta(H^2+S).
 \end{split}                                                         \tag{3}
$$
固定 $k$，解对沿 $(s,t)$ 变化，所以至多一对。固定 $h_1$ 后至多 $O(1+K/S)$ 个 $h_2$。且 $(k,st)=1$，因两个频率都非零且短于两素数。当 $(d,st)=1$ 时补上 $d\mid k$，$h_2$ 限于一个模 $d$ 的类，故倍数上的绝对和
$$
        \lesssim\min\{K/d,H(1+K/(dS))\}.
$$
$d\le K/S$ 时乘 $\sqrt d$ 后至多 $\lesssim HK/S$，其平方 $\lesssim H^4\Delta$。$d>K/S$ 时用 $\min\{K/d,H\}$，相应平方 $\lesssim H K\lesssim H^2 S\Delta$。这给出 (3)。对于子列 $b_{m k}$，第二个平方界还可再除以 $m$，因为每个倍数类的步长乘上了 $m$。这里的 $B_1$ 专门用于 345 的连续谱留数。

## 3. 固定指标与 Selberg 降模

先在几何和用 Selberg 恒等式，随后在降模后的每层分别处理三种谱。Maaß 尖点谱用 345，连续谱和全纯谱直接估计两列。

依 295 第 1 节，设
$$
      d\mid(Ak,j,c),\quad d_A=(d,A),\quad d_0=d/d_A,\qquad
      z\mid(A/d_A,(j/d)(k/d_0),c/d).
$$
有 $d_0\mid k$。Selberg 恒等式及其反演给出新指标与层
$$
 \begin{gathered}
 c'=c/(dz),\quad a=A/(d_A z),\quad n=(j/d)(k/d_0)/z,\quad
 S(a\overline{u st},\pm n;c'),\\
 \kappa=(v,dz)=(v,d_0),\quad v'=v/\kappa,\quad
 v'\mid c',\qquad (dz,u st)=(c',u st)=1,\qquad
 q'=u st v'\asymp Q/\kappa .
 \end{gathered}                                                       \tag{4}
$$
分母成为 $\sqrt{u st}\,c'$，符号权为 $\mu(z)$。$A k j=(dz)^2 a n$，所以 Bessel 函数不变。把 $z_j=(z,j/d),\ z_k=z/z_j$，则 $z_k\mid k/d_0$。用 $h\mid z_k$ 容斥 $(j/(d z_j),z_k)=1$。此时
$$
      j=d z_j h\, i,\qquad k=d_0 z_k\,m,\qquad n=h i m .              \tag{5}
$$
因此第二个指标含 $h$。第 4 节在调用 345 前把它并入任意系数列。

## 4. 降模后的 Maaß 尖点谱

令
$$
    q_0=s t v',\quad X=J/(d z_j h),\qquad Y=K h/(d_0 z_k),\qquad
    b'_{h m}=b_{d_0 z_k m},
$$
在其他指标上补零。注意 $Y\le K/d_0$，$X\le J/d_0$，故二者均 $\lesssim q_0 R$。由 (5)，第二指标的系数正是 345 的 $c_n$ 乘 $\sqrt X$，相位分子为 $\lambda d z_j h$。第二列的两个范数为 $B',B'_1$。若 $D\mid hm$，则 $D/(D,h)\mid m$，所以
$$
  (B')^2=\sum_m|b_{d_0 z_k m}|^2,\qquad
        (B'_1)^2\le \frac h{d_0z_k} B_1^2\le B_1^2/d_0 .            \tag{6}
$$
此处的 $(dz,u st)=1$ 只限制 $u$ 的集合，没有进入 $b'$。

用 [Pascadi 引理 B、命题 E 及引理 G、H](https://arxiv.org/html/2404.04239#S3) 作两尖点谱展开。几何模数 $\sqrt{u st}\,c'$；第二尖点处可用正合因子 $u st$ 的酉算子，取 Cauchy 后在完整谱空间撤去。按 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 在任意小固定幂处截断，变换统一费 $\lesssim 1+Z^{-2\theta}$，下文先省去。第一个指标 $a$ 在无穷远处，因 $(a,q')=1$，其平方费用逐层 $\lesssim 1+\kappa\sqrt A/Q\lesssim\kappa$。

再在 $u$ 上 Cauchy，用 345 式 (1)，因 $(q_0,g)=1$，有
$$
  \begin{aligned}
  \frac{XY}{q_0 R}&\lesssim GH/R,&
  \frac{g^2 Y^2}{q_0R^2}&\lesssim G^2 H^2/R^3,&
  \frac X{q_0R}&\lesssim G/(SR).
  \end{aligned}
$$
这里每式右端仅由 $\kappa\le d_0$ 及 (1) 给出。于是每组 $d_A,d_0,z,z_j,h$ 的总费用
$$
       \lesssim R\sqrt{\kappa X}
       \left[
         B'\sqrt{1+GH/R^2+G^2H^2/R^3}
                   +B'_1\sqrt{G/(S R)}
       \right].                                                     \tag{7}
$$
对于固定 $d_A,z,z_j,h,\kappa$，在 $\kappa\mid d_0$ 上以 $X\le J/d_0$ 合计。由 (6) 及除数界
$$
       \sum_{\kappa\mid d_0}\sqrt{\kappa/d_0}\, B'\lesssim B,\qquad
       \sum_{\kappa\mid d_0}\sqrt{\kappa/d_0}\, B'_1\lesssim B_1 .
$$
只合计非空支撑。第一式按 $d_0$ 用 Cauchy 及 $\sum_{\kappa\mid d_0}1/d_0\lesssim1/\kappa$，第二式直接用调和和。其余选择为 $A,v$ 的除数标签。将 (3) 代入 (7) 即得 (2) 中这类谱的界。

## 5. 降模后的全纯与连续谱

这里也要在 (4) 的模数上估计。固定 $u$，记本原层 $C\mid q',\ D_0=q'/C$。在第一指标处 $(a,q')=1$，本原表示 $\pi$ 的系数满足 $|\lambda_\pi(a)|\lesssim1$。这是全纯的 Deligne 界及连续谱本原特征卷积界。按 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)，在这一来源的提升空间作 Cauchy，第一指标只剩无缩放，第二指标上的酉变换不离开该空间。因此取 $D\mid D_0$，所得费用至多
$$
    \lesssim \frac{\sqrt D}{D_0}\sum_{\pi\,{\rm prim.}\ C}
       w_\pi\left|\sum_{D\mid n} c'_n\lambda_\pi(n/D)\right|,\qquad
       c'_n=\sum_{i j'=n}a_{d z_j h\, i}\, b'_{j'} .
$$
这里 $c'_n$ 包含 $\sqrt X$。谱高仍限于任意小固定幂。用 285 式 (7)–(9) 展开为 $b_1 b_2=D k_1 k_2^2,\ k_1\mid(b_1,b_2)$ 和共同除数 $a_1$ 的两列，本原系数的附加费用至多 $k_1^\theta$。分别在这两列用大筛。对 $i=1,2$，两列长度 $L_i$ 为 $X/(b_1a_1),Y/(b_2a_1)$，由 $X,Y\lesssim q'$，有
$$
    \frac{\sqrt D\,k_1^\theta}{D_0}
        (1+L_1/C)^{1/2}(1+L_2/C)^{1/2}
       \lesssim \left(\frac{D k_1^{2\theta}}{b_1 b_2}\right)^{1/2}
       \le 1 .
$$
所余两列二范数之积在 $a_1$ 上用 Cauchy，按每个原始指标的除数计，至多 $\lesssim\sqrt X B'$。逐层所得界甚至未用 (7) 的 $\sqrt\kappa$。照第 4 节合计即得 (2)。

以上谱论为书面推导。特别要保留 (5) 的 $h$ 倍指标以及 (6) 中 $h$ 的影响；先用普通谱大筛合并两列再处理 $u$ 将得不到 (7)。
