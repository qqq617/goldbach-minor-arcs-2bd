# 八素数非零提升：固定行列式角的二次 Fourier 切片

沿 [短对偶表](2026-12-16-first-box-physical-schatten-dual-table.md) 与
[已付同提升角](2026-12-16-first-box-physical-schatten-same-lift.md)。
本注给**固定非零** \(d\) 的单角表，一个保持符号的二次矩重组。
二次矩中的四枚不同右素数，在完成频率 \(h=0\) 与 \(h=-d\) 两个压缩切片
以及逐个有界 \(h\) 得 \(O(S^2K A^{o(1)})\)。
这并不估计单角全能量或八素数迹：常规 \(h\) 长 \(V\)，目前逐个取绝对值
费 \(V\)。二次矩的右素数重叠未在本注另外估计。

## 1. 原物理角与无位移依赖的 Poisson

按两个右素数 \(p,q\sim S,\ p\ne q,\ p,q\nmid c\) 标角，
将实际方向吸收入 \(h_p,h_q\) 及帽的符号。原约束
\[
 ph_p\equiv qh_q\equiv X\bmod c,\qquad
              ph_p-qh_q=c d,\qquad X\text{ 为单位}.
\]
固定 \(0<|d|\ll A^\varepsilon S/H_0\)。在两尺度拆法中记
\(L=\max(L_p,L_q)\), \(K=LS\), \(V=S/L\)。
将 \(h_q=(p h_p-cd)/q\) 代入，对 \(h_p\) 在模 \(cq\) 的 CRT 进程
\(h_p\equiv X\bar p\bmod c,\ h_p\equiv c d\bar p\bmod q\) 直接 Poisson。
以实变量 \(t=Lh_p/c\)，两个 Schwartz 因子分别在
\((L_p/L)t,\ (L_q/L)(p/q)t-(L_q/q)d\) 取值（分别容许符号、共轭）。
故固定 \(d\) 单角正是
\[
 F_{d,c}(X)=\sum_{p,q}\frac{L_pL_q}{Lq}
       \sum_{n\in\mathbb Z} W_{p,q,c,d}(n/K)\,
                  e_c(nX\overline{pq})e_q(nd\bar p).           \tag{1}
\]
这里 \(W\) 是上述实 Schwartz 乘积的 Fourier 变换、兼有平滑
\(S/q\) 重标，含帽权；(1) 的 Poisson 主因子 \(L_pL_q/(Lq)\)
可提出 \(L_{\min}/S\) 后把 \(S/q\) 入 \(W\)。
CRT 外相位符号对应 \(\widehat f(\xi)=\int f(t)e(-t\xi)\,dt\)；
不存在先选最短 \(h_p\) 引入的分数位移因子。
当 \(|d|/V\) 允许任意小固定幂时，所用有限阶 Schwartz 半范数
可损任意小幂（每个有限阶常数按最终余量选择）。
完整整数提升的远尾可先照短表丢掉；以下使用未锐截的 (1)。

单位物理两侧常数补投影只留模 \(c=ur\) 的本原特征。
Gauss 变换后，除掉 \((L_{\min}/S)^2 c/\varphi(c)\) 的平方因子，
该角全 Frobenius 能量由 primitive multiplicative Parseval 控制。
为上界，可先对所有乘法特征，继而在 Parseval 的单位剩余类桶
加上所有非单位桶（都是非负平方），故无须在 \(n\) 加单位掩码：
\[
 \|\Pi_u F_{d,c}\Pi_r\|_F^2 \le
 c(L_{\min}/S)^2
 \sum_{b\bmod c}\left|
       \sum_{p,q}\sum_{n:\, n\overline{pq}=b(c)}
              W_{p,q,c,d}(n/K)e_q(n d\bar p)\right|^2 .         \tag{2}
\]
原 \(A\) 是全类的乘法置换，不影响这条估计。
这是对整能量的正性放宽，不能据此比较拆开后任一单个带符号切片
和 primitive 部分；下面只研究 (2) 的右侧展开。

## 2. 四枚互异右素数与双 Poisson

记 \(D=p q,\ D'=p' q',\ P=p p',\ Q=q q'\)。
取 (2) 的四枚不同右素数部分，桶碰撞即
\[
                             n D'-n' D=c a .
\]
在 \(q,q'\) 还原 \(n,n'\) 的局部值，两个 twist 的积精确变为
\(e_Q(c a d\bar P)\)：模 \(q\) 有 \(n\equiv c a\overline{p'q'}\)，
模 \(q'\) 有 \(n'\equiv -c a\overline{p q}\)，且第二相位共轭。
设 \(A_1=KS^2/c\)，按固定 \(a\) 再在
\(n\equiv c a\overline{D'}\bmod D\) 上 Poisson。
原约束给 \(n'=(nD'-ca)/D\)，于是 (2) 的四异部分（不含外因子）
精确为
\[
 \sum_{p,q,p',q'}^{\rm distinct}\frac KD
    \sum_{a,h\in\mathbb Z}\Omega_h(a/A_1)\,
           e_Q(c a d\bar P)\,e_D(h c a\overline{D'}),            \tag{3}
\]
其中
\[
 \Omega_h(w)=\int W_{p,q,c,d}(z)
     \overline{W_{p',q',c,d}\!\left(\tfrac{D'}D z-\tfrac{S^2}D w\right)}
                         e(-hKz/D)\,dz .
\]
所有需用的 \(w\) 导数 Schwartz，且任意阶衰减于 \(|h|K/D\)，
原因是 \(z\) 积分分部；各比率 \(p/S,q/S,p'/S,q'/S,C/c\)
仅在固定正紧集，\(|d|/V\) 的小伸缩允许吸收。
因此非小量的 \(h\) 满足 \(|h|\lesssim A^\varepsilon V\)。

再按完整 \(a\)-和 Poisson，统一外因子 \((K/D)A_1\asymp K^2/c\)，
短对偶整数记 \(\nu\)。其模数是两相位合并的 \(M\)，
有效范围 \(|\nu|\lesssim A^\varepsilon M/A_1\)；仅需光滑尾，
不更改原 \(W\)。其余频点按较高 Schwartz 阶吸收。

## 3. 两压缩切片与远离压缩的逐频界

若 \(h=0\)，\(M=Q=q q'\)，\(|\nu|\lesssim C/K\)，
\[
                         P\nu\equiv c d\bmod Q .
\]
给定 \(p,p'\) 与 \(\nu\)，非零 \(P\nu-cd\) 的除数级选择固定 \(Q\)
及其有序素分解（若为零则 \(p\mid cd\)，与 \(d\ne0\) 且
\(|d|<p\) 矛盾）。至多 \(\lesssim S^2 C/K\) 个包，乘 \(K^2/c\)
得 \(O(S^2K A^{o(1)})\)。

若 \(h=-d\)，模 \(q\) 的局部相位消失，\(M=p q'\)。
模 \(p\) 与 \(q'\) 分别是
\[
                   p'q\,\nu\equiv -cd\bmod p,\qquad
                   p'q\,\nu\equiv cd\bmod q' .
\]
比三模数的分子多出的 \(q\) 因子对应将 \(M\) 除以 \(q\)。
两差均非零：若 \(p'q\,\nu=\pm cd\)，则 \(p'\mid d\)，与
\(0<|d|<p'\) 矛盾。给定 \(p',q\) 及 \(\nu\)（仍至多 \(C/K\)），
\(p,q'\) 由除数级固定，同一预算。不能把此项用三模数的 CRT
并让 \(q\) 在零被除数里无条件出现。

其余 \(h\ne0,-d\) 有 \(M=p q q'\)，\(\nu\) 长至多 \(C S/K\)。
精细 CRT 给
\[
        p\mid p'\nu-c h,\qquad
        q\mid p'\nu-c(d+h),\qquad
        q'\mid p'\nu-c d .                                    \tag{4}
\]
所有三个被除数非零：若为零则 \(p'\) 整除 \(h,d+h,d\) 中所对应的
非零小者，而有效区间使其绝对值皆 \(<p'\)。
给定 \(p'\)（\(O(S)\) 个）与 \(\nu\)，三素数均除数级，
故**每个** \(h\) 仍 \(O(S^2K A^{o(1)})\)。
在 (3) 保留 h 符号之前，这些预算并不是可用来取全矩阵绝对值的闭合估计。
逐频取绝对值会给 \(S^2 K V\)，在正常两边尺度相比目标多
近乎 \(V\)（参考 \(S^3 K/N\)）。仍需对 (4) 的 \(h\) 加权总体作真符号估计，
或借四角的 \(d\)-相容性消掉这一损失。

有限核查
`check_first_box_physical_schatten_nonzero_lift_slices.py`
核两次 CRT 相位、两压缩局部模数和单位桶正性。

