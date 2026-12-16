# 真倒数行的充分条件：重叠、实际零条与整数斜率

这是 [574](../codex/574-removing-repeated-sample-columns.md) 的实际
第一盒行支撑，不是整张矩阵的 Frobenius，也不是 D8。取
\(C=NS,\ P=N/F,\ \mathcal D=N^2S^3\)。
保留原帽共同模式，\(G_p=\widehat\Phi_p(-\cdot)\)，
\(\Phi_p(0)=0\)，两实际帽 \(H,H_0=H A^{-.0027}\)。
以下不要求 \(\Phi_p\) 非负，且共同帽/系数与物理位置无关。
真 \(u\sim N\) 为不整除 \(A\) 的素数，真正右素数
\(p\sim S\) 不整除 \(A\)。

## 1. 原线性到真正行上的有号四异

在真 \(c=ur\)，\(x_u=-\bar\ell\bmod u\) 的行只取
\(0<|\ell|\ll P\)，其数量 \(O(P)\)，因 \(P\ll u\) 互异。
另一轴 \(y_r\) 起初为单位；物理角自变量为
\(Z=A\,\mathrm{CRT}(x_u,y_r)\)。
原错位角 \(U_c=\sum_{p\ne q} T_p\overline{T_q}\)，
其中 \(T_p(c,Z)=\sum_a\Phi_p(a/H)e_c(a Z\bar p)\)，
\(p\mid c\) 时定义零。记行选取 \(R_u\)，左均值投影 \(J_u\)，
右去均值投影 \(\Pi_r\)（两个空间均在各自单位上）。

右 \(\Pi_r\) 在每一行收缩；对左常数项，
\[
 \|R_u J_u U_c\Pi_r\|_F^2
    =\frac{|R_u|}{u-1}\|J_u U_c\Pi_r\|_F^2
    \le \frac{|R_u|}{u-1}\|U_c\|_F^2 .
\]
因此 \(\|R_u(I-J_u)U_c\Pi_r\|_F^2\) 由
\(2\|R_u U_c\|_F^2+2|R_u|\|U_c\|_F^2/(u-1)\) 控制。
对原 [574(2)](../codex/574-removing-repeated-sample-columns.md)
删重复列的 \(E_c^\circ\)，保留该行支撑和
\(\sum_c\|E_c^\circ\|_F^2\lesssim CN\)，每个支撑点权模长至多 1。
故所需行二次阈值 \(\mathcal D^2/(CN)=N^2S^5\)。
已有真单位全矩阵第四矩给 \(\sum_c\|U_c\|_F^2\lesssim C^2(SH)^2\)，
左均值行费用相对不超过 \(H^2/(SF)\)，属固定负幂。

可用**非负完整行平方**扩大：真 \(r\sim S\) 可改为共同非负
紧支 \(w(r/S)\ge1\) 的整数 \(r>0\)，先在每一行将 \(y\)
完整化。因此物理行直接写
\[
         X=X_0+u j,\qquad X_0\equiv-A\bar\ell\bmod u,\qquad j\bmod r.
                                                               \tag{1}
\]
它在原真 \(u,r\) 与 CRT 表同一行；对新增 \(r\)（甚至 \(u\mid r\)）
也是 \(X\bmod ur\) 真剩余类，\((\ell,j)\) 注入，\(X\ne0\bmod ur\)，
而不假设所有 \(X\) 是单位。只有在这一辅助非负行平方的放大后
才展开签名项；没有在已有有号项里独立任意增补 \(y\)。
若还保留原只取任意有限子集的行权，先以全行的非负总平方覆盖；
下文的解析化用共同全行权。整个 \(c\) 标签 \(ur\) 的重数为除数级。

**原真 \(y=0\) 条。** 在原 \(r\) 为素数时加入 \(X\bmod r=0\)
只添 \(X=r X'\)，\(X'\equiv -A\bar\ell\bar r \bmod u\) 是单位，
对固定 \(u,r\)，\(\ell\mapsto X'\) 注入。
此时 \(T_p(ur,X)=T_p(u,X')\)，此表中依旧排除 \(p=r\)。
对每个固定 \(r\) 排除的是同一素数子表；可直接用
[#573(1)](../codex/573-even-moments-for-integer-denominators.md) 的
\(m=1\) 以及 \(|T|\lesssim S\)。
该点态界由 Poisson 后 \(p h=X'+u b\) 且 \(0<X'<u\) 的
非零整数除数锁，\(|b|\) 的两实际帽包络总长 \(O(S/H)\)
（第二个长包络的幅值 \(H_0/H\)）；和模仍 \(\ll S\)。
因此固定 \(r\) 的第四色矩至多 \(S^2(N^2+SH)SH\lesssim N^2 S^3H\)。
乘 \(O(S)\) 个 \(r\)，相对 \(N^2S^5\) 只需 \(H/S\)。
四异有号条可先用同一个四色选择，再用四个颜色各自的该第四矩
作 Hölder；有覆盖全部 \(U\) 的正条界（同素数平方由下面的
点态界）。整数 \(r\) 时若 \(u\mid r\) 这一条为空；
否则同样只删固定 \(r\) 的素因子并有注入。没有把它混称为加性零桶。

**右重叠。** 在 (1) 的 \(X\ne0\) 类上，
\(\sum_p|T_p|\lesssim S,\ \max_p |T_p|\ll H\)，故
\(\sum_p|T_p|^2\lesssim SH\)。具体 \(p h=X+c b\) 的 \(p\) 除数锁
由短 \(G_p(Hh/c)\) 得到；\(0<X<c\) 确保所有被除数非零；
求 \(b\) 的共同包络幅度和 \(\ll V\)。对真 \(c\) 的
单位行及新增 \(c\) 的非零行均合法。
同一右素数出现两次的四槽布局，含相邻和交叉及其共轭方向，选
三个独立颜色（共享角色用一色、另两角色不同色），用同一
染色精确重现每个布局后再取期望。共享和的绝对值
由 \(\sum_p|T_p|^2\) 控制，即使它是 \(T_p^2\)
而非 \(|T_p|^2\)；其余两色留实际和后用 Cauchy，
再用全体第四矩。原真单位行有体积 \(\ll C P S\)，
一共享全费用 \(\lesssim (SH)^2 C\sqrt{CPS}\)，
相对阈值 \(H^2/(S\sqrt F)\)。
整数 \(r\) 非零扩大用 [585(1)](../codex/585-mixed-moments-off-the-zero-class.md)
给全矩阵第四矩的 \(1+S/N\) 因子（平方根进入本式），
相对仍 \((1+S/N)^{1/2}H^2/(S\sqrt F)\)。
两枚重复只可能同乘积、同序或逆序；直接
\(\sum_{p,q}|T_p|^2|T_q|^2\le(\sum_p|T_p|^2)^2\)
给 \(H^2/(SF)\)。
角落上真单位一共享、扩大一共享、两共享和零条的最大指数分别为
\(-.0085825,-.003515,-.02245,-.14745\)。
因此只剩 (1) 的**四右素数互异有号平方**；不存在完全 Frobenius
的正重叠障碍，却不能移植完全加性 \(X\) 的已证非整数剪切界。

## 2. 完成一轴后的确切双格

下文只处理扩大的 \(r\) 权 \(w(r/S)\)、真 \(u\) 和 (1)，
保留原 \(r\) 与四右素数互素掩码。写
\(D=pq,\ D'=p'q',\ Q=DD'=M p',\,M=p q q'\)。
用 [固定提升式](2026-12-16-first-box-physical-schatten-nonzero-lift-slices.md)
的 \(W_{d,p,q}\)，但 \(d,e\) 必须都保留所有整数。
完成 \(j\) 得
\[
 nD'-n'D=r a,\qquad
 e_{ur}\bigl(X_0(n\bar D-n'\overline{D'})\bigr)
      =e_u(-A a\,\overline{\ell Q}).
\]
这并不需要 \((u,r)=1\)。
继之按 \(n\bmod pq\) 完成，频率 \(h\)，局部
\(R=(h,h+d,e)\)，\(a\) 尺度 \(HM/r\)。
三因子 \(rH^2/(qq'),H/p,HM/r\) 积为 \(H^4\)。
四素数互异且原 \(r\) 为单位时，真正分母等价于 \((a,Q)=1\)。
它在完整 \(d,e\) 中由原短非零原频率自动成立。

对 \(r=\epsilon r_0,\ a=t a_0\) 做两个完整包含排除，\(\epsilon,t\mid Q\)。
\(a_0\) Poisson（外因变 \(H^4/t\)）后的 \(\nu\) 满足
\[
 \nu\equiv u r t R\bar p'\pmod M,\qquad
 \nu\equiv -A t\,\overline{\ell p'}\pmod u ,
\]
变换权 \(\widehat\Omega_{h,d,e}(-H\nu/(u r t))\)。
令 \(g=(\epsilon t,M),\,M_0=M/g\)，任选 \(z_0\equiv0\bmod g\)
且 \(z_0\equiv-A t\,\overline{\ell p'}\bmod u\) 的整数，
\(\nu=z_0+u g v\)。则
\(v\equiv(\epsilon t/g)r_0 R\bar p'-(z_0/g)\bar u\pmod{M_0}\)。
对 \(r_0,v\) Poisson 后，双对偶 \(j,k\) 与该移位的相位
跟 \(v\) 实积分平移合并：
\[
 e_{M_0}(-k(z_0/g)\bar u)\ e(k z_0/(uM))
             =e_u(k z_0\bar M)=e_u(-A t k\,\overline{\ell Q}).
\]
余积分 \(\Omega(k r t/(H M))\) 与
\(r t/(H g)\)；结合格密度 \(g/M\)、\(dr_0=dr/\epsilon\)
及 \(H^4/t\)，得 \(H^3/(\epsilon M)\) 的原外因。
归一 \(K=t k,\ X=p'jg/\epsilon\)，精确的 \((\epsilon,t)\)
双门相消同 [真正分母短壳](2026-12-16-first-box-physical-nonzero-lift-primitive-shell.md) §2：
实际外素数波 \(1_{p'\mid X}-1/p'\)，和三个中心门
\(1_{v\mid X+K R_v}-1/v\)，外加 \((K,Q)=1\)。
全部移位只留 \(e_u(-A K\,\overline{\ell Q})\)，与删除表的
\((\epsilon,t)\) 位无关。完整三腿再 Poisson 付 \(H^{-3}\)，
实 \(r\)-因子恰为
\[
  \frac1M\int r w(r/S)
           e\!\left(-\frac rM(X/p'+K t'/H)\right)dr
\]
乘上三 \(Z_v\) 与 \(\overline{G_{p'}(t')}\) 和上述
mod-\(u\) 相位。尺度 \(|K|\ll HS^2\)，
\(X+Kp't'/H\) 宽 \(S^3\)。相较完全 \(X\) 二次表，
这不是同一个面积或同一外系数。
完整外素数 \(-1/p'\) 和仍为零：
\(p'\mid\epsilon\) 在原整数侧迫 \(n'=p' j\)，完整
\(e\)-Poisson 留 \(\Phi_{p'}(0)=0\)；额外 mod-\(u\) 因子
独立 \(e\)，见 [完整整数斜率表](2026-12-16-first-box-physical-complete-integer-slope-scalar.md)。
此整体抵消必须在划分 \(K,X\) 子支之前。

## 3. 真倒数行的整数斜率支付

正外素数支的整数斜率 \(X=mK\) 迫 \(p'\mid m\)
（因为 \(p'\nmid K\)）。与完整整数斜率表相同：
移 \(t'\) 后完整 \(m\)-Poisson 返回第四原频率，再
Fourier 反演 \(r\) 在 \(r=B/K>0\) 取值。
设
\[
 B=Q(a_p/p-a_q/q+a_{q'}/q'-a'/p')\ne0,\quad
 F({\bf a})=\Phi_p(a_p/H)\overline{\Phi_q(a_q/H)}
          \Phi_{q'}(a_{q'}/H)\overline{\Phi_{p'}(a'/H)}
\]
（符号随两角一致）；因各枚素数模下只余其一个短非零频率，
\(B\) 为非零整数且 \((B,Q)=1\)。
最终每原频率的整数斜率因子**恰**为
\[
 \sum_{\substack{K B>0\\ (K,Q)=1}} \frac{|B|}{K^2}
       w\!\left(\frac{|B|}{S|K|}\right)
                       e_u(-A K\,\overline{\ell Q}).                \tag{2}
\]
直接用 \(F\) 的有界性；不需要完整二维零标量证明用的正实帽，
也没在物理零条扣两次。反演可先有限 \(K\) 后放开；
\(w\) 紧支使回到 (2) 后只有有限 \(K\)。

令 \(L=|B|/S\)，\(\phi(t)=t^{-2}w(1/t)\) 支于正紧区间。
对 \((K,Q)=1\) 作 \(\delta\mid Q\) 包含排除，写
\(K=\operatorname{sgn}(B)\delta j\), \(j>0\)。
若 \(\delta\) 含至少三素数，此支**本来为空**，
因 \(|K|\ll H S^2\ll S^3\)；尤其 \(\delta\ne Q\)。
其余支普通整数 Poisson 精确为 \(S/\delta\) 乘
\[
 \sum_{\substack{\gamma\in\mathbb Z\\
        \ell Q\gamma\equiv A\,\operatorname{sgn}(B)\delta\ (u)}}
    \widehat\phi\!\left(\frac{L\gamma}{\delta u}\right).
\]
\(\gamma=0\) 不可行。对固定 \(\ell,\gamma,Q,\delta\)，
真 \(u\) 是非零整数
\(\ell Q\gamma-A\,\operatorname{sgn}(B)\delta\) 的因子；
非零性由取 \(v\mid Q/\delta\) 而 \(v\nmid A\)。
因此不先逐 \(u\) 用 Weil，在全部模数一起数。
在 \(|\gamma|\le G=N\delta/L\) 及衰减倍区间，
\(\sum_{u,\ell,\gamma}|\widehat\phi(L\gamma/(\delta u))|
       \lesssim P G\)，允许小幂。
若 \(G<1\) 无零项，从 \(|\gamma|\ge1\) 的 Schwartz 尾开始
更小；非空原 \(K\) 支亦有 \(L\gg\delta\)，故 \(G\ll N\)。
固定原四频率后，合所有这些 \(u,\ell\) 的成本至多
\[
                (S/\delta) P (N\delta/L)
                 =PN S^2/|B|.
\]
若 \(0<|B|\asymp B_*\)，固定 \(B\) 及第一有序素数对 \(D=pq\)、
两短频率定 \(n=a_p q-a_q p\)（\(n\) 为 \(D\) 单位）。
由 \(B\equiv nD'\bmod D\) 唯一钉住 \(D'\bmod D\)，
\(D'\asymp D\) 只有 \(O(1)\) 代表；素数分解与余数字的短恢复
也只有有界重数。因此每 \(B\) 的原四频率至多 \(O(S^2H^2)\)
个，倍区间至多 \(O(B_* S^2H^2)\)。
乘上述 \(PN S^2/B_*\) 并合有限 \(\delta\) 角色（及对数壳），
(2) 的全行整数斜率 \(\lesssim P N S^4 H^2\)。
相对原二次阈值 \(N^2S^5\) 即 \(H^2/(SF)\le A^{-.02245+o(1)}\)。

只剩真正倒数行的四异有号非整数支
\(X/K\notin\mathbb Z,\ p'\mid X,\ (K,Q)=1\)，带
\(e_u(-A K\,\overline{\ell Q})\)。完全 \(X\) 的非整数稀疏
切除和原线性 \(d\le A^{.121}\) 都不自动转入此表。
此独立充分条件未解决冻结问题或 D8。

`check_first_box_inverse_rows.py` 核重复 \(u\mid r\) 行完成、
带重叠 \((\epsilon,t)\) 的局部门及真正行相位、原四频率分子
恢复和各角端点。

