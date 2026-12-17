# #478 Maaß 偶 Voronoi 极点中的原几何非首项：完整 m 的小原差/AP 付款

沿 [真实奇偶 Mellin 通道](2026-12-16-478-retained-r-maass-odd-voronoi-mid-ap-095.md) 的真实 #478 六坐标高左低 D 框与保留右列比较。仍是真 \(L=rr'st\) 四右新、原 \(q_*=aL,\ C_0=cL,\ c|a\)，所有原 AP 导子及 \(a|g\)、非零 h、右单位 k/m、β 双本原。这里只处理该文留下的 **β 的 δ=0 两个 Mellin 留数 × 最初同/异号 Kuznetsov 核的真实非首项**。在下列 raw/G 条件内覆盖全部实际 m 支撑，但 **不**支付几何首项乘 β 留数（双首项），也不说这些 raw 区域整体被估。其余已付奇通道/截留数后的偶积分及其 .095 截止保持原口径。

## 1. 两份原核各自的正确首项

使用 [Pascadi (3.18),(3.26)](https://arxiv.org/html/2404.04239#S3.SS3) 的原 \(x\asymp\mathsf Z\) 紧支撑测试核，\(t\) 是真 Maaß 谱参量、\(\tau=it\)，\(|\Re\tau|\le\theta=7/64\)。在 \(dx/x\) 积分以前的原核分别为
\[
 B_+(x,t)=\frac{\pi}{2i\sinh(\pi t)}
                  [J_{2it}(x)-J_{-2it}(x)],\qquad
 B_-(x,t)=\frac4\pi\cosh(\pi t)\,K_{2it}(x).
\]
它们是 **不同** 归一；在原异号 Fourier 系数中另外有 [10e20a8c §1] 的 \(\epsilon_f\)（从 \(\rho\) 到 \(\bar\rho\)）单位相位。此处不将该谱奇偶符号并成核常数。写
\(U_\tau(x)=(x/2)^{2\tau}/\Gamma(1+2\tau)\)。由 J/I 幂级数和 \(K_{2\tau}=(\pi/(2\sin 2\pi\tau))(I_{-2\tau}-I_{2\tau})\)，两核的确切首项
\[
 B_+^0=\frac{\pi}{2\sin\pi\tau}[U_\tau-U_{-\tau}],\qquad
 B_-^0=\frac{U_{-\tau}-U_\tau}{\sin\pi\tau}
                   =-\frac2\pi B_+^0 .
\]
在 \(\tau\to0\)，令 \(L_x=\log(x/2)+\gamma_{\rm E}\)，则 \(U_\tau-U_{-\tau}=4\tau L_x+O_x(\tau^3)\)，首项依次续为 \(2L_x,-(4/\pi)L_x\)。这符合 \(K_0\) 首项。各剩余 \(B_\pm^\sharp=B_\pm-B_\pm^0\) 在真实小 \(x\) 得 \(\ll_*x^{2-2\theta}\)：J/I 级数的下一次幂刚好多 \(x^2\)，归一化的固定次 \(x\partial_x\) 导数同界；在 \(\tau\) 零附近先将奇分子作差商，多至 \((1+|\log x|)\)；大实 t 的 Gamma 指数由相应双曲因子抵消，随后同实际光滑帽积分可按任意次分部求和取原小幂谱高。未给任一单首项在零谱参量处分开使用一个 \(1/t\) 上界。

对每个真实 \(\pm k,\pm n\) 项把 \(B_\pm=B_\pm^0+B_\pm^\sharp\) **线性**分解，不需要原四签名帽相同，不通过两种 Kloosterman 核的未加权相减取增益。β raw-n 表仍在 [10e20a8c §1] 精确 \(F_\delta\) 分解，每个 \(A_\pm\) 可只取相应 \(B_\pm^\sharp\) 或 \(B_\pm^0\)，另一个符号及实帽原样。由于原谱形状 \(x\asymp\mathsf Z\) 先是真几何紧块，分离归一化模式时小端 \(\mathsf Z^{2-2\theta}\) 在 remainder 上真实保留。原 \(\mathsf Z^2\asymp z K/(F S^2)\)，小 raw/G 条件涵盖界内；几何模式尾及固定倍数照既有框。没有另取会改变可见谱或 AP 支撑的测试。

## 2. β 留数的碰撞与真正 m 支撑

保持 [10e20a8c §2] 的第二真实导子 \(p q_*\)、变量 \(\upsilon=YM/(p q_*)\)、共同真实 \(F_0\) 的 Mellin 帽。先在**完整**原 β Voronoi 核上用右移 Mellin 线付 \(Y>T A^{o(1)}\) 尾，固定同一光滑可用窗口；然后才在这个实际窗口内拆 β 留数。纯幂未声称在 \(Y>T\) 自身快速衰减；因此此拆法不会额外引入原未出现的长 m。

令
\[
 D_F(u)=\frac{2\pi^{1-2u}\widehat F_{\rm Mel}(1-u)}
                    {\Gamma(1/2)\Gamma(1/2-u)} .
\]
处于 δ=0 边的两真实留数系数仍是
\(\Gamma(\tau) D_F(\tau)\upsilon^{-\tau}\) 和
\(\Gamma(-\tau) D_F(-\tau)\upsilon^{\tau}\)，乘原两个输出符号、真 h 相位和老谱归一。\(t\to0\) 必先合，变成
\(2D_F'(0)-2D_F(0)(\log\upsilon+\gamma_{\rm E})\)；该差商和 \(\Re\tau\) 界给 \(\ll_*(1+\upsilon^{-\theta})\)，含固定阶归一化导数。这里 \(D_F\) 对真实原 Bessel 权线性，所以若输入只取 \(B^\sharp\)，该上界还乘 \(\mathsf Z^{2-2\theta}\)。这是**第一**（原谱）小端与**第二**（β 留数）幂的真实不同来源。β 的 \(Q_rQ_s\) 本原单位投影、m 右单位以及真实 \(h\ne0\) 都在线性拆分的已有合法支撑中，未再放宽。

剩余双首项明确为 \(B_\pm^0\) 输入上述 \(F_0\) 帽、再乘两条 \(\Gamma(\pm\tau)D_F(\pm\tau)\upsilon^{\mp\tau}\)（签名及原谱奇偶按实式），在零点用各层联合极限；本稿不估其中任何符号。有时等号 \(B_-^0=-(2/\pi)B_+^0\) 可共用一个 x 幂表，但不意味原两权或两符号自动抵消。前稿的 δ=1/δ=0 积分付款仍是其原 .095 范围，不能因为本稿用了完整物理 m 而一并放宽这两个积分通道。

## 3. 全物理 m 的真实条件与预算

在每个真实 \(C_0=cL\) 对整 AP 用 [58e51872 §2] 的加性间距和原 \(D_1|Ak\) 旧还原，在 Maaß 端配 [10e20a8c §3] 的 fixed A 样本 G、Kim–Sarnak、一边 Hölder 加 α 四阶矩：相对真实幅度多 \(A^{\theta/2}(1+K^2/C_0)^{1/4}\ll_* A^{\theta/2}G^{1/2}\)。第二列仍 \(\sqrt{YR/D_2}\) 的真周期二范数，两个 Bessel 因子没有复用同一个小端。β Voronoi 前因子包含 \(\sqrt{Y/T}\) 后，在留数真实窗口 \(\sqrt{Y/T}(1+(Y/T)^{-\theta})\ll_*\!1\)。于是 β 代价 ≤\(H\sqrt z\)、第一 arch remainder 真 \( ((K/(FS^2))z)^{1-\theta}\)；\(K\lesssim_*G S^2\) 可在正幂中取上端。α 的第二 spacing 项相对最多 \(\sqrt G/(S\sqrt a)\)；原旧权 α 主项的 \(a^{-1/2}\) 计在求和，不能用“固定 g 的 a|g”回避组合后的 \(a\) 次幂。最终归一
\[
 \ll_*\frac{HS^2}{N} A^{\theta/2}
       z^{3/2-\theta}(G/F)^{1-\theta}G^{1/2}
       \begin{cases}
         1,&a=1,\\
         O(\sqrt G),&\text{同一分块的全部实际 }a .
       \end{cases}
\]
因此若 \(z^{3/2-\theta}(G/F)^{1-\theta}G^{1/2}\lesssim A^{-.057900}\) 可付 a=1；若用 \(G\) 替代 \(G^{1/2}\) 可付全部 a。逐真 64 角最坏 \(\max(h+2\sigma-\nu+\theta/2)=.0576105\)，相对 \(-.0002895\)。无需另切 Y。例 \(z\lesssim A^{-.052}\) 付 a=1、\(z\lesssim A^{-.062}\) 付所有 a，允许所有 G，分别最坏 \(-.0005865,-.00037725\)。这只是**原几何非首项 × β 首留数对**的结果；整 raw/G 块、双首项、剩余奇/偶积分外窗和 #478 总修正仍未估。


[Exact leading powers and correlated endpoint checker](check_478_maass_even_residues_nonleading_original_arch.py).
