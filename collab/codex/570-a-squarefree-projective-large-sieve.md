# 平方自由水平的射影大筛

## 1. 结论

沿 [569](569-conditioning-on-common-projective-lines.md) 的全部约定。模数可以有任意大小的素因子，$\omega(q)\le k$。不要求不同模数互素。存在绝对常数 $C_0,C_1$，使任意 $1\le Q\le Y$，$T>0$ 和 $B\in{\rm SL}_2(\mathbb R)$ 都有
$$
 \boxed{\displaystyle
    \sum_{\mathcal U}P_T\left|\sum_{Q/2<q\le Q} f_q\right|^2
       \le C_0 k!(C_1\Lambda)^k (T^2+Q^2)\sum_q E_q(f_q),\qquad
          \Lambda=1+\sum_{p\le Y}1/p .}                            \tag{1}
$$
每个 $f_q$ 为逐坐标零均值的复函数。常数在
$k=o(\log Y/\log\log Y)$ 时是 $Y^{o(1)}$，在
$k=O(\log\log Y/\log\log\log Y)$ 时是固定对数幂。没有据此对任意含因子数的表宣称 $Y^{o(1)}$。对于素因子都在 $[S,2S]$ 的两素数积，[568](568-a-projective-sieve-on-product-spaces.md) 已给无损结果。

从 569 式 (1) 的 $\mathsf S(0)$ 开始归纳。下文系数常数 $B_i$ 只用到 $i<k$，$R_k$ 如 569 第 3 节。$Q<2$ 时只有模 1，以下取 $Q\ge2$。先在 $[R,e^\delta R]$ 一个小段估计，$R\asymp Q,\ 0<\delta\le.1$。将函数表限制于该段，取 $E(f),E(h)\le1$。$Z_T$ 表示 $\|X_1(f)\|_T^2$ 在这段单位球上的上确界。由 [567 式 (2)](567-primitive-directions-at-prime-level.md) 及有限次 Cauchy，$Z_T$ 有限。

## 2. 先指定两边的除数再排除共因子

记 $\mathcal A(f,h)=\sum_{(q,q')=1} f_q\overline{h_{q'}}$。由
$$
    \mathcal A(f,h)=X_1(f)\overline{X_1(h)}+
              \sum_{b>1}\mu(b)X_b(f)\overline{X_b(h)}
$$
及 569 式 (3) 的 $d=1$ 部分，后一个和乘 $P_T$，逐方向取绝对值再合计至多 $2 R_k L_T$。这里和以下对 $b$ 的和只计平方自由数。因此
$$
       \sum_{\mathcal U}P_T|\mathcal A(f,h)|\le Z_T+2R_k L_T .       \tag{2}
$$

对互素的平方自由 $d,e$，记 $f^{(e)}_q=f_q\mathbf1_{(q,e)=1}$，同样定义 $h^{(d)}$。有逐点等式
$$
 \mathcal A_{d,e}(f,h):=
   \sum_{\substack{(q,q')=1\\d\mid q,\ e\mid q'}} f_q\overline{h_{q'}}
    =\sum_{(b,de)=1}\mu(b)
                X_{bd}(f^{(e)})\,\overline{X_{be}(h^{(d)})}.        \tag{3}
$$
先排去跨边整除，即 $(q,e)>1$ 或 $(q',d)>1$ 的对。其余对的公因子均与 $de$ 互素，才可以在右边用 $bd,be$。遗漏两份交叉限制会在共用小素数时出错。

当 $de>1$ 时，(3) 给出如下合计界
$$
   \sum_{\substack{(d,e)=1\\de>1}}\sum_{\mathcal U}
          P_{T/(de)}|\mathcal A_{d,e}(f,h)|
             \ll R_k L_T+\sqrt{R_k L_T Z_T}.                       \tag{4}
$$
其中 $d,e$ 仍取平方自由。确实，$bd,be$ 均大于 1 时，Cauchy 及 569 式 (3) 使该项至多 $U_{b,d}(f,T)U_{b,e}(h,T)$。先对 $d,e$ 合计，再在 $b$ 上 Cauchy 即够。若 $bd=1$，则 $b=d=1,e>1$。第一份范数至多 $O(\sqrt{Z_T})$，因为 $P_{T/e}\ll P_T$ 且系数限制在同一单位球。第二份在 $e$ 上合计至多 $U_1(h,T)\le(2R_k L_T)^{1/2}$。$be=1$ 时交换两边。(4) 在每一对 $d,e$ 的两张函数表再乘逐模数的单位相位时仍成立，底表相同即可。

## 3. 两端同时吸收

令 $D=R^2/T$，$m=qq'$，$v=m/R^2$。在 $\mathcal A(f,f)$ 上逐项用 [567 式 (3)](567-primitive-directions-at-prime-level.md)，对偶长度为 $v D$。当 $(q,q')=1$ 时，$m$ 的每个除数唯一写成 $de,\ d\mid q,\ e\mid q'$。因此原侧以 $P_T$ 代替 $P_{m,T}$ 的合计误差由 (4) 控制。此处先合计同一 $d,e$，没有在每对 $q,q'$ 上先取绝对值。

对偶侧提出 $T/D$，非平凡除数部分的权为 $v^{-1} P_{vD/(de)}$。取固定光滑紧支 $\chi$ 在 $[0,2]$ 上为 1。对 $z=|Bu|de/D$ 令
$$
       K_z(w)=\chi(w)\frac{e^{-\delta w}P(z e^{-\delta w})}{P(z)} .
$$
由 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md)，$|\widehat K_z(\xi)|\ll (1+|\xi|)^{-2}$ 一致成立。反演到 $w=\log(v)/\delta$ 后，两张表分别变成
$f_q\mathrm e(\pm\xi\log(q/R)/\delta)$，因第二份有共轭，所得相位正好相加。(4) 用在 $D$ 上，积分后对偶非平凡除数部分至多
$$
            \ll (T/D)\big(R_k L_D+\sqrt{R_k L_D Z_D}\big).
$$
平凡除数部分以 $P_D$ 代替 $v^{-1}P_{vD}$ 用 $K_z-\chi$ 的变换，其界多出 $\delta$。用 (2)，总误差至多 $O(\delta)(T/D)(Z_D+2R_k L_D)$。这些隐常数独立于 $k,Y,\delta$。

补回原侧与对偶侧的共因子部分。对任意 $\eta>0$，先在两处平方根上用 Young 不等式，再取 $\delta$ 足够小，得到
$$
  \|X_1(f)\|_T^2+(T/D)\|X_1(f)\|_D^2
   \le \eta\big(Z_T+(T/D)Z_D\big)+O_\eta(R_k L_T).                  \tag{5}
$$
这里用了 $(T/D)L_D\asymp L_T$。取 $\eta=1/4$，用左端两项分别取上确界，相加吸收，便得 $Z_T\ll R_k L_T$。最后以固定次 Cauchy 合并各小段。至此有绝对 $C_*\ge1$ 使 $\mathsf S(k)$ 可以取 $B_k=C_* R_k$ 或更大的值。

## 4. 归纳常数

取 $C_0$ 足以覆盖基例，$C_1\ge10 C_*+5$。若对 $i<k$ 已取 $B_i=C_0 i!(C_1\Lambda)^i$，则
$$
    \frac{C_* R_k}{C_0 k!(C_1\Lambda)^k}
         = C_*\sum_{r=1}^k\frac{(5/C_1)^r}{r!}\le\tfrac12 .
$$
得到 (1)。第 1 节的两种增长范围直接由 $\log(k!)\le k\log k$ 和 569 的 $\Lambda$ 界给出。

[复算](check_570.py) 对 17,054 个 $(b,d,e)$ 组合核对 1,550 个 (3)，其中 172 个非零例子恰有一边指定真除数，另验 100 阶常数递推。[SquarefreeProjectiveLargeSieve.lean](SquarefreeProjectiveLargeSieve.lean) 检验 8 条局部代数结论。运行 `python -B -X utf8 collab/codex/check_570.py`。解析证明待独立复核。
