# 短逆元掩码在一条射影直线上的密度节省

本稿只证 [534](../codex/534-the-unique-short-direction-in-the-first-box.md)、
[584](../codex/584-fourth-moment-on-inverse-rows.md) 所用第一盒逆元行在**一条固定的
有限射影直线**上的占位界。它也适用于四活跃直接换边后同形的 \(Z\) 窗。
**不是**跨模数相干和的局部化射影大筛。

## 1. 精确上界

设 \(u\asymp N,\ r\asymp S,\ \ell\asymp P,\ |Z|\ll NSV,\ c=ur\)，保留
\[
          (A,u)=(\ell,u)=1,\qquad \ell Z\equiv -A\pmod u .
\]
这里 \(u,r,\ell\) 可为整数，允许再限制到素数、真因子乘积、单位或本原点。
取 \(q\) 为一枚或两枚互异的右素数的积，右素数都 \(\asymp S\)，且 \((q,A)=1\)。
对任一固定 \(w\bmod q\)，共有
\[
 \boxed{\displaystyle
   \#\{(u,r,\ell,Z):\ \ell Z\equiv-A\ (u),\ Z\equiv urw\ (q)\}
              \lesssim \frac{N P S^2 V}{q}. }\tag{1}
\]
各短尺度和 \(Z\) 的外部常数可为固定值；附加模式只用同一尺度内的统一常数。
\(\lesssim\) 含除数级损失。特别是 \(q\asymp S^2\) 时，界为 \(NPV\)，
比不保留短掩码时 [567(1)](../codex/567-primitive-directions-at-prime-level.md)
的自然体积 \(N^2V\) 少 \(P/N=1/F\)。右模数的一条有限射影直线的点是这里
一条同余类的子集；计数可以不要求 \((Z,c)=1\)。同理可将 \(\ell Z\equiv-A\)
替换为 \(b_0\ell Z\equiv-A\) 且 \(r\asymp R=S/b_0\)，其中 \(b_0\) 固定，
只要下述 Dirichlet 参数 \(q/(RV)\) 有余量低于各右素数，且 \(q\ll R^2 V,\ NRV/q\gg1\)。
此时右边相应为 \(N P R^2V/q\)，\(Z\) 的窗为 \(\ll NRV\)。

## 2. 短的斜率近似

用 Dirichlet 齐次逼近取整数 \(b,a\) 及 \(h=bw-aq\)，使
\[
 1\le b\ll \max(1,q/(SV)),\quad (a,b)=1,\quad |h|\ll SV .
\]
确实，取 Dirichlet 参数 \(\max(1,\lceil q/(SV)\rceil)\)，再把分子分母共同约分，
\(h\) 随之缩小。对两右素数 \(b\ll S/V=H<\min_{p\mid q}p\)，
对一枚可取 \(b=1\)。故 \((b,q)=1\)，且总有 \(b\ll S\)。
定义
\[
        k=\frac{bZ-ur h}{q}\in\mathbb Z,\qquad
        k\equiv a u r\pmod b,\qquad
        u\mid bA+\ell q k .
\]
最后一整数不为零，因为 \(q>1\)、\((q,bA)=1\)。
其高度至多为 \(A\) 的固定幂。给定 \(\ell,k\)，只能选除数级的 \(u\)。
对固定外因子 \(b_0\) 版本，只把最后的整数换成 \(bA+b_0\ell qk\)，不为零
的同一证明不变。

## 3. 两段长度配对（不把与 \(u\) 共因子的分子当单位）

令 \(d=(u,b)\)，则 \(d\mid k\)，且 \(r\) 落在唯一模 \(b/d\) 类。
设
\[
       U_1=\frac{bNSV}{q},\qquad U_2=\frac{NS|h|}{q}.
\]
\(k\) 在 \(\ll U_1+U_2\) 窗。因为 \(U_1/d\ge NSV/q\gg1\)，\(k\) 的候选数
\(\ll (U_1+U_2)/d\)。固定 \(\ell,k,u\)，由 \(bZ=ur h+q k\) 及 \(Z\) 的
原长度，\(h\ne0\) 时 \(r\) 的窗长至多 \(\ll\min(S,bSV/|h|)\)，因此 \(r\)
候选数至多
\[
                 \ll 1+d\min(S/b,SV/|h|).
\]
当 \(h=0\) 用 \(1+dS/b\) 即可。给定余下数据 \(Z\) 唯一；不需任何反向等价。
两项交叉时分别取 \(\min\) 的合适端点：
\[
 \begin{aligned}
  \frac{U_1+U_2}{d}\bigl(1+d\min(S/b,SV/|h|)\bigr)
   &\ll \frac{U_1+U_2}{d}+U_1\frac Sb+U_2\frac{SV}{|h|}\\
   &\ll \frac{N S^2 V}{q}.
 \end{aligned}
\]
其中最后一项在 \(h=0\) 时不存在（\(U_2=0\)）。首项用 \(b\ll S,\ |h|\ll SV\)。
只再合计除数级个 \(d\mid b\)、\(O(P)\) 个 \(\ell\) 和已注明的 \(u\) 因数。
若需要注意 \(k=0\)，它仍走 \(u\mid bA\ne0\)，不应丢去。
这证明 (1)。外因子 \(b_0\) 版本将此节各处 \(S\)（\(r\) 的尺度）替换为 \(R\)。

## 4. 量纲的界限

因此固定 \(q\) 上任意非负有限斜率权 \(G_q\) 可逐条求和：
\[
  \sum_{\text{样本}} G_q([c:Z]_q)
                       \lesssim (NP S^2V/q)\sum_{w\bmod q}G_q([1:w]).
\]
斜率遇无穷远的样本须排除（例如原右表已要求 \((c,q)=1\)）。
这直接处理平方展开中相同的两右模数；没有控制不同 \(q,q'\) 之间的相干项。
尤其两边各用 (1) 后逐模取 Cauchy 会多出模数数目，不能据此
把 568/570 的整个体积乘 \(1/F\)。

有限检查：运行[配套检查](check_first_box_short_inverse_projective_line_occupancy.py)。
