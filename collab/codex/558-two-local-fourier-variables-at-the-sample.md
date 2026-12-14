# 在实际样本的两个坐标上同时作 Fourier 投影

## 1. 放回差商的整除条件

取 [557 第 1 节](557-a-second-moment-on-products-of-frequencies.md) 的 $r=u r_0$，其中 $u\asymp N,r_0\asymp S$ 是不整除 $A$ 的两枚素数。$u<r_0$，分解唯一。仍取 $F A^{-.002}<G\ll F$，但这次不把差商放宽至所有整数。用 $p$ 表示左边第二份因子，用 $b$ 表示差商。令 $M=A^{.28}$。取正半轴内非负紧支光滑帽 $w,v$，在所需固定倍区间上不小于 1。取实轴非负紧支光滑帽 $\rho$，在零附近恒为 1，$\rho\le1$。另取 $\xi$ 为正半轴内紧支光滑帽，$0\le\xi\le1$，在 $w$ 的支集上恒为 1。写
$$
 \begin{aligned}
  D_u(p,b)&=w(p/N)v(b/G)\mathbf1_{b\mid u-p},\\
  E_r(p,b)&=\xi(p/N)\rho(b/M)\,
                          |T(r,A b\bar p)|^2
      \quad\text{若 }b\ne0,\ (p,r)=(p,b)=1 .
 \end{aligned}
$$
其余处 $E_r=0$，$D_u$ 在 $b\le0$ 取零。两列都用整数 $p$，不要求素数。也可在 $E_r$ 中只取原素数表或另作大值截断。原样本上 $p=d,\ b=g$，$g\mid u-d$，$g$ 小于所有指定的素数，故 $D_u E_r$ 支付原平方。仅用第一轮位置数和 Cauchy，
$$
 \boxed{\displaystyle
    \left(\frac{\mathcal R_G}{N^2 S^2}\right)^2
       \lesssim \frac{G/F}{N^2 S^3}
                    \sum_r\sum_{p,b}D_u(p,b)E_r(p,b).}              \tag{1}
$$
若用截断则按 557 第 1 节另付原位置的小值。

对整数平面上的有限列写
$\widehat D(\alpha,\beta)=\sum_{p,b}D(p,b)e(-p\alpha-b\beta)$，
两变量均在 $\mathbb T=\mathbb R/\mathbb Z$ 上，测度归一。则
$$
   \int_{\mathbb T^2}|\widehat D_u|^2\ll N,\qquad
   \sum_r\int_{\mathbb T^2}|\widehat E_r|^2
                                       \lesssim C^2(S H)^2 .        \tag{2}
$$
首式由 $O(G)$ 个 $b$ 和每个 $O(N/G)$ 个 $p$。次式用 $M<\min(N,S)$ 有固定余量。$0<|b|\ll M$ 给 $(b,r)=1$。若 $b_1\bar p_1\equiv b_2\bar p_2\bmod r$，交叉相乘之差 $O(MN)<r$，故两既约分数相同。由 Parseval 和 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md) 得 (2)。这一步保留二次均值中的原样本精度
$$
     \frac{\sqrt{C N}\ C S H}{N^2 S^3}=\frac{H}{\sqrt S}.
$$

## 2. 一个变量在小区间内，另一个变量避开小分母

取 $\delta=.0001$，$C_v$ 为 $v$ 支集上端的固定上界。下列集合 $\Omega$ 对全部 $r$ 通用
$$
 \boxed{\begin{aligned}
    &\left\|\alpha-\frac a m\right\|\le A^\delta/N,\quad
      (a,m)=1,\quad G A^{-.006}<m\le C_v G,\\
    &\|j\beta\|>2 A^{-.14}\quad(1\le j\le A^{.13}).
 \end{aligned}}                                                     \tag{3}
$$
$\|\ \|$ 是到最近整数的距离。首行只需存在一个既约分数，分子按模 $m$ 计。要证
$$
            \int_{\mathbb T^2\setminus\Omega}|\widehat D_u|^2
                               \lesssim N A^{-.006}.                \tag{4}
$$
在 $p\equiv u\bmod b$ 上 Poisson，按 $a/m$ 约分，得到
$$
 \widehat D_u=N\sum_{1\le m\le C_vG}\sum_{a\bmod m}^*
             e(-a u/m) K_N(\alpha-a/m)
              \sum_{\substack{b>0\\m\mid b}}\frac{v(b/G)}b e(-b\beta),
 \qquad K_N(t)=\sum_{k\in\mathbb Z}\widehat w(N(t-k)).
$$
这里 $\widehat w$ 为负号的实 Fourier 变换。由快速衰减，各个 $K_N$ 可截至 (3) 所给半径，误差合计到任意负幂。包含所有小 $m$ 时这些区间仍两两不交，因为 $G^2 A^\delta=o(N)$。每个 $K_N$ 的平方积分 $\ll1/N$。

最内和的平方在 $\beta$ 上积分，得 $\ll 1/(G m)$，因为有 $O(G/m)$ 个 $b$。按分子合计，一整个分母在两变量上花费 $\ll N/G$。小 $m\le G A^{-.006}$ 合计已够。第二行的坏集测度 $\ll A^{-.01}$，直接用最内和的上界 $O(1/m)$，合计为
$$
                      \ll N A^{-.01}\sum_{m\le C_vG}1/m .
$$
两项相加证明 (4)。后一估计还允许每个分数的坏集不同，只需单个坏集的测度上界。

## 3. 尚需的集中度上界

由 (1)、(2)、(4) 及 Cauchy，可以将 (1) 右边的内积换为
$$
       \operatorname{Re}\sum_r\int_\Omega
                  \widehat D_u\,\overline{\widehat E_r} .
$$
归一化后的误差 $\lesssim (G/F)(H/\sqrt S) A^{-.003}\lesssim A^{-.0003575}$。因此一个充分条件为
$$
        \boxed{\displaystyle
          \sum_r\int_\Omega |\widehat E_r|^2
                      \lesssim C^2(S H)^2 A^{-.0054}.}             \tag{5}
$$
确实 $2h-\sigma\le.005285$，用 (2) 首式后仍有固定幂余量。中心 $G=F$ 时 $m$ 的指数在 $.0215$ 到 $.0275$ 之间，$\alpha$ 区间并的测度至多 $\lesssim A^{-.235+\delta}$。这里尚未证明 $\widehat E_r$ 的质量按该测度分布，(5) 只需其中较小的节省。

还有一种写法可直接使用 557 的 $B_r$。仅在 $E_r$ 中把 $p$ 限为原素数，$p\nmid r$，于是 $(p,b)=1$ 自动。定义 557 的 $W(r,x)$ 在非单位上为零，$E_r$ 中用同一 $W(r,b\bar p)$ 代平方。按 $B_r(j)$ 的正号约定，Fourier 反演给
$$
   \widehat E_r(\alpha,\beta)
      =M\sum_p\xi(p/N)e(-p\alpha)
        \sum_{j\in\mathbb Z}B_r(p j)\,
                              \widehat\rho(M(\beta+j/r)).
$$
实际上先对 $W(r,b\bar p)$ 用逆变换，把频率写成 $p j\bmod r$，再对 $b$ 作 Poisson。$b=0$ 的值为零。级数可取 $|\beta+j/r|\le A^\delta/M$，误差合计任意负幂。在 (3) 上 $\|d j/r\|>A^{-.14}$ 对 $1\le d\le A^{.13}$ 成立，因为 $.13+\delta-.28<-.14$。这次的 $j$ 取 $\beta$ 附近的短窗，不能把 [557 式 (4)](557-a-second-moment-on-products-of-frequencies.md) 的长频率下限直接加到这里。

## 4. 复验

[脚本](check_558.py) 核 864 个单射位置、4,674 对离散 Fourier 变量及端点。离散计算比较同余投影和按分母约分的表达，另核 Parseval 和交叉内积。[TwoLocalFourierVariablesAtTheSample.lean](TwoLocalFourierVariablesAtTheSample.lean) 验证 8 个局部命题。运行 `python -B -X utf8 collab/codex/check_558.py`。554–558 合计 41 个局部命题。上述 Fourier 估计为书面推导，(5) 仍为待证条件。
