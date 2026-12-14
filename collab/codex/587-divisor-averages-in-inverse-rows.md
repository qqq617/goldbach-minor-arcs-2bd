# 在倒数的短区间上合计被约去的公因子

## 1. 允许不同的窗口宽度

取 [586 第 1 节](586-fejer-rows-with-composite-moduli.md) 的整数 $u\asymp N,r\asymp S,c=u r$，$(X,u)=1$，$T(c,X)$ 用共同光滑帽与素数分母。对 $1\le D\le F$，定义
$$
  W_{u,D}(y)=(1+D\|y/u\|)^{-2},\qquad
  \mathcal M_D(B)=\sum_{u,r}
       \sum_{\substack{X\bmod c,\ (X,u)=1\\ B\le (X,c)<2B}}
         W_{u,D}(A\bar X)\,|T(c,X)|^4 .
$$
$\|\cdot\|$ 表示到最近整数的距离，$\bar X$ 只模 $u$ 取逆。取 $1\le B\ll S$。沿用 $D_4=C^2(S H)^2$。则
$$
 \boxed{\displaystyle
       \frac{\mathcal M_D(B)}{D_4}
            \lesssim \frac1{B^2}+\frac S{N D}+\frac{S H}{N^2}.}    \tag{1}
$$
这时所有 $u,r$ 都在求和中。取 $D=J$ 时，586 的 $\Omega_u$ 由几何和公式至多是 $O(W_{u,J})$。因此该文 (1) 中 $(X,c)\ge A^{.0028}$ 的部分除以 $D_4$ 至多 $\lesssim A^{-.0056}$。第二项用 $\sigma-z-f=q-2z\le-.0174$，末项用 $\sigma+h-2z\le-.12698$。

## 2. 乘积同余

设 $b=(X,c)$，写 $r=b r_0,\ X=b Y$。确实 $b\mid r$，$(b,u)=1$，且 $Y$ 模 $u r_0$ 为单位。固定 $u,r_0,Y$，若 $u\nmid A$ 则
$$
   \sum_{\substack{B\le b<2B\\(b,u)=1}} W_{u,D}(A\overline{bY})
                                  \lesssim 1+B/D .                  \tag{2}
$$
取 $|t|\le u/2$ 代表 $A\overline{bY}$，则 $t\ne0$ 且
$$
                        b t\equiv A\bar Y\bmod u.
$$
在 $|t|\le 2^j u/D$ 上，非零整数 $b t$ 至多 $O(1+2^j B/D)$ 个，每个只付除数级个分解。取 $j=0$ 的中央区间及其外的倍区间，乘 $O(2^{-2j})$ 相加即得 (2)。若 $u$ 与 $A$ 有公因子而没有整除 $A$，上述计数仍成立。

对 $u\mid A$ 直接在原式取 $W_{u,D}\le1$。这样的 $u$ 只有除数级个。对每个 $c=u r$ 有
$$
                 \sum_{X\bmod c}|T(c,X)|^2\lesssim c S H.
$$
确实，频率 $a/s$ 模 $c$ 互异。两频率交叉相乘的差只有 $O(S H)<c$，故模 $c$ 相同必为有理数相同，进而由 $0<|a|<s$ 得标签相同。对非零 $X$ 再用 [585 式 (2)](585-mixed-moments-off-the-zero-class.md) 的 $|T|\lesssim S$。本类总费用除以 $D_4$ 至多 $\lesssim S C S^3 H/D_4=S/(N H)$，由 (1) 第二项支付。

## 3. 在合计公因子之前固定逆元和

$T(c,b Y)$ 等于 $T(u r_0,Y)$ 里删去 $s\mid b$ 的位置。因 $b\ll S$，每点改动至多 $\lesssim H$。把这个误差取四次方，按至多 $O(C^2)$ 个原位置合计，归一化费用 $\lesssim H^2/S^2$，由 (1) 末项支付。其余用 $(x+y)^4\le8(x^4+y^4)$ 后，便可先用 (2)。此处 $r_0\asymp S/B$，放到统一倍区间，不再依赖 $b$。

$u r_0\asymp C/B$ 的重数为除数级。对剩余的单位类四次矩分别用 [573 式 (1)](573-even-moments-for-integer-denominators.md) 和 585 式 (1)，得到本部分的费用
$$
 \begin{aligned}
   &\lesssim (1+B/D)(S H)^2
               \left(\frac{C^2}{B^2}
                         +\min\left(S^3 H,\frac{C S^2}B\right)\right),\\
   &\frac{\text{费用}}{D_4}
      \lesssim\left(\frac1B+\frac1D\right)
                    \left(\frac1B+\min\left(\frac{B S H}{N^2},\frac S N\right)\right) .
 \end{aligned}
$$
给第一个括号中的 $1/B$ 配较短单位类估计的 $B S H/N^2$，给 $1/D$ 配混合矩估计的 $S/N$，便得 (1)。这里同一既约点的所有 $b$ 共用一张表很重要。

[程序](check_587.py) 核对 26,078 个位置、2,072 个删除分母的情形、16,920 个乘积窗口及 74,474 个命中。[DivisorAveragesInInverseRows.lean](DivisorAveragesInInverseRows.lean) 检查 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_587.py`。解析估计待独立复核。
