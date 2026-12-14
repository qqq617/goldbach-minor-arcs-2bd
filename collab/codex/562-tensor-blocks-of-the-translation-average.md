# 短平移平均在一个素因子上的矩阵块

## 1. 局部矩阵

设 $p>2$ 为素数。以 $\mathbb Z/p$ 作行列下标，包括零。定义
$$
     H_p(v)_{a,b}=\frac1p\sum_{\substack{x\bmod p\\1+v x\ne0}}
              \mathrm e_p\!\left(a x-b\frac{x}{1+v x}\right),
 \qquad
     D_p(a,j)=\frac1p\sum_{y\bmod p}^{*}\mathrm e_p(a\bar y+j y).
$$
$H_p(0)$ 是恒等矩阵。若 $p\nmid v$，用 $t=1+v x$ 得
$$
        H_p(v)_{a,b}
           =\mathrm e_p(-(a+b)\bar v)\,D_p(b\bar v,a\bar v).
$$
因此固定 $v$、$a b\ne0$ 时单项界为 $2/\sqrt p$。本篇要用的是**先取平移平均**再估一个矩阵块。

设 $P_0$ 是所有元素均为 $1/p$ 的秩一投影。直接由正交得
$$
 \boxed{\begin{aligned}
      D_pD_p^*&=I-P_0,\\
      H_p(v)&=P_0+D_p\,{\rm diag}_{j\bmod p}(\mathrm e_p(j v))D_p^* .
 \end{aligned}}                                                     \tag{1}
$$
第二式将 $x=0$ 单独提出，其余用 $y=\bar x$，另一个倒数坐标是 $y+v\ne0$。展开右边时 $j$ 的正交恰选出这两个坐标。取 $v=0$ 就给首式。特别地，若将 $p^{-1/2}$ 倍全 1 列放到 $D_p$ 的左边，所得 $p\times(p+1)$ 矩阵 $B_p$ 满足 $B_p B_p^*=I$。所以任意有限复系数 $c_v$ 都有
$$
          \left\|\sum_v c_v H_p(v)\right\|_{\rm op}
                 \le\max_{j\bmod p}\left|\sum_v c_v\mathrm e_p(jv)\right| .
                                                                    \tag{2}
$$
这里 $\|\ \|_{\rm op}$ 对计数二范数。压缩时第一列的相位为 1，已经被 $j=0$ 包含。

## 2. 允许任意实频率的平移平均

设 $\lambda_i\ge0,\ \sum_i\lambda_i=1$，在其整数支集内模 $p$ 无重数。令
$$
       \kappa=\sum_i\lambda_i^2,\qquad
         F(t)=\left|\sum_i\lambda_i e(i t)\right|^2 .
$$
对任意实 $\alpha$，$\sum_{j\bmod p}F(\alpha+j/p)=p\kappa$，且 $1/p\le\kappa$。由 (1)，若 $a,b\ne0\bmod p$，有
$$
 \begin{aligned}
  \sum_{i,k}\lambda_i\lambda_k e((k-i)\alpha) H_p(k-i)_{a,b}
   &=\frac{F(\alpha)}p+
          \sum_{j\bmod p}D_p(a,j)\overline{D_p(b,j)}F(\alpha+j/p).
 \end{aligned}
$$
由[素模 Kloosterman 和的 Weil 界](https://users.renyi.hu/~gharcos/weil.pdf#page=1) 得 $|D_p(a,j)|\le2/\sqrt p$，$j=0$ 时由 $D_p(a,0)=-1/p$ 直接成立。因此右边模长至多
$$
                 1/p+(4/p)p\kappa\le5\kappa .
$$
删去 $i=k$ 只多 $\kappa$，故
$$
       \boxed{\displaystyle
        \left|\sum_{i\ne k}\lambda_i\lambda_k e((k-i)\alpha)
                         H_p(k-i)_{a,b}\right|\le6\kappa .}          \tag{3}
$$
平均中 $a,b$ 保持固定。频率 $\alpha$ 不必和 $p$ 有关。

## 3. 放回两个素因子

取 [561](561-deleting-additive-classes-at-both-primes.md) 的 $r=d e$，这里 $d,e$ 分别为 $u,r_0$，也可交换。定义 $H_r(v)$ 同第 1 节，要求 $1+v x$ 为模 $r$ 单位。对模 $r$ 频率 $w$ 取局部坐标
$$
       (w_d,w_e)=(w\bar e\bmod d,\ w\bar d\bmod e).
$$
由中国剩余定理，
$H_r(v)_{w,t}=H_d(v)_{w_d,t_d}H_e(v)_{w_e,t_e}$。取
$$
         \mathcal M_r=\sum_{i\ne k}\lambda_{r,i}\lambda_{r,k}H_r(k-i),
                  \qquad\kappa_r=\sum_i\lambda_{r,i}^2 ,
$$
权如 [560 第 2 节](560-short-translations-of-the-centered-square.md)，有 $2P<\min(d,e)$。固定 $w_d=a,\ t_d=b$，把剩下的 $w_e,t_e$ 当成一个矩阵的行列。若 $a b\ne0\bmod d$，
$$
      \boxed{\displaystyle
             \|(\mathcal M_r)_{a,b}\|_{\rm op}\le6\kappa_r.}        \tag{4}
$$
确实用 (2) 于 $e$ 这一侧后，每项是 (3) 的 $\alpha=j/e$。删去部分 $w_e$ 行、$t_e$ 列也不增加范数。此处控制的是整块在二范数下的作用，不能在取平均之前对其内部元素逐个取绝对值。

最后取 $\nu_r$ 为 561 的 Fourier 系数，将其在 $\mathcal W_r$ 外置零。由反演并用 $V_r$ 为实函数，
$$
    \sum_{i\ne k}\lambda_{r,i}\lambda_{r,k}K_r^{\mathcal W}(k-i)
                 =r\sum_{w,t}\nu_r(w)\overline{\nu_r(t)}
                                                   (\mathcal M_r)_{w,t}.
                                                                    \tag{5}
$$
$P_0$ 来自 $x=0$，在 (1) 和 (5) 中始终保留。若取 $1\le i\le\lfloor P\rfloor$ 等权，(4) 的量级为 $1/P$，中心指数 $-.2625$。这将用于删去局部频率间的一批关系。

## 4. 复验

[程序](check_562.py) 核 8,909 个局部和、653 个 Gram 元素、2,208 个带实频率的平均及 4,100 次中国剩余分解。最大绝对误差低于 $10^{-14}$。[TensorBlocksOfTheTranslationAverage.lean](TensorBlocksOfTheTranslationAverage.lean) 核 8 个局部命题。运行 `python -B -X utf8 collab/codex/check_562.py`。Weil 界、正交和算子范数步骤为书面输入，(5) 的整体节省未证。
