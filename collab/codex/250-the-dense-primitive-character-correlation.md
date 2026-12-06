# 三个特征均为本原时，哪些联合项还需抵消

固定 [247 式 (2)](247-reciprocal-phases-of-the-two-sampling-primes.md) 的偶数、假设和分块。在每块的模数 \(q=\lambda^m,\ (q,A)=1\) 上记 \(\Phi=\varphi(q)\)。把 [249 式 (1)](249-sampling-characters-across-the-actual-prime-pairs.md) 左右两组都取满所得的系数记作 \(d_{p,b}(\psi),g_{p,b}(\omega)\)。也就是分别将 \(U_p(d)\psi(d)\) 与 \(W_b(g)\omega(g)\) 在原来的两个进程类内求和。给定 \(D>0\)，取满足 249 式 (5) 的集合（可包含各外层素数模数的全部实特征），记
\[
    d^\sharp_{p,b}(\psi)=d_{p,b}(\psi)-d^{\mathcal X}_{p,b}(\psi),
    \qquad
    g^\sharp_{p,b}(\omega)=g_{p,b}(\omega)-g^{\mathcal Y}_{p,b}(\omega).
\]
以下两枚特征 \(\psi,\omega\) 都在共同的模 \(q\) 上。对每对 \(p,b\)，另可任意指定一个特征对集合 \(\mathcal E_{p,b}\)。把它看作左侧 \(\psi\) 与右侧 \(\omega\) 间的二分图。若每个左、右顶点的度数分别最多为 \(K_1,K_2\)，该集合在本块的带符号贡献满足
\[
 \left|\text{来自 }\mathcal E_{p,b}\text{ 的块内总和（含 }L^2\text{）}\right|
       \ll L^2\sqrt{K_1K_2/q}\, A .                                 \tag{1}
\]
这里 \(K_1,K_2\) 对块内各行取共同上界。特别可取每点度数 \(\le q^{1/2-\epsilon}\)，其中 \(0<\epsilon<1/2\) 固定。即使关系随素数对变化，也只费 \(O_\epsilon(A^{1-c_\epsilon})\)，\(c_\epsilon>0\)。例如 \(\omega=\psi\) 的全部项可同时删去。

## 先对单位分子求和

在 247 式 (2) 中展开 \(D,H\) 的模 \(q\) 加性相位。已有的因子是
\(\psi(v\bar b)\omega(v\bar p)\)。对全部单位 \(v\) 乘 \({\rm e}_q(-vA\overline{pb})\) 求和，得
\[
 \sum_v^{*}(\psi\omega)(v){\rm e}_q(-vA\overline{pb})
    =\overline{\psi\omega}(-A)\,(\psi\omega)(pb)\,\tau(\psi\omega).
\]
乘回 \(\psi(\bar b)\omega(\bar p)\)，留下 \(\psi(p)\omega(b)\)。这一步精确处理了不同素数对所见的频率平移。置
\[
 C_q(\psi,\omega;A)
  =\frac{\tau(\bar\psi)\tau(\bar\omega)\tau(\psi\omega)
                                     \overline{\psi\omega}(-A)}{\Phi^3}.
                                                                         \tag{2}
\]
只有 \(\psi,\omega,\psi\omega\) 全部本原时系数才非零，此时其模长为 \(q^{3/2}/\Phi^3\)。为核对 Gauss 和的模长，对本原 \(\psi\) 考察 \(\sum_w^*\psi(w){\rm e}_q(vw)\)。当 \(\lambda\mid v\) 时，同一类 \(w\bmod q/\lambda\) 上对核群 \(1+(q/\lambda)\mathbb Z\bmod q\) 求和为零。其余 \(v\) 的和均为 \(\bar\psi(v)\tau(\psi)\)。对所有 \(v\) 用加性 Parseval 即得 \(|\tau(\psi)|=\sqrt q\)。对非本原特征，在单位 \(v\) 上改为先加同一类的加性相位，也得零。

为证 (1)，先对真列用模 \(q\) 的乘法正交。在同一行，\(d_0-bk\) 彼此模 \(q\) 不同，且左列非零时是单位，右侧的 \(g_0+pk\) 同理。因此
\[
  \sum_{\psi\bmod q}|d_{p,b}(\psi)|^2
       =\Phi\sum_{k<N}|F_{p,b}(k)|^2 ,
 \qquad
  \sum_{\omega\bmod q}|g_{p,b}(\omega)|^2
       =\Phi\sum_{k<N}|G_{p,b}(k)|^2 .                              \tag{3}
\]
对本原特征求和，并合计素数对，两个右端各为 \(O(\Phi A)\)。删过的两列也满足这个界，由 249 式 (2)、(3)、(5) 和三角不等式即得。对每条边用 Cauchy，边上重复使用每个左、右系数最多 \(K_1,K_2\) 次，再对 \(p,b\) 用 Cauchy。乘以 (2) 的模长及 \(L^2\)，得到 (1)。由于 \(\Phi/q=1-1/\lambda\ge 2/3,\ q\gg A^{.0865}\)，块的对数个数可吸收到固定幂节省中。

## 同时删去短幂关系

给定 \(0<\delta<1/4\)，可以一次删去所有满足下式的联合项，
\[
      \psi^i=\omega^j\quad\text{对某组 }1\le |i|,|j|
                       \le K=\lfloor q^{1/4-\delta}\rfloor .          \tag{3a}
\]
固定 \(\psi,i,j\)，在阶 \(\Phi\) 的循环特征群内至多有 \((|j|,\Phi)\) 个 \(\omega\)。又
\(\sum_{j\le K}(j,\Phi)=\sum_{d\mid\Phi,\,d\le K}\varphi(d)\lfloor K/d\rfloor\le K\tau(\Phi)\)。
所以每个左顶点的度数至多 \(4K^2\tau(\Phi)\)，右顶点用 \(i\) 计数有同一界。对充分大的 \(q\)，这小于 \(q^{1/2-\delta}\)，故适用 (1)。同时，每个被保留的 \(\psi,\omega,\psi\omega\) 的阶都是 \(q/\lambda\) 的倍数，因为模奇素数幂的循环特征群中，本原特征相对生成元的指数与 \(\lambda\) 互素。

## 每个原偶数上留下的显式和

取上述固定 \(\epsilon\) 及任意满足度数限制的 \(\mathcal E_{p,b}\)。例如可选择 (3a) 的全部关系，并在 \(d^\sharp,g^\sharp\) 中只留乘法阶 \(>A^{.4445-\delta}\) 的外层特征。用 [248 式 (1)、(1a)](248-wider-sets-of-frequencies-on-the-original-grid.md) 还可在原网格上预先扣掉新窗。用 \(S_{\rm out}\) 表示 246 原窗外和时，本轮结论为
\[
 \boxed{\displaystyle
 S_{\rm out}(A)
  =L^2\operatorname{Re}\sum_{\rm 块}\sum_{p,b}
   \sum_{\substack{\psi,\omega,\psi\omega\bmod q\ {\rm 均本原}\\
                    (\psi,\omega)\notin\mathcal E_{p,b}}}
     C_q(\psi,\omega;A)\,\psi(p)\omega(b)\,
            d^\sharp_{p,b}(\psi) g^\sharp_{p,b}(\omega)
       +O_{D,\epsilon}(AL^{-D}).}                                    \tag{4}
\]
这也给出 242 的 \(\mathcal H(A)\)，再加上 246 式 (4) 的 \(O_D(D_A+AL^{-D}+A^{1-c'})\) 即可。原左素数条件和右侧两种标记的符号都在 \(d^\sharp,g^\sharp\) 的定义中。

对任一本原 \(\psi\)，仍有 \(\Phi(1-2/\lambda)\) 个 \(\omega\) 使 \(\omega,\psi\omega\) 同为本原。因为在阶 \(\lambda\) 的核群上只需排除平凡限制及 \(\bar\psi\) 的限制。故仅靠 (1) 的度数界无法覆盖这些项。回到 247 式 (2)，真实对角 \(pd+bg=A\) 的每一项恰把外相位抵成 1。对 (4) 内剩余特征对连同真实取样系数，在每个例外偶数上证明带符号总和为 \(o(A)\)，仍是缺口。[有限复算](check_247_250.py)
