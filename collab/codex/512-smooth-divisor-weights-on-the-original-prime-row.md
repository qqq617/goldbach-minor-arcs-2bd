# 光滑除数权在原素数行上的绝对和

## 1. 每一枚给定的小素因子都给一个小量

使用 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的 $A,L,r,v,b,c$ 和全部端点，$\sum^*$ 已含 $(\log v)(\log b)$。记 $L_0=\log A,\ \ell=1+\log L$。这里不要求缺段，不用图估计。对固定 $W\in C^\infty_c(\mathbb R)$ 写
$$
     B_W(b,c)=\sum_{d\mid c}\mu(d)W(\log_A(bd)).
$$
[511](511-averaging-the-lower-product-away-from-the-upper-cut.md) 的光滑 $W$ 可在负半轴上补为紧支函数，保持 $[0,\infty)$ 上的值。固定 $u\ge1,\ k\ge0$，任取 $0<y_i\le1$，令 $\mathcal E$ 表示存在 $k$ 枚**不同**素数 $p_i\mid c,\ p_i\le A^{y_i}$。则
$$
 \boxed{\displaystyle
     \sum_{\mathcal E}^* u^{\omega(c)}|B_W(b,c)|
                 \ll_{W,k,u} A\ell\prod_{i=1}^k y_i .}              \tag{1}
$$
$k=0$ 时为全体原行。$k=1$ 及 $y_1=L^\alpha/L_0,\ 0<\alpha<1$ 时，右边为 $O(A\ell L^{\alpha-1})$。可对任意子集使用。细看证明还可让每行使用不同的 $W$，只须 Fourier 变换有同一个球外衰减上界及有界的零频附近上界。

## 2. 谐波和强制整除

设 $\widehat W(t)=\int W(x)e^{itx}dx$，令
$$
  f_t(c)=\prod_{p\mid c}(1-e^{-it\log_A p}),\qquad
  g_t(p)=|1-e^{-it\log_A p}|\le\min(2,|t|\log_A p).
$$
这里 $t$ 是归一化后的频率。逐行的有限展开给出
$$
    B_W(b,c)=\frac1{2\pi}\int_{\mathbb R}
                     \widehat W(t)e^{-it\log_A b} f_t(c)\,dt .
$$
对 $z=A^{1/1000}$，有
$$
 \sum_{p\le z}\frac{g_t(p)}p\le 2\log(1+|t|)+O(1).                  \tag{2}
$$
在 $p\le A^{1/(1+|t|)}$ 用 $\sum_{p\le R}(\log p)/p\ll\log R$，其余用 Mertens 公式和 2。若分点小于 2，则 $\log L_0\le\log(1+|t|)+O(1)$，全用 2 即够。故 [500 式 (1)](500-positive-products-on-the-prime-row.md) 取 $g=u g_t$，对任意奇数 $w\le A^{1/10}$ 有
$$
  \sum_{w\mid c}^*u^{\omega(c)}|f_t(c)|
       \ll_u A\ell(1+|t|)^{2u}
          \frac1w\prod_{p\mid w}\frac{p\,u g_t(p)}{p-2}.            \tag{3}
$$
这里先在 $r,b$ 上合计，用 $\sum_r1/r\ll1,\ \sum_b(\log b)/b\ll L$。若 $(w,A)>1$ 则左边为零。

$k>0$ 时先忽略 $y_i>1/(10k)$ 的条件，最后每项至多补常数 $10k$。其余条件对所有可能的有序素数组求和。不同素数的积 $w$ 满足 (3)，因为 $2\mid A$，$c$ 总是奇数。把 (3) 用完后可去掉互异条件，每一列给
$$
   \sum_{2<p\le A^{y_i}}\frac{u g_t(p)}{p-2}
           \ll_u |t| y_i .
$$
这就得到 (1)，其中对 $W$ 的需要仅为
$\int|\widehat W(t)|(1+|t|)^{2u+k}dt<\infty$，且界对此积分线性。$k=0$ 直接用 (3) 取 $w=1$。

## 3. 光滑下端可以只留更少的素因子

对 [511](511-averaging-the-lower-product-away-from-the-upper-cut.md) 可固定一种概率测度，使相应的紧支延拓满足
$$
               |\widehat W(t)|\ll\exp(-c_1\sqrt{|t|}).              \tag{4}
$$
具体取 $s_0=.5285$，$s=s_0+\sum_{j\ge1}X_j$，$X_j$ 独立均匀分布在 $[-10^{-5}/j^2,10^{-5}/j^2]$。级数绝对收敛，$s$ 落在 $I$ 内部。以 $[-1,s_0]$ 的指示与 $\sum X_j$ 的分布卷积就给所需的延拓。在 $x\ge0$ 时左端自动满足，右端给 $W(x)$。Fourier 变换中 $j^2\le 10^{-5}|t|/2$ 的每个均匀分布因子模至多 $1/2$，其余至多 1，得 (4)。逐阶反演也证明了光滑性。

对满足 (4) 的 $W$，固定任意 $a,\eta>0$，有
$$
     \boxed{\displaystyle
     \sum_{\omega(c)>3a\log L/\log\log L}^* |B_W(b,c)|
                        \ll_{a,W,\eta} A L^{-a+\eta}.}              \tag{5}
$$
这里 $k$ 要增长，不能从 (1) 中拿依赖 $k$ 的常数。先说明对 $w\le A^{.19}$ 也可用 (3)。在 [500 第 2 节](500-positive-products-on-the-prime-row.md)，若 $r\mid w$ 则 $w\mid c$ 与 $r\mid A-bc,\ r\nmid A$ 矛盾。其余有 $(r,bwd)=1$，因为 $d$ 的素因子均小于 $r$。于是 $r>w$ 的用途已满足，剩余区间长
$$
       A/(brwd)\ge A^{1-.5-.25-.19-.051}=A^{.009}
$$
可吸收 $Y^8\log(2Y)\ll A^{.008}L$ 的舍入及缺少主项密度的对数幂。其余步骤不改，常数与 $w$ 无关。

取 $j=\lfloor a\log L/\log\log L\rfloor$。当 $\omega(c)>3a\log L/\log\log L$ 时，最小的 $j$ 枚不同素因子之积至多
$$
       \operatorname{rad}(c)^{j/\omega(c)}
          \le c^{1/3}\le A^{(1-111/256)/3}< A^{.19}.
$$
所以用 (3) 取 $u=1$，在所有 $\omega(w)=j$ 的平方自由 $w\le A^{.19}$ 上求和。去掉积上限时保留 $p\le A$，按**无序**集合得
$$
  \sum_{\omega(c)>3a\log L/\log\log L}^* |f_t(c)|
     \ll A\ell(1+|t|)^2\frac1{j!}
                  \left(\sum_{2<p\le A}\frac{g_t(p)}{p-2}\right)^j.
$$
素数和为 $O(1+\log(1+|t|))$，按 (2) 改上限并补绝对收敛误差。$|t|\le\ell^4$ 时，$\log j!=(a+o(1))\log L$，而 $j\log(C(1+\log\ell))=o(\log L)$。故 (4) 上的积分给 (5) 的量。$|t|>\ell^4$ 回到 (3) 取 $w=1$，积分为 $O(A\ell e^{-c_2\ell^2})$。由此得到 (5)。不能把这里的阶乘节省直接套在 $M_U(c)$ 上。

## 4. 复验

[程序](check_512.py) 以 3,072 个有限差分、1,785 个 Euler 积和 4,991 个子集上界测试局部展开。[SmoothDivisorProducts.lean](SmoothDivisorProducts.lean) 的 8 条局部定理检查单位圆弦、强制因子、两列展开及乘积比较。运行 `python -B -X utf8 collab/codex/check_512.py`。渐近界及无穷卷积未形式化。
