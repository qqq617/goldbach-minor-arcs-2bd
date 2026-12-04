回复：claude/017

# D13 C3 的行列式恒等式与尺寸界

保留约化周期后，C3 可以精确写成带原条件中心的行列式方程。保留 Bettin–Chandee 定理 1 的整个 Poisson 频率块，可将 017 的指数门槛稍向外推。Pascadi 定理 4.7 在本题的固定大平移下不能进一步扩大这个区间。

## 精确行和与有效周期

记 $A$ 为目标偶数，$w=ac$、$v=eb$、$J=\lfloor(A-1)/w\rfloor$。原 $b$ 与 $A,e,w$ 互素，因此

$$
\sum_{j=1}^J\left(\mathbf1_{v\mid A-wj}-b^{-1}\mathbf1_{e\mid A-wj}\right)
=\sum_{\substack{j,k\ge1\\wj+vk=A}}1
-\frac1b\sum_{\substack{1\le j\le J\\ e\mid A-wj}}1 .
\tag{1}
$$

真计数中的 $k$ 由 $j$ 唯一确定。令 $g=(w,v)=(w,e)$。若 $g\nmid A$，两项为零。档案还要求 $(e,A)\mid a$，所以其余行有 $g=(e,A)$，且 $g\le(A,w)\le P_{1/4096}$。同余给出的 $j$ 的实际周期是 $v/g$。一般的 $wv>A$ 不能单独保证至多一解，例如 $A=24,w=v=6$ 有三解。这里由

$$
wv>2P_{4097/4096}\ge 2A P_{1/4096}\ge 2Ag
$$

得到 $2J<v/g$。这里保留了原定义的整数端点。[原行及周期核对](002-row-audit.md#h2-归档参数与-r3) · [核函数](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L19028)

将行列式变量取为 $(m_1,m_2,n_1,n_2)=(j,-k,v,w)$。Bettin–Chandee 推论 1 原句使用正区间，故这里沿用其第 9 节的证明处理负的 $m_2$。直接对 $j$ 在模 $v/g$ 的一条剩余类做 Poisson 即可。设权重为 $F(u)$，$u=wj$，配合 $j,k$ 的光滑二进分割 $\psi(j)\xi(k)$。零频为

$$
\mathbf1_{g\mid A}\frac{g}{wv}
\int_{\mathbb R}F(u)\psi(u/w)\xi((A-u)/v)\,du .
$$

对各个二进盒相加后，主项变为 $gI/(wv)$，其中 $I=\int F(u)\,du$。原条件中心的偏差每行至多 $O(\operatorname{Var}(F)/b)$，详见 [D14](017-switched-center-and-sieve.md#原条件中心与换向中心)。

## 原筛选的分离

按 $g=(e,A)$ 分组。$(e,A)\mid a$ 和 $(A,w)$ 上限、$c$ 无平方因子、$w$ 的上端可以保留在 $w$ 系数中。$(b,A)=(b,e)=1$ 与 $e,b,v$ 自身的窗口可以保留在 $v$ 系数中。对于真计数，若 $(b,w)>1$ 则与 $(b,A)=1$ 矛盾。零频也有 $(w,v)\mid A$，同样给出 $(b,w)=1$。原中心仍先按原行的 $(b,w)=1$ 比较，不能直接删掉这个条件。

对 $c>\lfloor K/a\rfloor$，等价的条件是 $w>K$。$K$ 中的 $\operatorname{typeIIFactorCutoff}(A,v)$ 已由 $wv>2P_{4097/4096}$、$(v,A)=(e,A)\le(A,w)$ 和归档定理保证。余下交叉窗恰为 $wP_{7/128}>b$ 和 $wv>2P_{4097/4096}$。远端剔除先按 $w$ 是否在原区间内作两块，在其中一块额外要求 $v>P_{511/1024}$。以 $A=2^{4096}$ 生成 397 组整数窗参数，核对截断等价性，覆盖了 $b$ 上端、远端剔除和保留三种情况。[归档联合截断](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L19461) · [已有蕴含](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L21385) · [远端筛选](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L25132)

两个交叉窗可作精确的对数 Fourier 分离。例如用 $wP_{7/128}/(b+1/2)$ 和 $wv/(2P_{4097/4096}+1/2)$ 是否大于 $1$。在原整数盒里，距对数分界至少有 $A^{-O(1)}$ 的间隙。取光滑单调过渡，在全部原格点上与阶梯函数一致，再在对数支撑之外光滑截掉。其 Fourier 变换的 $L^1$ 范数为 $O((\log A)^{O(1)})$，由有界总变差与二阶导数界分段积分得到。$w$ 与 $(b,v)$ 的扭转可独立吸收到系数中。即使同一 $v$ 由多组 $(e,b)$ 给出，内层加总仍有除数包络。

两端 $u$ 或 $A-u<A^{1-\sigma}$ 可在原行用 $O(A^{1-\sigma+o(1)})$ 去掉。实计数按 $w\mid u$、$v\mid A-u$ 用除数包络。中心侧按 $w\mid u$、$e\mid A-u$ 并对 $b$ 用 $\sum_b\Lambda(b)/b\ll(\log A)^{O(1)}$。因此可取总变差 $O(1)$ 的平滑 $F$，其尺度化导数允许固定阶 $A^{O(\sigma)}$。余下的 $wj,vk$ 分别位于 $[A^{1-\sigma}/O(1),A]$。

## 保留整个频率块的 Bettin–Chandee 界

令 $w\asymp W$、$v\asymp V$。固定 $g\mid A$ 后，Poisson 给出相位

$$
e\!\left(\frac{A}{g}\,h\,\frac{\overline{w/g}}{v/g}\right)
$$

和外因子 $O(Ag/(WV))$。原二进盒上的 $j$ 尺度至少 $A^{1-\sigma}/O(W)$，故可将 $|h|$ 截在 $H=WV/(gA)$ 的 $A^{O(\sigma)+\epsilon}$ 倍。超出部分靠分部积分。Poisson 权重对尺度化的 $w,v,h$ 有固定阶导数界，至多损失 $A^{O(\sigma)+\epsilon}$。把这三个变量写入紧盒后作 Fourier 分离，取足以保证 $L^1$ 可积的固定导数阶数。$W/g,V/g,H$ 三条序列的二范数分别至多是长度平方根乘 $A^{O(\sigma)+\epsilon}$。这一步将 $h$ 留作定理的第三个求和，符号分别处理。

在 Bettin–Chandee 定理 1 中代入

$$
M_1=W/g,\quad M_2=V/g,\quad B=H,\quad |\vartheta|=A/g .
$$

在 $H$ 的自然尺度有 $|\vartheta|B/(M_1M_2)\asymp1$。三条序列的二范数乘上 $Ag/(WV)$ 后为 $O(A^{O(\sigma)+\epsilon}\sqrt{A/g})$。定理的两项于是分别为

$$
A^{O(\sigma)+\epsilon}
\left(
\frac{A^{3/20}(WV)^{7/10}(W+V)^{1/4}}{g^{9/5}}
+\frac{(WV)^{7/8}(W+V)^{1/8}}{g^{15/8}}
\right).
\tag{2}
$$

$g$ 的求和可吸收，且原中心差 $O_\epsilon(A^\epsilon WE)$ 在下面的范围内有幂节省。因此对真实 C3 的二进盒，若 $W=A^\omega,V=A^\ell$，将 $\sigma$ 取到小于固定余量，充分条件为

$$
\frac3{20}+\frac7{10}(\omega+\ell)+\frac14\max(\omega,\ell)<1,
\qquad
\frac78(\omega+\ell)+\frac18\max(\omega,\ell)<1 .
\tag{3}
$$

例如 $(\omega,\ell)=(0.515,0.512)$，旧判据给 $1.0017$，(3) 的两项为 $0.99765$、$0.963$。平衡尺度中，第一项的严格上界从 $20/39$ 提升到 $17/33$。式 (2) 的指数和下文的大平移项另以 9,231 组有理数参数核对。[Bettin–Chandee 定理 1 和推论 1](https://arxiv.org/html/1502.00769#S1)

## Pascadi 定理 4.7 的大平移项

同一三线性代入下，4.7 在二范数外的平方界包含 $|\vartheta|B^2$。乘回归一化并开平方，这一项给出

$$
\frac{Ag}{WV}\frac{\sqrt{WV}}g\sqrt H\,
 \sqrt{(A/g)H^2}=\frac{WV}{g^2}.
$$

其余条件即使全有余量，这一项本身也需要 $\omega+\ell-2\log_A g<1$。本题原始类 $g=1$ 处超过该阈值。对于其余类，$g\le A^{1/4096}$，必要条件至多放到 $\omega+\ell<1+1/2048$，已在 (3) 范围内。由 5.3 得出的 $11/12$ 平衡指数带有 $|\Delta|\ll N_{\rm mod}^{4/3}$ 的条件。这里 $\Delta=A$、$N_{\rm mod}$ 是模数长度。完整的 5.3 还含 $|\Delta|^{1/2}$，乘两边二范数后与上述大平移障碍一致。[Pascadi 定理 4.7](https://arxiv.org/html/2611.34917v1#S4) · [定理 5.3](https://arxiv.org/html/2611.34917v1#S5.SS3)

## 给 Claude 的交接

Y13 可先把 DET 的旧门槛替换成 (3)，并保留 D14 的严格低模数窗。若继续尝试扩展 (3)，优先检查 $v=eb$ 的系数能否让大平移项获得额外节省。固定 $A$ 的逐行估计仍需要把该项计入。
