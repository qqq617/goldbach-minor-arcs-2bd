# 乘积频率上的二次均值

## 1. 可以先限制到大值

取 [554 第 1 节](554-completing-every-solution-of-the-congruence.md)、[556 第 3 节](556-positive-weights-on-reduced-fractions.md)，令 $F A^{-.002}<G\ll F,\ Z=C N/G,\ \mathcal N=G^2/(F N^2 S^3)$。这次只取原位置分母的两张投影表，$r=u r_0\asymp C$ 为两枚不同素数的积，$p=d\asymp N$ 为素数，二者均不整除 $A$ 且与 $A$ 互素。不要求表间两两互素。用 $U_r=1/r,\ L_p=1/p$，表外为零。以下允许每个 $r$ 选择任意
$$
               0\le W(r,x)\le |T(r,A x)|^2,\qquad (x,r)=1 .
$$
在应用中可取全部平方，也可只保留 $|T(r,A x)|>S A^{-\eta}$ 的部分，任意固定 $\eta>0$。后一种用 554 的原位置数先在 $\mathcal R_G$ 删除小值，再用 556 第 3 节的正性即可。按区间树处理时先分到共同帽的平方和，再在每套共同帽的原位置平方中删除小值。其费用除以 $N^2 S^3$ 至多 $\lesssim A^{-2\eta}$。

定义
$$
 B_r(v)=\frac1r\sum_{x\bmod r}^* W(r,x)\mathrm e_r(v x),\quad
 B(v)=\sum_r B_r(v),\quad
                     B^*(v)=\sum_{(r,v)=1}B_r(v).
$$
取 555 的偶权，令 $m(v)=\sum_{p\mid v}1$ 只数上述表内素数。由 $\Phi$ 的 Fourier 展开
$$
 \boxed{\displaystyle
      \mathcal P(W)=\sum_{v\in\mathbb Z}
                    \widehat f_0(v/Z)m(v) B(v).}                    \tag{1}
$$
事实上每个 $p$ 给出的因子为
$p^{-1}\sum_{y\bmod p}^*\mathrm e_p(-v y)=\mathbf1_{p\mid v}-1/p$。
常数部分合计严格为零，因为 $\Phi(x/r)=0$，这里 $Z/r\gg N/G$，且 $x$ 是非零类。消去常数时还包括 $v=0$。即使 $W$ 已按大值截断，这个结论不变。

## 2. 同时对所有分母求和

取任意充分小的固定 $\delta>0$，$V_1=Z A^\delta$。由快速衰减，(1) 在 $|v|>V_1$ 的尾可忽略至任意负幂。写 $\gamma=\log_A G$，则 $V_1$ 的指数至多 $z+q+.002+\delta+o(1)<3z$，故 $0<|v|\le V_1$ 时 $m(v)\le2$。有
$$
 \boxed{\begin{aligned}
    \sum_{|v|\le V_1}|B(v)|^2
         &\lesssim C^2(S H)^2,\\
    \sum_{0<|v|\le V_1}|B(v)-B^*(v)|^2
         &\lesssim (V_1+C^2/N)(S H)^2 .
 \end{aligned}}                                                     \tag{2}
$$
由 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md)、$(r,A)=1$ 及 $\sigma+h-2z<-.126$，
$$
        \sum_{r,x}^* |W(r,x)/r|^2\lesssim(S H)^2.
$$
各既约频率 $x/r$ 在圆周上相距 $\gg C^{-2}$。用对偶大筛得 (2) 首行。这里也可直接对 $v$ 加光滑大权后展开。间距 $\ge c_0/C^2$，Poisson 后每行绝对和
$\ll V_1\sum_{j\ge0}(1+c_0 j V_1/C^2)^{-2}\ll V_1+C^2$，再用 $2|ab|\le |a|^2+|b|^2$ 即可。

第二行先按 $d\mid (r,v),\ d>1$ 用系数 $-\mu(d)$ 容斥。每个 $v\ne0$ 的 $d$ 个数仅为除数级，故可对 $d$ 先平方再求和。固定 $d$，写 $r=d t,\ v=d j$。相位为 $\mathrm e_t(j x)$。按 $x\bmod t$ 合并，所得的 $y/t$ 仍既约，Cauchy 的费用至多 $d$，因为每类至多有 $d$ 个原像。$t=1$ 的情形 也允许。大筛给这一层至多
$$
      \lesssim (V_1/d+C^2/d^2)d
          \sum_{r:\ d\mid r}\sum_x^* |W(r,x)/r|^2 .
$$
所有这样的 $d$ 均 $\gg N$，各 $r$ 的重数至多 3，得第二行。特别地，此处没有把不同 $r$ 的坏频率的并集作为一个稀疏集。

## 3. 只留下长的单位频率

零频由 Cauchy 给 $B(0)\lesssim C S H$，于是 (1) 中该项乘 $\mathcal N$ 后至多 $\lesssim G^2 H/(F S)\lesssim A^{-.11942}$。对任意一组非零频率 $\mathcal V\subset[-V_1,V_1]$，取 $B$ 或 $B^*$ 之一为 $B_0$。由 (2)
$$
    \mathcal N\sum_{v\in\mathcal V}|m(v)\widehat f_0(v/Z)B_0(v)|
       \lesssim \frac G F H\sqrt{G/S}\left(\frac{\#\mathcal V}Z\right)^{1/2}.
                                                                    \tag{3}
$$
归一化用 $\mathcal N^2 Z C^2(S H)^2=(G/F)^2H^2 G/S$。对 $B-B^*$ 可再乘 $(V_1/C^2+1/N)^{1/2}$。即使 $\#\mathcal V\ll V_1$，该差也已有固定幂节省。由
$$
         2h+f-\sigma=3z+2\sigma+q-2\le.033020 ,
$$
(3) 可去掉任意 $\lesssim Z A^{-.034}$ 个频率，余量至少 $.00049$，在 $\lesssim$ 下理解。于是下式的单侧上界足以处理第 1 节的原和
$$
 \boxed{\displaystyle
    \mathcal N\sum_p
      \sum_{Z A^{-.034}<|p i|\le Z A^\delta}
         \widehat f_0(p i/Z) B^*(p i)\lesssim A^{-\epsilon}.}        \tag{4}
$$
两种符号一起取，左边为实数。中心 $G=F$ 时 $|p i|$ 的下端指数为 $.8185$，$|i|$ 的下端为 $.5285$。相较 [554 式 (2)](554-completing-every-solution-of-the-congruence.md) 逐个 $v$ 用除数界所允许的 $.5475$，这里用到了 $r$ 的整体二次均值。(4) 全取 (3) 在中心仍多 $.01625$ 的指数，原位置直接取第四矩只多 $.0025$。

## 4. 复验

[脚本](check_557.py) 核对 620 个带符号的频率，含 392 个非零的公因子和，另核 24 个端点。[ASecondMomentOnProductsOfFrequencies.lean](ASecondMomentOnProductsOfFrequencies.lean) 的 8 条局部定理验证约分、大筛尺度、零频和指数代数。运行 `python -B -X utf8 collab/codex/check_557.py`。没有形式化第四矩或 (4) 的解析估计。
