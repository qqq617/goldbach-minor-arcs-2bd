# 第二份右因子保留在谱层上

## 1. 要估计的平方

用 [387 第 2 节](387-moving-the-quotient-before-completing-the-square.md) 的右标记，考虑**尚未去掉左积之差的整除条件**的非负平方。记 $N,S,F,H$ 为尺度，所有参数及其倒数在大正整数 $A$ 的固定幂内，$\asymp_{\log}$ 允许对数幂，$\lesssim$ 允许任意预定小幂。设
$$
        N^2 S^2\asymp_{\log} A FH,\qquad
                  1\lesssim F\lesssim N,\qquad F\lesssim H<S,\qquad S^{7/25}\lesssim H .
$$
严格不等式要求固定幂余量。$u,d\asymp N,\ r,s\asymp S$ 均为正整数，$(rs,A)=1$，$\lambda_s$ 有界且各位置共用，$\psi$ 是全实轴紧支光滑帽，支持和各固定阶导数允许对数幂。写
$$
 \mathcal W=\sum_{1\le g\ll F}
  \sum_{\substack{u,d,r\\ d\equiv u\bmod g\\(d,ur)=1,\ (r,A)=1}}
     \left|\sum_{\substack{s\asymp S\\(s,urA)=1}}\lambda_s
        \sum_{h_1\ne0}\psi(h_1/H)\,
                 \mathrm e_{ur}(A g h_1\overline{d s})\right|^2,
        \qquad \mathcal D=N^2 S^3 .
$$
可只取任意外位置子集。依 [295 式 (3)](295-two-cusp-product.md)，有书面估计
$$
 \boxed{\displaystyle
 \frac{\mathcal W}{\mathcal D}\lesssim
       \frac H S+\frac{F H^2}{N S}
        +\frac{H S\sqrt{F S}}N
          \left(1+\frac{\sqrt A}{S^3}\right)^{1/2}
          \left(1+\frac{F H}S\right)^{1/2}.}                        \tag{1}
$$
在 387 放宽同余时，第一项为 $FH/S$。保留它可省 $F$，相应地在谱项需支付 $r$ 的全部取值数，不能凭层变大直接扣掉 $\sqrt S$。

## 2. 先约掉差商与右因子的公因子

取
$$
       b=(g,r),\quad g=b w,\quad r=b v,\quad (w,v)=1,\quad c=u v .
$$
由 $d\equiv u\bmod g$ 和 $(d,u)=1$ 可知 $(u,w)=1$，故 $(w,c)=1$。先约去分子分母的 $b$，再取 $x\equiv\bar v\bmod w$，$w=1$ 可取 $x=0$。原行上
$$
   d=c x+w y,\quad y\in\mathbb Z,\qquad
        (d,c)=1\ \Longleftrightarrow\ (y,c)=1,\qquad
   \mathrm e_{ur}(A g h_1\overline{d s})
               =\mathrm e_c(A h_1\overline{y s}) .                 \tag{2}
$$
这里的 $y$ 唯一。把 $(s,b)=1$ 保留在内权里。在新非负平方上放开 $u,w$ 的互素条件、$(d,b)=1$ 和 $d\equiv u\bmod bw$，只用 $d=cx+w y$ 及 $(y,c)=1$。此时 $(s,ur)=1$ 仍等价于 $(s,c b)=1$。取非负光滑大权 $W_1(u/N) W_2((cx+w y)/N)$。新增的 $w,c$ 不互素行直接用 (2) 的右端。仍留 $(v,w)=(b v,A)=1$。

固定 $b$，取 $w\asymp G\ll F/b$。$y$ 的个数是 $O(1+N/G)$。这里用 $G\lesssim F\lesssim N$。展开新平方，令
$$
       m=(s,t),\quad s=m s',\quad t=m t',\qquad
       Q=m s't'=[s,t],\qquad k=h_1t'-h_2s' .
$$
无须假设 $m,s',t'$ 两两互素。相位是 $\mathrm e_c(A k\overline{y Q})$。$k=0$ 时每对非零频率由 $(h_1,h_2)=j(s',t')$ 给出，至多 $\lesssim Hm/S$ 对，且 $\sum_{s,t}(s,t)\lesssim S^2$。因此固定 $b,G$ 的此项费用至多
$$
         \lesssim G N (S/b)(N/G) S H=N^2 S^2 H/b.
$$
对 $b$ 取调和和给出 (1) 第一项。大权仅在取正平方时插入。

## 3. 补全与谱层

$k\ne0$ 时在 $y$ 上作 Poisson。对固定 $v,w,s,t$ 得
$$
  \frac{N}{w c}\sum_{j\in\mathbb Z}
       \widehat W_2(jN/(w c))\mathrm e_w(jx)
                    S(A k\overline Q,j;c),\qquad v\mid c,\quad(c,Q)=1 .
                                                                    \tag{3}
$$
这里 $(Q,v)=1$ 是内列限制，$(A,Qv)=1$。$j=0$ 可先固定 $w,s,t,h_1,h_2$，再合计 $v,u$，$v$ 只是 $c$ 的除数，Ramanujan 和给
$\sum_{c\asymp NS/b}(Ak,c)/c\lesssim1$。故该块费用 $\lesssim (N/G)G S^2 H^2$。要合计 $b$，对 $b\mid g$ 放宽至 $b\ll F$ 就得到 (1) 第二项。

其余取 $m\asymp M_0,\ |j|\asymp J\lesssim J_*=G S/b,\ |k|\asymp K\lesssim K_*=H S/M_0$，设 $D_1=K_*/K$。高 $j$ 由光滑衰减截断。$c$ 上的权为 $W_1(c/(vN))$ 及 (3) 的变换。按 [277 第 6 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 对 $c/(vN),j/J,k/K$ 作光滑分离，用两尖点的测试变量
$$
       Z^2\asymp_{\log}\frac{A K J}{Q(NS/b)^2}
             \asymp_{\log}\frac{G b}F\frac J{J_*}\frac1{D_1}.
$$
具体可解出 $c/(vN)$ 为归一化测试变量的倒数乘归一化 $|jk|^{1/2}$ 与正尺度比。分离后 $\mathrm e_w(jx)$ 整体留在 $j$ 列，变差不计入光滑帽。$k$ 列为
$$
      B_k=\sum_{h_1t'-h_2s'=k,\ h_1h_2\ne0}
                   \psi(h_1/H)\overline{\psi(h_2/H)}
$$
乘有界的单列权。固定 $h_1$，块内至多 $\lesssim 1+H/D_1$ 个 $h_2$。固定 $k$，由 $(s',t')=1$ 有 $\lesssim 1+M_0 H/S$ 种表示。故
$$
   \|B\|_2^2\lesssim H^2(1+M_0 H/S)(H^{-1}+D_1^{-1}).
$$
由 $S^{7/25}\lesssim H$ 有 $(HS)^{7/32}\lesssim H$。所以 $D_1^{7/64}\|B\|_2\lesssim H\sqrt{M_0}$。

在 295 式 (3) 中对应两个正合因子为 $Q,v$，层为 $Qv\asymp S^3/(M_0 b)$，外乘 $N\sqrt Q/w$。$j$ 列长度 $J$，$k$ 列长度 $K$。两项乘数由
$$
   1+\frac{\sqrt A}{Q v}\lesssim M_0 b\left(1+\frac{\sqrt A}{S^3}\right),
       \qquad
   1+\frac{J K}{Q v}\lesssim 1+\frac{G H}{S}
$$
控制。该界允许 $j$ 与层有公因子。按 $m$ 合计 $s,t$，有 $\lesssim S^2/M_0$ 对。位置 $w,v,s,t$ 共 $\lesssim G S^3/(b M_0)$ 个，不能把 $v$ 的计数省去。以 $\theta=7/64$，小 $J$ 的费用由 $\sqrt J$ 支付。除去 (1) 最后两括号，其余相对费用至多
$$
 \begin{aligned}
 &\lesssim
  \frac{(G S^3/(b M_0))(NS/(G\sqrt{M_0}))\sqrt{G S/b}\,
            H\sqrt{M_0}\sqrt{M_0 b}}{N^2 S^3}\,(F/(G b))^\theta\\
 &\lesssim \frac{H S\sqrt{F S}}{N b^{3/2}\sqrt{M_0}} .
 \end{aligned}                                                       \tag{4}
$$
$b$ 的和收敛，其他分块也足够。此即 (1)。

## 4. 局部复验

[RightLevelLift.lean](RightLevelLift.lean) 九条局部定理检查 (2)、频率合并、测试尺度、乘积长度、(4) 和指数换算。[check_475.py](check_475.py) 比较 96,479 个逆元相位，其中 11,556 个有 $b>1$，5,834 个还有 $m>1$。另核 1,404 组完整和、6,138 个差值块以及 13,992 个谱参数。运行 `python -B -X utf8 collab/codex/check_475.py`。解析输入和 (1) 本身未形式化。
