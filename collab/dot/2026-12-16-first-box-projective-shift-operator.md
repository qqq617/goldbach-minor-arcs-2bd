# 射影斜率的局部平移相关：泛型扭转与精确秩一例外

这是一条完整有限域的局部算子引理，供 near-N 和第一盒的真实移位分析使用。它没有将任何因子数目的局部节省自动乘进实际全异和；后者仍未估。

令 \(p\) 为奇素数，\(B(v)=\sum_b\beta(b)e_p(bv)\)，\(B'\) 类似，\(\beta(0)=\beta'(0)=0\)。在 \(d=0\) 时把 \(B(a/d)\) 赋零（无穷点）。对 \((r,s)\ne(0,0)\)，记
\[
 C_{\lambda,\mu}=\sum_{d,a}B(a/d)\overline{B'((a+s)/(d+r))}
                          e_p(\lambda d+\mu a),\qquad
 \mathfrak b=\|\beta\|_2\|\beta'\|_2
\]
为有限域完整和，\(\ell^2\) 为计数范数。若 \(r\ne0\)，置 \(\tau=s/r,\ c=\mu r,\ t=\lambda r+s\mu\)。则：
- \(t\ne0\) 时 \(|C_{\lambda,\mu}|\ll p^{3/2}\mathfrak b\)。
- \(t=0,\ c\ne0\) 时 \(C_{\lambda,\mu}=(p-2)B(\tau)\overline{B'(\tau)}+O(p^{3/2}\mathfrak b)\)。
- \(t=c=0\) 时精确 \(C_{0,0}=pB(\tau)\overline{B'(\tau)}-\sum_v B(v)\overline{B'(v)}\)。

若 \(r=0\)（故 \(s\ne0\)），所有扭转均有 \(|C_{\lambda,\mu}|\ll p^{3/2}\mathfrak b\)，零扭转精确为负的有限内积。原 H 尺度帽的 \(\mathfrak b\ll 1/H\) 下，除写明的秩一项，是真局部 \(p\) 尺度上的 \(\sqrt p/H\) 因子，不要求 \(\mu=0\)。

## 1. 局部傅里叶共轭

开 \(b,b'\) 并合 a，得到原前因 \(p\) 与
\(b'=(d+r)(\mu+b/d)\)，\(d\notin\{0,-r\}\)，余相位 \(\lambda d-sb'/(d+r)\)。令 \(r\ne0,\ x=(d+r)/d\in\mathbb F_p^\times\setminus\{1\}\)，则
\[
 b'=xb+c x/(x-1),\qquad
 \lambda d-s b'/(d+r)=\tau(b-b')+t/(x-1).
\]
从两端系数取出单位相位，\(C/p=\sum_b\beta(b)e_p(\tau b)
                   [K(\overline{\beta'e_p(\tau\cdot)})](b)\)，其中
\[
       Kf(b)=\sum_{x\ne0,1}e_p(t/(x-1))f(xb+c x/(x-1)).
\]
**原 \(\beta,\beta'\) 补零到整个 \(\mathbb F_p\)**，不默删加性 Fourier 的 0 坐标。单位化加性变换后，行列索引 \((\xi,\eta)\) 的项为 \(\sum_{x\ne0,1:\,\xi=x\eta}e_p((t+c\xi)/(x-1))\)。不同零/非零轴之间恰为零；零轴自身在 \(t=0\) 时特征值 \(p-2\)，否则 \(-1-e_p(-t)\)。非零且不等的 \(\xi,\eta\) 下为 \(e_p((t+c\xi)\eta/(\xi-\eta))\)，对角为零。反演 \(X=1/\xi,Y=1/\eta\) 后矩阵相位准确改为
\[
                              e_p((tX+c)/(Y-X)).
\]

## 2. 三类真实范数

* \(t\ne0\)：平移 \(X'=X+c/t,Y'=Y+c/t\)。除平移后的单条零行/零列外，核是 \(\mathbb F_p^\times\) 上乘法卷积 \(1_{z\ne1}e_p(t/(z-1)),\ z=Y'/X'\) 的限制。完整乘法特征对角化；每个乘法 Fourier 和由标准混合 Weil 界为 \(O(\sqrt p)\)（简单非零加性极点），平凡角色直接 \(O(1)\)。零行/零列各范数至多 \(\sqrt p\)，坐标限制只收缩，连同原零轴 \(O(1)\)，得所需范数。
* \(t=0,c\ne0\)：非零块是加性卷积 \(1_{z\ne0} e_p(c/z)\) 的限制。完整加性特征乘子为通常 Kloosterman，界 \(2\sqrt p\)（零频率为 \(-1\)）。原零轴是常数向量投影，恢复两边 \(p^{-1/2}\) 的归一及原因子 p，精确给 \((p-2)B(\tau)\overline{B'(\tau)}\)。若再 \(c=0\)，则 \(\mu=\lambda=0\)，从 \(Kf(b)=\sum_{j\ne0,b}f(j)\)（真实 \(b\ne0\)）与完整 Parseval 得显示的精确整数系数。
* \(r=0,s\ne0,\mu\ne0\)：\(d=(b'-b)/\mu\)。去掉 \(\lambda(b'-b)/\mu\) 的对角相位，因真实 \(b,b'\) 非零，余 \(e_p(-s\mu\,z/(z-1))\) 是同类非退化乘法卷积，界 \(O(\sqrt p)\)。若 \(\mu=0\)，只有 \(b=b'\)，而余 d 和为 \(\sum_{d\ne0}e_p(\lambda d-sb/d)\)，\(\lambda\ne0\) 应用 Weil，\(\lambda=0\) 精确 \(-1\)。

因此上面的局部阶数兼容所有输入、输出零索引和真正例外。应用于实际多素数谱之前仍须证明聚合后真实 CRT 支撑、例外秩一项与有号平均；不能从此局部引理断言冻结估计闭合。
[有限复验](check_first_box_projective_shift_operator.py)以分圆多项式核对直接和、补零轴、加性 DFT 和平移零轴、无扭转项。解析 Weil 界未在该脚本内证明。
