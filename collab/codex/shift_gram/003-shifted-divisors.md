# 一枚真实素数与任意另一组除数系数

本篇的估计同时用于非零平移和反射。对 [052](../052-two-prime-divisor-weights.md) 的右权，它把带任意系数的模数上限推进到 \(X^{23/40-\epsilon}\)。这里不使用 GRH。谱输入及其来源见 [001](001-weighted-fixed-index.md) 和 [002](002-inverse-sum.md)。

## 1. 移位公式

固定 \(9/16\le\beta<23/40\)，令 \(\eta=(23/40-\beta)/4\)。取 \(X\) 充分大。设 \(J\subset[X^{111/256},2\sqrt X]\) 是一个实区间，端点任意开闭。令
\[
 H(y)=\sum_{\substack{b\in J\cap\mathbb P,\ e\le 2X^{1/16}\\be\mid y}}
             (\log b)\gamma_e,\qquad
 D(z)=\sum_{q\mid z,\ q\le 4X^\beta}\nu_q .
\]
所有除数正，系数为任意绝对值至多 1 的复数。令 \(0<|k|\le 2X\) 为整数，\(\sigma=\pm1\)，\(I\) 为任意连续整数段，段内 \(1\le y,\sigma y+k\le 2X\)。则
\[
 \boxed{\quad
 \sum_{y\in I} H(y)D(\sigma y+k)
 =\#I\sum_{\substack{b\in J\cap\mathbb P,\ e,q\\(be,q)\mid k}}
         \frac{(\log b)\gamma_e\nu_q}{[be,q]}
       +O_{\beta,\epsilon}(X^{1-\eta+\epsilon}) .\quad}             \tag{1}
\]
其中 \([v,w]\) 为最小公倍数。允许两列系数各有固定阶除数与对数包络，因其可用 \(X^{o(1)}\) 提出。主项的系数是相容同余在一个完整周期内的真实平均，允许两模数具有公因子。误差对 \(I,J,\sigma,k\) 一致。对权重中涉及两个变量的额外乘积截断，见第 4 节。

## 2. 预处理

下文省去 \(X^{o(1)}\)，即每步损失可取任意小的固定幂。对固定 \(r\le X^{O(1)}\)，
\[
 \sum_{q\ll X^\beta}\frac{(r,q)}q\ll\tau(r)\log(2X).
                                                                    \tag{2}
\]
这是用 \((r,q)\le\sum_{s\mid r,\,s\mid q}s\) 得到的。因此主项的绝对密度至多 \(X^{o(1)}\)。每个正整数对 \(y,\sigma y+k\) 上的系数乘积也至多 \(X^{o(1)}\)。

先只留 \((b,k)=1\)，再把素数的 \(\log b\) 换成在整个 \(J\) 上的 \(\Lambda(b)\)，仍限 \((b,k)=1\)。真项及主项的变化至多为
\(X^{1+o(1)}\sum_{b\ {\rm 改动}}1/b\)，由逐倍数计数和 (2) 得到。整除 \(k\) 的窗内素数只有 \(O(1)\) 枚。大于 \(X^{111/256}\) 的高次素数幂倒数和为 \(O(X^{-111/512+o(1)})\)，按幂次和倍区间计数即可。

写 \(g=\prod_{p\mid k}p^{v_p(e)}\)，只留 \(g\le X^\eta\)。这是全素数幂部分，不能在一般 \(e\) 上直接换成 \((e,k)\)。有
\[
 \sum_{\substack{g\mid |k|^\infty\\g>X^\eta}}g^{-1}
 \le X^{-\eta(1-\rho)}\prod_{p\mid k}(1-p^{-\rho})^{-1}
 \ll_\rho X^{-\eta(1-\rho)+o(1)}
\]
对任意小的固定 \(\rho>0\) 成立。由 \(g\mid y\) 及 (2) 可将两种代价都压到 \(X^{1-\eta+o(1)}\)。留下的 \(g\) 只有 \(X^{o(1)}\) 个。设
\[
 \delta=(be,q)\mid k,\quad e=g e_0,\quad
 (e_0,k)=1,\quad q=\delta w,\quad F=be/\delta=(g/\delta)e_0 b .
\]
不相容者无真项或主项。因 \((b,k)=1\)，必有 \(\delta\mid g\)。固定 \(g,\delta\mid(g,k)\) 后，精确的公因子筛选就是 \((F,w)=1\)，并无 \((F,\delta)=(w,\delta)=1\) 的额外条件。

若 \(I\) 长度不超过 \(4X^{1-\eta}\) 直接可得 (1)。其余情形将段指示在内部平滑，记为 \(\psi(y/X)\)，仅两端各长 \(O(X^{1-\eta})\) 发生变化，支撑仍保持两个实变量为正。可取 \(0\le\psi\le1\)，固定阶导数 \(O_j(X^{j\eta})\)，\(\int\psi=(\#I)/X+O(X^{-\eta})\)。真项和主项的改动都符合 (1)。保留正性避免把 \(0\) 当作普通的有少量除数的整数。

## 3. 剩余类与两种 Poisson 展开

以 \(B,E,Q\) 表示 \(b,e,q\) 的倍区间尺度，令 \(W=Q/\delta,\ P=BE,\ \mathcal L=\delta Fw\)，则 \(\mathcal L\asymp P W\)。对于相容的行，\(t=(\sigma y+k)/q\) 满足
\(t\equiv (k/\delta)\overline w\bmod F\)。置 \(a=k/\delta,\ \psi_1(x)=\psi(\sigma(x-k/X))\)，Poisson 公式给
\[
 \frac X{\mathcal L}\sum_{h\in\mathbb Z}
    \widehat\psi_1(h X/\mathcal L)\,{\rm e}(a h\overline w/F).       \tag{3}
\]
若改用 \(t=y/(be)\)，则 \(t\equiv-\sigma a\overline F\bmod w\)，给
\[
 \frac X{\mathcal L}\sum_{h\in\mathbb Z}
    \widehat\psi(h X/\mathcal L)\,{\rm e}(-\sigma a h\overline F/w).  \tag{4}
\]
两式的零频相同。合计零频并恢复被删项，得到 (1) 的主项和已支付的误差。因此以下估计仅针对 \(h\ne0\)。取任意小的固定 \(0<\xi<\eta/10\)。在固定的每个乘积盒中，把频率按
\[
            H=R\,PW/X,\qquad R=1,2,4,\ldots
\]
分段。第一段取 \(0<|h|\le H\)，以后每段取 \(H/2<|h|\le H\)，止于首个 \(R\ge X^{\eta+\xi}\)。若盒的尺度改变常数倍，可把 \(P\) 直接取为各分量尺度的积。因为 \(\widehat\psi_i(v)\ll_j(1+|v|/X^\eta)^{-j}\)，取 \(j\) 足够大使合计尾项 \(O_\xi(X^{-10})\)。这里 \(\psi_i\) 表示 \(\psi\) 或 \(\psi_1\)。若 \(H<1\) 本段为空。否则 \(W\gg X^{7/16-\eta-\xi}\)，所用的模数都为正幂尺度。

## 4. 分离 \(b\) 的素数对数

令 \(R_0=\lfloor X^{1/8}\rfloor\)，下标 \(s,\ell\) 分别表示限于 \(\le R_0,>R_0\)，\(*\) 是 Dirichlet 卷积，\(\mathbf1\) 为常数列。用 Vaughan 恒等式
\[
 \Lambda=\Lambda_s+\mu_s*\log-\mu_s*\Lambda_s*\mathbf1
                     +\Lambda_\ell*(\mu_\ell*\mathbf1).              \tag{5}
\]
由 \(\log=\Lambda*\mathbf1,\ \mu*\mathbf1=\mathbf1_{\{1\}}\) 直接展开可证。第一项在 \(J\) 内为零。把第二、三项写成 \(b=i m\)，其中 \(i\le R_0^2\)，\(m\) 的权分别为 \(\log m,1\)。最后一项两因子均 \(>R_0\)，在两个倍区间上把尺度较小者称为 \(i\)，于是 \(i\ll X^{1/4}\)。各列权均为 \(X^{o(1)}\)。在 \(i=X^{.075},X^{.15}\) 处额外切开，保留 \((i,k)=(m,k)=1\)。用 \(C,M_1\) 表示 \(i,m\) 尺度，\(B=C M_1\)。

除下节保留长列的情形外，\(im\in J\) 用两个整数前缀分离。这里给出避免端点损失的一种做法。若要判别 \(n\le T_0\)（\(T_0\) 为整数），取 \(T_0+1/2\)，用截断 Perron 积分
\[
 \frac1{2\pi i}\int_{\lambda-iX^{20}}^{\lambda+iX^{20}}
       \left(\frac{T_0+1/2}{n}\right)^s\frac{ds}{s},
       \qquad\lambda=1/\log(2X).
\]
对 \(1\le n,T_0\le X^2\) 误差 \(O(X^{-18})\)，由完整反演及尾部一次分部积分、\(|\log((T_0+1/2)/n)|\gg X^{-2}\) 得到。零前缀直接去掉。总绝对积分权 \(O(\log(2X))\)，\(n=im\) 时两因子分别只付常数。标签总数是固定小幂，故误差合计可略。相同论证允许固定个数的乘积区间，包括 \(be\) 的额外前缀，条件是在长自由列的情形，涉及该列的所有限制在固定其他变量后只切出固定个区间。系数 \(\gamma_e,\nu_q\) 不作任何光滑假设。

### 频率段上的分离费用

第 6 节使用 (3) 时，另需分离
\[
                    (PW/\mathcal L)\widehat\psi_1(hX/\mathcal L).
\]
在上面的每段，所需的乘积型分离绝对权至多 \(O(R^{-1/2})\)。为此，段指示的内部平滑取固定光滑核与略内缩的区间卷积，所以 \(\int|\psi_i'|\ll1\)。紧支一致有界，一次分部积分给
\[
        |\widehat\psi_i(t)|+|\widehat\psi_i'(t)|\ll (1+|t|)^{-1}.       \tag{6}
\]
当 \(R>1\) 时取 \(x=\log((|h|/H)PW/\mathcal L)\)，给 \(f(x)=\widehat\psi_1(\pm R\exp x)\) 乘一固定紧支光滑帽，在所用 \(x\) 的整个固定紧区间上等于 1。故 \(\|f\|_2\ll R^{-1}\)、\(\|f'\|_2\ll1\)。Fourier 反演的绝对积分由 Plancherel 和 Cauchy 控制为
\[
 \int|\widehat f(v)|\,dv
 \ll \sqrt R\big(\|f\|_2+R^{-1}\|f'\|_2\big)\ll R^{-1/2}.
\]
反演时 \({\rm e}(vx)\) 拆为 \(|h|,u,d,w\) 上模长为 1 的各个因子，而 \(PW/\mathcal L\) 本来就是常数倍的单列乘积。第一段 \(R=1\) 有 \(|h|/H\) 可能趋于 0，改在 \(x=\log(PW/\mathcal L)\) 上展开，保持 \(h/H\) 为参数。紧支和前两阶导数有一致常数界，故每个 Fourier 系数为 \(O((1+|v|)^{-2})\)，其对 \(h\) 的依赖并入内权。此处未假设 \(|h|\asymp H\) 对第一段成立。

## 5. 小因子配长自由列

若 \(i\le X^{.075}\)，必来自 (5) 的第二、三项。用 (4)，固定其余变量，\(m\) 遍历区间，\((m,kw)=1\)。先用分部求和提出 \(X/(PW)\)，光滑权和 \(\log m\) 仅损 \(X^{o(1)}\)，因为以 \(m/M_1\) 为自变量，(6) 给出零阶和一阶导数的一致常数界。在 \((m,k)=1\) 上展开 \(\sum_{r\mid(m,k)}\mu(r)\)。若 \((r,w)>1\) 该项为空。否则替换 \(m=r m'\)，逆元相位的其余乘子除 \(ah\) 外都是模 \(w\) 的单位。补全 \(m'\) 区间、用 Weil 界，得到
\[
 X^{o(1)}(1+M_1/W)\sqrt W\,(ah,w)^{1/2}.                             \tag{7}
\]
具体地，区间模 \(w\) 的 Fourier 系数除以 \(w\) 后绝对和为 \(O(M_1/W+\log(2w))\)，每个完备和至多
\(\tau(w)\sqrt w\,(ah,w)^{1/2}\)。参见 [Pascadi 引理 F 的 Weil–Ramanujan 界](https://arxiv.org/html/2404.04239#S3)。又
\(\sum_{w\asymp W}(ah,w)^{1/2}\ll W\tau(|ah|)\)，这里 \(ah\ne0\)。因此与总尺度 \(X\) 之比至多为
\[
 X^{o(1)}H\left(\frac{\sqrt W}{M_1}+\frac1{\sqrt W}\right)
 \ll R X^{o(1)}
   \left(X^{.075+1/16+3\beta/2-1}+X^{9/16+\beta/2-1}\right).          \tag{8}
\]
第一项括号内的指数为 \(-6\eta\)，第二项至多为 \(-3/20\)。由于 \(R\ll X^{\eta+\xi}\)，已达 (1) 的精度。

## 6. 较大因子

现在用 (3)。按下表分组使 \(ud=F\)，\(u\) 是保留在平方内的变量，尺度分别为 \(U,D\)。
\[
\begin{array}{c|cc|cc}
 i&u&d&U&D\\ \hline
 X^{.075}< i\le X^{.15} & i e_0&m(g/\delta)&C E/g&M_1g/\delta\\
 i>X^{.15} & i&m(e/\delta)&C&M_1 E/\delta
\end{array}
\]
即使 \(E/g\) 在常数范围也用实际尺度，改变至多常数倍。两行都有 \(P=\delta UD,\ (u,a)=1\)。除 \((ud,w)=1\) 以外，各列条件和权都可按上述分离归入单列，按乘积合并的重数至多为固定阶除数。第一行 \(U\ll X^{.2125}\)，且
\[
 H/U\ll R X^{.5-.075+\beta-1+\eta}=R X^{-3\eta}.
\]
这里 \(g\le X^\eta\) 已计入。第二行 \(U\ll X^{1/4}\)，且
\(H/U\ll R X^{9/16+\beta-1-.15}\le R X^{-3\eta}\)。两者均有 \(U\gg X^{.075}\)。

提出 \(X/(PW)\)，按第 4 节分离光滑权。内权只依赖 \(u,h\) 及固定的 Fourier 积分参数，其余权仅在 \(d,w\) 上。于是符合 [002 式 (2)](002-inverse-sum.md)，本段的费用至多为
\[
  X^{o(1)}\frac{X}{PW} R^{-1/2} UDW \sqrt R\,X^{-\eta+\xi}
           = X^{1-\eta+\xi+o(1)}/\delta .
\]
合计倍区间、\(g,\delta\) 及 Perron 权，再恢复预处理误差，取 \(\xi\) 和各处任意小损失充分小，得到 (1)。

## 7. 适用范围

关键是 \(k\ne0\)，无需它与整段模数互素。若 \(k=0\)，公因子可能包含任意大的 \(b\)，上面的预处理和非零指标估计均不适用。\(D(z)\) 允许任意 \(q\) 系数，但固定 \(q\) 后商 \(z/q\) 是不带权的整数。若该商还需为素数，则不能直接用 (1)。这是从右权的分布估计回到完整逐偶数目标时要保留的限制。
