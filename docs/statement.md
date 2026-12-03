# 冻结命题的数学表述

任务号 `L-goldbach-cut-2bd15430729e9a2871658f33`，Lean 名称 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。这份记号对应 [逐字保存的冻结类型](../handoff/frozen-statement.txt) 和 [Lean 任务文件](../lean/Conjectures/Cuts/Task2bd15430729e9a2871658f33.lean)。

## 弧集与求和区间

记 $e(t)=\exp(2\pi i t)$，$P_\theta(n)=\lfloor n^\theta\rfloor$，$L(n)=\lfloor\log_2(n+2)\rfloor$。对 $n\ge 2$，令

$$
\mathfrak M_n=\bigcup_{\substack{1\le q\le P_{1/3}(n)\\0\le a\le q,\ \gcd(a,q)=1}}
\left\{\alpha\in\mathbb R:\left|\alpha-\frac aq\right|\le
\frac{256P_{1/3}(n)L(n)^2}{qn}\right\},
\qquad \mathfrak m_n=[0,1]\setminus\mathfrak M_n.
$$

令 $I_n=\{m\in\mathbb N:P_{63/64}(n)<m<n-P_{63/64}(n)\}$。弧的端点在各闭区间中，两个指数和的求和窗口均严格排除端点。

## 算术权重

对 $m\in I_n$，用 $\mu$ 表示 Möbius 函数，$\Lambda$ 表示 von Mangoldt 函数，并记

$$
C_n(d)=\sum_{\substack{r\mid d\\r>P_{1/16}(n)}}\mu(r).
$$

两组权重分别为

$$
A_n(m)=
\sum_{\substack{d\mid m,\ P_{1/16}(n)<d\le P_{1/4}(n)\\
P_{1/16}(n)<m/d\le n}}
C_n(d)\Lambda(m/d)
$$

和

$$
B_n(m)=
\sum_{\substack{d\mid m,\ P_{1/3}(n)<d\le P_{2/3}(n)\\
p=m/d,\ P_{1/16}(n)<p\le P_{33/64}(n)\\
p\ \mathrm{prime},\ p\nmid n,\ P_{111/256}(n)<p\le P_{1/2}(n)}}
C_n(d)\Lambda(p).
$$

这里保留了 Lean 冻结式中的两组素数截断。对 $n\ge2$，$P_{1/16}(n)\le P_{111/256}(n)$ 且 $P_{1/2}(n)\le P_{33/64}(n)$。因为两组权重中的 $d>1$，可以用 $C_n(d)=-\sum_{r\mid d,\ r\le P_{1/16}(n)}\mu(r)$ 重新组织求和。

## 目标和等价视角

记 $S_A(n,\alpha)=\sum_{m\in I_n}A_n(m)e(m\alpha)$，并同样定义 $S_B$。要证明

$$
\forall\varepsilon>0\quad\exists N\in\mathbb N\quad
\forall n\ge N,\quad n\text{ 为偶数}\ \Longrightarrow\
\left|\operatorname{Re}\int_{\mathfrak m_n}S_A(n,\alpha)S_B(n,\alpha)
e(-n\alpha)\,d\alpha\right|\le\varepsilon n.
$$

全周期上的傅里叶正交性给出

$$
\int_0^1 S_A(n,\alpha)S_B(n,\alpha)e(-n\alpha)\,d\alpha
=\sum_{\substack{u,v\in I_n\\u+v=n}}A_n(u)B_n(v).
$$

因此可以研究该加性卷积与主弧积分实部的差。部分求和、平滑截断或丢弃异常集合时，需要证明所得误差沿全体充分大的偶数为 $o(n)$。

| Lean 局部符号 | 此页记号 |
| --- | --- |
| `x1`、`x2`、`x3` | $e$、$P_\theta$、$\mathfrak M_n$ |
| `x4`、`x5` | $A_n$、$B_n$ |
| `x6` | 对 $I_n$ 求和并乘以相位的构造 |
