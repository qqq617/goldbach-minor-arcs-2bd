# 本原方向中含指定大除数的列

## 1. 记号与目标

固定充分大实数 $Y$，$L=3+\log Y$，$1\le K\le(\log L)^3$ 为整数。对 $1\le k\le K$，取 [524](524-six-mobius-factors-in-a-fourth-power.md) 的集合 $\mathcal S\subset[S,2S]$，元素平方自由且 $\omega(s)\le k$。设
$$
       1\le H\le S\le Y,\qquad V=S/H,\qquad
               Y^{-12(K+1)}\le T\le Y^{12(K+1)} .
$$
$\phi_s$ 光滑，支在 $[-1,1]$，零至八阶导数模长至多 1。写
$$
 z_s(c,x)=\mathbf1_{(c,s)=1}
        \sum_{\substack{h\ne0\\(h,s)=1}}\phi_s(h/H)
                          \mathrm e_s(-h x\bar c).
$$
定义 $Z_r,N_d,B$ 如 524，使用 [520](520-a-fourier-sign-with-positive-ray-sums.md) 的本原方向、$P$ 和 $R_T$。置
$$
     \mathcal B_T=(T^2 V+S^4)(S H)^2,\qquad
     \|f\|_{T,4}=\left(\sum^*P(R_T)|f|^4\right)^{1/4}.
$$
本篇证明两个估计
$$
 \boxed{\begin{aligned}
   \sum^*(1+V R_T)^{-12}\left(\sum_s|z_s|\right)^4
        &\ll L^{O(K)}\mathcal B_T,\\
   \left\|\left(\sum_{\substack{d\mid r\\r>V}}|Z_r|^2\right)^{1/2}
                   \right\|_{T/d,4}
        &\ll L^{O(K)}\mathcal B_T^{1/4}/d
                   \qquad(1\le d\le V).
 \end{aligned}}                                                       \tag{1}
$$
所有 $O(K)$ 的常数绝对。第一行供方向权 $P_m$ 中的**大**除数修正使用，第二行供重合项及小除数修正使用。这里 $T/d$ 是两坐标同时缩小后的尺度。

每个频率都满足 $(h,s)=1$。对 $p\mid s$，中国剩余定理给出的局部相位是
$\mathrm e_p(-h\overline{s/p}\,x\bar c)$，在斜率上零均值。故四个两两互素的 $s$ 可对每组频率使用 [520 式 (3)](520-a-fourier-sign-with-positive-ray-sums.md)，再把频率加回。$s=1$ 只可能 $S=H=1$，此时 $\phi_s(\pm1)=0$，整列为零。后面会另作分解，去掉频率互素的限制。

## 2. 一个除数已固定时的点态计数

取 $c\ge1,\ (c,x)=1$。在 $c\le U,\ |x|\le U V,\ U\le2^jY^{12(K+1)}$ 的矩形上，$j\ge0$。写
$$
        E(c,x)=\mathbf1_{c=1}(1+|x|/V)^{-6},\qquad
        A_d(c,x)=\sum_{s:\ d\mid s}|z_s(c,x)|.
$$
则对 $1\le d\le 2S$，
$$
     A_d(c,x)\ll (L+j)^{O(K)}
                \left(H+\frac Sd+\frac{SH}d E(c,x)\right).          \tag{2}
$$
将 $(h,s)=1$ 展成 $a\mid s,\ a\mid h$ 的 Möbius 和，写 $h=a h'$。只取 $a\le H$。固定 $a$ 时补回 $h'=0$ 再作 Poisson，所付为
$$
     \ll 1+\frac H a
           \sum_{b:\ (s/a)\mid x-bc}(1+|b|/V)^{-6}
$$
因为 $(s/a)/(H/a)=s/H\asymp V$。只在 $(s,c)=1$ 上计。常数项合计 $\ll2^k S/d$。若 $x=bc$，本原性强制 $c=1,\ b=x$，合计 $\ll2^k SH E(c,x)/d$。

对于 $x-bc\ne0$，先固定 $a,b$。可选的 $s/a$ 是这个非零差的平方自由除数，至多有 $K$ 枚素因子。因 $|x-bc|\le U(V+|b|)$，选择数至多
$$
      (L+j)^{O(K)}(1+\log(2+|b|/V))^K.
$$
确实，素因子总数至多 $\log_2(2|x-bc|)$，再取至多 $K$ 个。最后一个对数幂可用 $(C K)^K(1+|b|/V)$ 放大，$C$ 是绝对常数。又 $d/(a,d)\mid s/a$，所以 $b$ 只能在模 $d/(a,d)$ 的一个类里。对 $b$ 的衰减权求和，剩余费用至多
$$
    (L+j)^{O(K)}
     \sum_{a\le H}\frac H a\left(1+\frac{V(a,d)}d\right)
          \ll (L+j)^{O(K)}(H+S/d) .
$$
这里可假定 $d$ 整除某个 $s$，因此 $\tau(d)\le2^k$，并用了 $\sum_{a\le H}(a,d)/a\le\tau(d)(1+\log H)$。这证明 (2)。

## 3. 合计

对 (1) 首行取 $U=2^j T/V$ 的矩形，按环带付 $O(2^{-12j})$。$U<1$ 时为空，否则最多 $O(U^2V)$ 个点。用 $d=1$ 的 (2) 和 $\sum^* E^4\ll V$，得
$$
          \ll L^{O(K)}\big((T/V)^2 V S^4+V(SH)^4\big)
                          \ll L^{O(K)}\mathcal B_T .
$$
对环带求和时，$(L+j)^{C K}\le L^{C K}\exp(C K j/L)$，所以常数可统一。

对 (1) 次行取 $U=2^jT/d$。先在 $c>1$ 用
$$
      \sum_{\substack{r>V\\d\mid r}}|Z_r|^2
           \le \max_{r>V} A_r\sum_{d\mid r}A_r
           \le \max_{r>V} A_r\cdot 2^k A_d
           \ll (L+j)^{O(K)}H S/d .
$$
因 $r>V$ 给 $S/r<H$，而 $d\le V$ 给 $H\le S/d$。对 $c=1$ 可在 (2) 的证明中把每个 $|z_s|$ 的**非负上界**分成普通部分和 $b=x$ 的一份。对普通部分仍按上式做。特殊部分在 $r$ 方向的二次范数至多一次范数，后者 $\ll 2^{2k}SH E(c,x)/d$。故第四次方的总费用
$$
        \ll L^{O(K)}\big((T/d)^2 V(SH/d)^2+V(SH/d)^4\big)
                        \ll L^{O(K)}\mathcal B_T/d^4 .
$$
两处均用 $V(SH)^2=S^3 H\le S^4$。这就得 (1)。

## 4. 复验

[程序](check_525.py) 核 10,190 个合数模 Fourier 频率、173 个频率投影、38,840 个同余位置及 6,564 组尺度。[LargeDivisorsOnPrimitiveRays.lean](LargeDivisorsOnPrimitiveRays.lean) 的 8 条局部定理核整除、整数方向、两种尺度和第四次方的代数。运行 `python -B -X utf8 collab/codex/check_525.py`。没有形式化 (1)。
