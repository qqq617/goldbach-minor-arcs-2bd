# 保持差值的双素数 Burgess 引理

这是独立的有号加总工具。它适用于
[物理双列局部导子](2026-12-16-first-box-physical-schatten-centered-levels.md) §2
中的 \(\chi_p(h)\chi_q(h+d)\chi_{q'}(d)\) 形状（在真实光滑
\(h,d\) 双变量层），也允许 \(d\) 上的任意有界权。
它**不**支付该文全部活动导子的外层频率预算，不估计原 Schatten 的
八素数项。

## 陈述

\(p,q\asymp S\) 为不同素数，\(\chi_p,\chi_q\) 均为非主乘法特征，
在零补零。令 \(a_p,a_q\) 为相应的单位，\(b_p,b_q\) 是任意
仿射截距。取 \(W(h,n)\) 复值平滑帽，支在
\(|h|,|n|\le K V\) 内，\(|W|\ll1\)，
\(\|(\partial_h+\partial_n)W\|_\infty\ll V^{-1}\)。
令 \(F(d)\) 为任意满足 \(|F(d)|\le1\) 的函数，包括硬的差值
支撑及实际乘法特征。定义
\[
 {\cal S}_{\theta,\vartheta}=
 \sum_{h,n\in\mathbb Z} W(h,n)F(n-h)
   e(\theta h+\vartheta n)
   \chi_p(a_p h+b_p)\chi_q(a_q n+b_q).
\]
对固定正整数 \(k\)，取整数 \(L,B\ge1\)，满足
\(B\ll V,\ LB\le V,\ 4KVB<\min(p,q)\)（\(K\ge1\)）。
则
\[
 \boxed{\quad
 |{\cal S}_{\theta,\vartheta}|\ll_k V^2\left[
 \frac{LB}{V}
 +\left(\frac{M_\Theta S}{V^2 B}
       +\frac{M_\Theta S^2}{V^2 B L^k}\right)^{1/(2k)}\right],\qquad
 M_\Theta=\begin{cases}
 1,&\theta+\vartheta=0\bmod1,\\
 L,&\text{一般}.
 \end{cases} \quad}                                             \tag{1}
\]
常数也依 \(K\) 和指定帽半范数；\(F\) 无光滑要求，可依外层固定标签。
若用 Schwartz 帽，先以任意共同小幂光滑扩大支撑，再由任意
高阶衰减支付尾，计入一致的小幂损失。只准在共同平移方向平滑分离，
不能把依赖 \(h,n\) 各自的任意掩码当作 \(F(n-h)\)。
仿射、加性系数可依外层标签，不能任意依 \(h,n\) 改变。

第一盒精确 \(v=\log_A V=1-z-q_{\mathrm{arch}}\ge .14745\)，
\(\sigma=\log_A S\le .300185\)，下帽同样适用且 \(V\) 更大。
无公共平移加性调制时，取 \(k=4,L=\lfloor A^{.0751}\rfloor\),
\(B=\lfloor A^{.064}\rfloor\)；(1) 中三比率（已开根）的最坏指数
分别为 \(-.00835,-.007339375,-.00736625\)。故可用
\(\ll V^2 A^{-.0072}\)，给共同小幂及尾留余量。
一般调制取 \(k=8,L=\lfloor A^{.0376}\rfloor\),
\(B=\lfloor A^{.10}\rfloor\)：相应三比率分别至多
\(-.00985,-.0035696875,-.003608125\)，可用
\(\ll V^2 A^{-.0035}\)。

## 证明

同时平移 \((h,n)\mapsto(h+lt,n+lt)\)，\(1\le l\le L,1\le t\le B\)。
差 \(n-h\) 严格不变。将加性相位带回
\(e(\theta h+\vartheta n)e(lt(\theta+\vartheta))\)，只有 \(W\)
发生误差，合计 \(O(VLB)\)；依赖差值的指示完全不动。

置
\[
 x=(h+b_p/a_p)\bar t\bmod p,\qquad
 y=(n+b_q/a_q)\bar t\bmod q .
\]
乘法特征提出 \(\chi_p(a_p t)\chi_q(a_q t)\)，内核变为
\[
                  K(x,y;\omega)=\sum_{l\le L}
                        e(\omega l)\chi_p(x+l)\chi_q(y+l).
\]
无公共调制时 \(\omega=0\)，一般确切为
\(\omega=t(\theta+\vartheta)\)。以 \(\mu(x,y)\) 记盒内
\((h,n,t)\) 的普通正重数；在求和中只用
\(\sum\mu(x,y)\sup_\omega|K(x,y;\omega)|\)（无调制时无 supremum）。
故 \(\sum\mu\ll V^2 B\)。

平方重数中，对固定 \(t,t'\)，同一个 \(x\) 要求
\(h t'-h't\) 等于模 \(p\) 下一个由 \(t,t',b_p/a_p\) 固定的量，
对 \(n,n'\) 同理。因为这两个整数都在长度 \(4KVB\) 的区间内，
各至多一个允许的**精确整数值**，不要求截距小。令
\(g=(t,t')\)，\(m=\max(t/g,t'/g)\)，每个线性方程的原始整数
解沿步长 \((t/g,t'/g)\) 的仿射格，故每方程有
\(O(1+V/m)=O(V/m)\) 组解。第 \(m\) 层的互素有序对至多 \(O(m)\)，
\(g\le B/m\)。因此
\[
          \sum\mu^2\ll
          \sum_{m\le B} m(B/m)(V/m)^2\ll V^2 B .
\]
\((h,n)=(0,0)\) 所在纤维同样落在这个计数内；其自身最坏
\(B^2\) 也不超过 \(V^2 B\)。无需删去原点或仿射零点。

固定 \(\omega\) 展开 \(2k\) 次矩。若 \(2k\) 个平移有一个
出现恰一次，那么在 \(p\) 及 \(q\) 两个真正局部域上，
相应 Kummer 有理函数有阶数 \(\pm1\) 的除子，不是各自非主
特征阶的幂。各完成一变量，用 Weil 界得 \(O_k(\sqrt p\sqrt q)\)。
两边的和完全独立，而且平移单重在两域都成立，因为
\(L<\min(p,q)\)。没有单重的平移序列至多 \(O_k(L^k)\)，
这部分用 \(pq\) 平凡界。故
\[
 \sum_{x\bmod p,\ y\bmod q}|K(x,y;\omega)|^{2k}
                  \ll_k S L^{2k}+S^2 L^k .
\]
任意调制时，以间距 \(c/L\) 的固定网格和三角多项式 Bernstein
不等式将 supremum 至多变为网格最大值的两倍；再以网格上的
\(O(L)\) 项代替最大值。最后
\[
   \sum_{x,y}\mu(x,y)\,{\cal K}(x,y)
    \le (\sum\mu)^{1-1/k}(\sum\mu^2)^{1/(2k)}
                                (\sum{\cal K}^{2k})^{1/(2k)} .
\]
除以 \(LB\)，加回平移误差，即得 (1)。

[有限核验](check_first_box_difference_preserving_burgess.py)已独立复跑 9,900 个仿射平移和 32 个精确角点；
检查真差值、任意仿射截距的整数代表与重数、共同调制符号、
无单重分类及全部尺度角；解析 Weil 输入没有从有限实验推断。
