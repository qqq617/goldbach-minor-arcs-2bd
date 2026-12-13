# 四素数余项的放大判据

## 1. 判据

沿用 [440](440-projecting-at-the-entire-right-modulus-before-dilation.md) 的全部算术假设、参数和记号，$\lambda$ 是短积各槽的指数下界。取 $\sigma\le .43$，本篇的 $h=2q+f-1$，以下用代表点指数，实际尺度容许一致 $o(1)$。取某个固定的放大指数 $\alpha>0$，写
$$
 \begin{gathered}
      u=f-\alpha,\quad h_1=h+\alpha,\quad r=\sigma+\alpha-h,\quad
        \theta=7/64,\quad\omega=9/16,\\
  B_0(h)=\max(0,(10\sigma-27h)/134,(20\sigma-67h)/134),\\
  B_1(h,u)=\max\bigg(0,\ (2+2\theta)\alpha-h,\ 2\alpha-\omega r,\
        \frac{h_1+5u+10r-5\sigma}{6},\
        \frac{h_1+2u+4r-2\sigma}{3}
              -\left(\frac{1+u}{2}-2\sigma\right)_+\bigg).
 \end{gathered}                                                      \tag{1}
$$
这里 $B_0,B_1$ 都是指数函数，不再表示模数尺度。要求 [440 式 (1)](440-projecting-at-the-entire-right-modulus-before-dilation.md) 及
$$
 \begin{gathered}
   3\alpha<h,\qquad h+\alpha<\sigma,\qquad
            2\theta(\sigma+h)<h,\\
   2f+h-\sigma-\alpha<0,\qquad
            2h+\alpha-q<0,\qquad
    1.25 f+2h-q+.25-\sigma/2-\alpha/4<0,\\
   q+f+1.5\sigma-1+(.25+f/4-\sigma)_++ B_0(h)<0,\\
   q+f+1.5\sigma-1+(.25+u/4-\sigma)_++ B_1(h,u)/2<0 .
 \end{gathered}                                                      \tag{2}
$$
各严格不等式要求统一固定余量。则在 [439](439-keeping-both-dilation-primes-inside-the-spectral-square.md)、[440](440-projecting-at-the-entire-right-modulus-before-dilation.md)、[295 式 (3)](295-two-cusp-product.md) 和 [301 式 (1)](301-the-difference-with-variable-hecke-divisor.md) 的书面输入下，有 **440 式 (2)**，允许任意右内列的除数幂包络。不同于 [437](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 的特定盒，在这里不必先把右内列换成一枚素数。

## 2. 处理随位置改变的放大集合

只须证 440 式 (3)。设 $\delta\le Z$，$\xi=\log_A\delta\in[0,\alpha+\varepsilon_0]$，$g\asymp G\ll F_1/\delta$。记
$$
        C'=C/\delta,\quad D'=C'/S,\quad H'=H/\delta,\quad
        H'_1=P H',\qquad F_*=F/(P\delta).
$$
有 $C'^2\asymp_{\log} A F_* H'_1$。439 的参数对应的指数依次为
$$
  \log_A(H',H'_1,F_*,P S/H',C')
       =(h-\xi,h_1-\xi,u-\xi,r+\xi,q+f-\xi)+o(1).                 \tag{3}
$$
$2\alpha<f$ 给 $F_*>1$ 固定幂；取 $\varepsilon_0$ 足够小，则由 (2) 的第一行有 $P^2<H',\ H'_1<S$，且 $2\theta(\sigma+h_1-\xi)<h_1-\xi$。$F_*<S$ 由 $f<\lambda\le\sigma$。因此 [439 式 (1)](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 满足。

对固定 $g$，$\mathcal A$ 中整除 $g$ 的素数只有常数个，先每个单独成组。余下在 $\mathcal A$ 的有序下标中分为 $O(\log A)$ 个二分树节点。在 (3) 对应的内和上按组 Cauchy，付对数幂。在每个层次所用的节点来自共同的不交族 $\mathcal I$，且每个 $g$ 实际使用 $O(\log A)$ 个节点。整除 $g$ 的单元素另用一层，只会出现相同放大素数。这里的分组在 [440 第 5 节](440-projecting-at-the-entire-right-modulus-before-dilation.md) 通过期望得到对所有共同权的 (3) **之后**进行。因而这里不再有取决于 $c,d$ 的放大集合。

照 [437 第 2–4 节](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 对每组的非负平方展开。两份标记为 $s,t$，频率为 $n,n'$，有 $\delta g\mid s-t$，相异时每对 $s,t$ 只有除数个 $g$。由 $H'_1<S$，零差只在 $s=t,\ n=n'$。$n$ 的表示数至多除数级。相对 $\mathcal D_{\delta,G}=C'D'S^2/G$，这一项及 $d$ 补全后非零差的 $j=0$ 分别至多
$$
            \lesssim G^2 H'_1/S,\qquad \lesssim G (H'_1)^2/C'.
$$
取 $G=F_*$，指数是 (2) 第二行前两项分别再减 $3\xi,2\xi$。$s=t,\ j\ne0$ 时用 437 式 (7)，将其中的 $F_1,H_1,C$ 换成 $F_*,H'_1,C'$，$A$ 保持不变。由 $\sigma\le.43$，$\sqrt{A F_*}/S$ 有正指数，故得到 (2) 第二行最后一项再减 $13\xi/4$。

## 3. 异素数交叉项

当 $s\ne t$，把 $n=a h_0,\ n'=b h'_0$ 的同一枚放大素数的部分另取。按 437 式 (8) 的第二种证明用 301，每个固定 $a$ 以 $a A$ 为大指标，$F_*,H'$ 为原参数。每个 $g$ 的组两两不交，故某个指定 $a$ 在每个位置至多一次。相对费用为
$$
   \lesssim\frac{F_* S^{3/2}H'_1}{C'}
      (1+\sqrt{A P F_*}/S^2)^{1/2}\, A^{B_0(h-\xi)+o(1)} .          \tag{4}
$$
因为 $10\sigma-27(h-\xi)+40(\sigma/4-h+\xi)_+$ 的正部除以 134 恰是 $B_0(h-\xi)$。对不同的 $a,b$，对每个树层使用 439 式 (4)，所付相对费用至多
$$
   \lesssim\frac{F_* S^{3/2}H'_1}{C'}
      (1+\sqrt{A F_*}/S^2)^{1/2}\,A^{B_1(h-\xi,u-\xi)/2+o(1)}.      \tag{5}
$$
这里在 (1) 的 $B_1$ 中用 $h-\xi$ 重算 $h_1,r$。两式均由 $G(F_*/G)^\theta\ll F_*$ 得到。(5) 使用有符号的 $k=n t-n' s$，没有预先将它按正负各取绝对值。补全权对 $k$ 无依赖。

在 (4)–(5) 中，第一因子的指数为 $q+f+1.5\sigma-1-\xi$，开方部分均随 $\xi$ 不增。而
$$
      B_0(h-\xi)\le B_0(h)+\xi/2,\qquad
      B_1(h-\xi,u-\xi)\le B_1(h,u)+\xi .                            \tag{6}
$$
后一式的五个分量最多分别增加 $0,\xi,0,2\xi/3,5\xi/6$。故两式都在 (2) 之内。取各次小幂损失的总和小于固定余量，得到 440 式 (3)，从而完成判据。

## 4. 保留原整数窗口

在 [437 式 (11)](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 剩下的每个整格，保持 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 的原始左槽、排列、$\log v,\log b,\mu(e)$ 和中心。按 [418 第 1 节](418-direct-choices-and-divisor-windows-for-four-primes.md) 取两枚或三枚左素数为 $U$，标记任一枚。取 $l=b,t=e$ 或 $l=be,t=1$，即
$$
         (\rho,f)=(\eta,\nu-\pi)
                        \quad\text{或}\quad(0,\nu-q).
$$
$\lambda=.1336$ 即可，$b$ 的重数和右侧权均由除数包络覆盖。对数可分部求和，原穿界和整数端点不改。将有一个选择使 440 式 (1) 和本篇 (2) 每条严格不等式均有至少 $.0001$ 余量的整格删去，余下原和记为 $\mathcal H_4^{(441)}$。为使定义有限，可规定只试
$$
                   \alpha=\max(.0002,\,2f+h-\sigma+.0002).          \tag{7}
$$
以下采用这个规定，另要求 $\alpha\ge.0001$。在本篇及历次删格的解析输入下
$$
           \boxed{\displaystyle
           I(A)=2\mathcal H_4^{(441)}(A)+O(A L^{-1/2}) .}             \tag{8}
$$
这是逐格的书面规约，尚须证明余式为 $o(A)$。例如在 $(.23,.23,.23,.31;.5,.0625)$，直接取 $U=P_x W,\ s=P_x,\ l=b,\ t=e$，(7) 给 $.0152$，不用限定 $e$ 的因子。

## 5. 复算范围

[DilationCriterion.lean](DilationCriterion.lean) 的五条局部定理核对 (6)、三项初始费用和 $\xi\le\alpha$ 的尺度比较；多出的 $\varepsilon_0$ 由严格余量容纳。[check_441.py](check_441.py) 用有理数计算 418 的两组诊断样本。平衡点 (7) 对应 (2) 后五项分别为 $-.0002,-.2173,-.0513,-.0225,-.0263$。

| 种子 | 418 直接通过 | 441 新增通过 | 两者皆未过 |
|---|---:|---:|---:|
| 31 | 4879 | 67 | 54 |
| 47 | 4881 | 62 | 57 |

两组各 5000 个，沿用 418 的抽样筛选。所列数字与真实余式所占质量没有已证的比例关系。例 $(.156,.267,.287,.290;.5,.0625)$、$(.1445,.1466,.3040,.4049;.4981,.0592)$ 均未通过，不据此断言它们不能由其他方法覆盖。
