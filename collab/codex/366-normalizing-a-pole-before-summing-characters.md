# 先归一化一份留数再数特征

## 1. 要用的两个极点界

沿用 [365](365-additive-frequencies-with-a-character.md) 的记号。这里 $t$ 用于连续谱参数，加性展开的分母改记 $t_0\mid w$。本原连续谱必有 $C_2=d^2$。令 $\chi$ 为导子 $d$ 的本原特征，用
$$
 \lambda_{\chi,t}(n)=
       \sum_{ij=n}\chi(i)i^{it}\bar\chi(j)j^{-it},\qquad
 d_{\rm in}=(d,w^\infty),\qquad d_{\rm out}=d/d_{\rm in}.
$$
$w_{\chi,t}=|R_{\chi,t}(1)|^2$ 为此本原表示在本原层的谱权，不含 $dt$。要证明
$$
 \boxed{\begin{aligned}
   |\mathcal P_{\chi,t}|^2
       &\lesssim \frac{\zeta_0 w I}{R d_{\rm out}},\\
   w_{\chi,t}|\mathcal P_{\chi,t}|^2
       &\lesssim \frac{\zeta_0 w I}{R d_{\rm out} d^2},\\
 \#\{\chi\bmod d\ {\rm prim.}:\mathcal P_{\chi,t}\ne0\}
       &\le 2d_{\rm out}.
 \end{aligned}}                                                      \tag{1}
$$
归一化后的一行只需几乎处处成立。特别地，
$$
 \begin{aligned}
  \sum_\chi w_{\chi,t}|\mathcal P_{\chi,t}|^2
       &\lesssim \frac{\zeta_0 w I}{d^2 R},\\
  \sum_\chi w_{\chi,t}|\mathcal P_{1,\chi,t}\mathcal P_{2,\chi,t}|^2
       &\lesssim \frac{\zeta_{0,1}\zeta_{0,2}w_1 w_2 I_1 I_2}{d^2 R^2}.
 \end{aligned}                                                       \tag{2}
$$
第二行只给第一份归一化，第二份用 (1) 第一行即可。无须假设 $w_1,w_2$ 互素。

## 2. 谱权中的因子

按 [Young 第 3 节、命题 4.1](https://arxiv.org/pdf/1710.03624#page=4) 的约定，取 $s_0=1/2+it$ 和两个特征均为 $\bar\chi$ 的权零 Eisenstein 级数。其正指标去掉第一系数后正是上面的 $\lambda_{\chi,t}$。记
$$
                      \mathcal L_{\chi,t}=L(1+2it,\bar\chi^2).
$$
这里保留模 $d$ 的特征，主特征也不补回缺少的 Euler 因子。由该文式 (4.1) 前的完备化，乘子为
$$
   (d/\pi)^{s_0}\Gamma(s_0)\mathcal L_{\chi,t}/\tau(\bar\chi).
$$
$|\tau(\bar\chi)|=\sqrt d$ 且 $|\Gamma(1/2+it)|^2=\pi/\cosh(\pi t)$，故除以 $\sqrt{\cosh(\pi t)}$ 后，未作形式内积归一化的第一系数模长为常数倍的 $|\mathcal L_{\chi,t}|^{-1}$。用反向参数约定时整个式子取共轭。

为核对形式内积，按 [Young 第 8 节特别是命题 8.2](https://arxiv.org/pdf/1710.03624#page=21) 取各尖点入射项 $y^{s_0}$ 的系数平方和。在 $\Gamma_0(d^2)$，$u/d,\ u\bmod d$ 为单位，给出 $\varphi(d)$ 个不同的宽度 1 尖点。可直接取第一列为 $(u,d)^t$ 的整数行列式一矩阵。在定义中
$$
        \frac12\sum_{(c,b)=1}
          \frac{(d y)^{s_0}\bar\chi(c)\bar\chi(b)}
                         {|cdz+b|^{2s_0}}
$$
代入矩阵时，给 $y^{s_0}$ 的条件是 $cu+b=0$。本原对只有 $\pm(1,-u)$，合计系数模长是 $\sqrt d$。此计算先在绝对收敛半平面再延拓。同一分母的尖点互异也可由矩阵直接看出，若 $\left(\begin{smallmatrix}a&b\\ d^2 c&f\end{smallmatrix}\right)$ 将 $(u,d)^t$ 送到 $\pm(u',d)^t$，则 $f\equiv a\equiv\pm1\bmod d$，故 $u\equiv u'\bmod d$。从而范数平方至少 $d\varphi(d)$。结合新旧空间的正交分解（亦见 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3)）得到
$$
                  w_{\chi,t}\,|\mathcal L_{\chi,t}|^2
                          \lesssim 1/d^2 .                          \tag{3}
$$
我们将直接使用这个乘积。即使只关心几乎处处，分母和分子中两处 $L$ 的模与特征也须对应。

## 3. 加性分母与两种归一化

按 365 第 2 节固定 $\delta=(H,k_r)$，$\kappa_r=k_r/\delta$，展开 $\psi$。固定 $t_0\mid w$ 和一个频率，合成分母 $k=\kappa_r t_0$，分子 $x$ 为单位。对 Dirichlet 级数
$$
       \sum_{i,j\ge1}\frac{\chi(i)\bar\chi(j)\mathrm e_k(xij)}
                            {i^{z-it}j^{z+it}}
$$
在 $z=1+it$ 计算第一变量均值。按 [338 第 2 节](338-small-denominators-in-the-inverse-twist.md)，必须 $d\mid k$，且 $j=(k/d)j_0$。若 $(k/d,d)>1$ 则无贡献。相应的留数精确为
$$
    \frac{\tau(\chi)}d\bar\chi(x)\bar\chi(k/d)
                 (k/d)^{-1-2it}\mathcal L_{\chi,t}.                  \tag{4}
$$
另一点为 $\chi,t$ 同时换成 $\bar\chi,-t$，所含 $L$ 为共轭。沿实部 1 的原权 Mellin 变换模长 $\lesssim I$，在此处先不含 $\sqrt{w\zeta_0/(I R)}$。这是因 (1) 的对数变量二范数控制固定紧区间的一范数，此处的 (1) 指 365 式 (1)。在 $t$ 附近的一阶 Mellin 导数只多一份对数。

不乘谱权时，两点合计给 $\lesssim I\sqrt d/k$。对非主特征，将 $L$ 在 $\Re s=1$ 的和截至 $(2d(1+|t|))^3$ 后用周期和作分部，得固定对数幂。主特征则先减去 $\varphi(d)/(d(s-1))$，同法估计余项及导数。此时 $\chi$ 为实特征，两份主极点的系数在 $t=0$ 一致，故差商只用上述一阶导数。这里可把两项的原帽都固定为给定的同一个函数。若乘 $\sqrt{w_{\chi,t}}$，直接用 (3) 与 (4) 就得 $\lesssim I\sqrt d/(kd)$。这样无须对实部一的 $L$ 函数取一致下界。

对固定 $t_0$ 的加性展开系数用 $\sum_b |c_{t_0,b}|\le\sqrt{t_0}$。由 $d\mid k$ 及 $(\kappa_r,w)=1$ 有 $d_{\rm in}\mid t_0$、$d_{\rm out}\mid\kappa_r$。$\kappa_r$ 两两不同。故不计 $I$ 和可能的 $1/d$，全部频率的总费用至多
$$
   \frac{\sqrt d}{\sqrt{t_0}}
                \sum_{d_{\rm out}\mid\kappa_r}\frac1{\kappa_r}
             \lesssim\frac{\sqrt d}{\sqrt{t_0}\,d_{\rm out}}
             \le \frac1{\sqrt{d_{\rm out}}}.
$$
合计 $t_0,\delta$ 只有除数个选择。恢复 $\sqrt{w\zeta_0/(I R)}$，即为 (1) 前两行。

## 4. 非零留数允许的特征

为了计数，回到展开 $\psi$ 以前。取 $z=1+it$，对每个 $r,j$，平均
$$
         \chi(i)\psi(i)\mathrm e_{\kappa_r}(x' i j)
$$
于 $i\bmod [d,w,\kappa_r]$。这里 $x'$ 是约去 $H$ 后的分子，$\psi(j)$ 在外。因为 $(\kappa_r,w)=1$，在所有 $p\mid w$ 的局部因子上必须有 $\chi_p\psi_p$ 在单位群上平凡。于是 $\chi$ 在 $d_{\rm in}$ 上的部分若存在只能有一种选择，本原导子也随之确定。其余部分至多有 $\varphi(d_{\rm out})$ 种。另一极点把 $\chi$ 换成 $\bar\chi$，再给至多同样的种数。这证明最后一行。

上述平均与第 3 节所算留数相同，因为加性展开前后在绝对收敛半平面逐项相等，延拓可由有限 Hurwitz zeta 之和给出。同时在两点上都不满足条件时，均值恒为零，取 $t=0$ 极限也没有额外项。这里计数的对象是原本原连续谱中的来源特征，不能将 365 第 2 节的辅助扭转特征也按此计数。
