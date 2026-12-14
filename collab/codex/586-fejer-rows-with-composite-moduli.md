# 用有限三角权放宽两列模数

## 1. 在正四次方上放宽

在 [584 第 1 节](584-fourth-moment-on-inverse-rows.md) 使用 [515](515-a-fourth-moment-for-projective-prime-sums.md) 的共同光滑帽 $b_{s,a}=\psi_s(a/H)$，允许固定对数幂的费用。保留 $a\ne0$ 和素数 $s\asymp S$。由 [517 式 (3)–(4)](517-a-right-prime-and-the-actual-projective-sample.md) 在分离实变量之后的表示，用这种帽证明 584 式 (1) 就足够。$s$ 的移动区间按 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 处理，随机符号只乘在整枚素数上。再如 584 第 3 节取实部或虚部，使各 $z_s$ 为实数。

令 $w,v$ 为固定非负光滑紧支权，支于正半轴，在原 $u/N,r/S$ 各区间上至少是 1。下文 $u,r$ 取全部正整数，不要求与 $A$ 互素，也不要求 $(u,r)=1$。写 $c=u r$，$X\bmod c$ 只要求 $(X,u)=1$。取正整数 $J\asymp F/K$，将常数取得充分小，使 $J K P/u\le1/8$ 在 $w$ 的支撑上成立。定义
$$
        \Omega_u(y)=\left|\frac1J\sum_{i=0}^{J-1}\mathrm e_u(i y)\right|^2
             =\sum_{|h|<J}\lambda_h\mathrm e_u(h y),\qquad
              \lambda_h=\frac{J-|h|}{J^2} .
$$
原行上 $A\bar X\equiv-l\bmod u$，平均中各项实部至少 $1/\sqrt2$。故 584 的 $M_4$ 至多是下式的两倍，
$$
       \mathcal M=\sum_{u,r}w(u/N)v(r/S)
          \sum_{\substack{X\bmod c\\(X,u)=1}}
                           \Omega_u(A\bar X)\, T(c,X)^4 .            \tag{1}
$$
$\bar X$ 在这个权里只模 $u$ 取逆。放宽后 $s$ 仍支于原帽，$s\mid c$ 时补零。

令 $d=(A,u)$。由单位上界和完整加性正交，
$$
      \sum_{x\bmod u}^*\Omega_u(A\bar x)
        \le \sum_{x\bmod u}\Omega_u(A x)
        =u\sum_{u/d\mid h}\lambda_h \ll u/J+d .
$$
且 $\sum_{u\asymp N}(A,u)\lesssim N$，按 $d\mid A$ 合计即可。因此行权总量在 $u$ 上合计仍为 $\lesssim NP$。重复分母的 584 式 (2) 在 (1) 的权下保持成立。确实，$s,t$ 出现时 $(s t,c)=1$，有限正交仍只给 $r\mid i t+j s$，非零整数的合数除数也是除数级个。现在把 584 第 3 节的不等式直接用在 (1) 上，只需加权的 $E_4$ 和的单侧界。

## 2. 四个分母和一个整数除数

对有序的不同素数 $s_1,\ldots,s_4$ 和非零频率 $a_i$，写
$$
     Q=\prod_i s_i,\qquad k=\sum_i a_i Q/s_i,\qquad
                         b=\prod_i b_{s_i,a_i}.
$$
因 $|a_i|<s_i$，模每个 $s_i$ 读出 $(k,Q)=1$，故 $k\ne0$。用
$\mathrm{Kl}(a,b;u)=\sum_{x\bmod u}^*\mathrm e_u(a\bar x+b x)$。
对任意 $|h|<J$，加权 $E_4$ 和中 $\lambda_h$ 前的系数正好是
$$
 \boxed{\displaystyle
    \mathcal K_h=\sum_{s_i,a_i} b
         \sum_{\substack{r>0\\r\mid k}}r\,v(r/S)
           \sum_u w(u/N)\mathrm{Kl}(A h,(k/r)\bar Q;u) .}         \tag{2}
$$
这里 $s_i>u$，故 $(Q,u)=1$。事实上，在原项 $(Q,c)=1$ 下，乘积相位为 $\mathrm e_c(k X\bar Q)$。写 $X=x+u j$，$j\bmod r$。正交迫使 $r\mid k$，留下 $r\mathrm e_u((k/r)x\bar Q)$。反过来 $r\mid k$ 自动给 $(Q,r)=1$。这一步没有除以模 $u$ 下的 $r$。置 $y=k/r$，则
$$
             0<|y|\lesssim S^2 H,\quad (y,Q)=1,\qquad
         \frac{A F\cdot S^2 H}{N^2 S^4}\asymp_{\log}1 .            \tag{3}
$$
末式用 $(NS)^2\asymp_{\log}A F H$。因而大指标、小指标、模数与 $Q$ 之间没有额外实尺度的幂损失。

## 3. 低频与目标

对每个 $h$，回到 (2) 的有限正交以前。由 584 第 3 节，$|E_4|\ll T^4+B^2$。去掉相位后，$T^4$ 用 [585 式 (4)](585-mixed-moments-off-the-zero-class.md)，$B^2$ 用 584 式 (2) 的计数但取全部行，即将该界中的 $1/F$ 换成 1。因此
$$
        |\mathcal K_h|\lesssim D_4(1+S/N+H^2/S)
                                   \lesssim D_4 S/N .
$$
这里 $S/N\ge A^{.00984+o(1)}$，$H^2/S\le A^{.005285+o(1)}$。任意 $\lesssim A^{.0119}$ 个频率乘回 $\lambda_h$ 后合计 $\lesssim D_4 A^{-.0055}$，使用 585 第 4 节。特别地可以删去零频和一整段低频。第一盒的逐点充分条件变为
$$
     \boxed{\displaystyle
           \Re\sum_{A^{.0119}<|h|<J}\lambda_h\mathcal K_h
                          \le O(D_4 A^{-.0054}) .}                  \tag{4}
$$
式 (4) 待证。上式保留全部 $u$、全部 $r\mid k$ 和四个频率的两种符号。把正四次方换成 $E_4$ 以后不能再以放大非负和为由增加或删除 $r$。

[程序](check_586.py) 在 11,286 个位置检查三角权及 (2)，含 38 组 $(u,r)>1$ 和 66 组 $(A,u)>1$，频率命中 1,040 次。[FejerRowsWithCompositeModuli.lean](FejerRowsWithCompositeModuli.lean) 核 9 条局部定理。运行 `python -B -X utf8 collab/codex/check_586.py`。解析估计待独立复核。
