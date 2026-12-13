# 零行列式上先求较长的因子

## 1. 逐模数的界

取 [450 式 (1)](450-completion-on-a-hyperbola-with-a-sparse-determinant.md) 的 $C_1,C_2$ 和 $p,v,R,X=vR$，$\kappa\ne0$，$T\ge1$，$c$ 为任意正整数。所有尺度和导数的约定同该文。设 $i,k\asymp T$，$|u|,|w|\lesssim T$，$W$ 为相应归一化光滑权。定义
$$
 \mathcal Z_c=\frac1{T^2R}\sum_{\alpha\bmod c}^*
  \sum_{\substack{uw=ik\\ u\equiv\alpha i,\ k\equiv\alpha w\bmod c}}
 W(i/T,k/T,u/T,w/T)\, C_1(i)\overline{C_2(k)} .
$$
逐个模数有
$$
 \boxed{\displaystyle
              |\mathcal Z_c|\lesssim
             \frac1R+\frac X{\sqrt T}+\frac{|\kappa|}{p}.}           \tag{1}
$$
不要求 $(c,p)=1$。应用中 $|\kappa|T\lesssim pX$，最后一项可由第二项吸收。$W$ 可包含 $i,k$ 上的原紧支帽，小幂伸缩的外沿仍按 449 的次序选取。

## 2. 在两个因子上分离单位限制

$u,w$ 同号，换符号时也换掉 $\alpha$，故只算正号。唯一地写成
$$
        i=a x,\quad u=b x,\quad k=b y,\quad w=a y,\quad (a,b)=1 .
$$
有 $a,b\asymp K,\ x,y\asymp H,\ KH\asymp T$，允许小幂损失，按倍区间求和。这里 $H$ 为局部因子长度。令 $g=(c,x,y)$，两条同余合为
$$
             \alpha a\equiv b\bmod c/g.
$$
由于 $(a,b)=1$，有解当且仅当 $(ab,c/g)=1$，这时个数为 $\varphi(c)/\varphi(c/g)\le g$，包括 $g=c$。先保留上述等价，再反演条件
$$
 \begin{gathered}
         g d\mid x,y,\quad d\mid c/g,\qquad
         e_1\mid a,\quad e_2\mid b,\quad e_1,e_2\mid c/g,\\
         h\mid a,b.
 \end{gathered}
$$
$d,e_1,e_2,h$ 带各自 Möbius 权。前三个只有除数个，$h$ 需要实际求和。四个光滑因子坐标按各自尺度作 Fourier 分离，可用稍大的紧支帽包住支撑。二进分割使得各个光滑帽开销 $\lesssim1$。原和中的 $a x$ 与 $b y$ 因而可以分别估计。

## 3. 逆元命中计数

写 $L=\max(K,H)$，$J=\min(K,H)$，长、短因子的步长分别为 $m,l$。它们是 $[h,e_j]$ 和 $g d$ 按相应次序排列，$[\, ,\,]$ 为最小公倍数。单列只需估计
$$
 \mathcal B=\sum_{l\mid j,\ j\asymp J}\sum_{n\asymp L/m}
          f(j/J) h_1(mn/L)
        \sum_r z_r\,\mathrm e_p(\kappa m j n\overline{vr}).
$$
只计非空步长。对较长的原因子用 Poisson 或多次分部求和，除任意负幂尾外，内和每项长度费用 $L/m$，标签须满足
$$
      a_0\equiv\kappa m j\overline{vr}\bmod p,\qquad
                          |a_0|\lesssim p m/L .
$$
写 $vr a_0=\kappa m j+p z$。$z$ 在中心 $-\kappa m j/p$、半径 $\lesssim X m/L$ 的区间。若右端非零，$r$ 只有除数个选择。若为零，则 $p\mid\kappa m j$，相应的 $j$ 至多
$$
          \lesssim\frac Jl\frac{(p,\kappa m l)}p .
$$
这里区间在正半轴，按正倍数个数计，无须加 1。故
$$
 \frac{|\mathcal B|}T\lesssim
   \min\left(\frac R{m l},\
        \frac1{m l}+\frac X{L l}+\frac{R|\kappa|}p\right).           \tag{2}
$$
最后一项已用 $(p,\kappa m l)\le|\kappa|m l$。两个候选界对两步长同为单调不增。因此上界中可取 $[h,e_j]\to h$，$g d\to g$，不用假设两个步长互素。

## 4. 归一化与合计

令 $\xi=X/L,\ \zeta=R|\kappa|/p$，及 $m_0=h$（$K\ge H$）或 $m_0=g$（$K<H$）。以 (2) 估计两列，连同提升重数，上界为
$$
     \lesssim\sum_{g\mid c}\frac1{gR}
       \sum_{h\ge1}\frac1{h^2}
                \min(R,1+\xi m_0+\zeta g h)^2 .                    \tag{3}
$$
将 1 取出，余项分别取与 $R$ 的小者，平方后用三倍平方和。对 $z\ge0$ 有
$$
       \sum_{h\ge1}h^{-2}\min(R,zh)^2\ll Rz
$$
（$z>0$ 按 $R/z$ 分开）。故常数项付 $1/R$，末项付 $\zeta/R$，中间项在 $m_0=h$ 时付 $\xi$，在 $m_0=g$ 时用 $\min(R,\xi g)^2\le R\xi g$ 也付 $\xi$。因 $L\gtrsim\sqrt T$，得 (1)。

## 5. 复验

[ZeroDeterminantTwist.lean](ZeroDeterminantTwist.lean) 的五条局部定理核对秩一参数、单位条件、逆元标签、步长单调性和截断平方。依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[程序](check_451.py) 比较 86,240 组可逆比例重数，其中 2,500 组大于 1，另检查 50,310 次逆元命中，含 35,046 次 $\kappa m j+p z=0$，并复算有限截断的 (3) 所用上界。未形式化 (1) 的解析证明。
