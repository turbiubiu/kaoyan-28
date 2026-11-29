# 武忠祥高数基础课 第 2 讲：函数极限的概念、性质、存在准则与无穷小/无穷大

> **讲义对应范围**：《高等数学基础篇》第 9 页 – 第 16 页  
> **核心主线**：函数极限（$\infty$ 与 $x_0$） $\rightarrow$ 极限三大性质 $\rightarrow$ 两大存在准则 $\rightarrow$ 无穷小与无穷大

---

## 一、 函数极限的概念

### 1. 自变量趋于无穷大 ($x \to \infty$)

| 趋向形式 | 精确定义 ($\varepsilon - X$ 语言) | 几何与本质理解 |
| :--- | :--- | :--- |
| $x \to +\infty$ | $\forall \varepsilon > 0, \exists X > 0$，当 $x > X$ 时，恒有 $\|f(x) - A\| < \varepsilon$ | 仅考虑右侧无限增大 |
| $x \to -\infty$ | $\forall \varepsilon > 0, \exists X > 0$，当 $x < -X$ 时，恒有 $\|f(x) - A\| < \varepsilon$ | 仅考虑左侧无限减小 |
| $x \to \infty$ | $\forall \varepsilon > 0, \exists X > 0$，当 $\|x\| > X$ 时，恒有 $\|f(x) - A\| < \varepsilon$ | **同时考虑正、负两侧**（$\|x\| > X$） |

* **重要充要条件**：
  $$\lim_{x \to \infty} f(x) = A \iff \lim_{x \to +\infty} f(x) = \lim_{x \to -\infty} f(x) = A$$
* **函数极限与数列极限的关系（海涅定理雏形）**：
  * 数列 $\{x_n\}$ 本质上是自变量仅取正整数 $n \in \mathbb{N}^+$ 的**整标函数**。
  * **单向推出**：若 $\lim_{x \to +\infty} f(x) = A$，则 $\lim_{n \to \infty} f(n) = A$（一般推特殊，成立）；反之不成立，例如 $f(x) = \sin(\pi x)$ 满足 $\lim_{n \to \infty} \sin(n\pi) = 0$，但 $\lim_{x \to +\infty} \sin(\pi x)$ 不存在。
  * **实战价值**：当数列极限直接难算时（如含连乘、变上限或复杂幂指结构），常先转化为对应函数极限并用洛必达法则求值，再反推数列极限。

> **⚠️ 易错陷阱 1：区分 $n \to \infty$ 与 $x \to \infty$**  
> 在数列中，$n$ 为正整数下标，$n \to \infty$ **默认约定为 $n \to +\infty$**；而在函数中，$x \to \infty$ 表示 $\|x\| \to +\infty$（正负两侧）。  
> **经典错题**：求 $\lim_{x \to \infty} \frac{\sqrt{x^2 + 1}}{x}$。  
> * 错误做法：直接分子分母同除 $x$ 得 $1$（零分错误）。  
> * 正确做法：$\sqrt{x^2} = \|x\|$，需分两侧讨论：
>   $$\lim_{x \to +\infty} \frac{\sqrt{x^2 + 1}}{x} = \lim_{x \to +\infty} \sqrt{1 + \frac{1}{x^2}} = 1, \qquad \lim_{x \to -\infty} \frac{\sqrt{x^2 + 1}}{x} = \lim_{x \to -\infty} -\sqrt{1 + \frac{1}{x^2}} = -1$$
>   左右极限不相等，故 $\lim_{x \to \infty} \frac{\sqrt{x^2 + 1}}{x}$ **不存在**。

---

### 2. 自变量趋于有限值 ($x \to x_0$)

* **$\varepsilon - \delta$ 定义**：
  $$\lim_{x \to x_0} f(x) = A \iff \forall \varepsilon > 0, \exists \delta > 0, \text{ 当 } 0 < \|x - x_0\| < \delta \text{ 时，恒有 } \|f(x) - A\| < \varepsilon$$
* **两大核心要素**：
  1. **去心邻域 $0 < \|x - x_0\| < \delta$**：$x \to x_0$ 表示 $x$ 无限接近 $x_0$ 但**绝不等于 $x_0$**。因此函数极限与 $f(x)$ 在 $x_0$ 点是否有定义、函数值是多少**完全无关**（但要求在 $x_0$ 的某个去心邻域内必须有定义）。
  2. **第一重要极限广义化的严格条件**：
     $$\lim_{\square \to 0} \frac{\sin \square}{\square} = 1 \quad \text{必须同时满足：}\begin{cases} \square \to 0 \\ \square \neq 0 \text{（在极限过程中始终不为零）} \end{cases}$$
     **经典反例**：考察 $\lim_{x \to 0} \frac{\sin\left(x \sin \frac{1}{x}\right)}{x \sin \frac{1}{x}}$。虽然当 $x \to 0$ 时 $\square = x \sin \frac{1}{x} \to 0$，但 $\sin \frac{1}{x}$ 在 $x \to 0$ 的任意去心邻域内有无穷多个零点（如 $x_k = \frac{1}{k\pi}$），导致分母在去心邻域内不断取到 $0$ 而无定义，因此**该极限不存在**。

---

### 3. 单侧极限与必须分左右极限的三大题型

* **充要条件**：$\lim_{x \to x_0} f(x) = A \iff f(x_0^-) = f(x_0^+) = A$。
* **求极限时必须分左、右极限的三类典型情形**：
  1. **分段函数在分界点处**（含绝对值函数 $\|x - x_0\|$、取整函数 $[x]$、符号函数 $\operatorname{sgn}(x)$ 等，需在分界点拆开绝对值或取整）。
  2. **$e^{\infty}$ 型极限**（指数趋于无穷）：
     $$\lim_{x \to 0^+} e^{\frac{1}{x}} = +\infty, \quad \lim_{x \to 0^-} e^{\frac{1}{x}} = 0 \implies \lim_{x \to 0} e^{\frac{1}{x}} \text{ 不存在}$$
  3. **$\arctan \infty$ 型极限**（反正切自变量趋于无穷）：
     $$\lim_{x \to 0^+} \arctan \frac{1}{x} = \frac{\pi}{2}, \quad \lim_{x \to 0^-} \arctan \frac{1}{x} = -\frac{\pi}{2} \implies \lim_{x \to 0} \arctan \frac{1}{x} \text{ 不存在}$$

> **📌 课堂真题拆解（2021 数学三 9 分题思路）**  
> **题干**：已知 $\lim_{x \to 0} \left[ \frac{a \arctan \frac{1}{x}}{1 + e^{\frac{1}{x}}} + \frac{\|x\|}{x} \right]$ 存在，求常数 $a$ 的值。  
> **拆解**：出现 $\arctan \frac{1}{x}$、$e^{\frac{1}{x}}$ 和 $\|x\|$，必须分左右极限：
> * **左极限 ($x \to 0^-$)**：$\frac{1}{x} \to -\infty$，故 $\arctan \frac{1}{x} \to -\frac{\pi}{2}$，$e^{\frac{1}{x}} \to 0$，$\frac{\|x\|}{x} = -1$。
>   $$\text{左极限} = \frac{a \cdot (-\frac{\pi}{2})}{1 + 0} - 1 = -\frac{\pi}{2}a - 1$$
> * **右极限 ($x \to 0^+$)**：$\frac{1}{x} \to +\infty$，故 $\arctan \frac{1}{x} \to \frac{\pi}{2}$，分子分母同除 $e^{\frac{1}{x}}$ 得 $\frac{a \cdot \frac{\pi}{2}}{1 + e^{\frac{1}{x}}} \to 0$，$\frac{\|x\|}{x} = 1$。
>   $$\text{右极限} = 0 + 1 = 1$$
> * **由极限存在必有左极限 = 右极限**：$-\frac{\pi}{2}a - 1 = 1 \implies a = -\frac{4}{\pi}$。

---

## 二、 极限的三大核心性质

### 1. 有界性（必要条件，非充分）

* **数列收敛必有界**：若 $\{x_n\}$ 收敛，则 $\exists M > 0$，使对**所有** $n \in \mathbb{N}^+$ 均有 $\|x_n\| \le M$（全局有界）。
  * *反例*：有界数列不一定收敛，如 $x_n = (-1)^n$。
* **函数极限存在必局部有界**：若 $\lim_{x \to x_0} f(x) = A$，则 $\exists \delta > 0, M > 0$，使当 $0 < \|x - x_0\| < \delta$ 时，恒有 $\|f(x)\| \le M$。
  * *反例*：局部有界推不出极限存在，如 $f(x) = \sin \frac{1}{x}$ 在 $x=0$ 附近有界，但极限不存在。

---

### 2. 保号性（高频概念选择题考点，严格区分等号！）

| 方向 | 数列极限表述 | 函数极限表述 | 等号规则记忆口诀 |
| :--- | :--- | :--- | :--- |
| **极限保项/保函数** | 若 $\lim_{n \to \infty} x_n = A > 0$（或 $< 0$），则 $\exists N$，当 $n > N$ 时，$x_n > 0$（或 $< 0$） | 若 $\lim_{x \to x_0} f(x) = A > 0$（或 $< 0$），则 $\exists \delta > 0$，当 $0 < \|x - x_0\| < \delta$ 时，$f(x) > 0$（或 $< 0$） | **严格不等号**（由严格 $>0$ 推出局部严格 $>0$） |
| **项/函数保极限** | 若从某项起 $x_n \ge 0$（或 $x_n > 0$），且 $\lim_{n \to \infty} x_n = A$，则 $A \ge 0$ | 若在某去心邻域内 $f(x) \ge 0$（或 $f(x) > 0$），且 $\lim_{x \to x_0} f(x) = A$，则 $A \ge 0$ | **必须带等号**（如 $x_n = \frac{1}{n} > 0$，但极限 $A = 0$） |

* **推论（比大小保号）**：若在某去心邻域内 $f(x) > g(x)$，且 $\lim f(x) = A, \lim g(x) = B$，只能推出 **$A \ge B$**，不能推出 $A > B$（例如 $x \to 0$ 时 $x^2 > x^4$，但两者极限均为 $0$）。
* **排除法做一般函数选择题**：遇到题干只给出抽象函数 $f(x)$ 满足某极限条件（如 $\lim_{x \to a} \frac{f(x)}{(x - a)^2} = -1$），除用保号性直接推理外，可构造符合条件的具体函数（如令 $f(x) = -(x - a)^2$）快速排除三个错误选项。

---

### 3. 极限与无穷小的关系（“脱帽法”）

$$\lim f(x) = A \iff f(x) = A + \alpha(x), \quad \text{其中 } \lim \alpha(x) = 0$$

* **作用**：把带有极限符号的等式转化为普通代数等式，便于代入计算或做泰勒/导数证明。

---

## 三、 极限的两大存在准则

### 1. 夹逼准则（主要解决“$n$ 项和”型数列极限）

* **定理内容**：若从某项起 $y_n \le x_n \le z_n$，且 $\lim_{n \to \infty} y_n = \lim_{n \to \infty} z_n = A$，则 $\lim_{n \to \infty} x_n = A$。
* **核心解题策略**：
  1. **不能逐项求极限**：当项数 $n \to \infty$ 时，直接把每一项求极限再相加（如把 $\sum \frac{n}{n^2+k}$ 算成 $0+0+\dots+0=0$）是**严重错误**（极限加法法则仅适用于**有限项**）。
  2. **放大缩小统一分母**：分式型 $n$ 项和通常将所有分母统一换成**最大分母**（整体缩小）与**最小分母**（整体放大），使分子可直接相加，再验证两端极限是否相等。
  3. **取整函数 $[x]$ 夹逼不等式**：遇到 $[x]$ 求极限，直接套用基本不等式：
     $$x - 1 < [x] \le x$$
     例如 $\lim_{x \to 0^+} x \left[\frac{1}{x}\right]$：由 $\frac{1}{x} - 1 < \left[\frac{1}{x}\right] \le \frac{1}{x}$，同乘 $x > 0$ 得 $1 - x < x \left[\frac{1}{x}\right] \le 1$，由夹逼准则得极限为 $1$。

---

### 2. 单调有界准则（主要解决“递推关系 $x_{n+1} = f(x_n)$”型数列极限）

* **定理内容**：
  * **单调递增 + 有上界** $\implies$ 数列必有极限；
  * **单调递减 + 有下界** $\implies$ 数列必有极限。
* **标准两步解题模板**：
  1. **先证收敛**：利用不等式（均值不等式、数学归纳法或导数单调性）证明 $\{x_n\}$ 单调递增有上界（或单调递减有下界），从而确认 $\lim_{n \to \infty} x_n = A$ 存在；
  2. **再求极限**：在递推式 $x_{n+1} = f(x_n)$ 两边同时令 $n \to \infty$，解代数方程 $A = f(A)$（注意根据单调性舍去不合题意的根）。
  * *⚠️ 警示*：未证明收敛前，绝不能直接两边取极限解方程！

---

## 四、 无穷小量与无穷大量

### 1. 无穷小量（极限为 $0$ 的变量）

* **阶的比较**（设 $\alpha, \beta$ 为同一极限过程中的无穷小，且 $\beta \neq 0$）：
  * $\lim \frac{\alpha}{\beta} = 0 \implies \alpha = o(\beta)$（$\alpha$ 是比 $\beta$ **高阶**的无穷小，趋于 $0$ 更快）；
  * $\lim \frac{\alpha}{\beta} = \infty \implies \alpha$ 是比 $\beta$ **低阶**的无穷小；
  * $\lim \frac{\alpha}{\beta} = c \neq 0 \implies \alpha$ 与 $\beta$ 是**同阶**无穷小；
  * $\lim \frac{\alpha}{\beta} = 1 \implies \alpha \sim \beta$（$\alpha$ 与 $\beta$ 是**等价**无穷小）；
  * $\lim \frac{\alpha}{\beta^k} = c \neq 0 \ (k > 0) \implies \alpha$ 是 $\beta$ 的 **$k$ 阶**无穷小（$\beta$ 充当度量单位）。
* **无穷小的三大性质**：
  1. **有限个**无穷小的代数和仍是无穷小（*注意：“有限个”绝不能去掉！例如 $n$ 个 $\frac{1}{n}$ 相加，当 $n \to \infty$ 时和为 $1$，不再是无穷小*）。
  2. **有界函数（或常数）与无穷小的乘积**仍是无穷小。
     * *高频应用*：求 $\lim_{x \to 0} x \sin \frac{1}{x}$ 时，**严禁拆成 $\lim_{x \to 0} x \cdot \lim_{x \to 0} \sin \frac{1}{x}$**（乘法法则要求两个极限都存在，而 $\lim_{x \to 0} \sin \frac{1}{x}$ 不存在）。正确写法是直接写：“因为 $x \to 0$ 为无穷小，$\left\|\sin \frac{1}{x}\right\| \le 1$ 为有界函数，故 $\lim_{x \to 0} x \sin \frac{1}{x} = 0$。”
  3. **有限个**无穷小的乘积仍是无穷小。

---

### 2. 无穷大量（$\|f(x)\| \to +\infty$ 的变量）

* **常见无穷大量趋向速度排序（考研秒杀结论）**：
  * **当 $x \to +\infty$ 时**（$\alpha > 0, \beta > 0, a > 1$）：
    $$\ln^\alpha x \ll x^\beta \ll a^x \quad \text{（对数函数} \ll \text{幂函数} \ll \text{指数函数）}$$
    只要满足参数条件，无论对数次数多高、幂次多小，后面量级比前面量级永远趋于 $+\infty$（前面比后面永远趋于 $0$）。
  * **当 $n \to \infty$ 时**（$\alpha > 0, \beta > 0, a > 1$）：
    $$\ln^\alpha n \ll n^\beta \ll a^n \ll n! \ll n^n \quad \text{（对数} \ll \text{幂} \ll \text{指数} \ll \text{阶乘} \ll n\text{的}n\text{次方）}$$
* **无穷大的运算法则与易错点**：
  * **无穷大 + 无穷大 $\neq$ 无穷大**（可能正负抵消，例如 $n + (-n) = 0$；只有**同号**无穷大相加才一定是同号无穷大）。
  * **无穷大 + 有界变量 = 无穷大**。
  * **无穷大 $\times$ 无穷大 = 无穷大**。
  * **无穷大 $\times$ 有界变量 $\neq$ 无穷大**（有界变量可能取到 $0$，例如 $x \cdot \sin x$ 当 $x \to \infty$ 时在 $x = k\pi$ 处恒为 $0$，因此只是**无界**而非无穷大）。

---

### 3. 两个核心辨析（选择题高频考点）

#### （1）无穷大量 vs 无界变量
* **逻辑关系**：**无穷大量 $\implies$ 无界变量**，但**无界变量 $\nRightarrow$ 无穷大量**。
* **本质区别**：
  * **无穷大量**（$\forall M > 0, \exists N$，当 $n > N$ 时，**所有**项 $\|x_n\| > M$）：要求从某一项起**每一项**的绝对值都无限增大（“全班成绩都极高”）。
  * **无界变量**（$\forall M > 0, \exists n_0$，使得 $\|x_{n_0}\| > M$）：只要求无论门槛 $M$ 多高，后面**至少存在一项**超过 $M$ 即可（“全班只要有一个尖子生即可”）。
* **经典反例（必背）**：
  $$x_n = \begin{cases} n, & n \text{ 为奇数} \\ 0, & n \text{ 为偶数} \end{cases} \quad \text{或} \quad x_n = n \sin \frac{n\pi}{2}$$
  该数列**无界**（奇数项可任意大），但**不是无穷大量**（偶数项恒为 $0$，无法保证从某一项起所有项都大于 $M$）。

#### （2）无穷大量与无穷小量的倒数关系
* 在同一极限过程中：
  1. 若 $f(x)$ 为无穷大量，则 $\frac{1}{f(x)}$ 必为无穷小量（因为无穷大过程隐含了 $\|f(x)\| > M > 0$，分母不为零）。
  2. 若 $f(x)$ 为无穷小量，**且在去心邻域内 $f(x) \neq 0$**，则 $\frac{1}{f(x)}$ 才为无穷大量。
     * *易错点*：常数 $0$ 是唯一的常数无穷小，但 $\frac{1}{0}$ 无意义；若 $f(x) = x \sin \frac{1}{x} \ (x \to 0)$，它是无穷小，但因其在 $x=0$ 去心邻域内有无数零点，$\frac{1}{f(x)}$ 无意义，故不是无穷大量。

---

## 五、 本讲自测检查清单（闭卷过脑）

- [ ] 能否默写出 $\lim_{x \to \infty} \frac{\sqrt{x^2+1}}{x}$ 与 $\lim_{n \to \infty} \frac{\sqrt{n^2+1}}{n}$ 结果不同的原因？
- [ ] 求极限时看到哪**三类结构**必须立刻分左、右极限？
- [ ] 保号性中“极限保项”和“项保极限”哪一个必须加等号？能否各举一个反例？
- [ ] 为什么 $\lim_{x \to 0} x \sin \frac{1}{x}$ 不能写成 $\lim_{x \to 0} x \cdot \lim_{x \to 0} \sin \frac{1}{x}$？
- [ ] 能否默写出 $n \to \infty$ 时五类常见无穷大量的快慢排序，以及“无界但非无穷大”的经典反例？