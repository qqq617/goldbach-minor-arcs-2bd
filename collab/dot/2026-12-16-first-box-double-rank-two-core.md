# 第一盒：全 primitive 核降到短逆元盒上的二阶 Kloosterman

沿用 [双补全](2026-12-16-first-box-double-reciprocal-completion.md) 和 [Mellin 缩减](2026-12-16-first-box-double-mellin-grh.md) 的 $Q=d s t$、$s,t$ 互异且皆与 $A$ 互素。取 $h,n$ 为模 $Q$ 的单位，$k=a t-b s$。定义 Mellin 投影 $\Pi_Q^{\rm prim}$ 为仅保留模 $Q$ 的在 $d,s,t$ 每一局部皆非主的特征。从双补全中删掉这部分以外的 Mellin 谱已有 Dirichlet GRH 下的固定幂估计；本篇只给保留部分的精确式。

## 1. 先投影，再安全补入两个零频

令 $w$ 取模 $Q$ 的单位。考虑
$$
  J_Q(w)= \sum_{a,b\ne0}\psi_s(a/H)\overline{\psi_t(b/H)}
                                  \operatorname{Kl}_{3,Q}(-w(a t-b s)).
$$
右边的三阶完整和也定义在非单位参数上。若 $a=0$，则 $s\mid k$；若 $b=0$，则 $t\mid k$。在这种局部因子上，单位 $w$ 的变化不影响核，该局部 Mellin 变换仅有主特征。故应用 $\Pi_Q^{\rm prim}$ 后，**两条频率都可补上零元而不作任何修正**。同理不用先限制 $(k,Q)=1$，因为任一局部 $k=0$ 会被投影杀掉。上述两个结论不是未投影的原和恒等式。

设 $x=w\,\overline{v r}$，$v,r$ 为打开三阶和后的两个单位求和变量。固定 $x\bmod Q$ 后，$v r=w\bar x$，对 $v$ 求和恰得
$$
               \sum_{v\bmod Q}^{*}\mathrm e_Q(v+w\bar x\bar v)
                       =\operatorname{Kl}_{2,Q}(w\bar x).
$$
剩下 $a,b$ 的相位是 $\mathrm e_{ds}(-a x)$ 与 $\mathrm e_{dt}(b x)$。分别 Poisson，定义
$$
 \begin{split}
   W_s(x)&=\sum_{j\in\mathbb Z}
      \widehat\psi_s\left(H\left(\frac{x}{ds}+j\right)\right),\\
   W_t(x)&=\sum_{j\in\mathbb Z}
      \widehat{\overline{\psi_t}}\left(H\left(-\frac{x}{dt}+j\right)\right).
 \end{split}
$$
由线性得到精确式
$$
 \boxed{\displaystyle
   (\Pi_Q^{\rm prim}J_Q)(A h n)
      =H^2 \sum_{x\bmod Q}^{*} W_s(x)W_t(x)
                    \operatorname{Kl}_{2,Q}^{\rm prim}(A h n\bar x).} \tag{1}
$$
$x$ 是单位，因为 $w,v,r$ 均为单位；反过来对任意单位 $x,v$ 有唯一 $r=w\bar x\bar v$。原 $-A$ 符号留在 $\mathrm e_{ds}(-a x)$ 和 $\mathrm e_{dt}(b x)$，故二阶核的参数为 $+A h n\bar x$。二阶核也保留相同的 primitive Mellin 投影。代回双补全后，$NR/(gQ^2)$、两个光滑 $h,n$ 权以及 $\mathrm e_g(h\bar{st})$ 原样保留，内 $x$ 和前只多 $H^2$。此处不对模 $Q$ 的各个核单独取绝对值。

## 2. 换成两个短坐标

令 $y_1=x\bmod ds,\ y_2=x\bmod dt$ 取居中代表，则 $y_1\equiv y_2\bmod d$，并一起唯一恢复 $x$。$\widehat\psi$ 的快速衰减把 (1) 截到 $|y_i|\le A^\epsilon d S/H$，误差为任意负幂。于是没有上一稿单帽或双常数端点：这些已经被 primitive 投影前的补零合法吸收。坐标可写为
$$
        y_2-y_1=d j,\quad |j|\lesssim A^\epsilon S/H,\qquad
        x=y_1+d s m=y_2+d t m',\quad s m-t m'=j .
$$
取 $x$ 的居中代表时 $|m|,|m'|\ll S$。这把原余式放在小行列式与二阶 Kloosterman 的联合和上，$A h n$ 是共同的整数乘积，$\bar x$ 仍与同一个 $(d,s,t)$ 相联。直接把 $x$ 当独立固定参数再用 Kuznetsov 不成立。

作为独立交叉核对，若先 Mellin，$\bar\chi_s(k)=\bar\chi_s(t)\bar\chi_s(a)$、$\bar\chi_t(k)=\bar\chi_t(-s)\bar\chi_t(b)$。在 $d$ 用 Gauss 打开 $\bar\chi_d(k)$ 付 $\tau_d(\chi_d)^{-1}$；在 $s,t$ 对 $a,b$ Poisson 分别给 $\tau_s(\bar\chi_s),\tau_t(\bar\chi_t)$。利用 $\tau_p(\chi_p)\tau_p(\bar\chi_p)=p\chi_p(-1)$，三个局部的 Gauss 三次幂都降为平方，正是 (1) 的二阶 primitive 核。该写法还显示两个短坐标的共模 $d$ 关系，不需诉诸连续近似。

## 3. 不能把二阶 primitive 核直接换成全核

对素数 $p$ 与单位参数，完整二阶核的主特征分量为 $1/(p-1)$：先对单位参数求和，内单位加法和为 $-1$，外单位加法和也为 $-1$。准确地，合模 primitive 核是 $\prod_{p\mid Q}(\operatorname{Kl}_{2,p}(z\,\overline{Q/p}^{\,2})-1/(p-1))$，每个局部都减去其主特征常数。未补零的原双频和中，非 primitive Mellin 部分已经可删；但**补到零元以后**，新增项恰好落在非 primitive 谱里。不能在 (1) 内先忘掉投影，再套原稿非 primitive 小量结论。若改用完整二阶核，必须同时恢复相应的中心扣除。

单位 $h,n$、短差商高 gcd 以及固定位置削条的前稿仍有效，但与 (1) 的交叉组合需各按其符号和投影证明，不能单靠对角矩范数。这里尚未证明不同右无序模数的有符号和；新式只把该目标化为明确的二阶谱形。

