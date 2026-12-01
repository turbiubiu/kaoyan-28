# 武忠祥高等数学基础班 · 第三讲笔记
> **对应讲义**：第 16 页 — 第 24 页  
> **核心内容**：常考题型与典型例题（题型一：极限的概念、性质与存在准则；题型二：求极限的三种基本方法）

---

## 📋 本讲知识框架导览

武老师在本讲中首先明确了第一章“函数、极限、连续”的**三大常考题型**：
1. **极限的概念、性质与存在准则**（**难点**：多出概念辨析选择题或证明题）
2. **求极限**（**重点**：年年必考，方法性强）
3. **无穷小的比较**（本质仍是 $\frac{0}{0}$ 型求极限）

本节课重点攻克**题型一**，并系统讲解**题型二（求极限的 8 种常用方法）中的前 3 种**：
* 方法一：利用**基本极限**求极限
* 方法二：利用**等价无穷小代换**求极限
* 方法三：利用**有理运算法则**求极限

---

## 一、 题型一：极限的概念、性质与存在准则（难点）

### 1. 数列极限的 $\varepsilon - N$ 定义理解
* **核心考察点**：对定义中“$\forall \varepsilon > 0$（任意性）”与“$\exists N > 0$（存在性）”的深刻理解，切忌死记硬背形式。
* **经典真题辨析**：
  * 命题：$\forall \varepsilon > 0, \exists N > 0$，当 $n > N$ 时，恒有 $|x_n - A| \le 2\varepsilon$（或 $2\varepsilon^2$），这是 $\lim_{n \to \infty} x_n = A$ 的**充分必要条件**。
  * **武老师点拨**：$x_n \to A$ 的本质是 $|x_n - A|$ 要多小有多小。由于 $\varepsilon$ 是**任意给定**的正数，$|x_n - A| < \varepsilon$ 与 $|x_n - A| \le 2\varepsilon$、$|x_n - A| \le \varepsilon^2$ 在逻辑上是**完全等价**的（可通过重新选取 $\varepsilon' = \frac{\varepsilon}{2}$ 或 $\sqrt{\varepsilon}$ 互相推导）。

### 2. 数列极限与子列极限的关系
* **核心定理**：数列 $\{x_n\}$ 收敛于 $A \iff \{x_n\}$ 的**任一子列**都收敛于 $A$。
* **常见推论与易错点（2015年数学竞赛题）**：
  * ✅ $\{x_n\}$ 收敛 $\implies$ 偶子列 $\{x_{2n}\}$ 与奇子列 $\{x_{2n+1}\}$ 均收敛，且极限相同。
  * ✅ 偶子列 $\{x_{2n}\}$ 与奇子列 $\{x_{2n+1}\}$ 均收敛于**同一极限 $A$** $\implies \{x_n\}$ 收敛于 $A$（因为奇偶子列涵盖了数列的**所有项**）。
  * ❌ 子列 $\{x_{3n}\}$ 与 $\{x_{3n+1}\}$ 均收敛于 $A \not\implies \{x_n\}$ 收敛（遗漏了 $\{x_{3n+2}\}$ 这一无穷多项，无法控制其走向）。
  * ✅ 若 $\{x_{3n}\}, \{x_{3n+1}\}, \{x_{3n+2}\}$ 均收敛于同一极限 $A \implies \{x_n\}$ 收敛于 $A$。

### 3. 复合数列极限的存在性（2022年11月考题）
* **题目背景**：已知 $x_n \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$，探讨 $\sin x_n$ 收敛与 $\cos x_n$ 收敛能否推出 $x_n$ 收敛。
* **深度剖析**：
  * **$\lim_{n \to \infty} \sin x_n = A$ 存在 $\implies \lim_{n \to \infty} x_n$ 一定存在**。
    * *原因*：在 $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ 上，$y = \sin x$ **严格单调（存在反函数）**，一个 $y$ 值唯一对应一个 $x$ 值，不会发生跳动。
  * **$\lim_{n \to \infty} \cos x_n = B$ 存在 $\not\implies \lim_{n \to \infty} x_n$ 存在**。
    * *原因*：在 $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ 上，$y = \cos x$ 是**偶函数（无反函数）**，一个 $y$ 值对应一正一负两个 $x$ 值。
    * *经典反例*：取 $x_n = (-1)^n \frac{\pi}{2}$，显然 $\{x_n\}$ 发散，但 $\cos x_n = \cos\left((-1)^n \frac{\pi}{2}\right) \equiv 0$，极限存在。
* **🚀 结论升华**：若 $\lim_{n \to \infty} f(x_n)$ 存在，要能推出 $\lim_{n \to \infty} x_n$ 存在，函数 $f(x)$ 在该区间上起码要满足**存在反函数（单调）**。

### 4. 无穷大与无界变量的区别（经典例题）
* **题目**：当 $x \to 0$ 时，变量 $f(x) = \frac{1}{x} \sin \frac{1}{x}$ 是（**无界变量，但非无穷大**）。
* **证明思路（找两列点）**：
  1. **证明无界**：取 $x_n = \frac{1}{2n\pi + \frac{\pi}{2}} \to 0 \ (n \to \infty)$，此时 $|f(x_n)| = 2n\pi + \frac{\pi}{2} \to \infty$，说明在 $0$ 的任意去心邻域内都能找到函数值任意大的点 $\implies$ **无界**。
  2. **证明非无穷大**：取 $x'_n = \frac{1}{n\pi} \to 0 \ (n \to \infty)$，此时 $f(x'_n) = n\pi \sin(n\pi) = 0$，说明无法保证去心邻域内**所有点**的函数值绝对值都大于 $M \implies$ **不是无穷大**。

---

## 二、 题型二：求极限的常用方法（前三种）

> **武老师总结**：考研求极限共有 **8 种** 常用方法：① 利用基本极限；② 利用等价无穷小代换；③ 利用有理运算法则；④ 利用洛必达法则；⑤ 利用泰勒公式；⑥ 利用夹逼准则；⑦ 利用单调有界准则；⑧ 利用定积分定义。

### 方法一：利用基本极限求极限

#### 1. 必须牢记的常用基本极限
1. $\lim_{x \to 0} \frac{\sin x}{x} = 1$
2. **重要极限（$1^\infty$ 型）**：$\lim_{x \to 0} (1+x)^{\frac{1}{x}} = e$，$\lim_{x \to \infty} \left(1+\frac{1}{x}\right)^x = e$
3. $\lim_{x \to 0} \frac{a^x - 1}{x} = \ln a \quad (a > 0)$
4. $\lim_{n \to \infty} \sqrt[n]{n} = 1$，$\lim_{n \to \infty} \sqrt[n]{a} = 1 \quad (a > 0)$
5. **多项式之比（抓大头/抓小头）**：
   * 当 $x \to \infty$ 时，**抓最高次项（老大是最高次）**：
     $$\lim_{x \to \infty} \frac{a_n x^n + \dots + a_0}{b_m x^m + \dots + b_0} = \begin{cases} \frac{a_n}{b_m}, & n = m \\ 0, & n < m \\ \infty, & n > m \end{cases}$$
   * 当 $x \to 0$ 时，**抓最低次项（老大是最低次）**：如 $\lim_{x \to 0} \frac{x^5 - 2x^2}{x^3 + x^2} = \frac{-2x^2}{x^2} = -2$。
6. **幂指与指数极限分类讨论**：
   * $\lim_{n \to \infty} x^n = \begin{cases} 0, & |x| < 1 \\ 1, & x = 1 \\ \infty, & |x| > 1 \\ \text{不存在}, & x = -1 \end{cases}$
   * $\lim_{n \to \infty} e^{nx} = \begin{cases} 0, & x < 0 \\ 1, & x = 0 \\ +\infty, & x > 0 \end{cases}$ （注意 $n \to +\infty$ 时需对 $x$ 的正负分类讨论）

#### 2. 🔥 $1^\infty$ 型极限“三部曲”（核心大招）
若 $\lim \alpha = 0$，$\lim \beta = \infty$，且 $\lim \alpha\beta = A$，则：
$$\lim (1 + \alpha)^\beta = e^{\lim \alpha\beta} = e^A$$

* **解题三部曲**：
  1. **写标准型**：将原式凑成 $\lim (1 + \alpha)^\beta$ 的形式（常用“加 1 减 1”法，找出 $\alpha$ 和 $\beta$）；
  2. **求极限 $\lim \alpha\beta$**：计算 $\lim \alpha \cdot \beta = A$；
  3. **写答案**：原极限 $= e^A$。
  *(注：比大学课本传统的“硬凑指数”或“取对数用洛必达”快得多！)*

* **⚠️ 经典易错警示**：
  * 求 $\lim_{n \to \infty} \left(\frac{n}{n+1}\right)^n$：这是 $1^\infty$ 型不定式，结果是 $\lim_{n \to \infty} \left(1 - \frac{1}{n+1}\right)^n = e^{-1}$。
  * **切忌错误拆分**：不能写成 $\lim_{n \to \infty} \left(\frac{n}{n+1}\right)^n = 1^\infty = 1$！只有当指数 $p$ 为**常数**时，才有 $\lim_{n \to \infty} \left(\frac{n}{n+1}\right)^p = 1^p = 1$。

* **真题实战技巧**：
  * **2022年数二/数三真题**：$\lim_{x \to 0} (e^x - 1)^{\cot x}$ 错，应为 $\lim_{x \to 0} (e^x)^{\cot x}$ 变体（即 $\lim_{x \to 0} (1 + e^x - 1)^{\cot x}$）：
    * 第一步：标准型 $\lim_{x \to 0} [1 + (e^x - 1)]^{\cot x}$；
    * 第二步：$\lim_{x \to 0} (e^x - 1)\cot x = \lim_{x \to 0} \frac{e^x - 1}{\sin x} \cdot \cos x = 1 \cdot 1 = 1$（注：若为 $\frac{1}{2}$ 则对应具体系数）；
    * 第三步：原式 $= e^1$。
  * **2010年数学一选择题**：$\lim_{x \to \infty} \left[\frac{x^2}{(x-a)(x+b)}\right]^x$
    * *解法一（拆分法）*：拆成 $\lim_{x \to \infty} \left(\frac{x}{x-a}\right)^x \cdot \lim_{x \to \infty} \left(\frac{x}{x+b}\right)^x = \lim_{x \to \infty} \left(1 - \frac{a}{x}\right)^{-x} \cdot \lim_{x \to \infty} \left(1 + \frac{b}{x}\right)^{-x} = e^a \cdot e^{-b} = e^{a-b}$。
    * *解法二（特值排除法）*：选择题中 $a, b$ 为任意常数，令 $a = 0$ 代入验证即可秒杀错误选项。
  * **开 $n$ 次方型 $1^\infty$ 极限**：$\lim_{n \to \infty} \left(\frac{\sqrt[n]{a} + \sqrt[n]{b} + \sqrt[n]{c}}{3}\right)^n$
    * *第一步*：$\lim_{n \to \infty} \left(1 + \frac{(\sqrt[n]{a}-1) + (\sqrt[n]{b}-1) + (\sqrt[n]{c}-1)}{3}\right)^n$；
    * *第二步*：$\lim_{n \to \infty} n \cdot \frac{(\sqrt[n]{a}-1) + (\sqrt[n]{b}-1) + (\sqrt[n]{c}-1)}{3} = \frac{1}{3} \lim_{n \to \infty} \frac{(a^{\frac{1}{n}}-1) + (b^{\frac{1}{n}}-1) + (c^{\frac{1}{n}}-1)}{\frac{1}{n}} = \frac{1}{3}(\ln a + \ln b + \ln c) = \ln \sqrt[3]{abc}$；
    * *第三步*：原式 $= e^{\ln \sqrt[3]{abc}} = \sqrt[3]{abc}$。

---

### 方法二：利用等价无穷小代换求极限

#### 1. 代换原则（从大学基础向前跨一步）
* **乘除关系**：直接换（若 $\alpha \sim \alpha_1, \beta \sim \beta_1$，则乘除因子可直接替换）。
* **加减关系（考研核心进阶）**：**满足一定条件时可以换！**
  * **减法可换条件**：若 $\alpha \sim \alpha_1, \beta \sim \beta_1$，且 $\lim \frac{\alpha_1}{\beta_1} = A \neq 1$（即**两个减项不等价**），则：
    $$\alpha - \beta \sim \alpha_1 - \beta_1$$
  * **加法可换条件**：若 $\alpha \sim \alpha_1, \beta \sim \beta_1$，且 $\lim \frac{\alpha_1}{\beta_1} = A \neq -1$，则：
    $$\alpha + \beta \sim \alpha_1 + \beta_1$$
  * **口诀**：**先换后验**（先按等价替换，再看两项之比是否等于 $1$ [减法] 或 $-1$ [加法]，只要不等于就能换！）。
  * *反例警示*：$\lim_{x \to 0} \frac{\tan x - \sin x}{x^3}$，因为 $\tan x \sim x$ 且 $\sin x \sim x$，两者**等价**（比值为 $1$），故分子**不能**直接换为 $x - x = 0$！但若题目是 $\lim_{x \to 0} \frac{\tan 2x - \sin x}{x}$，因 $2x$ 与 $x$ **不等价**，可直接换为 $\frac{2x - x}{x} = 1$。

#### 2. 常用等价无穷小公式汇总（当 $x \to 0$ 时）
* **基础一阶等价**：
  * $x \sim \sin x \sim \tan x \sim \arcsin x \sim \arctan x \sim \ln(1+x) \sim e^x - 1$
  * $a^x - 1 \sim x \ln a \quad (a > 0)$
  * $(1+x)^\alpha - 1 \sim \alpha x$
* **常用二阶等价**：
  * $1 - \cos x \sim \frac{1}{2}x^2$
* **🔥 考研高频高阶（三阶）等价（务必背熟，大幅提速！）**：
  * $x - \sin x \sim \frac{1}{6}x^3 \quad \Longleftrightarrow \quad \arcsin x - x \sim \frac{1}{6}x^3$
  * $\tan x - x \sim \frac{1}{3}x^3 \quad \Longleftrightarrow \quad x - \arctan x \sim \frac{1}{3}x^3$
  * $x - \ln(1+x) \sim \frac{1}{2}x^2$
  * **记忆规律**：正弦与反正弦配 $\frac{1}{6}x^3$，正切与反正切配 $\frac{1}{3}x^3$；顺序上按 $x$ 替换反函数或原函数记忆（$\tan x > x > \sin x$，故差值为正：$\tan x - x > 0, x - \sin x > 0$）。

#### 3. 两个极其好用的进阶等价公式（武老师独家总结）
1. **对数等价公式**：当 $\Box \to 1$ 时：
   $$\ln \Box \sim \Box - 1$$
   * *应用示例*：$\lim_{x \to 0} \frac{\ln(\cos x)}{x^2} = \lim_{x \to 0} \frac{\cos x - 1}{x^2} = \lim_{x \to 0} \frac{-\frac{1}{2}x^2}{x^2} = -\frac{1}{2}$（秒杀，无需用洛必达或拉格朗日中值定理！）。
2. **幂指函数减 1 公式**：当 $\alpha \to 0$，且 $\alpha \beta \to 0$ 时：
   $$(1 + \alpha)^\beta - 1 \sim \alpha \beta$$
   * *证明原理*：$(1+\alpha)^\beta - 1 = e^{\beta \ln(1+\alpha)} - 1 \sim \beta \ln(1+\alpha) \sim \alpha \beta$。
   * *应用示例（2006年数学二真题）*：$\lim_{x \to 0} \frac{\ln(1+x^2)}{\sec x - \cos x}$ 或幂指型 $\lim_{x \to 0} \frac{(1+x^2)^{\frac{1}{\sin x}} - 1}{x}$：
     * 这里 $\alpha = x^2 \to 0$，$\beta = \frac{1}{\sin x}$，且 $\alpha\beta = \frac{x^2}{\sin x} \to 0$，直接利用公式得分子 $\sim x^2 \cdot \frac{1}{\sin x} \sim x$，一步到位！

#### 4. “拆项凑条件”技巧
* 当减法两项等价（如 $\lim_{x \to 0} \frac{\sin x - \arctan x}{x^3}$），不满足直接替换条件时，采用**加一项减一项**创造条件：
  $$\frac{(\sin x - x) - (\arctan x - x)}{x^3} \sim \frac{-\frac{1}{6}x^3 - \left(-\frac{1}{3}x^3\right)}{x^3} = \frac{1}{6}$$
  *(注：此时两项分别是 $-\frac{1}{6}x^3$ 和 $\frac{1}{3}x^3$，**不等价**，满足加减法代换条件！)*

#### 5. 严格性提醒（2016年数学三真题）
* 题目：已知 $\lim_{x \to 0} \frac{f(x)}{x} = 2$，求 $\lim_{x \to 0} \frac{f(x)\sin 2x}{x^2}$ 或 $\lim_{x \to 0} \frac{\sqrt{1+f(x)\sin 2x} - 1}{x^2}$。
* **⚠️ 易错扣分点**：使用等价代换 $\sqrt{1 + f(x)\sin 2x} - 1 \sim \frac{1}{2}f(x)\sin 2x$ 前，**必须先交代 $\lim_{x \to 0} f(x)\sin 2x = 0$**（由 $\lim_{x \to 0} \frac{f(x)}{x} = 2 \implies \lim_{x \to 0} f(x) = 0$ 得出）。大题中不交代无穷小前提会扣步骤分！

---

### 方法三：利用有理运算法则求极限

#### 1. 基本法则
若 $\lim f(x) = A$，$\lim g(x) = B$，则：
* $\lim [f(x) \pm g(x)] = A \pm B$
* $\lim [f(x) \cdot g(x)] = A \cdot B$
* $\lim \frac{f(x)}{g(x)} = \frac{A}{B} \quad (B \neq 0)$

#### 2. 🔥 “存在与不存在”的四则运算结论（高频选择题考点）
设在某一极限过程中，$f(x)$ 与 $g(x)$ 的极限存在情况如下：

| 运算类型 | **一存在，一不存在** | **两个都不存在** |
| :--- | :---: | :---: |
| **加减运算** ($f \pm g$) | **一定不存在** *(可用反证法秒证)* | **不一定** *(如 $n + (-n) = 0$)* |
| **乘除运算** ($f \cdot g$ 或 $f / g$) | **不一定** *(如 $\frac{1}{n} \cdot n = 1$；$2 \cdot n = \infty$)* | **不一定** *(如 $(-1)^n \cdot (-1)^n = 1$)* |

* **记忆口诀**：只有**“加减运算 + 一存在一不存在”**结果是**“一定不存在”**，其余情况通通是**“不一定”**！
* **🔗 知识迁移（事半功倍）**：
  * 此结论可**原封不动**平行推广到：**连续性**（一连续 + 一间断 = 一定间断）、**可导性**（一可导 + 一不可导 = 一定不可导，如 $f(x) = \sin x + |x|$ 在 $x=0$ 处**一定不可导**）、**无穷级数敛散性**（一收敛 + 一发散 = 一定发散）。

#### 3. 极限计算的三大常用推论（外延）

1. **非零因子先算出来**：
   * 若 $\lim f(x) = A \neq 0$，且 $f(x)$ 是整个式子的**乘除因子**，则：
     $$\lim [f(x) \cdot g(x)] = A \cdot \lim g(x)$$
   * *注意*：此结论不要求 $\lim g(x)$ 预先存在（若右端不存在，则原极限也不存在）。
2. **商存在且分母趋于 $0$ $\implies$ 分子必趋于 $0$**（已知极限求参数的核心依据）：
   * 若 $\lim \frac{f(x)}{g(x)} = A$（存在），且 $\lim g(x) = 0$，则必有：
     $$\lim f(x) = 0$$
3. **商存在且极限非 $0$，分子趋于 $0$ $\implies$ 分母必趋于 $0$**：
   * 若 $\lim \frac{f(x)}{g(x)} = A \neq 0$，且 $\lim f(x) = 0$，则必有：
     $$\lim g(x) = 0$$
   * *(反例：若 $A = 0$ 则不成立，如 $\lim_{x \to 0} \frac{\sin x}{1+x^2} = 0$，分子趋于 $0$ 但分母趋于 $1$)*。

#### 4. 典型题型实战演练
* **题型 A：已知极限确定参数（2010年、2018年真题）**
  * **核心思想**：**拆分法**——从整体存在的极限中，拆出一个已知极限存在的项，则剩下的一项极限**必定存在**（否则与“存在 $\pm$ 不存在 $=$ 不存在”矛盾！）。
  * *示例（2018年真题）*：已知 $\lim_{x \to \infty} \left[ x\left(\left(1+\frac{1}{x}\right)^x - e\right) + a x + b \right] = 0$（具体结构类似），先将极限存在的第一项单独拆出并算出其值，剩下的含参项极限必定存在，由此列出关于 $a, b$ 的方程求解。
* **题型 B：$\infty - \infty$ 型有理化与提无穷因子（1997年数学二大题）**
  * 题目：$\lim_{x \to -\infty} \frac{\sqrt{4x^2 + x - 1} + x + 1}{\sqrt{x^2 + \sin x}}$
  * **⚠️ 易错警报**：当 $x \to -\infty$ 时，$\sqrt{x^2} = |x| = -x$（**千万别漏掉负号！**）。
  * **解题步骤（提无穷因子创造商法则条件）**：
    1. 分子分母同时提取无穷因子 $-x$（因 $x \to -\infty$，$-x > 0$）：
       $$\text{原式} = \lim_{x \to -\infty} \frac{(-x)\sqrt{4 + \frac{1}{x} - \frac{1}{x^2}} + x + 1}{(-x)\sqrt{1 + \frac{\sin x}{x^2}}} = \lim_{x \to -\infty} \frac{\sqrt{4 + \frac{1}{x} - \frac{1}{x^2}} - 1 - \frac{1}{x}}{\sqrt{1 + \frac{\sin x}{x^2}}}$$
    2. 此时分子极限为 $\sqrt{4} - 1 - 0 = 1$，分母极限为 $\sqrt{1 + 0} = 1 \neq 0$，满足有理运算法则，直接相除得结果为 **$1$**。