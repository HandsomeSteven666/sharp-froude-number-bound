# The Sharp Froude Number Bound for Two-Dimensional Irrotational Solitary Gravity Waves

**二维无旋孤立重力波的弗劳德数最优上界**

Xiuzhi Yang

## 全部正则波与全部独立极端波的计算机辅助全局比较

日期：2026-12-09。

**本文给出本项目最终采用的完整证明路线：全类识别、实际最大速波的构造、全部独立极端波的比较、两个参数端点的排除，以及整个正则参数域的无遗漏覆盖。** 最优常数由一个被严格隔离的实际 Euler 波定义；小数仅是这个常数的严格包络。

这是本项目内部完成并交叉复核的数学证明与计算机辅助证书。新分析论证尚未经外部同行评议，也没有进行证明助理形式化。有限计算明确保留后文列出的 IEEE/BLAS、long double、整数、有理数与 Arb 算术模型。文件哈希检查用于确认所引用的证据版本，不代替数学证明。

最终汇总记录是 [final_sharp_bound_certificate.json](froude_round5/final_sharp_bound_certificate.json)。较早的局部证书及阶段报告仍保留各自当时的范围；其中的“尚未证明全局最优”不表示后来完成的全局连接不存在。反过来，本文也不把旧证书中的较强历史论断全部作为前提。

## 1. 定理、对象与最优常数的精确定义

考虑二维、不可压、无旋、无黏、无表面张力、平底、有限远场水深的非平凡图形孤立 Euler 波。传播速度取相对于恒定远场水流的值；通过 Galilean 变换把远场水流置于静止参考系。正则波要求非停滞。标准极端波允许居中波峰停滞，峰外光滑，相对于波的物理流速在峰处连续趋零。极端波包括独立给定的解，不要求预先证明它来自某条正则分支。

正则波的对称、抬升及半轴单调性采用已有结论。极端波采用标准的单峰外光滑图形类，流速连续到波峰，远场流速一致收敛到常态平流。在该类中，[补证](froude_round5/extreme/independent_extreme_symmetry_supplement.md)独立给出抬升、对称、半轴严格单调及奇角方程，不要求极端波来自某条正则支。本文不覆盖任意多尖点弱解。固定波峰在原点，并归一化重力与远场水深。记正则类和极端类分别为

\[
\mathscr R,\qquad \mathscr E,\qquad
g=d=1,\qquad F=\frac{c}{\sqrt{gd}},\qquad \lambda=F^2.
\]

定义中心参数区间

\[
I_c=[0.005954737938,\ 0.006400373638].
\]

正则速度临界波指下文全类局部参数化中速度对峰端参数的导数为零的波；速度严格为正，因此用速度平方的导数定义等价。下文的构造与全类唯一性证明说明：该区间内恰有一个这样的波。令它为

\[
W_c,\qquad F_c=F(W_c),\qquad \lambda_c=F_c^2.
\]

这里的定义是精确的：它指实际 Euler 解的速度，不指某个浮点候选或显示区间的中点。

**主定理。** 在上述标准波类和明确列出的计算算术模型下，

\[
\boxed{\max_{W\in\mathscr R\cup\mathscr E}F(W)=F_c.}
\tag{1.1}
\]

最大值由光滑非停滞正则波达到，且取等波除水平平移外唯一。严格数值包络为

\[
\boxed{1.294210977748<F_c<1.294210977854,}
\tag{1.2}
\]

\[
1.674982054925<\lambda_c<1.674982055196.
\tag{1.3}
\]

每个独立极端波都严格更慢：

\[
\boxed{F(E)<1.2923<F_c\qquad(E\in\mathscr E).}
\tag{1.4}
\]

更准确的极端速度平方上界保存在证书中，其显示值为

\[
\lambda_E\le1.6700127910524782\ldots<1.670013.
\]

式 (1.1) 同时回答最优性与是否达到的问题。对任意正重力和远场水深，恢复量纲得到

\[
c\le F_c\sqrt{gd}.
\]

平水层流不属于非平凡孤立波类；任意弱自由边界、翻卷水面或不同物理方程也不在本定理对象中。对正则速度临界波不施加 Morse 指标上限、非退化性或预选分支条件。

## 2. 一个覆盖全部实际波的参数

在远场导数归一为一的共形带中，以右半波面的正下降角为未知量，定义

\[
\theta=-\arg Z',\qquad
b=\frac{Q_0^3}{3F},\qquad
J(x)=b+\int_0^x\sin\theta(t)\,dt,
\qquad M=J(\infty)=\frac\lambda3.
\tag{2.1}
\]

峰端参数中的速度是相对于波的峰处流速。伯努利条件和运动学条件给出

\[
Q^3=3FJ,\qquad
\log Z'=\frac13\log\frac MJ-i\theta.
\]

定义 Fourier 乘子与其奇半轴限制：

\[
\widehat{Cf}(\xi)=\xi\coth\xi\,\widehat f(\xi),
\qquad C_o=C|_{\mathrm{odd}}.
\]

精确角方程是

\[
3C_o\theta=\frac{\sin\theta}{J}=(\log J)'.
\tag{2.2}
\]

压力的最大值原理在每个光滑表面点给出

\[
3J\theta'\le\cos\theta.
\tag{2.3}
\]

其符号不能由几何直觉代替。取下降切向和外法向后，实际恒等式为

\[
P_n=-\cos\theta+Q^2\theta_s
=-\cos\theta+3J\theta'\le0.
\]

已有全类坡度界允许取如下较宽的有理常数：

\[
0<\theta\le\alpha=\frac{109}{200},\quad
\sin\theta\ge\gamma\theta,\quad
\cos\theta\ge k,\quad
\sin\theta\le S,
\]

\[
\gamma=\frac{19}{20},\qquad
k=\frac{17}{20},\qquad S=\frac{519}{1000}.
\tag{2.4}
\]

Lokharu–Weber 的全类论文明确包含极端波，并在期刊版式 (3.11) 引用更强的 Amick 坡度估计。这里使用向外放宽的界；后续直接残差比较还使用其速度定理的安全放宽形式，从而获得质量上界。

\[
F<1.346,\qquad M<0.604.
\tag{2.5}
\]

全类唯一性的解析部分只需较弱的经典质量上界。峰轴上的流量、流力和 Cauchy–Schwarz 给出

\[
\lambda<2,\qquad M<\frac23.
\]

对正则波，将式 (2.2) 与角配对，利用乘子下界和正弦的严格不等式：

\[
3\|\theta\|_2^2
\le3\langle\theta,C_o\theta\rangle
=\int_0^\infty\frac{\theta\sin\theta}{J}
<\frac1b\|\theta\|_2^2.
\]

因此每个非平凡正则波都满足

\[
\boxed{0<b<\frac13.}
\tag{2.6}
\]

极端波对应零参数。式 (2.6) 为后面的无遗漏覆盖确定了完整域。

## 3. 正原函数通量与累计量下界

### 3.1 弱原函数通量

设

\[
v\in L^1(0,\infty)\cap L^2(0,\infty),\qquad
H(x)=\int_0^xv(t)\,dt,\qquad h=H(\infty).
\]

使用趋向无穷的光滑截断定义配对，可以严格证明

\[
\mathcal F(v)=\frac{h^2}{2}
+\sum_{n=1}^{\infty}
\left(\int_0^\infty e^{-n\pi x}v(x)\,dx\right)^2.
\tag{3.1}
\]

这里的配对是半轴原函数与奇限制乘子的弱配对。证明将乘子展开为正 resolvent 项，每项通过 Neumann 原函数保留无穷端常数，产生一个非负 Laplace 平方项。对一般输入，截断配对在可积与平方可积交空间中一致连续，而平方和的核满足

\[
\frac1{e^{\pi(x+y)}-1}\le\frac1{\pi(x+y)}.
\]

Carleman 核的加权 Schur 界允许密度极限通过整个平方和。这一步不要求原函数扣除终值后仍平方可积。

若有界偶函数满足峰外方程与有限远端值

\[
3Cv_o=Q',\qquad Q(\infty)=Q_\infty,
\]

则

\[
3\mathcal F(v)=hQ_\infty-\int_0^\infty vQ.
\tag{3.2}
\]

峰处没有遗漏的分布项：两边属于局部负一阶 Sobolev 空间，差是支撑于原点的奇分布；这个空间允许的点支撑项只有偶的 Dirac 项，故差为零。完整证明见 [弱通量与端点引理](froude_round5/extreme/weak_primitive_flux_L1_L2_endpoint_lemma.md)。

### 3.2 实际方程提供的 Picone 下界

奇乘子具有正跳核表示。对紧支撑且避开峰点的测试函数，正实际角给出 Picone 恒等式

\[
\langle u,C_ou\rangle
-\int_0^\infty\frac{C_o\theta}{\theta}u^2\ge0.
\]

在长度为正数的半轴区间上取正弦测试函数。先保留常数势下界，再以一阶 Sobolev 逼近移除峰端截断，得到

\[
\frac{\gamma}{3J(x)}
\le1+\frac\pi x,
\qquad
\boxed{J(x)\ge\frac{\gamma x}{3(x+\pi)}.}
\tag{3.3}
\]

其中上界来自乘子不超过一加绝对频率以及 Fourier Cauchy–Schwarz。不需要预先假定未知奇异势的可积性。把大宽度测试函数移到远端，还可推出

\[
M\ge\frac13.
\tag{3.4}
\]

这一累计下界是全局比较的重要新输入。单独的压力不等式不能提供随后需要的双波累计比值控制。

## 4. 同一峰端参数下，全部实际波至多一个

取两个具有相同参数的实际波，定义正分差

\[
a=\frac{\log J_1-\log J_2}{J_1-J_2},\qquad
c=\frac{\sin\theta_1-\sin\theta_2}{\theta_1-\theta_2},
\qquad q=\frac ac.
\tag{4.1}
\]

相等参数值处按连续延拓取导数。这里的小写分差不是物理传播速度。

### 4.1 保留压力中的余弦因子

若较小角为第一变量、角差为第二变量，则对正弦分差有

\[
\cos u-c\le\frac{ud}{2}+\frac{d^2}{6}
\le\frac{\alpha d}{2}-\frac{d^2}{3}
\le\frac{3\alpha^2}{16}.
\]

因此两个端点的余弦与分差之比均不超过

\[
\eta=1+\frac{3\alpha^2}{16k}
=\frac{579643}{544000},\qquad
d_* =\frac{\eta}{18\gamma}=\frac{579643}{9302400}.
\tag{4.2}
\]

角分差对每个角的偏导数非正，故可按正确方向代入单侧压力导数界。局部把累计量排列为

\[
J_1=rJ_2,\qquad r\ge1,
\]

得到

\[
-\frac{c'}c\le\frac{d_*}{J_2}
\left[(1+2/r)\sin\theta_1+(2+1/r)\sin\theta_2\right].
\tag{4.3}
\]

### 4.2 整个半轴上的比值界

由质量、角和 Picone 下界，两个累计量都夹在

\[
L_b(x)=\max\left\{b,\frac{\gamma x}{3(x+22/7)}\right\},
\qquad U_b(x)=\min\left\{\frac23,b+Sx\right\}
\]

之间。较大参数时，直接用质量除以峰端参数；较小参数时，检查两个包络切换点及中段凸函数。两个可能最大值的终值恰为

\[
\frac{19577}{2450}<8,\qquad
\frac{186016}{23275}<8.
\]

故包括零参数在内都有

\[
\max\{J_1/J_2,J_2/J_1\}\le8.
\tag{4.4}
\]

### 4.3 严格递减权与唯一性

对数分差的精确导数为

\[
-\frac{a'}a
=\frac{A(r)\sin\theta_1+D(r)\sin\theta_2}{J_2},
\]

\[
A(r)=\frac1{r-1}-\frac1{r\log r},\qquad
D(r)=\frac1{\log r}-\frac1{r-1}.
\]

在整个比值区间中，初等双曲函数不等式与有理端点比较给出

\[
A(r)-d_*(1+2/r)>\frac1{500},\qquad
D(r)-d_*(2+1/r)>\frac1{500}.
\]

所以

\[
-q'\ge\frac{q}{500J_2}
(\sin\theta_1+\sin\theta_2)>0.
\tag{4.5}
\]

令角差与累计差及其远端值为

\[
v=\theta_1-\theta_2,\quad V=J_1-J_2,
\quad h=\int_0^\infty v,\quad m=V(\infty).
\]

式 (3.2) 与累计分部积分得到

\[
\begin{aligned}
0={}&(3-a_\infty)h^2+a_\infty(m-h)^2\\
&+6\sum_{n\ge1}\left(\int_0^\infty e^{-n\pi x}v(x)\,dx\right)^2
+\int_0^\infty(-q')V^2\,dx.
\end{aligned}
\tag{4.6}
\]

所有项都非负，因为远端质量下界给出正对数分差不超过三。正参数时原点累计差为零；零参数时两个累计量与坐标可比，从而原点乘积仍趋零。严格权迫使累计差恒零，再由角范围得两波相同。

这证明了**任意共同峰端参数下的全类唯一性，也直接包含全部独立极端波的至多唯一性**。完整稿及独立核验见 [共同参数分差证明](froude_round5/extreme/common_parameter_secant_uniqueness.md)、[独立分差审查](froude_round5/ranking/common_parameter_secant_extra_audit.md)。

## 5. 为何没有遗漏额外正则分支

Wheeler 2013 年的定理给出一个连通的实际正则解集，其中含小振幅族和峰端趋于停滞的序列；该文紧随 Theorem 1.1 的无旋特例明确排除了其他全局替代情形。

峰端参数在这个连通集上连续，小振幅端趋于三分之一，停滞序列趋于零。实线中的连通像是区间，所以

\[
b(\mathscr C)=(0,1/3).
\]

任意额外给定的实际正则波都有这个域中的参数，连通集提供同参数波，而第 4 节的非线性唯一性使二者相同。因此

\[
\mathscr R=\mathscr C.
\tag{5.1}
\]

这一步不依靠数值续接图，也不预设所有解都来自主支。

在每个固定正则波处，线性化的同参数核由通量恒等式排除。选择足够弱的指数权后，线性化是一个可逆常系数卷积算子加紧扰动，因而零指标 Fredholm 性和解析隐函数定理给出局部解析图。这些图按唯一性拼接为全域速度函数。

固定波的指数尾也有独立正核证明：先在无权范数迭代消去严格小于一的尾部余项，再使用一个足够小的指数矩。没有假定整条曲线直至极端端点共用某个指数。

见 [连通解集识别](froude_round5/global/connected_continuum_common_parameter_identification.md) 和 [最终前提审查](froude_round5/critical/final_all_wave_premise_audit.md)。

## 6. 极端波的实际构造及全部极端速度排除

连续半轴极端角算子为

\[
T\theta(x)=\frac13\int_0^\infty K_o(x,t)
\frac{\sin\theta(t)}{I(t)}\,dt,
\qquad I(t)=\int_0^t\sin\theta,
\]

\[
K_o(x,t)=\frac1\pi\log
\frac{\tanh(\pi(x+t)/4)}{\tanh(\pi|x-t|/4)}.
\]

已经执行的连续证书包含峰端、中间全部输出点之间的解析控制，以及无穷输出尾。它在固定峰迹的指数加权空间中采用

\[
\theta(0+)=\frac\pi6,\qquad r=\frac3{10000},
\qquad Y\le\frac1{20000},\qquad q_0\le\frac{99}{125}.
\]

二阶算子界及最终精确预算给出

\[
Y+q_0r+\frac{235}{2}r^2
\le\frac{11927}{40000000}<r,
\qquad q_0+235r\le\frac{69}{80}<1.
\tag{6.1}
\]

候选是整个半轴上的非负连续函数，球内角绝对值小于直角，累计分母处处严格正。正核使 Picard 迭代保持非负，固定峰迹保证极限非零，因此固定点在每个正坐标严格为正。这里没有把尾部正性当成开条件。

重构只需固定点已经具有的连续峰迹：

\[
I(x)=\frac x2(1+o(1)),\qquad
\rho(x)=\frac13\log\frac M{I(|x|)}
=-\frac13\log|x|+O(1).
\]

混合带状调和延拓与角方程的共轭关系给出

\[
Z'=\exp(\rho-i\theta),\qquad
\operatorname{Re}Z'>0,\qquad
|Z'(z)|\asymp|z|^{-1/3}.
\]

导数在峰处可积，故峰像有限；凸带中的正实部导数给出全局单射，正确远场给出完整图形流域。表面高度和速度满足精确恒等式

\[
Y(x)=1+\frac\lambda2\left[1-\left(\frac{I(x)}M\right)^{2/3}\right],
\quad Q^2=\lambda\left(\frac IM\right)^{2/3},
\]

\[
\frac12Q^2+Y=1+\frac\lambda2.
\]

因此这是真实极端 Euler 波。此重构不使用旧同伦唯一性或对一个波族的统一 Mellin 展开。

完整质量误差给出精确有理界

\[
\lambda_E\le
\frac{165390056013007401110702513928387}
{99035203142830421991929937920000}<1.670013.
\tag{6.2}
\]

第 4 节的全类唯一性把这个构造波的界传递给每个独立极端波。见 [新极端重构](froude_round5/critical/continuous_extreme_euler_reconstruction_without_homotopy.md)、[独立重构审查](froude_round5/extreme/continuous_extreme_reconstruction_final_review.md)。

## 7. 两个参数端点的完整排除

### 7.1 近极端端点

沿全类实际解析曲线微分，累计导数必须包含峰端参数自身的导数：

\[
v=\partial_b\theta,\qquad
W=1+\int_0^x\cos\theta\,v.
\]

压力给出相应权函数严格递减。原函数通量的峰端项是参数的倒数。保留这一项并精确配方，得到

\[
|\lambda'(b)|\le
\frac{\sqrt3\lambda(b)}{\sqrt{(\lambda(b)-1)b}}.
\tag{7.1}
\]

引入严格递增变换

\[
\Phi(t)=2\left(\sqrt{t-1}-\arctan\sqrt{t-1}\right),
\]

则

\[
|\Phi(\lambda(b_2))-\Phi(\lambda(b_1))|
\le2\sqrt3\,|\sqrt{b_2}-\sqrt{b_1}|.
\tag{7.2}
\]

有限速度上界使零参数端的标量速度极限存在。为排除它可能太大，只需在假设

\[
\lambda_*\ge U=1.670013>1
\]

时调用物理紧性。此时序列统一超临界、速度有界、峰速趋零。关键全域估计是

\[
|\nabla\psi_n|^2\le2(R_n-Y),\qquad
\psi_{n,Y}^2-\psi_{n,X}^2\ge\frac{R_n-Y}{4}.
\tag{7.3}
\]

它们给出 Lipschitz 紧性及峰外统一非停滞性。峰外使用局部 hodograph 的一致椭圆性与边界斜导数估计传递伯努利条件；这一参数一致性已独立展开核验。平坦停滞段由反射与 Hopf 排除。峰处通过积分流速上界证明流函数一阶连续且相对于波的流速为零。

远场也必须保留。极限尾深同时满足伯努利和守恒流力：

\[
H+\frac{\lambda_*}{2H^2}=1+\frac{\lambda_*}{2},
\qquad
\frac{\lambda_*}{H}+\frac{H^2}{2}=\lambda_*+\frac12.
\]

若尾深不为一，消去速度后的差是

\[
\frac{(H-1)^3}{2(H+1)}\ne0.
\]

所以极限仍是原深度的实际极端孤立波，与式 (6.2) 矛盾。故标量极限严格小于所用极端上界。整个论证不要求临界速度附近的紧性，也不要求整条曲线在零端强收敛。

令

\[
L=1.674982054925,\quad b_-=4\cdot10^{-7},\quad
D=\frac{818}{1675}(L-U).
\]

在比较速度区间内，变换导数严格大于所用有理系数。已执行的精确计算验证

\[
D^2-12b_-
=\frac{1221871931175268076329}
{1122250000000000000000000000}>0.
\tag{7.4}
\]

式 (7.2) 因而覆盖整段，而非只覆盖一个近峰样本：

\[
0<b\le4\cdot10^{-7}
\quad\Longrightarrow\quad \lambda(b)<L<\lambda_c.
\tag{7.5}
\]

见 [新的低参数排除](froude_round5/global/regular_low_b_reductio_exclusion.md)、[独立物理紧性审查](froude_round5/ranking/low_b_reductio_independent_review.md)。

### 7.2 靠近平水端的大参数区间

峰轴流速除满足流量与流力外，还满足压力给出的点态速度上限。把这条上限用于一个受约束二次积分，而非只用无约束 Cauchy–Schwarz，得到任意实际竞争波必须满足

\[
P_t(\lambda,b)=(1-t)^2-2tb
-\lambda\left(\frac14-\frac{t^2}{2}+\frac{t^4}{12}\right)
+\frac12(3b)^{4/3}\lambda^{-1/3}\ge0.
\]

取有理数

\[
t=\frac{1203}{2000},\qquad b_+=0.044454.
\]

相关竞争矩形中的两个偏导数均严格为负。下角点的否定用整数立方比较验证，再结合更远端已有的轴向估计，得到

\[
b\ge0.044454\quad\Longrightarrow\quad
\lambda<L<\lambda_c.
\tag{7.6}
\]

这是全类实际波的必要条件排除，与数值分支无关。见 [峰轴压力排除](froude_round5/critical/pressure_capped_axis_speed_exclusion.md)。

## 8. 中心波是真实 Euler 波，并有唯一严格极大值

使用实线 Babenko 方程

\[
B(w,\lambda)=\lambda Cw-w-\frac12C(w^2)-wCw=0
\]

以及物理峰幅的标量边框。候选的系数被解释为精确 dyadic 数据，有限逆经过残差检验，另行控制全部 Fourier 高频与周期到实线转移。在精确候选处定义

\[
\mathcal M_0=
D_{(w,\lambda)}(B(w,\lambda),w(0)-a_0)
\big|_{(w_0,\lambda_0)}.
\]

采用函数范数与标量绝对值之和，完整实线逆满足

\[
\|\mathcal M_0^{-1}\|_{
L^2_{\mathrm{even}}\oplus_1\mathbb R
\to H^1_{\mathrm{even}}\oplus_1\mathbb R}
<666.089799.
\]

二阶正则化、连续图形检查和正水平共形导数给出全局单射；形状作用量的变分恒等式再把 Babenko 零点送回真实伯努利条件。不能只凭图形重构就宣称 Euler 动力边界条件成立。

中心的八阶幅值预测族采用精确中心

\[
a_0=
\frac{16927101633937015250711814843046685077}
{21267647932558653966460912964485513216},
\qquad |a-a_0|\le10^{-3}.
\]

完整实线残差及修正预算给出

\[
r=10^{-9},\quad
Y_{\mathrm{map}}<9.820\cdot10^{-10}<r,
\quad \kappa<0.852<1.
\]

整段曲率和图形余量为

\[
\lambda_{aa}<-15.68018,
\qquad 1+Cw>0.29,
\qquad \lambda-2w>0.064.
\tag{8.1}
\]

原短区间的两端速度导数异号，且旧、新局部波族由唯一性识别。于是整个扩大区间恰有一个速度临界波，并且是严格极大。峰端参数随幅值严格递减，其参数像包含经向内舍入认证的整个中心区间。共同参数唯一性使该结论适用于这个区间内任何实际波。

见 [局部 Euler 构造](froude_round5/inverse/local_fold_and_euler_reconstruction.md)、[八阶中心族](froude_round5/critical/degree8_fold_predictor_proof.md)。

## 9. 从任意候选直接比较未知实际波

剩余内部区间采用两种互补证书。实际局部族由收缩和 Euler 重构证明存在后，以共同参数唯一性覆盖所有同参数实际波。直接残差证书则不要求候选已经接近一个实际解。

取固定候选角与其完整连续残差

\[
p,\qquad e=T_{b_0}p-p.
\]

定义候选累计量、候选速度平方和统一质量上界：

\[
J_p(x)=b_0+\int_0^x\sin p(t)\,dt,
\qquad \lambda_p=3J_p(\infty),\qquad M_0=0.604.
\]

对实际角和候选角使用第 4 节的对数与正弦分差，严格权常数由下式指定：

\[
-q'\ge\delta\,
\frac{a(\sin\theta+\sin p)}{cJ_{\min}},
\qquad J_{\min}=\min\{J_\theta,J_p\}.
\]

尾部正下界记为

\[
J_\theta(t),J_p(t)\ge L_-(T)>0\qquad(t\ge T).
\]

这些条件、候选的正角、压力及质量范围必须各自独立检查。与任意实际波比较时，弱通量的起点项不再自动消失；它精确等于

\[
(b-b_0)\log\frac b{b_0}.
\]

在双向累计比值和分差权的严格界下，保留完整起点项和无限输出尾得到

\[
\begin{aligned}
|\lambda-\lambda_p|^2
\le{}&\frac{27}{2}(b-b_0)\log\frac b{b_0}\\
&+\frac{27}{2\delta}\int_0^T\frac{e(x)^2}{\sin p(x)}\,dx
+\frac{27M_0}{L_-(T)}\int_T^\infty|e(x)|\,dx.
\end{aligned}
\tag{9.1}
\]

若实际波的累计质量小于二分之一，则其速度平方小于一点五，已经严格低于中心波。其余实际波和候选进入终端二次型的质量区间；候选的质量下界另行验证。该二次型有统一正下界，给出式 (9.1) 中的系数。这里没有把候选条件自动归给未知波，也没有把低速波从量词中删去。

不同参数的起点项是凸函数，整段最大值可在两端检查。正则峰端的残差使用线性消失界，避免以常数除以趋零角造成虚假发散。无穷尾计算包含逆算子的全部输出；候选紧支撑不意味着残差紧支撑。

另外使用任意八阶候选参数族，把九个完整残差导数与完整九阶余项结合。候选质量保留带符号 Taylor 系数并采用 Bernstein 包络；参数分片上的余项积分覆盖整段。安全的区间最大值版本一律按向外端点选取。所有空间面板、峰端、拼接点及无穷尾都进入最终预算。

完整恒等式见 [非线性残差比较](froude_round5/critical/nonlinear_flux_global_residual_comparison.md)，最终独立核验见 [残差、端点与尾部审查](froude_round5/extreme/final_nonlinear_residual_endpoint_tail_audit.md)。

## 10. 无遗漏覆盖与取等波的全局识别

最终独立检查器从原始证书格式读取区间，以整数和有理数运算比较端点、速度目标和有符号证书的锚点。它接纳 64 个完整区间，并从中选出 54 个组成覆盖；另一个独立最短路动态规划也给出这批区间中的最小数目 54。

这套最终覆盖明确不用旧点间连续模区间，也不用旧的基础参数能量假设测试。低端采用第 7 节的新反证证书。54 个区间的完整列表见附录 A，确切分数、源文件与 SHA-256 见 [froude_sharp_cover_2026-12-09.csv](froude_sharp_cover_2026-12-09.csv)。

其精确结论是

\[
\boxed{(0,1/3)\subseteq\bigcup_{j=1}^{54}I_j.}
\tag{10.1}
\]

只有中心区间给出非严格比较，且其中恰有一个取等波；其余 53 个所选区间全部给出严格较慢的比较，目标都是同一个中心实际波。相邻区间之间没有开缺口。末端有一个零宽度连接，发生在两个证书都包含的同一有理端点，因此不是遗漏。

作为独立一致性检查，临界波的参数由原局部幅值与速度包络重新计算为

\[
0.006177102140<b_c<0.006177110637.
\]

这个包络严格位于中心区间内，并与所有严格比较区间分离。它不是用网格寻找临界参数的结果。

现在取任意实际正则波。其参数由式 (2.6) 位于完整域，故属于至少一个覆盖区间。严格区间直接给出较慢；中心区间由实际 Euler 族、共同参数唯一性和严格凹性给出不超过中心速度，且唯一取等。于是

\[
F(W)\le F_c\qquad(W\in\mathscr R).
\]

再加入式 (1.4) 的全部独立极端波比较，得到全类上界。第 8 节已经构造实际中心波，故上界达到，任何更小的常数都不可能有效。这就证明主定理。

该推理在选择临界波之前就量化于全部正则波，所以任何高指标、退化或趋近极端端点的临界点都已包含。它没有宣称所有较慢临界速度彼此的排序，也没有宣称每个较慢临界速度都位于极端速度的同一侧；这些更强命题不是最优上界的前提。

## 11. 计算验证、误差模型和证据层次

有限矩阵采用经典 binary64 BLAS 前向误差模型，允许 FMA；计算出的逆矩阵与因子只被视为任意 dyadic 候选，随后以残差验证。连续极端求积采用明确的 binary64 向量误差预算；后来的正则求积采用至少 64 位有效二进制数字的初等运算模型。对应计算假设没有上溢或下溢。超越函数数据由 Arb 准备并检查转换；谱尾、整数卷积、图形网格、包络、最终标量不等式使用整数、有理数与 Arb。

这些是计算机辅助证明的明确算术条件。没有把原始浮点收敛、SVD 输出或节点值本身当成严格算子界；也没有声称已经形式验证处理器、编译器或完整软件栈。

最终审查分工如下：

| 审查对象 | 证据 |
|---|---|
| 物理全类输入、局部 Fredholm、中心 Euler 波和端点 | [最终前提审查](froude_round5/critical/final_all_wave_premise_audit.md) |
| 弱通量、不同参数起点项、残差和无限尾 | [非线性链审查](froude_round5/extreme/final_nonlinear_residual_endpoint_tail_audit.md) |
| 新极端固定点到实际 Euler 的重构 | [独立极端重构](froude_round5/extreme/continuous_extreme_reconstruction_final_review.md) |
| 变参数局部正则性、峰外极限和远场保存 | [独立低端紧性](froude_round5/ranking/low_b_reductio_independent_review.md) |
| 精确有理覆盖、共同目标与唯一取等 | [独立最小覆盖](froude_round5/ranking/independent_minimal_cover_audit.md) |
| 主要恒等式、证明接口和最终数学连接 | [主审复核](froude_round5/global/final_root_mathematical_review.md) |
| 所有递归记录依赖的当前字节身份 | [最终依赖审计](froude_round5/final_proof_dependency_audit.json) |

各项昂贵原始计算此前已经执行。最终审查没有冒称重新计算每个矩阵或每个求积节点。完整交付包保留原始生成器、精确候选、逐项证书、内部审查与来源；为控制包大小，五个可再生的大矩阵单独省略，清单保存其原始大小、哈希和再生顺序。重新生成矩阵后，需要重新运行相应验证，不能把旧哈希用于新数组。

已具备所有原始输入时，最后的聚合顺序为：

```bash
python froude_round5/ranking/low_b_reductio_exclusion_certificate.py
python froude_round5/ranking/independent_minimal_cover_audit.py
python froude_round5/final_proof_dependency_audit.py
python froude_round5/final_sharp_bound_certificate.py
```

这四条命令是最后的聚合与检查，不替代从零开始重建全部计算。完整矩阵过程见 [inverse/README.md](froude_round5/inverse/README.md)，连续算子与参数证书的程序、依赖和再生命令均随包提供。

## 12. 公开文献、GitHub 手稿和 AI 来源

最终证明采用的公开基础事实主要来自以下原始来源。它们没有被当作已经证明本文最优常数的文献。

1. E. Lokharu and J. Weber, *An improved upper bound for the Froude number of irrotational solitary water waves*，arXiv:2502.18181v2，2026-03-02；JFM DOI: 10.1017/jfm.2026.11273。[原始预印本](https://arxiv.org/html/2502.18181v2)。用途是全类几何、坡度和安全放宽后的速度上界。
2. M. H. Wheeler, *Large-amplitude solitary water waves with vorticity*，SIAM J. Math. Anal. 45 (2013), 2937–2994。[作者 PDF](https://www.mileshwheeler.com/wheeler_solitary.pdf)。采用 Theorem 1.1 及紧随其后的无旋特例，提供连通存在集及峰端停滞序列。
3. V. Kozlov, E. Lokharu and M. H. Wheeler, *Nonexistence of Subcritical Solitary Waves*，2021，DOI: 10.1007/s00205-021-01659-y。[原文](https://link.springer.com/article/10.1007/s00205-021-01659-y)。采用 Corollary 2.2 识别已经重构且光滑非停滞的实际正则波。
4. V. Kozlov and E. Lokharu, *Global Bifurcation and Highest Waves on Water of Finite Depth*，2023，DOI: 10.1007/s00205-023-01929-x。[原文](https://link.springer.com/article/10.1007/s00205-023-01929-x)。只采用 Proposition 3.2 的局部非停滞正则性；变参数的一致性在独立审查中通过 hodograph 系数具体补明。

GitHub 数学手稿已作为实质来源检索并阅读，按实际模型和核验程度区分：

| 仓库与固定版本 | 实际对象与 AI 披露 | 在本证明中的作用 |
|---|---|---|
| [marcoshernanz/stokes-waves-turning-points](https://github.com/marcoshernanz/stokes-waves-turning-points/tree/cd4b19634e466cc8bff30e27ed8619d7b836a3f5) | 无限深度周期 Stokes 波；TeX 作者声明 Claude 辅助完成论证、程序与写作；完整约 42 CPU 小时复算未执行 | 阅读证明组织和证书方法；未把周期深水结论移作有限深度孤立波定理 |
| [yuiyuiui/AIM](https://github.com/yuiyuiui/AIM/tree/0537bbe23dca05b81c88df11e85b6c51a460e771/research/solutions/162-extreme-bidirectional-solitary-wave) | 双向 Whitham 型方程的极端孤立波；README 披露 OpenAI Codex 辅助及同供应方 AI 审读 | 已阅读手稿与说明；不同方程，不作为 Euler 最优速度前提 |
| [google-deepmind/formal-papers-2022](https://github.com/google-deepmind/formal-papers-2022/blob/d343daaa9e0175b64d7e7866e28c54f56cff8470/arxiv/2210.01499/README.md) | 浅水有限体积模型；README 声称 AI 生成 Lean 形式化，未独立重跑该项目 | 已阅读完整 README；不同模型及目标，不导入其定理 |

最后一次来源核对重新读取了这三个固定版本的 README，并核对第一份 TeX 的 AI 披露。作者披露与仓库形式化声明均按其原本地位记录，不等同于本项目独立证实其全部数学内容。

针对极端、孤立与唯一性的 44 条 TeX 搜索结果已经完整取回并检查路径；范围更宽的 886 条 Markdown 查询未穷尽，来源日志明确保存这一限制。本文没有把检索未命中当作不存在相关论文的证明。

**最终逻辑路线没有导入任何外部 OpenAI、Anthropic 或其他 AI 所声称的新定理。** 第 3–10 节的新证明及计算由本项目中的 ChatGPT 协作推导和内部独立审查完成，应以所给证明与可复核证据本身判断。外部同行评议、证明助理形式化和硬件验证均未被声称完成。

## 附录 A. 所选的全部 54 个覆盖区间

下表的有限小数都是精确有理端点，不是用于连接区间的舍入显示。第一行的零和最后一行的三分之一只用于记录正则开域的闭包；零参数处的独立极端波另有严格比较。证据列链接到相应原始完整证书。只有中心行允许取等。

| 序号 | 左端点 | 右端点 | 速度比较 | 原始证书 |
|---:|---:|---:|---|---|
| 1 | 0 | 0.0000004 | \(F<F_c\) | [证书 1](froude_round5/ranking/low_b_reductio_exclusion_certificate.json) |
| 2 | 0.000000322661 | 0.000005109383 | \(F<F_c\) | [证书 2](froude_round5/ranking/regular_degree7_N800_b2e-06_spline_candidate_unequal_parameter_direct_speed.json) |
| 3 | 0.000004134683 | 0.000018414083 | \(F<F_c\) | [证书 3](froude_round5/ranking/regular_degree7_N800_b1e-05_spline_candidate_unequal_parameter_direct_speed.json) |
| 4 | 0.000011113889 | 0.000031477956 | \(F<F_c\) | [证书 4](froude_round5/ranking/regular_degree7_N800_b2e-05_spline_candidate_unequal_parameter_direct_speed.json) |
| 5 | 0.000026818205 | 0.000055808086 | \(F<F_c\) | [证书 5](froude_round5/ranking/regular_degree7_N800_b4e-05_spline_candidate_unequal_parameter_direct_speed.json) |
| 6 | 0.000043520031 | 0.00007912035 | \(F<F_c\) | [证书 6](froude_round5/ranking/regular_degree7_N800_b6e-05_spline_candidate_unequal_parameter_direct_speed.json) |
| 7 | 0.000060755634 | 0.000101887903 | \(F<F_c\) | [证书 7](froude_round5/ranking/regular_degree7_N800_b8e-05_spline_candidate_unequal_parameter_direct_speed.json) |
| 8 | 0.000092608616 | 0.000142022568 | \(F<F_c\) | [证书 8](froude_round5/ranking/regular_degree7_N800_b0.000116_spline_candidate_unequal_parameter_direct_speed.json) |
| 9 | 0.000132476029 | 0.000190119924 | \(F<F_c\) | [证书 9](froude_round5/ranking/regular_degree7_N800_b0.00016_spline_candidate_unequal_parameter_direct_speed.json) |
| 10 | 0.000187924576 | 0.00025460145 | \(F<F_c\) | [证书 10](froude_round5/ranking/regular_degree7_N800_b0.00022_spline_candidate_unequal_parameter_direct_speed.json) |
| 11 | 0.000234810817 | 0.000307645126 | \(F<F_c\) | [证书 11](froude_round5/ranking/regular_degree7_N800_b0.00027_spline_candidate_unequal_parameter_direct_speed.json) |
| 12 | 0.000282166548 | 0.000360212836 | \(F<F_c\) | [证书 12](froude_round5/ranking/regular_degree7_N800_b0.00032_spline_candidate_unequal_parameter_direct_speed.json) |
| 13 | 0.000353896985 | 0.000438360644 | \(F<F_c\) | [证书 13](froude_round5/ranking/regular_degree7_N800_b0.000395_spline_candidate_unequal_parameter_direct_speed.json) |
| 14 | 0.000435993195 | 0.000526122233 | \(F<F_c\) | [证书 14](froude_round5/ranking/regular_degree7_N800_b0.00048_spline_candidate_unequal_parameter_direct_speed.json) |
| 15 | 0.000518766216 | 0.000613207029 | \(F<F_c\) | [证书 15](froude_round5/ranking/regular_degree7_N800_b0.000565_spline_candidate_unequal_parameter_direct_speed.json) |
| 16 | 0.000592262501 | 0.00068958753 | \(F<F_c\) | [证书 16](froude_round5/ranking/regular_degree7_N800_b0.00064_spline_candidate_unequal_parameter_direct_speed.json) |
| 17 | 0.000680935856 | 0.000780770826 | \(F<F_c\) | [证书 17](froude_round5/ranking/regular_degree7_N800_b0.00073_spline_candidate_unequal_parameter_direct_speed.json) |
| 18 | 0.000775013892 | 0.000876548107 | \(F<F_c\) | [证书 18](froude_round5/ranking/regular_degree7_N800_b0.000825_spline_candidate_unequal_parameter_direct_speed.json) |
| 19 | 0.000869508755 | 0.000971916147 | \(F<F_c\) | [证书 19](froude_round5/ranking/regular_degree7_N800_b0.00092_spline_candidate_unequal_parameter_direct_speed.json) |
| 20 | 0.000949362955 | 0.001051952625 | \(F<F_c\) | [证书 20](froude_round5/ranking/regular_degree7_N800_b0.001_spline_candidate_unequal_parameter_direct_speed.json) |
| 21 | 0.001049493151 | 0.001151693777 | \(F<F_c\) | [证书 21](froude_round5/ranking/regular_degree7_N800_b0.0011_spline_candidate_unequal_parameter_direct_speed.json) |
| 22 | 0.001149927522 | 0.001251139548 | \(F<F_c\) | [证书 22](froude_round5/ranking/regular_degree7_N800_b0.0012_spline_candidate_unequal_parameter_direct_speed.json) |
| 23 | 0.001249947834 | 0.001351034719 | \(F<F_c\) | [证书 23](froude_round5/ranking/regular_degree7_N800_b0.0013_spline_candidate_cosine_unequal_parameter_direct_speed.json) |
| 24 | 0.001350591201 | 0.0014502964 | \(F<F_c\) | [证书 24](froude_round5/ranking/regular_degree7_N800_b0.0014_spline_candidate_cosine_unequal_parameter_direct_speed.json) |
| 25 | 0.001442157266 | 0.001538623416 | \(F<F_c\) | [证书 25](froude_round5/ranking/regular_degree7_N800_b0.00149_spline_candidate_unequal_parameter_direct_speed.json) |
| 26 | 0.001533292571 | 0.001627408201 | \(F<F_c\) | [证书 26](froude_round5/ranking/regular_degree7_N800_b0.00158_spline_candidate_unequal_parameter_direct_speed.json) |
| 27 | 0.001624564796 | 0.001716061829 | \(F<F_c\) | [证书 27](froude_round5/ranking/regular_degree7_N800_b0.00167_spline_candidate_unequal_parameter_direct_speed.json) |
| 28 | 0.001705801623 | 0.001794763681 | \(F<F_c\) | [证书 28](froude_round5/ranking/regular_degree7_N800_b0.00175_spline_candidate_unequal_parameter_direct_speed.json) |
| 29 | 0.001787131101 | 0.001873376984 | \(F<F_c\) | [证书 29](froude_round5/ranking/regular_degree7_N800_b0.00183_spline_candidate_unequal_parameter_direct_speed.json) |
| 30 | 0.001868548119 | 0.001951906636 | \(F<F_c\) | [证书 30](froude_round5/ranking/regular_degree7_N800_b0.00191_spline_candidate_unequal_parameter_direct_speed.json) |
| 31 | 0.001950048829 | 0.002030356277 | \(F<F_c\) | [证书 31](froude_round5/ranking/regular_degree7_N800_b0.00199_spline_candidate_unequal_parameter_direct_speed.json) |
| 32 | 0.002000000000001 | 0.002799999999998 | \(F<F_c\) | [证书 32](froude_round5/ranking/regular_degree7_N800_b0.0024_spline_candidate_parameter_safe_direct_speed_box_tight_mass_hp0004.json) |
| 33 | 0.002750000000001 | 0.003749999999998 | \(F<F_c\) | [证书 33](froude_round5/ranking/regular_degree7_N800_b0.00325_spline_candidate_parameter_safe_direct_speed_box_tight_mass_hp0005.json) |
| 34 | 0.003500000000002 | 0.004499999999999 | \(F<F_c\) | [证书 34](froude_round5/ranking/regular_degree7_N800_b0.004_spline_candidate_parameter_safe_existing_jet_direct_speed_box_tight_mass_hp0005.json) |
| 35 | 0.004440000001 | 0.00556 | \(F<F_c\) | [证书 35](froude_round5/ranking/regular_eighth_parameter_box_certificate.json) |
| 36 | 0.005550000001 | 0.006049999998 | \(F<F_c\) | [证书 36](froude_round5/ranking/regular_degree7_N800_b0.0058_spline_candidate_signed_box_0p00025.json) |
| 37 | 0.005954737938 | 0.006400373638 | \(F\le F_c\) | [证书 37](froude_round5/critical/degree8_fold_predictor_certificate.json) |
| 38 | 0.006350000001 | 0.006649999998 | \(F<F_c\) | [证书 38](froude_round5/ranking/regular_degree7_N800_b0.0065_spline_candidate_signed_box_0p00015.json) |
| 39 | 0.006500000001 | 0.007299999998 | \(F<F_c\) | [证书 39](froude_round5/ranking/regular_degree7_N800_b0.0069_spline_candidate_chained_signed_box_0p0004.json) |
| 40 | 0.006800000001 | 0.008199999998 | \(F<F_c\) | [证书 40](froude_round5/ranking/regular_degree7_N800_b0.0075_spline_candidate_coupled_chained_signed_box_0p0007.json) |
| 41 | 0.007700000002 | 0.009299999999 | \(F<F_c\) | [证书 41](froude_round5/ranking/regular_degree7_N800_b0.0085_spline_candidate_eighth_speed_box_0p0008.json) |
| 42 | 0.008600000001 | 0.010399999998 | \(F<F_c\) | [证书 42](froude_round5/ranking/regular_degree7_N800_b0.0095_spline_candidate_eighth_speed_box_0p0009.json) |
| 43 | 0.009800000002 | 0.011799999999 | \(F<F_c\) | [证书 43](froude_round5/ranking/regular_degree7_N800_b0.0108_spline_candidate_eighth_speed_box_quadratic_radius_0p001.json) |
| 44 | 0.011200000002 | 0.013399999999 | \(F<F_c\) | [证书 44](froude_round5/ranking/regular_degree7_N800_b0.0123_spline_candidate_eighth_speed_box_quadratic_radius_0p0011.json) |
| 45 | 0.012550000002 | 0.014849999999 | \(F<F_c\) | [证书 45](froude_round5/ranking/regular_degree7_N800_b0.0137_spline_candidate_eighth_speed_box_quadratic_radius_0p00115.json) |
| 46 | 0.014677136541 | 0.015225376562 | \(F<F_c\) | [证书 46](froude_round5/ranking/regular_degree7_N800_b0.01495_spline_candidate_unequal_parameter_direct_speed.json) |
| 47 | 0.015000000000002 | 0.024999999999999 | \(F<F_c\) | [证书 47](froude_round5/ranking/regular_degree7_N800_b0.02_spline_candidate_parameter_safe_direct_speed_box_integral_remainder_h0p005.json) |
| 48 | 0.024501918542 | 0.027131585073 | \(F<F_c\) | [证书 48](froude_round5/ranking/regular_degree7_N800_b0.0258_spline_candidate_unequal_parameter_direct_speed.json) |
| 49 | 0.02598692955 | 0.029055881664 | \(F<F_c\) | [证书 49](froude_round5/ranking/regular_degree7_N800_b0.0275_spline_candidate_unequal_parameter_direct_speed.json) |
| 50 | 0.028147594191 | 0.031911432814 | \(F<F_c\) | [证书 50](froude_round5/ranking/regular_degree7_N800_b0.03_spline_candidate_unequal_parameter_direct_speed.json) |
| 51 | 0.031551212327 | 0.036540298637 | \(F<F_c\) | [证书 51](froude_round5/ranking/regular_degree7_N800_b0.034_spline_candidate_unequal_parameter_direct_speed.json) |
| 52 | 0.035722493302 | 0.042421335167 | \(F<F_c\) | [证书 52](froude_round5/ranking/regular_degree7_N800_b0.039_spline_candidate_unequal_parameter_direct_speed.json) |
| 53 | 0.038999645331 | 0.044454 | \(F<F_c\) | [证书 53](froude_round5/ranking/regular_degree7_N800_b0.043_spline_candidate_unequal_parameter_direct_speed.json) |
| 54 | 0.044454 | 1/3 | \(F<F_c\) | [证书 54](froude_round5/ranking/pressure_capped_axis_exclusion_certificate.json) |

完整的分子、分母、源路径和文件摘要同时保存在 CSV 表中。所选区间数最少仅指已接纳的这个有限证书池，不声称任何可能证明都至少需要这么多区间。

## 附录 B. 最终执行摘要

最终定理聚合已实际运行，进程正常结束，并产生下列状态：

```text
COMPLETED_INTERNAL_COMPUTER_ASSISTED_PROOF_OF_SHARP_GLOBAL_FROUDE_BOUND
```

| 检查项目 | 执行结果 |
|---|---|
| 原生完整区间 | 64 |
| 所选完整覆盖区间 | 54 |
| 独立最短路径复算的最少区间数 | 54 |
| 严格比较区间 | 53 |
| 中央非严格区间 | 1，且取等波唯一 |
| 未覆盖的正则开区间 | 无 |
| 递归依赖文件 | 1,236 |
| 记录依赖关系 | 7,105 |
| JSON 证据记录 | 707 |
| 单项摘要一致性核查 | 135 |
| 缺失或版本错误 | 无 |
| 实际最大值达到 | 光滑非停滞正则 Euler 波 |
| 独立极端波 | 全部严格更慢 |
| 外部同行评议、证明助理验证 | 未声称完成 |

最终定理 JSON 的 SHA-256 为：

```text
3aa657012d14ce068d2b2926cc678ef0801ae7f15b4d5d3f83f2d3d20b45ad51
```

该记录中的精确有理包络还通过平方比较独立核验了速度与速度平方之间的关系。最优常数的定义仍是实际唯一中心临界波的速度；显示小数只作严格包络。递归摘要和最终包装校验确认文件身份与状态一致性，不替代正文的分析证明或原始连续误差估计。
