# 两份留数保留同一个平方自由除数

## 1. 为什么要保留 $v$

取 [361](361-two-original-frequencies-at-a-large-common-divisor.md) 中 $\mathcal E$ 的两列，使用 [363](363-poles-with-a-required-denominator.md) 的极点分解。这里把 $v$ 当作要在末尾求和的平方自由数。沿用 [371](371-a-quantitative-trace-bound-at-the-original-level.md) 的 $A,L$，下文单独写 $C$ 表示本原层，在 $L^{O(1)}$ 等记号中的幂均为固定常数。设
$$
 \begin{gathered}
    s\asymp S,\quad s b_0\text{ 平方自由},\quad (v,s b_0)=1,\quad
        X=vR,\quad d_*Y\le S X,\quad b_0\mid d_*,\quad W\ge S,\\
    W'=W/b_0,\qquad L_0=Y^2/(S W),\qquad
               l\asymp L_0/Z,\qquad P=s b_0 l .
 \end{gathered}
$$
允许绝对常数倍的尺度变化。在 $I_i=Y/(b_i U)$ 处，$b_i\mid P$，$u\asymp U$ 为两列共用的公因子，扭转乘数为 $D_i=d_* b_i u$。$R$ 的上界可改为固定倍数，$0<|r|\ll R$，$z_{i,r}$ 有界，帽的模有界，允许模 1 的 Mellin 因子。记 $\mathcal E_{\rm pp}$ 为两份留数的贡献，含旧空间、$u$ 上的 $1/U$、除以 $V^2$ 后的谱权，如 361 第 1 节。则
$$
 \boxed{\displaystyle
       \sum_{l\asymp L_0/Z}\mathcal E_{\rm pp}
           \ll \big(L\,\tau(s)\tau(d_*)\tau(v)\big)^{O(1)} S/b_0 .}    \tag{1}
$$
这条界**不要求** $L_0\le R^2$。它允许 $W=S$ 而 $v$ 随 $A$ 增大。证明中不将 $v$ 的除数包络换成 $A^\epsilon$。

## 2. 旧空间的显式损失

对于本原层 $C\mid P$ 和 $D_0=P/C$，在 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 中可以用 $\tau(D_0)^{O(1)}$ 代替任意小幂的系数。给出核对。将所有未正交化的缩放向量先除以共同的范数。平凡中心特征下，按 [Humphries 引理 3.13](https://msp.org/ant/2018/12-7/ant-v12-n7-p02-s.pdf#page=11)、[Schulze-Pillot–Yenirce 定理 6](https://arxiv.org/pdf/1602.01803#page=4) 和 [Young 引理 8.3](https://arxiv.org/pdf/1710.03624#page=22)，三种谱的 Gram 矩阵均是各 $p^e\Vert D_0$ 上 $(r_{|i-j|})_{0\le i,j\le e}$ 的张量积，其中
$$
 a=\lambda_\pi(p)/\sqrt p,\qquad b=\mathbf1_{p\nmid C}/p,\qquad
        r_0=1,\quad r_1=a/(1+b),\quad r_{j+2}=a r_{j+1}-b r_j .
$$
全纯缩放用 $p^{ik/2}f(p^i z)$，本原 Hecke 参数平移至中心。各 $a$ 取实数。$p\nmid C$ 时归一化 Satake 参数的模至多 $p^{7/64}$ 且乘积为 1，$p\mid C$ 时只有至多一个参数，同样有界。故
$$
      |a|/(1+b)\le c<1,\qquad
       1-a z+b z^2\ne0\quad (|z|\le1)
$$
有绝对常数 $c$。例如无分歧处用
$(p^{7/64}+p^{-7/64})/(p^{1/2}+p^{-1/2})<1$，此比值趋于零。

两边绝对收敛的 Fourier 恒等式为
$$
 \sum_{m\in\mathbb Z} r_{|m|} z^m
       =\frac{(1-b)((1+b)^2-a^2)}
              {(1+b)|1-a z+b z^2|^2}\qquad (|z|=1).
$$
乘开后一次项用 $(1+b)r_1=a$，高次项用递推，常数项用 $1-a r_1+b r_2$。右边有绝对正常数下界。乘 $|\sum_{i=0}^e x_i z^i|^2$ 后积分，得每个局部矩阵的最小本征值有相同下界。张量积的逆算子范数因而至多 $\tau(D_0)^{O(1)}$。把系数泛函在旧空间的范数平方写成逆 Gram 矩阵的二次型，再用原提升指数 $\ge D_0$，就得到上述版本的 285 式 (6)。该文式 (7)–(9) 中离散选择的个数也至多 $\tau(D_0)^{O(1)}$，因为 $p^\alpha\Vert D$ 处每一种单项式的选择数为 $O(\alpha+1)$。

## 3. 先取两个分母的最大公因子

极点只在 $C=d^2$ 的连续谱出现。置
$$
     v_i=\frac v{(v,D_i)},\qquad
          h_i=\frac{v_i}{(d,v_i)},\qquad [d,v_i]=d h_i .
$$
用 [338 式 (4)](338-small-denominators-in-the-inverse-twist.md)，真实分母 $k=v|r|/(v|r|,D_i)$ 是 $v_i$ 的倍数，取留数时还要求 $d\mid k$。给定 $k$ 后 $|r|$ 由 $(v|r|,D_i)\mid D_i$ 确定。故
$$
       \sum_{|r|:\, d\mid k}\frac1k
                    \ll \frac{L\,\tau(D_i)}{d h_i}.
$$
按 [366 式 (3)–(4)](366-normalizing-a-pole-before-summing-characters.md)，两份留数中第一份带 $\sqrt{w_{\chi,t}}$，另一份不带。以
$\mathfrak T=(L\,\tau(P)\tau(d_*)\tau(u))^{O(1)}$ 表示两者允许的损失。得到
$$
 |\mathcal P_{i,\chi,t}(u)|^2\ll
            \mathfrak T\frac{I_i}{R d h_i^2},
  \qquad w_{\chi,t}|\mathcal P_{i,\chi,t}(u)|^2\ll
            \mathfrak T\frac{I_i}{R d^3 h_i^2}.
                                                                    \tag{2}
$$
确实 366 的非归一化留数只用模 $d$ 上的周期和、一阶导数和极点差商，各给固定对数幂。$t=0$ 可按极限或忽略测度零集合。归一化留数中出现的 $L$ 函数与谱权直接相消，仅另付 $d/\varphi(d)\le\tau(d)$。实频本身的大小不进入对数导数以外的损失。

计入至多 $d$ 个来源特征、$O(V)$ 的积分长、$V^{-2}$ 和 $Z_0\le1/D_0=d^2/P$ 后，固定 $u$ 的费用至多
$$
        \ll\mathfrak T\frac{I_1 I_2}{P R^2 h_1^2 h_2^2}.
$$
直接用 $h_i\ge1$ 会损失 $v^2$。由 $v\mid D_i(d,v)h_i$，得
$$
 \frac1{h_1^2h_2^2}\le\frac1{h_1h_2}
       \le\frac{d_*^2 b_1 b_2 u^2}{v^2}\,(d,v)^2
       \le\frac{d_*^2 b_1 b_2 u^2}{v^2}\,\mathfrak c(l),\qquad
          \mathfrak c(l)=\prod_{p\mid v,\ p^2\mid l}p^2.             \tag{3}
$$
最后用 $d^2\mid s b_0 l$、$(s b_0,v)=1$ 和 $v$ 平方自由。代回，$b_1 b_2 U^2$ 被两份 $I_i$ 的分母支付。故每个 $l$ 的费用为
$$
       \ll (L\,\tau(P)\tau(d_*))^{O(1)}
                  \frac{W' Z d_*^2}{X^2}\,\mathfrak c(l).           \tag{4}
$$
此处对 $u$ 的平均用了 Cauchy 及 $\sum_{u\asymp U}\tau(u)^a\ll_a U L^{O_a(1)}$，任意固定 $a>0$。该除数均值由 $\tau^j\le\tau_{2^j}$（整数 $j\ge a$）和对 $2^j-1$ 个因子的调和和得到。逐素数的编码如下。对 $p^\alpha$ 的 $j$ 个除数指数 $e_i$，取 $\alpha$ 个子集 $\{i:e_i\ge r\}$，$1\le r\le\alpha$。各子集的出现次数之和等于 $\alpha$，由含 $i$ 的子集出现总次数可恢复 $e_i$。

最后
$$
   \sum_{l\asymp L_0/Z}\tau(l)^a\mathfrak c(l)
       \le\sum_{m\mid v}m^2
           \sum_{l\asymp L_0/Z,\ m^2\mid l}\tau(l)^a
       \ll (L\tau(v))^{O_a(1)} L_0/Z.
$$
用 $\tau(P)\le\tau(s)\tau(d_*)\tau(l)$，(4) 合计后的尺度因子为
$$
    \frac{W' d_*^2 L_0}{X^2}=\frac{d_*^2Y^2}{S b_0 X^2}\le S/b_0 .
$$
这就得到 (1)。当 $W>S$ 时，该项仍然只需原来的 $S/b_0$。
