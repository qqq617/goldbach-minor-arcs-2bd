# 二维 Poisson 换长时扣掉全部指定的整数斜率

## 1. 逆元相位引出的两坐标

回到 [474 式 (4)](474-the-boundary-of-the-residue-window-at-the-second-box.md) 的第二盒。在 [473 第 2 节](473-the-signed-transform-in-one-residue-class.md) 的正平方中，令 $x$ 为 $Ag\bar y$ 模 $c$ 的任意整数代表。对 $s\nmid c$ 有互反
$$
       \mathrm e_c(hx\bar s)=
                \mathrm e_s(-hx\bar c)\,
                \mathrm e\!\left(\frac{h x}{cs}\right),\quad
       \mathrm e(t)=\exp(2\pi it).
$$
这里 $s$ 是素数，$\mathrm e_q(t)=\mathrm e(t/q)$。当 $|h|\ll H,\ s\asymp S$ 时，可让 $x$ 在长约 $c S/H$ 的区间内变化，第二因子仍是有界参数的光滑相位。注意每份代表都必须使用相应的第二因子。

第一因子可视为 $(c,x)$ 模 $s$ 的函数。只要 $0<|h|<s$，在 $s\nmid c$ 时只读 $x/c\bmod s$，且对全部斜率之和为零。下面给出其乘积的换长式，包括删去 $x=jc$ 时的误差。这里只用 Poisson 求和及有限 Fourier 正交。

## 2. 正交直线

设 $m>1$ 平方自由。对每个素数 $s\mid m$ 任取 $b_s:\mathbb F_s\to\mathbb C$，$\sum_{u\bmod s} b_s(u)=0$，并记
$$
 L_s(c,x)=
 \begin{cases}
 b_s(x\bar c)&s\nmid c,\\
 0&s\mid c,
 \end{cases}
 \qquad F(c,x)=\prod_{s\mid m}L_s(c,x)
$$
（本文中 $s$ 的积只过素数）。则对所有整数 $u,v$ 有
$$
 \boxed{\displaystyle
 \sum_{c,x\bmod m} F(c,x)\,\mathrm e_m(u c+v x)
                         =m F(v,-u).}                              \tag{1}
$$
当 $m=s$ 时，左侧为
$\sum_z b_s(z)(s\mathbf1_{u+v z=0\bmod s}-1)$。$s\mid v$ 时无论 $s$ 是否整除 $u$，结果都为零。否则只有 $z=-u/v$ 被留下。一般 $m$ 按中国剩余定理分解，两个频率在 $s$ 处分量同时乘 $\overline{m/s}\bmod s$，不改变比值和零条件，故得 (1)。这包括频率原点，以及有一个分量在某个素数上退化的情形。

对 Schwartz 函数 $W$ 定义
$$
 \widehat W(a,b)=\iint W(u,v)\mathrm e(-au-bv)du\,dv,\qquad
 W^\perp(u,v)=\widehat W(-v,u).
$$
取 $C,Z>0,\ C'=m/(CZ)$。写
$$
 \mathcal P_C(W)=\sum_{c,x\in\mathbb Z} W(c/C,x/(CZ))F(c,x).
$$
在两个坐标分别分模 $m$ 的类作 Poisson，再用 (1)，得到
$$
           \boxed{\displaystyle
                  \mathcal P_C(W)=\frac C{C'}\mathcal P_{C'}(W^\perp).} \tag{2}
$$
确实 Fourier 侧的坐标是 $u C/m,v C Z/m$，换成 $c'=v,\ x'=-u$ 即得。$C/C'=C^2 Z/m$，新矩形两边分别是 $m/(CZ)$ 和 $m/C$，纵横比不变。再次变换时 $(W^\perp)^\perp=W$。也有 $F(-c,-x)=F(c,x)$。

## 3. 先比较整条直线，再估计离散误差

取任意有限集合 $\mathcal J$，元素为本原整数向量 $(k,j)$，互不同向且不取相反方向。以 $\mathcal P_C^\circ$ 表示删去所有 $(c,x)=n(k,j),\ n\in\mathbb Z$ 的和。对任一方向（包括垂直方向），有
$$
          \int_{\mathbb R}W(kt,jt/Z)dt
                  =\int_{\mathbb R}W^\perp(kt,jt/Z)dt .             \tag{3}
$$
将 $(k,j/Z)$ 除以其长度选作第一单位向量，正转直角取第二单位向量。在这组坐标中，右边是 $\widehat W$ 沿第二轴的积分除以该长度。沿第二坐标用一维 Fourier 反演得到 $W$ 沿第一轴的积分除以同一长度，正是左边。

沿每条直线，$F(nk,nj)=F(k,j)\mathbf1_{(n,m)=1}$，包括 $n=0$。Möbius 容斥和等距和与积分之差给
$$
 \sum_n W(nk/C,nj/(CZ))F(nk,nj)
 =F(k,j)\left(\frac{\varphi(m)}m C
                 \int W(kt,jt/Z)dt+O_W(\tau(m))\right).
$$
每个除数所付的误差至多是线上函数的总变差。将参数换成有向弧长后，它由 $\int_{\mathbb R}\sup_{\|\xi\|=|u|}\|\nabla W(\xi)\|du$ 统一控制。对 $W^\perp$ 同理。各线只在原点相交，原点权是零。把这些式子从 (2) 中扣掉，由 (3) 主积分全部相消，得到
$$
 \boxed{\displaystyle
 \left|\frac{\mathcal P_C^\circ(W)}{C^2 Z}
   -\frac{m}{C^2 Z}\frac{\mathcal P_{C'}^\circ(W^\perp)}{(C')^2 Z}\right|
 \ll_W \tau(m)\left(\frac1{C^2 Z}+\frac1m\right)
                     \sum_{(k,j)\in\mathcal J}|F(k,j)|.}            \tag{4}
$$
隐常数只用有限个 Schwartz 半范数。特别可取 $k=1,\ |j|\le Z A^\epsilon$，不需把任何一边的 $x=jc$ 当成一般方向。例取 $b_s(v)=\sum_{0<|h|\le H}\psi(h/H)\mathrm e_s(-hv)$，在 $v=0$ 的值可与 $H$ 同阶。若不先扣线，放大到全部剩余类会多出 $x=0\bmod c$ 的高次项。

还有一个常用的限制。若同一 $s$ 在乘积中出现多次，须将 $b_s$ 的乘积拆为其斜率均值及零均值部分，只有后者适用 (1)。下文在第四矩中会先把重合项合到一个正界，不将这样的 $s$ 作为多个独立坐标。

## 4. 复验

[程序](check_514.py) 用整数根系数核 1,023 个局部频率，用复数值核 1,891 个复合模频率。另对平移高斯核查 12 组 (2) 和 132 条 (3)，(2) 数值残差小于 $4\cdot10^{-13}$。这些数值只用于检查转向和换长。[ProjectivePoissonAndLines.lean](ProjectivePoissonAndLines.lean) 有 8 条局部定理，核有限零均值、方向、尺度与主项抵消。运行 `python -B -X utf8 collab/codex/check_514.py`。没有形式化 Poisson 求和或连续的 (3)。
